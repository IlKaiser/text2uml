A smart home automation system is called SHAS. SHAS serves various users. The users automatically manage smart home automation tasks. SHAS manages each smarthome.

A smarthome is located at a physical address. A smarthome consists of several rooms. A room may contain sensordevices. A room may contain actuatordevices. An actuatordevice is also called a controller device. A sensordevice comes in different types. An actuatordevice comes in different types. Example types are temperature sensor, movement sensor, light controller, and lock controller.

Each sensordevice has one unique deviceidentifier. Each actuatordevice has one unique deviceidentifier. A user activates a new sensordevice or a new actuatordevice. A user deactivates a sensordevice or an actuatordevice. SHAS recognizes the change. SHAS updates its infrastructure map.

SHAS can be operational. A sensordevice periodically provides sensorreadings. A sensorreading records one measuredvalue. A sensorreading records one timestamp.

A controlcommand can be sent to an actuatordevice. An actuatordevice receives predefined controlcommands. Example controlcommands are lockDoor and turnOnHeating. A controlcommand has one timestamp. A controlcommand has one status. Example statuses are requested, completed, and failed.

An activitylog records all sensorreadings for a smarthome. An activitylog records all controlcommands for a smarthome. SHAS keeps one activitylog per smarthome.

An owner owns a smarthome. An owner sets up relevant alerts in a smarthome. An owner manages relevant alerts in a smarthome. An owner sets up automationrules for this purpose.

An automationrule has one precondition. An automationrule has one action. A precondition is a booleanexpression. A booleanexpression is constructed from relationalterms. A booleanexpression connects relationalterms with basic booleanoperators. The basic booleanoperators are AND, OR, and NOT. An atomic relationalterm may refer to rooms. An atomic relationalterm may refer to sensordevices. An atomic relationalterm may refer to actuatordevices. An atomic relationalterm may refer to sensorreadings. An atomic relationalterm may refer to controlcommands. An action is a sequence of controlcommands.

Here is a sample rule. The precondition checks actualTemperature by Device #1244 in Living Room. The value is less than 18. The precondition also checks that window is closed. The action then triggers turnOnHeating in Living Room.

An owner creates automationrules. An owner edits automationrules. An owner activates automationrules. An owner deactivates automationrules. Only deactivated automationrules can be edited.

An automationrule can depend on other automationrules. An automationrule can conflict with other automationrules. This allows a complex rule hierarchy to be designed. SHAS records whenever an active automationrule was triggered. SHAS uses a timestamp for this record.
