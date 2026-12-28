## 1. Outcomes

The claims file and the attempt record both have 43 claims, in the same order. The record has 14 reproduced, 11 partially reproduced, 12 not reproduced and 6 blocked. The conclusions, the Summary table and the README table all match the record. Cell numbers are 0-based indices in the current notebook.

**I agree with 42 of 43 outcomes and disagree with one.**

| Claim | Record | Mine | Reason |
|---|---|---|---|
| fig1e-circular-fields | partially_reproduced | **not_reproduced** | 66.5% stored and 65.9% refit are both below 67.6% (cell 27), and the criterion gives no partial condition. The author used that same argument to move dsos-noncircular to not reproduced, so the two are treated differently. The case for partial is that "mostly circular" holds in every variant. This is a difference of judgement, and the text states the miss openly. |

**Changed since round 1**
- **fig1d-rf-centres** (now partial) and **dsos-noncircular** (now not reproduced): I agree with both.
- **fig9c-mostly-transient:** I now accept reproduced, resting on an assumption.
  - With the onset taken from the other half of the presentations, 95.4% to 98.5% of units are transient, against 48% to 50% for random spikes (cell 104).
  - The outcome still depends on counting from response onset. Stimulus onset gives at most 84.7%.
  - The rule remains lenient. The window starts at the largest rise and earlier bins are dropped, so nearly any repeatable peak counts as transient.

**Outcomes with `assumed: true` (10).** All state an assumption, and all the assumptions are reasonable. Two notes:
- **fig3c-cutoff-sf** names the wrong assumption. It says the outcome rests on free kc and ks, but the constrained fits also pass (0.149 and 0.157, cell 54). With the free fit it rests on low-pass reading (a) and amplitude (b), which are listed but not marked "Assumed".
- **fig3b-preferred-sf** and **sf-low-pass-half** also need reading (a) under the free fit. This is stated, but not marked "Assumed".

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Text against the printed outputs

The numbers in the conclusions and notes match the outputs, apart from the points below. None changes an outcome.

1. **Cell 37 and the fig2a note:** "The nearest variant is the contrast set alone less the spontaneous rate". Cell 36 does not support this.
   - The temporal frequency set less spontaneous has a closer median (6.91 against 6.77) and a closer maximum (38.7 against 28.2).
   - The spatial frequency set meets both tolerances, as the next sentences say.
   - The contrast set is nearest only in its quartiles.
2. **Cell 43 and the fig2b note:** "Taking one grating set alone gives no match either". This is true but very close, and the text does not say so. The direction set has a slope of 2.261 (within) and R2 (a) of 0.278, against a lower bound of 0.279 (cell 42).
3. **Cell 28 and the fig1e note:** "so failed fits in the file account for the miss". **Cell 136:** "They account for the misses of fig1e-circular-fields and dsos-noncircular". These are too strong. Refitting every unit still misses both, at 65.9% (cell 27) and 2 of 9 (cell 78). Only the selective replacement passes.
4. **Cell 85 and the table2 note:** "The difference is not significant (p = 0.88 for the 3 against the rest)". This tests the three units whose median is not higher. No test is printed for all nine (1.37 against 0.86).
5. **Cell 113 and the fig10b note:** the stored h "gives 0.47 and 0.57 (p = 0.017), the printed values". The paper prints 0.56 for OFF, and cell 112 gives 0.569. That is within tolerance, not equal.
6. **Cells 97 and 100, and finding 8:** the 87-unit match leaves out one piece of contrary evidence. The largest h in that subset is 0.919 (cell 99), while the printed C50 range ends at 0.98.
7. **Cell 132 and the on-off-other-properties note:** "every other reading of each measure, 52 in all". The 52 rows in cell 131 include the six main readings, and the stored DSI and OSI rows repeat the main ones.
8. **Cell 136, "Findings about the paper":** "The rule for a good fit, the contrast gain and C50, and the scale of F1/F0 are not as the Methods describe them".
   - This is stated as fact but is an inference. The fit rule explains two of three counts, and the 87 units were chosen from the printed range.
   - The record says the F1/F0 scale is not given, which is not the same as being contrary to the Methods.
9. **Finding 4:** `f_spikes` has fields "spk_on, spk_off, spk_onoff and spk_offon, which are not described".
   - No output prints the four field names, and `spk_offon` appears in none.
   - The README's sample code for Figure 9A does use `spk_onoff` (cell 13).
10. **Finding 5:** the change from 123 to 130 circular fields is shown in cell 27, not in the named cell 10.

**README:** its claims are supported.

**Round-1 reasons:** all 43 reasons and outcomes in the record are my own words, unchanged. The author's responses describe what the notebook now shows.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Onset bias (fig9c) | Resolved: split-half test and random-spike null, five seeds (cell 104) |
| 2. Incomplete ON/OFF readings | Resolved: no row is below 0.05 with the main polarity (cell 131) |
| 3. Free-peak temporal frequency fits | Resolved: no type changes, largest change 0.0008 Hz (cell 60) |
| 4. Gain set by fits at bounds | Resolved: counted, and means given without extrapolated points (cell 96) |
| 5. SSE rule and temporal frequency | Resolved (cells 16, 58) |
| 6. Degenerate fit in dsos-noncircular | Resolved (cells 78, 79) |
| 7. The 87-unit subset | Resolved: caution added; see item 6 above |
| 8. Evoked-rate near match | Resolved: slope and counts added (cell 42) |
| 9. Weak polarity validation | Resolved as far as the file allows (cells 6, 22) |
| 10. Negative kc or ks | Resolved: 25 of 54 are swapped curves (cell 45) |
| 11. Differences between data and paper | Reported; one addition below |
| README and `samplePlots.m` not seen | Resolved: printed in full (cell 13); no type rule, location or grey period |

**What remains that bears on a conclusion**
- **fig1e-circular-fields:** the disagreement in section 1.
- **on-off-other-properties-comparable:** this is fragile, as the text says.
  - OSI has p = 0.0512, and polarity at the centre gives 2 of 6 measures that differ, which would be partial.
  - It was not repeated without the five shared units, although that could move OSI across 0.05.
- **fig5-low-high-pass-values:** the text says some matches are expected by chance but gives no figure.
  - I drew 8 and 10 random values over 0.3 to 9.6 Hz. At least 5 of 9 pairs occurred in 17% of draws (log-uniform) or 34% (uniform).
  - The partial outcome meets the criterion but is little evidence.

**Not bearing on a conclusion:** mouse m0679 has four sessions, mea1 to mea4 (cell 3), while the paper limits penetrations to three per animal. This is not reported.

## 4. Critical findings

One finding is rated `critical`: **number 1** (shared spikes between units of one session).

**Do the outputs show it?** Yes, but the named cell does not show all of it.

| Statement | Shown in |
|---|---|
| Six pairs, 45% to 78% of the smaller unit's spikes within 0.5 ms | Cell 7 (`finding-shared-spikes`, the named cell): 45.2% to 78.4% |
| 0.5% to 1.5% expected by chance | Cell 7, by dividing the expected counts by the spike counts: 0.51% to 1.46% |
| 15 of 698 pairs share at least 20% | Cell 7 |
| The three highest pairs named | Cell 7 |
| "at one fixed lag of at most 0.2 ms" | **Not in cell 7.** It is in cell 8 (`finding-shared-spikes-lag`): lags of -0.1 to 0.2 ms, with 45% to 70% of the coincidences within 10 ms in the 0.5 ms around the peak |
| "nothing in the file marks them" | Consistent with the field list (cell 3) and README (cell 13) |

The finding should also cite cell 8.

**Is `critical` right?** Yes. These are spike trains that hold another unit's spikes, and probably one neuron partly split into two units. Nothing in the file shows it, and a correlation or independence analysis within a session would come out wrong.

Two limits should be read with it:
- **Overlap is partial.** Between 22% and 55% of the smaller unit's spikes are not shared, so "consistent with" is the right wording.
- **Scale is small.** Three of the six pairs are one trio in m0711_mea1, and only five of 185 units were left out. No outcome changed where the notebook repeated the test without them.

**Versions:** the finding gives no `versions` or `fixed_in`, and Dryad lists one version, so there is nothing to compare.
