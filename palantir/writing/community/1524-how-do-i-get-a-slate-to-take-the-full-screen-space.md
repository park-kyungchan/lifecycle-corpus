---
title: "How do I get a Slate to take the full screen space?"
source_url: "https://community.palantir.com/t/1524"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cca5640f5e3e7fe1ddd3d6b5aa6e08c39f2b290c2bbe760802756b9f29c28b20"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I get a Slate to take the full screen space?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-11T16:44:32.678Z updated=2024-10-11T16:44:32.678Z -->

I have a Slate and I want to display it in full screen in a Workshop app, via the iframe widget.

I want to make my Slate responsive.

How can I make slate to take the “full space” it can take ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-11T16:54:10.570Z updated=2025-06-11T08:31:20.200Z -->

You will need a few pieces, in Slate, namely:

- One parent container that will hold all the rest of the Slate

- The child if any in the container

Then, you need to:

1. Drop the below CSS content in the CSS configuration of your Slate instance

```

// Utility Classes
// ===============

.u-posFullScreen {
	position : absolute !important;
	top      : 0 !important;
	bottom   : 0 !important;
	left     : 0 !important;
	right    : 0 !important;
}

.u-fluidSize {
	height : auto !important;
	width  : auto !important;
}

// 
// Expand the Slate document canvas to take up
// the full screen.
// 
sl-app-canvas .canvas-body {
	
	// Position
	.u-posFullScreen();
	
	// Box Model
	.u-fluidSize();
	
	// Miscellaneous
	overflow : hidden !important;
}

// 
// Expand the app container to take up the
// full screen.
// 
#widget-w_container {
	
	// Position
	.u-posFullScreen();
	
	// Box Model
	.u-fluidSize();
}

```

1. Make sure the name of the parent container matches what is in the CSS configuration

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/31bbb7216de9492beefdc736d903e815783910e0_2_690x382.png)image995×552 60.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/31bbb7216de9492beefdc736d903e815783910e0.png)

1. Make the parent container widget a “flex” type

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a9378e73b6326ddad0bdd808a267f77f73cd0fb9_2_690x350.png)image1021×518 31.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a9378e73b6326ddad0bdd808a267f77f73cd0fb9.png)

1. From there you can configure the child widget(s) with their position, flex-size (grow)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4e577d6e6e0a2692fd08c0a697e21365a37e26e1_2_690x368.png)image1024×547 34.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4e577d6e6e0a2692fd08c0a697e21365a37e26e1.png)

Note: You can create a slate with the starting template called “Full Width” when you create a Slate application to have more information.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/e/ec45f3b1bc51e1d1951c3349f313b8fc1f26ff10.png)image510×162 11.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/ec45f3b1bc51e1d1951c3349f313b8fc1f26ff10.png)

Note: this works with resizable component in Workshop

  

If the min-width is problematic for you, you can add `body { min-width: 0 !important; }` to override it.
