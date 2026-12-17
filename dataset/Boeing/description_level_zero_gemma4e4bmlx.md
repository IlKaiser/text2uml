Classes
Aircraft — model, options
Airline Company — mother/daughter status
Contract — delivery conditions, legal aspects
Acquisition — negotiated price, delivery date
Employee — salesperson role

Relationships
Airline Company -> Aircraft (1 -> 0..*) (Boeing sells them)
Contract -> Acquisition (1 -> 0..*) (consisting of several purchases, each having chosen model and specific details)
Employee -> Contract (1 -> 0..*) (managing its contracts)
Airline Company <-> Airline Company (1 -> 0..*) (tracking mother-daughter relationships, allowing shifts to partner airlines)
