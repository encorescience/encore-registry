# Okubo, Mackevicius, Payne, Lynch & Fee (2015) from CRCNS am-3

Tests the findings of [Okubo et al. (2015)](https://doi.org/10.1038/nature15741), "Growth and splitting of neural
sequences in songbird vocal development", on [CRCNS am-3](https://doi.org/10.6080/K01N7Z2Z), which holds the spike
times and syllable segments of 1,125 HVC projection neurons recorded in 32 juvenile zebra finches during singing.
The adult neurons the paper adds from earlier recordings are not in it. The model claims run a Python port of the
paper's own model code.

| Claims | Outcome |
|---|---|
| Neuron counts, stages and ages; protosyllable participation; latency shift from subsong to later stages; bird 1's protosequence; HVCRA and HVCX alike | Reproduced (7) |
| Shared and specific neurons of bird 1 early and late; shared fraction falling across birds and in bird 2; B/D sharing in bird 1; bias; shared proportions of HVCRA and HVCX; the IBI of shared and specific neurons; bird 2 before beta | Reproduced, resting on a rule standing in for the paper's visual window adjustment or on another stated assumption (9) |
| Locking and rhythm rising through development; protosequence latencies; skipping cycles | Partially reproduced (4) |
| Coverage; latency correlations of bird 1; totals over all pairs; bird 2 after beta | Partially reproduced, resting on a stated assumption (4) |
| Subsong locking (19 of 39); rhythmic neurons in subsong and the protosyllable stage; bird 4's protosyllable-stage rhythms; independence of simultaneous pairs (median r^2 0.119 against 0.072, still low) | Not reproduced (4) |
| Bout-related counts; latency correlations of the other pairs | Not reproduced, resting on a stated assumption (2) |
| Burst width against adults (adult neurons missing); bird 3's phase analysis and the motif strategy (bird 3's labels missing); acoustic differences (the acoustic features were not computed in this attempt) | Blocked (4) |
| Model (8 claims) | 7 reproduced (one, the new chain at bout onset, on an assumption), 1 not reproduced (three-group motif strategy, on an assumption) |

The rule for the window adjustment has settings the paper does not give. The notebook varies them: the counts of shared
and specific neurons in birds 1 and 2 hold for most settings, not for all.
In bird 2 before beta the counts match, but the 4 bout-onset neurons are part of the protosequence, where the paper
calls them a different subset.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons, readings and differences from the paper's method, is
[`attempts/okubo-2015-01.yaml`](../../attempts/okubo-2015-01.yaml).

- `reproduce_okubo_2015.ipynb`: the analysis, under 20 minutes; the longest single step, about a third of it, is the
  per-neuron measures with their surrogate tests (locking, bouts, rhythmicity), run in 4 processes.
- `hvc.py`: loading the analysis files and the neuron list from the public bucket, and the measures of the
  Methods (syllable and bout locking, rhythmicity, shared and specific neurons, protosyllables, coverage).
- `hvcmodel.py`: the network model of the paper's Supplementary Information, ported from MATLAB, and the motif-strategy script of the GitHub repository its code names (commit 05dc96b).
