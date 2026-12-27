# Bressan, Long, Jiang et al. (2026) from dandiset 001790

Tests the findings of [Bressan et al. (2026)](https://doi.org/10.1177/0271678x261492627) that can be
tested on [DANDI:001790](https://dandiarchive.org/dandiset/001790/0.260921.2038), which holds the
region-of-interest blood flow index (BFI) series of 50 laser speckle sessions in 18 mice: 18 after
40 Hz visual stimulation (GENUS) and 32 after constant light (Control), at Baseline, during the
stimulation hour, 0 and 30 min after it, and in 35 sessions 24 h after it.

| Claim | Outcome |
|---|---|
| Spectral peak near 0.25 Hz in every period and group | Partially reproduced (below 1 Hz, 0.26 to 0.32 Hz with Stim as the hour, 0.26 to 0.40 Hz with thirds; most just above 0.275 Hz) |
| Extra 0.05 Hz peak during Control stimulation | Not reproduced, on an assumption (reproduced with Stim as three 200 s segments) |
| FFT peak agrees with the CWT peak | Not reproduced |
| No change in mean BFI (Model 1) | Reproduced |
| Slight BFI decrease during Stim, increase at 0min | Reproduced |
| Male sex lowers dBFI by 0.04 | Partially reproduced (-0.0455) |
| GENUS Stim dVOP +0.26 against Baseline | Not reproduced, on an assumption (+0.12, p = 0.0500) |
| GENUS above Control during Stim, +0.32 | Reproduced, on an assumption |
| GENUS dVOP drops from Stim to 0min | Not reproduced, on an assumption |
| GENUS 30min dVOP +0.23 against Baseline | Reproduced, on an assumption |
| GENUS above Control at 30min, +0.28 | Reproduced, on an assumption |
| Control VOP falls during Stim | Reproduced |
| Male mice 15% lower VOP, not significant | Reproduced, on an assumption |
| VOP stable over the three thirds of Stim | Reproduced, on an assumption |
| GENUS above Baseline and Control at 24 h | Partially reproduced |
| Days after craniotomy lower dVOP | Blocked: data missing |
| Whisking does not differ | Blocked: data missing |
| Regional BFI and VOP changes (Figure 4, three claims) | Blocked: metadata insufficient |
| Variability of VOP over 5 days | Blocked: data missing |
| Isoflurane lowers BFI and VOP | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's Model 2 needs the days after craniotomy, which the dandiset lacks; it is fitted here
with the mouse's age in days in their place (an assumption; computed from the age in whole weeks and
the session dates), and with no covariate, the session count and 7 times the weeks as variants. The
26 Stim series interpolated from 2 Hz are used as deposited, and three other ways of handling them
are shown. These 26 are the paper's 7 + 7 (in sub-001 to sub-004) and every Stim series of the six
Control-only mice sub-013 to sub-018; leaving out only those six mice's Stim would reproduce the
GENUS Stim increase (0.167, p = 0.0019) and only partially reproduce the GENUS against Control
difference at Stim (0.128). It is not adopted, since the paper's 0.05 Hz Control peak and Control
fall during Stim are found only in those six mice's series as deposited. The Stim hour is measured whole (adopted) and as three 200 s segments. The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/bressan-2026-01.yaml`](../../attempts/bressan-2026-01.yaml).

Checks made on the data (shown in the notebook's `sanity` cells): counts of sessions by treatment,
mouse and sex against the paper; the 24 h counts; the sampling interval and segment lengths of every
series; BFI ranges; a search for duplicated recordings (none); a test of the wavelet on a synthetic
sinusoid. Problems found have cells tagged `finding-*`.

- `reproduce_bressan_2026.ipynb`: the analysis. It takes about two minutes, most of it streaming
  the 50 files.
- `vop.py`: loading the files, the MATLAB-style analytic Morlet wavelet with L1 normalization, the
  vascular oscillation power, and a random-intercept mixed model fitted by REML with Satterthwaite
  t-tests and Tukey adjustment. Other notebooks on this dandiset can import it.
