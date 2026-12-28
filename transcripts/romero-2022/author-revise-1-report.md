The round-1 revision of `romero-2022-01` is finished: no outcome changed, but Figure 2B's now rests on an assumption. The entry re-ran cleanly in 30 s with 0 errors. The record still has 4 claims not reproduced and 26 blocked, and the verifier agreed with all 30. I did not commit or push.

## What changed for the four tested claims

I doubled the readings from 6 to 12. The new ones align trials on the start of the pulse artifact, or use 12 to 40 ms after the adopted pulse time.

| Claim | Result of the revision |
|---|---|
| `fig2b-delayed-reduction-hyperexcitability` | Still not reproduced, now marked **as resting on an assumption**. The verifier was right that epoch boundaries matter. |
| `fig2a-immediate-reduction-recovery` | Still not reproduced, by a small margin (p = 0.042 at 60 min). The adopted reading's response and window fail under all three alignments. |
| `figs4-effect-similar-in-both-monkeys` | Still not reproduced: none of 168 combinations is within tolerance. |
| `stms-responsive-neurons` | Still not reproduced: 15 to 22 of 35 neurons pass, where at least 31.5 are needed. |

- **Figure 2B:** if epochs are counted from each file's start and the baseline is not subtracted, the 40 min test matches the paper (z = 2.26, p = 0.024; printed 2.24, 0.025). The claim would then be partially reproduced, as it is in 5 of 72 combinations. The best supported response never gets there (nearest p = 0.060).
- **Figure S4:** I corrected "cannot change the outcome". If the one neuron with no post-cTBS file had stayed unchanged, one reading would fall within tolerance (31.4%).

## Added or corrected

- **12 ms alignment:** its conflict with the artifact gap is now stated. I kept the alignment as an assumption because it is the only one in deposited code and it fits the printed z values best.
- **Outputs the verifier asked for:**
  - the README text, without its contact, funding and licence sections
  - file boundaries for the Figure 2B neuron
  - distances to the printed values under every reading
  - the missing neuron's response before cTBS
  - results with uncompleted trials included, which change no outcome
  - "both effects" with both baselines
- **Findings:** I added a minor one: the README does not say which recording is which example neuron, and the likely Figure 2A neuron responds to light where the paper says it did not. I also extended the question to the paper's authors about how their z values were obtained.
- **Record:** round 1 is recorded for all 30 claims.

## Not done

- **25 claims are still blocked because monkey Y's files are missing.** Only 100 of the 226 files were staged again, and Dryad downloads need credentials this run does not have. Stage the other 126 files before another author run; otherwise these claims stay untested. The firing-rate part of `fig3b-waveform-stable` needs them too.
- **No question for a reader:** the verifier found no misreading that changes a tested claim.
- **No critical findings to review:** none is rated `critical`.
