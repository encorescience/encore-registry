**doi:10.1371/journal.pone.0072425 (Niu et al. 2013): `partial`**

- **Deciding evidence:** the dataset README says it "was converted from TimeSeriesHbORT_18sub_twoSessionICAdenoise(1).mat". That fits the paper's 18 analysed subjects and two resting-state fNIRS sessions, in the ICA-denoised version.
- **Supporting evidence:** Niu is first author of both. The dataset's scripts follow the paper's analyses, for example `Fig3_calTRTofRSFC_18subs.m`.
- **Why not `primary`:** the paper's main results use signals without ICA denoising, and the archive metadata does not show that the dataset holds those. The part that can be tested is the ICA re-analysis: Figs. 10 and 11 and Supporting Information S1.
- **What is uncertain:** the ICA reading rests on the source file's name. The paper names no dataset, so there is no `data_in`.

From the file listing, each `sub-*` `nirs.snirf` file averages about 26 bytes, so these look like placeholders. The 1.6 GB of time series is under `derivatives/converted_nirs`.

I opened no data files. `papers/match/openneuro-ds007477.yaml` passes validation.
