---
title: "Introducing Pages and Shared Variables in Slate"
source_url: "https://community.palantir.com/t/345"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5d9d72de53bc60226c8ac0cac4336dd42e53651e6cca1412cb163e72b335cb15"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Introducing Pages and Shared Variables in Slate

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T06:31:51.507Z updated=2024-06-05T06:31:51.507Z -->

## [Introducing Pages and Shared Variables in Slate](https://www.palantir.com/docs/foundry/announcements/2024-05/#introducing-pages-and-shared-variables-in-slate)

**Pages** offer application builders the ability to split application UI, logic and resources (data, variables, functions, events) into different pages within a single application, providing isolated scope for each page that loads separately, including widgets, functions, queries, and more. Additionally, you now have a more nuanced control of variables, being able to configure them by page scope, “local” and “shared”, with shared variables being accessible from any page, thereby enhancing application design, performance, and user experience.

### Speed up app loading time

A common pattern for splitting a **Palantir** Slate application into multiple views is to use a tabbed container. However, this approach may lead to very large page loads, limit the level of control developers have over loading data, and present widget maintainability and organizational challenges due to having a single list of components and widgets.

Switching from tabbed containers to pages allows larger applications to load information more quickly, as they only load data relevant to each page’s specific scope.

[![spsv1](https://canada1.discourse-cdn.com/palantir/original/1X/6ebf95cb78a308d15178f0a994b0df4086dfd732.png)spsv1400×401 139 KB](https://canada1.discourse-cdn.com/palantir/original/1X/6ebf95cb78a308d15178f0a994b0df4086dfd732.png)

*Multiple pages can now be built in a single Slate application.*

This approach enables the scoping of application logical flows into individual pages with meaningfully named URL routes. Additionally, page names can be used in the URL to navigate to the page directly when sharing a link into a Slate application.

[![spsv2](https://canada1.discourse-cdn.com/palantir/optimized/1X/1637991a85cec34581c8ebcaa37fe5aca6c4b425_2_690x60.png)spsv21750×154 20.5 KB](https://canada1.discourse-cdn.com/palantir/original/1X/1637991a85cec34581c8ebcaa37fe5aca6c4b425.png)

*Application logical flows can now be scoped into individual pages with meaningfully named URLs.*

### Increase application stability

Splitting up the logic of a complex Slate application into pages also simplifies refactoring, resulting in improved maintainability and performance.

### Seamless navigation between pages

The new `onNavigate` event and `navigateTo` action allow for simple navigation actions between pages within the same application. Navigating to a page will update the URL route to point to the target page.

[![spsv3](https://canada1.discourse-cdn.com/palantir/optimized/1X/41965e58ac1a49b21d4132d4f4086b82a81b22be_2_690x260.png)spsv32066×780 75 KB](https://canada1.discourse-cdn.com/palantir/original/1X/41965e58ac1a49b21d4132d4f4086b82a81b22be.png)

*Navigation to a page will update the URL route to point to target page.*

### Sharing application state between pages

New Shared variables are accessible from any Slate page, allowing for an application level state sharing across pages.

[![spsv4](https://canada1.discourse-cdn.com/palantir/original/1X/30a899ab3cf23a39ea8234ea68ff839497a741af.png)spsv4400×199 15.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/30a899ab3cf23a39ea8234ea68ff839497a741af.png)

For more on Slate, review the documentation on [Slate application Pages](https://www.palantir.com/docs/foundry/slate/applications-pages/).
