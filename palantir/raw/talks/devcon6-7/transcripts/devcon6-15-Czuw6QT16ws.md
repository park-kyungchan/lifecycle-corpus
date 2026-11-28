# Feature Release: Native SQL, Widget Controls & Visual Rebasing in Workshop | DevCon 6

- **Event**: `devcon6` (#15)
- **URL**: https://www.youtube.com/watch?v=Czuw6QT16ws
- **Duration**: `1:11` (`71`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=6476`, `output_tokens=366`)

---

- [00:00] Hi, I'm Landon. I'm a group lead here at Palantir, and today, I'm going to talk about a few features that we're launching for Workshop. First up, we have SQL in Workshop. Everyone's been asking for it, and it's finally here. This is based on our upcoming - [00:13] SQL ontology functions, and you can basically add a SQL variable directly to your workshop. Of course, you can prompt an LLM to do that for you, as well. - [00:23] Next, we have widget display optimization. It's a niche feature, but for the people that need it, you know you need it. Here, you can directly control the mount and unmount behavior, in React terms, that is, of your widgets. So you can, uh, preemptively mount them - [00:36] at page load or make sure that you're reclaiming resources by proactively unmounting them or keep them around if you need them to reload quickly. Finally, we have an improved branching and rebasing UX within Workshop. - [00:47] Under the hood, Workshop is just a JSON blob, and it used to be the case that rebasing a branch required users to read and compare that JSON line by line. The power of Workshop is that it's a no-code app. So we've made branching no-code, as well. You can now visually review branch rebase changes, - [01:02] and you can review the changes directly in the UI where those config changes normally happen, which makes it really intuitive to review. Really excited for you to try these features.
