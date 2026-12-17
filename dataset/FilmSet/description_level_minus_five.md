## Classes
- Employee: name, social security number
- CreativeEmployee (Employee)
- Director (CreativeEmployee): assistant name, hasOscar
- Actor (CreativeEmployee): education, hasOscar
- Technician (Employee): field of activity
- FilmSet: location
- Film: title, year of release; genre {thriller, action, horror, comedy}
- Screenwriter: name, most successful film
- Screenplay: title, version, date, number of scenes, plot
- Novel: title, author
- Concept

## Relationships
- Employee 1..* work on — FilmSet 1
- FilmSet 1..* used for — Film 1..*
- Screenwriter 1 creates — Screenplay 1..*
- Screenplay based on — Novel 0..1 / Concept 0..1 (either/or)
- Film 1 based on — Screenplay 1
- Actor many prepare by reading — Screenplay 1
- Director 1 implements — Screenplay 1
- Actor many appear in — Film 1
- Director 1 directs — Film 1
