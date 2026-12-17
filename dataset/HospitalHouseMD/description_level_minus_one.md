## Classes
- HospitalHouseMD: hospital, treatment database
- Patient: symptoms{rare,unexplainable}
- Doctor
- HeadDoctor: approves diagnosis
- Nurse
- Diagnosis
- Illness: priorityScore{high,low}
- Treatment: stage{1,2,3}; stage1=weakest,no consent,immediate
- AppliedTreatment
- Consent: signed form; upgrade stage1→2→3; retract

## Relationships
- Patient assigned 1+ Doctor
- Doctor makes Diagnosis for sick Patient
- HeadDoctor approves Diagnosis before treatment
- Illness has possible Treatments (database)
- Treatment applied to Diagnosis, executed
- Patient signs Consent→AppliedTreatments upgrade freely stage1→2→3
- Treatment stage3→higher follow-up rate, checked more by Nurse+Doctor
- Doctor downgrades Treatment
- Illness priorityScore high→AppliedTreatments→stage3 (priority stage upgrade,no consent)
