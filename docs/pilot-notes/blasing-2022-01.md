# blasing-2022, Blasing et al. 2022

Five claims reproduced on the dataset, six partially, four not reproduced and
none blocked; the claim on the Noise Stress Test database
(`morphsq-noise-stress-test`, `data: elsewhere`) is counted apart and was
reproduced. Fourteen outcomes rest on an assumption, most on the reading of Eq
1, the 3 to 20 Hz bandpass filter, the SOMNOtouch lead and the input to the
eplimited detector, none of which the paper fixes. The first verification
round agreed with 14 of the 16 outcomes: it gave
`table4-misclassification-rates` as not reproduced where the record had
partially reproduced, which the author took, as the criterion defines no
partial outcome, and `table5-misplaced-dominate` as not reproduced, which the
author kept as partial, as the criterion's partial clause holds on the
concentration part. After the fixes of that round `morphsq-and-sw-agree`
moved from not reproduced to reproduced. The second round agreed with all 16,
withdrew its objection on `table5-misplaced-dominate` and rated the NeXus
sampling rate finding critical; nothing was proposed after it, so there was
no third round. It pins version 1.0.2 of the PhysioNet record; the paper cites
1.0.1, whose files are byte-identical, and 1.0.0 differs only in its headers
and an extra `x001a` record. The paper, Blasing, Buder, Reiser, Nisser,
Derlien and Vollmer, "ECG performance in simultaneous recordings of five
wearable devices using a new morphological noise-to-signal index and
Smith-Waterman-based RR interval comparisons" (PLOS ONE, 2022), records 13
participants wearing five ECG devices at once (Faros, Hexoskin, NeXus,
SOMNOtouch and Polar) through rest, walking, a 2-back task and uphill walking,
and compares them by a morphological signal quality index (morphSQI), by beat
detection against a manual reference and by a Smith-Waterman alignment of RR
intervals. The claims were written from the version of record without its
figures, its supplement, Eqs 2 to 4 or its reference list, which were lost or
not supplied; the one linked repository holds only the unmodified base of the
authors' alignment code. The reference beat counts per phase match the paper
exactly (5623, 6235, 6106 and 9222), and heart and breathing rates reproduce
under every reading. The morphSQI rises with movement and quality improves
from P2 to P3 as the paper says, but the overall values are partial (Faros
0.0204 and NeXus 0.0313 fall just below tolerance) and only 7 of 16 per-phase
values match under the main reading, with P1 and P3 10 to 22% below the
paper. With a Butterworth filter of order 4 or a FIR filter in place of order
2 all four overall values are within tolerance, so that outcome rests on the
filter. The beat detection claims are partial: the device order by FP plus FN
is the paper's and the NeXus and Polar counts match, but Faros, Hexoskin and
SOMNOtouch give more errors, and Polar P4 has a misclassification rate of
0.108% against 0.02%. The detector is a line-by-line Python port of the C
code of the R package eplimited 1.1, checked on the 48 MIT-BIH Arrhythmia
records (99.38% of beats found, positive predictivity 99.48%) but not against
the package, as R was not installed. The Smith-Waterman counts do not
reproduce (at most 2 of 15 within tolerance), though the raw RR intervals
agree with the reference (median ratio 0.9994 to 1.0003), so the outcome
rests on the missing Eqs 2 to 4 and on how the sequences were cut. The
agreement of the two measures holds under 29 of the 32 combinations of
readings, but at the main reading Hexoskin (839) and NeXus (849) swap places
by 10 errors. Round 1 found that the NeXus files had been read at their
header rate of 8192 Hz, that the author's move of each detection to the
largest bandpassed value was not the paper's method, that the detector input
and the bandpass filter were each run under one choice only, and that the
coverage check rested on NaN counts; in reply the NeXus files were read at
8000 Hz, as the paper's Discussion says, the move became a variant, two
scalings, two filters and the MIT-BIH check were added, and the record gained
finding 9. Round 2 found sentences the outputs did not support, on the rest
phase range, the overall phase rows, the Table 5 conclusion and the coverage
check, which were corrected, and asked for a native-rate detector variant,
which gives 5 of 12 counts within tolerance and changes no outcome. No
question was put to a reader. The author's run took about 1 h 45 min (01:27
to 03:10 UTC), and the notebook ran in 8.4 min at first and 15.4 min at the
end; its first execution failed on a pandas alignment error and a missing
NeXus channel mapping, both fixed before the clean run.

The raw NeXus files of x004 to x013 give 8192 Hz in their EDF header, but the
signal was sampled at 8000 Hz (critical): read at the header rate their RR
intervals are 0.9775 to 0.9797 of the reference, and alignment gives 1369
insertions and 1293 deletions in place of 147 and 65; only the paper's
Discussion gives the 8000 Hz rate, and the dataset's documentation does not.
The NeXus ECG is labelled "Sensor-B:EEG" in the raw files of x001 to x003 and
in the preprocessed channel of every synchronized record, and its raw rate is
256 Hz in x001 to x003, with neither change documented. The SOMNOtouch
channels "EKG" and "EKG 1" hold the same signal (correlation 0.9995 in x004),
and the preprocessed SOMNOtouch channel follows "EKG", whose detection errors
(8838 FP plus FN) are second only to those of "EKG 1" (8969) against 505 for
EKG 3, without saying which lead it comes from. The reference annotation
holds 42413 beats where the paper reports 42364. The phase annotations mark
only phase starts and include "FAROS_Marker/Wrong Marker" (7 times) and
"Manual/Wrong running program" notes, so which marker starts each phase and
that each lasts five minutes has to be taken from the paper. In the paper, Eq
1 is garbled and the reference list is empty in the published text. Three
questions are put to the paper's authors: Eq 1, the signal, the filter and
the SOMNOtouch lead used for morphSQ; Eqs 2 to 4, how the RR sequences were
cut and what counts as misplaced; and which eplimited implementation was
used, at what input rate, and how peak HR is defined.

The author's points on the protocol: the prompt asked to pin 1.0.2 where the
protocol asks for the version the paper cites, 1.0.1, and the notebook shows
the two hold identical files; it does not say how to check the hash of WFDB
`.dat` files read through `wfdb`, so each was read whole and parsed by hand;
the rule of a match under one combination of readings grows to 120
combinations here and raises the chance of a match, so a main reading was
named and every combination shown; some criteria name no partial outcome;
a reading the claims file names needed outside code, which was pinned and
ported to Python; and the claims file's local alignment reading gives
degenerate results, as insertions are rewarded +0.9, and it is shown as a
variant.
