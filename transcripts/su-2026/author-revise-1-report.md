The revision is finished. All three notebooks ran cleanly with `python tools/entry.py all entries/su-2026`, the entry check gives 0 errors, and nothing is committed or pushed. The conclusions, summary tables, README and record give the same outcomes, and I checked the numbers in the text against the new outputs.

## Outcomes that changed
The totals are now 31 reproduced, 14 partially reproduced, 4 not reproduced and 2 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig6f-outcome-angles-nonuniform` | reproduced | partially reproduced | With the Methods' windows, z is 27.2 and 29.9 against the paper's 19.53. |
| `fig6f-cortex-projecting-rpe-biased` | reproduced | not reproduced | With the Methods' windows, p is 0.20 and 0.26. |
| `snrnaseq-single-cluster` | partially reproduced | blocked | A silhouette score has no value for one cluster. |
| `figs15q-spontaneous-vs-task-licks` | reproduced | partially reproduced | With video licks, as in the authors' code, r is 0.365; it is 0.530 with the lick sensor alone. |

The verifier asked for the first three. The fourth is my own finding, from following up its point on unused video licks.

## Disagreements kept and recorded
Both depend on one session whose side bias (1.248) sits almost exactly on the 1.25 cut.
- **`fig5g-switch-dorsal`** stays not reproduced; the verifier would give partial. p is 0.056 with that session and 0.047 without it.
- **`figs15t-crosscorrelogram-outcome-axis`** stays reproduced; the verifier would give partial. I confirmed the instability it reported, and the notebook now shows it.

## Corrected or added
- **Q-learning fit:** it now converges and should no longer vary between machines, which was behind the text that did not match its outputs.
- **Missing units:** all 241 of the paper's units are in the files, but 36 fail the tagging columns, which hold only one laser setting. With the authors' own units and regressions, the main printed values come out (for example z = 19.53).
- **Video licks:** my earlier statement that the files hold none was wrong. 43 sessions have them, on a different clock that the files do not mention.
- **Smaller fixes:**
  - Patch-seq sweeps with missing values are no longer failed.
  - The Markov model now runs in 10 µm steps.
  - The notebooks now state the missing drift regressor and the spatial tests run on fewer than 100 neurons.
- **Record:** I added three questions for the reader, five findings and the full verification round.

## Not done
- **Drift correction:** the files hold no spike amplitudes per trial and do not mark periods of abrupt drift.
- **MapMyCells reading of cell identity:** it needs a full alignment of the sequencing reads.
- **Axon density:** the denoised volume of brain 744783 was not tried, because it is not a segmentation and the threshold would decide the result.

The task notebook takes about 9 minutes, close to the 10-minute target.
