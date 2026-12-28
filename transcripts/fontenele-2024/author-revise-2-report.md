The round-2 revision is finished: no outcome changed, nothing is proposed for a third round, and nothing is committed. The verifier agreed with all 44 outcomes (29 reproduced, 8 partially reproduced, 7 not reproduced). I re-ran the entry with `tools/entry.py all`: 0 errors, and both notebooks pass (about 7 and 6 minutes).

**Added outputs**
- **Ref. 38's critical dimension:** top-loadings, fig2b, fig4g and figs2 are now repeated with it, and the two random-subset claims use their own five seeds.
    - Top-loadings, fig2b and figs2 come out the same.
    - fig4g holds on unfiltered activity (+0.096 against +0.010). Its criterion is not met when only the activity is filtered.
- **Port of the authors' fitting routine:** added to fig1j, figs2, fig2f and figs4, all with the same result as the main fit.
- **Fit without bounds:** added to fig3f and figs7. For figs7 no run then has a critical dimension, and its conclusion now says so.

**Corrected text**
- **Effect of ref. 38's bounds:** the list of outcomes they would change is now complete, at seven. It adds fig2gj, figs3-discard-half and figs6 to fig1g, fig1ef-rest, fig1k and figs3-discard-20-percent.
- **fig1g and fig1ei:** both now give the same reasoning on the likelihood. fig1g rests on how its whole-number sizes were fitted, which the paper leaves open.
- **Notes and conclusions:** I corrected fig2gj (one variant is at 15.3%), figs4, figs5-lognormal and fig3f, and the README.

**Critical finding (number 4)**
- The verifier agreed with the rating, and I kept it.
- Printing all 47 pairs with exact counts showed two errors in my statement, now fixed:
    - Unit 253 of recording 5 shares 3969 of its 3973 spikes, not all of them. Six other pairs do share every spike.
    - The shared spikes do not raise a recording's average pairwise correlation; it changes by less than 0.001 without the smaller units.

**Not done**
- **Reader questions:** none added, because the verifier found no misreading in the claims file.
- **Main critical dimension kept:** where the fit itself is repeated with ref. 38's bounds (such as fig2f, fig2g and fig2gj), the critical dimension stays that of the main fit. The critical-subspace lines of figs5 are not repeated. The README says both.
- **Finding 4 checks:** without the smaller units of the duplicate pairs, only fig1k and fig1c were compared with their criteria. The finding says so.

A few ranges in the variant fits shifted slightly between computers through rounding. No outcome depends on them, and the README notes it.
