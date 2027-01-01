# Braboszcz et al. (2017) from OpenNeuro ds003969

Tests the findings of [Braboszcz, Cahn, Levy, Fernandez & Delorme (2017)](https://doi.org/10.1371/journal.pone.0170647)
on [OPENNEURO:ds003969](https://openneuro.org/datasets/ds003969/versions/1.0.0), version 1.0.0: EEG of Himalayan Yoga
(HYT), Isha Shoonya (ISY) and Vipassana (VIP) meditators and controls (CTR) during meditation (MED), breath focus and
instructed mind wandering (IMW), with questionnaires.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| `zenodo-subject-link`: The 64 subjects named in the authors' Zenodo record are in the dataset, and the sub-xxx found for each of them holds the recording the authors analysed under that name. | Partially reproduced |  |
| `table1-age`: The four groups of 16 did not differ in age (means 45, 49, 40 and 47 years in CTR, HYT, ISY and VIP). | Reproduced |  |
| `table1-meditation-experience`: Vipassana and Himalayan yoga meditators had more lifetime hours of meditation than Isha Shoonya meditators (9201 and 15475 against 2625 hours on average), and did not ... | Reproduced |  |
| `table2-depth-ratings`: After the meditation block meditators rated their depth of meditation at 6.3 (HYT), 7.5 (ISY) and 6.0 (VIP) on the 10-point scale, against habitual ratings of 6.9, ... | Reproduced |  |
| `depth-not-different-from-habitual`: Within each meditator group the depth of meditation reached in the experiment did not differ significantly from the habitual depth, with a trend towards deeper ... | Reproduced |  |
| `habitual-depth-between-groups`: Isha Shoonya and Himalayan yoga meditators reported a deeper habitual state of meditation than Vipassana meditators, and did not differ from each other. | Reproduced |  |
| `experiment-depth-isha-over-vipassana`: After the meditation block the Isha Shoonya group reported deeper meditation than the Vipassana group, and no other pair of meditator groups differed. | Reproduced |  |
| `thought-density-lower-after-meditation`: All three meditator groups reported lower thought density after meditation than after mind wandering (HYT 4.5 against 6.6, ISY 4.3 against 7.2, VIP 4.1 against 6.0). | Reproduced |  |
| `thought-density-control-no-difference`: Controls' thought density did not differ significantly between the meditation and mind wandering periods (4.7 against 6.2). | Reproduced |  |
| `relaxation-higher-after-meditation`: Isha Shoonya and Vipassana meditators scored higher on the relaxation items after meditation than after mind wandering, while the Himalayan yoga and control groups ... | Reproduced |  |
| `relaxation-between-groups`: After meditation the Isha Shoonya and Vipassana groups scored higher on relaxation than the control and Himalayan yoga groups, and Isha Shoonya higher than Vipassana. | Partially reproduced | yes |
| `hindrance-within-groups`: Hindrance scores were lower after meditation than after mind wandering in the Vipassana and Isha Shoonya groups, higher in the Himalayan yoga group, and no different ... | Partially reproduced | yes |
| `himalayan-drowsiness-mind-wandering`: Himalayan yoga meditators scored higher on the drowsiness and mind-wandering items after meditation than after mind wandering, and after meditation scored higher on ... | Not reproduced | yes |
| `fig3-bands-differ-in-meditation`: During meditation the groups' EEG power differs in two frequency ranges between 2 and 110 Hz, gamma at 60 to 110 Hz and alpha at 7 to 11 Hz (shown at electrode Oz). | Reproduced | yes |
| `no-med-imw-difference-within-groups`: Within groups, EEG power did not differ significantly between the meditation and mind wandering periods. | Not reproduced | yes |
| `gamma-trait-anova-parieto-occipital`: With meditation and mind wandering combined, median 60-110 Hz power over parieto-occipital electrodes differs between the four groups. | Reproduced | yes |
| `gamma-trait-anova-frontal-none`: With the two conditions combined, median 60-110 Hz power over frontal electrodes does not differ between the groups. | Reproduced |  |
| `fig4a-gamma-trait-topography`: With the two conditions combined, each meditator group has higher 60-110 Hz power than controls over parieto-occipital electrodes. | Reproduced | yes |
| `fig4a-isha-central-frontal`: In the combined condition only the Isha Shoonya group also has higher 60-110 Hz power than controls over central and frontal electrodes. | Partially reproduced | yes |
| `fig4c-gamma-distribution`: In the combined condition the median gamma power of each meditator group is higher than the gamma power of most control subjects. | Reproduced |  |
| `gamma-mixed-anova-group`: In a group by condition (meditation, mind wandering) ANOVA, gamma power differs between groups over parieto-occipital electrodes but not over frontal electrodes. | Reproduced | yes |
| `gamma-mixed-anova-condition`: The condition (meditation or mind wandering) has only a marginal effect on gamma power over posterior electrodes, none over frontal electrodes, and does not interact ... | Reproduced |  |
| `fig4b-gamma-during-meditation`: During meditation alone, each meditator group has higher 60-110 Hz power than controls over frontal, midline and occipital electrodes. | Reproduced | yes |
| `gamma-imw-trend`: During mind wandering alone, each meditator group shows only a trend for higher gamma power than controls over occipital electrodes. | Partially reproduced | yes |
| `gamma-breath-focus-condition-effect`: Among meditators, gamma power differs between breath focus and the tradition's own meditation, with no effect of group and no interaction. | Reproduced |  |
| `gamma-lower-than-breath-focus-hyt-isy`: Himalayan yoga and Isha Shoonya meditators have lower 60-110 Hz power in meditation than in breath focus, over centro-occipital and fronto-central electrodes ... | Reproduced |  |
| `gamma-low-ratio-hyt-over-ctr`: The ratio of 60-110 Hz to 2-11 Hz power is higher in the Himalayan yoga group than in controls, both during meditation and during mind wandering. | Partially reproduced | yes |
| `gamma-low-ratio-no-other-difference`: The gamma to low-frequency power ratio does not differ from controls in the Isha Shoonya and Vipassana groups, nor between meditator groups. | Reproduced | yes |
| `gamma-low-ratio-no-state-effect`: The gamma to low-frequency power ratio does not differ between meditation and mind wandering in any group. | Reproduced |  |
| `fig5d-muscle-components-no-difference`: The activity of the temporal muscle independent components shows no group or condition effect. | Blocked |  |
| `muscle-components-no-gamma-correlation`: The activity of the temporal muscle components does not correlate with 60-110 Hz EEG power across the 24 subjects in the cluster. | Blocked |  |
| `fig5c-eye-components-no-group-difference`: The spectral power of the eye movement independent components does not differ between the four groups. | Reproduced |  |
| `eye-components-control-imw-higher`: In controls only, the eye movement components have higher power from 25 to 110 Hz during mind wandering than during meditation; Vipassana meditators show a trend at ... | Reproduced | yes |
| `fig5e-eye-components-correlate-with-gamma`: Among meditators, 60-110 Hz power in the eye components correlates positively with 60-110 Hz EEG power over parieto-occipital electrodes. | Reproduced |  |
| `fig5f-eye-components-not-with-experience`: 60-110 Hz power in the eye components does not correlate with meditation experience. | Reproduced |  |
| `fig4d-gamma-correlates-with-experience`: Across the three meditator groups, 60-110 Hz power over parieto-occipital electrodes in the combined condition correlates positively with the log of lifetime ... | Reproduced | yes |
| `gamma-experience-imw-only`: The correlation of parieto-occipital gamma power with meditation experience is also found in the mind wandering condition alone. | Partially reproduced |  |
| `gamma-experience-med-only-none`: In the meditation condition alone, gamma power does not correlate significantly with meditation experience. | Reproduced | yes |
| `alpha-mixed-anova`: 7-11 Hz power differs between groups, with no effect of condition and no interaction. | Reproduced | yes |
| `fig6a-vipassana-alpha-meditation`: During meditation the Vipassana group has higher 7-11 Hz power than the control, Isha Shoonya and Himalayan yoga groups, at all electrodes. | Partially reproduced |  |
| `fig6b-alpha-distribution`: During meditation all but three Vipassana meditators have higher median 7-11 Hz power than most of the participants in the other groups. | Reproduced |  |
| `vipassana-alpha-mind-wandering`: During mind wandering too the Vipassana group has higher 7-11 Hz power than each other group, mainly at frontal and fronto-central sites against controls, at frontal ... | Partially reproduced |  |
| `vipassana-alpha-no-state-effect`: In the Vipassana group alpha power does not differ between meditation and mind wandering. | Reproduced |  |
| `himalayan-lower-high-alpha`: Himalayan yoga meditators show a state-related decrease of 10-11 Hz power during meditation. | Reproduced | yes |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Higher 60-110 Hz power in the three meditator groups is reproduced. So is its correlation with lifetime hours of meditation (r 0.31, CI 0.04
to 0.53, against 0.33), but that result is fragile. It turns on two subjects, HYT7 and ISY6, being removed as outliers, which depends on small
choices in how the power is computed; without removing outliers r is 0.15. One choice is the treatment of 1 s epochs over 2 mV, which this
attempt leaves out elsewhere because one control recording saturates (sub-054 med2). For this claim no limit is applied to the meditators: the
paper states none, and the authors' power for one of them (VIP7) matches only without it. With the limit r is 0.14 and the claim would be
partially reproduced. The choice was made after both results were known, and a third round of verification agreed with it. The way the two
conditions are combined and the electrode set matter too. No other outcome changes when the limit is applied to sub-054 alone.

With the log taken after averaging over epochs, the main gamma results also depend on leaving out the seconds in which the amplifier
saturates in sub-054 med2; with the mean of the log they do not.

In single conditions the logarithm is taken after averaging, as in the paper's text, although the authors' deposited power fits the other
order better. With that order `no-med-imw-difference-within-groups` would be reproduced and `eye-components-control-imw-higher` partially
reproduced.

Two claims about temporal muscle components are blocked. The paper does not say which components it used, and the selections that fit its
counts equally well give different answers.

The paper does not name its 64 subjects and rejects electrodes, time spans and components by eye. Both are taken from the authors'
Zenodo record ([doi:10.5281/zenodo.57911](https://doi.org/10.5281/zenodo.57911)) and applied to the dataset's raw files. 63 of the 64 subjects are in the dataset.

Checks made on the dataset: sampling rates, durations and file sizes against the headers, units, block order, ages, duplicate recordings, and
the match of each raw file to the authors' recording. Problems found are in the notebook's "What was found about the dataset" and in the
attempt record, [`attempts/braboszcz-2017-01.yaml`](../../attempts/braboszcz-2017-01.yaml).

- `reproduce_braboszcz_2017.ipynb`: the analysis. It streams the authors' 6.3 GB archive and about 23 GB of raw EEG in memory.
- `medit.py`: reading the BDF files and questionnaire sheets, the authors' record, preprocessing, spectra, and the cluster permutation,
  ANOVA and skipped correlation tests. Other notebooks on this dataset can import it.
