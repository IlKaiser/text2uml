## Classes
- Hospital — permission list, examination application.
- Doctor — affiliated hospital, diagnosis definition.
- Patient — problem list, actual treatment.
- Examination — single type.
- Treatment Plan — advised examination list.
- Actual Treatment — advised examinations, freely chosen medical actions.

## Relationships
- Hospital, many Examinations (1 -> 0..*), each having only one type.
- Hospital, many Treatment Plans (1 -> 0..*), each defined per type of problem.
- Doctor, many Patients (1 -> 0..*), each diagnosed at the affiliated hospital.
- Treatment Plan, many Examinations (1 -> 0..*), each advised for the identified problem.
- Actual Treatment, many Examinations (1 -> 0..*), which can include both advised examinations and freely chosen medical actions.
- Doctor, many Hospitals (1 -> 0..*), can send a patient to another if the affiliated hospital lacks permission for the desired examination.
