# bierlich-2024 · verifier-2 · run 50804119226

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; cat round-1-report.md
```

```
total 504
drwxr-xr-x 6 runner runner    4096 Dec 21 14:05 .
drwxr-xr-x 8 runner runner    4096 Dec 21 14:05 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 12:48 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 12:48 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 14:05 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 14:05 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 12:48 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 12:48 .github
-rw-r--r-- 1 runner runner       0 Dec 21 14:05 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 12:48 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 12:48 .mcp.json
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; head -50 bierlich-2024.yaml; echo ----; cat bierlich-2024-01.yaml
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62c1d0f5-5017-477d-8f8e-2e7e5999e5ba/tool-results/bfpt01y0m.txt

Preview (first 2KB):
# Bierlich et al. (2024) from OSF project cw7n4

Tests the findings of [Bierlich et al. (2024)](https://doi.org/10.1002/hbm.70052) that can be tested
on [OSF project cw7n4](https://osf.io/cw7n4/). For the 51 analysed participants it holds the
subject-level FSL contrast maps, the paper's group-level design files, ROI mask and randomise outputs,
and the naturalness ratings. The group-level permutation tests are rerun here from the subject maps,
and the Bayesian ratings model is refitted.

| Claim | Outcome |
|---|---|
| Analysed sample: 26 autistic, 25 non-autistic | Reproduced |
| Groups matched for age and IQ (Table 1) | Blocked: data missing |
| Groups differ in AQ and ADC (Table 1) | Blocked: data missing |
| ROI: observed IPS modulates AON activation, ten clusters | Reproduced |
| ROI: no group difference in IPS modulation | Reproduced |
| ROI: more task activation in non-autistic participants, three right clusters | Reproduced |
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; echo ======; cat bierlich-2024-01.yaml
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62c1d0f5-5017-477d-8f8e-2e7e5999e5ba/tool-results/bmlljm386.txt

Preview (first 2KB):
# Bierlich et al. (2024) from OSF project cw7n4

Tests the findings of [Bierlich et al. (2024)](https://doi.org/10.1002/hbm.70052) that can be tested
on [OSF project cw7n4](https://osf.io/cw7n4/). For the 51 analysed participants it holds the
subject-level FSL contrast maps, the paper's group-level design files, ROI mask and randomise outputs,
and the naturalness ratings. The group-level permutation tests are rerun here from the subject maps,
and the Bayesian ratings model is refitted.

| Claim | Outcome |
|---|---|
| Analysed sample: 26 autistic, 25 non-autistic | Reproduced |
| Groups matched for age and IQ (Table 1) | Blocked: data missing |
| Groups differ in AQ and ADC (Table 1) | Blocked: data missing |
| ROI: observed IPS modulates AON activation, ten clusters | Reproduced |
| ROI: no group difference in IPS modulation | Reproduced |
| ROI: more task activation in non-autistic participants, three right clusters | Reproduced |
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Bierlich et al. (2024) from OSF project cw7n4
2	
3	Tests the findings of [Bierlich et al. (2024)](https://doi.org/10.1002/hbm.70052) that can be tested
4	on [OSF project cw7n4](https://osf.io/cw7n4/). For the 51 analysed participants it holds the
5	subject-level FSL contrast maps, the paper's group-level design files, ROI mask and randomise outputs,
6	and the naturalness ratings. The group-level permutation tests are rerun here from the subject maps,
7	and the Bayesian ratings model is refitted.
8	
9	| Claim | Outcome |
10	|---|---|
11	| Analysed sample: 26 autistic, 25 non-autistic | Reproduced |
12	| Groups matched for age and IQ (Table 1) | Blocked: data missing |
13	| Groups differ in AQ and ADC (Table 1) | Blocked: data missing |
14	| ROI: observed IPS modulates AON activation, ten clusters | Reproduced |
15	| ROI: no group difference in IPS modulation | Reproduced |
16	| ROI: more task activation in non-autistic participants, three right clusters | Reproduced |
17	| ROI: no region with more task activation in autistic participants | Reproduced |
18	| Whole brain: IPS modulation, nine clusters | Reproduced |
19	| Whole brain: right MFG, non-autistic > autistic | Reproduced |
20	| Whole brain: no group difference in IPS modulation | Reproduced |
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "bierlich-2024-01.yaml"
}
```

```
1	schema_version: 3
2	id: bierlich-2024-01
3	datasets:
4	- archive: osf
5	  id: cw7n4
6	  version: "2026-11-05T08:54:19.121750"
7	  relation: primary
8	paper: doi:10.1002/hbm.70052
9	date: 2026-12-21
10	entry: bierlich-2024
11	provenance:
12	  kind: agent
13	  accountable:
14	    name: CatalystNeuro
15	  agent:
16	    harness: Claude Code
17	    model: claude-opus-5-5
18	    protocol: pilot-20
19	  runner:
20	    platform: GitHub Actions
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "assumed" bierlich-2024-01.yaml; cat > $TMPDIR/dump.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n######## CELL {i} [{c['cell_type']}] id={c.get('id')} tags={c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:4000])
            else: print('--OUT (non-text)--', list(d))
        elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
EOF
for f in 0*.ipynb; do python3 $TMPDIR/dump.py $f > $TMPDIR/${f%.ipynb}.txt; wc -l $TMPDIR/${f%.ipynb}.txt; done
```

```
406:      over the threshold is assumed, not shown. This matters only for clusters close to 0.05, such as
449:      cluster-mass definition, assumed and not shown, matters.
508:      therefore the paper's own, and the outcome no longer rests on an assumption, so assumed is
515:    response: As for ratings-ips-effect; assumed removed. Outcome unchanged.
521:    response: As for ratings-ips-effect; assumed removed. Outcome unchanged.
1204 /tmp/claude-1001/01_sample_roi_ratings.txt
665 /tmp/claude-1001/02_whole_brain.txt
188 /tmp/claude-1001/03_dyad_composition.txt
141 /tmp/claude-1001/04_tfce_summary.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/01_sample_roi_ratings.txt"
}
```

```
1	
2	######## CELL 0 [markdown] id=54ecdd0f tags=None
3	# Reproducing Bierlich et al. (2024): sample, ROI analysis, ratings (notebook 1 of 4)
4	
5	Paper: Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner (2024),
6	"Neural Mechanisms of Social Interaction Perception: Observing Interpersonal Synchrony Modulates Action
7	Observation Network Activation and Is Spared in Autism", Human Brain Mapping, doi:10.1002/hbm.70052.
8	
9	Dataset: OSF project cw7n4 ("Neural Processing of Interactional Synchrony in Autism Spectrum Disorder"),
10	folder "Interpersonal synchrony modulates neuronal processing in the Action Observation Network and is spared
11	in autism". OSF does not version a project as a whole; each file is pinned to its version and SHA-256 in
12	`ips_fmri.MANIFEST`, from the registry's target list, which dates the project at its last modification,
13	2026-11-05T08:54:19.121750. Why this version: the paper cites no version; every file used is at version 1
14	(none was ever replaced), so the current and only version of each file is the one the paper's authors
15	deposited. The table printed below gives the version and SHA-256 of every file the four notebooks read.
16	
17	Claims file: `claims/bierlich-2024.yaml`, written from the version of record (Europe PMC PMC11502411) and the
18	Supporting Information (Data S1), with the paper's scripts on OSF.
19	
20	What the project holds for this paper: the FSL FEAT subject-level contrast maps of the 51 analysed
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "######## CELL" 01_sample_roi_ratings.txt | head -60
```

```
2:######## CELL 0 [markdown] id=54ecdd0f tags=None
51:######## CELL 1 [code] id=b7b777dd tags=None
558:######## CELL 2 [markdown] id=b0166884 tags=None
561:######## CELL 3 [code] id=1ad8c7d0 tags=['sanity']
619:######## CELL 4 [code] id=c961fa2a tags=['sanity']
658:######## CELL 5 [markdown] id=cafc3d3f tags=None
663:######## CELL 6 [code] id=1cfa4236 tags=['sanity']
686:######## CELL 7 [markdown] id=f9d8e1a6 tags=None
692:######## CELL 8 [code] id=1c9f1c3d tags=['finding-ratings-sample']
706:######## CELL 9 [code] id=6f7e7df5 tags=['finding-no-demographics']
742:######## CELL 10 [markdown] id=34f0d697 tags=None
748:######## CELL 11 [code] id=f1c59d8b tags=['claim:sample-analysed']
762:######## CELL 12 [markdown] id=fcd3f9e5 tags=None
767:######## CELL 13 [markdown] id=cb6c6d10 tags=None
776:######## CELL 14 [code] id=a22a6353 tags=None
792:######## CELL 15 [markdown] id=36018d04 tags=None
797:######## CELL 16 [markdown] id=0c534807 tags=None
802:######## CELL 17 [code] id=d46643b4 tags=['claim:roi-ips-modulation']
847:######## CELL 18 [code] id=18a1a00a tags=['claim:roi-ips-modulation']
873:######## CELL 19 [markdown] id=659cc5e3 tags=None
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/01_sample_roi_ratings.txt",
 "offset": 556,
 "limit": 650
}
```

```
556	
557	
558	######## CELL 2 [markdown] id=b0166884 tags=None
559	## Data check
560	
561	######## CELL 3 [code] id=1ad8c7d0 tags=['sanity']
562	subs = H.subjects("sync", 1)
563	for model, kinds in [("sync", ["cope1", "cope2", "cope3", "subj-masks"]), ("dyad-type", ["cope3", "cope4", "subj-masks"])]:
564	    for k in kinds:
565	        print(model, k, len(H.paths(f"{H.SUBJ}{model}/{k}/")), "files")
566	print("subjects:", len(subs), subs[0], "...", subs[-1])
567	ratings = H.read_csv(H.RATINGS_CSV)
568	print("ratings csv:", ratings.shape, "columns", list(ratings.columns))
569	print("participants in ratings:", ratings.ID.nunique(), ratings.groupby("group").ID.nunique().to_dict())
570	print("trials per participant:", ratings.groupby("ID").size().value_counts().to_dict())
571	print("resp values:", ratings.resp.value_counts().sort_index().to_dict())
572	for c in ["sync", "sync_cent", "mq", "mq_cent"]:
573	    print(f"{c}: {ratings[c].min():.4f} to {ratings[c].max():.4f}")
574	print("sync_cent within-subject mean, max abs:", ratings.groupby("ID").sync_cent.mean().abs().max().round(6))
575	grp = ratings.groupby("ID").group.first()
[... 630 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat 02_whole_brain.txt
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62c1d0f5-5017-477d-8f8e-2e7e5999e5ba/tool-results/b4p4zx1xo.txt

Preview (first 2KB):
######## CELL 0 [markdown] id=5a4d732c tags=None
# Reproducing Bierlich et al. (2024): whole-brain analyses (notebook 2 of 4)

Paper: Bierlich et al. (2024), Human Brain Mapping, doi:10.1002/hbm.70052. Dataset: OSF project cw7n4, every
file pinned to its version and SHA-256 in `ips_fmri.MANIFEST` (all at version 1; project last modified
2026-11-05T08:54:19.121750; notebook 1 prints the full table and says why this version). Claims file:
`claims/bierlich-2024.yaml`, from the version of record and its Supporting Information.

| claim | status |
|---|---|
| wb-ips-modulation | tested here |
| wb-task-nonautistic-greater-mfg | tested here |
| wb-ips-no-group-difference | tested here |
| task-effect-pooled | tested here |
| wb-no-association-with-produced-ips | tested here |

[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/02_whole_brain.txt",
 "offset": 30,
 "limit": 640
}
```

```
30	M, _ = H.load_maps("sync", "subj-masks", subs)
31	X = H.read_fsl_matrix(H.DESIGN + "exp/sync/sync.mat")
32	for rel in H.paths(H.SUBJ + "sync/cope1/")[:2] + [H.DESIGN + "exp/sync/sync.mat", H.CONVERSATION_CSV]:
33	    print(H.file_info(rel))
34	print("... and the other cope and mask files of the 51 subjects, all version 1 (MANIFEST)")
35	--OUT--
36	{'path': 'Data/fMRI/subj-level-stat-maps/sync/cope1/sub-04_cope1.nii.gz', 'version': 1, 'size': 780506, 'sha256': 'cc6558e9564ded5abd277e5d445c25b8f9334b2a6b8f6e2ea040ab6618c34230'}
37	{'path': 'Data/fMRI/subj-level-stat-maps/sync/cope1/sub-05_cope1.nii.gz', 'version': 1, 'size': 815087, 'sha256': '61c9e67050c32b9b536a7d14534c1cdc894d441e3c463e4c65879f5e85548bf8'}
38	{'path': 'Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync.mat', 'version': 1, 'size': 1450, 'sha256': 'ca2ab7007a8fa57503c0f0f04692c08df5330b23473ed54e67a0bc904f74dfb4'}
39	{'path': 'Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/data-for-analysis.csv', 'version': 1, 'size': 8763, 'sha256': 'a62c334b84012f99fb776e32ceb7e6162e7f7b5f3bfef24bd94764d71da475ba'}
40	... and the other cope and mask files of the 51 subjects, all version 1 (MANIFEST)
41	
42	
43	######## CELL 2 [markdown] id=b1e93241 tags=None
44	## Data check
45	
46	######## CELL 3 [code] id=07332810 tags=['sanity']
47	nz1, nz2 = (C1 != 0).any(0), (C2 != 0).any(0)
48	m04 = (M[0] > 0)
49	inter = (M > 0).all(0)
[... 617 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat 03_dyad_composition.txt 04_tfce_summary.txt
```

```
######## CELL 0 [markdown] id=4b87e5ce tags=None
# Reproducing Bierlich et al. (2024): dyad composition (notebook 3 of 4)

Paper: Bierlich et al. (2024), Human Brain Mapping, doi:10.1002/hbm.70052. Dataset: OSF project cw7n4, every
file pinned to its version and SHA-256 in `ips_fmri.MANIFEST` (all at version 1; project last modified
2026-11-05T08:54:19.121750; notebook 1 prints the full table and says why this version). Claims file:
`claims/bierlich-2024.yaml`, from the version of record and its Supporting Information.

| claim | status |
|---|---|
| dyad-composition-no-effect | tested here |

The other claims are in notebooks 1, 2 and 4; the summary of all claims is at the end of notebook 4.

######## CELL 1 [code] id=23ff80b6 tags=None
import time, resource
import numpy as np, pandas as pd
import ips_fmri as H
pd.set_option("display.width", 200); pd.set_option("display.max_colwidth", 90)
T0 = time.time()
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def rds_random_intercepts" -A40 ips_fmri.py | head -70; grep -n "sha256" ips_fmri.py | grep -v "^\s*[0-9]*:\s*(\"" | head
```

```
1085:def rds_random_intercepts(rel: str) -> list[int]:
1086-    """Participant IDs with a random intercept in a deposited brms fit (.rds): the stanfit's
1087-    parameter names r_ID[<id>,Intercept], read from the decompressed R serialization (R's
1088-    strings are stored as plain bytes). Python has no reader for a full brmsfit object."""
1089-    import re
1090-    raw = gzip.decompress(read_bytes(rel))
1091-    return sorted({int(m) for m in re.findall(rb"r_ID\[(\d+),Intercept\]", raw)})
1092-
1093-
1094-def summarize_seeds(res: dict, sign: float = 1.0) -> pd.DataFrame:
1095-    rows = []
1096-    for (seed, sg), r in res.items():
1097-        if sg != sign:
1098-            continue
1099-        tab = r["table"]
1100-        rows.append({"seed": seed, "n_clusters": len(tab), "min_corr_p": r["min_p"],
1101-                     "max_t": round(r["max_t"], 3),
1102-                     "sizes": list(tab["size"]) if len(tab) else []})
1103-    return pd.DataFrame(rows)
1104-
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "both hemispheres\|Table 2\|TFCE\|threshold-free\|cluster mass\|cluster-mass\|dyad comp\|mixed dyad" paper/10.1002-hbm.70052.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^  - id:\|^- id:\|id: " bierlich-2024.yaml | head -40; grep -n "dyad-composition-no-effect" -A45 bierlich-2024.yaml | head -80
```

```
80:  id: cw7n4
83:- id: sample-analysed
101:- id: table1-groups-matched-age-iq
134:- id: table1-groups-differ-aq-adc
165:- id: roi-ips-modulation
217:- id: roi-ips-no-group-difference
230:- id: roi-task-nonautistic-greater
277:- id: roi-task-no-autistic-greater
287:- id: wb-ips-modulation
332:- id: wb-task-nonautistic-greater-mfg
366:- id: wb-ips-no-group-difference
379:- id: wb-no-association-with-produced-ips
406:- id: task-effect-pooled
458:- id: dyad-composition-no-effect
477:- id: tfce-cluster-leakage
506:- id: ratings-ips-effect
532:- id: ratings-group-effect
556:- id: ratings-interaction
577:- id: structural-no-group-difference
458:- id: dyad-composition-no-effect
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 379,406p bierlich-2024.yaml; sed -n 506,532p bierlich-2024.yaml
```

```
- id: wb-no-association-with-produced-ips
  statement: The neural correlates of observed IPS are not associated with the IPS the same
    participants produced in a conversation task, in the pooled sample, and the association does
    not differ between groups.
  source: Results, Whole Brain Analysis, paragraph 1; Methods, Behavioral and fMRI Analysis,
    paragraph 2
  quote: We also found no association between the neural correlates of observed IPS and the
    behavioral execution of IPS in the pooled sample and no differences between groups.
  data: elsewhere
  where: The produced IPS of the conversation task of Bierlich, Scheel, et al. (2024); the paper
    gives no archive or identifier for it.
  criterion: Uses the IPS each participant produced with a confederate in the conversation task
    of Bierlich, Scheel, et al. (2024), computed as for the stimuli (Methods, Experimental Design
    and Procedure, paragraph 4); the paper does not say where those values are deposited, and
    the scripts read hold no script for this analysis. A claim of absence, judged on the paper's
    test, which the Methods describe only as a whole-brain model of the association "both within
    the pooled sample and between groups"; cluster-mass randomise with -C 3.1 and 5000
    permutations as in the other whole-brain tests is assumed from the Methods' group-level
    paragraph. Open, the design. Readings (a) subject-level cope1 regressed on the demeaned
    produced IPS in the pooled sample, contrasts positive and negative slope, and for the group
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 139,160p paper/10.1002-hbm.70052.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=146 && NR<=600' paper/10.1002-hbm.70052.txt | grep -v '^$' | tr '\n' '|' | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 2: bierlich-2024-01**

**1. Outcomes**

The claims file has 18 claims and the attempt record has 18 outcomes: 14 reproduced, 1 not_reproduced (dyad-composition-no-effect) and 3 blocked as data_missing (the two Table 1 claims and structural-no-group-difference).

- **Agreement:** I agree with all 18.
- **Assumptions:** No outcome now carries `assumed: true`. Removing it from the three ratings claims is justified. NB1 cell 33 reads the paper's deposited `mod_full_IDint.rds`, which has 59 random intercepts (IDs 4 to 62), including the 8 participants excluded from the fMRI sample. So reading i is the paper's own sample.
  - The regex reader for the .rds file is crude but adequate for counting the `r_ID[...]` names.
- **No other outcome rests on an untested reading:**
  - wb-no-association: every IPS column and design gives no cluster under all five seeds (NB2 cell 23).
  - The dyad outcome follows the criterion as written.

**2. Text against the printed outputs**

Almost every number in the conclusions, the Summary, the README and the record's notes matches the outputs. These are the exceptions:

- **README, run times:** "Each notebook takes 12 to 27 minutes" is wrong. The printed run times are 760 s, 1667 s, 1124 s and 675 s (NB1 cell 40, NB2 cell 25, NB3 cell 8, NB4 cell 7), which is about 11 to 28 minutes.
- **README and NB4 cell 8, t maps:** "The recomputed group t maps equal the paper's deposited randomise t maps to within 1e-6" says more than the outputs show.
  - Checked: the five maps in NB1 cell 6, the dyad one-sample map (NB3 cell 3) and the whole-brain IPS map again (NB4 cell 3).
  - Not checked: the whole-brain two-group maps (exp/sync/uptt cope1 and cope2) and the dyad two-group maps. For those only the extent is compared (NB2 cell 3, NB3 cell 3).
- **README, ratings:** "For the 51 analysed participants it holds … the naturalness ratings". The ratings file holds 59 participants (NB1 cells 3 and 8).
- **Record, finding 3:** "The deposited outputs cover exactly the first subject's (sub-04's) mask, 225763 voxels". Sub-04's mask has 227942 voxels. 225763 is that mask restricted to voxels non-zero in any subject (NB2 cells 3 and 4).
- **Record, roi-ips-modulation deviation:** "the sum of t matches them within Monte Carlo error" holds near p = 0.05, where differences are ≤ 0.004 (NB1 cell 30, NB2 cell 19).
  - At p 0.2 to 0.5 the differences reach 0.031, about 3 SD of Monte Carlo error. Example: 0.4842 against 0.4528 (NB2 cell 19, whole-brain TD−ASD).
  - The p here is higher than the deposited p for almost every such cluster.
  - Every cluster still falls on the same side of 0.05, so no conclusion is affected.
- **Record, table1-groups-matched-age-iq:** "no file of … the two companion studies' folders has these variables" goes beyond NB1 cell 9. That cell prints the columns of only three companion files.
- **Record, findings list (finding 6, `paper_inconsistency`, about both hemispheres):** this is weak. The same Results sentence (paper line 137) names "the right superior temporal area" explicitly. Otherwise the statement is supported: Table 2 and NB1 cell 17 have the superior temporal cluster in the right hemisphere only.

**My round-1 reasons in the record:** All 18 reasons, and my problems 1 to 7 and section C, are stated faithfully and attached to the right claims.

**3. Round-1 points**

| Point | Status |
|---|---|
| 2: ratings sample, 59 or 51 | Resolved by the deposited model (NB1 cell 33). |
| 3: corrected p against randomise | Resolved: per-cluster comparison over five tests; the sum of t fits, the sum of t − 3.1 does not (NB1 cell 30, NB2 cell 19). |
| 4: conv_brms.R and the IPS column | Resolved: the script lines are printed (NB2 cell 22) and every reading runs under five seeds (NB2 cell 23). |
| 5: p ≤ 0.05 against p < 0.05 | Resolved. |
| 6: helpers on synthetic data | Needed no change. |
| 7: notebook headers | Resolved; all four say "of 4". |
| Section C: companion files' columns | Resolved: they hold no demographics (NB1 cell 9). |

**What remains that bears on a conclusion:**

- **Point 1, dyad-composition-no-effect:**
  - Under cluster mass, the method the criterion names, there is a significant 535-voxel cluster: p 0.010 to 0.012 under all five seeds (NB3 cell 5).
  - Under TFCE, the method of the paper's scripts and of every deposited dyad output, the smallest p is 0.072. The deposited TFCE map gives 1 − p = 0.929 (NB3 cell 6).
  - In my view the claims file misreads the paper here: it follows the Methods over the code that produced the reported null.
  - The record leaves this to a reader question in questions/bierlich-2024.yaml. It is still open.
- **Second claims-file point, outcome not affected:** wb-no-association-with-produced-ips is filed as `data: elsewhere`. The produced IPS is in this OSF project, in the companion study's `data-for-analysis.csv`; the record says so in its inputs.

**4. Critical findings**

None of the record's findings is rated `critical`. Findings 1 and 8 are rated `minor`; the paper-side findings carry no severity. None meets the critical definition (data wrong in a way nothing in the files shows):

- The ratings file's extra 8 participants are evident from their IDs.
- The 4D-mask behaviour is a property of the code and is visible in the deposited output extents.

I would not re-rate any of them.

## End of run

19 turns, 2 minutes, $1.52 at API prices, result: success.
