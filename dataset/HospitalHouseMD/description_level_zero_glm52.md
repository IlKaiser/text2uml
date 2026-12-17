# Classes

- **HospitalHouseMD** — hospital, accepts patients with rare/unexplainable symptoms
- **Patient** — has symptoms, signs consent form, can retract its consent
- **Doctor** — assigned to patients, makes diagnoses, responsible for downgrading treatments
- **HeadDoctor** — approves diagnoses made by other doctors
- **Nurse** — checks stage-3 patients more often
- **Illness** — has priority score (high or low), its score can change at any time
- **Diagnosis** — made by a doctor, requires head-doctor approval before treatment
- **Treatment** — has stage (1, 2, or 3), applied to any diagnosis, executed, can upgrade or downgrade
- **Database** — holds all possible treatments for each illness
- **ConsentForm** — signed by patient, indicates consent to move treatments to higher stages

# Relationships

- HospitalHouseMD accepts Patients (1 -> 0..*), they having rare and often unexplainable symptoms.
- Patient is assigned Doctors (1 -> 1..*), they trying to make a diagnosis for the sick patient.
- Doctor makes Diagnosis (1 -> 0..*), it requiring head-doctor approval before any treatment can happen.
- HeadDoctor approves Diagnosis made by another Doctor (1 -> 0..*), its approval required before any treatment.
- Illness has one Database (1 -> 1), it containing all possible Treatments (1 -> 0..*).
- Treatment is applied to Diagnosis (0..* -> 0..*), they accordingly executed.
- Treatment has three stages (1 -> 3), stage 1 the weakest, requiring no patient consent, starting immediately.
- Patient signs ConsentForm (1 -> 0..1), it indicating consent to move treatments to a higher stage.
- ConsentForm enables Treatment upgrades (1 -> 0..*), all of them freely upgrading from stage 1 to 2 and 3 until the patient retracts its consent.
- Treatment in stage 3 requires higher follow-up rate, checked more often by Nurses and Doctors (0..* -> 0..*).
- Doctor downgrades Treatment (1 -> 0..*), it occurring once the higher follow-up rate is no longer needed.
- Illness has priority score (1 -> 1), it high or low, changeable at any given time, necessary to prevent outbreaks from unknown viruses.
- Illness with priority high triggers priority stage upgrade on all applied Treatments (1 -> 0..*), they immediately placed into stage 3, no patient consent needed.
