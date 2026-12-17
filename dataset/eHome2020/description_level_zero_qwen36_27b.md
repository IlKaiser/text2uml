### Classes
- SensorController — stores apartment information, handles login (username, password), processes value queries, manages sensor thresholds
- Apartment — address, optional email address
- Inhabitant — username, password, optional administrative rights
- Sensor — unique vendor-id, description, unit (CELSIUS, WATT), configurable threshold
- TemperatureSensor — valid value range (min, max)
- PowerSensor — counter reading for total power consumption, plug-and-play installation
- Room — description
- MeasuredValue — timestamp, floating point value, direct last-value access
- E-Monitor — external system, automatic threshold checking, alert message generation

### Relationships
- SensorController (1 -> 1) Apartment, (its stored details, managed login credentials)
- Apartment (1 -> 0..*) Inhabitant, (their username and password data for access)
- Inhabitant (0..* -> 0..*) Sensor, (its value queries, threshold settings)
- E-Monitor (1 -> 0..*) Sensor, (its automatic limit verification, email alert triggers upon exceedance, conditional on apartment email specification)
- Inhabitant (0..* -> 0..*) Sensor, (administrative rights for its location reassignment, description edits)
- Sensor (0..* -> 1) Room, (single-space assignment per device)
- Apartment (1 -> 2..*) Room, (minimum of two described areas)
- Sensor (1 -> 0..*) MeasuredValue, (its archived timestamps, floating point readings), enabling direct retrieval of the latest entry.
