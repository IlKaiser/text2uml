## Classes

- **Kinepolis** — owner of cinemas, canceller of published shows.
- **Cinema** — in a Town, owns theatres, needs its own movie copies (possibly more than one for simultaneous play in more than one theatre).
- **Town** — location of it.
- **Theatre** — in a Cinema, has seats, hosts shows per day.
- **Show** — in it, plays a Movie, has a starting time, publishable on website, cancellable by Kinepolis (only with no seat reservations).
- **Movie** — (played in them), requires copies.
- **Copy** — of it, at one Cinema, for theatres of that premise only, movable to another (per programming requirements).
- **Program** — published every Sunday, covers next week (Wednesday to Tuesday), contains shows.
- **Reservation** — online seat reservation for a Show, (paid by credit card), bookable up to 1 h before start, cancellable by customer up to 24 h before start.
- **CreditCard** — payment method for it, with debit only after cancellation period end.
- **Customer** — makes and cancels reservations, accepts or declines offers, receives free tickets.
- **Offer** — new seat for same movie in another theatre (subject to availability), acceptable or declinable by them, expires 24 h before its start.
- **FreeTicket** — to them at home, issued on offer declined/expired/no new seat reservation offerable.
- **EntranceTicket** — (bought at entrance without reservation), anonymous, with a seat number, non-cancellable, non-refundable.
- **Seat** — in a Theatre, for reservations and entrance tickets.
- **Display** — at ticketing desk, shows available seats for a Show (from theatre seat count).

## Relationships

- Kinepolis owns Cinema (1 -> 0..*), (in a different Town) (Cinema -> Town, 0..* -> 1).
- It has Theatre (1 -> 0..*), (with several Shows per day) (Theatre -> Show, 1 -> 0..*).
- It has Seat (1 -> 0..*); Show plays one Movie (Show -> Movie, 0..* -> 1).
- It has Copy (1 -> 0..*), (at one Cinema) (Copy -> Cinema, 0..* -> 1), (for theatres of that premise only, movable to another cinema per programming requirements).
- Program is published every Sunday for the next week (Wednesday to Tuesday), with Shows (Program -> Show, 1 -> 0..*).
- It (published on the website) enables Reservations (Show -> Reservation, 1 -> 0..*), (by a Customer) (Customer -> Reservation, 1 -> 0..*).
- It has one Seat (Reservation -> Seat, 1 -> 1) and one CreditCard (Reservation -> CreditCard, 0..* -> 1), (with debit only after cancellation period end).
- They can cancel it up to 24 h before its starting time (Customer -> Reservation, 1 -> 0..*).
- It can cancel a published Show only with no seat reservations for it; any existing ones must be cancelled first (Kinepolis -> Show, 1 -> 0..*).
- Offer is to them (Offer -> Customer, 0..* -> 1) for a Show of the same movie in another theatre (Offer -> Show, 0..* -> 1), (with expiry 24 h before start).
- They can accept or decline it (Customer -> Offer, 1 -> 0..*); on decline, expiry, or no new seat reservation offerable, they receive a FreeTicket (FreeTicket -> Customer, 0..* -> 1) at home.
- EntranceTicket is bought at the entrance by people without a reservation, with one Seat (EntranceTicket -> Seat, 0..* -> 1), (anonymous, non-cancellable, non-refundable).
- Display at the ticketing desk shows available seats for it (Display -> Show, 0..* -> 1), (from the number of seats in the theatre).
