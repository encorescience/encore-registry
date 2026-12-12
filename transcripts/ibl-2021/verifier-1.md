# ibl-2021 · verifier-1 · run 48928035126

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; find . -maxdepth 2 -type f | head -50
```

```
total 280
drwxr-xr-x 6 runner runner    4096 Dec 12 04:29 .
drwxr-xr-x 8 runner runner    4096 Dec 12 04:29 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 04:29 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 04:29 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .github
-rw-r--r-- 1 runner runner       0 Dec 12 04:29 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:57 .mcp.json
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat ibl-2021.yaml
```

```
<persisted-output>
Output too large (65KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3a5b178c-b4fe-4a88-821f-ea916cdd32e7/tool-results/b5fot8ki6.txt

Preview (first 2KB):
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ibl-2021.yaml"
}
```

```
1	# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
2	# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10.
5	#
6	# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
7	# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
8	# standardization and proficiency criteria), the decision letter and author response. The only
9	# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
10	# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
11	# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
12	# not read; the code below settles the fitting procedure.
13	#
14	# Code read: github.com/int-brain-lab/paper-behavior at commit
15	# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
16	# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
17	# uses paper_behavior_functions.py for the shared selection, trial coding and psychometric fit. The
18	# psychometric fit itself is brainbox.behavior.pyschofit (ibllib), which the repository imports.
19	# The code for the Random Forest prediction of slow learners (Results, Training succeeded,
20	# paragraph 4) and for Figure 5, figure supplement 1c statistics is not in the repository.
[... 1017 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ibl-2021.yaml",
 "offset": 1038
}
```

```
1038	- id: fig4j-classifier-chance-full
1039	  statement: >-
1040	    A classifier trained on the full-task psychometric parameters could not predict the
1041	    laboratory of individual mice above chance.
1042	  source: Results, Performance in the full task was indistinguishable across laboratories,
1043	    paragraph 3; Figure 4j
1044	  quote: >-
1045	    Just as in the basic task ( Figure 3 ), a classifier trained on these variables could not
1046	    predict above chance the origin laboratory of individual mice above chance ( Figure 4j ).
1047	  depends_on:
1048	  - fig4f-threshold-unchanged-by-block
1049	  - fig3f-classifier-chance-basic
1050	  criterion: >-
1051	    Lab classifier with GaussianNB on the eight per-block values of fig4fi-no-lab-difference
1052	    from S2 (code figure4i_classifier_lab_membership_full.py); same rule as
1053	    fig3f-classifier-chance-basic. Reproduced when not above chance.
1054	
1055	- id: fig5cf-glm-weights
1056	  statement: >-
1057	    In a logistic choice model fitted to each mouse, visual weights grew with contrast to above 3
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:5000])
            else: print('--OUT-- ', list(d.keys()))
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1977 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing The International Brain Laboratory (2021) from DANDI:000045
3	
4	Tests the findings of The International Brain Laboratory (2021), "Standardized and reproducible
5	measurement of decision-making in mice", eLife 10:e63711 (doi:10.7554/elife.63711), on DANDI:000045
6	("IBL behavioral data").
7	
8	- Dataset version. 0.211209.1413, as this attempt was asked to use. It is also the most recent
9	  published version: the only other published version, 0.211209.1412, was made a minute earlier,
10	  and the draft is unpublished. The paper cites no version. Nothing is downloaded: each NWB file is
11	  streamed from the archive.
12	- Claims. `claims/ibl-2021.yaml`, written from the version of record (eLife, PMC8137147),
13	  with the paper's code (int-brain-lab/paper-behavior at edc4531) for method details.
14	- What the dataset holds. One NWB file per behavioural session, with the trials table and the
15	  session and subject metadata. It holds no training status, so proficiency is recomputed from the
16	  trials by the criteria of Appendix 1, table 1d. The data run from 2019-06-11 to 2020-03-23, so
17	  the history of mice trained earlier is missing (finding-history-truncated).
18	- Seeds. Each claim's generator uses `zlib.crc32(b"ibl-2021/<claim id>")`. Results that rest on
19	  random draws are shown under that seed and under four more (+1000 to +4000).
20	
[... 784 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ibl_behavior.py"
}
```

```
1	"""Loading and measures for The International Brain Laboratory (2021), eLife 10:e63711, on DANDI:000045.
2	
3	Every NWB file of the dandiset is one behavioural session of one mouse. `load_sessions` streams each
4	file from the archive (remfile + h5py; nothing is written to disk) and keeps only the session metadata
5	and the trials table, reduced to the columns the analyses use.
6	
7	Where each parameter comes from:
8	- The trial coding, psychometric fit, proficiency criteria and session selections follow the shared
9	  definitions in the header of claims/ibl-2021.yaml, which cite the paper's Methods, Appendix 1
10	  (table 1d) and its code (int-brain-lab/paper-behavior at edc4531; IBL-pipeline at 7abec78).
11	- A detail taken from the paper is cited at the function that uses it.
12	- Choices the paper leaves open are marked "assumption" (what and why) or "standard choice" (a detail
13	  that cannot change a result).
14	"""
15	import json
16	import concurrent.futures as cf
17	import datetime as dt
18	
19	import h5py
20	import numpy as np
[... 440 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 805,
 "limit": 600
}
```

```
805	def per_mouse_measures(trials, sessions):
806	    """Per mouse from pooled trials: easy-trial performance, median trial duration (ms), mean trials
807	    per session, threshold, bias, lapses, trials per minute (code figure3cde)."""
808	    rows = []
809	    for sid, g in trials.groupby("subject_id"):
810	        s = sessions[sessions.session_id.isin(g.session_id.unique())]
811	        f = ib.fit_frame(g)
812	        rows.append(dict(subject_id=sid, perf_easy=g[g.abs_contrast >= 50].correct.mean() * 100,
813	                         reaction_time=g.rt.median() * 1000, n_trials=s.n_trials.mean(),
814	                         trials_per_min=(s.n_trials / s.duration_min).mean(),
815	                         n_sessions=len(s), **f))
816	    m = pd.DataFrame(rows)
817	    m["lab_number"] = m.subject_id.map(sid_info.lab_number)
818	    return m
819	
820	
821	p1_dates = ST.set_index("subject_id").p1_date
822	S1_dates = ib.days_before(days, p1_dates)
823	S1 = ib.select_trials(t, S1_dates, task="training")
824	M1 = per_mouse_measures(S1, summ)
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1405,
 "limit": 600
}
```

```
1405	       variable    test      p       H  eta2_H  p_holm_sidak
1406	     bias_20:80 kruskal 0.8106  2.9859 -0.0457        0.9641
1407	     bias_50:50 kruskal 0.9636  1.4361 -0.0691        0.9641
1408	     bias_80:20 kruskal 0.4103  6.1162  0.0018        0.7949
1409	threshold_20:80 kruskal 0.0217 14.8156  0.1336        0.1236
1410	threshold_50:50 kruskal 0.0453 12.8581  0.1039        0.1694
1411	threshold_80:20 kruskal 0.0362 13.4681  0.1132        0.1683
1412	        perf100 kruskal 0.0135 16.0504  0.1523        0.0907
1413	variant, performance on easy trials (code correct_easy): Kruskal-Wallis p = 0.0135
1414	mice with all seven values: 73 of 73
1415	
1416	--OUT--
1417	fig3s5-first-full-sessions: n_mice per lab 5, 2000 subsamples; accuracy mean 0.199 +- 0.050 (s.d.), 2.5th pct 0.114; null mean 0.116; above chance: False
1418	   over five seeds: accuracy mean 0.198 to 0.201; 2.5th pct 0.114 to 0.114; null mean 0.113 to 0.116; above chance [False, True]
1419	expected all seven p >= 0.05 and the classifier not above chance
1420	
1421	==================== 73 markdown
1422	### fig3s5a-prior-used-from-first-sessions
1423	
1424	> Mice incorporated the block priors into their choices from the first sessions of the full task.
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" ibl-2021.yaml; python3 -c "
import json
nb=json.load(open('ibl_2021.ipynb'))
src='\n'.join(''.join(c['source']) for c in nb['cells'])
for k in ['EXCLUDED_SESSION','PROJECT','CUTOFF_DATE','a9fb578a','subject_projects','included','repNum']:
    print(k, src.count(k))
"; ls ~/.claude 2>/dev/null | head; python3 -c "import sklearn, scipy, pandas; print(sklearn.__version__, scipy.__version__, pandas.__version__)"
```

```
Exit code 1
39
EXCLUDED_SESSION 0
PROJECT 0
CUTOFF_DATE 0
a9fb578a 0
subject_projects 2
included 1
repNum 0
backups
bridge-spawn
policy-limits.json
policy-limits.json.signature.json
policy-limits.json.stamp.json
projects
remote-settings.json
seed-admin
session-env
sessions
Traceback (most recent call last):
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "import numpy, scipy, pandas; print(numpy.__version__, scipy.__version__, pandas.__version__)"; pip install -q scikit-learn 2>&1 | tail -2; python3 -c "import sklearn; print(sklearn.__version__)"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, scipy, pandas; print(numpy.__version__, scipy.__version__, pandas.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sklearn; print(sklearn.__version__)
    ^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'sklearn'
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && ./v/bin/pip install -q numpy scipy pandas scikit-learn 2>&1 | tail -3; ./v/bin/python -c "import sklearn; print(sklearn.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1.10.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'EOF'
import sys, types
for m in ["h5py","remfile","requests"]:
    sys.modules[m]=types.ModuleType(m)
sys.path.insert(0,".")
import numpy as np, ibl_behavior as ib
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import LeaveOneOut, cross_val_predict
rng=np.random.default_rng(0)
mism=0
for trial in range(20):
    X=rng.normal(size=(35,3))*[5,10,1]+rng.normal(size=3)*3
    y=np.repeat(np.arange(7),5); y=rng.permutation(y)
    a=ib.gnb_loo_accuracy(X,y); b=cross_val_predict(GaussianNB(),X,y,cv=LeaveOneOut())
    mism+=(a!=b).sum()
print("GNB mismatches", mism)
# psych fit recovery
sc=np.array([-100,-25,-12.5,-6.25,0,6.25,12.5,25,100])
true=[5,15,.08,.12]
xs=np.repeat(sc,400); p=ib.erf_psycho_2gammas(true,xs); r=(rng.random(len(xs))<p).astype(float)
print("fit", ib.psych_fit(xs,r))
# lab_classifier null with 5 mice/lab
X=rng.normal(size=(60,3)); labs=np.repeat(np.arange(7),9)[:60]
acc,null=ib.lab_classifier(X,labs,5,200,1)
print("random features: acc %.3f null %.3f"%(acc.mean(),null.mean()))
EOF
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
GNB mismatches 0
fit [ 5.20922281 16.10587548  0.0675578   0.10330964]
random features: acc 0.074 null 0.117
```

**Agent calls Bash**

```bash
cd  cat >> $TMPDIR/t.py <<'EOF'
a=[];n=[]
for s in range(30):
    r2=np.random.default_rng(s+10)
    X=r2.normal(size=(60,3))
    acc,null=ib.lab_classifier(X,labs,5,30,s)
    a.append(acc.mean());n.append(null.mean())
print("over 30 datasets acc %.3f null %.3f"%(np.mean(a),np.mean(n)))
EOF
$TMPDIR/v/bin/python $TMPDIR/t.py 2>&1 | tail -1
```

```
over 30 datasets acc 0.103 null 0.104
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000045/versions/0.211209.1413/" | head -c 1500; echo; curl -s "https://api.dandiarchive.org/api/dandisets/000045/versions/0.211209.1413/assets/?page_size=5" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; $TMPDIR/v/bin/pip install -q requests >/dev/null 2>&1; $TMPDIR/v/bin/python - <<'EOF'
import requests
url="https://api.dandiarchive.org/api/dandisets/000045/versions/0.211209.1413/assets/?page_size=1000"
paths=[]
while url:
    r=requests.get(url,timeout=60).json(); paths+=[a["path"] for a in r["results"]]; url=r["next"]
print(len(paths), len({p.split('/')[0] for p in paths}))
print("excluded session present:", any("a9fb578a-9d7d-42b4-8dbc-3b419ce9f424" in p for p in paths))
EOF
```

```
6615 178
excluded session present: False
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper; grep -n -i "consistency\|20:80 and 80:20\|first three sessions of the full\|Holm" 10.7554-elife.63711.txt | head -30
```

```
<persisted-output>
Output too large (159.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3a5b178c-b4fe-4a88-821f-ea916cdd32e7/tool-results/btgduh08w.txt

Preview (first 2KB):
7:pmc eLife Elife 1894 elife 101579614 eLife eLife 2050-084X eLife Sciences Publications, Ltd PMC8137147 PMC8137147.1 8137147 8137147 34011433 10.7554/eLife.63711 63711 1 Tools and Resources Neuroscience Standardized and reproducible measurement of decision-making in mice [removed: an e-mail address] The International Brain Laboratory Aguillon-Rodriguez Valeria 1 Angelaki Dora https://orcid.org/0000-0002-9650-8962 2 Bayer Hannah https://orcid.org/0000-0002-5644-4124 3 Bonacchi Niccolo 4 Carandini Matteo https://orcid.org/0000-0003-4880-7682 5 Cazettes Fanny https://orcid.org/0000-0002-9648-4761 4 Chapuis Gaelle 6 Churchland Anne K https://orcid.org/0000-0002-3205-3794 1 † Dan Yang https://orcid.org/0000-0002-3818-877X 7 Dewitt Eric 4 Faulkner Mayo 6 Forrest Hamish 5 Haetzel Laura 8 Häusser Michael https://orcid.org/0000-0002-2673-8957 6 Hofer Sonja B 9 Hu Fei https://orcid.org/0000-0001-7827-9548 7 Khanal Anup https://orcid.org/0000-0002-8929-7984 1 † Krasniak Christopher 1 10 Laranjeira Ines 4 Mainen Zachary F https://orcid.org/0000-0001-7913-9109 4 Meijer Guido 4 Miska Nathaniel J 9 Mrsic-Flogel Thomas D 9 Murakami Masayoshi 4 ‡ Noel Jean-Paul https://orcid.org/0000-0001-5297-3363 2 Pan-Vazquez Alejandro 8 Rossant Cyrille 11 Sanders Joshua 12 Socha Karolina 5 Terry Rebecca 11 Urai Anne E https://orcid.org/0000-0001-5270-6513 1 13 Vergara Hernando 9 Wells Miles 11 Wilson Christian J 2 Witten Ilana B https://orcid.org/0000-0003-0548-2160 8 Wool Lauren E 11 Zador Anthony M 1 1 Cold Spring Harbor Laboratory New York United States 2 Center for Neural Science, New York University New York United States 3 Zuckerman Institute, Columbia University New York United States 4 Champalimaud Centre for the Unknown Lisbon Portugal 5 UCL Institute of Ophthalmol
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -o -i ".\{300\}full task was not higher than expected.\{200\}" 10.7554-elife.63711.txt | head -3
```

```
ffling lab assignments between mice and computing the average within-lab choice variability 10,000 times ( violin plot ). Therefore, choices were no more consistent within labs than across labs. ( b ) Same analysis, for the full task (same data as in Figure 4 ). Within-lab choice consistency on the full task was not higher than expected by chance, p=0.25. In this analysis we computed consistency separately for each stimulus and prior block before averaging across them. Choice consistency was higher on the full task than the basic ta
```

**Agent**

**A. Outcomes** (39 claims in the claims file: the notebook tests 38 and treats 1 as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| cohort-counts | not_reproduced | Cell 18 finds 178 mice started, 115 reached P1 and 79 reached P2. All three are outside tolerance (206±20.6, 140±14, 98±9.8). The dataset starts on 2019-06-11, so it holds only part of the cohort; the criterion still judges the claim on the counts. |
| fig2g-days-to-proficiency | partially_reproduced | Cell 21, main P1, reading B (n=84): mean 19.29, s.d. 11.95 and max 57 are in tolerance; min 4 is not (3±0.3). Under the pipeline variant (c) with reading B, all four are in tolerance (18.15, 11.53, 3, 54). |
| fig2g-days-differ-across-labs | not_reproduced | Cell 23: Kruskal-Wallis p=0.016 (needs <0.001). The Lab 6 IQR is 8.0 against 22±2.2. |
| fig2s1-trials-to-proficiency | partially_reproduced | Cell 25: the 7.4k figure gives 7338 (in tolerance). Reading B mean 11410 and s.d. 7941 are in tolerance. Min 1687 and max 36855 are out under every reading. |
| fig2h-proportion-learned-40-days | reproduced | Cell 27: 0.740 at day 40 (main), inside 0.8±0.08, and 1.0 at the last day. The variant gives 0.805. |
| fig2bc-threshold-bias-iqr | not_reproduced | Cell 30: no reading puts all eight bounds in tolerance. The bias bounds are clearly out (−10.0/6.7 early, about −8.9/7.8 late), and so is the early threshold 75th percentile (25.0 against 29±2.9). |
| fig2-abs-bias-threshold-during-training | reproduced | Cell 32, pooled reading: mean \|bias\| 9.54 and mean threshold 18.53 (or 18.18), both in tolerance. The criterion judges the means only. The s.d.s (7.5 against 12.1, 8.9 against 11.7) are far off. |
| fig2s2-variability-decreases | reproduced (fragile) | Cell 34, reading 2: means 80.89 → 85.45 and s.d. 17.33 → 9.11, all four in tolerance. The margin is thin (9.11 against a lower bound of 9.09) and only n=14 mice remain at day 40. Readings 1 and 3 fail on the s.d.s. |
| early-sessions-predict-slow-learners | blocked (methods_underspecified) | Cell 36: the readings disagree, as the criterion foresees. Bottom-quartile recall runs from 0.14–0.24 (two-class) to 0.43–0.52 (four-class, raw performances), and top-as-bottom from 0 to 0.19. |
| fig3c-easy-errors-basic | partially_reproduced | Cell 40: s.d. 3.82 is in tolerance. The mean 8.49 falls just outside 9.5±0.95 (the lower bound is 8.55). |
| fig3de-threshold-bias-basic | reproduced | Cell 42, reading 1 (over mice): threshold 14.05±3.90 and bias −0.33±8.11, all four in tolerance. |
| fig3cde-no-lab-difference-medians | reproduced | Cell 44: corrected p is 0.20 (performance), 0.53 (threshold) and 0.81 (bias), all ≥0.05. |
| fig3cde-no-lab-difference-variances | reproduced | Cell 46: corrected Levene p is 0.21, 0.32 and 0.21. |
| fig3s2a-trial-duration | not_reproduced | Cell 48: median 419 ms, just below 468±46.8 (lower bound 421.2). Kruskal-Wallis p=0.067 uncorrected and 0.13 corrected, so not <0.05 under either reading. |
| fig3s2b-trials-per-session | partially_reproduced | Cell 50: mean 707 is in tolerance; s.d. 195.7 is out (223±22.3). ANOVA p=1.05e-4 is not <1e-6. Every significant Tukey pair involves Lab 7, so the "one lab" part holds. |
| fig3f-classifier-chance-basic | reproduced | Cell 54: accuracy 0.144±0.065; the 2.5th percentile (0.029) is below the null mean (0.107). The notebook's chance level (0.107, 5 mice/lab) agrees with the paper's 0.11. |
| fig3f-positive-control | reproduced | Cell 58: the 2.5th percentile (0.257) is above the null (0.116). Off-diagonal confusion is 0.344 within a time zone and 0 across zones. |
| fig3s3-other-classifiers | blocked (too_large), but testable in part | Cell 60 times Logistic Regression at about 23 min for one seed and 2000 subsamples. It could have been run (see B2). |
| lab-link | reproduced | Cell 56: the 7 institutions map one to one onto Labs 1–7. The stored start hours do not show the time-zone offsets (NY minus Europe is −1 h), so they are local times labelled +00:00. This is reported, as the criterion asks. |
| fig3s1a-choice-consistency-basic | reproduced | Cell 64: p=0.45 (0.45–0.46 over seeds). The code variant gives p=0.39. |
| fig3s1bc-choice-consistency-full | not_reproduced | Cell 66: (b) p=0.024 fails; (c) p=0.14 passes. See B3. |
| fig3s4-looser-criterion | partially_reproduced | Cell 69: 92 mice (103 counting all) against 150±15. Trials per session differs (p_fdr 0.002), but so does trials per minute (0.002). The classifier is not above chance. |
| fig3s5-first-full-sessions | not_reproduced | Cell 72: uncorrected Kruskal-Wallis p<0.05 for all three thresholds (0.022, 0.045, 0.036) and for performance at 100% (0.0135). Under the code's Holm-Sidak variant all seven are ≥0.05. The classifier is not above chance under the claim's seed, but is under 1 of the 5 seeds. |
| fig3s5a-prior-used-from-first-sessions | reproduced | Cell 74: median paired difference (80:20 minus 20:80) 4.42 >0, Wilcoxon p=1.7e-13, 69 of 73 mice positive. |
| full-task-training-time | partially_reproduced | Cell 77 (n=61): mean days 29.89 and mean trials 19896 are in tolerance. Both s.d.s and all min/max values are out (max 64 days and 43500 trials against 81 and 61316). |
| fig4cd-biasshift-largest-at-zero | reproduced | Cell 79: mean shift at 0% is 28.50, and each of the 7 lab means is highest at 0%. |
| fig4de-biasshift-no-lab-difference | reproduced | Cell 81: F(6,54)=1.76, p=0.124. |
| fig4f-threshold-unchanged-by-block | reproduced | Cell 83: p=0.91. |
| fig4gh-lapses-change-with-block | partially_reproduced | Cell 85: both directions hold, but p=2.05e-6 (needs <1e-6) and p=2.07e-5 (needs <1e-7). |
| fig4i-bias-shifts-with-block | partially_reproduced | Cell 87: all 61 mice shift the expected way, p=1.1e-11. That is the smallest p this test can give with n=61, so the 1e-16 bound cannot be reached with this sample. |
| fig4fi-no-lab-difference | reproduced | Cell 89: all eight FDR-corrected p ≥0.097. |
| fig4j-classifier-chance-full | reproduced | Cell 91: 2.5th percentile 0.086, null mean 0.103. |
| fig5cf-glm-weights | reproduced | Cell 95, code sessions: rewarded 0.203/0.430 and unrewarded 0.299/0.441 are all in tolerance (0.299 barely). The 100% weight is >3 and the weights rise with contrast. Under sessions (b), full-task unrewarded (0.390) is out. |
| fig5dg-history-weights-higher-full | reproduced (code sessions) | Cell 97: t(70)=10.0 and 3.5, both p<0.001. Under the Methods reading (b), unrewarded gives t=1.0, p=0.31. |
| fig5s2-glm-accuracy | reproduced | Cell 99: accuracy 81.9 (basic) and 83.4 (full) under the legend reading; condition numbers 2.37 and 3.14, all in tolerance. |
| fig5s2-weights-similar-across-labs | not_reproduced | Cell 101: 6 of 19 tests have p<0.05 (10 of 19 under sessions b); more than two counts as not reproduced. |
| fig5s1b-win-stay-lose-switch | reproduced | Cell 105: both conditions hold in 0.59 of mice (basic) and 0.86 (full). |
| fig5s1c-updating-by-contrast | reproduced | Cell 107: after 0/6.25% against 100%, 9.91 > 5.42 (basic) and 9.29 > 6.59 (full). |
| session-end-criteria | not_reproduced | Cell 110: 6613 sessions against 10903±1090; median 15 and m.a.d. 13 extra trials are out of tolerance. Only the count of sessions meeting a criterion (5463) is in, and that is 83% of sessions against the paper's 51%. |

**B. Problems**

1. [does not affect a conclusion] Cells 3–18 and `ibl_behavior.py`: `PROJECT`, `CUTOFF_DATE` and `EXCLUDED_SESSION` are defined but never used. The 2 of 178 mice whose subject projects do not include ibl_neuropixel_brainwide_01 (cell 4) stay in every selection. The excluded session is not in the archive (I checked the asset paths), and the data already end on the cutoff date.
2. [affects a conclusion] Cell 60, fig3s3: "too_large" is overstated. Logistic Regression takes about 23 min for 2000 subsamples under the claim's own seed. Fewer subsamples, or `n_jobs` for the Random Forest, would also settle the 2.5th-percentile-versus-null rule. At least the Logistic Regression half was testable.
3. [affects a conclusion] Cell 66, fig3s1bc (b): the 50:50 block is dropped (`S2b` keeps prob_left 0.2 and 0.8 only) without saying so. The legend says "each stimulus and prior block", which allows including it, and p=0.024 is close enough to 0.05 that this choice could flip the outcome.
4. [affects a conclusion] Cell 34, fig2s2 reading 2: `perf_by_day(only_basic=True)` recounts training days over basic-only days. Cell 30 (fig2bc), which uses the same figure2af data, counts all days. The reproduction rests on this choice, on n=14 mice and on a 0.02 margin. The all-days count was not run.
5. [does not affect a conclusion] Cell 72, fig3s5: the variants the criterion asks to show were not run: the code's P1b (first biased session with status trained_1b), days 1–3 after P1b, and the classifier's days −1 to 3. The classifier's verdict also changes with the seed.
6. [does not affect a conclusion] `perf_by_day` and cell 30 use a pandas centred rolling median with `min_periods=1` and call it a "standard choice". The paper's code may filter differently at the series edges, which could move the per-day values near the ends of each series (fig2bc, fig2s2).
7. [does not affect a conclusion] Cell 103: the filter dropping signed contrasts with fewer than 100 trials pools both tasks; the criterion applies it after splitting by task.
8. [does not affect a conclusion] Cell 38: 2 complete-history mice with a P1 (84 in TT) drop out of S1 (82) without explanation, presumably because their P1 falls on a non-basic session.
9. [does not affect a conclusion] Cell 14: both copies of the duplicated CSHL_013/CSHL_015 recording are dropped. One of them belongs to a real mouse.
10. Checked and found correct: `gnb_loo_accuracy` matches scikit-learn's GaussianNB under leave-one-out exactly (0 mismatches over 20 synthetic sets). On random features, `lab_classifier` gives accuracy equal to the null (0.103 against 0.104). `psych_fit` recovers synthetic parameters (5, 15, .08, .12 → 5.2, 16.1, .07, .10). The choice sign (−1 = rightward) and the block sign conventions are consistent (cell 4, Figure 4 results).

**C. What I could not check**

- **Gaps in each mouse's history.** Whether the archive holds every session of a complete-history mouse (37 sessions per mouse here against about 53 in the paper) cannot be seen. An output of per-mouse date gaps between the first session and P1 would show it. This matters for all the days and trials claims and for fig2h.
- **Missing stimulus-onset times.** 257,021 trials (6%) have no stimOn time. They drop silently from trial durations and from the 1b reaction-time test. A table of missing stimOn by lab, within S1, would let me judge fig3s2a and the P1 1b level.
- **The P1 recomputation against the paper's status.** The paper's training-status labels are not in the dataset, so I could not check the recomputed P1 against them. The per-mouse P1 dates, and the count of mice whose recomputed P1 falls after their first biased session, would show the disagreement.
- **The 50:50 days in Figure 2 claims.** That basic-task days are the paper's 50:50 days rests on the claims-file answer. Every basic session has probabilityLeft values other than 0.5 (cell 13), and I could not check the answer against the paper's code.
- **Fitting details.** The paper's code is not available here, so I could not compare its random restarts and median-filter implementation. Showing the fig2bc and fig2s2 results under scipy's `medfilt` would have tested the second.
- **fig3s3.** Even a 200-subsample run of each classifier under the claim's seed would have given an outcome.

## End of run

19 turns, 6 minutes, $2.05 at API prices, result: success.
