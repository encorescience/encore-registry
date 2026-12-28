I wrote both files and changed nothing else; nothing is committed. The dataset has no entry in `targets/dandisets.json` (it is listed only in `targets/zenodo.json`), so the notes carry no CatalystNeuro conversion sentence.

**`docs/pilot-notes/collins-2025-01.md`**

# collins-2025, Collins et al. 2025

Twenty-six claims reproduced on the dataset, three partially, two not
reproduced and three blocked for missing data. Two outcomes rest on an
assumption about which mice the paper left out: `fig2c-vglut3-tph2-decrease`,
that it was SAL mouse d2_3, and `supptable3-ddrn-non-tph2-cfos`, that both the
marked mouse d5_10 and d2_5 were. Both verification rounds agreed with all 34
outcomes (the opening line of the first report miscounted its own table), and
nothing was proposed after the second, so there was no third round. It pins
record 15583892, the only version. The paper, Collins et al., "Increased c-Fos
immunoreactivity in anxiety-related brain regions following paroxetine
discontinuation" (Neuropharmacology 2025, doi:10.1016/j.neuropharm.2025.110541),
counts c-Fos in the raphe nuclei and other anxiety-related regions of 37 male
mice two or five days after 12 days of paroxetine, comparing discontinuation
(DIS) with saline (SAL) and continued paroxetine (CON), and in a separate
drug-naive cohort put on the elevated plus maze (EPM). It reports more c-Fos in
5-HT neurons of the dorsal and ventral DRN, in ventral DRN neurons with both
TPH2 and VGLUT3 on day 2, and in the ventral dentate gyrus on day 2, with no
increase in most other regions. The claims were written from the full text and
the supplement; the paper links no code, and the main figures were not
supplied, so their significance marks remain unchecked. The c-Fos claims could
be tested on the per-mouse values; the two claims on EPM behaviour and the one
that most VGLUT3/TPH2 neurons lie in the ventral DRN could not. The dorsal DRN
increase in c-Fos/TPH2 neurons reproduces with the printed F(2,30) = 23.55 and
is present on day 5 (p = 0.0008 against SAL), and the day 2 increases in the
triple-labelled neurons and in the ventral dentate gyrus reproduce too, the
first under Tukey's test within the day and not over all six cells. In the
ventral DRN the c-Fos count has the printed main effect and means, but DIS is
not significantly above SAL (p = 0.204, printed 0.0382), so that claim is
partial. In the prelimbic cortex CON against DIS is the significant pair
(p = 0.039) and SAL against CON is not (p = 0.153), which makes one claim
partial and one not reproduced. The ventrolateral PAG claim is partial on
CON against DIS at p = 0.0465, and the EPM increase in the ventral dentate
gyrus is not reproduced at p = 0.058 (printed 0.0405); each rests on one cell
of the workbook. The VGLUT3/TPH2 decrease depends wholly on leaving out d2_3:
with all 37 mice p = 0.59, and both outlier readings set before the analysis
give not reproduced. Round 1 asked that this be said, and found that one mouse,
Suppl_9, explains the EPM difference; in reply the author also corrected the
ROUT code to test one more rank, which changed no flag, and put two questions
to a reader in `questions/collins-2025.yaml`. Round 2 found sentences that went
further than the outputs, which were corrected, and in reply each of the 37
mice was left out in turn: without any mouse other than d2_3, F is at most
0.81, against the printed 4.509. The author's session took about 12 minutes and
the notebook ran in 13 seconds. No analysis failed.

In the day 5 sheet the ventral DRN column of c-Fos in VGLUT3-negative TPH2
neurons is sorted by treatment while the animals are not, so 16 of 18 values
stand beside the wrong mouse, 12 of them beside a mouse of another treatment
(critical). Sorted back, all 18 agree with the mouse's other three columns and
the ANOVA gives the paper's F values; DIS against SAL has p = 0.0047 restored
and 0.147 as deposited, and `fig2b-vglut3-negative-increase` was judged on the
restored column. In the day 2 sheet the dorsal DRN c-Fos values appear to be
shuffled between mice within treatments: they are off by more than 30% from the
region's other columns in 10 of 19 mice and by up to 10-fold, which leaves group
means unaffected but not comparisons mouse by mouse (critical). The day 2 ACC
column appears to be sorted by treatment too, as it gives Table 2 only when read
in that order, but nothing else in the record can confirm it, and the claim
reproduces either way (major). The record marks one excluded outlier, DD2_10 of
day 5, while the paper's F values need DD2_5, DD2_3 and DD2_1 of day 2 left out
of some analyses as well (major). Three values are not those behind the printed
statistics (major): Suppl_9 has 91.3 in the ventral dentate gyrus and about 104
in Supplementary Fig. 2e, and changing one PVN cell (44.61 to 21.93) or one
ventrolateral PAG cell (4.94 to 12.65) gives the printed F values; the record
cannot say which version is right. The hippocampal values are described as
c-Fos neurons per mm2 but appear to be mean counts per section, and day 5 vCA3
is on another scale (major). There are no cell counts or values per section, no
VGLUT3 data outside the ventral DRN and no EPM behaviour, which blocks three
claims (major). Two columns in every raphe block carry the same label, the two
day sheets use the same animal names for different mice, and the normalised
block of day 5 leaves the marked outlier out of the dorsal DRN SAL mean for
c-Fos only (all minor). In the paper, the ROUT settings and the way the Tukey
comparisons were formed are not stated, two dorsal DRN rows print 30 residual
degrees of freedom where the F values need 29, the Results describe the
prelimbic cortex differently from the p-value they print, and the EPM test of
the dorsal dentate gyrus prints t(12) = 2.448 where the data and the printed
p = 0.0148 give 2.844. The questions put to the paper's authors are which mice
were left out of each analysis and at what Q, and which comparisons give the
printed Tukey p-values, above all 0.0382 and 0.0017 for ventral DRN c-Fos.

The author's points on the protocol: it does not say whether to test a misfiled
column as deposited or repaired, and the repaired one was used where other
columns prove the order and the deposited one for ACC, with both shown; it does
not say which reading wins when the exclusion the dataset marks and ROUT
disagree on a claim that is not one of absence, and the authors' own mark
decided; for `fig2c-vglut3-tph2-decrease` neither outlier reading in the claims
file gives the printed degrees of freedom, so step 1.6 was used with the Fig. 2
legend and an assumption recorded; the severity table does not cover data under
the wrong subject when group results are unchanged, which was rated critical;
it does not say whether matching the printed statistics may guide a choice of
exclusions, which was done and stated; and it does not name the target list
`targets/zenodo.json`, which the archive notes do.

**`summaries/collins-2025-01.md`**

The paper's main finding, that stopping paroxetine raises c-Fos in serotonin neurons of the dorsal raphe, held up in this data, and in its dorsal part the increase was still present on day five. The day-two increases in serotonin-glutamate neurons and in the ventral dentate gyrus also held up. In the ventral raphe the overall c-Fos count rose against continued paroxetine but not significantly against saline, and no way of forming the comparisons gave the paper's p-values. The reported loss of VGLUT3 from serotonin neurons appears only when one unmarked mouse is left out. Most other regions showed no effect, as reported, but the anxiety-like behaviour could not be tested because the maze data are not deposited.
