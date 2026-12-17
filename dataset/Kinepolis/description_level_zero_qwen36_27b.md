**Classes**
Kinepolis — owner, canceller
Cinema — town location, copy holder, theatre container
Theatre — daily show host, seat counter
Show — scheduled event, published status, cancellable
Movie — content source
Copy — physical media, location-bound, movable
Program — weekly schedule (Wednesday to Tuesday), published Sunday
Reservation — online booking, credit card payment, 24-hour cancellation window
CreditCard — payment instrument, post-cancellation debit target
Customer — booker, canceller, offer recipient
Seat — numbered position, availability tracker
Offer — replacement proposal, 24-hour expiration limit
Ticket — entrance purchase, anonymous, non-refundable, seat-assigned
Display — availability monitor

**Relationships**
Kinepolis (1 -> 0..*) owns Cinemas, (different towns), Theatres (1 -> 0..*), Shows (1 -> 0..*) per day.
Cinema (1 -> 0..*) requires Copies, (Movies), (simultaneous play allowance), (premise-bound display), (inter-premise transfer).
Program (1 -> 0..*) contains Shows, (Sunday publication), Reservations (1 -> 0..*), (one-hour advance limit).
It (0..* -> 1) links to CreditCards, (booking payment), (post-cancellation debit).
Customer (0..* -> 1) creates Reservations, (24-hour cancellation), Seats (1 -> 0..*), (theatre assignment).
Show (1 -> 0..*) triggers Offers, (replacement Seats), (24-hour expiration), (customer acceptance/decline).
It (0..* -> 0..1) yields Tickets, (home delivery), (seat assignment).
They (0..* -> 0..*) purchase Tickets, (entrance purchase), (anonymous status), (non-refundable policy).
Display (0..* -> 1) monitors Shows, (Seat counting), (theatre capacity reference).
It (0..* -> 1) cancels Shows, (reservation-free condition), (prior reservation cancellation requirement).
