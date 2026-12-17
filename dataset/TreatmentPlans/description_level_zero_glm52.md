## Classes

- **Hospital** — has permissions for examination types, can apply for permissions, monitors treatment quality and divergence from plans.
- **Doctor** — prescribes examinations, poses diagnoses, defines actual treatments, affiliated to a hospital, can send patients to other hospitals.
- **Patient** — receives examinations, comes with a particular problem, visits a hospital.
- **Examination** — prescribed by a doctor for a patient, of exactly one type, may occur at another hospital.
- **ExaminationType** — e.g. cardiologic test, echography, radiology, scanner, NMR scan; not all types allowed for all hospitals.
- **Permission** — grants a hospital the right to execute a type of examination; a hospital can apply for it.
- **Problem** — a type of problem a patient presents; one treatment plan is defined per type.
- **TreatmentPlan** — defined per problem type, lists advised examination types, serves as basis for actual treatment.
- **Diagnosis** — posed by a doctor for a patient's identified problem.
- **ActualTreatment** — defined by a doctor based on a treatment plan, can deviate from it, consists of advised examinations and freely chosen medical actions.
- **MedicalAction** — freely chosen, part of an actual treatment.

## Relationships

- Doctor prescribes Examination for Patient (1 -> 0..*).
- Examination is of exactly one ExaminationType (1 -> 1).
- Hospital holds Permission for ExaminationType (1 -> 0..*), with not all types allowed for all hospitals.
- Hospital can apply for Permission (1 -> 0..*).
- TreatmentPlan is defined per Problem type (1 -> 1).
- TreatmentPlan lists advised ExaminationTypes (1 -> 0..*).
- Patient presents Problem (1 -> 0..*).
- Doctor poses Diagnosis for Patient's Problem (1 -> 0..*).
- Doctor is affiliated to Hospital (1 -> 1).
- Patient visits Hospital (1 -> 1).
- Doctor defines ActualTreatment based on TreatmentPlan (1 -> 0..*).
- ActualTreatment can deviate from TreatmentPlan (0..* -> 1).
- ActualTreatment consists of advised Examinations and freely chosen MedicalActions (1 -> 0..* each).
- Doctor can send Patient to another Hospital (0..* -> 0..1), qualifying condition: own hospital lacks permission for the desired examination.
- Hospital ensures Examinations are only performed according to Permissions (constraint).
- Hospital monitors divergence of ActualTreatments from advised TreatmentPlans (constraint).
