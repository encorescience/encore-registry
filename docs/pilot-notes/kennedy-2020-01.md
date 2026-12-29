# kennedy-2020, Kennedy et al. 2020

No claim reproduced on the dataset, one partially, none not reproduced and 35
blocked, 20 for missing data and 15 for insufficient metadata; the three model
claims, which also use the paper's model code (`with_inputs`), are counted
apart and are blocked for insufficient metadata, as they depend on blocked
imaging claims. No outcome is marked as resting on an assumption. Both
verification rounds agreed with all 39 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 0.240827.1656, the
only published version. The paper, Kennedy, Kunwar, Li et al.,
"Stimulus-specific hypothalamic encoding of a persistent defensive state"
(Nature 586, 730-734), records and silences SF1 neurons of the mouse VMHdm and
reports that their activity outlasts exposure to a rat by over a minute, that
silencing them reduces the lasting thigmotaxis that follows, that single cells
respond to rat, mouse, toy rat, ultrasonic sweep (USS) and tone with diverse
dynamics from which the stimulus can be decoded, and that of six network models
only two match both the dynamics and the stimulus specificity. The claims were
written from the accepted author manuscript and Supplementary Table 1, without
the figures, and a check of the claims file against the paper corrected eleven
things before the attempt. The dataset holds the microendoscopic imaging traces
only, so the 20 claims on photometry, behaviour, optogenetics, tetanus toxin,
slices and silicon probes had no data, and the 15 on imaged responses could not
be tested because no stimulus time or name is given; inferring onsets from the
responses was judged circular. The one claim tested, `imaging-cell-counts`, is
partial: summed over the five mice the three days hold 203, 183 and 176 cells,
a mean of 187.33 with an SEM of 8.09 against the paper's 187.3 +/- 8.1, which
supports that these are the paper's cells, but the 78 cells tracked across days
cannot be measured. It was first recorded as not reproduced, as the claims file
gave the count per mouse and day, where the data hold 37.47; the author asked a
reader in `questions/kennedy-2020.yaml`, who amended the claim to the sum over
the mice from the paper's own counts of responsive cells. Round 1 found no point
that affected a conclusion and asked which mouse was imaged at 20 Hz, how the
segments of the traces compare with the protocol and what the text fields hold,
and the answers were added to the notebook. Round 2 found that the statement
that nothing suggests a wrong rate for mouse M5 was contradicted by the printed
numbers, and that the segment counts outside the baselines hold for M1 and M2
only; both were corrected. The author's run took about 16 minutes, and the
notebook ran in about 21 s at first and 45 s at the end. Nothing failed.

No file holds the time or identity of any stimulus presentation: the only
annotation is "Ch1: baseline", with three intervals in each M1 and M2 file and
none in the 9 files of M3, M4 and M5, and the paper's code reads the stimuli
from a MATLAB struct that is not public. This blocks 15 imaging claims and the
three model claims. The fiber photometry, the behaviour with optogenetics, the
tetanus toxin photometry, the slice recordings and the silicon probe recordings
are not in the dataset, nor in any other dandiset found, and the paper offers
its data on request; 20 of the 39 claims rest on them. The files hold no cell
identifiers, spatial footprints or cross-day registration, so the 78 tracked
cells cannot be found, and per-cell SDs do not match by column index across days
beyond the ordering of columns by amplitude (0 of 15 day pairs at p < 0.05).
Every file states a rate of 11 Hz, while the Methods say one of the five mice
was imaged at 20 Hz. M5 is the likely one, as its successive frames are not
independent, and 10 Hz fits it better than 11 Hz: at 10 Hz its steps are 101.6
to 101.8 s apart, against 101.2 to 101.9 s in M3 and M4. This is not shown, and
the data's owners are asked to confirm the rate; if it is 10 Hz, times taken
from the stated rate are 10/11 of the true ones in M5's files. The trace
description names VMHvl and GCaMP6m, where the paper imaged VMHdm/c with
GCaMP6s. The subject_id joins mouse and day, so the archive counts 15 subjects
for 5 mice, and all 15 files have the same session_start_time. The traces are
described both as DF/F and as a.u., and their values are not in the baseline SD
units of the Methods. Steps shared by many cells are often about 100 s apart
(121 of 258 gaps are between 90 and 115 s), and all 30 starts and ends of the
baseline intervals fall on such transitions, which is consistent with each file
joining separate recordings, but any joins are not marked, and the files last 25
to 34 minutes where 10 presentations at least five minutes apart need at least
45. In the paper's code repository, two functions that the model scripts call
are missing, and in several rows of Supplementary Table 1 the sample sizes and
degrees of freedom disagree with the figure legends. No question is put to the
paper's authors on method, since no outcome rests on a method choice.

The author's points on the protocol: it does not say how to record a claim with
one part that cannot be tested and another that fails on the claims file's
unit; the schema allows no null in `measured` when one of two expected values
cannot be measured, so the single number was given and explained in the notes;
it does not say how to do the shared-clock check when there is no trial table,
and every session was named as not established; it does not say whether stimulus
onsets may be inferred from the responses, which was judged circular; the model
simulations need no data but their scores do, and they were blocked for the same
reason as the claims they depend on, without running the MATLAB code; and
`questions/README.md` names question files by dandiset where the protocol and
the existing files use the paper key, which was followed.
