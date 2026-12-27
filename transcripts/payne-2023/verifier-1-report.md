**Outcomes:** I read all 36 claims in the claims file as tested: 12 reproduced, 5 partially reproduced, 19 not reproduced, 0 blocked. I had no attempt record to compare these counts with.

"Adopted" means the reading the notebook declares decisive. "Null" means the notebook's own control, at a lag no fiber has or with no stimulus.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| `fig2-synthetic-model` | reproduced | With EMG at the neural amplitude, all four peaks are in tolerance in 5 of 5 seeds at 0 and -10 dB (cell 28). The 0 ms peak is marginal (B5). |
| `fig3a-ecap-example` | partially_reproduced | Rats 013, 016, 020 and 203 have the three latencies; none has the three thresholds (cell 30). At 0 uA, 4 of 18 rats also show the three latencies, so this is weak. |
| `table1-recording-efficiency` | not_reproduced | 0 of 40 readings pass. Adopted: 50/83/75/58/42/67% against 92/100/42/67/100/58% (cell 33). |
| `table1-latencies` | not_reproduced | Adopted: P2 is 3.09 against 4.00 ms between configurations, beyond the SEM margin. 69 of 80 readings fail (cell 35). |
| `table1-conduction-velocities` | partially_reproduced | Adopted: 2 of 6 means are within SEM and all are in the fiber ranges (cell 37). For the "nearest" readings this is almost built in (B8). |
| `table1-threshold-configuration` | reproduced | Adopted: configuration P 0.057, interaction P 0.580; 28 of 30 readings agree (cell 40). The difference is -268 uA (95% CI -655 to 118), so absence is poorly supported. |
| `table1-threshold-population` | not_reproduced | Adopted: population P 0.670, and P2 is below P1 in S34R12 (n = 2 pairs). 0 of 30 readings pass (cell 42). |
| `fig3b-fast-afferent-peak` | reproduced | 9 of 14 rats have a void with the peak; 7 have all three peaks in one void (cell 44). Chance per void is 0.42. |
| `fig3b-slow-afferent-peak` | reproduced | Met in the same seven rats and voids, for example 227 at -3.57 ms (cell 46). Chance is 0.97, so this is almost no evidence. |
| `fig3b-efferent-peak` | reproduced | Met in the same rats and voids, 1.37 to 1.63 ms (cell 48). Chance is 0.55. |
| `fig3c-ecap-lag-alignment` | partially_reproduced | Adopted: no rat has all six values; five have pairs within 0.5 ms (cell 50). Rat 013 meets all six in one of 8 readings, with troughs allowed. |
| `c-fiber-extraction-less-robust` | not_reproduced | C-fiber peaks recur in 12 of 12 rats, never fewer than both other classes; 0 of 128 readings pass (cell 52). The test favours C-fibers (B9). |
| `fig4-filling-minimal` | reproduced | 13 of 14 rats meet it for all three classes in the adopted reading, and some rat does in all 16 readings (cell 82). |
| `fig4-fast-afferent-timecourse` | reproduced | Rats 220 and 227 meet all four parts (cell 84). Five rats also meet them at the -26 ms null, so it is not specific to Aδ. |
| `fig4-slow-afferent-timecourse` | reproduced | Rats 013, 016, 214, 215 and 226 meet both parts (cell 86). None of them meets the Aδ claim, and 220 and 227 reach only partial (B7). |
| `fig4-efferent-timecourse` | reproduced | 9 rats meet it from TP and 3 from OP-2 s (cell 88). The -26 ms null gives similar shares. |
| `fig5a-capsaicin-example` | not_reproduced | Adopted: no control peak near -0.2 ms in any of five rats. 10 of 384 readings pass, all in rat 226 (cell 55). |
| `table3-capsaicin-increase` | not_reproduced | No rat has a control peak in the lag range (cell 57). The +162% obtained without requiring one is a sign artefact (B2). |
| `fig5a-capsaicin-no-c-fiber-peak` | not_reproduced | Rats 013 and 226 show a C-fiber peak under both rules, and 226 is in every set (cell 59). The rules discriminate poorly (B9). |
| `fig5b-pge2-example` | not_reproduced | Rat 220 has no peak at -0.3 ms and changes by -49%, P 0.215 (cell 61). 12 of 384 readings pass; the null passes in 26 of 576 rat-readings. |
| `table3-pge2-increase` | not_reproduced | No control peak in either rat; without requiring one, +3% and -63% (cell 63). |
| `fig5b-accessory-cut-example` | not_reproduced | Adopted: the value rises after the cut, from -0.031 to +0.039 (cell 65). |
| `table3-accessory-reduction` | not_reproduced | Adopted mean is undefined, or -100% without requiring a control peak, outside -76 ± 18.1 (cell 67). |
| `accessory-cut-abolishes` | not_reproduced | Rats 213 and 216 have no control peak, so there is nothing to abolish (cell 69). Without that rule it would be partial, but control against control is also "abolished" in 7 of 8 rats. |
| `accessory-ttx-small-decrease` | not_reproduced | Rat 214 has no control peak at -0.2 ms, and the value there changes by -80% (cell 71). |
| `fig5c-pelvic-cut-example` | reproduced | Rat 215 (crush) has a control peak at 1.47 ms and falls 120%, P 0.010 (cell 73). This counts a crush as the cut; rat 219, the only rat labelled "cut", passes in 0 of 384 readings (B3). |
| `table3-pelvic-reduction` | not_reproduced | Adopted: 215 is abolished, 218 changes by +17% and 219 by +1092%; the last two have no control peak (cell 75). |
| `pelvic-block-lidocaine-ttx` | not_reproduced | Lidocaine abolishes the peak in 215; TTX in 218 gives +17% with no control peak (cell 77). Saline alone also abolishes it in 215. |
| `table3-response-counts` | not_reproduced | 0 of 192 readings pass; adopted control responses are 0/15 for capsaicin and 0/10 for PGE2 (cell 79). The detection rule departs from the criterion (B4). |
| `fig6b1-extracted-weak` | not_reproduced | The largest R2 over all rats and readings is 0.120, against 0.234 (cell 92). |
| `fig6b1-rms-weak` | not_reproduced | The criterion needs the same rat as the extracted claim, and none meets both (cell 94). Rat 227 alone reaches 0.530, but its -26 ms null gives 0.511. |
| `fig6b2-integrated-strong` | reproduced | Rat 225: R2 0.760, r +0.87, P < 0.05 (cell 96). One of 14 rats, and it fails the other two fig6b values. |
| `fig6-integrated-strongest` | reproduced | In rat 225 the integral has the highest R2 in 24 of 24 readings (cell 98). |
| `integrated-pressure-saline-rats` | partially_reproduced | All three P < 0.05, but the mean R2 is 0.326 against 0.66 (cell 101). Rat 226 correlates negatively (r -0.28). |
| `integrated-pressure-capsaicin-unaffected` | partially_reproduced | Paired P 0.651, but the capsaicin mean is 0.173, outside 0.59 ± 0.14 (cell 103). The CI of the difference is -1.40 to 1.09. |
| `integrated-pressure-capsaicin-by-rat` | not_reproduced | R2 changes are -0.688, +0.306 and -0.076; no assignment of the rats fits (cell 105). |

## B. Problems

1. **[affects a conclusion] Undeclared rule that a control peak must exist** (`changes(strict=True)`, cell 53). It is not in the claims file and is missing from the "Adopted reading" paragraph (cell 0).
   - It turns `accessory-cut-abolishes` and `accessory-ttx-small-decrease` from partial into not reproduced, and removes an apparent reproduction of `table3-capsaicin-increase`.
   - I think the rule is reasonable, but it should be declared as the author's assumption.

2. **[affects a conclusion] Percent change divides by the absolute control value** (`compare`). The criterion divides by the control mean.
   - On synthetic input, a change from -1 to +2.5 returned +350%.
   - Rat 225's +348% (-0.0107 to +0.0266) is this case. The 20 "reproduced" non-strict readings of `table3-capsaicin-increase` should not count as support without a sign check.

3. **[affects a conclusion] The `fig5c-pelvic-cut-example` tally mixes interventions** (cell 73).
   - "Reproduced 325 of 384" counts a reading when any of cut, crush, lidocaine or TTX passes, although the claim is about a cut.
   - By intervention, the counts are 0 for the cut (219), 287 for crush and 294 for lidocaine (215), and 38 for TTX (218).
   - Methods describes the surgical block as a crush, so counting the crush is defensible, but the notebook does not argue this.
   - In rat 215, saline on the nerve before any block gives -154%, P 0.002. The drop is therefore not specific to the block.

4. **[affects a conclusion] Response counts use a different rule from the criterion** (`compare`, `has_peak`, cell 79).
   - The criterion asks for a peak in Table III's lag range. The code asks for one within 10% of the rat's control lag.
   - Where there is no control peak, that lag is a fallback, often at the edge of the range (-0.17 or -0.43 ms). The 0/15 and 0/10 counts may come partly from this.

5. **[affects a conclusion] The Figure 2 peak test accepts noise ripples** (cell 28). It takes the nearest local maximum with no size requirement.
   - In my runs of `synthetic`, "peaks" appeared at lags with no simulated signal in 15 of 16 checks at 0 dB and 16 of 16 at -10 dB.
   - The -10 dB passes with EMG at 2x and 4x are spurious. After smoothing, with peaks required to exceed the far-lag floor, 0 of 5 seeds pass.
   - With EMG at 1x, the ±1 and -4 ms peaks are real, but the 0 ms peak survived smoothing in only 3 of 5 seeds (0 dB) and 2 of 5 (-10 dB).

6. **[affects a conclusion] "Every run of three voids" is not carried into the outcomes** (cells 101 to 105). The criterion lists it as a reading. The notebook prints only R2 quantiles, at -0.3 ms, and tallies the last three voids. The ranges (013 up to 0.76, 225 up to 0.93, 226 up to 0.26) suggest some combinations could reach the saline mean.

7. **[affects a conclusion] Figure 4 claims are judged on different rats** (cells 84 to 89).
   - Figure 4 shows one set of five voids, but no rat meets all four claims in the adopted reading (cell 89). The claims file does not explicitly require one rat, so I scored each claim separately.
   - If one rat were required, `fig4-slow-afferent-timecourse` would fall to partial.
   - C-fiber onset differences of 0.5 to 1.5 s are at or below the 1.5 s RMS step. Over rats and readings, C is later 81 times, the same 74 and earlier 65.

8. **[affects a conclusion] ECAP detection is at the noise level, and velocities are partly circular** (`ep_peaks`, `WINDOWS`, cells 30 to 42).
   - The median largest peak at 0 uA is 0.12 uV, above the 0.05 uV criterion.
   - The "nearest" windows are built from Table I's latencies. They force P1 to 1.48-4.64 m/s and P3 to 0.41-0.78 m/s. The notebook prints this.
   - The "order" readings with the 0.05 uV rule also fall in the fiber ranges, so partial stands.

9. **[affects a conclusion] C-fiber recurrence has no null** (`consistent`, cells 52 and 59). It searches 19.2 ms for C-fibers, against 2.35 ms (fast) and 0.85 ms (efferent), where a local maximum in the narrower -3.56 ms window has a chance rate of 0.97. The two not_reproduced outcomes follow the criterion but say little about the paper.

10. **[does not affect a conclusion] Correlation P values are not meaningful** (`against_pressure`). They treat thousands of overlapping, autocorrelated samples as independent. In my simulation, the integral of pure noise against a rising ramp gave a median R2 of 0.82, with P < 0.05 every time. The notebook does show time alone beside the integral.

11. **[does not affect a conclusion] The sign of the correlation is ignored** in `saline_outcome` (cell 101). All three correlations are positive in only 108 of 216 readings.

12. **[does not affect a conclusion] The threshold model is not the one specified** (`threshold_model`, cell 38). It uses Wald chi-squared tests, not F tests with Greenhouse-Geisser correction. It also prints only two of the four rat sets.

13. **[does not affect a conclusion] The threshold-pressure rule is poor** (`threshold_time`, cell 3). Its median error is 4.8 s (quartiles 1.0 to 19.3 s), and it is applied to 43 of 237 voids. Rat 227, one of two supporting the Aδ time course, relies on it and on detected voids. Rat 220 is mostly marked.

14. **[does not affect a conclusion] Mirrored lags are not a reading the paper allows.** The paper states the sign convention throughout. The variant comes from the deposited code and inflates the reading counts.

15. **[does not affect a conclusion] A false statement in cell 0.** It says the SHA-256 of each file read is printed below. No hash is printed or computed.

16. **[does not affect a conclusion] Rat 026 is left out without explanation**, although it has a 9 ml/h saline recording.

**Claims file:** I found no misreading that changes an outcome. Two omissions:
- It does not note that the Discussion gives different fiber ranges (Aδ 1.6 to 21 m/s, C 0.5 to 1.6 m/s) from the Introduction's.
- It does not note that Methods describes the proximal surgical block only as a crush.

**Checks that passed:**
- Bladder-first activity gives a negative lag.
- A synthetic +185% change is recovered.
- The TP and BP helpers are within 1 s on a clean synthetic trace.
- In the archive's recording manifest, every control recording precedes the rat's first intervention.
- Apart from the simulation, results derive from loaded data. I found no train/test leakage; no model is trained.

**Blocked claims:** the notebook treats none as blocked. The archive API lists 867 files, matching the notebook. It names SPARC:391 as described by this paper.

## C. What I could not check

- **Response counts under the criterion's own rule.** Needed: per-void counts of peaks anywhere in each Table III lag range, with a sham-lag rate.
- **Percent changes with a negative control.** Needed: signed control and intervention means for every rat in cells 57 to 75, and tallies excluding negative controls.
- **Three-void combinations.** Needed: outcomes over all runs of three, at both lags, for saline and capsaicin.
- **`fig5c` by intervention.** Needed: separate tallies for cut and crush, and the crush compared with the saline-vehicle voids.
- **One rat for all of Figure 4.** Needed: the cell 89 table for all 16 readings.
- **C-fiber recurrence by chance.** Needed: `consistent` run on equally wide windows at sham lags.
- **Channel order in the deposited Igor code.** Needed: the lines that call `Magic`. Cell 26 shows only its comment and definition.
- **Which rats the paper used.** Neither the archive nor the paper identifies them, so no added output would settle this.
- **Plots.** I judged from printed output and did not inspect the figures.
