I've written the notes to `docs/pilot-notes/gonzalez-2026-02.md` and the summary to `summaries/gonzalez-2026-02.md`. No other file was changed. The summary is 119 words by `wc`, and the outcome counts match `readme_row.py` (19, 14, 3, 1).

---

# gonzalez-2026, Gonzalez et al. 2026, second attempt

Nineteen claims reproduced on the dataset, fourteen partially, three not
reproduced and one blocked, `ed10d-odor-specificity` as
`metadata_insufficient`. The two claims on the Allen Visual Coding Neuropixels
sessions (`data: elsewhere`) are counted apart and are blocked as `too_large`,
for computing time and not for access. Twelve outcomes rest on an assumption,
among them the four that use fits on part of a session, which keep the whole
session's number of dimensions, and eight are marked seed sensitive. The first
verification round agreed with 34 of the 39 outcomes and gave
`fig1g-rotation-within-vs-across` and `ed6-cca-same-rotation` as partially
reproduced where the record had reproduced, `ed5c-hippocampus-rotates-more` and
`ed17d-ca1-ca3-aligns-after-maze` as partially reproduced where it had not
reproduced, and `fig4e-peer-prediction` as reproduced where it had partial; the
author took all five. The second round agreed with all 39, though it held that
`too_large` is the wrong reason for the Allen claims, which the author kept as
the one the protocol prescribes, and there was no third round. The attempt was
made blind to the first (gonzalez-2026-01), and the reconciliation found it
blind. It pins version 0.260319.2023. The paper, Gonzalez, Voroslakos et al.,
"Subspace communication in the hippocampal-retrosplenial axis" (Nature, 2026),
applies partial canonical correlation analysis (pCCA) to Neuropixels 2.0
recordings of CA3, CA1 and RSC in mice on novel and two-maze tracks, in odor
sessions and in sleep, and to SiNAPS recordings of DG, CA3, CA2 and CA1. It
reports that the same cells weigh heavily in several communication subspaces,
that subspaces with different partners are rotated against each other, that
subspace members support the CA1 manifold, and that maze subspaces reactivate
in post-maze sleep. The claims were written from the accepted manuscript
without figure images; the published code covers the pCCA and not most
analyses. All ten cell counts are within tolerance when RSC units not labelled
narrow interneuron are counted (1171 CA1, 676 CA3 and 708 RSC in the novel
maze). Weight magnitudes correlate for every pair of subspaces (Neuropixels CA1
r = 0.53), the Gini medians fall from CA3 0.490 to CA1 0.412 to RSC 0.351, and
weights correlate across mazes at R = 0.419 against 0.46, outside the tolerance
under two of the other seeds. `fig1g-rotation-within-vs-across` passes only
when a half-window is compared with the whole session that contains it (42.9
against 73.0 deg, p = 0.021); separate halves fail. A comparison added in round
2, with halves that do not overlap and have their own dimensions, supports the
paper (56.1 against 72.8 deg, p = 0.0005), but it was chosen after the claims
file's readings were seen and decides no outcome. `ed5b-ca3-rsc-rotation` fails
under every reading. CA1 and CA3 lead RSC in time, but CA3 does not lead CA1.
In `fig1i-rnn-rotation` fixed networks learn worse in 10 of 10 sessions, but
loss does not fall as rotation grows, and the networks explain about 1% of the
variance or less. Cross-maze correlations drop below those within a maze for
all three pairs. Members fire more in every region, but they burst more in RSC
too (p = 0.013), lie deeper in CA1 only, and superficial CA1 cells are not
favoured for odor (p = 0.55). Members keep the manifold better than non-members
and predict downstream cells better, though from CA3 to CA1 they do not beat
position in 2.5 cm bins (p = 0.30). The subspace correlation rises after the
maze in NREM for both pairs, but also for CA1-RSC in ripples (p = 0.043), and
two of the four pre-maze t values are within tolerance. No reading of
`fig5d-replay-and-subspace-correlation` shows a relation between replay score
and subspace correlation. `ed15-sorting-quality` fails on refractory violations
in CA1 and CA3, weak evidence, as the paper's own CA3 test (p = 0.005) fails
the criterion too. Against the first attempt, 13 claims blocked there were
tested here, and six tested in both changed: `fig2d-cross-maze-generalization`
from partial to reproduced, `fig1g-rotation-within-vs-across`,
`ed5c-hippocampus-rotates-more` and `fig5b-post-sleep-reactivation` from
reproduced to partial, and `fig3b-members-burst-more` and
`fig5b-pre-sleep-near-zero` from not reproduced to partial. Round 1 found that
the reading `fig1g-rotation-within-vs-across` rests on is biased low, that the
RNNs learned almost nothing, and that the temporal index of
`ed14c-subsampled-members` is inflated when cells are nearly silent, as UMAP
gets the bins in time order. Round 2 found that the conclusions of notebooks 3
and 4 quoted another run than the outputs beside them, and that trials were
cited without an output; in reply the thread number behind the drift was fixed,
and all sessions were run with rows in random order, where the temporal index
holds at the 50th and 75th percentiles and not at the 25th. The entry was too
slow for the author's sessions: the first handover failed because notebook 1
was stopped at 54 minutes and had no executed copy, and no session completed a
run of the full entry, which was left to the workflow. The author's first
times were 30, 44, 28 and 30 minutes for the four notebooks, and after round 2
notebooks 3 and 4 took 83 and 85 minutes side by side.

In M05_ses-20240731 position and speed run about 6 s behind the spikes and the
LFP (critical): decoding position from spikes gives a median error of 24.4 cm as
deposited and 9.9 cm with the behaviour moved by 6 s, the other 14 maze sessions
are aligned, and the file has no note of it; the analysis moves the clock by
5.75 s. In the four odor sessions the stimulus table names every odor "Odor 1"
and holds three identical rows per onset, so no analysis by odor is possible
(major). The three two-maze sessions carry the description of the novel-maze
sessions and no mark of the change of maze, and can be found only from a gap of
128, 119 and 22 s in the position timestamps (major). In the three SiNAPS
sessions x_position_probe equals y_position_probe for every unit, so one
coordinate is missing (major). The ripple table of M01_ses-20240312 holds 97
ripples where a detection in the LFP finds 713, and that of M01_ses-20240313
1804 against 3365 (major). The other findings on the data are minor: the
position of M05_ses-20240729 is in metres and that of the other sessions in
centimetres; all 15 maze files give a conversion of 0.01 with the unit
centimeters, which makes the track about 1 cm long; the label "Pyramidal Cell"
gives 207 novel-maze RSC cells where the paper's 708 include wide interneurons;
each maze of the two-maze sessions holds 14.1 to 29.0 minutes of position where
the legend gives 30; the odor files hold no respiration, inhalation or valve
times; and no file holds a trials table. All twelve findings of the earlier
attempt are still present, seven of them added here only when the reconciliation
prompted them. In the paper, the pre-maze CA1-CA3 ripple correlation is called
not different from zero while its printed statistics are S(9) = -4.56, P =
0.001; the burst interval is 6 ms in the Results and 9 ms in the Methods, and
the RNN is trained for 500 epochs in the Methods and 200 steps in the legend;
the spreads of the cell counts equal the standard error without saying so; and
the code smooths with a standard deviation of 2.5 ms where the Methods give 10
ms. Four questions are put to the paper's authors: what each half-window
subspace was compared with, whether the analysis code beyond the pCCA can be
shared, whether the sleep subspaces had a surrogate test of their own, and
which form of Hill's refractory violation measure was used.

The author's points on the protocol: the tool runs notebooks one after another,
which no longer fitted the time, so one-notebook copies of the entry were run in
parallel; any edit calls for a full rerun, and the conclusions were inserted
into the source and executed copies afterwards; the handover stops at the first
missing notebook and was run on a temporary copy without notebook 1; many claims
share the same surrogates, which were drawn once from the first claim's seed;
five seeds are costly with surrogates, so these use every fourth time bin and
`ed12-subsampled-weights` reuses the first seed's thresholds; some criteria say
"under a reading" and others do not, and where they did not and the readings
disagreed a partial outcome was recorded; it does not say whether to correct
wrong data in a file, and the clock was corrected and recorded as a deviation;
and no category fits a claim blocked for lack of time, so `too_large` was used
for the two Allen claims.

---

Most of the main findings on communication subspaces between CA3, CA1 and retrosplenial cortex held up: the same cells weigh heavily across subspaces, subspaces generalize poorly between mazes, member cells fire more, preserve the CA1 manifold and predict downstream cells better, and maze subspaces reactivate in post-maze NREM sleep. The rotation between CA1 subspaces held only in part, because the paper does not fully describe its within-subspace comparison. Hippocampus-specific bursting, deep-layer membership and the RNN result also held in part. The link between replay and subspace correlation did not reproduce, in an analysis the published code does not cover. Deep CA1 recruitment in visual contexts, which needs separate Allen Institute data, was not tested for lack of computing time.
