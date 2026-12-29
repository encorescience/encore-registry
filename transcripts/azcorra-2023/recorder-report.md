# azcorra-2023, Azcorra et al. 2023, second attempt

Eighteen claims reproduced on the dataset, six partially, none not reproduced
and none blocked. The four claims on RNA sequencing data held elsewhere are
counted apart: two reproduced on the paper's own GEO deposit (GSE222558) and
two, `snrna-clusters` and `scrna-meta-integration`, are blocked as
`not_runnable`, as they need Seurat and SCTransform in R, which the entry's
locked Python environment cannot install. One outcome,
`ed9k-snc-variance-explained`, rests on an assumption, that the percentages
cover the Vglut2, Calb1 and Anxa1 recordings, as in the paper's code; over all
five groups it would be partial. Both verification rounds agreed with all 28
outcomes and no change was proposed after the second, so there was no third
round. It pins version 0.261209.0921. The paper, Azcorra, Gaertner et al.,
"Unique functional responses differentially map onto genetic subtypes of
dopamine neurons" (Nature Neuroscience, doi:10.1038/s41593-023-01401-9),
records calcium signals from dopamine axons in striatum and somas in SNc of
mice by fiber photometry, and reports that Vglut2 and Calb1 axons signal after
decelerations and respond to rewards and air puffs, while Anxa1 axons, a
subtype within Aldh1a1, signal after accelerations and do not respond to
rewards. Every claim on the photometry could be tested. The signs of the
cross-correlations with acceleration hold in all three subtypes, k-means
matches the subtypes with a median accuracy of 90.0% against 91%, and somas and
axons correlate more within subtypes (0.65, 0.672 and 0.54) than in DAT
recordings (0.365). In all six partial claims the direction of the effect or
most of the counts hold and a value is outside tolerance.
`fig2i-trough-lag` misses by 0.001 s for Calb1 (0.152 s), and it,
`fig4g-reward-response` and `fig4i-reward-size` would reproduce with the lag or
response windows of the paper's code, where the criteria follow the Methods.
`fig4g-airpuff-response` has a DAT mean of 2.69 against 5.3, and
`ed6f-dec-peak-timing` gives 0.46 and 0.315 s against 0.35 and 0.23 s.
`recording-counts-locomotion` gives 42, 22, 43, 64 and 73 recordings against
42, 22, 47, 74 and 75, with DAT outside tolerance. It and
`fig5ab-transient-scaling` depend on judging the second fiber of a dual
recording by the first fiber's artifact flag, as the code does; by the
Methods' rule they would be not reproduced and partially reproduced. The author
put the selection to a reader in `questions/azcorra-2023.yaml`, who kept the
rule judged and corrected the claims file's opening comment, and the two
outcomes are no longer marked as assumed. Some reproduced claims have weak
support: the comparison of rewards at rest has 8 recordings per subtype, the
negative mean of ventral Aldh1a1 recordings rests on four and cannot be told
from zero, and in tests over means per mouse several effects, mostly in Calb1,
do not reach p = 0.05. Round 1 found that the published artifact code does not
reproduce the stored flags, that its inverted edge conditions had not been
separated from its noise bound, that the SNc variance has two readings and that
tests treat recordings as independent; in reply the two were crossed, the
assumption was marked and tests across mice were added. Round 2 found sentences
the outputs did not support, which were corrected, and suggested that the paper
exchanged the means of Extended Data Figures 6f and 6g; the measure of panel g,
then computed, supports this. Against the first attempt three outcomes changed:
`recording-counts-locomotion` from not reproduced to partially reproduced and
`fig5ab-transient-scaling` from partially reproduced to reproduced, both from
the reading of the second-fiber rule, and `ed1h-aldh1a1-depth` from partially
reproduced to reproduced, as the first attempt had counted a recording at
exactly 3.0 mm as below 3 mm. The attempt is recorded as not blind, because the
author read the start of the archive's release notes, which name one finding of
the first attempt; no earlier outcome or measured value appears in the
transcripts. The notebook ran in 254 s at first and 286 s after round 2. No
check or run of the author's failed, but the paper's source data for Figure 4
could not be downloaded, so the DAT air puff gap stays open.

The dataset was converted by CatalystNeuro (catalystneuro/dombeck-lab-to-nwb).
In 18 of the 1190 files with a raw 100 Hz fluorescence series, the starting
time of the processed series is wrong with respect to the raw one by 5.13 to
299.51 s (critical); the processed velocity is off by the same amount in all 18
and the reward events in the 14 files that have them, so analyses of the
processed series alone, such as the paper's, are not affected. On 19 dates from
2022-05-09 to 2022-10-30, 547 of 773 small rewards are tagged `long` like the
large ones (major): the tags follow a threshold in the paper's code that the
files do not state, and the stored pulse lengths show the true size. 1281 of
2137 fibers have no coordinates, 785 of 790 in SNc and 496 of 1347 in striatum,
with no reason given, and the five SNc fibers that have them are placed in a
slice of the striatum (major). The other findings on the data are minor. Eight
files hold only 3 to 22 s of processed traces for recordings of 740 to 1,050 s;
none enters the paper's analyses, and the finding was lowered from major in
round 2. `running_time_in_s` counts running in the 5 s after stimuli, which the
Methods exclude, without saying so. The raw air puff and velocity voltages
contain infinite values that no description mentions, 48 of 1238 files have no
raw 100 Hz fluorescence series, the age is the same range, P8W/P16W, in every
file, and the archive's asset summary does not say that the data are fiber
photometry. Of the first attempt's twelve findings, five are fixed in this
version (coordinate order, description of the 405 nm cross-correlation column,
dF/F normalization, exclusion flags, unconsumed rewards), two are partly fixed
(subject ids and ages, paper link and asset summary) and five are still
present, four of them on the paper or its code. In the paper's code, the
artifact procedure marks more than 5% of samples in 42 of 832 recordings where
the stored flag marks 1, the response windows and lags differ from the Methods
and give the printed values, and the minimum transient rate would exclude all
832 recordings, so the stored signal-to-noise ratios were made with another
minimum. The files' stored running times and flags, with the first fiber's
flag, give the paper's five locomotion counts exactly. In the paper, the
printed PCA variances (64.2 and 20.1%) are recovered only when the 5 s after
stimuli are kept, against the Methods; the DAT air puff mean equals the Calb1
one and may be a repeated number; the Figure 3a legend gives 5 Calb1 and 16
Anxa1 recordings where the region in the code holds 16 and 9; and the Figure 2f
legend gives 10 Anxa1 mice where the Methods and the data give 9. Three
questions are put to the paper's authors: whether second fibers were meant to
be judged by the first fiber's flag and whether the final analysis used the
stored running times and flags, whether the means of Extended Data Figures 6f
and 6g were exchanged, and which groups the SNc variance percentages cover.

The author's points on the protocol: the archive's release notes, which step 1
asks for as metadata, can break blindness, as here they describe an earlier
attempt; the claims file's locomotion rule has more than one reading, as it
calls the selection the code's but describes each recording's own artifact
share, and the code was followed with the other readings shown; the criteria use
the Methods' windows and lags where the printed values follow the code's, which
alone decides three claims, and they were kept as written; "no artifact
exclusion" in `fig7f-soma-axon-correlation` can be read two ways, and both were
run and select the same pairs; the severity guide is unclear on mislabelled
rewards whose stored pulse lengths reveal the error, and they were rated major;
and `entry.py check` passed before the attempt record and README existed, so the
record was also validated against its schema.

---

The paper's main findings on dopamine neuron subtypes held up in this data. Vglut2 and Calb1 axons signaled after decelerations and responded to rewards and air puffs, while Anxa1 axons signaled after accelerations and showed no significant reward response. Clustering recordings by these responses recovered the genetic subtypes with 90% accuracy, against 91% in the paper, and axons tracked cell bodies within subtypes. Some response sizes and timings differed from the printed values though their directions held, mostly because the paper's code uses other time windows than its Methods describe. Sequencing counts supported Anxa1 as a subset of Aldh1a1 neurons, but the clustering that defines the subtypes could not be tested because its R software could not be installed.
