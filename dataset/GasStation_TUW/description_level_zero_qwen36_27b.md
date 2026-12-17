### Classes
GasStation — unique ID, address
FuelPump — number, self-service status
Fuel — name, octane rating
DailyPrice — date, price per liter
FuelPurchase — ID, liters dispensed

### Relationships
GasStation (1) -> FuelPump (0..12), (maximum twelve units per location, number and self-service status assigned), it manages them.
FuelPump (1) -> Fuel (0..*), (various types available at its nozzle, name and octane rating recorded), it dispenses them.
GasStation (1) -> DailyPrice (0..*), (all daily fuel prices archived by it, date and cost per liter logged), it publishes them.
DailyPrice (1) -> Fuel (1), (fuel type identification, name and octane rating referenced), it applies to it.
DailyPrice (1) -> GasStation (1), (location identification, unique ID and address linked), it belongs to it.
FuelPurchase (1) -> FuelPump (1), (dispensing point identification, number and self-service status noted), it occurs at it.
FuelPurchase (1) -> Fuel (1), (product identification, name and octane rating captured), it involves it.
FuelPurchase (1) -> DailyPrice (1), (rate identification, date and cost per liter applied), it uses it.
