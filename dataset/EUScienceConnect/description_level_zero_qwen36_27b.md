### Classes
Person — person ID, phone number, research topic keywords, affiliated institution, concurrent author/reviewer roles allowed
Research Institution — institution code
Scientific Article — DOI, title, author list, author position
Peer-reviewed paper — citation count, reviewer list
Technical report — publishing institution
Publisher — name
Journal — name, impact factor, duplicate titles permitted across publishers

### Relationships
A Person (1 -> 1) works for a Research Institution (employment record maintained by it).
A Person (0..* -> 1) authors a Scientific Article (position tracked for multiple writers by it).
A Person (0..* -> 1) reviews a Peer-reviewed paper (evaluator feedback stored by it).
A Research Institution (1 -> 0..*) publishes a Technical report (document distributed by it).
A Publisher (1 -> 0..*) publishes a Journal (title and impact factor assigned by it).
A Research Institution (0..* -> 1) subscribes to a Journal (periodical content accessed by it).
A Journal (1 -> 0..*) publishes a Peer-reviewed paper, it excluding technical reports from its pages.
