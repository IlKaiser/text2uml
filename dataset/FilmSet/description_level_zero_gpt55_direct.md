## Classes
- Employee — name, socialSecurityNumber.
- CreativeEmployee — Employee subtype; so-called creative category; subtypes: Director, Actor.
- Director — CreativeEmployee subtype; assistantName, hasOscar.
- Actor — CreativeEmployee subtype; educationCompleted, hasOscar.
- Technician — Employee subtype; fieldOfActivity.
- FilmSet — location.
- Film — title, releaseYear.
- Genre — enum values: thriller, action, horror, comedy.
- Screenwriter — name, mostSuccessfulFilm.
- Screenplay — title, version, date, numberOfScenes, plot.
- Novel — title, author.
- Concept — screenplay source type.

## Relationships
- FilmSet — Employee, 1 -> 1..* (several of them work on it).
- CreativeEmployee — Employee, 1 -> 1 (specialization).
- Director — CreativeEmployee, 1 -> 1 (specialization).
- Actor — CreativeEmployee, 1 -> 1 (specialization).
- Technician — Employee, 1 -> 1 (specialization).
- FilmSet — Film, 0..* -> 0..* (its use for several of them; their shoot locations: several different ones).
- Film — Genre, 1 -> 1 (its specific one).
- Screenwriter — Film, 1 -> ? (its mostSuccessfulFilm: exactly one; reverse unspecified).
- Screenwriter — Screenplay, 1 -> 1..* (the former creates several of the latter; each latter exactly one former).
- Screenplay — Novel, 1 -> 0..1 (source option; XOR with Concept; exactly one source total).
- Screenplay — Concept, 1 -> 0..1 (source option; XOR with Novel; exactly one source total).
- Film — Screenplay, 1 -> 1 (basis: one specific latter per former; writing target: exactly one former per latter).
- Actor — Film, ? -> ? (appearance in latter; respective roles; mandatory role preparation: read latter's screenplay).
- Film — Director, 1 -> ? (its director: exactly one; latter-to-former count unspecified).
- Director — Screenplay, ? -> ? (former implements latter per specifications; sequence: role preparation by actors, then implementation).
