# yu-2021 · author-revise-1 · run 51907438221

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/yu-2021/verifier-1-report.md; git ls-files | grep -i yu-2021; ls -la entries/yu-2021; wc docs/protocol.md; ls
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/b5tp803r6.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Sat Dec 26 06:27:41 UTC 2026
# Verifier report, round 1: Yu et al. 2021, FIGSHARE:14150336 v2

The claims file has 48 claims. The notebook lists the same 48, with 13 tested and 35 blocked. `docs/protocol.md` and `docs/archives/` are not in my materials, so I worked from the task brief and the claims file.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig5ab-unit-classes | reproduced | Deposited labels give 245/347. Unscaled k-means gives 244/348 and z-scored gives 255/337, all within tolerance (cell 19). |
| fig5a-rsu-prf-effect | reproduced | χ² = 42.00, p = 1.67e-08, against 42.02 and 1.65e-08 printed. p < 0.05 in all 15 readings and with any one animal left out (cell 21). |
| fig5a-rsu-posthoc | reproduced | All six listed pairs have p < 0.005 in the stated direction (cell 23). The uncorrected p-values nearly match the printed ones (0.000835 against 0.000842), so the printed values are uncorrected and reading p1 applies. Ratio-per-trial readings give only 1 of 6 pairs, but the deposited code rules them out (M2). |
| fig5b-fsu-no-prf-effect | reproduced | χ² = 6.01, p = 0.199. No reading falls below 0.05 (cell 25). With one animal left out, p goes as low as 0.034. |
| fig5c-interaction | reproduced | F = 9.37, p = 2.4e-07 (cell 27). The ratio-per-trial readings give p = 0.084 to 0.17, but they are not the code's formula. |
| fig5eg-sshk-unit-classes | reproduced | Labels give 192/194 and 225/300. Unscaled k-means gives 191/195 and 228/297 (cell 29). Z-scored k-means fails: 83/442 at 43%, and 212/174 at 100%, just outside tolerance. M4 makes the labels decisive. 76 of the 525 units at 43% are not independent recordings. |
| fig5e-sshk100-rsu-no-effect | reproduced | χ² = 2.01, p = 0.733, and every reading is ≥ 0.05 (cell 31). With one animal left out, p goes as low as 0.0026. |
| fig5f-sshk100-fsu-no-effect | reproduced | χ² = 8.41, p = 0.078, against 8.39 and 0.078 printed (cell 33). This is borderline: with one animal left ou
[... 128 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 480
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 520
}
```

```
520	  - `reproduced`: the result matches the claim.
521	  - `partially_reproduced`: the effect is present but weaker, or holds only in
522	    part.
523	  - `not_reproduced`: the analysis ran and the result differs.
524	  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
525	    When the paper states a chance level or false-positive rate for a
526	    selection, compute it with your procedure. If yours is far from the
527	    paper's, the procedures differ, and the outcome is `blocked` with
528	    `methods_underspecified` even though the analysis ran.
529	
530	  The criterion decides the outcome. Where the claim's statement says more
531	  than the criterion tests (a p-value, a second condition), the notes say
532	  whether that part holds.
533	- **`deviations`**: every way the test differed from the paper's method or
534	  data. One session of four, a substituted model, a threshold the paper does
535	  not state. A method detail taken from the paper cites its passage (step
536	  1.6).
537	- **`assumed`**: `true` on an outcome that rests on an assumption about a
538	  method the paper leaves open (step 1.6); a deviation says what was assumed
539	  and why.
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/yu-2021/reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells']):print(f"##### [{i}] {c['cell_type']} {c.get('id')}\n{''.join(c['source'])}")
E
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bpxxdhatb.txt

Preview (first 2KB):
##### [0] markdown 2bbb9689
# Reproducing Yu et al. (2021) from FIGSHARE:14150336

Paper: Yu K, Niu X, Krook-Magnuson E, He B (2021). Intrinsic functional neuron-type selectivity of
transcranial focused ultrasound neuromodulation. Nature Communications 12, 2519.
[doi:10.1038/s41467-021-22743-7](https://doi.org/10.1038/s41467-021-22743-7). The claims file was
written from the version of record (main text and Methods). The supplement was not supplied.

Dataset: [FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2, the newest.
The paper cites the record without a version. Versions 1 and 2 hold the same single file (id 26670974,
MD5 9273355423001a311e2d605ac5e9899d), so the choice does not change any result.

The deposit holds the sorted spikes of ten rats under isoflurane, for ultrasound at S1 (tFUS) and at the
electrode shank at 100% and 43% (SSHK_100, SSHK_43), at five pulse repetition frequencies (PRF). That is the
experiment of Figure 5. It also holds the paper's script for the normalized spike rate and the script's
output for tFUS. RSU is a regular-spiking unit and FSU a fast-spiking unit.
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/yu-2021/{README.md,entry.yaml,requirements.in,tfus.py}; ls -R executed | grep -i -A5 yu-2021; ls paper questions | head -30; git status --short | head; nproc; free -g|head -2
```

```
# Yu, Niu, Krook-Magnuson & He (2021) from FIGSHARE:14150336

Tests the findings of [Yu et al. (2021)](https://doi.org/10.1038/s41467-021-22743-7) that can be tested on
[FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2: the sorted spikes of ten rats
under isoflurane, with focused ultrasound at S1 and at the electrode shank (Figure 5).

| Claim | Outcome |
|---|---|
| fig5ab-unit-classes | reproduced |
| fig5a-rsu-prf-effect | reproduced |
| fig5a-rsu-posthoc | reproduced (assumption) |
| fig5b-fsu-no-prf-effect | reproduced |
| fig5c-interaction | reproduced |
| fig5eg-sshk-unit-classes | reproduced (assumption) |
| fig5e-sshk100-rsu-no-effect | reproduced |
| fig5f-sshk100-fsu-no-effect | reproduced |
| fig5gh-sshk43-no-effect | partially reproduced (assumption) |
| supp6ad-firing-only-with-tfus | not reproduced (assumption) |
| fig3a-mua-time-locked | not reproduced (assumption) |
| arf-range | not reproduced |
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/yu-2021-01.yaml
```

```
<persisted-output>
Output too large (32.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bd0u67bi8.txt

Preview (first 2KB):
schema_version: 3
id: yu-2021-01
datasets:
- archive: figshare
  id: '14150336'
  version: '2'
  doi: 10.6084/m9.figshare.14150336.v2
  relation: primary
paper: doi:10.1038/s41467-021-22743-7
date: 2026-12-26
entry: yu-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bpxxdhatb.txt",
 "offset": 60
}
```

```
60	| fig7c-pv-camkii-waveforms | blocked, data missing |
61	| fig7d-pv-prefer-30hz | blocked, data missing |
62	| fig7e-camkii-prefer-300hz | blocked, data missing |
63	| supp2-a1-not-activated | blocked, data missing |
64	| supp2d-supp3-lfp-is-neural | blocked, data missing |
65	| supp8-faster-recovery | blocked, data missing |
66	| supp9-10-deafened-animals | blocked, data missing |
67	| supp12-no-tissue-damage | blocked, data missing |
68	##### [1] code bb4f925b
69	import io
70	import json
71	import time
72	import zlib
73	
74	import fsspec
75	import matplotlib.pyplot as plt
76	import numpy as np
77	import pandas as pd
78	from scipy import stats
79	
[... 579 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bd0u67bi8.txt",
 "offset": 48
}
```

```
48	    not on the deposit.
49	  - The supplement was not supplied, and the journal's site answered 503 when it was tried on 2026-12-26, so it
50	    was not read.
51	- claim: safety-low-mi-and-heating
52	  outcome: reproduced
53	  notebook: reproduce_yu_2021.ipynb
54	  output: claim:safety-low-mi-and-heating
55	  notes: Temperature rise per trial 1.72e-04 C in brain and 2.38e-03 C in skull (limit 0.1). Mechanical index 0.112
56	    at 79 kPa and 0.141 at the paper's bound of 100 kPa (limit 0.15). At the 148 kPa measured in free water it would
57	    be 0.209.
58	  deviations:
59	  - Arithmetic on the paper's printed parameters, not on the deposit.
60	  - The paper gives heat capacities per gram; they are multiplied by the densities it gives for tissue and bone
61	    (Methods, Ultrasound pressure/intensity mapping, 1028 and 2200 kg/m3).
62	- claim: fig3a-mua-time-locked
63	  outcome: not_reproduced
64	  notebook: reproduce_yu_2021.ipynb
65	  output: claim:fig3a-mua-time-locked
66	  assumed: true
67	  notes: In the first 50 ms bin no tFUS recording at PRF 1500 Hz rises above its pre-stimulus rate, and one of ten
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('executed/yu-2021/reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells']):
  if c['cell_type']=='code':
    print('#####',i,c['metadata'].get('tags'))
    for o in c['outputs']:
      print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bts4usztk.txt

Preview (first 2KB):
##### 1 None
FIGSHARE:14150336 version 2 10.6084/m9.figshare.14150336.v2
file 26670974 tFUS modulation in rat S1.zip MD5 listed 9273355423001a311e2d605ac5e9899d read 9273355423001a311e2d605ac5e9899d
1503 units from 135 recordings in 11 s

##### 3 ['sanity']
Files that are not recordings: ['Determine_Normalized_Spike_Rate.m', 'Read Me.pdf', 'README.txt', 'Stat_for_Normalized_Spike_Rate.R', 'tFUS/tFUS.csv']

Units by condition and label, and by PRF:
prf            30    300   1500  3000  4500
cond     type                              
SSHK_100 FSU     22    16    18    65    73
         RSU     23    26    32    60    51
SSHK_43  FSU     67    57    54    57    65
         RSU     29    47    44    59    46
tFUS     FSU     46    88    28    93    92
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c claims/yu-2021.yaml; grep -n "M[1-9]\b" claims/yu-2021.yaml | head -80; python tools/entry.py --help; ls schemas; ls -t attempts | head; grep -ln "round: 1" attempts/*.yaml | tail -3; cat questions/README.md questions/adams-2017.yaml
```

```
58850 claims/yu-2021.yaml
36:# Methods shared by the criteria, cited there as M1 to M7.
38:# M1. Response window. The spike rate is taken "during the sonication period (i.e., UD) of 67 ms"
41:# M2. Normalized rate (Figures 5 and 6). The rates were "normalized to the trail-specific
58:# M3. IP and AHP. IP is the duration "from onset to the re-crossing of baseline", AHP "from the end of
65:# M4. Cell classes. k-means on the IP and AHP durations, in MATLAB (Results, Rat somatosensory cortex,
73:# M5. Unit of analysis. Each unit under each PRF gives one value, and the five PRFs are independent
85:# M6. Tests, in R. Kruskal-Wallis over the five PRFs, significant at p < 0.05. The paper states no
94:# M7. ANOVA. Two-way ANOVA on the unit values with cell type (or another named factor), PRF level as a
101:# M2 to M4 are shown as variants. For the other claims each reading is run, as docs/protocol.md says.
270:  criterion: Classes by M3 and M4, counts as totals over the five PRFs (M5). Judged on the expected values.
284:  criterion: Rates in spikes/s during the UD (M1), one value per unit and PRF (M5), Kruskal-Wallis over the
285:    five PRFs (M6). Reproduced when p < 0.05. The chi-squared is reported beside the printed one.
302:  criterion: Post hoc tests as in M6 on the values of fig4b-rsu-prf-effect. Reproduced when both pairs have p
330:    spikes/s (M1, M5, M6). Reproduced when p is 0.05 or more, not reproduced when below. The group means
339:  criterion: No test is reported. Reproduced when the mean rate during the UD (M1), over all unit and PRF
373:  criterion: Two-way ANOVA (M7) on the rates in spikes/s of fig4b-rsu-prf-effect and fig4c-fsu-no-prf-effect.
375:    0.05, with the readings of M7 for the sums of squares. Reproduced when both hold, partially when one does.
396:  criterion: A claim of absence. Classes from the condition's own k-means (M3, M4), rates in spikes/s (M1),
397:    Kruskal-Wallis over the five PRFs (M5, M6). Reproduced when p is 0.05 or more and
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,110p claims/yu-2021.yaml; sed -n 440,680p claims/yu-2021.yaml
```

```
# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
# no figure was seen, and values shown only in panels are not recorded.
# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
# Code: the paper's Code availability places its code for the normalized spike rate in the same
# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
# data, which a reader may not open, so the code was NOT read. Other code is on request only.
# The quote checker does not find p = 9.3e-05 (Figure 6b, PRF 1500 against 3000 Hz), as the paper
# prints it "9.30 x 10-5"; confirmed by reading.
# The title and description of the record on Figshare (version 2) were read. They describe
# sorted units of 10 rats under isoflurane, five PRFs, in three conditions, tFUS at S1, SSHK 100%
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "bonferroni\|kruskal" paper/*.txt | cut -c1-1500; grep -n -i "code availab\|data availab\|source data" -A3 paper/*.txt | cut -c1-900; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def f(d,p=''):
  if isinstance(d,dict):
    if 'verifications' in d: print(json.dumps(d['verifications'],indent=1))
    for v in d.values(): f(v)
  elif isinstance(d,list):
    for v in d: f(v)
f(s)
E
grep -n "^verifications" -A45 attempts/zhuang-2025-01.yaml | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 50,400p executed/yu-2021/../../../dev/null; python - <<'E'
import json
n=json.load(open('executed/yu-2021/reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells']):
  if c['cell_type']=='code' and i in (8,9,10,11,13,22,25,43,46,49):
    print('#####',i,c['metadata'].get('tags'))
    for o in c['outputs']:
      print(''.join(o.get('text',''))[:3500])
E
```

```
sed: can't read executed/yu-2021/../../../dev/null: No such file or directory
##### 8 ['sanity']
184278 pairs of units of one animal. Largest shared fraction with trials shifted by one: 0.0062

Pairs from different recordings sharing more than 20% of the smaller unit's spikes:
cond_a    cond_b  
SSHK_100  SSHK_100     2
          SSHK_43     76
tFUS      tFUS         7
Pairs within one recording above 20%: 6

##### 9 ['finding-scaled-copies']
              SSHK_100 unit              SSHK_43 unit  before onset identical  ratio min  ratio max  same IP, AHP  spikes after (100)  spikes after (43)  same PRF     labels
   SSHK100_Animal1_PRF30 #3   SSHK43_Animal1_PRF30 #2                    True      1.125      1.125          True                1644               1481      True RSU to FSU
 SSHK100_Animal1_PRF3000 #8   SSHK43_Animal1_PRF30 #3                    True      1.125      1.125          True                1367               1230     False RSU to FSU
 SSHK100_Animal1_PRF4500 #2  SSHK43_Animal1_PRF300 #3                    True      1.125      1.125          True                2844               2584     False RSU to FSU
 SSHK100_Animal1_PRF4500 #3  SSHK43_Animal1_PRF300 #5                    True      1.125      1.125          True                2488               2284     False RSU to FSU
 SSHK100_Animal1_PRF4500 #5  SSHK43_Animal1_PRF300 #2                    True      1.125      1.125          True                1067                954     False RSU to FSU
 SSHK100_Animal2_PRF3000 #1  SSHK43_Animal2_PRF300 #0                    True      1.125      1.125          True                 981                871     False FSU to FSU
   SSHK100_Animal5_PRF30 #3  SSHK43_Animal5_PRF300 #6                    True      1.125      1.125          True               10000               9209     False FSU to FSU
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && which python uv; python -c "import scipy,sklearn,fsspec,aiohttp;print('ok')"; curl -sL -o d.zip https://ndownloader.figshare.com/files/26670974; md5sum d.zip; unzip -p d.zip Determine_Normalized_Spike_Rate.m; echo =====; unzip -p d.zip README.txt; echo =====; unzip -p d.zip Stat_for_Normalized_Spike_Rate.R; echo ====; unzip -p d.zip tFUS/tFUS.csv | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q -p 3.13 v && uv pip install -q -p v/bin/python -r $OLDPWD/entries/yu-2021/requirements.lock.txt 2>&1 | tail -3
cat > e1.py <<'E'
import sys,time; sys.path.insert(0,'entries/yu-2021')
import tfus,numpy as np,pandas as pd,zipfile,pickle
z=zipfile.ZipFile('d.zip'); t0=time.time(); u=tfus.load_units(z); u.to_pickle('u.pkl'); print(time.time()-t0)
fs=u.fs.iloc[0]; print(repr(fs))
def frac(d,tol=0.02):
    x=d*fs; return (np.abs(x-np.round(x))<tol).mean()
for c,g in u.groupby('cond',sort=False):
    P=[];Q=[];dP=[];dQ=[]
    for ts in g.trials:
        for t in ts:
            a=t[t<0];b=t[t>0]; P.append(a);Q.append(b);dP.append(np.diff(a));dQ.append(np.diff(b))
    print(c,[round(frac(np.concatenate(v)),4) for v in (P,Q,dP,dQ)],[len(np.concatenate(v)) for v in (P,Q)])
t=u.trials.iloc[0]
for k in range(3): print(t[k]*fs)
E
v/bin/python e1.py
```

```
10.209650039672852
np.float64(24414.0625)
SSHK_100 [np.float64(0.0668), np.float64(0.0369), np.float64(0.0661), np.float64(0.0367)] [1119476, 1257565]
SSHK_43 [np.float64(0.0542), np.float64(0.091), np.float64(0.054), np.float64(0.0901)] [1564633, 1538864]
tFUS [np.float64(0.0664), np.float64(0.0369), np.float64(0.0666), np.float64(0.037)] [1428663, 1671219]
[-1473.2        -1285.53333333 -1212.6        -1023.8
  -825.33333333  -647.33333333  -631.2         -624.93333333
  -616.4         -570.86666667  -269.86666667  -250.6
   192.2962963    253.40740741   260.37037037   418.07407407
   448.07407407   543.7037037    554.          1074.44444444
  1148.66666667]
[-1514.         -1508.4        -1427.93333333 -1390.6
 -1056.46666667  -966.6         -923.66666667  -866.26666667
  -828.4         -760.4         -597.06666667  -428.4
  -307.13333333  -208.06666667  -118.46666667   104.14814815
   154.51851852   158.           184.74074074   257.62962963
   283.33333333   295.03703704   643.55555556   841.92592593
   850.51851852   873.7037037   1384.51851852  1391.48148148]
[-1307.06666667  -262.8         -128.          -123.06666667
  -101.53333333   -99.06666667   -82.93333333   -63.66666667
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > e2.py <<'E'
import numpy as np,pandas as pd
from math import gcd
from functools import reduce
u=pd.read_pickle('u.pkl'); fs=u.fs.iloc[0]
def step(x):  # largest step (samples) of which all x are multiples, over candidates p/q
    best=[]
    for q in range(1,61):
        n=x*q; r=np.round(n)
        if np.abs(n-r).max()<1e-3:
            g=reduce(gcd,[int(v) for v in np.abs(r)]); return g,q,g/q
    return None
for c in ('tFUS','SSHK_100','SSHK_43'):
    g=u[u.cond==c]
    res={}
    for side in ('pre','post'):
        out=[]
        for ts in g.trials:
            x=np.concatenate(ts)[:]*fs; x=x[x<0] if side=='pre' else x[x>0]
            if len(x)>400: x=x[:400]
            s=step(x); out.append(None if s is None else (s[0],s[1]))
        print(c,side,pd.Series([str(o) for o in out]).value_counts().head(8).to_dict())
    p=np.concatenate([np.concatenate(t) for t in g.trials]); print('  range ms',p.min()*1e3,p.max()*1e3,'smallest |t|',np.abs(p[p<0]).min()*fs,p[p>0].min()*fs)
E
v/bin/python e2.py
```

```
tFUS pre {'None': 420, '(1, 15)': 172}
tFUS post {'None': 420, '(2, 27)': 172}
  range ms -66.66649600001017 66.6647703703732 smallest |t| 3.104408582051595e-11 1.7246714344731083e-11
SSHK_100 pre {'(1, 15)': 386}
SSHK_100 post {'(2, 27)': 386}
  range ms -66.66649600000508 66.66467555556686 smallest |t| 6.20881716410319e-11 0.07407407379812665
SSHK_43 pre {'(1, 15)': 235, '(2, 27)': 183, 'None': 107}
SSHK_43 post {'(1, 12)': 235, '(1, 10)': 183, 'None': 107}
  range ms -66.66649600001017 66.9984 smallest |t| 6.20881716410319e-11 0.0026041665114462376
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > e3.py <<'E'
import numpy as np,pandas as pd
u=pd.read_pickle('u.pkl'); fs=u.fs.iloc[0]
# score of step s (samples): |mean exp(2 pi i x/s)|; 1 when all x are multiples of s (up to an offset)
def sc(x,s): return abs(np.exp(2j*np.pi*x/s).mean())
def pick(x,cands):
    v={k:sc(x,s) for k,s in cands.items()}
    ok=[k for k in v if v[k]>0.95]
    return max(ok,key=lambda k:cands[k]) if ok else None
# window W ms before compression to 66.67 -> step .1*66.667/W samples; include wide scan
W=np.arange(40,301,1.0)
c0=u[u.cond=='tFUS']
rng=np.random.default_rng(0)
bad=[];
def allx(t,side):
    x=np.concatenate(t); x=x[x<0] if side=='pre' else x[x>0]; return x[:600]*fs
cp={f'{p}/{q}':p/q for q in range(5,61) for p in (1,2,3,4,5,7) if np.gcd(p,q)==1 and .02<p/q<.5}
for side in ('pre','post'):
    u[side+'s']=[pick(allx(t,side),cp) for t in u.trials]
print(u.groupby(['cond','pres','posts'],dropna=False).size())
n=u[(u.pres.isna())|(u.posts.isna())]
print(n.groupby(['cond','animal','prf']).size().unstack())
print(u.groupby('file')[['pres','posts']].nunique(dropna=False).max())
t=n.trials.iloc[0]; print(n.file.iloc[0]); print(np.round(t[0]*1e6,4)); print(t[0]*fs)
t=n.trials.iloc[-1]; print(n.file.iloc[-1]); print(np.round(t[0]*1e6,4)); print(t[0]*fs)
u.drop(columns='trials').to_pickle('s.pkl')
E
v/bin/python e3.py
```

```
Exit code 1
cond      pres  posts
SSHK_100  1/15  2/27     386
SSHK_43   1/15  1/12     292
          2/27  1/10     233
tFUS      1/15  2/27     592
dtype: int64
Empty DataFrame
Columns: []
Index: []
pres     1
posts    1
dtype: int64
Traceback (most recent call last):
  File "/tmp/claude-1001/w/e3.py", line 23, in <module>
    t=n.trials.iloc[0]; print(n.file.iloc[0]); print(np.round(t[0]*1e6,4)); print(t[0]*fs)
      ~~~~~~~~~~~~~^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/pandas/core/indexing.py", line 1342, in __getitem__
    return self._getitem_axis(maybe_callable, axis=axis)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > e4.py <<'E'
import sys; sys.path.insert(0,'entries/yu-2021')
import tfus,numpy as np,pandas as pd
from scipy import stats
u=pd.read_pickle('u.pkl'); fs=u.fs.iloc[0]
def sc(x,s): return abs(np.exp(2j*np.pi*x/s).mean())
x=[np.concatenate(t)*fs for t in u.trials]
u['g']=['43b' if c=='SSHK_43' and sc(v[v>0][:600],.1)>.95 else '43a' if c=='SSHK_43' else c for c,v in zip(u.cond,x)]
print(pd.crosstab(u.g,[u.type])); s=u[u.cond=='SSHK_43']
print(pd.crosstab([s.g,s.animal],s.prf).to_string()); print(pd.crosstab([s.g,s.type],s.prf).to_string())
A={'tFUS':(1.5,1.35),'SSHK_100':(1.5,1.35),'43a':(1.5,1.2),'43b':(1.35,1.0)}
u['ncorr']=[r.norm*A[r.g][0]/A[r.g][1] for r in u.itertuples()]
print('null ratio',{k:round(b/a,3) for k,(a,b) in A.items()})
print(u.groupby(['g','type']).norm.agg(['median','mean']).round(3), u.groupby(['g','type']).ncorr.agg(['median','mean']).round(3))
for c in tfus.CONDITIONS:
  for k in ('RSU','FSU'):
    m=u[(u.cond==c)&(u.type==k)]; a=tfus.kruskal_prf(m.norm,m.prf); b=tfus.kruskal_prf(m.ncorr,m.prf); print(c,k,a,b)
# step scan, evidence: peak of the interval distribution pre and post, 
for g,h in u.groupby('g'):
    r=[]
    for ts in h.trials:
        a=np.concatenate([np.diff(t[t<0]) for t in ts]); b=np.concatenate([np.diff(t[t>0]) for t in ts])
        if len(a)>200 and len(b)>200: r.append([np.percentile(a,1),np.percentile(b,1),np.percentile(a,.2),np.percentile(b,.2),a.min(),b.min()])
    r=np.array(r)*1e3
    print(g,len(r),'median ratio pre/post of 1st pct',np.median(r[:,0]/r[:,1]).round(3),' .2 pct',np.median(r[:,2]/r[:,3]).round(3),' min',np.median(r[:,4]/r[:,5]).round(3),'expected',A[g][1]/A[g][0],'min pre',r[:,4].min(), r[:,5].min(), 'med mins',np.median(r[:,4]),np.median(r[:,5]))
# rate either side of 0
    q=np.array([[sum(((t>-.01)&(t<0)).sum() for t in ts),sum(((t>0)&(t<.0045)).sum() for t in ts)*.01/.0045] for ts in h.trials]); print('  rate 4.5ms after/10ms before 0',(q.sum(0)[1]/q.sum(0)[0]).round(3), 'median', np.nanmedian(q[:,1]/q[:,0]).round(3))
u.drop(columns='trials').to_pickle('s.pkl')
E
v/bin/python e4.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > e5.py <<'E'
import sys,time; sys.path.insert(0,'entries/yu-2021')
import tfus,numpy as np,pandas as pd
from scipy import stats
u=pd.read_pickle('u.pkl')
# LOO
for c,k in (('tFUS','RSU'),('tFUS','FSU'),('SSHK_100','RSU'),('SSHK_100','FSU'),('SSHK_43','RSU'),('SSHK_43','FSU')):
    g=u[(u.cond==c)&(u.type==k)]; print(c,k,{a:float(f'{tfus.kruskal_prf(g[g.animal!=a].norm,g[g.animal!=a].prf).pvalue:.3g}') for a in sorted(g.animal.unique())})
g=u[(u.cond=='tFUS')&(u.type=='RSU')]
for col in('norm','norm_as_written'):
  for a,b in ((30,300),(30,1500),(30,3000),(30,4500),(300,4500),(1500,4500)):
    x,y=g[g.prf==a][col],g[g.prf==b][col]; print(col,a,b,[f'{stats.mannwhitneyu(y,x,alternative="greater",method=m).pvalue:.3g}' for m in('exact','asymptotic')])
# duplicates across animals: pre-onset spikes only, all pairs
from scipy import sparse
t0=time.time(); span=2*10**7
codes=[]
for ts in u.trials:
    k=np.repeat(np.arange(len(ts)),[len(x) for x in ts]);t=np.concatenate(ts); m=t<0
    codes.append(np.unique(np.round((t[m]+.067)*1e8).astype(np.int64)+k[m]*span))
n=np.array([len(c) for c in codes]); flat=np.concatenate(codes); row=np.repeat(np.arange(len(codes)),n)
v,inv=np.unique(flat,return_inverse=True); M=sparse.csr_matrix((np.ones(len(flat),np.float32),(row,inv)),shape=(len(codes),len(v)))
C=(M@M.T).toarray(); i,j=np.triu_indices(len(codes),1); f=C[i,j]/np.minimum(n[i],n[j])
an=u.animal.to_numpy(); d=an[i]!=an[j]; print('other-animal pairs',d.sum(),'max',f[d].max(),'>.2',(f[d]>.2).sum(),'same >.2',(f[~d]>.2).sum(),time.time()-t0)
fi=u.file.to_numpy(); w=(fi[i]==fi[j])&(f>.2); 
for a,b,q in zip(i[w],j[w],f[w]): print(fi[a],u.unit[a],u.unit[b],u.type[a],u.type[b],round(float(q),3),n[a],n[b])
E
v/bin/python e5.py
```

```
type      FSU  RSU
g                 
43a       178  114
43b       122  111
SSHK_100  194  192
tFUS      347  245
prf         30    300   1500  3000  4500
g   animal                              
43a 1          4     6     2     0     0
    2          3     1     4     0     0
    3          2     4     1     0     0
    4          4     7    11     0     0
    5          4     7     1     0     0
    6          7     0     8     0     0
    7          0     1     5     0     0
    8         15    12     2     0     0
    9         35    42    24     0     0
    10        22    18    40     0     0
43b 1          0     0     0     7     4
    2          0     0     0     3     1
[... 49 more lines not kept]
```

```
tFUS RSU {np.int64(1): 8.78e-08, np.int64(2): 8.82e-09, np.int64(4): 4.19e-08, np.int64(5): 5.38e-07, np.int64(6): 2.39e-08, np.int64(7): 2.66e-08, np.int64(8): 9.24e-08, np.int64(9): 1.53e-08, np.int64(10): 0.00052}
tFUS FSU {np.int64(1): 0.392, np.int64(2): 0.161, np.int64(3): 0.136, np.int64(4): 0.17, np.int64(5): 0.0373, np.int64(6): 0.0338, np.int64(7): 0.191, np.int64(8): 0.288, np.int64(9): 0.607, np.int64(10): 0.116}
SSHK_100 RSU {np.int64(1): 0.679, np.int64(2): 0.721, np.int64(3): 0.769, np.int64(4): 0.801, np.int64(5): 0.786, np.int64(6): 0.849, np.int64(7): 0.724, np.int64(8): 0.727, np.int64(9): 0.00257, np.int64(10): 0.775}
SSHK_100 FSU {np.int64(1): 0.0479, np.int64(2): 0.13, np.int64(3): 0.0807, np.int64(4): 0.109, np.int64(5): 0.0567, np.int64(6): 0.0815, np.int64(7): 0.18, np.int64(8): 0.0841, np.int64(9): 0.426, np.int64(10): 0.0398}
SSHK_43 RSU {np.int64(1): 0.0287, np.int64(2): 0.00583, np.int64(3): 0.0148, np.int64(4): 0.0033, np.int64(5): 0.0948, np.int64(6): 0.0298, np.int64(7): 0.0102, np.int64(8): 0.0138, np.int64(9): 0.0364, np.int64(10): 0.174}
SSHK_43 FSU {np.int64(1): 0.809, np.int64(2): 0.737, np.int64(3): 0.736, np.int64(4): 0.671, np.int64(5): 0.795, np.int64(6): 0.66, np.int64(7): 0.499, np.int64(8): 0.868, np.int64(9): 0.574, np.int64(10): 0.556}
norm 30 300 ['0.000746', '0.000835']
norm 30 1500 ['0.0016', '0.00178']
norm 30 3000 ['2.25e-05', '4.41e-05']
norm 30 4500 ['1.24e-09', '8.91e-09']
norm 300 4500 ['5.68e-06', '8.2e-06']
norm 1500 4500 ['0.00126', '0.0014']
norm_as_written 30 300 ['0.000706', '0.000792']
norm_as_written 30 1500 ['0.00166', '0.00184']
norm_as_written 30 3000 ['2.42e-05', '4.69e-05']
norm_as_written 30 4500 ['1.31e-09', '9.3e-09']
norm_as_written 300 4500 ['6.79e-06', '9.66e-06']
norm_as_written 1500 4500 ['0.00108', '0.0012']
other-animal pairs 944475 max 0.011904761904761904 >.2 0 same >.2 91 0.9681563377380371
SSHK43_Animal10_PRF1500 24 31 FSU FSU 0.294 8743 6582
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > e6.py <<'E'
import sys; sys.path.insert(0,'entries/yu-2021')
import tfus,numpy as np,pandas as pd
u=pd.read_pickle('u.pkl'); s=pd.read_pickle('s.pkl'); u['g']=s.g
A={'tFUS':(1.5,1.35),'SSHK_100':(1.5,1.35),'43a':(1.5,1.2),'43b':(1.35,1.0)}
u['rt']=[[np.r_[t[t<0]*A[g][0],t[t>=0]*A[g][1]] for t in ts] for g,ts in zip(u.g,u.trials)]
for w in (.05,.067):
    u[f'b{w}']=[np.mean([((t<0)&(t>=-w)).sum() for t in ts])/w for ts in u.rt]
    u[f'p{w}']=[np.mean([((t>0)&(t<w)).sum() for t in ts])/w for ts in u.rt]
u['ball']=[np.mean([(t<0).sum() for t in ts])/(A[g][0]*.2/3) for g,ts in zip(u.g,u.rt)]
cp=pd.read_pickle('cp.pkl') if False else None
pr=tfus.shared_spikes(u); m=pr.join(u.cond.rename('ca'),on='a').join(u.cond.rename('cb'),on='b'); copies=set(m[(m.ca=='SSHK_100')&(m.cb=='SSHK_43')&(m.shared>.2)].b); print(len(copies))
print(u[u.index.isin(copies)].g.value_counts().to_dict())
u['r67']=u['p0.067']/u['b0.067'].replace(0,np.nan); u['r67all']=u['p0.067']/u.ball
for c in tfus.CONDITIONS:
  for k in ('RSU','FSU'):
    g=u[(u.cond==c)&(u.type==k)]
    for v in ('r67','r67all'):
        a=tfus.kruskal_prf(g[v],g.prf); print(c,k,v,round(a.statistic,2),f'{a.pvalue:.3g}',g.groupby('prf')[v].mean().round(3).tolist(), 'undefined',g[v].isna().sum())
    if c=='SSHK_43':
        h=g[~g.index.isin(copies)]
        f=np.array([A[q][0]/A[q][1] for q in h.g]); print('  no copies: r67',tfus.kruskal_prf(h.r67,h.prf).pvalue,'scaled whole',tfus.kruskal_prf(h.norm*f,h.prf).pvalue)
        for q in ('43a','43b'):
            h=g[g.g==q]; import scipy.stats as st; gr=[x.norm.dropna() for _,x in h.groupby('prf')]; print('   within',q,h.prf.unique(),st.kruskal(*gr))
g=u[u.cond=='tFUS']; print('interaction',tfus.interaction(g.r67,g.type,g.prf)); g=g[g.type=='RSU']; print(tfus.posthoc(g.r67,g.prf))
ed=np.arange(-65,91,5)/1e3
for c in ('tFUS','SSHK_100','43a','43b'):
    h=u[(u.g==c)&(u.type=='RSU')]; q=np.array([np.histogram(np.concatenate(ts),ed)[0]/len(ts)/.005 for ts in h.rt]).mean(0); q/=q[:13].mean(); print(c,dict(zip((ed[:-1]*1e3).round().astype(int),q.round(2))))
for ex in (False,True):
  for c in tfus.CONDITIONS:
    for k in ('RSU','FSU'):
      g=u[(u.cond==c)&(u.type==k)&(~u.index.isin(copies) if ex else True)]
      o=[]
      for w in ('0.05','0.067'):
        m_,ci=tfus.mean_ci(g['p'+w]); o.append((round(m_,1),round(ci,1),round(g.ball.mean(),1),bool(m_-ci>g.ball.mean()), round((g['p'+w]/g.ball).median(),3)))
      f=[tfus.bin_counts(ts,0,.05).mean()/.05 for ts in g.trials]; m_,ci=tfus.mean_ci(f)
      print('nocopies' if ex else 'all',c,k,o,'| deposited',round(m_,1),round(ci,1),round(g.rate_pre.mean(),1),bool(m_-ci>g.rate_pre.mean()))
def pooled(c,a,p,w,ex=False,rest=True):
    g=u[(u.cond==c)&(u.animal==a)&(u.prf==p)&(~u.index.isin(copies) if ex else True)]
    if g.empty: return None
    n=g.n_trials.min(); col='rt' if rest else 'trials'; L=A[g.g.iloc[0]][0]*.2/3 if rest else .067
    b=sum(x[:n] for x in g.pre).mean()/L; m_,ci=tfus.mean_ci(sum(tfus.bin_counts(t[:n],0,w) for t in g[col])/w); return m_-ci>b,m_/b
for rest,ex in ((True,False),(True,True),(False,True)):
 for w in (.05,.067):
  for p in (1500,3000):
    pat=[];T={}
    for a in range(1,11):
        r={c:pooled(c,a,p,w,ex,rest) for c in tfus.CONDITIONS}; T[a]={c:'-' if v is None else f"{v[1]:.2f}{'*' if v[0] else ''}" for c,v in r.items()}
        sh=[v[0] for c,v in r.items() if c!='tFUS' and v is not None]
        if r['tFUS'] and r['tFUS'][0] and sh and not any(sh): pat.append(a)
    print('restored' if rest else 'deposited','nocopies' if ex else 'all',w,p,pat); print(pd.DataFrame(T).to_string()) if not ex else None
E
v/bin/python e6.py; date -u
```

```
76
{'43a': 76}
tFUS RSU r67 11.83 0.0186 [1.035, 1.104, 1.041, 1.097, 1.11] undefined 0
tFUS RSU r67all 5.47 0.242 [1.01, 1.037, 0.969, 1.005, 1.005] undefined 0
tFUS FSU r67 12.03 0.0171 [1.092, 1.14, 1.043, 1.054, 1.151] undefined 0
tFUS FSU r67all 13.65 0.00852 [1.095, 1.14, 1.041, 1.053, 1.155] undefined 0
SSHK_100 RSU r67 2.35 0.672 [1.335, 1.457, 1.362, 1.378, 1.339] undefined 0
SSHK_100 RSU r67all 2.6 0.626 [1.346, 1.472, 1.368, 1.388, 1.345] undefined 0
SSHK_100 FSU r67 9.16 0.0571 [1.389, 1.31, 1.178, 1.216, 1.228] undefined 0
SSHK_100 FSU r67all 8.79 0.0666 [1.398, 1.324, 1.187, 1.223, 1.241] undefined 0
SSHK_43 RSU r67 12.39 0.0147 [1.15, 1.156, 1.233, 1.199, 1.255] undefined 0
SSHK_43 RSU r67all 11.84 0.0186 [1.164, 1.17, 1.244, 1.201, 1.263] undefined 0
  no copies: r67 0.0023204020938402594 scaled whole 0.01672911948512937
   within 43a [1500   30  300] KruskalResult(statistic=np.float64(2.9756432613428387), pvalue=np.float64(0.22586413553789236))
   within 43b [3000 4500  300] KruskalResult(statistic=np.float64(10.554206749121988), pvalue=np.float64(0.0051072030417871495))
SSHK_43 FSU r67 3.79 0.435 [1.267, 1.275, 1.308, 1.328, 1.368] undefined 0
SSHK_43 FSU r67all 3.51 0.476 [1.275, 1.29, 1.321, 1.336, 1.373] undefined 0
  no copies: r67 0.006583063914174784 scaled whole 0.0003382335125689706
   within 43a [1500   30  300] KruskalResult(statistic=np.float64(1.2058414915106823), pvalue=np.float64(0.5472110354490538))
   within 43b [3000 4500] KruskalResult(statistic=np.float64(0.5051117474737339), pvalue=np.float64(0.4772626345126485))
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -o ".\{200\}\(rescal\|resampl\|time-lock\|\[-\?[−-]\?0\.\|100 ms\|90 ms\|80 ms\|pre-stimulus\|prestimulus\|peri-stimulus\).\{250\}" paper/*.txt | head -30; echo; echo =====BONF; grep -o -i ".\{350\}SSHK_\?.\{0,80\}Bonferroni.\{200\}\|.\{400\}with Bonferroni correction.\{150\}" paper/*.txt | head -12; grep -n -o "Source [dD]ata.\{300\}" paper/*.txt | head -5; grep -n -o ".\{100\}Offline Sorter.\{500\}" paper/*.txt | head -3; for x in 'https://www.nature.com/articles/s41467-021-22743-7' 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-22743-7/MediaObjects/41467_2021_22743_MOESM4_ESM.xlsx'; do curl -s -m 25 -o /dev/null -w "%{http_code} %{size_download} $x\n" "$x"; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def f(d):
  if isinstance(d,dict):
    if 'verifications' in d and 'items' in str(d['verifications'])[:400]: print(json.dumps(d['verifications'],indent=1)[:5000])
    for v in d.values(): f(v)
  elif isinstance(d,list):
    for v in d: f(v)
f(s)
E
F=$(grep -l "protocol: pilot-20" attempts/*.yaml | xargs grep -l "^verifications" | tail -1); echo $F; grep -n "^verifications" -A40 $F | cut -c1-400
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > e7.py <<'E'
import numpy as np,pandas as pd
u=pd.read_pickle('u.pkl'); g=pd.read_pickle('s.pkl').g
A={'tFUS':(1.5,1.35),'SSHK_100':(1.5,1.35),'43a':(1.5,1.2),'43b':(1.35,1.0)}
r=[]
for q,ts in zip(g,u.trials):
    a,b=A[q]; d=np.concatenate([np.r_[np.diff(t[t<0])*a,np.diff(t[t>0])*b] for t in ts]); r.append(((d<.001).mean(),d.min()*1e3,np.mean([(t<0).sum() for t in ts])/(a*.2/3)))
r=np.array(r); print((r[:,0]>.01).sum(),pd.Series(r[:,0]).groupby([u.cond,u.type]).median().round(3).to_dict(),r[:,1].min(),np.median(r[:,2]),(r[:,2]>50).sum())
E
v/bin/python e7.py
```

```
1502 {('SSHK_100', 'FSU'): 0.098, ('SSHK_100', 'RSU'): 0.162, ('SSHK_43', 'FSU'): 0.154, ('SSHK_43', 'RSU'): 0.175, ('tFUS', 'FSU'): 0.083, ('tFUS', 'RSU'): 0.264} 0.13516799999998413 49.94035785288269 751
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'PY'
import json,uuid,re
H='entries/yu-2021/tfus.py'; s=open(H).read()
s=s.replace('''  approximation with continuity correction, which is what R's wilcox.test does.
"""''','''  approximation with continuity correction, which is what R's wilcox.test does.
- Time scales (`time_scales`, `restore`): measured on the deposited times, not taken from the paper, which
  says nothing of them. The ratio of the scales before and after onset is measured. Their absolute size
  assumes that unscaled times are multiples of 0.1 sample, the coarsest step found in the deposit (assumption,
  used only for variants).
"""''')
s+='''

STEPS = {"1/15": 1 / 15, "2/27": 2 / 27, "1/12": 1 / 12, "1/10": 1 / 10}  # samples


def time_step(times, fs):
    """The largest of STEPS of which the times are all multiples, or None. The score |mean exp(2 pi i t / step)|
    is 1 for multiples of the step and near 0 for times that are not."""
    x = np.asarray(times)[:1000] * fs
    fits = [k for k, step in STEPS.items() if abs(np.exp(2j * np.pi * x / step).mean()) > 0.95]
    return max(fits, key=STEPS.get) if fits else None


def time_scales(units):
    """The time step before and after onset of every unit, in samples."""
    out = []
    for r in units.itertuples():
        t = np.concatenate(r.trials)
        out.append((time_step(t[t < 0], r.fs), time_step(t[t > 0], r.fs)))
    return pd.DataFrame(out, index=units.index, columns=["step_pre", "step_post"])


def restore(units):
    """Adds the trials with both sides of onset put back on a 0.1 sample step, the factors, the duration before
    onset this gives, and normalized rates on restored time: `r_all` uses the same spikes as the deposited
    code with restored durations, `r_67` the first 67 ms after onset against all the time before it, `r_67_67`
    the first 67 ms after onset against the last 67 ms before it."""
    a = 0.1 / units.step_pre.map(STEPS)
    b = 0.1 / units.step_post.map(STEPS)
    units["up_pre"], units["up_post"] = a, b
    units["restored"] = [[np.where(t < 0, t * x, t * y) for t in ts] for ts, x, y in zip(units.trials, a, b)]
    units["span_pre"] = a * 0.2 / 3  # the deposited times before onset end at -66.67 ms
    units["restored_pre"] = [p.mean() / w for p, w in zip(units.pre, units.span_pre)]
    first = np.array([bin_counts(ts, 0, WINDOW).mean() / WINDOW for ts in units.restored])
    last = np.array([bin_counts(ts, -WINDOW, 0).mean() / WINDOW for ts in units.restored])
    units["r_all"] = units.norm * a / b
    units["r_67"] = first / units.restored_pre
    units["r_67_67"] = first / np.where(last > 0, last, np.nan)
    return units


def shared_across_animals(units):
    """The largest fraction of one unit's spikes before onset found at the same time in the same trial of a unit
    of another animal, and the number of pairs of units compared."""
    span, codes = 2 * 10**7, []
    for ts in units.trials:
        t, k = np.concatenate(ts), np.repeat(np.arange(len(ts)), [len(x) for x in ts])
        codes.append(np.unique(np.round((t[t < 0] + WINDOW) * 1e8).astype(np.int64) + k[t < 0] * span))
    n = np.array([len(c) for c in codes])
    values, column = np.unique(np.concatenate(codes), return_inverse=True)
    m = sparse.csr_matrix((np.ones(len(column), np.float32), (np.repeat(np.arange(len(n)), n), column)), shape=(len(n), len(values)))
    i, j = np.triu_indices(len(n), 1)
    other = units.animal.to_numpy()[i] != units.animal.to_numpy()[j]
    i, j = i[other], j[other]
    return ((m @ m.T).toarray()[i, j] / np.minimum(n[i], n[j])).max(), len(i)
'''
open(H,'w').write(s)

N='entries/yu-2021/reproduce_yu_2021.ipynb'; n=json.load(open(N)); C=n['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def rep(i,a,b):
    t=src(i); assert t.count(a)==1,(i,a,t.count(a)); put(i,t.replace(a,b))
def code(t,tag=None): return {'cell_type':'code','id':uuid.uuid4().hex[:8],'metadata':{'tags':[tag]} if tag else {},'execution_count':None,'outputs':[],'source':t.splitlines(True)}
def md(t): return {'cell_type':'markdown','id':uuid.uuid4().hex[:8],'metadata':{},'source':t.splitlines(True)}

# per-animal p
rep(16,'''    p = [tfus.kruskal_prf(g[g.animal != a].norm, g[g.animal != a].prf).pvalue for a in sorted(g.animal.unique())]
    print(f"p with one animal left out: {min(p):.3g} to {max(p):.3g}")
''','''    p = {int(a): tfus.kruskal_prf(g[g.animal != a].norm, g[g.animal != a].prf).pvalue for a in sorted(g.animal.unique())}
    print(f"p with one animal left out: {min(p.values()):.3g} to {max(p.values()):.3g}; by the animal left out:", {a: f"{v:.3g}" for a, v in p.items()})


RESTORED = {"r_all": "same spikes, restored durations", "r_67": "first 67 restored ms / all before", "r_67_67": "first 67 / last 67 restored ms"}


def on_restored_time(g, label):
    print(f"{label}, on restored time (variants):")
    for v, name in RESTORED.items():
        k = tfus.kruskal_prf(g[v], g.prf)
        print(f"  {name:35s} n = {g[v].notna().sum()}, chi2 {k.statistic:5.2f}, p = {k.pvalue:.3g}; means by PRF {g.groupby('prf')[v].mean().round(3).tolist()}")
''')
for i,c,k in ((22,'tFUS','RSU'),(28,'tFUS','FSU'),(37,'SSHK_100','RSU'),(40,'SSHK_100','FSU')):
    put(i,src(i).rstrip('\n')+f'\non_restored_time(units[(units.cond == "{c}") & (units.type == "{k}")], "{c} {k}s")')
put(25,src(25).rstrip('\n')+'''
print("\\nBy the exact test and by the normal approximation (R uses the exact one when both groups have fewer than 50 values and no ties):")
for a, b in PRINTED:
    x, y = g[g.prf == a].norm, g[g.prf == b].norm
    e, n = (stats.mannwhitneyu(y, x, alternative="greater", method=m).pvalue for m in ("exact", "asymptotic"))
    print(f"  {a} vs {b}: n = {len(x)}, {len(y)}; exact {e:.3g}, approximation {n:.3g}, printed {PRINTED[(a, b)]:.3g}")
for v, name in RESTORED.items():
    q = tfus.posthoc(g[v], g.prf)
    print(f"Restored time, {name}: {sum(q[k] < 0.005 for k in PRINTED)} of 6 listed pairs below 0.005; 30 vs 4500 p = {q[(30, 4500)]:.3g}")''')
put(31,src(31).rstrip('\n')+'''
for v, name in RESTORED.items():
    f, q = tfus.interaction(g[v], g.type, g.prf)
    print(f"Restored time, {name}: F = {f:.2f}, p = {q:.3g}")''')
put(43,src(43).rstrip('\n')+'''
    k = tfus.kruskal_prf(units[(units.cond == "SSHK_43") & (units.type == kind)].norm, units[(units.cond == "SSHK_43") & (units.type == kind)].prf).pvalue
    print(f"p times 2 (two tests at 43%): {min(1, 2 * k):.3g}; times 4 (four tests of Figure 5e to 5h): {min(1, 4 * k):.3g}")
    on_restored_time(units[(units.cond == "SSHK_43") & (units.type == kind)], f"SSHK_43 {kind}s")
    on_restored_time(h, f"SSHK_43 {kind}s without the rescaled copies")''')
put(46,src(46).rstrip('\n')+'''

print("\\nMean over units (b) without the 76 copies, and on restored time (rates per restored second):")
rows = []
for cond in tfus.CONDITIONS:
    for kind in ("RSU", "FSU"):
        g = units[(units.cond == cond) & (units.type == kind)]
        row = {"condition": cond, "class": kind}
        for name, h in (("", g), (", no copies", g[~g.index.isin(link.b)])):
            for scale, col, before in (("deposited", "trials", h.rate_pre), ("restored", "restored", h.restored_pre)):
                for high in (tfus.BIN, tfus.WINDOW):
                    m, c = tfus.mean_ci([tfus.bin_counts(ts, 0, high).mean() / high for ts in h[col]])
                    row[f"{scale} {high * 1000:.0f} ms{name}"] = f"{m:.1f} +/- {c:.1f} vs {before.mean():.1f}{' *' if m - c > before.mean() else ''}"
        rows.append(row)
print(pd.DataFrame(rows).set_index(["condition", "class"]).T.to_string())
print("* the interval lies above the rate before onset")''')
put(49,src(49).rstrip('\n')+'''


def pooled_restored(cond, animal, prf, high, drop):
    g = units[(units.cond == cond) & (units.animal == animal) & (units.prf == prf) & ~units.index.isin(drop)]
    if g.empty:
        return None
    n = g.n_trials.min()
    before = sum(p[:n] for p in g.pre).mean() / g.span_pre.iloc[0]
    m, c = tfus.mean_ci(sum(tfus.bin_counts(ts[:n], 0, high) for ts in g.restored) / high)
    return m - c > before, m / before


def pooled_deposited(cond, animal, prf, high, drop):
    g = units[(units.cond == cond) & (units.animal == animal) & (units.prf == prf) & ~units.index.isin(drop)]
    if g.empty:
        return None
    n = g.n_trials.min()
    m, c = tfus.mean_ci(sum(tfus.bin_counts(ts[:n], 0, high) for ts in g.trials) / high)
    before = sum(p[:n] for p in g.pre).mean() / tfus.WINDOW
    return m - c > before, m / before


print("\\nAnimals with a rise under tFUS, and those of them with none under the shank shams they have:")
for scale, f, drop in (("deposited time, no copies", pooled_deposited, link.b), ("restored time", pooled_restored, []), ("restored time, no copies", pooled_restored, link.b)):
    for high in (tfus.BIN, tfus.WINDOW):
        for prf in (1500, 3000):
            rise, only = [], []
            for animal in range(1, 11):
                r = {c: f(c, animal, prf, high, drop) for c in tfus.CONDITIONS}
                shams = [v[0] for c, v in r.items() if c != "tFUS" and v is not None]
                if r["tFUS"][0]:
                    rise.append(animal)
                    if shams and not any(shams):
                        only.append(animal)
            print(f"  {scale:26s} {high * 1000:.0f} ms, PRF {prf}: {rise}; {only}")''')

new_after={}
new_after[4]=[md('''### The deposited code and README

Printed in full, as the normalized rate, its window and the tests are taken from them.'''),
code('''for name in ("Determine_Normalized_Spike_Rate.m", "Stat_for_Normalized_Spike_Rate.R", "README.txt"):
    print(f"===== {name}")
    print("\\n".join(line.rstrip() for line in archive.read(name).decode("utf-8", "replace").splitlines() if line.strip()))'''),
md('''The MATLAB script counts the spikes before and after time 0 in each trial, divides each by 0.067 s, and never clears `np_rate`
and `SD_rate`. The R script tests each class and condition with `kruskal.test`, with no correction. It names `wilcox.test`
without its tail or correction, and has no ANOVA, so the open points of M6 and M7 stay open. The README gives times
within 67 ms of onset and mentions no change of the time axis.''')]
new_after[10]=[code('''# Copies filed under another animal, and pairs within one recording.
largest, compared = tfus.shared_across_animals(units)
print(f"Units of different animals: {compared} pairs, largest shared fraction of spikes before onset {largest:.4f}")
inside = pairs[(pairs.file_a == pairs.file_b) & (pairs.shared > 0.2)]
print("Pairs within one recording sharing more than 20%:")
print(inside[["file_a", "unit_a", "unit_b", "type_a", "type_b", "shared"]].round(3).to_string(index=False))''')]
new_after[12]=[md('''No unit shares spikes with a unit of another animal. Six pairs within a recording share more than 20% of
their spikes, which can happen when a sorter splits one neuron in two or puts one spike in two units. The next cells ask
where the factor 1.125 comes from.'''),
code('''# The step of the spike times, in samples of 1/24414.0625 s, before and after onset.
units[["step_pre", "step_post"]] = tfus.time_scales(units)
on_grid = {}
for cond in tfus.CONDITIONS:
    t = np.concatenate([x for ts in units[units.cond == cond].trials for x in ts]) * units.fs.iloc[0]
    on_grid[cond] = [round(float((np.abs(x - np.round(x)) < 0.02).mean()), 3) for x in (t[t < 0], t[t > 0])]
print("Fraction of times within 0.02 of a whole sample, before and after onset (0.04 for times at random):", on_grid)
print("\\nUnits by the largest step that divides their times (samples):")
print(units.groupby(["cond", "step_pre", "step_post"], dropna=False).size().to_string())
print("Recordings with more than one pair of steps:", (units.groupby("file")[["step_pre", "step_post"]].nunique(dropna=False).max(axis=1) > 1).sum())

print("\\nIf each side was scaled by one factor, intervals and rates on the two sides differ by the ratio of the steps:")
rows = []
for (cond, a, b), g in units.groupby(["cond", "step_pre", "step_post"]):
    low = np.array([[min((np.diff(t[t < 0]).min() for t in ts if (t < 0).sum() > 1), default=np.nan), min((np.diff(t[t > 0]).min() for t in ts if (t > 0).sum() > 1), default=np.nan)] for ts in g.trials]) * 1000
    near = np.array([[tfus.bin_counts(ts, -0.010, 0).sum() / 10, tfus.bin_counts(ts, 0, 0.0045).sum() / 4.5] for ts in g.trials]).sum(0)
    rows.append({"condition": cond, "steps": f"{a}, {b}", "ratio of steps": round(tfus.STEPS[a] / tfus.STEPS[b], 3), "shortest interval before (ms)": round(np.nanmedian(low[:, 0]), 4),
                 "after": round(np.nanmedian(low[:, 1]), 4), "ratio": round(np.nanmedian(low[:, 0] / low[:, 1]), 3), "rate 0 to 4.5 ms / rate -10 to 0 ms": round(near[1] / near[0], 3),
                 "shortest, restored": round(np.nanmedian(low[:, 0]) * 0.1 / tfus.STEPS[a], 4)})
print(pd.DataFrame(rows).to_string(index=False))
s = units[units.cond == "SSHK_43"]
print("\\nSSHK_43 units by steps and PRF:")
print(pd.crosstab([s.step_pre, s.step_post], s.prf).to_string())
print("Recordings at 30 to 1500 Hz with the steps of 3000 and 4500 Hz:", s[(s.prf < 3000) & (s.step_post == "1/10")].file.unique().tolist())''','finding-time-scales'),
md('''The spike times are not on the sampling grid. Before and after onset they are multiples of different steps, one pair of steps
per recording. Two measures that do not use the steps agree with them. The shortest interval between spikes and the rate on the two
sides of time 0 both change at onset by the ratio of the steps. So the time axis was scaled by one factor before onset and by another
after it, and the deposited code, which divides both counts by 67 ms, gives a unit that does not respond a normalized rate of 0.9 (tFUS and SSHK_100),
0.8 or 0.741 (SSHK_43), not 1.

In tFUS and SSHK_100 the factor is the same in every recording, so tests between PRFs with this rate do not change. In SSHK_43 it goes
with PRF. All recordings at 3000 and 4500 Hz have 0.741, and all but one at 30 to 1500 Hz have 0.8.

The ratios are measured. The absolute scale is not. If unscaled times are multiples of 0.1 sample, the windows were 100 ms before
and 90 ms after onset (tFUS, SSHK_100), 100 and 80 ms, or 90 and 67 ms (SSHK_43), and the shortest interval is the same
0.135 ms everywhere. The factor 1.125 of the copies is then 90/80. "Restored time" below uses this scale,
as a variant. The outcomes stay on the deposited times, as the deposited code takes them.'''),
code('''tfus.restore(units)
edges_r = np.arange(-65, 91, 5) / 1000
groups = units[units.type == "RSU"].groupby(["cond", "step_pre", "step_post"])
restored = pd.DataFrame({f"{c} ({a}, {b})": np.array([np.histogram(np.concatenate(ts), edges_r)[0] / len(ts) / 0.005 for ts in g.restored]).mean(0) for (c, a, b), g in groups},
                        index=np.round(edges_r[:-1] * 1000).astype(int))
restored = restored / restored[restored.index < 0].mean()
print("RSUs on restored time, 5 ms bins, rate relative to its mean before onset (SSHK_43 ends at 80 or 67 ms):")
print(restored[restored.index >= -10].round(2).T.to_string())
for name, x in restored.items():
    x = x[x.index >= 0]
    print(f"{name}: first bin 10% above the mean before onset at {x.index[x > 1.1][0]} ms; largest {x.max():.2f} at {x.idxmax()} ms")
print("Units with more than 1% of intervals below 1 ms on restored time:", sum(np.concatenate([np.diff(t) for t in ts]).__lt__(0.001).mean() > 0.01 for ts in units.restored), "of", len(units))
print(f"Rate before onset on restored time: median {units.restored_pre.median():.1f} spikes/s")''','finding-response-latency-restored'),
md('''On restored time the three groups of SSHK recordings respond at the same delay, which supports the scale. The tFUS response
still comes much later, from 60 ms, close to the end of the 67 ms of ultrasound.''')]
out=[]
for i,c in enumerate(C):
    out.append(c); out+=new_after.get(i,[])
n['cells']=out
json.dump(n,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
PY
git show HEAD:entries/yu-2021/reproduce_yu_2021.ipynb | head -c 300; tail -c 20 entries/yu-2021/reproduce_yu_2021.ipynb | xxd | tail -1
python $TMPDIR/w/edit.py && time python tools/entry.py run entries/yu-2021 2>&1 | tail -15
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "2bbb9689",
   "metadata": {},
   "source": [
    "# Reproducing Yu et al. (2021) from FIGSHARE:14150336\n",
    "\n",
    "Paper: Yu K, Niu X, Krook-Magnuson E, He B (2021). Intrinsic functional neuron-type selectivity of\n",
    "transcranial 00000010: 350a 7d0a                                5.}.
[31mAttributeError[39m                            Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[16][39m[32m, line 6[39m
[32m      2[39m print(readings([33m"tFUS"[39m, [33m"RSU"[39m).to_string(index=[38;5;28;01mFalse[39;00m))
[32m      3[39m print([33m"\n"[39m, group_means([33m"tFUS"[39m, [33m"RSU"[39m).to_string())
[32m      4[39m by_animal([33m"tFUS"[39m, [33m"RSU"[39m)
[32m      5[39m g = units[(units.cond == [33m"tFUS"[39m) & (units.type == [33m"RSU"[39m)]
[32m----> [39m[32m6[39m shared = set(t.a) | set(t.b)
[32m      7[39m k = tfus.kruskal_prf(g[~g.index.isin(shared)].norm, g[~g.index.isin(shared)].prf)
[32m      8[39m print(f"Without the units that share spikes across recordings ({g.index.isin(shared).sum()} RSUs): chi2 {k.statistic:.2f}, p = {k.pvalue:.3g}")
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/yu-2021/reproduce_yu_2021.ipynb'; s=open(p).read()
a='    t = np.concatenate([x for ts in units[units.cond == cond].trials for x in ts]) * units.fs.iloc[0]\\n'
assert s.count(a)==1; s=s.replace(a,a.replace('    t = ','    grid = '))
b='for x in (t[t < 0], t[t > 0])]'
assert s.count(b)==1; s=s.replace(b,'for x in (grid[grid < 0], grid[grid > 0])]')
open(p,'w').write(s)
E
time python tools/entry.py run entries/yu-2021 2>&1 | tail -15
cat > $TMPDIR/w/show.py <<'E'
import json,sys
n=json.load(open('executed/yu-2021/reproduce_yu_2021.ipynb')); want=sys.argv[1:]
for i,c in enumerate(n['cells']):
  if c['cell_type']=='code':
    tg=c['metadata'].get('tags') or []; s=''.join(c['source'])
    if any(w in ' '.join(tg)+s[:200] for w in want):
      print('#####',i,tg)
      for o in c['outputs']: print(''.join(o.get('text',''))[-7000:])
E
python $TMPDIR/w/show.py "Copies filed" finding-time finding-response-latency-restored claim:fig5 claim:supp6ad claim:fig3a "started:"
```

```
<persisted-output>
Output too large (35.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bugu9ojdr.txt

Preview (first 2KB):
Installed kernelspec registry-yu-2021 in executed/yu-2021/.venv/share/jupyter/kernels/registry-yu-2021
pass  reproduce_yu_2021.ipynb  (74 s)

real	1m16.281s
user	1m12.781s
sys	0m2.191s
##### 14 []
Units of different animals: 944475 pairs, largest shared fraction of spikes before onset 0.0119
Pairs within one recording sharing more than 20%:
                 file_a  unit_a  unit_b type_a type_b  shared
   tFUS_Animal7_PRF4500       8      10    RSU    RSU   0.204
   tFUS_Animal7_PRF4500       9      11    RSU    RSU   0.206
    tFUS_Animal8_PRF300      16      20    RSU    RSU   0.259
  SSHK43_Animal9_PRF300      12      24    FSU    FSU   0.202
SSHK43_Animal10_PRF1500      24      31    FSU    FSU   0.256
   tFUS_Animal10_PRF300      36      40    RSU    RSU   0.328
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58d4c13d-82b4-40bf-a65b-12f260744ee6/tool-results/bugu9ojdr.txt | grep -v "ratio per trial\|ratio of means\|script as written\|^[0-9]\+ \+[0-9.]\+ (" | cut -c1-420 | head -230
```

```
prf                 30    300   1500  3000  4500
step_pre step_post                              
1/15     1/12         96    98    98     0     0
2/27     1/10          0     6     0   116   111
Recordings at 30 to 1500 Hz with the steps of 3000 and 4500 Hz: ['SSHK43_Animal6_PRF300']

##### 20 ['finding-response-latency-restored']
RSUs on restored time, 5 ms bins, rate relative to its mean before onset (SSHK_43 ends at 80 or 67 ms):
                        -10   -5     0     5     10    15    20    25    30    35    40    45    50    55    60    65    70    75    80    85
SSHK_100 (1/15, 2/27)  1.00  1.00  0.99  1.06  1.42  1.85  1.80  1.50  1.48  1.41  1.34  1.31  1.20  1.18  1.16  1.09  1.06  1.05  1.03  1.04
SSHK_43 (1/15, 1/12)   1.02  1.01  1.01  1.04  1.23  1.49  1.47  1.28  1.21  1.19  1.14  1.13  1.10  1.09  1.06  1.14  1.23  1.12  0.00  0.00
SSHK_43 (2/27, 1/10)   1.03  1.01  1.00  1.06  1.31  1.65  1.63  1.37  1.30  1.26  1.19  1.16  1.12  1.09  1.08  0.44  0.00  0.00  0.00  0.00
tFUS (1/15, 2/27)      1.01  1.00  1.01  0.99  1.00  1.04  1.00  1.03  1.03  1.02  1.05  1.04  1.07  1.07  1.32  2.24  3.26  3.20  3.11  2.62
SSHK_100 (1/15, 2/27): first bin 10% above the mean before onset at 10 ms; largest 1.85 at 15 ms
SSHK_43 (1/15, 1/12): first bin 10% above the mean before onset at 10 ms; largest 1.49 at 15 ms
SSHK_43 (2/27, 1/10): first bin 10% above the mean before onset at 10 ms; largest 1.65 at 15 ms
tFUS (1/15, 2/27): first bin 10% above the mean before onset at 60 ms; largest 3.26 at 70 ms

Units with more than 1% of intervals below 1 ms on restored time: 1502 of 1503
Rate before onset on restored time: median 49.9 spikes/s
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/w/show.py claim:fig5gh | tail -14 | cut -c1-300; python $TMPDIR/w/show.py claim:supp6ad claim:fig3a "started:" | sed -n '/without the 76/,/lies above/p;/^Animals with/,$p'; ls -a executed/yu-2021; git status --short | grep -v '^??'; grep -rn "critical\b" tools/entry.py | head; grep -n "finding-" tools/entry.py | head; ls questions | grep -i yu; date -u
```

```
9        1.0 (29)  1.0 (35)   1.1 (17)  1.12 (13)  1.06 (30)
10      1.13 (15)  1.17 (5)  1.06 (25)  1.01 (25)   1.13 (4)
p with one animal left out: 0.499 to 0.868; by the animal left out: {1: '0.809', 2: '0.737', 3: '0.736', 4: '0.671', 5: '0.795', 6: '0.66', 7: '0.499', 8: '0.868', 9: '0.574', 10: '0.556'}
Without the rescaled copies (241 units): chi2 7.34, p = 0.119; script as written 7.40, p = 0.116
p times 2 (two tests at 43%): 1; times 4 (four tests of Figure 5e to 5h): 1
SSHK_43 FSUs, on restored time (variants):
  same spikes, restored durations     n = 300, chi2  8.52, p = 0.0744; means by PRF [1.242, 1.259, 1.283, 1.343, 1.379]
  first 67 restored ms / all before   n = 300, chi2  3.51, p = 0.477; means by PRF [1.275, 1.29, 1.321, 1.336, 1.373]
  first 67 / last 67 restored ms      n = 300, chi2  3.80, p = 0.433; means by PRF [1.267, 1.275, 1.308, 1.328, 1.368]
SSHK_43 FSUs without the rescaled copies, on restored time (variants):
  same spikes, restored durations     n = 241, chi2 20.86, p = 0.000338; means by PRF [1.167, 1.227, 1.288, 1.343, 1.379]
  first 67 restored ms / all before   n = 241, chi2 14.87, p = 0.00497; means by PRF [1.188, 1.25, 1.326, 1.336, 1.373]
  first 67 / last 67 restored ms      n = 241, chi2 14.26, p = 0.0065; means by PRF [1.183, 1.238, 1.312, 1.328, 1.368]

Mean over units (b) without the 76 copies, and on restored time (rates per restored second):

condition                                     tFUS                                         SSHK_100                                         SSHK_43                        
class                                          RSU                     FSU                      RSU                     FSU                     RSU                     FSU
deposited 50 ms               60.7 +/- 6.4 vs 64.2    87.1 +/- 5.4 vs 86.4  108.4 +/- 9.4 vs 88.1 *  97.1 +/- 7.6 vs 84.1 *    93.6 +/- 8.0 vs 96.3    92.7 +/- 7.2 vs 88.3
deposited 67 ms             86.9 +/- 7.6 vs 64.2 *    90.6 +/- 5.5 vs 86
[... 51 more lines not kept]
```

**Agent**

Everything runs clean and the outcomes hold. Next I'm rewriting the conclusions, summary, README, attempt record and reader question to match the new numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/text.py <<'PY'
import json
N='entries/yu-2021/reproduce_yu_2021.ipynb'; n=json.load(open(N)); C=n['cells']
def find(p):
    k=[c for c in C if c['cell_type']=='markdown' and p in ''.join(c['source'])]; assert len(k)==1,(p,len(k)); return k[0]
def rep(p,a,b):
    c=find(p); t=''.join(c['source']); assert t.count(a)==1,(a,t.count(a)); c['source']=t.replace(a,b).splitlines(True)
def setm(p,t): find(p)['source']=t.splitlines(True)
def add(p,t): c=find(p); c['source']=(''.join(c['source']).rstrip('\n')+t).splitlines(True)

add('The files hold no stimulus record, so the onset','''
These are the deposited times. The section on the scale of the time axis below shows that they were scaled, and repeats this on restored time.''')
rep('The files hold no stimulus record, so the onset','Under tFUS the rate is below\nbaseline for the first 45 ms and then rises','In deposited time the rate under tFUS is below\nbaseline for the first 45 ms and then rises')
rep('Unrelated trains share at most','are probably not single neurons.','are probably not single neurons. That limits what any result on\nRSUs and FSUs says about cell types, also where the numbers are reproduced.')
rep("The script's closing comment describes",'''The claims
file makes the formula of the script the main reading (M2). It is applied here as the script's comment
describes it, to each unit's own trials, and the script as written is shown as a variant.''','''The claims
file makes the formula of the script the main reading (M2). It is applied here as the script's comment
describes it, to each unit's own trials, because the paper normalizes to a "trail-specific baseline" (Discussion, Study
limitation, paragraph 1) and the leftover trials belong to other units. This is a choice (assumption). The paper's numbers were
probably made with the script as written, which gives the printed 8.39 for the FSUs of SSHK_100, and tFUS.csv gives the printed 6.16
for the FSUs of tFUS. Both results are given wherever they differ.''')
setm('**Result: reproduced.** The deposited labels give 245','''**Result: reproduced.** The deposited labels give 245 RSUs and 347 FSUs, the paper's counts. The labels are the authors' own result, so
that match only shows that the deposit is the paper's data. The independent evidence is k-means on the deposited durations, which gives 244 and 348
unscaled and 255 and 337 z-scored, both within tolerance and the same under all five seeds. The unscaled
clusters agree with the labels for 99.8% of units, which suggests that this is how the paper made them.''')
setm('**Result: reproduced.** Chi-squared is 42.00','''**Result: reproduced.** Chi-squared is 42.00, p = 1.67e-08, against 42.02 and 1.65e-08. The effect has p < 0.05 under
all 15 readings (largest p 0.0317), with any one animal left out (largest p 0.00052, without animal 10), and without the 13 units
that share spikes across recordings. Animal 10 gives 94 of the 245 RSUs.

What the effect means depends on the scale of the time axis. On restored time the deposited window ends at 90 ms, not 67 ms,
and most of the tFUS response comes after 60 ms. With the first 67 restored ms alone p is 0.242 against all the time before onset
and 0.0186 against the last 67 ms before it, and the group means are 0.969 to 1.110. This rests on the assumed absolute scale and does not change the outcome.''')
setm('**Result: reproduced.** All six listed pairs','''**Result: reproduced.** All six listed pairs have p < 0.005 with the higher rate at the higher PRF, and the p-values
are close to the printed ones, five of them within 15%. The sixth, 30 against 3000 Hz, is 2.25e-05 by the exact test and 4.41e-05 by the normal
approximation, against 4.84e-05 printed, so the choice of test explains most of that gap. The four pairs the legend does not list are above 0.005. This rests on
reading the printed values as uncorrected (p1), which the match supports. If they were multiplied by ten and
held to the same threshold (p2), three of six would pass. With z-scored k-means five of six pass, and with the ratio
per trial one of six. With the first 67 ms of restored time none of the six passes.''')
setm('**Result: reproduced.** Chi-squared is 6.01','''**Result: reproduced.** Chi-squared is 6.01, p = 0.199, against 6.16 and 0.19. The group means run from 1.010 to 1.068. No
reading of the claims file gives p below 0.16. The absence is fragile. Without animal 5 p is 0.0373 and without animal 6 it is 0.0338, and with the first 67 ms of
restored time it is 0.00842 or 0.017.''')
setm('**Result: reproduced.** The interaction has F','''**Result: reproduced.** The interaction has F = 9.37, p = 2.4e-07, against 4.09e-07, and stays below 0.05 with any one
animal left out (largest p 0.00015). It holds with either window and any class definition. With the ratio per trial, which the
paper's script does not use, p is 0.0842 to 0.171. With the first 67 ms of restored time there is no interaction (p = 0.331 and 0.377), so
it comes from the late part of the deposited window.''')
setm('**Result: reproduced.** The deposited labels give exactly','''**Result: reproduced.** The deposited labels give exactly the paper's counts, as they are the authors' own. The independent evidence is unscaled k-means, which gives 191 and 195, and
228 and 297, within tolerance under all five seeds. z-scored k-means fails at both levels (212 and 174, 83 and 442). The outcome
rests on the labels and the unscaled distance, which agree for 99.7% and 99.4% of units. 76 of the 525 SSHK_43 units
are SSHK_100 units on another time scale, so the 525 are not all independent recordings.''')
setm('**Result: reproduced.** Chi-squared is 2.01','''**Result: reproduced.** Chi-squared is 2.01, p = 0.733, against 1.99 and 0.74. No reading gives p below 0.278, and on restored time p is 0.626 or more. The group
means run from 1.149 to 1.231. The absence depends on one animal. Without animal 9, which gives 77 of the 192 RSUs, p is 0.00257. Without any other it is 0.679 or more.''')
setm('**Result: reproduced.** Chi-squared is 8.41','''**Result: reproduced.** Chi-squared is 8.41, p = 0.0778, against 8.39 and 0.078. No reading gives p below 0.0695. The group means run from
1.031 to 1.172, highest at 30 Hz. This is borderline. Without animal 10 p is 0.0398 and without animal 1 it is 0.0479, and on restored time it is
0.0571 to 0.0778.''')
setm('**Result: partially reproduced.**','''**Result: partially reproduced.** On each unit's own trials FSUs show no effect of PRF (chi-squared 2.02, p = 0.731) and RSUs do (11.50, p = 0.0215), though the
RSU group means differ little (0.894 to 0.998) and do not rise with PRF. With the deposited script as written, which the paper probably used, p is 0.382 for RSUs and
0.802 for FSUs, and the claim would be reproduced. The outcome rests on the choice of own trials (assumption).

This is not good evidence for or against an effect of PRF at 43%.

- Without the 76 copies neither class shows an effect (p = 0.14 and 0.119).
- With one animal left out the RSU p runs from 0.0033 to 0.174.
- The legend of Figure 5e to 5h names a Bonferroni correction. Times two the RSU p is 0.043, times four 0.0861.
- The recordings at 3000 and 4500 Hz are on another time scale than nearly all the others, which alone changes the normalized rate with PRF. With restored durations
  p is 0.0316 for RSUs and 0.0744 for FSUs, which gives the same outcome. Without the copies as well it is 0.0167 and 0.000338, an effect in both classes.''')
setm('**Result: not reproduced.** By the mean over units (b)','''**Result: not reproduced.** By the mean over units (b), RSUs do not rise in the first 50 ms bin under tFUS (60.7 +/- 6.4 against 64.2
spikes/s) and do rise under SSHK_100 (108.4 +/- 9.4 against 88.1). By the best unit (a) every condition has a unit
that rises. Over the whole 67 ms RSUs rise under tFUS (86.9 +/- 7.6, 1.494 times baseline), but also under SSHK_100 (101.9
+/- 8.6, 1.172 times). Leaving out the 76 copies changes none of this.

In deposited time SSHK_43 shows no rise in either window, but its time axis lowers the rate after onset against the rate before it. On restored time SSHK_43 RSUs
rise in the first 50 ms (85.5 +/- 7.3 against 67.6), as SSHK_100 RSUs do (84.2 +/- 7.4 against 59.0), and tFUS RSUs do not (42.3 +/- 4.6 against 43.0). The claim fails
on either scale.''')
setm('**Result: not reproduced.** At PRF 1500 Hz no tFUS','''**Result: not reproduced.** At PRF 1500 Hz no tFUS recording rises in the first 50 ms bin, and at 3000 Hz one of ten does (animal 2, 1.06
times baseline), with its two shank shams flat. The outcome depends on the bin, because in deposited time the tFUS
response comes after 45 ms. Over the whole 67 ms the pattern appears in animals 2, 6 and 7 at 1500 Hz and in animal
2 at 3000 Hz, so one animal shows it at both. These results are the same without the 76 copies. On restored time no animal shows the pattern at both PRFs in either window. The SFLP and SSKF shams could not be tested.''')
rep('## Summary','''- 76 of 525 SSHK_43 units are SSHK_100 units with the times after onset multiplied by 1.125.''','''- Spike times before and after onset were scaled by different factors, and in SSHK_43 the factors go with PRF.
- 76 of 525 SSHK_43 units are SSHK_100 units with the times after onset multiplied by 1.125.''')
rep('## Summary','- tFUS responses start at 45 ms and SSHK_100 responses at 5 ms.','- tFUS responses start at 45 ms and SSHK_100 responses at 5 ms in deposited time, at 60 and 10 ms in restored time.')
rep('## Summary','''"Assumption" marks an outcome''','''The results of absence (fig5b, fig5e, fig5f) each turn into p < 0.05 when one particular animal is left out. The effects in fig5a and fig5c come
mostly from the end of the deposited window, which on the restored scale lies after the ultrasound. Units are treated as independent, as in
the paper, though they come from ten animals that contribute unevenly.

"Assumption" marks an outcome''')
rep('## Summary',"script mixes in trials of earlier units. The tests","script mixes in trials of earlier units. Results on restored time are variants and decide no outcome. The tests")
json.dump(n,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')

R='entries/yu-2021/README.md'; s=open(R).read()
a='spikes shared\nbetween units, intervals between spikes, and the deposited script against the deposited table.'
assert a in s
s=s.replace(a,'spikes shared\nbetween units, intervals between spikes, the step and scale of the time axis, and the deposited script against the deposited\ntable. The spike times before and after onset turned out to be on different scales; results on a restored scale are shown as\nvariants and decide no outcome.')
s=s.replace('It takes under a minute.','It takes about a minute.')
s=s.replace('classes, the tests, and the comparison of spike trains between units.','classes, the tests, the comparison of spike trains between units, and the scale of the time axis.')
open(R,'w').write(s)
PY
python $TMPDIR/w/text.py; grep -n "runtime" entries/yu-2021/entry.yaml; sed -i 's/runtime_minutes: 1$/runtime_minutes: 2/' entries/yu-2021/entry.yaml; tail -12 entries/yu-2021/README.md; python -c "import ruamel.yaml" ; grep -n '"measured"' -A12 schemas/attempt.schema.json | head -20
```

```
16:  runtime_minutes: 1

Checks made on the data: file MD5, unit counts by condition and label, animals and recordings present, spike
time range and order, units of IP and AHP, sampling rate, trials per unit, response after onset, spikes shared
between units, intervals between spikes, the step and scale of the time axis, and the deposited script against the deposited
table. The spike times before and after onset turned out to be on different scales; results on a restored scale are shown as
variants and decide no outcome. The problems
they found, the reasons for each outcome and the differences from the paper's method are in
[`attempts/yu-2021-01.yaml`](../../attempts/yu-2021-01.yaml).

- `reproduce_yu_2021.ipynb`: the analysis. It takes about a minute.
- `tfus.py`: loading the deposit, the normalized rate as described and as the script computes it, k-means
  classes, the tests, the comparison of spike trains between units, and the scale of the time axis.
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ruamel.yaml
ModuleNotFoundError: No module named 'ruamel'
286:          "measured": {
287-            "description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.",
288-            "oneOf": [
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/each turn into p < 0.05 when one particular animal is left out/each turn into p < 0.05 when some single animal is left out/' entries/yu-2021/reproduce_yu_2021.ipynb
cat > $TMPDIR/w/rec.py <<'PY'
import yaml,re
P='attempts/yu-2021-01.yaml'; raw=open(P).read(); d=yaml.safe_load(raw)
O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def n(c,a,b=None):
    if b is None: O[c]['notes']=O[c]['notes'].rstrip()+' '+a
    else:
        assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
RT=("Variants on restored time put the spike times before and after onset back on one scale, taken as multiples of 0.1 sample "
    "(assumption, measured in the cell finding-time-scales). They decide no outcome.")
n('fig5ab-unit-classes','The labels are the authors\' own result, so k-means on the deposited durations is the independent evidence.')
n('fig5a-rsu-prf-effect','On restored time the deposited window ends at 90 ms and most of the tFUS response comes after 60 ms. With the first 67 restored ms p is 0.242 against all the time before onset and 0.0186 against the last 67 ms before it.')
n('fig5a-rsu-posthoc','are within 15% of the printed values.' if 'are within 15% of the printed values.' in O['fig5a-rsu-posthoc']['notes'] else 'five are within 15% of the printed values.','are within 15% of the printed values. The sixth, 30 against 3000 Hz, is 4.41e-05 by the normal approximation (printed 4.84e-05), which explains most of its gap.')
n('fig5a-rsu-posthoc','Question for the paper','With the first 67 ms of restored time none of the six passes. Question for the paper')
n('fig5b-fsu-no-prf-effect','The absence is fragile. p is 0.0373 without animal 5 and 0.0338 without animal 6, and 0.00842 or 0.017 with the first 67 ms of restored time.')
n('fig5c-interaction','With the first 67 ms of restored time there is no interaction (p = 0.331 and 0.377).')
n('fig5eg-sshk-unit-classes','The labels are the authors\' own result, so unscaled k-means is the independent evidence.') if False else n('fig5eg-sshk-unit-classes','Question for the paper','The labels are the authors\' own result, so unscaled k-means is the independent evidence. Question for the paper')
n('fig5e-sshk100-rsu-no-effect','so the absence depends on which animals are included.','so the absence depends on one animal, number 9, which gives 77 of the 192 RSUs (without any other p is 0.679 or more). On restored time p is 0.626 or more.')
n('fig5f-sshk100-fsu-no-effect','This is borderline. p is 0.0398 without animal 10 and 0.0479 without animal 1. On restored time it is 0.0571 to 0.0778.')
n('fig5gh-sshk43-no-effect','The evidence for an effect at 43% is weak.','The legend of Figure 5e to 5h names a Bonferroni correction, and the RSU p times two is 0.043 and times four 0.0861. The recordings at 3000 and 4500 Hz are on another time scale than nearly all the others, which alone changes the rate with PRF. With restored durations p is 0.0316 (RSU) and 0.0744 (FSU), the same outcome, and without the copies as well 0.0167 and 0.000338. This is not good evidence for or against an effect at 43%.')
n('fig5gh-sshk43-no-effect','gives p = 0.382, and the claim would then be reproduced.','gives p = 0.382 (FSU 0.802), and the claim would then be reproduced. The paper probably used that script, as its values match the printed 8.39 (SSHK 100% FSU) and tFUS.csv gives the printed 6.16.')
O['fig5gh-sshk43-no-effect']['deviations'][1]=('Assumed that the formula the script\'s comment describes is the intended method, not the script\'s leftover trials, as the paper normalizes to the '
 '"trail-specific baseline" (Discussion, Study limitation, paragraph 1) and the leftover trials belong to other units.')
n('supp6ad-firing-only-with-tfus','Question for the paper','Leaving out the 76 copies changes none of this. On restored time SSHK 43% RSUs rise in the first 50 ms too (85.5 +/- 7.3 against 67.6), SSHK 100% RSUs rise (84.2 +/- 7.4 against 59.0) and tFUS RSUs do not (42.3 +/- 4.6 against 43.0). Question for the paper')
n('fig3a-mua-time-locked','Question for the paper','The same animals show the pattern without the 76 copies. On restored time none shows it at both PRFs in either window. Question for the paper')
for c in ('fig5a-rsu-prf-effect','fig5a-rsu-posthoc','fig5b-fsu-no-prf-effect','fig5c-interaction','fig5e-sshk100-rsu-no-effect','fig5f-sshk100-fsu-no-effect','fig5gh-sshk43-no-effect','supp6ad-firing-only-with-tfus','fig3a-mua-time-locked'):
    O[c]['deviations'].append(RT)

F[0]['statement']=F[0]['statement'].replace('and nothing in the files says so.','and nothing in the files says so. The factor equals the ratio of the time scales of the two groups of files (see the finding on time scales).')
assert 'time scales of the two' in F[0]['statement']
F[2]['statement']+=' Undoing the scaling of the time axis leaves 1502 units above 1%, a shortest interval of 0.135 ms and a median rate of 49.9 spikes/s.'
F[3]['statement']+=' Scaling of the time axis does not explain it. On restored time the rise starts at 60 ms under tFUS and at 10 ms under SSHK_100 and SSHK_43.'
F.append({'kind':'other','about':'data','severity':'critical','statement':
 'The spike times before and after onset are on different time scales in every file, and the README, which gives times within 67 ms of onset, does not say so. Each recording has one time step before onset and a larger one after it, with a ratio '
 'of 0.9 (all tFUS and SSHK_100), 0.8 (292 SSHK_43 units) or 0.741 (233 SSHK_43 units). The shortest interval between spikes and the firing rate both change at time 0 by the same ratio. A unit that does not respond '
 'then has a normalized rate of 0.9, 0.8 or 0.741 by the deposited code, not 1. In SSHK_43 the scale goes with PRF (0.741 in all recordings at 3000 and 4500 Hz, 0.8 in all but one at 30 to 1500 Hz), so rates cannot be compared across PRFs as they are. '
 'The ratios are measured. The absolute scale is not known. Steps of 0.1 sample would mean windows of 100 ms before onset and 90 or 80 ms after it, or 90 and 67 ms, squeezed into 67 ms.',
 'notebook':'reproduce_yu_2021.ipynb','output':'finding-time-scales','versions':['1','2']})
F.append({'kind':'methods_unavailable','statement':
 'Neither the paper nor the README says that spike times were rescaled. What windows around onset were recorded, by what factors were the times before and after onset scaled, and why do the factors differ between SSHK_43 recordings? If the windows were 100 and 90 ms, '
 'most of the tFUS response in Figure 5a comes after 60 ms, close to the end of the 67 ms of ultrasound.','notebook':'reproduce_yu_2021.ipynb','output':'finding-response-latency-restored'})

res=[]
def r(c,out,reason,resp='No change.',ag=True): res.append({'claim':c,'agrees':ag,'outcome':out,'reason':reason,'response':resp})
DM='blocked'
V={
'fig5ab-unit-classes':('reproduced','Deposited labels give 245/347. Unscaled k-means gives 244/348 and z-scored gives 255/337, all within tolerance (cell 19). (Problem 6) Matching counts from the deposited labels is circular, because the labels are the authors\' own result. The independent evidence is the unscaled k-means, which agrees.','The conclusion now says that the labels are the authors\' own and that k-means is the independent evidence.'),
'fig5a-rsu-prf-effect':('reproduced','Chi-squared = 42.00, p = 1.67e-08, against 42.02 and 1.65e-08 printed. p < 0.05 in all 15 readings and with any one animal left out (cell 21).','Added p for each animal left out, and variants on restored time (see the new finding on time scales), which the conclusion states.'),
'fig5a-rsu-posthoc':('reproduced','All six listed pairs have p < 0.005 in the stated direction (cell 23). The uncorrected p-values nearly match the printed ones (0.000835 against 0.000842), so the printed values are uncorrected and reading p1 applies. Ratio-per-trial readings give only 1 of 6 pairs, but the deposited code rules them out (M2). It could not check the 30 against 3000 Hz p (2.25e-05 against 4.84e-05 printed), and asked for the exact and the asymptotic value.','Both are now printed for the six pairs. The normal approximation gives 4.41e-05 for 30 against 3000 Hz, so the method explains most of the gap.'),
'fig5b-fsu-no-prf-effect':('reproduced','Chi-squared = 6.01, p = 0.199. No reading falls below 0.05 (cell 25). With one animal left out, p goes as low as 0.034. (Problem 7) The leave-one-animal-out ranges show that the absence results for fig5b, fig5e and fig5f are fragile, and the conclusions should say so.','The conclusion says the absence is fragile and names the animals (5 and 6). p for each animal left out is printed.'),
'fig5c-interaction':('reproduced','F = 9.37, p = 2.4e-07 (cell 27). The ratio-per-trial readings give p = 0.084 to 0.17, but they are not the code\'s formula.','No change of outcome. Added the variants on restored time.'),
'fig5eg-sshk-unit-classes':('reproduced','Labels give 192/194 and 225/300. Unscaled k-means gives 191/195 and 228/297 (cell 29). Z-scored k-means fails, 83/442 at 43%, and 212/174 at 100%, just outside tolerance. M4 makes the labels decisive. 76 of the 525 units at 43% are not independent recordings. (Problem 6) The z-scored failure at 43% should be stated.','The conclusion states the z-scored failure at both levels, that the labels are the authors\' own, and that the 525 units are not all independent recordings.'),
'fig5e-sshk100-rsu-no-effect':('reproduced','Chi-squared = 2.01, p = 0.733, and every reading is 0.05 or more (cell 31). With one animal left out, p goes as low as 0.0026. (Problem 7) The absence result is fragile, and the conclusion should say so.','The conclusion says the absence depends on animal 9, and p for each animal left out is printed.'),
'fig5f-sshk100-fsu-no-effect':('reproduced','Chi-squared = 8.41, p = 0.078, against 8.39 and 0.078 printed (cell 33). This is borderline, as with one animal left out p goes as low as 0.040.','The conclusion says it is borderline and names the animals (10 and 1).'),
'fig5gh-sshk43-no-effect':('partially_reproduced','On each unit\'s own trials, RSUs give p = 0.0215 and FSUs p = 0.731 (cell 35). The outcome depends on problem 1, as the script as written gives RSU p = 0.382, which would be "reproduced". Without the 76 copies, p is 0.14 and 0.119. (Problem 1) Using each unit\'s own trials is the sounder measure, and the choice is disclosed. It is still the author\'s choice, and it alone moves fig5gh from reproduced to partially reproduced. The paper probably used the script as written. The conclusion should state both results. (Problem 2) Fig5gh should not be read as good evidence for or against a PRF effect at 43%. (Problem 10) The Figure 5 legend says the Kruskal-Wallis tests for panels e to h were "with Bonferroni correction", which the claims file does not mention.','Outcome kept. The conclusion states both results, that the paper probably used the script as written, why each unit\'s own trials are used, and that this is not good evidence either way. The RSU p times two and times four is printed, and the Bonferroni wording is asked of a reader in questions/yu-2021.yaml. The new check of the time scales shows that in SSHK_43 the scale goes with PRF. With restored durations the outcome is the same (RSU p = 0.0316, FSU 0.0744).'),
'supp6ad-firing-only-with-tfus':('not_reproduced','Under deciding reading (b), tFUS RSUs do not rise in the first 50 ms (60.7 +/- 6.4 against 64.2), while SSHK_100 RSUs do (108.4 +/- 9.4 against 88.1). Over 67 ms tFUS rises, but so does SSHK_100, so the claim fails there too (cell 37). (Problem 5) The result is not repeated without the 76 copies, though SSHK_100 and tFUS already decide the outcome.','Added the test without the copies and on restored time. The claim fails in each.'),
'fig3a-mua-time-locked':('not_reproduced','SSHK part only. In the criterion\'s bin no tFUS recording rises at 1500 Hz and only animal 2 does at 3000 Hz. SSHK_100 rises in several animals (cell 39). This depends on the bin, as over 67 ms animal 2 shows the pattern at both PRFs. SFLP and SSKF are untestable. (Problem 3) The conclusion must state the dependence. The late onset under tFUS is reported but not explained. (Problem 5) The result is not repeated without the 76 copies.','The conclusion states the dependence on the bin. Added the result without the copies (the same animals) and on restored time (no animal at both PRFs). The scaling of the time axis does not explain the late onset, which is at 60 ms on restored time against 10 ms under SSHK. It stays open.'),
'arf-range':('not_reproduced','Eq. 6 gives 1.12 nN and 169 nN, against 10.9 nN and 1.65 uN, about 9.7 times lower (cell 41). The ratio of highest to lowest agrees (150.7 against 151.4), which suggests a scale error. Supplementary Table 1 was not available.','No change.'),
'safety-low-mi-and-heating':('reproduced','The temperature rise is 1.7e-4 C in brain and 2.4e-3 C in skull. The mechanical index is 0.112 at 79 kPa and 0.141 at the paper\'s 100 kPa bound (cell 43).','No change.')}
B={}
def b(ids,t):
    for i in ids.split(): B[i]=t
b('fig2-pressure-field fig2de-simulated-field','There are no hydrophone scans or simulations. 20 log10(79/148) = -5.45 dB agrees with the printed -5.5 dB, but that only checks the paper against itself.')
b('fig3cd-example-rsu fig3fg-example-fsu supp5-fsu-spiking-pattern','No part can be tested. The Figure 3 units are from ketamine rats, and no deposited unit has 478 trials (cell 3).')
b('supp4-rsu-bursting-peak','No part can be tested. For supp4, the SFLP and SSKF shams are absent.')
b('fig4a-unit-classes fig4b-rsu-prf-effect fig4b-rsu-posthoc fig4b-rsu-rate-rises-with-prf fig4c-fsu-no-prf-effect fig4c-fsu-higher-rate fsu-no-decrease-30-to-300 ketamine-two-way-anova fig4de-sflp-no-prf-effect fig4fg-sskf-no-prf-effect fig4h-tfus-above-sham','No part can be tested. There are no ketamine/xylazine recordings.')
b('three-way-anova-anesthesia supp6i-rsu-prf-and-anesthesia','No part can be tested. Only the isoflurane half exists, and the test needs both.')
b('supp6eh-sshk28-13-no-effect','No part can be tested. The 28% and 13% levels are absent.')
b('fig6b-rsu-prf-effect-constant-dc fig6b-rsu-posthoc-constant-dc fig6c-fsu-no-prf-effect-constant-dc fig6d-interaction-constant-dc fig6ef-sskf-no-effect-constant-dc','No part can be tested. There are no constant duty cycle recordings.')
b('tbd-comparison-rsu tbd-comparison-fsu','No part can be tested. Only the Figure 5 half exists.')
b('fig7c-pv-camkii-waveforms fig7d-pv-prefer-30hz fig7e-camkii-prefer-300hz','No part can be tested. There are no mouse data.')
b('supp2-a1-not-activated supp2d-supp3-lfp-is-neural supp8-faster-recovery supp9-10-deafened-animals supp12-no-tissue-damage','No part can be tested. There are no A1, LFP, recovery, deafened-animal or histology data.')
for o in d['outcomes']:
    c=o['claim']
    if c in V: r(c,*V[c])
    else: r(c,'blocked',B[c])
    assert res[-1]['outcome']==o['outcome'],c
assert len(res)==48
d['verifications']=[{'date':'2026-12-26','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':'The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file. The verifier queried the Figshare API for the file list of version 2 and tested the helpers on synthetic data. Its report is transcripts/yu-2021/verifier-1-report.md, and the cell numbers are those of the notebook it was given.','results':res}]
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=115))

open('questions/yu-2021.yaml','w').write('''# Questions from attempt yu-2021-01 (author revision after verifier round 1, 2026-12-26) about the
# claims file claims/yu-2021.yaml. Asked under docs/protocol.md, "Hand over for verification", on a
# point the verifier reported. The attempt applied the criterion as written.
dataset: figshare:14150336
paper: doi:10.1038/s41467-021-22743-7
questions:
- claim: fig5gh-sshk43-no-effect
  asked: 2026-12-26
  question: The legend of Figure 5e to 5h says the Kruskal-Wallis tests of these panels were made "with
    Bonferroni correction for multiple comparisons". The claims file does not mention it, and M6 judges each
    Kruskal-Wallis test at p < 0.05 uncorrected. Should the criterion name a corrected reading, and over how
    many tests (the two classes at 43%, or the four panels e to h)?
  passage: Figure 5e to 5h legend, "with statistical comparisons made through Kruskal–Wallis one-way
    ANOVA on ranks with Bonferroni correction for multiple comparisons". Against a correction of the printed
    values, chi-squared 1.99 and 8.39 with 4 degrees of freedom give the printed p of 0.74 and 0.078 without
    one (Results, Rat somatosensory cortex, paragraph 8).
  why: At 43% the RSUs give p = 0.0215 on each unit's own trials. Times two it is 0.043 and the claim stays
    partially reproduced. Times four it is 0.0861 and the claim would be reproduced.
''')
PY
python $TMPDIR/w/rec.py && git diff --stat && git diff attempts | grep '^-' | head -60; (time python tools/entry.py all entries/yu-2021) 2>&1 | tail -12; head -8 questions/yuan-2025.yaml
```

```
attempts/yu-2021-01.yaml                | 815 ++++++++++++++++++++++----------
 entries/yu-2021/README.md               |   8 +-
 entries/yu-2021/entry.yaml              |   2 +-
 entries/yu-2021/reproduce_yu_2021.ipynb | 339 +++++++++++--
 entries/yu-2021/tfus.py                 |  59 +++
 5 files changed, 938 insertions(+), 285 deletions(-)
--- a/attempts/yu-2021-01.yaml
-  notes: The hydrophone scans are not in the deposit. The paper's Data availability offers other data on request.
-    It also names a Source Data file, which could not be fetched here (the journal's site answered 503, and Europe
-    PMC could not be reached), so what it holds is not known.
-  notes: The CT images and the simulation are not in the deposit. The paper's Data availability offers other data
-    on request. It also names a Source Data file, which could not be fetched here (the journal's site answered 503,
-    and Europe PMC could not be reached), so what it holds is not known.
-    values. The ratio of highest to lowest agrees (150.7 against 151.4). Supplementary Table 1, which lists the
-    values, was not available and could explain the factor.
-  - Arithmetic on the paper's printed parameters (Methods, Ultrasound-induced acoustic radiation force; Table 1),
-    not on the deposit.
-  - The supplement was not supplied, and the journal's site answered 503 when it was tried on 2026-12-26, so it
-    was not read.
-  notes: Temperature rise per trial 1.72e-04 C in brain and 2.38e-03 C in skull (limit 0.1). Mechanical index 0.112
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,subprocess
raw=subprocess.check_output(['git','show','HEAD:attempts/yu-2021-01.yaml'],text=True); d=yaml.safe_load(raw)
for w in range(100,130):
    if yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==raw: print('width',w); P='attempts/yu-2021-01.yaml'; e=yaml.safe_load(open(P)); open(P,'w').write(yaml.safe_dump(e,sort_keys=False,allow_unicode=True,width=w)); break
e=yaml.safe_load(open('attempts/yu-2021-01.yaml'))
o={x['claim']:x for x in d['outcomes']}
print([x['claim'] for x in e['outcomes'] if x['outcome']!=o[x['claim']]['outcome']])
for c in ('fig5a-rsu-posthoc','fig5gh-sshk43-no-effect'): print([x['notes'] for x in e['outcomes'] if x['claim']==c][0],'\n')
E
git diff --stat; grep -n "—\|\brather\b" attempts/yu-2021-01.yaml questions/yu-2021.yaml entries/yu-2021/README.md entries/yu-2021/tfus.py; grep -n "—\|\brather\b" entries/yu-2021/*.ipynb
python tools/entry.py check entries/yu-2021 | tail -3
python - <<'E'
import json
a=json.load(open('executed/yu-2021/reproduce_yu_2021.ipynb'))
for i,c in enumerate(a['cells']):
    for o in c.get('outputs',[]):
        if o.get('output_type')=='error' or o.get('name')=='stderr': print(i,str(o)[:300])
    if 'finding-time-scales' in (c['metadata'].get('tags') or []): print(''.join(''.join(o.get('text','')) for o in c['outputs'])[:2600])
    if c['cell_type']=='code' and 'archive.read(name).decode' in ''.join(c['source']): print(len(''.join(''.join(o.get('text','')) for o in c['outputs'])))
E
ls tests | head; git status --short | grep -v "^?? \."
```

```
width 110
[]
Uncorrected one-tailed p for the six listed pairs is 0.000835 (30 against 300 Hz), 0.0016 (30, 1500), 2.25e-05 (30, 3000), 8.91e-09 (30, 4500), 8.2e-06 (300, 4500) and 0.0014 (1500, 4500), all below 0.005; five are within 15% of the printed values. The sixth, 30 against 3000 Hz, is 4.41e-05 by the normal approximation (printed 4.84e-05), which explains most of its gap. The other four pairs have p from 0.0232 to 0.319. If the p-values are multiplied by ten and held to 0.005 (reading p2), three of six pass, which would be partially reproduced. z-scored classes give five of six and the ratio per trial one of six. With the first 67 ms of restored time none of the six passes. Question for the paper's authors. Are the printed post hoc p-values before or after the Bonferroni correction? The legend says 'with Bonferroni correction' and sets its first star at p < 0.005, which is 0.05/10. 

FSUs show no effect (chi-squared 2.02, p = 0.731). RSUs do (11.50, p = 0.0215), with group means of 0.894 to 0.998 that do not rise with PRF. The RSU outcome depends on the calculation. The deposited script as written, which adds trials of earlier units, gives p = 0.382 (FSU 0.802), and the claim would then be reproduced. The paper probably used that script, as its values match the printed 8.39 (SSHK 100% FSU) and tFUS.csv gives the printed 6.16. Without the 76 rescaled copies of 100% units neither class shows an effect (RSU p = 0.14, FSU p = 0.119). With one animal left out the RSU p runs from 0.0033 to 0.174. The legend of Figure 5e to 5h names a Bonferroni correction, and the RSU p times two is 0.043 and times four 0.0861. The recordings at 3000 and 4500 Hz are on another time scale than nearly all the others, which alone changes the rate with PRF. With restored durations p is 0.0316 (RSU) and 0.0744 (FSU), the same outcome, and without the copies as well 0.0167 and 0.000338. This is not good evidence for or against an effect at 43%. Question for the paper's authors. Were t
[... 50 more lines not kept]
```

**Agent**

I've revised `yu-2021-01` after verifier round 1. No outcome changed, but following up one of the verifier's requests turned up a new, serious problem in the dataset. The entry re-ran with `tools/entry.py all`: 0 errors, notebook passed in 74 s.

## Outcomes
The verifier agreed with all 48 outcomes, and that is recorded claim by claim under `verifications`: 9 reproduced, 1 partially reproduced, 3 not reproduced, 35 blocked.

`fig5gh-sshk43-no-effect` stays partially reproduced. Its conclusion now gives both results: regular-spiking units (RSUs) have p = 0.0215 on each unit's own trials and 0.382 with the deposited script as written. It also says this is not good evidence either way.

## New critical finding
The verifier asked whether other spike times had been rescaled. They had, in every file:
- **What is wrong:** times before and after onset are on different scales, with a ratio of 0.9, 0.8 or 0.741. The shortest intervals and the firing rate both shift at time 0 by about the same ratio.
- **Effect on SSHK_43:** the scale goes with pulse repetition frequency, so its rates can't be compared across frequencies as deposited.
- **Effect on Figure 5a and 5c:** the time scale I restored is an assumption. On it, most of the tFUS response comes after 60 ms, near the end of the 67 ms of ultrasound. Using only the first 67 ms, the interaction disappears and the RSU effect is weak or absent.

I show restored-time results as variants only; they decide no outcome. Round 2 should review this finding and its critical rating.

## Added or corrected
- **Printed in the notebook:** the deposited scripts and README, p-values for each animal left out, and exact and approximate post hoc p-values.
- **Extra checks:** a search for copies across animals (none found), the pairs within one recording, and the time-locking tests without the 76 copied units.
- **Conclusions:** they now name the animals that the no-effect results depend on, and say that matching the deposited labels is circular.
- **Question for a reader:** the Figure 5e–h legend mentions a Bonferroni correction that the claims file omits (`questions/yu-2021.yaml`).
- **Question for the paper's authors:** how the spike times were scaled, recorded as a finding.

## Not done
- **Source Data and Supplementary Information:** not read. The supplement was not supplied, and the journal's site still returns 503.
- **Late tFUS response:** still unexplained; the rescaling does not account for it.

## End of run

32 turns, 11 minutes, $2.67 at API prices, result: success.
