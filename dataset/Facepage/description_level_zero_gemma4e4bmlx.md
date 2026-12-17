Classes
User — unique ID, name, email, date of birth
Account — account number, type (Personal/Business)
Fuel — types (cardiologic test, echography, radiology, scanner, NMR)
DailyPrice — date, price per liter
Permission — allowance for an examination type
Problem — type of problem
TreatmentPlan — standard plan, lists advised Fuel
ActualTreatment — based on a treatment plan, consists of advised Examination and MedicalAction
MedicalAction — freely chosen action
Page — page name, number of visits
Examination

Relationships
Account 1 -> 0..* Examination (for a specific User)
Examination 0..* -> 1 Fuel
Account 1 -> 0..* Permission (paired with one Fuel)
Account 1 -> 0..* Examination (according to its Permission)
Problem 1 -> 1 TreatmentPlan (listing advised Fuel)
TreatmentPlan 1 -> 0..* Fuel
User 0..* -> 1 Account (the affiliated Hospital/Doctor)
Account 0..* -> 1 Problem (for a specific User)
Account 1 -> 0..* ActualTreatment (based on one TreatmentPlan)
ActualTreatment 0..* -> 1 TreatmentPlan
ActualTreatment 0..* -> 1 User
ActualTreatment 1 -> 0..* Examination
ActualTreatment 1 -> 0..* MedicalAction
Account 1 -> 0..* User (sending them for desired Examination, its own hospital lacking the Permission)
