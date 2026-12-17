## Classes

- **Person** — personID, phone number, keywords (research topics)
- **Research Institution** — institution code
- **Scientific Article** — DOI, title (abstract superclass)
- **Peer-Reviewed Paper** — citation count (subtype of Scientific Article)
- **Technical Report** — (subtype of Scientific Article)
- **Publisher** — name
- **Journal** — name, impact factor

## Relationships

- Person works for Research Institution (0..* -> 1, each person at one institution).
- They author Scientific Article (0..* -> 0..*, author position for multiple authors of it).
- They review Peer-Reviewed Paper (0..* -> 0..*, can author one article and review another simultaneously).
- Research Institution publishes Technical Report (1 -> 0..*, always a single institution per report).
- Publisher publishes Journal (1 -> 0..*).
- Research Institution subscribes to it (0..* -> 0..*).
- Its name is unique per Publisher (not globally unique, two of them can share the same name).
- Peer-Reviewed Paper appears in Journal (0..* -> 1, only peer-reviewed papers, not technical reports).
