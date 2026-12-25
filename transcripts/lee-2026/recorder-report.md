I wrote both files and changed nothing else. Nothing is committed. The summary is 118 words in five sentences. The `catalystneuro` field for this dataset is empty, so the notes do not open with the conversion line.

**`docs/pilot-notes/lee-2026-01.md`**

# lee-2026, Lee et al. 2026

Twenty-four claims reproduced on the dataset and five partially, with none not
reproduced and none blocked. Five outcomes rest on an assumption:
`fig2a-gain-examples`, `fig2c-pii-lower-in-light` and `figs7ab-ripple-modulation`
on cuts the claims file reads into the words "often", "many" and "weak",
`figs5b-motor-similar` on a median correlation of 0.5 as the bar for "similar",
and `fig4a-distinct-coactive-subsets` on the groups drawn in the panel as the
measure of distinct subsets. Three more are seed sensitive. The first
verification round agreed with 28 of the 29 outcomes and gave `figs6c-three-way`
as partially reproduced, since three of its five seeds miss the tolerance; the
author kept reproduced, as the protocol judges a claim under its own seed. The
second round agreed with all 29, and nothing was proposed after it, so there was
no third round. It pins version 0.260829.0404. The paper, Lee, Adenekan, Gao,
Zhou, Hernandez, Yorita, Haque, Kay, Scanziani and Frank, "A cognitive
representation in primary visual cortex modulated by vision" (bioRxiv,
doi:10.64898/2026.08.29.748029), records V1 and CA1 in four rats on a W-maze in
light and darkness, and reports that V1 neurons in the dark encode progression
along a path in a form shared by paths with the same turn direction, that visual
stimuli modulate this tuning as a multiplicative gain, and that CA1 activity in
ripples predicts the V1 neurons that carry it. The claims were written from the
preprint and its supplement, and the paper's code (khl02007/v1ca1) was read for
method details but not run. All 29 claims could be tested; ripples were taken
from the deposited intervals and not detected again. The Figure 1 claims all
reproduce: the path-invariant model beats the motor model in 98.5% of 799 units,
allocentric place in 92.7% and distance in 94.8% of 800, and cross-path decoding
gives median errors of 0.052, 0.223 and 0.119. The location of tuning is kept in
light (median overlap 0.466 at zero shift). The multiplicative model is better
than the independent one for 74.2% of 766 neurons and than the additive one for
91.9%, as in the paper, but the median gains are 0.082 and 1.21 bits/spike
against 0.07 and 0.90, so both claims are partial; the medians follow a ridge and
a number of splines that cross-validation barely separates, and with the
authors' settings and the gain moved without the light offset delta, as their
code does, they are 0.065 and 0.849, within tolerance.
`figs6ab-consistent-across-animals` holds in 31 of 32 combinations, and in all 32
without delta. `figs4a-cross-path-worse-in-light` has the right direction in every
rat, but p is 0.006 in L19 against a bound of 1e-4, and at most 3e-5 in every rat
with the units active in light that the authors' deposited decoding uses.
`fig4e-dark-active-better-predicted` gives p = 0.017 against 0.01. CA1 predicts
54.4% of 992 V1 units. Several reproduced outcomes carry limits the record
states: the rule for Figure 4A cannot fail (it is met in 20 of 20 runs with no
relation between V1 and CA1) and is no evidence for distinct subsets, the motor
variables are similar in the shape of their profiles and not in size, and
`fig4e-dark-active-enriched` and `fig4f-predictable-more-path-invariant` depend
on counting 270 units never entered into the ripple model as not predictable,
with p of 0.28 and 0.10 among the modelled units. The first of these two was not
reproduced at first; the author asked a reader about the comparison group, and
the criterion was amended to follow the paper's code, with the p-values of both
groups known, which made it reproduced. Round 1 also led to a corrected unit
selection for Figure 2B (2213 profiles from 767 neurons, where the paper has 2212
from 766), the Methods' selection for Figure 1E, the control for Figure 4A and
the measured chance level of the Figure 4D test. Round 2 found sentences the
outputs did not support, among them a wrong statement on delta for
`figs6c-three-way`, which were corrected, had three outcomes marked as assumed,
and left two questions for a reader in `questions/lee-2026.yaml`, on the source of
the fig. S6B percentages and the turn labels of the Figure 2 legend; neither
would change an outcome. In the first full run notebook 1 stopped when the DANDI
API sent a reply that was not JSON; retries were added and the second run passed.
The four notebooks took 49 min in the author's final run and about 47 min after
round 1.

One V1 neuron of L14 is deposited as two units: units 0 and 144 share about 99%
of their spikes within 0.1 ms, 64.7% at the identical time, are listed on
different shanks, and no column of the units table marks the pair (critical).
Sixteen further pairs of units share more than 30% of the smaller unit's spikes
(4 in L12, 10 in L14, 2 in L15), up to 85%, among them units 131 and 142 of L12,
which share 80% and 72% (major). The session file of L12 does not say which run
epoch was in light, with swapped stimuli or in darkness, and the conditions were
taken from the claims file, which has them from the paper's code (major). Seven
epochs have recordings but no position, five of them run epochs, and one is the
first of L15's two dark epochs, so only its second can be analysed (major). The
dark epoch of L12 has video at 30 frames/s where the Methods give 15, and the run
epochs last 20 to 28.5 min where the paper gives 25; L19's dark epoch is noted as
affected by 60 Hz noise without naming channels, units or times, though the
sorted units show no clear sign of it; the settings stored with the ripple times
lack the frequency band, the least duration and the detector's version; and the
dandiset has no related resource for the paper (all minor). In the paper, the
Methods move the multiplicative gain with delta while the printed numbers match
the deposited scores without it, the light decoding of Figure S4A uses other units
than the Methods say, and Figure S6C counts neuron and path pairs where the text
speaks of neurons. The shuffle test of Figure 4D draws a new permutation in every
fold and calls 9.5% of V1 units predicted when their responses have no relation to
CA1; one permutation for all folds gives 4.2%, and 48.0% of units predicted in
place of 54.4%. The paper does not say that the comparison groups of Figures 4E
and 4F include the 270 untested units, its mean of 316.5 V1 units per rat does not
fit its total of 1262, which gives 315.5, and the legend of Figure 2A swaps the
left-turn and right-turn pairs. Five questions are put to the paper's authors:
the denominator of the Figure S1C fractions, whether the dependence of the Figure
3C medians on nearly tied settings was examined, what measure supports similar
motor variables, what supports distinct subsets in Figure 4A, and what counts or
measures stand behind "often", "many" and "weak".

The author's points on the protocol: it gives no seed rule when several claims
use one fit, and the first claim's seeds were used; it does not say where the
summary goes when an entry has several notebooks, and the full table was put in
the last one; the severity table covers only a unit deposited as two and not
units that partly overlap; no finding kind fits files that differ from the
paper's stated rates, and `other`, about the data, was used; some criteria leave
gaps between outcomes, such as one number fitting and the other not, and their
wording was followed and explained in the notes; the use of the authors'
deposited results is not covered, and they served only as cross-checks; it is
unclear whether `assumed` applies when the claims file makes the assumption, and
it was set; and any edit to the entry forces every notebook to run again, even
after a failure in one.

**`summaries/lee-2026-01.md`**

Most of the paper's main findings held up in this data, some with limits. In darkness, V1 neurons encoded progress along a path in a form shared by same-turn paths, which predicted their firing better than motor variables alone, place or distance. Light kept the location of this tuning, and a multiplicative gain model predicted most neurons best, but the size of its advantage did not match, as it depends on nearly tied model settings. Hippocampal CA1 activity during ripples predicted 54% of tested V1 neurons, though their link to dark-active, path-invariant neurons was not shown among tested neurons alone. The match on distinct V1 subsets for single CA1 neurons is no evidence, because the test cannot fail.
