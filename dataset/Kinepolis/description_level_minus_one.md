## Classes
- Kinepolis
- Cinema: city, name
- Theatre: seatnumber(int)
- Show: ticketid, title, startdate(datetime), enddate(datetime), durationminutes, price(float), published website
- Movie: name
- MovieCopy/copylocation: at cinema, movable
- Program: weekly, published Sunday, Wed–Tue
- SeatReservation: customerid, seatnumber, paid CreditCard, debited after cancellation; up to 1h before; cancel up to 24h before
- AlternativeOffer: new seat, same movie, another theatre; accept/decline; expires 24h before start
- OnlineTicket/Ticket: seatnumber; entrance anonymous, no cancel/refund; free ticket sent home
- Customer: name
- CreditCard
- TicketingDesk: display seats available

## Relationships
- Kinepolis owns Cinema
- Cinema has Theatre
- Theatre programs Show per day
- Show plays Movie
- Cinema holds MovieCopy (≥1, more if simultaneous)
- MovieCopy shown only in Theatre of its Cinema
- Program publishes Show
- Customer makes SeatReservation for Show
- SeatReservation paid with CreditCard
- Kinepolis cancels Show if no SeatReservation (else cancel first)
- Show cancellation → AlternativeOffer to Customer
- Offer declined/expired/none → free OnlineTicket sent home
- Customer buys Ticket at entrance/TicketingDesk
