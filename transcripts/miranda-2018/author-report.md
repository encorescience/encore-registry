I've tested all 19 claims and built the handover package. Lock, check and run all pass ("0 error(s)", the notebook runs in about 7 minutes), and nothing is committed. I did not verify my own work.

## 1. Outcome per claim

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| fig1b-one-third-power-law | not reproduced | no |
| fig1c-two-elements-per-repetition | reproduced | no |
| ellipse-group | partially reproduced (K is 1.20 against 0.43 ± 0.38) | no |
| purefreq-shape | reproduced | yes, per-subject mean of element correlations |
| purefreq-scaling | partially reproduced | no |
| handwriting-shape | partially reproduced | no |
| handwriting-scaling | partially reproduced | no |
| threed-shape | reproduced | yes, per-subject mean |
| threed-scaling | partially reproduced | no |
| oned-with-targets | partially reproduced | no |
| oned-without-targets | partially reproduced | no |
| fig6a-friedman | not reproduced (χ² 64.30 against 64.50 to 78.84) | yes, main reading |
| fig6a-tables1-conover | reproduced | yes, main reading |
| fig6bc-scaling-range | reproduced | no |
| tables4-exponent-ttests | reproduced | no |
| table1-k-varies-across-subjects | partially reproduced (variability holds, range does not) | no |
| tables2-x-y-profiles | not reproduced | no |
| tables3-xyz-profiles | reproduced | no |
| figs1-noise-robustness (simulation, `elsewhere`, counted apart) | partially reproduced | yes, simulation details |

No claim is blocked. Every reading the claims file names (O1, O4, O6, O7, O9, O11, plus O2 as a variant) is run in the notebook.

## 2. Dataset, assumptions and questions

**Version.** I pinned culm 1.0.0, the only published version. All 431 files used are checked against SHA256SUMS.txt. PhysioNet serves these files itself (no S3 redirect) and returned occasional 502 errors, so the helper retries each read and raises the last error.

**Findings about the data:**
1. **Axes swapped (major).** The files' Y column is the paper's medio-lateral x, and X is the paper's y. The ruler movements run 1.25 m along Y and 3 cm along X. The analysis uses the paper's axes.
2. **S07 Boston files mislabelled (major).** S07 has six files named Bostonca and no Bostoncu. Pen lifts show that Bostonca04 to 06 are cursive. I took them as cursive (an assumption backed by that cell) and show a variant with S07 left out.
3. **Trial counts (minor).** S010 has only three of the four Spiral (nu = 0) sizes. S02 and S08 have four Can trials instead of three.
4. **Zero row (minor).** S02/Triangle02.csv ends with a row of x = y = z = 0. It is dropped before analysis.
5. **Ellipse size (minor).** Ellipse extents are 1.27 to 1.41 times the stated sizes, in every subject. The data cannot tell whether the templates or the positions are off.
6. **Undocumented details (minor).** The project page does not say which marker each file holds. Nothing maps the folders S02 to S011 to the paper's subjects 1 to 10.

**Assumptions.** Each choice below is stated in the record:
- Per-subject mean of element correlations (O6).
- Main reading for the Friedman and Conover tests: 4th-order filter, central differences, the 1 cm/s minimum applied to mean velocity, D in m.
- For the noise simulation: element duration, rest gaps, noise form and how peaks are counted.

**Questions for the paper's authors.** Recorded as two `methods_unavailable` findings:
- Is a subject's shape correlation the mean or the median of its element correlations?
- Is the 1 cm/s minimum applied to the mean or the peak velocity, and what filter was used?
- What units does K use, and is it averaged over elements?
- Which marker was analysed in each task?
- What are the paired units in Tables S2 and S3, and how is the percentage difference defined?
- What durations, gaps, thresholds and peak detector did the noise simulation use?

**Problems in the paper.** A `paper_inconsistency` finding covers the Friedman test's 13 degrees of freedom with 13 tasks, and the conflicting K values between the Results and Table 1. The sign of Table S2's W values is opposite to this attempt's under the axes read from the data; this is noted in that claim.

**Questions to a reader.** None.

## 3. Where the protocol was unclear or missing something
1. It gives no rule for claims with several expected values when only some match. I used all match = reproduced, some = partially reproduced, none = not reproduced.
2. For fig6bc the criterion (a widened range) is met while one expected value (lowest correlation 0.755 against 0.64 ± 0.064) is not. I followed the criterion and said so in the notes.
3. Where a tolerance is wider than the value, the K unit readings in cm and mm match trivially. It is unclear how unit readings combine with "the outcome all readings give". I report every unit.
4. It is not clear whether a variant the claims file names (O2, forward differences) can decide an outcome. I did not let it.
5. A simulation claim marked `elsewhere` has no data to fetch, but `entry.py check` requires `inputs`. I listed the paper's supplement as the input.
6. `measured` for claims with no expected values (Tables S3 and S4, Conover): I recorded the key statistic.
7. With single-stream CSV files the clock check has no second stream to compare against. I stated that.
8. There is no guidance for a finding that could be about the data or the paper (ellipse scale). I recorded it as `other`, about the data, minor.

## 4. Runtime and failures
About 55 minutes of work, from 12:28 to 13:24 UTC. The final notebook run took 408 s, of which about 100 s is reading the files and 292 s the simulation. The first two runs failed on PhysioNet HTTP errors (a not-found error under 16 parallel reads, then a 502); after adding retries and cutting to 6 parallel reads, every run passed.

Untracked device-node files appeared in the repository root (.bashrc, .gitconfig and others, created at 12:27 by the sandbox), plus an empty `.claude/` folder in the entry. They are not mine and I left them alone.

Files are in `entries/miranda-2018`:
- `reproduce_miranda_2018.ipynb`
- `culm.py`
- `README.md`
- `entry.yaml`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/miranda-2018-01.yaml`; the handover is in `executed/miranda-2018/handover/`.
