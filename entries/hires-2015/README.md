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
| Reproduced | 24 (3 resting on an assumption about a method the paper leaves open) |
| Partially reproduced | 9 |
| Not reproduced | 10 |
| Blocked, methods underspecified | 2 (fig4c-phase-decoding, fig6d-not-refractory) |

The counts of cells, the behaviour, the example cell of Figure 1, the group comparisons of
Figure 2, the touch-coupled spikes of L4 C2 and L5 cells, the modulation of touch responses
(Figure 5) and the Fano factors of Figure 6 are reproduced. The whisking bout durations, the
example cell's touch window and pre-touch counts, the touch-coupled spikes of L4 cells outside C2,
the touch or phase coupled time (Figure 3D) and the touch decoders of Figure 4 are not.

Checks made: the group labels, subjects, trial counts, spike counts and whisker arrays of the two
datasets were compared cell by cell; the stored Hilbert amplitude and phase against a band-pass and
Hilbert transform of the angle; the clock of spikes against whiskers, by each cell's touch latency
against the authors' metadata; recordings deposited twice; interspike intervals; the md5 of the
CRCNS tarball. Problems found: DANDI shifts Cell 20's spikes 10 ms later than its whisker data; the
files name 23 mice where the paper has 21; DANDI leaves three genotypes empty; one CRCNS session
names its mouse "JFXXXX"; DANDI's pole position is labelled mm but holds values near 6e11.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hires-2015-02.yaml`](../../attempts/hires-2015-02.yaml).
