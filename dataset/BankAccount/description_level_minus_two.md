## Classes
- Bank
- Customer: firstName, lastName: String
- Branch
- Account: accountNumber: int, accountBalance: double, type
- CurrentAccount: overdraftLimit: double
- SavingsAccount

## Relationships
- Bank manages any number Customer
- Bank consists any number Branch
- Customer has 1..5 Account
- Account owner: Customer
- CurrentAccount, SavingsAccount: type inherit Account; description
