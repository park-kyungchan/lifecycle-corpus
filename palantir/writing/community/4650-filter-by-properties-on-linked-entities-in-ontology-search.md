---
title: "Filter by properties on linked entities in Ontology Search"
source_url: "https://community.palantir.com/t/4650"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fc9fd28a2da90576d40b637ac37a6e9685297854bb41a7e8bde640980c402462"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Filter by properties on linked entities in Ontology Search

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-31T13:28:27.078Z updated=2025-07-31T13:28:27.078Z -->

I have an ontology search question.

How would you structure a query where you need to filter on a relationship between two ontology entities?  Something like:  Find all objects where their property X is less than the property of a linked object Y.

An example might be:  Find all patients who were less than 3 years old when they received diagnosis Y.  You would need to find the date of birth property on patients, do a search around to their diagnoses, and then find those patients who received a diagnosis less than X years before the chosen diagnosis.

Is there some clever way to do this in OSS?  Or would you need to collect the objects in memory and run this by hand?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-31T13:30:34.769Z updated=2025-07-31T13:31:05.316Z -->

Hey @user  ![:waving_hand:](https://emoji.discourse-cdn.com/apple/waving_hand.png?v=14)

I’d be happy to be proven wrong here, but I believe that at least in TSV1 Funcs you have to load one of the ObjectSets into memory. I guess the same applies for TSV2 and Python funcs using the OSDK.

I guess in your example, patients would be the smaller ObjectSet as we expect more than 1 diagnosis per patient?

Drafted this example for TSV1 Functions: (may have syntax errors, i didn’t check it)

```
const patients: ObjectSet<Patient> = ... // props: patientId (pk), dateOfBirth
const diagnoses: ObjectSet<Diagnosis> = ... // props: diagnosisId (pk), patiendId (fk), dateOfDiagnosis

const patientDateOfBirthsById: { [patientId: string]: LocalDate} = patients.all() // this is the expensive bit
.reduce(
    (result, patient) => ({
        ...result,
        [patient.patientId]: patient.dateOfBirth,
    }),
    {} as { [patientId: string]: LocalDate}
)

const patientsDiagnosedWithYBeforeAgeOf3 = diagnoses
    .filter(diagnosis => diagnosis.name.exactMatch("Y"))
    .filter(diagnosis => 
        diagnosis.dateOfDiagnosis.lte(
            patientDoBsById[diagnosis.patientId].plusYears(3)
        )
    )
    .searchAroundPatients();

```
