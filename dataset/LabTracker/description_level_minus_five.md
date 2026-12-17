## Classes
- **Doctor**: practitioner number(numeric), signature(digital image), full name, address, phone number
- **Patient**: health number(alpha-numeric), first name, last name, date of birth, address, phone number
- **Requisition**: valid date
- **Test**: duration, appointment-required|walk-in|sample-dropoff
- **TestGroup**{blood|ultrasound|x-ray}
- **Repetition**: number of times, interval{weekly|monthly|half year|yearly}
- **Result**: value{negative|positive}
- **Report**
- **Appointment**: confirmation number, date, start time, end time, change/cancellation fee(within 24h)
- **Lab**: name, registration number, address, business hours(start time,end time,daily), fee

## Relationships
- Doctor 1 prescribes Requisition 0..* (not self; can to another Doctor)
- Requisition 1 for Patient 1
- Requisition 1 combines Test 1..* (same TestGroup only)
- Test 1..* belongs to TestGroup 1
- Test 1 has duration 1 (same at each Lab; several same-group Tests take as long as 1)
- Requisition 1 follows Repetition 0..1 (all Tests same pattern)
- Test 1 produces Result 1
- Result 1 has Report 1
- Doctor 1 & Patient 1 view Result 0..*
- Patient 1 makes Appointment 0..* (one at a time per repeated Requisition)
- Appointment 0..* for Requisition 1
- Appointment 0..* at Lab 1
- Lab 1..* offers Test 1..* (each Lab sets own fee & business hours)
