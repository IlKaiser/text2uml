## Classes
- University
- Department
- ResearchGroup (RG)
- Researcher
- Project
- WorkPackage (WP)

## Relationships
- University has many ResearchGroup
- ResearchGroup belongs to Department
- Researcher belongs to exactly one ResearchGroup
- Project decomposed into WorkPackage
- WorkPackage has exactly one ResearchGroup as WPleader/workpackageleader
- Researcher assigned to WorkPackage as team member (any WP, independent of leading RG)
- "service delivery": traceable; overview of Researchers from other RG on WPs led by RG
- Researcher changes ResearchGroup → team member assignments terminated, new created
- WP leadership re-assigned → team member assignments re-recorded
