# gaucher-2020, Gaucher et al. 2020

Eight claims reproduced on the dataset, six partially, one not reproduced and 38
blocked, 37 for missing data and one, `fig1cd-example-field`, for insufficient
metadata. Thirteen outcomes rest on an assumption, that the deposited flag `idx`,
which the files do not define, is the paper's selection of frequency-sensitive
neurons; `fig4c2-global-gradient-double` and `fig4c3-peak2-not-ordered` also
assume that best frequency (BF) enters the correlations in Hz. The first
verification round agreed with 51 of the 53 outcomes: it gave
`fig1cd-example-field` as blocked where the record had partially reproduced, and
held that the block of `fig5s4bc-all-neurons-local` was not established, as a
deposited figure of mouse curves had not been opened. The author blocked the
first, decoded the curves and changed the second to reproduced, and moved
`fig5s4a-all-neurons-class-proportions` from blocked to partially reproduced. The
second round agreed with all 53, and nothing was proposed after it, so there was
no third round. It pins version 68505, whose 31 files are identical to those of
68502. The paper, Gaucher, Panniello, Ivanov, Dahmen, King and Walker,
"Complexity of frequency receptive fields predicts tonotopic variability across
species" (eLife, doi:10.7554/elife.53462), images neurons in the primary auditory
cortex (A1) of ferrets and mice with two-photon calcium imaging, sorts their
frequency response areas (FRAs) into single-peaked, double-peaked and complex,
and reports that BFs scatter more, locally and around the global tonotopic
gradient, as FRAs become more complex, that response strength and pairwise
correlations differ between the classes, and that mice have more single-peaked
neurons than ferrets but equivalent local heterogeneity once hearing range and A1
length are accounted for. The claims were written from the version of record and
its supplementary statistics, without its figures; the authors' Matlab scripts
are inside the deposit and were read by the author. What could be tested is the
ferret BF maps and the peak counts of both species. Single-peaked neurons vary
least within a field under all 72 readings, but no reading puts all three means
within tolerance: the scripts' own computation gives 1.23, 2.28 and 2.97 oct/mm
against 1.34, 2.16 and 3.05, the first missing its limit by 0.007. BF rises toward
the dorsal end in all three classes, with |r| of 0.455, 0.342 and 0.287 in Hz
against 0.40, 0.46 and 0.32, all outside tolerance, and with each ferret's means
taken out nothing is left of the gradient for single-peaked neurons (r = -0.033,
p = 0.57). Scatter around the gradient is 0.781, 0.960 and 1.316 octaves for
single-peaked, double-peaked and complex neurons, and both claims on it
reproduce. In octaves `fig4c2-global-gradient-double` would be reproduced and
`fig4c3-peak2-not-ordered` would not. The distance between the two peaks does
change along the axis (absolute r = 0.217, p = 0.0016, against 0.13), so
`fig4s2-peak-difference-not-ordered` is not reproduced; the paper calls it
unordered although its own p is 0.046. Over all neurons, sensitive or not, 45.06%
of mouse and 24.17% of ferret neurons are single-peaked, and mean local scatter
rises with complexity in both species, for mice on the authors' own distances
read from their curves, where the step from single-peaked to double-peaked is not
significant (p = 0.1). The claims on response strength, reliability, bandwidth,
signal and noise correlations, the microelectrode recordings, the control traces
and frequency-sensitive mouse neurons are blocked. Round 1 also found that the
choice between Hz and octaves was not stated, that the 20 neurons flagged beyond
the paper's 693 could move the closest results and that the global gradient comes
largely from differences between ferrets; in reply Hz was stated as adopted
before the tests, and removing 20 flagged neurons at random was shown to bring
all three means of `fig2c-local-variance-by-class` within tolerance in 31 to 40%
of draws and `fig4c4-global-gradient-complex` in 44 to 53%. Round 2 found
sentences the outputs did not support, among them that the
`fig4s2-peak-difference-not-ordered` effect came largely from one ferret, which
were corrected, and asked that the flag be recorded as an assumption. The
author's work took about 20 minutes, and the notebook ran in 12 s at first and
53 s at the end. One full run failed on a string-escaping mistake in a print
line, which was fixed.

The neuronal responses are not in the deposit (major): every analysis in the
scripts loads toneData_<animal>_full.mat, named 33 times, and no such file is
there, though the readme says the deconvolved imaging data are provided and the
archive page says the code reproduces all the main figures. Without them there
are no mouse BFs or sensitivity flags, no response strength, reliability,
bandwidth or pairwise correlations, and no non-deconvolved or
neuropil-contaminated data. The microelectrode recordings of Figure 2F are absent
too, though the readme says single-unit activity is provided (major). The ferret
BFs stored in the globalCoord files are not the ones behind the authors'
deposited figures: they differ for 1265 of 3595 neurons, in every field of five
ferrets and one field of a sixth, and nothing in the files says so (major). The
flag `idx`, the only record of which neurons are frequency sensitive, has no
definition and marks 713 of the 3604 neurons where the paper has 693 (major). No
file says which imaging field a neuron belongs to or how wide a field is; for
ferrets the fields can be recovered from the recorded depth and the widths from
the deposited cumulative curves, for mice neither can (major). The automatic peak
count agrees with the final class for 55.7% of the ferret neurons used, where the
paper says 83%; nothing links the ferret names in the files to the paper's
ferret numbers, so the example field of Figure 1 cannot be identified; goodAreas.m
lists three fields for Elsa, of which only two were inspected by eye; and the
recorded depths of the 32 ferret fields have an SD of 36.2 um where the paper
gives 26.83 (all minor). The deposited script computes Spearman's correlation
where the paper says Pearson's, and the authors' curves divide by field widths of
320 and 400 um where the Methods give fields of 200 x 200 to 300 x 300 um. In the
paper, the printed correlations with position are negative for single-peaked
neurons and positive for the other two classes, while in the data all three have
the same sign; the local BF variances of Figure 2C are given in octaves but are
octaves per mm; and ferrets 3 and 7 are placed on the template by different
images in the Methods and in Figure 4, figure supplement 1. Three questions are
put to the paper's authors: whether `idx` is the paper's selection and why it
marks 713 neurons and not 693, which named ferret is ferret 1 and which field is
Figure 1A, and whether the correlations of Figure 4C were computed in Hz or in
octaves and are Pearson's or Spearman's.

The author's points on the protocol: the Dryad guide says notebooks read the
staged path, but the entry check rejects literal `/tmp/` paths, and the path was
built from parts, which the check does not catch; it forbids reading figures from
files, but the deposit's vector figures are the only source of peak 2, and their
per-neuron points were decoded and this disclosed; a claim that depends on a
blocked claim should be blocked, but `fig5s4dg-all-neurons-global` depends on one
blocked only for its mouse half, and it was tested; there is no outcome for a
two-species claim when only one species is available, and these were blocked with
the available half in the notes; it does not say which version of a variable to
use when the deposit holds two, and the stored BFs were chosen before any claim
result, with the BF tests repeated on the plotted ones; `assumed` covers methods
the paper leaves open, not undefined data columns, and the sensitivity flag was
at first recorded as a deviation; and the double-peaked gradient claim must use
the reading of the single-peaked one, where neither reading matched, which was
settled from the authors' script.
