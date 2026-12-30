# lahijanian-2024, Lahijanian et al. 2024

Seventeen claims reproduced on the dataset, six partially and two not
reproduced; none is blocked. The two claims on Figure 3, which also use an
atlas and a network map from outside (`with_inputs`), are counted apart, with
`fig3-majority-parietal` reproduced and `fig3-sources-overlap-dmn` partially
reproduced. Seventeen of the 27 outcomes rest on an assumption, most often that
the signals are used as deposited and that the 40 Hz filter passes 0.5 Hz on
each side. Both verification rounds agreed with all 27 outcomes and nothing was
proposed after the second, so there was no third round. It pins version 1.0.1,
where the paper cites 1.0.0; only `CHANGES` and `dataset_description.json`
differ. The paper, Lahijanian, Aghajan and Vahabi, "Auditory gamma-band
entrainment enhances default mode network connectivity in dementia patients"
(Scientific Reports, doi:10.1038/s41598-024-63727-z), plays a 40 Hz sound to
participants with memory complaints during 19-channel EEG, analyses 33 of 35,
and reports that 40 Hz phase locking rises between frontal and parietal sites
(F2P) and among parietal sites (P2P) but not among frontal sites (F2F), that
the rise follows the strength of entrainment, and that the responsive sources
overlap the default mode network. The claims were written from the full text,
the supplement and the figure images; the paper links no code. Every claim
could be tested. Power at 40 Hz is 3.94 dB higher in the stimulus, and the
entrainment score at Fz rises with t(32) = 6.39 (paper 6.95). F2P phase locking
rises with t(32) = 4.35 (paper 4.90), and its correlation with the entrainment
response is 0.845 (paper 0.894); the P2P correlation, 0.544 against 0.595, is
just within tolerance and fragile. `fig2b-p2p-increase` is not reproduced, with
t(32) = 1.97 and p = 0.057 against 3.53 and 0.0013. With a passband of 0.25 Hz
on each side it would be (t(32) = 3.42, p = 0.0017), and most printed statistics
are then closer, but the claims file makes the wider band the main reading; the
record calls this a failure under assumed settings, not a plain one.
`fig4b-onset-latency` is not reproduced, with maxima at 2.8 s (F2P) and 2.6 s
(P2P) against about 5 and 4 s, times that these data fix poorly. The density of
responsive sources in the six named regions is 1.63 times that in the rest of
the cortex, but inside the default network map 0.75 of that in the other
networks. The three claims on diagnostic groups in Figure 4b hold in part, and
no pair of groups differs significantly in mean phase locking (smallest p
0.093). Round 1 found that the passband and the rejection of bad dipoles decide
several outcomes, that the undershoot test of `fig4b-offset-decay` barely
discriminates, that latencies were given without uncertainty and that the
source claims had no baseline; in reply bootstraps, chance levels and randomly
picked sources were added, and the record now says that the partial outcome of
`fig4b-offset-decay` is what its criterion gives by chance. Round 2 found the
assumption on the signals described too favourably, as the paper's wording
favours rejecting bad dipoles, and some sentences the outputs did not support,
which were corrected; with the main filter the rejection changes 7 of the 20
phase locking outcomes. The author asked a reader no questions. The notebook
took about 5.3 minutes at first and 585 s at the end, and about an hour of the
author's session was lost to a faulty wait loop around a background run, which
was repeated.

The README describes a pipeline that ends with rejecting bad dipoles, but no
independent component (IC) has been removed from the deposited signals (major):
152 of the 619 ICs in the 35 files have a residual variance of 15% or more, and
in every file summing all ICs gives back the signals. Rejecting them lowers the
t of the P2P rise from 1.97 to 0.81, though part of the drop may come from the
loss of rank, as removing as many ICs at random gives t between -1.34 and 2.37.
The other findings on the data are minor. The README and the paper say all
participants were preprocessed identically, but the ASR burst cutoff is 3 in 2
participants, 5 in 15, 7 in 10 and 10 in 8, and a 70 Hz low-pass appears in the
histories of 4 of the 35 only; the cutoff goes with neither the groups (p =
0.58) nor any of six measures. All 35 recordings are low-passed near 45 Hz,
which the `eeg.json` files do not say. The `.set` file of sub-06, a participant
the paper excluded, gives the group as MCI where `participants.tsv` leaves it
blank. The minute of rest recorded before the task and the raw recordings are
not deposited, so the preprocessing cannot be checked or repeated. The
`channels.tsv` files give n/a for the units and type of every channel, and the
signals of sub-02 are several times smaller than most others. In the paper, the
Introduction says synchrony rises in all three sets of sites and correlates with
entrainment within each, while the Results find neither for F2F (p = 0.2016 and
p = 0.1667). Five questions are put to the paper's authors: which passband and
filter direction were used, whether bad dipoles were rejected before the scores
and phase locking were computed and by which rule, how the spectrum behind the
entrainment score was computed and whether the score was taken per trial, which
trials enter Figure 4b and how its times were found, and how the sources of
Figure 3 were chosen, with which density kernel, atlas and network map.

The author's points on the protocol: it says to pin the version the paper cites
while the task pins 1.0.1, which was used; it does not say what to do when a
cleaning step the paper describes was never applied to preprocessed files, which
were used as deposited with the rejection run as a second reading; it does not
say what to do when a reading other than the favoured one matches the printed
numbers, and the favoured one was kept; it is unclear whether all combinations
of readings must be run, and most were; the suggested check of the event clock
needs a response, which some participants do not show, and it holds for the
group and for 19 of 35 recordings; there is no rule for possible identifiers in
a public dataset; and the handover tool removes only "Result" cells and the
summary, so a conclusion in a method cell would reach the verifier, and one was
moved.
