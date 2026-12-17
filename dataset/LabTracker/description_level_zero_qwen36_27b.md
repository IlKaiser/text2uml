### Classes
Doctor — numeric practitioner number, digital signature image, full name, address, phone number
Patient — alpha-numeric health number, first name, last name, date of birth, address, phone number
Requisition — valid date, repetition count, repetition interval (weekly, monthly, half-yearly, yearly)
Test — duration (fixed per type, identical across labs, independent of count), group type, appointment requirement (required, walk-in, sample-drop-off), result status (negative, positive), accompanying report
Lab — address, business hours (daily start time, daily end time, no breaks, weekly consistent), registration number, change/cancellation fee
Appointment — confirmation number, date, start time, end time, lab name, lab registration number

### Relationships
Doctor and Requisition (1 -> 0..*), it creates the other with a valid date, digital signature, and practitioner number, (excluding self-prescription, other-doctor prescriptions permitted).
Requisition and Patient (1 -> 1), it records its health number, name, birth date, address, and phone number.
Requisition and Test (1 -> 1..*), it groups multiple instances of the other only within the same test category, (single repetition count and interval applied to all of them), establishing a fixed duration per test type across the network.
Test and Lab (0..* -> 0..*), it maintains an identical duration at every instance of the other, (daily operation without breaks, constant weekly business hours, full test availability).
Patient and Appointment (1 -> 0..*), it schedules the other for a requisition, (lab selection by address and hours, repeated-test requisitions restricted to one active booking at a time).
Appointment and Lab (1 -> 1), it displays a confirmation number, date, start time, end time, and its name and registration number, (changes or cancellations permitted anytime, its fee charged only within 24 hours).
Doctor and Test (1 -> 0..*), it views its negative or positive result and accompanying report.
Patient and Test (1 -> 0..*), it views its negative or positive result and accompanying report.
