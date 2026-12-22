No outcomes changed. The round-2 verifier agreed with all 29, and nothing is proposed for round 3. The entry was re-run from scratch and both notebooks pass. Every deciding number is the same as in the run the verifier reviewed; only the timings differ.

**What I corrected**
- **Simulation cost figures (the verifier's only substantive point).** The estimate comes from timing a numpy loop, so it shifts a little from run to run. The re-run gives 176.3 µs per step, 185,845 CPU hours (1,936 days on 4 CPUs), and 1,858 CPU hours (465 hours on 4 CPUs) if the paper's compiled code were 100 times faster. Changes:
  - **Record, fig6a notes:** now quote these figures and say the timing varies between runs.
  - **Record, other blocked claims and the round-1 responses:** the old "about 229,000" and "2,289" figures are replaced with about 186,000 and 1,858.
  - **Finding 1:** "over 200,000 CPU hours" becomes about 186,000, plus the 1,858 figure at 100 times the speed. Its severity stays `major`, which the verifier agreed with.
  - **Notebook summary and README:** both now say "well over 100,000 CPU hours", which holds for any run, and point to the cost cell for the exact figure.
- **Runtime.** The re-run took 12.6 min for the reproduce notebook and 16.9 min for the BOLD notebook. The README's "about 13" and "about 17 minutes" now match, so I left them as they were.

**What I added**
- Round 2 is recorded under `verifications`, with all 29 claims marked as agreed. Each entry has the verifier's reason in its own words and my response.
- The round has no `findings` entries, because no finding is rated `critical`. The `reviewed` field notes that the verifier judged finding 1 correctly rated.

**What I did not do**
- I added no questions to `questions/domhof-2021.yaml`: the verifier found no misreading of the paper in the claims file.
- The changes in `tools/build_site.py` and `tools/site_assets/app.css` were already in the working tree before this run, and I left them untouched.
- Nothing is committed, as the workflow does that.

The record validates against the attempt schema, and the final run of the entry's checks shows 0 errors.
