# Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019) from dandiset 000574

Tests the findings of [Boran et al. (2019)](https://doi.org/10.1126/sciadv.aav3687) on
[DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), which holds the trials,
sorted units, scalp EEG, macroelectrode iEEG and microwire LFP of nine epilepsy patients doing a
modified Sternberg task (37 sessions, 8 s stored per trial).

| Claim | Outcome |
|---|---|
| Behavior: accuracy by set size, capacity, RT and workload, RT of errors (4 claims) | Reproduced |
| Electrode labels match the G-Node deposit (link) | Reproduced |
| 1526 neurons, 676 / 449 / 401 by region, 51 per session | Partially reproduced |
| Spike sorting quality | Partially reproduced |
| Hippocampal maintenance neurons (Fig. 2B) and their load dependence (Fig. 2C) | Reproduced |
| Entorhinal probe neurons (Fig. 3E); probe-aligned peaks above button-aligned | Reproduced |
| Few probe neurons task specific | Partially reproduced |
| dPCA variance and set-size angles (Fig. 4A) | Not reproduced |
| Speed lowest in maintenance (Fig. 4B) | Partially reproduced (with one reading of the z-score) |
| Distance largest in maintenance (Fig. 4C) | Reproduced (with the other reading of the z-score) |
| Hippocampal loadings (fig. S3d) | Reproduced |
| Encoding decodes later correctness (Fig. 4D) | Not reproduced |
| Maintenance decodes workload, leave-one-subject-out, maintenance neurons, no 6 against 8 (Fig. 4E, 4 claims) | Reproduced |
| Retrieval decodes IN/OUT (Fig. 4F) | Not reproduced |
| Subject 1 scalp EEG power | Partially reproduced |
| Subject 1 hippocampal power | Reproduced |
| Subject 1 maintenance neurons; subject 1 PLV with Pz | Partially reproduced |
| PLV peak in all subjects; workload PLV in eight of nine | Partially reproduced |
| Table S1 per subject; maintenance PLV above encoding; power unchanged; posterior gradient | Not reproduced |
| No left-right difference; no SOZ difference | Reproduced |
| Spike-field coherence (own notebook) | Partially reproduced |
| HFO rates | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset holds 1487 units where the paper has 1526, and gives no region for the microwires.
As the amended claims file says, a unit's region is that of the tip contact of its electrode
(contact 1): (a) its label as updated after visual inspection of MRI, which is the dandiset's
`location`, or (b) its Brainnetome label, which is not deposited for the four tip contacts
labelled by hand (25 units). The G-Node deposit of the data descriptor flags those contacts. It also
holds 39 sorted units of subject 6 session 3 that the dandiset lacks; with them, and with the 28 units
whose tip is labelled fusiform gyrus counted as entorhinal, the paper's counts come out exactly.
The phase locking outcomes rest on an assumption about the tapers, and that of the SOZ claim also on the
definition of the individual frequency band; the PLV notebook shows which of them depend on it. The attempt record, with the reasons, the assumptions and the findings about
the dataset, is [`attempts/boran-2019-01.yaml`](../../attempts/boran-2019-01.yaml).

- `reproduce_boran_2019.ipynb`: behavior, neurons, EEG and iEEG power, phase locking. About 14 minutes.
- `reproduce_boran_2019_decoding.ipynb`: the decoding claims (Fig. 4D to 4F). About 27 minutes.
- `reproduce_boran_2019_dpca.ipynb`: the dPCA claims (Fig. 4A to 4C, fig. S3d). About 20 minutes.
- `reproduce_boran_2019_plv.ipynb`: the phase locking claims under every open detail of the method,
  with chance rates and the paper's own electrode pairs. About 2 minutes.
- `reproduce_boran_2019_sfc.ipynb`: spike-field coherence; streams the LFP of 91 microwires. About
  10 minutes.
- `sternberg.py`: loading (tables, spikes, EEG, hippocampal iEEG, LFP, G-Node electrode labels and units), the permutation and
  cluster tests, multitaper spectra and PLV, pseudopopulation decoding, dPCA and PPC. Other
  notebooks on this dandiset can import it.

All five notebooks completed a run through `tools/entry.py` on 2026-12-28, and the numbers in the
conclusions are from that run. The revision after it corrected text and added printed checks (the
stage numbers and LFP timestamps in the first notebook, neurons of constant rate in the dPCA one,
counts by taper reading in the PLV one). The PLV notebook has run in full since; the other four have not,
because the G-Node server they read refused all requests that day. The added checks were run on their own.
