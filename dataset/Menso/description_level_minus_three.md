## Classes
- bus company "De Lijn"
- Bus: line number
- bus line: category; destinations; groups overlapping trajectories; bifurcation, two end points, routes (e.g. "Line 2 Campus", "Line 2 Boskant")
- Trajectory: approval, operational (next calendar year), suspended, cancelled; section
- Town authorities
- season ticket MENSO: valid one year; price per trip (depends on line category)
- Ticket machine: registers time, date, line; next to bus door
- MENSO card
- Trip: time, date, line
- Invoice: monthly, invoice amount, discount up to 20%
- Payment
- Customer/MENSO user: home address, office address, working hours; travelling habits patterns

## Relationships
- company possesses busses, trajectories, bus lines
- Trajectory approved by Town authorities (refused without appeal / change / re-ask, repeatable)
- Bus assigned to Trajectory
- bus line groups overlapping Trajectories, assigned category
- Customer subscribes to MENSO
- User introduces MENSO card in Ticket machine → registers Trip
- Trips generate monthly Invoice
- Invoice ↔ Payment (any order)
- MENSO + personal data → optimise routes, frequency of bus lines
