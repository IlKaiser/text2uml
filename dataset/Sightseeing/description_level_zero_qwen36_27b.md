### Classes
City — name, number of inhabitants
Attraction — name, address
GuidedTour — duration, number
Visitor — name (person)
Guide — name (person)
Discount — amount

### Relationships
City (1 -> 0..*) Attraction, several per location, it hosts them
Attraction (1 -> 0..*) GuidedTour, various per site, they are offered for it
GuidedTour (1 -> 0..20) Visitor, restricting its capacity to twenty individuals, they participate in it
GuidedTour (1 -> 1) Guide, one required per tour, it employs him
Visitor (0..* -> 0..*) GuidedTour, linked via Discount (amount known), they receive it for them
