## Classes
- EBike — composed product.
- Frame — material: steel.
- DriveSystem — propulsion subsystem.
- Controller — states: On | Off | Charging; planned variants: BasicController, AdvancedController.
- BasicController — its basic variant.
- AdvancedController — its advanced variant; operation: estimate next maintenance inspection Date.
- Wheel — frame wheel.
- Motor — drive component.
- Battery — removable; storedEnergy: Watt-hours (Wh).
- Date — next maintenance inspection date value.

## Relationships
- EBike and Frame, 1 -> 1, composition, it composed of it.
- EBike and DriveSystem, 1 -> 1, composition, it includes it.
- EBike and Controller, 1 -> 1, composition, it includes it.
- Frame and Wheel, 1 -> 2, two Wheels inserted into it.
- DriveSystem and Motor, 1 -> 1, composition, it composed of it.
- EBike and Battery, 1 -> 0..1, connection to it (removable).
- Controller and Battery, 1 -> 0..1, control, connected one only.
- Controller and DriveSystem, 1 -> 1, command, it commands it.
- BasicController and Controller, 1 -> 1, specialization, it is its basic variant.
- AdvancedController and Controller, 1 -> 1, specialization, it is its advanced variant.
- AdvancedController and Date, 1 -> 1, estimate, it estimates next maintenance inspection Date.
