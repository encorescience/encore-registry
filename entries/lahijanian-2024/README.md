# Lahijanian, Aghajan & Vahabi (2024) from OpenNeuro ds005048

Tests the findings of [Lahijanian et al. (2024)](https://doi.org/10.1038/s41598-024-63727-z) on
[OPENNEURO:ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1), snapshot 1.0.1: EEG of 35
elderly participants (33 in the paper) during trials of a 40 Hz sound. All 27 claims were tested:
18 reproduced, 7 in part, 2 not.

| Claim | Outcome |
|---|---|
| Power at 40 Hz rises significantly during the stimulus, where the spectrum averaged over participants, channels and trials has a peak at 40 Hz that shows the population's response (`fig1a-psd-peak-40hz`) | Reproduced |
| During the stimulus, entrainment is highest over frontal, parietal and occipital channels, with F3, Fz, F4, P3, Pz, P4, O1 and O2 showing the highest entrainment scores (`fig1b-topography`) | Reproduced |
| The entrainment response is weaker in temporal channels than in the frontal, parietal and occipital channels, although the stimulus is auditory (`discussion-temporal-lower`) | Reproduced |
| The entrainment score at Fz is significantly higher during the stimulus than at rest (`fig1c-es-fz-stimulus-vs-rest`) | Reproduced |
| Participants differ in how strongly they respond to the stimulus; not all show notable entrainment (`fig1c-es-variability`) | Reproduced* |
| At rest, the 40 Hz phase locking value is significantly higher among frontal-to-parietal (F2P) sites than among parietal (P2P) or frontal (F2F) sites (`fig2b-rest-f2p-highest`) | Reproduced |
| The 40 Hz phase locking value of F2P sites rises significantly from rest to stimulus (`fig2b-f2p-increase`) | Reproduced |
| The 40 Hz phase locking value of P2P sites rises significantly from rest to stimulus (`fig2b-p2p-increase`) | Not reproduced* |
| The 40 Hz phase locking value of F2F sites does not rise significantly from rest to stimulus (`fig2b-f2f-no-increase`) | Reproduced |
| The rise in 40 Hz phase locking from rest to stimulus is largest for F2P sites, followed by P2P and then F2F (`fig2c-order-of-enhancement`) | Reproduced* |
| Across 1 to 45 Hz, only the 40 Hz bin shows a stimulus-driven rise in phase locking (`fig2c-only-40hz`) | Partially reproduced* |
| Even at rest, F2P sites are more synchronised than F2F and P2P sites across all frequency bins (`fig2c-rest-f2p-all-bins`) | Reproduced |
| The phase locking spectrum peaks in the theta band for F2P sites and in the alpha band for P2P and F2F sites, in both stimulus and rest cycles (`fig2c-theta-alpha-peaks`) | Reproduced* |
| Across participants, the entrainment response correlates strongly with the rise in 40 Hz phase locking among F2P sites (r = 0.894) (`fig2d-er-f2p-correlation`) | Reproduced* |
| Across participants, the entrainment response correlates moderately with the rise in 40 Hz phase locking among P2P sites (r = 0.595) (`fig2d-er-p2p-correlation`) | Reproduced* |
| Across participants, the entrainment response does not correlate significantly with the change in 40 Hz phase locking among F2F sites (r = 0.247) (`fig2d-er-f2f-no-correlation`) | Reproduced |
| The sources with the strongest entrainment response are concentrated in the superior and inferior parietal lobes, precuneus, supramarginal, superior frontal and superior temporal regions, which overlap with the default mode network (`fig3-sources-overlap-dmn`) | Partially reproduced* |
| Most of the entrained sources lie in parietal regions when the left and right sides are taken together (`fig3-majority-parietal`) | Reproduced* |
| Over the session, the mean 40 Hz phase locking value in each stimulus trial exceeds that of the rest intervals for F2P and P2P sites (`fig4a-stimulus-above-rest-each-trial`) | Reproduced* |
| Phase locking at 40 Hz is higher among F2P sites than among F2F and P2P sites throughout the session (`fig4a-f2p-highest-throughout`) | Reproduced* |
| The effect of the stimulus on 40 Hz phase locking does not build up over successive trials (`fig4a-no-cumulative-effect`) | Reproduced* |
| After stimulus onset, phase locking rises gradually and reaches its maximum after about 5 s for F2P sites and about 4 s for P2P sites (`fig4b-onset-latency`) | Not reproduced* |
| After the stimulus ends, phase locking falls gradually, undershoots, and returns to its initial level after about 10 s for F2P sites and 5 s for P2P sites (`fig4b-offset-decay`) | Partially reproduced |
| Phase locking changes faster among P2P sites than among F2P sites when the stimulus starts or stops (`fig4b-p2p-faster`) | Partially reproduced* |
| The F2F sites show the most separation in 40 Hz phase locking between the AD group and the other two groups (MCI and Normal) (`fig4b-f2f-separates-ad`) | Partially reproduced* |
| The F2P and P2P sites show the most separation in 40 Hz phase locking between the MCI group and the other two groups (AD and Normal) (`fig4b-f2p-p2p-separate-mci`) | Partially reproduced* |
| Phase locking is lower in AD than in the Normal and MCI groups, and higher in MCI than in Normal, especially among F2P and P2P sites (`fig4b-group-order`) | Partially reproduced* |

\* rests on an assumption about a method the paper leaves open.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The rise of 40 Hz phase locking between frontal and parietal sites holds under every reading of the
method. The two claims not reproduced are failures under assumed settings, not plain failures. The rise
among parietal sites is significant under three of five filters on the deposited signals (p = 0.0017 with
the narrower passband, 0.057 with the one adopted) and under none after bad dipoles are removed. The onset
times come from noisy curves, and the claim on them holds in part with the narrower passband. The signals are
used as deposited, as the claims file says for recordings already preprocessed, although the paper's wording
favours rejecting bad dipoles first. With the adopted filter that rejection would change 7 of the 20 phase
locking outcomes, three from partial to not reproduced and four from reproduced to partial. The partial outcomes for the return after the stimulus and for the faster
parietal sites are close to what their criteria give by chance.

Checks made on the data: counts of participants, groups, trials and channels, ages, sampling rate,
average reference, event times against the `.set` files, duplicate recordings, and the clock of the
events against 40 Hz power (established for the group and for 19 of 35 recordings), the rank and ICA
reconstruction of every recording, its dipole pairs, and whether the main measures go with the ASR cutoff. The problems found
are in the attempt record, [`attempts/lahijanian-2024-01.yaml`](../../attempts/lahijanian-2024-01.yaml).

- `reproduce_lahijanian_2024.ipynb`: the analysis, about nine minutes.
- `gamma40.py`: reads the recordings, ICA and dipoles from the pinned snapshot, and computes the
  entrainment score, phase locking values, time courses and source density.
