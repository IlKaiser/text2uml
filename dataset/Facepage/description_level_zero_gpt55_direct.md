## Classes

Facepage — it is a new social network site, recent foundation, managers, near-future hype conviction, basis: current trends, TermsOfUse.  
Manager — they manage it, conviction: it as near-future hype, basis: current trends.  
User — they have personal information: ID (unique), name, email, dateOfBirth; join Form role; Account type preference.  
Form — it has personal-information fields: ID, name, email, dateOfBirth; prerequisite role for Account creation.  
DatabaseSystem — it has automatic Account.accountNumber generation role.  
Account — it has accountNumber (unique, automatic DatabaseSystem generation), type: BusinessAccount xor PersonalAccount, per-User maximum: one.  
BusinessAccount — it is an Account subtype, business profile, companyName requirement, monthly fee, company marketing-campaign support purpose.  
PersonalAccount — it is an Account subtype, contact role with other Facepage users, sole FriendRequest send/receive capability.  
Company — it has name, marketing-campaign beneficiary role.  
FriendRequest — it has request action, sender restriction: PersonalAccount only, receiver restriction: PersonalAccount only.  
Page — it has pageName, numberOfVisits, logged fields, administrator Account, pageName uniqueness scope: per Account.  
Privilege — it has access grant to Page for PersonalAccount, examples: write something on the all of friends, adjust some information.  
AdvertisementPage — it is a Page subtype, bounceRate (percentage of visitors on the page with immediate exit), clickThroughRate (percentage of visitors on the page with click on a certain banner), conversionRate (percentage of visitors with intended-goal completion, e.g., purchase or transaction).  
TermsOfUse — it has Facepage policy role, rule: no multiple Account maintenance, no additional personal or business Account for a User with an existing personal or business Account, any reason.  

## Relationships

Facepage–Manager — it 1 -> 1..* them (its managers; their conviction: it as near-future hype; their basis: current trends).  
Facepage–User — it 1 -> 0..* them (their join action; their Form prerequisite; its no-additional-Account enforcement via TermsOfUse).  
Facepage–TermsOfUse — it 1 -> 1 it (policy ownership; multiple-Account maintenance violation rule).  
User–Form — they 1 -> 1 it (first join action: fill in it; its fields: ID, name, email, dateOfBirth).  
User–Account — they 1 -> 1 it (creation post-Form; type specification: BusinessAccount xor PersonalAccount; existing personal or business Account blocks any additional personal or business Account for any reason).  
Account–User — it 1 -> 1 them (owner; their multiple-Account maintenance: TermsOfUse violation, any purpose).  
DatabaseSystem–Account — it 1 -> 0..* them (accountNumber generation; uniqueness on Account.accountNumber).  
Account–BusinessAccount — it 1 -> 0..1 it (subtype option; xor PersonalAccount).  
Account–PersonalAccount — it 1 -> 0..1 it (subtype option; xor BusinessAccount).  
BusinessAccount–Company — it 1 -> 1 it (companyName specification; marketing-campaign support purpose; User monthly fee).  
PersonalAccount–User — it 1 -> 0..* them (keep-in-touch role; targets: other Facepage users).  
PersonalAccount–FriendRequest — it 1 -> 0..* them (sender role and receiver role; every FriendRequest: 1 sender PersonalAccount, 1 receiver PersonalAccount; only PersonalAccount endpoints).  
Account–Page — it 1 -> 0..* them, each administered by exactly one Account (creation role; pageName unique per Account).  
PersonalAccount–Privilege — it 1 -> 0..* them (grantee role; target Page: another PersonalAccount's Page; examples: write something on the all of friends, adjust some information).  
Privilege–Page — they 0..* -> 1 it (access-grant target; page actions: write something on the all of friends, adjust some information).  
BusinessAccount–AdvertisementPage — it 1 -> 0..* them (special Page creation capability; User profile: business).  
Page–AdvertisementPage — it 1 -> 0..1 it (special subtype; recorded metrics: bounceRate, clickThroughRate, conversionRate).
