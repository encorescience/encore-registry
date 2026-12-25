Cell numbers count from 0. "R" is the second notebook, `readings_itti_2006.ipynb`.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 21 claims, and the ids match. The record gives 11 reproduced, 6 partially reproduced, 3 not reproduced and 1 blocked. I agree with 20 and disagree with one.

| Claim | Recorded | Agree? | Basis |
|---|---|---|---|
| valid-sample-count | reproduced | yes | cell 12 |
| gaze-stays-inside-display | not reproduced | yes | cell 15 |
| table1-three-humans-predict-one | partially | yes | cell 47 |
| table1-random-at-chance | reproduced | yes, seed-sensitive as stated | cell 38: 4 of 5 seeds, 17 of 25 draws |
| table1-nsnf-salience | partially | yes | cells 25, 29: 4 of 19 selections within tolerance |
| table1-nsf-salience | partially | yes | cell 32; only T is within tolerance |
| table1-sf-salience | partially | yes | cell 35 |
| foveation-improves-salience | reproduced | yes | cell 41 |
| shifting-improves-salience | reproduced | yes | cell 44 |
| table1-features-above-chance | partially | yes | cell 57: 4 of 15 within tolerance |
| salience-better-than-each-feature | reproduced | yes | cell 60 |
| salience-better-than-intensity | reproduced | yes | cell 63 |
| foveation-improves-flicker-orientation | reproduced | yes | cell 66 |
| foveation-intensity-unchanged | not reproduced | yes | cell 69 |
| shifting-feature-changes | partially | yes | cell 72 |
| table2-variant-affects-human-scores | reproduced | yes | cell 76 |
| table2-variant-barely-affects-random | reproduced | yes, but it should be marked seed-sensitive | cell 79 |
| **intensity-least-affected** | reproduced | **no** | cell 82, R cell 5 |
| fig5-human-tail-towards-zero | reproduced | yes | cell 53 |
| all-variants-between-humans-and-chance | not reproduced | yes | cells 47, 50 |
| saccade-transients-seldom-in-saliency-map | blocked | yes | no method in the paper |

**Why I disagree on intensity-least-affected**
- The claims file says K "is one constant", as in the paper's equation 2. Its readings put the coarsest level at 400 or 530 pixels.
- The new main setting uses 400 pixels in NS.F and 640 in S.F. With four levels, that means K = 0.0075 and 0.0047, so it is two constants and neither of the file's readings.
- Under both of the file's readings the outcome is not reproduced (R cell 5):
  - 400 pixels: colour 339, intensity 498.
  - 530 pixels, one trace per clip: colour 46, intensity 98.
- The setting was changed after the 400-pixel scores were known, and this is the only outcome it flipped.
- I would record "not reproduced, fragile", with the half-diagonal setting as a reading that gives the paper's order.
- There is evidence the other way:
  - Figure 3 does favour a larger distance in S.F (cell 9).
  - A single constant at 640 pixels was run for both variants but never combined. Scaling the printed F values by the printed means, I estimate intensity about 274 and colour about 356, which is the paper's order. This is my estimate, not a notebook output.

**Assumptions (17 outcomes have `assumed: true`)**
- **Feature combination (R):** stated and reasonable. Each deviation justifies R over M (0.906 against 0.741) but omits that T fits better still (0.936, cell 9). Only finding 5 gives that figure. It matters for table1-nsf-salience, which is reproduced under T.
- **Toolkit filter details:** stated and reasonable.
- **[K]:** stated. It is reasonable as a reading, but not as the main setting, because the paper has one constant. No deviation says so outright.
- **[photograph]:** stated and reasonable. Brightness was varied only with S.F at 400 pixels, never at the main setting. Only the table1-sf-salience note says this.
- **[border], [feature maps], [refresh]:** stated and reasonable.
- **Eye-centred integrators in S.F:** this appears only as a question to the authors. It should be listed as an assumption.

**Claims file against the paper**
- "One constant" is a correct reading.
- The upper limit of about 600 pixels is measured on the schematic Figure 2. It is doubtful, because the Figure 3 views fit best at 600 to 800 (cell 9).
- I found no other misreading that affects an outcome.

## 2. Sentences the outputs do not support

**Affects a conclusion**
1. Cell 83: "the change follows the fit to Figure 3, made because the verifier asked for the constant that the figures support". The record's response says the same.
   - I asked for a full NS.F run at 640 and 700 pixels as a check.
   - I did not ask for a new main setting, or for different distances in the two variants.
2. README: "The foveation constant is not given in the paper; the one used fits its Figures 3 and 4b."
   - Two distances are used. No single tested distance is best for both figures (cell 9: Figure 4b best at 400, Figure 3 at 600 to 800).
   - The README does not mention the two distances, or that the change came after scores were known.
3. Cell 33: "A coarsest level at 640 or 700 pixels, which Figure 4b does not support". The table1-nsf-salience note says the same.
   - This is true of the foveated view.
   - The saliency map in the same figure fits slightly better at 640 than at 400 (R 0.879 against 0.864, cell 9). This is not mentioned.
4. Record, [photograph] deviation: "no outcome changes".
   - This holds only against the matching 300-frame run at 400 pixels.
   - For intensity-least-affected those rows print not reproduced, against the recorded reproduced. The rows for table1-random-at-chance and table2-variant-affects-human-scores also differ from the recorded outcomes (R cell 4).
5. Cell 80: "Every reading and all 19 selections, each with the claim's own draw, agree." The record says much the same.
   - This is true for the first seed.
   - Selection B at seed + 1000 prints not reproduced (motion F 4.58, p .01, cell 79). Seven of 25 draws on A also have a feature below .05.
   - The record gives the 7 of 25, but not the selection B failure, and does not set `seed_sensitive`.

**Does not affect a conclusion**

6. "as the main setting does on the same frames" (record, [refresh] deviations of table1-random-at-chance and table2-variant-affects-human-scores) and "in the main setting too" (R cell 6). Those short runs use 400 pixels in both variants. No short run at the main setting is reported there.
7. Cell 70 and the record: "No reading and no selection gives a p near 0.1." For most selections only the outcome is printed, which shows p < 0.1 and not how far below.
8. Cell 58: "60 to 84% of untied samples". Cell 57 gives at most 0.834, so the record's "60 to 83%" is right.
9. Cell 83 and the record: five selections give "the reverse". Selection 8 prints 290 and 290, a tie at the printed precision (cell 82).
10. README: "every open detail named by the claims file is run as a reading". Reading [clips] (b), all traces, was run only for NS.NF, as cell 19 says.
11. README: "about 52 minutes" and "about 55 minutes". The notebooks print 44.1 and 46.8 (cell 85, R cell 5).
12. Cell 86: the toolkit is called the laboratory's "later" toolkit. No output shows this.
13. Cell 19 has a broken sentence: "the implementation, the and the clips".

The other result sentences, the Summary and the notes match the printed values.

**My round-1 reasons:** the record states them faithfully, condensed and mostly in my words. The only misstatement is the response in item 1. My problem 6 (R departs from the Methods) is not among the reasons, but finding 5 covers its substance.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Wrong random draws | Resolved. Each claim uses its own seed and the same draw in every row. |
| 2. Foveation constant for NS.F | Resolved for table1-nsf-salience (79.27 and 79.58, below 80.03). The new main setting raises the issue in section 1. |
| 3. 240 Hz reading | Resolved. All variants were run, empty maps are counted (88% and 28%), and motion is given no weight. |
| 4. Clip selections | Resolved. All 19 were scored. |
| 5. Gain not specific to gaze | Resolved. The caveat is in the conclusions, Summary, README and finding 9. |
| 6. R departs from the Methods | Resolved as a stated assumption. Figures 4b and 4c were added. |
| 7. Photograph brightness | Mostly resolved. It was tested at 400 pixels only. |
| 8. Short runs | Resolved, apart from the wrong "main setting" label. |
| 9. All traces only in NS.NF | Resolved. The reason is given, and 93 traces were run in all variants. |
| 10. Random score is 100% by construction | Resolved. It is stated. |
| 11. Human-derived score | Reported as unresolved. 2.0 degree blobs give 53.84. |

**What remains that bears on a conclusion**
- **intensity-least-affected:** it depends on a two-constant setting chosen after the scores were known. Printing the outcomes for NS.F and S.F both at 640 pixels needs only runs already made.
- **table2-variant-barely-affects-random:** mark it seed-sensitive and mention the selection B failure.
- **README:** state the two distances and when the change was made.
- **S.F and human-derived scores:** the causes of the low S.F score (63.63 against 77.24) and the high human-derived score (76.34 against 52.21) are unknown. all-variants-between-humans-and-chance rests on both, and the record says so.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. Two of the nine findings carry a severity, both `minor`:

- **Finding 1 (260 samples in the header against first frame at 271):** cell 6 shows it. Observer CZ fits best at 268 samples dropped (0.4 px), with 1.2 px at 270 and 17.7 px at 260. This rests on one trace of one clip. `minor` is right, because the README gives the correct sample and the shift is 42 ms.
- **Finding 2 (gaze outside the display):** cell 15 shows it, with 2,947 of 1,729,489 samples overall and 1,140 in selection A. `minor` is right, because the values show it and the README warns of it.

No finding gives `versions` or `fixed_in`. The data check (cell 3) shows no duplicate traces and nothing else that would be critical.
