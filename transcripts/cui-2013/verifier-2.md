# cui-2013 · verifier-2 · run 51187563283

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.github
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 22 22:33 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 23 00:32 ./.yarnrc
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cat cui-2013-01.yaml
```

```
<persisted-output>
Output too large (68.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/27412ef9-b378-4b38-a7ee-c19eeda58426/tool-results/bz7mzb1tt.txt

Preview (first 2KB):
schema_version: 3
id: cui-2013-01
datasets:
- archive: crcns
  id: mt-1
  version: unversioned
  doi: 10.6080/K0X63JTX
  relation: primary
paper: doi:10.1523/jneurosci.0203-13.2013
date: 2026-12-22
entry: cui-2013
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));mode=sys.argv[2]
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(f'##### [{i}] {c["cell_type"]} ec={c.get("execution_count")}')
    if c['cell_type']=='markdown' or mode=='all': print(s)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--OUT', o['output_type']); print(''.join(t))
E
python3 -I $TMPDIR/d.py reproduce_cui_2013.ipynb md > $TMPDIR/main.txt; python3 -I $TMPDIR/d.py fit_checks.ipynb md > $TMPDIR/checks.txt; python3 -I $TMPDIR/d.py fit_readings.ipynb md > $TMPDIR/readings.txt; wc $TMPDIR/*.txt; echo $TMPDIR
```

```
# Cui, Liu, Khawaja, Pack & Butts (2013) from CRCNS mt-1

Tests the findings of [Cui et al. (2013)](https://doi.org/10.1523/jneurosci.0203-13.2013) on
[CRCNS mt-1](https://doi.org/10.6080/K0X63JTX), which holds the spikes of MT units of one macaque
(M1) during continuous optic flow. The paper's models of excitation, direction-selective suppression
(DS-Sup) and non-selective suppression (NS-Sup) are fitted to 68 distinct responses. The second
monkey, the repeated 5-s segments, the random-dot tuning and the 500-Hz eye traces are not in the
data set.

| Claim | Outcome |
|---|---|
| `methods-recordings`: the sample of units and recordings | Partially reproduced |
| `methods-exclusions`: eight units excluded by two rules | Blocked: data missing |
| `methods-fixational-eye-movements`: drift speed and microsaccade rate | Blocked: data missing |
| `subunit-formulation-equivalent`: Eq. 3 and Eq. 4 perform alike | Reproduced |
| `fig2h-preferred-direction`: model and measured preferred directions | Blocked: data missing |
| `fig3-example-neuron`: the example with both kinds of suppression | Blocked: metadata insufficient |
| `fig4a-explained-variance`: explained variance on repeats | Blocked: data missing |
| `fig4b-likelihood-improvement`: likelihood in the units with repeats | Blocked: data missing |
| `fig4c-metrics-correlate`: the two measures correlate | Blocked: data missing |
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 60000 cui-2013.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/27412ef9-b378-4b38-a7ee-c19eeda58426/tool-results/b4mb2isxw.txt

Preview (first 2KB):
# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
# Code read: none. The paper links no code and gives no data location. The dataset's description
# lists Matlab demonstration functions; they are files of the dataset and were not opened.
#
# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
#   21 (M1) on a multisite linear array. 94 units kept.
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "cui-2013-01.yaml"
}
```

```
1	schema_version: 3
2	id: cui-2013-01
3	datasets:
4	- archive: crcns
5	  id: mt-1
6	  version: unversioned
7	  doi: 10.6080/K0X63JTX
8	  relation: primary
9	paper: doi:10.1523/jneurosci.0203-13.2013
10	date: 2026-12-22
11	entry: cui-2013
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1033 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "cui-2013.yaml"
}
```

```
1	# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
4	# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
5	#
6	# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
7	# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
8	# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
9	# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
10	# Code read: none. The paper links no code and gives no data location. The dataset's description
11	# lists Matlab demonstration functions; they are files of the dataset and were not opened.
12	#
13	# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
14	# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
15	#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
16	#   21 (M1) on a multisite linear array. 94 units kept.
17	# - Continuous optic flow, a random-dot field whose velocity field is a random combination of six
18	#   components (horizontal and vertical translation, expansion, rotation, two shears), each
19	#   low-pass filtered Gaussian noise (cutoff 2 or 5 Hz). For 84 units (M1), shown in an aperture of
20	#   8 to 20 degrees moving slowly around the receptive field; for 18 units (M2), full screen or a
[... 914 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/checks.txt"
}
```

```
1	##### [0] markdown ec=None
2	# Checks of the fit for Cui et al. (2013)
3	
4	Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
5	selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
6	[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
7	version of record.
8	
9	Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
10	version its data sets, so there is one version to read. The files are streamed from the public bucket.
11	
12	The claims are tested in `reproduce_cui_2013.ipynb`. No outcome is decided here. This notebook answers questions of the first verification round:
13	
14	1. Is the velocity field the one of the data set's own script, and what do the README files say?
15	2. Does the scale of the translation agree across files?
16	3. Does the fit recover components that are known?
17	4. How far do the claims depend on the penalty strengths, on the limit of the alternation, and on the free sign of the speed tuning?
18	##### [1] code ec=1
19	--OUT stream
20	dataset crcns:mt-1/unversioned, https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/crcns-mt1-data.zip
[... 460 more lines not kept]
```

```
1	##### [0] markdown ec=None
2	# Cui et al. (2013) from CRCNS mt-1: suppression in area MT
3	
4	Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
5	selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
6	[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
7	version of record.
8	
9	Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
10	version its data sets, so there is one version to read. The files are streamed from the public bucket. MD5 in the data
11	set's `checksums.md5`: `crcns-mt1-data.zip` 8afb25da824863c24377fb0cc197b1f2, `crcns-mt1-MatLab-scripts.zip`
12	ba0b4390f71d87e0b87bdff166917a75.
13	
14	What is here. 84 files of units of monkey M1 with the moving-aperture optic flow. The 18 units of monkey M2, the repeats of
15	a 5-s segment, the random-dot tuning (direction, speed, size) and the 500-Hz eye traces are not in the data set. The 21
16	multisite files hold five distinct responses, so 68 responses are analysed.
17	
18	The three notebooks. This one fits the paper's four models to every unit on five random splits and tests the claims.
19	`fit_readings.ipynb` repeats the fit under the other readings of its open details (O3 b, O4 b, the fixation rule).
20	`fit_checks.ipynb` checks the fit itself: the velocity field against the data set's script, the scale of the translation, the recovery of known
[... 1059 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/readings.txt"
}
```

```
1	##### [0] markdown ec=None
2	# The fit of Cui et al. (2013) under other readings
3	
4	Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
5	selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
6	[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
7	version of record.
8	
9	Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
10	version its data sets, so there is one version to read. The files are streamed from the public bucket. MD5 in the data
11	set's `checksums.md5`: `crcns-mt1-data.zip` 8afb25da824863c24377fb0cc197b1f2, `crcns-mt1-MatLab-scripts.zip`
12	ba0b4390f71d87e0b87bdff166917a75.
13	
14	The claims are tested in `reproduce_cui_2013.ipynb`. This notebook repeats the fit, on the split of the claim's own seed, under the other readings of details the paper leaves open, and applies the same criteria. The outcomes in the
15	record are those of the main notebook; this one shows how far they depend on the choice. `fit_checks.ipynb` shows the claims under other penalty strengths.
16	
17	- `main`: the fit of the main notebook.
18	- `lags to 600 ms`: O4 b, 24 lags. This reading is run on all five splits.
19	- `sparseness per unit`: O3 b, sparseness chosen with smoothness on the reserved 20%.
20	- `no fixation rule`: all data kept. The paper does exclude fixation breaks, so this is a variant, not a reading. It is shown because the rule removes most of the data in Cell1 to Cell12.
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1080,1275p' $TMPDIR/main.txt | cut -c1-3000
```

```
--OUT stream
variant of (b): vertical axis reversed as in GetVelField.m, gain sum, orthogonal   (13 units): reduction [10.17 14.48  6.1 ] %, p [0. 0. 0.]; pooled over dimensions 10.2 %, p = 1.2e-23

--OUT stream
variant of (b): vertical axis reversed as in GetVelField.m, gain sum, opponent     (10 units): reduction [43.86 46.55 23.64] %, p [0. 0. 0.]; pooled over dimensions 38.0 %, p = 1e-35
    not_reproduced
seed +0    not_reproduced         reduction (vx, vy, vz) antagonistic [-22.08 -24.17   4.62], orthogonal [ 9.6  13.16  6.94], opponent [44.74 46.82 20.29]
seed +1000 not_reproduced         reduction (vx, vy, vz) antagonistic [ 4.93  5.9  17.72], orthogonal [-42.28 -41.14   0.67], opponent [22.58 19.09 14.98]
seed +2000 not_reproduced         reduction (vx, vy, vz) antagonistic [-13.48 -15.07  18.01], orthogonal [38.31 40.48 18.79], opponent [ 3.33  7.21 18.45]
seed +3000 partially_reproduced   reduction (vx, vy, vz) antagonistic [29.93 32.94 13.9 ], orthogonal [30.69 31.05 15.43], opponent [-2.5  -0.64 13.2 ]
seed +4000 not_reproduced         reduction (vx, vy, vz) antagonistic [-35.97 -31.18   1.32], orthogonal [19.82 19.69 10.2 ], opponent [21.09 21.78 13.58]

##### [59] markdown ec=None
**Result: not reproduced.** In the adopted reading the gain is largest for opponent units (45, 47 and 20%), smaller for orthogonal ones (9, 12 and 6%), and negative for vx and vy in antagonistic ones. No other reading of the decoding printed above changes the outcome. Only 4 antagonistic units have both components, and the sizes of the gains change
much between splits; on one split the antagonistic and orthogonal groups gain in all three dimensions, and the opponent group in vz.

> `decoding-degrades-off-center`. Decoding by both models gets significantly worse when the stimulus is not at the center of the receptive field.
##### [60] code ec=34
--OUT stream
decoder fitted at the centre, object 5 deg away: MO [  8.49   8.74 121.41] against [ 2.24  2.11 13.47]; ES [  8.36   8.
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/m.py <<'E'
import json,sys
for f in ['reproduce_cui_2013.ipynb','fit_checks.ipynb']:
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        m=c['metadata']
        print(f,i,c.get('id'),{k:v for k,v in m.items() if k in('tags','label','name','encore')} )
nb=json.load(open('reproduce_cui_2013.ipynb'))
for i in (5,6,7,8,9,10,14,19,34): print('##',i,''.join(nb['cells'][i]['source']))
E
python3 -I $TMPDIR/m.py; ls transcripts docs 2>&1
```

```
Exit code 2
reproduce_cui_2013.ipynb 0 c000 {}
reproduce_cui_2013.ipynb 1 c001 {}
reproduce_cui_2013.ipynb 2 c002 {}
reproduce_cui_2013.ipynb 3 c003 {'tags': ['sanity']}
reproduce_cui_2013.ipynb 4 c004 {}
reproduce_cui_2013.ipynb 5 c005 {'tags': ['finding-multisite-duplicates']}
reproduce_cui_2013.ipynb 6 c006 {'tags': ['finding-spikes-after-stimulus']}
reproduce_cui_2013.ipynb 7 c007 {'tags': ['finding-cell6-offset']}
reproduce_cui_2013.ipynb 8 c008 {'tags': ['finding-repeated-stimulus']}
reproduce_cui_2013.ipynb 9 c009 {'tags': ['finding-bin-width']}
reproduce_cui_2013.ipynb 10 r1-00-9 {'tags': ['finding-cell77-multiunit']}
reproduce_cui_2013.ipynb 11 c010 {}
reproduce_cui_2013.ipynb 12 c011 {'tags': ['claim:methods-recordings']}
reproduce_cui_2013.ipynb 13 c012 {}
reproduce_cui_2013.ipynb 14 c013 {}
reproduce_cui_2013.ipynb 15 c014 {}
reproduce_cui_2013.ipynb 16 c015 {}
reproduce_cui_2013.ipynb 17 c016 {}
reproduce_cui_2013.ipynb 18 c017 {}
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cat mtclaims.py | sed -n '1,420p'; cat paper/mt-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "constrain|spline|refitt|temporal kernel|positive|negative" 10*.txt | cut -c1-260 | head -50; cd ..; grep -n -A22 "def latency\|def main_sign\|def signs\|def latencies" mtsim.py; python3 - <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np
try:
    import mtsim as S
    t=np.arange(40)*25.
    k=-np.exp(-((t-100)/30)**2)+.4*np.exp(-((t-500)/40)**2)
    print(S.latency(k),S.latency(k,"positive"),S.latency(-k))
except Exception as e: print(repr(e))
E
```

```
Exit code 1
229:where kT is the temporal kernel, and w is the spatial weighting function.
230:With a fixed speed-tuning function, the temporal kernel and the spatial
246:always rectified (positive) because of the use of the exponential function.
247:Speed tuning, direction tuning, spatial weights, and temporal kernels can be
273:S are the temporal kernels, WE and WS the spatial weighting functions, f v
296:For the excitatory component, the temporal kernel was initialized to
306:additional refinement. We then alternatively optimized the directiontuning parameters, the temporal kernel, the speed-tuning functions, and
317:spatial weighting function, 40 parameters for the temporal kernel, 10
324:has 917 parameters. Note that such models are well constrained by the
330:temporal kernel and the speed-tuning function, e.g., ���t�2kT/�2�2.
347:Because the temporal kernels and the speed-tuning functions usually
361:assumptions about the direction tuning of each component by refitting
402:suppressive weights ws(x, y) are negative.
403:The temporal kernel was specified at 25 ms resolution. To more accurately measure the latency of a given model component, we used cubic
404:spline interpolation with five points around the peak of the temporal
405:kernel and used the peak of the cubic spline function as the latency of the
489:weighting function (Fig. 2D) and integrated over time with a temporal kernel
492:because we found that relaxing these constraints does not improve model predictions (data not shown, but see Discussion).
513:the spatial weights, and the temporal kernels can be fit to the observed neuronal
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,re
for f in ['reproduce_cui_2013.ipynb','fit_checks.ipynb','cui-2013-01.yaml','README.md']:
    t=open(f).read()
    for p in ['399','0\\.94 ','10\\.0%','0\\.06 and 0\\.05','-4\\.3','115%','2\\.55','13\\.49','three\\)','Three']:
        for m in re.finditer(p,t): print(f,p,'|',t[max(0,m.start()-60):m.end()+50].replace('\n',' '))
E
pdftotext -v 2>&1 | head -1; python3 -c "import fitz" 2>&1; grep -n -i "8C\|normalized error" paper/*.txt | cut -c1-300 | head
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verification report, round 2: Cui et al. 2013 on CRCNS mt-1

**Scope**
- Cells are those of `reproduce_cui_2013.ipynb` unless marked "checks" (`fit_checks.ipynb`) or "readings" (`fit_readings.ipynb`).
- The claims file and the attempt record each have 29 claims: 20 tested and 9 blocked.
- `docs/protocol.md` was not in my directory. I followed the task text.
- I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 29 outcomes.** Each follows from the printed outputs and the criterion under the adopted reading. Six agreements need a qualification:

| Claim | Qualification |
|---|---|
| best-model-likelihood-gain: reproduced | Passes under one of eight readings (cell 28). |
| fig5d-nssup-farther: reproduced | Holds on 2 of 5 splits (cell 36). With 24 lags, per-unit sparseness or no fixation rule it fails on this split (readings cell 7). |
| fig7b-dssup-drives-divergence: reproduced | Holds on 1 of 5 splits (cell 50) and under only 2 of 8 fit settings (checks cell 16). |
| fig7c-mo-follows-translation: partial | Holds only with the paired t test. The unpaired test gives 0 of 4 levels, so not reproduced (cell 52). |
| fig8c-nssup-no-further-gain: not reproduced | Reverses with the "peak" gain (cell 56). See below. |
| fig5b-circular-variance: partial | Would be reproduced with the alternated refit (cell 32). |

**Assumptions.** Every tested claim except methods-recordings has `assumed: true`, and the assumptions given are reasonable. These points are missing or weak:

- **Gain (sum or peak).** The record adopts Poisson noise because it is the "only reading with errors near the size of Figure 8C" (about 4 to 6%).
  - By that same argument, the peak gain fits vx and vy better: 4.3 to 5.0%, against 1.9 to 2.2% with the sum.
  - The sum fits vz better, at 12 to 13% against 16 to 17%, though both are far from the paper (cell 54).
  - The size argument therefore does not support the sum, and the sum decides fig8c-nssup-no-further-gain. The record should say so.
- **fig7c.** The paired test is in the notes but is not listed as a deviation or assumption, although the outcome depends on it.
- **Grid position and round limit.** Centring the grid on the mean aperture position (O5) and the 8-round limit are missing from the record's deviations. The round limit changes two outcomes under the main reading, fig7b-mo-es-diverge and fig7b-dssup-drives-divergence (checks cell 16).

**Claims file.** I found no misreading of the paper. Two criteria are incomplete, as I said in round 1: methods-recordings has no partial rule, and fig5b does not say which refit decides.

## 2. Text against printed outputs

### Statements that the outputs contradict

1. **Cell 57 and the record (notes and response), fig8c-nssup.** "has p = 0.06 and 0.05 for vx and vy". Cell 56 prints p = 0.04, 0.02 and 0.00, so all three are significant.
   - The response says this comes from "this run, on another machine", but the notebook supplied is not that run.
   - "6 to 7% less error" should be 5 to 7% (6.72, 7.28, 4.86). The record's "7.1, 7.1 and 5.6%" is also not printed.
   - The record's peak-gain values, "-4.3, -6.5, 1.0%", are printed as -6.89, -4.47 and 1.52.
2. **Checks cell 17.** "Same outcome under all eight changes: … `fig5c-suppression-delayed`". Checks cell 15 prints it as partially reproduced with the kernel penalty x 10.
3. **Checks cell 17, counts of changed outcomes.**

   | Claim | Text says | Checks cell 16 prints |
   |---|---|---|
   | fig7c | "not reproduced in three" | four |
   | fig8c-es-decodes-better | "partial in two" | one |
   | fig8c-nssup-no-further-gain | "reproduced in one" | two (kernel x 10, sparseness x 3) |
   | fig8d | "partial in three" | two |

   The record repeats the last error in its fig8d notes ("Three of the changes of the penalties") and response. Its fig8c-nssup notes name only the stronger sparseness penalty and omit kernel x 10.
4. **Checks cell 17.** "Two outcomes differ from the main fit" with 30 rounds. The tables show three, because best-model-likelihood-gain goes from partial to reproduced (against the excitation-only reference used there).
5. **Record, decoding-degrades-off-center.** "from 2.1 to 8.0% (MO) and from 1.9 to 10.0% (full), and those for vz … to about 115%". Cell 60 prints 2.24 to 8.49, 1.89 to 8.36, and about 120 to 121%.
6. **Cell 55 and the record's Figure 8 deviations.** "errors of 23 to 399%". Cell 54 prints 23 to 345% with the sum gain, and up to 568% with the peak gain.
7. **Record, translation-scale finding.** "Scaling it up by 3 or 10 makes it worse in all ten". Checks cell 8 shows x3 better in 1 of 10 files. The statement is true for x10 only.

### Stale decoding numbers

- **Cell 55.** The text gives 2.05, 2.00 and 13.3% (MO) against 1.83, 1.80 and 11.6%. Cell 54 prints 2.15, 2.11 and 13.17 against 1.88, 1.83 and 11.65.
- **Cell 55, held-out test with noise.** The text gives 2.22, 2.14 and 13.5 against 2.55, 2.43 and 14.8. Cell 54 prints 2.25, 2.16 and 13.41 against 2.55, 2.40 and 14.61.
- **Cell 59.** "9, 12 and 6%" for orthogonal units. Cell 58 prints 9.6, 13.2 and 6.9.
- **Record.** The per-split decoding values for fig8c-es and fig8d have the same problem.
- **README.** "move by up to about 0.1 points for vx and vy" understates it. The off-centre vx error differs by 1.6 points, vz by up to 0.3 or more, and p values cross 0.05.

None of these changes an outcome. The text and the record should be regenerated from the notebook that is deposited.

### Small points

- Record, subunit claim: 0.94 on the last split is printed as 0.95 (cell 24).
- Record, fig5a: measured 15.51 is printed as 15.53 (cell 30).
- Cell 37: "because its weights are larger" is an explanation with no printed support.
- Record, temporal-kernel question: "on one split of five" holds for the main latency measure. With the largest positive value, a second split is partial (readings cell 8).

### Omissions from the record's notes that bear on an outcome

- **fig5c:** partial with the kernel penalty x 10.
- **fig5f-group-counts:** partial without the fixation rule, and on 3 of 5 splits with 24 lags.
- **fig6a:** reproduced under two penalty settings (kernel x 10, sparseness / 3).
- **fig7b-dssup:** changes under five of the six penalty and speed-bound settings other than those that keep it (kernel / 10 and sparseness x 3 keep it; 30 rounds is already noted).
- **fig7c:** not reproduced under four penalty settings.

### What checks out

- The other "**Result:" conclusions, the Summary (cell 67) and the README's outcome table agree with the outputs and the record.
- The "nine tested claims" count in cell 66 is right.

### My round-1 reasons

The record states them faithfully, nearly word for word, with the related B points added. Two qualifications:
- The fig6a reason leaves out that 2 of 4 synthetic fits selected the NS-Sup-only model, and that the risk also bears on fig8d.
- The cell numbers quoted are those of the round-1 notebook and no longer match.

The verification text says I found no misreading. It should add that I called the fig5b criterion incomplete.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 latency sign | Resolved. The largest lobe is used and four measures are shown on all splits (cells 19, 34). |
| B2 24 lags | Resolved. All five splits are run and the main notebook reports it. |
| B3 sign and identifiability | Answered and disclosed, but the limitation remains. |
| B4 fig7a on all data | Resolved (cell 46). |
| B5 gain, window, repeats | Window and repeats resolved. The choice of gain is disclosed but weakly justified. |
| B6 held-out decoding | Resolved. The gain holds on held-out motions with noise. |
| B7 penalties | Run, but misreported in places (section 2). |
| B8 split dependence | Resolved. It is marked in the summary, README and record. |
| B9 drift speed | Resolved. |
| B10 amplitudes | Tested. The low translation in Cell16 to Cell25 is still unexplained. |
| B11 Cell77, B12 repeated blocks, B13 convergence | Resolved. |
| C: velocity field, README text, per-unit signs, fig5b refit by split | Resolved. |
| C: values read from figures | Still not re-measured. |

**What remains that bears on a conclusion**
1. The sum or peak gain decides fig8c-nssup-no-further-gain, and the reason given does not favour the sum.
2. The fit selects both components in only 1 of 8 simulated responses with antagonistic DS-Sup and NS-Sup (checks cell 11). This makes fig6a weak evidence, as stated. It could also distort the antagonistic group in fig8d, where the record cites only the group's small size.
3. In 9 of 27 units the main lobe of the "NS-Sup" kernel raises the rate (cell 19). This limits every claim about NS-Sup and is disclosed.
4. The dependence on penalties for fig5c, fig6a, fig7b-dssup and fig7c must be stated correctly.
5. The incorrect p values for fig8c-nssup must be corrected.

## 4. Findings rated critical

Findings 1, 2 and 3 are rated `critical`. None gives `versions` or `fixed_in`, and the data set has one unversioned release, so there is nothing to check on that.

**Finding 1, multisite duplicates (`finding-multisite-duplicates`, cell 5): shown. I agree with critical.**
- All 21 files are identical to the first file of their recording, with 16 channels in `spkt` and `spkbinned` matching the count of channel 1.
- There are five recordings, with 7, 1, 5, 5 and 3 files. One "set" (clu216) is therefore a single file.
- The repeated `cellid` is a hint, but nothing says the responses are the same. Taking the files as given counts one response up to seven times.

**Finding 2, Cell6 offset (`finding-cell6-offset`, cell 7): shown. I agree with critical.**
- The correlation is 0.03 at zero offset and 0.999 at 57,504 frames (960.3 s).
- It affects only analyses that use `spkt`. `spkbinned` is aligned with the stimulus, and the finding could say so.

**Finding 3, spikes after the stimulus (`finding-spikes-after-stimulus`, cell 6): partly shown. I would split it.**
- The cell shows the shared train: 3,903 spikes each, with 3,902 of 3,902 intervals equal.
- It lists 19 files with spikes outside the stimulus. The finding's 18 is right once Cell6 is excluded, but the cell does not say so.
- "Up to 24 minutes" is shown in cell 62 (Cell48, 23.98 min), and the match with `spkbinned` in cell 3. Neither is in the named cell.
- "At least one of the two files holds spikes of another unit" is an inference. It holds only if clu095 and clu096 are different units, as their labels say.
- **My rating:** `critical` for the Cell33/Cell34 shared train. `minor` for the trailing spikes in the 18 files, because comparing spike times with the stimulus length reveals them and they are easy to drop.

## End of run

15 turns, 3 minutes, $1.91 at API prices, result: success.
