## Classes

EBike — composed product.  
Frame — material: steel.  
DriveSystem — subsystem.  
Controller — states: On, Off, Charging.  
Wheel — inserted part.  
Motor — part.  
Battery — removable, storedEnergy: Wh.  
BasicController — planned variant.  
AdvancedController — planned variant, estimates next maintenance inspection Date for the bike.

## Relationships

EBike — Frame, 1 -> 1, composition (its frame).  
It — DriveSystem, 1 -> 1, composition (its drive system).  
It — Controller, 1 -> 1, composition (its controller).  
It — Battery, 1 -> 0..1, connection (removable target).  
Frame — Wheel, 1 -> 2, insertion (two wheels per frame).  
DriveSystem — Motor, 1 -> 1, composition (its motor).  
Controller — Battery, 1 -> 0..1, control (connected target only), controlling it only on connection.  
It — DriveSystem, 1 -> 1, command.  
It — BasicController, generalization, planned variant (multiplicity not applicable).  
It — AdvancedController, generalization, planned variant (multiplicity not applicable).
