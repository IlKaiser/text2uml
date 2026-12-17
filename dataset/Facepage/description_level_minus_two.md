## Classes
- Facepage: social network site
- User: ID (unique), name, email, date of birth; fills form with personal information
- Account: account number (unique, auto-generated); one per user
- Business account: company name, monthly fee (subtype), marketing campaigns
- Personal account: friend requests (subtype)
- Page: page name, number of visits; name unique per account
- Advertisement page: bounce rate, click-through rate, conversion rate (subtype, by business account); rates = percentage of visitors

## Relationships
- User creates/has Account (max one, no multiple)
- Account administers Page (1 per page; creates several)
- Personal account granted privileges (write, adjust information) to Pages of other personal accounts
- Personal account send/receive friend request to Personal account
