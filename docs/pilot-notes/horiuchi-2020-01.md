# horiuchi-2020, Horiuchi et al. 2020

Eight claims reproduced on the dataset, five partially, one not reproduced and
four blocked, all four for missing data. Nine outcomes rest on an assumption,
most on how the paper's 95% interval from saline, a shift or a distinct pattern
is to be judged. Both verification rounds agreed with all 18 outcomes, and
nothing was proposed after the second, so there was no third round. It pins
version 1, the only version. The paper, Horiuchi, Agetsuma et al., "CMOS-based
bio-image sensor spatially resolves neural activity-dependent proton dynamics
in the living brain" (Nature Communications, 10.1038/s41467-020-14571-y),
inserts a 128 x 32 pixel proton image sensor about 2 mm into the left V1 of
mice under urethane and reports pH changes during drifting gratings that differ
with the grating direction, are absent in HEPES-buffered saline and develop on
a sub-second order (nine mouse and three saline experiments). The claims were
written from the version of record and its Supplementary Information, with
Figs. 1 to 5 read from their legends and the Results, as no images of them were
supplied; the paper links no code. The dataset holds processed source data and
one histology image, not the recordings, so the attempt tests the paper's own
intermediate values. The contrast between brain and saline reproduces: more
mouse than saline pixels lie outside the saline interval in all eight
directions (Figs. 2c and 3), the median proportions over experiments are 5.9%
to 8.4% in mice and 3.6% to 4.6% in saline (Fig. 4), though with one value per
experiment that difference is not significant (p = 0.28), and the ANOVA of Fig.
5b gives F = 8.32, p = 0.0050. Several of these tests are weak, and the record
says so: the correlations between direction maps are about the same in saline
(-0.131) as in the mouse (-0.137), which gives no support for distinct
patterns, and all nine mice would also pass the 5% limit used for no change in
saline. `fig3a-direction-of-shift` is partial, with four of six directions
agreeing and 135 and 270 degrees reversed, and `fig5c-pooled-brain-vs-saline`
because Student's t-test gives p = 0.0034 over 72 against 24 values and 0.032
over 9 against 3 experiments, not p < 0.001. For `suppfig4b-time-constants`
every fast constant is below 1 s (5 to 332 ms), but none of the 32 fitted
values is within tolerance of the four printed ones, which the data do not
exclude either. The sensor specifications are partial, as the deposited traces
run at 43.5 frames/s and not 50, a grade that is a judgment because the
criterion has no rule for a partial result, and `suppfig1c-ph-levels-distinct`
because the voltage ranges overlap. The pH sensitivity is not reproduced, at
43.9 mV/pH against 51.6, on another calibration recording than the one behind
the printed value, which is not deposited. The defective-pixel share, the
insertion depth, the maps of significant pixels in Fig. 5a and the three
response types are blocked. Round 1 found that the sub-second result was nearly
empty, that the printed time constants had not been shown to be excluded, that
sorting pixels on the same trials that are averaged can by itself produce steps
at the stimulus edges, and that the counts of Fig. 5b bear on the blocked Fig.
5a claim; in reply the residuals at the printed constants, shifted time zeros,
a noise model and brain rows without the damaged sensor tip were added, and no
outcome changed. Round 2 found sentences the outputs did not support, among
them the dropped minus sign of the slow constants of a two-term exponential and
a statement on Fig. 5c that holds only for Student's test, which were
corrected. One question went to a reader in `questions/horiuchi-2020.yaml`,
whether the claims file is wrong to say that the ± at pH 4.01 cannot be an SD.
The author's first report counted nine reproduced and four partial, but its own
table lists eight and five. The author's work ran from 04:56 to 05:08 UTC, and
the notebook takes about 16 s. No analysis failed; one early shell command hit
a sandbox error and worked when repeated.

The item holds processed source data only: trial values, the significance map
of Fig. 5a, the brain border, the voltages of Supplementary Figs. 1a and 1b,
the light response of Supplementary Fig. 2 and the pixel time courses of
Supplementary Fig. 4a are not in it, and the paper offers them on request, so
four claims cannot be tested and the pixel statistics cannot be repeated
(major). The time courses of Supplementary Fig. 4b have a frame number and no
time or frame rate; the edges of the 2 s stimulus are 87 frames apart, which
gives 43.5 frames/s where the paper gives 50, and taking 50 makes every time
constant 13% too short (major). The item's title says the data were measured
"in the awake brain", and its description does not mention anesthesia, while
the paper says the mice were under urethane (major). Aberrant pixels are not
flagged: in the mouse map of Fig. 2c, 10 of the first 29 rows and 13 of the
last 17 vary more than 5 times as much as a typical row, and they decide the
sign of the mean pH change at 0 and 315 degrees (minor). Experiments are
"sample1" to "sample9" in Fig. 4 and "Mouse1" to "Mouse9" in Fig. 5 with
nothing that ties them (minor). In the paper, the ANOVA of Fig. 5b is printed
as an interaction with F(1, 95) = 8.32, where the source data give that F for
the main effect of brain against saline with 1 and 80 degrees of freedom, and
the interaction is F(7, 80) = 0.18, p = 0.99. The p < 0.001 of Fig. 5c is
reached by Welch's test on experiments and directions (3e-06) or by Student's
test on the eight means per direction in the workbook (p = 3.5e-05), which are
not the n = 9 and 3 of the legend. The axis of Supplementary Fig. 1d ends at
0.03 and leaves out two sensors with an SD of 0.0407 and 0.0497 at pH 4.01,
above the 0.027 the paper compares with, and Supplementary Figs. 1a and 1c
imply different sensitivities. The counts of significant pixels in Fig. 5b
(mean 24 in saline, 44 in mice, of 4096) are far below the 152 to 205 per
direction that the test described would pass by chance, while Supplementary
Fig. 4a shows nearly nine in ten brain pixels as significant (read by eye)
under a test of stimulus against pre-stimulus. Noise without any response,
sorted as the paper sorts pixels, accounts for 98.6% of the variance of the
deposited trace of Supplementary Fig. 4b, so the trace does not by itself show
a response, though that noise would pass only 0.8% of pixels. The questions put
to the paper's authors cover how the 95% interval was defined and how shifts
and distinct patterns were judged, the reference and any correction of the
pixel test, the equation, interval, trace and frame rate of the exponential
fit, the rule for a defective pixel, and how the tract was placed in V1.

The author's points on the protocol: it does not say whether the paper's own
intermediate values count as a test, and they were used where a claim's test
starts from them; it is unclear whether a claim should be blocked or tested
when only another recording of the same quantity is deposited, and the
sensitivity was tested with the limit stated; a reading found only in the data,
the per-direction means of Fig. 5c, is not in the criterion, and it was
reported as a finding; `measured` needs one number per expected value, and it
was left out for the sensor specifications; the limits for
`fig2d-no-change-in-saline` and `fig3b-no-shift-in-saline` are also met by the
mouse data, and they were applied as written; the partial rule for the time
constants depends on what "rising" means, and both meanings were run and one
adopted as an assumption; there is no guidance on evidence for claims judged by
eye; it asks for a `methods_unavailable` finding per open question, and related
questions were grouped into five; and an error in the claims file's reasoning
on the ± at pH 4.01 was not raised as a question at first, as it does not
affect the outcome.
