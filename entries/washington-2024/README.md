# Washington et al. (2024) from OpenNeuro ds005233

Tests the findings of [Washington et al. (2024)](https://doi.org/10.1073/pnas.2306029121) on
[OpenNeuro ds005233](https://openneuro.org/datasets/ds005233/versions/1.0.2), snapshot 1.0.2. It holds
resting-state fMRI of eight of the paper's nine pale spear-nosed bats and ultrasonic noise runs of six.

Of 40 claims, 1 is reproduced, 10 are partially reproduced, 5 are not reproduced and 24 are blocked.

| Claim | Outcome | What was found |
|---|---|---|
| fig2a-fifteen-networks | Partially reproduced (rests on an assumption) | ACC and PCC-RSC-IC-Hpc have the two highest peaks; 9 of 15 labels found |
| results-top-three-midline-bilateral | Partially reproduced (rests on an assumption) | Holds against LAPC; RAPC is not available |
| results-hippocampus-most-networks | Blocked: data missing | Region delineations not deposited |
| results-cingulate-most-cortical | Blocked: data missing | Region delineations not deposited |
| fig2b-dmln-node-overlap | Blocked: data missing | Region delineations not deposited |
| figs18-penetrance | Not reproduced (rests on an assumption) | 8 or 12 components reached by all bats, against 10 |
| tables1-tsnr | Not reproduced | Mean 46 against 139.74, similar order of bats |
| fig3-correlation-counts | Not reproduced (rests on an assumption) | 8 positive and 3 negative pairs, none after FDR |
| fig3-acc-pcc-rsc-connectivity | Reproduced (rests on an assumption) | Z 0.256, P 0.036 |
| fig3-acc-lapc-connectivity | Partially reproduced (rests on an assumption) | Z 0.258, P 0.0013, fails FDR |
| fig3-rapc-no-connectivity | Blocked: data missing | RAPC needs Bat 4 |
| fig3-dmln-left-over-right | Blocked: data missing | RAPC needs Bat 4 |
| fig3-strongest-correlations | Not reproduced (rests on an assumption) | Z 0.12 and 0.10, neither significant |
| fig3-dmln-auditory-networks | Blocked: other | BG-Hpc-LAC did not emerge |
| fig3-pcc-rsc-lapc | Partially reproduced (rests on an assumption) | Z 0.101 within tolerance, P 0.34 |
| fig3-midcc-amy-correlations | Not reproduced (rests on an assumption) | LAPC pair not significant, IC-SC pair of opposite sign |
| fig3-left-networks-not-interconnected | Blocked: other | BG-Hpc-LAC did not emerge |
| fig3-icsc-bghpclac-connectivity | Blocked: other | BG-Hpc-LAC did not emerge |
| fig3-cgcn-mgb-negative | Blocked: other | MGB-Dien did not emerge |
| figs23a-seed-pcc-rsc | Partially reproduced (rests on an assumption) | Average Z 3.59, 5 of 8 bats |
| figs23b-seed-midcc-amy | Partially reproduced (rests on an assumption) | Average Z 2.97, 4 of 8 bats |
| figs23cd-seed-below-threshold | Blocked: other | Te-OC-IC did not emerge |
| figs23e-seed-overlap | Partially reproduced (rests on an assumption) | Highest of the four overlaps, 5 of 8 bats |
| figs24-seed-occipital-control | Blocked: other | Depends on a blocked claim; three of four ROIs agree |
| figs6-s7-s12-lateralized-networks | Blocked: data missing | Region delineations not deposited |
| figs9-s13-homologous-networks | Blocked: data missing | Region delineations not deposited |
| figs25-auditory-subfields | Blocked: data missing | Region delineations not deposited |
| figs26-icsc-pdf | Blocked: data missing | Region delineations not deposited |
| figs27-jackknife-eleven-networks | Blocked: data missing | Eight of nine runs need Bat 4 |
| figs28-jackknife-unstable-networks | Blocked: data missing | Eight of nine runs need Bat 4 |
| tables3-jackknife-dmln-lapc-robust | Blocked: data missing | Eight of nine runs need Bat 4 |
| tables3-acc-lapc-survives-fdr | Blocked: data missing | Eight of nine runs need Bat 4 |
| figs29-jackknife-eight-connections | Blocked: data missing | Eight of nine runs need Bat 4 |
| fig4c-noise-activation | Partially reproduced (rests on an assumption) | Midbrain cluster, T 9.73, if the run starts with 16 s of silence |
| fig4d-noise-deactivation | Partially reproduced (rests on an assumption) | Lateral cortex on both sides, if the run starts with 16 s of silence |
| figs30c-deactivation-right-larger | Blocked: data missing | Region delineations not deposited |
| fig4d-networks-overlap-deactivation | Blocked: data missing | Region delineations not deposited |
| figs31-noise-deactivates-auditory-cortex | Partially reproduced (rests on an assumption) | Mean -0.129%, 5 of 6 bats, in a circular ROI |
| figs31-echolocation-activates-auditory-cortex | Blocked: data missing | Echolocation runs not deposited |
| figs33-epi-noise-below-hearing | Blocked: data missing | Sound recordings not deposited |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Three assumptions carry most of the tested outcomes. The rest runs are placed in the authors' template
space by their headers, since the template is not deposited. A variant with a nonlinear step finds other
networks and would change four outcomes. The 4 mm of the seed ROIs is read in header
units, 0.4 mm of tissue. The first noise block is taken to start after 16 s of silence, which the data
favour; with noise at scan 0 or after 32 s the sign of both noise contrasts is reversed. The notebook shows
the other readings beside each result.

Checks made on the data: which runs exist for each bat, against the README; image shapes, voxel sizes and
checksums; duplicated images; the geometry of the T2 scans against their labels; the match of each rest run
to every noise run, which confirms the README's bat numbers for the five bats with both runs; left and right
between the two kinds of run; head motion; the period and the end of the noise cycle; the stability of the ICA
over five seeds.

- `reproduce_washington_2024.ipynb`: the analysis. It takes about 20 minutes, most of it registration,
  smoothing and the group ICAs.
- `batfmri.py`: loading, realignment, normalization, group ICA, network correlations, seed analysis and the
  block model, with the source of each method. Other notebooks on this dataset can import it.
- The attempt record, with the reasons and the differences from the paper's method, is
  [`attempts/washington-2024-01.yaml`](../../attempts/washington-2024-01.yaml).
