I've worked through every point in the round-1 report. One outcome changed, and the final clean run passes with no check errors (10.5 min). Nothing is committed.

**Outcome changes**
- **fig7a-v1-inactivation-impairs-vision** goes from partially reproduced to reproduced, still marked as resting on an assumption.
  - The authors' script in the dataset, `PsychometricCurves_V1PPC_Inhibition.m`, sets response rates of 0 and 1 to 1/50 and 49/50 before fitting. My first version left that step out.
  - With the step in, the criterion is met under both session selections, both fits and both priors. Auditory Bayes factors range from 0.155 to 0.643, so the prior scale no longer decides the outcome.
  - The script's own session selection is now a second reading. It picks 28 sessions (25 and 24 with enough trials), not the paper's 19, and the power filter removes none.
  - The maximal-change Cohen's d is below tolerance under every reading.
- **fig5-tca-components** and **fig9b-history-predicts-choice**: I kept both as partially reproduced, where the verifier gives not reproduced, and recorded the disagreement.
  - fig5: auditory and hit components and the peak order hold; only the visual components fall short.
  - fig9b: the current stimulus and trial number hold under every seed; sensory history fails.

**Added or corrected**
- **One-sided Bayes factor**: fixed the underflow the verifier found, and a small error in the factor itself (it now matches direct integration). The responsiveness fractions did not change.
- **Choice model**: the notebook now prints the scikit-learn version (1.10.0, where `l1_ratio` sets the elastic net). It counts convergence warnings (0 of 20,160 fits), uses tighter solver settings, and counts animals whose chosen penalty falls back to null level.
- **fig9b result**: now says the dataset holds about 31% of the paper's trials, which alone could make the effects smaller.
- **V1 analysis**: the notebook now shows:
  - the light lasts until the response (median 32 ms after the first lick);
  - power and early and late trials per session;
  - per-session d' tables, with all 448 fits converged;
  - where the outlier d' of 8.21 comes from (one least-squares table).
- **Smaller requests**:
  - a mouse-by-levels crosstab: no trained mouse has a psychometric session;
  - units per session: counting presence over the whole session also gives 428 and 214, so the cause of the shortfall is still unknown;
  - no hit has a reaction time under 100 ms;
  - the total runtime is printed: one seed of the encoding model would push the notebook to about 61 minutes, so fig3 stays blocked;
  - I corrected the header's claim that the dataset holds no behaviour-only sessions.
- **Information for blocked claims**: these stay blocked, but the notebook now shows partial results.
  - table1: the observed decoding medians for four contrasts are 0.777, 0.720, 0.695 and 0.732, against the paper's 0.741, 0.665, 0.697 and 0.734.
  - fig6: on the 40 PPC and 76 V1 units in the dataset, 36 of 40 PPC units fire less under light, and V1 rises slightly (Cohen's d 0.28, Bayes factor 1.87).
- **Record**: round 1 is under `verifications`, two finding statements are rewritten, and the README, summary and runtime are updated.

**Not done**
- table1 stays blocked because it depends on fig4, which is blocked; its shuffled medians and the two stimulus-identity contrasts were not run.
- The fig6 depth comparison was not run.
- The verifier reported no place where the claims file misreads the paper, so I added no questions.
- The repository root has untracked files I did not create (`.bashrc`, `.gitconfig`, `.mcp.json`, `.idea`, `.vscode`, `scripts` and others). I left them alone; they should be kept out of the commit.
