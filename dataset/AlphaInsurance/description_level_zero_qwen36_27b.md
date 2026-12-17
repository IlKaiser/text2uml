**Classes**
Customer — addresses company, indicates policy preferences, signs contracts, receives invoices, submits claims, receives compensation.
Broker — registered in system, assigned to customer files, assesses profiles, forwards files to head office, generates offers.
Contract — preliminary or signed, specifies coverage, dictates invoicing frequency, records price.
InsuranceProduct — policy type, base price.
Claim — compensation request, triggers case creation.
ClaimCase — handles separate damages, awaits assessment, determines approval status.
Estimator — holds area of expertise, evaluates cases, produces reports.
Report — documents assessment findings, subject to one-year retention rule.
CompensationDecision — registers approval, stipulates eligible refund costs.
Invoice — monthly or yearly billing, matches contract terms.

**Relationships**
Customer (1 -> 1) Broker, (assignment upon initial contact), (registration for help desk tracing), it oversees their account.
Broker (1 -> 0..*) Customer, (profile evaluation on site), (file forwarding to head office), (preliminary offer generation), it processes their requests.
Customer (1 -> 0..*) Contract, (signing upon offer acceptance), (coverage duration dictation), they execute it.
Contract (1 -> 1..*) InsuranceProduct, (policy type coverage), (base price setting), it defines their terms.
Contract (1 -> 0..*) Invoice, (monthly or yearly billing trigger), (frequency matching), it generates them.
Customer (1 -> 0..*) Claim, (submission upon insured event), (compensation process initiation), they file it.
Claim (1 -> 1..*) ClaimCase, (separate file opening for distinct damages), (completion awaiting), it spawns them.
ClaimCase (1 -> 1..*) Estimator, (expert routing by specialty), (evaluation request), it assigns them.
Estimator (1 -> 1) Report, (finding documentation), (one year post-payment storage), it creates it.
ClaimCase (1 -> 0..1) CompensationDecision, (approval registration), (eligible cost stipulation), it yields it.
CompensationDecision (1 -> 1) Customer, (refund sum calculation), (deposit to account), it pays them.
