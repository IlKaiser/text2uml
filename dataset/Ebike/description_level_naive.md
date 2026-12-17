Generate a class diagram of an EBike according to the following specifications:

- An **EBike** is composed of one **Frame** (made of steel), one **DriveSystem**, and one **Controller**.
- Each **Frame** has two **Wheels** inserted into it.
- A **DriveSystem** is composed of one **Motor**.
- Each **EBike** can be connected to at most one removable **Battery**. The **Battery** has a `storedEnergy` attribute measured in Watt-hours (Wh).
- A **Controller** can be in one of three states: On, Off, or Charging. It commands the **DriveSystem** and controls the **Battery** when one is connected.
- The **Controller** has two variants: **BasicController** and **AdvancedController**. The **AdvancedController** can estimate the next `Date` on which the bike should be inspected for maintenance.
