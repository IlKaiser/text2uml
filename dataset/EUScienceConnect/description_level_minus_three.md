## Classes
- Person: person ID, phone number, keywords
- research institution: institution code
- scientific article: DOI, title, authors, position
- peer-reviewed paper: citation count
- technical report
- Publisher: name
- Journal: name, impact factor

## Relationships
- Person worksFor institution
- Person author-of article; position if multiple
- Person reviewer-of peer-reviewed paper
- article isA peer-reviewed paper | technical report
- institution publishes technical report (1 institution, many)
- Publisher publishes Journal (many)
- institution subscribes Journal
- peer-reviewed paper published-in Journal
