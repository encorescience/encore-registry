# lakhani-2024, Lakhani et al. 2024

No claim rests on the dataset alone: all 51 claims of the paper also use the
label table of the paper's code repository (`with_inputs`) and are counted
apart, with 18 reproduced, 11 partially reproduced and 22 not reproduced; none
is blocked. The link claim `session-label-link`, which the author added, that
the table's days match the dandiset's recordings, is reproduced (62 of 62
mice). All 51 outcomes rest on an assumption, that the units of a substitute
spike sort stand for the paper's cells, which the record says its outputs do
not support. The first verification round agreed with all 52 outcomes but
raised problems that bore on them, and 11 outcomes changed in reply. The second
agreed with 46 of the 52; the author kept `overlap-units-robust` as partially
reproduced and `fig3g-ko-responsive-vrc-increase-p16` as reproduced, with the
disagreement recorded, and proposed 10 changes, four of them the verifier's
outcomes. A third round reviewed those 10 and agreed with all. It pins version
0.240917.1434. The paper, Lakhani, Huang, Rodgers and Wenner, "Whisker
deprivation triggers a distinct form of cortical homeostatic plasticity that is
impaired in the Fmr1 KO" (bioRxiv, 10.1101/2024.09.23.614487), records L5/6
units in the barrel cortex of WT and Fmr1 KO mice at P16 and P21, with and
without whisker deprivation, and reports that deprivation raises the response
to the columnar whisker (CW) in WT mainly by recruiting more regular-spiking
(RS) neurons, that this recruitment is impaired in the KO, and that without
deprivation the KO responds less at P16 and has a higher velocity threshold at
P21. The claims were written from the preprint of 24 September 2024 and its
supplement, with the paper's code read for details. The sorted units are not
public, and Kilosort 2.5 with curation in Phy needs MATLAB, a GPU and a person,
so spikes were sorted by an automatic CPU method, which finds fewer units (14
P16 WT L5/6 RS units against 71, 52 P21 WT against 88) and a larger share of
fast-spiking (FS) units at P16; the record says that on this sample a claim not
reproduced does not tell a finding that fails from one that the sample hides.
The lower overall response of the KO at P16 reproduces (9.0 Hz lower, p =
0.004), as do the increases of the overall KO response with deprivation at P16
(6.3 Hz, p = 0.0071) and P21 (5.7 Hz, p = 0.0021) and the fall of the WT
spontaneous rate at P16. The recruitment in WT is not reproduced at P16 (58% to
74%, p = 0.35, against about 45% to 80%) and partial at P21 (18% to 37%, p =
0.04, against 30% to 57%), the overall WT response does not rise significantly
at either age, and the KO increase is not smaller than the WT one at either age.
The share of CW-responsive KO neurons does not rise significantly at either age,
as the paper reports, but with the paper's shares and these unit numbers the
test had little power (0.16 and 0.11). The higher KO threshold at P21 is not
reproduced, and of the six FS claims only the two on the share of CW-responsive
KO neurons are. Few mice carry some comparisons: 12 of the 13 deprived P16 KO RS
units in a barrel come from mouse 230823. Round 1 found that the units were a
different sample, that the spontaneous rate used step 3 only, that the error
term of Tukey's comparison was the author's choice and that the sort settings
were never varied; in reply the spikes were sorted again over every deflection,
the variants were extended to 20, and the form of Tukey's comparison was chosen
on the paper's own figures, where it gives 70 of the 72 printed marks. Round 2
found that the text described another sort than the notebook it was given; the
cause was rounding that depends on the processor, and the sort was rewritten and
run again, which gave a third set of units. The clusters stay fragile: noise of
one part in a million changes 12 of the 49 claims judged on units, among them 7
of the 10 reviewed in round 3. The author asked a reader no questions. An early
script hung for about an hour, three published sorters gave no units or
contaminated ones, one full sort died in development, and the first clean run
failed on a worker start-up error; the final clean run took 22 min at first and
64.5 min at the end, after a run under the default limit of 60 minutes a cell
had failed.

The trial times of three mice do not match their recordings (critical): in
240131 step 3 starts before step 2 ends, in 240209 step 3 ends 591 s after the
recording, and in 240629 steps 2 and 3 are 7.1 s early with nothing in the table
to show it. Adding 203.13, -599.46 and 7.06 s restores a response of 18 to 41
times baseline, and the attempt used these corrections, with a variant that
leaves the mice out. One recording, 221005, is deposited as two files with the
same checksum, so the 63 files are 62 mice (critical, raised from major in round
2). The sorted units behind every figure are not in the dandiset or anywhere
public, so a user must repeat the spike sorting and the curation by hand
(major). Nothing in the files says which mice are Fmr1 KO or were deprived,
which whisker belongs to the recorded barrel, or which channels are in which
layer; all but the layers are in `stim_matrices_for_each_day.mat` of the paper's
code repository (major). The signal is labelled mV but holds microvolts, files
230815 and 230816 have a reference time in 2024 for sessions of August 2023,
every session start time is 01:01:01, and a recording of 2023-07-18 in the label
table is not in the dandiset (all minor). In the paper's code, the label table
holds the same wrong trial times for the three mice,
`missed_spikes_based_on_amplitude.m` returns a position on the plotted fit and
not the share of missed spikes that the Methods limit to 20%, and `csd.m` sets
the source radius to 21.65 um, with which the attempt's layer rule finds no
usable boundary. Four questions are put to the paper's authors: the L5/6 channel
limits of each recording, which ANOVA term and which Tukey error and family were
used and how the WT and KO increases were compared, which test and which units
are behind Table 1, and whether the trial times of the three mice were right in
the published analysis.

The author's points on the protocol: it does not say whether to block or
substitute when the core method cannot run but a substitute can, and the author
substituted and marked every such outcome as assumed; no outcome separates
"differs" from "too few units to tell"; it does not say whether an author may
correct wrong data times, which was done with a critical finding and a variant
without those mice; genotype and deprivation are labels, but the dataset holds
no codes for them, so `with_inputs` was used in place of `with_labels`; authors
may write only link claims, yet dependent claims need `depends_on` and `data`,
and only those fields were added; there is no finding kind for duplicate files,
and `other` was used; ten minutes is not realistic for streaming about 340 GB of
raw signal; and any change of wording in the notebook or README after a run
forces a full re-run.
