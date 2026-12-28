The round-2 revision of `vu-2024-02` is finished, and no outcome changed or is proposed to change. The totals stay at 16 reproduced, 9 partially reproduced and 1 not reproduced. The verifier agreed with all 26 outcomes, and no finding is rated critical. The final run passed on all three notebooks (about 17 minutes), and the entry check gives 0 errors.

## Points that bore on a conclusion
- **`fig7ef-single-ventral-fiber`:**
  - I withdrew the statement that "medial" does not hold. The two effective fibers that can be placed fit the paper's sentence that most of the others lie further forward and closer to the midline.
  - The trial numbers in the Figure S7B legend show which OptoD1_10 fibers the paper kept (1, 12, 13, 44 and 49). They also tie its printed p = 0.012 to fiber 13.
  - I removed `seed_sensitive`, because the 5-million-draw test that decides the outcome gives the same answer under all five seeds.
- **`figs5-isosbestic-no-pattern`:**
  - The text now says the light sits on the threshold, and that the paper's own estimates (ratios 0.4985 and 0.6624) would give partially reproduced.
  - The argument that the criterion could hardly be met now applies to the tone only.
- **`figs4eh-patterns-not-movement`:** the text now says the whole claim would be reproduced if the mean before each stimulus were subtracted.

## Other corrections
- **Smaller points:** I fixed the DL29 and DL30 wording, the Figure 3 sentence, the README run times, and the cells named in findings 2, 4 and 5. Finding 21 no longer says the left-out fibers are unknown.
- **Record:** round 2 is recorded, and the three omissions the verifier noted in my round-1 reasons are filled in.
- **Zenodo reader:** one full run failed when Zenodo dropped a connection. `zenodo.py` now retries that error, and I tested the fix.
- **New question for a reader:** the claims file's header implies that DL18's other 30 tones were not 12 kHz, and I found nothing in the paper that says so.

## Not done
- **`figs1-no-tissue-damage` is not marked as assumed.** Two t tests and the paper's own interval rule give the same outcome as my rank test, so it does not depend on that choice.
- **Fiber locations:** the position of fiber 13 can't be checked, because its table is not in the deposit. The paper also gives no boundary for the "posterior medial striatum", so I did not test whether the other two fibers lie in it.
- **MATLAB comparison:** still not run, and the lower single-trial agreement in DL18 is still unexplained.
