**Verifier report, round 3**

The attempt record has 16 outcomes, and two carry a `proposed` change. I agree with both. Cell indices are those of `ica_learning_rate.ipynb` unless stated. I did not re-run any notebook or download the dataset.

| Claim id | Proposed outcome | Agree | Different outcome | Reason |
|---|---|---|---|---|
| fig4-da-variability-reduced | not_reproduced (recorded: partially_reproduced) | **Yes** | None | Cell 9, claim's seed. SZ is lower and both means are in tolerance under both filters: 0.1290 / 0.1007 with (a), 0.1310 / 0.1012 with (b). The unadjusted p is 0.0821 (a) and 0.0541 (b); the adjusted p is 0.1747 and 0.1623. "Partially" needs an unadjusted p below 0.05, so the criterion gives not reproduced under both readings (cell 10). |
| fig4-vn-tendency | partially_reproduced (recorded: reproduced) | **Yes, as assumed and seed sensitive** | None under (a); (b) would give reproduced | Cell 9, claim's seed, filter (a). SZ is lower, with p = 0.0258 and adjusted p = 0.1549. The SZ mean, 0.1086, is in tolerance. The HC mean, 0.1436, is above the limit of 0.1429. This is the criterion's "partially" case (cell 10). With (b) the means are 0.1355 / 0.1051 and p = 0.0291, which gives reproduced. |

**The learning-rate correction**

- **It is justified by the source.** I read the public code.
  - `pop_runica.m` passes `'lrate', 0.001` to `runica` at line 419 of tag eeglab2021.0. It does the same at line 412 of tag eeglab2020.0, so the EEGLAB version does not matter.
  - The authors' `script_00_preproc_ec_mara.m` (line 84) calls `pop_runica` with `'extended',1` and sets no learning rate.
  - The claims file says to follow the code's ICA algorithm.
- **I see no sign that it was chosen for the result.**
  - The value comes from the source, not from a search.
  - The seeds, epochs and criteria are unchanged.
  - Both changes move away from the paper.
  - All 14 ICA-dependent claims were repeated, not only these two.
- **The numbers derive from the data.** Cell 3 recomputes all 61 participants from the raw epochs, and cells 4 and 9 compute the statistics from that. The recorded outcomes are hard-coded in cell 10 only for comparison. No filter (a) or (b) ICA run reached the step limit (cell 6).
- **One further change is not mentioned in the reasons.** The restart factor after a blow-up also went from 0.8 to 0.9 (`runica` and `_infomax` in `ei_slopes.py`). This matches `runica.m`, line 174, so it is a correction too. The record should say so.

**Points to add to the DA reason**

1. **The selected test changed, and this is not disclosed.**
   - In the main notebook (cell 57), DA at the claim's seed used a t-test under both filters (p = 0.0242 and 0.0305).
   - Cell 9 does not print the test for DA, VN or SM. The printed DA p-values are all values the Mann-Whitney test can take at these group sizes, so I infer it was selected in every DA run.
   - The paper reports a t-test here. The claims file's rule (G) lets the Lilliefors test decide, so the criterion is applied as written.
   - The group means barely moved, so part of the change may come from the test switch. The notebook should print the selected test and show the t-test beside it. That would not change the outcome under the criterion.
2. **The result is close and depends on the seed.**
   - Over the five seeds of (a), three give not reproduced and two give partially reproduced (p = 0.0278 and 0.0412).
   - The adjusted p is never below 0.05, so no run gives reproduced.

**Points to add to the VN reason**

1. **"Partially" rests on the claim's seed alone.** The five seeds of (a) give partially, not, reproduced, not and not (cell 10). The HC mean is out of tolerance only at the claim's seed; at the other four it is 0.1360 to 0.1390. The most common outcome over the seeds is therefore not reproduced. The claim's seed was fixed beforehand and decides, so I keep "partially", but the record should list the five outcomes and not only the p-values.
2. **Reading (a) was not picked for this claim.** It was already adopted for fig4-topography in round 2, and here it gives the less favorable outcome. If the change is accepted, set `assumed: true` and add the reading to the deviations, with the statement that (b) gives reproduced.

**Applies to both**

- **Filter (b) has only one seed at the corrected rate.** The main notebook has five. The seed sensitivity of (b) is therefore unknown, and the record should say so.
- **Fields to update if the changes are accepted:**
  - `measured`: 0.1290 and 0.1007 for DA, 0.1436 and 0.1086 for VN.
  - `notebook` and `output`: these should point to `ica_learning_rate.ipynb`.
  - The outcome tables in the README and the main notebook, and the conclusions in main-notebook cells 58 and 61.
- **What the outcomes mean.** They describe this attempt's preprocessing of the raw EEG. The authors' preprocessed EEG still gives the paper's DA and VN results (main notebook, cells 57 and 60). The DA change should not be presented as evidence against the paper's finding.

I found no place where the claims file misreads the paper on these two claims.
