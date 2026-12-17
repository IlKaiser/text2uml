## Classes
- Company "De Lijn"
- Bus: line number, destination
- Line: category, type; groups overlapping trajectories; e.g. "Line 2 Campus","Line 2 Boskant"
- Trajectory: approved/operational/suspended/cancelled; operational next calendar year
- authority (town): approve/refuse/request change
- MENSO ticket: valid one year; price unknown in advance
- Trip: time, date, line; price depends on line category
- MENSO card
- Ticket machine: next to bus door
- Invoice: monthly, total amount, discount up to 20%
- Payment
- Customer/MENSO user: home address, office address, working hours
- pattern (travelling habits)
- system

## Relationships
- Company owns Buses, possesses Trajectories, tests MENSO
- Buses assigned to Trajectory after approval
- Line groups overlapping Trajectories
- authority approves Trajectory (repeatable refuse/change/re-ask)
- Line assigned category
- user introduces card in ticket machine → system registers Trip (time,date,line)
- Trips generate monthly Invoice → Customer
- Invoice ↔ Payment any order
- Customer subscribes MENSO, provides personal data/information
- combine card information + personal information → detect patterns → optimise routes/frequency of lines
- user without card pays usual way (buy ticket / other type of card)
