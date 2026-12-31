Round 2 is recorded and no outcome changed: 18 reproduced, 7 partially reproduced, 2 not reproduced. The verifier agreed with all 27, so nothing is proposed for a third round. The entry was re-run from a clean environment (585 s) and its check gives 0 errors. The conclusions match the new numbers, and nothing is committed.

**Corrected**
- **Signals:** the notebook, summary, README and deviations now say that the paper's wording favours rejecting bad dipoles, though the claims file says to use preprocessed recordings as deposited. They also say that rejection changes 7 of the 20 phase locking outcomes with the main filter; the notebook and its summary list the seven.
- **`fig4b-onset-latency`:** the conclusion, summary and README now say the claim would hold in part with the narrower filter band.
- **`fig4b-f2f-separates-ad`:** with all 17 AD participants, the cleaning decides reading (a) and the filter does not. The question to the authors now asks about the signals. I added the same question to three other Figure 4b claims.
- **`fig4a-no-cumulative-effect`:** it now says "no significant rise" and gives the slightly positive slopes.
- **Findings:** I corrected the wording of 1, 2, 3 and 6. Finding 1 now mentions rank loss, and findings 1 and 2 name the cells holding their evidence. Finding 8 now gives the 7 of 20 count. All severities are unchanged.

**Added outputs**
- **All 35 files:** the units, type and filter descriptions are now read from every file.
- **Wide superior frontal region:** a random pick reaches its 1.25 ratio in 26 to 27% of draws. The sources therefore exceed chance placement only with the narrow region, and the `fig3-sources-overlap-dmn` conclusion now says so.
- **`fig4b-offset-decay`:** a second chance level, with the stimulus response removed, still gives an undershoot in at least 99.8% of draws. That conclusion stands.
- **What each choice changes:** new tables show which outcomes move with the cleaning and with the filter.

**Not done**
- **Reader question:** none was added, because the verifier found no misreading in the claims file.
- **Critical findings:** none is rated critical, so the round has no `findings` block.
- **Order of choices:** the notebook still cannot show when the main reading was chosen, and it says so.
- **Run time:** the README and `entry.yaml` still say about nine minutes, though this run took nearly ten. Changing that would have needed another full run.
