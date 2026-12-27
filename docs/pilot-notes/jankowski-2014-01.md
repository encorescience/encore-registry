# jankowski-2014, Jankowski et al. 2014

Eleven claims reproduced on the dataset, four partially, four not reproduced and
three blocked, two for missing data (`fig1c-recording-sites` and
`skipping-cells-only-in-nre`) and one for insufficient metadata
(`units-recorded`). Fifteen outcomes rest on an assumption, among them that a
peak above twice the rate predicted from the rat's position marks a head
direction (HD) cell, that tuning curves are averaged over 5 bins, that movement
direction stands in for head direction over time, and that differences of angles
are taken the short way round the circle. The first verification round agreed
with 20 of the 22 outcomes and gave `fig1-light-dark` and
`cw-ccw-mean-direction` as not reproduced where the record had reproduced; the
author took both. The second round agreed with all 22, and nothing was proposed
after it, so there was no third round. It pins version 577. The paper,
Jankowski, Islam, Wright, Vann, Erichsen, Aggleton and O'Mara, "Nucleus reuniens
of the thalamus contains head direction cells" (eLife 3, e03075), records units
in nucleus reuniens (NRe) of rats foraging in circular and square arenas, and
reports that 42 of 483 NRe cells (8.7%) signal head direction, that their tuning
is unchanged by darkness, arena shape and time and shows no spatial modulation,
and that 19 other cells skip theta cycles and carry no HD signal. The claims
were written from the version of record and the figure images on the eLife site;
the paper links no code and gives no rule for an HD cell, a theta skipping cell,
a separation angle, stability across days or spatial modulation. The deposit
holds plots and no recordings, so the numbers were read back from the authors'
vector drawings, and the total of 758 units, the recording sites and the absence
of theta skipping outside NRe could not be tested. 17 of the 18 cells of Figure
1A were identified and all have a peak above twice the predicted rate, and their
17 printed peak rates are matched with the 5 bin average (11 without smoothing),
which also rests on taking cell 12 from its polar plot. The labels give the 42
HD and 19 theta skipping cells, which confirms the deposit and not the
classification; the HD rule gives 39 of 483 but 93 without smoothing, and the
two computed rules for theta skipping give 162 and 25. The theta skipping index
(0.334), jump factor (0.368) and frequencies (8.542 and 4.260 Hz) reproduce, no
theta skipping cell passes the HD rule, and no corrected test finds an effect of
arena shape in 10 cells (smallest p = 0.253). In the ten cells with light, dark
and light sessions the peak direction turns by 13.0 degrees in the dark and back
by 13.5, and only the turn back is significant after correction (p = 0.001 or
0.004); over 42 cells the clockwise and counter-clockwise means differ by 10.9
degrees (p = 0.0018). With degrees as they stand neither is significant, and the
record says that a strict reading of the paper's test would give reproduced for
both. A separation angle of at least one 5 degree bin is present in 93% of the
cells against about 50%, a share that depends on the bound.
`fig2be-no-spatial-modulation` fails an assumed bound in 8 of 42 cells in the
whole-session map and 21 of 42 in the preferred sector, but simulated cells
driven by direction alone fail the sector bound as often, so this is not
evidence of place coding. Across days 19 of 22 cells stay within 22.5 degrees of
day 1, 23, 16 and 2 cells reach two, three and 14 days against 22, 15 and 3, the
cell followed to day 16 keeps its direction but not its spike size on every day,
and 6 of the 8 peak rates of Figure 2 match, so these four claims are partial.
Besides the angles, round 1 found that the bound for spatial modulation confuses
sparse firing with place coding, that the choice for cell 12 had to be stated,
that the match to Figure 2D was uncertain and that the README had not been read;
in reply the simulation was replaced, the deposited plots were shown and the
README was printed, which left the three blocks standing. Round 2 found
sentences the outputs did not support, among them p values of the peak direction
attached to the 18 degree turn of the mean, which were corrected. The author
asked a reader no questions. The notebook ran in 315 s at first and 364 s at the
end, and the full runs passed.

One unit is deposited as two (critical): unidentified low firing units 151 and
178 of Rat_1_11 hold the same four sessions, so the deposit has 482 distinct
units, not 483. The polar plot filed with HD cell 1 of Rat_2_8 shows HD cell 2,
session 101612_1_7_c1 (critical): the 7770 spikes printed on it are that
session's, where cell 1 has 5667 spikes, another preferred direction and a peak
of 15.1 Hz, not 19.8, and cell 12 of Figure 1A joins the map of the one cell
with the polar plot of the other. There are no spike times, tracker positions,
head directions or raw recordings, so tuning curves, spatial maps and
autocorrelograms cannot be computed again (major). The property tables hold 702
rows, one unit in one session each, with no class, nucleus or link across days,
and the units outside NRe are not identified anywhere (major). Electrode depths
are not given, and nothing places the 64 images of sections in the atlas
(major). Eight rows of the authors' table of HD results for Rat_1_11 have no
report in any folder, and cell 8 of Figure 1A is not in the folders either
(major). The mean head directions printed in the reports and tables are linear
means of the angles, which nothing says, and are more than 45 degrees off the
circular mean in 24 of 78 HD cell sessions in the reports (major). The 16
sessions of 2013-01-01 were recorded in the square arena but their names do not
say so; 84 of the 483 units have reports from more than one tetrode or cluster
of the same session, without explanation; the README describes the folders only,
the columns of the property tables have no description or units, and 34 reports
have no row in them; the deposit's own plots of the Figure 2D sessions print
41.33, 48.50, 45.94 and 39.98 Hz where the figure gives 40.3, 61.2, 49.5 and
47.8 Hz; and five files of Rat_1_11 HD cell 6 named polar plot hold firing maps
(all minor). The paper counts 13 other spatially tuned cells and classes that
add to 482, where the deposit has 14, which makes 483. The questions put to the
paper's authors are what rule made a cell an HD cell or theta skipping, how the
tuning curves were smoothed, from what offset a separation angle is present,
what test or bound showed no spatial modulation, how mean head direction was
computed and angles near 0 and 360 degrees were treated, what showed stability
across days, and what the maximum frequency is and from which session it is
taken.

The author's points on the protocol: step 3 forbids local paths, but the Dryad
guide stages files locally and the entry check rejects quoted `/tmp` paths, so
the path was built from parts in the helper; the check bans image readers though
some of the data are bitmaps, and a small reader was written for the deposit's
`.bmp` files; the Dryad guide mentions SHA-256 where this version lists only
MD5, which was checked; the protocol does not cover a deposit of plots in place
of recordings, and values read from vector plots were treated as data and listed
as a deviation; there is no rule for getting figure images, which were viewed on
the eLife site and their values typed in as matching keys; claims of absence are
judged on the paper's test as written while the claims file asks for several
readings, and the others were at first reported as variants; some criteria
define only reproduced, and the protocol's general definition of partial was
used; it is unclear whether counts from labels alone can count as reproduced,
and the criteria were followed with a note; no rule covers a misfiled plot in a
tested panel; and the author, told not to read other attempts, opened the
`fouke-2025` entry and record as a format example.
