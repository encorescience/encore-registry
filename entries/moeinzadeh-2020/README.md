# Moeinzadeh et al. (2020) from PhysioNet wctecgdb

Tests the findings of [Moeinzadeh et al. (2020)](https://doi.org/10.3390/s20113275) on
[PhysioNet wctecgdb 1.0.1](https://physionet.org/content/wctecgdb/1.0.1/), the Wilson Central
Terminal ECG Database: 540 ten-second recordings from 92 patients, each with the 12-lead ECG, the
limb and chest electrode potentials referred to the right leg, and the WCT, raw and cleaned. Version
1.0.0 is read too, as a variant, where it differs in what a claim uses.

| Claim | Outcome |
|---|---|
| 540 segments from 92 patients, 27 women, mean age 65.23 years | Reproduced |
| Each segment holds the 37 signals of Table 1 and age, sex and diagnosis | Reproduced |
| Diagnoses of Table 2 (NSTEMI 23, not reported 10) | Not reproduced |
| Reconstructed precordials in 8 segments of 5 patients (Table 3) | Reproduced |
| Reconstructed leads correlate with recorded ones above 0.99 (Table 4) | Not reproduced |
| Sprague and Geers errors of Table 4 | Not reproduced |
| WCT / lead II 0.11 to 2.47, mean 0.78 (Figure 7a) | Not reproduced (assumed) |
| RA / lead II 0.01 to 2.7, mean 0.88 (Figure 7b) | Partially reproduced (assumed) |
| LA / lead II 0.038 to 6.41, mean 1.61 (Figure 7c) | Partially reproduced (assumed) |
| LL / lead II 0.007 to 1.78, mean 0.22 (Figure 7d) | Not reproduced (assumed) |
| On average LA > RA > LL relative to lead II | Reproduced (assumed) |
| RA above LA in 29 patients (Figure 6) | Reproduced (assumed) |
| Patient 13, RA 0.4, LA 0.07, LL 0.04 mV (Figure 5) | Partially reproduced (assumed) |
| Patient 32's WCT is large relative to lead II (Figure 3) | Partially reproduced (assumed) |
| WCT polarity mostly positive; patients 44, 50, 67 (Figure 4) | Partially reproduced (assumed) |
| The WCT shows P and T waves | Reproduced (assumed) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

In version 1.0.1 the stored WCT signal is not the mean of the limb potentials stored with it (median
correlation 0.62), while V2 to V6 equal UVi minus that mean; in version 1.0.0 the WCT is that mean.
In 1.0.1 V1 is also not UV1 minus the limb mean in 117 of the 540 records. The paper's Table 2 matches version
1.0.0 under a grouped reading of the diagnoses (not under the criterion's spelling-only reading),
and its Table 4 correlations match 1.0.0; its Sprague and Geers values match neither version. Its
description of the cleaning matches 1.0.1.
Ten outcomes rest on an assumption about a method the paper leaves open (marked assumed). With QRS
windows of 140 or 160 ms in place of the assumed 120 ms, fig7b would be not reproduced.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/moeinzadeh-2020-01.yaml`](../../attempts/moeinzadeh-2020-01.yaml).

Checks of the data made in the notebook: the SHA-256 of every file read against the version's
`SHA256SUMS.txt`; signal names, units, sampling rate and length; that age, sex and diagnosis are
constant within each patient; ranges of every signal and clipping of the raw ones; the power at 50
Hz and above 150 Hz before and after cleaning; that the signals of a record share one clock (recorded
leads against their reconstruction at lags of -100 to +100 ms); the R-peak detector against wfdb's
GQRS, and each beat used against the segment's median QRS and RR; recordings deposited twice; every
signal of 1.0.1 against 1.0.0; and the 1.0.1 release notes (from the Internet Archive's copy of the
project page) against the files.

- `reproduce_moeinzadeh_2020.ipynb`: the analysis. It takes about two minutes (77 to 103 s in recent
  runs), most of it reading the 2160 files of the two versions (1080 each) from PhysioNet's open
  bucket, 20 to 40 s per version.
- `wct.py`: reading a version's records with checksum checks, lead reconstruction, the Sprague and
  Geers metric, R peaks, beat amplitudes, WCT polarity and P and T waves. Other notebooks on this
  dataset can import it.
