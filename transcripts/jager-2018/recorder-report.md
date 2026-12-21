# jager-2018, Jager et al. 2018

Nine claims reproduced on the dataset, five partially and eight not
reproduced, none blocked; the four claims on the Term-Preterm EHG Database
(PhysioNet tpehgdb 1.0.1, `data: elsewhere`) are counted apart, with two
reproduced and two not reproduced. Six outcomes rest on an assumption, all
on the sample entropy tolerance r = 0.15 read in the stored digital units,
and those using non-pregnant or TPEHG DB records also on setting undefined
sample entropies to the largest finite value of the feature; three are seed
sensitive (`term-above-preterm-pa-b1`, `table4-s2-se-b2-most-selected` and
`table5ab-preterm-term-classification`). The first verification round agreed
with 22 of the 26 outcomes and gave `fig16-se-b1-toco` and
`table4-s2-se-b2-most-selected` as partially reproduced, under r = 0.15 SD,
where the record had not reproduced, and both Table 5 claims as reproduced
where it had not reproduced; the author took the two Table 5 outcomes, which
a scoring bug had held at 4 of 8 values, and kept the other two on the
stored-units reading, on which the verifier had judged Tables 5 and 7. The
author also moved `tpehgdb-pa-top-ranked` to reproduced, as its round 1
result came from filling undefined sample entropies with ln(K(K-1)/2). The
second round agreed with all 26, and nothing was proposed after it, so there
was no third round. It pins version 1.0.0, the only version. The paper,
Jager et al., "Characterization and automatic classification of preterm and
term uterine records" (PLoS ONE, doi:10.1371/journal.pone.0202125), uses 26
records of pregnant and 5 of non-pregnant women, each with three EHG signals
and a tocogram (TOCO), compares contraction and dummy intervals of preterm and
term, labor and nonlabor records, reports that maternal heart activity in band
B1 (1.0 to 2.2 Hz) is stronger in term records, ranks peak amplitude (PA) and
sample entropy (SE) features, and classifies the groups with QDA, with
accuracies near 100% for non-pregnant against pregnant intervals and for early
TPEHG DB records. The claims were written from the version of record without
its supplement, whose figures no claim rests on; the paper links no code, and
the equations for sample entropy, median frequency and peak amplitude were
lost in the text read. The composition, labor split, example spectrograms,
harmonics, the PA ranking of Table 2, the term labor drop in TOCO and the
classifications of Tables 5 and 7 reproduce; Table 7 gives 99.06% where the
paper prints 99.06%, which is 105 of 106 intervals. The Table 1 PA medians
match in 4 and 5 of 16 cells under the main reading, the B1 peak range is
1.014 to 1.439 Hz against about 1.2 to 1.5 Hz, Table 3 fails on the S2 and
TOCO contraction accuracies and on its ordering, and no reading selects the
single TOCO sample entropy in B2 or B3 of Table 6. Term PA lies above preterm
in all six cases, but S2 and S3 contraction give p = 0.0114 and 0.0107 under
the claim's seed where the paper prints p <= 1e-3 and 0.002. On the TPEHG DB
the early-record accuracy of about 100% holds only with ADASYN on the whole
set, where the preterm class is degenerate, and the all-record accuracy of
94.16% does not exceed the 96.25% the paper lists for another published
method. Round 1 found the scoring bug, the gain difference behind the
non-pregnant separation, the ln(K(K-1)/2) fill and that the TPEHG DB claims
had not been run under r = 0.15 SD; in reply a reading with one tolerance in
mV for every record was added, the fill was replaced and kept as a variant,
and r = 0.15 SD was run on all 300 records with a faster exact pair count.
Round 2 found sentences the outputs did not support, on the mV tolerance, the
Fig 7 edge maxima, the Table 1 departures and finding 3, which were
corrected. The author's run took about 2 h 20 min (02:04 to 04:22 UTC), and
the notebooks ran in 15.8 and 9.9 min at first and 32.2 and 29.9 min at the
end; retries were added after transient PhysioNet 502 responses during
development, and nothing failed.

The non-pregnant records are stored at a gain of 13107 per mV and the pregnant
ones at 819 per mV, so the stored-units reading of r = 0.15 gives the
non-pregnant records a tolerance 16 times smaller in mV; with one tolerance in
mV for every record the Table 6 subsets give 54.59% to 86.26% in place of 98%
or more, while a rerun of the selection still reaches 95.28% to 99.81%. The
interval boundaries of the five non-pregnant records are those of five term
records (tpehgt_n001 those of tpehgt_t002, and so on; 12 to 22 of 20 to 22
boundaries each), contraction and dummy intervals alike, all marked as dummy,
and nothing in the files says so (minor). The mean length of the 53
non-pregnant dummy intervals is 102.2 s (SD 36.7 s) in the files against 92 s
(SD 37 s) in the paper (minor); neither the author nor the verifiers could
tell which annotation set the paper's figure came from. All 95 files match
SHA256SUMS, the counts, weeks and 20 Hz sampling agree with the paper, the
stored filtered channels match an order-4 zero-phase Butterworth band-pass,
the annotations share the TOCO clock, and no record is deposited twice. In the
paper, the FFT length, the smoothing and the Bhattacharyya formula are not
given, and the Table 2 criterion values come out 2.5 to 8.2 times those
printed; SMOTE and ADASYN were applied before ranking and cross-validation, as
the balanced counts imply, and with ADASYN on the training folds only QDA
recognises no early preterm record (Se 0%). Four questions are put to the
paper's authors: which units the sample entropy tolerance used, whether
balancing was done inside the training folds, what FFT length, smoothing and
Bhattacharyya formula were used, and how undefined sample entropies were
handled.

The author's points on the protocol: it does not say whether agreement with
the paper's printed results supports a reading, and it was counted with the
literal wording; it does not say whether an outside PhysioNet project used by
`data: elsewhere` claims belongs in the entry's `related`, and tpehgdb was
listed as `uses_data` and under `inputs`; a SHA-256 for every file read is
impractical for the 600 outside files, so their SHA256SUMS hash is given and
each file checked in code; claims that reuse another claim's feature selection
had their seed offsets paired; it is unclear whether `assumed` applies when
every reading gives the same outcome; it has no rule for undefined sample
entropies; it has no finding kind for balancing before cross-validation,
recorded as `other`; and problems in an outside dataset, such as a tpehgdb
record 12.6 min long, have no place in the record.

---

The paper's main findings partly hold up in this data. Maternal heart activity is stronger in term than preterm records and peak amplitude features rank highest, but its group medians and peak-frequency range did not match, probably because the paper does not give its FFT length or smoothing. Classification of preterm against term and labor against nonlabor intervals reproduced, and so did the near-perfect separation of non-pregnant intervals, but only with the sample entropy tolerance read in stored units, where non-pregnant records, stored at 16 times the gain, get a far smaller tolerance. Classification on peak amplitude alone and the features selection picks did not reproduce, nor did beating published methods on the separate TPEHG DB.

---

`targets/dandisets.json` has no entry for PhysioNet tpehgt, so it has no `catalystneuro` field, and the notes don't open with the CatalystNeuro sentence.
