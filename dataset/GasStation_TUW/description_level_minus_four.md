## Classes
- GasStation: ID (unique), address
- FuelPump: number (id), self-service
- Fuel: name (unique), octane rating
- DailyPrice: date, price per liter
- FuelPurchase: ID (unique), liters dispensed

## Relationships
- GasStation has FuelPump (max 12)
- FuelPump offers Fuel
- GasStation archives DailyPrice
- DailyPrice applies Fuel, GasStation
- FuelPurchase at FuelPump
- FuelPurchase of Fuel at DailyPrice
