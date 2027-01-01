The round-2 revision is finished, and no outcome changed or is proposed for change. The verifier agreed with all 33 outcomes, four of them with low confidence. The record stays at 13 reproduced, 12 partially reproduced, 6 not reproduced and 2 blocked.

The final clean run passed all three notebooks in about 70 minutes, and the entry check gives 0 errors. Every number from the previous version came out the same. In the last run `optimization_set` printed a joblib warning that a worker had stopped, but its results are identical to the run before.

**Corrected**
- **Figure 4 null:** the verifier was right. The 10 regions in permuted data come from a null scaled down by calculation, not from a longer null run.
    - A new output shows that the permuted average shrinks in voxels that are selected again, to 0.35 of its size from 250 to 4000 iterations. Longer runs also add voxels with large averages, so the brain-wide mean rises.
    - The text no longer calls the scaled null its "expected size" at 100 000 iterations. The notes, a deviation and finding 14 are corrected too.
- **Self/cross correlation:** now described as undecided at the 0.05 threshold and not as evidence of no correlation. The result with the code's order of steps (p = 0.027) is added.
- **Omitted results:** these are now in the text:
    - the code-order result for the optimization-set test;
    - the significant interoception score with motion parameters in the optimization set;
    - the 167 insula voxels without a filter.
- **README and summaries:** they now name all the assumptions, and say "every tested claim".
- **Per-subject p-values:** values no permutation reached now print as below 1/400.

**Added**
- **Session and optimization-set effects:** a new analysis of how the two overlap. In the main reading much of the set effect may be the session effect (adjusted p = 0.34 for set, 0.02 for session). The session part does not hold in one seed or in the other readings, and the text says so.
- **Movement over 3 mm:** a variant without the two optimization subjects who moved more than 3 mm. Both outcomes tested with it stay the same.
- **Finding 18:** the paper prints a 64 × 64 matrix, but its own field of view and voxel size imply 80 × 80, as in the files.

**Not done**
- Figure 4 was not run at 100 000 iterations, which is 25 times the longest run here.
- The effect of fMRIPrep's distortion correction was not tested, because that needs preprocessing again from the raw images.
- The filter, confounds and derivatives, and who the thirteenth subject was, remain questions for the paper's authors.
- No question for a reader was added, as the verifier found no misreading that changes a criterion.
- No finding is rated critical, so round 2 has no `findings` block.
