# Waschke et al. (2021) from OpenNeuro ds004010

Tests the findings of [Waschke et al. (2021)](https://doi.org/10.7554/elife.70068) on
[OPENNEURO:ds004010](https://openneuro.org/datasets/ds004010/versions/1.0.0), snapshot 1.0.0: 64-channel EEG of 24
participants who attended to auditory or visual noise. The stimulus exponents, the schedule of target times and the
response times are not in the dataset; they come from the authors' files on OSF (project xchkq,
version 1 of each file), as do the cleaned epochs, spectra and spectral fits (components 6qbgu, udg4p and jea95).

| Claim | Outcome |
|---|---|
| `link-osf-trials`: The authors' stimulus and behaviour files on OSF describe the same trials of the same participants as the dataset's recordings. | Reproduced |
| `link-osf-epochs`: The authors' cleaned EEG epochs on OSF are the dataset's recordings after a fixed spatial filter per participant. | Reproduced |
| `fig1b-propofol-increases-exponent`: Propofol anaesthesia raises the EEG spectral exponent (steeper spectrum) at five central electrodes relative to quiet wakefulness, in every participant. | Blocked, data missing |
| `fig1b-ketamine-decreases-exponent`: Ketamine anaesthesia lowers the EEG spectral exponent (flatter spectrum) at five central electrodes relative to quiet wakefulness, in every participant. | Blocked, data missing |
| `fig1a-anaesthesia-oscillatory-power`: Propofol raises EEG power overall, most in the alpha-beta range, while ketamine lowers the frequency of alpha oscillations and suppresses beta power. | Blocked, data missing |
| `fig1s2-anaesthesia-topography`: The propofol increase of the exponent is present across the whole scalp; the ketamine decrease is widespread and largest at frontal and central electrodes. | Blocked, data missing |
| `fig2c-visual-more-accurate`: Participants detect targets more accurately in visual than in auditory attention trials (73% against 70% correct). | Reproduced |
| `fig3b-attention-main-effect`: EEG spectral exponents, controlled for alpha power and other covariates, depend on attentional focus across the central and occipital regions, being lower under visual than under auditory attention. | Reproduced |
| `fig3b-attention-roi-interaction`: The effect of attentional focus on the EEG spectral exponent differs between regions, with a stronger decrease under visual attention at occipital than at central electrodes. | Reproduced |
| `fig3b-occipital-flattening`: At occipital electrodes EEG spectral exponents are lower (spectra flatter) under visual than under auditory attention. | Reproduced |
| `fig3b-central-weaker-flattening`: At central electrodes EEG spectral exponents are also lower under visual than under auditory attention, but to a much smaller extent than at occipital electrodes. | Reproduced |
| `fig3a-attention-clusters`: The auditory minus visual attention difference in EEG spectral exponents, z-scored within participants, forms a central negative cluster and an occipital positive cluster. | Not reproduced |
| `fig4a-auditory-tracking-electrodes`: Trial by trial, EEG spectral exponents rise with the auditory stimulus AM exponent at a set of four central electrodes. | Reproduced |
| `fig4a-visual-tracking-electrodes`: Trial by trial, EEG spectral exponents rise with the visual stimulus AM exponent at a set of three occipital electrodes. | Reproduced |
| `supp1-cz-tracking-model`: In the tracking model at electrode Cz, the auditory stimulus exponent has a positive effect on the EEG exponent (estimate 0.012), attention has a negative one (-0.013), and the visual stimulus exponent has no significant one (-0.001). | Reproduced |
| `supp2-oz-tracking-model`: In the tracking model at electrode Oz, the visual stimulus exponent has a positive effect on the EEG exponent (estimate 0.013), attention has a negative one (-0.040), and the auditory stimulus exponent has no significant one (0.006). | Reproduced |
| `fig4a-single-subject-auditory-tracking`: Single-subject estimates of auditory stimulus tracking, averaged over the central tracking electrodes, are positive across participants. | Reproduced |
| `fig4a-single-subject-visual-tracking`: Single-subject estimates of visual stimulus tracking, averaged over the occipital tracking electrodes, are positive across participants. | Reproduced |
| `fig4s2-parameterization-fit`: Single-trial spectral parameterization fits the EEG spectra well, with a mean R2 above 0.84 at every electrode. | Partially reproduced |
| `fig4b-interaction-topographies`: The interaction of attention with stimulus tracking is positive (better tracking of the attended modality) over central electrodes for auditory and over occipital electrodes for visual stimuli. | Reproduced |
| `fig4b-auditory-attention-improves-tracking`: Auditory stimulus tracking at the central tracking electrodes is stronger when attention is on the auditory than on the visual modality. | Not reproduced |
| `fig4b-visual-attention-no-improvement`: Visual stimulus tracking at the occipital tracking electrodes is not significantly stronger under visual than under auditory attention, though the difference has that direction. | Reproduced |
| `fig4s7-tracking-controlled-for-performance`: The central auditory and occipital visual tracking of stimulus exponents remain when single-trial accuracy and its interactions with the stimulus exponents are added to the model. | Reproduced |
| `methods-am-exponents-uncorrelated`: The AM spectral exponents of the auditory and visual stimuli are uncorrelated across trials. | Reproduced |
| `fig4s1-erps-do-not-track-exponents`: Event-related potentials after noise onset do not track the spectral exponent of auditory or visual stimuli. | Not reproduced |
| `fig4s6-exponent-models-fit-better`: Models of single-trial stimulus exponents fit better with EEG spectral exponents than with low-frequency power (both modalities) or with alpha power (auditory stimuli) as the predictor. | Partially reproduced |
| `fig4s6-alpha-visual-one-electrode`: Alpha power explains visual stimulus exponents significantly better than EEG spectral exponents at one parietal electrode only, outside the visual tracking cluster. | Not reproduced |
| `fig5a-pls-latent-variable`: Across participants, auditory and visual stimulus tracking relate to behavioural performance through one significant latent variable with a fronto-central topography. | Reproduced |
| `fig5b-latent-correlations`: At the latent level, stronger auditory tracking (rho = 0.49) and stronger visual tracking (rho = 0.43) go with latent performance across participants. | Partially reproduced |
| `fig5a-auditory-tracking-and-performance`: Participants with stronger auditory stimulus tracking respond faster in auditory trials but slower and less accurately in visual trials. | Partially reproduced |
| `fig5a-visual-tracking-and-performance`: Participants with stronger visual stimulus tracking respond faster and more accurately in visual trials, with no significant relation to auditory performance. | Partially reproduced |
| `fig3s1-visual-attention-oz-erp`: Visual attention increases the early noise-onset ERP at electrode Oz, about 80 to 150 ms after onset. | Reproduced |
| `fig3s1-no-attention-effect-cz-erp`: The noise-onset ERP at electrode Cz does not differ between auditory and visual attention. | Reproduced |
| `alpha-attention-main-effect`: Single-trial alpha power, controlled for EEG spectral exponents, is higher under auditory than under visual attention across the central and occipital regions. | Reproduced |
| `alpha-attention-roi-interaction`: The rise of alpha power from visual to auditory attention is stronger over occipital than over central areas. | Reproduced |
| `alpha-and-exponent-attention-effects-uncorrelated`: The attention effects on alpha power and on EEG spectral exponents are not correlated across participants at any electrode. | Not reproduced |
| `fig4s3-trf-shapes`: Auditory temporal response functions are unreliable, with a single peak at a lag of 200 ms, whereas visual response functions are stable. | Partially reproduced |
| `fig4s4-backward-model-visual-only`: Backward models reconstruct the visual stimulus significantly from the EEG, but not the auditory stimulus. | Reproduced |
| `fig4s5-canonical-trf-predicts-exponents`: EEG predicted from the stimuli through one canonical (grand average visual) response function has spectral exponents that rise with the stimulus exponents, for auditory (beta = 0.37) and visual (beta = 0.59) stimuli. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The analysis starts from the authors' cleaned epochs, as the paper chose artifact components by eye and lists none. The
spectra end at the first scheduled target time of either modality and come from the current density; the authors' deposited
spectra confirm both. The resolution is the Methods' 0.5 Hz; with the 0.25 Hz of the authors' files two outcomes differ
(`fig4s2-parameterization-fit`, `fig4b-auditory-attention-improves-tracking`). The authors' own fits point to 0.25 Hz for the
reported results, so these two outcomes are no evidence against the paper. The claims on exponents, alpha power and
low-frequency power are shown under variants of these choices, most of them also with the authors' own exponents and with
ICLabel's cleaning of the dataset's recordings. The evoked potentials have ICLabel's cleaning and current density as
variants, and the response functions other signals, ridge parameters and lags; for neither did the authors deposit results.

The permutation test of the partial least squares follows the source of a toolbox, as the paper does not describe it. It rotates
each permuted solution to the original one, and then gives p below 0.05 in 82% of data sets with unrelated behaviour (4% without
the rotation). LNDG/PLS_rank is the one toolbox found that accepts the authors' settings, and its steps come close to the printed
values on their own exponents; which version they ran is not recorded. The four claims on tracking and behaviour carry almost no
evidence either way.

Checks made on the data: the authors' epochs and spectra against the recordings; both clocks, attended modality, outcomes and noise levels of every trial against the OSF files; the
target times against the responses; the order of the electrodes in the eight recordings that do not name them all; the
reference; the deposited exponents against exponents recomputed from the noise; the compiled spectral fit against fooof; the
mixed model against statsmodels; the permutation test of the partial least squares on unrelated behaviour.

- `reproduce_waschke_2021.ipynb`: the analysis. Most of its time goes into streaming the recordings and epochs.
- `mavis.py`: loading, preprocessing and single-trial spectra, with the origin of every parameter.
- `fastfooof.py`: a compiled version of the fooof fit.
- `model.py`, `stats.py`: the regressions, mixed models, cluster test and partial least squares.
- `evoked.py`: stimulus envelopes, evoked potentials and response functions.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/waschke-2021-01.yaml`](../../attempts/waschke-2021-01.yaml).
