I judged the one paper as `partial` and wrote the verdict to `papers/match/ebrains-1cc5-0be.yaml`. The validator ran with no errors.

- **doi:10.1093/cercor/bhy243** (Erb et al. 2018, Cereb Cortex): **partial**.
  - **What decided it:** the archive metadata says "The dataset contains fMRI nifti files for three monkey subjects involved in the experiment." That matches the paper's "Three adult rhesus monkeys participated in the experiment (… M1–M3)", and the file list has `m1.zip`, `m2.zip` and `m3.zip`.
  - **What the dataset lacks:** the paper's comparison between humans and monkeys rests on human 7 T fMRI that the paper takes from Santoro et al. 2014 and 2017: "applied to the human fMRI data (Santoro et al. 2014)". That human data is not in this dataset.
  - **What can be tested:** the monkey maps and the monkey decoding results. The comparisons between the two species need the human data as well.
  - **Where the human data is:** I put the two Santoro papers in `data_in`. Their DOIs, 10.1371/journal.pcbi.1003412 (PLoS Comput Biol 2014) and 10.1073/pnas.1617622114 (PNAS 2017), came from memory, not from the paper's reference list, so they should be checked. The paper does not say where that human data is archived.
