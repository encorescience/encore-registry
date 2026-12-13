# scala-2021 · verifier-1 · run 48897049029

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 340
drwxr-xr-x 6 runner runner    4096 Dec 12 00:07 .
drwxr-xr-x 8 runner runner    4096 Dec 12 00:07 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 23:20 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 23:20 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 00:07 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 00:07 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 23:20 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 23:20 .github
-rw-r--r-- 1 runner runner       0 Dec 12 00:07 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 23:20 .idea
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "scala-2021.yaml"
}
```

```
1	# Claims for Scala, Kobak et al. (2021), "Phenotypic variation of transcriptomic cell types in
2	# mouse motor cortex", Nature 598:144-150, doi:10.1038/s41586-020-2907-3, tested on DANDI:000008
3	# (main data set, room temperature; folder 000008) and DANDI:000035 (follow-up recordings at
4	# physiological temperature; folder 000035).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-11,
6	# protocol as stated in docs/protocol.md (Reader). Merges the two per-dataset files read before
7	# (claims/scala-2021/000008.yaml and 000035.yaml), re-read against the full text and the code.
8	#
9	# Text read: the version of record, open access (CC BY), as served by Europe PMC (PMC8113357),
10	# in paper/10.1038-s41586-020-2907-3.txt: main text, Methods, figure legends and Extended Data
11	# figure legends. Not in the text: the Extended Data Tables 1 and 2 (descriptions of the
12	# t-types), the Supplementary Files 1 to 3 (galleries of morphologies and traces, dot plots of
13	# all features, the list of morphometric statistics) and the figures themselves. No PDF was
14	# supplied. These items are descriptive galleries and lists; no claim below rests on numbers
15	# that are only in them, and the Extended Data figures are read from their legends only.
16	#
17	# Code read: https://github.com/berenslab/mini-atlas at commit
18	# 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9 (the commit the earlier reader used). It holds the
19	# analysis notebooks (feature extraction from the NWB files in preprocess-ephys-files.ipynb with
20	# ephys_extractor.py and ephys_features.py; t-type assignment; reduced-rank regression with
[... 858 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "scala-2021.yaml",
 "offset": 879,
 "limit": 500
}
```

```
879	    2g-i
880	  quote: We found that Patch-seq expression profiles were most similar to the single-nucleus
881	    Smart-seq2 data (Extended Data Fig. 2g, h ). At the same time, there was good agreement between
882	    t-type assignments based on Smart-seq2 and those based on 10x reference data (Extended Data Fig.
883	    2i )
884	  data: elsewhere
885	  where: GEO GSE163764 (also NeMO dat-kq04hua); the seven MOp reference data sets of Yao et al.
886	    2021 (doi:10.1038/s41586-021-03500-8)
887	  criterion: Mapping as the Methods (t-Type assignment) and the code (ttype-assignment.ipynb) do
888	    it. The paper shows this in scatter plots (Extended Data Fig. 2g-i) and gives no summary;
889	    the median and the majority below are the reader's. Reproduced when the median over cells
890	    of the maximal correlation is highest for the single-nucleus Smart-seq2 reference among
891	    the seven, and the single-cell Smart-seq2 and single-cell 10x v2 assignments fall in the
892	    same t-type for a majority of cells.
893	- id: morph-reconstructions
894	  statement: 646 neurons had staining good enough for reconstruction, 369 inhibitory and 269
895	    excitatory among cells with a t-type; 73 t-types have at least one reconstructed neuron.
896	  source: Results, Patch-seq of mouse primary motor cortex, paragraphs 1 and 3
897	  quote: Of these neurons, 646 had sufficient staining for their morphologies to be reconstructed.
898	  data: elsewhere
[... 474 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
for fn in ['scala_000008.ipynb']:
    nb=json.load(open(fn))
    for i,c in enumerate(nb['cells']):
        print(f"=== [{i}] {c['cell_type']}")
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: print('--OUT--\n'+''.join(o['text'])[:6000])
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: print('--OUT--\n'+''.join(d['text/plain'])[:6000])
            elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
EOF
```

```
<persisted-output>
Output too large (118.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/786d8d57-b2bc-458f-868c-19c6b721283d/tool-results/bu9gougq2.txt

Preview (first 2KB):
=== [0] markdown
# Scala, Kobak et al. (2021) on DANDI:000008: the main data set at room temperature

Paper. Scala F, Kobak D, et al. "Phenotypic variation of transcriptomic cell types in mouse
motor cortex", Nature 598:144-150 (2021), doi:10.1038/s41586-020-2907-3.

Dataset. DANDI:000008, version 0.211014.0809, the version this attempt was asked to use
(doi:10.48324/dandi.000008/0.211014.0809). The paper cites the dandiset without a version. Two
published versions exist, 0.211014.0808 and 0.211014.0809, made two seconds apart, with the same
1,328 assets and the same size; the draft, modified in February 2026, also has the same asset
count and size (printed below). The companion dandiset 000035 (34 degree cohort) is tested in
`scala_000035.ipynb`.

Text the claims were written from. The version of record (Europe PMC PMC8113357): main text,
Methods and figure legends (claims/scala-2021.yaml). The paper's code and preprocessed tables are
the mini-atlas repository at commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/786d8d57-b2bc-458f-868c-19c6b721283d/tool-results/bu9gougq2.txt"
}
```

```
1	=== [0] markdown
2	# Scala, Kobak et al. (2021) on DANDI:000008: the main data set at room temperature
3	
4	Paper. Scala F, Kobak D, et al. "Phenotypic variation of transcriptomic cell types in mouse
5	motor cortex", Nature 598:144-150 (2021), doi:10.1038/s41586-020-2907-3.
6	
7	Dataset. DANDI:000008, version 0.211014.0809, the version this attempt was asked to use
8	(doi:10.48324/dandi.000008/0.211014.0809). The paper cites the dandiset without a version. Two
9	published versions exist, 0.211014.0808 and 0.211014.0809, made two seconds apart, with the same
10	1,328 assets and the same size; the draft, modified in February 2026, also has the same asset
11	count and size (printed below). The companion dandiset 000035 (34 degree cohort) is tested in
12	`scala_000035.ipynb`.
13	
14	Text the claims were written from. The version of record (Europe PMC PMC8113357): main text,
15	Methods and figure legends (claims/scala-2021.yaml). The paper's code and preprocessed tables are
16	the mini-atlas repository at commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9.
17	
18	How the data are read. Each NWB file is fetched from the archive into memory (never written
19	to disk) and read with h5py and pynwb. The 29 electrophysiological features are extracted with
20	the paper's own code, read from the mini-atlas repository at the commit above (helper `scala.py`).
[... 756 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/786d8d57-b2bc-458f-868c-19c6b721283d/tool-results/bu9gougq2.txt",
 "offset": 777,
 "limit": 700
}
```

```
777	    print(f"{nd_name}: n={len(v)} median {med:.3f} IQR {q1:.3f}-{q3:.3f};",
778	          "(a) median in 0.235-0.40:", 0.235 <= med <= 0.40, " (b) IQR contains 0.29:", q1 <= 0.29 <= q3)
779	--OUT--
780	table µm: n=22 median 0.277 IQR 0.252-0.303; (a) median in 0.235-0.40: True  (b) IQR contains 0.29: True
781	files' fields: n=22 median 0.279 IQR 0.259-0.306; (a) median in 0.235-0.40: True  (b) IQR contains 0.29: True
782	
783	=== [37] markdown
784	## lamp5-lhx6-deep
785	
786	> The Lamp5 Lhx6 type consists of deep (layer 5 and 6) neurogliaform cells.
787	=== [38] code
788	lx = sel & (ttype == "Lamp5 Lhx6")
789	print("Lamp5 Lhx6 cells:", lx.sum(), " with depth:", ndepth[lx].notna().sum())
790	print("layers:", layer[lx].value_counts().to_dict())
791	print("median normalized depth:", ndepth[lx].median().round(3), " share in L5 or L6:",
792	      round(layer[lx].isin(["5", "6"]).mean(), 3))
793	print("normalized depths:", np.sort(ndepth[lx].dropna().round(2).values))
794	--OUT--
795	Lamp5 Lhx6 cells: 2  with depth: 2
796	layers: {'6': 1, '5': 1}
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/786d8d57-b2bc-458f-868c-19c6b721283d/tool-results/bu9gougq2.txt",
 "offset": 1476,
 "limit": 700
}
```

```
1476	        z /= z[:, 0].std()
1477	        if nm == "exc":
1478	            pc += .25
1479	            z += .25
1480	        blocks[nm] = (cc, pc, z)
1481	    R = pd.DataFrame(0.0, index=q, columns=range(48))
1482	    R.loc[blocks["inh"][0], list(range(0, 20))] = blocks["inh"][1]
1483	    R.loc[blocks["exc"][0], list(range(20, 40))] = blocks["exc"][1]
1484	    R.loc[blocks["inh"][0], list(range(40, 44))] = blocks["inh"][2]
1485	    R.loc[blocks["exc"][0], list(range(44, 48))] = blocks["exc"][2]
1486	    return R, len(inh), len(exc), int(blocks["inh"][1].shape[1])
1487	
1488	
1489	def sep(Rep, lab):
1490	    pr = scala.knn_predict(Rep.values, lab.values)
1491	    C = scala.confusion(lab.values, pr, SEVEN)
1492	    d = pd.Series(np.diag(C.values), index=SEVEN)
1493	    return d[["Lamp5", "Vip", "Sst", "Pvalb"]].mean(), d.mean(), C
1494	
1495	
[... 672 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('scala_000008.ipynb'))
for i in [26,52]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',''))
        print(f'[{i}]', t[-3500:])
EOF
```

```
[26]  -100.0  1480.0   80
20190904_sample_3  -100.0  1480.0   80
20190823_sample_7  -140.0  1440.0   80
20180118_sample_6  -180.0  1020.0   61
20180118_sample_1   -80.0  1500.0   80
20180118_sample_4  -180.0  1400.0   80
20180118_sample_10 -180.0  1400.0   80
20180108_sample_5  -120.0  1460.0   80
20180108_sample_9  -180.0  1380.0   79
20180108_sample_10 -180.0  1400.0   80
20190430_sample_8  -100.0  1480.0   80
20190430_sample_5  -100.0  1480.0   80
20190430_sample_6  -100.0  1480.0   80
20190430_sample_1  -100.0  1480.0   80
20190430_sample_7  -100.0  1480.0   80
20190430_sample_9  -100.0  1480.0   80
20190430_sample_3  -100.0  1480.0   80
20190430_sample_10 -100.0  1480.0   80
20190430_sample_4  -100.0  1480.0   80
20190503_sample_3  -100.0  1480.0   80
[... 102 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "scala.py"
}
```

```
1	"""Loading and measures for Scala, Kobak et al. (2021) on DANDI:000008 and DANDI:000035.
2	
3	Where each parameter comes from:
4	
5	- Feature extraction is the paper's own code, read at run time from the mini-atlas repository
6	  at commit MINI_ATLAS (code/ephys_extractor.py, code/ephys_features.py, and the functions
7	  extract_spike_features and get_cell_features of code/preprocess-ephys-files.ipynb, cells 16
8	  and 20). The claims file names this code (ed4-example-cell). Only calls removed from current
9	  numpy, scipy and pandas are renamed (np.float to float, cumtrapz to cumulative_trapezoid,
10	  six.iteritems kept through the six package); nothing else is changed.
11	- The stimulus window 0.1 to 0.7 s and the 10 kHz filter are the code's defaults
12	  (preprocess-ephys-files.ipynb, cell 16; cell_features_nwb in cell 23 calls
13	  extract_spike_features without passing its computed filter, so 10 kHz is used).
14	- Sweeps are ordered by sweep number and the step current is read at sample 12000 of each
15	  stimulus series, as get_time_voltage_current_currindex0 (cell 3) does; the 0 pA sweep is the
16	  IZeroClampSeries, which has no stimulus series.
17	- The 17 features, the four log transforms, and the ephys representation (standardize, all PCs,
18	  scale by the s.d. of PC1) are from the claims file's opening comment (Methods, t-SNE
19	  visualization; code phenotype-tsne.ipynb).
20	- Layer boundaries 0.07, 0.29, 0.73 of normalized depth: Fig. 1b legend and
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('scala_000035.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text'])[:5000])
        elif 'data' in o and 'text/plain' in o['data']: print('--OUT--\n'+''.join(o['data']['text/plain'])[:5000])
        elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
EOF
```

```
=== [0] markdown
# Scala, Kobak et al. (2021) on DANDI:000035: the cohort at physiological temperature

Paper. Scala F, Kobak D, et al. "Phenotypic variation of transcriptomic cell types in mouse
motor cortex", Nature 598:144-150 (2021), doi:10.1038/s41586-020-2907-3.

Dataset. DANDI:000035, version 0.211014.0808, its only published version
(doi:10.48324/dandi.000035/0.211014.0808); the draft has the same asset count and size (printed
below). The paper cites the dandiset without a version. ed6-sst-temperature also uses the layer 5
Sst cells of DANDI:000008 version 0.211014.0809 (the version this attempt was asked to use).

Text the claims were written from. The version of record (Europe PMC PMC8113357), with the
mini-atlas code and tables at commit 3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9.

| Claim | Tested here |
|---|---|
| link-cells, link-features | tested |
| ed6-cohort, ed6-stimulus-protocol | tested |
| ed6-it-et-overlap, ed6-it-et-ap-threshold | tested |
| ed6-sst-temperature (with DANDI:000008) | tested |
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml;d=yaml.safe_load(open('scala-2021.yaml'))
cs=d['claims'];print(len(cs))
for c in cs: print(c['id'],c.get('kind',''),c.get('data','dataset'),c.get('datasets'))
"; grep -n -i "sqrt\|16-dimensional\|joint representation\|multiplied" paper/*.txt | head -20; ls docs 2>&1 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o -i ".\{300\}16-dimensional.\{400\}" paper/*.txt; echo; grep -o -i ".\{200\}Leiden.\{300\}" paper/*.txt | head -5; echo; grep -o -i ".\{300\}k-means.\{300\}" paper/*.txt | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000008/versions/0.211014.0809/assets/?page_size=3" | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['count']);a=d['results'][0];print(a)" ; AID=$(curl -s "https://api.dandiarchive.org/api/dandisets/000008/versions/0.211014.0809/assets/?page_size=1" | python3 -c "import json,sys;print(json.load(sys.stdin)['results'][0]['asset_id'])"); curl -s "https://api.dandiarchive.org/api/dandisets/000008/versions/0.211014.0809/assets/$AID/" | python3 -c "import json,sys;d=json.load(sys.stdin);print(json.dumps({k:d[k] for k in d if k not in ('digest','contentUrl')},indent=0)[:3000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import numpy as np, pandas as pd, sys
sys.path.insert(0,'.')
import scala
for n in ["L5 PT_1","L6b Ror1","L2/3 IT_3","L5/6 NP_1","L6 CT Cpa6","Sst Pvalb Calb2","Vip Mybpc1_2","L4/5 IT_1","Lamp5 Lhx6","Sncg Vip"]:
    print(n, scala.code_family(n))
# knn tie: point 0 with 10 neighbours, 5 'Sst', 5 'low quality'
P=np.r_[[[0,0]], np.random.RandomState(0).randn(10,2)*0.01+1, [[100,100]]*3]
lab=np.array(['X']+['Sst']*5+['low quality']*5+['A']*3,dtype=object)
print(scala.knn_predict(P,lab)[0])
lab2=np.array(['X']+['Vip']*5+['Sst']*5+['A']*3,dtype=object); print(scala.knn_predict(P,lab2)[0])
X=pd.DataFrame(np.random.RandomState(1).randn(200,5)@np.random.RandomState(2).randn(5,5))
R=scala.ephys_representation(X); print(R.std().round(3).tolist()[:3], np.allclose(R.var().sum()*R.shape[0]/(R.shape[0]-1)/R.var().sum()*0+1,1))
print(scala.confusion(['a','a','b','c'],['a','b','b','low'],['a','b']))
print(scala.layer_of(0.29), scala.layer_of(0.07))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls /usr/bin/python3* ; which -a python3 python; pip list 2>/dev/null | grep -i -E "numpy|pandas|sklearn|scikit" ; (python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy pandas scikit-learn requests 2>&1 | tail -2)
```

```
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python3 - <<'EOF'
import numpy as np, pandas as pd, sys
sys.path.insert(0,'.')
import scala
for n in ["L5 PT_1","L6b Ror1","L2/3 IT_3","L5/6 NP_1","L6 CT Cpa6","Sst Pvalb Calb2","L4/5 IT_1","Lamp5 Lhx6"]:
    print(n, scala.code_family(n))
P=np.r_[[[0,0]], np.random.RandomState(0).randn(10,2)*0.01+1, [[100,100]]*3]
lab=np.array(['X']+['Sst']*5+['low quality']*5+['A']*3,dtype=object)
print("tie Sst/low quality ->", scala.knn_predict(P,lab)[0])
lab2=np.array(['X']+['Vip']*5+['Sst']*5+['A']*3,dtype=object); print("tie Vip/Sst ->", scala.knn_predict(P,lab2)[0])
X=pd.DataFrame(np.random.RandomState(1).randn(200,5)@np.random.RandomState(2).randn(5,5))
R=scala.ephys_representation(X); print("PC sds", R.std(ddof=0).round(3).tolist())
print(scala.confusion(['a','a','b','c'],['a','b','b','low'],['a','b']))
print(scala.layer_of(0.29), scala.layer_of(0.07))
EOF
```

```
L5 PT_1 ET
L6b Ror1 CT
L2/3 IT_3 IT
L5/6 NP_1 NP
L6 CT Cpa6 CT
Sst Pvalb Calb2 Sst
L4/5 IT_1 IT
Lamp5 Lhx6 Lamp5
tie Sst/low quality -> Sst
tie Vip/Sst -> Sst
PC sds [1.0, 0.728, 0.641, 0.188, 0.011]
     a    b
a  0.5  0.5
b  0.0  1.0
5 2/3
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python3 - <<'EOF'
import requests, collections
for ds,v in [("000008","0.211014.0809"),("000035","0.211014.0808")]:
    url=f"https://api.dandiarchive.org/api/dandisets/{ds}/versions/{v}/assets/?page_size=1000"; out=[]
    while url:
        r=requests.get(url,timeout=60).json(); out+=r["results"]; url=r["next"]
    print(ds,len(out),collections.Counter(p['path'].rsplit('_',1)[-1] for p in out))
EOF
```

```
000008 1328 Counter({'icephys.nwb': 1328})
000035 185 Counter({'icephys.nwb': 185})
```

**Agent**

**Verifier report, round 1: Scala, Kobak et al. 2021 on DANDI:000008 and 000035**

The claims file has 48 claims. My outcomes: 31 reproduced, 4 partially reproduced, 2 not reproduced, 11 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| link-metadata-table | reproduced | Cell 18: all 1,328 cells match and agree on all 18 fields. |
| link-ephys-features | reproduced | Cell 40: 99.40% of cells agree on the 28 non-rheobase features (rule is ≥99%); 97.1% agree on rheobase. |
| cohort-cells-mice | reproduced | Cell 20: 1,328 cells (reading b) and 266 mice. The missing cell, 20190211_sample_10, is also absent from the paper's feature table. |
| cohort-ages | reproduced | Cell 22: median 75, IQR 64–100, range 35–245, the same under every quantile method. |
| cohort-genotypes | partially_reproduced | Cell 24: 9 of 10 lines match and the total is 266. The files have 26 wild-type mice plus 1 Scnn1a-Tg3-Cre mouse; the paper says 27 wild type. |
| stimulus-protocol | blocked (data_missing) | Each file holds one series with NaN sweep start times, so intervals and repeats can't be read (cells 15, 26). Steps can be tested: 89.0% conform, so even with intervals the claim could be at most partially reproduced. |
| soma-depth-count | reproduced | Cell 30: 1,283 cells have a depth, and the missing cell has one, so reading (b) applies. Depths come from the paper's table; the files' mislabelled field also gives 1,283. |
| ed4-example-cell | reproduced | Cell 42: all 23 values within tolerance; rheobase is stable across 5 seeds. |
| ephys-feature-count | reproduced | Cell 44: 1,320 cells have all 17 features; 1,219 of them have a t-type. |
| fig2-family-features | reproduced | Cell 46, reading (b): Pvalb has the highest median AP count, Sst the highest sag ratio and rebound. Under reading (a) ET has the highest sag ratio. |
| fig3d-families-ephys | reproduced | Cell 48: ET→IT is 0.49 and no other off-diagonal entry is ≥25%, under both handlings of excluded cells. |
| ed6-it-et-room-features | reproduced | Cell 50: the top four are sag ratio, input resistance, AP width and rebound, with both the extracted and the published features. |
| fig1a-ttype-coverage | partially_reproduced | Cell 32: 1,226 / 817 / 409 / **76 t-types**. The paper's table gives 1,227 / 77. The one missing cell is the only L6 CT Gpr139 cell. The criterion's allowance covers the cell counts but not the t-type count; the claims file lists this as an open question. |
| fig1b-depth-layers | partially_reproduced | Cell 34: 18 of 19 t-types agree (95%). L5 IT_4 (n=4) has median depth 0.767, which falls in L6. |
| l45-it1-boundary | reproduced | Cell 36: median 0.277, IQR 0.252–0.303; both readings hold. |
| lamp5-lhx6-deep | reproduced | Cell 38: median depth 0.807 and 100% in L5/L6, but n = 2. |
| fig4c-distance-correlation | not_reproduced | Cell 66: r = 0.510 (a) / 0.508 (b); the tolerance band is 0.54–0.66. 49 t-types and 187 pairs, against the paper's 50 and 200. See problem 1. |
| ed7-within-families | reproduced | Cell 68: 5 of 6 families have r > 0; all 17 features pass the half-of-families test. |
| fig4d-it-depth | reproduced | Cell 70: r = 0.698 across 8 t-types. |
| fig4a-vip-tau | blocked (methods_underspecified) | Cell 76: reading (a) gives ρ = −0.58 (p ≈ 1e-15); reading (b) gives ρ = −0.25 (p = 0.26). The readings disagree. |
| fig4b-sst-rebound | reproduced | Cell 72: r = 0.329, p = 0.027, using 10 of 11 t-types (problem 1). |
| fig4e-pvalb-axon-shape | blocked (data_missing) | No morphology in the dandiset, and the paper gives no measure. |
| fig3d-morph-combined | reproduced | Cell 62: inhibitory separability is lower for morphology (0.737) than ephys (0.844–0.849); combined is highest (0.873–0.876). Holds for 16 and 17 PCs and both handlings. |
| fig5a-ttypes-between-families | reproduced | Cell 52: 80% of t-types have ≤25% wrong. Sst Pvalb Calb2 → Pvalb 0.385; Lamp5 Egln3_1 → Vip+Sst 0.9; Vip Mybpc1_3 → Sst 0.375; pooled Vip Mybpc1 → Sst 0.254. Both handlings agree. |
| fig5b-ttype-variability | reproduced | Cell 54 (n_init=10, random_state 42): 17 of 35 t-types above the band (top 0.460). Pvalb Vipr2_2 at 0.449 is not above; Vip Mybpc1_2 at 0.692 is. The margin is thin (problem 2). |
| ed8-leiden-entropy | not_reproduced | Cell 56: ρ = 0.189, one-sided p = 0.138; p is 0.11–0.20 under the other four seed offsets. |
| fig5c-vip-mybpc1-rebound | blocked (methods_underspecified) | Cell 78: reading (a) holds (ρ = 0.356, p = 0.019); reading (b) does not (ρ = 0.067). |
| fig5d-sst-pvalb-calb2-firing | blocked (methods_underspecified) | Cell 80: reading (a) is positive (0.363). Reading (b) has p = 0.0498, but the Clopper-Pearson upper bound is 0.0512, so (b) fails. Seed-dependent (problem 4). |
| rnaseq-depth | reproduced | Cell 88: median exonic counts 1.28M, intronic 0.69M, mean detected genes 9,097 (from the paper's count tables). |
| ttype-qc-counts | reproduced | Cell 92: 78 / 14 / 5 / 1,232; QC pass/fail matches the paper's table for all 1,329 cells. |
| ed2-smartseq-similarity | blocked (data_missing) | Not run; the seven reference data sets were not loaded. |
| morph-reconstructions | blocked (data_missing) | Cell 90: the Brain Image Library timed out. The mini-atlas morphology table has 646 rows (cell 62), which supports the 646 count but was not used for the claim. |
| fig2-rrr | reproduced | Cell 84 (Methods' four log transforms): λ=0.5 gives R² 0.371, correlations 0.898/0.716/0.651, 24 genes; λ=0.45 gives 0.380/0.901/0.73/0.661. Stable across seeds. |
| ed5-rrr-ion-channels | reproduced | Cell 86: R² 0.339, correlations 0.866/0.699/0.569, 25 genes. |
| hold-time-yield | reproduced | Cell 60: Spearman −0.0123. |
| sst-pvalb-calb2-intermediate | reproduced | Cell 58: (a) 0.385 classed Pvalb and 0.577 Sst; (b) distances 1.11 and 1.13, both below 1.82. |
| chandelier-pvalb-vipr2 | blocked (data_missing) | Morphology only; the dandiset holds none. |
| fig3b-morph-depth | blocked (methods_underspecified) | The paper gives no measure. The mini-atlas morphology tables were loaded but not used for this claim. |
| ed5-rrr-morphology | blocked (methods_underspecified) | The paper gives no measure; not run. |
| l5-pvalb-martinotti-morphotypes | blocked (data_missing) | Morphology only. |
| link-cells | reproduced | 000035 cell 8: 185 of 185 match, with 100% agreement on t-type, layer and depth. |
| link-features | reproduced | 000035 cell 10: Spearman ρ ≥ 0.977 for all 17 features. |
| ed6-cohort | reproduced | 000035 cell 12: all counts exact; 185 cells with features, within the tolerance of 184. |
| ed6-stimulus-protocol | partially_reproduced | 000035 cell 14: 174 of 185 cells conform (94.1%); the rule needs 100% for reproduced and 90% for partial. |
| ed6-it-et-overlap | reproduced | 000035 cell 16: (a) ET→IT 0.75; (b) 0.33 and 0.50 in the two planes. |
| ed6-it-et-ap-threshold | reproduced | 000035 cell 18: p = 3.5e-4, rank 3. |
| ed6-sst-temperature | reproduced | 000035 cell 20: AP width and AP amplitude have the largest shifts; all six Spearman ρ > 0, median 0.929. |
| ed6-sst-transcriptomic-distance | reproduced | 000035 cell 22: r = 0.672, p = 9e-5, using 8 of 9 t-types (problem 1). |

### B. Problems

1. **[affects a conclusion]** In `mean_rna` (cells 64 and 66) and 000035 cell 22, Sst Pvalb Calb2 has 0 cells in the 10x reference subset, so it is dropped from every transcriptomic-distance analysis (fig4c, fig4b, ed7, ed6-sst-transcriptomic-distance).
   - With it dropped, fig4c has 49 t-types and 187 within-family pairs. Adding it back would add exactly 13 Sst pairs, giving 200, which is the paper's count; the claims file also says the code prints 50 t-types.
   - So the paper very likely had a reference profile for this type, and the notebook's handling of the reference (names or indices) drops it.
   - This t-type sits between Sst and Pvalb in both transcriptome and electrophysiology, so its 13 pairs could move r, which is now 0.51 against a lower bound of 0.54.
   - The notebook never checks the cluster size or whether the name appears under another label.
2. **[does not affect a conclusion]** fig5b (cell 54) depends on fixed settings. Under random_state 42 with n_init=10 it is reproduced, but:
   - Pvalb Vipr2_2 (0.449) is only just below the band top (0.460).
   - With seed claim+2000 the band top is 0.439, so Pvalb Vipr2_2 would be above it.
   - With n_init="auto", only 23% of t-types are above the band, which fails "many".

   The criterion fixes these settings, so the outcome stands, but it is fragile.
3. **[does not affect a conclusion]** In fig2-family-features reading (b) (cell 46, `grp5`), the 13 Sncg cells are pooled into the "excitatory" group instead of being left out. The medians barely move.
4. **[affects a conclusion]** fig5d (cell 80, `perm_p`): the outcome depends on the seed. Across five seeds, reading (b) gives p from 0.0477 to 0.0506. With seed +1000 the bound falls below 0.05, both readings hold, and the claim would be reproduced. With the claim seed it is blocked. The exact p over all 10.4M subsets is computable and would settle it, but the criterion only allows exact enumeration up to 1M subsets.
5. **[does not affect a conclusion]** fig1a: 76 instead of 77 t-types comes only from the one cell missing from the dandiset. The criterion doesn't say what follows (open question in the claims file); I scored it partial.
6. **[does not affect a conclusion]** Stimulus check (cell 26): 11% of files start at −100 pA and go to 1,480 pA over 80 sweeps. A possible +100 pA offset in the stored stimulus was never examined. Either way, the steps alone cap stimulus-protocol at partial.
7. **[does not affect a conclusion]** fig2-rrr and ed5 (cells 82–86):
   - Gene selection and standardization use all 1,219 cells before cross-validation, so test folds leak into the preprocessing. This is what the paper's code does.
   - glmnet is replaced by scikit-learn (`_glmnet_shim`). The objectives are equivalent, and the gene counts it selects (24–25) match the paper's.
8. **[does not affect a conclusion]** ed8 (`leiden_entropies`) reseeds numpy inside the t-type loop. Whether this matches the code's loop order was not shown, but all five seed offsets give p > 0.1.
9. **[does not affect a conclusion]** fig3d-morph-combined compares separability over different cell sets: 1,219 cells for ephys, 635 for morphology, 628 combined. The margins are large.
10. **[does not affect a conclusion]** Normalized depth from the table (µm/µm) and from the files' 4x fields differs by more than 0.01 in 322 cells, up to 0.443 (cell 28). fig1b, l45-it1-boundary and fig4d give the same outcomes under both sources.

Synthetic tests of `code_family`, `knn_predict` tie-breaking (the "low quality" label sorts last), `ephys_representation` (PC1 s.d. = 1) and `confusion` all behaved as the criteria specify.

I also queried the archive's API directly. Both dandisets hold only `*_icephys.nwb` files (1,328 and 185), with no morphology. The asset metadata has no sweep timing, which confirms the stimulus-protocol and morphology claims are blocked.

### C. What I could not check, and the output that would have let me

- **The 10x reference (problem 1):** per-cluster cell counts for each group, with Sst Pvalb Calb2 printed explicitly, and fig4c rerun with that type included if its cells sit under another label.
- **fig5d:** the exact p over all 10.4M subsets.
- **ed8 and fig5b:** the paper's code snippets for the Leiden loop order and the KMeans call, printed beside the notebook's versions.
- **The glmnet shim:** a direct comparison against glmnet on a small problem.
- **morph-reconstructions:** inhibitory and excitatory counts, and the t-type count, among the 646 rows of the mini-atlas morphology table.
- **The −100 pA files:** the raw stimulus trace and its baseline for one of them.
- **ed2-smartseq-similarity:** whether the Zenodo archive holds the seven reference data sets (a listing of the zip).

## End of run

18 turns, 5 minutes, $2.34 at API prices, result: success.
