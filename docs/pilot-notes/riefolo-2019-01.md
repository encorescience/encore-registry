# riefolo-2019, Riefolo et al. 2019

Six claims reproduced on the dataset, one not reproduced and 31 blocked, all 31
for missing data; the two docking claims, which also use the crystal structure
PDB 4MQT (`with_inputs`), are counted apart and are blocked as
`methods_underspecified`. All seven outcomes that are not blocked rest on an
assumption: the paper gives no test and no definition of a response on an
average trace, so the claims file's rule is used (peak minus SEM above the
highest average plus SEM of the first 3 min), and drug and light times are read
from the paper's figures or, for `fig3a-ipx-light-no-effect`, from unlabelled
shapes on a chart in the workbook. The first verification round agreed with all
40 outcomes, `fig3a-ipx-light-no-effect` then being blocked, but found the
search for light times incomplete; the author's wider search found the chart
shapes and changed that claim to not reproduced (assumed). The second round
agreed with all 40, and no outcome changed after it, so there was no third
round. EBRAINS gives the dataset no version name, and it is recorded as `v1`
with its DOI. The paper, Riefolo, Matera, Garrido-Charles et al., "Optical
Control of Cardiac Function with a Photoswitchable Muscarinic Agonist" (J. Am.
Chem. Soc., doi:10.1021/jacs.9b03505), presents PAI, an azobenzene ligand of the
M2 muscarinic receptor that is active in its trans form and is switched to cis
by 365 nm light and back by 460 nm light, and reports picomolar activation in
HEK cells, slowing of the heart in rats, reversible light control of the heart
rate in tadpoles, and activation with two-photon light. The claims were written
from the version of record with its Supporting Information; the paper links no
code, and its ImageJ and R scripts are not deposited. The dataset holds one
workbook with the one-photon calcium imaging of Fig. 3a to 3d, so the chemistry,
calcium control, rat, tadpole and two-photon claims have no data to
test. The average response to 30 pM iperoxo (IPX) peaks at 1.212 in F/F0 over
130 cells, and trans-PAI gives peaks of 1.132 at 30 pM (8 cells) and 1.178 at
10 pM (7 cells, the authors' example traces); at 30 pM the response comes mostly
from 3 cells of one experiment, and the other 5 alone do not pass the rule.
`fig3bcd-uv-reduces` reproduces on the authors' per-experiment amplitudes (0.0463
to 0.0068 at 10 pM and 0.0376 to 0.0127 at 30 pM), which checks their summary
values and does not recompute them; on the 8 deposited cells at 30 pM the peak
falls under 365 nm but the mean rises (0.029 to 0.045), as the signal recovers
before the 460 nm light, which also qualifies `fig3bc-blue-restores`. All three
time-course types of Fig. 3c appear under each of 36 sets of thresholds, the step
resting on one cell. `fig3a-ipx-light-no-effect` fails in all of 16 rows, the
mean under 365 nm lying 0.070 below the last minute before the light, but the
record says this does not show an effect of light, as the light starts while the
response is fading and the shapes may not belong to the recording. For docking,
two receptor models were tried; the mean affinities are -9.30 to -9.80 kcal/mol
against the paper's -11.5 and -11.8, which cannot be told apart from a wrong
receptor model. Round 1 found that the docking code put coordinates on the wrong
atoms, that the docking had no positive control, that the rise of the mean under
365 nm at 30 pM had to be reported, and that the first IPX recording is not of
untreated cells; in reply the atom mapping was corrected, the statement that
trans-PAI agrees with the paper was withdrawn, and iperoxo was docked back as a
control. Round 2 found sentences the outputs did not support, among them that
the data descriptor cites the 3 pM result, and caveats left out, which were
corrected or added; the author's check of the hydrogen placement then showed
that the statement that iperoxo does not redock in either model was too strong,
as in one model it returns under 3 of 5 other placements. The author asked a
reader no questions. At first the main notebook ran in 12 s and the docking
notebook in about 19.5 min. The EBRAINS Knowledge Graph record timed out on all
three tries, so the file listing, the data descriptor, DataCite and the
registry's own list were used; the entry is locked to Python 3.12, as AutoDock
Vina would not install on 3.13; and an energy minimisation that had turned the
cis ligand into trans was fixed before the final runs.

The last 300 frames (20 min, from 26.4 min) of the seven cells in the Fig. 3C
sheet, titled 28042017_10pM PAI TRANS, are identical to the first IPX recording
of the Fig. 3A sheet for the same cell names, and the sheet does not mention IPX,
so read as titled it shows a large late response to PAI that is a response to
IPX (critical); by the order of the frames these cells had been given PAI before
IPX, so that recording is not of untreated cells. No cell of the workbook, nor
the data descriptor, says when the drug was given or the light was on; the only
marks are an orange bar and a purple and a blue block without labels on a chart
of the Fig. 3A sheet, which put the light at about 5 to 10 and 10 to 15 min where
the published Fig. 3a has it at 10 to 15 and 15 to 20 min, and the bar has the
colour the paper uses for PAI (major). The Fig. 3A sheet is not the published
Fig. 3a: it holds recordings of 20 min (70 cells) and 10 min (60 cells) where the
figure shows one trace of 25 min, and in the figure's light periods the deposited
average falls to 1.017 and 0.990 where the published one lies by eye at 1.05 to
1.10 (major). Traces are deposited for 7 of the 356 cells given 10 pM PAI and 8
of the 293 given 30 pM, and the recordings the descriptor cites as its technical
validation (light without PAI, cis-PAI at 10 and 30 pM, and the M1 receptor) are
not deposited (major). In the Fig. 3A sheet the average and SEM of the first
recording use 60 of the 70 cells while n is given as 70, so the peak is 1.287 in
the sheet and 1.269 over all 70; raw fluorescence in the Fig. 3B sheet is in the
hundreds for the exp_2 cells and in the millions for the exp_5 cells, with no
unit or explanation; and the Fig. 3D sheet has 7 experiments for 30 pM trans-PAI
and 6 under 365 nm where the legend says 6, with no cell counts (all minor).
Three questions are put to the paper's authors: which F0 and which measure give
the amplitudes of Fig. 3d, which recording is shown in Fig. 3a and whether the
blocks mark the light on the first deposited recording, and which rotamers of
Tyr-104, Tyr-403 and Tyr-426 were used for docking.

The author's points on the protocol: the entry needs a version name where EBRAINS
gives none; it does not say whether a claim that can be computed, but whose
condition is not shown to exist in the data, is not reproduced or blocked; it
does not say whether averaging deposited derived values counts as a test, which
was done here and marked as assumed; the severity table has no exact case for the
same data under two labels, which was rated critical; the claims file gives no
times for Fig. 3c, and they were measured from its scale bar; the schema does not
allow `assumed` on a blocked outcome, so those choices are listed as deviations;
the five-seed rule does not cover a blocked claim, and only the paper's three
docking runs per isomer and model were made; and editing the README forces a full
re-run, which the protocol could say.
