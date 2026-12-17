**Cruise Booking Domain Specification**

- **Provider** — has a *name* and a *location*. Each cruise is organized by exactly one provider.

- **Cruise** — identified by a *number* and a *name*, with a *start date* and *end date*. A cruise requires many employees, uses one ship, heads for one destination area, and offers several shows.

- **Employee** — has a *name* and a *social security number*.

- **Guest** — has a *name* and a *VIP* indicator (VIP or not). A guest may take part in several cruises, and each cruise has several guests (many-to-many).

- **Ship** — has a *name*, a *number of decks*, a *length*, and a *number of passengers*. One ship can be used for several cruises.

- **Travel Agency** — has a *name* and an *address*. A cruise is booked through a travel agency.

- **Booking** — has a unique *booking number* and a *booking date*.

- **Destination Area** — has a *name* and a *sea name*.

- **Show** — has a *title* and a *duration*.

- **Ticket** — each cruise has several tickets, and each ticket belongs to exactly one cruise. A guest may hold any number of tickets, but at most one ticket per cruise.
