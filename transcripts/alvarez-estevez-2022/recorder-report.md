I wrote the notes and the summary as two new files and changed nothing else. The summary is 118 words in four sentences. `targets/dandisets.json` has no entry for psg-ipa, so the notes leave out the CatalystNeuro opening.

`docs/pilot-notes/alvarez-estevez-2022-01.md`:

# alvarez-estevez-2022, Alvarez-Estevez et al. 2022

Ten claims reproduced, two partially, two not reproduced and seven blocked,
all seven for missing data. One outcome, `kappa-apneas-hypopneas`, rests on an
assumption: that the dataset's "Central hypopnea" events count as hypopneas.
The first verification round agreed with 19 of the 21 outcomes and gave
`icc-trend` and `icc-sleep-indices` as not reproduced where the record had
partially reproduced; the author took both, as each criterion's partial clause
rules out partial when the WASO part fails. The second round agreed with all
21, and nothing was proposed after it, so there was no third round. It pins
version 1.0.0 of the PhysioNet record, the only version; the paper cites none
and deposited its scorings as its own supplement S5, which was not read. The
paper, Alvarez-Estevez and Rijsman (PLOS ONE, 2022), has 12 sleep technicians
score 20 PSGs, 5 for each of sleep staging, leg movements, respiratory events
and EEG arousals, once manually and once semi-automatically, and reports the
time each takes, the inter-scorer Cohen's kappa and the ICCs of the derived
indices. The claims were written from the version of record without its
supplements, and no code was read. The sample claim reproduces, though its
ages and sex come from subject-info.txt, a copy of Table 1's group summaries.
Every kappa claim reproduces, with the paper's medians and interquartile
ranges and Cohen's D within 0.002 of Table 3 except the three leg-movement
rows (-2.0355 against -2.0223). The leg movement and arousal index ICCs
reproduce; the respiratory ICCs are partial because ODI cannot be computed;
and Table 4 is partial with 16 of 20 medians. The sleep index claims fail on
WASO: under the claims file's readings its medians are 54.75 and 34.25 min and
its manual ICC 0.914, against 86.20, 79.18 and 0.99, while total wake in time
in bed (TIB minus TST) gives 86.26, 79.26 and 0.9921. A reader asked whether
that reading should count answered no, as the name Wake After Sleep Onset
excludes the wake before sleep onset and the paper reports SOL beside it, so
it is shown as a variant only. After round 1 the question was asked again with
the verifier's evidence and was still unanswered when round 2 ended; round 2
held that the claims file's two readings misread the paper. The seven scoring
time claims, the paper's time savings and gain factors, are blocked. Round 1
found the WASO problem, that the AI test is significant only when events in
sleep are counted (p = 0.046 against 0.083), that the paper's central hypopnea
handling differs between its kappas and its indices, and gaps in the checks of
epoch alignment and single-leg kappas; in reply these were stated or checked,
with no change in the kappa outcomes. Round 2 found sentences the outputs did
not support, on the PLMI variant, the split of undefined apnea kappas, the ICC
p-values in the summary and README and the Cohen's D finding, which were
corrected; it also showed that the `icc-respiratory-indices` outcome does not
rest on its event reading, and `assumed` was removed from it. The author's
work took about 40 minutes (02:37 to about 03:15 UTC), and the notebook ran in
146 s at first and about 132 s at the end, reading all 500 scoring files and
the 20 PSGs; one PSG transfer was cut short during development, so the helper
now retries up to three times.

The dataset holds no scoring times (major): the paper's Methods say Polyman
logged the active scoring time of each of the 480 scorings to a separate file,
and Table 2 and Figure 1 rest on them, but none of the 1025 files of version
1.0.0 holds them. No scoring holds oxygen desaturation events, so the ODI of
Table 4 cannot be computed (major). In the arousal task the 60 semi-automatic
scorings carry a pre-filled hypnogram that differs from the one in the manual
scorings and auto files in 55 to 149 epochs per recording (6.3 to 15.2%),
giving 1 to 6.5 more minutes of sleep, where the paper and the data
description say the same clinical hypnogram was pre-filled in both settings;
the files do not say which is the clinical one, and the effect on the arousal
index ICC is below 0.002 (major). Three scorings changed the pre-filled
hypnogram they were not allowed to change, in 3, 1 and 8 epochs. Many
annotations name linked channels that are not in the PSG files, and 24 manual
and 3 semi-automatic leg movements are linked to channels other than the two
leg EMGs. The .txt annotation files round onsets after 10000 s to 0.1 s, where
the .edf files keep milliseconds. Age and sex are not given per recording, as
the PSG headers carry "X X X", and the other descriptors of Table 1 are not
given at all. Four questions are put to the paper's authors: how WASO was
computed, whether central hypopneas were counted in the kappas and left out of
AHI and HI, whether the event indices count events over all of time in bed or
only in sleep, and how Cohen's D and undefined kappas were computed.

The author's points on the protocol: it gives no rule for partial outcomes the
criterion's partial clause does not cover, and the protocol's general
definition was used until round 1; it has no blocked status for part of a
claim, so claims with an untestable ODI part were recorded as partial;
`measured` cannot hold a missing value and was left out for the two ODI
claims; choosing a reading the claims file does not list because it matches
the expected number would be circular, so the claims were judged as written
with the variant shown and a reader asked; the paper predates the dataset and
cites no version; and the severity of a finding the files cannot settle was
set at major, the cap the protocol gives.

`summaries/alvarez-estevez-2022-01.md`:

The paper's finding that semi-automatic scoring raises inter-scorer kappa for sleep staging, leg movements, respiratory events and EEG arousals held up in this data, with the paper's medians and effect sizes. Its main finding that semi-automatic scoring saves time could not be tested, as the dataset holds none of the logged scoring times. Agreement on the derived indices held for leg movements and arousals and in part for respiratory events, where the oxygen desaturation index cannot be computed without desaturation events. The sleep index result did not reproduce because the paper does not define WASO: the readings tested give a manual ICC of 0.914 against the paper's 0.99, while total wake in time in bed matches the paper.
