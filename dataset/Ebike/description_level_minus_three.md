## Classes
- EBike
- frame: material=steel
- drive system
- controller: state{On,Off,Charging}
- wheel
- motor
- battery: stored energy(Wh, Watt-hours), removable
- basic controller
- advanced controller: estimate next Date inspection maintenance

## Relationships
- EBike composed of frame, drive system, controller
- frame has 2 wheels
- drive system composed of motor
- EBike connected to removable battery
- controller controls battery(if connected)
- controller commands drive system
- basic/advanced controller variants of controller
