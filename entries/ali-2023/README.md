# Ali et al. (2023) from SPARC dataset 406

Tests the findings of [Ali et al. (2023)](https://doi.org/10.3390/s23198128) on
[SPARC:406](https://doi.org/10.26275/nung-b9bm), version 1, which holds the ECG recordings, barostat logs and
scanned pain worksheets of 22 patients with irritable bowel syndrome. The paper compares 15 heart rate
variability (HRV) parameters between baseline and rectal distension in five visits.

| Claim | Outcome |
|---|---|
| Tolerated pressure 46.48 mmHg and distension of 9.21 min | Reproduced |
| Visit 1, SI rises by 80.98% | Reproduced (rests on an assumption) |
| Visit 1, SDNN falls by 19.58% | Partially reproduced (rests on an assumption) |
| Visit 1, SDNN Index falls by 14.94% | Partially reproduced (rests on an assumption) |
| Visit 1, SD2 falls by 21.67% and SD2/SD1 by 22.23% | Partially reproduced (rests on an assumption) |
| Visit 1, SI changes most of all parameters | Reproduced |
| Visit 2, SI rises by 43.51%, less than in visit 1 | Partially reproduced (rests on an assumption) |
| Visit 2, SD2 and SD2/SD1 fall | Not reproduced (rests on an assumption) |
| Visits 3 to 5, SI rises without significance | Reproduced (rests on an assumption) |
| Only SDNN and SDNN Index fall significantly, only in visit 1 | Partially reproduced |
| SD2/SD1 lower in visits 3 and 5, not in visit 4 | Not reproduced |
| SI higher during distension in every visit | Reproduced (rests on an assumption) |
| SI changes more than any parasympathetic parameter | Reproduced (rests on an assumption) |
| Response largest in visit 1 | Reproduced |
| Five-visit average, SI rises by 47.24% | Partially reproduced (rests on an assumption) |
| Five-visit average, SDNN falls by 12.48% | Not reproduced (rests on an assumption) |
| Five-visit average, other eight parasympathetic parameters unchanged | Reproduced |
| Five-visit average, SD2 and SD2/SD1 fall | Not reproduced (rests on an assumption) |
| No frequency-domain parameter changes | Not reproduced (rests on an assumption) |
| No baseline difference among visits | Reproduced |
| No difference among visits during distension | Reproduced |
| Visit means within two SD, SI visit 1 farthest | Partially reproduced (rests on an assumption) |
| Baseline varies little (SI below 10%, SDNN 8.56%) | Not reproduced (rests on an assumption) |
| Visit 1 baseline farthest from the mean | Partially reproduced |
| Pain correlates only with frequency-domain parameters | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The dataset has no HRV values, so all parameters are recomputed from the ECG. "Rests on an assumption" means
that another plausible choice for a detail the paper leaves open, or two such choices together, gives another
outcome. The notebook shows the result under each choice, and under all combinations of the readings of the paper. The
combinations leave out the R peak threshold, the stricter artifact rule and the bin of SI, which are changed one at a time only. The
R peak threshold changes six outcomes and the bin three. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ali-2023-01.yaml`](../../attempts/ali-2023-01.yaml).

Some outcomes are fragile. The least settled is "Visit 2, SD2 and SD2/SD1 fall", where 17% of the combined readings agree with the
outcome given and the others give partially reproduced. For "Visit 1, SI rises by 80.98%" 33% agree, and leaving out any one of 11 of 16
patients gives partially reproduced. "Response largest in visit 1" depends on one patient (1016), and "SI changes more than any
parasympathetic parameter" on a margin of 0.2 points in visit 4. SI also rises when a recording is shorter, and the
distension is shorter than the baseline. With periods of equal length the rise of SI is smaller. It is then not significant in visit 2 or on
average, and in visit 1 it is significant with the last part of the baseline and not with the first.

Checks made on the data: sampling rate against heart rate, recording lengths against the paper and the
barostat logs, the ECG filter against the authors' intermediate file RD_A.mat, copies by SHA-256, and pain
scores against pressure and, by eye, against the scans, the noise of each recording, and the order of recordings and
stimulation in a case report form. The form of 1008-E names a file of patient 1007, and the heart rate and beat
shape show that this file is from 1007. The ECG and the barostat log could not be put on one clock.

- `reproduce_ali_2023.ipynb`: the analysis. It takes about two minutes.
- `hrv_ibs.py`: reading the files, R peaks, the 15 HRV parameters, the tests, the barostat logs and the pain
  worksheets. Other notebooks on this dataset can import it.
