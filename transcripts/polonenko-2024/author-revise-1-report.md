I've answered every point in the verifier's round-1 report, and one outcome changed. The full re-run passed in 240 s, `entry.py check` gives 0 errors, and I checked the conclusions against the new numbers. The 23 claims now stand at 17 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. Nothing is committed.

## Outcome changed
**`fig3a-clicks-distinct-early-waves`** goes from partially reproduced to **not reproduced**. The verifier was right that both readings of the criterion fail at all three rates. No assumption is needed to choose between them, so I removed `assumed`. The text now says the claim fails the registry's own measure, and that this is not evidence against the paper.

## Corrected
- **Filter order:** the notebook said the paper's code changes only the trial weights. It also leaves an extra filter in the ABRs, which delays the waves by about 0.07 ms. A new cell separates the two effects: the weights, not the filter, produce the paper's exact correlation statistics.
- **Split-half correlation:** the conclusion now says the shortfall comes from the processing order, not the data. It also says the exact match speaks against the paper having swapped its two sets of medians.
- **Clicks earlier than speech:** I no longer offer automatic peak picking as the explanation, because that can't be checked.

## Added
- **Per-participant values:** wave V amplitudes and latencies, correlation coefficients, and waveforms with the picks marked. Each pick is the most prominent peak in its window in all 135 waveforms.
- **Amplifier saturation, all 15 recordings:** the only saturation inside a trial is the sub-02 trial already reported. The 295 s in sub-05 fall outside its trials.
- **Nerve model:** a new run on one click trial and one speech trial matches the stored output (correlation 0.9999). The entry now needs a C compiler for this check.
- **Modeled ABRs:** a wider grid search gives the same trends. With latencies interpolated between samples, the tie in male latency becomes a small rise.
- **Early waves:** counts with a minimum wave size, under which the first reading still fails.

## Not done, and why
- **Block reason for `fig1b-ratio-as-in-previous-work`:** I kept `dataset_missing`, where the verifier gives `data_missing`. The 2021 recordings are public on Dryad but need an account to download. The disagreement is recorded, and the claim is blocked either way.
- **Question to a reader:** I added none, because the verifier found no place where the claims file misreads the paper. Its note that "only the trial weights change" is wrong about the code, though. I left the file alone and noted this in the notebook; a reader may want to correct it.
- **Comparison with the authors' own picks and mixed-model tables:** still not possible, because the supplement was not supplied.
