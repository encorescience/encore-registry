# brandmeyer-2020, Brandmeyer et al. 2020

Eight claims reproduced on the dataset, one partially and four not reproduced;
ten are blocked, all for missing data. Five outcomes rest on an assumption:
two on the unit of the reaction time model or the 1500 ms response window, two
on leaving out two copied recordings, and `sart-localglobal-eeg-no-change` on
taking the test of Figure 8 for tasks where the paper names none. Both
verification rounds agreed with all 23 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 2.0.0. The paper,
Brandmeyer and Delorme, "Closed-Loop Frontal Midline Theta Neurofeedback: A
Novel Approach for Training Focused-Attention Meditation" (Frontiers in Human
Neuroscience 14:246), trains 12 participants with neurofeedback and 12 with
sham feedback over eight days, and reports that frontal midline theta rises
with neurofeedback, that reaction times on correct n-back trials become faster
than in the sham group, and that gamma power in the 2-back task increases. The
claims were written from the version of record, with Figures 5 to 8 read as
images; the linked code covers the real-time feedback only. The nine claims on
training and the one on the participants' strategies could not be tested, as
the dataset holds only the n-back, SART and local-global tasks done before and
after training. In the n-back reaction times the group by session interaction
has the paper's direction but p = 0.119 on participant means, where single
trials, taken as independent, give p < 0.0001; the paper does not say which
was used. Of the four group means of Figure 7 three are within tolerance and
all four differences have the paper's sign, but no reading puts all four
contrasts on the paper's side of 0.05. The 2-back alone is borderline (p =
0.056): with presses after 1500 ms counted it has p = 0.030, and with the
surviving half of sub-012's own recording 0.038, either of which would
reproduce the claim. Gamma power increases at no electrode under any reading
and falls at 31 of 64 in the neurofeedback group (p < 0.05); power falls at
all frequencies above about 15 Hz, so the record does not read it as a neural
effect, and its cause is not established. The effects of memory load, session
and response type on correct responses reproduce. The absence of a group
effect on them would be partial with the copied recordings in (p = 0.037) or
with rates in place of counts (p = 0.0027), and the absence of a group
difference in the gamma change is weakly supported, as 10 or 11 electrodes are
significant with the copies in. `localglobal-no-behavioural-change` is not
reproduced (p = 0.0006 for the interaction in correct counts), but this
largely measures missing trials and is not evidence of a training effect on
accuracy; for correct rates the interaction has p = 0.67. Round 1 found that
the exclusion of the copies decides two outcomes, that the local-global result
should not be presented as a training effect, that two recordings the README
calls excluded were used without comment and that the remains of sub-012's own
2-back were described incompletely; variants for each were added. Round 2
found that the gap-free p = 0.040 for the 2-back without the 1500 ms limit was
left out, that one more outcome needed marking as assumed, that the plot of
the gamma interaction misled and that a finding on sub-012's component maps
was wrong, all of which were corrected. The author asked a reader no
questions. The notebook takes about 2.6 minutes, and one full run failed on a
typo in a plot title, which was fixed.

Two 2-back recordings before training are filed under two participants each
(critical): the file of sub-007 is sub-006's recording and that of sub-012 is
sub-009's, with the same signals and events, and all four participants are in
the neurofeedback group. About half of sub-012's own recording remains in
`sourcedata`, in two files of 184 s and 77 s. The authors' cleaning lists for
the two files were made on the copies, so the paper very likely counts sub-006
and sub-009 twice in the 2-back. The recordings of the eight training days,
the main experiment of the paper, and the daily answers about strategies are
not in the dataset (major), and the paper's data statement names ds001787,
which is another study. Ten recordings have missing or extra trials that the
README does not mention, among them 318 to 320 of 800 local-global trials for
sub-012 in both sessions (major). In the n-back events the label "miss" is
also on the letter after a missed target, so 1909 of the 4674 letters labelled
miss are not targets and were correctly left unanswered (major). The other
findings on the data are minor. `events.json` gives response times in
milliseconds for every task, but they are in seconds in the SART and
local-global events, and it describes the response type "incorrect" as a
correct response. The README says the signals were average referenced and
high-pass filtered, but in the 144 recordings of the 2-back, SART and
local-global tasks they were not, except for sub-011's 2-back before training,
and the two recordings it calls excluded are there. The SART has 300 digits
about 1.08 s apart in 43 recordings and 1.48 s in 5, where 250 digits and 2 s
are stated, and the local-global task 800 trials where 200 are stated. The
cleaning lists in `code` are not described, and for 20 of the 144 recordings
the component maps are missing or do not fit the channels. Three source files
named `.bdf` are MATLAB files, one of them with 184 s of sub-012's own 2-back.
In the paper, Table 1 prints 2 degrees of freedom for response type, a factor
with two levels, and its F of 900.74 was not obtained under any variant. The
questions put to the paper's authors are whether the reaction time model was
run on participant means or single trials, whether responses after 1500 ms
were dropped and which test gives the p-values of Figure 7; which time range,
spectral estimate, permutation statistic and direction of change Figure 8
uses; whether the two copied recordings were used; how the correct responses
of Table 1 were scaled; and which EEG measure and contrast were tested in the
SART and local-global tasks.

The author's points on the protocol: it says to count copied recordings once,
but not what to do when the paper's own sample probably included them, and
they were left out with both versions shown; the claims file expected an
automatic stand-in for the manual cleaning, and the authors' lists in the
dataset were used; it does not say whether a claim is not or partially
reproduced when the direction matches but the test misses significance and the
criterion defines only "reproduced", and not reproduced was chosen; for a
claim of absence whose count effect comes from missing trials, the paper's
test was judged as written and the cleaner tests shown as variants; 388 file
ids are too many to list in the header, so the notebook prints one hash over
all of them and the ids of four key files; the criterion asks for at least
2,000 permutations, but 10 participants allow only 1,024 sign flips, and all
were run; and the clock check is clear for the local-global task and most SART
recordings but not for each 2-back recording, which the whole-recording gamma
measure does not depend on.
