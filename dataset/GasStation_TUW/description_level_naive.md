A gas station chain wants to manage its gas stations electronically. Model the following situation as a UML class diagram:

- **Gas Station**: has a unique ID and an address. It has up to 12 **fuel pumps**.
- **Fuel Pump**: identified by a number, records whether it is self-service, and offers one or more **fuels**.
- **Fuel**: uniquely identified by its name, with an octane rating.
- **Daily Price**: each gas station archives all daily fuel prices. A daily price is identified by its date, the fuel it applies to, and the gas station. It records the price per liter.
- **Fuel Purchase**: uniquely identified by an ID. It records the fuel pump used, the fuel bought at a specific daily price, and the number of liters dispensed.
