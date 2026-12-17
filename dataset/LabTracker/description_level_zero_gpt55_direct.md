## Classes

- LabTracker — software, doctor requisition management, patient appointment booking at labs.
- Doctor — numeric practitioner number, digital signature (image of actual signature for verification), full name, address, phone number.
- Patient — alpha-numeric health number, first name, last name, date of birth, address, phone number.
- Requisition — valid-from date, doctor information, patient information, selected tests, optional repetition pattern.
- Test/Examination — interchangeable terms, duration, test group, access mode (appointment-required, walk-in-only, sample drop-off), duration-count rule (some kinds: many tests = single-test duration).
- TestGroup — category for combinable tests (blood tests, ultrasound examinations).
- LabNetwork — authority for test durations.
- RepetitionPattern — number of times, interval (weekly, monthly, every half year, yearly).
- TestResult — value (negative or positive).
- Report — report accompanying a test result.
- Sample — drop-off item for sample-only tests (urine sample, stool sample), blood sample for several blood tests.
- Lab — name, registration number, address, business hours, change/cancellation fee; open every day of the year, all tests offered.
- BusinessHours — day, start time, end time, no breaks, no week-to-week change.
- Appointment — date, start time, end time, change action, cancel action, 24-hour fee trigger.
- AppointmentConfirmation — confirmation number, date, start/end times, lab name, lab registration number.
- ChangeCancellationFee — lab-specific fee for appointment change or cancellation within 24 hours.

## Relationships

- LabTracker–Doctor, 1 -> 0..*, doctors use it for requisition management.
- LabTracker–Patient, 1 -> 0..*, patients use it for appointment booking at labs.
- Doctor–Requisition, Doctor 1 -> 0..* Requisition, each requisition 1 -> 1 Doctor, doctor data required for verification, prescribing doctor different from its patient, patient may also be a Doctor.
- Patient–Requisition, Patient 1 -> 0..* Requisition, each requisition 1 -> 1 Patient, patient data shown on it.
- Requisition–Test/Examination, Requisition 1 -> 1..* Test/Examination, several tests allowed on one requisition, all tests from one TestGroup only, no blood-test plus ultrasound-examination mix.
- TestGroup–Test/Examination, TestGroup 1 -> 0..* Test/Examination, each test 1 -> 1 TestGroup.
- LabNetwork–Test/Examination, LabNetwork 1 -> 0..* Test/Examination, each test 1 -> 1 duration definition, same duration at every Lab, duration used for appointment schedules.
- Requisition–RepetitionPattern, Requisition 1 -> 0..1 RepetitionPattern, specified number of times and interval, same pattern for all tests on it.
- Test/Examination–TestResult, Test/Examination 1 -> 1 TestResult, result value negative or positive.
- TestResult–Report, TestResult 1 -> 1 Report, report accompanies it.
- Doctor–TestResult, Doctor 1 -> 0..* TestResult, view access for each test.
- Doctor–Report, Doctor 1 -> 0..* Report, view access for each test.
- Patient–TestResult, Patient 1 -> 0..* TestResult, view access for each test.
- Patient–Report, Patient 1 -> 0..* Report, view access for each test.
- Test/Examination–Appointment, Test/Examination 1 -> 0..* Appointment, appointment-required tests require one (x-ray examinations), walk-in-only tests prohibit one (blood tests).
- Test/Examination–Sample, Test/Examination 0..* -> 0..* Sample, sample-drop-off tests only require sample drop-off (urine or stool sample), several blood tests possible on one blood sample.
- Patient–Appointment, Patient 1 -> 0..* Appointment, patient makes it for a requisition.
- Requisition–Appointment, Requisition 1 -> 0..* Appointment, repeated-test requisitions allow only one appointment at a time.
- Appointment–Lab, Appointment 1 -> 1 Lab, patient lab choice based on lab address and business hours.
- Appointment–AppointmentConfirmation, Appointment 1 -> 1 AppointmentConfirmation, confirmation shows confirmation number, date, start/end times, lab name, lab registration number.
- Appointment–ChangeCancellationFee, Appointment 0..1 -> 1 ChangeCancellationFee, change or cancellation possible at any time, fee incurred within 24 hours of appointment.
- Lab–ChangeCancellationFee, Lab 1 -> 1 ChangeCancellationFee, each lab determines its own fee.
- Lab–BusinessHours, Lab 1 -> 7 BusinessHours, every day of year open from day start time to end time, no breaks, no week-to-week change.
- Lab–Test/Examination, Lab 1 -> all Test/Examination, all labs offer all tests.
