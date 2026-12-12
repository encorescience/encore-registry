# padilla-coreano-2022 again, Padilla-Coreano et al. 2022

Three claims reproduced, one partially, one not reproduced and 41 blocked, 25
as metadata insufficient and 16 for missing data; no outcome rests on an
assumption. This is the second attempt on the paper, run blind and then
reconciled with `padilla-coreano-2022-01`, and like the first it pins version
0.260311.1727, the published version. Both verification rounds agreed with 45
of the 46 outcomes and gave `ed5c-rewards-not-different` as partially
reproduced where the record has blocked; the author kept blocked, as the body
weight correlation, one of the criterion's two parts, cannot be tested at all,
and recorded the verifier's view. Nothing was proposed after round 2, so there
was no third round. The paper, Padilla-Coreano, Batra, Patarino et al.,
"Cortical ensembles orchestrate social competition through hypothalamic
outputs" (Nature 603, 667-671), records mPFC neurons with a wireless logger
while two cagemates of known tube-test rank compete for a reward, and reports
that an HMM-GLM decodes behaviour from mPFC multi-unit activity, that neural
trajectories and SVM decoders separate relative rank and winning from losing,
that single units respond to tones and port entries differently by rank, and
that mPFC-LH neurons fire more at reward and their stimulation makes
subordinates win more. Only the behavioural claims of Extended Data Fig. 5
could be tested, on the hand-scored labels. Port occupancy (p = 0.631),
pushing success (p = 0.0028 over the labelled window, 0.0031 during the tone,
n = 13) and time displaced (p = 0.359) reproduce. `ed5b-rank1-wins-most` is
partial: rank 1 won the most (83.3%, 90.9% with ties left out), but the
competitions per rank are 12, 9, 11 and 8 against the paper's 12, 12, 15 and
14, as the dataset holds 20 labelled competitions. `ed5d-subordinates-slower-latency`
is not reproduced: subordinates are slower (median 1.41 s against 0.99 s), but
the rank-sum p is 0.062 (KS p = 0.006), and 1 of the 16 readings run reaches
p < 0.05, measured from the files' delivery time, which the criterion does not
name (p = 0.010). The claims file says latency from tone onset and from
delivery differ by a constant, which does not hold when a mouse already at the
port has latency 0, and this was put to a reader in
`questions/padilla-coreano-2022.yaml`. Every neural claim, the three HMM-GLM
claims among them, is blocked as metadata insufficient because the neural data
and the events are on different clocks, and the unimplanted cohort, the
AlphaTracker evaluation frames, the alone sessions, phototagging, ex vivo and
optogenetic claims for missing data. Round 1 found that the clock block did
not try the alignment the dandiset description gives (the video start and the
LED marking every tone), that the 5,879 unsorted units were not given as a
block reason, that the ed5b counts were not compared with the tolerance and
that the from-delivery reading of ed5d was not run; in reply the LED was read
in three videos, where it comes on 0.08 to 0.87 s before the stored tones while
the raw voltage of two of the same files responds 27.6 and 1.8 s before them,
so the blocks stayed metadata insufficient and not too large, the unsorted
units became a further block reason, the missing checks were run, and finding
13 was added. Round 2 found sentences the outputs did not support, among them
a 26.4 s offset for a file the raw voltage leaves unclear, "all 53 files" where
one file is an exception, and the README's runtime, which were corrected, and in
reply to a round-1 point left open a scan over ±600 s was added (17 files peak
at 0.09 or more, 7 of them more than 120 s from zero). The reconciliation found
the attempt blind and five outcomes that differ from the first attempt's:
`fig1i-hmmglm-decodes-behaviour`, `ed5j-six-states` and
`ed5k-hmmglm-generalizes-across-rank`, earlier reproduced, not reproduced and
reproduced, are now blocked, as the earlier attempt estimated each file's
offset from the units' responses to port entries on 17 of the 34 labelled
files and this one tested only tone-locked firing (cause reading, medium
confidence); `ed5b-rank1-wins-most`, earlier reproduced, counted all 53 files
where this attempt counted the 20 labelled competitions; and
`ed5c-rewards-not-different` differs only in its label. The author's run took
about 55 minutes (10:35 to 11:30 UTC), and the notebook ran in about 2.6 min at
first and 6.1 min at the end (peak 1.18 GB); two quick attempts to match the
spike times to the raw voltage directly were inconclusive and not used. In the
reconciliation the main notebook ran in 531 s and the new
`earlier_findings.ipynb` in 232 s. The earlier attempt's transcripts are in
`transcripts/padilla-coreano-2022/attempt-01/`.

The neural data and the behavioural events are on different clocks, and
nothing in the files gives the mapping (critical): at the stored tone times
tone-locked firing of the units is at the background level in 52 of 53 files
(mean fraction of units 0.003 and 0.005, with the spike times as stored or
multiplied by 1.5), while in BLA1-3-1v3 the raw voltage responds on 19 of 32
channels 27.6 s before the stored tones and in BLA1-3-2v3 on 14 channels 1.8 s
before them, and the tones, deliveries, port entries and labels agree with one
another (92% of 50 ms bins), so it is the neural data that are offset. The
spike times are on a scale two thirds of the raw recording's (median ratio
1.500, 53 files), and in 7 of the 10 ephys files 28 tones fall after the end of
the raw recording itself. In 18 of the 21 chrimson files and in
20190201-ephys3-4-2v4 the spikes, multiplied by 1.5, line up with the raw
voltage only at an offset (-28.361 to -5.948 s in the chrimson files, 4.897 s
in the ephys file), and in three chrimson files at no lag within 60 s; the raw
voltage of sub-20191025-chrimson2-3-1v3 is the recording of
sub-20191029-chrimson2-3-1v3 (both critical, re-added from the first attempt
on prompt). All 5,879 units are labelled unsorted, where the paper reports 998
curated cells. The 10 ephys files hold no labels, port entries or pose, though
their description says they do, and the pose of all 22 BLA files is NaN in
every frame. In 18 of the 34 labelled files there are fewer label columns than
tones, and nothing says which tones were scored. The pose tracks are not tied
to the subject, no file gives the port location, and the pose timestamps are
video time and need the stated video start of 0 to 6.01 s added. The alone
sessions, phototagging pulses, body weights, unimplanted cohort, ex vivo
recordings, optogenetic experiments and AlphaTracker evaluation frames are not
in the dataset. Rewards are stored 0.49 s after tone onset where the paper
says 2 s, every subject description says 'pair_in_dataset: not included'
though 20 competitions have both files, one file has the next day's session
start, one description swaps the mouse numbers, and the electrode locations
are 'unknown'. The paper's processed HMM-GLM input holds 14 animals where
Methods 17 says 13 mice, and 487 dom trials where the Extended Data Fig. 5k
legend gives 482. Of the first attempt's 18 findings, 16 are still present and
two, checks that passed, were not checked; only the electrode metadata finding
is new. Two questions are put to the paper's authors: in which direction the
4 SD threshold was applied and whether the HMM-GLM input is counts or
normalised rates, and how the reward latencies of Extended Data Fig. 5d were
measured and matched to trials.

The author's points on the protocol: when the neural clock cannot be
established in any session it says only to name the session, not whether to
test on the stored clock or block, and the claims were blocked as metadata
insufficient with the evidence shown; its severity rules conflict, listing
different clocks as critical but capping a clock that could not be established
at major, and the offset was rated critical and the ×1.5 scale major; it has
no outcome for a claim with one testable part and one whose data are missing,
and ed5c and ed8fgh were blocked with the tested part in the notes; it is not
clear whether expected counts that miss only because the dataset holds fewer
sessions make a claim partial, and ed5b was recorded as partial; and it is not
clear whether a blocked claim may point at a claim-tagged or finding cell,
which was done for the HMM-GLM counts and the clock evidence.
