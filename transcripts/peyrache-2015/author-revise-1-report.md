The round-1 revision of `peyrache-2015-03` is finished. The final full run passed in 54 minutes, `entry.py check` gives 0 errors, and the handover for round 2 is built. Nothing is committed or pushed.

## Outcomes
The tally is now **21 reproduced, 8 partially reproduced and 6 not reproduced**; it was 23, 7 and 5. The verifier had agreed with all 35 outcomes. I changed two because of its problem 1. The criterion names two ways to identify head direction (HD) cells, (hd-a) and (hd-b), and the lab's stored flags are not one of them, so they no longer decide outcomes.

| Claim | Before | Now | Why |
|---|---|---|---|
| `ensemble-sizes` | reproduced | not reproduced | The PoS mean is 4.19 (hd-a) or 5.57 (hd-b), both outside 4.5 to 5.5. |
| `fig5b-adn-decoded-tuning` | reproduced | partially reproduced | REM fails under both readings; SWS also fails under (hd-b). |

- **Now marked as resting on an assumption:** `fig7e-interneurons-no-difference`. The two readings disagree (p = 0.0316 and 0.109), and I follow the one that matches the lab's flags.
- **No longer marked that way:** `ensemble-sizes`, `fig5b-adn-decoded-tuning` and `fig5e-adn-predicts-pos`.

## Added
- **HD readings:** every claim that used only the lab's flags now runs under (hd-a) and (hd-b).
- **Rate rule:** the 0.5 Hz rule now applies to the fine correlograms and connections. `fig6a-fast-oscillation` no longer depends on leaving out the duplicated unit pair when 0.5 Hz is required in every state.
- **Oscillation check:** the peak frequency agrees with the paper in all states. Evidence for more than one cycle is weak, and absent in REM.
- **Session selection:** results with Mouse24's other pair of sessions; no outcome tested with it changes.
- **LFP:** a waking chunk is now read in all 20 sessions with PoS LFP, and the effect holds in each brain state.
- **Other outputs:** speed ratios without limit-bound fits, waveform class counts, all ADn cells as prediction targets, and pair counts against the paper's.
- **New finding:** one question for the authors, about the wavelet behind the cell classes.

## Corrected
- The three-day rule now cites the right Methods section.
- The linear estimator variants were misdescribed. The text now says the gain does not come from noise correlations between cells, which goes against the paper's interpretation.
- Four existing findings were updated to the new numbers.

## Not done
- **`lab_mean_waveform` classes:** no PoS cell has that waveform.
- **Values shown only in the paper's figures:** they are not in the supplied text, so they are still not compared.
- **Run time label:** the README and `entry.yaml` say about 50 minutes, but the final run took 54. Changing it would have meant another full run.
