I've answered every point in the round-1 report. No outcome changed: the verifier agreed with all four tested outcomes, and they still hold after the new analyses. The entry passes its checks and its full re-run (27 min, 6.4 GB peak). Two runs in a row gave identical numbers, and the conclusions, summary, README and record match them. Nothing is committed.

**Outcomes (unchanged)**
- **hmt-localizer-bilateral: reproduced.** All five localizer thresholds are within 10% under both FDR sets.
- **physical-clusters: partially reproduced.** The best reading now has 4 of 5 thresholds within tolerance (S1, S7, S8, S9), up from 3. S3 is outside under every reading: 4.02 to 4.39 with OLS and 4.03 to 4.70 with AR(2), against the paper's 3.01.
- **fig2b-physical-similar-pattern: reproduced.** 75 of the 192 all-run readings pass in all five subjects, the first reading among them. A subject with an empty cluster now counts as failing.
- **tables2-physical-modulation: partially reproduced.** At most 4 of the 20 values are within the paper's standard errors (6 with the session-2 runs only), against the 16 the criterion needs.

**Added in reply to the report**
- **S3 and registration (problem 1):** I added readings that use only the three session-2 runs, which need no registration between sessions. S3 still fails, with thresholds of 3.82 to 4.37 and very small clusters, so its poor session-1 registration does not explain the failure.
- **ROI proxy (problem 2):** I added a second ROI form, the largest connected cluster in each hemisphere, which gives 12 ROI readings in place of 6. I also added a figure of the ROI on the session-2 slab mean for each subject. The largest-cluster form is what brings S9 within tolerance.
- **AR(2) GLM (problem 3):** `mq.physical_glm_t_ar2` fits the AR(2) GLM. On synthetic data it agrees with the existing `ar2_glm_t` at r = 0.999999. It changes the thresholds little and changes no conclusion.
- **Empty clusters (problem 4):** `sign_ok` now fails a subject with an empty cluster.
- **Tables the verifier asked for:** per-subject values with cluster sizes and thresholds per fold for a_slab/25mm with FDR over the slab, and for S3 on session 2 alone.
- **Repeatability:** the notebook now runs with one linear-algebra thread. S3's numbers had moved from round 1 (the r of its second session-1 run went from 0.574 to 0.587, and one cluster value went from -0.14% to 0.73%). This run's two passes then gave identical numbers, but I did not check whether the thread setting is what fixed it.
- **Record:** the round is under `verifications`, with all 24 claims, the verifier's reasons in its own words, and my responses. Notes, measured values, deviations and the ROI finding are updated to the new numbers. The README is updated.
- **Question for a reader (problem 8):** in `questions/schneider-2019.yaml` I asked whether the fig2b criterion should also require the comparison with ambiguous motion. If it did, the claim would become blocked for missing button presses.

**Not done, and why**
- **Blocked reason for fig4d, figs10 and tables3:** I kept `not_runnable`. The verifier said it is not an allowed reason, but the protocol and the schema both list it. The notes now say these claims could be tested in part from an automatic segmentation of the deposited T1w and PDw images. I did not try it: I spent this revision on the tested claims, and it would also need the ROI registered to the session-1 T1w image.
- **ROI on the T1w image:** the overlay is on the session-2 slab mean, so the ROI's position on the inferior temporal sulcus is still not checked against the anatomy.
- **Problems 5 to 7** (40 s against 80 s blocks, the 5-dof difference, the localizer's dof): no change. Each is explained in the record, and the first two were already recorded as findings. I added no reader question for problem 5, because the claims file follows the paper's text there; the conflict is between the paper and its code.
