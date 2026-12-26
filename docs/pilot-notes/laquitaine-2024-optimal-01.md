# laquitaine-2024-optimal, Laquitaine et al. 2024

Twenty-three claims reproduced on the dataset, five partially, three not
reproduced and 22 blocked, all 22 for missing data. Nine outcomes rest on an
assumption: the four response-locked peak timing claims, on the interval
searched for the peak; `figs7-theta-peak-dmpfc-before-stn`, on the windows the
Methods print; `fig2a-3a-response-locked`, on taking clusters from the
time-frequency map; and `fig4e-dmpfc-theta-model`,
`fig4f-dmpfc-theta-z-negative` and `fig4h-stn-theta-z-negative`, on the
normalization, link and group-level parameters of the neural models. The first
verification round agreed with 52 of the 53 outcomes and gave
`fig4e-dmpfc-theta-model` as partially reproduced where the record had not
reproduced; the author kept the outcome, as the reading closest to the Methods
fails the first part of the criterion under all five seeds. The second round
agreed with all 53, and nothing was proposed after it, so there was no third
round. It pins version 1, the only version. The paper, Laquitaine et al.,
"Optimal level of human intracranial theta activity for behavioral switching in
the subthalamo-medio-prefrontal circuit" (Nat Commun), records the subthalamic
nucleus (STN) of four OCD patients and the dorsomedial prefrontal cortex (dmPFC)
of three epileptic patients during a rule-switching task, with ten healthy
controls for behavior, and reports that theta and high-gamma power rise on
switches, that theta is higher and peaks later on failed switches, that hit rate
falls as theta rises, and that switch costs are a shift of the starting point of
a drift diffusion model that follows single-trial theta. The claims were written
from the version of record, its supplement and its peer review file; the code is
available only on request. The behavioral claims reproduce, often with the
printed values (switch cost 98.7 ms, t(6) = 9.14), as do the STN theta and the
dmPFC and STN high-gamma increases at rule onset and the higher theta on failed
switches in both regions. The paper shuffles trial labels, and the deposit has
only T-values, so the cluster tests flip the sign of whole contact-pairs.
`fig2a-dmpfc-theta-rule` then has no significant cluster (smallest corrected p
0.118 under the claim's seed), a result the record calls not firm: under a
simulated label-shuffle null one reading of four passes, at p = 0.032. The four
timing claims give the printed values almost exactly when the search ends with
the paper's own error against hit cluster, and fail over -1.5 to 1 s. No reading
gives a significantly earlier theta onset in the dmPFC than in the STN, and the
earlier peak holds only with some search windows. The starting point model has
the lowest DIC of the four one-parameter models in patients and controls, with z
0.223 on switch and 0.442 on non-switch trials. Of the neural models, high-gamma
beats theta in the dmPFC under the main reading, while the eight readings split
into four reproduced, two partial and two not; in the STN theta beats high-gamma
but both combined models are lower still. Theta coupling to high-gamma, the
relation of theta and high-gamma to hit rate, laterality, the mixed models,
pre-rule theta and the anterior insula are blocked. HDDM was not installed, and
its likelihood and default priors were rewritten with another sampler. Round 1
found that the cluster null, the peak interval, the split of the
`fig4e-dmpfc-theta-model` readings, two broadband clusters behind the
response-locked result and the mismatch with the deposited neural fits bore on
conclusions; in reply the simulated null and variants were added and the
dependences stated. Round 2 found that the record quoted drift diffusion numbers
from another run, as chains took another path on another processor; the sampler
was rewritten to avoid this and the models run again after the review, which
changed no outcome. It also found that the convergence statement was wrong again
and that `fig2c-dmpfc-theta-peak-timing` depends more on the interval than the
record said, and both were corrected. The notebook ran in 499 s at first, about
12.5 minutes after round 1 and about 9 minutes at the end. The author's download
of the supplement failed in the first run and again in the first revision, so
the criteria that rest on it were taken from the claims file, and early notebook
runs hit two code errors, both fixed.

The columns headed `nswe` in the eight files of theta and high-gamma time
courses, which read as non-switch error, hold incorrect switch trials
(critical): their response-locked peaks are 171.6 ± 51.2 ms (STN theta) and 90.0
± 39.6 ms (dmPFC high-gamma), the values the paper prints for incorrect switches
(172 ± 51 and 90 ± 40). The match is an inference from two of the files, and the
other six carry the same header. The deposit has no single-trial power by
contact-pair, no side of the response, no session labels, no beta power, no
pre-rule power and nothing from the anterior insula, which blocks the 22 claims
(major). The STN T maps hold 18 contact-pairs from 3 patients where the paper
has 24 from 4 (major). The dmPFC time courses do not match the dmPFC T maps:
only 1 of 14 theta and 1 of 9 high-gamma courses follow a map contact-pair with
r above 0.98, against 6 of 8 for STN high-gamma and 4 of 8 for STN theta, so the
maps may not be the data behind the paper's figures (major). The theta power in
the per-trial files is centred over all trials of a patient, not normalized per
patient and trial type as the Methods state, with an SD of 1.00 in the epileptic
patients and 0.76 to 0.97 in the OCD patients (major). The STN per-trial file
has 828 trials of ocd-3 where the behavior file has 957, and there is no README,
with columns such as BBG (a noise regressor) and presstemporL (the response time
limit) not defined (both minor). The deposited DIC values of the behavioral
models fit all 17 subjects better than the 7 patients the paper names (-4177
deposited for z, against a refit of -4092 with the 10 controls and -1814
without). The deposited neural fits have a negative drift rate (-4.07 in the
dmPFC and -7.72 in the STN) where a refit has 2.37 and 2.73. In the paper, the
difference of STN theta peaks is printed as -219 ± 39 ms where the printed means
give -248 ms, and t(6) = 8.09 is printed with p = 1.09e-4 where it has p =
1.91e-4. Six questions are put to the paper's authors: over what interval the
peaks were searched, how the theta onset of Figure S7 was found, which statistic
and domain the cluster test used, which settings the neural models had, which
subjects were in the model of Figures 4b and 4c, and how responses were coded in
the neural models. One question went to a reader in
`questions/laquitaine-2024-optimal.yaml`, whether the beta window of
`figs8a-dmpfc-beta-anticipation` is relative to the rule and not to the
response; the claim is blocked either way.

The author's points on the protocol: it blocks claims that depend on a blocked
one, while the claims file puts a deposited selection first, and the dependents
of `fig2b-dmpfc-responsive-counts` were tested on that selection; it does not
say when a substitute test is acceptable for a criterion whose data the deposit
only summarizes, and sign flips across contact-pairs replaced the trial
shuffling; it does not say whether a reading may be chosen because it matches
the printed numbers, which was done for the peak interval and disclosed;
`not_runnable` does not mention rewriting a method whose software cannot be
installed, and HDDM was judged not to install, without trying, and rewritten;
many criteria rest on a supplement that is not under `paper/`; no rule covers
using a column against its label, and the `nswe` columns were used as switch
errors with the identification in its own cell; and exploration comes before the
final choice of readings, so the main reading of the neural models was chosen
after exploratory fits, which the record says.
