## Classes

- Hospital — its doctors, patient visits, examination-type permissions, permission applications, treatment-quality improvement/monitor goals, information registration.
- Doctor — its affiliation, examination prescription, diagnosis author role, actual-treatment definition, patient referral to another hospital.
- Patient — its visit, particular problem, diagnosis, prescribed examinations, actual treatment.
- Problem — its particular patient issue, diagnosis target, type.
- ProblemType — its treatment-plan basis role.
- Diagnosis — its posed result, patient problem, doctor author, visited-hospital context.
- TreatmentPlan — its standard-plan role per problem type, advised examination types.
- ActualTreatment — its patient-specific treatment, existing-plan basis, possible standard-plan deviation, advised examinations, freely chosen medical actions.
- Examination — its single act, patient target, prescription, performance hospital, exactly one type, permission-controlled performance.
- ExaminationType — its examples: cardiologic test, echography, radiology, scanner, NMR scan; permission target; plan-advice target.
- MedicalAction — its freely chosen actual-treatment item role.
- Permission — its hospital authorization for a type, performance prerequisite.
- RegisteredInformation — its treatment, examination, permission, diagnosis, plan, referral content; permission-enforcement support, divergence-monitor support.

## Relationships

- Doctor — Examination, 1 -> 0..*, it prescribes them (for patients).
- Patient — Examination, 1 -> 0..*, it has them as prescribed items.
- Examination — ExaminationType, 0..* -> 1, it has exactly one type.
- Hospital — Permission, 1 -> 0..*, it has them for types (not all possible types allowed; no NMR-scan authorization for some; application possible).
- Permission — ExaminationType, 0..* -> 1, it authorizes one type.
- Hospital — Examination, 1 -> 0..*, it performs them only under its authorization for their type (visited one not mandatory; possible other one).
- Patient — Hospital, ? -> ?, it visits it (visit context).
- Doctor — Hospital, ? -> ?, it has affiliation to it (diagnosis author’s one = patient’s visited one).
- Patient — Problem, ? -> ?, it presents one particular issue at visit.
- Problem — ProblemType, 0..* -> 1, it has one type classification.
- ProblemType — TreatmentPlan, 1 -> 1, it has one standard plan.
- TreatmentPlan — ExaminationType, 1 -> 0..*, it lists advised types.
- Diagnosis — Doctor, 0..* -> 1, it has one author.
- Diagnosis — Patient, 0..* -> 1, it targets one patient.
- Diagnosis — Problem, 1 -> 1, it identifies one problem.
- Doctor — ActualTreatment, 1 -> 0..*, it defines them.
- ActualTreatment — Patient, 0..* -> 1, it is specific to one patient.
- ActualTreatment — Problem, 0..* -> 1, it targets one identified problem.
- ActualTreatment — TreatmentPlan, 0..* -> 1, it uses one existing standard plan, allowing possible deviation and divergence monitoring.
- ActualTreatment — Examination, 1 -> 0..*, it can contain advised ones.
- ActualTreatment — MedicalAction, 1 -> 0..*, it can contain freely chosen ones.
- Doctor — Patient, ? -> ?, it can send them to another hospital for a desired examination (its own one lacks authorization for the desired type).
- Hospital — RegisteredInformation, 1 -> 0..*, it registers it (all this information; purposes: examinations only under permissions, actual/standard treatment divergence monitor).
