## Classes
- House: address, building material(wood/brick/concrete)
- Basement: size, name; types: EarthBasement(humidity level), ConcreteBasement
- SemiDetachedHouse (House): own garden, windows
- Carport: double, flat roof
- Garage: automatic garage door
- Company: name, address
- JobLog: hours, agreed price

## Relationships
- House 0..1 Basement
- Basement {disjoint,complete}: EarthBasement, ConcreteBasement
- SemiDetachedHouse: two Carports XOR one Garage
- House serviced by several Company; job information → JobLog
