## Classes
- EBike
- Frame: steel
- DriveSystem
- Controller: state {On, Off, Charging}
- Wheel
- Motor
- Battery: storedEnergy Wh; removable
- BasicController
- AdvancedController: estimate next inspection Date

## Relationships
- EBike composed of Frame, DriveSystem, Controller
- Frame has 2 Wheels
- DriveSystem composed of Motor
- EBike connected to Battery 0..1
- Controller controls Battery (if connected), commands DriveSystem
- BasicController, AdvancedController inherit Controller
