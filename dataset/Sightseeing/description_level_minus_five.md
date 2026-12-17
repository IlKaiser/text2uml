## Classes
- City: name, number of inhabitants
- Attraction: name, address
- GuidedTour: duration, number
- Person: name
- Discount: amount

## Relationships
- City 1 — several Attraction
- Attraction 1 — various GuidedTour
- GuidedTour 1 — 0..20 Visitor
- GuidedTour 1 — 1 Guide
- Visitor many — many GuidedTour: Discount amount
- Visitor 1 — 1 Person
- Guide 1 — 1 Person
