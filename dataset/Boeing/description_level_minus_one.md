## Classes
- Boeing
- AirlineCompany: name
- Contract: contractid, delivery conditions, legal aspects, text
- Acquisition: acquisitionid, negotiatedpice, options & customizations, deliverydate
- Airplane: airplaneid
- Model: modelid
- Employee: employeeid (salesperson)

## Relationships
- Boeing sells Airplane to AirlineCompany
- Airplane built on-demand after sales agreement; demo versions out of scope
- Contract regulates sales w/ AirlineCompany; consists of several Acquisitions
- Acquisition of Airplane, chosen Model
- salesperson manages several Contracts; may change over time
- AirlineCompany mother-daughter; track aircrafts shifted to partner airlines
