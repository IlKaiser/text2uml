## Classes
- Kinepolis
- Cinema: town, website
- Theatre: number of seats
- Show: starting time of the show, publication date (Sun, Wed–Tue week), cancellable if no seat reservations
- Movie
- Copy: location
- Seat reservation: online, up to 1h before start, payment by credit card, cancellable up to 24h before, credit card debited after cancellation period
- Offer: new seat, same movie, another theatre; accept/decline, expires 24h before start
- Ticket: seat number; entrance ticket anonymous, non-cancellable, non-refundable; free ticket sent home
- Customer
- Ticketing desk: display of available seats

## Relationships
- Kinepolis owns Cinema
- Cinema has Theatre
- Theatre programs Show per day
- Cinema owns Copy of Movie (≥1, multiple if simultaneous)
- Copy shown only in Theatres of its Cinema; movable to another Cinema
- Show programs Movie
- Show published on website
- Customer makes seat reservation for Show
- Customer cancels seat reservation
- Kinepolis cancels published Show (reservations cancelled first)
- seat reservation → Offer to Customer
- Offer declined/expired/none → free Ticket sent home
- Customer buys Ticket at entrance
- Ticketing desk displays available seats vs Theatre seats
