Fitness company "Conan" wants to build a database for its members and trainers. One goal is to record which members participated in which sessions, and which trainers supervised which sessions.

**Centers and Rooms**
- Conan operates several fitness centers across various cities.
- Each center has a unique name (e.g., Fitplaza, my6pack) and an address (treated as atomic).
- Each center has one or more rooms. A room has a maximum capacity and a number (e.g., 1, 2, 3) that is unique within its center.

**People and Trainers**
- People can register for individual or group sessions at different centers.
- For each person, store the first name, family name, and birth date. The combination of these three is unique.
- For each trainer, also record the diploma.
- A person may act as a trainer in one session and a participant in another (individual or group).
- The model must also include people who have not yet participated in any session (e.g., prospects) and trainers who have not yet supervised any group session (e.g., interns).

**Sessions**
- Each session has a date and starting hour.
- Each group session has a type (e.g., aerobics, bodystyling) and requires exactly one trainer.
- Individual sessions have no trainer.
- Multiple sessions may start at the same date and hour, provided they are in different rooms or different centers. Within a given room of a given center, at most one session (individual or group) may start at a given date and hour.
