# mughrabi-2023, Mughrabi et al. 2023

Eight claims reproduced on the dataset, three partially, six not reproduced
and ten blocked, all ten for missing data; `figs1bc-ne-transient-not-saline`,
tested on the results table in the authors' repository (`data: elsewhere`), is
counted apart and reproduced. Nine outcomes rest on an assumption, among them
how the dose labels are read, that a signal still above baseline when the
recording ends counts as zero, and when the vagus nerve trains start. The first
verification round agreed with 25 of the 28 outcomes and gave
`fig2a-spns-transient-not-sham`, `fig2a-magnitude-duration-intensity` and
`fig2b-qo-spns-intensity` as not reproduced where the record had partially
reproduced, since one of two animals is not "most"; the author took all three.
The second round agreed with all 28, and nothing was proposed after it, so
there was no third round. It pins version 1. The paper, Mughrabi, Gerber et
al., "Voltammetry in the spleen assesses real-time immunomodulatory
norepinephrine release elicited by autonomic neurostimulation" (J
Neuroinflammation, doi:10.1186/s12974-023-02902-x), measures norepinephrine
(NE) in the mouse spleen by fast-scan cyclic voltammetry, and reports that the
oxidation charge Qo follows injected NE, that splenic, splanchnic and efferent
vagus nerve stimulation elicit the signal, that reserpine and lidocaine remove
or reduce it, and that Qo during splenic nerve stimulation is related to later
TNF suppression in endotoxemia. The claims were written from the version of
record and Additional file 1 without the main figures, so the p and r2 values
printed only in Figures 2 to 5 are not recorded; the authors' MATLAB code has
no statistics or fits. The NE dose, nerve stimulation, reserpine, lidocaine and
Figure 4 claims could be tested; the in vitro, vagus sham, vagotomy,
splanchnic frequency, heart rate and four TNF claims could not. Qo is linear in
the NE dose (r = 0.785, p = 0.012, against r = 0.79), and is 0.61 uC after
reserpine against 15.70 uC after vehicle (p = 0.019), though every reserpine
animal has a valid window and the only zero is a vehicle animal. The three
splenic claims fail because the largest responses of
SplenicNS-DoseResponse1 had not returned to baseline within the 180 s segment
and count as zero: its Qo slope is -1.65 uC per 1000 uA, and 1.85 with the
whole recording, and the record says this is not evidence that the effects are
absent. Lidocaine lowers Qo from 21.85 to 10.05 uC (p = 0.10), and
one of 3 Vglut2-ChR animals has a small signal (0.09 uC), so these are partial,
as is vagus below splenic stimulation, lower on every measure but with 2 vagus
animals (smallest p = 0.24). `fig3b-qo-vns-intensity` reproduces with trains
from sweep 61 and would not from sweep 101. Eo in the spleen is 0.912 V in 3
animals against 0.88 +/- 0.02 V in 6, and differs between conditions at p =
0.044, where the authors' own table gives 0.880 V and p = 0.123, and the ranges
of Qo and peak current do not match. Round 1 also found that short recordings
are padded so that an unfinished signal gets a window, that the readme's
selection of responders was not reported and that the splanchnic trains differ
from the paper's; in reply a fixed-window check, the authors' example
recordings and three findings were added. Round 2 found sentences the outputs
did not support, among them an explanation of a 19.84 uC value in the authors'
table, which was withdrawn, asked for `fig3b-qo-vns-intensity` to be marked as
assumed, and lowered the one critical finding to major. The author's run took
34 minutes, and the notebook ran in 119 s and 112 s. An extra check for
near-identical traces failed with an error and was not rerun, so duplicates
were checked by file hash only, which found none.

SplenicNS-DoseResponse1-Stim1 is labelled as stimulation at 1000 uA but is
named `sham1` and has no stimulus artefact and no response, which together
indicate a sham (major). The dataset describes itself as complete but has no in
vitro recordings, saline injections, recordings after vagotomy, vagus nerve
shams, ECG or airflow signals, endotoxemia experiments or splanchnic
stimulation at 2 or 4 Hz, which leaves ten claims untestable, and it has 14 of
the 36 animals of Figure 4 (major). The time of the stimulus or injection
within a recording is given nowhere, and the authors' table has it for 8 of the
recordings (major). The readme says that recordings run until NE had returned
to baseline, but two stop with the similarity to NE at 20% and 17% of its peak
and two more just above zero (major). It also says that subjects that did not
respond were left out, without saying how many, so that a stimulus elicits a
signal is partly built in (major). The NE amounts (400, 4000 and 20000 ng) are
20 times the paper's, and may be the injected concentration times the 2 mL of
blood the paper assumes (major). Lidocaine1-Stim1 is 1500 uA in the dataset and
1000 uA in the authors' table, and SplenicNS-DoseResponse2-Stim2 has an 8 s
train in one and a 10 s train in the other (major). In SplenicNS-Lidocaine2 the
recording given as after lidocaine has the larger signal (43.4 against 34.8
uC); its file is named `post3` and was made 31 minutes after the first, and
without this animal the lidocaine test gives p = 0.009 (major). The strain
identifiers of the ChAT-ChR and Vglut2-ChR mice disagree with the paper, all 30
subjects are male where the paper used both sexes, and the readme counts 28
(minor). In the paper, the lowest Qo of 2.3 uC leaves out 8 of the 10 vagus
nerve values in the authors' table, which go down to 0.45 uC, and the Methods
give a 5 ms moving average where the code averages 0.5 ms. The deposited code
puts 5 empty sweeps after each segment, which the authors' stored traces do not
have, and pads short recordings in a way the paper does not mention. The
questions put to the paper's authors are how recordings were scored whose
signal had not returned to baseline, which recording after lidocaine was used
for each animal and which gave a session's Eo, and at which sweep the vagus,
optogenetic and splanchnic trains started.

The author's points on the protocol: it implies but does not say that the
author may set `data` and `where` in the claims file, which was done for
`figs1bc-ne-transient-not-saline`; "most" equals "every" with two animals, and
one of two was first recorded as partial; there is no rule for a table of
processed results in a code repository, which was used to decide one claim and
as a comparison elsewhere; the 180 s segment, which the claims file takes from
the code and the paper does not mention, changes outcomes, and it was kept with
the whole recording as a variant; there is no guidance for a test of no
difference or a post hoc test that loses its power on a small subset; the rule
against downloads to disk conflicts with the `.mat` reader, which needs a file,
and a temporary one was used; printing the hash of every file is impractical
for about 1,100 files, and the manifest's hash was printed and each file read
checked against it; and the prompt names `samples.xlsx` and `README.txt`, which
do not exist here, and `performances.xlsx` and `readme.md` were used.
