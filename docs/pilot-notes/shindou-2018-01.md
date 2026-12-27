# shindou-2018, Shindou et al. 2018

Seventeen claims reproduced on the dataset, three partially and six
blocked, all six for missing data; none was not reproduced. The three
partial outcomes rest on an assumption, and each would be reproduced
under another reading shown in the notebook: `fig3b-skf-reduces-ltd`
and `fig3c-nas-blocks-ltp` on the averaging window taken as the Methods'
window, and `fig4e-dopamine-2s-ltp` on which cells are the nimodipine
control. The first verification round agreed with all 26 outcomes, with
the block of `fig5d-theta-stimulation-releases-dopamine` provisional until
the Figure 5 workbook was shown in full, and the second agreed with all
26; nothing was proposed after it, so there was no third round. It pins
version 1, the only version. The paper, Shindou, Shindou, Watanabe and
Wickens, "A silent eligibility trace enables dopamine-dependent synaptic
plasticity for reinforcement learning in the mouse striatum" (Eur J Neurosci,
doi:10.1111/ejn.13921), records D1 and D2 medium spiny neurons in mouse
striatal slices and reports that pre-post spike pairing depresses EPSPs
in D1 but not D2 neurons, that this depends on L-type calcium channels
and comes with a supralinear spine calcium increase, and that with the
depression blocked by nimodipine, dopamine uncaged 2 s after pairing, but
not at -2, 0 or +4 s, causes potentiation. The claims were written from the
published full text without its figures; the one supplement supplied is the
peer review history, and the paper links no code. The dataset is four Excel
workbooks of per-cell values with the authors' SPSS output pasted beside
them, not the recordings, and the attempt tests those values. The Figure 1c
claims reproduce with the paper's t and P (D1 pre-post -32.28%, P = 0.00011),
the calcium nonlinearity ANOVA gives the printed F(1,20) = 20.17 as the
interaction, and the claims on nimodipine, APV, the rectification index,
the hyperpolarization by uncaged dopamine and the cortical stimulation of
Figure 5f reproduce, the index only when tested on its absolute values.
Some of these are weak evidence: `fig3c-apv-spares-ltp` has 4 cells, one
of which rises by 236%, and in `fig5f-cortical-stimulation-bicuculline`
two of seven recordings show release. SKF 81297 gives -16.21% against the
paper's -12.1 +/- 3.1%, still less depressed than control (P = 0.021); NAS
leaves no significant potentiation, but its group does not differ from the
one without NAS (P = 0.126); and dopamine at +2 s gives +27.19%, as printed,
but P = 0.054 against the six control cells of the Figure 4 file, and 0.015
against the 8 nimodipine cells of Figure 3a. The two Figure 4f claims, on
uncaging without nimodipine, the two Figure 2b claims, the voltammetry of
uncaged dopamine and the theta stimulation of Figure 5d are blocked, though
the deposited ratios agree with the pattern of Figure 2b. Round 1 found
that the time origin of the "20-30 min" label was weakly supported, that
no NAS window was established as the Methods' window, that the Figure 4e
outcome depends on the control group and that the search for missing data
was incomplete; in reply the dependences were stated, every window was
tabulated, and every text cell, block of numbers, picture and chart was
listed. Round 2 found sentences the outputs did not support, which were
corrected, and led to two more minor findings. The author's run took under
30 minutes, and the notebook ran in 12 s at first and 14 s at the end. The
first record failed the check because outcomes lacked their notebook and
cell, which was fixed.

Four sets of measurements are not in the dataset: the dopamine uncaging
without nimodipine (Figure 4f), the calcium signals behind the nonlinearity
ratios (Figure 2b), the voltammetry of uncaged dopamine (Figure 4b) and the
theta stimulation (Figure 5d), which blocks six claims (major). The EPSP
after pairing is averaged over windows that differ between sheets (20-30,
18-28, 15-25, 12-15 and 11-20 min), some sheets give no window, and none
says from when the times count; the SKF 81297 group changes by -16.21,
-12.06 or -10.73% and the NAS group by 19.50, 12.47 or 2.37% depending on
the window (major). The other data findings are minor. EPSPs are given only
as percent of baseline, with no values in mV, and the baselines deposited
value by value hold 14 to 18 values per cell, 12 in the uncaging experiment,
where the paper's 10 min at 0.05 Hz would be 30. Two of the six control
nonlinearity values of Figure 3e differ from those of the same spines
in the Figure 2 sheet. The five sulpiride cells are labelled 1uM, 100nM,
sul/sch and, for two, nothing, where the paper gives 0.5 uM. No file names
the animals, and the nimodipine group has 8, 9 and 6 cells in three sheets
with no way to tell which are shared. A fifth cell of the APV, SKF 81297
and nimodipine group has a baseline and no value after pairing, the control
values pasted beside the SKF 18-28 min values are not those of Figure 1c,
some labels follow an earlier figure numbering, and the Figure 4 workbook
has a chart linked to a workbook that is not deposited and a formula showing
"#REF!". In the paper, the P values and degrees of freedom printed for Figure
4e and 4g are those of tests against seven constants of 100, not against the
control cells, so the +2 s comparison is printed as t(12) = 2.16, P = 0.009
where the deposited cells give t(11) = 2.16, P = 0.054. The six group tests
of the Figure 3d legend use a 12-15 min window, where the Methods give 10
to 20 min after pairing, and the +4 s mean of Figure 4g is -4.74% in the
files and printed as 4.7%. Two questions are put to the paper's authors:
from when the window times count, with why SKF was averaged over 18-28 min
and which NAS window is the Methods' one, and which cells are the nimodipine
control of Figure 4e and 4g, with whether the P of 0.009 was meant to be
against them.

The author's points on the protocol: it does not say what to do when the
dataset itself shows which test the paper ran, which was recorded as a
deviation and not an assumption; it has no rule for a printed value that
comes from a method other than the one in the Methods, and the criterion
was followed with the paper's choice as a variant; it does not cover author
statistics pasted in the data, which were used only to trace where a printed
number came from; it has no category for a published test against constants
entered as a control group, recorded as `paper_inconsistency`; a problem that
concerns both the data and the paper had to be recorded as two findings; the
rule that a `finding-` cell loads only what it needs sits awkwardly with a
shared loader, which was made to read each workbook once, when first needed;
the checker requires a notebook and cell for every tested claim, which the
protocol's list of record fields does not say; and pictures embedded in the
workbooks could not all be opened without writing to disk, so they were
looked at only as coarse in-memory renderings and no values were taken
from them.
