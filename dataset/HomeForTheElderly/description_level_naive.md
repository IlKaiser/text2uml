## Home Structure and Stays

A **Home** for the elderly is divided into **departments**. Each department consists of **rooms**, and each room contains **beds**. Every **bed** belongs to a **category**, and each category has a **price**.

An **inhabitant** is assigned a bed for the duration of a **stay**. The home offers three types of stay (one per category): rest home (RH), rest & nursing home (RNH), and service flat (SF).

An inhabitant may have more than one stay at the same time. For example, if John lives in a service flat but breaks his leg and must move to rest & nursing for a while, his service-flat stay is *suspended* rather than ended. Because John is already an inhabitant, switching to rest & nursing does not require a proposal.

## Registration and Waiting List

People wishing to reside in the home go through a **registration** process:

1. **Basic registration:** The person answers a set of questions covering basic identification data, which is then recorded in the system.
2. **Assessment:** The person's abilities are assessed through questions gauging their need for help with basic activities (eating, dressing, personal care such as showering). This assessment defines the **type of stay** best suited to the person.

Once assessed, the person is placed on the **waiting list** for the corresponding type of stay. Position on the list is determined solely by the registration date.

When a bed of the matching category becomes free, it is proposed to the person highest on the waiting list. That person must inform the home within **three days** whether they accept or refuse the proposal:

- **If refused:** The person remains on the waiting list, and a new proposal is made to the next person requesting that type of stay, and so on until someone accepts.
- **If accepted:** The person's abilities are **re-assessed** to validate the requested type of stay.
  - **If validation confirms the type of stay:** the intake date is set, and the effective stay begins on that day.
  - **If the type of stay must change:** the proposal is marked as *invalidated*, the requested type of stay is updated, and the person keeps their current position on the waiting list.

## Invoicing and Payments

Stays are invoiced monthly. Payments are treated as events, not objects. When a payment is received, it is registered and the invoice's **outstanding amount** is reduced by the amount paid:

- **Outstanding amount = zero:** the invoice is registered as **paid**.
- **Outstanding amount still positive** (underpayment): the outstanding amount is adjusted and the invoice is re-sent, showing the remaining amount to pay.
- **Overpayment:** the outstanding amount is set to zero, the invoice is registered as paid, a **credit note** is created, and the refund is executed immediately.

While an invoice is not yet registered as paid, it can be modified—for instance, to correct invoiced items if the inhabitant or their representative complains.

## Ending a Stay

When a stay ends (through the inhabitant's death or a move elsewhere), invoicing continues until all invoices are paid. The type of stay determines the amount invoiced.

When multiple stays overlap—for example, a service-flat stay continuing while the inhabitant temporarily resides in rest & nursing—both stays are invoiced, but a discount applies to the service-flat stay.
