---
event: developers
index: 3
video_id: GUP99JByHxQ
title: "Quiver | How to Build an Analysis in Palantir Foundry"
url: https://www.youtube.com/watch?v=GUP99JByHxQ
duration: 7:11
session_type: tutorial
speakers:
  - name: Unknown speaker 1
products: [Foundry, Quiver, Ontology]
organizations: [SkyWest Airlines]
summary: This first video of a Quiver series shows how to build a point-and-click analysis on Ontology-backed data, using hypothetical SkyWest Airlines flight cancellations. It covers creating and saving an analysis, adding object sets, following Ontology links to get flights, and building line and pie charts. It then drills down on cancelled flights, segments them by reason, and cleans up the canvas using the dependency graph. It closes by noting that charts update automatically with new data and that the analysis can be reused for other airlines.
keywords: [quiver, analysis, ontology, object sets, line chart, pie chart, drill-down, dependency graph, analysis lineage, point-and-click, flight cancellations, dashboards]
source: palantir/raw/talks/developers/developers-03-GUP99JByHxQ.md
corrections: 2
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Quiver | How to Build an Analysis in Palantir Foundry

## TL;DR
- Quiver supports point-and-click analyses and custom dashboards on data modeled into an Ontology, without SQL statements or joins.
- An analysis can be started from the applications sidebar or from an object in the data lineage; saving in the "Your files" folder keeps it private unless shared.
- Ontology links to other object sets, predefined by data engineers, are used to fetch all flights of an airline instead of joining tables.
- About two percent of the SkyWest Airlines flights in the example were cancelled, and weather appears to be a major driver of cancellations.
- Analysis lineage is captured in the dependency graph, so intermediary steps can be removed from the canvas without breaking charts.
- Because the object sets are backed by an updating pipeline, new data updates the charts automatically, and the analysis can be reused for other airlines.

## Outline
1. [00:15-00:53] Introduction to Quiver
2. [00:53-02:11] Creating an analysis and adding data
3. [02:11-03:32] Flights over time using Ontology links
4. [03:32-04:50] Cancellations pie chart and drill-down
5. [04:50-05:29] Cancellation reasons over time
6. [05:29-06:10] Analysis lineage and cleaning up the canvas
7. [06:10-07:11] Automatic updates, reuse and next videos

## Transcript

### [00:15-00:53] Introduction to Quiver

[00:15] **Unknown speaker 1:** Have you ever been in a situation in which you've had to reanalyze large volumes of data that keep on changing, and you didn't have a technical or a code-savvy person in the room to help you build such an analysis? Well, let me introduce you to a tool called Quiver. Quiver allows you to build analyses and custom dashboards in a point-and-click way, and at the same time allows you to reap the benefits of a predefined Ontology. That really means that you don't have to worry about SQL statements or joins anymore, but you can really focus on analysis. In this series we will introduce you to we'll start with a very simple analysis, and then we'll get more complex as the series moves along.

### [00:53-02:11] Creating an analysis and adding data

[00:53] **Unknown speaker 1:** Let's get started. In this first video we will walk you through how to create an analysis using the hypothetical example of flight cancellations at SkyWest Airlines. There are multiple entry points from which you can start a new analysis. Let's look at the simplest one here and navigate to the applications sidebar to create a new analysis from there. In order to start the analysis, you will first need to define where you would like to save it. Keep in mind that if you save your analysis in the "Your files" folder, your analysis will be private unless you explicitly share with someone. If you started your analysis directly from an object in your data lineage, the analysis will pre-populate with all instances of this object type such that you can get started right away. Otherwise, and this is what we're showing you, you can add data to your analysis by using the selection menu. Now that we have objects in our analysis, we would like to start to analyze the SkyWest Airlines in particular in more

### [02:11-03:32] Flights over time using Ontology links

[02:11] **Unknown speaker 1:** So we will drill down to this particular. Let's begin with a quick overview of all flights that SkyWest Airlines has facilitated over time. To fetch all flights, we will make use of the Ontology and the links to other object sets that have been predefined by our data engineering colleagues. This is the point where you would have to typically join up tables in a non-Ontology-centric world. If you have questions about what an Ontology actually is, please refer to the Ontology video of the Foundry reference project. So practically, we will need to search around and get all flights which are related and they were executed by this particular airline. Now that we have all of these flights, we would like to see how many of these flights have been performed over time. For that purpose, let's create a quick line chart. Rather than seeing the tendency by week though, we would like to have an overview by month, so let's adapt that. Now we can give our plot a recognizable and then style the legend to make it a bit more readable. Now we know that SkyWest is flying more

### [03:32-04:50] Cancellations pie chart and drill-down

[03:32] **Unknown speaker 1:** And more over the course of the last couple of months. It would be great to know how many of those flights are actually being cancelled. Now for that purpose, let's create a quick pie chart. In our data we have a boolean flag that tells us whether a flight has been cancelled or not. Let's use that boolean flag for the pie, and to make it easier to understand for non-technical consumers of this analysis, let's also rename the zeros and ones into "not cancelled" and "cancelled". Now by looking at this pie chart, I can tell that about two percent of the flights have been cancelled. I would like to now drill down on these flights and explore them further. We will rename this drill-down object set to reflect that we have only included cancelled flights. We would like to now have an overview of how many flights have been cancelled over time and compare that to the flights that haven't been cancelled. Let's create another line chart for that. It seems like there is quite some

### [04:50-05:29] Cancellation reasons over time

[04:50] **Unknown speaker 1:** Fluctuation in the cancellation. Luckily, we also have information in the data that tells us for what reason flights have been cancelled, so let's now segment our plot to display the proportion of cancellation reasons over time. When we look at the segments, it appears that the weather is a major driver of cancellations for this particular. So now let's organize our findings a bit more and clean up our canvas. One very important concept in Quiver is analysis lineage, which is captured in the dependency graph.

### [05:29-06:10] Analysis lineage and cleaning up the canvas

[05:29] **Unknown speaker 1:** The dependency graph enables us to clean up our view and not to have to worry about which chart is derived from which object set in the drill-down analysis. This also means that we can remove intermediary steps in our analysis from the canvas without breaking any. We have a separate video on how to exactly navigate the dependency graph, so we won't go into too much detail here, but please check out the rest of our series in order to learn more. Now we can also reorder any chart to best convey the outcome of the. Finally, don't forget to save your

### [06:10-07:11] Automatic updates, reuse and next videos

[06:10] **Unknown speaker 1:** So now, since our analysis is based on object sets that are backed by an updating pipeline, any incoming new data will automatically update our charts. Because we are leveraging the Ontology and specifically the airline's, we have created an analysis that can be interchangeably used for all other airlines too, simply by selecting another airline from our list. Now we know how to build our first analysis in Quiver. In the following videos we will go into more detail, and we will show you, for instance, how to build ad hoc aggregations and also how to use parameters, such that you can transform your analysis into a dashboard for end users to interact with directly. Thank you for watching, and see you in the next video.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Example used | Hypothetical flight cancellations at SkyWest Airlines | 00:53 |
| Privacy of saved analysis | Private in the "Your files" folder unless explicitly shared | 00:53 |
| Share of cancelled flights | About two percent | 03:32 |
| Main cancellation driver | Weather appears to be a major driver | 04:50 |
| Analysis lineage | Captured in the dependency graph | 04:50 |
| Next videos | Ad hoc aggregations; parameters to turn an analysis into a dashboard | 06:10 |

## Corrections log
| Time | Raw | Corrected | Confidence (high/medium/low) | Reason |
|---|---|---|---|---|
| 02:11 | autology video | Ontology video | high | Context: speaker refers to the video explaining what an Ontology is |
| 00:53 | sky west airlines | SkyWest Airlines | high | Company name |
