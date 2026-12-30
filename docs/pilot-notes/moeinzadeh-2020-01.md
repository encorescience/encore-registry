# moeinzadeh-2020, Moeinzadeh et al. 2020

Six claims reproduced on the dataset, five partially and five not reproduced,
and none blocked. Ten outcomes rest on an assumption, the Figure 3 to 7
outcomes on the beat measure the paper does not give (the first three
complete beats, an R +- 60 ms QRS window and the author's own R-peak
detector), `fig3-patient32-large-wct` on reading "the mean" as the mean
measured the same way, and `wct-p-and-t-waves` on reading the noise as the SD
of the beat-averaged WCT. The first verification round agreed with all 16
outcomes, and so did the second; nothing was proposed after it, so there was
no third round. It pins version 1.0.1 and reads version 1.0.0 as a variant,
on which no outcome rests. The paper, Moeinzadeh et al. (Sensors 20(11):3275),
describes the dataset, 540 ten-second segments from 92 cardiac patients
recorded at Campbelltown Hospital from 2016 to 2018, with raw and cleaned limb
and precordial leads, the LA, RA and LL potentials, the chest potentials UV1
to UV6 and the cleaned Wilson central terminal (WCT), and reports that leads
reconstructed from the potentials correlate above 0.99 with the recorded
ones, that the WCT reaches 0.11 to 2.47 times lead II (mean 0.78), that RA
exceeds LA in 29 patients, and that the WCT has P and T waves. The claims were
written from the version of record without its figures or equations; the
paper has no supplement and links no code. The dataset's makeup, its signals
and the reconstructed-precordial flags of Table 3 reproduce, as do the LA
above RA above LL order, the 29 patients with RA above LA and the P and T
waves. Table 2 is not reproduced (NSTEMI 21 against 23 under the
spelling-only reading), nor are the Table 4 correlations (V1 to V6 average
0.74 to 0.87) or Sprague and Geers errors, the WCT/lead II range and mean
(mean 0.535 to 0.651) or the LL/lead II values. The RA and LA ratios, the
patient 13 and patient 32 examples and the WCT polarity are partial;
`fig7b-ra-amplitude` rests on one reading at the edge of tolerance (0.967
against 0.968) and would be not reproduced with QRS windows of 140 or 160 ms.
On version 1.0.0 the nine Table 4 correlations are within 0.005 and Table 2
matches on all 32 rows under the grouped reading. Round 1 found that the
version question decided Tables 2 and 4, that the stored WCT drives the
failures of Table 4, Figure 7a and Figure 4, that V1 was not investigated,
that the Table 2 grouping went beyond the criterion and that the polarity
baseline overlapped the QRS window; in reply the spelling-only reading became
the criterion's, V1 became a finding, beat checks and a random-alignment
control were added, and three questions went to a reader in
`questions/moeinzadeh-2020.yaml` (the version, the Figure 3 mean and the P and
T wave rule). Round 2 found sentences the outputs did not support, among them
a wrong statement of which beats GQRS misses and a claim that the beat checks
change no outcome, which were corrected. physionet.org did not answer from the
runner, so the files were read from PhysioNet's open bucket at the same
versioned paths and the release notes from the Internet Archive. The author's
work took about 28 minutes (22:46 to 23:14 UTC), and the notebook ran in 53 s
at first, with peak memory 1.6 GB, and in 77 to 103 s at the end. Nothing else
failed.

In version 1.0.1 the WCT signal is not the mean of the LA, RA and LL signals
stored with it, though the paper and the project page define it so (critical):
the correlation with (LA + RA + LL) / 3 has a median of 0.62 and is below 0.9
in 440 of 540 records, while V4 correlates with UV4 minus the limb mean at a
median of 1.000 and with UV4 minus the WCT at 0.89; the 1.0.1 WCT follows the
1.0.0 WCT (median r 0.978 in the 1 to 40 Hz band), so it was apparently not
rebuilt when 1.0.1 re-cleaned the potentials, and in 1.0.0 it is exactly the
mean. In 1.0.1 the cleaned V1 is not UV1 minus the limb mean in 117 of the 540
records (30 patients), where 1.0.0 keeps that in all records but one
(critical, raised from major at the round-2 verifier's rating). The paper
names no version; its Table 2 counts and Table 4 correlations match 1.0.0,
while its Section 2 describes the 0.05 to 149 Hz cleaning the release notes
give for 1.0.1. The 1.0.1 release notes say patient061's diagnosis changed
from NSTEMI to SVT, but in the files it is patient060's (minor). 144 of 540
headers (28 patients) contain the byte 0xA0 and are not valid UTF-8 (minor).
The diagnoses are free text, 43 labels for the 32 rows of Table 2 with typing
errors and combined labels, and no mapping is given (minor). In the paper,
Table 4 prints a Sprague and Geers phase error of 0 for every lead, which the
metric of its refs 15 and 16 cannot give with correlations below 1. Two sets
of questions are put to the paper's authors: which segment, beats, window and
ratio give Figures 3 to 7, with the neutral threshold of Figure 4, the P and T
wave measure and which WCT and version were used, and how Table 4 was
averaged and whether cleaned or raw signals were compared.

The author's points on the protocol: it gives no way around physionet.org not
answering, and the open bucket was read at the same versioned paths; it gives
no way to learn version dates when the archive's page cannot be reached, and
the Internet Archive's copy was read; `entry.py check` rejects a second version
of the same dataset under `related`, so 1.0.0 went under `inputs`; a finding
present in the pinned version but absent from an earlier one has no field, as
`fixed_in` covers only later versions; the `measured` rule does not cover the
case where no reading matches, and the first listed reading was recorded; and
the Table 2 criterion does not say how combined diagnosis labels map to rows,
so a spelling-only and a grouped reading were run.
