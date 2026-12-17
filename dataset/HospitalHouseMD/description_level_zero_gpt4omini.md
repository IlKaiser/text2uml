## Classes
- HospitalHouseMD — accepts patients with rare symptoms, manages treatments and diagnoses.
- Patient — has consent, can be assigned one or more doctors, can have treatments in various stages.
- Doctor — assigned to patients, makes diagnoses, responsible for downgrading treatments.
- Treatment — can be in one of three stages, requires consent for stage upgrades, can be downgraded.
- Illness — has a priority score (high or low), can have treatments applied, priority score can change.

## Relationships
- HospitalHouseMD manages many Patients (1 -> 0..*), each with one or more assigned Doctors (1 -> 1..*).
- Patients have one or more Treatments (1 -> 0..*), which can be upgraded or downgraded based on consent.
- Doctors make one or more Diagnoses (1 -> 0..*), which require approval from the head Doctor (1 -> 1).
- Treatments are applied to Illnesses (1 -> 1..*), which can have a priority score that affects treatment stages.
- High priority Illnesses upgrade all Treatments to stage 3 (1 -> 0..*), without needing patient consent.
