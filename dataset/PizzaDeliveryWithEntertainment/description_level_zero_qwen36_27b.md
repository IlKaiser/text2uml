### Classes
User — birthday, name, address, unique identifier
BusinessOwner — LinkedIn account, profession network member, app user role
PizzaRestaurant — zip code, address, phone number, website, opening hours
Pizza — name, crust structure, price, unique per restaurant, distinguishable across venues despite identical names or prices
Customer — delivery address, app user role
Order — ID, placement date/time, latest delivery time, people count
EntertainmentOrder — entertainment type, duration, special order type
Entertainer — stage name, bio, price per 30 minutes, app user role

### Relationships
User (1 -> 1) BusinessOwner, (role selection for account holders), it provides a LinkedIn account for profession network inclusion.
User (1 -> 1) Customer, (role selection for account holders), it supplies a delivery address for order placement.
User (1 -> 1) Entertainer, (role selection for account holders), it supplies a stage name and bio for performance scheduling.
BusinessOwner (1 -> 0..*) PizzaRestaurant, (ownership of multiple venues with registered zip codes and opening hours), it registers each location's phone number and website.
PizzaRestaurant (1 -> 0..*) Pizza, (offerings of distinct menu items with unique crust structures and prices), they remain distinguishable across different venues despite identical names or prices.
Customer (1 -> 0..*) Order, (submission of requests with assigned IDs and logged timestamps), it specifies latest delivery time and people count.
Order (1 -> 1..*) Pizza, (inclusion of multiple selected items), they fulfill the requested order.
Order (0..1 -> 1) EntertainmentOrder, (specialization for entertainment requests), it adds entertainment type and duration.
EntertainmentOrder (1 -> 1) Entertainer, fulfilled by a single performer, it dictates the requested duration and entertainment type.
Entertainer (0..* -> 0..*) PizzaRestaurant, (selection of preferred venues with availability by day), they coordinate daily scheduling.
