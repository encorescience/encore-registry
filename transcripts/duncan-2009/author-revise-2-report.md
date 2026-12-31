The round 2 revision of `duncan-2009-01` is finished. The final clean run passed in 43 minutes, the entry check gives 0 errors, and every number printed in round 1 is unchanged. Nothing is committed.

## Outcomes
**No outcome changed, and none is proposed to change.** The verifier agreed with all 32: 18 reproduced, 12 partially reproduced, 1 not reproduced and 1 blocked. It also agreed with the three `critical` ratings.

## Added
- **sub-43's events:** that subject is now processed with both passes of its events files. With the pass used first, the distances return to the first version's values (13.695 mm, and 8.67 and 7.51 mm). This confirms that those events alone changed `inter-words-distance-to-group` and `intra-peak-distance`.
- **Robustness checks:** corrected Z, the wider ventral outline and the choices of 45 of the 49 subjects now cover every imaging claim. Two results matter:
  - **`active-voxels-no-run-effect`:** the interaction for objects falls below 0.05 in 34% of the choices of 45. The conclusion now says so.
  - **`group-ventral-objects-words-equal`:** about two thirds of the choices of 45 reproduce it.
- **Smaller outputs:** the notebook now prints where the overlap rises, when each of sub-43's passes starts, and the peak memory.

## Corrected
- **Conclusions:** I fixed the sentences the verifier listed, including "in most other places objects do exceed words" and "both are just outside".
- **Dates of choices:** the text now says that no dated record shows when the adopted reading or the anatomy limits were set.
- **Findings:** 1, 2, 9 and 11 are corrected. For example, six claims depend on the open mask and filter details, not seven.
- **Round 1 record:** the verifier's reasons that had been left out are restored.

## Limits and not done
- **Group-map choices of 45 are approximate:** the full group model over the whole mask is too slow for 211,876 choices, so it ran only at the eight best voxels. For objects in the ventral region this matched the full model in 11 of 12 choices checked. The twelfth would have changed the outcome for `group-ventral-objects-words-equal`.
- **Cannot be settled from the files:** the order of the runs, which 45 subjects the paper used, and when the adopted reading was chosen.
- **Reader questions:** none added, because the verifier found no misreading of the paper in the claims file.
