## Classes

- **House** — address, buildingMaterial (wood, brick, or concrete)
- **Basement** — size, name (abstract; exactly two subtypes)
- **EarthBasement** — humidityLevel (subtype of Basement)
- **ConcreteBasement** — (subtype of Basement)
- **SemiDetachedHouse** — hasGarden, windowCount (subtype of House)
- **Carport** — isDouble, hasFlatRoof
- **Garage** — hasAutomaticDoor
- **Company** — name, address
- **JobLog** — hours, agreedPrice

## Relationships

- House has at most one Basement (1 -> 0..1), optional.
- Basement has exactly two subtypes: EarthBasement and ConcreteBasement (1 -> 2, specialization).
- SemiDetachedHouse is a subtype of House (specialization).
- SemiDetachedHouse has either two Carports (1 -> 2) or one Garage (1 -> 1), exclusive choice.
- House is serviced by several Companies (1 -> 0..*).
- Company carries out a job in a House, recorded in a JobLog (Company 1 -> 0..* JobLog, House 1 -> 0..* JobLog), linking both.
