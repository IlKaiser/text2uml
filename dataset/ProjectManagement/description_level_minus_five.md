## Classes
- University
- Department
- ResearchGroup (RG)
- Researcher
- Project
- WorkPackage (WP)
- Assignment (team member; terminated/recreated on RG change or WP leadership re-assignment; traceable service delivery)

## Relationships
- University 1 — ResearchGroup many
- Department 1 — ResearchGroup 0..*
- ResearchGroup 1 — Researcher 0..*
- Project 1 — WorkPackage 1..* decomposed
- ResearchGroup 1 — WorkPackage 1..* WP leader
- Researcher 1 — Assignment 0..*
- WorkPackage 1 — Assignment 0..* any WP, independent of leading RG
