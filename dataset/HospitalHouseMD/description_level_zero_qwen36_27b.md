**Classes**
HospitalHouseMD — hospital system managing patients, illnesses, and treatment databases.
Patient — individual presenting rare symptoms, assigned multiple doctors, signing consent forms, requiring follow-up monitoring.
Doctor — clinical staff making diagnoses, approving treatments, downgrading stages, conducting follow-up checks.
HeadDoctor — senior clinician approving diagnoses prior to treatment execution.
Diagnosis — clinical assessment created by a doctor, requiring head doctor approval, serving as a target for treatments.
Illness — medical condition holding a priority score, maintaining a database of applicable treatments.
Treatment — therapeutic intervention applied to a diagnosis, cycling through three stages, requiring patient consent for stage progression.
Consent — signed authorization enabling stage upgrades, revocable by the patient.
Nurse — clinical staff conducting frequent follow-up checks on advanced treatments.
PriorityScore — classification metric (high or low) assigned to an illness, triggering automatic stage escalation.

**Relationships**
HospitalHouseMD and Patient (1 -> *) — the hospital, with acceptance of individuals presenting rare, often unexplainable symptoms, manages their clinical records.
Patient and Doctor (1 -> 1..*) — the individual, with assignment to multiple clinicians, receives diagnoses from it.
Doctor and Diagnosis (1 -> *) — the clinician, with creation of assessments for the patient, links them to therapeutic plans.
Diagnosis and HeadDoctor (1 -> 1) — the assessment, with requirement for senior approval, blocks treatment execution prior to granting.
Illness and Treatment (1 -> *) — the condition, with hosting of a database of interventions, applies them to any diagnosis.
Diagnosis and Treatment (1 -> *) — the assessment, with targeting of therapeutic plans, executes them accordingly.
Patient and Consent (1 -> 0..1) — the individual, with signing of authorization forms, enables stage upgrades, revocable by it.
Treatment and Stage (1 -> 1) — the intervention, with cycling through three levels, starts immediately at the weakest level, requiring no consent.
Treatment and Nurse (1 -> *) — the intervention, with demand for higher follow-up rates in stage three, prompts frequent checks by it.
Doctor and Treatment (1 -> *) — the clinician, with responsibility for downgrading interventions, follows cessation of follow-up requirements.
Illness and PriorityScore (1 -> 1) — the condition, with holding of a classification metric, changes values at any time.
PriorityScore and Treatment (1 -> *) — the metric, triggering automatic stage three placement for high values, bypasses patient consent.
