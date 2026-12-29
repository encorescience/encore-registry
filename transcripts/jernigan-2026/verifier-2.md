# jernigan-2026 · verifier-2 · run 52404933586

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.github
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 28 23:06 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 28 23:25 ./.yarnrc
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
diff jernigan-2026.yaml jernigan-2026-02.yaml | head -20; head -c 40000 jernigan-2026-02.yaml
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c237674-b1db-45bb-afa6-34e96c61fa55/tool-results/bmgbzsek7.txt

Preview (first 2KB):
1,92c1,8
< # Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
< # wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
< # Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
< # protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
< #
< # Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
< # flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
< # of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
< # Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
< # is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
< # tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
< # to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
< # selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
< # 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
< # same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +40001 jernigan-2026-02.yaml; echo; echo =======; cat README.md
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c237674-b1db-45bb-afa6-34e96c61fa55/tool-results/bbqlalg5t.txt

Preview (first 2KB):
 each
    pixel is assigned to the nearest of three colours (black, brown, yellow) of a palette taken from the images, the
    three binary rasters of the 30 faces (body 1, wasp 4''s file) go through one centred PCA, and distances are Euclidean
    over the PCs significant by parallel analysis (7). Assumed, as Data S5 is not available: the alignment is the
    identity (the images were made "with standardized face, antenna, eyes, and thorax positioning"), the mask is the
    pixels that differ between faces, the palette is the three commonest pixel values, and the parallel analysis is
    a plain permutation of pixels over faces. Five other spaces (each raster alone, brown with yellow, raw RGB) and
    other numbers of face PCs are shown and give the same outcome.'
  - The criterion's 'reading that reproduces fig5f' does not exist; all readings are judged.
  assumed: true
- claim: mb-mantel-null
  outcome: reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:mb-mantel-null
  measured:
  - 11
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat jernigan-2026.yaml | head -c 45000
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c237674-b1db-45bb-afa6-34e96c61fa55/tool-results/bf6ry907z.txt

Preview (first 2KB):
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### CELL {i} {c['cell_type']}")
    s=''.join(c['source']); print(s)
    if c['cell_type']=='code':
        print('--- OUT')
        for o in c['outputs']:
            if 'text' in o: print(''.join(o['text']))
            elif 'data' in o: print(''.join(o['data'].get('text/plain','')), [k for k in o['data']])
            else: print(o.get('ename'),o.get('evalue'))
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; grep -n '##### CELL' $TMPDIR/nb.txt | tail -5; echo $TMPDIR
```

```
2708  23239 172380 /tmp/claude-1001/nb.txt
2598:##### CELL 120 markdown
2605:##### CELL 121 code
2621:##### CELL 122 markdown
2636:##### CELL 123 code
2646:##### CELL 124 markdown
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "jernigan-2026-02.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: jernigan-2026-02
3	datasets:
4	- archive: dandi
5	  id: 000578
6	  version: 0.261027.1550
7	  doi: 10.48324/dandi.000578/0.261027.1550
8	  relation: primary
9	paper: doi:10.1016/j.cell.2026.10.052
10	date: '2026-12-11'
11	entry: jernigan-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 1079 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 900,
 "allow_large": true
}
```

```
1	
2	##### CELL 0 markdown
3	# Jernigan et al. (2026), "Neural correlates of facial recognition in a social wasp", on dandiset 000578
4	
5	Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernigan-2026.yaml`, written from the
6	accepted author manuscript (PubMed Central), its STAR Methods and figure legends, and five tables of the
7	bioRxiv preprint (doi:10.1101/2024.04.11.589095), read from its public copy in PubMed Central (PMC11042187).
8	The Cell supplement (Figures S1 to S12, Tables S1 to S3, Data S1 to S9) was not available.
9	
10	Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites
11	the dandiset without a version (its Key Resources Table links the draft). 0.261027.1550 is the only
12	published version and the most recent; its release note says it changed only the funding information,
13	and the draft has the same 93 assets. It holds 31 NWB files, one per wasp, each with the raw 64-channel
14	recording, two analog sync channels, the stimulus images, a stimulus table and the spike-sorted units.
15	The files are streamed; only the stimulus tables and spike times are read.
16	
17	This is a repeat attempt, made blind to the earlier ones.
18	
19	The claims on stimulus sets 1 and 2 are tested through the preprint's per-unit tables, which name the
20	visually responsive units and their neuropil; the dandiset itself marks neither. The claims that need the
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 901,
 "limit": 900,
 "allow_large": true
}
```

```
901	S(c) SI > 0.33: selective 22; CB 18; MB 4; MB+Ped 4; other {}
902	S(c) SI >= 0.33: selective 22; CB 18; MB 4; MB+Ped 4; other {}
903	expected 47 +/- 4.7, 35 +/- 3.5, 11 +/- 1.1
904	table's own SI (preprint values), set 1 units in dandiset sessions: 47 selective
905	by wasp: {'Wasp 11': '2 (0 CB)', 'Wasp 14': '2 (0 CB)', 'Wasp 17': '1 (0 CB)', 'Wasp 2': '1 (1 CB)', 'Wasp 3': '26 (26 CB)', 'Wasp 4': '13 (6 CB)'}
906	variant link (largest difference <= 0.1): selective 42; CB 30; MB 11
907	
908	
909	##### CELL 41 markdown
910	**Result: reproduced under S(a) with the link by front wasp SI: 45 selective units, 33 in the lateral
911	protocerebrum and 11 in the mushroom bodies, each within tolerance, the lateral protocerebrum holding the
912	most. Under the variant link (largest difference <= 0.1) the counts are 42, 30 and 11, and the first two
913	fall outside; under S(b) and S(c) the counts are lower (32 and 22 selective).**
914	The table itself gives 47, and the units were linked by matching the table's indices, so this shows that the
915	dandiset's spikes give the published indices; it is not an independent count.
916	
917	##### CELL 42 markdown
918	## wasp-cell-count
919	
920	> 77 wasp cells (front wasp selective units in the lateral protocerebrum) were recorded across all
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1801,
 "limit": 910,
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1801	    for _ in range(n):
1802	        fcv, bcv = [], []
1803	        for k, (fm, bm) in FM.items():
1804	            pick = rng.choice(len(fm), 10, replace=False)
1805	            fcv.append(cv(fm.to_numpy()[pick])); bcv.append(cv(bm))
1806	        t = stats.ttest_rel(fcv, bcv, nan_policy="omit")
1807	        out.append((t.statistic, t.pvalue, int(np.isnan(fcv).sum())))
1808	    return np.array(out)
1809	
1810	
1811	for k in (0, 1000, 2000, 3000, 4000):
1812	    rng = np.random.default_rng(seed("face-cv-subsampled", k))
1813	    five = subsample(rng, 5)
1814	    many = subsample(np.random.default_rng(seed("face-cv-subsampled", k + 1)), 1000)
1815	    ok = (many[:, 1] < 0.05) & (many[:, 0] > 0)
1816	    print(f"seed +{k}: 5 draws t = {np.round(five[:, 0], 2)}, max p = {five[:, 1].max():.2g}; 1000 draws with p < 0.05 and face CV higher: "
1817	          f"{ok.mean():.1%} (draws with a cell's CV undefined, left out of that draw's test: {int((many[:, 2] > 0).sum())})")
1818	--- OUT
1819	/tmp/ipykernel_2998/593559752.py:2: RuntimeWarning: invalid value encountered in scalar divide
1820	  return np.std(x, ddof=1) / np.mean(x)
[... 889 more lines not kept]
```

```
1	# Jernigan et al. (2026) from dandiset 000578
2	
3	Tests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052), on wasp
4	neurons selective for the faces of other wasps, on
5	[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550). The dandiset holds one file per
6	wasp (31 wasps, four stimulus sets) with the raw recording, the stimulus images and table, and every
7	spike-sorted unit. This is a repeat attempt, made blind to the earlier ones.
8	
9	The units in the files carry no mark of which ones the paper analysed (the visually responsive units),
10	no channel or neuropil, and ids renumbered from the paper's. For stimulus sets 1 and 2 the preprint's
11	per-unit tables supply the units and their neuropils; they are linked to the dandiset's units by their
12	selectivity indices, with the front wasp index agreeing for 96% of the table's units. The claims on sets 3 and 4, and the counts
13	over all four sets, are blocked.
14	
15	| Claim | Outcome |
16	|---|---|
17	| Unit link by the table's unit numbers | Partially reproduced (most numbers exist, most name another unit; linked by selectivity indices instead) |
18	| Units and wasps per stimulus set | Partially reproduced |
19	| Example units 186, 270, 365 prefer front wasps | Reproduced |
20	| Other categories' SI centred near 0 | Reproduced (sets 1 and 2) |
[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "jernigan-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
2	# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
7	# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
8	# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
9	# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
10	# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
11	# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
12	# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
13	# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
14	# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
15	# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
16	# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
17	# recording metadata of Table S1 for 28 wasps (stimulus sets 1 to 3; the stimulus set 4 wasps are
18	# missing). No PDF was supplied and no figure was read; no number below is read from a figure.
19	#
20	# Code read. None. The paper links no repository; its code is Data S9, not supplied. Two details
[... 1051 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "wasp.py"
}
```

```
1	"""Loading and measures for Jernigan et al. (2026) on dandiset 000578.
2	
3	Streams the NWB files of the pinned version with remfile and h5py, and reads
4	only the stimulus table and the units' spike times (the raw voltage traces and
5	the stimulus videos are not read).
6	
7	Where the parameters come from:
8	- Total response window 0 to 1080 ms after onset: STAR Methods, "Stimulus
9	  category selectivity" and "Quantification and Statistical Analyses".
10	- Selectivity index (SI): STAR Methods, "Stimulus category selectivity". The
11	  handling of front wasp, front silhouette and scramble follows the readings
12	  S(a), S(b), S(c) of the claims file.
13	- Net rate: STAR Methods, "Quantification and Statistical Analyses" (mean rate
14	  in the 40 ms before onset over the session, subtracted per trial).
15	- Peak window: chosen by hand per unit in the paper and not given; the readings
16	  P(b) (0 to 600 ms) and P(c) (200 ms centred on the peak of the mean front wasp
17	  PSTH in 10 ms bins within 0 to 600 ms) of the claims file.
18	- 10 ms bins for counting spikes: a standard choice that cannot change a result,
19	  as every window used is a whole number of 10 ms bins.
20	"""
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import re,csv,json,base64,os,yaml
from collections import Counter
t=open('paper/10.1016-j.cell.2026.10.052.txt').read()
for k in ['tip of the','inserted through','silhouette selective','Peak firing rate was also','quickly dropped','standardized face','without body','head only|only the head','scrambl\w+ (?:image|by|the pixel|were)','GAM','patternize','landmark','averaged across all','across faces compared','body shape','GEO|github|DANDI','0\.2 to front','ranked']:
    for m in list(re.finditer(k,t))[:5]:
        print('##',k,m.start(),':',t[max(0,m.start()-350):m.end()+450].replace('\n',' '));print()
a=yaml.safe_load(open('jernigan-2026-02.yaml')); c=yaml.safe_load(open('jernigan-2026.yaml'))
print(len(c['claims']),len(a['outcomes']),Counter(o['outcome'] for o in a['outcomes']))
print({x['id'] for x in c['claims']}^{o['claim'] for o in a['outcomes']})
print([(o['claim']) for o in a['outcomes'] if o.get('assumed')])
print(Counter(f.get('severity') for f in a['findings']))
v={r['claim']:r for r in a['verifications'][0]['results']}
for o in a['outcomes']:
    r=v[o['claim']]
    if r['outcome']!=o['outcome']: print('DIFF',o['claim'])
import pandas as pd
T=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-1.csv')
print(T[T.CellID.isin(['05May2022_237','14Mar2022_403'])].T)
m=pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-4.csv');print(m.describe());print(m.head())
print(pd.read_csv('paper/10.1016-j.cell.2026.10.052.supp-media-5.csv').to_string())
nb=json.load(open('reproduce_jernigan_2026.ipynb'))
for i,x in enumerate(nb['cells']):
    print(i,x.get('id'),x['metadata']) if x['cell_type']=='code' else None
    n=0
    for o in x.get('outputs',[]):
        if 'image/png' in o.get('data',{}):
            open(f"{os.environ['TMPDIR']}/im{i}_{n}.png",'wb').write(base64.b64decode(''.join(o['data']['image/png'])));n+=1
E
python3 $TMPDIR/c.py > $TMPDIR/c.txt 2>&1; wc -c $TMPDIR/c.txt; head -c 28000 $TMPDIR/c.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
from scipy import stats
print(stats.t.ppf(.975,32),[2*stats.t.sf(x,32) for x in (2.5,2.42,2.28,2.17,2.11,2.06,2.04,2.03)])"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy import stats
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
tail -c 7200 $TMPDIR/c.txt; ls $TMPDIR/*.png; grep -n "scramble" paper/10.1016-j.cell.2026.10.052.txt | cut -c1-900 | grep -i "pixel\|matlab\|created" | head; grep -n "bodies in the\|phenotype space" -A6 paper/10.1016-j.cell.2026.10.052.txt | cut -c1-1500 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('reproduce_jernigan_2026.ipynb'))
for i,x in enumerate(nb['cells']):
    print(i,x['cell_type'][0],x.get('id'),(x['metadata'] or ''))
E
```

```
0 m 92a38576 
1 c 1f00afef {'execution': {'iopub.execute_input': '2026-12-28T23:07:13.270195Z', 'iopub.status.busy': '2026-12-28T23:07:13.269975Z', 'iopub.status.idle': '2026-12-28T23:07:18.943389Z', 'shell.execute_reply': '2026-12-28T23:07:18.942309Z'}}
2 m 4b024fa2 
3 c a71bae28 {'execution': {'iopub.execute_input': '2026-12-28T23:07:18.945234Z', 'iopub.status.busy': '2026-12-28T23:07:18.944944Z', 'iopub.status.idle': '2026-12-28T23:08:38.025114Z', 'shell.execute_reply': '2026-12-28T23:08:38.024084Z'}}
4 m baeaa241 
5 c 9813e4d4 {'execution': {'iopub.execute_input': '2026-12-28T23:08:38.026950Z', 'iopub.status.busy': '2026-12-28T23:08:38.026740Z', 'iopub.status.idle': '2026-12-28T23:09:21.785986Z', 'shell.execute_reply': '2026-12-28T23:09:21.784897Z'}, 'tags': ['sanity']}
6 m bc657172 
7 c bd25bf04 {'execution': {'iopub.execute_input': '2026-12-28T23:09:21.787709Z', 'iopub.status.busy': '2026-12-28T23:09:21.787538Z', 'iopub.status.idle': '2026-12-28T23:09:21.804979Z', 'shell.execute_reply': '2026-12-28T23:09:21.803942Z'}, 'tags': ['sanity']}
8 c 041144be {'execution': {'iopub.execute_input': '2026-12-28T23:09:21.806768Z', 'iopub.status.busy': '2026-12-28T23:09:21.806606Z', 'iopub.status.idle': '2026-12-28T23:09:21.811251Z', 'shell.execute_reply': '2026-12-28T23:09:21.810409Z'}, 'tags': ['finding-wasp19-onsets']}
9 c 251ea75d {'execution': {'iopub.execute_input': '2026-12-28T23:09:21.812815Z', 'iopub.status.busy': '2026-12-28T23:09:21.812637Z', 'iopub.status.idle': '2026-12-28T23:09:21.816616Z', 'shell.execute_reply': '2026-12-28T23:09:21.815560Z'}, 'tags': ['finding-set4-labelled-set3']}
10 m c67ff869 
11 c 8987f0a2 {'execution': {'iopub.execute_input': '2026-12-28T23:09:21.818268Z', 'iopub.status.busy': '2026-12-28T23:09:21.818105Z', 'iopub.status.idle': '2026-12-28T23:09:22.218038Z', 'shell.execute_reply': '2026-12-28T23:09:22.217120Z'}, 'tags': ['sanity']}
12 m 14b1490e 
13 c 7840ff91 {'execution': {'iopub.execute_input': '2026-12-28T23:09:22.219866Z', 'iopub.s
[... 111 more lines not kept]
```

**Agent**

I've checked the record and the notebook against each other. Three things are left to look at: the face segmentation figure, two unlinked table cells, and the paper's GAM text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os,csv,statistics as s
nb=json.load(open('reproduce_jernigan_2026.ipynb'))
for i in (75,102):
    n=0
    for o in nb['cells'][i]['outputs']:
        if 'image/png' in o.get('data',{}):
            open(f"{os.environ['TMPDIR']}/im{i}_{n}.png",'wb').write(base64.b64decode(''.join(o['data']['image/png'])));n+=1
R=list(csv.DictReader(open('paper/10.1016-j.cell.2026.10.052.supp-media-1.csv')))
for r in R:
    if r['CellID'] in('05May2022_237','14Mar2022_403'): print(r)
R4=list(csv.DictReader(open('paper/10.1016-j.cell.2026.10.052.supp-media-4.csv')))
print(R4[0]); k=[c for c in R4[0]]
print('padj<.05',sum(float(r['padj'])<.05 for r in R4), 'med F',s.median(float(r['F']) for r in R4))
for r in csv.reader(open('paper/10.1016-j.cell.2026.10.052.supp-media-5.csv')): print(r[:8])
t=open('paper/10.1016-j.cell.2026.10.052.txt').read()
i=t.find('Second, we calculated selectivity in 40'); print(t[i:i+1500])
i=t.find('Generalized additive'); 
for w in ('4D','( D )'):
    j=t.find('SI over',90000)
i=t.find('Example wasp cell',88000);print(t[i-200:i+3500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Wasp 10" paper/*media-5.csv; grep -c . paper/*media-3.csv; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im102_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im75_0.png"
}
```

Result: no output.

**Agent**

**Verifier report, round 2: jernigan-2026-02 on DANDI:000578 v0.261027.1550**

I worked from the printed outputs, the figures, the paper text and the preprint tables. I did not re-run the notebook or open any NWB data. The `questions/` file that the record cites was not supplied. By my count, the claims file has 45 claims. The record has 45 outcomes: 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked.

## 1. Outcomes and assumptions

**I agree with 44 of the 45 outcomes.** This includes the five changed since round 1: data-s1-unit-link, figs5-tip-of-shank, figs3a, figs6b and scramble-mantel-null. The 15 blocks stand.

**I disagree on fig4d-scramble-si-declines (recorded: partially reproduced). I would now say reproduced, which changes my round-1 view.**
- The criterion asks for two things: scramble SI lower than both others with p < 0.05, and the scramble smooth "falls below both after its first peak bin".
- Cell 75 shows both. The p-values are below 1e-8. In the observed means and the 6 df fit, scramble is below both in every bin from 100 to 540 ms.
- The notebook grades on "below both throughout", which neither the criterion nor the paper says ("quickly dropped lower … particularly after the initial onset response").
- If partial is kept, that reading should be stated as an assumption and marked `assumed: true`.

**Assumptions**

| Claim | Marked | Assessment |
|---|---|---|
| fig2g, figs6b, lmm-face-population | yes | Stated and reasonable. |
| fig5e and the five Mantel claims | yes | Stated and reasonable. The segmentation figure (cell 102) shows aligned faces and clean colour classes. |
| wasp-cell-count | yes | **Not stated.** No deviation says what is assumed. It is the link rule: 33 cells pass, but 30 under the variant link fall below 31.5. |
| figs5-tip-of-shank | **no** | **Should be marked.** With depth 0 as the tip, as the claims file reads it, neither set holds and the outcome would be not reproduced. The assumption itself is reasonable: cells 18 and 46 put the mushroom bodies at small depth. |

**Claims file misreadings or tensions**
- figs5 reads depth 0 as the tip, but the paper's insertion route and the table's depths indicate the opposite. It also calls the bins "about 250 um", while cell 46 shows 200 µm.
- figs4 follows the Methods' "for one wasp cell", while the files hold head-only faces in four recordings (cell 37). The record reports this.

## 2. Sentences the outputs do not support

**Wrong or contradicted**
- **Cell 85:** "no draw has p < 0.05". Only the largest p per seed is printed. With df 32, |t| above about 2.04 is significant, and cell 84 prints t = -2.5, -2.42, -2.28, -2.17, -2.11 and -2.06. Those draws are significant with *body* CV higher. The outcome is unaffected.
- **README:** "with those labels the face over body result of Figure 5 reverses". The Table S2 finding says the same. The direction flips, but t = -1.852 and p = 0.073 (cell 78). "Is not found, and the direction flips" would be supported.
- **Cell 117:** "for each claim that rests on set 1 wasp cells". Cell 118 does not repeat fig4a-variance, face-cv-subsampled, fig5d or the per-cell mixed models.
- **Cell 119:** "no outcome above changes", and the record's wasp-cell-count response, "none changes outcome". These go too far for the same reason. The next sentence of cell 119 also says the fig2g counts fall below tolerance, which would change that outcome.
- **Record, mb-mantel-null response:** "the result is worded as conditional on the space". Cell 111 does not say so; only the Summary and README do.
- **Cell 76:** "but not later". In the observed means, scramble is below both in 16 bins, of which 12 lie in 100 to 540 ms, so 4 are later.

**Not shown by any printed output**
- **Cell 116 and the figs9 notes:** the 3 significant wasp 3 tests are "all with the brown raster, P(b) and the first 3 neural PCs". Cell 115 prints only the one with the smallest p.
- **Cell 44 and the wasp-cell-count notes:** the two missing table cells "did not link". Cell 43 prints only that they are absent. The table SI of 05May2022_237 is 0.3314, so it could have linked and fallen just below 0.33.
- **Mistyped-scramble finding:** "In the files of wasps 2, 3 and 4". Cell 108 pools the cells with a union and an intersection, so it shows this for at least one file. The Summary names only wasp 4's file. "Ten scrambles" is not printed.
- **Same finding:** "the files do not settle it" was not tested. The Methods build scrambles from each face's pigment pixel counts, so comparing colour counts with face_649 might settle it.

**Overstated**
- **Cell 91:** "the images are identical across the three files". Cell 90 compares 3 of the 30 faces. The README and the fig5c notes should also say it is a sample.
- **Summary and README:** electrode locations "do not match" or "disagree with" the published neuropils. Agreement is 38 to 93% (cell 18), so "only partly match" is accurate.
- **Paper finding on figs4:** the 53 units "match … the 55 units". They are near 55, not equal.
- **Cell 10 (method text):** onsets "shifted by 0.9 s". Cell 11 uses the window from -600 to 0 ms.

All other Result sentences, Summary rows, README rows and record notes match the outputs.

**My round-1 reasons** are given faithfully. For figs10 and set3-pigment, my "As above" was expanded with the example-unit reason. The more direct reason is that set 3 wasp cells cannot be identified.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 shank orientation | Resolved, apart from the missing `assumed` mark |
| B2 link rule | Mostly resolved, see below |
| B3 face space | Resolved: cited method, six spaces, 108 tests per population |
| B4 body CV | Resolved as far as the files allow. Labels match names in 17 of 17 files, and 27 of 33 cells exceed their shuffles; Table S2 has none |
| B5 F-test bias | Resolved, with a shuffle control and a finding |
| B6 peak windows for fig4b | Resolved |
| B7 fig4d model | Resolved; it leads to my changed view |
| B8 media-3, B9 set 2 correlation, B10 convergence, B11 scope | Resolved |
| B12 figs4 population | Resolved |
| B13 ordering claim | Resolved by removal |

**What remains that bears on a conclusion**
1. **fig4d:** the outcome depends on a "throughout" reading that is not in the criterion.
2. **figs5:** set 1 holds because of one animal. Wasp 3 gives 25 of the 32 units in the last quarter. Without it, that quarter has 7 units and the second quarter has 9 (derived from cell 46). The result should say so.
3. **The "stricter" link is not strict.** In set 1, 53.6% of units matched to the wrong session pass it, against 50.2% for the rule used (cell 13). Cell 14 and the record omit this.
4. **The strict link may drop the wrong cells.** It removes 281 and 343, whose face CVs match Table S2 within 0.01. It keeps 412, whose face CV is off by 0.17 and whose runner-up is almost tied (0.073 against 0.077, cell 78).
5. **fig5d is weak evidence.** No single cell discriminates faces (cell 93), and no cell's face CV exceeds its shuffles (cell 90). Noise alone could give different top faces and low correlations. The result should say this.
6. **fig4b per-stimulus readings are biased.** They compare single wasp trials with silhouettes averaged over about 16 presentations, which inflates the wasp CV. The headline t of -9.96 is one of these. The per-trial readings (-5.41 and -5.54) still support the outcome.
7. **figs4 silhouette population:** it was one of six alternatives tried after the fact. The result cell and notes should say so, as the response does.

Items 2 to 7 do not change an outcome.

## 4. Critical findings

**No finding is rated `critical`.** The record has 4 major, 5 minor and 6 unrated findings; the unrated ones are about the paper.

I would not raise any to critical:
- **Electrode locations (major):** this is the closest case, as it concerns area labels in seven files, including those of all 33 set 1 wasp cells. Cell 18 supports it. The scatter along the shank is visible in the files, and no unit is linked to a channel, so major is right.
- **Renumbered unit ids (major):** supported by cells 13 and 15. The files do not claim the ids are the paper's, so major is right.
- **Wasp 19 onsets (major):** supported by cell 8 and evident from the values.

Three minor findings name no cell. Cell 5 shows the 1.4 s spacing and cell 7 shows the missing trials. No output shows the `_sil` suffix or the three undescribed set 2 categories.

## End of run

21 turns, 3 minutes, $2.32 at API prices, result: success.
