# Transport Company System — Specification

## Employees
The company employs about 60 **drivers** and 6–7 other employees (**planners** and **administrative staff**). For every employee, store the **name** and **social security number**.

- Planners and administrative staff can log into the system using a **username** and **password**.
- For administrative staff, also store their **field of activity**.

## Customers
For each **customer**, store the **name** and **billing address**.

## Vehicles
For each **vehicle**, store the **license plate number** and **mileage**. Each vehicle is of one **type**, such as refrigerated truck, small van, loading platform, or box truck.

## Repairs / Inspections
A vehicle may undergo repair or inspection. For each such event, store:
- the **repair shop** (with its **name** and **address**),
- the **employee** who brought the vehicle to the shop,
- the **duration** and **cost** of the repair.

## Orders
Orders can be assigned to drivers. When a customer requests transport, the planner determines the required vehicle type based on the schedule and package size.

For each **order**, store:
- a **comment** with additional information,
- the driver's **start time** and **finish time**,
- the **pick-up address** and **delivery address**.

Each order records:
- the **customer** who is the client,
- the **planner** who assigned the order to a vehicle,
- the **driver** and **vehicle** that completed it,
- whether the order was placed directly with an **administrative employee** or with a **partner company** (with its **name** and **address**).
