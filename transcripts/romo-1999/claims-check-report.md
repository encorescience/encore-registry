I checked all the claims against the paper and corrected eight, added one, and marked the file **ready for an attempt**.

**Checker, after my edits:** `claims/romo-1999.yaml: 23 claims, 23 quotes, 0 statistical values, 0 problems`

The expected values match the paper. I read the per cent correct values and frequencies in Figure 1b and 1c, and the counts in Figure 3g, from enlarged renders of the PDF.

**Changes, by claim**
- **`fig1b-seta-performance`**: I removed "well" from the statement, because the paper gives only the numbers.
- **`fig2-example-neurons`**: the criterion now says the positive example has a 6-s delay and the negative one a 3-s delay.
- **`fig3g-signal-time-course`** (two changes):
  - The file said the drawn steps are about 0.1 s wide, but they measure 0.05 s. The main bin is now 0.05 s, with 0.1 s as the variant.
  - The expected shares are out of the 260 set A neurons, so they now decide only the set A reading. The reading with all neurons can reach only "partially reproduced".
- **`setb-timing-groups`**: the file said the Figure 3c and 3d examples settle the one-time-point rule. They show only that signal throughout a second was not required, so I reworded it.
- **`setb-monotonic-fraction`**: a firing rate selection that the paper does not describe was listed as a reading. It is now a variant that does not decide the outcome.
- **`shuffle-false-positive-rate`**: that the 318 shuffled neurons come from set A is now stated as inferred from the matching number.
- **`inferior-convexity-only`, `s1-no-delay-response`**: the monotonic test is now named as a stand-in narrower than the paper's "responded", so an outcome from it rests on an assumption. The first also gained a missing "not reproduced" outcome.
- **`setab-similar-responses`** (new): the paper says set B responses were "very similar" to set A responses, and no claim covered that.

**What remains open**
- The paper does not fix the slope test, the degrees of freedom, the handling of zero s.e.m. or the use of error trials. The criteria name the readings.
- "Approximately linear" (soft sigmoid) and "many" (time-dependent neurons) have no numerical rule in the paper. The marks used are the reader's and are labelled so.
- The bounds for partial outcomes, and the 19-point bound in the new claim, are also the reader's.
- The set B monkey is not identified, and the "task-related" judgement made during recording cannot be repeated.

Nothing was committed or pushed, and I did not look at the dataset's data.
