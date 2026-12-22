**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| accuracy-by-category | blocked (data_missing) | The dataset has no chosen diagnoses and no correctness column (cell 12: the search for answer, correct or diagnosis columns finds nothing). The archive's file list (SHA256SUMS.txt) holds only the two AOI summary CSVs, the ECG images, the AOI figures and three documentation PDFs. Mouse_Clicks counts clicks on ECG AOIs, 49 in total. |
| accuracy-differs-chi-square | blocked (data_missing) | It needs the same answers as the claim above, so no part can be tested. |
| accuracy-by-ecg | blocked (data_missing) | Same reason. Tables/Table_2_ECG_abnormalities.pdf defines the ECGs and holds no participant responses. |
| total-fixations-by-category | partially_reproduced | Under mapping B with lead AOIs, all five medians are within tolerance (cell 20: students 2466, nurses 2173, technicians 2537.5, fellows 2422, consultants 1305), and consultants are lowest. Students are not highest in any of the 8 readings: technicians are, though the gap is small (71.5 fixations, Mann-Whitney p = .55, cell 21). The criterion requires students highest. |
| total-fixations-kruskal-wallis | not_reproduced | p ranges from 0.056 to 0.111 across all 8 mapping and AOI readings, and none is below 0.05 (cell 23). |
| fixations-per-lead-by-category | reproduced | Grid-cell reading (ii) with measure (b) or (c) puts all five medians within tolerance under both mappings: 10.82, 9.53, 11.13, 10.62 and 5.72 (cell 25). The 12-lead reading (i) fails on technicians. |
| revisitations-by-category | partially_reproduced | Technicians are highest and consultants lowest in all 16 readings (cell 29). No reading puts all five means within tolerance. The technicians' tolerance of ±0.06 is never met: their means run from 3.00 to 4.89. |
| revisitations-anova | partially_reproduced | 25 of 28 designs are significant at 0.05. None has F and eta squared both within tolerance: the largest F is 23.54 and the largest eta squared is 0.245 (cell 31). |
| heatmap-strategies | partially_reproduced | The lead-count reading meets 3 of the 4 orderings. Fellows (10.18) spread wider than nurses (9.67), so that ordering fails (cell 33). The entropy reading meets 2 of 4. |

The paper states no chance level. For the four-option accuracy task it would be 25%, but those claims are blocked.

**B. Problems**

1. [does not affect a conclusion] Cell 31, revisitations-anova: the ANOVA runs only on value reading (a), the mean over all cells. Reading (b), over visited cells only, is never run. It would not change the outcome: with 4 numerator df, F = 30.56 and eta squared = 0.36 together need about 217 error df, and none of the designs has that (55–58 per participant, 595–625 per participant and ECG, 715–751 per participant and lead).
2. [does not affect a conclusion] `ecg_gaze.FIVE_B` places the two general doctors with the students. The paper gives no basis for this; it is the author's assumption and is labelled as one. Mapping A, which leaves them out, is shown beside it and gives the same outcome for every claim. Under mapping A the fellows' median total, 2128.5, is much closer to the paper's 2135 than mapping B's 2422. That suggests the resident may not belong with the fellows, but no outcome changes.
3. [does not affect a conclusion] Cell 26: for fixations-per-lead-by-category, the spread (IQR/1.349 and IQR) is printed only for the 12-lead reading (a). It is not printed for the grid reading (b), which is the pairing that reproduces. The criterion does not decide on spread, so this only leaves the comparison incomplete.
4. [does not affect a conclusion] Cells 14 and 20: 139 of 630 displays last under 29 s, and 7 of the 9 consultants have at least one. Their low fixation totals may partly reflect shorter viewing. The notebook reports this but does not test whether it matters. The paper presumably used the same recordings, so the comparison still holds.
5. [does not affect a conclusion] The claims file's header says the fixation filter is not given. The paper indeed does not give it, but the dataset's PhysioNet page does: iMotions I-VT, 20 ms window, 30°/s, no gap fill, no merging, no discarding. The notebook uses the dataset's own fixations, as the criterion requires, so nothing changes. This is a note on the claims header, not a misreading of the paper.
6. [does not affect a conclusion] The helper functions `cells`, `per_lead_readings`, `revisit_readings`, `spread`, `oneway` and `total_fixations` give correct results on synthetic inputs. In `oneway`, eta squared equals F·df1/(F·df1+df2), and the critical F matches scipy. In `cells("12")`, rhythm-strip labels such as "V3-3 NSR" and "V1-1" are correctly left out of the standard leads. I found no leakage, unit or selection errors.

**C. What I could not check**

- Whether some other plausible category assignment brings the Kruskal-Wallis p below 0.05. The 12-standard-lead reading is already at p = 0.056. For example, the dataset has 15 nurses and 18 students against the paper's 14 and 19. A table of Kruskal-Wallis p for each single-participant reassignment between nurses and students would settle it, along with a run with the six Table 1 groups.
- The spread for the reproducing per-lead pairing (mapping B, grid cells, mean) set against the paper's SD from the IQR. One added line of IQR/1.349 and IQR per category would show it.
- The text of Tables/Table_2_ECG_abnormalities.pdf: my download came back empty, so I relied on the project page, which describes it as ECG definitions. Printing its text in the notebook would confirm it holds no answer key.
