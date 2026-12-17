## Classes
- Customer: VAT number; head office address (S3)
- Product: current stock/stock level
- Order: paid, shipped, paid in full; FSM shipped→fully shipped (S2)
- OrderLine: quantity ordered; shipped-status, on to-be-shipped list (S2)
- Invoice: pay directly at order or after delivery (S3)
- Address: head office, delivery (S3)
- Shipment: group of order lines shipped together (S4)
- Delivery: status FSM packed→shipped→received; missing/damaged (S4)

## Relationships
- Company 1 sells to many Customer(supermarkets)
- Customer 1 — many Order
- Customer 1 — 1 head office Address (S3)
- Customer 1 — many delivery Address (S3)
- Customer 1 — many Invoice (S3)
- Order 1 — 1..* OrderLine
- OrderLine many — 1 Product
- Order 1 — 1 Invoice (S3)
- Order 1 — 1..* Delivery (S3)
- OrderLine 1..* — 0..1 Delivery (S2)
- OrderLine 1..* — 1 Shipment (S4)
- Shipment 1 — 1 Delivery (S4)
