## Classes
- GasStation: ID(unique), address
- FuelPump: number(id), selfService
- Fuel: name(unique), octaneRating
- DailyPrice: date, pricePerLiter; id{date,Fuel,GasStation}
- FuelPurchase: ID(unique), liters

## Relationships
- GasStation has ≤12 FuelPump
- FuelPump offers Fuel
- GasStation archives DailyPrice, applies Fuel
- FuelPurchase at FuelPump, of Fuel at DailyPrice
