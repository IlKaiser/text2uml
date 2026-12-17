## Classes
- **app**; **UML diagram**
- **User** {birthday, name, address, unique id}; 3 options
- **Business owner** (User) {LinkedIn account}
- **Hungry customer** (User) {delivery address}
- **Entertainer** (User) {stage name, bio, price per 30 minutes}
- **PizzaRestaurant** {zip code, address, phone number, website, opening hours}
- **Pizza** {name (margarita), crust structure, price}; unique per restaurant
- **Order** {ID, date/time placed, latest delivery time, #people}
- **EntertainmentOrder** (Order) {entertainment type, duration}

## Relationships
- Business owner owns 0..* PizzaRestaurant
- PizzaRestaurant offers 0..* Pizza
- Hungry customer makes 0..* Order
- Order for 1..* Pizza
- EntertainmentOrder fulfilled by 1 Entertainer
- Entertainer works for 0..* PizzaRestaurant {availability by day}
