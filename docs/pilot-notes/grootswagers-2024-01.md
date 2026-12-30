# grootswagers-2024, Grootswagers et al. 2024

Thirty claims reproduced on the dataset, none partially, none not reproduced
and none blocked; the two claims that correlate the EEG with the online
odd-one-out judgements, read from the paper's code repository (`with_inputs`),
are counted apart and both reproduced, and `fig6b-behaviour-feature-models`,
tested on those judgements alone (`data: elsewhere`), reproduced as well. No
outcome rests on an assumption: `fig4-no-orientation-interactions` was first
recorded as resting on the EEG reference, and this was dropped after round 1.
Both verification rounds agreed with all 33 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.1. The paper,
Grootswagers, Robinson, Shatek and Carlson, "Mapping the dynamics of visual
feature coding: Insights into perception and integration" (PLoS Computational
Biology, doi:10.1371/journal.pcbi.1011760), records 128-channel EEG from 16
participants who saw 256 gratings varying in orientation, spatial frequency,
colour and contrast at 6.67 and 20 Hz, and reports that all four features are
decodable from early stages of processing and overlap in time, that decoding of
some features depends on the level of others, that conjunctions of features are
coded slightly later than the features themselves, and that neural dissimilarity
follows perceptual dissimilarity from 80 ms. The claims were written from the
version of record and the authors' code (Tijl/features-eeg at commit dfc05dc),
without the image files of S1 to S8 Figs, and every claim could be tested. Of
the 41 times of Table 1, 39 are matched exactly; the other two, the onset of
spatial frequency at 6.67 Hz (68 against 72 ms) and the peak of contrast at
20 Hz (96 against 100 ms), are within tolerance. Peak accuracy at 6.67 Hz is
0.266 for orientation and 0.343 to 0.381 for the others, against a chance of
0.25. The four reliable conjunctions start at 80, 84, 88 and 104 ms, 8 to 16 ms
after the later of their features, and the correlation with behaviour starts at
80 ms and lasts 268 ms at 6.67 Hz, but 104 ms at 20 Hz. Several outcomes hold
under only one of the readings their criterion allows. `fig2b-two-stages` rests
on the more lenient one, and below-chance generalisation in both directions is
firm for spatial frequency and contrast only and weak for orientation;
`disc-prolonged-decoding` meets only the registry's own threshold of more than
half the time points, and the end times the paper states are not recovered in
every case; `fig3-individual-subjects` holds with 15 of 16 participants for
orientation, whose similar dynamics across participants are not shown.
`fig4-no-orientation-interactions` depends on the reference: as recorded none of
36 pairs differs (largest BF 6.9), while with the average reference of the
deposited epochs one does (BF 12.6) and the claim would be not reproduced. The
20 Hz interaction claim covers the five interactions its criterion names, as
some absences reported at 6.67 Hz do not hold at 20 Hz. Round 1 asked for these
limits to be stated, and in reply the authors' published results for each
participant were compared with the data: they have 127 channels throughout and
are nearer to the data as recorded in all ten participants whose deposited
epochs differ, which settled the reference. Round 2 found nine sentences the
outputs did not support or that needed tightening, among them that the
deposited epochs change one outcome where they change two, and all were
corrected. The verifiers did not run the notebooks on the recordings again. The
author asked a reader no questions. The author's work took about four hours, and
the two notebooks ran in 37 and 19 minutes at first and 51 and 23 minutes at the
end. During development the fast solver did not converge for sub-05, sub-09 and
sub-14, where a direct solution is now used, and one scratch script timed out;
nothing failed in the final run.

The `events.tsv` of sub-02 lists the wrong stimuli for its recording (critical):
the recording holds sequences 20 to 79, after the last 220 stimuli of sequence
19, while the table lists sequences 0 to 59, in both versions of the dataset.
With its labels spatial frequency, colour and contrast cannot be decoded from
this participant (highest accuracy 0.265, chance 0.25), and with the rows of the
authors' deposited epochs, which were used here, they reach 0.351, 0.355 and
0.333 at 6.67 Hz. The deposited epochs are not referenced alike (major): those
of sub-01 to sub-06 have the 127 channels as recorded, while those of sub-07 to
sub-16 have 128, with the online reference added as a second channel named Cz
and the average of the 128 subtracted, which neither the dataset, the paper nor
its preprocessing script says. The other findings on the data are minor.
`task-rsvp_eeg.json` gives 63 EEG channels and a Cz reference, where the
recordings have 127 channels and the paper names FCz; event durations are in
milliseconds, the `sample` column is not described, and there are no
`channels.tsv` or `electrodes.tsv` files. The stimulus logs are missing for five
participants, sub-02 among them, and sub-02 has 60 whole sequences of the 80 the
paper describes, which neither the paper nor the dataset says. In the paper's
code, the decoding scripts read the deposited epochs, but the results published
in the same repository were not computed from the deposited files of sub-07 to
sub-16; running the scripts on those files would make
`fig4-no-orientation-interactions` not reproduced and, with the scripts'
neighbour count of 4, `fig2a-central-occipital` partially reproduced. The time
generalisation script uses two folds where the Methods imply leaving one of 40
sequences out, one statistics script compares the interactions with 0.5 where
chance is 0.25, and the searchlight's count of 4 includes the channel itself
where the Methods say 4 neighbours. In the paper, the Results put all four
onsets below 90 ms while Table 1 gives 92 and 96 ms for orientation, the
Discussion starts 20 Hz decoding of spatial frequency and contrast at about
100 ms where Table 1 gives 72 and 80 ms, and the Methods speak of 128 electrodes
where the recordings have 127 channels. One question is put to the paper's
authors: whether the deposited epochs of sub-07 to sub-16 were made again after
the analyses.

The author's points on the protocol: it does not say which is the paper's method
when the paper and the deposited derivatives disagree, and the Methods were
followed with both run; it was unclear whether `assumed` applies when only a
variant changes the outcome; it has no rule for wrong event labels that can be
repaired from the dataset's own derivatives, and the repaired rows were used
with a finding and a deviation recorded; developing on a subset does not suit
group statistics that need every participant, so cached results from all 16 were
used; any text edit voids the clean run and costs another of about 56 minutes;
listing the `id` of every file read is long for 16 participants, so the
notebooks print it; and the OpenNeuro advice does not cover parallel range
requests or reading HDF5 derivatives remotely, for which helpers were written.
