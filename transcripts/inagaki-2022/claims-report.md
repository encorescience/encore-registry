I wrote `claims/inagaki-2022.yaml` with 56 claims. Every claim has a quote, and the quote checker reports 0 problems. Nothing is committed.

**Text read.** The accepted author manuscript (NIHMS1784450) from Europe PMC (PMC8990337). It includes the main text, STAR Methods, the key resources table and the legends of Figures 1–7 and S1–S8. I also read Table S1 from the supplement PDF. Nothing the claims rest on was missing.

**Code read.** The paper says it "does not report the original code". The dataset description links example code: github.com/hidehikoinagaki/InagakiAndChenEtAl2022, commit 52dc9da. It holds three MATLAB scripts that plot rasters and PSTHs from the NWB files, plus a session spreadsheet; there is no analysis code. From it the claims take:
- **Trial columns and stimulation codes:** 0 no stimulation, 1 Go cue omitted, 2 PPN/MRN stimulation, 3 PPN/MRN perturbation, 7 PT-lower silencing.
- **What the deposit should hold:** ALM recordings from Figures 2, 6 and 7, and midbrain recordings from Figures 5 and 7. The midbrain totals match the Methods exactly (102 sessions, 2808 units). The spreadsheet lists no thalamus, M1, auditory-task or whole-cell sessions.

**Counts.** 56 claims, all with a quote and a criterion. 19 have expected values and 13 have statistics (21 values in all). Three claims (Figure 5D–F) are `data: with_inputs`. They need DCN units from Gao 2018 (CRCNS, doi:10.6080/K0NS0S26) and SNr units from Guo 2017, for which the paper names no archive.

**Details left open, with the readings named.** Shared across claims (in the opening comment):
- Time resolution of traces: 1 ms or 2 ms bins.
- Counting window for the single-neuron Poisson latency test: a 5 ms causal boxcar or 1 ms bins.
- The period over which the 2 spikes/s exclusion is measured: the whole trial or the session.
- The session "significant selectivity" test: on the CD_delay projection, or at least one selective neuron.
- Significance level for tests whose p-values appear only in figures: 0.05.

Specific to single claims:
- What counts as a selectivity "switch" (177 cells): two sign rules.
- Figure 1D box extents: the mode windows or the whole delay.
- Figure 1F: averaging over time, which trials give the selectivity, and the Gram-Schmidt order.
- Figure 2E: the test window, and how 150 + 129 = 279 fits with 248 altered cells.
- Figure 2G: which silencing trials are used.
- Figure 3B: whether the thalamic neurons include Guo 2017's 611.
- Figure 5D: what "shorter than thalamus" compares.
- Figure 5E: what "p = 0.07" means.
- Figures 7B and 7C: lick and test windows.
- Figure 7E: the regressors.

**Gaps in the paper.** Where a claim needed a test the paper does not print, the criterion names the reading it uses and says it is not the paper's. This applies to S1H, S1J, S1L, 5G, 6C, S7C, S7K and S8G. The paper also contradicts itself in places; each claim names both versions:
- M1 latency: 20.6 ± 5.1 ms, p = 0.41 in the Results against 20.3 ± 4.9 ms, P = 0.402 in the Figure S3C legend.
- M1 units: 655 in the Methods against 674 in Figure S3C.
- Mice in the PT-lower silencing experiment: n = 3 in Figure S2D against n = 4 in Figure 2C.
- Mice with unilateral injection: 3 in the Results against 4 in Figure S6G.
- Figure 6E sessions: 21 in the paper against 23 marked in the code's spreadsheet.
- Excluded sessions: 34 of 129, yet the session-based panels still report n = 129.
- PPN/MRN perturbation start: 0.6 s after the Go cue in the code comment against 0.6 s before it in the Methods. The claims follow the Methods.

Whole-cell data (Figure S1E–F) come from Guo 2017 with no archive named. The anatomy and slice claims (Figure 4, S4) rest on data that the dataset description does not mention.
