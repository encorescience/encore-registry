# holtze-2022 · verifier-2 · run 51976279804

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 -not -path './.claude/*' | head -100 | xargs ls -la; cat round-1-report.md; cat README.md
```

```
-rw-r--r-- 1 runner runner    3668 Dec 26 17:25 ./README.md
-rw-r--r-- 1 runner runner   38811 Dec 26 17:25 ./ceegrid.py
-rw-r--r-- 1 runner runner   43873 Dec 26 17:25 ./holtze-2022-01.yaml
-rw-r--r-- 1 runner runner   37065 Dec 26 17:25 ./holtze-2022.yaml
-rw-r--r-- 1 runner runner 1879632 Dec 26 17:38 ./paper/10.3389-fnins.2022.869426.supp-Data_Sheet_1.docx
-rw-r--r-- 1 runner runner   67492 Dec 26 17:38 ./paper/10.3389-fnins.2022.869426.txt
-rw-r--r-- 1 runner runner  725877 Dec 26 17:25 ./reproduce_holtze_2022.ipynb
-rw-r--r-- 1 runner runner   11049 Dec 26 17:25 ./round-1-report.md
**Basis for this report**
- The claims file has 22 claims. The notebook marks all 22 as tested and none as blocked.
- My outcomes are 20 reproduced, 1 partially reproduced and 1 not reproduced.
- Cell numbers are 0-based positions in the .ipynb, counting markdown cells.
- D1 is the open delay detail. Reading (a) means the archived markers are already corrected; reading (b) applies the 54 and 70 ms shift.

## A. Outcomes

| Claim id | Outcome | Reason |
|---|---|---|
| fig2a-decoding-above-chance | reproduced | Cell 17: 72.41% (paper 72.13). This is above the code's level of 64.1% and the exact binomial level of 66.7%. Reading (b) gives 71.94%. 27 of 36 participants are above chance. |
| fig2a-asr-no-effect | reproduced | Cell 19: 71.20% without and 72.41% with ASR, Z = 0.79, p = 0.43 (paper Z = 0.84, p = 0.4). It is also non-significant under D1 (b) (p = 0.61) and with the paper's fixed pair (p = 0.28). |
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat holtze-2022-01.yaml
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/12f52439-e7cc-4b88-bb6c-dd5eba8db19e/tool-results/bulezqmqs.txt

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
cd  cat holtze-2022.yaml
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/12f52439-e7cc-4b88-bb6c-dd5eba8db19e/tool-results/b60q3n9z2.txt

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
cd  mkdir -p $TMPDIR; python3 -I - > nbdump.txt <<'E'
import json
nb=json.load(open('reproduce_holtze_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n===== CELL {i} {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        print('--- OUT', o['output_type'], list(d))
        print(''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) if 'text' in o or 'text/plain' in d else o.get('evalue',''))
E
wc nbdump.txt; sed -n 1,520p nbdump.txt
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/12f52439-e7cc-4b88-bb6c-dd5eba8db19e/tool-results/b5jza3rxl.txt

Preview (first 2KB):
  1625  15558 104011 nbdump.txt

===== CELL 0 markdown
# Reproducing Holtze et al. (2022) from OPENNEURO:ds004015
Paper. Holtze B, Rosenkranz M, Jaeger M, Debener S, Mirkovic B (2022). Ear-EEG Measures of Auditory Attention to
Continuous Speech. Frontiers in Neuroscience.
[doi:10.3389/fnins.2022.869426](https://doi.org/10.3389/fnins.2022.869426). The claims file
`claims/holtze-2022.yaml` was written from the published full text (PMC9111016) with its supplement, and from the
paper's MATLAB code (github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, commit 95debb0).

Dataset. [OPENNEURO:ds004015](https://openneuro.org/datasets/ds004015/versions/1.0.2), snapshot 1.0.2,
[doi:10.18112/openneuro.ds004015.v1.0.2](https://doi.org/10.18112/openneuro.ds004015.v1.0.2). The paper links the
dataset and cites no version, so the most recent published snapshot is used. The versions differ in one thing
that bears on the analysis. Snapshot 1.0.1 held the audio of both books and 1.0.2 does not; the envelopes that the
paper's code computes from the audio are in both. The audio of 1.0.1 is read only to check two of these envelopes.
Files are listed for the snapshot and read by their versioned addresses.
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "holtze-2022-01.yaml",
 "allow_large": true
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
[... 672 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nbdump.txt",
 "allow_large": true
}
```

```
1	
2	===== CELL 0 markdown
3	# Reproducing Holtze et al. (2022) from OPENNEURO:ds004015
4	Paper. Holtze B, Rosenkranz M, Jaeger M, Debener S, Mirkovic B (2022). Ear-EEG Measures of Auditory Attention to
5	Continuous Speech. Frontiers in Neuroscience.
6	[doi:10.3389/fnins.2022.869426](https://doi.org/10.3389/fnins.2022.869426). The claims file
7	`claims/holtze-2022.yaml` was written from the published full text (PMC9111016) with its supplement, and from the
8	paper's MATLAB code (github.com/BjoernHoltze/EarEEGAuditoryAttentionMeasures, commit 95debb0).
9	
10	Dataset. [OPENNEURO:ds004015](https://openneuro.org/datasets/ds004015/versions/1.0.2), snapshot 1.0.2,
11	[doi:10.18112/openneuro.ds004015.v1.0.2](https://doi.org/10.18112/openneuro.ds004015.v1.0.2). The paper links the
12	dataset and cites no version, so the most recent published snapshot is used. The versions differ in one thing
13	that bears on the analysis. Snapshot 1.0.1 held the audio of both books and 1.0.2 does not; the envelopes that the
14	paper's code computes from the audio are in both. The audio of 1.0.1 is read only to check two of these envelopes.
15	Files are listed for the snapshot and read by their versioned addresses.
16	
17	What the dataset holds. Recordings of two cEEGrids (18 channels, 500 Hz) from all 36 participants, 15 of Jaeger et
18	al. (2020) and 21 of Holtze et al. (2021), who attended to one of two simultaneous audio books; the block and beep
19	markers; the attended side; the paper's selection of three blocks per participant; and the envelopes.
20	
[... 1606 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "holtze-2022.yaml",
 "allow_large": true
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

**Agent calls Bash**

```bash
cd  python3 -I - <<'E'
import json,base64,os,re
nb=json.load(open('reproduce_holtze_2022.ipynb'))
T=os.environ['TMPDIR']
for i,c in enumerate(nb['cells']):
    m=c['metadata']; 
    if m or c['cell_type']=='code': print(i,c['cell_type'],m, c.get('execution_count'))
    n=0
    for o in c.get('outputs',[]):
        if o['output_type']=='error' or o.get('name')=='stderr': print('  ERR/stderr',i,o)
        p=o.get('data',{}).get('image/png')
        if p: open(f'{T}/c{i}_{n}.png','wb').write(base64.b64decode(p)); n+=1
E
echo $TMPDIR; ls $TMPDIR; grep -n -A14 "def block_onsets\|def beep_response\|def patterns" ceegrid.py; grep -n -i "delay\|54\b" ceegrid.py
python3 - <<'E'
import yaml,re
a=yaml.safe_load(open('holtze-2022-01.yaml'));c=yaml.safe_load(open('holtze-2022.yaml'))
from collections import Counter
print(len(a['outcomes']),Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')],[x['id'] for x in c['claims']]==[o['claim'] for o in a['outcomes']])
for i,f in enumerate(a['findings'],1): print(i,f['kind'],f.get('severity'),f.get('output'))
r=re.sub(r'\s+',' ',open('round-1-report.md').read().replace('\\|','|').replace('^','^'))
for v in a['verifications'][0]['results']:
    s=v['reason']
    for part in re.split(r'(?<=[.])\s+',s):
        p=part.strip('"')
        if p not in r: print('NOTVERB',v['claim'],':',part)
E
```

```
1 code {'execution': {'iopub.execute_input': '2026-12-26T16:37:24.113127Z', 'iopub.status.busy': '2026-12-26T16:37:24.112952Z', 'iopub.status.idle': '2026-12-26T16:37:34.287892Z', 'shell.execute_reply': '2026-12-26T16:37:34.286864Z'}} 1
2 code {'execution': {'iopub.execute_input': '2026-12-26T16:37:34.289401Z', 'iopub.status.busy': '2026-12-26T16:37:34.289231Z', 'iopub.status.idle': '2026-12-26T16:44:22.996395Z', 'shell.execute_reply': '2026-12-26T16:44:22.995597Z'}} 2
4 code {'execution': {'iopub.execute_input': '2026-12-26T16:44:22.998047Z', 'iopub.status.busy': '2026-12-26T16:44:22.997889Z', 'iopub.status.idle': '2026-12-26T16:44:23.342375Z', 'shell.execute_reply': '2026-12-26T16:44:23.341783Z'}, 'tags': ['sanity']} 3
6 code {'execution': {'iopub.execute_input': '2026-12-26T16:44:23.344052Z', 'iopub.status.busy': '2026-12-26T16:44:23.343906Z', 'iopub.status.idle': '2026-12-26T16:44:23.354455Z', 'shell.execute_reply': '2026-12-26T16:44:23.353868Z'}, 'tags': ['finding-clamped-markers']} 4
7 code {'execution': {'iopub.execute_input': '2026-12-26T16:44:23.355881Z', 'iopub.status.busy': '2026-12-26T16:44:23.355753Z', 'iopub.status.idle': '2026-12-26T16:44:31.697277Z', 'shell.execute_reply': '2026-12-26T16:44:31.696504Z'}, 'tags': ['finding-delay-undocumented']} 5
9 code {'execution': {'iopub.execute_input': '2026-12-26T16:44:31.698888Z', 'iopub.status.busy': '2026-12-26T16:44:31.698745Z', 'iopub.status.idle': '2026-12-26T16:44:38.158333Z', 'shell.execute_reply': '2026-12-26T16:44:38.157672Z'}, 'tags': ['finding-audio-removed']} 6
11 code {'execution': {'iopub.execute_input': '2026-12-26T16:44:38.159897Z', 'iopub.status.busy': '2026-12-26T16:44:38.159731Z', 'iopub.status.idle': '2026-12-26T16:44:38.849935Z', 'shell.execute_reply': '2026-12-26T16:44:38.849252Z'}, 'tags': ['finding-event-metadata']} 7
13 code {'execution': {'iopub.execute_input': '2026-12-26T16:44:38.851420Z', 'iopub.status.busy': '2026-12-26T16:44:38.851289Z', 'iopub.status.idle': '2026-12-26T16:47:17.7
[... 124 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c58_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c58_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c7_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c23_0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  ls paper; grep -n -i "delay\|cap-EEG)\|artifactual\|not differ strongly" paper/*.txt | cut -c1-900; grep -n -i "version\|memory\|512\|64 MB" ceegrid.py | head -40
```

Result: not kept, because it reads the paper's text.

**Agent**

**Basis.** The claims file has 22 claims and the attempt record has 22 outcomes, in the same order: 20 reproduced, 1 partially reproduced, 1 not reproduced. Cell numbers are 0-based positions in the re-executed notebook. D1 is the open delay detail: (a) markers already corrected, (b) 54 and 70 ms shift applied. I did not download data or re-run the notebook. `docs/protocol.md` was not in the directory.

## 1. Outcomes and assumptions

I agree with all 22 outcomes.

| Claim | Outcome | Cell and deciding output |
|---|---|---|
| fig2a-decoding-above-chance | agree, reproduced | 17: 72.41%, above 64.1% |
| fig2a-asr-no-effect | agree, reproduced | 20: Z = 0.79, p = 0.43 |
| fig2b-group-hyperparameters | agree, partially reproduced (assumed) | 23: 95 to 140 ms, lambda 0.001; paper's pair one segment lower |
| figs1-asr-power-change | agree, reproduced | 26: 73.03 and 5.67% |
| fig2c-individual-hyperparameters-better | agree, reproduced | 29: 82.87 against 72.41%, p = 3.1e-07 |
| fig2d-nested-cv-group-better | agree, reproduced | 32: p ≤ 0.0051 in five seeds |
| fig3a-isc-same-higher | agree, reproduced | 37: t = 7.70 |
| fig3a-isc-same-higher-33-of-36 | agree, reproduced | 40: 32 of 36 |
| fig3c-components-1-2-higher | agree, reproduced | 43: t = 7.78 and 5.22 |
| fig3c-component-3-no-difference | agree, reproduced, fragile | 46: p = 0.07; one variant p = 0.021 |
| fig3c-components-above-chance | agree, reproduced under (a) and (c) | 49: both filter orders, five seeds |
| fig3b-classify-left | agree, reproduced | 52: 92.26% |
| fig3b-classify-right | agree, reproduced | 55: 78.64% |
| figs2-patterns-similar | agree, reproduced (assumed), with less margin than stated | 58: see section 2 |
| disc-isc-less-above-chance-than-cap | agree, reproduced | 61: 32/36 and 2 of 3, against 41/41 and 3 of 3 |
| fig4b-entropy-decreases | agree, reproduced | 67: rho = -0.826 |
| figs3-entropy-individual | agree, reproduced under reading (b), the figure's counts | 70: 13, 3, 20 |
| fig4c-alpha-increases | agree, reproduced | 73: rho = 0.818 |
| fig5-gain-isc-correlate | agree, not reproduced | 76: rho = 0.077, one-sided p = 0.33 |
| figs4a-gain-entropy-none | agree, reproduced, near threshold | 79: p = 0.070 |
| results-gain-entropy-none-within | agree, reproduced (assumed) | 82: 0 of 36 under (a); 1 or 2 under (b) |
| figs4b-isc-entropy-none | agree, reproduced | 85: p = 0.77 |

**Assumptions**
- **fig2b and results-gain-entropy-none-within (D1 (a)).** The assumption is stated and reasonable.
  - Cell 6 shows nine markers exactly 54.0 ms after the last sample in four Jaeger recordings.
  - Cell 7 shows the N1 trough at 106 ms in both studies.
  - For the Holtze study only the N1 supports it, and the record says so.
- **figs2 (judgement by eye).** The assumption is stated and reasonable, because the paper gives no measure.
- No other outcome needs the `assumed` mark. The main D1 (b) runs leave the other D1 claims unchanged.

**Claims file.** I found no place where it misreads the paper.

## 2. Sentences against the outputs

**Not supported**
1. **Cell 59:** "each component's best match has its own rank". The fig2 patterns note in the attempt record (figs2) says the same: "each component's best match in another set has its own rank".
   - Cell 58 prints, for all against left, component 2: [-0.82, 0.7, 0.22]. The component 2 of all participants matches the left group's component 1 (0.82) better than its component 2 (0.70).
   - The statement holds only for the one-to-one assignment that the code computes. With the code's filter order the two values tie at 0.74.
   - Suggested wording: "the best one-to-one assignment pairs components of the same rank; component 2 of all participants correlates more strongly with component 1 of the left group (0.82) than with its component 2 (0.70)".
   - My round-1 report said the maps agree rank by rank and missed this.
2. **Cell 59:** "component 2 sets the left ear against the front of the right ear". The cell 58 maps are labelled "front inwards". The strongest positive electrodes of component 2 on the right ear are at the top and outer side, which is the upper back.
3. **README:** "It takes about 51 minutes on four CPUs". Cell 85 prints 47.6 min. The 32 minutes for the nested cross-validation is correct (cell 32).

**Loosely worded**
- **README:** "two stored envelopes equal those computed from the audio". Cell 9 shows r = 1.000000 with differences up to 0.0006, so "agree" is the better word.
- **README:** "beep markers and block markers line up with the EEG response and the envelopes". Cell 14 supports this for the group, and 14 participants do not pass individually. The notebook says so and the README does not.
- **Cells 12 and 87:** agreement with the MATLAB sources "to rounding error" has no printed output. The text discloses that the comparison is not run there.

Every other number in the "**Result:" conclusions, Summary, README and outcome notes matches the outputs.

**Round-1 reasons in the attempt record.** They are accurate, mostly word for word, and all are marked as agreeing, which is correct. Two small points:
- The cell numbers quoted are those of the round-1 notebook and no longer match (for example, fig2a-asr is now cell 20, not 19). The record should say this.
- For fig5, the record omits my remark that the one significant version relies on the less supported D1 reading and a non-default memory setting. The outcome notes do name that combination.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, D1 decides two claims | Resolved. Cells 24 and 83, the Summary and the README state it. |
| B2, fig5 varies with preprocessing | Resolved. Cell 77 calls it a failure to recover the correlation and gives the interval. |
| B3, artifactual channels differ from the paper | Resolved. Cells 64 and 65 print the shares and state the mismatch. |
| B4, chance levels for the main variant only | Resolved. Cells 49 and 61 add the code's filter order, with the same result. |
| B5, cap EEG component count | Resolved. Cell 62 states the interpretation. |
| B6, Octave comparison without output | Partly resolved. The scope is now stated and cell 76 checks the decoder internally (largest difference 9.2e-13). The ASR port still has no printed comparison. |
| B7, alignment control | Unchanged and disclosed in cell 15. |
| C2 to C5, requested outputs | Resolved in cells 64, 7, 76 and 61. |
| C6, main figures of the paper | Still not available to me. |

**What remains that bears on a conclusion**
1. D1 is still an inference. It decides fig2b and results-gain-entropy-none-within, and only the authors can settle it.
2. The figs2 text needs the correction in section 2, items 1 and 2. The outcome can stand as a judgement by eye, but the all-against-left match for component 2 is weaker than the text says.
3. fig5 depends on filter order, ASR memory and D1 (rho from -0.013 to 0.327). fig3c-component-3 depends on ASR memory. Both are disclosed.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to `critical`. The four findings that carry a severity are supported by the cells they name:

| No. | Finding | Rating | Cell | Check |
|---|---|---|---|---|
| 1 | Delay undocumented | major | 7 | Supported. The window change is shown in cell 23. Major is right: applying the shift again changes a main analysis, and the paper's Methods alert the user to the delay. |
| 2 | Audio removed | minor | 9 | Supported. Ten audio files in 1.0.1 and none in 1.0.2, the version it names. |
| 3 | Markers after the recording ends | minor | 6 | Supported. One to three markers in each of four recordings, all at 54.0 ms. Cell 4 shows the selected blocks fit. |
| 4 | Event metadata | minor | 11 | Supported. `Calib_End` is undescribed, durations are in samples, and BIDSVersion is "v5.2". |

The other 12 findings concern the paper, the code or questions for the authors, and carry no severity.

## End of run

14 turns, 2 minutes, $1.28 at API prices, result: success.
