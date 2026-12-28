# Verifier report, round 2

The claims file has 78 claims. The attempt record has 59 reproduced, 14 partially reproduced, 4 not reproduced and 1 blocked. The README table matches the record on all 78.

## 1. Outcomes and assumptions

**I agree with 77 of 78 outcomes and disagree with one.**

**Disagree: fig4c-decode-temperature. Mine is not_reproduced; the record has partially_reproduced.**
- Median R2 is 0.875 (reading a) and 0.862 (reading b), and 0.862 to 0.866 under four more seeds (03, cells 58, 61). The criterion needs more than 0.9 under one reading.
- The criterion has no partial rule, as the record says. For figs1de and figs3f, which also have none, a miss was recorded as not reproduced. The same rule should apply here.

**Outcomes that changed since round 1**

| Claim | Now | My view |
|---|---|---|
| fig2g-reversal-trends | partial | Agree, on the letter of the criterion. The fall is 2.5003 against a limit of 2.5. |
| fig3def-types-tile-stimulus | reproduced | Agree, weakly. The measure in the criterion is met (03, cell 27), but C is missing and CH appears twice. One of four redraws agrees. |
| fig3-more-cold-neurons | partial | Agree. Hot is 94.8 against 94.6 (cell 31). |
| figs3f-mostly-nonlinear | not reproduced | Agree on the numbers (0.016 and 0.044, cell 39), but see section 3, point 3. |
| fig3hi-three-trigeminal-types | reproduced | I now agree. The code's settings for unmasked planes give the pattern under 5 of 5 seeds (04, cell 7). |
| fig4b-tg-novel-clustered | partial | Agree for the grouping used (lower bound 0.996, cell 47), but see section 3, point 2. |
| figs4b-prediction-of-types | not reproduced | Agree. Four of seven pass, and five are needed for partial (cell 51). |
| fig6bd-hot-avoidance | reproduced | Agree under the claim's seed (p 0.0005). Three of five seeds are significant (02, cell 37). |
| figs6e-simulated-turn-correlation | reproduced | Agree under the claim's seed (p 0.31). One of five seeds breaks it (cell 45). |
| fig7a-persistence-best-predicted | reproduced | Agree (0.8353 and 0.7991, cell 75). |
| fig7c-reversal-weights | partial | Agree. CC and H2 are the two largest and HC includes 0 (cell 82). It holds with the HH stand-in too. |

**fig7b-types-beat-stimulus: agree, with a caveat.** The criterion does not say which split decides. Under the contiguous split, temperature and its change beat the types for the general mode (0.2686 against 0.1221). fig7a-general passes only under the contiguous split, and fig7b passes in full only under the random one. No single split gives both, and the text should say so.

**Assumptions (`assumed: true`)**

| Claim | Assumption | Stated | Reasonable |
|---|---|---|---|
| figs1h-nonparametric-cold | KL against pooled frames | yes | Yes. It gives the printed 0.211; averaged fish give 0.252. |
| fig3bc-seven-medulla-types | Cutoff 0.71 | yes | Yes. The code and two figures support it. |
| fig3hi-three-trigeminal-types | Cutoffs 0.6 and 0.71 | yes | Yes. All combinations are shown. |

The later medulla type claims rest on the same 0.71 cutoff. They state it as a deviation but are not marked `assumed`.

## 2. Sentences checked against the outputs

The numbers in the "**Result:" cells agree with the outputs. These sentences are not supported, or need a change:

1. **02, cell 6:** "A true T x dT coefficient of 1.5 gets a posterior mean of 1.49". Cell 5 prints the 50th percentile, so this is the median.
2. **01, cell 4:** "In the gradients temperature is a straight line in y with a slope of -0.038 C/mm". Cell 3 prints a largest slope of 0.0. The helper sets 0 when a fish's temperature spans 1 C or less, so at least one gradient fish has no fitted slope. The text should say so.
3. **01, cell 4:** "about 12,000 frames or more without a position, the first two minutes". The counts are printed, but not where the missing frames lie.
4. **01, cell 109, and finding 2:** "after which the clock returns". Cell 9 prints only the largest forward gap. The return, and that a single frame is displaced, are not shown.
5. **01, cell 109:** figs1h is listed as "Reproduced, assumed". The record also marks it `seed_sensitive`, and cell 55 says it depends on the seed. This is the only mismatch between the summary tables and the record.
6. **01, cell 93:** "2.5003-fold" and "0.0003". Cell 92 prints 2.50. The value does follow from the printed counts (23/267 over 81/2,351), but it should be printed.
7. **03, cell 41, and the figs3g note:** "a second-order approximation explains 0.195". This is the share of neurons with R2 above 0.5, not variance explained.
8. **Record, `reviewed`:** the counts 189,154 and "189,156 of round 1" are in no output I have. Only 189,008 is printed (01, cell 14). My round-1 report did not give that count.
9. **README and tables1-bout-counts:** the processor explanation (ties at the edge limit, differences of about 0.1%) is not shown in any notebook. The README states it as fact; the record says "likely" in one place.
10. **Notes citing round 1 or samples "not run here"** (for example "4 linear neurons" and "a second of 150 held 10") cannot be checked against these notebooks. They are labelled as such.

**Omissions that matter**
- **fig2g:** cell 92 also prints 2.47 and 6.71 for "any following reversal", both within tolerance. The conclusion does not mention it.
- **fig5g:** the code variant gives 0.505, just outside the 0.4 to 0.5 bound. The conclusion quotes it without saying so.
- **fig3hi:** with the code's settings, the second cold cluster decays as much as the first (0.23 against 0.19 to 0.20). It is not a steady cold type.

**My round-1 reasons.** All 78 are in my own words, and all 78 round-1 outcomes are correct. Two points of presentation:
- `agrees: true` stands beside 11 outcomes that later changed. A reader could take this as agreement with the new outcome.
- The fig3hi note "The verifier would give partially reproduced" is out of date.

**Claims file.** I found no misreading of the paper in the passages I compared. Criteria without a partial rule (fig4c-decode-temperature, figs3f, figs1de, fig3-segmented-neurons) have been handled in different ways.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, seven types not stable | Disclosed, not removed. Redraws give 6, 5, 6 and 7. |
| B2, selection shortcut | Improved. The 40-epoch fits are gone and the calibration is printed. Part remains (point 1 below). |
| B3, missing CC | Resolved for CC. C is now the missing type. |
| B4, ganglion mask and cutoff | Resolved as far as the data allow. The 0.5 cutoff was run and animals are listed. |
| B5, simulation seeds | Resolved by disclosure. All five seeds are given. |
| B6, leakage in reading (b) | Resolved. It is stated in both conclusions. |
| B7, pooled KL | Resolved. |
| B8, reversal counts | Stated, still unexplained. |
| B9, effect within one regime | Resolved. It is stated for both regimes. |
| B10, standardisation and pooled timing | Resolved. |
| B11, five fish wording | Resolved. |
| B12, size bounds | Resolved. |
| C2, C3, C4, C5 (requested outputs) | C3, C4 and C5 supplied. C2 supplied in part, with the reason given. |

**What remains and bears on a conclusion**

1. **The medulla types still depend on the selection.**
   - The CC cluster has 1,283 neurons here, but 38, 1,206, 369 and 104 in the redraws (03, cell 22). No conclusion says this.
   - Of neurons kept on the score alone, 0.82 pass a full fit. Of those left out, 0.07 would pass (cell 18). That is roughly 200 wrongly kept and 150 wrongly left out, against small clusters of 54 to 144 neurons.
   - fig4c-decode-temperature, fig7a-persistence and fig7c-reversal changed outcome with the selection, but are not marked `seed_sensitive`.
2. **H2 is treated in two ways.** It counts as the hot and heating type in fig3def, fig4d and fig7c-reversal, but as H, "present in the ganglion", in fig4b. The fig4b outcome turns on 0.004. The grouping with H2 as "new in the medulla" was not run and should be.
3. **figs3f varies more than its standard error suggests.** The record reports 4 of 320 and 10 of 150 in earlier samples (Fisher p about 0.002, my calculation). Round 1 had 0.064 of 220 clustered neurons and this run 0.016 of 447. The sample was enlarged after the first results were seen. The conclusion should give this spread.
4. **Three outcomes changed on a rerun of the same code** (fig2g, fig6bd, figs6e). This is disclosed. They should be read as borderline.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, repeated recording in DANDI:000703 (01, cell 7, `finding-repeated-recording`)**
- **Shown: yes.** Cell 7 prints both file names, both lanes as the same track, 3,842 and 4,236 bouts, and session dates of 2023-06-15 and 2023-09-13. The match is a checksum of all tracked positions plus the frame and missing-frame counts.
- **Fish count: shown.** Cell 19 gives 44 run with 2 repeats, so 42 different fish.
- **Table S1 counts them twice: shown.** Cell 16 matches the paper's 160,610 bouts only with both copies included.
- **Rating: `critical` is right.** One recording is deposited as two with different session dates, and no field says so. The "(2)" in one file name is a hint, not a statement.
- **Versions:** the finding gives no `versions` or `fixed_in`. The notebook states that each dataset has one published version, so there is nothing to compare.

I would not raise any other finding to `critical`. The unknown imaging clock offset (finding 16, 03, cell 3) would be critical if a real offset were shown, but the outputs show only that it cannot be excluded, so `minor` is acceptable.
