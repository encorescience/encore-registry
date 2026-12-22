# valerio-2024, Valerio et al. 2024

Nineteen claims reproduced on the dataset, five partially, four not reproduced
and 18 blocked, all 18 for missing data. Eleven outcomes rest on an assumption,
among them four of the five claims on silencing in Figure 6, which take
suppression indices (SI) above 0 to be required with light off only. The first
verification round agreed with 44 of the 46 outcomes and gave
`fig2d-standard-flat-within-sequence` and `fig5d-exposure-deep-only` as
partially reproduced where the record had reproduced; the author took both. The
second round agreed with all 46 but noted that the criterion of the Figure 2D
claim has no partial outcome; the author proposed not reproduced, and a third
round reviewed that one claim and agreed. It pins version 269976, the only
version listed. The paper, "Sequential maturation of stimulus-specific
adaptation in the mouse lemniscal auditory system" (Science Advances 10,
eadi7624), records units in the inferior colliculus (ICC), auditory thalamus
(MGV) and primary auditory cortex (A1) of awake mice at P20, P30, P40 and P50,
and reports that stimulus-specific adaptation, measured by the common SSA index
(CSI), matures before P20 in ICC, by P30 in MGV and by P50 in A1, that sound
exposure prevents the A1 decrease, that the decrease is in the deep layers, and
that corticothalamic projections are implicated in the maturation in MGV. The
claims were written from the version of record and its supplement, without the
main-text PDF, and the paper links no analysis code of its own. The dataset
holds the values plotted in the main figures and no recordings, so a match
supports the paper's statistics and does not test how CSI was computed. The CSI
claims of Figure 1 all reproduce, mostly with the printed F and df, as do the
effects of white noise and oddball exposure in Figure 4, the deep-layer
decrease of Figure 5D and the five silencing claims of Figure 6.
`fig3b-csi-spontaneous-uncorrelated` and `fig3d-csi-bandwidth-uncorrelated` are
not reproduced, as CSI correlates with spontaneous activity in ICC P30 (r =
0.62) and MGV P20 (r = -0.27) and with bandwidth in A1 P30 (r = -0.24); the
paper's own Table S1 prints the same. `figs3-bf-sampling` fails with
significant correlations in 4 of 12 groups with best frequency in octaves, and
the Figure 2D claim because the response to the standard is lower than to the
first standard in 4 of 12 groups, by 5 to 10%, though it is flat across
positions 1 to 9 and the reading that leaves out the first standard would give
reproduced. Oddball exposure also raises CSI in the superficial layers by the t
test (p = 0.011), and in fast spiking units the decrease at P50 is not
significant over all pairs of ages, so three Figure 5 claims are partial.
`fig2c-deviant-grows-with-standards` is partial because the mean response to
the deviant after 10 standards is above that after 2, and that above the
response after one, in only 9 of 12 groups, and `tables1-control-coefficients`
because 23 of its 36 coefficients are within tolerance and the 12 for the
threshold cannot be computed. The silencing results depend on units with a CSI
at or below 0 with light on: without them `fig6c-a1-silencing-lowers-mgv-csi`
would be partially reproduced and `fig6c-delta-csi-size`,
`fig6d-no-maturation-with-light` and `fig6h-l6-corticothalamic` (p = 0.047 as
deposited) not reproduced. Round 1 found that this other reading had not been
run for Figure 6C, that the row pairing of Figure 6H was unchecked, and that
the Figure 2D test never compared with the first standard; in reply the reading
was approximated over every pairing kept, the Figure 6H test was run over all
2485 pairings that keep the order (p from 0.007 to 0.12), and tests against the
first standard were added. Round 2 found five sentences that went further than
the outputs, which were corrected, and an unstated assumption that the CSI and
best frequency rows are the same units, which is now marked. The notebook ran
in 6 seconds, after a first version of 48 seconds with a slow search, and no
notebook run failed.

The data statement says that all data needed to evaluate the conclusions are in
the paper, its supplement or the dataset, but 18 of the 46 claims cannot be
tested on it (major): missing are the SI values, units with SI at or below 0,
responses to the deviant over the session, CSI without the first repetitions,
the properties of units of exposed mice, the light-off CSI and A1 recordings of
PV-ChR2 mice, and the ear, pupil and snout tracking, and there are no spike
times to recompute CSI from. The response threshold of Figure 3E is also
missing: columns 25 to 36 of `Data_Figure3.csv`, which the README describes as
threshold in dB SPL, hold best frequency in kHz, as their header says (major).
The rows of Figures 6C and 6D are not the same units at P30, P40 and P50,
although each row is described as a unit; added row by row they give light-off
CSI values up to 2.9 and down to -1.2, and Figure 6C has 85, 155, 79 and 106
units where the legend gives 101, 142, 80 and 105 (major). In Figure 6H the
light-on column has two unexplained blanks, and light off and light on
correlate at r = 0.68 in rows 25 to 64 but at -0.09 in rows 0 to 23 and -0.10
in rows 66 to 70, so the rows may not pair the same units at both ends, though
this does not show a shift (major). No file gives the mouse, the sex or an
identifier of a unit, so results cannot be broken down by animal or sex
(major). In `Data_Figure3.csv` the age labels of MGV and A1 read P20, P30, P30,
P40 where they should read P20, P30, P40, P50 (major). Five A1 units have a
best frequency of 78.8 to 90.5 kHz, above the 64 kHz that is the highest tone
of the Methods, and the Inf and NaN values in Figures 2C and 2D are not
explained (both minor). In the paper, the text on spontaneous activity and
bandwidth conflicts with Table S1, the printed p-values that can be matched
follow the plain Sidak correction where the Methods name Holm-Sidak, which
changes no outcome, and several printed statistics differ from the deposited
values, among them Figure 6C at P20, P = 0.0001 (0.0017 in the data), and the
Table S1 bandwidth coefficient of A1 P50, r = -0.2180 (-0.0218). Five questions
are put to the paper's authors: what the increase in the response to the
deviant compares, which comparison shows that the response to the standard does
not change and whether it includes the first standard, which tests and how many
comparisons gave the marks of Figures 5D, 5F and 5G, whether SI above 0 was
required with light on and which rows of Figures 6C and 6D are the same units,
and which units of Figure 6H have no light-on value.

The author's points on the protocol: the Dryad page has notebooks read
`/tmp/dryad/...` while the entry check rejects a quoted path starting `/tmp/`,
so the path was built in parts, which the check does not catch; "stream the
data" conflicts with staged files, and the Dryad page was followed, with each
file's SHA-256 checked on load; it does not say how to describe a match that
starts from the authors' own computed values; `measured` needs one number per
expected value, but 12 of the 36 in Table S1 cannot be computed, and it was
left out; the Reader section accepts a match under any reading of a number
where the Author section wants all readings to agree or an assumption, and the
Author rule was used for methods; it does not say whether a choice settled by
the data counts as an assumption; it does not cover a claim with one untestable
part, and `figs3-bf-sampling` was given an outcome because its testable half
already fails the criterion; and the breakdown by animal it requires is
impossible here and was recorded as a finding.
