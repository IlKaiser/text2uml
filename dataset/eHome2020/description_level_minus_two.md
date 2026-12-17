## Classes
- E-Home-2020: system, platform; prototype, goal essential functionality, target platform, environment
- company: medium-sized software; project manager
- HomeTec: building engineering, Aachen; manufactures sensors
- SensorController: stores apartment info
- Sensor(abstract): vendor-id unique, description, unit{CELSIUS,WATT}, threshold, last value
- TemperatureSensor: min, max
- PowerSensor: total power consumption(counter reading); plug-and-play power-socket↔appliance
- Apartment: address, email address
- Room: description
- Inhabitant: username, password; administrative rights
- Value: timestamp, value(float)
- E-Monitor: external System; checks thresholds, sends alert messages

## Relationships
- Sensor →reports values→ SensorController
- SensorController →stores→ Apartment
- Apartment →has→ Inhabitant
- Apartment →≥2→ Room
- Sensor →exactly 1→ Room
- Inhabitant →log on, query values, specify threshold; admin: configure sensors, assign room, change description→ Sensor
- Sensor →has→ Value(measured, stored)
- E-Monitor →attached→ E-Home-2020; alert if threshold exceeded & email specified
- specification step-by-step
