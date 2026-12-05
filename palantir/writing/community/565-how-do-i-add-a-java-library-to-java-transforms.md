---
title: "How do I add a Java library to Java transforms?"
source_url: "https://community.palantir.com/t/565"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "81aaecab1a9b5d35bafb6ea93ba19d8f465bfbc28505c3dcfb8c4537995ea02e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I add a Java library to Java transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-28T18:54:58.185Z updated=2024-06-28T18:54:58.185Z -->

I want to import an Apache library from Maven to use it in a Java Transform.

When I open libraries menu in my repo I can find the desired library, but as opposed to Python transforms I cannot just “add” it.

What is the procedure to import the appropriate package to use it in a Java transform?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-29T18:53:04.683Z updated=2024-06-29T18:53:04.683Z -->

Hey there @user , to add a java dependency, you must copy the gradle dependency string that’s shown to you after you use the libraries menu and select a library and paste it inside of the **dependencies** block in the **transforms-java/build.gradle** file. **Note**, to access this file, you must enable hidden files,

[![Screenshot 2024-06-29 at 19.51.20](https://canada1.discourse-cdn.com/palantir/optimized/1X/dc7dc3ab2e1e66cd1bda143b23329886de95a040_2_690x127.png)Screenshot 2024-06-29 at 19.51.20930×172 25 KB](https://canada1.discourse-cdn.com/palantir/original/1X/dc7dc3ab2e1e66cd1bda143b23329886de95a040.png)

As an example, if I want to use Guava, I’d initially get this screen:

[![](https://canada1.discourse-cdn.com/palantir/optimized/1X/a2bbc431fc4e7f2db3299b1697981e3998ab6d19_2_690x197.png)2294×656 45.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/a2bbc431fc4e7f2db3299b1697981e3998ab6d19.png)

Thus, I’d copy the " **implementation 'com.google.guava:guava:33.0.0-jre**’" and paste it in the file:

[![](https://canada1.discourse-cdn.com/palantir/optimized/1X/5357bfad2c8052afbffc35a8b87192f830043b98_2_690x278.png)2890×1166 347 KB](https://canada1.discourse-cdn.com/palantir/original/1X/5357bfad2c8052afbffc35a8b87192f830043b98.png)
