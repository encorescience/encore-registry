The round 2 revision is done and no outcome changed: 29 claims reproduced, 4 partially reproduced, 5 not reproduced and 0 blocked. The verifier agreed with all 38 outcomes, and I found no reason to propose a change. The full re-run passed, and its numbers match the previous run apart from two shifts in the third decimal. Nothing is committed.

## Corrected, bearing on a conclusion
- **`metacognitive-efficiency-uncorrelated`**: with 39 participants, one Spearman correlation is significant (0.38, p = 0.019), which would make the claim partially reproduced. The conclusion, note, Summary and README now say so.
- **`switch-against-repeat`**: the text now names the four variants that give "reproduced" and the one with the authors' physiology that gives "not reproduced". The sentences saying the atlas thresholds always agree are corrected.
- **`prespecified-rois-no-quadratic`**: the text now says that slice timing first is the order the authors used, and that the claim would be reproduced under it. The main reading keeps the order in the Methods.

## Corrected, other wording
- **Exclusion rule:** the text now says it comes from commented-out lines of `excludeSubjects.m`.
- **Runs on the 80% limit:** the new output shows four runs exactly on the limit, not two as I had written. Two of the four are in participants who are kept.
- **Smaller points:** findings 10, 15 and 16, the `rtpj-linear-interaction-survives` text, and two README sentences on the field maps and group maps.

## Outputs added
- **Exclusion code:** the relevant lines are printed, with a check that the whole block is commented out.
- **First onsets:** now given to two decimals.
- **`no-main-effect-of-task`:** the clusters found in the variants share no voxels with the seven regions.
- **`cross-classification-visibility`:** corrected p-values with 39 participants are at lowest 0.078 in pMFC and 0.057 in BA46, so neither passes.

## Critical findings
The verifier agreed that both are shown and rightly rated `critical`: the onset clocks of two participants and the participant deposited twice. Both ratings stay.

## Not done
- **Questions for a reader:** I added none. The two claims-file points in the report were already in `questions/mazor-2020.yaml` and still await an answer.
- **Imaging notebook run time:** it took 58 minutes this time, against 45 before and a limit of 60. `entry.yaml` and the README still say about fifty, because editing either would have forced another full run.
