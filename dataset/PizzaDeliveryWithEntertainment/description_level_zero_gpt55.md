## Classes
- App — its Pizza Delivery with Entertainment concept; account creation; three role options; pizza delivery to a specific address; optional entertainment order.
- Account — its app account; creation by people; User activation.
- User — its unique identifier, birthday, name, address; its role selection.
- BusinessOwner — its first role option; LinkedIn account; profession-network addition.
- HungryCustomer — its second role option; delivery address; pizza-order capability.
- Entertainer — its third role option; stage name, short bio, price per 30 minutes; entertainment-order fulfiller / delivery-person role.
- PizzaRestaurant — its zip code, address, phone number, website, opening hours.
- Pizza — its name (margarita, quattro stagioni, etc.), crust structure (classic Italian crust, deep dish crust, cheese crust), price; restaurant-specific taste and identity; same name across restaurants allowed; identical price across restaurants allowed; distinguishability examples (Pizza Pronto, New York, margarita, $12; Pizza Rapido, Singapore, margarita, $12).
- Order — its ID, order-placement date/time log, latest delivery time, people count, delivery address; one-or-more pizza requirement.
- EntertainmentOrder — its special Order status; all regular Order information; entertainment type request; duration.

## Relationships
- App — Account, 1 -> 0..* (its account creation for people).
- It — User, 1 -> 0..* (its post-account options, ordered list: first BusinessOwner, second HungryCustomer, third Entertainer).
- Account — User, 1 -> 1 (its creation result, one uniquely identifiable app user).
- User — BusinessOwner, 1 -> 0..1 (its first option; its LinkedIn account; profession-network addition).
- It — HungryCustomer, 1 -> 0..1 (its second option; its delivery address).
- It — Entertainer, 1 -> 0..1 (its third option; its stage name, short bio, price per 30 minutes).
- BusinessOwner — PizzaRestaurant, 1 -> 0..* (its ownership; a number of restaurants).
- It — Pizza, 1 -> 0..* (its menu offerings; their uniqueness by restaurant context, taste, name, price).
- HungryCustomer — Order, 1 -> 0..* (its pizza orders; delivery to a specific address).
- It — Pizza, 1 -> 1..* (its pizza set; from restaurants).
- Order — EntertainmentOrder, 1 -> 0..1 (its optional special type; not every regular one has it).
- EntertainmentOrder — Entertainer, 1 -> 1 (exactly one fulfiller / delivery person, staying with customer(s) after pizza delivery for its duration; entertainment examples: singing, jokes, magic tricks).
- Entertainer — PizzaRestaurant, 1 -> 0..* (its chosen work restaurants; its availability by day per selected restaurant: Monday, Tuesday, Wednesday, etc.).
