## Classes
- Helping Hands Store (H2S) — collects second hand articles, collects non-perishable foods, operates in many cities.
- Resident — name, street address, phone number, optional email address, description of items.
- Pickup Vehicle — used to collect items, has available storage space.
- Volunteer Driver — indicates available days.
- Distribution Center — receives second hand articles, examines quality, tags articles with RFID, assigns categories.
- H2S Employee — examines articles, double checks descriptions, assigns categories, calls clients.
- Client — receives second hand articles, indicates needed categories, home address.

## Relationships
- H2S collects many second hand articles (1 -> 0..*), from residents.
- H2S collects many non-perishable foods (1 -> 0..*), from residents.
- Resident schedules many pickups (1 -> 0..*), via H2S website.
- H2S has many pickup vehicles (1 -> 0..*), for collecting items.
- Pickup Vehicle has one volunteer driver (1 -> 0..1), available for the day.
- Pickup Vehicle determines one pickup route (1 -> 1), based on available storage space and scheduled items.
- Volunteer Driver completes many scheduled pickups (1 -> 0..*), between 8:00 and 14:00.
- H2S Employee examines many second hand articles (1 -> 0..*), at the distribution center.
- H2S Employee tags many articles (1 -> 0..*), with RFID devices.
- H2S Employee assigns one category (1 -> 1), from a standard list of 134 categories.
- Distribution Center offers additional service for many clients (1 -> 0..*), unable to visit in person.
- H2S Employee calls many clients (1 -> 0..*), to inform about relevant articles.
- H2S Employee arranges delivery of many articles (1 -> 0..*), to client’s home address, made by a volunteer driver before pickups.
