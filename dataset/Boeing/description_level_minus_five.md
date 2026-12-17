## Classes
- Boeing
- Aircraft/Airplane: model, built on-demand (demo versions out of scope)
- airline company (customer/client)
- Contract (global): delivery conditions, legal aspects; long-term
- Acquisition: chosen model, negotiated price, options & customizations, delivery date
- Employee/Salesperson

## Relationships
- Boeing 1 — Aircraft many (builds/sells on demand)
- Boeing 1 — airline company many (sells aircrafts to)
- Contract 1 — Acquisition several
- Contract many — airline company 1 (regulate sales, before build)
- Acquisition many — Aircraft 1
- Contract many — Salesperson 1 (managed by; may change, always one available)
- Employee 1 — Contract many (acts as salesperson for)
- airline company mother 1 — airline company daughter 0..* (aircrafts shifted to partner airlines)
