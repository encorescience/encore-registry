# alagapan-2016, Alagapan et al. 2016

Twenty-two claims reproduced on the dataset, none partially, one not reproduced
and three blocked, two as `methods_underspecified` and one as `data_missing`.
Four outcomes rest on an assumption: `static-osc-strength-endogenous`, that the
change in power is taken in percent; `p001-peak-shift-after`, that the peak is
searched from 5.6 to 11 Hz; `p005-endogenous-during`, on the choice of the
endogenous peak or of the unit of the test; and `p005-stimulation-during`, that
electrode 4 is left out. Both verification rounds agreed with all 26 outcomes
and nothing was proposed after the second, so there was no third round. It pins
Zenodo record 45811. The paper, Alagapan, Schmidt, Lefebvre, Hadar, Shin and
Frohlich, "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical
Stimulation Is State-Dependent" (PLoS Biology,
doi:10.1371/journal.pbio.1002424), stimulates the cortex of three patients with
epilepsy at 10 Hz for 5 s through subdural electrodes, with eyes closed, eyes
open or in a working memory task, and reports that the change in power at the
endogenous and the stimulation frequency depends on the state; a static
summation model and a thalamo-cortical network model are used to explain it. The
claims were written from the version of record, with most figures viewed as
images; the paper links no code. The claims on the ECoG modulation indices (MI)
and on the two models could be tested from the deposited spectra and
simulations, but not the removal of the stimulation artifact, which needs the
recorded voltage, nor the two claims of S1 Fig on the network without its
thalamo-cortical or cortico-cortical loop. Those simulations are not deposited,
and the full model rebuilt from the paper does not first show the eyes-open
response the criteria ask for, in 0 of 34 and 0 of 32 runs. The MIs computed
from the spectra are close to the printed ones: in P001 10 Hz power rises during
stimulation in both states (0.0342 and 0.0414, against 0.034 and 0.0414), and
after it the endogenous power rises with eyes closed and falls in the task
(0.0309 and -0.0371, difference p = 0.0001); the states also differ after
stimulation in P005 at the endogenous frequency (difference p < 0.0001) and in
P008 at 10 Hz (p = 0.0045). The tests take every trial and electrode pair as
independent, as the paper's own do; with trials as the unit only 2 of the 10
claims judged by the rule for MI values are met by any combination of readings,
and none of the five with a significant difference between states.
`p001-peak-shift-during` is not reproduced: in none of the six readings of the
criterion does the task-engaged peak rise significantly during stimulation (the
median goes from 7.55 to 7.25 Hz, p = 0.655, for single trials and electrodes at
5.6 to 11 Hz). The paper does not give the range searched, and electrodes
averaged over trials with a search from 7 to 10, 11 or 12 Hz give exactly the
printed 9.00 Hz and p = 0.0100, but this was found by scanning the data and does
not decide the outcome. The shift after stimulation holds in two of six readings
and is fragile. `figs5-local-enhancement` holds only for the pool, with a mean
MI of 0.114 within 20 mm and 0.0059 (p = 0.305) beyond, where P001 and P008 rise
and P005 falls. Round 1 found that the P005 decrease at 10 Hz rested on a band
the authors did not use, that the peak shift depends on the range, that artifact
left near the electrodes is a rival explanation of the local rise and that the
match of P005's distance rows to trials was assumed; in reply pulse variants,
every assignment of those rows and a test without the pairs showing excess power
were added. Round 2 found that the deposited MIs of P005's electrode 4 looked
like zeros, which printing them confirmed, that the assumption of
`p005-endogenous-during` was stated wrongly, that the exact match for the peak
shift was not reported and that P001's row order is assumed too; in reply 5,000
random orders of the assumed rows were run, all of which meet the S5 Fig
criterion, but the rise left without the pairs showing excess is significant in
only 41 to 45% of them, so the data do not settle whether the local rise goes
beyond the artifact. No outcome changed in either round. The author asked a
reader no questions. The author's run took about 50 minutes and the notebook
about 5 minutes, nearly all of it network simulation, and nothing in the final
run failed.

The recorded ECoG is not in the record, only spectra computed after artifact
removal and filtering, so the artifact removal on which every result during
stimulation rests cannot be checked, and the simulations of S1 Fig are missing
too (major). The rows of ElectrodeDistance are described as trials, but their
order is not given and differs between participants, and P008 has 12 rows with
no values among 32, for 20 trials; taking the rows in file order gives wrong
distances for P005 and P008, and the stimulating electrodes, whose spectra are
zero, cannot confirm the match for 13 of the 17 trials of P005 and 20 of the 28
of P001 (major). The other findings on the data are minor. The deposited MIs of
P005's electrode 4, a finding lowered from major to minor in round 2, are
exactly 0 in every trial, state, epoch and band, though its spectra are in the
file, which looks like a placeholder for an electrode the authors left out;
keeping its spectra makes the eyes-open decrease at 10 Hz during stimulation no
longer significant (p = 0.079), and leaving it out gives the printed p-values,
0.031 and 0.043. For the other 37 electrodes the MIs follow from the spectra to
1e-6 or better. During stimulation, power at 30, 40 and 50 Hz within 20 mm of
the stimulated pair is a median 5 to 10% above that of the neighbouring
frequencies, relative to before, which may be left over from the artifact or a
response locked to the pulses; without the pairs that show it the mean 10 Hz MI
there falls from 0.114 to 0.076. The parameter sweep of the static model does
not agree with its example series, with 7 Hz power rising by 7.09% in one and
1.90% in the other for an oscillation 9 times as strong as the stimulation. P005
has 17 trials where Table 1 gives 18, P001 has 12 electrodes where it gives 24,
and P005 has 16 where it gives 12. The file does not describe that all-zero
spectra mark the stimulating electrodes, that the MIs are stored electrode by
trial, the reverse of the spectra, or the unit of the power, and the electrodes
have no names or positions. In the paper, the response function is printed as
t.exp(-0.01t) where the deposited series are fitted by t.exp(-0.2t), cut at 30
ms; the P005 eyes-open MI at 10 Hz after stimulation is printed as 0.010 +/-
0.001 where the deposited MIs give a standard error of 0.0094; and the text
names a two-sample t test between states where the legend of Figure 4B names a
paired one. The questions put to the paper's authors are whether the endogenous
band was centred on each electrode's own eyes-closed peak, as the deposited MIs
show, over which range P001's peak was searched and whether spectra were
averaged over trials or over electrodes first, what code or settings the network
model used, as the rebuilt one does not respond at its endogenous frequency to
the printed pulse and does not oscillate with the eyes-closed input of Table 2,
whether the violet line of Figure 1F is a percentage, and whether electrode 4 of
P005 was left out, and why.

The author's points on the protocol: it does not say what to do when the data
reveal a method the criterion does not list, such as the per-electrode peaks and
the search from 7 Hz, and both were shown and decided no outcome; it is unclear
when to set `assumed` for a rule met by any combination of readings, and it was
set where the main readings fail or the listed readings disagree; it does not
say which value to record under `measured` when only some combinations pass, and
a passing one was used and named in the notes; neither the paper nor the claims
file says whether the bins at the edge of a band count, and both were run; the
criterion gives no test for "higher than before" in a noisy simulation, and
eight repetitions with a one-sided Wilcoxon test were used; no blocking reason
is named for a failed precondition inside a criterion, and
`methods_underspecified` was used; the text file under `paper/` drops the
equations, which were read at Europe PMC; it does not cover a sibling deposit,
Zenodo record 45783, with the same title and restricted files, which was noted
and not used; and it does not give the severity when it is unknown which of two
arrays is wrong, for which `major` was used under the "at most major" rule.
