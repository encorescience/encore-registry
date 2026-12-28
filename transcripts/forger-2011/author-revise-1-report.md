The round 1 revision of `forger-2011-01` is finished. The entry re-ran cleanly (144 s, 0 errors), and the round is recorded under `verifications`. The 24 claims now stand at 6 reproduced, 4 partially reproduced, 4 not reproduced and 10 blocked.

**Outcomes that changed**

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig5b-model-matches-noise` | partially reproduced | not reproduced | One of two axons matches. The criterion needs more than half and gives no partial credit. The verifier gave this outcome. |
| `fig4-balanced-ratio` | blocked | partially reproduced | The criterion gives partial credit for one half, and the median ratio for balanced currents is 0.71, inside 0.4 to 1.1. The verifier gave this outcome. |
| `fig4-early-depolarization-varies` | reproduced | not reproduced | The verifier had called this "reproduced by the letter" but doubted axon 6. Measured from the trough just before the spike, both axons have the early phase, so none lacks it. |

The third change goes against the verifier's stated outcome and rests on a choice of which trough counts as the hyperpolarization. Every reading is shown, and some still give "reproduced", so round 2 should look at it closely.

**Corrected**
- **Upstroke search:** it could not get closer than 0.32 msec to the peak. It now runs up to the peak, and starts fall 0.16 to 0.48 msec before it.
- **Wording:** I fixed the text on the unsolved printed end state, the perturbed searches, phi 1.5 in the Text S1 test, and trials taken one at a time.
- **Dependence on the spike rule:** the conclusions now say which outcomes depend on it, and that the recordings rest on six spikes in two axons.

**Added**
- **Spike checks:** the six deciding spikes are the same at all nine detector settings. Their voltage traces show no missed spike in the silences before them.
- **Noise limits:** plots and times for the nine rare-spike trials.
- **Averages:** turning points with their SEMs, results one trial at a time, and a test that counts each stretch of repeated noise once.
- **Revised model:** its early ratio stays at 0.107 to 0.108 for spike thresholds from 50 to 80 mV.

**Not done**
- The archive does not say whether these recordings are the paper's seven axons, so that stays open and the notebook says so.
- I added no question for a reader, because the verifier found no place where the claims file misreads the paper.
- No finding is rated critical, and nothing was committed or pushed.
