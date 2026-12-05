---
title: "Kontinuierliches und skalierbares Schwachstellenmanagement bei Palantir"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/kontinuierliches-und-skalierbares-schwachstellenmanagement-bei-palantir-6a91d2586e06"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2022-12-09"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "d88dddb1c03aaea53e7343d7c498f709561eb2ca7381c34db24c68a3355f59a0"
raw_url: "https://web.archive.org/web/20251115153931id_/https://blog.palantir.com/kontinuierliches-und-skalierbares-schwachstellenmanagement-bei-palantir-6a91d2586e06?gi=fb721d39fa78"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Kontinuierliches und skalierbares Schwachstellenmanagement bei Palantir

Author: Palantir
Published: Dec 9, 2022

![](https://miro.medium.com/v2/resize:fit:1400/1*vfKdSOZndDUhrNNK72VSnA.png)

*(An English-language version of this post can be read* [*here*](https://blog.palantir.com/how-palantir-manages-continuous-vulnerability-scanning-at-scale-9fbe25039ff5)*.)*

*Disclaimer: Bei dem folgenden Blogpost handelt es sich um eine aktualisierte deutsche Version des bereits im Englischen veröffentlichten Blogposts “*[*How Palantir Manages Continuous Vulnerability Scanning At Scale*](https://blog.palantir.com/how-palantir-manages-continuous-vulnerability-scanning-at-scale-9fbe25039ff5)*.” Er bezieht sich konkret auf Cloud-Implementierungen von Palantir-Produkten. Bei Kunden, die eine on-prem Installation verwalten, gelten u.U. andere Prozesse und Maßnahmen.*

## **Die Herausforderung**

Effektives Schwachstellenmanagement ist ein Eckpfeiler jedes etablierten Sicherheitsprogramms. Für Hersteller komplexer Cloud-Softwareprodukte wie Palantir ist es entscheidend, Schwachstellen zu identifizieren und schnell zu beheben, um potenziellen Angreifern immer einen Schritt voraus zu sein. Bleiben Schwachstellen in Container-Images und Software-Abhängigkeiten unentdeckt oder werden sie nicht behoben, bieten sie Angriffsfläche, die ausgenutzt werden kann. Unternehmen, die komplexe Softwareprodukte und Infrastrukturen anbieten, sind zunehmend auf eine Vielzahl von Open-Source-Bibliotheken von Drittanbietern angewiesen. Hier reicht es nicht mehr aus, Schwachstellen in Abhängigkeiten manuell zu identifizieren und einzeln zu beheben. Unternehmen sind vielmehr damit konfrontiert, Sicherheitslücken programmatisch zu identifizieren und einzuschätzen. Dabei müssen Prioritäten gesetzt werden, in welcher Reihenfolge es Lücken zu beheben gilt und wie dabei ein festgelegter Zeitrahmen eingehalten werden kann. Nur so können Unternehmen sicherstellen, mit der technologischen Entwicklung Schritt zu halten.

## **Die Lösung von Palantir**

Palantirs Produkte unterstützen die Arbeit führender öffentlicher und kommerzieller Organisationen auf der ganzen Welt. Unsere Kunden verlassen sich darauf, dass ihre Daten mit unserer Software vor potenziellen Bedrohungen sicher sind. Wir haben vor diesem Hintergrund einen Service entwickelt, den wir Container Vulnerability Scanner (CVS) nennen. Dieses Tool wurde ursprünglich als eigenständiger Schwachstellen-Scanner entwickelt, ist inzwischen aber auch an unsere Continuous-Deployment-Plattform [Apollo](https://www.palantir.com/platforms/apollo/) gekoppelt. So ermöglichen wir es, die Schwachstellenbehebung zu optimieren — und diesen Prozess sogar zu automatisieren.

Unser Ziel ist es, nicht nur unsere eigenen strengen Sicherheitsanforderungen zu übertreffen, sondern auch einige der am strengsten regulierten Informationssicherheits-Standards zu erfüllen, die der Markt aktuell kennt. So ist unsere Cloud-Umgebung beispielsweise vom US Amerikanischen Verteidigungsministerium als [FedRAMP Moderate](https://marketplace.fedramp.gov/#!/product/palantir-federal-cloud-service)/DoD Impact Level 6 (IL6) zertifiziert; dementsprechend ist CVS darauf ausgelegt, die [FedRAMP-Anforderungen an das Schwachstellenmanagement](https://www.fedramp.gov/assets/resources/documents/CSP_Vulnerability_Scanning_Requirements.pdf) in allen unseren Produktionsumgebungen zu erfüllen — oder eben sogar zu übertreffen. Diese Anforderungen schreiben Aspekte wie das authentifizierte Scannen, die CVE-Nummerierung und CVSS-Risikobewertung, Signatur-Updates oder die Asset-Identifizierung vor.

Grundsätzlich stellt CVS sicher, dass alle Softwarekomponenten und Produkte, die wir entwickeln und einsetzen, strenge Sicherheitsanforderungen erfüllen:

- Zentrales Sammeln und Verwalten von Software und Schwachstellen, um die Nachverfolgung und Behebung zu vereinfachen;
- Scannen von Containern, um Schwachstellen in Containerschichten und Schadprogramme zu erkennen;
- Scannen von Produktartefakten auf bekannte Schwachstellen in Abhängigkeiten;
- Behebung aller identifizierten Probleme innerhalb strikter Service-Level-Agreements (SLAs), wobei jede Überschreitung des Zeitplans, Schwachstellen zu beheben, automatisch verhindert, dass die betroffenen Assets eingesetzt werden; und
- Erfordernis eines strengen Überprüfungsprozesses für alle Ausnahmen; standardmäßig muss für alle Schwachstellen, denen Ausnahmen gegeben wurden, ein Ablaufdatum definiert werden, um eine regelmäßige Überprüfung und Behebung oder erneute Akzeptanz zu erzwingen.

Auf der Grundlage der FedRAMP-Anforderungen und unserer eigenen hohen Sicherheitsstandards setzt Palantir strenge SLAs an, um Schwachstellen zu beheben. Diese SLAs stellen zwar die maximal verfügbare Zeitspanne dar, um eine Schwachstelle zu beheben. In der Praxis versuchen wir jedoch, Schwachstellen wesentlich schneller zu beheben. Wir priorisieren kritische Schwachstellen nach ihrem Schweregrad, um sie schnellstmöglich zu beheben, sobald sie entdeckt wurden.

Für Schwachstellen in der zugrundeliegenden Infrastruktur, in Containern oder auf Hosts halten wir uns an die folgenden maximalen SLAs:

KRITISCH: 72 Stunden
HOCH: 30 Tage
MEDIUM: 90 Tage
GERING: 120 Tage

Für Schwachstellen in von Palantir entwickelten Softwareprodukten, deren Aufhebung wesentlich komplizierter sein kann, gelten die folgenden maximalen SLAs:

KRITISCH: 30 Tage
HOCH: 30 Tage
MEDIUM: 90 Tage
GERING: 120 Tage

**Verwaltung und Integration mehrerer Schwachstellen-Scanner in CVS**

Im Grunde ist CVS ein Rahmenwerk, das die Implementierung mehrerer einzelner Schwachstellen-Scanner ermöglicht. Ändern sich unsere Sicherheitsanforderungen im Laufe der Zeit, können wir mit einfachen Mitteln einen neuen Scanner hinzufügen, mit Hilfe dessen weitere bestimmte Funktionen für die Überprüfung von Schwachstellen ausgeführt werden können. Die Ergebnisse dieses Scanners können dann sofort in die nachgeschaltete bedingte Logik integriert werden.

Es gibt drei wichtige Scanner, auf die wir uns heute verlassen:

- **Trivy**, ein Open-Source-Schwachstellen-Scanner von Aqua Security. Trivy scannt ein beliebiges Container-Image, um bekannte CVEs in den darunter liegenden Schichten und Komponenten des Containers zu erkennen.
- **ClamAV**, eine Open-Source Anti-Schadsoftware-Lösung. ClamAV scannt ein beliebiges Container-Image, um bekannte Schadsoftware und andere Bedrohungen zu erkennen. ClamAV kann mit einer Open-Source-Regel-Lösung, kommerziellen Regeln oder benutzerdefinierten, also von unserem Informationssicherheits-Team erstellten Regeln, verwendet werden. Dies ermöglicht einen ersten Durchgang bei der Verwendung von Signaturen, um anomale oder sicherheitskritische Dateien in ausgelieferten Containern zu erkennen.
- **Jfrog Xray**, ein Werkzeug zur Analyse der Softwarezusammensetzung. Xray scannt alle Arten von Artefakten innerhalb von Artifactory, um bekannte Schwachstellen in den Abhängigkeiten des Artefakts zu erkennen. Dies ermöglicht eine umfassende Überprüfung der Abhängigkeiten aller eingesetzten Anwendungen, unabhängig von der im Quellcode verwendeten Programmiersprache — einschließlich Java, JavaScript, Go und Rust.

![](https://miro.medium.com/v2/resize:fit:1400/1*LqPhDhUGP2YfftuxYC-4zg.png)

Die CVS-Architektur in ihrer heutigen Form.

## **CVS + Apollo**

### **Basis-Container-Images**

In [Rubix, der Kubernetes-basierten Cloud-Deployment-Architektur von Palantir](https://blog.palantir.com/introducing-rubix-kubernetes-at-palantir-ab0ce16ea42e), verwenden wir minimierte und gehärtete Container-Images auf Basis von Ubuntu Linux für die zugrunde liegende Infrastruktur und die Hosts. Alle Hosts in einer Rubix-Umgebung sind kurzlebig — sie werden in regelmäßigen Abständen erstellt, zerstört und neu aufgebaut. Ein aktuelles Maschinen-Image mit den neuesten Patches garantiert, dass die Hosts mindestens jedes Mal gepatcht werden, wenn sie neu erstellt werden. Mit dieser Methode der Container-Image-Verwaltung können wir sicherstellen, dass jeder Host vor der Bereitstellung entsprechend aktualisiert und von CVS gescannt wird.

Bei unseren Anwendungs-Containern gehen wir mit einem Scratch-basierten Image noch einen Schritt weiter. Es hat einen extrem minimalen Fußabdruck, um die Angriffsfläche von Paketen zu reduzieren, die nicht unbedingt notwendig sind. Während ein Standard-Container ungefähr 90 Pakete enthalten kann, wird unser Container-Image mit 6 Paketen ausgeliefert. Insbesondere enthält es keine Shells, Paketmanager, Coreutils (z.B. ls, cp usw.) oder andere Pakete außer glibc.

Indem wir minimierte Container-Images als Ausgangspunkt verwenden, reduzieren wir für unsere Produkte die Angriffsfläche innerhalb unserer Anwendungen erheblich und beseitigen eine Großzahl von Schwachstellen. Dieser Ansatz stellt sicher, dass wir unsere begrenzten Ressourcen und unseren Arbeitsaufwand auf entscheidende Sicherheitsmängel konzentrieren können anstatt auf die Behebung von Schwachstellen in Zusatzpaketen oder Abhängigkeiten, die keine Auswirkungen auf die Sicherheit unserer Produkte haben.

### **Apollo-Katalog-Scanning**

Software in unserer Cloud-Umgebung wird über Apollo verwaltet. Jede einzelne Softwarekomponente, die wir in unserer Cloud-Umgebung einsetzen möchten, wird zunächst im Apollo-Katalog registriert. Sobald sie registriert ist, wird sie in CVS eingetragen und muss bestimmte Sicherheitskriterien erfüllen, bevor sie in einer Umgebung eingesetzt werden kann.

In der Praxis bedeutet das, dass jede Version jeder Softwarekomponente, die wir freigeben, bei der allerersten Aufnahme in den Katalog einen CVS-Scan durchläuft und kontinuierlich die in den oben genannten SLAs festgelegten Sicherheitskriterien erfüllen muss. Diese hoch skalierbare Automatisierung garantiert grundlegende Sicherheitsstandards in allen von Apollo verwalteten Produktionsumgebungen.

### **Rückrufe und Unterdrückungen**

In Anbetracht der höchsten Sicherheitsanforderungen unserer Kunden und ihrer Arbeit ist die richtlinienbasierte Durchsetzung von SLAs für Behebungen völlig unzureichend. Die hohen Anforderungen an die Verfügbarkeit, die erforderlichen Tests um Patches sicher zu installieren, und die Koordination von Wartungsfenstern machen umfangreiches menschliches Eingreifen unmöglich. Stattdessen arbeiten CVS und Apollo zusammen, um auf der Grundlage von Scan-Ergebnissen und logischen Regeln automatisch Maßnahmen zu ergreifen.

In Apollo verwenden wir ein **Software-Rückruf-Verfahren**. Das genaue Verfahren ist je nach Bedarf konfigurierbar, aber standardmäßig können Artefakte, die als zurückgerufen markiert sind, nicht eingesetzt werden, weder durch eine Neuinstallation noch durch ein Upgrade. Stattdessen verbleiben sie in ihrer bestehenden Version, bis eine neue, nicht zurückgerufene Version veröffentlicht wird.

Wenn ein Container- oder Artefakt-Scan eine CVS-Prüfung nicht besteht, wird das entsprechende Produkt in Apollo automatisch als zurückgerufen markiert. Dieser Zwischenschritt stellt sicher, dass für den Fall, dass in einer neuen Produktversion eine Schwachstelle eingeführt wird, diese dann nicht im Rest unserer Flotte als potentieller Angriffspunkt verbreitet wird. Wenn die zurückgerufene Version auch die neueste Version im Apollo-Katalog ist, wird ein Produkt-Support-Ticket eingereicht, das sofort an den für den zurückgerufenen Dienst Produktverantwortlichen weitergeleitet wird. Auf diese Weise wird das Problem — entsprechend priorisiert — direkt an das Produktteam weitergeleitet, um einzugreifen und die besten kurz- und langfristigen Lösungen zu finden. Indem die Verantwortung für das Schwachstellenmanagement früh in der Build-Pipeline angesiedelt wird, bietet dieser “Shift-Links”-Ansatz den Entwicklern einen Anreiz, die Abhängigkeiten auf dem neuesten Stand zu halten, und sorgt für Flexibilität bei der Problembehebung.

Während des Erkennens von Sicherheitslücken gibt es immer wieder Grenzfälle. Es kann zu falsch-positiven Ergebnissen kommen, Pakete können fälschlicherweise als verwundbar markiert werden, vom Hersteller zur Verfügung gestellte Patches sind möglicherweise noch nicht vorhanden, und weitere externe Effekte können auftreten. CVS und Apollo verfügen über eine flexible Unterdrückungsfunktion, die eine zeitlich begrenzte und dem Risiko entsprechende Behandlung dieser Randfälle ermöglicht.

In unserer Cloud-Umgebung müssen alle Unterdrückungen manuell von unserem Informationssicherheits-Team überprüft und genehmigt werden. Als sekundäre Kontrolle werden diese Unterdrückungen regelmäßig vom Tech-Compliance-Team überprüft, um sicherzustellen, dass wir alle gesetzlichen und Compliance-Anforderungen erfüllen.

Produkteigentümer müssen eine Unterdrückung in einem strukturierten Format angeben. Ein Beispiel für eine Unterdrückung könnte wie folgt aussehen:

```
validUntil: "2022-10-15" # One month from now
CVE-2022-XXXX:
category: VENDOR_DEPENDENCY
rationale: package-name | No stable vendored fix available yet
```

In diesem Fall wurde für das spezifische CVE eine vorübergehende 30-tägige Unterdrückung beantragt, da noch keine Herstellerbehebung verfügbar ist. Nach Ablauf des validUntil-Datums wird die Unterdrückung automatisch aufgehoben, und Apollo beginnt ohne Vorwarnung mit seinem Rückrufprozess.

Zu den Kategorien, die für eine Unterdrückung in Frage kommen, gehören:

- **Herstellerabhängigkeit**: Der verantwortliche Drittanbieter hat noch keine Korrektur veröffentlicht.
- **Falsch-positive Werte**: Eine erkannte Schwachstelle ist nachweislich falsch.
- **Neu eingestuftes Risiko**: Eine Schwachstelle wird auf der Grundlage verfügbarer Behebungsmaßnahmen und anderer Faktoren in einen anderen Schweregrad eingestuft.
- **Akzeptiertes Risiko**: Eine Schwachstelle muss aufgrund externer Faktoren (z.B. Komplexität bei der Behebung, Migration der Infrastruktur usw.) für einen Zeitraum außerhalb der SLAs akzeptiert werden.
- **Basis-Image:** Eine Schwachstelle in einem veröffentlichten Container hat ihren Ursprung in dem vom Container verwendeten Basis-Image. Da es viele nachgelagerte Container gibt, die das gleiche Basis-Image verwenden, kann eine Schwachstelle, die eines der Basis-Images betrifft, wiederum in vielen anderen vorhanden sein. Diese Art der Unterdrückung wird also verwendet, um eine Schwachstelle zu unterdrücken, für die es in einem der Basis-Images keine gute Lösung gibt, um einen Produktrückruf in allen Images zu verhindern, die diese Schwachstelle nutzen.

Mit einem robusten, prüffähigen und getesteten System zur Unterdrückung und zum Rückruf von Sicherheitslücken können die Entwickler alltägliche Patches in ihren Produkten schnell aufspüren und beheben, während sich das Informationssicherheits-Team intensiver auf die kritischsten Sicherheitslücken konzentrieren kann, die unsere Flotte betreffen.

## **CVS und die Zukunft des Schwachstellen-Scannings bei Palantir**

CVS hat entscheidend dazu beigetragen, die Sicherheitsanforderungen und -erwartungen unserer Kunden sowohl in unseren Cloud- als auch in unseren On-Premise-Umgebungen zu übertreffen. Seit wir CVS implementiert haben, konnten wir die Patching-Geschwindigkeit drastisch erhöhen, das Vertrauen in die einheitliche und effektive Anwendung von Sicherheitskontrollen stärken und unsere Fähigkeit, auf Sicherheitsmängel in unseren Produkten und unserer Infrastruktur zu reagieren, deutlich verbessern.

Als CVE-2021–44832, die Sicherheitslücke in log4j, die Tech-Branche im Dezember 2021 erschütterte, bildeten CVS, Apollo und Foundry den Kern unserer globalen Reaktion. Dank der Zusammenarbeit dieser Produkte waren wir in der Lage, die Schwachstelle eindeutig zu identifizieren, bekannte fehlerhafte Versionen zurückzurufen und zu blockieren. So konnten wir innerhalb weniger Stunden Tausende von Upgrades von Produktivinstallationen in den Umgebungen von mehreren hundert Kunden, die Palantir damals verwaltete, durchführen — einschließlich Cloud, On-Premise, sicherheitseingestuften und Edge-Netzwerken.

Mit Blick auf die Zukunft arbeiten wir an einer engeren Integration zwischen CVS und Apollo, fügen mehr konfigurierbare Kontrollen und Regellogik hinzu und führen Überprüfungen/Genehmigungen durch mehrere Parteien in Apollo ein. Außerdem arbeiten wir an der Erstellung und Validierung eines nativen Software Bill of Materials (SBOM) in Apollo. Zum Schutz unserer Software-Lieferkette modifizieren wir CVS und Apollo, um Sicherheitskontrollen durchzusetzen, die die Herkunft und Integrität unserer veröffentlichten Software-Artefakte garantieren, um Angriffen auf die Lieferkette, die häufig auf Software-Unternehmen abzielen, besser entgegentreten zu können.

Wir sind gespannt, zusätzliche Scanner hinzuzufügen, die unserer Meinung nach den Sicherheitswert dieser Plattform noch weiter verbessern werden. Unsere Teams zur Erkennung von Sicherheitsvorfällen verwenden YARA-Regeln, um weltweit nach schadhaften und anomalen Einschleusungen und Schadsoftware in unserer Flotte zu suchen. Zur besseren Verteidigung unserer Netzwerke könnte zum Beispiel ein nativer YARA-Scanner als Teil von CVS einen besseren Einblick und Schutz vor Akteuren bieten, die versuchen, sicherheitskritischen Code in unsere Container und Software einzuschleusen.

Wir sind bestrebt, unsere Kunden mit Wissen und Werkzeugen auszurüsten, damit sie ihre lückenlose Sicherheit selbst gestalten können. Zu diesem Zweck haben wir ein Projekt zur Offenlegung von CVS in Foundry und Apollo gestartet, um Kunden die Möglichkeit zu geben, ihre selbst erstellten Container und Software direkt in unseren Plattformen zu sichern.

* * *

*Sind Sie daran interessiert, bei der Entwicklung von CVS, der Apollo-Plattform oder anderer unternehmenskritischer Software bei Palantir mitzuwirken? Besuchen Sie unsere* [*Karriereseite*](https://www.palantir.com/careers/)*, um mehr zu erfahren.*

*Sind Sie an Apollo für Ihr Unternehmen interessiert?* [*Erfahren Sie mehr und buchen Sie eine Apollo-Demo auf unserer Website*](https://www.palantir.com/platforms/apollo/)*.*

* * *

*This post contains forward-looking statements within the meaning of Section 27A of the Securities Act of 1933, as amended, and Section 21E of the Securities Exchange Act of 1934, as amended. These statements may relate to, but are not limited to, expectations regarding the development and expected benefits of our software platform and solutions. Forward-looking statements are inherently subject to risks and uncertainties, some of which cannot be predicted or quantified. Forward-looking statements are based on information available at the time those statements are made and were based on current expectations as well as the beliefs and assumptions of management as of that time with respect to future events. These statements are subject to risks and uncertainties, many of which involve factors or circumstances that are beyond Palantir’s control. These risks and uncertainties include Palantir’s ability to meet the unique needs of its customers; the failure of its platforms and solutions to satisfy its customers or perform as desired; the frequency or severity of any software and implementation errors; its platforms’ reliability; and its customers’ ability to modify or terminate their contracts. Additional information regarding these and other risks and uncertainties is included in the filings Palantir makes with the Securities and Exchange Commission from time to time. Except as required by law, Palantir does not undertake any obligation to publicly update or revise any forward-looking statement, whether as a result of new information, future developments, or otherwise.*
