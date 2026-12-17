## Classes
- Product: unique name, description, net price, gross price(derived), manufacturer company
- Country: VAT rate, currency, conversion rate to euro
- Representative: first name, last name, social security number, telephone number, email address
- Customer: name, address, telephone number, email address
- Order: unique id, order quantity, order date, desired delivery date

## Relationships
- Product manufactured in Country
- Product sold in Country (queryable; not every)
- Representative responsible for exactly one Country
- Customer resells in Country
- Representative distributes Product
- Order placed by Representative
- Order from Customer
- Order refers to exactly one Product
