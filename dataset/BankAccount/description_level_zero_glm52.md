## Classes

- **Bank** — manages customers, consists of branches
- **Customer** — firstName: String, lastName: String
- **Branch** — part of bank
- **Account** — accountNumber: int, balance: double, owner: Customer
- **CurrentAccount** — overdraftLimit: double (subtype of Account)
- **SavingsAccount** — subtype of Account

## Relationships

- Bank manages Customer (1 -> 0..*).
- It consists of Branch (1 -> 0..*).
- Customer has Account (1 -> 1..5), each with an owner (a customer of the bank).
- CurrentAccount and SavingsAccount are subtypes of it.
