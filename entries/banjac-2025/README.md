# Banjac et al. (2025) from ZENODO:24302716

Tests the findings of [Banjac et al. (2025)](https://doi.org/10.1038/s41598-025-27298-x) on
[ZENODO:24302716](https://zenodo.org/records/24302716), which holds the 50-kHz call counts, distance moved
and sucrose intake of 36 Wistar (W) and 36 Wistar-Kyoto (WKY) rats given amphetamine (AMPH), morphine
(MORPH) or saline (SAL). The two place preference claims are tested on the tables in the paper's OSF
project, [ekxm2](https://osf.io/ekxm2/), as Zenodo does not have them.

| Claims | Outcome |
|---|---|
| Basal calls (3) | Reproduced |
| Calls after the drugs (10) | 9 reproduced, one of them on an assumption; 1 not reproduced |
| Locomotion (7) | Reproduced |
| Call types and their probability (7) | Reproduced |
| Place preference (2) | 1 reproduced on an assumption, 1 not reproduced |
| Sucrose preference (3) | Reproduced |
| Anticipatory calls and locomotion (3) | Reproduced |

Not reproduced:

- "The number of 50-kHz calls in W rats did not differ significantly between the first and fourth AMPH
  administrations." The paired t-test the Methods name finds a rise (p = 0.0014 corrected).
- No other place preference. The interaction in W rats at 5 min has p = 0.029 by the paper's test.

"MORPH did not affect locomotor activity" is reproduced with the Bonferroni correction that its criterion fixes. Without it,
W rats move less after the fourth MORPH administration than after the first (p = 0.048).

The claims that treatment or line does not predict trill, FM or flat calls after the first and fourth
administrations are reproduced by the paper's Wald tests only. Likelihood-ratio tests of the models without the
interaction find these effects. For the anticipatory calls they find no effect of treatment either.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The FM counts on Zenodo are filed under the wrong rat in 15 sessions. Use the counts in the OSF file
`USVs_FM_calls_FINAL.xlsx` for any analysis of FM calls per rat. That file covers the basal, first and fourth
sessions, so the anticipatory FM counts on Zenodo could not be checked. The FM counts of W21 and W23 after the
fourth administration do not fit their other counts in either deposit.

Checks made on the data: group sizes, one row per rat and occasion, treatment groups across the three files,
repeated rows, the sum of the call types, distance against velocity, normalised intake against its parts,
FM counts and call totals against OSF, and the place preference means against the paper's table S4.

- `reproduce_banjac_2025.ipynb`: the analysis. It takes one to two minutes.
- `banjac.py`: loading the files with tidy labels, and the paper's tests.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/banjac-2025-01.yaml`](../../attempts/banjac-2025-01.yaml).
