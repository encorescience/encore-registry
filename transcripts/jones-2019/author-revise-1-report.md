I worked through every point of the round-1 report and re-ran the entry. The re-run passed `entry.py all` in 44 minutes with 0 check errors, and a second full run gave the same outputs. Nothing is committed.

## Outcomes that changed
Totals are now 15 reproduced, 8 partially reproduced, 41 not reproduced and 1 blocked. Nine outcomes now rest on an assumption.

- **`ca1-dg-not-predictive`**: not reproduced → reproduced, resting on an assumption. With the claims file's 3 tapers, none of the 44 correlations has p < 0.05 using all DG gc and hil sites. Using hilus sites only gives 2, so the outcome depends on which DG sites are taken.
- **`figs4ab-aging-increase`**: partially reproduced → not reproduced. With 3 tapers, the E4 increase in CA3 slow-gamma power has p = 0.083, so only 1 of the 3 increases holds.
- **`robust-single-point`**: not reproduced → reproduced, resting on an assumption. I read the criterion's "every correlation claim reproduced here" as counting only claims with outcome reproduced. Counting the partially reproduced claims as well gives not reproduced.
- **Newly marked as resting on an assumption, outcome unchanged**: figs1d, fig2g, fig2h, fig2i, screen-features-independent, figs4ab-young-deficits and cohort-swr-differences.

## What I added or corrected
- **Tapers (B13).** The paper's code sets `[3 5]`, which in Chronux means 5 tapers, but the claims file says 3. Because the claims file binds, 3 tapers is now the main reading and 5 tapers is shown as a variant. I asked a reader in the new `questions/jones-2019.yaml`. This choice weakens the screen-cohort CA3 correlations: for example fig2f gives R = +0.30 with 3 tapers against +0.49 with 5.
- **CA3 site selection (B1).**
  - The data check now shows a table of mice with CA3 sites per age against Table S1.
  - Every screen CA3 claim is also run on all 560 subsets of 13 of the 16 E4 mice.
  - In the replication cohort, sites labelled CA3 at one age carry other labels (deep, dentate gyrus, CA1) at other ages. Taking every site labelled CA3 at any age still gives fewer mice than Table S1, so it cannot recover the paper's selection.
- **Slow-gamma window timing (B3).** The window timed from the 5 SD detection is now a reading of every slow-gamma claim.
- **DG sites (B2).** The paper's dentate-spike check is visual and its result is not deposited. I ran the DG claims on the sites labelled 'val', on hilus sites only and on granule-cell sites only.
- **Distance per bout (B5).** I ran the paper's own `pull_apa_metrics.py`, unmodified, on the tracking files. It matches our version exactly (largest difference 0.0) and also gives E4 mice moving less far than E3 mice. The figs3 outcome therefore stays partially reproduced, and the clash with the paper's text stays recorded as an inconsistency in the paper. The all-bouts column is now run for every APA claim.
- **Other points:**
  - LFP units are now shown in the data check: int16 data with no scale field (B6).
  - The mice lost in linking and the mice missing from Figure 4 are explained (B7, B8).
  - Holm-Sidak adjusted p values are printed (B9).
  - The count of correlations not computed now reads 10, not 18 (B10).
  - Leave-one-out now skips mice with a missing value (B11).
  - The "all mice" z-score now uses the cohort's whole behavior table (B12).
  - Ages that fall outside their group are listed in the data check, with a variant run without those mice (B14).
  - The MUA count is broken down by cohort (B15).
  - For the blocked claim, the 6-9 month file's ID columns are printed next to the manifest's. Its IDs belong to a March 2016 control run and cannot be linked, so the claim stays blocked.
- **The attempt record** has the round-1 verification for all 65 claims (the verifier agreed with every round-1 outcome), a response to each, updated deviations and notes, and four new findings.

## What I did not do
- **SG power with each mouse's CA3 labels pooled across ages.** I ran it while preparing and no outcome changed, but it is not in the notebook. Computing slow-gamma power on every site pushed the run to 62 minutes, past the 60-minute limit.
- **Values read from figure panels.** I did not re-check these (section C of the report).
