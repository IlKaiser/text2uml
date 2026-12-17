## Classes
- HospitalHouseMD: hospital
- Patient: symptoms(rare/unexplainable)
- Doctor
- HeadDoctor
- Nurse
- Diagnosis
- Illness: priority score(high/low)
- Treatment: stage(1/2/3), stage1=weakest/no consent, follow-up rate(stage3 higher), downgrade by Doctor
- Consent: signed/retracted, Form

## Relationships
- HospitalHouseMD accepts Patient — 1 : many
- Patient assigned Doctor — many : 1..*
- Doctor makes Diagnosis — 1..* : many
- Patient has Diagnosis — 1 : many
- Diagnosis for Illness — many : 1
- HeadDoctor approves Diagnosis — 1 : many
- HospitalHouseMD has Illness — 1 : many
- Illness has Treatment database — 1 : many
- Treatment applied to Diagnosis — many : 0..*
- Patient signs Consent — 1 : 0..1
- Nurse checks Patient(stage3) — many : many
- Doctor checks Patient(stage3) — many : many
- Illness priority score high upgrades Treatment→stage3 — 1 : many
