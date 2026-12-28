# connolly-2024, Connolly et al. 2024

No claim reproduced on the dataset, none partially, none not reproduced and 20
blocked, all for missing data. No outcome rests on an assumption. Both
verification rounds agreed with all 20 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 0.240701.1903, the
version the paper cites and the only published one. The paper, Connolly,
Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas and Gross, "Effects of
acute hippocampal stimulation in the nonhuman primate penicillin model of
temporal lobe seizures" (Heliyon, doi:10.1016/j.heliyon.2024.e34257),
stimulates the hippocampus of four rhesus macaques in two cohorts, GIN (2
animals, 43 blocks) and EPC (2 animals, 48 blocks), during penicillin-induced
seizures, and reports no therapeutic effect of any setting, a lower seizure
frequency after 7 Hz Ring ADMES in both cohorts and a higher one during 7 Hz
Full ADMES in the EPC cohort. The claims were written from the version of
record and the supplement; the paper links no code. The seizure claims could not
be tested, as the version holds only the female of the EPC cohort and no file
marks a seizure; the paper had seizures marked by hand and gives no detection
rule, so no detector was run. The claims on penicillin volume, behaviour and
histology have no data either. Only `epc-sessions-blocks` could be computed in
part, from the stimulation artifact: the female, taken to be EPC 2, has 26
blocks on 8 of 18 recording days, 23 of them at the pulse rate of one of the
paper's settings (6 of 7 Hz Full ADMES, 4 of 7 Hz Ring ADMES and 13 at 31 Hz),
where the paper's tables imply between 21 and 25 for that animal. Which 31 Hz
blocks are Wide Ring and which Dual Ring cannot be told, nor which days had
penicillin. With the male of the unpublished draft there are 57 blocks on 18
days, or 45 at the paper's pulse rates, against 48 blocks in 16 sessions; this
variant decides nothing. Round 1 found that the block finder saw only train
periods near 10.5 s, that some stimulation was not explained or listed, that
settings were assigned by a fragile measure and that the draft's duplicates
rested on one stored chunk per file; in reply periods of 9 to 12 s were
searched, settings were assigned by pulse rate and all chunk sizes were
compared, and the counts did not change. Round 2 found sentences the outputs did
not support or that were too broad, among them a search of DANDI and Zenodo for
the GIN recordings that no cell showed and a statement on the analog inputs that
holds only for some files, which were corrected. The author asked a reader no
questions. The author's work ran from 01:21 to 01:54 UTC, and the notebook ran in
311 s at first and 325 s at the end. Two exploratory scripts failed on files that
split the recording into several series, which the helper now handles.

In the draft, 78 recordings are deposited twice, as subject Dory and as subject
EPCNHP2, with the same start time, length and stored size of every chunk, and
with all stored bytes the same in the 10 pairs read whole, so counting subjects
by name gives three animals where there are two (critical); the published version
has no copies. The recordings of the GIN cohort are in neither the published
version nor the draft, though the dandiset's description covers both cohorts
(major). The published version has one of the two EPC animals; the draft adds the
male, with 107 files from 14 days (major). No file holds seizure onsets and
offsets, the start and end of stimulation, the setting or penicillin injections,
and the session descriptions are empty, so the seizure results cannot be computed
from the dandiset (major). Electrode locations are all unknown and nothing maps
channels to the contacts and rings of the two electrodes or says what the other
channels recorded (major). The files do not say which recordings the paper used
(major): 10 of the 18 days have no block of the paper's design, and some files
hold stimulation the paper does not describe, among it three blocks with 144
pulses per s, four files with stimulation that runs without a pause for 11 to 28
min, and trains that start every 22 s or every 20 s. Trains start every 10.5 s,
where the paper says 5 s on and 5 s off, so 120 trains take 21 min and not 20
(minor), and the dandiset's metadata does not name the paper (minor). In the
paper, the headings of time spent in seizure and of mean seizure duration are
swapped in Table S5, whose 2.20 seizures per min for EPC 1 does not fit the
pooled 0.18 of Table 2, and the abstract gives the rise in seizure frequency with
7 Hz Full ADMES against post-stimulation where the Results give it against
pre-stimulation. The questions put to the paper's authors are what the cluster
and working correlation of the GEE were, how seizures that cross a period
boundary and periods with no seizure were counted, which days were the 16 EPC
penicillin sessions and which blocks the 48 analysed, which 31 Hz blocks were
Wide Ring and which Dual Ring, what the stimulation with 144 pulses per s and the
mixed trains of 2020-10-30 were, and what the analog inputs record.

The author's points on the protocol: a count criterion read literally gives not
reproduced when an animal is missing from the deposit, and the claim was blocked
with the partial count recorded; it does not say whether `data_missing` applies
when an unpublished draft has the data, and the published version was pinned with
the draft as a variant only; `versions` and `fixed_in` expect version names, and
`draft` was written; the severity rules do not cover a problem found only in a
draft, and the duplicates were rated critical by the listed example; there is no
field for partial results on a blocked claim, so they are in the notes; and it
does not say whether to build a detector when hand-made event marks are missing,
and none was run, as the claims file says the marks are needed.
