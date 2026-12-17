## Classes

- Product — unique name, description, net price (gross price depends on net price and local VAT rate)
- Company — manufacturer
- Country — VAT rate, currency, conversion rate to euro
- Representative — first name, last name, social security number, telephone number, email address
- Customer — name, address, telephone number, email address
- Order — unique identifier, order quantity, order date, desired delivery date

## Relationships

- Product to Company (0..* -> 1), as its manufacturer
- It to Country (0..* -> 1), as its country of manufacture
- It to it (0..* -> 0..*), as sale availability (not every product in every country, queryable)
- It to Representative (0..* -> 0..*), as distribution channel
- It to it (0..* -> 1), exactly one, as its responsibility
- Customer to it (0..* -> 0..*), as resale markets
- Order to it (0..* -> 1), as its placer
- It to Customer (0..* -> 1), as its origin
- It to Product (0..* -> 1), exactly one, as its referenced item
