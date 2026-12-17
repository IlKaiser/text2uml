## Classes

Bank — manages customers; consists of branches.  
Customer — firstName: String; lastName: String.  
Branch — bank branch.  
Account — accountNumber: int; currentAccountBalance: double; owner: Customer.  
CurrentAccount — Account subtype; overdraftLimit: double.  
SavingsAccount — Account subtype.  

## Relationships

Bank — Customer, 1 -> 0..*, it manages them.  
Bank — Branch, 1 -> 0..*, it consists of them.  
Customer — Account, 1 -> 1..5, it has them, each having one owner (Customer, one of Bank's customers).  
Account — CurrentAccount, 1 -> 0..*, it generalizes this basic account type.  
Account — SavingsAccount, 1 -> 0..*, it generalizes this basic account type.
