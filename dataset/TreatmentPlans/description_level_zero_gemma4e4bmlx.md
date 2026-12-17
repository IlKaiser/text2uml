Classes
Hospital — permissions, application status
Doctor — affiliation
Patient — problem
Examination — type
Type of Examination — name
DailyPrice — date, price per liter
Treatment Plan — advised examinations list
Diagnosis — state
Actual Treatment — deviation from standard plan
Medical Action — freely chosen

Relationships
A Doctor (affiliated to a Hospital) poses a Diagnosis for a Patient.
Every single Examination is of only one Type of Examination.
A Hospital can apply for Types of Examinations, monitoring its permissions.
A Treatment Plan (defined per problem type) lists advised Types of Examinations.
A Doctor defines an Actual Treatment based on an existing Treatment Plan.
An Actual Treatment consists of both advised examinations and Medical Actions.
A Doctor may send a Patient to another Hospital if his/her own hospital lacks permission for the desired Examination.
