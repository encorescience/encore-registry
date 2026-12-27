# Medina-Aguinaga et al. (2023) from SPARC:338

Tests the findings of [Medina-Aguinaga et al. (2023)](https://doi.org/10.1038/s41598-023-39388-9) on
[SPARC:338](https://doi.org/10.26275/8zuc-gst1), version 1, which holds Spike2 recordings of filling cystometry in 8 sham
and 9 transected rats, with epidural stimulation at the L3 level.

| Claim | Outcome |
|---|---|
| baseline-sham-cystometry | partially reproduced (on an assumption) |
| baseline-sham-phasic-eus | reproduced |
| fig2ef-burst-frequency | partially reproduced |
| sci-three-patterns | partially reproduced |
| sci-filling-phase | partially reproduced |
| baseline-partial-burst-values | partially reproduced |
| baseline-dsd-values | partially reproduced (on an assumption) |
| baseline-overflow-values | partially reproduced |
| fig3a-sham-void-volume | blocked: data missing |
| fig3b-sham-ici | reproduced (on an assumption) |
| discussion-ici-parameter-dependent | reproduced |
| fig3c-sham-burst-duration-ns | reproduced (on an assumption) |
| fig3d-sham-in-out-ratio-ns | blocked: data missing |
| fig3cd-sham-high-parameters-reduce | blocked: data missing |
| discussion-frequency-dependent-increase | blocked: data missing |
| fig4-sham-burst-disruption | reproduced |
| fig4-sham-bladder-oscillations | reproduced |
| supptable2-sham-5hz-300ua | partially reproduced |
| fig5-partial-burst-5hz-150ua | partially reproduced |
| fig5-partial-burst-immediate-voids | partially reproduced |
| supptable2-partial-burst-5hz-150ua | partially reproduced |
| fig6-dsd-eus-follows-trains | partially reproduced |
| fig6b-8b-dsd-void-volume | partially reproduced |
| supptable2-dsd-5hz-300ua | partially reproduced |
| fig8a-partial-burst-void-volume-trend | reproduced |
| fig7-overflow-eus-follows-trains | partially reproduced |
| fig7-overflow-immediate-voids | partially reproduced |
| fig8c-overflow-void-volume | partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The voided volume was not deposited for any sham, so the claims that need it are blocked, or tested on their other values. Volumes exist for 6 of the 9 transected rats. The
paper gives no rules for detecting voids, bursts or non-voiding contractions; the rules here are in the helper, and the notebook shows
other settings. The result of fig3b-sham-ici rests on how cycles that ended without a void enter the ICI, by a reading that the claims
file does not list.

Checks made on the data: SHA-256 of every file, gaps, duplicate recordings, units and ranges, the typed stimulation labels against
the pulses, the length of the stimulus artifact, and the collected volume against the infused one. What did not agree is in the findings of the attempt record,
[`attempts/medina-aguinaga-2023-01.yaml`](../../attempts/medina-aguinaga-2023-01.yaml).

- `reproduce_medina_aguinaga_2023.ipynb`: the analysis. It takes about three minutes, two of them reading 17.8 GB. It needs
  up to about 11 GB of memory while it loads, as three files are read at a time.
- `l3_cystometry.py`: reading the Spike2 files from the archive, the stimulation blocks and their labels, the measures of voids, bursts and
  pressure, and the mixed model. Other notebooks on this dataset can import it.
