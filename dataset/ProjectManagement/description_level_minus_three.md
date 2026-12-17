## Classes
- University
- Department
- ResearchGroup (RG)
- Researcher
- Project
- WorkPackage (WP)
- servicedelivery
- teammember
- wpleader

## Relationships
- University has many ResearchGroups; belong to Departments
- Researcher belongs to exactly one RG
- Project decomposed into WPs
- WP has exactly one RG as wpleader
- Researcher assigned to WP as teammember (any WP, independent of leading RG)
- servicedelivery traceable: researchers from other groups on WPs led by RG
- Researcher changes RG → teammember assignments terminated, new created
- wpleader re-assigned → teammember assignments re-recorded
