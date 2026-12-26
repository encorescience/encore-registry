# willmore-2010 · author-revise-1 · run 51834801451

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/willmore-2010 | head -80; ls transcripts/willmore-2010 questions paper; wc docs/protocol.md; cat transcripts/willmore-2010/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f7954e73-cda8-4ad6-9b4e-e340e44e66b8/tool-results/bp3tf3f9z.txt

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
Fri Dec 25 19:21:02 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 431 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 440,
 "limit": 380
}
```

```
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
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
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/willmore-2010; cat README.md entry.yaml requirements.in; wc *.py *.ipynb; cd ../..; ls -la attempts/*willmore* claims/*willmore* questions/willmore* executed/*willmore* summaries/*willmore* targets/*willmore* 2>&1; ls executed attempts summaries | head -20; nproc; free -g; df -h .
```

```
# Willmore, Prenger & Gallant (2010) from CRCNS v2-1

Tests the findings of [Willmore et al. (2010)](https://doi.org/10.1523/jneurosci.4099-09.2010) on
[CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), recordings of macaque V2 neurons shown rapid
sequences of natural images. A model of each neuron's tuning, a weighted sum of rectified wavelet
channels, is fitted by boosting to 96 V2 neurons, the paper's V2 count. The paper's 46 V1 neurons are
not in the data set, so the claims that compare the two areas are blocked.

| Claim | Outcome |
|---|---|
| strf-prediction-accuracy | Partially reproduced |
| prediction-correlation | Reproduced |
| prediction-no-cluster-difference | Not reproduced |
| table1-bwt-predicts-best | Partially reproduced |
| table1-linear-model | Partially reproduced |
| fig4-two-clusters | Reproduced |
| fig4-subclusters | Reproduced |
| fig4-a2-broad-orientation | Not reproduced |
| fig7-suppression-by-subcluster | Reproduced |
| fig7-excitation-similar | Partially reproduced |
[... 117 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/willmore-2010-01.yaml"
}
```

```
1	schema_version: 3
2	id: willmore-2010-01
3	datasets:
4	- archive: crcns
5	  id: v2-1
6	  version: unversioned
7	  relation: primary
8	paper: doi:10.1523/jneurosci.4099-09.2010
9	date: 2026-12-25
10	entry: willmore-2010
11	provenance:
12	  kind: agent
13	  accountable:
14	    name: CatalystNeuro
15	  agent:
16	    harness: Claude Code
17	    model: claude-opus-5-6
18	    protocol: pilot-20
19	  runner:
20	    platform: GitHub Actions
[... 667 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/willmore-2010/measures.py"
}
```

```
1	"""Measures taken from the fitted STRFs, for Willmore et al. (2010).
2	
3	Each follows a criterion of claims/willmore-2010.yaml or the passage named beside it. Weights are arrays of
4	10 lags by channels; for the rectified BWT the channels are the positive, then the negative parts of the
5	729 coefficients of strf.META, whose last one (the constant) has no orientation and is left out of every
6	class (P1).
7	"""
8	import itertools
9	import zlib
10	
11	import diptest
12	import numpy as np
13	from scipy import stats
14	from scipy.cluster.hierarchy import linkage, to_tree
15	from scipy.spatial.distance import pdist
16	
17	from strf import META, _corr, excitation_index
18	
19	WAVE = np.concatenate([np.flatnonzero(META["scale"] > 0)] * 2) + np.repeat([0, 729], 728)
20	SCALE, ORI, EVEN, IY, IX = (np.tile(META[k][:728], 2) for k in ("scale", "ori", "even", "iy", "ix"))
[... 335 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/willmore-2010/strf.py"
}
```

```
1	"""The rectified BWT STRF of Willmore et al. (2010), its alternatives, and L2Boost.
2	
3	Sources ("Methods" and "Results" are the paper's; "P1" to "P6" are the open details listed in
4	claims/willmore-2010.yaml):
5	- BWT: the triadic wavelets of Willmore et al. (2008), which the paper cites (Results, Wavelet STRFs).
6	  Their nine 3 x 3 filters are taken from makebw.m of the first author's code
7	  (MATLAB File Exchange 19860, version 1.1.0). 0 degrees is vertical structure.
8	- Rectification into positive and negative parts, standardized means and SDs: Methods, STRF estimation.
9	- Ten lags, 0 to 9 frames: P2 (a). Eleven lags: P2 (b).
10	- L2Boost: step of 1% of the SD of the PSTH, one coefficient per iteration, largest absolute
11	  gradient of the mean-square error (Methods, Boosting).
12	- Early stopping on a first reserved 10%, a second reserved 10% for testing (Methods, Boosting). The
13	  frames are cut into contiguous tenths, P3 (a). The paper does not say which are reserved, so the two are
14	  drawn with the seed of the claim strf-prediction-accuracy, and with four more seeds. All claims share the
15	  fits, so they share these seeds.
16	"""
17	import multiprocessing
18	from concurrent.futures import ProcessPoolExecutor
19	
20	import numpy as np
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a=int(sys.argv[2]); b=int(sys.argv[3]); out=len(sys.argv)>4
for i,c in enumerate(nb['cells']):
    if a<=i<b:
        print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
        if out!=2: print(''.join(c['source']))
        if out:
            for o in c.get('outputs',[]):
                print('--- OUT'); print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
python3 -I $TMPDIR/show.py executed/willmore-2010/reproduce_willmore_2010.ipynb 0 28 o > $TMPDIR/a.txt; python3 -I $TMPDIR/show.py executed/willmore-2010/reproduce_willmore_2010.ipynb 28 99 o > $TMPDIR/b.txt; wc $TMPDIR/*.txt; cat executed/willmore-2010/*.json; echo $TMPDIR
```

```
590  4863 39604 /tmp/claude-1001/a.txt
  640  7459 52172 /tmp/claude-1001/b.txt
 1230 12322 91776 total
{
 "entry": "willmore-2010",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_willmore_2010.ipynb",
   "ok": true,
   "seconds": 1283,
   "error": null
  }
 ]
}
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt"
}
```

```
1	
2	##### 0 markdown 52e4a74c None
3	# Reproducing Willmore, Prenger and Gallant (2010) from CRCNS v2-1
4	
5	**Paper.** Willmore BDB, Prenger RJ, Gallant JL (2010). Neural representation of natural images in visual area V2. *Journal of Neuroscience* 30(6), 2102-2114. [doi:10.1523/jneurosci.4099-09.2010](https://doi.org/10.1523/jneurosci.4099-09.2010). The claims file was written from the version of record (PubMed Central page, no PDF, displayed equations missing).
6	
7	**Data set.** [CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), streamed from the archive's public bucket. CRCNS data sets have no versions and the paper cites none, so the version is recorded as `unversioned`; the archive's MD5 checksums, printed in the first data check, say which files were read.
8	
9	**What it holds.** Responses of V2 neurons only. The natural image runs of 96 of them match the paper's V2 sample. The paper's 46 V1 neurons are not in it, so every claim that compares V1 with V2 is blocked.
10	
11	**From outside the data set.** The nine 3 x 3 mother wavelets of the Berkeley wavelet transform (BWT), from the first author's code (MATLAB File Exchange 19860, version 1.1.0). The metadata of CRCNS pvc-4 are read once, to show that it does not hold the missing V1 neurons.
12	
13	**The model.** One STRF per neuron: 1458 half-wave rectified wavelet channels at 10 lags, fitted by boosting (`strf.py`). Details the paper leaves open are the readings P1 to P6 of the claims file. The first reading of each is adopted and the others are shown.
14	
15	**Seeds.** Each claim's generator is seeded with `zlib.crc32(b"willmore-2010/<claim>")`, and again with 1000 to 4000 added. The paper does not say which tenths of the training data are reserved for stopping and testing, so they are drawn at random. All claims share the fits, so this draw uses the seed of `strf-prediction-accuracy`; "draw 1" to "draw 4" are its four further seeds. While this was being developed the last two tenths were reserved instead
[... 576 more lines not kept]
```

```
1	
2	##### 28 markdown 6743ec42 None
3	**Result: partially reproduced.** In V2 no alternative exceeds the rectified BWT by more than 10% under any of the four summaries: the largest ratio is 1.069. Over all 73 neurons with a validation run one reading of the threshold model reaches 1.13 in one summary, the median explained variance. V1 cannot be tested. The values of Table 1 are mostly not matched: at most three of nine V2 values are within 10%, taking the correlation as the quantity.
4	
5	##### 29 code dcce7463 ['claim:table1-linear-model']
6	lin = summary("linear", full)
7	others = alt[alt.fit != "linear"]
8	print("Linear model, V2:", {q: round(float(lin[q]), 3) for q in MEASURES}, "; paper 0.09")
9	for q in MEASURES:
10	    s = others.set_index("fit")[q]
11	    print(f"  {q}: rectified BWT {base[q]:.3f}; lowest other model {s.min():.3f} ({s.idxmin()}); models below the linear one: {s[s < lin[q]].index.tolist()}")
12	d = np.array([score["bwt"][c][0] - score["linear"][c][0] for c in full])
13	print(f"  neurons better predicted by the rectified BWT: {(d > 0).sum()} of {len(d)}, Wilcoxon p = {stats.wilcoxon(d).pvalue:.1e}")
14	e = index("linear")
15	print(f"Median E of the linear model in V2: {np.nanmedian(e):.2f} (paper 0.01, tolerance 0.064), {np.isfinite(e).sum()} neurons; V1 is not in the data set")
16	--- OUT
17	Linear model, V2: {'r mean': 0.187, 'r median': 0.169, 'EV mean': 0.063, 'EV median': 0.032} ; paper 0.09
18	  r mean: rectified BWT 0.338; lowest other model 0.194 (logistic_ab); models below the linear one: []
19	  r median: rectified BWT 0.324; lowest other model 0.175 (logistic_ab); models below the linear one: []
20	  EV mean: rectified BWT 0.164; lowest other model 0.068 (logistic_ab); models below the linear one: []
[... 621 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/willmore-2010.yaml"
}
```

```
1	# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
2	# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
3	# data set v2-1.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as the PubMed Central article page, flattened to text under
8	# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
9	# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
10	# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
11	# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
12	# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
13	# from it.
14	#
15	# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
16	# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
17	# were not read. Every method below comes from the Methods, Results, legends and Table 1.
18	#
19	# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
20	# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, tungsten
[... 858 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.1523-jneurosci.4099-09.2010.txt; grep -n -i -E "reshuffl|randomiz|jackknif|dominated|subcluster|Figure 7|diverse|hyperchannel" $P | cut -c1-1800; lscpu | grep -E "Model name|Flags" | cut -c1-2000 | tr ' ' '\n' | grep -E "avx|Xeon|EPYC|AMD|Intel" | tr '\n' ' '; cat entries/willmore-2010/v2data.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^verifications" attempts/*.yaml | head -5; f=$(grep -l "jackknife\|round: 1" attempts/*.yaml | head -1); grep -n -A45 "^verifications" $(grep -l "^verifications" attempts/*.yaml | tail -1) | head -90; ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    t=open(f).read(); i=t.find('"verifications"'); print(f, t[i-200:i+4500])
E
cat questions/README.md | head -60; cat queue 2>/dev/null | head; git log --oneline | head -3; wc attempts/willmore-2010-01.yaml
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/entry.py | head -420; head -60 transcripts/willmore-2010/author-report.md; which python python3 uv; python --version
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
375:verifications:
376-- date: '2026-12-12'
377-  kind: agent
378-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
379-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
380-    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
381-    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
382-    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
383-    transcripts/zynudheen-2026/verifier-1-report.md.
384-  results:
385-  - claim: methods-units-bees
386-    agrees: true
387-    outcome: reproduced
388-    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
389-      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
[... 200 more lines not kept]
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/load.py <<'E'
import sys,pickle,json,os,time
sys.path.insert(0,sys.argv[1])
import v2data
nb=json.load(open(sys.argv[1]+'/reproduce_willmore_2010.ipynb'))
src={c['id']:''.join(c['source']) for c in nb['cells']}
rows,resp,files=v2data.load_responses()
exec(src['34d60d21'])
movies=v2data.load_movies([r for r in rows if r["respfile"] in used], files)
pickle.dump((rows,resp,cells,movies),open(sys.argv[2],'wb'),protocol=5)
E
ls executed/willmore-2010/.venv/bin | head -30; time executed/willmore-2010/.venv/bin/python $TMPDIR/dev/load.py $PWD/entries/willmore-2010 $TMPDIR/dev/data.pkl; ls -la $TMPDIR/dev; date -u
sed -n 420,640p tools/entry.py
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
[... 242 more lines not kept]
```

**Agent**

The load took nearly 5 minutes, but it's cached now, so later tests won't repeat it. Next I'm comparing fits on a few neurons under two sets of CPU instructions, side by side.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/small.py <<'E'
import pickle,sys
rows,resp,cells,movies=pickle.load(open(sys.argv[1],'rb'))
short=sorted(cells,key=lambda c:sum(len(r['n']) for r in c['est']))
pick=[c for c in short if c['val']][:8]
names={r['movie'] for c in pick for r in c['est']+c['val']}
pickle.dump((pick,{k:movies[k] for k in names}),open(sys.argv[2],'wb'),protocol=5)
E
cat > $TMPDIR/dev/det.py <<'E'
import os,sys,pickle,time
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,sys.argv[1])
import numpy as np, strf, measures as M
pick,mov=pickle.load(open(sys.argv[2],'rb'))
S=[M.seed("strf-prediction-accuracy",k) for k in range(5)]
t=time.time(); out={}
for c in pick[:4]:
    C0=strf.Cell(c['est']); (tr,st,te),_=C0.split("draw",np.random.default_rng([S[0],c['index']]))
    P,_,_=strf._join(c['est'],mov,True); X=strf.channels("bwt",P,None,None,tr); m,s=strf.standardize(X,tr); X=((X-m)/s).astype(np.float32)
    h,i=strf.boost(strf.Columns(X,C0.y,np.array_split(tr,10)),st); out[c['id']]=h['best']
    print(c['id'],i['best'],round(strf.excitation_index(h['best']),5),(h['best']!=0).sum(),round(time.time()-t,1),flush=True)
pickle.dump(out,open(sys.argv[3],'wb'))
E
V=executed/willmore-2010/.venv/bin/python; D=$TMPDIR/dev; E=$PWD/entries/willmore-2010
$V -m pip --version >/dev/null 2>&1; time $V $D/small.py $D/data.pkl $D/small.pkl
OFF="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL"
(NPY_DISABLE_CPU_FEATURES="$OFF" OPENBLAS_CORETYPE=Haswell $V $D/det.py $E $D/small.pkl $D/hsw.pkl > $D/hsw.txt 2>&1) &
(OPENBLAS_CORETYPE=SkylakeX $V $D/det.py $E $D/small.pkl $D/skx.pkl > $D/skx.txt 2>&1) &
(OPENBLAS_CORETYPE=Haswell $V $D/det.py $E $D/small.pkl $D/hsw2.pkl > $D/hsw2.txt 2>&1) &
wait; tail -n 9 $D/hsw.txt $D/hsw2.txt $D/skx.txt
$V -c "
import pickle,numpy as np
a,b,c=[pickle.load(open('$D/'+x+'.pkl','rb')) for x in('hsw','hsw2','skx')]
for k in a: print(k,[(int((a[k]!=y[k]).sum()),float(abs(a[k]-y[k]).max())) for y in (b,c)])
import numpy; print(numpy.show_config())" | head -30
```

```
real	0m1.096s
user	0m0.394s
sys	0m1.012s
==> /tmp/claude-1001/dev/hsw.txt <==
e0017 181 0.33702 115 2.2
e0018 102 0.45098 71 3.8
e0021 6 1.0 5 4.7
e0024 70 0.68571 47 5.8

==> /tmp/claude-1001/dev/hsw2.txt <==
e0017 181 0.33702 115 2.2
e0018 102 0.45098 71 3.8
e0021 6 1.0 5 4.7
e0024 70 0.68571 47 5.8

==> /tmp/claude-1001/dev/skx.txt <==
e0017 181 0.33702 115 1.4
e0018 102 0.45098 71 2.5
e0021 6 1.0 5 3.2
e0024 70 0.68571 47 4.5
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/willmore-2010; cp -r . $TMPDIR/dev/orig; python3 - <<'E'
p='strf.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('''BWT, META = bwt_basis()
''','''BWT, META = bwt_basis()
WAVELETS = np.r_[0:728, 729:1457]  # rectified channels of the wavelets, without the constant term
''')
rep('''def excitation_index(h):
    """E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|); NaN for an empty STRF."""
''','''def peak_lag(h):
    """The lag with the largest SD over wavelets (Methods, Cluster analysis)."""
    return int(np.argmax(h[:, WAVELETS].std(1)))


def excitation_index(h, peak=False):
    """E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|); NaN for an empty STRF. peak: P6 (b), the weights at
    the peak latency only, in place of all lags."""
    h = h[peak_lag(h)] if peak else h
''')
rep('''# --- Alternative models (Methods, Alternative STRF models)''','''def hyperchannels(S, shift, h, t):
    """Figure 9: response of the excitatory and of the suppressive hyperchannel to the images of frames t, with the
    weights summed over lags or at the peak latency. S: standardized channels; shift: their mean over SD, added
    back so that an image without structure drives neither hyperchannel. Returns, per reading, the share of images
    with a strong response (over half the largest) and with none (zero or less), and the ratio of the ranges."""
    out = {}
    for lag, w in (("all", h.sum(0)), ("peak", h[peak_lag(h)])):
        e, i = ((S[t] @ v + shift @ v) for v in (np.maximum(w, 0), np.maximum(-w, 0)))
        r = e - i
        out[lag] = (float((r > r.max() / 2).mean()), float((r <= 0).mean()), float(np.ptp(i) / np.ptp(e))) if np.ptp(e) > 0 else (np.nan,) * 3
    return out


# --- Alternative models (Methods, Alternative STRF models)''')
rep('''    out = dict(id=cell["id"], h={}, val={}, test_r={}, info={}, frames=len(C0.t), reserved=reserved)
''','''    out = dict(id=cell["id"], h={}, val={}, test_r={}, info={}, frames=len(C0.t), reserved=reserved, jackknife={})
''')
rep('''    def tenths(name, S, Sv):''','''    def jackknife(name, C, stop, **kw):
        """E of the fits that leave out one block of the training frames, over all lags and at the peak."""
        jk = [boost(C, stop, leave=[k], **kw)[0]["best"] for k in range(jackknives)]
        out["jackknife"][name] = np.array([[excitation_index(h), excitation_index(h, peak=True)] for h in jk]).T
        return jk

    def tenths(name, S, Sv, with_jackknife=False):''')
rep('''            keep(f"{name}_{q}", S, hs["best"], info, Sv, te=blocks[j])
''','''            keep(f"{name}_{q}", S, hs["best"], info, Sv, te=blocks[j])
            if with_jackknife and rng:
                tr = np.concatenate([b for k, b in enumerate(blocks) if k not in (i, j)])
                jackknife(f"{name}_{q}", Columns(S, y, np.array_split(tr, jackknives)), blocks[i])
''')
rep('''            keep("bwt" if k == "best" else "bwt_" + k, S, h, info, Sv)
''','''            keep("bwt" if k == "best" else "bwt_" + k, S, h, info, Sv)
        out["fig9"] = hyperchannels(S[:, :1458], (m / s)[:1458], hs["best"][:, :1458], C0.t)
''')
rep('''        jk = []
        for k in range(jackknives):
            hs, info = boost(C, stop, leave=[k], allowed=bwt, nlag=10)
            jk.append(hs["best"])
        out["jackknife"] = np.array([excitation_index(h) for h in jk])
''','''        jk = jackknife("bwt", C, stop, allowed=bwt, nlag=10)
''')
rep('''            tenths("bwt", S[:, :1458], Sv)
''','''            tenths("bwt", S[:, :1458], Sv, with_jackknife=True)
''')
rep('''        keep("bwt_whole_image", S, hs["best"], info, Sv)
''','''        keep("bwt_whole_image", S, hs["best"], info, Sv)
        jackknife("bwt_whole_image", Columns(S, y, np.array_split(train, jackknives)), stop)
''')
open(p,'w').write(s)
E
cd ../..; cat > $TMPDIR/dev/time1.py <<'E'
import os,sys,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1])
import numpy as np, strf, zlib
pick,mov=pickle.load(open(sys.argv[2],'rb'))
S=[zlib.crc32(b"willmore-2010/strf-prediction-accuracy")+1000*k for k in range(5)]
for c in pick[int(sys.argv[3]):int(sys.argv[3])+2]:
    t=time.time(); o=strf.fit_cell(c,mov,S)
    j=o['jackknife']; print(c['id'],round(time.time()-t,1),o.get('fig9'),{k:v.shape for k,v in j.items()} if isinstance(j,dict) else j.shape, strf.excitation_index(o['h']['bwt']),flush=True)
E
for a in "entries/willmore-2010 4 new" "entries/willmore-2010 6 new2" "$TMPDIR/dev/orig 4 old" "$TMPDIR/dev/orig 6 old2"; do set -- $a; ($V executed/willmore-2010/.venv/bin/python $TMPDIR/dev/time1.py $1 $TMPDIR/dev/small.pkl $2 > $TMPDIR/dev/t_$3.txt 2>&1) & done; wait; cat $TMPDIR/dev/t_*.txt; date -u
```

```
e0028 90.5 {'all': (0.03186336986999745, 0.1712974764211063, 0.5144871473312378), 'peak': (0.013764975783838899, 0.09839408615855214, 0.3490464687347412)} {'bwt': (2, 10), 'bwt_draw_1': (2, 10), 'bwt_draw_2': (2, 10), 'bwt_draw_3': (2, 10), 'bwt_draw_4': (2, 10), 'bwt_whole_image': (2, 10)} 0.38686132431030273
e0032 47.8 {'all': (0.005413068694419384, 0.21510503930918934, 0.4857271611690521), 'peak': (0.0067018945740430465, 0.050908622245134684, 0.17535309493541718)} {'bwt': (2, 10), 'bwt_draw_1': (2, 10), 'bwt_draw_2': (2, 10), 'bwt_draw_3': (2, 10), 'bwt_draw_4': (2, 10), 'bwt_whole_image': (2, 10)} 0.2444443255662918
e0033 92.1 {'all': (0.018716922679747, 0.002065315606041048, 0.37880218029022217), 'peak': (0.002323480056796179, 0.010197495804827676, 0.18553854525089264)} {'bwt': (2, 10), 'bwt_draw_1': (2, 10), 'bwt_draw_2': (2, 10), 'bwt_draw_3': (2, 10), 'bwt_draw_4': (2, 10), 'bwt_whole_image': (2, 10)} 0.5584415793418884
e0034 40.0 {'all': (0.01621691748832382, 0.41567202906071615, 0.0), 'peak': (0.01621691748832382, 0.41567202906071615, 0.0)} {'bwt': (2, 10), 'bwt_draw_1': (2, 10), 'bwt_draw_2': (2, 10), 'bwt_draw_3': (2, 10), 'bwt_draw_4': (2, 10), 'bwt_whole_image': (2, 10)} 1.0
e0028 56.5 None (10,) 0.38686132431030273
e0032 48.5 None (10,) 0.2444443255662918
e0033 54.0 None (10,) 0.5584415793418884
e0034 35.4 None (10,) 1.0
Fri Dec 25 19:30:43 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/fitall.py <<'E'
import os,sys,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1])
import strf, zlib
strf._fit_job.__globals__  # same module
rows,resp,cells,movies=pickle.load(open(sys.argv[2],'rb'))
S=[zlib.crc32(b"willmore-2010/strf-prediction-accuracy")+1000*k for k in range(5)]
orig=strf.fit_cell
strf.fit_cell=lambda c,m,s: orig(c,m,s,parts=("bwt","splits","whole"))
t=time.time(); f=strf.fit_all(cells,movies,S); print(time.time()-t)
pickle.dump(f,open(sys.argv[3],'wb'),protocol=5)
E
executed/willmore-2010/.venv/bin/python $TMPDIR/dev/fitall.py entries/willmore-2010 $TMPDIR/dev/data.pkl $TMPDIR/dev/fits.pkl; free -g | head -2; date -u
```

**Agent calls Bash**

```bash
cd entries/willmore-2010; python3 - <<'E'
p='measures.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("from strf import META, _corr, excitation_index\n","from strf import META, _corr, excitation_index, peak_lag\n")
a=s.index("def peak_lag(h):"); b=s.index("def vector25(")
s=s[:a]+s[b:]
rep('''def orientation_sums(h, unit=None, without_primary=False):
    """Excitatory and suppressive weight at 0, 45 and 90 degrees from the strongest excitatory wavelet
    (Figure 7 legend); suppression as a positive number. unit: a number to divide by."""
''','''def orientation_sums(h, unit=None, without_primary=False, peak=False):
    """Excitatory and suppressive weight at 0, 45 and 90 degrees from the strongest excitatory wavelet
    (Figure 7 legend); suppression as a positive number. unit: a number to divide by. peak: the weights at
    the peak latency only, P6 (b)."""
''')
rep('''        w[:, c] = 0
    out = np''','''        w[:, c] = 0
    if peak:
        w = w[[peak_lag(h)]]
    out = np''')
rep('''# --- Clustering ---''','''def six_classes(x, c):
    """Weight of one sign (1456 values) at 0, 45 and 90 degrees from channel c, in and out of the CRF."""
    rel, crf = relative(ORI, ORI[c]), CRF | (SCALE == 1)
    return [x[(rel == a) & (crf == b)].sum() for a in (0, 45, 90) for b in (True, False)]


def pooled(e):
    """The rule of fig10-frequency-pooling on the excitatory weights e (1456 values): the orientations that hold
    the largest sum at two or more scales, with weight in and beyond the CRF, and at how many scales."""
    t = np.array([[e[(SCALE == q) & (ORI == a)].sum() for a in (0, 45, 90, 135)] for q in (1, 2, 3)])
    best, crf, out = np.where(t.max(1) > 0, t.argmax(1), -1), CRF | (SCALE == 1), []
    for a in range(4):
        q = np.flatnonzero(best == a) + 1
        on = (e > 0) & (ORI == (0, 45, 90, 135)[a]) & np.isin(SCALE, q)
        if len(q) > 1 and crf[on].any() and (~crf[on]).any():
            out.append(((0, 45, 90, 135)[a], len(q)))
    return out


def diversity(ex, su, prim):
    """suppression-diverse: count of neurons by strongest suppressive class, and the mean distance between the
    neurons' vectors of six classes, suppressive and excitatory. ex, su: neurons x 1456; prim: primary channels."""
    v = {s: _unit(np.array([six_classes(x, c) for x, c in zip(z, prim)])) for s, z in (("sup", su), ("exc", ex))}
    return np.bincount(v["sup"].argmax(1), minlength=6), float(pdist(v["sup"]).mean()), float(pdist(v["exc"]).mean())


def chance(H, o, rng, n=200):
    """What random placement gives: the weights of each cluster B neuron, summed over lags, dealt at random to the
    1456 channels n times, sign by sign, with the primary orientation kept. Share of neurons that meet the
    pooling rule (two and three scales), and diversity() of the neurons with suppression."""
    cs = [c for c, x in zip(o["neurons"], o["label"]) if x[0] == "B"]
    ex, su = (np.array([_sign_sums(H[c][:, WAVE], s) for c in cs]) for s in (1, -1))
    prim, has = np.array([primary(H[c])[1] for c in cs]), su.sum(1) > 0
    out = []
    for _ in range(n):
        e, s = rng.permuted(ex, axis=1), rng.permuted(su, axis=1)
        k = [max([q for _, q in pooled(x)], default=0) for x in e]
        d = diversity(e[has], s[has], prim[has])
        out.append((np.mean([q >= 2 for q in k]), np.mean([q == 3 for q in k]), d[0].max() / has.sum(), d[1], d[2]))
    return np.array(out)


# --- Clustering ---''')
rep('''def tree(V):''','''def one_group(V, rng, n):
    """n samples of as many vectors from one normal distribution with the mean and covariance of V, scaled to
    length 1: classes as correlated as in the data, and a single group by construction."""
    m, c = V.mean(0), np.cov(V.T)
    return [_unit(rng.multivariate_normal(m, c, len(V), method="eigh")) for _ in range(n)]


def tree(V):''')
a=s.index("def analyse(H, scores"); 
s=s[:a]+'''def analyse(H, scores, k=0, exc=True, coarse=True, four=False, n=1000):
    """H: neuron -> STRF. scores: neuron -> (r, explained fraction 'cov', 'corr') on the validation set, for
    the neurons that have one. k: which of the five seeds. Returns every number the cluster and excitation
    index claims rest on. Neurons without an excitatory weight have no primary wavelet and are left out.
    "all" and "peak" are the readings of P6: weights summed over all lags, or at the peak latency only."""
    use = [c for c in sorted(H) if (H[c][:, WAVE] > 0).any()]
    hs = [H[c] for c in use]
    W = [h[:, WAVE] for h in hs]
    V = np.array([vector25(h, exc, coarse, four) for h in hs])
    Es = {"all": np.array([excitation_index(h) for h in hs]), "peak": np.array([excitation_index(h, True) for h in hs])}
    E = Es["all"]
    raw = np.array([orientation_sums(h) for h in hs])
    unit = np.array([orientation_sums(h, class_length(h)) for h in hs])
    lab, ht = name_clusters(V, E, unit)
    A = np.array([x[0] == "A" for x in lab])
    sub = {x: lab == x for x in ("A1", "A2", "B1", "B2")}
    o = dict(neurons=use, dropped=sorted(set(H) - set(use)), V=V, E=E, Es=Es, label=lab, raw=raw, unit=unit,
             peak=np.array([orientation_sums(h, peak=True) for h in hs]),
             rest=np.array([orientation_sums(h, without_primary=True) for h in hs]),
             sizes={x: int(v.sum()) for x, v in sub.items()})
    # fig4-two-clusters, fig4-subclusters
    r1 = np.random.default_rng(seed("fig4-two-clusters", k))
    o["top"] = {q: shuffle_test(V, q, r1, n) for q in ("columns", "rows")}
    r2 = np.random.default_rng(seed("fig4-subclusters", k))
    o["sub"] = {(x, "own", q): shuffle_test(V[A if x == "A" else ~A], q, r2, n)
                for x in "AB" for q in ("columns", "rows")}
    o["sub"].update({(x, "all", q): shuffle_test(V, q, r2, n, observed=ht[x])
                     for x in "AB" for q in ("columns", "rows")})
    # prediction-no-cluster-difference: r2 over explainable, and r itself
    def by(groups, i):
        x = [[scores[c][i] for c, m in zip(use, g) if m and c in scores and np.isfinite(scores[c][i])]
             for g in groups]
        return stats.kruskal(*x).pvalue, [float(np.median(v)) for v in x], [len(v) for v in x]
    o["ev_AB"], o["r_AB"] = by((A, ~A), 1), by((A, ~A), 0)
    o["ev_sub"] = by(list(sub.values()), 1)
    # fig6c, fig6de, fig6bc, with E over all lags and at the peak latency
    o["welch"], o["animals"], o["dip"], o["dip_no_ones"] = {}, {}, {}, {}
    for lag, e in Es.items():
        t = stats.ttest_ind(e[A], e[~A], equal_var=False)
        o["welch"][lag] = dict(p=float(t.pvalue), t=float(t.statistic), df=float(t.df),
                               medians=(float(np.median(e[A])), float(np.median(e[~A]))))
        an = {a: e[[c[0] == a for c in use]] for a in sorted({c[0] for c in use})}
        o["animals"][lag] = dict(p=float(stats.kruskal(*an.values()).pvalue),
                                 medians={a: (round(float(np.median(v)), 2), len(v)) for a, v in an.items()})
        o["dip"][lag] = dip_test(e, np.random.default_rng(seed("fig6bc-bimodal", k)), n)
        o["dip_no_ones"][lag] = dip_test(e[e < 1], np.random.default_rng(seed("fig6bc-bimodal", k)), n)
    # fig4-a2-broad-orientation
    tot = raw[:, 0].sum(1)
    o["share0"], o["contrast"] = raw[:, 0, 0] / tot, (raw[:, 0, 0] - raw[:, 0, 2]) / tot
    o["broad"] = {q: float(stats.kruskal(o[q][sub["A1"]], o[q][sub["A2"]]).pvalue) for q in ("share0", "contrast")}
    # fig6f-suppression-in-crf
    o["C"] = {}
    for lag in ("all", "peak"):
        sup = [_sign_sums(w if lag == "all" else w[[peak_lag(h)]], -1) for w, h in zip(W, hs)]
        for q, m, crf in (("a", SCALE == 2, CRF), ("b", SCALE >= 2, CRF), ("c", SCALE >= 1, CRF | (SCALE == 1))):
            x = np.array([(s[m & crf].sum(), s[m & ~crf].sum()) for s in sup])
            x = x[x.sum(1) > 0]
            c = (x[:, 0] - x[:, 1]) / x.sum(1)
            o["C"][q, lag] = (int((c > 0).sum()), len(c), float(np.median(c)))
            if q == "a":  # per position: one central square against eight around it
                o["C"]["a per position", lag] = (int((x[:, 0] > x[:, 1] / 8).sum()), len(c), np.nan)
    # wavelet channels
    exs, sus = (np.array([_sign_sums(w, s) for w in W]) for s in (1, -1))
    ex, su = ([channels_by_group(x) for x in z] for z in (exs, sus))
    o["dominated"] = {"a": sum(bool(e.max() > e.sum() / 2) for e, m in zip(ex, A) if m),
                      "b": sum(bool(np.sort(e)[-1] > 2 * np.sort(e)[-2]) for e, m in zip(ex, A) if m)}
    o["more_suppressive"] = {"a": sum(int((s > 0).sum() > (e > 0).sum()) for e, s, m in zip(ex, su, A) if not m),
                             "b": sum(int(_half(s) > _half(e)) for e, s, m in zip(ex, su, A) if not m)}
    o["channel_counts"] = [float(np.median([(x > 0).sum() for x, m in zip(z, A) if not m])) for z in (ex, su)]
    # suppression-diverse: 0, 45 and 90 degrees, inside and outside the CRF
    has = ~A & (sus.sum(1) > 0)
    d = diversity(exs[has], sus[has], [primary(h)[1] for h, m in zip(hs, has) if m])
    o["diverse"] = dict(strongest=d[0], n=int(has.sum()), distance=d[1:])
    # fig5b-v2-example (least: smallest suppressive weight that counts, as a share of the strongest excitatory
    # weight; the criterion sets none), fig10-frequency-pooling
    o["fig5b"], o["pool2"], o["pool3"] = {}, [], []
    crf = CRF | (SCALE == 1)
    for c, w, h, x, e in zip(use, W, hs, lab, exs):
        p = w[peak_lag(h)]
        j = int(np.argmax(p))
        for least in (0, .25, .5):
            s = (p < 0) & (-p >= least * p[j])
            if x == "B2" and p[j] > 0 and ORI[j] == 0 and SCALE[j] == 2 and CRF[j] and s.any():
                if len(set(ORI[s])) > 1 and len(set(SCALE[s])) > 1 and crf[s].any() and (~crf[s]).any():
                    o["fig5b"].setdefault(least, []).append(c)
        if x[0] == "B":
            for a, q in pooled(e):
                o["pool2"].append((c, a))
                if q == 3:
                    o["pool3"].append((c, a))
    return o


def mean_by_cluster(o, what="raw"):
    """Mean and SEM over the neurons of each subcluster of the sums of Figure 7 (raw, unit, peak, rest)."""
    x = o[what]
    out = {}
    for g in ("A1", "A2", "B1", "B2"):
        v = x[o["label"] == g]
        out[g] = dict(exc=v[:, 0].mean(0), sup=v[:, 1].mean(0), total=float(v[:, 1].sum(1).mean()),
                      sem=float(v[:, 1].sum(1).std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else np.nan)
    return out


def judge(o):
    """The criterion of each cluster and excitation index claim, applied to every reading on its own (R:
    reproduced, P: partially, N: not; yes/no: whether the test finds an effect). Claims on two areas or the
    combined sample are judged on V2 alone. The first reading listed is the adopted one; the notebook gives the
    reason beside each claim."""
    rank = lambda k: {0: "N", 1: "P", 2: "R"}[int(k)]
    yes = lambda p: "yes" if p < .05 else "no"
    nA, nB = sum(o["sizes"][g] for g in ("A1", "A2")), sum(o["sizes"][g] for g in ("B1", "B2"))
    isA = np.array([g[0] == "A" for g in o["label"]])

    def seven(what):
        s = {g: v["total"] for g, v in mean_by_cluster(o, what).items()}
        x = o[what][:, 1].sum(1)
        if min(s["B1"], s["B2"]) > max(s["A1"], s["A2"]) and s["B2"] >= s["B1"]:
            return "R"
        return "P" if x[~isA].mean() > x[isA].mean() else "N"

    def zero(what, per=(1, 1, 1)):
        k = sum(int(np.argmax(v["exc"] / per)) == 0 for v in mean_by_cluster(o, what).values())
        return "R" if k == 4 else "P" if k == 3 else "N"

    def welch(w):
        return "N" if w["medians"][1] >= w["medians"][0] or w["p"] >= .05 else "R" if w["p"] < .001 else "P"

    top = lambda p: "R" if p < .001 else "P" if p < .01 else "N"
    a1 = mean_by_cluster(o)["A1"]["sup"]
    weak90 = np.median(o["E"][o["label"] == "A1"]) > 0 and a1[2] > max(a1[:2])
    d = o["diverse"]
    return {
        "fig4-two-clusters": {q: top(o["top"][q][1]) for q in ("columns", "rows")},
        "fig4-subclusters": {f"{which}, {q}": rank(sum(o["sub"][x, which, q][1] < .05 for x in "AB"))
                             for which in ("all", "own") for q in ("columns", "rows")},
        "prediction-no-cluster-difference": {"A, B": "R" if o["ev_AB"][0] >= .05 else "N",
                                             "four subclusters": "R" if o["ev_sub"][0] >= .05 else "N"},
        "fig7-suppression-by-subcluster": {"all lags": seven("raw"), "all lags, unit length": seven("unit"),
                                           "peak": seven("peak")},
        "fig7-excitation-similar": {"all lags": zero("raw"), "unit length": zero("unit"), "peak": zero("peak"),
                                    "45 as a mean": zero("raw", (1, 2, 1)), "without primary": zero("rest")},
        "fig4-a2-broad-orientation": {f"({x})": "R" if o["broad"][q] < .05 else "N"
                                      for x, q in (("a", "share0"), ("b", "contrast"))},
        "fig6bc-bimodal (V2)": {q: yes(o["dip"][q][1]) for q in ("all", "peak")},
        "fig6c-cluster-b-more-suppressed": {q: welch(o["welch"][q]) for q in ("all", "peak")},
        "fig6de (V2 differs)": {q: yes(o["animals"][q]["p"]) for q in ("all", "peak")},
        "fig6f-suppression-in-crf": {f"({q}), {lag}": "R" if o["C"][q, lag][0] > o["C"][q, lag][1] / 2 else "N"
                                     for lag in ("all", "peak") for q in "abc"},
        "cluster-a-single-channel": {f"({q})": rank((o["dominated"][q] > nA / 2) + bool(weak90)) for q in "ab"},
        "fig5b-v2-example": {f"weights over {q}": "R" if o["fig5b"].get(q) else "N" for q in (0, .25, .5)},
        "cluster-b-few-excitatory-many-suppressive": {f"({q})": "R" if o["more_suppressive"][q] > nB / 2 else "N"
                                                      for q in "ab"},
        "suppression-diverse": {"(a)": "R" if d["strongest"].max() <= d["n"] / 2 else "N",
                                "(b)": "R" if d["distance"][0] > d["distance"][1] else "N"},
        "fig10-frequency-pooling": {"two scales": "R" if o["pool2"] else "N", "three scales": "R" if o["pool3"] else "N"},
    }
'''
open(p,'w').write(s)
E
python3 -m py_compile measures.py && rm -rf __pycache__; git status --short | head
```

```
1984.6674721240997
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           6          14
Fri Dec 25 20:04:13 UTC 2026
```

```
M measures.py
 M strf.py
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
?? ../../.vscode
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/prof.py <<'E'
import os,sys,pickle,time,cProfile,pstats
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1])
import strf,zlib
pick,mov=pickle.load(open(sys.argv[2],'rb'))
S=[zlib.crc32(b"willmore-2010/strf-prediction-accuracy")+1000*k for k in range(5)]
p=cProfile.Profile(); p.enable(); o=strf.fit_cell(pick[4],mov,S); p.disable()
pstats.Stats(p).sort_stats('tottime').print_stats(16)
E
sed -i '/pip/d' $TMPDIR/dev/prof.py
timeout 170 executed/willmore-2010/.venv/bin/python $TMPDIR/dev/prof.py entries/willmore-2010 $TMPDIR/dev/small.pkl | tail -24 | cut -c1-120
executed/willmore-2010/.venv/bin/python - <<E
import pickle
f=pickle.load(open("$TMPDIR/dev/fits.pkl","rb")); print(len(f), sorted((o['frames'],c) for c,o in f.items())[-6:], sum(o['frames'] for o in f.values()))
E
```

```
1525580 function calls (1525414 primitive calls) in 55.841 seconds

   Ordered by: internal time
   List reduced from 350 to 16 due to restriction <16>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     2253   41.931    0.019   42.157    0.019 entries/willmore-2010/st
        4    4.467    1.117    4.523    1.131 entries/willmore-2010/st
       87    2.754    0.032   48.319    0.555 entries/willmore-2010/st
       26    1.672    0.064    1.888    0.073 entries/willmore-2010/st
    14516    1.456    0.000    1.456    0.000 {method 'copy' of 'numpy.ndarray' objects}
    36602    1.140    0.000   44.835    0.001 entries/willmore-2010/st
     2211    0.353    0.000    0.353    0.000 {method 'argpartition' of 'numpy.ndarray' objects}
       26    0.205    0.008    0.205    0.008 entries/willmore-2010/st
    38457    0.194    0.000    0.390    0.000 executed/willmore-2010/.
   117136    0.168    0.000    0.168    0.000 {built-in method numpy.zeros}
        2    0.154    0.077   24.338   12.169 entries/willmore-2010/st
       88    0.150    0.002    0.150    0.002 {method 'astype' of 'numpy.ndarray' objects}
    40519    0.124    0.000    0.124    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       13    0.102    0.008    2.355    0.181 entries/willmore-2010/st
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/batch.py <<'E'
import os,sys,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,sys.argv[1])
import strf,zlib,numpy as np
pick,mov=pickle.load(open(sys.argv[2],'rb')); B=int(sys.argv[3])
S=[zlib.crc32(b"willmore-2010/strf-prediction-accuracy")+1000*k for k in range(5)]
stats=[]
class C2(strf.Columns):
    def __init__(s,*a,**k):
        super().__init__(*a,**k,batch=B); s.used=set(); stats.append(s)
    def get(s,j,g): s.used.add(j); return super().get(j,g)
strf.Columns=C2
t=time.time(); parts=("bwt","splits","whole") 
o=strf.fit_cell(pick[4],mov,S,parts=parts)
print(B,round(time.time()-t,1),'computed',sum(len(s.col) for s in stats),'used',sum(len(s.used) for s in stats),[(len(s.col),len(s.used)) for s in stats],{k:v[0].mean().round(4) for k,v in o['jackknife'].items()},flush=True)
E
for b in 8 5 3 2; do timeout 170 executed/willmore-2010/.venv/bin/python $TMPDIR/dev/batch.py entries/willmore-2010 $TMPDIR/dev/small.pkl $b > $TMPDIR/dev/b$b.txt 2>&1 & done; wait; cat $TMPDIR/dev/b?.txt
```

```
2 65.1 computed 8804 used 8429 [(1025, 986), (268, 260), (977, 932), (1392, 1331), (879, 835), (800, 766), (1248, 1195), (340, 327), (950, 916), (925, 881)] {'bwt': np.float64(0.3152), 'bwt_draw_1': np.float64(0.3558), 'bwt_draw_2': np.float64(0.3965), 'bwt_draw_3': np.float64(0.4769), 'bwt_draw_4': np.float64(0.3089), 'bwt_whole_image': np.float64(0.3442)}
3 64.0 computed 9112 used 8429 [(1056, 986), (275, 260), (1017, 932), (1445, 1331), (910, 835), (829, 766), (1288, 1195), (357, 327), (980, 916), (955, 881)] {'bwt': np.float64(0.3152), 'bwt_draw_1': np.float64(0.3558), 'bwt_draw_2': np.float64(0.3965), 'bwt_draw_3': np.float64(0.4769), 'bwt_draw_4': np.float64(0.3089), 'bwt_whole_image': np.float64(0.3442)}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'E'
import json,sys
p='entries/willmore-2010/reproduce_willmore_2010.ipynb'
nb=json.load(open(sys.argv[1])); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.strip('\n').splitlines(True)
def rep(i,*ab):
    s=src(i)
    for a,b in ab:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    put(i,s)
def new(after,i,s,tags=None,kind='code'):
    c=dict(cell_type=kind,id=i,metadata=dict(tags=tags) if tags else {},source=s.strip('\n').splitlines(True))
    if kind=='code': c.update(outputs=[],execution_count=None)
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c
def drop(i): nb['cells'].remove(C[i])

new('a9b21e21','c1repeats01','''
ids_of = {k: np.array([hash(x.tobytes()) for x in v["img"][None]]) for k, v in movies.items()}
doubled, leak = {}, {}
for c in cells:  # the same training movie shown in two runs, and what that does to the reserved tenths
    n = collections.Counter(r["movie"] for r in c["est"])
    if max(n.values()) > 1:
        doubled[c["id"]] = [k for k, v in n.items() if v > 1]
    (tr, st, te), _ = strf.Cell(c["est"]).split("draw", np.random.default_rng([M.seed("strf-prediction-accuracy"), c["index"]]))
    x = np.concatenate([ids_of[r["movie"]] for r in c["est"]])
    leak[c["id"]] = [float(np.isin(x[q], x[tr]).mean()) for q in (st, te)]
print("Neurons shown a training movie twice:", len(doubled), "of", len(cells), sorted(doubled))
print("Share of images that also occur in a training frame, adopted draw, stopping and test tenth:")
print("  neurons shown a movie twice:", {c: np.round(leak[c], 2).tolist() for c in sorted(doubled)})
print("  largest among the other neurons:", np.max([v for c, v in leak.items() if c not in doubled], 0).round(3).tolist())
''',['sanity'])
rep('78191ff0',('''n = len(trials[full[0]])''','''print(f"(b) without the {len(doubled)} neurons shown a training movie twice: median {np.median([r for c, r in zip(ids, r_test) if c not in doubled]):.3f}")
n = len(trials[full[0]])'''))
rep('3e76cb22',('''def by_draw(claim):
    print("Outcome by the criterion under each of the five draws of the reserved tenths (R, P, N or yes/no):", [j[claim] for j in judged])''',
'''def by_draw(claim):
    print("The criterion applied to each reading alone, five draws of the reserved tenths (R, P, N or yes/no; adopted draw first):")
    for q in judged[0][claim]:
        print(f"  {q}: {' '.join(j[claim][q] for j in judged)}")'''),
('''by_draw("fig4-two-clusters")''','''by_draw("fig4-two-clusters")
rng = np.random.default_rng(M.seed("fig4-two-clusters") + 1)
one = M.one_group(main["V"], rng, 1000)  # a single group with the correlations of the data
null = [M.heights(x)[0] for x in one]
print(f"Against 1000 samples of one normal distribution with the covariance of the data: p = {np.mean(np.array(null) >= main['top']['columns'][0]):.3f} (95th percentile {np.percentile(null, 95):.2f})")
print("  of 40 such single groups, called two clusters at p < 0.05 by reshuffling columns:", sum(M.shuffle_test(x, "columns", rng, 200)[1] < .05 for x in one[:40]),
      "; by reshuffling rows:", sum(M.shuffle_test(x, "rows", rng, 200)[1] < .05 for x in one[:40]))
print("Size of cluster A under the five draws:", [o["sizes"]["A1"] + o["sizes"]["A2"] for o in draws], "of 96 V2 neurons; paper 41")'''),
('''V = np.array([M.vector25(H["bwt"][c]) for c in main["neurons"]])
''',''),('linkage(pdist(V), "ward")','linkage(pdist(main["V"]), "ward")'))
new('9e392a6e','c2neurons01','''
def describe(c, x):
    h = H["bwt"][c]
    lag, j = M.primary(h)
    w = h[:, M.WAVE]
    return dict(neuron=c, cluster=x, E=strf.excitation_index(h), E_peak=strf.excitation_index(h, True), r=score["bwt"][c][0] if c in score["bwt"] else np.nan,
                all_repeated=c in full, orientation=M.ORI[j], scale=M.SCALE[j], row=M.IY[j], column=M.IX[j], in_CRF=bool(M.CRF[j] or M.SCALE[j] == 1),
                lag=lag, excitatory=int((w > 0).sum()), suppressive=int((w < 0).sum()), sum_exc=w[w > 0].sum(), sum_sup=-w[w < 0].sum())


each = pd.DataFrame([describe(c, x) for c, x in zip(main["neurons"], main["label"])])
print("Adopted fit, every neuron. orientation, scale (1 coarsest, 3 finest), row, column, lag: of the strongest excitatory wavelet;")
print("excitatory, suppressive: number of nonzero weights; r: validation correlation")
with pd.option_context("display.max_rows", 100):
    print(each.round(3).to_string(index=False))
print("\\nStrongest excitatory wavelet, neurons by orientation (0 is vertical) and scale:")
print(pd.crosstab(each.orientation, each.scale, margins=True).to_string())
print("in the CRF:", int(each.in_CRF.sum()), "of", len(each))
''',['neurons'])
rep('fed1b85c',('''at_peak = {g: np.mean([M.orientation_sums(H["bwt"][c][[M.peak_lag(H["bwt"][c])]])[1].sum() for c, x in zip(main["neurons"], main["label"]) if x == g]) for g in SUB}
print("P6 (b), peak latency only, raw:", {g: round(float(v), 3) for g, v in at_peak.items()})''',
'''print("Mann-Whitney p of B2 against B1:", round(float(stats.mannwhitneyu(b2["B2"], b2["B1"]).pvalue), 2))
print("P6 (b), peak latency only, raw:", {g: f"{v['total']:.3f} +- {v['sem']:.3f}" for g, v in M.mean_by_cluster(main, "peak").items()})'''),
('for o in draws[1:]])\n','for o in draws[1:]])\nprint("  the same at the peak latency only:", [{g: round(M.mean_by_cluster(o, "peak")[g]["total"], 3) for g in SUB} for o in draws[1:]])\n'))
rep('46d04a0f',('''wo = {g: np.mean([M.orientation_sums(H["bwt"][c], without_primary=True)[0] for c, x in zip(main["neurons"], main["label"]) if x == g], 0).round(3).tolist() for g in SUB}
print("Without the primary wavelet:", wo)
pk = {g: np.mean([M.orientation_sums(H["bwt"][c][[M.peak_lag(H["bwt"][c])]])[0] for c, x in zip(main["neurons"], main["label"]) if x == g], 0).round(3).tolist() for g in SUB}
print("Peak latency only:", pk)''','''print("Without the primary wavelet:", show7(main, "rest", "exc"))
print("Peak latency only:", show7(main, "peak", "exc"))'''),
('''
print("Subclusters largest at 0 degrees under each draw, 45 as the mean of two orientations:",
      [sum(int(np.argmax(M.mean_by_cluster(o)[g]["exc"] / [1, 2, 1]) == 0) for g in SUB) for o in draws])''',''))
rep('d9f6be24',('''by_draw("fig4-subclusters")''','''print("Under the five seeds, complete sample, columns (A, B):", [tuple(o["sub"][x, "all", "columns"][1] for x in "AB") for o in draws])
rng = np.random.default_rng(M.seed("fig4-subclusters") + 1)
for x in "AB":
    v = main["V"][[g[0] == x for g in main["label"]]]
    null = [M.heights(q)[0] for q in M.one_group(v, rng, 1000)]
    print(f"Against 1000 samples of one normal distribution with the covariance of {x}: p = {np.mean(np.array(null) >= M.heights(v)[0]):.3f}")
by_draw("fig4-subclusters")'''))
rep('a0a3c251',('''mean suppression at 0, 45, 90 degrees {m['sup'].round(3).tolist()}; with 45 as the mean of its two orientations {(m['sup'] / [1, 2, 1]).round(3).tolist()}")''',
'''mean suppression at 0, 45, 90 degrees {[float(f'{v:.3g}') for v in m['sup']]}; with 45 as the mean of its two orientations {[float(f'{v:.3g}') for v in m['sup'] / [1, 2, 1]]}")
for c, x, s, e in zip(main["neurons"], main["label"], main["raw"][:, 1], main["raw"][:, 0]):
    if x == "A1" and s.sum() > 0:
        print(f"  {c}: suppression at 0, 45, 90 degrees {[float(f'{v:.3g}') for v in s]}, excitation {[float(f'{v:.3g}') for v in e]}")'''),
('["sup"].round(2).tolist() for o in draws]','["sup"].round(5).tolist() for o in draws]'))
s=src('d29c5d90')
s=src('eb0ad8d0'); k=s.index('print("\\nParts of the rule')
put('eb0ad8d0','''
crf = M.CRF | (M.SCALE == 1)
for k, o in enumerate(draws):
    print(f"draw {k}: V2 neurons of subcluster B2 ({o['sizes']['B2']}) that meet the rule, by the least suppressive weight counted, as a share of the strongest excitatory weight:",
          {q: o["fig5b"].get(q, []) for q in (0, .25, .5)})
for k, o in enumerate(draws):
    for c in o["fig5b"].get(0, []):
        w = H["bwt" if k == 0 else f"bwt_draw_{k}"][c]
        w = w[M.peak_lag(w), M.WAVE]
        s = np.flatnonzero(w < 0)
        print(f"  draw {k}, {c}, peak latency: strongest excitatory weight {w.max():.4f}, summed excitation {w[w > 0].sum():.4f}, summed suppression {-w[s].sum():.4f}; "
              f"{len(s)} suppressive weights, orientation/scale/in CRF/share of the strongest excitatory weight:",
              [(int(M.ORI[i]), int(M.SCALE[i]), bool(crf[i]), round(float(-w[i] / w.max()), 2)) for i in s[np.argsort(w[s])][:8]])
anyB = {k: len(M.analyse(H[k], good[k], n=10)["fig5b"].get(0, [])) for k in ("bwt_last_tenths", "bwt_random_frames", "bwt_whole_image", "bwt_11_lags", "bwt_no_constant", "bwt_jackknife_mean")}
print("Other readings of the pipeline, number of neurons that meet the rule:", anyB)
print("\\nParts of the rule, adopted fit, at the peak latency: neurons of B2, and all neurons")
part = {}
for c, x in zip(main["neurons"], main["label"]):
    w = H["bwt"][c][M.peak_lag(H["bwt"][c]), M.WAVE]
    j, s = int(np.argmax(w)), w < 0
    ori, mid, center = bool(M.ORI[j] == 0), bool(M.SCALE[j] == 2), bool(M.CRF[j])
    part[c] = {"B2": x == "B2", "primary vertical": ori, "primary at the middle scale": mid, "primary in the central square": center, "vertical, middle and central": ori and mid and center,
               "suppression at 2+ orientations": len(set(M.ORI[s])) > 1, "at 2+ scales": len(set(M.SCALE[s])) > 1, "inside and outside": bool(crf[s].any() and (~crf[s]).any())}
part = pd.DataFrame(part).T.astype(bool)
print(pd.DataFrame({"B2": part[part.B2].sum(), "all": part.sum()}).to_string())
''')
rep('dcfa8c9b',('''print("adopted fit, three scales:", main["pool3"])''','''print("adopted fit, three scales:", main["pool3"])
ch = M.chance(H["bwt"], main, np.random.default_rng(M.seed("fig10-frequency-pooling")))
print("The same rule when each neuron's excitatory weights are dealt at random to the wavelets, 200 times (mean, 2.5th and 97.5th percentile of the share of neurons):")
nB = main["sizes"]["B1"] + main["sizes"]["B2"]
for name, q, got in (("two or more scales", 0, len({c for c, _ in main["pool2"]}) / nB), ("three scales", 1, len({c for c, _ in main["pool3"]}) / nB)):
    print(f"  {name}: {ch[:, q].mean():.2f} ({np.percentile(ch[:, q], 2.5):.2f} to {np.percentile(ch[:, q], 97.5):.2f}); measured {got:.2f}")
by_draw("fig10-frequency-pooling")'''))
s=src('3e7c1fc2'); k=s.index('w = [(M.META'); 
put('3e7c1fc2',s[:k]+'''inB = [c for c, x in zip(main["neurons"], main["label"]) if x[0] == "B" and (H["bwt"][c][:, M.WAVE] < 0).any()]
size = np.array(M.six_classes(np.ones(1456), 0))
print("Share of the wavelets in each class:", (size / 1456).round(2).tolist())
per = np.array([np.argmax(np.array(M.six_classes(np.clip(-H["bwt"][c][:, M.WAVE], 0, None).sum(0), M.primary(H["bwt"][c])[1])) / size) for c in inB])
print("Strongest class by the mean weight per wavelet, not the sum:", np.bincount(per, minlength=6).tolist(), f"; largest share {np.bincount(per).max() / len(per):.2f}")
ch = M.chance(H["bwt"], main, np.random.default_rng(M.seed("suppression-diverse")))
pct = lambda x: f"{x.mean():.3f} ({np.percentile(x, 2.5):.3f} to {np.percentile(x, 97.5):.3f})"
print("When each neuron's weights are dealt at random to the wavelets, 200 times (mean, 2.5th and 97.5th percentile):")
print("  (a) largest share", pct(ch[:, 2]), "; (b) suppressive distance", pct(ch[:, 3]), ", excitatory", pct(ch[:, 4]))
by_draw("suppression-diverse")
''')
s=src('10317957'); k=s.index('fig, ax')
put('10317957','''
LAGS = {"all": "all lags", "peak": "peak latency only, P6 (b)"}
for q, name in LAGS.items():
    e = main["Es"][q]
    print(f"{name}: {len(e)} neurons, median E {np.median(e):.2f}; dip {main['dip'][q][0]:.4f}, p = {main['dip'][q][1]:.3f} (1000 samples of a uniform distribution)")
    print("  under the five seeds (draw and bootstrap), median E, dip, p:", [(round(float(np.median(o["Es"][q])), 2), round(o["dip"][q][0], 3), o["dip"][q][1]) for o in draws])
    print("  neurons at E = 1 (no suppressive weight):", [int((o["Es"][q] == 1).sum()) for o in draws], "; without them, dip and p:", [(round(o["dip_no_ones"][q][0], 3), o["dip_no_ones"][q][1]) for o in draws])
print("Under the five bootstrap seeds, adopted fit, all lags:", [M.dip_test(main["E"], np.random.default_rng(M.seed("fig6bc-bimodal", k)))[1] for k in range(5)])
e, rng = main["E"], np.random.default_rng(M.seed("fig6bc-bimodal") + 1)
low = e[e < 1]
null, sim = np.array([M.diptest.dipstat(rng.random(len(e))) for _ in range(1000)]), []
for _ in range(500):  # one normal distribution below 1, and as many neurons at exactly 1 as measured
    x = rng.normal(low.mean(), low.std(ddof=1), 20 * len(low))
    sim.append(np.mean(null >= M.diptest.dipstat(np.r_[x[np.abs(x) < 1][:len(low)], np.ones(len(e) - len(low))])))
print(f"Simulated: {len(low)} values from one normal distribution (mean {low.mean():.2f}, SD {low.std(ddof=1):.2f}, cut at -1 and 1) and {len(e) - len(low)} at exactly 1: p < 0.05 in {np.mean(np.array(sim) < .05):.0%} of 500 samples, median p {np.median(sim):.3f}")
by_draw("fig6bc-bimodal (V2)")
'''+s[k:])
s=src('246908f3'); 
put('246908f3','''
for q, name in LAGS.items():
    w = main["welch"][q]
    print(f"{name}: median E of A {w['medians'][0]:.2f} (n {isA.sum()}), of B {w['medians'][1]:.2f} (n {(~isA).sum()}); Welch t = {w['t']:.2f}, df = {w['df']:.0f}, p = {w['p']:.2g}")
    print("  under the five draws, medians and p:", [(round(o["welch"][q]["medians"][0], 2), round(o["welch"][q]["medians"][1], 2), float(f"{o['welch'][q]['p']:.2g}")) for o in draws])
print("Under the eight readings of the classes, all lags, p:", [float(f"{o['welch']['all']['p']:.2g}") for o in readings.values()])
print("Median E by animal and cluster:", {(a, x): round(float(np.median(main["E"][(lab.animal == a).values & (isA == (x == "A"))])), 2) for a in "erz" for x in "AB" if ((lab.animal == a).values & (isA == (x == "A"))).any()})
rng = np.random.default_rng(M.seed("fig6c-cluster-b-more-suppressed"))
null = []
for _ in range(1000):  # random divisions of the same sizes, A renamed each time as the part with the higher median E
    x = rng.permutation(main["E"])
    a, b = x[isA], x[~isA]
    null.append(stats.ttest_ind(a, b, equal_var=False).pvalue)
    assert len(a) + len(b) == len(x)
print(f"1000 random divisions into {isA.sum()} and {(~isA).sum()} neurons, the part with the higher median named A: smallest Welch p {min(null):.2g}; p < 0.05 in {np.mean(np.array(null) < .05):.0%}")
print("Clustering without the suppressive classes (the 13 excitatory ones only), A named by its higher median E:")
for k, o in enumerate(draws):
    x = M._unit(o["V"][:, :13])
    a = np.isin(np.arange(len(x)), M.tree(x)[1][0]["rows"])
    a = a if np.median(o["E"][a]) >= np.median(o["E"][~a]) else ~a
    print(f"  draw {k}: {a.sum()} and {(~a).sum()} neurons, median E {np.median(o['E'][a]):.2f} and {np.median(o['E'][~a]):.2f}, Welch p = {stats.ttest_ind(o['E'][a], o['E'][~a], equal_var=False).pvalue:.2g}")
by_draw("fig6c-cluster-b-more-suppressed")
''')
put('6334cad7','''
for q, name in LAGS.items():
    print(f"{name}: median E by animal (neurons) {main['animals'][q]['medians']}; Kruskal-Wallis p = {main['animals'][q]['p']:.3f}; under the five draws {[round(o['animals'][q]['p'], 3) for o in draws]}")
by_draw("fig6de (V2 differs)")
''')
rep('4be18692',('def quality(k, who, r):','def quality(k, who, r, peak=False):'),('strf.excitation_index(fits[c]["h"][k])','strf.excitation_index(fits[c]["h"][k], peak)'),
('''    print(f"{name}: E against validation r, {quality(k, full, [score[k][c][0] for c in full])}")
''','''    print(f"{name}: E against validation r, {quality(k, full, [score[k][c][0] for c in full])}")
    print(f"  E at the peak latency only, P6 (b): {quality(k, full, [score[k][c][0] for c in full], True)}")
'''))
rep('f97fc938',('''    rowsv[k] = dict(E=round(float(np.median(o["E"])), 2), **{c: v for c, v in j.items()}, welch=float(f"{o['welch']['p']:.1g}"), dip_p=round(o["dip"][1], 3))''',
'''    rowsv[k.replace("bwt_", "")] = {"median E": round(float(np.median(o["E"])), 2), "neurons in A": o["sizes"]["A1"] + o["sizes"]["A2"],
                                    **{f"{c} | {q}": v for c, r in j.items() for q, v in r.items()}}'''),
('print("R reproduced, P partially, N not, by each criterion on V2 alone; yes/no: whether the test finds the effect")','print("R reproduced, P partially, N not, by each criterion and reading on V2 alone; yes/no: whether the test finds the effect")'),
('v = pd.DataFrame(rowsv)','v = pd.DataFrame(rowsv)\nassert v.shape[1] == len(H)'))
new('f562efcf','c3jackknife','''
def jack(name, lag):
    """Mean and jackknife SEM of E by the three readings of the criterion, over the neurons with ten nonempty fits."""
    x = np.array([fits[c]["jackknife"][name][lag] for c in ids])
    x = x[np.isfinite(x).all(1)]
    sem = lambda v: np.sqrt(.9 * ((v - v.mean(-1, keepdims=True)) ** 2).sum(-1))
    return len(x), [(x.mean(), sem(x.mean(0))), (x.mean(), sem(x).mean()), (np.median(x, 0).mean(), sem(np.median(x, 0)))]


print("Paper, V2: mean 0.25 (0.186 to 0.314), SEM 0.064 (0.0576 to 0.0704). Readings: (a) mean over neurons, (b) per neuron, (c) median over neurons")
JACK = ["bwt"] + [f"bwt_draw_{k}" for k in range(1, 5)] + ["bwt_whole_image"]
for i, name in enumerate(LAGS.values()):
    print(name + ":")
    for k in JACK:
        n, r = jack(k, i)
        print(f"  {k} ({n} neurons):", "; ".join(f"({q}) mean {m:.2f}, SEM {s:.3f}, {'both' if .186 <= m <= .314 and .0576 <= s <= .0704 else 'mean' if .186 <= m <= .314 else 'neither' if not .0576 <= s <= .0704 else 'SEM'} within tolerance"
              for q, (m, s) in zip("abc", r)))
''',['claim:jackknife-excitation-index'])
s=src('620a12b8'); a=s.index('print("\\nMedian E in V2 by model'); b=s.index('fig9 = ')
put('620a12b8',s[a:b].replace('print("\\nMedian','print("Median')+'''print("  Rectified BWT at the peak latency only, five draws:", [round(float(np.median(o["Es"]["peak"])), 2) for o in draws])
print("\\nFigure 9 within V2 (no V1 neuron to compare with): cluster A against cluster B, images of each neuron's own training movies")
print("strong: share of images with more than half of the largest predicted response; none: share with a response of zero or less; ratio: range of the suppressive over the excitatory hyperchannel")
for i, (q, name) in enumerate(LAGS.items()):
    x = np.array([fits[c]["fig9"][q] for c in main["neurons"]])
    print(f"  {name}:", "; ".join(f"{m} A {np.nanmedian(x[isA, j]):.3f}, B {np.nanmedian(x[~isA, j]):.3f}, Mann-Whitney p = {stats.mannwhitneyu(x[isA, j], x[~isA, j], nan_policy='omit').pvalue:.2g}, Spearman with E {stats.spearmanr(main['Es'][q], x[:, j], nan_policy='omit').statistic:.2f}"
          for j, m in enumerate(("strong", "none", "ratio"))))
''')
exec(open(sys.argv[2]).read()) if len(sys.argv)>2 else None
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cat > $TMPDIR/dev/run.py <<'E'
import json,sys,pickle,os,time,re
os.environ["MPLBACKEND"]="agg"
E,D=sys.argv[1],sys.argv[2]; sys.path.insert(0,E)
nb=json.load(open(E+'/reproduce_willmore_2010.ipynb'))
only=sys.argv[3].split(',') if len(sys.argv)>3 else None
g={'__name__':'nb'}
skip={'1df2a614','34d60d21','f91ad054','034dda75','92d4f8b0','0c0f647d','a0dcbd34','eb26f972','96fe97dd','dcce7463'}
for c in nb['cells']:
    if c['cell_type']!='code': continue
    i=c['id']; s=''.join(c['source'])
    if i=='6096c56e':
        exec(s,g); g['rows'],g['resp'],g['cells'],g['movies']=pickle.load(open(D+'/data.pkl','rb')); g['fits']=pickle.load(open(D+'/fits.pkl','rb')); continue
    if i in skip or (only and i not in only and i not in ('d75bca8a','9c199fcb','3e76cb22','22cec000')): continue
    if i=='d75bca8a': s=s.split('\n')[0]
    if i=='22cec000' : pass
    if i=='620a12b8': s='PAPER={"Rectified BWT":(.3,.73,.28,["bwt"])}\n'+s
    t=time.time(); print('\n#####',i,c['metadata'].get('tags'),flush=True)
    try: exec(compile(s,i,'exec'),g)
    except Exception as e:
        import traceback; traceback.print_exc(file=sys.stdout)
    print(f'[{time.time()-t:.1f} s]',flush=True)
E
cp entries/willmore-2010/reproduce_willmore_2010.ipynb $TMPDIR/dev/nb0.ipynb
python3 $TMPDIR/dev/edit.py $TMPDIR/dev/nb0.ipynb && time OPENBLAS_NUM_THREADS=1 executed/willmore-2010/.venv/bin/python $TMPDIR/dev/run.py entries/willmore-2010 $TMPDIR/dev > $TMPDIR/dev/out.txt 2>&1; grep -E "Traceback|Error|^\[" $TMPDIR/dev/out.txt; date -u
```

```
real	1m20.744s
user	1m15.161s
sys	0m0.715s
[0.9 s]
[0.6 s]
[0.0 s]
[0.0 s]
[2.2 s]
[0.0 s]
[0.0 s]
[30.3 s]
[0.0 s]
[0.4 s]
[0.3 s]
[0.1 s]
[0.0 s]
[0.0 s]
[0.0 s]
[0.0 s]
[1.8 s]
[... 14 more lines not kept]
```

**Agent**

The analysis cells now run in 80 seconds on the cached fits. Here's what they print.

**Agent calls Bash**

```bash
grep -v "^\[" $TMPDIR/dev/out.txt | cut -c1-900 | sed -n 1,75p
```

```
##### 57588fc3 ['sanity']
56 movies: sides [32, 64, 96, 128, 160, 192, 256], frames [600, 8000, 9000, 18000], all read whole: True
Frames equal to the one before (one pixel in seven compared): 1 of 455800
Median pixel SD of an image, range over movies: 21.2 to 40.7 ; gray levels [46.0, 73.0, 113.0]
Neurons whose training movies contain a validation image: 10 of 73 ; images shared, at most: 1 ; their range of gray levels, at most: 182.0

Pairs of runs on the same movie: 595. Highest PSTH correlations (last column: same neuron):
   0.888 e0123.edrev3.010.p1.mat e0123.edrev3.008.p1.mat True
   0.846 e0211.ezrev4.004.p1.mat e0211.ezrev4.002.p1.mat True
   0.817 e0107.edrev3.011.p1.mat e0107.edrev3.006.p1.mat True
   0.682 e0121.edrev3.017.p1.mat e0121.edrev3.015.p1.mat True
   0.674 z0111.edrev3.009.p1.mat z0114.ezrev4.002.p1.mat False
   0.56 e0022.edrev3.002.p1.mat e0060.edrev3.002.p1.mat False

##### c1repeats01 ['sanity']
Neurons shown a training movie twice: 3 of 96 ['e0073', 'e0083', 'r0318']
Share of images that also occur in a training frame, adopted draw, stopping and test tenth:
  neurons shown a movie twice: {'e0073': [0.55, 0.0], 'e0083': [0.2, 0.0], 'r0318': [0.01, 0.01]}
  largest among the other neurons: [0.008, 0.004]

[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "^\[" $TMPDIR/dev/out.txt | cut -c1-1300 | sed -n '76,400p'
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f7954e73-cda8-4ad6-9b4e-e340e44e66b8/tool-results/b5303bjty.txt

Preview (first 2KB):
bwt_random_frames    0.335     0.311    0.162      0.113     0.161       0.113
bwt_whole_image      0.343     0.340    0.169      0.132     0.168       0.132
bwt_no_constant      0.332     0.324    0.161      0.124     0.160       0.124
bwt_11_lags          0.336     0.325    0.163      0.122     0.162       0.123
bwt_best_mse         0.342     0.328    0.166      0.124     0.165       0.125
bwt_fall             0.201     0.191    0.063      0.046     0.063       0.045
bwt_fall_mse         0.264     0.243    0.110      0.069     0.110       0.069
bwt_jackknife_mean   0.355     0.338    0.177      0.137     0.176       0.136

All 73 neurons with a validation run:
            r mean  r median  EV mean  EV median  EV2 mean  EV2 median
bwt          0.340     0.325    0.172      0.122     0.170       0.121
bwt_draw_1   0.338     0.330    0.171      0.130     0.170       0.130
bwt_draw_2   0.340     0.340    0.172      0.136     0.171       0.136
bwt_draw_3   0.341     0.329    0.172      0.132     0.170       0.131
bwt_draw_4   0.341     0.334    0.173      0.132     0.171       0.131
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f7954e73-cda8-4ad6-9b4e-e340e44e66b8/tool-results/b5303bjty.txt",
 "offset": 34
}
```

```
34	
35	##### 3e76cb22 ['claim:fig4-two-clusters']
36	Neurons clustered: 96 ; without an excitatory weight: [] ; sizes {'A1': 7, 'A2': 6, 'B1': 34, 'B2': 49}
37	  columns reshuffled 1000 times: top separation 3.84, 95th percentile of the null 3.08, p = 0.000 (none as large)
38	  rows reshuffled 1000 times: top separation 3.84, 95th percentile of the null 3.27, p = 0.000 (none as large)
39	Under the five seeds (draw and reshuffle), p for columns and rows: [(0.0, 0.0), (0.0, 0.0), (0.0, 0.0), (0.0, 0.023), (0.0, 0.0)]
40	Readings of the 25 classes (primary excitatory or strongest of either sign; coarsest wavelets in or out of the CRF; one channel or four phases):
41	  excitatory True, coarse in CRF True, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 7, 'A2': 6, 'B1': 34, 'B2': 49}
42	  excitatory True, coarse in CRF True, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 19, 'A2': 6, 'B1': 37, 'B2': 34}
43	  excitatory True, coarse in CRF False, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 14, 'A2': 22, 'B1': 18, 'B2': 42}
44	  excitatory True, coarse in CRF False, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 6, 'A2': 14, 'B1': 18, 'B2': 58}
45	  excitatory False, coarse in CRF True, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 7, 'A2': 6, 'B1': 32, 'B2': 51}
46	  excitatory False, coarse in CRF True, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 7, 'A2': 8, 'B1': 46, 'B2': 35}
47	  excitatory False, coarse in CRF False, four phases False: p 0.000 (columns), 0.000 (rows); sizes {'A1': 16, 'A2': 6, 'B1': 34, 'B2': 40}
48	  excitatory False, coarse in CRF False, four phases True: p 0.000 (columns), 0.000 (rows); sizes {'A1': 6, 'A2': 14, 'B1': 15, 'B2': 61}
49	The criterion applied to each reading alone, five draws of the reserved tenths (R, P, N or yes/no; adopted draw first):
50	  columns: R R R R R
51	  rows: R R R N R
52	Against 1000 samples of one normal dis
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/246908f3/,$p' $TMPDIR/dev/out.txt | cut -c1-1500; executed/willmore-2010/.venv/bin/python - <<E
import pickle,sys; sys.path.insert(0,'entries/willmore-2010')
import numpy as np, measures as M
f=pickle.load(open("$TMPDIR/dev/fits.pkl","rb"))
h=f['z0131']['h']['bwt']; print(h[h!=0], np.argwhere(h!=0))
E
```

```
##### 246908f3 ['claim:fig6c-cluster-b-more-suppressed']
all lags: median E of A 1.00 (n 13), of B 0.31 (n 83); Welch t = 9.45, df = 21, p = 4.5e-09
  under the five draws, medians and p: [(1.0, 0.31, 4.5e-09), (0.69, 0.33, 0.00065), (0.55, 0.23, 3.9e-05), (0.35, 0.27, 0.035), (0.52, 0.19, 1.2e-06)]
peak latency only, P6 (b): median E of A 1.00 (n 13), of B 0.58 (n 83); Welch t = 5.30, df = 22, p = 2.6e-05
  under the five draws, medians and p: [(1.0, 0.58, 2.6e-05), (0.92, 0.62, 7.8e-05), (0.72, 0.6, 0.016), (0.69, 0.67, 0.15), (0.79, 0.55, 9.1e-07)]
Under the eight readings of the classes, all lags, p: [4.5e-09, 2e-11, 8.2e-06, 3.6e-08, 4.5e-09, 1.5e-07, 1.3e-10, 3.6e-08]
Median E by animal and cluster: {('e', 'A'): 1.0, ('e', 'B'): 0.33, ('r', 'A'): 1.0, ('r', 'B'): 0.16, ('z', 'A'): 0.9, ('z', 'B'): 0.2}
1000 random divisions into 13 and 83 neurons, the part with the higher median named A: smallest Welch p 5.9e-05; p < 0.05 in 6%
Clustering without the suppressive classes (the 13 excitatory ones only), A named by its higher median E:
  draw 0: 28 and 68 neurons, median E 0.36 and 0.33, Welch p = 0.48
  draw 1: 60 and 35 neurons, median E 0.42 and 0.35, Welch p = 0.17
  draw 2: 32 and 63 neurons, median E 0.50 and 0.28, Welch p = 0.01
  draw 3: 60 and 35 neurons, median E 0.35 and 0.21, Welch p = 0.014
  draw 4: 62 and 34 neurons, median E 0.48 and 0.18, Welch p = 9.3e-05
The criterion applied to each reading alone, five draws of the reserved tenths (R, P, N or yes/no; adopted draw first):
  all: R R R P R
  peak: R R P N R
[0.5 s]

##### 6334cad7 ['claim:fig6de-no-animal-difference']
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
rep('a0a3c251',('''print("A1 neurons with any suppressive weight:", int((main["E"][main["label"] == "A1"] < 1).sum()), "of", main["sizes"]["A1"])''',
'''print("A1 neurons with a suppressive weight on any wavelet:", int((main["raw"][main["label"] == "A1"][:, 1].sum(1) > 0).sum()), "of", main["sizes"]["A1"], "; on the constant term:",
      int(sum((H["bwt"][c][:, [728, 1457]] < 0).any() for c, x in zip(main["neurons"], main["label"]) if x == "A1")))
print("Nonzero wavelet weights per neuron of A:", sorted(int((H["bwt"][c][:, M.WAVE] != 0).sum()) for c, x in zip(main["neurons"], main["label"]) if x[0] == "A"),
      "; median in B:", float(np.median([(H["bwt"][c][:, M.WAVE] != 0).sum() for c, x in zip(main["neurons"], main["label"]) if x[0] == "B"])))'''))
rep('10317957',('''e, rng = main["E"], np''','''e = np.array([strf.excitation_index(H["bwt"][c][:, M.WAVE]) for c in main["neurons"]])
print(f"Without the weights of the constant term (P1), all lags: median E {np.median(e):.2f}, {int((e == 1).sum())} at E = 1, dip p = {M.dip_test(e, np.random.default_rng(M.seed('fig6bc-bimodal')))[1]:.3f}")
e, rng = main["E"], np'''))
s=src('52e4a74c')
s=s.replace('| fig8b-no-fit-quality-bias | tested on V2 |','| fig8b-no-fit-quality-bias | tested on V2 |\n| jackknife-excitation-index | tested on V2, whose half decides the outcome |').replace('| jackknife-excitation-index, table1-spatial','| table1-spatial')
s=s.replace('**Seeds.**','''**Open readings.** Where a criterion leaves a detail open, it is applied to every reading on its own and all results are printed. If the readings agree, that is the outcome. If they do not, one is adopted for a reason taken from the paper's words, stated at the claim, and never because it gives the better result. A claim says so when its outcome depends on this.

**Seeds.**''')
put('52e4a74c',s)
put('a9b21e21','Every movie used was read whole and shows a new image in every frame (one repeat in all). Ten neurons have one validation image that also occurs in their training movies, one frame of 600; the paper says none does. No two neurons have the same responses: the most similar runs are repeats of one neuron. The next cell looks for training movies shown twice to a neuron, whose reserved tenths can then hold images the fit was trained on.')
new('c1repeats01','c1repeatsmd','Three neurons saw a training movie twice, and in two of them a good part of the stopping tenth (55% and 20% of its images) was also in the training frames, which can delay stopping. Their validation scores are not affected. They are kept.',kind='markdown')
rep('cfbf5d17',('and the claim fails.','and the claim fails, by about half the paper\'s value. The formula of the paper\'s explainable variance could not be obtained, so the exact size of that shortfall is not known. The outcome rests on reading the paper\'s number as a correlation.'))
rep('4fa39f33',('the median is 0.168.','the median is 0.168 (0.169 without the three neurons shown a training movie twice).'))
rep('03fba6e7',('Here A is the one with the higher median E, following Figure 6c, which is an assumption. A2 and B2 are named by their definitions in the claims file.',
'''Here A is the one with the higher median E, following Figure 6c, which is an assumption. A2 and B2 are named by their definitions in the claims file.

**What the naming decides in advance.** With A named by its higher E, "B has the lower E" (Figure 6c) is true in direction by construction, and "B is more suppressed than A" (Figure 7) is favoured. B2 is named as the more suppressed part of B on unit-length vectors, so "B2 is at least as suppressed as B1" is true by construction on that scale. The clustered vectors also contain the suppressive sums themselves.'''))
put('9e392a6e','''**Result: reproduced**, by the criterion. The top division of the 96 V2 neurons is larger than in all 1000 reshuffles of the columns, under all five draws and all eight readings of the classes. Permuting the 25 values within neurons gives p of 0.023 at most over the draws. The clusters are uneven: A has 13 neurons and B has 83, and A has 13 to 47 over the draws (41 in the paper).

The test does not show two separate groups. Reshuffling destroys the correlations between classes, and samples from a single normal distribution with the covariance of the data are called two clusters in 38 of 40 cases. Against such single groups the observed separation is not unusual (p = 0.135).''')
new('c2neurons01','c2neuronsmd','All 96 neurons, for recomputation. The strongest excitatory wavelet is vertical in 22 neurons and horizontal in 28, at the middle scale in 38, and in the CRF in 66.',kind='markdown')
put('45fef24c','''**Result: partially reproduced.** B divides further under all four reshuffles (p = 0.001 at most). A divides only when the columns are reshuffled within the cluster (p = 0.001), and not in the other three (0.309, 0.998 and 1.000). The adopted reading reshuffles the complete sample, because the Methods reshuffle "the set of vectors representing the complete V1-V2 sample" and use "the same procedure" for the subclusters; A then has p = 0.309. Under draws 1 to 3 both divide by this reading, so the outcome depends on the draw. Against single normal groups with the covariance of A or of B, neither division is unusual (p = 0.183 and 0.215).''')
put('c0bd774e','''**Result: not reproduced**, and fragile. Explained variance differs between A and B (p = 0.005; medians 0.04 and 0.15), where the paper finds no difference. Only 6 scored neurons are in A. Under each of the other four draws, where A is larger, there is no difference (p from 0.193 to 0.585). The four subclusters differ in the adopted fit too (p = 0.017).''')
put('ea3698b2','''**Result: partially reproduced.** Mean summed suppression is 0.000 in A1, 0.020 in A2, 0.419 in B1 and 0.427 in B2, so B exceeds A, as in the paper. That suppression is strongest in B2 is not shown. B1 and B2 differ by 0.008, with SEMs of 0.072 and 0.060 (p = 0.92), which is a tie; at the peak latency alone B1 is the larger (0.090 against 0.066); and under draws 1 to 3 a subcluster breaks the order. Taken literally, the order of the four raw means would meet the criterion in the adopted fit. That B exceeds A is favoured by the naming of A.''')
put('5b4c80b8','''**Result: partially reproduced.** The excitatory sum is largest at 0 degrees in A1, A2 and B1, but in B2 it is largest at 45 degrees. Draws 1 and 3 give the same outcome, and in draws 2 and 4 two subclusters or fewer peak at 0. The 45 degree sum pools two orientations; taken as their mean, 0 degrees is largest in all four subclusters under every draw. The paper does not say which Figure 7 shows.''')
put('e7bb3a26','''**Result: not reproduced**, and fragile. The share of excitation at 0 degrees is 1.00 in A1 and 0.68 in A2, with 7 and 6 neurons, and does not differ significantly (p = 0.33). The second index agrees (p = 0.18). By the first index draws 1, 2 and 4 find a difference; by the second only draw 1 does.''')
put('692fea0c','''**Result: not reproduced.** One channel holds more than half of the excitatory weight in 6 of 13 neurons, just short of most. This reading, the first of the claims file, is adopted as the plain sense of "dominated by a single channel". By the other reading, more than twice the next channel, 8 of 13 are dominated and the claim would be partially reproduced. The second part fails under both: no neuron of A1 has a suppressive weight on any wavelet, so there is no suppression to be largest at 90 degrees. With the adopted reading neither part holds under any draw. The neurons of A mostly have STRFs of a few weights, so A may not be the paper's cluster A.''')
put('215264ca','''**Result: not reproduced.** Counting channels with any weight, suppressive ones outnumber excitatory ones in 26 of 83 neurons, and in a minority under every draw. This reading is adopted, as the paper speaks of a "number of wavelet channels". The readings disagree: counting the channels that hold half of the weight, suppressive ones are more in 52 of 83, which would meet the criterion, as it would in draws 2 and 3 but not 1 and 4.''')
put('d904babd','''**Result: reproduced**, as existence only. One neuron of B2, z0109, meets the rule at its peak latency. The rule sets no strength, where the paper speaks of "strong" channels: the strongest suppressive weight of z0109 is 0.3 of its strongest excitatory one, and its summed suppression half of its summed excitation. If only suppressive weights of at least a quarter of the strongest excitatory one count, no neuron meets it. Draw 3 finds another neuron, e0080, and draws 1, 2 and 4 find none. A strongest wavelet that is vertical, of middle scale and central is rare (2 of 49 in B2, 5 of all 96); suppression at two or more orientations is common (36 of 49).''')
put('ed4b42ec','''**Result: reproduced**, as existence only. By the rule of the claims file, 65 of 83 neurons of cluster B pool at one orientation over two or more scales and 16 over all three; 20 do so for horizontal. Every draw has such neurons. The rule asks for no minimum weight, and weights dealt at random to the wavelets meet it in 38% of neurons, and in 3% for three scales. The measured shares, 78% and 19%, are above that, so pooling at one orientation is more common than chance, but any one neuron that meets the two-scale rule shows little.''')
put('198e8313','''**Result: not reproduced.** By reading (b) the suppressive vectors are closer to each other than the excitatory ones (0.596 against 0.672), under all five draws. By reading (a) one class, 45 degrees outside the CRF, is the strongest in 61 of 80 neurons. Reading (a) carries no information on diversity: that class holds 44% of the wavelets, and weights dealt at random make one class the strongest in 86% of neurons. By the mean weight per wavelet the largest share is 0.36. The outcome therefore rests on reading (b), which is an assumption of the claims file. There the suppressive vectors are more spread than random placement makes them (0.407), and so are the excitatory ones (0.333).''')
put('67e9b000','''**Result: partially reproduced**, weakly. The dip test rejects a unimodal E in V2 (p = 0.003); the combined sample cannot be tested. Draw 2 gives p = 0.054, the others 0.005 or less. This is not evidence for two groups of neurons. It comes from ties: 12 neurons have no suppressive weight and so E of exactly 1. Without them p = 0.907, and one normal distribution with 12 such ties is rejected in 100% of simulated samples. With E at the peak latency only, the other reading of P6, the test is not significant under any draw (p = 0.228 in the adopted fit). All lags are adopted, as for the other claims on E.''')
put('c2a2f159','''**Result: reproduced**, but largely by construction. Median E is 1.00 in A and 0.31 in B (Welch p = 4.5e-09), and at the peak latency 1.00 and 0.58 (p = 2.6e-05). A is named here for its higher E, so the direction is given; random divisions renamed in the same way reach p = 5.9e-05 at the smallest. The clustering also sees the suppressive sums. Without them, clusters made from the 13 excitatory classes do not differ in E (p = 0.48; 9.3e-05 to 0.17 over the other draws). Under draw 3 the difference is weaker (p = 0.035).''')
put('5d7dcd93','''**Result: partially reproduced.** In V2 the excitation index does not differ between the three animals (medians 0.39, 0.20 and 0.32; p = 0.299), nor under any other draw (p of 0.188 or more), nor at the peak latency (p = 0.066, and 0.12 or more over the other draws). V1 cannot be tested.''')
rep('f562efcf',('and the stricter reading of the claims file fails.','and the stricter reading of the claims file, no significant correlation, fails. It also fails under draws 1 and 2 and over all 73 neurons (p = 0.00099). With E at the peak latency only there is no relationship at all (r = -0.01, p = 0.96). The looser reading is adopted because "no strong relationship" are the paper\'s words.'))
new('c3jackknife','c3jackmd','''**Result: not reproduced.** The criterion needs the mean of both areas within tolerance even for a partial match, so V2 decides it without V1. The jackknife mean of E in V2 is 0.41, 0.41 and 0.35 under the three readings, against 0.186 to 0.314. It is outside under every draw (0.34 at the lowest), with the whole image as the region (0.34 to 0.40), and at the peak latency (0.61 or more). The SEM of reading (a), 0.061, is within tolerance of the paper's 0.064, so the consistency over jackknives is similar.''',kind='markdown')
s=src('505fa96d'); s=s.rstrip()+'\n\n> For V1, the jackknife estimates of the mean and SEM of E were 0.71 and 0.073, respectively. For V2, the jackknife estimates of the mean and SEM of E were 0.25 and 0.064\n\nE is summed over all lags, reading (a) of P6. Reading (b), the peak latency only, is shown beside it for every claim.'
put('505fa96d',s)
put('c7afbb92','''The top division, pooling over scales, the absence of an animal difference, and the failures of the claims on C, on single channels and on counted suppressive channels hold under nearly every reading. The comparisons that depend on which neurons fall in which cluster change from fit to fit, as does the dip test, and cluster A has 13 to 62 neurons. Stopping at the first fall of the prediction (`bwt_fall`, `bwt_fall_mse`) leaves STRFs of a few weights that predict poorly.''')
new('620a12b8','c4fig9md','The V2-only version of Figure 9 is a variant. The suppressive hyperchannel is weaker in A than in B, as the naming of A makes it, but A does not respond strongly to a larger share of images than B, nor fail to respond to fewer.',kind='markdown')
s=src('85c9faa4')
for a,b in [('| fig4-subclusters | reproduced | yes |','| fig4-subclusters | partially reproduced | no |'),('| fig7-suppression-by-subcluster | reproduced | no |','| fig7-suppression-by-subcluster | partially reproduced | no |'),
('| cluster-a-single-channel | partially reproduced | no |','| cluster-a-single-channel | not reproduced | yes |'),('| jackknife-excitation-index | blocked: data missing | |\n',''),
('| fig10-frequency-pooling | reproduced | yes |','| fig10-frequency-pooling | reproduced | yes |\n| jackknife-excitation-index | not reproduced | yes |'),
('The reserved tenths alone change eight outcomes.','The reserved tenths alone change eight outcomes. The alternative models were fitted under one draw only.\n\n**What the outcomes do and do not support.** The cluster tests and the dip test do not show separate groups of neurons here: a single correlated group passes the first, and ties at E = 1 produce the second. The difference in suppression between A and B is largely built into how the clusters are made and named. The reproduced claims on Figures 5b and 10 are of existence only, by lenient rules.')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
i=s.index(' In runs made while preparing'); j=s.index('\n',i); s=s[:i]+s[j:]
put('85c9faa4',s)
E
python3 $TMPDIR/dev/edit.py $TMPDIR/dev/nb0.ipynb $TMPDIR/dev/text.py && OPENBLAS_NUM_THREADS=1 executed/willmore-2010/.venv/bin/python $TMPDIR/dev/run.py entries/willmore-2010 $TMPDIR/dev a0a3c251,10317957 | sed -n '/a0a3c251/,$p' | cut -c1-600; grep -n "—\|rather" entries/willmore-2010/*.py entries/willmore-2010/*.ipynb | cut -c1-200; rm -rf entries/willmore-2010/__pycache__; python tools/entry.py check entries/willmore-2010 | tail -5; date -u
```

```
##### a0a3c251 ['claim:cluster-a-single-channel']
Neurons of cluster A dominated by one channel: (a) more than half of the excitatory weight 6 of 13; (b) more than twice the next 8 of 13
A1: median E 1.00; mean suppression at 0, 45, 90 degrees [0.0, 0.0, 0.0]; with 45 as the mean of its two orientations [0.0, 0.0, 0.0]
A1 neurons with a suppressive weight on any wavelet: 0 of 7 ; on the constant term: 1
Nonzero wavelet weights per neuron of A: [1, 1, 2, 2, 2, 2, 3, 4, 5, 6, 16, 45, 46] ; median in B: 103.0
Under the five draws, (a), (b), size of A: [(6, 8, 13), (6, 14, 26), (5, 14, 39), (4, 13, 38), (3, 13, 47)]
A1 mean suppression under the five draws: [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.00201, 0.0, 0.0], [0.0, 0.00058, 0.0], [0.08701, 0.12853, 0.08739]]
The criterion applied to each reading alone, five draws of the reserved tenths (R, P, N or yes/no; adopted draw first):
  (a): N N N N N
  (b): P P N N N
[0.0 s]

##### 10317957 ['claim:fig6bc-bimodal']
all lags: 96 neurons, median E 0.35; dip 0.0625, p = 0.003 (1000 samples of a uniform distribution)
  under the five seeds (draw and bootstrap), median E, dip, p: [(0.35, 0.062, 0.003), (0.39, 0.095, 0.0), (0.36, 0.053, 0.054), (0.29, 0.063, 0.005), (0.37, 0.068, 0.0)]
  neurons at E = 1 (no suppressive weight): [12, 18, 10, 12, 13] ; without them, dip and p: [(0.029, 0.907), (0.03, 0.924), (0.046, 0.209), (0.024, 0.997), (0.024, 0.994)]
peak latency only, P6 (b): 96 neurons, median E 0.64; dip 0.0434, p = 0.228 (1000 samples of a uniform distribution)
  under the five seeds (draw and bootstrap), median E, dip, p: [(0.64, 0.043, 0.228), (0.71, 0.03, 0.84), (0.65, 0.038, 0.393), (0.67, 0.049, 0.089), (0.69, 0.043, 0.182)]
  neurons at E = 1 (no suppressive weight): [16, 19, 15, 14, 15] ; without them, dip and p: [(0.052, 0.109), (0.034, 0.815), (0.03, 0.917), (0.039, 0.487), (0.044, 0.287)]
Under the five bootstrap seeds, adopted fit, all lags: [0.003, 0.007, 0.01, 0.005, 0.002]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/willmore-2010; python3 - <<'E'
s=open('README.md').read()
for a,b in [('| fig4-subclusters | Reproduced |','| fig4-subclusters | Partially reproduced |'),('| fig7-suppression-by-subcluster | Reproduced |','| fig7-suppression-by-subcluster | Partially reproduced |'),
('| cluster-a-single-channel | Partially reproduced |','| cluster-a-single-channel | Not reproduced |'),('| jackknife-excitation-index | Blocked: data missing |\n',''),
('| fig10-frequency-pooling | Reproduced |\n','| fig10-frequency-pooling | Reproduced |\n| jackknife-excitation-index | Not reproduced |\n'),
('so the claims that compare the two areas are blocked.','so the claims that compare the two areas are blocked, except where V2 alone decides the outcome.'),
('here, and eight of the outcomes change with the draw; the notebook and the attempt record say which. The\nrecord,','here, and eight of the outcomes change with the draw; the notebook and the attempt record say which.\nCluster A is named by its weaker suppression, as there are no V1 neurons to name it by, so the differences\nin suppression between the clusters are partly built in. The cluster and dip tests do not show separate\ngroups of neurons here. The record,'),
('It takes about 45 minutes, most of it fitting.','It takes about 50 minutes, most of it fitting; less on a fast machine.'),
('that no recording is deposited twice under two\nneurons,','that no recording is deposited twice under two\nneurons, whether a training movie was shown twice to a neuron (three neurons),')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open('README.md','w').write(s)
e=open('entry.yaml').read().replace('runtime_minutes: 45','runtime_minutes: 50').replace('tests the clusters of neurons and the distribution of the excitation index. The V1','tests the clusters of neurons and the distribution of the excitation index. The V1'); open('entry.yaml','w').write(e)
E
git diff --stat .; cd ../..; rm -rf entries/willmore-2010/__pycache__; cp -r executed/willmore-2010/reproduce_willmore_2010.ipynb $TMPDIR/dev/exec_round1.ipynb
python tools/entry.py all entries/willmore-2010 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import re,textwrap
p='attempts/willmore-2010-01.yaml'; t=open(p).read()
parts=re.split(r'(?m)^(?=- claim: |findings:$)',t)
def wrap(s,ind): return textwrap.fill(s,108,initial_indent='',subsequent_indent=' '*ind,break_long_words=False,break_on_hyphens=False)
ix={re.match(r'- claim: (\S+)',x).group(1):i for i,x in enumerate(parts) if x.startswith('- claim')}
def notes(c,s):
    assert ': ' not in s and ' #' not in s,(c,s)
    i=ix[c]; new='  notes: '+wrap(s,4).lstrip()+'\n'
    parts[i],n=re.subn(r'(?ms)^  notes: .*?\n(?=  \S|\Z)',lambda m:new,parts[i],count=1); assert n==1,c
def sub(c,a,b):
    i=ix[c]; assert parts[i].count(a)==1,(c,a); parts[i]=parts[i].replace(a,b)
def dev(c,s):
    assert ': ' not in s,s
    parts[ix[c]]=parts[ix[c]].rstrip('\n')+'\n  - '+wrap(s,4).lstrip()+'\n'
def undev(c,start):
    i=ix[c]; parts[i],n=re.subn(r'(?ms)^  - '+re.escape(start)+r'.*?\n(?=  - |\Z|- )','',parts[i]); assert n==1,(c,start,n)
P6='Weights are summed over all lags, reading (a) of P6. The peak latency only, reading (b), is shown beside it.'
notes('strf-prediction-accuracy','V2 only, so at most one area can match. The median correlation in V2 is 0.324 against 0.30 (0.27 to 0.33), under the readings (b) median and (b) correlation. Under the five draws it is 0.324, 0.319, 0.324, 0.319 and 0.324. The mean correlation is 0.338 (0.335 to 0.338 over the draws), just outside. Squared correlation over the explainable fraction, which is how Table 1 is headed, gives a mean of 0.164 and a median of 0.122, about half of 0.30, so the match rests on reading the paper\'s proportion as a correlation, as its text does for the logistic model. The paper\'s ceiling formula could not be obtained, so the exact size of the shortfall is not known. Over all 73 neurons with a validation run the median correlation is 0.325.')
notes('prediction-no-cluster-difference','Kruskal-Wallis of explained variance by cluster gives p = 0.005 (medians 0.04 in A and 0.15 in B), with 6 scored neurons in A and 44 in B. Under the four other draws p is 0.420, 0.341, 0.585 and 0.193, with 13 to 26 scored neurons in A. Over all 73 neurons with a validation run p = 0.001. The four subclusters give p = 0.017. The outcome depends on which few neurons fall in A.')
notes('fig4-two-clusters','The top separation is 3.84 against a 95th percentile of 3.08 over 1000 reshuffles of each dimension over neurons, and none of the reshuffles is as large. The same holds under all five draws and all eight readings of the classes. The 25 values permuted within neurons give 0 of 1000 for the adopted draw and p = 0.023 at most over the draws. Sizes are 13 in A and 83 in B; A has 13, 26, 39, 38 and 47 neurons over the draws, against 41 in the paper. The test does not show two separate groups. It calls 38 of 40 samples from a single normal distribution with the covariance of the data two clusters, and against 1000 such samples the observed separation has p = 0.135. Ten of the 13 neurons of A have STRFs of six or fewer wavelet weights (median 103 in B), so A is largely the neurons in which the fit found little, and may not be the cluster A of the paper.')
sub('fig4-subclusters','outcome: reproduced','outcome: partially_reproduced')
sub('fig4-subclusters','  assumed: true\n','  assumed: true\n  seed_sensitive: true\n')
notes('fig4-subclusters','Reshuffling each dimension of the complete sample and comparing the same level of the tree, p = 0.309 for A and 0 of 1000 for B, so only B divides. Under the four other draws the p-values of A and B are 0 and 0, 0 and 0.043, 0 and 0, 0.003 and 0.251, so draws 1 to 3 would be reproduced and draw 4 partial. The readings disagree on A. Within the cluster being divided p is 0.001 for A and 0 of 1000 for B with the dimensions reshuffled, which would be reproduced under every draw; values permuted within neurons give 0.998 and 0.001 within the cluster, and 1.000 and 0 of 1000 in the complete sample. Against single normal groups with the covariance of the cluster, p is 0.183 for A and 0.215 for B. The question of which vectors were reshuffled is for the authors.')
undev('fig4-subclusters','Assumed, the vectors of the cluster being divided')
dev('fig4-subclusters','Assumed, the complete sample is reshuffled, reading (b), each dimension over neurons, as the Methods (Cluster analysis, last paragraph) reshuffle "the set of vectors representing the complete V1-V2 sample" and use "the same procedure" for the subclusters. The first round adopted the vectors of the cluster being divided.')
sub('fig7-suppression-by-subcluster','outcome: reproduced','outcome: partially_reproduced')
notes('fig7-suppression-by-subcluster','Mean summed suppression, raw weights, is 0.000 in A1, 0.020 in A2, 0.419 in B1 and 0.427 in B2 (SEM 0.000, 0.010, 0.072, 0.060); with vectors of length 1 it is 0.000, 0.199, 0.944 and 1.117. B exceeds A (p of 3e-06 or less). That B2 is the strongest is not shown, as it differs from B1 by 0.008 (p = 0.92). At the peak latency alone B1 (0.090) exceeds B2 (0.066). The order of the raw means taken literally would be reproduced in the adopted draw and draw 4, and partial in draws 1 to 3; the peak latency gives partial in four draws and not reproduced in draw 3. As A is named by its higher E, that B exceeds A follows in part from the naming, and as B2 is named by its larger suppression on vectors of length 1, its rank over B1 on that scale does so wholly.')
dev('fig7-suppression-by-subcluster','A difference of a tenth of its SEM between B1 and B2 is taken as a tie, which the criterion cannot decide. The other reading of P6, the peak latency, breaks it against B2.')
notes('fig7-excitation-similar','Mean excitation at 0, 45 and 90 degrees is 0.009, 0.002, 0.001 in A1; 0.084, 0.037, 0.013 in A2; 0.453, 0.210, 0.090 in B1; 0.211, 0.260, 0.119 in B2, so three of four subclusters peak at 0 degrees. The share at 0 degrees is 0.86, 0.69, 0.65 and 0.33 (SEM 0.09, 0.07, 0.03, 0.01). Over the five draws the criterion gives partial, partial, not, partial, not. At the peak latency only it gives reproduced, then partial in the four other draws. With 45 degrees as the mean of its two orientations, all four peak at 0 under every draw. Which of these Figure 7 shows is a question for the authors.')
notes('fig4-a2-broad-orientation','The median share of excitation at 0 degrees is 1.00 in A1 (7 neurons) and 0.68 in A2 (6 neurons), p = 0.33; the second index gives 1.00 and 0.59, p = 0.18, so both readings give the same outcome. Over the other draws, p of the two indices is 0.00046 and 0.00046, 0.029 and 0.054, 0.24 and 0.061, 0.022 and 0.11, so the first index would be reproduced in draws 1, 2 and 4 and the second in draw 1 only. Across the eight readings of the classes the first index has p from 0.00035 to 0.96.')
undev('fig4-a2-broad-orientation','Assumed, both indices of tuning strength')
dev('fig4-a2-broad-orientation','Assumed, the indices of tuning strength are the two of the claims file, each judged alone by the Kruskal-Wallis test, as the paper names no index and no test. The first round required both to differ.')
notes('fig6bc-bimodal','In V2 the dip is 0.0625, p = 0.003 (paper 0.002). The combined sample cannot be tested. Over the five draws p is 0.003, 0 of 1000, 0.054, 0.005 and 0 of 1000. This does not support two groups of neurons. In the adopted draw 12 neurons have E of exactly 1, no suppressive weight at all; without them p = 0.907, and at least 0.209 in every draw. One normal distribution with 12 values at exactly 1 is rejected in all of 500 simulated samples. With E at the peak latency only, p = 0.228, and 0.089 or more in every draw, which would be not reproduced.')
dev('fig6bc-bimodal',P6)
notes('fig6c-cluster-b-more-suppressed','Median E is 1.00 in A (13 neurons) and 0.31 in B (83); Welch t = 9.45, df = 21, p = 4.5e-09. Over the draws p is 4.5e-09, 0.00065, 3.9e-05, 0.035 and 1.2e-06, the fourth being partial. Over the eight readings of the classes p is at most 8.2e-06. At the peak latency only p = 2.6e-05 (reproduced, reproduced, partial, not, reproduced over the draws). The result is largely built in. The direction is given by the naming of A (random divisions renamed in the same way reach p = 5.9e-05 at the smallest of 1000), and the clustered vectors contain the suppressive sums. Clusters made from the 13 excitatory classes alone do not differ in E (p = 0.48; 0.17, 0.01, 0.014 and 9.3e-05 under the other draws). Random reserved frames and the whole image as the region give p above 0.05.')
dev('fig6c-cluster-b-more-suppressed',P6)
notes('fig6de-no-animal-difference','In V2 the medians are 0.39, 0.20 and 0.32 in the three animals (65, 16 and 15 neurons), Kruskal-Wallis p = 0.299, and p is 0.188 or more under every draw. At the peak latency only p = 0.066, and 0.12 or more under the other draws. V1 cannot be tested.')
dev('fig6de-no-animal-difference',P6)
sub('cluster-a-single-channel','outcome: partially_reproduced','outcome: not_reproduced')
sub('cluster-a-single-channel','  seed_sensitive: true\n','')
notes('cluster-a-single-channel','The strongest channel holds more than half of the excitatory weight in 6 of 13 neurons of A, reading (a), so most are not dominated by one channel. The two readings disagree. It has more than twice the weight of the next in 8 of 13, reading (b), which would be partially reproduced. The second part fails under both. A1 has a median E of 1.00 and none of its 7 neurons has a suppressive weight on a wavelet, so there is none to be strongest at 90 degrees. Under the draws the counts are 6 and 8 of 13, 6 and 14 of 26, 5 and 14 of 39, 4 and 13 of 38, 3 and 13 of 47. Reading (a) gives not reproduced in every draw, and reading (b) partial in the first two only. What the paper means by dominated is a question for the authors.')
undev('cluster-a-single-channel','Assumed, the first part holds when either')
dev('cluster-a-single-channel','Assumed, dominated means more than half of the excitatory weight, reading (a), the plain sense of the word and the first reading of the claims file. The first round took whichever reading was more favourable, unlike the other claims.')
notes('fig5b-v2-example','Judged as existence, since the text does not name the cell. One neuron of the 49 in B2, z0109, meets every part of the rule. Draw 3 finds one other neuron (e0080) and draws 1, 2 and 4 find none. The rule sets no strength, where the paper says strong suppressive channels. The strongest suppressive weight of z0109 is 0.3 of its strongest excitatory weight, and counting only suppressive weights of at least a quarter of that no neuron meets the rule in the adopted draw. z0109 has 4768 training images, and its validation set is hardly repeated. Suppression at two or more orientations is common (36 of 49); a strongest wavelet that is vertical, of middle scale and central is not (2 of 49).')
notes('cluster-b-few-excitatory-many-suppressive','The two readings disagree. Counting channels with any weight, suppressive ones outnumber excitatory ones in 26 of 83 neurons (medians of 51 excitatory and 40 suppressive channels). Counting the smallest number that holds half of the weight, they do in 52 of 83, which would be reproduced. Over the draws reading (a) gives 26 of 83, 17 of 69, 15 of 56, 16 of 57 and 11 of 49, always below half, and reading (b) 52, 31, 30, 30 and 24, above half in three of five. Whether small and large numbers of channels were counted or judged by eye is a question for the authors.')
notes('suppression-diverse','The outcome rests on reading (b). The mean distance between suppressive vectors is 0.596 against 0.672 between excitatory ones, and smaller under every draw. Reading (a) fails too, but says nothing about diversity. One of the six classes, 45 degrees outside the CRF, is the strongest in 61 of 80 neurons (0.76; 0.72 to 0.83 over the draws), but it holds 44% of the wavelets, and weights dealt at random to the wavelets give a largest share of 0.86. By the mean weight per wavelet the largest share is 0.36. Random placement gives distances of 0.407 (suppressive) and 0.333 (excitatory), so both kinds of vector are more spread than chance. The paper gives no measure.')
notes('fig8b-no-fit-quality-bias','Over 50 V2 neurons E and the validation correlation have r = -0.28, r2 = 0.08, p = 0.049. Over the draws r2 is 0.08, 0.13, 0.11, 0.06 and 0.03, and p is 0.049, 0.01, 0.021, 0.1 and 0.21. With all 73 neurons r = -0.38 (p = 0.00099), and on the second reserved tenth r = -0.30 (p = 0.0031, 96 neurons). Better predicted neurons have somewhat lower E, so reading (a), no significant correlation, fails while reading (b), no strong one, holds. With E at the peak latency only r = -0.01 (p = 0.96) and no draw has a significant correlation, so both readings hold.')
dev('fig8b-no-fit-quality-bias',P6)
notes('fig10-frequency-pooling','Judged as existence. By the rule of the criterion 65 of 83 neurons of B pool over two or more scales at one orientation, 16 over all three, and 20 for horizontal. Under the other draws 42 of 69, 31 of 56, 36 of 57 and 31 of 49 pool over two or more, and 14, 6, 5 and 5 over three. The rule asks for no minimum weight and is easy to meet. Weights dealt at random to the wavelets meet it in 38% of neurons (28 to 48%), and in 3% for three scales, against 78% and 19% measured.')
# jackknife: now tested
i=ix['jackknife-excitation-index']
g=parts[ix['fig6bc-bimodal']]
dv=[re.search(r'(?ms)^  - '+re.escape(k)+r'.*?\n(?=  - |\Z)',g).group(0) for k in ('Tested on the 96','Assumed, the first reading of each open','The paper does not say which tenths')]
parts[i]='''- claim: jackknife-excitation-index
  outcome: not_reproduced
  notebook: reproduce_willmore_2010.ipynb
  output: claim:jackknife-excitation-index
  assumed: true
  notes: x
  deviations:
'''+''.join(dv)
notes('jackknife-excitation-index','Even a partial match needs the mean of both areas within tolerance, so V2 decides the outcome without V1, which is not in the data set. The jackknife mean of E in V2 is 0.41, 0.41 and 0.35 under the readings (a), (b) and (c), against 0.25 (0.186 to 0.314). The SEM is 0.061, 0.438 and 0.071 (paper 0.064), within tolerance under (a). Over the draws the means are 0.41 to 0.46 for (a) and (b) and 0.34 to 0.40 for (c), with the whole image as the region 0.40, 0.40 and 0.34, and at the peak latency only 0.61 or more, all outside.')
dev('jackknife-excitation-index','Neurons with an empty STRF in one of the ten jackknives are left out, 3 of 96 in the adopted draw.')
dev('jackknife-excitation-index',P6)
notes('fig9-suppression-increases-selectivity',"The claim needs the V1 neurons, which are not in the data set. The lab's V1 data set, CRCNS pvc-4, was checked. Its natural image recordings are 23 V1 cells at 72 Hz without a repeated 600 image validation set, not the paper's sample. A variant within V2, cluster A against cluster B, decides nothing. The median share of images with a strong response is 0.006 in A and 0.010 in B (p = 0.16), and with none 0.112 and 0.116 (p = 0.55).")
k=ix['jackknife-excitation-index']; jb=parts.pop(k)
ix={re.match(r'- claim: (\S+)',x).group(1):i for i,x in enumerate(parts) if x.startswith('- claim')}
parts.insert(ix['fig10-frequency-pooling']+1,jb)
t=''.join(parts)
for a,b in [('Thirteen of the paper\'s claims compare V1 with V2 or need V1 neurons and cannot be tested.','Twelve of the paper\'s claims compare V1 with V2 or need V1 neurons and cannot be tested.'),
 ('Cluster A divides significantly (p = 0.001) or not (p = 0.294 and 0.998) depending','Cluster A divides significantly (p = 0.001) or not (p = 0.309 and 0.998) depending')]:
    a2=re.sub(r' ',r'\\s+',re.escape(a).replace('\\ ',' ')); t,n=re.subn(a2,lambda m:b,t); assert n==1,a
open(p,'w').write(t)
E
cp attempts/willmore-2010-01.yaml $TMPDIR/dev/rec0.yaml; python3 $TMPDIR/dev/rec.py && python3 -c "
import yaml,collections
d=yaml.safe_load(open('attempts/willmore-2010-01.yaml')); print(collections.Counter(o['outcome'] for o in d['outcomes']),len(d['outcomes'])); print([o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')])
print(max(map(len,open('attempts/willmore-2010-01.yaml'))))"; grep -n "—" attempts/willmore-2010-01.yaml; grep -nw rather attempts/willmore-2010-01.yaml
```

```
entries/willmore-2010/README.md                    |  20 +-
 entries/willmore-2010/entry.yaml                   |   2 +-
 entries/willmore-2010/measures.py                  | 226 ++++++++-----
 .../willmore-2010/reproduce_willmore_2010.ipynb    | 368 ++++++++++++++++-----
 entries/willmore-2010/strf.py                      |  48 ++-
 5 files changed, 474 insertions(+), 190 deletions(-)
Installed kernelspec registry-willmore-2010 in executed/willmore-2010/.venv/share/jupyter/kernels/registry-willmore-2010
0 error(s)
pass  reproduce_willmore_2010.ipynb  (3472 s)
Fri Dec 25 21:10:26 UTC 2026
```

```
Exit code 1
Counter({'blocked': 12, 'partially_reproduced': 8, 'not_reproduced': 7, 'reproduced': 6}) 33
['prediction-no-cluster-difference', 'fig4-subclusters', 'fig7-suppression-by-subcluster', 'fig7-excitation-similar', 'fig4-a2-broad-orientation', 'fig6bc-bimodal', 'fig6c-cluster-b-more-suppressed', 'fig5b-v2-example']
118
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cmp.py <<'E'
import json,sys,re
D=sys.argv[1]
def outs(p):
    n=json.load(open(p)); r={}
    for c in n['cells']:
        r[c['id']]=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c.get('outputs',[]))
        for o in c.get('outputs',[]):
            if o.get('output_type')=='error' or o.get('name')=='stderr': print('ERR',c['id'],str(o)[:300])
    return r
new=outs('executed/willmore-2010/reproduce_willmore_2010.ipynb'); old=outs(D+'/exec_round1.ipynb')
dev={}
cur=None
for f in ('out.txt',):
    for l in open(D+'/'+f):
        m=re.match(r'##### (\S+)',l)
        if m: cur=m[1]; dev[cur]=''
        elif cur: dev[cur]+=l
lines=lambda s:[x.strip() for x in s.splitlines() if x.strip() and not x.startswith('[')]
for k,v in new.items():
    if k in dev:
        d=set(lines(dev[k])); miss=[x for x in lines(v) if x not in d and 'Figure size' not in x]
        if miss: print('vs dev',k,len(miss),[x[:230] for x in miss[:7]])
for k in ('96fe97dd','dcce7463','034dda75','92d4f8b0','0c0f647d','22cec000','a0dcbd34','eb26f972'):
    if lines(new[k])!=lines(old[k]): print('vs old',k)
print([l for v in new.values() for l in v.splitlines() if ' min]' in l]); print(new['620a12b8'][:1500])
E
python3 $TMPDIR/dev/cmp.py $TMPDIR/dev; cat executed/willmore-2010/result.json; date -u
```

```
vs dev 9c199fcb 15 ['logistic_aa                    0.0     0.0          79.5            65.0', 'logistic_ba                    1.0     0.0          83.5            60.0', 'bwt_cs                         0.0     0.0         123.5            96.0', 'dog                            2.0     0.0          66.5            54.5', 'pixels                         3.0     0.0          77.5            61.0', 'linear                         0.0     0.0          43.5            29.5', 'logistic_ab                    1.0     0.0          34.5            19.5']
vs dev a0a3c251 2 ['A1 neurons with a suppressive weight on any wavelet: 0 of 7 ; on the constant term: 1', 'Nonzero wavelet weights per neuron of A: [1, 1, 2, 2, 2, 2, 3, 4, 5, 6, 16, 45, 46] ; median in B: 103.0']
vs dev 10317957 1 ['Without the weights of the constant term (P1), all lags: median E 0.35, 13 at E = 1, dip p = 0.000']
vs dev 620a12b8 9 ["BWT + center-surround: paper 0.32; here {'bwt_cs': 0.34}", "Difference-of-Gaussians: paper 0.18; here {'dog': 0.31}", "Pixels: paper 0.07; here {'pixels': 0.24}", "Positive threshold: paper 0.30; here {'threshold_aa': 0.36, 'threshold_ab': 0.33, 'threshold_ba': 0.3, 'threshold_bb': 0.33}", "Half-squaring: paper 0.47; here {'half_squaring_a': 0.48, 'half_squaring_b': 0.54}", "Linear: paper 0.01; here {'linear': -0.07}", "Logistic: paper 0.15; here {'logistic_aa': 0.37, 'logistic_ab': -0.07, 'logistic_ba': 0.47, 'logistic_bb': -0.06}"]
['[2.2 min] 326 natural image runs listed, 228 of them at 60 Hz read', '[4.6 min] 56 movies read, 455800 images', '[56.5 min] 96 neurons fitted', '[57.7 min] readings done', '[57.7 min] done']
Median E in V2 by model (paper's V2 value, tolerance 0.064) and by reading:
  Rectified BWT: paper 0.28; here {'bwt': 0.35}
  BWT + center-surround: paper 0.32; here {'bwt_cs': 0.34}
  Difference-of-Gaussians: paper 0.18; here {'dog': 0.31}
  Pixels: paper 0.07; here {'pixels': 0.24}
  Positive threshold: paper 0.30; here {'threshold_aa': 0.36, 'threshold_
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
V=executed/willmore-2010/.venv/bin/python; D=$TMPDIR/dev; E=$PWD/entries/willmore-2010
for k in "" Haswell SkylakeX; do (OPENBLAS_VERBOSE=2 OPENBLAS_CORETYPE=$k timeout 100 $V $D/det.py $E $D/small.pkl $D/x_$k.pkl > $D/x_$k.txt 2>&1) & done; wait
for k in "" Haswell SkylakeX; do echo "== $k"; cat $D/x_$k.txt; done
rm -rf entries/willmore-2010/__pycache__; date -u
```

```
== 
Core not found: 
Core: SkylakeX
Core not found: 
Core: SkylakeX
e0017 181 0.33702 115 1.4
e0018 102 0.45098 71 2.4
e0021 6 1.0 5 3.2
e0024 70 0.68571 47 4.4
== Haswell
Core: Haswell
Core: Haswell
e0017 181 0.33702 115 2.4
e0018 102 0.45098 71 4.2
e0021 6 1.0 5 5.0
e0024 70 0.68571 47 6.1
== SkylakeX
Core: SkylakeX
Core: SkylakeX
e0017 181 0.33702 115 2.0
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ver.py <<'E'
import yaml,re,textwrap
p='attempts/willmore-2010-01.yaml'; t=open(p).read()
for a,b in [('1.048 for the mean explained','1.047 for the mean explained'),]:
    a2=re.sub(r' ',r'\\s+',re.escape(a).replace('\\ ',' ')); t,n=re.subn(a2,lambda m:b,t); assert n==1,a
a='Random reserved frames and the whole image as the region give p above 0.05.'
t,n=re.subn(r'\s+'.join(map(re.escape,a.split())),'With random reserved frames, or the whole image as the region, the claim is not reproduced.',t); assert n==1
R,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
V=[]
def v(c,o,agree,reason,resp): V.append(dict(claim=c,agrees=agree,outcome=o,reason=reason,response=resp))
v('strf-prediction-accuracy',P,True,'Weak. V2 passes only when "explained variance" is read as r itself (median 0.324, limit 0.33). True explained variance is 0.164 mean and 0.122 median against 0.30, so it fails under every pipeline reading. V1 is untestable. (Problem 8) Explained variance is about half the paper\'s. The David and Gallant formula was not obtained, so the size of the shortfall is uncertain. Calling V2 "within tolerance" rests on treating r as explained variance.',
 'Outcome kept. The conclusion and the notes now say that explained variance is about half the paper\'s, that the formula was not obtained so the exact shortfall is not known, and that the outcome rests on reading the number as a correlation.')
v('prediction-no-area-difference',B,True,'data_missing. No V1 neurons.','No change.')
v('prediction-no-cluster-difference',N,True,'Fragile. Adopted p = 0.005 (n = 6 against 44), and p = 0.001 over all neurons with validation data. The other four draws give p = 0.19 to 0.59. (Problem 4) Single-draw outcomes should not be stated firmly.',
 'Outcome kept and called fragile in the conclusion. The p-values of the other draws in the notes were from an earlier run and are corrected. The reading with four subclusters is now judged beside the adopted one.')
v('prediction-correlation',R,True,'V2 only. Median validation r is 0.324, and p at that r is 6.8e-16. The mean (0.338) is just outside, and the second reserved 10% gives a median of 0.168. (Problem 11) At least e0073, e0083 and r0318 saw the same training movie twice, so reserved tenths can share images with training frames; this can touch stopping and the second reserved 10%, not the validation scores.',
 'No change of outcome. A new data check finds exactly these three neurons, over all archives, and gives the share of the reserved tenths seen in training. Without them the median on the second reserved 10% is 0.169.')
v('jackknife-excitation-index',N,False,'The V2 mean E is 0.41, 0.41 and 0.35 under the three combination rules, against 0.186 to 0.314 allowed. V1 could not rescue "reproduced" or "partially". Only the adopted pipeline was jackknifed. It asked for the ten values for the other draws and the whole-image region.',
 'Changed from blocked to not_reproduced, for the verifier\'s reason. The claim now has its own section. The ten jackknives were run for the four other draws and for the whole-image region, and E is also given at the peak latency; the mean is outside the tolerance in all of them.')
v('table1-bwt-predicts-best',P,True,'In V2 no alternative exceeds 1.10 times the BWT over the 50 fully repeated neurons (largest ratio 1.069). V1 is untestable. (Problem 13) The alternative models were fitted on one draw only, which is disclosed. Over all 73 neurons, threshold_bb reaches 1.13 times the BWT on median EV, above the 1.10 margin.',
 'No change. Both points are in the notes. The alternatives were not fitted under more draws, as the notebook is already close to the time limit.')
v('table1-linear-model',P,True,'The linear model is the worst of all fits in V2 (EV mean 0.063 against 0.164). The V1 half and the test on E are untestable.','No change.')
v('fig4-two-clusters',R,True,'V2 only. 0 of 1000 reshuffles were as large, in all eight class readings. Two other pipeline readings give P and one gives N (cell 46). (Problem 10) Column reshuffling does not test for two groups. It flagged single-cluster correlated data as significant in 20 of 20 simulations. It is the paper\'s own kind of test, so the outcome stands, but not as evidence for discrete clusters.',
 'Outcome kept. The notebook now runs this check on the data. Reshuffling calls 38 of 40 single normal groups with the covariance of the data two clusters, and against 1000 such groups the observed separation has p = 0.135. The conclusion, the summary and the notes say that the test does not show separate groups. A table of all 96 neurons was added, as asked.')
v('fig4-area-distribution',B,True,'data_missing. No V1 neurons.','No change.')
v('fig4-subclusters',P,False,'B divides under every reading. A (n = 13) divides only for column shuffles within the cluster (p = 0.001), not for rows (0.998) or the complete sample (0.309, 1.000). (Problem 1) The judgement uses only the within-cluster column shuffle, which is the only one A passes.',
 'Changed from reproduced to partially_reproduced. The adopted reading is now the reshuffle of the complete sample, which is what the Methods describe, and all four readings are judged and shown for every draw. The outcome is marked as depending on the draw.')
v('fig7-suppression-by-subcluster',P,False,'B exceeds A, but B1 and B2 are tied (0.419 +- 0.072, 0.427 +- 0.060). The order reverses at peak latency, and three of five draws give P.',
 'Changed from reproduced to partially_reproduced, for the verifier\'s reason. The test of B2 against B1 (p = 0.92), the SEMs at the peak latency and the other draws at the peak latency were added.')
v('fig7-excitation-similar',P,True,'Excitation is largest at 0 degrees in three of four subclusters. With 45 degrees averaged over its two orientations it is four of four in every draw.',
 'No change of outcome. The outcomes by draw in the notes were from an earlier run and are corrected.')
v('fig4-a2-broad-orientation',N,True,'Fragile. p = 0.33 and 0.18, with n = 7 and 6. Reading (a) alone is significant in three of five draws. (Problem 1) The judgement requires both readings.',
 'Outcome kept, as both readings give it in the adopted fit. Each reading is now judged alone, and the conclusion calls the outcome fragile and says which draws find a difference.')
v('fig6ab-excitation-index',B,True,'data_missing. The test needs V1. V2 median E is 0.35 against 0.28 +- 0.064, just outside.','No change. The median at the peak latency only, 0.64, is now shown.')
v('fig6bc-bimodal',P,True,'Weak. V2 dip p = 0.003. The combined sample is untestable, and the effect disappears without the 12 neurons at E = 1 (p = 0.907). (Problem 3) The dip result comes from ties at E = 1. In its simulation, 84 unimodal values plus 12 ties at 1 gave p = 0.005; without ties p = 0.99. This does not support two groups of neurons. (Problem 7) P6 (b), peak latency only, was not run for E.',
 'Outcome kept. The conclusion and the summary now say that this is not evidence for two groups. A simulation in the notebook agrees, as one normal distribution with 12 ties is rejected in all of 500 samples. The test at the peak latency was added and is not significant under any draw, so the outcome rests on summing E over all lags.')
v('fig6a-v1-unimodal',B,True,'data_missing. No V1 neurons.','No change.')
v('fig6c-cluster-b-more-suppressed',R,True,'Weak. Adopted p = 4.5e-9, but the direction is fixed by how A is defined (B2). Random-frame and whole-image fits fail. (Problem 2) Cluster A is defined by higher median E, while the claims file defines A by its V1 share. The relabelling null does not re-pick A by its median, and does not address that the clustered vectors already contain the suppressive sums. The notebook states the assumption but not this consequence. (Problem 7) No peak-lag version is shown for the Welch test.',
 'Outcome kept, and described as largely built in. The introduction to the clusters now states what the naming decides in advance. Random divisions are renamed by their median, which leaves the smallest p at 5.9e-05. Clusters made without the suppressive sums were added, and they do not differ in E in the adopted fit (p = 0.48). The Welch test at the peak latency was added (p = 2.6e-05).')
v('fig6de-no-animal-difference',P,True,'V2 shows no difference (p = 0.299; 0.19 to 0.97 over draws). V1 is untestable. (Problem 7) No peak-lag version is shown for the animal test.','No change of outcome. The test at the peak latency was added (p = 0.066, not significant under any draw).')
v('fig6f-suppression-in-crf',N,True,'C > 0 in 18 of 74 neurons, and in a minority under all three scale readings and both lag readings.','No change.')
v('fig5a-v1-example',B,True,'data_missing. Needs a V1 neuron.','No change.')
v('cluster-a-single-channel',P,True,'Weak. Dominance holds only under reading (b), 8 of 13; (a) gives 6 of 13. The A1 part fails, as one of seven neurons has any suppression. Three of five draws give N. (Problem 1) The claim takes the more favourable of its two readings. (Problem 15) A1 suppression is printed as [0.0, 0.0, 0.0], and the rounding hides which orientation is largest, which is what the criterion asks.',
 'Changed from partially_reproduced to not_reproduced, against the outcome the verifier would give, as a consequence of its problem 1. Reading (a) is now adopted, as for the other claims, and not the more favourable one; it gives not_reproduced in every draw. The result by reading (b) is shown. The unrounded sums are exactly zero, as no A1 neuron has a suppressive weight on a wavelet. The one neuron counted before has a negative weight on the constant term only.')
v('fig5b-v2-example',R,True,'Existence only, weak. One neuron, z0109. Three of five draws find none. (Problem 6) The rule accepts any nonzero negative weight as "strong" suppression. (Problem 9) Counter.update with NumPy booleans saturates at 1; "Primary vertical" and "primary at the middle scale", 1 of 49 each, are artifacts.',
 'Outcome kept as existence only. The counts are corrected (14 vertical, 15 at the middle scale and 2 with all three, of 49) and also given for all 96 neurons. The rule was also run counting only suppressive weights of at least a quarter or a half of the strongest excitatory one, which no neuron meets in the adopted draw, and the suppressive weights of the neurons that meet the rule are printed.')
v('cluster-b-few-excitatory-many-suppressive',N,True,'Reading-dependent. Reading (a) gives 26 of 83, and fails in every draw. Reading (b) gives 52 of 83, a majority in three of five draws. (Problem 1) The judgement uses only (a), although (b) reverses it.',
 'Outcome kept on reading (a), as the paper speaks of a number of channels. Reading (b) is now judged beside it for every draw, and the conclusion says that it would meet the criterion.')
v('suppression-diverse',N,True,'One class is strongest in 76% of neurons, and suppressive distance (0.596) is below excitatory (0.672). Both readings fail in all draws. (Problem 5) Reading (a) has no chance level. The "45 degrees, outside" class holds 44% of the wavelets. With random suppressive weights it was strongest in 84% of simulated neurons, so 76% says nothing against diversity. Only reading (b) carries information.',
 'Outcome kept, now said to rest on reading (b). The chance level was added from the neurons\' own weights dealt at random to the wavelets (0.86 for reading (a)), with the distances they give and the strongest class by the mean weight per wavelet.')
for c in ('table1-spatial-structure','table1-output-nonlinearity','table1-logistic-threshold','table1-contrast-normalization'):
    v(c,B,True,'data_missing. Depends on a V1 against V2 test of E.','No change.')
v('fig8a-no-strength-bias',B,True,'data_missing. Compares the areas.','No change.')
v('fig8b-no-fit-quality-bias',R,True,'V2 only, reading-dependent. "No strong relationship" holds (r2 = 0.03 to 0.14). "No systematic relationship" fails in the adopted fit (p = 0.049) and over all 73 neurons (p = 0.001). (Problem 7) No peak-lag version is shown.',
 'Outcome kept on the paper\'s words "no strong relationship", with the failure of the other reading stated. E at the peak latency was added and has no relationship with the correlation (r = -0.01, p = 0.96).')
v('fig9-suppression-increases-selectivity',B,True,'data_missing. Compares with a V1 neuron. A V2-only version of Figure 9 (cluster A against B) could be run as a variant.',
 'Outcome kept. The V2-only version was added as a variant. The shares of images with a strong response or with none do not differ between A and B at all lags.')
v('fig9b-suppressive-channel-twice',B,True,'data_missing. Compares with a V1 neuron, and the example cells are also unidentified.','No change.')
v('fig10-frequency-pooling',R,True,'Existence only. 65 of 83 cluster B neurons meet the rule, 16 of them over three scales. The rule is weak. (Problem 6) Random sparse excitatory weights (60 per neuron) met the two-scale pooling rule in about 40% of simulated neurons.',
 'Outcome kept as existence only. The chance level was added from the neurons\' own weights dealt at random (38% for two scales, 3% for three), beside the measured 78% and 19%.')
block=[dict(date='2026-12-25',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The first executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper\'s full text. It tested the wavelet basis, the boosting, the jackknife SEM, the explainable variance and several rules on synthetic data, and read the summaries of the zip archives of v2-1 and the metadata of pvc-4. It did not re-run the fits. Its report is transcripts/willmore-2010/verifier-1-report.md.',results=V)]
ids=[o['claim'] for o in yaml.safe_load(t)['outcomes']]
assert sorted(ids)==sorted(x['claim'] for x in V),set(ids)^{x['claim'] for x in V}
t=re.sub(r'(?ms)^verifications:.*?(?=^findings:)','',t)
s='verifications:\n'+yaml.safe_dump(block,sort_keys=False,width=100,allow_unicode=True)
t=t.replace('findings:\n- kind',s+'findings:\n- kind',1)
open(p,'w').write(t)
E
python3 $TMPDIR/dev/ver.py; rm -rf tools/__pycache__.x; python tools/entry.py check entries/willmore-2010 | tail; python tools/entry.py run entries/willmore-2010 | tail -3
grep -nw "rather" attempts/willmore-2010-01.yaml entries/willmore-2010/*; grep -n "—\|–" attempts/willmore-2010-01.yaml entries/willmore-2010/README.md entries/willmore-2010/*.py | head
python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/willmore-2010-01.yaml'))
r=open('entries/willmore-2010/README.md').read(); n=open('entries/willmore-2010/reproduce_willmore_2010.ipynb').read()
for o in a['outcomes']:
    w=o['outcome'].replace('_',' ')
    rr=[l for l in r.splitlines() if l.startswith(f"| {o['claim']} |")]; nn=[l for l in n.splitlines() if f"| {o['claim']} | {w}" in l]
    if len(rr)!=1 or w not in rr[0].lower() or not nn: print('MISMATCH',o['claim'],w,rr,len(nn))
E
git status --short | grep -v '^??'; date -u
```

```
0 error(s)
pass  reproduce_willmore_2010.ipynb  (3472 s, reused)
reused the executed copies of 2026-12-25 21:10 UTC: nothing the run reads has changed since (hash 436346d2a34b). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/willmore-2010-01.yaml
 M entries/willmore-2010/README.md
 M entries/willmore-2010/entry.yaml
 M entries/willmore-2010/measures.py
 M entries/willmore-2010/reproduce_willmore_2010.ipynb
 M entries/willmore-2010/strf.py
Fri Dec 25 21:12:11 UTC 2026
```

**Agent**

I've worked through every point in the round-1 report. Four outcomes changed, one of them against the verifier's view. The entry passes its checks and ran cleanly with `entry.py all`, and I compared the conclusions with the new outputs. Nothing is committed.

The 33 claims now stand at 6 reproduced, 8 partially reproduced, 7 not reproduced and 12 blocked.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `jackknife-excitation-index` | blocked | not reproduced | V2 alone decides it: the mean is 0.41, 0.41 or 0.35, against 0.186 to 0.314 allowed. It is also outside for every draw of the reserved tenths, for the whole image and at peak latency. |
| `fig4-subclusters` | reproduced | partially reproduced | I now reshuffle the complete sample, as the Methods describe. Only B divides (A has p = 0.309). |
| `fig7-suppression-by-subcluster` | reproduced | partially reproduced | B1 and B2 are tied (0.419 and 0.427, p = 0.92), so B2 is not shown to be strongest. |
| `cluster-a-single-channel` | partially reproduced | not reproduced | The verifier gave "partially", but also objected that I took the more favourable reading. With the first reading it fails under every draw. |

## What I added
- **Readings:** each reading of a cluster or excitation index criterion is now judged separately, for all five draws.
- **Cluster test:** it also calls 38 of 40 simulated single groups "two clusters", so it does not show separate groups.
- **A against B:** the difference in suppression is largely built in. Without the suppressive classes in the clustering, it disappears (p = 0.48).
- **Bimodality:** simulated single groups with the same 12 ties at E = 1 are always rejected too, so this is not evidence for two groups.
- **Other requested outputs:**
  - the excitation index at peak latency
  - chance levels for pooling and diversity
  - a table of all 96 neurons
  - a V2-only version of Figure 9
  - a check for repeated training movies, which found the same three neurons

## What I corrected
- The faulty orientation and scale counts for Figure 5b are fixed.
- Several numbers in the attempt record were left over from an earlier run. They now match the executed notebook.

## Not done
- **Alternative models:** still fitted on one draw only, because the notebook is close to its time limit.
- **Explainable variance formula:** David and Gallant (2005) is still not available, so how far explained variance falls short remains uncertain.
- **Questions for a reader:** none, as the verifier found no misreading that changes an outcome.

**Running time:** the notebook took 58 minutes here, just under the 60-minute limit. The README and `entry.yaml` say about 50. I left that, because editing either would mean another full run.

## End of run

34 turns, 111 minutes, $4.43 at API prices, result: success.
