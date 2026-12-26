No outcome changed in this round: 14 claims are reproduced, 5 partially reproduced, 3 not reproduced and 17 blocked. The final `entry.py all` run passed with 0 errors in 103 s, and I checked the conclusions against its numbers. Round 1 is recorded in `attempts/elfers-2023-01.yaml`, and nothing is committed.

## Disagreements kept
The verifier agreed with 36 of the 39 outcomes. I kept mine on the other three and recorded why.

| Claim | Verifier | Kept | Reason |
|---|---|---|---|
| `fig2a-transverse-largest` | reproduced, fragile | partially reproduced | The abstract's proximal against distal comparison supports Dunn's test over all six pairs (p = 0.077). Three pairs give 0.039. |
| `fig3a-pressure-dependence` | reproduced by the letter only | partially reproduced | The criterion is met only by counting repeated distensions, but the paper counts tissues. |
| `human-conotoxin` | partially reproduced | not reproduced | Same-tissue pairing gives the paper's n of 12 and medians closer to the paper's (p = 0.381). |

## Added or corrected
- **Filter and volume searches:** these now cover German and English filter words, and ml and µl. No comment names a filter, and all 15 comments with a volume are about drugs, so the blocks stand.
- **Pressure from both sides:** three tissues of one patient were given this, and it evoked far less secretion than serosal pressure. That fits the paper's view on tension, but it is not the filter experiment.
- **Durations without the depositors' marks:** these match the paper only in part, so both duration outcomes depend on the marks. The notebook and record now say so.
- **One value per patient:**
  - Piroxicam (p = 0.055) and TTX in ascending colon (p = 0.074) lose significance.
  - The two sides differ in descending colon (p = 0.039).
  - Repeated distensions differ in sigma/rectum (p = 0.036).
- **Piroxicam:** two variants would make this claim reproduced, and the conclusion and summary now state both.
- **Other checks added:** viability counts, every pressure given to each tissue in the pressure series, stricter repeat-distension tests, and channel tags. Leaving out the ten low-pressure distensions changes no result.
- **Findings corrected:**
  - The µA unit appears in 31 recordings, not one.
  - Five pressure comments give no side, not 12.
  - The counts of tissues at 10 and 50 mmHg are now split by pump speed.
- **New minor finding:** 14 of 28 PGE2 comments give no concentration.

## Not done
- **No question for a reader:** the verifier found no misreading of the paper that changes an outcome.
- **When the amplitude measure was chosen:** this cannot be shown, so I replaced that sentence with the claims file's reason for the choice.
- **p-values printed only in the figures:** these remain unchecked, because only the paper's text was supplied.
