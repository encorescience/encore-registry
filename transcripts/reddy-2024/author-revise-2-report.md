The reply to the round-2 report is done. No outcome changed and none is proposed for change: 18 claims are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The last full run passed in 57 minutes, the entry check gives 0 errors, and nothing is committed.

**Why the numbers differed**
- **Likely cause:** numerical libraries choose their instructions by the processor, and the rounding differences carry through to the maps. In a test on one subject, a different instruction set changed the maps.
- **Fix:** `sensory.py` now fixes the instruction set. Two full runs here gave the same results, and they match the copy the verifier read.

**Corrected**
- **Texts:** every conclusion, note and round-1 response now matches the final run. This includes the wrong statements on `m1-somatotopy`, the thalamus peaks, the putamen clusters and the foot groups in the medulla.
- **`s2-activation`:** this is now called unsettled, leaning towards reproduced. The basis for counting neighbours by faces is now AFNI's own help text, which supports it but does not settle it.
- **`right-hand-fissure-cluster`:** the conclusion says that none of the 148 voxels lies in the postcentral gyrus, so activity in the foot part of S1 is not shown.
- **`whole-brain-no-foot-brainstem`:** the 273 of 289 voxels without a 50% cerebellar label are now in the conclusion.
- **`cerebellum-right-hand-contralateral`:** only 74% of the region was tested; almost all of the rest has no data in any subject.

**Added**
- Cluster-size thresholds are given as ranges over five seeds.
- The two registration variants are now run for T2* and the single-subject claims. With the shift taken back twice, `subject-level-hand-lateralization` would be only partially reproduced, and the text says so.
- All the plots the verifier asked for are added or fixed, and I looked at each one.

**In the record**
- Round 2 is recorded for all 30 claims.
- For `s2-activation` I put `agrees: false` with no outcome. The verifier left it out of the 29 it agreed with, and "unsettled" is not an outcome the record allows.
- No finding is rated critical, so none is reviewed there.

**Not done**
- There is no comparison with AFNI, FSL or tedana, which cannot be installed here.
- Only one registration seed was run, to stay within the time limit.
- The instruction-set fix was not tested on a processor with AVX-512.
