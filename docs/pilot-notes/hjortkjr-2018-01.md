# hjortkjr-2018, Hjortkjaer et al. 2018

Nineteen claims reproduced on the dataset, one partially, one not reproduced
and seven blocked for missing data. Nine outcomes rest on an assumption, eight
of the reproduced ones and the partial one: most on the automatic cleaning
that stands in for the paper's cleaning by eye, on which three subjects are
excluded or on how the temporal response functions (TRFs) are fitted, one on
the level of the noise floor, and one because the paper names no test. Both
verification rounds agreed with all 28 outcomes and nothing was proposed, so
there was no third round. It pins Zenodo record 1158410. The paper,
Hjortkjaer, Marcher-Rorsted, Fuglsang and Dau, "Cortical oscillations and
entrainment in speech processing during working memory load" (Eur. J.
Neurosci., doi:10.1111/ejn.13855), records EEG in 22 listeners doing 1-back
and 2-back tasks on spoken numbers in low and high noise, and reports that
higher load lowers posterior alpha power, raises frontal theta power and
enlarges the pupil, and that load and noise both reduce entrainment to the
speech envelope. The claims were written from the full text and the peer
review file, without the figures; the toolbox the Methods link was read, but
it holds none of the paper's own scripts. The EEG claims could be tested; the
three on behaviour, the three on pupil size and the one comparing clean and
noisy envelopes could not. Alpha at Oz is lower in 2-back (F(1, 18) = 11.10,
p = 0.0037, against F = 30.15 in the paper), with a cluster of 39 posterior
and central electrodes (P = 0.0016), and theta at AFz is higher (F = 10.88,
p = 0.0040), each in every reading. The late TRF peak is at 156.2 ms, against
about 170 ms, and is later (by 18.3 ms) and smaller in high noise. Broadband
entrainment falls with load (p = 0.0008) and with noise (p = 0.0026) in all 16
readings, but their interaction, which the paper reports at p = 0.025, is
absent in all 16 (F = 0.23, p = 0.64). Delta and theta entrainment are above
the noise floor, but so is alpha when the floor is that of the group mean,
which makes that claim partial; with the floor of single subjects in each
condition it would reproduce. The effects of load on delta entrainment
(p = 0.039, 4 of 16 readings) and of noise on theta entrainment (p = 0.045, 10
of 16) are not robust, and that of load on theta entrainment (p = 0.016) is
lost with all 22 subjects kept (p = 0.094). Without cleaning, theta power at
AFz is lower in high noise (p = 0.0013), where the paper finds no effect.
Round 1 found that the cleaning and noise-floor choices decide some outcomes,
that two entrainment effects should not be called robust, that a window
labelled as before the noise included its onset, and that speech list and
noise level are confounded; in reply the removed components, a penalty sweep,
a rank test and tables with other subjects left out were added, and
`theta-entrainment-decreases-nback` was marked as assumed. Round 2 found that
much of the prose quoted a different run from the one printed, that the
derivative penalty was wrongly called the toolbox's default, and that the
effect of load on theta entrainment does not depend on excluding subject 6
alone; the processor code used by the ICA was then fixed and all text
rewritten from the new run. The author asked a reader no questions. The
author's session took under an hour, and the notebook ran in 11.4 minutes at
first and about 18 minutes at the end. Nothing failed in the final run; two
script errors on the way were fixed, and `tests/test_build_site.py` was not
run, as `pytest` is not installed.

The button presses and the pupil sizes of 15 subjects are not in the dataset,
which blocks six claims and the paper's rule that removes trials with under
25% of targets detected (major). It has the envelope of the clean speech only,
without the noise, the noisy mixture or the audio, so clean and noisy
envelopes cannot be compared (major). The EEG is raw apart from resampling,
with all 22 subjects and 40 trials each, and nothing says which channels,
components and trials the paper removed, which three subjects it excluded or
which had noisy mastoids; the effects near the threshold depend on this
(major). Each of the 20 speech lists was heard at one noise level only, ten at
each, which the paper does not say, so every effect of noise is also a
difference between two sets of lists. The other findings on the data are
minor. Time 0 is not described: it is the onset of the noise, with the speech
starting at 1.51 s, and the epochs start 3.5 s before the speech where the
paper's start 5 s before it. Bad electrodes are not marked; P2 is flagged as
bad by the attempt's rules in 12 of 22 subjects, and in subject 7 it carries
the same fast noise as four other electrodes. The first sample of a trial is
off in 16 of 22 subjects, which filtering turns into a transient at the start
of the epoch. In the paper, 40 mm is said to give 7.6 neighbours per electrode
on average, where the BioSemi template gives 3.8, with the same outcomes at 60
mm; the analysis code is not public, and the address given for the TRF code no
longer serves it. The questions put to the paper's authors are what was
removed in cleaning and which subjects were excluded, which penalty was used
and how trials were joined and r averaged, how the noise floor was computed,
and what comparison lies behind the statement that power and pupil size show
no decline specific to 2-back.

The author's points on the protocol: opening members of a zip in place gives
no checksum of the whole file, so the zip was streamed in order and hashed;
the claims file calls any outcome on an open detail assumed, while the
protocol takes the outcome all readings give, and `assumed` was set only where
readings differ or the paper names no test; there is no rule for a claim with
one of its measures missing, and the EEG part was tested with the gap recorded
as a deviation; it does not cover setting cleaning thresholds on the paper's
counts, which was done as the claims file allows, with 80 and 100 uV variants
shown; findings cells should load only what they need, but each file is about
147 MB, so they share one streamed subject through a cache; it does not say
whether derived intermediates may be kept on disk during development, and they
were kept in the temporary folder and deleted; and the 40 mm neighbourhood
does not give the paper's number of neighbours, so 40 and 60 mm were both run.
