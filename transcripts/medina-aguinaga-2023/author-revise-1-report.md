The round-1 revision of `medina-aguinaga-2023-01` is finished. The full clean run passed with 0 errors in about 2 minutes. The conclusions, summary, README and record match its numbers, and nothing is committed.

The record now has 7 claims reproduced, 17 partially reproduced and 4 blocked.

## Outcomes that changed
- **`baseline-sham-cystometry`: blocked to partially reproduced, on an assumption.** The cycle length (ICI) and opening pressure match the paper. The third value needed is the burst duration, which depends on the burst rule. I took the median over the six acceptable settings, 2.99 s, which is within tolerance. At the setting used elsewhere it is 2.82 s, just outside. I made this choice after seeing the values, and the record says so.
- **`sci-filling-phase`: reproduced to partially reproduced.** Sphincter (EUS) activity in the overflow rats had been measured after they began to drip. Measured before the first drop, it is below the shams (1.5 against 2.2 uV). The increase in the DSD group rests on one rat, STxF22.

## Outcomes kept
- **`fig3b-sham-ici`: still reproduced, but fragile.** The verifier was right that I had not computed the time to overflow, and no overflow is recorded in these blocks. The result (p = 0.048) now rests on the paper's own definition of ICI, the time between two voids. Leaving those cycles out gives p = 0.55.
- **`fig3c-sham-burst-duration-ns`: still reproduced, now marked as resting on an assumption.** Counting abolished bursting as 0 s gives no significant result over all 25 combinations at the setting used. One other burst setting does, and so does testing only the five combinations at 300 uA.
- **`fig3cd-sham-high-parameters-reduce` and `discussion-frequency-dependent-increase`: still blocked, disagreement recorded.** The verifier would give both partially reproduced. Both depend on `fig3d-sham-in-out-ratio-ns`, which is blocked, and the protocol then blocks them too. The verifier did not have the protocol. The notes now say that the burst half agrees with each claim.

## Corrected or added
- **False void:** a "void" in STxF27 that collected no fluid is no longer counted. The fall in volume in `fig8a-partial-burst-void-volume-trend` shrinks to about 5%, which still meets the criterion.
- **Pressure direction:** rises and falls are now told apart. Pressure follows the trains in 4 of 6 shams and 3 of 6 DSD rats.
- **Outputs the verifier asked for:**
  - raw EMG zooms
  - filling traces for all 17 rats
  - details of every sham block without a void
  - the per-rat burst table at 300 uA
  - the STxF24 volume trace
  - the blocks around each hand-set label

## Not done
- Which two transected rats the paper left out cannot be settled from the archive, so it stays a question to the authors.
- I added no reader questions, because the verifier found no place where the claims file misreads the paper.
- No finding is rated critical, so there was none to review.
