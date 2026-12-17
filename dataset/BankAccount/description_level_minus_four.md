## Classes
- Bank
- Customer: firstName String, lastName String
- Branch
- Account: accountNumber int, balance double
- CurrentAccount: overdraftLimit double
- SavingsAccount

## Relationships
- Bank manages any number Customer
- Bank consists of any number Branch
- Customer has 1..5 Account
- Account owner Customer
- CurrentAccount isa Account
- SavingsAccount isa Account
