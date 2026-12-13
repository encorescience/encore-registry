I've answered the round-2 report and re-run the entry with `python tools/entry.py all entries/chehade-2026`. The check reports 0 errors and the notebook passes in 29 min. Two runs after the fix gave identical numbers. Nothing is committed.

**Why the logistic-regression numbers didn't match.** The verifier found that the text in the logistic-regression cells disagreed with the printed outputs. The text was not stale: it matched my own run exactly. The cause was a bug in the helper's Firth logistic fit, which never converged. On three sessions, 0 of 5 folds converged, and moving the inputs by 1e-9 shifted balanced accuracy by up to 0.05. The results depended on floating-point rounding, so they differed between my machine and the verifier's. The fit now halves its steps the way R logistf does. 799 of 800 folds converge and the results no longer move. A new notebook cell shows the old and new fits side by side.

**Outcomes.** None changed, since round 2 doesn't allow it. Three changes are proposed under `proposed` for a third round:
- **fig7a-reach-decoding-accurate**: partially reproduced → reproduced. With the corrected fit, group means are 0.82 to 0.90 under every reading, against the paper's 0.75 to 0.83. The verifier had argued for not reproduced from the broken-fit numbers.
- **supp6a-weight-variability-no-difference**: reproduced → not reproduced (assumed). Under non-reach reading (b), 16 and 18 weeks are significant (BH p 0.031). The paper's Source Data also gives adjusted p = 0.002 at 18 weeks.
- **fig2n-nonreach-event-frequency**: not reproduced → partially reproduced (assumed). I agree with the verifier: the criterion takes the group effect from the additive model, and that model's means give 10.0 and 10.2% within tolerance under the adopted trace SD. The trace SD is now stated as adopted for fig2n, and the measured values come from it.

**fig7c** stays not reproduced. I rewrote its basis: normalised weights because the MATLAB script writes them, and the group term because the Source Data reports it. With the corrected fit, raw weights, or reading (ii) with either weighting, would meet the criterion. The notes now say so.

**What I added or corrected**
- New outputs for every statement the verifier found unshown:
  - the REML fit checked against statsmodels;
  - GetSn on white noise (1.985 for an SD of 2);
  - the dandiset's link to Zenodo record 23734033, plus that record's reach-file checksum;
  - the frame range, 18,084 to 28,888;
  - the per-session reach totals from Source Data sheet Fig1.B.
- **Finding 4**: three sessions have reaches in the Source Data but only the placeholder file or none. One of them, 16w ncb1898, is marked as not recorded in the mouse table. The other four sessions without a file have 0 reaches in the Source Data.
- **Corrections**:
  - findings 1, 4 and 7 reworded with the correct numbers;
  - the fig7a and fig7c conclusion cells and the supp6a notes;
  - the supp3 session count (47 sessions for IT reach epochs);
  - the README run time, now about 30 minutes;
  - the summary table and README table, which now show each proposed change.
- **Record**:
  - round 2 is added under `verifications`, with all 32 claims and the verifier's comments on findings 1 to 4;
  - the round-1 reasons now include Problems 4 and 11, which the verifier said were missing.

**What I did not do, and why**
- **Kenward-Roger df**: not computed. It needs R's pbkrtest, which isn't in the runner. fig4f would change only if both its 16- and 20-week contrasts (BH p 0.026 and 0.033) lost significance. The borderline supp2bc contrast is under the noise-SD reading, which isn't the one adopted.
- **Findings 3 and 4 have no severity.** The verifier would rate them critical and major. They are about the paper's Zenodo deposit, not the DANDI dataset, so I kept them under the paper and recorded the verifier's ratings and my reason.
- **No reader questions added**: the report names no place where the claims file misreads the paper.

I left the uncommitted changes to `tools/build_site.py` and `tools/site_assets/app.css` alone; they were there before this run.
