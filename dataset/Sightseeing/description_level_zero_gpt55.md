## Classes
- City — name; specific inhabitant count.
- Attraction — name; address; tourist-attraction role.
- GuidedTour — duration; number; visitor cap 20; required guide.
- Person — name.
- Visitor — Person role.
- Guide — Person role.
- Discount — amount; grant for a visitor-tour pair.

## Relationships
- City to Attraction, 1 -> 1..* (several), it has them.
- Attraction to GuidedTour, 1 -> 1..* (various), they are offered for it.
- GuidedTour to Visitor, 1 -> 0..20, they take part in it, its visitor maximum 20.
- Visitor to GuidedTour, 0..* -> 0..*, certain pairs may have Discount, its amount known.
- GuidedTour to Guide, 1 -> 1, it requires one.
- Visitor to Person, 1 -> 1, it is one, its name via Person.
- Guide to Person, 1 -> 1, it is one, its name via it.
