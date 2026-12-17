## Classes
- Employee — name, socialSecurityNumber.
- CreativeEmployee — Employee subtype; includes Director and Actor.
- Director — CreativeEmployee subtype, assistantName, hasOscar.
- Actor — CreativeEmployee subtype, educationCompleted, hasOscar.
- Technician — Employee subtype, fieldOfActivity.
- FilmSet — location.
- Film — title, yearOfRelease.
- Genre — values: thriller, action, horror, comedy.
- Screenwriter — name, mostSuccessfulFilm.
- Screenplay — title, version, date, numberOfScenes, plot.
- Novel — title, author.
- Concept — screenplay source alternative.

## Relationships
- FilmSet — Employee (1 -> several), employees work on it.
- FilmSet — Film (0..* -> 0..*), it can serve several films; they can use several different sets.
- Film — Genre (1 -> 1), it is assigned to one Genre (thriller/action/horror/comedy).
- Screenwriter — Screenplay (1 -> several; reverse exactly 1), it creates them; each comes from exactly one writer.
- Screenplay — Novel (1 -> 0..1), it has Novel as source alternative, XOR Concept.
- Screenplay — Concept (1 -> 0..1), it has Concept as source alternative, XOR Novel.
- Film — Screenplay (1 -> 1), it is based on a specific screenplay; that screenplay is written for exactly one film.
- Film — Actor (1 -> 0..*), its actors appear in it; they must prepare for respective roles by reading its screenplay.
- Film — Director (1 -> 1), it has one director; they implement its screenplay according to specifications.
