## Classes

- Home — elderly residence; its departments, offered stay types/categories, proposal-response contact.
- Department — its organizational part; its rooms.
- Room — its departmental unit; its beds.
- Bed — its room bed; its category, free/assigned state.
- Category — its bed/stay type; its price, values rest home (RH), rest & nursing home (RNH), service flat (SF).
- Person — prospective resident; their basic identification data, registration date, abilities, requested stay type, waiting-list status.
- Inhabitant — their resident role; their bed assignments through stays, possible representative.
- Stay — its residence period; its type/category, bed, intake date, status effective/suspended/ended, end reasons death or move to another place.
- RegistrationProcess — their residence application process; its basic-identification questions answered, final system registration of their data.
- Question — its registration prompt or ability-assessment prompt; its ability scope: help needs for eating, dressing, personal care (shower).
- AbilityAssessment — its initial assessment or accepted-proposal re-assessment; its needs-help answers, result type best suited/validated/changed.
- WaitingList — its list per category; its person positions, position source registration date only.
- Proposal — its free-bed offer; its target person, response deadline three days, response accept/refuse, status invalidated possible.
- Invoice — its monthly stay bill; its items, outstanding amount, paid/not-paid status, re-send behavior, correction behavior.
- PaymentEvent — its payment event only; no payment object, received amount, registration, outstanding-amount reduction.
- CreditNote — its overpayment record; its immediate refund trigger.
- Representative — their inhabitant representative; complaint actor.
- ComplaintEvent — its invoice-item complaint; actor Inhabitant or its Representative, correction request.

## Relationships

- It (Home) — them (Department), 1 -> 1..*, its division into them.
- It (Department) — them (Room), 1 -> 1..*, its composition from them.
- It (Room) — them (Bed), 1 -> 1..*, its composition from them.
- It (Home) — them (Category), 1 -> 3, its offered types RH/RNH/SF.
- It (Bed) — it (Category), 0..* -> 1, its particular type.
- It (Category) — it (WaitingList), 1 -> 1, its same-type list.
- They (Person) — it (RegistrationProcess), 1 -> 1, their residence request path; its final step: their data registered in the system.
- It (RegistrationProcess) — them (Question), 1 -> 1..*, its basic-identification question set, answers required.
- It (RegistrationProcess) — it (AbilityAssessment), 1 -> 1, its post-basic-registration needs assessment.
- It (AbilityAssessment) — them (Question), 1 -> 1..*, its abilities question set for help needs (eating, dressing, personal care/shower).
- They (Person) — it (AbilityAssessment), 1 -> 0..*, their initial assessment plus accepted-proposal re-assessments; its result: defined requested type for them.
- It (AbilityAssessment) — it (Category), 1 -> 1, its result type, best suited/validated/changed for them.
- It (WaitingList) — them (Person), 1 -> 0..*, its assessed persons for the same type; its order key: registration date only.
- It (WaitingList) — them (Proposal), 1 -> 0..*, its highest-position person, free bed, same-type offer.
- It (Proposal) — them (Person), 0..* -> 1, its target; their response to Home due within three days; values accept/refuse; refusal: they remain on its list, next-position same-type person receives a new offer, repetition to acceptance.
- It (Proposal) — it (Bed), 0..* -> 1, its offered bed; state free; type match at offer time.
- It (Proposal) — it (AbilityAssessment), 1 -> 0..1, its accepted state only; re-assessment result: requested type valid or changed; changed type: it marked invalidated, their requested type updated, same WaitingList position preserved.
- It (Proposal) — it (Stay), Proposal 1 -> 0..1 and Stay 1 -> 0..1, its accepted-and-validated state sets intake date; effective Stay starts on that day; existing Inhabitant RNH switch: no Proposal required.
- They (Person) — it (Inhabitant), 1 -> 0..1, their resident role start: effective Stay.
- They (Inhabitant) — them (Stay), 1 -> 0..*, their concurrent stays allowed; John example: SF stay, broken leg, temporary RNH stay, SF suspended not ended, no Proposal for their RNH switch.
- It (Stay) — it (Bed), 1 -> 1, its assigned bed for their stay.
- It (Stay) — it (Category), 0..* -> 1, its type; it determines invoice amount.
- It (Stay) — them (Invoice), 1 -> 0..*, its monthly invoicing; end by death or move: invoicing continues through full payment of all invoices; concurrent SF and RNH residence: both stays invoiced, SF discount.
- It (Invoice) — them (PaymentEvent), 1 -> 0..*, its event registration; amount reduces its outstanding amount; result cases: zero -> paid, positive/too-low -> outstanding adjusted plus it re-sent with amount still due, overpayment -> outstanding zero plus paid.
- It (Invoice) — it (CreditNote), 1 -> 0..1, its overpayment case; one credit note created; refund executed immediately.
- They (Inhabitant) — them (Representative), 1 -> 0..1, their representative may complain about invoice items.
- It (Invoice) — them (ComplaintEvent), 1 -> 0..*, its unpaid state only; actor Inhabitant or its Representative; complaint about invoiced items; it modifiable and correctable.
