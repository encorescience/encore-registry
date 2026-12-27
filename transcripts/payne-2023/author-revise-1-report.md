The round 1 revision of `payne-2023-01` is done. One outcome changed, so the count is now 12 reproduced, 5 partially reproduced and 19 not reproduced. The entry passes its checks and a clean run (427 s), nothing is committed, and the claims file is untouched.

## Outcome changed
**`fig5c-pelvic-cut-example` goes from not reproduced to reproduced.** This was the verifier's only disagreement, and it was right:
- **Why:** the Methods describe the surgical block only as a crush, so rat 215 is eligible. It meets the criterion in 176 of 192 readings.
- **Assumption:** counting a crush as a cut is recorded as an assumption.
- **Caveat:** the notes say the fall can't be put down to the crush. It was already there with saline on the nerve, and those voids do not differ from the post-crush ones (P = 0.539).

## Corrected
- **Control-peak rule:** the rule that a rat needs a peak in its saline control is now declared as my assumption, with results shown with and without it. Without it, four outcomes would change:
  - `accessory-cut-abolishes`, `table3-capsaicin-increase` and `table3-pelvic-reduction` would be partially reproduced.
  - `pelvic-block-lidocaine-ttx` would be reproduced.
- **Percent change:** it now follows the criterion's formula. No percentage is reported where the control is below zero.
- **Response counts:** these now look for a peak anywhere in Table III's lag range. The capsaicin and PGE2 controls still have none.
- **Mirrored lags:** these are now a separate variant. All the passing readings for the capsaicin and PGE2 examples had come from them.
- **Threshold model:** two failed fits are now left out.
- **Header:** the false statement about file hashes is gone.

## Added
- **Figure 2:** a noise test for the peaks. The four peaks hold only when the EMG is about as large as the neural signals.
- **C-fiber peaks:** chance rates, which show the recurrence rule is met by chance.
- **Pressure correlations:** every combination of three-void runs. Under the adopted reading, over 99% still give the partial outcome for the saline and capsaicin-unaffected claims.
- **Figure 4:** a table of whether one rat meets all four claims, and results on marked voids only.
- **Other outputs:** F tests, signed means for each rat, and the Igor call to `Magic`.
- **Two findings:** a flow-rate mismatch for rat 026, and the paper's inconsistent cut/crush wording and fiber velocity ranges.

## Not done
- **Threshold model:** the paper's exact Greenhouse-Geisser model isn't fitted, because only 2 of 12 rats have all six thresholds. F tests bracket it instead.
- **Threshold-pressure rule:** I kept it for voids without a mark, since the paper gives none.
- **Figure 4 claims:** these are still judged one by one, as the claims file leaves the rat open for each.
- **Reader questions:** none filed, because the verifier found no misreading that changes an outcome.
- **The paper's rats:** which ones it used can't be settled from the archive or the paper.
- **Repository unit tests:** not run, because `pytest` isn't installed here.
