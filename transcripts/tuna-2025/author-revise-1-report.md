The round 1 revision of `tuna-2025-01` is finished, and no outcome changed: 23 reproduced, 10 partially reproduced, 7 not reproduced and 16 blocked. The full run passed (277 s) and `entry.py check` reports 0 errors. Result cells match the record's notes, and a script traced their decimal values to the executed outputs or the paper. Whole-number counts were not covered by that script. Nothing is committed.

**Outcome disagreement**
- `fig3ei-extinction-retrieval-same-size` stays blocked, although the verifier disagrees. The protocol blocks a claim that depends on a blocked one, and the paper's model needs six habituation rats where the deposit has three.
- The comparison that can be run supports the claim (p = 0.49 and 0.53). The disagreement is recorded.

**Corrected**
- **Unit z-scores:** the record said only one baseline reading came near the paper's counts. A second one, using all CS-free time, does too, and it agrees with most outcomes. Under it the class order in `fig4e` fails.
- **Methods:** the text now says where the unit z-score departs from the order in the Methods, and that the reading was chosen by its match to the paper's counts.
- **`fig4h`:** the block reason is now missing data plus too little power.

**Added**
- **Photometry lead (`fig3n`):** bouts at random times give leads of about 0.5 s, within tolerance in about three quarters of draws. The criterion is met, but this is not evidence of a real lead, and the text says so.
- **Shifted-bout controls (`fig6b`, `figs4b`):** these are now split by transition. For `figs4b`, the effect exceeds all shifts at initiation but not at termination.
- **Without the RErec group:** `fig4f` holds. `fig4g` gives p = 0.053 or 0.015, depending on the order of averaging.
- **Load cell:** the resting level is within 1.8% of zero in all 105 files. Subtracting it changes no outcome, though one `figs4a` termination variant rises to p = 0.068.
- **Smaller checks:** false response rates by firing rate, 300 ms smoothing, a pooled-error Tukey test, and a listing of the photometry labels. The listing shows no further freezing labels.
- **README:** a section on outcomes to read with care.

**Questions for a reader**
`questions/tuna-2025.yaml` has three:
- **`fig2mn-retrieval-low`:** which photometry baseline and measure the figures support. It would be reproduced with a 5 s baseline.
- **`fig2jk-stimulus-by-trials`:** the same question.
- **`fig3ei`:** whether it should stay blocked.

**Not done**
- The paper's Supplementary Data file was not used, because the publisher returned HTTP 503 for all four URLs I tried. The record says so.
- Claim statements, expected values and criteria are untouched. No new finding was added, and the existing ones keep their order and severity.
