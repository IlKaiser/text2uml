## Classes
- Boeing — aircraft seller; employer of salespersons; client-salesperson availability assurer; airline relationship tracker.
- AirlineCompany — customer; original buyer; possible mother, daughter, low-cost daughter, partner airline.
- Aircraft — expensive airplane product; on-demand build only; demo versions out of scope.
- Contract — global sales agreement; common elements (delivery conditions, legal aspects, etc.); long-term client arrangement.
- Acquisition — single-airplane acquisition; details (chosen model, negotiated price, chosen options & customizations, delivery date, etc.).
- Employee — Boeing employee; salesperson role for contracts.

## Relationships
- Boeing 1 -> 0..* AirlineCompany, its sales to them (Aircraft).
- Boeing 1 -> 0..* Employee, its salesperson pool.
- AirlineCompany 1 -> 0..* Contract, sales regulation through them (customer on each).
- Contract 1 -> 1..* Acquisition, its global common elements across all of them.
- Acquisition 1 -> 1 Aircraft, it covers one airplane, that airplane's build on demand only, sales agreement with customer prior to build, demo versions out of scope.
- Employee 1 -> 0..* Contract, salesperson role for several; each has 1 current salesperson, assignment may change over time, uninterrupted client availability required.
- AirlineCompany (mother) 0..* -> 0..* AirlineCompany (daughter), some records, low-cost daughter example, maximum feasible tracking, sold-aircraft shift tracking to partner airlines of original buyer.
