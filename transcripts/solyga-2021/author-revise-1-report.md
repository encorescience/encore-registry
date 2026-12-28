The round-1 revision of `solyga-2021-01` is done. The entry re-ran cleanly, with both notebooks passing and 0 check errors, and all 39 stated conclusions match the attempt record. Nothing was committed.

## Outcomes
The totals are now 29 reproduced, 7 partially reproduced, 3 not reproduced and 13 blocked. The verifier disagreed on two claims:
- **`fig8-single-neuron-components`, changed from reproduced to partially reproduced.** The verifier was right. The Methods bin spontaneous activity at 5 ms, and with that standard deviation only 32.7% of AAF cells respond to all three removals. The deposited standard deviation, which gives 58.8%, is now a variant.
- **`fig7s2-noise-no-duration-increase`, kept as not reproduced.** The verifier would give partially reproduced. The adopted reading is the most literal one and comes closest to both printed values. A new output shows that two of the other three readings do not fit the paper's own p-value. The disagreement is recorded.

## Main new result
I had said that drawing the decoder's trials again could not be done. That was wrong for the offset window, and it is now run.
- **Trial selection:** the deposited offset trials are the first hits and first misses of each session, not a random subsample.
- **Effect:** with random draws, offset accuracy falls from about 66% to 62%, level with spontaneous and sustained activity.
- **Outcomes:** the three Figure 3 outcomes do not change. The trial selection is recorded as a major finding about the data.

## Added
- **Decoder sessions:** the false-positive rate of the session test (19%), per-session accuracies, and a match to the authors' 48 sessions.
- **Figure 2 supplement 2g:** a correction for the previous response spilling into the onset window. It makes the suppression after an offset larger.
- **Smaller checks:** the layer split used by the Figure 6 script, other latency windows, p-values corrected for three comparisons, and `firstSpikeCluster` values.
- **Record:** two more findings (undocumented Figure 3 fields, and the Figure 6 script dropping 43 cells), and one question for a reader in `questions/solyga-2021.yaml` about the layer border.

## Corrected
The lower end of a p-value range for `fig6b-mgb-duration` is now 0.0004, not 0.0021.

## Not done
- **Other decoder readings:** laser-off trials only and 1 s tones only cannot be run, because no field marks the laser or the tone duration. Only the offset window has the full set of trials to redraw from.
- **Session effects in Figures 4 and 6 to 8:** these cannot be tested, because those files name no session. The summary now says so.
- **Critical finding:** the swapped region codes are still rated critical, for the verifier to review in round 2.
