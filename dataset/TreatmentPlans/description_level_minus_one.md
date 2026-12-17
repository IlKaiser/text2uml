## Classes
- Hospital
- Doctor
- Patient
- Examination: one ExaminationType
- ExaminationType: cardiologic test, echography, radiology, scanner, NMR
- AdvisedExamination
- AdvisedExaminationType
- FreeExamination
- Permission: Hospital–ExaminationType
- ProblemType
- TreatmentPlan: AdvisedExaminationType per ProblemType
- ActualTreatment: AdvisedExamination + freely chosen MedicalAction
- Diagnosis
- Consultation
- Affiliation: Doctor–Hospital

## Relationships
- Doctor prescribes Examination for Patient
- Doctor poses Diagnosis of Problem
- Patient visits Hospital (Consultation)
- Doctor Affiliation to Hospital
- Hospital applies Permission for ExaminationType
- TreatmentPlan per ProblemType lists AdvisedExaminationType
- Doctor defines ActualTreatment from TreatmentPlan for Problem
- ActualTreatment deviates from TreatmentPlan
- Examination only per Permission
- Doctor sends Patient to other Hospital if no Permission
- monitor divergence ActualTreatment vs TreatmentPlan
