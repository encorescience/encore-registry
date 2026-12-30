# waschke-2021, Waschke et al. 2021

Three claims reproduced on the dataset, none partially, none not reproduced and
four blocked for missing data; the 30 claims that also use the authors' files
on OSF (`with_inputs`) are counted apart, with 19 reproduced, six partially and
five not reproduced. The link claims `link-osf-trials` and `link-osf-epochs`,
which the author added to show that those files describe the dataset's trials
and recordings, are left out of these counts and reproduced; the thresholds of
the second were written after its fit had been seen. Thirteen outcomes rest on
an assumption and two are marked seed sensitive. The first verification round
agreed with 35 of the 38 outcomes then recorded and differed on
`fig3b-attention-roi-interaction` and `fig4s4-backward-model-visual-only`,
which it gave as partially reproduced where the record had reproduced, and on
`fig4s1-erps-do-not-track-exponents`, which it gave as reproduced where the
record had not reproduced; the author kept all three. The second round agreed
with all 39, some with reservations, and nothing was proposed after it, so
there was no third round. It pins version 1.0.0. The paper, Waschke, Donoghue,
Fiedler, Smith, Garrett, Voytek and Obleser, "Modality-specific tracking of
attention and sensory statistics in the human electrophysiological spectral
exponent" (eLife, doi:10.7554/elife.70068), records EEG in 24 participants who
detect targets in auditory or visual noise, and reports that the EEG spectral
exponent rises under propofol and falls under ketamine, that it is lower under
visual than under auditory attention, most at occipital electrodes, that it
follows the spectral exponent of the sounds at central and of the visual
stimuli at occipital electrodes, and that this tracking goes with performance.
The claims were written from the full text, the two supplementary tables and
the authors' code, without the figure images. The four anaesthesia claims could
not be tested, as they use another dataset (Zenodo 806176) whose files are
under restricted access; all the others could. Round 1 found that the authors'
cleaned epochs, spectra and spectral fits are public on OSF and that the
notebook neither used nor mentioned them. The analysis had cleaned the
recordings with ICLabel, and its exponents correlated with the authors' at a
median of 0.44 over participants; started from their epochs it reaches 0.95,
and ten outcomes changed, eight of them to reproduced and two from not to
partially reproduced. The attention effect is now d = 1.45 at occipital and
0.54 at central electrodes, against 1.52 and 0.54 in the paper, and all four
auditory and all three visual tracking electrodes are significant, where with
ICLabel's cleaning or none no electrode is. `fig3a-attention-clusters` is not
reproduced (p = 0.073 and 0.202) but fragile, as both clusters pass with
voltage. `fig4b-auditory-attention-improves-tracking` is not reproduced at the
0.5 Hz resolution the Methods state (p = 0.125 and 0.119 in the two readings),
while the authors' own exponents, made at 0.25 Hz, give 0.026; the record says
that this outcome and the partial one of `fig4s2-parameterization-fit` (lowest
R2 0.837 against 0.84) are no evidence against the paper.
`fig4s1-erps-do-not-track-exponents` fails at p = 0.049 under the claim's seed
and would be reproduced under three of the five seeds. The two other failures
concern alpha power: it explains visual stimulus exponents better at 29 or 17
electrodes, not one, also in the authors' own fits (32 and 15), and its
attention effect correlates with that of the exponent at Pz, FT8 and P2, which
depends on small differences between fits and on the alpha range.
`fig5a-pls-latent-variable` is reproduced by the paper's test only (p = 0.027),
which rests on the assumption that each permuted solution is rotated to the
original one; without the rotation p is 0.21, and with it 82% of 400 data sets
with unrelated behaviour have p below 0.05, so the four claims on tracking and
performance carry almost no evidence either way. Round 2 found sentences the
outputs did not support, among them that two failures come from the EEG side,
and that the toolbox version read for the rotation refuses the setting in the
authors' script; in reply the sentences were corrected and a toolbox from a
co-author's group that accepts the setting was found, which rotates in the same
way, and no outcome changed. The toolbox itself was not run, as it needs
MATLAB. The author asked a reader no questions. The notebook took 36.5 minutes
at first and 3518 s at the end, close to the 60-minute limit. One development
run crashed on trials with an empty window, which was fixed, and one command
was started in the background against the instructions, stopped and run again
in the foreground.

The target and catch times in the events tables are wrong by up to 0.51 s
(critical): all 20731 events equal the experiment's own schedule, which is on
OSF, rounded to a whole second, and neither the sidecar nor the README says so.
The responses follow the schedule; measured from the events, response times of
hits have an SD of 0.308 s and 11.4% are below 150 ms, against 0.185 s and 0.8%
from the schedule, so any analysis locked to targets or of response times is
affected. The spectral exponent of each trial's auditory and visual noise, the
variable the experiment manipulates, is not in the dataset (major); the noise
level is only in numeric codes inside the .set files, the columns trial_type,
response_time and stim_file are empty in all tables, and the exponents, noise
and response times are on OSF. In 8 of 24 recordings electrodes 33 to 64 are
named only by their number (major); the authors' epochs list the labels, in the
same order in all 24 participants. The other findings on the data are minor.
Participant 1's events table holds every event twice, the eeg.json files state
an average reference that none of the 24 recordings has, there are no electrode
positions, and 23 of 24 participants have 1 to 10 more "Visual noise onset"
rows than trials. In the authors' code, the columns for attention and region
are swapped in the ANOVA table, so the printed F of 12.98 for attention is
close to the interaction, where the main effect on their own exponents is
29.90; the script and the deposited spectra have 0.25 Hz resolution where the
Methods state 0.5 Hz; trials without an alpha peak are filled with power on
another scale; the behavioural measures of the partial least squares differ
from the Methods; and a misspelled option leaves the minimum of three
neighbours in the cluster test without effect. In the paper, 5 ± 7 rejected
trials per participant are reported where the deposited list gives 10.0 ± 6.8,
no alpha peak is said to be found in 11.2% of trials where the deposited fits
give 22.9%, five participants per drug are given in one place and four in
another, and the printed intercept at Cz (1.743) and resting exponent effects
do not follow from the deposited exponents (1.443 at Cz). If the authors'
toolbox rotates as the two that were read do, the p of the latent variable and
its correlations are no evidence for a relation, and if they used the default
limits of the one that accepts their settings, the intervals called 95% are 90%
intervals, a finding added after round 2 and not verified. The questions put to
the paper's authors are which components were removed, as the cleaned epochs
keep only 10 to 27 of 63 dimensions, whether the reported results use 0.25 Hz,
whether the window ends at the first scheduled target or catch time of either
modality, which definition of behaviour, toolbox version and interval limits
Figure 5 uses, how a p-value was formed for models with equal numbers of
parameters, which settings the evoked potential test and the response functions
had, and which resting exponents entered the printed models.

The author's points on the protocol: the claims file marked the four
anaesthesia claims as data elsewhere where the protocol wants data that are not
public as `dataset` with `data_missing`, and the field was changed; the claims
file did not mark the claims that need OSF files, so `with_inputs` and the
dependence on the link claim were added; outside data may supply only what the
dataset lacks, which does not cover values the dataset has wrong and the
authors hold correctly, and the OSF target schedule was used with the dataset's
events as a variant; it does not cover evidence that the paper departs from its
Methods, which were kept as the main reading; the claim's own seed decides even
when the other four disagree, and the rule was applied and the case flagged;
and it is unclear whether using the authors' list of rejected trials makes a
claim `with_inputs`, so the accuracy and attention evoked potential claims were
left as `dataset` with the list given as a deviation.
