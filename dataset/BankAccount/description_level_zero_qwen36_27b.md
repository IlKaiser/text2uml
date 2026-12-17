### Classes
Bank — manages customers, contains branches
Customer — firstName (String), lastName (String)
Branch — part of bank
Account — accountNumber (int), balance (double)
CurrentAccount — overdraftLimit (double)
SavingsAccount — basic account type

### Relationships
Bank (1 -> 0..*) manages Customers, it also contains Branches (1 -> 0..*).
Customer (1 -> 1..5) owns Accounts, they store an accountNumber (int) and balance (double).
Account (1 -> 1) assigns a Customer owner, it splits into CurrentAccounts (overdraftLimit: double) and SavingsAccounts (basic type).
