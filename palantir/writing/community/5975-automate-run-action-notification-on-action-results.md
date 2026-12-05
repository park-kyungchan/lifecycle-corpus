---
title: "Automate: Run Action + Notification (on action results)"
source_url: "https://community.palantir.com/t/5975"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "78f54aca8217f441e19d04b8e0799dee164fa07dfd6f97eb6791e5e2e299225c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Automate: Run Action + Notification (on action results)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-02-09T16:32:01.843Z updated=2026-02-09T16:32:01.843Z -->

Hi.  We have an Automation where an ontology Action modifies a subset of the input object set. After the action completes, we want to send a single notification to a few users with details about the modified subset.   Since Actions cannot return Notification, we are wondering if this is doable?

More details: Our Automation uses a single effect (Action).  The action (using a function) iterates through the input object set (say 100 objects), and modifies a smaller subset (say 5 objects).   As part of the Automation we want to send out a single email with info about the count of objects modified, and high-level info about the 5 objects modified (e.g. name, status, etc).   So looking for a way to communicate the result set modified from the Action to the Notification, or a way to add notifications to an Action.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2026-02-12T06:57:23.758Z updated=2026-02-12T06:57:23.758Z -->

Thanks.  Yeah, I was also thinking about adding a property, but then I don’t think there is a way to reset that property value in the 2nd automation (the notification part).  Maybe if I add a new date property (e.g. “updated_at”), run the 1st part (action) daily, and the 2nd part (notification) daily, and the 2nd part can look and notify on objects where “updated_at” was today only.  In my case running these daily is OK, but would be great if there was a first-class way to be able to use the output of the action in the notification.
