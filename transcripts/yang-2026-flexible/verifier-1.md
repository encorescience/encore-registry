# yang-2026-flexible · verifier-1 · run 49081168897

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/* 2>/dev/null
```

```
Exit code 2
total 244
drwxr-xr-x 6 runner runner    4096 Dec 13 08:28 .
drwxr-xr-x 8 runner runner    4096 Dec 13 08:28 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 07:15 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 07:15 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 13 08:28 .claude
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.development
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.local
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.production
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.test
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .env.test.local
drwx------ 2 runner runner    4096 Dec 13 08:28 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 07:15 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 07:15 .github
-rw-r--r-- 1 runner runner       0 Dec 13 08:28 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 07:15 .idea
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat yang-2026-flexible.yaml
```

```
<persisted-output>
Output too large (64KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b6488412-f286-4efa-aa9f-c852a7d96d11/tool-results/bxc2w3r5v.txt

Preview (first 2KB):
# Claims for Yang (2026), "Flexible Cellular Phenotypes Retain a Shared Type-Level Organization
# across Response Regimes", eNeuro 13(11) ENEURO.0275-26.2026, doi:10.1523/eneuro.0275-26.2026,
# on DANDI 000020 (Allen Institute Patch-seq of mouse visual cortex GABAergic neurons, Gouwens et
# al. 2020), which the paper reuses.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
# Actions"), 2026-11-22, protocol pilot-18 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, from paper/10.1523-eneuro.0275-26.2026.txt (PMC13737997):
# abstract, Significance Statement, Introduction, Materials and Methods, Results, Discussion,
# Table 1, Table 2 (statistical summary, rows a to y), the legends of Figures 1 to 4 and of the
# Extended Data (Figures 1-1 to 1-3, 2-1, 3-1 to 3-3, 4-1 to 4-4; Tables 1-1 and 2-1), and the
# synthesis of the reviews. The Extended Data files themselves (TIF figures, DOCX Tables 1-1,
# 2-1, 3-1, 4-1, 4-3) are not in the text and no PDF was supplied; only their legends were read.
# No claim rests on a number printed only in them: every expected value below is printed in the
# Results, the Methods or Table 2. The retained feature lists of Extended Data Table 1-1 are
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/b6488412-f286-4efa-aa9f-c852a7d96d11/tool-results/bxc2w3r5v.txt"
}
```

```
1	# Claims for Yang (2026), "Flexible Cellular Phenotypes Retain a Shared Type-Level Organization
2	# across Response Regimes", eNeuro 13(11) ENEURO.0275-26.2026, doi:10.1523/eneuro.0275-26.2026,
3	# on DANDI 000020 (Allen Institute Patch-seq of mouse visual cortex GABAergic neurons, Gouwens et
4	# al. 2020), which the paper reuses.
5	#
6	# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
7	# Actions"), 2026-11-22, protocol pilot-18 as stated in docs/protocol.md (Reader, steps 1 to 4).
8	#
9	# Text read. The version of record, from paper/10.1523-eneuro.0275-26.2026.txt (PMC13737997):
10	# abstract, Significance Statement, Introduction, Materials and Methods, Results, Discussion,
11	# Table 1, Table 2 (statistical summary, rows a to y), the legends of Figures 1 to 4 and of the
12	# Extended Data (Figures 1-1 to 1-3, 2-1, 3-1 to 3-3, 4-1 to 4-4; Tables 1-1 and 2-1), and the
13	# synthesis of the reviews. The Extended Data files themselves (TIF figures, DOCX Tables 1-1,
14	# 2-1, 3-1, 4-1, 4-3) are not in the text and no PDF was supplied; only their legends were read.
15	# No claim rests on a number printed only in them: every expected value below is printed in the
16	# Results, the Methods or Table 2. The retained feature lists of Extended Data Table 1-1 are
17	# taken from the paper's code (below). The paper prints "Table 2 (rows a-y)" superscript letters
18	# after its values; they appear in the quotes as stray letters ("0.434 a").
19	#
20	# Code read. https://github.com/zy-neuro/protocol-response-geometry, commit 61a5a41 (2026-10-19),
[... 915 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/b6488412-f286-4efa-aa9f-c852a7d96d11/tool-results/bxc2w3r5v.txt",
 "offset": 936
}
```

```
936	  - about: HVG500 T against rank range
937	    test: Spearman correlation, empirical p against 50 shuffles
938	    statistic: rho = 0.105
939	    p: 0.020
940	  data: with_inputs
941	  depends_on:
942	  - fig4ab-rna-tracks-shared-map
943	  expected:
944	  - quantity: curated genes present
945	    value: 263
946	    tolerance: 26.3
947	  - quantity: Spearman of T with mean S, curated panel
948	    value: 0.551
949	    tolerance: 0.0551
950	  - quantity: Spearman of T with rank range, curated panel
951	    value: 0.011
952	    tolerance: 0.0011
953	  - quantity: Spearman of T with mean S, HVG500
954	    value: 0.520
955	    tolerance: 0.052
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_yang_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:6000])
        if o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1303 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Yang (2026) on DANDI:000020
3	
4	**Paper.** Zihan Yang (2026), "Flexible Cellular Phenotypes Retain a Shared Type-Level Organization across Response Regimes", eNeuro 13(11), doi:10.1523/eneuro.0275-26.2026. The claims file (`claims/yang-2026-flexible.yaml`) was written from the version of record (PMC13737997): main text, Methods, Tables 1 and 2 and the legends of the Extended Data; the Extended Data files themselves were not available to the reader.
5	
6	**Dataset.** DANDI:000020 ("Patch-seq recordings from mouse visual cortex", Gouwens et al. 2020), version **0.210913.1639**. This is the version the paper cites (Methods, Dataset and animals: "DANDI dandiset 000020, version 0.210913.1639") and the only published version of the dandiset, so it is also the newest one. All 4,435 NWB files are streamed into memory from the archive, one at a time per worker; none is written to disk.
7	
8	**Outside inputs** (claims file, step 4). The paper's metadata join `results/m0/m0_molecular_join.csv` (t-type, subclass, Cre line, transcriptomic sample id per NWB file stem), its retained feature lists (`results/phenotype/phenotype_summary.json`) and its curated gene list (`configs/q3_curated_excitability_genes.txt`), all from https://github.com/zy-neuro/protocol-response-geometry at commit 61a5a413daea3b3562fad6e40207320da5665fed; and the NeMO Patch-seq count matrix v2 (`20200513_Mouse_PatchSeq_Release_count.v2.csv.tar`, release 20200611). No derived phenotype score of the paper is used: every phenotype is recomputed here from the NWB files with IPFX.
9	
10	**Claims.**
11	
12	| Claim | Data | Tested here |
13	|---|---|---|
14	| join-link | with_inputs (link) | yes |
15	| cohort-label-join | with_inputs | yes |
16	| table1-phenotype-spaces | dataset | yes |
17	| pc1-long-pulse-loadings | dataset | yes |
18	| fig1b-distance-correlation | dataset | yes |
19	| fig1-fixed-five-pcs-ordering | dataset | yes |
20	| fig1c-knn-jaccard | dataset 
[... 693 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 714
}
```

```
714	
715	The t-typed cells of each regime and, for the Cre claims, the cells with a Cre line.
716	==================== 39 code
717	LAB = {}
718	for reg in ps.REGIMES:
719	    stems = [s for s in SP[reg]["stems"] if s in TT]
720	    x = scores(reg, stems)
721	    LAB[reg] = {"stems": stems, "x": x, "t": np.array([TT[s] for s in stems]),
722	                "cre": np.array([CRE.get(s, "") for s in stems]), "sub": np.array([SUB.get(s, "") for s in stems])}
723	    print(reg, "t-typed cells", len(stems), "with Cre too", int(np.sum(LAB[reg]["cre"] != "")),
724	          "cells with Cre (any)", sum(s in CRE for s in SP[reg]["stems"]))
725	--OUT--
726	long_pulse t-typed cells 4263 with Cre too 4263 cells with Cre (any) 4424
727	ramp t-typed cells 3988 with Cre too 3988 cells with Cre (any) 4138
728	brief_pulse t-typed cells 4266 with Cre too 4266 cells with Cre (any) 4422
729	
730	==================== 40 markdown
731	## fig2c-eta2-ttype-over-cre
732	
733	> T-type accounts for more multivariate phenotypic variance than Cre line in every regime (eta squared 0.327 against 0.209 long-pulse, 0.393 against 0.267 ramp, 0.149 against 0.110 brief-pulse).
[... 571 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "patchseq.py"
}
```

```
1	"""Loading and measures for the reproduction of Yang (2026) on DANDI:000020.
2	
3	Where each parameter comes from:
4	
5	- DANDISET, VERSION: the version the paper cites (Methods, Dataset and animals: "DANDI dandiset
6	  000020, version 0.210913.1639"); it is also the only published version.
7	- The IPFX calls: the claims file, table1-phenotype-spaces, reading (1a): IPFX's per-regime cell
8	  feature extractors (extract_cell_long_square_features, extract_cell_ramp_features,
9	  extract_cell_short_square_features, the parts of extract_data_set_features), flattened as the
10	  paper's split-half script does (scripts/q1_split_half_long_square.py, _pack_long_square_features
11	  and pack_cell_record: the cell feature record plus the nested feature dictionaries without the
12	  spike and sweep lists). The sweep-level features of extract_data_set_features are not computed;
13	  no claim uses them.
14	- The epoch repair (empty epoch fields dropped before IPFX builds a sweep) and the use of sweeps with
15	  both an experiment and a stim epoch only: the claims file (table1-phenotype-spaces), from the
16	  paper's repair_nwb_epochs and its filtered get_sweep_numbers (q1_split_half_long_square.py).
17	- Usable stimulus window: a sweep enters only when its stim epoch has an offset after its onset.
18	  Many long-square sweeps (the rheobase search) were stopped during the stimulus; IPFX finds
19	  no stimulus end in them and its long-square analysis then fails for the whole cell. The Methods
20	  say "only sweeps with a usable stimulus window contributed features"; this is read as excluding
[... 787 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, patchseq as ps, itertools
print(np.__version__)
rng=np.random.default_rng(1)
# pairs_unique correctness
for n in [5,7,50]:
    i,j=ps.pairs_unique(n,rng,n_pairs=10**6)
    ii,jj=np.triu_indices(n,1)
    print(n, np.array_equal(i,ii) and np.array_equal(j,jj))
i,j=ps.pairs_unique(4135,rng); print(len(set(zip(i,j))), (i<j).all(), i.min(), j.max())
# argsort tie order on binary
b=(rng.random(80000)<0.97).astype(float)
r=np.argsort(np.argsort(b)); z=np.flatnonzero(b==0)
print('ties in input order:', np.all(np.diff(r[z])>0), np.all(np.diff(r[b==1])>0))
# eta2 vs known
x=np.r_[np.zeros((5,2)),np.ones((5,2))]; print(ps.eta2(x,np.r_[[0]*5,[1]*5]))
# knn excludes self, jaccard
X=rng.normal(size=(30,3)); idx=ps.knn(ps.pairwise(X),5); print('self in knn', any(i in idx[i] for i in range(30)))
m=ps.neighbour_matrix(idx,30); print(ps.jaccard_rows(m,m,5)[:3])
# k80
print(ps.fit_pca(rng.normal(size=(200,10)))['k80'])
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, patchseq as ps, itertools
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls node_modules; which -a python3 python; ls ~/.local/bin 2>/dev/null; pip --version 2>&1 | head -1; uv --version 2>&1|head -1
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
uv 0.13.15 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q --python v/bin/python numpy scipy requests 2>&1 | tail -2; cd  $TMPDIR/v/bin/python -c "
import numpy as np, patchseq as ps
print(np.__version__)
rng=np.random.default_rng(1)
for n in [5,7,50]:
    i,j=ps.pairs_unique(n,rng,n_pairs=10**6)
    ii,jj=np.triu_indices(n,1)
    print(n, np.array_equal(i,ii) and np.array_equal(j,jj))
i,j=ps.pairs_unique(4135,rng); print(len(set(zip(i.tolist(),j.tolist()))), (i<j).all(), i.min(), j.max())
b=(rng.random(80000)<0.97).astype(float)
r=np.argsort(np.argsort(b))
print('ties in input order:', np.all(np.diff(r[b==0])>0), np.all(np.diff(r[b==1])>0))
x=np.r_[np.zeros((5,2)),np.ones((5,2))]; print(ps.eta2(x,np.r_[[0]*5,[1]*5]))
X=rng.normal(size=(30,3)); idx=ps.knn(ps.pairwise(X),5); print('self in knn', any(i in idx[i] for i in range(30)))
m=ps.neighbour_matrix(idx,30); print(ps.jaccard_rows(m,m,5)[:3])
print(ps.fit_pca(rng.normal(size=(200,10)))['k80'])
# ordinal A_t expectation vs avg-rank: shrink factor
d=rng.normal(size=80000); lab=(d+rng.normal(size=80000)*8>-14).astype(float)
print(lab.mean(), ps.spearman_ord(d,lab), ps.spearman_avg(d,lab), ps.spearman_avg(d,lab)*np.sqrt(3*lab.mean()*(1-lab.mean())))
"
```

```
2.5.5
5 True
7 True
50 True
80000 True 0 4134
ties in input order: False False
1.0
self in knn False
[1. 1. 1.]
8
0.9591375 0.012221040368847037 0.051556056548043294 0.01767841078263113
```

**Agent calls Bash**

```bash
curl -s "https://api.dandiarchive.org/api/dandisets/000020/versions/0.210913.1639/info/" | head -c 600; echo; curl -s "https://api.dandiarchive.org/api/dandisets/000020/versions/0.210913.1639/" | $TMPDIR/v/bin/python -c "import json,sys;d=json.load(sys.stdin);print(d.get('assetsSummary'));print([k for k in d])"
```

Result: the fetched text is not kept.

**Agent calls Grep**

```json
{
 "pattern": "usable|extract_ok|3,598|random split|WGCNA 1|IPFX version|ipfx",
 "path": "paper",
 "output_mode": "content",
 "-i": true
}
```

```
paper/10.1523-eneuro.0275-26.2026.txt:7:[Omitted long matching line]
paper/10.1523-eneuro.0275-26.2026.txt:30:[Omitted long matching line]
```

**Agent calls Bash**

```bash
cd paper; grep -oiE ".{300}(usable|extract_ok|3,598|IPFX \(|version of IPFX).{300}" *.txt | head -8
```

```
paration, recording temperature, synaptic blockers, and SMART-Seq v4 library construction followed the published Patch-seq pipeline; the tissue was not recollected for this study. Inclusion required successful feature extraction with the Allen Institute Intrinsic Physiology Feature Extractor (IPFX; extract_ok = 1). Analyses using transcriptomic labels further required a mapped transcriptomic type (t-type) and/or Cre-line field in the joined metadata table ( n = 4,430 cells with a join row; n = 4,266 with a non-empty t-type). Electrophysiological feature extraction For each Neurodata Without Borders (NWB
itment/rheobase-like responses), and brief-pulse (short squares; transient responses); example current-clamp traces from each regime are shown in Figure 1 A . Empty epoch fields in NWB2 files were dropped so that IPFX could recover stimulus and experiment windows from the traces; only sweeps with a usable stimulus window contributed features. Feature counts and dataset sizes per regime are summarized in Table 1 . Feature counts per regime are summarized in Extended Data Figure 1-1 A ; full feature lists are given in Extended Data Table 1-1 . Figure 1. Cellular phenotype across response regimes. A , 
rence (observed − chance) at each k (Extended Data Fig. 1-2 ). Null distributions were generated by shuffling cell indices within one regime ( n = 100 permutations); empirical p values were computed as (1 + number of null values ≥ observed)/(1 + number of permutations). For cells with at least four usable long-pulse sweeps, current-clamp sweeps from the archived DANDI 000020 NWB files were split into two halves (each half required ≥2 sweeps) using a fixed candidate order: odd/even by sweep number, interleaved by sweep-number rank, interleaved by stimulus-amplitude rank (when amplitude metadata was a
eviation of the full-cell long-pulse feature table and projected onto the original PCA loadings ( k 80 = 11 components); half-split labels did not enter that fit. Neighborhood
[... 4 more lines not kept]
```

**Agent**

**A. Outcomes** (30 claims in the claims file. The notebook tests 29 and treats 1 as blocked.)

| Claim | Outcome | Reason |
|---|---|---|
| join-link | partially_reproduced | All 4,430 join rows match a file, and the 4,427 processed rows agree on session, subject and genotype. Ramp and brief-pulse membership agree 1.000, but long-pulse agrees only 0.9813, below the 99% the criterion requires (cell 23). |
| cohort-label-join | reproduced | Counts are 4430 / 4266 / 4263 / 3988 / 4266, all within tolerance (cell 25). Long-pulse is 80 above the paper because of the 83 extra cells. |
| table1-phenotype-spaces | reproduced | Long-pulse has 4424 cells, 42 features and k80 = 10, against 11 ± 1.1, so it is inside the tolerance. Ramp (4138, 20, 3) and brief-pulse (4422, 21, 5) match. The overlaps (4135 / 4419 / 4134 / 4131) are all within tolerance, and the paper's 30% rule gives the code's feature lists (cell 19). The k80 of 10 rather than 11 is a real difference: it persists on the join's own 4,341 cells. |
| pc1-long-pulse-loadings | reproduced | The top four loadings are the current features (about −0.300 each), then ri and input_resistance (0.259). This holds under both readings (cell 27). |
| fig1b-distance-correlation | reproduced | Rho is 0.438 / 0.380 / 0.347, all within tolerance, each with p = 0.0099, and the order holds under all five seeds (cell 30). |
| fig1-fixed-five-pcs-ordering | reproduced | With five PCs rho is 0.438 > 0.385 > 0.339, and the order holds under all five seeds (cell 32). |
| fig1c-knn-jaccard | reproduced | Mean Jaccard is 0.0231 / 0.0231 / 0.0185. Chance is 0.00194 / 0.00182 / 0.00194, each within 0.0002 of 0.002 (cell 34). |
| knn-scale-sweep | reproduced | At k = 600 the values are 0.1324 / 0.1003 / 0.1075. They rise at every step of the k grid (cell 35). |
| split-half-reliability | partially_reproduced | The within-regime values pass: mean 0.1163, adjusted 0.1135, chance 0.00283. Within-regime exceeds every cross-regime pair. Two same-pool cross-regime values are out of tolerance: long–brief 0.0269 against 0.024 ± 0.0024, and ramp–brief 0.0222 against 0.020 ± 0.002. Split cells number 3,254 against 3,598, and random splits 16 against 358 (cell 37). |
| fig2c-eta2-ttype-over-cre | reproduced | Under reading (a), t-type against Cre is 0.342/0.216, 0.393/0.267 and 0.149/0.109, all within tolerance, and t-type exceeds Cre in every regime (cell 41). |
| table2-alignment-ttype | partially_reproduced | A_t is 0.0352 / 0.0278 / 0.0137 against 0.021 / 0.025 / 0.021, all out of tolerance, but every p is 0.0099. The spread over the five seeds (long-pulse 0.026–0.035, brief-pulse 0.014–0.025) is wider than the 10% tolerance (cell 43). |
| ttype-beyond-cre | partially_reproduced | Residual A_t is 0.0033 / 0.0064 / 0.0103 against 0.011 / 0.010 / 0.004, all out of tolerance, with every p = 0.0099. Residual eta² (0.116 / 0.120 / 0.040) is above its shuffle-null mean, so structure is detectable under reading (b) (cell 45). |
| fig2d-knn-type-enrichment | reproduced | Enrichment is 6.43 / 3.44 / 2.64, all within tolerance, and the order holds (cell 47). |
| fig2ab-ttype-structure-within-cre | reproduced | For Sst-IRES-Cre in long-pulse, within-Cre A_t is 0.038 (p = 0.0099) and eta² is 0.230 against a null mean of 0.030. This also holds with every Sst genotype pooled (cell 49). |
| fig3a-type-map-concordance | reproduced | There are 57 types. Rho is 0.671 / 0.609 / 0.446, each with p = 0.000999, and the order holds (cell 53). |
| shared-map-model-call | reproduced | The minimum is 0.446 and the range 0.225, inside the rule (cell 55). |
| subclass-map-concordance | reproduced | Under reading (a), with 6 subclasses: 0.946 / 0.579 / 0.621 (cell 57). |
| equal-n-centroid-robustness | reproduced | Means are 0.575 / 0.461 / 0.316, each below its full-sample value. The null comparison holds under both readings (cell 59). |
| within-regime-type-map-reliability | reproduced | Split-half values are 0.877 / 0.851 / 0.796, all above the reference of 0.575 (cell 61). |
| fig3b-pair-tags | reproduced | Counts are 632 stable, 801 intermediate and 163 selective, all within tolerance (cell 63). |
| pair-tag-threshold-sensitivity | reproduced | The selective fraction is below both other fractions at every cutoff of both grids (cell 64). |
| type-level-exceeds-cell-level | reproduced | Type-level concordance exceeds the cell-cell correlation for all three regime pairs (cell 66). |
| fig4ab-rna-tracks-shared-map | partially_reproduced | Rho with mean S is 0.506 and passes, with p = 0.001 under readings (a) to (c). Rho with rank range is 0.095 against 0.083 ± 0.0083: out of tolerance, though "near" by the claims file's 0.03 rule. The criterion requires both values within tolerance (cell 70). |
| fig4-alternative-panels | reproduced | Correlations with mean S are 0.547 and 0.519, both within tolerance with p = 0.020, and the asymmetry rule holds for both panels. The rank-range values are outside their tolerances: HVG500 0.117 against 0.105 ± 0.0105, and curated 0.022 against 0.011 ± 0.0011 ("near"). The criterion's rule for "reproduced" does not include them, though its partial clause ("some value") is ambiguous (cell 72). |
| fig4c-joint-excitability-modules | reproduced | Rho with mean S is 0.318 (p = 0.020); rho with rank range is −0.023 (p = 0.41, not significant) (cell 75). |
| fig4c-kv3-strongest | reproduced | Kv3 has 0.411 and is the largest under both readings (cell 76). |
| fig4c-no-module-tracks-rank-range | reproduced | The largest is Cav at 0.051, within 0.053 ± 0.0053 (cell 77). |
| pvalb-marker-control | reproduced | The Pvalb marker has 0.547, above the best excitability module (0.411) (cell 78). |
| mobility-distribution | reproduced | Over 4,131 cells (within tolerance of 4,049), mean mobility is 0.588 and SD 0.110 (cell 80). |
| wgcna-mobility-within-type | blocked (other) | The data are present: the NeMO counts are loaded in cell 68 and mobility is computed in cell 80. Only R and WGCNA 1.74 are missing from the environment. The notebook's reason code `not_runnable` is not one of the allowed codes. |

**B. Problems**

1. [does not affect a conclusion] `extract_cell` / cell 7 and cell 19: the author adds a filter, not in the criterion, that drops sweeps whose stimulus has no offset (`usable_window=True`). It removes 8,849 long-square sweeps in 1,958 cells. The Methods sentence "only sweeps with a usable stimulus window contributed features" supports it, so it is a reasonable assumption. However, the literal reading (`usable_window=False`) was never run. The figure of 2,468 cells in cell 21 is an inference ("if such cells fail"), not a measurement.
2. [affects a conclusion: join-link] Cell 19 and cell 23: the 83 long-pulse cells that the join excludes are not explained, and only 4 of them have a stopped sweep. This gap is what puts membership at 0.9813, below 99%. Long-pulse k80 also comes out as 10, not 11, even on the join's own cells. That points to differences in feature values, such as the IPFX version or the reader. The criterion asked for the Allen-pipeline IPFX version as a variant; it was not run, and the IPFX version used is never printed.
3. [does not affect a conclusion] `_fast_data_class`: the docstring says the replacement reader gives "the same features as the pynwb path (checked in the notebook on a sample of files)". No such check is in the notebook.
4. [does not affect a conclusion] Cell 14 and cell 15: the markdown says the four sub-636828314 files fail "in IPFX's reader". The message "2 series for sweep 1" is raised by the helper's own `FastMIESNWBData._get_series`, and the rerun still uses `fast=True`. These files have no join row, so there is no effect on any claim.
5. [does not affect a conclusion] `extract_cell`: an IndexError from one missing regime aborts the whole cell. Three join cells are lost from every regime (sub-740369840 ×2, sub-740370149), and join-link's metadata agreement is unchecked for them.
6. [affects a conclusion: table2-alignment-ttype, ttype-beyond-cre] `align_labels`: the code's ordinal-rank Spearman makes A_t depend on pair sampling and on how argsort orders tied 0/1 values. I confirmed on synthetic data that ties are not kept in input order, so the value depends on the numpy sort implementation. The five-seed spread is far wider than the 10% tolerances. This does not change the outcome, but the misses are not evidence of a different effect.
7. [does not affect a conclusion] Cell 45: the "variant, all t-typed cells" is identical data to the main reading, because every t-typed cell has a Cre line (cell 39). Only the seed differs, yet the long-pulse value goes from 0.0033 to 0.0167. It is mislabeled as a variant, and it shows that the residual A_t cannot be resolved at the stated tolerance.
8. [affects a conclusion: split-half-reliability] `_split_half` / `_candidate_splits`: the paper's random-split count is 358 and this run's is 16. That difference of 342 accounts for almost all of the cell shortfall (3,598 − 3,254 = 344), which points to the random-split step. It was not investigated, and it likely changes the same-pool cross-regime values that fail tolerance.
9. [does not affect a conclusion] Cells 11 to 13: two files have byte-identical recordings but different subjects and genotypes (Vip-IRES-Cre and Ndnf-IRES2-dgCre). This is a data-integrity finding, but both files are still used, and their labels conflict.
10. [does not affect a conclusion] Cell 81: the blocked reason `not_runnable` is not an allowed code; it should be `other`. The cell counts in the claim (3,906 and 3,902) could have been computed in Python from mobility, SID and TT.

Checked and found correct: `pairs_unique` matches the full upper triangle exactly for small n and gives 80,000 unique pairs at n = 4,135. `knn` excludes self, Jaccard of a set with itself is 1, `eta2` of perfectly separated groups is 1, and `fit_pca` gives a sensible k80. The concordance null permutes all t-typed cells, the split halves are projected with full-cell parameters, there is no train/test leakage, and the pair-tag rule matches the criterion.

**C. Could not check**

- Whether the fast reader's features equal those of IPFX's own pynwb reader. A side-by-side on a sample of files, plus a print of the IPFX and numpy versions, would settle it.
- What sets the 83 extra long-pulse cells apart, and whether k80 = 11 comes back with another IPFX version. Needed: their per-regime extraction state and missing-feature counts, and the long-pulse space under the Allen-pipeline IPFX version.
- The literal sweep filter. Needed: the long-pulse cell count and k80 from an actual run with `usable_window=False`.
- Why random splits succeed so rarely. Needed: the failure reasons of the cells that fail every candidate split.
- Whether k80 = 10 instead of 11 moves the long-pulse values. Needed: A_t, eta² and enrichment recomputed with 11 PCs.
- The WGCNA outcomes. Needed: an R run, or at least the 3,906 and 3,902 cell counts.

## End of run

15 turns, 3 minutes, $1.52 at API prices, result: success.
