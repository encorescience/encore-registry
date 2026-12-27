**Verifier report, round 2: harris-2026-01**

Counts are from the files. The claims file has 36 claims and the attempt record has 36 outcomes: 17 reproduced, 9 partially reproduced, 7 not reproduced and 3 blocked (too_large). The README counts match.

### 1. Outcomes

I agree with 33 of the 36 outcomes. For three I agree only partly or disagree.

**I agree, with no comment, for:** session-selection (the per-area assumption is stated and reasonable), fig2ab, fig2-gamma, supp1, theta-negative-frequency-rare, fig3a, fig3b, fig3c, fig3e, fig3d-onset, fig3d-offset, all four fig3f/g claims, supp3, fig5b-width-hierarchy (not reproduced under the claim's seed; seed_sensitive is set), supp9, fig5c, and fig6ab, fig6c, fig6d, fig6eg.

**Agree, with conditions:**
- **fig2c, fig2e, fig2f, fig2h:** each outcome follows the reading under which the claim holds best, and that is stated. But the rule picks the knee fit for fig2c and the fixed fit for fig2e, fig2f and fig2h (cells 24, 29, 36, 39). No single fit reproduces Figure 2:
  - knee fit: partial, not reproduced, not reproduced, partial;
  - fixed fit: not reproduced, partial, reproduced, reproduced.

  The assumption is stated. Taking the best fit claim by claim is less reasonable than using one fit per figure, and it makes Figure 2 look better than either fit does. The record should say this.
- **fig4b, supp16:** blocked as too_large is now supported. It takes 44.1 min for 9 sessions (cell 15) against about 4.7 h for 58, with a 60 min limit.
- **supp13-15:** I now agree with blocked. Part 2 cannot be decided with 9 sessions, and the outcome depends on it.
- **fig4d:** not reproduced is acceptable. The assumed area order is reasonable: the implied positions rise in Siegle's order (cell 4). But a magnitude like −0.81 against −0.5 also depends on how distances are normalized in Eq. 15. The record's own finding says that normalization is open, and the `assumed` deviation names only the area order.
- **supp2 (reproduced, resting on the even orders):** using even orders is defensible, since odd Prony orders force a real component. But the reported values are from order 6, and its highest-area median of 5.49 Hz (VISrl) is outside the claims file's expected 6.5 ± 0.65; order 8 gives 5.45, also outside (cell 83). The criterion text tests only the range 3.6 to 7.15 Hz, so it leaves out a quantity the claims file itself lists. The notes should say so.
- **fig5b (reproduced, resting on an assumption):** agree. The widths and their SDs under the code's reading (494/105, 387/64, 500/95 µm) match the paper (457/102, 357/62, 476/102). That is strong evidence that this is how the paper computed them, and the notes say the match comes from empty time points.
- **fig5d (reproduced) and fig5e (partially reproduced):** both rest on choosing the reading that holds best (Natural_Images for fig5d; per-session over pooled for fig5e). Neither has `assumed: true`, and the summary table does not mark them. The Summary prose even says fig5d "is marked as resting on an assumption" (cell 127).

**Disagree:**
- **fig5a (reproduced):** under the code's reading the mean is 37.9 ms, but the SD is 39.2 ms against the paper's 5.5 (cell 99). For widths, the same computation reproduces the paper's SDs. With empty channels left out the mean is 22.9 ms with SD 1.2, so the match in the mean comes from the 1.7% of channel-trials set to 1000 ms. That does not show the paper's 40 ms came from this computation. Also, the Julia `component_lengths` behaviour was not run. I would record not reproduced, or at least state the SD mismatch. The `measured: 25.0` is reading (a), which contradicts the outcome; the same applies to fig5b's measured values.

### 2. Sentences the printed outputs do not support

- **Record, fig2-gamma notes:** "significant at q < 0.01 at 1 (q 0.010 to 0.027 at nine more)". Cell 32 shows 13 more depths with q between 0.0101 and 0.0265.
- **Cell 10:** "so 113 sessions (not 130) have six visual-area probes with LFP". The number 130 is printed nowhere.
- **Cell 41 (markdown):** "the per-trial reading was not run (about 50,000 fits per session)". This is stale: cell 43 runs it.
- **Record, supp1 notes and deviation:** "25 hit and 25 miss trials per session". Cell 43 prints (25, 23) as one of the extremes, so one session had 23 misses.
- **Record, fig4b notes:** "44.6 min for the 9 here". Cell 15 prints 44.1.
- **Record and cell 11:** "12 to 18 min per session". Cell 15 prints 12.2 to 15.7.
- **Cell 127 (Summary):** the claim that fig5d is "marked as resting on an assumption" is not true of the table or the record.
- **Record fig6c and cell 122 disagree with each other:** the record says supragranular units are "near the trough in all six", cell 122 says "in five areas". Both fit the ±90° rule; they should say the same thing.

Every other "**Result:**" sentence, the Summary, the README and the record notes match the printed numbers.

The record's verification block gives my round-1 reasons faithfully and in my own words. The fig4b and fig5a reasons fold in my problems 1 and 5, which is correct.

### 3. Round-1 points

**Resolved:**
- 2: 60 Hz excluded in cell 21; the question is filed.
- 3: per-trial supp1, on a subsample.
- 4: fig5e pooled, all four fig2e combinations, fig2-gamma under the other fits. Fig2-gamma part 4 is still knee only, which is minor.
- 6: the Laplacian depth is near-linear along probes (r 0.998, cell 13).
- 7: the mismatch is characterised (cell 14). It is 5.9% per session-area in the analysed sessions, so it has little effect on the conclusions.
- 8: the seed dependence is flagged.
- 9: supp2 and supp9 were run.
- 11 and 12: now stated.
- fig4d file order: printed, and plausible.
- Per-session extreme points: printed (cell 90).

**What remains that bears on a conclusion:**
- **Point 1, 9 of 58 sessions.** It leaves fig4b, supp16 and supp13-15 blocked. It probably explains the fig2-gamma part 4 near-misses (13 depths at q 0.010 to 0.027) and the individual p of fig5b-width-hierarchy.
- **Point 5, packets.** fig5a and fig5b now rest on an untested reading of Julia's `component_lengths`. For fig5a there is also the SD mismatch above.
- **New in this round:**
  - Fig. 2 claims each take whichever fit suits them, not one fit for the figure.
  - The supp2 highest-area value is outside its expected tolerance.
  - fig5d and fig5e lack `assumed: true`.
  - The fig4d magnitude depends on the open distance normalization.
  - supp9 maxima sit at the grid edges under heavy subsampling (the record says this).

### 4. Critical findings

No finding in the attempt record is rated `critical`.

One note on finding 12 (major, `metadata_error`, the CCF voxel against the structure label): I believe Allen assigned visual-area labels in this dataset from retinotopic (ISI) maps, not from CCF boundaries; I am going from memory and did not check this against a source. If so, the disagreement is expected by design, and `metadata_insufficient`, minor, would be the better rating.
