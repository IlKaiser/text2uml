## Classes
- User: birthday, name, address; unique id
- BusinessOwner(User): LinkedIn account
- HungryCustomer(User): delivery address
- Entertainer(User): stage name, bio, price per 30 minutes
- PizzaRestaurant: zip code, address, phone number, website, opening hours
- Pizza: name, crust structure, price; unique
- Order: ID, date/time placed, latest time of delivery, number of people
- EntertainmentOrder(Order): type of entertainment, duration

## Relationships
- BusinessOwner owns 0..* PizzaRestaurant
- PizzaRestaurant offers 0..* Pizza
- HungryCustomer makes 0..* Order
- Order for 1..* Pizza
- EntertainmentOrder fulfilled by 1 Entertainer
- Entertainer works-for 0..* PizzaRestaurant [availability by day]
