## Employees

Several employees work on a film set. For each employee, the **name** and **social security number** are known.

- **Creative employees** are a special type of employee, comprising **directors** and **actors**.
  - For each **actor**, the completed **education** is known.
  - For each **director**, the name of the **assistant** is stored.
  - For both directors and actors, it is stored whether the person **has an Oscar**.
- **Technicians** are another type of employee. For each technician, the **field of activity** is known.

## Film Sets and Films

- Each **film set** has a **location**.
- A film set can be used for several **films**, and a film can be shot at several film sets.
- Each **film** has a **title** and a **year of release**, and is assigned to exactly one **genre**: thriller, action, horror, or comedy.

## Screenwriters and Screenplays

- For each **screenwriter**, the **name** and **most successful film** are stored.
- A screenwriter creates several **screenplays**, and each screenplay comes from exactly one screenwriter.
- Each screenplay has a **title**, **version**, **date**, **number of scenes**, and **plot**.
- A screenplay is based either on a **novel** or on a **concept**. Each novel has a **title** and an **author**.

## Films and Screenplays

- A film shot on a film set is based on a specific screenplay, and each screenplay is written for exactly one film.
- The **actors** appearing in the film prepare for their roles by reading the screenplay.
- The **director** of the film then implements the screenplay according to its specifications.
