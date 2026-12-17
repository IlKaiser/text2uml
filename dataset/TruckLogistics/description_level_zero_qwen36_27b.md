### Classes
Location — address
Driver — first name, last name
Vehicle — vehicle number
Truck — weight
Car — number of seats
Van —
Order — origin location, destination location, date of execution

### Relationships
Location (1 -> 0..*) Driver, (personnel with first and last names).
Location (1 -> 0..*) Vehicle, (transport units with vehicle numbers).
Order (1 -> 1..*) Driver, executed by it, carrying out a maximum of one assignment at any one time.
Order (1 -> 1) Location, (origin points for it).
Order (1 -> 1) Location, (destination points for it).
Vehicle (1 -> 0..1) Driver, (operator for it).
