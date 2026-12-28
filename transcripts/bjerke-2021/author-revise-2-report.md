The round-2 revision of `bjerke-2021-01` is done. The entry was re-run and passes with 0 errors, and nothing is committed.

## Outcomes
No outcome changed and none is proposed: 46 reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. The verifier agreed with all 57. No finding is rated `critical`, so round 2 has no `findings` entries.

Three more outcomes are now marked as resting on an assumption, because each depends on which open reading is taken:
- `fig5d-parahippocampal-order-retained`
- `figs2-intrarater-reliability`, which also had no deviation recorded and now has one
- `figs3-interrater-reliability`

I did not mark `fig7-pv-lower-than-kim`, which the verifier also listed. All 18 combinations give the same outcome, and the notebook now prints that.

## Corrected
- **Rat presubiculum:** its decrease is not "about as large" as the postrhinal one. With all four rats at every level it is 1.16 times against 1.94. This is fixed in the conclusion, the notes and the authors' question on Figure 6.
- **Agreement with Kim et al.:** it also holds within most groups, not mostly between them.
- **Mouse postrhinal cortex:** the statement that one level decides the test now applies only to corrected counts matched by section number. My round-1 reply on VISpor is corrected too.
- **Signed differences from Kim et al.:** these are no longer presented as contradicting the paper.
- **Smaller points:** I corrected the intrarater wording, the 1 of 5 mice count, the README caveat on the parahippocampal order, and the README and notebook statements on what was checked.

## Added
- **Literature comparison:** it now has the two variants the record had claimed, plus single mice. All give the same outcome.
- **Per-animal results:** added for the four claims the verifier listed and for `fig5d-parahippocampal-density-difference`.
- **Raw-report check:** the notebook now prints its coverage, 70,446 of 70,982 cells. The formulas of the 533 neighbour averages were checked separately.
- **Sources and searches:** there is a check of the supplement for manual counts, a search of Kim et al. for a postrhinal region (none found), and the source texts behind the calbindin finding.
- **Reader question:** `questions/bjerke-2021.yaml` now asks about the wording of `fig7-pv-lower-than-kim`.

## Not done
- The rat volumes were not checked against an outside source.
- The gradients were not compared with Figure 6, nor the section counts with Figure S1, because those values are not printed as numbers.
- `fig6-mouse-por-increase` stays at low confidence until the authors say how sections were matched between mice.
