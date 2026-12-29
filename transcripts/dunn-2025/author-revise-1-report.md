I've answered the round-1 report for `dunn-2025-02`. The clean `tools/entry.py all` run passed in 16 minutes with 0 check errors, and the notebook conclusions, README and record match its outputs. Nothing was committed or pushed.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| Fig 4D, phase FWD to REV | reproduced (assumed) | not reproduced | I fixed the frozen fit frequency. The paper's table settings still give no correlation (p 0.25 and 0.35). Fits from a better starting point do (p 0.04 and 0.002), and so does the claims file's own reading. |
| Fig 4J/K, phase and turn | partially | not reproduced | The REV statistic (1.31 to 1.75, paper 2.11) is within tolerance in no setting. |
| Fig 5C to 5F, stimulation ends REV | partially | reproduced | With the code's frame-rate rounding and its 1 s rule for control REVs, all four D values match the paper. |
| Fig 5I, termination and loading | not reproduced | reproduced (assumed) | Standardized loadings equal the deposited ones, and their size gives r 0.51. |
| Fig 6C, model nesting | partially | not reproduced | State durations avoid integers. D passes only with the code's one-sided +0.5. |

- **Fig 5C to 5F is a weak pass:** without the rounding and the 1 s rule, SMDD has p 0.053. Without the 73 stimulations that began after the REV had ended, only SMDV ends more reversals early than the control.
- **Fig 5I rests on two assumptions:** that the size of the loading is meant, and that a neuron class needs at least 20 trials.

## Disagreements kept
- **Fig 2F stays partially reproduced** (verifier: not reproduced). Only the count of classes fails.
- **Fig 3E/F stays partially reproduced** (verifier: reproduced). The one passing combination has 252 trials against the paper's 213.

## Added or corrected
- **Image link:** one neuron is now compared in all 95 recordings (median r 0.998).
- **Figure 1B:** a section now says why the claim is blocked, with a permutation test on the paper's typed counts.
- **Sine fits:** the notebook shows how well they agree with the deposited fits, and how the table settings were recovered.
- **Other analyses:** I added plateau fits for Figure 5K and the mean of |r| count for Figure 2F. The code's headswing projection now detrends dF/F first.
- **Record:** round 1 is recorded for all 30 claims. Several findings are amended and two are new: the Figure 1B shuffle pools bin counts with angles, and Figure 5's rounding decides SMDD.
- **Questions for a reader:** `questions/dunn-2025.yaml` is new, with questions on Figures 2F, 5K and 6C.

## Not done
- **Figure 4 curation** could not be applied, because the columns it filters on are empty in the deposited table.
- **The 167 reversals of Figure 5K** could not be identified.
- **The projection scale for Figures 2J and S1D** cannot be confirmed, because that table is not deposited.
- **A third headswing projection**, used only in the paper's decoder code (Figure 5M), was not run. It is listed as a deviation.
