# Alagapan et al. (2016) from Zenodo record 45811

Tests the findings of [Alagapan et al. (2016)](https://doi.org/10.1371/journal.pbio.1002424) on
[ZENODO:45811](https://zenodo.org/records/45811), which holds spectra, modulation indices (MI) and
electrode distances of three patients stimulated at 10 Hz, and the output of the paper's two models.

| Claim | Outcome |
|---|---|
| static-osc-strength-endogenous | Reproduced (assumption: percent change) |
| static-osc-strength-stimulation | Reproduced |
| static-stim-strength | Reproduced |
| static-state-dependence | Reproduced |
| network-eyes-closed | Reproduced |
| network-eyes-open | Reproduced |
| network-task-engaged | Reproduced |
| network-no-thalamus | Blocked: methods underspecified |
| network-no-cortico-cortical | Blocked: methods underspecified |
| artifact-suppression | Blocked: data missing |
| p001-stimulation-during | Reproduced |
| p001-endogenous-during | Reproduced |
| p001-no-state-difference-during | Reproduced |
| p001-peak-shift-during | Not reproduced |
| p001-peak-shift-after | Reproduced (assumption: search range) |
| p001-endogenous-after | Reproduced |
| p001-stimulation-after | Reproduced |
| p005-endogenous-during | Reproduced (assumption: endogenous peak or unit of the test) |
| p005-endogenous-after | Reproduced |
| p005-stimulation-during | Reproduced (assumption: electrode 4 left out) |
| p005-stimulation-after | Reproduced |
| p008-endogenous-during | Reproduced |
| p008-stimulation-during | Reproduced |
| p008-stimulation-after | Reproduced |
| p008-endogenous-after | Reproduced |
| figs5-local-enhancement | Reproduced, pooled over participants only |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The shift of P001's peak frequency during stimulation depends on the range searched for the peak, which
the paper does not give. The two ranges fixed in the claims file do not show it. With electrodes
averaged over trials, a search from 7 Hz to 10, 11 or 12 Hz gives exactly the printed values (9 Hz, p = 0.010), and
with trials averaged over electrodes a search from 7 Hz gives nearly those (8.95 Hz, p = 0.0114).

The deposited indices of P005's electrode 4 are 0 in every trial, though its spectra are in the file, so the authors
seem to have left it out. Without it the decrease of P005's 10 Hz power during stimulation has the printed p-values.
With it, the decrease with eyes open is significant only with a wider band than the authors used.

Within 20 mm of the stimulated electrodes some power remains at 30 to 50 Hz during stimulation, which may be
artifact. It may add to the rise at 10 Hz there. With the pairs that show it left out the rise is smaller
(0.076 against 0.114). It is still significant with the order of distance rows used here, but in only 41 to 45% of
random orders of the rows whose trial is assumed. The local rise itself (S5 Fig) is found under every order.

Checks made on the data: the file's MD5; trial, electrode and frequency counts; repeated trials (none);
the match of distance rows to trials, through the stimulating electrodes, and other matches for the trials they do
not settle (13 of 17 in P005, 20 of 28 in P001); the deposited MIs against the
spectra; the network spectra against their series; the example series of the summation model against a
rebuilt model and against the parameter sweep.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/alagapan-2016-01.yaml`](../../attempts/alagapan-2016-01.yaml).

- `reproduce_alagapan_2016.ipynb`: the analysis. It takes about six minutes, most of it simulating the
  network model.
- `dcs.py`: loading the file, the modulation index under each reading, the distances matched to trials,
  and the two models. Other notebooks on this record can import it.
