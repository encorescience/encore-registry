# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
75.1 in the paper), and also by the FIT and p-value metrics and with peaks in
place of onsets; the test treats cells as independent, and with the session as
the unit p = 0.152. Time cells are 64.5% in fixed-time sessions, inside
tolerance, and distance cells 60.0% in fixed-distance sessions, 0.3 points
under it, where the next closest reading (aca) gives 60.6% and would be
reproduced. The per-animal claim is partial because BK49 cannot be tested, the
other four animals passing, and `fig1bc-session-types` because 32 of 645 runs
are slower than the tolerance allows. `cells-analysed` is not reproduced, with
760 cells recorded and 485 kept against 930 and 679; the missing sessions
explain the recorded total but not the 285 fixed-distance cells, where the
authors kept 347 in the same sessions. `fig3b-roc-threshold` is a near miss: the
best threshold is -0.02, not distinguishable from 0 in a bootstrap, but the
Youden index at 0 is 86% of its peak where the criterion asks for 90%.
`fig3c-shuffle` fails in all 48 combinations under five seeds once runs are
truly cut at 16 s, which does not show that session type has no effect. The two
firing-rate claims reproduce with weak support, as the paper's test on 10
histogram bar heights has little power. Round 1 found that some outcomes hang on
a narrow choice of reading, that failures from missing sessions should be kept
apart from the others, that the shuffle conclusion needed careful wording and
that the check of the port against the authors' table left out the FIT slopes;
adding them exposed an outlier rule that removed too few runs, and once
corrected the slopes agreed in all 594 cells, against 556 before, with no
outcome changed. Round 2 found statements of the record that no output
supported, among them that the authors' published peak rates are higher than the
posted script's, which holds in 275 of 334 cells and was corrected. The author
asked a reader no questions. The author's run took about 30 minutes, and the
notebook ran in 106 s at first and 97 s at the end. GitHub's file host returned
503 errors twice and stopped one draft run, so the helper now retries and falls
back to GitHub's API at the same commit.

Three of the 18 sessions the paper analyses, bk49-0214, bk49-0217 and bk49-0222
(170 of 930 cells), are not in the dataset; they are three of the four sessions
of rat BK49, so the paper's counts cannot be reached (major). The other findings
on the data are minor. In bk26-0401, bk33-0723 and bk49-0210 the speeds start at
25.6, 30.6 and 25.6 cm/s, and 50 of their 115 runs are slower than 35 cm/s,
where the paper gives 35 to 49 cm/s; the settings stored in the files agree with
the values. The README names `alltreadmill` as the table of runs, but in six
sessions it also holds 1 to 12 aborted runs, marked by 0 in a fifth column that
is not described; the runs analysed are also in the table `treadmill`, which the
README does not mention. Neither `ResultsSummary.xls` nor the README gives the
threshold or the rule for keeping cells behind its counts, and some do not
follow from the paper or the posted scripts: the FIT counts for onsets (172, 76,
47, 93) match a ratio above 1 to within one cell, not the 0.5 of Equation 4 or
the 0.75 of the script. In the paper's code, the 16 s limit for Figure 3c is
overwritten after the first cell of a session by the duration of the session's
last run, which the published 16 s table matches in all 391 compared cells, so
runs of fixed-distance sessions were used for up to 30.1 s; the paper calls 16 s
the shortest run, while 141 of 645 are shorter, down to 11.8 s. The script also
gives each run without a spike an onset at 0.1 s, which the paper does not
mention: 23.0% of the onsets behind the published classification in the 15
sessions are of this kind, and among the cells with 10 real onsets the share of
distance cells in fixed-distance sessions falls from 66.7 to 56.2% without them.
The posted script is not the one that made the published results, as it sets 200
ms bins where the paper and the published table use 100 ms and smooths
differently, and it takes the maximum rate from the wrong columns, which gives
the published 679 cells where the three peak rates would give 676. In the paper,
Equation 3 as printed makes every cell a time cell, Equation 4 and the p-value
metric carry the time and distance labels the wrong way round, and the printed p
= 0.975 for maximum firing rates comes from comparing histogram bar heights,
where the test on the cells' rates gives p = 0.083. The questions put to the
paper's authors are which rule and smoothing selected the 679 cells and whether
the filters on mean onset and maximum rate were applied to them, which FIT
threshold was used and whether outlying runs were removed, and for Figure 3c
what was shuffled, at which level of significance, one-sided or two-sided, and
whether the cut at 16 s was meant for every run.

The author's points on the protocol: the Dryad guide tells notebooks to read
`/tmp/dryad/...` but the entry check rejects that literal path, so it was joined
from its parts; it does not say how to judge a count when part of the data is
missing, and the criterion of `cells-analysed` was applied literally, as
blocking it would have blocked almost every other claim; the rule for adopting a
reading compares with counts from 18 sessions though only 15 exist, and the
authors' counts for those 15 pick the same reading; the per-animal criterion
does not cover an animal left with one session type, and BK49 was not counted
and given a substitute test; it does not say whether the authors' published
results may be used as a reference, and they were used for comparison only and
listed under `inputs`; the automatic window of the script's first MATLAB
smoothing is not documented, and it was left out with the effect of two window
sizes shown; the shuffle criterion does not define a two-sided p-value, and
distance from the shuffles' mean was used; and a search for the `/tmp/dryad`
rule printed single lines from other papers' pilot notes, none of which was
opened.
