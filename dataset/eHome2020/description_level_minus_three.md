## Classes
- SensorController: stores apartment info
- Sensor(abstract): vendor-id unique, description, unit{CELSIUS,WATT}; last value direct
- temperature sensor: min,max range
- power sensor: total power consumption(counter reading); plug-and-play power-socket↔appliance
- Apartment: address; email address optional; ≥2 rooms
- Room: description
- Inhabitant: username, password; administrative rights optional
- Value: timestamp, value(float)
- E-Monitor: external; checks thresholds
- Threshold per sensor

## Relationships
- Sensors report values to SensorController
- Inhabitant logs on to SensorController, queries values, specifies threshold per sensor
- Admin Inhabitant configures sensors: assign room, change description
- Sensor assigned exactly one Room
- Apartment has inhabitants, rooms
- Sensor has measured Values
- E-Monitor sends alert messages via E-Home-2020 if threshold exceeded and email specified
