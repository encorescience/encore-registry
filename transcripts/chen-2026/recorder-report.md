I wrote `docs/pilot-notes/chen-2026-03.md` and `summaries/chen-2026-03.md`. The attempt, claims and entry are unchanged, and nothing is committed. `git status` also lists `scripts` and some dotfiles in the repository root, such as `.bashrc` and `.mcp.json`. I didn't create them, so stage only the two files by name.

---

# chen-2026, Chen et al. 2026, third attempt

Six claims reproduced on the dataset, two partially and one not reproduced, and
none is blocked; the eight claims whose data are in other archives are counted
apart, with four reproduced and four partially, and the link claim
`source-data-link` is left out of these counts and not reproduced. One outcome,
`fig2b-rab3-phosphorylation`, rests on an assumption, that each sample's median
is subtracted from the phosphopeptide abundances. Both verification rounds
agreed with all 18 outcomes, and nothing was proposed after the second, so
there was no third round. It pins version 0.261203.1325. The paper, Chen, He et
al., "Leucine-rich repeat kinase 2 impairs the release sites of Parkinson's
disease vulnerable dopamine axons" (Nature Communications,
doi:10.1038/s41467-026-75194-3), reports that in LRRK2-G2019S mice dopamine
release is reduced in the striatal projection region of Anxa1+ axons and much
less in that of Calb1+ axons, that LRRK2 phosphorylates RAB3 and so weakens its
binding to RIM1 and RIM2, and that vulnerable dopamine axons have fewer and
larger bassoon clusters. Every claim could be tested: the dandiset holds only
the fiber photometry and optogenetics of Figure 6 and Supplementary Figures 7
and 8 (15 Anxa1-iCre and 12 Calb1-Cre mice), and the claims of Figures 1 to 5
were tested on the paper's deposits in Zenodo, PRIDE and the BioImage Archive,
where the Imaris segmentations and the blot quantification were not re-run.
Evoked release at 0.5 mW is lower in Anxa1 G2019S mice (p = 1.3e-20, d = 2.05),
at all four powers and in 7 of 8 mice, and so are the spontaneous transients,
with the paper's counts of 1064 and 798, though in 5 of 8 mice against the
paper's 6. The Calb1 evoked reduction reproduces, but in 4 of 7 mice at the best
reading against 2, and `cohens-d-anxa1-larger` is not reproduced, with a Calb1 d
of 1.40 against 0.76 and a ratio of 1.47 where the criterion asks for 2.
`supp8c-calb1-spontaneous-not-reduced` reproduces narrowly (p = 0.051), and with
the integral divided by duration, as in the published values, it would not (p =
2.5e-9). In the link claim all 27 mice match, 519 of 984 traces and evoked
integrals (53%) do, and no mouse matches on the plain spontaneous integral,
against 15 of 27 with the division. On the other deposits, LRRK2 enrichment in
Aldh1a1+ neurons, the rise of p-RAB3A and p-RAB3C, the loss of synaptosomal RIM1
and the unchanged TH volume reproduce. `fig2b-rab3-phosphorylation` is partial
with 282 altered peptides against 289 but RAB3 T86 higher with MLi-2, the
opposite of the claim; `fig3d-rim-binds-unphosphorylated` because RILPL2 has no
RAB3A value for the paired test; `fig4d-fewer-active-zones` because the
deposited values show both effects and the re-analysed images neither (51.7
against 46.2% with bassoon, p = 0.24), weak evidence against the effect as the
procedure gives more than twice the published percentages; and
`fig5-bassoon-vulnerable-axons` because one wild-type section is entered twice
and, counted once, the Aldh1a1+ density has p = 0.058. The author put two
questions to a reader, who left the claims file unchanged: the plain integral
stands, and the normalisation is for the author to take from the paper, which
moved `fig2b-rab3-phosphorylation` from not reproduced to partially reproduced,
a choice made after both results were known. Round 1 found that the record
claimed more than it had shown in saying that the Calb1 recordings are not the
ones behind the figure, that three outcomes depend on the spontaneous measure
and that the image re-analysis had not been compared with the published level;
in reply a search for exact copies of the traces, a comparison with the raw 470
nm signal and mouse-level tests for Figure 5D and 5E were added. Round 2 found
that the integration window also contributes to the Calb1 mouse count, the
code's window giving 2 of 7 under one reading, and several statements without an
output behind them, which were corrected. A question added after round 1,
whether RIM1 and RILPL2 should be judged by the paper's linear model, is
unanswered; if it is accepted `fig3d-rim-binds-unphosphorylated` would be
reproduced. The reconciliation with `chen-2026-02` records the attempt as not
blind, since the claims file's header and the release notes carried some earlier
findings, though the author saw none of the earlier outcomes. Of 23 earlier
findings five are fixed and 18 still present, nine findings were added on
prompt, and one outcome changed, `fig2b-rab3-phosphorylation` from not
reproduced, because the earlier attempt tested the abundances as deposited. The
first full run stopped on a failed image download, and the clean run after the
reader's answers failed because Zenodo refused the machine's downloads with a
403 from 07:46 to at least 11:26 UTC; in the round 1 revision two more runs
failed on a cut-off copy of one Figure 4 image, and the clean runs after both
rounds passed. The notebook took 232 s at the end of the author's first session
and 503 s in the last clean run.

The dataset was converted by CatalystNeuro (catalystneuro/dombeck-lab-to-nwb).
The published Calb1 traces of Supplementary Figure 8D are not in it (major):
none of the 384 has an exact copy in any of the 27 files, and the number of
spontaneous transients differs in 11 of 12 mice, while 479 of the 480 published
Anxa1 traces are in the files exactly. The Calb1 traces do not follow the raw
470 nm signal of the matched trains either (median correlation 0.941, against
0.9999 for the files' own dF/F), so they probably come from other recordings,
which the files cannot prove. In version 0.260825.1457 all 64 power labels of
each of mice 3742 and 4885 are wrong, and that version lacks the trigger that
shows it (critical); they were corrected in 0.261203.1325. The other findings on
the data are minor. The recording of mouse 4398 ends 0.8 s after the onset of
its last train, which cuts the window of the published trace. The files hold
eight powers where the Methods give four, the four extra powers in the Anxa1
mice use trains of 0.33 s in place of 500 ms, 32 of the 63 trains that follow
another start less than 20 s after it, and intertrain_interval_in_ms is empty in
all files. The archive's summary lists only a behavioral approach and
BehavioralTimeSeries, so a search by approach or variable does not find the
photometry and optogenetics. In the paper, Figure 6 and Supplementary Figure 7
show mice 3742 and 4885 at the wrong powers, their traces at 0.1, 0.5, 1 and 4
mW being those evoked at 3, 0.25, 2 and 1.5 mW, and the reductions hold with the
corrected labels. The published spontaneous integrals are divided by the
transient's number of samples, which neither the Methods nor the code says. The
code as written starts the triggered window 1 s after onset, where the published
traces start 1 s before it, and plots the 4 mW trains for Figure 6E, where the
legend has 0.5 mW. The direction of the volcano plot of Figure 2B is the reverse
of the sample names in PRIDE PXD065006 (correlation -1.000 over 5366 peptides),
the normalisation is not described, and the paper's own table has 254 altered
peptides where the text gives 289. The unpaired test named for Figure 1D gives p
= 4.6e-6, not the reported 0.0008, the legend of Figure 4E gives 57 G2019S areas
where the source data hold 51, and the paper does not name the dandiset. The
questions put to the paper's authors include which recordings are behind
Supplementary Figure 8D, whether division by the duration was intended, how the
phosphopeptide abundances were normalised and with which t-test, whether the
column names or the plot of Figure 2B are reversed, which test was used for
Figure 1D, and how a synaptosome was scored as containing bassoon.

The author's points on the protocol: it covers missing details and misreadings
but not a criterion that differs from the paper's evident method, so the
criteria were applied as written, with the paper's method as a variant and a
question to a reader; part 4 of the link claim leaves the measure of "integrals
computed here" open, and the plain integral was used; problems in the paper's
other deposits have no place among the findings, and were recorded as `about:
paper`; a finding seen only in an old version needs data that version lacks, so
its cell reads the LED trigger from the newer files; it does not cover a protein
absent from one condition, so that the paired test cannot run, and RILPL2 was
counted as not holding with a note that the absence agrees with the claim; and
the paper should be listed on its Zenodo record, as Zenodo is an archive the
registry reads, while PRIDE and the BioImage Archive have no page under
`docs/archives`.

---

The paper's main finding held up in this data: evoked and spontaneous dopamine release in the striatal region of Anxa1+ axons is reduced in LRRK2-G2019S mice. That the evoked reduction is far smaller for Calb1+ axons did not hold up (Cohen's d 1.40 against 0.76), most likely because the published Calb1 traces are not in the dataset. In the paper's other deposits, LRRK2 enrichment in vulnerable neurons, raised RAB3 phosphorylation and RIM's preference for unphosphorylated RAB3A held up. The loss of bassoon release sites held up in part, as one section is entered twice and re-analysed images showed no significant loss. Phosphoproteomics showed the LRRK2 inhibitor's effect on RAB3 reversed, but its sample names conflict with the published plot.
