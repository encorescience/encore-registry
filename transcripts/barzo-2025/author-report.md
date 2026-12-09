I finished steps 1 to 5 and ran the handover (step 6). Lock, check and the clean-environment run all passed with 0 errors, and the notebook runs in 13 min. Nothing is committed. Of the 37 claims, 26 were tested and 11 are blocked because their data are not in the dandiset.

**1. Outcomes** (DANDI:001281, pinned at 0.251110.1752, the only published version)

| Claim | Outcome |
|---|---|
| table1-sample-sizes, fig2-subthreshold-kruskal, resting-vm-shift-before-40, fig2b-input-resistance, fig2d-sag-ratio, aging-rin-tau-increase, figs2-2-infant-first-year, fig3-suprathreshold-kruskal, fig3a-rheobase, fig3b-ap-half-width, fig3c-ap-upstroke, fig3d-ap-amplitude, fig3f-umap-infant-separate | reproduced (13) |
| burst-firing-fraction | reproduced, resting on an assumption |
| fig1b-cohort, fig1s1-patient-metadata, fig2a-resting-vm-infant, fig2c-tau, fig4d-adaptation, pathology-control-passive, sex-control-active | partially reproduced (7) |
| sag-increase-with-age | partially reproduced, resting on an assumption |
| fig4b-fi-slope-no-difference (p=0.013 and 2e-6, paper 0.055), fig4c-first-ap-latency (late childhood mean is above infant), pathology-control-active, sex-control-passive | not reproduced (4) |
| fig1e-soma-depth, depth-control, the 4 morphology claims, the 5 spine claims | blocked, data_missing (11) |

**2. What was found about the dataset**
- The 457 files are the 457 analysed recordings. Cells per age group match Table 1 exactly; patients number 98 where the paper says 99.
- The dandiset does not hold series resistance, the break-in resting potential or holding current, soma depth, the reconstructions, or the spine labels (major finding). Without series resistance the paper's 331-cell set cannot be formed, so the action potential claims were tested on all 457 cells and recorded as a deviation.
- Smaller problems:
  - Every voltage series says conversion 1e-12 with unit volts, but the values are already in volts.
  - Two region names are misspelt.
  - 61 cells use 10 pA steps, one starts at -300 pA, and five have 1000 ms steps; the Methods mention none of these.
- Checks that passed: no recording is deposited twice, and every voltage sweep lines up in time with its current step.

**Assumptions**
- sag-increase-with-age: the paper's sag readings give different outcomes. I adopted (peak minus steady state) over the steady-state deflection, because it matches the paper's wording and Table 1's scale.
- burst-firing-fraction: the paper defines no burst, so I used the claims file's readings. Both give about 10% (13.1% and 8.3%).

**Questions for the paper's authors** (one `methods_unavailable` finding in the record): the sag formula, how tau was measured, the input resistance window, how the AP threshold was detected, which steps enter the F-I fit, the adaptation formula, the burst definition, whether Dunn p-values were adjusted, and whether series resistance could be deposited.

**Questions to a reader:** none.

**3. Where the protocol was unclear or missing something**
1. The `measured` field cannot hold a value for an expected value that cannot be tested (table1-sample-sizes, 10 of 19). I left `measured` out and put the numbers in the notes.
2. "Run every reading" is not practical for the control claims, which cover 11 features each with 2 or 3 readings. I ran two coherent sets (all first readings, all second readings) and recorded that as a deviation.
3. The clock check in step 2 is written for spikes and trial tables. For patch-clamp sweeps I checked that the voltage deflects right after the stimulus onset and not before it.
4. When the cell-selection rule can't be applied (O10, no series resistance), the protocol doesn't say whether to block or test on a substitute set. I tested on all 457 cells as a deviation, not as an assumption.
5. Nothing says how to keep one open detail consistent across claims when one criterion accepts "any reading" and another must adopt one. I adopted the sag reading for sag-increase-with-age and reused it in the UMAP; fig2d-sag-ratio was judged under any reading, as its criterion says.
6. "Record the first reading the criterion lists" doesn't cover readings that are listed only in the claims-file header (O1 to O10). I used the first header reading.

**4. Runtime and failures:** the run took about 1 h 45 min (16:51 to 18:36 UTC). One early full extraction failed on 2 files because of a bug in my AP-threshold code; I fixed it before any final run. Nothing failed after that.
