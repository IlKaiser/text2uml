Classes
SmartHome — physical address, contains rooms
Room — contains devices
SensorDevice — unique device identifier, provides readings
ActuatorDevice — unique device identifier, executes commands
Fuel — type of commodity
GasStation — location for pricing
DailyPrice — date, price per liter (identified by Date + Fuel + GasStation)
SensorReading — measured value, timestamp
ControlCommand — timestamp, status (requested, completed, failed)
ActivityLog — records readings and commands
Alert — relevant notification
Owner — manages rules
AutomationRule — precondition, action
Precondition — Boolean expression
Action — sequence of ControlCommands
RelationalTerm — refers to rooms, sensors, actuators, sensor readings, or control commands

Relationships
SmartHome -> 1..* Room (consists of)
Room -> 0..* SensorDevice (may contain)
Room -> 0..* ActuatorDevice (may contain)
SensorDevice -> 1..* SensorReading (provides periodically)
ActuatorDevice -> 0..* ControlCommand (receives commands)
SmartHome -> 1..* ActivityLog (records all readings and commands)
Owner -> 1..* AutomationRule (sets up and manages them)
AutomationRule -> 1 Precondition, 1 Action (has)
Precondition -> 1..* RelationalTerm (is constructed from terms connected by AND, OR, NOT)
Action -> 1..* ControlCommand (is a sequence of commands)
SmartHome -> 0..* Alert (can have relevant alerts)
