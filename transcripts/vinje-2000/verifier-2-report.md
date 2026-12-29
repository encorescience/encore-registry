# Round 2 verification: vinje-2000-01

I read the printed outputs, cell metadata, code, claims file and paper. I did not re-run the notebook or download data. Cell numbers are those of the current notebook.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 20 claims: 1 tested, 19 blocked.

| Claim | Agree? | Reason |
|---|---|---|
| fixation-average-lowers-sparseness: partially_reproduced | **Yes, for 4x only** | S falls from 72.2 to 45.9%, lower in 44 of 44 neurons, p = 0.001 on both tests (cell 22). It is significant in all 16 readings (cell 23) and all 7 samples, largest p 0.015 (cell 24). The 1x to 3x samples (3, 5 and 5 neurons) settle nothing. The record says openly that the criterion's literal "partial" level is not met. |
| fig2-mean-sparseness, sparseness-increases-with-size, sparseness-saturates, fig2-sshift, fig2-individual-neurons, fig1-example-neuron: blocked | Yes | 3, 5 and 5 neurons at 1x to 3x. No neuron has one scan path at two sizes (cells 3, 8, 9). |
| fixation-average-still-increases: blocked | Yes | The means come from different, tiny samples. Cells 29 and 31 now say what the literal criterion would give. |
| frames-modulated, suppression-exceeds-excitation, excitation-at-onset: blocked | Yes | No movie at both 1x and 4x in one neuron (cells 8, 9). |
| population-kurtosis: blocked | Yes | Three neurons at 1x (cell 30). |
| fig3-separation-angle, decorrelation-other-measures, decorrelation-identical-crf-size: blocked | Yes | 0 pairs at 1x (cell 30). |
| gratings-as-sparse-as-movies: blocked | Yes | Neurons with both: 1 at 1x, 3 at 2x (cell 32). |
| ring-control, free-viewing-matches-movies, fig4-diverse-ncrf-domains, fig4-example-neurons: blocked | Yes | No such recordings (cell 32). |

**Assumptions.** No entry in the record is marked `assumed: true`. The tested outcome does rest on choices the paper does not fix:
- fixations found from the movies
- sizes assigned to the nearest nominal size
- the peak latency measured from movies
- the later cells kept in the sample

All are stated as deviations, are reasonable, and are varied in cells 23 to 26. None changes the direction or significance at 4x. If the protocol wants such choices flagged, the first three qualify.

**Claims file.** I found no misreading of the paper.

## 2. Statements the outputs do not support

**Bears on how the result is explained, not on the outcome**

1. **The role of few repeats is overstated.**
   - Cell 28: "Few repeats explain much of this: 16 of the 44 neurons saw most frames fewer than 5 times".
   - Record, tested claim: "above the paper's 62% largely because many movies were shown once or a few times". The fig2-mean-sparseness note has a similar sentence.
   - From the cell 3 table, those 16 neurons are exactly the 16 later cells (r0206B on) with 4x data, so repeats and cell group are confounded.
   - In the 28 earlier cells, only 2 of 43 recordings at 4x have fewer than 10 repeats, yet frame S is still 68.8% (cell 24).
   - By my arithmetic from cells 3 and 24, the 40 neurons with 10 or more repeats (63.6%) split into about 70.6% for 27 earlier cells and 49.0% for 13 later ones. The approach to 62% therefore comes from cells that are probably not the paper's.
   - The 15-neuron sample most like the paper's keeps a drop of 24.3 points, against the paper's 17. Cell 28 gives only the 19.7-point drop of the 26-neuron sample.
   - Thinning trials (cell 25) does show that few repeats raise S within a neuron. The text should limit the explanation to the later cells.

2. **The arithmetic argument is too general.**
   - Cell 28: "averaging a response over groups of frames keeps its mean and cannot raise its mean square".
   - This holds exactly only when every frame is kept and weighted equally. The main reading counts each fixation once and drops saccade frames, so the mean can change.
   - Cell 23 shows exceptions in some delayed readings: 43/44 at 4x and 4/5 at 3x. "A decrease is expected" is fair; "cannot" is not, for the main reading.

3. **One seed is quoted as the result.** Cell 28: "S over fixations moves less, from 42.2 to 48.4%". 48.4 is the lowest of five seeds; the range is 48.4 to 52.7 (cell 25). The attempt record gives the range and cell 28 should too.

**Minor**

4. README: "under a minute". The execution timestamps run from 15:49:27 to 15:50:33, about 66 s.
5. Record, fig4-example-neurons: "No neuron has a movie with and without nCRF stimulation". As worded this is wrong: r0081A and r0170A have movies at 1x and at larger sizes (cell 9). It should say "the same movie".
6. Record, fig4-diverse-ncrf-domains: "single patches of 0.9 to 2 CRF diameters". No cell prints the 0.9 or shows that the gratings are single patches.
7. Record, ring-control: "no file name or summary field mentions a ring". Cell 32 searches file names only. Cell 3 lists the field names, not their contents.
8. Cell 11 and the missing-files finding: "neither a response nor a stimulus file". The code marks a recording absent if either file is missing, so the output does not show that both are.
9. That CONDITIONS.txt names this paper (cell 0 and two findings) is not printed by any cell.
10. The README outcome table has no entry for the blocked claim fixation-average-still-increases.

I found no other unsupported number in the "Result" conclusion, Summary, README or record notes.

**My round-1 reasons.** They are stated faithfully, nearly verbatim. The reason for the tested claim correctly merges in my problem 2. One pointer is out of date: "(cell 25)" in the gratings reason is now cell 32.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Power at 1x to 3x | Resolved. Limits are given for both tests, and the outcome is limited to 4x. |
| 2. The 4x match depends on the sample | Mostly resolved. The combined sample, all readings per sample and the thinning test were added. The explanation by repeats remains (section 2, item 1). |
| 3. Uneven treatment of small samples | Resolved (cells 0, 21, 28, 29, 31). |
| 4. Per-size significance rule | Resolved. Stated, with the pooled variant. |
| 5. Neurons not from the paper | Resolved (cells 4, 19, 20), with a fair caution about file dates. |
| 6. Latency always returns a lag | Resolved. 38 of 44 neurons pass the shifted control, and other ranges change little (cell 26). |
| 7. Wide size bins | No change made. Acceptable, as the strict variant gives 44.1%. |
| 8. `same_scan` not validated | Resolved. Within-group match is 0.77 or more, between groups 0.56 or less, and at most 0.32 for one neuron at two sizes (cell 9). |
| 9. `svsizemult1.0` inferred | No change needed. It is stated as inferred. |

**What remains that bears on a conclusion**
- The explanation of the high frame-based S (section 2, item 1).
- The match to 45% is sample-dependent: 0 of 16 readings are within tolerance for 5 to 10 s movies, and 7 of 16 for the most paper-like sample. The notebook now says this. The significant decrease at 4x is secure.

## 4. Critical findings

One finding is rated `critical`: **number 4**, the foreign trials in r0217B. It names cell 12 (`finding-r0217B-foreign-trials`).

**What cell 12 shows**
- Five trials are identical to trials in the patamonks file.
- The mean of the other 20 correlates at 0.61 with patamonks and 0.05 with the file's own first ten trials.
- The first ten trials correlate at 0.03 with patamonks.

**What it does not fully show**
- "35" trials and "cover only its first 707 of 3475 frames" are printed from hard-coded or truncated values, not measured. The code should print `lake.shape` and the last frame with data for trials 11 to 35.
- For the 20 non-identical trials, the assignment is a strong inference from their mean, not a trial-by-trial proof. "Holds 25 trials of the patamonks movie" should say so.
- "The stored average … is therefore mostly the response to another movie" also needs cell 16. That cell does not list this file among those whose stored average differs from the mean of all its trials. The claim is then well supported, but the finding should cite cell 16.

**Rating.** `critical` is right. Responses to one movie are filed under another, no printed field reveals it, and the stored average, which the readme tells users to take, is wrong for those frames. The scope is narrow: 1 of 141 movie recordings, and its first 707 frames.

**Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.
