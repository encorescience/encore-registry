**Verifier report, round 1: Gable et al. 2026 on DANDI:000010 (0.220126.1905)**

The claims file has 34 claims (34 `- id:` entries). Four are tested on the dataset (figs4-*). The other 30 carry `data: dataset` and are blocked in the notebook. No selection in these claims has a chance level stated by the paper, so there was none to compare.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| figs4-session-selection | not_reproduced | None of the 64 readings gets 8 Sim1 + 3 Tlx mice: the best is 7 + 3 (cell 17). No reading has both mice and sessions within tolerance, so even "partially" is ruled out (`MATCH = []`, `PART = []`). The adopted reading gives 7 + 2 mice, 15 sessions, 452 same-range and 4,650 different-range pairs, against 753 and 6,586 in the paper (771 same-range in the authors' code). |
| figs4-lowest-couplers-correlated | partially_reproduced | Bin 1 is positive with Holm p = 0.0007 in every reading that keeps the sessions without a photostimulation record (all 32 "Pa" readings; cell 30). Its size is mostly below the 0.054 to 0.066 tolerance (0.013 to 0.068 over all readings; within tolerance in 6 of 64). The adopted reading's 0.0547 is only 0.0007 inside the lower edge, and the same reading falls outside with duplicates kept (0.0507) or with the whole-recording rate (O2a: 0.048). I do not accept "reproduced" as robust. |
| figs4-high-couplers-correlated | not_reproduced | Bin 6 is 0.0096 to 0.048 in all 64 readings and never inside 0.054 to 0.066. Under the adopted reading bin 5 is not significant (Holm p = 0.54), so neither partial condition holds (cell 27). Readings that keep the duplicate units give "partially" (21 of 32). |
| figs4-middle-couplers-not-correlated | reproduced, but depends on the reading | Under the adopted reading bins 2 to 4 have Holm p of 0.56, 0.92 and 0.56, with mean differences of about ±0.004 (cell 29). This holds in 45 of 64 readings. It fails in 19, including the adopted reading with duplicates kept (bin 2 p = 0.0057) and 7 of the 16 "Da Pa" readings. |
| 30 imaging claims (fig2f, fig2j, fig2i, figs1-controls, fig2n, fig2m, table1, figs1l, figs2ab, fig2c, figs1c, fig3c, figs3-rank, figs3f, fig3d ×2, figs3e, fig3f ×2, figs3g, figs2c, fig4df, fig4h ×3, fig5b ×2, fig5d ×2, fig1efg) | blocked, data_missing | I checked the archive API myself. Of 158 assets, 59 are `behavior+ophys` files with PlaneSegmentation. They are Li et al. 2015 somatic imaging from 2013 sessions (for example, a Rosa-lsl-tdTomato subject). None is the paper's iGluSnFR3/jRGECO1a tuft and synapse imaging, so no part of these claims can be tested. |

### B. Problems

1. **[affects a conclusion]** Cells 19 and 20 pick one "adopted" reading when the readings disagree. The claims file's rule is that a claim's outcome "is the one they all give". The notebook's justification cites protocol step 1.6, which is not among my materials, so I could not check it. Three of the six choices are open to question:
   - **O2b.** "Session-wide" in the paper qualifies the *coupling* estimate, not the firing rate. O2a is the more literal reading of "session-wide firing rate". Switching to O2a turns the lowest-coupler claim into partially_reproduced (0.048).
   - **D.** D a (each unit once) is scientifically sound. However, D b alone reaches the paper's 3 Tlx mice, and gives a top-bin difference (0.13) closer to the paper's 0.1 than D a does (0.055). That suggests the paper may have kept the duplicates; the notebook does not discuss this.
   - **Net effect.** The adopted reading is the only "Da O1b" reading that puts bin 1 inside tolerance under Ga (the other one, cell 30, uses Gb).
2. **[affects a conclusion]** `summarize` and cell 9: two near-duplicate pairs in 219030_20130829 share about 0.98 of their spikes (units 6 and 10, Pyr; units 7 and 9, FS). They are not removed under D a. Cell 22 only counts same-range pairs with r > 0.999, so these pairs would not show up. One such pair in a bin of 51 to 83 same-range pairs moves that bin's mean by roughly 0.01, which is enough to cross the bin 1 tolerance edge. The notebook never prints whether this session is in the adopted reading, or which bins the pairs fall in.
3. **[affects a conclusion]** The notebook adds the readings G and P on its own authority; they are not in the claims file. Choosing P a is what makes bin 1 significant in every reading: under P b, 8 of 32 readings give not_reproduced. The basis for P a is that the three mice without a photostimulation record (210861 to 210863) have declared stimulation sites but no events (cell 13). Treating their trials as unstimulated is an untested assumption.
4. **[does not affect a conclusion]** O3a also drops early-lick trials (`trial_mask`). Under O3b most of those trials are dropped anyway, because GO + 2 s falls outside the 5.5 s observation interval (cells 5, 6 and 15), so O3a and O3b differ little.
5. **[does not affect a conclusion]** `read_session` keeps only trials that have sample, delay and GO events. The 906 trials in the trials tables without those events are never characterised.
6. **[does not affect a conclusion]** I tested the helpers on synthetic inputs and all behaved as the claims file specifies:
   - `coupling_from_cov` and `corr_from_cov` equal a direct Pearson computation, including on unit subsets.
   - `holm` matches statsmodels.
   - `assign_bins` puts values equal to an edge in the lower bin, and gives equal 1/7 bins.
   - `pair_tables` counts each different-range pair in both of its bins, as the claims file says Table 5 does.
   - The smoothing kernel has sigma 2 bins and radius 4 bins.
   - `tsa` leaves zero mean within each trial type.
   - `bootstrap_test` gives null p near uniform, and its minimum Holm p of 7 × 1/10,001 ≈ 0.0007 matches Table 5.
7. **[does not affect a conclusion]** On the claims file: Figure S4's legend ("pairs in different coupling ranges with one neuron belonging to a given range") supports E7 and the counting summed over bins. I found no misreading of the paper. One inconsistency: the 0.06 values in Table 5 keep a ±10% tolerance, while the other one-significant-figure values get their rounding interval.

### C. What I could not check

- **The protocol.** `docs/protocol.md` and `docs/archives/` are not in the working directory, so I could not check the author-step citations behind D, G and P.
- **A photostimulation column in the trials table.** The notebook never prints the trials-table column names. Printing them would show whether a per-trial photostimulation flag exists, which bears on P and on the 9 sessions without a record.
- **The adopted reading's contents.** Cell 18 prints only the first reading. Its session list, mice, coupling edges and same-range pairs per bin would let me check problem 2.
- **The near-duplicate pairs.** A cell giving the correlation and bin of each of the two pairs in 219030_20130829, under the adopted reading, would settle problem 2.
- **The D b variant against the authors' code output.** Units per session under "Db O1b O2b O3a Ga Pa" would show whether it matches the 18 to 25 neurons per session the authors' code prints.
- **The 906 trials without events.** A per-session breakdown of their outcome and photostimulation status would show what they are.
