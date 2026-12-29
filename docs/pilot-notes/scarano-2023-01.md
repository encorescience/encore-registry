# scarano-2023, Scarano et al. 2023

Twenty-two claims reproduced on the dataset and four partially, with none not
reproduced and none blocked; the six claims on the antennal lobe model, whose
code is on GitHub (`data: elsewhere`), are counted apart, with five reproduced
and one partially. Five outcomes rest on an assumption:
`fig1b-iaa-increases-stinging` and `fig1b-low-geosmin-suppresses-iaa-stinging`,
that the paper's sample is the 288 dyads of the days on which all six odour
groups were tested; `figs1f-mixture-below-sum`, that the additive expectation is
(IAA + Geo) / IAA; and `fig3a-glomeruli-19-36-geosmin-concentration` and
`fig3b-geo3-changes-iaa-response`, that the 3 s stimulus is frames 31 to 60, as
the README defines it. Both verification rounds agreed with all 32 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1, the only version. The paper, Scarano, Deivarajan Suresh, Tiraboschi,
Cabirol, Nouvian, Nowotny and Haase, "Geosmin suppresses defensive behaviour and
elicits unusual neural responses in honey bees" (Scientific Reports), reports
that geosmin at 10^-6 lowers the stinging that isoamyl acetate (IAA) evokes
while 10^-3 does not, that the antenna's response
(EAG) to geosmin grows with concentration, that projection neurons respond to
geosmin at 10^-6 in many glomeruli and hardly at 10^-3, and that a model
explains this by a broad receptor profile. The claims were written from the
version of record, its figures and its supplement; no analysis code is linked
for the stinging, EAG or imaging data. All six stinging claims reproduce: 14.6%
of dyads sting with mineral oil, 50.0% with IAA, 25.0% with geosmin 10^-6 added
(FDR p = 0.026) and 43.8% with 10^-3. On all 324 dyads the tests still hold, but
the control (13.0%) and the 10^-6 mixture (20.6%) leave the tolerance. Seven of
the eight EAG claims reproduce; `figs1c-most-bees-reduced` is partial, with 16
of 24 bees reduced against the paper's 18 and three tied by the file's rounding.
In the imaging, `fig3a-geosmin-broader-than-floral` is partial, as geosmin has
14 responding glomeruli but two floral odours have 6 where the paper allows 4,
and a higher bar (1.79%) would meet the criterion;
`fig3a-geosmin-high-response-vanishes` is partial, as the mean response falls to
a ratio of 0.441 but is smaller in only 6 of 10 glomeruli; and glomerulus 19 has
t = 8.81 against the printed 12.1, which frames 30 to 60 would give (12.12).
`fig3a-geosmin-low-response-map` reproduces on weak evidence, since eight of the
nine glomeruli not listed also pass its peak test, and the similarity across
bees (median correlation 0.720) rests on glomeruli 28 and 36 (0.071 without
them). The imaging differences are significant only without correction: none
survives FDR over the 19 glomeruli of a comparison (smallest corrected p 0.22).
The model was rewritten in numba, as PyGeNN 4 is not on PyPI.
`figs7-overlap-sets-interaction` holds only with k2 at 0.003 kHz, and
`fig4e-model-patterns-like-imaging` is partial because the strongest tenth of
the glomeruli lose 36 to 45 Hz with geosmin 10^-3 where the criterion asks for a
gain; with the strongest 3 or 5 it would hold in ten of ten runs. The criterion
ranks glomeruli by IAA alone where the paper names both odours, and a reader is
asked about this in `questions/scarano-2023.yaml`. Round 1 raised that cutoff,
the averaging frames, the weak peak test and the EAG ties; in reply a table of
gain by rank, per-bee differences for glomeruli 43 and 27 and the p of every
printed t were added. Round 2 found sentences the outputs did not support, among
them that neighbouring windows were shown for five imaging claims where they
were not; these windows and the receptor reset variant of figs7 were then run,
and no outcome changed. The final clean run of the author's session took 31 s,
29 min and 18 min for the three notebooks, and a hung entry check cost one hour.
In the second revision the first full run failed, as the 100-odour notebook
passed the 60-minute limit on a slower machine; the simulator was made faster
with identical results in the comparisons made, and that notebook then took 56
min.

Glomerulus 43 is in 4 bees (5, 9, 11, 14), while the paper's test for it has
t(6), so 7 bees; a glomerulus 27, which the paper does not name, is also in 4
bees (6, 9, 11, 13), and bees 9 and 11 have both labels, so it is not 43 under
another name. Neither count is explained, and the data cannot show whether the
labels or the paper's numbers are wrong (major). The other findings on the
dataset are minor. The stinging file has 324 dyads where the paper has 288; the
36 extra ones are from 14, 17, 18 and 19 August 2020, when only the control, IAA
and IAA + Geo 10^-6 groups were tested, and nothing marks or explains them. Only
averages over the ten repetitions are deposited for the EAG and the imaging,
without the EAG traces, the single trials or the side of each antenna. The EAG
amplitudes are rounded to three significant digits, so the paper's count of 18
of 24 bees can only be bounded (16 to 19). The imaging file lacks the response
of bee 13, glomerulus 27, to Geo 10^-6 and has 1719 rows where the README says
1720. The README also gives 1 s periods where the curves have 3 s, codes
Response as 1, 2 and 2 where the file has 1, 0 and -1, names the mixtures
differently from the file and counts 325 dyads. In the paper, the Methods give
48 bees per group where the legend and the file give 48 dyads, stinging with IAA
+ Geo 10^-3 is 40% in the text and 43.8% in the file, k2 of the model's geosmin
is 0.003 kHz in the Methods and the code and 0.03 kHz in the Results, several
printed imaging p-values are larger than their printed t gives, and
Supplementary Fig. 1a marks the EAG to geosmin 10^-5 as significant where the
text does not and the data give p = 1. In the code, the receptor counts printed
in `figure2.ipynb` agree within 1% with the rewrite only if all receptors are
reset when the odour stops, which the Methods do not describe, and the averaging
window of `figure3.ipynb` runs from 0.6 s before to 2.4 s after odour onset
where the legends say the average is over the odour. Five questions are put to
the paper's authors: which dyads were used and why the 36 were left out, which
frames were averaged, over which tests the FDR correction was made, what
threshold counts as a response, and how the additive value treats the solvent
response.

The author's points on the protocol: the long-literal pattern of `entry.py
check` can hang, and stalled for an hour on a list of 15 six-digit numbers;
rewriting the paper's code when it cannot be locked is not covered, and was
recorded as a deviation; one rule calls a claim reproduced if any reading
matches while another asks for one reading as an assumption, and the first was
used only for readings the criterion names; the protocol asks for five seeds
where some criteria ask for ten runs, and ten were used there; values tied by
rounding have no rule, and `figs1c-most-bees-reduced` was called partial with
the possible range given; any text edit forces a full rerun, 47 minutes for one
sentence, which hashing only the code cells would avoid; and three claims share
the same model runs, so the seed was taken from the claim that defines them.
