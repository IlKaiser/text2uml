## Classes
- Customer: address, VAT number, head office address
- Product: current stock, stock level; exclusive/not always available
- Order: paid, shipped, paid in full, shipped entirely, partially shipped, fully shipped, marked, delivery address
- OrderLine: quantity ordered
- Invoice: paid directly at order or after delivery
- Shipment/Delivery: status packed, shipped, received

## Relationships
- Customer places Order
- Customer registers Product
- Order consists of one-or-more OrderLine
- OrderLine records quantity of Product
- Customer pays Order in full before delivery
- Invoice sent to Customer for Order
- Shipment ships OrderLine line-by-line, groups OrderLine shipped together
- Order adjusts Product stock daily
