---
title: "7 Database Laws of Senior Backend Developer"
channel: "Cloud X Berry"
video_id: "2snYdgNcxIg"
url: "https://www.youtube.com/watch?v=2snYdgNcxIg"
upload_date: "2026-09-15"
duration: "9:30"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# 7 Database Laws of Senior Backend Developer

[00:00] If I asked you which database your next application should use, you could probably give me an answer in 5 seconds. PostgreSQL, MongoDB, maybe DynamoDB. But here's the problem. You might be choosing the database before you understand the application, and that's where database decisions start going wrong. Because choosing a database and designing a data architecture are not the same thing. You might start with one database and later add a cache, a search engine, or an analytics system when you actually have a reason to. So before

[00:31] choosing the technology, there are seven things I would look at. Number one, start with the queries. Here's the first mistake. A team looks at the data and asks, what database should store this? Instead, look at what the application needs to do with that data. Suppose you're building an e-commerce system. You have customers, orders, products, payments, and inventory. You need queries like getting all orders for a customer, finding the products inside an order, checking inventory, calculating totals, and generating

[01:01] reports across several entities. Those relationships are important. A relational database fits naturally because the application needs to connect different pieces of data and query them in different ways. Now take a completely different service where most requests look like, get the session for user 1 2 3 4 5. You already know the key. You don't need complicated relationships. You just need the value quickly. Same idea of storing data, completely different access pattern. So before asking which database to use, write down

[01:33] the important reads and writes your application will perform. Choose the database based on the access patterns, not just the data. Number two, ask what happens if the data is wrong. Here's another question developers often skip. What happens if the data is temporarily incorrect? Take that same e-commerce system. A recommendation being slightly outdated isn't a huge problem. A product search result taking a second to update probably isn't a huge problem either. But, inventory is different. If two customers both see the last item as

[02:05] available and both successfully purchase it, now you have a business problem. The same applies to payments, account balances, and other critical operations. So, don't think about consistency as one setting for the entire application. Think about the business rules. Which operations must always remain correct? Which values can safely be a little behind? For critical operations, you may need transactions and stronger consistency guarantees. For less critical data, asynchronous updates and eventual consistency may be

[02:36] completely reasonable. The important question isn't simply, do I need strong consistency? It's, which business rules must always remain true? That answer should drive your consistency requirements. Number three, don't replace the database before finding the bottleneck. Here's a very common production problem. The application becomes slow. Someone checks the architecture and says, we need a different database. Maybe. But, you need evidence first. The problem might be a missing index.

[03:06] It might be a query scanning millions of rows. It might be an API returning 10,000 records when the application only needs 20. It might be the same expensive query being executed thousands of times. It could even be connection management. So, before replacing the database, find the slow operation. Look at the query plan. Check the indexes. Measure the expensive queries. Look at how the application is accessing the data. You might discover that the database is perfectly capable of handling the workload. The problem was the way the

[03:37] application was using it. And that's an important engineering habit. Fix the bottleneck before changing the architecture. A new database won't automatically fix a bad query. Number four, understand how it scales. A lot of developers say, our application needs to scale." But scale can mean very different things. Maybe you're struggling with reads. Maybe you're struggling with writes. Maybe the data set is becoming huge. Maybe traffic suddenly spikes. Maybe users are distributed across multiple regions.

[04:08] Those are different problems. For a read-heavy workload, better indexes, caching, or read replicas might solve the problem. For heavy writes, you may eventually need partitioning or distributed design. For a global application, replication and regional latency may matter much more. So, don't just ask, "Can this database scale?" Ask, "How does it scale for my workload?" That's where the tradeoffs appear. One database might scale by giving you more resources on a single machine. Another might spread data

[04:39] across many machines. Another might require you to design around partitions from the beginning. The database may scale perfectly, but the question is what complexity your application takes on as it does. Number five, know when one database is enough. This is where database choice becomes database architecture. You might start with one database for your application. Later, you discover that some reads are expensive, so you add a cache. Then search requirements grow, so you add a search system. Then analytics gets more

[05:11] complex, so data starts flowing into a separate analytics platform. That's a perfectly reasonable evolution. The mistake is introducing all of that on day one. Every additional database means another system to monitor, secure, backup, upgrade, and troubleshoot. And now, you also have copies of the same information in different places. Suppose a customer's address changes. The main database has the new address. The cache still has the old one. The search index hasn't updated yet. Which

[05:42] system should the application trust? There should be a clear answer. For each important piece of business state, be explicit about which system is authoritative. The cache is a copy, the search index is a copy, the analytic system is a copy. Those systems can update asynchronously and ideally be rebuilt when necessary. So, don't ask how many databases should our architecture have? Ask, what problem does each additional database solve? If you don't have a good answer, you

[06:12] probably don't need it yet. Number six, don't confuse fast with durable. This is especially important with in-memory systems. They're fast, that's why they're useful, but speed doesn't tell you whether the data belongs there. Ask yourself one question, what happens if I lose everything in this system? If the application can rebuild the data from another source, that's very different from losing the actual business record. A cache can disappear and be populated again. A customer's order history can't simply be treated that way. So, when

[06:43] you're evaluating a storage system, don't look only at latency. Look at durability, look at recovery, look at replication, and ask whether the data can actually be recreated. The simple rule is, fast storage is great for data that benefits from speed. Durable storage is essential for data the business can't afford to lose. Number seven, think about what happens after deployment. Choosing the database is only the beginning. Someone has to operate it. Who handles backups? Who

[07:13] monitors performance? Who manages failover? Who performs upgrades? Who investigates an incident? Who restores the database when something goes wrong? This is where managed database services can make a big difference. A managed service can remove a lot of infrastructure work, which means your team can spend more time building the application instead of operating database servers. But, managed doesn't mean automatic. You still need to design the schema. You still need to understand the queries. You still need to control access. And you still need to understand the pricing

[07:44] model because cost changes as the workload changes. A database that looks cheap during development might become expensive once traffic increases significantly, and infrastructure isn't the only cost. Engineering time matters, too. A database that is cheaper to run but requires a lot of manual operational work may cost more overall than a managed option. And there's one more thing I would test before committing. What happens when it fails? Don't just read that backups exist. Restore one. Don't just read about failover. Test it.

[08:17] Don't just look at average latency. Run realistic queries with realistic concurrency and look at P95 and P99. The goal isn't to prove that the database works when everything is healthy. The goal is to understand how the system behaves when it isn't. So, what should you actually choose? For many applications, you don't need an exotic answer. Start with a general-purpose database that fits the workload you actually understand. Build the application. Measure the real bottlenecks. Optimize the queries.

[08:48] Add caching when you have a caching problem. Add search infrastructure when search becomes a real requirement. Move toward distributed storage when the workload actually demands it. And use managed services when the operational benefits are worth the cost. Also, think about how difficult it would be to change your mind later. Can you export the data? How tightly is your application coupled to the database? How much code depends on database specific features? You don't need to eliminate every form of lock-in. You just need to understand what you're committing to. And that's really the bigger lesson

[09:19] here. Database selection isn't about finding the technology with the longest feature list. It's about choosing a system that fits your workload and understanding the consequences of that choice.
