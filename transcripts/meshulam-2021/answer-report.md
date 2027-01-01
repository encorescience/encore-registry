There was one question. It is answered, and the claims file changed.

**`expert-exam-scores`: should the experts' s.d. use n in the denominator?** Yes. I changed the criterion only; the statement, source, quote and expected values already match the paper.

- **What was wrong:** the criterion used n - 1, borrowed from `behavior.ipynb`, which computes that s.d. for the students only. Neither the paper nor the code I read says how the expert s.d. was taken.
- **Why n:** question scores are means of two raters in steps of 0.5, so exam totals can only be multiples of 100/96. Among all sets of four such totals with the printed median (85.4) and range (69–100), none gives an s.d. of 14.2 with n - 1; the nearest are 14.1 and 14.5. Exactly one set gives 14.2 with n.
- **Assumption:** this takes the experts to have been scored in the same 0.5 steps as the students, and the answer says so.
- **Independence from the data:** the change rests on the paper's printed numbers, not on the dataset result cited in the question.
- **Now in the file:** the s.d. with n is judged, and n - 1 is reported as a variant. The students' s.d. in `fig1b-exam-gains` stays at n - 1, because the notebook's 17.06 matches the reported 17.1.

`tools/claims_check.py` against the paper's text finds 0 problems (29 claims, 26 quotes). I did not open the dataset or the attempt's notebooks, and nothing was committed.
