## A. Outcomes

The claims file has 20 claims: the notebook tests 1 and treats 19 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fixation-average-lowers-sparseness | **partially_reproduced** (rests on 4x only) | At 4x (44 neurons), S falls from 72.2 to 45.9% (paper 45 ± 4.5), lower in 44/44, p = 0.001 on both tests (cell 19). At 1x, 2x and 3x (n = 3, 5, 5) the means are 25.7, 46.3 and 65.5% against 23, 34 and 42, all outside tolerance. S is lower in all 13, but no test reaches p < 0.05. **Read literally, the criterion's "partial" level is not met either**, because it needs significance at every size. I do not call it not_reproduced: the paired test cannot reach 0.05 at n = 3 or 5, and all sizes pooled give 57/57 lower, p = 0.001. |
| fig2-mean-sparseness | blocked: data_missing | 3, 5 and 5 neurons at 1x to 3x, against 47, 39 and 30. The 4x mean can be tested and misses 62 ± 6.2 under both readings (72.2 and 69.9%). With 10 or more repeats it is 63.6%. |
| sparseness-increases-with-size, sparseness-saturates, fig2-sshift, fig2-individual-neurons | blocked: data_missing | No neuron has one scan path at two nominal sizes (cell 8). |
| fixation-average-still-increases | blocked: data_missing | See problem 3: the means exist, but they come from different, tiny samples. |
| fig1-example-neuron | blocked: data_missing | The neuron is unnamed, and no neuron has a movie at both 1x and 4x. |
| frames-modulated, suppression-exceeds-excitation, excitation-at-onset | blocked: data_missing | They need the same frames at 1x and 4x. |
| population-kurtosis | blocked: data_missing | Only 3 cells at 1x. The 4x value alone is 11.6 (PSTHs) or 13.1 (trials), against 10.2 ± 1.02. |
| fig3-separation-angle, decorrelation-other-measures, decorrelation-identical-crf-size | blocked: data_missing | No neuron pair at 1x. The 4x angle alone is 74.2° over 195 pairs, just outside 67 ± 6.7. It is 69.5° for cells up to r0170A. |
| gratings-as-sparse-as-movies | blocked: data_missing | Neurons with both gratings and movies: 1 at 1x, 3 at 2x (cell 25). |
| ring-control, free-viewing-matches-movies | blocked: data_missing | No such recordings in the zip. |
| fig4-diverse-ncrf-domains, fig4-example-neurons | blocked: data_missing | No compound-grating recordings. The Figure 4 neurons are also unnamed. |

**Archive check.** I listed the bucket and read the zip's directory remotely.
- The bucket holds one data zip, the readme, a file list and checksums. The zip has only DGrat, Nat and NatRev, plus loader functions and text files.
- No file name points to ring, free-viewing or probe data.
- Files named "4sizes" or "2sizes" have only an `svsizemult1.0` response file, so the other sizes were recorded but not deposited.
- r0081A has clowngrid at 1.00x. Its 3.64x "clowngrid.size80" recording is listed in the summary, but its files are absent (cell 9). This was the closest thing to a 1x/4x pair.
- The blocks hold. Only the 4x halves of fig2-mean-sparseness, population-kurtosis and fig3-separation-angle can be tested, and the notebook already prints them.

## B. Problems

1. **[affects a conclusion] Too little power at 1x to 3x (cells 19–20).**
   - The smallest possible paired p is 0.25 at n = 3 and 0.0625 at n = 5. The notebook prints this limit for the paired test only.
   - The label test's limits are 0.10 at n = 3 and 0.008 at n = 5, so it could have been significant at 2x and 3x. It was not: my exact p values are 0.25 and 0.22.
   - Missing significance here is not evidence against the paper. The conclusion must be limited to 4x.

2. **[affects a conclusion] The 4x agreement depends on the sample (cells 19–21).**
   - The main sample mixes repeated movies with many 25 to 50 s movies shown about once. Note 18 warns that S from single spike trains is biased upward.
   - In my simulation of one fixed firing rate, S was 0.82 with 1 repeat and 0.54 with 20.
   - Frame-based S at 4x (72.2%) misses the paper's 62%, so the drop is 26 points against the paper's 17.
   - Restricted to the paper's 5 to 10 s movies, the 4x fixation mean is 37.3%, outside tolerance. With 10 or more repeats it is 42.4%, inside.
   - Of the 16 readings, 13 are within tolerance at 4x. The three misses are 38.7, 40.4 and 40.5%.
   - The significant decrease at 4x holds in every reading and sample. The match to 45% is less secure.

3. **[affects a conclusion] Uneven treatment of the small samples (cells 0, 19).**
   - fixation-average-lowers-sparseness is judged on the 3, 5 and 5 neurons at 1x to 3x. Claims that use the same neurons are blocked for having too few.
   - fixation-average-still-increases is judged on means alone. Applied literally to the main reading (25.7, 46.3, 65.5, 45.9), it would be "partially reproduced".
   - I agree with blocking it, since the sizes come from different neurons and movies. The notebook should state this and apply the same caution to the 1x to 3x part of the tested claim.

4. **[affects a conclusion] The per-size significance rule is the claims file's choice.** Page 1273 gives one global statement (P < 0.05), and note 14 lists only means. The criterion says this openly. With the pooled test, which the notebook shows as a variant, the significance part is met.

5. **[does not affect a conclusion] Many neurons cannot be from the paper (cells 4, 17).**
   - Cell 4 says up to 52 of the 61 neurons could be here. Cell 17 shows that the 17 cells from r0206B on have files dated October 2000 or later, after acceptance, so the likely limit is 35.
   - These cells are in the main sample. Without them, 4x gives 46.7%, still within tolerance.

6. **[does not affect a conclusion] `latency` always returns a lag.** It has no significance check, and on pure noise it returned lags spread over 1 to 12. The 4x latencies span the whole range (1 to 12), so some are probably noise. The 12-frame limit is a stated assumption that was never varied. The no-delay readings do not depend on it.

7. **[does not affect a conclusion] `nominal_size` bins are wide.** For example, 1.67 counts as 2x, 2.5 as 3x and 5.8 as 4x. The strict 10% variant was run and gives 44.1% at 4x.

8. **[does not affect a conclusion] `same_scan` is not validated.** The 0.8 threshold on 16 central pixels has no check that it groups one scan path stored at different scales. A miss could hide a two-size pair. File names show no such pair with usable data. r0208D has "mountlake" at 2x and 4x, but the 4x file has no spikes.

9. **[does not affect a conclusion] The reading of `svsizemult1.0` is inferred.** The notebook says so. The supporting comparison (difference −1.2 points, n = 10) uses different movies.

**Checked and found correct**
- `sparseness`, `fixations`, `fixation_means`, `latency` (on a real signal) and `kurtosis` gave the right answers on synthetic input. `paired_p` and `label_p` had false-positive rates near 5%.
- Column handling matches the archive's `respload.m`.
- Fixation durations (median 361 ms) fit note 9, and the threshold hardly matters (45.3 to 46.5% at 4x).
- Every number derives from loaded data, all 16 readings were run, and there is no training/test split to leak.
- The exclusion of foreign trials in r0217B is justified by cell 10.

**Claims file against the paper.** I found no misreading. Figure 2's bars give 25, 22 and 33 significant neurons, and the n values in Figures 2 and 3 match.

## C. What I could not check

- **The numbers themselves.** I did not re-run the notebook or download the data, so I rely on its printed outputs.
- **4x with several restrictions at once.** A row for cells up to r0170A, movies of 5 to 10 s and 10 or more repeats, with both frame and fixation S, would show how close the most paper-like sample comes.
- **Which latencies are reliable.** Per-neuron latency scores with a shuffled control would show this.
- **Scan-path grouping.** The full `same_scan` matrix with movie names, or a rescaled-movie test, would confirm that no two-size pair was missed.
- **Which neurons were in the paper, and from which animal.** The files name no animal and give no recording dates, only file dates. No notebook output could settle this.
- **Protocol wording.** `docs/protocol.md` and `docs/archives/` were not among my files. I could not check how the protocol treats a claim that is testable at only one of four sizes, which decides between partially_reproduced and another label in section A.
