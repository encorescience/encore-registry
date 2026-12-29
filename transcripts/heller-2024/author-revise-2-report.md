Round 2 is recorded and the entry re-run. No outcome changed, and one change is proposed for a third verification round. The run passes in about 7 minutes, `entry.py check` gives 0 errors, and every number printed in the previous run is unchanged. Nothing was committed.

## Outcomes
The counts stay at 18 reproduced, 3 partially reproduced, 9 not reproduced and 1 blocked. The verifier agreed with 30 of 31.

**Proposed change:** `fig3c-a1-distractor-smaller-than-target`, from partially reproduced to not reproduced. The verifier is right. Under the adopted z-scoring p = 0.0539, four of the five seeds fail, and the criterion has no partial outcome.

## Corrected
- **Pupil correction finding:** it said no Figure 3 outcome depends on the code leaving catch responses uncorrected. One does: the z-scored p for the claim above is 0.0483 with the code's choice.
- **Summary:** it overstated what the code's choices reproduce in the dPEG simulations. Two of those claims hold under every seed only when the code's choices are combined with z-scoring, which the code does not do.
- **Null model caveat for `fig5cd-dpeg-gain-sufficient`:** it now covers spike counts too, where the null model itself passes the first condition.
- **Duplicate units (critical, the verifier agreed):** the rating is kept. The statement now says one unit's spikes are contained in another's, and that four of the five A1 pairs are in the 481.
- **Minor points:** all the minor points and omissions in the report are corrected.

## Added
- **Without the duplicate units:** all the runs the verifier listed as missing. None changes an outcome.
- **Pupil shift:** the assumption that the trace is already shifted by 0.75 s is now a deviation on every claim that uses it. The authors' code applies no shift, and a further shift moves the pupil results away from the paper's.
- **69 against 64 pairs in Figure 5B:** `fig5b.py` takes only pairs that list the catch first, so it leaves out five.

## Not done
- The further pupil shift was not run for the Figure 5 claims or for `fig3s2-larger-gain-without-pupil-correction`; their deviations say so.
- The agreement to 1e-8 across processors, cited in a round 1 response, is still a check made outside the notebook.
- No question went to a reader, because the verifier found no misreading that affects an outcome.
