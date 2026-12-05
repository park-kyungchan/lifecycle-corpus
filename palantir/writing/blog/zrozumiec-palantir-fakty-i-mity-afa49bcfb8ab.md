---
title: "Zrozumieć Palantir: fakty i mity"
subtitle: "10 pytań dotyczących technologii, bezpieczeństwa danych, kontroli nad systemem oraz tego, kto podejmuje decyzje"
author: "Palantir"
source_url: "https://blog.palantir.com/zrozumieć-palantir-fakty-i-mity-afa49bcfb8ab"
publisher: "Palantir Blog (blog.palantir.com, Medium)"
kind: "blog"
date_published: "2026-11-24"
date_copied: "2026-12-05"
content_type: "medium rss content:encoded -> markdown"
raw_sha256: "e1a0272846c5730bd122825b91abd155ed0050821deae285a1e563bb17aad941"
raw_url: "https://blog.palantir.com/feed"
extractor: "tools/pages.py blog 3e62f1862444553a17857fd7c0545e6b8c928c605b67c3b5015aa6e30f27f729"
authenticity: "post of the Medium publication at blog.palantir.com, read from the publication's RSS feed"
use_restriction: "none"
notes: "The post's title, subtitle, author line and date as published, then its body; Medium's header, clap, follow, share, sign-in, related posts and footer left out; images by URL."
---
# Zrozumieć Palantir: fakty i mity

*10 pytań dotyczących technologii, bezpieczeństwa danych, kontroli nad systemem oraz tego, kto podejmuje decyzje*

Author: Palantir
Published: Tue, 24 Nov 2026 19:37:19 GMT

![](https://cdn-images-1.medium.com/max/1024/1*QKzRPPTRRGOCd0K9D6sBtA.png)

*(Scroll down for English translation below)*

***Czym właściwie zajmuje się Palantir? Czy firma ma dostęp do danych swoich klientów? Czy jej oprogramowanie może działać w środowiskach utrzymywanych przez klientów (on-premises)?***

Działalność Palantira rodzi wiele pytań — a także nieporozumień — dotyczących sposobu działania naszej technologii. Wiele z nich wynika z utożsamiania dostawcy oprogramowania z właścicielem danych albo z przekonania, że korzystanie z zaawansowanych narzędzi analitycznych oznacza oddanie kontroli nad informacjami.

Dlatego Palantir Polska zebrał dziesięć najczęściej zadawanych nam pytań o firmę i jej technologię. Poniżej przedstawiamy odpowiedzi.

### 1. Czym dokładnie zajmuje się Palantir i do czego służy jego oprogramowanie?

**Palantir Technologies to międzynarodowa firma technologiczna założona w 2003 roku w Dolinie Krzemowej.** Obecnie nasza siedziba główna znajduje się w Miami na Florydzie, a firma ma biura na całym świecie, m.in. w Warszawie, Tokio, Monachium, Paryżu i Londynie.

Mówiąc najprościej, Palantir tworzy oprogramowanie, które pomaga organizacjom z ponad 50 sektorów — od [obronności](https://blog.palantir.com/maven-smart-system-innovating-for-the-alliance-5ebc31709eea) i organów ścigania po [producentów samolotów](https://www.palantir.com/impact/airbus/), przedsiębiorstwa [energetyczne](https://www.palantir.com/offerings/energy/), sektor [ochrony zdrowia](https://www.palantir.com/uk/healthcare/) i [organizacje humanitarne](https://www.palantir.com/impact/world-food-programme/) — łączyć, analizować i wykorzystywać własne dane, aby podejmować decyzje szybciej, trafniej i w sposób zapewniający większą rozliczalność.

Nasze platformy obejmują [Palantir AIP, Foundry, Gotham i Apollo](https://www.palantir.com/platforms/). Sercem architektury Palantira jest zaś Ontologia — system odwzorowujący złożone, wzajemnie powiązane procesy decyzyjne organizacji, a nie tylko jej dane.

Wyobraźmy sobie duże przedsiębiorstwo produkcyjne. Informacje o zamówieniach znajdują się w jednym systemie, o dostępności surowców — w drugim, o pracy fabryki — w trzecim, a o transporcie — w kolejnym. Chociaż firma dysponuje wszystkimi tymi danymi, uzyskanie pełnego obrazu sytuacji może być trudne i czasochłonne. Platformy Palantira specjalizują się w pomaganiu klientom w łączeniu informacji z różnych źródeł, zarządzaniu dostępem do nich, analizowaniu ich i wykorzystywaniu w codziennej działalności — od zarządu po linię produkcyjną. Dzięki temu organizacja może szybciej dostrzegać problemy, odpowiednio planować działania i podejmować decyzje na podstawie aktualnych informacji pochodzących z wielu źródeł, które często funkcjonują oddzielnie.

Palantir pomaga organizacjom uzyskiwać praktyczną wiedzę, którą można przełożyć na konkretne działania i optymalizację procesów przy zachowaniu najwyższych standardów ochrony prywatności i bezpieczeństwa.

### 2. Czy Palantir samodzielnie gromadzi, pozyskuje lub sprzedaje dane?

**Tworzymy oprogramowanie, które pomaga naszym klientom integrować i rozumieć ich własne dane. Nie jesteśmy firmą zajmującą się inwigilacją, która gromadzi dane i nimi handluje.** [Nie wykorzystujemy danych klientów do własnych celów](https://www.palantir.com/palantir-is-still-not-a-data-company/). Nie monetyzujemy ich, nie opracowujemy ani nie trenujemy na nich wspólnych modeli AI i przetwarzamy je wyłącznie zgodnie z poleceniami klientów. Ponadto nie opracowujemy ani nie udostępniamy klientom własnych modeli AI — nie jesteśmy ich producentem. Wynika to nie tylko z naszego modelu biznesowego, lecz także z przepisów prawa. W odniesieniu do danych klientów działamy jako „[podmiot przetwarzający](https://blog.palantir.com/palantir-is-not-a-data-company-palantir-explained-1-a6fcf8b3e4cb)”, a nie „administrator danych”.

### 3. Kto decyduje, jakie dane trafiają na platformę Palantira i kto może z nich korzystać?

Ochrona prywatności i bezpieczeństwo danych mają fundamentalne znaczenie dla Palantira i od początku są uwzględnione w architekturze naszego oprogramowania. **Każdy klient otrzymuje odrębną instancję naszego oprogramowania, nad którą sprawuje kontrolę. To klient** [**określa**](https://www.palantir.com/docs/foundry/security/overview)**, jakie dane są integrowane, kto może uzyskać do nich dostęp i w jaki sposób są wykorzystywane.**

Na przykład w instytucji publicznej pracownik odpowiedzialny za logistykę może mieć dostęp wyłącznie do informacji potrzebnych do realizacji powierzonych mu zadań, takich jak dostępność wyposażenia czy zapotrzebowanie na zaopatrzenie. Jego przełożony może natomiast dysponować szerszym dostępem do danych obejmujących cały dział, jednostkę lub centrum obsługi. Podobnie pracownicy innych działów widzą tylko informacje odpowiadające ich obowiązkom i dotychczasowym uprawnieniom. Platforma Palantira respektuje te różnice i nie przyznaje użytkownikom dostępu do danych, do których nie byli wcześniej upoważnieni. Mechanizmy kontroli dostępu zależnej od celu wykorzystania danych ([*purpose-based access controls*](https://www.palantir.com/purpose-based-access-controls/)) pozwalają klientom zarządzać dostępem i uprawnieniami. Klienci mogą w ten sam sposób określać i stosować ograniczenia dostępu do danych wobec modeli AI działających w ramach platformy.

Samo wdrożenie naszego oprogramowania nie nadaje organizacji żadnych nowych uprawnień prawnych do pozyskiwania lub wykorzystywania danych. Pozwala natomiast lepiej zarządzać istniejącymi źródłami informacji zgodnie z obowiązującymi przepisami i procedurami.

### 4. Czy Palantir i jego pracownicy mają dostęp do danych klientów?

**Palantir nie może samodzielnie uzyskać dostępu do danych klientów bez ich zgody i współdziałania.** Zapobiegają temu mechanizmy kontroli dostępu, szyfrowania i rejestrowania operacji na potrzeby audytu, a w wielu przypadkach również instalacja *on-premises* (wyjaśniona poniżej).

Klienci zawsze zachowują pełną własność i kontrolę nad swoimi danymi, chyba że sami postanowią inaczej na potrzeby określonych przez siebie celów. W pewnych okolicznościach mogą zdecydować o przyznaniu inżynierom Palantira ograniczonego dostępu, aby wesprzeć uruchomienie, konfigurację lub utrzymanie systemu. Taki dostęp podlega ścisłej kontroli klienta, jest ograniczony czasowo oraz służy wyłącznie realizacji jego wyraźnych instrukcji. Klient zachowuje pełną kontrolę nad uprawnieniami i może je w dowolnym momencie odebrać. Po zakończeniu projektu dostęp jest usuwany.

Oprogramowanie wdrożone w modelu *on-premises* działa na infrastrukturze należącej do klienta i przez cały okres użytkowania pozostaje pod jego pełną i wyłączną kontrolą. Oznacza to, że dane są przechowywane i przetwarzane w środowisku fizycznie zarządzanym przez klienta. Palantir nie przechowuje tych danych, nie posiada kluczy szyfrujących i nie może zdalnie uzyskać dostępu do systemu, zgodnie z politykami i procedurami bezpieczeństwa klienta. Nie może też z własnej inicjatywy przeglądać, pobierać ani eksportować informacji.

Wyłącznie klient decyduje, kto może uzyskać dostęp do systemu i zawartych w nim danych — jako administrator tworzy konta użytkowników i określa przypisane im uprawnienia. Codzienna obsługa i administracja, integrowanie nowych źródeł danych oraz tworzenie własnych procesów i aplikacji w ramach platformy nie wymagają stałego udziału inżynierów Palantira. Samo dostarczenie oprogramowania nie oznacza dostępu do przetwarzanych za jego pomocą danych.

### 5. Czy amerykańskie władze mogą uzyskać dostęp do danych klientów Palantira na podstawie ustawy CLOUD Act?

**Nie.** **Palantir i platforma Palantira znajdują się poza zakresem stosowania amerykańskiej ustawy CLOUD Act.** Jako dostawca oprogramowania dla przedsiębiorstw Palantir nie jest dostawcą usług łączności elektronicznej ani zdalnych usług obliczeniowych, a więc nie należy do kategorii usługodawców objętych tą ustawą. W związku z tym Palantir nigdy nie otrzymał żądania ujawnienia danych na podstawie CLOUD Act i nie spodziewa się otrzymania takich żądań w przyszłości.

Nasze oprogramowanie jest również zaprojektowane tak, aby nikt, w tym sam Palantir, nie mógł uzyskać dostępu do danych klienta bez jego polecenia i wyraźnej zgody. Palantir nie posiada kluczy szyfrujących kontrolowanych przez klientów ani możliwości zdalnego dostępu do ich systemów lub eksportowania danych.

### 6. Czy klient może zachować pełną kontrolę nad swoją infrastrukturą?

**Tak.** Umożliwia to wdrożenie oprogramowania Palantira w modelu *on-premises* — na infrastrukturze, nad którą klient sprawuje fizyczną kontrolę.

Klient decyduje, na jakiej infrastrukturze działa system, gdzie znajdują się serwery i dane, kto zarządza środowiskiem oraz jakie mechanizmy bezpieczeństwa są stosowane.

Oprogramowanie Palantira może również działać w sieciach całkowicie odizolowanych od internetu. Takie rozwiązania są szczególnie ważne dla na przykład wojska, czy także innych instytucji przetwarzających informacje szczególnie wrażliwe lub utrzymujących własne sieci teleinformatyczne.

### 7. Czy Palantir może zdalnie kontrolować, modyfikować lub wyłączyć system klienta?

Nasi klienci sami decydują, gdzie wdrożyć oprogramowanie: na czyich zasobach do przechowywania danych i mocy obliczeniowej oraz w czyich sieciach. Jeśli infrastruktura pozostaje pod ich kontrolą, nie ma możliwości zdalnego sterowania ani mechanizmu „*kill switch*” — **Palantir ani żaden zagraniczny rząd nie mają technicznej lub praktycznej możliwości zmodyfikowania bądź wyłączenia systemu.**

Codzienna eksploatacja oprogramowania Palantira również nie wymaga stałego udziału inżynierów firmy. Zespoły klienta mogą samodzielnie zarządzać użytkownikami, integrować nowe źródła danych, tworzyć analizy, rozwijać aplikacje i administrować środowiskiem. Wsparcie inżynierów Palantira może być wykorzystywane w uzgodnionym zakresie, ale nie jest niezbędnym warunkiem wykonywania tych czynności.

Oprogramowanie nie przestaje automatycznie działać bez wiedzy klienta. Warunki licencji określają indywidualne umowy zawierane z naszymi klientami.

### 8. Czy klient może sprawdzić, jak działa oprogramowanie Palantira i kto korzystał z danych?

**Tak.** Możliwość monitorowania i audytowania jest jedną z podstawowych zasad technologii Palantira, ponieważ system nie został zaprojektowany jako „czarna skrzynka” — jego działanie jest przejrzyste dla klienta.

Oprogramowanie rejestruje wszystkie działania użytkowników. Upoważnione osoby mogą dzięki temu sprawdzić, kto uzyskał dostęp do określonych informacji, kiedy to nastąpiło i co z nimi zrobił. Platforma umożliwia również prześledzenie pochodzenia danych i sposobu ich przetwarzania. Klienci mogą zatem ustalić, z jakich źródeł pochodziły informacje wykorzystane w analizie, jakie operacje doprowadziły do określonego wyniku oraz czy dane są aktualne.

Jest to szczególnie ważne przy korzystaniu ze sztucznej inteligencji, ponieważ pozwala klientom zrozumieć, w jaki sposób powstają wyniki generowane przez AI, zweryfikować informacje stanowiące ich podstawę i sprawować odpowiedni nadzór nad procesami wykorzystującymi AI. Palantir udostępnia mechanizmy [testowania modeli](https://blog.palantir.com/from-prototype-to-production-engineering-responsible-ai-3-ea18818cd222), analizowania sposobu ich działania oraz przeglądania danych użytych do wygenerowania określonej odpowiedzi lub rekomendacji. Umożliwia to kontrolę nad danymi, procesami i działaniami wykonywanymi w systemie.

Celem jest wyposażenie użytkowników w narzędzia umożliwiające weryfikację wyników generowanych przez AI, a nie wymaganie od nich bezkrytycznego przyjmowania odpowiedzi lub rekomendacji w zastosowaniach, w których uznaje się weryfikację przez człowieka za konieczną.

### 9. Czy sztuczna inteligencja w systemach Palantira samodzielnie podejmuje decyzje?

**Sztuczna inteligencja wspiera podejmowanie decyzji, ale nie zastępuje odpowiedzialności człowieka.** AI działając w platformie Palantira może pomagać analizować informacje, a w niektórych przypadkach również przedstawiać rekomendacje i automatyzować określone zadania zgodnie z zasadami ustalonymi przez klienta. W zastosowaniach wojskowych decyzje o tym, czy i w jaki sposób działać na podstawie analiz wspieranych przez system, pozostają po stronie klienta. W przemyśle i logistyce AI może analizować dane operacyjne i proponować sposoby zwiększenia efektywności. Tam, gdzie wymagana jest weryfikacja przez człowieka, decyzje o wykorzystaniu takich rekomendacji podejmują upoważnieni użytkownicy zgodnie z procedurami danej organizacji.

Platforma Palantira umożliwia organizacjom wykorzystywanie modeli AI do analizy dużych ilości informacji, identyfikowania wzorców i powiązań, wykrywania anomalii, generowania rekomendacji oraz automatyzowania wybranych zadań. Co istotne, dzięki Ontologii Palantir łączy zastosowania AI z danymi, procesami operacyjnymi i regułami biznesowymi danej organizacji. Pozwala to osadzić wyniki działania AI w rzeczywistym kontekście i pomaga ograniczać ryzyka, takie jak halucynacje czy niewiarygodne wyniki. Platforma zapewnia także narzędzia do testowania, oceny i walidacji modeli AI w kontekście ich planowanego zastosowania. Dzięki temu organizacje mogą oceniać skuteczność modeli, identyfikować potencjalne zagrożenia, takie jak stronniczość i błędy, oraz weryfikować, czy zastosowania AI spełniają konkretne wymagania operacyjne, zamiast polegać wyłącznie na ogólnych benchmarkach.

Na przykład w przedsiębiorstwie produkcyjnym AI może wykryć ryzyko opóźnień dostaw i zaproponować zmianę harmonogramu. W siłach zbrojnych może pomóc przeanalizować informacje z wielu źródeł i przedstawić możliwe warianty działania. Nie oznacza to jednak, że każda rekomendacja systemu automatycznie staje się decyzją — ostatecznie podejmuje ją człowiek.

W zastosowaniach wojskowych wymagających decyzji o konkretnych działaniach operacyjnych odpowiedzialność spoczywa na uprawnionych osobach działających zgodnie z właściwymi procedurami i przepisami prawa. Co ważne, Palantir nie wymaga od klientów korzystania z jednego określonego modelu AI. Nasza platforma pozwala integrować różne modele, w tym rozwiązania własne klienta, modele komercyjne oraz modele open source. O wyborze modelu AI zawsze decyduje klient. Palantir nie trenuje modeli AI na danych klientów. Nie jest też dostawcą własnych dużych modeli językowych (LLM) ani innych modeli AI.

### 10. Czy korzystanie z Palantira oznacza uzależnienie od jednego dostawcy? Czy dane można przenieść do innego systemu?

**Oprogramowanie Palantira jest projektowane tak, aby współpracować z innymi systemami oraz umożliwiać klientowi eksport danych wtedy, gdy uzna to za stosowne.**

Uzależnienie od dostawcy, określane jako *vendor lock-in*, występuje wtedy, gdy organizacji trudno zrezygnować z danego rozwiązania, na przykład dlatego, że nie może przenieść danych lub korzystać z technologii innego dostawcy.

Platforma Palantira wykorzystuje powszechnie stosowane formaty danych i standardowe interfejsy API, które pozwalają na integrację z innymi rozwiązaniami. Klienci mogą eksportować swoje dane w powszechnie używanych formatach zarówno podczas korzystania z systemu, jak i po zakończeniu współpracy. Mogą również tworzyć własne aplikacje, procesy i integracje w obrębie platformy Palantira i poza nią, wykorzystując dane odwzorowane w Ontologii, bez stałego wsparcia inżynierów Palantira. Co istotne, klienci mogą samodzielnie eksportować nie tylko dane, ale również metadane i kod logiki biznesowej.

Nie oznacza to, że zmiana zaawansowanego systemu informatycznego zawsze będzie prosta lub bezkosztowa. Przeniesienie danych to jedno, natomiast odtworzenie wszystkich aplikacji, procesów i funkcji w środowisku innego dostawcy może wymagać dodatkowej pracy. Klienci zachowują natomiast kontrolę nad swoimi danymi i logiką integracji oraz mogą samodzielnie przenosić je do innych rozwiązań i dalej z nich korzystać.

Klienci powinni wybierać technologię odpowiadającą ich potrzebom, a nie pozostawać przy określonym dostawcy z powodu technicznych trudności związanych ze zmianą. Palantir dąży do ułatwiania przenoszenia danych do innych systemów wybranych przez klienta.

Mamy nadzieję, że te odpowiedzi pomagają wyjaśnić, jak działa technologia Palantira, w jaki sposób nasi klienci zachowują kontrolę nad danymi oraz jak nasze platformy wspierają organizacje w rozwiązywaniu złożonych problemów.

Wierzymy, że otwarta, oparta na faktach dyskusja o technologii, bezpieczeństwie danych i sztucznej inteligencji jest niezbędna. Zachęcamy do zadawania pytań i chętnie udzielimy dodatkowych informacji.

W razie dalszych pytań prosimy o kontakt pod adresem [media@palantir.com](mailto:media@palantir.com). Więcej informacji o produktach Palantira można znaleźć na stronie [www.palantir.com](http://www.palantir.com/).

![](https://cdn-images-1.medium.com/max/1024/1*JE2IOqzqgbpDu4nNdN_LTA.png)

## Understanding Palantir: Facts vs. Myths

### 10 questions about technology, data security, system control, and who makes the decisions

*What does Palantir actually do? Does the company have access to its customers’ data? Can its software run in customer hosted (on premise) environments?*

Palantir’s work raises many questions — and misconceptions — about how our technology works. Many of them stem from conflating the software vendor with the owner of the data, or from the belief that using advanced analytical tools means handing over control of your information.

That’s why Palantir Poland has compiled ten of the most frequently asked questions we’ve received about our company and our technology, and answers them below.

### 1. What exactly does Palantir do, and what is its software used for?

**Palantir Technologies is an international technology company founded in 2003 in Silicon Valley.** Today, our headquarters is located in Miami, Floria, and Palantir has offices around the world, including Warsaw, Tokyo, Munich, Paris, and London.

Put simply, Palantir builds software that helps organisations across more than 50 sectors — from [defence](https://blog.palantir.com/maven-smart-system-innovating-for-the-alliance-5ebc31709eea) and law enforcement to [aircraft manufacturing](https://www.palantir.com/impact/airbus/), [energy companies](https://www.palantir.com/offerings/energy/), [healthcare providers](https://www.palantir.com/uk/healthcare/), and [humanitarian organisations](https://www.palantir.com/impact/world-food-programme/) — connect, analyse, and use their data to make faster, better, and more accountable decisions.

Our software platforms include [Palantir AIP, Foundry, Gotham, and Apollo](https://www.palantir.com/platforms/). At the heart of Palantir’s architecture is the Ontology — a system that represents the complex, interconnected decisions of an enterprise, not simply its data.

Imagine a large manufacturing company. Information about orders sits in one system, raw material availability in another, factory operations in a third, and transport in yet another. Although the company holds all of this data, getting a complete picture of the situation can be difficult and time-consuming. Palantir platforms specialize in helping customers connect information from different sources, govern its access, analyse it, and use it in their day-to-day work — from the boardroom to the production line. The organisation can then spot problems faster, plan accordingly, and make decisions based on up-to-date information drawn from many data sources that are often siloed.

Palantir helps organisations generate actionable insights that can be translated into concrete actions and optimise operations while upholding the highest standards of privacy and security.

### 2. Does Palantir itself collect, acquire, or sell data?

**We build software that helps our customers integrate and understand their own data. We are not a surveillance company that collects and trades data.** [We do not use customer data for our purposes.](https://www.palantir.com/palantir-is-still-not-a-data-company/) We do not monetise it, develop or train shared AI models on it, and process it solely in accordance with our customers’ instructions. Furthermore, we do not develop or provide our own AI models to customers — we are not a model provider. This stems not only from our business model but also from legal requirements. With regard to customer data, we act as a “[data processor](https://blog.palantir.com/palantir-is-not-a-data-company-palantir-explained-1-a6fcf8b3e4cb),” not a “data controller.”

### 3. Who decides what data is uploaded to the Palantir platform, and who can use it?

Privacy and data security are of fundamental importance to Palantir and have been built into the software’s architecture from the start. Each Palantir customer gets a unique instance of our software, over which they have control. [It is the customer who defines which data is integrated, who can access it, and how it is used.](https://www.palantir.com/docs/foundry/security/overview)

For example, in a public institution, an employee responsible for logistics may have access only to information relevant to their assigned tasks, such as equipment availability or supply requests. Their supervisor, however, may have broader access to data covering the entire department, unit, or service centre. Similarly, employees in other departments see only information relevant to their responsibilities and existing access rights. The Palantir platform respects these distinctions and does not grant users access to data they are not already authorised to view. P[urpose-based access controls](https://www.palantir.com/purpose-based-access-controls/) allow customers to manage data access and permissions. Customers can similarly define and apply data access restrictions to AI models within the platform.

The mere deployment of the software does not grant an organisation any new legal authority to collect or use data. Rather, the Palantir platform enables them to better manage and govern their information sources in accordance with applicable laws and policies.

### 4. Do Palantir and its employees have access to client data?

**Palantir cannot independently access customer data without the customer’s authorisation and cooperation.** This is prevented by access control mechanisms, encryption, and audit logging, as well as, in many cases, on-premises deployment (explained below).

Customers always retain full ownership and control over their data, unless otherwise they themselves decide otherwise for purposes they specify. In certain circumstances, customers may decide to grant Palantir engineers limited access to support the setup, configuration, or maintenance of the system. Such access is strictly controlled by the customer, limited in both time and purpose, and granted solely to carry out the customer’s explicit instructions. The customer retains full control over access permissions and can revoke them at any time. Upon completion of the project, access is revoked.

Software deployed on premises runs on infrastructure owned by the customer and remains under the customer’s full and exclusive control for the entire time the software is in use. This means the data is stored and processed in an environment managed by the customer. Palantir does not store this data, does not hold the encryption keys, and cannot access the system remotely, in accordance with customer security policies and processes. Nor can Palantir browse, download, or export information on our own initiative.

Only the customer decides who can access the system and the data it contains — acting as the administrator who creates accounts in the system and defines the access rights attached to each. Day-to-day operation, administration, integration of new data sources, and the development of custom workflows and applications within the platform do not require the constant involvement of Palantir engineers. Supplying the software does not mean access to the data processed with it.

### **5. Can US authorities access Palantir’s customer data under the CLOUD Act?**

**No. Palantir and the Palantir platform fall outside the scope of the US CLOUD Act.** As an enterprise software provider, Palantir s not a provider of electronic communications services or remote computing services and therefore does not fall within the category of service providers covered by this law. Consequently, Palantir has never received a data disclosure request under the CLOUD Act and does not expect to receive such requests in the future.
Our software is also designed so that no one, including Palantir itself, can access customer data without the customer’s instruction and explicit consent. Palantir does not possess the encryption keys controlled by customers, nor does it have the ability to remotely access their systems or export data.

### 6. Does the customer retain full control over its infrastructure?

**Yes.** This control is made possible by the sovereign model of deploying Palantir’s software, in an on-premise setup over which the customer exercises physical control.

The customer decides what infrastructure the system runs on, where the servers and data are located, who manages the environment, and what security mechanisms are used.
Palantir’s software can also operate on “air-gapped” networks — networks that are completely isolated from the internet. Such solutions are particularly important for, for example, the military as well as other institutions that process highly sensitive information or maintain their own telecommunications networks.

### 7. Can Palantir remotely control, modify, or switch off a customer’s system?

Our customers decide for themselves where to deploy the software: on whose resources for data storage and computing power, and on whose networks. As long as the infrastructure remains under their control, there is no possibility of remote control or a “kill switch” mechanism — **neither Palantir nor any foreign government has the technical or practical ability to modify or shut down the system.**

The day-to-day operation of Palantir’s software also does not require the constant involvement of the company’s engineers. Customer teams can independently manage users, integrate new data sources, create analyses, develop applications, and administer the environment. Support from Palantir engineers may be utilised to the extent agreed upon, but it is not a prerequisite for performing these activities.

The software does not automatically stop running without the customer’s knowledge. The terms of the license are specified in individual agreements entered into with our customers.

### 8. Can the customer verify how Palantir software operates and who has accessed the data?

**Yes.** The ability to monitor and audit is one of the fundamental principles of Palantir’s technology, because the system has not been designed as a “black box” — its operation is transparent to the customer.

The software logs all actions performed by users. This means authorised individuals can check who accessed what information, when, and what was done with it. The platform also makes it possible to trace the origin of the data and how it has been processed. Customers can therefore check the sources of the information used in an analysis, the operations that led to a specific result, and whether the data is up to date.

This is particularly important when using artificial intelligence, as it allows customers to understand how AI-generated outputs are produced, verify the information underlying them, and maintain appropriate oversight of AI-driven processes. Palantir provides mechanisms for [testing models](https://blog.palantir.com/from-prototype-to-production-engineering-responsible-ai-3-ea18818cd222), examining how they operate, and reviewing the data used to generate a given answer or recommendation. This enables control over the data, processes, and actions carried out within the system.

The aim is to provide users with tools to verify AI-generated outputs, rather than requiring them to accept results or recommendations uncritically in applications where human validation is considered necessary.

### 9. Does artificial intelligence in Palantir systems make decisions on its own?

**Artificial intelligence supports decision-making but does not replace human responsibility.** AI operating within the Palantir platform can help analyse information and, even in some cases, provide recommendations and automate specific tasks in accordance with rules established by the customer. In military applications, decisions regarding whether and how to act based on system-assisted analysis remain with the customer. In industrial or logistics applications, AI can help analyse operational data and recommend ways to improve efficiency. Where human validation is required, decisions about whether to act on those recommendations remain with authorised users, in accordance with the organisation’s established procedures.

The Palantir platform enables organisations to use AI models to analyse large volumes of information, identify patterns and connections, detect anomalies, generate recommendations, and automate selected tasks. Importantly, through the Ontology, Palantir connects AI applications to an organisation’s own data, operational processes and business rules, grounding AI outputs in real-world context, and helping reduce risks such as hallucinations and unreliable results. The platform also provides tools for testing, evaluating, and validating AI models in the context of their intended use. This allows organisations to assess performance, identify potential risks such as bias and errors, and ensure that AI applications meet their specific operational requirements, rather than relying solely on generic benchmarks.

For example, in a manufacturing business, AI might flag a risk of delivery delays and suggest a change to the schedule. In the armed forces, it can help analyse information from multiple sources and present possible courses of action. That does not mean, however, that every recommendation produced by the system automatically becomes a decision — the decision is ultimately taken by a human.

In military applications requiring decisions about specific operational action, responsibility rests with authorised individuals acting in accordance with the relevant procedures and the law. Importantly, Palantir does not require customers to use any single AI model. Our platform allows for the integration of a range of models, including the customer’s own solutions, commercial models, and open-source models. The choice of AI model is always the customer’s. Palantir does not train AI models on customer data. Palantir is not a provider of its own large language models (LLMs) or other AI models.

### 10. Does using Palantir mean dependence on a single vendor? Can data be moved to another system?

Palantir’s software is designed to interoperate with other systems and to allow the customer to export data as and when it sees fit.

Dependence on a vendor — known as “vendor lock-in” — occurs when an organisation has difficulty moving away from a given solution, for instance, because it cannot transfer data or use another vendor’s technology.

The Palantir platform uses widely adopted data formats and standard APIs that enable integration with other solutions. Customers can export their data — for example in CSV, XML or JSON formats — both while using the system and after the engagement ends. They can also develop their own applications, processes, and integrations within and outside the Palantir platform, using data represented in the ontology, without ongoing support from Palantir engineers. Importantly, customers can export not only their data on their own, but also their metadata and business logic code.

This does not mean that migrating from an advanced IT system will always be simple or cost-free. Data migration is one thing, but recreating all the applications, processes, and functionality in another vendor’s environment may require additional work. However, customers retain control over their data and integration logic and can independently move them to other solutions to continue using them.

Customers should choose the technology that meets their needs, rather than staying with a specific provider because of the technical difficulties associated with switching. Palantir strives to make it easier to migrate data to other systems the customer chooses.

We hope these answers help clarify how Palantir’s technology works, how our customers retain control over their data, and how our platforms can support organisations in addressing complex challenges.

We believe that an open, fact-based discussion about technology, data security, and artificial intelligence is essential. We encourage you to ask questions, and we’d be happy to provide additional information.

If you have further inquiries, please contact us at [media@palantir.com](mailto:media@palantir.com). For more information about Palantir’s products, visit [www.palantir.com](http://www.palantir.com).
