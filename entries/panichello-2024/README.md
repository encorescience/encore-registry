# Panichello et al. (2024) from Dryad kkwh70sct

Tests the findings of [Panichello et al. (2024)](https://doi.org/10.1038/s41586-024-08139-9) on
[Dryad kkwh70sct](https://doi.org/10.5061/dryad.kkwh70sct), version 475316. It holds spike rasters of 8,225
prefrontal units from three monkeys in 25 sessions of a spatial working memory task. Of 44 claims,
20 are reproduced, 8 partially reproduced, 7 not reproduced and 9 blocked.

| Claim | Outcome |
|---|---|
| In 25 sessions the recordings gave 8,225 single and multi-units, a mean of 329 per session (`recording-yield`) | Reproduced |
| All three monkeys performed the MTS and MGS tasks well, and incorrect trials were rare (`fig1b-performance`) | Partially reproduced |
| On average 44% of the units in a session have cue-specific activity in the memory delay (`delay-selective-units`) | Reproduced |
| Units selective to several task components tend to lie closer together than units selective to only one (`edfig1-functional-class-distance`) | Blocked, data missing |
| Across sessions, the accuracy of decoding the cue location from its opposite is above chance throughout the memory delay (`fig2c-accuracy-across-sessions`) | Reproduced |
| In each session, mean decoding accuracy over the memory delay is above chance, ranging from 59 to 89% across sessions (`fig2c-accuracy-each-session`) | Reproduced |
| Decoding accuracy over the memory delay is similar across the eight cue locations, 67 to 74%, and above chance at each (`fig2d-accuracy-by-location`) | Reproduced |
| In each monkey, decoder confidence is related to reaction time on correct trials (`edfig2a-confidence-reaction-time`) | Blocked, data missing |
| On single trials decoder confidence does not persist through the memory delay; it lapses to chance, often several times, in every session (`fig3-confidence-lapses`) | Partially reproduced |
| Decoder confidence in the memory delay is not affected by microsaccades, including those directed to the cued location (`edfig4-microsaccades`) | Blocked, data missing |
| A mixture of two beta distributions describes delay confidence better than one beta distribution, in 19 of 25 sessions (`edfig5-two-state-model`) | Reproduced |
| The two components of the mixture have average modes of about 0.66 and 0.53 in confidence, the lower one near chance (`edfig5b-component-modes`) | Reproduced |
| The advantage of the two-state model holds with mixtures of Gaussians (`edfig5-gaussian-mixture`) | Reproduced |
| From the cue to the end of the delay a trial has a mean of 2.35 On states (median 2) and 3.74 Off states (median 4) (`fig4b-states-per-trial`) | Partially reproduced |
| On states last 192.4 ms on average (median 150) and Off states 146.1 ms (median 100) (`fig4c-state-durations`) | Not reproduced |
| Periods with confidence significantly below the null are rare, 0.11 per trial (`confidently-incorrect-rare`) | Partially reproduced |
| Trials in which the decoder is On at the go cue are more often correct than trials in which it is Off, in all three monkeys (`edfig2b-state-predicts-accuracy`) | Blocked, data missing |
| On states at the go cue go with faster reaction times than Off states in all three monkeys (`edfig2c-state-predicts-reaction-time`) | Blocked, data missing |
| Decoders trained on Off states do not decode held-out Off states above chance; only decoders trained and tested on On states do (`edfig6a-off-states-carry-no-code`) | Reproduced |
| The phase of the local field potential from 4 to 60 Hz does not predict On and Off states (`edfig6b-no-lfp-phase-relation`) | Blocked, data missing |
| Background noise in the recording does not differ between On and Off states (`edfig6c-background-noise`) | Blocked, data missing |
| Held-out units are tuned to the remembered location during On states and hardly at all during Off states, a significant interaction of cue location and state (`fig4d-tuning-by-state`) | Reproduced |
| Cue location explains 8.2% of firing rate variance during On states and 0.7% during Off states, about 12 times less (`fig4d-variance-explained`) | Not reproduced |
| During On states in the delay, held-out units fire above their spontaneous level, which averages 5.8 Hz before the cue (`fig4e-on-rates-above-baseline`) | Not reproduced |
| During Off states in the delay, firing rates do not differ from spontaneous levels (`fig4e-off-rates-at-baseline`) | Reproduced |
| Firing rates in the delay are lower during Off than On states (`fig4e-off-below-on`) | Not reproduced |
| The loss of spatial tuning from On to Off states is present in each of the three monkeys (`edfig7-tuning-each-monkey`) | Reproduced |
| Significant low-latency CCGs occur in 1.36% of neuronal pairs, from a mean of 52,314 pairs per session, 12,740 in all (`ccg-prevalence`) | Reproduced |
| The probability of a significant CCG falls with the distance between the two units (`ccg-distance`) | Blocked, data missing |
| In an example session the connectivity maps for the 0 and 180 degree cues differ more than shuffled data, z = 2.85 (`fig5d-example-session`) | Blocked, metadata insufficient |
| Over the whole memory delay, the ensembles of functionally connected units differ between remembered locations more than chance predicts (`fig5f-manhattan-delay`) | Reproduced |
| During On states alone, the ensembles do not differ between remembered locations significantly more than chance (`fig5f-manhattan-on`) | Reproduced |
| During Off states alone, when firing rates carry almost no cue information, the ensembles still differ between remembered locations more than chance (`fig5f-manhattan-off`) | Reproduced |
| In each monkey the ensembles are cue-specific over the whole delay and during Off states, and not significantly so during On states (`edfig7-manhattan-each-monkey`) | Partially reproduced |
| The geometric mean firing rate of pairs differs across the eight cue locations, but not among locations 1 to 4 or among 5 to 8 (`edfig9a-pair-firing-rates`) | Partially reproduced |
| With the comparison confined to cue locations matched in firing rate, the ensembles remain cue-specific over the whole delay and during Off states (`edfig9b-matched-delay-and-off`) | Reproduced |
| With firing rates matched, the ensembles are not significantly cue-specific during On states (`edfig9b-matched-on`) | Reproduced |
| Decoders trained on the cue-evoked response generalize across the whole memory delay, a stable memory code (`fig6b-cross-temporal-generalization`) | Reproduced |
| In demixed PCA of the delay, cue location explains 29.3% of population variance, time 9.3% and their interaction 4.5%, so the code is mostly stable (`edfig10a-dpca-variance`) | Not reproduced |
| In 21 of 25 sessions the leading dPCA component carries the cue in a time-invariant way; in the other 4 it is a cue-invariant ramp and the second component carries the cue (`edfig10bc-dpca-first-component`) | Reproduced |
| In the delay, 67% of units have a significant effect of cue location, 29% of time and 7.6% of their interaction (`edfig10d-single-unit-anova`) | Partially reproduced |
| For a given cue location, 1.47% of pairs respond preferentially to it in the evoked response and 1.4% have a significant CCG for it in the delay (`fig6c-proportions-of-pairs`) | Partially reproduced |
| Pairs that respond in the evoked period to a cue and have a significant CCG for the same cue in the delay are 2.5 times more frequent than independence predicts (`fig6d-joint-selectivity-connectivity`) | Not reproduced |
| Overall 55% of units have a cue-specific evoked response, 81% take part in a cue-specific functional connection and 10.4% take part in a pair that is both jointly selective and connected (`unit-participation`) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Many outcomes rest on assumptions about methods the paper leaves open, mainly the solver of the decoder, how
labels are shuffled for the On and Off states, and which pairs of units enter the cross-correlograms. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/panichello-2024-01.yaml`](../../attempts/panichello-2024-01.yaml).

The last printed digit of some results can differ between processors.

- `reproduce_decoding.ipynb`: performance, decoding, On and Off states, demixed PCA. About 37 minutes on four cores.
- `reproduce_split.ipynb`: tuning and firing rates of held-out units during On and Off states. About 57 minutes, and 66 in
  an earlier run.
- `reproduce_ensembles.ipynb`: functional connections and cue-specific ensembles, with a control for the time spent
  in a state. About 50 minutes, and 63 in an earlier run.
- `wmstates.py`: loading, the decoder, the state labels, the mixtures and the demixed PCA.
- `ensembles.py`: the jitter-corrected cross-correlograms and the Manhattan distance.
