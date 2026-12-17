## Classes
- GasStation: ID (unique), address
- FuelPump: number (id), self-service (bool)
- Fuel: name (unique), octane rating
- DailyPrice: date, price per liter; id by (date, Fuel, GasStation)
- FuelPurchase: ID (unique), litersDispensed

## Relationships
- GasStation 1 — FuelPump 1..12
- FuelPump 1..* — Fuel 1..* offered
- GasStation 1 — DailyPrice 0..* archives
- Fuel 1 — DailyPrice 0..*
- FuelPump 1 — FuelPurchase 0..*
- Fuel 1 — FuelPurchase 0..*
- DailyPrice 1 — FuelPurchase 0..*
