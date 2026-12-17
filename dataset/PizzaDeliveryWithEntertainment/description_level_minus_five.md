## Classes
- User: birthday, name, address, unique ID
- BusinessOwner (User): LinkedIn account
- HungryCustomer (User): delivery address
- Entertainer (User): stage name, bio, price per 30 minutes
- PizzaRestaurant: zip code, address, phone number, website, opening hours
- Pizza: name, crust structure, price (unique across restaurants)
- Order: ID, date/time placed, latest delivery time, number of people
- EntertainmentOrder (Order): entertainment type, duration

## Relationships
- BusinessOwner 1 owns — PizzaRestaurant 0..*
- PizzaRestaurant 1 offers — Pizza 0..*
- HungryCustomer 1 makes — Order 0..*
- Order 1 for — Pizza 1..*
- EntertainmentOrder 0..* fulfilled by — Entertainer 1
- Entertainer 0..* works for — PizzaRestaurant 0..* (availability by day per restaurant)
