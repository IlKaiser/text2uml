**Classes**
Home — contains departments
Department — contains rooms
Room — contains beds
Bed — assigned to inhabitant, belongs to category
Category — has price, defines stay type (RH, RNH, SF)
Inhabitant — holds basic identification data, possesses assessed abilities, assigned bed, holds stays
Stay — carries type, status (active, suspended, ended), subject to monthly invoicing and concurrent discounts
Registration — collects identification data, records registration date
Assessment — gauges care needs, determines suitable stay type
WaitingList — orders candidates by registration date, filters by requested stay type
Proposal — carries acceptance status, enforces three-day response window
Invoice — tracks outstanding amount, holds payment status, allows modification while unpaid
CreditNote — records overpayment refund

**Relationships**
Home 1 -> 0..* Department, (administrative division of the facility)
Department 1 -> 0..* Room, (physical housing for residents)
Room 1 -> 0..* Bed, (sleeping arrangement provision)
Bed 1 -> 1 Category, (pricing tier linkage)
Category 1 -> 0..* Bed, (cost structure definition for multiple assets)
Inhabitant 1 -> 0..* Stay, permitting concurrent residencies with suspended status for secondary placements
Stay 1 -> 1 Bed, (physical asset assignment for residency duration)
Inhabitant 1 -> 1 Registration, (initial identification data capture and chronological queue position establishment)
Registration 1 -> 1 Assessment, (care need evaluation for suitable stay type determination)
Assessment 1 -> 1 WaitingList, (chronological queue placement for corresponding stay type)
WaitingList 1 -> 0..* Proposal, (offer generation for highest-ranked candidate upon bed availability)
Proposal 1 -> 1 Inhabitant, (three-day acceptance or refusal requirement)
Proposal 1 -> 1 Stay, (requested type validation through re-assessment and intake date setting)
Stay 1 -> 0..* Invoice, (monthly billing statement generation continuing after residency ends until full settlement)
Invoice 1 -> 0..* CreditNote, (overpayment refund record creation)
Payment (event) 1 -> 1 Invoice, (outstanding amount reduction and status update or re-sending procedure trigger)
