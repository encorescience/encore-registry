# Verifier report, round 2

Counts from the claims file and attempt record: 43 claims; 16 reproduced, 11 partially reproduced, 13 not reproduced, 3 blocked. 29 outcomes are `assumed: true` (all 25 EEG claims and 4 on behaviour), and 10 are seed-sensitive. I read all printed outputs, the helper's selection, test and criteria functions, and all 43 plots. I ran no analysis code: numpy is not available here. Cell indices count from 0 over all cells.

## 1. Outcomes and assumptions

**I agree with 42 of 43 outcomes and disagree with one.**

**Disagree: `fig3-parietal-joyr`, recorded as partially reproduced. I judge it not reproduced.**
- The significance depends on the random draw of permutations. Cells 75 and 87 test the same parietal joyR maps of the main seed with different draws.
  - Cell 75: smallest corrected p 0.0071, with 41% of the 3-9 Hz bins and 66% of the 13-30 Hz bins significant.
  - Cell 87: smallest corrected p 0.0112, so no significant bin.
- With 12 participants the exact two-sided p cannot be below 2/4096 = 0.00049, almost the same as 1/2001. The chance that 2,000 flips never hit the observed or the mirrored sign pattern is about 38%.
- With 20,000 permutations, a closer estimate of the same test, the outcome is not reproduced (cell 75).
- All four check seeds fail, including the three with a cluster within 17.2 units.
- The notebook calls the outcome fragile, but never says that the draw alone can change it.

**Agree by the criterion, but the evidence is weak**

| Claim | Why |
|---|---|
| `fig2-eye-amplitude-velocity` | Three of four check seeds give partial. Shuffled velocities reproduce it in 6 of 40 draws (cell 31). |
| `fig2-physr-narrow-distance` | Rests on RSC 7-9.5 Hz with rho 0.16 (cell 43). Shuffling gives the same outcome in 18 of 40 draws. |
| `fig2-joyr-broad-distance` | Shuffling gives partial in 13 and reproduced in 3 of 40 draws (cell 40). |
| `fig2-occipital-physr-none` | Two of four check seeds reproduce it. No seed has a cluster within the limit (cell 46). |
| `fig3-parietal-occipital-difference` | Carried only by an occipital cluster 35.7 units away. The bootstrap variant finds nothing (cell 69). |
| `fig3-occipital-joyr` | Two check seeds reproduce it and one does in part. The draw matters here too: seed +3000 alpha is 0% significant in cell 81 and 31% in cell 87. |
| `fig3-no-alpha-desync-physr` | The occipital part is only a non-detection, as stated. |
| Other fig3 "not reproduced" | Low power, as stated. |

The behavioural outcomes are solid. The three blocked claims are correctly blocked.

**Assumptions**
- **Behaviour (4 claims):** wrapping modulo 360 degrees, a family of 3 comparisons and the Methods' fine threshold are all stated and reasonable. What changes without them is given.
- **Source decomposition and ICLabel sum rule:** stated and reasonable. The ICLabel variants change no outcome.
- **Eye and neck clusters not cleaned with ICLabel:** reasonable, and the reason is in the record. No output shows that the cleaning would empty them.
- **Cluster rule:** stated, and openly revised after participant counts were known. It is reasonable as a fallback, but it is not M4.
  - The plain M4 rule (`n14`) changes seven outcomes: `fig2-neck-amplitude-velocity`, `fig2-brain-amplitude-falls`, `fig2-joyr-broad-distance`, `fig2-occipital-physr-none`, `fig3-neck-ersp`, `fig3-parietal-occipital-difference` and `fig3-parietal-joyr`.
  - Conclusions and notes say so only for `fig2-brain-amplitude-falls`, `fig3-neck-ersp` and `fig3-parietal-joyr`.
  - In `n14` the parietal and occipital clusters keep 2 and 4 participants (cell 20). No p below 0.5 or 0.125 is then possible, so the fig3 `n14` results on them are uninformative and should read "too few participants".

**Claims file:** I found no place where it misreads the paper.

## 2. Sentences the outputs do not support

**Notebook**
- **eeg cell 76:** "without a significant bin, which this test cannot give for a window of 3% of the plane". This is wrong when broad effects elsewhere are significant. In cell 81 the same window holds 15% and 3% significant bins (seeds +2000, +4000). In cell 75 the `artefact` variant has 1%.
  - The record repeats it: "that window is 3% of the plane, too small for this test".
  - Cell 57's wording, "an early burst alone", is correct.
- **eeg cell 92:** "the claims on them are tested on sources near to, but not the same as, the paper's". The clusters are 24.8 and 35.7 units away, beyond the 17.2 limit. Cell 19 calls a far cluster "another source".
- **eeg cell 92:** "The clusters other than RSC move with the seed" is too simple. RSC itself leaves the limit with +3000. The eye and neck clusters used downstream stay within it in all five seeds (cell 20).
- **eeg cell 67 and the record:** "the 8 to 30 Hz difference is significant in all five seeds". Cell 66 prints the band result of these variants only for the main seed. For the others it prints only "partially_reproduced", which could also come from theta.
- **eeg cell 44:** "it is graded, as the paper says". The rho of 0.16 is not given, and the plot shows a U shape, not a rise.
- **eeg cell 4:** the 17.2-unit rule "is of the same size as the error of a single noisy component". Median errors are 5 to 11 mm. Only the 90th percentile (14 to 30 mm) is that large.
- **behaviour cell 18:** `SamplingFrequencyEffective` "agrees with the values above". It is never printed.
- **behaviour cell 4:** "in 18 of 20 participants". Cell 5 covers 19 participants and shows 17 with logged yaw. sub-08 is not shown.

**README**
- "It takes about 40 minutes": the run took 47.4 (cell 93).
- "the parietal and occipital clusters lie 25 and 36 units from the paper's" holds for the downstream clusters. The ones judged in `fig1e-parietal-occipital-clusters` are 43.4 and 24.7 away. The README should say which it means.
- The outcome table and "Ten of the EEG outcomes differ between seeds" are correct.

**Attempt record**
- **Response to `fig2-neck-amplitude-velocity`:** "A test with shuffled velocity bins is added for every fig2 claim". It is missing for `fig2-occipital-physr-none` (cell 46).
- **Response to `fig3-rsc-difference`:** 20,000 permutations were added "as it suggested". I suggested a cluster-based test or counts at the smallest p, not that.
- **Findings whose named cell does not show all they state** (numbers are positions in the list):
  - 3: the `SamplingFrequencyEffective` part is not printed (cell 13).
  - 6: "the other 18 participants" log pose; cell 14 shows only sub-03.
  - 7: cell 15 prints only `current_angle` strings, not trial type, direction or pose.
  - 9: cell 16 prints 157 of 160 electrodes, not which three are missing, and covers only sub-03.

All other result sentences, summary rows, measured values and notes match the outputs.

**My round-1 reasons** are given in my own words for all 43 claims. Additions come from my section B, with its numbers. Cell indices there refer to the round-1 numbering.

## 3. Round-1 points

**Resolved**

| Point | How |
|---|---|
| B1 | Each source now has its own cluster, and distances are stated. |
| B2 | The testability rule is gone. The share of the plane needed is printed, and low power is stated. |
| B3 | Upper bin edge is now the main choice. 2 of 4 crossings fit in all 16 readings. |
| B4 | The occipital cluster now keeps 15 participants, but is farther away. |
| B6 | Three ICLabel readings were run. |
| B7 | Text corrected. |
| B8 | Epoch ranking follows the supplement. |
| B9 | The chance rate is measured and stated, except for `fig2-occipital-physr-none`. |
| B10 | Called a conjecture. |
| B11 | Quantile over both conditions and the M5 variants were run. |
| B12 | Disclosed or corrected. |

From section C, yaw direction, ICA convergence, dipole recovery and outcomes for near-enough seeds are now printed.

**Partly resolved:** B5, clustering instability. The ten blocks show that searches of 1,000 solutions vary widely. The spread at 10,000 remains unknown, as cell 18 says.

**Remaining, bearing on a conclusion**
1. `fig3-parietal-joyr` depends on the permutation draw (section 1). Clustering and permutation seeds are never separated.
2. The main-seed parietal and occipital clusters lie outside the limit, and no seed has both inside. Claims on them say little about the paper's sources.
3. The cluster rule was chosen after results were known, and four of its seven effects on outcomes are not mentioned.
4. Two participants' ICA stopped short of tolerance (sub-06, sub-12). This is disclosed, and its effect is untested.

## 4. Critical findings

**Finding 1 (repeated demographics) is the only one rated `critical`.** It names behaviour.ipynb, `finding-demographics-repeated`, which is cell 8.
- **Shown:** age, sex and handedness of sub-11 to sub-20 equal those of sub-01 to sub-10, in order. The file gives 12 women, mean age 26.00 (SD 3.89), 21 to 34.
- **Not shown by that cell:**
  - The README's figures are typed into a `print` statement, not read from the README.
  - "The EEG recordings themselves are not repeated" is shown in cell 3, not cell 8.
  - "At least half of the demographics are wrong" is an inference. It is sound for the rows as a whole, but single values could be right by chance.
- **Versions:** the finding gives neither `versions` nor `fixed_in`, and version 1.0.0 was not checked.
- **Rating:** `critical` is right. Each value looks plausible and nothing marks the repeat, so an analysis using age or sex as given comes out wrong. One point against it: the README's totals contradict the table, so a user who compares them would notice. No claim of the paper depends on it.

The `major` rating of finding 2 (questionnaires missing, cell 9) is reasonable, since it blocks three claims. I would not raise any `minor` finding.

## 5. Plots

No plot contradicts the printed numbers. All can be read, with these reservations:

- **eeg cells 11 and 14:** they draw the clusters judged in the fig1e claims. The parietal, occipital and neck clusters used in all later claims are different ones (cell 20) and are never drawn. This is the most useful missing plot.
- **eeg cell 43:** the RSC 7-9.5 Hz row is starred "graded", but is highest at both the slowest and fastest bins.
- **eeg cells 25, 31, 40 and 43:** each panel has its own colour scale, so panels cannot be compared. The star does not show rho or the share of significant fields. Lines of rank against bin, with the shuffled range, would show the result better.
- **eeg cell 46:** colour stands for distance, but there is no colour bar, and the vertical axis has no label.
- **eeg cell 63:** the colour scale saturates in theta and alpha. The title says so (10% of bins beyond ±2 dB in physR).
- **behaviour cell 8:** shows the repeat for age only, not sex or handedness.
- **behaviour cell 45:** the legend covers some participant lines.

**Claims or findings without a plot:** the three blocked claims and finding 2, where none is possible. `fig1d-physr-45-90-same` shares the plot of cell 37, which shows it adequately.
