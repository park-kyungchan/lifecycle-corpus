---
event: devcon-archive
index: 4
video_id: NrDiXtbpzIM
title: "DTN: Beyond Building: Accelerating Value Delivery with Foundry"
url: https://www.youtube.com/watch?v=NrDiXtbpzIM
duration: 8:28
session_type: customer-talk
speakers:
  - name: Nick Malkiewicz
    role: VP of Engineering, DTN
products: [Foundry, Ontology, Pipeline Builder, Workshop, Quiver]
organizations: [DTN, Palantir, McKinsey, Snowflake]
summary: Nick Malkiewicz, VP of Engineering at DTN, explains why DTN chose Palantir after struggling to build its own platform. He describes a 3-day boot camp that produced a demand forecasting application and an eight-week replatforming that delivered the first three modules of the Fuel Hub (real-time stock view, demand insights, contract performance). He demos the modules built with Workshop, Quiver and custom TypeScript functions, shares adoption metrics since September, and closes on the cultural change of building with customers.
keywords: [dtn, fuel hub, replatforming, ontology, pipeline builder, workshop, quiver, demand forecasting, stock outages, boot camp, custom functions, typescript, grain hub, builders]
source: palantir/raw/talks/devcon-archive/devcon-archive-04-NrDiXtbpzIM.md
corrections: 19
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# DTN: Beyond Building: Accelerating Value Delivery with Foundry

## TL;DR
- DTN has over 150 products, north of 300 engineers and well over 20 technology stacks, and found it spent most of its time building its own platform rather than customer value.
- A 3-day Palantir boot camp produced a rudimentary demand forecasting application.
- In eight weeks, starting in September, DTN built the first three modules of its Fuel Hub: real-time stock view, demand insights and contract performance.
- The Ontology behind the Fuel Hub has well over hundreds of objects representing DTN's downstream refined fuels domain.
- Reported metrics: 150 weekly active users, 18 data sources ingested, 120 sub-applications by October, 264 builders on the platform.
- Fuel Hub and Grain Hub are planned for limited availability in the month of the talk.

## Outline
1. [00:00-01:17] DTN and the decision to build a platform
2. [01:17-02:36] Why Palantir won
3. [02:36-04:30] Real-time stock view module
4. [04:30-05:47] Demand insights module and start of contract performance
5. [05:47-06:25] Contract performance details
6. [06:25-07:42] Results since September and roadmap
7. [07:42-08:28] Culture change and closing

## Transcript
### [00:00-01:17] DTN and the decision to build a platform

[00:00] **Nick Malkiewicz:** My name is Nick Malkiewicz, VP of Engineering at DTN. DTN is a data, analytics and technology company that enables confident decisions for our customers to improve their bottom line operations. We're currently focused in three different sectors: agriculture, energy and weather. In fact, DTN is the largest private weather company in the world. We have a complex landscape: over 150 different products, north of 300 engineers and a veritable cornucopia of technology stacks, well over 20. So as you can imagine, we're highly motivated to make things modular and reusable, so we decided to build our own platform. But it turns out it's not that easy. It's difficult to define standards and best practices and to inform and enforce those. It's arduous to connect typically disconnected functions, such as data engineers, data scientists and frontend engineers. And it's difficult to build connectors to a variety of different data ingestions. We found that we spent most of our time actually building the platform as opposed to building value for our customers on top of it.

### [01:17-02:36] Why Palantir won

[01:17] **Nick Malkiewicz:** So we decided to evaluate third-party platforms and, well, big surprise, I'm here on stage because Palantir won. But why did Palantir win? Well, we had a 3-day boot camp, and in those 3 days we built a rudimentary demand forecasting application. Again, three days, very impressive. There's an Ontology that we all know about, a digital twin, a powerful base layer that allows us to build that AI value on top of that for our customers. Pipeline Builder democratizes everything from data ingestion and transformation to making that data available via APIs and Ontology objects. There's well over 200 connectors, everything from S3 buckets to ERP systems to Snowflake, you name it, we've got access. We have familiar tools like JupyterHub, RStudio Workbench and VS Code. And lastly, we have help from internal experts like Lucas, George, Miles and Alexandra. You guys can pay me later for the shout-out there. In eight short weeks, yes, eight weeks, we started in September, along with Palantir's help we have built the first three modules of what we're calling our Fuel Hub. It's a dashboard. These three modules are used in a fuel supplier's daily standup so that they can have actionable insights.

### [02:36-04:30] Real-time stock view module

[02:36] **Nick Malkiewicz:** So what I'm about to show you, you're going to see mostly Workshop front end, but there's a massive amount of pipeline building and data science that went on behind the scenes, which led to the creation of an Ontology with well over hundreds of objects representing DTN's extensive domain experience in the downstream refined fuels industry. So let's take a look. This first module is what we're calling a real-time stock view. It allows a supply manager the ability to avoid stock outages or overages, and we do so by providing alerts ahead of time so that those suppliers can move fuel between terminals and rack cities. Up top here you're going to see the alerts for stock outages and overages. Clicking on one is going to open a modal and show historical supply versus demand at that terminal, as well as DTN's AI model forecast, the dashed lines, supply versus demand. We're leveraging Quiver here for the chart. If you'll notice, to the left of the map there, we have the ability to filter by rack city, terminal or product. Doing so would update the map as well as the table below to show the results. In fact, the table below shows a list of all the terminals. Clicking on one brings up that same model I showed before, again using Quiver there. Speaking of the table, as most of us know, you get column sorting and reordering out of the box, again free. Lastly, I want to show on this particular screen, in the alert date column, this data came back as an integer from the Ontology object, which isn't very useful. So we decided to use a custom function in VS Code. We wrote some TypeScript to change that integer to something that's user friendly. There you go, there's the TypeScript function that changed that to a date, again something usable for the user.

### [04:30-05:47] Demand insights module and start of contract performance

[04:30] **Nick Malkiewicz:** All right, next module. This one is called demand insights. The idea here is to allow a price analyst, same thing, to avoid stock outages or overages. Typically this happens seasonally, right, during Thanksgiving or Christmas or whatever holiday. So our solution is to provide historical and forecasted demand, taking into account things like weather, and show that at the terminal versus the entire market to help them with pricing. So up top you're going to be able to filter on rack city, terminal and product, and even a time window. That top graph there shows rack city demand versus the overall market demand, and the bottom graph shows it for a specific terminal and a specific product. We leverage Quiver for both of these, and on the top there we also use some custom functions in VS Code to make it a little more user friendly. All right, last module, contract performance. This one's for a sales manager, and look, they want to have customers that are predictable because it makes forecasting easy. Nobody wants to have fuel sitting at the terminal. So what we decided to do here is give them a performance score, and we do so by showing allocation versus lifting patterns per customer.

### [05:47-06:25] Contract performance details

[05:47] **Nick Malkiewicz:** So up top you're going to see a snapshot for the entire fuel supplier, all of their customers, their allocations versus liftings. Then under that you can filter by retail customer, location and product, so that table below is going to show all the allocations versus liftings which contribute to that performance. Again, here's another place where we used column sorting. On this one, I think we also used right-click, there we go, context menu for exporting. That table widget has a lot of stuff right out of the box. On the right-hand side you'll see the rate ability [?]

### [06:25-07:42] Results since September and roadmap

[06:25] **Nick Malkiewicz:** column, and we used custom formatting for that in Workshop. And then lastly, dark mode. Our app actually isn't even in dark mode. Rob Fender, who's sitting right in front of me, just did that for me to match the look and feel of this demo, so quite easy to do. All right, so look, it's quite impressive what we've accomplished since, again, September, but don't take my word for it. A senior partner at McKinsey said this was the fastest replatforming that they've ever seen. In September we went from zero to 259 speed runs [?], to 150 weekly active users, building to 18 different data sources being ingested. In October we ramped that to 120 sub-applications. We have a Grain Hub map rendering 8 million farmer objects, and machine learning models in the Ontology. Then coming this month, we're going to be launching the Fuel Hub and the Grain Hub to limited availability. We have 264 builders on the platform, very impressive. And then in the not so future, we've got DT and GPT [?], we're going to be automating our weather room tools, and we're going to be replacing Jira, woo, with an internal Foundry-based solution. So we're really excited about that.

### [07:42-08:28] Culture change and closing

[07:42] **Nick Malkiewicz:** But it's not just about what we're building, right? Look, we bought the Ferrari and now we're learning to drive it. We have enabled a culture that will move the needle with customers, one that values not being afraid to learn, having a passion around making customers successful and a bias towards outcome for those customers. We have refined how we build software, in particular how we reach product-market fit. It's now possible to demonstrate value in the product versus talking about things in the slide deck or Figma prototypes. No more Field of Dreams, if you build it they will come. We're actually building it right there with the customer, and it's amazing.

## Key facts
| Fact | Value | Time |
|---|---|---|
| DTN products | over 150 | 00:00 |
| DTN engineers | north of 300 | 00:00 |
| Technology stacks at DTN | well over 20 | 00:00 |
| Boot camp length | 3 days | 01:17 |
| Palantir connectors | well over 200 | 01:17 |
| Time to first three Fuel Hub modules | eight weeks, starting in September | 01:58 |
| Objects in the Ontology | well over hundreds | 02:36 |
| Weekly active users | 150 | 06:25 |
| Data sources ingested | 18 | 06:25 |
| Speed runs (as recognized) | 259 [?] | 06:25 |
| Sub-applications in October | 120 | 07:04 |
| Farmer objects rendered in Grain Hub map | 8 million | 07:04 |
| Builders on the platform | 264 | 07:04 |
| Fuel Hub and Grain Hub launch | limited availability, the month of the talk | 07:04 |
| McKinsey comment | fastest replatforming they had seen | 06:25 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:00 | malowitz | Malkiewicz | high | Surname given in the video description |
| 00:39 | connect TI typically disconnected | connect typically disconnected | medium | "TI" is a recognition artifact; removed |
| 01:17 | paler won / paler win | Palantir won / Palantir win | high | Company name; talk is about choosing Palantir |
| 01:17 | boot boot camp (3-day booth boot camp) | boot camp | medium | "booth" is a duplicate recognition of "boot" |
| 01:58 | Jupiter Hub | JupyterHub | high | Product name |
| 01:58 | our studio workbench | RStudio Workbench | medium | Known tool alongside JupyterHub and VS Code |
| 01:58 | paler help | Palantir's help | high | Company name |
| 02:36 | realtime stock view / fuel Hub | real-time stock view / Fuel Hub | medium | Normalized module name as spoken; description calls it Fuel Intelligence Hub (FIH), spoken name kept |
| 03:15 | quiver | Quiver | high | Palantir product name |
| 03:52 | qu quiver | Quiver | high | Stutter on product name |
| 03:52 | VSS code | VS Code | high | Visual Studio Code |
| 05:09 | vs code | VS Code | high | Visual Studio Code |
| 05:47 | rate ability | rate ability [?] | low | Possibly "rateability"; kept as heard |
| 06:25 | McKenzie | McKinsey | medium | Consulting firm; likely name |
| 06:25 | rep platforming | replatforming | high | Matches the description ("replatform") |
| 06:25 | 259 speed runs | 259 speed runs [?] | low | Number and term uncertain; kept as heard |
| 06:25 | week active users | weekly active users | medium | Standard metric name |
| 07:04 | DT and GPT | DT and GPT [?] | low | Likely a DTN-named GPT product; not certain |
| 07:42 | refin how | refined how | high | Truncated word in the recognition |
