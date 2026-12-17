## Classes
Product — unique name, description, net price, clothing item (shoes to headwear).
ManufacturerCompany — product maker role.
Country — local VAT rate, currency, conversion rate to euro, manufacturing/sales/gross-price context.
Representative — first name, last name, social security number, telephone number, email address.
Customer — name, address, telephone number, email address, reseller role.
Order — unique identifier, order quantity, order date, desired delivery date.

## Relationships
ManufacturerCompany unspecified -> 1 Product, it manufactures them, each of them has exactly one of it.
Country unspecified -> 1 Product, it is their manufacturing country, each of them has exactly one of it.
Product 0..* -> 0..* Country, they have queryable sale availability there (not every one in every one), gross price depending on their net price plus those countries' VAT rate, currency, euro conversion rate.
Country 1 -> 0..* Representative, it is their responsibility country, each of them has exactly one of it.
Product unspecified -> unspecified Representative, they have distribution through them.
Customer 1 -> 0..* Country, they have reseller-country data for them (goods resale there).
Customer 1 -> 0..* Order, they originate them, each of them has exactly one customer.
Representative 1 -> 0..* Order, they place them for customers, each of them has exactly one representative.
Product 1 -> 0..* Order, it can appear in many of them, each of them refers to exactly one such item.
