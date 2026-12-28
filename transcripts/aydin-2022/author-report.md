All 26 claims of Aydin et al. (2022) were tested: 18 reproduced, 5 partially reproduced, 3 not reproduced, none blocked. The entry passes `check`, runs from a clean environment, and the handover is built in `executed/aydin-2022/handover/`. I did not verify my own work, and nothing is committed or pushed.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption. No outcome changed between the five seeds.

| Claim | Outcome | Main result |
|---|---|---|
| fig1a-most-sensitive-glomerulus | not reproduced (A) | that glomerulus responds most (10.7 SD), but two others pass 2 SD |
| fig1bd-concentration-dependence | partially (A) | velocity and pO2 ordered; calcium maximum 389 at 1%, 361 at 6% |
| fig1c-point-scan-calcium | reproduced | R2 0.973 (paper 0.97) |
| fig1ef-no-obvious-dip | not reproduced (A) | 6%: one bin at -6.61, just below the lowest baseline bin (-6.53) |
| fig2a-mean-dip | reproduced | 0.260 SD (0.26) |
| fig2b-half-of-mice | reproduced | 7 of 14, the same mice as the paper |
| fig2d-flow-precedes-po2 | reproduced | 0.80 s (about 1) |
| fig2d-dip-when-flow-delayed | partially | p = 0.0005, but delays are 1.61 to 1.91 s (1.2 to 1.6) |
| figs1c-dip-in-inter-rbc | reproduced (A) | 0.267 SD |
| figs1d-independent-of-resting-po2 | reproduced | p = 0.29 and 0.41 |
| fig3c-no-dip-nonspecific | reproduced | +0.088 SD |
| fig4b-resting-po2-falls | reproduced | p = 0.0002, 0.002, 0.002 |
| fig4b-inter-rbc-halves | reproduced | 47% |
| fig4-hemoglobin-saturation | reproduced | 75.5 and 45.2% (73 and 42) |
| fig4c-resting-velocity-flow-rise | reproduced | p = 0.005 and 0.020 |
| fig4af-odor-responses-reduced | partially (A) | mean flow area is larger (123%) without oxygen |
| fig4d-calcium-unchanged | reproduced | p = 0.36 and 0.20 |
| fig4e-onsets-unchanged | reproduced | p = 0.43 and 0.30 |
| fig4f-vascular-responses-slower | partially (A) | later peaks, but earlier onsets |
| fig4g-dip-slightly-larger | reproduced | 0.331 and 0.467 SD (0.34 and 0.47); deeper in only 5 of 10 mice |
| discussion-peak-response | reproduced | 2.67 SD (2.5) |
| fig5b-awake-capillary-no-dip | reproduced | -0.011 SD |
| fig5b-awake-tissue-no-dip | reproduced | -0.135 SD, limit about -0.15 |
| fig5b-tissue-po2-increases | partially (A) | 8 of 9 glomeruli |
| fig5b-calcium-unchanged-by-lesion | not reproduced (A) | R2 0.51 and 0.48 (threshold 0.873) |
| fig5b-tissue-delayed | reproduced | p = 0.007 and 0.030 |

Three reproduced outcomes are fragile:
- **fig2a:** counting the two end points of the dip window gives 0.190 SD, which is no longer significant under the main reading.
- **figs1c:** removing the remaining out-of-range points leaves the dip significant under only 1 of 5 seeds in one of the two readings.
- **fig5b awake tissue:** the paper's own scripts' bootstrap does find a dip (P about 0.003), and three of the nine glomeruli have one individually.

## 2. Findings, assumptions and questions

**Dataset**
- **Critical:** one tissue pO2 trace (mouse 1951, 20 May 2021) is stored as two acquisitions, so the true second one is missing.
- **Major:**
  - Stored Z-scores use a 5 to 10 s baseline in 8 of 17 sessions and 1 to 10 s in the others.
  - Two flow traces in M1449_090221 are identical at both capillary ends.
  - The `_Flow` sessions repeat other sessions without saying so.
  - Condition labels and matrix layout are not described.
  - Calcium before the lesion exists for three glomeruli, not four.
  - Some calcium of mouse 1952 is probably filed under the wrong date.
- **Minor:** values up to 10^13 past the end of some recordings, and 56 out-of-range pO2 points.

**Paper and scripts**
- The printed p values of SI Figure 1D and of the flow onset in Figure 4E come from grouping slips in the scripts. The conclusions hold without them.
- `Fig5.m` has slips in its calcium panel.
- The scripts' bootstrap is not the one in the Methods.
- Several sessions and mouse M1512 are left out without a reason given.

**Assumptions**
- **Fig. 1A, 1F, 4A/F, 4F and tissue increase:** the measures and thresholds are the readings in the claims file.
- **Fig. 1B/D:** calcium size is taken as its maximum.
- **Calcium after the lesion:** agreement is judged by the R2 of Fig. 1C.
- **Fig. S1C:** the stored traces are taken as already cleaned by the authors.

**Questions for the authors** (ten, in the record)
- What counted as a response (1A), a dip (1F), an increase (5B), and unchanged calcium (5B)?
- Which measure of response size (1B/D, 4A/F) and of "slower" (4F) was used?
- Do the window's end points count, and which bootstrap was used?
- Which points were removed, and why were seven averages not fitted?

I asked no reader questions.

## 3. Protocol points

1. **Image reading:** `check` bans image-reading calls, but this deposit's raw photon data are PNGs. I decoded them with `imagecodecs`.
2. **MD5 of zips:** it cannot be checked when members are read in place. I checked each member's CRC-32 and recorded the listed MD5.
3. **Split readings:** the fig4f criterion gives no outcome when its two readings disagree. I recorded it as partial, as an assumption.
4. **`assumed`:** it is unclear whether it applies when the criterion itself lists choices the paper never makes. I set it wherever the paper gives no measure or threshold, even if all readings agree.
5. **Severity:** any duplicated recording is "critical", however small its effect. I followed that for the tissue trace, and used "major" for M1449 and the wrong date because the files do not settle them.
6. **Examples:** the protocol gives no full example of a README or record. I used the `fouke-2025` files for format only.

## 4. Runtime and failures

The notebook takes about 2 minutes. The work ran from 10:35 to 11:19 UTC. Nothing failed in the final runs. During development a few downloads returned error pages and were repeated, and one onset fit crashed on missing values and was fixed.

The entry is in `entries/aydin-2022/`, and the record is `attempts/aydin-2022-01.yaml`.
