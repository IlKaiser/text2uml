## Classes
- University — research project management universe, many RGs.
- Department — RG affiliation.
- Research Group (RG) — department member, researcher home group, WP leader role, service-delivery provider/recipient.
- Researcher — exactly one RG, WP team member via assignments, RG-change event.
- Project — decomposed into WPs.
- Work Package (WP) — project part, exactly one leader RG, team-member assignments.
- Team Member Assignment — Researcher-to-WP execution record, service-delivery record, termination/recreation on Researcher RG change, re-recording on WP leadership re-assignment.
- Service Delivery — traceable cross-group work, overview of other-group Researchers on RG-led WPs.

## Relationships
- University 1 -> 0..* Research Group, its RGs across different Departments.
- Department 1 -> 0..* Research Group, its RG affiliation.
- Research Group 1 -> 0..* Researcher, each Researcher 1 -> 1 RG.
- Project 1 -> 1..* Work Package, its decomposition into WPs.
- Research Group 1 -> 0..* Work Package, WP leadership role, each WP 1 -> 1 leader RG.
- Researcher 0..* -> 0..* Work Package, via Team Member Assignment, required for research-project execution, any WP allowed, no dependency on its leader RG.
- Research Group 0..* -> 0..* Research Group, service delivery via Team Member Assignment, provider-group Researchers on recipient RG-led WPs, traceable overview.
- Researcher 1 -> 0..* Team Member Assignment, current WP team-member assignments terminated and new ones created on its RG change, correct service-delivery record.
- Work Package 1 -> 0..* Team Member Assignment, its team-member assignments re-recorded on WP leadership re-assignment, correct service-delivery record.
