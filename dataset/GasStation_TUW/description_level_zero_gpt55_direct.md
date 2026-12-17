## Classes

- GasStationChain — future electronic management of its gas stations.
- GasStation — unique ID, address.
- FuelPump — number, self-service flag.
- Fuel — unique name, octane rating.
- DailyPrice — date, price per liter, composite identity: date + Fuel + GasStation.
- FuelPurchase — unique ID, liters dispensed.

## Relationships

- GasStationChain to GasStation — 1 -> 1..* (its gas stations, electronic management scope).
- GasStation to FuelPump — 1 -> 1..12 (maximum 12 per station; each pump: 1 station).
- FuelPump to Fuel — 1 -> 1..* (its offered fuels).
- GasStation to DailyPrice — 1 -> 0..* (its archive: all daily fuel prices; each price: 1 station, identity part).
- Fuel to DailyPrice — 1 -> 0..* (each price: 1 fuel, identity part).
- FuelPump to FuelPurchase — 1 -> 0..* (each purchase: 1 pump).
- Fuel to FuelPurchase — 1 -> 0..* (each purchase: 1 purchased fuel).
- DailyPrice to FuelPurchase — 1 -> 0..* (each purchase: 1 daily price for its purchased fuel).
