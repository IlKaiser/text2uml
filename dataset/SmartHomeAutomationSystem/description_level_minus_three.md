## Classes
- smart home automation system (SHAS): manage smart home automation tasks; infrastructure map, activity log
- user
- owner: create/edit/activate/deactivate automation rule
- smart home: physical address
- room
- sensor device: device identifier; temperature sensor, movement sensor; activated/deactivated
- actuator (controller) device: device identifier; light controller, lock controller; activated/deactivated
- sensor reading: measured value, timestamp
- control command: lockDoor, turnOnHeating; timestamp, status (requested, completed, failed)
- alert
- automation rule: precondition, action; triggered timestamp
- precondition: Boolean expression, Boolean operators (AND, OR, NOT)
- relational term: refers to room, sensor, actuator, sensor reading, control command
- action: sequence of control command
- rule hierarchy

## Relationships
- smart home consists of rooms
- room contains sensor device, actuator device
- sensor device provides sensor reading
- control command sent to actuator device
- SHAS records sensor reading, control command in activity log
- owner owns smart home, sets up alert via automation rule
- automation rule has precondition, action
- precondition built from relational term
- only deactivated rule editable
- rule depends on / conflicts with rule → rule hierarchy
