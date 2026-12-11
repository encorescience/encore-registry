# liao-2023 · claims · run 48221041185

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l paper/*.txt; head -50 paper/*.txt; cat papers/datasets/liao-2023.yaml 2>/dev/null; ls targets 2>/dev/null | head; grep -rl "000540" --include=*.yaml . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2023.04.008.txt",
 "offset": 50,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the main text, Methods and figure legends. Next I'm checking the rest of the text and the supplement PDF.

**Agent calls Bash**

```bash
sed -n 450,1212p paper/*.txt | grep -v '^$' | head -60; grep -n "Figure S\|Table S1" paper/*.txt | sed -n 1,5p; python -c "import pypdf" 2>&1; pdftotext -v 2>&1 | head -1
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is included in the text. Reading its legends and Table S1.

**Agent calls Bash**

```bash
grep -n "##### Supplement" paper/*.txt; awk 'NR>=500' paper/*.txt | grep -n -E "^(Figure S|Table S)|[a-z]{4,} [a-z]{4,} [a-z]{4,} [a-z]{4,}" | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/*.txt; sed -n '675,705p;825,840p;968,995p;1042,1060p;1205,1212p' $f; sed -n '1205,1300p' $f | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/*.txt; sed -n '840,850p;995,1000p' $f; cat papers/match/000540.yaml; grep -n -A12 "000540" targets/description_papers.yaml | head -30; ls claims/ | xargs -I{} true; grep -l "^checks:" claims/*.yaml | head -2; grep -l "code:" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/dandisets.json'))
x=d['000540'] if isinstance(d,dict) and '000540' in d else [e for e in (d if isinstance(d,list) else d.get('dandisets',[])) if '000540' in json.dumps(e)[:200]]
print(json.dumps(x,indent=1)[:2500])"; head -40 claims/zynudheen-2026.yaml; sed -n 1,80p tools/claims_check.py | grep -n "code\|open\|key" | head -30
```

```
[]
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
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,140p claims/zynudheen-2026.yaml; grep -rn "000540" targets/dandisets.json | head -3; ls targets
```

```
#      ms (chosen here, not from the paper); the outcome is the one they all give.
#   R. The response test. (a) the mean of the baseline-corrected rate over 0 to 0.4 s exceeds 5
#      sigma (Methods 2.9.2, "its mean firing rate after stimulus onset"); (b) the rate crosses 5
#      sigma at any time in 0 to 0.4 s (Figure 2E and 2.9.2, "Units that never crossed the
#      response threshold"). Sigma is the standard deviation over -0.4 to 0 s of the trial-averaged,
#      baseline-corrected rate; its computation from single trials is a variant.
#   A. The AUC window. (a) 0 to 0.4 s after stimulus onset (Methods 2.9.4); (b) 0.4 s starting at
#      the threshold crossing (Figure 2 legend). Positive part of the rate only ("AUC of the
#      positive rate response").
schema_version: 2
dataset:
  archive: dandi
  id: "002133"
paper: doi:10.3389/fphys.2026.1898182
claims:
- id: methods-units-bees
  statement: Spike sorting gave 140 units, potential MBONs, from 43 bees.
  source: Methods, Spike sorting, paragraph 1; Figure 3A legend
  quote: In total, we extracted 140 units from 43 animal preparations.
  expected:
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3080,3120p targets/dandisets.json
```

```
"relation": "IsPublishedIn",
     "resource_type": "JournalArticle",
     "preprint": true
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "000540",
   "name": "Dataset for: A change in behavioral state switches the pattern of motor output that underlies rhythmic head and orofacial movements",
   "published_version": "0.230515.0530",
   "asset_count": 990,
   "size_gb": 1003.94,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
   "species": [
    "Rattus norvegicus - Norway rat"
   ],
   "approaches": [
[... 21 more lines not kept]
```

**Agent**

Text and supplement are complete. The paper links no specific code repository. Checking ref 92 (cited for the analysis code).

**Agent calls Bash**

```bash
sed -n '/## References/,/##### Supplement/p' paper/*.txt | grep -n -i -E "^(92|93|42|17)\b|github|zenodo|dryad|matlab" | head; sed -n '/## References/,/##### Supplement/p' paper/*.txt | grep -v '^$' | sed -n '88,96p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "## References" paper/*.txt; sed -n '/^## References/,+12p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The reference list is empty in the text, so I can't resolve what ref 92 points to. No code repository is linked. Now looking at Table S1.

**Agent calls Bash**

```bash
sed -n '1120,1212p' paper/*.txt | tr '\n' '|' | head -c 4000
```

Result: not kept, because it reads the paper's text.

**Agent**

Table S1 is garbled in the text (its columns can't be assigned), but it only lists implants per rat (IDs SLR…), so no claim depends on it. Checking how the quote checker matches text.

**Agent calls Bash**

```bash
sed -n 1,120p tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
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
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));p=s['properties']['claims']['items']['properties'];print([k for k in p]);print(json.dumps(s['\$defs'],indent=1)[:3500]);print([k for k in s['properties']])"
```

```
['id', 'statement', 'source', 'kind', 'quote', 'inferred', 'expected', 'statistics', 'criterion', 'depends_on', 'data', 'where', 'datasets']
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
[... 84 more lines not kept]
```

**Agent**

I have what I need from the paper. Before writing, checking how other claims files handle model-only claims (no recorded data).

**Agent calls Bash**

```bash
grep -l -i "model" claims/*.yaml | head -40 | xargs grep -h -B2 -A2 "computed from the paper's\|no recorded data\|uses no data\|the model alone" | head -40
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -h -i -A6 "id: .*model" claims/*.yaml | grep -i -E "data:|criterion:|inferred" | sort | uniq -c | sort -rn | head -20; grep -n -i "model\|simulation" docs/protocol.md | head -20
```

```
8   data: elsewhere
      3   data: with_inputs
      1   statement: A retrospective model with a learning rate scaled by changes in the inferred block
      1   quote: the inferred discount factors are strongly correlated for single neurons (Spearman’s ρ =
      1   quote: "Median Pearson correlation between held-out predictions and observed data: actual model r =
      1   inferred: The numbers are in Table 3 only; the Results describe Model 3 in words.
      1   inferred: The numbers are in Table 3 only; no sentence of the Results states them.
      1   inferred: The numbers are in Table 2 only; the Results describe Models 3 to 5 in words.
      1   inferred: Numbers from Table 4 and the Figure 11 legend; no sentence of the Results states them.
      1   data: with_labels
      1   criterion: The three models of the opening comment fitted per shocked mouse (N=9, Figure 4B
      1   criterion: The model fit per dataset (4 parameters). Across the 10 prior and ts conditions of a
      1   criterion: Model RPEs regressed with the fixed part of the fig4i-lmer-switch formula by OLS,
      1   criterion: A simulation, not a test on recorded data. The chain model of Methods 2.4 (12 neurons,
      1   criterion: A simulation, as fig3bc-model-stable-place-cells. The paper does not say how a
168:paper relies on outside data (a model, a reference dataset, measurements of
434:  runs many small model fits, limit linear-algebra threads to one.
534:  data. One session of four, a substituted model, a threshold the paper does
631:- **`provenance`**: who is accountable, and for an agent the harness, model
```

**Agent calls Bash**

```bash
grep -h -B12 "criterion: A simulation, not a test on recorded data" claims/*.yaml | head -30
```

```
- id: latency-model-t3
  statement: A model ALM neuron with 200 thalamic inputs predicts at least 1.8 ms between full loss of
    thalamic input and a detectable change in membrane potential.
  source: Results, Thalamus drives ALM preparatory activity, paragraph 3; Extended Data Figure 6d;
    Supplementary information
  quote: Even when 100% of the input neurons were inhibited, we expect to observe latency of 1.8 ± 0.7
    ms
  expected:
    quantity: model latency, all inputs inhibited
    value: 1.8
    tolerance: 0.7
    unit: ms
  criterion: A simulation, not a test on recorded data; its parameters are in the Supplementary
--
    p: 6.2e-4
    n: 20 iterations
  - about: inhibition at reward, probability of Action 1
    test: paired t-test
    statistic: t = 7.06
    p: 1.0e-6
[... 10 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/liao-2023.yaml",
 "content": "# Claims for Liao & Kleinfeld (2023), Current Biology 33, \"A change in behavioral state switches the\n# pattern of motor output that underlies rhythmic head and orofacial movements\",\n# doi:10.1016/j.cub.2023.04.008, on dandiset 000540.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The accepted author manuscript in PubMed Central (PMC10225163, JATS flattened to text):\n# Summary, Introduction, Results, Discussion, STAR Methods (including the model) and the main figure\n# legends; and the publisher's Supplemental Information (mmc2.pdf, pages 24 to 34, as text): the\n# legends of Figures S1 to S4 and Table S1. The reference list is empty in the text, so reference 92\n# (cited for the MATLAB analysis code) could not be resolved. Table S1 (implants per rat) is garbled in\n# the text: its rat identifiers (SLR...) survive, but its columns cannot be assigned to muscles, so no\n# claim rests on it. No figure page was opened; no number below is read from a figure.\n#\n# Code read. None. The paper links no analysis code. Its Data and code availability says the data\n# \"will be available at https://datadryad.org/\" and the model code \"at https://github.com/\" upon\n# publication, naming no repository; the data are on DANDI (000540). Spectral analysis used Chronux\n# (chronux.org), a general toolbox, not read in this run; where a criterion names a coherence and its\n# 0.95 confidence level, these are Chronux's multitaper coherence (coherencyc) and its confidence\n# level, as the paper names that toolbox. Every other method detail below is from the STAR Methods,\n# the figure legends or the supplement, and the details they leave open are named.\n#\n# Data the paper used, as it reports them. 33 adult female Long Evans rats (240 to 430 g), food\n# restricted, searching in the dark for 0.1 g food pellets dropped one at a time at random locations\n# after an auditory cue in an open circular arena 1 m across. In all rats, a nasal thermocouple\n# (breathing; 0.1 to 100 Hz, sampled at 20 kHz in 27 rats and 40 kHz in 6, PowerLab) and a head\n# BNO055 orientation sensor (yaw, pitch, roll, 3-D angular velocity and acceleration at 100 Hz, saved\n# in files of at most 7 minutes, typically 6.5). In 17 rats a second BNO055 on the torso (T1 to T6),\n# giving head-torso (egocentric) angles and angular velocities by subtraction. EMG (bipolar\n# electrodes, sampled with the breathing signal) from neck muscles sternomastoid SM (3 bilateral, 4\n# unilateral rats), cleidomastoid CM (4, 4), clavotrapezius CT (6, 5), splenius SP (6, 4), biventer\n# cervicis BC (3, 4), and orofacial muscles vibrissa intrinsic VI (5 rats; 4 bilateral, 1\n# unilateral), nasolabialis NL (3 bilateral) and deflector nasi DN (7 rats; 3 bilateral, 4\n# unilateral). Overhead video at 20 fps with DeepLabCut tracking of the lower torso, the arena centre\n# from an ellipse fitted to the floor boundary. Video frames with scratching, dog-shaking, grooming,\n# urinating, defecating, biting or freezing were labelled by hand and excluded. Trials run from pellet\n# drop to the rat finding and consuming the pellet. The archive gives the dandiset only its title\n# (\"Dataset for\" the paper; NWB, Rattus norvegicus, behavioral approach); which of these streams,\n# labels and trial times it holds is for the author to find.\n#\n# Methods common to the claims (STAR Methods, Data recording and pre-processing, and Data analysis).\n# Breathing low-passed at 20 Hz (5th order Butterworth), high-passed at 1 Hz (3rd order), resampled\n# to 2 kHz. Inspiration onsets from the Hilbert transform of the thermocouple signal (local peaks,\n# maximal inhalation; troughs, maximal exhalation), each onset at the 10% rise time from a trough;\n# a sniff cycle runs from one onset to the next, with phase 0 at onset. EMG: the difference of the\n# electrode pair, filtered, rectified, low-passed at 50 Hz (3rd order) and resampled to 2 kHz (the\n# envelope). Head orientation interpolated to 20 kHz by cubic spline and low-passed at 25 Hz, torso\n# orientation low-passed at 4 Hz (3rd order), tracking low-passed at 4 Hz and interpolated to 2 kHz;\n# all filters forward and reverse. Head-torso yaw is head yaw minus torso yaw, with its mean over the\n# recording set to zero. Yaw velocity is positive clockwise seen from above; pitch is positive with\n# the head raised; head-torso yaw angle is positive with the head right of the midline (Figure 1B and\n# 6D legends). Peaks in movement signals have a minimum height at the 75th percentile and a minimum\n# prominence of 0.5 SD; peaks in EMG envelopes a minimum height at the 90th percentile, a maximum at\n# the 99.99th and a minimum prominence of 0.5 SD; percentiles and SD over all sessions of the rat.\n# States from head pitch (Figure 1F): foraging below -16.5 degrees, rearing above 43.5 degrees,\n# angles between not characterized. Open details, shared by the claims that use them (each criterion\n# says which):\n#   E. The EMG band. The Methods print \"low passed at 300 Hz ... and high passed at 9,999 Hz\", which\n#      leaves no band. Readings (a) band-pass 300 to 9,999 Hz, 3rd order Butterworth, the evident\n#      intent; (b) as printed is not a usable filter and is not run. Reading (a) is used; with 20 kHz\n#      sampling the upper edge sits just below Nyquist (10 kHz), and for 40 kHz files it is as stated.\n#   S. Which unit a state is assigned to. Readings (a) each sample by its pitch, cycles or windows\n#      kept when every sample lies in the state; (b) a sniff cycle or window by its pitch at the\n#      inspiration onset (or window centre); (c) by its mean pitch. Rearing epochs shorter than 0.4 s\n#      are not averaged (Figure 2D legend); whether this applies beyond Figure 2D is open (readings,\n#      applied to all triggered averages, or to Figure 2D only).\n#   X. Miscellaneous behaviours. Excluded when the dataset labels them; when it does not, the\n#      analysis runs without the exclusion and says so.\n#   C. Coherence. Chronux multitaper coherence of the two signals over non-overlapping segments,\n#      averaged over segments (trialave) pooled over rats where the legend says pooled, with the\n#      parameters the legend gives; significance is the 0.95 confidence level. Which breathing\n#      signal enters is open: (a) the pre-processed thermocouple signal (Figure 2A shows its\n#      spectrogram); (b) the inspiration onsets as a point process. Reading (a) is the main one, (b) a\n#      variant; the outcome is the one both give.\n#   P. The phase of a coherence \"at the sniffing frequency\" (Figure 7A legend). Readings (a) at the\n#      centre frequencies 11 Hz (foraging) and 8 Hz (rearing) of Figure 1H; (b) at the frequency of\n#      peak coherence within the significant band; (c) the circular mean of the phase over the\n#      significant band. Phase differences are wrapped to (-pi, pi].\n#   R. Rats. Where a legend says \"Data shown from individual rats\", the paper does not say how many\n#      rats bear the finding. Readings (a) pooled over rats (all cycles or segments together); (b) the\n#      finding holds in more than half of the rats with the recording. Reproduced when it holds under\n#      one reading; both are shown.\nschema_version: 2\npaper: doi:10.1016/j.cub.2023.04.008\nclaims:\n- id: methods-cohort\n  statement: 33 rats were trained to search for food in a 1 m circular arena; all had a head\n    orientation sensor and a nasal thermocouple, and 17 had a second, torso orientation sensor.\n  source: Results, opening paragraph; STAR Methods, Experimental subjects and Surgical procedures\n  quote: We trained 33 food-restricted rats to search in the dark for food within an open circular\n    arena of 1 m in diameter ... In 17 animals, a second absolute orientation sensor was embedded\n    subcutaneously to measure movement and orientation of the torso\n  expected:\n  - quantity: rats with head sensor and thermocouple\n    value: 33\n    tolerance: 3.3\n    unit: rats\n  - quantity: rats with torso sensor\n    value: 17\n    tolerance: 1.7\n    unit: rats\n  criterion: Count the subjects with breathing and head orientation data, and those with torso\n    orientation (head-torso) data. The EMG counts per muscle in the opening comment (rats with SM,\n    CM, CT, SP, BC, VI, NL, DN; 7, 8, 11, 10, 7, 5, 3, 7) are reported next to the dataset's counts,\n    each within 10%.\n- id: fig1f-pitch-three-gaussians\n  statement: The probability density of head pitch, pooled over 29 rats, is well fit by three\n    Gaussians (r2 = 0.983), whose intersections set the foraging threshold at -16.5 degrees and the\n    rearing threshold at 43.5 degrees.\n  source: Results, Behavioral states are revealed when animals search inside an arena, paragraph 1;\n    Figure 1F\n  quote: The distribution is well fit with three Gaussians ( r 2 = 0.983 ; Figure 1F ). The\n    intersections between neighboring Gaussians provides a conservative metric to define a\n    threshold pitch for the foraging state, i.e., head pitch below −16.5°, and a threshold for the\n    rearing state, i.e., head pitch above 43.5°\n  expected:\n  - quantity: foraging threshold, lower intersection\n    value: -16.5\n    tolerance: 1.65\n    unit: degrees\n  - quantity: rearing threshold, upper intersection\n    value: 43.5\n    tolerance: 4.35\n    unit: degrees\n  - quantity: r2 of the three-Gaussian fit\n    value: 0.983\n    tolerance: 0.017\n  criterion: Head pitch samples (100 Hz) pooled over rats, miscellaneous behaviours excluded\n    (opening comment, X), as a probability density; a sum of three Gaussians fitted by least\n    squares; the thresholds are the pitch values where neighbouring weighted components are equal.\n    The r2 tolerance is the distance to 1, as 10% of 0.983 would admit any fit. Open, from neither\n    Methods nor legend, (1) which 29 of the 33 rats (readings, all 33; the 29 with the most pitch\n    data; any 29 the dataset marks), (2) the histogram bin width (readings 1 and 2 degrees; a plotting\n    choice that can move the fit), (3) whether samples are pooled or each rat weighted equally\n    (readings, samples pooled; per-rat densities averaged). Reproduced when, under one reading,\n    both thresholds and r2 are within tolerance; partially reproduced when the three-component fit\n    holds with one threshold within tolerance.\n- id: fig1g-yaw-single-gaussian\n  statement: The head-torso yaw angle, pooled over 17 rats, is well fit by a single Gaussian centred at\n    zero (r2 = 0.992, SD 19.7 degrees).\n  source: Results, Behavioral states are revealed when animals search inside an arena, paragraph 1;\n    Figure 1G legend\n  quote: the distribution of the head-torso yaw angle, i.e., head-turning in the horizontal plane, is\n    well fit by a single Gaussian distribution that is centered at zero ( r 2 = 0.992 ; Figure 1G )\n  expected:\n  - quantity: SD of the Gaussian fit\n    value: 19.7\n    tolerance: 1.97\n    unit: degrees\n  - quantity: r2 of the single-Gaussian fit\n    value: 0.992\n    tolerance: 0.008\n  criterion: Head-torso yaw angle samples of the 17 torso-sensor rats pooled, with each recording's\n    mean set to zero as the Methods do (so the centre at zero follows from pre-processing and is not\n    tested), as a density; one Gaussian of mean 0 fitted by least squares. The r2 tolerance is the\n    distance to 1. Open, the bin width (readings 1 and 2 degrees) and whether the mean is set to zero\n    per file or per rat over all files (readings, per file; per rat); \"entire recording\" in the\n    Methods allows both. Reproduced when, under one reading, SD and r2 are within tolerance.\n- id: fig1h-sniff-frequency-by-state\n  statement: Sniffing frequency depends on state, centred near 11 Hz in foraging and near 8 Hz in\n    rearing (Gaussian fits 10.7 Hz, SD 1.5, with a minor 5.5 Hz component in foraging; 8.1 Hz, SD 1.4\n    in rearing), and the separation is significant in 32 of 33 rats.\n  source: Results, Behavioral states are revealed when animals search inside an arena, paragraph 2;\n    Figure 1H legend; Discussion, paragraph 1\n  quote: Foraging occurred with a frequency centered near 11 Hz, while rearing occurred at a lower\n    frequency centered near 8 Hz. The separation of center frequencies for the two states was\n    significant ( p < 0.001 across 32 of 33 rats).\n  statistics:\n  - about: foraging against rearing sniff frequency, per rat\n    test: not named\n    p: 0.001\n    p_relation: \"<\"\n    n: 32 of 33 rats\n  expected:\n  - quantity: foraging main component mean\n    value: 10.7\n    tolerance: 1.07\n    unit: Hz\n  - quantity: foraging main component SD\n    value: 1.5\n    tolerance: 0.15\n    unit: Hz\n  - quantity: foraging minor component mean\n    value: 5.5\n    tolerance: 0.55\n    unit: Hz\n  - quantity: foraging main component relative amplitude\n    value: 0.9\n    tolerance: 0.09\n  - quantity: rearing component mean\n    value: 8.1\n    tolerance: 0.81\n    unit: Hz\n  - quantity: rearing component SD\n    value: 1.4\n    tolerance: 0.14\n    unit: Hz\n  - quantity: rats with significant separation\n    value: 32\n    tolerance: 3.2\n    unit: rats\n  criterion: Each sniff cycle's frequency is the inverse of the time between consecutive inspiration\n    onsets (the legend plots \"periods\" with fits in Hz); cycles assigned to foraging or rearing by\n    pitch (opening comment, S); pooled over the 33 rats, foraging fitted with two Gaussians and\n    rearing with one by least squares. The per-rat test is not named; readings (a) two-sample t-test,\n    (b) Mann-Whitney U test, (c) two-sample Kolmogorov-Smirnov test, of foraging against rearing cycle\n    frequencies, each at p < 0.001 with foraging higher. Reproduced when, under one reading of S and\n    of the test, the four means and SDs are within tolerance and at least 29 rats are significant;\n    partially reproduced when foraging is higher than rearing in most rats but the values miss.\n- id: fig1i-foraging-near-food\n  statement: Foraging and rearing are interspersed in time, but foraging dominates as the rat\n    approaches the food pellet (1,167 foraging trials from 10 rats).\n  source: Results, Behavioral states are revealed when animals search inside an arena, paragraph 2;\n    Figure 1I\n  quote: While foraging and rearing were interspersed across time (inset in Figure 1F ), the foraging\n    mode dominated the behavior as the rat approached the food pellet ( Figure 1I ).\n  criterion: Per trial (pellet drop to finding and consuming the pellet), the state of each time\n    point by pitch (opening comment, S, reading a), aligned to the time of finding the food; the\n    probability of foraging and of rearing per time bin over trials pooled from the rats with trial\n    times. Open, (1) the time axis (readings, time before finding the food; time normalised to each\n    trial's length), (2) what an \"event\" is (readings, time points; contiguous state epochs, counted\n    at their onset), (3) bin width (1 s, a plotting choice). Reproduced when, under one reading,\n    foraging probability exceeds rearing probability in every bin of the final quarter of the\n    approach and the foraging probability rises toward the find (Spearman correlation with time to\n    find negative, p < 0.05). The number of trials and rats used is reported against 1,167 and 10.\n- id: fig1j-rearing-near-wall\n  statement: Rearing is more frequent closer to the arena wall; the fractions of time spent foraging\n    and rearing both have significant linear-regression slopes against radial distance (p < 0.001, 17\n    rats).\n  source: Results, Behavioral states are revealed when animals search inside an arena, paragraph 2;\n    Figure 1J legend\n  quote: Rearing events were more frequent as the rat searched closer to the arena wall since the rat\n    reared to search along the wall ... the slopes of a linear regression are significant for both\n    cases, with p < 0.001\n  statistics:\n  - test: linear regression slope, foraging and rearing fractions against radial distance\n    p: 0.001\n    p_relation: \"<\"\n    n: 17 rats\n  criterion: Radial distance of the tracked torso from the arena centre (the ellipse fit of the floor\n    boundary when the dataset gives it; otherwise the centre of an ellipse fitted to the tracked\n    positions, an assumption); per distance bin, the fraction of time in foraging and in rearing\n    (pitch, opening comment S, reading a), per rat for 17 rats. Open, (1) the bins (readings, 5 cm and\n    10 cm from 0 to 0.5 m), (2) what is regressed (readings, the per-rat, per-bin fractions; the\n    across-rat averages per bin). The legend does not give the sign of the foraging slope.\n    Reproduced when, under one reading, the rearing slope is positive with p < 0.001 and the foraging\n    slope is significant at p < 0.001; its sign is reported.\n- id: fig2abc-yaw-breathing-coherence\n  statement: Head-torso yaw velocity has a slow component below 5 Hz and a fast one near the sniffing\n    frequency; it is strongly coherent with breathing at 8 to 12 Hz and weakly at 1 to 5 Hz.\n  source: Results, Head movements phase-locked to breathing during both foraging and rearing,\n    paragraph 1; Figure 2A to 2C legends\n  quote: Indeed, the two rhythms are strongly phase-locked in the 8 – 12 Hz band, albeit weakly\n    phase-locked in the 1 – 5 Hz band, that encompasses rhythmic head-turning.\n  criterion: Coherence of head-torso yaw velocity with breathing in foraging, 4 s segments,\n    half-bandwidth 2 Hz, 15 tapers (Figure 2C legend; opening comment, C), with its 0.95 confidence\n    level; phase-locking is significant coherence (Results). The paper shows one rat (582 windows);\n    which rat is not said, so readings (a) each torso-sensor rat, judged in more than half of them,\n    (b) all foraging segments pooled. Reproduced when, under one reading, coherence exceeds the\n    confidence level over at least half of 8 to 12 Hz, and its mean over 8 to 12 Hz is above its\n    mean over 1 to 5 Hz. The spectra of yaw velocity (4 s, half-bandwidth 1 Hz, 7 tapers; Figure 2B)\n    and their peaks near 2 and 11 Hz are reported.\n- id: fig2d-yaw-locked-both-states\n  statement: Head-torso and allocentric head yaw angular velocity, taken separately for clockwise and\n    counterclockwise movements, are rhythmic and phase-locked to breathing in both foraging and\n    rearing, while the sum of the two directions shows no correlation.\n  source: Results, Head movements phase-locked to breathing during both foraging and rearing,\n    paragraph 2; Figure 2D legend\n  quote: We observed that head-torso yaw angular velocity is rhythmic and phase-locked to breathing\n    for both foraging and rearing ... Lastly, phase-locking is also observed for allocentric head\n    yaw-angular velocity and breathing ( Figure 2D ). As a control, the correlation between yaw\n    movement and breathing was lost when the sum of the two directions is considered\n  criterion: Per rat and state, the yaw angular velocity averaged around inspiration onsets,\n    separately in CW and CCW epochs (Results; Figure 2D legend), then averaged over rats with SE\n    (egocentric 17/15 rats, allocentric 33/31 rats in foraging/rearing; rearing epochs under 0.4 s\n    left out). Open, how an epoch is assigned to a direction (readings, by the sign of the velocity at\n    each sample; by the sign of the slow, below 5 Hz, component); the averaging window (plus and\n    minus one sniff cycle, a plotting choice). Rhythmic and locked means a peak of the across-rat\n    average near the onset whose amplitude exceeds 2 SE of the across-rat mean, repeating at the\n    sniff period; the 2 SE bound is a choice made here, as the paper reports no test. Reproduced\n    when, under one reading, this holds for CW and CCW, egocentric and allocentric, in both states,\n    and the CW plus CCW sum has no peak above 2 SE.\n- id: fig2d-yaw-lag-difference\n  statement: The peak of head-torso yaw angular velocity lies close to inspiration onset for both CW\n    and CCW movements, with a time lag 11 ms greater in foraging than in rearing.\n  source: Results, Head movements phase-locked to breathing during both foraging and rearing,\n    paragraph 2; Figure 2D\n  quote: The peak amplitude occurs close to that of the onset of inspiration for both CW and CCW\n    movements and the time-lag is 11 ms greater for foraging than rearing\n  depends_on:\n  - fig2d-yaw-locked-both-states\n  expected:\n    quantity: foraging lag minus rearing lag\n    value: 11\n    tolerance: 1.1\n    unit: ms\n  criterion: The across-rat onset-triggered averages of fig2d-yaw-locked-both-states (egocentric);\n    the lag of the peak nearest the onset, foraging minus rearing. Open, whether the 11 ms is (a) for\n    CW, (b) for CCW, (c) the mean of the two (the sentence allows each). Reproduced when, under one\n    reading, the difference is within tolerance and both peaks lie within a quarter sniff cycle of\n    onset; partially reproduced when foraging lags rearing by a positive amount outside tolerance.\n- id: fig2d-cw-ccw-balance\n  statement: In foraging rats make about equal numbers of CW and CCW head movements, (NCCW - NCW) /\n    (NCCW + NCW) being -0.004 +/- 0.018 for head-torso turns (17 rats, 254 trials) and -0.017 +/-\n    0.028 for allocentric turns (33 rats, 471 trials).\n  source: Results, Head movements phase-locked to breathing during both foraging and rearing,\n    paragraph 2\n  quote: confirming that the rat makes approximately equal numbers of CW versus CCW movements in the\n    foraging state; ( N C C W - N C W ) / ( N C C W + N C W ) = - 0.004 ± 0.018 for egocentric head\n    turning ... and −0.017 ± 0.028 for allocentric head turning (471 total trials and an average\n    across 33 rats)\n  expected:\n  - quantity: egocentric CW/CCW asymmetry index\n    value: -0.004\n    tolerance: 0.018\n  - quantity: allocentric CW/CCW asymmetry index\n    value: -0.017\n    tolerance: 0.028\n  - quantity: trials, egocentric\n    value: 254\n    tolerance: 25.4\n  - quantity: trials, allocentric\n    value: 471\n    tolerance: 47.1\n  criterion: The tolerance is the spread the paper gives (it does not say SD or SEM). Per rat, NCW and\n    NCCW counted over all its trials in foraging, the index computed per rat and averaged over rats.\n    Open, what is counted (readings, (a) peaks of yaw velocity found with the Methods' movement-peak\n    rule, positive peaks CW and negative peaks CCW; (b) CW and CCW epochs of fig2d-yaw-locked-both-\n    states). Reproduced when, under one reading, both indices are within tolerance.\n- id: fig2e-pitch-phase-shift\n  statement: The timing of head pitch angular velocity relative to breathing advances from about a\n    quarter cycle after inspiration onset in foraging to about a quarter cycle before it in rearing,\n    a shift of half a cycle (pi radians).\n  source: Results, Head movements phase-locked to breathing during both foraging and rearing,\n    paragraph 3; Figure 2E legend\n  quote: The timing for the angular velocity of head-pitch relative to breathing advances from roughly\n    a quarter-cycle after the onset of inspiration to roughly a quarter-cycle before the onset. This\n    is half-a cycle in total or equivalently π radians in phase, as the rat changes state from\n    foraging to rearing ( Figure 2E ).\n  expected:\n    quantity: phase shift of pitch velocity relative to breathing, foraging to rearing\n    value: 1.0\n    tolerance: 0.1\n    unit: pi rad\n  criterion: Phase of the significant coherence between head pitch velocity and breathing,\n    half-bandwidth 2 Hz, with the Figure 2D data (33/31 rats), in each state (opening comment, C and\n    P); the shift is the rearing phase minus the foraging phase, wrapped. The Results say pi radians\n    and the Figure 2E legend says \"about pi/2 radians\"; the paper allows both, so readings (i) pi and\n    (ii) pi/2 (tolerance 0.05 pi), each under the readings of P. Reproduced when the shift is within\n    tolerance of pi under one reading of P; partially reproduced when it matches pi/2 only. The\n    onset-triggered pitch velocity peak lags (after onset in foraging, before onset in rearing) are\n    reported as a check.\n- id: fig2d-roll-state-dependent\n  statement: Head roll angular velocity is correlated with breathing during foraging but this\n    correlation is essentially absent during rearing.\n  source: Results, Head movements phase-locked to breathing during both foraging and rearing,\n    paragraph 3; Figure 2D\n  quote: the correlation of head-roll angular velocity with breathing is apparent during foraging but\n    is essentially absent during rearing (gray curve, Figure 2D )\n  criterion: The across-rat inspiration-onset-triggered average of head roll velocity per state, as\n    in fig2d-yaw-locked-both-states (33/31 rats). The paper gives no test; the 2 SE bound of that\n    claim is used. Reproduced when the foraging average has a peak near onset above 2 SE and the\n    rearing average has none; the peak-to-trough amplitudes are reported. Coherence of roll velocity\n    with breathing (half-bandwidth 2 Hz, opening comment C) is shown as a variant.\n- id: figs1-neck-locked-to-head\n  statement: The activity of each of the five neck muscles is phase-locked with head movement.\n  source: Results, Neck muscles phase-locked to breathing during both foraging and rearing, paragraph\n    2; Figure S1B to S1D legends\n  quote: The activities of all five neck muscles were phase-locked with head movements ( Figure S1B –\n    D ), thus confirming their individual roles as drivers of head movement.\n  criterion: Coherence of each neck muscle's EMG envelope with head yaw velocity in foraging, pooled\n    over rats (SM 7, CM 8, CT 11, SP 10, BC 7), 4 s segments, half-bandwidth 1 Hz, 7 tapers (Figure S1C\n    legend; opening comment, C), and with head-torso yaw velocity for the torso-sensor rats.\n    Phase-locking is coherence above the 0.95 confidence level (Results). Reproduced when, for all\n    five muscles, head yaw coherence is significant somewhere in the sniffing band (readings, 8 to 14\n    Hz; at 11 Hz); partially reproduced for three or four. Segment counts are reported against the\n    legend (SM 1803, CM 2039, CT 3013, SP 2557, BC 1435).\n- id: fig3e-neck-onset-modulation\n  statement: The EMG envelopes of all five neck muscles are correlated with inspiration onset; the\n    sternomastoid has its greatest modulation in rearing, while the other four have greater amplitude\n    and a simpler rhythm in foraging.\n  source: Results, Neck muscles phase-locked to breathing during both foraging and rearing, paragraph\n    2; Figure 3E legend\n  quote: We further observed that the activation of all five neck muscles were correlated with the\n    onset of sniffing ( Figure 3E ). ... The sternomastoid muscle is unique in that it has the greatest\n    amplitude of modulation for rearing, in concordance with the associated change in pitch. All other\n    ventral and dorsal muscles have a greater amplitude and present a simpler rhythmic pattern during\n    foraging as opposed to rearing.\n  criterion: Per rat and muscle, the EMG envelope averaged around inspiration onsets of sniff cycles\n    of 4 to 14 Hz (Figure 3E legend), with SE, by state (foraging, between, rearing; opening comment,\n    S). Correlated means a modulation (peak to trough within one cycle) larger than 2 SE, a bound\n    chosen here as no test is given. Amplitude is compared within a rat and muscle, so the\n    normalisation, not given for Figure 3E, does not matter. Rats per opening comment R. Reproduced\n    when all five muscles are modulated in foraging, SM's modulation is larger in rearing than in\n    foraging, and CM, CT, SP and BC are larger in foraging; partially reproduced when four of these\n    five comparisons hold. \"Simpler rhythmic pattern\" is not judged; the averages are shown. Onset\n    counts are reported against the legend's example rats.\n- id: fig4d-orofacial-timing\n  statement: From foraging to rearing the vibrissa intrinsic muscle changes its waveform from sine to\n    sawtooth with little change in timing, while nasolabialis and deflector nasi activity is delayed.\n  source: Results, Vibrissa, facial, and nose muscles lock to breathing for both foraging and rearing,\n    paragraph 2; Figure 4D legend\n  quote: A change in the shape of the waveform from sine- to sawtooth-like is seen for intrinsic muscle\n    activity (3 rats) in the transition from foraging to rearing, i.e., increasing pitch-angle,\n    although timing is largely unchanged. In contrast to the case for the intrinsic muscle,\n    nasolabialis activity (3 rats) and deflector nasi activity (7 rats) are retarded in time across the\n    transition from foraging to rearing.\n  criterion: Onset-triggered EMG envelope averages for VI, NL and DN as in fig3e-neck-onset-modulation\n    (4 to 14 Hz cycles; opening comment S and R). Timing is the lag of the largest peak within the\n    cycle after onset. Reproduced when the NL and DN peak lags are later in rearing than in foraging,\n    and the change for VI is smaller than the change for each of NL and DN. The waveform shape is\n    shown with the rise and fall times of the VI cycle; no threshold for \"sawtooth\" is in the paper,\n    so shape is reported, not judged.\n- id: fig5a-neck-subgroups\n  statement: In foraging sternomastoid and cleidomastoid fire most at exhalation and clavotrapezius,\n    splenius and biventer cervicis just after inspiration onset, about -0.75 pi apart; in rearing SM\n    and CM shift to inspiration onset, the second group's modulation weakens and moves toward\n    expiration, and the difference between the groups is kept.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 1; Figure 5A\n  quote: During foraging, these two muscles are maximally activated upon exhalation ( Figure 5A ). When\n    the animal switched from the foraging to the rearing state, the activities of these muscles\n    dramatically shifted to coincide with the onset of inspiration. ... These three muscles were\n    maximally activated just after the onset of inspiration as the rat foraged, with a phase\n    difference of about - 0.75 π radians compared to the first subgroup ( Figure 5A ). Here, when the\n    animal switched from foraging to rearing, the modulation of the clavotrapezius, splenius, and\n    biventer cervicis muscles by breathing is diminished and shifted toward a peak modulation at\n    expiration. The phase difference between muscle subgroups is maintained.\n  expected:\n    quantity: phase of CT/SP/BC peak minus SM/CM peak, foraging\n    value: -0.75\n    tolerance: 0.075\n    unit: pi rad\n  criterion: Per rat and muscle, EMG envelope peaks (Methods' EMG peak rule), each given its phase in\n    its sniff cycle (0 at onset, 2 pi at the next onset; cycles of 4 to 14 Hz, as in the Figure 5C\n    legend), by state; the probability density of peak phase (Figure 5A); its mode is the phase of\n    maximal activation. Inspiration runs from onset to the thermocouple peak, expiration from there\n    to the next onset. Group phase is the circular mean of the members' modes. Open, the density\n    bin (readings, pi/8 and pi/16) and rats (opening comment, R). Reproduced when, under one reading,\n    (1) SM and CM modes lie in expiration in foraging and within pi/4 of onset in rearing, (2) CT, SP\n    and BC modes lie in inspiration in foraging and in expiration in rearing, with a smaller\n    modulation depth (maximum over minimum of the density) in rearing, (3) the foraging group\n    difference is within tolerance, and (4) the rearing group difference is within 0.25 pi of the\n    foraging one (\"maintained\"; a bound chosen here). Partially reproduced when three of the four\n    hold.\n- id: fig5b-neck-coherence-significant\n  statement: All five neck muscles are significantly coherent with breathing in foraging, at 8 to 14\n    Hz, and in rearing, at 6 to 11 Hz.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 2; Figure 5B legend\n  quote: All five pairs of neck muscles were significantly modulated by breathing during both\n    foraging, at 8 to 14 Hz, and rearing, at 6 to 11 Hz ( Figure 5B )\n  criterion: Coherence of each muscle's EMG envelope with breathing per state, pooled over rats (SM 7,\n    CM 8, CT 11, SP 10, BC 7), 4 s segments, half-bandwidth 1 Hz, 7 tapers, jackknife SE, 0.95\n    confidence level (Figure 5B legend; opening comment, C and S for segment states). Reproduced when,\n    for all five muscles, coherence exceeds the confidence level over most (more than half) of 8 to\n    14 Hz in foraging and of 6 to 11 Hz in rearing; partially reproduced when this holds for all\n    five in foraging only. Segment counts are reported against the legend (foraging SM 1,803, CM\n    2,039, CT 3,013, SP 2,557, BC 1,435; rearing 67, 74, 158, 110, 115).\n- id: fig5b-neck-phase-shifts\n  statement: Sternomastoid, cleidomastoid, splenius and biventer cervicis shift their phase relative to\n    breathing by about pi radians from foraging to rearing; clavotrapezius, in phase with SP and BC in\n    foraging, shifts by only about pi/2.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 2; Figure 5B; Figure 7A legend\n  quote: Four of the five neck muscles, i.e., the sternomastoid, cleidomastoid, splenius, and biventer\n    cervicis, shifted their phases with respect to breathing by ~ π radians as the animal switched\n    between foraging and rearing ( Figure 5B ). The exception is the clavotrapezius muscle, which is in\n    phase with the splenius and biventer cervicis muscles during foraging, but only shifted its phase\n    relationship with breathing by ~ π / 2 radians when the animal switched to rearing.\n  depends_on:\n  - fig5b-neck-coherence-significant\n  expected:\n  - quantity: absolute phase shift, SM\n    value: 1.0\n    tolerance: 0.1\n    unit: pi rad\n  - quantity: absolute phase shift, CM\n    value: 1.0\n    tolerance: 0.1\n    unit: pi rad\n  - quantity: absolute phase shift, SP\n    value: 1.0\n    tolerance: 0.1\n    unit: pi rad\n  - quantity: absolute phase shift, BC\n    value: 1.0\n    tolerance: 0.1\n    unit: pi rad\n  - quantity: absolute phase shift, CT\n    value: 0.5\n    tolerance: 0.05\n    unit: pi rad\n  criterion: The coherence phase of fig5b-neck-coherence-significant at the sniffing frequency in each\n    state (opening comment, P), rearing minus foraging, wrapped, absolute value. In phase in foraging\n    means the CT phase within 0.25 pi of the SP and BC phases (a bound chosen here). Reproduced when,\n    under one reading of P and C, the five shifts are within tolerance and CT is in phase with SP and\n    BC; partially reproduced when three or four shifts are.\n- id: fig5c-orofacial-activation-phase\n  statement: In foraging the vibrissa intrinsic muscle fires at the start of inspiration, the\n    nasolabialis after a delay, and the deflector nasi twice, mid and end of inspiration; in rearing\n    VI fires closer to onset, NL later, and DN during expiration.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 3; Figure 5C legend\n  quote: During foraging, the intrinsic vibrissa muscles (4 bilaterally and 1 unilaterally implanted\n    rat) are activated at the start of inspiration, with the retractor nasolabialis (3 bilateral)\n    activated after a delay ( Figure 5C ). Interestingly, the EMG envelope of the deflector nasi\n    muscle (3 bilateral and 4 unilateral) consists of two peaks, one in the middle and one at the end\n    of inspiration ... A small change occurred for the intrinsic muscles, which are activated closer\n    to the onset of inspiration, and for the retractor nasolabialis, which is activated later in the\n    sniff-cycle. A large change occurred for the deflector nasi muscle, which is now activated during\n    expiration ( Figure 5C ).\n  criterion: Peak-phase densities per rat and muscle as in fig5a-neck-subgroups (cycles of 4 to 14 Hz,\n    Figure 5C legend; opening comment S and R). Inspiration is split into thirds for \"start\",\n    \"middle\" and \"end\" (a choice made here). Reproduced when, under one reading, in foraging the VI\n    mode is in the first third of inspiration, the NL mode is later than VI, and the DN density has\n    two local maxima within inspiration, one in its middle and one in its last third; in rearing the\n    VI mode is nearer onset than in foraging, the NL mode later than in foraging, and the DN mode in\n    expiration. Partially reproduced when the DN findings hold and one of the VI or NL ones fails.\n- id: fig5d-orofacial-phase-shifts\n  statement: From foraging to rearing the coherence phase with breathing shifts by about pi/4 for the\n    vibrissa intrinsic and nasolabialis muscles and by about 0.65 pi for the deflector nasi.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 4; Figure 5D legend\n  quote: The phase shifts for the intrinsic and nasolabialis muscles are small, about π/4 radians,\n    between foraging and rearing. In contrast, the deflector nasi shifts its phase relationship with\n    breathing by ~ 0.65 π radians when the animal switches to rearing ( Figure 5D ).\n  expected:\n  - quantity: absolute phase shift, VI\n    value: 0.25\n    tolerance: 0.025\n    unit: pi rad\n  - quantity: absolute phase shift, NL\n    value: 0.25\n    tolerance: 0.025\n    unit: pi rad\n  - quantity: absolute phase shift, DN\n    value: 0.65\n    tolerance: 0.065\n    unit: pi rad\n  criterion: Coherence of each muscle's EMG envelope with breathing per state, pooled over rats (VI 5,\n    NL 3, DN 7), 4 s segments, half-bandwidth 1 Hz, 7 tapers (Figure 5D legend, \"parameters as in panel\n    B\"; opening comment C), significant at the 0.95 level in the sniff band of each state; the phase\n    shift as in fig5b-neck-phase-shifts (opening comment, P). Reproduced when, under one reading, all\n    three shifts are within tolerance; partially reproduced when the DN shift is within tolerance and\n    the VI and NL shifts are both below 0.5 pi. Window counts are reported against the legend (VI\n    648/72, NL 288/55, DN 1,668/122).\n- id: figs2ab-dn-unilateral\n  statement: Bilateral coactivation of the deflector nasi predominates in both states, but unilateral\n    activation is more common in foraging than in rearing (3 rats).\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 5; Figure S2A and S2B legends\n  quote: Bilateral coactivation of deflector nasi muscle predominates under all conditions, yet\n    unilateral activation is more prevalent during foraging than during rearing ( Figure S2A , B ).\n  criterion: In the 3 rats with bilateral DN, EMG peaks (Methods' EMG peak rule) on each side; a peak\n    is bilateral when the other side has a peak nearby, else unilateral. The window is not given;\n    readings (a) within a quarter of the rat's median sniff period, (b) within the same sniff cycle.\n    Also the coherence of right with left DN envelopes, 4 s segments, half-bandwidth 2 Hz, 15 tapers\n    (Figure S2B legend; 692 foraging and 20 rearing segments). Reproduced when, under one reading,\n    the unilateral fraction is below 0.5 in both states and higher in foraging than in rearing (pooled\n    over the 3 rats; per rat shown). The coherence at the sniffing frequency (lower in foraging is the\n    expected direction) is reported as support.\n- id: figs2c-dn-ct-order\n  statement: Nose twitching is phase-locked to head movement in both states; deflector nasi activation\n    lags clavotrapezius activation in foraging and precedes it in rearing.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 5; Figure S2C legend\n  quote: Further to this point, nose twitching was phase-locked to head movement during both foraging\n    and rearing ( Figure S2C ). Yet activation of the defector nasi muscle lags activation of the\n    clavotrapezius muscle during foraging, but precedes activation of the clavotrapezius muscle during\n    rearing.\n  criterion: Coherence of the left DN with the left CT envelope, 3 rats, 4 s segments, half-bandwidth\n    2 Hz, 15 tapers, with jackknife SE and the 0.95 confidence level (Figure S2C legend; 842 foraging\n    and 87 rearing segments). Locked means coherence above the confidence level in the sniff band of\n    the state. Lead and lag are from the coherence phase at the sniffing frequency (opening comment,\n    P), with the sign fixed by the cross-spectrum convention checked on a shifted copy of one\n    signal. Reproduced when, under one reading of P, both states are locked and the sign of the\n    phase reverses with DN lagging in foraging and leading in rearing. The lag of the peak of the\n    envelope cross-correlation is shown as a variant.\n- id: figs2d-ipsilateral-whisk-nose\n  statement: During head turns the vibrissa intrinsic and deflector nasi muscles ipsilateral to the\n    turn are more active than the contralateral ones.\n  source: Results, Shifts in phase among motor actions and breathing between foraging and rearing,\n    paragraph 5; Figure S2D legend\n  quote: The most salient observation is that the vibrissa intrinsic and the deflector nasi muscles on\n    the side of the head ipsilateral to a head-turn have greater magnitudes than those on the\n    contralateral side ( Figure S2D ).\n  criterion: Per rat with bilateral VI or DN, each EMG envelope normalised with its median at zero and\n    its 10th to 90th percentile range set to one (Figure S2D legend), averaged around CCW and CW peaks\n    of head yaw velocity (Methods' movement peak rule). A CW turn (seen from above) turns the head\n    right, so the right muscle is ipsilateral; CCW the left. Magnitude is the peak of the average\n    within plus and minus 0.1 s of the yaw peak (a window chosen here, about one sniff cycle).\n    Reproduced when, for both VI and DN, the ipsilateral peak exceeds the contralateral peak for\n    both turn directions in more than half of the rats (opening comment, R). Head-torso yaw is a\n    variant.\n- id: fig6bc-two-yaw-clusters\n  statement: In foraging, peaks of head-torso yaw velocity, for both CW and CCW turns, fall in two\n    clusters in the sniff cycle, one inspiratory and one expiratory, centred near 0.96 and 4.28\n    radians (17 rats).\n  source: Results, Inspiration occurs at the transition from outward to inward horizontal turns,\n    paragraph 1; Figure 6B and 6C legends\n  quote: For both counterclockwise and clockwise head-turns, the location of the peaks forms two\n    clusters within the spectral band of sniffing. One cluster occurs during the inspiratory phase of\n    a head-turn and the other during the expiratory phase ( Figure 6B ).\n  expected:\n  - quantity: inspiratory cluster centre\n    value: 0.96\n    tolerance: 0.096\n    unit: rad\n  - quantity: expiratory cluster centre\n    value: 4.28\n    tolerance: 0.428\n    unit: rad\n  criterion: Peaks of head-torso yaw velocity (Methods' movement peak rule; positive CW, negative CCW)\n    in foraging, each given its phase in its sniff cycle; cycles of 8 to 14 Hz (Figure S3 legend, \"8 -\n    14 Hz in panels C-F\"; foraging). The density of phases pooled over 17 rats (Figure 6C). The Figure\n    6C legend uses the centres to define its windows, so the centres are a reading of the paper,\n    tested here as the two largest modes of the density. Open, the density bin (readings, pi/8 and\n    pi/16). Reproduced when, for CW and CCW, the density has two modes within tolerance of the two\n    centres; partially reproduced when bimodal with one mode outside tolerance.\n- id: fig6de-inward-on-inspiration\n  statement: In foraging, whether a head turn falls in inspiration or expiration depends on where the\n    head is relative to the midline (p < 0.001 in 16 of 17 rats); inward turns occur more often in\n    inspiration and outward turns in expiration, for both directions.\n  source: Results, Inspiration occurs at the transition from outward to inward horizontal turns,\n    paragraph 2; Figure 6D and 6E legends\n  quote: We found that the division of inspiration and expiration events depends on the location of\n    the head relative to the midline of the animal ( p < 0.001 in 16 of 17 rats, Kolmogorov-Smirnov\n    test) ( Figure 6D ). Inward turns, i.e., toward the midline, are more likely to occur during\n    inspiration for both counterclockwise and clockwise head rotations ( Figure 6E ).\n  statistics:\n  - about: head-torso yaw angle at INS against EXP peaks, per rat\n    test: Kolmogorov-Smirnov test\n    p: 0.001\n    p_relation: \"<\"\n    n: 16 of 17 rats\n  depends_on:\n  - fig6bc-two-yaw-clusters\n  expected:\n    quantity: rats with p < 0.001\n    value: 16\n    tolerance: 1.6\n    unit: rats\n  criterion: The peaks of fig6bc-two-yaw-clusters labelled INS or EXP by phase window. The paper gives\n    two windows, readings (a) pi/2 wide, centred at 0.96 and 4.28 rad (Figure 6C legend), (b) [0.05 pi,\n    0.55 pi] and [1.1 pi, 1.6 pi] (Figure S3 legend). Per rat, a two-sample Kolmogorov-Smirnov test of\n    the head-torso yaw angle at INS against EXP peaks. Open, the direction (readings, CW and CCW tested\n    separately, a rat counting when both are significant; peaks of both directions pooled). Inward is\n    CCW with the head right of the midline (angle positive) and CW with the head left (angle\n    negative). Reproduced when, under one reading, at least 15 rats are significant at p < 0.001 and,\n    pooled over rats, the median yaw angle at INS-CCW peaks exceeds that at EXP-CCW peaks and the\n    median at INS-CW is below that at EXP-CW; partially reproduced when the direction holds with 9 to\n    14 rats significant.\n- id: figs3ab-rearing-less-evident\n  statement: In rearing the dependence of inspiratory versus expiratory turns on head position is less\n    evident, significant for CCW turns (p = 0.0013, 269 INS and 458 EXP) but not for CW turns (p =\n    0.16, 400 INS and 424 EXP), pooled over 17 rats.\n  source: Results, Inspiration occurs at the transition from outward to inward horizontal turns,\n    paragraph 3; Figure S3A and S3B legends\n  quote: The inward versus outward dependence of horizontal head movement with sniffing is less evident\n    when the rat is in the rearing state ( p = 0.0013 for CCW and p = 0.16 for CW head movements;\n    Kolmogorov-Smirnov test)\n  statistics:\n  - about: CCW, yaw angle at INS against EXP scans, rearing\n    test: Kolmogorov-Smirnov test\n    p: 0.0013\n    n: 269 INS and 458 EXP scans from 17 rats\n  - about: CW, yaw angle at INS against EXP scans, rearing\n    test: Kolmogorov-Smirnov test\n    p: 0.16\n    n: 400 INS and 424 EXP scans from 17 rats\n  depends_on:\n  - fig6de-inward-on-inspiration\n  expected:\n  - quantity: INS CCW scans, rearing\n    value: 269\n    tolerance: 26.9\n  - quantity: EXP CCW scans, rearing\n    value: 458\n    tolerance: 45.8\n  - quantity: INS CW scans, rearing\n    value: 400\n    tolerance: 40\n  - quantity: EXP CW scans, rearing\n    value: 424\n    tolerance: 42.4\n  criterion: As fig6de-inward-on-inspiration in rearing, with INS and EXP windows [0.05 pi, 0.55 pi]\n    and [1.1 pi, 1.6 pi] and cycles of 6 to 10 Hz (Figure S3 legend), scans pooled over 17 rats, one\n    Kolmogorov-Smirnov test per direction. The CW result is a claim of absence, judged on this test at\n    p < 0.05. Reproduced when the CCW test gives p < 0.05, the CW test p >= 0.05, and the KS statistic\n    for each direction is smaller in rearing than in foraging (pooled the same way); the four counts\n    are reported against the expected values. Partially reproduced when the KS statistics are smaller\n    in rearing but the p-values fall otherwise.\n- id: figs3cdef-other-features\n  statement: Inspiratory and expiratory head turns also differ in distribution of radial position in\n    the arena (p < 0.01 in 5 of 17 rats), locomotion speed (p < 0.001 in 11 of 17) and head-turn speed\n    (p < 0.001 in 16 of 17).\n  source: Results, Inspiration occurs at the transition from outward to inward horizontal turns,\n    paragraph 4; Figure S3C to S3F legends\n  quote: We find a bimodal distribution for the radial location in the arena ( p < 0.01 in 5 of 17\n    rats, Kolmogorov-Smirnov test) ( Figure S3C , D ), for the locomotion speed ( p < 0.001 in 11 of 17\n    rats, Kolmogorov-Smirnov test) ( Figure S3E ), and for the instantaneous speed of the head-turn ( p\n    < 0.001 in 16 of 17 rats, Kolmogorov-Smirnov test) ( Figure S3F ).\n  statistics:\n  - about: radial location, INS against EXP\n    test: Kolmogorov-Smirnov test\n    p: 0.01\n    p_relation: \"<\"\n    n: 5 of 17 rats\n  - about: locomotion speed, INS against EXP\n    test: Kolmogorov-Smirnov test\n    p: 0.001\n    p_relation: \"<\"\n    n: 11 of 17 rats\n  - about: head-turn speed, INS against EXP\n    test: Kolmogorov-Smirnov test\n    p: 0.001\n    p_relation: \"<\"\n    n: 16 of 17 rats\n  depends_on:\n  - fig6de-inward-on-inspiration\n  expected:\n  - quantity: rats significant, radial location\n    value: 5\n    tolerance: 0.5\n    unit: rats\n  - quantity: rats significant, locomotion speed\n    value: 11\n    tolerance: 1.1\n    unit: rats\n  - quantity: rats significant, head-turn speed\n    value: 16\n    tolerance: 1.6\n    unit: rats\n  criterion: The INS and EXP foraging scans of fig6de-inward-on-inspiration (8 to 14 Hz cycles, both\n    window readings). Per scan, the distance to the arena wall (Figure S3D; arena radius 0.5 m, centre\n    as in fig1j-rear-near-wall), the locomotion speed as the time derivative of the tracking data\n    (Figure S3E legend), and the head-torso yaw speed at the peak. Per rat, a two-sample\n    Kolmogorov-Smirnov test of INS against EXP for each, at p < 0.01, p < 0.001 and p < 0.001. Open,\n    whether CW and CCW are pooled (readings, pooled; separately, a rat counting when either is\n    significant). Reproduced when, under one reading, the three counts are within tolerance (counts\n    are whole rats, so 5 and 11 must match exactly, 16 within one); partially reproduced when two are.\n- id: figs3f-expiratory-turns-faster\n  statement: The maximal head speed is in general greater in expiratory turns than in inspiratory\n    turns.\n  source: Results, Inspiration occurs at the transition from outward to inward horizontal turns,\n    paragraph 4; Figure S3F; Discussion, paragraph 3\n  quote: In general, the maximal head-speed during expiratory turns is greater than the maximal speed\n    in inspiratory turns ( Figure S3F ).\n  depends_on:\n  - fig6de-inward-on-inspiration\n  criterion: The head-torso yaw speed at each INS and EXP foraging peak (fig6de-inward-on-inspiration,\n    both window readings). The paper shows one rat and gives no test. Reproduced when the median speed\n    of EXP peaks exceeds that of INS peaks in more than half of the 17 rats and pooled over rats\n    (opening comment, R, both readings); the per-rat medians are reported.\n- id: figs3g-bilateral-coactivation\n  statement: Left and right neck muscles are coactivated, their cross-correlation peaking at zero lag\n    for all five muscles; the cleidomastoid alone also shows peaks at plus and minus 0.25 s, tied to\n    slow head orientation.\n  source: Results, Inspiration occurs at the transition from outward to inward horizontal turns,\n    paragraph 5; Figure S3G legend\n  quote: This indicates that bilateral muscles are coactivated, as occurs at most joints 45 , and the\n    net torque determines the resultant direction of the head-rotation. Yet the cleidomastoid muscle,\n    unlike the other four neck muscles, showed peaks at ± 0.25 s in the cross-correlation between its\n    left and right instantiations ( Figure S3G )\n  expected:\n    quantity: lag of CM side peaks\n    value: 0.25\n    tolerance: 0.025\n    unit: s\n  criterion: Per rat with a bilateral neck implant, the cross-correlation of left and right EMG\n    envelopes in foraging, averaged over 4 s segments with SE (Figure S3G legend; SM and CM 34, CT 152,\n    SP and BC 144 segments in the example rats). The text's preceding sentence says \"relative to\n    breathing\", but the panels it cites (S1D, S3G) show left against right; the left-right reading is\n    used. Open, whether envelopes are mean-subtracted and normalised (readings, Pearson\n    cross-correlation coefficient; raw cross-covariance). Reproduced when, for all five muscles, the\n    largest peak is within 0.025 s of zero lag, and CM (but none of the other four) has local maxima\n    at plus and minus 0.25 s within tolerance that exceed 2 SE of the surrounding trough (a bound\n    chosen here); opening comment R for rats.\n- id: model-neck-three-oscillators\n  statement: In the three-oscillator model, with neck intrinsic frequency 9.5 Hz and breathing at 11\n    Hz (foraging) or 8 Hz (rearing), a delay of 20 ms with coupling 19.2 rad/s gives a phase shift of\n    pi between states, and an inhibitory neck-neck coupling of -13.2 rad/s gives the -0.75 pi offset\n    between neck groups.\n  source: STAR Methods, Model, Application, Breathing drives the neck oscillator; Figure S4A;\n    Discussion, Phase shift among behavioral states\n  quote: A plausible pair of solutions is τ = 20 m s and Γ B = 19.2 r a d / s . ... We find Γ N = -\n    13.2 r a d / s from Eq (23) .\n  expected:\n  - quantity: neck coupling strength for tau = 20 ms\n    value: 19.2\n    tolerance: 1.92\n    unit: rad/s\n  - quantity: neck-neck coupling\n    value: -13.2\n    tolerance: 1.32\n    unit: rad/s\n  criterion: A computation from the paper's equations, not a test on recorded data. Solve Eq (30) for\n    Gamma_B with tau = 20 ms, omega_N = 19 pi rad/s, omega_B = 22 pi and 16 pi rad/s and a shift of\n    magnitude pi, under the bound of Eq (24); and Eq (23) for Gamma_N with beta = -0.75 pi. Which\n    omega_B enters Eq (23) and which arcsine branch is taken are open; readings, foraging or rearing\n    omega_B, principal or second branch, the magnitude of Gamma_N compared and its sign from mutual\n    inhibition (Gamma_N < 0, Methods). Reproduced when both values are within tolerance under one\n    reading. A variant uses the centre frequencies and neck phase shifts measured in\n    fig1h-sniff-frequency-by-state and fig5b-neck-phase-shifts.\n- id: model-nose-two-oscillators\n  statement: In the two-oscillator model of breathing driving the nose, a delay of 10 ms with coupling\n    11.8 rad/s gives the 0.65 pi phase shift of the deflector nasi between states.\n  source: STAR Methods, Model, Application, Breathing drives the nose oscillator; Figure S4B;\n    Discussion, Phase shift among behavioral states, paragraph 3\n  quote: A plausible pair of solutions is τ = 10 m c and Γ B = 11.8 r a d / s .\n  expected:\n    quantity: nose coupling strength for tau = 10 ms\n    value: 11.8\n    tolerance: 1.18\n    unit: rad/s\n  criterion: A computation from the paper's equations, not a test on recorded data. Solve Eq (31) for\n    Gamma_B with tau = 10 ms (\"10 m c\" in the text, read as ms, as the Discussion gives 10 ms),\n    omega_N = 19 pi rad/s, omega_B = 22 pi and 16 pi rad/s and a shift of magnitude 0.65 pi, under the\n    bound of Eq (7). Reproduced when the solution is within tolerance. A variant uses the DN shift\n    measured in fig5d-orofacial-phase-shifts.\n"
}
```

```
File created successfully at: claims/liao-2023.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/fig1j-rear-near-wall/fig1j-rearing-near-wall/' claims/liao-2023.yaml; python tools/claims_check.py claims/liao-2023.yaml paper/10.1016-j.cub.2023.04.008.txt; grep -n -E "—|rather" claims/liao-2023.yaml; python3 - <<'E'
import re
for i,l in enumerate(open('claims/liao-2023.yaml'),1):
    if l.lstrip().startswith('#'): continue
    m=re.match(r'^\s*(-\s+)?[a-z_]+: (.*)$',l)
    body=m.group(2) if m else l.strip()
    if ': ' in body and not body.startswith('"'): print(i,l.rstrip())
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/liao-2023.yaml'));ids={c['id'] for c in d['claims']}
print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
print(sum('criterion' in c for c in d['claims']), sum('statistics' in c for c in d['claims']), sum('expected' in c for c in d['claims']))
import re;t=open('claims/liao-2023.yaml').read();print(set(re.findall(r'fig[0-9a-z-]+|model-[a-z-]+|methods-[a-z]+',t))-ids)"; git status --short
```

```
[]
31 5 17
{'figure', 'fig2d-yaw-locked-both-'}
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/liao-2023.yaml
?? scripts
```

**Agent**

One claim reference breaks across lines and would read as "both- states". Fixing it.

**Agent calls Bash**

```bash
grep -n "locked-both-$" claims/liao-2023.yaml
```

```
328:    rule, positive peaks CW and negative peaks CCW; (b) CW and CCW epochs of fig2d-yaw-locked-both-
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/liao-2023.yaml",
 "old_string": "    rule, positive peaks CW and negative peaks CCW; (b) CW and CCW epochs of fig2d-yaw-locked-both-\n    states).",
 "new_string": "    rule, positive peaks CW and negative peaks CCW; (b) CW and CCW epochs of\n    fig2d-yaw-locked-both-states)."
}
```

```
The file claims/liao-2023.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/liao-2023.yaml paper/10.1016-j.cub.2023.04.008.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/liao-2023.yaml` with 31 claims. The quote checker reports 31 claims, 31 quotes, 8 statistical values and 0 problems. Nothing is committed.

**Text read.** The PubMed Central author manuscript (PMC10225163), which has the main text, STAR Methods with the model, and the figure legends. Also the publisher's supplement (mmc2.pdf, as text): the legends of Figures S1 to S4 and Table S1. I opened no PDF page.

**Code.** The paper links none. It says the model code will be on GitHub, but names no repository. It uses the Chronux toolbox for spectral analysis; I didn't read it, and say so in the file.

**Claims.** All 31 have quotes and none needs an `inferred` note. Every claim has a criterion, 5 record statistics (8 p-values), and 17 have expected values.
- 2 are model calculations with no recorded data. I checked their parameter values against the paper's equations and they agree.
- 1 records the cohort counts.

**Details the paper leaves open, with the readings named:**
- **EMG filter:** the Methods print low-pass 300 Hz and high-pass 9,999 Hz, which leaves no band. The reading used is a band-pass of 300 to 9,999 Hz.
- **Assigning a state:** a sample, cycle or window counts as foraging or rearing (a) when every sample is in the state, (b) by pitch at inspiration onset, or (c) by mean pitch. It is also open whether the 0.4 s minimum for rearing epochs applies beyond Figure 2D.
- **Breathing signal in the coherence:** the continuous thermocouple signal or the inspiration onsets.
- **Phase "at the sniffing frequency":** at 11 Hz and 8 Hz, at peak coherence, or the mean over the significant band.
- **How many rats must show a result** when a figure shows "individual rats": pooled over rats, or more than half the rats.
- **Pitch phase shift (Figure 2E):** the Results say π and the legend says about π/2. Both are named.
- **INS and EXP phase windows:** Figure 6C and Figure S3 define them differently. Both are run.
- **The 11 ms lag:** clockwise, counterclockwise, or their mean.
- **What counts as a clockwise or counterclockwise movement:** velocity peaks or epochs.
- **Statistical test for the sniff frequency difference (Figure 1H):** not named. The readings are a t-test, a Mann-Whitney test or a Kolmogorov-Smirnov test.
- **Other open choices:**
  - Which 29 of 33 rats enter Figure 1F, and the bin widths.
  - How Figure 1I aligns time and what counts as an event.
  - The regression unit and bins in Figure 1J.
  - The window for unilateral nose-muscle (DN) activation.
  - Whether CW and CCW are pooled in the per-rat Kolmogorov-Smirnov tests.
  - Which frequency and which arcsine solution enter model Eq. 23.

Where the paper gives no test, I set a bound and labelled it as chosen here. Examples are "2 SE" for "phase-locked", 0.25π for "maintained", and the thirds of inspiration.

**Missing or garbled in the paper:**
- The reference list is empty, so reference 92 (cited for the analysis code) can't be resolved.
- Table S1's columns can't be matched to muscles; no claim rests on it.
- The text attributes the zero-lag left-right cross-correlation (Figure S3G) to correlation "relative to breathing". The left-right reading is used.
- The archive gives the dataset only a title. No claim lacked a supplement it needed.

## End of run

29 turns, 6 minutes, $2.26 at API prices, result: success.
