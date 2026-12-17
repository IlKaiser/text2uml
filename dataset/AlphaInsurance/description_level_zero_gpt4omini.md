## Classes
- Alpha Insurance — provides various types of insurance policies.
- Customer — requests insurance policies, sends claims for compensation.
- Broker — assigned to follow customer’s file, registered in the system.
- Contract — signed by customer and broker, stipulates coverage and invoicing.
- Claim Case — opened for compensation requests, can handle multiple types of damage.
- Estimator — assesses claim cases based on area of expertise, issues reports.
- Compensation Decision — registers eligible costs for refund, calculates compensation.
- Report — issued by estimators, stored for legal purposes.

## Relationships
- Customer, 1 -> 1, is assigned to one Broker.
- Broker, 1 -> 0..*, manages many Customers.
- Customer, 1 -> 0..*, indicates one or more types of Insurance Policies.
- Contract, 1 -> 1, is signed by one Customer and one Broker.
- Claim Case, 1 -> 0..*, is opened for one Customer.
- Claim Case, 1 -> 0..*, can handle multiple types of damage.
- Estimator, 1 -> 0..*, assesses many Claim Cases.
- Report, 1 -> 1, is issued for one Claim Case.
- Compensation Decision, 1 -> 1, is registered for one Claim Case.
- Compensation Decision, 1 -> 1, calculates compensation for one Customer.
