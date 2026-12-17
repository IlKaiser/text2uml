## Classes
- Employee: name, socialSecurityNumber
- CreativeEmployee (Employee)
- Director (Creative): assistantName, hasOscar
- Actor (Creative): education, hasOscar
- Technician (Employee): fieldOfActivity
- FilmSet: location
- Film: title, yearOfRelease
- Genre: thriller/action/horror/comedy
- Screenwriter: name, mostSuccessfulFilm
- Screenplay: title, version, date, numberOfScenes, plot
- Novel: title, author
- Concept

## Relationships
- Employee works on FilmSet
- FilmSet used for several Films; Film shot at several FilmSets
- Film assigned one Genre
- Screenwriter creates several Screenplays; Screenplay from exactly 1 Screenwriter
- Screenplay based on Novel or Concept
- Film based on Screenplay; Screenplay written for exactly 1 Film
- Actor prepares roles reading Screenplay
- Director implements Screenplay
