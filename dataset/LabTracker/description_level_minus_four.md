## Classes
- **doctor**: practitioner number(numeric), signature(digital image), full name, address, phone number
- **patient**: health number(alpha-numeric), first name, last name, date of birth, address, phone number
- **requisition**: valid date
- **repetition**: number of times, interval{weekly, monthly, every half year, yearly}
- **test**: duration(same at each lab), requires appointment/walk-in/sample drop-off
- **group of tests**{blood tests, ultrasound examinations}
- **result**: value{negative, positive}, report
- **sample**{blood, urine, stool}
- **appointment**: confirmation number, date, start time, end time, change/cancellation fee(within 24 hours)
- **lab**: name, registration number, address, fee
- **business hours**: start time, end time, daily, unchanging
- **lab network**

## Relationships
- doctor creates requisition for patient
- doctor cannot prescribe test to self; doctor prescribes test to another doctor
- requisition combines multiple test (same group of tests only)
- test belongs to group of tests
- lab network defines test duration
- sample serves multiple test
- doctor views result; patient views result
- test has result
- patient books appointment for requisition at lab
- requisition has repetition; patient one appointment per requisition at a time
- appointment shows lab name, registration number
- lab offers all test; lab sets fee
- lab has business hours
- patient selects lab by address, business hours
