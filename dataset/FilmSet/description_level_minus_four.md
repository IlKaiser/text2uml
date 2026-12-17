## Classes
- Employee: name, social security number
- CreativeEmployee (Employee)
- OscarWinner: has oscar
- Director (CreativeEmployee, OscarWinner): assistant name
- Actor (CreativeEmployee, OscarWinner): education
- Technician (Employee): field of activity
- FilmSet: location
- Film: title, year of release
- Genre: {thriller, action, horror, comedy}
- Screenwriter: name, most successful film
- Screenplay: title, version, date, number of scenes, plot
- Novel: title, author
- Concept

## Relationships
- Employee works on FilmSet
- FilmSet used for several Film; Film shot at several FilmSet
- Film assigned Genre
- Screenwriter creates several Screenplay; Screenplay from one Screenwriter
- Screenplay based on Novel or Concept
- Film based on Screenplay; Screenplay written for one Film
- Actor reads Screenplay
- Director implements Screenplay
