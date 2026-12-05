---
event: aipcon6
index: 2
video_id: 8wX9YjrR_1k
title: "Revolutionizing Supply Chain Agility for the Frosty | Wendy’s QSCC at AIPCon 6"
url: https://www.youtube.com/watch?v=8wX9YjrR_1k
duration: 10:18
session_type: customer-talk
speakers:
  - name: Pete Suerken
    role: President and CEO of QSCC (Quality Supply Chain Co-op), the supply chain provider for Wendy's
products: [Palantir]
organizations: [Wendy's, QSCC, Palantir, Girl Scouts of America]
summary: Pete Suerken, president and CEO of QSCC (Quality Supply Chain Co-op), explains why Wendy's supply chain is complex, with fresh never-frozen beef and milk-based Frosties creating shelf life problems, and why the industry's habit of carrying more inventory is unsustainable. He describes how Palantir started from how QSCC actually makes decisions. In a live demo during a Girl Scouts Thin Mints syrup promotion, the system flags a shortage in the Oregon distribution center, recommends cutting orders to specific stores, and then flags a 10,200 case network-wide shortage with a production and raw material plan. He says the work took five minutes versus a full day for 15 people a year earlier, and that it improves agility in promotions and marketing decisions.
keywords: [wendy's, qscc, supply chain, inventory, shelf life, frosty, thin mints promotion, order recommendations, distribution centers, production planning, raw materials, agility, decision-making, customer story]
source: palantir/raw/talks/aipcon6/aipcon6-02-8wX9YjrR_1k.md
corrections: 6
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Revolutionizing Supply Chain Agility for the Frosty | Wendy’s QSCC at AIPCon 6

## TL;DR
- QSCC is the supply chain provider for all of Wendy's internationally, and its fresh, never frozen North American beef and milk-based Frosties create shelf life challenges.
- The speaker says the industry norm of 30 days of inventory per item for a $9 combo meal means carrying $370 million in ingredients across North America.
- Palantir started by asking what QSCC uses today to make decisions and proposed starting from there, despite data being in Excel spreadsheets and on laptops.
- In the demo, the system flagged a thin mint syrup problem in the Oregon distribution center and recommended cutting orders to stores with more than three days of inventory.
- The system also flagged a 10,200 case network-wide shortage, recommended ordering 3,500 cases, and laid out production and raw material steps (10 steps in the plan).
- The speaker says the demo took five minutes, versus 15 people all day a year earlier.
- The speaker says the faster supply chain allows quicker marketing decisions, such as stopping a promotion or shipping product regionally, while mitigating risk.

## Outline
1. [00:05-01:17] Supply chain complexity and the inventory problem
2. [01:17-02:34] Partnering with Palantir
3. [02:34-04:06] Managing inventory alerts: thin mint syrup in Oregon
4. [04:06-04:59] Executing the order cuts
5. [04:59-07:26] Dynamic supply action: a network-wide shortage
6. [07:26-07:58] Executing the recommended orders
7. [07:58-09:02] Efficiency gains
8. [09:02-10:18] Improved agility and conclusion

## Transcript
### [00:05-01:17] Supply chain complexity and the inventory problem

[00:05] **Pete Suerken:** Good morning. My name is Pete Suerken. I'm the president and CEO of QSCC. For those of you who don't know, it stands for Quality Supply Chain Co-op. We are the supply chain provider for all of Wendy's internationally. Now, why are we here today? Well, as you can tell by the numbers on the screen, we run a relatively complex supply chain. A couple of things that go into that, that drive incremental complexity, is that when we make your cheeseburger, it's made with fresh, never frozen North American ground beef. Provides a little bit of a shelf life challenge. The other thing we do, our Frosties have actual milk in them. That's a shelf life problem as well. So, that drives a little bit more complexity into our supply chain than some of our competitors. The other thing that you should know about the food service supply chain world is that for the last 30 or 40 years, the answer to any problem has simply been this: buy more. Just put more in inventory. And it's gotten to the point in our industry in which the average company somehow, someway, has gotten to the point where they believe that to service a $9 combo meal, we have to have 30 days of inventory of any one thing sitting across our entire network.

### [01:17-02:34] Partnering with Palantir

[01:17] **Pete Suerken:** That $9 meal means I'm carrying $370 million in ingredients somewhere in North America. That seems like a lot of money. Our industry has gotten so challenged, our margins have shrunk. We've got labor costs. Continuing to carry inventory at these type of numbers simply isn't possible. So, we set about to make a change. That leads us to where we are today. We met with all kinds of companies and one of those companies was Palantir. Palantir came to us and they actually came back to us and said, "Okay, what do you use today to make decisions?" and we hadn't really thought about it that way. And after they answered that, we said, "Well, okay, here's what we use. Here's what we do." And their answer was simply this: "Well, let's start there." That was a revolutionary moment for us. To that point, everyone told us all of the reasons we couldn't do what we wanted to do. Your data is too terrible. It's all over the place. It's in Excel spreadsheets. It's on laptops. The moment that Palantir said yes, it was one of those times we're like, "Wait a minute, we're not crazy. We can actually do this." So, we're going to show you what we've been working on and what we've been building. Here's a current promotion that we're in.

### [02:34-04:06] Managing inventory alerts: thin mint syrup in Oregon

[02:34] **Pete Suerken:** As you can see on the left, those are actual orders from our 6,500 restaurants coming in. This is for Frosty vanilla and chocolate as well as Thin Mints cookie syrup from the Girl Scouts of America promotion that we're currently in. And you see those orders come in, the system processes them as long as there's not a problem. But lo and behold, as you can tell, the top line, there seems to be a problem. We seem to have an issue with thin mint sauce in our Oregon distribution center. So, let's take a look at our Oregon distribution center. Well, we've got 11 cases on hand. We've got 70 on order. And by the looks of this, the good news is we have four days of supply in the entire system. So, we've got plenty. It's just not in the right place. So, let's go in and start to take a look to figure out what exactly we can do immediately. The system recognizes, "Okay, here's what you should do. Cancel or reduce orders to the stores that are getting deliveries tonight out of Oregon. Change the rule to where if they have more than three days of inventory, cut orders." And as you can tell, those are specific stores. Clifton, Homestead, Bozeman, those are stores serviced out of that DC. So, the system is looking at each one of their inventories individually and trying to figure out, "Okay, well, if they cut orders, can they make it to the next time they get a truck, which is going to be three to four days later?" Well, okay, we took a look at that. Now, let's take a look at another solution.

### [04:06-04:59] Executing the order cuts

[04:06] **Pete Suerken:** Let's say we wanted to bring in syrup from another distribution center. Let's look at Vancouver. We could bring it out of our Vancouver distribution center. We could also look at Sacramento. We've got some spare capacity there. So, we could bring it out of either one of those DCs. But, you know, that's a whole lot more complicated than what we need to be. Why not just take what the system's telling us to do? So, we go in here, we click execute. The system then comes in. We change the rule. Three days of inventory. Lo and behold, it should cut orders. It cuts the orders. And as you can see, all of these are every one of our stores that it now cuts the orders to. So if it had more than enough days, it cuts the order to that store. In the case of Bozeman, Montana, they didn't have enough days, but they ordered five cases, but they still gave them two. So the system was smart enough to recognize who could get through and who couldn't.

### [04:59-07:26] Dynamic supply action: a network-wide shortage

[04:59] **Pete Suerken:** But then the system also noticed another problem. We're 10,200 cases short of SER [?] across the entire network. That's a real problem. So the system is now flagging an additional inventory problem that we need to go look into. So let's go take a look and figure out what kind of actions we need to fix that problem. So here's our supplier. Here's all the distribution points that that supplier ships from. And immediately it tells us there's 8,300 cases available. You're 10,200 cases short. And most importantly, "Hey, dummy, you need to order 3,500 cases right now. You've got to get that done right now." The system then allows us to go look at each individual distribution point for those cases and say, "Okay, for the case of Oregon, they're serviced out of Utah. Well, how many cases does Utah have and how bad is that situation?" Well, it shows here they're negative 110 cases. So now I can come down and I can take a look at here is what our production graph starts to look like. As you can clearly tell, this is what we have. This is what it would take. And on the 17th of March, we go negative on inventory. So now we're starting to build out what has to happen, when does it have to happen by, and how often it has to happen, and down to the DC level. So these are the DCs that they actually ship from. So let's get into production. Looks like I need to make 5,800 cases pretty quick. I've got 3,000 cases worth of raw material on hand. And I'm short 2,800 cases of inventory to actually go make the product. So the model actually models out when we have to order raw materials, when we have to get into production, when we have to ship to the DC, and then when that DC has to ship to our DC. Then it breaks it down to an even simpler model. Here are the 10 steps that are going to happen to keep you in supply. And that's what these lower things are. So you can go through everything from production to which DC ships to what DC. These are the things that need to happen. So we've now looked at this. We know the timeline. We know we've got to go ahead and get raw materials on order. We know we've got to get production scheduled. So we start to look at all this and we go, "Okay, we need to do that." But let's not forget, we need to order 3,500 cases immediately.

### [07:26-07:58] Executing the recommended orders

[07:26] **Pete Suerken:** So we go back up to the top. We go to the execute recommended orders. We close up our inventory. We know what that is. Execute the order and it immediately starts to place all those orders. All of those orders then roll over to placed. The system updates itself. All the orders are placed. All the production starts to go in. Now we come down to the bottom and we say, "Okay, go. Let's order the raw materials. Let's put all of that in motion. Execute. Done." With any luck, the system's balanced. See if it did what it did.

### [07:58-09:02] Efficiency gains

[07:58] **Pete Suerken:** Systems balanced. Now, that took me five minutes. A year ago, that would have taken us 15 people all day calling distribution centers, manufacturing points, checking with individual restaurants to make sure they were okay or not okay. It would have taken us all day. And then the beauty of it is we would have come in the next day and done the exact same thing, the exact same thing again. And the frustrating part of that is as people do this work, it's maddening because you don't have enough information at your fingertips to actually make the right decision. You know what you're doing is not correct because the human mind can't contemplate the amount of scenarios that you need to think through to solve the problem correctly. So, we've kind of looked at this and now all of a sudden, we've not only fixed our inventory problem. We've now taken a problem that would go on for weeks and days and fixed it in five minutes, making our people incredibly efficient. Nobody likes to do a job in which they know they can't do it right. This gives them the tool to do it and do it quickly and efficiently.

### [09:02-10:18] Improved agility and conclusion

[09:02] **Pete Suerken:** Next, the other thing we've done is we've changed the agility of our entire company. Think about that for a moment. If a promotion is not working, how quick can we get out of it? How fast can we stop a promotion? Let's say there's a regional preference to a flavor. I want to ship out of New York into the Midwest. We start to move stuff around far quicker. Now, all of a sudden, the agility of my supply chain allows us to make better and quicker marketing decisions based on what's working and what's not working, and mitigating risk at the same exact time. So, that's our story. That's what we're using Palantir for. A huge call out to the Palantir team who believed in us and who works with us every day. Thank you guys so much for that and for giving us the opportunity to be here today. The most important thing today is this. To celebrate our partnership, all of you that are here, join us for a vanilla and chocolate Frosty in the back at break. I know for those of you on the live stream, please stay on for a special announcement. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Role of QSCC | Supply chain provider for all of Wendy's internationally | 00:05 |
| Industry inventory norm | 30 days of inventory of any one item to service a $9 combo meal | 00:42 |
| Ingredients carried | $370 million somewhere in North America | 01:17 |
| Restaurants sending orders | 6,500 | 02:34 |
| Oregon DC thin mint syrup | 11 cases on hand, 70 on order | 03:06 |
| Days of supply in entire system | 4 days | 03:06 |
| Rule changed | Cut orders if a store has more than three days of inventory | 03:06 |
| Bozeman, Montana order | Ordered 5 cases, given 2 | 04:37 |
| Network shortage | 10,200 cases short; 8,300 cases available | 04:59 |
| Recommended order | 3,500 cases immediately | 04:59 |
| Utah position | Negative 110 cases | 05:39 |
| Inventory goes negative | 17th of March | 05:39 |
| Production needed | 5,800 cases; 3,000 cases of raw material on hand; short 2,800 cases | 06:15 |
| Plan steps | 10 steps to keep supply | 06:50 |
| Time taken in demo | Five minutes | 07:58 |
| Prior effort | 15 people all day | 07:58 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:05 | Pete Cirkin | Pete Suerken | high | Speaker named in the video description as Pete Suerken, President and CEO of Wendy's QSCC; the talk's self-introduction was misrecognized |
| 01:17 | Palunteer (2 times) | Palantir | high | Company name misrecognized; the talk is a Palantir AIPCon session |
| 01:17 | sat about | set about | medium | Idiom "set about to make a change"; ASR homophone |
| 01:55 | Palunteer | Palantir | high | Company name misrecognized |
| 03:45 | Bosezeman (also at 04:37) | Bozeman | high | Montana city name misrecognized; 04:37 text says "Montana" |
| 09:41 | Palunteer (2 times) | Palantir | high | Company name misrecognized |
