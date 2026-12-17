## Classes
- Person: person ID, phone number, keywords
- ResearchInstitution: institution code
- ScientificArticle: DOI, title
- PeerReviewedPaper (ScientificArticle): citation count
- TechnicalReport (ScientificArticle)
- Publisher: name
- Journal: name, impact factor

## Relationships
- Person works for ResearchInstitution: many — 1
- Person authors ScientificArticle: 1..* — 1..*; position per author
- Person reviews PeerReviewedPaper: 0..* — 0..*
- PeerReviewedPaper subtype ScientificArticle: 1 — 1 (disjoint)
- TechnicalReport subtype ScientificArticle: 1 — 1 (disjoint)
- ResearchInstitution publishes TechnicalReport: 1 — 0..*
- Publisher publishes Journal: 1 — 0..*
- ResearchInstitution subscribes Journal: many — many
- Journal publishes PeerReviewedPaper: 1 — 0..*
