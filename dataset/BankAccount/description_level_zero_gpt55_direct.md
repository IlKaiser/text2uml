## Classes
- Bank — manages customers; consists of branches.
- Customer — firstName:String; lastName:String.
- Branch — bank branch.
- Account — accountNumber:int; currentAccountBalance:double; owner:Customer.
- CurrentAccount — Account subtype; overdraftLimit:double.
- SavingsAccount — Account subtype.

## Relationships
- Bank to Customer — 1 -> 0..* (manages; customer of it).
- Bank to Branch — 1 -> 0..* (consists of branches).
- Customer to Account — 1 -> 1..5 (has), Account -> 1 Customer (owner; owner in Bank customers).
- CurrentAccount to Account — generalization (basic account type; no association multiplicity).
- SavingsAccount to Account — generalization (basic account type; no association multiplicity).
