## Classes

- **Employee** — name, social security number
- **CreativeEmployee** — subtype of Employee (directors and actors)
- **Director** — assistant name, Oscar winner (boolean); subtype of CreativeEmployee
- **Actor** — education, Oscar winner (boolean); subtype of CreativeEmployee
- **Technician** — field of activity; subtype of Employee
- **FilmSet** — location
- **Film** — title, year of release
- **Genre** — type (thriller, action, horror, or comedy)
- **Screenwriter** — name, most successful film
- **Screenplay** — title, version, date, number of scenes, plot
- **Novel** — title, author
- **Concept** — alternative basis for a screenplay
- **Role** — prepared by actors in a film

## Relationships

- Employee works on FilmSet (0..* -> 1, several on one).
- CreativeEmployee is a subtype of it (1 -> 1).
- Director is a subtype of CreativeEmployee (1 -> 1).
- Actor is a subtype of the latter (1 -> 1).
- Technician is a subtype of Employee (1 -> 1).
- FilmSet is used for Film (0..* -> 0..*, a set for several, a film at several).
- It is assigned to Genre (0..* -> 1, exactly one specific genre).
- Screenwriter creates Screenplay (1 -> 0..*, one creates several, each from exactly one).
- It is based on Novel or Concept (0..* -> 1, exclusive-or between them).
- Film is based on Screenplay (1 -> 1, exactly one each way).
- Actor appears in it (0..* -> 0..*, with respective roles).
- They read Screenplay (0..* -> 1, for role preparation).
- Director implements it (1 -> 1, according to specifications, for the film).
