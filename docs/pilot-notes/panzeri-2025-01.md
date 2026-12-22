# panzeri-2025, Panzeri et al. 2025

Twenty-three claims reproduced on the dataset, two partially, two not
reproduced and eighteen blocked, all eighteen for missing data. One outcome,
`fig4c-task-variables-not-significant`, rests on an assumption: that the ridge
penalty is chosen once per session on the variance-weighted R2 of the ROIs, as
the code chooses one penalty for all SVD components. The first verification
round agreed with all 45 outcomes but raised problems that bore on them; in
reply `fig3d-unique-variance-localized`, which the verifier held could be
tested in part on the ROI traces, moved from blocked to not reproduced. The
second round agreed with all 45, and nothing was proposed after it, so there
was no third round. It pins version 0.251111.1144, the only published version,
which the paper's data statement cites. The paper, Panzeri, Thiem, Hoffmann,
Schillinger, Barapatre, Musall, Helmchen and Wahl, "Contralesional activity
reflects compensation, while brainstem detour pathways support skilled motor
recovery after stroke" (bioRxiv preprint, 2025), follows 21 Thy1-GCaMP6f mice
pulling a joystick before and after a photothrombotic stroke over the task
limb's sensorimotor cortex, in Sham, Stroke and Rehab (stroke plus extra
training) groups, with widefield calcium imaging of dorsal cortex and paw
tracking. It reports that only Rehab mice recover their reward rate and grasp
more accurately late after stroke, that ipsilesional M1 responses fall, that
contralesional M1 responses rise late in Rehab mice and that a ridge model
attributes the rise mainly to support-limb movements, and, from BDA tracing,
that Rehab mice sprout into the corpus callosum and ipsilesional brainstem
nuclei, with spinal sprouting at C2 in untreated stroke mice and at C8 in Rehab
mice. The claims were written from the preprint, its supplement (Tables S1 and
S2 and the legends of Figures S1 to S5) and the authors' code at commit
1b598239; the Methods' equations and the R model formula are images missing
from the text. The mixed models were fit in statsmodels with z tests in place
of lme4 and emmeans, and the ridge model to the dataset's 28 ROI traces in
place of the 100 SVD components. The reward rate, accuracy and grasp feature
contrasts of Figure 1 reproduce, as do the early and late ipsilesional M1
decrease, the late contralesional M1 increase in Rehab mice (Rehab - Stroke
0.360%, paper 0.360), its correlations with reward rate and finger bend, and
the support-limb account of Figure 4. Two contrasts reproduce only as Rehab -
Sham where the text labels them Rehab - Stroke. `fig1i-early-feature-correlations`
is partial: on all 42 early sessions rotation range does not correlate with
reward rate (r = 0.193, p 0.22), while the 39 sessions above 5% performance,
which the legend's n = 99 implies, give r = 0.476, -0.466 and 0.500, all within
tolerance; a reader is asked in `questions/panzeri-2025.yaml` which reading
decides. `fig4d-task-limb-prediction-correlations` is partial, with the
accuracy r out of tolerance (0.088 against 0.264). The cue plus reward contrast
of Figure 4C is 0.255% at BH p 0.032 where the paper has p = 0.072, and with a
penalty per ROI it is BH p 0.0596, which would reproduce the claim. In Figure
3D the task-limb and support-limb unique variance are highest in SSp-ll under
all five seeds, and the cue part cannot be tested without an auditory ROI; the
notes say ROI traces may rank regions differently from pixel maps. The three
lesion volume claims and the fifteen tracing claims of Figures 5, 6 and S5 are
blocked. Round 1 found that the filtered Figure 1I reading had not been run,
that fig4c, fig4e and fig4f sat near their thresholds under the ridge
substitute with no sensitivity run, that fig3d could be tested in part, and
that the inventory did not rule out a lesion measure in the files' text
fields; in reply the filtered reading, three Figure 4 variants (a penalty per
ROI, all grasps, and no excluded epochs) and a full /general inventory were
added, fig4c was marked assumed, and the fig2e text was corrected to 7 of 8
ROIs. Round 2 found that BH p values near 0.05 had changed between executions
and that sentences on fig2e and fig4b did not match the outputs; the cause was
the lbfgs optimizer, which stopped at a lower REML optimum for contralesional
MOs-lateral and reported convergence in one execution only, and the helper now
keeps the converged fit with the highest likelihood of four optimizers, which
changed no outcome. The notebook ran in about 21 minutes at first, with peak
memory around 1.4 GB, and about 31 minutes at the end. The keypoint variant of
Figure S3 was not run, as a load of all sessions with the keypoints did not
finish in 40 minutes, and during development a singular-matrix error in the
mixed model and NaN ROI traces in the ridge fit were fixed.

The paper says raw and processed data are on DANDI at this version, but the
dataset holds only the per-ROI dF/F of 28 regions, the behaviour and the trial
tables (major): the pixel-wise imaging and its SVD components, the ex vivo MRI
lesion volumes and all BDA tracing counts are missing, so 18 of the paper's 45
claims cannot be tested, the ridge model has to be fit to ROI traces, and
Figure 3D can be tested only per ROI and without its auditory part. Otherwise
the files match the paper's counts: 21 mice, 163 sessions (61 before stroke)
and 14115 rewarded grasps. In 11 sessions one or two ROI traces are entirely
NaN (mostly ipsilesional SSp-ll on post-stroke day 3), with no description
saying why. Five sessions of mouse M042 have a session_start_time on a
different date from the date in their session_description. The TaskLimbEpochs
table has an excluded class, 16 to 194 epochs a session (median 105), that
nothing in the files defines and the Methods do not name; whether these enter
the ridge model changes the fig4f outcome under one reading. Where the main
text and Table S1 disagree the data support the text: Table S1 gives p < 0.001
for the late Sham against Rehab reward rate where the text and the data give
p = 1, the text's late Rehab - Stroke contrasts of finger bend (-9.26 degrees)
and ipsilesional M1 (-0.441%) are Rehab - Sham here (-9.33 and -0.439), and the
printed interval [0.012, 0.017] of the late Rehab - Stroke reward rate excludes
its estimate 0.031. Two selections are visible only in legend counts: the 5%
performance filter behind Figure 1I's n = 99, and Figure 4A's 8247 grasps
against Figure 2D's 8112. Two questions are put to the paper's authors: the R
model formulas, the dF/F equations and the feature scaling of the
matched-movement analysis, and how the ridge penalty would be chosen on ROI
traces, or whether the SVD components can be deposited.

The author's points on the protocol: it does not say what to do when the
paper's methods need R and the entry is Python only, and statsmodels with z
tests was recorded as a deviation; it does not say whether a substitute the
data force is a deviation or an assumption, and fitting to ROI traces was
recorded as a deviation; it has no rule for a claim testable only in part, and
fig3d was blocked until round 1; `measured` covers only several matching
readings, and when none matched the first listed was recorded; and the clock
check's decoding recipe fits this data poorly, so grasp-aligned responses were
compared with onsets shifted by up to 4 s, with the reward delay and recording
end times.
