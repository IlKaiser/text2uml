## Classes

- **H2S (Helping Hands Store)** — collects second hand articles and non-perishable foods, distributes them to those in need, operates in many cities (each run independently), offers Pickup and Delivery Service.
- **City** — location where H2S operates, run independently.
- **Resident** — name, street address, phone number, optional email address, item description, places items outside front door on requested weekday morning.
- **Pickup and Delivery Service** — offered by H2S, allows a resident to schedule pickup online.
- **Pickup Vehicle** — fleet, storage space, collects items from residents.
- **Volunteer Driver** — available days (indicated on website), drives vehicles, drops off articles at distribution center, drops off foods at food bank, delivers articles to clients.
- **Pickup Route** — determined per weekday per vehicle (with available driver), accounts for storage space and item dimensions/weights.
- **Scheduled Pickup** — time window 8:00–14:00, items with dimensions and weights.
- **Second Hand Article** — description (from resident, correctable), quality, RFID tag, category.
- **Non-Perishable Food** — dropped at food bank directly.
- **Distribution Center** — receives second hand articles, offers additional service for clients (in some cities).
- **Food Bank** — receives non-perishable foods, deals with them without H2S involvement.
- **H2S Employee** — examines quality, tags articles with RFID, checks/corrects descriptions, assigns categories, calls clients, arranges delivery.
- **RFID Device** — tags usable articles.
- **Category** — standard list of 134 categories (e.g., baby clothing, women's winter boots, fridge, microwave).
- **Client** — receives second hand articles, home address, indicates needed categories, unable to personally visit distribution center.
- **Delivery** — of articles to client's home, made by volunteer driver before pickups.

## Relationships

- H2S operates in many Cities (1 -> 0..*), each run independently.
- It offers Pickup and Delivery Service (1 -> 1).
- A Resident schedules Scheduled Pickup via it (1 -> 0..*), entering name, street address, phone number, optional email address, and item description.
- Pickup Vehicle belongs to its fleet (0..* -> 1).
- Volunteer Driver indicates available days on its website (1 -> 0..* days).
- Pickup Route is determined for each Pickup Vehicle with an available Volunteer Driver (1 -> 1, per weekday), accounting for storage space and item dimensions/weights.
- It includes Scheduled Pickups (1 -> 0..*), each occurring between 8:00 and 14:00.
- Volunteer Driver drops off collected Second Hand Articles at Distribution Center (0..* -> 1), after completing all of them.
- They drop off Non-Perishable Foods at Food Bank (0..* -> 1), which then deals with them without H2S involvement.
- H2S Employee examines quality of received Second Hand Articles at Distribution Center (1 -> 0..*).
- Those that can still be used are tagged with RFID Device (0..* -> 1).
- They double-check and correct description of each (1 -> 0..*), given by the resident.
- They assign Category to it (1 -> 0..*), from a standard list of 134 categories.
- Distribution Center offers additional service for Clients (1 -> 0..*), in some cities, for those unable to personally visit it.
- They indicate needed Categories (1 -> 0..*).
- H2S Employee calls them at end of each day (1 -> 0..*), informing about relevant articles dropped off that day.
- They arrange Delivery of article to their home address (1 -> 0..*), if the client still needs it.
- It is made by Volunteer Driver (0..* -> 1), before picking up items according to the pickup route.
