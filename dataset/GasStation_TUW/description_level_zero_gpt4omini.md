## Classes
- GasStation — unique ID, address, many FuelPumps (1 -> 0..12), archives DailyPrices.
- FuelPump — number, self-service indicator, offers many Fuels (1 -> 0..*).
- Fuel — unique name, octane rating.
- DailyPrice — date, applies to Fuel, applies to GasStation, price per liter.
- FuelPurchase — unique ID, purchased at FuelPump, purchased Fuel at DailyPrice, number of liters dispensed.

## Relationships
- GasStation, many FuelPumps (1 -> 0..12).
- FuelPump, many Fuels (1 -> 0..*).
- GasStation, many DailyPrices (1 -> 0..*).
- DailyPrice, applies to one Fuel (1 -> 1).
- DailyPrice, applies to one GasStation (1 -> 1).
- FuelPurchase, purchased at one FuelPump (1 -> 1).
- FuelPurchase, purchased one Fuel at one DailyPrice (1 -> 1).
