# Aery Jones et al. (2021) from dandiset 000165

Tests the findings of [Aery Jones et al. (2021)](https://doi.org/10.1016/j.celrep.2021.110159) that can
be tested on [DANDI:000165](https://dandiarchive.org/dandiset/000165/0.211118.1526), which holds the
1 kHz LFP, MUA spike times and position of 64 PV-Cre, SST-Cre and PV-Cre/SST-Cre mice in 572 home cage
and linear track sessions after vehicle or CNO.

| Claim | Outcome |
|---|---|
| SWR instantaneous frequency rises with PV+ suppression | Reproduced |
| SWR size falls with PV+ suppression | Reproduced |
| SWR detection and rest MUA do not change | Reproduced |
| FG coherence during running does not change | Reproduced |
| Theta coherence and frequency unchanged except DG frequency with PV+ suppression | Reproduced |
| CSD sources and sinks in CA1-sr rise with either suppression | Partially reproduced |
| SW amplitude rises with PV+ but not SST+ suppression | Partially reproduced |
| FG frequency rises with SST+ suppression | Partially reproduced |
| Theta modulation of FG falls with PV+ suppression | Partially reproduced |
| Vehicle differences between PV-Cre and SST-Cre in SG frequency and SG/FG ratio | Partially reproduced |
| The other 27 testable claims (SWR rate, chains, length, MUA during SWRs, SWR-coincident SG, CA3 SWRs, dentate spikes, run MUA, SG and FG power, coherence and comodulation, double suppression, empty vector, running speed, sex) | Not reproduced |
| Histology, slice recordings and fast ripples (three claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The data check found that the MUA spike times are offset from the LFP by a different amount in
each home cage session (median 122 ms, up to 1.5 s), that one session is deposited twice, that four
mice have only CNO sessions, and that cohort 3 sessions are labelled vehicle on days 1 to 3 and CNO
on days 4 to 6, where the paper alternates treatments. The checks made are in the notebook's data
check: counts of subjects, sessions and treatments, sampling rates, position ranges, session
lengths, the sites the labels name, duplicate recordings, and the clocks of MUA and position against
the LFP.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jones-2021-02.yaml`](../../attempts/jones-2021-02.yaml).

- `reproduce_jones_2021.ipynb`: the analysis. It takes about 30 minutes, most of it streaming the 98 GB
  of files with four processes.
- `interneurons.py`: loading a session and reducing it to SWRs, CA3 SWRs, dentate spikes, CSD,
  SWR-triggered SG power and coherence, rest SG power, run spectra, coherence, comodulation,
  instantaneous frequencies and MUA; and the paper's linear mixed models, fitted exactly from cell
  statistics.
- `interneurons_stats.py`: the feature tables, the two families of comparisons, and Holm-Bonferroni.
