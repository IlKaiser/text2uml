## Classes
- Bank
- Customer: firstName, lastName: String
- Branch
- Account: accountNumber: int, balance: double
- CurrentAccount/CheckingAccount: overdraftLimit: double
- SavingsAccount

## Relationships
- Bank manages any number Customers
- Bank consists of any number Branches
- Customer owner 1..5 Accounts
- CurrentAccount, SavingsAccount inherit Account
