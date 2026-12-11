# Millman et al. (2020) from dandiset 000039

Tests the findings of [Millman et al. (2020)](https://doi.org/10.7554/elife.55130), "VIP interneurons
in mouse primary visual cortex selectively enhance responses to weak but specific stimuli", on
[DANDI:000039](https://dandiarchive.org/dandiset/000039/0.230223.1216), the Allen Institute's
two-photon imaging of contrast tuning in Vip, Sst, Cux2, Rorb, Rbp4 and Ntsr1 mice. The paper's
VISp sessions are all in the dandiset; the analysis follows the paper's code for the session list
and for the cells imaged twice.

| Claim | Outcome |
|---|---|
| The dandiset holds the sessions of the paper's code | Reproduced |
| Most neurons are responsive | Reproduced |
| Virtually all VIP neurons respond only at low contrast to front-to-back motion | Not reproduced |
| VIP neurons have the greatest direction bias, front-to-back | Not reproduced |
| The VIP bias is consistent across sessions and mice | Not reproduced |
| Running does not carry the grating direction | Reproduced |
| High contrast suppresses many VIP neurons, rarely others | Reproduced |
| VIP dF/F rises at low and falls at high contrast | Reproduced |
| VIP neurons prefer low contrast, SST neurons high | Reproduced |
| Contrast preference shifts to high with depth | Not reproduced |
| Layer 4 holds both low and high contrast preferring neurons | Reproduced |
| Layer 2/3 bias at 5% and 10% contrast only; none in deeper layers | Partially reproduced |
| SST neurons are weakly selective with varied preferences | Not reproduced |
| Pyramidal neurons are selective and tile the directions | Not reproduced |
| Responses change in concert near 20% contrast | Reproduced |
| Running increases activity in VIP, SST, L2/3 and L4 | Reproduced |
| Running VIP population tuned to low contrast front-to-back motion | Reproduced |
| Running raises SST high contrast responses, broadly tuned | Not reproduced |
| L2/3 population responds more at low than high contrast | Reproduced |
| L4 population comparable across contrasts | Not reproduced |
| Low contrast running enhancement specific to VIP and L2/3 | Reproduced |
| GLMs keep 12 to 15 of 126 terms | Not reproduced |
| VIP GLM terms: blank, low contrast, running, directions 0 and 180 | Partially reproduced |
| SST GLM terms: high contrast, direction 0, running by direction | Partially reproduced |
| L2/3 GLM terms: running, low contrast, all directions | Not reproduced |
| Model: VIP suppressed at high input, peak at 0 degrees | Reproduced |
| Model: VIP-to-SST ablation reduces low-input gain | Not reproduced |
| Model: PV inhibition at weak, SST at strong input | Reproduced |
| Model: ISN transition near 50 and critical VIP-to-SST weight | Blocked: methods underspecified |
| Model: gain increase at weak input, growing with the weight | Not reproduced |
| Model: robust to the PV/SST weight ratio until 0.8 and 0.95 | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the two published versions hold the same files; every session of the
code's manifest is in the dandiset with the same experiment id, mouse, genotype and depth; frame
rate, contrasts and directions are as the Methods describe; the trial windows line
up with the responses (the contrast between conditions peaks with the windows shifted by 0 to 30
frames and falls to chance a trial away); the VIP cell count after the code's duplicate list is 63,
as the paper states.

What was found: the epoch table's times are frame indices although it says seconds; the event
series are named against their content and carry no description; one Cux2 session is labelled
VISp in its file and VISpm in the paper's manifest and in its own description; the files do not
mark the cells imaged in an earlier session (they share no cell id with the earlier session); the
720-trial sessions hold 11 to 15 trials per condition and 26 to 30 blank trials, and the 1176-trial
sessions 24 of each, where the Methods give 15 to 24 per condition and 30 blank trials.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/millman-2020-02.yaml`](../../attempts/millman-2020-02.yaml).

- `reproduce_millman_2020.ipynb`: the data claims, Figures 2 to 4. About 54 minutes, most of it
  the bootstrap tests and the GLM cross-validation.
- `ssn_model.ipynb`: the paper's network model of Figure 5, run from its code. About 10 minutes.
- `millman.py`: loading the files and the measures (responsiveness, suppression by contrast,
  vector sums, model selection, run split, the L1 Poisson solver).
- `ssn.py`: fetching and running the paper's model code.
