I've revised the attempt for round 1. One outcome changed, and the entry re-runs cleanly: `python tools/entry.py all entries/jacobsen-2022` gives 0 errors and the notebook passes in about 7.8 min. Nothing is committed.

**Outcome change**
- **figs3-stable-input-cell**: changed from partially_reproduced to reproduced, marked as resting on assumptions. This follows the verifier's "reproduced (with caveat)". The open field is now the first 1800 s of tracking. The paper says the open field lasted "approximately 30 min", and eight of the nine position series last 1800 or 1801 s. On that reading all 18 values match. Over the whole tracked period 17 of 18 match, and the notebook still shows that. The other assumption is that the six units are one cell, and the record now says the outcome rests on it.
- The 1800 s window now applies to the spatial scores too. No cell's class changes. The border cell's threshold under shuffle reading (b) moves from 0.223 to 0.221.
- **fig5c-example-cells**: still reproduced, now marked as resting on an assumption: the day 17 laser epoch is chosen separately for each cell. The notebook now shows that with one epoch for both cells, 7 of 9 values match (8 of 9 with the epochs pooled).

**Outputs added for the verifier's points**
- **Dropped shuffles:** at most 2 of 200 shuffles per unit had no score, and none for the border cell T4 C50. So its low threshold under reading (b) does not come from dropped shuffles.
- **Shuffle distributions:** printed under both readings for five units. Under the literal ±20 s reading, the high shuffled scores come mostly from the smallest shifts. For the head direction cell T4 C16, the correlation with shift size is −0.94.
- **Grid cells:** the rotation correlations and autocorrelograms of units 1050 and 1089 are now printed (r60 and r120 between 0.69 and 0.72).
- **First 275 pulses:** day 14 session 2 gives exactly the paper's 2.95 ms and 48.00%, which confirms the verifier's guess. Day 15 session 1 matches only with all 278 pulses, so a fixed count of 275 does not explain every session. The question to the paper's authors now covers this.
- **figs4 check corrected:** the combined check no longer mixes up the two tolerances. 8 of 32 binning choices match both the mean vector length and the peak rate. None matches the head direction score together with the peak rate.
- **Head direction score:** I printed the variants the verifier named. The mean vector length of the unbinned spike directions, a measure neither paper defines, is 0.880, which falls within 0.81 ± 0.081. It is reported but does not change the outcome, which stays partially_reproduced.
- **Day 17 positions:** the recorded speed and the speed computed from the positions agree in the same ratio on day 17 as on other days. So the files still cannot tell a smaller arena from positions on a different scale.

**Corrections**
- The count of blocked claims was wrong in the notebook summary, the entry README and one finding. It is 22 of 29, not 20 (or 20 of 27).
- The 2.5 cm bin size, which differs from the linked code's 2 cm, is now recorded as a deviation.
- The record's round-1 `verifications` covers all 29 claims. The verifier agreed on every claim except figs3, the one changed above.

**Question for a reader:** I added one to `questions/jacobsen-2022.yaml`. The verifier noted that Rowland et al. define the head direction score as the mean vector length, yet figs4 expects two different values from that one method. The claim itself is unchanged.

**Not done**
- The literal ±20 s shuffle reading is still not adopted. The verifier accepted reading (b), and the border cell's outcome still depends on that choice.
- The bin size stays at 2.5 cm, because the paper's methods text takes precedence over its code.
- I did not re-check that the DANDI and EBRAINS files have identical checksums. The verifier raised this only as something it could not check, and the existing notebook output already compares them.
