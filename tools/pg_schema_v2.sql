-- Additive PG17 + pgvector v2 shadow migration (Round 4 contract locks MF-01..MF-05, SF-02, SF-03).
-- Safe to run repeatedly on an existing v1 database. Never modifies or drops v1 data.
-- Note: corpus_current has NO `id` column (enforced by unique index corpus_current_one_row on (true)).

BEGIN;
SET LOCAL standard_conforming_strings = on;
CREATE EXTENSION IF NOT EXISTS vector;

-- Trigger loading vector shared library before inspecting HNSW GUCs.
SELECT '[0]'::vector AS _pgvec_load_check;

DO $$
DECLARE
  v_pg int := current_setting('server_version_num')::int;
  v_ext text;
  v_parts text[];
  v_major int;
  v_minor int;
  v_gucs int;
BEGIN
  IF v_pg < 170000 THEN
    RAISE EXCEPTION 'PostgreSQL 17+ required, got server_version_num=%', v_pg;
  END IF;
  SELECT extversion INTO v_ext FROM pg_extension WHERE extname = 'vector';
  IF v_ext IS NULL THEN
    RAISE EXCEPTION 'pgvector extension missing';
  END IF;
  v_parts := regexp_split_to_array(regexp_replace(v_ext, '[^0-9.].*$', ''), '\.');
  v_major := COALESCE(NULLIF(v_parts[1], '')::int, 0);
  v_minor := COALESCE(NULLIF(v_parts[2], '')::int, 0);
  IF (v_major, v_minor) < (0, 8) THEN
    RAISE EXCEPTION 'pgvector >= 0.8.0 required, got %', v_ext;
  END IF;
  SELECT count(*) INTO v_gucs
    FROM pg_settings
   WHERE name IN ('hnsw.ef_search', 'hnsw.iterative_scan', 'hnsw.max_scan_tuples');
  IF v_gucs < 3 THEN
    RAISE EXCEPTION 'required hnsw GUCs missing (found % of 3)', v_gucs;
  END IF;
END $$;

-- Least-privilege roles (non-superuser writer, read-only reader, NOLOGIN cache owner, ruling sync).
DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'corpus_reader') THEN
    CREATE ROLE corpus_reader NOLOGIN;
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'corpus_writer') THEN
    CREATE ROLE corpus_writer NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'corpus_cache_writer') THEN
    CREATE ROLE corpus_cache_writer NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'corpus_ruling_sync') THEN
    CREATE ROLE corpus_ruling_sync NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
  END IF;
END $$;

-- Ensure baseline HEAD v1 tables exist (for fresh test DBs; no-op on live corpus DB).
CREATE TABLE IF NOT EXISTS corpus_releases (
  release_id text PRIMARY KEY,
  corpus_commit text NOT NULL,
  manifest jsonb NOT NULL
);
CREATE TABLE IF NOT EXISTS corpus_files (
  release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,
  path text NOT NULL,
  root text NOT NULL,
  sha256 text NOT NULL,
  PRIMARY KEY (release_id, path)
);
CREATE TABLE IF NOT EXISTS corpus_chunks (
  release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,
  path text NOT NULL,
  start_line integer NOT NULL,
  end_line integer NOT NULL,
  sha256 text NOT NULL,
  source_class text NOT NULL,
  embedding halfvec(768) NOT NULL
);
CREATE TABLE IF NOT EXISTS corpus_withdrawn (
  release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,
  path text NOT NULL,
  PRIMARY KEY (release_id, path)
);
CREATE TABLE IF NOT EXISTS corpus_current (
  release_id text NOT NULL REFERENCES corpus_releases(release_id),
  previous text REFERENCES corpus_releases(release_id)
);
CREATE UNIQUE INDEX IF NOT EXISTS corpus_current_one_row ON corpus_current ((true));

-- MF-01: Additive schema columns tracking v1 and v2 lifecycle independently on corpus_releases.
ALTER TABLE corpus_releases
  ADD COLUMN IF NOT EXISTS schema_version smallint NOT NULL DEFAULT 1
    CHECK (schema_version IN (1, 2)),
  ADD COLUMN IF NOT EXISTS lifecycle_state text NOT NULL DEFAULT 'retired'
    CHECK (lifecycle_state IN ('staging', 'validated', 'active', 'previous', 'retired', 'failed')),
  ADD COLUMN IF NOT EXISTS v2_lifecycle_state text NULL
    CHECK (v2_lifecycle_state IS NULL OR v2_lifecycle_state IN ('staging', 'validated', 'active', 'previous', 'retired', 'failed')),
  ADD COLUMN IF NOT EXISTS v2_partition_name text NULL,
  ADD COLUMN IF NOT EXISTS v2_loaded_at timestamptz NULL;

ALTER TABLE corpus_current
  ADD COLUMN IF NOT EXISTS active_schema_version smallint NOT NULL DEFAULT 1
    CHECK (active_schema_version IN (1, 2)),
  ADD COLUMN IF NOT EXISTS previous_schema_version smallint NULL
    CHECK (previous_schema_version IS NULL OR previous_schema_version IN (1, 2)),
  ADD COLUMN IF NOT EXISTS switched_at timestamptz NULL,
  ADD COLUMN IF NOT EXISTS not_after timestamptz NULL;

-- One-shot deterministic backfill (corpus_current is a 1-row table with no id column).
UPDATE corpus_releases r
   SET lifecycle_state = CASE
         WHEN r.release_id = c.release_id THEN 'active'
         WHEN c.previous IS NOT NULL AND r.release_id = c.previous THEN 'previous'
         ELSE 'retired'
       END
  FROM corpus_current c
 WHERE r.v2_lifecycle_state IS NULL
   AND r.lifecycle_state = 'retired'
   AND r.schema_version = 1;

UPDATE corpus_current
   SET active_schema_version = COALESCE(active_schema_version, 1),
       previous_schema_version = CASE
         WHEN previous IS NOT NULL THEN COALESCE(previous_schema_version, 1)
         ELSE NULL
       END;

-- MF-02: Durable transition journal keyed on (release_id, schema_version) for from_rid == to_rid.
CREATE TABLE IF NOT EXISTS corpus_transitions (
  transition_id uuid PRIMARY KEY,
  op text NOT NULL CHECK (op IN ('switch', 'rollback')),
  from_release_id text NULL,
  from_schema_version smallint NULL CHECK (from_schema_version IS NULL OR from_schema_version IN (1, 2)),
  from_previous text NULL,
  from_previous_schema_version smallint NULL CHECK (from_previous_schema_version IS NULL OR from_previous_schema_version IN (1, 2)),
  to_release_id text NOT NULL,
  to_schema_version smallint NOT NULL CHECK (to_schema_version IN (1, 2)),
  pointer_required boolean NOT NULL DEFAULT false,
  switched_at timestamptz NOT NULL,
  not_after timestamptz NULL,
  phase text NOT NULL CHECK (phase IN (
    'prepared', 'pg_switched', 'pointer_written', 'ontology_recorded', 'committed', 'aborted'
  )),
  started_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  error_detail text NULL
);
ALTER TABLE corpus_transitions
  ADD COLUMN IF NOT EXISTS from_previous text NULL,
  ADD COLUMN IF NOT EXISTS from_previous_schema_version smallint NULL,
  ADD COLUMN IF NOT EXISTS pointer_required boolean NOT NULL DEFAULT false;
CREATE UNIQUE INDEX IF NOT EXISTS uq_corpus_transitions_inflight
  ON corpus_transitions ((1)) WHERE phase NOT IN ('committed', 'aborted');

-- MF-03: Live rulings table (hard-exclude withdrawn/removed/same_as_redirect; soft-demote superseded 0.55x).
CREATE TABLE IF NOT EXISTS corpus_live_rulings (
  path text PRIMARY KEY,
  ruling_state text NOT NULL
    CHECK (ruling_state IN ('withdrawn', 'removed', 'same_as_redirect', 'superseded')),
  canonical_path text NULL,
  effective_at timestamptz NOT NULL DEFAULT now(),
  source text NOT NULL
);

CREATE OR REPLACE FUNCTION corpus_is_path_eligible(p_release_id text, p_path text)
RETURNS boolean
LANGUAGE sql
STABLE
PARALLEL SAFE
AS $$
  SELECT NOT EXISTS (
    SELECT 1 FROM public.corpus_withdrawn w
     WHERE w.release_id = p_release_id AND w.path = p_path
  )
  AND NOT EXISTS (
    SELECT 1 FROM public.corpus_live_rulings r
     WHERE r.path = p_path
       AND r.ruling_state IN ('withdrawn', 'removed', 'same_as_redirect')
  );
$$;

CREATE OR REPLACE FUNCTION corpus_is_path_superseded(p_path text)
RETURNS boolean
LANGUAGE sql
STABLE
PARALLEL SAFE
AS $$
  SELECT EXISTS (
    SELECT 1 FROM public.corpus_live_rulings r
     WHERE r.path = p_path
       AND r.ruling_state = 'superseded'
  );
$$;

-- Shadow v2 files & LIST(release_id)-partitioned chunks.
-- Note: `sha256` preserves full-file SHA-256 semantics; `chunk_sha256` stores verbatim chunk hash!
CREATE TABLE IF NOT EXISTS corpus_files_v2 (
  release_id text NOT NULL REFERENCES corpus_releases(release_id) ON DELETE CASCADE,
  path text NOT NULL,
  root text NOT NULL,
  sha256 text NOT NULL,
  authority_tier smallint NOT NULL DEFAULT 3 CHECK (authority_tier BETWEEN 1 AND 4),
  publisher text NOT NULL DEFAULT '',
  channel text NOT NULL DEFAULT '',
  PRIMARY KEY (release_id, path)
);

CREATE TABLE IF NOT EXISTS corpus_chunks_v2 (
  release_id text NOT NULL,
  chunk_id bigint NOT NULL,
  path text NOT NULL,
  root text NOT NULL,
  start_line integer NOT NULL CHECK (start_line >= 1),
  end_line integer NOT NULL CHECK (end_line >= start_line),
  sha256 text NOT NULL,
  chunk_sha256 text NOT NULL DEFAULT '',
  source_class text NOT NULL,
  authority_tier smallint NOT NULL DEFAULT 3 CHECK (authority_tier BETWEEN 1 AND 4),
  heading text NOT NULL DEFAULT '',
  body_verbatim text NOT NULL DEFAULT '',
  fts_body_text text NOT NULL DEFAULT '',
  context_text text NOT NULL DEFAULT '',
  questions_text text NOT NULL DEFAULT '',
  chunk_quality real NOT NULL DEFAULT 1.0 CHECK (chunk_quality > 0.0 AND chunk_quality <= 1.0),
  embedding halfvec(768) NOT NULL,
  tsv tsvector GENERATED ALWAYS AS (
      setweight(to_tsvector('english', coalesce(heading, '')), 'A')
   || setweight(to_tsvector('english', coalesce(context_text, '') || ' ' || coalesce(questions_text, '')), 'B')
   || setweight(to_tsvector('english', coalesce(fts_body_text, '')), 'C')
   || setweight(to_tsvector('simple',  coalesce(path, '')), 'D')
  ) STORED,
  PRIMARY KEY (release_id, chunk_id),
  FOREIGN KEY (release_id, path) REFERENCES corpus_files_v2 (release_id, path) ON DELETE CASCADE
) PARTITION BY LIST (release_id);

-- Unified query embedding cache name (MF-04: dim = 768).
CREATE TABLE IF NOT EXISTS corpus_query_embed_cache (
  query_hash text NOT NULL CHECK (octet_length(query_hash) = 64),
  model text NOT NULL,
  dim smallint NOT NULL,
  embedding halfvec(768) NOT NULL,
  hit_count bigint NOT NULL DEFAULT 1,
  last_hit_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL,
  PRIMARY KEY (query_hash, model, dim)
);
CREATE INDEX IF NOT EXISTS corpus_query_embed_cache_lru_idx
  ON corpus_query_embed_cache (last_hit_at ASC);

-- Grants (SF-02): strictly least privilege.
GRANT SELECT ON corpus_releases, corpus_current, corpus_withdrawn, corpus_live_rulings,
                corpus_files, corpus_chunks, corpus_files_v2, corpus_chunks_v2,
                corpus_query_embed_cache TO corpus_reader;
REVOKE INSERT, UPDATE, DELETE, TRUNCATE ON ALL TABLES IN SCHEMA public FROM corpus_reader;

GRANT SELECT, INSERT, UPDATE, DELETE ON corpus_query_embed_cache TO corpus_cache_writer;
ALTER TABLE corpus_query_embed_cache OWNER TO corpus_cache_writer;

GRANT SELECT, INSERT, UPDATE, DELETE, TRUNCATE ON corpus_live_rulings TO corpus_ruling_sync;
GRANT SELECT ON corpus_releases TO corpus_ruling_sync;

GRANT SELECT, INSERT, UPDATE, DELETE ON corpus_releases, corpus_current, corpus_withdrawn,
                                         corpus_files, corpus_chunks, corpus_files_v2,
                                         corpus_chunks_v2, corpus_transitions TO corpus_writer;
GRANT SELECT ON corpus_live_rulings TO corpus_writer;

-- Bounded SECURITY DEFINER cache upsert owned by corpus_cache_writer (NOLOGIN).
CREATE OR REPLACE FUNCTION corpus_put_query_embed_cache(
  p_query_hash text,
  p_model text,
  p_dim integer,
  p_embedding halfvec(768),
  p_ttl_sec integer DEFAULT 604800
)
RETURNS void
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, public, pg_temp
AS $$
DECLARE
  v_excess integer;
BEGIN
  IF p_query_hash IS NULL OR octet_length(p_query_hash) <> 64 OR p_query_hash !~ '^[0-9a-f]{64}$' THEN
    RAISE EXCEPTION 'invalid query_hash' USING ERRCODE = '22023';
  END IF;
  IF p_model IS DISTINCT FROM 'gemini-embedding-001' THEN
    RAISE EXCEPTION 'unsupported embedding model: %', p_model USING ERRCODE = '22023';
  END IF;
  IF p_dim IS DISTINCT FROM 768 OR vector_dims(p_embedding) <> 768 THEN
    RAISE EXCEPTION 'embedding dim must be 768' USING ERRCODE = '22023';
  END IF;
  IF p_ttl_sec IS NULL OR p_ttl_sec < 60 OR p_ttl_sec > 2592000 THEN
    RAISE EXCEPTION 'ttl_sec out of bounds [60, 2592000]' USING ERRCODE = '22023';
  END IF;

  INSERT INTO public.corpus_query_embed_cache (query_hash, model, dim, embedding, hit_count, last_hit_at, expires_at)
  VALUES (p_query_hash, p_model, p_dim::smallint, p_embedding, 1, now(), now() + make_interval(secs => p_ttl_sec))
  ON CONFLICT (query_hash, model, dim) DO UPDATE
    SET embedding = EXCLUDED.embedding,
        hit_count = public.corpus_query_embed_cache.hit_count + 1,
        last_hit_at = now(),
        expires_at = now() + make_interval(secs => p_ttl_sec);

  SELECT GREATEST(count(*) - 50000, 0)::int INTO v_excess FROM public.corpus_query_embed_cache;
  IF v_excess > 0 THEN
    DELETE FROM public.corpus_query_embed_cache
     WHERE (query_hash, model, dim) IN (
       SELECT query_hash, model, dim
         FROM public.corpus_query_embed_cache
        ORDER BY last_hit_at ASC
        LIMIT v_excess
     );
  END IF;
END;
$$;
ALTER FUNCTION corpus_put_query_embed_cache(text, text, integer, halfvec(768), integer) OWNER TO corpus_cache_writer;
REVOKE ALL ON FUNCTION corpus_put_query_embed_cache(text, text, integer, halfvec(768), integer) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION corpus_put_query_embed_cache(text, text, integer, halfvec(768), integer) TO corpus_reader, corpus_writer;

-- RLS policies (MF-03, SF-02): keep exact existing policy names on v1 tables + FORCE RLS + writer policies!
ALTER TABLE corpus_files ENABLE ROW LEVEL SECURITY;
ALTER TABLE corpus_files FORCE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS corpus_files_reader_not_withdrawn ON corpus_files;
CREATE POLICY corpus_files_reader_not_withdrawn ON corpus_files
  FOR SELECT TO corpus_reader
  USING (corpus_is_path_eligible(release_id, path));
DROP POLICY IF EXISTS corpus_files_writer_all ON corpus_files;
CREATE POLICY corpus_files_writer_all ON corpus_files
  FOR ALL TO corpus_writer
  USING (true) WITH CHECK (true);

ALTER TABLE corpus_chunks ENABLE ROW LEVEL SECURITY;
ALTER TABLE corpus_chunks FORCE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS corpus_chunks_reader_not_withdrawn ON corpus_chunks;
CREATE POLICY corpus_chunks_reader_not_withdrawn ON corpus_chunks
  FOR SELECT TO corpus_reader
  USING (corpus_is_path_eligible(release_id, path));
DROP POLICY IF EXISTS corpus_chunks_writer_all ON corpus_chunks;
CREATE POLICY corpus_chunks_writer_all ON corpus_chunks
  FOR ALL TO corpus_writer
  USING (true) WITH CHECK (true);

ALTER TABLE corpus_files_v2 ENABLE ROW LEVEL SECURITY;
ALTER TABLE corpus_files_v2 FORCE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS corpus_files_v2_reader_not_withdrawn ON corpus_files_v2;
CREATE POLICY corpus_files_v2_reader_not_withdrawn ON corpus_files_v2
  FOR SELECT TO corpus_reader
  USING (corpus_is_path_eligible(release_id, path));
DROP POLICY IF EXISTS corpus_files_v2_writer_all ON corpus_files_v2;
CREATE POLICY corpus_files_v2_writer_all ON corpus_files_v2
  FOR ALL TO corpus_writer
  USING (true) WITH CHECK (true);

ALTER TABLE corpus_chunks_v2 ENABLE ROW LEVEL SECURITY;
ALTER TABLE corpus_chunks_v2 FORCE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS corpus_chunks_v2_reader_not_withdrawn ON corpus_chunks_v2;
CREATE POLICY corpus_chunks_v2_reader_not_withdrawn ON corpus_chunks_v2
  FOR SELECT TO corpus_reader
  USING (corpus_is_path_eligible(release_id, path));
DROP POLICY IF EXISTS corpus_chunks_v2_writer_all ON corpus_chunks_v2;
CREATE POLICY corpus_chunks_v2_writer_all ON corpus_chunks_v2
  FOR ALL TO corpus_writer
  USING (true) WITH CHECK (true);

-- MF-03, MF-05: SECURITY INVOKER single-roundtrip hybrid & lexical v2 search.
-- Uses single consistent operator (halfvec_ip_ops / <#>) across HNSW and re-rank.
-- Superseded is soft-demoted (0.55x); withdrawn/removed/same_as_redirect are hard-excluded.
CREATE OR REPLACE FUNCTION corpus_search_hybrid_v2(
  p_release_id text,
  p_root text DEFAULT 'all',
  p_mode text DEFAULT 'hybrid',
  p_query_vec halfvec(768) DEFAULT NULL,
  p_query_text text DEFAULT '',
  p_limit integer DEFAULT 20,
  p_per_doc_cap integer DEFAULT 3
)
RETURNS TABLE (
  path text,
  root text,
  start_line integer,
  end_line integer,
  sha256 text,
  chunk_sha256 text,
  source_class text,
  authority_tier smallint,
  heading text,
  score double precision,
  sem_score double precision,
  lex_tier text,
  ruling_state text,
  canonical_path text
)
LANGUAGE plpgsql
SECURITY INVOKER
SET search_path = pg_catalog, public
AS $$
DECLARE
  v_terms text[];
  v_n_terms integer;
  v_msm_min integer;
  v_tsq_strict tsquery;
  v_tsq_or tsquery;
  v_ann_k integer := GREATEST(COALESCE(p_limit, 20) * 8, 80);
  v_lex_k integer := GREATEST(COALESCE(p_limit, 20) * 6, 120);
  v_t1_count integer := 0;
  v_t2_count integer := 0;
  v_chosen_tier text := 'none';
BEGIN
  IF p_mode NOT IN ('hybrid', 'lexical') THEN
    RAISE EXCEPTION 'invalid search mode: %', p_mode USING ERRCODE = '22023';
  END IF;
  IF p_mode = 'hybrid' AND p_query_vec IS NULL THEN
    RAISE EXCEPTION 'p_query_vec required for hybrid mode' USING ERRCODE = '22023';
  END IF;
  IF p_limit IS NULL OR p_limit < 1 THEN
    p_limit := 20;
  END IF;
  IF p_per_doc_cap IS NULL OR p_per_doc_cap < 1 THEN
    p_per_doc_cap := 3;
  END IF;

  PERFORM set_config('hnsw.iterative_scan', 'relaxed_order', true);
  PERFORM set_config('hnsw.ef_search', '100', true);
  PERFORM set_config('hnsw.max_scan_tuples', '20000', true);

  -- Build deduplicated lexemes preserving Unicode words and dropping empty stopword-only terms before MSM.
  SELECT COALESCE(array_agg(DISTINCT w), ARRAY[]::text[]) INTO v_terms
    FROM unnest(regexp_split_to_array(lower(coalesce(p_query_text, '')), '[^[:alnum:]_]+')) AS w
   WHERE length(w) >= 2
     AND numnode(plainto_tsquery('english', w)) > 0;
  v_n_terms := COALESCE(array_length(v_terms, 1), 0);
  v_msm_min := CASE WHEN v_n_terms >= 2 THEN GREATEST(2, ceil(0.6 * v_n_terms)::int) ELSE 1 END;

  IF v_n_terms > 0 THEN
    v_tsq_strict := plainto_tsquery('english', array_to_string(v_terms, ' '));
    SELECT to_tsquery('english', string_agg(quote_literal(t), ' | ')) INTO v_tsq_or
      FROM unnest(v_terms) AS t;
    IF v_tsq_or IS NOT NULL AND numnode(v_tsq_or) = 0 THEN
      v_tsq_or := NULL;
    END IF;
  ELSIF length(trim(coalesce(p_query_text, ''))) > 0 THEN
    -- Stopword-only fallback using simple tokenization.
    SELECT COALESCE(array_agg(DISTINCT w), ARRAY[]::text[]) INTO v_terms
      FROM unnest(regexp_split_to_array(lower(coalesce(p_query_text, '')), '[^[:alnum:]_]+')) AS w
     WHERE length(w) >= 2;
    IF COALESCE(array_length(v_terms, 1), 0) > 0 THEN
      SELECT to_tsquery('simple', string_agg(quote_literal(t), ' | ')) INTO v_tsq_or
        FROM unnest(v_terms) AS t;
      v_n_terms := array_length(v_terms, 1);
    END IF;
  END IF;

  IF v_tsq_strict IS NOT NULL AND numnode(v_tsq_strict) > 0 THEN
    SELECT CASE WHEN EXISTS (
      SELECT 1 FROM corpus_chunks_v2 c
       WHERE c.release_id = p_release_id
         AND (p_root IS NULL OR p_root = 'all' OR c.root = p_root)
         AND corpus_is_path_eligible(c.release_id, c.path)
         AND c.tsv @@ v_tsq_strict
    ) THEN 1 ELSE 0 END INTO v_t1_count;
  END IF;

  IF v_t1_count > 0 THEN
    v_chosen_tier := 'strict_and';
  ELSIF v_n_terms >= 2 AND v_tsq_or IS NOT NULL THEN
    SELECT CASE WHEN EXISTS (
      SELECT 1 FROM corpus_chunks_v2 c
       WHERE c.release_id = p_release_id
         AND (p_root IS NULL OR p_root = 'all' OR c.root = p_root)
         AND corpus_is_path_eligible(c.release_id, c.path)
         AND c.tsv @@ v_tsq_or
         AND (
           SELECT count(*) FROM unnest(v_terms) AS t
            WHERE c.tsv @@ plainto_tsquery('english', t)
         ) >= v_msm_min
    ) THEN 1 ELSE 0 END INTO v_t2_count;
    IF v_t2_count > 0 THEN
      v_chosen_tier := 'relaxed_msm';
    ELSE
      v_chosen_tier := 'relaxed_or_fallback';
    END IF;
  ELSIF v_tsq_or IS NOT NULL THEN
    v_chosen_tier := 'relaxed_or_fallback';
  END IF;

  RETURN QUERY
  WITH vec_candidates AS (
    -- M6: Single distance operator ORDER BY ONLY (no tie-breaker columns) so PG17 uses HNSW index scan!
    SELECT c.chunk_id,
           -(c.embedding <#> p_query_vec)::double precision AS sim
      FROM corpus_chunks_v2 c
     WHERE p_mode = 'hybrid'
       AND c.release_id = p_release_id
       AND (p_root IS NULL OR p_root = 'all' OR c.root = p_root)
       AND corpus_is_path_eligible(c.release_id, c.path)
     ORDER BY c.embedding <#> p_query_vec
     LIMIT v_ann_k
  ),
  vec_ranked AS (
    SELECT vc.chunk_id,
           vc.sim,
           row_number() OVER (ORDER BY vc.sim DESC, c.path COLLATE "C", c.start_line) AS v_rank
      FROM vec_candidates vc
      JOIN corpus_chunks_v2 c ON c.release_id = p_release_id AND c.chunk_id = vc.chunk_id
  ),
  lex_ranked AS (
    SELECT sub.chunk_id,
           sub.l_rank,
           sub.tier_pen
      FROM (
        SELECT c.chunk_id,
               row_number() OVER (
                 ORDER BY ts_rank_cd(ARRAY[0.2, 0.4, 0.6, 1.0], c.tsv,
                            CASE WHEN v_chosen_tier = 'strict_and' THEN v_tsq_strict ELSE v_tsq_or END) DESC,
                          c.path COLLATE "C", c.start_line
               ) AS l_rank,
               CASE v_chosen_tier
                 WHEN 'strict_and' THEN 1.00
                 WHEN 'relaxed_msm' THEN 0.85
                 ELSE 0.70
               END::double precision AS tier_pen
          FROM corpus_chunks_v2 c
         WHERE c.release_id = p_release_id
           AND (p_root IS NULL OR p_root = 'all' OR c.root = p_root)
           AND corpus_is_path_eligible(c.release_id, c.path)
           AND (
             (v_chosen_tier = 'strict_and' AND c.tsv @@ v_tsq_strict)
             OR (v_chosen_tier = 'relaxed_msm' AND c.tsv @@ v_tsq_or AND (
                   SELECT count(*) FROM unnest(v_terms) AS t
                    WHERE c.tsv @@ plainto_tsquery('english', t)
                ) >= v_msm_min)
             OR (v_chosen_tier = 'relaxed_or_fallback' AND v_tsq_or IS NOT NULL AND c.tsv @@ v_tsq_or)
           )
      ) sub
     ORDER BY sub.l_rank
     LIMIT v_lex_k
  ),
  fused AS (
    SELECT COALESCE(v.chunk_id, l.chunk_id) AS chunk_id,
           v.sim AS sem_score,
           (COALESCE(1.0 / (60.0 + v.v_rank), 0.0)
            + COALESCE(l.tier_pen / (60.0 + l.l_rank), 0.0)) AS rrf_base
      FROM vec_ranked v
      FULL OUTER JOIN lex_ranked l ON l.chunk_id = v.chunk_id
  ),
  scored AS (
    SELECT c.path,
           c.root,
           c.start_line,
           c.end_line,
           c.sha256,
           c.chunk_sha256,
           c.source_class,
           c.authority_tier,
           c.heading,
           (f.rrf_base
            * c.chunk_quality::double precision
            * CASE c.authority_tier
                WHEN 1 THEN 1.15
                WHEN 2 THEN 1.05
                WHEN 3 THEN 1.00
                ELSE 0.90
              END
            * CASE WHEN r.ruling_state = 'superseded' THEN 0.55 ELSE 1.00 END
           ) AS final_score,
           f.sem_score,
           v_chosen_tier AS lex_tier,
           r.ruling_state,
           r.canonical_path
      FROM fused f
      JOIN corpus_chunks_v2 c ON c.release_id = p_release_id AND c.chunk_id = f.chunk_id
      LEFT JOIN corpus_live_rulings r ON r.path = c.path
     WHERE corpus_is_path_eligible(c.release_id, c.path)
  ),
  capped AS (
    SELECT s.*,
           row_number() OVER (PARTITION BY s.path ORDER BY s.final_score DESC, s.start_line) AS doc_rn
      FROM scored s
  )
  SELECT cp.path, cp.root, cp.start_line, cp.end_line, cp.sha256, cp.chunk_sha256,
         cp.source_class, cp.authority_tier, cp.heading, cp.final_score, cp.sem_score,
         cp.lex_tier, cp.ruling_state, cp.canonical_path
    FROM capped cp
   WHERE cp.doc_rn <= p_per_doc_cap
   ORDER BY cp.final_score DESC, COALESCE(cp.sem_score, -1.0) DESC, cp.path COLLATE "C", cp.start_line
   LIMIT p_limit;
END;
$$;
REVOKE ALL ON FUNCTION corpus_search_hybrid_v2(text, text, text, halfvec(768), text, integer, integer) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION corpus_search_hybrid_v2(text, text, text, halfvec(768), text, integer, integer) TO corpus_reader, corpus_writer;

COMMIT;
