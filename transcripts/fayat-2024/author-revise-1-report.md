The round 1 revision of `fayat-2024-01` is done: two outcomes changed, and two disagreements with the verifier are kept and recorded. The entry ran from a clean environment with all four notebooks passing, and `tools/entry.py check` gives 0 errors. The record now has 29 claims reproduced, 6 partially reproduced, 2 not reproduced and 19 blocked.

## Outcomes changed
- **`fig5c-body-licking-4hz`:** partially reproduced to not reproduced. The main peak of anG,x is at 7.85 Hz, so neither part of the criterion holds.
- **`kpms-misses-fine-motifs`:** reproduced to partially reproduced. No syllable isolates scratching, hindpaw licking or shakes, apart from two with 30 and 10 frames. Body licking and facial grooming are only partly separated (overlap 0.50).

## Disagreements kept
The verifier would call both of these partially reproduced:
- **`fig6a-hmm-16-states`:** the claim's own seed gives 17 states, which is within tolerance, and the protocol takes the outcome from that seed. The text now says the support is weak.
- **`fig6b-transitions-within-categories`:** this rests on taking a state's category from its summed emissions, as before. All five Baum-Welch models also meet the criterion on that reading.

The verifier also listed `dissect-faster-than-kpms` as blocked for "other"; I kept `not_runnable`.

## Added or corrected
- **HMM training:**
  - The verifier was right that Viterbi training cannot find the number of states: it missed 6 simulated states in all three tests, and Baum-Welch found them each time.
  - Baum-Welch now runs under all five seeds and gives 18, 19, 18, 16 and 17 states.
  - I also added models fixed at 16 states, and a count that no longer counts the same sequence twice.
- **Figure comparisons:**
  - With the heading rate in rad/s, the sniffing-score medians match Fig 4B within 0.004, so the printed unit is most likely a misprint.
  - The spectra match the heights in Figs 3C and 3D, and suggest that the two panels of Fig 5C3 are swapped.
- **Wet dog shakes:** the test is repeated on shakes found without either segmentation, and one example shake is shown.
- **Smaller additions:**
  - ten fits per setting in the main reading of the fixed-window comparison
  - the neighbours of shakes in Fig 1C
  - the eighth sniffing cluster
  - different cuts for rare syllables
  - the dataset's own statement that run 6 is the best model
  - run times of the DISSeCT steps
- **Reader questions:** `questions/fayat-2024.yaml` is new and asks about `fig4b`, `fig5c` and `fig6a`. No claim was changed.
- **Findings:** one was added at the end, on the two HMM trainings the paper describes. None is rated critical.

## Not done
- **Fixed windows:** still only four numbers of components. With outliers kept, three of them have two fits, to stay within the notebook time limit.
- **Keypoint-MoSeq speed:** the ratio is not measured, because there is no GPU here.
- **Missing samples:** the 14 blocks that lack about 3.4% of their samples are still treated as uniform 300 Hz, as in the deposited features. The record already lists this as a finding.

Nothing was committed. `git status` also shows untracked placeholders such as `.bashrc` and `.mcp.json`, and an untracked `scripts`. I did not create any of these, and they should not be committed.
