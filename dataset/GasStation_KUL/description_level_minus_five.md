## Classes
- oil company
- gas station
- pump: type of gasoline, blocked (auto/temporary), available; released by gas station responsible
- reservoir/tank: quantity of gasoline, current level, reordering level, critical level, quantity to order
- customer: state (normal/suspended good/new), turnover; pays cash
- credit card (personal)
- refuel card / fuel card: blocked
- refuel turn
- monthly invoice: month, amounts, discount, sent, paid
- payment
- daily report

## Relationships
- oil company 1 possesses gas station many
- gas station 1 has pump many
- pump many contains type of gasoline 1
- pump 1 has reservoir 1 (separate)
- customer 1 refuels-at pump 1 at a time (nozzle taken→start, put back→stop, then available)
- customer 1 holds refuel card 0..1
- customer 1 pays credit card 0..1
- customer 1 pays-cash refuel turn many
- refuel card 1 defers refuel turn many
- monthly invoice 1 lists refuel turn many (only month of turn; unpaid not carried, resent)
- customer 1 receives monthly invoice many (sent before payment; any order)
- monthly invoice 1 gives discount many (by customer turnover)
- monthly invoice 1 receives payment 0..* (after sent; repeated non-pay→suspend, block refuel card until bills paid; settle→normal)
- customer 1 has turnover 1
- daily report 1 indicates pump many to refill (current level, quantity to order)
- gas station responsible 1 blocks/releases pump many (~1hr after refill above critical level)
