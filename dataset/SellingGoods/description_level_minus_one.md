## Classes
- Customer: name, address/headoffice, VATnumber, deliveryaddress
- Product: name, stock/stocklevel, availability
- Order: ordernumber, paid, shipped, fully/partially shipped, paidinfull
- OrderLine: linenumber, quantity, shipped
- Invoice, InvoiceLine
- Delivery/Shipment: status{packed,shipped,received}, missing, damaged
- DeliveryLine

## Relationships
- Company sells goods to supermarkets(Customers)
- Customer places Order
- Order composed of one+ OrderLine
- OrderLine records quantity of Product
- Order paid before shipped; shipped in entirety
- stock adjusted daily per Orders
- STEP2: ship line-by-line per OrderLine; mark fully shipped
- STEP3: Invoice+InvoiceLine sent to Customer for Order; pay directly or after delivery; deliveryaddress per Order
- STEP4: Delivery groups OrderLines via DeliveryLine shipped together; track status
