# Bank Class Diagram Specification

Create a class diagram based on the following description.

**Bank**
- Manages any number of **Customers**.
- Consists of any number of **Branches**.

**Customer**
- Attributes: `firstName` (String), `lastName` (String).
- Owns between 1 and 5 **Accounts**.

**Account**
- Attributes: `accountNumber` (int), `balance` (double).
- Has exactly one owner, who is a **Customer** of the bank.
- Has two subtypes:
  - **Current Account** — adds attribute `overdraftLimit` (double).
  - **Savings Account**.
