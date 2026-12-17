## Classes

Product — clothing item (shoes to headwear range), unique name, description, net price, gross price input via country VAT rate.
ManufacturerCompany — product manufacturer.
Country — VAT rate, currency, conversion rate to euro.
Representative — first name, last name, social security number, telephone number, email address.
Customer — name, address, telephone number, email address.
Order — unique identifier, order quantity, order date, desired delivery date.

## Relationships

Product — ManufacturerCompany, 0..* -> 1, manufacturer company recorded for each product.
Product — Country, 0..* -> 1, manufacturing country recorded for each product.
Product — Country, 0..* -> 0..*, sale availability by country queryable (not every product in every country).
Product — Representative, multiplicity unspecified, distribution of products through representatives.
Representative — Country, 0..* -> 1, exactly one responsibility country per representative.
Customer — Country, 0..* -> 0..*, resale countries for customer goods recorded.
Customer — Order, 1 -> 0..*, orders from customers.
Representative — Order, 1 -> 0..*, order placement by representatives.
Order — Product, 0..* -> 1, exactly one product per order.
