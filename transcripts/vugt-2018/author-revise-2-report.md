No outcome changed. The verifier agreed with all 24 outcomes and rated no finding `critical`, so the round-2 record has no `findings` review and no `proposed` changes, and no third round is needed. The final run of `python tools/entry.py all entries/vugt-2018` passed with 0 errors: the main notebook took 2.2 min and the pre-stimulus notebook 4.5 min.

**What I added or corrected**
- **Pre-stimulus false alarms (V4 gap).** My round-1 reason for setting aside the authors' pooled traces was wrong: the baseline subtraction cancels in a paired difference. I withdrew it and added a cell (output `prestim-pooled-traces`) that compares the two measures site by site in each session. They agree closely (correlation 0.961 in V4, 0.987 in V1); the pooled values are about 1.3 times larger. The V4 result is weaker on the pooled traces (p = 0.089) for two reasons:
  - **Site set.** Without the two V4 sites listed as excluded in every session, p = 0.048. On the same session-sites as the per-trial files, p = 0.011, against 0.0022 from the per-trial files.
  - **One site.** One monkey B site is 0.31 in the pooled traces against 0.14 in the per-trial file. Without it the two give p = 0.0025 and 0.0026.

  So the pooled traces support the result on the same sites.
- **J, B and S claims.** All four now carry `assumed: true`. The deviation, the notebook results, the summaries and the README now say they rest on reading the fields J0, B0 and J12 as J, B and S.
- **J timing.** The time per fit depends on the machine: 7.24 s in the final run, 3.69 s in the run the verifier read. The notes now give both, with the totals for each: about 2,264 h or 1,155 h for leave-one-out, and 15 h or 8 h for the 2-fold variant.
- **Microstimulation thresholds.** The text now says the logistic fit puts the threshold beyond the tested currents in 9 sessions and the Weibull in 6, with 2 more failed Weibull fits.
- **Finding 1 (copied current entries).** The check now compares every hit and miss trial of each surplus entry, not just the first hit trial. All 77 surplus entries are identical to the same entry of an earlier session file, so the finding's wording now matches the check.
- **README** run times corrected to about two to three and four to five minutes.
- **Round-1 record.** I added the mean-of-ratios detail (difficult −7.5% vs 15.6%) to that round's 1% rule reason, and a note that its cell numbers follow the round-1 numbering.
- **Round 2** is recorded under `verifications`: for each of the 24 claims, whether the verifier agreed, its outcome, its reason in its own words, and my response.

**Not done, and why**
- **No question added to `questions/vugt-2018.yaml`.** The verifier found no new misreading of the claims file.
- **Two remaining points need no change.** The V4 session count (15 against the paper's 8) and the fig4e result depending on two marginal pairs are already stated in the notes, and the verifier said neither changes an outcome.
- **J, B and S are still not recomputed.** That analysis was not run in this attempt and would be work for a new attempt.

Nothing is committed. The untracked dotfiles, `.idea`, `.vscode` and `scripts` in the working tree were there before and are not mine; I left them alone.
