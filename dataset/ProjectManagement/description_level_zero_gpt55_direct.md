## Classes

- University — research project management universe, many research groups.
- Department — organizational unit for research groups.
- ResearchGroup — department membership, researcher membership, WP leader role, service delivery source/recipient role.
- Researcher — exactly-one research group membership, WP team member role.
- ResearchProject — decomposable project, execution via WP assignments.
- WorkPackage (WP) — project component, exactly-one research group as WP leader, team member assignment target.
- TeamMemberAssignment — researcher-to-WP team member record, current/terminated/new/re-recorded lifecycle.
- ServiceDelivery — traceable inter-group delivery, overview of researchers from other groups on WPs with a RG leader.

## Relationships

- University — ResearchGroup, 1 -> 1..*, it has many research groups.
- ResearchGroup — Department, 1 -> 1, it belongs to a department, groups across different departments.
- Researcher — ResearchGroup, 0..* -> 1, each researcher belongs to exactly one research group.
- ResearchProject — WorkPackage, 1 -> 1..*, each project decomposed into WPs.
- WorkPackage — ResearchGroup, 1 -> 1, each WP has exactly one research group as WP leader.
- Researcher — WorkPackage, 0..* -> 0..*, via TeamMemberAssignment (project execution; any WP; independent of WP leader RG).
- Researcher — TeamMemberAssignment, 1 -> 0..*, its current WP team member assignments terminate on research group change, new ones created for correct ServiceDelivery record.
- WorkPackage — TeamMemberAssignment, 1 -> 0..*, team member assignments re-recorded on WP leadership re-assignment for correct ServiceDelivery recording.
- ResearchGroup — ResearchGroup, 0..* -> 0..*, via ServiceDelivery (from one group to another; traceable).
- ServiceDelivery — TeamMemberAssignment, 1 -> 0..*, overview of researchers from other groups on WPs with a RG leader.
