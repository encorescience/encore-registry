The revision after round 1 is finished. No outcome changed: of 49 claims, 32 are reproduced, 10 partially reproduced, 6 not reproduced and 1 is blocked. `python tools/entry.py all entries/blackwell-2020` passes with 0 errors in 6.5 minutes, and the conclusions were checked against the new numbers. Nothing is committed.

**Disagreements with the verifier**
- We agree on 45 of 49 claims.
- For fig4a (decrease), fig5c, fig8g and fig9g the verifier gives `reproduced`, using the code's 50 ms window. I kept `partially_reproduced`, because the criterion says 75 ms and does not call the window open. The conclusions now say the outcome turns on the window.

**Corrected**
- **Units left out:** 24 raw files in IC belong to no unit in the authors' arrays, so they are no longer used. The IC results from raw spikes changed slightly.
- **fig8c, fig8e, fig9c, fig9e:** the subsets now come from the authors' arrays of all units. The rule for the standard deviation is marked as an assumption. In fig9e one subset now changes, not two.
- **fig8c and fig9e:** both stay `not_reproduced` because the criterion's test fails, but this is no evidence of a laser effect. With laser labels swapped at random, the same test finds a change in 90 to 100% of draws for fig8c and 55 to 80% for fig9e. The two magnitude subsets in fig4b have the same problem.
- **PSTHs that were not rebuilt exactly:** ties are not the cause. Wherever the 7 frequencies could be solved they are the same, and the difference is single spikes in a neighbouring bin.

**Added**
- **Checks the verifier asked for:**
  - raw spikes matched to the authors' PSTHs, and the other subset rules
  - split halves
  - Figure 2 on tone-responsive units only, and tests without mouse M3222
  - the archive listing and the authors' code lines
- **STRF variants:** I ran four. All four would make fig7b `not_reproduced`, because the negative lobes do not follow the claim. The main reading stays `partially_reproduced`, and the conclusion says this.
- **Record:** three new findings at the end, and an explanation for the PV and SST subset lists, which look like row numbers looked up in a longer list of names.
- **Questions for a reader:** `questions/blackwell-2020.yaml` asks about the 75 ms window and about testing sparseness by subset.

**Not done**
- My STRFs correlate with the deposited ones at a median of 0.92, and I did not find the cause of the difference. Using the concatenated chunks made the match worse (0.80 and 0.82).
- Sparseness in IC cannot be computed for units without raw spikes, because the deposit has no tuning curves for them.
- About half or more of the PV PSTHs are not rebuilt exactly, and the files do not settle why.

The changes in `tools/build_site.py` and `tools/site_assets/` were there before this run, and I left them alone.
