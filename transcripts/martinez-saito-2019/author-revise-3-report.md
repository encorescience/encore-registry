Round 3 is recorded: one outcome changed, and no proposals remain open. Both notebooks pass from a clean environment, and the entry check gives 0 errors. Nothing is committed.

## Outcome changed
- **`fig4b-pbv-ppc`:** changed from not reproduced to **reproduced**. The verifier agreed "by the letter of the criterion only", and `proposed` is removed.
- **How weak it is:** the result rests on one voxel (T 3.56, threshold 3.43), about 35 mm from the paper's peak and with the opposite sign to Table 2. The notebook, README and notes say that this is close to no evidence for the paper's finding.
- **Totals:** 20 reproduced, 5 partially reproduced, 6 not reproduced and 1 blocked.

## Proposals standing
None. This was the only proposal.

## Verifier's corrections, all made
- **Sign at the paper's peak:** T there is -0.73 for the preferred bid. The notebook now prints both signs.
- **Assumption:** the outcome is now marked `assumed: true`, because the voxel is lost without unwarping and so depends on the assumed readout time. This is the only other field I changed in the outcomes, apart from that claim's notes and deviations. The verifier asked for it, and the protocol requires it.
- **Model fit:** the text now says the outcome does not depend on the learning rate under rule M1, but does depend on the update rule, since M2 fails.
- **Event clock:** the README, notebook and finding 23 now say this claim would be not reproduced with the log's own times. Finding 23 had said that no outcome changes; its critical rating is unchanged.
- **Outcome wording:** it is updated everywhere it is stated, with the single voxel noted beside it.
- **Earlier T of 3.29:** my round 2 response no longer explains where it came from, since no output shows it.

The re-run gives the same results as the outputs the verifier read. The only differences are the new line for the sign, run times and memory, and rounding in the last digits.
