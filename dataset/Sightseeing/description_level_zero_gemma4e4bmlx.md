Classes
City — name, inhabitants
Attraction — name, address
GuidedTour — duration, number
Person — name
Visitor — name
Guide — name

Relationships
City 1 -> 0..* Attraction
Attraction 1 -> 0..* GuidedTour
GuidedTour 1 -> 1 Guide (requires a guide)
Visitor 0..* -> 1 GuidedTour (discount amount known, maximum of 20 participants)
