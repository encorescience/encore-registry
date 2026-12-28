I added two files and changed nothing else: `docs/pilot-notes/miranda-2018-01.md` and `summaries/miranda-2018-01.md`. Nothing is committed. `targets/dandisets.json` has no entry for this dataset because it is on PhysioNet. I used its entry in `targets/physionet.json`, whose `catalystneuro` field is empty, so the notes do not open with the CatalystNeuro sentence. There are also some untracked dotfiles and folders in the repository root (`.bashrc`, `.gitconfig`, `.vscode`, `scripts` and others). The author's report says the sandbox created them; I didn't touch them.

# miranda-2018, Miranda et al. 2018

Seven claims reproduced on the dataset, ten partially and one not reproduced,
and none blocked; `figs1-noise-robustness`, a simulation from the supplement
with no recorded data (`data: elsewhere`), is counted apart and was partially
reproduced. Five outcomes rest on an assumption: `purefreq-shape` and
`threed-shape`, that a subject's shape correlation is the mean of its element
correlations, `fig6a-friedman` and `fig6a-tables1-conover`, on the main
reading of the details the paper leaves open, and the noise simulation, on
element durations, gaps and a peak rule the supplement does not give. The
first verification round agreed with 17 of the 19 outcomes and gave
`fig6a-friedman` and `tables2-x-y-profiles` as partially reproduced where the
record had not reproduced; the author took both. The second round agreed with
all 19 and rated the S07 finding critical where the record had major, which
the author took; nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only published version. The paper, Miranda,
Daneault, Vergara-Diaz et al. (Scientific Reports 8:12918), records ten
healthy subjects with VICON at 120 Hz while they trace ellipses and pure
frequency figures, write "Boston" and "Harvard" in cursive and capitals, move
a can of soda, make random 3D movements and slide a pen along a ruler with and
without targets, splits each axis' velocity into elements at its zero
crossings, and reports that the elements match the bell shape of Equation 5,
that their mean velocity scales with displacement at an exponent near 2/3 with
a constant K that varies across subjects, and that movements without targets
lack such elements. The claims were written from the version of record and
its supplement; the code is available only on request, so every method is
from the text, and eleven details are left open (O1 to O11). The scaling
exponents match in 11 of 12 tasks (1D with targets misses by 0.001), lie in
0.573 to 0.752 across tasks, and the 95% interval includes 2/3 for 7 of 12
tasks. Shape correlations match for the ellipses, cursive handwriting, the
pure frequency figures and the 3D tasks, the last two only under the
per-subject mean and not the median, while the handwritten capitals and 1D
with targets values are below the paper's. Regression correlations are
often higher than the paper's, and K misses under D in m in most tasks
(ellipses 1.20 against 0.43 +/- 0.38), the paper giving no units. 1D without
targets differs from all 12 other tasks in the Conover tests, but its
velocity-displacement correlation is 0.281 against 0.08 +/- 0.08. The
one-third power law of Figure 1B is not reproduced: no subject has 4 of its 5
ellipses in range. Round 1 found that the Table S2 test used the exact
Wilcoxon p-values where the paper's are the normal approximation, that the
noise simulation's peak rule was the author's own and untested, a rounding
error at a tolerance edge, that K matched in cm and mm only because the
paper's SDs exceed its means, and that the ellipse scale was never checked
against a known length; in reply the test was changed, a sweep of the
simulation details was added, K was judged in m only, and a check against the
ruler's 2.5 cm marks was added. Round 2 found sentences the outputs did not
support, on the Conover readings, finding 10 and the simulation's
combinations, which were corrected. The author's session took about 55
minutes (12:28 to 13:24 UTC), and the notebook ran in 408 s at first and 541
s at the end. The first two runs failed on PhysioNet HTTP errors, a not-found
error under 16 parallel reads and then a 502, and the helper now retries each
read with 6 parallel reads.

S07 has six files named Bostonca (capitals) and no Bostoncu (cursive), and
Bostonca04 to 06 have 1 or 2 pen lifts, like the cursive files of the other
subjects (0 to 6, median 2), where Bostonca01 to 03 have 6 to 8, like their
capitals (5 to 11); three cursive trials are filed under the capitals name,
with nothing in the files to mark them (critical). The files' X and Y columns
are not the paper's x and y: the ruler movements run along Y (median extent
1.25 m, against 0.03 m along X) and words are written along Y, so analysing
the 1D tasks on the X column leaves elements in only 5 of 10 subjects, though
the sign of the paper's Table S2 differences points the other way (major).
The ellipse trials span 1.27 to 1.41 times the major axes the paper gives in
every subject, while the 1D displacements cluster at the ruler's 2.5 cm
spacing at a scale factor of 1.01 to 1.02, so the ellipses drawn were larger
than stated, which moves K and not the exponents. Each file holds one marker,
and the page does not say which; the sternum and pen tip markers are not
deposited. The folders run S02 to S011 with nothing mapping them to the
paper's subjects 1 to 10. S010 has three Spiral files against four sizes, S02
and S08 have four Can files against three repetitions, and S02/Triangle02.csv
ends with a row of zeros. In the paper, the Friedman test is reported with 13
degrees of freedom where Table S1 has 13 tasks, the ellipse K is 0.43 in the
Results and 4.43 in Table 1, the Harvard capitals K is 7.42 in the Results and
7.42E-3 in the tables, and Table S2's Boston and Harvard rows carry each
other's p-values. Questions are put to the paper's authors: whether a
subject's shape correlation is the mean or the median, where the 1 cm/s
minimum applies and which filter was used, the units of K and whether it is a
mean over elements, which marker was analysed, the paired units and
percentage difference of Tables S2 and S3, and the durations, gaps,
thresholds and peak detector of the noise simulation.

The author's points on the protocol: it gives no rule for claims with several
expected values when only some match, and all, some and none were taken as
reproduced, partially and not reproduced; for `fig6bc-scaling-range` the
criterion is met while one expected value is not, and the criterion was
followed; where a tolerance is wider than the value the cm and mm readings of
K match trivially, and it is unclear how unit readings combine with the
outcome all readings give; it is not clear whether a variant the claims file
names can decide an outcome, and it was not let to; a simulation claim marked
`elsewhere` has no data to fetch but the check requires `inputs`, and the
supplement was listed; `measured` for claims with no expected values held the
key statistic; the clock check has nothing to compare in single-stream CSV
files; and there is no guidance for a finding that could be about the data or
the paper, so the ellipse scale was recorded as `other`, about the data.

---

The paper's central findings largely hold up in this data. Movement elements follow the bell-shaped velocity profile of Equation 5, their mean velocity scales with displacement at exponents inside the paper's range in all 12 tasks, and movements without targets differ from every other task. Shape fits match for most tasks if a subject's value is the mean over elements, which the paper does not state, but handwritten capitals and ruler movements to targets come out lower. The constant K, whose units the paper does not give, does not match, and the one-third power law for ellipses was not met in any subject. Minor supplementary claims reproduce in full or in part.
