# kim-2024-combinatorial, Kim et al. 2024, second attempt

One claim partially reproduced and 36 blocked, 34 for missing data and two,
the network models, as `methods_underspecified`; none reproduced or not
reproduced. The first verification round agreed with 36 of the 37 outcomes
and gave `fig6-rnn-reuses-cd` as blocked (`methods_underspecified`) where the
record had not reproduced; the author took it. The second round agreed with
all 37, and nothing was proposed after it, so there was no third round. This
is the second attempt on the paper, under pilot-20 like the first,
`kim-2024-combinatorial-01`, and like it pins version 0.240912.1925, the
version the paper cites. The paper, Kim et al., "A combinatorial neural code
for long-term motor memory", images ALM in GP4.3 mice over months as they
learn a tactile delayed-response task, its contingency reversal (contexts 1,
2, 1' and 2') and an auditory version, and reports that lick-direction
selectivity and the delay coding direction (CD_Delay) are stable within a
context, reorganize in a new context and are reactivated when an old context
returns, and that an amplifying feedforward (AFF) network, unlike an RNN,
behaves this way. The claims were written from the version of record in
Europe PMC (PMC11735397), whose display equations were lost in extraction,
with the authors' MATLAB code at commit 221be13; no figure was read. In the
cited version every trial outcome flag is false and no file records a
session's task context, so none of the imaging claims could be tested, and
the home-cage training logs, photoinhibition sessions and orofacial videos
behind the behavioural claims are not in the dandiset. The cohort claim is
partial: 14 mice as reported, but 76 fields of view against 78, and the
Suite2p mean images show that each label is one field of view (233 of 233
sessions closest to a session of their own label), so the shortfall is not in
the counting. The mean imaging span per mouse is 96.86 days against the
Methods' 95.86, so the sessions in the files differ from the paper's for at
least one mouse, which the files cannot name. The RNN was re-implemented:
with readout entries of s.d. 1/sqrt(N) the mean dot product of CD_Delay in
contexts 1 and 2 is -0.112, and over five readout scales it runs from -0.186
to 0.805, meeting the criterion's 0.8 bound only at the smallest, 0.1/sqrt(N);
as the paper gives no scale, the claim is blocked. The AFF network cannot be
built without its equations. Round 1 found that the RNN result turned on the
unstated readout scale and that the main reading did not give activity that
follows the output, as the Results describe, and that the field-of-view count
rested on labels never checked; in reply the sweep over readout scales and
the comparison of mean images were added. Round 2 found sentences the outputs
did not support, on the runtime, on footprints read through pynwb, on the
stimulus field of the later versions and on how well the imaging span fits,
which were corrected, and it rated the imaging plane finding minor where the
record had major; the author took that. The reconciliation with
`kim-2024-combinatorial-01` was blind: all 37 outcomes are the same in both,
all 11 earlier findings are still present, and three this attempt had not
reported (the reordered fluorescence matrices, the constant trial columns and
the session metadata) were checked in a new notebook and added on prompt. The
earlier record has no verifications, so its critical finding has not been
reviewed by a verifier in either attempt. The notebook ran in 34 min at first,
with peak memory 1 GB, 52 min after round 1 and 42.0 min after round 2;
nothing failed.

Every fluorescence and neuropil matrix holds the right values in the wrong
order (critical, found on prompt): each is the frames x ROIs matrix of version
0.260213.1642 transposed and reshaped, so a row holds consecutive frames of one
ROI, shown in the first session of each of the 14 mice; it is fixed in
0.260213.1642. In the cited version every trial outcome flag (HitR, HitL,
ErrR, ErrL, NoLickR, NoLickL, LickEarly) is false on all 71,870 trials of the
233 files (major); 0.251008.1146 fills them in all files but the 31 of
BAYLORJH035, and 0.251010.2006 in all 233. No file in any version records a
session's task context or a trial's pole position or tone (major): the
stimulus field says tactile for all 233 sessions in the cited version, though
the paper reports 8 fields of view imaged in the auditory task. The ROI
footprints' voxel_mask_index is stored as uint8 and wraps at 256 (major), so
pynwb returns an empty footprint for 751 of 1,639 ROIs in one file; the index
can be rebuilt in 202 of 233 files and not in the other 31, and the paper's
co-registration across days runs on these footprints. Five trial columns
(CueTime, PoleInTime, PoleOutTime, GoodTrials and PhotostimulationType) are
missing from colnames, so pynwb does not show them (major), and in 52 sessions
from 6 mice the pole enters at 2.57 s, a second later than the 1.57 s of the
other 181. The fluorescence series start at 0 s at 6 Hz but hold only the
imaged trials' frames, while the trial times keep the gaps between trials, so
trials can be matched to frames only through an undocumented frames per trial
array (major). GoodTrials and StimTrials are true and PhotostimulationType is
1 on all 71,870 trials, though the paper describes no photoinhibition during
imaging (major). The imaging plane is V1 at 600 nm in every file where the
paper gives ALM and 920 nm, fixed in 0.260213.1642; two BAYLORJH122 files have
380 and 489 trials in the table against 364 and 455 imaged; the files hold 76
fields of view against 78; the fluorescence series carries the neuropil
series' description; and session_start_time is the conversion date, with one
age per mouse that differs between versions (all minor). One question is put
to the paper's authors: the equations and training settings of the RNN and the
AFF network, with the scale of the RNN's readout weights.

The author's points on the protocol: pinning the cited version blocks nearly
every claim while a later version holds the outcome flags, and the cited
version was pinned with `fixed_in` recorded; `data_missing` is defined as not
public anywhere, though the outcomes are public in a later version, and it was
used with the notes saying so; the clock check needs trial types the cited
version lacks, and it was run on the newest version; the severity table puts
data filed under the wrong area under critical, where a uniform placeholder
contradicted by the dandiset's own description was rated major; and no `data`
value fits a simulation claim, so the default was kept.

---

None of the paper's main findings could be tested in this data. Its central result, that lick-direction coding in ALM stays stable within a task context, reorganizes after a contingency reversal and is reactivated when the old context returns, needs trial outcomes and task contexts that the cited version does not hold. The faster relearning and photoinhibition results need home-cage data that are not in the dandiset. The network models' equations are missing from the text read and no code is published, and a re-implemented RNN's result turns on a readout scale the paper does not give. The one claim tested on the data, the imaging cohort, partly matched: 14 mice, but 76 fields of view against 78.
