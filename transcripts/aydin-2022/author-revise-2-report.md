The round-2 revision is done: no outcome changed, and nothing is under `proposed`. The verifier agreed with all 26, so the count stays at 17 reproduced, 6 partially reproduced and 3 not reproduced. The entry ran from a clean environment and passes its checks with 0 errors. Nothing is committed.

## Corrected
- **`fig4g` and finding 10:** I had said adding mouse M1512 doesn't change Figure 4G, which was wrong.
    - **With M1512:** the dips are 0.347 and 0.518 SD, which would make the claim partially reproduced.
    - **Other variants:** counting both ends of the dip window has the same effect. So does a variant I added, a 5 to 10 s baseline for all sessions.
    - **In the text:** all of this is now stated, and the claim is listed among the narrow margins.
- **Finding 2:** the notebook had never computed the Z-score change it quoted, and now it does. Single acquisitions change by up to 0.33 to 3.04 SD depending on the session, not 0.16 to 0.75.
- **`fig5b-calcium`:** the claim that no result could pass at this noise is gone. The text now says that none of 10,000 shuffles reached the threshold, under reading (b) only.
- **`fig2a`:** with a 1 to 10 s baseline for all sessions, the dip is 0.2335 SD, just outside the tolerance, and the text now says so.
- **`fig4af`:** the text now says that the velocity area is larger without oxygen (115%) when measured in mm/s.
- **`fig1ef`:** the bootstrap test does find a dip at 0.1%, and this is now reported.
- **Smaller fixes:** the `fig1a` threshold, the M1511 fits, finding 7 and the README's run time.

## Critical findings
- **Finding 1 (duplicated tissue pO2 trace):** the verifier agreed with `critical`. The statement now gives the size of the effect and points to the claims that show it.
- **Finding 3 (session M1449_090221):** raised from `major` to `critical`, as the verifier advised. New output shows that only one acquisition per condition shares its flow trace between the two capillary ends; in the others the flow differs by 16 to 27 RBC/s.

## Not done
- **MATLAB comparison:** whether SciPy's fits equal MATLAB's is still open, because the fits were not run in MATLAB.
- **Reader question:** none added, since the verifier found no place where the claims file misreads the paper.
- **Round-1 record:** my old reply on the calcium claim still has the overstated wording. I left it as a record of that round; the round-2 reply corrects it.
