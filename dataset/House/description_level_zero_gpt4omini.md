## Classes
- House — address, building material (wood, brick, concrete), may have Basement (size, name), may be Semi-Detached (has garden, number of windows).
- Basement — type (earth, concrete), humidity level (only for earth basements).
- Semi-Detached — has two Carports or Garage.
- Carport — is double (boolean), has flat roof (boolean).
- Garage — has automatic door (boolean).
- Company — name, address.
- Job Log — number of hours, agreed price.

## Relationships
- House (1 -> 0..*) serviced by Company, storing names and addresses.
- Company (1 -> 0..*) carries out Job Log in House, recording number of hours and agreed price. 
- Semi-Detached (1 -> 0..2) has Carport, or (1 -> 1) has Garage.
