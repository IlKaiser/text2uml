## Classes
- SmartHomeAutomationSystem (SHAS) — manages smart home automation tasks, records activity log.
- SmartHome — located at a physical address, consists of several Rooms (1 -> 1..*).
- Room — contains SensorDevices and ActuatorDevices (1 -> 0..*).
- SensorDevice — has a unique device identifier, provides SensorReadings (1 -> 0..*).
- ActuatorDevice — has a unique device identifier, receives ControlCommands (1 -> 0..*).
- SensorReading — records measured value and timestamp.
- ControlCommand — has a timestamp and status (e.g. requested, completed, failed).
- AutomationRule — has a precondition and an action, can be created, edited, activated, and deactivated by owners.
- Precondition — a Boolean expression constructed from relational terms.
- Action — a sequence of control commands.

## Relationships
- SmartHomeAutomationSystem (1 -> 1) manages SmartHome, which consists of several Rooms (1 -> 1..*).
- Room (1 -> 0..*) contains SensorDevices and ActuatorDevices (1 -> 0..*).
- SensorDevice (1 -> 0..*) provides SensorReadings (1 -> 0..*).
- ActuatorDevice (1 -> 0..*) receives ControlCommands (1 -> 0..*).
- AutomationRule (1 -> 0..*) has a Precondition and an Action.
- Precondition (1 -> 0..*) refers to Rooms, SensorDevices, ActuatorDevices, SensorReadings, and ControlCommands.
- Action (1 -> 0..*) consists of a sequence of ControlCommands.
- AutomationRules can depend on or conflict with other AutomationRules (1 -> 0..*), thus a complex rule hierarchy can be designed.
