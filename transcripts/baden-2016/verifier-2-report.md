**Scope.** I checked all 44 outcomes and the 15 findings against the 139 cells, numbered from 0. `docs/protocol.md`, the questions file and the Supplementary Information were not supplied. I could not check what the record says about the protocol, or that the question about the 136 µm² was filed.

## 1. Outcomes

**I agree with all 44 stated outcomes:** 26 reproduced, 5 partially reproduced, 1 not reproduced and 12 blocked (8 data missing, 4 methods underspecified). The README, the Summary [138] and the record give the same outcomes.

**The two round-1 disagreements are settled:**
- **cluster-numbers-bic, not_reproduced: I now agree.**
  - The adopted version misses under all five seeds [38, 39].
  - Ridge 1 and ridge 0.01 each match in only two of five.
  - The Methods do say the features "are localised in time". Only the adopted version fits that: 2 of 20 features are spread over more than 3 s, against 11 to 14 [37].
  - The criterion has no rule for a partial outcome.
- **alpha-mini-independent-mosaics, blocked: I agree.**

**The six outcomes with `assumed: true`** all state their assumption:

| Claim | Is the assumption reasonable? |
|---|---|
| ventral-chromatic-preference | Yes, but weakly supported, and the outcome depends on it entirely. The record sets the main text and Fig. 1 legend ("green/blue") against the Methods only. The Extended Data Fig. E6b legend also says "blue/green stimuli", and Fig. E1e calls the measure a "blue-green index". Neither is mentioned. |
| cluster-numbers-bic | Yes. The adopted mix (centred bins, infinite ridge) is not the authors' later code, which also scales the bins. The record says so. |
| clustering-consistency, joint-clustering-misses-ds-types | Yes. The outcome is the same with ridge 1 and with all recorded cells [42, 45]. |
| coverage-factor-mean | Acceptable. The reading was chosen because it matches G12 and G17, so its support is partly circular with the next claim. This is stated. |
| dsi-does-not-separate-ds | Yes. |

high-cf-groups-hold-several-types has no `assumed` flag. That is acceptable, because its criterion asks for a match under one reading.

**Claims file.** One misreading remains, already reported in round 1. alpha-large-somata ties 136 µm² to cells in RGC and uncertain clusters, but the Methods say "total soma size distribution". The outcome is the same either way [78].

## 2. Sentences the outputs do not support

**Should be corrected**
1. **README:** "It takes about 18 minutes". [136] prints 43.0 min, and the variants cell [39] alone took 1,250 s.
2. **[110], known-types:** "The named groups have the properties the paper gives them where these data can show it". [109] shows otherwise for G31 and G32, the "suppressed-by-contrast" groups. Their mean response rises in the contrast part, by 0.02 and 0.12. The text does not mention this. The outcome follows from the dependencies and does not change.
3. **[138], Summary:** "G30 is listed among the groups rich in OS cells and is not." This is too strong. G30 has 22.4% against 14.5% overall, with an interval of 16.3 to 29.9% [121]. [122] and the record word it correctly.
4. **Record, finding 3:** "The README does not say how rois is indexed." [7] prints the README line "rois used for each recorded field (indexed by global scan number)". What is missing is the meaning of the pixel labels.
5. **Record, finding 3:** "in the others it does not". In field 36, label order matches 98% of cells, the same as the labels do [13].

**Minor**
- **[62]:** "is run on the largest groups". [63] uses G10, G11, G12, G17 and G31. G10 (149 cells) is smaller than G32 (210), G4 (186), G22 (183) and others [57].
- **[64]:** "Read as a map, as in the paper, the groups are spread over the patch." No map by group is shown. The only support is that 1 of 24 groups is confined.
- **[101]:** "the response comes about 0.3 s later". The stored window starts 0.42 s after the leading edge [8], and the G10 peak is at 1.42 s [97]. Only G11's first peak (1.29 s) fits 0.3 s.
- **[79]:** The pair correlation of 0.91 for G8 and G9 is compared only with the median of the other groups (0.40). [78] also prints a largest value of 0.93, so another group resembles G8 more than its mini does.
- **[95]:** "The example experiment holds only 2 ON alpha cells". [93] counts only cells that could be placed.
- **[95]:** Placement errors "are about 5 um". That is the median; the 90th percentile is 10.5 µm [15].
- **Record, immunolabel-counts:** "the 18 melanopsin cells include 5" (rated undecided). [34] shows only that 5 are below the highest rating; their value is not printed.

Every other sentence I checked in the Result conclusions, Summary, README and record notes agrees with the printed outputs.

**My round-1 reasons.** The record gives them faithfully, nearly word for word, with agreement marked correctly on all 44. It has two omissions:
- It lists the helpers I tested, but not that I left `roi_table`, `montage`, `close_pairs` and `simulated_mosaic` untested.
- The cluster-numbers reason leaves out my point that the time-order assumption was unstated. The response does cover it.

## 3. Round-1 points

**Resolved**
- **B1:** blue first is now run as a second reading, and the README search for colour names is printed [7, 31].
- **B2:** both finite ridges were searched in steps of one, four more seeds were run, and the time-order assumption is stated.
- **B3:** the mosaic claim is now blocked.
- **B4:** somata and receptive field centres share axes and signs (r 0.78 and 0.84, about 0 across). Experiment 17 forms a three by three grid [15]. The 8 µm pair lies within one field [93].
- **B5:** the result without the near-empty fields is reported: 2.82, 9.61 and 8.69, all outside tolerance.
- **B6:** variants were added. The coarse, single-seed joint search is stated but not refined.
- **B7, B8, B9, B10, B11, B12, B15:** resolved by added text or runs. For B10, [122] names the seven groups above G30.
- **B13, B14:** no change was needed.
- **B16:** the record explains it. I could not see the filed question.

**Remaining, bearing on a conclusion**
1. **Colour order is still unknown.** ventral-chromatic-preference reverses if blue came first. The "blue/green" wording in the Fig. E6b legend should be added to the evidence.
2. **The coverage matches are fragile.** Both coverage claims fail without the 27 near-empty fields. This is now stated.
3. **The cluster numbers depend on unpublished settings.** This is stated.

**New, not bearing on a conclusion.** `roi_table` uses the labels whenever at least half of a field's cells match. In fields 3, 6, 13 and 14 it therefore keeps labels that are wrong for 19, 50, 25 and 46% of cells, although label order is wrong for only 1 to 2% [13]. About 120 cells get the wrong soma position in [15], [63] and [93]. Only blocked claims use these positions, and experiment 17 is not affected.

## 4. Critical findings

**No finding is rated `critical`**, so there is none to check by number, cell or version. No finding gives `versions` or `fixed_in`.

I would not raise any finding to critical:
- **Finding 3 (ROI labels)** comes closest, because a user could take the wrong cell's position in 14 fields. The mismatch shows when `rois` is compared with the stored `cell_area` [13], so `major` is right.
- **Finding 2 (`cell_ff_idx`)** can be found by recomputing it from `bar_qi` and `chirp_qi` [12]. It changes no outcome here [130].
- **Finding 4 (colour and direction order)** is missing information, not wrong data.

The duplicate check [4] found no identical chirp, bar or colour traces and no repeated cell numbers.
