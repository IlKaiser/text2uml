## Classes
- HospitalHouseMD: hospital
- Patient: rare/unexplainable symptoms; higher follow-up rate stage3
- Doctor; HeadDoctor: approves diagnosis
- Nurse
- Diagnosis
- Illness: priority score {high,low} changeable; treatment database
- Treatment: stage {1 weakest,2,3}; executed; upgrade/downgrade; priority stage upgrade
- Consent: signed form, retractable

## Relationships
- Patient assigned one/more Doctors
- Doctor makes Diagnosis for sick Patient
- HeadDoctor approves Diagnosis before treatment
- Illness has treatments; applied any Diagnosis
- Stage1: no consent, starts immediately
- stage1→2/3 needs Patient Consent; once signed all treatments upgrade freely until retracted
- Stage3 Patient checked more often by Nurses,Doctors
- Doctor downgrades Treatment
- Illness priority high → applied Treatments→stage3 via priority stage upgrade, no consent
