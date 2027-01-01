The round 1 revision for `mascalchi-2018-01` is done, and no outcomes changed. The verifier agreed with all 16, and they stand at 10 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. The clean run passed in 36 minutes, `entry.py check` gives 0 errors, and every conclusion matches the new outputs. Nothing is committed.

## Problem I found while re-running
The numbers depended on the processor. OpenBLAS (the linear algebra library) picks different code for each CPU, which slightly shifts the brain mask and the registrations. I fixed that choice, so some numbers differ slightly from those the verifier saw.

The notebook now processes the patients a second time with another OpenBLAS setting to show the spread. Two results sit close enough to a limit to cross it:
- **MD rate under M5 (c):** 0.0241 in the main run and 0.0238 in the second, against a limit of 0.0240. The second value would make it reproduced.
- **SRM under M5 (a):** 1.34 in the main run and 1.29 in the second, which is inside the tolerance.

## What changed for the verifier's points
- **Choice of M5 (c):** it is now stated before the tests as a post-hoc departure from the claims file's main reading, and applied to every claim. A table gives every outcome under both readings; only the peak locations and the SRM differ. `sub-SCA203` is the patient whose peak falls at 0.
- **Masks:** raw and corrected p-values are added for three cuts for CSF. The MD rate claim would be partially reproduced, reproduced or not reproduced depending on the cut, so it is now called not robust. The extra AD and RD rates are described as not being evidence against the paper.
- **Excluded subjects:** with all four incompletely scanned subjects left out, the AD rate is not significant in any correction family. RD stays significant only in family (b) of the main reading.
- **SRM:** it is now called weak evidence, with resampling and leave-one-out ranges under both readings.
- **Differences between visits:** leaving out voxels with no value keeps the group difference in MD change.
- **Other outputs:** I added region outlines for all 50 sessions, whether p < 0.001 is met for each group-difference claim, and notes on when the choices were made. The helper had overstated how often the second noise level drops measurements, and that is corrected.
- **Segmentation:** the port agrees with the official SynthSeg on three scans (Dice 0.985 to 0.990 for the brainstem-cerebellum). I ran this outside the notebook, and the record says so.

## Not done, and why
- **No reader question:** the verifier found no misreading in the claims file.
- **Tolerances unchanged:** they follow the claims file.
- **Official SynthSeg comparison:** it covers three scans, not all 50, and is not part of the entry.

## Needs your attention
- **Possible names in the image headers:** my first report said that free-text header fields in the public images appear to contain people's names. I kept this out of the record and the notebook. OpenNeuro and the data owner should be told privately, and the first author transcript, which prints some of those values, should be redacted.
- **Miscount in my first report:** it said 9 claims were reproduced, but the record had 10 then as well.
