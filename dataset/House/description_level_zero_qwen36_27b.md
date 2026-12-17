### Classes
House — address, building material (wood, brick, concrete)
Basement — size, name
EarthBasement — humidity level
ConcreteBasement — (inherits size, name)
SemiDetachedHouse — garden ownership, window count
Carport — double status, flat roof status
Garage — automatic door status
Company — name, address
JobLog — hours, agreed price

### Relationships
House links to Basement (1 -> 0..1, size and name attributes), with exactly two subtypes, EarthBasement (humidity level attribute) and ConcreteBasement.
It extends to SemiDetachedHouse (1 -> 1, garden ownership and window count attributes), with exactly two Carports (1 -> 2, double status and flat roof attributes) or one Garage (1 -> 1, automatic door attribute) mandatory.
It associates with Company (1 -> *, name and address attributes), with JobLog (1 -> *, hours and agreed price attributes), capturing service event details.
