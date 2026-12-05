---
title: "Defining Unexpected Transitions in Machinery"
source_url: "https://community.palantir.com/t/2790"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "91e1126e475adc7aacf94285a78ce276ce6db16b23767dff630c4beaf4f25ba3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Defining Unexpected Transitions in Machinery

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-05T14:10:18.372Z updated=2025-02-05T14:12:09.181Z -->

I am trying to understand how to colour (and define if necessary) unexpected transitions in Machinery/Process. I already defined the expected transitions but there are several processes which din’t take such transitions and aren’t coloured red in the standard workshop. By default the workshop also just shows the expected edges/transitions rather than all the ones I defined. I didn’t find anything in the public docs on how to do this.

Steps to reproduce:

1. Create a manual process setting the states and transitions manually in the process/machinery app.

2. Set the “expected transitions” in the process/machinery app.

3. Have transitions which are have been set but aren’t on the “expected transitions”.

4. Workshop only shows these transitions when using the slider and these not “expected transitions” are not coloured “red” as suggested by the legend.

Expected behaviour:

1. Define all States/Transitions in the “Process App” (in my case manually.

2. Set expected Transitions in “Process App”.

3. In Workshop, any unexpected (i.e. not in the “expected”) transition edge which has more than 1 should be coloured red and ideally show by default, not just when using the slider to expand transitions.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/fb217fa7f3ff3e2fb8503b4918be0a5542a6484d.png)image556×386 18.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fb217fa7f3ff3e2fb8503b4918be0a5542a6484d.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-06T11:31:54.790Z updated=2025-02-06T12:25:44.225Z -->

Hi @user,

Thanks for the question!

It seems like there are two things to consider here

1. Coloring of unexpected transitions

2. Showing expected transitions by default

## 1. Coloring of unexpected transitions

We color expected transitions in green and the other transitions in gray. You can consider these gray transitions as your unexpected transitions. Any transitions which are not defined in Machinery app, will not be shown at all.

We are looking into improving the design of the widget soon and will consider how we can make unexpected transitions more clear.

The legend here is specifically referring to state color schemes. One way to color states (the nodes on the graph) is to use a features called “expectations”. You can set expectations by right-clicking on a state in a workshop widget. If a state does not meet expectations, it will be colored red.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d986357e7beee3a75897591eb2d950847dbda30a_2_690x289.png)image2310×970 150 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d986357e7beee3a75897591eb2d950847dbda30a.png)

## 2. Showing expected transitions by default

One option might be to enable “[live mining](https://www.palantir.com/docs/foundry/process-mining/process-mining-operationalize#live-mining)” in the workshop widget config. This will allow you to pass an expected ***path*** through the widget config rather than using the expected ***transitions*** defined in Machinery app.

In this mode, all transitions are shown by default.

[![Screenshot 2025-02-06 at 11.26.13](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d50f40df0ada0322b656ec676f87e082275f2c04_2_690x302.jpeg)Screenshot 2025-02-06 at 11.26.131920×842 101 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d50f40df0ada0322b656ec676f87e082275f2c04.jpeg)

We often find that showing the entire process by default leads to a noisey graph that is hard to read, which is why we filter to the expected transitions and provide the slider. However, we will consider making this configurable such that we can support showing all transitions by default.

Please let me know if there are any additional questions.
