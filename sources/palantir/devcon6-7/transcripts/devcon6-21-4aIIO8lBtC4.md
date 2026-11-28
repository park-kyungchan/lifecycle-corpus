# Startup Fellowship 002: Infiltrate Bio | DevCon 6

- **Event**: `devcon6` (#21)
- **URL**: https://www.youtube.com/watch?v=4aIIO8lBtC4
- **Duration**: `5:57` (`357`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=2`, `input_tokens=33479`, `output_tokens=1367`)

---

Here is the verbatim transcription of the video segment:

[00:00] Please welcome co-founder and CEO at Infiltrate  
[00:04] Bio, Jon Chen.  
[00:16] Hi,  
[00:17] I'm Jon Chen,  
[00:18] CEO and co-founder of Infiltrate Bio.  
[00:20] And we're we're building a platform to optimize cell and immune therapies for solid tumors.  
[00:27] If we could understand which immune cells actually get to tumors, we can build better therapies, select better candidates, and ultimately improve outcomes for patients.  
[00:36] One in three people will develop cancer at some point in their lifetimes,  
[00:40] and 90% of these will be solid tumors.  
[00:43] Next-generation therapies have shown incredible promise in blood cancers,  
[00:47] but solid tumors are still largely out of reach.  
[00:50] The real challenge is getting the cells to actually reach the tumor.  
[00:54] And so what we've done at our company is build a biomimetic platform  
[00:58] that recreates the physiology of the tumor blood vessels  
[01:00] and lets us watch how cells behave, how they roll, adhere,  
[01:05] to predict  
[01:07] the tumor infiltration potential of these cells.  
[01:09] The catch though, is that it produces an enormous amount of unstructured data that is really difficult to to deal with.  
[01:15] And so that's exactly why we chose to build on Foundry.  
[01:19] Essentially, our platform, our chip, is the sensor, and Foundry is the brain.  
[01:23] Initially, we thought we were building an analysis tool, just something to process our own data with  
[01:28] and to help us run our experiments faster.  
[01:31] What we didn't anticipate was how quickly we could build on Foundry and how that could take us from analysis to an actual product.  
[01:38] And within weeks, we had brought experiment metadata,  
[01:42] chip runs, machine learning off of our platform, quality metrics, et cetera, into one governed environment.  
[01:47] And that really helped us change how we looked at our business model.  
[01:50] Instead of keeping it internal, we could build a SaaS product  
[01:53] with the security and governance  
[01:55] that our partners expect.  
[01:58] So,  
[01:59] here's  
[02:00] the the architecture.  
[02:02] What you're looking at here is every sensor run,  
[02:05] fed into Palantir's ontology and modeled as an object.  
[02:08] So, each one of those nodes is a decomposed  
[02:11] construct from  
[02:12] the raw feed off of each individual sensor run.  
[02:16] And that breaks down into individual cell tracks,  
[02:19] and we recompose that  
[02:22] where each cell track then becomes its own object and assembles  
[02:26] back into each full  
[02:27] sample run.  
[02:28] And together that structure  
[02:30] essentially forms a digital a digital twin.  
[02:33] And our AI machine learning models built on Foundry turn that raw data into measurable attributes.  
[02:40] [Silence]
[03:50] at the different stages progressively through that drug development process. And so, what I want to see is these cell products are actually improving or staying high quality through the entire process, and so that will be a green process line across the entire development. And what I don't want to see is something that maybe starts out good and drops off, or something that just consistently is bad across the entire process.

[04:18] If I want to look at more in-depth data, I can take a look at the the samples themselves. You can see here CART-A has a better profile than CART-B. There's an AI analyst that tells you which products, which manufacturing workflows are better, and you can have that assist you to develop reports, as well.

[04:38] So, let's go back to the slides.

[04:43] So, the biggest takeaway that we had in the last 8 weeks is that Foundry fundamentally changed what we thought we were building. We started with an analysis workflow, and we ended with the foundations of a SaaS platform. So, the next step is to grow this with our customers to move from internal workflows to a standard for cell therapy and immunotherapy development.

[05:03] And recently, our data was accepted into a high-impact publication, and we've been shortlisted for a industry award, and we're really excited to be able to announce that in the coming months, so please stay tuned.

[05:18] Here's our team. Susan Thomas is our scientific co-founder. She's a Woodruff Professor at Georgia Tech, a leader in immune cell trafficking and engineered microphysiological systems. And previously, I was the technology co-founder of IsoPlexis, a single-cell proteomics company that we took from research bench to early platform scaling to IPO and eventual acquisition.

[05:43] And together with Foundry, we're taking on some of the world's most challenging diseases. Thank you.
