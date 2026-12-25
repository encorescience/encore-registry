# sippel-2020 · claims-check · run 49669891992

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/sippel-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk '/^## Reader/,/^## [^R]/' docs/protocol.md
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims/sippel-2020.yaml
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00b455f9-3176-4a31-9593-faec68664281/tool-results/bg90ypkv7.txt

Preview (first 2KB):
# Claims for Sippel, Schwabedal, Snyder, Oyanedel, Bernas, Garthe, Tröndle, Storch, Kempermann
# & Brandt (2020), Sci Rep 10, 16374, on EBRAINS A2KP-FKD (doi:10.25493/A2KP-FKD).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC7536189, open access JATS,
# flattened to paper/10.1038-s41598-020-72362-3.txt), with Materials and methods, Results,
# Discussion, the figure legends, and the supplement (41598_2020_72362_MOESM1_ESM.docx, from the
# publisher's site, appended to the same text file), which holds Supplementary Figures 1 and 2
# (legends only) and a note on pooling days 1 to 3. No PDF was available, so the figures were not
# seen; values and significance stars shown only in figures are not recorded. Two oddities of the
# text: the Results cite "Suppl. Figure 1" for SO and spindle density, but the supplement's
# Figure 1 shows water maze readouts (latency, time in target quadrant, swim speed) and its
# Figure 2 the per-day sleep parameters; and the day 1 strategy ranking is printed as "0.7 ± 0.04
# for WT; 0.13 ± 0.06" (see mwm-day1-similar).
#
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/sippel-2020.yaml paper/10.1038-s41598-020-72362-3.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/sippel-2020.yaml"
}
```

```
1	# Claims for Sippel, Schwabedal, Snyder, Oyanedel, Bernas, Garthe, Tröndle, Storch, Kempermann
2	# & Brandt (2020), Sci Rep 10, 16374, on EBRAINS A2KP-FKD (doi:10.25493/A2KP-FKD).
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
4	# protocol pilot-20 (docs/protocol.md, Reader).
5	#
6	# Text read: the version of record as served by Europe PMC (PMC7536189, open access JATS,
7	# flattened to paper/10.1038-s41598-020-72362-3.txt), with Materials and methods, Results,
8	# Discussion, the figure legends, and the supplement (41598_2020_72362_MOESM1_ESM.docx, from the
9	# publisher's site, appended to the same text file), which holds Supplementary Figures 1 and 2
10	# (legends only) and a note on pooling days 1 to 3. No PDF was available, so the figures were not
11	# seen; values and significance stars shown only in figures are not recorded. Two oddities of the
12	# text: the Results cite "Suppl. Figure 1" for SO and spindle density, but the supplement's
13	# Figure 1 shows water maze readouts (latency, time in target quadrant, swim speed) and its
14	# Figure 2 the per-day sleep parameters; and the day 1 strategy ranking is printed as "0.7 ± 0.04
15	# for WT; 0.13 ± 0.06" (see mwm-day1-similar).
16	#
17	# Code read. (1) https://github.com/MedPsych/LongTermMemory_Sleep, commit e543705 (2018-09-19),
18	# linked for SO and spindle detection; MATLAB functions SODetection.m, SpindleDetection.m,
19	# SmoothFilteredEEGEnvelope.m, SleepArchFunc.m and RippleDetection.m, written for rat EEG/LFP in
20	# the Born lab. It differs from the Methods in places (named under the claims below); the Methods
[... 734 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l paper/*.txt; cat -n paper/10.1038-s41598-020-72362-3.txt | fold -w 250 | head -400
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00b455f9-3176-4a31-9593-faec68664281/tool-results/bo7eocki7.txt"
}
```

```
1	262 paper/10.1038-s41598-020-72362-3.txt
2	     1	DOI: 10.1038/s41598-020-72362-3
3	     2	Version: as served by europe_pmc
4	     3	Source: europe_pmc (PMC7536189, open access JATS)
5	     4	Stored: 2026-12-08
6	     5	Extracted: JATS XML flattened
7	     6	------------------------------------------------------------------------
8	     7	Disruption of NREM sleep and sleep-related spatial memory consolidation in mice lacking adult hippocampal neurogenesis
9	     8	
10	     9	Cellular plasticity at the structural level and sleep at the behavioural level are both essential for memory formation. The link between the two is not well understood. A functional connection between adult neurogenesis and hippocampus-depend
11	ent memory consolidation during NREM sleep has been hypothesized but not experimentally shown. Here, we present evidence that during a three-day learning session in the Morris water maze task a genetic knockout model of adult neurogenesis (Cyclin D2 
12	−/− ) showed changes in sleep macro- and microstructure. Sleep EEG analyses revealed a lower total sleep time and NREM fraction in Cyclin D2 −/− mice as well as an impairment of sleep specific neuronal oscillations that are associated with memory con
13	solidation. Better performance in the memory task was associated with specific sleep parameters in wild-type, but not in Cyclin D2 −/− mice. In wild-type animals the number of proliferating cells correlated with the amount of NREM sleep. The lack of 
14	adult neurogenesis led to changes in sleep architecture and oscillations that represent the dialog between hippocampus and neocortex during sleep. We suggest that adult neurogenesis—as a key event of hippocampal plasticity—might play an important rol
15	e for sleep-dependent memory consolidation and modulates learning-induced changes of sleep macro- and microstructure.
16	    10	
17	    11	## Introduction
18	    12	
19	    13	In this study, we explore a potential link between adult hippocampal neurogenesi
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '200,262p' paper/10.1038-s41598-020-72362-3.txt | fold -w 250 | grep -v '^\s*[0-9]*\. ' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes (34 claims, 0 problems). I've read the paper and the claims against it. Next I'll check the claims about the linked code, since several criteria cite it.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/MedPsych/LongTermMemory_Sleep 2>&1 | tail -2; cd LongTermMemory_Sleep 2>/dev/null && git log --oneline -1 && ls
```

```
e543705 Add files via upload
README.md
RippleDetection.m
SODetection.m
SleepArchFunc.m
SmoothFilteredEEGEnvelope.m
SmoothFilteredLFPEnvelope.m
SpindleDetection.m
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/LongTermMemory_Sleep; grep -nE "butter|prctile|percent|0\.3|4\.5|filtfilt|=.*SD|std|smooth|movmean|conv|-80|120|0\.369|36\.9|46\.9|sleeptime|zero|cross|diff\(sign" SODetection.m SpindleDetection.m SmoothFilteredEEGEnvelope.m | head -80
```

```
SODetection.m:17:%               out.trialinfo(:,2) = startTime: SO: first up-down zero crossing
SODetection.m:18:%               out.trialinfo(:,3) = midTime: SO: down-up zero crossing
SODetection.m:19:%               out.trialinfo(:,4) = endTime: spindle: negative zero crossing
SODetection.m:20:%               out.trialinfo(:,5) = duration: duration from start to end in seconds (SO: between the two down-to-up crossings)
SODetection.m:30:%           out.sleeptimeinsec  = Time in SECONDS used for the Detections (excl. time spent in Artefacts)
SODetection.m:46:LowPassFilter   = 4.5; 
SODetection.m:47:HighPassFilter  = 0.3; 
SODetection.m:69:[d,e]           = butter(3,2*LowPassFilter/fsample,'low'); %Use butterworth filter 3rd order. 15Hz cutoff
SODetection.m:70:FilteredEEG     = filtfilt(d,e,RecordingValues); %Filter Signal
SODetection.m:71:[d,e]           = butter(3,2*HighPassFilter/fsample,'high'); %Use butterworth filter 3rd order. 8Hz cutoff
SODetection.m:72:FilteredEEG     = filtfilt(d,e,FilteredEEG);
SODetection.m:75:y                                       = diff(sign(FilteredEEG));
SODetection.m:77:indx_down                               = find(y<0); % crossing from positive to negative
SODetection.m:78:indx_up                                 = find(y>0); % crossing from negative to positive
SODetection.m:81:% First Check for the distribution of the duration of the detected crossing
SODetection.m:83:% Hongi's values: 0.4-2s between x-crossing
SODetection.m:96:SOTemp1(1,:) = SOTemp1(1,:)+1; %Adding one position to the first position of the detected SO, in order to start with the first negative number, and not with the last postive before crossing zero.
SODetection.m:99:% Local Maxima. Looks for the positive peak between the two crossing to
SODetection.m:103:PosPeakSOVal = zeros(1,size(SOTemp1,2)); % Local Maxima Value Matrx
SODetection.m:104:PosPeakSOLoc = zeros(1,size(SOTemp1,2)); % Local Maxima Position
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/LongTermMemory_Sleep; sed -n 40,160p SODetection.m; sed -n 40,80p SpindleDetection.m; cat SmoothFilteredEEGEnvelope.m
```

```
%% Basic Parameters
% SO Duration in Seconds
MinSODur    = 0.4; %Parameters according to the values we detected (Histogram)
MaxSODur    = 2; %Parameters according to the values we detected (Histogram)

% Filters in Hz
LowPassFilter   = 4.5; 
HighPassFilter  = 0.3; 

% Sleep Stage of Interest
%1: WAKE 2: NREM; 3:REM; 4:PREM 
SleepStageToUse = 2;

% Trial Window in seconds
TrialWindow  = 2.5; % Window: 2.5 sec before and after the Min Peak

%% Inverting the values for LFP signals
tmplabel = char(Label);
tmplabel = tmplabel(1:3);
if strcmp(tmplabel(1:3),'CA1') == 1
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/jusjusjus/phac-python 2>&1|tail -1; cd phac-python && git checkout -q v0.0.1 && git rev-parse --short HEAD && find . -name "*.py" | grep -v test | xargs grep -nE "butter|filtfilt|8192|pi|median|log|bins|def " | head -40
```

```
355c2b9
./phac/frequency_band.py:3:from typing import Tuple
./phac/frequency_band.py:9:    def __new__(cls, *args, **kwargs):
./phac/frequency_band.py:14:    def validate(self) -> None:
./phac/frequency_band.py:23:    def width(self) -> float:
./phac/frequency_band.py:27:    def center(self) -> float:
./phac/hilbert.py:9:    def __init__(self, nsegment: int, noverlap: int, n: int=None,
./phac/hilbert.py:16:    def size(self) -> int:
./phac/hilbert.py:20:    def segment_minus_overlap(self) -> int:
./phac/hilbert.py:24:    def num_segments(self) -> int:
./phac/hilbert.py:27:    def segment(self, n: int) -> np.ndarray:
./phac/hilbert.py:31:    def add_to_segment(self, n: int, arr: np.ndarray):
./phac/hilbert.py:36:def hilbert(arr, nsegment: int=8192, noverlap: int=1024) -> np.ndarray:
./phac/comodulogram.py:13:def comodulogram(samples: np.ndarray, sampling_rate: float,
./phac/comodulogram.py:33:    # Average fast-band amplitudes within slow-band phase bins
./phac/comodulogram.py:35:        (f_slow, f_fast): np.array([np.median(amp[idx]) for idx in idxs])
./phac/filter_series.py:2:from typing import List, Tuple
./phac/filter_series.py:16:    def num(self) -> int:
./phac/filter_series.py:20:    def df(self) -> float:
./phac/filter_series.py:23:    def __iter__(self):
[... 22 more lines not kept]
```

**Agent**

The linked code matches what the file says about it (filters, the 36.9/46.9 percentiles, the 200-sample smoothing, artefact-free NREM time; phac-python v0.0.1 is commit 355c2b9). Now the edits.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sippel-2020.yaml",
 "old_string": "  statement: At baseline SO and spindle densities were similar in both groups, so the lower counts\n    in Cyclin D2 -/- mice follow from their shorter NREM sleep.",
 "new_string": "  statement: At baseline SO and spindle densities were similar in both groups, which the paper\n    takes to mean that the lower counts in Cyclin D2 -/- mice were most likely due to their\n    shorter NREM sleep."
}
```

```
The file claims/sippel-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sippel-2020.yaml",
 "old_string": "  criterion: From the proportions of trials in each strategy over all 18 trials (Fig. 3C), which\n    the paper shows without a test. Reproduced when the share of trials classed as directed\n    search, focal search or direct swimming is lower in KO than in WT, and the share classed as\n    focal search or direct swimming is lower in KO as well. Classification as in\n    mwm-day1-similar.",
 "new_string": "  criterion: From the proportions of trials in each strategy over all 18 trials (Fig. 3C), which\n    the paper shows without a test. The paper does not say which strategies are \"the most\n    efficient\"; readings are (a) focal search and direct swimming, the two highest ranked\n    (Methods, point system), and (b) direct swimming alone, \"the most advanced search strategy\"\n    (Methods). Reproduced when, under one reading, the share of trials in those strategies is\n    lower in KO than in WT; the shares of all seven strategies are reported. Classification as\n    in mwm-day1-similar."
}
```

```
The file claims/sippel-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sippel-2020.yaml",
 "old_string": "    its code. Readings are (a) every transition from a NREM or REM epoch to a Wake epoch, over\n    TST in minutes; (b) the same count over the 24 h recording in minutes. A definition by brief\n    wake bouts would need a maximum length the paper does not give. Reproduced when, under one\n    reading, the relative difference is within tolerance and the test gives p < 0.05 with KO\n    higher; partially reproduced when KO is higher at p < 0.05 but outside tolerance.",
 "new_string": "    its code. The denominator is TST in minutes, as the Results define the index as a rate\n    during total sleep time. An arousal is read as every transition from a NREM or REM epoch to\n    a Wake epoch; a definition by brief wake bouts would need a maximum length the paper does not\n    give, so the outcome rests on this reading. Reproduced when the relative difference is\n    within tolerance and the test gives p < 0.05 with KO higher; partially reproduced when KO is\n    higher at p < 0.05 but outside tolerance."
}
```

```
The file claims/sippel-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sippel-2020.yaml",
 "old_string": "  criterion: Speed per trial is the tracked path length over the trial duration; a mouse's day\n    value the mean of 6 trials.",
 "new_string": "  criterion: Speed per trial is the tracked path length over the trial duration, a standard\n    choice, as the paper says only that swim paths were analysed in EthoVision; a mouse's day\n    value the mean of 6 trials."
}
```

```
The file claims/sippel-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/sippel-2020.yaml",
 "old_string": "    (days 2 and 3 mean) and strategy ranking, per group, Pearson two-sided at p < 0.05 without",
 "new_string": "    (days 2 and 3 mean) and strategy ranking (days read as in nrem-search-strategy-correlation),\n    per group, Pearson two-sided at p < 0.05 without"
}
```

```
The file claims/sippel-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -15'
```

```
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
checks:
- date: 2026-12-08
  kind: agent
  mo
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/sippel-2020.yaml <<'EOF'
checks:
- date: 2026-12-15
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig5c-baseline-density-similar. The statement said the lower counts "follow from" shorter NREM sleep; the paper says "most likely due to" (Results, microstructure, paragraph 2). The statement now gives the paper's hedge.
  - fig3c-fewer-hippocampal-strategies. The criterion also required a lower share of all three hippocampus-dependent strategies, which the Discussion sentence ("the most efficient") does not say. It now names the readings the Methods allow (focal search and direct swimming; direct swimming alone) and judges on those.
  - fig4e-baseline-arousal-index. Reading (b), arousals over the whole 24 h, is dropped; the Results define the index as "the rate of arousals that occur during total sleep time", so the denominator is TST. The definition of an arousal stays a stated reading the outcome rests on.
  - suppfig1c-swim-speed. Speed as path length over trial duration is not in the paper; the criterion now says it is a standard choice.
  - no-other-sleep-mwm-correlations. The days of the strategy ranking were unstated; they now follow the readings of nrem-search-strategy-correlation.
  - Checked, no change. Quotes, sources and paragraph numbers; all p-values and r values against the text; the n = 20 pooling for Fig. 5E to 5G and n = 10 for Fig. 6B and 7 and the strategy correlation (recomputed from r and p); the opening comment's account of MedPsych/LongTermMemory_Sleep e543705 (third-order filters, 0.3 to 4.5 Hz and 10 to 16 Hz, 36.9 and 46.9 percentiles, 200-sample smoothing, mean plus 1.5 SD over artefact-free NREM, artefact-free NREM time as density denominator) and phac-python v0.0.1 (commit 355c2b9, angle plus pi/2, median per bin, 8192-sample Hilbert segments).
  - Open. The between-group test for a single water maze day is not named (Fig. 3 legend and Statistical analysis give an RM ANOVA with Bonferroni-adjusted post-hoc t-tests); mwm-day1-similar, a claim of absence, keeps the unadjusted and Bonferroni readings, and if they disagree the outcome rests on the reading.
  - Open. The WT day 1 strategy ranking is printed as 0.7 ± 0.04; 0.07 fits p = 0.333 against 0.13 ± 0.06 (t about 0.8) and 0.7 does not, but the paper does not correct it, so both readings stay.
  - Open. The EEG channel, the pool for the SO percentiles and spindle SD, the density denominator, the MI pooling over NREM stretches, the recording used for the Fig. 5E to 5G correlations, and the definition of an arousal are not fixed by the paper or its code; the readings are named in the claims.
  - Open. no-other-sleep-mwm-correlations rests on a parameter set the paper does not list, and runs many uncorrected tests, as the paper did.
  - Open. The Ki67 counts (fig2, fig6a, fig6b) come from histology that the dataset description does not mention; whether they are in the dataset is for the author to find.
EOF
python tools/claims_check.py claims/sippel-2020.yaml paper/10.1038-s41598-020-72362-3.txt; python -c "import yaml;d=yaml.safe_load(open('claims/sippel-2020.yaml'));print(len(d['claims']),d['checks'][-1]['ready'])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I made five corrections to `claims/sippel-2020.yaml`, and the file is ready for an attempt. The checker's result line, before and after the edits, is `claims/sippel-2020.yaml: 34 claims, 34 quotes, 38 statistical values, 0 problems`. Nothing was committed.

**What holds up as written:**
- **Quotes and sources:** every quote, source and paragraph number points at the right place.
- **Statistics:** all p and r values match the text, and none of them is a unit-counting threshold.
- **Sample sizes:** working back from each r and p, Fig. 5E to 5G pool both groups (20 mice), and Fig. 6B, Fig. 7 and the strategy correlation use the 10 WT mice.
- **Code:** I cloned and read the two linked repositories. What the file says about the SO and spindle detection code (commit e543705) and the coupling code (phac-python v0.0.1, commit 355c2b9) is accurate.
- **Coverage:** every main finding has a claim, and all of them come from this paper.

**Changes, by claim:**
- **fig5c-baseline-density-similar:** the statement said the lower counts "follow from" shorter NREM sleep. The paper only says they were "most likely due to" it, so the statement now carries that hedge.
- **fig3c-fewer-hippocampal-strategies:** the criterion also required KO mice to use all three hippocampus-dependent strategies less, which the Discussion sentence about "the most efficient" strategies does not claim. It now lists two readings: focal search plus direct swimming, or direct swimming alone.
- **fig4e-baseline-arousal-index:** I dropped the reading that divides arousals by the whole 24 h. The Results define the index as the rate of arousals during total sleep time, so the denominator is total sleep time.
- **suppfig1c-swim-speed:** the paper does not define speed. Path length over trial duration is now labelled a standard choice.
- **no-other-sleep-mwm-correlations:** which days the strategy ranking covers now follows the readings in nrem-search-strategy-correlation.

**Still open (recorded under `checks`):**
- **Single-day group test:** the paper never names the test for comparing groups on one water maze day, unadjusted or Bonferroni-adjusted. mwm-day1-similar claims no difference, so if the two readings disagree, its outcome rests on which one is used.
- **WT day 1 strategy ranking:** it is printed as 0.7 ± 0.04. Only 0.07 fits the reported p = 0.333, but the paper never corrects it, so both readings stay.
- **Analysis details the paper leaves open:** which EEG channel, what data the detection thresholds are computed over, the density denominator, how the coupling measure combines NREM stretches, which recording the Fig. 5E to 5G correlations use, and what counts as an arousal. Each has named readings in the claims.
- **no-other-sleep-mwm-correlations:** the paper doesn't list which sleep parameters it tested, so the claim uses a chosen set. It also runs many uncorrected tests, as the paper did.
- **Ki67 counts:** three claims (fig2, fig6a, fig6b) need the histology counts, and the dataset description does not mention them.

## End of run

20 turns, 2 minutes, $1.11 at API prices, result: success.
