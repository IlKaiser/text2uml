## Classes
- Person: personID(PK), phoneNumber, keywords
- ResearchInstitution: institutionCode(PK)
- ScientificArticle: DOI(PK), title
- PeerReviewedPaper: citationCount
- TechnicalReport
- Publisher: name(PK); e.g. IEE, Elsevier
- Journal: name, impactFactor
- System/database stores information (Science Connect, EU-funded)

## Relationships
- Person worksFor ResearchInstitution
- Person author ScientificArticle (position)
- Person reviewer PeerReviewedPaper
- ScientificArticle is-a PeerReviewedPaper|TechnicalReport
- ResearchInstitution publishes TechnicalReport (1:many)
- Publisher publishes Journal
- ResearchInstitution subscribes Journal
- PeerReviewedPaper publishedIn Journal (not TechnicalReport)
