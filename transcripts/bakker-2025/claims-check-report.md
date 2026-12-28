I checked `claims/bakker-2025.yaml` against the paper and corrected what was wrong. The file is ready for an attempt: the last check entry has `ready: true`.

**Checker result:** `claims/bakker-2025.yaml: 27 claims, 27 quotes, 32 statistical values, 8 problems`. All 8 are values the checker could not find in the text: 0.0177 and seven of the Table 2 p-values. I found each one by reading; the paper prints them in E-notation in Tables 1B and 2 (for example 1.77E−02 and 9.44E−01). Every quote matched word for word.

**Changes, by claim:**
- **table4-rsn-stable-over-time:** the statistics said p > 0.05, which is wrong. Table 4 has ten seed pairs with uncorrected p below 0.05, the smallest 0.004 (HbR, RR-SL). The entry now records that p with its corrected value q = 0.071, the smallest in the table, and the criterion lists the ten pairs.
- **fig2-nvc-present-rest:** the statement said the HbO rise and HbR fall happen in every Sham mouse. The paper says only that all mice show similar dynamics, so the statement now says that. The per-mouse measure is marked as a choice made here, not the paper's.
- **fig2b-hbo-delay-1s:** the statement covers HbT but the criterion did not test it. I added the HbT delay; taking its peak the way the HbO peak is taken is marked as a choice made here.
- **fig2a-gcamp-dip-and-undershoot:** the −5 to −3 s baseline is not in the paper. It is now marked as a choice made here, with values relative to 0 shown as a variant.
- **fig3c-hbo-sensory-visual-higher**, **fig3c-hbr-retrosplenial-highest** and **fig3c-delay-retrosplenial-longest:** the pass thresholds were made up ("10 of 12" pairs, "6 of 8" pairs, "among the three largest"). The paper and Table 1B say all the pairs differ, so a full reproduction now needs all of them and the looser counts only give a partial one. For the HbR claim, "the retrosplenial area" now has two named readings: the two retrosplenial regions rank first and second of eight, or the area with both sides averaged ranks first of four.
- **fig4b-hbo-detected-curves:** the 2 s window is not in the paper; it is now marked as a choice made here.
- **fig11-nvc-no-group-difference-areas:** the statement said "no visible difference", which the paper never says. It now gives the paper's finding (no significant difference in any parameter) and notes that Figure 11 shows the areas without a test.

**What remains open:**
- **fig3c-motor-lowest-gcamp-peak:** the paper's own Table 1B only partly supports its text. For the peak, left motor against left visual has p = 0.270, and three comparisons stay below 0.05 for the increase. The criterion follows the text, so the paper's own numbers would only partially reproduce it.
- **fig13-gsr-same-conclusion:** "the same conclusion" may also cover the Figure 6A connectivity patterns, but the criterion tests only the absence of group and time differences.
- **The three Figure 6A claims:** the paper gives no thresholds for "strong", "weak" or "much higher". The ones used are named as choices made here, and the paper offers nothing to replace them with.

Every main finding has a claim, and every claim comes from this paper. No claim ids were changed, and nothing was committed.
