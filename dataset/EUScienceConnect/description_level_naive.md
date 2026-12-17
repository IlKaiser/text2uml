## Background

The European Union has funded the creation of a cross-national research database storing information about scientific articles written by researchers at EU institutions. This database will be built by the company Science Connect.

## Persons and Institutions

The system stores information about **persons** (scientific staff) and **research institutions**. A person is uniquely identified by a *person ID*; an institution is uniquely identified by an *institution code*.

For each person, the system also records:
- a phone number,
- keywords identifying his/her key research topics,
- the institution he/she works for.

A person can simultaneously be the author of one article and a reviewer of another peer-reviewed article.

## Scientific Articles

Each **scientific article** is uniquely identified by a *DOI* (document object identifier). The system also stores each article's title and its authors; when an article has multiple authors, it stores the position of each author.

An article is one of two types:
- **Peer-reviewed paper** — the system additionally stores its citation count and the persons who reviewed it.
- **Technical report** — always published by exactly one research institution. A research institution may publish multiple technical reports.

## Publishers and Journals

The system tracks scientific **publishers** (e.g., IEE, Elsevier), each identified by *name*.

A publisher can publish multiple **journals**, each given a name by that publisher (e.g., Decision Support Systems). Journal names are not unique across publishers—for example, both IEE and Elsevier may have a journal titled *Management Science*. Each journal also has an impact factor, measuring its scientific impact. Research institutions can subscribe to journals.

Only peer-reviewed papers—never technical reports—are published in journals.
