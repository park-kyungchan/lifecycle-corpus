---
title: "How can I call Foundry APIs from Foundry itself?"
source_url: "https://community.palantir.com/t/6456"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-04-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "449ce7d512a9b5012e23154d85d5a0b43e4a655c0931974db9132d497bee1249"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# How can I call Foundry APIs from Foundry itself?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-04-20T20:26:27.938Z updated=2026-04-20T20:26:27.938Z -->

For example, if I want to leverage ontology APIs, grab build history, or update users programmatically?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-04-20T20:41:07.380Z updated=2026-04-20T20:41:07.380Z -->

## Background / Problem:

- 

You need to run some automated logic that hits Foundry Services.

- 

Right now you are storing your personal token as a secret on a REST API source OR you’ve written an external transform and are storing your personal token as a secret of that external transform.

---

## As an example, you want a Webhook that can Preregister a user to Multipass. And you want this to be executed automatically (via Automate). Note that for your example the set of scopes and permissions may be different! Edit them accordingly.

### Step 0: You determine that a Confidential Client 3PA is in fact the way to go.

- 

You realize that you want this to be run by an automation, and not by a privileged user’s action. Therefore, other alternatives such as setting up a 3PA Authorization Code Flow which checks the user’s own permissions to complete the preregistration task, or simply using the multipass UI directly to perform the task, are out.

- 

Now, you want to avoid creating a Service Account and generating a long-lived token, and you also want to avoid generating a long-lived token from a privileged human user. These would be suboptimal setups from a security and maintainability perspective.

- 

Therefore you conclude that an OAuth Confidential Client flow is the right solution.

### Step 1: [Research/Prework] Understand the permissions required to Preregister a User in Multipass and how to obtain them.

1. 

You investigate and you learn that preregistering a user to multipass requires elevated privileges. Specifically, it requires that your 3PA’s service user must have the `multipass:preregister-user` gatekeeper operation, on the Organization into which it will preregister users.

2. 

You learn that one way this operation is typically granted is through the `Manage Users and Groups` workflow granted to users assigned as `Users and groups administrators` in Control Panel → Organization Permissions.

[![Screenshot 2024-07-12 at 3.44.26 PM.png](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b98e14dc81712a7d568fe604f25525920e91cb05_2_690x319.png)Screenshot 2024-07-12 at 3.44.26 PM.png1988×920 110 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b98e14dc81712a7d568fe604f25525920e91cb05.png)

### Step 2: Create a 3rd Party Application in Developer Console

- 

[![Screenshot 2024-07-16 at 12.07.30 PM.png](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e5167408c9549435edecf3060d4f1b2b13f48464_2_690x469.png)Screenshot 2024-07-16 at 12.07.30 PM.png1432×974 70.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e5167408c9549435edecf3060d4f1b2b13f48464.png)

- 

[![Screenshot 2024-07-16 at 12.07.41 PM.png](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2a86e3d812701fb0e02f39b88ee334f2cde634d0_2_690x480.png)Screenshot 2024-07-16 at 12.07.41 PM.png1466×1020 86.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2a86e3d812701fb0e02f39b88ee334f2cde634d0.png)

- 

[![Screenshot 2024-07-16 at 12.07.50 PM.png](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/01dc0074e97b0fe0fb35e58fce35ef0bce127518_2_690x488.png)Screenshot 2024-07-16 at 12.07.50 PM.png2052×1452 288 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/01dc0074e97b0fe0fb35e58fce35ef0bce127518.png)

- 

Make sure to select “No, I won’t use an Ontology SDK”. This will create a non-OSDK 3PA. If you don’t, it will be an OSDK 3PA and will not support custom scopes such as `multipass:preregister-user`.

- 

You will be provided with a CLIENT SECRET and a CLIENT ID. We’ll need these soon.

### Step 3: Create a REST API Magritte Source

- 

The domain for the rest api should be your Foundry enrollment’s frontdoor. e.g. [https://stack.palantirfoundry.com](https://swirl.palantirfoundry.com)

- 

Probably, choose Direct Connection.

- 

Probably, add an Egress Policy to it, that refers back to the front door of your stack, over port 443 (e.g. [https://stack.palantirfoundry.com](https://swirl.palantirfoundry.com))

- 

Choose Authentication: None

- 

Add a Secret to it containing your CLIENT SECRET from Step 2.

- 

Add a Secret to it containing your CLIENT ID from Step 2.

### Step 4: Create a webhook from that REST API Source

Configure the webhook to perform the Client Credentials Handshake.

1. 

Follow the instructions here: [https://www.palantir.com/docs/foundry/data-connection/webhooks-reference/#build-a-webhook-that-performs-the-client-credentials-handshake](https://www.palantir.com/docs/foundry/data-connection/webhooks-reference/#build-a-webhook-that-performs-the-client-credentials-handshake)

2. 

The first call manually request an OAuth token. You will need to edit it to specify the scopes you are requesting for your token, via the OAuth Scope string (Screenshot below left)

  1. In this case, that would be `multipass:preregister-user`

3. 

The second call will have to be customized depending on which foundry endpoint you are trying to hit. In this case, the preregister users endpoint. You’ll also add an `email` Input Parameter to the webhook, and pass it to the API call, because that endpoint expects the user to provide an email address. (Screenshot below right)

[![Screenshot 2026-04-20 at 4.36.02 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e90503057b6ac1762f05dc9a3c457e3fdcd3d11c_2_405x500.png)Screenshot 2026-04-20 at 4.36.02 PM717×884 43.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e90503057b6ac1762f05dc9a3c457e3fdcd3d11c.png)

*Step 3. Rest API Source Setup*

[![Screenshot 2026-04-20 at 4.37.52 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fc43ff1e61d080aa6fcf64d46015d213799bf176_2_338x500.png)Screenshot 2026-04-20 at 4.37.52 PM709×1046 67.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fc43ff1e61d080aa6fcf64d46015d213799bf176.png)

*Step 4. Webhook configuration*

[![Screenshot 2026-04-20 at 4.40.28 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/690e8967fec5664170121d4392289ce52352305b_2_590x500.png)Screenshot 2026-04-20 at 4.40.28 PM671×568 37.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/690e8967fec5664170121d4392289ce52352305b.png)

*Step 4. Webhook configuration*

### Step 5: Test your webhook and it fails with a Permission Error

- 

You test your webhook [https://www.palantir.com/docs/foundry/data-connection/webhooks-setup/#test-the-webhook](https://www.palantir.com/docs/foundry/data-connection/webhooks-setup/#test-the-webhook) but the webhook fails with a permission error.

- 

This makes sense for two reasons:

  - 

Your 3PA Client’s Service User is not a Users and Groups Administrator. It’s not *allowed* to preregister users.

  - 

And, when you set up the 3PA itself in Control Panel, you didn’t specify any **Scope Restrictions.** Therefore, by default, the scopes were restricted down to an **empty list of scopes.** Your 3PA Clients’ tokens have a scope that starts off as whatever permissions the Service User has, and then is filtered *down* to the list of scopes specified.

### Step 6: Fix the Permissions and the Scope

- 

You assign your Service User as a Users and Groups Administrator in Control Panel (if you are allowed to do so)

- 

You go to your 3PA’s Configuration in Dev Console and try to edit the scope

### Step 7: Test your webhook again and it succeeds

- You test your webhook again, and celebrate!

#### Step 8: Create the Action & the Automation

- You’re off to the races. You create an [Action backed by your Webhook](https://www.palantir.com/docs/foundry/action-types/set-up-webhook/#set-up-a-webhook) and you define an Automation in Automate to run your Action automatically in response to your desired triggers.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-05-28T14:36:19.055Z updated=2026-05-28T14:36:19.055Z -->

Hi @user , that is also a valid way to do things depending on how you’ve structured your implementation. No big difference AFAIK with either option.
