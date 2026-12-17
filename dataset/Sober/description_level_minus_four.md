## Classes
- Sober: taxi company, own fleet self-driving cars
- Car: self-driving
- CarOwner
- Customer: customernumber, customername
- TaxiService: timeofpickup, timeofdropoff, locationofpickup, locationofdropoff, rideduration, distance, fee
- RideHailing: numberofpassengers, typeofrequest(SoberApp/hand-waving), max 6, leadcustomernumber, leadcustomername(pays); immediate on-demand
- RideSharing: =carpooling, numberandnames of customers, upfront negotiatedfee(flexible pricing), max 10
- SoberApp: request cab, estimated wait time, arrival notification
- ImageRecognition: deep-learning, identifies wave gesture as cab request
- Accident: accidentdate, accidentlocation, damageamount

## Relationships
- Sober-TaxiService: offers
- Sober-CarOwner: tracks
- CarOwner-Car: registers/owns
- Car-TaxiService: provides
- TaxiService-Customer: serves
- TaxiService-RideHailing: type
- TaxiService-RideSharing: type
- RideHailing-Customer: leadcustomer pays, hails via SoberApp/ImageRecognition
- RideSharing-Customer: many; Sober+Customer negotiate fee, tree per 20 uses
- Sober-CarOwner: register cars as Sober cabs
- Accident-Car: per car
