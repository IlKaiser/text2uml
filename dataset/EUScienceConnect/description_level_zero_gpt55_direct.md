## Classes

- EuropeanUnion — recent fund source.
- ScienceConnect — company, ResearchDatabase setup responsibility.
- ResearchDatabase — cross-national research database; information store for ScientificArticle, Person, ResearchInstitution, Publisher.
- Person — scientific staff/researcher; person ID (unique), phone number, keywords (key research topics).
- ResearchInstitution — EU research institution; institution code (unique).
- ScientificArticle — DOI (unique document object identifier), title.
- PeerReviewedPaper — ScientificArticle subtype; citation count.
- TechnicalReport — ScientificArticle subtype.
- Publisher — name (unique), examples (IEE, Elsevier).
- Journal — name (from Publisher, e.g., Decision Support Systems, Management Science), impact factor (scientific impact measure).

## Relationships

- EuropeanUnion to ResearchDatabase, 1 -> 1 (recent funds made available for cross-national setup).
- ScienceConnect to ResearchDatabase, 1 -> 1 (company setup responsibility).
- ResearchDatabase to Person, 1 -> 0..* (stored scientific staff/researcher information).
- ResearchDatabase to ResearchInstitution, 1 -> 0..* (stored research institution information).
- ResearchDatabase to ScientificArticle, 1 -> 0..* (stored article information, articles of researchers at EU institutions).
- ResearchDatabase to Publisher, 1 -> 0..* (stored publisher information).
- ResearchInstitution to Person, 1 -> 0..* (workplace; each Person has 1 ResearchInstitution).
- Person to ScientificArticle, 0..* -> 1..* (author; author position stored for multiple-author articles).
- Person to PeerReviewedPaper, 0..* -> 0..* (reviewer; simultaneous author role on a different ScientificArticle allowed).
- ScientificArticle to PeerReviewedPaper/TechnicalReport, 1 -> 1 (complete/disjoint specialization; either PeerReviewedPaper or TechnicalReport).
- ResearchInstitution to TechnicalReport, 1 -> 0..* (publication; each TechnicalReport has 1 ResearchInstitution).
- Publisher to Journal, 1 -> 0..* (publication; each Journal has 1 Publisher, journal name scoped to Publisher, identical names across Publishers allowed, e.g., Management Science at IEE and Elsevier).
- ResearchInstitution to Journal, 0..* -> 0..* (subscription).
- Journal to PeerReviewedPaper, 1 -> 0..* (publication; TechnicalReport excluded).
