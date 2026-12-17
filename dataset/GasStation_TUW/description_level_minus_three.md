## Classes
- gas station: ID (unique), address
- fuel pump: number (id), self-service; max 12
- Fuel: name (unique), octane rating
- daily price: id{date, fuel, gas station}, price per liter
- fuel purchase: ID (unique), number of liters

## Relationships
- gas station has fuel pump (max 12)
- fuel pump offers fuel
- gas station archives daily price
- daily price applies to fuel
- fuel purchase at fuel pump
- fuel purchase of fuel at daily price
