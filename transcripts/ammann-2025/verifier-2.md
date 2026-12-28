# ammann-2025 · verifier-2 · run 52082737634

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | xargs ls -la; cat round-1-report.md; cat README.md
```

```
-rw-r--r-- 1 runner runner   3166 Dec 27 08:42 ./README.md
-rw-r--r-- 1 runner runner  38752 Dec 27 08:42 ./ammann-2025-01.yaml
-rw-r--r-- 1 runner runner  56682 Dec 27 08:42 ./ammann-2025.yaml
-rw-r--r-- 1 runner runner 150903 Dec 27 08:51 ./paper/10.1002-mds.30171.supp-MDS-40-1085-s002.docx
-rw-r--r-- 1 runner runner 311993 Dec 27 08:51 ./paper/10.1002-mds.30171.supp-MDS-40-1085-s003.docx
-rw-r--r-- 1 runner runner  65217 Dec 27 08:51 ./paper/10.1002-mds.30171.txt
-rw-r--r-- 1 runner runner 384630 Dec 27 08:42 ./reproduce_ammann_2025.ipynb
-rw-r--r-- 1 runner runner   8580 Dec 27 08:42 ./round-1-report.md
-rw-r--r-- 1 runner runner  19228 Dec 27 08:42 ./sici.py
## A. Outcomes

Tested: 15 claims. Blocked: 15 claims.

| Claim | Outcome | Reason |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 15: BF+0 is 0.352 (RMT) and 0.580 (test MEP), both below 1. All four means are within tolerance (47.14/46.3; 1.467/1.347). |
| `fig2ab-isi-similar` | reproduced | Cell 18: the BFincl of interval is 0.24/0.162 (PD) and 0.353/0.192 (HC), below 1 under both subject-term readings. |
| `fig2-hemispheres-similar` | reproduced | Cell 20: BFincl is 0.478/0.417 (PD) and 0.81/0.667 (HC), and the paired BF+0 is 0.551. All are below 1, and the four means are within tolerance. |
| `fig2c-sici-reduced-in-pd` | reproduced | Cell 22: -39.8 against -58.6%, BF+0 = 3.57 (above 3). The margin is thin: 2.57 without the outlier, a variant the criterion does not use. |
| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 24: r = 0.149 (BF 0.488) and tau = 0.128 (BF 0.727). Both BFs are at most 3, and also below 1. |
[... 109 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ammann-2025-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: ammann-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '15053174'
6	  version: '15053174'
7	  doi: 10.5281/zenodo.15053174
8	  relation: primary
9	paper: doi:10.1002/mds.30171
10	date: 2026-12-27
11	entry: ammann-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 645 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_ammann_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT', o['output_type']); print(''.join(t))
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 60000 $TMPDIR/nb.txt | head -n 520
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dd64ff26-f113-47b2-812e-77715465029e/tool-results/bg3maz1u6.txt

Preview (first 2KB):
 1214 10258 74848 /tmp/claude-1001/nb.txt
/tmp/claude-1001

##### [0] markdown
# Reproducing Ammann et al. (2025) from Zenodo 15053174

**Paper.** Ammann C, Pagge C, et al. (2025). Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
Parkinson's Disease. *Movement Disorders*. [doi:10.1002/mds.30171](https://doi.org/10.1002/mds.30171). The claims
were written from the open access full text (PMC12160977) with Data S1 and Tables S1 and S2.

**Dataset.** [ZENODO:15053174](https://zenodo.org/records/15053174), DOI 10.5281/zenodo.15053174. This is the record
the paper cites in its data statement, and the only version of the deposit. It holds one file, `RAW data.zip`
(281,638,707 bytes, MD5 `0db6108aaee970a9cdabf2cba0886bee`), read into memory and checked against that MD5 below.

**What it holds.** 160 EMG recordings (45 patients and 35 controls, both hemispheres) and a spreadsheet with SST-12
totals and items, total MDS-UPDRS-III and resting motor thresholds. It has no age, gender, levodopa status or
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true,
 "offset": 45
}
```

```
45	%matplotlib inline
46	import io
47	import zipfile
48	import zlib
49	
50	import matplotlib.pyplot as plt
51	import numpy as np
52	import pandas as pd
53	from scipy import stats
54	
55	import sici
56	
57	pd.set_option("display.width", 200)
58	pd.set_option("display.max_columns", 40)
59	INK, MUTED, BLUE, ORANGE, AQUA = "#191919", "#666666", "#257de0", "#f47230", "#00b894"
60	COLOR = {"HC": BLUE, "PD": ORANGE}
61	plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "text.color": INK,
62	                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": MUTED,
63	                     "legend.frameon": False})
64	
[... 1151 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ammann-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
2	# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
8	# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
9	# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
10	# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
11	# available as images; only their legends were read. The dataset's title and description on Zenodo
12	# were read; none of its files was opened or listed.
13	#
14	# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
15	# statistics were run in JASP 0.18.
16	#
17	# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
18	# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
19	# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
20	# the contralateral first dorsal interosseous (FDI) muscle at 5 kHz during TMS: test stimulus alone
[... 1079 more lines not kept]
```

**Agent calls Bash**

```bash
cat sici.py; python3 -I - <<'E'
import json
nb=json.load(open('reproduce_ammann_2025.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c.get('id'),c.get('execution_count'),c['metadata'], [o.get('ename') for o in c.get('outputs',[]) if o['output_type']=='error'])
E
grep -n "assumed" ammann-2025*.yaml
grep -n -i -o ".\{150\}12-14.\{200\}\|.\{150\}12–14.\{200\}\|.\{200\}available trials.\{200\}\|.\{120\}outlier.\{120\}\|.\{120\}realign.\{120\}" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys,re,numpy as np,pandas as pd
sys.path.insert(0,'
import sici
L=open('/tmp/claude-1001/nb.txt').read().split('\n')[340:420]
rows=[l.split() for l in L]
d=pd.DataFrame(rows,columns="s group SICI ICF SICF S12 S14 S16 TS SST UPDRS RMT FDI".split()).set_index('s')
for c in d.columns.drop(['group','FDI']): d[c]=d[c].astype(float)
print(d.group.value_counts().to_dict())
P=d[d.group=='PD'];H=d[d.group=='HC']
for m,s in [('RMT',1),('TS',1),('SICI',1),('SST',-1),('ICF',1),('SICF',1)]:
    r=sici.ttest(P[m],H[m],s);print(m,{k:round(float(v),4) for k,v in r.items()})
o=pd.Series(d.index=='SMACR08',d.index)
def c(n,x,y,s,dr=None):
    r=sici.correlate(x,y,s,dr);print(n,{k:round(float(v),4) for k,v in r.items()})
c('UPDRS',P.SICI,P.UPDRS,1);c('SSTUPDRS',P.SST,P.UPDRS,-1)
for n,q in (('all',d),('PD',P),('HC',H)):
    c('SICI '+n,q.SICI,q.SST,-1,o[q.index])
    for m in ('ICF','SICF','S12','S14','S16'): c(m+' '+n,q[m],q.SST,-1)
q=P.drop('SMACR08');c('S14 PD no outl',q.S14,q.SST,-1)
from scipy import stats
print('logratio tau BF', [round(float(x),3) for x in (sici.bf_tau(-0.201,45,-1) if hasattr(sici,'bf_tau') else 0,)] if hasattr(sici,'bf_tau') else dir(sici))
print((P.SST<=6).sum(),(H.SST<=6).sum(), P.groupby(P.index.str.replace(r'\d+$','',regex=True)).UPDRS.agg(['size','mean','std']))
E
python3 $TMPDIR/r.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/r.py", line 1, in <module>
    import sys,re,numpy as np,pandas as pd
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/dd64ff26-f113-47b2-812e-77715465029e/tool-results/bw65eeqh6.txt; sed -n '/^def \|^class /p' sici.py; sed -n '/^0 markdown/,$p' $F | cut -c1-500; which -a python3 uv pip; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy pandas fsspec 2>&1 | tail -2
```

**Agent calls Bash**

```bash
sed -n 40,190p sici.py
```

```
def fetch(n_parallel=6, chunk=8 * 2**20):
def subject_key(name):
def read_table(zf):
def recordings(zf):
def read_mat(zf, name):
def artifact_ratio(values, states):
def load_recording(zf, name):
def trials(recs):
def change(tr, conds, ts_states=(1, 8), how=np.mean):
def bf_t(t, n1, n2=None, side=0, r=0.707):
def ttest(a, b, side):
def bf_pearson(r, n, side=0):
def bf_kendall(tau, n, side=0):
def subject_table(tr, table, ts_states=(1, 8), how=np.mean):
def mediation(x, m, y):
def correlate(x, y, side, drop=None):
def _log_ig(logg, scale):
def _marginal(loglik, scales, rng, n=60000):
def _inclusion(ml, effect, models):
def rm_anova(Y, rng, slopes):
[... 104 more lines not kept]
```

```
FOLDERS = {  # folder in the zip: (group, hemisphere label)
    "HC_SICI D_mat": ("HC", "D"), "HC_SICI ND_mat": ("HC", "ND"),
    "PD_SICI MA_mat": ("PD", "MA"), "PD_SICI_LA_mat": ("PD", "LA"),
}
CONDITIONS = {1: "TS", 8: "TS", 2: "SICI2", 3: "SICI3", 4: "ICF10", 5: "SICF1.2", 6: "SICF1.4", 7: "SICF1.6"}
FS = 5000            # Hz, `interval` in the files and Data S1
TS_SAMPLE = 1000     # test stimulus, 200 ms into the frame (from the artifact)
WINDOW = slice(TS_SAMPLE + 50, TS_SAMPLE + 301)  # 10 to 60 ms


# ---------------------------------------------------------------- loading
def fetch(n_parallel=6, chunk=8 * 2**20):
    """The whole zip in memory, read as parallel byte ranges; returns (bytes, md5)."""
    with fsspec.open(URL, block_size=BLOCK) as f:
        size = f.size

    def part(start):
        with fsspec.open(URL, block_size=BLOCK, cache_type="none") as f:
            for attempt in range(4):
                try:
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i '/^print(.logratio/d' $TMPDIR/r.py
cat >> $TMPDIR/r.py <<'E'
for t in (-0.201,-0.218): print('tau',t,'BF',round(sici.bf_kendall(t,45,-1),3))
print('r -0.272 BF',round(sici.bf_pearson(-0.272,45,-1),3))
E
time $TMPDIR/v/bin/python3 $TMPDIR/r.py
```

**Agent calls Bash**

```bash
sed -n 285,315p paper/*.txt | cut -c1-2500; grep -n -i "left\b.*37\|most affected\|levodopa.na.ve\|dominan" paper/*.txt | cut -c1-300 | head -20
```

```
{'PD': 45, 'HC': 35}
RMT {'t': 0.4936, 'p': 0.623, 'BF': 0.3518, 'mean_a': 47.1444, 'sd_a': 8.0132, 'mean_b': 46.3, 'sd_b': 7.0055}
TS {'t': 0.9794, 'p': 0.3304, 'BF': 0.5798, 'mean_a': 1.4666, 'sd_a': 0.4398, 'mean_b': 1.3474, 'sd_b': 0.6475}
SICI {'t': 2.1932, 'p': 0.0313, 'BF': 3.5734, 'mean_a': -39.8378, 'sd_a': 45.2652, 'mean_b': -58.5686, 'sd_b': 25.3519}
SST {'t': -5.5978, 'p': 0.0, 'BF': 79813.6236, 'mean_a': 6.6, 'sd_a': 2.5352, 'mean_b': 9.3429, 'sd_b': 1.5894}
ICF {'t': -0.1045, 'p': 0.917, 'BF': 0.2169, 'mean_a': 65.2311, 'sd_a': 61.1915, 'mean_b': 66.7114, 'sd_b': 64.9364}
SICF {'t': -1.6804, 'p': 0.0969, 'BF': 0.0954, 'mean_a': 90.7978, 'sd_a': 60.3392, 'mean_b': 116.1257, 'sd_b': 74.4948}
UPDRS {'n_r': 45.0, 'r': 0.1483, 'p_r': 0.3309, 'BF_r': 0.4872, 'n_tau': 45.0, 'tau': 0.1279, 'p_tau': 0.2207, 'BF_tau': 0.7265}
SSTUPDRS {'n_r': 45.0, 'r': -0.1631, 'p_r': 0.2845, 'BF_r': 0.5518, 'n_tau': 45.0, 'tau': -0.067, 'p_tau': 0.5396, 'BF_tau': 0.3508}
SICI all {'n_r': 79.0, 'r': -0.5012, 'p_r': 0.0, 'BF_r': 14651.5272, 'n_tau': 80.0, 'tau': -0.3412, 'p_tau': 0.0, 'BF_tau': 5742.9299}
ICF all {'n_r': 80.0, 'r': -0.2481, 'p_r': 0.0265, 'BF_r': 3.0918, 'n_tau': 80.0, 'tau': -0.1526, 'p_tau': 0.0564, 'BF_tau': 2.0574}
SICF all {'n_r': 80.0, 'r': 0.0422, 'p_r': 0.7102, 'BF_r': 0.1067, 'n_tau': 80.0, 'tau': -0.0188, 'p_tau': 0.8143, 'BF_tau': 0.1792}
S12 all {'n_r': 80.0, 'r': 0.1087, 'p_r': 0.3373, 'BF_r': 0.0754, 'n_tau': 80.0, 'tau': 0.0473, 'p_tau': 0.5543, 'BF_tau': 0.0947}
S14 all {'n_r': 80.0, 'r': 0.0339, 'p_r': 0.765, 'BF_r': 0.1121, 'n_tau': 80.0, 'tau': -0.0255, 'p_tau': 0.7499, 'BF_tau': 0.1941}
S16 all {'n_r': 80.0, 'r': -0.0265, 'p_r': 0.8156, 'BF_r': 0.1696, 'n_tau': 80.0, 'tau': -0.0543, 'p_tau': 0.4969, 'BF_tau': 0.2848}
SICI PD {'n_r': 44.0, 'r': -0.4537, 'p_r': 0.002, 'BF_r': 38.5113, 'n_tau': 45.0, 'tau': -0.3178, 'p_tau': 0.0032, 'BF_tau': 39.0652}
ICF PD {'n_r': 45.0, 'r': -0.3952, 'p_r': 0.0072, 'BF_r': 12.2011, 'n_tau': 45.0, 'tau': -0.245
[... 23 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

## 1. Outcomes

The claims file has 30 claims and the attempt record has 30 outcomes: 12 reproduced, 3 partially reproduced and 15 blocked. **I agree with all 30.** The README and Summary tables match the record.

I recomputed the subject-level t-tests and correlations from the rounded per-subject table (cell 17). They agree with the notebook, within the effect of rounding. I could not recompute the ANOVAs, the hemisphere tests or the trial-level variants from that table.

| Claim | Outcome | Basis |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 22: BF+0 0.352 and 0.580 |
| `fig2ab-isi-similar` | reproduced | Cell 26: BFincl 0.24/0.162 (patients), 0.353/0.192 (controls) |
| `fig2-hemispheres-similar` | reproduced | Cell 29: 0.478/0.417, 0.81/0.667, paired 0.551 |
| `fig2c-sici-reduced-in-pd` | reproduced | Cell 32: BF+0 3.57, a thin margin over 3 |
| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 35: 0.488 and 0.727 |
| `fig3a-sst12-lower-in-pd` | reproduced | Cell 38: BF-0 7.98e4 |
| `fig3b-deficit-not-item-specific` | reproduced | Cell 42: 4.09e9, 8.27e3, 0.00686 |
| `anosmia-proportions` | partially reproduced | Cell 45: 51.1% matches; 5.7% is outside 9.3 ± 0.93 |
| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 48: 0.552 and 0.351 |
| `fig4a-sici-sst12-all` | reproduced | Cell 51: 1.46e4 and 5.55e3 |
| `fig4b-sici-sst12-patients` | reproduced | Cell 55: 38.4 and 39.1 |
| `fig4c-sici-sst12-controls` | reproduced | Cell 58: 34.6 and 10.6 |
| `supp-facilitation-not-increased` | reproduced | Cell 61: 0.217 and 0.0954 |
| `supp-icf-sst12-correlation` | partially reproduced | Cell 64: all-subject Pearson BF-0 is 3.09 to 3.10, above the maximum of 3 |
| `supp-sicf-sst12-correlation` | partially reproduced | Cell 67: patients' r is -0.237 or -0.318, outside -0.27 ± 0.027 |
| `fig4d-sici-sst12-levodopa-naive` | blocked (metadata insufficient) | Cells 8 and 10: no treatment field, and no prefix marks 20 patients |
| `tables1-groups-matched` | blocked (data missing) | Cells 7 and 8: no age or gender |
| `sici-lateralized-updrs-no-correlation` | blocked (data missing) | Cell 8: only the total score |
| The other 12 (`figs1a` to `figs1d`, both `partial-age`, `fig5a`, `fig5b`, both `fig5cd`, `supp-pd-not-moderator-facilitation`, `supp-only-sici-predicts-sst12`) | blocked (data missing) | Cells 7 and 8: no age, which each criterion needs |

**Assumptions.** No outcome in the record carries `assumed: true`. The assumptions are stated as deviations instead, and they are reasonable:
- **State codes and pooling of states 1 and 8:** well supported by cell 4.
- **Target hand:** well supported by cell 5, except for PD41's more-affected recording (ratio 1.8).
- **ICF claim:** its outcome depends on the PD41 choice (cell 19), so it has the strongest case for the flag. The record discloses the dependence in full. I was not given `docs/protocol.md`, so I cannot say whether the flag is required.

## 2. Text against the outputs

No number in a "**Result:" conclusion, the Summary, the README or the outcome notes contradicts the outputs. These passages are incomplete or loosely worded:

1. **SICF, cell 71 and the record's notes.** "No single interval gives the six printed values, and neither does either test state alone or the median." This is true, but two of these variants would meet the claim's full criterion (cell 67):
   - **1.4 ms interval alone:** patients' r = -0.277 (BF-0 1.85) and tau = -0.218 (3.31). All-subject BF-0 is 0.112/0.193 and controls' is 0.131/0.145. Neither the notebook text nor the record says this.
   - **Test state 8 alone:** r = -0.270 (1.7) and tau = -0.237 (4.96), with both absences holding. The record's notes say so, but cell 71 does not.
   - The main analysis still follows the claims file, so "partially reproduced" stands. The text should say that it depends on the pooling.
2. **Deviations, repeated under most tested claims.** "States 1 and 8 ... are pooled, which gives the '12-14 trials for the test stimulus'". Cell 4 shows a median of 14 and a range of 14 to 18. Pooling fits the paper far better than one state alone, but some recordings exceed its range. Cell 6 has the same wording.
3. **README.** "The recording with the least clear target hand was also run with the other hand and left out". Cell 19 leaves out the whole subject PD41, not only that recording.
4. **README.** "It takes about two minutes". The execution timestamps span about 75 seconds, of which about 46 are the loading cell.
5. **Cell 13 (not a conclusion).** The labels "would make most patients left-handed". Cell 11 gives 21 of the 39 patients whose thresholds differ, which is under half of all 45. The Summary and the finding give the correct "21 of 39".

**Round-1 reasons.** The record gives my reasons faithfully, in my wording or close paraphrase, and attaches my numbered problems to the right claims. The only changes are dropped cell numbers and small joining edits. The numbers in the responses match cells 10, 19, 67 and 69.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, SICF mismatch | Open. Cells 17, 67, 69 and 70 add the diagnostics I asked for. The cause is still unknown, and the question goes to the paper's authors. |
| B2, pooling states 1 and 8 | Resolved. Stated, with single-state variants shown. |
| B3, whether age belongs in the ICF and SICF moderation models | Open. The record says it is put to a reader; I was not given `questions/ammann-2025.yaml`. |
| B4, "in every recording" | Resolved. Cell 6 is corrected and cell 4 lists the five exceptions. |
| B5, PD41's target hand | Resolved. Cell 19 shows that only the ICF outcome changes. |
| B6, RMT side labels | Resolved. Disclosed, and only the mean is used. |
| B7, circular support for matching | Resolved. The sentence is removed. |
| B8, small SICI differences | Resolved as disclosure. The Summary calls them unexplained. |
| C, levodopa-naive prefixes | Resolved. Cell 10 shows no prefix is a candidate. |
| C, per-subject table | Resolved. Cell 17 supports my recomputation. |
| C, raw-data steps | Still unchecked by me. I did not download the data. |

**What remains that bears on a conclusion:**
- **`supp-sicf-sst12-correlation`:** the outcome depends on which intervals and test trials are used. The 1.4 ms result should be added to the text.
- **`supp-icf-sst12-correlation`:** the outcome depends on one recording and on a margin of 0.09 in a Bayes factor. Both are disclosed.
- **`supp-pd-not-moderator-facilitation`:** this is a possible over-reading in the claims file. Data S1 describes age as a confounder for the SICI and SST-12 models and does not repeat it for ICF and SICF. If age were dropped, the outcome would depend on the outlier: the largest BFincl is 1.53 with it and 3.75 without it (cell 73).

I found no other misreading of the paper in the claims file.

## 4. Findings

**No finding is rated `critical`**, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

| No. | Rating | Assessment |
|---|---|---|
| 1, missing variables | major | Agree. Cell 8 shows the columns; the recordings' fields are in cell 7. |
| 2, RMT side labels | major | Agree. Cell 11 shows every number stated. This is the closest to `critical`, since wrong side labels would mislead a per-side analysis. The error is inferred, the finding cannot say which labels are wrong, and the two-hemisphere mean is unaffected. |
| 3, state codes | minor | Agree. The named cell (7) shows the labels, the missing hemisphere field and 16 of 45. The key to the states and "155 of the 160" are in cell 4, which the finding does not name. |
| 4, mismatched names | minor | Agree. Cell 12 shows the eight controls. "The patients' codes carry a prefix the files lack" is too general: of its three examples, only `05_PD5_SICI` clearly shows this. |
| 5, SICF methods question | none given | Names no cell. Cells 64, 67 and 69 support it. |
| 6, 9.3% anosmia | none given | Names no cell. Cell 45 supports it. |

## End of run

12 turns, 2 minutes, $1.32 at API prices, result: success.
