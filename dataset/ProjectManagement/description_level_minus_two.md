## Classes
- University
- Department
- ResearchGroup (RG)
- Researcher
- Project
- WorkPackage (WP)

## Relationships
- University has many ResearchGroups
- ResearchGroup belongs to Department
- Researcher belongs to one ResearchGroup
- Project decomposed into WorkPackages
- WP has one RG as WP leader
- Researcher assigned to WP as team member (any WP, independent of leading RG)
- service delivery traceable: overview of Researchers from other groups on WPs led by RG
- Researcher changes RG → team member assignments terminated, new created
- WP leadership re-assigned → assignments re-recorded
