### Classes
Product — unique name, description, net price, manufacturer company, manufacturing country
Country — VAT rate, currency, euro conversion rate
Representative — first name, last name, social security number, telephone number, email address
Customer — name, address, telephone number, email address, reselling countries
Order — unique identifier, order quantity, order date, desired delivery date

### Relationships
Product (1 -> 1) Country, its manufacturing location.
It (0..* -> 0..*) it, its sales availability.
It (0..* -> 0..*) it, its pricing jurisdiction.
Representative (1 -> 1) Country, its responsibility zone.
Customer (1 -> 0..*) it, its reselling markets.
It (1 -> 0..*) Order, its placement agent.
It (1 -> 0..*) it, its originator.
It (1 -> 1) Product, referencing it as its target item.
Representative (1 -> 0..*) it, its distribution channel.
