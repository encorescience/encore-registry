# briquet-2022, Briquet et al. 2022

36 claims reproduced on the dataset, two partially reproduced, none not
reproduced and two blocked, both for missing data. Six outcomes rest on an
assumption: `suppfig1-no-mrna-in-ko`, that a Cq of 43.9 to 45 is no
amplification and that the scale is that of the deposited sheet;
`fig2a-mrfp-two-photon`, on where the granule cell layer ends;
`fig4b-sepsc-interval-ko` and `fig4e-mepsc-interval-ko`, on what the K-S test
was run on; `fig5c-sepsc-frequency-rat`, that the frequency table is right where
the event counts of the curves disagree with it; and `fig6j-calcium-human`, that
the ANOVA is a repeated measures one. The first verification round agreed with
39 of the 40 outcomes and gave `fig2a-mrfp-two-photon` as reproduced with low
confidence where the record had partially reproduced; the author took it, after
finding that the first box for the granule cell layer had missed an object 11.0
um across. The second round agreed with all 40, and no outcome was proposed
after it, so there was no third round. It pins record 6372562. The paper,
Briquet, Rocher, Chatton et al., "Activation of lactate receptor HCAR1
down-modulates neuronal activity in rodent and human brain tissue" (Journal of
Cerebral Blood Flow & Metabolism, doi:10.1177/0271678x221080324), maps HCAR1
expression in mouse brain and human cortical samples from epileptic patients,
and reports that the agonist 3Cl-HBA lowers synaptic event frequency in mouse,
rat and human neurons, and firing and calcium spiking in mouse and human ones,
with no effect on synaptic events or firing in granule cells of HCAR1 KO mice.
The claims were written from the full text and the supplement, without the
panels of Figures 1 to 6, as the article's PDF was not available; the paper
links no code. The record holds the values behind the figures and example
images, so the claims were tested on the authors' values per cell or sample, and
by eye for the images; event detection could not be checked. sEPSC frequency
falls to 63.97% of baseline in WT mice (P = 0.0087), 72.77% in rats (P = 0.018)
and 62.54% in human neurons (P = 0.000099), and stays at 102.97% in KO mice (P =
0.50). `fig2b-mrfp-immunostaining` is partial because a diffuse band above the
CA3 pyramidal cells is as strong as the cells or stronger, and
`fig6a-three-high-temporal-samples` because the three highest human samples
average 8.35 times the others but their region is not given. The claims that
HCAR1 levels do not correlate with age or gender and that sEPSC kinetics do not
change are blocked. Human firing (26.67 to 23.50 APs) has P = 0.035 on the
paired t test the legend names and 0.062 on a Wilcoxon test, and its differences
fail the normality test by which the paper says it chose its tests. Round 1
found that the search for patient data was incomplete, that the KO mRNA outcome
rested on an unstated assumption and that the binned K-S test gives an upper
bound on P, the wrong direction for the KO claims; in reply the search was
extended, the assumptions were stated and the intervals were placed at random in
their bins, which gave P below 0.05 in 2 of 1000 draws for sEPSCs and in none
for mEPSCs. Round 2 found statements the outputs did not support, among them
that nothing marks the extra row of the human amplitude table, and these were
corrected or narrowed. Zenodo refused access (HTTP 403) throughout the second
revision, so the entry was not run again: the cells added in reply to round 2
have no output on the real data, and the conclusions rest on the numbers of the
previous run. One question went to a reader in `questions/briquet-2022.yaml`,
whether Figure 2(a) needs labelled cells or only signal. The author's work took
about 30 minutes, and the notebook ran in 1.9 minutes at first and 106 s after
the first revision. A parallel download that hit Zenodo's request limit, a
failed check on `imread` and an indexing error in the first full run were fixed
on the way.

The event counts read back from the rat cumulative curves disagree with the
frequency table for cells 4 (6.2 against 15.3% of baseline) and 8 (201 against
148%); on those counts the rat sEPSC frequency is 76.0% of baseline with P =
0.095, and the files cannot settle which source is right (major). The human
sEPSC amplitude table has eight rows for seven cells, and the eighth, 87.652, is
the mean of the other seven; the paper's SD (20.2) and P (0.13) are those of the
eight numbers, where the seven cells give 21.8 and 0.18. This was rated critical
and lowered to major, as it has not been shown that the row is unlabelled; if
the raw rows show no label, the rating should go back to critical. The 17 human
qRT-PCR samples have a number only, with no region, age or gender, and the
workbook links to a file with sheets of patient data that is not deposited
(major). There are no recordings, event lists or fluorescence traces, nothing on
sEPSC kinetics and no passive properties of the KO mouse cells (major). Rat
cells 10 and 11 have the same amplitude to seven digits, 73.53623% of baseline,
with different frequencies, so one may be a copy of the other (major). The other
findings on the data are minor. The age sheet has 5, 6 and 6 samples at P7, P14
and P31 where the Methods give 3, 3 and 6, in two unlabelled blocks that differ
in level, and the second block alone gives P = 0.043 where all samples together
give 0.959. Two washout values in the organotypic calcium table, 7 and 6, look
like two-digit values that lost a digit. No table of cells names the animal,
patient, slice or experiment in a column of numbers, and the 107 organotypic
cells have only 75 distinct rows. No rheobase value is a multiple of the 50 pA
step of the Methods, `f06_c_002` is a second copy of a workbook under the number
of a CSV, the calcium values and the x axis of the curves have no unit, and the
2-photon metadata give objective 20 for the dentate gyrus and CA3 where the
Methods name a 40X objective for all. In the paper, the data settle three places
where it disagrees with itself: n is 13 and not 7 in Figure 5(e), P is 0.0009
and not 0.009 in Figure 4(f), and 0.54 and not 0.0049 in Figure 5(d). The
printed WT mRNA level of 2.8 is on the scale of the deposited sheets, which the
paper does not state. The questions put to the paper's authors are what the K-S
tests were run on, and on which cells for Figure 6(d), as no reading gives the
printed 0.0005; whether the human calcium ANOVA was a repeated measures one with
the Geisser-Greenhouse correction, which gives the printed 0.013 where an
ordinary one gives 0.051; above which Cq a transcript was taken as absent; and
which source is right for rat cells 4 and 8.

The author's points on the protocol: the entry check rejects `imread` even when
the images are the dataset, and needs an exception for image data; the protocol
does not say how to back claims judged by inspection with numbers, and regions
and thresholds chosen by eye were added and recorded as the author's own; it
gives no guidance on how reproduced differs when only the authors' derived
values exist; the criterion for the three high samples does not say which
outcome applies when one half cannot be tested, and partially reproduced was
used; the claims file's rule that any Cq counts as found contradicts the paper's
"KO: 0" for the same samples, and both were shown and the paper's assumed; no
severity example covers a summary row left among the data, which was rated
critical as closest to one unit deposited as two; and the Zenodo guide does not
mention HTTP 429, for which two parallel reads with waiting and retries were
used.
