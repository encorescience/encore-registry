Round 1 of `gramann-2021-01` is revised, re-run and recorded. The clean run passed (behaviour 48 s, EEG 42 min) and `tools/entry.py check` gives 0 errors. I compared every EEG conclusion with the new output and looked at every EEG plot and the changed behaviour plot. Nothing is committed.

## Outcomes
There are now 16 reproduced, 11 partially reproduced, 13 not reproduced and 3 blocked. No behaviour outcome changed. Eight EEG outcomes did:

| Claim | Before | Now | Verifier |
|---|---|---|---|
| `fig2-brain-amplitude-falls` | partial | reproduced | reproduced |
| `supp-rsa-occipital` | not reproduced | partial | partial |
| `fig3-occipital-physr` | blocked | not reproduced | not reproduced |
| `fig3-no-alpha-desync-physr` | blocked | reproduced | reproduced |
| `fig3-parietal-occipital-difference` | blocked | partial | not reproduced |
| `fig3-occipital-joyr` | blocked | not reproduced | partial |
| `fig3-parietal-joyr` | not reproduced | partial | not reproduced |

*(The eighth is listed below the table's scope: see the correction in the next line.)*

Correction: the table is complete, and the number of changed outcomes is seven, not eight. They changed because the parietal and occipital clusters are now chosen differently.

I kept three other outcomes against the verifier and recorded the disagreement:
- **`fig2-eye-amplitude-velocity`:** reproduced; the verifier says partial.
- **`fig2-physr-narrow-distance`:** partial; the verifier says not reproduced.
- **`supp-rsa-parietal`:** partial; the verifier says not reproduced.

The copy the verifier read had different clusters from my record, because clustering depends on the processor's rounding. The processor instructions are now fixed, and the clean run matched my development run number for number.

## Corrected
- **Clusters:** each source gets its own cluster, so parietal and neck no longer share one. I revised this rule after the participant counts were known, and the record says so.
- **ICLabel:** components are kept by the rule in the authors' toolbox, with two other readings as variants.
- **Epoch ranking:** it now follows the supplement.
- **110 degree claim:** categories now hold their upper edge, as the paper's figure needs. The count stays at 2 of 4.
- **Figure 3 null results:** they are described as low power, and the old testability rule is gone.
- **Wording:** the explanation of the joyR velocity bins is now called a conjecture, and the steps the verifier found undisclosed are stated.

## Added
- ICA convergence, a dipole recovery test and the sign of yaw.
- Outcomes for the seeds whose clusters lie near the paper's.
- A cluster-based test, 20,000 permutations and all Figure 3 variants for all five seeds.
- Chance rates from shuffled velocity bins.

## Still weak
- In the main seed the parietal and occipital clusters are 25 and 36 units from the paper's, where the limit is 17.2.
- Ten EEG outcomes differ between seeds. `fig3-parietal-joyr` is the most fragile, since none of the four check seeds supports it.
- "Velocity-graded" bands turn up about as often with shuffled velocities.

## Not done
- **Check seeds:** they still use 1,000 clusterings, because five searches of 10,000 would not fit the time limit. Splitting the main search into blocks of 1,000 suggests the smaller search explains much of the spread.
- **Grading criterion:** it is permissive, but it belongs to the claims file, so I left it and report the chance rates.
- **Movement threshold over both conditions:** it was run for the main seed only, without repeating the clustering.
- **Questions file:** none was needed, as the verifier found no misreading of the paper.
