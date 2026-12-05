---
title: "Ein Tag im Leben eines Palantir Deployment Strategists"
subtitle: "not shown on the page"
author: "Palantir"
source_url: "https://blog.palantir.com/ein-tag-im-leben-eines-palantir-deployment-strategists-2be9703ec69f"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2022-06-09"
date_copied: "2026-12-05"
content_type: "medium article html -> markdown"
raw_sha256: "cfaa713a7ce5ea67c2724ef3d3b190be4febd0a69a5d80c84267fe7a1ff3a560"
raw_url: "https://web.archive.org/web/20251116084142id_/https://blog.palantir.com/ein-tag-im-leben-eines-palantir-deployment-strategists-2be9703ec69f?gi=99c20f67912c"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from a Wayback Machine snapshot of the post's URL"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Ein Tag im Leben eines Palantir Deployment Strategists

Author: Palantir
Published: Jun 9, 2022

![](https://miro.medium.com/v2/resize:fit:1400/1*IpmyYe9eGQZUh84OpxoE_w.png)

*(An English-language version of this post can be read* [*here*](https://blog.palantir.com/a-day-in-the-life-of-a-palantir-deployment-strategist-951cb59a5a96)*.)*

Eine der interessantesten, wenn auch potenziell verwirrendsten, Rollen bei Palantir ist die des Deployment Strategists, intern als “Echo” bezeichnet.

Bei Palantir helfen wir Unternehmen, ihre Daten besser zu nutzen, um ein tiefes Verständnis für ihr Geschäft zu erlangen und einen digitalen Zwilling ihrer Abläufe aufzubauen. Wir entwerfen, konfigurieren und implementieren innovative Arbeitsabläufe und Anwendungen in enger Zusammenarbeit mit unseren Kunden, um deren schwierigste Probleme zu lösen.

In einem typischen Kundenprojekt findet man sowohl Deployment Strategists als auch Forward-Deployed Engineers (allgemein als “Deltas” bezeichnet). Theoretisch haben Echos ihren Hintergrund eher im Produktmanagement und Deltas im Bereich Engineering, aber in der Realität beinhalten beide Rollen eine Mischung aus Produktmanagement, Software Engineering und Strategie, und die Grenzen sind im Allgemeinen fließend. In diesem Beitrag befassen wir uns mit der einzigartigen Rolle des Deployment Strategists.

Die Palette der Deployment Strategists reicht von Palantirians, die den ganzen Tag programmieren und nur selten mit Kunden sprechen, bis hin zu Palantirians, die nie mit Code in Berührung kommen, dafür dann mehrere Projekte intern und extern gleichzeitig koordinieren und betreuen. Mit anderen Worten, es ist ein ziemlich breites Spektrum, und kein Deployment Strategist ist wie der oder die Andere. In einer eher traditionellen Projektumgebung konzentrieren sich Deployment Strategists auf Aufgaben wie:

- Verstehen der Arbeitsabläufe des Kunden und Herausfinden, wo Palantir-Software den größten Impact haben kann
- Entwerfen und Implementieren von benutzerorientierten Arbeitsabläufen und Anwendungen, um Probleme oder Lücken in bestehenden Systemen zu schließen
- Schnelles Iterieren mit den Nutzenden, um sicherzustellen, dass die Lösung ihren geschäftlichen Anforderungen gerecht wird und in ihre Arbeitsabläufe passt
- Implementierung und Skalierung der entwickelten Lösungen
- Pflege und weiterer Ausbau von Kundenbeziehungen
- Internes und externes Projektmanagement (z.B. mit Hinblick auf Ressourcen, Leistung, Zeitablauf,…)
- Vertretung von Palantir in der Führungsebene des Kunden
- Diese Liste geht noch weiter…

## Persönliche Einblicke

Bei so vielen Prioritäten fragt man sich vielleicht: Wie sieht ein Tag im Leben unserer Deployment Strategists aus? Glücklicherweise gibt es nur wenige langweilige Momente, denn die Aufgaben sind sehr abwechslungsreich. Im folgenden geben uns drei Deployment Strategists, die bei Palantir in Deutschland arbeiten, einen kurzen Einblick.

## Der Alltag als Pilotprojekt-Leiterin

Ich persönlich arbeite derzeit an einem Pilotprojekt für ein großes Drogerieunternehmen in den USA, obwohl ich in Deutschland wohne. Wir arbeiten gemeinsam mit dem Kunden an der Entwicklung verschiedener Arbeitsabläufe, die darauf abzielen, einen besseren Einblick in das bestehende Geschäft zu schaffen und bestimmte Prozesse zu automatisieren. Das Ziel ist, den Beschäftigten die Zeit, Informationsgrundlage und das Vertrauen zu verschaffen, sich auf die Herausforderungen konzentrieren zu können, die tatsächlich auch menschliche Expertise erfordern.

Im Folgenden teile ich einige persönliche Einblicke in einen typischen Tag für mich und zwei meiner Kollegen. Einer von ihnen leitet ein etablierteres Projekt und entwickelt sich zu einem Branchenexperten in diesem Bereich, während die andere an der Schnittstelle zwischen eingebetteten und internen Entwicklungsteams arbeitet und die Lücke zwischen dem, was unsere Produkte bereits können, und dem, was im Feld benötigt wird, schließt. Und ja, wir haben alle die gleiche Berufsbezeichnung!

*09:00 Uhr — Ich bereite mich auf den Tag vor: Ich rekapituliere die allgemeinen Ziele meines Projekts, die Wünsche und Bedürfnisse des Kunden und den aktuellen Stand der Dinge und priorisiere die To-Dos des Tages für mein Team (dies geschieht häufig beim Joggen und/oder bei einer starken Tasse Kaffee)*
*10:00 Uhr — Tägliches Stand-up: Ich möchte sicherstellen, dass alle auf derselben Seite stehen, wissen, woran sie arbeiten und warum, und dass es keine Stolpersteine gibt*
*10:15 Uhr — Fortsetzung der Arbeit an einer Datenpipeline zur Integration des ERP-Kunden-Systems in eine Anwendung, die automatisch Unstimmigkeiten bei Sendungen auflöst*
*12:30 Uhr — Mittagessen — je nach Standort geht es in die Kantine, nach draußen oder wir lassen uns Essen ins Büro liefern, um uns über unsere jeweiligen Kundenprojekte auszutauschen (die Bandbreite der Arbeit ist groß und es gibt oft interessante Synergien)*
*13:30 Uhr — Iteration mit dem Kunden, um die morgendlichen Fortschritte zu zeigen. Ich erfahre mehr über momentane Herausforderungen, bekomme Feedback und rege das Experimentieren mit neuen Funktionen an, von denen kundenseitig bisher angenommen wurde, dass sie “noch nicht möglich” seien*
*14:30 Uhr — Ein sogenannter “Random Sync,” also ein zufällig generierter Termin mit jemandem bei Palantir, um sicherzustellen, dass ich immer neue Leute treffe, die an ähnlichen oder auch völlig anderen Dingen arbeiten als ich*
*14:50 Uhr — Ich arbeite an etwas, das mich außerhalb meiner Projektwelt begeistert (derzeit zum Beispiel Foundry for Builders, Palantirs Angebot für Start-ups, weil ich es inspirierend finde, zu sehen, was unsere Software in den Händen von Gründerinnen und Gründern bewirken kann)*
*17:30 Uhr — Vorbereitung von Materialien für eine bevorstehende Projektpräsentation an leitende Kundenkontakte in der Interessenvertretung, Festlegung einer internen Generalprobe und ein schnelles Update zum Stand der Dinge über Slack an Palantirians, die zwar am selben Projekt, aber am anderen Ende der Welt arbeiten und daher gerade erst aufwachen*

## Der Alltag als Enterprise Projekt-Leiter

*08:00 Uhr — Frühstück über Emails*
*09:00 Uhr — Ausarbeitung von Materialien für eine Best-Practice-Sitzung mit dem digitalen Büro eines unserer wichtigsten Kunden. Es geht darum, Organisationsstrukturen aufzubauen, die die Eigenverantwortung für die Wertschöpfung in Foundry erhöhen*
*10:00 Uhr — Teilnahme an einem Pre-Sales-Meeting mit einer Branchendirektorin, bei der wir die Angebote von Palantir vorstellen und eine mögliche Partnerschaft besprechen*
*11:00 Uhr — Meeting mit einem meiner technischen Teammitglieder; Besprechung der letzten Wochen, der Wachstumskurve und der Pläne fürs Wochenende*
*11:30 Uhr — Treffen mit unserem Leiter des kaufmännischen Bereichs, um ein Partnerschaftsangebot mit einem großen Versorgungsunternehmen zu besprechen*
*12:15 Uhr — Mittagessen mit einer meiner Mentees, die gerade bei Palantir angefangen hat. Wir sprechen darüber, wie man sich im Unternehmen zurechtfindet, und ich bringe sie mit einem Kollegen aus dem Londoner Büro auf einen Kaffee zusammen*
*13:00 Uhr — Debrief des Pre-Sales Meetings, Festlegung von Next Steps und Aufstellung eines Projektplans*
*14:00 Uhr — Wöchentliche Teambesprechung: Reflexion der vergangenen Woche und Planung der kommenden Woche*
*15:00 Uhr — Schreiben einer 1-seitigen These, um eine Funktion zu begründen, die seitens der Produktentwicklung in das Kernprodukt integriert werden soll*
*17:00 Uhr — Erstellung von Marketingmaterial mit einem der Workstream Leads in meinem Team, um die Akzeptanz von Foundry zu erhöhen*

## Der Alltag als Echo für interne Projekte

*10:00 Uhr — Ankunft im Büro und Frühstück*
*10:30 Uhr — E-Mails/Slack abrufen und Pull Requests (PRs) prüfen, die über Nacht eingegangen sind*
*11:30 Uhr — Arbeitssitzung zur Vorbereitung eines Führungstreffens zu einer neuen Projektinitiative*
*13:00 Uhr — Ein sogenanntes “Learning Lunch”: Essen bestellen und mit meinen Kollegen zusammensitzen, während wir uns auf die Q1 Foundry Roadshow für dieses Jahr einstimmen*
*13:30 Uhr — Arbeiten an meinem Code, um Foundry Funktionen zu schreiben, die im Kernprodukt noch nicht vorhanden sind, aber vielen Projektteams im gesamten Unternehmen helfen werden*
*15:30 Uhr — Slack-Nachricht an den Modeling Tech Lead. Eine Nachricht, die mit “Hey, kurze Frage…” anfängt, mich dann aber unweigerlich spontan in einen ausführlicheren Lernaustausch stürzt*
*16:00 Uhr — Joggen im Englischen Garten*
*17:00 Uhr — Treffen mit einem US-Verkaufsteam, um potenzielle Anwendungsfälle für Foundry zur Verbesserung der Verkaufsprozesse zu identifizieren*
*17:30 Uhr — Treffen mit einem Kundenteam, um Ratschläge zu einem bestimmten Anwendungsfall zu geben*
*18:30 Uhr — Tägliche Teambesprechung*
*18:45 Uhr — Überarbeitung des Sensordaten-Pull-Designs mit einer ausgewählten Anzahl von kundenorientierten Teams und dem Haupt-Produktteam*

## Warum diese Rolle

Deployment Strategist, oder Echo, zu sein, ist wie die Rolle eines Regenbogens zu übernehmen. Was mich an dieser Position fasziniert, ist die Tatsache, dass man daraus fast alles machen kann, was man will.

Als ich nach dem Studium auf der Suche nach einem Job war, war ein wichtiges Kriterium, dass ich immer noch in der Lage sein würde, neue Dinge zu lernen, die mich wirklich interessieren, und in Bereichen zu wachsen, die ich für wichtig halte. Ich wollte meine Programmierkenntnisse verbessern, auch wenn ich nicht sehr technisch war, und ich nahm mir vor, immer weiter zu lernen, bis ich mit meinen Kenntnissen einigermaßen zufrieden war. Ich wusste auch, dass ich meine Fähigkeiten im Projektmanagement verbessern wollte um den Impact meiner Arbeit zu maximieren. Palantir hat das Erreichen dieser Ziele aktiv gefördert, auch wenn es aus Sicht des Unternehmens sinnvoller gewesen wäre, sich auf meine Stärken zu konzentrieren und mich weit weg von den Code-Repositories zu halten.

So wichtig es für mich war, diese Fähigkeiten zu entwickeln, so sehr genieße ich es auch, selbst Hand anzulegen und sinnvolle Produkte zu entwickeln, die andere nützlich finden. Die Arbeit an Palantir Foundry hat mir die Möglichkeit gegeben, Dinge von Grund auf neu zu entwickeln, und Foundry macht es einfach, iterativ zu arbeiten und Lösungen schnell auf- und abzubauen und anzupassen. Als Echo habe ich einen greifbaren Output — ich entwerfe und implementiere tatsächlich Anwendungen, die die Arbeit der Kunden einfacher und effizienter machen — und ich arbeite Seite an Seite mit den zukünftig Nutzenden, anstatt in einer Blackbox. Als Projektleiterin und Mentorin bin ich auch dafür verantwortlich, die persönliche und berufliche Entwicklung meiner Teammitglieder zu beobachten und zu unterstützen, eine Aufgabe, die mir auch selbst immer unglaublich viel zurückgibt und lehrt. Da ich es persönlich auch mag regelmäßig die Perspektive zu wechseln, habe ich an einer Reihe von 4–12-wöchigen Pilotprojekten gearbeitet, um neue Branchen kennenzulernen und viele Palantirians aus der ganzen Welt zu treffen. Aber es gibt auch viele Echos, die lange an einem Projekt festhalten und immer tiefer in ein Thema eintauchen, genauso wie langfristig Kundenbeziehungen aufzubauen und zu pflegen.

## Warum Palantir

Daten können sowohl Segen als auch ein Fluch sein — sie können unschätzbare Erkenntnisse liefern, wenn man weiß, wie man sie nutzt. Wenn ich über die Welt der Daten lese, finde ich es erschreckend, wie oft Daten missbraucht werden und wie wenig die Menschen Entscheidungen hinterfragen, die “durch Daten gestützt” sind. Ich finde es wichtig, privaten und öffentlichen Organisationen dabei zu helfen, ihre Daten auf logische, ethische, effiziente und transparente Weise zu nutzen. Das entspricht auch meinen persönlichen Überzeugungen- und genau das ist es, woran ich als Deployment Strategist arbeiten darf.

Von außen betrachtet ist es sicherlich oft noch schwierig zu verstehen, was Palantir eigentlich macht. Aber intern arbeitet Palantir wie ein hierarchiefreies Unternehmen, in dem die beste Idee gewinnt, unabhängig von Titel oder Betriebszugehörigkeit. Die Firma ist immer noch klein genug, um es Beschäftigten zu ermöglichen, früh viel Verantwortung zu übernehmen. Manchmal zugegebenermaßen auch ressourcenbedingt, da wir nie genug Beschäftige haben, um all die spannenden Aufgaben zu bewältigen, die uns bei Palantir zuteil werden. Man trägt ständig mehrere verschiedene Hüte — in der Regel ist man sowohl für die Leitung eines Projekts als auch für die Entwicklung eines Produkts verantwortlich und sorgt gleichzeitig dafür, dass alles Gelernte in die Software von Palantir zurückfließt. Man kann hier jeden um Unterstützung, Kontext oder Beispiele bitten, so dass man nicht ständig das Rad alleine und neu erfinden muss. Palantir ist gut darin, erfahrene Führungs- und Mentorrollen für neu dazugestoßene Palantirians zu finden, die dabei helfen, sich in diesem zugegebenermaßen unkonventionellen Unternehmen zurechtzufinden und sich beruflich so weiterzuentwickeln, wie sie es möchten.

## Der herausforderndste Aspekt der Arbeit bei Palantir

So verlockend “keine Hierarchie” im ersten Moment auch klingt, es geht mit einem außergewöhnlich hohen Maß an Autonomie und Verantwortung einher. Häufig muss man in einem unklaren Umfeld selbstbewusst Entscheidungen treffen und den Kurs für eine unbekannte Zukunft bestimmen. Die Chancen stehen gut, dass man selbst mehr Kontext hat als alle anderen, auch wenn man es in dem Moment vielleicht nicht so empfindet. Ständig unter diesen Umständen zu arbeiten kann mental anstrengend sein. Dadurch lernt man natürlich langfristig sehr gut mit Ambiguität umzugehen, aber das macht es im ersten Moment nicht einfacher. Die flache Hierarchie von Palantir garantiert auf jeden Fall eine steile Lernkurve.

## Mein Rat für jemanden, der die Rolle des Deployment Strategists in Betracht zieht

Es gibt keine festgelegten Wege zu dieser Rolle, keine typischen Studiengänge oder Branchen, in denen Deployment Strategists “immer” arbeiten. Es gibt einfach kein festgelegtes und erprobtes Rezept, um in dieser Rolle erfolgreich zu sein. Dafür haben wir die Möglichkeit, sie immer wieder neu zu definieren und umzuschreiben. Je mehr Verantwortung ich übernehme, desto mehr bekomme ich auch zurück; je mehr Meinungen ich formuliere, desto mehr Leute hören mir zu. Ob man nun den ganzen Tag Code schreibt, Interviews führt, bestehende Kunden skaliert oder neue Kunden gewinnt, die Bühne gehört uns und wir sollten unsere Stärken und Schwächen auf unsere ganz eigene Art und Weise einsetzen.

So wie kein Tag in unserem Berufsleben gleich ist, ist auch kein Deployment Strategist wie die oder der Andere. Wir sind eine Gruppe von Menschen, die nicht in eine einzige Rollenbeschreibung passen. Wir gehen dorthin, wo wir am meisten gebraucht werden, und es juckt uns von Natur in den Fingern, wenn wir Probleme sehen. Wir sind die Ersten vor Ort und die Letzten, die gehen. Wir haben eine Get-Shit-Done-Mentalität, stellen den bestehenden Status Quo ständig in Frage und legen großen Wert auf eine praxisorientierte Umsetzung.

Deployment Strategists zeichnen sich durch Reflexionsfähigkeit, Eigeninitiative, technisches Verständnis und Einfühlungsvermögen aus. Wir wissen am besten, wo unsere Stärken und Schwächen liegen, und Palantir wird uns fragen, wie es als Unternehmen besser werden kann, anstatt uns in eine vorgefertigte Rolle zu zwingen. Wir sehen die Stolpersteine, die vor uns liegen, und tun alles, was nötig ist, um sie für uns und unser Team zu beseitigen, sei es, indem wir uns eine neue Programmiersprache beibringen oder indem wir hitzig mit unserer Führungsebene diskutieren. Es ist uns wirklich wichtig, die Bedürfnisse derjenigen zu verstehen, die Palantir Plattformen nutzen. Kurz gesagt, als Deployment Strategist bei Palantir ist es unsere Aufgabe, schwierige Situationen zu meistern und unkonventionelle Lösungen für datenbasierte Herausforderungen zu finden, und zwar auf unsere eigene Art und Weise — denn wir wissen am besten, wo wir individuell und als Team am meisten gebraucht werden.
