Classes
Person — person ID, phone number, keywords
Institution — institution code
Article — DOI, title, citation count
Journal — name, impact factor
Publisher — name

Relationships
Person -> Institution (1 -> 0..*) (works for its institution)
Article <-> Person (1 -> 0..*) (as an author, position stored)
Article <-> Person (1 -> 0..*) (as a reviewer)
Institution -> Article (1 -> 0..*) (publishing technical reports)
Technical Report -> Institution (1 -> 1) (always published by a single institution)
Publisher -> Journal (1 -> 0..*) (can publish multiple journals)
Institution <-> Journal (0..* -> 0..*) (subscribes to its journals)
Article (peer-reviewed paper) -> Journal (1 -> 1) (published in a journal, not technical reports)
