Classes
Bank — manages customers, consists of branches
Customer — first name (String), last name (String)
Branch —
Account — account number (int), current account balance (double)
Current Account — overdraft limit (double)
Savings Account —

Relationships
Bank 1 -> 0..* Customer
Bank 1 -> 0..* Branch
Customer 1 -> 1..5 Account, having accounts owned by it
Account 1 -> 1 Customer
Account generalizes Current Account
Account generalizes Savings Account
