## Classes

- **Home** — divided into departments
- **Department** — contains rooms
- **Room** — contains beds
- **Bed** — belongs to a category, assigned to an inhabitant for a stay
- **Category** — has a price, represents a type of stay (RH, RNH, SF)
- **Inhabitant** — a person already residing, assigned a bed, can have multiple simultaneous stays
- **Person** — wishes to reside, goes through registration, assessed, placed on waiting list
- **Registration** — process involving questions on basic identification data, data registered in system
- **Question** — covers basic identification data and needs assessment (eating, dressing, personal care)
- **Assessment** — gauges needs for help, results in a type of stay, can be re-assessed
- **WaitingList** — position determined by registration date only, per type of stay
- **Proposal** — proposed to highest-position person, accepted or refused within three days, can be invalidated
- **Stay** — has a type/category, can be suspended (not ended), invoiced monthly, ends on death or move
- **Invoice** — monthly, has outstanding amount, paid status, modifiable until paid, re-sent on underpayment
- **Payment** — treated as an event (not an object), registered, reduces outstanding amount
- **CreditNote** — created on overpayment, refund executed immediately
- **Representative** — acts for an inhabitant, can complain about invoiced items

## Relationships

- Home contains many Departments (1 -> 0..*).
- Each Department contains many Rooms (1 -> 0..*).
- Each Room contains many Beds (1 -> 0..*).
- Many Beds belong to one Category (0..* -> 1).
- Each Category has a price and represents a type of stay (RH, RNH, SF).
- An Inhabitant is assigned one Bed per stay, and can have multiple simultaneous Stays (1 -> 0..*).
- A Person goes through one Registration (1 -> 1).
- Registration involves many Questions on basic identification data (1 -> 0..*).
- A Person undergoes Assessment(s) (1 -> 0..*, results in a type of stay).
- An assessed person is placed on a WaitingList for the corresponding type of stay (1 -> 0..*).
- Its position on the WaitingList is determined by registration date only.
- A Proposal is made to the highest-position person on the WaitingList for a free Bed of the corresponding Category (0..* -> 1).
- A person must accept or refuse a Proposal within three days (1 -> 0..*).
- A refused Proposal keeps the person on the WaitingList, and a new Proposal is made to the next person.
- An accepted Proposal triggers re-assessment to validate the requested type of stay.
- A type-of-stay change after re-assessment invalidates the Proposal, updates the requested type, but the person keeps the same WaitingList position.
- After validation, an intake date is determined and the effective Stay starts on that day (Proposal -> Stay, 1 -> 0..1).
- A switch to rest & nursing for an existing Inhabitant does not require a Proposal.
- A Stay is invoiced monthly, producing Invoices (1 -> 0..*).
- An Invoice has Payments as events (1 -> 0..*, each reduces the outstanding amount).
- A zero remaining amount registers the Invoice as paid.
- A positive remaining amount (underpayment) adjusts the outstanding amount, and the Invoice is re-sent.
- An overpayment sets the outstanding amount to zero, registers the Invoice as paid, creates a CreditNote, and executes the refund immediately (Invoice -> CreditNote, 1 -> 0..1).
- An Invoice can be modified until registered as paid, correctable on complaint by the Inhabitant or its Representative (Inhabitant -> Representative, 1 -> 0..1).
- A Stay ends on the inhabitant's death or move, but invoicing continues until all Invoices are paid.
- The type of Stay determines the invoiced amount.
- A service flat Stay alongside a rest & nursing Stay (both invoiced, discount applied to the service flat Stay).
