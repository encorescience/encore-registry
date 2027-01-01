The round 2 revision is finished. No recorded outcome changed, and I propose one change for a third verification round. Both notebooks pass from a clean environment, and the entry check gives 0 errors. Nothing is committed.

## Outcomes
- **Counts:** still 19 reproduced, 5 partially reproduced, 7 not reproduced and 1 blocked.
- **Proposed change:** `fig4b-pbv-ppc`, from not reproduced to reproduced. The verifier was right that one voxel in the left superior parietal lobule passes (T 3.56), and my text saying none did was wrong. By the letter of the criterion that is enough, but the support is close to nothing, and the record says so.
- **Where I differ from the verifier:** they thought this outcome depended on the model fit. The voxel passes at all five other learning rates I tried from 0.50 to 0.61, including the 0.529 in the old text. I therefore did not mark it as sensitive to the fit.

## Corrected
- **Cause of the mismatch:** the fitted learning rate depended on the processor's linear-algebra kernels, 0.545 on some and 0.529 on others. The notebooks now fix the kernels. The re-run gives the numbers the verifier read, apart from rounding in the last digits.
- **Text and numbers:** I corrected the wrong statements and stale numbers the report listed, in the conclusions, notes, `measured` values and round 1 responses.
- **Critical finding 23 (event clock):** kept as critical, as the verifier agreed, with the statement narrowed as they asked.

## Added
- **Learning-rate check:** it replaces the empty seed check. Every imaging outcome holds from 0.50 to 0.61.
- **How loosely the bids fix the learning rate:** the best fit found is at 0.585, just outside the tolerance for `table1-best-model`. The outcome stands on the paper's own fitting method. This is also a new finding, number 24.
- **`dl-simulation-resembles-human-bids`:** more fragile than stated, since two of four alternative fits fail.
- **Parietal models:** the ones missing without unwarping are now shown, with the same result.
- **Clock check on `sub-20`:** its images do not settle the question.

## Not done
- **Comparison with SPM12's own output:** SPM12 needs MATLAB, so this is still untested, and the entry says so.
- **Readout time:** its size still cannot be settled from the paper or the files.
- **Questions for a reader:** none added. The only misreading the verifier reported is already in the questions file.
- **Site tests:** I could not run the repository's own tests because `pytest` is not installed here.
