This exercise teaches you to build your solution. This exercise also teaches you to re-evaluate your solution. You work in an iterative manner. This manner handles changing requirements.

First, create a class diagram. The class diagram covers the use case. STEP 1 describes this use case. You may add attributes. You may add event types. You may add non-default FSMs. You may add constraints. Revise your model at each step. You may add elements. You may remove elements. You may change elements.

## STEP 1

Your company is brand new. Your company sells goods. Local supermarkets buy these goods. You want a simple information system. The system tracks your stock. The system tracks your customers. The system tracks your orders.

You register a new customer. A customer has an address. You enter this address. A customer has a VAT number. You enter this VAT number.

You want to track your stock. You offer products. You want to register these products. Each product has a current stock. You want to register this current stock. A customer places an order. An order has one or more orderlines. Each orderline records a quantity. This quantity is the amount ordered. Each orderline concerns one product.

You manage payments. You manage deliveries. This work creates overhead. You want less overhead. Your business is small. Each customer pays for their order in full. The customer pays first. Then you send the order out. This send is for delivery. You always ship a whole order. This habit keeps shipping simple. You want information for your accounts. You want to record the payment moment of an order. You want to record the shipping moment of an order.

Each working day ends. Then you adjust the stock levels by hand. Each stock level belongs to one product. Customers placed orders that day. Those orders drive this adjustment.

## STEP 2

Your business grows. You now offer more exclusive products. These products are not always available. You want happy customers. You want deliveries per orderline. Then you ship available products at once. Then you ship unavailable products later.

You adapt your information system. The system tracks partially shipped orders. You record the shipped orderlines. You record the other orderlines. These other orderlines wait on the to-be-shipped list. You mark a fully shipped order. Then you know one thing. You may drop this order from your watchlist.

## STEP 3

Your products grow more popular. You now supply larger supermarkets. These supermarkets sometimes own several warehouses. They use these warehouses for different locations. A customer has a head office address. You want to track this head office address. An order has a delivery address. You want to track this delivery address.

You want a more professional business. A customer has orders. You send invoices to your customers. Each invoice covers an order. A customer may pay the invoice at once. This payment happens at order placement. A customer may instead pay later. This later payment happens after delivery. An order is still paid in full.

## STEP 4

Your business grows more. Line-by-line shipment tracking grows too cumbersome. You prefer one shipment per group of orderlines. A shipment groups several orderlines. You ship these orderlines together.

You recently noticed some problems. These problems concern the delivery service. You use this delivery service. Customers reported missing deliveries. Customers reported damaged deliveries. You want more information about the deliveries. You may switch to another delivery service. You may instead deliver yourself. You want the status of each delivery. Partial deliveries of one or more orderlines are possible. You track a shipment during packing. You track a shipment during shipping. You track a shipment during receipt. The customer performs this receipt.
