The round 1 revision of `sandler-2017-01` is done. `entry.py all` passed with 0 errors and the notebook runs in about 15 s. I then corrected one sentence in the record, and `entry.py check` passed again. Nothing is committed.

## Outcomes
No outcome changed. The verifier's outcome matched mine on all 31 claims: 4 reproduced, 3 partially reproduced and 24 blocked. The round is recorded under `verifications`, with its reasons and my responses for each claim.

## Added or corrected, by point in the report
1. **Feedback theta reduction (fig3b):** the conclusion now says the outcome depends on how the spectrum is computed, and could go either way.
   - The notebook now tries every transform length from 75 to 256 points. The match with the paper's 20.8% is a grid effect: every matching length has only one frequency in the theta band.
   - No matching length can show both the 3.5 Hz and the 8 to 9 Hz features the paper reads from its spectra. This gives a reason to reject 128 points as well as 75.
2. **"Mean removed" peaks (fig3ab):** I confirmed they are artefacts, since decays with no oscillation give nearly the same peaks. The text now says they are not evidence. It also says the amplitude spectrum is my addition, not a reading from the claims file.
3. **Third feedforward mode (fig4a):** both readings of "negative at its start" are printed, and the notebook says which one is used. The strict reading would give partially reproduced.
4. **Mode strengths (figs6, feedforward):** I added the control against THC test for all six modes. The first and third feedforward modes do not differ (P = 0.55 and 0.61). The claim stays blocked because it needs behaviour.
5. **Modes from THC filters alone:** no change was needed, as the verifier found this correctly reported.
6. **Theta wording:** the text now says that theta support is mostly for 4 to 9 Hz, and that the mode peaks are only local.
7. **First feedforward mode:** it is now plotted the right way up.
8. **Independence of filters:** neighbouring feedforward filters in the file are more alike than chance, so the filters are not independent.
   - If nearby columns are allowed to be related, the feedback excitatory index P rises from 0.043 to between 0.065 and 0.24. The feedback theta P (4 to 7 Hz) rises from 0.022 to between 0.041 and 0.16.
   - This is a check outside the paper's method, so it decides no outcome.

I also updated two findings with the new numbers and corrected a sentence about where the paper's P < .001 holds. The entry check had rejected how `filters.py` wrote the `/tmp/dryad` path. I rewrote it the way other Dryad entries do; it is the same documented folder.

## Not done
- **Paper's figures:** they were not supplied, so spectra and mode signs could not be compared with them.
- **Reader questions:** I added none, as the verifier found no misreading that changes a tested claim.
- **Critical findings:** none are rated critical, so there are none for round 2 to review.
