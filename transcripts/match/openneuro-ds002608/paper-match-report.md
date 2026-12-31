I judged the one linked paper, doi:10.1038/s41467-019-13785-z ("Pain-free resting-state functional brain connectivity predicts individual pain sensitivity"), as **`partial`**. The verdict is in `papers/match/openneuro-ds002608.yaml`, and the file passes validation.

**Deciding evidence:** the paper says its raw imaging data are at OpenNeuro ds001900. The ds002608 README says it "was previously accessible at ds001900" and was reuploaded for privacy reasons. The checks missed this because the paper only gives the old number, which no longer resolves.

**Why it is not `primary`:** the README calls the dataset "Study1", used for "model training and internal validation". The paper also rests on two external validation samples, Studies 2 and 3, which are not here.
- **Study 2:** the images are in OpenNeuro ds002609, whose README says so. I listed it in `data_in`, although the paper itself does not name it.
- **Study 3:** I found no public dataset after checking a few neighbouring accession numbers, not the whole archive.

**For the attempt to know:**
- **Pain scores:** the file list shows no participants or phenotype file. The pain-sensitivity scores the model predicts would have to come from the paper's GitHub repository (`spisakt/RPN-signature`, also in `data_in`) or its source data file. I did not check that either one has them per subject.
- **Subject count:** the archive lists 41 subjects, while the paper reports 39 for Study 1 (35 after exclusions). Neither source explains the difference.

I did not open or download any data files.
