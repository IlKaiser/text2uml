## Classes
- Kinepolis
- Cinema: town
- Theatre: number of seats
- Show: starting time, published Sun (Wed–Tue), cancellable if no reservations
- Movie
- Copy: location; shown only in theatres of premise; movable between cinemas
- Reservation/SeatReservation: seat number, ≤1h before start, credit card paid, debited after cancellation period, cancellable ≤24h before
- Offer: new seat, same movie, another theatre; accept/decline; expires 24h before start
- Ticket: seat number; entrance=anonymous, non-cancellable, non-refundable; free ticket sent home
- Customer
- People
- Credit card
- Display: seats available, ticketing desk

## Relationships
- Kinepolis owns Cinema
- Cinema has Theatre
- Show programmed per day in Theatre
- Cinema needs Copy of Movie (≥1 if simultaneous)
- Show plays Movie
- People/Customer makes online Reservation for published Show
- Reservation paid with Credit card
- Kinepolis cancels Show → cancel Reservations → Offer new seat
- Offer declined/expired/none → free Ticket sent home
- People buy Ticket at entrance
- Display shows available seats per Show
