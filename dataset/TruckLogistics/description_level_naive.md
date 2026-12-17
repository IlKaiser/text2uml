## Locations

Each **location** has its own address and consists of **drivers** and **vehicles**.

## Drivers

Each **driver** has a first name and a last name.

## Vehicles

Each **vehicle** has a vehicle number. There are three types of vehicles:
- **Trucks**, which also have a weight.
- **Cars** (passenger cars), which also have a number of seats.
- **Vans**.

## Orders

The system also manages **orders**. Each order has:
- an origin location,
- a destination location,
- a date of execution,
- at least one assigned driver.

Orders are carried out by drivers, and each driver carries out at most one order at any given time.

## Vehicle Assignment

The system additionally records which vehicle is driven by which driver: each vehicle is assigned to at most one driver.
