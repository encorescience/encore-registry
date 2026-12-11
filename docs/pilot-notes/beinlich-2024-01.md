# beinlich-2024, Beinlich et al. 2024

Eight claims reproduced on the dataset, two partially, 33 not reproduced and
five blocked, two for missing data (the fiber photometry of figs. S4 and S12),
two for missing metadata (the puff times of Fig. 1I and fig. S6) and
`fig3tx-microsphere-triggers-dip` as methods_underspecified; the five claims
the claims file marks `with_inputs`, the comparisons of BLI with the O2
electrode in Fig. 1F and figs. S3B, S3D, S5 and S8B, are counted apart, with
two not reproduced and three blocked for missing metadata, and
`fig1e-electrode-po2`, marked `data: elsewhere`, is left out of the counts,
though it was tested on the dataset's electrode traces and not reproduced. 40
outcomes rest on an assumption, every pocket claim on the adopted detection
reading. The first verification round agreed with 51 of the 54 outcomes and
gave `fig1i-whisker-raises-bli-awake` and `figs6-hyperemia-larger-awake` as
blocked where the record had partially and not reproduced, and
`fig4k-recurrence-unchanged` as partially reproduced where it had not
reproduced; the author took the first two, and in reply to the round's
problems changed 13 outcomes in all, to 9 reproduced, 1 partially, 36 not
reproduced and 8 blocked. The second round agreed with 52 and held that
`fig4m-burden-lower-when-running` should be not reproduced and
`figs9-no-pockets-in-mneongreen` partially reproduced; the author proposed both
changes, and a third round reviewed those two claims and agreed. It pins
version 0.240215.0831, the only published version. The paper, Beinlich et al.,
"Oxygen imaging of hypoxic pockets in the mouse cerebral cortex" (Science 383,
1471), images the bioluminescence (BLI) of GeNL expressed in cortical
astrocytes as a measure of tissue pO2, calibrates it against a Clark-type
electrode, and reports hypoxic pockets, local and transient drops in pO2, about
200 per 20-minute recording under ketamine/xylazine (KX), 48.2 s long and 27.2%
deep, that recur at the same places, lie near venules, and are fewer under
hypercapnia, isoflurane and locomotion and after microspheres stall
capillaries. The claims were written from the author manuscript, the
supplement and Data S1, with the paper's Matlab code; the code's manual
curation step cannot be repeated, as its decisions are not published. The
attempt ran three detection readings, the Methods', the code's, and code_b, the
code's parameters with its automatic filters and event boundaries, and adopted
code_b where the readings disagree, overriding the claims header, which names
the Methods reading as the main one: the Methods reading gives KX durations of
7.8 s against 48.2 s and 414.7 pockets per recording against 200, while code_b
gives 46.6 s and 211.6. Under code_b the Fig. 2 count, size, duration, diameter
and circularity reproduce, as do the hypercapnia rise of BLI (17.9 against
18.4), the shorter and smaller pockets of running mice, the unchanged
recurrence across states and the 36.5% fall during whisker stimulation
(fig. S15). The amplitudes do not: the KX decrease is 6.08% (minimum) against
27.2%, and no reading comes near the paper's. The round 2 verifier found that
code_b's event boundaries may be too wide (12.19% of the area covered against
2.43%, a mean decrease of -0.01%, hyperoxia durations of 90.1 and 121.4 s), so
its agreement on duration may be in part coincidental, and that the choice
decides seven outcomes. The calibration does not reproduce on the 5 trials in
the dataset (r2 0.711 against 0.82), and the timing claims are blocked because
the electrode and camera share no clock. The hypercapnia counts are partial
(direction and post hocs hold, values do not), and the microsphere, isoflurane,
hyperoxia, awake against KX and fig. S10 vessel claims are not reproduced.
`fig3tx-microsphere-triggers-dip` was run with a spot detection of the
attempt's own, which finds 931 to 8395 events against the paper's 261 and a BLI
change like that of random reference windows. Round 1 found that the Methods
active area kept the whole field on detrended frames, that the electrode was
placed on the camera's clock without a check, that the code's filters and event
boundaries were not run, that the whisker onsets were assumed, that the
scikit-image perimeter biased circularity, and that fig3tx and nm190910-01001
were not examined; in reply the active area was taken on raw frames, code_b and
Matlab's perimeter were added, the clocks were checked, and fig3tx and
nm190910-01001 were run. Round 2 found sentences the outputs did not support,
which were corrected, and in reply reading (b) of figs9 was run on a grid of
squares. The author asked a reader no questions. The author's session ran from
02:04 to about 05:53, and the clean run took 17, 30 and 18 min for the three
notebooks, with the IOSI notebook peaking at 8.6 GB; on the second revision's
re-run some running-group values moved slightly while the KX values did not,
which the author put down, unconfirmed, to the machine. Nothing failed.

The image series and the O2 electrode both start at 0 s in the calibration
files but do not share a clock (critical, raised from major in round 2): the
electrode recordings are 13 to 71 s longer than the BLI, no channel carries the
camera trigger the Methods name, and the BLI response to the pulses on the
electrode's fourth analog channel places the camera 4 to 17 s after the
electrode, of the size of the electrode lags. Of the 7 calibration sessions,
nm190823 holds a single BLI frame and nm190910-01001 holds no O2 steps, leaving
5 trials where the paper reports 9 from 6 mice (major). nm190910-01001 is
described as an O2 calibration, but its pO2 varies by 9.7 mmHg and its
electrode channel holds 10 pulses about every 60 s, after which BLI rises by
10.07%, so it appears to be a whisker session under KX, perhaps that of
fig. S5 (major). The 1 kHz channels clamp1 to clamp8 have no description, and
15 of the 16 whisker files hold no puff pulses, so the stimulus times are
missing there (major). The fiber photometry of figs. S4 and S12 is not in the
dataset, and the paper names no other archive for it (major). The image series
give 'um' as the unit of camera counts, the microsphere sessions say 1 um
microspheres where the Methods say 4 um, the hypercapnia files give CO2 from
300 to 600 s where the legend of Fig. 3A says 10 minutes, and the image series
of sub-FB2315 are named after FB2314, though their images differ (all minor).
Three questions are put to the paper's authors: whether the curated pocket
lists, or the parameters and outputs of each detection step, can be published
and how the amplitude of Fig. 2N is computed, how the microsphere stall events
were found, and whether the 25% active-area rule was applied to the raw
frames.

The author's points on the protocol: any edit to an entry, even a markdown
conclusion, forces the whole entry to re-run (65 min here), so the entry was run
twice, once for the numbers and once with the conclusions; the check wants
`inputs` for a claim marked `data: elsewhere` even when it was tested on the
dataset, and the paper's code repository was listed; there is no blocking
reason for a claim not attempted within the time limit that is not a
computation, and `other` was used; and there is no guidance for a criterion
reading that needs manual steps, such as the hand-placed squares of figs9.
