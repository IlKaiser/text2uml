## Classes
- Sober: taxicompany; self-driving fleet
- Car: sobercar | othercar
- CarOwner: name:string
- Customer: number:int, name:string
- TaxiService: pickup/dropoff datetime, pickup/dropoff location:string, duration, distance:int, fee
- ridehailing: passengers(max6):int, requesttype(SoberApp|hand-waving), lead customer(pays)
- ridesharing(carpooling): passengers(max10):int, customer names, negotiated fee(flexible pricing); reduces cost/congestion/carbon footprint
- SoberApp: request cab, estimated wait time, arrival notification
- ImageRecognitionSystem: deep-learning, wave gesture=cab request
- Accident: date:datetime, location:string, damage amount:int

## Relationships
- Sober operatedby fleet of sobercar
- CarOwner registers Car as sobercar
- Car provides TaxiService
- Customer involved/requests/books TaxiService
- ridehailing, ridesharing are TaxiService
- Customer is lead customer of ridehailing
- Sober plants tree per customer booking 20 ridesharing
- Accident per Car
