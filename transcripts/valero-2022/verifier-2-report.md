**Verifier report, round 2: valero-2022-02**

**1. Outcomes**

The claims file has 22 claims, and the attempt record has 22 outcomes: 20 tested and 2 blocked.

I agree with these 20 outcomes:
- cohort-counts: partially reproduced
- fig1e: reproduced (reading b)
- fig1i: reproduced
- figs10: partially reproduced. The separate-epoch baseline gives ρ = −0.345, still outside tolerance (cell 47).
- fig2b: not reproduced
- figs11: not reproduced
- fig2e: reproduced
- figs12: not reproduced
- fig3a: reproduced. It rests mostly on fCamk5. In the cohort, p = 0.045, and 0.070 with coherence on the unsmoothed map (cell 27).
- fig3f: not reproduced
- fig3g: reproduced
- fig4c: partially reproduced
- fig4d: reproduced, but only just: p = 0.0498 (cell 56).
- figs9: reproduced
- fig3h: not reproduced. The other tie rule gives the same, so marking it unassumed is right.
- fig4ef: not reproduced
- fig4gh: partially reproduced
- fig1j: blocked
- fig1km: blocked
- fig1c: partially reproduced. In round 1 I gave reproduced. The criterion as written counts every uLED with at least 1000 pulses, and 3 of 219 fall outside the range (cell 9). Partial is the faithful reading, and the question has been put to a reader.

Two outcomes are marked `assumed: true`: fig3c (reproduced) and fig3e (reproduced). Both state the assumption that coherence is taken on the smoothed map. It can be argued from the supplement's text ("Place fields were defined from these rate maps"). However, the notebook's own synthetic test shows that on the smoothed map the bound passes a flat map with no field 99 to 100% of the time (cell 16). It also passes 98.9% of the light maps of non-place cells (cell 30). So under this reading the coherence bound decides nothing, and fields come from peak and width alone.

fig3c also rests on the claims header's 2.2 cm light-map bins. This is my round-1 misreading point, still in the claims file: the supplement says "pulses were grouped in 5 cm bins" for the place-field analysis. With 5 cm bins, fig3c gives 31.8% (smoothed map) and 3.5% (unsmoothed map), both outside 69.3 ± 6.9 (cell 30). The deviation mentions the bins, but the assumption it marks covers coherence only. I accept both outcomes only as conditional on the coherence assumption and the claims header's 2.2 cm bins. They are not robust results.

**2. Statements against the outputs**

- **Cell 68 (fig4ef) and the matching record notes** do not match the outputs of cells 66 and 67. The outcome itself is unaffected.

  | Statement | Output |
  |---|---|
  | "51 are place-only and 177 mixed" | 52 PC and 178 mixed |
  | "median 0.273 against 0.061" | med_PC 0.266 |
  | "(0.195, p = 9.0e-22)" | 0.196, p = 7.5e-23 |
  | "p = 0.81 for assembly type and 0.82 for the interaction" | 0.743 and 0.792 |
  | "by 0.030 and 0.018" | −0.032 and −0.018 |
  | seeds: "type p 0.35 to 0.996, interaction p 0.71 to 0.91" | type 0.25 to 0.925, interaction 0.80 to 0.99 |

- **Cell 25 (figs12):** "only reading (i) against the waking rate is positive (p = 0.055)". Reading (i) against the first-epoch rate is also positive, ρ = 0.015 (cell 24).
- **Cell 19 and the record (figs11):** "the difference comes from the fCamk5 sessions". fCamk3 alone shows 43.6% against 52.7% (cell 18). The cohort, taken together, shows no difference.
- **Summary (cell 81):** "167,707 spurious sub-millisecond pulse entries". Of these, 166,033 are under 1 ms (cell 76).
- **README:** "on the unsmoothed map almost no light map passes". 2.5% of non-place light maps pass, but 20% of place-cell light maps do (cell 30).
- **Claims file header, lines 2 to 6:** still says the supplement could not be obtained, which contradicts the amendment on line 20.

Every other "**Result:**" sentence, the Summary, the README and the record notes match the printed outputs.

My round-1 reasons are stated faithfully in the record. They are mostly my table text, with the matching problem points merged in.

**3. Round-1 points**

Resolved:
- 3: the fig3e group is now non-place cells only.
- 5: a separate-epoch baseline was added.
- 6: a test stratified by mouse was added (van Elteren).
- 8: the other tie rule and a chance level were added.
- 9: the 10 ms kernel is applied.
- 10, 11, 12 and 13.
- 14: the computed phase agrees with the deposited `theta_phase`.
- From section C: agreement with the lab's flag split by test, table order (24 of 24 sorted), and the fig1c shanks.

Still open and bearing on a conclusion:
- **Point 1 (coherence), partly resolved.** Coherence is now taken the same way for control and light maps, and both readings are shown everywhere. But neither reading recovers the paper's place cells: 49.4% and 45.3% are place cells, against 73% in the paper (cell 16). The non-place set is therefore much larger than the paper's, which affects fig3a, fig3c, fig3e, fig3g, fig4c, fig4d, fig4ef and fig4gh. The fig3c and fig3e outcomes turn on this reading.
- **Point 2 (5 cm bins), not resolved in the claims file.** It now decides fig3c, which is not reproduced under 5 cm bins with either coherence reading.
- **Point 4 (session set), put to a reader.** In the cohort, figs11 finds no difference (p = 0.28), which would make it partially reproduced.
- **Point 7 (fig4d), put to a reader.** Control maps correlate more strongly than light maps (ρ 0.054 against 0.033).

**4. Critical findings**

No finding in the attempt record is rated `critical`.

The only finding rated `major` is the non-stimulated shank of fCamk1 sess16 (cell 80, which shows what the finding states). Major is right. The mislabel contradicts the shank column of the pulse table in the same file, so it can be seen in the files. The lab's `light_driven` count for that session (11 of 50) feeds the paper's own total of 611, so the deposit faithfully reflects the paper's classification. The four `minor` findings are shown in cells 79, 76, 77 and 78, and the problems they describe can be seen from the values.
