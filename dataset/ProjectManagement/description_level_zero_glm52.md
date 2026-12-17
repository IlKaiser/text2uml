## Classes

- **University** — has many research groups.
- **Department** — distinct grouping for research groups.
- **ResearchGroup (RG)** — belongs to one department, leads WPs, has researchers.
- **Researcher** — belongs to exactly one RG, assignable to any WP.
- **Project** — decomposed into Work Packages.
- **WorkPackage (WP)** — part of one project, has exactly one RG as WP leader, receives researcher assignments.
- **Assignment** — team-member assignment linking a researcher to a WP, subject to termination/recreation on RG change or WP leadership reassignment.

## Relationships

- University has many ResearchGroups (1 -> 0..*), each belonging to a Department.
- ResearchGroup belongs to one Department (0..* -> 1), with different groups in different departments.
- Researcher belongs to exactly one ResearchGroup (0..* -> 1).
- Project is decomposed into WorkPackages (1 -> 0..*).
- WorkPackage has exactly one ResearchGroup as WP leader (0..* -> 1).
- Researcher is assigned to WorkPackages via Assignment (0..* -> 0..*), any WP independent of which RG leads it.
- Service delivery is traceable from one RG to another (researchers from other groups working on WPs led by a given RG).
- On researcher RG change, its current Assignments are terminated and new ones created (to keep correct service-delivery record).
- On WP leadership reassignment, its Assignments are re-recorded (to ensure correct service-delivery recording).
