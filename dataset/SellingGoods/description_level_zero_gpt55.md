## Classes

- ModelingExercise — iterative build/re-evaluation, changing requirements, Step 1 class diagram, attributes/event types/non-default FSMs/constraints as needed, per-step revisions (add/remove/change elements).
- Company — goods seller, local supermarket customers, larger supermarket customers, delivery-service evaluation (switch service/self-delivery).
- InformationSystem — stock tracking, customer tracking, order tracking, payment/shipment/accounting data, partial-shipment/watchlist tracking, delivery-information tracking.
- Customer — address at registration, VAT number, head-office address, delivery addresses, local or larger supermarket role.
- Address — customer registration/head-office address, delivery address, warehouse/location address.
- Warehouse — larger supermarket warehouse, location/delivery address.
- Product — offered product, current stock, exclusive-product availability, unavailable/available status.
- StockAdjustment — manual end-of-working-day adjustment, same-day orders basis.
- Order — customer order, paidAt, shippedAt, full-payment requirement, full-shipment mark, watchlist-removal mark, payment timing option.
- OrderLine — quantity ordered, particular product reference, shipped/to-be-shipped status.
- Invoice — customer invoice for an order, direct payment option, post-delivery payment option.
- Payment — paidAt, full-order settlement.
- Delivery — shipment record, status/FSM (packed -> shipped -> received), partial-delivery support, missing/damaged problem information.
- DeliveryService — current delivery service, service-quality evaluation target.
- Watchlist — partially shipped orders, removable fully shipped orders.

## Relationships

- Company — InformationSystem, 1 -> 1 (simple information system for stock, customer, order, payment, shipment, delivery tracking).
- InformationSystem — Customer, 1 -> 0..* (customer registration, address and VAT number entry).
- InformationSystem — Product, 1 -> 0..* (product registration, current stock tracking).
- InformationSystem — Order, 1 -> 0..* (order tracking, payment/shipment date recording, partial-shipment tracking).
- Customer — Address, 1 -> 1 (registration/head-office address) and 1 -> 0..* (delivery addresses).
- Customer — Warehouse, 1 -> 0..* (larger supermarket warehouse locations).
- Warehouse — Address, 1 -> 1 (warehouse/location/delivery address).
- Customer — Order, 1 -> 0..* (customer orders).
- Order — OrderLine, 1 -> 1..* (one or more order lines per order).
- OrderLine — Product, 0..* -> 1 (particular product per line, quantity ordered per line, available lines for immediate shipment, unavailable lines for later shipment/to-be-shipped list).
- Product — StockAdjustment, 1 -> 0..* (manual stock-level adjustment at end of each working day).
- StockAdjustment — Order, 1 -> 0..* (same-day orders basis).
- Order — Payment, 1 -> 0..1 (eventual full-order payment; Step 1 pre-delivery/pre-shipment prerequisite; Step 3 invoice payment at order placement or post-delivery).
- Order — Invoice, 1 -> 1 (Step 3 invoice for order).
- Customer — Invoice, 1 -> 0..* (invoices sent to customers).
- Invoice — Payment, 1 -> 0..1 (direct payment at order placement or post-delivery payment).
- Order — Delivery, Step 1 1 -> 0..1 (entire-order shipment only, full-payment prerequisite, paidAt and shippedAt recorded).
- Order — Delivery, Step 2/Step 4 1 -> 0..* (partial deliveries permitted, fully shipped orders marked, watchlist removal eligibility).
- Delivery — OrderLine, Step 2 1 -> 1 (line-by-line delivery) and Step 4 1 -> 1..* (group of order lines shipped together, partial delivery of one or more order lines possible).
- OrderLine — Delivery, 1 -> 0..1 (unshipped/to-be-shipped or shipped status per line).
- Watchlist — Order, 1 -> 0..* (partially shipped orders, full-shipment mark permits removal).
- DeliveryService — Delivery, 1 -> 0..* (current service used, status/problem information for switch-service/self-delivery decision).
- Customer — Delivery, 1 -> 0..* (delivery receipt, missing/damaged problem reports).
