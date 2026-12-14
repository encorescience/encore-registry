# Hires, Gutnisky, Yu, O'Connor & Svoboda (2015) from DANDI:000013 and CRCNS:ssc-5

Tests the findings of [Hires et al. (2015)](https://doi.org/10.7554/elife.06619) on both of the
paper's datasets: [DANDI:000013](https://dandiarchive.org/dandiset/000013/0.220126.2143) (version
0.220126.2143, 52 NWB files) and [CRCNS:ssc-5](https://doi.org/10.6080/K0MG7MDV) (unversioned, read
from the public bucket). Both hold the same 52 juxtacellular recordings from barrel cortex of mice
localizing a pole with one whisker, and every claim is computed on both, side by side.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

| Outcome | Claims |
|---|---|
| Reproduced | 21 |
| Partially reproduced | 8 |
| Not reproduced | 3 |
| Blocked, methods underspecified | 13 (6 where the readings of a method disagree, 7 that depend on one of these) |

The counts of cells and the example cell of Figure 1, the group comparisons of Figure 2, the
modulation of touch responses (Figure 5) and the Fano factors of Figure 6 are reproduced. Of the
four behaviour claims, the task performance and the sample epoch are reproduced; the whisking
bouts and the touches before the response are partially reproduced, as is the count of mice. The
whisking bout durations, the example cell's touch window, the whisking rates of
the text and the decoding of the time since touch (Figure 4B) are not. The touch- and
phase-coupled spikes of Figure 3, the touch detection of Figure 4A, the phase decoding of Figure
4C, the refractory model of Figure 6D, the example cell's counts around touch and the L4 whisking
rate comparison are blocked: the readings of the method that the claims file names give
different outcomes, or, for Figure 4C, none reaches the paper's result.

Checks made: the group labels, subjects, trial counts, spike counts and whisker arrays of the two
datasets were compared cell by cell; each event variable (pole in reach, licks, touch onsets and
offsets) was checked to mark onsets or durations; the stored Hilbert amplitude and phase against a
band-pass and Hilbert transform of the angle; the clock of spikes against whiskers, by each cell's
touch latency against the authors' metadata; recordings deposited twice; interspike intervals; the
md5 of the CRCNS tarball. Problems found: DANDI shifts Cell 20's spikes 10 ms later than its whisker data; the
files name 23 mice where the paper has 21; DANDI leaves three genotypes empty; one CRCNS session
names its mouse "JFXXXX"; DANDI's pole position is labelled mm but holds values from 0 to about 1.4e12; CRCNS gives
the whisker of five L4 C2 cells as C1 or as C1 and C2, and DANDI does not say which whisker it holds.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hires-2015-02.yaml`](../../attempts/hires-2015-02.yaml).
