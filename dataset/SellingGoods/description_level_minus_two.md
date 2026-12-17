## Classes
- Company/business: sells goods/products; information system; STEP
- Customer: address/head office address, VAT number
- Product: current stock/stock level, track
- Order: paid, shipped; paid in full before delivery; FSM fully/partially shipped; pay invoice directly or after delivery
- OrderLine: quantity, product; shipped/to-be-shipped status
- Invoice
- DeliveryAddress
- Warehouse
- Shipment: groups order lines; status packed/shipped/received; track
- Service: delivery service

## Relationships
- Company sells Product to Customer
- Customer places Order
- Order consists of OrderLine
- OrderLine records quantity of Product
- Order paid in full → shipped
- Stock adjusted daily from Orders
- OrderLine shipped line-by-line
- Customer has head office address + delivery addresses
- Customer/supermarket has Warehouses
- Invoice sent to Customer for Order
- Shipment groups OrderLines shipped together
- Shipment status packed→shipped→received
