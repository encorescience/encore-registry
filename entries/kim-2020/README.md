# Kim, Atencio & Schreiner (2020) from CRCNS ac-5

Tests the findings of [Kim et al. (2020)](https://doi.org/10.1038/s41467-020-14835-7) on
[CRCNS ac-5](https://doi.org/10.6080/K07H1GSS), which holds the paper's in vivo whole-cell
recordings from mouse A1: 66 current-clamp neurons with pure tones, 40 of them also with the
dynamic moving ripple (DMR), and 39 voltage-clamp DMR recordings (27 excitatory, 12 inhibitory)
from 31 neurons, with the paper's Matlab analysis code and the DMR envelope.

| Claims | Outcome |
|---|---|
| Cohort counts, resting potentials, tone PSP amplitude and kinetics, NDR distribution and its correlation with rest | Reproduced |
| Spike TRFs narrower than PSP TRFs | Partially reproduced |
| PSP histogram modality, STRF significance groups, PSP amplitude ranges | Not reproduced |
| Double peaks and harmonic ratios | Not reproduced |
| Bandwidths of single- and double-peaked STRFs, same BF across event types, STRF Q above TRF Q30 | Reproduced |
| No modulation difference between spikes and large PSPs; no correlation of PSP and spike nonlinearities | Reproduced |
| Single-band bandwidths | Partially reproduced |
| bTMF and bSMF higher for small PSPs, bSMF-bTMF correlation, CF-BF correlation, bandwidth relations, total bandwidth, STRF narrower than TRF, latency, event rate, FSI of spikes and small PSPs above large PSPs, nonlinearity thresholds and transitions, spike threshold and transition covary, FSI relationships | Not reproduced |
| Voltage clamp: broader inhibition, higher EPSC rates, EPSC and IPSC bTMFs above spikes, FSI of EPSCs and IPSCs | Reproduced |
| Voltage clamp: unimodal currents, matched E-I BFs | Partially reproduced |
| Voltage clamp: double peaks, bSMF, nonlinearity, latency | Not reproduced |
| Supplementary Figs. 2 and 3 (reliability, intensity) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most STRF outcomes rest on choices the paper leaves open: which events count as "very small",
how bands and bandwidths are told from chance pixels, and the baseline and selectivity of the
voltage-clamp events. The current-clamp STRF claims are graded on the 37 neurons both of the claims
file's readings of a significant STRF select (the paper has 30), with the code's analytic
significance (29), a cluster test (15) and the 37 without neurons of fewer than 10 spikes (35) as
variants. The claims on BF, bandwidth, latency and double peaks use only the neurons whose STRF
of the type measured has a subfield kept by the cluster test (for example 15 of the 37 for the BF
comparison). The verifier's second round found that the claims file's readings cannot tell a
significant STRF from an empty one, so that the 37 are in effect the neurons with at least one
spike. Without the neurons of fewer than 10 spikes (or 50, or 100), the FSI and spike nonlinearity
covariation claims fail and the claim that synaptic bTMFs exceed spike bTMFs meets its criterion,
in 1 of 9 combinations of reading and event set. The verifier agreed with these three changes in
a third round, and the table gives them; they rest on the minimum spike count, the attempt's own
stand-in for the paper's significant STRFs. The record,
with the reasons, the readings run and the questions for the paper's authors, is
[`attempts/kim-2020-01.yaml`](../../attempts/kim-2020-01.yaml).
