# Verifier report, round 2: bullock-2026-01 (figshare 32209947 v1)

The claims file has 52 claims and the attempt record has 52 outcomes with matching ids: 9 reproduced, 5 partially reproduced, 10 not reproduced and 28 blocked (27 data_missing, 1 other). The Summary (cell 90) and README give the same counts. Cell numbers count from 0 and include markdown cells. I did not download the data or re-run the notebook. `docs/protocol.md` was not among my materials, so I take its rules as the record and the task quote them.

## 1. Outcomes and assumptions

I agree with all 52 outcomes. One of them, `fig2c-su-inc-dec-counts`, rests on an assumption that is not fully stated.

**Tested claims, no assumption flagged**

| Claim | Outcome | Basis |
|---|---|---|
| participant-target-link | reproduced, agree | All LFP counts match (cell 12). |
| fig1d-lombard-intensity | reproduced, agree | p = 0.0138, n = 3 (cell 15). |
| fig1e-lombard-every-participant | reproduced, agree | 3 of 3 participants and 4 of 4 runs (cell 18). |
| figs1-f0-increase | reproduced, agree | p = 0.0179 (cell 21). |
| epoch-durations | reproduced, agree | All three are within tolerance (cell 24). Speech is one unbroken mark per trial (cell 3). |
| fig1f-warping-aligns-intensity | reproduced, agree | Steeper in every line of cell 27. |
| fig2b-lfp-positive-only | reproduced, agree | 0 DEC sites under every reading and seed (cell 33). |
| fig2d-lfp-speech-activation | partial, agree | Reading (b): PREP p = 0.61, middle 0.017, last 0.030 (cell 39). |
| fig2d-stimulus-no-lfp-response | not reproduced, agree | STN runs of 5 to 10 bins under every reading (cell 42). Weak evidence, and now worded so. |
| fig3a-gp-inverted-u | not reproduced, agree | The order is middle, soft, loud in all eight lines (cell 60). |
| fig3e-lfp-proportions | not reproduced, agree | 50/0% (a) and 70/0% (b) at the claim's seed (cell 30). `seed_sensitive` is right. |
| fig4-first-component-condition-independent | partial, agree | The ranking holds; 61.7% and 57.7% (cell 63). |
| fig4a-lfp-component-time-course | partial, agree | Parts 1 and 4 hold in every line (cell 69). |
| fig4-noise-component-variance | not reproduced, agree | Units are lower in every line (cell 72). |
| fig4-noise-component-stable | not reproduced, agree | 68 and 60 of 100 bins (cell 75). |
| fig4-su-noise-decoding | not reproduced, agree | 52.5% (cell 78). |
| fig4c-lfp-noise-decoding-weak | partial, agree | 69 bins above 50%, 6 significant (cell 81). |
| fig4e-lfp-encoding-independent | reproduced, agree | p = 0.073, and at least 0.0047 in every variant (cell 84). It does not show independence, and the notebook says so. |

**Tested claims with `assumed: true`**

| Claim | Outcome | Assumption |
|---|---|---|
| fig2d-stn-gp-divergence | reproduced, agree; low weight | Model (b) and s2. Stated and reasonable, because no other combination leaves two GP sites (cell 45). |
| fig2d-lfp-peak-times | not reproduced, agree | Model (b) and s2. Stated in the record. The outcome is the same for all three sample sizes (cell 48). |
| fig2d-gp-lfp-peaks-later | partial, agree | Model (b), s2 and group-size draws. Stated and reasonable. 20 draws would give "reproduced" (cell 51). |
| fig2c-su-stimulus-modulation | not reproduced, agree | s1 over s2. Stated and reasonable. I said partial in round 1, but the criterion names no partial outcome, and neither unit passes the surrogate test (p = 0.07 to 0.27, cell 54). |
| fig4-secondary-components | not reproduced, agree | 2000 repetitions instead of A06's 100. Stated and reasonable: all five seeds then agree (cell 63). |
| fig2c-su-inc-dec-counts | not reproduced, agree with a reservation | **Incompletely stated**, see below. |

**fig2c-su-inc-dec-counts.**
- The record states the choice of s1 over s2. It does not state the choice of the t-test (a) over the bootstrap (b).
- That choice also decides the outcome. With the Methods' drift removal, the bootstrap with one mean per trial gives 2 INC and 1 DEC at all five seeds, which is partial (cell 57).
- The bootstrap is the test the paper's Results name for this very count ("sliding-window bootstrapped mean differences").
- Rejecting it is defensible. It types 42–70% of surrogates as responding, and the calibrated count is 1 INC and 1 DEC.
- It should be listed as an assumption with that reason.

**Blocked claims.** I agree with all 28.
- For `noise-coding-more-common-in-units`, `figs9-su-noise-both-signs` and `fig3f-su-anticorrelated`, the block rests on the dependency on `fig3f-su-proportions`.
- `fig3f-su-anticorrelated` also has a partial outcome on direction alone, which 4 units can reach. In cell 88 the one NOISE unit (unit3217) is not SPEECH-modulated under either reading, so the direction holds. Neither the notes nor cell 89 say this, although the notes for `noise-coding-more-common-in-units` make the equivalent disclosure.

**Claims file.** Every quote is verbatim in the paper text. I found no misreading that changes a test.

## 2. Sentences checked against the outputs

The numbers in the conclusions, Summary, README and notes match the outputs, except for these.

**Bears on how a conclusion reads**

1. Cell 0: "s2, the reading of A04v5, is used, and the claim's result says what that costs." This is true only of cell 46. The results in cells 49 and 52 mention neither s2 nor its 41% false alarm rate. The record does.
2. Cell 79: "little more than the 2.5 and 5 that chance gives". The counts are 5 and 11 at the claim's seed, about twice chance, and up to 8 and 18 at seed +2000 (cell 78). The outcome is unaffected.
3. Cell 31: "With A04v5's own settings reading (b) gives 90% and 20%." The numbers are right, but both kinds occur with SPEECH the more common, which the criterion calls partial. Cell 31 and the record say this for seed +2000 but not for this variant.
4. Record, `fig4-su-noise-decoding`, deviations: "The paper's lambda values and the code's drift removal are shown as variants." Cell 78 shows only the drift variant. No decoding was run at the paper's lambda.

**Minor**

5. Cell 43: "It rests on 2 to 5 sites of two participants" (also in the record's notes). The two s1 sites are both DM1033 (cell 33), so that reading rests on one participant.
6. Cell 34: "The most negative coefficient of any task-active site, significant or not, is -0.026". Cell 33 computes this for model (b), s2, seed +0 only. DM1037 Lp, active under model (a), is not covered. The record repeats it.
7. Cell 80: "more than 80 times in units" holds for the Methods' drift removal only. With the code's it is 2.9 (cell 75).
8. Cell 90 and finding 1: "It has no … raw LFP or audio." Cell 6 lists `audio_p`, `audio_s`, `audioAEC_p` and similar columns. They are undescribed 100 Hz series, not usable audio, but the text should say they exist. `lombard-spl-increase` stays blocked.
9. Cell 79: "decoding generally improves with more units" and cell 64: "higher percentages are expected" are arguments, not results shown here.

The README has no unsupported sentence.

**My round-1 reasons.** They are stated faithfully, close to verbatim, with B and C points attached to the right claims. Two gaps:
- The `reviewed` text says I found no misreading that changes a test. It omits the three criteria I said leave room for dispute: `fig2d-gp-lfp-peaks-later`, `fig2c-su-stimulus-modulation` and `fig4-secondary-components`.
- `noise-coding-more-common-in-units` is marked `agrees: true`. The reason correctly keeps my objection that it is testable by its own criterion.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, s2 not calibrated | Resolved. Autocorrelation and false alarm rates are printed (cell 36), and s1 is adopted where it gives a result. |
| B2, 20 draws from 2–3 sites | Resolved. Group-size draws are used, and 20 is a variant. |
| B3, weak stimulus rule | Resolved. A sign-flip check was added (6% with 5 sites, 36% with 2), and the result is worded as weak. |
| B4, unstable lambda | Resolved. All five seeds give 0.215 with 2000 repetitions. The error curve is still flat, and cell 64 says so. |
| B5, uneven blocking rule | Mostly resolved. Two claims are now tested, and the third is blocked by dependency with the reason given. `fig3f-su-anticorrelated` remains (section 1). |
| B6, DM1037's clock | Resolved for the LFP timing claims. The clock itself is still unconfirmed. The caveat is in the record for `fig2c-su-stimulus-modulation` but not in cell 55. It is missing from both cell 58 and the record for `fig2c-su-inc-dec-counts`, where one of the two responding units is DM1037's. |
| B7, dependent sites | Resolved (cell 40). |
| B8, Source Data files | Resolved (cell 86). |
| B9, small items | Resolved. |
| C, outputs requested | All supplied: gap start, speech marks, unit weights, NOISE plot and bootstrap typing. |

**What remains that bears on a conclusion**
- State the choice of (a) over (b) as an assumption for `fig2c-su-inc-dec-counts`.
- Say in cells 49 and 52 that s2 is used and what it costs.
- Say in cell 31 that the A04v5 variant would be partial.
- Correct the lambda deviation for `fig4-su-noise-decoding`, or run that variant.
- Add the DM1037 caveat to the two unit claims.

## 4. Findings rated critical

No finding is rated `critical`, and I would not raise any to it. None gives `versions` or `fixed_in`.

| No. | Finding | Rating | Shown by its cell? |
|---|---|---|---|
| 1 | 3 of 23 participants | major, agree | Mostly (cell 6). The archive description is printed in cell 10, not in the cell named. |
| 2 | Empty DM1015 units | major, agree | Yes (cell 8). The 31 trials come from cell 12. "Appear to belong to run 3" is suitably hedged. |
| 3 | No region given | major, agree | Yes (cell 7). |
| 4 | time_t0 offset of 25–45 ms | minor, agree | Yes (cell 9). The annotation column makes it evident. |
| 5 | No descriptions, overlapping windows | minor, agree | Yes (cell 10). |

Findings 6 to 10 concern the paper or its code and carry no severity. The numbers from the data in 6, 7, 8 and 10 match cells 30, 33, 36, 51 and 54. The contents of the authors' scripts, including all of finding 9's code side, are not in my materials, so I could not check them.

DM1037's missing alignment (cell 4) would be critical if its neural clock were shown to be wrong. The outputs show only that it could not be confirmed, so a caveat is the right treatment.
