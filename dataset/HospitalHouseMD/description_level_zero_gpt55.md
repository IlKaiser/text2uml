## Classes

- HospitalHouseMD — hospital; rare, often unexplainable symptoms accepted; illness treatment databases.
- Patient — sick patient; rare symptoms; assigned doctors; consent signature/retraction; stage-3 higher follow-up checks.
- Doctor — assigned clinician; diagnosis attempts; treatment downgrade responsibility.
- HeadDoctor — doctor role; diagnosis approval authority for diagnoses by another doctor.
- Nurse — clinician; more frequent checks for stage-3 patients.
- Illness — priority score high/low; score change at any time; outbreak prevention relevance.
- PriorityScore — values: high, low.
- TreatmentDatabase — all possible treatments for one illness.
- Treatment — possible illness treatment; applicable to any diagnosis; executable; three stages.
- Diagnosis — patient diagnosis; maker doctor; head-doctor approval prerequisite.
- AppliedTreatment — treatment applied to a diagnosis for a patient; current stage 1/2/3; execution; priority stage upgrade; downgrade.
- TreatmentStage — stage 1 weakest/no consent/immediate start; stage 2 higher; stage 3 higher follow-up.
- ConsentForm — patient signature; consent for treatment move from stage 1 to higher stage; valid up to retraction.
- FollowUpRate — higher follow-up rate for stage-3 treatment; no-longer-needed status for downgrade.

## Relationships

- HospitalHouseMD to Patient, 1 -> 0..*, accepts patients (rare, often unexplainable symptoms).
- Patient to Doctor, 1 -> 1..*, assigned doctors, they try to diagnose it and check it more often for stage-3 treatment.
- Doctor to Diagnosis, 1 -> 0..*, diagnosis maker for sick patient.
- Diagnosis to Patient, 0..* -> 1, target sick patient.
- HospitalHouseMD to Illness, 1 -> 0..*, illness coverage with a treatment database per illness.
- Illness to TreatmentDatabase, 1 -> 1, database with all possible treatments for it.
- TreatmentDatabase to Treatment, 1 -> 0..*, possible treatments for its illness.
- Treatment to Diagnosis, 0..* -> 0..*, applicable to any diagnosis; applied treatment execution follows.
- Diagnosis to HeadDoctor, 0..* -> 1, approval prerequisite for any treatment, another doctor as diagnosis maker.
- AppliedTreatment to Diagnosis, 0..* -> 1, treatment application to a diagnosis.
- AppliedTreatment to Treatment, 0..* -> 1, selected executable treatment.
- AppliedTreatment to TreatmentStage, 1 -> 1, current stage 1/2/3; stage-1 failure needs move to stage 2 or direct stage 3 under rules.
- Patient to ConsentForm, 1 -> 0..*, signature and retraction authority, consent for its treatments to move higher.
- ConsentForm to AppliedTreatment, 1 -> 0..*, permits any applied treatment for its patient to move from stage 1 to 2 or 3 without renewed consent (valid up to retraction).
- AppliedTreatment to FollowUpRate, 1 -> 0..1, higher rate required for stage 3; no-longer-needed status permits lower-stage downgrade.
- AppliedTreatment to Doctor, 0..* -> 0..*, downgrade responsibility for lower stages.
- Patient to Nurse, 0..* -> 0..*, more frequent checks for patients with stage-3 treatment.
- Illness to PriorityScore, 1 -> 1, current score high or low, change at any given time, outbreak prevention purpose.
- Illness to AppliedTreatment, 1 -> 0..*, priority score high triggers immediate priority stage upgrade to stage 3 for all applied treatments for it, no patient consent.
