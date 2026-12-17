## Classes

- **Alpha Insurance** — insurance company, provides various insurance policies to clients
- **Customer** — addresses it, indicates desired policy types, receives offers, signs contracts, sends claims, receives compensation to account
- **Broker** — assigned to follow customer's file, registered in system, serves as first account manager, assesses profile on the spot or sends file to head office
- **Help Desk** — traces first account manager based on contract
- **Insurance Policy** — various types, customer indicates desired type(s) to sign for
- **Insurance Product** — basis for preliminary offer, price determines invoicing amount
- **Contract/Offer** — preliminary offer made in person or by email (also to existing customers), signed by both parties, specifies invoice frequency (monthly or yearly)
- **Head Office** — receives customer's file for analysis
- **Claim** — sent by customer for compensation upon insured event
- **Claim Case** — one or several opened per claim (e.g. material damage & physical damage handled separately), sent for assessment, approved or not
- **Estimator** — assesses case file based on area of expertise
- **Estimator Report** — issued by them, stored in database for at least one year after payment for legal purposes
- **Compensation Decision** — registered upon approval, stipulates which costs eligible for (partial) refund
- **Invoice** — monthly or yearly per contract choice, based on insurance product price
- **Database** — stores estimator reports for at least one year after compensation payment

## Relationships

- Alpha Insurance provides Insurance Policy to Customer (1 -> 0..*).
- Broker assigned to it (1 -> 1, follows its file).
- Help Desk traces it as first account manager based on Contract (1 -> 0..*).
- Customer indicates Insurance Policy type(s) to it (1 -> 0..*).
- It assesses Customer profile on the spot or sends its file to Head Office (1 -> 0..1).
- Contract/Offer made on Insurance Product to it (1 -> 0..*, in person or by email, also extended to existing customers).
- It signed by both parties, Customer and Alpha Insurance (1 -> 1).
- Customer invoiced per it (1 -> 0..*, monthly or yearly) based on Insurance Product price.
- It sends Claim for compensation upon insured event (1 -> 0..*).
- Company opens Claim Case from it (1 -> 1..*).
- It sent for assessment by Estimator (1 -> 1..*, based on area of expertise).
- They issue Estimator Report (1 -> 1..*).
- It determines Claim Case approval (1..* -> 1).
- Compensation Decision registered upon approval (1 -> 1, stipulates eligible costs for partial refund).
- Compensation calculated from supplied documents, paid to its account (1 -> 1).
- It stored in Database for at least one year after compensation payment (1..* -> 1, legal purposes).
