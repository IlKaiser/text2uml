## Classes
- SHAS: infrastructure map; activity log; runtimeelement
- User; owners: subtype
- SmartHome: physical address
- Room; name
- SensorDevice: deviceIdentifier(unique); devicestatus
- ActuatorDevice(Controller): deviceIdentifier(unique); devicestatus
- SensorReading: measuredValue; timestamp
- ControlCommand: commandtype(lockDoor,turnOnHeating); timestamp; commandstatus(requested,completed,failed); nextcommand
- ActivityLog
- alertrule/AutomationRule: precondition; action; rulestatus; created/edited/activated/deactivated; triggered timestamp; edit only if deactivated
- booleanexpression: AND/OR/NOT
- binaryexpression: leftexpr; rightexpr
- notexpression
- RelationalTerm
- commandsequence: action of ControlCommand

## Relationships
- SmartHome consists of Room
- Room contains SensorDevice, ActuatorDevice
- SensorDevice provides SensorReading
- ControlCommand sent to ActuatorDevice
- ActivityLog records SensorReading, ControlCommand for SmartHome
- owners set up/manage alertrule
- AutomationRule has precondition(booleanexpression), commandsequence
- booleanexpression from RelationalTerm(Room/Sensor/Actuator/SensorReading/ControlCommand)
- AutomationRule depends on/conflicts with AutomationRule
- SHAS records triggered active rule timestamp
