# Iterative Modelling Exercise

This exercise teaches you to build and re-evaluate your solution iteratively as requirements change. Start by creating a class diagram for the use case in STEP 1, adding attributes, event types, non-default FSMs, and constraints as needed. At each subsequent step, revise your model by adding, removing, or changing elements where necessary.

## STEP 1

Your brand-new company sells goods to local supermarkets. You want a simple information system to track your stock, your customers, and their orders.

- **Customers:** When registering a new customer, you record their address and VAT number.
- **Products and stock:** You register the products you offer and the current stock level of each.
- **Orders:** Each order consists of one or more order lines. Each order line records the quantity ordered of a particular product.

To minimise payment and delivery overhead for your small business, customers must pay for an order in full before it is shipped, and every order is shipped in its entirety. For your accounts, you record **when** each order is paid and **when** it is shipped.

At the end of each working day, you manually adjust product stock levels based on the orders placed that day.

## STEP 2

As your business grows, you begin offering more exclusive products that are not always available. To keep customers satisfied, you want to organise deliveries line by line, so available products ship immediately and unavailable ones ship later.

Adapt the system to track partially shipped orders: record which order lines have been shipped and which are still to be shipped. Also mark orders that have been fully shipped, so you know they can be removed from your watchlist.

## STEP 3

As your products grow more popular, you begin supplying larger supermarkets. These supermarkets sometimes operate several warehouses for different locations. You now want to track both the customer's head-office address and the addresses where orders are delivered.

To further professionalise your business, you want to send customers an invoice for each order. Customers can now choose to pay the invoice either when placing the order or after the order is delivered. Orders must still be paid in full.

## STEP 4

As your business grows further, tracking shipments line by line becomes too cumbersome. Instead, you want to track them per group of order lines that are shipped together.

You have also noticed problems with your delivery service: customers report missing or damaged deliveries. To decide whether to switch providers or deliver yourself, you want to gather more delivery information by tracking the status of each delivery (recall that a delivery may cover one or more order lines). Specifically, you want to track a shipment as it is **packed**, **shipped**, and **received** by the customer.
