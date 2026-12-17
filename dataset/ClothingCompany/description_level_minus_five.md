## Classes
- Product: name (unique), description, net price, gross price
- Company: manufacturer
- Country: VAT rate, currency, conversion rate to euro
- Representative: first name, last name, social security number, telephone number, email address
- Customer: name, address, telephone number, email address
- Order: unique id, order quantity, order date, desired delivery date

## Relationships
- Product—Company manufactured by: 1..*—1
- Product—Country manufactured in: 1..*—1
- Product—Country sold in (queryable): 0..*—0..*
- Representative—Country responsible for: many—1
- Customer—Country resells in: many—many
- Representative—Order places: 1—many
- Customer—Order: 1—many
- Order—Product refers to: many—1
