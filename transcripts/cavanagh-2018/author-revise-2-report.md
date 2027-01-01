The round 2 revision is finished, and `entry.py check` gives 0 errors. The full `entry.py all` run passed in 39 minutes, and the notebook, README and record all quote its numbers. Nothing is committed or pushed.

## Outcomes
All 35 verified outcomes are kept. In this run five claims get a different outcome from their criteria, so I wrote those under `proposed` for round 3:

| Claim | Verified | Proposed | Evidence in this run |
|---|---|---|---|
| `habituation-novel-only` | reproduced | not reproduced | Strong: p = 0.017, and every seed and check of the deciding reading agrees |
| `fig2c-off-habituation-years-dx` | not reproduced | partially reproduced | On the threshold: p = 0.048, was 0.054 |
| `fig2c-off-correlation-frontal-midline` | not reproduced | partially reproduced | The same p value at Fz |
| `fig6c-on-correlation-falls` | partially reproduced | reproduced | Weak: most other seeds and redraws give partial |
| `fig7-midline-features` | partially reproduced | reproduced | Weak: all four other seeds give partial |

The last two are proposed only because the protocol takes the outcome under the claim's own seed.

## Corrected
- **Claim that machines agree:** withdrawn. The setting meant to fix the processor instructions had left part of numpy's code unfixed, and I corrected that. Runs on this machine now match digit for digit, but it still differs from the copy the verifier read.
- **Figure 7:** the text and record now match the executed copy, and the sentence on Pz that the verifier found wrong is gone.
- **Smaller text points:**
  - The rise in controls is described as not significant.
  - The Figure 6C result that counts against the claim is stated.
  - The blink-removal counts and the lists of affected claims are updated.
- **Assumption and seed marks:** changed on four claims to match this run.
- **Round 1 entries:** the points the verifier said were left out are added, and the wrong numbers are fixed.
- **Helper modules:** two calculations were rewritten because numpy crashed in them on this processor. The component analysis agrees with the old version to rounding error.

## Added
- The notebook prints the processor code in use and fingerprints of the data.
- It prints the script lines and README text the verifier asked for.
- A new check changes the Figure 7 features by about 1 part in 10 million. That alone changes which features are kept in 5 to 16 of 20 repeats per contrast.

## Not done
- **Cause of the machine difference:** not found. It comes in through the artifact-removal step (ICA) for some recordings, so a run on another machine can again move results that sit near a threshold.
- **ON against OFF for Figure 6C:** no direct test was added, and the text makes no claim that the two states differ.
- **Questions file:** no questions were added, as the verifier found no misreading that changes a test.
