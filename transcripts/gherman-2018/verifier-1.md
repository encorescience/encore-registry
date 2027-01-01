# gherman-2018 · verifier-1 · run 52991744718

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat *.yaml *.yml 2>/dev/null
```

```
Exit code 1
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.github
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 31 17:04 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 31 15:34 ./.vscode
[... 159 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "gherman-2018.yaml",
 "limit": 480
}
```

```
1	# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
2	# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
7	# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
8	# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
9	# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
10	# figure was seen.
11	#
12	# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
13	# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
14	# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
15	# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
16	# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
17	# settle only the details cited to them below. The same zip holds DATA.mat (per subject: accuracy,
18	# ratings, RT, confidence group, y_CONF, out-of-sample y_CONF, alpha power, Az, peak Az time,
19	# P_repeat, model output, convolved regressors) and ten group maps (.nii). These were listed by name
20	# and size, not opened. They are the authors' derived data, not the dataset. A result computed from
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "gherman-2018.yaml",
 "offset": 481
}
```

```
481	    amplitudes (subject-averaged R 2 = 0.03)
482	  expected:
483	    quantity: subject-averaged R2 of the five-lag regression of y_CONF
484	    value: 0.03
485	    tolerance: 0.005
486	  criterion: As ratings-autocorrelation, on y_CONF, with the readings of O9. The tolerance is half a unit
487	    of the printed precision, as 10% would be finer than the paper prints. Reproduced when within
488	    tolerance under one reading.
489	  depends_on:
490	  - fig2a-peak-time
491	- id: fig2f-alpha-no-effect
492	  statement: Component amplitudes do not differ between trials of high and low prestimulus alpha
493	    power.
494	  source: Figure 2F; Results, EEG-derived measure of confidence, paragraph 9
495	  quote: we separated trials into High vs. Low alpha power groups, individually for each subject, and
496	    compared the corresponding average discriminant component amplitudes. We found that these did not
497	    differ significantly between the two groups (paired t-test, p=0.19
498	  statistics:
499	  - test: paired t-test
500	    p: 0.19
[... 525 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "confeeg.py"
}
```

```
1	"""Loading and EEG/behaviour measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.
2	
3	Every file is read from the archive at the address pinned to that snapshot, into memory.
4	Where a parameter comes from is said beside it: "claims" is the opening comment of
5	claims/gherman-2018.yaml (M1 to M9, O1 to O14, which cite the paper), "Methods" is the paper.
6	"""
7	import hashlib
8	import io
9	import struct
10	import time
11	import zipfile
12	import zlib
13	from concurrent.futures import ThreadPoolExecutor
14	
15	import numpy as np
16	import pandas as pd
17	import requests
18	import scipy.io as sio
19	from scipy import fft, signal, stats
20	from scipy.signal.windows import dpss
[... 533 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "conffmri.py"
}
```

```
1	"""fMRI measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.
2	
3	The BOLD files are already taken through the paper's FEAT preprocessing (README: 771 volumes, motion and slice timing
4	corrected, brain extracted, 8 mm smoothing, 100 s high-pass), in each run's own space. What is left is registration,
5	the three-level GLM and the threshold. FSL is not installable from PyPI, so its steps are written here: FILM
6	prewhitening, fixed effects over runs, FLAME 1 over subjects. "claims" is the opening comment of claims/gherman-2018.yaml.
7	"""
8	import gzip
9	
10	import nibabel as nib
11	import numpy as np
12	from scipy import ndimage, sparse, stats
13	
14	from confeeg import RUNS, _get, path
15	
16	TR, NVOL = 2.0, 771                      # Methods, MRI data acquisition and fMRI preprocessing
17	# templates and atlases, pinned by S3 object version: FSL's MNI152 (6th generation) and Harvard-Oxford, from TemplateFlow
18	TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
19	TEMPLATE = {"T1w": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk",
20	            "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
[... 519 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "confmodel.py"
}
```

```
1	"""The race model, the robust correlation and the mediation test of Gherman & Philiastides (2018).
2	
3	Parameters are those of the paper's Methods, "Modelling decision confidence" and "Exploratory mediation analysis"
4	(claims/gherman-2018.yaml, M5, M9, O14); choices the paper leaves open are said where they are made.
5	"""
6	import numba as nb
7	import numpy as np
8	from scipy import stats
9	
10	SIGMA = np.array([0.6, 0.7, 0.8, 0.9, 1.0])
11	THETA = np.arange(55, 98, 7).astype(float)
12	NDT = np.arange(250, 451, 50).astype(float)
13	RATIO = np.round(np.arange(1.2, 1.601, 0.05), 2)
14	NTRIAL, MU = 500, 0.1
15	
16	
17	@nb.njit(cache=False, fastmath=True)
18	def _simulate(rng, sigma, theta, ratio, n):
19	    """Decision time (ms), correct, and delta-e of n races of two independent accumulators, 1 ms steps."""
20	    rt, ok, de = np.empty(n), np.empty(n, nb.boolean), np.empty(n)
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        d=o.get('data',{})
        print('--- OUT',[k for k in d]); print(''.join(t))
E
python3 $TMPDIR/d.py behaviour_eeg.ipynb > $TMPDIR/b.txt; python3 $TMPDIR/d.py fmri.ipynb > $TMPDIR/f.txt; wc $TMPDIR/*.txt; echo $TMPDIR; ls docs 2>&1
```

```
Exit code 2
  1449  14340  99666 /tmp/claude-1001/b.txt
  1021  10574  80687 /tmp/claude-1001/f.txt
  2470  24914 180353 total
/tmp/claude-1001
ls: cannot access 'docs': No such file or directory
```

**Agent calls Bash**

```bash
head -c 50000 /tmp/claude-1001/b.txt
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7842683f-502c-4588-9763-fcf0ff8ccc3a/tool-results/bsmd86zdq.txt

Preview (first 2KB):
##### [0] markdown
# Confidence in perceptual decisions: behaviour, EEG and the race model

Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the first of two notebooks. `fmri.ipynb` holds the 16 fMRI claims.

Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot, so there was no choice to make. Files are streamed from the addresses pinned to that snapshot.

Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M4 (a method) and O5 (a detail the paper leaves open, with its readings a, b) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.

Outside input. The authors' Dryad deposit, doi:10.5061/dryad.3dn0045 (open copy at Zenodo 4976944, checked by md5), decides only `link-dryad-behaviour`. Everywhere else its values are variants, shown beside the result and never used for an outcome.

| Claims in this notebook | Status |
|---|---|
| link-design, link-dryad-behaviour | tested |
| behaviour-rt-accuracy, fig1b-full-scale, fig1c-confidence-accuracy, fig1d-confidence-rt, ratings-autocorrelation, ratings-identical-blocks | tested, 24 subjects |
...
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +50001 /tmp/claude-1001/b.txt
```

```
<persisted-output>
Output too large (48.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7842683f-502c-4588-9763-fcf0ff8ccc3a/tool-results/brmnqw61b.txt

Preview (first 2KB):
8, frameon=False)
for a in ax[1:]: a.spines[["top", "right"]].set_visible(False)
plt.show()
print("Az values range from %.2f to %.2f; %d of %d lie outside the colour scale" % (m.min(), m.max(), ((m < .5) | (m > .7)).sum(), m.size))
--- OUT ['image/png', 'text/plain']
<Figure size 1200x440 with 3 Axes>
--- OUT []
Az values range from 0.28 to 0.72; 1062 of 2553 lie outside the colour scale


##### [31] markdown
### fig2a-topography

> The scalp map of the confidence component is diffuse and includes several centroparietal electrodes.

##### [32] code
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 42000 /tmp/claude-1001/f.txt
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7842683f-502c-4588-9763-fcf0ff8ccc3a/tool-results/b2rqoxdu2.txt

Preview (first 2KB):
##### [0] markdown
# Confidence in perceptual decisions: fMRI

Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the second of two notebooks. `behaviour_eeg.ipynb` holds the behaviour, the EEG and the race model, and the checks of the EEG files.

Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot. Files are streamed from the addresses pinned to that snapshot.

Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M6 (a method) and O10 (a detail the paper leaves open, with its readings) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.

Outside inputs. The MNI152 template and the Harvard-Oxford atlas of FSL, from TemplateFlow. The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944) holds their amplitudes and group maps. These are used for variants and for comparison, never for an outcome.

| Claims in this notebook | Status |
|---|---|
| fig4a-ratings-positive-decision, ratings-negative-decision, fig4b-ratings-negative-rating-phase, ratings-positive-rating-phase | tested |
| fig5-vmpfc, fig5-precentral, vmpfc-not-in-ratings, fig5s1-pcc-without-ratings, rating-phase-no-vmpfc, fig5s2-rating-phase-clusters | tested |
| fig5s3-regressor-correlation, regressor-vif | tested |
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +42001 /tmp/claude-1001/f.txt
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7842683f-502c-4588-9763-fcf0ff8ccc3a/tool-results/bruqgliir.txt

Preview (first 2KB):
 a stretch of 80 volumes
# is placed by its ratings regressor (the shift with the highest r). Fit: regressor = slope * (y + offset) at valid trials.
rows = []
for s in E.SUBJECTS:
    u = tr[tr.subject == s]
    y = dep[s].YConf
    for r in E.RUNS:
        m = (u.run == r).values
        a, b, k = (F.convolved(u.dot_onset.values[m], .1, h) for h in (y[m], 1.0, u.rating.values[m]))
        dy, dk = dep[s].convreg_YConf[20:100, r - 1], dep[s].convreg_RatDEC[20:100, r - 1]
        fit = [np.corrcoef(k[20 + d:100 + d], dk)[0, 1] for d in range(-5, 60)]
        d = int(np.argmax(fit)) - 5
        a, b = a[20 + d:100 + d], b[20 + d:100 + d]
        X = np.c_[a, b, np.ones(80)]
        w = np.linalg.lstsq(X, dy, rcond=None)[0]
        rows.append(dict(subject=s, run=r, shift=d, r_rating_as_it_is=max(fit), r_y_as_it_is=np.corrcoef(a, dy)[0, 1], r_y_with_offset=np.corrcoef(X @ w, dy)[0, 1], offset=w[1] / w[0], lowest_y=y.min()))
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "limit": 480
}
```

```
1	
2	##### [0] markdown
3	# Confidence in perceptual decisions: behaviour, EEG and the race model
4	
5	Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the first of two notebooks. `fmri.ipynb` holds the 16 fMRI claims.
6	
7	Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot, so there was no choice to make. Files are streamed from the addresses pinned to that snapshot.
8	
9	Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M4 (a method) and O5 (a detail the paper leaves open, with its readings a, b) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.
10	
11	Outside input. The authors' Dryad deposit, doi:10.5061/dryad.3dn0045 (open copy at Zenodo 4976944, checked by md5), decides only `link-dryad-behaviour`. Everywhere else its values are variants, shown beside the result and never used for an outcome.
12	
13	| Claims in this notebook | Status |
14	|---|---|
15	| link-design, link-dryad-behaviour | tested |
16	| behaviour-rt-accuracy, fig1b-full-scale, fig1c-confidence-accuracy, fig1d-confidence-rt, ratings-autocorrelation, ratings-identical-blocks | tested, 24 subjects |
17	| fig2a-peak-time, fig2a-topography, fig2s1-rating-locked, fig2b-medium-between, fig2s2-medium-between-out-of-sample, fig2e-correct-trials-only, error-trials-only, out-of-sample-agreement, fig2c-component-predicts-accuracy, fig2d-correct-above-error, yconf-rating-correlation, component-stimulus-duration, component-autocorrelation, fig2f-alpha-no-effect, component-identical-blocks, fig2g-repeat-same-direction, repeat-n
[... 463 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "offset": 481,
 "limit": 480
}
```

```
481	      16 0.88  0.73 0.60          0.64         1.00     0.36
482	      17 1.00  0.96 0.64          0.64         1.00     0.65
483	      18 0.90  0.56 0.55          0.64         1.00     0.45
484	      19 0.98  0.93 0.61          0.61         1.00     0.40
485	      20 0.99  0.95 0.69          0.69         1.00     0.38
486	      21 0.86  0.69 0.64          0.62         1.00     0.83
487	      22 0.88  0.93 0.59          0.66         1.00     0.53
488	      23 0.88  0.86 0.60          0.62         1.00     0.45
489	      24 0.99  0.91 0.61          0.61         1.00     0.30
490	{'r_y': 0.936, 'r_Az': 0.853, 'Az': 0.617, 'Az_deposited': 0.632, 'same_groups': 0.993, 'r_alpha': 0.535}
491	
492	
493	##### [18] markdown
494	## Behaviour
495	
496	### behaviour-rt-accuracy
497	
498	> On average subjects respond 994 ms after stimulus onset (SD 172 ms) and are correct on 75% of trials (SD 5.2%).
499	
500	##### [19] code
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "offset": 961
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f.txt",
 "limit": 480
}
```

```
961	##### [47] code
962	y_corr(lambda u: np.minimum(u.RT, 1200))
963	print("trials with RT above 1200 ms, cut at 1200:", int((tr.RT > 1200).sum()), "of", len(tr))
964	--- OUT []
965	O2a samples     O5a      pearson mean R -0.1208 (SD 0.135, -0.48 to +0.13); spearman mean R -0.1332 (SD 0.135, -0.53 to +0.12)
966	
967	--- OUT []
968	O2a samples     O5b      pearson mean R -0.1269 (SD 0.138, -0.48 to +0.13); spearman mean R -0.1352 (SD 0.138, -0.53 to +0.12)
969	O2a mean        O5a      pearson mean R -0.0962 (SD 0.114, -0.40 to +0.13); spearman mean R -0.1120 (SD 0.118, -0.47 to +0.10)
970	
971	--- OUT []
972	O2a mean        O5b      pearson mean R -0.0967 (SD 0.114, -0.40 to +0.13); spearman mean R -0.1113 (SD 0.117, -0.47 to +0.10)
973	O2a mean, ridge O5a      pearson mean R -0.0971 (SD 0.116, -0.40 to +0.13); spearman mean R -0.1165 (SD 0.120, -0.47 to +0.12)
974	
975	--- OUT []
976	O2a mean, ridge O5b      pearson mean R -0.0975 (SD 0.117, -0.40 to +0.13); spearman mean R -0.1158 (SD 0.119, -0.47 to +0.12)
977	authors' windows         pearson mean R -0.1543 (SD 0.145, -0.48 to +0.13); spearman mean R -0.1542 (SD 0.148, -0.53 to +0.12)
978	deposited y              pearson mean R -0.1602 (SD 0.139, -0.48 to +0.12); spearman mean R -0.1605 (SD 0.145, -0.53 to +0.12)
979	trials with RT above 1200 ms, cut at 1200: 1373 of 7377
980	
[... 470 more lines not kept]
```

```
1	
2	##### [0] markdown
3	# Confidence in perceptual decisions: fMRI
4	
5	Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the second of two notebooks. `behaviour_eeg.ipynb` holds the behaviour, the EEG and the race model, and the checks of the EEG files.
6	
7	Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot. Files are streamed from the addresses pinned to that snapshot.
8	
9	Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M6 (a method) and O10 (a detail the paper leaves open, with its readings) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.
10	
11	Outside inputs. The MNI152 template and the Harvard-Oxford atlas of FSL, from TemplateFlow. The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944) holds their amplitudes and group maps. These are used for variants and for comparison, never for an outcome.
12	
13	| Claims in this notebook | Status |
14	|---|---|
15	| fig4a-ratings-positive-decision, ratings-negative-decision, fig4b-ratings-negative-rating-phase, ratings-positive-rating-phase | tested |
16	| fig5-vmpfc, fig5-precentral, vmpfc-not-in-ratings, fig5s1-pcc-without-ratings, rating-phase-no-vmpfc, fig5s2-rating-phase-clusters | tested |
17	| fig5s3-regressor-correlation, regressor-vif | tested |
18	| fig5s4-separate-phase-glms, fig5s5-out-of-sample-regressor, response-regressor-control, fig6-ppi | tested |
19	
20	No claim is blocked. The group maps have 23 subjects, because the dataset has no EEG of subject 1 and every model but one needs it.
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f.txt",
 "offset": 481
}
```

```
481	      deposited y, 24 subjects, aaa   1/1     +         2      384          2.8            0.58
482	deposited y, shifted, 24 subj., cba   1/1     +         5     3299          4.0            0.79
483	                      deposited map   1/1     +         2      745          3.4            1.00
484	
485	positive clusters, adopted reading: [] ; negative: [(256, [48, -12, 48], 3.33)]
486	deposited map: cluster of 745 voxels, peak [-8, 40, -14] (Z 3.36), 0 mm from the paper's; voxels in subcallosal cortex 158, in accumbens 3
487	authors' windows, shifted y, cba: cluster of 1248 voxels, peak [-4, 34, -16] (Z 3.68), 7 mm from the paper's; voxels in subcallosal cortex 319, in accumbens 0
488	deposited y, shifted, 24 subj., cba: cluster of 3299 voxels, peak [-6, 34, -18] (Z 4.04), 7 mm from the paper's; voxels in subcallosal cortex 416, in accumbens 0
489	
490	--- OUT []
491	deposited y, 24 subjects, aaa: cluster of 384 voxels, peak [-20, 22, -16] (Z 3.33), 22 mm from the paper's; voxels in subcallosal cortex 43, in accumbens 2
492	
493	
494	##### [18] code
495	peaks_table("precentral", 1, YROWS)
496	--- OUT []
497	                                map found which  clusters  largest Z near peaks
498	                        adopted cba   0/1     .         0        0          0.9
499	                                aaa   0/1     .         0        0          0.5
500	                                aab   0/1     .         0        0          0.6
[... 522 more lines not kept]
```

**Agent**

I've read the whole notebook. Next I'm checking the key passages in the paper, testing the helpers on synthetic data, and checking the archive metadata.

**Agent calls Bash**

```bash
cd  grep -n -i -E "peak|leave-one|window|regulari|weighted least|100 ms before|missed|invalid|demean|orthogonal|boxcar|absolute|temporal deriv|parametric|mean-cent|normalis|normaliz|seed|bend|quantile|deadline|psychophys|post-hoc|equal bins|removed.*trials|trial-locked|preceding" paper/10.7554-elife.38293.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/arch.py <<'E'
import sys; sys.path.insert(0,'
import requests, json
q='{ snapshot(datasetId:"ds002739",tag:"1.0.0"){ files(recursive:true){ filename size id urls } } dataset(id:"ds002739"){ snapshots{tag} } }'
d=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120).json()
F={f['filename']:f for f in d['data']['snapshot']['files']}
print(d['data']['dataset'],len(F))
for k in sorted(F):
    if 'EEG_data' in k and k[:6] in('sub-01','sub-02','sub-03','sub-04'): print(k,F[k]['size'],F[k]['id'])
    if 'anat' in k and k[:6] in ('sub-24','sub-01'): print(k,F[k]['size'])
for f in ('README','CHANGES','task-main_bold.json','dataset_description.json'):
    print('=====',f); print(requests.get(F[f]['urls'][0],timeout=60).text)
E
python3 $TMPDIR/arch.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/arch.py", line 2, in <module>
    import requests, json
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy,scipy,pandas;print(numpy.__version__,scipy.__version__)
try:
  import numba;print('numba')
except Exception as e:print(e)
try:
  import nibabel;print('nib')
except Exception as e:print(e)"; nproc
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy,scipy,pandas;print(numpy.__version__,scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
4
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v 2>&1 | tail -2; v/bin/pip install -q numpy scipy pandas requests numba nibabel 2>&1 | tail -3; v/bin/python arch.py
```

**Agent calls Bash**

```bash
cd  f=paper/10.7554-elife.38293.txt; for p in "Az\b.{0,200}peak|peak.{0,200}Az" "100 ms before|at least 100" "leave-one" "missed|valid trials" "largest|visual inspection|search" "strongest correlation" "boxcar" "active behavioural" ; do echo "=== $p"; grep -o -i -E ".{0,350}($p).{0,350}" $f | head -8; done
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
{'snapshots': [{'tag': '1.0.0'}]} 226
sub-01/EEG/EEG_data_sub-01_run-01.mat 782152983 MD5E-s782152983--451326e9e16df21820175b647c33073e.mat
sub-01/EEG/EEG_data_sub-01_run-02.mat 790927472 MD5E-s790927472--9aef8d4453742545ea561c8aa1b1d3d9.mat
sub-01/anat/sub-01_T1map.nii.gz 11076739
sub-02/EEG/EEG_data_sub-02_run-01.mat 792268492 MD5E-s792268492--690a5353c87e9d291388a1a3f7d49b6f.mat
sub-02/EEG/EEG_data_sub-02_run-02.mat 792685917 MD5E-s792685917--ff536fbdf79c1ff6d8f56c0e87ae7558.mat
sub-03/EEG/EEG_data_sub-03_run-01.mat 792268492 MD5E-s792268492--ad05b4f79665bbfc2132ecb76e9b629d.mat
sub-03/EEG/EEG_data_sub-03_run-02.mat 792685917 MD5E-s792685917--bc69f7c624b677aa9e77e832d5411b78.mat
sub-04/EEG/EEG_data_sub-04_run-01.mat 778757982 MD5E-s778757982--195fb142bdd7780ce6ddf8d6d4add1d4.mat
sub-04/EEG/EEG_data_sub-04_run-02.mat 778239320 MD5E-s778239320--ae13429ba82fe5ca1b03cf5400605cb2.mat
sub-24/anat/sub-24_run-01_T1map.nii.gz 1309954
sub-24/anat/sub-24_run-02_T1map.nii.gz 10435514
===== README
OpenNeuro curator note: This dataset was previously accessible at ds001512. The dataset was reuploaded due to privacy considerations. 

EEG

EEG_data contains preprocessed EEG data (see below for preprocessing details). EEG_events contains event times and behavioural data. There is a file for each of the two experimental sessions of each subject.
[... 94 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

The archive metadata agrees with the notebook. Next: the exact Methods paragraphs, and synthetic tests of the helpers, run in parallel.

**Agent calls Bash**

```bash
cd  f=paper/10.7554-elife.38293.txt; grep -n -E "reweighted|we first|equal(ised|ized)? |P REPEAT|quantiles|287|simulat|collinear|convolved regressors|mediat.*bootstrap|Slepian|LL =|KS" $f | cut -c1-3500 | tail -n +1 | head -40 | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t1.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'
import numpy as np, confeeg as E
def data(rng,n=90,c=40,sig=.25):
    lab=np.r_[np.ones(n//2,bool),np.zeros(n-n//2,bool)]
    A=rng.normal(size=(c,c))/np.sqrt(c)
    x=np.cumsum(rng.normal(size=(n,c,60)),2)*.15+rng.normal(size=(n,c,1))
    x=np.einsum('dc,nct->ndt',A,x); x[lab]+=sig*A[:,:1]
    return x,lab
for sig in (0,.5):
  for av in (False,True):
    r=[]
    for s in range(3 if not av else 4):
        x,l=data(np.random.default_rng(s),n=150 if not av else 150,c=40,sig=sig)
        ex=E.auc(E.loo_exact(x[:, :, ::4],l,average=av),l); row=[ex]
        for st in (1,2,6):
            w,W,ok=E.fit_window(x[:,:,::4],l,average=av,steps=st); row.append(E.auc(E._out(W,x[:,:,::4].mean(2)),l))
        w,_,_=E.fit_window(x[:,:,::4],l,loo=False,average=av); row.append(E.auc(x[:,:,::4].mean(2)@w[:-1],l)); r.append(row+[ok])
    print('sig',sig,'average',av,'exact,1,2,6 steps,insample,ok'); print(np.round(np.array(r,float),3),flush=True)
E
cat > t2.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'
import numpy as np, confeeg as E, confmodel as M
from scipy import stats
rng=np.random.default_rng(0)
# KS
a,b=np.sort(rng.normal(size=300)),np.sort(rng.normal(.3,size=500))
print('ks',M._ks(a,b),stats.ks_2samp(a,b).statistic,np.exp(M.ks_logp(M._ks(a,b),300,500)),stats.ks_2samp(a,b,method='asymp').pvalue)
# bend vs type-1
p=[M.bend(rng.normal(size=24),rng.normal(size=24))[1] for _ in range(4000)]; print('bend FPR',np.mean(np.array(p)<.05), 'bend r=.8 example',M.bend(*(lambda z:(z[0],.8*z[0]+.6*z[1]))(rng.normal(size=(2,5000)))))
# rm anova FPR
print('rm F FPR',np.mean([E.rm_anova(rng.normal(size=(24,3)))[1]<.05 for _ in range(3000)]))
# mediation null + strong
print('med null FPR (bc,pct)',np.mean([[ (o:=M.mediation(*rng.normal(size=(3,24)),rng,1000))['bc'][2]<.05,o['pct'][2]<.05] for _ in range(300)],0))
x=rng.normal(size=24);m=x+.5*rng.normal(size=24);y=m+.5*rng.normal(size=24);print(M.mediation(x,m,y,rng))
# race recovery
t,ok,de=M._simulate(np.random.default_rng(1),.8,76.,1.4,20000);print('race acc',ok.mean(),'rt',t.mean(),'de c/e',de[ok].mean(),de[~ok].mean())
# groups, peak
g=E.confidence_groups(np.r_[np.full(20,1),np.full(20,2),np.full(5,3),np.full(30,4),np.full(100,5),np.full(60,8)]);print('groups',np.bincount(g))
z=np.zeros(len(E.CENTRES));z[E.CENTRES==700]=.6;z[E.CENTRES==880]=.9;print('peak',E.peak(z,1000,'a'),E.peak(z,1000,'b'))
E
cat > t3.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'
import numpy as np, conffmri as F
from scipy import stats
h=F._H; print('hrf peak s',h.argmax()*F.DT,'sum',h.sum())
x=F.convolved([100.],.1); print('stick peak vol',x.argmax(),'-> t',x.argmax()*2+1)
t=np.arange(771)*2.
print('HP gain 50s,100s,200s,linear',[round(float(np.std((F.HP@np.sin(2*np.pi*t/p))[100:-100])/.7071),3) for p in (50,100,200)],np.abs(F.HP@t).max())
rng=np.random.default_rng(0)
v=rng.gamma(2,.5,(23,20000)); c=rng.normal(size=v.shape)*np.sqrt(v+.5)
z=F.flame1(c,v); print('flame null sd',z.std(),'P|z|>1.96',(abs(z)>1.96).mean(),'P>2.57',(abs(z)>2.57).mean())
z=F.flame1(rng.normal(size=v.shape)*np.sqrt(v),v); print('flame s2=0',z.std(),(abs(z)>1.96).mean())
# first level: AR noise, check whitening + t calibration
mask=np.ones((14,14,10),bool); n=mask.sum()
e=np.zeros((n,771),'f4'); w=rng.normal(size=(n,771))
for k in range(1,771): e[:,k]=.4*e[:,k-1]+w[:,k]
e=(e@F.HP.T).astype('f4'); e-=e.mean(1,keepdims=True)
on=np.arange(10,1500,9.5)+rng.uniform(0,2,157); a=rng.normal(size=157)
cols={'s':F.convolved(on,.1),'m':F.convolved(on,.1,a)}
true=.5; y=(e+true*50*np.outer(np.ones(n),F.HP@cols['m'])).astype('f4'); y-=y.mean(1,keepdims=True)
q=F.Run(y,cols,['s','m'],mask); b,vv=q.fit(['s','m'],['s','m'])['m']; tt=(b-25)/np.sqrt(vv)
print('beta mean',b.mean(),'(25) t sd',tt.std())
b0,_=q.fit(['s','m'],['m'],{'m':('s',2.)})['m']; b1,_=F.Run(y,{'s':cols['s'],'m':cols['m']+2*cols['s']},['s','m'],mask).fit(['s','m'],['m'])['m']; print('mix agrees',np.abs(b0-b1).max())
E
(timeout 170 v/bin/python t1.py > o1.txt 2>&1 & timeout 100 v/bin/python t2.py > o2.txt 2>&1 & timeout 100 v/bin/python t3.py > o3.txt 2>&1 & wait); cat o1.txt o2.txt o3.txt
```

```
sig 0 average False exact,1,2,6 steps,insample,ok
[[0.585 0.586 0.586 0.585 0.847 1.   ]
 [0.567 0.568 0.567 0.567 0.843 1.   ]
 [0.557 0.557 0.558 0.557 0.853 1.   ]]
sig 0 average True exact,1,2,6 steps,insample,ok
[[0.586 0.587 0.588 0.586 0.852 1.   ]
 [0.57  0.573 0.572 0.57  0.845 1.   ]
 [0.583 0.585 0.585 0.583 0.856 1.   ]
 [0.38  0.381 0.381 0.38  0.747 1.   ]]
sig 0.5 average False exact,1,2,6 steps,insample,ok
[[0.577 0.579 0.578 0.577 0.847 1.   ]
 [0.641 0.643 0.642 0.641 0.875 1.   ]
 [0.638 0.639 0.639 0.638 0.888 1.   ]]
sig 0.5 average True exact,1,2,6 steps,insample,ok
[[0.576 0.577 0.577 0.576 0.855 1.   ]
 [0.632 0.634 0.634 0.632 0.877 1.   ]
 [0.663 0.666 0.666 0.663 0.894 1.   ]
 [0.458 0.458 0.458 0.458 0.79  1.   ]]
ks 0.16666666666666663 0.16666666666666669 4.921920871921663e-05 4.936758321842762e-05
bend FPR 0.055 bend r=.8 example (0.7698191091871976, 0.0)
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t4.py <<'E'
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'
import numpy as np, confeeg as E
from importlib import reload
rng=np.random.default_rng(0)
for n in (130,170,250):
    c=63; lab=np.arange(n)<n//2; x=rng.normal(size=(n,c,1))+.25*lab[:,None,None]*rng.normal(size=(1,c,1))
    for rg in (False,True):
        w,W,ok=E.fit_window(x,lab,average=True,ridge=rg,steps=6); y=E._out(W,x[:,:,0])
        w2,W2,_=E.fit_window(x,lab,average=True,ridge=rg,steps=2); y2=E._out(W2,x[:,:,0])
        ex=E.loo_exact(x,lab,average=True)
        print(n,'ridge',rg,'ok',ok,'Az exact %.3f 2-step %.3f 6-step %.3f'%(E.auc(ex,lab),E.auc(y2,lab),E.auc(y,lab)),'|y| max exact %.3g 6-step %.3g'%(abs(ex).max(),abs(y).max()),flush=True)
E
cat > t5.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd, confeeg as E
def sim(rng,k):
    d=rng.integers(1,3,320); d[160:]=d[:160]; y=rng.normal(size=320); ch=np.zeros(320,int)
    for i in range(320):
        p=.75
        c=d[i] if rng.random()<p else 3-d[i]
        if i%160 and rng.random()<k*max(0,y[i-1]): c=ch[i-1]
        ch[i]=c
    return y,pd.DataFrame(dict(run=np.repeat([1,2],160),trial=np.tile(np.arange(1,161),2),choice=ch,direction=d,accuracy=(ch==d).astype(int)))
for k in (0,.4):
    rng=np.random.default_rng(1); m=[]
    for _ in range(60):
        y,t=sim(rng,k); m.append(E.p_repeat(y,t,'same',rng,draws=100)+E.p_repeat(y,t,'opposite',rng,draws=100))
    print('effect',k,'same/opposite thirds',np.mean(m,0).round(3))
E
cat > t6.py <<'E'
import zipfile,re,html
z=zipfile.ZipFile('paper/10.7554-elife.38293.supp-elife-38293-supp1.docx')
x=z.read('word/document.xml').decode()
rows=re.findall(r'<w:tr[ >].*?</w:tr>',x,re.S)
for r in rows: print(' | '.join(''.join(re.findall(r'<w:t[^>]*>([^<]*)',c)) for c in re.findall(r'<w:tc>.*?</w:tc>',r,re.S)))
E
cat > t7.py <<'E'
import requests
q='{ snapshot(datasetId:"ds002739",tag:"1.0.0"){ files(recursive:true){ filename size urls } } }'
F={f['filename']:f for f in requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=100).json()['data']['snapshot']['files']}
g=lambda s,r,a:requests.get(F[f'sub-{s:02d}/EEG/EEG_data_sub-{s:02d}_run-{r:02d}.mat']['urls'][0],headers={"Range":f"bytes={a}-{a+9999}"},timeout=60).content
for r in (1,2):
    print(r,g(2,r,0)[:116],g(3,r,0)[:116],[g(2,r,a)==g(3,r,a) for a in (128,123456789,700000001)],'1 vs 3:',g(1,r,123456789)==g(3,r,123456789))
E
for i in 4 5 6 7; do timeout 100 v/bin/python t$i.py > o$i.txt 2>&1 & done; wait; cat o4.txt o5.txt o6.txt o7.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verifier report, round 1: gherman-2018 on ds002739 v1.0.0

There are 46 claims in the claims file. My outcomes are 29 reproduced, 7 partially_reproduced, 10 not_reproduced and 0 blocked.

"Adopted" means the author's readings: EEG `O2a samples O5a` and GLM `cba`. EEG claims have n = 23. Cell numbers are BE for `behaviour_eeg.ipynb` and FM for `fmri.ipynb`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| link-design | partially_reproduced | 24 subjects, 2 × 160 trials, 0.0395 invalid. Subject 1's two runs have no usable EEG, which is within "up to three runs" (BE 8, 9, 15). Subject 2's EEG is present but misfiled. |
| link-dryad-behaviour | reproduced | 24 of 24 match on rating and accuracy, with an RT difference of 0 (BE 17). |
| behaviour-rt-accuracy | reproduced | 994.3 ms and 75.97%. |
| fig1b-full-scale | reproduced | 22 of 24 subjects used all nine ratings. |
| fig1c-confidence-accuracy | reproduced | R = 0.297, t(23) = 13.89. |
| fig1d-confidence-rt | reproduced | R = -0.268, t(23) = -7.79. |
| ratings-autocorrelation | reproduced | R² is 0.072, 0.064 and 0.064, all within 0.063 to 0.077. |
| ratings-identical-blocks | reproduced | R = 0.022, p = 0.247. |
| fig2a-peak-time | not_reproduced | Mean peak is 488 ms (O5a) or 506 ms (O5b) against 708 ± 70.8. The other decoder readings are unreliable (B1). |
| fig2a-topography | partially_reproduced | 2 centroparietal sites in the top 16 (adopted). O5b gives 3 to 4. About 5.8 are expected by chance, so even the pass mark of 3 is weak. |
| fig2s1-rating-locked | reproduced | Maximum 0.5535 (stimulus) against 0.5364 and 0.5410 (prompt). See B6. |
| fig2b-medium-between | reproduced | -0.43 < 0.55 < 1.22, both p < 1e-8. |
| fig2s2-medium-between-out-of-sample | reproduced | 0.15 < 0.55 < 0.78, p = 6e-5 and 2e-4, under O8a and O8b. |
| out-of-sample-agreement | reproduced | R = 0.873 (Pearson) and 0.867 (Spearman). The lower limit is 0.837. |
| fig2c-component-predicts-accuracy | reproduced | t(22) = 6.65 raw and 6.88 z-scored. |
| fig2d-correct-above-error | reproduced | t(22) = 7.47, in 22 of 23 subjects. |
| fig2e-correct-trials-only | reproduced | Order holds, both p < 1e-7. |
| error-trials-only | reproduced | Order holds, both p < 1e-7, no subject left out. |
| component-stimulus-duration | partially_reproduced | Adopted: -0.121 (Pearson) and -0.133 (Spearman), outside -0.165 to -0.135. See B7. |
| component-autocorrelation | reproduced | R² = 0.0269 under O9a, within 0.025 to 0.035. O9b and c give 0.023. About 0.021 is expected with no relation. |
| fig2f-alpha-no-effect | reproduced | p = 0.294 (main) and 0.103 (O13b). |
| component-identical-blocks | reproduced | R = -0.020, p = 0.213. |
| fig2g-repeat-same-direction | partially_reproduced | ANOVA p = 0.002 with High above Low, but corrected Low-High p = 0.157. All six ways and five seeds agree. |
| repeat-no-overall-effect | reproduced | p = 0.147. The deposited y gives p = 0.015 in the same code. |
| repeat-no-effect-opposite-direction | reproduced | p = 0.421. |
| fig3b-model-accuracy | reproduced | Median R = 0.752. Other seeds give 0.721 to 0.754. |
| fig3c-model-rt | reproduced | Mean R = 0.969. Every subject has p < 0.05 in all fits. |
| fig3d-model-neural-confidence | not_reproduced | Median R = 0.18, p = 0.42. No seed set has a median p below 0.23. |
| mediation | not_reproduced | Indirect effect p = 0.24 (bias-corrected) and 0.31 (percentile). Path a is also not significant. |
| yconf-rating-correlation | reproduced | Pearson R = 0.391, SD 0.074. |
| fig4a-ratings-positive-decision | partially_reproduced | 7 of 12 peaks under `cba`. Depends on the reading (B2). |
| ratings-negative-decision | reproduced | 4 of 5 under `cba`. Depends on the reading (B2). |
| fig4b-ratings-negative-rating-phase | reproduced | 23 of 25 under `cba`. Depends on the reading (B2). |
| ratings-positive-rating-phase | reproduced | 4 of 5 under `cba`. Depends on the reading (B2). |
| fig5-vmpfc | not_reproduced | No cluster in any of the 12 readings. Z near the peak is at most 0.5. |
| fig5-precentral | not_reproduced | No cluster in any reading. Z is at most 0.9. |
| vmpfc-not-in-ratings | reproduced | No overlap in either model under `aaa`, the reading the criterion fixes. Very fragile (B3). |
| fig5s1-pcc-without-ratings | not_reproduced | 0 voxels with and without Ratings_DEC, in all 12 readings. |
| rating-phase-no-vmpfc | reproduced | Maximum absolute Z is 0.86 under `aaa`, with no overlap in any reading. |
| fig5s2-rating-phase-clusters | not_reproduced | 0 of 5 regions in all readings. |
| fig5s3-regressor-correlation | reproduced | -0.1295 (O10c, high-pass), and the criterion accepts one reading. Demeaned ratings give +0.41 to +0.47. |
| regressor-vif | partially_reproduced | 1.79 to 1.87 under the fixed readings (2.97 to 3.04 under `cba`). Outside 3.21 to 3.93 but below 5. |
| fig5s4-separate-phase-glms | not_reproduced | Part A (VMPFC) fails in every reading, and both passing grades need it. |
| fig5s5-out-of-sample-regressor | not_reproduced | Neither region is found, under O8a or O8b. |
| response-regressor-control | not_reproduced | Neither region is found. The y map itself barely changes (r = 0.993). |
| fig6-ppi | partially_reproduced | 3 of 4 with the sphere seed (voxel choices a and d), 1 of 4 with c. The seed is a substitute (B4). |

**Blocked claims.** The notebook treats none as blocked, and I agree. I queried the archive:
- Only snapshot 1.0.0 exists, with 226 files.
- The sub-02 and sub-03 EEG files have equal sizes but different checksums. Their first 116 header bytes differ in creation time.
- Three 10 kB pieces per run are identical between them. This supports the notebook's duplicate finding.
- No other file in the snapshot could hold subject 1's EEG.

## B. Problems

1. **[affects a conclusion] The O4b decoder readings are not validly computed** (`fit_window`, `az_curve`, `at_window`).
   - The leave-one-out weights are a few undamped Newton steps from the full fit. This works for the adopted `samples` decoder: my synthetic Az agreed with exact refitting to within about 0.003.
   - It fails when trials are separable or nearly so. With 63 channels and 130 to 250 trials, exact Az was 0.71 to 0.88. The code gave 0.18 to 0.44 without a penalty and 0.94 to 1.00 with ridge.
   - The notebook shows the same failure. In BE 37 the out-of-sample Low mean is +110 and High is -108. In BE 41 R is 0.44 to 0.49.
   - All `mean` and `mean, ridge` peaks (382 to 401 ms) and everything built on them should be disregarded. "Not reproduced under every reading" is therefore unproven for fig2a-peak-time.
   - The adopted-reading outcomes are unaffected.
   - `loo_exact` is described as the check of this step, but no cell runs it.

2. **[affects a conclusion] Four ratings-map outcomes depend on the O10 choice** (FM 7, 10, 11, 13, 14).

   | Claim | `cba` | `aaa` |
   |---|---|---|
   | fig4a-ratings-positive-decision | 7/12, partial | 12/12, reproduced |
   | ratings-negative-decision | 4/5, reproduced | 1/5, not reproduced |
   | fig4b-ratings-negative-rating-phase | 23/25, reproduced | 18/25, partial |
   | ratings-positive-rating-phase | 4/5, reproduced | 2/5, not reproduced |

   - O10c was picked because it yields the paper's -0.13, which is itself a tested claim. The deposited regressor was also cited. This is a reasonable inference, but it is circular for fig5s3-regressor-correlation.
   - The statement that the choice came before any group map cannot be verified.
   - Both outcomes should be stated for these claims.

3. **[affects a conclusion] vmpfc-not-in-ratings rests on a hair's breadth and on a different GLM reading** (FM 22).
   - Under `aaa` the sphere's maximum Z prints as 2.57, equal to the threshold.
   - In the full model, all 11 other readings overlap. Under the adopted `cba`, all 257 voxels are significant in both models.
   - Inside the authors' own cluster, even `aaa` overlaps by 189 and 232 voxels.
   - The criterion gives "reproduced", but the evidence does not support an absence.

4. **[affects a conclusion] The fig6-ppi seed is not the one in the criterion** (FM 2, 37).
   - The criterion takes the seed from the group VMPFC cluster, which was not found. The author used an 8 mm sphere at the printed peak.
   - The claims file allows that fallback only for the two absence claims, so it is the author's assumption.
   - The outcome changes with voxel choice (3/4 or 1/4). Choice b could not be run, because 46 runs had no seed voxels.
   - Centrings i and ii are algebraically the same model, so they are not two independent readings.

5. **[affects a conclusion] The paper's peak-window rule cannot be recovered, and the y_CONF fMRI claims depend on it** (BE 29, FM 17).
   - The authors' own Az curves under the stated rule give 598 ms, not 708. Only 10 of 24 of their windows match the rule (O5a), and 5 end too late.
   - The legend says the period ends "on average" at least 100 ms before mean RT. That could be a group-level condition, a reading O5 does not list. This is a gap in the claims file.
   - The authors' windows alone do not recover the VMPFC. They do so only with y shifted so its minimum is 0 (1248 voxels).
   - The shift makes missed trials count as the lowest confidence. The write-up should say that the VMPFC effect appears to depend on this coding.

6. **[does not affect a conclusion] The fig2s1 margin comes from the last window** (BE 34). The stimulus-locked maximum is at 1000 ms, after many subjects' mean RT. At the printed 100 ms steps before that, the curve is at most 0.531, below both prompt-locked maxima. The criterion as written is still met. The two curves also use different numbers of leave-one-out steps (2 and 1), which my tests show is negligible.

7. **[does not affect a conclusion] component-stimulus-duration is borderline** (BE 47). O5b with Spearman gives -0.1352, just inside the -0.135 limit. The criterion cites only O1, so I kept the adopted window and "partial". If O5 readings count, it is "reproduced".

8. **[does not affect a conclusion] Convergence is not reported** (BE 28, 29). The text says many O4b windows are separable, but `out["bad"]` is never printed. The "not converged" column covers only the chosen window's full fit.

9. **[does not affect a conclusion] FSL is replaced by custom code** (`conffmri.py`). FNIRT and boundary-based registration become ANTs, and FILM and FLAME 1 are rewritten. This is disclosed. My synthetic checks were acceptable:
   - First-level t had an SD of 1.03.
   - The group false-positive rate was 5.6% at |Z| > 1.96.
   - The high-pass filter and the amplitude-mixing step were correct.
   - The deposited rating-phase map correlates 0.86 with the one here.

10. **[does not affect a conclusion] Subject 1 is dropped even where EEG is not needed** (FM 8). The rating-phase-only GLM uses neither y nor alpha, so part C of fig5s4 could have had 24 subjects.

11. **[does not affect a conclusion] Event-to-BOLD identity is unconfirmed for two runs** (FM 5): subject 6 run 2 and subject 11 run 1. The notebook says so.

**Other checks**
- I found no hard-coded results. Deposited values are kept as variants, except that subject 1's deposited amplitudes enter the 24-subject variant maps and the common voxel mask.
- Tests of the KS statistic, bend correlation, repeated-measures ANOVA, mediation and `p_repeat` on synthetic data showed no errors.
- The peak coordinates in the claims file match Supplementary file 1.
- Apart from the O5 gap in B5, I found no misreading of the paper in the passages I checked.

## C. What I could not check

- **Valid O4b results.** Needed: Az curves and peaks from exact refitting (`loo_exact`) or a damped solver, plus a `loo_exact` comparison on real windows for the adopted decoder.
- **Registration quality.** Only correlations are shown, and EPI-to-template values are low (0.14 to 0.37). Needed: outline overlays per subject, at least for subjects 6 and 9, and coverage of the orbitofrontal and VMPFC area.
- **Whether missed trials drive the shifted-y VMPFC effect.** Needed: the shifted-y model with missed trials in their own regressor.
- **Robustness of vmpfc-not-in-ratings.** Needed: the unrounded maximum Z and the distance from the sphere to the nearest significant cluster under `aaa`.
- **When the `cba` reading was chosen.** No output can show this.
- **Real-data numbers.** I did not download the dataset or re-run the notebook, so these rest on its stored outputs.

## End of run

25 turns, 4 minutes, $2.20 at API prices, result: success.
