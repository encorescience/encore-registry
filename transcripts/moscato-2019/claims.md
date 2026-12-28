# moscato-2019 · claims · run 48180225166

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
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
wc -l paper/*.txt; cat papers/datasets/moscato-2019.yaml 2>/dev/null; ls questions/moscato-2019.yaml 2>/dev/null; grep -rl "YFQ9-MCP" --include=*.yaml . | head; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fncel.2019.00084.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -B2 -A12 "yfq9" targets/ebrains_choices.yaml | head -60
```

```
25-  - 10.25493/REHY-EEX
26-  - 10.25493/NHHM-1S5
27:  - 10.25493/YFQ9-MCP
28-  - 10.25493/H38T-5C2
29-  - 10.25493/AM91-2D
30-  - 10.25493/42NK-RYF
31-  - 10.25493/CJ9N-6CZ
32-  - 10.25493/BY0J-9P9
33-  - 10.25493/JNFA-HDP
34-  - 10.25493/CHJG-7QC
35-  - 10.25493/M1AQ-3AC
36-  - 10.25493/12X0-NBY
37-  - 10.25493/2WE9-RYF
38-  - 10.25493/R6ZZ-400
39-  functional_imaging:
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fncel.2019.00084.txt",
 "offset": 190
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rli "yfq9" targets/ papers/ 2>/dev/null | head; grep -rn -i -A8 "yfq9-mcp" targets/*.yaml targets/**/*.json 2>/dev/null | grep -v choices | head -40
```

```
targets/ebrains_choices.yaml
targets/ebrains.json
papers/match/ebrains-yfq9-mcp.yaml
papers/manifest.yaml
papers/datasets/moscato-2019.yaml
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-yfq9-mcp.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import re
s=json.dumps(d)
i=s.lower().find('yfq9')
print(s[i-3000:i+3000])
"
```

```
# Whether each paper EBRAINS:yfq9-mcp names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: yfq9-mcp
date: '2026-12-08'
papers:
- doi: 10.3389/fncel.2019.00084
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: >-
    The dataset holds only the optogenetics experiments (four mice, fastigial unit recordings with air puffs paired with
    cerebellar cortex light stimulation), one of the paper's experiments; the main TSS plasticity and pharmacology
    recordings from its 51 mice are not in it, so only the optogenetics findings can be tested.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print([k for k in s['properties']])"; head -30 claims/mapelli* claims/*2019.yaml 2>/dev/null | grep -n "^#" | head -40
```

```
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
   "unit": {
[... 123 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/moscato-2019.yaml",
 "content": "# Claims for Moscato, Montagna, De Propris, Tritto, Mapelli & D'Angelo (2019), Frontiers in\n# Cellular Neuroscience 13:84, \"Long-Lasting Response Changes in Deep Cerebellar Nuclei in vivo\n# Correlate With Low-Frequency Oscillations\", doi:10.3389/fncel.2019.00084, on EBRAINS dataset\n# yfq9-mcp (doi:10.25493/YFQ9-MCP).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the version of record as served by Europe PMC (PMC6414422, open access JATS XML\n# flattened to text), in paper/10.3389-fncel.2019.00084.txt, with its Methods, Results, the\n# legends of Figures 1 to 7 and the legend of Supplementary Figure S1 (the only supplementary\n# item; its image was not supplied, and no result rests on it beyond the ChR2 expression check).\n# No PDF was supplied. The equation of the Lorentzian function (Methods, Data Analysis and\n# Statistics, paragraph 3) is lost in the extracted text; only its parameter names remain (y0, A,\n# w, fc). The paper links no code: its analysis used custom MATLAB and Excel routines, SpikeTrain\n# (Neurasmus) for spike sorting, MATLAB xcorr for autocorrelation and OriginPro8 for fits. Its data\n# are stated as \"available on request to the corresponding author\".\n#\n# Data the paper used, as it reports them: single units recorded extracellularly from the\n# fastigial nucleus of urethane-anesthetized C57BL/6 mice of either sex (40.2 +/- 1.8 days old,\n# n = 51 units), with a 4 x 4 quartz-coated Pt/W electrode array (Eckhorn matrix, 100 um spacing,\n# depth 2109.1 +/- 65.5 um), digitized at 25 kHz, band-pass 300 to 5000 Hz (TDT RZ5D, OpenEx),\n# spike-sorted offline, only units with stable spike size (amplitude within +/- 20%) kept.\n# Stimuli were 30 ms air puffs (30 to 60 psi) on the ipsilateral upper lip, lower lip or whisker\n# pad. Protocol per unit, 5 min spontaneous activity, 20 min control puffs at 0.5 Hz, theta\n# sensory stimulation (TSS, 100 puffs at 4 Hz), then at least 40 min of puffs at 0.5 Hz. In 12\n# recordings (7 burst-first, 5 pause-first) TSS was not given and responses were followed for at\n# least 60 min (stability controls). Pharmacology, NBQX 100 uM and D-APV 250 uM injected into the\n# fastigial nucleus after 15 min of recording (4 burst-first units, and one pause-burst unit).\n# Optogenetics, pAAV-hSyn-hChR2-EYFP injected in vermis lobule VI of 13 mice, recorded 21 to 28\n# days later; 50 ms 473 nm light pulses at 0.5 Hz, 30 ms after each puff, through a fiber about\n# 250 um below the cerebellar surface (8 pause-first units for Figure 3B, 6 units for Figure 4F, 6\n# units with TSS during light for Figure 7). Five further injected mice gave acute slices for the\n# ChR2 check (Supplementary Figure S1). Measured variables, PSTHs of spike times around the puffs\n# (5 ms bins for peaks, 15 ms bins for pauses), peak latency, duration and amplitude, pause\n# latency, depth, duration and area, spontaneous firing rate, and the frequency and magnitude of\n# stimulus-induced oscillations from PSTH autocorrelation.\n#\n# The dataset, as its archive title and description give it (\"Optogenetic stimulation of the\n# cerebellar cortex in in vivo anesthetized mice\"), holds fastigial single-unit recordings with\n# air puffs paired with optogenetic activation of the molecular and Purkinje cell layers. It is\n# described as holding the optogenetics experiments only. Which of the claims below its files\n# support is the author's to find.\n#\n# Method details the paper leaves open, named in the criteria with the readings it allows: the\n# length of the pre-stimulus window for the 2 SD detection threshold; how peak amplitude and pause\n# depth are measured; the periods compared during optogenetics; the SD used for the TSS change\n# threshold; the PSTH segment and lag range given to xcorr and how frequency and magnitude are\n# read from it; the k-means settings; the points the Lorentzian is fitted to and what its F-test\n# compares; the form of the Lorentzian equation (lost in the text).\n#\n# Inconsistencies in the text, kept as printed: the pause-first category has 25 units (Results,\n# Bursts and Pauses, paragraph 4) and 24 (paragraph 5); low-frequency oscillation units are 15\n# burst-first and 19 pause-first (Results, Spontaneous Activity, paragraph 2) and 15 and 17\n# (Results, Correlation, paragraph 1); the pause-burst correlation is R2 = 0.89, p < 0.001 in the\n# text and R2 = 0.87, p = 0.001 in the Figure 2C legend; the Lorentzian F-tests are p < 0.01 and\n# p < 0.02 in the text and p = 0.01 and p = 0.02 in the Figure 6 legend; a linear R2 is printed as\n# -0.07.\nschema_version: 2\npaper: doi:10.3389/fncel.2019.00084\nclaims:\n- id: spontaneous-rate\n  statement: All fastigial units were spontaneously active, with a basal frequency of 8.19 +/- 0.99\n    Hz (range 2 to 27 Hz, n = 51).\n  source: Results, opening paragraph\n  quote: All units were spontaneously active and showed a basal frequency of 8.19 ± 0.99 Hz (range\n    2–27 Hz; n = 51)\n  expected:\n  - quantity: mean basal firing frequency over units\n    value: 8.19\n    tolerance: 0.99\n    unit: Hz\n  criterion: Basal frequency per unit is the mean firing rate during the 5 min of spontaneous\n    activity recorded before stimulation (Methods, Sensory Stimulation). Where that period is not\n    recorded, the rate in the pre-stimulus parts of the control air-puff trials is used, and this\n    is recorded as a deviation. Reproduced when the mean over the units the dataset holds is\n    within tolerance and all units fire spontaneously; the range is reported. The dataset may\n    hold only a subset of the 51 units; the result is then stated for that subset.\n- id: fig2a-response-categories\n  statement: Of 51 units, 26 began their response to tactile stimulation with a burst (burst-first)\n    and 25 with a pause (pause-first).\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraphs 1, 2 and 4; Figure 2A\n  quote: Over a total of 51 units, we identified 2 fundamental categories of patterns, with either\n    the burst or the pause as the initial response\n  expected:\n  - quantity: burst-first units\n    value: 26\n    tolerance: 2.6\n  - quantity: pause-first units\n    value: 25\n    tolerance: 2.5\n  criterion: PSTHs of the control period (air puffs at 0.5 Hz before any TSS, light or drug), 5 ms\n    bins for peaks and 15 ms bins for pauses; a burst is a post-stimulus bin above, and a pause a\n    bin below, the basal frequency by twice the SD of the pre-stimulus bins, with no minimum\n    number of bins (Methods, Data Analysis and Statistics, paragraph 1). The category is the\n    earlier of the first burst and the first pause. The pre-stimulus window is not given; the\n    readings are (a) the pre-stimulus part of the PSTH as plotted in Figure 1C, about 1 s, and (b)\n    the whole 2 s inter-stimulus interval before the puff. For the units the dataset holds, the\n    count of each category is reported; the claim's numbers can be matched only if all 51 units\n    are present.\n- id: fig2b-burst-latencies\n  statement: Among burst-first units, 18 had a single PSTH peak at 14.27 +/- 4.07 ms (duration 11.80\n    +/- 2.51 ms) and 8 had two peaks at 9.87 +/- 1.99 and 33 +/- 3.7 ms (durations 8.12 +/- 1.31 and\n    15 +/- 3.27 ms); k-means on latency and duration separates early and late peaks.\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraph 2; Figure 2B\n  quote: some units ( n = 18) showed a single PSTH peak with latency of 14.27 ± 4.07 ms (duration\n    11.80 ± 2.51 ms), while others ( n = 8) showed two PSTH peaks with latencies of 9.87 ± 1.99 and\n    33 ± 3.7 ms (duration of 8.12 ± 1.31 and 15 ± 3.27 ms)\n  depends_on:\n  - fig2a-response-categories\n  expected:\n  - quantity: single-peak latency\n    value: 14.27\n    tolerance: 4.07\n    unit: ms\n  - quantity: single-peak duration\n    value: 11.8\n    tolerance: 2.51\n    unit: ms\n  - quantity: double-peak first latency\n    value: 9.87\n    tolerance: 1.99\n    unit: ms\n  - quantity: double-peak second latency\n    value: 33\n    tolerance: 3.7\n    unit: ms\n  - quantity: number of single-peak units\n    value: 18\n    tolerance: 1.8\n  - quantity: number of double-peak units\n    value: 8\n    tolerance: 0.8\n  criterion: Peaks detected in 5 ms bin PSTHs as in fig2a-response-categories (same two readings of\n    the pre-stimulus window); latency is the time from the puff to the first bin over threshold and\n    duration the time the PSTH stays over threshold. Neither definition is stated in the paper;\n    the alternative of latency to the peak bin is shown as a variant. Early and late peaks are\n    separated by k-means (k = 2) on latency and duration (Figure 2B legend); initialization and\n    scaling are not given, so standard k-means with z-scored features and several random starts\n    is used, a choice that should not change two well separated groups. Reproduced when the\n    means are within tolerance over the burst-first units the dataset holds.\n- id: fig3a-blockers-abolish-burst\n  statement: Injection of NBQX and D-APV into the fastigial nucleus abolished the initial burst in 4\n    of 4 burst-first units (peak change -95.9 +/- 12.8%, p = 0.026), while pauses were not\n    significantly altered (pause depth change -16.2 +/- 10.2%, p = 0.14).\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraph 3; Figure 3A\n  quote: In 4 (out of 4) neurons that initiated the response with a burst, the burst was abolished\n    (peak change -95.9 ± 12.8%, n = 4; paired Student’s t -test; p = 0.026), while pauses remained\n    unaltered (pause depth change -16.2 ± 10.2%; n = 4, paired Student’s t -test; p = 0.14\n  statistics:\n  - about: peak amplitude, before against after blockers\n    test: paired Student's t-test\n    p: 0.026\n    n: 4 units\n  - about: pause depth, before against after blockers\n    test: paired Student's t-test\n    p: 0.14\n    n: 4 units\n  expected:\n  - quantity: peak change after blockers\n    value: -95.9\n    tolerance: 12.8\n    unit: percent\n  - quantity: pause depth change after blockers\n    value: -16.2\n    tolerance: 10.2\n    unit: percent\n  criterion: Per unit, peak amplitude (5 ms bins) and pause depth (15 ms bins) in the PSTH before\n    the injection against after it; the paper does not say which minutes are compared, so the\n    readings are (a) the 15 min before injection against the whole period after it and (b) the 15\n    min before against the last 15 min recorded. Peak amplitude is read as (a) the highest bin\n    minus basal frequency or (b) the highest bin; pause depth as (a) basal frequency minus the\n    lowest bin or (b) the mean drop below basal over the pause bins, as a percentage of basal.\n    The burst part is reproduced when the paired t-test gives p < 0.05 with a mean change within\n    tolerance under one reading; the pause part, a claim of absence, is reproduced when the paired\n    t-test gives p >= 0.05. Size of the pause change reported either way.\n- id: pause-first-latency\n  statement: In pause-first units the pause began at 28.8 +/- 5.2 ms (duration 25.0 +/- 3.8 ms), a\n    delay compatible with transmission through the cerebellar cortex to Purkinje cells.\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraph 4\n  quote: When the pause initiated the response (“pause-first” category, n = 25), it occurred with a\n    latency of 28.8 ± 5.2 ms (duration 25.0 ± 3.8 ms)\n  depends_on:\n  - fig2a-response-categories\n  expected:\n  - quantity: initial pause latency\n    value: 28.8\n    tolerance: 5.2\n    unit: ms\n  - quantity: initial pause duration\n    value: 25.0\n    tolerance: 3.8\n    unit: ms\n  criterion: Pauses detected in 15 ms bin PSTHs as in fig2a-response-categories (same readings);\n    latency to the first bin below threshold and duration while below threshold, as for bursts.\n    Reproduced when both means over the pause-first units the dataset holds are within tolerance.\n- id: fig3b-opto-modifies-pause\n  statement: Optogenetic stimulation of the molecular layer 30 ms after the puff changed the pause\n    of pause-first units beyond three SDs of time-matched controls in 6 of 8 units (increased in 3,\n    decreased in 3, no effect in 2), while the initial peak amplitude was not affected.\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraph 4; Figure 3B\n  quote: In six of these recordings optogenetic stimulation caused a change in pause depth and\n    duration exceeding three times the standard deviation of time-matched controls ... the pause\n    in three cases increased and in three cases decreased ... In the remaining 2 units, no evident\n    effect of optogenetics was observed\n  expected:\n  - quantity: units with a pause change beyond 3 SD\n    value: 6\n    tolerance: 0.6\n  - quantity: units tested\n    value: 8\n    tolerance: 0\n  criterion: Per unit, the percent change of the pause area (pause depth times duration, Figure 3B\n    legend) and of the peak amplitude during light-paired air puffs against the air-puff-only\n    control (Figure 3B legend), in 15 ms and 5 ms bin PSTHs. The paper compares each change with\n    the stability controls at the same experimental times (Methods, Data Analysis and Statistics,\n    paragraph 1), a change being significant beyond three times their SD. The periods are not\n    given; the readings are (a) the whole light-paired block against the whole preceding control\n    block and (b) the 15 min before light onset against the first 15 min with light, the windows\n    the paper uses for TSS. Pause depth and peak amplitude are read as in\n    fig3a-blockers-abolish-burst. Reproduced when at least 5 of the units show a pause change\n    beyond the threshold, in both directions, and no unit shows a peak change beyond it. If the\n    stability controls are not in the dataset, the paper's threshold cannot be formed; the\n    per-unit percent changes, their signs and their size against the 4.7 +/- 11.7% (bursts) and\n    5.6 +/- 10.0% (pauses) changes of the stability controls (Results, Stability Controls) are\n    reported, and the claim is at most partially reproduced, resting on those reported numbers.\n- id: burst-pause-delayed-pause\n  statement: In 21 of 26 burst-first units the burst was followed by a pause, which came later\n    (58.17 +/- 5.52 ms) than an initial pause (p = 0.00039).\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraphs 5 and 6\n  quote: In burst-pause responses, the pause was significantly delayed (58.17 ± 5.52 ms, n = 21,\n    unpaired Student’s t -test; p = 0.00039) compared to that measured when it initiated the\n    response\n  statistics:\n  - about: pause latency, burst-pause against pause-first units\n    test: unpaired Student's t-test\n    p: 0.00039\n    n: 21 burst-pause and 25 pause-first units\n  depends_on:\n  - fig2a-response-categories\n  - pause-first-latency\n  expected:\n  - quantity: pause latency in burst-pause responses\n    value: 58.17\n    tolerance: 5.52\n    unit: ms\n  - quantity: burst-first units with a following pause\n    value: 21\n    tolerance: 2.1\n  criterion: Pauses after the initial burst detected in 15 ms bin PSTHs as in\n    fig2a-response-categories; latency from the puff to the first bin below threshold. Reproduced\n    when the mean is within tolerance and an unpaired t-test against initial pause latencies gives\n    p < 0.05 with the burst-pause latency longer.\n- id: fig2c-pause-burst-rebound\n  statement: In 8 pause-first units the pause was followed by a burst at 90.61 +/- 20.63 ms\n    (duration 12.14 +/- 3.54 ms), later than initial bursts (p = 0.01), and its amplitude correlated\n    positively with the depth of the preceding pause (R2 = 0.89, p < 0.001, n = 8).\n  source: Results, Bursts and Pauses in DCN Unit Responses, paragraphs 5 and 7; Figure 2C\n  quote: In pause-burst responses, the bursts followed with a latency of 90.61 ± 20.63 ms (duration\n    12.14 ± 3.54 ms, unpaired Student’s t -test; p = 0.01) ... A positive correlation was found\n    between pause depth and the subsequent peak amplitude [ R 2 = 0.89, Fisher’s F -test p (F) <\n    0.001, n = 8]\n  statistics:\n  - about: rebound burst latency against initial burst latency\n    test: unpaired Student's t-test\n    p: 0.01\n  - about: linear fit of rebound peak amplitude on pause depth (text)\n    test: Fisher's F-test\n    statistic: R2 = 0.89\n    p: 0.001\n    p_relation: \"<\"\n    n: 8 units\n  - about: the same fit (Figure 2C legend)\n    test: Fisher's F-test\n    statistic: R2 = 0.87\n    p: 0.001\n    n: 8 units\n  depends_on:\n  - pause-first-latency\n  expected:\n  - quantity: rebound burst latency\n    value: 90.61\n    tolerance: 20.63\n    unit: ms\n  - quantity: R2 of rebound amplitude on pause depth\n    value: 0.89\n    tolerance: 0.089\n  criterion: Bursts after the initial pause detected as in fig2a-response-categories; rebound\n    amplitude and pause depth read as in fig3a-blockers-abolish-burst. A linear fit of amplitude\n    on depth with the F-test of the regression (Methods, Data Analysis and Statistics, paragraph\n    2). Reproduced when the latency mean is within tolerance, latency is longer than that of\n    initial bursts by an unpaired t-test at p < 0.05, and the fit is positive with p < 0.05 and R2\n    within tolerance of 0.89 or 0.87.\n- id: fig4c-two-oscillation-clusters\n  statement: Stimulus-induced PSTH oscillations, measured by autocorrelation, show a negative\n    relation of magnitude to frequency, and k-means separates two clusters (p = 0.00175), the\n    low-frequency one averaging 12.7 +/- 1.0 Hz (n = 34).\n  source: Results, Spontaneous Activity and Stimulus-Induced Oscillations in DCN Units, paragraph 1;\n    Figure 4A to 4C\n  quote: The frequency/magnitude plot revealed a negative trend, with slower oscillations showing\n    larger magnitude and vice versa ( Figure 4C ). K-means analysis identified two significantly\n    different clusters of points (unpaired Student’s t -test; p = 0.00175), one at higher and the\n    other at lower frequency. Low-frequency oscillations averaged 12.7 ± 1.0 Hz, n = 34\n  statistics:\n  - about: the two k-means clusters\n    test: unpaired Student's t-test\n    p: 0.00175\n  expected:\n  - quantity: mean frequency of the low-frequency cluster\n    value: 12.7\n    tolerance: 1.0\n    unit: Hz\n  - quantity: units in the low-frequency cluster\n    value: 34\n    tolerance: 3.4\n  criterion: Per unit, the autocorrelation of the control PSTH by xcorr, normalized to 1 at zero\n    lag, giving oscillation frequency and magnitude (Methods, Data Analysis and Statistics,\n    paragraph 2); Figure 4B shows 3.15 Hz and magnitude 0.16 for one unit. Not given, and named as\n    readings, (a) the PSTH segment, the post-stimulus part after the initial response or the whole\n    PSTH, (b) the bin width, 5 or 15 ms, (c) frequency as the inverse lag of the first side peak,\n    and magnitude as that peak's height. K-means with k = 2 on frequency and magnitude, standard\n    settings with several starts. Reproduced when, under one reading, the relation of magnitude to\n    frequency is negative, the clusters differ by an unpaired t-test at p < 0.05, and the\n    low-frequency cluster mean is within tolerance over the units the dataset holds.\n- id: fig4de-oscillation-not-spontaneous\n  statement: In the 34 low-frequency oscillation units, neither the frequency (R2 = 0.03, p = 0.89)\n    nor the magnitude (R2 = 0.25, p < 0.08) of stimulus-induced oscillations correlated\n    significantly with spontaneous firing frequency, so the oscillations are not explained by\n    phase reset.\n  source: Results, Spontaneous Activity and Stimulus-Induced Oscillations in DCN Units, paragraph 2;\n    Figure 4D and 4E\n  quote: No significant correlation was found either for frequency [ R 2 = 0.03, Fisher’s F -test p\n    (F) = 0.89, n = 34] or magnitude [ R 2 = 0.25, Fisher’s F -test p (F) < 0.08, n = 34]\n  statistics:\n  - about: oscillation frequency on spontaneous frequency\n    test: Fisher's F-test\n    statistic: R2 = 0.03\n    p: 0.89\n    n: 34 units\n  - about: oscillation magnitude on spontaneous frequency\n    test: Fisher's F-test\n    statistic: R2 = 0.25\n    p: 0.08\n    p_relation: \"<\"\n    n: 34 units\n  depends_on:\n  - spontaneous-rate\n  - fig4c-two-oscillation-clusters\n  criterion: A claim of absence, judged on the paper's test, a linear fit with Fisher's F-test at\n    p < 0.05 over the low-frequency cluster units, for frequency and for magnitude against\n    spontaneous frequency. Reproduced when neither fit reaches p < 0.05, not reproduced when\n    either does; R2 and slope reported either way.\n- id: fig4ce-burst-first-pause-first-classes\n  statement: Among low-frequency oscillation units (15 burst-first, 19 pause-first), burst-first\n    units had a higher oscillation magnitude (0.11 against 0.08, p = 0.037) and a lower\n    spontaneous frequency (6.2 against 10.0 Hz, p = 0.01) than pause-first units.\n  source: Results, Spontaneous Activity and Stimulus-Induced Oscillations in DCN Units, paragraph 2;\n    Figure 4C to 4E\n  quote: the burst-first units showed a significantly higher magnitude (0.11 ± 0.01 vs. 0.08 ± 0.01;\n    unpaired Student’s t -test; p = 0.037) and lower spontaneous frequency (6.2 ± 0.8 vs. 10.0 ±\n    1.1 Hz, unpaired Student’s t -test; p = 0.01) than the pause-first units\n  statistics:\n  - about: oscillation magnitude, burst-first against pause-first\n    test: unpaired Student's t-test\n    p: 0.037\n    n: 15 burst-first and 19 pause-first units\n  - about: spontaneous frequency, burst-first against pause-first\n    test: unpaired Student's t-test\n    p: 0.01\n    n: 15 burst-first and 19 pause-first units\n  depends_on:\n  - fig2a-response-categories\n  - fig4c-two-oscillation-clusters\n  expected:\n  - quantity: magnitude, burst-first\n    value: 0.11\n    tolerance: 0.01\n  - quantity: magnitude, pause-first\n    value: 0.08\n    tolerance: 0.01\n  - quantity: spontaneous frequency, burst-first\n    value: 6.2\n    tolerance: 0.8\n    unit: Hz\n  - quantity: spontaneous frequency, pause-first\n    value: 10.0\n    tolerance: 1.1\n    unit: Hz\n  criterion: Measures as in spontaneous-rate and fig4c-two-oscillation-clusters, over the\n    low-frequency cluster split by category. Reproduced when both unpaired t-tests give p < 0.05\n    in the stated directions and the four means are within tolerance.\n- id: blockers-no-oscillation-change\n  statement: NBQX and D-APV did not change stimulus-induced oscillation frequency (absolute change\n    5.1 +/- 0.6%, against 5.1 +/- 0.5% in stability controls, p = 0.99).\n  source: Results, Spontaneous Activity and Stimulus-Induced Oscillations in DCN Units, paragraph 3\n  quote: The injection of AMPA and NMDA receptor antagonists in the fastigial nucleus did not modify\n    the stimulus induced oscillation frequency of the units (average absolute variation from\n    control of 5.1 ± 0.6%, not different from that of stability controls of 5.1 ± 0.5%, n = 4 and n\n    = 10 respectively; unpaired Student’s t -test; p = 0.99)\n  statistics:\n  - test: unpaired Student's t-test\n    p: 0.99\n    n: 4 blocker units and 10 stability controls\n  depends_on:\n  - fig4c-two-oscillation-clusters\n  criterion: A claim of absence, judged on the paper's test, an unpaired t-test at p < 0.05 of the\n    absolute percent change in oscillation frequency of the blocker units against that of the\n    stability controls at the same experimental times. Frequency as in\n    fig4c-two-oscillation-clusters; periods as in fig3a-blockers-abolish-burst. Reproduced when\n    p >= 0.05, not reproduced when p < 0.05; both means reported.\n- id: fig4f-opto-changes-oscillation\n  statement: Optogenetic stimulation of the molecular layer changed the stimulus-induced\n    oscillation frequency beyond three SDs of time-matched controls, increasing it in two units and\n    decreasing it in four.\n  source: Results, Spontaneous Activity and Stimulus-Induced Oscillations in DCN Units, paragraph 3;\n    Figure 4F\n  quote: optogenetic stimulation of the molecular layer caused a change in the stimulus induced\n    oscillation frequency of the recorded units exceeding three times the standard deviation of\n    time-matched controls ... the induced-oscillation frequency in two cases increased and in four\n    cases decreased\n  depends_on:\n  - fig4c-two-oscillation-clusters\n  expected:\n  - quantity: units with increased oscillation frequency\n    value: 2\n    tolerance: 0\n  - quantity: units with decreased oscillation frequency\n    value: 4\n    tolerance: 0\n  criterion: Per optogenetics unit, the percent change in oscillation frequency (as in\n    fig4c-two-oscillation-clusters, same readings) during light-paired puffs against the\n    air-puff-only control, with the two readings of the periods named in\n    fig3b-opto-modifies-pause. Significance against three SDs of the stability controls at the\n    same times (Methods, Data Analysis and Statistics, paragraphs 1 and 2). Tolerance 0 on the\n    counts, as they are small integers. Reproduced when every unit changes beyond the threshold,\n    two up and four down. If the stability controls are not in the dataset, the changes and\n    their signs are reported against the 5.1 +/- 0.5% change of the stability controls in\n    blockers-no-oscillation-change, and the claim is at most partially reproduced, resting on that\n    reported number.\n- id: fig5a-tss-burst-changes\n  statement: TSS induced long-lasting changes in the initial burst of 12 of 13 burst-first units,\n    potentiation (SR-P, 45.27 +/- 10.73%, n = 4, p = 0.01) in four and suppression (SR-S, -27.16 +/-\n    5.34%, p = 0.01) in eight.\n  source: Results, TSS-Induced Changes in Initial Bursts; Figure 5A\n  quote: A significant SR-P of the first PSTH peak was observed in four units (45.27 ± 10.73%, n = 4,\n    paired Student’s t -test; p = 0.01; Figure 5A ), while a significant SR-S was observed in\n    another 8 units (-27.16 ± 5.34%, paired Student’s t -test; p = 0.01). Only in 1 out of these\n    13 units, no significant changes were observed\n  statistics:\n  - about: SR-P units, peak before against after TSS\n    test: paired Student's t-test\n    p: 0.01\n    n: 4 units\n  - about: SR-S units, peak before against after TSS\n    test: paired Student's t-test\n    p: 0.01\n    n: 8 units\n  depends_on:\n  - fig2a-response-categories\n  expected:\n  - quantity: SR-P of the first peak\n    value: 45.27\n    tolerance: 10.73\n    unit: percent\n  - quantity: SR-S of the first peak\n    value: -27.16\n    tolerance: 5.34\n    unit: percent\n  - quantity: units with SR-P\n    value: 4\n    tolerance: 0\n  - quantity: units with SR-S\n    value: 8\n    tolerance: 0.8\n  criterion: Per unit, the first PSTH peak amplitude (5 ms bins, readings of\n    fig3a-blockers-abolish-burst) in the first 15 min after TSS against the last 15 min before it;\n    a change beyond twice the SD of the pre-TSS response is SR-P when positive and SR-S when\n    negative (Methods, Data Analysis and Statistics, paragraph 3). The SD is of the pre-TSS\n    response over (a) 1 min PSTHs in the 15 min window or (b) single trials; the paper does not\n    say which. Group means of the percent change, and paired t-tests of pre against post values in\n    each group. Reproduced when, under one reading, the counts and means are within tolerance and\n    both t-tests give p < 0.05; partially reproduced when the directions and tests hold but the\n    counts do not.\n- id: fig5b-tss-pause-changes\n  statement: TSS induced long-lasting changes in the initial pause of 11 of 13 pause-first units,\n    potentiation (48.43 +/- 14.77%, n = 4, p = 0.004) in four and suppression of pause depth (-27.19\n    +/- 7.65%, n = 7, p = 0.007) in seven.\n  source: Results, TSS-Induced Changes in Initial Pauses; Figure 5B\n  quote: A significant SR-P of the pause was observed in 4 units (48.43 ± 14.77%, n = 4, paired\n    Student’s t -test; p = 0.004), while a significant SR-S of the pause depth was observed in\n    another 7 units (-27.19 ± 7.65%, n = 7, paired Student’s t -test; p = 0.007; Figure 5B ). In 2\n    units, no pause depth changes were found\n  statistics:\n  - about: SR-P units, pause before against after TSS\n    test: paired Student's t-test\n    p: 0.004\n    n: 4 units\n  - about: SR-S units, pause depth before against after TSS\n    test: paired Student's t-test\n    p: 0.007\n    n: 7 units\n  depends_on:\n  - fig2a-response-categories\n  expected:\n  - quantity: SR-P of the initial pause\n    value: 48.43\n    tolerance: 14.77\n    unit: percent\n  - quantity: SR-S of the initial pause\n    value: -27.19\n    tolerance: 7.65\n    unit: percent\n  - quantity: units with SR-P\n    value: 4\n    tolerance: 0\n  - quantity: units with SR-S\n    value: 7\n    tolerance: 0.7\n  criterion: As fig5a-tss-burst-changes, on pause depth in 15 ms bin PSTHs (readings of pause\n    depth in fig3a-blockers-abolish-burst, readings of the SD in fig5a-tss-burst-changes).\n- id: stability-controls\n  statement: Without TSS, bursts (4.7 +/- 11.7% change, n = 7, p = 0.9) and pauses (5.6 +/- 10.0%,\n    n = 5, p = 0.1) stayed stable for the duration of the TSS experiments.\n  source: Results, Stability Controls\n  quote: 'In these units, the bursts and pauses remained stable for a duration similar to that of\n    experiments in which the TSS was delivered (bursts: 4.7 ± 11.7% change, paired Student’s t\n    -test, n = 7, p = 0.9; pauses: 5.6 ± 10.0% change, n = 5, paired Student’s t -test; p = 0.1)'\n  statistics:\n  - about: burst amplitude, stability controls\n    test: paired Student's t-test\n    p: 0.9\n    n: 7 units\n  - about: pause depth, stability controls\n    test: paired Student's t-test\n    p: 0.1\n    n: 5 units\n  criterion: A claim of absence, judged on the paper's test, a paired t-test at p < 0.05 of peak\n    amplitude (or pause depth) in the 15 min windows at the times matching the pre-TSS and post-TSS\n    windows of the TSS experiments, that is minutes 5 to 20 and 20 to 35 of the control puffs.\n    Those times are an inference from the 20 min control period (Methods, Sensory Stimulation)\n    and are a deviation. Reproduced when neither test reaches p < 0.05; the changes are reported\n    either way.\n- id: fig5c-time-course\n  statement: SR-P and SR-S of peaks and pauses, significant in the first 15 min after TSS, returned\n    to baseline within 30 min.\n  source: Results, Average Time Course; Figure 5C\n  quote: The SR-P and SR-S of peaks and pauses reported above, which were statistically significant\n    for the first 15 min after TSS, returned back to baseline within 30 min\n  depends_on:\n  - fig5a-tss-burst-changes\n  - fig5b-tss-pause-changes\n  criterion: Per group (SR-P and SR-S, peaks and pauses), the mean percent change of the response\n    in successive time bins after TSS, normalized to the pre-TSS control. The bin width is not\n    given; 1 min and 5 min bins are both shown, a plotting choice. Reproduced when every group's\n    mean in the 15 to 30 min after TSS lies within the range of the stability controls at the same\n    times (mean +/- 2 SD), and differs from it in the first 15 min; the paper gives no test for\n    the return, so this rule is fixed here and is a deviation.\n- id: linear-change-frequency\n  statement: TSS-induced changes were weakly correlated with stimulus-induced oscillation frequency,\n    larger at lower frequencies, in the 8 burst-first and 10 pause-first control TSS units.\n  source: Results, Correlation Between Long-Lasting Changes and Stimulus-Induced Oscillations,\n    paragraph 1\n  quote: 'The changes were weakly correlated to frequency, with larger changes occurring at lower\n    frequencies [linear correlation: R 2 = -0.07 and p (F) < 0.05 for burst-first units; R 2 = 0.32\n    p (F) < 0.03 for pause-first units]'\n  statistics:\n  - about: burst-first units\n    test: Fisher's F-test, linear correlation\n    statistic: R2 = -0.07\n    p: 0.05\n    p_relation: \"<\"\n    n: 8 units\n  - about: pause-first units\n    test: Fisher's F-test, linear correlation\n    statistic: R2 = 0.32\n    p: 0.03\n    p_relation: \"<\"\n    n: 10 units\n  depends_on:\n  - fig4c-two-oscillation-clusters\n  - fig5a-tss-burst-changes\n  - fig5b-tss-pause-changes\n  criterion: Linear fit of the percent change after TSS on oscillation frequency, with the F-test\n    of the regression, in the burst-first and the pause-first control TSS units. Reproduced when\n    both fits give p < 0.05 with larger absolute changes at lower frequencies. The printed R2 of\n    -0.07 cannot be a squared correlation; it is read as a signed or adjusted value and not\n    matched.\n- id: fig6a-lorentzian-burst-first\n  statement: A Lorentzian fit of peak changes after TSS against oscillation frequency in burst-first\n    units peaks at 9.2 Hz with 53% SR-P and settles to -17.2% SR-S at lower and higher frequencies\n    (R2 = 0.83, p < 0.01).\n  source: Results, Correlation Between Long-Lasting Changes and Stimulus-Induced Oscillations,\n    paragraph 1; Figure 6A\n  quote: By using a Lorentzian distribution, peak changes in the burst-first units ( Figure 6A )\n    peaked at 9.2 Hz with 53% SR-P and settled down to -17.2% SR-S at lower and higher frequencies [\n    R 2 = 0.83; Fisher’s F -test p (F) < 0.01]\n  statistics:\n  - about: Lorentzian fit (text)\n    test: Fisher's F-test\n    statistic: R2 = 0.83\n    p: 0.01\n    p_relation: \"<\"\n  - about: Lorentzian fit (Figure 6A legend)\n    test: Fisher's F-test\n    statistic: R2 = 0.83\n    p: 0.01\n  depends_on:\n  - linear-change-frequency\n  expected:\n  - quantity: resonance frequency fc\n    value: 9.2\n    tolerance: 0.92\n    unit: Hz\n  - quantity: change at the peak\n    value: 53\n    tolerance: 5.3\n    unit: percent\n  - quantity: baseline y0\n    value: -17.2\n    tolerance: 1.72\n    unit: percent\n  - quantity: R2\n    value: 0.83\n    tolerance: 0.083\n  criterion: Least-squares fit of a Lorentzian with baseline y0, amplitude A, width w and centre fc\n    (Methods, Data Analysis and Statistics, paragraph 3) to percent change against oscillation\n    frequency. The equation is lost in the text; the parameter names are those of OriginPro's Lorentz\n    function, y = y0 + (2A/pi) w / (4 (x - fc)^2 + w^2), which is used. Any other parameterization\n    of the same curve gives the same fit, so this choice cannot change the outcome. The points\n    fitted are not fixed by the text; the readings are (a) the 8 low-frequency burst-first units\n    only and (b) those units plus the mean (+/- SEM) point of the high-frequency oscillation units\n    that the Figure 6A legend shows. The F-test is read as (a) the Lorentzian against a constant\n    and (b) the Lorentzian against the linear fit (the text says it fitted better than linear).\n    Reproduced when, under one reading, fc, the peak change (y0 plus the curve's height) and y0 are\n    within tolerance and the F-test gives p < 0.05.\n- id: fig6b-lorentzian-pause-first\n  statement: A Lorentzian fit of pause changes after TSS against oscillation frequency in\n    pause-first units peaks at 5.5 Hz with -42% SR-S and settles to 26.2% SR-P at higher\n    frequencies (R2 = 0.78, p < 0.02), opposite to burst-first units.\n  source: Results, Correlation Between Long-Lasting Changes and Stimulus-Induced Oscillations,\n    paragraph 1; Figure 6B\n  quote: Pause changes in the pause-first units ( Figure 6B ) peaked at 5.5 Hz with -42% SR-S and\n    settled to 26.2% SR-P at higher frequencies [ R 2 = 0.78; Fisher’s F -test p (F) < 0.02]\n  statistics:\n  - about: Lorentzian fit (text)\n    test: Fisher's F-test\n    statistic: R2 = 0.78\n    p: 0.02\n    p_relation: \"<\"\n  - about: Lorentzian fit (Figure 6B legend)\n    test: Fisher's F-test\n    statistic: R2 = 0.78\n    p: 0.02\n  depends_on:\n  - linear-change-frequency\n  expected:\n  - quantity: resonance frequency fc\n    value: 5.5\n    tolerance: 0.55\n    unit: Hz\n  - quantity: change at the peak\n    value: -42\n    tolerance: 4.2\n    unit: percent\n  - quantity: baseline y0\n    value: 26.2\n    tolerance: 2.62\n    unit: percent\n  - quantity: R2\n    value: 0.78\n    tolerance: 0.078\n  criterion: As fig6a-lorentzian-burst-first, on the 10 pause-first control TSS units (with the\n    same readings for the points fitted and the F-test).\n- id: fig7-opto-shifts-tss-changes\n  statement: When optogenetic stimulation of the molecular layer accompanied TSS, the long-lasting\n    changes fell outside the 95% confidence band of the control Lorentzian fits, at a distance of\n    45.1 +/- 7.0% (n = 6) against 9.1 +/- 2.1% for control data (n = 20).\n  source: Results, Correlation Between Long-Lasting Changes and Stimulus-Induced Oscillations,\n    paragraph 2; Figure 7A to 7C\n  quote: Optogenetic stimulation of the molecular layer during TSS altered the long-lasting changes\n    compared to those expected from controls, in such a way that these always fell beyond the\n    confidence limits predicted from control data ... was 45.1 ± 7.0% ( n = 6, unpaired Student’s\n    t -test; p = 0.03; significantly different from the distance from the same curve calculated\n    from control data: 9.1 ± 2.1, n = 20, unpaired Student’s t -test; p = 0.0028\n  statistics:\n  - about: distance of optogenetics points from the control curves (first p printed)\n    test: unpaired Student's t-test\n    p: 0.03\n    n: 6 units\n  - about: optogenetics distance against control distance\n    test: unpaired Student's t-test\n    p: 0.0028\n    n: 6 optogenetics and 20 control points\n  depends_on:\n  - fig6a-lorentzian-burst-first\n  - fig6b-lorentzian-pause-first\n  - fig4f-opto-changes-oscillation\n  expected:\n  - quantity: distance of optogenetics units from the control curve\n    value: 45.1\n    tolerance: 7.0\n    unit: percent\n  - quantity: distance of control points from the control curve\n    value: 9.1\n    tolerance: 2.1\n    unit: percent\n  criterion: Per optogenetics unit with TSS, the percent change after TSS (as in\n    fig5a-tss-burst-changes or fig5b-tss-pause-changes by category), and the oscillation frequency\n    during light (as in fig4c-two-oscillation-clusters); its distance is the absolute vertical\n    difference from the control Lorentzian of its category at that frequency (Results,\n    paragraph 2). The control distance is that of the control points from the same curves; n = 20\n    matches 8 + 10 units plus the two high-frequency mean points, which supports reading (b) of\n    the points fitted in fig6a-lorentzian-burst-first. The 95% confidence band is that of the fit.\n    Reproduced when every optogenetics unit with an effect lies outside the band, the mean\n    distance is within tolerance, and an unpaired t-test against the control distances gives p <\n    0.05. The control curves need the control TSS units; if the dataset lacks them, the curve\n    parameters the paper prints do not include w, so the curve cannot be rebuilt from the paper,\n    and the claim cannot be tested.\n- id: figs1-chr2-expression\n  statement: ChR2 was expressed mostly in the molecular and Purkinje cell layers, and illuminated\n    Purkinje cells in acute slices increased their firing.\n  source: Methods, ChR2 Expression in Acute Cerebellar Slices; Supplementary Figure S1\n  quote: When illuminated, the PCs increased firing activity as expected from effective ChR2\n    expression causing membrane depolarization\n  criterion: Shown by a confocal image and a single slice trace, with no measure given. Reproduced\n    when slice recordings show a higher PC firing rate during light than before it in the\n    recordings available, compared as rates in equal windows before and during light; this\n    comparison is fixed here and is a deviation.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/moscato-2019.yaml paper/10.3389-fncel.2019.00084.txt; grep -nP "—|\brather\b" claims/moscato-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/moscato-2019.yaml",
 "old_string": "    from control data: 9.1 ± 2.1,",
 "new_string": "    from control data ... 9.1 ± 2.1,"
}
```

```
The file claims/moscato-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/moscato-2019.yaml paper/10.3389-fncel.2019.00084.txt; echo EXIT $?; grep -nP "—|\brather\b" claims/moscato-2019.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/moscato-2019.yaml'));c=d['claims']
print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/moscato-2019.yaml",
 "old_string": "  quote: All units were spontaneously active and showed a basal frequency of 8.19 ± 0.99 Hz (range\n    2–27 Hz; n = 51)",
 "new_string": "  quote: All units were spontaneously active and showed a basal frequency of 8.19 ± 0.99 Hz ...\n    2–27 Hz; n = 51)"
}
```

```
The file claims/moscato-2019.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/moscato-2019.yaml paper/10.3389-fncel.2019.00084.txt; echo EXIT $?
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
git status --short
```

```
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
?? claims/moscato-2019.yaml
?? scripts
```

**Agent**

I've written `claims/moscato-2019.yaml` with 22 claims, and the quote checker passes on it (22 quotes, 26 statistical values, 0 problems). Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC6414422, open-access XML flattened to text), with the Methods, Results and all figure legends. The only supplementary item is Figure S1 (ChR2 expression); its legend is in the text, its image was not supplied, and no result depends on it. There was no PDF. The paper links no code and says its data are "available on request".

**Claims.** All 22 have quotes and criteria, 14 carry statistics, and none is `inferred`. They cover:
- spontaneous firing rate
- the split into burst-first and pause-first units
- burst and pause latencies, and the delayed pause after a burst
- the pause-then-burst rebound
- the blocker effects on bursts, pauses and oscillation frequency
- the optogenetic effects on the pause and on oscillation frequency
- the two oscillation clusters, and how burst-first and pause-first units differ within them
- the lack of correlation between oscillations and spontaneous firing
- the changes after theta stimulation in bursts and pauses, the stability controls and the time course
- the linear and Lorentzian fits of change against oscillation frequency
- the optogenetics points falling outside the control fits (Fig. 7)
- the slice check in Figure S1

The dataset's description says it holds only the optogenetics recordings, so most claims probably can't be tested on it. They are kept because the protocol asks for all the main findings.

**Details left open, with the readings named:**
- **Pre-stimulus window for the 2 SD detection threshold:** about 1 s (as plotted in Fig. 1C), or the whole 2 s interval between puffs.
- **Peak amplitude:** the highest bin minus basal rate, or the highest bin alone.
- **Pause depth:** basal rate minus the lowest bin, or the mean drop below basal across the pause bins.
- **Latency and duration:** to the first bin over threshold, with the latency to the peak bin as a variant.
- **Periods compared for blockers and optogenetics:** the whole blocks, or 15 min windows (as the paper uses for theta stimulation).
- **SD used for the theta-stimulation change threshold:** across 1-min PSTHs, or across single trials.
- **Autocorrelation:** which part of the PSTH, 5 or 15 ms bins, and frequency as the inverse lag of the first side peak with magnitude as its height.
- **k-means settings:** none given; standard settings are used and marked as a standard choice.
- **Points the Lorentzian is fitted to:** the low-frequency units only, or those plus the high-frequency mean points. The control n = 20 in Fig. 7 supports the second.
- **What the fit's F-test compares:** against a constant, or against the linear fit.
- **Rules fixed by me, recorded as deviations:** the stability-control windows, the test for "returned to baseline within 30 min", and the Figure S1 rate comparison.

**Missing from the paper:**
- **The Lorentzian equation** is lost in the extracted text; only its parameter names (y0, A, w, fc) survive. I used OriginPro's Lorentz form, which those names match. Any parameterization of the same curve gives the same fit, so this shouldn't change outcomes.
- **The fit width w** is never printed, so the control curves can't be rebuilt from the paper. The Fig. 7 claim needs the control units' data.
- **The SD threshold for the optogenetics claims** comes from the stability controls, which the dataset is not described as holding. Without them those claims can be at most partially reproduced, measured against the control changes the paper reports.
- **Inconsistencies kept as printed:**
  - the pause-first count is 25 in one place and 24 in another;
  - the low-frequency pause-first count is 19 in one place and 17 in another;
  - the Fig. 2C fit is R² = 0.89, p < 0.001 in the text but 0.87, p = 0.001 in the legend;
  - one linear fit is printed as R² = −0.07, which can't be a squared correlation, so it is not matched;
  - Fig. 7 has two p-values (0.03 and 0.0028) whose comparison is unclear, so both are recorded.

## End of run

20 turns, 4 minutes, $1.43 at API prices, result: success.
