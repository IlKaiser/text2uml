## Payment and Invoicing

An oil company owns a number of gas stations across the country. For each refuel turn, a customer may pay in cash at the counter, by personal credit card, or with a **refuel card**.

Refuel card holders do not pay immediately. Instead, at the end of each month the card holder receives a monthly **invoice** listing the amounts of all refuel turns paid with the card that month. Each refuel turn appears only on the invoice for the month in which it occurred.

Invoices include a discount based on the customer's turnover during the invoiced month.

Invoicing and payment may occur in any order—a customer can receive a second invoice before paying the first—but an invoice must always be sent before its payment can be received.

If a customer does not pay an invoice, the unpaid refuel turns are **not** carried over to the next month's invoice. Instead, the same invoice is resent as a reminder.

A customer who repeatedly fails to pay (e.g., two months in a row) is **suspended** and has their card **blocked** until the outstanding bills are paid. The exact threshold for blocking is not fixed: very good customers are given more leeway than new customers. Once the bills are settled, the customer may return to the **normal** state.

## Pumps and Refueling

Each gas station has a number of **pumps**, each containing one particular type of gasoline. Only one customer can use a given pump at a time. Refueling begins when the nozzle is taken and stops when it is put back; during this period no other customer can use the pump. As soon as the nozzle is put back, the pump becomes available for the next customer.

## Reservoirs and Refilling

Each pump has its own **reservoir**, which must be refilled when its gasoline quantity drops below a preset **reordering level**. Refilling may occur at any time.

The system produces a **daily report** identifying which pumps need refilling and, for each pump, its current gasoline level and the quantity to order.

Because the bottom of a tank may contain dirt:
- When the fuel drops below a **critical level**, the pump is automatically blocked so that no refueling can occur.
- When refilling a tank that was still above the critical level, the responsible gas station attendant temporarily blocks the pump for about an hour so the dirt can settle. The pump is released when the attendant judges that refueling is safe again.
