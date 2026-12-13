# Gable et al. (2026), Figure S4, from DANDI:000010

Tests the findings of [Gable et al. (2026)](https://doi.org/10.1523/jneurosci.0974-26.2026) that can
be tested on [DANDI:000010](https://dandiarchive.org/dandiset/000010/0.220126.1905), the ALM
silicon-probe recordings of Li et al. (2015) that the paper reanalyses for Figure S4 and Table 5:
whether neurons at the two extremes of population coupling are more correlated with each other
than with the rest. The paper's other findings rest on its own two-photon imaging of synapses and
tuft dendrites, which is not in the dandiset nor in any public archive the paper names.

| Claim | Outcome |
|---|---|
| Mice, sessions and neuron pairs of the reanalysis (8 + 3 mice, 20 sessions, 753 and 6,586 pairs) | Not reproduced |
| Lowest coupling bin more correlated within itself (0.06) | Reproduced, resting on an assumption |
| Three highest bins more correlated within themselves (0.02, 0.06, 0.1) | Not reproduced, resting on an assumption |
| No excess in the three middle bins | Reproduced, resting on an assumption |
| 30 claims on the paper's imaging | Blocked: data not public |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves open which units enter a selected session, how the firing-rate threshold is
measured, which trials are kept, whether the Ai32 crosses count as the two Cre lines, and how the
sessions without a photostimulation record were handled; the dataset adds a sixth question, as it
holds every phototagged unit twice, and two more units twice in one session with nearly the same
spikes. The notebook runs all 64 combinations. None rebuilds the paper's 8 Sim1_KJ18-Cre and 3
Tlx_PL56-Cre mice in 20 sessions (at most 7 and 3, in 17 or 18 sessions, with the duplicates
kept; 6 and 2 with each unit once), and the outcomes of the three pair claims depend on the
combination, so they rest on the one the paper best supports, stated in the notebook. With the
sessions held fixed, the duplicated units raise the top bin's difference from 0.048 to 0.121 (the
adopted reading's 14 sessions) and from 0.069 to 0.130 (the 17 sessions selected with them); in
the adopted reading, keeping the duplicates puts the lowest bin's difference below
tolerance and makes one middle bin significant. The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/gable-2026-02.yaml`](../../attempts/gable-2026-02.yaml).

Checks made on the data (in the notebook's data check): subjects, genotypes and strains; unit
quality and cell-type labels; trial, event and photostimulation counts per session; epoch timing
against Li et al. (2015) (sample and delay 1.3 s each); the units' observation intervals (shared by
all units of a session, no spike outside them); firing-rate ranges; the clock shared by spikes and
trial events (decoding of the instructed lick direction from sample onset, against labels moved by
one trial; not established in 210862_20130626, and leaving that session out changes no outcome); files deposited twice (none), units deposited twice (72 identical pairs) and units
sharing nearly all their spikes (2 pairs); the trials without task events (906, by outcome).

- `reproduce_gable_2026.ipynb`: the analysis. It takes about 4 minutes, most of it streaming the
  files' metadata.
- `alm_coupling.py`: loading from the dandiset, the selection readings, trial-specific activity,
  population coupling, pair tables and the hierarchical bootstrap test, with the source of each
  parameter.
