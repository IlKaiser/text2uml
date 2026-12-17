## Classes
- SensorController: stores apartment/resident info; receives sensor values
- Sensor (abstract): vendor-id (unique), description/label, unit {CELSIUS, WATT}, threshold, lastValue
- PowerSensor/powermeter: totalconsumption (counter reading); plug-and-play power-socket↔appliance
- TemperatureSensor: min, max
- Apartment: address, email
- Room: description
- Resident/Inhabitant: username, password, isadmin
- Measurement/Value: timestamp, value (float)
- E-Monitor: external; checks thresholds, sends alert messages

## Relationships
- SensorController connects Sensors, stores Apartment
- Apartment has ≥2 Rooms, has Residents
- Sensor→exactly 1 Room
- Resident logs on SensorController, queries values, specifies threshold
- isadmin Resident configures Sensor (assign new Room, change description)
- Sensor has Measurements (last value quick-access)
- E-Monitor attached to E-Home-2020, sends alerts via E-Home-2020
