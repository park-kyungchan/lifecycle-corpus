#!/usr/bin/env python3
"""Rate-limited, resumable Vertex AI YouTube batch transcriber for DevCon 5."""

import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

PROJECT_ID = "gen-lang-client-0324421129"
MODEL = "gemini-3.8-flash"
ENDPOINT = (
    f"https://aiplatform.googleapis.com/v1/projects/{PROJECT_ID}"
    f"/locations/global/publishers/google/models/{MODEL}:generateContent"
)

BASE_DIR = Path("/home/palantirkc/work/palantir-devcon5")
MANIFEST_PATH = BASE_DIR / "manifest.json"
CHUNKS_DIR = BASE_DIR / "chunks"
TRANSCRIPTS_DIR = BASE_DIR / "transcripts"
STATUS_PATH = BASE_DIR / "status.json"

CHUNK_SEC = 240
OVERLAP_SEC = 10
SINGLE_SHOT_MAX_SEC = 300
INTER_REQUEST_SLEEP_SEC = 12.0
TOKEN_REFRESH_SEC = 1500  # 25 minutes
RETRY_DELAYS = [60, 120, 240, 300, 600, 900]

PROMPT_FULL = (
    "Transcribe every single spoken word in this video verbatim in English, "
    "from the very beginning to the very end, without summarizing, paraphrasing, "
    "or omitting anything. Include [MM:SS] timestamps (or [HH:MM:SS] if >= 1 hour) "
    "and speaker labels where identifiable (e.g., [MM:SS] Speaker: ... or - [MM:SS] ...). "
    "Do not invent words beyond what is actually spoken."
)

PROMPT_SEGMENT = (
    "Transcribe every single spoken word in this video segment ({start}s to {end}s) "
    "verbatim in English, without summarizing, paraphrasing, or omitting anything. "
    "Include [MM:SS] timestamps matching the video's actual elapsed timeline "
    "(starting around {start_ts}), and speaker labels where identifiable. "
    "Do not invent or extrapolate words beyond what is actually spoken in this segment."
)


def fmt_ts(sec: int) -> str:
    m, s = divmod(max(0, sec), 60)
    h, m = divmod(m, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def parse_line_ts(line: str) -> int | None:
    m = re.search(r"\[(\d{1,2}):(\d{2})(?::(\d{2}))?\]", line)
    if not m:
        return None
    if m.group(3) is not None:
        return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
    return int(m.group(1)) * 60 + int(m.group(2))


class TokenManager:
    def __init__(self) -> None:
        self.token = ""
        self.fetched_at = 0.0

    def get(self, force: bool = False) -> str:
        now = time.time()
        if force or not self.token or (now - self.fetched_at) >= TOKEN_REFRESH_SEC:
            self.token = subprocess.check_output(
                ["gcloud", "auth", "application-default", "print-access-token"],
                text=True,
            ).strip()
            self.fetched_at = now
        return self.token


def build_chunks(duration_sec: int) -> list[tuple[int | None, int | None]]:
    if duration_sec <= SINGLE_SHOT_MAX_SEC:
        return [(None, None)]
    chunks = []
    start = 0
    step = CHUNK_SEC - OVERLAP_SEC
    while start < duration_sec:
        end = min(start + CHUNK_SEC, duration_sec + 5)
        chunks.append((start, end))
        if end >= duration_sec:
            break
        start += step
    return chunks


def call_vertex(
    token_mgr: TokenManager, video_url: str, start: int | None, end: int | None
) -> dict:
    part: dict = {
        "fileData": {"fileUri": video_url, "mimeType": "video/mp4"},
    }
    if start is not None and end is not None:
        part["videoMetadata"] = {"startOffset": f"{start}s", "endOffset": f"{end}s"}
        prompt = PROMPT_SEGMENT.format(start=start, end=end, start_ts=fmt_ts(start))
    else:
        prompt = PROMPT_FULL

    payload = {
        "contents": [{"role": "user", "parts": [part, {"text": prompt}]}],
        "generationConfig": {
            "mediaResolution": "MEDIA_RESOLUTION_LOW",
            "thinkingConfig": {"thinkingLevel": "LOW"},
            "maxOutputTokens": 8192,
        },
    }
    data = json.dumps(payload).encode("utf-8")

    for attempt in range(len(RETRY_DELAYS) + 1):
        tok = token_mgr.get(force=(attempt > 0))
        req = urllib.request.Request(
            ENDPOINT,
            data=data,
            headers={
                "Authorization": f"Bearer {tok}",
                "x-goog-user-project": PROJECT_ID,
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", "ignore")
            if e.code == 401 and attempt < len(RETRY_DELAYS):
                token_mgr.get(force=True)
                time.sleep(5)
                continue
            if e.code in (429, 500, 502, 503, 504) and attempt < len(RETRY_DELAYS):
                delay = RETRY_DELAYS[attempt]
                print(
                    f"  [retry {attempt+1}] HTTP {e.code}, sleeping {delay}s: {err_body[:180]}",
                    flush=True,
                )
                time.sleep(delay)
                continue
            raise RuntimeError(f"HTTP {e.code}: {err_body[:400]}")
        except Exception as e:
            if attempt < len(RETRY_DELAYS):
                delay = RETRY_DELAYS[attempt]
                print(
                    f"  [retry {attempt+1}] {type(e).__name__}: {e}, sleeping {delay}s",
                    flush=True,
                )
                time.sleep(delay)
                continue
            raise

        cand = body.get("candidates", [{}])[0]
        finish = cand.get("finishReason")
        usage = body.get("usageMetadata", {})
        mods = {
            d.get("modality"): d.get("tokenCount", 0)
            for d in usage.get("promptTokensDetails", [])
        }
        parts = cand.get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts).strip()

        if mods.get("AUDIO", 0) <= 0 or mods.get("VIDEO", 0) <= 0 or not text:
            if attempt < len(RETRY_DELAYS):
                delay = RETRY_DELAYS[attempt]
                print(
                    f"  [retry {attempt+1}] missing media tokens/text mods={mods} finish={finish}, sleeping {delay}s",
                    flush=True,
                )
                time.sleep(delay)
                continue
            raise RuntimeError(f"Invalid response mods={mods} finish={finish} len={len(text)}")

        if finish != "STOP":
            print(f"  [warn] finishReason={finish} (len={len(text)})", flush=True)

        return {
            "start": start,
            "end": end,
            "finishReason": finish,
            "usage": usage,
            "text": text,
        }

    raise RuntimeError("Exhausted retries")


def stitch_chunks(chunk_results: list[dict]) -> str:
    if len(chunk_results) == 1:
        return chunk_results[0]["text"]

    out_lines: list[str] = []
    last_ts = -1

    for idx, ch in enumerate(chunk_results):
        lines = ch["text"].splitlines()
        if idx == 0:
            for ln in lines:
                out_lines.append(ln)
                ts = parse_line_ts(ln)
                if ts is not None:
                    last_ts = max(last_ts, ts)
            continue

        kept: list[str] = []
        passing = False
        for ln in lines:
            ts = parse_line_ts(ln)
            if not passing:
                if ts is None:
                    continue
                if ts > last_ts:
                    passing = True
                    kept.append(ln)
                    last_ts = ts
            else:
                kept.append(ln)
                if ts is not None:
                    last_ts = max(last_ts, ts)

        # Fallback if chunk timestamps didn't advance cleanly
        if not kept:
            out_lines.append(
                f"\n<!-- segment {fmt_ts(ch['start'])}-{fmt_ts(ch['end'])} (untrimmed overlap) -->"
            )
            kept = lines
            for ln in lines:
                ts = parse_line_ts(ln)
                if ts is not None:
                    last_ts = max(last_ts, ts)

        out_lines.extend(kept)

    return "\n".join(out_lines).strip()


def probe_duration(token_mgr: "TokenManager", url: str, vid: str) -> int:
    """Find the length of a video whose duration is unknown, by reading chunks until the speech ends."""
    d = CHUNKS_DIR / vid
    d.mkdir(parents=True, exist_ok=True)
    start = 0
    step = CHUNK_SEC - OVERLAP_SEC
    last_ts = 0
    while start < 4 * 3600:
        end = start + CHUNK_SEC
        c_path = d / f"chunk_{start // step:02d}_{start}s_{end}s.json"
        if c_path.exists():
            res = json.loads(c_path.read_text(encoding="utf-8"))
        else:
            try:
                res = call_vertex(token_mgr, url, start, end)
            except RuntimeError as exc:
                if "HTTP 400" in str(exc) and last_ts:
                    break
                raise
            c_path.write_text(json.dumps(res, indent=2), encoding="utf-8")
            time.sleep(INTER_REQUEST_SLEEP_SEC)
        tss = [t for t in (parse_line_ts(l) for l in res["text"].splitlines()) if t is not None]
        mx = max(tss) if tss else 0
        if mx > last_ts:
            last_ts = mx
        if not tss or mx < start + 30:
            break
        start += step
    return last_ts + 2


def main() -> None:
    CHUNKS_DIR.mkdir(parents=True, exist_ok=True)
    TRANSCRIPTS_DIR.mkdir(parents=True, exist_ok=True)

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    token_mgr = TokenManager()

    total_videos = len(manifest)
    for v in manifest:
        if not v.get("duration_sec"):
            v["duration_sec"] = probe_duration(token_mgr, v["url"], v["video_id"])
            v["duration"] = fmt_ts(v["duration_sec"]).lstrip("0").lstrip(":") if v["duration_sec"] < 3600 else fmt_ts(v["duration_sec"])
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    total_chunks = sum(len(build_chunks(v["duration_sec"])) for v in manifest)
    done_chunks = 0
    done_videos = 0
    errors: list[dict] = []

    def write_status(current: str = "") -> None:
        STATUS_PATH.write_text(
            json.dumps(
                {
                    "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "total_videos": total_videos,
                    "done_videos": done_videos,
                    "total_chunks": total_chunks,
                    "done_chunks": done_chunks,
                    "current": current,
                    "errors": errors,
                },
                indent=2,
            ),
            encoding="utf-8",
        )

    for item in manifest:
        ev = item["event"]
        idx = item["index"]
        vid = item["video_id"]
        url = item["url"]
        dur_str = item["duration"]
        dur_sec = item["duration_sec"]
        title = item["title"]

        out_md = TRANSCRIPTS_DIR / f"{ev}-{idx:02d}-{vid}.md"
        v_chunk_dir = CHUNKS_DIR / vid
        v_chunk_dir.mkdir(parents=True, exist_ok=True)
        chunks = build_chunks(dur_sec)

        chunk_results: list[dict] = []
        v_failed = False

        for c_idx, (s, e) in enumerate(chunks):
            label = f"{s}s_{e}s" if s is not None else "full"
            c_path = v_chunk_dir / f"chunk_{c_idx:02d}_{label}.json"

            if c_path.exists():
                cached = json.loads(c_path.read_text(encoding="utf-8"))
                chunk_results.append(cached)
                done_chunks += 1
                continue

            write_status(f"{ev}-{idx:02d} {vid} chunk {c_idx+1}/{len(chunks)} ({label})")
            print(
                f"[{done_chunks+1}/{total_chunks}] {ev}-{idx:02d} {vid} ({dur_str}) chunk {c_idx+1}/{len(chunks)} [{label}]",
                flush=True,
            )
            try:
                res = call_vertex(token_mgr, url, s, e)
                c_path.write_text(json.dumps(res, indent=2), encoding="utf-8")
                chunk_results.append(res)
                done_chunks += 1
            except Exception as exc:
                msg = f"{ev}-{idx:02d} {vid} chunk {c_idx}: {exc}"
                print(f"  [ERROR] {msg}", flush=True)
                errors.append({"video_id": vid, "chunk": c_idx, "error": str(exc)})
                v_failed = True
                if "HTTP 429" in str(exc) or "RESOURCE_EXHAUSTED" in str(exc):
                    write_status("STOPPED: quota exhausted; rerun to resume")
                    print("QUOTA_STOP", flush=True)
                    sys.exit(2)
                break

            time.sleep(INTER_REQUEST_SLEEP_SEC)

        if not v_failed and len(chunk_results) == len(chunks):
            stitched = stitch_chunks(chunk_results)
            total_in = sum(c["usage"].get("promptTokenCount", 0) for c in chunk_results)
            total_out = sum(c["usage"].get("candidatesTokenCount", 0) for c in chunk_results)
            md_text = (
                f"# {title}\n\n"
                f"- **Event**: `{ev}` (#{idx})\n"
                f"- **URL**: {url}\n"
                f"- **Duration**: `{dur_str}` (`{dur_sec}`s)\n"
                f"- **Model**: `{MODEL}` (Vertex AI, `chunks={len(chunks)}`, `input_tokens={total_in}`, `output_tokens={total_out}`)\n\n"
                f"---\n\n"
                f"{stitched}\n"
            )
            out_md.write_text(md_text, encoding="utf-8")
            done_videos += 1
            write_status(f"completed {ev}-{idx:02d} {vid}")
            print(
                f"  -> Saved {out_md.name} ({len(stitched)} chars, in={total_in}, out={total_out})",
                flush=True,
            )

    write_status("finished")
    print(
        f"BATCH_DONE videos={done_videos}/{total_videos} chunks={done_chunks}/{total_chunks} errors={len(errors)}",
        flush=True,
    )
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
