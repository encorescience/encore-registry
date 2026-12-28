# vered-2026 · verifier-1 · run 52012425987

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c $(find . -name "*.ipynb" -o -name "*.py" -o -name "*.md" -o -name "*.y*ml" -o -name "*.txt"|grep -v '^./\.')
```

```
./robustness_vered_2026.ipynb
./paper/10.1002-mds.70348.txt
./paper/10.1002-mds.70348.supp-MDS-41-2107-s001.docx
./reproduce_vered_2026.ipynb
./subtypes.py
./vered-2026.yaml
./pdeeg.py
 73511 ./robustness_vered_2026.ipynb
 63446 ./paper/10.1002-mds.70348.txt
231454 ./reproduce_vered_2026.ipynb
 24133 ./subtypes.py
 64711 ./vered-2026.yaml
     0 ./pnpm-lock.yaml
 18041 ./pdeeg.py
475296 total
```

**Agent calls Bash**

```bash
sed -n 1,2000p vered-2026.yaml | head -c 65000
```

**Agent calls Bash**

```bash
cat pdeeg.py
```

```
"""Loading, preprocessing, features, clustering and tests for OPENNEURO:ds007526 (Vered et al. 2026).

Vered et al. (2026), Movement Disorders, doi:10.1002/mds.70348. The dataset holds raw 250 Hz EEG
(64 channels and the reference VREF) of 116 PD patients and 28 controls, seated and walking. Files
are streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from ("M1" to "M7" are the method notes in claims/vered-2026.yaml):

- Preprocessing (M1) follows the toolkit the paper links (github.com/RonMon1994/
  EEG-Preprocessing-Toolkit at ce58170: remove_chans.m, perform_ica.m,
  flag_and_remove_artifacts.m), written here in Python as MATLAB and EEGLAB cannot be locked:
  * `bandpass`: pop_eegfiltnew 0.5 to 40 Hz (firfilt: Hamming window, order 3.3 / df * fs with
    df = 0.5 Hz, cutoffs 0.25 and 40.25 Hz, zero phase, ends padded with the end value).
  * `bad_channels`: clean_channels.m of clean_rawdata at e8dc8c8 (the version before April 2024,
    the date of the toolkit's main.m), criteria 0.8 and 4, its defaults (5 s windows, 50 random
    subsets of a quarter of the channels, at most half of the recording bad, MATLAB's default
    random stream, which is numpy's RandomState(5489)).
  * `ica_clean`: extended infomax with stop 1e-10 and at most 512 steps, as runica, in MNE's
    implementation (its learning rate and block size), after reduction to the rank of the data as
    pop_runica does; random state 42 as in the toolkit. Components are labelled by ICLabel
[... 355 more lines not kept]
```

```
<persisted-output>
Output too large (63.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7d4fdf1f-b8c7-4539-b857-1c2e6d805d6d/tool-results/b0zrc8qkt.txt

Preview (first 2KB):
# Claims for Vered et al. (2026), "Electroencephalography-Based Clustering Reveals Robust
# Neurophysiological Subtypes in Parkinson's Disease", Movement Disorders,
# doi:10.1002/mds.70348, tested on OPENNEURO:ds007526.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record as open access JATS from Europe PMC (PMC13518290), in
# paper/10.1002-mds.70348.txt: abstract, Introduction, Methods, Results, Table 1, figure
# legends, Discussion and the text of the supplement (MDS-41-2107-s001.docx: Supplementary
# Clustering analysis, Tables S1 to S11, figure legends). No PDF was supplied, so the main
# figures (1 to 4) were not seen. Of the supplementary figures only Figure S7 was viewed. The
# plotted values of the others are not known here, and the meaning of the asterisks in Figures
# 4 and S8 is known only from their legends.
#
# Code read. Two repositories the paper links, neither cited at a commit.
# - github.com/DanielVered/EEG-based-PD-Subtyping at e8c6780629c56360123ce0f0dc44e7af41780667.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat subtypes.py
```

```
"""Clustering, robustness, clinical tests and claim outcomes for Vered et al. 2026 (see pdeeg.py).

"M1" to "M7" are the method notes in claims/vered-2026.yaml. The functions `outcome_*` apply the
criteria of that file to one set of cluster labels, so that the same rule is used for the labels of
random state 42, of other random states, and for the assignments the authors published.
"""

from __future__ import annotations

import itertools
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import DBSCAN, KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import (adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score,
                             silhouette_score)
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1002-mds.70348.txt | head -c 45000; mkdir -p $TMPDIR/s; cd $TMPDIR/s; unzip -qo paper/*.docx; ls -R word | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n#### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('>>OUT', ''.join(o['text']))
        elif 'data' in o:
            d=o['data']; print('>>DATA', ''.join(d.get('text/plain','')), [k for k in d])
        else: print('>>ERR',o)
E
python3 $TMPDIR/show.py reproduce_vered_2026.ipynb > $TMPDIR/a.txt; python3 $TMPDIR/show.py robustness_vered_2026.ipynb > $TMPDIR/b.txt; wc $TMPDIR/*.txt; head -c 48000 $TMPDIR/a.txt
```

```
<persisted-output>
Output too large (47KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7d4fdf1f-b8c7-4539-b857-1c2e6d805d6d/tool-results/bh9gwnfjc.txt

Preview (first 2KB):
  1493  12817 118854 /tmp/claude-1001/a.txt
   397   3992  28768 /tmp/claude-1001/b.txt
  1890  16809 147622 total

#### [0] markdown
# Reproducing Vered et al. (2026) from OPENNEURO:ds007526

Paper: Vered et al. (2026), Electroencephalography-Based Clustering Reveals Robust Neurophysiological Subtypes in
Parkinson's Disease, Movement Disorders, doi:10.1002/mds.70348. The claims come from `claims/vered-2026.yaml`, written
from the open access full text (Europe PMC), its supplement and the code the paper links.

Dataset: OPENNEURO:ds007526, version 1.0.2 (doi:10.18112/openneuro.ds007526.v1.0.2), raw 250 Hz EEG with 64 electrodes
of 116 patients (PD) and 28 healthy controls (HC), seated at rest and walking on a treadmill. The paper cites version
1.0.0. Version 1.0.2 is used because it is the newest published one and has the same EEG files and participants table
as 1.0.0 and 1.0.1; it adds two clinical tables under `sourcedata/`. Files are listed through the archive's API for this
version and each is read from the address of its stored object version, into memory.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "vered-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Vered et al. (2026), "Electroencephalography-Based Clustering Reveals Robust
2	# Neurophysiological Subtypes in Parkinson's Disease", Movement Disorders,
3	# doi:10.1002/mds.70348, tested on OPENNEURO:ds007526.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as open access JATS from Europe PMC (PMC13518290), in
8	# paper/10.1002-mds.70348.txt: abstract, Introduction, Methods, Results, Table 1, figure
9	# legends, Discussion and the text of the supplement (MDS-41-2107-s001.docx: Supplementary
10	# Clustering analysis, Tables S1 to S11, figure legends). No PDF was supplied, so the main
11	# figures (1 to 4) were not seen. Of the supplementary figures only Figure S7 was viewed. The
12	# plotted values of the others are not known here, and the meaning of the asterisks in Figures
13	# 4 and S8 is known only from their legends.
14	#
15	# Code read. Two repositories the paper links, neither cited at a commit.
16	# - github.com/DanielVered/EEG-based-PD-Subtyping at e8c6780629c56360123ce0f0dc44e7af41780667.
17	#   Read in full: README.md, EEGLABIO.py, ClusteringUtilz.py, requirements.txt, the parameter
18	#   file "EEG Data/EEGFeaturesParameters.txt" and the source cells of the three clustering
19	#   notebooks. FeatureExtraction.py was read except its classes for event-related and epoched
20	#   data. The repository also holds the paper's per-electrode feature table
[... 1245 more lines not kept]
```

**Agent calls Bash**

```bash
split -C 28000 $TMPDIR/a.txt $TMPDIR/a_; ls $TMPDIR; echo $TMPDIR
```

```
-home-runner-work--temp
-home-runner-work--temp-work
a.txt
a_aa
a_ab
a_ac
a_ad
a_ae
a_af
b.txt
bash-edit-diff
plugin-tool-staging
s
show.py
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-mds.70348.txt",
 "allow_large": true,
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a_aa"
}
```

```
1	
2	#### [0] markdown
3	# Reproducing Vered et al. (2026) from OPENNEURO:ds007526
4	
5	Paper: Vered et al. (2026), Electroencephalography-Based Clustering Reveals Robust Neurophysiological Subtypes in
6	Parkinson's Disease, Movement Disorders, doi:10.1002/mds.70348. The claims come from `claims/vered-2026.yaml`, written
7	from the open access full text (Europe PMC), its supplement and the code the paper links.
8	
9	Dataset: OPENNEURO:ds007526, version 1.0.2 (doi:10.18112/openneuro.ds007526.v1.0.2), raw 250 Hz EEG with 64 electrodes
10	of 116 patients (PD) and 28 healthy controls (HC), seated at rest and walking on a treadmill. The paper cites version
11	1.0.0. Version 1.0.2 is used because it is the newest published one and has the same EEG files and participants table
12	as 1.0.0 and 1.0.1; it adds two clinical tables under `sourcedata/`. Files are listed through the archive's API for this
13	version and each is read from the address of its stored object version, into memory.
14	
15	This notebook goes from the raw EEG to the clusters, their clinical and their EEG profiles. `robustness_vered_2026.ipynb` holds the analyses that
16	refit the models thousands of times.
17	
18	| Claim | Tested here |
19	|---|---|
20	| PD older than controls (`table1-pd-older`) | yes |
[... 396 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a_ab"
}
```

```
1	        b = int(np.nanargmax(mean))
2	        row = {"algorithm": key[0], "reduction": key[1], "K": key[2], "candidates": score.shape[1], "failed": int(np.isnan(mean).sum()),
3	               "best mean score": mean[b], "sd": score[:, b].std(), "best parameters": {k: (round(float(v), 10) if isinstance(v, float) else v) for k, v in plan[key][b].items()}}
4	        if key in res[0][1]:
5	            row["BIC of best"] = np.nanmean([r[1][key][b] for r in res])
6	        rows.append(row)
7	    return pd.DataFrame(rows)
8	
9	tuned = tune("umap-best-reduction")
10	print(minutes())
11	umap_only = [(a, "UMAP", k) for a in ("K-Means", "GMM") for k in (2, 3)]
12	tuned_extra = {e: tune("umap-best-reduction", e, umap_only, step=8) for e in (1000, 2000, 3000, 4000)}
13	print(minutes())
14	print(tuned.sort_values(["algorithm", "reduction", "K"]).to_string(index=False, max_colwidth=120))
15	>>OUT [60.9 min]
16	
17	>>OUT [64.7 min]
18	algorithm         reduction  K  candidates  failed  best mean score     sd                                                                                    best parameters  BIC of best
19	   DBSCAN               PCA  0         100       0           -1.000  0.000                                                                 {'pca': 0.7, 'eps': 13.8, 'ms': 7}          NaN
20	   DBSCAN PCA (code's grid)  0         100       0           -1.000  0.000                                                                {'pca': 0.8, 'eps': 18.8, 'ms': 14}          NaN
[... 439 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a_ac"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a_ad"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a_ae"
}
```

```
1	tests_eeg_author = st.readings(means, author_labels["K-Means"], controls)
2	def eeg_table(features, prefix=""):
3	    f = [prefix + x for x in features]
4	    print("Group means, random state 42:"); print(group[[(x, c) for c in st.CONDITIONS for x in f]].to_string())
5	    print("Group means, authors' assignments:"); print(group_author[[(x, c) for c in st.CONDITIONS for x in f]].to_string())
6	def worst(features):
7	    for who, t in (("random state 42", tests_eeg), ("authors' assignments", tests_eeg_author)):
8	        for k, v in t.items():
9	            if set(features) <= set(v.index.get_level_values(0)):
10	                print(f"  {who}, groups: {k[0]}, family: {k[1]}: largest corrected p {v.p_fdr[features].max():.2g}, eta squared {v.eta2[features].min():.2f} to {v.eta2[features].max():.2f}")
11	def tukey_eeg(f, c):
12	    g = [f"PD-{q}" for q in labels] + ["HC"] * len(controls)
13	    t = st.tukey(np.concatenate([means[(f, c)], controls[(f, c)]]), g)
14	    print(f"  Tukey {f}, {c}:", {k: f"{d:.3g} (p {p:.2g})" for k, (d, p) in t.items()})
15	fig, axes = plt.subplots(2, 4, figsize=(13, 5), sharex=True)
16	order = ["PD-0", "PD-1", "PD-2", "HC"]
17	g = np.array([f"PD-{q}" for q in labels])
18	for r, c in enumerate(st.CONDITIONS):
19	    for ax, b in zip(axes[r], pdeeg.BANDS):
20	        v = [means[(b, c)][g == k].dropna() for k in order[:3]] + [controls[(b, c)].dropna()]
[... 428 more lines not kept]
```

```
1	sub-144_task-rest 627e2b833ee660e34a12332f53638ceb4db27f82772e8eeb9eb68b1909941755; sub-144_task-walk 5be67fb26b58527a399ff8a4f18d907db4eb262513dab20db84848832be69cce; sub-143_task-rest 1ab36bb49c9e517c2bf10e1a20b709b795d0837aa6b3668970c483befee9ef9b; sub-143_task-walk af6a4e8c5bb05bf05621667a35111d757367d2e463841e48be37cc1fab067727; sub-142_task-rest e43ae210b5e9b95acfac20d8f7e42abdd0df105074662e0f6ff3e90ec39a174a; sub-142_task-walk 0c6a561144f0285b60c4289755fdf185c36c8df02703b65ed397078b18e057ee; sub-141_task-rest 9c0816ce29a7b21290c36759da55d217df600ceab6d4dd9a454eff88c09cd823; sub-141_task-walk 6d50752a665a2d3e2ba6512df089b5e0d807b814560bb8d026bff3972549d1c6; sub-140_task-rest b187aed532bd0c9c55f3525f455b4d65d5e637d006680df1c22812c785191125; sub-140_task-walk 33e200969999a21c643a1eba0596f772a559a5fa07ef066a56401df53df638c8; sub-139_task-rest c8944af1da45eab7f3d268cd5087e3a21e20011e282759b3a8087e3e75f8f9c2; sub-139_task-walk 7a9194585bb74997e21a06f2916c70dfd243e46fefe5dd8d022472ca8bf8ba8e; sub-138_task-rest 4bff8469ca5342c68bda95bdb9571ae4d0820fa315a8e03962eeb2d04a2b75a0; sub-138_task-walk 8a658bec79272c7cb5cb36c3fe6b423b5b7cab3ebf0e917c3bc7c68f178e1c78; sub-137_task-rest f423e3da4d7e294d1e0dfcd0be9edaaea68f2a59f72c55edc932be11f6d3c0d7; sub-137_task-walk afd1cb239df9e815a8342ef5352b4ac0694a048519d7b9ffdbd28169e9804af0; sub-136_task-rest 5a2c7193705c8b4e0ac3a4fd89f84dd640284fa2b17e11778ce402895da6d15b; sub-136_task-walk fa05bfb797410623754af51e6a498ccfd81241d260706e339b1f7fd1dffedade; sub-135_task-rest 22b52ea358d12b045b5192f5aa803ceb34ddb9062110c69f7ac6f5556c5effd9; sub-135_task-walk dcf7e6871c342a47e028b9ff018deafde8eb1f590cff2e46c72bf4334fb2a1c8; sub-134_task-rest b7ed68b29e6b724d18ea069377be1c4316ea30a0f3a20bf356d27e8f2fa1cf1b; sub-134_task-walk 6b9dde414206c239d176e03b5853a856191688ee2ea3faedf5d7c80e3f699443; sub-133_task-rest 4a3bc97c92ae941d023159f40aded2a4b54932b4d73e7923fc274a57c93c52f4; sub-133_task-walk 1a7cd6c458f701530bc6359a4d059e62a3b94dc514c5ec89
[... 56 more lines not kept]
```

```
1	  42, names by reading (b)   reproduced
2	  authors' assignments       reproduced
3	  random states 0 to 99     {'reproduced': 100}
4	
5	
6	#### [75] markdown
7	## figs7-aperiodic-complexity-global
8	
9	> The cluster differences in aperiodic exponent, LZC and PermEn are global, not tied to distinct scalp distributions.
10	
11	#### [76] code
12	for who, l in (("random state 42", labels), ("authors' assignments", author_labels["K-Means"])):
13	    r = {(f, c): st.map_agreement(table, l, patients, f, c) for f in ("exponent", "LZC", "PermEn") for c in st.CONDITIONS}
14	    print(who, "(regions of 13; smallest map correlation):", {f"{f} {c}": (a, round(b, 2)) for (f, c), (a, b) in r.items()}, "both hold for", sum(a >= 7 and b > 0 for a, b in r.values()), "of 6")
15	show("figs7-aperiodic-complexity-global")
16	>>OUT random state 42 (regions of 13; smallest map correlation): {'exponent sit': (13, 0.86), 'exponent walk': (13, 0.71), 'LZC sit': (13, 0.76), 'LZC walk': (11, 0.81), 'PermEn sit': (13, 0.92), 'PermEn walk': (13, 0.88)} both hold for 6 of 6
17	authors' assignments (regions of 13; smallest map correlation): {'exponent sit': (13, 0.86), 'exponent walk': (13, 0.79), 'LZC sit': (13, 0.79), 'LZC walk': (13, 0.83), 'PermEn sit': (12, 0.93), 'PermEn walk': (13, 0.9)} both hold for 6 of 6
18	
19	Outcome of the criterion for:
20	  random state 42            reproduced
[... 79 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt"
}
```

```
1	
2	#### [0] markdown
3	# Robustness of the clusters of Vered et al. (2026), from OPENNEURO:ds007526
4	
5	Paper: Vered et al. (2026), Movement Disorders, doi:10.1002/mds.70348. Dataset: OPENNEURO:ds007526, version 1.0.2
6	(doi:10.18112/openneuro.ds007526.v1.0.2), the newest published version, with the same EEG as the 1.0.0 the paper cites.
7	The claims come from `claims/vered-2026.yaml`, written from the open access full text, its supplement and the linked code.
8	
9	This notebook computes the features from the raw EEG again and tests the claims on validity, stability, agreement and
10	feature importance, which refit the final models many times. The other claims, the data checks and the summary of all
11	claims are in `reproduce_vered_2026.ipynb`.
12	
13	| Claim | Tested here |
14	|---|---|
15	| PD older than controls (`table1-pd-older`) | in the other notebook |
16	| PD worse on MoCA, CTT1 and CTT2 (`table1-pd-lower-cognition`) | in the other notebook |
17	| PD walk more slowly (`table1-pd-slower-gait`) | blocked: data missing |
18	| PD have higher MDS-UPDRS scores (`table1-pd-higher-updrs`) | in the other notebook |
19	| UMAP scores better than PCA or no reduction, for all three algorithms (`umap-best-reduction`) | in the other notebook |
20	| K-Means: three clusters best, sizes 41, 40, 35 (`kmeans-three-clusters`) | in the other notebook |
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gh && cd $TMPDIR/gh && B=https://raw.githubusercontent.com/DanielVered/EEG-based-PD-Subtyping/e8c6780629c56360123ce0f0dc44e7af41780667; for f in ClusteringUtilz.py README.md requirements.txt; do curl -sSfO $B/$f; done; wc -l *; grep -n "def \|^class" ClusteringUtilz.py; cat requirements.txt | head -40
cat > $TMPDIR/q.py <<'E'
import json,urllib.request
def q(s):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":s}).encode(),{"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
print([x['tag'] for x in q('{dataset(id:"ds007526"){snapshots{tag}}}')['data']['dataset']['snapshots']])
for tag in ("1.0.0","1.0.2"):
    fs=q('{snapshot(datasetId:"ds007526",tag:"%s"){files(recursive:true){filename size directory urls}}}'%tag)['data']['snapshot']['files']
    fs=[f for f in fs if not f['directory']]
    print(tag,len(fs),[(f['filename'],f['size']) for f in fs if not f['filename'].startswith('sub-')], {f['filename'].split('_')[-1] for f in fs if f['filename'].startswith('sub-')})
for f in fs:
    if f['filename'] in ('README.md','participants.json','CHANGES') : print('=====',f['filename']); print(urllib.request.urlopen(f['urls'][0]).read().decode()[:6000])
    if f['filename'].endswith('.tsv') and not f['filename'].startswith('sub-'):
        t=urllib.request.urlopen(f['urls'][0]).read().decode('utf-8-sig'); print('=====',f['filename'],len(t.splitlines())); print('\n'.join(t.splitlines()[:4]))
E
python3 -I $TMPDIR/q.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; python3 -I - <<'E'
import re
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:tr>','\n',x); x=re.sub(r'</w:p>(?! \|)','\n',x)
t=re.sub(r'<[^>]+>','',x)
t=re.sub(r'\n+( \| )',r'\1',t); t=re.sub(r'\n{2,}','\n',t)
print(t[:26000])
E
python3 -c "import umap,sklearn,mne,antropy;print('ok')"; python3 -c "import numpy,scipy,pandas,sklearn;print('ok2')"
```

```
1118 ClusteringUtilz.py
  151 README.md
   11 requirements.txt
 1280 total
33:class LeaveOneOutTrainEval(BaseCrossValidator):
37:    def get_n_splits(self, X=None, y=None, groups=None):
40:    def split(self, X, y=None, groups=None):
48:class IOUtilz:
50:    def read_clinical_features(path: str) -> pd.DataFrame:
62:class PreprocessUtilz:
64:    def normalize_col(col: pd.Series) -> float:
70:    def normalize_group_means(means: np.ndarray | pd.Series, ses: np.ndarray | pd.Series = None, 
99:    def _preprocess_pipeline(pipe, data: np.ndarray):
108:    def set_random_seeds(models: list, seed: int = None):
126:    def get_ylim(data: pd.DataFrame, feature_name: str, groupby: list[str], offset: bool = True
151:class TopoPlot:
152:    def __init__(self, data: pd.DataFrame, group_col: str, channel_col: str, feature_names: list[str], 
193:    def get_eeg_info(electrodes: np.ndarray | list, montage: str):
205:    def plot_topomap(self, features: pd.DataFrame, feature_name: str, ax, title: str = '', vlim: (float, float) = None):
234:    def plot_topomap_row(self, feature_name: str, display_name: str, group_names: bool = True, axes = None):
[... 213 more lines not kept]
```

```
Exit code 1

Supplementary Materials
Methods
Table S1: Mapping EEG electrodes into cortical brain regions | 
Region | Lateralization | Electrodes | Amount | 
Frontal | Right | F2, F4, F6, F8, F10
FC2, FC4, FC6
AF4, Fp2, FT8 | 11 |  | Midline | Fz, FCz, AFz | 3 |  | Left | F1, F3, F5, F7, F9
FC1, FC3, FC5
AF3, Fp1, FT7 | 11 | 
Central | Right | C2, C4, C6 | 3 |  | Left | C1, C3, C5 | 3 | 
Parietal | Right | P2, P4, P6, P8, P10
CP2, CP6, PO4 | 8 |  | Midline | Pz, POz | 2 |  | Left | P1, P3, P5, P7, P9
CP1, CP5, PO3 | 8 | 
Temporal | Right | T8, T10, TP8, TP10 | 4 |  | Left | T7, T9, TP7, TP9 | 4 | 
Occipital | Right | O2 | 1 |  | Midline | Oz | 1 |  | Left | O1 | 1 | 
Clustering Analysis
We compared the performance of nine clustering pipelines, each representing a combination of a clustering algorithm (K-Means, GMM, or DBSCAN) and a dimensionality reduction (DR) technique (vanilla, PCA, or UMAP). For each pipeline, hyperparameter tuning was executed using a Leave-One-Out (LOO) resampling approach, via a randomized search. The selection of optimal parameters relied on the silhouette score for K-Means and DBSCAN, and the log-likelihood for GMM. For the Silhouette Score calculation, the model was fitted and predicted on the same subsample during each validation step. Conversely, the Log-Likelihood was calculated by fitting the model on the subsample and then evaluating its prediction performance on the left-out subject. The complete range of hyperparameters considered for both the DR methods and the clustering algorithms is summarized in Tables S2 and S3, respectively. 
Table S2: Hyperparameter grid for dimensionality reduction models | 
[... 80 more lines not kept]
```

**Agent**

The archive check confirms that genetics, gait speed, CTT1 and serial-7 are not in the dataset. Next I'm comparing the helpers with the paper's own code and testing them on synthetic data.

**Agent calls Bash**

```bash
cd $TMPDIR/gh; sed -n 445,607p ClusteringUtilz.py; sed -n 960,1086p ClusteringUtilz.py; sed -n 97,125p ClusteringUtilz.py; sed -n 310,443p ClusteringUtilz.py
```

```
class ClusterEval:
    @staticmethod
    def get_intrinsic_metrics(data: np.ndarray, models: list, model_names: list[str]) -> pd.DataFrame:
        """
        Get intrinsic clustering metrics to evaluate the model.
        The metrics calculated are: silhouette score, Calniski-Harbasz index (CH) and Davies-Bouldin index (DBI).
        In addition, for the sake of DBSCAN evaluation, the function computes validity scores - defined by 
        wether there are more than 1 non-noise labels. For other models, you may ignore that.
        :return: a dataframe with the intrinsic metrics calculated for each model.
        """        
        n_models = len(models)
        loo = LeaveOneOut()
        
        test_shape = (n_models, data.shape[0])
        silhouette_scores = np.zeros(test_shape)
        CH_scores = np.zeros(test_shape)
        DBI_scores = np.zeros(test_shape)
        validity_scores = np.zeros(test_shape)
                
        for i, model in enumerate(models):
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 --version; python3 -m venv v && v/bin/pip -q install numpy pandas scipy scikit-learn==1.6.1 umap-learn==0.5.7 statsmodels antropy numba 2>&1 | tail -3; v/bin/python -c "import umap,sklearn,antropy;print(umap.__version__)"
curl -s "https://api.github.com/repos/DanielVered/EEG-based-PD-Subtyping/git/trees/e8c6780629c56360123ce0f0dc44e7af41780667?recursive=1" | grep '"path"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; W= nproc
(python3 -m venv v2 && v2/bin/pip -q install numpy pandas scipy scikit-learn==1.6.1 umap-learn==0.5.9.post2 statsmodels numba 2>&1 | grep -v notice | tail -2) &
curl -sSf -o gh/EEGFeatures.csv https://raw.githubusercontent.com/DanielVered/EEG-based-PD-Subtyping/e8c6780629c56360123ce0f0dc44e7af41780667/EEG%20Data/EEGFeatures.csv &
for m in Kmeans GMM DBSCAN; do curl -sSf -o gh/$m.csv https://raw.githubusercontent.com/DanielVered/EEG-based-PD-Subtyping/e8c6780629c56360123ce0f0dc44e7af41780667/Models/${m}_clusters.csv & done
cat > t1.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, antropy, scipy.signal, pdeeg
r=np.random.default_rng(0)
for n in (500,4000):
    x=np.cumsum(r.normal(size=n)) if n==500 else r.normal(size=n)
    s=(x>x.mean()).astype(int)
    print('LZ',pdeeg.lzc(x), antropy.lziv_complexity(s,normalize=True))
t=np.arange(250*60)/250
for f in (.1,.5,1,10,39,45,50):
    y=pdeeg.bandpass(np.sin(2*np.pi*f*t)[None]+3000)[0][5000:-5000]; print('bp',f,round(y.std()*2**.5,4),round(y.mean(),5))
# features on white noise: relative power by bandwidth
w=r.normal(size=(2,60000)); f,p=scipy.signal.welch(w,fs=250,nperseg=1000)
k=(f>4)&(f<40); print('n freq',k.sum(),f[k][[0,-1]])
E
cat > t2.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, subtypes as st
r=np.random.default_rng(0)
g=r.integers(0,3,116); L=r.normal(size=(3,182))*.5
X=L[g]+r.normal(size=(116,8))@r.normal(size=(8,182))*.5+r.normal(size=(116,182))*.5
const=np.full((116,0),0)
groups=[np.array([],int),np.array([0]),np.arange(13)]
o=np.array([st._importance_job((X,s,groups,[42,s])) for s in range(12)])
print('unpermuted / 1 col / 13 cols drop',o[...,0].mean(0),'ARI',o[...,1].mean(0))
m=st.umap_model((3,5),1).fit(st.prepare(X)); a=m.transform(st.prepare(X)); print('identical input returns embedding',np.allclose(a,m.embedding_))
Z=st.prepare(X).copy(); Z[0,0]+=1e-9; b=m.transform(Z)
from sklearn.cluster import KMeans; from sklearn.metrics import silhouette_score as S
km=KMeans(3,random_state=1).fit(m.embedding_); print('sil fit',S(m.embedding_,km.labels_),'sil after 1e-9 nudge',S(b,km.predict(b.astype(km.cluster_centers_.dtype))))
E
wait; ls -la gh; v/bin/python t1.py & v/bin/python t2.py & wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR
cat > prep.py <<'E'
import sys; sys.path.insert(0,'
import pandas as pd, pdeeg, subtypes as st, numpy as np
pdeeg.fetch=lambda u: open('gh/EEGFeatures.csv','rb').read()
t=pdeeg.published_features(); X=st.feature_matrix(t); X.to_pickle('X.pkl')
A={k:pd.read_csv(f'gh/{k}.csv').set_index('Subject').clusterID.reindex(X.index).values for k in('Kmeans','GMM','DBSCAN')}
pd.to_pickle(A,'A.pkl'); print(X.shape,int(X.isna().sum().sum()))
E
cat > t3.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np,pandas as pd,subtypes as st,umap
from sklearn.impute import KNNImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import adjusted_rand_score as ari
X=pd.read_pickle('X.pkl').values; A=pd.read_pickle('A.pkl')
P={'mean':st.prepare(X),'knn5':StandardScaler().fit_transform(KNNImputer(n_neighbors=5).fit_transform(X))}
for n,p in P.items():
  for s in (42,)+tuple(range(6)):
    a=st.umap_model((3,5),s).fit_transform(p); d=st.umap_model((6,18),s).fit_transform(p)
    k=st.cluster('K-Means',a,s); g=st.cluster('GMM',a,s); b=st.cluster('DBSCAN',d)
    print(umap.__version__,n,s,'KM',sorted(np.bincount(k)),round(ari(k,A['Kmeans']),2),'GMM',round(ari(g,A['GMM']),2),'DB',dict(zip(*[v.tolist() for v in np.unique(b,return_counts=True)])),flush=True)
E
cat > t4.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np,pandas as pd,subtypes as st
X=pd.read_pickle('X.pkl'); f,c,_=(X.columns.get_level_values(i) for i in range(3)); V=X.values
g=[np.array([0]),np.array([100])]+[np.flatnonzero((f==a)&(c==b)) for b in st.CONDITIONS for a in st.FEATURES]
from sklearn.cluster import KMeans; from sklearn.metrics import silhouette_score as S
o=[];n=[]
for s in range(10):
    o.append(st._importance_job((V,s,g,[42,s])))
    p=st.prepare(V); m=st.umap_model((3,5),s).fit(p); km=KMeans(3,random_state=s).fit(m.embedding_)
    e=m.transform(p+1e-4); n.append(S(m.embedding_,km.labels_)-S(e,km.predict(e.astype(km.cluster_centers_.dtype))))
print('drop with data only nudged by 1e-4:',np.mean(n)); print('drops 1col,1col,14 cells',np.array(o)[...,0].mean(0).round(4))
E
v/bin/python prep.py
timeout 280 v/bin/python t3.py & timeout 280 v2/bin/python t3.py & timeout 280 v/bin/python t4.py & wait
v/bin/python - <<'E'
import pandas as pd; X=pd.read_pickle('/tmp/claude-1001/X.pkl'); i=pd.Series(X.index); print('PDM ids',i.str.startswith('PDM').sum(),'PD ids',(~i.str.startswith('PDM')).sum())
E
```

```
(116, 182) 819
0.5.7 mean 42 KM [np.int64(37), np.int64(37), np.int64(42)] 0.85 GMM 0.62 DB {0: 116}
0.5.7 mean 0 KM [np.int64(36), np.int64(39), np.int64(41)] 0.81 GMM 0.63 DB {0: 116}
0.5.7 mean 1 KM [np.int64(31), np.int64(37), np.int64(48)] 0.66 GMM 0.47 DB {0: 116}
0.5.7 mean 2 KM [np.int64(37), np.int64(38), np.int64(41)] 0.81 GMM 0.7 DB {0: 116}
0.5.7 mean 3 KM [np.int64(24), np.int64(41), np.int64(51)] 0.52 GMM 0.42 DB {0: 116}
0.5.7 mean 4 KM [np.int64(35), np.int64(36), np.int64(45)] 0.77 GMM 0.7 DB {0: 116}
0.5.7 mean 5 KM [np.int64(36), np.int64(37), np.int64(43)] 0.81 GMM 0.65 DB {0: 116}
0.5.7 knn5 42 KM [np.int64(27), np.int64(38), np.int64(51)] 0.68 GMM 0.43 DB {0: 116}
0.5.7 knn5 0 KM [np.int64(32), np.int64(34), np.int64(50)] 0.58 GMM 0.63 DB {0: 116}
0.5.7 knn5 1 KM [np.int64(32), np.int64(38), np.int64(46)] 0.78 GMM 0.64 DB {0: 116}
0.5.7 knn5 2 KM [np.int64(33), np.int64(35), np.int64(48)] 0.68 GMM 0.53 DB {0: 116}
0.5.7 knn5 3 KM [np.int64(34), np.int64(36), np.int64(46)] 0.74 GMM 0.46 DB {0: 116}
0.5.7 knn5 4 KM [np.int64(29), np.int64(40), np.int64(47)] 0.76 GMM 0.58 DB {0: 116}
0.5.7 knn5 5 KM [np.int64(32), np.int64(40), np.int64(44)] 0.7 GMM 0.5 DB {0: 116}
0.5.9.post2 mean 42 KM [np.int64(37), np.int64(37), np.int64(42)] 0.85 GMM 0.62 DB {0: 116}
0.5.9.post2 mean 0 KM [np.int64(36), np.int64(39), np.int64(41)] 0.81 GMM 0.63 DB {0: 116}
0.5.9.post2 mean 1 KM [np.int64(31), np.int64(37), np.int64(48)] 0.66 GMM 0.47 DB {0: 116}
drop with data only nudged by 1e-4: 0.051560175
drops 1col,1col,14 cells [0.0504 0.0553 0.0802 0.0798 0.0734 0.0607 0.0495 0.0506 0.0574 0.0539
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR
cat > t5.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np,pandas as pd,subtypes as st
from sklearn.impute import KNNImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import adjusted_rand_score as ari
which,lo,hi=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
X=pd.read_pickle('X.pkl').values; A=pd.read_pickle('A.pkl')
p=st.prepare(X) if which=='mean' else StandardScaler().fit_transform(KNNImputer(n_neighbors=5).fit_transform(X))
o=[]
for s in range(lo,hi):
    e=st.umap_model((3,5),s).fit_transform(p); k=st.match_labels(st.cluster('K-Means',e,s),A['Kmeans']); g=st.cluster('GMM',e,s)
    o.append([ari(k,A['Kmeans']),ari(g,A['GMM'])]+[int((k==i).sum()) for i in range(3)])
np.save(f'r_{which}_{lo}.npy',o)
E
for w in mean knn; do for r in "0 50" "50 100"; do timeout 200 v/bin/python t5.py $w $r & done; done; wait
v/bin/python - <<'E'
import numpy as np,glob
for w in('mean','knn'):
    a=np.concatenate([np.load(f) for f in sorted(glob.glob(f'/tmp/claude-1001/r_{w}_*.npy'))]); z=a[:,2:]
    print(w,len(a),'median ARI KM,GMM',np.median(a[:,:2],0).round(3),'sizes 5/95',np.percentile(z,[5,95],axis=0).T.tolist(),'sizes in tol',int((abs(z-[41,40,35])<=[4.1,4,3.5]).all(1).sum()))
print('notebook: KM .63 GMM .39; [[30,59],[25,40],[28.95,47]]; 20 of 100')
E
```

```
mean 100 median ARI KM,GMM [0.775 0.558] sizes 5/95 [[39.0, 52.0], [22.95, 39.0], [33.0, 42.0]] sizes in tol 55
knn 100 median ARI KM,GMM [0.683 0.589] sizes 5/95 [[31.9, 49.0], [35.0, 51.05], [27.95, 35.0]] sizes in tol 1
notebook: KM .63 GMM .39; [[30,59],[25,40],[28.95,47]]; 20 of 100
Shell cwd was reset to
```

**Agent**

# Verifier report, round 1: vered-2026

**Independence caveat.** The author's conclusions were not fully removed. Summary tables with outcomes remain in `reproduce_vered_2026.ipynb` cell 82 and `robustness_vered_2026.ipynb` cell 24. I saw them while reading. The outcomes below come from applying the criteria to the printed numbers, but this round was not blind.

"Main" and "Rob" below are those two notebooks.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-pd-older | reproduced | 66.13 vs 60.82 years, p = 0.006 (FDR 0.012). Both means are in tolerance (Main 16). |
| table1-pd-lower-cognition | partially_reproduced | MoCA p = 0.0004 and CTT2 p = 0.004, with means in tolerance. CTT1 is absent, so two of three tests hold (Main 18). |
| table1-pd-slower-gait | blocked (data_missing) | There is no gait speed in the archive. |
| table1-pd-higher-updrs | reproduced | Both p < 1e-15 and all four means are in tolerance (Main 20). |
| umap-best-reduction | reproduced | UMAP beats PCA and vanilla for all three algorithms (Main 27). For DBSCAN this is only because the Euclidean PCA and vanilla searches found no valid solution (−1). The cosine vanilla variant (0.443) is above UMAP (0.435). |
| kmeans-three-clusters | not_reproduced | K 2 scores above K 3 (0.489 vs 0.422, and in all five seeds). Sizes are 38/38/40, and 40 exceeds the 38.5 limit (Main 29). |
| gmm-three-clusters | partially_reproduced | Three components score higher in the main search (−2.60 vs −4.71). Sizes 31/40/45 fail. This is fragile (B4). |
| dbscan-two-clusters | not_reproduced | One cluster of 116, in all 100 seeds (Main 33). |
| table-s5-kmeans-best-validity | partially_reproduced | K-Means ranks best. Silhouette 0.417 and DBI 0.872 are just outside tolerance (Rob 5). DBSCAN has no value, so the ranking is only against GMM. |
| kmeans-most-stable | not_reproduced | DBSCAN 0.998 is above K-Means 0.743 and GMM 0.623. The DBSCAN value comes from one-cluster fits (Rob 7, 9). |
| model-agreement | partially_reproduced | K-Means and GMM agree most, 0.640 and in tolerance. Both DBSCAN pairs are 0.000 (Rob 11). |
| clusters-same-age-sex | reproduced | Corrected p = 0.272 and 0.468 (Main 37). |
| clusters-same-disease-characteristics | reproduced | Corrected p = 0.184, 0.277 and 0.184 (Main 39). |
| clusters-same-motor-severity | reproduced | Smallest corrected p is 0.120. Part III has raw p = 0.030, and 32 of 100 seeds fail (Main 41). |
| clusters-same-gait-speed | blocked (data_missing) | No gait speed. |
| clusters-differ-moca | not_reproduced | Raw and corrected p = 0.061 at seed 42. This is seed-dependent: 67 of 100 seeds reproduce it, as do the authors' labels (Main 43). |
| clusters-differ-ctt1 | blocked (data_missing) | There is one CTT column, and it is CTT2. |
| clusters-differ-ctt2 | reproduced | Corrected p = 0.005. Means 113.9/139.5/96.4 are in tolerance (Main 45). |
| clusters-differ-serial7 | blocked (data_missing) | No serial-7 count. |
| pd2-best-cognition | blocked (data_missing) | Two of four measures exist, and PD-2 is best on both. Even "partial" needs three. |
| pd0-pd1-same-cognition-distinct-eeg | blocked (data_missing) | MoCA (p = 0.98) and CTT2 (p = 0.093) do not differ. All seven EEG features do in at least one condition. CTT1 and serial-7 are unknown. |
| genetic-composition-differs | blocked (data_missing) | No genotype. |
| lrrk2-highest-in-pd2 | blocked (data_missing) | No genotype. |
| gba1-comparable | blocked (data_missing) | No genotype. |
| relative-power-differs | reproduced | Largest corrected p is 1.8e-8 over all readings (Main 52). |
| fig2a-pd1-slowing | partially_reproduced | Theta is highest and beta lowest, but alpha is lowest in PD-0, under both readings (Main 54). |
| fig2a-pd2-alpha | reproduced | Relative alpha is highest (0.548). Theta 0.175 is below PD-1 and HC (Main 56). |
| fig2a-pd0-beta-gamma | partially_reproduced | Relative beta and gamma are highest, but theta 0.272 is above HC 0.188 (Main 58). |
| fig2b-walking-relative-beta | reproduced | 0.409 and 0.420 are above HC 0.357, and 0.266 is below (Main 60). |
| fig2b-walking-absolute-same | reproduced | Linear corrected p = 0.39 in all bands. The result is not robust (B3). |
| fig3-power-shifts-global | partially_reproduced | 7 of 8 combinations hold. Theta at rest has a map correlation of −0.07 (Main 64). |
| exponent-differs | partially_reproduced | Corrected p < 1e-13, but PD-0 walking (0.328) is below the 0.333 limit (Main 66). |
| exponent-pd0-below-hc | reproduced | PD-0 is below HC in both conditions. PD-2 is not significantly below (p = 0.98 and 0.64). HC means are in tolerance (Main 68). |
| complexity-differs | reproduced | Largest corrected p is 4.5e-6 (Main 70). |
| complexity-order | reproduced | The order holds in 4 of 4 cases and all 12 means are in tolerance. 27 of 100 seeds fall short (Main 72). |
| complexity-effect-smaller-walking | reproduced | Eta squared falls from 0.434 to 0.206 (LZC) and from 0.586 to 0.466 (PermEn) (Main 74). |
| figs7-aperiodic-complexity-global | reproduced | 6 of 6 combinations hold (Main 76). |
| importance-higher-sitting | partially_reproduced | 0.0509 is above 0.0439, but both are out of tolerance (Rob 15). |
| importance-stability-similar | partially_reproduced | ARI 0.796 and 0.807 differ by 0.011, but both are out of tolerance (Rob 17). |
| importance-order-sitting | partially_reproduced | Gamma is third and beta fifth. The exponent is last at seed 42, but only in 2 of 5 seeds (Rob 19). |
| importance-order-walking | partially_reproduced | Beta is first, but PermEn edges out theta by 0.0002 (standard error about 0.002). The other four seeds meet the full criterion (Rob 21). |
| importance-same-across-regions | reproduced | SD is 0.00049 under reading (a). The test has little meaning here (B2). |
| gmm-clinical-profile | blocked (data_missing) | MoCA and CTT2 differ (both 0.012), and nothing else available does. The criterion also needs genetics and gait speed. |
| dbscan-clinical-profile | not_reproduced | See B1. |
| gmm-neurophysiology | reproduced | The order holds in both conditions (Main 78). |
| dbscan-neurophysiology | not_reproduced | There is only one cluster, so nothing to compare (Main 80). |

## B. Problems

1. **[affects a conclusion] `dbscan-clinical-profile` should not be "blocked"** (Main 0, 47).
   - The recomputed DBSCAN model gives one cluster in every seed, so none of the tests can be run. Both "reproduced" and "partially reproduced" are out of reach whatever data are missing.
   - `dbscan-neurophysiology` fails for the same reason and is scored not_reproduced. The two should be treated alike.

2. **[affects a conclusion] Permutation importance is dominated by a constant offset, and this is not disclosed** (`_importance_job`; Rob 13–23).
   - UMAP returns its stored embedding for the original data but re-projects any changed data. Re-projection alone costs silhouette.
   - I tested this on the authors' published feature table with 10 seeds. Shifting the standardised matrix by 0.0001, with nothing permuted, gave a drop of 0.052.
   - The notebook shows the same sign. Permuting one column costs 0.0465 on average, while permuting 13 costs 0.0439 (walking) to 0.0509 (rest).
   - The helper follows the authors' function, so this is a limit of the paper's method, not a coding error. The rest-against-walking order is unaffected.
   - The absolute drops, and so the tolerance checks, mostly reflect the offset. Walking features may have almost no importance. The evenness across regions is close to guaranteed. The conclusions must say this.

3. **[affects a conclusion] `fig2b-walking-absolute-same` holds only because of outliers** (Main 62).
   - Three patients have walking power 50 to 70,000 times the median, which leaves the linear ANOVA with almost no power.
   - On a log scale, theta and alpha differ (both 0.039; 0.003 and 0.009 with the authors' labels). Without the top six patients, gamma differs (0.005).
   - The criterion makes linear the main result, so the outcome stands. It should be reported as not robust.

4. **[affects a conclusion] The GMM choice of three components is not stable** (Main 25, 31).
   - The winning score is −2.60 with an SD of 23.9 over patients, against −4.71 for two components.
   - Two components win in three of the four extra seeds. Those seeds use only every eighth patient.
   - "Partially reproduced" rests on this one comparison.

5. **[does not affect a conclusion, if the supplied helper is what ran] The text misstates the imputation** (Main 21).
   - It says missing values are imputed "from the five nearest patients". `prepare` uses the column mean, as M3 and the paper require. The text must be corrected.
   - The choice matters. On the published table, median K-Means ARI with the authors' labels was 0.78 with the mean and 0.68 with five neighbours.
   - The notebook's PD-1 size range (25 to 40) resembles my mean-imputation runs (23 to 39) more than the neighbour runs (35 to 51). That is suggestive, not proof.

6. **[does not affect a conclusion] Only one UMAP version was run, although the paper leaves it open** (Main 21).
   - I ran 0.5.7 and 0.5.9.post2 on the published table with seven seeds. Cluster sizes and ARIs were identical, and DBSCAN gave one cluster every time.
   - Older versions remain untested, and all the DBSCAN failures depend on this assumption.

7. **[does not affect a conclusion] DBSCAN got 5 trials per subsample, not the 50 the criterion asks for** (Rob 6, 7). This is disclosed. The standard error is 0.002 and the fits are degenerate.

8. **[does not affect a conclusion] Seed 42 is unrepresentative for some claims.**
   - MoCA fails at seed 42 but passes in 67 of 100 seeds. `importance-order-walking` is partial at seed 42 but passes in the other four.
   - The claims file fixes seed 42, so the outcomes stand. The conclusions should state the spread.

**Checks that passed**
- The LZC helper equals antropy on two synthetic signals, and the band-pass gains are correct.
- The naming table matches Tables S9 to S11.
- The importance, stability and statistics helpers follow the authors' code.
- Recomputed features correlate at 0.995 or more per participant with the authors' table.
- There is no train/test leakage where a held-out score is used (GMM).
- I found no place where the claims file misreads the paper.

**Archive check for blocked claims**
- I queried the file lists of 1.0.0 and 1.0.2, and read the README, `participants.json` and the headers of the three clinical tables in 1.0.2.
- None holds genotype, gait speed, CTT1 or serial-7. The longitudinal table has only UPDRS, MoCA and LEDD.
- The "PDM" ID prefix cannot stand in for mutation status: 85 patients have it, against 43 carriers.
- The testable parts of the blocked claims are already shown in Main 47.

## C. What I could not check

- **Which imputation ran.** Printing the imputer, or a hash of the prepared matrix and of `subtypes.py`, would settle B5.
- **The true size of the importance values.** A no-permutation control (original data with a negligible shift, passed through `transform`), and drops with that control subtracted, would settle B2.
- **GMM selection.** The four extra seeds on all 116 patients, plus the median left-out log-likelihood, would settle B4.
- **The UMAP version inference.** The notebook says the authors' model files were inspected elsewhere. Printing their attribute list would let a reader confirm 0.5.7.
- **ICA and ICLabel in Python against EEGLAB.** I did not test these steps. The only evidence is the agreement with the authors' feature table.
- **Main Figures 1 to 4.** They were not supplied, so claims read from them rest on the text and legends.

## End of run

23 turns, 6 minutes, $2.08 at API prices, result: success.
