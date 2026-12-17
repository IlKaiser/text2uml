You are a project manager. You work at a medium-sized software company. You are responsible for the implementation of the system. The implementation must be successful. The system is described below. You will produce a specification. You produce it step-by-step. You do this in the first 5 tasks of this exam.

Short description: The system is an infrastructure. The system is also a software platform. The platform captures energy consumption data. It captures this data in private homes.

The customer: HomeTec is a small company. HomeTec works in building engineering. HomeTec manufactures sensors. These sensors can be installed in private homes. HomeTec is located in Aachen. Your company is also located in Aachen.

Detailed system description: The system is called "E-Home-2020". The E-Home-2020 system contains multiple sensors. Each sensor reports its values to a connected SensorController. The SensorController stores information about the apartment. The apartment has inhabitants. The SensorController stores information about these inhabitants.

Each inhabitant has a username. Each inhabitant has a password. An inhabitant logs on to the SensorController. The inhabitant uses the username. The inhabitant uses the password. An inhabitant queries values. The inhabitant does this for each installed sensor. An inhabitant specifies a threshold. The inhabitant does this for each sensor.

An external system is called "E-Monitor". The E-Monitor is attached to the E-Home-2020 system. The E-Monitor checks all thresholds. It does this for each sensor. It does this automatically. A sensor has a threshold. The sensor's threshold can be exceeded. An email address can be specified for the apartment. The threshold is exceeded. An email address has been specified for the apartment. Then the E-Monitor sends alert messages. The E-Monitor sends these alert messages. It sends them through the E-Home-2020 system.

Some inhabitants have administrative rights. These administrative rights let an inhabitant configure sensors. To configure a sensor is to assign the sensor to a new room. To configure a sensor is also to change the sensor's description.

At the moment HomeTec manufactures two types of sensors. The first type is the temperaturesensor. The second type is the powersensor. A temperaturesensor is a sensor. A powersensor is a sensor. A powersensor is installed in a plug-and-play fashion. The powersensor is installed between the power-socket. The powersensor is installed next to the respective appliance.

A temperaturesensor has a valid value range. This value range has a min. This value range has a max. A powersensor stores the total power consumption. The powersensor stores it as a counter reading.

Every sensor has a unique vendor-id. Every sensor has a description. One example description is "temperature radiator living room". Another example description is "power consumption microwave oven". Every sensor has a unit. A unit can be CELSIUS. A unit can be WATT.

Each sensor is assigned to exactly one room. An apartment has an address. An apartment consists of at least two rooms. Each room has a description. One example room description is "living room".

One can query the measured values. One does this for each sensor. The system stores these measured values. Each value has a timestamp. Each value has the corresponding value. This corresponding value is a floating point number. One can access the last value of a sensor directly. This access is for quick access.

Goal of project: The goal of the project is the development of a prototype. The prototype works on a specific target platform. The prototype works in a specific environment. The prototype provides essential functionality.
