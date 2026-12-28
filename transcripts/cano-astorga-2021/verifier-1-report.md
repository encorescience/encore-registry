**Blinding note.** The author's outcome table was not removed: it is in cell 45, along with prose on differences and findings. I saw it while reading the notebook. I derived the outcomes below from the outputs and the claims file, but this review is not blind.

## A. Outcomes

The claims file has 32 claims. The notebook tests 11 and treats 21 as blocked.

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| table2-density-overall | reproduced (weak) | Cell 17, frame A gives 0.509 (mean over cases) and 0.504 (pooled), against a tolerance of 0.49 to 0.71. It uses 5 of 8 cases and depends on dropping AB1-S2: with it, the values are 0.486 and 0.468. Frame C pooled is 0.489, also just outside. |
| supptable1-density-by-case | not_reproduced | Cell 19: 2 of 5 cases (AB1, H18) are within tolerance in frame A under every reading. Only frame C without artifact correction reaches 3 of 5. H60, H47 and H94 are absent. |
| supptable1-counts-by-case | not_reproduced | Cell 21: only the autopsy cases are comparable, and only AB3 is within 10% in frame A (AB1 412 against 605, AB2 469 against 395). Frame B gives 2 of 3. AB1 cannot pass, because its files hold 500 synapses in total. |
| table2-as-ss-ratio | partially_reproduced | Cell 28: P = 0.56 (Yates 0.66), but AS is 96.53% and 96.86%, both above tolerance. |
| supptable1-as-percentage-by-case | partially_reproduced | Cell 30: 3 of 5 cases (AB2, H38, H18) are within tolerance under every reading. AB1 (99.2 to 99.5%) and AB3 (about 97.4%) are not. |
| suppfig4-random-spatial-distribution | not_reproduced, by the letter of the criterion only | Cell 33: 0 of 10 stacks fit under all four readings with the main seed, against 0.955. The rule as run would also reject almost all truly random data (B2), so this is not evidence against the paper. |
| supptable1-nearest-neighbor-by-case | partially_reproduced | Cell 25: 4 of 5 cases are within tolerance (neighbours among counted synapses). AB1 is 756 nm against a lower limit of 777 nm. All 5 pass in one variant that keeps AB1-S2. Three cases are absent. |
| table3-as-larger-than-ss | partially_reproduced | Cell 36, frame A: autopsy P = 2.4e-12, biopsy P = 0.055. Three of four means are outside tolerance. The biopsy P value is 0.0087 to 0.058 across the `sas` variants, but the outcome is partial either way. |
| supptable2-sas-area-by-case | partially_reproduced | Cell 38: AS exceed SS in 5 of 5 cases, but most means are outside tolerance under both area measures. AB1 has only 2 SS. |
| fig8ab-sas-distribution-as-vs-ss | partially_reproduced | Cell 40, frame A: autopsy P = 7.2e-11, biopsy P = 0.19 with 15 SS. Biopsy reaches P < 0.05 only when the high faces exclude (0.040). |
| fig8c-as-size-same-autopsy-biopsy | partially_reproduced, by the letter of the criterion only | Cell 42: MW on cases P = 0.8, KS P = 0.0013. The MW result could not have been significant (B3), and the KS test contradicts the claim in every variant. |

### Blocked claims

I checked the EBRAINS file list and metadata record. They show 10 `.xls` files, 10 `.seg` files and 2 PDFs, for AB1 (3 stacks), AB2 (2), AB3 (2), H18 (1) and H38 (2). There are no images, and no files for H47, H60 or H94.

| Claim | My outcome | Could any part be tested? |
|---|---|---|
| sample-stacks-and-synapses | blocked: data_missing | No. 10 of 22 stacks are present. |
| table2-density-autopsy-lower | blocked: data_missing | Yes, the autopsy mean, since all 7 autopsy stacks are present. It is 0.515, within 0.49 ± 0.05 (cell 23, without AB1-S2). The comparison cannot be tested: 3 against 2 cases gives P of at least 0.2. The available biopsy mean (0.499) does not show the stated direction. |
| table2-nearest-neighbor-distance | blocked: data_missing | Yes, the autopsy mean. It is 747 nm (counted) or 723 nm (all), both outside 817 ± 51. The comparison cannot be tested, for the same reason. |
| suppfig3-disector-matches-direct, disector-as-ss-ratio | blocked: data_missing | No. Both need H47. |
| size-frequency-higher-density | blocked: data_missing | No. It needs H47 and the TEM images. |
| table4-shape-proportions, macular-share-overall, supptable3-shape-by-case, fig4b-shape-autopsy-vs-biopsy, fig4c-perforated-more-as-autopsy, fig4d-no-shape-preference-biopsy, suppfig5-macular-as-smaller | blocked: data_missing | Not with the paper's labels. Cell 44 shows that hole size in the voxels does not stand in for them. |
| fig9-target-distribution, fig10-as-prefer-spines-ss-shafts, target-as-ss-ratio, targets-overall-as-spines-ss-shafts, supptable4-targets-by-case, fig10-as-spine-heads-biopsy-higher, fig11-single-as-per-spine-head, suppfig6-as-spine-heads-larger | blocked: data_missing | No. There are no images or target labels. |

## B. Problems

1. **[does not affect a conclusion]** Cell 45: the author's outcomes were left in the notebook given to the verifier. This affects the independence of this round, not the analysis.

2. **[affects a conclusion]** Cells 32 and 33, `csr_test`: the test cannot tell random from non-random stacks as it is set up.
   - The notebook's own null shows that only about 40% of random patterns pass. With that rate, 21 or more of 22 passing has a probability of about 6e-8, so the paper cannot have used this rule.
   - The 40% is also too generous. It uses points uniform over the whole box, while real centroids are depleted near the exclusion faces (reading a) and near the image borders, where cut synapses are missing (reading b).
   - I simulated 200 truly random stacks with finite-size synapses and applied the counting rule. The strict rule passed 38% of ideal patterns, 10% under reading (a) and 0% under reading (b). The failures were mostly F and K above the envelope, the pattern seen in most of the real stacks.
   - The simulation assumes a synapse density of 0.6 per um3 and a mean diameter of 420 nm.
   - The 0 of 10 result is therefore expected even under randomness. The calibrated variant in cell 33 does not reject 8 to 10 of 10 stacks, which is closer to the paper's statement.

3. **[affects a conclusion]** Cell 42: the Mann-Whitney test on 3 against 2 cases has a minimum P of 0.2, so "no difference" is guaranteed. Cell 23 uses this same limit to block two other claims, but cell 42 does not mention it. The "partially" outcome rests entirely on this test. The stack variant (7 against 3) can reach P = 0.017 and gives 0.38. The synapse-level variant gives 9.6e-5.

4. **[affects a conclusion]** Cells 14 to 25: dropping AB1-S2 is the author's own choice.
   - It is reasonable, because the stack is clearly unfinished, and the variant is shown.
   - It decides whether density-overall passes, and it moves AB1 in or out of tolerance in the density and nearest-neighbour claims.
   - The stated reason is incomplete. Over the segmented depth alone, I get a density of about 0.27 per um3, roughly half that of the other AB1 stacks, so the segmented part is sparse too.

5. **[affects a conclusion]** Cells 10, 28, 30, 36 and 40: SS are nearly absent in AB1 (2 of 500) and few in AB3, H18 and H38. The notebook reports this. All SS results therefore describe incomplete annotation: autopsy SS come mostly from AB2 (33 of 44), and the biopsy tests have 13 to 18 SS. The non-significant AS:SS test is weak evidence of equality.

6. **[does not affect a conclusion]** `FRAMES`, cell 5: the frame position is an assumption, stated and varied. Frame A was tuned to the paper's disector area and CF volumes, which is reasonable. The counts outcome would become partial under frame B, and density-by-case would become partial under frame C, but both frames fit the printed volumes less well.

7. **[does not affect a conclusion]** `image_offset`, cell 5: the image position is poorly recovered in some stacks. The bounds cross in AB2-S1 (median gap -229 nm in y, 19 synapses outside the image), and the gaps are wide in AB1-S2 and H38-S1. No output shows how this uncertainty changes the counts.

8. **[does not affect a conclusion]** `sas`, cells 7 and 8: the area measure is tested only on flat disks.
   - My tests gave an annulus within 0.1% and a small disk within 1.5%. A strongly curved cap came out about 11% too large.
   - The ratio to the paper varies by case from 0.81 to 1.08, so no single scale factor explains the gap. Failures on absolute area cannot be assigned to the data or to the algorithm.

9. **[does not affect a conclusion]** Cells 17 and 23: claims with incomplete samples are handled unevenly. Density-overall is tested on 9 of 22 stacks, while two autopsy means with all stacks present are reported only inside blocked claims.

10. **[does not affect a conclusion]** Claims file:
    - `target-as-ss-ratio` has no criterion, and `targets-overall-as-spines-ss-shafts` has no outcome rule.
    - The suppfig4 criterion sets a pass rule that cannot give the paper's figure even for random data (B2).
    - I found no misreading of the main text. The claims file's recomputed chi-square and disector values match mine.

**Checks that passed.** Shrinkage directions and units are right. `counted` is unbiased in simulation under both exclusion choices (ratio 0.996). `chi2_2x2` gives the expected values from Table 4. Results derive from the loaded data, and the paper's values are used only for comparison and for setting the frame. No model is trained, so leakage does not arise.

## C. What I could not check

- **Supplement values.** The supplement is not in my materials. I could not confirm the case values in the claims file, or the perforated and fragmented shares typed into cell 44. A printed source reference beside each would help.
- **Protocol and archive pages.** `docs/protocol.md` and `docs/archives/` were not provided. I worked from your instructions and the public API.
- **Data descriptor PDF.** I did not download it. It might explain the "9 valid stacks", the unfinished stack or the frame margins. Quoting its relevant passages in the notebook would settle this.
- **Loading code on real files.** I did not run `read_segmentations` or `image_offset` on the data. Cell 3 supports the first. For the second, counts recomputed at the upper and lower offset bounds would show the sensitivity.
- **Spatial test on the real stacks.** I could not rerun it with a suitable null. An output where the simulated patterns pass through the same counting rule, or where the box is shrunk to exclude the depleted margins, would make this claim testable.
- **SAS against EspINA.** No EspINA areas are in the files. Areas for even a few synapses would calibrate `sas`.
