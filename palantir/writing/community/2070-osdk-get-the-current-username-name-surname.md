---
title: "OSDK - Get the current username/name/surname?"
source_url: "https://community.palantir.com/t/2070"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d0ad0af2a35f978f459ba98a87da2fe8071c6dce2a5b1ee07a024cd7add0491d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# OSDK - Get the current username/name/surname?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-02T12:12:19.176Z updated=2024-12-02T12:12:19.176Z -->

I’m building a react application using OSDK, and I would like to display the username of the user OAuth-ed to Foundry. Is it possible to get the username/Name/Surname of the user via OSDK ?

Do you have any code sample ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-02T14:24:36.730Z updated=2024-12-02T14:24:36.730Z -->

YES! you can.

We are releasing docs for this shortly but you can use the following:

1. 

Add `"@osdk/foundry": "latest",` to your package.json

2. 

create a platform client or use the client you already have `export const platformClient: PlatformClient = createPlatformClient(FOUNDRY_URL, auth);`

3. 

Use this code example for inspiration

```
import { getCurrent, User, profilePicture } from "@osdk/foundry.admin/User";
...
const [user, setUser] = useState<User | undefined>();
    const [profilePictureBase64, setProfilePictureBase64] = useState<string | undefined>();

    const getProfile = useCallback(async () => {
        const result = await getCurrent(platformClient, { preview: true });
        setUser(result);
        const profilePictureBlob = await profilePicture(platformClient, result.id, {preview:true})
        
        const reader = new FileReader();
        reader.onloadend = () => {
            const base64data = reader.result as string;
            setProfilePictureBase64(base64data);
        };
        reader.readAsDataURL(profilePictureBlob as Blob);
    }, []);

```

HTH,

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-12-03T08:26:12.584Z updated=2024-12-03T08:26:24.884Z -->

Working code:

package.json

```
  "dependencies": {
    "@osdk/client": "^2.0.8",
    "@osdk/foundry": "^2.6.0",
    "@osdk/oauth": "^1.0.0",

```

client.ts

```
import { createPlatformClient, PlatformClient } from '@osdk/client'
export const platformClient: PlatformClient = createPlatformClient(url, auth);

```

Home.tsx

```
import platformClient from "./client";
import { getCurrent, profilePicture } from "@osdk/foundry.admin/User";
import { User } from "@osdk/foundry.admin";

  const [user, setUser] = React.useState<User>();
  const getProfile = React.useCallback(async () => {
    const result = await getCurrent(platformClient);
    setUser(result);
}, []);

...

      <div className={css.topLeftSection}>
       'Welcome ' + user?.username
      </div>

```
