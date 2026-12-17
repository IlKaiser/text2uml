## Classes
- Product: name (unique), description, net price, gross price; manufacturer company, country
- Country: VAT rate, currency, conversion rate to euro
- Representative: first name, last name, social security number, telephone number, email address
- Customer: name, address, telephone number, email address
- Order: unique id, order quantity, order date, desired delivery date

## Relationships
- Product manufactured by company in Country
- Product sold in Country (not all; queryable)
- Representative responsible for exactly one Country
- Customer resells in countries
- Order placed by Representative, from Customer
- Order refers to exactly one Product
