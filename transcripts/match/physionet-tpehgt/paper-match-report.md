I gave the one paper a verdict of `partial`, and the match file passes validation.

**doi:10.1371/journal.pone.0202125**, "Characterization and automatic classification of preterm and term uterine records": **partial**.
- **What decided it:** the paper's main results use two datasets. Its Data Availability section names this dataset ("All TPEHGT DS files are available from the Term-Preterm EHG with Tocogram Dataset (TPEHGT DS) residing on Physionet") and also the older Term-Preterm EHG Database, PhysioNet:tpehgdb (doi:10.13026/C2FW2V).
- **What this dataset supports:** the paper introduces TPEHGT DS, and its characterization and its contraction versus non-contraction classification findings rest on it. That is 26 records from pregnant women and 5 from non-pregnant women, each with three EHG signals and a tocogram.
- **What it does not:** the headline preterm prediction results come from the other database. They are 100% accuracy on early records, and 96.33% accuracy with an AUC of 99.44% on all records ("for all records of the TPEHG DB"). I put PhysioNet:tpehgdb in `data_in`.
