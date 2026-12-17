Classes
Department — none
Research Group — none
Researcher — none
Project — none
Work Package — none
DailyPrice — date, price per liter

Relationships
A Department has many Research Groups (1 -> 0..*)
A Researcher belongs to exactly one Research Group (1 -> 1)
A Project is decomposed into Work Packages (1 -> 1..*)
Each Work Package has exactly one Research Group assigned as leader (1 -> 1)
Researchers are assigned to WPs, independent of the leading RG
Service delivery requires traceability of researchers from other groups working on a WP led by an RG
Assignments are terminated and re-recorded when a researcher changes group or WP leadership is reassigned
