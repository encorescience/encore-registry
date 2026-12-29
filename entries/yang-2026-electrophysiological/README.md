# Yang & Xiao (2026) from dandiset 000020

Tests the findings of [Yang and Xiao (2026)](https://doi.org/10.64898/2026.01.08.698522) on
[DANDI:000020](https://dandiarchive.org/dandiset/000020/0.210913.1639), the Allen Institute
Patch-seq recordings from mouse visual cortex (4435 cells, one NWB file each), at the version the
paper cites. The notebook streams every file, reads the long-pulse, ramp and brief-pulse
current-clamp sweeps, and builds the per-cell features of the paper's Supplementary Table 1, its PCA
geometries, driver-line centroids, and the cross-protocol distance alignment with balanced
resampling and label-shuffle nulls.

| Claim | Outcome |
|---|---|
| Cells per protocol (Figure 1C) | Partially reproduced |
| Driver lines per protocol (Figure 1D) | Reproduced, resting on an assumption |
| Long-pulse variance explained (Figure 2A) | Not reproduced, resting on an assumption |
| Long-pulse continuum with biased lines (Figure 2B) | Reproduced |
| Pvalb centroid farthest from Vip and Sncg (Figure 2C) | Reproduced |
| Long-pulse PC1 and PC2 loadings (Figure 2D) | Not reproduced |
| Pvalb high, Vip low on long-pulse PC2 (Figure 2E) | Partially reproduced, resting on an assumption |
| Ramp variance explained (Figure 3A) | Partially reproduced |
| Ramp continuum with biased lines (Figure 3B) | Reproduced |
| Ramp PC1 and PC2 loadings (Figure 3D) | Partially reproduced, resting on an assumption |
| Recruitment current order of lines (Figure 3E) | Reproduced |
| Brief-response variance explained (Figure 4A) | Reproduced |
| Brief-response continuum with biased lines (Figure 4B) | Reproduced |
| Brief-response PC1 loadings (Figure 4C) | Reproduced |
| Response PC1 against base PC2 (Figure 4E) | Reproduced |
| Vip and Cck highest gain, Pvalb not (Figure 4F) | Reproduced |
| Cck and Sncg toward the high-gain end (Discussion) | Reproduced |
| Long PC2 against ramp PC1 centroids (Figure 5A) | Reproduced, resting on an assumption |
| Long against ramp distance alignment (Figure 5B) | Reproduced, resting on an assumption |
| Balanced correlations positive, with the paper's medians (Figure 5C) | Partially reproduced |
| True alignments above the label-shuffle null (Figures 5D to 5F) | Reproduced, resting on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper links no code and leaves most of its method open (quality control, spike detection,
which stimulus families form each protocol, the members of each feature set, the number of PCs,
line inclusion and the resampling settings). The notebook runs every reading the claims file names
and prints each result; the attempt record says which choices were assumed. The main assumption is
that the long-pulse sweeps are all long square-step families of both protocol versions: only that
reading gives the paper's long-pulse driver lines, while the long-pulse variance of Figure 2A is
matched only with the X4PS_SupraThresh sweeps alone, shown as a variant. X4PS_SupraThresh with the
older protocol's C1LSFINEST is shown as a variant too; it gives the paper's lines, but
no claim that fails under the main reading matches under it. The main long-pulse geometry pools the cells of the two protocol versions, and its PC2
is offset between them; the notebook shows the geometry of each version alone.

Checks made on the data: the stimulus descriptions and recording types in every file, the units
(mV and pA from the series' conversion factors), sampling rates, command amplitudes, ramp slopes and
pulse widths, baselines and baseline noise, counts of cells by driver line and protocol, the timing
of the voltage response against the command (sign of the deflection on long steps, peak at the
offset of the brief pulse), the voltage range of every sweep read, and duplicated sweeps across
files.

What was found about the dataset: one recording is deposited twice, under two subject and session
identifiers with different genotypes (Vip-IRES-Cre and Ndnf-IRES2-dgCre with Slc32a1-FlpO); 129
current-clamp sweeps in 114 files hold an all-zero voltage trace; there is no driver-line or
cell-type field, so the driver must be parsed from the genotype; and the dandiset holds two
protocol versions with different stimulus names and ramp designs, which its description does not
mention; and 23 sweeps in 16 files hold voltages outside -150 to +100 mV (down to -7714 mV) with
nothing marking them. Both files of the duplicated recording are left out of the analysis. The attempt record is
[`attempts/yang-2026-electrophysiological-02.yaml`](../../attempts/yang-2026-electrophysiological-02.yaml).

- `reproduce_yang_2026.ipynb`: the analysis. It takes about 18 minutes, of which streaming the
  files with 32 processes takes 11 to 13 (cell 2 prints the time).
- `patchseq.py`: streaming, sweep features, quality control, cell-level features, PCA, centroids,
  permutation tests and balanced resampling. Its docstring says where each parameter comes from.
