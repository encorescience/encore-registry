Round 2 is answered and no outcome changed: 45 claims are reproduced, 2 partially reproduced, 2 not reproduced and none blocked. The verifier agreed with all 49, and I proposed no changes, so no third round is needed. The final clean run passed in 33 minutes with 0 check errors.

## Corrected
- **Outcomes that change with the draw:** the list now follows one rule, the recorded outcome under the adopted choices, and has 13 entries instead of 16.
  - I removed `fig5b-single-more-reliable-than-dual`, `fig5b-highest-correlations-contra-earlier` and `fig8c-common-variance-both`.
  - The summary now separately names eight claims, those three and the five the verifier listed, where only a reading I did not adopt changes with the draw.
- **Split-halves rule:** the notebook, README and record now say it affects claims both ways, two against the paper and four in its favor.
- **Overstated sentences:** I fixed all seven the verifier listed:
  - the conclusions of `figs13-image-task-right-advantage`, `fig8c-common-share-larger-ipsi` and `table1-onsets-contra-before-ipsi`
  - finding 6
  - the reason given for the `figs13-image-task-right-advantage` assumption
  - the README's data checks and its running time, now about 35 to 70 minutes depending on the machine
- **"Stale" numbers:** these were not left over from an earlier version. The same code gives counts that differ by a few (at most 7) between machines, and this run gave the earlier numbers again. The text now rounds them, and the notebook header explains why.

## Added
- **Partial results:** the conclusions now mention those with the symmetric interval, and the early ipsilateral onsets in two draws of `figs14-right-handers-same`.
- **Finding 3:** its cell now prints the `sequencenumber` description and two mirrored pairs.
- **Quoted code:** the lines from the paper's code are now read from its repository at the pinned commit and printed, so they can be checked.
- **Round 2 record:** all 49 claims are entered under `verifications`. No finding is rated critical, so there was none to review.

## Not done
- **Figures 5D and 8C:** I did not compare them with the paper's images.
- **Reader questions:** none, as the verifier found no misreading that changes a test.
- **Running time elsewhere:** the copy the verifier read took 69 minutes. That is over the 60-minute target, though under the 80 allowed for re-runs.

Nothing is committed or pushed. `tools/runner/chain.sh` was already modified before I started, and I left it alone.
