## Classes
- User {birthdate, name, address, userid}; supertype
- BusinessOwner: User + linkedinaccout
- HungryCustomer: User + deliveryaddress
- Entertainer: User + stagename, bio, pricethirtymin
- PizzaRestaurant {zipcode, address, phonenumber, website, openinghours}
- Pizza {name, cruststructure, price}; unique per restaurant
- Order {orderid, orderplacement date/time, latestdelivery, numberofpeople}
- EntertainmentOrder: Order + entertainmenttype, duration

## Relationships
- BusinessOwner owns many PizzaRestaurant
- PizzaRestaurant offers many Pizza
- HungryCustomer makes many Order
- Order for one/more Pizza
- EntertainmentOrder fulfilled by one Entertainer
- Entertainer works for PizzaRestaurant(s), availability by day per restaurant
