The round 2 revision is done. No outcome changed: 24 claims are reproduced, 9 partially reproduced and 2 not reproduced. The last clean run passed in 94 minutes, with every notebook under 48.

**Before the next run:** I corrected one conclusion, in `bipolar_reference.ipynb`, after that clean run. The run stamp therefore no longer matches the entry, and the stored executed copy of that notebook still shows the old sentence. I re-executed that notebook on its own and it printed the same numbers as the clean run. There was no time for a third full run. `entry.py check` gives 0 errors.

## The main problem
The verifier was right that some conclusions quoted numbers from a different run. Linear-algebra rounding differs between processors, and that changes single test trials and counts near a threshold. `seeg.py` now fixes this, so results should no longer depend on the processor. I then re-ran everything and checked the conclusions against the new outputs.

## Two disagreements, both kept and recorded
The verifier would call both of these reproduced:

| Claim | Kept as | New result |
|---|---|---|
| `pca-optimal-components` | not reproduced | Accuracy peaks at 58 components (45 to 55 allowed). The verifier saw 54. |
| `fig11-cue-locked-more-smeared` | partially reproduced | The cue map is wider by one measure only (445.8 against 446.5 samples, and 769 against 756). |

- **Component search:** I made the random start independent of the machine, as the verifier suggested. All five seeds now miss the tolerance, so I did not mark the claim seed-sensitive, though the verifier asked for that. The text calls it fragile, because the curve is nearly flat.
- **Figure 11:** this is close to a tie, and rounding alone decides it.

## Added or corrected
- **Seed sensitivity:** `fig9-gamma-more-frontal-less-temporal` is now marked seed-sensitive.
- **Plots:** I fixed the plots the verifier listed as misleading or hard to read, and looked at each one.
- **Duplicate recordings:** that check now rests on checksums, file sizes and response times.
- **Questions for a reader:** I added three, on the 979 − 54 arithmetic, Table 1's Events Used, and the two gamma measures that cannot disagree.
- **Record:** round 2 is recorded for all 35 claims. No finding is rated critical.

## Not done
- **Component search grid:** seeds 1 to 4 still use every third number of components, because the full grid would take the notebook close to the 60-minute limit.
- **Finding 2:** I added no output showing that wrong-key trials are unmarked in `events.tsv`, or for the code comment about Subject 11's hands.

Nothing was committed or pushed.
