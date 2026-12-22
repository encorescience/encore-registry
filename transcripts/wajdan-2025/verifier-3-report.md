# Verifier report, round 3: wajdan-2025-01

The attempt record has one claim with a `proposed` outcome: `table2-pig-detection`. Its outcome is `partially_reproduced` and the proposal is `reproduced`. No other claim has a proposal, so this report covers that claim only.

| Claim id | Proposed outcome | Agree | My outcome | Reason |
|---|---|---|---|---|
| table2-pig-detection | reproduced | **No** | partially_reproduced | Cell 34 of the re-executed notebook prints `Readings with every value within: [] \| both pig rates below the canine rates: True` and then `Outcome under the criterion: partially reproduced`. The proposal rests on numbers that appear nowhere in the notebook's outputs. Details below. |

## Why I disagree

**1. The numbers come from a run that is not in the notebook.** The proposal cites MVO and MVC true detections of 79.69 and 81.08%, false detections of 20.14 and 15.89% under reading (1b), and errors of 15.56 and 14.67 ms. The cell 35 markdown and the record's `measured` list give the same values. The re-executed cell 34 prints different values for the pig All row:

| Value | Cell 34 prints | Paper's value and tolerance | Within? |
|---|---|---|---|
| MVO true | 80.20% | 82.4 ± 8.24 | yes |
| MVC true | 78.84% | 79.9 ± 7.99 | yes |
| MVO false, (1a) | 16.44% | 20.2 ± 2.02 | no |
| MVO false, (1b) | 18.20% | 20.2 ± 2.02 | yes |
| MVC false, (1a) | 11.57% | 17.5 ± 1.75 | no |
| MVC false, (1b) | 12.93% | 17.5 ± 1.75 | no |
| MAE | 15.77 and 14.30 ms | 15 ± 1.5 | yes |
| SD of signed errors | 18.93 and 17.42 ms | 18 ± 1.8 | yes |

- Under every reading, the MVC false detection rate is outside tolerance by about 3 to 4 points. The table that cell 34 prints shows `MVC_false False` for all four readings.
- Only the true detection rates hold under every reading, so the claims file's criterion gives partially reproduced, as cell 34 prints.

**2. The choice of reading is not the problem.** The claims file lets the reproduced condition hold "under one reading", and readings (1b) and (2b) are defined there (table1-canine-detection, (1) and (2)). Taking the most favourable reading is therefore allowed. Cell 32 defines `all_row_readings`, which applies the 10% tolerance and checks every value, and cell 34 adds the condition that both pig rates are below the canine ones. Both follow the criterion as written. The proposal fails only because, in this run, no reading meets the condition.

**3. The seed results in the record don't match the re-executed seed notebooks.**
- The record says all four further seeds give partial, with MVC false detections of 14.16, 12.43, 12.77 and 13.40% under (1a).
- The seed notebooks print 14.73 and 12.61% (`seeds_1`, cell 5) and 13.28 and 12.05% (`seeds_2`, cell 5).
- Their outcomes are R, P, P, P: seed+1000 gives reproduced.
- So across the five re-executed runs, one gives reproduced (seed+1000) and four give partial, including the main seed. The claim is seed-sensitive, so its `seed_sensitive: true` flag is correct. But by the rules of the record, the main seed decides the outcome, and in the recorded notebook the main seed gives partial.

## Problems beyond this claim

- **The same seed does not give the same numbers.** The README says that pinning the network code to AVX2 (cell 1 prints the pins: `ATEN_CPU_CAPABILITY avx2`, `MKL_CBWR AVX2,STRICT`) makes two runs on one machine give the same numbers. These outputs contradict that. Under the same seed, the author's run and this re-execution differ.
  - This is the third main-seed run to differ: in round 2, MVC false detections were 14.00 and 15.36%; the author's run had 14.41 and 15.89%; this run has 11.57 and 12.93%.
  - Since the outcome of this claim depends on 0.14 points of MVC false detections, a proposal to change it cannot rest on a single run that does not repeat.
- **The markdown and record were not updated to match the outputs.** This affects other claims too; I note it but have not judged them here:
  - Cell 33 gives the canine rates as 94.15 and 95.02%; cell 32 prints 94.21 and 94.66%.
  - Cell 35 lists six pig rows that sit closer to Table 2 with the columns swapped (baseline cc, esmolol, ischemia, ischemiadob, loading, unloading). Cell 34 prints a different six: baseline(cc), dobutamine, esmolol, ischemiadob, niprid, unloading.
  - Cell 35 and the record give ischemia with dobutamine as 63.7 and 34.8%; cell 34 prints 61.5 and 33.7%.
  - The record's notes for poor-detection-few-cases give pig dobutamine MVO as 82.7%; cell 34 prints 87.5%.
- **The claims file reads the paper correctly here.** The statement says 159 sequences; cell 34 scores 155, because the two duplicated pig recordings (four files) are left out, and the record discloses this. I found no misreading of the paper in this claim.
