The round 1 revision is done: every point in the verifier's report is answered in the notebook and the attempt record. The entry was re-run in full (45 minutes) and `python tools/entry.py all entries/rockhill-2024` reports 0 errors. Nothing is committed.

## Outcomes
The 28 claims now stand at 14 reproduced, 5 partially reproduced and 9 not reproduced.

- **One outcome changed:** `fig7b-arabic-top-three-contacts` went from not reproduced to partially reproduced. This came from an error I found, not from the report:
  - Trials exactly at the rejection threshold were kept or dropped by rounding, which is why the verifier's counts differed slightly from the record.
  - They are now always kept, as in the paper's code, so 5 of 2,191 trials are left out where earlier runs left out 9 or 10.
  - The outcome is fragile: two of five seeds and the other inter-trial window give not reproduced.
- **One disagreement recorded:** the verifier would give `fig7b-arabic-spectral-features` partially reproduced. I kept reproduced, because the protocol takes the outcome under the claim's own seed. Two of the five seeds now give it, and the text says it is fragile.
- **Newly seed-sensitive:** `fig8a-dots-frontal-robust` now changes with the seed.

## Corrected
- **Dots, left parietal lobe:** the comparison between lobes used the left lobe's best label against the other lobes' means. All six lobes are now pooled the same way. The left parietal lobe is first without postcentral cortex; with it, the right parietal lobe is first.
- **Tied contacts:** the list of tied choices stopped early in the variant that times sounds from their onset. It is now complete, and no outcome changed.
- **Assumptions:** the notebook and record now say where the definition of a significant time-frequency point and the choice of parietal lobe come from, and what changes under the alternatives.

## Added
- **Side-by-side table:** a new notebook section shows all 28 claims under the alternative readings, without sub-83, and without the contacts the paper's code lists as epileptogenic. It also lists what changes when each participant is left out.
    - Leaving out the listed contacts changes no outcome.
    - Without sub-83, the frontal-parietal-temporal network claim would be only partial.
- **Sounds timed from their onset:** the Figure 4 claims are now shown this way too. Across all claims, five outcomes would change, all towards the paper.
- **Checks the verifier asked for:** trial amplitudes, photodiode timing per trial, how often the two windows overlap, the classifier's false-positive rate on noise, and how easily large areas pass by chance.
- **Two findings:** both are questions for the paper's authors, on the epileptogenic contacts and the extent of the parietal lobe.

## Not done
- **Lobe means:** for the unrepeated inter-trial window they are given for one seed only, because that window was classified under one seed throughout.
- **Published figures:** contact names and region colours could not be compared, as the figures were not supplied.
- **Reader questions:** none added, because the verifier found no misreading in the claims file that changes a criterion.
