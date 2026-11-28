# Product Launch: Developer Experience | DevCon 5

- **Event**: `devcon5` (#6)
- **URL**: https://www.youtube.com/watch?v=vckWTAbGly4
- **Duration**: `8:18` (`498`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=3`, `input_tokens=47376`, `output_tokens=3261`)

---

Here is the accurate transcription of the speech from the provided video segment:

[00:00] All right. Hello. My name is John.
[00:03] Uh I'm going to keep this light.
[00:06] Uh today, I'm going to talk to you about the future of developer experience in Foundry.
[00:11] Going to give you a sneak peek of what's to come in the coming months.
[00:14] Um, but first, let's ground it in what we can do today.
[00:18] We're going to go through what it would look like to build one of those amazing full-stack apps that we just saw in the many demos before me.
[00:24] So, let's go through that, right?
[00:26] The first step is you probably want to start with creating your ontology.
[00:29] To do so, we're probably going to want to go into Ontology Manager.
[00:33] Click the new ob- new object type button. From there, start to give it a name, choose where you're going to save it, give it a n- add some extra metadata, start to define your properties one by one. Once you've done all of that, you click the create button.
[00:44] Once you go through that, you finally have something in the ontology, and you iterate on all your different object types and links so that you can s- click the save button in your ontology. Once you've kind of gone through that, you probably want to define your back end.
[00:58] To define your back end in Foundry, that means you need to go create a function.
[01:02] So, that means you probably want to spin up a new code repo. So, you click that button. From there, you pick what language you want to choose, give it a name, choose where you're going to save it,
[01:09] iterate on your actual logic in VS Code.
[01:12] Once you've done that, you just kind of go through the process of tagging a release.
[01:15] Once you give it a version, you click the right button, all right? The tag and release one. And when you do so, checks start to run.
[01:21] And once that's through, you finally have a version of your back end that you want to use.
[01:26] That means we now get to go create our front end. To do that, we need to go spin up a new Dev Console application.
[01:32] So, we click that button. Make- Choose a new name, choose where to store it, what type of application it's going to be,
[01:38] start to generate a new Ontology SDK.
[01:42] So, that means we need to add all the object types that we created earlier on, and once we go through that, we click the save changes button. And once we do that, we get to generate a new version. That means we need to choose what language we want to generate the SDK in
[01:54] so that we can finally
[01:56] go and spin up,
[01:58] once the generated SDK, of course, is published,
[02:01] we get to create another repo so that we can define the full-stack app that we set out to build at the very beginning.
[02:07] Now,
[02:09] that was a lot of clicking, um, but it's there for a reason.
[02:12] Every single one of those apps, it has a lot of depth and like flexibility and customization built and baked into it.
[02:18] That is not something that we take lightly.
[02:20] It's there and it enables users across the technical spectrum in all of your organizations to be impactful and able to operate independently, and that's something that's not going away anytime soon.
[02:32] But for developers,
[02:34] is there something else that we could do?
[02:36] And that's kind of what we're going to flip to and go through the demo.
[02:40] Um, I'm just going to show you like the new, uh, CLI that we've been building and how it all fits in together. So,
[02:46] I'm in my devcon folder. Uh, I'm just going to run the Foundry CLI
[02:50] to create a new repo, um, code named internally as the super repo.
[02:54] Uh, I'm going to call my project, uh, devcon-demo.
[02:58] And voilà, in 8 seconds, we finally have the same set of steps that I just described.
[03:07] So, you can see, I already have in code, in that same repo,
[03:12] ontology definitions, functions, built in both in Python and TypeScript,
[03:16] and a full app in React and Vite.
[03:19] I'm going to use whatever tool I'm used to. In this case, I like using Bun. I found it to be very fast. I'm going to set up my environment.
[03:26] Um, and as it like it spins up some stuff, I'm just going to walk you through the structure a little bit more.
[03:31] Just to remind remind you again, we have an ontology, functions, an app.
[03:34] We can look at the ontology definitions. Again, it's all defined in code. You can see we have an object, uh, with some action defined.
[03:40] If we go into the functions folder,
[03:43] uh, you can see we have Python and TypeScript functions.
[03:46] And, again, the
[03:49] application is a pretty standard React Vite app.
[03:54] And we go back here, uh, in this particular setup, we've set it up to use NX. NX is just a simple project
[04:07] to anything in particular. You get to choose whatever build tooling you prefer. You get to even create your own templates if you have uh something that makes more sense for your organizations.  
[04:15] Um,  
[04:16] we can kind of like see the different things that are running. We like designed it so that it's like hot-reloadable servers, so as you make changes in whatever components of your project, you get to see the outcomes immediately. Like those feedback loops have never been tighter.  
[04:29] Um and in this case we have like the web app that we've created, and voila! You can clearly tell this was built by a back-end engineer  
[04:36] uh to demonstrate that we have all these features.  
[04:39] Um, so I'm going to create a random product, that means the ontology is already running, and this is all running in localhost:8080.  
[04:46] The embe- using the this new technology that's called the embedded ontology, it's running straight on your laptop.  
[04:52] No need to connect to Foundry to do any of the things that I just described.  
[04:54] Um, we can even run functions, again, right in code. In this case, I'm going to calculate discount in TypeScript and then calculate it again in Python, just to flex that I can do both.  
[05:03] Um, and and I kind of you can already see like this is pretty exciting. You have all these things defined in code.  
[05:09] I'm going to go through like a more complicated app  
[05:11] that I had been like been building for the last few days. It's called TaskFlow, so I'm going to run the same command and spin it up.  
[05:18] Um,  
[05:19] and as that like  
[05:21] um  
[05:22] gets started, I'm going to kind of explain to you what the this project is. It's a simple task um inbox with a few different tasks that I have across my team.  
[05:32] So, in this case, we're going to go through.  
[05:35] Um I can feed in some tasks across my team, every task has a name, uh some comp- like priority,  
[05:40] uh and you can see this number for every single task.  
[05:43] Uh this is what I was experimenting with for the last two days. Uh kind of like we realized that medium, low, high is it's like too simple. We decided to like implement a custom function  
[05:54] that uh calculates priority based on like certain fields in the ontology that matter.  
[05:59] Um, and I'm kind of going to walk you through like the why we think this new way of like writing your applications is very exciting,  
[06:05] by doing two different changes. So, if we go to our code,  
[06:08] uh we have this function that I just described, like that estimates the task complexity and we've gotten some feedback saying that they would rather uh all the  
[06:15] like the estimations  
[06:17] uh from zero to to uh 10.  
[06:19] So, we're just going to go and make a simple change  
[06:21] in code,  
[06:22] and immediately as I do so,  
[06:24] the servers are already picking it up. Everything is recompiling.  
[06:27] Um, and once that's through,  
[06:29] the SDK gets generated, the app picks it up, uh and that means if I go back to Foundry, look to my app and refresh,  
[06:36] voila!  
[06:37] All the complexities are now calculated from zero to 10, which is exactly the goal that I wanted to do.  
[06:43] Um, the second version of this that is very exciting is what happens when you make changes to your ontology.  
[06:48] Um, and how this propagates across the different components of your app.  
[06:52] So, in this case, again, we have the ontology, we have some task object, an employee object, I want to show you that like, okay,  
[06:57] we've come up with this task complexity metric, which we're very happy about.  
[07:01] So, I'm going to get rid of the priority property, right? We don't need this anymore.  
[07:05] Um, and I saved this.  
[07:07] Again,  
[07:08] to flip back to my terminal, you'll see that things are already picking up automatically, and the SDK is getting generated, which means I get squiggly lines in my actual React app once this is done gone and like generated the SDK.  
[07:21] You'll see that now we'll freak out that the priority on the task doesn't actually exist.  
[07:26] Um,  
[07:27] once this is through.  
[07:30] There we go.  
[07:32] Tells you that the priority property doesn't exist anymore and now I have much more confidence in how I actually roll out changes  
[07:38] to my products  
[07:40] as I continue to like build um  
[07:42] all the workflows that I want  
[07:44] to capture in code.  
[07:46] With that, flip back to slides.  
[07:50] To wrap this up,

<!-- segment 07:40-08:23 (untrimmed overlap) -->
Below is the full, verbatim transcript for the video segment:

[07:40] as I continue to like build, uh, [07:43] all the workflows that I want [07:44] to capture in code. [07:45] With that, flip back the slides. [07:49] To wrap this up, [07:50] uh, we're building this with the developers front and center. [07:53] We're so excited to bring this to you, [07:55] from like the flexibility into hosting the code wherever you want to do so, [07:59] to those tight feedback loops, like [08:02] local first, [08:03] um, [08:04] we're so excited. Uh, I think this [08:06] like the developers and agents deserve [08:08] this first-class experience in Foundry, [08:10] and we're building this with one thing and one thing in mind, [08:12] and that's: developers, developers, developers, developers! [08:16] Thank you.
