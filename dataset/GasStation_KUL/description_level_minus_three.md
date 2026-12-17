## Classes
- oil company: owns gas stations
- gas station: has pumps; gas station responsible blocks/releases pump
- customer: state normal/suspended; turnover; pays cash at counter/personal credit card/refuel card; car
- refuel card/fuel card: blocked when suspended
- holder: of fuel card, receives monthly invoice
- refuel turn: paid cash/personal credit card/refuel card; appears on invoice of its month
- monthly invoice: amounts of refuel turns; discount by turnover; sent then paid; resent if unpaid
- payment: received only after invoice sent
- pump: contains type of gasoline; nozzle taken=start, put back=stop; one customer at a time; available next; auto-blocked below critical level; temp-blocked ~1hr on refill; counter
- reservoir/tank: quantity gasoline; reordering level; critical level; current level; quantity to order; threshold to block customer
- daily report: pump to refill, current level, quantity to order

## Relationships
- oil company 1—* gas station
- gas station 1—* pump
- pump 1—1 reservoir
- holder holds refuel card
- customer receives monthly invoice; makes payment
- monthly invoice lists refuel turns of month
- refuel turn at pump by customer
- gas station responsible blocks/releases pump
- unpaid invoices 2 months → threshold → customer suspended, card blocked; settled → normal
