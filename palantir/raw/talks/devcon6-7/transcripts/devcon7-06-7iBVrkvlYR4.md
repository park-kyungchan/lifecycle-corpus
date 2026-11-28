# Embedding LLMs at the Edge x HD Hyundai for Sea Trials | DevCon 7

- **Event**: `devcon7` (#6)
- **URL**: https://www.youtube.com/watch?v=7iBVrkvlYR4
- **Duration**: `10:25` (`625`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=3`, `input_tokens=58933`, `output_tokens=2525`)

---

Below is the full, verbatim transcript for the video segment:

[00:00] **Junsu:** Hi everyone. I'm Junsu from HD Hyundai.

[00:04] **Greg:** And I'm Greg. I'm currently a forward deployed engineer at Palantir.

[00:08] **Junsu:** And today we are going to talk about new capabilities we've been developing at HD Hyundai that allow us to run AI models on your device in edge environment with Foundry.

[00:23] HD Hyundai is the largest shipbuilder in Korea and in the world. Across our shipyard, we built more than 100 ships every year for both commercial and military customers.

[00:36] Before a customer can take delivery of ship, it must go through sea trials.

[00:41] This is where we perform final quality checks and make sure the vessel is ready for the ocean and delivery to the customer.

[00:50] These trials are complex. Issues emerge on board often while the vessel is offshore and disconnected.

[00:58] Today, the shipyard may not see those issues until the vessel returns.

[01:04] And every hour matters.

[01:06] The deliv- uh delivery milestone doesn't move, so lost time must be recovered through the compressed schedules, rework, and additional resources.

[01:18] Like we do across our other operations, we want to use Foundry to connect our work to the ontology.

[01:26] That will help us capture test results more reliably and make the information easier to use.

[01:33] Through the ontology, keeping track of sea trial is a valuable part of how we understand our business and operations as we interact with our customers.

[01:47] But sea trials happen offshore. Internet connectivity can be unreliable or unavailable for days at a time.

[01:57] We can't build a workflow that depends on always being online.

[02:05] And we also want to bring AI to the ontology, helping people translate and summarize information and complete reports in a clear, consistent way.

[02:16] So, how do we bring the ontology and useful AI with us, even when we are disconnected?

[02:28] This is now possible with Palantir's investment in embedded ontology infrastructure.

[02:34] The idea is simple: we can build a progressive web app that runs in a browser, works offline, and uses the device that workers already have.

[02:44] The OSDK let us build disconnected workflows on top of the Foundry ontology, bringing that business context into the physical world.

[02:55] While the device is online, it can download the relevant ontology data.

[02:59] When it's offline, users can still read that data and make changes.

[03:04] When the device reconnects, those changes can sync back to Foundry along with updates that happened while the device was offline.

[03:16] In Ontology Manager, we enable peering for the object types we need.

[03:22] This lets the device sync only the relevant changes between the local ontology and Foundry.

[03:29] It's efficient, and we can configure it for the object types our workflow needs.

[03:38] Now we're in the app. We've already selected a ship, and even though this device is offline, we can see relevant information, including past comments.

[03:48] So, we can read ontology data offline.

[03:52] Now, let's create something.

[03:57] Let's say we found damage on a critical part of
[04:30] **Jinsoo:** I'll save this on the device. The update is recorded in embedded Ontology even though we don't have a connection right now. Now let's say we are back somewhere with internet access.

[04:46] **Jinsoo:** I will reconnect and sync. The changes we made offline are sent back to Foundry, and we also download any relevant Ontology updates that happened while we were disconnected. The app itself is installed directly on the device as a Progressive Web App, so users can open it like any other app and use both app and its local Ontology data offline.

[05:14] **Jinsoo:** That gave us an offline capable workflows, but it still requires a lot of manual input. Finding the right values from the long list can be tedious, especially on mobile device. On top of that, sea trials are demanding. Comments are often brief and lack context. Translating, summarizing, and turning them into useful data takes extra work. And because we are in an offline environment, we are still missing one important part of the Foundry, AIP. That's where edge AI comes in. I will hand it over to Greg.

[05:55] **Greg:** Great. Thanks Jinsoo. So, we've seen how the app can read and update the Ontology without an internet connection. Now, let's try to add intelligence to the same workflow. What we've done is we've downloaded an open model from Foundry directly onto the device. In this case, we're using Gemma, which is an open model created by Google and hosted by Foundry. I'm going to go ahead, load it into the app, and use it to help us create a report.

[06:23] **Greg:** So, let's say I want to create a new report on the same issue that I found using these on-device AI features. I also want to use the model that we've loaded on the device to translate and summarize the issue, and I also want it to help me assign the issue to the right ship part and responsible party. So, first I'm going to make sure that the device has the model loaded. What we've already downloaded is the on-device model from Foundry, so all I need to do is load it in the app. Because the app works offline, uh our OSDK app is built to store the model weights directly on the device. So what we're doing is we're loading the already downloaded model into the device, and we see that WebGPU is available on our device, uh which is our common substrate for running these uh models.

[07:07] **Greg:** So now, I'm going to um go ahead and create the same report that we did earlier, but with the assistance of voice transcription. So, I'm going to say a report that uh com- may commonly happen uh on the ship during a sea trial.

[07:23] **Greg:** "The flame sensor tripped unexpectedly in the engine room when switching auxiliary boiler to heavy fuel oil. This is an installation error that can be resolved by replacing the module."

[07:34] **Greg:** So, this is actually sending the audio that we just took to the model, and it's going to give me two things. The first thing is is it's going to give me a transcription of what I've said, which looks pretty accurate. But more importantly, it's going to give me a selection of the form that Jinsoo filled out
[07:40] **Speaker 1:** is it's it's going to give me a transcription of what I've said, which looks pretty accurate. But more importantly, it's going to give me a selection of the form that Jinsoo filled out based off of its inference of the available static and ontology-based selections available to it.  
[07:57] So this looks good to me. I'm going to go ahead and hit apply.  
[08:02] Now I didn't give the form all the information that it needed, so I'm going to go ahead and fill out the rest of this form.  
[08:11] Great.  
[08:14] Now, as I approach the end of the form,  
[08:17] um  
[08:19] I'm met with one interesting piece where we need the the on-device AI model to give us a a descriptive title and additional comment of the the the issue that we've described. So I'm going to go ahead and generate that as well. And this is useful because in many cases, we need a common description of what happened.  
[08:39] Great. So this looks good is as well. I'm going to go ahead and apply that.  
[08:44] And this looks like it's all done. So I'm going to go and issue that comment in the same way that Jinsoo has earlier.  
[08:52] Great.  
[08:54] So  
[08:55] I think we can switch back to the slides.  
[08:58] Our device runs an open weight Gemma model directly in the browser and our device downloads the model weights directly from Foundry, saves it to the device itself, and loads the model into the browser memory when needed.  
[09:10] We've packaged this behavior into a Foundry artifact, we call it Mimesis, which allows any Foundry OSDK app to do the same, and we're making Mimesis available to all attendees at DevCon today. If you're interested in using it, feel free to find Jinsoo or myself after the session.  
[09:28] So, with Mimesis, we're able to extend the embedded ontology even further with edge intelligence. You don't just have to run an LLM, either. Mimesis supports all open transformer-based models small enough to run on your device. So you can run anything from classifiers to document extraction directly on your device, as well.  
[09:49] So you may notice that a couple of DevCons ago we were demonstrating the early versions of embedded ontology, but now we can put these workflows into the field seamlessly with the new infrastructure that we at Palantir have built.  
[10:02] **Speaker 2:** And with this application, we brought two different pieces together. Our device's intelligence can work directly with the ontology, even when it's offline. That brings the semantic understanding of our business right to the edge, in the hands of each factory  
[10:19] or workers at HD Hyundai.  
[10:22] Thank you.  
[10:23] **Speaker 1:** Yeah, thank you.
