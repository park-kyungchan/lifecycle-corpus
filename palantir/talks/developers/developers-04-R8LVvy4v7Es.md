---
event: developers
index: 4
video_id: R8LVvy4v7Es
title: "Code Repositories | How to Write Incremental Data Transforms in Palantir Foundry"
url: https://www.youtube.com/watch?v=R8LVvy4v7Es
duration: 8:19
session_type: tutorial
speakers:
  - name: "Unknown speaker 1"
products: [Palantir, Foundry, Code Repositories]
organizations: []
summary: A tutorial on writing incremental data transforms in Palantir Foundry. It explains why recomputing whole datasets is costly and shows how incremental transforms process only new transactions. The presenter demonstrates update transactions that force a full rebuild, append transactions that compute only new rows, and the effect of adding a column. The semantic version parameter is shown as the way to force a full recompute.
keywords: [incremental transforms, transactions, append transaction, update transaction, semantic version, code repositories, datasets, build, recompute, pyspark, csv ingestion, process timestamp]
source: palantir/raw/talks/developers/developers-04-R8LVvy4v7Es.md
corrections: 19
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Code Repositories | How to Write Incremental Data Transforms in Palantir Foundry

## TL;DR
- Recomputing multiple terabytes or petabytes of data is costly and leaves users with stale data until the computation finishes.
- Incremental is an annotation on a transform that detects new transactions in a dataset and computes only those.
- Re-uploading a file with the same name creates an update transaction, which invalidates incrementality and forces a full recompute.
- Uploading a file with a new name creates an append transaction, and only the new rows are processed on the next build.
- Added logic or a new column is not applied to rows that were already computed unless the full dataset is recomputed.
- Bumping the semantic version parameter forces a non-incremental build of the whole dataset.

## Outline
1. [00:15-00:52] Why incremental computation matters
2. [00:52-01:31] Creating the dataset and repository
3. [01:31-02:49] Non-incremental builds and update transactions
4. [02:49-04:07] Append transactions with a new file
5. [04:07-05:25] Invalidating a transaction and edge cases
6. [05:25-06:41] Appending a third file and adding a new column
7. [06:41-08:19] Recomputing everything with semantic version and closing

## Transcript
### [00:15-00:52] Why incremental computation matters

[00:15] **Unknown speaker 1:** Doing battery [?] computations can be incredibly costly, not only from a compute standpoint but also because it impacts your users. If you're recomputing multiple terabytes or petabytes of data, it can take time, and your users are going to be seeing stale data until your computation finishes. So if you have a dataset with multiple terabytes of data in it and you have 1 million euros [?], why don't we just recompute the 1 million euros [?]? The code didn't change, so we can avoid recomputing the whole historical data. This will allow the computation to be done in seconds, bringing new data to your users.

### [00:52-01:31] Creating the dataset and repository

[00:52] **Unknown speaker 1:** Let me show you how you can compute incremental transforms within Foundry. So let's create a dataset and upload some data that I have in a CSV file within my computer. For that, I just need to drag it into a new dataset within Foundry, confirm that I'm importing that in accordance with the policy of my stack, and hit upload. Once that file is uploaded, I can see the rows in the data on the interface. So now that you have some data within Foundry, let's also create a repository here. I'm going to jump you right into the end of the process; you already have other videos showing this. So let's just create some code to add a process timestamp into our dataset so that we know when every build runs.

### [01:31-02:49] Non-incremental builds and update transactions

[01:31] **Unknown speaker 1:** Here we can see it run at 12:42. If we keep hitting build, it's just going to keep recomputing, and that timestamp is just going to keep incrementing. Now the last time I built, here you can see that the build is at, and we can see in the process timestamp that it's 12:46 as well. Now we want to explain incremental, so let's go into it. You can start by searching on the docs for "incremental", and it gives you a write-up of how it works technically. It's just an annotation that you can put into your transform that will detect if new transactions exist within your dataset and compute those. Transactions on themselves are the files that exist within your dataset. Here we can see that the CSV file we added already exists there, which represents those two columns. Now, if you keep re-updating the data with the file name being always the same, what you're doing is actually generating what we call an append, sorry, an update transaction, and that update transaction just replaces the file every time. Every time a file is replaced, you're invalidating the incrementality for that file in itself, and you're going to ask for it to be recomputed. So here, because we updated the file with the same name, we're generating an update transaction. Once built, it's just going to rebuild the whole thing.

### [02:49-04:07] Append transactions with a new file

[02:49] **Unknown speaker 1:** You see there is no new file in the files, and if I hit build, our snapshot timestamp, in this case, sorry, our process timestamp, is just going to keep updating to the latest time. Here we can see again 12:59, and we see in the process timestamp 59 as well. So let's create an actual new transaction. We can do that by creating a new file. In this case, let's add another row, save it with a different name, transactions2.csv, and again just drag it to the interface and hit confirm. There are other ways to ingest it into the, into the, but here we're just showing it. As you can see, you were generating an update transaction, sorry, in this case an append transaction shows up here on the history, each one of the transactions, and it shows here as well one file extra in the dataset. So once we build, only the new transactions are actually going to be processed. So you can see here that the first three rows still have the old process timestamp, and the new row that is from the new transaction was already processed at 1:03 PM, which is this row here.

### [04:07-05:25] Invalidating a transaction and edge cases

[04:07] **Unknown speaker 1:** So let's now invalidate a transaction. In this case, let's re-upload a file with that already, transactions.csv, which are the first three rows. We can delete the rows, just upload them again, go through, generate a new update transaction, import, and validate. Like, there are a million ways of ingesting data into Foundry; we'll cover that in other videos. So here you can see, because we've rebuilt, we invalidated the transaction that already existed. It forced the incremental pipeline to recompute everything. You can now see that the process timestamp, all of them have the same time, which is 1:06 PM. So let's add some more data to show some edge cases. Within here we're adding a new row. I accidentally skipped ID number four, but it's okay, it doesn't really matter. We add the file called transactions3.

### [05:25-06:41] Appending a third file and adding a new column

[05:25] **Unknown speaker 1:** We're going to drag it in again. We're going to create a new append transaction, which just adds an extra file. We can confirm that within both the history and within the details. The row itself doesn't show up in order, but that's because when rendering a preview, it just randomly loads the files. So the order within the files is going to be retained; outside of the files, it isn't, but that's fine. Here you can see that only the new row actually got recomputed. If you keep hitting build here, you're just going to end up always getting the same timestamp, because the data is not getting recomputed again. We can also see this by adding a new column or some new [?] and hitting rebuild, because although that had already been computed, the new logic is not going to be applied to any of the rows that had already been computed. However, if you keep ingesting data, for example, here we're going to add another row of data, now transactions4, this new data will already run the whole code, and we'll already get that new row that we added in PySpark. Here again you can see that it's another append transaction. The file is there now, and it has transactions4.

### [06:41-08:19] Recomputing everything with semantic version and closing

[06:41] **Unknown speaker 1:** If we hit build, the column four bar [?] is going to continue being null for all the other columns. Now it is present in this new row of data that we just added, as you can see here. Now, what about if I want to actually recompute it on all the other data? So in this case, you need to recompute your whole dataset, meaning that you need to bump the incrementality and say, let's do a build that is not incremental for once. To do that, we actually have a parameter in the incremental that we call semantic version, that tracks when it was the last time that your whole code ran. Bumping semantic version, which defaults to n [?], will force your whole pipeline to be recomputed, or in this case, your whole dataset is going to be recomputed, and that new column that you just added is going to now show present in all transactions, as you can see here after the build finishes. That's pretty much a tester of i'll [?]. There are some other parameters that you can explore in the documentation, namely to verify the inputs are incremental and to do so, and to play around with some more advanced things. We may cover those in future. So for now, thank you for listening in and see in the next video.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Dataset size example for why incremental matters | Multiple terabytes or petabytes of data | 00:15 |
| Recompute time with incremental builds | Seconds | 00:15 |
| First build timestamp | 12:42 | 01:31 |
| Second build timestamp (non-incremental, update transaction) | 12:46 | 01:31 |
| Same-name file re-upload creates | Update transaction, which forces recomputation of the whole dataset | 02:10 |
| New differently named file creates | Append transaction; only the new rows are processed | 03:28 |
| Timestamp of newly processed row after append | 1:03 PM | 04:07 |
| Timestamp of all rows after invalidating re-upload | 1:06 PM | 04:47 |
| Adding a column without new data | New logic is not applied to rows already computed | 06:02 |
| Forcing a full recompute | Bump the semantic version parameter of incremental | 07:19 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:15 | battery computations | battery [?] computations | low | Probably a different word (for example "batch"), but not certain; raw kept |
| 00:15 | 1 million euros | 1 million euros [?] | low | Likely a mishearing of a data-size term (rows); not certain; raw kept |
| 00:52 | scv file | CSV file | high | The dataset is uploaded from a CSV file |
| 02:10 | sav file | CSV file | high | Same CSV file as uploaded earlier |
| 03:28 | transactions2 dot suv | transactions2.csv | high | CSV extension misheard |
| 04:07 | transactions.suv | transactions.csv | high | CSV extension misheard |
| 01:31, 02:49, 05:25 | reheating build | hitting build | medium | Speaker repeatedly hits the build button |
| 02:10 | an append sorry an updated transaction | an append, sorry, an update transaction | medium | Normalised to the Foundry transaction type names Append and Update |
| 03:28 | an app and transaction | an append transaction | high | Transaction type Append |
| 04:47 | interesting date into foundry | ingesting data into Foundry | high | Context: "a million ways of ingesting data" |
| 05:25 | transaction three | transactions3 | medium | File naming follows transactions, transactions2 |
| 06:02 | pi spark | PySpark | high | Product name |
| 06:02 | some new | some new [?] | low | Incomplete or misheard phrase; raw kept |
| 06:02 | transactions far | transactions4 | medium | File sequence transactions, transactions2, transactions3 continues to four |
| 06:02 | pen transaction | append transaction | medium | Transaction type Append |
| 06:41 | has transactions for | has transactions4 | medium | Fourth file in the sequence |
| 06:41 | four bar | four bar [?] | low | Column name unclear; raw kept |
| 07:19 | defaults to n | defaults to n [?] | low | Default value unclear; raw kept |
| 07:19 | tester of i'll | tester of i'll [?] | low | Unintelligible; raw kept |
