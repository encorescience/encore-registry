# Round 3 verifier report: timme-2016-criticality-01

I count proposals from the attempt record (`timme-2016-criticality-01.yaml`). Only one claim has a `proposed` field: fig8-exponents-match-literature. Its current outcome is blocked (other).

| claim id | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| fig8-exponents-match-literature | reproduced | yes | — | See below. |

## Reason for fig8-exponents-match-literature

**The means come from the data.** The full-system and sub-sampled means are computed over all 435 recordings in culture_criticality.ipynb cell 15:
- tau: 2.491 full, 2.106 sub-sampled
- alpha: 2.928 full, 2.730 sub-sampled
- 1/σνz (size given duration): 1.411 full, 1.360 sub-sampled

These are the same values I verified for fig8-subsampling-exponents in round 1. Cell 20 takes them straight from the `fig8` table and compares them with the reference values listed in cell 19. Nothing is re-entered by hand.

**The reference values were not picked to get this result.** Cell 18 sets the main reading before the analysis:
- Mazzoni et al. (2007), hippocampal networks, definition 1 (tau 1.55, alpha 2.1). That paper says it used definition 1 for its later analysis.
- Friedman et al. (2012), main text (tau 1.6, alpha 1.7, 1/σνz 1.3).

The rebinning reading (each sub-sample rebinned to its own ISI) is the main reading from round 1.

The result does not depend on these choices. Cell 20 gives the same answer for:
- every other definition and preparation in Mazzoni et al.,
- the Friedman et al. Figure 2 sample,
- the full-system-bin rebinning.

In every row the sub-sampled mean is closer. The reason is that all cited values lie below the midpoint between the two means: 2.30 for tau, and 2.83 (own bin) or 2.64 (fixed bin) for alpha. So the sub-sampled mean wins for any plausible reference value.

I did not re-read Mazzoni et al. or Friedman et al. to check the quoted numbers. Because of the margin above, a small transcription error could not change the outcome.

**The criterion is applied as written.** The claims file asks whether, for tau and alpha, the sub-sampled mean is closer (by absolute difference) than the full-system mean to the values of most of the cited papers that report the exponent. Cell 20 shows this for 2 of 2 readable papers, for both tau and alpha. Pasquale et al. (2008) could not be read (cell 18):
- If it reports the exponent, 2 of 3 is still most.
- If it does not, the count is 2 of 2.

So the unread paper cannot change the outcome, and leaving it out is properly a deviation, not a block. 1/σνz is reported as the criterion requires (1.411 and 1.360 against Friedman's 1.3; cell 20).

The record and cell 21 also say that both means remain 0.51 to 1.03 above the cited values. That is accurate. It does not affect the outcome, because the criterion asks only which mean is closer, not whether either agrees in absolute terms.

**Possible misreading of the paper:** none found for this claim.
