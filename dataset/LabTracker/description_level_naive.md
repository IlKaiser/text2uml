# LabTracker Software Specification

## Purpose
LabTracker helps (i) doctors manage requisitions of tests and examinations for patients, and (ii) patients book appointments for these tests at a lab. Throughout this document, "tests" and "examinations" are used interchangeably.

## Requisitions
Each requisition must include the following **doctor** information for verification:
- numeric practitioner number
- signature (a digital signature: an image of the doctor's actual signature)
- full name
- address
- phone number

The doctor also specifies the **date from which the requisition is valid**.

Each requisition must also show the following **patient** information:
- alpha-numeric health number
- first name and last name
- date of birth
- address
- phone number

A doctor cannot prescribe a test for themselves, but may prescribe tests to another person who is also a doctor.

## Combining Tests
Multiple tests may appear on one requisition only if they belong to the same test group. For example, a requisition may combine several blood tests, or several ultrasound examinations, but cannot mix a blood test with an ultrasound examination.

## Test Duration
The lab network defines a duration for each test so appointments can be scheduled. A test's duration is the same at every lab. For some tests, the duration is independent of the number performed—several such tests take as long as a single one. For example, multiple blood tests can be run from one blood sample, so drawing blood takes the same time whether for one test or many.

## Repetition
A doctor may specify that the tests on a requisition be repeated a given number of times at a given interval (weekly, monthly, every half year, or yearly). All tests on a requisition follow the same repetition pattern.

## Results
Both the doctor and the patient can view each test's result (negative or positive) and its accompanying report.

## Appointments
Some tests require an appointment, some are walk-in only, and some require only a sample drop-off:
- X-ray examinations require an appointment.
- Blood tests are walk-in only (no appointment can be made).
- Some tests only require a dropped-off sample (e.g., urine or stool).

To book an appointment for a requisition, a patient selects a lab based on its address and business hours. For requisitions with repeated tests, a patient may make only one appointment at a time.

An appointment confirmation shows:
- confirmation number
- date, plus start and end times
- lab name and lab registration number

An appointment can be changed or cancelled at any time, but doing so within 24 hours of the appointment incurs a change/cancellation fee.

## Labs
Each lab sets its own fee and business hours. All labs are open every day of the year and offer all tests. A lab's business hours do not change from week to week. Each day the lab is open continuously from its start time to its end time, with no breaks.
