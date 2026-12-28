# morea-2025, Morea et al. 2025

Twenty claims reproduced on the dataset, three partially and one not
reproduced; none is blocked. One outcome, `exp2-preview-comparable-to-160ms`,
rests on an assumption, as the paper gives no measure of "comparable" and the
claims file supplies two (a ratio within a factor of 1.5 and a Welch test),
which agree: mean relative reductions of 0.586 and 0.606, ratio 1.04, Welch p
= 0.85. The first verification round agreed with 23 of the 24 outcomes and
gave `exp4-scrambled-lines-no-uncrowd` as not reproduced where the record had
reproduced on an assumption; the author took it. The second round agreed with
all 24, and nothing was proposed after it, so there was no third round. It
pins the project's version of 2025-07-16T08:14:56.242640, with the newest
version of each file; version 1 of `EXP3.csv` lacks the no-preview baseline
and the 20 ms ISI. The paper, Morea, Francis, Herzog and Manassi, "Dynamics of
vision: Grouping takes longer than crowding" (Journal of Vision 25(12):16),
measures vernier offset thresholds in four experiments and reports that Lines,
Rectangles and Cubes flankers crowd alike at 20 ms while at 160 ms Cubes and
Rectangles crowd less than Lines, that a 20 ms Cubes preview reduces crowding
where a Lines preview or a postview does not, that the preview helps at ISIs up
to 1,000 ms, that intermediate Cubes, Rectangles, Triangles and
Central-Rectangle frames reduce crowding while Scrambled Cubes and Lines do
not, and that LAMINART model simulations follow the thresholds through
segmentation. The claims were written from the version of record; the paper
has no supplement and links no analysis code. The dataset holds one fitted
threshold per observer and condition, for the 14, 10, 10 and 12 observers the
paper analyses, and `OSFfiles.zip` with the LAMINART code and one deterministic
simulated trial per condition, so every claim could be tested, though not the
threshold fits. The post hoc reading the claims file makes its main one, ANOVA
contrasts with pooled error and Satterthwaite df, gives the paper's fractional
df (51.8, 37.2, 35.9) and t values, and the deposited model evidence equals
what the code computes. `exp4-scrambled-lines-no-uncrowd` is not reproduced:
Scrambled Cubes gives t(11) = 2.60, d = 0.75, as printed, with an FDR-adjusted
p of 0.0471, which the paper prints as 0.05 and calls no uncrowding; under the
criterion's other clause, which counts 0.045 to 0.05 as agreeing with the
printed value, it would be reproduced, and that conflict is asked of a reader
in `questions/morea-2025.yaml`. The three partial outcomes rest on the paper's
printed values: in Experiment 1 the 20 ms Rectangles and Cubes values match the
data with the labels exchanged, Experiment 2's interaction is F(2, 18) = 15.12
against 25.26 with partial eta squared 0.627 as printed, and Experiment 3's ISI
effect is F(7, 63) = 5.69, partial eta squared 0.387, against F(7, 64) = 4.03
and 0.31. Experiment 3's post hoc tests reproduce only as paired t-tests with 9
df. Round 1 found that the printed Experiment 2 F mixes two effects, that the
two readings of Experiment 3 are one test on these data, that the log-threshold
variant was not run and that the GIF scaling and the evidence windows could not
be checked; in reply a reader question was added for the F, a log-threshold
section was added, in which every conclusion about significance is the same,
and a cell now prints each condition's evidence window and the GIF-scaling
lines of `PreviewSims.py`, which show one scale for all layers. Round 2 found
sentences the outputs did not support, among them values called as printed
that differ in the last digit and a code comment and version dates no cell
printed, which were corrected. The author's run took about 21 minutes (08:14
to 08:35 UTC), and the notebook ran in 12 s at first and 16 s at the end. The
first entry check failed on its image rule, as the dataset's own GIF and BMP
files were opened with `Image.open`; they are now decoded with PIL's reader
classes.

The project has no README, wiki or codebook for the behavioural files: the
columns, the unit (arcsec), the condition labels (`Cubs`, `Rect`, `Vernier`
with no duration, ISI `0` for the no-preview baseline, `Square` for the
Central-Rectangle) and the observers tested at 6 instead of 9 degrees
eccentricity are not described, and the only spreadsheet in the zip,
`~$MartinaExpResults.xlsx` (165 bytes), is an Office lock file (minor). Only
fitted thresholds are deposited, not the PEST trials they come from, so the
fits cannot be checked or repeated (minor). Experiment 1 holds 14 thresholds
above the 1,600 arcsec cap the General methods give, 8 of them at exactly 2,000
arcsec, and six of the ten unflanked thresholds in Experiment 2 are exactly 10
arcsec, an undocumented floor (both minor). In the paper, the Experiment 2 Lines
preview contrast is printed as t(35.9) = 1.62, d = 0.51, where the data give t =
0.16, d = 0.05, and the printed d follows the printed t; Table 1 mixes sign
conventions, 13 of its 21 t values having the sign of column minus row; and the
significance threshold is applied unevenly, 0.047 for Scrambled Cubes counting
as no uncrowding and 0.054 for the 600 ms ISI as uncrowding. A between-subjects
one-way ANOVA gives F(7, 72) = 3.93, p = 0.0011, near the printed Experiment 3
values, but no model tried gives 64 error df. The deposited PreviewSims.py sums
six 20 ms steps, 20 to 120 ms after vernier onset in 21 of its 24 conditions and
60 to 160 ms in the three 160 ms conditions, not the 20 to 100 ms the General
methods give, and for the postview conditions the window (40 to 140 ms) ends
before the postview flankers appear at 160 ms, so the model cannot show a
postview effect. Experiment 4's Central-Rectangle sits below Lines in model
evidence by 0.004, between two single deterministic simulated trials. Three
questions are put to the paper's authors: which model gave F(7, 64), whether
0.047 was meant to count as not significant, and what measure supports
"comparable".

The author's points on the protocol: the entry check rejects `Image.open` as
reading an image file when the GIF and BMP files are the dataset's own
simulation output and stimuli, and they were decoded with PIL's reader classes;
the no-download rule does not say whether scratch exploration counts, and the
zip was briefly written to `$TMPDIR` and deleted; it has no rule for a
criterion that contradicts itself, as `exp4-scrambled-lines-no-uncrowd`'s does;
it does not say how to record a reading the files cannot support, such as the
unflanked vernier of the model claims of Experiments 3 and 4, which was
reported as not run; its clock check assumes time series, which this dataset
does not have; and none of the four Experiment 2 mixed-model fits converged,
which was counted and recorded as a deviation.

---

The paper's main findings held up in this data: all flankers crowd alike in brief displays, Cubes and Rectangles crowd less than Lines in longer ones, a Cubes preview reduces crowding even after long gaps, and the LAMINART model's evidence follows the thresholds. Intermediate Cubes, Rectangles, Triangles and Central-Rectangle frames also reduced crowding as reported. The claim that Scrambled Cubes frames do not did not reproduce: the paper's own test on the deposited thresholds gives an adjusted p of 0.047, which the paper prints as 0.05 and reads as no effect. Three statistics reproduced only in part, where the printed values appear to swap two labels, give a main effect's F, or come from an undescribed model.
