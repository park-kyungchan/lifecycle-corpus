---
title: "How to show email or HTML in Workshop?"
source_url: "https://community.palantir.com/t/3249"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e54397053a08a0ebd7c8f3d0c7660efd8c662129b2568ccf704709039993a255"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to show email or HTML in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-21T07:55:25.353Z updated=2025-03-21T07:55:25.353Z -->

I’m ingesting emails in Foundry, which I’m processing and extracting the HTML of the email body.

I need to display this to end users that are using the application, like if they would in an email inbox.

How can I show the HTML of an email in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-21T08:09:39.145Z updated=2025-03-21T08:21:42.248Z -->

You can use a combination of Workshop and Slate.

The high level setup is that Workshop embeds a Slate application, containing the HTML widget that will display the HTML content of your choice.

[![Slaet HTML](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6a7de43a7a5c314812ae487b53fe68de8c8e3998_2_690x276.png)Slaet HTML1760×704 57.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6a7de43a7a5c314812ae487b53fe68de8c8e3998.png)

There are 2 main ways to pass the HTML content to Slate:

- Workshop pass the object reference that contains the HTML (so, in short, you pass a “reference” to something so that Slate can then figure out which HTML to display)

- Workshop pass the HTML to Slate directly as a string (simpler)

I’ll detail the first option, but the second one should be even more straightforward.

## Option 1 - Pass an Object reference between Workshop and Slate

The whole configuration is detailed there: [https://www.palantir.com/docs/foundry/workshop/widgets-iframe](https://www.palantir.com/docs/foundry/workshop/widgets-iframe)

The configuration on the slate side:

1. Create a variable that will contain a reference to the object passed by Workshop . The actual value will dynamically be passed, but will have the shape of the following json

```
{
  "static": {
    "objectRids": [
      "ri.phonograph2-objects.main.object.532bc14d-1234-4b0e-980f-5f528a8abd0f"
    ]
  },
  "type": "static"
}

```

1. Create an event that fetch the value passed by Workshop and put it in the variable. The “key” should be the same key as used on the Workshop side, later.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/0/09b03019484d332912e36b5625663f2dc4558835.png)image676×221 20.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/09b03019484d332912e36b5625663f2dc4558835.png)

```
const payload = {{slEventValue}}
return payload["email_object_pk"]

```

1. Create a function that extract the RID of the object passed by Workshop

```
return {{v_email_object_pk.static.objectRids.[0]}}

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3de511c7993672c8952fd918066e46b3c6f766bb_2_690x358.png)image1398×726 96.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3de511c7993672c8952fd918066e46b3c6f766bb.png)

1. 

Create a Platform query, which is an object context retrieval, to fetch the content of the object by using the output of the function `{{f_object_rid}}`

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3221b0137f7d42d02c4efc7fdfd21be935c11ce0_2_690x320.png)image1347×625 92 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3221b0137f7d42d02c4efc7fdfd21be935c11ce0.png)

2. 

Add an HTML widget with the following configuration:

Content (“email_body” is the property of the object that contains the html):

```
{{o_object_context_1.email_body}}

```

Custom styles:

```
width:100%;
height:100%;

```

The HTML widget needs to take all the space:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3e8f6d8808c1d8dbdea9cb646c97bda83fdd9428_2_690x280.png)image1351×549 34.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3e8f6d8808c1d8dbdea9cb646c97bda83fdd9428.png)

On the Workshop side:

1. Add a Custom widget iframe

2. Add Slate as the content of the iframe

3. Add the input parameter and pass your object with the same key as what you fetch on the Slate side (step 2 earlier)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/073c6a82a504af2467d2db2c3001338d2a80b31c_2_539x500.png)image789×731 61.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/073c6a82a504af2467d2db2c3001338d2a80b31c.png)

The email should be displayed !

## Option 2 - Pass the HTML content between Workshop and Slate

Very similar to above, but instead:

1. Create a variable that will contain the content to display . The actual value will dynamically be passed, and will be a flat string

```
<div>some html</div>

```

1. Create an event that fetch the value passed by Workshop and put it in the variable. The “key” should be the same key as used on the Workshop side, later.

```
const payload = {{slEventValue}}
return payload["email_content"]

```

1. Add an HTML widget with the following configuration:

Content (“email_body” is the property of the object that contains the html):

```
{{my_variable_containing_the_content}}

```

Custom styles:

```
width:100%;
height:100%;

```

On the Workshop side:

1. Add a Custom widget iframe

2. Add Slate as the content of the iframe

3. Add the input parameter and pass your object with the same key as what you fetch on the Slate side (step 2 earlier)

The email should be displayed !

*Note: Storing large strings in Object might incur a significant cost. As usual, be mindful to propagate as Objects the necessary large strings for your workflows.*
