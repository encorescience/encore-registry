Round 2 is answered for `widge-2019-01`: no outcome changed and none is proposed for change. The counts stay at 17 reproduced, 7 partially reproduced, 8 not reproduced and 7 blocked. The final clean run passed in 27 minutes and the entry check gives 0 errors. Nothing is committed or pushed.

**Added to the analysis**
- **Seeds:** every variant now runs under the first seed of the claim it is compared with. This removes the mix-up of seed and variant effects the verifier found (2a).
- **Ratings:** leaving them out changes no outcome under the first seed, so the old statement that it changed two outcomes is gone. Across all five seeds it differs from the main analysis twice, once each in `fig3ef` and `figs3`.
- **Registration of sub-01:** I ran the first registration on the main mesh with nothing else changed, under five seeds. It gives not reproduced for both `figs3` and `fig4g` under four of the five seeds.
    - The registration does account for the outcome changes made in round 1, although the outputs shown then did not support that.
    - The notebook and README now say that these two outcomes rest on the corrected registration.

**Corrected**
- **Conclusions and notes:** 14 were rewritten to match the new numbers, along with section 9 and the Summary. For example, `figs2cd` now says 6 of 8 subjects, not 7.
- **Findings:**
    - Finding 3 names the cell that shows the 20-degree turn.
    - Finding 7 cites the place in the paper's code, which I checked.
    - Finding 8 covers all 160 label files, of which 142 have zero coordinates.
    - Finding 9 is now an inconsistency in the paper, which gives two lengths for the resting recordings.
    - Finding 10 names the claim that moves away from the paper.
- **Record:** round 2 is entered for all 39 claims, and the two omissions the verifier noted in round 1 are filled in.
- **README:** the MRI count (ten subjects) and the run time are fixed.

**Not done, and why**
- **Reader questions:** none were added, because the verifier found no misreading that bears on an outcome.
- **Critical findings:** none are recorded, because no finding is rated critical.
- **Two statements the outputs cannot show:** these are when the round-1 changes were decided, and that MNE-Python 1.13 differs between processors. The record now says so.
- **Other variants:** the head-model, mapping and without-sub-01 variants run under one seed per claim only. Five seeds for every variant would have brought the notebook to an estimated 45 minutes or more.
