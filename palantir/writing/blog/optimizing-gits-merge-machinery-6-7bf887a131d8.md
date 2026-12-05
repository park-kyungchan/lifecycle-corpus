---
title: "Optimizing Git’s Merge Machinery, #6"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/optimizing-gits-merge-machinery-6-7bf887a131d8"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2021-09-20"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "33211b10661621a510ae5f47bf0557150f9ed3517dbbd14e33bc34ed1421f50c"
raw_url: "https://web.archive.org/web/20250507110333id_/https://blog.palantir.com/optimizing-gits-merge-machinery-6-7bf887a131d8?gi=15ee9ea9ef2d"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Optimizing Git’s Merge Machinery, #6

Author: Palantir
Published: Sep 20, 2021

*Editor’s note: This is the sixth and final post in a series by a Palantir Software Engineer on scaling Git’s merge and rename detection machinery. Click to read the* [*first*](https://medium.com/palantir/optimizing-gits-merge-machinery-1-127ceb0ef2a1)*,* [*second*](https://medium.com/palantir/optimizing-gits-merge-machinery-2-d81391b97878)*,* [*third*](https://blog.palantir.com/optimizing-gits-merge-machinery-3-2dc7c7436978)*,* [*fourth*](https://palantir.medium.com/optimizing-gits-merge-machinery-part-iv-5bbc4703d050)*, and* [*fifth*](https://blog.palantir.com/optimizing-gits-merge-machinery-part-v-46ff3710633e) *blog posts.*

![](https://miro.medium.com/v2/resize:fit:1400/1*FfU0MkhHj3psx40JiAmTpQ.jpeg)

The [first post](https://medium.com/palantir/optimizing-gits-merge-machinery-1-127ceb0ef2a1) in this series included some background information on how the Git merge machinery works and why I have worked on optimizing and rewriting it. That background may be helpful in understanding some parts of this post. However, unlike the previous posts, this one doesn’t delve into the intricacies of merges. While the earlier posts used clever ideas that exploited various properties of merges to reduce the work required, this post instead looks at more traditional, straightforward optimizations. Also, unlike the previous posts centered around specific themes that each took a fair amount of effort to explain, this post will include optimizations that are pretty easy to explain and group them into a single post.

## Large optimizations

First, let’s take a look at the optimizations, grouped into two categories:

### Fundamental changes in merge-ort design

Fundamental to Git is an in-memory data structure mirroring the index (i.e., the `.git/index` file). It’s just an array of entries for each path tracked in the repository, sorted by pathname. This data structure was at the heart of merge-recursive and most of the rest of the Git codebase. In the [fifth](https://blog.palantir.com/optimizing-gits-merge-machinery-part-v-46ff3710633e) blog post, I discussed how the in-memory index data structure would have prevented trivial directory resolutions; here, I discuss how it also caused some performance problems for merges.

The fact that the in-memory index is an array makes for fast iteration and relatively fast searching (O(log N)) but is somewhat slow for insertion/removal since O(N) items will have to shift. Usually, that isn’t much of a problem because it’s an array of pointers, and shifting lots of pointers can be done relatively cheaply (using the [memmove()](https://man7.org/linux/man-pages/man3/memmove.3.html) function, which is likely optimized for the system). Also, the initial iteration traverses all three trees simultaneously, adding multiple entries for each path when there is a conflict. The initial traversal takes care to only insert entries at the end of the array. The combination of these characteristics mean that most merges will only have a small number of insertions and removals to handle.

However, if there are lots of three-way content merges needed (and they resolve cleanly, so the three conflicting entries will be removed and a new entry put in their place), or if there are a lot of renames (causing paths to need to be removed and added elsewhere in the array), then we may have O(N) insertions and/or removals that we need to make. Since each of those is O(N), we spend O(N^2) time shifting elements in the array.

The second problem with the old algorithm came from a low-level function named `unpack_trees()`. This function would walk one or more trees simultaneously to create or update an in-memory index and invoke various callbacks. This design was very useful for commands such as checkout or reset. In simple cases, it also provided what looked like a solid foundation for merging (because it would only need a “few simple fix-ups for special cases”). In reality, the information provided in this scheme was insufficient for the needs of a merging algorithm. Merges need more data and the ability to change traversal orders with deferring and skipping of subtrees entirely, mainly to handle renames well. My early attempts to tweak all the tricky logic in unpack_trees() to address the extra requirements eventually made me realize that we just needed a different abstraction entirely for merge-ort. Since merge-recursive was built on top of unpack_trees(), it did have functions that would re-iterate trees either entirely (to search for specific information, e.g., directory/file conflicts) or re-traverse from the top-level tree down to individual paths (e.g., as done for every rename), to collect more information. That was expensive and we wanted to avoid that expense in merge-ort.

merge-ort avoided both the above problems by side-stepping the in-memory index and any use of unpack_trees(). merge-ort was written to create a new merge result as a tree (which possibly included files with conflict markers if the merge had conflicts) without touching the working tree or index. Only after the merge result will merge-ort use the checkout logic to move from the current tree to the merge result. This design avoided the quadratic behavior from the insertions and removals of index entries and the numerous expensive mini-tree traversals done by merge-recursive. I believe these two improvements were responsible for the lion’s share of the speedup seen between the starting point for merge-recursive and the starting point for merge-ort:

```
                     merge-recursive           merge-ort
  mega-renames:   5964.031 s ± 10.459 s  5504.231 s ±  5.150 s
```

As a reminder, the “mega-renames” test case involved rebasing 35 commits across a branch with about 26,000 renames. This speedup technically also includes numerous “micro-optimizations” listed in the section below. However, they are subsecond optimizations, so nearly all of the speedup above came from the two big optimizations of skipping quadratic array entry shifts and avoiding additional tree re-traversals. From the above results, these two optimizations provide a savings of nearly 459.8 seconds or 7.66 minutes. See commit [557ac0350d](https://git.kernel.org/pub/scm/git/git.git/commit/?id=557ac0350d) (merge-ort: begin performance work; instrument with trace2_region_* calls, 2021–01–23) if you want to read about other test cases and how far ahead of merge-recursive merge-ort started on those other test cases too.

### Prefetching missing objects in batches for partial clones

The next optimization will only benefit folks using partial clones, but it’s a pretty substantial optimization for them. Partial clones operate by only downloading a partial or incomplete set of objects. Typically, it skips all the files and downloads the trees, commits, and tags with the associated branch names and the commits they point to. Then, when any operation needs to access certain files, it will download them on the fly from the original repository.

The fallback code to ensure partial clones works will download any given object the first time it is accessed by any Git command, which can result in many objects being downloaded in separate connections to the server, one at a time. Using separate sequential connections for each needed object can be slow. It is helpful if operations that will need many objects can first do some computation to determine which objects it will need and then call a function to prefetch all those objects.

A few years ago, Jonathan Tan from Google [added such prefetch functionality to the rename detection logic](https://git.kernel.org/pub/scm/git/git.git/commit/?id=7fbbcb21b1). However, after the optimizations in my [first](https://medium.com/palantir/optimizing-gits-merge-machinery-1-127ceb0ef2a1), [second](https://medium.com/palantir/optimizing-gits-merge-machinery-2-d81391b97878), [third](https://blog.palantir.com/optimizing-gits-merge-machinery-3-2dc7c7436978), and [fourth](https://palantir.medium.com/optimizing-gits-merge-machinery-part-iv-5bbc4703d050) blog posts, we often need far fewer objects to complete rename detection. That provided an opportunity to modify the prefetch logic in rename detection first to do a more limited set of prefetching and then fall back to the more thorough prefetching only in cases that needed it. This modification could potentially increase download operations but often significantly reduce the number of objects downloaded.

While at it, I also added some prefetching to merge-ort for the three-way content merges to further reduce the number of download operations.

The combination yielded some pretty impressive results in a partial clone:

```
Number of `git fetch` ops during rebase                     Before Series   After Series
merge-recursive:          62              63
merge-ort:                30              20
     Number of objects fetched during rebase                     Before Series   After Series
merge-recursive:         11423          11423
merge-ort:               11391             63
```

See the [upstream thread discussing this optimization](https://lore.kernel.org/git/pull.969.git.1622856485.gitgitgadget@gmail.com/) if you want to see more details. In particular, these results got Microsoft talking about potentially enabling rename detection for their big monorepos. Their monorepos have more than 25 times as many files as the Linux kernel, forcing them to need partial clones, sparse checkouts, and [a pile of special configurations](https://devblogs.microsoft.com/devops/introducing-scalar/) to make things function well. One of those things was turning off rename detection because it was too costly for them. Being able to show somebody that far fewer files would be needed with these new algorithms has them talking about enabling it again.

## Micro-optimizations

There was a long list of micro-optimizations, which include all the sub-second optimizations I made. These ranged in magnitude from hundreds to tens of milliseconds to even just a few milliseconds. There were also some for which I didn’t even have measurements (e.g., because it was part of the basic rewrite and I didn’t have a way to test just that item in isolation). I won’t discuss all these micro-optimizations in detail but will provide links in many cases if you want to dive deeper.

### Small stuff baked into the merge-ort design

- Avoid unconditional dropping and re-reading of the index
- Avoid re-comparing hashes (cached in match_masks)
- Reduce the size of the (heavily used) merged_info struct by eight bytes, identified by [pahole](https://lwn.net/Articles/335942/)

### diffcore-rename optimizations

- [b970b4ef62](https://git.kernel.org/pub/scm/git/git.git/commit/?id=b970b4ef62) (diffcore-rename: simplify and accelerate register_rename_src())
- [9db2ac5616](https://git.kernel.org/pub/scm/git/git.git/commit/?id=9db2ac5616) (diffcore-rename: accelerate rename_dst setup)
- [350410f6b1](https://git.kernel.org/pub/scm/git/git.git/commit/?id=350410f6b1) (diffcore-rename: remove unnecessary duplicate entry checks)

### hashmap/strmap optimizations

- [33f20d8217](https://git.kernel.org/pub/scm/git/git.git/commit/?id=33f20d8217) (hashmap: introduce a new hashmap_partial_clear())
- [6ccdfc2a20](https://git.kernel.org/pub/scm/git/git.git/commit/?id=6ccdfc2a20) (strmap: enable faster clearing and reusing of strmaps)
- [23a276a9c4](https://git.kernel.org/pub/scm/git/git.git/commit/?id=23a276a9c4) (strmap: take advantage of FLEXPTR_ALLOC_STR when relevant)
- [a208ec1f0b](https://git.kernel.org/pub/scm/git/git.git/commit/?id=a208ec1f0b) (strmap: enable allocations to come from a mem_pool)

### Using memory pools

- [f239fff4c1](https://git.kernel.org/pub/scm/git/git.git/commit/?id=f239fff4c1) (merge-ort: store filepairs and filespecs in our mem_pool, 2021–02–04)
- [6697ee01b5](https://git.kernel.org/pub/scm/git/git.git/commit/?id=6697ee01b5) (merge-ort: switch our strmaps over to using memory pools, 2021–02–04)
- [fa0e936fbb](https://git.kernel.org/pub/scm/git/git.git/commit/?id=fa0e936fbb) (diffcore-rename: use a mem_pool for exact rename detection’s hashmap, 2021–02–04)

### Miscellaneous minor optimizations

- [092e5115d1](https://git.kernel.org/pub/scm/git/git.git/commit/?id=092e5115d1) (merge-ort: reuse path strings in pool_alloc_filespec, 2021–02–04)
- [5a3743da32](https://git.kernel.org/pub/scm/git/git.git/commit/?id=5a3743da32) (merge-ort: replace string_list_df_name_compare with faster alternative, 2021–06–08)

### The combined effect of micro-optimizations

As noted above, several of these optimizations were in the initial timings. For several of them, clicking on the links will provide some details about performance improvements. However, for those closely following all six blog posts in this series, there are two sets of micro-optimizations that I’d like to call out. First, the replacement of string_list_df_name_compare was submitted in the middle of the other optimizations from the other blog posts and made the following difference:

```
                     Before Series            After Series
mega-renames:      10.127 s ±  0.073 s      9.419 s ±  0.107 s
```

The four optimizations before it (the use of memory pools and reusing path strings) were submitted at the end of all other optimizations and made the following difference:

```
                     Before Series           After Series
mega-renames:      1.076 s ±  0.015 s     661.8 ms ±  5.9 ms
```

## Preview-only optimizations (not merge or rename detection related)

Some optimizations will not yet be available in released versions of Git but foreshadow future work.

The machinery for applying a sequence of patches (for either rebasing, cherry-picking, or reverting) is in sequencer.c. Since no merge backend could operate without updating the working tree as it went, sequencer was built with that as a hard assumption — in a way that permeates the code. Further, since all the sequencer logic originally existed as shell scripts that were migrated over time to C, it also had assumptions about re-reading and verifying the state with each patch and still has a design that forks several subprocesses.

The rebasing machinery also has a multitude of checks which could be viewed as part feature, part attempt to workaround slowness in the former merge machinery. Even though these checks originally had performance as their goal, they can be particularly slow and painful in very large repositories and/or when using partial clones.

Trying to change all this was a significant undertaking that was out of scope for my initial work. As a result, I created a simple `fast-rebase` tool with very limited applicability (and in particular would error out if it hit conflicts) but was designed to operate very quickly and show the possibilities for Git’s rebase and cherry-pick. In particular, `fast-rebase` would:

- avoid updating working-tree/index with every intermediate patch
- avoid reading/writing rebase metadata until conflict or other stopping points
- avoid checking index matches HEAD with every patch being rebased; do it at the start only
- avoid unnecessary process forking (a side-effect of the original shell-script design)
- avoid per-commit hooks that were only triggered due to a design accident of history
- avoid unnecessary history traversals (from various can-fast-forward and is-linear-history checks) and patch inspections of commits not being rebased (due to `--no-reapply-cherry-picks` being the historical default)

These changes add up to about six seconds of execution time, which may not sound like a lot, but is when you compare it to the final optimization results we achieved on the “mega-renames” test case, as shown below.

## Overall Results

Here I’d like to look at the overall improvements achieved across all optimizations, from where the old merge algorithm started (using Git version 2.30.0). I’ll include a few more test cases as well (note that “no-renames” was a misnomer; it should have been “few-renames”), which are explained in more detail [here](https://git.kernel.org/pub/scm/git/git.git/commit/?id=557ac0350d).

For each of the three test cases, I’ll provide the original timings using the old merge algorithm (merge-recursive), how much merge-recursive improved (as a side effect of optimizing the new merge algorithm, merge-ort), what kind of timings we would have gotten with a theoretical implementation that replaced the rename detection code with an infinitely parallelized version (i.e., an implementation where rename detection was instantaneous), and what timings I achieved with the new merge algorithm.

In each case, you can see that I did far better than the infinitely parallelized rename detection version because I optimized things other than rename detection. I also include the relative speedup factors achieved for each of the three cases:

```
                              Timings
                                          Infinite
                 merge-       merge-     Parallelism
                recursive    recursive    of rename    merge-ort
                 v2.30.0      current     detection     current
                ----------   ---------   -----------   ---------
no-renames:       18.912 s    18.030 s     11.699 s     198.3 ms
mega-renames:   5964.031 s   361.281 s    203.886 s     661.8 ms
just-one-mega:   149.583 s    11.009 s      7.553 s     264.6 ms
                           Speedup factors                                          Infinite
                 merge-       merge-     Parallelism
                recursive    recursive    of rename
                 v2.30.0      current     detection    merge-ort
                ----------   ---------   -----------   ---------
no-renames:         1           1.05         1.6           95
mega-renames:       1          16.5         29           9012
just-one-mega:      1          13.6         20            565
```

However, note that without the “preview only” optimizations, the mega-renames test case would have been ~10x slower, still faster than the infinitely parallelized rename detection case, but not quite as quick as shown above. So there’s still work to do, but outside of the rename detection logic and merge machinery.

Many of the optimizations in this post already appear in released versions of Git, accessible via passing the `--strategy ort` option to merge/rebase/cherry-pick or by setting `git config --global pull.twohead ort` (lame configuration option name due to backward compatibility). Other than the “Preview only” ones, the remaining optimizations will appear in Git 2.34 in late 2021.

## Special Thanks — Reviewers

Based on my experience, the Git project has more thorough code reviews than other projects. I think it’s a wonderful thing, but it does mean that landing code changes in Git upstream require an awful lot of work by people who are not the original code authors. (For context, *after* I got the new merge backend fully working *and* optimized, it took me a whole year to get it all submitted upstream…despite having sent numerous preparatory patches and cleanups upstream before that time.) These reviewers often manage to make the code much better than how it started.

That is certainly true here; the code is cleaner, more portable, more future-proof, faster (the reviewers did manage to find and suggest a couple additional [minor](https://lore.kernel.org/git/CABPp-BGL+OrWtuh4tDLA2e-XHw0=zkMCitb46jOkO_5d+vJtkw@mail.gmail.com/) [optimizations](https://lore.kernel.org/git/20201030141233.GE3277724@coredump.intra.peff.net/), and ask the right questions to help me catch where [an optimization wasn’t quite fully active](https://lore.kernel.org/git/pull.859.v2.git.1620094339.gitgitgadget@gmail.com/) but should have been), and just all around better. And so, I’d like to thank the many folks who put time into reviewing the hundreds of patches involved in all the work from these six blog posts. I’m certain I’ll miss a few folks (sorry!), because there were so many spread over the years behind these efforts. In alphabetical order, except for one I want to call out at the end, the folks who helped review patches (none of whom share an employer with me) include:

- Eric Sunshine
- Jeff King
- Johannes Schindelin
- Jonathan Tan
- Junio Hamano
- René Scharfe
- Taylor Blau
- Ævar Arnfjörð Bjarmason

And I want to give a huge thanks to [**Derrick Stolee**](https://stolee.dev/).

Derrick single-handedly reviewed nearly all merge-ort and diffcore-rename patches. Most folks will pick and choose some patches here and there to review (I certainly do that), but Derrick reviewed nearly everything once I was past the cleanup of merge-recursive and test-suite preparation stages. He jumped in when I started submitting patches for the new merge algorithm and kept with it the whole way through.

## Author

[Elijah Newren](https://github.com/newren)
