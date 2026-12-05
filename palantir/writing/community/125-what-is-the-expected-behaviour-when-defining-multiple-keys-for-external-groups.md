---
title: "What is the expected behaviour when defining multiple keys for external groups?"
source_url: "https://community.palantir.com/t/125"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b3646943ff6b895510ac314e399372b13407f89fcc10f9278b21c41d3661c57a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# What is the expected behaviour when defining multiple keys for external groups?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-18T18:48:58.285Z updated=2024-04-18T18:49:33.159Z -->

I want to define two different keys to create external realm groups in Foundry ([Docs](https://www.palantir.com/docs/foundry/platform-security-management/manage-groups/#group-external-realms)).

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/f5fd87bc64c641e83043d4a6b92e8e0132f4a2fa_2_690x143.png)image1100×228 5.88 KB](https://canada1.discourse-cdn.com/palantir/original/1X/f5fd87bc64c641e83043d4a6b92e8e0132f4a2fa.png)

Is the expected behaviour that, where a user has the attribute under one of the keys but not the other, the user be added to the group?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-19T13:02:06.801Z updated=2024-04-19T13:02:06.801Z -->

Yes. If you are specifying different attributes in the User Groups keys (as pictured above), then groups that are found at any of those keys will be imported. The most common use case here is if you are using different provider attributes as groups. Otherwise, the standard setup is just to import groups from the group claim (and include a regex to split the groups if multiple groups are passed in the same value).

For example the standard groups claim from Entra comes through something like this:

```
<Attribute Name="http://schemas.microsoft.com/ws/2008/06/identity/claims/groups">
                <AttributeValue>GROUP1</AttributeValue>
                <AttributeValue>GROUP2</AttributeValue>
</Attribute>

```

By just specifying `http://schemas.microsoft.com/ws/2008/06/identity/claims/groups` in the user groups key field (no need for a regex), GROUP1 and GROUP2 will be extracted and the user will be added to both.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-19T13:17:17.396Z updated=2024-04-19T13:17:17.396Z -->

Perfect! Yeah I am trying to import both roles and groups as multipass groups! There will be some collision temporarily so wanted to make sure that doesn’t cause any issues down the line!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-19T13:19:58.811Z updated=2024-04-19T13:19:58.811Z -->

There may be some weirdness if the attributes don’t have values. Other call out is that the group name as it’s passed in the claim/keyed attribute is used as the group id and group name. This could cause weirdness if you are getting groups from both of these places that have the same name.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-04-19T13:24:18.374Z updated=2024-04-19T13:24:18.374Z -->

Oh so I guess it might not union the two sets of users into a group depending on how it’s passed in the claim but will if it is passed in the same way?

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-04-19T13:24:56.402Z updated=2024-04-19T13:24:56.402Z -->

Also for future reference, if you do add in the group keys and want to test the results of a login and what is parsed out, you can always use the test login feature on the Provider setup page and that will show you exactly what attributes and groups the user would get when they would perform a login with the configured settings.
