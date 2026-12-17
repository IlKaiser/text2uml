## Classes
- SHAS: manages automation tasks; infrastructure map
- User
- Owner(User)
- SmartHome: physical address
- Room
- SensorDevice: deviceIdentifier; types(temperature,movement); activated/deactivated
- ActuatorDevice(controller): deviceIdentifier; types(light,lock); activated/deactivated
- SensorReading: measuredValue, timestamp
- ControlCommand: predefined(lockDoor,turnOnHeating), timestamp, status(requested/completed/failed)
- ActivityLog
- Alert
- AutomationRule: precondition(Boolean expr:relational terms+AND/OR/NOT), action(sequence ControlCommands), triggered timestamp; created/edited/activated/deactivated(edit only if deactivated)

## Relationships
- SHAS manages SmartHome; recognizes/updates infrastructure map
- SmartHome consists of Rooms
- Room contains SensorDevice, ActuatorDevice
- SensorDevice periodically provides SensorReading
- ControlCommand sent to ActuatorDevice
- ActivityLog records SensorReadings+ControlCommands
- Owner sets up/manages Alerts, AutomationRules
- relational terms refer to Room, Sensor, Actuator, SensorReading, ControlCommand
- AutomationRule depends on/conflicts with AutomationRule (rule hierarchy)
