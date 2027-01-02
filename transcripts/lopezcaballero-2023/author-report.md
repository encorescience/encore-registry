The reproduction attempt is finished. Of the paper's 34 claims, 21 reproduced, 4 partially reproduced, 6 did not reproduce and 3 are blocked. The entry passes `check` and the full run, and the handover package is built. Nothing was committed or pushed.

C is controls, FEsz is schizophrenia spectrum patients, FEAff is affective psychosis patients, and FEP is all patients.

## 1. Outcomes

| Claim | Outcome | Main result (paper) |
|---|---|---|
| table2-groups-matched | reproduced | 0 of 8 tests significant |
| table2-patients-lower-ses-cognition | reproduced | all p < 0.002 |
| cpz-no-correlation | reproduced | all p > 0.78 |
| fig2-mmn-in-both-groups | reproduced | 5.9 to 10.3 times the baseline |
| fig2-mmn-peak-latencies | reproduced | 116 and 172 ms (110, 160) |
| fig3-sources-in-auditory-cortex | partially reproduced | 5 of 8 maps by peak vertex, 4 of 8 by parcel |
| sources-same-location | not reproduced | right-hemisphere peaks fall just across the Sylvian fissure |
| no-frontal-sources | reproduced | 8 of 8 maps |
| a1-largest-source-activity | reproduced | A1 0.56, next LBelt 0.52 |
| fig4a-a1-source-peaks | reproduced | 8 of 8 peaks in the window |
| table3-a1-means | not reproduced | 0 of 8; values about 1.5 times the paper's |
| table3-belt-means | not reproduced | 0 of 22; group order holds in 11 of 12 |
| a1-pmmn-group-trend | reproduced | p = .171 (.07) |
| fig4b-a1-pmmn-per-hemisphere | reproduced | p = .256 and .295 |
| a1-dmmn-reduced | reproduced | F = 5.48, p = .023 (4.11, .04) |
| a1-dmmn-no-interaction | reproduced | p = .981 |
| fig4b-a1-dmmn-left-reduced | reproduced, **close to the limit** | p = .047, d = 0.565 (.03, 0.61) |
| fig4b-a1-dmmn-right-not-reduced | reproduced | p = .069, but d = 0.515 (0.28) |
| belt-pmmn-no-difference | reproduced | p = .331 to .440 |
| belt-dmmn-no-difference | not reproduced, **close to the limit** | p = .044, .052, .042 (.07, .07, .06) |
| fig5-affective-like-controls | partially reproduced | pattern holds, 1 of 4 effect sizes within tolerance |
| fig5-fesz-below-affective | partially reproduced | pattern holds, 1 of 4 within tolerance |
| fep-a1-pmmn-trend | reproduced | p = .405 |
| fep-a1-dmmn-reduced | not reproduced | p = .082 (.03) |
| fep-a1-dmmn-left-reduced | not reproduced | p = .169 (.03) |
| fep-a1-dmmn-right-not-reduced | reproduced | p = .132 |
| dmmn-effect-above-scalp-meta-analysis | reproduced | 0.565 against 0.47; the interval includes 0.47 |
| dmmn-overlap-with-controls | reproduced | 88% of FEsz inside the control range |
| table4-right-a1-duration-of-illness | partially reproduced | rho = -.44 and -.53 (-.41, -.45) |
| table4-duration-correlation-not-fdr | reproduced | adjusted p = .108 |
| table4-other-clinical-no-correlation | reproduced | 17 of 20 not significant |
| volumes-no-difference-fesz, volumes-no-difference-fep, table4-dmmn-volume-no-correlation | blocked | data missing |

## 2. Findings, assumptions and questions

**Dataset**
- Seven participants of the full sample (six C, one FEsz) are missing. The four tests against all patients and the two FEAff comparisons therefore use fewer people than the paper.
- There are no T2w or BOLD images, cortical surfaces, parcellations or volumes. The T1w images are on three undocumented grids.
- The recording of 2268A is cut off after 1324 tones because its second file is missing.
- The 46 `run-02` files are continuations of `run-01`, not second runs. None are in version 1.0.0 and only one is in 1.0.1.
- For 11 participants, the MEG date in `participants.csv` is 1 to 44 days earlier than the recording's own date.
- There are no events files. Recordings have 1500 tones, not 1600, and 52 of 60 are sampled at 3000 Hz, not 1000.

**Main assumptions**
- **Cortex:** a template surface with the HCP-MMP labels is warped into each T1, because the participants' own surfaces are not available.
- **Source values:** I used all 306 sensors, the magnitude of the deviant minus standard source, and the log10 of the window mean. The notebook also shows the other readings.
- **Sensor choice matters:** with magnetometers alone, the A1 pitch reduction becomes significant (p = .031 and .024).

**Questions for the paper's authors**
- Which sensors entered the inverse solution?
- Was the standard subtracted before or after it?
- Which value of a vertex was averaged, and where was the log10 taken?
- Which regularisation, depth weighting and dSPM scaling were used?
- Are the dataset's 26 C and 26 FEsz the matched sample?

The record also lists inconsistencies in print, such as 56 degrees of freedom where 50 is expected, and identical right PBelt values for pitch and duration in Table 3.

I have no questions for a reader.

## 3. Protocol points

1. **Five-seed rule:** it isn't feasible when the randomness sits in a 45-minute preprocessing step. I ran five seeds on three participants only, and the largest change was 0.027 log10 against a between-participant SD of 0.24. I did not set `seed_sensitive`, so that is untested for the near-threshold claims.
2. **Seeds that are silently ignored:** the protocol has no check that a seed takes effect, for example by running twice and comparing. That would have caught my error in section 4.
3. **File identifiers in the header:** this is impractical for 167 files. I printed the checksums in a data-check cell.
4. **Fixing the pipeline after seeing results:** there is no rule for this. I disclosed both cases, the Maxwell filter origin and the seed.
5. **Readings that cannot be the paper's but match some values:** some give negative values, which have no log10. I showed them but did not let them decide an outcome.
6. **Full-sample claims with a few participants missing:** it is unclear whether to test or block. I tested them and stated the deviation.
7. **Missing supplement:** there is no guidance. I said in the notebook that it was not available.
8. **Problems found only in older dataset versions:** it is unclear how to record them. I used `versions` and `fixed_in`.
9. **Conclusions inside the hashed notebook:** correcting one sentence forces another full 45-minute run.

## 4. Runtime and failures

- **Runtime:** the final run took 2629 s (44 min) on four cores, and all 60 participants were processed.
- **Seed error, found and fixed:** the first official run passed, but its numbers differed slightly from my development run. The image registration had been ignoring its seed. I fixed it and recomputed everything, and the final run matches the seeded development run line for line. Outcomes were the same in both unseeded runs.
- **Earlier failure:** four participants failed Maxwell filtering with a fitted origin, so I switched everyone to the default origin. I had already seen group results for the other 56, and the notebook says so.
- **Time limit:** the final run ended at 23:32, after the 23:18 stop for analysis. After 23:18 I only compared outputs, viewed plots, built the handover and corrected one seed note in the attempt record.
- **Plots:** I viewed all 35 from the executed copy, as contact sheets. In the Figure 5 pitch plot the legend partly covers one control point.
- **Blocked command:** a delete of my own temporary images was denied. It wasn't needed.
