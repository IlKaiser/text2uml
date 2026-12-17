## Classes
- House: address, building material {wood, brick, concrete}
- Basement: size, name
- earth basement: humidity level
- concrete basement
- semi-detached house (House): own garden, windows
- Carport: double carport, flat roof
- Garage: automatic garage door
- Company: name, address
- JobLog: hours, agreed price

## Relationships
- House 0..1 Basement
- Basement = earth basement | concrete basement
- semi-detached house: two Carports | one Garage
- House serviced by several Companies
- JobLog: Company job in House
