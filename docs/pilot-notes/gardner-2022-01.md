# gardner-2022, Gardner et al. 2022

No claim reproduced on the dataset, six were partially reproduced, 14 not
reproduced and six blocked, all as `other`, testable but not run in the time;
`ed7-simulated-tori`, which also needs simulated CAN models and idealized tori
(`with_inputs`), is counted apart and is blocked the same way. The link claim
`recording-link`, which the author added, is reproduced: the dataset's
recordings 25691_1, 25843_1, 25843_2 and 25953_5 are the paper's rats Q, R (day
1 and day 2) and S, shown against the paper's own figshare deposit (article
16764508 version 6), whose session lists and module spike trains are the only
outside input and were used for the link alone; all 1,330 figshare module cells
match a dataset unit by shared spikes. Four outcomes rest on an assumption: the
link, on reading the criterion's 10 s rule as identifying the recordings, as
four sessions miss it, `fig2f-preserved-field-distance-of-ww` and
`fig2g-preserved-rate-map-correlation-of-ww`, on the reading of the Methods'
shear rule, and `fig3de-sleep-preservation`, on how the sleep tori are aligned
to the open field. The first verification round recorded agreement with 16 of
the 28 outcomes; the author took its not reproduced for
`fig2fg-common-parametrization`, `fig3de-sleep-preservation` and
`class-t-conjunctive`, where the record had partially reproduced, and of the ten
claims then blocked as `too_large`, which it held testable, tested
`ed5c-rhombus-consistent` and `fig4c-bursty-torus-in-sws` (both not reproduced)
and moved four to `other`. The second round agreed with 25 of the 28, still held
`fig2d-deviance-torus-over-space`, `fig3b-sleep-toroidal-tuning` and
`ed8e-bursty-most-toroidal` testable, as their estimate of 8 to 30 hours had
never been measured, and asked for `ed4e-cells-needed` to be `other`; the author
moved the last three to `other`, found that the fig2d analysis takes a few
minutes, ran it and proposed not reproduced, and a third round reviewed that one
claim and agreed. It pins version v1. The paper, Gardner, Hermansen,
Pachitariu, Burak, Baas, Dunn, Moser and Moser, "Toroidal topology of population
activity in grid cells" (Nature 602:123-128), records 7,671 units in
MEC-parasubiculum of three rats with Neuropixels probes in an open field (OF), on
a wagon-wheel track (WW) and in sleep, and reports that the population activity
of each of six grid modules lies on a torus (persistent cohomology barcodes and a
UMAP embedding), that the torus is hexagonal and keeps each cell's toroidal
position across environments and in REM and SWS, that toroidal position explains
activity better than position in space, and that grid cells fall into bursty,
theta-modulated and non-bursty classes, the bursty class alone giving a torus in
module R1 in SWS. The claims were written from the version of record and its
supplement; the paper's code statement points to figshare, which holds only
data, and the authors' code (erikher/GridCellTorus, commit ce920c1) was read for
details. The dataset is the deposit of Vollan et al. 2025 from the same lab.
Under reading (b), the two longest H1 bars and the longest H2 bar above the
shuffles, the barcodes show a torus in five of six OF modules (Q2 has no H2 bar
above threshold) and in all five testable WW modules, but reading (a), exactly
those bars, holds in none, with four to ten H1 bars above threshold in every OF
module; the thresholds come from 25 shuffles in place of 1,000. R2's rhombus
(65.1 degrees, 0.728 and 0.751 m) is within tolerance, while Q2's two decoded
axes run in one direction (0.8 degrees), as in three other combinations of
ed5c, where another pair of the three longest H1 bars gives a hexagonal rhombus;
the round 3 verifier held that Q2's failures probably come from this attempt,
not from the data. The R2 UMAP cloud is a filled ball with no hole, run with
half the Methods' points and neighbours, as their setting needed about 12 GB.
Under the Methods' alignment the OF to WW field distance is 45.1 degrees and r
0.694 (against 31.5 and 0.79), the common parametrization gives 23.2 degrees and
r 0.831 (against 16.0 and 0.95), and sleep against OF 82.2 and 89.6 degrees.
Toroidal information exceeds spatial in three of five testable modules in each
environment, and the GLM favours the torus in 5 of 5 in OF and 4 of 5 in WW,
Q2 failing. In sleep S1 keeps H2 bars above the threshold where the paper has
none. Clustering the autocorrelograms gives two classes (576 and 285 cells), not
three, so the class claims are tested on two. The first run failed once on a
transient data-proxy error and the author once deleted helper functions by
mistake and restored them; the first full run took 58 min with peak memory 9.3
GB. In the second revision the full run was killed at the 2-hour command limit
and the notebooks were run on their own, and the final run, over 2 hours, was
made across three commands with the author writing the run's stamp.

Spike times in the navigation files are kept only within the tracking samples
above 5 cm/s, about half of each cell's spikes in the paper's deposit being
absent, which the documentation does not say, so analyses at the paper's 2.5
cm/s threshold or of whole spike trains cannot be repeated (major). The dataset
holds the units and module clustering of a later paper: 4,056 units against
7,671, seven grid modules (rat R has a grid_4) against six, and 123 to 650 grid
cells per session against 140 to 544, with 5% to 34% of each paper module's
cells in another cluster or among the nongrid cells (major). Rat S's two
wagon-wheel sessions are not in the dataset, so no WW analysis of S1 can be made
(major). Rat R day 1's WW file holds one session, 16925-19791 s, where the
paper has 16925-20704 s and a second session at 20895-21640 s, and rat Q's WW
session starts at 19067 s against 18977 s (major). In rat Q 12 dataset units of
Q1 hold 25 of the paper's cells and 12 of Q2 hold 30, most pairs with different
spikes and no refractory gap and these units with more inter-spike intervals
under 1.5 ms, which fits two neurons merged, but most stay under 1% violations,
so the data do not settle whether the dataset merged or the paper split (major).
In rat Q's file the waveform of every unit is a MATLAB gpuArray object that
cannot be read, unit identifiers and other text fields are MATLAB string objects
that need a decoder such as mat-io, and some OF units are absent from the WW
file of the same recording (rat Q 10 of 629, rat R day 1 14 of 1,410) without a
note (all minor). The paper's Code availability statement points to figshare
article 16764508, which holds only data. Two questions are put to the paper's
authors: how the sleep tori were aligned to the OF frame for Fig. 3d, e, and
whether H1 bars beyond the two of the torus above the 1,000-shuffle threshold
were present and disregarded. The author asked a reader no questions.

The author's points on the protocol: its five seeds do not fit 1,000
persistence shuffles in the time, and fewer shuffles were run as a deviation;
writing result cells into the notebooks means any edit forces a full re-run of
about 58 min, which left an error in the entry README uncorrected; it asks for
the link in `depends_on` while the claims file may not change beyond the link
claim; it does not say whether the paper's figshare deposit is a second dataset
or an input, and it was listed under `inputs`; it does not say how to judge an
outcome when the dataset lacks one module's data, counted against six modules
in fig1f and as all testable modules in fig2g; two findings point to claim
cells and one minor finding has no cell, where each should have its own; a
survey for duplicate recordings (28063_4 and 28063_5 with identical session
times, of/25843_5 with tracking outside its session) was not shown in the
notebook; and the claims file has an unquoted `checks.date` the author did not
introduce.
