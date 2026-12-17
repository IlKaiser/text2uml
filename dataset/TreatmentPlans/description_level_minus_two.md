## Classes
- Hospital
- Doctor: affiliated Hospital
- Patient
- Examination: one ExaminationType
- ExaminationType (cardiologic test, echography, radiology, scanner, NMR)
- Permission: Hospital applies for ExaminationType
- Problem
- TreatmentPlan: per Problem; advised ExaminationTypes
- ActualTreatment: from TreatmentPlan; advised examinations + freely chosen MedicalAction
- MedicalAction

## Relationships
- Doctor prescribes Examination for Patient
- Patient visits Hospital
- Doctor poses diagnosis of Problem
- Doctor defines ActualTreatment from TreatmentPlan for Problem
- ActualTreatment deviates from TreatmentPlan
- Examination per Permission
- Doctor sends Patient to another Hospital lacking Permission
