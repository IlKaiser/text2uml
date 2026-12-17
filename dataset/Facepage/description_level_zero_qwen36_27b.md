### Classes
User — unique ID, name, email, date of birth
Account — unique auto-generated account number, type (business or personal)
Business Account — company name, monthly fee, marketing campaign support
Personal Account — friend request handling, privilege granting to other pages
Page — page name, visit count, administration assignment
Advertisement Page — bounce rate (immediate visitor departure percentage), click-through rate (banner click percentage), conversion rate (goal completion percentage)

### Relationships
User (1 -> 1) Account, strict single registration per person, prohibiting duplicate profiles, it owns the account number.
Account (1 -> 0..*) Page, multiple pages per owner, unique names per account, it manages visit logs.
Page (0..* -> 1) Account, single administrator requirement per page, engagement metric tracking, it reports to its creator.
Personal Account (0..* -> 0..*) Personal Account, mutual friend request exchange, social connection maintenance, they interact directly.
Personal Account (0..* -> 0..*) Page, cross-account privilege assignment, content adjustment capability, they modify external pages.
Business Account (1 -> 0..*) Advertisement Page, marketing-focused page creation, campaign performance tracking, they record specific rates.
