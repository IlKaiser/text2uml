## Pizza Delivery with Entertainment — Class Diagram Specification

### Overview
Customers order pizzas from restaurants for delivery to a specific address. Optionally, an order can be an **entertainment order**, in which the delivery person stays after delivery to entertain the customer (singing, jokes, magic, etc.) for a set duration.

### App Users
Anyone who creates an account becomes an **app user**. Each user must be uniquely identifiable and has a name, address, and birthday.

A user can take on any of three roles:

**Business Owner**
- Attribute: LinkedIn account (for the profession network)
- Owns zero or more **pizza restaurants**

**Pizza Restaurant**
- Attributes: zip code, address, phone number, website, opening hours
- Offers zero or more **pizzas**

**Pizza**
- Attributes: name (e.g., margarita, quattro stagioni), crust structure (e.g., classic Italian, deep dish, cheese crust), price
- Every pizza is unique, even if pizzas from different restaurants share the same name and price.

**Hungry Customer**
- Attribute: delivery address
- Places zero or more **orders**

**Order**
- Attributes: ID, date/time placed, latest delivery time, number of people
- Includes one or more pizzas

**Entertainment Order** (a special type of order; not every order is one)
- Inherits all order information
- Additional attributes: entertainment type, duration
- Fulfilled by exactly one **entertainer**

**Entertainer**
- Attributes: stage name, short bio, price per 30 minutes
- May choose to work for zero or more pizza restaurants
- For each chosen restaurant, indicates availability by day (Monday, Tuesday, etc.)
