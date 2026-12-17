## Classes
- OilCompany: owns GasStation
- GasStation: number of Pump; GasStationResponsible blocks/releases Pump
- Pump: type of gasoline, current level, reordering level, critical level, quantity to order; available/blocked; has Nozzle, Reservoir/Tank
- Nozzle: taken→refueling starts; put back→stops, Pump available
- Reservoir/Tank: refilled below reordering level; dirt at bottom
- Customer: cash/personal credit card/refuel card; normal/suspended; turnover
- RefuelCard: blocked on suspension
- RefuelTurn: paid immediately(cash/credit) or via card; on invoice of its month
- MonthlyInvoice: amounts, discount by turnover, sent/paid, resent if unpaid
- DailyReport: pumps to refill, current level, quantity to order

## Relationships
- OilCompany 1—* GasStation
- GasStation 1—* Pump
- Pump 1—1 Nozzle, 1—1 Reservoir/Tank
- Pump refuels 1 Customer at a time; between nozzle taken/put back no other customer
- Customer 1—* RefuelCard
- holder receives MonthlyInvoice monthly
- MonthlyInvoice *—* RefuelTurn (month)
- invoice sent before payment; invoicing/paying any order; unpaid→resend; repeat nonpayment(2 months)→suspend+block card until bills paid; threshold varies(good vs new customers); settled→normal
- below critical level→auto-block Pump; refill above critical→GasStationResponsible temp-block ~1hr; released when safe
- DailyReport reports Pump refill status
