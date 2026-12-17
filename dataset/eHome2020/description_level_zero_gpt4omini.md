## Classes
- SensorController — stores apartment information, manages sensors, allows user login.
- Apartment — has an address, consists of at least two Rooms, has Inhabitants.
- Inhabitant — can log on, query sensor values, specify thresholds, may have administrative rights.
- Sensor — has a unique vendor-id, description, unit, and is assigned to exactly one Room.
- TemperatureSensor — has a valid value range (min, max).
- PowerSensor — stores total power consumption as counter reading.
- Room — has a description.
- Value — has a timestamp and a corresponding floating point number.
- EMonitor — checks thresholds for each Sensor, sends alert messages if thresholds are exceeded.

## Relationships
- Apartment (1) -> Inhabitant (1 -> 0..*), each inhabitant belongs to one apartment.
- Apartment (1) -> Room (1 -> 0..*), each room belongs to one apartment.
- Room (1) -> Sensor (1 -> 0..*), each sensor is assigned to one room.
- Sensor (1) -> Value (1 -> 0..*), each sensor can have multiple measured values.
- EMonitor (1) -> Sensor (1 -> 0..*), it checks thresholds for each sensor automatically.
- Inhabitant (1) -> Sensor (1 -> 0..*), inhabitants can configure multiple sensors if they have administrative rights.
