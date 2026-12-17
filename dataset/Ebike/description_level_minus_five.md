## Classes
- EBike
- Frame: steel
- DriveSystem
- Controller: state {On, Off, Charging}
- Motor
- Battery: storedEnergy (Wh), removable
- BasicController
- AdvancedController: estimate next inspection Date

## Relationships
- EBike 1 composed-of Frame 1
- EBike 1 composed-of DriveSystem 1
- EBike 1 composed-of Controller 1
- Frame 1 inserted Wheel 2
- DriveSystem 1 composed-of Motor 1
- EBike 1 connected Battery 0..1
- Controller 1 controls Battery 0..1
- Controller 1 commands DriveSystem 1
- BasicController inherits Controller
- AdvancedController inherits Controller
