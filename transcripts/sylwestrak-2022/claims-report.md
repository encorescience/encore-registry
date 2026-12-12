I wrote `claims/sylwestrak-2022.yaml`. The quote checker reports 35 claims, 35 quotes, 34 statistical values and 0 problems. Nothing is committed.

**Text read.** The open-access author manuscript from Europe PMC (PMC10387374): main text, STAR Methods, the main figure legends, and the legends of Figures S1 to S7 from the supplement PDF. Table S1 (Figure 2's multiple comparisons) is a PDF no tool here could read, and no claim rests on it. I opened no figure pages.

**Code read.**
- **Electrophysiology:** `youngju-jo/YJ_neuropixels` at commit 4c74ea3. It fixes the unit quality limits, the optotagging thresholds (SALT p < 0.01 and spike probability > 0.2 within 15 ms), the trial types, the z-scoring, the trial window for ramping (last 70 rewarded trials), the bootstrap and the recovery-time method. It also lists the three recording cohorts: 18 MHb-targeted, 10 septum and 4 perturbation sessions from 12 mice. That fits the archive's 12 subjects and 32 assets.
- **Photometry:** `SylwestrakLab/HbRewardCellTypes` at commit a4e5ad1. It holds the figure code and the processed photometry data for Figures 2 to 4, so those claims are marked `data: elsewhere` and point to this repository. The STARmap claim points to the NeMO archive.
- **Modeling:** `google-research/computation-thru-dynamics` at commit 94b47af. It only has generic LFADS and fixed-point code; nothing specific to this paper.

**Counts.** 35 claims, all with quotes and none inferred. 17 record statistics, 27 have criteria, and 13 use data outside DANDI. The 10 claims on the electrophysiology data are recording yields (two), ramping in Tac1 MHb and its absence in Tac1 LHb, ramping fractions by region, perturbation recovery, integration on rewarded trials and its absence on unrewarded and perturbation trials, and baseline ramping during perturbation sessions.

**Details the paper leaves open, with the readings named in the claims:**
- **Ramping trial window and units:** the code's last 70 rewarded trials with z-scored rates are used. All rewarded trials and rates in spikes/s are shown as variants.
- **Which neurons the counts cover:** for "6099 Hb neurons", either all units passing quality control or only MHb and LHb units. Likewise for the 2181 septal neurons (all units, or MSC, TRS and LSX only) and the 1,078 neurons of Figure 7H (MHb units, or all units).
- **Direction of the Figure 7H test:** the Methods say "larger or smaller than zero", so both one-sided fractions are computed for the claims of absence.
- **"Greatly outnumbered" (Fig 5O):** either more ramping-up than ramping-down units, or at least twice as many. The ratio of two is my own choice.
- **"Substantial fraction" with seconds-long recovery (Fig 7G):** at least 10% or at least 25% of modulated units with recovery of 1 s or more. Both thresholds are my own.
- **Time constants in Figure S2G/H:** either exponential fits, or the times to 63% of the peak and back down to 37% of it.
- **Trial-history test in Figure S4:** the test is not named, so either a t test or a rank-sum test on trials.
- **Figure 4C TH window:** the legend's window after reward port entry is followed, and the code's 1 s before entry is a variant.
- **Thresholds I set where the paper reports no test:** the animal counts for Figures 3K and 4J, the bootstrap margin for Figure 7I, and the absence of a definition for "near zero" in Figure 7J. Each is named as my choice in its criterion.

**Missing from the paper.** The imaging criterion for "task modulated" (the ~40% and ~25%) is not given. The claim applies the electrophysiology criterion, the only one the paper states. Separately, two links give the NeMO STARmap identifier differently (9ACQ8G1 and dat-9ACQ8G2); both are recorded. The imaging, in situ, behavioral optogenetics and Figure 7K photometry data are not deposited anywhere the paper names.
