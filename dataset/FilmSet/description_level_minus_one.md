## Classes
- Employee: name, ssn
- CreativeEmployee (Employee)
- Director (CreativeEmployee): assistentname, hasOscar
- Actor (CreativeEmployee): education, hasOscar
- Technician (Employee): fieldofactivity
- FilmSet: location
- Film: title, year_of_release; genre {thriller, action, horror, comedy}
- Screenplayauthor/Screenwriter: name, mostsuccessful film
- Screenplay: title, version, date, numberofscenes, plot
- Novel/book: title, author
- Concept

## Relationships
- Employee works on FilmSet
- FilmSet used for several Films; Film shot at several FilmSets
- Screenwriter creates Screenplays; Screenplay from exactly 1 Screenwriter
- Screenplay based on Novel or Concept
- Film based on Screenplay; Screenplay written for exactly 1 Film
- Actor prepares roles reading Screenplay
- Director implements Screenplay
