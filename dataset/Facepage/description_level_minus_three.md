## Classes
- User: ID (unique), name, email, date of birth
- Account: account number (unique, auto-generated)
- Business account: company name, monthly fee; marketing campaigns
- Personal account: send/receive friend requests
- Page: page name, number of visits; name unique per account
- Advertisement page: bounce rate, click-through rate, conversion rate

## Relationships
- User —has— Account (1 only, no multiple)
- Business/Personal account —is-a— Account
- Account —creates/administrates— Page (exactly 1 account per page)
- Personal account —privileges to— Pages of other personal accounts
- Business account —creates— Advertisement page
- Advertisement page —is-a— Page
