The match file is written and passes validation, with one paper judged.

**doi:10.1111/epi.18606** (Hristova et al., Epilepsia 2025): `partial`

- **Deciding evidence:** the archive description says "The Dandiset contains 23 of the 24 animals analysed in Hristova et al., Epilepsia 2025: 14 Grin2b+/- and 9 wild-type rats". The paper's Methods match it on the numbers of animals, the TaiNi system, the 250.4 Hz sampling rate and the multi-day recordings.
- **What can be tested:** the baseline EEG and EMG findings, meaning spike-and-wave discharges, sleep-wake states and spectra.
- **What is missing:** the archive metadata does not describe the 4 h drug recordings (systemic and intrathalamic ethosuximide and memantine), the western blots, or the growth and motor tests. The paper names no deposit for these and says raw data are "available upon request", so I left `data_in` out.

**Points to know:**
- **Animal 424:** the description says it will be added later, but this version's file listing already includes `sub-GRIN2B-424`. That makes 24 animals, the paper's full baseline count.
- **Zenodo:12700972:** the checks flagged this as another dataset, but it is the lab's seizure-detection code.
- **Data access:** I read only metadata and file paths, and opened no data file.
