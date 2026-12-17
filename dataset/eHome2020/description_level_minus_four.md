## Classes
- SensorController
- Sensor: vendor-id (unique), description, unit (CELSIUS|WATT); threshold; last value
- TemperatureSensor: min, max
- PowerSensor: counter reading (total power consumption)
- Apartment: address, email address
- Inhabitant: username, password; administrative rights (some)
- Room: description
- Value: timestamp, value (float)
- E-Monitor (external)

## Relationships
- Sensor reports values to SensorController
- SensorController stores Apartment
- Apartment has ≥2 Room
- Apartment has Inhabitant
- Inhabitant logs on SensorController via username, password
- Inhabitant queries Value of Sensor
- Inhabitant specifies threshold for Sensor
- Inhabitant configures Sensor: assign Room, change description
- Sensor assigned exactly one Room
- TemperatureSensor is-a Sensor
- PowerSensor is-a Sensor
- Sensor has Value (measured, stored)
- E-Monitor attached SensorController
- E-Monitor checks threshold of Sensor
- E-Monitor sends alert via E-Home-2020 (threshold exceeded, Apartment email)
