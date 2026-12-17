## Classes

- Account — app account, creation entry for AppUser status.
- AppUser — uniqueIdentifier, required birthday, name, address, post-account three options presented: BusinessOwner / HungryCustomer / Entertainer.
- BusinessOwner — AppUser role, required LinkedInAccount for profession network addition.
- HungryCustomer — AppUser role, required deliveryAddress.
- Entertainer — AppUser role, required stageName, shortBio, pricePer30Minutes.
- PizzaRestaurant — zipCode, address, phoneNumber, website, openingHours.
- Pizza — name (margarita, quattro stagioni, etc.), crustStructure (classic Italian crust, deep dish crust, cheese crust, etc.), price, unique restaurant offering (same name across restaurants possible, different taste; same price still distinguishable, e.g., Pizza Pronto New York margarita $12 vs Pizza Rapido Singapore margarita $12).
- Order — orderId, placedDateTime log, latestDeliveryTime, numberOfPeople, pizza delivery to specific address.
- EntertainmentOrder — special Order option, all regular information from it, requestedEntertainmentType, duration, delivery-person after-delivery stay with customer, entertainment examples: song/jokes/magic tricks/etc.

## Relationships

- Account to AppUser, 1 -> 1 (account creation; its user status; unique identification required for it).
- AppUser to BusinessOwner, 1 -> 0..1 (first option; its selection requires LinkedInAccount).
- AppUser to HungryCustomer, 1 -> 0..1 (second option; its selection requires deliveryAddress).
- AppUser to Entertainer, 1 -> 0..1 (third option; its selection requires stageName, shortBio, pricePer30Minutes).
- BusinessOwner to PizzaRestaurant, 1 -> 0..* (ownership; its restaurants, their zipCode/address/phoneNumber/website/openingHours).
- PizzaRestaurant to Pizza, 1 -> 0..* (offerings; its pizzas unique per restaurant and taste; same names across restaurants possible; same prices still distinguishable).
- HungryCustomer to Order, 1 -> 0..* (pizza orders; its order data: orderId, placedDateTime, latestDeliveryTime, numberOfPeople; delivery to specific address).
- Order to Pizza, 1 -> 1..* (contents; its pizzas from restaurants).
- Order to EntertainmentOrder, 1 -> 0..1 (special option; not every one; its regular information plus requestedEntertainmentType and duration; customer entertainment during pizza eating).
- EntertainmentOrder to Entertainer, 1 -> 1 (fulfillment by exactly one; delivery-person stays after delivery, entertaining customer for requested duration: song/jokes/magic tricks/etc.).
- Entertainer to PizzaRestaurant, 1 -> 0..* (work choices; its selected restaurants; availabilityByDay per selected restaurant: Monday, Tuesday, Wednesday, etc.).
