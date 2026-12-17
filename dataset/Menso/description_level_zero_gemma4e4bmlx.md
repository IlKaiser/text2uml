Classes
Company — operates bus lines, possesses trajectories
Bus — has a line number
Line — groups overlapping trajectories, has a category
Trajectory — requires approval, can be suspended or cancelled
Authority — approves trajectories
MENSO_Ticket — valid for one year, price depends on Line's category
Customer — subscribes to MENSO, pays invoices
Trip — registers time and date, uses a Line
Invoice — generated monthly, includes discount calculation
PersonalData — home address, office address, working hours

Relationships
Company -> Trajectory (1 -> 0..*) (it requires approval from Authority)
Authority <-> Trajectory (1 -> 0..*) (they may request changes or refuse its application)
Line -> Bus (1 -> 0..*) (it groups many buses)
Line -> Trajectory (1 -> 0..*) (it groups overlapping ones, sometimes skipping sections)
MENSO_Ticket -> Line (1 -> 1) (its price depends on the category of that line)
Customer -> Trip (1 -> 0..*) (he registers a trip using its card)
Trip -> Line (1 -> 1) (it records the line used)
Invoice -> Trip (1 -> 0..*) (it is generated from many trips)
Customer -> Invoice (1 -> 0..*) (they receive and pay it)
Customer -> PersonalData (1 -> 1..*) (he provides data when subscribing to MENSO)
