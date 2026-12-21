The file is ready for an attempt. I made eight corrections and left three problems open. Nothing is committed and only `claims/gado-2025.yaml` was edited.

**Checker:** `claims/gado-2025.yaml: 36 claims, 35 quotes, 50 statistical values, 0 problems`. It also passed before my edits (49 values then; I added one).

I checked every claim against the paper and the supplement. I also checked the method details the criteria take from the first author's code repository (github.com/sabrinagado/virtualvisit, commit 67bbbad). Most of them match the code. The ones that don't are fixed below.

**Changes, by claim**
- **Header, `supp-hr-phase`, `supp-scl-phase`, `supp-pupil-phase`:** the supplement prints Figures and Tables S1 to S11, not S12. The physiology figure the text calls "Figure S12" is printed as Figure S11. Header and sources corrected.
- **`acq-hr-exp1`, `acq-hr-exp2`:** the Methods say repeated-measures ANCOVA, but the code fits an ordinary regression in which "(1|VP)" is not a random effect. Where the two disagree the protocol follows the Methods, so the repeated-measures reading is now the one judged and the code's version is shown as a variant.
- **`acq-scr-none`, `acq-physio-no-spai`:** absence was judged on the code's version. The protocol judges absence on the paper's test as written, so these now use the repeated-measures reading too. I also named how a participant left with only one interaction enters the model.
- **`acq-pupil`:** the claim said a cluster spans "almost the whole interaction" in both experiments. The paper says that for Experiment 1 only. Statement and criterion corrected. The "more than half the window" cut-off is now labelled as a choice the paper does not make.
- **`test-shifts-roi`:** "the reverse of the acquisition phase" now applies to Experiment 1 only. Experiment 2 had no such effect in the acquisition phase (Table S3, p = .291).
- **`dist-exp2-spai-ns`:** the statement said "nor any other effect", which contradicts the significant condition effect in `dist-exp2-condition`. It now names the condition by social anxiety interaction, which is what the criterion tests.
- **`clicks-exp1`:** the claim said the code leaves out participant–agent pairs with no clicks and listed this as open. The code actually fills those pairs with 0, which also fits the reported df (1, 46). The open detail is removed.
- **`supp-scl-phase`:** added the Experiment 1 test-phase comparison of friendly and unfriendly, t(110.09) = 0.99, p = .326. The supplement reports it in the same paragraph.

**Open**
- **Code source:** the paper says its code is on OSF (osf.io/mc85y). I listed the project's file names (no file opened) and it holds no code. The criteria take many details from the author's GitHub repository, which the paper does not link. The protocol only names code the paper links, so whether that repository may settle these details is unresolved.
- **`physio-data-quality`:** its tolerances are 10% of each reported SD, which is not the paper's choice. I kept them because the protocol default (10% of a mean near 99%) could not fail.
- **Comparisons with the neutral agent:** the Discussion says the unfriendly agent was rated least likeable and feared more than the neutral one. The paper reports no test for this, so I added no claim.
