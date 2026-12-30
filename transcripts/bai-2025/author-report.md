The reproduction attempt on Bai et al. (2025) is finished: of 30 claims, 17 are reproduced, 12 are not and 1 is blocked. The final clean run and all checks pass with 0 errors, and the handover is in `executed/bai-2025/handover`. I committed nothing.

The main finding is that the electrode names stored with 15 recordings do not belong to their signals. This may explain much of the paper's microstate result.

## 1. Outcomes

t is SC (normal sleep) minus SD (sleep deprivation). "Seed" marks outcomes that change across the five seeds.

| Claim | Outcome | Main result |
|---|---|---|
| table1-participants | Reproduced | all five values hold |
| fig1a-kss-increase | Reproduced | 4.67 to 6.70, t = -5.72 |
| fig1b-rt-increase | Reproduced | 317.8 to 359.0 ms, t = -7.31 |
| table1-rt-variability-increase | Reproduced | 57.9 to 80.3 ms, t = -4.72 |
| table1-lapses-unchanged | Reproduced | p = 0.967 |
| fig1c-positive-affect-decrease | Reproduced | 27.96 to 23.19, p = 0.018, 37 pairs |
| fig1c-negative-affect-unchanged | Not reproduced | 17.05 to 19.59, p = 0.005, 37 pairs |
| methods-data-quality-equal | Blocked (`data_missing`) | needs the authors' cleaning record |
| methods-explained-variance | Not reproduced | 61.4 and 61.2% with four classes (paper 54.6 and 60.4%) |
| fig2a-canonical-topographies | Not reproduced | two maps share a best class in each condition |
| fig2b-duration-b-decrease | Not reproduced | t = 0.30 |
| fig2b-duration-c-increase | Reproduced (seed) | t = -2.42, p = 0.018 |
| fig2c-occurrence-c-increase | Not reproduced | t = 1.06 |
| fig2c-occurrence-a-decrease | Not reproduced (seed) | t = 1.93, p = 0.059 |
| fig2c-occurrence-b-decrease | Reproduced (seed) | t = 4.40 |
| occurrence-d-no-increase | Reproduced | t = 0.85 |
| results-coverage-a-decrease | Not reproduced (seed) | t = 1.25 |
| results-coverage-b-decrease | Reproduced (seed) | t = 4.07 |
| results-coverage-c-increase | Not reproduced | t = -1.86, p = 0.068 |
| fig3a-kss-occurrence-b | Not reproduced | r = -0.07 (paper -0.40) |
| fig3b-kss-occurrence-c-none | Reproduced | r = 0.27, p = 0.15 |
| fig3c-rt-duration-b | Not reproduced | r = -0.05 (paper -0.37) |
| fig3d-rt-duration-c-none | Reproduced (seed) | r = -0.26, p = 0.17 |
| kss-only-occurrence-b | Reproduced | smallest p of A, C and D is 0.15 |
| mood-change-no-correlation | Reproduced (seed) | smallest p of 24 is 0.079 |
| fig4a-pa-duration-b-sd | Not reproduced | r = 0.09 (paper 0.38) |
| fig4b-pa-duration-b-sc-none | Reproduced | r = -0.07 |
| results-pa-coverage-b-sd | Not reproduced | r = 0.18 (paper 0.32) |
| figs1-theta-cz-increase | Reproduced | 1.23 to 1.68 dB higher |
| figs2-theta-increase | Reproduced | t = -6.86 over participants, -33.34 over electrodes |

Several of the reproduced claims are absences of a correlation in about 30 participants, which is weak evidence. A failure to reproduce here may be a failure of this attempt, not of the paper.

## 2. Dataset, assumptions and questions

**Critical problems in the dataset**
- **Electrode names:** they are wrong in 15 of 142 recordings, 12 of them SC. `channels.tsv` is wrong for 29. Of the paper's eight microstate changes, this many are significant in each of the five seeds:
  - names as stored: 7, 8, 8, 8 and 2
  - names corrected: 3, 3, 3, 2 and 2

  This is consistent with the paper having used the stored names, but does not prove it.
- **Mood scores:** for sub-39 to sub-69, the PANAS scores after deprivation are overwritten by anxiety scores.
- **PVT scores:** 18 of 67 do not match the participant's own trial file, and 14 of those equal another participant's or session's file.

**Major problems in the dataset**
- Three signal files are cut short.
- PVT pairs, the SD diary ratings, the exclusion list and the cleaning record are missing.
- 31 participants were recorded in the afternoon or later, where the paper says 9:00 to 10:00.

**Privacy:** the `.set` headers keep original recording file names that can point to participants. You may want to tell the data owner privately before this finding is published.

**Assumptions**
- Automatic rules replace the manual cleaning, which keeps more data than the authors did.
- The band-pass filter comes before the ICA, and the 61 recorded electrodes are used.
- The six excluded participants are my choice, by amount of artifact.
- Clustering uses the MICROSTATELAB defaults and its Koenig2002 template.
- The grand mean maps are fitted to all recordings.

**Questions recorded for the paper's authors**
- Which electrode names were used?
- How were the data cleaned, and which six participants were excluded?
- What were the clustering, template and map settings?
- What does the FDR correction cover?
- What are the pairs behind t = -26.23?
- Were lapses left out of the reaction-time scores?
- What are the missing PANAS scores?

I asked no questions of a reader.

## 3. Protocol points

1. **Shared clustering, one seed per claim.** The protocol does not cover claims that rest on one random step. I used the seed of `fig2a-canonical-topographies` for all of them.
2. **Corrupt metadata with a plausible repair.** "Trust the data" does not say whether a repair may be the main reading. I corrected the names and showed the stored names as a variant.
3. **`assumed` covers methods only.** It does not fit choices about faulty data, so I recorded those as deviations.
4. **Claims that depend on a failed claim.** Only dependence on a blocked claim is covered. I tested them anyway.
5. **Many readings, few reproducing.** There is no rule for how a 48-reading tally should weigh on an outcome. I reported the tally and let the main reading decide.
6. **Exploratory results seen early.** The protocol does not say what to do when results are seen before the main reading is fixed. That happened here, and I say so in the notebook and record.
7. **Handover stripping.** The tool removes only cells that open with "**Result:". Other interpretive text reaches the verifier, so I gave my interpretation cell that opener.
8. **Text edits force a full re-run.** Fixing prose cost about 40 minutes each time. I batched the edits.
9. **Privacy findings.** No severity or private route exists for them. I rated this one `minor` and did not repeat any names.

## 4. Runtime and failures

- The notebook takes about 41 minutes, over the ten-minute aim but under the 60-minute limit. About 19 of those are streaming and cleaning.
- I ran it in full three times; the last two followed text and wording edits. The results were identical each time.
- A cache in my development script briefly gave wrong "names as stored" numbers. I found and fixed it before writing any conclusions, and the notebook never used it.
- The first draft of the attempt record did not parse as YAML. That is fixed.
- No claim was dropped for time.
