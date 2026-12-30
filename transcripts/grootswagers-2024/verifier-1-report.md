**Verifier report, round 1: doi:10.1371/journal.pcbi.1011760 on ds004357 v1.0.1**

The claims file holds 33 claims, and both notebooks together test all 33. My outcome is "reproduced" for every one. Several hold under only one of the readings their criterion allows, and one changes with the reference used. "Recorded" is the notebook's main analysis. "Deposited" is its variant with sub-07 to sub-16 average-referenced.

## A. Outcomes

Cells are in `reproduce_decoding.ipynb` unless marked S (`reproduce_similarity.ipynb`).

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-features-decodable | reproduced | All eight onsets exist (68 to 96 ms). Reading (b) holds. Reading (a), all below 90 ms, fails because orientation is 92 and 96 ms (cell 15). |
| table1-feature-onsets | reproduced | 8 of 8 are within tolerance. Only SF at 6.67 Hz is not exact: 68 against 72 ms, with BF 10.3 at 68 ms (cell 17). |
| table1-feature-peaks | reproduced | 8 of 8 are within tolerance. Contrast at 20 Hz is 96 against 100 ms (cell 19). |
| fig2a-peak-order | reproduced | The order holds at both rates and in 120 of 120 subsets (cell 21). |
| fig2a-orientation-weakest | reproduced | Orientation has the lowest peak and the latest onset at both rates. All four features have BF > 10 together at 49 and 20 points (cell 23). |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms, or 68 to 72 ms with central 95% intervals (cell 25). |
| fig2a-20hz-later-onset | reproduced | Colour and contrast are both 8 ms later at 20 Hz. Colour is later in only 87 of 120 subsets (cell 27). |
| fig2a-peaks-same-across-rates | reproduced | Differences are -4, 0, 0 and 0 ms (cell 29). |
| fig2a-higher-accuracy-667 | reproduced | 6.67 Hz is higher for all four features under both readings (cell 31). |
| fig2a-central-occipital | reproduced | The best channel is in the wider set (b) in 16 of 16 cases. It is in the strict set (a) in 15 of 16; the exception is 20 Hz orientation, second peak, at O9 (cell 33). |
| fig2a-double-peak | reproduced | 4 of 4 features show the pattern at both rates (cell 35). |
| fig2b-two-stages | reproduced | Reading (b) holds for 4 of 4. Reading (a), the block-mean BF, holds only for SF and contrast, which alone would be partial (cell 38). |
| fig3-individual-subjects | reproduced | Reading (b) holds: 16 of 16 for SF, colour and contrast, and 15 of 16 for orientation. Reading (a) fails on sub-08 (cell 41). |
| disc-prolonged-decoding | reproduced | Only reading (c) holds in all four cases, with shares of 0.93, 0.93, 0.88 and 0.76. Reading (a) fails for 20 Hz contrast (end 240 ms) and (b) for 6.67 Hz SF (end 560 ms) (cell 43). |
| fig4-colour-contrast-by-sf | reproduced | Both features fall with SF, and every pair marked in Figure 4 has BF > 10 (cell 47). |
| fig4-sf-contrast-by-colour | reproduced | Levels 3 and 4 exceed 1 and 2, and all needed pairs have BF > 10 (cell 49). |
| fig4-sf-by-contrast | reproduced | Level 1 is highest. BF is 16.3 against level 3 and 3.2e4 against level 4 (cell 51). |
| fig4-colour-not-by-contrast | reproduced | No pair has BF > 10, and the largest BF is 0.177 (cell 53). |
| fig4-no-orientation-interactions | reproduced | 0 of 36 pairs have BF > 10 as recorded. The deposited variant has 1 of 36 (cell 55; see B1). |
| fig4-orientation-above-chance | reproduced | Reading (a): 12 of 12 means are above 0.25. Reading (b) holds for only 9 of 12 (cell 57). |
| s6-interactions-20hz | reproduced | All five directions hold with BF(1-4) > 10, with the contrast window at 100 or 96 ms (cell 59; see B2). |
| fig5b-conjunctions-reliable | reproduced | All four have onsets, at 80 to 104 ms (cell 63). |
| fig5b-orientation-conjunctions-absent | reproduced | Neither has three consecutive points. Orientation x colour has two single points, 168 and 244 ms (cell 65). |
| table1-conjunction-onsets | reproduced | 9 of 9 onsets match exactly, and the three empty cells are empty (cell 67). |
| table1-conjunction-peaks | reproduced | The 8 deciding peaks, and all 12, match exactly (cell 69). |
| fig5b-onset-progression | reproduced | Onsets are 80, 84, 88 and 104 ms, in strict order in 117 of 120 subsets (cell 71). |
| fig5b-conjunction-onset-later | reproduced | Differences are 16, 12, 8 and 12 ms (cell 73). |
| fig5b-sf-colour-peak-later | reproduced | The difference is +8 ms, in 120 of 120 subsets (cell 75). |
| disc-conjunction-shorter | reproduced | 4 of 4 are shorter under both readings, and the features are maintained in 4 of 4 (cell 77). |
| methods-models-orthogonal | reproduced | r = -0.00757 (p = .171) and -0.00727 (p = .189) (S cell 5). |
| fig6b-behaviour-feature-models | reproduced | r = .567, .497, .118 and .054, all p < .001 (S cell 7). |
| fig6d-neural-behaviour-timing | reproduced | Onsets of 80 and 84 ms and peaks of 108 and 112 ms are exact (S cell 13). |
| fig6d-neural-behaviour-sustained | reproduced | Reading (a) holds: 268 ms at 6.67 Hz. Reading (b) fails, as 20 Hz lasts 104 ms (S cell 15). |

**Chance levels.** The notebook uses 0.25, 0.5 and 0, as the paper does.

**Blocked claims.** None. The archive API confirms 100 files (74.7 GB), with raw EEG and epochs for all 16 participants. The triplet data are not in the archive; they are in the paper's repository, as the claims file says.

## B. Problems

1. **[affects a conclusion]** Cell 55, `average_reference`. `fig4-no-orientation-interactions` depends on the reference.
   - With the deposited reference, SF decoding at orientation levels 2 and 4 differs with BF 12.6, which the criterion would call not reproduced.
   - The recorded reference is the better main analysis. `run_preprocessing.m` has no re-referencing step.
   - By my count, recorded data match 39 of 41 Table 1 times exactly, against 35 of 41 for deposited.
   - The conclusion should state this sensitivity.

2. **[affects a conclusion]** Cell 59, `s6-interactions-20hz`. The absences reported at 6.67 Hz do not all hold at 20 Hz.
   - Colour by contrast has BF 53.8, 2470 and 18.1 for pairs 1-4, 2-4 and 3-4.
   - SF by orientation has BF 120 and 14.9 for pairs 1-3 and 3-4.
   - Orientation by contrast has BF 19.7 for pair 1-4.
   - The claims file excludes these from the decision, but "same trend in results" could be read to include them. "Reproduced" covers only the five named interactions.

3. **[affects a conclusion]** Cell 38, `fig2b-two-stages`. The result rests on the lenient reading (b), which needs only one point with BF > 10 among 100 to 121.
   - For orientation, train 1 and test 2, the block BF is 0.45 and 9 of 16 participants are below chance.
   - For colour, the same block has BF 8.2.
   - Below-chance transfer in both directions is firmly supported only for SF and contrast.

4. **[does not affect a conclusion]** Cell 43. `disc-prolonged-decoding` is met only by the registry's own threshold of more than half the points. The stated end times are not recovered for every case.

5. **[does not affect a conclusion]** Cell 41, `shows`. No false-positive rate is given for the Figure 3 rule. In my simulation, pure noise passes 1% to 29% of the time, depending on autocorrelation. That is far below 15 of 16. The "similar temporal dynamics" part is not judged, and the lowest orientation correlation is 0.03.

6. **[does not affect a conclusion]** Cells 3 and 5, `load_events`. The sub-02 event rows come from the authors' derivative, because its `events.tsv` is wrong. This is well supported: the rates of all 60 sequences match the markers, and decoding is near chance with the `events.tsv` labels.

7. **[does not affect a conclusion]** Cell 33. The code's neighbour count of 4 was not run as a variant. The claims file rules for 5 channels, so this follows the criterion.

8. **[does not affect a conclusion]** `analyse_decoding`. The two-fold split alternates sequences, while the paper's code uses `cosmo_chunkize`. The notebook does not check that the two are the same. This is a variant only.

9. **[does not affect a conclusion]** `_loso_weights`. The approximate solver is not checked in the notebook. Against an exact LDA at realistic size, the mean difference was at most 0.00013. The largest for one contrast was 0.004, with a simulated extreme artefact.

10. **[does not affect a conclusion]** Cell 13. SF at 6.67 Hz has three points with BF > 10 before stimulus onset. They are counted but not located or discussed. They are not three in a row, since the onset search starts at -100 ms and returns 68 ms.

**Checks that passed**
- **Decoding:** main decoding, time generalisation, interactions and pairwise decoding equal independent exact LDAs on clean synthetic data. Searchlight differs by at most one trial.
- **Bayes factors:** they match direct numerical integration for both null intervals and for n = 14 and 16.
- **Filters:** the kernel has the expected cutoffs and no time shift.
- **Regularisation:** it matches the CoSMoMVPA source.
- **Leakage:** I found none; folds are whole sequences.

**Claims file:** I found no misreading of the paper. Every quote is verbatim, and the pairs it says Figure 4 marks agree with the repository's image. Some Table 1 tolerances are very wide (80 ms for the SF x contrast peak, 212 ms for the non-deciding orientation x contrast peak). The exact matches make this harmless.

## C. What I could not check

- **Real-data runs:** I did not download the data or re-run the notebooks, so per-participant values rest on the printed outputs. Saved arrays of participant by time accuracy would let me recompute every Bayes factor, onset and interval.
- **Epoch agreement beyond one point:** the match to the authors' epochs is shown only for Oz at 100 ms. The lowest correlation across all channels and times, per participant, would settle it.
- **Conjunction solver on real recordings:** an exact-LDA comparison for sub-06 and sub-09 at a few time points would show it directly.
- **Searchlight neighbours:** I could not compare them with the FieldTrip layout the paper's code uses. A printed neighbour list from that layout would allow it.
- **Pre-stimulus SF points:** their times and Bayes factors are not printed.
- **S1 to S8 Figs:** the image files were not supplied, and I did not open the repository's versions.
