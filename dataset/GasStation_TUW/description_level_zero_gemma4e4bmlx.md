Classes
GasStation — ID, address
FuelPump — number, self-service status
Fuel — name, octane rating
DailyPrice — date, price per liter
FuelPurchase — ID, liters dispensed

Relationships
GasStation 1 -> 0..12 FuelPump (maximum 12 pumps)
FuelPump 1 -> 0..* Fuel (fuels offered at it)
GasStation 1 -> 0..* DailyPrice (archives all prices)
Fuel 1 -> 0..* DailyPrice (prices applying to its type)
DailyPrice 1 -> 0..* FuelPurchase (purchases referencing its price)
FuelPump 1 -> 0..* FuelPurchase (purchases made at it)
