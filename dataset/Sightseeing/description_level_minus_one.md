# Classes
- City: name, numberofinhabitants
- Attraction: name, address
- GuidedTour: duration, number
- Person: name
- Visitor, Guide: Person

# Relationships
- City has several Attractions
- Attraction offers GuidedTours
- GuidedTour ≤20 Visitors participate
- Visitor granted discount (amount) for GuidedTour
- GuidedTour requires Guide
