---
title: "Maven Smart System: Innovating for the Alliance"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/maven-smart-system-innovating-for-the-alliance-5ebc31709eea"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2026-03-05"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "ccdcc20a19ecd6b00f99e8748bc7508257bc354ec511bb24ffeedc39f9147925"
raw_url: "https://web.archive.org/web/20260806145945id_/https://blog.palantir.com/maven-smart-system-innovating-for-the-alliance-5ebc31709eea"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Maven Smart System: Innovating for the Alliance

Author: Palantir
Published: Mar 5, 2026

![](https://miro.medium.com/v2/resize:fit:1400/1*rDDZDcEQP011rQj5uPCuwA.png)

## Delivering Immediate Capability to the Warfighter

In November 2025, NATO’s Task Force Maven [hosted an Industry Day](https://www.linkedin.com/posts/task-force-maven-shape-aco-nato_warfighting-innovation-week-2025-wrapped-activity-7399470293313851392-8GsC?utm_source=share&utm_medium=member_desktop&rcm=ACoAACe4bEABGLDC58Y_uVZiW_X1SPZQ1Ivo6Uc) as a part of their Warfighting Innovation Week. The goal was to highlight how Maven Smart System’s (MSS) open, extensible architecture enables integration with third-party solutions, thereby powering rapid fielding of new technology combinations and enabling cutting-edge outcomes for the warfighter. NATO first [acquired MSS](https://shape.nato.int/news-releases/nato-acquires-aienabled-warfighting-system-), an AI-powered data integration and decision support system built by Palantir, in 2025.

[A call to industry was released](https://www.linkedin.com/posts/task-force-maven-shape-aco-nato_industry-day-announcement-task-force-activity-7368287361740197888-9Uyv/), and over 80 vendors applied for the Industry Day. Four were selected. Over the course of three weeks, teams from Germany’s [Quantum Systems](https://quantum-systems.com/), France’s [Safran.AI](https://www.safran-group.com/companies/safran-ai), and the UK’s [Hadean](https://hadean.com/) integrated with an unclassified, cloud-based deployment of Palantir’s MSS software, hosted out of Amazon Web Services (AWS)’s Stockholm region.

The results are a testament to the power of the trans-Atlantic Defense Industrial Base and what is possible when members come together to make NATO stronger using the best technology available across the West. In this blog, we’ll explore three of those vendor integrations.

## Exploiting the Power of AI Detections with Safran.AI 🇫🇷

Safran.AI develops AI solutions for aerospace and defense. Their pre-trained AI algorithms perform automatic detection, classification, and identification of objects of military interest, enabling analysts to leverage the large amount of satellite data they receive into accurate insights in a matter of minutes.

NATO intelligence officers are often required to analyze hundreds of satellite images. For NATO’s MSS Industry Day, the teams explored how deploying Safran.AI detectors into MSS can deliver a more efficient, data-driven process. The end result was a suite of tools to empower analysts to extract high-value signal from high volumes of data when monitoring specific sites and performing temporal comparisons of those sites.

To begin, satellite data enriched with Safran.AI detections were ingested into MSS. This data were then transformed into backing datasets that comprised the core Safran.AI Ontology within MSS. The Ontology objects — like a Satellite Image object or Detection object — were the foundation of data-rich applications where analysts could conduct workflows. The Ontology also provided AIP Agents with the semantic, structured information they need to reason and act in the platform. The operational result of this technical integration work was a suite of AI-powered applications for imagery exploration and exploitation.

In one tool, users could view all imagery associated with an Area of Interest, and for each image, conduct comprehensive analysis and activity monitoring. For example, when an analyst clicked into Port of Baltiysk and selected two different Synthetic Aperture Radar (SAR) images captured only a short time apart, they could dynamically apply a layer to highlight the differences between these images, quickly surfacing the movement of assets that may contribute to important indications and warnings. Such insights can allow analysts to respond quickly, such as requesting further satellite data collection. (See the demo in Figure 1.)

![](https://miro.medium.com/v2/resize:fit:1400/1*qpXBn8mRFTgqiPBk6-CO4w.gif)

*Fig. 1 Viewing and comparing Safran.AI detections on an Area of Interest in MSS*

In another application, a user could leverage an AIP Agent to quickly identify detections of interest across all detections on all available satellite imagery. For example, a user could ask a seemingly simple question in natural language, such as *“Show me detections of tum22s,”* a specific type of Russian airframe. The AIP agent would then query an object set of all 12,000 Safran.AI detection objects over all Areas of Interest and search for matches for any level classification that indicated this airframe. Within seconds, the application would automatically surface the detections directly to the analyst — of which there were only two — presenting them directly on the most recent satellite capture available in platform. (See demo in Figure 2.)

![](https://miro.medium.com/v2/resize:fit:1400/1*AZMXpI5ZXjyumwrbKNpqYg.gif)

*Fig. 2 Leveraging an AIP Agent to surface key detections from a pool of thousands across multiple satellite images.*

NATO must leverage the ever-increasing amount of commercial satellite imagery available to power critical military workflows. The Alliance Persistent Surveillance from Space (APSS) program launched in 2023 and has already secured over $1B in commitments from 17 member nations over five years. The program [recently contracted with Planet Labs and ICEYE](https://spacenews.com/planet-signs-deal-with-nato-to-supply-satellite-imagery/) to provide high-resolution optical and radar imagery for tracking military capabilities. But to fully exploit this space-based information — whether in support of monitoring critical infrastructure or filling intelligence gaps — AI tools are required. As Nicolas David, Safran.AI sales lead for NATO and Europe, [remarked](https://www.linkedin.com/posts/palantir-technologies_ai-enabled-istar-activity-7415396716662685696-k47w), “AI is gaining traction in operational Imagery workflows, and our work with Palantir can directly accelerate its adoption and deployment. Together, we are enabling faster accreditation, smoother integration, and the scaled rollout of AI capabilities across NATO MSS.”

## Tasking Drones at the Tactical Edge with Quantum Systems 🇩🇪

[Quantum Systems](https://quantum-systems.com/) is a German aerial data intelligence and drone company that develops and deploys multi-sensor data collection products to government agencies and commercial customers. With their commercial, dual-use approach — serving both commercial and defense customers — Quantum has the unusual advantage of applying commercial development speed to the defense industry. Through their MOSAIC Unmanned Systems (UXS) software, they deliver seamlessly integrated command and control of unmanned systems with AI-powered planning, real-time evaluation, and universal scalability for multi-domain operations.

Modern battlefields require the ability to translate theater-level objectives into immediate drone tasking. This has been starkly demonstrated in Ukraine, where both Palantir and Quantum Systems have deployed their technologies. At NATO’s Industry Day, Quantum’s teams successfully integrated [Quantum’s MOSAIC UXS](https://quantum-systems.com/mosaic-uxs/) with Palantir MSS to connect strategic intent with tactical execution, generating mission plans in MSS, sending those plans to MOSAIC for execution, and then receiving key insights back in MSS.

At the center of the integration was the “maneuver task” created in MSS and then sent to MOSAIC. The “maneuver” was an object in the Quantum Ontology and represented the area of interest for a drone mission, the type of detections that were of interest, and the mission priority. For example, a user monitoring the overall picture of the battlefield in MSS could create a new “maneuver task” and define armored vehicles and personnel as desired detections. By applying an Ontology Action on top of the “maneuver task” object, MSS was then able to execute dedicated logic using the Ontology. In this case, MSS sent out the tasking request to the external system, MOSAIC. (See the demo in Figure 3.)

![](https://miro.medium.com/v2/resize:fit:1400/1*eIp1H7IplglzkIdkaolqjA.gif)

*Fig. 3: Defining and sending the maneuver task request from MSS to MOSAIC.*

Once it received the request, MOSAIC generated a complete mission plan with an optimal flight path based on mission targets, priorities, altitude, and vegetation — including waypoints, sensor angles, and zoom levels. Each drone could then be individually armed and sent on the mission. As the drones began flying, location data and live video was synced in real-time back to MSS. Detections of objects of interest — e.g., personnel or armored vehicles — were generated via optical, acoustic, and radio spectrum sensors and also synced back into MSS. With the Quantum Ontology, each detection was connected with a detection image as well as bounding boxes, which were immediately available for investigation through the common operating picture and AI-enabled tools in MSS. (See the demo in Figure 4.)

![](https://miro.medium.com/v2/resize:fit:1400/1*AdtApJeOTo-ZHLzKpbihyQ.gif)

*Fig 4: MSS and MOSIAC side by side. The Ontology object of a drone in MSS is powered live by stream data, enabling users to watch the mission in sync across systems.*

Once the reconnaissance mission finished and all detections were available in MSS, a user could select a particularly interesting set of detections — like a group of vehicles — and load them into the Quantum AIP Agent to ask for assistance with their analysis. The AIP Agent would leverage the detections as well as specifically provided documents, like Russian Order of Battle protocols, to generate insights and recommendations on what action a user might take next. (See the demo in Figure 5.)

![](https://miro.medium.com/v2/resize:fit:1400/1*8_ZpOE4DdXsjnN2AKkCvqg.gif)

*Fig. 5 MSS processing MOSAIC detections with an AIP Agent.*

For NATO Allied Command Operations (ACO) to coordinate multinational operations effectively in a high-intensity conflict, it must replicate this connectivity architecture, ensuring tactical drone intelligence from dispersed national and multinational units flows rapidly to higher headquarters. Operational directives must also reach frontline drone operators in real time, as Ukraine’s combat experience shows. Through the integration of MSS and MOSAIC, the teams demonstrated this capability can be accomplished — and fielded — today.

## Creating Flexibility through Course of Action Generation with Hadean 🇬🇧

Hadean is a UK-based defense technology company that develops and fields next-generation software solutions. For NATO MSS Industry Day, its team integrated Hadean’s “[dominAI](https://hadean.com/dominai/)” tool with MSS. The result was a comprehensive, data-driven AI and simulation product suite that empowers users to achieve decision superiority in contested environments where adversaries adapt quickly and exploit delays.

DominAI is an AI-powered planning tool that generates, simulates, and validates multiple Courses of Action (COAs) to identify the optimal COA based on risk, logistics, and doctrine. It does this by fusing live, historical, and synthetic data to help military commanders make faster, better-informed decisions across all operational levels. For the Industry Day event, MSS served as an authoritative data feed to power Course of Action development in dominAI, and ingested dominAI-developed COAs back into MSS to ensure commanders could act with all available information.

MSS integrated with Hadean’s dominAI via open APIs to create a powerful military planning and analysis system that leverages both the data and AI models hosted in MSS. As an example, live tracks from MSS were ingested directly into dominAI in real time. From there, a user could configure mission planning parameters, including force laydown, equipment data pulled from MSS, operational objectives, and relevant doctrine such as Allied Joint Publications. DominAI would then call LLMs hosted in MSS to generate unique and feasible COAs based on these comprehensive inputs. Once generated, these COAs could be visualized alongside synchronization matrices, with the ability to step through each sequence of a plan in detail. During COA simulation, dominAI’s agentic solution ran parallelized simulations of each course of action simultaneously and performed a comparative analysis across all options. (See the demo in Figure 6.)

![](https://miro.medium.com/v2/resize:fit:1400/1*gllWU0XhL5Rsl-PHlALvzQ.gif)

*Fig. 6 Live picture of Red & Blue forces in MSS synced to dominAI.*

The integration of Hadean’s dominAI with MSS model hub represents a significant advancement in military AI capabilities. By enabling dominAI to call upon multiple LLMs hosted within MSS’s model hub, the system could gain access to a diverse ecosystem of specialized AI models, each potentially fine-tuned for different aspects of military operations — from tactical planning and logistics optimization to threat assessment and strategic analysis. This multi-model approach allows dominAI to select the most appropriate AI capability for each specific task within the planning and simulation workflow, rather than relying on a single model that may not excel across all domains. Leveraging MSS’s centralized model hub also ensures that all AI models are operating within a secure, accredited environment that meets stringent defense and intelligence community standards. (See the demo in Figure 7.)

NATO’s shift toward multi-domain operations requires cross-national intelligence sharing and detailed knowledge of each ally’s capabilities, along with transformed command and control arrangements. The Maven-dominAI integration addressed this challenge by providing a unified platform where commanders can visualize force laydown data, doctrine, and operational constraints from across the Alliance and then generate and simulate multiple courses of action using AI-powered analysis.

![](https://miro.medium.com/v2/resize:fit:1400/1*_ZYZ6Qc7u-c77IDJQgP7DA.gif)

*Fig. 7 dominAI leveraging an AIP integration to call LLMs hosted in MSS to power bespoke COA generation.*

## Making Rapid Innovation a Reality with Cloud Infrastructure

To power truly rapid adoption and delivery of new capabilities to the warfighter, like what was demonstrated during this Industry Day event, hyperscale cloud computing infrastructure is needed. For this event, the ability to come together to deploy, integrate, and field new tools in a matter of weeks was made possible by the donation of Cloud infrastructure by AWS. The NATO MSS Industry Day stack was hosted out of AWS’s Stockholm region, so all development work took place on the Cloud in Europe.

Looking to the future, establishing hyperscale infrastructure on NATO Secret will enable NATO to further compress software release cycles from months to days, while maintaining security standards. It will also allow multiple teams to develop and deploy capabilities simultaneously without infrastructure constraints. This transforms software development from a periodic activity into a sustained operational capability, ensuring allied forces maintain technological superiority through failing forward and continuous development.

As Liz Martin, Managing Director and General Manager, Global Defense at AWS, said: “As global defense requirements evolve, AWS continues to invest in infrastructure to support modern military operations. AWS operates 12 Regions across NATO territories offering NATO the resilient and scalable digital backbone on which NATO can execute on its vision of interoperable, multi-domain operations. AWS and our strategic partners like Palantir provide the foundation for next-generation defense systems that can process and act on mission-critical data at the speed of relevance to the warfighter.”

## What’s Next?

The tools built for Task Force Maven’s Industry Day event are not just concepts. They represent active, real-life integrations between Palantir Technologies, Quantum Systems, Hadean, and Safran.AI, built in just a few weeks. Achieving capability delivery at this pace is possible, but it requires deep partnership between companies. Industry is ready and willing. NATO must continue to create opportunities — both in exercise and event formats as well as via new, rapid procurement models — to let the power of the trans-Atlantic Defense Industrial Base shine through.
