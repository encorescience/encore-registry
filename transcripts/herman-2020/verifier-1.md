# herman-2020 · verifier-1 · run 50843234807

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 248
drwxr-xr-x 6 runner runner    4096 Dec 21 16:45 .
drwxr-xr-x 8 runner runner    4096 Dec 21 16:45 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 16:11 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 16:11 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 16:45 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 16:45 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 16:11 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 16:11 .github
-rw-r--r-- 1 runner runner       0 Dec 21 16:45 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 16:11 .idea
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "herman-2020.yaml"
}
```

```
1	# Claims for Herman, Arcizet & Krauzlis (2020), eLife 9, e53998, on Dryad dataset
2	# doi:10.5061/dryad.xd2547dcx.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, from Europe PMC (PMC7544506, open-access JATS flattened to
7	# text), with the Results, Discussion, Materials and methods and the legends of every figure and
8	# figure supplement (Figure 1 supplements 1 to 3, Figure 3 supplements 1 to 4, Figure 4
9	# supplements 1 to 3, Figure 5 supplements 1 and 2, Figure 6 supplements 1 and 2). No PDF was
10	# supplied, so no figure image was read. The paper has no supplement beyond its figure
11	# supplements, and it links no analysis code (all analyses were done in MATLAB; Methods, Data
12	# analysis, paragraph 1). Its Data availability says the Dryad deposit holds "Data for the main
13	# figures".
14	#
15	# Data the paper used. Two adult male rhesus macaques (P and R). 13 sessions of attention task
16	# plus recording plus muscimol inactivation of the superior colliculus (SC): 9 same-side (left SC,
17	# the side of the left caudate head recordings; 5 in P, 4 in R) and 4 opposite-side (right SC; 2
18	# in each). Each session has a before phase (6 to 8 blocks of 68 trials, 408 to 544 trials) and a
19	# during-inactivation phase (8 to 14 blocks, 544 to 952 trials). Task (Methods, Tasks and
20	# stimuli): fixation 250 ms, a cue ring for 200 ms at 10 degrees eccentricity, 500 ms gap, two
[... 1075 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "herman.py"
}
```

```
1	"""Loading and measures for Herman, Arcizet and Krauzlis (2020), eLife 9, e53998, on Dryad
2	doi:10.5061/dryad.xd2547dcx, version 79965 (the only published version).
3	
4	Dryad needs a token to download a file, which an entry's commands cannot hold (docs/archives/dryad.md),
5	so the files of the pinned version are staged before the run in /tmp/dryad/xd2547dcx/79965/ and read
6	there, in place, into memory. `check_dryad_files` checks each file read against the SHA-256 that
7	Dryad's public file list gives.
8	
9	The deposit holds the source data of the paper's figures, numbered as in the bioRxiv preprint
10	(10.1101/843235v1) that the Dryad record cites for its methods, not as in the eLife version:
11	
12	- figure1_panelsCD.mat: behavioral counts (paper Figure 1C to 1G);
13	- figure2_panels*.mat: the two example neurons (paper Figure 2);
14	- figure3_panel*.mat: independent subpopulations, per-epoch significance and ROC areas (paper Figure 4);
15	- figure4_panel*.mat: pairwise spike-count correlations (paper Figure 5);
16	- figure5_panel*.mat: classifier confusion matrices and per-session rates (paper Figure 6).
17	
18	Where each parameter comes from is said next to it: the claims file (`claims/herman-2020.yaml`), a
19	passage of the paper (Author, step 1.6), an assumption (said what and why), or a standard choice
20	for a detail that cannot change a result.
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_herman_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== [{i}] {c[\"cell_type\"]}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--out--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            print('--out--');print(''.join(d.get('text/plain','')))
"
```

```
<persisted-output>
Output too large (87.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a4a5b0da-99b2-44be-9821-132350d0cb3c/tool-results/bast0et19.txt

Preview (first 2KB):
=== [0] markdown
# Reproducing Herman, Arcizet and Krauzlis (2020) from Dryad doi:10.5061/dryad.xd2547dcx

Paper. Herman JP, Arcizet F, Krauzlis RJ (2020). Attention-related modulation of caudate neurons
depends on superior colliculus activity. eLife 9, e53998. doi:10.7554/elife.53998.

Claims. `claims/herman-2020.yaml`, written from the version of record (Europe PMC, PMC7544506,
JATS full text with every figure legend and figure supplement legend; no PDF).

Dataset. Dryad `DRYAD:xd2547dcx`, version id 79965 (`dryad:xd2547dcx/79965`). Why this version:
the paper cites the dataset by its DOI only, which always resolves to the latest version, and the
Dryad API lists one version, 79965 (published 2020-08-28), so it is both the newest and the one the
paper was published with. The files were staged from Dryad before the run and checked against the
SHA-256 digests of Dryad's public file list; the first code cell repeats that check and prints every
digest.

[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/a4a5b0da-99b2-44be-9821-132350d0cb3c/tool-results/bast0et19.txt"
}
```

```
1	=== [0] markdown
2	# Reproducing Herman, Arcizet and Krauzlis (2020) from Dryad doi:10.5061/dryad.xd2547dcx
3	
4	Paper. Herman JP, Arcizet F, Krauzlis RJ (2020). Attention-related modulation of caudate neurons
5	depends on superior colliculus activity. eLife 9, e53998. doi:10.7554/elife.53998.
6	
7	Claims. `claims/herman-2020.yaml`, written from the version of record (Europe PMC, PMC7544506,
8	JATS full text with every figure legend and figure supplement legend; no PDF).
9	
10	Dataset. Dryad `DRYAD:xd2547dcx`, version id 79965 (`dryad:xd2547dcx/79965`). Why this version:
11	the paper cites the dataset by its DOI only, which always resolves to the latest version, and the
12	Dryad API lists one version, 79965 (published 2020-08-28), so it is both the newest and the one the
13	paper was published with. The files were staged from Dryad before the run and checked against the
14	SHA-256 digests of Dryad's public file list; the first code cell repeats that check and prints every
15	digest.
16	
17	What the dataset holds. Source data for the paper's figures, numbered as in the bioRxiv preprint
18	(10.1101/843235v1, which the Dryad record cites for its methods): behavioral counts per session
19	(paper Figure 1), the two example neurons' epoch ROC areas and mean counts (Figure 2), per-epoch
20	cue-side significance and ROC areas of the independent subpopulations (deposit "figure3", paper
[... 763 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/a4a5b0da-99b2-44be-9821-132350d0cb3c/tool-results/bast0et19.txt",
 "offset": 783,
 "limit": 660
}
```

```
783	       3     same      P  0.2174  0.2024 -0.0150 0.0407 0.8401
784	       4     same      P  0.1333  0.3443  0.2109 6.0692 0.0138
785	       5     same      P  0.1000  0.0556 -0.0444 1.0464 0.3063
786	       6     same      R  0.0435  0.0238 -0.0197 0.2579 0.6115
787	       7     same      R  0.0392  0.0114 -0.0279 1.1861 0.2761
788	       8     same      R  0.0000  0.0000  0.0000 0.0000 1.0000
789	       9     same      R  0.0351  0.0000 -0.0351 2.3894 0.1222
790	      10 opposite      P  0.1154  0.0656 -0.0498 0.8634 0.3528
791	      11 opposite      P  0.1489  0.0444 -0.1045 2.8441 0.0917
792	      12 opposite      R  0.0811  0.0182 -0.0629 2.1043 0.1469
793	      13 opposite      R  0.0000  0.0098  0.0098 0.4836 0.4868
794	
795	--out--
796	      reading  n_up  n_down  sig_up  sig_down  mean_change  mean_abs_change  min_chi2_all  min_chi2_sig
797	  as_labelled     2      10       0         1      -0.0245           0.0584           0.0        9.3576
798	phase_swapped     2      10       0         1      -0.0245           0.0584           0.0        9.3576
799	  cue_swapped     1      11       0         2      -0.0954           0.0978           0.0       15.0764
800	mean absolute change, cue-ipsi against cue-contra, per reading:
801	      reading   ipsi  contra  n_sig_ipsi
802	  as_labelled 0.0584  0.0978           1
[... 630 more lines not kept]
```

**Agent**

I've read the whole notebook. Next I'm checking the Dryad file list and the paper passages behind the behaviour-label reading and the bootstrap intervals.

**Agent calls Bash**

```bash
cd  curl -s --max-time 60 "https://datadryad.org/api/v2/versions/79965/files?per_page=100" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d.get('total')); 
for f in d['_embedded']['stash:files']: print(f['path'], f['size'])
print(d.get('_links',{}).get('next'))"; curl -s --max-time 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.xd2547dcx" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d.get('title')); print(d.get('abstract','')[:1500]); print(d.get('usageNotes','')[:3000]); print(d.get('methods','')[:2000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -i -E "hit rate|hit-rate|false-alarm rate|bootstrap|percentile|skewness|blocks of|before.*blocks|first half|1 st half" paper/*.txt | cut -c1-400 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '59p;153p;285p;313p;315p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  timeout 3000 python3 -c "
import numpy as np, herman as h
from scipy import stats
print('chi2 15/53 vs 19/53:', h.chi2_2x2(15,53,19,53))
print('chi2 63/141 vs 23/141:', h.chi2_2x2(63,141,23,141), ' 23 vs 48:', h.chi2_2x2(23,141,48,141))
rng=np.random.default_rng(0)
x=stats.skewnorm.rvs(4,size=2000,random_state=1)
r=h.bootstrap_mean_skew(x,rng,2000); print('boot', r['mean'], r['mean_ci'], r['skew'], stats.skew(x), r['skew_ci'])
print('overlap', h.overlap([0,1],[1,2]), h.overlap([0,1],[1.01,2]))
from scipy.stats import levy_stable
levy_stable.parameterization='S0'
y=levy_stable.rvs(1.8,0.7,loc=0.01,scale=0.07,size=3000,random_state=2)
print('quantile fit (a,b,c,mu):', h.stable_quantile_fit(y))
import time; t=time.time(); print('mle:', h.stable_mle(y), time.time()-t)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, herman as h
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.local/bin 2>/dev/null; which -a python3 python; for p in $(which -a python3 python 2>/dev/null); do $p -c "import numpy,scipy;print('$p ok')" 2>/dev/null; done; ls /opt /usr/local/bin 2>/dev/null | head -30
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipelinesagent-cache
pipx
pipx_bin
post-generation
primer
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas statsmodels 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import scipy;print(scipy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1.18.1
```

**Agent**

The system Python had no numpy, so I installed a temporary virtualenv to test the helper functions on synthetic data.

**Agent calls Bash**

```bash
cd  timeout 3000 $TMPDIR/v/bin/python -c "
import numpy as np, herman as h
from scipy import stats
print('chi2 15/53 vs 19/53:', h.chi2_2x2(15,53,19,53))
print('chi2 63/141 vs 23/141:', h.chi2_2x2(63,141,23,141), ' 23 vs 48:', h.chi2_2x2(23,141,48,141))
rng=np.random.default_rng(0)
x=stats.skewnorm.rvs(4,size=2000,random_state=1)
r=h.bootstrap_mean_skew(x,rng,2000); print('boot', r['mean'], r['mean_ci'], r['skew'], stats.skew(x), r['skew_ci'])
print('overlap', h.overlap([0,1],[1,2]), h.overlap([0,1],[1.01,2]))
from scipy.stats import levy_stable
levy_stable.parameterization='S0'
y=levy_stable.rvs(1.8,0.7,loc=0.01,scale=0.07,size=3000,random_state=2)
print('quantile fit (a,b,c,mu):', h.stable_quantile_fit(y))
import time; t=time.time(); print('mle:', h.stable_mle(y), time.time()-t)
"
```

```
chi2 15/53 vs 19/53: (0.6928104575163399, 0.40521008189439256)
chi2 63/141 vs 23/141: (26.767916468913146, 2.2941477502117328e-07)  23 vs 48: (11.764902209465323, 0.0006035805327649446)
boot 0.7786397642156633 [0.74959468 0.80760897] 0.7848893268813415 0.7848893268813415 [0.64912541 0.92852291]
overlap True False
quantile fit (a,b,c,mu): [1.78458276 0.90449679 0.06834358 0.00433169]
mle: [1.81750966 0.81406041 0.06965308 0.00680552] 69.5058662891388
```

**Agent**

**A. Outcomes** (25 claims in `herman-2020.yaml`)

| claim | outcome | reason |
|---|---|---|
| fig1d-cue-contra-hit-rate-falls | reproduced | Under the `phase_swapped` reading (cell 14), the hit rate falls in 13 of 13 sessions and significantly in 12 (the criterion needs ≥12). Session 10 has p=0.043. The smallest significant χ² is 7.15, against the paper's ">9.5". |
| fig1e-cue-contra-false-alarms-rise | reproduced | The false-alarm rate rises in 11 of 13 sessions, with a mean change of +0.095 (cell 16). |
| fig1f-cue-ipsi-hit-rate-rises | reproduced | Exactly 5 sessions show a significant rise, the smallest χ² is 8.17 and the mean change is +0.12 (cell 18). |
| fig1g-cue-ipsi-false-alarms-unchanged | reproduced | 1 of 13 sessions is significant. Mean absolute change is 0.058 for cue-ipsi against 0.098 for cue-contra (cell 20). |
| methods-behavior-stable-within-phase | blocked (data_missing) | The deposit has counts per phase only, not per half-phase. I confirmed this from the Dryad file list (53 files). |
| methods-unit-counts | partially_reproduced | 196+85 = 281 MSNs, which matches. The continuously isolated counts (141 and 53) cannot be tested: no file labels them (cell 22). |
| fig2abcd-example-same-side | partially_reproduced | 8 of 9 stated epoch results match. In the during phase, epoch 2's deposited CI [0.397, 0.498] excludes 0.5, but the paper says it is not significant (cell 24). |
| fig2efgh-example-opposite-side | partially_reproduced | All 5 before-epochs are cue-ipsi. In the during phase only epochs 2 and 5 are significant: epoch 3's CI upper bound is 0.5003. The across-epoch ROC area is not deposited (cell 26). |
| fig3s1-no-epoch-dependence | partially_reproduced | The prevalence logistic regression on the independent subpopulations has no epoch term with p<0.05 (smallest p 0.158 under reading a, 0.18 under b; cell 28). The continuously isolated ANOVA and logistic regressions cannot be run. |
| fig3ab-same-side-redistribution | blocked (data_missing) | No continuously isolated data are deposited. The archive's figure3 files are the independent subpopulations (paper Figure 4). |
| fig3s2-opposite-side-preferences | blocked (data_missing) | Same as fig3ab. |
| fig3cd-redistribution-not-shift | blocked (data_missing) | Same as fig3ab. |
| fig4-independent-proportions | reproduced | All 8 of 8 percentages are within tolerance (e.g. 24.49→9.74 and 15.10→24.71). These use the deposited significance codes (cell 30). |
| fig4-logistic-same-side | reproduced | Reading (b) gives the state term tStat −3.2336 (p=0.0012), the interaction 4.2445 and epoch 0.3151 (p=0.75), with χ² against the constant model 109.46. These match the paper's printed values (cell 32). |
| fig4-logistic-opposite-side | reproduced | Reading (b) reproduces the paper's printed statistics exactly (0.5689, −1.1691, −1.3342, χ² 9.24) and no term has p<0.05. Reading (a) gives a cue×state interaction with p=0.013, but (b) is evidently the paper's model (cell 34). |
| fig4i-same-side-skew-and-mean | not_reproduced | All four values are within tolerance and the mean intervals separate. The skewness intervals overlap, though narrowly: [−0.091, 0.326] against [−0.498, −0.091], and they overlap under all 5 seeds. The paper's non-overlap test (Methods ¶9, percentile intervals) therefore fails, and that also rules out "partially" (cell 36). |
| methods-opposite-side-mean-skew | not_reproduced | The means are within tolerance, but their intervals overlap ([0.4898, 0.5015] against [0.5004, 0.5123]). The criterion needs non-overlap (cell 38). |
| fig4s3-not-microsaccades | blocked (data_missing) | There are no eye traces or trial-level spikes. Only the "all trials" χ² can be computed (73.87 and 28.08, against the paper's 73.72 and 24.21; cell 30). |
| fig5-same-side-correlations-narrow | partially_reproduced | The narrowing is significant under both test readings (permutation p=0.0001, bootstrap intervals separate). The MLE widths c are 0.0675 and 0.0548, outside 0.071±0.001 and 0.057±0.001 (cell 40). |
| fig5-opposite-side-correlations | reproduced | The width change is not significant (permutation p≈0.13–0.14; bootstrap-difference p≈0.08; intervals overlap). Sample skewness rises from 0.82 [0.66, 0.99] to 1.93 [1.72, 2.13], with intervals that do not overlap and values within tolerance (cell 42). |
| fig3s1gh-single-neuron-rates | blocked (data_missing) | No spike data are deposited. |
| fig3s1ip-population-rates-unchanged | blocked (data_missing) | No ISIs or spikes are deposited. |
| fig6-same-side-classifier | reproduced | Reading (a) gives 69.8% before and 46.5% during. The state term is negative (tStat −3.14, p=0.0017), and all the breakdowns are within tolerance (cell 44). The cue-side-error versus epoch-error interaction in the statement does not reproduce (see B7). |
| fig6-opposite-side-classifier | reproduced | 71.2% before and 72.2% during. No state term or interaction has p<0.9 (cell 46). |
| methods-bdt-best-classifier | blocked (data_missing) | The other six classifiers' results are not deposited. |

Tally: 10 reproduced, 5 partially reproduced, 2 not reproduced, 8 blocked.

**B. Problems**

1. **[does not affect a conclusion] Behaviour-label reading, `behavior_rates`, cell 6.** All four fig1 results depend on the `phase_swapped` assumption. The notebook never runs one alternative: phases as labelled, with x counting non-releases. That reading gives identical χ² values and directions for fig1d and fig1f but reverses fig1e. The data exclude it, though the notebook never says so: session 13's labelled-"before" phase has 648 completed trials, more than the 544-trial maximum the Methods give for the before phase. The notebook should state this check.
2. **[affects a conclusion] fig2abcd and fig2efgh, cells 24 and 26.** Significance is judged only by whether the deposited bootstrap CI excludes 0.5. The notebook never reads the deposited per-epoch significance code for the same units:
   - For the Figure 2A–D unit, that is figure3 panel B (and A), row 8. Row alignment between A/B and E/F is not shown either; only multiset equality is.
   - The Figure 2E–H unit is never located in panels G and H.

   If the paper's own codes mark epoch 2 (same-side) or epoch 3 (opposite-side) differently, the 8/9 result and the "2 of 3" result change.
3. **[affects a conclusion] fig5 pair counts, cells 11, 40 and 42.** The notebook compares the number of deposited values with the paper's pair counts only after dividing by 10. Divided by 5 instead, they match the pair counts within tolerance: 4340, 4042 (exact), 2316 and 1502. So the deposit appears to hold 5 values per pair, not 10, which would mean the pooled fit covers half the epoch × cue-side conditions. That may explain why c comes out about 5% below the paper, which is what makes fig5-same-side partial. The notebook neither states nor checks this.
4. **[does not affect a conclusion] fig4i and methods-opposite-side-mean-skew, cells 36 and 38.** Both failures are narrow, by 0.0003 and 0.001 respectively. The method is the paper's own (percentile intervals, 10,000 resamples, non-overlap; Methods ¶9), and five seeds agree. However, the notebook's skewness intervals are about 20% wider than the paper's for the same point values (0.42 against 0.34). The opposite-side before mean is 0.4956 against the paper's 0.494. This suggests the deposited ROC areas are not exactly the ones the paper tested. The notebook does not discuss this.
5. **[does not affect a conclusion] fig4-logistic-*, cells 32 and 34.** Reading (b) matches the paper's tStats to four decimals and its χ² against the constant model to two, which identifies it as the paper's model. The notebook never says so. The opposite-side outcome depends on that identification, because reading (a) has a term with p=0.013.
6. **[does not affect a conclusion] `width_tests`.** The 10,000 refits use McCulloch's quantile estimator rather than MLE. This is a stated deviation. Same-side significance is overwhelming, and for opposite-side the MLE difference is smaller than the quantile-estimator one (−0.0008 against −0.0021), so the null result holds. `stable_mle` reports no convergence status. My synthetic test recovered c=0.0697 for a true 0.07.
7. **[does not affect a conclusion] `class_logistic`, cell 44.** The fig6-same-side statement includes "cue-side errors rose significantly more than epoch errors" (paper tStat 2.27, p=0.03). The notebook's model gives tStat 0.52, p=0.60 for that contrast, and its state tStat is −3.14 against the paper's −2.39, so the model differs from the paper's. The claims-file criterion does not judge this part of its own statement. The notebook reports it without flagging it.
8. **[does not affect a conclusion] Helper checks.** `chi2_2x2` gives 0.6928 for 15/53 against 19/53, and 26.77 and 11.76 for the Figure 3 counts, as the claims file says. `bootstrap_mean_skew` returns the biased skewness, which is MATLAB's default. `overlap` behaves correctly. The G/L panel swap is verified (H = L − F to 1e−17). Panels E–H column 3 duplicate column 2, and the notebook correctly uses panels A–D instead.
9. **[does not affect a conclusion] methods-bdt-best-classifier is partly testable.** The deposited boosted-tree per-session rates include two sessions that fit the paper's "session 1" (59%→35%) and "session 2" (58%→35%) values within tolerance: 58.8%→33.9% and 57.7%→34.8% (cell 44). The naive Bayes comparison remains blocked.

**C. What I could not check**

- I could not check the deposited values themselves, because I did not download the data. Some notebook outputs would have let me:
  - the figure3 panel B row-8 codes and A/B against E/F row alignment (B2);
  - the rows of panels G/H that hold the Figure 2E–H unit (B2);
  - the structure of the figure4 correlation values: count per pair, and any repetition pattern (B3).
- The mapping of behaviour rows to sessions rests on group order and the monkey column. An output of per-session trial totals against each session's block count would confirm it.
- Whether the paper's narrower skewness intervals come from different ROC values. An output of the figure3 E–H ROC histograms against the deposited `binEdges` (the paper's Figure 4E–H) would show it.
- The MLE convergence flags and log-likelihoods of `stable_mle`.

## End of run

14 turns, 5 minutes, $1.55 at API prices, result: success.
