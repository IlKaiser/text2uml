Classes
EBike — frame, drive system, controller
Frame — steel material
DriveSystem — motor
Controller — states (On, Off, Charging), variants (Basic, Advanced)
Battery — stored energy (Wh)
Motor —

Relationships
EBike 1 -> 1 Frame, DriveSystem, Controller.
EBike 1 -> 0..1 Battery (removable).
Frame has two wheels inserted into it.
DriveSystem 1 -> 1 Motor.
Controller 1 -> 1 DriveSystem (commands it).
Controller 1 -> 0..1 its battery (controls it), advanced controllers estimating the next inspection date.
