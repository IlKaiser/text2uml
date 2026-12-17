## Classes

- LabTracker — software; Doctor requisition management; Patient appointment booking at a Lab; test/examination terms interchangeable.
- Doctor — numeric practitioner number; full name; address; phone number; digital signature image of actual signature; requisition prescriber; TestResult and Report viewer.
- Patient — alpha-numeric health number; first name; last name; date of birth; address; phone number; appointment booker; TestResult and Report viewer.
- Requisition — valid-from date; Doctor verification/profile fields on it; Patient information on it; one same-group Test set; optional RepetitionPattern.
- Test — test/examination; duration; access category (appointment-required, walk-in-only, sample-drop-off-only); some kinds with multi-test duration equal to single-test duration; examples x-ray appointment-required, blood walk-in-only/no appointment, urine/stool sample drop-off.
- TestGroup — group membership for combinable Tests; examples blood, ultrasound.
- LabNetwork — duration authority for Tests.
- RepetitionPattern — number of times; interval (weekly, monthly, every half year, yearly); shared by all Tests on a Requisition.
- TestResult — outcome (negative or positive); per-Test result.
- Report — accompanying report for a TestResult.
- Sample — drop-off material; examples urine sample, stool sample.
- Appointment — date; start time; end time; change action; cancellation action; any-time modification; 24-hour fee rule.
- AppointmentConfirmation — confirmation number; date; start time; end time; Lab name; Lab registration number.
- Lab — name; registration number; address; own change/cancellation fee; own BusinessHours; open every day of year; all Tests offered.
- BusinessHours — day; start time; end time; weekly-stable; continuous interval with no breaks.

## Relationships

- LabTracker and Doctor, 1 -> 0..* (supports requisition management).
- LabTracker and Patient, 1 -> 0..* (supports appointment booking at Labs).
- Doctor and Requisition, 1 -> 0..* (one Doctor per Requisition; required verification/profile fields: practitioner number, digital signature, full name, address, phone number).
- Patient and Requisition, 1 -> 0..* (one Patient per Requisition; required information: health number, first name, last name, date of birth, address, phone number).
- Doctor and Patient, 1 -> 0..* (prescription target; self-prescription prohibited; target may also be Doctor).
- Requisition and Test, 1 -> 1..* (same TestGroup only; no mixed blood plus ultrasound; blood-only or ultrasound-only combinations allowed).
- TestGroup and Test, 1 -> 0..* (one group per Test).
- LabNetwork and Test, 1 -> 0..* (duration definition; same duration at each Lab; appointment schedule basis).
- Requisition and RepetitionPattern, 1 -> 0..1 (specified number of times plus interval; all Tests on it share it).
- Requisition and TestResult, 1 -> 0..* (one result per Test on it).
- Test and TestResult, 1 -> 0..* (outcome negative or positive).
- TestResult and Report, 1 -> 1 (report pair).
- Doctor and TestResult, 1 -> 0..* (view permission for each Test result on its Requisitions).
- Patient and TestResult, 1 -> 0..* (view permission for each Test result on its Requisitions).
- Test and Appointment, 1 -> 0..* (appointment-required category: appointment mandatory; walk-in-only category: appointment impossible, e.g. blood; sample-drop-off-only category: sample drop-off only, e.g. urine/stool).
- Test and Sample, 1 -> 0..1 (sample-drop-off-only Tests: sample drop-off required; examples urine/stool).
- Patient and Appointment, 1 -> 0..* (creation/change/cancel at any time).
- Requisition and Appointment, 1 -> 0..* (appointment-required Tests; repeated Tests: max one appointment at a time).
- Lab and Appointment, 1 -> 0..* (one Lab per Appointment; Patient choice basis: its address and BusinessHours; change/cancel within 24 hours: its fee).
- Appointment and AppointmentConfirmation, 1 -> 1 (confirmation number, date, start/end times, Lab name, Lab registration number).
- Lab and BusinessHours, 1 -> 7 (own hours; open every day of year; same pattern week to week; per-day start-to-end interval; no breaks).
- Lab and Test, 0..* -> 0..* (complete coverage: every Lab offers every Test).
