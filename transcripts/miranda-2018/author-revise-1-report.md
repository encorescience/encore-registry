I've addressed all ten points in the round-1 report. Two outcomes changed, both to the verifier's outcome. The entry re-runs cleanly with `python tools/entry.py all entries/miranda-2018` (about 7 minutes), and the record passes `tools/entry.py check`.

**Outcomes changed**
- **tables2-x-y-profiles**: not reproduced → partially reproduced. The verifier was right that Table S2's p-values come from the normal approximation without continuity correction, not the exact test the notebook used. The cell now uses that approximation and prints the Z and p that the paper's W values give, which match the table. Under all four readings the significant tasks are ellipse, ν = 4/3 and Boston capitals: one more than the paper's two. The exact test is still shown as a variant.
- **fig6a-friedman**: not reproduced → partially reproduced. p < 0.05 holds under every reading; only χ² falls short, by 0.20 under the main reading. The criterion defines no partial result, so the protocol's definition decides: the effect is present but weaker. It still rests on the main reading: nine of the ten readings give partial and one gives reproduced.

The other 17 outcomes are unchanged, and the verifier agreed with all of them.

**Added or corrected**
- **Position scale (point 5)**: a new data check compares the 1D-with-targets displacements with the ruler's 2.5 cm marks. They line up at a scale factor of 1.01 to 1.02 and not near 1.3. So the positions are in true metres, and the ellipses drawn were larger than the paper states. I reworded finding 5 to say this.
- **Noise simulation (point 2)**: a new sweep runs three element durations, two gap ranges and four peak rules (every local maximum, or a minimum prominence of 5, 10 or 25%).
  - Every part of the claim holds for 0.25 s elements with any prominence rule, and for 0.5 s elements with the 25% rule.
  - The peaks part fails for 1 s elements and under the local-maximum rule.
  - I kept the local-maximum rule as the main reading: it is MATLAB `findpeaks`' default, the authors processed the data in MATLAB, and the supplement reports spurious peaks appearing as noise grew. It is recorded as an assumption, and the outcome stays partially reproduced.
- **Rounding (point 3)**: comparisons now allow for floating-point rounding. The files'-X variant in fig1c (2.2, on the bound) now counts as inside. No main outcome moved.
- **Units of K (point 4)**: K is judged with D in m only. The text says the cm and mm "matches" come only from shrinking K towards 0 inside tolerances whose SD exceeds the mean.
- **Smaller points**:
  - The header now says the per-subject mean governs where the two O6 readings disagree (point 6).
  - The Conover conclusion now states two parts of the claim the criterion doesn't test. Here 31 of 66 other pairs differ, against about 16 in Table S1 as the verifier read it. The 1D-with-targets vs. 1D-without p is 1.2E-7 here, against the paper's 0.02 (point 7).
  - The notes now say the sternum-relative reading can't be run either (point 9).
  - The notes give the narrow margins (point 10).
  - The full per-subject tables of regression r and K are now printed.
- **Question for a reader (point 8)**: for fig6bc-scaling-range, the claim's expected values and its criterion disagree. I added this to `questions/miranda-2018.yaml` and gave the result under the expected values (3 of 4 ends match). The claim is still judged by the criterion.
- **Record**: the round-1 verifications are recorded for all 19 claims, with the verifier's reasons in its own words and my responses.

**Not done**
- No findings are rated critical, so there are no finding reviews to record.
- I did not check the verifier's count of significant pairs in Table S1: the text extraction of that table is garbled and no PDF renderer was available. The record credits the count to the verifier.
- Nothing is committed, as instructed.
