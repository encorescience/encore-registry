# zhang-2022 · verifier-2 · run 51912611078

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -50; cat round-1-report.md; wc -c $(find . -type f -size +0 | grep -v '^./\.' )
```

```
./README.md
./zhang-2022.yaml
./rsc.py
./round-1-report.md
./zhang-2022-01.yaml
./paper/10.1523-jneurosci.0619-22.2022.txt
./reproduce_zhang_2022.ipynb
# Verifier report, round 1: Zhang et al. 2022, Figshare 21647423 v1

The claims file has 41 claims. The notebook tests 33 and blocks 8. My outcomes are 24 reproduced, 9 partially reproduced, 0 not reproduced and 8 blocked. "Cell n" is the zero-based notebook cell index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1-td-cells-4box | blocked (data_missing) | Only 142 of the 743 4-box cells are deposited, all preselected (cell 85). The firing rate part is testable: 5.02 or 4.65 Hz, both within tolerance (cell 3). |
| fig1-hd-cells-4box | blocked (data_missing) | Same reason. The 75 HD cells are present and all meet the criteria (cell 7). |
| table2-td-after-2box-experience | blocked (data_missing) | The TD half is testable and agrees: 15 cells from three of the four rats (cell 85). The BD count needs the undeposited cells. |
| fig2a-bc-td-share | reproduced | 9/67 = 13.4% under reading (b); reading (a) gives 9.0%, outside tolerance (cell 15). Depends on problem 2. |
| fig2a-bc-td-single-compartments | partially_reproduced | No TD score differs from zero (lowest p = 0.075), the only positive peak is at 0°, and all KS tests have p < 0.05. Three of four medians miss: 0.400, 0.380 and 0.297 against 0.27, 0.25 and 0.22 (cell 17). |
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; cat zhang-2022-01.yaml
```

```
<persisted-output>
Output too large (99.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e282894-5a98-4dec-80f8-3a415496f2f6/tool-results/bg32ihwpg.txt

Preview (first 2KB):
# Zhang et al. (2022) from Figshare 21647423

Tests the findings of [Zhang et al. (2022)](https://doi.org/10.1523/jneurosci.0619-22.2022) on
[Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1, which holds spike
times, directional tuning curves and derived measures of the 217 retrosplenial cells the paper
classes as tetradirectional (TD), bidirectional (BD) or head direction (HD) cells.

| Claim | Outcome |
|---|---|
| In the fourfold-symmetric 4-box, 67 of 743 retrosplenial cells (9%) are tetradirectional, with four tuning peaks 90 degrees apart (mean firing rate 5.0 Hz). | Blocked, data missing |
| In the 4-box, 75 of 743 cells (10.1%) are classic unidirectional head direction cells. | Blocked, data missing |
| The fourfold pattern also occurs in rats with earlier 2-box experience (15 cells, in three of the four such rats), while the twofold pattern does not carry over to the 4-box, where one cell from one of these rats was bidirectional in both baselines. | Blocked, data missing |
| Nine of the 67 TD cells (13%) are between-compartment tetradirectional (BC-TD), being unidirectional in single compartments and fourfold only across compartments. | Partially reproduced, assumed |
| Within single compartments BC-TD cells have TD scores near zero, Rayleigh vector lengths of 0.22 to 0.32, and single-peaked autocorrelograms that differ from shuffle in every compartment. | Not reproduced, assumed |
| The preferred direction of BC-TD cells rotates by about 90 degrees between adjacent compartments, following the compartment layout. | Reproduced, assumed |
| BC-TD cells show no bidirectional pattern in single compartments, with BD scores not different from zero. | Reproduced, assumed |
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat zhang-2022.yaml
```

```
<persisted-output>
Output too large (73.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e282894-5a98-4dec-80f8-3a415496f2f6/tool-results/b77tptmk2.txt

Preview (first 2KB):
# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
# figures were not seen and every claim rests on the text, the tables and the legends.
#
# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
# reader does not open. The author should read it first. It may settle the details named as open.
#
# Data the paper used.
# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_zhang_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(f"\n##### CELL {i} {c['cell_type']}\n{s}")
    for k,o in enumerate(c.get('outputs',[])):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print(f"--- out {k} {list(o.get('data',{}))}\n{t}")
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt; cat rsc.py
```

```
<persisted-output>
Output too large (69.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e282894-5a98-4dec-80f8-3a415496f2f6/tool-results/byqu6v5ge.txt

Preview (first 2KB):
  2308  25509 170856 /tmp/claude-1001/nb.txt

##### CELL 0 markdown
# Reproducing Zhang et al. (2022) from Figshare 21647423

Paper. Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex. *Journal of Neuroscience* (2022).
[doi:10.1523/jneurosci.0619-22.2022](https://doi.org/10.1523/jneurosci.0619-22.2022). The claims were written from the
version of record in PubMed Central (PMC9761682). The figures were not seen.

Dataset. [Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1. The paper cites the item
without a version, and version 1 is the only one.

What it holds. One zip with three MATLAB tables (67 TD, 48 BD and 102 HD cells, one row per cell and trial) and the authors' code.
The tables have spike times, tuning curves, dwell maps and derived measures. There are no positions, no head direction samples, no LFP,
no subregions and no cells outside the three classes.

[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Zhang et al. (2022) from Figshare 21647423
2	
3	Tests the findings of [Zhang et al. (2022)](https://doi.org/10.1523/jneurosci.0619-22.2022) on
4	[Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1, which holds spike
5	times, directional tuning curves and derived measures of the 217 retrosplenial cells the paper
6	classes as tetradirectional (TD), bidirectional (BD) or head direction (HD) cells.
7	
8	| Claim | Outcome |
9	|---|---|
10	| In the fourfold-symmetric 4-box, 67 of 743 retrosplenial cells (9%) are tetradirectional, with four tuning peaks 90 degrees apart (mean firing rate 5.0 Hz). | Blocked, data missing |
11	| In the 4-box, 75 of 743 cells (10.1%) are classic unidirectional head direction cells. | Blocked, data missing |
12	| The fourfold pattern also occurs in rats with earlier 2-box experience (15 cells, in three of the four such rats), while the twofold pattern does not carry over to the 4-box, where one cell from one of these rats was bidirectional in both baselines. | Blocked, data missing |
13	| Nine of the 67 TD cells (13%) are between-compartment tetradirectional (BC-TD), being unidirectional in single compartments and fourfold only across compartments. | Partially reproduced, assumed |
14	| Within single compartments BC-TD cells have TD scores near zero, Rayleigh vector lengths of 0.22 to 0.32, and single-peaked autocorrelograms that differ from shuffle in every compartment. | Not reproduced, assumed |
15	| The preferred direction of BC-TD cells rotates by about 90 degrees between adjacent compartments, following the compartment layout. | Reproduced, assumed |
16	| BC-TD cells show no bidirectional pattern in single compartments, with BD scores not different from zero. | Reproduced, assumed |
17	| Twenty-nine of the 67 TD cells (43%) are within-compartment tetradirectional (WC-TD), multidirectional even in single compartments. | Reproduced, assumed |
18	| Within single compartments WC-TD cells have TD scores above t
[... 49 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhang-2022-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: zhang-2022-01
3	datasets:
4	  - archive: figshare
5	    id: '21647423'
6	    version: '1'
7	    doi: 10.6084/m9.figshare.21647423.v1
8	    relation: primary
9	paper: doi:10.1523/jneurosci.0619-22.2022
10	date: 2026-12-26
11	entry: zhang-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1360 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhang-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Zhang et al. (2022), J. Neurosci., "Environment Symmetry Drives a
2	# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
7	# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
8	# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
9	# figures were not seen and every claim rests on the text, the tables and the legends.
10	#
11	# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
12	# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
13	# reader does not open. The author should read it first. It may settle the details named as open.
14	#
15	# Data the paper used.
16	# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
17	#   system. 14 rats in the 2-box (575 cells), 8 in the 4-box (743 cells), 4 of them in both (973, 974,
18	#   975 and 976 in Table 2). Table 2 gives, per rat, all cells, HD cells, MD cells and recording site.
19	#   4-box rats 973, 974, 975, 976, 978, 006, 015, 027. 2-box rats 863, 872, 887, 889, 890, 891, 892,
20	#   910, 911, 912, 973, 974, 975, 976.
[... 1378 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown
3	# Reproducing Zhang et al. (2022) from Figshare 21647423
4	
5	Paper. Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex. *Journal of Neuroscience* (2022).
6	[doi:10.1523/jneurosci.0619-22.2022](https://doi.org/10.1523/jneurosci.0619-22.2022). The claims were written from the
7	version of record in PubMed Central (PMC9761682). The figures were not seen.
8	
9	Dataset. [Figshare 21647423](https://doi.org/10.6084/m9.figshare.21647423.v1), version 1. The paper cites the item
10	without a version, and version 1 is the only one.
11	
12	What it holds. One zip with three MATLAB tables (67 TD, 48 BD and 102 HD cells, one row per cell and trial) and the authors' code.
13	The tables have spike times, tuning curves, dwell maps and derived measures. There are no positions, no head direction samples, no LFP,
14	no subregions and no cells outside the three classes.
15	
16	Outside inputs. None. The deposited code is used where the paper leaves a definition open.
17	
18	Claims that depend on a blocked claim. The four claims about shares of all recorded cells are blocked, as the unselected cells are
19	missing. The cells those claims select are deposited, so the claims that use only the selected cells are tested.
20	
[... 2289 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "rsc.py"
}
```

```
1	"""Loading and measures for Zhang et al. (2022), figshare 21647423 version 1.
2	
3	The archive is one zip with three MATLAB files (tables of class `table`), read here by range requests
4	into memory. Nothing is written to disk.
5	
6	Where each parameter comes from is said at each function: the claims file (M1 to M10, which cite the
7	Methods), the code in the deposit (`Code/contest_v2_packed`, `Code/egoTEST_v2_packed`), an assumption,
8	or a standard choice.
9	"""
10	import io
11	import itertools
12	import os
13	import zipfile
14	
15	import fsspec
16	import matio
17	import numpy as np
18	import pandas as pd
19	from scipy import stats
20	
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,yaml,re,collections
nb=json.load(open('reproduce_zhang_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c['cell_type'][:4],c.get('id'),{k:v for k,v in c['metadata'].items() if k!='execution'},c.get('execution_count'),[o['output_type'] for o in c.get('outputs',[]) if o['output_type']!='stream'])
a=yaml.safe_load(open('zhang-2022-01.yaml'));cl=yaml.safe_load(open('zhang-2022.yaml'))
ids=[c['id'] for c in cl['claims']];o={x['claim']:x for x in a['outcomes']}
print(len(ids),len(o),ids==list(o),collections.Counter(x['outcome'] for x in o.values()),sum(bool(x.get('assumed')) for x in o.values()))
v=a['verifications'][0]['results'];print(len(v),[r['claim'] for r in v if r['outcome']!=o[r['claim']]['outcome']])
def lab(x): return x['outcome'].replace('_',' ').capitalize()+(', data missing' if x['outcome']=='blocked' else '')+(', assumed' if x.get('assumed') else '')
rd=[l for l in open('README.md') if l.startswith('| ')][1:]
summ=[l for l in ''.join(nb['cells'][134]['source']).split('\n') if re.match(r'\| [a-z].*-',l)]
st={c['id']:' '.join(c['statement'].split()) for c in cl['claims']}
for i,(k,r) in enumerate(zip(ids,rd)):
    if r.split('|')[2].strip()!=lab(o[k]) or r.split('|')[1].strip()!=st[k]: print('README',k,r,lab(o[k]))
for l in summ:
    p=[x.strip() for x in l.split('|')]
    if lab(o[p[1]])!=p[2]: print('SUM',p,lab(o[p[1]]))
print(len(rd),len(summ)); print([ (f.get('severity'),f['kind'],f['output']) for f in a['findings']])
E
python3 $TMPDIR/c.py
grep -n -i -E "BC-TD|preferred firing direction|polar plot|within-compartment|boxcar|half of|6 ms|half-peak|ΔPFD|vector length" paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A45 -i "Table 2" paper/*.txt | cut -c1-600 | head -150; grep -n -i "interspike" paper/*.txt | cut -c1-900
python3 - <<'E'
import math
c=[1+i*359/59 for i in range(60)]
print(sorted({round((x-y)%360,2) for x in c for y in c if 133<(x-y)%360<137}))
s=7.277*67**.5; m=(88.172*67-58*50)/9
print(s,m,math.sqrt((58*(88.172-50)**2+9*(m-88.172)**2)/66))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 $TMPDIR/c.py | sed -n '56,400p' | cut -c1-1200
```

```
55 mark c050 {} None []
56 code c051 {'tags': ['claim:fig4b-bc-bd-share']} 22 []
57 mark c052 {} None []
58 mark c053 {} None []
59 code c054 {'tags': ['claim:fig4b-bc-bd-single-compartments']} 23 []
60 mark c055 {} None []
61 mark c056 {} None []
62 code c057 {'tags': ['claim:fig4b-bc-bd-rotates-180']} 24 []
63 mark c058 {} None []
64 mark c059 {} None []
65 code c060 {'tags': ['claim:fig4c-wc-bd-share']} 25 []
66 mark c061 {} None []
67 mark c062 {} None []
68 code c063 {'tags': ['claim:fig4c-wc-bd-single-compartments']} 26 []
69 mark c064 {} None []
70 mark c065 {} None []
71 code c066 {'tags': ['claim:fig4c-wc-bd-rotates-180']} 27 []
72 mark c067 {} None []
73 mark c068 {} None []
74 code c069 {'tags': ['claim:bd-unclassified-share']} 28 []
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "polar plot|preferred firing dir|Selection criteria" paper/*.txt | cut -c1-200; sed -n '95,165p' paper/*.txt | cut -c1-3500; python3 - <<'E'
import re
t=open([__import__('glob').glob('paper/*.txt')][0][0]).read().split('\n')
i=[k for k,l in enumerate(t) if l=='Recording site'][0]
print(' '.join(x for x in t[i-10:627] if x)[:3500])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verifier report, round 2: Zhang et al. 2022, Figshare 21647423 v1

The claims file has 41 claims. The attempt record gives 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked, and 26 outcomes carry `assumed: true`. The outcomes in the README and in the notebook's summary table match the record. "Cell n" is the zero-based notebook cell index. I read the printed outputs and did not re-run the notebook.

## 1. Outcomes and assumptions

I agree with 40 of the 41 outcomes. I disagree with one.

**Disagree: `fig4c-wc-bd-rotates-180`, recorded as reproduced.**
- Reading (a) of the criterion is the difference of preferred directions "(largest peaks, M1)". M1 takes the peak of the boxcar-smoothed curve.
- The outcome uses the stored directions, which come from the unsmoothed curve: 180.4°, V = 8.52, p = 0.0028.
- Cell 71 also prints the M1 version: mean 168.6°, V = 8.34, p = 0.0034. The accepted range is 169.2 to 206.8, so the mean misses by 0.6°.
- Reading (b) fails its V-test (p = 0.16), and its mean of 162.2° is also outside the range.
- By the criterion as written this is "not reproduced otherwise". The miss is very small, and the V-test and KS test hold.
- Neither cell 72 nor the record mentions the 168.6° result or states the choice of stored directions as an assumption.
- `fig6a` makes the opposite choice. It uses the boxcar direction "since Methods define it so" and sets the stored one aside.
- I agreed with this outcome in round 1 and missed the point.

**The four outcomes changed after round 1. I agree with all four.**

| Claim | Outcome | Basis |
|---|---|---|
| fig2a-bc-td-share | partially reproduced | 6/67 = 9.0% under both readings (cell 20) |
| fig2a-bc-td-single-compartments | not reproduced | TD scores differ from zero in vanilla 1 (p = 0.0068) and lemon 1 (p = 0.039), and the criterion requires no difference even for a partial result (cell 23) |
| td-unclassified-share | partially reproduced | 33/67 = 49.3% (cell 41) |
| fig10c-tuning-width | not reproduced | BC-TD against HD p = 0.21 (cell 120) |

**Assumptions.** Apart from `fig4c-wc-bd-rotates-180`, the assumptions are stated and reasonable, with these reservations:
- **Whole-box threshold for BC-TD.** The record justifies it by quoting the paper as "not exceeding the shuffle control per cell". The paper uses "per cell" for BC-BD only. For BC-TD it says "not exceeding the shuffle control". The population threshold of 0.15 is therefore another possible reading, and it was not run.
- **`fig3b` and `fig3c`.** Both depend on the inferred dark trials, which `fig3-td-kept-in-dark` lists as a deviation. Neither lists it. The match with the paper's 28 and 25 cells, and with five of the six printed statistics, supports the inference.
- **`no-hierarchy-of-compartments`.** Letting the first box baseline decide is reasonable and is disclosed. My confidence stays low (section 3).

**Claims file.** I found no misreading of the paper. There are two gaps:
- `fig6b` does not name the reference frame as open.
- `fig2a-bc-td-share` omits a third possible reading, any three compartments that pass both tests. It gives the paper's count of nine, and the author was right not to let it decide.

## 2. Sentences the outputs do not support

1. **`fig10a-isi-latency` notes and cell 112:** "those values were made with a longer window".
   - Cell 130 shows that 58 of 67 TD and 48 of 102 HD cells have a density covering only 50 ms.
   - If those 58 TD widths were at most 50 ms, a mean of 88.17 would need a standard deviation of at least 97.6. The printed standard error of 7.277 (cell 111) implies 59.6.
   - Many of these cells therefore hold values above 50 without a longer stored window. The unit or the source of `isi_fwhmx` is unresolved.
   - A width counted in 0.5 ms bins is one possibility, which I did not test. The claims file already says "the printed unit or window cannot both be right".
   - The same problem affects "the column mixes two settings over the groups" (cell 112), and the notes' "Table 3's values are longer than the Methods' window allows, so they cannot come from the method as written".
   - The outcome does not change.

2. **`fig4c-wc-bd-rotates-180` notes:** "Seven of the 19 changes in (a) are more than 45 degrees from 180."
   - The number is eight. The per-rat line in cell 71 sums to 11 of 19 within 45°.
   - The change printed as 135 is 134.86° on the stored bin grid.

3. **`fig7-single-trial-eb-md-over-hd` notes and cell 102:** "The 1-box baselines alone (c) show no difference."
   - This holds only for the first-half distance rule.
   - With the whole-trial rule, TD (p = 0.036) and BD (p = 0.022) both exceed HD. With the mean of halves, BD does (p = 0.019) (cell 101).

4. **`fig2b-wc-td-share` notes:** "Boxcar scores give 19 to 24 cells under (b)".
   - The set with boxcar scores and spike headings gives 14 (cell 32).

5. **Arena outline finding and cell 134:** "In the cylinder they cover all of it."
   - Cell 131 prints only a median of 1.0, for trial a of the 4-box sessions.

**Omissions**
- The BC-TD share notes and cell 21 do not say that the full Methods wording gives 11 (a) or 13 (b) cells, which is above the accepted range (cell 20). The outcome is the same either way.
- The spike-heading medians for `fig5b` cover only spikes inside the arena outline, a median of 82% of the trial. The first baseline lacks two cells (cells 76, 78, 131). The stored medians beside them are whole-trial values.

I found no other unsupported statement in the results, the Summary, the README or the notes. The outputs do not show the README's running time of about two minutes.

**Round-1 reasons.** The record states them faithfully, close to my wording. Two details need care:
- For `no-hierarchy`, it leaves out my statement that the door-closed result was not credible. The response gives the numbers.
- The cause given for problem 10, a wrapped heading bin, is the author's finding and not mine.

The record is right that I was wrong about rat 911's cell. Without it, both medians are within tolerance (0.159 and 0.167, cell 81).

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1. Door-closed frame | Resolved as asked. One point remains, below. |
| 2. BC-TD reading (b) | Resolved |
| 3. Choice of measures | Resolved by disclosure |
| 4. Medians from spike headings | Resolved, with the `fig5b` caveat above |
| 5. Compartment thresholds | Resolved for the substitute shuffle: BC-TD 5 to 9, BC-BD 8 to 13 (cell 17) |
| 6. Frame in fig6b | Resolved, stated as an assumption |
| 7. Interspike interval column | Partly resolved. The match is no longer used as support, but its explanation fails (section 2, item 1). |
| 8. Subregions | Resolved (cell 125) |
| 9. Substitute thresholds | Resolved by disclosure |
| 10. Vector length difference | Resolved for the plain length (largest 0.0004). The doubled and quadrupled lengths still differ by up to 0.093 and 0.141, unexplained (cell 5). They feed one variant only. |
| 11. Counted peaks | Resolved, rule stated and all peaks printed |
| 12. Subgroup identity | Open, and put to the authors as a question |
| 13. Cylinder cell count | Resolved by disclosure |
| 14. Missing egocentric results | Resolved |
| 15. Compartment order and heading sign | Resolved (cells 7 and 11) |

**What remains and bears on a conclusion**
1. `fig4c-wc-bd-rotates-180`: the outcome depends on an undisclosed choice of preferred direction.
2. `fig10a-isi-latency`: the explanation of the paper's values and of `isi_fwhmx` needs correcting.
3. BC-TD subgroup: the population-threshold reading is untested. It could change the share and the claims that use the subgroup.
4. `no-hierarchy`: the explanation that direction changes with the trial is shown for HD cells only.
   - One TD cell shows the pattern under (a) in sessions with both odours in each trial (1 of 14, cell 44).
   - The door-closed counts have no filter for directional cells, so this may be weak tuning. The record should mention it.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

**Ratings.** I agree with the four `major` and three `minor` ratings.
- **`burst_index`** comes closest to critical, because nothing in the files says that it uses 12 ms. `major` is right: the spike times expose the difference, and HD cells remain the highest at 6 ms (cells 114 and 129).
- **`isi_fwhmx`** should stay `major`, but its statement needs rewording. Cell 130 shows two settings for `isi_fdist`. It does not show that `isi_fwhmx` was made from those densities.

**Cells named by other findings that do not show everything stated**
- The finding on two F values in Table 3 names the tuning width cell (120). The burst index F is in cell 114.
- The finding on Table 3's burst index and interval widths names cell 114. The interval widths are in cell 111.
- The finding on `mapHD.m` against the Methods names cell 9, which shows the cell counts. The code lines are in cell 7.

## End of run

14 turns, 3 minutes, $2.23 at API prices, result: success.
