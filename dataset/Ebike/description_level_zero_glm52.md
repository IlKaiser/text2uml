## Classes

- **EBike** — composed of frame, drive system, controller
- **Frame** — material: steel
- **Wheel** — inserted into frame
- **DriveSystem** — composed of motor
- **Motor** — part of drive system
- **Controller** — states: On, Off, Charging; two variants (basic, advanced)
- **BasicController** — variant of controller
- **AdvancedController** — variant of controller; estimates next inspection Date
- **Battery** — removable; stored energy measured in Wh
- **Date** — next maintenance inspection date

## Relationships

- EBike has one Frame (1 -> 1), it made of steel.
- EBike has one DriveSystem (1 -> 1).
- EBike has one Controller (1 -> 1).
- Frame holds two Wheels (1 -> 2), they inserted into it.
- DriveSystem contains one Motor (1 -> 1).
- EBike connects to a removable Battery (1 -> 0..1), optional.
- Controller controls Battery (1 -> 0..1), only if one is connected.
- Controller commands DriveSystem (1 -> 1).
- Controller is parent of BasicController and AdvancedController (inheritance, 1 -> 2).
- AdvancedController estimates one Date (1 -> 1), it representing the next maintenance inspection.
