## Classes

- OilCompany — owner, countrywide gas-station network.
- GasStation — site, pump owner, responsible station role for pump safety blocks and releases.
- Customer — refueler, payer, refuel-card applicant/holder, monthly turnover, quality category (very good/new), status (normal/suspended).
- RefuelTurn — refueling transaction, month, amount, payment alternative (cash at counter / personal credit card / refuel card).
- Cash — immediate refuel-turn payment medium.
- Counter — cash payment location.
- PersonalCreditCard — immediate refuel-turn payment card.
- RefuelCard — fuel card, deferred refuel-turn payment, blocked/unblocked state.
- MonthlyInvoice — invoiced month, sent state, card-paid refuel-turn amounts, discount, payment due, resend reminder state.
- Discount — invoice reduction, basis: customer turnover during invoiced month.
- InvoicePayment — invoice payment receipt, prerequisite: invoice sent.
- Pump — gasoline type, nozzle state, availability/block state, active-customer slot, automatic critical-level block, temporary dirt-settling block.
- GasolineType — particular gasoline kind.
- Nozzle — taken/put-back state, refueling start/stop trigger.
- Reservoir — separate pump tank, current gasoline level, preset reordering level, critical level, dirt risk at bottom, refill need.
- Refilling — reservoir refill action, any-time occurrence, possible dirt-settling safety interval.
- DailyReport — daily output, pump refill needs, per-pump current gasoline level, quantity to order.
- System — daily report producer.

## Relationships

- OilCompany–GasStation — it possesses them (1 -> 0..*, countrywide).
- GasStation–Pump — it has them (1 -> 0..*, responsible station role for temporary block and safe-release decisions).
- Pump–GasolineType — it contains one (1 -> 1, particular type).
- Pump–Reservoir — it has one separate tank (1 -> 1, its level drives reordering and critical blocking).
- Reservoir–Refilling — it receives them (1 -> 0..*, any time; mandatory refill need below preset reordering level).
- Refilling–Pump — it may block it (1 -> 1, reservoir still above critical level; temporary block by responsible station, approximately one hour, dirt-settling purpose; release on responsible station safe-again decision).
- Reservoir–Pump — critical-level breach blocks it automatically (1 -> 1, no refueling from that pump during block).
- Pump–Nozzle — it has it (1 -> 1, taken moment: refueling start; put-back moment: refueling stop and next-customer availability).
- Pump–Customer — it serves at most one active customer (1 -> 0..1, nozzle-taken/nozzle-put-back interval exclusive; no other customer use during interval).
- Pump–RefuelTurn — it supports them (1 -> 0..*, active turn bounded by nozzle-taken and nozzle-put-back moments).
- Customer–RefuelTurn — they perform/pay them (1 -> 0..*, payment alternative required).
- RefuelTurn–Cash — it may use it (1 -> 0..1, at counter, immediate payment).
- Cash–Counter — it is paid there (1 -> 1).
- RefuelTurn–PersonalCreditCard — it may use it (1 -> 0..1, immediate payment).
- RefuelTurn–RefuelCard — it may use it (1 -> 0..1, no immediate customer payment; exact-one alternative across cash, personal credit card, refuel card).
- Customer–RefuelCard — they may ask for and hold it (1 -> 0..1, blocked during suspended status; bills settled: normal state possible).
- RefuelCard–MonthlyInvoice — it yields them (1 -> 0..*, end-of-month invoicing for card-paid turns).
- Customer–MonthlyInvoice — they receive them (1 -> 0..*, card-holder role; multiple unpaid invoices possible; second invoice ahead of first payment allowed; unpaid invoice resent as payment-due reminder).
- MonthlyInvoice–RefuelTurn — it contains their amounts (1 -> 0..*, card-paid turns for invoiced month only; each turn appears only on that month’s invoice; unpaid turns excluded from next month’s invoice).
- MonthlyInvoice–Discount — it has them (1 -> 0..*, basis: customer turnover during invoiced month).
- MonthlyInvoice–InvoicePayment — it has at most one receipt (1 -> 0..1, payment receipt precondition: invoice sent; invoicing/payment order otherwise arbitrary).
- Customer–MonthlyInvoice — repeated nonpayment drives suspension (1 -> 0..*, example threshold: two months in a row; exact blocking threshold not fully fixed; very good customers get more slack than new customers).
- System–DailyReport — it produces it (1 -> 1 per day).
- DailyReport–Pump — it reports them (1 -> 0..*, refill-need pumps plus per-pump current gasoline level and quantity to order).
