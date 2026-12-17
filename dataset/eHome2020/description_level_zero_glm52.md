## Classes

- **E-Home-2020** — system (contains multiple sensors, attaches to E-Monitor, relays its alerts).
- **SensorController** — connects to them, stores apartment info with inhabitants, accepts their logon (username, password).
- **Sensor** — vendor-id (unique), description (e.g. "temperature radiator living room" or "power consumption microwave oven"), unit (CELSIUS or WATT), threshold, reports values to it, (room assignment: exactly one).
- **TemperatureSensor** — subtype of Sensor, valid value range (min, max).
- **PowerSensor** — subtype of Sensor, total power consumption as counter reading, (plug-and-play between power-socket and respective appliance).
- **Inhabitant** — username, password, administrative rights (some), queries values, specifies thresholds, configures sensors.
- **Apartment** — address, email address (optional), at least two rooms.
- **Room** — description (e.g. "living room").
- **Value** — timestamp, value (floating point), last value directly accessible.
- **E-Monitor** — external system, checks thresholds per sensor, sends alert messages.
- **HomeTec** — small company, building engineering domain, manufactures sensors (installable in private homes), (Aachen, same location as software company).

## Relationships

- E-Home-2020 contains multiple Sensors (1 -> 0..*).
- They report their values to a connected SensorController (0..* -> 1).
- It stores information about one Apartment with its inhabitants (1 -> 1).
- It has Inhabitants (1 -> 0..*).
- They log on to it using username and password (0..* -> 1).
- They query values for each installed Sensor (0..* -> 0..*).
- They specify a threshold for each Sensor (0..* -> 0..*).
- E-Monitor is attached to E-Home-2020 (1 -> 1).
- It checks all thresholds for each Sensor automatically (1 -> 0..*).
- It sends alert messages via E-Home-2020 (1 -> 1), (threshold exceeded, email address specified for apartment).
- Some Inhabitants have administrative rights (0..* -> 0..*), (configure Sensors: assign to new Room, change description).
- TemperatureSensor and PowerSensor are subtypes of Sensor.
- Each is assigned to exactly one Room (0..* -> 1).
- Apartment consists of at least two Rooms (1 -> 2..*).
- Each Sensor has system-stored measured Values (1 -> 0..*).
- Its last Value is directly accessible (1 -> 0..1).
- HomeTec manufactures Sensors (1 -> 0..*).
