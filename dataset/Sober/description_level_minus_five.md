## Classes
- sober: taxiservice company
- selfdrivingcar (car): owned by sober or registered
- carowner
- customer: customernumber, customername
- leadcustomer: pays (ridehailing)
- taxiservice: timeofpickup, timeofdropoff, locationofpickup, locationofdropoff, rideduration, distance, fee
- ridehailing: typeofrequest(soberapp/hand-waving), numberofpassengers, numberofleadcustomer, nameofleadcustomer; max 6 passengers
- ridesharing: carpooling, numberofcustomers, namesofcustomers; max 10 passengers
- negotiatedfee: upfront (ridesharing)
- soberapp
- imagerecognitionsystem: deep-learning, identifies wave gesture
- accident: accidentdate, accidentlocation, damageamount

## Relationships
- sober 1 owns 0..* selfdrivingcar
- sober 1 offers 0..* taxiservice
- selfdrivingcar 0..* registered-by 1 carowner
- selfdrivingcar 1 provides 0..* taxiservice
- ridehailing 0..* is-a 1 taxiservice
- ridesharing 0..* is-a 1 taxiservice
- ridehailing 0..* paid-by 1 leadcustomer
- ridehailing 1 has 1..6 customer (passengers)
- ridesharing 1 has 1..10 customer
- customer 1 is-a 0..1 leadcustomer
- soberapp 1 requests 0..* ridehailing
- imagerecognitionsystem 1 detects 0..* ridehailing (hand-wave)
- ridesharing 1 has 1 negotiatedfee
- sober 1 plants 1 tree per customer booking 20 ridesharing
- selfdrivingcar 1 has 0..* accident
