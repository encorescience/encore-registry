# Washington et al. (2024) from OpenNeuro ds005233

Tests the findings of [Washington et al. (2024)](https://doi.org/10.1073/pnas.2306029121) on
[OpenNeuro ds005233](https://openneuro.org/datasets/ds005233/versions/1.0.2), snapshot 1.0.2. It holds
resting-state fMRI of eight of the paper's nine pale spear-nosed bats and ultrasonic noise runs of six.

Of 40 claims, 2 are reproduced, 12 are partially reproduced, 6 are not reproduced and
20 are blocked.

| Claim | Outcome | What was found |
|---|---|---|
| fig2a-fifteen-networks | Partially reproduced (rests on an assumption) | ACC and PCC-RSC-IC-Hpc have the two highest peaks; 9 of 15 labels found |
| results-top-three-midline-bilateral | Partially reproduced (rests on an assumption) | Two of the three found, on the midline, more balanced than LAPC at one threshold of two |
| results-hippocampus-most-networks | Blocked: data missing | Region delineations not deposited |
| results-cingulate-most-cortical | Blocked: data missing | Region delineations not deposited |
| fig2b-dmln-node-overlap | Blocked: data missing | Region delineations not deposited |
| figs18-penetrance | Not reproduced (rests on an assumption) | 10 or 11 components reached by all bats, against 10, but one by only 3 of 8 |
| tables1-tsnr | Not reproduced | Mean 46 against 139.74, similar order of bats |
| fig3-correlation-counts | Partially reproduced (rests on an assumption) | 26 positive and 4 negative pairs, 1 and 0 after FDR, against 24, 13, 10 and 6 |
| fig3-acc-pcc-rsc-connectivity | Reproduced (rests on an assumption) | Z 0.351, P 0.030; the posterior component may blend two networks |
| fig3-acc-lapc-connectivity | Partially reproduced (rests on an assumption) | Z 0.248, P 0.0043, fails FDR |
| fig3-rapc-no-connectivity | Blocked: data missing | RAPC needs Bat 4 |
| fig3-dmln-left-over-right | Blocked: data missing | RAPC needs Bat 4 |
| fig3-strongest-correlations | Not reproduced (rests on an assumption) | ACC with PCC-PPC-RAC is 0.171, against 0.4086 |
| fig3-dmln-auditory-networks | Partially reproduced (rests on an assumption) | One pair significant here, one more in the variants that find BG-Hpc-LAC |
| fig3-pcc-rsc-lapc | Reproduced (rests on an assumption) | Z 0.139, P 0.0405; no variant agrees |
| fig3-midcc-amy-correlations | Not reproduced (rests on an assumption) | MidCC-Amy not found here; not reproduced in the variants that find it |
| fig3-left-networks-not-interconnected | Not reproduced (rests on an assumption) | PCC-PPC-RAC with LAPC is negative, -0.153 against 0.1897 |
| fig3-icsc-bghpclac-connectivity | Blocked: other | No analysis finds both networks |
| fig3-cgcn-mgb-negative | Not reproduced (rests on an assumption) | Both networks have positive means |
| figs23a-seed-pcc-rsc | Partially reproduced (rests on an assumption) | Average Z 3.90 against 2.83, 5 of 8 bats |
| figs23b-seed-midcc-amy | Partially reproduced (rests on an assumption) | Judged on the variants that find MidCC-Amy: average Z 2.97 to 3.90, too few bats |
| figs23cd-seed-below-threshold | Blocked: other | Te-OC-IC did not emerge |
| figs23e-seed-overlap | Partially reproduced (rests on an assumption) | Judged on the variants that find both networks: highest of the four overlaps, 5 of 8 bats |
| figs24-seed-occipital-control | Partially reproduced (rests on an assumption) | Three of five ROIs agree, one of them from the variants |
| figs6-s7-s12-lateralized-networks | Blocked: data missing | Region delineations not deposited |
| figs9-s13-homologous-networks | Blocked: data missing | Region delineations not deposited |
| figs25-auditory-subfields | Blocked: data missing | Region delineations not deposited |
| figs26-icsc-pdf | Blocked: data missing | Region delineations not deposited |
| figs27-jackknife-eleven-networks | Blocked: data missing | Eight of nine runs need Bat 4 |
| figs28-jackknife-unstable-networks | Blocked: data missing | Eight of nine runs need Bat 4 |
| tables3-jackknife-dmln-lapc-robust | Blocked: data missing | Eight of nine runs need Bat 4 |
| tables3-acc-lapc-survives-fdr | Blocked: data missing | Eight of nine runs need Bat 4 |
| figs29-jackknife-eight-connections | Blocked: data missing | Eight of nine runs need Bat 4 |
| fig4c-noise-activation | Partially reproduced (rests on an assumption) | Midbrain clusters on both sides, T 8.2, if the run starts with 16 s of silence |
| fig4d-noise-deactivation | Partially reproduced (rests on an assumption) | Lateral cortex on both sides, if the run starts with 16 s of silence |
| figs30c-deactivation-right-larger | Blocked: data missing | Region delineations not deposited |
| fig4d-networks-overlap-deactivation | Blocked: data missing | Region delineations not deposited |
| figs31-noise-deactivates-auditory-cortex | Partially reproduced (rests on an assumption) | Mean -0.148%, 4 of 6 bats, in a circular ROI |
| figs31-echolocation-activates-auditory-cortex | Blocked: data missing | Echolocation runs not deposited |
| figs33-epi-noise-below-hearing | Blocked: data missing | Sound recordings not deposited |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Four choices carry most of the tested outcomes.

- Normalization. The study template is not deposited, so it is made again from the T2 scans of the same 13
  bats, and the paper's route is followed. Two variants, one without normalization, find other sets of
  networks. The counts of networks and correlations change with this step.
- Labels. A component gets a label by the position of its peak. The posterior component on which both
  reproduced claims rest may blend PCC-RSC-IC-Hpc with MidCC-Amy. Seven claims use a network that only the
  variants find.
- Seed ROIs. Their 4 mm are read in header units, 0.4 mm of tissue.
- Timing. The first noise block is taken to start after 16 s of silence, which the data favour. With noise at
  scan 0 or after 32 s the sign of both noise contrasts is reversed.

The notebook shows the other readings beside each result.

Checks made on the data: which runs exist for each bat, against the README; image shapes, voxel sizes and
checksums; duplicated images; the geometry of the T2 scans against their labels; the match of each rest run
to every noise run, which confirms the README's bat numbers for the five bats with both runs; left and right
between the two kinds of run; whether the noise runs were normalized or smoothed; head motion; the period and
the end of the noise cycle; the stability of the ICA over five seeds.

- `reproduce_washington_2024.ipynb`: the analysis. It takes about 24 minutes, most of it registration,
  smoothing and the group ICAs.
- `batfmri.py`: loading, realignment, normalization, group ICA, network correlations, seed analysis and the
  block model, with the source of each method. Other notebooks on this dataset can import it.
- The attempt record, with the reasons and the differences from the paper's method, is
  [`attempts/washington-2024-01.yaml`](../../attempts/washington-2024-01.yaml).
