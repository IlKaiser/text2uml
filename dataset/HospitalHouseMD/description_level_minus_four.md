## Classes
- HospitalHouseMD: hospital
- Patient: symptoms(rare,unexplainable)
- Doctor
- HeadDoctor
- Nurse
- Diagnosis
- Illness: priority score(high/low)
- Treatment: stage(1/2/3); stage1=weakest,no consent,immediate; stage3=higher follow-up rate
- Consent: signed form, retractable

## Relationships
- HospitalHouseMD accepts Patient
- Patient assigned one-or-more Doctor
- Doctor makes Diagnosis for Patient
- Diagnosis for Illness
- HeadDoctor approves Diagnosis(by other Doctor) before Treatment
- HospitalHouseMD database has Treatment per Illness
- Treatment applied to Diagnosis, executed
- Patient signs Consent to move Treatment higher stage
- Consent upgrades all Patient Treatment stage1→2→3 until Patient retracts
- Doctor downgrades Treatment lower stages
- Nurse+Doctor check Patient with stage3 Treatment more often
- Illness priority=high→ all Treatment for Illness→stage3 (priority stage upgrade, no Patient consent)
