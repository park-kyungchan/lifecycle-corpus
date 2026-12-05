---
title: "Documentation | Pipeline Builder Expressions > Get timestamps for scene frames"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/getTimestampsForSceneFramesV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Get timestamps for scene frames

> Supported in: Batch

Get the timestamps and scene scores for detected scene frame transitions in the video.

**Expression categories:** Media

## Declared arguments

* **Media reference:** The video from which scene frame timestamps are extracted.<br>*Expression\<Media reference>*
* *optional* **Scene sensitivity:** Controls how easily scene changes are detected. Higher sensitivity detects more subtle transitions.<br>*Enum\<Less sensitive, More sensitive, Standard>*

**Output type:** *Array\<Struct\<timestamp:String, scene\_score:String>>*
