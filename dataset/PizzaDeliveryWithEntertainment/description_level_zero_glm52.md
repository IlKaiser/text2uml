## Classes

- **AppUser** — birthday, name, address, unique identifier (account creation presents three role options)
- **BusinessOwner** — LinkedIn account, profession network inclusion (specialization of AppUser)
- **HungryCustomer** — delivery address (specialization of AppUser)
- **Entertainer** — stage name, short bio, price per 30 minutes (specialization of AppUser)
- **PizzaRestaurant** — zip code, address, phone number, website, opening hours
- **Pizza** — name, crust structure, price (unique per restaurant, distinguishable even with same name and price across different restaurants)
- **Order** — ID, date/time placed, latest delivery time, number of people
- **EntertainmentOrder** — type of entertainment (e.g., singing, jokes, magic tricks), duration (specialization of Order, optional)

## Relationships

- AppUser generalizes BusinessOwner, HungryCustomer, and Entertainer (three role options after account creation).
- BusinessOwner owns PizzaRestaurant (1 -> 0..*); it can own a number of them.
- PizzaRestaurant offers Pizza (1 -> 0..*); each is unique to it, distinguishable even with same name and price across different restaurants.
- HungryCustomer makes Order (1 -> 0..*); it can place one or more.
- Order contains Pizza (1 -> 1..*); it is for one or more of them.
- Order generalizes EntertainmentOrder (optional, not every one is an entertainment order).
- EntertainmentOrder fulfilled by Entertainer (1 -> 1); it is exactly one of them.
- Entertainer works with PizzaRestaurant (0..* -> 0..*); it indicates availability by day (Monday, Tuesday, Wednesday, etc.) for each chosen one.
