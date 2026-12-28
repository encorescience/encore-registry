# nardo-2022, Di Nardo et al. 2022

Two claims reproduced on the dataset, one partially and seven not reproduced;
the six simulation claims, tested on signals generated in the notebook as
Methods 2.2 describes since the paper's own were not deposited (`data:
elsewhere`), are counted apart, with two reproduced, one partially and three
not reproduced. All 16 outcomes rest on an assumption, as the paper links no
code and leaves the detector, SNR and simulation settings open, and three
(`sim-ae-5db-higher`, `sim-ae-decreases-with-snr` and `sim-td-within-5ms`) are
marked seed-sensitive. The first verification round agreed with 14 of the 16
outcomes and gave `fig9-max-frequency-swing-higher` as partially reproduced
and `fig10-min-frequency-variable-in-stance` as not reproduced where the record
had reproduced; the author took the first and kept the second with the
disagreement recorded. The second round agreed with 15 and again held that
fig10 should be not reproduced; the author proposed that change, and a third
round reviewed that one claim and agreed. It pins version 1.0.1, where the
paper cites 1.0.0; the signal files are identical in both. The paper, Di
Nardo, Morbidoni, Fioretti and Strazza (Sensors 22(13), 4886), detects
co-contraction of tibialis anterior (TA) and gastrocnemius lateralis (GL) from
the coscalogram of a db4 continuous wavelet transform (CWT), and reports
perfect detection with small onset and offset errors on simulated sEMG, a
significant SNR gain from wavelet denoising in 30 walking subjects, agreement
in onset, offset and count with Bonato's double-threshold detector (DT), and
co-contraction in early stance and late swing with frequency content that
varies between phases. The claims were written from the version of record
without its figures; the paper has no supplement and links no code. The
denoising SNR rise reproduces in all 54 readings, and co-contraction in early
stance and late swing (Figure 7) reproduces with little weight, as CWT
intervals cover about 80% of each stride and the phase ranking rests on
differences under 0.005. Table 2's SNR values are not reproduced in any
reading, as the SNR estimate is not described. CWT finds 44.6% fewer intervals
than DT, and the early-stance offsets differ (369 against 68 ms, p = 4.1e-11),
with every DT variant giving the same outcome; the DT reference itself marks TA
active in much of mid stance. The fig9 outcome rests on four differences of 0.6
to 8.9 Hz, and fig10 on one combination that resampling shows to be a tie, both
with frequencies on the edges of the scale grid. In the simulation the two
readings of sigma give opposite results: under the Gaussian envelope used for
the outcomes precision is 79.1% and the error claims hold on the claim's seed,
and under a rectangular truncation precision is 92.2 to 96.9% and those claims
fail, so neither reproduces the whole section. Round 1 found the DT
miscalibrated (75 to 84% of samples active), the frequency measures set by the
grid, the simulation run under one reading of sigma and two outcomes decided by
the seed; in reply the DT took its noise level from the band-passed signal, the
rectangular truncation and a 10 to 1000 Hz grid were run, and seed sensitivity
was stated. Round 2 found sentences the outputs did not support, among them
that the DT timing was as expected and a raw SNR range, which were corrected,
and the leg reading averaging both legs was added. One question went to a
reader in `questions/nardo-2022.yaml`, whether the fig10 sentence means
variability within subjects. The author's run took about 40 minutes (05:22 to
about 06:00 UTC) and the notebook about 2 minutes at first and 393 s at the
end. During the first revision physionet.org stopped answering, and the files
were read from PhysioNet's S3 bucket and checked against `SHA256SUMS.txt`; in
the second one run failed on a dropped connection. The denoising reading that
thresholds CWT coefficients was not run, as a db4 CWT has no inverse in
PyWavelets.

Records S13 and S28 are one recording deposited twice, with the same SHA-256,
equal headers and the same subject rows, so the dataset holds 30 distinct
recordings, not 31, and the paper's subject 28, whose Table 2 SNRs differ from
subject 13's, is not in it (critical). In S21 the left-leg channel labels are
shifted by one channel in both versions, so the channel labelled "semg LT
TIB.A" holds a goniometer and the left GL read by its label is the TA
(critical). In version 1.0.0 the header of S1 lists the channels in the wrong
order, which 1.0.1 corrected (critical). The recordings last 2.0 to 5.3 min
(median 4.26) where the project describes around 5 min, and hold 13,917
heel-strike-to-heel-strike cycles over both legs against the paper's 16,315
(14,358 with S28), at a normal cadence of 47 to 61 cycles per minute per leg
(major). In 1.0.1 RECORDS lists S1 where the record is S01, every channel of
S01 and S21 is labelled mV, and in every record the footswitch channels are
labelled V (or mV) while holding an eight-level code (minor). Four questions
are put to the paper's authors: the CWT and DT detector settings, how the SNR
of Table 2 was estimated, the simulation settings and the reading of sigma,
and which legs, subjects, strides and groupings the walking results use.

The author's points on the protocol: it says to pin the version the paper
cites while the prompt pinned 1.0.1, which was followed; `data: elsewhere` and
`inputs` do not fit a simulation the author generates, which was listed as an
input with the paper's DOI; one simulation serves five claims while each claim
gets its own seed, and the seed of the claim the others depend on was used
with five-seed ranges reported; the rule of reproduced under one reading lets
fig9 and fig10 pass on edge cases across 48 combinations; no finding kind fits
counts that differ from the paper's, and `other` was used; the per-subject
claim needs Table 2's 120 numbers typed into the notebook despite the rule
against embedded numbers; and it is unclear whether a duplicate the checksum
list reveals counts as shown in the files, which was rated critical for the
verifier to review.

---

Most of the paper's main findings on wavelet detection of ankle co-contraction did not hold up in this data. In walking, the CWT method did not match the double-threshold reference: it found 44.6% fewer co-contractions and early-stance offsets about 300 ms later, under detector settings the paper does not give. Denoising raised the SNR of every signal, though Table 2's values were not matched, and co-contraction appeared in early stance and late swing, a result of little weight. On simulated signals, perfect detection and small timing errors never held together under either reading of the unstated simulation design. The stride count fell short because the recordings are shorter, and frequency differences between phases rested on the scale grid's edges.
