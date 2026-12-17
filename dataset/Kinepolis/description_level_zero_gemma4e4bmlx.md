Classes
Kinepolis — owns Cinemas
Cinema — located in towns
Theatre — within a Cinema
Show — programmed per day
Movie — content
Copy — needed by a Cinema, location constrained
Reservation — online seat reservation
Customer — makes reservations, buys tickets
CreditCard — used for payment, debiting
Ticket — anonymous, assigned seat number

Relationships
Kinepolis -> Cinema (1 -> 0..*)
Cinema -> Theatre (1 -> 1..*)
Theatre -> Show (1 -> 0..*)
Cinema -> Copy (1 -> 1..*), copies can be moved between cinemas
Copy -> Movie (1 -> 1)
Customer -> Reservation (1 -> 0..*), reservations require a CreditCard and must be paid up to 1 hour before the show starts
Reservation -> CreditCard (1 -> 1), credit cards are debited only after cancellation period terminates
Show <-> Customer (1 -> 0..*), new seats are offered for shows, offers expire 24 hours before start time
Customer -> Ticket (0..1), tickets issued at the entrance are anonymous and cannot be cancelled or refunded
A Show can be cancelled by Kinepolis if no reservations exist; otherwise, its reservations must cancel first
If a customer declines an offer, expires it, or no new seat is offered, they receive a free ticket sent home
