## Project Context

As a project manager at a medium-sized software company, you are responsible for successfully implementing the system described below. The first five tasks of this exam will guide you through producing a specification step by step.

**Short description:** An infrastructure and software platform for capturing energy consumption data in private homes.

**The customer:** HomeTec is a small building-engineering company that manufactures sensors for installation in private homes. Like your own company, it is located in Aachen.

## Detailed System Description

The system "E-Home-2020" consists of multiple sensors that report their values to a connected **SensorController**. The SensorController also stores information about the apartment and its inhabitants.

Inhabitants log on to the SensorController with a username and password. Once logged on, they can:
- Query the values of any installed sensor.
- Define a threshold for each sensor.

An external system, **"E-Monitor"**, is attached to E-Home-2020 and automatically checks every sensor's threshold. If a threshold is exceeded and an email address has been specified for the apartment, E-Monitor sends alert messages via E-Home-2020.

Some inhabitants have administrative rights, allowing them to configure sensors—for example, assigning a sensor to a different room or changing its description.

## Sensors, Values, and Apartment Structure

HomeTec currently manufactures two types of sensors:
- **Temperature sensors**, which have a valid value range (min, max).
- **Power sensors**, installed plug-and-play between the power socket and the appliance; they store total power consumption as a counter reading.

Every sensor has:
- A unique vendor ID.
- A description (e.g., "temperature radiator living room" or "power consumption microwave oven").
- A unit, which is either CELSIUS or WATT.

Each sensor is assigned to exactly one room. An apartment has an address and consists of at least two rooms. Each room has a description (e.g., "living room").

For each sensor, the system stores measured values that can be queried. Each value consists of a timestamp and the measured value as a floating-point number. For quick access, a sensor's most recent value can be retrieved directly.

## Project Goal

The goal is to develop a prototype that runs on a specific target platform in a specific environment and provides the essential functionality.
