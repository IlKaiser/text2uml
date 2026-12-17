## Classes

- **GasStation** — ID, address
- **FuelPump** — number, isSelfService
- **Fuel** — name, octaneRating
- **DailyPrice** — date, pricePerLiter
- **FuelPurchase** — ID, litersDispensed

## Relationships

- GasStation has FuelPumps (1 -> 0..12, maximum 12, each identified by number).
- FuelPump offers Fuels (0..* -> 0..*).
- GasStation archives DailyPrices (1 -> 0..*).
- DailyPrice applies to one Fuel (0..* -> 1).
- DailyPrice is identified by one GasStation (0..* -> 1).
- FuelPurchase occurs at one FuelPump (0..* -> 1).
- FuelPurchase purchases one Fuel (0..* -> 1).
- FuelPurchase references one DailyPrice (0..* -> 1).
