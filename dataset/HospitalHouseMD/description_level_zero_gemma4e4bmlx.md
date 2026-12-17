Classes
HospitalHouseMD — hospital, accepts patients with rare/unexplainable symptoms
Patient — first name, family name, birth date (combination unique)
Doctor — role, head doctor role
Illness — priority score (high or low)
Treatment — stages (1, 2, 3), execution status
Diagnosis — state (made by a Doctor)
ConsentForm — indicates patient agreement

Relationships
Patients are assigned one or more Doctors.
HospitalHouseMD holds Treatments for every Illness in its database.
A Treatment applies to any Diagnosis and is executed.
The head doctor approves a Diagnosis before treatment starts.
Moving a Treatment from stage 1 requires a ConsentForm signed by the Patient.
After consent is given, treatments can upgrade freely until retraction.
A Patient with a Treatment in stage 3 needs higher follow-up rate checked by its Doctors and Nurses.
Its Treatments can downgrade to lower stages (a Doctor's responsibility).
An Illness with high priority score causes all its Treatments to immediately enter stage 3 via priority stage upgrade, without patient consent.
