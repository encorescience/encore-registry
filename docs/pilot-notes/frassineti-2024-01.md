# frassineti-2024, Frassineti et al. 2024

Eight claims reproduced on the dataset, four partially and 14 not reproduced;
none is blocked. 19 outcomes rest on an assumption, most of them that the 2019
version of the authors' model is adopted where readings disagree, or that heart
rate variability (HRV) power is smoothed over 60 s, MATLAB's default for a
10-min window. Both verification rounds agreed with all 26 outcomes and nothing
was proposed after the second, so there was no third round. It pins version
1.0.0. The paper, Frassineti, Catrambone, Lanata and Valenza (Network
Neuroscience 8(2), doi:10.1162/netn_a_00367), estimates the directional
interplay between EEG bands and the low-frequency (LF) and high-frequency (HF)
power of HRV in the 10 min before and after 38 focal seizures of 13 subjects,
and reports that it is lower after seizures, most widely from heart to brain and
from LF power. The claims were written from the version of record, the
supplement and the images of Figures 1 to 3. The code address in the paper
returns 404, so the model was ported from the same author's similarly named
repository, at a commit of 2019 (reading A) and one of 2025 (reading B). Every
claim could be tested, but on 40 seizures of the 13 subjects, as the paper does
not list its 38. No channel is significant for LF to delta, theta or alpha under
any named reading, where the paper has most of the 29. In reading A the
difference lies in the other direction, with brain-to-HF higher before seizures
at 29 channels for delta and theta, 25 for alpha and 24 for beta, and
heart-to-brain has 0 significant channels against 107 for brain-to-heart. With
the 2025 code brain-to-LF is higher after seizures instead, beta to LF at all 29
channels. `fig1-postictal-lower` therefore reproduces on the brain-to-HF pairs
alone and for the 2019 code only, `fig1-bth-lf-none` also holds for that code
only, and `fig1-bth-hf-central` is partial because the effect covers the whole
scalp. Theta to HF is higher in every preictal minute than in every postictal
one under both models. `fig1-right-lateralization` reproduces by a small margin
(51 against 45 channels) that the paper does not test, and
`fig3-hf-theta-recovery` is weak evidence, as there is no drop to recover from.
Far from seizures, the surrogate comparison finds nothing, and the window 1 h
before the first seizure differs from the postictal one in four pairs and from
the preictal one in none, though only two of the four are among the paper's six.
The way power is computed matters too: with 2 s EEG band power and HRV power
smoothed over 30 s or less, some LF-to-brain channels are higher before
seizures, at most 16 of 29 for a pair, and with power computed on the whole
recording and then cut, three more Figure 3 claims and `fig1-bth-hf-central`
would reproduce in full and `fig3-hf-theta-recovery` would be lost, but that
smoothing reaches across the seizure and mixes the two periods. Round 1 found
that the smoothing window decides several outcomes, that the two models often
give opposite answers, that the brain-to-HF effect might reflect EEG amplitude,
that the port dropped the first brain-to-heart value and that its lag window
might be half the intended length; in reply the slip and the window were
corrected, variants were added, and the effect was found to stay at all 29
channels with the EEG level removed, with no outcome changed. Round 2 found
sentences the outputs did not support, among them that the right-hemisphere
margin comes from EEG amplitude, which rested on a ceiling effect, and they were
corrected. The author asked a reader no questions. The author's session ran from
19:05 to 20:09 UTC, and the notebook ran in 308 s at its end; the full re-runs
took 12 minutes after round 1 and about 10 minutes after round 2. No clean run
failed, but MATLAB could not be run, so its exact behaviour is unconfirmed, and
the author displayed the entry metadata of another paper while checking an id
format, from which nothing was used.

The seizure list of PN14 gives the start of recording PN14-3 as 16.17.45, where
the EDF header has 19:17:45, which fits the listed end; with the listed start
the seizure would be sought 3 h too late in the file, at 17540 s in place of
6740 s (major). The other findings on the data are minor. The list of PN00 gives
the end of seizure 3 as 19.29.29, 61 min after its start and after the end of
the recording, and it was read as 18.29.29. In the six PN10 recordings ten
channels labelled as EEG carry one common signal (median correlation 0.95 to
1.00, against 0.04 to 0.23 among the other 19); the seizure list leaves them
out, but nothing in the EDF files marks them. 19 of 41 recordings are 20 s
longer than the listed times and the start of PN05-3 differs by 10 s, so seizure
times there may be off by up to 20 s; some listed file names are not those of
the files, and PN10 seizure 2 has two end times. Two EEG channels are flat in
PN09-2 (T3 and O1) and in PN09-3 (T3 and Pz), which the documentation does not
say. The ECG of PN03-1 gives no readable heartbeats in the 10 min after its
seizure. `subject_info.csv` lists 8 men and 6 women where the project page and
the paper give 9 and 5, and its recorded times sum to 128.4 h where the files
hold 141.0 h. All 41 EDF headers state a 50 Hz notch filter that the stored
signals do not show, and the ECG channels the lists call EKG 1 and EKG 2 are
labelled only 1 and 2. In the authors' 2019 code, the usage example assigns the
brain-to-LF and brain-to-HF outputs the wrong way round, and in the paper the
Results say that LF to delta decreases in Figure 3 where the Discussion speaks
of a constant increase. The questions put to the paper's authors are which
version of the model, power settings and value per window were used, and which
output each row of Figure 1 shows, as the brain-to-HF maps found here resemble
the paper's heart-to-brain LF maps in extent and smallest p value, which the
record calls an observation and not evidence of an error; how the cluster
correction was made; how shorter windows, the z-score of Figure 3 and the window
1 h before the first seizure were defined and the 28 and 25 events counted;
which three of the 41 eligible seizures were left out and why; and which maps
the sentences on the right hemisphere and the main functional direction
describe.

The author's points on the protocol: the claims file calls the Wigner-Ville
smoothing a standard choice though it can change outcomes, and the default was
kept with shorter windows run as variants; it does not say whether variants
beyond the named readings count when judging that the readings agree, and an
outcome that a smoothing variant changed was marked as assumed; it is unclear
whether `assumed` applies when the criterion names the reading to adopt, and it
was set; nor is it clear whether `seed_sensitive` applies when only a reading
that was not adopted depends on the seed, and it was left off; there is no rule
for excluding a unit with unusable signals, and a seizure was dropped when more
than half the beats in a window were artifacts, with the result shown with it
included; EDF files read by byte range cannot be checksummed, so only the 16
small files were checked; the wfdb instruction does not fit a dataset of EDF
recordings, and a small range reader was written; and it is unclear how to rate
a problem that the documentation covers but the files do not mark, as with the
PN10 channels, which was rated minor.
