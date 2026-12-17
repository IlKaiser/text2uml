## Classes
- University — many research groups (1 -> 0..*)
- ResearchGroup (RG) — belongs to one department, has many researchers (1 -> 0..*), has many Work Packages (1 -> 0..*)
- Researcher — belongs to exactly one research group (1 -> 1), can be assigned to many Work Packages (0..* -> 0..*)
- WorkPackage (WP) — has exactly one research group as leader (1 -> 1), needs many researchers assigned (0..* -> 0..*)

## Relationships
- ResearchGroup, Researcher (1 -> 1) 
- ResearchGroup, WorkPackage (1 -> 1)
- Researcher, WorkPackage (0..* -> 0..*) 
- Researcher, WorkPackage (1 -> 0..*) (assignments terminated and re-created upon research group change)
- WorkPackage, ResearchGroup (1 -> 0..*) (assignments re-recorded upon WP leadership re-assignment)
