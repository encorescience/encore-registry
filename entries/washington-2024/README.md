# Washington et al. (2024) from OpenNeuro ds005233

Tests the findings of [Washington et al. (2024)](https://doi.org/10.1073/pnas.2306029121) on
[OpenNeuro ds005233](https://openneuro.org/datasets/ds005233/versions/1.0.2), snapshot 1.0.2. It holds
resting-state fMRI of eight of the paper's nine pale spear-nosed bats and ultrasonic noise runs of six.

Of 40 claims, 1 is reproduced, 11 are partially reproduced, 6 are not reproduced and
22 are blocked. Three outcomes changed after the third round of verification (two to blocked, one to not
reproduced). A proposal to block a fourth, `fig3-acc-lapc-connectivity`, was not accepted and stays on record.

| Claim | Outcome | What was found |
|---|---|---|
| fig2a-fifteen-networks | Not reproduced (rests on an assumption) | ACC and PCC-RSC-IC-Hpc have the two highest peaks in 2 of 7 runs; two midline components dominate in all 7, but the label of the posterior one changes, and is close to a tie in two runs |
| results-top-three-midline-bilateral | Partially reproduced (rests on an assumption) | Two of the three found, on the midline, more balanced than LAPC at one threshold of two; 4 of 7 runs agree |
| results-hippocampus-most-networks | Blocked: data missing | Region delineations not deposited |
| results-cingulate-most-cortical | Blocked: data missing | Region delineations not deposited |
| fig2b-dmln-node-overlap | Blocked: data missing | Region delineations not deposited |
| figs18-penetrance | Not reproduced (rests on an assumption) | 10 or 11 components reached by all bats, against 10, but one by only 3 of 8; rests on reading 7 of 9 as a proportion |
| tables1-tsnr | Not reproduced | Mean 46 against 139.74, similar order of bats |
| fig3-correlation-counts | Partially reproduced (rests on an assumption) | 26 positive and 4 negative pairs, 1 and 0 after FDR, against 24, 13, 10 and 6; 5 of 7 runs agree |
| fig3-acc-pcc-rsc-connectivity | Reproduced (rests on an assumption) | Z 0.350, P 0.030; 4 of 7 runs agree, and the posterior component may blend two networks |
| fig3-acc-lapc-connectivity | Partially reproduced (rests on an assumption) | Z 0.248, P 0.0042, fails FDR; steady where LAPC is found, which is in 4 of 7 runs. A proposal to block it was not accepted in round 3 |
| fig3-rapc-no-connectivity | Blocked: data missing | RAPC needs Bat 4 |
| fig3-dmln-left-over-right | Blocked: data missing | RAPC needs Bat 4 |
| fig3-strongest-correlations | Not reproduced (rests on an assumption) | ACC with PCC-PPC-RAC is 0.171, against 0.4086; 6 of 7 runs agree |
| fig3-dmln-auditory-networks | Partially reproduced (rests on an assumption) | One pair significant here, one more in the variants that find BG-Hpc-LAC; all 7 runs agree |
| fig3-pcc-rsc-lapc | Blocked: other | 4 of 7 runs do not find both networks; Z 0.139, P 0.0403 in the main run, negative in the two repeats that find both |
| fig3-midcc-amy-correlations | Not reproduced (rests on an assumption) | MidCC-Amy not found here; not reproduced in the variants and repeats that find it |
| fig3-left-networks-not-interconnected | Not reproduced (rests on an assumption) | PCC-PPC-RAC with LAPC is negative, -0.153 against 0.1897; 6 of 7 runs agree |
| fig3-icsc-bghpclac-connectivity | Blocked: other | Main run and variants do not find both networks; 5 of 6 repeats do, and are positive and within tolerance |
| fig3-cgcn-mgb-negative | Blocked: other | MGB-Dien is found in 2 of 7 runs, with positive means, and the variants disagree about its sign |
| figs23a-seed-pcc-rsc | Partially reproduced (rests on an assumption) | Average Z 3.90 against 2.83, 5 of 8 bats; 4 of 7 runs agree |
| figs23b-seed-midcc-amy | Partially reproduced (rests on an assumption) | Judged on the variants that find MidCC-Amy: average Z 2.97 to 3.90, too few bats; all 7 runs agree |
| figs23cd-seed-below-threshold | Blocked: other | Te-OC-IC did not emerge in any run |
| figs23e-seed-overlap | Partially reproduced (rests on an assumption) | Judged on the variants that find both networks: highest of the four overlaps, 5 of 8 bats; all 7 runs agree |
| figs24-seed-occipital-control | Partially reproduced (rests on an assumption) | Three of five ROIs agree, one of them from the variants; 4 of 7 runs agree |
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
| figs31-noise-deactivates-auditory-cortex | Partially reproduced (rests on an assumption) | Mean -0.148%, 4 of 6 bats, in a circular ROI; 4 or 5 of 6 over the runs |
| figs31-echolocation-activates-auditory-cortex | Blocked: data missing | Echolocation runs not deposited |
| figs33-epi-noise-below-hearing | Blocked: data missing | Sound recordings not deposited |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The networks found are not stable. The registration was made seven times, six of them from starting positions
shifted by about 1e-7 mm, the size of rounding errors. Each run finds 7 to 10 of the 15 labels, and only ACC, BG
and L-Hpc-MGB are found in all seven. Eight of the 21 claims judged on every run keep one outcome in all seven.
The outcomes above are those of the main run, except for three where most runs give another one
(fig2a-fifteen-networks, fig3-pcc-rsc-lapc and fig3-cgcn-mgb-negative). The notebook shows all seven.

Four choices carry most of the tested outcomes.

- Normalization. The study template is not deposited, so it is made again from the T2 scans of the same 13
  bats, and the paper's route is followed. Two variants, one without normalization, find other sets of
  networks. The counts of networks and correlations change with this step.
- Labels. A component gets a label by the position of its peak. The posterior component on which the
  one reproduced claim rests may blend PCC-RSC-IC-Hpc with MidCC-Amy, and which label it gets changes between
  runs. Six of the claims judged use a network that the main run lacks and the variants find.
- Seed ROIs. Their 4 mm are read in header units, 0.4 mm of tissue.
- Timing. The first noise block is taken to start after 16 s of silence, which the data favour. With noise at
  scan 0 or after 32 s the sign of both noise contrasts is reversed.

The notebook shows the other readings beside each result.

Checks made on the data: which runs exist for each bat, against the README; image shapes, voxel sizes and
checksums; duplicated images; the geometry of the T2 scans against their labels; the match of each rest run
to every noise run, which confirms the README's bat numbers for the five bats with both runs; left and right
between the two kinds of run; whether the noise runs were normalized or smoothed; head motion; the period and
the end of the noise cycle; the stability of the ICA over five seeds; the stability of the whole route over
seven registrations.

- `reproduce_washington_2024.ipynb`: the analysis. It takes 30 to 40 minutes, most of it the seven
  registrations, smoothing and the group ICAs. The first cell holds the arithmetic to AVX2 instructions, so that
  processors round alike. Repeating the numbers was checked on one machine only.
- `batfmri.py`: loading, realignment, normalization, group ICA, network correlations, seed analysis and the
  block model, with the source of each method. Other notebooks on this dataset can import it.
- The attempt record, with the reasons and the differences from the paper's method, is
  [`attempts/washington-2024-01.yaml`](../../attempts/washington-2024-01.yaml).
