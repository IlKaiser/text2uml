## Classes
- House: address, building material (wood/brick/concrete)
- basement: size, name
- earthbasement: humidity level
- concretebasement
- SemiDetachedHouse: own garden, number of windows
- Carport: double carports, flat roof
- Garage: automatic garage door
- Company: name, address
- JobLog: number of hours, agreed price

## Relationships
- House may have basement
- basement is-a earthbasement; basement is-a concretebasement
- SemiDetachedHouse is-a House
- SemiDetachedHouse has two Carport or one Garage
- Company services House
- JobLog records Company job in House
