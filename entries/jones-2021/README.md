# Aery Jones et al. (2021) from dandiset 000165

Tests the findings of [Aery Jones et al. (2021)](https://doi.org/10.1016/j.celrep.2021.110159) that can
be tested on [DANDI:000165](https://dandiarchive.org/dandiset/000165/0.211118.1526), which holds the
1 kHz LFP, MUA spike times and position of 64 PV-Cre, SST-Cre and PV-Cre/SST-Cre mice in 571 home cage
and linear track sessions (572 files, one session deposited twice) after vehicle or CNO.

| Claim | Outcome |
|---|---|
| SWR chains fall with either suppression | Reproduced |
| SWR instantaneous frequency rises with PV+ suppression | Reproduced |
| CSD sources and sinks in CA1-sr rise with either suppression | Partially reproduced |
| SWR length rises with SST+ suppression | Partially reproduced |
| SW amplitude rises with PV+ but not SST+ suppression | Partially reproduced |
| SWR-coincident SG power rises with PV+ suppression | Partially reproduced |
| Vehicle differences between PV-Cre and SST-Cre in SG frequency and SG/FG ratio | Partially reproduced |
| The other 13 testable rest and vehicle claims (MUA during SWRs, SWR rate, size and long SWRs, detection and baseline SG unchanged, SWR coherence, SG-SW correlations, CA3 SWRs, dentate spikes, sex and SWR size) | Not reproduced |
| Run features, running speed, empty vector, double suppression and sex-stratified effects (19 claims) | Blocked: metadata insufficient (cohort 3 treatment order) |
| Histology, slice recordings and fast ripples (three claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The rest claims are judged on cohort 2, whose sessions alternate vehicle and CNO, as the paper
describes; cohort 3 is labelled vehicle on days 1 to 3 and CNO on days 4 to 6, its home cage CNO
sessions 16 to 18 days after the vehicle ones, so its treatment contrast is confounded with time,
and the claims that rest on it alone are blocked. Results on all mice are shown beside each claim,
and three variants of the cohort 2 analysis: without the seven mice whose session dates are out of
order, with sessions 1 to 6 only, and with SWRs taken over the whole session without position. Two
outcomes differ under a variant: fig4d is not reproduced without the seven mice, and the CSD claim
not reproduced with sessions 1 to 6 only.

The data check found that the MUA spike times are offset from the LFP by a different amount in
each home cage session (median 122 ms; 5 sessions at the 1.5 s limit of the search), that one session is deposited twice, that four
mice have only CNO sessions, that cohort 3 sessions follow a block order, and that seven cohort 2
mice have session dates out of order, three of them with a vehicle and a CNO session on the same date. The checks made are in the notebook's data check: counts of
subjects, sessions and treatments, sampling rates, LFP starting time and conversion, position ranges,
session lengths, the sites the labels name, duplicate recordings, treatment labels and dates per
session, the 16-site noise rule, and the clocks of MUA and position against the LFP.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jones-2021-02.yaml`](../../attempts/jones-2021-02.yaml).

- `reproduce_jones_2021.ipynb`: the analysis. It takes about an hour, most of it streaming the 98 GB
  of files with five processes.
- `interneurons.py`: loading a session and reducing it to SWRs, CA3 SWRs, dentate spikes, CSD,
  SWR-triggered SG power and coherence, rest SG power, run spectra, coherence, comodulation,
  instantaneous frequencies and MUA; and the paper's linear mixed models, fitted exactly from cell
  statistics.
- `interneurons_stats.py`: the feature tables, the two families of comparisons, and Holm-Bonferroni.
