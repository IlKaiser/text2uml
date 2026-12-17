## Classes
- City: name, number of inhabitants
- Attraction: name, address
- GuidedTour: duration, number
- Person: name
- Visitor: Person
- Guide: Person
- Discount: amount

## Relationships
- City has several Attraction
- Attraction offers GuidedTour
- Visitor takes part in GuidedTour (max 20)
- Visitor granted Discount for GuidedTour
- GuidedTour requires Guide
