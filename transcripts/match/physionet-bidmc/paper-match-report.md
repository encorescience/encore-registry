I judged the one paper the archive links to PHYSIONET:bidmc as **partial**. The verdict is in `papers/match/physionet-bidmc.yaml` and the file passes validation.

**doi:10.1109/tbme.2016.2613124**, "Toward a Robust Estimation of Respiratory Rate From Pulse Oximeters"
- **Verdict:** `partial`, `by: agent`.
- **Deciding evidence:** the paper's Methods have a section called "The BIDMC Dataset". It describes 53 adult intensive care patients at Beth Israel Deaconess Medical Center, with PPG and impedance respiration recordings drawn from MIMIC-II, "53 recordings of 8-minute duration", and breaths marked by two annotators. That matches the archive's description of this dataset.
- **Why partial, not primary:** the paper tests its method on two datasets. Its other results come from the CapnoBase benchmark dataset (59 children and 35 adults, www.capnobase.org), which this dataset does not hold. I listed CapnoBase in `data_in`. Only the BIDMC results can be tested here.
- **Why the checks left it open:** they found no mention of this dataset by name (`names_this: false`). The paper says "BIDMC dataset" and points to the Oxford download site, not the PhysioNet page.
