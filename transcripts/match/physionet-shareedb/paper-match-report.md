The one paper linked to PHYSIONET:shareedb is `primary`. `papers/match/physionet-shareedb.yaml` passes validation.

- **doi:10.1371/journal.pone.0118504** (Automatic Prediction of Cardiovascular and Cerebrovascular Events Using Heart Rate Variability Analysis): **primary**, `by: agent`. The deciding evidence is the paper's Dataset section: "The whole dataset could be downloaded as 'Smart Health for Assessing the Risk of Events via ECG database' from the physionet.org website". That is this dataset's name. The paper also describes the same recordings as the archive metadata: 24-hour Holter ECGs of 139 hypertensive patients from the Centre of Hypertension at the University Hospital of Naples Federico II.

The checks script had `names_this: false`. That is probably because the paper gives the database's full name and an old PhysioNet "works" URL, not the id "shareedb".
