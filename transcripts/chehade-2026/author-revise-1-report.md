I've addressed every point in round 1 and re-run the entry with `python tools/entry.py all entries/chehade-2026`. The check reports 0 errors, the notebook passes in 28 min, and every conclusion matches the new numbers. Nothing is committed.

**What changed in the outcomes**
- **supp3-pairwise-correlation-unchanged**: blocked → reproduced (assumed). The correlations are now computed and tested with a stated stand-in for the paper's R qgam model: each session's correlation quantiles go into a mixed model. Under the corrected reading (b) no test is significant. Uncorrected, three IT tests have p < 0.05.
- **fig7c-cluster-weights-diverge**: blocked → not reproduced (assumed). The stand-in for the R mgcv model is spline curves in a mixed model, without the AR1 term. Under reading (i), the group term, no cluster diverges with normalised weights. Reading (ii), the pointwise band, would meet the criterion. I adopted (i) because it is what the Source Data reports, and because without AR1 the bands are too narrow: they flag 2 clusters at 14 weeks, where the paper finds none.
- **"assumed" removed** from fig4d through supp4, supp5e and fig7a-accuracy-no-group-difference. The other outcomes are unchanged.
- **Two disagreements kept and recorded:**
  - fig6: I kept "reproduced, seed sensitive". The protocol takes the outcome under the claim's own seed; the verifier would give partially reproduced.
  - fig7a-accuracy-no-group-difference: I kept "reproduced". After the fixes no reading has a significant contrast (smallest BH p 0.40); the verifier would give partially reproduced.

**What I added or corrected**
- **Peri-event classification**: the source of the paper's peri-event tool (Inscopix IDEAS) is public on GitHub. It compares the post-minus-pre difference against circular shifts of the event train, and the classification now follows it. This gives the paper's proportions: control 57–64%, MitoPark 78–87%. All dependent claims use these categories, and the notebook no longer calls reading (a) the main one.
- **Statistics**: I replaced the Wald z tests with my own REML fit plus Satterthwaite df, the closest to the paper's Kenward-Roger df without R. It matches statsmodels exactly on simulated data and gives a 5% false-positive rate. Fits with a variance at zero are kept and counted (28), not silently refitted.
- **Noise SD**: now CaImAn's GetSn, which the IDEAS denoising step calls; it returns 1.99 for white noise of SD 2. The trace-SD reading is adopted only where the two readings disagree (supp2bc), on a stated basis: the Methods apply detection to denoised traces, so the SD available is the trace's own.
- **fig2n, fig2o, fig3d**: added percentage reductions from the model's estimated means. For fig2o, when the interaction is significant the group effect is now read from the age contrasts.
- **Logistic regression**: non-reach segments now avoid the window around every reach, not just isolated ones. The notebook lists dropped sessions with their reach and window counts, and the 7 sessions with no reach file.
- **Trace scale**: the deposited traces turn out to be scaled to unit noise (median noise SD 0.99 in every cohort, group and year). Magnitudes divided by noise SD are shown as a variant.
- **fig1**: the CSp cohort's reach counts are now modelled (14-week BH p = 0.32).
- **fig5**: the Source Data sheets list the tracked cells by name. Putting my categories on them gives 4.8% up and 7.5% down in controls and 0 in MitoPark mice, with Fleiss kappa 0.204 and 0.118. This is shown as a variant only.
- **Record**: round-1 `verifications` added, with the verifier's reasons and my responses. Findings keep their order: findings 5–7 were reworded with the new numbers, finding 6 now says the IDEAS source settles the question, and none was added. `patsy` was added to `requirements.in` and the environment re-locked (same versions).

**What I did not do, and why**
- **No questions file**: the report names no place where the claims file misreads the paper.
- **supp1i and supp1df stay blocked as not_runnable**, with the verifier's data_missing view recorded. The images are the paper's own Zenodo data, so data_missing does not apply. Placing the TH rectangles by anatomy, and the interactive atlas registration, were not done.
- **One seed only** for RUSBoost and the logistic regression, as before.
- **Event-detection source**: I searched the public Inscopix repositories and did not find it.
- **README**: it still says the notebook takes about 25 minutes; the run took 28.

The uncommitted changes to `tools/build_site.py`, `tools/site_assets/app.css` and the untracked `.bash_profile` were there before this run; I left them alone.
