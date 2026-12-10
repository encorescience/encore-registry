I wrote `claims/findley-2021.yaml`. The quote checker passes: 41 claims, 41 quotes, 27 statistical values, 0 problems. Nothing is committed.

**Text read**
- The version of record from Europe PMC (PMC8169121, JATS). It has the main text, Materials and methods, and the legends of all figures, figure supplements and videos. eLife has no separate supplementary text.
- No PDF was supplied, so I never saw the figures. The AR-HMM equations are missing from the flattened text, but the prose around them describes the model.
- Nothing a claim needed was missing from the paper text.

**Code read**
- I read https://github.com/Smear-Lab/Olfactory_Search at commit a53d1c7. The paper archives revision fcb2c2a. The later commit only adds the AR-HMM code and thermistor protocols; the analysis scripts are the same.
- It holds the task control code with a data key, Python scripts for Figure 1E and Figure 2, and the AR-HMM fitting code.
- The Methods say the sniff, tracking, motif and occupancy analyses were done in MATLAB. None of that code is in the repository, so criteria for Figures 3 to 10 rest on the Methods and legends only.
- The Methods give a second address (SmearLab/Freely-moving-olfactory-search), which I did not read.

**Claims**
- 41 claims, all with quotes and criteria. 17 have statistics and 7 have expected values. 24 depend on other claims, mostly the AR-HMM fit and the two-cluster split.
- Where the code and the Methods disagree, the criteria follow the Methods and run the code's choice as a variant:
  - **Session exclusion:** the code excludes sessions on 100:0 performance and on high 0:0 performance (contamination). The Methods use 80:20 performance.
  - **Novel odor (vanillin):** the code compares all pinene sessions with all vanillin sessions. The legend compares the last pinene session with the first vanillin session.
  - **First 20 trials, 90:30 against 30:10:** the code uses a paired signed-rank test on running performance. The text says rank-sum.
  - **AR-HMM:** the cross-validation script fits with EM in the ssm package. The Methods say Gibbs sampling, not EM. The code's default of 400 samples keeping half differs from the Methods' 300 iterations keeping 100.

**Details the paper leaves open, with the readings named**
- **Sniff detection:** whether inhalation onset is a peak or a trough of the thermistor signal (main reading: a peak). Also whether the 5th/95th percentile sniff exclusion is per session, per mouse or over all sniffs.
- **Which data each test uses:**
  - For the Figure 2 rank-sum tests with two groups, pooled trials or per-mouse values.
  - For the binomial tests, whether they are one- or two-sided and whether trials are pooled across mice.
  - Whether the first 20 trials are counted per condition or per session.
- **Learning counts:** whether "within four sessions" and "over the next seven sessions" mean any session in the window or the last one.
- **AR-HMM:** the held-out split (20% at random, or five folds). The two excluded mice and the coordinate preprocessing are also unstated.
- **Clustering the transition matrix:** Ward hierarchical clustering or k-means with k = 2, each on log probabilities and on probabilities.
- **Shuffle tests:**
  - For Figures 5 and 7F, what is shuffled and which statistic is compared: modulation depth or the value at inhalation onset; state labels or sniff-to-kinematics pairing.
  - For Figure 10, how bins are called significant: the 0.5 to 99.5 percentile of the shuffles, or their full range.
- **Figure 8:** the window of the time histogram (±200 ms, variant ±500 ms).
- **Figure 10:**
  - Whether occupancy is normalized per bin or taken raw.
  - On which trials approach is higher near the chosen port (read as correct trials).
  - How the "first turn" is defined for stay and switch trials (2 cm or 5 cm from the port).
- **Vague words the paper gives no number for:** "common" switches back to investigation, "fast sniffing", head turns, and the gradient magnitude in the odor maps. Each criterion names the measure fixed here.
- **Standard choices that should not change outcomes:** smoothing widths, phase bins and the coherence estimator.

**Gaps that limit testing**
- Some claims use the thermistor-against-pressure recordings, the video calibration or the odor (PID) maps. The dandiset's description lists only tracking, sniff and trial statistics, so those claims may not be testable. Their criteria say so, and the author is to check.
- The Results give 25 mice for the first-session binomial test, but the Figure 2B legend gives n = 26. Both counts are shown in that claim.
