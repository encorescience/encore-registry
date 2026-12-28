# Verification report, round 2: Pagan et al. 2025 on DANDI:001550 v0.261214.1353

I did not download the dandiset or re-run the notebook. `docs/protocol.md` and `questions/pagan-2025.yaml` were not in my materials, so I could not check what the record says about either.

Checks marked **[my check]** ran the notebook's helper functions on the paper's GitHub files at the pinned commit. Cells are given by id, with the list index in brackets: cell-53 [70].

## 1. Outcomes and assumptions

The claims file has 23 claims and the record has 23 outcomes: 17 reproduced, 3 partially reproduced, 2 not reproduced, 1 blocked. **I agree with all 23.**

| Claim | Agree | Remark |
|---|---|---|
| session-link, subjects, trials-per-session, blocks-per-session, session-duration, block-min-30, fig1c-20-rats, fig1c-context-selection, ed1e, ed2g, units-per-rat, fig3h | yes | Outputs meet the criteria as stated. |
| fig4-converging, fig4-loc-frq-uncorrelated | yes | Hold under every seed and penalty shown. |
| ed4-bilateral-fof-impairs | yes, partial | All 42,596 epochs are on at 25 mW (cell-44 [57]). |
| neural-link | yes, not reproduced | This is a failure of the criterion's rule, and it is now reported that way. |
| choice-axes-parallel | yes, not reproduced | 4.73° against 1.6°. |
| fig3a-trained-rnn-svm | yes, blocked | `not_runnable` is reasonable given the timing. |

**Outcomes marked `assumed: true` (five).** Each assumption is stated.

- **ed3g-halfsplit, fig5d-behaviour-neural (penalty form): reasonable.** With the paper's own trials and penalty 200, the kernels match the saved ones to within 4e-6 in all 24 rats **[my check]**. Fig5d is also correctly marked `seed_sensitive`.
- **fig1e-choice-axis (percentages are of the choice kernels): reasonable, low confidence.** The Results name TDR for the 81.3%. By that wording only the first value matches, and the record says so.
- **fig1f-irrelevant-encoded (held-out slope test): reasonable.** The outcome leans on P100.
- **fig5c-engineered-rnn (base network, features, trial number): reasonable, but one choice is not stated.** The behavioural penalty is chosen from 0.02, 0.2, 2, 20 and 200 (`neural_models.py:319`), not from the 20, 200 and 2000 used elsewhere. The frequency result depends on it: r = 0.061 as run and -0.276 at penalty 200.

**Claims file.** I found no misreading that changes an outcome.
- The contiguous-run rule in neural-link has no source in the paper, as already recorded.
- The header's 16,115 sessions belongs to the earlier version.
- The file does not mention that the paper's tables limit relative weights to between 0 and 1 (see 2.1).

## 2. Sentences the outputs do not support

**2.1 Bears on a conclusion**

1. **Record, fig5d notes:** "so the difference from the paper's -0.73 is not in the behaviour."
   - The outputs do not show this, and my check contradicts it. The Methods' thresholds, penalty 200 and the paper's own session selection give **r = -0.732, p = 0.0029**, against -0.748 in cell-53 [70] **[my check]**.
   - The whole difference is one P059 session, 170331a (213 trials). Adding it to the paper's trials gives -0.750.
   - That session passes only because its location weight is 1.112 here and 1.000 in the paper's table. No published weight lies outside 0 to 1, and 927 values are exactly 1, so the tables appear to be clipped. The notebook prints both weights (cell-16 [16]) but does not give this reason.

2. **cell-54 [71]:** "only a weight of 10 meets the criterion (p = 0.0095)." The record says the same.
   - This is true of the output, but it depends on that same session. Without it, a ridge weight of 10 gives r = -0.623, p = 0.017, and a weight of 1 gives -0.621 **[my check]**.
   - This also explains why my round-1 value was about -0.62.

3. **Summary, cell-66 [88]:** fig5d and ed3g "would be partially reproduced with the plain ridge." The README and finding 16 say the same.
   - This holds under the claim's seed only.
   - For fig5d, seed + 4000 gives p = 0.116, which the criterion calls **not reproduced**. cell-54 gives the p value without saying so.
   - For ed3g, seed + 2000 and fixed weights of 100 and 1000 give **reproduced** (cell-42 [54]). The conclusion covers the seed but not the fixed weights.

4. **Record, fig5c notes:** "the anti-correlation holds for both features from two of three base networks."
   - This holds only with the chosen penalty. At penalty 200, model 249 gives r = +0.271 for location (cell-61 [82]).
   - Over the second half of the stimulus, location in model 249 (p = 0.19) and frequency in model 70 (p = 0.1) are not significant.
   - No text says that frequency in the main network is significantly **positive** under seed + 1000 (r = 0.421, p = 0.02).

5. **cell-60 [80] and record, fig1f, on the test without P100.** The sentences are correct but leave something out. Location when relevant is not significant under any seed (p = 0.078 to 0.49, once with a negative slope), and frequency when relevant fails under two of five (cell-59 [79]).

**2.2 Does not bear on a conclusion**

6. **cell-27 [32] and record:** "99.998% of blocks." cell-26 [31] prints 1.0000, so the figure is not shown.
7. **cell-43 [55]:** saved weights matched "to within 0.004, printed above". The record's fig4 notes say "0.006 or better".
   - cell-36 [46] prints at most 0.003, so the texts disagree.
   - The same cell gives the largest weight as 0.006, which makes a difference of 0.003 look like half a weight. The large differences are in the **intercepts**, or come from the extra P187 and P189 sessions **[my check]**. Printing kernels and intercepts separately would fix this.
8. **Record, fig3a notes and response:** a step takes "about 40 ms". cell-63 [85] prints 46 ms. "About two weeks" is printed as 16 days.
9. **README:** "3 to 8 to stream the files" and "5 to 6 to simulate the networks". This run took 525 s (8.8 min, cell-01 [1]) and 526 s (8.8 min, cell-61 [82]).
10. **cell-06 [6]:** "in one session of each rat the side port entered after the stimulus is the recorded choice." For P167 the agreement is 0.992 (cell-05 [5]).
11. **Record, fig5c notes:** "With penalty 200 … and over the second half of the stimulus -0.879 and -0.115." The second-half values use the chosen penalty, not 200. The wording suggests otherwise.
12. **Record, fig5d notes:** the 0 to 0.65 s window comes from the settings of the per-context kernels. The notebook says that `combined_kernels.mat`, the file used here, holds no settings. The record leaves this out.

All other sentences I checked agree with the outputs.

**My round-1 reasons.** They are given faithfully, mostly in my words, and all 23 are present. Three omissions matter:
- **neural-link:** my finding that centre-poke times link 97.7% of cells, or 100% with TaskSwitch4repeat.
- **fig5d:** that frequency alone falls to about -0.2 to -0.28 with plain ridge, and that penalty 200 gives -0.73. The second bears directly on item 1.
- **fig1f:** that three of the four FOF-only tests stay at p < 0.0001.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 plain ridge | Resolved: shown for both claims, and the assumption is marked. Wording remains (items 2 and 3). |
| B2 fold seed | Resolved |
| B3 matching rule | Resolved |
| B4 FOF only, P100, P055 | Resolved, apart from the omission in item 5 |
| B5 TDR attribution | Resolved: quoted, and a cleaner test was added |
| B6 smoothed index | Resolved |
| B7 pooling, fixed point | Resolved. My pooled r = -0.55 came from the earlier fixed point, and I accept the correction. |
| B8 smaller sample of networks | Resolved by timing a full training step |
| B9 ridge grid | Resolved |
| B10 laser power | Resolved |
| B11 negative neural indices | Resolved |
| B12 dependence within a rat | Resolved: whole-rat permutation gives p = 0.0079 |
| B13 session count | Resolved |
| C1, C3, C6 | Resolved. C6 is confirmed from code and the per-context settings only. |
| C2 three optogenetic rats, C4 per-rat angles | Open: the information is only in figure images |
| C5 test of angles against 0 | Open, excluded by the criterion |

**What remains that bears on a conclusion:**
1. Correct the fig5d sentence on the source of the difference, and report the effect of P059 170331a (items 1 and 2).
2. State that the plain-ridge outcomes vary by seed, including one "not reproduced" (item 3).
3. State the penalty grid of the simulated networks and how the fig5c result depends on it (item 4 and section 1).
4. State the full result without P100 (item 5).

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** The record has 18 findings. Six carry a severity (two major, four minor), and none gives `versions` or `fixed_in`. I would not raise any to critical.

| No. | Finding | Rating | Shown in its cell |
|---|---|---|---|
| 1 | No electrophysiology | major, agree | yes, cell-07 [7] |
| 2 | P189 birth date | major, agree: it changes age analyses, but 429 days at first training stands out | yes, cell-08 [8] |
| 3 | Ages outside 6 to 24 months | minor, agree | yes, cell-09 [9] |
| 4 | Session start times | minor, agree: the overlaps are evident from the values | yes, cell-10 [10] |
| 5 | Stop time of 0 | minor, agree | yes, cell-11 [11] |
| 6 | Four optogenetic rats | minor, agree | yes, cell-44 [57] |

The data checks in cell-04 [4] and cell-05 [5] show no session deposited twice and no clock mismatch that would call for a critical finding.

Two findings without a severity have a problem with their cell:
- **Finding 9** (sign of the slope index in Fig. 5b) names no cell. The paper's text supports it.
- **Finding 10** (penalty form) names cell-38 [48], which shows neither the match to the saved kernels (cell-36 [46]) nor r = 0.687 (cell-42 [54]) nor r = -0.606 (cell-53 [70]).
