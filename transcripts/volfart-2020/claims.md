# volfart-2020 · claims · run 51889606610

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; cat schemas/claims.schema.json | head -c 14000; grep -rl m8t391m . --include=* --exclude-dir=.git | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims | grep -i volf; ls claims/volfart*; cat papers/datasets/volfart-2020.yaml papers/volfart-2020.yaml 2>/dev/null; grep -rl m8t391m . --exclude-dir=.git | head
```

**Agent calls Bash**

```bash
head -c 11500 schemas/claims.schema.json
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 333 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000659.txt",
 "limit": 190,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-m8t391m.yaml; grep -n -i 'supporting\|S1 \(Fig\|Table\|Text\|Data\)\|github\|osf\|^#\|^=' paper/*.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '190,384p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat $(ls -t claims/*.yaml | head -400 | xargs grep -l "schema_version: 2" | xargs grep -lE "supplement(ary)? (figures?|files?)|legends" | head -1) | head -60; grep -n m8t391m -A12 targets/dryad.json | cut -c1-1500
```

```
xargs: grep: terminated by signal 13
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
# and 2.10), the figure legends or the supplement, and the details they leave open are named in
# the criteria.
[... 57 more lines not kept]
```

**Agent**

The main text is the version of record. I'm reading the Methods and supplement legends next.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000659.txt",
 "offset": 191,
 "limit": 90,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000659.txt",
 "offset": 281,
 "limit": 103,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/lw && cd $TMPDIR/lw && for r in letswave5 Letswave5 letswave6; do git clone --depth 1 https://github.com/NOCIONS/$r $r 2>&1 | tail -2; git -C $r log -1 --format='%H %ad'; done; ls; find . -iname '*snr*' -o -iname '*baseline*' -o -iname '*chunk*' -o -iname '*FFT*.m' | grep -v .git/ | head -40
```

**Agent calls Bash**

```bash
cd  grep -rhiE '± ?(is|are|values|as)|what (the )?"?±|does not (say|define|state).{0,40}±' claims/*.yaml | head -20
```

```
Cloning into 'letswave5'...
d56679cf23c9eaca6e33044f8b7d9afb75ffb3c8 Mon Mar 27 06:48:04 2017 +0200
Cloning into 'Letswave5'...
d56679cf23c9eaca6e33044f8b7d9afb75ffb3c8 Mon Mar 27 06:48:04 2017 +0200
Cloning into 'letswave6'...
7932ccfd570dc55ba1c5ae8e062147afce615496 Sun Sep 20 09:52:26 2026 +0200
Letswave5
letswave5
letswave6
./letswave5/GLW/GLW_chunkepochs.fig
./letswave5/GLW/GLW_stFFT.m
./letswave5/GLW/GLW_FFT.m
./letswave5/GLW/GLW_baselinesubtract.m
./letswave5/GLW/GLW_chunkepochs.m
./letswave5/GLW/GLW_baselinesubtract.fig
./letswave5/GLW/GLW_stFFT2.m
./letswave5/GLW/GLW_FFTfilter.m
./letswave5/GLW/GLW_SNR.m
./letswave5/GLW/GLW_SNR.fig
./letswave5/GLW/GLW_FFTmultinotch.m
[... 30 more lines not kept]
```

```
#   234.087 against 229.5). Tolerances below are 10% of each mean: the ± values are the spread over
    turn trials"). What "±1 cm clearance" means is not defined; readings (c) displacement at t = 1
    (the ± is the paper's, SEM or CI width in the code).
#   nearest the schema has. Tolerances on means printed with ± are the paper's SEM.
    mean accuracy. The printed ± values are s.e.m. over 1,000 random splits, too narrow to
#   and its ± is the population SD across subjects (the Average rows of Tables II and III equal
    AIC per mouse = AIC(model) - AIC(RL4p), averaged over the 5 mice (the ± is read as the
    spread (the ± values). Open are the blocks (readings, thirds of the 21 sessions as 7, 7 and
    what the ± is taken. Readings (a) significant on any of the six tests against the rest, the ±
    ± values, the paper's stated spread (the Quantification section calls every ± an SEM; their
  - "fig3b-phase-preference. The tolerance was an invented 36 degrees and the pass rule an invented four of six means; the protocol takes the paper's stated spread, so the tolerances are now the printed ± values and all six means must match (partial otherwise)."
    notebook had 300 points for P and 420 for E); the ± is the standard deviation of R over 1000
    monkey, ± as in fig4c-gain-performance-triangle. Order of steps is open: (a) gains averaged over
    variance 1; residuals averaged over splits per trial; Pearson R per monkey, ± as above.
    means over mice or (b) all points; the fit's ± is read as the standard error of the
    the reading that gives 0.692 ± 0.136 from Table 1 (20 rows give 0.697 ± 0.135). The ± is the
```

**Agent calls Bash**

```bash
cd $TMPDIR/lw; cat letswave5/LW/LW_SNR.m letswave5/LW/LW_SNR2.m letswave5/LW/LW_FFT.m letswave5/LW/LW_chunkepochs.m; wc -l letswave5/GLW/GLW_SNR.m; grep -n "LW_SNR\|String\|str2num\|std\|mean" letswave5/GLW/GLW_SNR.m | head -60; diff -rq letswave5 Letswave5 -x .git | head
```

```
function [outheader,outdata] = LW_SNR(header,data,dx1,dx2,operation,nextremes)
% LW_SNR
%
% Inputs
% - header (LW5 header)
% - data (LW5 data)
% - dx1 : begin of sliding baseline interval (bin)
% - dx2 : end of sliding baseline interval (bin)
% - operation : 'subtract','snr','percent'
%
% Outputs
% - outheader (LW5 header)
% - outdata (LW5data)
%
% Dependencies : none.
%
% Author :
% Andr� Mouraux
% Institute of Neurosciences (IONS)
% Universit� catholique de louvain (UCL)
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lw/letswave6; grep -rlE "zscore|num_extreme" --include=*.m . | head; f=$(find . -name 'RLW_SNR.m' | head -1); cat $f; git log -3 --format=%ad; grep -rn -i "aligning\|chunk" --include=RLW*.m -l . | head
```

```
./RLW/RLW_SNR.m
./RLW/RLW_baseline.m
./RLW/RLW_resample.m
./external/fieldtrip/pos2dim.m
./GLW/GLW_baseline.m
./GLW/GLW_SNR.m
./LW/LW_SNR.m
function [out_header,out_data,message_string]=RLW_SNR(header,data,varargin);
%RLW_SNR
%
%SNR
%
%varargin
%'xstart' (2)
%'xend' (5)
%'operation' ('subtract')
%'num_extreme' (0)
%
%
% Author : 
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt
try:
    from scipy.stats import f,t
    for F,a,b in [(13.87,2,22),(4.92,2,22),(5.996,2,38),(24.48,2,38),(3.533,2,38),(5.003,1,19),(1.247,1,19),(8.498,1,19),(14.325,2,38),(.883,2,38),(8.561,1.386,26.34),(.935,2,6)]: print(F,a,b,f.sf(F,a,b),'d',2*sqrt(F*a/b))
    for x in(2.726,1.509,1.208):print(x,2*t.sf(x,19))
except ImportError as e: print(e)
E
```

```
No module named 'scipy'
```

**Agent calls Bash**

```bash
cat > claims/volfart-2020.yaml <<'EOF'
# Claims for Volfart, Jonas, Maillard, Colnat-Coulbois & Rossion (2020), PLoS Biology,
# "Neurophysiological evidence for crossmodal (face-name) person-identity representation in the
# human left ventral temporal cortex", doi:10.1371/journal.pbio.3000659.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, JATS XML from PubMed Central (PMC7159237), flattened: main text,
# Materials and methods, and the legends of the supplement (S1 to S9 Fig; the article has no other
# supplement). No PDF was supplied and no figure image was opened; no number below is read from a
# figure.
#
# Code read. The paper links no analysis script of its own. It links the toolbox it used, Letswave 5
# (github.com/NOCIONS/Letswave5, commit d56679cf) and its successor Letswave 6
# (github.com/NOCIONS/letswave6, commit 7932ccfd). Read there: LW_SNR.m, LW_FFT.m, LW_chunkepochs.m
# and RLW_SNR.m. They settle three points the Methods leave open. The Z-score divides by the sample
# standard deviation (Matlab std, n - 1). The extremes left out of a baseline are one maximum and
# one minimum taken after the bins of both sides are pooled (when the number of extremes is 1). The
# amplitude spectrum is abs(fft)/N, doubled when half the spectrum is kept. The bin settings the
# authors typed into the toolbox are not recorded in it.
#
# Data the paper used, as it reports them.
# Experiment 1, scalp EEG. 12 participants, 128-channel Biosemi ActiveTwo, 512 Hz, one condition
#   (Face Name), four base identities (B. Pitt, J. Depp, D. Trump, V. Putin), eight sequences of 60 s
#   (two per identity) with 2 s of fade-in and 2 s of fade-out.
# Experiment 2a, scalp EEG. 22 participants recorded, 20 analysed (one male and one female excluded
#   for artifacts), same system, two base identities (D. Trump, V. Putin) by three conditions, Face
#   Name (FN), Face Only (FO) and Name Only (NO), each sequence presented twice (12 sequences).
# Experiment 2b, intracerebral EEG (SEEG). 7 epileptic patients, 512 Hz, the same three conditions,
#   6 sequences (one session) or 12 (two sessions, 4 patients); 196 contacts in the left ventral
#   anterior temporal lobe (ATL) and 41 in the left posterior temporal lobe (PTL).
# In all of them stimuli appear at 4 Hz and the identity changes every 7th stimulus (4/7 = 0.571
# Hz). The printed harmonics (6F = 23.994 Hz, 9F = 35.991 Hz) put the real base rate at 3.999 Hz.
# Also measured: detection of colour changes of the fixation cross, and a questionnaire on the faces.
#
# Methods common to the scalp claims (Methods, Experiment 1, EEG analysis; Experiment 2a was analysed
# "exactly as in Experiment 1"). Band-pass 0.1 to 100 Hz (fourth-order zero-phase Butterworth), notch
# 0.5 Hz wide at 50 Hz and harmonics, downsampling to 256 Hz, epochs, common average reference. Each
# epoch is cropped from 2 s after onset to an integer number of 0.571 Hz cycles (printed as "15.235
# bins", that is 15,235 samples or 59.5 s, 34 cycles). Epochs are averaged, then an FFT gives the
# amplitude spectrum.
#   Identity-oddball response. Six chunks of 31 bins centred on harmonics 1 to 6 (0.571 to 3.427 Hz)
#   are summed for each participant, and the baseline is subtracted from the centre bin.
#   Base response. The same at 4 Hz and its harmonics (6 in Experiment 1, 9 in Experiment 2).
#   Significance. Z = (centre bin - mean of 22 surrounding bins) / their standard deviation, one
#   tail; Z > 1.65 is p < 0.05 and Z > 3.1 is p < 0.001 (both as printed); p < 0.01 is Z > 2.33 (the
#   same normal conversion).
#   Regions (ROIs). Experiment 1, LOT = P9, PO9, PO11; ROT = P10, PO10, PO12; middle = Oz, OIz, Iz.
#   Experiment 2, LOT = I1, POI1, PO11, PO9, P9; ROT = I2, POI2, PO12, PO10, P10. (The S2 Fig legend
#   swaps the side of the Experiment 1 labels; the Results are followed.)
#   Tests (Methods, Statistical testing). One- or two-way repeated-measures ANOVA, Greenhouse-Geisser
#   corrected when sphericity is violated, with Bonferroni-corrected post hoc tests, and paired t
#   tests; Friedman and Bonferroni-adjusted Wilcoxon signed-rank tests when normality is violated.
#   Each criterion uses the test the Results report for that finding.
#
# Details the paper leaves open, with the readings its text allows. Criteria cite them by letter. The
# outcome is the one all readings give; where they differ, the protocol's rule for open details
# applies. For a claim of absence the paper's test decides, and the readings are shown.
#   B. Baseline bins, scalp. "the 20 surrounding bins", without the adjacent bin and without the local
#      maximum and minimum. (a) bins 2 to 11 on each side (20 bins), of which the two extremes are
#      dropped, leaving 18; (b) bins 2 to 12 on each side, of which the two extremes are dropped,
#      leaving 20.
#   Z. Z-score bins, scalp. "22 surrounding bins (11 bins on either side, no exclusion of the local
#      maximum and minimum amplitude bins)", silent on the adjacent bin. (a) bins 1 to 11 on each
#      side; (b) bins 2 to 12 on each side, as the SEEG Methods state for the same measure.
#   A. Averaging of epochs across base identities. (a) all sequences of a participant and condition
#      are averaged in the time domain before the FFT ("Resulting epochs were then averaged"); (b)
#      averaged in the time domain within each identity, and the amplitude spectra averaged over
#      identities (epochs were segmented with one trigger per identity).
#   P. Artifact handling. The Methods do not name the three Experiment 1 participants corrected by
#      ICA, the components removed, the interpolated channels, or the counterparts in Experiment 2.
#      If the deposited data are already preprocessed they are used as they are. Otherwise (a) no ICA
#      and no interpolation; (b) ICA only where blinks exceed the paper's 0.15 per second, removing
#      the blink component. Which electrodes were interpolated cannot be recovered from the paper.
#   N. Noise level. "standard deviation of amplitudes in the bins surrounding the identity-oddball
#      frequency, i.e., 22 bins". (a) taken on the chunk summed over six harmonics; (b) taken around
#      0.571 Hz alone. Bins as in Z (scalp) or as in the SEEG Methods.
#   The meaning of the "±" after each mean is not stated, so it is not used as a tolerance; every
#   tolerance is 10% of the reported value.
#   The order of averaging electrodes and subtracting the baseline is also not stated. It matters only
#   through the two dropped extremes; the spectra of the ROI's electrodes are averaged first ("mean
#   amplitude of pooled electrodes", Fig 2 legend).
#
# Methods common to the SEEG claims (Methods, Intracerebral EEG analysis). No preprocessing; sequences
# cropped to 30,471 samples between fade-in and fade-out, averaged in the time domain per condition and
# participant (all sessions together), FFT; segments of 0.8 Hz centred on harmonics 1 to 6 are summed;
# Z = (centre bin - mean) / standard deviation of 22 surrounding bins (bins 2 to 12 on each side). A
# contact responds in a condition when Z > 3.1. FN exceeds the controls when the Z-score of the summed
# segments of the spectrum FN - (FO + NO) exceeds 1.65. These steps are fully specified.
#
# Inconsistencies in the paper, recorded and not resolved here. The two-way ANOVA on Experiment 2 ROIs
# prints F(2,38) = 5.996 with p < 0.001 and d = 2.27; that F gives p = 0.0055, while d = 2.27 fits an F
# near 24.5 (every other d printed with an F agrees with 2*sqrt(F*df1/df2)). The PTL contacts are said
# to come from "the same 7 participants" (Results) and from 4 participants (Methods).
schema_version: 2
paper: doi:10.1371/journal.pbio.3000659
claims:
- id: exp1-scalp-harmonics
  statement: In Experiment 1, averaged over the whole scalp, the EEG shows significant responses at
    harmonics 3, 4, 5 and 6 of the identity-change frequency.
  source: Results, Experiment 1, Face-name responses, paragraph 1
  quote: When considering the average of activity across the whole scalp, we found significant oddball
    responses at harmonics 3, 4, 5, and 6 (1.714 Hz, 2.285 Hz, 2.857 Hz, and 3.428 Hz; p < 0.01 for the
    third harmonic, p < 0.05 for the fourth harmonic, and p < 0.001 for the fifth and sixth harmonics)
  statistics:
  - about: third harmonic against surrounding bins
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 12 participants, grand average
  - about: fourth harmonic against surrounding bins
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 12 participants, grand average
  - about: fifth and sixth harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 12 participants, grand average
  criterion: The amplitude spectrum is averaged over the 128 channels and the 12 participants, and the
    Z-score taken at each harmonic (Methods, Experiment 1, EEG analysis). Reproduced when harmonics 3
    to 6 all have Z > 1.65; partially reproduced when three of the four do. The Z-scores of harmonics 1
    and 2, which the paper does not list as significant, and the printed p levels are reported beside
    it. Open details Z, A and P.
- id: exp1-topography
  statement: The identity-oddball responses of Experiment 1 lie over bilateral low occipito-temporal
    sites, below electrodes PO7 and PO8.
  source: Results, Experiment 1, Face-name responses, paragraph 2; Figures 2 and 3A
  quote: Face-name responses were found over bilateral low occipito-temporal sites, below electrodes PO7
    and PO8
  criterion: The paper shows this with group maps of the baseline-corrected sum of six harmonics (Fig
    3A) and defines its ROIs from them; it gives no test. Judged on that same map. Reproduced when the
    channel with the largest group amplitude in the left hemisphere is one of P9, PO9 and PO11, and in
    the right hemisphere one of P10, PO10 and PO12; partially reproduced when this holds on one side.
    Open details B, A and P.
- id: exp1-roi-harmonics
  statement: In Experiment 1 all six identity-oddball harmonics are significant in both the left and the
    right occipito-temporal ROI.
  source: Results, Experiment 1, Face-name responses, paragraph 2; Figure 2
  quote: When considering only responses on pooled electrodes in the left and right ROIs (average of
    responses on the 3 electrodes in each ROI), all identity-oddball harmonics were significant in both
    hemispheres ( p < 0.05)
  statistics:
  - about: each of six harmonics in each ROI, against surrounding bins
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 12 participants, grand average
  criterion: The group amplitude spectrum averaged over the three electrodes of each ROI, with the
    Z-score at each harmonic (Methods, Experiment 1, EEG analysis). Reproduced when all 12 values (six
    harmonics, two ROIs) have Z > 1.65; partially reproduced when more than half do. Open details Z, A
    and P.
- id: exp1-roi-middle-lower
  statement: In Experiment 1 the identity-oddball response differs between the three ROIs, being lower
    over the middle occipital ROI (0.654 uV) than over the left (1.09 uV) and right (1.12 uV)
    occipito-temporal ROIs.
  source: Results, Experiment 1, Face-name responses, paragraph 3; Figure 3A
  quote: We found a significant difference in baseline-corrected amplitudes (μV) between the three ROIs
    ... the amplitude of responses in the middle ROI (0.654 μV ± 0.40) was significantly lower than in
    occipito-temporal ROIs
  statistics:
  - about: effect of ROI
    test: one-way repeated-measures ANOVA
    statistic: F(2,22) = 13.87, d = 2.26
    p: 0.0001
    n: 12 participants
  - about: middle against right ROI
    test: post hoc test
    p: 0.0003
    corrected: Bonferroni
    n: 12 participants
  - about: middle against left ROI
    test: post hoc test
    p: 0.008
    corrected: Bonferroni
    n: 12 participants
  expected:
  - quantity: identity-oddball amplitude, left ROI
    value: 1.09
    tolerance: 0.109
    unit: uV
  - quantity: identity-oddball amplitude, right ROI
    value: 1.12
    tolerance: 0.112
    unit: uV
  - quantity: identity-oddball amplitude, middle ROI
    value: 0.654
    tolerance: 0.0654
    unit: uV
  criterion: Per participant, the baseline-corrected sum of six harmonics in each ROI; a one-way
    repeated-measures ANOVA on ROI (Greenhouse-Geisser corrected when sphericity is violated) and
    Bonferroni-corrected paired post hoc tests (Methods, Statistical testing). Reproduced when the ROI
    effect and both post hoc tests against the middle ROI have p < 0.05 with the middle ROI lower, and
    the three means are within tolerance; partially reproduced when the tests hold and a mean does not.
    Open details B, A and P.
- id: exp1-left-right-equal
  statement: In Experiment 1 the identity-oddball response does not differ between the left and the right
    occipito-temporal ROI.
  source: Results, Experiment 1, Face-name responses, paragraph 3; Figure 3A
  quote: no difference was found between face-name responses in the LOT and ROT regions (1.09 μV ± 0.48
    and 1.12 μV ± 0.49, respectively; p = 1)
  statistics:
  - test: post hoc test
    p: 1
    corrected: Bonferroni
    n: 12 participants
  criterion: A claim of absence, judged on the paper's test, the Bonferroni-corrected post hoc comparison
    of the left and right ROIs after the one-way repeated-measures ANOVA of exp1-roi-middle-lower.
    Reproduced when p is at least 0.05. The mean difference is reported either way. Open details B, A
    and P.
- id: exp1-roi-noise-equal
  statement: In Experiment 1 the noise level around the identity-oddball frequency does not differ between
    the lateral ROIs and the middle occipital ROI.
  source: Results, Experiment 1, Face-name responses, paragraph 3; S1 Fig
  quote: the standard deviation of the noise (standard deviation of amplitudes in the bins surrounding the
    identity-oddball frequency, i.e., 22 bins) at the electrodes of each ROI was not different between
    the lateral (left and right) ROIs and the middle occipital ROI (F(2,6) = 0.935, p = 0.443)
  statistics:
  - test: one-way ANOVA
    statistic: F(2,6) = 0.935
    p: 0.443
    n: 9 electrodes, 3 in each ROI
  criterion: A claim of absence. The degrees of freedom (2,6) are those of a one-way ANOVA with the nine
    electrodes as units and ROI as a between-electrode factor. Reproduced when its p is at least 0.05.
    Open detail N, and whether an electrode's value is (a) the mean over participants of each one's
    standard deviation ("mean standard deviation of the noise", S1 Fig legend) or (b) the standard
    deviation in the grand-averaged spectrum. Open details A and P.
- id: exp1-individual-significance
  statement: Every one of the 12 participants of Experiment 1 shows a significant identity-oddball
    response, with Z-scores from 2.59 to 11.60.
  source: Results, Experiment 1, Face-name responses, last paragraph; S2 Fig
  quote: at the individual level, significant responses were found in 100% of participants for the sum of
    harmonics across all electrodes of the bilateral ROIs and across identities (Z-score range across
    subjects = 2.59–11.60; all p- values < 0.01)
  statistics:
  - about: each participant's response against surrounding bins
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 12 participants, each tested alone
  expected:
  - quantity: participants with a significant response
    value: 100
    tolerance: 0
    unit: "%"
  - quantity: lowest Z-score across participants
    value: 2.59
    tolerance: 0.259
  - quantity: highest Z-score across participants
    value: 11.6
    tolerance: 1.16
  criterion: Per participant, the spectrum averaged over the six electrodes of the two ROIs (S2 Fig
    legend), six harmonic chunks summed, and the Z-score at the centre bin. The share has no tolerance
    because the claim is that all participants respond. Reproduced when all 12 have p < 0.01 (Z > 2.33)
    and both ends of the range are within tolerance; partially reproduced when all 12 have Z > 1.65 but
    the range or the stricter level fails. Open details Z, A and P.
- id: exp1-base-harmonics
  statement: In Experiment 1 the general visual response at the 4 Hz base rate is significant up to its
    sixth harmonic, averaged over all electrodes.
  source: Results, Experiment 1, Base frequency responses, paragraph 1; Figure 3A
  quote: there were clear significant base responses ( p < 0.001) up to the sixth base harmonic (6F =
    23.994 Hz) when considering the average of all electrodes
  statistics:
  - about: each of the first six base harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 12 participants, grand average
  criterion: The amplitude spectrum averaged over the 128 channels and the 12 participants, with the
    Z-score at each base harmonic. Reproduced when harmonics 1 to 6 all have Z > 3.1; partially
    reproduced when all six have Z > 1.65. Open details Z, A and P.
- id: exp1-base-roi
  statement: In Experiment 1 the base response differs between ROIs, with a trend for the left ROI (2.20
    uV) to be lower than the middle (2.99 uV) and the right (3.19 uV), which do not differ.
  source: Results, Experiment 1, Base frequency responses, paragraph 2; Figure 3A
  quote: A significant difference was found between ROIs (F(2,22) = 4.92, p = 0.017, d = 1.34). Post hoc
    analysis showed a trend towards statistical difference between the LOT (2.20 μV ± 0.26) and middle
    ROI (2.99 μV ± 0.26) ( p = 0.059) and between the LOT and the ROT (3.19 μV ± 0.43) ( p = 0.065) but
    no difference between the middle ROI and the ROT ( p = 1)
  statistics:
  - about: effect of ROI
    test: one-way repeated-measures ANOVA
    statistic: F(2,22) = 4.92, d = 1.34
    p: 0.017
    n: 12 participants
  - about: left against middle ROI
    test: post hoc test
    p: 0.059
    corrected: Bonferroni
    n: 12 participants
  - about: left against right ROI
    test: post hoc test
    p: 0.065
    corrected: Bonferroni
    n: 12 participants
  - about: middle against right ROI
    test: post hoc test
    p: 1
    corrected: Bonferroni
    n: 12 participants
  expected:
  - quantity: base amplitude, left ROI
    value: 2.20
    tolerance: 0.22
    unit: uV
  - quantity: base amplitude, middle ROI
    value: 2.99
    tolerance: 0.299
    unit: uV
  - quantity: base amplitude, right ROI
    value: 3.19
    tolerance: 0.319
    unit: uV
  criterion: Per participant, the baseline-corrected sum of the first six base harmonics in each ROI; a
    one-way repeated-measures ANOVA on ROI with Bonferroni-corrected post hoc tests. Reproduced when the
    ROI effect has p < 0.05, the left ROI is the lowest, and the three means are within tolerance;
    partially reproduced when the effect and the order hold and a mean does not. The post hoc p-values,
    which the paper calls trends, are reported and do not decide. Open details B, A and P.
- id: exp2-harmonic-range
  statement: Averaged over the participants, conditions and electrodes of Experiment 2a, the second to
    sixth identity-oddball harmonics and the first nine base harmonics are significant.
  source: Results, Experiment 2a (scalp EEG), paragraph 2
  quote: The first six oddball harmonics (0.571 Hz, 1.714 Hz, and so forth; p < 0.001 for the second to
    the sixth harmonic) and the first nine consecutive base harmonics (4 Hz, 7.998 Hz, and so forth; all
    p -values < 0.001) were taken into consideration
  statistics:
  - about: second to sixth identity-oddball harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average over conditions
  - about: first nine base harmonics against surrounding bins
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average over conditions
  criterion: The amplitude spectrum averaged over the 128 channels, three conditions and 20 participants,
    with the Z-score at each harmonic. Reproduced when oddball harmonics 2 to 6 and base harmonics 1 to 9
    all have Z > 3.1; partially reproduced when all have Z > 1.65. Open details Z, A and P.
- id: exp2-scalp-harmonics-by-condition
  statement: Averaged over all electrodes, more identity-oddball harmonics are significant in the Face
    Name condition (second to sixth) than in Face Only (fifth and sixth) and Name Only (none).
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 1
  quote: In the Face Name condition, clear oddball responses were found at the second, third, fourth,
    fifth, and sixth harmonics ... In the Face Only condition, only the fifth and sixth oddball harmonics
    reached significance (respectively, p < 0.01 and p < 0.05), while in the Name Only condition, no
    oddball harmonic reached significance.
  statistics:
  - about: Face Name, second harmonic
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Name, third to fifth harmonics
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Name, sixth harmonic
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Only, fifth harmonic
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Only, sixth harmonic
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 20 participants, grand average
  expected:
  - quantity: significant harmonics, Face Name
    value: 5
    tolerance: 0.5
  - quantity: significant harmonics, Face Only
    value: 2
    tolerance: 0.2
  - quantity: significant harmonics, Name Only
    value: 0
    tolerance: 0
  criterion: Per condition, the amplitude spectrum averaged over the 128 channels and 20 participants, with
    Z > 1.65 at each of the six harmonics counted as significant. Reproduced when the three counts match;
    partially reproduced when Face Name has more significant harmonics than each control condition but a
    count differs. Open details Z, A and P.
- id: exp2-scalp-face-name-larger
  statement: Averaged over all electrodes, the identity-oddball response is larger in the Face Name
    condition (0.32 uV) than in Face Only (0.12 uV) and Name Only (0.09 uV).
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 1
  quote: Post hoc tests demonstrated a larger amplitude at the sum of oddball frequencies in the Face Name
    condition (0.32 μV ± 0.25) compared to Face Only (0.12 μV ± 0.10, p = 0.003) and Name Only (0.09 μV ±
    0.13, p = 0.002) conditions.
  statistics:
  - about: effect of condition
    test: Friedman test
    statistic: chi2(2) = 10.80, d = 2.17
    p: 0.005
    n: 20 participants
  - about: Face Name against Face Only
    test: post hoc test (Wilcoxon signed-rank by the Methods)
    p: 0.003
    n: 20 participants
  - about: Face Name against Name Only
    test: post hoc test (Wilcoxon signed-rank by the Methods)
    p: 0.002
    n: 20 participants
  expected:
  - quantity: identity-oddball amplitude over all electrodes, Face Name
    value: 0.32
    tolerance: 0.032
    unit: uV
  - quantity: identity-oddball amplitude over all electrodes, Face Only
    value: 0.12
    tolerance: 0.012
    unit: uV
  - quantity: identity-oddball amplitude over all electrodes, Name Only
    value: 0.09
    tolerance: 0.009
    unit: uV
  criterion: Per participant and condition, the baseline-corrected sum of six harmonics averaged over the
    128 channels; a Friedman test on condition (the printed statistic is a chi-square) and Wilcoxon
    signed-rank tests, Bonferroni adjusted over three comparisons (Methods, Statistical testing). The
    paper does not say whether the printed post hoc p-values are adjusted; the adjusted ones decide and
    the raw ones are shown. Reproduced when the Friedman test and both comparisons with Face Name have p
    < 0.05, Face Name is larger, and the three means are within tolerance; partially reproduced when the
    tests hold and a mean does not. Open details B, A and P.
- id: exp2-scalp-controls-equal
  statement: Averaged over all electrodes, the identity-oddball response does not differ between the Face
    Only and Name Only conditions.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 1
  quote: No significant difference was found between Face Only and Name Only conditions ( p = 0.39).
  statistics:
  - test: post hoc test (Wilcoxon signed-rank by the Methods)
    p: 0.39
    n: 20 participants
  criterion: A claim of absence, judged on the Wilcoxon signed-rank test of exp2-scalp-face-name-larger
    for Face Only against Name Only, Bonferroni adjusted. Reproduced when p is at least 0.05. The raw
    p-value and the median difference are reported either way. Open details B, A and P.
- id: exp2-roi-harmonics
  statement: In both occipito-temporal ROIs of Experiment 2a the significant identity-oddball harmonics are
    the first to sixth in Face Name, the second to sixth in Face Only and the third to sixth in Name Only.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 3; S3 Fig
  quote: the first to sixth oddball harmonics were significant in both hemispheres (all p -values < 0.001
    except the first harmonic in both ROIs, p < 0.01) in the Face Name condition. In the Face Only
    condition, the second to sixth oddball harmonics were significant in both hemispheres (all p -values <
    0.001 except the second harmonic in the left ROI, p < 0.05). In the Name Only condition, the third to
    sixth harmonics were significant in both hemispheres (all p -values < 0.05)
  statistics:
  - about: Face Name, second to sixth harmonics, both ROIs
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Name, first harmonic, both ROIs
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Only, second to sixth harmonics, both ROIs, except the second in the left ROI
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Only, second harmonic, left ROI
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 20 participants, grand average
  - about: Name Only, third to sixth harmonics, both ROIs
    test: Z-score
    p: 0.05
    p_relation: "<"
    n: 20 participants, grand average
  criterion: Per condition, the group amplitude spectrum averaged over the five electrodes of each ROI, with
    the Z-score at each harmonic. Reproduced when all 30 values the paper calls significant (12 Face Name,
    10 Face Only, 8 Name Only) have Z > 1.65; partially reproduced when more than half do. The harmonics it
    does not list (first in Face Only, first and second in Name Only) are reported. Open details Z, A and
    P.
- id: exp2-roi-face-name-larger
  statement: Over the two occipito-temporal ROIs the identity-oddball response is larger in the Face Name
    condition than in the Face Only and the Name Only condition.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 4; Figure
    4A
  quote: A two-way ANOVA with repeated measures showed a main effect of condition (F(2,38) = 5.996, p <
    0.001, d = 2.27) ... Post hoc tests showed significantly larger amplitudes in the Face Name condition
    compared to the Face Only and Name Only conditions ( p < 0.001 for both comparisons)
  statistics:
  - about: main effect of condition
    test: two-way repeated-measures ANOVA
    statistic: F(2,38) = 5.996, d = 2.27
    p: 0.001
    p_relation: "<"
    n: 20 participants
  - about: Face Name against Face Only, and Face Name against Name Only
    test: post hoc test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 20 participants
  criterion: Per participant, the baseline-corrected sum of six harmonics in each ROI and condition; a
    two-way repeated-measures ANOVA (three conditions, two ROIs), Greenhouse-Geisser corrected when
    sphericity is violated, and Bonferroni-corrected paired post hoc tests on condition. Reproduced when
    the condition effect and both post hoc tests have p < 0.05 with Face Name larger; partially reproduced
    when the condition effect and one of them do. The printed F does not agree with the printed p and d
    (opening comment), so the F found is reported and does not decide. Open details B, A and P.
- id: exp2-roi-controls-equal
  statement: Over the two occipito-temporal ROIs the identity-oddball response does not differ between the
    Face Only and the Name Only condition.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 4; Figure
    4A
  quote: but no significant difference between the two control conditions ( p = 0.935)
  statistics:
  - test: post hoc test
    p: 0.935
    corrected: Bonferroni
    n: 20 participants
  criterion: A claim of absence, judged on the Bonferroni-corrected post hoc test of Face Only against Name
    Only after the ANOVA of exp2-roi-face-name-larger. Reproduced when p is at least 0.05. The mean
    difference is reported either way. Open details B, A and P.
- id: exp2-roi-no-side-effect
  statement: Over the three conditions of Experiment 2a the identity-oddball response shows no main effect
    of hemisphere (left against right ROI).
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 4
  quote: but no main effect of ROIs (F(1,19) = 1.026, p = 0.324, d = 0.46)
  statistics:
  - about: main effect of ROI
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 1.026, d = 0.46
    p: 0.324
    n: 20 participants
  criterion: A claim of absence, judged on the ROI main effect of the ANOVA of exp2-roi-face-name-larger.
    Reproduced when p is at least 0.05. The left and right means are reported either way. Open details B, A
    and P.
- id: exp2-face-only-right-lateralized
  statement: Hemisphere and condition interact; the identity-oddball response is larger in the right than in
    the left ROI in the Face Only condition, and does not differ between them in the other two.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraphs 4 and 5;
    Figure 4A
  quote: A significant interaction was also found between ROIs and conditions (F(2,38) = 3.533, p = 0.039, d
    = 0.86), and post hoc tests showed a significant difference between the left and right ROIs in the Face
    Only condition ( p = 0.028) but not in the two other conditions ( p -values > 0.05). ... highlighted a
    strong right lateralization of oddball responses in the Face Only condition
  statistics:
  - about: interaction of ROI and condition
    test: two-way repeated-measures ANOVA
    statistic: F(2,38) = 3.533, d = 0.86
    p: 0.039
    n: 20 participants
  - about: left against right ROI, Face Only
    test: post hoc test
    p: 0.028
    corrected: Bonferroni
    n: 20 participants
  - about: left against right ROI, Face Name and Name Only
    test: post hoc test
    p: 0.05
    p_relation: ">"
    corrected: Bonferroni
    n: 20 participants
  criterion: The interaction of the ANOVA of exp2-roi-face-name-larger, and a paired comparison of the left
    and right ROIs within each condition. The paper does not say what family the Bonferroni correction
    covers here. The readings are (a) the single left-right pair within each condition, so no change to the
    p-value, and (b) the three conditions. Reproduced when the interaction has p < 0.05, the right ROI is
    larger with p < 0.05 in Face Only, and the other two conditions have p of at least 0.05; partially
    reproduced when only the interaction or only the Face Only difference holds. Open details B, A and P.
- id: exp2-roi-noise-equal
  statement: The noise level at the electrodes of the left and right ROIs does not differ in any of the three
    conditions of Experiment 2a.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 5; S1 Fig
  quote: the level of noise recorded on the electrodes of the two ROIs did not differ in all 3 conditions ( p
    -value range = 0.30 to 0.98; S1 Fig )
  statistics:
  - about: left against right ROI, lowest p-value of the three conditions
    test: not named
    p: 0.30
    n: 5 electrodes in each ROI
  - about: left against right ROI, highest p-value of the three conditions
    test: not named
    p: 0.98
    n: 5 electrodes in each ROI
  criterion: A claim of absence whose test the paper does not name. By analogy with Experiment 1 (F(2,6) over
    nine electrodes) the units are the electrodes. The readings are (a) an unpaired comparison of the five
    left with the five right electrodes (one-way ANOVA, as in Experiment 1), and (b) a paired t test over
    the five homologous electrode pairs. Reproduced when all three conditions have p of at least 0.05 under
    (a), the test the paper names for the same question; (b) is shown. Open details N, A and P, and the
    order of averaging as in exp1-roi-noise-equal.
- id: exp2-sum-not-lateralized
  statement: The sum of the Face Only and Name Only responses does not differ between the left and right
    ROIs, although its map appears right lateralized.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 1; Figure 5A
  quote: The topography of the sum (FO + NO) appeared to be right lateralized, compared to the bilateral
    distribution of face-name responses ( Fig 5A ). However, no significant difference was found between the
    ROIs at the sum (FO + NO) ( t = −1.208, p = 0.242, d = −0.294)
  statistics:
  - test: paired t test
    statistic: t = -1.208, d = -0.294
    p: 0.242
    n: 20 participants
  criterion: A claim of absence. Per participant, the uncorrected amplitude spectra of Face Only and Name Only
    are summed, the six harmonic chunks summed, and the baseline then subtracted (Results, same paragraph);
    a paired t test of the left against the right ROI. Reproduced when p is at least 0.05. The mean
    difference is reported either way. Open details B, A and P.
- id: exp2-subtraction-left-lateralized
  statement: The map of the Face Name response minus the sum of the control responses is left lateralized.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 1; Figure 5A
  quote: This subtraction showed a left-lateralized selective response for the Face Name condition
  criterion: Shown with a group map and no test. As the paper describes, the uncorrected amplitudes of (Face
    Only + Name Only) are subtracted from those of Face Name, summed over six harmonics, and the baseline is
    then subtracted. Judged on that map with the paper's ROIs. Reproduced when the group amplitude of the
    left ROI is larger than that of the right ROI; not reproduced otherwise. The channel with the largest
    amplitude is reported, as is electrode F6, to which the Fig 5 legend attributes a right frontal
    response. Open details B, A and P.
- id: exp2-face-name-exceeds-sum
  statement: The identity-oddball response in the Face Name condition is larger than the sum of the Face Only
    and Name Only responses over the two occipito-temporal ROIs.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 2; Figure 5B
  quote: A two-way ANOVA with repeated measures showed a main effect of condition (F(1,19) = 5.003, p = 0.037,
    d = 1.02), revealing a greater amplitude of the effect at the oddball-identity frequency in the Face Name
    condition compared to the sum (FO + NO).
  statistics:
  - about: main effect of condition (Face Name against the sum)
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 5.003, d = 1.02
    p: 0.037
    n: 20 participants
  criterion: Per participant and ROI, the baseline-corrected Face Name response and the baseline-corrected
    sum, computed as in exp2-sum-not-lateralized; a two-way repeated-measures ANOVA (condition, ROI).
    Reproduced when the condition effect has p < 0.05 with Face Name larger. Open details B, A and P.
- id: exp2-face-name-sum-no-interaction
  statement: The comparison of Face Name with the sum of the control conditions shows no main effect of
    hemisphere and no interaction of hemisphere and condition.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 2
  quote: There was no main effect of ROIs (F(1,19) = 1.031, p = 0.323, d = 0.46) and no interaction effect
    between ROIs and conditions (F(1,19) = 1.247, p = 0.278, d = 0.51)
  statistics:
  - about: main effect of ROI
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 1.031, d = 0.46
    p: 0.323
    n: 20 participants
  - about: interaction of ROI and condition
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 1.247, d = 0.51
    p: 0.278
    n: 20 participants
  criterion: A claim of absence, judged on the ANOVA of exp2-face-name-exceeds-sum. Reproduced when both the
    ROI effect and the interaction have p of at least 0.05; partially reproduced when one does. The effect
    sizes are reported either way. Open details B, A and P.
- id: exp2-face-name-exceeds-sum-left
  statement: Tested in each hemisphere, the Face Name response exceeds the sum of the control responses in the
    left occipito-temporal ROI but not significantly in the right.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 2; Figure 5B
  quote: the difference between the amplitude of the Face Name condition and the amplitude of the sum (FO +
    NO) was significant in the LOT ( t = 2.726, p = 0.013) but not in the ROT ( t = 1.509, p = 0.148)
  statistics:
  - about: left ROI, Face Name against the sum
    test: paired t test
    statistic: t = 2.726
    p: 0.013
    n: 20 participants
  - about: right ROI, Face Name against the sum
    test: paired t test
    statistic: t = 1.509
    p: 0.148
    n: 20 participants
  criterion: Paired t tests over the 20 participants on the values of exp2-face-name-exceeds-sum, in each ROI,
    without correction (the printed p-values are those of the printed t with 19 degrees of freedom).
    Reproduced when the left ROI has p < 0.05 with Face Name larger and the right ROI has p of at least
    0.05; partially reproduced when the left ROI holds and the right ROI is also significant. Open details
    B, A and P.
- id: exp2-unexplained-share
  statement: The sum of the control responses amounts to 68% of the Face Name response in the left ROI and 80%
    in the right, leaving 32% and 20% that modality-specific responses do not explain.
  source: Results, Experiment 2a, Comparison between Face Name condition and the sum of Face Only and Name
    Only, paragraph 2
  quote: the amplitude of the response for the sum of control conditions (FO + NO) represented only 68% of the
    amplitude of the Face Name response in the left ROI, while it represented a greater extent (80%) of the
    Face Name response in the right ROI
  expected:
  - quantity: sum of controls as a share of the Face Name response, left ROI
    value: 68
    tolerance: 6.8
    unit: "%"
  - quantity: sum of controls as a share of the Face Name response, right ROI
    value: 80
    tolerance: 8
    unit: "%"
  criterion: The amplitudes are those of exp2-face-name-exceeds-sum. The paper does not say how the share is
    taken. The readings are (a) the ratio of the two group means and (b) the mean over participants of each
    one's ratio. Reproduced when, under one reading, both shares are within tolerance; partially reproduced
    when one is. The complements (32% and 20%) follow from them and are not counted again. Open details B,
    A and P.
- id: exp2-base-harmonics
  statement: In Experiment 2a the base response is significant over the first five base harmonics in Face Name,
    the first nine in Face Only and the first eight in Name Only.
  source: Results, Experiment 2a, Base frequency responses, paragraph 1
  quote: In the Face Name condition, the first to fifth base harmonics were highly significant ( p -values <
    0.001). In the Face Only condition, base responses were clearly visible up to the ninth base harmonic (9F
    = 35.991 Hz; p -values < 0.001). In the Name Only condition, the first to eighth base harmonics were
    statistically significant ( p -values < 0.001, except for the sixth base harmonic
  statistics:
  - about: Face Name, first to fifth base harmonics
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average
  - about: Face Only, first to ninth base harmonics
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average
  - about: Name Only, first to eighth base harmonics except the sixth
    test: Z-score
    p: 0.001
    p_relation: "<"
    n: 20 participants, grand average
  - about: Name Only, sixth base harmonic
    test: Z-score
    p: 0.01
    p_relation: "<"
    n: 20 participants, grand average
  criterion: Per condition, the group amplitude spectrum and the Z-score at each base harmonic. The paper does
    not say over which electrodes; the readings are (a) all 128 channels, as in Experiment 1 ("the average
    of all electrodes") and (b) the ten electrodes of the two ROIs. Reproduced when all 22 harmonics it
    lists have Z > 1.65; partially reproduced when more than half do. Open details Z, A and P.
- id: exp2-base-face-only-larger
  statement: Over all electrodes the base response is larger in the Face Only condition (1.39 uV) than in Face
    Name (1.23 uV) and Name Only (1.26 uV).
  source: Results, Experiment 2a, Base frequency responses, paragraph 2
  quote: Post hoc tests showed a larger amplitude of the base response in the Face Only condition (1.39 μV ±
    0.42) relative to the two other conditions
  statistics:
  - about: effect of condition
    test: one-way repeated-measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.386,26.340) = 8.561
    p: 0.004
    n: 20 participants
  - about: Face Only against Face Name
    test: post hoc test
    p: 0.003
    corrected: Bonferroni
    n: 20 participants
  - about: Face Only against Name Only
    test: post hoc test
    p: 0.0002
    corrected: Bonferroni
    n: 20 participants
  expected:
  - quantity: base amplitude over all electrodes, Face Only
    value: 1.39
    tolerance: 0.139
    unit: uV
  - quantity: base amplitude over all electrodes, Face Name
    value: 1.23
    tolerance: 0.123
    unit: uV
  - quantity: base amplitude over all electrodes, Name Only
    value: 1.26
    tolerance: 0.126
    unit: uV
  criterion: Per participant and condition, the baseline-corrected sum of nine base harmonics averaged over the
    128 channels; a one-way repeated-measures ANOVA, Greenhouse-Geisser corrected, with Bonferroni-corrected
    post hoc tests. Reproduced when the condition effect and both comparisons with Face Only have p < 0.05,
    Face Only is larger, and the three means are within tolerance; partially reproduced when the tests hold
    and a mean does not. Open details B, A and P.
- id: exp2-base-roi
  statement: In the occipito-temporal ROIs the base response is larger in the right hemisphere, and larger in
    Face Only than in the other two conditions.
  source: Results, Experiment 2a, Base frequency responses, paragraph 3; S4 Fig
  quote: We found a significant effect of ROIs (F(1,19) = 8.498, p = 0.009, d = 1.34), showing a predominance
    of the response in the right hemisphere. There was also a significant effect of condition (F(2,38) =
    14.325, p < 0.001, d = 1.74). Post hoc tests showed that the amplitude at the base frequency in the Face
    Only condition was greater than in the two other conditions (all p -values < 0.001)
  statistics:
  - about: main effect of ROI
    test: two-way repeated-measures ANOVA
    statistic: F(1,19) = 8.498, d = 1.34
    p: 0.009
    n: 20 participants
  - about: main effect of condition
    test: two-way repeated-measures ANOVA
    statistic: F(2,38) = 14.325, d = 1.74
    p: 0.001
    p_relation: "<"
    n: 20 participants
  - about: Face Only against Face Name, and Face Only against Name Only
    test: post hoc test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 20 participants
  criterion: Per participant, the baseline-corrected sum of nine base harmonics in each ROI and condition; a
    two-way repeated-measures ANOVA with Bonferroni-corrected post hoc tests. Reproduced when the ROI effect
    (right larger), the condition effect and both comparisons with Face Only (Face Only larger) have p <
    0.05; partially reproduced when only the ROI effect or only the condition findings hold. Open details B,
    A and P.
- id: exp2-base-roi-absences
  statement: In the occipito-temporal ROIs the base response does not differ between Face Name and Name Only,
    and condition does not interact with hemisphere.
  source: Results, Experiment 2a, Base frequency responses, paragraph 3
  quote: but there was no difference between the amplitude at the base frequency in the Face Name and the Name
    Only conditions ( p = 1). There was no interaction effect between conditions and ROIs (F(2,38) = 0.883, p
    = 0.422, d = 0.43)
  statistics:
  - about: Face Name against Name Only
    test: post hoc test
    p: 1
    corrected: Bonferroni
    n: 20 participants
  - about: interaction of condition and ROI
    test: two-way repeated-measures ANOVA
    statistic: F(2,38) = 0.883, d = 0.43
    p: 0.422
    n: 20 participants
  criterion: A claim of absence, judged on the ANOVA and post hoc tests of exp2-base-roi. Reproduced when both
    the Face Name against Name Only comparison and the interaction have p of at least 0.05; partially
    reproduced when one does. Effect sizes are reported either way. Open details B, A and P.
- id: exp1-task-and-recognition
  statement: Participants of Experiment 1 performed the fixation-cross task near ceiling (98.31% correct, 502
    ms) and knew 89.8% of the 40 famous faces.
  source: Methods, Experiment 1, FPVS procedure, paragraphs 4 and 5
  quote: Behavioral performance was close to ceiling, with a mean accuracy of 98.31% (standard deviation =
    2.05%) and mean RTs around 502 ms (standard deviation = 59 ms). ... Overall, 89.8% (standard deviation =
    15%) of the 40 famous faces (4 base identities and 36 identity-oddball stimuli) were rated as known by
    the participants.
  expected:
  - quantity: mean accuracy
    value: 98.31
    tolerance: 9.831
    unit: "%"
  - quantity: mean response time
    value: 502
    tolerance: 50.2
    unit: ms
  - quantity: famous faces rated as known
    value: 89.8
    tolerance: 8.98
    unit: "%"
- id: exp2-task-equal
  statement: Accuracy and response time in the fixation-cross task do not differ between the three conditions
    of Experiment 2a.
  source: Methods, Experiment 2a, FPVS procedure, paragraph 4
  quote: A one-way ANOVA with repeated measures found no difference between conditions according to accuracy
    (F(2,38) = 0.241, p = 0.787) or RTs (F(2,38) = 0.148, p = 0.863).
  statistics:
  - about: accuracy
    test: one-way repeated-measures ANOVA
    statistic: F(2,38) = 0.241
    p: 0.787
    n: 20 participants
  - about: response time
    test: one-way repeated-measures ANOVA
    statistic: F(2,38) = 0.148
    p: 0.863
    n: 20 participants
  criterion: A claim of absence, judged on the paper's one-way repeated-measures ANOVA over the three
    conditions, across identities. Reproduced when both p-values are at least 0.05; partially reproduced when
    one is. The window in which a key press counts as a detection is not given; if the deposit holds only raw
    presses this blocks the test, as the paper offers no reading of it.
- id: seeg-atl-responsive-contacts
  statement: Of 196 contacts in the grey matter of the left ventral ATL of seven patients, 7 contacts in 4
    patients respond significantly at the identity-change frequency in at least one condition.
  source: Results, Experiment 2b (intracerebral EEG), paragraph 1; S5 and S6 Figs
  quote: Across 196 contacts implanted in the gray matter of the left ventral ATL (i.e., located anteriorly to
    the posterior tip of the hippocampus), we found 7 contacts showing significant responses at the frequency
    of person identity change (0.571 Hz) in at least one condition in 4 participants.
  expected:
  - quantity: ATL contacts tested
    value: 196
    tolerance: 19.6
  - quantity: ATL contacts significant in at least one condition
    value: 7
    tolerance: 0.7
  - quantity: participants with a significant ATL contact
    value: 4
    tolerance: 0.4
  criterion: Each ATL contact is tested in each condition with the SEEG procedure of the opening comment (Z >
    3.1 on the sum of six harmonics; Methods, Intracerebral EEG analysis). ATL membership is the paper's own
    label, assigned on each patient's MRI and CT (Methods, Contact localization); it cannot be recomputed from
    the text. Reproduced when the three counts match; partially reproduced when significant contacts are found
    in at least one patient but a count differs. The names the paper gives are compared with those found
    (TB'4 in participant 1; TM'1 in 2; TM'4, TM'5 and TM'11 in 5; TM'2 and TM'3 in 6).
- id: seeg-atl-condition-profiles
  statement: Of the 7 responsive ATL contacts, 5 respond in Face Name and in neither control condition, 1
    responds in Name Only alone, and 1 in both Face Name and Name Only.
  source: Results, Experiment 2b (intracerebral EEG), paragraph 1; S5 Fig
  quote: One contact was found significant in the Name Only condition but not in the other Face Name and Face
    Only conditions ... One contact was found significant in both the Face Name and the Name Only conditions
    ... a total of 5 contacts were found to elicit a significant response in the Face Name condition but no
    response in the two control conditions
  depends_on:
  - seeg-atl-responsive-contacts
  expected:
  - quantity: ATL contacts significant in Face Name only
    value: 5
    tolerance: 0.5
  - quantity: ATL contacts significant in Name Only only
    value: 1
    tolerance: 0.1
  - quantity: ATL contacts significant in Face Name and Name Only
    value: 1
    tolerance: 0.1
  criterion: The profiles come from the Z > 3.1 tests of seeg-atl-responsive-contacts. Reproduced when the
    three counts match and the contacts are those the paper names (Name Only, TM'11 in participant 5; both,
    TM'4 in participant 5; Face Name only, TB'4 in 1, TM'1 in 2, TM'5 in 5, TM'2 and TM'3 in 6). Partially
    reproduced when Face Name only is the most frequent profile but a count or a contact differs. If the
    deposit's names cannot be matched to the paper's, the counts decide and this is said.
- id: seeg-pure-face-name
  statement: Three ATL contacts, in three different patients, give a "pure" face-name response, significant in
    Face Name, not in Face Only or Name Only, and larger in Face Name than in the sum of the two.
  source: Results, Experiment 2b (intracerebral EEG), paragraph 2; Figure 6
  quote: three of these 5 contacts showed a “pure” face-name association response, i.e., a significant response
    in Face Name, no significant response in Face Only and Name Only, and a significant difference between
    Face Name and the sum (FO + NO)
  depends_on:
  - seeg-atl-condition-profiles
  expected:
  - quantity: ATL contacts with a pure face-name response
    value: 3
    tolerance: 0.3
  - quantity: participants with a pure face-name response
    value: 3
    tolerance: 0.3
  criterion: A contact is pure when Z > 3.1 in Face Name, Z is at most 3.1 in Face Only and in Name Only, and Z
    > 1.65 on the subtracted spectrum FN - (FO + NO) (Methods, Intracerebral EEG analysis, last paragraph).
    Reproduced when exactly the three named contacts are pure (TM'1 in participant 2, TB'4 in participant 1,
    TM'3 in participant 6), and TM'5 in participant 5 and TM'2 in participant 6 have Z < 1.65 on the
    subtraction. Partially reproduced when at least one of the three is pure but the set differs. If names
    cannot be matched, the two counts decide and this is said.
- id: seeg-pure-share-antfg
  statement: Restricted to the left anterior fusiform gyrus and the adjacent sulci, the share of pure face-name
    contacts rises to 11.5% (3 of 26).
  source: Discussion, The role of the (left) ATL, paragraph 2
  quote: restricting our ROI to the left antFG and adjacent sulci (medial bank of the antOTS and lateral bank
    of the antCOS), a region that is sampled by 1 or 2 SEEG electrodes per subject, leads to a proportion
    increase to 11.5% (3/26)
  depends_on:
  - seeg-pure-face-name
  expected:
  - quantity: pure contacts as a share of contacts in the antFG and adjacent sulci
    value: 11.5
    tolerance: 1.15
    unit: "%"
  - quantity: contacts in the antFG and adjacent sulci
    value: 26
    tolerance: 2.6
  criterion: Needs the anatomical label of every contact, including the bank of the sulcus, which the paper
    assigned on individual MRI and CT and does not list. Reproduced when both values are within tolerance
    using the deposit's own labels. The paper gives no other way to choose the 26 contacts.
- id: seeg-ptl-responsive-contacts
  statement: Of 41 contacts in the left PTL, 8 in 3 patients respond in at least one condition, all in the
    fusiform gyrus; 2 in Face Name only, 1 in Name Only only, 3 in Face Name and Face Only, and 2 in all
    three.
  source: Results, Experiment 2b (intracerebral EEG), paragraph 3; S6 and S8 Figs
  quote: Across the 41 contacts implanted in the gray matter of this region, we found 8 contacts showing
    significant responses at the identity-oddball frequency in at least one condition in 3 participants, all
    located in the left fusiform gyrus.
  expected:
  - quantity: PTL contacts tested
    value: 41
    tolerance: 4.1
  - quantity: PTL contacts significant in at least one condition
    value: 8
    tolerance: 0.8
  - quantity: participants with a significant PTL contact
    value: 3
    tolerance: 0.3
  - quantity: PTL contacts significant in Face Name only
    value: 2
    tolerance: 0.2
  - quantity: PTL contacts significant in Name Only only
    value: 1
    tolerance: 0.1
  - quantity: PTL contacts significant in Face Name and Face Only
    value: 3
    tolerance: 0.3
  - quantity: PTL contacts significant in all three conditions
    value: 2
    tolerance: 0.2
  criterion: The same tests as seeg-atl-responsive-contacts (Z > 3.1), on the contacts the paper labels as PTL.
    Reproduced when all counts match; partially reproduced when significant contacts are found in at least one
    patient but a count differs. The names the paper gives are compared with those found (F'2 and F'3 in
    participant 2, F'1 in 3, F'3 to F'5 in 4, and F'1 and F'2 in 4). The fusiform location rests on the
    paper's labels.
- id: seeg-ptl-no-pure
  statement: No PTL contact gives a pure face-name response; the two that respond in Face Name only do not
    respond more than to the sum of the control conditions.
  source: Results, Experiment 2b (intracerebral EEG), paragraph 3; S8 Fig
  quote: no pure face-name response was found on any of these contacts. Two contacts were found to be
    significant in the Face Name condition and not in the Face Only and Name Only conditions, but the
    difference [FN–(FO + NO)] was not significant
  depends_on:
  - seeg-ptl-responsive-contacts
  expected:
    quantity: PTL contacts with a pure face-name response
    value: 0
    tolerance: 0
  criterion: A claim of absence, judged on the paper's definition of a pure response (seeg-pure-face-name),
    applied to the PTL contacts. Reproduced when none meets it; not reproduced when any does. The Z-scores of
    the subtraction are reported for every contact that responds in Face Name only.
- id: seeg-noise-equal
  statement: The noise level does not differ between the 15 significant ATL and PTL contacts and their 12
    adjacent nonsignificant contacts, in any condition.
  source: Results, Experiment 2b (intracerebral EEG), paragraph 4; S1 Fig
  quote: we compared the standard deviation of the noise between all significant contacts across ATL and PTL (
    N = 15) and their adjacent nonsignificant contact ( N = 12). There were no statistical differences
    regardless of the condition ( p -value range
  statistics:
  - about: significant against adjacent contacts, lowest p-value of the three conditions
    test: not named
    p: 0.84
    n: 15 significant and 12 adjacent nonsignificant contacts
  - about: significant against adjacent contacts, highest p-value of the three conditions
    test: not named
    p: 0.96
    n: 15 significant and 12 adjacent nonsignificant contacts
  depends_on:
  - seeg-atl-responsive-contacts
  - seeg-ptl-responsive-contacts
  criterion: A claim of absence whose test the paper does not name; 15 against 12 contacts excludes a paired
    test. Judged on a one-way ANOVA between the two groups in each condition, the test the paper reports for
    noise in Experiment 1 (with two groups it equals an unpaired t test). Reproduced when all three
    conditions have p of at least 0.05. A rank-sum test is shown as a variant. The 12 adjacent contacts are
    not listed; they are taken as the nonsignificant contacts next to a significant one on the same
    electrode, and their number is reported. Open detail N.
- id: seeg-task-equal
  statement: Accuracy and response time in the fixation-cross task do not differ between the three conditions in
    the SEEG patients.
  source: Methods, Experiment 2b, FPVS procedure, paragraph 2
  quote: A one-way ANOVA with repeated measures found no difference between conditions according to accuracy
    (F(2,16) = 1.019, p = 0.383) or RTs (F(2,16) = 0.326, p = 0.726).
  statistics:
  - about: accuracy
    test: one-way repeated-measures ANOVA
    statistic: F(2,16) = 1.019
    p: 0.383
  - about: response time
    test: one-way repeated-measures ANOVA
    statistic: F(2,16) = 0.326
    p: 0.726
  criterion: A claim of absence, judged on the paper's one-way repeated-measures ANOVA over the three
    conditions. Reproduced when both p-values are at least 0.05; partially reproduced when one is. The printed
    degrees of freedom (2,16) imply nine units, not the seven patients, and the paper does not say what they
    are. The readings are (a) one value per patient and (b) one value per patient and session. The window in
    which a key press counts as a detection is not given.
EOF
python tools/claims_check.py claims/volfart-2020.yaml paper/*.txt
grep -niE 'rather|—|genuinely' claims/volfart-2020.yaml
python - <<'E'
import yaml;d=yaml.safe_load(open('claims/volfart-2020.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
grep -n "Volfart\|Rossion B\|authors" paper/*.txt | cut -c1-300 | head; git status --short | head; rm -rf $TMPDIR/lw
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/volfart-2020.yaml';s=open(p).read()
a="# Claims for Volfart, Jonas, Maillard, Colnat-Coulbois & Rossion (2020), PLoS Biology,\n"
assert a in s
open(p,'w').write(s.replace(a,"# Claims for Volfart et al. (2020), PLoS Biology,\n"))
E
python tools/claims_check.py claims/volfart-2020.yaml paper/*.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/volfart-2020.yaml`. The checker passes it with 0 problems: every quote and all 64 statistical values were found in the text.

**Text read**
- **Paper:** the version of record (PubMed Central XML, PMC7159237), with main text, Methods and the S1 to S9 Fig legends. The article has no other supplement.
- **Figures:** no PDF was supplied, so no figure was opened and no number comes from one.
- **Code:** the paper links no analysis script, only its toolbox, Letswave. I read the baseline, FFT and segmenting functions of Letswave 5 (d56679cf) and the baseline function of Letswave 6 (7932ccfd). They settle the type of standard deviation, how extreme bins are dropped and how amplitude is scaled. They do not hold the bin settings the authors used.

**Claims:** 39 in total. All 39 have quotes, 29 have statistics, 38 have criteria and 14 have expected values. The one without a criterion (Experiment 1 task accuracy and face recognition) is settled by its expected values.

**Details the paper leaves open, with the readings named**
- **Baseline bins (scalp):** bins 2 to 11 or 2 to 12 on each side, before the two extremes are dropped.
- **Z-score bins (scalp):** bins 1 to 11 or 2 to 12 on each side.
- **Averaging over identities:** all sequences together before the FFT, or per identity with the spectra averaged after.
- **Artifact handling:** the participants corrected by ICA, the components removed and the interpolated channels are not named. The readings are the deposited data as they are if already preprocessed; otherwise no correction, or ICA above the 0.15 blinks per second threshold.
- **Noise level:** taken on the summed harmonics or around 0.571 Hz alone. For scalp data, it is averaged over participants or taken from the grand average.
- **Noise tests:** not named for Experiment 2a or the intracerebral data. For 2a, the unpaired test over electrodes decides and a paired one is shown. For the intracerebral contacts, a one-way ANOVA decides.
- **Left-right post hoc tests:** Bonferroni over one pair or over three conditions.
- **Scalp post hoc p-values (Friedman test):** the paper does not say if they are adjusted. The adjusted ones decide and the raw ones are shown.
- **68% and 80% shares:** ratio of group means, or mean of individual ratios.
- **Experiment 2a base harmonics:** all channels, or the two regions of interest.
- **Intracerebral task ANOVA:** its degrees of freedom imply nine units, not seven patients. The readings are one value per patient, or per patient and session.

The paper shows two scalp maps without a test, so I judged them on its own regions of interest. That pass rule is my reading. The paper does not define "±", so all nonzero tolerances are 10%.

**Inconsistencies in the paper, recorded in the file**
- F(2,38) = 5.996 is printed with p < 0.001 and d = 2.27, but that F gives p = 0.0055. The criterion rests on the tests' significance, not on the printed F.
- The posterior temporal contacts are said to come from 7 participants in the Results and 4 in the Methods.
- The S2 Fig legend swaps the left and right electrode labels.

**Missing from the paper**
- Anatomical labels for all contacts, including the 26 behind the 3/26 share. That claim and the contact counts depend on labels in the deposit.
- A list of the 12 adjacent contacts used in the noise comparison.
- The time window in which a key press counts as a detection.

## End of run

20 turns, 4 minutes, $1.77 at API prices, result: success.
