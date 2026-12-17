Classes
House — address, building material (wood, brick, concrete)
Basement — size, name
EarthBasement — humidity level
ConcreteBasement —
SemiDetachedHouse — garden status, window count
Carport — double carport status, flat roof status
Garage — automatic garage door status
Company — name, address
JobLog — date, hours, price

Relationships
House, Basement (1 -> 0..1), having a basement
Basement, EarthBasement (0..1 -> 1), being an earth type
Basement, ConcreteBasement (0..1 -> 1), being a concrete type
SemiDetachedHouse, Carport (1 -> 2), having two carports
SemiDetachedHouse, Garage (1 -> 1), or a garage
Company, House (1 -> 0..*), servicing it
JobLog, Company (1 -> 1), recording the job details
JobLog, House (1 -> 1), when a company carries out a job
