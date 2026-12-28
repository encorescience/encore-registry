# o-connor-2022, O'Connor et al. 2022

All 29 claims also use the Allen CCFv3 atlas (`with_inputs`) and are counted
apart, with 9 reproduced, 9 partially reproduced and 11 not reproduced; none is
blocked. 23 outcomes rest on an assumption, among them the seed as a single
pixel, one graph per run and the registration to the atlas. The first
verification round agreed with 27 of the 29 outcomes and gave
`fig4-somatosensory-anesthesia-delta` and `fig5-interneurons-delta` as partially
reproduced where the record had reproduced; the author took both, and five other
outcomes changed because more runs were added. The second round agreed with all
29, and nothing was proposed after it, so there was no third round. It pins
version 0.260909.1523, the only published version. The paper, O'Connor et al.,
"Functional network properties derived from wide-field calcium imaging differ
with wakefulness and across cell type" (NeuroImage, article 119735), images the
cortex of 23 mice with GCaMP in excitatory neurons (SLC, awake and under
isoflurane) or in PV, SOM or VIP interneurons (awake), and compares connectomes,
seed maps, graph measures and power spectra in an infra-slow (0.008-0.2 Hz) and
a delta (0.4-4.0 Hz) band. The claims were written from the version of record
without its supplement or a view of its figures, so the statistics behind Figure
6 were missing and claims on supplementary figures rest on sentences of the main
text; the linked code covers preprocessing only, and 16 details are left open
(O1 to O16). The author projected the CCFv3 to the dorsal surface and registered
each session by two landmarks read by eye, as the paper's 2D atlas has no stated
location. The general structure reproduces: connectomes are alike across groups
and bands (25 of 25 correlations, smallest 0.77), seed maps are bilateral (18 of
18 and 24 of 24 maps), and their range is greater in the infra-slow band.
Within-network connectivity exceeds between-network connectivity in 31 of 31
sessions, but T is 13.7 against 26.73, so `fig3-within-above-between` is partial.
Most seed-map differences do not reproduce. For the somatosensory seed in the
infra-slow band all three signs of the effect of anesthesia are opposite to the
paper's under every choice (+0.117 at the seed), no interneuron type differs from
SLC in the stated way in that band, and SOM and VIP, not PV and VIP, are the
closest pair there. In the delta band efficiency, transitivity and path length
differ with wakefulness as stated and modularity does not, but three of the four
measures also differ in the infra-slow band, where the paper finds no change. SOM
mice differ from SLC in the stated direction throughout, with three of six
comparisons significant, an outcome the record calls fragile (9 of 72
combinations of the open details give partial). In the spectra, delta power is
higher under anesthesia from 0.4 to 2.5 Hz and then reverts, though the return
cannot be told from zero over mice, and SOM and VIP have less delta power than PV
and SLC. Of 48 tests between cell types, 22 are significant with a run as the
observation, 9 with mouse as a random effect and 4 on the means of each mouse.
Round 1 found that 99 of the 226 runs were used without testing the choice, that
the brain mask appeared to admit bone or cement in PV mice, that runs of one
mouse were treated as independent, and that sign-only criteria were graded on
negligible differences; in reply the mask was replaced, mixed-model and
mouse-level tests were added, and two new notebooks decide 21 claims on six runs
per session (96 runs for wakefulness, 135 for cell types), while eight claims
stay on 99 runs, as all 215 full runs would exceed a notebook's time limit. Round
2 found sentences the outputs did not support, an unstated choice of standard
deviation behind `fig7b-cell-types` (with the larger of a pair's two it would be
reproduced) and three missing marks for a choice the outcome rests on, all
corrected. In reply a stricter mask and three shifts of the atlas were run on
six runs per session, and eight outcomes would change under at least one of
them. The graphs have 35 to 37 regions where the paper has 56, and the motion
estimate, median filter and pixel size were not tested against the paper's. The
author asked a reader no questions. The first notebook ran in 41 minutes, about
37 of them streaming, and the three at the end in 47, 40 and 57 minutes; they
were run one by one, as together they take 144 minutes and a command is stopped
at 120, so there is no clean-run stamp for the entry as a whole.

All seven findings about the data are minor. The images of PV04 and PV05 are
turned by about 90 degrees (-88 and -96) from those of the other 31 sessions, and
nothing in the files says so, so an analysis that lays all sessions on one
template without looking would misplace two of the four PV mice. The cyan and
violet series differ by more than 2 frames, and by up to 16, in 13 of 670 pairs,
and with no timestamps the place of the missing frames is not known, so the
violet correction can be off by up to 1.6 s after it. The dandiset holds 25 mice
where the paper reports 23, with 10 SLC mice and not 8: SLC03 is present only
anesthetized and SLC08 only awake, and nothing says whether they were in the
paper's analysis; including them reverses the sign of
`fig7a-wakefulness-infraslow`. 11 of 226 runs are incomplete or short, PV03 has
50 minutes and VIP11 56.5 where the paper gives at least 60, and the four runs
the paper left out for motion are not marked. Subjects have only a species and
an id, with no age, sex or genotype, and the indicator is "GCamp6" for all lines,
so the cell type can be read only from the subject id and the paper. All 1340
series have starting_time 0, and session_start_time equals the time the NWB file
was written in 33 of 33 files, so the recording dates are not given. The imaging
plane's grid_spacing is 0.25 mm, where two landmarks give about 0.0192 mm per
pixel. In the paper, "60 regions per hemisphere" with 56 in total does not fit
the CCFv3, which has 30 areas per hemisphere in these networks, and the same test
(T = 26.73) is printed with p = 1.31e-58 in the Results and 1.35e-60 in the Figure
3 legend. Six questions are put to the paper's authors: whether the 2D atlas,
masks and transforms can be shared and the four excluded regions named, the
filter's order and phase, the unit of observation, Bonferroni family, percentile
and partition behind Figure 6, the bins that normalize the spectra and where the
Figure 7A difference flips and reverts, which four runs were left out for motion,
and how the similarity of the infra-slow spectra in Figure 7B was judged.

The author's points on the protocol: it has no rule for when a subset of a large
dataset is acceptable in place of `too_large`, and the subset was fixed before
seeing results and recorded on every claim; "no embedded numbers" does not say
whether landmarks read by hand are allowed, and they were listed as an input; it
is unclear whether registering to an outside atlas needs a link claim, and none
was added, as no records are matched; the text on `assumed` covers readings of
the paper and not the author's own variants, such as the mask or the choice of
mice, and it was set when either changed the outcome; a reading that cannot be
run, here O2 (a) with 112 nodes, is not covered, and the nearest version was run
and stated; changing one sentence of a conclusion forces a full re-run, which
led to two full runs; and checks outside the notebook may be mentioned but not
supply numbers, so one that turned `fig5-interneurons-delta` partial was recorded
without them.
