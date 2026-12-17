## Classes

- **OilCompany** — possesses gas stations, spread across the country.
- **GasStation** — has pumps, has a responsible, blocks/releases pumps during refilling.
- **Customer** — pays cash at counter or with personal credit card, or uses a refuel card, has a state (normal or suspended), has a turnover, has a standing (very good vs. new).
- **RefuelTurn** — paid by cash, credit card, or refuel card, appears on the invoice of the month of the turn, one customer at a time at a given pump.
- **RefuelCard** — held by a customer, can be blocked, unpaid turns not added to next month's invoice.
- **Invoice** — monthly, contains amounts of all refuel turns paid with the fuel card, gives discounts depending on turnover, can be sent again to remind of payment due, must be sent before a payment can be received.
- **Payment** — received after invoice sent, invoicing and paying occur in any order.
- **Pump** — contains a particular gasoline type, has a nozzle, available or blocked state, automatically blocked below critical level, temporarily blocked during refilling above critical level.
- **GasolineType** — particular type per pump.
- **Reservoir** — separate per pump, has current quantity, preset reordering level, critical level, must be refilled below reordering level, refilling can occur at any time.
- **DailyReport** — produced daily, indicates which pump needs refilling, current gasoline level, quantity to order.
- \**GasStationResponsible** — blocks pump for approximatively one hour during refilling above critical level, releases pump when refueling is deemed safe again.

## Relationships

- OilCompany possesses GasStations (1 -> 0..*).
- GasStation has Pumps (1 -> 0..*).
- Pump contains one GasolineType (1 -> 1, particular type).
- Pump has one Reservoir (1 -> 1, separate).
- Customer holds a RefuelCard (1 -> 0..1, can ask for one).
- RefuelCard is used in RefuelTurns (1 -> 0..*, not paid immediately).
- Customer performs RefuelTurns (1 -> 0..*, refuels car at a pump).
- Pump serves RefuelTurns (1 -> 0..*, only one customer at a time, nozzle taken starts refueling, nozzle put back stops it, pump becomes available for next customer).
- Invoice includes RefuelTurns (1 -> 0..*, only turns of that month, unpaid turns not added to next month's invoice).
- Customer receives Invoices (1 -> 0..*, monthly, sent again if unpaid).
- Invoice precedes Payment (1 -> 0..*, each invoice must be sent before a payment can be received, any order across invoices).
- Customer is suspended after repeated unpaid invoices (e.g. two months in a row), blocking its RefuelCard until bills are paid, with a threshold that is not fixed (very good customers given more slack than new customers), returning to normal state once bills are settled.
- GasStationResponsible manages Pumps (1 -> 0..*, temporarily blocks during refilling above critical level for approximatively one hour, releases when safe).
- Pump is automatically blocked when fuel drops below critical level (no refueling can occur).
- DailyReport covers Pumps (1 -> 0..*, indicates which need refilling, current level, quantity to order).
