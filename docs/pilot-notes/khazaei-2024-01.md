# khazaei-2024, Khazaei et al. 2024

Eight claims reproduced on the dataset, four partially and two not reproduced;
none is blocked. All 14 outcomes rest on an assumption, as each depends on
a choice the paper leaves open, and no single reading supports all the
reproduced ones. Both verification rounds agreed with all 14 outcomes,
and nothing was proposed after the second, so there was no third round. It
pins version 1.0.0. The paper, Khazaei, Parshi, Alam, Amin and Faghih, "A
multimodal dataset for investigating working memory in presence of music:
a pilot study" (Frontiers in Neuroscience, doi:10.3389/fnins.2024.1406814),
records five analysed participants doing 1-back and 3-back tasks with their
own calming music in one session and exciting music in the next, decodes
an arousal index (HAI) from skin conductance and a performance index (HPI)
from responses and reaction times, and reports that HAI differs between the
music sessions in every participant, that HPI is higher in 1-back than in
3-back trials and, in 3-back trials, higher with exciting music, and that
the correlation of HbO with performance is highest in 3-back blocks. The
claims were written from the version of record and the supplement's text,
without the figures; the paper links no code. Every claim could be tested.
HAI differs between the sessions in all 10 tests with impulses from skin
conductance response peaks and the median over the whole experiment, in
9 of 10 with a sparse deconvolution, and in 4 or 5 of 10 with the median
within each session; it is lower with exciting music for participants 4
and 5, as the paper says, but under the reproducing reading for participant
1 too. The absence of a load effect on HAI in the calming session is not
reproduced, with three participants below 0.01 under both impulse readings,
though not the same three, and the effect in participants 3 and 4 only
in the exciting session is partial, at best 4 of 5 participants fitting.
HPI is higher in 1-back trials in all 10 tests under all four readings
(p 1.1e-34 to 4.3e-06), but part of the difference is built in, as the
first trials of a block have no possible answer and count as wrong; with
them left out 9 of 10 tests hold. In 3-back trials HPI is higher with
exciting music for all five participants but significantly so for three,
and for all five when the trials are scored by the letters shown or the
first trials are left out, scorings the claims file does not name. The
exception the paper makes for participant 2 is not found, as their HPI
is higher with exciting music too (+0.12), which the criterion does not
test. `hbo-performance-highest-3back` is reproduced but fragile: with one
decoder per session all five largest correlations are in 3-back blocks and
four at the paper's region and session, against none of five there with the
first trials left out. `hbt-energy-peak-exciting` is partial with 3 of 4
participants, as participant 2's peak is the first sample of the calming
session, and starting the window at the first letter, 5 s later, would
meet the full criterion with the centred average. The 3-back minimum of
performance is at trial 2, not trial 3. `performance-drop-earlier-calming` is
not reproduced, which is weak evidence against the paper, since the paper's
own printed curves fail the measure set in the claims file. Successive
trials are strongly correlated, so the p-values overstate the evidence.
Round 1 found that Figures S1 to S5 show the same performance curve for all
five participants, that the HbT result depends on the window edge, that the
first deconvolution was not the method of the cited work and that the effect
of missed responses was not shown; in reply the deconvolution was replaced,
a mean curve and other windows were run as variants, and the author found
the scoring problems in the answer key, which the verifier had not. Round 2
found sentences the outputs did not support, among them a range of p-values
and the number of the miscoded block, which were corrected, that the support
for the participant mapping was partly circular and that the mean curve is
not the printed one; the printed curve was then read from the figures, and
with it 4 of 5 largest correlations are in 3-back blocks and 4 match the
paper's region and session, which would be partial. Four questions went to
a reader in `questions/khazaei-2024.yaml`, on the shared curve and on the
criteria of `performance-trial-trends`, `performance-drop-earlier-calming`
and `hpi-elevated-exciting-except-p2`. The author's session ran from 22:52
to about 01:02 UTC, and the notebook took 30.5 min in its final run, mostly
streaming, with peak memory 0.42 GB, and about 27 minutes after round 2.
One read timed out during development and was fixed by reading in chunks;
nothing failed in the final run.

The deoxygenated haemoglobin files (`fNIRS_data/dohb`) are byte-identical
to the oxygenated ones (`fNIRS_data/ohb`) for all five subjects, so the
dataset has no valid HbR file and an analysis of them as HbR analyses HbO
(critical); HbR should be recoverable as `tothb` minus `ohb`, if `tothb`
is the sum of the two. `Correct_Response` contradicts the letters shown
in 26 trials of every subject's behaviour file, the same trials for all
five, with the normal codes 3 and 4, so nothing in the key shows them, and
the responses follow the letters in 21 to 24 of these trials per subject
(critical). This finding was split from the next one in reply to round 2,
which held that the 26 keys were closer to critical than major, and has not
been reviewed in its new form. The key is also wrong for the whole eighth
and last 3-back block of the exciting session, which is coded 1 and 2 and
marks the 1-back repeats, so all 22 trials count as wrong (major). Nothing
maps subjects 3, 4, 6, 8 and 11 to the paper's participants 1 to 5 (major);
ascending order was assumed, and with the paper's printed curve it fits the
printed correlations better than any of the 119 other assignments. The other
findings on the data are minor. The first trial of each 1-back block and the
first three of each 3-back block have no letter to compare with, yet the
files give them a correct response and a reaction time of 0 without saying
so. The fNIRS files are sampled at 7.6294 Hz, as the readme says, where the
paper gives 7.81 Hz, and targets are about 23% of trials where the Methods
say 30%. The timing files of subjects 6 and 8 are named 6F and 8F where
the data files have 6M and 8M, and the fNIRS trigger file of subject 3 has
three extra columns that repeat others. The response codes, the reference
point of the reaction times and the unit of the skin conductance are not
described, and the readmes call the CSV trigger files Excel files. In the
paper, the Methods name a two-sided sign test and the captions of Tables
1 and 2 a signrank test, and the printed p-values match the sign test; the
text does not say that one performance curve was used for all participants
in Figures S1 to S5. Eight questions are put to the paper's authors: how the
arousal events were taken from skin conductance, whether the medians span
the experiment or a session, whether the performance decoder ran over both
sessions and how missed responses were handled, what ended the EM, how the
performance epochs were matched to HbO and what the energy and envelope of
Figure 8 are, which subject is which participant, whether the first trials
counted as wrong and the miscoded key was corrected, and how the shared
performance curve was made.

The author's points on the protocol: PhysioNet serves this project itself
at about 0.25 MB/s, so reading a whole file times out after 5 minutes and
the helper reads in 4 MB range requests; the criteria say "reproduced under
one reading" while the protocol says to adopt the best-supported reading,
and the criteria were applied as written with every outcome flagged as
assumed; the claims file calls leaving out missed responses a variant and
not a reading, so it was shown but decided no outcome; nothing covers a
missing map from subjects to participants, or using a result to support
one; that the signals share the trial clock could not be shown from the
signals, only that the clock is consistent with the triggers; about 330 MB
of files were cached during development, while the notebook streams every
file; the run stamp hashes every file in the entry, the README included,
so writing it after a run forced a second full run of about 31 minutes;
and rating the copied `dohb` files critical is a judgement, made on the
protocol's example of data filed under the wrong label.
