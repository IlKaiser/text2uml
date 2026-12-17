## Classes
- City — its name, its specific number of inhabitants.
- Attraction — its name, its address.
- GuidedTour — its duration, its number, its visitor maximum of 20.
- Person — its name.
- Visitor — it is a Person subtype, its participant role, its possible discount-recipient role.
- Guide — it is a Person subtype, its required guide role.
- Discount — its amount, its grant for a certain visitor-tour pair.

## Relationships
- City to Attraction, 1 -> several (its attractions).
- It to GuidedTour, 1 -> various (its tour offerings for a tourist attraction).
- It to Visitor, 1 -> 0..20 (its participants), visitors taking part in it.
- It to Guide, 1 -> 1 (its required guide).
- It to Discount, 1 -> 0..* (its grants, certain visitors, amount on each).
- Visitor to it, 1 -> 0..* (its grants, certain tours, amount on each).
- Visitor to Person, subtype -> supertype (it is a person).
- Guide to it, subtype -> supertype (it is a person).
