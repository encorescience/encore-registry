# Hristova, Fasol et al. (2025) from dandiset 001888

Tests the findings of [Hristova, Fasol et al. (2025)](https://doi.org/10.1111/epi.18606) that can be
tested on [DANDI:001888](https://dandiarchive.org/dandiset/001888/0.261119.1736), which holds the
EEG and EMG recordings of 15 *Grin2b*+/- (Het) and 9 wild-type (WT) rats, with the lab's sleep
scores and spike-wave discharge (SWD) events for two days each. The western blots, development
measures, visual sleep scores and drug recordings are not in it.

| Claim | Outcome |
|---|---|
| Het have more SWDs, with no effect of hour (Figure 2B) | Partially reproduced |
| Het have more SWDs per day (2C) | Reproduced |
| SWDs last longer in Het (2C) | Reproduced |
| Het spend more time in SWDs (2C) | Reproduced |
| Het spend about 60 min per day in SWDs, WT under 1 (Discussion) | Reproduced |
| SWDs do not differ between light and dark (S5A) | Reproduced |
| SWDs do not differ between sexes (S8B) | Reproduced |
| The SWD spectrum has a 5 to 10 Hz peak and a harmonic (2D) | Reproduced |
| Het have more delta power during SWDs (2E) | Not reproduced |
| Het have less REM sleep across the day (3D) | Reproduced |
| Het have less REM sleep in total (3G) | Reproduced |
| Het have fewer REM bouts (3G) | Reproduced |
| REM bouts last longer in Het (3G) | Reproduced |
| Total NREM sleep does not differ (3H) | Reproduced |
| Het have fewer and longer NREM bouts (3H) | Reproduced |
| Het are awake for less time (3I) | Reproduced |
| Het have more and shorter wake bouts (3I) | Reproduced |
| REM spectra do not differ (4A) | Not reproduced |
| Het have more beta power in NREM sleep (4B) | Not reproduced |
| Het have less power in wake (4C) | Not reproduced |
| SWDs start in wake 94.8%, NREM 4.4%, REM 0.5% (5A) | Partially reproduced |
| Het have a larger share of SWDs in NREM sleep (5A) | Reproduced |
| All Het have SWDs at wake-NREM transitions, few WT do (5C) | Partially reproduced |
| 24.2% of SWDs of Het are at a transition (S5B) | Reproduced |
| SWD time correlates with less wake in Het (5F) | Reproduced |
| SWD time correlates with no other sleep measure (5D-F) | Partially reproduced |
| GluN2B and other proteins, development, agreement of the scorer, drugs (eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The four spectral outcomes, on Figures 2E and 4, rest on assumptions. The paper does not give the EEG channel, the band limits, a
readable form of its spectral-slope step, or the exact normalization. The main analysis follows the claims file. The notebook also
applies each criterion to 64 combinations of channel, slope step, baseline and scale, and no combination reproduces more
than two of the four claims. With the claims file's
baseline and no slope step, Figure 4C is reproduced on `M2_anterior_R` and on the channel the lab scored sleep from, which is the same electrode on 40 of
48 days. Over all 64 combinations it is reproduced in 3 of 32 on `M2_anterior_R` and in 7 of 32 on `S1_Tr_R`, the claims file's channel, all 7 with a slope step. `M2_anterior_R` is the channel in
the public analysis code of one of the paper's first authors ([melissafasol/GRIN2B](https://github.com/melissafasol/GRIN2B)), which the paper does not link.

GRIN2B-132 is used as a WT, as the files give it, where the claims file leaves it out of genotype comparisons. Without it Figure 2B would be reproduced, and no other outcome changes.

The SWD event times of GRIN2B-424 run on another clock than its EEG and are multiplied by 1.02396, after which no offset is left. With
the times as stored, Figure 2B would be reproduced, and REM bout duration and the NREM bouts would be partially reproduced.

The Figure S5B test covers the Het value only, as one WT has such SWDs, and it was not blind: the claims file's rule was corrected after an
earlier rule had failed on the data.

Checks made on the data: counts of animals by genotype and sex, sampling rate and units, start of the
days, coverage of the epochs, duration column of the events, the clocks of the sleep scores and of the
SWD events against the EEG, recordings deposited twice, the stored hourly counts and SWD flags against
the events, the lab's SWD detector rerun on six animals, lost samples on each channel used, and the ANOVA, Tukey and rank-sum
functions against other implementations.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hristova-2025-02.yaml`](../../attempts/hristova-2025-02.yaml).

- `reproduce_hristova_2025.ipynb`: the analysis. It takes about eight minutes, most of it streaming
  the EEG.
- `earlier_findings.ipynb`: written after the attempt, when it was compared with the earlier attempt on this
  dandiset. It checks that attempt's findings on this version, in under a minute.
- `grin2b.py`: loading the files, sleep and SWD measures, spectra, the statistical tests and the port
  of the lab's SWD detector. Other notebooks on this dandiset can import it.
