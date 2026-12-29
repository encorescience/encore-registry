**Round 2 verification: DANDI:001776, Feyerabend, Pommer et al. (2026)**

The claims file has 39 claims. The attempt record has 39 outcomes: 17 reproduced, 10 partially reproduced, 8 not reproduced, 4 blocked. The README and the Summary (cell 147) give the same counts. I worked from the printed outputs, `marmo.py`, the claims file and the paper's text. I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 39 outcomes.** Those that need a comment:

| Claim | Recorded outcome | Comment |
|---|---|---|
| etype-labels | partially reproduced | I said reproduced in round 1 and now accept partial. No identifier matches, so the criterion requires the new classification. That gives FSI 19 and 11 against 22 and 16 (cell 43). The feature match is still the better evidence for the link. |
| sfig2-amplifier-ap-height | reproduced | My round-1 table had no row for this claim, so this is my first stated outcome. AP height interval is 0.657 to 0.986 with HEKA higher. The half-width interval is -0.521 to 0.287 and includes zero (cell 130). |
| sfig4c, fig5c, fsi-burst-latency-ahp, fig6b length, fig6b endings | not reproduced | Changed to my round-1 outcomes. I agree. |
| table1-fsi-rin-rheobase | partially reproduced | This is a weak partial. Neither half holds in full: Rin fails its test and rheobase fails its V1 median. The partial rests on the direction of rheobase and on the Rin medians. |
| fig5d | partially reproduced | It holds only with adaptation reading (b). fig5b is reproduced only with (d), which the author takes to be the paper's measure. With (d), V1 EXC rho is 0.503, below the 0.509 limit (cell 107). The criterion allows "one reading", but the record should say the two claims rest on different measures. |
| fig4d | reproduced | It also needs RinSS, while the Table 1 Rin medians fit only RinHD. With RinHD the interaction just misses. The criterion allows this. |
| fig3d-ppv | partially reproduced | It depends on the seed, and the record marks it so. |

**Assumptions.** Nine outcomes are marked `assumed: true`: etype-labels, fig2b, both fig3b claims, sfig4c, fig3d, fig4d, fig5b and sfig2. Each assumption is stated and reasonable.
- **fig5b:** reading (d) is well supported, matching 78.7% of cells against at most 12.2% for the listed readings (cell 79).
- **fig4d:** the code's time constant matches 87.2% of cells against 1.8% (cell 104). The outcome would fail with the supplement's definition, and this is stated.
- **fig4e (minor inconsistency):** it rests on the criterion's frustum-area assumption but is not marked, while fig2b and sfig2 are marked for assumptions of the same kind.

## 2. Sentences the outputs do not support

**Contradicted by the outputs**

1. **Cell 88:** "The seven weakly matched cells and the unit of the holding limit change no comparison that a claim tests."
   - Cell 87 shows the NFSI median instantaneous rate crossing 0.05 without the seven cells (0.097 to 0.046).
   - `table1-feature-counts` tests that comparison. NFSI would go from 5 to 6 significant features.
   - Cell 87 also leaves out the adaptation measures, the correlations and the models, so it says nothing about those claims.
   - The same error is in the etype-labels note ("without them no comparison that a claim tests changes") and in its response. No outcome changes, because FSI stays at 6.
2. **Finding 2:** "24 of the 45 reconstructions the paper reports are in the files, 20 of 31 EXC …, 3 of 14 FSI … and one spiny cell that is not in the paper's list."
   - This contradicts itself: 20 + 3 = 23 of the paper's 45.
   - The Summary's "21 of 45 reconstructions are missing" (cell 147) should then be 22.
   - "Not in the paper's list" was checked only against the 23 lengths of Figure 4B (cell 92), not the 31 of Figure 6.
3. **Cell 114:** "corrected over the two correlations, as the paper does". The record has "as the paper corrects".
   - The paper does not state the family, and the claims file says so.
   - The paper's own raw values (0.004 and 0.010, cell 113) corrected over two give 0.008 and 0.010, not the printed 0.0106 and 0.0167. No outcome changes.
4. **Cell 28:** the removed spikes changed "the classifier numbers by about a point".
   - The marmoset medians I recorded in round 1 (84.3 and 88.6) are unchanged, and the PPVs moved by 0.1.
   - The "28 feature values" are printed nowhere, here or in the record.

**Misleading or overstated**

5. **Cell 56:** "The failed Rin test depends on two cells"; the record says "these two cells".
   - Cell 55 shows it depends on the V1 cell alone. Without that cell p = 0.023; without the LPFC cell p rises to 0.089.
   - The LPFC cell, the only one traced, works against the failure. The untraced V1 cell causes it.
   - The last finding has the same problem: it names the LPFC cell as its subject and implies that the pair decides the test.
6. **Cell 134:** "Nor do the unexplained point types give a surface that a depth could be measured from". The soma-depth note says the same.
   - Cell 141 shows types 18 to 20 in M13G as three sets of lines about 1300 µm wide, at successively different y ranges, on 8 z levels. That pattern could be layer or pial borders.
   - The notebook itself says that what they outline "is not said". The supported statement is "not identified".
   - This is one LPFC cell, so the claims stay blocked.
7. **Cell 147:** "The recordings themselves are complete and consistent with the paper." Completeness was not tested. Rin equals the paper's in 80% of cells and the resting potential in 58% (cell 11).
8. **Cell 111:** the 20 ms rule "picks other cells than the paper". It picks rows 17, 22 and 238, and row 17 is one of the paper's three (cell 110).
9. **Cell 147:** the list of comparisons lost on animal medians is incomplete. EXC adaptation (p = 0.10, cell 79), NFSI sag ratio (0.071, cell 70) and NFSI resting potential (0.067, cell 85) also lose significance.
10. **Cells 10 and 13:** the match is described as resting on feature values alone.
    - `match_cells` also gives 2 points for belonging to the same subject as neighbouring rows.
    - For the seven weak cells, agreement on amplifier is therefore not fully independent evidence.

**Not shown in the notebook**

- The earlier runs in cells 28 and 41, the fig3d note and the verification text cannot be checked. Cells 28 and 41 and the fig3d note say so.
- The verification text says "so the processor is not the cause" and "No outcome changes because of it" without any printed support.

All other result, Summary, README and record numbers match the outputs.

**My round-1 reasons.** 37 of the 38 rows I wrote are quoted verbatim. Two entries need correcting:
- **fig4b:** "rather than 23" was changed to "and not 23". The meaning is the same.
- **sfig2:** the "reason" is my count sentence, not a reason for this claim. Replace it with the reason in section 1.

## 3. Round-1 points

**Resolved**

| Point | How it was resolved |
|---|---|
| 1 | `burst_mean` is labelled as found by matching and never decides. |
| 2 | The 65% hero sweep is shown for all burst claims. |
| 3 | Reading (d) is disclosed and compared cell by cell. |
| 5 | The circular fit is stated. |
| 6 | The circular truth is stated, and the 70 named cells were run. |
| 7 | The classifier differences are stated. |
| 8 | Principal components were also fitted without the test cells. |
| 9 | The repeated human test set is stated. |
| 10 | The random-effect grouping is stated as an assumption. |
| 11 | The 1.5 ms trough was run and gives the same rho. |
| 12 | Both time constants were run. This turned out to matter for fig4d. |
| 13 | The port now removes events under 1 ms apart. |
| 14 | The holding limit was run in pA. |
| 15 | The corrected p-values with soma depth are shown. |
| 16 | The 20 ms rule is labelled as never used to judge. |

**Partly resolved**
- **4:** the LPFC cell is traced, but the V1 cell that decides the test is not.
- **17:** animal medians are stated, but the list is incomplete (item 9 above).
- **18:** the hero sweep, time constant and trough definitions are now questions to a reader and remain open.
- **SWC types:** described, but not identified (item 6 above).

**What remains that bears on a conclusion**
1. **fig4d** depends on which time constant the paper used.
2. **fig5a, fig5d and fig5f** depend on the hero-sweep definition. With the 65% wording the EXC burst difference is lost (p = 0.056), and the fig5d EXC pattern fails.
3. **The FSI Rin test** depends on one untraced V1 cell, sub-A22W_ses-20220617T152721.
4. **fig3b (marmoset)** is not a clean refutation, because the forest settings and scaling are unknown. The notebook says so.
5. **fig5b and fig5d** rest on different adaptation measures.

**Claims file, to report only.** The points from round 1 stand: it treats the code's hero-sweep rule as the 65% wording, omits the 1.5 ms and 66% definitions, and does not list the adaptation form that fits the published medians. I found no new misreading.

## 4. Critical findings

No finding is rated `critical`. Of the 22 findings, 4 are `major`, 7 are `minor`, and 11 about the paper or its code carry no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`:
- **Current steps 1000 times too large (cell 145):** evident from the values, so `minor` is right.
- **Units of `bias_current` and `bridge_balance` (cells 144 and 142):** wrong unit labels, so `minor` is right.
- **Holding current in the stimulus trace (cell 143):** fully explained by the holding current in the file, so `minor` is right.
- **Three files without a location (cell 140):** visible as 'NA', so `minor` is right.
- **Duplicates and clocks (cell 6):** no recording is deposited twice, and responses, stimuli and table agree in time.

The four `major` ratings are right. Finding 2 needs its count corrected (section 2, item 2). Finding 1 could add that 95 of the 205 Western files also lack a dendritic type (cell 136).
