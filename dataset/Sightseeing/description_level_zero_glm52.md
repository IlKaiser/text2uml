## Classes

- **City** — name, number of inhabitants
- **Attraction** — name, address
- **GuidedTour** — duration, number
- **Person** — name
- **Visitor** — subclass of it
- **Guide** — subclass of it
- **Discount** — amount

## Relationships

- City contains several Attractions (1 -> 0..*).
- It offers various GuidedTours (1 -> 0..*).
- They include Visitors, maximum 20 (1 -> 0..20).
- Certain ones may receive a Discount for certain ones, its amount known (0..* -> 0..*).
- It also requires a Guide (1 -> 1).
- Visitor is a Person (inheritance).
- Guide is one too (inheritance).
