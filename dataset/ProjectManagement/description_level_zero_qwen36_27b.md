### Classes
University — oversees research groups
Department — hosts research groups
Research Group — leads work packages, receives service delivery
Researcher — belongs to research group, serves as work package team member
Project — decomposes into work packages
Work Package — led by research group, assigned researchers, records service delivery

### Relationships
University (1 -> 0..*) Research Group, assigned to Department (1 -> 0..*), (it maintains service delivery traceability across group boundaries).
Researcher (0..* -> 1) Research Group, enforcing exactly one membership per individual, (its current Work Package assignments terminated upon group change to preserve service delivery records).
Project (1 -> 0..*) Work Package, decomposing into executable units, (it led by exactly one Research Group as WP leader).
Research Group (1 -> 0..*) Work Package, assigned as WP leader, (its team member assignments re-recorded upon leadership reassignment to ensure correct service delivery recording).
Researcher (0..* -> 0..*) Work Package, assigned to any unit independent of leading Research Group, (an overview possible of cross-group researchers working on it to maintain service delivery traceability).
