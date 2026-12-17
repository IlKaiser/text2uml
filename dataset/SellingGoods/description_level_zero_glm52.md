## Classes

- **Customer** — address, VAT number, head office address
- **Product** — current stock level, availability (exclusive products not always available)
- **Order** — paid timestamp, shipped timestamp, fully shipped mark, paid in full (constraint), payment timing (direct at placement or after delivery)
- **OrderLine** — quantity ordered, shipped status (shipped or to-be-shipped)
- **Invoice** — sent to customer for an order
- **DeliveryAddress** — warehouse addresses for different locations
- **Shipment** — group of order lines shipped together, status (packed, shipped, received by customer)
- **Delivery** — status, partial (one or more order lines), may be missing or damaged

## Relationships

- Customer places Order (1 -> 0..*), it must be paid in full (directly at placement or after delivery).
- Order consists of OrderLine (1 -> 1..*), each recording quantity of a Product (0..* -> 1).
- Customer has head office address (1 -> 1), and has DeliveryAddress (1 -> 0..*), they track warehouse locations.
- Order delivered to DeliveryAddress (1 -> 1).
- Invoice sent to Customer for Order (1 -> 1), it is payable directly at placement or after delivery.
- Shipment groups OrderLine (1 -> 1..*), replacing line-by-line tracking.
- Delivery tracks Shipment status (1 -> 1), it progresses through packed, shipped, received.
- Product stock manually adjusted daily based on Order placed that day (0..* -> 0..*).
