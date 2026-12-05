---
title: "Minimize or adjust the width of the Carbon tab bar"
source_url: "https://community.palantir.com/t/299"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6882b07c669d75fc1e1ab849658853c1c6a7b7e6c77b5e5a3b0155838e64caae"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Minimize or adjust the width of the Carbon tab bar

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:54:50.737Z updated=2024-05-31T15:54:50.737Z -->

We love using Carbon to expose use cases to customers in a ‘workspace’-like environment, but some customers report that the tab bar at the top takes up more space than needed on small laptops. It also causes some confusion when the embedded Workshop modules also have their own top bar.

Is there a way we can customize it to either make it thinner or minimize it so that Workshop modules can be viewed in ‘full screen’?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-31T18:36:29.894Z updated=2024-05-31T18:36:29.894Z -->

There is no ability to customize the size of the Carbon navigation bar at the top of the page, but it does resize based on the height of the browser window, taking up less space as the window is resized smaller.

+1 to @user’s suggestion of considering if you actually need the Carbon wrapper. If the Workshop modules you are embedding have their own top navigation bars they may be better off operating in separate browser tabs.

Otherwise, if you do need Carbon, you could consider reworking your Workshop modules to use a sidebar navigation paradigm - keep an eye out for new features coming soon to support vertical headers in Workshop!
