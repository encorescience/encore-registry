I've worked through all 12 points in the verifier's report, re-run the entry, and recorded round 1 in `attempts/jones-2021-02.yaml`. The final `python tools/entry.py all entries/jones-2021` gives 0 errors, and the notebook passes in 50 min. Its outputs are identical to the run before it apart from timings. Nothing is committed.

**What changed in the outcomes**

The cohort-3 problem (point 1) checks out. In every cohort-3 mouse, sessions 1 to 3 are labelled vehicle and 4 to 6 CNO. In the home cage the CNO sessions come 16 to 18 days after the vehicle ones, where the paper says "6 daily sessions, alternating CNO and vehicle". The 8 empty-vector mice, all in cohort 3, show 11 significant "treatment" effects. So I now judge the rest claims on cohort 2 without the four CNO-only mice: 7 PV-Cre and 8 SST-Cre mice, where the claims file has 16 and 16. CSD stays on cohort 1. Results on all mice are shown beside each claim.

- **Now blocked (metadata insufficient), 19 claims:**
  - The 14 run claims, running speed and the empty-vector control: all their mice are in cohort 3. This is what the verifier gave.
  - figs6-double-like-pv: also as the verifier gave.
  - figs6-double-unlike-sst and sex-stratified-effects: I differ from the verifier's not_reproduced here and recorded why. Their rest parts fail, but the criterion's partial outcome depends on run parts that come only from cohort 3.
- **Five rest outcomes change on cohort 2**, each marked as resting on leaving out cohort 3:
  - fig3d (chains): not reproduced → reproduced.
  - fig3e (SST SWR length): not reproduced → partially reproduced.
  - fig4d (SWR-coincident SG power): not reproduced → partially reproduced.
  - figs2a (SWR size): reproduced → not reproduced.
  - tables2-detection-unchanged: reproduced → not reproduced.
- **ca3-swr-overlap** stays not reproduced (33.33% against a floor of 33.46%), marked as resting on the site choice. At the site the files label "mua" it is 36.75%, within tolerance, but that site is in CA3-sr in 57 of 96 sessions.
- **tables2-rest-sg-pv** stays not reproduced, and I recorded the disagreement. The verifier said partially reproduced, but the criterion defines no partial outcome, and on cohort 2 the PV-Cre CA1 increase also fails (p = 0.057).

The record now has 2 reproduced, 5 partially reproduced, 13 not reproduced and 22 blocked.

**What I added or corrected**
- **MUA clock (point 3):** the verifier suspected the LFP `starting_time` was never read. It is 0 in every file and the conversion is 1.0 microvolts, so the offset is in the data, not my code. The first spike time is exactly 0 in 570 of 572 files, which suggests each stream was set to start at its own first sample. I added realigned-MUA variants for CA3 SWRs and dentate spikes, and labelled-site variants for the MUA site and the CA3 SWR site. No outcome changes.
- **Chains:** the criterion's one-sided indicator is now the main measure.
- **Analysis windows:** SG, coherence and CSD windows now start at the threshold crossing, as the paper's code does.
- **5 SD variants:** run for chains, size, frequency, SW amplitude, CSD and SWR-coincident SG power.
- **Position (point 4):** LFP time outside the tracked span is no longer counted as rest or run.
- **Other fixes:** the SWR site must now be a CA1-pyr label (all 572 are). The genotype-test docstring now says 5 identifiable parameters.
- **New printouts:** the noise-rule count (4.8% of SWRs dropped), and treatment labels with dates for cohorts 1 and 2.
- **Findings:** I updated the MUA-clock and cohort-3 findings with the new evidence. I added one new minor finding: in seven cohort-2 mice the session dates are out of order. Finding order is kept, and I asked the authors about the cohort-3 schedule.

**What I did not do, and why**
- **Position clock:** I applied no correction, because the theta-speed lag estimates are too noisy to shift by.
- **Run frequency:** it still uses one site per region. The paper's code uses every site of the region, but every claim using this measure is now blocked.
- **Two points kept as the paper's code does them:** the last 1-min rate bin is still divided by 60, as `calcriprates2.m` does. The 16-site noise rule still uses the trigger site's 5 SD level, as `getvalidrips.m` does.
- **Questions file:** I added no reader questions, as the verifier reported no place where the claims file misreads the paper.
- **5 SD and other variants** run on cohort 2 only, not on all mice.
