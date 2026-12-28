No outcomes changed in this round: 7 claims are reproduced and 1 is partially reproduced, and the verifier agreed with all 8. The entry re-ran cleanly (40 s, 0 check errors), and round 1 is recorded under `verifications`. Nothing is committed.

**Corrected**
- **R can be pinned:** the notebook and record said it could not, which was wrong. The paper's own software, coxme 2.2.22, now runs inside the notebook from a pinned environment (`coxme_fits.R`, `r-environment.txt`).
- **Table 1's scale (problem 1):** coding regime and sex as ordered factors is now described as a likely explanation and an inference. If it holds, the paper's large-to-small hazard ratio would be 2.16, not 1.723. The partial outcome stands because the criterion fixes the scale.
- **Sex coding (problem 5):** reading code 0 as female is now recorded as a deviation. The notes say that swapping the labels would make the last-survivor claim partially reproduced.
- **Replicates (problem 8):** the conclusion now says the evidence within each replicate shows direction only.

**Added, as the verifier asked**
- **coxme fits (problems 2 and 3):** all 16 fits of the selection effect have p < 0.05 and a coefficient outside the tolerance, so the outcome is the same. Selection coefficients differ from the Python version by at most 0.003. coxme's default `sparse` setting moves the main coefficient only from 0.841 to 0.840, and only when the individual term is written first.
- **Ordered-factor fits in coxme:** these give 0.541 to 0.595, against 0.544 in Table 1.
- **Individual variance (problem 4):** the data allow Table 1's 0.4809, but no value tried from 0 to 4 brings the coefficient within tolerance.
- **Proportional hazards (problem 7):** the tests find no departure for selection (p from 0.477 to 0.880).

**Not done**
- **Proportional hazards on the mixed model:** R's `cox.zph` crashes on coxme fits here, so the test uses models without random effects, one of them stratified by replicate.
- **Question for a reader:** I filed none, because the verifier found no misreading that changes an outcome. The coding behind Table 1 remains a question for the paper's authors.
- **Figure 1:** it could not be compared, as the supplied text has only its legend.
- **Absent IDs (problem 6):** no change was needed.
