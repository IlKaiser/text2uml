## Classes
- Bank
- Customer: firstName, lastName: String
- Branch
- Account: accountNumber: int, accountbalance: double
- CurrentAccount: overdraftLimit: double
- SavingsAccount

## Relationships
- Bank manages any number Customer
- Bank consists any number Branch
- Customer has 1..5 Account
- Account owner Customer
- CurrentAccount, SavingsAccount inherit Account
