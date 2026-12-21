# bianchi-2022, Bianchi et al. 2022

Five claims reproduced on the dataset and two blocked, both for missing data;
`fig6-cells-differ-dbl-range`, which also uses the traces of laboratory 1 cell
203030003_R in ModelDB 266900 (`with_inputs`), is counted apart and partially
reproduced, and of the eight claims on the paper's model (`data: elsewhere`)
two reproduced, one partially, one not reproduced and four are blocked as
`methods_underspecified`. Five outcomes rest on an assumption: the four that
run the deposited model on the value of `qt` in can2.mod, which the file never
assigns, `fig8-ion-concentration-change` also on the initial ion
concentrations, and `fig6-cells-differ-dbl-range` on the currents over which
the DBL ranges are compared. The first verification round agreed with 15 of
the 16 outcomes and gave `fig6-cells-differ-dbl-range` as partially reproduced
where the record had reproduced; the author took it. That round would have
blocked the four model claims as `data_missing`; the author kept
`methods_underspecified`, as the protocol does not allow `data_missing` for
data elsewhere, and the second round accepted that. The second round agreed
with all 16, and nothing was proposed after it, so there was no third round.
It pins v1, the only published version, and reads ModelDB 266900 from its
GitHub mirror at commit 259055e, identical to version 18 apart from
desktop.ini. The paper, Bianchi, Migliore, Vitale, Garad, Pousinha, Marie,
Lessmann and Migliore (Biophysical Journal 121, 644-657), records CA1
pyramidal neurons of mice in two laboratories under current steps and reports
that the depolarization baseline (DBL), the minimum voltage between spikes,
rises with current in every neuron, by up to +60 mV from rest, together with
the spike threshold, while the first AP's amplitude does not change; that
conventional models cannot reproduce this; that a model with an
input-dependent dynamic shift of reversal potentials and channel kinetics fits
two cells and predicts shifts that imply a local change of about 20 mM in Na+
and K+; and that without DBL the model filters out the theta component of a
theta-burst synaptic input. The claims were written from the version of record
and both supplements; the figures could not be rendered. The dataset holds the
7 laboratory 2 cells (35 ABF files, 350 traces). The counts, the input
resistance from the 50 pA step (159.2 MOhm against 141.6 +/- 25.95) and the
uncorrected resting potential (-68.00 mV against -67.4) reproduce, the DBL
rises with current in all 7 cells under every reading, the largest DBL
depolarization is 57.14 mV, the first AP's amplitude does not differ between
150 and 400 pA (p = 0.080 for peak voltage, p = 0.629 for AP_amplitude), and
the threshold rises in all 7 cells, by 9.6 to 24.9 mV. Spikes were found by a
20 mV prominence, as the claims file's -20 mV crossing fails in cell 170529_2,
whose DBL rises above -20 mV; eFEL's detection, shown as a variant, gives the
same outcomes. With `qt` set, the deposited model's DBL is within 2.45 mV of
cell 203030003_R's at the 6 currents with a DBL, but it fires 2 more spikes at
0.3 and 0.35 nA, so `fig5-dynamic-model-fits-two-cells` is partial; the
Figure 7 shifts hold at the step's end, while with the maximum over the step
the Ca2+ kinetic shift (9.34 mV) exceeds Na+'s (8.96 mV). Figure 8 is not
reproduced: at 0.35 nA the model implies a Na+ change of 4.6 mM and a K+
change of 14.2 mM from the laboratory 1 solutions, not about 20 mM, and all
four readings of the initial concentrations give the same outcome; both rounds
noted that the expected values fit a K+ shift of about 65 mV, the top of cell
170518_4e's range, so the test on 203030003_R cannot pass. The DBL ranges of
the two modeled cells differ by 2.0 mV over the currents where both have a DBL
and by 5.7 mV over each cell's own currents, and the faster-firing cell has the
larger range under every reading. The laboratory comparison and the 10 mV
threshold shift of Figure 3A lack laboratory 1 data, and the conventional,
shifted, persistent Na+ and synaptic models are not deposited and their
parameters not given. Round 1 also asked whether the events of 170529_2 near
-22 mV are full APs, which a new cell showed (peaks of 17.2 to 26.7 mV), and
the check found one split AP in 170518_3a counted twice; round 2 found four
imprecise sentences, which were corrected. The comparison with the paper's
Figures 5 and 6 was not done, as the figures could not be rendered. The
author's session took about 40 minutes, and the two notebooks ran in about 1
and 1.6 min at first, with peak memory under 0.3 GB, and 75 s and 109 s at the
end. Nothing failed in the final runs.

The 32 laboratory 1 cells (226 traces) that the paper pools with the
laboratory 2 cells in Figures 1 and 2 are not in the dataset, as its
description says, nor in any other public deposit except seven traces of one
cell in ModelDB 266900, which blocks the comparison between laboratories and
the threshold shift of Figure 3A (major). The ABF files hold one channel, the
membrane potential, with no injected current, command waveform or protocol, so
each sweep's current is taken from the Methods as k times 50 pA; the responses
fit that order, with the spike count growing with the sweep index in 34 of 35
files (minor). The data descriptor gives the slicing solution as 6 mM MgCl2 and
1 mM CaCl2 at 303 to 306 mOsm/L, where the Methods give 1 mM MgCl2 and 2 mM
CaCl2 at 301 to 304 mOsm/L (minor). The resting potentials range from -75.5 to
-60.2 mV over the 35 sweep series (cells -75.2 to -60.8 mV), uncorrected, where
the Methods and the descriptor give -74 to -62 mV (minor). The traces carry no
junction potential correction, and no file is a copy of another. The paper's
"cell 170518_4e" is the file of the fifth repeat on cell 170518_4, and the
traces of its cell 203030003_R are named 20303003_R in ModelDB. In the
deposited model, can2.mod divides by a variable `qt` that it never assigns, so
the model as deposited gives NaN from 0.05 ms in NEURON 9. Four questions are
put to the paper's authors: which `qt` their runs used, the initial Na+ and K+
concentrations behind Figure 8, the eFEL settings of the spike threshold, and
over which currents the DBL ranges of Figure 6 are compared. Two questions went
to a reader in `questions/bianchi-2022.yaml`: whether Figure 8's expected
values belong to cell 170518_4e, and whether the claims file's 500 ms step for
the model should read 400 ms, as ttt.ses sets it.

The author's points on the protocol: no blocking reason fits a `data:
elsewhere` claim whose model is deposited nowhere, and `methods_underspecified`
was used; the claims file's standard spike detection fails in cell 170529_2,
and detection by prominence was used with eFEL's as a variant; it has no step
for deposited model code that cannot run as published, and every plausible fix
was run with the outcomes marked as assumed; the archive guidance to read files
into memory does not fit pyabf, which takes only a path, and its reads were
patched; and the rule to record the first listed reading in `measured` does not
say what to do when only the second matches, and for fig7 the step-end reading
was recorded.
