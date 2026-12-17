## Classes
- Hospital
- Doctor: affiliated Hospital
- Patient
- Examination: one type of examination
- type of examination: cardiologic test, echography, radiology, scanner, NMR
- Permission: Hospital applies for type
- Problem
- treatment plan: per Problem, advised types
- ActualTreatment: from treatment plan; advised examinations + freely chosen medical actions
- medical action

## Relationships
- Doctor prescribes Examination for Patient
- Doctor poses Diagnosis of Problem, visited Hospital
- Doctor defines ActualTreatment from treatment plan
- Patient visits Hospital
- Doctor sends Patient to other Hospital if no Permission
- Examination performed only per Permission
- ActualTreatment deviates/diverges from treatment plan
