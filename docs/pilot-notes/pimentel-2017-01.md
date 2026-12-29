# pimentel-2017, Pimentel et al. 2017

Seven claims reproduced on the dataset, three partially and eight not
reproduced, and none blocked; the 15 claims on the CapnoBase benchmark
(Borealis doi:10.5683/SP2/NLB8IT, `data: elsewhere`) are counted apart, with
six reproduced, four partially and five not reproduced. Of the 33 outcomes, 24
rest on an assumption, mostly on details the paper leaves open: the signal
quality index (SQI), the Fourier spectra of two compared methods and how
Nilsson (2000), whose breaths were counted by eye, was automated. The first
verification round agreed with 30 of the 33 outcomes. It gave
`bidmc-comparators-mae-64s` as not reproduced where the record had partially,
which the author took, and `bidmc-karlen-retention` as partially reproduced,
which the author kept as reproduced after finding that the unpadded numbers
came from a mistake in the helper. It gave `capnobase-larger-window-trend` as
partially reproduced where the record had reproduced, and the author changed it
to not reproduced; the author also changed `capnobase-proposed-posthoc-32s`
from not to partially reproduced, unasked. The second round agreed with all 33
and withdrew its objection on Karlen's retention, and nothing was proposed
after it, so there was no third round. It pins version 1.0.0. The paper,
Pimentel et al., "Toward a Robust Estimation of Respiratory Rate From Pulse
Oximeters" (IEEE Transactions on Biomedical Engineering 64(8):1914-1923),
estimates the respiratory rate from the photoplethysmogram (PPG) by taking the
median of autoregressive spectra of many orders over three respiratory signals,
and compares it with four published methods on 53 BIDMC and 42 CapnoBase
recordings of 8 minutes, reporting median errors of 4.0 and 1.5 breaths per
minute with 32 s windows and over 90% of the data kept. The claims were written
from the version of record; the paper links no code, and its supplement was not
available, so `controlled-vs-spontaneous-no-difference` was tested with a test
and dataset assumed from the main text. Every claim could be tested. The SQI
keeps 96.0% and 97.0% of BIDMC windows at 32 and 64 s against 94 in the paper,
but in the adopted reading its flat-line part removes almost nothing and the
tolerance accepts 100%. The proposed method's median error on BIDMC is 5.43 at
32 s, inside the paper's interquartile range by 0.07, and 6.39 at 64 s against
2.7, where all 29 readings give 6.03 to 7.10. It is the highest of the five
methods at both sizes, and Nilsson's is the lowest (1.45 and 1.56, against 5.4
and 4.6), so the claim that the proposed method beats Nilsson at 64 s comes out
reversed. The methods differ on BIDMC at 32 s (p 3.5e-09), where the paper finds
no difference (p 0.068), but 540 of 5760 combinations of readings give p of 0.05
or more, all with Nilsson's rate taken from a spectral peak. That the method
underestimates rates of 12 to 25 reproduces (57.1% of windows under by more than
2, 3.3% over), and the low frequency of these estimates is weak evidence for the
paper's explanation. On CapnoBase the median error is 2.35 against 1.5 at 32 s,
and Nilsson is the most accurate method (0.45) where it is the least accurate in
the paper (10.5). The trend to lower errors with larger windows is not stable:
on CapnoBase the outcome recorded is the least frequent of the three, with 1280
of 5760 combinations. Round 1 found that the padded spectrum adopted for Karlen
went against the paper's own sentence on zero padding, that readings were varied
only one at a time, that the flat-line rule was the author's own and that the
beat matching was lenient; in reply the unpadded spectrum was adopted for Karlen
and Shelley, the combinations were run, a slip in the port of one beat detector
was corrected, and a question on how the claims file treats padding went to a
reader in `questions/pimentel-2017.yaml`. Round 2 found sentences the outputs
did not support, which were corrected, and that the combinations left out one
reading of the respiratory signal, from the PPG's troughs, which was added with
no outcome changed. The check of the detector ports against their MATLAB sources
was run outside the notebook. The author's run lasted from 15:09 to 16:16 UTC,
with the notebook at about 9 minutes, and the last run of the entry took about
11 minutes. During development a CapnoBase download was reset and one step was
too slow, both fixed.

The WFDB annotation files (`.breath`) lack 216 breath marks of annotator 1, in
50 of the 53 recordings (critical): every missing mark is at a sample that both
annotators marked, the CSV and MATLAB files hold them all, and the recordings'
header and notes files do not mention it. With the `.breath` marks the
annotators agree within 2 breaths per minute in 79.3% of the 32 s windows,
against 92.9% with the CSV marks, and annotator 1's rate changes by more than 1
per minute in 18.7% of windows, so the attempt used the CSV marks. The other
findings on the data are minor. The 53 recordings come from 46 subjects by the
IDs in the headers, where the paper and the dataset's description speak of 53
patients or stays, and one recording (bidmc18) has no age or sex. The 92.9%
agreement is itself below the paper's 97.5%, so either the marks differ from
those the paper used or the rate was formed differently. Nine recordings have a
PPG that runs up to between 3.1 and 4.0 where the other 44 reach at most 1, with
the same unit and no explanation. In the CSV and MATLAB files two breath lists
repeat a mark and two have a mark out of order. In the paper, the median age of
64.81 is the mean of the recordings' ages, whose median is 68, and the
respiratory-induced intensity variation is taken from the PPG's peaks in the
text and Figure 2(a) but from the troughs in the formula. The paper also leaves
out what is needed to rebuild the SQI, the automation of Nilsson, the filter and
sampling rate of Fleming, details of the proposed method's spectrum and series,
and how the rate is read from the spectra of Karlen and Shelley. The questions
put to the paper's authors are what the flat-line threshold was and which points
of the beats were matched, whether peaks or troughs and the noise term were
used, how the rate was taken from Nilsson's filtered signal, which filter and
sampling rate were used for Fleming, whether any spectra were padded, whether a
local peak was required and which divisor the standard deviation of Karlen's
estimates had, and whether the code or the per-window estimates can be shared.

The author's points on the protocol: the claims file asks for its first readings
as the main analysis, but its flat-line reading discards clean data, so other
readings were adopted as assumptions and the first ones run as variants; it does
not cover readings that keep no window, and the 1% and 5% flat-line thresholds
were listed and left out of the counts; it is unclear whether thresholds set by
the claims file count as `assumed`, and they were marked so; the archive guide
wants every file's SHA-256 in the header, which is impractical for this many
files, so the header has the hash of `SHA256SUMS.txt` and a cell prints
shortened hashes; `wfdb` version 7 needs an extra package for `pn_dir` and does
not expose bytes for hashing, so the helper decodes the files itself; it does
not cover ported GPL code, whose licences are listed in `entry.yaml` for
checking; the CapnoBase data are public but have their own terms of use; there
is no severity rule for a defect in one of several copies of the same data, and
the `.breath` defect was rated critical; and `papers/author-notes`, which the
protocol mentions, does not exist.
