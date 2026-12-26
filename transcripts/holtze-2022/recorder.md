# holtze-2022 · recorder · run 51991147786

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py holtze-2022; ls -la transcripts/holtze-2022 summaries | head -60; ls docs/pilot-notes | head -80; head -3 docs/pilot-notes/knierim-2000-02.md | cut -c1-300
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/b11qg4suq.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/holtze-2022-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds004015' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)); return
        for k,v in x.items():
            if 'ds004015' in k: print(k,json.dumps(v,indent=1))
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (51.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/bmmvchh6f.txt

Preview (first 2KB):
schema_version: 3
id: holtze-2022-01
datasets:
- archive: openneuro
  id: ds004015
  version: 1.0.2
  doi: 10.18112/openneuro.ds004015.v1.0.2
  relation: primary
paper: doi:10.3389/fnins.2022.869426
date: 2026-12-26
entry: holtze-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/holtze-2022.yaml
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/bg2ricx0l.txt

Preview (first 2KB):
# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
# images). No PDF and no images of the main figures were available to this run.
#
# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
# correction, or the correlation of envelope tracking with entropy within participants. Files are
# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
# mTRFpartition.m), which the Methods name.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/holtze-2022; for f in *report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/b5n4pez0s.txt

Preview (first 2KB):
=== author-report.md
I tested all 22 claims in Holtze et al. (2022): 20 reproduced, 1 partially reproduced, 1 not reproduced, none blocked. The final clean run passed in 41.7 minutes with the same results as the run before it. `entry.py check` gives 0 errors and the handover is built. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig2a-decoding-above-chance | reproduced | 72.41% (72.13), chance 64.1% |
| fig2a-asr-no-effect | reproduced | 71.20 and 72.41%, p = 0.43 (71.3 and 72.13, p = 0.4) |
| fig2b-group-hyperparameters | partially reproduced, assumed | 95 to 140 ms, lambda 10^-3 (10^-2) |
| figs1-asr-power-change | reproduced | 73.03 and 5.67% (73.41 and 6.12) |
| fig2c-individual-hyperparameters-better | reproduced | 82.87% (82.59) |
| fig2d-nested-cv-group-better | reproduced | 69.14 against 66.09%, Z = -2.80 (-3.88) |
| fig3a-isc-same-higher | reproduced | t = 7.70 (8.24) |
| fig3a-isc-same-higher-33-of-36 | reproduced | 32 (33) |
| fig3c-components-1-2-higher | reproduced | t = 7.78 and 5.22 (7.93 and 6.2) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/b11qg4suq.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 634 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/bmmvchh6f.txt"
}
```

```
1	schema_version: 3
2	id: holtze-2022-01
3	datasets:
4	- archive: openneuro
5	  id: ds004015
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds004015.v1.0.2
8	  relation: primary
9	paper: doi:10.3389/fnins.2022.869426
10	date: 2026-12-26
11	entry: holtze-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 826 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/bg2ricx0l.txt"
}
```

```
1	# Claims for Holtze, Rosenkranz, Jaeger, Debener & Mirkovic (2022), Frontiers in Neuroscience,
2	# "Ear-EEG Measures of Auditory Attention to Continuous Speech", doi:10.3389/fnins.2022.869426.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The published article, as JATS text from Europe PMC (PMC9111016): main text, Methods and
7	# figure legends, with the supplement (Data_Sheet_1.docx: Supplementary Figures 1 to 4, legends and
8	# images). No PDF and no images of the main figures were available to this run.
9	#
10	# Code read. https://github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, tag v1.1, commit
11	# 95debb08b6d5f10bfefcde0386f19cc1997e9394, archived as doi:10.5281/zenodo.6379903 (the DOI the paper
12	# gives). It holds the MATLAB pipeline from the archived recordings to every figure, and no stored
13	# results. It does not hold the block selection of the Jaeger participants, the 54 and 70 ms delay
14	# correction, or the correlation of envelope tracking with entropy within participants. Files are
15	# cited below without their prefix "bjh_". Also read: mTRF-Toolbox v2.1 (mTRFattncrossval.m,
16	# mTRFpartition.m), which the Methods name.
17	# The dataset's files were not looked at. Its title and the description quoted in
18	# papers/match/openneuro-ds004015.yaml were.
19	#
20	# Data the paper used, as it reports them. 36 participants (mean age 23.6 years, 25 females), native
[... 562 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8c6dd07a-d34a-4086-bc2c-05c4bd9f146c/tool-results/b5n4pez0s.txt"
}
```

```
1	=== author-report.md
2	I tested all 22 claims in Holtze et al. (2022): 20 reproduced, 1 partially reproduced, 1 not reproduced, none blocked. The final clean run passed in 41.7 minutes with the same results as the run before it. `entry.py check` gives 0 errors and the handover is built. I have not verified my own work, and nothing is committed or pushed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Measured (paper) |
7	|---|---|---|
8	| fig2a-decoding-above-chance | reproduced | 72.41% (72.13), chance 64.1% |
9	| fig2a-asr-no-effect | reproduced | 71.20 and 72.41%, p = 0.43 (71.3 and 72.13, p = 0.4) |
10	| fig2b-group-hyperparameters | partially reproduced, assumed | 95 to 140 ms, lambda 10^-3 (10^-2) |
11	| figs1-asr-power-change | reproduced | 73.03 and 5.67% (73.41 and 6.12) |
12	| fig2c-individual-hyperparameters-better | reproduced | 82.87% (82.59) |
13	| fig2d-nested-cv-group-better | reproduced | 69.14 against 66.09%, Z = -2.80 (-3.88) |
14	| fig3a-isc-same-higher | reproduced | t = 7.70 (8.24) |
15	| fig3a-isc-same-higher-33-of-36 | reproduced | 32 (33) |
16	| fig3c-components-1-2-higher | reproduced | t = 7.78 and 5.22 (7.93 and 6.2) |
17	| fig3c-component-3-no-difference | reproduced | p = 0.070 (0.14) |
18	| fig3c-components-above-chance | reproduced | components 1 and 2 only |
19	| fig3b-classify-left | reproduced | 92.26% (97.83) |
20	| fig3b-classify-right | reproduced | 78.64% (80.05) |
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B12 -A25 'ds004015' targets/dandisets.json | cut -c1-600 | head -80; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])"; cat summaries/README.md; for f in adams-2017 alasfour-2024 allen-2026 alonso-2020 aimon-2019; do cat summaries/$f-01.md; echo; done; grep -l "OpenNeuro\|openneuro" docs/pilot-notes/*.md | head -5; ls targets; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode, and of gamma rising and theta and alpha falling during talking, each held only under a few of the many analysis choices the paper leaves open, and no single choice reproduced them together. The abstract's per-participant result held only in part: no reading put all five participants above 70%. The participant table did not reproduce, and minor claims on single participants and three-class decoding held partly.

The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acut
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for f in ('dandisets','openneuro'):
    d=json.load(open(f'targets/{f}.json'))
    for t in d['targets']:
        if 'ds004015' in json.dumps(t): print(f,json.dumps(t,indent=1)[:3000])
E
cat docs/pilot-notes/holtze-2021-01.md | head -60; sed -n '/step 2/,$p' docs/agents/recorder.md | head -80
```

```
openneuro {
 "id": "ds004015",
 "name": "Attended speaker paradigm (cEEGrid data)",
 "url": "https://openneuro.org/datasets/ds004015/versions/1.0.2",
 "doi": "10.18112/openneuro.ds004015.v1.0.2",
 "published_version": "1.0.2",
 "git_commit": "4ce40e5bb7a106c9effe2c67e0eae0645e91ac7e",
 "versions": 3,
 "latest": true,
 "published": "2022-10-04",
 "license": "CC0",
 "bids_version": "v5.2",
 "modalities": [
  "eeg"
 ],
 "subjects": 36,
 "sessions": [],
 "tasks": [
  "AttendedSpeakerParadigmcEEGridAttention"
 ],
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/holtze-2022-01.md <<'E'
# holtze-2022, Holtze et al. 2022

Nineteen claims reproduced on the dataset, one partially and one not reproduced;
`disc-isc-less-above-chance-than-cap`, which also uses the cap EEG counts printed
in Rosenkranz et al. (2021) (`with_inputs`), is counted apart and reproduced. No
claim is blocked. Three outcomes rest on an assumption:
`fig2b-group-hyperparameters` and `results-gain-entropy-none-within`, that the
archived markers already include the delay correction the Methods describe, and
`figs2-patterns-similar`, that the maps are compared by eye. Both verification
rounds agreed with all 22 outcomes, and nothing was proposed after the second, so
there was no third round. It pins version 1.0.2. The paper, Holtze, Rosenkranz,
Jaeger, Debener and Mirkovic, "Ear-EEG Measures of Auditory Attention to
Continuous Speech" (Frontiers in Neuroscience, doi:10.3389/fnins.2022.869426),
takes 30 min of cEEGrid recordings from each of 36 participants of two earlier
studies who attend to one of two simultaneous audio books, and reports that
speech envelope tracking identifies the attended speaker, that intersubject
correlation (ISC) is higher with participants attending to the same book, that
spectral entropy falls and alpha power rises over time, and that the attentional
gain in envelope tracking correlates with the attentional effect on ISC. All of
these could be tested; the comparison with cap EEG could be tested only on
published counts, as the cap recordings are available from their authors on
request only. The claims were written from the published article, its supplement
and the authors' MATLAB code, without images of the main figures. The artifact
correction (ASR) and the decoder were rewritten in Python from their sources.
Decoding accuracy is 72.41% (paper 72.13%) against a chance level of 64.1%, and
group-level hyperparameters beat individual ones under nested cross-validation
(69.14% against 66.09%, Z = -2.80, paper -3.88), with p < 0.001, as the paper
reports, in three of five seeds. `fig2b-group-hyperparameters` is partial: the
best window is 95 to 140 ms, as in the paper, but with a regularization
parameter of 0.001 in place of 0.01, and the paper's pair is one segment of 1080
lower. The ISC sum score is higher for the same book (t = 7.70, paper 8.24) in 32
of 36 participants (paper 33), and entropy and alpha power follow time at rho =
-0.826 and 0.818 (paper -0.81 and 0.82). `fig5-gain-isc-correlate` is not
reproduced: rho = 0.077, one-sided p = 0.33, against 0.3 and p = 0.04. One of 16
versions of that analysis is significant (rho = 0.327, one-sided p = 0.026), and
it combines the less supported reading of the delay with a memory setting that is
not the default of the ASR version the paper names. The 95% interval of a
correlation of 0.3 with 36 participants, -0.04 to 0.58, contains the value found,
so the record calls this a failure to recover the correlation and not evidence
that there is none. Two absences are close to the threshold:
`fig3c-component-3-no-difference` (p = 0.070) gives p = 0.021 with a 512 MB
memory setting for ASR, and `figs4a-gain-entropy-none` has p = 0.070.
`figs3-entropy-individual` matches the counts drawn in Supplementary Figure 3 and
not those of the Results. Round 1 asked that the two conclusions resting on the
delay say so and that Figure 5 be called a failure to recover the correlation,
and asked for more outputs; in reply these were added, among them chance levels
for the code's filter order and a table of Figure 5 per participant, and the
author found that nine markers first described as sitting on the last sample lie
54 ms after it. Round 2 found sentences the outputs did not support, among them
that each ISC component's best match has its own rank, when component 2 of all
participants correlates more with component 1 of the left group (0.82) than with
its component 2 (0.70), which were corrected. The comparison of the ASR and
decoder ports with the original code in Octave, on one participant, is not
printed in the notebook, as Octave is not in the entry's locked environment. The
author asked a reader no questions. The notebook ran in 41.7 minutes at first on
four CPUs, 28 of them for the nested cross-validation, in 48 minutes after round
1 and in 33 minutes at the end. No notebook run is reported as failed; one Europe
PMC request failed with a 503 during preparation and worked on retry.

The Methods shift the EEG by 54 ms (Jaeger study) and 70 ms (Holtze study) to
correct a delay, and neither the README nor the sidecars say whether the archived
recordings or markers already include this (major). The files suggest that they
do: nine markers in four Jaeger recordings lie exactly 54 ms after the last
sample, and in both studies the N1 to the beeps follows the beep markers by about
105 ms, which for the Holtze study is the only support. A user who applies the
shift again moves the best decoding window from 95 to 140 ms to 20 to 65 ms, and
the two outcomes resting on this would then be not reproduced. The ten audio
files of the two audio books, which the paper's code reads, are in snapshot 1.0.1
and were removed in 1.0.2; the 64 Hz envelopes computed from them remain, but the
README does not mention them, and the two that were checked agree with the audio
(minor). In sub-002, sub-005, sub-006 and sub-013 one to three StartTrigger
markers, of blocks that were not recorded, lie after the end of the recording and
read as block onsets with no data; no block the paper selects is affected
(minor). The event value Calib_End is not described in events.json, event
durations are in samples where BIDS uses seconds, and BIDSVersion is "v5.2",
which is not a BIDS version (minor). In the paper, the Results give the power
change due to ASR for 8 to 12 Hz where the Methods, Supplementary Figure 1 and
the code use 2 to 8 Hz; the Results count 5 participants with a significant
increase in entropy and 19 without a change where Supplementary Figure 3 marks 3
and 21; the legends of Figure 5 and Supplementary Figure 4 call Spearman the
envelope correlations that the Methods and the code compute as Pearson; and the
text does not say that the test of Figure 5 is one-sided, as it is in the code (a
two-sided test gives p of about 0.075). The published code departs from the
Methods in four places: it applies no delay shift, it down-samples between the
two ISC filters, which gives the paper's 97.83% for classifying the left story
where the Methods' order gives 92.26%, it averages entropy over all 16 channels,
and in the nested cross-validation it draws the held-out segments once for all
participants and breaks ties by the error of a single segment. Four questions are
put to the paper's authors: whether the archived recordings or markers are
already corrected for the delays, which build and memory setting of
clean_rawdata was used, by which measure the spatial patterns were compared, and
which three participants and channels were flagged as artifactual, as the draws
here flag between five and nine participants.

The author's points on the protocol: it does not say how to show that a rewritten
toolbox is faithful, and the ports were compared with the original code in Octave
on one participant, which could not be done for MATLAB's `pmtm`; it does not say
whether a tool's default, such as the ASR memory, counts as a reading that can
decide an outcome, and the default of the version the paper names was used with
the others as variants; absence claims are judged on the paper's test alone while
step 1.6 asks for every reading, and the within-participant claim, on which the
readings disagree, was marked `assumed`; seeds are per claim, but the entropy
claims share one set of flagged channels, and the seed of
`fig4b-entropy-decreases` was used for all of them; it does not cover counts from
different sample sizes, and shares were compared for the cap EEG claim; the
example entry uses bold labels, which the instructions exclude, and bold was kept
for the result openers only; and any change to the text forces a full re-run,
which cost another 42 minutes.
E
cat > summaries/holtze-2022-01.md <<'E'
Most of the paper's main findings on ear-EEG measures of attention to one of two talkers held up in this data. Speech envelope tracking identified the attended speaker in 72% of one-minute segments, above chance, and brain responses were more alike among listeners attending to the same audio book. Over the 30 minutes spectral entropy fell and alpha power rose, as reported. The correlation across participants between the envelope tracking and intersubject correlation effects did not reproduce (0.08 against 0.3), most likely because it depends on small processing choices, such as an artifact correction setting the paper does not give. Group-level decoding settings outperformed individual ones under nested cross-validation, though less strongly than reported.
E
wc -w summaries/holtze-2022-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/holtze-2022-01.md summaries/holtze-2022-01.md; awk 'length>82' docs/pilot-notes/holtze-2022-01.md; git status --short docs summaries
```

```
114 summaries/holtze-2022-01.md
?? docs/pilot-notes/holtze-2022-01.md
?? summaries/holtze-2022-01.md
```

**Agent**

# holtze-2022, Holtze et al. 2022

Nineteen claims reproduced on the dataset, one partially and one not reproduced; `disc-isc-less-above-chance-than-cap`, which also uses the cap EEG counts printed in Rosenkranz et al. (2021) (`with_inputs`), is counted apart and reproduced. No claim is blocked. Three outcomes rest on an assumption: `fig2b-group-hyperparameters` and `results-gain-entropy-none-within`, that the archived markers already include the delay correction the Methods describe, and `figs2-patterns-similar`, that the maps are compared by eye. Both verification rounds agreed with all 22 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1.0.2. The paper, Holtze, Rosenkranz, Jaeger, Debener and Mirkovic, "Ear-EEG Measures of Auditory Attention to Continuous Speech" (Frontiers in Neuroscience, doi:10.3389/fnins.2022.869426), takes 30 min of cEEGrid recordings from each of 36 participants of two earlier studies who attend to one of two simultaneous audio books, and reports that speech envelope tracking identifies the attended speaker, that intersubject correlation (ISC) is higher with participants attending to the same book, that spectral entropy falls and alpha power rises over time, and that the attentional gain in envelope tracking correlates with the attentional effect on ISC. All of these could be tested; the comparison with cap EEG could be tested only on published counts, as the cap recordings are available from their authors on request only. The claims were written from the published article, its supplement and the authors' MATLAB code, without images of the main figures. The artifact correction (ASR) and the decoder were rewritten in Python from their sources. Decoding accuracy is 72.41% (paper 72.13%) against a chance level of 64.1%, and group-level hyperparameters beat individual ones under nested cross-validation (69.14% against 66.09%, Z = -2.80, paper -3.88), with p < 0.001, as the paper reports, in three of five seeds. `fig2b-group-hyperparameters` is partial: the best window is 95 to 140 ms, as in the paper, but with a regularization parameter of 0.001 in place of 0.01, and the paper's pair is one segment of 1080 lower. The ISC sum score is higher for the same book (t = 7.70, paper 8.24) in 32 of 36 participants (paper 33), and entropy and alpha power follow time at rho = -0.826 and 0.818 (paper -0.81 and 0.82). `fig5-gain-isc-correlate` is not reproduced: rho = 0.077, one-sided p = 0.33, against 0.3 and p = 0.04. One of 16 versions of that analysis is significant (rho = 0.327, one-sided p = 0.026), and it combines the less supported reading of the delay with a memory setting that is not the default of the ASR version the paper names. The 95% interval of a correlation of 0.3 with 36 participants, -0.04 to 0.58, contains the value found, so the record calls this a failure to recover the correlation and not evidence that there is none. Two absences are close to the threshold: `fig3c-component-3-no-difference` (p = 0.070) gives p = 0.021 with a 512 MB memory setting for ASR, and `figs4a-gain-entropy-none` has p = 0.070. `figs3-entropy-individual` matches the counts drawn in Supplementary Figure 3 and not those of the Results. Round 1 asked that the two conclusions resting on the delay say so and that Figure 5 be called a failure to recover the correlation, and asked for more outputs; in reply these were added, among them chance levels for the code's filter order and a table of Figure 5 per participant, and the author found that nine markers first described as sitting on the last sample lie 54 ms after it. Round 2 found sentences the outputs did not support, among them that each ISC component's best match has its own rank, when component 2 of all participants correlates more with component 1 of the left group (0.82) than with its component 2 (0.70), which were corrected. The comparison of the ASR and decoder ports with the original code in Octave, on one participant, is not printed in the notebook, as Octave is not in the entry's locked environment. The author asked a reader no questions. The notebook ran in 41.7 minutes at first on four CPUs, 28 of them for the nested cross-validation, in 48 minutes after round 1 and in 33 minutes at the end. No notebook run is reported as failed; one Europe PMC request failed with a 503 during preparation and worked on retry.

The Methods shift the EEG by 54 ms (Jaeger study) and 70 ms (Holtze study) to correct a delay, and neither the README nor the sidecars say whether the archived recordings or markers already include this (major). The files suggest that they do: nine markers in four Jaeger recordings lie exactly 54 ms after the last sample, and in both studies the N1 to the beeps follows the beep markers by about 105 ms, which for the Holtze study is the only support. A user who applies the shift again moves the best decoding window from 95 to 140 ms to 20 to 65 ms, and the two outcomes resting on this would then be not reproduced. The ten audio files of the two audio books, which the paper's code reads, are in snapshot 1.0.1 and were removed in 1.0.2; the 64 Hz envelopes computed from them remain, but the README does not mention them, and the two that were checked agree with the audio (minor). In sub-002, sub-005, sub-006 and sub-013 one to three StartTrigger markers, of blocks that were not recorded, lie after the end of the recording and read as block onsets with no data; no block the paper selects is affected (minor). The event value Calib_End is not described in events.json, event durations are in samples where BIDS uses seconds, and BIDSVersion is "v5.2", which is not a BIDS version (minor). In the paper, the Results give the power change due to ASR for 8 to 12 Hz where the Methods, Supplementary Figure 1 and the code use 2 to 8 Hz; the Results count 5 participants with a significant increase in entropy and 19 without a change where Supplementary Figure 3 marks 3 and 21; the legends of Figure 5 and Supplementary Figure 4 call Spearman the envelope correlations that the Methods and the code compute as Pearson; and the text does not say that the test of Figure 5 is one-sided, as it is in the code (a two-sided test gives p of about 0.075). The published code departs from the Methods in four places: it applies no delay shift, it down-samples between the two ISC filters, which gives the paper's 97.83% for classifying the left story where the Methods' order gives 92.26%, it averages entropy over all 16 channels, and in the nested cross-validation it draws the held-out segments once for all participants and breaks ties by the error of a single segment. Four questions are put to the paper's authors: whether the archived recordings or markers are already corrected for the delays, which build and memory setting of clean_rawdata was used, by which measure the spatial patterns were compared, and which three participants and channels were flagged as artifactual, as the draws here flag between five and nine participants.

The author's points on the protocol: it does not say how to show that a rewritten toolbox is faithful, and the ports were compared with the original code in Octave on one participant, which could not be done for MATLAB's `pmtm`; it does not say whether a tool's default, such as the ASR memory, counts as a reading that can decide an outcome, and the default of the version the paper names was used with the others as variants; absence claims are judged on the paper's test alone while step 1.6 asks for every reading, and the within-participant claim, on which the readings disagree, was marked `assumed`; seeds are per claim, but the entropy claims share one set of flagged channels, and the seed of `fig4b-entropy-decreases` was used for all of them; it does not cover counts from different sample sizes, and shares were compared for the cap EEG claim; the example entry uses bold labels, which the instructions exclude, and bold was kept for the result openers only; and any change to the text forces a full re-run, which cost another 42 minutes.

---

Most of the paper's main findings on ear-EEG measures of attention to one of two talkers held up in this data. Speech envelope tracking identified the attended speaker in 72% of one-minute segments, above chance, and brain responses were more alike among listeners attending to the same audio book. Over the 30 minutes spectral entropy fell and alpha power rose, as reported. The correlation across participants between the envelope tracking and intersubject correlation effects did not reproduce (0.08 against 0.3), most likely because it depends on small processing choices, such as an artifact correction setting the paper does not give. Group-level decoding settings outperformed individual ones under nested cross-validation, though less strongly than reported.

## End of run

12 turns, 1 minutes, $1.00 at API prices, result: success.
