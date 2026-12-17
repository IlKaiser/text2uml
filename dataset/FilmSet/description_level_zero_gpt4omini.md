## Classes
- Employee — name, social security number.
- CreativeEmployee — (subclass of Employee), education (for actors), Oscar status.
- Director — assistant name, Oscar status.
- Actor — education, Oscar status.
- Technician — field of activity.
- FilmSet — location.
- Film — title, year of release, genre.
- Screenwriter — name, most successful film.
- Screenplay — title, version, date, number of scenes, plot.
- Novel — title, author.
- Concept — (no attributes).

## Relationships
- FilmSet, Film (1 -> 0..*), a film can be shot at several different film sets.
- Film, Screenplay (1 -> 1), it is written for exactly one film.
- Screenwriter, Screenplay (1 -> 0..*), it creates several screenplays.
- Screenplay, Novel (1 -> 0..1), it is based either on a novel or on a concept.
- Film, Screenplay (1 -> 1), it is based on a specific screenplay.
- Actor, Screenplay (0..* -> 1), they must prepare for their respective roles by reading it.
- Director, Screenplay (1 -> 1), it implements the screenplay according to the specifications.
