## Classes
- Company
- Customer: address, VAT number, head office address, delivery address
- Product: current stock; exclusive/not-always-available
- Order: date paid, date shipped, paid in full; unshipped/partiallyShipped/fullyShipped
- OrderLine: quantity; shipped/to-be-shipped
- Invoice: pay directly/after delivery
- Shipment: packed/shipped/received
- Delivery: status; missing/damaged; partial

## Relationships
- Company sells Product to supermarket Customer
- Customer places Order
- Order 1..* OrderLine
- OrderLine records quantity of Product
- Order paid full before shipped entirety; record paid, shipped
- daily manual stock adjustment of Product
- Delivery per OrderLine, grouped into Shipment
- Invoice for Order to Customer
