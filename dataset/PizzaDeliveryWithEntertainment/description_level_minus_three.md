## Classes
- app user {birthday, name, address, unique id}; supertype
- business owner: user {LinkedIn account}
- hungry customer: user {delivery address}
- entertainer: user {stage name, bio, price per 30 minutes}
- pizza restaurant {zip code, address, phone number, website, opening hours}
- pizza {name, crust structure, price}; unique
- order {ID, date, time placed, latest time of delivery, number of people}
- entertainment order: order {type of entertainment, duration}

## Relationships
- business owner owns many pizza restaurant
- pizza restaurant offers many pizza
- hungry customer makes many order
- order for 1+ pizza
- entertainment order fulfilled by exactly 1 entertainer
- entertainer works for pizza restaurant(s), availability by day
