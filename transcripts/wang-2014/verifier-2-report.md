# Verifier report, round 2: Wang et al. (doi:10.1038/nn.3904) on CRCNS hc-5

The claims file and the attempt record each hold 29 claims: 26 blocked, 2 reproduced and 1 partially reproduced. I did not re-run the notebook or download the dataset.

I wrote an independent version of the model from the supplement's equations (different random numbers, trough-to-trough cycles). It matches cell 23 closely:

| Condition | Mine | Cell 23 |
|---|---|---|
| Theta, no cues: sweep/drift speed ratio | 4.54 | 4.54 |
| Theta, no cues: field length (cycles) | 3.01 | 3.01 |
| No theta, cue at v/2, v, 2v: field length (cycles) | 8.17, 5.82, 3.34 | 8.34, 5.90, 3.32 |
| No theta, I = 6 and 10: bump speed (rad/s) | 6.17, 14.77 | 6.35, 14.85 |

The correction to the cycle windows is right.

## 1. Outcomes and assumptions

| Claim | Recorded outcome | Agree? | Comment |
|---|---|---|---|
| fig3c-model-theta-builds-fields | partially_reproduced | **Yes** | Sequences are in 5/5 seeds with theta and 0/5 without. Field length sits on the three-cycle threshold (3.01; 2/5 seeds above). In 20 further seeds of mine the mean was 3.02, with 15/20 above. |
| fig3d-model-cues-keep-fields | reproduced | **Yes** | Holds at v/2, v and 2v, and at 1.9 rad/s. v/2 is now a valid test. |
| figs10-model-dc-no-fields | reproduced | **Yes** | Holds at I = 6 and 10 in 5/5 seeds, not at I = 4. |
| The 26 claims on recorded data | blocked, data_missing | **Yes, all 26** | No session is identified as muscimol, saline, pre or post, and there is no linear track. |

**Assumptions behind the three `assumed: true` outcomes.** All are stated and reasonable:
- noise independent in each unit;
- 5 as the stationary standard deviation;
- I = 10 as the "high" DC level (figs10).

The fig3d record says the outcome "rests on the noise reading". That is fair for the five seeds shown, but it depends on those seeds. With shared noise at speed v, I found fields above three cycles in 14 of 21 seeds (mean about 3.25), against 2 of 5 (mean 3.00) in cell 36. This does not change the outcome.

**Claims file against the paper.** These misreadings stand; the record says the first three are referred to a reader.
- fig3c says the paper gives no measure of model fields or sequences. The legends of Supplementary Figures 9b, 9g and 10c describe such plots.
- fig2h and fig2i cite the wrong panels. The Results cite Fig. 2g for maze information and Fig. 2h,i for order.
- fig3d's "slow" and "fast" cue speeds are guesses. My round-1 readings from the panels were about 1.9 and 4 rad/s.
- The opening comment says the figures were not rendered, which explains the first point.

## 2. Sentences the outputs do not support

**Bearing on how a conclusion reads**
1. **README:** "The model otherwise behaves as the paper's supplementary figures show."
   - Cells 41–42 and the figs10 notes contradict this. The bump in Supp. Fig. 10b circles in about 0.07 s (85–90 rad/s), against 14.8 rad/s at I = 10 and 57.6 at I = 100.
2. **Cell 34:** "So the model appears to be the paper's".
   - This is too strong given that mismatch. The duration match also relies on a 5% edge, one of four edges tried.
3. **Cell 34 and fig3c notes:** the statement is "better supported than the half-peak measure alone suggests".
   - This is supported only for fields with theta. The notebook never prints the 5% edge without theta. In my runs that value was 3.3 s, longer than the 0.87 s with theta, because scattered activity rarely falls below 5% of its peak. The 5% edge therefore cannot show that removing theta disrupts fields.
4. **Cell 38 heading:** "not under the shared-noise variant".
   - The same cell reports 5/5 seeds at v with shared noise of 5/√2. Cell 26 also shows 5/5 at v and 2v with shared noise of 0.354. It should say "shared noise with s.d. 5, five seeds".
5. **Deviations of all three model claims:** at 35.4 "no sequences or long fields form even with theta".
   - This is true only for independent noise. With shared noise, cell 26 shows sequences in 5/5 seeds with theta. Cell 27 has the qualifier; the record does not.
   - "5/sqrt(2), which gives the same results" needs the same qualifier.

**Data description (no outcome affected)**

6. **Finding, format_error:** "In 9 of the other 10 sessions the stored spike phase equals ... only 5 to 41%". Cell 11 shows **8** of 10; `i01_maze08.001` and `i01_maze15.002` are both 100%.
7. **Cell 17 and finding:** x reaches about 1,300 "in five alternation sessions". Cell 11 shows **six** (1,238 to 1,328).
8. **Cell 17, cell 43 and finding:** the descriptor's field list, including `Laps.lapID`, "matches" or "fits only" the three MATLAB 7.3 files. The 7.3 file listed in cell 9 has no `Laps/lapID`, so the match is partial.
9. **Cells 0 and 43:** "15-20 s wheel runs". Session medians run from 15.3 to 23.1 s and single runs from 12.1 to 94.0 s (cells 10, 15). Cell 18's "15-20 s and more" also misses the 12.1 s minimum.
10. **Cell 0:** "none of these recordings is in the data set"; **cell 43:** "the data set holds none of the recordings the claims rest on". Cell 17 says only that none could be identified. The repeated "none in the data set" in the record's notes has the same problem.
11. **Cell 8:** the ten MATLAB 5 files are "in the ten alternation and home-cage archives". They are seven alternation, one home-cage and two platform sessions (`i01_maze13.002`, `i01_maze15.001`).
12. **Finding, metadata_insufficient:** "The MS in every file name". The files of `i01_maze16.002` printed in cell 6 are named `i01_maze16-002...`, without MS.
13. **cells-per-recording notes and cell 21:** "strictest reading". The side-arm reading with otherwise equal settings gives fewer place cells (3.9 against 13.9, cell 20).

The other numbers I checked in the Result sections, Summary, README and notes match the outputs.

**My round-1 reasons in the record.** They are faithful in substance, mostly in my words, and every `agrees` value is correct. Two omissions matter:
- **fig3c:** it says no other sigma reading was run, but drops my result that 5/√2 gave 4/5 seeds above three.
- **fig3d:** it drops my point that the loss of sequences was decided entirely by the 0.1 population-rate threshold, with one false "sequence" under shared noise.

## 3. Round-1 points

**Resolved**
- **B1:** fig3c is recorded as partial, with the threshold problem explained.
- **B3:** four sigma readings were run for all three claims.
- **B4:** cell counts are shown as a variant.
- **B5:** the conflict with the descriptor is addressed.
- **B6:** the block now rests on the metadata, and the low-theta sessions are named.
- **B7:** the panel speeds were run.
- **B8:** the speed ratio (1.0 without theta, 5.0–33.4 with it at the criterion's speeds) now separates cue drift from sequences. The threshold sweep changes nothing under the adopted noise.
- **B9:** `simulate` defaults to the adopted noise.
- **B10:** cue strength was tested; at v, fields need I_L of 2 or more.
- **B12:** runtime, MD5 checks (13 of 13) and shifted-mask ratios are fixed.
- **Section C requests:** the session table, rasters, edge durations, speed ratio and DC/noise grid were added.

**Partly resolved**
- **B2:** the comparison with Supp. Fig. 9 was added, but the claims-file misreading is still open. Its interpretation needs the limit in item 3 above.
- **B11:** the panel citations are referred to a reader.

I was not given `questions/wang-2014.yaml`, so I could not confirm that these questions are there.

**What remains that bears on a conclusion**
1. **fig3c:** the outcome depends on the undefined field edge. Print the 5, 10 and 20% durations without theta, and limit "better supported" to fields with theta.
2. **fig3d:** the shared-noise result needs more seeds, or wording that says it is borderline and depends on amplitude and seed.
3. **figs10:** the roughly sixfold speed gap from Supp. Fig. 10b is unexplained. It is disclosed in the record and notebook, but the README sentence contradicts it and should be corrected.

None of these changes an outcome.

**Not checked this round:** the supplementary figures themselves. Only the paper's text was available, so comparisons with plotted values rest on my approximate round-1 readings and the author's.
