Round 2 is recorded and no outcome changed. The verifier agreed with all 22 outcomes: 20 reproduced, 1 partially reproduced (`fig2b-group-hyperparameters`) and 1 not reproduced (`fig5-gain-isc-correlate`). Nothing is under `proposed`, so no third round is needed.

The clean run of `entry.py all` passed in 33 minutes, and `entry.py check` gives 0 errors. The printed outputs back every number in the conclusions and outcome notes.

**Corrected**
- **Spatial patterns (`figs2-patterns-similar`):**
  - The text no longer says each component's best match has its own rank. That holds only for the one-to-one assignment.
  - It now says component 2 is the weak point: for all participants it correlates more with component 1 of the left group (0.82) than with that group's component 2 (0.70).
  - Component 2 is now placed at the upper back of the right ear, as the verifier found.
- **README:**
  - The alignment check is described as holding for the group, with 14 of 36 participants not passing individually.
  - The two stored envelopes "agree" with the audio, with differences up to 0.0006.
  - The runtime now reads "under an hour". `entry.yaml` gives 48 minutes, from the earlier, slower run.
- **Attempt record:** the round-1 cell numbers are marked as belonging to that notebook. The verifier's omitted remark on Figure 5 is added, quoted from its round-1 report.

**Added**
- The pattern cell now prints the best matches without the one-to-one restriction, and the five strongest electrodes of each map with their positions. The mismatch also appears from the other side: component 1 of the left group correlates more with component 2 of all participants (0.82) than with their component 1 (0.76).

**Not done, and why**
- **Comparison with the MATLAB code:** the artifact correction still has no printed comparison, because Octave is not in the entry's locked environment. The notebook now says that no output shows it.
- **Delay question:** whether the archived markers already include the 54 and 70 ms correction is still an assumption. `fig2b-group-hyperparameters` and `results-gain-entropy-none-within` depend on it, and only the paper's authors can settle it. The question is in the findings.
- **Reader questions and critical findings:** there are none. The verifier found no misreading in the claims file, no finding is rated `critical`, and it would raise none.

Nothing is committed.
