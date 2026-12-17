## Smart Home Automation System (SHAS)

SHAS enables various users to automatically manage smart home automation tasks.

**Structure**
- A **smart home** is located at a physical address and consists of several **rooms**.
- Each room may contain **sensor devices** and **actuator (controller) devices** of different types (e.g., temperature sensor, movement sensor, light controller, lock controller).
- Each sensor and actuator has a unique **device identifier**.
- When a sensor or actuator is activated or deactivated, SHAS detects the change and updates its infrastructure map.

**Operation**
- While operational, each sensor periodically provides **sensor readings**, each recording a measured value and a timestamp.
- A predefined set of **control commands** (e.g., lockDoor, turnOnHeating) can be sent to actuators. Each command records a timestamp and a status (e.g., requested, completed, failed).
- SHAS records all sensor readings and control commands for a smart home in an **activity log**.

**Automation Rules**
- A home owner sets up and manages relevant alerts by defining **automation rules**.
- Each automation rule has a **precondition** and an **action**:
  - The **precondition** is a Boolean expression built from relational terms connected by the operators AND, OR, and NOT. Atomic relational terms may refer to rooms, sensors, actuators, sensor readings, and control commands.
  - The **action** is a sequence of control commands.
- Example rule:
  > **when** actualTemperature by Device #1244 in Living Room < 18 **and** window is closed
  > **then** turnOnHeating in Living Room
- Owners can create, edit, activate, and deactivate rules. Only deactivated rules can be edited.
- Rules can depend on or conflict with other rules, allowing a complex rule hierarchy to be designed.
- SHAS records each time an active rule is triggered, using a timestamp.
