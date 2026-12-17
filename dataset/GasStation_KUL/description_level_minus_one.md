## Classes
- OilCompany: owns GasStations
- GasStation: name; has Pumps; responsible blocks/releases Pump
- Customer: cardholder; pay cash at counter, personal credit card, or RefuelCard; status normal/suspended; turnover; good vs new slack
- RefuelCard/FuelCard: number; blocked when suspended
- RefuelTurn: refuelturnnumber; cashturn (cash/credit paid immediately) or card; on invoice of its month
- InvoiceLine
- MonthlyInvoice: amounts, discount by turnover, month; sent then payment; unpaid resent, not carried next month
- Payment: due; settles bills
- Pump: number; type gasoline; nozzle taken→start, put back→stop; inuse one Customer; available; blocked
- Reservoir/Tank: quantity, current level, refillthreshold/reordering level, critical level, quantity to order; refill anytime
- DailyReport: pump needing refill, current level, quantity to order

## Relationships
- OilCompany 1—* GasStation
- GasStation 1—* Pump
- Pump 1—1 Reservoir
- Pump *—1 gasoline type
- Customer 1—* RefuelTurn
- Customer 0..1 RefuelCard
- Customer 1—* MonthlyInvoice
- MonthlyInvoice 1—* InvoiceLine —* RefuelTurn
- MonthlyInvoice 1—0..* Payment (sent before payment)
- GasStationResponsible blocks/releases Pump; auto-blocked below critical, temp-blocked ~1hr on refill above critical
