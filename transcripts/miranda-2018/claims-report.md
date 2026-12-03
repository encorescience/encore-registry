I did not write `claims/miranda-2018.yaml`. The Reader section says to stop and write no claims when a supplement the results rest on is missing, and here it is.

**What was read:** `paper/10.1038-s41598-018-29470-y.txt`, the version of record from Europe PMC (PMC6110807, open-access JATS, flattened). It has the main text, Results, figure legends, Table 1 and Methods. There is no PDF and no supplement. The paper's code is "available upon request", so there is no linked repository to read.

**What is missing:**
1. **The Supplementary Information.** The text names it but does not include it. The paper's statistical results are in it:
   - **Table S1:** the Conover post-hoc comparisons behind the Fig. 6A finding that one-dimensional movements without targets differ from every other task.
   - **Table S4:** the one-sample t-tests and 95% CIs of the scaling exponent α against 2/3, per task. This is the test of the paper's main finding, the two-third power law.
   - **Table S5:** the detailed values of K.
   - **Tables S2 and S3 and Figure S5:** differences in movement-element shape between axes, cited in the Discussion.
   - **Figures S1 to S3:** the robustness checks of the processing.
2. **Equations 1 to 6.** They were dropped when the XML was flattened, and with no PDF they cannot be read. Two of them define the method every criterion would need:
   - Equation 5 is the theoretical velocity profile that each movement element is correlated against.
   - Equation 4 gives the duration and displacement relation that K is derived from.
   
   Taking them from memory of Hoff's model would break the rule that every part of a criterion's method comes from the paper.

**To go ahead:** add the Supplementary Information file and the PDF (or a text with the equations intact) to `paper/`, then rerun the `claims` role. I also noticed two values that need checking against the PDF when it arrives:
- Ellipse K reads 0.43 ± 0.38 in the Results but 4.43 ± 0.38 in Table 1.
- Harvard capital K reads 7.42 ± 0.01 in the Results but 7.42E-3 ± 0.01 in Table 1.

**Counts:** 0 claims, 0 quotes, 0 statistics, 0 criteria. I named no open details or readings, since no criteria were written.
