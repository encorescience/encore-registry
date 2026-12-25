The claims file is ready for an attempt: `ready: true` is recorded under `checks`. I made eight corrections, and five points stay open.

**Checker:** `claims/lensj-2024.yaml: 53 claims, 52 quotes, 42 statistical values, 0 problems` (same result before and after my edits)

I checked every claim against the text and the figures the file relies on (Figures 1 to 5 except panels it does not use, figs. S1, S4, S6, S8). I also checked what the header says about `bz_FindRipples.m` at the cited commit, and it is correct.

**Changes**
- **Source paragraphs, 11 claims and header [P]:** Several paragraph numbers were one too high against the PDF. This affects the nine claims citing "Learning-induced changes" from paragraph 2 on, plus `fig2f-crosscorrelation` and `figs2-no-epileptiform`.
- **Header [R]:** The training samples are now said to be drawn at random, as the Results state.
- **`fig1e-hm4di-cno-decrease`:** The statement now includes the paper's "by a similar amount". The paper gives no measure of it, so it does not decide the outcome.
- **`fig4b-shuffled`:** The bound is widened from 5% to 5.5%. The mean line in Figure 4B measures about 5.5%, so the paper's own figure would have failed the old bound.
- **`fig4b-classifier-accuracy`:** Added a note that Figure 4B shows about 97.0%, against 98.7% in the text. The expected value and tolerance are unchanged.
- **`fig4c-pupil`:** Baseline recordings are now included, as the legend says. A moving mean is now a named reading of "running mean", with its 600 s window marked as an assumption.
- **`figs8c-cue-cells-participate-more`:** The fig. S8C legend appears to contradict the Results. The criterion now says so and explains why the Results are followed.

**Open**
- The paper does not explain why Figure 4B and the text disagree on both accuracies. A result near 97.0% would fall just outside the tolerance.
- `figs1c-within-session` rests on this file's own bound for "often" (half of the changes), which is a weak test.
- `fig3f-single-cells` and `figs5a-shift-each-mouse` use this file's measures, because the paper gives none.
- Figure 5B has no claim of its own, because the paper gives no test or separate statement for it. `fig5a-learning-peak` covers the related finding.
- The authors' analysis software is only inside the dataset, so it was not read. It may settle how events are defined, how frames are labelled and how shuffled accuracy is computed.

Nothing was committed or pushed.
