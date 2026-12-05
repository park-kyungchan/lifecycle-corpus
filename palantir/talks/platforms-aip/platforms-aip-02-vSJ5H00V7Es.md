---
event: platforms-aip
index: 2
video_id: vSJ5H00V7Es
title: "Building with Palantir AIP: the Ontology Software Development Kit"
url: https://www.youtube.com/watch?v=vSJ5H00V7Es
duration: 16:02
session_type: demo
speakers:
  - name: Chad Wahlquist
    role: Forward Deployed Architect
products: [Ontology, OSDK, Dev Console, AIP Logic, Workshop]
organizations: []
summary: "Forward Deployed Architect Chad Wahlquist shows how to create a custom SDK from the Ontology with the Ontology Software Development Kit (OSDK) in the Dev Console. He selects objects, actions and functions under least-privilege permissions and generates npm, pip and curl packages. He shows managed web hosting and living documentation. He then calls an AIP Logic function from a React app in VS Code to create a satellite sensor task for the Titan scenario and writes it back to the Ontology."
keywords: [osdk, ontology, sdk, dev console, aip logic, react, typescript, least privilege, web hosting, documentation, satellite tasking, titan]
source: palantir/raw/talks/platforms-aip/platforms-aip-02-vSJ5H00V7Es.md
corrections: 8
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Building with Palantir AIP: the Ontology Software Development Kit

## TL;DR
- Chad Wahlquist, an architect at Palantir, shows how the OSDK generates a custom SDK for a business from its Ontology, covering data, action logic and LLM-based functions.
- SDKs are created in the Dev Console. Applications are either client applications (no credentials) or server services, and users' existing Ontology permissions are respected through the OSDK.
- Access follows the principle of least privilege: objects, links, actions and functions are added to the SDK only as needed, and can be extended later.
- Clicking "generate" creates packages such as an npm package for TypeScript or React, a pip package for Python, and curl requests, with versioning and fully managed web hosting.
- Documentation is generated from the Ontology and updates as it changes, with examples in Python, curl or TypeScript.
- In the demo, a React app in VS Code lists distribution centers and calls an AIP Logic function to find a satellite with the right sensors, then writes a sensor task back to the Ontology.

## Outline
1. [00:10-01:10] Intro: OSDK and the agenda
2. [01:10-01:48] The use case: Titan satellite tasking
3. [01:48-07:03] What is the OSDK?
   3.1 [01:48-02:41] The Ontology as your business SDK
   3.2 [02:41-04:15] Creating an SDK: client applications, server services and permissions
   3.3 [04:15-07:03] Selecting objects, actions and functions
4. [07:03-11:37] Titan Satellite Tasking OSDK
   4.1 [07:03-08:47] Extending the Titan Ontology and the AIP Logic satellite function
   4.2 [08:47-10:01] Generating packages and web hosting
   4.3 [10:01-11:37] Living documentation
5. [11:37-16:02] Building a React app with the OSDK
   5.1 [11:37-12:49] The generated SDK in VS Code
   5.2 [12:49-13:44] Querying distribution centers in the React app
   5.3 [13:44-15:25] Creating a sensor task for a satellite
   5.4 [15:25-16:02] Closing

## Transcript

### [00:10-01:10] Intro: OSDK and the agenda

[00:10] **Chad Wahlquist:** Hi, I'm Chad. I'm an architect at Palantir. I recently posted a blog about the Ontology Software Development Kit, or OSDK for short. Today we will look at how you can use OSDK to create your own SDK for your business. This will allow you to seamlessly integrate data and action logic, as well as LLMs, into your existing applications, create new ones, including mobile ones, or integrate back-office systems. So, let's start development with OSDK. Topics of our video today: what is OSDK? We will define it and look at how it fits into the broader ecosystem. We will create our own SDK based on our Titan Ontology in our demo environment. Then we will configure security. Web hosting. We have fully managed web hosting for your application within the platform, or you can own. We will discuss these points in detail. Next is documentation generation. This is probably one of my favorite features—the "living" documentation. When your Ontology or business changes, automatically. Then we integrate this into a React application. Let's check its operation on the iPad.

### [01:10-01:48] The use case: Titan satellite tasking

[01:10] **Chad Wahlquist:** Many interesting things await us. OK. I know there's a lot going on here. The app on the right, the Titan control center, we created in our last video when there was a fire at center. We created a using the LLMs to help me handle a supply chain emergency. This is great. I didn't let my customers down, but now I need to assess the damage at Hannes' facility. Therefore, I will extend the already Titan Ontology to add tasks for different satellites. We will use LLMs to find the right satellite with the images I need. As you can see, in the React iPad app above, we used OSDK, relying on the same Ontology as for the

### [01:48-02:41] The Ontology as your business SDK

[01:48] **Chad Wahlquist:** Titan control center. I am delighted with this case. Let's start building. Here's a quick diagram from my blog. We will add a link to the blog in the video notes. The Ontology at the center unifies data, logic, and actions into a model of your enterprise. This can be thought of as a digital twin—not just of data, but also of processes, possible actions, and simulations. This means that your Ontology SDK is your business SDK, using its own language. Very cool concept. Let's see what this means in practice. If we go to our Dev Console, this is where we create and manage the SDK. But you see I have several SDKs. This is because I can have one Ontology. It is a digital twin of the single source of truth about how my business works. Build multiple SDKs based on this, whether for integration, a custom or mobile app. They can all be based on this single version of the truth.

### [02:41-04:15] Creating an SDK: client applications, server services and permissions

[02:41] **Chad Wahlquist:** Security and permissions are fully taken into account through the Ontology. Okay, we'll do this to show you the concept. We're going to create one here now, let me grab my icon. So, let's call this a demo app. Let's add a nice little icon there. And click "continue". So, client applications. There are two different types of applications. Client application. Think of it as a user interface. Wherever people interact with it, whether it's through the web, desktop, or mobile device. The key point here is that these apps are designed without credentials for security reasons. Next we have server services. Think about application servers, background processes, integrations, where I might need a account to work on behalf of someone, transfer data, or do something for me. So I can choose one or both options, depending on how I'm trying the architecture of my application. The idea is that when you choose these options, we try to visually show how it affects the overall security posture. So, when choosing them, we give examples from real life. Similarly here, when we move to user and application permissions, it brings us back to data. So if I am a user logging into your custom application and accessing the Ontology, it will pass my based on your Active Directory or authentication system via OSDK. So anything you have already configured in OSDK regarding security and permissions will be respected. If I only have access to the finance department, then when accessing this application, whether within the platform in the Workshop application or through OSDK, these permissions will be taken into account. So I don't need to rework the permission schemes when I create my own

### [04:15-07:03] Selecting objects, actions and functions

[04:15] **Chad Wahlquist:** applications. This is already built into the Ontology. That's pretty cool. Next you have permissions for apps. Again, if I need a account or something like that on the backend. The idea here is that when I choose these parameters, it will show us with a real-world example what it does. And so I know exactly what I'm discovering through this OSDK. OK. If we click "continue", we will select our Ontology. We choose an organization. You see that I have objects, actions, and functions. So, let's add a few objects first, a satellite. I have tasks, finished products. Let's see, a manufacturing plant. Let's add a few things there. Again, we return to security, the principle of least privilege. I only grant access to what I need. Even these are just the data objects behind the Ontology. So, this is a data component. I haven't discovered the connections between them, the actions you take, or the functions. I can choose them later, we'll get to that in a minute. I can also add different types of actions. So if we click on this, for example, we will create a factory event. This can write the data back to SAP. This can write data back to the original system. Perform actions for me. Think about it. I don't have an SDK, but when I create these actions, describing the business's work, that action is in the language of my business. Maybe it will call an SAP BAPI or some technical system, but now I am programming in the language of my business through these actions. Same with functions. If you look here, I have this one. This is actually a function of AIP Logic. That is, an LLM-based function that will help me later find the right satellite from which we want to get an image. It's cool that now I can open functions here, LLM-based functions, through OSDK. So if I want to integrate AI functions, data logging—all of that into my existing applications. It doesn't necessarily have to be something radically new. I can integrate this into what I already have. This brings the power of LLM and AI into your existing ecosystem. Very cool. Okay, can just watch the last part. It helps you understand what can be changed later. What decisions are irreversible? What decisions can be changed? Okay, I can add more objects later. I can add links. We'll do that in a minute. So I can click "create app." She will create it for me. I hope this gave you a general idea of what OSDK is. Let's quickly jump in here and cross this off the list. So, we are going to create our own SDK and look at it in detail for a use case. OK. So, before we start building the SDK, here is the Ontology we will build it on.

### [07:03-08:47] Extending the Titan Ontology and the AIP Logic satellite function

[07:03] **Chad Wahlquist:** The part of the Titan Ontology that we used for the Titan control center, on the basis of which we created the co-pilot last time, is highlighted in blue. The green objects are what I added. These are events at the factory when a fire occurred, tasks for sensors that tell me I need certain images at this location, and also the satellites that can get them. So I added these objects and action types to the Titan Ontology. It's pretty cool that I can now run this mechanism. I can move faster because by expanding the Ontology and truly building a digital twin of my business, I can now add new elements and use them across my entire company. Very, very cool. So, if we put all of this together, what we're going to build is: we'll have a React application that will access the Ontology SDK, which has access to the data, as we've shown. We will also have an AIP Logic function that will help me find the right satellite. Let's take a quick look at this. I won't waste much time, but it will help me when I have a location. This will help me find a solution based on what I'm looking for. That is, the system will understand: oh, an event occurred at the factory. There was a fire there. How should I the situation? I need RGB, infrared, and thermal images. The system will help me find a suitable satellite that meets these requirements and will be in orbit in the near future. It will analyze all possible options, taking into account the various public satellites we have access to, and help us find and create tasks for them. Pretty great. With all of this put together, we need to create an SDK. So, we have this SDK. I have been through a lot and shown you something. But the idea is that the app SDK that we added during creation provides access to these different objects. Now we have provided access to different relationships: the satellite is related to the sensor task, and the sensor task is related to the distribution center in this example,

### [08:47-10:01] Generating packages and web hosting

[08:47] **Chad Wahlquist:** right? Quite convenient and simple. You see, I can add more capabilities, so these SDKs are not static; they evolve with your tasks. Again, the principle of least privilege: I grant access only to what is necessary—data, connections, functions, or actions. It's all here. So if we click here, you'll see that I'm providing access to the distribution and production plan links. I want to provide the ability to create this, so this is a function that does a callback. This function, calls SAP or writes the data back to the source system and we access it. This is the same LLM-based function that we just looked at. So, it's all here. Then, if I want to generate a package, I just click "generate". This will create the required package. For example, npm package for creating a React application in TypeScript or pip for Python. I even have curl requests. There are many different things you can do here. But it's as simple as clicking "generate". You can also create versions of these packages. Very, very convenient. If we quickly come back here, here's website hosting. This is fully managed hosting for these web applications within the platform. So, if you have the skills to build your own application, but Ontology, the security, and

### [10:01-11:37] Living documentation

[10:01] **Chad Wahlquist:** strong typing it provides—that's great. You can create an application, host it here, and provide access to users via mobile devices, an internal network, or the Internet. You have all these different options. Very, very cool. And the most favorite thing is documentation. You can see that this is based on object types, and actions, and allows you to choose a programming language: Python, curl, or TypeScript. It provides examples of exactly how to download a specific object. So if I click on "satellite" and I want to get the satellites page, here's the code to do that. Oh wait, I need this in Python. Perfectly. As I change my Ontology, the objects and everything else evolve with the business. This documentation works in real time based on these objects. So, I have an SDK again that documents my Ontology. It documents my business, and how we interact. And similarly I can have different types of actions, how I call them or even language models. This is very, very cool. Now I can call the language model function directly from the Ontology SDK and TypeScript. This is quite convenient. OK. So, we walked through what it looks like and how we interact. Let's come back here, mark it on our list. Now we need to create the application itself and integrate it. OK. So let's create this in an application. You see, we have VS Code open here. We have the SDK that we installed.

### [11:37-12:49] The generated SDK in VS Code

[11:37] **Chad Wahlquist:** Quite simple. We get a README file with steps to follow to run and install. Very, very simple. Let's roll this up and see what it might look like. If you want an example, let's just make an Ontology client. You see, I have a few different options here. So, I have actions. So let's take a look. I can create a task for a sensor, for example, or a new action. Everything I expose through the SDK, I can now right here, even with autocomplete. And you see documentation on how to make this call. It's very, very cool that all of this is being passed on. Likewise, if I go to objects, I can see different types of objects. So, sensor tasks, distribution centers, all these objects that I'm putting out there, along with documentation on how to use them, are here. Last but not least, we can execute queries. And this is actually how we for example, the language model function. Quite simple. If we take a quick look at the documentation here, I can just copy and paste this code about loading one distribution center or their page right into my VS Code and start using them or calling this model function for the satellite.

### [12:49-13:44] Querying distribution centers in the React app

[12:49] **Chad Wahlquist:** Very, very convenient. Let's go back to the code here. So, we'll just reverse that and do ontology.objects. We're using the distribution center.page page and we're going to get the first 100 objects. That's all. We won't be doing any sorting or anything complicated right now. So let's click save. And if we click on our application, you'll localhost, it's empty here. So if I go here to my terminal and run this, you'll see that we get our web app on our iPad simulator. Quite clever. OK. So, everything works. Let's see. Well, that's all. Now the query I just entered gives me a list of distribution centers to display.

### [13:44-15:25] Creating a sensor task for a satellite

[13:44] **Chad Wahlquist:** Now I have satellites moving, and I want to zoom in and look here. So, my object is Hannes. I'll get on a plane later and go see Hannes, but I want to get satellite images to see what's going on there. So, here are my Hannes medical supplies. I want to create a task for this. And I use this, and it will actually call the LLM function. So now the system navigates the Ontology on my behalf, looking at the scheduled events, what's happening. So she knows there's a fire there. Okay, I need to find a satellite that will fly over this road in Mountain View and has the sensors I need to assess the fire damage. Very cool. Okay, great. Found a satellite, satellite 52174. And I can click save here. So when I do that, it actually writes the data back into the Ontology, creating this task object for the sensor. Now this can have a webhook to the satellite service provider API. This could go back to SAP, anywhere. So, I created this, and again, it was written to the Ontology and immediately reflected in the app, as the task is part of OSDK. So if we go back and look, here we are actually looking at this object. There was nothing here before. If I click refresh, you'll see here that task object that we just created through the app. Okay, that's it. So if we click on this one, this is the task object that we just created. Here is the satellite, all links are Ontology rich. The right permissions, very, very cool stuff. So you see how I can integrate this into an existing application. I will create these new ones.

### [15:25-16:02] Closing

[15:25] **Chad Wahlquist:** The possibilities are truly endless. Okay, that checks everything off the list. Okay, that's the content for today. I hope you with OSDK. driven software development with OSDK is a completely new paradigm that allows you to work faster and more safely, as engineers and business users focus on the business model, rather than the structure of individual systems, components, and their interactions. Okay, see you next time.

## Key facts

| Fact | Value | Time |
|---|---|---|
| Application types when creating an SDK | Client applications (no credentials) and server services | 02:41 |
| Objects added in the demo SDK | Satellite, tasks, finished products, manufacturing plant | 04:15 |
| Images needed to assess the fire damage | RGB, infrared and thermal | 07:37 |
| Package types generated | npm (React, TypeScript), pip (Python), curl requests | 09:24 |
| Documentation languages | Python, curl, TypeScript | 10:01 |
| Query in the demo app | First 100 distribution center objects | 12:49 |
| Satellite found for the sensor task | Satellite 52174 | 14:21 |
| Write-back | Saved task object is written to the Ontology and shown in the app | 14:21 |

## Corrections log

| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:10 | LMS | LLMs | high | Acronym misrecognized; context is language models in applications |
| 00:10 | what is SDK? | what is OSDK? | medium | Chapter title is "What is the OSDK?" |
| 01:10 | the LMS | the LLMs | high | Acronym misrecognized |
| 01:10 | use LMS | use LLMs | high | Acronym misrecognized |
| 02:19 | developer console | Dev Console | high | Canonical product name |
| 05:29 | AIP logic | AIP Logic | high | Canonical product name |
| 07:37 | AIP logic | AIP Logic | high | Canonical product name |
| 13:44 | LM function | LLM function | high | Acronym misrecognized |
