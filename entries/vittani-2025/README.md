# Vittani, Herlo, Wang et al. (2025) from dandiset 001414

Tests the findings of [Vittani et al. (2025)](https://doi.org/10.1073/pnas.2422069122) on
[DANDI:001414](https://dandiarchive.org/dandiset/001414/0.250603.1324), which holds the raw one-photon
movies of the paper's LED, whisker and startle experiments, the arteriole movies with their kymograph
rectangles, two-photon stacks and single images. Each astrocyte movie is streamed and reduced to its
mean intensity per frame, and the paper's pipeline (Blood Offset, photobleaching fit, dF/F0, peak,
rise, 80% decay, duration) is run under every reading the paper leaves open. Each arteriole movie is
reduced to the profile across the vessel in the paper's rectangles.

| Claim | Outcome |
|---|---|
| cAMP rises with LED length in anesthetized mice (Figure 1B, C) | Reproduced |
| cAMP kinetics against Table S1 (Figure 1G to J) | Reproduced, on an assumption |
| recordings 1 and 4 alike (Figure 1F) | Reproduced, on an assumption |
| awake cAMP, bPAC against control, Table S1 values (Figure 3B) | Partially reproduced |
| awake cAMP stable across recordings (Figure 3C, D) | Reproduced, on an assumption |
| awake against anesthetized kinetics | Partially reproduced, on an assumption |
| no cAMP difference between IP3R2 genotypes (Figure 4A to E) | Reproduced, on an assumption |
| IP3R2 cAMP values (Table S1) | Not reproduced |
| cAMP peaks and dilation rates lower in IP3R2 mice than in awake wild type (Figure 4J) | Reproduced |
| Ca2+ in anesthetized mice (Figure 5B to D) | Partially reproduced |
| Ca2+ rise and decay times (Figure S4F, G) | Partially reproduced |
| Ca2+ in awake mice (Figure 5E to G) | Not reproduced, on an assumption |
| Ca2+ reduced in IP3R2-/- mice (Figure 5H to J) | Partially reproduced |
| mild stimulation, cAMP (Figure 6C to E) | Partially reproduced, on an assumption |
| mild stimulation, Ca2+ (Figure 6F to H) | Partially reproduced |
| whisker cAMP grows with stimulation length (Figure S1P) | Partially reproduced, on an assumption |
| startle cAMP higher in awake mice (Figure S1N) | Partially reproduced, on an assumption |
| startle Ca2+ reduced in IP3R2-/- mice (Figure S4Z) | Not reproduced, on an assumption |
| two-photon Ca2+ and cAMP peaks correlate (Figure S5I) | Partially reproduced |
| two-photon Pink Flamindo rises after bPAC activation (Figure S1K) | Reproduced, on an assumption |
| bPAC and Pink Flamindo in cortical astrocytes (Figure 1K) | Partially reproduced |
| arterioles dilate, then constrict (Figure 2B) | Reproduced |
| area under the curve, first cohort (Figure 2D) | Reproduced |
| dilation duration and rate, first cohort (Figure 2G, H) | Partially reproduced, on an assumption |
| second cohort, 1 s (Figure S2E to K) | Partially reproduced, on an assumption |
| cAMP and dilation in the same order (Figure 2I) | Reproduced, on an assumption |
| timing in anesthetized mice (Figure 2J) | Partially reproduced |
| whisker dilation against LED dilation (Figure S1Q) | Partially reproduced |
| awake mice, area under the curve (Figure 3F) | Reproduced |
| awake mice, dilation duration not different (Figure 3H) | Not reproduced, on an assumption |
| awake mice, dilation rate (Figure 3I) | Partially reproduced |
| brief dilation in awake controls (Figure S3H) | Partially reproduced |
| timing in awake mice (Figure 3K) | Not reproduced |
| arterioles alike in IP3R2 genotypes (Figure 4G to I) | Reproduced, on an assumption |
| timing in IP3R2 mice (Figure 4K) | Not reproduced |
| transient Ca2+, sustained cAMP (Figure S5A to D) | Not reproduced, on an assumption |
| mild stimulation, area under the curve (Figure 6J) | Not reproduced |
| mild stimulation, duration and rate not different (Figure 6K, L) | Not reproduced |
| mild stimulation, order of events (Figure 6B) | Reproduced |
| size of the mild dilation (Figure 6I) | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two outcomes turn on one choice each. For Figure S5A to D the filtered arteriole trace already rises at the first
frame after the LED, before the Ca2+ peak. With two other definitions of the onset the claim holds in three of the four
groups (65 s baseline), which would be partially reproduced. For the cAMP response to mild stimulation the peak is looked
for in the whole recording. In the first 60 s only one of four values matches, which would be not reproduced.

The files hold raw movies only: no ROIs for the astrocyte signals, stimulus times or traces. The
ROIs were chosen here, and results are shown for several. LED onsets are found from the light's step in the recording,
and shock times from the movement of the awake mice. The "rotated" arteriole movies, on which the kymograph rectangles were
drawn, hold only the integers 0 to 3. The rotation is recovered from their empty corners and the
rectangles are placed on the raw movies. Eight files repeat an astrocyte movie of another file. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/vittani-2025-01.yaml`](../../attempts/vittani-2025-01.yaml).

- `reproduce_vittani_2025.ipynb`: the analysis. It streams all 500 files (351 GB) and takes about 30
  minutes, most of it streaming.
- `vittani.py`: parallel chunk streaming of the movies, the astrocyte signal pipeline and its
  readings, the recovery of the rotation and the arteriole diameters, the startle and two-photon measures.
  Other notebooks on this dandiset can import it.
