# rizza-2021, Rizza et al. 2021

Four claims reproduced on the dataset, four partially, four not reproduced and
one blocked for missing data, `fig6a-burst-frequency-increase`, as the dataset
holds one 10-pulse, 100 Hz EPSP sweep and the paired test over cells cannot
run; the five claims that compare the paper's models with the recordings
(`with_inputs`) are counted apart and all blocked for missing data, and the
seven morphology and circuit claims, on data elsewhere, are blocked as `other`,
as no archive holds them and the registry's check does not allow
`data_missing` on a claim marked elsewhere. Three outcomes rest on an
assumption: `fig6b-burst-delay`, on spikes detected at -30 mV, and
`spontaneous-firing` and `fig2b-isi-peak`, that the 9 firing gap-free cells are
the paper's 9. The first verification round agreed with all 25 outcomes and
gave `fig6a-burst-frequency-increase` and the seven elsewhere claims as blocked
for missing data where the record had `other`; the author took the first and
kept the seven as `other`, with the disagreement recorded. The second round
agreed with all 25, and nothing was proposed after it, so there was no third
round. It pins version v1, the only published version and the one the paper
cites. The paper, Rizza, Locatelli, Masoli, Sanchez-Ponce, Munoz, Prestori and
D'Angelo (Scientific Reports, doi:10.1038/s41598-021-83209-w), records
cerebellar stellate cells (SCs) in mouse slices and reports their passive
properties, spontaneous firing at 16 to 36 Hz with a single ISI peak at 45.4
ms, sag and rebound, a near-linear f-I relation with a slope of 2.79 Hz/pA, a
pause after depolarizing steps that lengthens with current, EPSC facilitation
then depression in parallel fiber trains, and a burst after about 50 ms at 100
Hz, then builds four multicompartment SC models on reconstructed morphologies
and wires them with a Purkinje cell model to study frequency-dependent gain and
filtering. The claims were written from the version of record and its
supplement; the paper links no code, and its models, which it says "will be
made available", have no identifier, so twelve claims cannot be tested;
ModelDB 2018019 holds one SC model on one morphology, not the four, and only
its file list was read. The spike shape reproduces (0.909 ms, 37.71 mV under
eFEL defaults), as do the absence of an amplitude-threshold correlation
(Pearson p = 0.600 and 0.065, though Spearman gives p = 0.037 under eFEL), sag
and rebound in 5 of 5 cells, and the pause growing with current (rho = 0.533,
p = 0.006). The mean spontaneous rate, 25.07 Hz, is within tolerance, but two
cells fire at 2.6 and 53.2 Hz, and they drive the ISI peak to 93.8, 80.0 or
18.5 ms by reading. The f-I relation is linear (R2 0.993 to 0.996) but its
slope is 3.749 Hz/pA; the sag is 6.59 mV against 10.3 while the delay and first
ISI match; at most 6 of 9 Supplementary Table 4/5 features match under one
reading; and of the passive values only Rin (1.211 GOhm) is within tolerance.
In the EPSC trains facilitation and depression hold under all four readings,
the ranking by frequency fails under each, the floor holds only through
Subject06's 200 Hz train, whose first EPSC is at noise level, and "strong"
facilitation is not supported. The burst delay is 12.2 ms by reading (a) and
20.0 ms by (b) and (c), on one sweep of one cell from a degraded recording.
Round 1 found that stimulus detection took the trailing edge of the artefact,
that the EPSC means were set by first EPSCs at noise level, that eFEL was given
the whole sweep and returned no half-widths, and that adjacent ISI maxima were
counted as separate peaks; in reply the onsets were fixed, a second peak window
centred on the response and a 3 SD variant were added, and the half-width became
0.80 ms, still outside, with no outcome changed. Its point that the claims file
misreads the Figure 6B legend went to a reader in `questions/rizza-2021.yaml`,
and was withdrawn in round 2 on the legend's "mean +- SEM (n = 4)", so the
question was removed. Round 2 found sentences the outputs did not support, on
the EPSC floor, a -20 mV rule said to miss no spike where it misses 1 or 2 of
about 2256, and a 30 ms charge window that gives negative capacitances in two
cells, which were corrected, and asked that the two cell-selection outcomes be
marked assumed, which they now are. The author's session took about 45 min, and
the notebook ran in about 3.5 min at first, with peak memory 554 MB, and 3.1
min at the end. A YAML error and the checker's rejection of `data_missing` on
elsewhere claims were fixed before the record.

The dataset holds fewer cells than the paper for three protocols (major): 12
IV cells against 23, 4 cells with 20-pulse EPSC trains against 6, and 1 cell
with 10-pulse 100 Hz EPSP sweeps against 5; the gap-free (9) and CC step (5)
counts match. Every EPSC and EPSP file holds one sweep, where the paper averaged
10 and built PSTHs over sweeps, and single sweeps are noisy (SD 3 to 6 pA), with
several first EPSCs at noise level (major). Nothing says which recordings form
the paper's groups: the firing gap-free recordings give the paper's 9 cells,
but two fire outside its 16 to 36 Hz (major). Subject13's voltage recordings are
labelled pA and hold values from -2079 to +353, which are no membrane potential
in mV and cannot be converted (major; the second round would rate it minor, and
the author kept major). Four CC step files start from -66 to -85 mV while the
stored holding command is 0 pA; the Subject06 file named 100 Hz holds a 200 Hz
train; folder dates differ from some files' recording dates; the data
descriptor disagrees with the paper and with itself on age, pipettes and
acquisition, and says both that models were described and that "No model
simulations were performed"; two IV cells are leaky (318 and 59 MOhm) and raise
the mean capacitance from 7.25 to 11.56 pF; and Subject04's spikes degrade
from a median of 4.9 mV to -21.0 mV a minute before its EPSP sweep, with
nothing marking it (all minor). In the paper, Rs 27.1 MOhm and Cm 6.7 pF give a
time constant of 0.18 ms and an fVC of 0.44 kHz by the printed formula, not
1.2. Four questions are put to the paper's authors: whether the four models and
circuit scripts can be deposited, how spikes were detected for the Figure 6B
burst delay, how each EPSC peak was assigned to its stimulus in Figure 4, and
which recordings form the 9 spontaneously firing cells.

The author's points on the protocol: its rules clash for claims marked
`data: elsewhere` whose data are public nowhere, and the checker rejects
`data_missing` on them, so `other` was used; several criteria ask for a 1 s
window before the step or train where the files hold 228 ms and 158 ms, which
were used with the gap-free rate as a variant; the -20 mV threshold the claims
file calls a standard choice changes the fig6b outcome, and -30 mV was recorded
as an assumption; it does not say how to pick the paper's n cells when the
dataset does not mark them, and a stated rule was used; and pyabf reads only
from a path, so each file was loaded into an in-memory file.

---

In this stellate cell dataset the paper's description of firing mostly holds, some values do not match, and its model and circuit findings could not be tested. Pacemaking, sag with rebound firing, a pause that lengthens with current, and EPSC facilitation then depression in parallel fiber trains were seen, but not the effect growing with frequency. The f-I slope was steeper (3.75 against 2.79 Hz/pA), and the ISI peak was off, driven by two cells the paper may not have used. The burst delay did not match on the one degraded sweep deposited, and the burst frequency increase needs the other cells' sweeps, which are missing. The four cell models and the circuit simulations are not public.

---

The notes don't open with a CatalystNeuro sentence because this EBRAINS dataset has no entry in `targets/dandisets.json`, which lists only DANDI datasets. Nothing is committed.
