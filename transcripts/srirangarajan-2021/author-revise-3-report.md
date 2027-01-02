The verifier agreed with all five proposed changes, so I applied them all and no proposals stand. `python tools/entry.py all entries/srirangarajan-2021` passed on the final files (47 min, 0 errors). Nothing is committed.

## Outcomes that changed

| Claim | Was | Now |
|---|---|---|
| `fig3a-nacc-effect-size` | not reproduced | partially reproduced |
| `fig3a-mpfc-effect-size` | partially reproduced | reproduced |
| `tables2-nacc-activity` | not reproduced | partially reproduced |
| `fig5-acme` | not reproduced | partially reproduced |
| `figs5-downsampled-mediation` | reproduced | partially reproduced |

The record now has 20 claims reproduced, 7 partially reproduced, 0 not reproduced and 1 blocked.

## Results the verifier has not seen
- **Three of the five changes depend on the exact filter.** The verifier noted that a plain high-pass filter with a 0.01 Hz cutoff also fits its evidence and had not been run, so I ran it.
    - The NAcc test then fails at all five alignment seeds (p = 0.059 to 0.072; it is 0.039 with the filter now used).
    - At the main seed, Table S2 would be not reproduced and the MPFC claim partially reproduced.
    - The authors' time courses fit the filter now used better, but the program they used is still unknown.
- **`fig4-nacc-coefficient-not-lower` is weaker than before.** It still meets its criterion, but the average Z over the NAcc is now significantly lower at MB8 (p = 0.013).

The notebook and the record state both points.

## Other changes
- **Main filter:** as the verifier advised, the new filter is now the main one for every imaging claim. Their numbers changed, but no other outcome did.
- **Flags:** the three Figure 3A and Table S2 claims above are now marked as resting on an assumption (the filter). `figs5-downsampled-mediation` is now marked seed sensitive, and `fig5-acme` and `order-effects` no longer are.
- **Record:** round 3 is under `verifications`, with a result and response for each of the five claims. I also updated the numbers in several findings.
- **Questions:** I added three on gaps in the claims file that the verifier reported. The questions file was not valid YAML before this run, and I fixed that.
- **Runtime:** the stated runtime is now 50 minutes, to match the actual runs.
