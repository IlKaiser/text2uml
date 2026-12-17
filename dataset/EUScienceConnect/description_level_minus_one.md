## Classes
- Person: personid (PK), phonenumber, keywords
- ResearchInstitution: institutioncode (PK)
- ScientificArticle: DOI (PK), title, authors; {PeerReviewedPaper, TechnicalReport}
- PeerReviewedPaper: citationcount
- TechnicalReport
- Publisher: name (PK)
- Journal: name, impactfactor

## Relationships
- Person worksfor ResearchInstitution
- Person authorof ScientificArticle (position if multiple)
- Person reviewer PeerReviewedPaper
- ResearchInstitution publishes TechnicalReport (1:many)
- Publisher publishes Journal (name by publisher; not unique across publishers)
- ResearchInstitution subscribesto Journal
- PeerReviewedPaper publishedin Journal (not TechnicalReport)
