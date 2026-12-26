The round 1 revision of `peterson-2020-01` is finished. The entry passes its checks and a clean run (24 minutes), and every number in that run matches the ones the conclusions use. Nothing was committed or pushed.

## Outcomes
**No outcome changed, and the verifier agreed with all 16:** 6 reproduced, 1 partially reproduced, 4 not reproduced, 5 blocked. `fig9-subject9-below-mcat` is now marked as resting on an assumption.

**Three of the "not reproduced" outcomes depend on how one sentence is read.** The paper says "The number of spatial filters in CSP was set to 3", and the claims file takes this as 3 pairs. I ran three filters in all as a variant, with three choices of which three:

| Claim | 3 pairs (claims file) | Three filters in all |
|---|---|---|
| CSP accuracy within tolerance | 0 of 16 readings | 8, 8 or 15 of 16 |
| Subject 9 below the threshold | 0 of 16 | 8 to 12 of 16 |
| PTFBCSP above CSP | 13 of 32 | 21 to 26 of 32 |

Because the criterion fixes 3 pairs, I kept the outcomes and asked a reader about it in `questions/peterson-2020.yaml`.

## Added
- **Unfiltered signals:** all three methods were run over every reading and seed.
  - CSP falls within tolerance in 2 of 16 readings.
  - Subject 9 falls below the threshold in 6 of 16.
  - PTFBCSP is still never within tolerance.
- **EMG timing:** the `sub-09` RUN0 EMG file starts about 14 s after the EEG, which explains why the verifier saw no grasps there. Moving the cues by up to 20 s either way leaves at most 2 contaminated trials in any kept subject.
- **Released epochs:** they match the dataset within 0.35 uV, except for 21 of 1,590 trials cut one sample apart.
- **Data searches:** the GitHub, DataCite and Zenodo queries and their results are now printed.
- **Findings:** two new ones, the S09 EMG offset and a question to the paper's authors about the CSP filters and the filtering.

## Corrected
- **Class priors:** the GSDA classifier now includes them. PFBCSP moves from 75.65% to 75.63%, with 19 of 32 readings in tolerance instead of 20.
- **Helper docstring:** it no longer claims a sample-for-sample match with the released epochs.
- **Conclusions:** they now say that:
  - the Figure 8 and 10 results hold only under readings other than the adopted one;
  - the time-frequency result depends on using variance features;
  - the PTFBCSP failure is under assumed GSDA settings;
  - learning the filters on all trials does not explain the paper's values.

## Not done
- **Reference 26 and the RCSP toolbox:** I could not check either. The reference's repository copy asked an earlier run for a login, and the toolbox download led to a Google sign-in page. The paper's own GSDA settings remain unknown.
- **Figures 9 to 11:** they were not supplied, so per-subject values and maps could not be compared.
- **EMG offsets in RUN1 to RUN4:** these cannot be estimated, because those runs contain no grasps.
