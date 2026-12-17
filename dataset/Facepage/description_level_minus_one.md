## Classes
- User: userid (unique), name, email, birthdate
- Account: accountnumber (unique, auto-gen), typeofprivilege
- businessaccount: companyname, monthly fee (subtype)
- personalaccount (subtype)
- Page: pagename, number of visits; unique name per account
- personalpage
- advertisementpage: bouncerate, clickthroughrate, coversionrate (subtype)
- friendrequest: receiver

## Relationships
- User fills form, creates Account (one only; multiple violates Terms of Use)
- Account creates several Page; Page administrated by exactly one Account
- personalaccount granted privileges to pages of other personalaccount
- personalaccount send/receive friendrequest
- businessaccount creates advertisementpage
