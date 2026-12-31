The round-1 revision is done: all 55 outcomes stay as they were, at 43 reproduced, 7 partially reproduced and 5 not reproduced. Both notebooks were re-run in full, the conclusions match the new outputs, and `entry.py check` gives 0 errors. Nothing is committed.

## Outcomes
- **Disagreement on `fig4m`:** the verifier agreed with 54 of the 55 outcomes. For `fig4m-response-conflict-topography` it gives partially reproduced; I kept not reproduced and recorded the disagreement.
- **Why `fig4m` is fragile:** it hangs on one electrode, CP1, at p = 0.0495. Rounding differences between processors (about 0.002 dB) had flipped it in the copy the verifier read.
    - I fixed the processor routines, so the result no longer depends on the machine. Which routines to fix was an arbitrary choice.
    - The other seven readings give partially reproduced. Without control 895, whose AFz electrode is bad, all eight give reproduced.
- **`fig6c` and `fig5c`:** the notebook now applies the claims file's p-value rule. Both stay partially reproduced.

## Corrected
- The notebook now states every adopted choice with its reason, including the two that decide `fig4gh` and `fig9-single-theta-classification`.
- Resting alpha is described as inconclusive, since six people have no resting data.
- The statement about participant 820's session order is softer.
- The text on `fig3m` and on the 10-fold variant is corrected.

## Added
- **`fig5ef`:** all readings and five seeds with the script's epochs, plus runs on matched samples. The set of epochs that is cleaned decides this outcome, not the sample.
- **`fig2b`:** spectra over all cleaned epochs. In this variant the alpha difference is no longer significant (p = 0.10).
- **Topographies:** `fig4m` and `fig6f` without control 895.
- **Cleaning checks:** a table of the removed blink components, the authors' `pop_rejchan` call (it uses the defaults, as I assumed), and kurtosis per channel for participant 824.
- **Comparisons:** reaction times and error rates against the authors' own values, and classifier outcomes under each reading of sensitivity.
- **New finding:** the VEOG (eye) channel is at millivolt scale and mostly not a usable eye signal in 82 of 84 recordings.

## Not done
- The event-timing check stays inconclusive in 15 of 83 recordings, because the signal is too weak and the files offer no other test.
- The six missing resting recordings are not public.
- Maps still leave out participants without a value, as the authors' scripts do.
