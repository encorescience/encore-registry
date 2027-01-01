The attempt on Aerts 2018 is finished: of 31 claims, 28 are reproduced (8 of them on an assumption), 3 are not, and none is blocked. Both notebooks pass `entry.py all`, the record is valid against its schema, and the handover is written. I have not verified my own work, and nothing is committed.

## 1. Outcome per claim

"Assumed" means the outcome rests on a choice the paper leaves open. "Seed" means it changes under some of the five seeds.

| Claim | Outcome | Key number (paper) |
|---|---|---|
| link-participants | Reproduced | 25 patients and 11 controls, all match Table 1 |
| model-fit-mean | Reproduced | 0.264 (0.33 ± 0.09) |
| model-fit-tracks-sc-fc | Reproduced, seed | r 0.815 (0.68, interval 0.45 to 0.82) |
| model-fit-no-group-difference | Reproduced | p 0.56 |
| model-fit-no-lesion-size-effect | Reproduced | p 0.87 |
| fig2-optimization-improves-fit | Reproduced | F 66.6 |
| fig2-individual-beats-average-parameters | **Not reproduced**, assumed, seed | gains 0.156 and 0.153 (0.063 and 0.066); same direction, larger |
| fig2-average-sc-as-good | Reproduced | p 0.74 |
| fig3a-j-tumor-more-variable | Reproduced, assumed | p 0.0008 |
| fig3a-j-tumor-mean-trend | **Not reproduced**, assumed, seed | p 0.041, significant where the paper has a trend |
| fig3b-j-nontumor-no-difference | Reproduced | p 0.40 |
| region-strength-size-correlation | Reproduced | r 0.80 (0.80) |
| tumor-regions-larger | Reproduced | p 6e-06 |
| tumor-regions-similar-connections | Reproduced, assumed | p 0.053; other readings 0.042 and 0.010 |
| fig3c-corrected-j-tumor-lower | Reproduced, assumed | p 0.001 |
| fig3c-corrected-j-tumor-more-variable | Reproduced | p 0.011 |
| fig3d-corrected-j-nontumor-higher | Reproduced, assumed | p 0.007 |
| fig3e-g-no-difference | Reproduced | p 0.45 |
| fig4a-cognition-no-difference | Reproduced | the paper's F values |
| fig4b-participation-coefficient-higher-glioma | Reproduced | p 0.035, Tukey 0.030 |
| fig4b-efficiency-modularity-no-difference | Reproduced | p 0.62 and 0.32 |
| fig5-g-global-efficiency | Reproduced, assumed, seed | r -0.63 (-0.67) |
| fig5-j-nontumor-global-efficiency | **Not reproduced** | r -0.23, p 0.13 (-0.45) |
| j-tumor-not-related-to-efficiency | Reproduced | p 0.99 |
| no-modularity-participation-association | Reproduced | smallest p 0.20 |
| fig6-reaction-time-j-tumor | Reproduced, assumed | t -5.19 |
| fig6-sustained-attention-j-tumor | Reproduced, assumed | p 0.049; very fragile |
| fig6-j-nontumor-no-cognition | Reproduced, assumed | p 0.11 and 0.17 |
| no-working-memory-association | Reproduced | smallest p 0.13 |
| tr-simulated-fc-similar | Reproduced | r 0.972 (0.97) |
| modular-decomposition-stable | Reproduced | 95.8% (90.25 ± 7.47) |

**Cautions on these results:**
- **Working point:** 32 of 36 subjects have their optimal G in the top tenth of the range. The authors' program probably worked at a different point.
- **Figures 3C and 3D:** the group differences depend on the paper's size correction having no intercept. With one, they disappear (p 0.20 and 0.97).
- **Sustained attention:** none of the 11 other definitions of a tumor region reproduces this claim.

## 2. Dataset, assumptions and questions

**Dataset (snapshot 5.0.1), major findings:**
- In `tumor_masks`, 20 of 25 folders hold another patient's mask. The file names are right, so I used those.
- In `mriqc`, all 32 folders hold another subject's report.
- Tract lengths are empty for 35 of 36 subjects, and CON01's file does not hold lengths.
- The parcellations, tumor region lists, diffusion normalization factors and motion estimates are not deposited.

**Minor findings:**
- The masks are interpolated, with no stated threshold.
- The TVB variables are not described.
- PAT26 has a region with no links.
- Slice order differs from the paper, and CON09 has 46 slices.
- PAT29 has a likely decimal error in `participants.tsv`.

**Main assumptions:**
- Local inhibition is tuned to a mean rate of 3.06 Hz in every region.
- Tumor regions of glioma patients come from an atlas moved into each patient's scan, with masks cut at 0.5.
- "Average parameters" means one G and one J for all subjects.
- Tumor and other regions are pooled over patients.

**Questions for the paper's authors:**
- How was J_i tuned, and what does the 10000 in `TVBii_run.sh` mean? The answer decides three claims.
- Which regions counted as tumor in each patient?
- Was J in Figure 2A one number, one per region, or retuned for each matrix?
- Which regions entered the size and connection tests?

The record also notes that the linked C code sets J_NMDA to 0. It also notes that the Results and Discussion disagree on the direction of the reaction-time link.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Seeds for shared simulations.** Seeds are per claim, but one set of simulations serves 23 claims. I used the seed of `model-fit-mean` for all of them.
2. **Cost of five seeds.** It does not say what to do when five full runs exceed the time limit. I ran the seeds on a coarser G grid (0.12 in place of 0.015), so they are not exact repeats of the main run.
3. **Meaning of `assumed`.** It does not say whether a stand-in for missing data counts. I set it only where another reading or definition changes the outcome.
4. **Claims of absence.** The rule for several readings is said not to apply, but it does not cover an open method upstream, such as the simulator. I ran all readings and marked the outcome as assumed where they differ.
5. **Severity of misfiled data.** "Filed under the wrong subject" is an example of critical, but critical also requires that nothing in the files shows it. The file names do show it, so I rated these major.
6. **README and the run hash.** The README is part of the hash, so editing it forces a full rerun. The protocol does not warn of this. I wrote it before the final run.
7. **Changing a method after seeing results.** There is no rule for this; see the tuner under section 4. I disclosed it in the record for the two claims whose outcome changed.

## 4. Runtime and failures

- **Runtime:** the main notebook takes 28 minutes and the seeds notebook 45. The final run gave the same numbers as the full draft run before it.
- **Tuner replaced:** my first tuning code missed its target rate at high G in about half of the subjects. I replaced it because of the rates, but I had already seen its outcomes. The change moved `fig3a-j-tumor-mean-trend` from reproduced to not reproduced, and `fig5-g-global-efficiency` from partially reproduced to reproduced.
- **Remaining limits:** at the highest G, 90% of regions are within 0.3 Hz of the target. The alternative tuning rule does not converge above G of about 1.8.
- **Untracked `scripts`:** `git status` shows this item in the repository root. I did not create it and left it alone. It looks like a sandbox placeholder and should not be committed.
