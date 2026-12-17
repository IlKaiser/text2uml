## Classes
- OilCompany — possesses many GasStations (1 -> 0..*).
- GasStation — has many Pumps (1 -> 0..*).
- Pump — contains a particular type of gasoline, has a separate reservoir.
- Customer — can pay with cash, credit card, or refuel card, may receive invoices.
- Invoice — lists amounts of refuel turns, includes discounts based on turnover.
- RefuelTurn — appears on the invoice of the month it occurs.
- Payment — must follow invoice issuance, can occur in any order.

## Relationships
- GasStation, has many Pumps (1 -> 0..*).
- Customer, can request a RefuelCard (0..* -> 0..1).
- Customer, can receive many Invoices (1 -> 0..*).
- Invoice, must be sent before Payment can be received (1 -> 0..*).
- RefuelTurn, appears on one Invoice (1 -> 1).
- Customer, may be suspended if invoices are unpaid for two consecutive months (1 -> 0..1).
- Pump, can be blocked when gasoline drops below critical level (1 -> 0..1).
- Pump, is temporarily blocked during refilling (1 -> 0..1).
