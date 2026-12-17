## Classes
- **person**: firstname, lastname, dateofbirth, address, phonenumber, idnumber
- **personrole**: doctor, patient
- **doctor**: practitionernumber(numeric), signature(digital/image)
- **patient**: healthnumber(alpha-numeric)
- **requisition**: effectivedate, repetitioncount, repetitioninterval∈{weekly,monthly,halfyear,yearly}
- **test/examination**(testtype, specifictest): duration, durationadditive, group, access(appointment/walk-in/sample dropoff); blood, ultrasound, x-ray, urine/stool
- **testresult**: negative/positive, report
- **appointment**: confirmationnumber, date, starttime, endtime, changecancelfee(within24h)
- **lab**: name, registrationnumber, address, fee
- **businesshour**: dayofweek, starttime, endtime(no breaks, same weekly)
- **labnetwork**

## Relationships
- doctor creates requisition for patient; cannot prescribe self, can prescribe another doctor
- requisition combines tests(same group); shared repetition
- doctor & patient view testresult+report per test
- patient books appointment for requisition at selected lab(by address, businesshour)
- repeated-test requisition: one appointment at a time
- appointment change/cancel anytime; within24h→changecancelfee
- lab sets fee & businesshour; open everyday; offers all tests
- labnetwork defines test duration
