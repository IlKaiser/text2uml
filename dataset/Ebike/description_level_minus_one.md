## Classes
- EBike
- Frame: steel
- DriveSystem
- Motor
- Controller: currentState {On, Off, Charging}
- BasicController
- AdvancedController: estimate next inspection Date
- Wheel
- Battery: storedEnergy (Wh), removable

## Relationships
- EBike composed of Frame, DriveSystem, Controller
- Frame has 2 Wheels
- DriveSystem composed of Motor
- EBike connected to Battery (0..1)
- Controller controls Battery (if connected), commands DriveSystem
- BasicController, AdvancedController extend Controller
