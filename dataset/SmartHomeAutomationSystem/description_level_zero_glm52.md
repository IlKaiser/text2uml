## Classes

- **SHAS** — manages automation tasks, recognizes device activation/deactivation, updates infrastructure map, records activity log, records rule triggers (with timestamp).
- **User** — various users of SHAS.
- **SmartHome** — physical address.
- **Room** — contained in a smart home.
- **SensorDevice** — unique device identifier, type (e.g. temperature sensor, movement sensor), activated/deactivated, periodically provides sensor readings.
- **ActuatorDevice** — unique device identifier, type (e.g. light controller, lock controller), activated/deactivated, receives control commands.
- **SensorReading** — measured value, timestamp.
- **ControlCommand** — timestamp, status (requested, completed, failed), examples (lockDoor, turnOnHeating).
- **ActivityLog** — records all sensor readings and control commands for a smart home.
- **Owner** — sets up and manages alerts, creates/edits/activates/deactivates automation rules.
- **AutomationRule** — precondition, action, activated/deactivated, triggered (timestamp), depends on or conflicts with other rules.
- **Precondition** — Boolean expression, relational terms connected by Boolean operators (AND, OR, NOT).
- **Action** — sequence of control commands.
- **RelationalTerm** — atomic, refers to rooms, sensors, actuators, sensor readings, control commands.

## Relationships

- SHAS offers Users (1 -> 0..*).
- SmartHome consists of Rooms (1 -> 1..*), they containing SensorDevices (1 -> 0..*) and ActuatorDevices (1 -> 0..*).
- SensorDevice provides SensorReadings (1 -> 0..*), each with a measured value and timestamp.
- ActuatorDevice receives ControlCommands (1 -> 0..*), each with a timestamp and status.
- SmartHome has an ActivityLog (1 -> 1), it recording all sensor readings and control commands.
- Owner manages AutomationRules for a SmartHome (1 -> 0..*), with create/edit/activate/deactivate actions (only deactivated rules editable).
- AutomationRule has one Precondition (1 -> 1) and one Action (1 -> 1).
- Precondition is constructed from RelationalTerms (1 -> 1..*) connected by Boolean operators (AND, OR, NOT).
- RelationalTerm may refer to Rooms, SensorDevices, ActuatorDevices, SensorReadings, and ControlCommands (0..* -> 0..* each).
- Action consists of a sequence of ControlCommands (1 -> 1..*).
- AutomationRule depends on or conflicts with other AutomationRules (0..* -> 0..*), enabling a complex rule hierarchy.
- SHAS records each trigger of an active AutomationRule (1 -> 0..*), with a timestamp.
