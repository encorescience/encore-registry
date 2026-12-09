The entry is finished and handed over for verification. Both notebooks pass `tools/entry.py all` with 0 errors (main notebook 18.7 min, seeds notebook 27.8 min), and the record is `attempts/heiser-2025-01.yaml`. The verifier package is in `executed/heiser-2025/handover/`. Nothing is committed.

## 1. Outcomes (45 claims: 16 tested, 29 blocked)

| Claim | Outcome |
|---|---|
| fig1e-expert-licking | reproduced (88.8% of licks in reward zones; all 20 mice above 60%) |
| fig1g-performance-neural-correlations | partially reproduced (place cell ratio and stability correlate with performance; firing rate cannot be computed, no spike data) |
| figs2-no-licking-speed-change | reproduced, rests on an assumption about which speed measure Fig S2D uses |
| fig3a-outcome-groups | reproduced (the 75% rule gives all 20 mice their Table S2 group) |
| fig3a-performance-time-course | reproduced |
| fig3d-decoder-healthy-above-chance | partially reproduced (Recovery accuracy misses Bonferroni, corrected p = 0.091) |
| fig3de-decoder-early-loss | partially reproduced (comparisons hold, 5 of 6 values outside tolerance) |
| fig3de-decoder-recovery-late | partially reproduced |
| fig5b-mean-correlation-unchanged | reproduced |
| fig5c-synchronous-pairs-place-cells | partially reproduced |
| fig5d-synchronous-place-cell-pairs | not reproduced; changes with the seed (seed +1000 gives partially reproduced) |
| figs5b-noncoding-synchronous-pairs | partially reproduced (all 4 values within tolerance, p = 0.070 and 0.057) |
| fig5e-spatial-synchrony-decline | reproduced |
| fig5g-sham-reward-zones | reproduced (under reading c) |
| fig5g-recovery-close-fields | partially reproduced |
| figs5a-distance-synchrony | reproduced (r = -0.035, one session per mouse) |
| 18 claims on tracked cells (Figs 1J–L, 2, S3, 3B, 3F, 4, S4C, S6) | blocked: metadata_insufficient |
| 11 claims on histology, sensorimotor tests and sex (Figs 1F, S1, S2A–C, S8) | blocked: data_missing |

## 2. Dataset, assumptions and questions

**Version:** I pinned 0.240829.1458. The paper cites it, and it is the only published version.

**Findings about the dataset:**
- **No cross-session cell matches (major).** This blocks the 18 tracked-cell claims.
- **No raw movie and no CASCADE spike probabilities (major).** TwoPhotonSeries is empty, although the paper says raw data are on DANDI.
- **Wrong position scale in 18 sessions (major).** Mice 63, 89 and 95 store position from 0 to 1.7 m, with reward zones scaled by 170/400, and nothing in the files says so. I rescaled these to the 4 m corridor, as the paper's code bins in VR units.
- **One unusable session (major).** Mouse 115, day 12, has every timestamp NaN; it is excluded.
- **No group or sham/injection label in any file (major).** Sham mice also carry "Days after microsphere injection". I took the groups from the paper's Table S2, and fig3a-outcome-groups confirms them from the files' own performance values.
- **Last session missing for 9 mice (minor).** All other per-session ROI counts match Table S2 exactly.
- **Mouse 121 is in the dandiset but not in the paper (minor).**
- **Histology and sensorimotor data are not in the dandiset (minor).** The paper says these are in its source data.
- **Checks that passed:**
  - Frame times lie on the behaviour clock.
  - Decoding position works with the true alignment and collapses when shifted by half a trial.
  - Sex matches Table S2.
  - The phases in the files match the days after injection.

**Assumption:** for Fig S2D I used the code's mean running speed (samples at or above 5 cm/s). The mean over all speed samples instead gives a significant pre-surgery difference, so that outcome is marked as resting on the assumption.

**Questions for the paper's authors** (recorded as methods_unavailable findings):
- Which comparisons formed the Tukey family in Prism?
- Which speed measure does Fig S2D show?
- How were place fields classed as "close" to a reward zone in Fig 5F–G?
- How was the Recovery mouse excluded from Figs 3D–F chosen? By my test every mouse is above chance.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **The paper's own Table S2 as labels.** The rules for outside data (with_labels, link claims) do not say whether a paper's own supplementary table counts. I treated it as the paper, listed it under `inputs`, and let fig3a-outcome-groups serve as the check. I wrote no link claim.
2. **One random step shared by several claims.** The place-cell shuffles feed 6 claims, but the seed rule is per claim. I used the seed of the first claim that uses place cells, combined with the session index.
3. **Cost of the five-seed rule.** Five seeds made the shuffle step too slow for one notebook. I put the four extra seeds in a second notebook; the protocol says nothing about splitting.
4. **Results that fit none of the criterion's cases.** For figs5b (values hold, tests fail) and fig3d (no partial clause), I recorded partially_reproduced and explained it in the notes.
5. **Absence claim with its own reading rule.** The protocol says absence is judged on the paper's test alone, but the figs2 criterion names two corrections and its own rule for when they disagree. I followed the criterion and marked the outcome as resting on an assumption.
6. **Replacing Prism's statistics.** Prism's repeated-measures ANOVA with GG and its mixed-effects model have no Python equivalent; I used a linear mixed model with Tukey and Bonferroni comparisons. I recorded this as a deviation, not an assumption; the protocol does not say which it should be. Some fig5g fits did not converge; the notebook flags each one.
7. **Testing on a subset.** The protocol says to block as too_large when the data do not fit the time limit. For figs5a I tested one session per mouse and recorded it as a deviation; the protocol neither allows nor forbids this.
8. **Severity of data the paper never promised on DANDI.** The protocol gives no rule for histology the paper places in its source data. I rated it minor.
9. **Multi-part claims.** figs8 has testable and untestable parts; I blocked the whole claim.

## 4. Runtime and failures

The run took about 3 h 15 min (11:11 to about 14:25 UTC), most of it two clean runs of about 48 min each and two scratch passes of 14 min.

Problems along the way, all fixed:
- Resolving S3 URLs with a HEAD request returned 403; I switched to the asset's contentUrl.
- The time-course model hit a singular matrix; a cell-means model fixed it.
- The NaN-timestamp session is excluded, with the error printed in the notebook.

My recomputation of the lick spatial information from the licks does not match the files' stored values (r = 0.44). The notebook reports it but does not use it; the stored values are the ones the paper used.

The repository root has sandbox mount files (`.bashrc`, `scripts`, and others) that I did not create and left alone.
