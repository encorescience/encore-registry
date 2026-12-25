# Willett et al. (2016) from DRYAD:m905qfv5j

Tests the findings of [Willett et al. (2016)](https://doi.org/10.1523/eneuro.0147-15.2016) on
[DRYAD:m905qfv5j](https://doi.org/10.5061/dryad.m905qfv5j), version id 220993. The dataset is one workbook with the value of
each electrophysiological property for 27 male and 35 female medium spiny neurons of the rat nucleus accumbens
shell, and the current-step tables of 27 of them.

| Claim | Outcome |
|---|---|
| No sex difference in any of 19 properties | Reproduced (smallest p = 0.062, resting potential) |
| Each of the 16 properties of Table 1, separately | Reproduced (16 claims) |
| Each of the 3 mEPSC properties of Table 2, separately | Reproduced (3 claims) |
| Females seem to rectify more in Figure 4C (F = 11.61) | Partially reproduced, on 27 of 62 neurons; rests on an assumption |
| A minority of males drives that difference | Reproduced; rests on an assumption |
| No spontaneous firing | Partially reproduced, 27 of 62 neurons can be tested and none fired |
| No property has a bimodal distribution | Blocked, the paper gives no method |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Resting potential is close to the threshold. With one mean per animal, inferred from recording date and
sex, it differs between the sexes (p = 0.017). Leaving out a single neuron can bring p below 0.05 for resting
potential, AHP peak and capacitance.

The test read into Figure 4C counts the 14 current steps of a neuron as independent, which makes its p values too small.
With sex shuffled between neurons, the differences found on the 27 neurons have p = 0.16 (slopes) and 0.15 (elevations).
The claim that a minority of males drives the difference is tested on the nominal p values too.

Checks made on the data: the counts of neurons, animals and ages against the paper; the derived columns
against their definitions; the summary sheet against the per-neuron sheets; the normality of each property
against the test the paper chose; the filed FI slopes against the paper's range; and the files against the SHA-256 Dryad lists. The problems found, the main one
being that the columns recorded after TTX and picrotoxin sit on the wrong rows, are in the attempt record,
[`attempts/willett-2016-01.yaml`](../../attempts/willett-2016-01.yaml), and each problem with the data names the
notebook cell that shows it. The four findings about the paper are explained in the record.

- `reproduce_willett_2016.ipynb`: the analysis. A clean run takes about 20 seconds, as timed by `tools/entry.py run`.
- `nac_msn.py`: loads the summary sheet and the per-neuron sheets, and runs the tests.

The notebook reads the workbook from the directory where the registry stages Dryad files, because Dryad requires a
token to download (`docs/archives/dryad.md`).
