## HospitalHouseMD Specification

**Patients and Diagnosis**

HospitalHouseMD is a hospital that accepts patients with rare and often unexplainable symptoms. Each patient is assigned one or more doctors, who attempt to make a diagnosis. Before any treatment can begin, the head doctor must approve a diagnosis made by another doctor.

**Illnesses and Treatments**

For each illness, HospitalHouseMD maintains a database of all possible treatments. Any treatment can be applied to a diagnosis and then executed.

A treatment can be in one of three stages:

- **Stage 1** is the weakest treatment. It requires no patient consent and can start immediately.
- **Stages 2 and 3** are stronger. When Stage 1 does not work, the treatment moves to Stage 2 or directly to Stage 3, per the rules below.

**Consent for Upgrading**

To move any of a patient's treatments above Stage 1, the patient must give consent by signing a form. Once signed, all of that patient's applied treatments may be freely upgraded (Stage 1 → 2 → 3) without asking again, until the patient retracts consent.

Patients with a treatment in Stage 3 require a higher follow-up rate and are checked more often by nurses and doctors. When a treatment no longer needs this higher follow-up rate, a doctor may downgrade it to a lower stage.

**Priority Score**

Each illness also has a priority score, used to prevent outbreaks (e.g., from unknown viruses). The score can change at any time. Currently, only two values exist: **high** and **low**.

When an illness's priority score becomes high, all applied treatments for that illness are immediately moved to Stage 3 via a priority stage upgrade. This upgrade requires no patient consent.
