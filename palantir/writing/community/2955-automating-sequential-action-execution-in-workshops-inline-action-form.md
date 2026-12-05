---
title: "Automating Sequential Action Execution in Workshop's Inline Action Form"
source_url: "https://community.palantir.com/t/2955"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "146aff784eda2a0ff961805711bb4ebe257fcefd9fd0f93191d94312e76bd788"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 7 regular posts); usernames omitted."
---
# Automating Sequential Action Execution in Workshop's Inline Action Form

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-21T18:27:20.689Z updated=2025-02-21T18:27:20.689Z -->

I have 2 actions. Action A, when submit, created a bunch of Field objects. Action B, takes an array of Field objects as input and created a Ticket and links it to the Fields.

Is there a way in Workshop to kick off these two actions in order. Action A, get output, and use it as input to Action B, but without the user having to click submit twice (for the two actions in serial order).

I thought maybe I could use the “On successful action submit” for Action A to trigger the submission of action B (passing the output from Action A into Action B). But I don’t see that options in the “On successful action submit” section. Only to reset variables and/or move to new views.

I’m using the “Inline Action Form” in Table view. Any advice is much appreciated.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-21T18:42:51.425Z updated=2025-02-21T18:42:59.906Z -->

Hi @user,

Just confirming that this is not currently a way to trigger two or more actions sequentially, but you can often construct a single, complex function-backed action to handle this kind of multi-step edit. That’s likely an option worth exploring here.

Paul

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-21T18:58:24.136Z updated=2025-02-21T18:58:24.136Z -->

That is our backup plan. Since we’re shipping this workflow via Marketplace, we wanted to reduce the burden on the installer. We wanted to remove the work of them having to write a function themselves that does the two steps. And instead just get our workshop app and functions for free.

Another alternative we’re considering is embedding a slate widget in our workshop. Cus in slate I think I can do something like this.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-02-21T19:06:21.296Z updated=2025-02-21T19:06:21.296Z -->

Another option to consider is potentially using an [Automation](https://www.palantir.com/docs/foundry/automate/overview) that triggers to run another action. This would also provide you flexibility if you only need to trigger it in certain conditions.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-02-21T19:08:18.743Z updated=2025-02-21T19:08:18.743Z -->

That was our other thought. But after the second action is complete, we’d show the full Ticket view, with all the Ticket details AND linked Field objects. So we’d want it to happen right away vs. waiting for an automate to run a couple minutes later.

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2025-02-21T19:14:02.857Z updated=2025-02-21T19:14:02.857Z -->

In that case, I think your best option is a function-backed Action that makes multiple edits. What’s blocking the function from being packaged up using DevOps and deployed via Marketplace?

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-02-21T19:30:23.203Z updated=2025-02-21T19:31:14.433Z -->

Since the Field object (inline action A) needs to be created and linked to the Ticket object (created in Action B), the order is important. Essentially, we want the following:

A form that includes some basic fields and an unlimited number of custom fields. Given that the number of custom fields can be arbitrary, we believe the only way to support this is to have the Custom Fields object type linked to the Ticket object type (which includes the basic ticket fields).

For the workflow admins when this is installed, we want them to define as many custom fields as they need. Then, when their users visit the form, we want the users to only have to click submit once after filling in both the basic and custom fields. The problem is that we don’t know the number of custom fields in the installed version of this workflow, so we dynamically display them in an inline table widget.

At the moment, this means users input the custom fields and click submit (which creates the Fields), and then they fill in the basic fields and click submit again (action B, which creates the Ticket and links it to the custom field object).

The problem lies in the dynamic nature of the form we want, given the potential number of custom fields.

We can package a function-backed action with multiple edits, but then the front-end form doesn’t work (how do we allow them to create multiple Custom Field objects in one Ticket action form)?
