**Classes**
EBike — frame, drive system, controller
Frame — steel material, wheel slots
DriveSystem — motor, controller commands
Motor — drive system component
Wheel — frame insert
Battery — removable, stored energy (Wh)
Controller — states (On, Off, Charging), battery control, drive system command
BasicController — controller variant
AdvancedController — controller variant, maintenance Date estimation
Date — inspection target

**Relationships**
EBike and Frame (1 -> 1), steel material, it holds two wheels.
EBike and DriveSystem (1 -> 1), mechanical assembly, it houses a motor.
EBike and Controller (1 -> 1), electronic unit, it manages states.
Frame and Wheel (1 -> 2), rotational parts, they attach to it.
DriveSystem and Motor (1 -> 1), power source, it drives the system.
EBike and Battery (1 -> 0..1), removable unit, it stores energy in Wh.
Controller and Battery (1 -> 0..1), connection conditional, it regulates power.
Controller and DriveSystem (1 -> 1), operational link, commanding power delivery, it issues commands.
Controller and BasicController (1 -> 1), standard variant, it lacks scheduling.
Controller and AdvancedController (1 -> 1), enhanced variant, it estimates next maintenance Date.
AdvancedController and Date (1 -> 1), inspection target, it tracks timing.
