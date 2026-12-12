Round 3 verifier report: Aksenov et al. 2026 on DANDI:001689 (attempt aksenov-2026-01)

The claims file has 19 claims and the attempt record has 19 outcomes. One outcome carries a `proposed` change: lfp-delta-exceeds-chance. I reviewed only that one.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| lfp-delta-exceeds-chance | reproduced (from not_reproduced) | Yes | — | Under L-b all three criterion values are within tolerance. The recorded count is 16 against 16 ± 1.6, the surrogate mean is 5.47 against 5.95 ± 2.46, and the MAP is 0.1272 against 0.1384 ± 0.0572. The binomial p is 4.1e-5, below 0.05/7 (lfp cell 17; claim output in lfp cell 20). No other band has p below 0.05/7 under either penalty after re-pairing; the lowest is theta at 0.051 (lfp cell 17). So "Delta is the only band above chance" holds as well. |

**Do the numbers come from the data?** Yes.
- `recorded(po2=SU_PO2)` in lfp cell 17 is the same function and the same seeds as the deposited run (cell 6). The only change is the PO2 series: single-unit file k, samples 2 to 1192, replaces the PO2 stored in LFP file k.
- The delta surrogate experiments were re-run on the re-paired series: 100 × 43, seed unchanged.
- The thresholds in `check` (cell 13) match the claims file: count within 1.6, mean within 2.46, MAP within 2.46/43.
- I recomputed the tolerance flags from the printed values and they agree.

**Was the re-pairing chosen to get the result?** I judge not.
- The fact behind it comes from the data and is exact. The PO2 in LFP file k is the PO2 of single-unit file m(k), one-to-one, with r from 0.99984 to 1.0 (reproduce cell 5; finding 1).
- Once that is known, there are two ways the files can fit together. Either a whole LFP file belongs to single-unit recording m(k), which the deposited run already tests (lfp cell 6). Or the bands belong to single-unit recording k, which the variant tests.
- I named this check in round 2, before it was run.
- Evidence beyond the delta result:
  - With the re-pairing, theta comes back to exactly the paper's 8, and gamma 3 to 8 or 4 against 7.
  - Experiments now come out significant in up to 4 bands, closer to the pattern in the paper's run log (lfp cells 10 and 17).
  - Experiment 1, where m(1) = 1, is the same under both pairings.
  - The surrogate side, which treats each series on its own, does not change: delta mean 5.48 against 5.5.
- The fit with the paper's run log is incomplete. That run has one experiment significant in 6 bands; the re-paired series reach at most 4 (lfp cell 18), and alpha stays at 4 against 7.
- My own quick check, which is not in the notebook: if the log's file indices are read as experiment number minus 1, the paper's 16 delta experiments share 11 with the re-paired L-b set. Random 16-of-43 sets would share about 6. Read as experiment numbers directly, they share 8. This points the same way but does not settle it.

**Is the criterion applied as written?**
- The delta criterion lists L-a and L-b but does not say "under one reading". The record's reason, "the criterion names both penalties", reads it as either reading sufficing. That matches the "under one reading" convention of the other criteria and the criterion's reference back to su-bonferroni-experiments, which uses that convention.
- Under L-a the count is 18, outside the tolerance. If L-a governed alone, the outcome would be partially_reproduced.

**Seeds.** Under the four extra seeds the re-paired delta counts are:
- L-a: 17, 19, 18, 17
- L-b: 19, 17, 17, 18

Every seed has a count within tolerance under one penalty. p stays at or below 9.5e-6 throughout (lfp cell 17), so the outcome does not depend on the seed. One limitation: the extra seeds use the claim seed's surrogate MAP and were not re-run under the re-pairing. That is disclosed under deviations. The deposited extra-seed delta MAPs (0.108 to 0.130, lfp cell 20) all sit within the MAP tolerance.

**Remaining caveats, none of which changes the outcome:**
- The result depends on re-pairing the deposited files, an inference from the data that the depositors do not document. It should be reported as such; the record's finding 11, rated critical, and the deviation entry do this.
- The surrogate experiments for the other six bands were not re-run under the re-pairing. This does not touch the delta outcome.

I found nothing in the claims file entry for this claim that misreads the paper.
