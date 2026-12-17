## Classes

House — address, building material (wood, brick, concrete).  
Basement — size, name.  
EarthBasement — humidity level.  
ConcreteBasement — Basement subtype.  
SemiDetachedHouse — House subtype, own garden flag, window count.  
Carport — double carport flag, flat roof flag.  
Garage — automatic garage door flag.  
Company — name, address.  
JobLog — number of hours, agreed price.

## Relationships

House to Basement, 1 -> 0..1 (optional for it; the optional one has size, name).  
Basement to EarthBasement, 1 -> 0..1 (it is exactly one earth-or-concrete type; this type adds humidity level).  
Basement to ConcreteBasement, 1 -> 0..1 (it is exactly one earth-or-concrete type; XOR complete with the other subtype).  
House to SemiDetachedHouse, 1 -> 0..1 (it may be this special type; this type adds own garden flag, window count).  
SemiDetachedHouse to Carport, 1 -> 0 or 2 (it has exactly two in the carport option; XOR with the garage option).  
SemiDetachedHouse to Garage, 1 -> 0..1 (it has one in the garage option; XOR with the two-carport option).  
House to Company, 1 -> several (it is serviced by them; their names, addresses stored).  
Company to JobLog, 1 -> 0..* (one entry per job by it in one house), recording number of hours and agreed price.  
House to JobLog, 1 -> 0..* (one entry per company job in it; each entry: one house).
