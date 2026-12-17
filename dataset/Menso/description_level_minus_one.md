## Classes
- Company "De Lijn"
- Bus: linenumber
- Line/BusLine: name, destination, pricecategory, routes, frequency
- Trajectory: status(approved/refused no appeal/change/operational next calendar year/suspended/cancelled); shorter/bifurcation/endpoints
- BusOnTrajectory
- TownAuthorities
- MENSOticket: season ticket, valid 1 year, price unknown advance
- MensoTrip: tripdatetime(time,date), line; price depends pricecategory
- MENSOcard
- TicketMachine: next bus door; registers time/date/line
- Invoice: monthly, total amount, discount up to 20%
- InvoiceLine
- Payment
- Customer/MENSOuser: name, homeaddress, officeaddress, workinghours; travelling patterns

## Relationships
- Company owns Buses, possesses Trajectories
- BusOnTrajectory assigns Bus→Trajectory; Bus used for Lines
- Line groups overlapping Trajectories (Line 2 Campus, Line 2 Boskant)
- Company asks TownAuthorities approval (repeatable: refuse/ask change→reask/give)
- MensoTrip via MENSOcard + TicketMachine on Line
- Trips collected→monthly Invoice(InvoiceLine)
- Customer invoiced, granted discount; Invoicing/Payment any order
- Customer subscribes MENSO, provides personal data→detect patterns→optimise routes/frequency
- Alt pay: buy ticket/other card
