---
title: "X (Twitter) System Design Architecture Explained for Absolute Beginners"
channel: "Cloud X Berry"
video_id: "OnhaOGbLP-o"
url: "https://www.youtube.com/watch?v=OnhaOGbLP-o"
upload_date: "2026-10-08"
duration: "5:49"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# X (Twitter) System Design Architecture Explained for Absolute Beginners

[00:00] Every second on X, formerly Twitter, people are creating tweets, searching hashtags, following accounts, and refreshing timelines. From the outside, it looks like one simple app. Behind the scenes, the system has to store tweets, update feeds, handle search, calculate trends, and still respond quickly. So, let us understand exs design through user actions, not through a huge diagram. Service names here are for understanding. Real companies may name

[00:30] them differently. The user opens the app and the first thing they expect is the home timeline. This should load fast because X is red heavy. Many users scroll, but fewer users post. So, the backend should not build the full timeline from zero every time someone opens the app. That would mean finding who the user follows, fetching recent posts, sorting, ranking, and responding while the user is waiting. At this scale, that becomes too expensive. Instead, the request reaches an API gateway or load balancer and goes to a

[01:02] timeline service. The timeline service first checks cache, usually something like Reddus. Reddus is an in-memory cache that keeps frequently needed data ready for fast access. If the timeline is available, it returns quickly. If not, it gets the needed follow and tweet data, builds the timeline, stores it in cache, and returns it. When the user clicks follow, the request goes to the follow service. In social platforms, follow relationships are often called

[01:32] the social graph. Following is onedirectional. If I follow you, it does not mean you follow me back. This data matters because the home timeline first needs to know who I follow. Since it is read frequently, commonly used follow lists can be cached. When the user writes a tweet and clicks publish, the request goes to the tweet ingestion service. We call it ingestion because this is the entry point where new tweet data enters the backend system. You can think of it as the tweet write service.

[02:02] If the tweet has an image or video, an asset service stores the media in object storage such as Amazon S3, Azure blob storage or Google cloud storage. Object storage is used for large files like images and videos. A CDN then delivers that media faster to users in different locations. CDN stands for content delivery network. It keeps media closer to users so images and videos load faster. The tweet record itself can be

[02:34] stored in a distributed database like Cassandra. Cassandra fits here because tweets are created at very large scale. It handles high write volume and distributes data across many machines. Once the tweet is stored, the system should not update everything in the same request because that would make publishing slow. Instead, it publishes an event to Kafka. Kafka is a messaging system. One service can publish an event and many background services can consume it later. This is called asynchronous

[03:05] processing. It means the user does not wait for every background job to finish. The tweet is saved first and the remaining work continues separately. Kafka becomes the event backbone. Background services use it to update timelines, search, trends, and notifications. The key idea is simple. Store the tweet first, then let background services update the rest without making the user wait. Now, the main challenge is this. A tweet is written once, but it may need to appear in many followers timelines. A tweet

[03:36] processor reads the new tweet event from Kafka and decides whose timeline should receive it. Fan out means taking one tweet and distributing it to followers who should see it. If a user has 500 followers, the system may update 500 cache timelines. This is called fan out on because timelines are updated after the tweet is written. For normal users, this works well. But if a famous user has millions of followers, pushing one tweet into millions of timelines immediately can overload the system. So famous users are handled differently.

[04:07] Their tweets may be pulled when a user opens the timeline and then merged with the cache timeline. This is called fan out on red. So the practical design is hybrid. Normal users use fan out on right. Famous users use fan out on red. Active users can have timelines ready in cache. Passive users can be built when they return. And live users can get websocket updates immediately. Websocket is a long live connection between the app and server useful for live updates without refresh. When the user searches

[04:39] for a word or hashtag, the system should not search directly inside the main tweet database. Tweet storage and text search are different problems. So when tweets are created, another Kafka consumer indexes them into Elastic Search. Elastic Search is a search engine built for fast tech search and relevance ranking. Search service queries elastic search and returns matching tweets. Popular search results can be cached for a short time. Trends come from the same stream of tweet events. A streaming system reads tweets

[05:11] from Kafka, looks at hashtags and important words, removes common words, and counts what is becoming popular in a time window. The system is not only looking for the most used word overall. It is looking for topics that are suddenly increasing compared to normal activity. The result can be stored in cache and shown through a trend service. So, the biggest lesson from X's design is this. Large systems stay fast by doing less work during user requests and more work in the background. That is why

[05:41] caching, event streaming, and asynchronous processing are at the heart of modern system design.
