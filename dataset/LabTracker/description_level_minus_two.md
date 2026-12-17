## Classes
- **Doctor**: practitionerNumber(numeric), signature(digital image), fullName, address, phoneNumber; no self-prescribe, may prescribe to another doctor
- **Requisition**: validFrom, repetitions(number), interval{weekly,monthly,halfYear,yearly}; same group; same repetition pattern
- **Patient**: healthNumber(alpha-numeric), firstName, lastName, dateOfBirth, address, phoneNumber
- **Test/Examination**: duration(by LabNetwork, same each lab), group{blood,ultrasound,x-ray}; appointment vs walk-in vs sample drop-off(urine/stool); example: blood test walk-in, x-ray appointment
- **Result**: value{negative,positive}, report
- **Appointment**: confirmationNumber, date, startTime, endTime; one at a time for repeated tests; change/cancel anytime, change/cancellation fee within 24h
- **Lab**: address, businessHours(startTime,endTime, every day, no breaks, weekly-constant), name, registrationNumber, fee; offers all tests
- **LabNetwork**: defines test duration

## Relationships
- Doctor requisitions Tests for Patient
- Requisition combines several Tests, same group only
- several blood tests share one blood sample duration
- Doctor and Patient view Result+report of Test
- Patient selects Lab (address, businessHours), makes Appointment for Requisition
- confirmation shows Lab name+registrationNumber
- Lab determines own fee, businessHours
