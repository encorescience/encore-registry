I've worked through round 1: no outcome changed, and the verifier's outcomes match mine on all 23 claims. The entry passes its checks and a clean run (151 s), and nothing is committed. One outcome, the gamma group by session interaction, is fragile and needs a close look in round 2.

**For round 2 to check**
- **The copied 2-back files:** the authors' own cleaning lists for sub-007 and sub-012 were made on the copied recordings, so the paper very likely counted sub-006 and sub-009 twice.
- **Sub-012's own 2-back:** about half of it survives in `sourcedata`, mostly in a MATLAB file named `.bdf`. I use it only as a variant, because it is incomplete and has no cleaning list.
- **Gamma interaction (`gamma-no-group-interaction-2back`):** I kept it as reproduced, but marked it as resting on an assumption.
  - With the two copied recordings left out, no electrode is significant.
  - With the copies in, 10 or 11 electrodes are significant; with sub-012's own recording, 11 to 15 are. Either would make it not reproduced.
- **2-back reaction times:** still not reproduced, but borderline. The interaction has p = 0.056, or 0.038 with sub-012's own recording.

**Added or corrected**
- **README exclusions:** results without sub-011's 2-back and sub-018's SART, which the README says were excluded. No outcome changes.
- **Gamma fall:** levels per participant, spectra to 100 Hz and a temporal/central split. Power falls at all frequencies above about 15 Hz, so I no longer present it as a gamma effect. Its cause is still unknown.
- **Component maps:** the channel order fits the blink component in all 124 recordings whose maps fit.
- **Local-global task:** correct rates without the four participants with missing trials, plus participant-level tests. The text now says the result is not evidence of a training effect on accuracy.
- **Smaller text fixes:**
  - Reaction times without the 1500 ms limit no longer count as support.
  - The conclusions say which results depend on leaving out the copies.
  - The session effect on correct responses is no longer described as significant in every variant.
- **Findings:** two new ones at the end of the list (the misnamed MATLAB files and the authors' use of the copies), and corrections to three existing ones.

**Not done**
- I did not test the 2-back event timing one recording at a time. The notebook says this weakens the two readings that depend on it.
- I added no question for a reader, because the verifier found no misreading of the paper that changes a criterion.
- I did not repeat the verifier's simulation of the statistical model; participant-level tests cover that point.
