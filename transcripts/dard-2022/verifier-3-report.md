# Round 3 verifier report: Dard et al. (2022), DANDI:000219

The claims file has 28 claims, and the attempt record (`dard-2022-02.yaml`) has 28 outcomes. Only one outcome has a `proposed` change: fig2s1a-dff-pmth-switch. Cell indices below start at 0 and refer to `reproduce_dard_2022_dff.ipynb`.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig2s1a-dff-pmth-switch | reproduced (assumed) | Yes | — | See below. |

## Reason

**The numbers come from the data.**
- Cell 8, the new cell, only re-reads two results from cell 7: `any_above` and `any_below` from `above_median` (defined in cell 4). Those come from `res_a`, the DF/F group PMTHs that cell 6 computes from the raw traces (reading b) under five seeds.
- Cell 8 prints that the criterion is met under all five seeds (+0 to +4000). Some bin of the group median in 0 to 2 s is above the surrogate median at each of P5 to P8. Some bin is below it at each of P10 to P12.
- The two robustness variants agree. Cell 8 prints "True / True" for both. The per-group lines in cell 7 back this up:
  - With low-F cells left out, the window minima are below the surrogate medians: P10 0.001 < 0.019, P11 −0.006 < 0.025, P12 0.021 < 0.031.
  - With z-scored DF/F, the same holds: P10 −0.037 < 0.220, P11 −0.114 < 0.227, P12 0.132 < 0.250.
- Every number in the proposal's reason matches the output of cell 8. At P10 the bins below start at 1.25 s, and at P12 at 1.67 s. At P11 every bin is below except the one at 0.24 s. P5 to P7 have early bins below (up to 0.36 s).

**The reading was not chosen to reach the result.**
- The bin-by-bin reading is the one fig2a-pmth-switch-at-p9 already uses for a reproduced outcome. Round 1 agreed with that outcome and round 2 did not dispute it.
- The change answers my round-2 objection that two sister claims were judged on opposite readings. It does not search for a favourable test. Under bin by bin, fig2a stays reproduced and fig2s1a becomes reproduced, so both claims now rest on one reading.
- The window-mean result is kept and shown in cell 7 and cell 9, so a reader can see what the other reading gives.

**The criterion is applied as written.**
- The fig2s1a criterion is "As fig2a" and judges significance "as the legend states". The Figure 2-figure supplement 1A legend marks with an asterisk the bins where "the median DF/F from the grouped sessions exceed the median DF/F from surrogate data".
- Neither the criterion nor the legend asks for a window mean. "Exceeds the surrogate median after onset (0 to 2 s) ... and falls below it for P10-12, each age group taken separately" is met by the letter.
- It is applied to reading (b), the only DF/F reading the files allow, with each age group taken separately.

**Caveat, which the record states and should keep.** Against a surrogate median, the bin-by-bin test says little about direction:
- Six of the seven groups in the criterion have bins on both sides of the line; only P8 does not.
- At P10 and P12, the window means are above the surrogate median and rise from the pre-onset level (+0.012 at each; cell 7). Only P11, a single session, is mostly below.
- Pooled P10-12 is above under the window mean (0.028 against 0.025).

So the outcome must stay marked `assumed: true`, with the window-mean result in the notes. Both cell 9 and the record's `proposed.reason` say this.

**On the claims file.** As in round 2, I do not count this as a misreading. The Figure 2-figure supplement 1A legend only defines an "exceed" test for DF/F. The claims file's "falls below it" for P10-12 is its own extension of that legend.
