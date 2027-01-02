The round-2 revision of `kobayashi-2022-01` is finished, and no outcome changed: 19 claims reproduced, 2 partially, 4 not. I proposed no changes either. The clean run passed (behaviour 55 s, imaging 56 min against a 60-minute limit), and the entry check gives 0 errors. Nothing is committed.

## New result the verifier has not seen
The verifier noted that the frontal claim depends on the group mask (which voxels enter the group test). I ran the alternative, the template's gray matter, under five seeds:

| Claim | With the template mask |
|---|---|
| `fig2b-frontal-trait` | The right PMC has P 0.0506 under the claim's own seed and passes under two of five seeds. The outcome stays partial under that seed. |
| `fig2b-mentalizing-trait` | Both regions pass under every seed, which would count as **reproduced**. |

I kept the mentalizing claim as partial. The mask in use is the first one the criterion lists, and with it the authors' deposited maps show all six regions; with the template mask they lose one. This is a judgement call, and the conclusion and the record both say so.

## Corrected
- **OFC and choices:** the "weak tendency" wording is gone. Without one participant the mean falls from 0.024 to 0.005.
- **Findings:**
  - The repeated pairs are now rated minor, as the verifier suggested.
  - The left/right mismatch is now about the paper, not the dataset.
  - The T1 images are also missing at unversioned addresses.
- **Table S1 values:** regions without a cluster are now recorded as T 0, so an automatic comparison cannot count them as matches.
- **Text:** I fixed the README's memory figure, the visual-cortex cluster counts, and which claims use the adopted reading.

## Added
- **Medial prefrontal cortex and hippocampus:** native voxel counts and the missing mask and character-count variants. None shows an effect.
- **Choice claims:** the same missing variants, plus a leave-one-out test for the OFC.
- **Plots:** I fixed all the ones the verifier listed and looked at the changed plots, a few of them only in the trial-run version.
- **Speed:** the imaging code is slightly faster, to stay within the time limit. Old and new code gave identical values side by side.

## Not done
- **Critical findings:** there are none, so that part of the round's record is empty.
- **Questions for a reader:** I added none, as the verifier found no new misreading. The two from round 1 are still open.
- **Finding 8:** it has no cell, because it lists what the paper leaves unstated.
- **Cause of the OFC failure:** still unknown, as SPM12, FSL and the T1 images are unavailable.
