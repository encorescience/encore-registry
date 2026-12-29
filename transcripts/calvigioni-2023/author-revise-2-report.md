No recorded outcome changed, because round 2 doesn't allow it. Two changes are proposed under `proposed` for a third verification round. The entry passed `python tools/entry.py all` with 0 errors and the notebook ran in 25.3 min. Every conclusion matches the new run, and nothing is committed.

**Proposed changes**
- **fig4e-opto-modulation-genotypes:** reproduced → **partially reproduced**. The verifier noted the GLM shifts used the seed of fig4g-opto-tuning-score, not fig4e's own. I re-ran it under its own seed and that seed plus 1000 to 4000 (new cell `seeds-glm-fig4e`):
  - Under its own seed, Npy has 13.9% light-tuned units against 10.0% in Ctl (Fisher p = 0.035), so the criterion's "not Npy" fails. It fails under three of those five seeds.
  - Vglut2, Esr1 and the sound and air-puff part hold under all five.
- **fig4h-opto-clusters:** partially reproduced → **reproduced**. The verifier said the clustering features were unchecked. I checked the paper's MATLAB code: it clusters on the PCA loadings (`Feat = coef(:,1:20)`), which is also what the criterion says. My notebook had used PCA scores, and now uses the loadings.
  - With loadings, two clusters meet the 90% Vglut2/Esr1 rule (133 units at 100%, 51 at 98%). This holds with both smoothings, all five seeds and every fitted set.
  - Caveat: 2,189 units are clustered, outside the 1,770 ± 177 tolerance. With the code's own unit lists it is 1,937, which is inside.

**Other analysis changes**
- **ed9bg-state-clusters:** it uses the fig4h clusters, so its count is now nine state clusters, not eleven (7 to 13 across variants). That is still at least the five required, so the outcome holds.
- **fig4jl-pl-esr1:** the averaging window (−2.1 to 3 s instead of the criterion's −2 to 5 s) is now stated as a deviation. A −2 to 5 s variant gives the same ranking.
- **Critical finding 1 (two control mice labelled Vglut2-cre):** the verifier agreed with `critical`, and I kept it. A new cell, `finding-genotype-labels-versions`, shows the same labels and identical processed files in the version the paper cites (0.230417.1502). I also took the verifier's caution: the light response shows the two mice are not Vglut2-like, and the code's session table and the paper's 5/5 counts settle that they are controls.

**Text corrections the verifier asked for**
- The 4% duration difference was stated the wrong way round.
- The code's tuned flags equal the paper's counts only for Ctl and Vglut2; Npy and Esr1 are close.
- All 1,937 of the code's units are among the selected units; the 1,880 are those among the units the coded rule fits.
- The ORBm latency is 0.02 s at 3 s.d.
- The light power reaches 1.01, not "below 1 mW".
- The README run time is 25 min, and `runtime_minutes` is now 26.
- The `inputs` now list the `tuned_bol` and `activity_modes` files.

**Questions and record**
- I added a question to `questions/calvigioni-2023.yaml` on fig4jl: whether the criterion's summed state shift matches the paper's "mean difference of the projection". The fig4i separation question was already there.
- I updated the ed9bg question to the new count.
- Round 2 is recorded under `verifications`: all 33 claims, plus finding 1 under that round's `findings`.

**Not done**
- fig2d's type numbering is still unknown; it stays an assumption, with a question to the paper's authors.
- fig4i and fig4jl outcomes are tested on the claims file as written; a reader decides the open questions.
