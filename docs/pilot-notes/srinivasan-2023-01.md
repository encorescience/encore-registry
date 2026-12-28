# srinivasan-2023, Srinivasan et al. 2023

Twenty-five claims reproduced on the dataset and seven partially reproduced,
with none not reproduced and none blocked; `figb-mouse-more-variable-than-fly`,
which also uses the fly recordings (`with_inputs`), is counted apart and
reproduced. Also apart are the 16 claims on data elsewhere (`data: elsewhere`),
11 on the fly recordings on Zenodo (doi:10.5281/zenodo.8166598), with four
reproduced, five partially and two not reproduced, and five on simulations of
the paper's circuit model, with three reproduced and two not reproduced, and
the link claim `mouse-odor-name-link`, which the author added and which
reproduced. Seventeen outcomes rest on an assumption, 14 of them on the
smoothing and baseline of the mouse dF/F, which the paper does not give. The
first verification round agreed with 47 of the 50 outcomes and gave
`mouse-fig2g-overlap-low` and `fly-fig6abe-learning` as partially reproduced
where the record had reproduced, and `mouse-figf-mixed-reliability` as
partially reproduced where it had not reproduced; the author took all three.
The second round agreed with all 50, and nothing was proposed after it, so
there was no third round. It pins version 0.220928.1306, the one the paper
cites. The paper, Srinivasan, Daste, Modi, Turner, Fleischmann and Navlakha,
"Effects of stochastic coding on olfactory discrimination in flies and mice"
(PLoS Biology, doi:10.1371/journal.pbio.3002206), images piriform cortex cells
in mice and Kenyon cells (KCs) in flies over repeated odor trials, and reports
that few cells respond reliably and many unreliably, that reliability, response
size and overlap between odors lie on a continuum fit by Gamma distributions,
that reliable cells decode odors better, that extended training in a learning
model raises the contribution of unreliable cells to telling similar odors
apart, and that noise in the winner-take-all circuit can produce this code. The
claims were written from the version of record, its supplement and the authors'
R code on figshare. All could be tested, except that the motion half of
`mouse-fig8-motion-negligible` lacks the registration shifts, which caps that
claim at partially reproduced. The first run, on F minus 0.7 times neuropil as
the claims file then asked, gave 27 reproduced, 17 partially and 6 not
reproduced over the 50 claims. The author asked a reader whether the trace
should be dF/F, the reader amended the criterion before round 1, and 14
outcomes changed, 11 of them to reproduced. The smoothing (a Gaussian of SD 1
frame) and the baseline (a running minimum, then maximum, over 271 frames) were
found by matching the paper's single-trial sizes in S12 Data, to a median
relative difference of 1.1e-05, so agreement in mouse 164 is partly built in;
the four mice of Table E had no part in the choice, and all 16 of their
percentages are within 10%, against none without smoothing. In mouse 164, 3.41%
of cells are reliable and respond and 8.70% are unreliable and respond in a
trial, against 3.3 and 8.7, and 57 of the 69 printed mouse values are met. In a
window before the odor 6.7% of cells per trial already count as unreliable,
against 13.2% after onset with the same threshold frames, and none as reliable,
so many unreliable responses may be noise. LDA identifies 0.600, 0.200 and
0.450 of test trials from reliable, unreliable and all cells with the code's
single split, which reproduces `mouse-fig5e-lda-accuracy`, but the decoder sets
cells outside a class to zero in test trials too, and with shuffled odors
reliable cells still reach 0.510, so this is no evidence that they carry more
odor information; in the fly they reach 0.481 against 0.571 observed.
`mouse-fig5f-lda-auc` is partial on one value, 0.706 for all cells against a
limit of 0.704. In the fly the 2.33 SD rule of the Methods and the p-values
deposited with the recordings give different responses: with the rule none of
the six values of Table D is met and `fly-fig2-gammas` is not reproduced, and
with the p-values all six are met and that claim would be partial. In the
circuit model 32 to 70% of the best single-synapse parameter sets (at most 700
per circuit) have the 15 to 30% noise from APL to KCs that the paper reports,
and with several synapses 95 of 3,188 successful sets on the first circuit have
no APL noise, all with KC noise, so both claims on APL noise are not
reproduced. Round 1 found the leak in the decoders, the disagreement of the two
fly rules, a tie hidden in the fly learning gains, and that the species
comparison uses unlike size measures; in reply shuffled-odor nulls, an explicit
tie test and like-for-like sizes were added, and with the threshold subtracted
in both species, over significant trials, the fly is the more variable (CV
0.766 against 0.757). Round 2 found sentences that the outputs did not support
or that left out these results, which were corrected, and two missing
assumption flags, which were added. Three questions are with a reader in
`questions/srinivasan-2023.yaml`: whether odors paired with themselves may
settle `mouse-fig2g-overlap-low`, whether the part on four or five later
responses belongs in `mouse-figf-mixed-reliability`, and which size applies to
the fly in the species comparison. In the first revision Zenodo refused the
download with status 403 from about 05:20 to 08:55 UTC, so the fly notebook
failed and its new analyses had not run when that revision ended; their output
was in place for round 2, and at the end the three notebooks passed in 275 s
(mouse), 67 s (fly) and 842 s (model).

The ten odors have no names: the odor series holds the codes 1 to 10 with the
description "no description", and they could be matched to the paper's names
only through the single-trial sizes in S12 Data (major). The imaging plane of
all five mice has the location V1, although the recordings are from piriform
cortex, so a search by brain region would misfile them (major, fixed in version
0.230720.2001). The frame shifts from motion registration are in neither
version; the newest adds a video of mouse 164 that is already motion corrected
and has 14,704 frames where each plane has 10,880. The raw imaging series
points to a TIFF file on a local drive that is not in the dandiset, and the
newest version does not hold the raw frames either. The iscell flag leaves out
four of the paper's cells, so mice 164, 7 and 9 have 284, 145 and 208 cells
where the paper has 285, 147 and 209 (fixed in 0.230720.2001). The time of the
odor within a trial is not labelled, and the onset at 10 s was taken from the
paper; the undescribed series flow steps up at that time. The ages do not agree
with the dates of birth and session dates: mice 164 and 163 are given as 16
weeks and are 28 and 31 by the dates, mice 7 and 9 as 24 and are 39 and 37, and
mouse 8 as 73 and is 50. The wavelengths, indicator and microscope of the
imaging plane are template values, and the fluorescence is stored as ROIs by
frames with one timestamp per frame and an ROI reference that lists all 531
ROIs of mouse 164 for every plane (both fixed in 0.230720.2001). The
fluorescence unit is given as lumens, and flow and wheel have no description,
with the unit TBD in the cited version (all minor from the frame shifts on). In
the paper, 10 of the 14 odor pairs with a low AUC in S9 Data are odors paired
with themselves; the Results give 2,500 successful single-synapse parameter
sets and S1 Text 1,290; and the fly deposit lacks recording 110107_2, which the
legend of Figure 6 names. Five questions are put to the paper's authors:
whether the recovered smoothing and baseline are the steps they used, how the
fly p-values were computed, which learning model, parameters and odor pairs
gave Figure 6, how many random circuits were drawn and whether their parameters
or seeds can be shared, and whether the species comparison was meant to use
unlike sizes.

The author's points on the protocol: a criterion can fix a method that the
paper's own data contradict, and it was kept, with the other trace shown and a
reader asked; the author may add only link claims, yet the claims that depend
on one must list it in `depends_on`, which was added to eight claims; those
eight now need odor names but are not marked `with_labels`; a link claim is
written after the match is found, so its criterion cannot be blind; some
criteria have no partial case; the five-seed rule does not say how to treat
random circuits, and several were run per claim, with the full grid on one; the
local-path check flagged a folder name inside a remote archive; and the rule on
author deposits is hard to apply to the fly data, which were deposited for this
paper but are not in `papers/datasets/srinivasan-2023.yaml` and were listed
under `inputs`.
