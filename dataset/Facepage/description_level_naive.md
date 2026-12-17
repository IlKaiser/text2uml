# Facepage — Requirements Specification

Facepage is a newly founded social network site. To join, a new user must first complete a form with their personal information: **ID**, **name**, **email**, and **date of birth**. Each user has a unique ID.

## Accounts

Once the form is completed, an **account** is created. Each account is uniquely identified by an **account number**, generated automatically by the database system. The user must choose one of two account types:

- **Personal account** — lets the user stay in touch with other Facepage users. Only personal accounts can send or receive **friend requests**.
- **Business account** — designed to support companies in their marketing campaigns. A business account requires a **company name** and is subject to a **monthly fee**.

A user may hold only one account. If a user already has a personal or business account, Facepage must not allow that user to create any additional account, for any reason.

## Pages

An account can create several **pages**. Each page is administered by exactly one account, but a personal account may grant other personal accounts privileges to its pages (e.g., posting on a friend's wall, editing information). For each page, the **page name** and **number of visits** are recorded. Within a single account, no two pages may share the same name.

## Advertisement Pages

A business account can create a special type of page: an **advertisement page**. In addition to standard page data, it records:

- **Bounce rate** — the percentage of visitors who leave the page immediately.
- **Click-through rate** — the percentage of visitors who click a given banner on the page.
- **Conversion rate** — the percentage of visitors who complete the intended goal, such as a purchase or transaction.
