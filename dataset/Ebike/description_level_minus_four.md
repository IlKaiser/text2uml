## Classes
- EBike
- Frame: material=steel
- DriveSystem
- Controller: state{On,Off,Charging}
- Wheel
- Motor
- Battery: storedEnergy(Wh), removable
- BasicController
- AdvancedController: estimate next inspection Date

## Relationships
- EBike composed of Frame, DriveSystem, Controller
- Frame inserted 2 Wheel
- DriveSystem composed of Motor
- EBike connected to Battery
- Controller controls Battery
- Controller commands DriveSystem
- BasicController variant of Controller
- AdvancedController variant of Controller
