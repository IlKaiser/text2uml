## Classes

- Kinepolis — cinema owner, weekly program publisher, published-show canceller.
- Cinema — town location, premises, theatres, movie-copy inventory.
- Town — cinema location.
- Theatre — cinema room, seat count, daily shows.
- Seat — seat number, availability for a show.
- Movie — content for shows, source for copies.
- MovieCopy — physical movie copy, current cinema location, movable for programming.
- Show — movie screening, theatre, date, start time, website publication status.
- Program — next-week schedule, Sunday publication, Wednesday-to-Tuesday coverage.
- Website — show publication channel, online reservation entry point.
- Person/Customer — online reserver, reservation canceller, offer decision maker, free-ticket recipient.
- SeatReservation — online seat booking, show, seat, credit-card payment, cancellation window.
- CreditCard — payment instrument, debit timing.
- SeatOffer — alternative seat proposal, same movie, other theatre, accept/decline/expiry state.
- FreeTicket — compensation ticket, home delivery.
- EntranceTicket — entrance purchase, anonymous, seat number, no cancellation, no refund.
- TicketingDesk — entrance desk, display location.
- Display — available-seat count for a show, theatre seat-count basis.

## Relationships

- Kinepolis to Cinema, 1 -> 2..*, owns several, portfolio towns different.
- Cinema to Town, 1 -> 1, location of it.
- Cinema to Theatre, 1 -> 2..*, has several on its premises.
- Theatre to Show, 1 -> 0..* per day, several possible, programmed screenings.
- Show to Movie, 0..* -> 1, screens one movie.
- Movie to MovieCopy, 1 -> 0..*, physical copies of it.
- Cinema to MovieCopy, 1 -> 0..* current inventory, for each programmed Movie: 1..* copies required, more than one for simultaneous play in more than one Theatre.
- MovieCopy to Cinema, 1 -> 1 current location, it may move to another cinema per programming, its use limited to theatres at its current premise.
- Program to Show, 1 -> 0..*, next-week program, Sunday publication, Wednesday-to-Tuesday period.
- Website to Show, 1 -> 0..*, publishes it, online reservations available from website publication until 1 hour before show start.
- Website to SeatReservation, 1 -> 0..*, online reservation channel for published shows.
- Show to SeatReservation, 1 -> 0..*, reservations for it, creation deadline 1 hour before its start time.
- Person/Customer to SeatReservation, 1 -> 0..*, makes online reservations, may cancel them up to 24 hours before show start.
- SeatReservation to CreditCard, 1 -> 1, mandatory payment card, debit only post cancellation-period end.
- SeatReservation to Seat, 1 -> 1, reserved seat for the show.
- Kinepolis to Show, 1 -> 0..*, may cancel a published show only with zero SeatReservations; with any reservations, they must be canceled first.
- SeatReservation to SeatOffer, 1 -> 0..1, replacement proposal possible, same Movie, another Theatre.
- Person/Customer to SeatOffer, 1 -> 0..*, may accept or decline it; expiry 24 hours before related show start.
- SeatOffer to FreeTicket, 0..1 -> 0..1, free ticket issued on declined offer, expired offer, or no available new seat reservation.
- Person/Customer to FreeTicket, 1 -> 0..*, receives it at home.
- Person/Customer to EntranceTicket, 1 -> 0..*, purchase possible at entrance only with no SeatReservation for that Show; ticket identity anonymous.
- Show to EntranceTicket, 1 -> 0..*, entrance tickets for it, no cancellation, no refund.
- EntranceTicket to Seat, 1 -> 1, assigned seat number.
- Theatre to Seat, 1 -> 0..*, seat count for availability.
- TicketingDesk to Display, 1 -> 1, display at the desk.
- Display to Show, 1 -> 1, shows remaining available seats for it, according to the number of seats in its Theatre.
