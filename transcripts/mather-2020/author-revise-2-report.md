The round-2 revision of `mather-2020-01` is finished. No outcome changed and none is proposed: 30 claims are reproduced, 3 partially reproduced and 3 blocked, and the verifier agreed with all 36. The final clean run passes in 20 minutes with 0 check errors, and its numbers match the text. Nothing is committed.

## The new run differs from the one the verifier read
- **Different solution:** the tensor ICA (the brain-network decomposition) settled on slightly different solutions this time, so all the network numbers are updated.
- **Older women load less (`fig6b-older-lower-fpn`):** p = .002 under four seeds and .075 under seed +3000. That seed is the only one of the 15 starts that meets MELODIC's convergence tolerances. The claim stays reproduced under its own seed and stays marked seed-sensitive.
- **Withdrawn explanation:** I had blamed the one-thread limit for the differences between runs. That was wrong, because the limit is in place here too. Small differences between machines are the likely cause, but I did not show it.

## Corrected
- **Component picked over the whole image:** results are now stated for all five seeds, and the handgrip sentences are limited to the component picked in the brain mask.
- **LC connectivity:** 27 of the 30 versions are different, not 30. The two identical masks are a coincidence of the 20% threshold. Six of the 27 show an effect with p < .05.
- **Smaller fixes:** the smallest cell has 13 women, not 14. Several rounded values and the reason for the accuracy claim are corrected, and the summary names the three printed results that do not come out.

## Added
- Both sets of regressors under all five seeds.
- F values for the raw pupil traces, and the time span of the run-2 traces.
- A check of participant pupil means against the authors' columns; they match.
- The authors' own table defines the oddball-evoked response as oddball minus standard, which supports the assumption behind `fig7c-lc-contrast-pupil`.

## Not changed, and why
- **Item 10 (handgrip table):** I kept the sentence. The table does have a rest value for each cycle; my printout had left those columns out and now shows them.
- **Critical finding (sub-108's duplicated run):** the verifier agreed, so the rating stays. I did not check version 1.0.0.
- **Questions for a reader:** none added, as the verifier found no misreading that changes a criterion.
