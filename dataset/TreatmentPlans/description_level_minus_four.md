## Classes
- Hospital
- Doctor
- Patient
- Examination
- ExaminationType (cardiologic test, echography, radiology, scanner, NMR)
- Permission
- Problem
- TreatmentPlan
- ActualTreatment
- MedicalAction (freely chosen)

## Relationships
- Doctor prescribes Examination for Patient
- Examination of one ExaminationType
- Hospital applies Permission for ExaminationType
- Permission allows ExaminationType at Hospital
- Doctor affiliated to Hospital
- Patient visits Hospital
- Doctor poses diagnosis of Patient Problem
- TreatmentPlan per Problem lists advised ExaminationType
- Doctor defines ActualTreatment from TreatmentPlan
- ActualTreatment of Patient has advised Examination and MedicalAction
- ActualTreatment deviates from TreatmentPlan
- Doctor sends Patient to another Hospital lacking Permission
- Examination performed at Hospital per Permission
