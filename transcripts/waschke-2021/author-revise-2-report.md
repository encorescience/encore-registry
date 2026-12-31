Round 2 is answered and recorded. **No outcome changed**, and I propose no change: 24 reproduced, 6 partially reproduced, 5 not reproduced, 4 blocked. The full re-run passed, `tools/entry.py check` gives 0 errors, and nothing is committed.

## Corrected
- **"The difference comes from the EEG side"**: removed from `fig3a`, `fig4s6-alpha` and the alpha/exponent claim. It stays, reworded, for `fig4b-auditory`, where the outputs support it.
- **PLS rotation**: now stated as an assumption.
  - I found a toolbox that accepts the authors' settings, LNDG/PLS_rank, from a co-author's group. It rotates the same way.
  - With its steps on the authors' own exponents, p is 0.035 (paper 0.03). Which version they ran is not recorded.
  - With unrelated behaviour, the rotated test still gives p below 0.05 in 80 to 82% of data sets, so the four tracking and behaviour claims remain almost no evidence.
- **Response speeds**: the text now says the two speeds have opposite signs by construction, so their correlations are one result.
- **Alpha/exponent correlation**: on the authors' own fits it fails with the script's 7 to 13 Hz range, and this is now stated.
- **0.5 Hz outcomes** (`fig4s2`, `fig4b-auditory`): now described as no evidence against the paper, whose results almost certainly use 0.25 Hz.
- **Smaller points**: the other unsupported sentences in the report are fixed.

## Added
- **Notebook outputs**: channel order and reference for all 24 recordings, the sidecar text on target times, the trial-number t values, and more ridge and lag settings for `fig4s4` and `fig4s5`.
- **`fig4s4` depends on the lags**: with 0 to 304 ms the auditory p is 0.034, which would be partially reproduced. The main setting still gives 0.076.
- **Backward model**: now in double precision, because the ridge 1 result depended on rounding. The main results are unchanged.
- **Finding 20 (new, not yet verified)**: the paper's 95% bootstrap intervals are probably 90% intervals, if the authors used that toolbox's default. Finding 1 stays `critical`, as the verifier agreed.

## Not done
- The PLS toolbox itself was not run, because it needs MATLAB. Its steps are coded from its source.
- The outdated header of the claims file is unchanged. It was true when the reader wrote it, and the record notes that `link-osf-epochs` was added later.
- No question for a reader was needed.

**Run time:** the notebook took 3518 s, close to the 60-minute limit (2725 s last time). Nearly all the increase is in the step that streams and processes each participant. I did not establish how much is my added analysis and how much is slower downloads or a slower machine.
