# feng-2021 · verifier-1 · run 53033006880

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v null | head -60; wc -c paper/* *.py *.yaml *.json *.ipynb 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cut -c1-1500 feng-2021.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/776a3f32-50ea-4d76-9318-1b6a98d5f6fc/tool-results/bdeksj15v.txt

Preview (first 2KB):
# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
# underlying the acquisition of distinct auditory category structures", NeuroImage,
# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
# those of the main figures.
#
# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat ds003764.py behaviour.py groupstats.py
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/776a3f32-50ea-4d76-9318-1b6a98d5f6fc/tool-results/bal2zdny1.txt

Preview (first 2KB):
"""Streaming access to OpenNeuro ds003764, version 1.0.5 (doi:10.18112/openneuro.ds003764.v1.0.5).

The archive's API lists this snapshot wrongly (many directories return the files of another one), so the
snapshot's files are taken from its git tag instead. The tag's tree holds the small files, and for every large
file a link that names its size and MD5. The S3 object version with that size and MD5 is then read by its
versionId, never by the unversioned key, and the MD5 of what was read is checked. Everything stays in memory.

Outside resources, pinned by MD5 below: the AAL2 atlas (the paper's ROI atlas, "Rolls et al., 2015", Methods,
Univariate activation analysis, last paragraph) and the MNI152NLin2009cAsym template of TemplateFlow with its
tissue priors (a standard choice for the normalization; the paper used the MNI template of SPM12)."""
import collections, gzip, hashlib, io, re, tarfile, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
import nibabel as nib
import numpy as np
import pandas as pd

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat imaging.py
```

```
"""Image processing for ds003764, compiled with numba so that 60 participants fit in one notebook.

The paper used SPM12 (MATLAB). Each step below follows the Methods, with an equivalent where SPM's own code cannot run:
- Realignment to the first volume, 6 mm FWHM smoothing (univariate only), canonical HRF without derivatives, 128 s
  high pass, AR(1), six movement parameters, run mean, a regressor per outlier scan (outside 3 SD of the run's global
  mean, or composite movement above 1 mm), gray-matter mask (Methods, Univariate activation analysis, paragraphs 1, 2).
- Coregistration maximizes normalized mutual information (SPM's cost). Normalization is an affine fit and a greedy
  diffeomorphic registration with local cross-correlation to the MNI152NLin2009cAsym template at 3 mm, in place of
  SPM's unified segmentation: a substituted method. Tissue classes come from a mixture model with template priors.
- Regressors: sound; correct feedback; incorrect feedback (Methods). Events have zero duration, as the events files
  give. Feedback after no response is open: a regressor of its own (main), or unmodelled (variant). Both are returned.
- Single trials: least-squares-single GLMs on realigned unsmoothed native images, t maps, with one regressor for the
  trial's sound and one for all other events (Methods, stRSA, paragraph 2, "LSS").
- Searchlight: the t maps of a sound averaged over the two blocks of a window, radius 3 voxels, 1 - Pearson, Spearman
  with the perceptual RDM, Fisher z. The averaging and the radius are those of the authors' code in the dataset,
  derivatives/stRSA_codes/stRSA_sl_LSS.m (O7a, O8a).
- Assumptions: the gray-matter mask is P(GM) > 0.2. The scan-to-scan composite movement is the largest displacement of
  six points on the head's box (as the ART toolbox does). Global mean and SD are taken per run.
- Standard choices that cannot change a result: 16 bins per TR, sampling at bin 8 (SPM defaults), optimizer settings.
- Group grid: 3 mm, 53 x 63 x 
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('reproduce_feng_2021.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type']);print(''.join(c['source']))
  for o in c.get('outputs',[]):
    d=o.get('data',{});t=o.get('text') or d.get('text/plain') or o.get('traceback') or ''
    print('--out',list(d));print(''.join(t)[:9000])
" > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/776a3f32-50ea-4d76-9318-1b6a98d5f6fc/tool-results/bghlfonti.txt

Preview (first 2KB):
  1985  24113 156481 /tmp/claude-1001/nb.txt
===== 0 markdown
# Reproducing Feng et al. (2021) from OpenNeuro ds003764

Paper. Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

Dataset. [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

Files. The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
each file is read from the archive by the S3 version whose size and MD5 the tag names (`ds003764.py`).

[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "feng-2021.yaml",
 "limit": 330
}
```

```
1	# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
2	# underlying the acquisition of distinct auditory category structures", NeuroImage,
3	# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-31, protocol as stated in docs/protocol.md.
7	#
8	# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
9	# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
10	# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
11	# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
12	# those of the main figures.
13	#
14	# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
15	# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
16	# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
17	# sound maps (S5) and the inverted-U variants (S6). The main findings, their statistics and the Methods
18	# are in the main text, so claims were written. The claims whose maps are only in the supplement
19	# (figs4a, figs4b, figs5a, figs5b, figs5cd) and brsa-increases-over-blocks rest on the sentences of the
20	# Results. The results of the inverted-U variants (Figure S6B) are not stated in the text and have no
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "feng-2021.yaml",
 "offset": 331
}
```

```
331	  source: Methods, Behavioral data modeling, paragraph 2; Figure 2A
332	  quote: >-
333	    the correlation between the II and RB RDMs is almost at the ceiling ( r = 0.97, P < 0.001), as
334	    expected
335	  statistics:
336	  - test: correlation of the two RDMs
337	    statistic: r = 0.97
338	    p: 0.001
339	    p_relation: "<"
340	  expected:
341	    quantity: correlation of the II and RB perceptual RDMs
342	    value: 0.97
343	    tolerance: 0.097
344	  criterion: >-
345	    The perceptual RDM of each structure as in the header, correlated over the unique pairs of the 40
346	    sounds. The II sounds are the RB sounds rotated by 45 degrees, so the sounds must be paired by that
347	    rotation. The coefficient is not named; the readings are (a) Pearson and (b) Spearman, the one the
348	    paper uses for every other RDM comparison. Reproduced when one is within tolerance. A tolerance of
349	    10% is wide for a correlation this near 1, so the value itself is reported.
350	- id: fig3a-ii-learners-use-ii-strategies
[... 711 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "behaviour.py"
}
```

```
1	"""Behaviour of ds003764: the mixed model, the perceptual RDMs and the decision-bound strategy models.
2	
3	Where the methods come from:
4	- lme: fixed effects group, block (factor of six levels) and interaction, F tests with 348 residual degrees of
5	  freedom (claims file, Behavioural LME). REML. The random effects are open (O2): an intercept, or an intercept and
6	  a block slope, per participant.
7	- perceptual_rdm: standardized Euclidean distance on the two modulation frequencies. log=True is the Methods'
8	  (Behavioral data modeling, paragraph 2); log=False is what the deposited RDM_II.mat and RDM_RB.mat hold.
9	- strategies: Methods, Model-Based Analyses. Each trial's percept is the stimulus plus isotropic Gaussian noise
10	  (one SD, the last parameter), and the response is the region of the decision bounds it falls in. Maximum
11	  likelihood by Nelder-Mead from several starts, BIC = r ln N - 2 ln L.
12	  Assumptions, for the paper does not give them (the diagrams are in Figure S3, not supplied): the unidimensional
13	  models put three criteria on one dimension. The response orders along a dimension are those of the category means,
14	  with the two categories that share a mean in either order (temporal 1234 or 2134, spectral 3142 or 3412). CC* puts
15	  two criteria on one dimension and one on the other. The optimal CC and LC have their bounds at the centre of the
16	  space. The MDC has four response units with one unit and one coordinate of a second fixed, which leaves five
17	  locations and the noise: the six parameters of the Methods.
18	  Space (O4): stretch=1 fits on the normalized 0 to 1 coordinates, stretch=log(1.33/0.25)/log(10/4) on the log
19	  modulation frequencies (the spectral axis is then that much longer in units of the temporal one).
20	No random numbers are used."""
[... 176 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "groupstats.py"
}
```

```
1	"""Group statistics for ds003764: factorial models over participants x levels, cluster correction, and the region rule.
2	
3	- Cluster FWER 0.05 by random-field theory as SPM12 computes it (spm_P_RF, spm_est_smoothness; Friston et al. 1994,
4	  Worsley et al. 1996). Methods: "cluster-level FWER ... as implemented in the SPM package".
5	- Factorial(subject=True) has a subject factor, so every effect is tested against the within-participant error with
6	  (n-2)(K-1) degrees of freedom. This is what the degrees of freedom in the headers of the deposited maps show
7	  (290 for six blocks, 232 for five windows; O6a). subject=False has group and block cells only (O6b).
8	- Both error models test the group effect on the same error as the block effect, which is not an error between
9	  participants. OneSample with g is the two-sample t-test on participants' means.
10	- The region rule (claims file, header) uses AAL2. The names map to AAL2 regions as REG lists. IFG is the opercular,
11	  triangular and orbital parts (IFG_Orb_2), MFG is Frontal_Mid_2, medial SFG/ACC is Frontal_Sup_Medial and
12	  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak."""
13	import math
14	import numpy as np
15	from scipy import ndimage as ndi, stats
16	from scipy.special import gammaln
17	from imaging import GA, GSH, GX3, ap
18	
19	G18 = ndi.generate_binary_structure(3, 2)
20	def ec(kind, z, df):
[... 132 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ds003764.py"
}
```

```
1	"""Streaming access to OpenNeuro ds003764, version 1.0.5 (doi:10.18112/openneuro.ds003764.v1.0.5).
2	
3	The archive's API lists this snapshot wrongly (many directories return the files of another one), so the
4	snapshot's files are taken from its git tag instead. The tag's tree holds the small files, and for every large
5	file a link that names its size and MD5. The S3 object version with that size and MD5 is then read by its
6	versionId, never by the unversioned key, and the MD5 of what was read is checked. Everything stays in memory.
7	
8	Outside resources, pinned by MD5 below: the AAL2 atlas (the paper's ROI atlas, "Rolls et al., 2015", Methods,
9	Univariate activation analysis, last paragraph) and the MNI152NLin2009cAsym template of TemplateFlow with its
10	tissue priors (a standard choice for the normalization; the paper used the MNI template of SPM12)."""
11	import collections, gzip, hashlib, io, re, tarfile, time, urllib.parse, urllib.request
12	import xml.etree.ElementTree as ET
13	import nibabel as nib
14	import numpy as np
15	import pandas as pd
16	
17	DATASET, VERSION = "ds003764", "1.0.5"
18	TAG = f"https://codeload.github.com/OpenNeuroDatasets/{DATASET}/tar.gz/refs/tags/{VERSION}"
19	BUCKET = "https://s3.amazonaws.com/openneuro.org"
20	AAL2 = ("https://www.gin.cnrs.fr/wp-content/uploads/aal2_for_SPM12.tar.gz", "0a913bcc934dfa2d571b3f27e6bbf48d")
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
===== 0 markdown
# Reproducing Feng et al. (2021) from OpenNeuro ds003764

Paper. Feng G, Gan Z, Yi HG, Ell SW, Roark CL, Wang S, Wong PCM, Chandrasekaran B (2021). Neural dynamics
underlying the acquisition of distinct auditory category structures. *NeuroImage* 244, 118565.
[doi:10.1016/j.neuroimage.2021.118565](https://doi.org/10.1016/j.neuroimage.2021.118565). The claims were written
from the author manuscript in PubMed Central (PMC8785192); the supplement was not available.

Dataset. [OpenNeuro ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5,
[doi:10.18112/openneuro.ds003764.v1.0.5](https://doi.org/10.18112/openneuro.ds003764.v1.0.5). The paper cites no
version. This is the newest published one, and the first versions lack the events files and the raw behaviour.

Files. The archive's API lists this snapshot wrongly, so the file list comes from the snapshot's git tag, and
each file is read from the archive by the S3 version whose size and MD5 the tag names (`ds003764.py`).

What was run. Everything starts from the raw images and events. The paper used SPM12; `imaging.py` does the
same steps with other software, and the normalization is a substitute. The authors' deposited maps, fits and code
(`derivatives/`, `codes/`) are used to settle open details, as the regions of Figures 4B and 4C, and as references
beside the results. They never supply an outcome. There are no random draws, so no seeds.

[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 58000 $TMPDIR/nb.txt | tail -c +29001
```

```
usion patterns become more similar to the perceptual distances between the sounds over training, in both groups.

> the category-perceptual distance RDMs were increasingly correlated with learners' response confusion patterns for both groups

(Results, Behavioral response patterns and learning strategies, paragraph 1 (Figure S2B, not supplied))
===== 37 code
for n, (Y, _) in B.items(): print(f"RDM {n}: II {Y[g==0].mean(0).round(3)}, RB {Y[g==1].mean(0).round(3)}"); lme_row("correlation (a)", Y); lme_row("Fisher z (b)", np.arctanh(Y))
--out []
RDM log: II [0.087 0.165 0.19  0.211 0.217 0.249], RB [0.067 0.11  0.139 0.184 0.18  0.193]
  correlation (a)                    intercept        group F(1,348) = 2.378, p = 0.124; block F(5,348) = 30.709, p = 7.25e-26; inter F(5,348) = 0.673, p = 0.644

--out []
  correlation (a)                    intercept+slope  group F(1,348) = 2.378, p = 0.124; block F(5,348) = 19.958, p = 1.68e-17; inter F(5,348) = 0.763, p = 0.577
  Fisher z (b)                       intercept        group F(1,348) = 2.408, p = 0.122; block F(5,348) = 30.216, p = 1.68e-25; inter F(5,348) = 0.705, p = 0.62

--out []
  Fisher z (b)                       intercept+slope  group F(1,348) = 2.408, p = 0.122; block F(5,348) = 19.400, p = 4.82e-17; inter F(5,348) = 0.795, p = 0.554
RDM raw: II [0.085 0.16  0.184 0.202 0.208 0.236], RB [0.066 0.108 0.133 0.184 0.178 0.192]
  correlation (a)                    intercept        group F(1,348) = 1.824, p = 0.178; block F(5,348) = 29.531, p = 5.44e-25; inter F(5,348) = 0.682, p = 0.637

[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 87000 $TMPDIR/nb.txt | tail -c +58001
```

```
for sf in (True, False):
                A = gs.Factorial(X, g, M, sf); L = A.line("inter", lin6)[0]
                for p in P2:
                    atlas.line(f"{'subject factor' if sf else 'no subject factor'}, F(5), p {p}", A.clusters(A.omni("inter"), "F", 5, p), "fig3b"); atlas.line(f"{'subject factor' if sf else 'no subject factor'}, linear F(1), p {p}", A.clusters(L, "F", 1, p), "fig3b")
                if sf: print(f"  mean linear interaction F inside the deposited clusters {L[D[M] > 0].mean():.2f}, elsewhere {L[D[M] == 0].mean():.2f}")
--out []
deposited map: SPM{F}-filtered: u = 8.001, k = 70 ; F(1,290) at p 0.005 is 8.001; its voxels: 2046
feedback, regressor for no response, complete mask

--out []
  subject factor, F(5), p 0.005                clusters  3, voxels [183, 153, 81]; 3/9 L.PreCG R.MFG L.IPL
  subject factor, linear F(1), p 0.005         clusters  6, voxels [589, 507, 288, 218, 210]; 9/9 L.PreCG R.MFG L.IPL R.IPL mSFG/ACC occipital L.putamen R.putamen caudate
  subject factor, F(5), p 0.001                clusters  1, voxels [104]; 1/9 L.PreCG
  subject factor, linear F(1), p 0.001         clusters  9, voxels [188, 154, 66, 59, 58]; 6/9 L.PreCG R.MFG L.IPL R.IPL occipital L.putamen
  mean linear interaction F inside the deposited clusters 7.60, elsewhere 2.54

--out []
  no subject factor, F(5), p 0.005             clusters  0, voxels []; 0/9 
  no subject factor, linear F(1), p 0.005      clusters  2, voxels [156, 112]; 2/9 L.PreCG L.putamen
  no subject factor, F(5), p 0.001             clusters  0, voxels []; 0/9 
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 116000 $TMPDIR/nb.txt | tail -c +87001
```

```
atal activations, paragraph 4)
===== 83 code
for m in MASKS:
    X, M = grp.maps(sound, m)
    for sf in (True, False):
        A = gs.Factorial(X, g, M, sf); G, d = A.group(); d = gs.volume(d, M)
        for p in P2:
            c = A.clusters(G, "F", 1, p); print(f"{m} mask, {'subject factor' if sf else 'no subject factor'}, p {p}: group effect {len(c)} clusters ({sum(d[q['peak']] < 0 for q in c)} with RB higher), {[q['k'] for q in c][:6]} voxels; interaction F(5) {len(A.clusters(A.omni('inter'), 'F', 5, p))}, linear {len(A.clusters(A.line('inter', lin6)[0], 'F', 1, p))} clusters")
            if m == "complete" and p == .005: atlas.table(c)
print("variant, two-sample t-test on participants' means (error between participants)"); two_sample({"sound": sound})
--out []
complete mask, subject factor, p 0.005: group effect 9 clusters (5 with RB higher), [1857, 427, 227, 192, 181, 140] voxels; interaction F(5) 0, linear 0 clusters
       1857 voxels, cluster p 0.0000, peak 74.51 at (-3, -7, 61) Supp_Motor_Area_L
        427 voxels, cluster p 0.0000, peak 71.91 at (-42, -37, 16) Temporal_Sup_L
        227 voxels, cluster p 0.0004, peak 39.89 at (57, -1, 22) Postcentral_R
        192 voxels, cluster p 0.0012, peak 49.29 at (63, -46, 4) Temporal_Mid_R
        181 voxels, cluster p 0.0018, peak 46.38 at (-45, -58, 25) Angular_L
        140 voxels, cluster p 0.0082, peak 52.60 at (66, -19, 4) Temporal_Sup_R
complete mask, subject factor, p 0.001: group effect 17 clusters (11 with RB higher), [797, 243, 149, 128, 109, 106] voxels; interaction F(5) 0, linear 0 clusters

[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116001 $TMPDIR/nb.txt | head -c 29000
```

```
(p 0.868)
(b) dep, log RDM, all blocks, Pearson: L.STG +0.169 (p 0.372), -0.017 (p 0.927), +0.530 (p 0.003); L.IFGtri +0.163 (p 0.389), -0.013 (p 0.945), +0.157 (p 0.408)
(b) dep, log RDM, all blocks, Spearman: L.STG +0.246 (p 0.191), -0.078 (p 0.682), +0.489 (p 0.006); L.IFGtri +0.163 (p 0.388), +0.032 (p 0.866), +0.082 (p 0.667)
(b) dep, raw RDM, same blocks, Pearson: L.STG +0.215 (p 0.254), -0.067 (p 0.723), +0.308 (p 0.098); L.IFGtri +0.115 (p 0.544), -0.033 (p 0.864), +0.041 (p 0.829)
(b) dep, raw RDM, same blocks, Spearman: L.STG +0.269 (p 0.151), -0.104 (p 0.584), +0.243 (p 0.196); L.IFGtri +0.089 (p 0.638), -0.011 (p 0.953), -0.047 (p 0.803)
(b) dep, raw RDM, all blocks, Pearson: L.STG +0.172 (p 0.364), -0.042 (p 0.825), +0.463 (p 0.010); L.IFGtri +0.119 (p 0.531), +0.023 (p 0.906), +0.107 (p 0.573)
(b) dep, raw RDM, all blocks, Spearman: L.STG +0.268 (p 0.152), -0.111 (p 0.559), +0.381 (p 0.038); L.IFGtri +0.081 (p 0.670), +0.028 (p 0.881), +0.044 (p 0.816)
(b) sph, log RDM, same blocks, Pearson: L.STG -0.230 (p 0.221), -0.168 (p 0.374), +0.237 (p 0.208); L.IFGtri +0.158 (p 0.405), -0.092 (p 0.629), +0.031 (p 0.872)
(b) sph, log RDM, same blocks, Spearman: L.STG -0.182 (p 0.336), -0.059 (p 0.756), +0.112 (p 0.556); L.IFGtri -0.042 (p 0.824), -0.090 (p 0.638), +0.004 (p 0.984)
(b) sph, log RDM, all blocks, Pearson: L.STG -0.185 (p 0.328), -0.185 (p 0.326), +0.352 (p 0.056); L.IFGtri +0.131 (p 0.491), -0.097 (p 0.611), +0.171 (p 0.367)
(b) sph, log RDM, all blocks, Spearman: L.STG -0.156 (p 0.409), -0.089 (p 0.639), +0.158 (p 0.405); L.IFGtri +0.105 (p 0.582), -0.108 (p 0.570), +0.166 (p 0.381)
(b) sph, raw RDM, same blocks, Pearson: L.STG -0.135 (p 0.475), -0.286 (p 0.126), +0.230 (p 0.221); L.IFGtri +0.177 (p 0.350), -0.092 (p 0.630), +0.034 (p 0.858)
(b) sph, raw RDM, same blocks, Spearman: L.STG -0.070 (p 0.712), -0.238 (p 0.205), +0.160 (p 0.398); L.IFGtri +0.070 (p 0.715), -0.086 (p 0.652), +0.029 (p 0.881)
(b) sph, raw RDM, all blocks, Pearson: L.STG -
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +145001 $TMPDIR/nb.txt
```

```
[]; 0/3 
  raw RDM, 54+, two groups, p 0.001            clusters  0, voxels []; 0/3 
  raw RDM, 54+, two groups, subject factor, p 0.005 clusters  0, voxels []; 0/3 
  raw RDM, 54+, two groups, subject factor, p 0.001 clusters  0, voxels []; 0/3 

===== 112 markdown
### fig6b-rb-inverted-u

In RB learners the representation peaks in the middle of training in right PreCG, right IPL/SPL, right ACC, right precuneus and right hippocampus and parahippocampus.

> we also identified extended brain areas showing the inverted-U pattern, including the R.PreCG, R.IPL/SPL, right inferior ACC (iACC), right precuneus, right hippocampus (R.Hipp), and parahippocampus

(Results, RB learners, paragraph 1; Figure 6B; Table 1, RB Inverted-U)
===== 113 code
pattern(1, HUMP["v1"], "fig6b")
for v in ("v2", "v3"): print("variant", v, HUMP[v]); pattern(1, HUMP[v], "fig6b", 60, (.005,))
--out []
  log RDM, complete, one group, p 0.005        clusters  0, voxels []; 0/5 
  log RDM, complete, one group, p 0.001        clusters  0, voxels []; 0/5 
    same, at the deposited extent 60           clusters  4, voxels [99, 73, 69, 63]; 2/5 R.PreCGv R.ACC
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1016-j.neuroimage.2021.118565.txt').read()
for a,b in (("Behavioral data modeling",9000),("Univariate activation analysis",7500)):
    i=[m.start() for m in re.finditer(a,t)];print(i)
    print(t[i[-1]:i[-1]+b]);print("#########")
i=t.find('LSS');print(t[i-2500:i+7500])
for k in ('348','flexible','cluster','Figure 3','Fig. 3C'):
    for m in re.finditer(k,t): print(k,'>>',t[max(0,m.start()-150):m.start()+150].replace('\n',' '))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl scr; python3 -c "import numba,scipy,nibabel,statsmodels;print('ok')"
curl -sS -m 60 -X POST https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"query{snapshot(datasetId:\"ds003764\",tag:\"1.0.5\"){tag created size files{filename size directory}}}"}' | head -c 2500; echo
curl -sS -m 60 "https://api.github.com/repos/OpenNeuroDatasets/ds003764/git/trees/1.0.5?recursive=1" > dl/tree.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]));print(d.get('message'))
for x in d.get('tree',[]):
  if not x['path'].startswith('sub-') and x['type']=='blob': print(x['path'],x.get('size'))" dl/tree.json | head -120
curl -sS -m 60 https://raw.githubusercontent.com/OpenNeuroDatasets/ds003764/1.0.5/derivatives/stRSA_codes/stRSA_sl_LSS.m | head -c 12000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 8,60p /home/runner/.claude/projects/-home-runner-work--temp-work/776a3f32-50ea-4d76-9318-1b6a98d5f6fc/tool-results/bd018lfs7.txt | cut -c1-9000 | head -c 28000
```

```
## Model-Based Analyses.

To get a more detailed description of how participants categorized the stimuli, a number of different decision-bound models ( Ashby, 1992a ; Maddox and Ashby, 1993 ) were fit separately to the data for each block and each learner. Decision-bound models are derived from general recognition theory ( Ashby and Townsend, 1986 ), a multivariate generalization of signal detection theory ( Green and Swets, 1966 ). It is assumed that, on each trial, the percept can be represented as a point in a multidimensional psychological space and that each participant constructs a decision bound to partition the perceptual space into response regions. The participant determines which region the percept is in, and then makes the corresponding response. While this decision strategy is deterministic, decision-bound models predict probabilistic responding because of trial-by-trial perceptual and criterial noise ( Ashby and Lee, 1993 ). Below we briefly describe the decision-bound models. For more details, see Ashby (1992a) or Maddox and Ashby (1993) . The classification of these models as either rule-based or information-integration models is designed to reflect current theories of how these categories are learned (e.g., Ashby et al., 1998 ) and has received considerable empirical support (see Ashby and Valentin, 2017 for a review).

## Rule-Based Models

## Unidimensional Classifier (UC).

This model assumes that the stimulus space is partitioned into four regions by setting three criteria on one of the stimulus dimensions (see Fig. S3A for the visualization of the models). Two versions of the UC were used to fit these data. One version assumes that participants attended selectively to spectral modulation and the other version assumes participants attended selectively to temporal modulation. The UC has four free parameters, three correspond to the decision criteria on the attended dimension and the other corresponds to the variance of internal (perceptual and cr
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 "https://s3.amazonaws.com/openneuro.org/ds003764/codes/stRSA_sl_LSS.m" | head -c 5000; echo; echo ======; curl -sS -m 60 https://raw.githubusercontent.com/OpenNeuroDatasets/ds003764/1.0.5/README; curl -sS https://raw.githubusercontent.com/OpenNeuroDatasets/ds003764/1.0.5/task-categorization_bold.json; python3 -m venv --system-site-packages $TMPDIR/v && $TMPDIR/v/bin/pip -q install numba numpy scipy nibabel pandas statsmodels scikit-learn joblib 2>&1 | tail -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
nproc; cat > $TMPDIR/scr/a.py <<'E'
import sys,time;sys.path.insert(0,'
import numpy as np
from scipy import ndimage as ndi,stats
import groupstats as gs
# null: smooth fields, 60 subj x 5 levels with subject effect; FWER of cluster test
rng=np.random.default_rng(0);sh=(40,44,36);mask=np.zeros(sh,bool);mask[5:-5,5:-5,5:-5]=1
g=np.repeat([0,1],30);t0=time.time();n=0;hit={k:0 for k in('grpWithin','lin','omni4','t_two','one')}
# tau = SD of participants' effect
def field(m):
    x=rng.standard_normal((m,)+sh).astype('f4');x=np.stack([ndi.gaussian_filter(v,5.3/2.3548,mode='wrap') for v in x]);return x[:,mask]/x[:,mask].std()
while time.time()-t0<55:
    e=field(300).reshape(60,5,-1);s=field(60)[:,None]*.5;Y=e+s;n+=1
    A=gs.Factorial(Y,g,mask,True);w=np.arange(5)-2.
    hit['grpWithin']+=bool(A.clusters(A.group()[0],'F',1,.005));hit['lin']+=bool(A.clusters(A.line('inter',w)[0],'F',1,.005));hit['omni4']+=bool(A.clusters(A.omni('inter'),'F',4,.005))
    O=gs.OneSample(Y.mean(1),mask,g);hit['t_two']+=bool(O.clusters(O.stat,'T',0,.005))
    B=gs.OneGroup(Y[g==0],mask,False);hit['one']+=bool(B.clusters(B.t(w),'T',0,.005))
print('null reps',n,'fwhm est',A.fw,'true 5.3 (kernel)',hit)
E
cat > $TMPDIR/scr/b.py <<'E'
import sys;sys.path.insert(0,'
import numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from scipy import stats
from scipy.spatial.distance import pdist
import behaviour as bh,imaging as im,groupstats as gs
rng=np.random.default_rng(1)
P=rng.standard_normal((90,40)).astype('f4');m=pdist(rng.standard_normal((40,2)),'seuclidean')
print('rdm',np.asarray(im.rdm_fit(P.copy(),im.ranked(m)[None].astype('f4'))),stats.spearmanr(pdist(P.T,'correlation'),m)[0])
on=np.sort(rng.choice(np.arange(48),40,False))*7.5+1.8;fb=on+3;N=np.c_[np.ones(145),im.dct()];Y=rng.standard_normal((145,5)).astype('f4')
t,rho=im.lss(Y,on,np.r_[on,fb],N.astype(float));X=np.c_[im.reg([on[7]]),im.reg(np.r_[np.delete(on,7),fb]),N]
f,_=im.whiten(Y,np.c_[im.reg(on),im.reg(np.r_[on,fb]),N]);Xw=f(X);Yw=f(Y);b=np.linalg.lstsq(Xw,Yw,rcond=None)[0];r=Yw-Xw@b;s=(r**2).sum(0)/(145-X.shape[1]);print('lss',t[7],b[0]/np.sqrt(s*np.linalg.inv(Xw.T@Xw)[0,0]))
import statsmodels.formula.api as smf
g=np.repeat([0,1],30);Y=rng.standard_normal((60,6))+rng.standard_normal((60,1));d=pd.DataFrame([(i,g[i],j,Y[i,j]) for i in range(60) for j in range(6)],columns=['s','g','b','y'])
r=smf.mixedlm('y~C(g,Sum)*C(b,Sum)',d,groups=d.s).fit(reml=True);w=r.wald_test_terms(scalar=True).table;print('lme',bh.lme(Y,g));print(w,'(chi2/df = F)')
import statsmodels.api as sm;print('anova',gs.roi_anova(Y,g,False));print(sm.stats.anova_lm(smf.ols('y~C(g,Sum)*C(b,Sum)',d).fit(),typ=3))
E
cat > $TMPDIR/scr/c.py <<'E'
import sys;sys.path.insert(0,'
import numpy as np,collections
import behaviour as bh
from joblib import Parallel,delayed
rng=np.random.default_rng(2)
a=rng.normal(0,.09,(40,2));c=np.repeat([1,2,3,4],10)
rb=np.array([[.33,.68],[.68,.68],[.33,.33],[.68,.33]])[c-1]+a
th=np.pi/4;R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]);ii=(rb-.505)@R.T+.505
def resp(kind,xy,s):
    p=xy+rng.normal(0,s,xy.shape)
    if kind=='CC': return np.where(p[:,0]<.505,np.where(p[:,1]>.505,1,3),np.where(p[:,1]>.505,2,4))
    if kind=='LC':
        q=(p-.505)@R+.505; return np.where(q[:,0]<.505,np.where(q[:,1]>.505,1,3),np.where(q[:,1]>.505,2,4))
    if kind=='UC': return np.digitize(p[:,0],[.35,.5,.65])+1
    return rng.integers(1,5,len(xy))
J=[(k,gr,s,resp(k,rb if gr else ii,s)) for k in('CC','LC','UC','rand') for gr in(0,1) for s in((.12,.25) if k!='rand' else (.1,)) for _ in range(20)]
o=Parallel(4)(delayed(bh.fit_block)(*( (rb if gr else ii).T),r.astype(np.int64),gr,1.) for k,gr,s,r in J)
t=collections.defaultdict(collections.Counter)
for (k,gr,s,_),f in zip(J,o): t[k,'RB' if gr else 'II',s][bh.strategy(f)]+=1
for k,v in t.items(): print(k,dict(v))
E
cd $TMPDIR/scr; export NUMBA_CACHE_DIR=$TMPDIR/nc OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for s in a b c; do timeout 280 $TMPDIR/v/bin/python $s.py > $s.out 2>&1 & done; wait; cat a.out b.out c.out
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1016-j.neuroimage.2021.118565.txt').read()
i=t.find('240 subject-level GLMs');print(t[i:i+6500])
import re
for k in ('348','flexible factorial','Figure 3','training blocks .paired'):
    for m in re.finditer(k,t): print(k,'>>',t[max(0,m.start()-200):m.start()+200].replace('\n',' '),'\n')
i=t.find('Fig. 3\n'); 
for m in re.finditer(r'(Figure|Fig\.) [1-6]\.?\s',t): pass
j=t.find('Supplementary Material');print(t[j:j+9000])
E
```

```
4
null reps 53 fwhm est [5.36027305 5.38433117 5.37296565] true 5.3 (kernel) {'grpWithin': 49, 'lin': 0, 'omni4': 0, 't_two': 0, 'one': 0}
rdm [-0.04332691] -0.04332690578690326
lss [0.6807948 1.9922472 1.3451716 1.121156  0.5924237] [0.68079452 1.99224755 1.34517136 1.12115608 0.59242384]
lme {'group': (np.float64(1.3402164301812678), np.float64(0.2477897396372553)), 'block': (np.float64(0.6689426199337873), np.float64(0.6472567730485366)), 'inter': (np.float64(0.3437554894850167), np.float64(0.8861264992766251))}
                     statistic    pvalue  df_constraint
Intercept             2.289711  0.130234              1
C(g, Sum)             1.340218  0.246996              1
C(b, Sum)             3.344713  0.647003              5
C(g, Sum):C(b, Sum)   1.718777  0.886526              5 (chi2/df = F)
anova {'group': (np.float64(4.041390369887565), np.float64(0.04516841167595796)), 'block': (np.float64(0.3992950776111824), np.float64(0.8492373477958721)), 'inter': (np.float64(0.2051893103578537), np.float64(0.9602058795011112))}
                         sum_sq     df         F    PR(>F)
Intercept             11.529799    1.0  6.904562  0.008978
C(g, Sum)              6.748643    1.0  4.041390  0.045168
C(b, Sum)              3.333877    5.0  0.399295  0.849237
C(g, Sum):C(b, Sum)    1.713209    5.0  0.205189  0.960206
Residual             581.118745  348.0       NaN       NaN
('CC', 'II', 0.12) {('RB', 'CC'): 1, ('RB', 'CCopt'): 19}
('CC', 'II', 0.25) {('RB', 'CCopt'): 20}
('CC', 'RB', 0.12) {('RB', 'CCopt'): 18, ('RB', 'CC'): 2}
[... 12 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/d.py <<'E'
import sys,time;sys.path.insert(0,'
import numpy as np
from scipy import ndimage as ndi
import groupstats as gs
rng=np.random.default_rng(int(sys.argv[1]));sh=(40,44,36);mask=np.zeros(sh,bool);mask[5:-5,5:-5,5:-5]=1;g=np.repeat([0,1],30);w=np.arange(5)-2.
def field(m):
    x=np.stack([ndi.gaussian_filter(v,5.3/2.3548,mode='wrap') for v in rng.standard_normal((m,)+sh).astype('f4')]);return x[:,mask]/x[:,mask].std()
t0=time.time();r=[]
while time.time()-t0<50:
    Y=field(300).reshape(60,5,-1);A=gs.Factorial(Y,g,mask,True);B=gs.OneGroup(Y[g==0],mask,False)
    a=A.clusters(A.line('inter',w)[0],'F',1,.005,extent=1);b=B.clusters(B.t(w),'T',0,.005,extent=1)
    r.append((a[0]['k'] if a else 0,a[0]['p'] if a else 1,b[0]['k'] if b else 0,b[0]['p'] if b else 1,A.kcrit('F',1,.005),B.kcrit('T',0,.005)))
np.save(f'd{sys.argv[1]}.npy',np.array(r))
E
cd $TMPDIR/scr; export NUMBA_CACHE_DIR=$TMPDIR/nc OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for s in 1 2 3 4; do timeout 90 $TMPDIR/v/bin/python d.py $s & done; wait
$TMPDIR/v/bin/python -c "
import numpy as np
r=np.concatenate([np.load(f'd{i}.npy') for i in (1,2,3,4)]);print('reps',len(r))
print('F lin: FWER',(r[:,1]<.05).mean(),'n',(r[:,1]<.05).sum(),'empirical 95% max extent',np.quantile(r[:,0],.95),'kcrit',r[:,4].mean())
print('T one: FWER',(r[:,3]<.05).mean(),'n',(r[:,3]<.05).sum(),'empirical 95%',np.quantile(r[:,2],.95),'kcrit',r[:,5].mean())
print('share of null maps with a cluster >=60, >=80:',(r[:,0]>=60).mean(),(r[:,0]>=80).mean(),(r[:,2]>=60).mean(),(r[:,2]>=80).mean())"
```

```
reps 205
F lin: FWER 0.01951219512195122 n 4 empirical 95% max extent 160.19999999999985 kcrit 196.77073170731708
T one: FWER 0.004878048780487805 n 1 empirical 95% 163.59999999999997 kcrit 237.98536585365855
share of null maps with a cluster >=60, >=80: 0.4634146341463415 0.25365853658536586 0.4585365853658537 0.3024390243902439
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -c '^- id:' feng-2021.yaml; for i in $(grep '^- id:' feng-2021.yaml | cut -d' ' -f3); do grep -q "^### $i" $TMPDIR/nb.txt || echo missing $i; done
curl -sS -m 30 -X POST https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"query{snapshot(datasetId:\"ds003764\",tag:\"1.0.5\"){files(recursive:true){filename size}}}"}' > $TMPDIR/dl/api.json
python3 -I - $TMPDIR/dl/api.json $TMPDIR/dl/tree.json <<'E'
import json,sys
a=json.load(open(sys.argv[1]));t=json.load(open(sys.argv[2]))
f=(a.get('data') or {}).get('snapshot');print(a.get('errors'))
A={x['filename'] for x in f['files']} if f else set();T={x['path'] for x in t['tree'] if x['type']=='blob'}
print(len(A),len(T),len(A&T),len(T-A),sorted(A-T)[:6])
print('bold',sum(p.endswith('_bold.nii') for p in T),'T1',sum(p.endswith('T1w.nii') for p in T),'events',sum(p.endswith('_events.tsv') for p in T))
E
cat > $TMPDIR/scr/e.py <<'E'
import sys;sys.path.insert(0,'
import imaging as im;print('peak of the unit-event regressor',im.reg([100.]).max())
E
NUMBA_CACHE_DIR=$TMPDIR/nc PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python $TMPDIR/scr/e.py
```

Result: the fetched text is not kept.

**Agent**

**Round 1 verification: doi:10.1016/j.neuroimage.2021.118565, ds003764 v1.0.5**

The claims file has 39 claims, and all 39 have a section in the notebook. My outcomes are 18 reproduced, 11 partially reproduced, 10 not reproduced and 0 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-accuracy-increases | reproduced | With no response counted as wrong, the means are 0.314→0.460 (II) and 0.282→0.450 (RB). t(29) = 5.38 and 6.60, both p < 0.001 (cell 24). |
| accuracy-main-effect-block | reproduced | F(5,348) = 26.64, p = 8e-23. It is significant under every reading of O1 and O2 (cell 26). |
| accuracy-no-group-difference | reproduced | Group F = 1.434, p = 0.232; interaction F = 0.716, p = 0.612. Neither is significant under any reading (cell 28). |
| rt-increases-over-blocks | not_reproduced | RT falls under both O3 readings (1278→1238 and 1267→1214 ms). The paper's 1146→1201 ms appears only when non-responses are averaged in as RT 0, which is not a reading in the claims file (cell 30). |
| rt-rb-slower | reproduced | All answered trials: RB 1293 ms, II 1206 ms, both within tolerance, p = 0.007. Correct trials only also hold (cell 32). |
| rt-no-interaction | reproduced | p = 0.155, 0.42, 0.753 and 0.773, all above 0.1 (cell 34). |
| brsa-increases-over-blocks | reproduced | Block p < 1e-15 under all readings. The means rise in both groups, 0.087→0.249 and 0.067→0.193 (cell 37). |
| brsa-no-group-difference | reproduced | Log RDM: group p ≈ 0.12, interaction p ≥ 0.55. No reading is significant (cell 39). |
| rdm-ii-rb-correlation | reproduced | Log RDM r = 0.9965, within tolerance. The raw-frequency RDM gives 0.965, which matches the printed 0.97 (cell 41). |
| fig3a-ii-learners-use-ii-strategies | partially_reproduced | In normalized space II is most frequent (86 or 93 of 180, p < 0.001), but chi-square is 20.9 or 29.1, outside 25.73 ± 2.57. In log space RB is most frequent (cell 45). |
| fig3a-rb-learners-use-rb-strategies | partially_reproduced | RB is most frequent under all four readings (p ≤ 0.0037). Chi-square is 11.2 to 42.7, against 70.5 (cell 47). |
| fig3a-strategy-group-difference | partially_reproduced | The first two coefficients are positive with p < 0.05 and the third is not significant. The sizes are far off, 0.79–0.96 against 2.72 and 0.70–1.01 against 2.24 (cell 49). |
| outlier-scans | partially_reproduced | No combination gives the three means (0.90, 0.41, 12.6 and 12.2% against 1.75%). The groups do not differ, p ≥ 0.49 (cell 52). |
| figs4a-feedback-activation | reproduced | 7/7 regions in both groups at p 0.005; at least 6/7 under every other reading (cell 56). |
| feedback-no-group-difference | reproduced | No cluster survives under any reading; smallest cluster p = 0.647 (cell 58). |
| figs4b-feedback-valence-striatum | reproduced | 4/4 regions in both groups under all readings (cell 60). |
| feedback-valence-no-group-difference | reproduced | No cluster survives; smallest p = 0.192 (cell 62). |
| fig3b-feedback-group-by-block | partially_reproduced | The omnibus F(5) finds at most 4/9 regions. A linear F(1) with a subject factor finds 9/9 at p 0.005. The deposited map is a 1-df test, but its weights are unknown (cell 64). |
| fig3c-roi-main-effect-block | partially_reproduced | Only STG passes (q = 0.005, falling). IPL q = 0.075 and PreCG q = 0.092 (cell 68). |
| fig3c-roi-interaction | partially_reproduced | Mixed model: IPL and PreCG have q < 0.05 and putamen has p = 0.047; caudate fails. The cells-only ANOVA would give not_reproduced (cell 70, problem 1). |
| fig3c-roi-no-group-effect | reproduced | Mixed model: smallest p = 0.109. It fails under one reading, cells-only with a no-response regressor, where PreCG has q = 0.047 (cell 72). |
| fig3c-direction-of-change | reproduced | The RB change is above zero in all four ROIs by both measures. No II ROI rises significantly (cell 74). |
| figs5a-sound-activation-ii | reproduced | 15/15 regions under every reading (cell 76). |
| figs5b-sound-activation-decreases-ii | reproduced | With a subject factor, F(5) finds STG and SMG/IPL/PreCG, both falling. Without one, F(5) finds nothing (cell 79). |
| figs5cd-sound-activation-rb | partially_reproduced | The network part holds, 15/15. The decrease finds 0/3 regions with the main F(5) at p 0.005, and clusters lie outside the named regions (cell 81). |
| sound-activation-no-group-difference | not_reproduced | The criterion's ANOVA gives surviving group clusters under all readings (9 with a subject factor, 3 without, at p 0.005). There is no interaction. The between-participant t-test finds nothing (cell 83, problem 3). |
| fig4a-rsa-main-effect-block | not_reproduced | Log RDM F(4): 0/9. Linear F(1): 4/9, below half (cell 87). |
| fig4a-rsa-main-effect-group | reproduced | L.PreCG and L.IPL are found with II higher under every reading (cell 89). |
| fig4a-rsa-interaction | not_reproduced | 0/2 at cluster FWER 0.05 under every reading. Only the uncorrected deposited extent of 80 voxels gives L.STG (cell 91). |
| fig4b-rsa-profiles | partially_reproduced | One RDM per region gives the expected signs in both regions. The mean over spheres gives them only in L.STG, because the RB slope in L.IFGtri is zero or positive (cell 94). |
| rsa-slope-ii-faster | not_reproduced | No cluster survives. The largest has 98 voxels and about 301 are needed (cell 96). |
| fig4c-ii-brain-behaviour | partially_reproduced | Mean over spheres, log RDM, Pearson, same blocks: L.STG blocks 5-6 r = 0.47, L.IFGtri r = 0.38 and 0.41, all p < 0.05. L.STG blocks 3-4 is never significant (cell 99). |
| fig4c-ii-correlation-grows | partially_reproduced | r grows in L.STG in nearly all readings. In L.IFGtri it grows in most mean-over-spheres readings but few single-RDM ones (cell 101). |
| fig4c-rb-no-brain-behaviour | not_reproduced | In the reading that supports the II claim, RB L.IFGtri blocks 3-4 has r = 0.429, p = 0.018. The single-RDM log reading has no significant value (cell 103). |
| fig5a-ii-increasing | not_reproduced | 0/7 in the main model, largest t 3.43. The single best variant reaches 5/7 (cell 107). |
| fig5a-ii-no-other-pattern | reproduced | No cluster survives for either pattern (cell 109). This is weak evidence, since the increasing pattern was not detected either. |
| fig6a-rb-decreasing | not_reproduced | 0/3 at FWER 0.05 under all readings (cell 111). |
| fig6b-rb-inverted-u | not_reproduced | At most 1/5 (R.PreCGv) at FWER 0.05 (cell 113). |
| fig6c-rb-increasing | not_reproduced | 0/3 at FWER 0.05 under all readings (cell 115). |

## B. Problems

1. **[affects a conclusion] ROI model, cells 65-72.** The notebook makes the mixed model the main reading. The claims file (O6b) says F(5,348) of the ROI ANOVAs implies group and block only.
   - The interaction drops from partially to not reproduced under cells-only.
   - The block effect drops to not reproduced under cells-only with a no-response regressor.
   - The group-effect absence fails under that same reading.
   - The paper does not name the ROI model. Both were run, so the choice must be stated as decisive.
2. **[affects a conclusion] Linear contrasts, cells 64 and 87, `Factorial.line`.** The linear weights are the author's assumption. The deposited headers (F(1,290), F(1,232)) support a 1-df test but not these weights. fig3b goes from at most 4/9 to 9/9 on this choice.
3. **[affects a conclusion] Error term for the group effect, `Factorial.group`, cells 83 and 89.**
   - It tests a between-participant effect against within-participant error. The docstring says so.
   - In my null simulation with a participant effect, it gave false clusters in 49 of 53 datasets; the two-sample test gave 0 of 53.
   - The sound group clusters are therefore probably an artefact of the paper's model, though the criterion asks for that model.
   - For fig4a-rsa-main-effect-group, the t-test still finds one left cluster (420 voxels, p = 0.023, peak in PostCG).
4. **[affects a conclusion] Regions for Figures 4B and 4C, cell 92.** No interaction cluster survived, so regions come from the authors' deposited clusters or from spheres on their peaks. Both were selected for this interaction in the same participants, so the profile signs in cell 94 are biased toward the claim.
5. **[affects a conclusion] Strategy models, `behaviour.py`.**
   - The model forms are assumed because Figure S3 was unavailable. Only 69-73% of winning classes agree with the deposited fits.
   - The deposited table has no six-parameter MDC; its "Grid/SPC" has five. The notebook's MDC wins 42 of 180 RB blocks, where the paper has only 14 II strategies in total.
   - The MDC's fixed unit also depends on the learner's group.
   - On synthetic data the code recovered CC, LC and random responders well, and UC less well at high noise.
6. **[does not affect a conclusion] Mask coverage, cell 5.** The complete mask keeps 30,116 of 68,870 voxels, with putamen at 0.34-0.39 and right PCC at 0.30. Only 3,401 of the 6,095 deposited group-effect voxels lie inside it. The 54+ variant does not change the main RSA outcomes, but it fills missing data with group means, which understates variance.
7. **[does not affect a conclusion] Cluster extents, `cluster_p`.**
   - The formula follows SPM, but it was conservative in 205 null simulations: FWER was 0.020 (F) and 0.005 (t).
   - The empirical 5% extents were about 20-30% smaller than the ones used. No target region would pass with that correction in the main readings.
   - The deposited extents of 60 and 80 voxels gave a cluster in 25-46% of null maps, so they are not FWER 0.05 at this smoothness.
8. **[does not affect a conclusion] Readings not run.** O7b (80 × 80 RDM) and O6d (single blocks) were not run, and O8b is not mentioned. The authors' script settles averaging and radius 3, the deposited df settle five windows, and the mean sphere size is 90.6. The numeric-block mixed model is also missing.
9. **[does not affect a conclusion] Perceptual RDM.** The main RDM uses log frequencies, as the Methods say. The authors' script, the deposited RDMs and r = 0.97 all point to raw frequencies. Both were run.
10. **[does not affect a conclusion] Units, cell 74.** The axis label "% signal" is wrong. The unit-event regressor peaks at 0.030, so the betas are about 34 times percent signal change.
11. **[does not affect a conclusion] Substituted preprocessing.** Normalization is a custom registration, not SPM12. T1-to-template correlation is 0.78-0.84, and the clock check in cell 6 is good. It could still contribute to the failed searchlight claims.
12. **[does not affect a conclusion] Region rule, `Atlas.hits`.** One overlapping voxel counts as found. In figs5b no listed peak lies in STG or SMG, so the STG hit may be spill-over from middle temporal clusters.

**Claims file.** I found no misreading that changes an outcome. Its O3 readings omit the "RT 0 for no response" treatment that yields the paper's RT numbers (F = 3.406 and 4.578).

**Checks that passed.** `rdm_fit`, `lss`, `lme` and `roi_anova` matched SciPy, direct least squares or statsmodels on synthetic data. Searchlight fits use no training or test split, so leakage does not apply. The paper states no chance level for a selection.

**Archive.** No claim is treated as blocked. The API does list this snapshot wrongly, as the notebook says: only 169 of its 1,461 paths match the 1,192 in the git tag. The tag holds 360 BOLD, 60 T1 and 360 events files. I also read the authors' small script `stRSA_sl_LSS.m`, from the unversioned S3 key; no imaging data were downloaded.

## C. What I could not check

- **Registration quality.** Overlays of EPI, T1 and template for several participants, or Dice values, would have allowed it.
- **Coverage of the paper's effects.** The share of each deposited cluster (Figures 4A, 5A, 6A-C) inside the complete and 54+ masks, and the statistic at each Table 1 peak, would show whether failures come from coverage or from weak effects.
- **Strength of region hits.** The number of overlapping voxels per region in `Atlas.line` would show which hits rest on a few voxels.
- **Source of the outlier mismatch.** Separate counts for intensity and movement per participant would help.
- **Strategy differences.** A cross-table of winning models against the deposited ones, and a five-parameter MDC variant, would locate the disagreement.
- **The two-sample RSA cluster.** A region-rule row for the t-test in cell 89 would show whether it reaches L.PreCG and L.IPL.
- **The paper's supplement.** Figures S1 to S6 were not supplied, so the exact model diagrams and the S4 and S5 maps remain unchecked.

## End of run

25 turns, 5 minutes, $2.09 at API prices, result: success.
