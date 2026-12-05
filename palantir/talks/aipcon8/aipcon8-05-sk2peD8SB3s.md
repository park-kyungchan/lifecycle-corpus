---
event: aipcon8
index: 5
video_id: sk2peD8SB3s
title: "Supporting Flood Recovery in Texas | Texas Department of Public Safety at AIPCon 8"
url: https://www.youtube.com/watch?v=sk2peD8SB3s
duration: 12:12
session_type: customer-talk
speakers:
  - name: "Unknown speaker 1"
  - name: "John Miller"
    role: "Captain, Texas Department of Public Safety, Texas Ranger Division Special Operations Group"
products: [Foundry]
organizations: [Texas Department of Public Safety, Palantir, USGS]
summary: Captain John Miller of the Texas Department of Public Safety describes the 4 July flooding in Kerr County, Texas, and the search for victims across a 127-mile area. He explains that the existing tracking systems were not consolidated or federated, so DPS asked Palantir for a common operating picture. Palantir engineers arrived the next day and built a Foundry instance in under 48 hours, which was then used for indicators and warnings, time series and ARMA analysis, predictive analysis and multi-sensor search planning. He reports 117 of 119 victims found and closes with a tribute to the families of the two still missing.
keywords: [flood response, kerr county, texas dps, common operating picture, disaster response, search and rescue, time series analysis, arma models, usgs stream gauges, sensor fusion, geophysical data, incident command]
source: palantir/raw/talks/aipcon8/aipcon8-05-sk2peD8SB3s.md
corrections: 26
transcript_source: youtube-captions
writer_model: claude-sonnet-5-5
synthesized: [TL;DR, Outline, Key facts, Corrections log]
---
# Supporting Flood Recovery in Texas | Texas Department of Public Safety at AIPCon 8

## TL;DR
- The 4 July flood in Kerr County, Texas, killed 39 children (ages 18 months to 18 years) and 80 adults, and the response covered about 127 river miles.
- Flood levels averaged 30 to 40 ft along the South Fork and reached as high as 84 feet in some places, according to the talk.
- DPS's existing systems (the "DPS tax server" and "SAROP", as transcribed) were not consolidated, not federated and could not ingest outside data feeds.
- After DPS requested Palantir support, engineers arrived the next day and built the Foundry instance in less than 48 hours.
- The platform was used for indicators and warnings from USGS and other real-time sources, time series and ARMA analysis, and predictive analysis for future operational periods.
- The hasty search covered 127 miles in under three and a half days with about 3,000 rescue efforts; 117 of 119 victims had been found, with two still unaccounted for.

## Outline
1. [00:02-00:41] Introduction to Texas DPS
2. [00:41-02:54] Record flooding event
3. [02:54-05:23] Initial emergency response
4. [05:23-06:34] Intelligence challenges
5. [06:34-07:48] Implementing Palantir
6. [07:48-09:46] Advanced data analysis
7. [09:46-10:58] Search operation phases
8. [10:58-12:12] Closing remarks and tribute

## Transcript
### [00:02-00:41] Introduction to Texas DPS

[00:02] **Unknown speaker 1:** Please welcome Captain at the Texas Department of Public Safety, John Miller.

[00:02] **John Miller:** All right, good morning everybody. My name is John Miller. I'm a captain with the Texas Department of Public Safety, Texas Ranger Division Special Operations Group. We are an organization that responds to critical man-made and natural disasters across the entire state of Texas, focusing on everything from border security operations to hostage rescue events at the tactical level and augmented by our border security operations center and joint operation intelligence centers spread across the

### [00:41-02:54] Record flooding event

[00:41] **John Miller:** Texas border at the operational and strategic level. I'm going to be talking to you about the run-through of events leading up to the flooding events on the 4th of July in Kerr County. Two months ago today, in hours of darkness, there was a massive storm system that gathered over Kerr County and dropped a record amount of rainfall in Kerr County. Specifically, the area up river of Hunt, Texas, going through the South Fork of the Guadalupe, really starting at Camp Mystic. At the time period from midnight to 3:00 a.m., stream velocity rapidly increased in that area, going from an average rate of about 50 gallons a second through the South Fork flood gauges that we have going up to in the next 3 hours 250 gallons per second. In the next 30 minutes, that 250 gallons per second jumped to 125,000 gallons per second, which equates to about 10 ft of flooding in the Kerr County area. However, in the next 30 minutes, that rate increased from 125,000 gallons per second to 900,000 gallons per second, making a storm system pass through the city of Hunt, Ingram, Kerrville, Centerpoint, crossing the Kerr, Kendall County line into the city of Comfort at approximately 1.7 million gallons per second. That storm system continued its path of travel through Kendall County going to the Kendall Kell County line [?] and continuing for an additional 27 miles before the Guadalupe River dumps into Canyon Lake. With that, we had approximately a 127-mile area that we needed to work through. And I want to say before I move forward that this is all preliminary flood information as academics and experts are still trying to make sense and accurately model what happened on the flood event. However, what we do know is that on the morning of 4th of July, 39 children lost their lives in the initial storm that came through. Those 39 children ranged in ages of 18 months to 18 years old. Additionally, with that, 80 adults were lost. And making this extremely difficult is the three primary loss sites that we had during the flood event are all campgrounds that were heavily populated due to the fact that it was the 4th of July and people were trying to get riverfront access to planned Fourth of July

### [02:54-05:23] Initial emergency response

[02:54] **John Miller:** activities in Kerr County. With that being said, 10 foot of flooding in Kerr County when we were at the 125,000 gallons per second is somewhat usual. That area is prone to flooding. There have been numerous flooding events. However, this flooding event that came through the area was truly off the records. I arrived in Kerrville on the 4th of July where I've been in the incident command role for the entire time. It's my first two days away from there and thank you Palantir for the opportunity. So, I'm going to talk about what happened before my arrival on the day of the 4th. At around 4:00 a.m., local first responders and pre-stage rescue elements activated in response to the flood event. Inaccurate and impartial information dominated the space when we first showed up. But through systematic interviews with witnesses and survivors, as well as listening to 911 emergency calls, we were able to start reconstructing the event. And understandably so with the impartial and inaccurate information as a victim's sense of time and space was greatly skewed by the sheer terror of being in a life or death situation mirrored with the fact that they were working in torrential downpours unable to see other than quick flashes of lightning that were going through the area at 4:00 a.m. and completely unable to notice anything except the audible and visual signatures of being up on the second floor or higher elevation of their houses, hearing victims go by and cars with headlights on screaming for help and trying to reconstruct what had taken place around them. With that information that we gathered from those survivors and through teams on the ground reporting back information, we're able to realize that the initial modeling on flood levels that we got was inaccurate and flood levels had been on average 30 to 40 ft as it was going through the South Fork AO. As that flood continued through the South Fork and met with rock faces and restricted terrain features, reflective pressures pushed the flood waters up to as high as 84 feet in some places. And as that flood plane opened up and came into the flood plane areas near Kerrville, Ingram and Centerpoint, pushed out sometimes up to a mile from center line on the river, taking destruction and debris with it. Now, what we were able to do with that information was start tracking and guiding the efforts of first responders shown behind me in pink to direct their efforts in our initial early phases of operation. As geography and time increase in any critical event management, specifically a multi-jurisdictional, multi-agency response, we need to effectively

### [05:23-06:34] Intelligence challenges

[05:23] **John Miller:** manage the distribution of figuring out victims, survivors, and severe property damage across 127 river miles. The need to identify and inform these locations was paramount and we needed a tool set to accomplish all these tasks systematically without duplicating efforts and avoiding circular reporting consistently. The need for a consolidated common intelligence and common operating picture was very apparent during initial phases of the operation. The DPS tax server [?] and SAROP [?] software that we're using to track operations was very effective initially. However, these two systems that were the primary sources of information for us were not consolidated, were not federated, and were not able to ingest outside data feed showing critical information that we needed. For example, maintaining a single source where we could track property damage, property locations, and develop a system for granting and receiving access from property owners to go onto their properties and further assess the damage and search for victims. Through the event at the end of that first week extremely chaotic high volume of casualties coming through the area we were able to finally be asked

### [06:34-07:48] Implementing Palantir

[06:34] **John Miller:** by all local, state, and federal leadership, what do you need to continue this colossal task of finding these victims? To Dr. Karp's point, I was one of those young special forces soldiers working Afghanistan that had the fortunate opportunity of utilizing Palantir to inform where my special forces team was operating. And I knew that there was one answer to that question. We needed assistance from Palantir to build a common operating picture that we would use to drive future operations. DPS leadership received that request for support. Contact was made between DPS leadership, Mark Bennett, and Laya [?]. And the ball started moving forward and getting Palantir out to Texas. We wrapped up our initial conversations with Palantir and that request for support at about 7 or 5:00 p. a.m. [?] local time back in Texas. From there, the very next day, engineers flew in from Washington DC, New York City, and Rory, Jake, and Patrick joined my team on the ground and were sitting next to me in that EOC by 11:00 a.m. With that, they built the entire Gaia Foundry [?] instance, you've been seeing behind me, in less than 48 hours. As that 48 hour time period passed and the instance was fully mission capable, we began integrating other key stakeholders and

### [07:48-09:46] Advanced data analysis

[07:48] **John Miller:** this platform became the center of gravity not just for a sole agency but for the event overall with input from our leadership team, ground units and very critical and very useful injects from the Palantir team. We were able to consistently improve and optimize the platform from that point forward with every operational day to increase our efficiency in the area of operation. We were able to build in systems for indicators and warnings, taking real-time stream information from USGS and multiple other sources and monitor and utilize that historic data and real-time variables to develop something more than your standard linear regression models and actually do time series analysis and ARMA models to figure out where we need to go next and develop a system for what needed to happen as follow on rain systems came through the area. As those disparate but unified efforts were able to start visualizing the graphics that we had at the micro, meso, and macro level unit of analyses, we were able to begin generating statistical analyses as well as predictive analysis for future operational periods. That has allowed us to synthesize maritime, ground, and aerial sensors to direct maritime and ground teams in their search efforts. The search strategy at this point has been through multiple phases. Putting our main search efforts at the highest probability locations guided by spatial and temporal analysis to place duplicative efforts at all phases of the operation and be able through one of our chief investigators, Mr. Don Carter, give the families accurate information about the disposition of their loved ones during the event. We were also able to develop a process of cleaning that data, finding where we could give information to those families and drive that effort forward even further integrating in intelligence and investigative functions within the team. Palantir has supported us through all five phases of the operation.

### [09:46-10:58] Search operation phases

[09:46] **John Miller:** Beginning with our hasty search through the area coming 127 miles in a period of under three and a half days with approximately 3,000 rescue efforts that were in the area. We're able to generate and manage target intelligence locations based off of reporting back off multiple sensors going into a very thorough maritime search of the entire affected AO and leading to our final phase of operation where we're working on geophysical data collection sourced from synthetic aperture radar, high-density LiDAR, high density and high-fidelity visual imagery that's been captured. overlay that with magnetometry, thermal scans, and then use ground sensors with ground penetrating radar, methane, and LiDAR to figure out where victims are. So, in giving this presentation and saying everything that I've said up here today, I'd like to close out firstly by saying thank you to Dr. Karp and Palantir. Before joining the military, before going into college and grad school and find my way into DPS and the Ranger Special Operations Group, I was raised in Kerrville, Texas where my parents, my grandparents still live and several close family friends that were lost in the event. So from Kerrville and the citizens of Kerr County,

### [10:58-12:12] Closing remarks and tribute

[10:58] **John Miller:** citizens of Texas, from the unified command, from the search efforts that have been out there at the local, state, and then national level as well as the international searchers that have come in to help us. Thank you for giving us the unfair advantage as we continue this herculean task of finding our last two victims of the 119 victims total. As we found 117 victims in record time and really outside well above center mass for an event like this, we are still not calling this a victory as we still have two victims that are unaccounted for. So to the families of those victims, specifically to the family of Mr. Jeff Ramsay, father who is swept away with his wife on the morning of the 4th, and Seal Stewart [?], a beautiful young 8-year-old camper at Camp Mystic that we're still looking for. To her parents, Will and Cece, thank you for trusting us with this most important mission that we've had. Thank you for allowing us to bring in all these technology sources to search for your loved one and giving us the time and space to employ all these assets to bring some resolution. We love you guys. Thank you for trusting us and thank you to all the people in this room for helping us continue having that unfair advantage and bring these last two home. Thank you.

## Key facts
| Fact | Value | Time |
|---|---|---|
| Storm timing | Overnight on 4 July, record rainfall over Kerr County, area up river of Hunt, South Fork of the Guadalupe, starting at Camp Mystic | 00:41 |
| Stream flow progression | About 50 gallons per second, to 250, to 125,000, to 900,000 gallons per second, then about 1.7 million gallons per second at Comfort | 01:13 |
| Flooding at 125,000 gallons per second | About 10 ft | 01:13 |
| Affected area | About 127 miles; storm continued 27 miles further before the Guadalupe River enters Canyon Lake | 01:49 |
| Initial storm deaths | 39 children (ages 18 months to 18 years) and 80 adults | 02:18 |
| Flood levels | Average 30 to 40 ft on the South Fork; up to 84 feet in places; up to a mile from the river center line | 04:07 |
| Prior systems | DPS tax server [?] and SAROP [?]: not consolidated, not federated, could not ingest outside data feeds | 05:58 |
| Palantir engagement | Engineers flew in from Washington DC and New York City the next day; on the ground in the EOC by 11:00 a.m. | 07:13 |
| Build time | Foundry instance built in less than 48 hours | 07:13 |
| Analytics | USGS real-time stream data, time series analysis and ARMA models | 07:48 |
| Hasty search | 127 miles in under three and a half days, about 3,000 rescue efforts | 09:46 |
| Search phases | Five phases supported by Palantir | 09:06 |
| Outcome | 117 of 119 victims found; two unaccounted for | 10:58 |

## Corrections log
| Time | Raw | Corrected | Confidence | Reason |
|---|---|---|---|---|
| 00:41 | Kirk County (x3) | Kerr County | high | Texas county (Kerr County; Camp Mystic, Hunt, Kerrville); the talk itself also says "Kerr, Kendall County line" |
| 01:13 | Kirk County | Kerr County | high | Texas county (Kerr County; Camp Mystic, Hunt, Kerrville); the talk itself also says "Kerr, Kendall County line" |
| 01:13 | 10t of flooding | 10 ft of flooding | high | Later "10 foot of flooding" in the same talk |
| 01:49 | Kurville | Kerrville | high | City in Kerr County (Hunt, Ingram, Kerrville, Center Point) |
| 01:49 | Guadaloop River | Guadalupe River | high | River named with Hunt/South Fork/Canyon Lake |
| 01:49 | Kendall Kell County line | Kendall Kell County line [?] | low | Garbled; raw wording kept |
| 02:54 | Palantir | Palantir | high | Product/company name misrecognized |
| 02:54 | Kirk County (x2) | Kerr County | high | Texas county (Kerr County; Camp Mystic, Hunt, Kerrville); the talk itself also says "Kerr, Kendall County line" |
| 02:54 | Kurville | Kerrville | high | City in Kerr County (Hunt, Ingram, Kerrville, Center Point) |
| 04:45 | Kurville | Kerrville | high | City in Kerr County (Hunt, Ingram, Kerrville, Center Point) |
| 05:23 | DPS tax server | DPS tax server [?] | low | Possibly a different system name; raw wording kept |
| 05:23 | SAROP | SAROP [?] | low | Software name not certain; raw wording kept |
| 06:34 | Palantir (x2) | Palantir | high | Product/company name misrecognized |
| 06:34 | Laya | Laya [?] | low | Name not certain; raw wording kept |
| 07:13 | Palantir (x2) | Palantir | high | Product/company name misrecognized |
| 07:13 | Gaia Foundry | Gaia Foundry [?] | low | Product/instance name not certain; raw wording kept |
| 07:13 | 7 or 5:00 p. a.m. | 7 or 5:00 p. a.m. [?] | low | Garbled time; raw wording kept |
| 07:48 | Palantir | Palantir | high | Product/company name misrecognized |
| 08:27 | micro messo and macrolevel | micro, meso, and macro level | medium | Levels of analysis |
| 09:06 | Palantir | Palantir | high | Product/company name misrecognized |
| 09:46 | LAR | LiDAR | medium | Sensor list (synthetic aperture radar, high-density lidar, ground sensors) |
| 10:18 | Palantir | Palantir | high | Product/company name misrecognized |
| 10:18 | Kirk County | Kerr County | high | Texas county (Kerr County; Camp Mystic, Hunt, Kerrville); the talk itself also says "Kerr, Kendall County line" |
| 10:18 | Kurville (x2) | Kerrville | high | City in Kerr County (Hunt, Ingram, Kerrville, Center Point) |
| 10:18 | LAR | LiDAR | medium | Sensor list (synthetic aperture radar, high-density lidar, ground sensors) |
| 11:36 | Seal Stewart | Seal Stewart [?] | low | Name spelling not certain; raw wording kept |
