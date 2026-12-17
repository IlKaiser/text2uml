## Classes
- Employee: name, social security number
- creative employee (Employee)
- Director (creative): assistant name, has Oscar
- Actor (creative): education, has Oscar
- Technician (Employee): field of activity
- film set: location
- Film: title, year of release, genre{thriller, action, horror, comedy}
- Screenwriter: name, most successful film
- Screenplay: title, version, date, number of scenes, plot
- Novel: title, author
- Concept

## Relationships
- Employee works on film set
- film set used for several Films; Film shot at several film sets
- Screenwriter creates Screenplays; Screenplay from exactly one Screenwriter
- Screenplay based on Novel or Concept
- Film based on Screenplay; Screenplay written for exactly one Film
- Actor prepares for roles reading Screenplay
- Director implements Screenplay
