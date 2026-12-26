# zhang-2022 · author-revise-1 · run 51910200494

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls . entries/zhang-2022 transcripts/zhang-2022 paper questions; wc docs/protocol.md; cat transcripts/zhang-2022/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5198ec38-cf45-4958-b579-fd7eabc3de53/tool-results/bomz8xk8r.txt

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
Sat Dec 26 06:43:57 UTC 2026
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
.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
[... 483 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45,
 "limit": 400
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 445
}
```

```
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
451	  memory, record the claim as blocked, `too_large`, with the estimate, and do
452	  not run it. To survey the dataset, read each file's
453	  metadata and array shapes, not its data.
454	
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/zhang* claims/zhang* questions/zhang* executed/zhang* summaries/zhang* 2>&1; wc entries/zhang-2022/*; cat entries/zhang-2022/entry.yaml entries/zhang-2022/README.md entries/zhang-2022/rsc.py
```

```
ls: cannot access 'questions/zhang*': No such file or directory
attempts/zhang-2021-01.yaml
attempts/zhang-2022-01.yaml
claims/zhang-2021.yaml
claims/zhang-2022.yaml
summaries/zhang-2021-01.md

executed/zhang-2022:
reproduce_zhang_2022.ipynb
result.json
    66   1468   8854 entries/zhang-2022/README.md
    24    149   1113 entries/zhang-2022/entry.yaml
  2336  14282 111099 entries/zhang-2022/reproduce_zhang_2022.ipynb
     8      8     63 entries/zhang-2022/requirements.in
  1277   2572 103766 entries/zhang-2022/requirements.lock.txt
   273   1589  11014 entries/zhang-2022/rsc.py
  3984  20068 235909 total
schema_version: 1
name: zhang-2022
type: reproduction
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n######## {i} {c['cell_type']} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t: print('--- OUT\n'+t)
E
wc $TMPDIR/nb.txt; echo $TMPDIR; ls -la executed/zhang-2022; cat executed/zhang-2022/result.json | head -40
```

**Agent calls Bash**

```bash
cat attempts/zhang-2022-01.yaml
```

```
1942  19904 131934 /tmp/claude-1001/nb.txt
/tmp/claude-1001
total 196
drwxr-xr-x 3 runner runner   4096 Dec 26 06:20 .
drwxr-xr-x 3 runner runner   4096 Dec 26 06:43 ..
-rw-r--r-- 1 runner runner    313 Dec 26 06:20 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 06:19 .venv
-rw-r--r-- 1 runner runner 179349 Dec 26 06:20 reproduce_zhang_2022.ipynb
-rw-r--r-- 1 runner runner    167 Dec 26 06:20 result.json
{
 "entry": "zhang-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_zhang_2022.ipynb",
   "ok": true,
   "seconds": 95,
   "error": null
  }
 ]
[... 1 more lines not kept]
```

```
<persisted-output>
Output too large (62.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5198ec38-cf45-4958-b579-fd7eabc3de53/tool-results/b8t0k6h1z.txt

Preview (first 2KB):
schema_version: 3
id: zhang-2022-01
datasets:
  - archive: figshare
    id: '21647423'
    version: '1'
    doi: 10.6084/m9.figshare.21647423.v1
    relation: primary
paper: doi:10.1523/jneurosci.0619-22.2022
date: 2026-12-26
entry: zhang-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
wc claims/zhang-2022.yaml; head -c 30000 claims/zhang-2022.yaml
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5198ec38-cf45-4958-b579-fd7eabc3de53/tool-results/bz2xcar2v.txt

Preview (first 2KB):
 1397 11564 75278 claims/zhang-2022.yaml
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
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 640
}
```

```
1	
2	######## 0 markdown None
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
[... 620 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 640,
 "limit": 650
}
```

```
640	--- OUT
641	vanilla 1: mean BD score 0.024 (paper 0.07), t(8) = 0.17, p = 0.87
642	lemon 1: mean BD score -0.027 (paper 0.04), t(8) = -0.22, p = 0.83
643	lemon 2: mean BD score -0.020 (paper -0.09), t(8) = -0.11, p = 0.92
644	vanilla 2: mean BD score 0.046 (paper 0.08), t(8) = 0.27, p = 0.79
645	boxcar curves (Methods), p: [np.float64(0.88), np.float64(0.82), np.float64(0.88), np.float64(0.89)]
646	six cells of reading (a), p: [np.float64(0.73), np.float64(0.34), np.float64(0.8), np.float64(0.29)]
647	
648	
649	######## 25 markdown None
650	**Result: reproduced, on an assumption.** The BD scores of the nine BC-TD cells do not differ from zero in any compartment (means -0.027 to 0.046, p 0.79 or more), and the same holds with boxcar curves.
651	
652	######## 26 markdown None
653	## Figure 2B: share of WC-TD cells
654	
655	> Twenty-nine of the 67 TD cells (43%) are within-compartment tetradirectional (WC-TD).
656	>
657	> Claim `fig2b-wc-td-share`
658	
659	######## 27 code ['claim:fig2b-wc-td-share']
[... 630 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1290
}
```

```
1290	    tested.add(u)
1291	    ok = [curve(u, p) is not None and K.r[(u, p)] > K.shuf_r[(u, p)] for p in trials]
1292	    if not any(ok[i] and ok[i + 1] and ok[i + 2] for i in range(len(ok) - 2)):
1293	        continue
1294	    for p in trials[2:]:
1295	        turn = (K.rotation[(u, p)] - K.rotation[(u, final[u])]) % 360
1296	        if turn == 0 or curve(u, p) is None:
1297	            continue
1298	        lag = cross_clockwise(curve(u, final[u]), curve(u, p)).argmax() * 6
1299	        dp = (K.mxPFD[(u, final[u])] - K.mxPFD[(u, p)]) % 360                    # clockwise
1300	        rows.append((u, b.grp[u], p, int(turn), int(lag), round(dp), away(lag, turn) < away(lag, 0), away(dp, turn) < away(dp, 0)))
1301	c = pd.DataFrame(rows, columns=["uci", "grp", "trial", "card turned", "(a) shift", "(b) change in PFD", "a", "b"])
1302	print("MD cells with rotated-cylinder trials", len(tested), "| with three consecutive 1-box trials above the shuffle", c.uci.nunique())
1303	for r, name in (("a", "(a) cross-correlogram"), ("b", "(b) preferred direction")):
1304	    g = c.groupby("uci")[r]
1305	    print(f"{name}: follow the card in every rotated trial {int(g.all().sum())}, in some {int((g.any() & ~g.all()).sum())}, in none {int((~g.any()).sum())}; trials {int(c[r].sum())}/{len(c)}")
1306	print("median distance of the shift from the card's turn, degrees:", np.median(away(c["(a) shift"], c["card turned"])))
1307	print("by rat, (a) in every trial:", by_rat(c.groupby("uci").a.all().index, c.groupby("uci").a.all().values))
1308	print(c[~c.a].to_string(index=False))
1309	--- OUT
[... 634 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhang-2022.yaml",
 "offset": 20,
 "limit": 480
}
```

```
20	#   910, 911, 912, 973, 974, 975, 976.
21	# - Environments. 4-box, 120 x 120 cm, four square compartments (lemon 1, lemon 2, vanilla 1,
22	#   vanilla 2) turned by 90 degrees from one to the next. 2-box, two 120 x 60 cm rectangles (lemon,
23	#   vanilla) turned by 180 degrees. 1-box, an open arena of 100 cm diameter (2-box experiment) or a
24	#   cylinder of 80 cm with a cue card (all 4-box sessions and a few 2-box sessions).
25	# - A session has seven trials (Table 1). 1 1-box, 2 box baseline, 3 box rotated, 4 and 5 door closed
26	#   (one half each), 6 final box baseline, 7 1-box. Box trials last 16 min (4-box) or 10 min (2-box),
27	#   door-closed trials 8 or 5 min, 1-box trials 8 or 10 min. Two dark trials follow in some 4-box
28	#   sessions (n = 28), and extra trials with a rotated cylinder in 8 2-box and 43 4-box sessions.
29	# - Variables. Spike times of sorted units, head direction and position at 50 Hz from two LEDs, LFP,
30	#   waveforms, and the recording depth with histology.
31	# - The paper says "Summarized datasets are available on Figshare" (Data availability).
32	#
33	# Groups. HD, classic head direction cell. TD, tetradirectional (4-box). BD, bidirectional (2-box).
34	# MD, TD and BD together. BC, between-compartment (the pattern appears only across compartments). WC,
35	# within-compartment (the pattern appears inside single compartments).
36	#
37	# Shared methods, cited by number in the criteria. All are from Materials and Methods, Electrophysiological
38	# data analyses, in the subsection named.
39	# M1 Tuning curve (HD polar plot). Per trial, never combining trials, 60 bins of 6 degrees, spikes over
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/zhang-2022.yaml",
 "offset": 500,
 "limit": 897
}
```

```
500	    two dark trials (t(24) = −0.52, p = 0.61)
501	  statistics:
502	  - about: TD score over light, dark 1 and dark 2
503	    test: repeated-measures ANOVA
504	    statistic: F(2,78) = 5.26
505	    p: 0.007
506	  - about: Rayleigh vector length over light, dark 1 and dark 2
507	    test: repeated-measures ANOVA
508	    statistic: F(2,78) = 3.36
509	    p: 0.04
510	  - about: TD score, light against dark 1
511	    test: t-test
512	    statistic: t(27) = 2.51
513	    p: 0.018
514	  - about: TD score, dark 1 against dark 2
515	    test: t-test
516	    statistic: t(24) = -0.36
517	    p: 0.725
518	  - about: Rayleigh vector length, light against dark 1
519	    test: t-test
[... 877 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhang-2022-01.yaml",
 "offset": 24
}
```

```
24	  - claim: fig1-td-cells-4box
25	    outcome: blocked
26	    blocked_by: data_missing
27	    notebook: reproduce_zhang_2022.ipynb
28	    output: finding-unselected-cells
29	    notes: The deposit holds only cells already selected as TD, BD or HD, 142 of the 743 cells of the
30	      4-box experiment, so the share cannot be tested. What is there agrees with the paper. The 67 TD
31	      cells are present with the paper's count per rat, all meet the TD criteria in both box baselines
32	      with the deposited measures, and their mean firing rate is 5.02 Hz (paper 5.0).
33	  - claim: fig1-hd-cells-4box
34	    outcome: blocked
35	    blocked_by: data_missing
36	    notebook: reproduce_zhang_2022.ipynb
37	    output: finding-unselected-cells
38	    notes: The deposit holds only selected cells, 142 of 743 in the 4-box experiment, so the share cannot
39	      be tested. The 75 HD cells are present with the paper's count per rat and all meet the HD criteria
40	      in both box baselines.
41	  - claim: table2-td-after-2box-experience
42	    outcome: blocked
43	    blocked_by: data_missing
[... 930 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; R= date -u; grep -n -i -E "door|adjacent|diagonal|Table 2|dysgranular|granular" $R/paper/*.txt | cut -c1-900 | head -60; ls $R/questions/li-2015 | head -3; head -30 $R/questions/README.md
cat > dev.py <<'E'
import sys,json,pickle,os
sys.path.insert(0,'entries/zhang-2022')
import rsc
if not os.path.exists('D.pkl'):
    d=rsc.load(); pickle.dump(d,open('D.pkl','wb'))
    z=rsc.open_zip(); os.makedirs('zipcode',exist_ok=True)
    for i in z.infolist():
        if i.file_size and i.file_size<2e6 and not i.filename.endswith('.mat'):
            open('zipcode/'+i.filename.replace('/','__'),'wb').write(z.read(i))
E
$R/executed/zhang-2022/.venv/bin/python dev.py; ls -la D.pkl; ls zipcode | wc -l; ls zipcode | grep -v _packed | head; cat zipcode/*README*
```

Result: not kept, because it reads the paper's text.

**Agent**

The data are loaded. Next I'm reading the deposited code, which settles several of the verifier's "could not check" points.

**Agent calls Bash**

```bash
cd $TMPDIR/zipcode; ls -S | head -70; F=$(ls | grep 'contest_v2.m$'); wc -l $F; grep -n -i -E "comp_poly|clockwise|rotation|lemon|vanilla|door|shuf|TDscore|tuningscore|mapHD|burst|isi" $F | cut -c1-220 | head -150
```

```
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsspdfest3d.m
ForFigshare__Code__contest_v2_packed__contest_v2_dependencies__mmpolar.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__mmpolar.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__graphDATA.m
ForFigshare__Code__contest_v2_packed__contest_v2.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsspdfest2d.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__figEBCcell.m
ForFigshare__Code__contest_v2_packed__contest_v2_dependencies__figCONT2.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsseval1d.m
ForFigshare__Code__contest_v2_packed__contest_v2_dependencies__contmap.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsseval3d.m
ForFigshare__Code__contest_v2_packed__contest_v2_dependencies__figCONT.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bssevalnd.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsspdfest1d.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsspdfestnd.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsseval.m
ForFigshare__Code__egoTEST_v2_packed__egoTEST_v2_dependencies__bsseval2d.m
ForFigshare__Code__contest_v2_packed__contest_v2_dependencies__figCOMP1.m
ForFigshare__Code__contest_v2_packed__contest_v2_dependencies__mapHD.m
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/zipcode; for n in mapHD.m tuningscore.m; do f=$(ls | grep -i "__$n$" | head -1); echo "=== $f"; cat -n $f; done; grep -l -i -E "burst" *; sed -n '640,740p' paper/*.txt | head -5 >/dev/null; sed -n '185,592p' paper/*.txt | paste -sd'|' | cut -c1-9000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; P= sed -n '109,140p' $P/paper/*.txt; cat > ls.py <<'E'
import pickle,sys
sys.path.insert(0,'entries/zhang-2022')
D=pickle.load(open('D.pkl','rb')); print(len(D.columns)); print(list(D.columns))
E
$P/executed/zhang-2022/.venv/bin/python ls.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/zipcode; F=ForFigshare__Code__contest_v2_packed__contest_v2.m; sed -n '1,125p;140,245p' $F | cut -c1-210; echo =======; sed -n '295,440p' $F | cut -c1-210
```

```
function contest_v2(varargin)
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%   A function for analysing the 2-box/4-box data, created for Ningyu's experiment
%   This uses the sdata structure generated by klustest, also the part_config in klustest
%   must be set up with this function in mind (i.e. fields for etype and rtype must be in part_config before this function is run)
%   It can run on a single tetrode and cluster:
%   contest(out_name,tetrodes,clusters)
%
%%%%%%%% Inputs
%   tetrodes = (default = 1:16) the tetrodes to run on in a vector format (i.e. [1 2 3 4 5 6] would run on tetrodes 1 to 6)
%   clusters = (default = 0) the clusters to run on, set this to 0 to run on all clusters
%
%%%%%%%% Comments
%   01/07/17 created
%   01/07/17 used loading sdata etc from klustest3, started adding polygon maze wire frame
%   02/07/17 moved to v2, using a different numbering convention for maze parameters
%   02/07/17 added figCOMP1 - first behavioural figure function
%   03/07/17 spike data is now divided between compartments etc, saved to sdata
%   04/07/17 added spike plots and HD figures
%   05/07/17 save index for position and spikes instead of the actual data
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a1.py <<'E'
import pickle,sys,warnings
warnings.filterwarnings("ignore")
sys.path.insert(0,'entries/zhang-2022')
import json,numpy as np,pandas as pd
nb=json.load(open('entries/zhang-2022/reproduce_zhang_2022.ipynb'))
import rsc
rsc.load=lambda: pickle.load(open('/tmp/claude-1001/D.pkl','rb'))
import io,contextlib
def run(idx):
    for i in idx:
        c=nb['cells'][i]
        if c['cell_type']=='code':
            with contextlib.redirect_stdout(io.StringIO()): exec(''.join(c['source']),globals())
E
cat > a2.py <<'E'
from a1 import *
import a1
run([1,3,5,7,9]); globals().update({k:v for k,v in vars(a1).items() if not k.startswith('__')})
# vector length diff
rows=[]
for u in ALL:
    M=b.compartment_hd_maps[u].reshape(2,60,-1)
    for k in range(M.shape[2]):
        st=b.loc[u,f"compartment_r_{k+1}"]; m=M[1,:,k]
        fromcurve=abs((m*np.exp(1j*THETA)).sum())/m.sum()
        mine=rsc.vector_length(raw[u]["c"][k],raw[u]["n"][k])
        rows.append((u,k,st,mine,fromcurve,mine-st,fromcurve-st,raw[u]["c"][k].sum()))
t=pd.DataFrame(rows,columns="u k stored mine fromcurve d1 d2 nsp".split())
print(t.d1.abs().describe(percentiles=[.5,.9,.99])); print((t.d1.abs()>0.001).sum(),(t.d2.abs()>0.001).sum()); print(t.reindex(t.d1.abs().sort_values(ascending=False).index).head(12).to_string())
for u in ALL[:3]:
    print(u, {k: b.loc[u,k] for k in ('r','compartment_r_1','r2','compartment_r2_1','compartment_BD_1','compartment_TD_1','shuf_r')})
# r2,r4
for f,n in ((2,'r2'),(4,'r4')):
    d=[abs(rsc.vector_length(raw[u]["c"][k],raw[u]["n"][k],f)-b.loc[u,f"compartment_{n}_{k+1}"]) for u in ALL for k in range(len(raw[u]["n"]))]
    print(n,np.percentile(d,[50,90,99,100]))
g=[];
for u in ALL:
    M=b.compartment_hd_maps[u].reshape(2,60,-1)
    for k in range(M.shape[2]):
        a=rsc.autocorr(M[1,:,k]); g.append((abs(rsc.bd_score(a)-b.loc[u,f"compartment_BD_{k+1}"]),abs(rsc.td_score(a)-b.loc[u,f"compartment_TD_{k+1}"])))
print('scores',np.percentile(g,[50,99,100],axis=0))
E
executed/zhang-2022/.venv/bin/python a2.py
```

```
count    935.000000
mean       0.002726
std        0.003769
min        0.000006
50%        0.001393
90%        0.006778
99%        0.016355
max        0.039291
Name: d1, dtype: float64
539 0
                    u  k    stored      mine  fromcurve        d1        d2   nsp
331  978.20062019.4.1  1  0.400371  0.439662   0.400188  0.039291 -0.000183   179
706  974.14052019.1.3  2  0.450465  0.417646   0.450259 -0.032819 -0.000206   119
394  892.03022018.1.1  2  0.120951  0.153068   0.120895  0.032118 -0.000055   209
556  006.15082019.8.1  2  0.552205  0.528617   0.551953 -0.023588 -0.000252  1025
701  974.14052019.1.2  2  0.419714  0.398150   0.419523 -0.021564 -0.000192  1921
13   006.18042019.8.1  3  0.290608  0.271604   0.290476 -0.019005 -0.000133   915
892  890.23102017.4.1  2  0.384962  0.366456   0.384787 -0.018506 -0.000176  1918
493  006.11072019.1.1  4  0.501292  0.483598   0.501063 -0.017695 -0.000229  2396
392  892.03022018.1.1  0  0.110027  0.127069   0.109977  0.017041 -0.000050   450
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > a3.py <<'E'
from a1 import *
import a1
run([1,3,5,7,9,11,13,18,21,39]); globals().update({k:v for k,v in vars(a1).items() if not k.startswith('__')})
print("groups",{k:len(v) for k,v in G.items()})
# strict BC-TD
bd_,r1b,r2b,td,r1t,r4t=dep
pas=r1t>0.15; low=td<=ht
strict=(pas.sum(1)>=3)&(low|~pas).all(1); len_=(pas&low).sum(1)>=3
print("strict",strict.sum(),"lenient",len_.sum(),"all4",((pas.sum(1)>=3)&low.all(1)).sum())
for u in np.array(cells["TD"])[len_]:
    i=cells["TD"].index(u); print(u, "strict" if strict[i] else "LOOSE", "all4" if low[i].all() else "", r1t[i].round(2), td[i].round(2), round(ht[i,0],2))
for t in TR if 'TR' in globals() else ("both","near","far","code"):
    for kind in (BOX,GAUSS):
        x=own("TD",kind,"score",troughs=t); l=x<=ht
        print(t,"box" if kind is BOX else "gauss","strict",((pas.sum(1)>=3)&(l|~pas).all(1)).sum(),"lenient",((pas&l).sum(1)>=3).sum())
# door
from collections import Counter
rows=[]
for u in box4:
    q={p:K.loc[(u,p)] for p in "de"}
    d,w={}, {}
    dirs={}
    for p in "de":
        if rsc.present(q[p].compartment_hd_maps):
            M=q[p].compartment_hd_maps.reshape(2,60,-1)
            for k in range(4):
                if q[p][f"compartment_dwell_{k+2}"]>60 and M[1,:,k+1].std()>0: d[k],w[k]=M[1,:,k+1],p
    if len(d)<4: continue
    layout="odour" if w[1]==w[2] and w[0]==w[3] else ("diag" if w[0]==w[2] else "mixed")
    rb=K.rotation[(u,"b")]
    for fr in ("camera","box"):
        z={k: np.roll(d[k], int(q[w[k]].rotation)//6 if fr=="box" else 0) for k in d}
        rows.append((u,b.grp[u],layout,int((q["e"].rotation-q["d"].rotation)%360),fr,
          hierarchical(lambda i,j: away(z[i].argmax()*6,z[j].argmax()*6)), hierarchical(lambda i,j: away(rsc.crosscorr(z[i],z[j]).argmax()*6,0)),
          [int(rsc.crosscorr(z[i],z[j]).argmax()*6) for i,j in ((1,2),(0,3),(0,1),(3,2))]))
t=pd.DataFrame(rows,columns="u grp layout turn frame pfd cross s".split())
print(t[t.frame=="box"].groupby(["grp","layout","turn"]).size())
print(t.groupby(["frame","grp","layout","turn"])[["pfd","cross"]].sum().to_string())
print(t.groupby(["frame","grp"])[["pfd","cross"]].sum())
print(t[(t.grp=="HD")&(t.cross)].head(10).to_string())
print(t[(t.frame=="box")&(t.cross|t.pfd)].to_string())
E
executed/zhang-2022/.venv/bin/python a3.py
```

```
groups {'BC-TD': 9, 'WC-TD': 28, 'BC-BD': 9, 'WC-BD': 19}
strict 6 lenient 9 all4 6
006.26042019.2.1 strict all4 [0.77 0.67 0.41 0.68] [-0.05 -0.1  -0.03 -0.07] 0.15
006.26042019.6.1 strict all4 [0.42 0.38 0.43 0.3 ] [-0.18  0.1   0.01  0.01] 0.14
006.05052019.7.1 LOOSE  [0.26 0.31 0.32 0.39] [ 0.29  0.01  0.1  -0.06] 0.1
006.08052019.2.1 strict all4 [0.2  0.14 0.17 0.21] [-0.17 -0.2  -0.02 -0.08] 0.11
006.14052019.2.1 strict all4 [0.64 0.44 0.72 0.52] [-0.27 -0.29 -0.28 -0.29] 0.09
006.18052019.6.3 LOOSE  [0.5  0.39 0.37 0.37] [-0.09  0.13  0.35  0.06] 0.13
027.08112019.4.1 strict all4 [0.15 0.17 0.16 0.18] [-0.26 -0.22  0.09 -0.22] 0.17
975.13122018.4.3 strict all4 [0.28 0.25 0.2  0.16] [-0.06 -0.25 -0.26 -0.02] 0.12
978.20062019.4.1 LOOSE  [0.4  0.47 0.3  0.22] [-0.08 -0.11  0.14  0.78] 0.14
both box strict 6 lenient 9
both gauss strict 6 lenient 7
near box strict 6 lenient 10
near gauss strict 6 lenient 8
far box strict 6 lenient 9
far gauss strict 6 lenient 7
code box strict 6 lenient 9
code gauss strict 6 lenient 7
grp  layout  turn
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; P= PY=$P/executed/zhang-2022/.venv/bin/python
python3 - <<'E'
p='entries/zhang-2022/rsc.py'
s=open(p).read()
o="k = np.clip(np.round(((CENTRES * fold) % 360 - 1) / (359 / 59)), 0, 59).astype(int)"
assert s.count(o)==1
s=s.replace(o,"k = np.round(((CENTRES * fold - 1) % 360) / (359 / 59)).astype(int) % 60")
open(p,'w').write(s)
E
cat > base.py <<'E'
from a1 import *
import a1, time
src=''.join(nb['cells'][11]['source']); nb['cells'][11]['source']=[src[src.index('def null_curves'):]]
run([1,3,5,7,9,11,13,18,21,39][:7]); 
E
cat > s1.py <<'E'
from base import *; import a1; globals().update({k:v for k,v in vars(a1).items() if not k.startswith('__')})
T=time.time()
print(table.to_string())
d=[abs(rsc.vector_length(v["c"][k],v["n"][k])-b.loc[u,f"compartment_r_{k+1}"]) for u,v in raw.items() for k in range(len(v["n"]))]
print("r diff after fix",np.percentile(d,[50,99,100]))
for f,n in ((2,'r2'),(4,'r4')):
    d=[abs(rsc.vector_length(raw[u]["c"][k],raw[u]["n"][k],f)-b.loc[u,f"compartment_{n}_{k+1}"]) for u in ALL for k in range(len(raw[u]["n"]))]
    print(n,np.percentile(d,[50,90,99,100]).round(4))
sd=int(sys.argv[1]); rng=np.random.default_rng(zlib.crc32(b"zhang-2022/surrogate-check")+sd)
th={}
for u in cells["TD"]+cells["BD"]:
    n,ci,t=raw[u]["n"],b.compartment_index[u],b.spike_times[u].ravel(); q=[]
    for k in range(len(n)):
        r=rsc.smooth(rsc.rate(rsc.surrogate(n[k],t[ci[:,k]],b.loc[u,f"compartment_hdturn_{k+1}"]/b.loc[u,f"compartment_dwell_{k+1}"],rng),n[k]))
        a=rsc.autocorr(r); q.append([np.percentile(x,95) for x in (np.abs((r*np.exp(1j*THETA)).sum(-1))/r.sum(-1),rsc.bd_score(a),rsc.td_score(a))])
    th[u]=np.array(q)
print("t",time.time()-T)
B=np.array([th[u] for u in cells["BD"]]); Tt=np.array([th[u] for u in cells["TD"]])
bd,r1b,r2b,td,r1t,r4t=dep
print("median ratio comp/whole: BD",np.median(B[:,1:]/B[:,:1],axis=(0,1)),"TD",np.median(Tt[:,1:]/Tt[:,:1],axis=(0,1)))
def bctd(h): 
    pas=r1t>.15; l=td<=h; return [int(x.sum()) for x in ((pas.sum(1)>=3)&l.all(1),(pas.sum(1)>=3)&(l|~pas).all(1),(pas&l).sum(1)>=3)]
def bcbd(h1,h): return int((((r1b>h1).all(1)|(r1b.mean(1)>.18))&(bd<=h).all(1)).sum())
print("whole deposited: BC-TD a,b,loose",bctd(ht),"BC-BD",bcbd(h1b,hb))
print("surrogate per comp: ",bctd(Tt[:,1:,2]),bcbd(B[:,1:,0],B[:,1:,1]))
print("scaled: ",bctd(ht*Tt[:,1:,2]/Tt[:,:1,2]),bcbd(h1b*B[:,1:,0]/B[:,:1,0],hb*B[:,1:,1]/B[:,:1,1]))
i=main["BC-TD (b)"]; print("BC-TD loose cells TD\n",np.c_[td[i],(Tt[:,1:,2])[i],(ht*Tt[:,1:,2]/Tt[:,:1,2])[i]].round(2))
E
cat > s2.py <<'E'
from base import *; run([18,21,39,98]); import a1; globals().update({k:v for k,v in vars(a1).items() if not k.startswith('__')})
bd,r1b,r2b,td,r1t,r4t=dep; pas=r1t>.15
six=[u for u,m in zip(cells["TD"],main["BC-TD (a)"]) if m]
i=[cells["TD"].index(u) for u in six]
print("TD vs0",stats.ttest_1samp(td[i],0),td[i].mean(0)); xb=stored("BD","TD")[i]; print("BD vs0",stats.ttest_1samp(xb,0).pvalue,xb.mean(0))
G["BC-TD"]=six
f=np.array([tuning(u) for u in six]); A=rsc.autocorr(f).mean(0); print([(peaks(a),counted(a)) for a in A])
x=cross_measure(f,f[:,:,None])[0][1]; ang=x.argmax(-1)*6; print(sorted(ang),rsc.v_test(ang,90))
un=~(main["BC-TD (a)"]|main["WC-TD (b)"]); print("unclass",un.sum())
print("medians stored",np.median(r1t[i],0),"spike",np.median([[rsc.spike_vector_length(c) for c in raw[u]["c"][1:]] for u in six],0))
nine=[u for u,m in zip(cells["TD"],main["BC-TD (b)"]) if m]
print("nine spike",np.median([[rsc.spike_vector_length(c) for c in raw[u]["c"][1:]] for u in nine],0))
bb=G["BC-BD"]; print("BCBD spike",np.median([[rsc.spike_vector_length(c) for c in raw[u]["c"][1:]] for u in bb],0))
w={u:np.mean([np.rad2deg(b.loc[u,f"compartment_width_{k+1}"]) for k in range(1,len(raw[u]["n"]))]) for u in six+nine+bb+cells["HD"]}
compare("six width",w,{"TD":six,"BD":bb,"HD":cells["HD"]}); compare("nine",w,{"TD":nine,"BD":bb,"HD":cells["HD"]})
# within trial control
rows=[]
for u in box4:
    for p in "de":
        q=K.loc[(u,p)]
        if not rsc.present(q.compartment_hd_maps): continue
        M=q.compartment_hd_maps.reshape(2,60,-1)
        o=[k for k in range(4) if q[f"compartment_dwell_{k+2}"]>60 and M[1,:,k+1].std()>0]
        if len(o)!=2: rows.append((u,b.grp[u],p,"n=%d"%len(o),np.nan,np.nan,False)); continue
        s="same" if set(o) in ({1,2},{0,3}) else "diff"
        rows.append((u,b.grp[u],p,s,int(rsc.crosscorr(M[1,:,o[0]+1],M[1,:,o[1]+1]).argmax()*6),abs(o[0]-o[1]),min(q[f"compartment_r_{k+2}"] for k in o)>.15))
t=pd.DataFrame(rows,columns="u grp p pair shift gap dirn".split())
t["near"]=away(t["shift"].fillna(0),0)<45
print(t.groupby(["grp","pair","dirn"]).near.agg(["sum","size"]).to_string()); print(t[t.pair=="diff"].gap.value_counts())
E
cat > s3.py <<'E'
from base import *; import a1; globals().update({k:v for k,v in vars(a1).items() if not k.startswith('__')})
def c1(u,p):
    q=K.loc[(u,p)]
    if not (rsc.present(q.compartment_hd_maps) and rsc.present(q.compartment_index)): return None
    M=q.compartment_hd_maps.reshape(2,60,-1); return rsc.counts(M[0,:,0],M[1,:,0],q.compartment_index[:,0].sum())[0][1]
for name,us in (("arena",[u for u in cells["BD"] if one.both[u] and one.arena[u]]),("cyl",[u for u in cells["TD"]+cells["BD"] if one.both[u] and not one.arena[u]])):
    uni=np.array([all(K.r[(u,p)]>K.shuf_r[(u,p)] for p in ("a",final[u])) for u in us])
    v=[[np.nan if (c:=c1(u,p)) is None else rsc.spike_vector_length(c) for p in ("a",final[u])] for u in us]; v=np.array(v)
    dp=np.array([[K.r[(u,p)] for p in ("a",final[u])] for u in us]); cr=np.array([[K.compartment_r_1[(u,p)] for p in ("a",final[u])] for u in us])
    print(name,len(us),uni.sum(),"nan",np.isnan(v).sum(0),"spike all",np.nanmedian(v,0),"pass",np.nanmedian(v[uni],0),"stored all",np.median(dp,0),"pass",np.median(dp[uni],0),"comp_r",np.nanmedian(cr[uni],0))
    if name=="cyl":
        k=np.array([not u.startswith("911") for u in us]); print("without 911",uni[k].sum(),k.sum(),np.median(dp[k&uni],0),np.median(dp[k],0)); print(one.loc[[u for u in ALL if u.startswith("911")]])
miss=[(u,b.grp[u],p) for u in ALL for p in ("a",final[u]) if not rsc.present(K.loc[(u,p)].mean_resultant_length_shuffle)]
print(len(miss),pd.DataFrame(miss).groupby([1]).size())
print([(int(K.spikes[(u,p)])) for u,_,p in miss])
E
(for s in 0 1000; do $PY s1.py $s > s1_$s.txt 2>&1 & done; $PY s2.py > s2.txt 2>&1 & $PY s3.py > s3.txt 2>&1 & wait); cat s1_0.txt; tail -14 s1_1000.txt; cat s2.txt s3.txt; date -u
```

```
BC-BD  WC-BD  BC-TD (a)  BC-TD (b)  WC-TD (a)  WC-TD (b)
deposited measures                             9     19          6          9         19         28
boxcar scores (troughs both), deposited r      9     21          6          9         14         21
boxcar scores (troughs near), deposited r      9     21          6         10         15         19
boxcar scores (troughs far), deposited r       9     21          6          9         16         24
boxcar scores and r                            9     21          6          9         12         19
boxcar scores, r of spike headings             9     13         11         14         11         14
r diff after fix [0.00012582 0.00040121 0.00042017]
r2 [0.0069 0.0231 0.0497 0.0931]
r4 [0.0121 0.0439 0.0764 0.1412]
t 13.848275184631348
median ratio comp/whole: BD [1.40885356 0.97664978 0.95053879] TD [2.0326752  0.98552261 0.93755496]
whole deposited: BC-TD a,b,loose [6, 6, 9] BC-BD 9
surrogate per comp:  [8, 8, 14] 13
scaled:  [6, 6, 9] 9
BC-TD loose cells TD
 [[-0.05 -0.1  -0.03 -0.07  0.22  0.5   0.56  0.39  0.1   0.23  0.26  0.18]
 [-0.18  0.1   0.01  0.01  0.06  0.25  0.24  0.39  0.04  0.16  0.16  0.26]
 [ 0.29  0.01  0.1  -0.06  0.23  0.16  0.27  0.32  0.08  0.06  0.1   0.12]
 [-0.17 -0.2  -0.02 -0.08  0.3   0.27  0.17  0.3   0.1   0.09  0.05  0.1 ]
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > edit1.py <<'E'
import json
P='entries/zhang-2022/reproduce_zhang_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
S=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,*prs):
    s=S(i)
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    put(i,s)
# 5 vector length differences
rep(5,('''d = [abs(rsc.vector_length(v["c"][k], v["n"][k]) - b.loc[u, f"compartment_r_{k + 1}"]) for u, v in raw.items() for k in range(len(v["n"]))]
print("vector length recomputed from the counts against the stored one, largest difference", round(max(d), 5))
''','''for fold, name in ((1, "r"), (2, "r2"), (4, "r4")):
    d = [(abs(rsc.vector_length(v["c"][k], v["n"][k], fold) - b.loc[u, f"compartment_{name}_{k + 1}"]), u, k, int(v["c"][k].sum())) for u, v in raw.items() for k in range(len(v["n"]))]
    print(f"{name} recomputed from the counts against the stored one: median, 99th percentile and largest difference", np.percentile([x[0] for x in d], [50, 99, 100]).round(4),
          "| three worst (difference, cell, compartment with 0 the whole box, spikes):", [(round(float(x[0]), 4), *x[1:]) for x in sorted(d)[::-1][:3]])
'''))
# 13 subgroups
rep(13,('''"BC-TD (a)": (pas.sum(1) >= 3) & low_t.all(1), "BC-TD (b)": (pas & low_t).sum(1) >= 3,''',
'''"BC-TD (a)": (pas.sum(1) >= 3) & low_t.all(1), "BC-TD (b)": (pas.sum(1) >= 3) & (low_t | ~pas).all(1), "BC-TD (loose)": (pas & low_t).sum(1) >= 3,'''),
('''    """M6. Returns masks for every reading."""''','''    """M6. Returns masks for every reading. BC-TD (a) and (b) are the criterion's: the TD score stays within the shuffle in all
    four compartments, or in every compartment that passes r > 0.15. "loose" is not in the criterion: it asks for any three
    compartments that pass both, so a passing compartment with a high TD score is let through."""'''),
('''G = {"BC-TD": [u for u, m in zip(cells["TD"], main["BC-TD (b)"]) if m],''','''G = {"BC-TD": [u for u, m in zip(cells["TD"], main["BC-TD (b)"]) if m], "loose BC-TD": [u for u, m in zip(cells["TD"], main["BC-TD (loose)"]) if m],'''),
('len(set(G["BC-TD"]) & set(G["WC-TD"]))','len(set(G["loose BC-TD"]) & set(G["WC-TD"]))'),
('''for k, v in G.items():
    print("  ", k, "by rat", by_rat(v))
''','''print("readings (a) and (b) of BC-TD pick the same cells:", bool((main["BC-TD (a)"] == main["BC-TD (b)"]).all()))
for k, v in G.items():
    print("  ", k, "by rat", by_rat(v))
print("BC-TD cells, vanilla 1, lemon 1, lemon 2, vanilla 2:")
for i in np.flatnonzero(main["BC-TD (loose)"]):
    print("  ", cells["TD"][i], "(a), (b)" if main["BC-TD (b)"][i] else "loose only", "| r", dep[4][i].round(2), "| TD score", dep[3][i].round(2), "| whole-box 95% shuffle", round(ht[i, 0], 2))
'''))
s=S(15).replace('for r in ("BC-TD (a)", "BC-TD (b)"):','for r in ("BC-TD (a)", "BC-TD (b)", "BC-TD (loose)"):').replace('(b) in at least three compartments that also pass r > 0.15")','(b) in every compartment that passes r > 0.15, at least three; (loose) any three compartments that pass both, not a reading of the criterion")')
put(15,s)
rep(18,('cid = "fig2a-bc-td-single-compartments"\nt = score_tests("BC-TD", "TD", cid)\n','cid = "fig2a-bc-td-single-compartments"\npaper = {"vanilla 1": 0.27, "vanilla 2": 0.22, "lemon 1": 0.25, "lemon 2": 0.32}\nfor group in ("BC-TD", "loose BC-TD"):\n    t = score_tests(group, "TD", cid)\n'))
s=S(18); h=s.index('A = rsc.autocorr(np.array([tuning(u) for u in G["BC-TD"]')
tail='''    A = rsc.autocorr(np.array([tuning(u) for u in G[group]])).mean(0)
    for k, n in enumerate(NAMES["TD"]):
        print(f"  mean autocorrelogram, {n}: peaks (angle, height, prominence) {peaks(A[k])}; counted {counted(A[k])}")
    w = ks_seeds(cid, G[group], auto_measure(NAMES["TD"]))
    r, q = of(group, "r"), np.array([[rsc.spike_vector_length(c) for c in raw[u]["c"][1:]] for u in G[group]])
    for k, n in enumerate(NAMES["TD"]):
        m = np.median(r[:, k])
        print(f"  median vector length, {n}: {m:.3f} (paper {paper[n]}, within 10%: {abs(m - paper[n]) <= 0.1 * paper[n] + 1e-9}); from spike headings (Methods) {np.median(q[:, k]):.3f} (within 10%: {abs(np.median(q[:, k]) - paper[n]) <= 0.1 * paper[n]})")
'''
put(18,s[:h]+tail)
rep(21,('res = rotation_claim("BC-TD", 90, "fig2a-bc-td-rotates-90")','for group in ("BC-TD", "loose BC-TD"):\n    res = rotation_claim(group, 90, "fig2a-bc-td-rotates-90")'))
put(24,'''paper = {"vanilla 1": 0.07, "vanilla 2": 0.08, "lemon 1": 0.04, "lemon 2": -0.09}
for group in ("BC-TD", "loose BC-TD"):
    x = of(group, "BD")
    print(f"{group}, n = {len(x)}")
    for k, n in enumerate(NAMES["TD"]):
        a = stats.ttest_1samp(x[:, k], 0)
        print(f"  {n}: mean BD score {x[:, k].mean():.3f} (paper {paper[n]}), t({len(x) - 1}) = {a.statistic:.2f}, p = {a.pvalue:.2f}")
    bx = np.array([rsc.bd_score(rsc.autocorr(tuning(u, BOX))) for u in G[group]])
    print("  boxcar curves (Methods), p:", stats.ttest_1samp(bx, 0).pvalue.round(2))
''')
put(36,'''for a in ("a", "b", "loose"):
    for w in "ab":
        n = int((~(main[f"BC-TD ({a})"] | main[f"WC-TD ({w})"])).sum())
        print(f"BC-TD ({a}), WC-TD reading ({w}): {n}/67 = {n / 67:.1%} (paper 43%, accepted 38.7 to 47.3%)")
print("by rat (b, b):", by_rat(cells["TD"], ~(main["BC-TD (b)"] | main["WC-TD (b)"])))
''')
# 39 hierarchy
rep(39,('''    d = {}                                                               # door-closed trials d and e
''','''    row["turn"] = f"{int(K.rotation[(u, 'd')])}/{int(K.rotation[(u, 'e')])}"         # the box's rotation in the door-closed trials d and e
    d, dbox = {}, {}
'''),
('''                    d[k], where[k] = M[1, :, k + 1], p
''','''                    d[k], where[k] = M[1, :, k + 1], p
                    dbox[k] = np.roll(d[k], int(q.rotation) // 6)             # relative to the box, as for the dark trials
'''),
('''    row["doors_cross"] = row["doors"] and hierarchical(lambda i, j: away(rsc.crosscorr(d[i], d[j]).argmax() * 6, 0))
    row["doors_pfd"] = row["doors"] and hierarchical(lambda i, j: away(d[i].argmax() * 6, d[j].argmax() * 6))
''','''    for f, z in (("camera", d), ("box", dbox)):
        row[f"cross_{f}"] = row["doors"] and hierarchical(lambda i, j: away(rsc.crosscorr(z[i], z[j]).argmax() * 6, 0))
        row[f"pfd_{f}"] = row["doors"] and hierarchical(lambda i, j: away(z[i].argmax() * 6, z[j].argmax() * 6))
    for p in "de":                                                           # the two compartments open together, in one trial
        o = [k for k in sorted(where) if where[k] == p]
        if len(o) == 2:
            low = min(K.loc[(u, p)][f"compartment_r_{k + 2}"] for k in o) > 0.15
            pairs.append((b.grp[u], "same odour" if set(o) in ({1, 2}, {0, 3}) else "different odours", low, away(rsc.crosscorr(d[o[0]], d[o[1]]).argmax() * 6, 0) < 45))
'''),
('rows = []\nfor u in box4:','rows, pairs = [], []\nfor u in box4:'),
('''    print(f"   door-closed trials ({int(q.doors.sum())} cells with all four compartments): (a) {int(q.doors_pfd.sum())}, (b) {int(q.doors_cross.sum())}; each odour in its own trial in {int(q.same_odour_halves.sum())}")
''','''    q = q[q.doors]
    print(f"   door-closed trials ({len(q)} cells with all four compartments), camera coordinates: (a) {int(q.pfd_camera.sum())}, (b) {int(q.cross_camera.sum())}; relative to the box: (a) {int(q.pfd_box.sum())}, (b) {int(q.cross_box.sum())}")
    s = q.same_odour_halves
    print(f"      relative to the box, by layout: each odour in its own trial, {int(s.sum())} cells, (a) {int(q.pfd_box[s].sum())}, (b) {int(q.cross_box[s].sum())}; both odours in each trial, {int((~s).sum())} cells, (a) {int(q.pfd_box[~s].sum())}, (b) {int(q.cross_box[~s].sum())}")
'''))
put(39,S(39)+'''
print("two compartments of one door-closed trial, share of pairs whose cross-correlogram peaks within 45 degrees of 0 (directional: r > 0.15 in both):")
print(pd.DataFrame(pairs, columns=["class", "pair", "directional", "near"]).groupby(["class", "directional", "pair"]).near.agg(["sum", "size"]).to_string())
print("box rotation in trials d/e, per cell:", {k: " ".join(q.uci) for k, q in h[h.doors].groupby("turn")})''')
# 45 dark
put(45,S(45)+'''
print("TD score per cell: light, dark 1, dark 2")
for u in us:
    print("  ", u, [round(float(K.loc[(u, p), "compartment_TD_1"]), 3) for p in ["b"] + list(dark_td[u][:2])])''')
# 54
rep(54,('within 10%: {abs(m - p) <= 0.1 * p})")','within 10%: {abs(m - p) <= 0.1 * p}); from spike headings (Methods) {np.median([rsc.spike_vector_length(raw[u][\'c\'][k + 1]) for u in G[\'BC-BD\']]):.3f}")'))
# 71
rep(71,('''def one_box(us, claim_id, frame="camera"):
''','''def spike_r(u, p):
    """Vector length of the spike headings inside the outline, as the Methods word it; NaN if the counts are not stored."""
    q = K.loc[(u, p)]
    if not (rsc.present(q.compartment_hd_maps) and rsc.present(q.compartment_index)):
        return np.nan
    M = q.compartment_hd_maps.reshape(2, 60, -1)
    return rsc.spike_vector_length(rsc.counts(M[0, :, 0], M[1, :, 0], q.compartment_index[:, 0].sum())[0][1])


def one_box(us, claim_id, frame="camera"):
'''),
('''    x = np.array([rsc.crosscorr(turned(u, "a", frame)''','''    s1, s2 = (pd.Series([spike_r(u, p) for u, p in zip(us, q)]) for q in (["a"] * len(us), [final[u] for u in us]))
    print(f"  from spike headings (Methods; {int(s1.isna().sum())} and {int(s2.isna().sum())} cells without counts): (a) {s1.median():.3f}, {s2.median():.3f}; (b) {s1[t.uni].median():.3f}, {s2[t.uni].median():.3f}")
    x = np.array([rsc.crosscorr(turned(u, "a", frame)'''))
rep(76,('''print("share if one of them is left out:", sorted({f"{(t_cyl.uni.sum() - x) / 73:.1%}" for x in q.uni.astype(int)}))''',
'''print("with one of them left out (73 cells, as in the paper): share, medians over the cells that pass")
for u in q.uci:
    k = t_cyl[t_cyl.uci != u]
    print(f"   without {u} (1-box map {one['size'][u]:.0f} bins): {int(k.uni.sum())}/73 = {k.uni.mean():.1%}, {k.r1[k.uni].median():.3f}, {k.r2[k.uni].median():.3f}")
print("map sizes of rat 911's four cells:", {u: int(one["size"][u]) for u in ALL if u.startswith("911")})'''))
put(91,S(91)+'''
no_ego = {u: [p for p in ("a", final[u], "b", "f") if not rsc.present(K.loc[(u, p)].mean_resultant_length_shuffle)] for u in ALL}
no_ego = {u: p for u, p in no_ego.items() if p}
print("cells with a baseline without results, counted as not passing:", len(no_ego), pd.Series([b.grp[u] for u in no_ego]).value_counts().to_dict())''')
rep(96,('print("paper: TD against HD 15.92','''t = eb["first half"].drop(index=list(no_ego))
x = t.one1 | t.one2 | t.box1 | t.box2
print("(a) without the cells that lack a result:", {g: f"{int(x[t.grp == g].sum())}/{int((t.grp == g).sum())}" for g in cells}, {f"{p}-{q}": f"p = {chi(t, x, p, q)[1]:.2g}" for p, q in (("TD", "HD"), ("BD", "HD"), ("TD", "BD"))})
print("paper: TD against HD 15.92'''))
# 115 width
s=S(115)
rep(115,('sub = {"TD": G["BC-TD"], "BD": G["BC-BD"], "HD": cells["HD"]}\npool = [u for g in TRIO for u in sub[g]]\n','sub = {"TD": G["BC-TD"], "BD": G["BC-BD"], "HD": cells["HD"]}\nloose = {**sub, "TD": G["loose BC-TD"]}\npool = [u for g in TRIO for u in loose[g]]           # holds the BC-TD cells too\n'))
h=S(115).index('for trials, name in (("b"')
put(115,S(115)[:h]+'''for trials, name in (("b", "(c) first box baseline"), ("de", "(d) door-closed trials")):
    v = {u: list(comps(u, trials)) for u in pool}
    x = {u: np.mean([w for _, w in v[u]]) for u in pool}
    for which, s in (("", sub), ("loose BC-TD, ", loose)):
        compare(f"{which}{name}, (a) half height from zero", {u: np.mean([rsc.half_height_width(c) for c, _ in v[u]]) for u in pool}, s, "deg")
        compare(f"{which}{name}, (b) half height from the minimum", {u: np.mean([rsc.half_height_width(c, c.min()) for c, _ in v[u]]) for u in pool}, s, "deg")
        compare(f"{which}{name}, code (twice the circular SD, mapHD.m)", x, s, "deg")
    if trials == "b":
        rat_means(x, loose)
print("paper: 133.97 +/- 5.42, 138.66 +/- 4.73, 109.38 +/- 2.29; F(2,14.55) = 11.33")
''')
rep(122,('names = [c for','print("all", D.shape[1] - 4, "columns of the tables:", ", ".join(c for c in D.columns if c not in ("grp", "exp", "session", "n_comp")))\nnames = [c for'))
put(122,S(122)+'''
print("README.txt of the deposit:")
print("\\n".join(x for x in rsc.open_zip().read("ForFigshare/README.txt").decode("latin-1").splitlines() if x.strip()))''')
# new cells
def cell(src,tag=None,md=False,i=''):
    c={'cell_type':'markdown' if md else 'code','metadata':{} if not tag else {'tags':[tag]},'source':src.splitlines(keepends=True)}
    if 'id' in C[1]: c['id']=i
    if not md: c.update(execution_count=None,outputs=[])
    return c
code=cell('''Z = rsc.open_zip()


def source(name, *wanted):
    """The lines of a deposited MATLAB function that hold any of the given strings."""
    path = next(n for n in Z.namelist() if n.endswith("/" + name) and "contest_v2_packed" in n)
    for i, line in enumerate(Z.read(path).decode("latin-1").splitlines(), 1):
        if any(w in line for w in wanted):
            print(f"  {name}:{i}: {line.strip()[:190]}")


source("contest_v2.m", "envset.rotation =", "current rotation of the environment", "% vanilla compartment", "% lemon compartment", "comp_poly = {", "left box, 3", "column 1 = the whole", "hd_boxcar = 5", "numel(pspx)<", "fspecial(")
source("mapHD.m", "ai = ", "gausswin", "HDTuning = hist", "peakFR = ", "mxPFD = ai", "r = circ_r((", "width = 2*circ_std", "HDTuning2 = hist", "HDTuning4 = hist")
source("tuningscore.m", "flipscore = ", "Qscore = ")
hits = [n.split("/")[-1] for n in Z.namelist() if n.endswith(".m") and b"burst" in Z.read(n).lower()]
print("deposited functions that mention bursts:", hits)''','deposited-code',i='depcode')
codemd=cell('''### The lines of the deposited code used here

They give the order and odour of the compartments, the smoothing kernel, the vector length, the tuning width and the trough bins of the
TD score. MATLAB counts from 1, and entry 1 of its 120-point autocorrelogram and index 0 here are compared through the stored scores in
the check of the counts. The burst index has no code in the deposit, so its 12 ms comes from the match with the `burst_index` column alone.
''',md=True,i='depcodemd')
thrmd=cell('''### Thresholds for single compartments

The rules compare single compartments with the cell's shuffle. The paper words it "not exceeding the shuffle control per cell" (Methods,
Selection criteria), which fits the one deposited threshold per cell. A single compartment has fewer spikes, so its own chance level may be
higher. Below, the thresholds come from the substitute shuffle of each compartment, as they are, and as the deposited threshold times the
ratio of the compartment's substitute threshold to the whole box's.
''',md=True,i='thrmd')
thr=cell('''import multiprocessing


def substitute_thresholds(seed):
    """95th percentiles of r, BD and TD score of the substitute shuffle: whole box, then each compartment, per TD and BD cell."""
    rng, out = np.random.default_rng(seed), {}
    for u in cells["TD"] + cells["BD"]:
        n, ci, t, q = raw[u]["n"], b.compartment_index[u], b.spike_times[u].ravel(), []
        for k in range(len(n)):
            r = rsc.smooth(rsc.rate(rsc.surrogate(n[k], t[ci[:, k]], b.loc[u, f"compartment_hdturn_{k + 1}"] / b.loc[u, f"compartment_dwell_{k + 1}"], rng), n[k]))
            a = rsc.autocorr(r)
            q.append([np.percentile(x, 95) for x in (np.abs((r * np.exp(1j * THETA)).sum(-1)) / r.sum(-1), rsc.bd_score(a), rsc.td_score(a))])
        out[u] = np.array(q)
    return out


with multiprocessing.get_context("fork").Pool(4) as pool_:
    subs = pool_.map(substitute_thresholds, seeds("fig2a-bc-td-share"))
bd, r1b, r2b, td, r1t, r4t = dep
pas = r1t > 0.15
for s, th in zip(seeds("fig2a-bc-td-share"), subs):
    qb, qt = np.array([th[u] for u in cells["BD"]]), np.array([th[u] for u in cells["TD"]])
    ratio = [np.median(qb[:, 1:, 0] / qb[:, :1, 0]), np.median(qb[:, 1:, 1] / qb[:, :1, 1]), np.median(qt[:, 1:, 2] / qt[:, :1, 2])]
    text = []
    for name, r_, b_, t_ in (("as they are", qb[:, 1:, 0], qb[:, 1:, 1], qt[:, 1:, 2]),
                             ("scaled", h1b * qb[:, 1:, 0] / qb[:, :1, 0], hb * qb[:, 1:, 1] / qb[:, :1, 1], ht * qt[:, 1:, 2] / qt[:, :1, 2])):
        low = td <= t_
        text.append(f"{name}: BC-TD (a) {int(((pas.sum(1) >= 3) & low.all(1)).sum())}, (b) {int(((pas.sum(1) >= 3) & (low | ~pas).all(1)).sum())}, loose {int(((pas & low).sum(1) >= 3).sum())}, BC-BD {int((((r1b > r_).all(1) | (r1b.mean(1) > 0.18)) & (bd <= b_).all(1)).sum())}")
    print(f"seed {s}: compartment over whole box, median threshold ratio: r {ratio[0]:.2f}, BD {ratio[1]:.2f}, TD {ratio[2]:.2f} | " + " | ".join(text))
print("deposited whole-box thresholds: BC-TD (a)", int(main["BC-TD (a)"].sum()), "(b)", int(main["BC-TD (b)"].sum()), "loose", int(main["BC-TD (loose)"].sum()), "BC-BD", int(main["BC-BD"].sum()), "| paper 9 and 9")''','subgroup-thresholds',i='thrcode')
sub=cell('''# Recording sites of Table 2 of the paper, for the rats with one site. The other rats have both, and no cell can be assigned.
SITE = {("4box", "973"): "granular", ("2box", "863"): "dysgranular", ("2box", "872"): "granular", ("2box", "891"): "dysgranular", ("2box", "912"): "dysgranular",
        ("2box", "973"): "dysgranular", ("2box", "974"): "dysgranular", ("2box", "975"): "dysgranular", ("2box", "976"): "dysgranular"}
q = pd.DataFrame({"class": np.where(b.grp == "HD", "HD", "MD"), "site": [SITE.get((e, r)) for e, r in zip(b.exp, b.rat)], "rat": b.exp + " " + b.rat})
print("cells in rats with one site:", int(q.site.notna().sum()), "of", len(q))
print(q.dropna().groupby(["class", "site", "rat"]).size().to_string())''','subregion-variant',i='subreg')
new=[]
for i,c in enumerate(C):
    new.append(c)
    if i==5: new+= [codemd,code]
    if i==13: new+=[thrmd,thr]
    if i==119: new.append(sub)
nb['cells']=new
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
P= head -c 300 $P/entries/zhang-2022/*.ipynb; tail -c 400 $P/entries/zhang-2022/*.ipynb; cp $P/entries/zhang-2022/reproduce_zhang_2022.ipynb orig.ipynb; python3 edit1.py && cd $P && git diff --stat && time python tools/entry.py all entries/zhang-2022 2>&1 | tail -30
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Zhang et al. (2022) from Figshare 21647423\n",
    "\n",
    "Paper. Environment Symmetry Drives a Multidirectional Code in Rat Retrosplenial Cortex. *Journal of Neuroscience* (2022).\ in which head direction runs. The types can be worked out from trial length, compartment dwell and map size, and head direction runs anticlockwise by the box and cylinder rotations."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > show.py <<'E'
import json,sys
nb=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    t=(c['metadata'].get('tags') or [''])[0]
    if c['cell_type']=='code' and any(k in t or k==str(i) for k in sys.argv[1:]):
        print(f"\n#### {i} {t}"); print(''.join(''.join(o.get('text',[])) for o in c['outputs']))
E
python3 show.py 5 7 subgroups subgroup-thresholds claim:fig2a claim:bc-td claim:td-un claim:no-hier claim:fig4b-bc-bd-single claim:fig5b claim:fig5c claim:fig7-single claim:fig10c subregion finding-no-head | cut -c1-2600
```

```
<persisted-output>
Output too large (37.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5198ec38-cf45-4958-b579-fd7eabc3de53/tool-results/bqe3qy0hb.txt

Preview (first 2KB):
#### 5 
curves of the first box baseline 935 | without a unique whole-number solution 0
r recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0001 0.0004 0.0004] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.0004, '974.12052019.1.1', 3, 498), (0.0004, '976.30042019.2.1', 2, 675), (0.0004, '976.24042019.2.1', 1, 1231)]
r2 recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0069 0.0497 0.0931] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.0931, '006.15082019.6.1', 2, 113), (0.0771, '978.20062019.6.2', 1, 543), (0.0743, '006.18052019.6.3', 4, 218)]
r4 recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0121 0.0764 0.1412] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.1412, '978.20062019.4.1', 2, 89), (0.1048, '006.18052019.6.3', 4, 218), (0.1009, '006.05082019.7.1', 2, 85)]


#### 7 deposited-code
  contest_v2.m:62: envset.rotation = [90,90,180,180,90,90,90,180,270]; % for contest: clockwise rotation angle
  contest_v2.m:68: conset.hd_boxcar = 5; % (defualt 3) the number of bins over which to compute the HD histogram boxcar average
  contest_v2.m:70: config.hd_boxcar = 5;
  contest_v2.m:146: % rnow is the current rotation of the environment, in degrees clockwise
  contest_v2.m:209: c1 = [epoly(1,:); mean(epoly([2 5],:),1); mean(epoly([8 11],:),1); epoly(12,:); epoly(1,:)]; % vanilla compartment
  contest_v2.m:210: c2 = [mean(epoly([2 5],:),1); epoly(6,:); epoly(7,:); mean(epoly([8 11],:),1); mean(epoly([2 5],:),1)]; % lemon compartment
  contest_v2.m:211: comp_poly = {epoly c1 c2};
  contest_v2.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 show.py claim:fig3b 98 101 102 103 | cut -c1-600; cd - ; ls docs schemas; python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
if d: print(json.dumps(d['properties'].get('verifications') or [k for k in d['properties']],indent=0)[:5000]); print(json.dumps(d.get('$defs',{}).get('verification',''))[:4000])
E
grep -l "^verifications" attempts/*.yaml | head -4; f=$(grep -l "protocol: pilot-20" attempts/*.yaml | xargs grep -l "^verifications" | head -1); echo $f; sed -n '/^verifications/,$p' $f | head -60
```

```
#### 49 claim:fig3b-dark-weaker-tuning
TD score: means light 1.061, dark 1 0.863, dark 2 0.724
   independent ANOVA F(2,78) = 5.26, p = 0.007; repeated measures F(2,48) = 8.24, p = 0.0008
   light against dark 1 t(27) = 2.51, p = 0.0182; dark 1 against dark 2 t(24) = 2.54, p = 0.018; cells lower in dark 2 16/25
vector length, headings x 4: means light 0.240, dark 1 0.182, dark 2 0.196
   independent ANOVA F(2,78) = 3.36, p = 0.040; repeated measures F(2,48) = 5.84, p = 0.0054
   light against dark 1 t(27) = 4.35, p = 0.0002; dark 1 against dark 2 t(24) = -0.52, p = 0.608; cells lower in dark 2 12/25
vector length, plain: means light 0.059, dark 1 0.052, dark 2 0.082
   independent ANOVA F(2,78) = 2.44, p = 0.093; repeated measures F(2,48) = 3.64, p = 0.0338
   light against dark 1 t(27) = 0.93, p = 0.3627; dark 1 against dark 2 t(24) = -2.13, p = 0.044; cells lower in dark 2 10/25
paper: TD score F(2,78) = 5.26, t(27) = 2.51, t(24) = -0.36 (p = 0.725); vector length F(2,78) = 3.36, t(27) = 4.35, t(24) = -0.52 (p = 0.61)
TD score per cell: light, dark 1, dark 2
   006.18042019.1.1 [1.416, 0.768, 0.112]
   006.18042019.8.1 [0.906, 0.437, 0.621]
   006.19042019.2.1 [1.076, 1.464, 1.459]
   006.19042019.8.1 [0.79, 1.479, 1.11]
   006.25042019.4.1 [1.582, 0.855, 0.922]
   006.26042019.2.1 [1.068, 1.057, 0.361]
   006.26042019.4.1 [1.303, 1.305, 0.69]
   006.26042019.6.1 [1.06, 1.118, 1.363]
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 show.py 7 subgroups subgroup-thresholds claim:fig2a claim:bc-td claim:td-un | cut -c1-700 | head -c 29000
```

```
#### 7 deposited-code
  contest_v2.m:62: envset.rotation = [90,90,180,180,90,90,90,180,270]; % for contest: clockwise rotation angle
  contest_v2.m:68: conset.hd_boxcar = 5; % (defualt 3) the number of bins over which to compute the HD histogram boxcar average
  contest_v2.m:70: config.hd_boxcar = 5;
  contest_v2.m:146: % rnow is the current rotation of the environment, in degrees clockwise
  contest_v2.m:209: c1 = [epoly(1,:); mean(epoly([2 5],:),1); mean(epoly([8 11],:),1); epoly(12,:); epoly(1,:)]; % vanilla compartment
  contest_v2.m:210: c2 = [mean(epoly([2 5],:),1); epoly(6,:); epoly(7,:); mean(epoly([8 11],:),1); mean(epoly([2 5],:),1)]; % lemon compartment
  contest_v2.m:211: comp_poly = {epoly c1 c2};
  contest_v2.m:213: c1 = [epoly(1,:); mean(epoly([5 2],:),1); mean(epoly([3 4 8 9 13 14 18 19],:),1); mean(epoly([17 20],:),1); epoly(1,:)]; % vanilla compartment
  contest_v2.m:214: c2 = [mean(epoly([5 2],:),1); epoly(6,:); mean(epoly([7 10],:),1); mean(epoly([3 4 8 9 13 14 18 19],:),1); mean(epoly([5 2],:),1)]; % lemon compartment
  contest_v2.m:215: c3 = [mean(epoly([3 4 8 9 13 14 18 19],:),1); mean(epoly([7 10],:),1); epoly(11,:); mean(epoly([12 15],:),1); mean(epoly([3 4 8 9 13 14 18 19],:),1)]; % lemon compartment
  contest_v2.m:216: c4 = [mean(epoly([3 4 8 9 13 14 18 19],:),1); mean(epoly([12 15],:),1); epoly(16,:); mean(epoly([17 20],:),1)]; % vanilla compartment
  contest_v2.m:217: comp_poly = {epoly c1 c2 c3 c4};
  contest_v2.m:219: comp_poly = {epoly}; % the whole compartment
  contest_v2.m:231: % for the quad box column 1 = the whole environment, 2 = the bottom
  contest_v2.m:232: % left box, 3 = the top left box, 4 = the top right box, 5 = the
  contest_v2.m:324: if numel(pspx)< 65 % if the FR < 0.1HZ
  contest_v2.m:401: fh = fspecial('average',[1 5]); % boxcar filter
  mapHD.m:14: ai = linspace(0,359,config.hd_bins); % angles for binning
  mapHD.m:15: ai = ai + 1;
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 show.py claim:no-hier claim:fig4b-bc-bd-single claim:fig5b claim:fig5c claim:fig7-single claim:fig10c subregion finding-no-head 91 100 | cut -c1-1500 | head -c 29000
```

```
#### 43 claim:no-hierarchy-of-compartments
TD (67 cells), first box baseline: directional (r > 0.15 in at least 3 compartments) 21
   (a) preferred directions: 0 of the directional cells, 3 of all; (b) cross-correlogram peaks: 0 of all
   door-closed trials (66 cells with all four compartments), camera coordinates: (a) 3, (b) 3; relative to the box: (a) 3, (b) 3
      relative to the box, by layout: each odour in its own trial, 52 cells, (a) 2, (b) 3; both odours in each trial, 14 cells, (a) 1, (b) 0
HD (75 cells), first box baseline: directional (r > 0.15 in at least 3 compartments) 74
   (a) preferred directions: 0 of the directional cells, 0 of all; (b) cross-correlogram peaks: 0 of all
   door-closed trials (71 cells with all four compartments), camera coordinates: (a) 37, (b) 38; relative to the box: (a) 26, (b) 27
      relative to the box, by layout: each odour in its own trial, 49 cells, (a) 26, (b) 27; both odours in each trial, 22 cells, (a) 0, (b) 0
cells with the pattern in (a): [('006.16052019.6.1', 'r', [np.float64(0.07), np.float64(0.06), np.float64(0.03), np.float64(0.14)], 'above whole-box shuffle:', True, 'WC-TD:', True), ('027.26112019.3.1', 'r', [np.float64(0.05), np.float64(0.09), np.float64(0.13), np.float64(0.15)], 'above whole-box shuffle:', True, 'WC-TD:', True), ('027.30112019.3.2', 'r', [np.float64(0.09), np.float64(0.04), np.float64(0.12), np.float64(0.12)], 'above whole-box shuffle:', False, 'WC-TD:', False)]
limit 30 in place of 45, (b): 0
limit 60 in place of 45, (b): 0
two compartments of one door-closed trial, share of pairs whose cross-correlogram peaks within 45 degrees of 0 (directional: r > 0.15 in both):
                                    sum  size
class directional pair                       
HD    False       same odour          3     3
      True        different odours   46    46
                  same odour         96    97
TD    False       different odours    8    28
                  same odour         10    71
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > edit2.py <<'E'
import json,re
P='entries/zhang-2022/reproduce_zhang_2022.ipynb'
nb=json.load(open(P)); C=nb['cells']
S=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def find(t): return next(i for i,c in enumerate(C) if t in (c['metadata'].get('tags') or []))
def byid(t): return next(i for i,c in enumerate(C) if c.get('id')==t)
def rep(i,*prs):
    s=S(i)
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    put(i,s)
def res(claim,text):
    i=find('claim:'+claim)+1; assert S(i).startswith('**Result:'),claim; put(i,text)
rep(1,('import warnings\n','import multiprocessing\nimport warnings\n'))
rep(find('subgroup-thresholds'),('import multiprocessing\n\n\n',''))
# parallel KS
i=find('surrogate')
rep(i,('''def ks_seeds(claim, group, measure):''','''JOB = {}


def ks_job(job):
    """KS tests for one substitute and seed. The generator is made here from the seed, so the order of the runs does not matter."""
    seg, name, s = job
    rng = np.random.default_rng(s)
    null = np.array([null_curves(u, rng, seg) for u in JOB["group"]])
    return [((name, label), ks(x, y)) for label, x, y in JOB["measure"](JOB["real"], null)]


def ks_seeds(claim, group, measure):'''),
('''    real = np.array([tuning(u) for u in group])
    for seg, name in ((rsc.SEGMENT, "0.5 s segments"), (0, "Poisson")):
        for s in seeds(claim):
            rng = np.random.default_rng(s)
            null = np.array([null_curves(u, rng, seg) for u in group])
            for label, x, y in measure(real, null):
                out.setdefault((name, label), []).append(ks(x, y))
''','''    JOB.update(group=group, measure=measure, real=np.array([tuning(u) for u in group]))
    with multiprocessing.get_context("fork").Pool(4) as p:                    # the workers inherit JOB and the data
        for r in p.map(ks_job, [(seg, name, s) for seg, name in ((rsc.SEGMENT, "0.5 s segments"), (0, "Poisson")) for s in seeds(claim)], chunksize=1):
            for key, v in r:
                out.setdefault(key, []).append(v)
'''))
rep(5,('''

def tuning(u, w=GAUSS):''','''
d = np.array([[abs(rsc.bd_score(a) - b.loc[u, f"compartment_BD_{k + 1}"]), abs(rsc.td_score(a) - b.loc[u, f"compartment_TD_{k + 1}"])]
              for u in ALL for k, a in enumerate(rsc.autocorr(b.compartment_hd_maps[u].reshape(2, 60, -1)[1].T))])
print("BD and TD scores from the stored curves against the stored scores: median difference", np.median(d, 0).round(4), "largest", d.max(0).round(3))


def tuning(u, w=GAUSS):'''))
put(byid('depcodemd'),'''### The lines of the deposited code used here

They give the order and odour of the compartments, the smoothing kernel, the vector length, the tuning width and the trough bins of the
TD score. The code autocorrelates three copies of the curve and keeps entries 121 to 240, where entry 60 is zero shift, so its entry k is a
shift of k bins here. The deposit has no code for the burst index; its 12 ms comes from the match with the `burst_index` column alone.
A trial with fewer than 65 spikes gets no curves (`contest_v2.m`, line 324).
''')
i=next(i for i,c in enumerate(C) if S(i).startswith('Choice used below'))
put(i,S(i)+' No set of measures puts both the WC-TD and the WC-BD share within tolerance: the deposited ones do so for WC-TD only, and boxcar scores with the deposited vector lengths for WC-BD only. The choice rests on the selection of the 217 cells, not on the outcomes.')
i=next(i for i,c in enumerate(C) if S(i).startswith('### Subgroups in single'))
put(i,S(i).rstrip()+''' The next section shows what thresholds per compartment would change.

For BC-TD cells the criterion names two readings, (a) and (b), and both pick the same six cells. A looser rule, any three compartments that
pass both tests, gives the paper's nine, by letting through three cells with a TD score well above the shuffle in a compartment that passes
the vector length test. It is not a reading of the criterion, so it decides nothing. It is shown beside the main result as "loose".
''')
i=byid('thrcode')
C.insert(i+1,{'cell_type':'markdown','id':'thrres','metadata':{},'source':'''With scaled thresholds, BC-TD is five or six cells under (a) and (b) and BC-BD eight or nine. With the substitute's own thresholds, which are
about twice the deposited ones for the TD and BD scores of the whole box, BC-TD is seven to nine and BC-BD 11 to 13, where the paper has nine
of each. The deposited thresholds are kept. The BC-TD count depends on this choice.'''.splitlines(keepends=True)})
res('fig2a-bc-td-share','**Result: partially reproduced, on an assumption.** Six of 67 TD cells (9.0%) are BC-TD, below the accepted 11.7 to 14.3%, whether the TD score has to stay within the shuffle in all four compartments (a) or in every compartment that passes the vector length criterion (b). The subgroup is present and smaller than in the paper. Nine cells (13.4%) meet a looser rule that the criterion does not name, any three compartments that pass both tests.')
res('fig2a-bc-td-single-compartments','**Result: not reproduced, on an assumption.** The six BC-TD cells have mean TD scores below zero, significantly in vanilla 1 (-0.17, p = 0.007) and lemon 1 (-0.16, p = 0.039), and three of the four median vector lengths are above the accepted range (0.35, 0.31 and 0.25 against 0.27, 0.25 and 0.22). The criterion asks for scores that do not differ from zero. A score below zero is no fourfold pattern, so this departs from the printed test and not from the idea that these cells lose the pattern. The other parts hold: the mean autocorrelograms have one counted peak, at 0 degrees, and differ from the substitute shuffle in all four compartments. With the nine cells of the looser rule no TD score differs from zero (p 0.075 or more) and only the medians fail. Medians from spike headings, as the Methods word it, are higher still (0.40 to 0.49).')
res('fig2a-bc-td-rotates-90','**Result: reproduced, on an assumption.** The six cells\' cross-correlograms peak 84 to 90 degrees clockwise (V = 5.99, p = 0.00027; circular mean 89.0 degrees), and the mean cross-correlogram differs from the substitute shuffle under both KS readings. The nine cells of the looser rule give the same (V = 8.98, p = 1.1e-05).')
res('bc-td-not-bidirectional','**Result: reproduced, on an assumption.** The BD scores of the six BC-TD cells do not differ from zero in any compartment (means 0.067 to 0.250, p 0.29 or more), and the same holds with boxcar curves and with the nine cells of the looser rule (p 0.79 or more). With six cells the test can only find a large effect.')
res('td-unclassified-share','**Result: partially reproduced, on an assumption.** Thirty-three of 67 TD cells (49.3%) are neither BC-TD nor WC-TD with reading (b) of both, above the accepted 38.7 to 47.3%. Reading (a) of WC-TD gives 62.7%. With the looser BC-TD rule it is 30 cells (44.8%), within the range.')
res('no-hierarchy-of-compartments','''**Result: reproduced, on an assumption.** In the first box baseline no cell directional in its single compartments keeps its direction within an odour and turns between odours, by preferred directions (a), and no cell at all does by cross-correlogram peaks (b). Three of the 67 TD cells show the pattern in (a) when weakly tuned cells are counted. The result for (b) is the same with limits of 30 and 60 degrees.

The door-closed trials give another answer. Relative to the box, 26 (a) or 27 (b) of 71 HD cells and three of 66 TD cells show the pattern. All the HD cells are in sessions where each odour had a trial to itself, and none of the 22 HD cells recorded with both odours in each trial shows it. Within one door-closed trial, directional HD cells keep their direction across two compartments of the same odour in 96 of 97 pairs and of different odours in 46 of 46. So in HD cells the change goes with the trial and not with the odour, and these trials cannot show a hierarchy by odour. The first box baseline decides.''')
rep(find('claim:fig4b-bc-bd-single-compartments')+1,('differ from the substitute shuffle.','differ from the substitute shuffle. Medians from spike headings are 0.32 in both.'))
i=find('claim:fig5b-bd-in-open-arena')+1; put(i,S(i)+' Vector lengths of the spike headings, as the Methods word it, give medians of 0.180 and 0.171 (b) or 0.144 and 0.171 (a), all outside.')
i=find('claim:fig5c-md-in-cylinder')+1; put(i,S(i)+' The deposit has one cell more than the paper. Leaving out one of the nine BD cells brings the share within range for three of them (41.1%), and share and both medians for two of these (0.159 and 0.167, or 0.156 and 0.167). Nothing says which cell the paper left out, so all 74 are used. Medians from spike headings are 0.249 and 0.240 (b).')
i=find('claim:fig4c-wc-bd-share')+1; put(i,S(i)+' With the vector length of spike headings as well, the full wording of the Methods, 13 cells (27.1%) are.')
i=find('claim:fig6b-dwell-times-uniform')+1; put(i,S(i)+' The paper does not name the frame. Camera coordinates, in which the head directions are stored, are assumed.')
i=find('claim:fig7-single-trial-eb-md-over-hd')+1; put(i,S(i)+' Seventeen cells have a baseline without egocentric results, counted as not passing. Without them (a) holds as well (p = 0.0019, 0.00025 and 0.44).')
i=find('claim:fig10a-isi-latency')+1; put(i,S(i)+' That match shows only which column Table 3 was made from. It is not separate support for the claim, as the column mixes two settings over the groups.')
res('fig10c-tuning-width','**Result: not reproduced, on an assumption.** With the width of the deposited code, twice the circular standard deviation, HD cells are narrowest (109.4 degrees, the printed value) against 127.7 for the six BC-TD cells and 140.2 for BC-BD. BC-BD differ from HD cells (p = 0.0001) and BC-TD do not (p = 0.21), so the two tests the criterion asks for do not both hold. The door-closed trials agree (p = 0.21), and widths at half height fail for BC-TD in every variant. With the nine cells of the looser BC-TD rule both tests hold with the code\'s width (p = 0.034 and 0.0001) and the TD mean of 128.3 is just below its accepted range (133.97 plus or minus 5.42), so the loss of the effect in BC-TD comes from having six cells and not nine.')
# blocked list
i=next(i for i,c in enumerate(C) if S(i).startswith('- `fig1-td-cells-4box`: blocked'))
rep(i,('so cells cannot be assigned to subregions.','so most cells cannot be assigned to subregions. In the rats with one site, 21 of 22 MD cells are dysgranular and all five HD cells granular, the direction of the claim, but that is 27 of the 217 cells and each site has its own rats.'))
i=len(C)-1; s=S(i)
for c,o in {'fig2a-bc-td-share':'Partially reproduced, assumed','fig2a-bc-td-single-compartments':'Not reproduced, assumed','td-unclassified-share':'Partially reproduced, assumed','fig10c-tuning-width':'Not reproduced, assumed'}.items():
    s,n=re.subn(rf'(\| {c} \| ).*( \|)',rf'\g<1>{o}\2',s); assert n==1
a='- Where a rule asks for the shuffle of a single compartment, the deposited whole-box threshold is used.'
assert a in s
s=s.replace(a,a+' Substitute thresholds per compartment change the BC-TD count from six to between five and nine.\n- BC-TD cells are the six that the criterion\'s two readings give. The paper has nine, which only a looser rule gives.')
a='No column names a trial\'s type (1-box baseline, box baseline, door closed, dark, rotated)'
assert a in s
s=s.replace(a,'The README says only that trials a and g are usually the 1-box and b to f the box. '+a)
put(i,s)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 edit2.py; cd ~/work/encore-registry/encore-registry; git diff entries/zhang-2022/rsc.py | tail -8; time python tools/entry.py all entries/zhang-2022 2>&1 | tail -4; cd $TMPDIR; python3 show.py 5 91 93 94 95 claim:fig2a-bc-td-share | cut -c1-500; python3 - <<'E'
import json
nb=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb'))
for c in nb['cells']:
    t=''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
    if 'cells with a baseline without' in t: print(t)
    for o in c.get('outputs',[]):
        if o.get('name')=='stderr' or o['output_type']=='error': print('ERR',t[:300])
E
```

```
def vector_length(c, n, fold=1, w=GAUSS):
     """Rayleigh vector length as mapHD.m computes it: the (multiplied) headings of the spikes are binned,
     divided by the dwell time of the original headings, smoothed, and the length of the resulting curve taken."""
-    k = np.clip(np.round(((CENTRES * fold) % 360 - 1) / (359 / 59)), 0, 59).astype(int)
+    k = np.round(((CENTRES * fold - 1) % 360) / (359 / 59)).astype(int) % 60
     folded = np.zeros(60)
     np.add.at(folded, k, c)
     r = smooth(rate(folded, n), w)
Installed kernelspec registry-zhang-2022 in executed/zhang-2022/.venv/share/jupyter/kernels/registry-zhang-2022
0 error(s)
pass  reproduce_zhang_2022.ipynb  (125 s)

real	2m20.957s
user	3m27.:00s
sys	0m8.412s

#### 5 
curves of the first box baseline 935 | without a unique whole-number solution 0
r recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0001 0.0004 0.0004] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.0004, '974.12052019.1.1', 3, 498), (0.0004, '976.30042019.2.1', 2, 675), (0.0004, '976.24042019.2.1', 1, 1231)]
r2 recomputed from the counts against the stored one: median, 99th percentile and largest difference [0.0069 0.0497 0.0931] | three worst (difference, cell, compartment with 0 the whole box, spikes): [(0.0931, '006.15082019.6.1', 2, 113), (0.0771, '978.20062019.6.2', 1, 543), (0.0743, '006.18052019.6.3', 4, 218)]
[... 82 more lines not kept]
```

**Agent**

The notebook is clean, and every updated number matches its text. Now I'm writing the attempt record (outcomes, notes, findings and the round-1 verification) and the README.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/rec.py <<'E'
import yaml,re,copy
A='attempts/zhang-2022-01.yaml'
raw=open(A).read(); d=yaml.safe_load(raw)
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
dump=lambda x: yaml.dump(x,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
import difflib; print("roundtrip diff lines:",sum(l[0] in '+-' for l in difflib.unified_diff(raw.splitlines(),dump(d).splitlines(),lineterm='')))
O={o['claim']:o for o in d['outcomes']}
def rn(c,*prs):
    for a,b in prs:
        assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def dv(c,start,new):
    L=O[c]['deviations']; i=[k for k,x in enumerate(L) if x.startswith(start)]; assert len(i)==1,(c,start,i)
    if new is None: L.pop(i[0])
    else: L[i[0]]=new
for o in d['outcomes']:       # grammar
    o['notes']=re.sub(r'((?:[\w-]+ and )+[\w-]+) is blocked for want of the unselected cells\. The cells it selects',r'\1 are blocked for want of the unselected cells. The cells they select',o['notes'])
thr=("Single-compartment shuffles are not deposited, so the deposited whole-box 95% thresholds stand in for them where a rule compares a single compartment with its shuffle. Assumed, because the paper words the rule as 'not exceeding the shuffle control per cell' (Methods, Selection criteria) and the deposit has one threshold per cell. Substitute thresholds per compartment, scaled to the deposited ones, give 5 or 6 BC-TD and 8 or 9 BC-BD cells over five seeds; unscaled they give 7 to 9 and 11 to 13.")
for o in d['outcomes']:
    L=o.get('deviations',[])
    for i,x in enumerate(L):
        if x.startswith('Single-compartment shuffles'): L[i]=thr
six="BC-TD cells are the six that both readings of the share claim's criterion give. The paper has nine, which only a looser rule gives (any three compartments that pass both tests); its nine cells are shown as a variant and do not decide."
for c in ('fig2a-bc-td-single-compartments','fig2a-bc-td-rotates-90','bc-td-not-bidirectional','fig10c-tuning-width'): dv(c,'BC-TD cells are chosen',six)
o=O['fig2a-bc-td-share']; o['outcome']='partially_reproduced'; o['measured']=9.0
o['notes']=("Six of 67 TD cells (9.0%) are BC-TD, below the accepted 11.7 to 14.3%, whether the TD score has to stay within the shuffle in all four compartments (a) or in every compartment that passes the vector length criterion (b); both pick the same cells. The subgroup is present and three cells smaller than in the paper. Nine cells (13.4%) meet a looser rule that the criterion does not name, any three compartments that pass both tests. The first version of this record took that rule for reading (b) and called the claim reproduced; the verifier found the difference. The three extra cells each have one passing compartment with a TD score of 0.29 to 0.78, against whole-box thresholds of 0.10 to 0.14. The count depends on the thresholds: with the substitute shuffle's own thresholds per compartment it is 7 to 9 over five seeds, and 5 or 6 when these are scaled to the deposited ones. Four of the six cells come from rat 006. Open for the paper's authors: in how many compartments must the TD score stay within the shuffle, and which shuffle is used for single compartments? fig1-td-cells-4box is blocked for want of the unselected cells. The cells it selects are deposited, so this claim is tested on them.")
dv('fig2a-bc-td-share','Reading (b) of the criterion',"Readings (a) and (b) of the criterion give the same six cells. A looser rule that gives the paper's nine is shown and does not decide.")
o=O['fig2a-bc-td-single-compartments']; o['outcome']='not_reproduced'; o['measured']=[0.35,0.253,0.314,0.304]
o['notes']=("The six BC-TD cells have mean TD scores below zero, significantly in vanilla 1 (-0.17, p = 0.007) and lemon 1 (-0.16, p = 0.039); vanilla 2 (-0.11, p = 0.071) and lemon 2 (-0.08, p = 0.25) do not differ. Three of the four median vector lengths are above the accepted range (0.35, 0.31 and 0.25 against 0.27, 0.25 and 0.22 in vanilla 1, lemon 1 and vanilla 2); lemon 2 matches (0.30 against 0.32). The criterion asks for no difference from zero even for a partial result, so the claim is not reproduced. A score below zero is no fourfold pattern, so the failure is of the printed test and not of the idea that these cells lose the pattern. The mean autocorrelograms have one counted peak, at 0 degrees, and differ from the substitute shuffle in all four compartments. The paired test against the substitute is not significant (p 0.073 or more). With the nine cells of the looser rule no score differs from zero (p 0.075 to 0.91), the medians are 0.40, 0.30, 0.38 and 0.32 (vanilla 1, vanilla 2, lemon 1, lemon 2) and only the medians fail, which would be a partial result. Medians from spike headings, as the Methods word it, are 0.47, 0.40, 0.49 and 0.47, further from the paper.")
o=O['fig2a-bc-td-rotates-90']
o['notes']="The six cells' cross-correlograms peak 84 to 90 degrees clockwise (V = 5.99, p = 0.00027; circular mean 89.0 degrees), and the mean cross-correlogram differs from the substitute shuffle under both KS readings. The paper gives V = 7.98 for nine cells. The nine cells of the looser rule give V = 8.98, p = 1.1e-05. All cells are within 45 degrees of 90."
o=O['bc-td-not-bidirectional']
o['notes']="The BD scores of the six BC-TD cells do not differ from zero in any compartment (means 0.067 to 0.250, p 0.29 or more), and the same holds with boxcar curves and with the nine cells of the looser rule (p 0.79 or more). The paper's means are 0.07, 0.08, 0.04 and -0.09 (vanilla 1, vanilla 2, lemon 1, lemon 2); here they are 0.074, 0.250, 0.142 and 0.067. With six cells the test can only find a large effect."
o=O['td-unclassified-share']; o['outcome']='partially_reproduced'; o['measured']=49.3
o['notes']="Thirty-three of 67 TD cells (49.3%) are neither BC-TD nor WC-TD with reading (b) of both share claims, above the accepted 38.7 to 47.3%. Reading (a) of WC-TD gives 42 cells (62.7%). A large unclassified group is present, four cells larger than in the paper. With the looser BC-TD rule it is 30 cells (44.8%), within the range. The change follows that of fig2a-bc-td-share."
dv('td-unclassified-share','Reading (b) of both',"Reading (b) of both share claims is used. For BC-TD it picks the same cells as (a); for WC-TD it is the one that matches the paper.")
rn('fig2b-wc-td-share',('so the match rests on the deposited measures.','so the match rests on the deposited measures. No set of measures puts both this share and that of fig4c-wc-bd-share within tolerance.'))
rn('fig4c-wc-bd-share',('One cell has a BD score',"With the vector length of spike headings as well, the full wording of the Methods, 13 cells (27.1%) are. One cell has a BD score"))
o=O['no-hierarchy-of-compartments']; n=o['notes']; a,z=n.index('In the door-closed trials'),n.index("Open for the paper's authors")
o['notes']=n[:a]+("In the door-closed trials, relative to the box, the pattern appears in 3 of 66 TD cells and in 26 (a) or 27 (b) of 71 HD cells; in camera coordinates it is 3 and 37 or 38. All of the 26 or 27 HD cells are in sessions where each odour had a trial to itself, and none of the 22 HD cells recorded with both odours in each trial shows it. Within one door-closed trial, directional HD cells keep their direction across two compartments of the same odour in 96 of 97 pairs and of different odours in 46 of 46. In HD cells the change therefore goes with the trial and not with the odour, and these trials cannot show a hierarchy by odour. ")+n[z:]
dv('no-hierarchy-of-compartments','The first box baseline (i) decides',"The first box baseline (i) decides. Assumed, because Results place the statement among the results from it, and because the door-closed trials (ii) put the two odours in different trials in most sessions (49 of 71 HD cells and 52 of 66 TD cells), where a change between trials looks like one between odours. The door-closed reading gives the opposite result.")
rn('fig4b-bc-bd-share',("Every other set of measures tried also gives nine cells.","Every other set of measures tried also gives nine cells. With substitute thresholds per compartment it is 8 or 9 when scaled to the deposited ones and 11 to 13 when not, over five seeds."))
rn('fig4b-bc-bd-single-compartments',("The paired test against the substitute","The lemon mean has the opposite sign, which the criterion does not test. Medians from spike headings are 0.32 in both compartments, outside tolerance, so the match rests on the deposited measure. The paired test against the substitute"))
rn('fig4c-wc-bd-single-compartments',("The selection asks","The means are also above the 95th percentile of the substitute shuffle of each compartment (0.52 and 0.54). The selection asks"))
rn('fig5b-bd-in-open-arena',("and the second is outside tolerance.","and the second is outside tolerance. Medians from spike headings are 0.180 and 0.171 (b) or 0.144 and 0.171 (a), all outside, so the match rests on the deposited measure."))
rn('fig5c-md-in-cylinder',("Leaving one of them out gives 41.1 or 42.5%.","Leaving out one of them gives 41.1% for three of the nine, within tolerance, and 42.5% for the others. For two of the three (911.11072018.1.1 and 974.04112018.1.1) both medians are then within tolerance too (0.159 and 0.167, or 0.156 and 0.167), and the claim would be met in full. Nothing says which cell the paper left out, so all 74 are used and the outcome stays partial. Medians from spike headings are 0.249 and 0.240 (b)."))
dv('fig5c-md-in-cylinder','74 cells where',"74 cells where the paper has 73; the extra BD cell cannot be named. Rat 911 contributes one cell, assigned to the cylinder by the size of its map alone (30 bins, against 44 to 46 for the rat's other cells).")
rn('fig5d-cue-rotation',("Most cells follow the card","The inconsistent part rests on three cells. Most cells follow the card"))
rn('fig6a-preferred-directions-uniform',) if False else None
rn('fig7-single-trial-eb-md-over-hd',("The paper prints","Seventeen cells have a 1-box baseline without egocentric results, which counts as not passing; without them (a) gives p = 0.0019 (TD against HD), 0.00025 (BD against HD) and 0.44 (TD against BD). The paper prints"))
O['fig7-few-egocentric-cells']['deviations'].append("Trials without egocentric results (14 cells in the first 1-box baseline, 6 in the final one, none in the box) count as not passing. The count under (c), which decides, has none.")
o=O['fig8b-md-in-dysgranular']; o['output']='subregion-variant'
o['notes']="No column gives a cell's subregion, its tetrode's depth or the histology, and Table 2 gives sites per rat only, so most cells cannot be assigned to subregions. In the rats that Table 2 lists with one site, 21 of 22 MD cells are dysgranular and all five HD cells granular. This agrees in direction, but it covers 27 of the 217 cells, and the site is confounded with the rat."
rn('fig10a-isi-latency',("but those values were made with a longer window.","but those values were made with a longer window. That match shows only that the table was made from the column, and is not separate support."))
O['fig10a-burst-index']['deviations'][0]="The criterion's 6 ms is used. The paper's values need 12 ms, which is shown as a variant. The deposited code has no burst function, so the 12 ms comes from the match with the `burst_index` column."
o=O['fig10c-tuning-width']; o['outcome']='not_reproduced'; o['measured']=[127.73,140.22,109.38]
z=o['notes'][o['notes'].index("Open for the paper's authors"):]
o['notes']=("With the width of the deposited code, twice the circular standard deviation, HD cells are narrowest (109.4 degrees, the printed value) against 127.7 for the six BC-TD cells and 140.2 for BC-BD. BC-BD differ from HD cells (p = 0.0001) and BC-TD do not (p = 0.21), so the tests the criterion asks for do not both hold. The door-closed trials agree (p = 0.21 for BC-TD), and widths at half height fail for BC-TD in every variant. With the nine cells of the looser BC-TD rule both tests hold (p = 0.034 and 0.0001) and the TD mean, 128.3, is just below its accepted range (133.97 plus or minus 5.42), which would be a partial result. The difference between BC-TD and HD is as large with six cells (18 degrees) as with nine (19 degrees), and the smaller group cannot show it. Table 3's degrees of freedom agree with nine TD cells. The HD mean and standard error equal the printed ones (109.38 and 2.29), which supports the code's definition. The F is 18.61 with six cells and 20.05 with nine, near the 20.0 that the printed means and errors imply and unlike the printed 11.33. ")+z.replace("fig1-hd-cells-4box","fig1-hd-cells-4box")
F=d['findings']
def fr(i,a,b): assert F[i-1]['statement'].count(a)==1,(i,a); F[i-1]['statement']=F[i-1]['statement'].replace(a,b)
fr(7,'No column names',"The README says only that trials a and g are usually the 1-box and b to f the box. No column names")
fr(8,"by dwell time; Methods","by dwell time, and takes the peak rate and preferred direction from the unsmoothed curve; Methods")
fr(11,"this analysis gives 20.05","this analysis gives 18.61 with six BC-TD cells and 20.05 with nine")
fr(12,"must the TD score stay within the shuffle in all four compartments or in the three that pass the vector length criterion?","in how many compartments must the TD score stay within the shuffle?")
s=F[11]['statement']; i=s.index("The answers change"); F[11]['statement']=s[:i]+"Six cells are BC-TD when it must do so in all four compartments or in all that pass the vector length criterion, and nine, the paper's count, only when any three that pass both tests are enough. WC-TD cells number 19 when both measures pass in the same compartments and 28 when they need not. The answers also decide the claims on single compartments, the unclassified cells and tuning width."
fr(15,"The MD cells behind the figure are not named.","The MD cells behind the figure are not named, and with six and not nine BC-TD cells the difference from HD cells is not significant.")
fr(17,"The first box baseline was assumed to decide.","In the door-closed trials 26 or 27 of 71 HD cells turn with the trial, which in most sessions is also the odour. The first box baseline was assumed to decide.")
# verification
rows={}
for l in open('transcripts/zhang-2022/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| (blocked|reproduced|partially_reproduced)([^|]*)\| (.*) \|$',l.strip())
    if m: rows[m[1]]=(m[2],m[3].strip(' ,'),m[4])
assert len(rows)==41 and set(rows)==set(O),(len(rows),set(O)-set(rows))
P={ # problem quotes added to the table's reason
'fig2a-bc-td-share':"(Problem 2) The claims file asks for TD scores within the shuffle in \"the three or more compartments that pass the Rayleigh criterion\". The code accepts any three compartments that pass both tests. The strict count lies between 6 and 9 and is not shown. The share stays within tolerance only at 8 or 9. (Problem 5) Whole-box 95% thresholds are applied to single compartments, and no sensitivity run uses per-compartment thresholds. The BC-TD and BC-BD counts could change.",
'fig2a-bc-td-single-compartments':"(Problem 4) The vector length medians are never computed from spike headings. This could change this claim, whose only failure is the medians. (Problem 11) Three BC-TD autocorrelograms have a secondary bump at 180° with prominence of 0.1 or more, excluded because the correlation is negative. (Problem 12) The nine BC-TD cells are probably not exactly the paper's nine.",
'fig2b-wc-td-share':"(Problem 3) No single measure set puts both the WC-TD and WC-BD shares in tolerance.",
'fig4b-bc-bd-share':"(Problem 5) Whole-box 95% thresholds are applied to single compartments. The BC-TD and BC-BD counts could change.",
'no-hierarchy-of-compartments':"(Problem 1) Every lemon-to-vanilla comparison set crosses trials d and e, and the headings are not corrected for the box's rotation between them. The reading should be rerun relative to the box, as cell 37 does for the dark trials.",
'fig5b-bd-in-open-arena':"(Problem 4) The vector length medians are never computed from spike headings, and it bears on fig5b and fig5c.",
'fig5c-md-in-cylinder':"(Problem 13) The cylinder group has 74 cells, not 73. Rat 911 contributes one cell assigned by map size alone. Dropping it gives 30/73 = 41.1%, within tolerance, but the medians still fail.",
'fig6b-dwell-times-uniform':"(Problem 6) Relative to the box, the 2-box lemon compartment is not uniform. The claims file names the reference frame as open for fig6a but not for fig6b. I kept \"reproduced\" because the criterion as written is met in camera coordinates.",
'fig7-few-egocentric-cells':"(Problem 14) Trials without egocentric results count as failures (14 and 6 cells in the two 1-box trials). The reference for the 50% distance shift is an assumption, and it was run three ways.",
'fig8b-md-in-dysgranular':"(Problem 8) In rats that Table 2 lists with a single site, 21 of 22 MD cells are dysgranular and all 5 HD cells are granular. This agrees in direction, but it covers 27 of 217 cells and is confounded with rat.",
'fig10a-isi-latency':"(Problem 7) The stored densities use different grids by group. The match of isi_fwhmx to Table 3 only shows that the table was made from that column. It is not independent support.",
'fig2a-bc-td-rotates-90':"(Problem 15) The heading sign is weakly supported by the box (65% and 40%) and well supported by the cylinder (90% against 0%).",
'fig2b-wc-td-single-compartments':"(Problem 9) The BD and TD thresholds of the substitute come out about twice the deposited ones. The KS results pass with both substitutes by wide margins. They are weak evidence, because a nearly flat mean null differs from almost any tuned curve.",
}
R={
'fig2a-bc-td-share':"Outcome changed to partially reproduced. The verifier is right that the code was looser than the criterion. The strict count is 6, the same six cells as reading (a), so the share is 9.0%, outside tolerance under both readings. The nine cells of the looser rule are kept as a labelled variant. Counts with substitute thresholds per compartment were added over five seeds (5 or 6 scaled to the deposited thresholds, 7 to 9 unscaled). The deposited per-cell threshold is kept, as the paper speaks of the shuffle control per cell.",
'fig2a-bc-td-single-compartments':"Outcome changed to not reproduced. The claim now uses the six cells of the criterion's readings. Their TD scores differ from zero, below it, in two compartments, and three medians fail. The results for the nine cells are shown beside them and would give a partial result. Medians from spike headings were added and are further from the paper (0.40 to 0.49). The secondary bumps are printed as before.",
'fig2a-bc-td-rotates-90':"Now tested on the six cells of the criterion's readings (V = 5.99, p = 0.00027), with the nine as a variant. The lines of contest_v2.m that give the order of the compartments and the sense of rotation are printed. Outcome unchanged.",
'bc-td-not-bidirectional':"Now tested on the six cells of the criterion's readings (p 0.29 or more), with the nine as a variant. Outcome unchanged.",
'td-unclassified-share':"Outcome changed to partially reproduced. With the corrected BC-TD count 33 of 67 cells (49.3%) are unclassified, above the accepted range. With the looser rule it is 44.8%.",
'fig2b-wc-td-share':"The notebook and the notes now say that no set of measures puts both shares within tolerance, and that the choice rests on the selection of the 217 cells. Outcome unchanged.",
'fig2b-wc-td-single-compartments':"No change. The summary says that the substitute's TD and BD thresholds are about twice the deposited ones.",
'no-hierarchy-of-compartments':"The door-closed trials were rerun relative to the box, with the rotations per cell printed. The pattern falls from 37 or 38 to 26 or 27 of 71 HD cells and stays at 3 TD cells. All those HD cells are in sessions where each odour had its own trial. A control within single trials was added, in which HD cells keep their direction across different odours (46 of 46 pairs) as across the same one (96 of 97), so the change goes with the trial. Outcome unchanged, resting on the first box baseline; the notes say that the door-closed reading gives the opposite result.",
'fig3b-dark-weaker-tuning':"The TD scores of every cell in the three trials are now printed. The printed t = -0.36 is still not matched. Outcome unchanged.",
'fig4b-bc-bd-share':"Counts with substitute thresholds per compartment were added (8 or 9 scaled to the deposited thresholds, 11 to 13 unscaled, over five seeds). The deposited per-cell threshold is kept. Outcome unchanged.",
'fig4b-bc-bd-single-compartments':"The notes say that the sign of the lemon mean is opposite. Medians from spike headings were added (0.32 in both, outside tolerance). Outcome unchanged.",
'fig4c-wc-bd-share':"The count with the full wording of the Methods is now in the result text. Outcome unchanged.",
'fig5b-bd-in-open-arena':"Medians from spike headings were added (0.180 and 0.171 over the passing cells, outside tolerance). The notes say that the match rests on the deposited measure. Outcome unchanged.",
'fig5c-md-in-cylinder':"The share and medians without each of the nine BD cells were added. Without rat 911's cell the medians over the passing cells are 0.159 and 0.167, both within tolerance, where the verifier, without this output, expected them to fail. The same holds without 974.04112018.1.1. Nothing says which cell the paper left out, so the outcome stays partial. Medians from spike headings were added and are outside tolerance.",
'fig5d-cue-rotation':"The notes say that the inconsistent part rests on three cells. Outcome unchanged.",
'fig6b-dwell-times-uniform':"The frame is recorded as an assumption, with the result relative to the box in the result text, and it is among the questions for the paper's authors. It is a gap in the claims file and not a misreading, so no question was put to a reader. Outcome unchanged.",
'fig7-few-egocentric-cells':"The handling of trials without results is now a deviation. None are missing in the box baselines, which decide. Outcome unchanged.",
'fig7-single-trial-eb-md-over-hd':"The test without the 17 cells that lack a result was added and agrees (p = 0.0019, 0.00025 and 0.44). Outcome unchanged.",
'fig8b-md-in-dysgranular':"The counts for the rats with one site were added in a cell of their own, and the notes no longer say that no cell can be assigned. Still blocked.",
'fig10a-isi-latency':"The notes and the result text now say that the match of the column is not separate support. Outcome unchanged.",
'fig10a-burst-index':"The notebook now shows that the deposited code has no burst function, so the 12 ms rests on the match with the column. Outcome unchanged.",
'fig10c-tuning-width':"Outcome changed to not reproduced, as a result of the corrected BC-TD group. With the six cells of the criterion's readings BC-TD do not differ from HD cells (p = 0.21). With the nine cells both tests hold as before, and this is shown as a variant. The mapHD.m line that defines the width is printed.",
}
res=[]
for o in d['outcomes']:
    c=o['claim']; v,x,why=rows[c]
    reason=why+(" (Low confidence.)" if 'low confidence' in x else '')+(' '+P[c] if c in P else '')
    res.append({'claim':c,'agrees':True,'outcome':v,'reason':reason,'response':R.get(c,"No change.")})
d['verifications']=[{'date':'2026-12-26','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module rsc.py and the claims file, with the paper's full text. The verifier tested helper functions on synthetic inputs and checked the Figshare file list. It gave its own outcomes without seeing the author's, and agrees says whether they matched. Four outcomes were changed afterwards because of its problem 2. Its other points led to a corrected vector length helper (problem 10, a heading bin that wrapped to the wrong end, used only in variants), the printed lines of the deposited code (problem 15) and the full list of columns and README. Its report is transcripts/zhang-2022/verifier-1-report.md.",'results':res}]
open(A,'w').write(dump(d))
# README
p='entries/zhang-2022/README.md'; s=open(p).read()
for st,o in (("Nine of the 67 TD cells (13%)","Partially reproduced, assumed"),("Within single compartments BC-TD cells","Not reproduced, assumed"),("The remaining 29 of 67 TD","Partially reproduced, assumed"),("In single compartments HD cells have narrower","Not reproduced, assumed")):
    s,n=re.subn(rf'(?m)^(\| {re.escape(st)}.*\| )[^|]*( \|)$',lambda m:m[1]+o+m[2],s); assert n==1,st
open(p,'w').write(s)
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']))
txt=open(A).read(); print('em dash' if '—' in txt else 'ok', 'rather' in txt)
E
PYB=$(command -v python); $PYB $TMPDIR/rec.py && git diff --stat && ls tools | head -50
```

```
roundtrip diff lines: 0
Counter({'reproduced': 22, 'partially_reproduced': 9, 'blocked': 8, 'not_reproduced': 2})
ok False
 attempts/zhang-2022-01.yaml                   | 693 ++++++++++++++++++++------
 entries/zhang-2022/README.md                  |   8 +-
 entries/zhang-2022/reproduce_zhang_2022.ipynb | 352 ++++++++++---
 entries/zhang-2022/rsc.py                     |   2 +-
 4 files changed, 829 insertions(+), 226 deletions(-)
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; git show HEAD:attempts/zhang-2022-01.yaml > $TMPDIR/old.yaml; python - <<'E'
import yaml,os
o={x['claim']:x['outcome'] for x in yaml.safe_load(open(os.environ['TMPDIR']+'/old.yaml'))['outcomes']}
d=yaml.safe_load(open('attempts/zhang-2022-01.yaml')); v={x['claim']:x['outcome'] for x in d['verifications'][0]['results']}
print("old==verifier",o==v); print({c['claim']:(o[c['claim']],c['outcome']) for c in d['outcomes'] if o[c['claim']]!=c['outcome']})
for c in d['outcomes']:
    t=(c.get('notes') or '')+' '.join(c.get('deviations',[]))
    if 'loose' in t and 0: print(c['claim'])
E
grep -n "zhang-2022" README.md | head -3; (time python tools/entry.py all entries/zhang-2022) 2>&1 | tail -6; git status --short | grep -v '^?? \.' ; grep -n -E "—|rather" entries/zhang-2022/README.md attempts/zhang-2022-01.yaml entries/zhang-2022/rsc.py | head; python3 - <<'E'
import json
nb=json.load(open('entries/zhang-2022/reproduce_zhang_2022.ipynb'))
print([i for i,c in enumerate(nb['cells']) if '—' in ''.join(c['source']) or ' rather ' in ''.join(c['source'])], sum(bool(c.get('outputs')) for c in nb['cells']), len({c['id'] for c in nb['cells']})==len(nb['cells']))
ex=json.load(open('executed/zhang-2022/reproduce_zhang_2022.ipynb'))
for c in ex['cells']:
    s=''.join(c['source'])
    if s.startswith('**Result'): print(s[:170])
E
```

```
Sat Dec 26 06:56:37 UTC 2026
old==verifier True
{'fig2a-bc-td-share': ('reproduced', 'partially_reproduced'), 'fig2a-bc-td-single-compartments': ('partially_reproduced', 'not_reproduced'), 'td-unclassified-share': ('reproduced', 'partially_reproduced'), 'fig10c-tuning-width': ('partially_reproduced', 'not_reproduced')}
0 error(s)
pass  reproduce_zhang_2022.ipynb  (124 s)

real	2m20.260s
user	3m26.509s
sys	0m8.423s
 M attempts/zhang-2022-01.yaml
 M entries/zhang-2022/README.md
 M entries/zhang-2022/reproduce_zhang_2022.ipynb
 M entries/zhang-2022/rsc.py
?? scripts
[] 0 True
**Result: partially reproduced, on an assumption.** Six of 67 TD cells (9.0%) are BC-TD, below the accepted 11.7 to 14.3%, whether the TD score has to stay within the shu
**Result: not reproduced, on an assumption.** The six BC-TD cells have mean TD scores below zero, significantly in vanilla 1 (-0.17, p = 0.007) and lemon 1 (-0.16, p = 0.
**Result: reproduced, on an assumption.** The six cells' cross-correlograms peak 84 to 90 degrees clockwise (V = 5.99, p = 0.00027; circular mean 89.0 degrees), and the m
**Result: reproduced, on an assumption.** The BD scores of the six BC-TD cells do not differ from zero in any compartment (means 0.067 to 0.250, p 0.29 or more), and the 
**Result: reproduced, on an assumption.** Twenty-eight of 67 TD cells (41.8%) are WC-TD when the TD score and the quadrupled vector length each exceed 0.15 in at least th
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls -la scripts | head; python tools/entry.py check entries/zhang-2022; python - <<'E'
import json,yaml
try:
    import jsonschema
    s=json.load(open('schemas/attempt.schema.json')); d=yaml.safe_load(open('attempts/zhang-2022-01.yaml'))
    print('schema errors',[e.message[:200] for e in jsonschema.Draft202012Validator(s).iter_errors(json.loads(json.dumps(d,default=str)))])
except ImportError: print('no jsonschema')
E
sed -n '/^verifications/,$p' attempts/zhang-2022-01.yaml | sed -n '1,75p'
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 06:33 scripts
0 error(s)
schema errors []
verifications:
  - date: '2026-12-26'
    kind: agent
    by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
    reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed,
      the helper module rsc.py and the claims file, with the paper's full text. The verifier tested helper
      functions on synthetic inputs and checked the Figshare file list. It gave its own outcomes without
      seeing the author's, and agrees says whether they matched. Four outcomes were changed afterwards
      because of its problem 2. Its other points led to a corrected vector length helper (problem 10,
      a heading bin that wrapped to the wrong end, used only in variants), the printed lines of the deposited
      code (problem 15) and the full list of columns and README. Its report is transcripts/zhang-2022/verifier-1-report.md.
    results:
      - claim: fig1-td-cells-4box
        agrees: true
        outcome: blocked
        reason: 'Only 142 of the 743 4-box cells are deposited, all preselected (cell 85). The firing
          rate part is testable: 5.02 or 4.65 Hz, both within tolerance (cell 3).'
[... 58 more lines not kept]
```

**Agent**

I've worked through every point in the round-1 report for `zhang-2022-01`. Four outcomes changed. The final `python tools/entry.py all entries/zhang-2022` run passed with 0 errors, in about two minutes. The record now has 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked. Nothing is committed or pushed.

## Outcomes that changed
All four follow from the verifier's problem 2. My code counted a cell as BC-TD (between-compartment tetradirectional) if any three compartments passed both tests, which is looser than reading (b) in the claims file. Applied as written, readings (a) and (b) pick the same six cells, not nine.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2a-bc-td-share` | reproduced | partially reproduced | 6/67 = 9.0%, accepted range 11.7 to 14.3% |
| `fig2a-bc-td-single-compartments` | partially reproduced | not reproduced | TD scores are significantly below zero in two compartments, and three medians miss |
| `td-unclassified-share` | reproduced | partially reproduced | 33/67 = 49.3%, accepted up to 47.3% |
| `fig10c-tuning-width` | partially reproduced | not reproduced | BC-TD against HD cells gives p = 0.21 with six cells |

The nine-cell group matches the paper's count, so it is shown as a labelled variant, but it decides nothing. With it, all four claims would keep their earlier outcomes.

## Corrected
- **Vector length helper:** the unexplained 0.039 difference was a bug that put the last heading bin at the wrong end. It is fixed, and the largest difference is now 0.0004. It only fed variants.

## Added
- **Door-closed trials, relative to the box:** the hierarchy pattern remains in 26 or 27 of 71 HD cells. All of them are in sessions where each odour had its own trial. Within a single trial, HD cells keep their direction across different odours in 46 of 46 pairs, so the change follows the trial and not the odour. The outcome stays reproduced and rests on the first box baseline.
- **Per-compartment shuffle thresholds, five seeds:** BC-TD is 5 or 6 cells when scaled to the deposited thresholds and 7 to 9 when not, so that count depends on this choice.
- **Medians from spike headings:** these are further from the paper than the deposited ones for every group tested.
- **Smaller outputs:**
  - TD scores per cell in the dark trials
  - the relevant lines of the deposited code
  - all table columns and the README text
  - the recording-site counts from Table 2
  - the egocentric test without the cells that lack results

## Where I differ from the verifier
- **`fig5c-md-in-cylinder`:** the verifier expected the medians to fail without rat 911's cell. They fall within tolerance (0.159 and 0.167). Nothing says which cell the paper left out, so I kept the outcome as partial.

## Not done
- **Theta strength and egocentric maps:** these can't be recomputed, because the deposit has no LFP or positions.
- **12 ms burst window:** the deposited code has no burst function, so this value rests only on the match with the `burst_index` column.
- **Question for a reader:** none was added, because the verifier found no misreading of the paper. The reference frame missing from `fig6b-dwell-times-uniform` is recorded as an assumption and as a question for the paper's authors.
- **Critical findings:** none are rated critical, so round 2 has none to review.

## End of run

32 turns, 15 minutes, $4.14 at API prices, result: success.
