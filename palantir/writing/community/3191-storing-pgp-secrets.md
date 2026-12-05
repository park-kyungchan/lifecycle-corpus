---
title: "Storing PGP Secrets"
source_url: "https://community.palantir.com/t/3191"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4082dc7e9bca962b5559f05a2991aac177d05312ddf957cfb9d30d3936aaa593"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# Storing PGP Secrets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-17T10:31:28.861Z updated=2025-03-17T10:31:28.861Z -->

We have a data connection we are bringing encrypted data in from, and need to store a PGP key to do it. The type of data connection we are using doesn’t support storing arbitrary secrets. I can store the secret directly in the repo, but I get a message when turning on external transforms that this is no longer the recommended way. How should I be storing this secret if not in the repo/data connection?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-17T16:00:17.635Z updated=2025-03-17T16:01:09.084Z -->

Absolutely do not try to store your secret in the repository*. Store this as a custom secret in the source definition. See the [docs here](https://www.palantir.com/docs/foundry/data-integration/external-transforms-source-based/#access-source-attributes-and-credentials:~:text=Use%20the%20following%20syntax%20to%20access%20secrets%20in%20code%3A).

---

*Even if the source method does not work for you, there are many many better options that storing the secret in the plain text of the repository.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-03-17T16:02:18.580Z updated=2025-03-17T16:02:18.580Z -->

Sorry I didn’t mean in plain text, I meant in the credentials tab of the repo ![:laughing:](https://emoji.discourse-cdn.com/apple/laughing.png?v=14) , as used to be the recommended way. But enabling the credentials tab seems to no longer be recommended in favour of importing sources directly into the repo.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-03-17T16:05:01.657Z updated=2025-03-17T16:05:01.657Z -->

Aha that did panic me a bit…

Yep importing the source is much smoother and generally super easy to set up in my experience. It also gives you a lot of consistency around the permissions of the source resource and is generally a lot cleaner.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-03-17T16:07:31.765Z updated=2025-03-17T16:07:31.765Z -->

Agreed, and in general that’s my preferred method. But the particular type of data connection I am using (SFTP) does not support storing arbitrary secrets on the connection itself (like a REST connection would), and therefore I would have to either

- store the details in the repo

- create a dummy data connection just to store the secret

I was wondering if there was a third way as neither of these seem ideal

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-03-24T08:01:52.351Z updated=2025-03-24T08:01:52.351Z -->

Hi @user

Adding an encrypted PGP property on the SFTP source that you can use in a code repository is something we’re actively working on.

Meanwhile, like you suggested, I’d recommend creating a stub REST API source that could store your egress policies, credentials and additional PGP key, to consume it in a code repo

Best

Barth
