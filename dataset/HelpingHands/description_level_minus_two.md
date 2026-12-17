## Classes
- **H2S**: location (independent per city); Pickup and Delivery Service; website; fleet
- **Resident**: name, street address, phone number, email(optional), description
- **Item**: description, dimensions, weight
- **SecondHandArticle**: RFID device, category (134 categories: baby clothing, women's winter boots, fridge, microwave…)
- **NonPerishableFood**
- **Pickup**: weekday requested, 8:00–14:00, front door
- **PickupVehicle**: storage space
- **VolunteerDriver**: available days
- **PickupRoute**: per weekday, per vehicle
- **H2S Employee**
- **DistributionCenter**
- **FoodBank**
- **Client**: home address; needed categories
- **Delivery**

## Relationships
- Resident schedules Pickup via website; places Items outside front door at street address
- H2S owns fleet of PickupVehicle
- PickupRoute per PickupVehicle with available VolunteerDriver; considers storage space, dimensions, weights
- VolunteerDriver indicates available days on website; performs Pickup
- Driver drops SecondHandArticle at DistributionCenter, NonPerishableFood at FoodBank (handled without H2S)
- H2S Employee examines quality, tags RFID, corrects description, assigns category
- Client receives SecondHandArticle from H2S; indicates needed categories
- H2S Employee calls Client end of day re relevant articles; arranges Delivery to home address
- VolunteerDriver performs Delivery before Pickup per PickupRoute
