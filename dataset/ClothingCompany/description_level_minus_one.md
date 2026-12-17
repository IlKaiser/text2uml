## Classes
- Product: name(unique), description, netprice, grossprice, manufacturer, category
- Country: VATrate, currency, conversionrate(euro)
- Representative: firstname, lastname, ssn, phonenumber, email
- Customer: name, address, phonenumber, email
- Order: ordernumber(unique), orderquantity, orderdate, deliverydate

## Relationships
- Product manufacturer in Country
- Product belongsto category
- Product soldin Country (not all; queryable)
- Representative responsiblefor exactly one Country
- Customer resells in countries
- Order placedby Representative for Customer
- Order refers exactly one Product
