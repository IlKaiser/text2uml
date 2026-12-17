## Classes
- House: address, buildingmaterial (wood/brick/concrete)
- Basement: size, name, quality; {earth, concrete}
- EarthBasement: humidity
- ConcreteBasement
- SemiDetachedHouse (House): garden, windows
- SemiDetachedWithCarport, SemiDetachedWithGarage
- Carport: doubleport, flatroof
- Garage: automatic garage door
- Company: name, address
- JobLog: hours, agreed price

## Relationships
- House 0..1 Basement
- SemiDetachedHouse: two Carports XOR one Garage
- House serviced by several Companies
- JobLog: Company carries out job in House
