---
event: devcon4
index: 5
video_id: Fsv-tyR78bE
title: "Deep Dive: Building Partner Portals to Public Dashboards | DevCon 4"
url: https://www.youtube.com/watch?v=Fsv-tyR78bE
duration: 16:27
session_type: deep-dive
speakers:
  - name: Dylan Cooke
    role: Software Engineer on Palantir Foundry, working on consumer mode
  - name: Alex Beloiu
    role: Software Engineer on the developer suite, working on public applications
  - name: Unknown speaker 1
products: [Foundry, Ontology, Workshop, Automate, AIP, OSDK, Dev Console, Control Panel]
organizations: [Google, Auth0]
summary: Dylan Cooke and Alex Beloiu present consumer mode and public applications in Foundry for building external-facing apps on Foundry's native infrastructure. They contrast the earlier architecture (service token, external server, proxy, identity integration, custom authorization) with the new approach. A demo of a notional insurance site shows an unauthenticated quote request on Ontology objects, sign-up with custom authentication, Dev Console scope and governance for public apps, and Control Panel settings that hide users, groups and applications from consumers. They close by noting public docs and that no own infrastructure, credentials or custom integrations are needed.
keywords: [consumer mode, public applications, partner portal, ontology, osdk, dev console, control panel, authentication, authorization, user discovery, application access, governance, service token, automate]
source: palantir/raw/talks/devcon4/devcon4-05-Fsv-tyR78bE.md
corrections: 16
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Deep Dive: Building Partner Portals to Public Dashboards | DevCon 4

## TL;DR
- Consumer mode and public applications let you build external-facing apps on Foundry without running your own server, token handling, or custom authentication and authorization code.
- Before, a public app on the Ontology needed a service token on an external server, proxied endpoints, and a file server; authenticated apps additionally needed an identity provider integration and custom authorization logic.
- Now you choose which objects and artifacts to expose over the public API, and the app uses Foundry security primitives.
- The demo showed an unauthenticated user submitting a quote request that creates an Ontology object and triggers an Automate with AIP, then signing up with Google and Auth0 sign-in so the quote is tied to the registered email.
- In Dev Console, the scope controls which objects are public; adding objects triggers a governance warning for potentially sensitive data.
- In Control Panel, the organization management extension can turn user and group discovery off, and the application access extension can hide Foundry applications from consumer users.

## Outline
1. [00:03-01:18] Introduction and goals
2. [01:18-03:51] Example application and the previous architecture
   2.1 [01:18-01:57] Notional insurance site: public quote form and authenticated policy sign-up
   2.2 [01:57-02:34] Previous architecture for public applications
   2.3 [02:34-03:51] Previous architecture for authenticated applications
3. [03:51-04:29] Consumer mode brings this into Foundry
4. [04:29-08:58] Demo: from unauthenticated quote request to signup
5. [08:58-11:19] Dev Console and public apps governance
   5.1 [08:58-09:21] Dev Console features
   5.2 [09:21-11:19] Scope and governance for public objects
6. [11:19-15:06] Locking down consumer mode
   6.1 [11:19-12:31] Why consumers must not see the stack
   6.2 [12:31-13:48] Control Panel: user and group discovery
   6.3 [13:48-15:06] Application access and public docs
7. [15:06-16:27] Recap and closing

## Transcript
### [00:03-01:18] Introduction and goals

[00:03] **Unknown speaker 1:** Please welcome from Palantir Dylan Cooke and Alex Beloiu.

[00:03] **Dylan Cooke:** How's it going? I'm Dylan. I'm a software engineer on Palantir Foundry working on consumer mode.

[00:03] **Alex Beloiu:** And I'm Alex. I'm a software engineer on the developer suite and I'm working on public applications.

[00:03] **Dylan Cooke:** So today what we're going to talk to you about is how you can build external-facing or consumer applications using Foundry's native infrastructure. We're going to walk through a couple things, but in particular we want to highlight that we've done a lot of work to make it easier and faster to build those applications on Foundry, as well as make those applications more secure, leveraging native infrastructure in Foundry. Additionally, in this presentation, we're going to walk through an example application that highlights what we mean when we say consumer mode. We're going to talk about how you would previously have had to build these applications, how much easier it is to build now, and talk through the differences in architectures.

### [01:18-03:51] Example application and the previous architecture

[01:18] **Dylan Cooke:** So the example site that we're going to talk through is a notional insurance site that we built. It basically has two core components. One is a public-facing form where you can get quotes for auto insurance. If the user likes the quote, they can sign up and convert that into an actual insurance policy. All of this is possible on Foundry. And so the core things that we want to highlight are the fact that you can now have a public application. You can then authenticate into an authenticated app. Then users can only see the data in each of those scenarios that they should see, as well as no ability to investigate or see any of Foundry as a platform or Foundry as your back end.

[01:57] **Dylan Cooke:** So let's talk about how you would have had to do this before if you wanted to build these applications based on the Ontology. Previously, let's say for this public application, you would have needed first a service token so that that service token could load objects from Foundry, specifically against the Ontology API, so you can load whatever objects or entities it is that you want to load. Then that service token also needs to be in an external server so that users can't access the token, so it's secure. You would then proxy the endpoints that that service token hit through the API, so that the public application can have access to any Ontology entities that you want that app to see. And you would also need a file server to serve any artifacts for that public site.

[02:34] **Dylan Cooke:** And then switching over to the authenticated application side. It's similar, but there's a little bit more that you have to do. If you want to build an authenticated application where all they can see is the app, you would also need to have an authentication integration with any of your identity providers. That's to identify that users are who they say they are. Then you would write logic for authorization against those users so they can only see the objects that they're supposed to see, rather than all of the objects that the service token can have access to. And again, then you would have an artifacts and API layer for your actual site. So that's how it was before. We've done a lot of work to actually make this much easier

### [03:51-04:29] Consumer mode brings this into Foundry

[03:51] **Dylan Cooke:** and we've brought all of that into Foundry. So now you just say what objects you want to expose over your public API and what artifacts you want to expose over your public API, and that can power your public application directly. And the same thing on the authenticated side: we now give you tools to reduce the platform access that people have, so they can actually only access the application rather than Foundry as a platform. And this all leverages Foundry security primitives, so you don't have to write the authorization logic or authentication logic yourself. You get to leverage Foundry's built-in best practices. So why don't we walk through an actual demo, so you guys can see what this would feel like from the user experience side of things.

### [04:29-08:58] Demo: from unauthenticated quote request to signup

[04:29] **Alex Beloiu:** Thanks, Dylan. Let's jump into the demo. So to first reintroduce the use case, let's say we're trustguarded shirts [?] and we provide card shirts [?] and we've built our organization on top. Our goal as Trustguard Assurance is to provide a consumer-facing platform that allows prospective customers to request quotes and, if they're interested, sign up and pursue policies. As Dylan said, in the previous state of the world, you would have to do this outside of Foundry. But now we're excited to announce that we can do this inside Foundry through hosting with public apps in consumer mode.

[05:07] **Alex Beloiu:** So, to navigate to our demo, on the left side we have a consumer website. This is something that you and I would be able to see if we were maybe interested in car insurance. On the right we actually have a Foundry instance with an administrator Workshop. And this Workshop uses an Automate to take incoming quote requests and generate quotes for users. So now let's jump into the demo and navigate back to the left. So let's say I am just a public internet user. I haven't logged in yet and I'm just shopping for car insurance. I stumbled across Trust Insurance and I just want to see if maybe their quote is going to be good enough for me to pursue. So let's here navigate to get your quote. And here, as we can see, we have a few options for vehicles. And I'm going to choose the RAV4 here. In addition, I'm just going to put some of my name information and my email and then phone number, and then I will choose full coverage.

[06:27] **Alex Beloiu:** So before I submit this quote request, something I want to emphasize is that both that vehicle load and then this quote submission were interactions with the Ontology. When I submit this quote request, we're actually going to see in an administrator portal a brand new object being created. And one thing to notice is that through this entire flow, I haven't logged in yet. I haven't signed up for this car insurance. I haven't done anything. This has all been from an unauthenticated context and allows me to interact with the organization without having to commit. So let's submit our quote request. Let's see what's happening. And yeah, so now we receive this quote request here.

[07:06] **Alex Beloiu:** And then now we'll begin an Automate with AIP to generate a quote. And then the main thing to emphasize is that everything we have just shown was entirely built on top of Ontology and is entirely hosted in Foundry as well. So now we'll give it a second for the quote to appear. Yeah, give it one more second, but let's assume that once this quote appears we have received an email. I won't show the email just because it's not important for the demo. And let's say I'm interested in pursuing the Trustguard insurance. So let's now begin the signup flow.

[07:44] **Alex Beloiu:** So here I am just going to be able to sign up with Google, and this highlights that second part of our work. Now with consumer mode, you're able to have custom authentication that allows you, underneath the hood, to still create a Foundry user, but from a consumer's perspective, they're just interacting with your organization. So here, I'm just going to log in real quick and just sign in with Auth0. It looks like the quote took a little longer than expected, but now as you can see here, the quote that we just generated is actually associated with the email I registered. So to emphasize, we were able to go from an unauthenticated context, able to read and write, to then sign up for Foundry on the fly and then begin interacting with the organization. So you might be asking, how is this actually working? Is this better than just deploying through an external service? So let's see how we're actually doing this.

### [08:58-11:19] Dev Console and public apps governance

[08:58] **Alex Beloiu:** So now I've navigated back to the right and we're looking at our Dev Console view. This is where you're able to build your applications and deploy them. And we offer a bunch of different functionality in-house in here that allows you to configure your application with a simple UI. We offer the ability for you to manage your resources on your authentication client. This allows you to make sure that you're only exposing what you want to expose. You could also write your code in platform and use Git to manage it. And then finally, you could deploy your code with this client, all on an example website.

[09:21] **Alex Beloiu:** So now you might be asking, this is a public app, this is unauthenticated. How are we making sure that what we're showing is safe for public internet users to see? So first I'm going to navigate back to our unauthenticated website here. As you notice, I am not logged in, and we're going to go to our vehicle tab. These are object loads, and in navigating back to the right, in our resources we have both the quote requests and the vehicle object. We can manage explicitly what is allowed in the public context through the scope. So if I remove the vehicle from here, we will see that through a refresh on our page we will no longer be able to fetch vehicles. We'll give this one second as we have caching. Perfect. So now I've hidden it from view; no public internet user can see these vehicles.

[10:40] **Alex Beloiu:** Now let's say we want to add this back. When we are adding these different objects, we actually have restrictions on what is allowed to be added, and we make sure we have a governance policy that protects you from adding something that might be sensitive or private to a public context. So here I'm going to review my changes. And as we can see here, it gives us a warning. But since vehicles are safe to put publicly, I'm just going to acknowledge. So we'll just add this back. It will take a second to be added, and then we can probably refresh this, and then boom, our vehicles are back. So the thing here to emphasize is that you can control your data security all in the Dev Console through our public apps governance system, and you can deploy these public apps through Dev Console as well. Now I'm going to hand it back off to Dylan to talk more about how we can protect the consumer mode use case.

### [11:19-15:06] Locking down consumer mode

[11:19] **Dylan Cooke:** Thanks, Alex. So what we're going to walk through now is, you have this authenticated application. The user can see what they need to see in the public and the authenticated situations. However, let's say this user gets a little ambitious and says, I want to see how this thing was built. And so they decide that they want to navigate directly to the stack. So right now, without the controls that we were talking about that we added, the user would be able to see the stack. They would be able to see applications. They're basically looking at Foundry as your back end, which is not something that you want. So instead, what we can do is we actually have the ability to restrict what applications users have access to. Additionally, when a user navigates, they can also see potentially other users on the platform unless you lock it down. Again, for a consumer-facing application, this is bad. You don't want users to see other users on the stack. And so we give you tools to lock down applications, users, groups, as well as the APIs themselves.

[12:31] **Dylan Cooke:** So we're going to walk through how you would actually do this. This is Control Panel. It's essentially the administrator's toolbox for Foundry. And the organization management extension has an option called member managed or manage member discovery. It gives you the ability to turn user discovery and group discovery off. So when we enable this, this essentially takes all users that are within this organization and means that no users within that organization can find each other. The nice thing is this actually gives you pretty granular collaboration control. So you can turn off discovery within an organization while still allowing users to discover organizations, let's say, of another business if you want that, or no one else. That granular control gives you much more flexibility for the types of applications and collaboration that you can get out of the box.

[13:48] **Dylan Cooke:** So really quick, let's refresh. Okay, so previously you could see other users. Now you can only see yourself, the customer that Alex had created when he initially signed up for the application. So additionally, let's also go back and we can show how you can disable application access more broadly. There's another Control Panel extension called application access that lets you disable discovery of all applications. And so we can lock this down so only insurance app admins can actually see Foundry as a platform. So your consumer app users will only be able to access their application and won't be able to see Foundry more broadly. So now that this is applied, we should be able to just see, great, now I don't have access to Foundry, which is exactly what you want. This is how you disable AP [?] or application access.

[14:28] **Dylan Cooke:** And now we also have public docs that walk through exactly how to enable consumer mode. So whether it's application access that you want to disable, whether it's certain collaboration setups that you want, or whether it's API access restrictions, all of that's possible with consumer mode. The docs are public, always happy to chat over any of this stuff.

### [15:06-16:27] Recap and closing

[15:06] **Dylan Cooke:** Sweet. So I think that's it for the demo, and I think we're going to hop back to slides. All right. So just a quick recap of what we walked through. We had talked through before how you would have built a public application backed by OSDK apps. Now you can build authenticated and public applications all on Foundry, leveraging those security primitives, and the new public infrastructure for hosting your APIs and artifacts. We've made it a lot easier to now do this in Foundry without needing to manage your own infrastructure, without needing to manage credentials, without needing to write custom integrations either for authorization or authentication. All of this should make it much easier to build these applications, and faster as well, as keeping them secure for your customers. So yeah, that's really what we wanted to share. And yeah, we're excited to see what you build. Thank you guys. Yeah, that's it.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Example application | Notional insurance site with a public auto insurance quote form and an authenticated policy sign-up | 01:18 |
| Previous public app requirements | Service token, external server, proxied endpoints, file server for artifacts | 01:57 |
| Previous authenticated app requirements | Identity provider integration, custom authorization logic, artifacts and API layer | 02:34 |
| Quote generation | Automate with AIP generates a quote from a quote request | 07:06 |
| Sign-up methods shown | Google sign-up and Auth0 sign-in | 07:44 |
| Public scope control | Removing the vehicle object from scope hides vehicles after refresh (caching delay of about a second) | 10:00 |
| Governance on adding objects | Warning shown when adding objects to the public context; user acknowledges | 10:40 |
| User and group discovery | Turned off via organization management extension in Control Panel | 13:10 |
| Application access | Control Panel extension that disables discovery of all applications; only insurance app admins see Foundry | 14:28 |
| Documentation | Public docs describe how to enable consumer mode | 14:28 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:03 | Palunteer | Palantir | high | Company name misrecognized |
| 00:03 | Dylan Cook | Dylan Cooke | high | Spelling per video description |
| 00:03 | Alexandrew Below | Alex Beloiu | high | Name per video description; speaker says "I'm Alex" |
| 00:03 | Palunteer Foundry | Palantir Foundry | high | Company name misrecognized |
| 00:03 | Foundar's | Foundry's | high | Product name misrecognized |
| 03:51 | Foundar's | Foundry's | high | Product name misrecognized |
| 04:29 | trustguarded shirts | trustguarded shirts [?] | low | Fictional company name unclear; raw kept |
| 04:29 | card shirts | card shirts [?] | low | Likely car insurance but not certain; raw kept |
| 02:34 | APA layer | API layer | medium | Matches "API" used in the same passage |
| 06:27 | call request | quote request | medium | Speaker refers to a quote request in the same sentences |
| 07:06 | call request | quote request | medium | Same flow; the quote request creates the Automate run |
| 07:06 | oflogy | of Ontology | medium | Context: everything built on top of the Ontology |
| 07:44 | O0 | Auth0 | medium | Identity provider used for sign-in |
| 08:58 | developer console | Dev Console | high | Canonical product name |
| 10:40 | developer console | Dev Console | high | Canonical product name |
| 13:48 | AP | AP [?] | low | Probably API, not certain; raw kept |
