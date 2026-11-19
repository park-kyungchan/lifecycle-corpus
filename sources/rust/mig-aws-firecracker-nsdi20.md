[Back to USENIX](/)

* [Sign In](/user/login?destination=conference/nsdi20/presentation/agache)
* [Conferences](/conferences)

[![](https://files.usenix.org/s3fs-public/styles/neat_conference_menu_logo/public/nsdi20_logo_gold_400x200.png)](/conference/nsdi20)

* [Attend](/conference/nsdi20#registration) 

  + [Registration Information](/conference/nsdi20/registration-information)
  + [Registration Discounts](/conference/nsdi20/registration-discounts)

  + [Venue, Hotel, and Travel](/conference/nsdi20/venue-hotel-and-travel)
* [Program](/conference/nsdi20/glance) 

  + [Program at a Glance](/conference/nsdi20/glance)
  + [Technical Sessions](/conference/nsdi20/technical-sessions)

  + [Activities](/conference/nsdi20/activities)
  + [Poster Session and Reception](/conference/nsdi20/poster-session)
  + [Birds-of-a-Feather Sessions (BoFs)](/conference/nsdi20/bofs)
* [Participate](/conference/nsdi20/call-for-papers) 

  + [Call for Papers](/conference/nsdi20/call-for-papers)
  + [Call for Posters](/conference/nsdi20/call-for-posters)

  + [Instructions for Presenters](/conference/nsdi20/instructions-presenters)
* [Sponsorship](/conference/nsdi20#sponsorship) 

  + [Exhibitor Services](/conference/nsdi20/exhibitor-services)
* [About](/conference/nsdi20#marquee) 

  + [Symposium Organizers](/conference/nsdi20#organizers)
  + [Past Symposia](/conferences/byname/178)

  + [Code of Conduct](/conferences/coc)
  + [Questions](/conference/nsdi20#questions)

Firecracker: Lightweight Virtualization for Serverless Applications
===================================================================

Alexandru Agache, Marc Brooker, Andreea Florescu, Alexandra Iordache, Anthony Liguori, Rolf Neugebauer, Phil Piwonka, and Diana-Maria Popa, *Amazon Web Services*

Serverless containers and functions are widely used for deploying and managing software in the cloud. Their popularity is due to reduced cost of operations, improved utilization of hardware, and faster scaling than traditional deployment methods. The economics and scale of serverless applications demand that workloads from multiple customers run on the same hardware with minimal overhead, while preserving strong security and performance isolation. The traditional view is that there is a choice between virtualization with strong security and high overhead, and container technologies with weaker security and minimal overhead. This tradeoff is unacceptable to public infrastructure providers, who need both strong security and minimal overhead. To meet this need, we developed Firecracker, a new open source Virtual Machine Monitor (VMM) specialized for serverless workloads, but generally useful for containers, functions and other compute workloads within a reasonable set of constraints. We have deployed Firecracker in two publically-available serverless compute services at AWS (Lambda and Fargate), where it supports millions of production workloads, and trillions of requests per month. We describe how specializing for serverless informed the design of Firecracker, and what we learned from seamlessly migrating AWS Lambda customers to Firecracker.

NSDI '20 Open Access Sponsored by NetApp

Open Access Media
-----------------

USENIX is committed to Open Access to the research presented at our events. Papers and proceedings are freely available to everyone once the event begins. Any video, audio, and/or slides that are posted after the event are also free and open to everyone. [Support USENIX](/annual-fund) and our commitment to Open Access.

BibTeX

@inproceedings {246288,  
author = {Alexandru Agache and Marc Brooker and Alexandra Iordache and Anthony Liguori and Rolf Neugebauer and Phil Piwonka and Diana-Maria Popa},  
title = {Firecracker: Lightweight Virtualization for Serverless Applications },  
booktitle = {17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)},  
year = {2020},  
isbn = {978-1-939133-13-7},  
address = {Santa Clara, CA},  
pages = {419--434},  
url = {https://www.usenix.org/conference/nsdi20/presentation/agache},  
publisher = {USENIX Association},  
month = feb  
}

[Download](/biblio/export/bibtex/246288)

![PDF icon](/core/modules/file/icons/application-pdf.png "application/pdf")[Agache PDF](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-agache.pdf "nsdi20-paper-agache.pdf")

[View the slides](https://files.usenix.org/s3fs-public/conference/protected-files/nsdi20_slides_agache.pdf)

Presentation Video
------------------

* [Attend](/conference/nsdi20#registration)
  + [Registration Information](/conference/nsdi20/registration-information)
  + [Registration Discounts](/conference/nsdi20/registration-discounts)
  + [Venue, Hotel, and Travel](/conference/nsdi20/venue-hotel-and-travel)
* [Program](/conference/nsdi20/glance)
  + [Program at a Glance](/conference/nsdi20/glance)
  + [Technical Sessions](/conference/nsdi20/technical-sessions)
  + [Activities](/conference/nsdi20/activities)
  + [Poster Session and Reception](/conference/nsdi20/poster-session)
  + [Birds-of-a-Feather Sessions (BoFs)](/conference/nsdi20/bofs)
* [Participate](/conference/nsdi20/call-for-papers)
  + [Call for Papers](/conference/nsdi20/call-for-papers)
  + [Call for Posters](/conference/nsdi20/call-for-posters)
  + [Instructions for Presenters](/conference/nsdi20/instructions-presenters)
* [Sponsorship](/conference/nsdi20#sponsorship)
  + [Exhibitor Services](/conference/nsdi20/exhibitor-services)
* [About](/conference/nsdi20#marquee)
  + [Symposium Organizers](/conference/nsdi20#organizers)
  + [Past Symposia](/conferences/byname/178)
  + [Code of Conduct](/conferences/coc)
  + [Questions](/conference/nsdi20#questions)

[Twitter](http://twitter.com/usenix)[Facebook](https://www.facebook.com/usenixassociation)[Youtube](https://www.youtube.com/user/USENIXAssociation)

* [Privacy Policy](/privacy-policy)
* [Contact Us](/contact)

© USENIX   
EIN 13-3055038