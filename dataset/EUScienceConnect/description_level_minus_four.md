## Classes
- Person: person ID, phone number, keywords
- ResearchInstitution: institution code
- ScientificArticle: DOI, title
- PeerReviewedPaper: citation count
- TechnicalReport
- Publisher: name
- Journal: name, impact factor

## Relationships
- Person works for ResearchInstitution
- Person author of ScientificArticle (position for multiple authors)
- Person reviewer of PeerReviewedPaper
- PeerReviewedPaper is-a ScientificArticle
- TechnicalReport is-a ScientificArticle
- TechnicalReport published by single ResearchInstitution
- Publisher publishes Journal
- ResearchInstitution subscribes to Journal
- PeerReviewedPaper published in Journal
