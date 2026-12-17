Classes
Product — unique name, description, net price
Company — manufacturer information
Country — local VAT rate, currency, euro conversion rate
Representative — first name, last name, social security numbers, telephone numbers, email addresses
Customer — name, address, telephone number, email addresses
Order — unique ID, order quantity, order date, desired delivery date

Relationships
Company 1 -> 0..* Products (manufactures)
Representative 1 -> 1 Country (responsible for its location)
Customer 0..* -> 0..* Country (resells goods in)
Order 0..* -> 1 Product (refers to exactly one product)
Order 0..* -> 1 Representative (placed by it)
