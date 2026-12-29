The round-2 revision of `hahn-2022-01` is done. The entry's checks give 0 errors, and the notebook ran from a clean environment in 17 s. Nothing is committed.

## Outcomes
No outcome changed and none is proposed for change, so a third round is not needed. The verifier agreed with all 32: 15 reproduced, 3 partially reproduced and 14 blocked.

`fig3b-spindle-locked-amplitude` stays reproduced but is now marked `assumed: true`, as the verifier recommended. It holds only if the deposited traces come from electrode Cz. If they come from Fz, as the statistics file says, the claim is untested. The record, notebook and README say so.

## Added
- **Figure 3B test:** the notebook now prints the windows and p values of the authors' deposited test, which finding 1 had stated without showing. They are -1.426 to -0.802 s (p = 0.023) and 0.394 to 1.484 s (p = 0.001), matching the paper.
- **fig3b with 20,000 permutations:** two-sided p is 0.027 for the early cluster and 0.0002 for the late one.
- **Electrode evidence:** two figure legends that point to Cz as the paper's default are now cited.
- **Findings:** a new cell shows the row orders behind finding 5, and a new finding at the end asks the paper's authors which electrode Figure 3B shows.

## Corrected
- **Electrode wording:** the text no longer says flatly that the traces fit Cz. Three of four measures do; the fourth does not.
- **Participant matching:** the README no longer says every participant is found in each file, and names the two gaps.
- **Summary:** it now names the two exceptions to "to the printed digits". It also says that, read per tail with 20,000 permutations, `fig3e` would pass and `fig3s2fg` would fail.
- **Rounding:** the Figure 2A effect size is 0.225, not 0.224.
- **Round-1 record:** three small omissions from the verifier's reasons are filled in.

Round 2 is recorded for every claim. No finding is rated critical, so there were no critical ratings to review.

## Not done
- **Amendment entry in the claims file:** its `checks` list still has no entry for the `fig3s2a` amendment, because only a reader may edit that file.
- **New reader question:** none was added, since the verifier found no misreading that changes an outcome.
- **Coupling strength from EEG:** it still cannot be checked, because the deposit has no EEG recordings.
