The round-2 revision of `baratham-2022-01` is done. The final run of `python tools/entry.py all entries/baratham-2022` passed with 0 errors, and nothing is committed or pushed.

**Outcomes:** none changed and none is proposed. The verifier agreed with all 38: 16 reproduced, 9 partially reproduced, 6 not reproduced and 7 blocked.

**Finding 4 is now `critical`:** this is the drifting clock of the sound in R32_B7, which I had rated `major`; I took the verifier's rating. A new output shows the drift is in the sound. It moves 14.8 ms against the marks over the session, while the neural response stays 25 to 27.5 ms after them.

**Outputs added**
- **fig4g:** correlations with both stored baselines at -10 dB, the level the paper's code selects.
  - The mean-normalized claim matches the paper with the code's baseline at 0 dB only (0.822 and 0.858 at -10 dB, outside tolerance).
  - The z-scored claim is within tolerance at both levels.
- **fig3ab:** a test of the verifier's suggestion that the mix of recordings causes the reversal along x.
  - It does not: matching the mix widens the reversal.
  - Among electrodes with both weights, high gamma is larger at all four positions, so the reversal comes from which electrodes are compared.
  - The paper takes each component over its own tuned electrodes, so the outcome stays partial.
- **fig3c:** how many tMuA readings meet the criterion under each model choice. The outcome rests on the regressors, the response and the tMuA threshold together.
- **fig2i:** medians with one recording left out, 1.15 to 2.02 octaves. Only one of the four recordings is within tolerance on its own.

**Text corrected**
- I fixed every sentence the report found unsupported or too broad, in the notebook, README and record. This includes the 0.94 octaves that should be 1.01, and the unsupported guess about why fig4g differs from the paper.
- fig2d now says how few electrodes in R32_B7 and R6_B16 keep the same best tone across halves.
- Two round-1 reasons that had lost detail are restored.
- Round 2 is recorded under `verifications`.

**Not done**
- No question for a reader was added, because the verifier found no new misreading in the claims file.
- Finding 5 (near-identical channels) stays `major`, as the verifier advised.

The notebook took 42 minutes in this run against 32 before, still under the 60-minute limit. The README and `entry.yaml` give the new time.
