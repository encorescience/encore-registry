# Round 1 revision of `lee-2026-01`

No outcome changed: 24 claims are reproduced, 5 partially reproduced and none blocked. All four notebooks passed a clean run in about 47 minutes, the entry check gives 0 errors, and round 1 is recorded under `verifications`. Nothing is committed.

## Disagreement
The verifier agrees with 28 of 29 outcomes. It would make `figs6c-three-way` partially reproduced, because only 2 of 5 seeds fall within tolerance. I kept reproduced, since the protocol judges a claim under its own seed. The claim stays marked `seed_sensitive`, and the conclusion states the rule.

## Corrected
- **`fig2b-tuning-location-preserved`:** the 0.5 Hz threshold was applied to the whole neuron, but the Methods apply it to each neuron and path pair. The result is now 2,213 profiles from 767 neurons (paper: 2,212 from 766), with a median of 0.466 (paper: 0.47).
- **`fig1e-beyond-motor`:** the main result now uses the Methods' unit selection, with 799 units (paper: 796). All five seeds are within tolerance, so I removed `seed_sensitive`. The earlier selection is still shown, and one of its seeds falls just outside.
- **Smaller fixes:** a stale line in notebook 1's summary, and the docstring of `scored`.

## Added in reply to the report

| Claim or topic | Result |
|---|---|
| `fig4a-distinct-coactive-subsets` | The criterion is met in 20 of 20 runs with no relation between V1 and CA1. The text now says the outcome is no evidence for distinct subsets. |
| `fig4d-ca1-predicts-v1` | The paper's test has a chance level of 9.5%, not 5%. A stricter test finds 48.0% of units predicted, just below the claim's tolerance. Slow drift does not explain the result. |
| `fig3c` (both claims) | With L15's ridge set as in the authors' file, the median against the independent model falls from 0.082 to 0.047. The ridge therefore does not explain the whole gap. |
| `figs6ab-consistent-across-animals` | Without delta, all 32 combinations pass under all five seeds. The outcome stays partial because the criterion includes delta. |
| `fig4e-dark-active-enriched`, `fig4f` | The conclusions now say that both results come largely from the ripple-activity threshold. |
| `figs5b-motor-similar` | The result is limited to the shape of the profiles; sizes are now printed. |
| L19 | Pooled results are repeated without this rat, and its units were tested for 60 Hz locking (one V1 unit of 93 shows it). |

## Findings
There are four new findings, numbered 16 to 19:
- L19's noise is noted in its file without naming units or times.
- The stored ripple settings are incomplete.
- The Figure 2A legend swaps the left-turn and right-turn pairs.
- The shuffle test of Figure 4D is too lenient.

I also extended finding 10: the percentages printed in fig. S6B come from a different additive model than the one in the Methods.

## Not done
- **Claims file:** its `checks` list still does not mention the `fig4e-dark-active-enriched` amendment. That file belongs to the readers, and the amendment is recorded in `questions/lee-2026.yaml`.
- **Reader questions:** I added none, because the report found no place where the claims file misreads the paper.
- **Ripple detection:** ripples were not detected again from the raw recordings (194 to 374 GB per rat).
- **New controls:** the added controls for `fig4a` and `fig4d` ran under one seed each, and they decide no outcome.
