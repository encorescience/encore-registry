**Verifier report, round 2: ciliberti-2018-01**

Counts come from the files. The claims file has 37 claims and the attempt record has 37 outcomes: 21 reproduced, 8 partially reproduced, 5 not reproduced and 3 blocked. Eight outcomes have `assumed: true`: fig1e, fig2bd, fig4b-sensitivity-specificity, figs5-thresholds-tradeoff and the four Figure 6 claims.

**1. Outcomes**

I agree with every stated outcome. Some need comment:

- **fig1e-added-latency (partially reproduced, assumed).** I agree. Cell 88 pools 2123 detections: median 1.000 ms (within tolerance), 95th percentile 1.750 ms (not within). The assumption is that the Falcon time stamp marks the bin's first sample. It is stated in cell 9 and is reasonable: no TTL comes less than 10.4 ms after its Falcon time.
- **figs1-2 (blocked, data missing).** I agree. Cell 6 lists the three Falcon archives and finds no stress-test members.
- **fig1c and fig1d (blocked, other).** I agree they are blocked, with the reason stated plainly: the method was not implemented. The data are present.
- **run2-bursts-at-reward (partially reproduced).** I agree. Cell 30 gives 0.676 of bursts with a known position, 0.497 when the 975 unknown bursts are placed from the tracking around them, and 0.374 when they are left out.
- **fig2bd (reproduced, assumed).** I agree. With the corrected random model (random sets of 1632 bursts), cell 53 shows 5 of 5 measures below both bands, under all seeds. The assumption (random sets of the detected size, and posterior-weighted |r|) is stated and reasonable.
- **replay-fraction, fig4b-for-fdr, fig4b-unbiased-measures-above-chance, table4-run2-lower-mua (all partially reproduced).** In round 1 I rated these not reproduced. The criteria give no rule for a partial outcome. The record now applies the protocol's general rule, and in each case some stated parts hold while others fail (cells 47, 62, 68, 102). I accept partially reproduced for all four.
- **fig4b-sensitivity-specificity (reproduced, assumed).** I agree. The median sensitivity is 0.707 against a lower bound of 0.702, so the margin is thin. The assumption (split rule: the full burst's bias max lower than that of both halves) is stated and follows the Methods' wording.
- **figs5-thresholds-tradeoff (reproduced, assumed).** I agree that the criterion is met. But the deciding RUN2 FDR correlation is −0.021, effectively zero, and the other three split readings give +0.009, +0.003 and +0.199 (cell 96). The outcome is knife-edge, and it rests on a main reading that was adopted in this round. The record says this.
- **figs5-3-window-tradeoff (reproduced).** I now agree. The variant with the threshold scaled to 20 ms bins leaves the MCC correlations at 0.334 and 0.035 (cell 108), and the criterion needs only positive correlations under one reading. That RUN2 correlation of 0.035 is effectively zero.
- **The four Figure 6 claims (subsampling notebook, cells 11, 14, 17 and 20).** I agree with all four outcomes.
  - The assumptions are stated and reasonable: an uncompressed decoder, and the subset MUA threshold set from the subset's own RUN1 statistics.
  - For context, the uncompressed decoder at 14 tetrodes gives a REST MCC of 0.529, against 0.415 for the Falcon-posterior optimum in cell 94. So the subsets are not the paper's online model.
  - figs6-1, RUN2: sensitivity changes by 0.108 against a false-positive-rate change of 0.106. The size-14 end point is a single subset whose sensitivity drops from 0.727 at size 12 to 0.504, so the margin is fragile.
- **All other outcomes.** I agree; each matches its cell.

**2. Sentences the printed outputs do not support**

- **Attempt record, figs1-2 notes:** "lists every member of the three Falcon archives (348 to 361 members each)". Cell 6 prints 457, 361 and 348; session 1 has 457.
- **Attempt record, fig1e deviation:** "streamed until it is found (118 members, about 17 min)". The finding about Events.nev and the README ("17 of them streaming") say the same. Cell 1 prints that all loading took 818 s, about 13.6 min.
- **README:** "match the paper closely (the hits inside bursts and the latencies exactly)". The latencies are exact only for all detected bursts (cells 79 and 82). For replay bursts the median is 52.7 ms against 51.0 (cell 80), and for long bursts 62.0 ms against 58.3 (cell 81).
- **README:** "the playback at the live thresholds against the live detections (one for one)". Cell 92 shows a near match, not an exact one: 120 simulated against 119 live, and 198 of 199.
- **Attempt record, table3 notes:** "informedness and MCC are lower in four epochs". Cell 65 shows informedness lower in all 6 epochs and outside tolerance in 4; MCC is lower in 5 and outside tolerance in 2.
- **Attempt record, content-accuracy notes:** "under both split readings". The notebook runs four readings, and all four pass (cell 71).
- **Cell 78 (markdown):** "Session 1 uses the TTL times; sessions 2 and 3 the end of the triggering bin". This is stale: cells 17 and 79 use TTL times in all sessions, as cell 83 and the Summary say.
- **Cell 4 (markdown):** "medians near 60 uV". Cell 3 prints 88.2 to 91.0 µV.
- **Inconsistent "resting on an assumption" labels.** fig2bd and figs6-1 are `assumed: true` in the record, but cell 55, cell 18 of the subsampling notebook and the README say plain "reproduced".

Every other "**Result:**" sentence, both Summary sections, the rest of the README and the other notes match the printed numbers.

The verifications block states my round-1 reasons faithfully and in my own words. Two caveats: it cites round-1 cell indices, which no longer match the re-executed notebook, and it does not attach problem 2 to fig4b-for-fdr, table3 or fig4b-unbiased.

**3. Round-1 points**

Resolved:
- 1: the random band.
- 2: all four split readings are run; the joint fraction fails under each.
- 3: Events.nev is read for all three sessions.
- 4: the gap analysis for bursts without a position.
- 5: the 20 ms SD variant.
- 6: resolved for the Figure 6 claims.
- 8, 9 and 10.
- 11 and 12 are now stated as assumptions.
- Every item in my section C.

Still open and bearing on a conclusion:
- **Problem 7, the replay labels.** REST has more replay bursts than Table 1 (50 against 42, 97 against 68) and there are fewer joint events. Arms taken from the content nodes change only 5 labels, the line-fit reading changes none, and no labels are deposited, so the cause is still unknown. It drives the outcomes of table1-replay-per-epoch, table3, the two Table 4 claims, fig4b-for-fdr and replay-fraction.
- **fig1c and fig1d** remain blocked without an attempt, although the data are present.
- **Fragile outcomes:** figs5-thresholds-tradeoff (correlation −0.021), fig4b-sensitivity-specificity (0.707 against 0.702) and figs6-1 in RUN2 (one subset at size 14).

**4. Critical findings**

No finding in the attempt record is rated `critical`. Four are rated minor, and four have no severity (one paper inconsistency and three questions for the authors). The outputs support the minor ratings: cells 13, 14 and 15, cell 6 and cell 8.
