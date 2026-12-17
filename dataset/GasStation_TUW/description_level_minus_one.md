## Classes
- GasStation: ID(unique), address
- FuelPump: number(id), selfService; max 12
- Fuel: name(unique), octaneRating
- DailyPrice: date, pricePerLiter; id{date,Fuel,GasStation}
- FuelPurchase: ID(unique), liters

## Relationships
- GasStation has FuelPump(max 12)
- FuelPump offers Fuel
- GasStation archives DailyPrice
- DailyPrice applies Fuel
- FuelPurchase at FuelPump
- FuelPurchase of Fuel at DailyPrice
