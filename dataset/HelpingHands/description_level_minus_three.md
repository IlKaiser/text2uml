## Classes
- H2S (Helping Hands Store): location, independent; city, many cities
- Resident: name, street address, phone number, email address(optional), description
- items: dimensions, weights
- Scheduled pickup: date, weekday, pickup time 8:00–14:00, front door
- second hand article: description, quality, RFID device, category
- non-perishable food
- Category: list, 134 (baby clothing, women’s winter boots, fridge, microwave)
- Fleet
- pickup vehicle: storage space
- volunteer driver: available days
- PickupRoute
- H2S employee
- distribution center
- food bank
- Client: home address, needed categories

## Relationships
- Resident schedules pickup via H2S website (Pickup and Delivery Service)
- pickup collects items: second hand article, non-perishable food
- Fleet has pickup vehicles
- volunteer driver drives pickup vehicle on PickupRoute
- PickupRoute considers storage space, dimensions/weights
- driver drops second hand article at distribution center
- driver drops non-perishable food at food bank
- H2S employee examines quality, tags RFID, corrects description, assigns category from list
- Client indicates needed categories; H2S employee calls, arranges delivery
- volunteer driver delivers article to Client home address before pickup route
