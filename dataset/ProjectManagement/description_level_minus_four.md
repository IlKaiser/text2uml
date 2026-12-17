## Classes
- university
- department
- research group (RG)
- researcher
- project
- work package (WP)
- assignment (team member; terminated/re-created on RG change or WP leadership re-assignment; traceable "service delivery")

## Relationships
- university has many research group
- department contains research group
- researcher belongs to one research group
- project decomposed into work package
- work package led by one research group (WP leader)
- assignment links researcher to work package (any WP, independent of leading RG)
