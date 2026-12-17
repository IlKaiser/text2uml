## Classes

- Facepage — recently founded social network site, managers’ belief: new hype in near future, current trends basis.
- Manager — its manager role, hype expectation.
- User — unique ID, name, email, date of birth, join form completion, account-type preference.
- PersonalInformationForm — personal information fields: ID, name, email, date of birth, first join step.
- Account — unique account number, database-system automatic generation, business/personal type, single-account Terms-of-Use limit.
- AccountType — user preference, values: business account, personal account.
- DatabaseSystem — account-number automatic generation role.
- TermsOfUse — multiple-account maintenance violation, no additional personal or business account for any reason.
- BusinessAccount — Account subtype, company name requirement, monthly fee, company marketing-campaign support, business profile role.
- Company — name supplied for business account, marketing-campaign beneficiary.
- MarketingCampaign — company campaign supported by business account.
- PersonalAccount — Account subtype, contact with other Facepage users, friend-request send/receive eligibility, page-privilege grantee.
- FriendRequest — request sent and received only by personal accounts.
- Page — page name, number of visits, exact one administering account, page-name uniqueness per account.
- Privilege — grant for personal account on page of another personal account, examples: write something on the all of friends, adjust information.
- AdvertisementPage — Page subtype, business-profile special page, bounce rate, click-through rate, conversion rate.
- VisitorMetric — bounce rate (% visitors on page leave immediately), click-through rate (% visitors click a certain banner on the page), conversion rate (% visitors accomplish the intended goal, e.g., purchase or transaction).

## Relationships

- Facepage 1 -> 0..* Manager (its managers, current-trend hype belief).
- Facepage 1 -> 0..* User (Facepage users, join through personal-information form).
- User 1 -> 1 PersonalInformationForm (first join step, ID/name/email/date-of-birth entry).
- User 1 -> 1 Account (post-form account creation, single account only, multiple accounts regardless of purpose prohibited).
- User 1 -> 1 AccountType (preferred type specification, business or personal).
- DatabaseSystem 1 -> 0..* Account (automatic unique account-number generation).
- Account 1 -> 1 AccountType (business account or personal account).
- Account 1 -> 0..1 BusinessAccount (business subtype branch, exclusive with PersonalAccount).
- Account 1 -> 0..1 PersonalAccount (personal subtype branch, exclusive with BusinessAccount).
- Facepage 1 -> 1 TermsOfUse (multiple-account violation rule, no additional personal or business account allowed for any reason).
- BusinessAccount 1 -> 1 Company (company name specified by user, monthly fee paid by its user).
- BusinessAccount 1 -> 0..* MarketingCampaign (company marketing-campaign support).
- PersonalAccount 0..* -> 0..* PersonalAccount (other Facepage users, keep-in-touch contact).
- PersonalAccount 1 -> 0..* FriendRequest (sender role, only personal accounts can send).
- PersonalAccount 1 -> 0..* FriendRequest (receiver role, only personal accounts can receive).
- Account 1 -> 0..* Page (create/administer, each page exactly one account, no same page name twice per account).
- PersonalAccount 0..* -> 0..* Page (via Privilege, pages of other personal accounts only, examples: write something on the all of friends, adjust information).
- BusinessAccount 1 -> 0..* AdvertisementPage (special page creation by users with a business profile).
- Page 1 -> 0..1 AdvertisementPage (special Page subtype).
- AdvertisementPage 1 -> 1 VisitorMetric (bounce-rate, click-through-rate, conversion-rate recording).
