## Classes

- EuropeanUnion — funds provider for research database setup.
- ScienceConnect — company, research database setup role.
- ResearchDatabase — cross-national database, scientific article, researcher, institution, publisher, journal information; EU institution scope.
- Person — personID, phoneNumber, researchTopicKeywords, scientific staff/researcher, author role, reviewer role.
- ResearchInstitution — institutionCode, EU institution, employer, technical report publisher, journal subscriber.
- ScientificArticle — DOI, title, authors; complete/disjoint type: PeerReviewedPaper or TechnicalReport.
- Authorship — author assignment, author position for multiple-author articles.
- PeerReviewedPaper — ScientificArticle subtype, citationCount, reviewers, journal-publishable article type.
- TechnicalReport — ScientificArticle subtype, single research institution publisher, no journal publication.
- Publisher — name, scientific publisher; examples: IEE, Elsevier.
- Journal — publisher-given name, impactFactor (scientific impact measure), subscription target; examples: Decision Support Systems, Management Science.

## Relationships

- EuropeanUnion 1 -> 1 ResearchDatabase, setup funding available.
- ScienceConnect 1 -> 1 ResearchDatabase, setup responsibility.
- ResearchDatabase 1 -> 0..* Person, it stores scientific staff/researcher data.
- ResearchDatabase 1 -> 0..* ResearchInstitution, it stores institution data.
- ResearchDatabase 1 -> 0..* ScientificArticle, it stores article data.
- ResearchDatabase 1 -> 0..* Publisher, it tracks scientific publishers.
- ResearchDatabase 1 -> 0..* Journal, it stores journal data.
- ResearchInstitution 1 -> 0..* Person (Person -> 1 ResearchInstitution), workplace relation.
- Person 1 -> 0..* Authorship (Authorship -> 1 Person), author role assignment.
- ScientificArticle 1 -> 1..* Authorship (Authorship -> 1 ScientificArticle), authors stored, author position stored for multiple-author articles.
- ScientificArticle 1 -> 0..1 PeerReviewedPaper (PeerReviewedPaper -> 1 ScientificArticle), subtype option; complete/disjoint pair with TechnicalReport.
- ScientificArticle 1 -> 0..1 TechnicalReport (TechnicalReport -> 1 ScientificArticle), subtype option; complete/disjoint pair with PeerReviewedPaper.
- Person 0..* -> 0..* PeerReviewedPaper, reviewer role; reviewers recorded; concurrent author role on one article plus reviewer role on another peer-reviewed paper allowed.
- ResearchInstitution 1 -> 0..* TechnicalReport (TechnicalReport -> 1 ResearchInstitution), publication relation.
- Publisher 1 -> 0..* Journal (Journal -> 1 Publisher), it gives journal names; same journal name allowed under different publishers, including Management Science under both IEE and Elsevier.
- ResearchInstitution 0..* -> 0..* Journal, subscription relation.
- Journal 0..* -> 0..* PeerReviewedPaper, publication relation; only PeerReviewedPaper allowed, TechnicalReport not allowed.
