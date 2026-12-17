## Classes
- HospitalHouseMD: hospital
- Patient: symptoms(rare, unexplainable)
- Doctor
- HeadDoctor: approves diagnosis
- Nurse
- Diagnosis
- Illness: priorityscore(high/low)
- Treatment: stage(1/2/3), executed; stage1=weakest,no consent,immediate; stage3=higher follow-up rate
- Consent: signed form by Patient, retractable

## Relationships
- Patient assigned one or more Doctor
- Doctor makes Diagnosis for Patient
- HeadDoctor approves Diagnosis before treatment
- Illness has database of Treatments (all possible)
- Treatment applied to Diagnosis
- Consent by Patient → upgrade stage1→2→3 without re-asking, until retracted
- Doctor downgrades Treatment to lower stages
- Nurse & Doctor check Patient more often (stage3 follow-up)
- Illness priorityscore=high → priority stage upgrade: all applied Treatments →stage3, no consent
