## Classes
- house: address, building material(wood/brick/concrete)
- basement: size, name
- earthbasement: humidity level
- concretebasement
- semidetachedhouse: own garden, number of windows
- carport: double carport, flat roof
- garage: automatic garage door
- company: name, address
- job log: number of hours, agreed price

## Relationships
- house 1 — basement 0..1
- basement 1 — earthbasement 1 (is-a, exactly 2 types)
- basement 1 — concretebasement 1 (is-a, exactly 2 types)
- house 1 — semidetachedhouse 1 (is-a)
- semidetachedhouse 1 — carport 2 (XOR garage)
- semidetachedhouse 1 — garage 1 (XOR carport)
- house 1 — company several
- house 1 — job log many
- company 1 — job log many
