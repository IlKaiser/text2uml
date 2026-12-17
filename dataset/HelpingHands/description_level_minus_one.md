## Classes
- H2S: location, cities, PickupAndDeliveryService, website
- Person/Resident: name, streetaddress, phonenumber, emailaddress(optional), description; userrole
- Pickup: description, requestedpickeddate, weekday, time 8:00–14:00
- FoodItem/Article: description, dimensions, weightrestriction
- SecondHandArticle: coderfid/RFID, quality, corrected description, category; discarded if unusable
- Category: 134 (baby clothing, women's winter boots, fridge, microwave); neededcategories
- PickupVehicle: storage space, fleet
- PickupRoute: per weekday, per vehicle
- VolunteerDriver: available days
- H2SEmployee
- DistributionCenter
- FoodBank
- Client: home address, neededcategories

## Relationships
- Resident schedules Pickup online; places items outside front door
- Pickup contains FoodItem/Article
- H2S owns fleet PickupVehicle
- PickupRoute per Vehicle w/ VolunteerDriver; considers storage, dimensions, weightrestriction
- VolunteerDriver drives Route, performs Pickups
- Driver drops SecondHandArticle at DistributionCenter; discarded if unusable
- fooditem/non-perishable foods dropped at FoodBank (no H2S involvement)
- Employee examines quality, tags coderfid, corrects description, assigns Category
- Client indicates neededcategories; Employee calls daily re dropped articles, arranges delivery to home address
- VolunteerDriver delivers Articles before Pickups
