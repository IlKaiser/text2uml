Classes
School — name
Teacher — first name, last name, email
Student — first name, last name
Room — name, capacity (Classroom), size (Gym)
ClassGroup — name

Relationships
Student -> School (1 -> 1, student attends exactly one school)
Teacher -> School (0..3, hours known for each teaching relationship)
School <-> Teacher (1 -> 1, the school has exactly one principal who is a teacher)
Student -> ClassGroup (1 -> 1, always in exactly one group)
ClassGroup <-> Room (1 -> 1, assigned to each other)
