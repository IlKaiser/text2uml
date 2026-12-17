## Classes
- SensorController: stores apartment info
- Sensor (abstract): vendor-id (unique), description, unit {CELSIUS, WATT}; last value (quick access)
- TemperatureSensor: min, max value range
- PowerSensor: total power consumption (counter reading); plug-and-play between power-socket and appliance
- Apartment: address, email (optional)
- Inhabitant: username, password; some have administrative rights (configure sensors, reassign room, change description)
- Room: description
- Value: timestamp, value (float)
- Threshold: per sensor
- E-Monitor (external system): checks thresholds, sends alert messages

## Relationships
- SensorController 1 — reports/connected sensors 1..* Sensor
- SensorController 1 — stores 1 Apartment
- Apartment 1 — 1..* Inhabitant
- Apartment 1 — 2..* Room
- Inhabitant many — log on/query 1 SensorController
- Inhabitant 1 — specifies threshold * Sensor
- Sensor 1 — specifies 1 Threshold
- Room 1 — assigned exactly 1 : Sensor *
- Sensor 1 — has 0..* Value
- E-Monitor 1 — checks thresholds of * Sensor
- E-Monitor 1 — sends alert via 1 E-Home-2020 system
