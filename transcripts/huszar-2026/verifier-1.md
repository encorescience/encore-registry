# huszar-2026 · verifier-1 · run 51816139115

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -80; wc -c paper/* *.py *.y* *.ipynb docs/* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p huszar-2026.yaml
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d5159e32-1043-4e2a-af79-30ec0ca092b8/tool-results/b9agc6xqv.txt

Preview (first 2KB):
# Claims for Huszar, Kirsanov et al. (2026), Neuron, "Developmentally defined subcircuits in the
# hippocampus support spatial learning", doi:10.1016/j.neuron.2026.07.023; its data are in
# DANDI:001880.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did not look at the
# dandiset's data or files; only its title and description on the archive were read ("Simultaneous
# electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward
# association task").
#
# Text read. The full text in PubMed Central (PMC13573635, JATS XML flattened), stored as the
# version of record; its own notice says it is the accepted, unedited manuscript. It holds the
# Summary, Results, Discussion, STAR Methods, the legends of Figures 1 to 8 and the key resources
# table. NOT READ, because not supplied: the supplement (Figures S1 to S8 and their legends; only
# their titles are in the text) and any image of the main figures (no PDF). The main findings rest
# on the main text and Methods. The claims whose id starts with "figs" rest on the Results
# sentences that cite the supplementary panels; their numbers, tests and panel-level choices are
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '421,$p' huszar-2026.yaml
```

```
<persisted-output>
Output too large (42.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d5159e32-1043-4e2a-af79-30ec0ca092b8/tool-results/bvmrnot92.txt

Preview (first 2KB):
  depends_on:
  - fig3a-new-old-subspaces
  criterion: Mean z (M6) per session near and far from the upcoming reward in Learning (M7). Reproduced
    when the mean paired difference, near minus far, is above zero (M10).
- id: fig4d-backward-shift
  statement: With learning, new-subspace patterns appear at progressively greater distances from the
    reward.
  source: Figure 4D; Results, paragraph 5
  quote: With learning, these patterns occurred at progressively greater distances from rewards, reflecting
    a predictive backward shift in the expression of the new subspace
  depends_on:
  - fig3a-new-old-subspaces
  criterion: z as a function of distance (M7) and learning trial (1-30), averaged over sessions. The
    paper reports no test or measure for the shift, only the map and an ANOVA without interaction
    (fig4d-no-interaction). Readings, (a) the farthest distance bin with mean z above zero, in the
    map averaged over sessions, correlates positively with trial (Spearman, p < 0.05); (b) mean z
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "huszar-2026.yaml",
 "limit": 700,
 "allow_large": true
}
```

```
1	# Claims for Huszar, Kirsanov et al. (2026), Neuron, "Developmentally defined subcircuits in the
2	# hippocampus support spatial learning", doi:10.1016/j.neuron.2026.07.023; its data are in
3	# DANDI:001880.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did not look at the
6	# dandiset's data or files; only its title and description on the archive were read ("Simultaneous
7	# electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward
8	# association task").
9	#
10	# Text read. The full text in PubMed Central (PMC13573635, JATS XML flattened), stored as the
11	# version of record; its own notice says it is the accepted, unedited manuscript. It holds the
12	# Summary, Results, Discussion, STAR Methods, the legends of Figures 1 to 8 and the key resources
13	# table. NOT READ, because not supplied: the supplement (Figures S1 to S8 and their legends; only
14	# their titles are in the text) and any image of the main figures (no PDF). The main findings rest
15	# on the main text and Methods. The claims whose id starts with "figs" rest on the Results
16	# sentences that cite the supplementary panels; their numbers, tests and panel-level choices are
17	# not known here, and each such claim says so. The significance marks and effect sizes printed
18	# only inside the main panels are not known either.
19	#
20	# Code read. github.com/rhuszar/optotag_ca1ca3, commit 4417252309eb1a858834fd1bebf4cbe5f4266f9e
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "huszar-2026.yaml",
 "offset": 701,
 "allow_large": true
}
```

```
701	  depends_on:
702	  - fig3a-new-old-subspaces
703	  criterion: Correlations of importance weights of the new-subspace decoder (M9), over pairs of all
704	    regions, in the last decile of z as the Methods say; the result over all test bins, as the Results
705	    say, is shown beside it. Reproduced when the SBD minus DBD mean difference is above zero (M2, M10).
706	- id: figs6b-no-difference-old
707	  statement: Importance-weight correlations in the old-subspace decoders do not differ between same-
708	    and different-birthdate pairs.
709	  source: Results, paragraph 11 (Figure S6B)
710	  quote: found no difference in the importance-weight correlations between SBD and DBD cell pairs
711	  depends_on:
712	  - fig3a-new-old-subspaces
713	  criterion: The supplementary panel and its legend were not supplied, so its test and numbers are
714	    not known. A claim of absence, judged by the test of fig6a-sbd-coordinated-new on the old-subspace
715	    decoder and the first decile of z (M9). Reproduced when the interval of the SBD minus DBD difference
716	    includes zero.
717	- id: figs6cd-similar-loadings
718	  statement: Same-birthdate cells have similar loadings on the new and old components and similar
719	    pairwise correlations in the two reprojected activities.
720	  source: Results, paragraph 11 (Figure S6C-D)
[... 446 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "cheeseboard.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for DANDI:001880 (Huszar, Kirsanov et al. 2026), CA1 and CA3 recordings on a cheeseboard maze.
2	
3	Where the parameters come from. "M1" to "M16" are the method notes at the head of claims/huszar-2026.yaml, which cite
4	the paper's STAR Methods and its code (github.com/rhuszar/optotag_ca1ca3 at 4417252). Details those notes lack are
5	marked here with the passage they were taken from, as an assumption, or as a standard choice.
6	"""
7	import json
8	import os
9	import urllib.request
10	
11	for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
12	    os.environ.setdefault(_v, "1")
13	
14	import h5py
15	import numba as nb
16	import numpy as np
17	import remfile
18	import scipy.linalg as sla
19	from scipy import stats
20	from scipy.optimize import minimize
[... 1300 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys,re
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n#### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--OUT',o['output_type'],list(o.get('data',{}).keys())); print(''.join(t)[:12000])
E
mkdir -p $TMPDIR/o; for n in alternation decoders subspaces_and_interneurons; do python3 $TMPDIR/d.py $n.ipynb > $TMPDIR/o/$n.txt; done; wc $TMPDIR/o/*; echo $TMPDIR
```

```
152   3087  20148 /tmp/claude-1001/o/alternation.txt
   552   6350  44607 /tmp/claude-1001/o/decoders.txt
  1844  19668 138129 /tmp/claude-1001/o/subspaces_and_interneurons.txt
  2548  29105 202884 total
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/subspaces_and_interneurons.txt",
 "limit": 900,
 "allow_large": true
}
```

```
1	
2	#### [0] markdown
3	# Reproducing Huszar, Kirsanov et al. (2026): birthdate, contrastive subspaces and interneurons
4	
5	Paper: Huszar R, Kirsanov et al. (2026). Developmentally defined subcircuits in the hippocampus support spatial learning. *Neuron*. [doi:10.1016/j.neuron.2026.07.023](https://doi.org/10.1016/j.neuron.2026.07.023). The claims were written from the full text in PubMed Central (PMC13573635), the accepted manuscript, without the supplement or the figure images. Methods common to the claims are cited as M1 to M16 (header of `claims/huszar-2026.yaml`).
6	
7	Dataset: [DANDI:001880](https://dandiarchive.org/dandiset/001880/0.261007.1849), version 0.261007.1849, 42 sessions of 8 mice. The paper cites no version. This is the only published one, and the draft holds the same files.
8	
9	This notebook covers Figures 1 to 4 and 7 with their supplements. `decoders.ipynb` covers Figures 5 and 6, and `alternation.ipynb` the alternation task.
10	
11	The analysis code is in `cheeseboard.py`. Details the Methods leave open follow the paper's code (github.com/rhuszar/optotag_ca1ca3 at 4417252), gcPCA.m 4.1 (github.com/SjulsonLab/generalized_contrastive_PCA at 23aa41d) and buzcode (github.com/buzsakilab/buzcode at e615663).
12	
13	Random numbers start from `zlib.crc32(b"huszar-2026/<claim id>")`. Each outcome is the one under that seed; the cells print the outcomes under it and four more (+1000 to +4000). Intervals are 95% percentile intervals of 5000 bootstrap resamples (M10).
14	
15	SBD and DBD are pairs of the same and of different birthdate (M2). The new and old subspaces are those of Rest 2 and Rest 1, and z is positive when the new one explains more of the activity (M5, M6).
16	
17	| Claim | Status |
18	|---|---|
19	| cell-counts | tested |
20	| light-responsive-counts | tested |
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/subspaces_and_interneurons.txt",
 "offset": 901,
 "allow_large": true
}
```

```
901	day = [datetime.datetime.strptime(r["id"][-6:], "%y%m%d") for r in R]
902	CON = [(i, j) for i in range(len(R)) for j in range(len(R)) if mouse[i] == mouse[j] and (day[j] - day[i]).days == 1]
903	near = lambda xy, rew: (np.min([np.linalg.norm(xy - w, axis=1) for w in rew], axis=0) < 10).sum() / 30 if len(xy) else 0.0
904	prev = np.array([near(R[j]["probe1_xy"], R[i]["rew"]) - near(R[i]["probe1_xy"], R[i]["rew"]) for i, j in CON])
905	print(len(CON), "pairs of consecutive days:", [(R[i]["id"][-8:], R[j]["id"][-6:], round(p, 1)) for (i, j), p in zip(CON, prev)])
906	for k in range(5):
907	    B = boot(prev, rng(c, k)); res.append(2 if sign(B) == 1 else 0)
908	    if k == 0: print("time near the day n locations (s), Probe 1 of day n + 1 minus Probe 1 of day n:", show(B), "; above zero", int((prev > 0).sum()))
909	verdict(c, res)
910	--OUT stream []
911	13 pairs of consecutive days: [('1_231218', '231219', 1.7), ('2_221102', '221103', -3.1), ('2_221105', '221106', 2.5), ('3_221206', '221207', 7.6), ('3_221207', '221208', 5.7), ('6_230302', '230303', 10.6), ('6_230327', '230328', -1.0), ('6_230328', '230329', 2.1), ('6_230329', '230330', 0.7), ('7_230826', '230827', -6.4), ('7_230829', '230830', 2.3), ('7_230830', '230831', -0.8), ('1_220808', '220809', -0.3)]
912	time near the day n locations (s), Probe 1 of day n + 1 minus Probe 1 of day n: 1.677 [-0.6617, 4.049], 92.5% of resamples on one side, n=13 ; above zero 8
913	
914	Outcome under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
915	
916	
917	#### [39] markdown
918	## fig3a-new-old-subspaces
919	
920	> which revealed two distinct subspaces. One subspace emerged exclusively during SPW-Rs of Rest 2 (we refer to it as “new”) and was absent during Rest 1 SPW-Rs, while the second subspace (termed “old”) was principally expressed during SPW-Rs of Rest 1
[... 925 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/decoders.txt",
 "allow_large": true
}
```

```
1	
2	#### [0] markdown
3	# Reproducing Huszar, Kirsanov et al. (2026): position decoders and importance weights
4	
5	Paper: Huszar R, Kirsanov et al. (2026). Developmentally defined subcircuits in the hippocampus support spatial learning. *Neuron*. [doi:10.1016/j.neuron.2026.07.023](https://doi.org/10.1016/j.neuron.2026.07.023). The claims were written from the full text in PubMed Central (PMC13573635), the accepted manuscript, without the supplement or the figure images. Methods common to the claims are cited as M1 to M16 (header of `claims/huszar-2026.yaml`).
6	
7	Dataset: [DANDI:001880](https://dandiarchive.org/dandiset/001880/0.261007.1849), version 0.261007.1849, 42 sessions of 8 mice. The paper cites no version. This is the only published one, and the draft holds the same files.
8	
9	The analysis code is in `cheeseboard.py`. Details the Methods leave open follow the paper's code (github.com/rhuszar/optotag_ca1ca3 at 4417252), gcPCA.m 4.1 (github.com/SjulsonLab/generalized_contrastive_PCA at 23aa41d) and buzcode (github.com/buzsakilab/buzcode at e615663).
10	
11	Gaussian process decoders of position (M8) are trained on activity reconstructed from the new, old and PCA subspaces, and the importance weight of a cell is the absolute value of its integrated gradients (M9). The integral along the path is computed exactly.
12	
13	Random numbers start from `zlib.crc32(b"huszar-2026/<claim id>")`. Each outcome is the one under that seed; the cells print the outcomes under it and four more (+1000 to +4000). Intervals are 95% percentile intervals of 5000 bootstrap resamples (M10). The five seeds of the decoder claims share the decoder's draws; seeds two to five use 30 identity shuffles in place of 100, 5 per number of cells in place of 10, and 1000 resamples in fig6b, to save time.
14	
15	| Claim | Status |
16	|---|---|
17	| figs5a-pca-decodes-better | tested |
18	| fig5c-new-decoder-near-reward | tested |
19	| fig5d-no-interaction | tested |
20	| fig6a-sbd-coordinated-ne
[... 533 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/alternation.txt",
 "allow_large": true
}
```

```
1	
2	#### [0] markdown
3	# Reproducing Huszar, Kirsanov et al. (2026): the spatial alternation task
4	
5	Paper: Huszar R, Kirsanov et al. (2026). Developmentally defined subcircuits in the hippocampus support spatial learning. *Neuron*. [doi:10.1016/j.neuron.2026.07.023](https://doi.org/10.1016/j.neuron.2026.07.023). The claims were written from the full text in PubMed Central (PMC13573635), the accepted manuscript, without the supplement or the figure images. Methods common to the claims are cited as M1 to M16 (header of `claims/huszar-2026.yaml`).
6	
7	Dataset: [DANDI:000552](https://dandiarchive.org/dandiset/000552/0.261113.1035), version 0.261113.1035, the latest published. It is the NWB copy of the recordings of Huszar et al. (2022), [doi:10.1038/s41593-022-01138-x](https://doi.org/10.1038/s41593-022-01138-x), which the paper takes from Zenodo record 14248902. The Zenodo record holds 46 GB of zip files; the NWB files can be streamed in part. The rest of the entry uses DANDI:001880.
8	
9	The analysis code is in `cheeseboard.py`. Details the Methods leave open follow the paper's code (github.com/rhuszar/optotag_ca1ca3 at 4417252), gcPCA.m 4.1 (github.com/SjulsonLab/generalized_contrastive_PCA at 23aa41d) and buzcode (github.com/buzsakilab/buzcode at e615663).
10	
11	Random numbers start from `zlib.crc32(b"huszar-2026/<claim id>")`. Each outcome is the one under that seed; the cells print the outcomes under it and four more (+1000 to +4000). Intervals are 95% percentile intervals of 5000 bootstrap resamples (M10).
12	
13	Rest 1 and Rest 2 are the home cage periods just before and after the first run of the alternation task in the familiar maze. Subspaces and z are as in the first notebook (M5, M6).
14	
15	| Claim | Status |
16	|---|---|
17	| figs4d-alternation-grows | tested |
18	| figs4e-alternation-no-distance | tested |
19	
20	#### [1] code
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; fold -s -w 1000 paper/*.txt > $TMPDIR/p.txt; wc -l $TMPDIR/p.txt; grep -n "STAR\|Star Methods\|METHOD DETAILS\|Method details\|QUANTIFICATION" $TMPDIR/p.txt | cut -c1-120
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2026.07.023.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The notebook, helper module, claims file and paper are read. Next I'm testing the helper functions on synthetic inputs and querying the archive.

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in ['numpy','scipy','numba','h5py','remfile','sklearn','joblib']:
    try: print(m, importlib.import_module(m).__version__)
    except Exception as e: print(m,'ERR',e)"; python3 --version
grep -oE "bins= *[0-9]+ test= *[0-9]+" $TMPDIR/o/decoders.txt | python3 -c "
import sys,re,statistics as s
t=[[int(x) for x in re.findall(r'\d+',l)] for l in sys.stdin];te=[a[1]/1800 for a in t]
print(len(t),'mean test min',s.mean(te),'sem',s.stdev(te)/len(te)**.5,'median',s.median(te))"
```

```
numpy ERR No module named 'numpy'
scipy ERR No module named 'scipy'
numba ERR No module named 'numba'
h5py ERR No module named 'h5py'
remfile ERR No module named 'remfile'
sklearn ERR No module named 'sklearn'
joblib ERR No module named 'joblib'
Python 3.13.18
42 mean test min 7.331494708994709 sem 0.3443145142525143 median 6.8741666666666665
```

**Agent calls Bash**

```bash
cat > $TMPDIR/api.py <<'E'
import json,urllib.request as u,collections
B="https://api.dandiarchive.org/api/dandisets/"
g=lambda x: json.load(u.urlopen(x,timeout=60))
for d,v in (("001880","0.261007.1849"),("000552","0.261113.1035")):
    print("==",d,[(x["version"],x["asset_count"],x["status"]) for x in g(B+d+"/versions/")["results"]])
    r=[];url=f"{B}{d}/versions/{v}/assets/?page_size=500"
    while url: j=g(url); r+=j["results"]; url=j["next"]
    print(len(r),"assets", sum(a["size"] for a in r)/1e9,"GB", collections.Counter(a["path"].split("_")[-1] for a in r))
    print(collections.Counter(a["path"].split("/")[0] for a in r))
    print([a["path"] for a in r][:4])
    m=g(f"{B}{d}/versions/{v}/"); print(m.get("description","")[:2500]); print(m["assetsSummary"].get("variableMeasured"),m.get("relatedResource"))
    vm=collections.Counter()
    for a in r[:60] if d=="001880" else r[:3]:
        k=g(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/"); vm.update(x["value"] if isinstance(x,dict) else x for x in k.get("variableMeasured",[]))
    print(vm); 
E
python3 -I $TMPDIR/api.py
```

```
== 001880 [('draft', 42, 'Published'), ('0.261007.1849', 42, 'Valid')]
42 assets 6.515081334 GB Counter({'behavior+ecephys.nwb': 42})
Counter({'sub-iuvE14-cagCre-ef1aDIOchr2-6': 7, 'sub-iuvE15-camkiiCre-cagDIOchr2-1': 7, 'sub-iuvE14-cagCre-ef1aDIOchr2-3': 6, 'sub-iuvE14-cagCre-ef1aDIOchr2-2': 5, 'sub-iuvE14-cagCre-ef1aDIOchr2-7': 5, 'sub-E14-tbr2Cre-Ai32-1': 4, 'sub-iuvE14-cagCre-ef1aDIOchr2-5': 4, 'sub-iuvE14-cagCre-ef1aDIOchr2-8': 4})
['sub-iuvE14-cagCre-ef1aDIOchr2-2/sub-iuvE14-cagCre-ef1aDIOchr2-2_ses-iuvE14-cagCre-ef1aDIOchr2-2-221103_behavior+ecephys.nwb', 'sub-iuvE14-cagCre-ef1aDIOchr2-2/sub-iuvE14-cagCre-ef1aDIOchr2-2_ses-iuvE14-cagCre-ef1aDIOchr2-2-221102_behavior+ecephys.nwb', 'sub-E14-tbr2Cre-Ai32-1/sub-E14-tbr2Cre-Ai32-1_ses-E14-tbr2Cre-Ai32-1-231222_behavior+ecephys.nwb', 'sub-E14-tbr2Cre-Ai32-1/sub-E14-tbr2Cre-Ai32-1_ses-E14-tbr2Cre-Ai32-1-231215_behavior+ecephys.nwb']
Simultaneous electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward association task.
['ProcessingModule', 'SpatialSeries', 'ElectrodeGroup', 'Units', 'Position'] None
Counter({'ProcessingModule': 42, 'SpatialSeries': 42, 'ElectrodeGroup': 42, 'Units': 42, 'Position': 42})
== 000552 [('draft', 115, 'Published'), ('0.230630.2304', 117, 'Valid'), ('0.261113.1035', 115, 'Valid')]
115 assets 1800.779071743 GB Counter({'behavior+ecephys.nwb': 104, 'ecephys.nwb': 11})
Counter({'sub-e13-1m1': 12, 'sub-e14-1m1': 12, 'sub-e13-16f1': 9, 'sub-e16-1f1': 9, 'sub-e14-2m3': 8, 'sub-e13-26m1': 7, 'sub-e15-10m1': 7, 'sub-e15-13f1': 7, 'sub-e15-9f1': 7, 'sub-e16-3m2': 7, 'sub-e16-3m1': 6, 'sub-e13-1f1': 5, 'sub-e16-2m1': 5, 'sub-e14-2m2': 4, 'sub-e15-4m2': 4, 'sub-e15-4m1': 3, 'sub-e15-5m1': 3})
['sub-e13-1f1/sub-e13-1f1_ses-e13-1f1-200229_behavior+ecephys.nwb', 'sub-e13-1f1/sub-e13-1f1_ses-e13-1f1-200228_behavior+ecephys.nwb', 'sub-e13-1f1/sub-e13-1f1_ses-e13-1f1-200305_behavior+ecephys.nwb', 'sub-e13-16f1/sub-e13-16f1_ses-e13-16f1-210314_behavior+ecephys.nwb']
The
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy numba h5py remfile scikit-learn joblib 2>&1 | tail -3; v/bin/python -c "import numba,scipy;print(numba.__version__,scipy.__version__)"
cd  python3 - <<'E'
import json
nb=json.load(open('alternation.ipynb'))
t=''.join(nb['cells'][4]['outputs'][0]['text'])
print(t[11500:])
print(len(nb['cells'][4]['outputs']))
for f in ('decoders','subspaces_and_interneurons'):
    n=json.load(open(f+'.ipynb'))
    for i,c in enumerate(n['cells']):
        for o in c.get('outputs',[]):
            if len(''.join(o.get('text','')))>12000: print(f,i,'trunc')
E
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
0.68.1 1.18.1
 88.0]
e15_9f1_200802   pyramidal cells  51, dimensions  5 (set to 5), ripples before and after [1233, 2344], home cage minutes [123, 118], home cage periods listed [True, False], trials 28, with a reward event 27, running bins 13574, track (cm) [0.0, 222.0], x and y (cm) [3.0, 2.0, 93.0, 88.0]
e15_9f1_200809   pyramidal cells 105, dimensions  7, ripples before and after [1498, 1851], home cage minutes [112, 100], home cage periods listed [True, True], trials 20, with a reward event 20, running bins 11435, track (cm) [0.0, 222.0], x and y (cm) [3.0, 2.0, 94.0, 88.0]
e16_1f1_200823   pyramidal cells  32, dimensions  5 (set to 5), ripples before and after [2295, 3293], home cage minutes [138, 133], home cage periods listed [True, False], trials 20, with a reward event 20, running bins 12195, track (cm) [0.0, 222.0], x and y (cm) [5.0, 5.0, 92.0, 85.0]
e16_1f1_200917   pyramidal cells  52, dimensions  5 (set to 5), ripples before and after [2224, 2974], home cage minutes [121, 106], home cage periods listed [True, False], trials 20, with a reward event 20, running bins 12860, track (cm) [0.0, 222.0], x and y (cm) [3.0, 3.0, 93.0, 89.0]
e16_1f1_200918   pyramidal cells  52, dimensions  5 (set to 5), ripples before and after [2333, 2795], home cage minutes [126, 103], home cage periods listed [True, False], trials 26, with a reward event 26, running bins 17290, track (cm) [0.0, 222.0], x and y (cm) [4.0, 3.0, 94.0, 89.0]
e16_1f1_200919   pyramidal cells  52, dimensions  5 (set to 5), ripples before and after [3473, 3493], home cage minutes [187, 193], home cage periods listed [True, True], trials 29, with a reward event 29, running bins 15512, track (cm) [0.0, 222.0], x and y (cm) [5.0, 3.0, 93.0, 88.0]
e16_1f1_200920   pyramidal cells  62, dimensions  5 (set to 5), ripples before and after [2644, 2650], home cage
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, warnings; warnings.filterwarnings("ignore")
import cheeseboard as cb
from types import SimpleNamespace as NS
from scipy import stats
rng=np.random.default_rng(0)
# gcpca vs brute sequential deflation
n=12;A=rng.standard_normal((500,n))@rng.standard_normal((n,n));B=rng.standard_normal((400,n))@rng.standard_normal((n,n))
C2,C1=np.corrcoef(A.T),np.corrcoef(B.T);V=cb.gcpca(C2,C1)
print("orthonormal",np.abs(V.T@V-np.eye(n)).max())
import scipy.linalg as sla
basis=np.eye(n);f=[];l=[]
for it in range(n):
    w,U=sla.eigh(basis.T@(C2-C1)@basis,basis.T@(C2+C1)@basis);u=basis@U[:,-1 if it%2==0 else 0];u/=np.linalg.norm(u);(f if it%2==0 else l).append(u)
    if it<n-1: basis=basis@sla.null_space((basis.T@u)[None])
W=np.array(f+l[::-1]).T;print("gcpca vs brute",np.abs(np.abs((V*W).sum(0))-1).max())
# expression sign
Z=rng.standard_normal((5,n));sp=dict(new=V[:,:3],old=V[:,-3:]);X=V[:,:3]@rng.standard_normal(3);print("expression new>0",cb.expression(X[None]+.01*Z[:1],sp))
r2=1-((Z-Z@sp['new']@sp['new'].T)**2).sum(1)/(Z**2).sum(1);print("r2 formula",np.abs(r2-((Z@sp['new'])**2).sum(1)/(Z**2).sum(1)).max())
# decoder and attributions
N=1500;Z=rng.standard_normal((N,n));Z=(Z-Z.mean(0))/Z.std(0);Vn=V[:,:3];U=Z@Vn
pos=np.c_[40+15*np.tanh(U[:,0])+3*U[:,1],40+10*np.sin(U[:,2])]+rng.standard_normal((N,2))
p=rng.permutation(N);D=cb.Decoder(Z,Vn,pos,np.sort(p[:800]),np.sort(p[800:]),rng)
print("err",D.error().mean(),"chance",np.linalg.norm(pos-pos.mean(0),axis=1).mean())
for zero in("min","mean"):
    x0=(D.U@Vn.T).min(0) if zero=="min" else np.zeros(n)
    a,pr=cb.attributions(D.gps,D.U[D.test],D.U[D.train],Vn,x0)
    Xt=D.U[D.train]@Vn.T
    def F(x): 
        d=((x[None]-Xt)**2).sum(1);return sum(g.beta+np.exp(-d/2/g.l**2)@g.alpha for g in D.gps)
    x=D.U[D.test]@Vn.T
    print(zero,"completeness max err",max(abs(a[i].sum()-(F(x[i])-F(x0))) for i in range(30)))
    def grad(x):
        d=((x[None]-Xt)**2).sum(1);return sum(((np.exp(-d/2/g.l**2)*g.alpha)@(Xt-x))/g.l**2 for g in D.gps)
    ts=(np.arange(2000)+.5)/2000;e=0
    for i in range(3): e=max(e,np.abs((x[i]-x0)*np.mean([grad(x0+t*(x[i]-x0)) for t in ts],0)-a[i]).max())
    print("  vs numeric IG",e, "scale",np.abs(a).max())
s=D.shuffler(D.test[:100]);print("shuffler base",abs(s()-D.error()[:100].mean()))
c=np.array([0,3,5]);q=np.array([5,0,3]);xx=(D.U[D.test[:100]]@Vn.T).copy();xx[:,c]=xx[:,q]
d2=((xx[:,None]-D.U[D.train]@Vn.T)**2).sum(2);pp=np.c_[D.gps[0].predict_d2(d2),D.gps[1].predict_d2(d2)];print("shuffler swap",abs(np.linalg.norm(pp-pos[D.test[:100]],axis=1).mean()-s(c,q)))
# connections: false positive rate, independent Poisson; and with slow comodulation; and true
def sim(T,mod,inj,nI=20,nP=20):
    dt=.0002;m=int(T/dt);t=np.arange(m)*dt;r=np.ones(m,np.float32)
    if mod: r=1+0.8*np.sin(2*np.pi*8*t+np.cumsum(rng.standard_normal(m))*.01)
    P=[t[rng.random(m)<1.5*r*dt] for _ in range(nP)];I=[]
    for k in range(nI):
        s=t[rng.random(m)<15*r*dt]
        if inj: s=np.sort(np.r_[s,P[k][rng.random(len(P[k]))<.03]+.0016])
        I.append(s)
    S=NS(spk=[x+rng.random(len(x))*dt for x in P]+[x+rng.random(len(x))*dt for x in I]);S.spk=[np.sort(x) for x in S.spk]
    return S
for nm,mod,inj in(("independent",0,0),("theta comodulated",1,0),("3% injected",0,1)):
    S=sim(4000,mod,inj);C=cb.ccgs(S,range(20),range(20,40),-1,1e9)
    for sh in (False,True):
        pp=cb.connected(C,np.full((20,20),sh));o=~np.eye(20,dtype=bool)
        print(nm,"same shank",sh,"frac p<.01 off-diag",(pp[o]<.01).mean(),"diag",(np.diag(pp)<.01).mean())
# glm
z=rng.standard_normal(20000);v=5+rng.exponential(8,20000);y=rng.poisson(np.exp(-1+.01*v+.1*z)).astype(float);print("glm gain exp",100*(np.exp(.1)-1),cb.glm(y,v,z))
print("glm fpr",np.mean([cb.glm(rng.poisson(.5,2000).astype(float),v[:2000],z[:2000])[1]<.05 for _ in range(500)]))
sm=np.convolve(rng.standard_normal(20050),np.ones(30)/30,'valid')[:20000]
f=[]
for _ in range(200):
    a=np.convolve(rng.standard_normal(20100),np.ones(30)/30**.5,'valid')[:20000];f.append(cb.glm(rng.poisson(np.exp(-1+.3*a)).astype(float),v,sm/sm.std())[1]<.05)
print("glm fpr, autocorrelated rate and z",np.mean(f))
# boot, bouts
print(cb.boot(rng.normal(.3,1,200),np.random.default_rng(1)))
x=rng.standard_normal((50,4));i,j=np.triu_indices(4,1);print("corr",np.abs(cb.corr_pairs(x,i,j)-np.corrcoef(x.T)[i,j]).max())
# rate map clip
m=np.zeros((95,95));yy,xx_=np.mgrid[:95,:95];print("field",cb.has_field(5*np.exp(-((yy-40)**2+(xx_-40)**2)/2/8**2)),cb.has_field(5*np.exp(-((yy-40)**2+(xx_-40)**2)/2/3**2)))
# dpca recovery
s,t,r=[rng.integers(0,8,20000) for _ in range(3)];ax=np.linalg.qr(rng.standard_normal((20,3)))[0]
X=np.outer(np.cos(s),ax[:,0])*2+np.outer(t/4,ax[:,1])+np.outer(-r/4,ax[:,2])+rng.standard_normal((20000,20))*.5
e=cb.dpca(X,dict(s=s,t=t,r=r));print("dpca cos t,r",abs(e['t'][:,0]@ax[:,1]),abs(e['r'][:,0]@ax[:,2]),abs(e['r'][:,0]@ax[:,1]))
E
cp -r cheeseboard.py $TMPDIR/o/ && $TMPDIR/v/bin/python -I $TMPDIR/t.py $TMPDIR/o
grep -oE "^e1[^ ]+|trials [0-9]+" <(python3 -c "
import json;print(''.join(json.load(open('alternation.ipynb'))['cells'][4]['outputs'][0]['text']))") | paste - - | awk '{n++; nv=($1~/e15_13f1|e16_3m2/); if($3>=20)a++; if($3>=20&&!nv)b++; if(nv)c++} END{print n,"ge20",a,"ge20 non-novel",b,"novel",c}'
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.mathworks.com/help/stats/fitrgp.html",
 "prompt": "Quote exactly the default values of FitMethod, PredictMethod, ActiveSetSize, ActiveSetMethod, KernelParameters initial values and Standardize for fitrgp."
}
```

```
orthonormal 1.0424444322233437e-15
gcpca vs brute 5.551115123125783e-16
expression new>0 [10.40637892]
r2 formula 5.551115123125783e-16
err 1.3998259747336812 chance 11.049143642203635
min completeness max err 0.0037141419107911133
  vs numeric IG 0.0010559279618638229 scale 14.341549
mean completeness max err 0.0006805992251202042
  vs numeric IG 0.00016873346845835968 scale 13.376227
shuffler base 0.0
shuffler swap 1.6315725622995103e-05
independent same shank False frac p<.01 off-diag 0.007894736842105263 diag 0.0
independent same shank True frac p<.01 off-diag 0.015789473684210527 diag 0.0
theta comodulated same shank False frac p<.01 off-diag 0.018421052631578946 diag 0.0
theta comodulated same shank True frac p<.01 off-diag 0.034210526315789476 diag 0.1
3% injected same shank False frac p<.01 off-diag 0.002631578947368421 diag 1.0
3% injected same shank True frac p<.01 off-diag 0.007894736842105263 diag 1.0
glm gain exp 10.517091807564771 (np.float64(9.683528060337654), np.float64(1.491336190791034e-17))
glm fpr 0.042
glm fpr, autocorrelated rate and z 0.19
[... 5 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

Numerical checks pass apart from one documentation mismatch, on the Gaussian process active set size. Last, I'm taking claim counts straight from the claims file and the notebooks' status tables.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,os
c=re.findall(r'^- id: (\S+)',open('huszar-2026.yaml').read(),re.M)
T=os.environ['TMPDIR']+'/o/';s={}
for n in('alternation','decoders','subspaces_and_interneurons'):
    for a,b in re.findall(r'^\| ([a-z0-9-]+) \| (tested|blocked.*?) \|',open(T+n+'.txt').read(),re.M): s[a]=b
print(len(c),len(s),set(c)^set(s),sum(v=='tested' for v in s.values()))
E
grep -n "buzsakilab.nyumc\|variant\b" huszar-2026.yaml | grep -c nyumc; grep -c "nyumc" cheeseboard.py *.ipynb
```

```
57 57 set() 47
0
cheeseboard.py:0
alternation.ipynb:0
decoders.ipynb:0
subspaces_and_interneurons.ipynb:0
```

**Agent**

**Report, round 1 verification, doi:10.1016/j.neuron.2026.07.023**

The claims file has 57 claims. The notebooks test 47 and block 10. My outcomes for the 47 are 27 reproduced, 8 partially_reproduced and 12 not_reproduced. "Seeds" means the claim's seed plus four more. Cell numbers refer to S (`subspaces_and_interneurons`), D (`decoders`) and A (`alternation`).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| cell-counts | reproduced | All six counts are within tolerance; the largest difference is 5 units (S16). |
| light-responsive-counts | partially_reproduced | CA3 is 276 (paper 277). CA1 is 379, outside 330 ± 33. Dropping flagged long-latency cells gives 362, just inside (S18). |
| latency-classes | blocked (data_missing) | 14 of the 35 labelled sessions have no pulses, and the long-latency flag exists in 8 files (S14, S20). |
| fig1d-sbd-correlation-behavior | reproduced | The intervals are above zero in CA1, CA3-CA1 and CA3, under all seeds (S24). |
| figs1gh-sbd-correlation-spwr | reproduced | All 12 contrasts are above zero (S26). |
| figs1gh-spwr-correlation-unchanged | reproduced | Interaction p = 0.112 and 0.545. This is fragile, see B3. |
| figs1ij-robust-sample-firing | partially_reproduced | 15 of 18 contrasts are above zero. The failures are behavior in CA3-CA1 (both controls) and CA3 (rate-matched) (S30). |
| figs1efk-short-latency-correlation | blocked (data_missing) | It needs the latency classes. A partial test is possible, see B14. |
| trials-per-session | reproduced | 34.19 completed trials and 34.79 with aborted ones, against 34.8 ± 2.5 (S32). |
| fig2c-learning-curve | partially_reproduced | 4 of 6 comparisons hold. Rewarded fraction and angle do not change by trials 3-4 (S34). |
| fig2d-memory-retrieval | reproduced | +6.39 s [4.12, 8.69] (S36). |
| figs2abc-previous-day-memory | not_reproduced | +1.68 s [-0.66, 4.05] with only 13 day pairs, so power is low (S38). |
| fig3a-new-old-subspaces | partially_reproduced | Rule (b) finds both subspaces in 39 of 42 sessions, but 14 sessions have fewer than five components (paper 6). Rule (a) fails, with 446 components significant in both rests. See B1. |
| figs3e-no-arousal-information | reproduced | No contrastive subspace exceeds shuffled PCA, and PCA does (S42). |
| fig4b-new-subspace-grows | reproduced | Late minus early 0.196 [0.142, 0.251] (S46). |
| fig4c-probe-expression | reproduced | Probe 1 is -0.071 and Probe 2 is +0.120; both intervals leave out zero (S48). |
| fig4e-near-reward-learning | reproduced | 0.155 [0.079, 0.225], and it holds under every reading (S50). |
| fig4d-backward-shift | reproduced | Both measures hold under both bout readings (S52). z rises at every distance, so a general increase would also pass. |
| fig4d-no-interaction | reproduced | F = 0.516, p = 1 (S54). |
| fig4f-retrieval-correlation | not_reproduced | Slope 4.0 s [-14.9, 22.9], R2 0.005. The paper gives 52.1 and 0.11 (S56). |
| figs4b-no-correlation-other-subsessions | reproduced | Both slope intervals include zero (S58). This carries little weight, as the Probe 2 relation is also absent. |
| fig4f-near-reward-probe2 | reproduced | 0.188 [0.099, 0.280], 41 sessions (S60). |
| figs4d-alternation-grows | reproduced | Both readings are above zero (A6). |
| figs4e-alternation-no-distance | reproduced | -0.023 [-0.085, 0.042] (A8). |
| figs4ij-reward-component-probe2 | not_reproduced | The reward component is also above zero in Probe 1: 2.84 (a) and 2.31 (b) (S62). The Probe 2 effect is larger. |
| figs4l-reward-component-rest2 | not_reproduced | The intervals include zero: [-0.025, 0.138] and [-0.002, 0.133] (S64). Reading (b) is borderline, at 97.1% one-sided. |
| figs4k-reward-component-overlap | reproduced | New is above chance and old is not, under all four readings and all seeds (S66). |
| figs5b-components-not-place-tuned | not_reproduced | New and old are both above zero under both readings (S68). The PCA effect is about 6 to 22 times larger. |
| figs3fh-remapping | reproduced | 26.7% (a) and 79.7% (b), against an assumed 25% threshold (S70). |
| figs3i-learning-map-like-probe2 | reproduced | Reading (a) is 0.017 [0.006, 0.029]. Reading (b) shows nothing (S72). |
| figs3j-remapping-unrelated-to-retrieval | reproduced | Slope -2.7 [-42, 37] (S74). |
| figs2d-old-subspace-previous-day | not_reproduced | Slope -2.1 [-35.5, 31.2], n = 13 (S76). The interval is too wide to argue against the paper. |
| figs5a-pca-decodes-better | reproduced | New is +4.93 cm and old +6.06 cm over PCA (D6). |
| fig5c-new-decoder-near-reward | reproduced | Both parts hold under every reading (D8). "Only" the new decoder is weaker, see B10. |
| fig5d-no-interaction | reproduced | p = 1 for both decoders (D10). |
| fig6a-sbd-coordinated-new | not_reproduced | 0.0014 [-0.0013, 0.0040]; one seed of five passes (D12). See B2. |
| figs6b-no-difference-old | reproduced | [-0.0005, 0.0045]. Two of five seeds exclude zero, on the negative side (D14). |
| figs6cd-similar-loadings | reproduced | Both intervals of reading (a) include zero (D16). |
| fig6b-coordination-expands | not_reproduced | The early 0-5 cm effect is slightly negative, and the bin counts do not grow under distance reading (a) (D18). See B5. |
| fig6c-ca1-not-ca3 | partially_reproduced | CA1 is above zero, CA3-CA1 is not, and CA3 shows no effect. Four of five seeds agree (D20). |
| figs1l-short-latency-coordination | blocked (data_missing) | It needs the latency classes. See B14. |
| fig6d-region-order | not_reproduced | CA1 0.171, CA3 0.158, CA3-CA1 0.157, so CA3 is not lowest. Two seeds give partial (D22). |
| figs6e-shuffle-error | reproduced | Only control (b) passes. Under (a), CA3 is also below control (D24). |
| figs6fg-error-growth | reproduced | Reading (a) is -0.026 [-0.044, -0.011]. Reading (b) and the unpaired version include zero (D26). |
| fig7b-interneuron-modulation | not_reproduced | (a) gives 45.7% modulated, 0.3 points under the limit. (b) gives 52.9%, but 48.1% positive. Seeds give N, N, N, R, P (S78). |
| fig7d-convergence-by-modulation | partially_reproduced | The order holds in CA3-CA1 and CA3. CA1 is reversed: -4.2 positive, +4.0 negative (S80). |
| interneurons-with-sbd-input | partially_reproduced | 69.4% and 74.4%, against 38.4% and 47.5%. Only the order holds (S82). |
| fig7e-ca1-indegree | not_reproduced | Slope -0.020 [-0.153, 0.114]; all four readings fail (S86). |
| fig7e-ca3-indegree | not_reproduced | Slope 0.129 [0.050, 0.207] excludes zero (S88). See B4. |
| figs7d-convergence-coordination | partially_reproduced | Only CA1 is above zero, and CA3 shows no effect. Seeds give P, P, P, R, N (D28). See B6. |
| fig8a-pv-sst-fractions, fig8b-pv-convergence, fig8b-sst-convergence, pv-sst-with-sbd-input, fig8c-pv-ca1-indegree, fig8c-pv-ca3-indegree, fig8d-sst-indegree | blocked (data_missing) | The units tables have no PV or SST labels and no waveforms (S14). See B13. |

## B. Problems

1. **[affects a conclusion] S40, `subspaces`.** Under rule (b), "none significant in both rests" cannot fail. The code gives each component to one rest and hard-codes the overlap as zeros. The partial outcome for fig3a rests on this. The notebook should say the condition is met by construction.
2. **[affects a conclusion] D12, D20, `attribute`.** The integrated-gradients baseline decides fig6a.
   - The paper says "zero activity". The claims file follows the code's per-cell minimum.
   - With numerical zero, fig6a becomes positive, 0.0045 [0.0019, 0.0072]. CA3 also becomes positive in fig6c, which would then fail.
   - The variant is run under one seed only and has no stated outcome.
3. **[affects a conclusion] S28.** The ANOVA treats the same pairs in Rest 1 and Rest 2 as independent, which loses power. The paired bootstrap for reading (a) excludes zero (0.0011 [0.0001, 0.0020]), as do CA3-CA1 and CA3. "Unchanged" depends on the claims file's assumed test.
4. **[affects a conclusion] S82 to S88, `connected`.** The detector finds far more connections than the paper implies.
   - 16.9% of pairs count as connected, and in-degree reaches 38. The paper's fits imply about 6 to 8 points.
   - On independent synthetic trains I got about 1 to 2% false positives, so the function runs as designed. The cause of the excess is unknown.
   - fig7d, fig7e and figs7d inherit it. The CA3 slope rests on many in-degrees with one interneuron each. It includes zero at p < 1e-5 and in the reading (a, a) fit to single interneurons.
5. **[affects a conclusion] D18.** fig6b is judged only on distance reading (a) of M7. Reading (b), which the paper also allows, gives partially reproduced in the decile. It rests on one late bin of six.
6. **[affects a conclusion] D28.** The high-convergence cutoff comes out at 0.80 and 0.75, against the paper's "roughly > 0.5". Taking the percentile over all pairs gives 0.40, which is closer, and that variant meets the full criterion. The claims file's reason for its choice is not borne out.
7. **[affects a conclusion] S18, S30.** The notebook gives "partially reproduced" where the criteria for light-responsive-counts and figs1ij define no partial outcome. The rule is the author's and is not stated. I reached the same outcomes.
8. **[does not affect a conclusion] S30.** Control (a) uses one random draw of DBD pairs per seed. Averaging over many draws would separate lost power from a lost effect.
9. **[does not affect a conclusion] S5 to S7, D.** The stored speed lags position by 0.5 s in all 42 sessions. The corrected-speed variant is run for many claims in S. It is not run for the decoders, importance weights, shuffles, rate maps, demixed PCA or arousal classifiers. Effects there are unchecked.
10. **[does not affect a conclusion] Claims file, fig5c.** The statement says "only" the new decoder, but the criterion does not test this. Under reading (b) the old decoder is also better near reward (-2.94 [-4.25, -1.62]). PCA is too, under reading (a).
11. **[does not affect a conclusion] `session_two`, `GP`.**
    - Session 221102 trains on 4469 bins, not 5000, and this is not stated.
    - Mean test data is 7.3 ± 0.3 min per session, against the paper's 9.4 ± 0.84. The notebook does not mention this.
    - The docstring gives an active set of 1000 as the `fitrgp` default. MathWorks documents min(2000, n) for this fit method.
    - Random splits of smoothed, adjacent bins leak between training and test. This is the paper's own method, so absolute errors are optimistic.
12. **[does not affect a conclusion] A2, A4.** The notebook uses 64 sessions where the paper uses 52, and does not explain the difference. Five have fewer than the paper's minimum of 20 trials. The 100-ripple minimum is the author's own.
13. **[does not affect a conclusion] Claims file header and S89.** The paper names a second data source, `https://buzsakilab.nyumc.org/datasets/HuszarR/optotagCA1CA3/`. Neither the claims file nor the notebooks mention it. It might hold the missing labels, waveforms or pulses. "Blocked" is right for the DANDI version only.
14. **[does not affect a conclusion] S22, S89, `latencies`.**
    - 91 of 219 light-responsive cells show fewer than two spikes within 20 ms of light on their own shank. That is implausible for cells that passed the tests, and suggests a shank-to-LED mapping error.
    - figs1efk and figs1l could be tested in part, on the 21 sessions with pulses or the 8 with the flag. The notebook does not say so. Its "without long latency" variants (S24, S26, D20) already cover the flagged cells.
15. **[does not affect a conclusion] S8 to S10.** Ripple times in session 221102 are 3.34 s late and are used uncorrected. The correction is shown for that session only. It still has fewer than five components after correction, so the fig3a count does not change.
16. **[does not affect a conclusion] S68, D12, D20.** Pooled pairs are treated as independent, as in the paper. In fig6c the CA1 effect is negative in 5 of 7 mice while the pooled effect is positive. In figs5b the new-subspace effect disappears with one value per session.
17. **[does not affect a conclusion] S70.** There is no within-session reliability control, so "a field in one probe only" may partly reflect noisy maps.

**Helper checks on synthetic data**
- These agreed with independent calculations: `gcpca`, the r2 behind `expression`, `attributions` (against numerical integration, and completeness), the identity shuffler and `corr_pairs`.
- `dpca`, `glm` and `connected` recovered planted effects.
- The GLM's false-positive rate was 4% on independent data and 19% when rate and z were both autocorrelated. The 51.1% figure in the paper has the same weakness.

**Archive check**
- 001880 has one published version, with 42 NWB files matching the notebook's sessions per mouse. It holds no extra files and none of the 23 Kilosort4 sessions.
- The API metadata lists no waveform or cell-class data.
- 000552 has 115 files, 104 of them processed, as the notebook says.

## C. What I could not check

- **Paper's code:** claims about `gcPCA_hpc.m`, `run_gcpca.m`, `get_projDiff.m`, `dpca.py` and buzcode are unverified, as those files were not supplied. Quoting the cited lines would allow it.
- **Contents of the NWB files:** I relied on S14 for the missing labels and waveforms. A full listing of one file's groups would also show whether stored bout labels exist, which the fig2c criterion prefers.
- **Rate maps:** `rate_maps` clips positions to 0-95 cm, and the position range for 001880 is never printed. Only about 9% of cells have a field in a given subsession. Printing the range and a few maps would settle whether clipping matters.
- **Light-source readings:** the notebook does not say whether the stored labels follow own-shank or any-source light. Recomputed tests for the 21 sessions with pulses would show this.
- **fig6b sample sizes:** the number of sessions and bins behind each distance and epoch cell is not printed.
- **Connection excess:** example cross-correlograms and the connection rate per session, split by same and different shank, would help locate the cause.
- **Lab server:** I did not open it, as it is outside the materials I was given.

## End of run

20 turns, 4 minutes, $2.84 at API prices, result: success.
