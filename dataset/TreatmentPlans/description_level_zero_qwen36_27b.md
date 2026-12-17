### Classes
Doctor — prescribes examinations, poses diagnosis, defines actual treatment, affiliated to hospital
Patient — receives examinations, visits hospital, presents problem
Examination — prescribed by doctor, performed at hospital, belongs to one type
ExaminationType — e.g., cardiologic test, echography, radiology, scanner, NMR
Hospital — holds permissions, defines treatment plans, registers information, visited by patient
TreatmentPlan — defined per problem, lists advised examination types
Problem — type of problem, triggers treatment plan
ActualTreatment — defined by doctor, based on treatment plan, comprises examinations and medical actions
MedicalAction — freely chosen, part of actual treatment
Permission — granted to hospital for examination types, applied for by hospital

### Relationships
Doctor (1 -> 0..*) prescribes Examination (0..* -> 1) for Patient, (it posing diagnosis, affiliated to Hospital).
Examination (1 -> 1) maps to ExaminationType, (it restricted to a single category).
Hospital (1 -> 0..*) holds Permission (0..* -> 1) for ExaminationType, (it applying for said authorization, registering information to monitor divergence).
Problem (1 -> 1) defines TreatmentPlan, (it listing advised ExaminationType).
Patient (1 -> 1) visits Hospital, (it presenting a Problem).
Doctor (1 -> 0..*) creates ActualTreatment (0..* -> 1) from TreatmentPlan, (it deviating from standard advice).
ActualTreatment (1 -> 0..*) includes Examination (0..* -> 1) and MedicalAction, (it permitting freely chosen steps).
Doctor (1 -> 0..*) routes Patient (0..* -> 1) to Hospital for Examination, transferring care across facilities.
