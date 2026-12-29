# ramachandran-2022, Ramachandran et al. 2022, second attempt

Eight claims reproduced, four partially, four not reproduced and seven
blocked, all seven for missing data. Every tested outcome rests on an
assumption: the stimulus times, the end of ultrasound and the split of each
file into its ultrasound and sham sessions are recovered from the spikes, as
the dataset holds none of them, and sessions are kept when they have the
paper's 120 trials and 10 min on each side and pass the lock check G1 (38
ultrasound sessions of 59 and the sham sessions of 22 rats). The first
verification round agreed with all 23 outcomes. The second agreed with 22 and
gave `fig4ce-correlation-duration` as partially reproduced unless some reading
reached 0.45 to 0.55 without the post blocks shorter than 55 min; the author
revised both duration claims to leave those blocks out, 8 of 48 readings then
met the full criterion, and the outcome was kept as reproduced with the
disagreement recorded. Nothing was proposed after it, so there was no third
round. It pins version 0.220927.0404; both published versions and the draft
hold the same asset ids. The paper, Ramachandran, Niu, Yu and He,
"Transcranial ultrasound neuromodulation induces neuronal correlation change
in the rat somatosensory cortex", records units in S1HL of 30 anesthetized
rats while the right hind limb is stimulated electrically once every 5 s,
before and after 5 min of transcranial ultrasound delivered at a stimulus
repetition frequency (SRF) of 10, 50, 75, 100 or 125 Hz, or sham, and reports
how the evoked response and the pairwise correlation (STTC) of units change
with SRF, that a few neurons drive the correlation changes, and differences
between cortical layers. The claims were written from the author manuscript
on PubMed Central without its figures; the paper cites no supplement and links
no code. The increase in elicited spikes after ultrasound at every SRF against
sham reproduces (mean change 0.03 to 0.30 against -0.17), though with one mean
per session no SRF differs from sham (uncorrected p 0.11 to 0.50), and so do
the duration of the increase (median 15 min under E1), the sign of the
correlation change by SRF, the majority of positive significant changes, the
duration of correlation changes, the hub neurons (resting on reading S3,
reading R1 and the single 50 Hz session BH246_50sham) and the link between
correlation and firing changes (only under F1, which also marks 0.56 of sham
units). The trough of the average PSTH stays above baseline (lowest bin 3.2
SDs of the baseline bins above it), 10 Hz is not significantly above 75 Hz (p
0.17), the least firing change is at 50 Hz (0.03), not 75 Hz, and in the
correlation comparison with sham 75 Hz does not differ and 10 Hz does, a
difference that rests on BH256_10sham (leaving it out gives p 0.86). The
claims that compare against the control condition are partial where the other
comparisons hold, or blocked, and the four layer claims of Figure 5 are
blocked. Round 1 found no quality gate on the recovered stimulus times, STTC
windows that crossed into neighbouring blocks and missing bins dropped
wherever they fell, and asked for session-level tests; in reply the lock check
G1 was added to the selection, which drops four sessions, the windows were
clipped, a series now ends at its first bin outside the block, and the
session-level tests were added, with no change of outcome. Round 2 found
sentences the outputs did not support, on the duplicate counts, the path dates
and which files share the sham part, which were corrected, and noted that the
`fig3c-increase-duration` criterion takes one median over the sessions that
generally end and those that last to the end; that went to a reader in
`questions/ramachandran-2022.yaml`. The attempt was blind. The eight outcomes
that differ from `ramachandran-2022-01`, all blocked there, trace to one
choice, recovering the stimulus onsets from the stimulus lock of the spikes;
the earlier attempt's code could not be read for the reconciliation, as the
repository history is squashed into one commit. The author's analysis
finished about 1 h 20 min into the run, after an early layout pass of 16 min
was rewritten; the notebook ran in 89 s at first, with peak memory 0.7 GB,
and 162 s after the first revision. A command to read a saved tool output
outside the sandbox was denied, and nothing failed in the final run.

Each rat's sham session is deposited in every file of that rat (critical):
every file holds its own ultrasound session followed by the rat's sham
session, each copy sorted separately, and in all 56 files of the 27 rats with
more than one file a stretch of the file holds spikes on the same samples as
another file's at a fixed lag, at least 4% of spikes in the best 10 min
against at most 0.3% at chance (27 to 29% against 0.2% for BH249). Nothing in
the files or the identifiers says so, so an analysis that takes each file's
sham part as a session counts most sham recordings two or three times. The
118 assets are 59 recordings; 57 are deposited twice and BH243_100sham three
times, under different asset paths with identical spike times, and only
BH274_75sham once (major). The files hold only spike times (major): no
peripheral stimulus times, no ultrasound times, no epochs or trials, and
nothing that marks the two sessions of a file or where the 30 min and 60 min
blocks begin; the ultrasound period itself is cut out and the blocks joined.
No end of ultrasound was found in 19 of the 118 sessions, and 17 more have
blocks shorter than 10 min. There is no electrodes table and no unit depth or
channel, so the layer analysis cannot be repeated (major). No control session
is in the dataset, where the paper reports five in three rats, and the files
hold 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and 15
(major). 56 of the 118 asset paths carry a session date that is not the
file's session_start_time (ses-20211103 in 55, ses-20211021 in one), and each
rat's session_start_time is midnight on one of 30 consecutive days from
2021-11-03 to 2021-12-02 in the order of the animal numbers, which look like
placeholders; the second was checked in the reconciliation from the earlier
attempt's findings. In eight files 66 to 89 min pass between the end of
ultrasound and the start of the sham part, where the protocol gives 60, and
nothing labels the extra minutes. In the paper, Statistical Analysis speaks of
"the thirty sessions analyzed" against the 60 ultrasound sessions, a sham
session in each of 30 rats and five control sessions of the Setup section.
Five questions are put to the paper's authors: which standard deviation of
the baseline correlation defines a significant change, which comparisons form
the Bonferroni family, when a firing or correlation change counts as ended,
what a significant firing change or an outlier neuron is for one neuron, and
whether the stimulus times came from the EMG only and sessions with blocks
shorter than 120 trials were kept.

The author's points on the protocol: it has no rule for data whose
experimental structure must be inferred from the recordings, which was
inferred and marked `assumed`, defined for method choices only; criteria that
need a condition the dataset lacks were applied literally, giving partial at
best; the rule on multiple readings does not cover the author's own data
handling such as session selection, and the paper's 120-trial windows were
used with the variant shown; counting each recording once does not say which
of several separate sortings to use, and the first file in path order was
taken; the clock check assumes several data streams where there is only spike
data, and a contrast with a half-period shift was used; the older version was
first compared only by paths and sizes; and the seed rules did not apply, as
nothing in the analysis is random.
