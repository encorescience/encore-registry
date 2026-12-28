I wrote both files, `docs/pilot-notes/okubo-2015-01.md` and `summaries/okubo-2015-01.md` (115 words), and committed nothing. `targets/dandisets.json` has no entry for CRCNS am-3, so there is no `catalystneuro` field to read and the notes say nothing about a conversion.

# okubo-2015, Okubo et al. 2015

Fourteen claims reproduced on the dataset, six partially and six not
reproduced, and three blocked, two for insufficient metadata and one
(`ed5-shared-acoustic-difference`) as `other`, because the acoustic features
were not computed in this attempt. The five claims that also use the paper's
adult neurons (`with_inputs`) are counted apart, with two reproduced, two
partially and one blocked for missing data, and so are the eight on the
paper's network model (`data: elsewhere`), with seven reproduced and one not.
Seventeen outcomes rest on an assumption, 12 of them on a rule that replaces
the paper's adjustment of test windows by eye. The first verification round
agreed with 38 of the 42 outcomes and gave the other four as not reproduced
where the record had partially reproduced; the author took two, kept
`ed2qr-pairs-independent`, and with a revised window rule changed
`fig4i-bird2-shared-decrease` to reproduced. The second round agreed with 41,
still disputing `ed2qr-pairs-independent`; the author then proposed not
reproduced, and a third round reviewed that one claim and agreed. The dataset
is recorded as `unversioned`. The paper, Okubo, Mackevicius, Payne, Lynch and
Fee, "Growth and splitting of neural sequences in songbird vocal development"
(Nature 528, 352-357), records 1,149 HVC projection neurons in 35 zebra
finches, and reports that bursts become locked to syllables and rhythmic as
song develops, that a protosequence grows in the protosyllable stage, and that
it splits as new syllables emerge, with neurons shared between two syllables
giving way to neurons specific to one. The claims were written from the
version of record without the figure images and from the model code in its
supplement; no code for analysing the recordings is linked. Comparisons with
the adult stage, the motif strategy of birds 3 and 4 and the acoustic
difference between shared syllables could not be tested. After the 5 s singing
rule 1,116 juvenile neurons remain, against 1,117. In bird 1 there are 41
beta-specific, 44 gamma-specific and 22 shared neurons early (paper 41, 42 and
22) and 10 shared and 93 specific late (P = 0.029), and in bird 2 the shared
neurons fall from 22 to 4 (P = 0.00049); over birds 1, 2 and 4 the decrease
has P = 5.2e-05 or 3.0e-06. These counts need the window rule, as without an
adjustment bird 1 has 32 shared neurons early. The rule was revised after round
1, when the first version's results were known, and in 22 changed settings the
criteria of `fig3g-bird1-shared-specific`, `fig3h-bird1-shared-decrease` and
`fig4i-bird2-shared-decrease` stay met in 15, 19 and 17, and all three fail
with a cut-out of 10 or 15 ms in place of 25 ms. Shared neurons keep similar
latencies in most pairs, but bird 1's late r is 0.765, bird 2's early r 0.842
and bird 4's b2/d1 r 0.339 (P = 0.37), all below the paper's. Locking and
rhythmicity rise across the four juvenile stages, but more neurons than
reported are locked in subsong (25 of 39 against 19), rhythmic in the
protosyllable stage (87 of 135 against 70) and active after bouts (218 against
149). The protosequence covers more than 90% of the protosyllable in all three
birds, while peak latencies span it only in bird 2, a condition stricter than
the paper's sentence. `fig4-bird2-before-beta` reproduces on its counts, but
the 4 bout-onset neurons all belong to the protosequence, where the paper
calls them a different subset, and the reading that gives 4 moves the pre-bout
total of all birds to 91, against 187. Similar proportions of shared HVCRA and
HVCX neurons (P = 0.062) hold under one of two denominators, the other giving
P = 0.018. The model, ported to Python, splits its chain in two as reported,
but in the motif strategy 13 or 18 neurons stay in two of the three groups.
Round 1 also found that syllable time was misaligned across neurons in the
coverage analysis, and that the GitHub model code had not been run; both were
addressed. Round 2 found ten sentences the outputs did not support, which were
corrected, and asked for the sensitivity check of the window rule. The author
asked a reader no questions. The author's run took about 1 h 30 min, and the
notebook ran in 925 s at first and 1,143 s at the end. No run failed; only the
entry check failed at first. The second revision ran on `claude-opus-5-6`,
while the record names `claude-opus-5-5`.

The 32 adult neurons of 3 birds, a reanalysis of earlier recordings, are not in
the dataset, whose descriptor says it holds juvenile birds only, and were not
found elsewhere on CRCNS, so every comparison with the adult stage is limited
to the juvenile stages. Bird 3, one of the two motif-strategy birds, has
syllable labels in only one of its 19 neurons (148 labelled syllables), so its
shared-neuron and phase analyses cannot be repeated. The descriptor does not
give the naming of the labels, which are Latin letters where the paper uses
Greek ones for juvenile syllables, and does not say which segments of bird 4
are phase segments: its protosyllable-stage `a` syllables last about 140 ms,
where the paper has 70 ms. `EventTimes` and `EventIsSelected` hold two rows per
file, with nearly identical spike times (about 0.1 ms apart) and slightly
different selections, and the descriptor does not say what they are; row 0 was
used. The neuron list assigns 66 neurons of bird 1 (90 to 112 dph) to a stage
"young adult" that the paper does not define, and the stage counts match the
paper's only when these are counted as motif. Two rows of the list share the
name to3563_2013-02-25_HVCp-1 with different file ranges, and the archive has
one file under it, so one of the two neurons is missing or merged (1,126 rows,
1,125 files). For the motif strategy the Methods raise wmax from 1 to 2, while
the script in the GitHub repository (commit 05dc96b) sets it to 3, and the
supplement's code holds no such run. Three questions are put to the paper's
authors: how the test windows were adjusted, and whether the adjusted windows
or the list of neurons and their classes could be published; which 8 syllable
pairs, which 20 syllables of the coverage analysis and which early/late
boundaries were used; and how the shift test treats spikes moved past
+/- 0.5 s, how the smoothing and histogram bins were set, and which peak of the
syllable-onset histogram removes a pre-bout neuron as syllable-related.

The author's points on the protocol: the archive guide describes CRCNS data as
zip files where am-3 uses `.tar.gz`, which was streamed into memory; the lock
step writes a `python` field into `entry.yaml` that the entry schema rejects,
and the line was removed; the entry check requires the word "unversioned" in
the notebook or a helper, which the docs do not mention; blocked outcomes that
name a notebook must have a tagged cell, so three cells were tagged; there is
no rule for a method the paper performed by eye, which was treated as an
assumption with both readings shown; the line between partially and not
reproduced is left to judgement, and partially was used when the effect held
and some expected values matched; some criteria judge only a subset of the
expected values, and the values outside tolerance were given in the notes; and
a pickle of derived results per neuron, never raw data, was kept for
development only.

---

The paper's central finding mostly held up in this data: as new syllables emerge, neurons in HVC are either shared between two syllables or specific to one, and the shared fraction then falls. This relies on a fixed rule replacing the authors' adjustment of test windows by eye. Syllable locking and rhythmic bursting rose across juvenile stages, but more neurons were locked in subsong and rhythmic in the protosyllable stage than reported, most likely because the paper leaves details of its tests open. Splitting in birds that learn the whole motif at once could not be tested, as one bird's syllables are unlabelled. The model split one chain into two, but not cleanly into three.
