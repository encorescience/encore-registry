## A. Outcomes

All 25 claims in the claims file are tested and none is blocked. I judged them under the notebook's adopted filters, v offline and iv online, and note where another reading changes the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-llp-above-chance | reproduced | The lowest subject-averaged AUC over all matrices, sizes, readings and seeds is 51.85% auditory and 58.8% visual (cell 11). It is above 50% everywhere, but only barely for P4 on auditory data. |
| fig2-visual-better-than-auditory | not_reproduced | At 4860 epochs, auditory P2 is about 65.5%, not above 70%. Visual P2 is about 93.7% and P3 is 85 to 92%, not at least 95% (cell 14). Partial needs auditory P1 and P2 both above 70%, and this fails in every reading and seed. Visual is higher than auditory for all four matrices. |
| fig2-naf-ranking | reproduced | The NAFs are 21.78, 38.30, 55.85 and 375.25, which I recomputed. The order holds at 8 of 8 points in both paradigms, all readings and all seeds (cell 16). |
| fig2-llp-needs-more-data | reproduced | Supervised exceeds LLP everywhere (smallest gap 1.03 points) and every curve rises (cell 18). |
| fig2-two-sequences-beat-three | reproduced | P2 minus P3 is 1.0 to 3.8 points auditory and 2.9 to 9.7 visual, and P2 has the lower NAF (cell 20). |
| fig3-n150 | reproduced (depends on filter) | Reading v gives -7.31 uV and 155.4 ms, with the non-target minimum below half (cell 24). Reading iii is partial. Readings i, ii and iv miss both means. |
| fig3-p300 | reproduced (depends on filter) | Reading v gives 1.87 uV and 396.2 ms (cell 26). Readings iii and iv are partial. Readings i and ii fail both. |
| table1-supervised-auc | reproduced | The mean is 97.75% under v. All readings give 94.2 to 97.75%, within 4.75 of 97.5 (cell 28). |
| homogeneity-bootstrap | partially_reproduced | Under v, the paired test on 31 channels finds S4 and S8 targets, and the two-sample tests find none; both are partial. The paired test on 29 channels finds three, which fails (cell 33). No combination gives S4 alone. |
| fig4-s11-sequences-similar | reproduced | The four S11 correlations are 0.931 to 0.980 under v (cell 35). Only reading ii falls below 0.9. |
| fig5ab-reconstructed-means | reproduced | S6 under v gives 0.936 for targets and 0.979 for non-targets (cell 38). Reading iv is partial (target 0.874) and reading ii fails. |
| fig5c-mean-convergence | reproduced (sentence 2 only) | Under v, sentence 2 has distance rho of -0.96 or -1.00, and O1/O2 goes from -22.6 to -9.0 uV (cell 40). The criterion accepts one reading. In sentences 1 and 3 the negativity does not weaken. |
| fig6a-online-accuracy | reproduced | 83.9% under (iv, b), and 78.8 to 85.2% over all readings, against 84.5 ± 8.45. Chance is 3.1%, against the paper's 3% (cell 44). |
| fig6a-accuracy-after-ramp-up | reproduced | 90.2% from character 8 on, against 33.0% for characters 1 to 7 (cell 46). |
| fig6a-all-but-s11 | reproduced | S11 is at 29.6% and the next lowest is S8 at 73.0%; both are fully recorded online (cell 48). |
| s11-low-snr | reproduced | S11 has the lowest AUC (89.21%), the smallest N150 difference (0.30 uV, next 2.81), and no significant homogeneity test (cells 33, 52). |
| s4-performs-well-despite-violation | reproduced | S4 is at 92.1% against a mean of 83.9%, with 0 post hoc errors (cell 50). S4's online selections are entirely recomputed. S4 is significant only in the paired tests, and not alone. |
| fig6b-post-hoc | not_reproduced | 8 subjects have at most one error, outside 10 ± 1. Readings i and ii give 6 and 5; iii, iv and v give 8 (cell 54). The criterion defines no partial outcome. Overall accuracy is high (96.8%). |
| fig6b-resolves-online-errors | reproduced | 73 to 83% of online errors are right post hoc under the adopted online reading, and at least 62% under any reading (cell 56). |
| fig7a-llp-steady-improvement | reproduced | The mean goes 74.0, 79.5, 86.2, 90.7% at 1, 5, 20 and 63 characters, with a minimum of 63.6% (cell 60). The whole-sentence reading also passes under v, narrowly (minimum 50.1%). |
| fig7a-em-dichotomous | partially_reproduced (depends on reading) | With v and bias, the claims file's best-supported EM reading, both groups are present in only 1 of 5 seeds, because 3 sentences rather than 4 are below 70% (cell 62). No bias, or bias with scaled features, gives 5 of 5. |
| fig7b-after-five-characters | reproduced | LLP spans 66.9 to 91.8%, inside 58.5 to 99, with 38 of 39 inside 65 to 90. All EM parts hold in 5 of 5 seeds with v and bias (cell 64). |
| fig7a-em-beats-llp-at-end | reproduced | EM is above LLP in 39 of 39 sentences. Mean EM is 98.4% against 97.5% supervised (cell 66). EM slightly exceeds supervised rather than "almost reaching" it, but it is scored on its training data. |
| fig7a-llp-and-em-lead-at-different-times | reproduced | Characters 1 to 3: LLP 76.0%, EM 56 to 59%. After 63: LLP 90.7%, EM 98.4% (cell 68). |
| optical-markers-improve-auc | partially_reproduced | The gain under v is 0.225 points (0.231% relative), positive but outside 0.5 ± 0.05 (cell 30). No filter reading falls within tolerance. |

## B. Problems

1. **[affects a conclusion] Filter choice (`llp.FILTERS`, cells 0, 7, 24, 26).**
   - Readings iv and v are the author's additions, and v is adopted over the claims file's best-supported reading i. This moves fig3-n150 and fig3-p300 from not_reproduced to reproduced.
   - The assumption is stated and has evidence. The authors' S6 epochs correlate at 0.969 with v, 0.906 with iii and 0.514 with i. For online decoding, iv with (b) agrees best with the recorded outcomes (93.9%).
   - Placing 0.5 and 8 Hz at -3 dB is not the usual meaning of Chebyshev II edges. Run in both directions, v is -6 dB there.
   - The best match to the deposit is "dep" (0.988), and it gives an N150 of -9.01 uV, outside tolerance. So v is not shown to be the filter behind Table 1. The conclusion should state this dependence.

2. **[affects a conclusion] EM features (`em_sentence`, cells 58, 62).**
   - Kindermans et al. 2012 lists "Normalization of each EEG channel to zero mean and unit variance" in its preprocessing, just before the bias term. I checked this in its full text.
   - The claims file omits this step, and the notebook presents scaling only as a third configuration without citing it.
   - It is arguably part of "the same parameters as described in [22]", and it changes fig7a-em-dichotomous from 1 of 5 to 5 of 5 seeds.
   - The notebook's version divides each feature by its standard deviation over the whole sentence. That uses future epochs, does not centre, and works per feature rather than per channel.

3. **[affects a conclusion] The homogeneity test is biased by unequal counts (`bootstrap_test`, cell 33).**
   - The sequence 2 target mean uses 756 epochs and the sequence 1 mean 2267. Under perfect homogeneity the expected change in squared distance is about 1/2267 - 1/756 = -0.09%.
   - Most subjects' target values are of this size (-0.06 to -0.18%). Only S4 (-0.87%), S8 (-0.58%) and S9 (-0.27%) clearly exceed it.
   - In my synthetic homogeneous data with the same 3:1 ratio, the paired test rejected at 0.05/13 in 67% of runs and the two-sample test in none.
   - This is a weakness of the paper's method and not a coding error. A count of paired rejections, or the two-sample p-values near 1, should not be read as clean evidence for or against homogeneity.

4. **[affects a conclusion] fig2 simulation inputs are not fully checked (`load_offline`, cells 3, 14).**
   - The features have 378 columns, which is 63 channels, where the paper says 64. The notebook does not mention this.
   - It also never says whether EOG was already regressed out of the deposited epochs, which the criterion requires.
   - Either could contribute to the shortfall for P2 and P3. The one channel-related variant (dropping Fp1 and Fp2) changes little.

5. **[does not affect a conclusion] Mixed online outcomes (cell 42).**
   - 1447 of 2457 characters are recorded and 1010 are recomputed. S1 to S5 are entirely recomputed.
   - The meaning of S 50 and S 51 is inferred. It is well supported: 0 of 23 first characters are correct, S8 and S11 match Figure 6A, and agreement with recomputation is 93.9%.
   - The 0 of 23 also supports reading (b) over the claims file's preferred (a).

6. **[does not affect a conclusion] fig5c rests on one sentence of three (cell 40).** Under v, O1/O2 at one character is +22.5 uV in sentence 1 and -2.4 uV in sentence 3, so "strong to weak" is not general.

7. **[does not affect a conclusion] S6 marker problem (cells 6, 7).** Four runs lack optical markers, and software marker plus median delay is a reasonable substitute. The authors' own epochs appear to be cut 60 ms early in those runs. This plausibly explains the S6 AUC difference (99.54 here, 97.12 in Table 1), and it means Table 1's S6 row is not a clean target.

8. **[does not affect a conclusion] Label in cell 52.** "Smallest p of S11, any combination" takes only the paired tests. Cell 33 shows no S11 test is significant in either form.

9. **[does not affect a conclusion] Stimulus asynchrony (cell 3).** It averages 253.6 ms and alternates between about 14 and 16 frames, against the paper's 250 ms. The notebook reports this.

**Code checks that passed**
- `shrunk_cov` matches scikit-learn's Ledoit-Wolf up to the n/(n-1) factor, and `auc` matches `roc_auc_score`.
- The LLP inverse gives 3.37, -2.37, -0.42 and 1.42.
- `group_sizes` follows the matrices.
- On a synthetic speller with no signal, `llp_sentence` decodes at chance. With signal, it decodes 94 to 100% correctly and EM converges.
- Supervised folds are chronological with no leakage. LLP and EM do not use labels for training.
- Values from the paper are used only for comparison.

## C. What I could not check

- **Which filter produced Table 1.** Adding N150, P300 and AUC computed directly from the authors' epochs (record 192684, all 13 subjects), beside Table 1, would settle problem 1. The notebook gives only the AUC, and only for S6.
- **Whether EOG was regressed out, and which channel is missing.** Printing the channel list of the simulation files and the relevant text of `description.pdf` in record 192684 would answer this. I saw that file in the listing but did not download it.
- **Whether the homogeneity hits exceed the count bias.** A permutation of sequence labels within class, or a test with matched epoch counts, would show this.
- **EM with the cited normalisation.** A run normalised per channel to zero mean and unit variance, using only data up to the current character, would settle fig7a-em-dichotomous.
- **Which subjects drive the post hoc miss.** Figure 6B's per-subject error counts beside the notebook's would help. Here S1, S2, S3, S8 and S11 exceed one error under v, while the claims file names only S3, S8 and S11.
- **Marker parsing and raw file reading.** I checked these only through the notebook's printed counts, since I did not load the data.
