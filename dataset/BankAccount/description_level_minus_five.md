## Classes
- Bank
- Customer: firstName String, lastName String
- Branch
- Account: accountNumber int, balance double
- CurrentAccount: overdraftLimit double
- SavingsAccount

## Relationships
- Bank 1 manages 0..* Customer
- Bank 1 consists of 0..* Branch
- Customer 1 (owner) owns 1..5 Account
- CurrentAccount inherits Account
- SavingsAccount inherits Account
