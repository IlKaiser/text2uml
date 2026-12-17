### Classes
- Oil Company — possesses gas stations
- Gas Station — spread across country, manages pumps and safety blocks
- Customer — pays refuel turns, holds refuel card, receives invoices, subject to suspension thresholds
- Refuel Turn — paid via cash, credit card, or refuel card, appears on monthly invoice
- Refuel Card — requested by customer, used for deferred refuel turns, blockable upon suspension
- Invoice — monthly, lists refuel turn amounts, applies turnover-based discounts, resendable for unpaid bills
- Payment — settles invoices, enables return to normal state, receivable only after invoice sent
- Pump — contains specific gasoline type, supports single-customer usage via nozzle control, blockable for safety
- Gasoline Type — particular fuel variety per pump
- Reservoir — separate per pump, tracks current level and reorder quantity, subject to critical and preset levels, contains bottom dirt
- Daily Report — lists pumps needing refill, current gasoline levels, and order quantities

### Relationships
- Oil Company (1 -> *) Gas Station, (multiple locations across the country).
- It (1 -> *) Pump, (single-customer nozzle control, safety management).
- It (1 -> 1) Gasoline Type, (specific fuel variety).
- It (1 -> 1) Reservoir, (separate fuel storage, preset reorder levels, critical thresholds, anytime refilling, bottom dirt accumulation).
- Customer (1 -> *) Refuel Turn, (cash, credit card, or deferred card usage).
- It (1 -> 0..1) Refuel Card, (deferred payment, suspension thresholds, variable slack for customer tiers).
- It (1 -> *) Refuel Turn, (deferred immediate payment to monthly billing).
- It (1 -> 1) Invoice, (billing document of its occurrence month).
- It (1 -> *) Invoice, (monthly statements, turnover-based discounts, reminder resends for unpaid bills).
- It (1 -> 0..*) Payment, (multiple outstanding statements before settlement, sent prior to receipt).
- It (1 -> *) Payment, (bill settlement, normal status restoration).
- It (1 -> *) Pump, blocking it temporarily during refills or automatically below critical levels, (release upon safety confirmation).
- Reservoir (1 -> 1) Daily Report, (current levels, order quantities for pumps needing refill).
