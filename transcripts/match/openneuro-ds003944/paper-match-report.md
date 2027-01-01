**doi:10.1007/s10548-026-01249-9** ("What Static Connectivity Misses"): `partial`

- **Deciding evidence:** the Data Availability section names two OpenNeuro datasets as the source of the EEG data it analyses, ds003944 (this one) and ds003947.
- **What matches:** the paper's recordings are 5-minute resting EEG on a 60-channel cap with the Elekta Neuromag Vectorview system, in first-episode psychosis patients and controls. The archive README describes the same setup.
- **Why not `primary`:** the paper pools 78 patients and 60 controls. This dataset has 82 subject entries, and ds003947, listed in `data_in`, has 61. The patient and control comparisons can be tested here, but the exact reported numbers need both datasets.
- **Uncertain:** the main text does not say which subjects came from which dataset. I did not read the supplement.

**Possible overlap between the datasets:** the README says ten subjects with an "A" suffix (such as sub-2140A) come from the second sample. Some numbers appear both with and without the suffix (such as 2174 and 2174A), so the 82 entries may not be 82 different people.

**Another candidate paper:** the archive's reference list also cites Phalen et al. 2020, on resting-state alpha networks in first-episode schizophrenia, by an overlapping author group. It is not among the papers I was given, so I did not judge it, but it may be worth a look at triage.

The match file passes validation.
