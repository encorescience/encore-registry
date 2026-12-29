Of 56 claims, 25 are now reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked. `entry.py all` gives 0 errors, and the notebook runs in about 6 minutes. I checked the record, README and notebook summary against each other, and they agree. I committed and pushed nothing.

## Outcomes
**Changed:** `fig4b-rmtg-beta-period` goes from reproduced to partially reproduced. Its criterion asks for the outcome that both factor codings give, and they share only the period effect.

**Kept, with the disagreement recorded:** the protocol takes the outcome under the claim's own seed, while the verifier took the majority of seeds.

| Claim | Mine | Verifier | What the new output shows |
|---|---|---|---|
| `fig3c-rmtg-beta-burst-rate` | partially reproduced | reproduced | With 10,000 permutations the encoding cluster has p = 0.0535, which supports my outcome. |
| `figs9-pbc-bottom-up-performance` | not reproduced | reproduced | It holds in 93 of 100 random trial splits with the 400–600 ms baseline and in 27 with the other. The data favour the verifier with the first baseline. |
| `figs10-pbc-other-rois` | reproduced | partially reproduced | Over all sign flips the within-LMTG cluster has p = 0.058, which supports the verifier. |

The notebook says plainly where the data favour the verifier.

## Added
- **Phase-burst coupling (PBC) control:** phase and bursts were paired from different trials for figs18, figs9, figs10 and figs11. Higher PBC in correct trials (figs9) remains with mismatched trials, so it is not evidence of coupling within trials.
- **figs11:** channels are now also selected on one half of the correct trials and tested on the other. Two of the three comparisons then hold in no split under the adopted choices.
- **Opposite-hemisphere channels:** every claim using RMTG was repeated without the seven channels whose coordinates contradict their label. Seven claims would have another outcome, and `figs14e-missouri-pbc` could not be tested.
- **Finer permutation tests:** they agree with the recorded outcome for every fixation and burst-rate cluster claim except figs10.
- **figs1:** filter edge effects do not explain why two of the readings give 0%.
- **Two new findings about the paper:**
  - Its toolbox skips the duration test for bursts cut by a trial's edge, and four outcomes depend on this.
  - Its "~5 partitions" does not fit its own trial counts; I get 2.36.

## Corrected
- scipy unwraps phase over frequency, not over time as I had written.
- The Figure 5a conclusions now say that the paper's own code reproduces both claims.
- The Missouri performance cell now has the partially reproduced branch it lacked.
- The correlation, mutual information and GLME-coding texts now carry the caveats the verifier asked for.

## Not done
- **No question to a reader:** the verifier found no misreading in the claims file that changes an outcome.
- **Main Figures 1 to 5 not compared:** their images are not in `paper/`.
- **Mismatched-trial control:** it was run on three seeds for the correct-against-incorrect comparisons and on five elsewhere. I did not run it for the Figure 5d claims, which the report did not ask for.
