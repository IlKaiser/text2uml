## Classes

Company — brand-new seller, goods for local supermarkets, later larger supermarkets, small-business overhead concern.  
InformationSystem — simple stock/customer/order tracker, iterative Step 1–4 model revisions, attributes/event types/non-default FSMs/constraints as needed.  
Customer — supermarket buyer, VAT number, Step1 address, Step3 head-office address, invoice payment choice (at order placement or after delivery).  
Address — registered customer address, head-office address, order delivery address.  
Warehouse — larger-supermarket warehouse, location-specific delivery address.  
Product — offered good, current stock, exclusive-product availability (available/unavailable).  
Order — customer order, paidAt, shippedAt (Step1), full-payment requirement, shipment state (partial/full), fully-shipped mark, watchlist-removal eligibility.  
OrderLine — order component, quantity ordered, product selection, Step2 line shipment state (shipped/to-be-shipped).  
Invoice — order invoice sent to customer, direct-at-order or post-delivery payment option, full-payment status.  
Payment — order/invoice payment event, paidAt, full-order coverage.  
ToBeShippedList — operational list for unshipped order lines.  
Watchlist — operational list for not-fully-shipped orders.  
Delivery — delivery/shipment unit, Step1 whole-order shipment, Step2 line-level shipment, Step4 order-line group shipment, status FSM (packed -> shipped -> received by customer), issue evidence (missing/damaged reports).  
DeliveryService — current delivery service, quality evaluation target, possible switch or self-delivery alternative.  

## Relationships

Company to Customer, 1 -> 0..*, goods sales to local then larger supermarkets.  
InformationSystem to Product, 1 -> 0..*, stock tracking, product registration, current stock, manual end-of-working-day stock adjustment from same-day orders.  
InformationSystem to Customer, 1 -> 0..*, customer registration and tracking, address and VAT entry.  
InformationSystem to Order, 1 -> 0..*, order tracking, payment and shipment dates/states.  
Customer to Address, 1 -> 1, registered/head-office address role.  
Customer to Warehouse, 1 -> 0..*, larger supermarkets, several warehouses possible for different locations.  
Warehouse to Address, 1 -> 1, delivery address.  
Customer to Order, 1 -> 0..*, its orders.  
Order to Address, 1 -> 1, delivery address.  
Order to OrderLine, 1 -> 1..*, its one-or-more lines.  
Product to OrderLine, 1 -> 0..*, particular product per line, quantity held on it.  
Order to Payment, 1 -> 0..1, full-order payment, paidAt recorded, Step1 prerequisite before delivery, Step3 payment at order placement or after delivery.  
Invoice to Payment, 1 -> 0..1, direct-at-order or post-delivery full payment.  
Customer to Invoice, 1 -> 0..*, invoice dispatch to it for its orders.  
Order to Invoice, 1 -> 1, Step3+ invoice for it, full-order coverage.  
Order to Delivery, Step1 1 -> 0..1, whole-order delivery only, paid-in-full prerequisite, shippedAt recorded.  
Order to Delivery, Step2 1 -> 0..*, partial deliveries possible via line-by-line organization, fully shipped order marked for watchlist removal.  
OrderLine to Delivery, Step2 1 -> 0..1, line-level shipment, available-product immediate shipment, unavailable-product later shipment, line state shipped/to-be-shipped.  
ToBeShippedList to OrderLine, 1 -> 0..*, unshipped lines only, shipped lines excluded.  
Watchlist to Order, 1 -> 0..*, not-fully-shipped orders only, fully shipped orders removable.  
Delivery to OrderLine, Step4 1 -> 1..*, order-line group shipment, partial order deliveries of one or more lines.  
Delivery to DeliveryService, 0..* -> 1, current service use, quality evidence collection, missing/damaged delivery reports, switch/self-delivery decision support.
