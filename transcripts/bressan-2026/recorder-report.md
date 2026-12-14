# bressan-2026, Bressan et al. 2026

Eight claims reproduced on the dataset, three partially, four not reproduced
and four blocked, all four for missing data; the three parcel claims, which
also need the Allen atlas (`with_inputs`), are counted apart and are all
blocked as `metadata_insufficient`. Eight outcomes rest on an assumption,
most on the mouse's age in days standing in for the days after craniotomy of
Model 2, on Stim measured over the whole deposited hour and on the
interpolated Stim series used as deposited. The first verification round
agreed with 21 of the 22 outcomes and gave `fig2d-control-stim-005hz-peak` as
reproduced where the record had not reproduced, as the claim holds with Stim
taken as three 200 s segments; the author kept the whole-hour reading for
every Stim claim and gave the paper's support for it. The second round agreed
with all 22, and nothing was proposed after it, so there was no third round.
It pins version 0.260921.2038, the only published version. The paper,
Bressan, Long, Jiang et al., "Visual gamma stimulation causes prolonged
enhancement of low-frequency blood flow oscillations across superficial
cortical regions in mice" (J Cereb Blood Flow Metab), images cortical blood
flow with laser speckle contrast through a chronic cranial window in 18 awake
mice during and after 1 h of 40 Hz flicker (GENUS) or constant light
(Control), and reports that mean blood flow does not change while the power
of 0.2 to 0.4 Hz oscillations (VOP) rises during GENUS and stays above
Baseline and Control 30 min and 24 h later, across cortical regions. The
claims were written from the bioRxiv preprint's full text, without its
supplement; its equations are garbled in the text and the paper links no
code. The dataset holds region-of-interest blood flow series and maps, so the
spectral and mixed-model claims could be tested, with Python implementations
of MATLAB's CWT and of the R mixed-model tests, as R was not installed; the
parcel, whisking, isoflurane, longitudinal and craniotomy claims could not.
Mean blood flow is unchanged, and GENUS VOP is above Control at Stim (0.289)
and at 30 min (0.209) and above Baseline at 30 min (0.171). The GENUS rise
at Stim is 0.118 with p = 0.0500 (0.05003), about half the paper's 0.26 and
not below 0.05, so it is not reproduced; the first run, with 7 times the age
in weeks as covariate, gave p = 0.048 and partially reproduced, and round 1's
request for the age in days moved it. The drop from Stim to 0 min (-0.062, p
= 0.39) is not reproduced under any reading. The male coefficient of Model 1
is -0.0455 against -0.04 +/- 0.005, and the 24 h effect is partial, the value
matching under one normalization and both tests under the other. The 0.05 Hz
Control Stim peak lies at 0.0653 Hz with Stim as the hour, and no FFT or
Welch peak is within 0.025 Hz of the CWT peak. A question to a reader asked
whether the peak search of `fig1e-peak-frequency` should be bounded above,
since the Control Baseline spectrum peaked at 2.57 Hz, in the respiratory
range; the reader bounded it below 1 Hz, and the claim moved from not
reproduced to partially reproduced, every peak lying in 0.2 to 0.4 Hz but only
2 or 3 of 8 within 0.25 +/- 0.025 Hz. Round 1 found the coarse age covariate,
that the Stim reading was the author's own choice, and that the 26
interpolated Stim series had no sensitivity analysis; in reply the age in days
was used and three ways of handling those series were added, and a test on the
series recorded at 10 Hz showed that interpolation raises VOP by 7.2% on
average, which led the verifier to withdraw its synthetic estimate of a 6%
fall. Round 2 found that the interpolated series split cleanly by cohort and
that no variant followed the split; the variant was run, under which the GENUS
Stim rise would reproduce and the Stim contrast fall below tolerance (0.128),
and it was not adopted, as the paper's own Control results match that cohort's
series as deposited. Round 2 also found sentences the outputs did not support,
among them "most" Stim series with dark frames where 22 of 49 have them, which
were corrected. The author's work took about 35 minutes, and the notebook ran
in 97 s at first and 135 s at the end; the first notebook run got a 403 from
S3 on a HEAD request, and one `entry.py` call failed because the development
virtualenv shadowed the system Python, both fixed.

The Stim series of 26 sessions (7 GENUS, 19 Control) are linear
interpolations from 2 Hz to 10 Hz, where the paper says 7 GENUS and 7 Control
Stim recordings were made at 2 Hz, and nothing in the files marks them
(major). The 14 in sub-001 to sub-004 are the paper's 7 + 7; the other 12 are
every Stim series of the Control-only mice sub-013 to sub-018, whose Stim VOP
falls more as a group than that of the other Control sessions (-26% against
-2%), and the 0.05 Hz Control peak, the Control fall during Stim and the GENUS
against Control difference at Stim all rest on them. Days after craniotomy,
the covariate of Model 2, are not in the dandiset, nor is a craniotomy date
(major). The 73 x 73 BFI and "Vascular Oscillation Amplitude" maps, described
as registered, have no window mask, pixel size, landmark, transform, atlas or
widefield image, so the parcellation of Figure 4 cannot be repeated, and they
name the paper's VOP "VOA" (major). The whisker video, the 1 h isoflurane
recording, the 48 to 120 h recordings of six mice and the raw speckle images
are not in the dandiset (major). One GENUS session (sub-008, 2025-09-06) has
no Stim or 0 Min series. 22 of 49 Stim series hold unmarked runs of 4 to 13
near-zero dark frames, in 21 within the first 2 to 10 s, which dominate the
wavelet magnitude unless removed. Nine Stim series are shorter than the hour
(50.0 to 59.8 min), with no note of why. The map timestamps (0, 10, 70, 100,
1500) are labelled seconds but are minutes, and they are the only record of
when each period was taken. In the paper, the Methods give 24 Control
datasets at 24 h and the Results 23 (the dandiset has 24), the two list
different longitudinal timepoints, and the 95% CI printed for the 0.32
difference at Stim repeats the previous sentence's and does not contain 0.32.
Seven questions are put to the paper's authors: which part of the Stim hour
was used, which normalization, whether the tests against zero were adjusted,
how the dark frames were handled, how the FFT spectra of Supplementary Figure
S5 were formed, whether the days after craniotomy, map registrations and
whisker video can be added, and which Stim recordings were made at 2 Hz.

The author's points on the protocol: the claims file's reading "as
deposited" assumes the dataset marks the 200 s it used, where it deposits the
whole Stim hour, which was taken as that reading; it does not say what to do
when a model covariate is missing but the claim is still testable, and a proxy
was used as a stated assumption with variants; the clock check asks for
conditions or trial tables, which this dataset lacks; the rule for claims of
absence does not say what to do when a measurement reading flips the result,
and the adopted reading was marked assumed with both shown; and for
`fig5b-24h-vop` neither normalization meets the criterion's partial rule, and
partially reproduced was recorded as the effect is present under both.

---

In this data, the paper's main result held: low-frequency blood flow oscillations were stronger with gamma-frequency light flicker (GENUS) than with constant light, during stimulation and half an hour after, while mean blood flow did not change. The rise during stimulation over baseline fell just short of significance (p = 0.0500) and depends on how 26 unmarked interpolated recordings are handled, and the drop just after stimulation was not found. The effect a day later held only in part. The spread across cortical regions could not be tested, as the maps carry no atlas registration. Minor claims on spectral peak frequencies matched partly or not at all, and those needing whisker video or later recordings lack data.
