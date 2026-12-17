## Classes

- GasStationChain — future electronic management role for its gas stations.
- GasStation — unique ID, address.
- FuelPump — number identifier, self-service flag.
- Fuel — unique name, octane rating.
- DailyPrice — composite identifier: date + Fuel + GasStation, price per liter.
- FuelPurchase — unique ID, liters dispensed.

## Relationships

- GasStationChain to GasStation, 1 -> many (its gas stations, future electronic management).
- GasStation to FuelPump, 1 -> 0..12 (station pumps, maximum 12; pump number identifier).
- FuelPump to Fuel, * -> * (offered fuels at pump).
- GasStation to DailyPrice, 1 -> 0..* (archives all daily prices; station part of DailyPrice identifier).
- Fuel to DailyPrice, 1 -> 0..* (fuel applicability; fuel part of DailyPrice identifier).
- FuelPump to FuelPurchase, 1 -> 0..* (purchase pump recorded).
- Fuel to FuelPurchase, 1 -> 0..* (purchased fuel recorded).
- DailyPrice to FuelPurchase, 1 -> 0..* (daily price for purchased fuel recorded).
