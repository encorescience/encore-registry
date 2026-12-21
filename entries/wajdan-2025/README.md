# Wajdan et al. (2025) on PhysioNet cardiac-accel-canine-porcine

Tests [Wajdan et al. (2025)](https://doi.org/10.1038/s41598-025-00845-2), "Deep neural network
valve detection for accelerometer based cardiac monitoring", on
[PhysioNet cardiac-accel-canine-porcine 1.0.0](https://physionet.org/content/cardiac-accel-canine-porcine/1.0.0/)
(doi:10.13026/5xmr-zd88), which holds the paper's 289 recordings of LV pressure, ECG and epicardial
acceleration from 19 canines and 27 pigs. The notebook annotates the four valve events from LV
pressure, retrains the network of the paper's reference 8 with test folds of unseen animals,
scores its mitral valve detections, estimates LV pressure from the detected events, and computes
the four functional indices of Table 3.

| Claim | Outcome |
|---|---|
| The dataset holds the paper's 289 recordings from 46 animals, with the counts of Tables 1 and 2 | Reproduced |
| MICOR annotation agrees with LV volume and LAP timings (Figure 5) | Blocked: data missing |
| Pooled detection, MVO 89.6% and MVC 87.5%, 13 ms error | Reproduced (assumption) |
| Canine detection, Table 1 | Partially reproduced (assumption) |
| Pig detection, Table 2 | Partially reproduced (assumption) |
| Poor detection in interventions with few cases | Not reproduced (assumption) |
| Estimated LV pressure agrees with measured, limits -16 to 17 mmHg (Figure 8) | Partially reproduced (assumption) |
| Loop area with estimated against measured pressure, r = 0.97 (Figure 9) | Partially reproduced (assumption) |
| Indices track stroke work (Figure 10) | Blocked: data missing |
| Ischemia, Table 3 | Partially reproduced (assumption) |
| Esmolol, Table 3 | Partially reproduced (assumption) |
| Volume loading, Table 3 | Not reproduced (assumption) |
| Volume unloading, Table 3 | Not reproduced (assumption) |
| Hemodynamics, Table 3 | Partially reproduced (stroke work and EDV not testable) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumption" marks outcomes that rest on choices the paper leaves open: the network's layer
sizes, loss, targets, post-processing and folds, taken from the code of reference 8
([TheInterventionCentre/aortic-valve-event-detection](https://github.com/TheInterventionCentre/aortic-valve-event-detection)
at commit 1b2db42e6607bdb5894d139d4efd57ccf1c6e657, linked from the dataset's page), and one reading
of the MICOR annotation, which the dataset cannot validate; for Table 3, the y axis flipped per
animal for both velocity and displacement. The attempt record, with the reasons
and the differences from the paper's method, is
[`attempts/wajdan-2025-01.yaml`](../../attempts/wajdan-2025-01.yaml).

Checks made on the data: every file's SHA-256 against the version's `SHA256SUMS.txt`; the
counts of animals and recordings per intervention against Tables 1 and 2; sampling rate, units and
signal lengths against the project page; the event counts in the first 15 s against the Tables'
counts; this notebook's dP/dt events against reference 8's labels; and the clock shared by
pressure and acceleration, from valve vibrations around dP/dt max. Problems found: two pairs of
files hold one recording each under two interventions; the page's pig ischemia count is wrong; the
MK series' acceleration may lag its pressure by 20 to 30 ms, and the network's MK detections lie
12 ms (MVO) and 18 ms (MVC) after the pressure-based labels (medians).

- `reproduce_wajdan_2025.ipynb`: the analysis, under the claim's seed. About 48 minutes, most of it
  training six networks in four processes and, as a check of the 100-epoch cap, four of them again
  for up to 250 epochs.
- `seeds_1_wajdan_2025.ipynb`, `seeds_2_wajdan_2025.ipynb`: the network retrained under the seed
  plus 1000 and 2000, and plus 3000 and 4000, with the values each claim's criterion judges. About
  42 minutes each.
- `valves.py`: loading, ground truth, the network, scoring, LV pressure estimation and the indices.
  Its docstrings say where each parameter comes from. It pins the vector code of PyTorch and MKL
  to AVX2, because the network's training gave different numbers on different processors. Two
  runs on one machine gave the same numbers, but runs on different machines still differ with the
  pin in place: under the same seed the pig MVC false detection rate (reading 1b) was 15.89% in one
  run and 12.93% in another, and the true detection rates moved by up to 2 points. The outcomes
  are judged on the recorded run; the seed notebooks show how far the values move with the seed.
