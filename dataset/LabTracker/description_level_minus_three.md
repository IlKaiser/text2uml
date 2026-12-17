## Classes
- LabTracker
- Doctor: practitioner number(numeric), signature(digital/image), full name, address, phone number
- Patient: health number(alpha-numeric), first name, last name, date of birth, address, phone number
- Requisition: valid date, number of times, interval{weekly|monthly|half year|yearly}
- Test/Examination: group{blood|ultrasound|x-ray}, duration(by lab network, same each lab), appointment|walk-in|sample drop-off
- Sample: blood, urine, stool
- Result{negative|positive}, Report
- Appointment: confirmation number, date, start time, end time
- Lab: name, registration number, address, business hours(start time,end time,daily,no breaks), fee, change/cancellation fee

## Relationships
- Doctor creates Requisition for Patient; cannot prescribe to self; can prescribe to another Doctor
- Requisition combines Tests of same group; same repetition pattern
- Doctor & Patient view Result + Report per Test
- Patient books Appointment for Requisition at selected Lab (by address, business hours)
- Repeated-test Requisition: one Appointment at a time
- Change/cancel Appointment anytime; within 24h → change/cancellation fee
- Lab sets own fee & business hours; all Labs open every day, offer all Tests
- Test may require Sample dropped off
