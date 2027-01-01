# brennan-2016 · author-revise-1 · run 52912919806

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/brennan-2016 transcripts/brennan-2016 paper questions | head -80; cat transcripts/brennan-2016/verifier-1-report.md
```

**Agent calls Bash**

```bash
wc docs/protocol.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9fb2a6ef-d388-4e73-acdb-415376542e16/tool-results/b99lhraby.txt

Preview (first 2KB):
  819  8295 50016 docs/protocol.md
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
[... 19 more lines not kept]
```

```
Thu Dec 31 06:27:04 UTC 2026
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
[... 194 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 460,
 "limit": 360
}
```

```
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la attempts/ | grep -i brennan; ls attempts/brennan-2016* claims/brennan* executed | grep -i -A5 brennan; wc entries/brennan-2016/* claims/brennan* questions/brennan*; cat entries/brennan-2016/entry.yaml questions/brennan-2016.yaml entries/brennan-2016/README.md; git status --short | head; nproc; free -g; df -h .
```

```
-rw-r--r--  1 runner runner  68971 Dec 31 06:04 brennan-2016-01.yaml
attempts/brennan-2016-01.yaml
claims/brennan-2016.yaml

executed:
brennan-2016
    52    460   3212 entries/brennan-2016/README.md
   952   5645  44359 entries/brennan-2016/alice.py
    22    129    918 entries/brennan-2016/entry.yaml
  1754  10681  83782 entries/brennan-2016/reproduce_brennan_2016.ipynb
     8      8     68 entries/brennan-2016/requirements.in
  1382   2780 110236 entries/brennan-2016/requirements.lock.txt
   695   6639  44078 claims/brennan-2016.yaml
    75    908   6066 questions/brennan-2016.yaml
  4940  27250 292719 total
schema_version: 1
name: brennan-2016
type: reproduction
title: Syntactic structure and BOLD while listening to Alice in Wonderland (Brennan et al. 2016)
description: Tests the findings of Brennan, Stabler, Van Wagenen, Luh and Hale (2016) on OpenNeuro
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/brennan-2016.yaml
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9fb2a6ef-d388-4e73-acdb-415376542e16/tool-results/bt35e7nk0.txt

Preview (first 2KB):
# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
# correlates with temporal activity during naturalistic comprehension", Brain and Language.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
#
# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
# but not supplied. The main text states every finding claimed here and its corrected p-value
# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
# S2), the coordinates of each participant's regions (Table S1), the comparison with the
# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/brennan-2016/alice.py",
 "limit": 480
}
```

```
1	"""Loading and measures for OpenNeuro ds002322 (the Alice fMRI dataset), snapshot 1.0.4.
2	
3	Everything is read from the pinned snapshot into memory; nothing is written to disk.
4	
5	Where the parameters come from ("criterion" is the claims file claims/brennan-2016.yaml, which
6	cites the paper; "paper" is a passage of the paper):
7	
8	- point events at word offsets, canonical HRF, orthogonalised to Word Rate, sampled at 0.5 Hz, first
9	  10 volumes left out: criterion of fig4-cfg-surprisal-all-rois (paper 2.4.1, 2.4.2, Figure 2).
10	- word frequency and prosodic breaks: point (4) of the same criterion leaves open whether they were made
11	  orthogonal to Word Rate too. Both readings are run through the localizer, the region models and the
12	  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal.
13	- HRF: the SPM8 canonical HRF (two gamma functions, peak 6 s, undershoot 16 s, ratio 6, length
14	  32 s), the standard choice named in the criterion.
15	- high-pass at 1/128 Hz: paper 2.4.1. SPM's discrete cosine filter, as SPM8 is the paper's software.
16	- regions, spheres of 10 mm, t of at least 2.0: criterion of table1-roi-timecourse-counts (2.4.3).
17	- mixed-effects models and likelihood ratio tests: criteria of fig4-cfg-surprisal-all-rois and
18	  table1-latl-markov (paper 2.5).
19	- whole brain model and cluster inference: criterion of fig5-word-rate-localizer (paper 2.6).
20	- movement parameters: re-estimated here from the raw images, with the settings of the deposited SPM
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/brennan-2016/alice.py",
 "offset": 480
}
```

```
480	    fixed columns. Checked against statsmodels in the notebook.
481	    """
482	
483	    def __init__(self, ys, Xs, names):
484	        self.names = ["const"] + list(names)
485	        W = [np.c_[np.ones(len(y)), X, y] for y, X in zip(ys, Xs)]
486	        self.S = np.array([w.T @ w for w in W])
487	        self.N, self.G = sum(map(len, ys)), len(ys)
488	
489	    def fit(self, use, corr=True, start=None):
490	        ix = [0] + [self.names.index(u) for u in use]
491	        full = np.array(ix + [len(self.names)])
492	        r = np.array([0, self.names.index("rate")])
493	        S = self.S[:, full][:, :, full]
494	        U = self.S[:, r][:, :, full]
495	        ZZ = self.S[:, r][:, :, r]
496	        T0 = S.sum(0)
497	        sc = 1 / np.sqrt(np.diag(ZZ.mean(0)))
498	
499	        def parts_(th):
[... 454 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/brennan-2016.yaml",
 "offset": 30,
 "limit": 400
}
```

```
30	#   H mg.bu     LPTL < 0.05
31	#   I mg.td     LATL < 0.05, LPTL < 0.01
32	#   timecourses LATL 23, RATL 22, LIFG 21, LPTL 24, LIPL 24, LPreM 24
33	#
34	# DATA THE PAPER USED. fMRI of 29 right-handed native English speakers aged 18 to 24 (17 women, 12
35	# men); 26 analysed (15 women, 11 men) after excluding one for head movement over 1 mm and two for
36	# quiz scores below 7 of 12. One passive listening session per participant: chapter 1 of Alice in
37	# Wonderland, read by Kristen McQuillan, slowed by 20%, 12.4 minutes; then a twelve-question quiz
38	# with four options each. 3T GE MR750, 32-channel coil, TR 2000 ms. Thirteen participants had
39	# single-echo EPI (TE 27 ms, 44 slices, 3 mm isotropic); sixteen had three-echo EPI, of which only
40	# the second echo (TE 27.5 ms) was used (33 slices, 3.75 mm in plane, 3.8 mm thick). These counts
41	# are of the 29 scanned. SPM8 preprocessing: realignment, coregistration to MP-RAGE, 3 mm
42	# smoothing, MNI normalisation, high-pass at 1/128 Hz, first 10 volumes discarded.
43	# Measured or derived variables: BOLD; six head movement parameters; per word, its offset time, log
44	# HAL frequency and prosodic break strength; sound power; and nine syntactic predictors: surprisal
45	# from 2gram.l, 3gram.l (words), 2gram.p, 3gram.p (parts of speech) and cfg.surp, and node counts
46	# cfg.bu, cfg.td, mg.bu, mg.td (bottom-up and top-down; section 2.3.4 lists the two mg
47	# names against "top-down and bottom-up ... respectively", a slip, since Results and Table 1 use bu
48	# for bottom-up and td for top-down).
49	#
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/brennan-2016.yaml",
 "offset": 430
}
```

```
430	    p_relation: "<"
431	    corrected: Bonferroni, six regions
432	    n: 24 timecourses
433	  - about: adding 3gram.l (model B), LPTL
434	    test: likelihood ratio test
435	    p: 0.001
436	    p_relation: "<"
437	    corrected: Bonferroni, six regions
438	    n: 24 timecourses
439	  - about: adding 2gram.p (model C), LPTL
440	    test: likelihood ratio test
441	    p: 0.05
442	    p_relation: "<"
443	    corrected: Bonferroni, six regions
444	    n: 24 timecourses
445	  depends_on:
446	  - table1-roi-timecourse-counts
447	  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
448	    The prose does not list the n-gram models; the three come from Table 1, whose LPTL cells are
449	    placed as the file's opening comment explains. Reproduced when the additions of 2gram.l, 3gram.l
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/brennan-2016 executed/brennan-2016/*; cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n######## {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or ''
        print('--- OUT\n'+''.join(t))
E
f=$(ls executed/brennan-2016/*.ipynb | head -1); python3 $TMPDIR/nb.py $f > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
-rw-r--r-- 1 runner runner 346240 Dec 31 05:36 executed/brennan-2016/reproduce_brennan_2016.ipynb
-rw-r--r-- 1 runner runner    172 Dec 31 05:36 executed/brennan-2016/result.json

executed/brennan-2016:
total 360
drwxr-xr-x 3 runner runner   4096 Dec 31 05:36 .
drwxr-xr-x 3 runner runner   4096 Dec 31 06:26 ..
-rw-r--r-- 1 runner runner    318 Dec 31 05:36 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 05:25 .venv
-rw-r--r-- 1 runner runner 346240 Dec 31 05:36 reproduce_brennan_2016.ipynb
-rw-r--r-- 1 runner runner    172 Dec 31 05:36 result.json
  2229  21022 155371 /tmp/claude-1001/nb.txt
/tmp/claude-1001
```

**Agent calls Bash**

```bash
echo $TMPDIR; head -c 29000 /tmp/claude-1001/nb.txt
```

**Agent calls Bash**

```bash
tail -c +29001 /tmp/claude-1001/nb.txt | head -c 29500
```

```
/tmp/claude-1001

######## 0 markdown 
# Reproducing Brennan et al. (2016) from OpenNeuro ds002322

**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.

**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
the damaged file described below has the same checksum in all five snapshots.

**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
prosodic breaks. It does not hold the movement parameters, the sound power predictor, or the regions.

[... 423 more lines not kept]
```

```
), (100 * w).round(1))))
--- OUT
true movement (mm, radians):
 [[ 0.     0.     0.     0.     0.     0.   ]
 [ 0.3   -0.2    0.5    0.004 -0.003  0.002]
 [-1.     0.8    1.5    0.02   0.01  -0.015]] 
estimated:
 [[ 0.      0.      0.      0.      0.      0.    ]
 [ 0.3178 -0.189   0.5268  0.0046 -0.0031  0.0022]
 [-1.0448  0.8199  1.4355  0.0201  0.0102 -0.0146]]

Correlation with the mean of the other participants, by shift in volumes: {-6: -0.007, -5: -0.016, -4: -0.002, -3: 0.015, -2: 0.019, -1: 0.078, 0: 0.152, 1: 0.076, 2: 0.023, 3: 0.019, 4: 0.001, 5: -0.013, 6: -0.007}
Participants whose best shift is not 0: {'23': (2, 0.06), '24': (-2, 0.01), '26': (-5, 0.08), '30': (-1, 0.12), '41': (4, 0.07), '43': (-6, 0.08), '49': (5, 0.1), '53': (-2, 0.13)}
Largest correlation between two participants: 0.24 (a copy would give 1)
Response of the mean auditory timecourse to sound, by delay in s (x100): {-8: -1.2, -7: -1.0, -6: -0.7, -5: -1.1, -4: 0.1, -3: -0.2, -2: 0.8, -1: 0.1, 0: 1.0, 1: 0.3, 2: 3.0, 3: 4.0, 4: 3.0, 5: 0.7, 6: 0.1, 7: -0.5, 8: 0.4, 9: 0.5, 10: 0.5, 11: 0.6, 12: -0.8, 13: 0.6, 14: -0.4, 15: -0.5, 16: -0.3}


######## 15 markdown 
The participants share one clock: the correlation with the others peaks at no shift, and falls to near
zero two volumes away. For the participants listed above their own best shift is elsewhere, so their
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 /tmp/claude-1001/nb.txt | head -c 29500
```

```
itive in 100%
    3gram.p   b +0.478 [+0.067, +0.889] *   significant in  58% of readings, positive in 100%
  LIPL (n = 15)
    2gram.p   b +0.068 [-0.278, +0.414]     significant in  25% of readings, positive in  75%
    3gram.p   b -0.117 [-0.462, +0.228]     significant in  12% of readings, positive in  53%
  LPreM (n = 11)
    2gram.p   b -0.477 [-0.862, -0.092] *   significant in  25% of readings, positive in  31%
    3gram.p   b -0.516 [-0.899, -0.133] *   significant in  22% of readings, positive in  22%
Reading (b), both orthogonal to Word Rate; the first reading of every other point, 95% Wald interval
  LATL (n = 21)
    2gram.p   b +0.534 [+0.221, +0.847] *   significant in  79% of readings, positive in 100%
    3gram.p   b +0.280 [-0.032, +0.592]     significant in  31% of readings, positive in  95%
  RATL (n = 17)
    2gram.p   b +0.222 [-0.122, +0.566]     significant in  50% of readings, positive in  99%
    3gram.p   b -0.104 [-0.446, +0.239]     significant in  10% of readings, positive in  63%
  LIFG (n = 12)
    2gram.p   b -0.180 [-0.647, +0.287]     significant in  36% of readings, positive in  80%
    3gram.p   b -0.255 [-0.721, +0.210]     significant in   0% of readings, positive in  72%
  LPTL (n = 19)
    2gram.p   b +0.547 [+0.165, +0.929] *   significant in  81% of readings, positive in 100%
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 /tmp/claude-1001/nb.txt | head -c 29500
```

```
out sub-53: partially_reproduced, partially_reproduced
  AR(1) residuals: not_reproduced, not_reproduced


######## 56 markdown 
**Result: Partially reproduced.** In the adopted reading, in order (a), one of three additions passes in LIFG, 3gram.l (chi-square 8.15, p = 0.0043), with a negative coefficient. In order (b) it just misses (p = 0.0085). 2gram.l (p = 0.090) and 2gram.p (p = 0.343) do not pass. With frequency and breaks orthogonal to Word Rate (reading (b)), with 12 timecourses in place of 16, none passes (p = 0.032, 0.013 and 0.366), which would be not reproduced. No joint reading gives all three; 56.2% give some under (a) and 69.5% under (b).

######## 57 markdown 
### table1-lifg-no-hierarchical

**Claim.** In LIFG, neither the CFG predictors nor the Minimalist Grammar predictors improve the fit once the n-gram models are taken into account.

> but neither CFG nor MG hierarchical models led to a significant improvement in regression fits. While CFG surprisal did show a significant correlation when considered alone (see Figure 4 ), this model was not significant when variance due to n -gram models was taken into consideration.

(Results, 3.2 fMRI Region of Interest Results, paragraph 6; Table 1, LIFG, rows E to I)

######## 58 code ['claim:table1-lifg-no-hierarchical']
show("Main reading", ["LIFG"], A.SYN[4:])
verdict("table1-lifg-no-hierarchical")
--- OUT
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +117501 /tmp/claude-1001/nb.txt | head -c 29500
```

```
r has robust effects in the temporal and frontal lobes, more reliable in the left hemisphere.

> The Word Rate localizer predictor showed robust effects across the temporal and frontal lobes with more reliable effects observed in the left-hemisphere.

(Results, 3.3 Whole brain fMRI results, paragraph 2; Figure 5, red)

######## 79 code ['claim:fig5-word-rate-localizer']
print("Reading (a) of point (4), frequency and breaks not orthogonal to Word Rate:")
clusters("rate")
print("Reading (b), both orthogonal to Word Rate:")
clusters("rate", title=orth)
print("Variant, reading (a) sampled at mid-volume:")
clusters("rate", signs=(1,), title=mid)
by_reading("fig5-word-rate-localizer")
--- OUT
Reading (a) of point (4), frequency and breaks not orthogonal to Word Rate:
  rate + at voxel p < 0.001, 50 voxels or more: 2 clusters
    k    63  corrected p 0.108  t 5.73  at (-58, -12, -8)  mostly Left_Middle_Temporal_Gyrus_posterior_division
    k    56  corrected p 0.163  t 5.23  at (-56, 30, 4)  mostly Left_Inferior_Frontal_Gyrus_pars_triangularis
  rate - at voxel p < 0.001, 50 voxels or more: 2 clusters
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147001 /tmp/claude-1001/nb.txt
```

```
nt: mid-volume sampling, 2 mm: reproduced  [{'sign': '-', 'k': 247, 'p': 0.0, 'peak': (-56, 28, 4), 'in_ifg': 242}, {'sign': '-', 'k': 93, 'p': 0.0199, 'peak': (-48, 12, 26), 'in_ifg': 72}]
  variant: mid-volume sampling, controls orthogonal, 2 mm: reproduced  [{'sign': '-', 'k': 246, 'p': 0.0, 'peak': (-56, 28, 4), 'in_ifg': 241}, {'sign': '-', 'k': 92, 'p': 0.0211, 'peak': (-48, 16, 24), 'in_ifg': 71}]
  variant: without sub-53, 2 mm: not_reproduced  []
  variant: without sub-53, controls orthogonal, 2 mm: not_reproduced  []


######## 98 markdown 
**Result: Reproduced.** Word frequency has a significant cluster in the pars triangularis of LIFG (100 voxels, corrected p = 0.0145). The effect is negative: rarer words go with a stronger signal. With images at 3 mm, or without sub-53, no cluster survives. Reading (b) of the control predictors gives the same outcome at each voxel size and sound setting, as it leaves the tested effect almost unchanged.

######## 99 markdown 
## Summary

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| quiz-scores-above-chance | Reproduced | no |
| table1-roi-timecourse-counts | Partially reproduced | yes |
| predictor-correlations | Partially reproduced | no |
| fig4-cfg-surprisal-all-rois | Partially reproduced | yes |
| fig4-pos-ngrams-four-rois | Partially reproduced | yes |
| fig4-cfg-node-counts-latl-lptl | Partially reproduced | yes |
[... 100 more lines not kept]
```

**Agent**

The verifier's main objection is that the paper's own r of −0.54 supports reading (b), so I'm checking the attempt record and the paper on that before choosing.

**Agent calls Bash**

```bash
head -c 29000 attempts/brennan-2016-01.yaml
```

```
schema_version: 3
id: brennan-2016-01
datasets:
- archive: openneuro
  id: ds002322
  version: 1.0.4
  doi: 10.18112/openneuro.ds002322.v1.0.4
  relation: primary
paper: doi:10.1016/j.bandl.2016.04.008
date: '2026-12-31'
entry: brennan-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/brennan-2016-01.yaml | head -c 29000
```

```
te
    (reading (b)), with 12 timecourses in place of 16, none passes (p = 0.032, 0.013 and 0.366), which
    would be not reproduced. No joint reading gives all three; 56.2% give some under (a) and 69.5% under
    (b). Question for the paper's authors. What were the region centres (Table S1), the scale of the BOLD
    timecourses, and the filtering of the predictors, and were word frequency and breaks orthogonal to
    Word Rate? The passages are Methods 2.4.2, 2.4.3 and 2.5; the shares above show how the readings differ.
    What the reader's answer changed. The criterion of fig4-cfg-surprisal-all-rois, which this claim uses,
    now gives two readings of the control predictors in its point (4), and both are run, in the localizer
    and the models. The outcome is the same as before the answer.
  deviations:
  - 23 participants, where the paper has 26 (two are not deposited, sub-38 has no preprocessed image);
    sub-53 is used from volume 15 of a damaged file.
  - The six movement parameters are estimated here from the raw images with the settings in the deposited
    SPM batch files, as the authors' are not deposited.
  - Sound power is the mean squared amplitude of the deposited audio in 10 ms bins (Methods 2.5 names
    'sound power' and no more); its root is shown as a variant.
  - Assumption. For each detail the criteria list as open, the outcome is that of the first reading listed
    (localizer with all non-syntactic predictors, highest peak, summed 50% rule, temporal pole included,
    centre of Heschl's gyrus, whole middle frontal gyrus, BOLD as extracted, predictors not filtered,
    sound convolved, correlated random effects, word frequency and prosodic breaks not orthogonal to Word
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/brennan-2016-01.yaml; ls -t attempts | head -5; grep -l "verifications" attempts/*.yaml | head -3
```

```
-surprisal-all-rois, which this claim uses, now gives two readings of the control predictors
    in its point (4), and both are run, in the whole brain model. The outcome is the same as before the
    answer.
  deviations:
  - 23 participants, where the paper has 26 (two are not deposited, sub-38 has no preprocessed image);
    sub-53 is used from volume 15 of a damaged file.
  - The six movement parameters are estimated here from the raw images with the settings in the deposited
    SPM batch files, as the authors' are not deposited.
  - Sound power is the mean squared amplitude of the deposited audio in 10 ms bins (Methods 2.5 names
    'sound power' and no more); its root is shown as a variant.
  - The voxel size is 2 mm, reading (a), as the deposited SPM batch files write the images at 2 mm; 3
    mm is shown by resampling the betas.
  - Word frequency and prosodic breaks are not made orthogonal to Word Rate, reading (a) of point (4)
    of fig4-cfg-surprisal-all-rois. Reading (b) is run and gives the same outcome.
  - One AR(1) coefficient per participant, pooled over voxels, stands in for SPM8's pooled estimate, and
    the random field theory p-values come from a reimplementation of SPM8's formulas.
  - Assumption. Predictors are sampled at the start of each volume. Figure 2, legend, says only 'sampled
    at 0.5 Hz to match the sampling rate of the collected data'. Mid-volume sampling, SPM's default, is
    shown as a variant. The start was chosen before any outcome was seen.
  - Assumption. The smallest cluster shown is 50 voxels, the paper's only stated extent (Methods 2.6).
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10*.txt; wc $f; grep -n -i -E "orthogonal|collinear|frequency|0\.5 ?Hz|slice|1 ?mm|movement|preprocess|coregis|normaliz|prosodic|clitic|AFNI|SPM|lme4|z-score|center|correlated with" $f | cut -c1-900
```

```
390 11067 72001 10.1016-j.bandl.2016.04.008.txt
55:To better characterize the role of syntactic structure in every-day language comprehension, we examine several different types of structure. These structure types can be viewed as points on a cline of increasing syntactic detail. Each type of structure implies different partial products of the comprehension process. We focus on three levels that have received significant attention in psycholinguistics. At one end are Markov models that use linear, word-to-word, surface dependencies. These are “string-level” language models. One step further along the cline are context-free grammars (CFG). These are “tree-level” models that directly derive the sorts of immediate-constituency relationships that linguists traditionally hold up as a central part of sentence structure. The particular grammars that we use at this point in the cline are free from empty categories and lack any systematic trea
71:Twenty-nine college-age volunteers participated for pay (17 women and 12 men, 18–24 years old). All qualified as right-handed on the Edinburgh handedness inventory Oldfield (1971) . They self-identified as native English speakers and gave their informed consent. As detailed below, we excluded from our analyses data from one participant due to excessive head movement and data from two participants due to poor behavioral performance, leaving twenty-six datasets for our analyses (15 women, 11 men).
75:The audio stimulus was Kristen McQuillan’s reading of the first chapter of Lewis Carroll’s Alice in Wonderland from librivox.org. We chose this text because of its enjoyability, its use in prior imaging work ( Brennan et al., 2012 ), and because of available fine-grained syntactic annotations ( VanWagenen et al., 2014 ). The chapter we used does not include significant word-play, such as the famous Jabberwocky poem that appears elsewhere in the story. To improve comprehensibility in the noisy scanner, the audio was normalized to 70 dB and
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat entries/brennan-2016/requirements.in; ls executed/brennan-2016/.venv/bin | head -30; cat > $TMPDIR/t1.py <<'E'
import sys; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, pandas as pd, io, scipy.io as sio
F=A.files(); a=A.words(A.table(F,'code/annotations.tsv')); p,r=A.sound(F)
np.savez('/tmp/claude-1001/snd.npz',p=p,r=r)
D=A.predictors(a,p)
t=a.off.notna()
def vif(D,c,others):
    X=np.c_[np.ones(len(D)),D[others]]; e=D[c]-X@np.linalg.lstsq(X,D[c],rcond=None)[0]
    return D[c].var()/e.var()
for n,Q in (('a',D),('b',A.orth_controls(D))):
    print(n,Q[['rate','freq','breaks','sound']].corr().round(3).rate.to_dict(),'VIF',{c:round(vif(Q,c,[k for k in A.CTRL if k!=c]),1) for c in A.CTRL})
def cs(Q): return round(Q['cfg.surp'].corr(Q['freq']),3)
for nm,f in dict(raw=a.freq, centred=a.freq-a.freq[t].mean(), z=(a.freq-a.freq[t].mean())/a.freq[t].std(), minus=16.96-a.freq).items():
    for cl in('drop','host'):
      Q=A.predictors(a.assign(freq=f),p,clitics=cl); print(nm,cl,'asis',cs(Q),'orth',cs(A.orth_controls(Q)))
print([n for n in F if 'sub-38' in n])
for s in ('18','38','39'):
    m=sio.loadmat(io.BytesIO(A.fetch(F[f'derivatives/sub-{s}/sub-{s}_preprocess.mat']['url'])),struct_as_record=False,squeeze_me=True)['matlabbatch']
    def walk(o,pre='',d=0):
        if hasattr(o,'_fieldnames'):
            for k in o._fieldnames: walk(getattr(o,k),pre+'.'+k,d+1)
        elif isinstance(o,np.ndarray) and o.dtype==object:
            if o.size>6: print(pre,o.shape,o.ravel()[0],'...',o.ravel()[-1])
            else:
                for i,x in enumerate(o.ravel()): walk(x,pre+f'[{i}]')
        else: print(pre,str(o)[:150])
    print('=====',s); walk(m)
E
executed/brennan-2016/.venv/bin/python $TMPDIR/t1.py
```

**Agent calls Bash**

```bash
cd  for u in https://raw.githubusercontent.com/spm/spm8/main/spm_defaults.m https://raw.githubusercontent.com/spm/spm8/master/spm_defaults.m https://raw.githubusercontent.com/neurodebian/spm8/master/spm_defaults.m https://raw.githubusercontent.com/spm/spm12/main/spm_defaults.m https://raw.githubusercontent.com/spm/spm12/master/spm_defaults.m; do echo "== $u"; curl -sL -m 30 $u | grep -n -i "fmri_t\|fmri.t" ; done; head -5 entries/brennan-2016/requirements.lock.txt; which uv; pip download antspyx --no-deps --python-version 3.13 --only-binary=:all: -d $TMPDIR/w 2>&1 | tail -2; pip download dipy --no-deps --python-version 3.13 --only-binary=:all: -d $TMPDIR/w 2>&1 | tail -2; sed -n 1,60p tools/entry.py; grep -n "verifications" -A25 attempts/zhuang-2025-01.yaml | head -60; grep -n "verifications" -A60 schemas/*.json | head -120
```

```
Thu Dec 31 06:28:06 UTC 2026
matplotlib
nibabel
nilearn
numpy
pandas
scipy
soundfile
statsmodels
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
cffi-gen-src
deactivate.bat
debugpy
[... 369 more lines not kept]
```

```
== https://raw.githubusercontent.com/spm/spm8/main/spm_defaults.m
82:defaults.stats.fmri.fmri_t  = 16;
83:defaults.stats.fmri.fmri_t0 = 1;
== https://raw.githubusercontent.com/spm/spm8/master/spm_defaults.m
82:defaults.stats.fmri.fmri_t  = 16;
83:defaults.stats.fmri.fmri_t0 = 1;
== https://raw.githubusercontent.com/neurodebian/spm8/master/spm_defaults.m
82:defaults.stats.fmri.fmri_t  = 16;
83:defaults.stats.fmri.fmri_t0 = 1;
== https://raw.githubusercontent.com/spm/spm12/main/spm_defaults.m
61:defaults.stats.fmri.t   = 16;
62:defaults.stats.fmri.t0  = 8;
== https://raw.githubusercontent.com/spm/spm12/master/spm_defaults.m
61:defaults.stats.fmri.t   = 16;
62:defaults.stats.fmri.t0  = 8;
# This file was autogenerated by uv via the following command:
#    uv pip compile --generate-hashes --python-version 3.13 requirements.in -o requirements.lock.txt
certifi==2026.11.20 \
    --hash=sha256:7422df25243767b9877031a2248cb14d09ddac9beee846f4cef3d5c9191d488f \
    --hash=sha256:af1cb240a8133f105aa52684a3a3258339d7f2fd0bd4e2812698ff5cf5588c4e
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; uv venv -q $TMPDIR/v --python 3.13 && uv pip install -q --python $TMPDIR/v/bin/python -r entries/brennan-2016/requirements.lock.txt antspyx ipykernel 2>&1 | tail -3
cat > $TMPDIR/pre.py <<'E'
import sys,time; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, nibabel as nib, gzip, io, ants
from scipy import ndimage
from nilearn import datasets
F=A.files(); sub=sys.argv[1]; t0=time.time()
def nim(a,aff): return nib.Nifti1Image(np.asarray(a,np.float32),aff)
T1=nib.Nifti1Image.from_bytes(gzip.decompress(A.fetch(F[f'sub-{sub}/anat/sub-{sub}_T1w.nii.gz']['url'])))
print(T1.shape,T1.header.get_zooms(),T1.affine)
h,raw=A.image(F,A.raw_name(F,sub)); aff=h.get_best_affine(); print(raw.shape,aff)
mov=A.realign(raw[...,:A.NVOL],aff,h.get_zooms()); print('realign',time.time()-t0)
def resl(v,p):
    ijk=np.indices(v.shape).reshape(3,-1); X=aff@np.vstack([ijk,np.ones(ijk.shape[1])])
    return ndimage.map_coordinates(v.astype(np.float32),(np.linalg.inv(aff)@A._rigid(p)@X)[:3],order=1).reshape(v.shape)
mean=np.mean([resl(raw[...,t],mov[t]) for t in range(10,372,10)],0)
epi=ants.from_nibabel(nim(mean,aff)); t1=ants.n4_bias_field_correction(ants.from_nibabel(nim(np.squeeze(T1.get_fdata()),T1.affine)))
tm=datasets.load_mni152_template(resolution=1); tpl=ants.from_nibabel(nim(tm.get_fdata(),tm.affine))
print('n4',time.time()-t0)
r1=ants.registration(fixed=epi,moving=t1,type_of_transform='Rigid',aff_metric='mattes',random_seed=1)
print('coreg',time.time()-t0)
import pandas as pd
r2=ants.registration(fixed=tpl,moving=t1,type_of_transform='SyN',random_seed=1); print('norm',time.time()-t0)
print('MI/corr T1 to MNI', np.corrcoef(r2['warpedmovout'].numpy().ravel(),tpl.numpy().ravel())[0,1], 'EPI-T1',np.corrcoef(r1['warpedmovout'].numpy().ravel(),mean.ravel())[0,1])
np.savez(f'/tmp/claude-1001/pre{sub}.npz',mov=mov,mean=mean)
xyz=(np.indices(A.SHAPE).reshape(3,-1).T@A.AFFINE[:3,:3].T+A.AFFINE[:3,3])
P=pd.DataFrame(xyz*[-1,-1,1],columns=list('xyz')).astype(float)
q=ants.apply_transforms_to_points(3,P,r2['fwdtransforms'])            # MNI -> T1
q=ants.apply_transforms_to_points(3,q[list('xyz')],r1['fwdtransforms'],whichtoinvert=[True])  # T1 -> EPI
E=np.c_[q[list('xyz')].to_numpy()*[-1,-1,1],np.ones(len(q))].T
inv=np.linalg.inv(aff); out=np.empty((362,)+A.SHAPE,np.float32); s=3/2.3548/2
for i,t in enumerate(range(10,372)):
    out[i]=ndimage.gaussian_filter(ndimage.map_coordinates(raw[...,t].astype(np.float32),(inv@A._rigid(mov[t])@E)[:3],order=1).reshape(A.SHAPE),s)
print('done',time.time()-t0)
np.save(f'/tmp/claude-1001/own{sub}.npy',out)
if A.pre_name(sub) in F:
    dep,first=A.preprocessed(F,sub); m=A.brain_mask()
    a=out[:,m][:,::7].astype(np.float64); b=dep[:,m][:,::7].astype(np.float64)
    print('spatial r of means',np.corrcoef(a.mean(0),b.mean(0))[0,1])
    fa,fb=A.dct_filter(a),A.dct_filter(b); r=(fa*fb).sum(0)/np.sqrt((fa**2).sum(0)*(fb**2).sum(0))
    print('voxel temporal r: median',np.nanmedian(r),np.nanpercentile(r,[10,90]))
E
time $TMPDIR/v/bin/python $TMPDIR/pre.py 37; date -u
```

```
Thu Dec 31 06:28:43 UTC 2026
         *** CMake configuration failed

hint: Build failures usually indicate a problem with the package or the build environment
Traceback (most recent call last):
  File "/tmp/claude-1001/pre.py", line 2, in <module>
    import alice as A, numpy as np, nibabel as nib, gzip, io, ants
  File "entries/brennan-2016/alice.py", line 29, in <module>
    import nibabel as nib
ModuleNotFoundError: No module named 'nibabel'

real	0m0.048s
user	0m0.039s
sys	0m0.007s
Thu Dec 31 06:29:54 UTC 2026
```

**Agent**

The venv was building a package from source. I'll use the prebuilt wheel I already downloaded and run sub-37 and sub-38 in parallel.

**Agent calls Bash**

```bash
cd  date -u; $TMPDIR/v/bin/python -V; ls $TMPDIR/w
(uv pip install -q --python $TMPDIR/v/bin/python --only-binary :all: -r entries/brennan-2016/requirements.lock.txt 2>&1 | tail -5
uv pip install -q --python $TMPDIR/v/bin/python --only-binary :all: antspyx==0.6.3 2>&1 | tail -5)
date -u
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=2 OPENBLAS_NUM_THREADS=1
for s in 37 38; do timeout 600 $TMPDIR/v/bin/python $TMPDIR/pre.py $s > $TMPDIR/pre$s.log 2>&1 & done; wait; tail -n 25 $TMPDIR/pre37.log $TMPDIR/pre38.log; date -u
```

```
Thu Dec 31 06:30:00 UTC 2026
Python 3.13.18
antspyx-0.6.3-cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
dipy-1.12.1-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl
Thu Dec 31 06:30:02 UTC 2026
==> /tmp/claude-1001/pre37.log <==
(176, 280, 280) (np.float32(1.0), np.float32(1.0), np.float32(1.0)) [[-9.99993801e-01 -3.49514210e-03 -4.42481396e-04  8.78082809e+01]
 [ 3.52053321e-03 -9.96106386e-01 -8.80893320e-02  1.81271240e+02]
 [-1.32873771e-04 -8.80903453e-02  9.96112466e-01 -1.62418549e+02]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]]
(72, 72, 44, 374) [[ -3.           0.           0.         106.5       ]
 [  0.          -2.98583794  -0.291154   134.55099487]
 [  0.          -0.291154     2.98583794 -55.2784996 ]
 [  0.           0.           0.           1.        ]]
realign 10.119854927062988
Traceback (most recent call last):
  File "/tmp/claude-1001/pre.py", line 15, in <module>
    epi=ants.from_nibabel(nim(mean,aff)); t1=ants.n4_bias_field_correction(ants.from_nibabel(nim(np.squeeze(T1.get_fdata()),T1.affine)))
        ^^^^^^^^^^^^^^^^^
AttributeError: module 'ants' has no attribute 'from_nibabel'
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p='/tmp/claude-1001/pre.py'; s=open(p).read()
s=s.replace("def nim(a,aff): return nib.Nifti1Image(np.asarray(a,np.float32),aff)","""def nim(a,aff):
    L=np.diag([-1.,-1,1])@aff[:3,:3]; sp=np.linalg.norm(L,axis=0)
    return ants.from_numpy(np.ascontiguousarray(a,np.float32),origin=list(aff[:3,3]*[-1,-1,1]),spacing=list(map(float,sp)),direction=L/sp)""").replace("ants.from_nibabel(nim(","(nim(")
open(p,'w').write(s)
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=2 OPENBLAS_NUM_THREADS=1
for s in 37 38; do timeout 900 $TMPDIR/v/bin/python $TMPDIR/pre.py $s > $TMPDIR/pre$s.log 2>&1 & done; wait; tail -n 14 $TMPDIR/pre37.log $TMPDIR/pre38.log; date -u
```

```
==> /tmp/claude-1001/pre37.log <==
 [-1.32873771e-04 -8.80903453e-02  9.96112466e-01 -1.62418549e+02]
 [ 0.00000000e+00  0.00000000e+00  0.00000000e+00  1.00000000e+00]]
(72, 72, 44, 374) [[ -3.           0.           0.         106.5       ]
 [  0.          -2.98583794  -0.291154   134.55099487]
 [  0.          -0.291154     2.98583794 -55.2784996 ]
 [  0.           0.           0.           1.        ]]
realign 9.463396310806274
n4 70.33809518814087
coreg 72.81887483596802
norm 146.62965273857117
MI/corr T1 to MNI 0.8632400375342373 EPI-T1 0.6942089252227784
done 157.50906920433044
spatial r of means 0.3097203417836903
voxel temporal r: median 0.9999153815292973 [0.9970628 0.9999841]

==> /tmp/claude-1001/pre38.log <==
(176, 256, 256) (np.float32(0.9999999), np.float32(0.9999999), np.float32(0.9999999)) [[  -0.99999988   -0.           -0.           84.4223175 ]
 [  -0.           -0.99999988   -0.          149.73199463]
 [   0.            0.            0.99999988 -163.31309509]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/diag.py <<'E'
import sys; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np
from scipy import ndimage
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
F=A.files(); dep,_=A.preprocessed(F,'37'); own=np.load('/tmp/claude-1001/own37.npy',mmap_mode='r')
np.save('/tmp/claude-1001/dep37.npy',dep)
m=A.brain_mask(); md,mo=dep[::6].mean(0),np.asarray(own[::6]).mean(0)
c=lambda x,y:np.corrcoef(x,y)[0,1]
print('mean r in mask',c(md[m],mo[m]),'whole',c(md.ravel(),mo.ravel()))
best=max(((c(np.roll(mo,s,(0,1,2))[m],md[m]),s) for s in [(i,j,k) for i in(-3,-2,-1,0,1,2,3) for j in(-4,-2,-1,0,1,2,4) for k in(-4,-2,-1,0,1,2,4)])); print('best shift vox',best)
a=np.asarray(own[:,m][:,::7]).astype(float); b=dep[:,m][:,::7].astype(float)
fa,fb=[A.dct_filter(x-x.mean(0)) for x in(a,b)]; r=(fa*fb).sum(0)/np.sqrt((fa**2).sum(0)*(fb**2).sum(0)+1e-9)
print('temporal r centred',np.percentile(r,[10,50,90]))
from nilearn import datasets,image; import nibabel as nib
T=image.resample_to_img(datasets.load_mni152_template(resolution=1),nib.Nifti1Image(np.zeros(A.SHAPE),A.AFFINE),force_resample=True,copy_header=True).get_fdata()
fig,ax=plt.subplots(3,3,figsize=(9,9))
for i,(n,v) in enumerate((('MNI',T),('deposited 37',md),('own 37',mo))):
    for j,s in enumerate((v[39],v[:,50],v[:,:,30])): ax[i,j].imshow(s.T,origin='lower',cmap='gray'); ax[i,j].contour((m[39],m[:,50],m[:,:,30])[j].T,levels=[.5],colors='r',linewidths=.6); ax[i,j].axis('off')
    ax[i,0].set_title(n)
plt.savefig('/tmp/claude-1001/diag.png',dpi=70)
E
$TMPDIR/v/bin/python $TMPDIR/diag.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/diag.png"
}
```

```
Thu Dec 31 06:33:33 UTC 2026
mean r in mask 0.3079220980195459 whole 0.6380626631752625
best shift vox (np.float64(0.41418381467118975), (0, -4, 2))
temporal r centred [-0.05924324  0.09562308  0.45786687]
Thu Dec 31 06:33:48 UTC 2026
```

Result: no output.

**Agent calls Bash**

```bash
cd  date -u; curl -s https://api.github.com/repos/spm/spm8/commits/main | grep -m1 '"sha"'; curl -s https://api.github.com/repos/spm/spm8/contents/templates | grep -E '"name"|"size"' | head -20
cat > $TMPDIR/pre2.py <<'E'
import sys,time; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, nibabel as nib, gzip, io, ants, pandas as pd
from scipy import ndimage
F=A.files(); sub=sys.argv[1]; t0=time.time()
def nim(a,aff):
    L=np.diag([-1.,-1,1])@aff[:3,:3]; sp=np.linalg.norm(L,axis=0)
    return ants.from_numpy(np.ascontiguousarray(a,np.float32),origin=list(aff[:3,3]*[-1,-1,1]),spacing=list(map(float,sp)),direction=L/sp)
b=A.fetch('https://raw.githubusercontent.com/spm/spm8/main/templates/T1.nii')
tm=nib.Nifti1Image.from_bytes(b); print('template',tm.shape,tm.affine.tolist(),len(b))
T1=nib.Nifti1Image.from_bytes(gzip.decompress(A.fetch(F[f'sub-{sub}/anat/sub-{sub}_T1w.nii.gz']['url'])))
h,raw=A.image(F,A.raw_name(F,sub)); aff=h.get_best_affine()
mov=A.realign(raw[...,:A.NVOL],aff,h.get_zooms()); inv=np.linalg.inv(aff)
ijk=np.indices(raw.shape[:3]).reshape(3,-1); X=aff@np.vstack([ijk,np.ones(ijk.shape[1])])
mean=np.mean([ndimage.map_coordinates(raw[...,t].astype(np.float32),(inv@A._rigid(mov[t])@X)[:3],order=1) for t in range(10,372,20)],0).reshape(raw.shape[:3])
t1=np.squeeze(T1.get_fdata()).astype(np.float32); z=np.array(T1.header.get_zooms()[:3])
sm=ndimage.gaussian_filter(t1,8/2.3548/z)
epi,T,S,tpl=nim(mean,aff),nim(t1,T1.affine),nim(sm,T1.affine),nim(tm.get_fdata(),tm.affine)
print('ready',time.time()-t0)
r1=ants.registration(fixed=epi,moving=T,type_of_transform='Rigid',random_seed=1); print('coreg',time.time()-t0)
xyz=(np.indices(A.SHAPE).reshape(3,-1).T@A.AFFINE[:3,:3].T+A.AFFINE[:3,3])
P=pd.DataFrame(xyz*[-1,-1,1],columns=list('xyz')).astype(float); m=A.brain_mask(); s=3/2.3548/2
dep=A.preprocessed(F,sub)[0] if A.pre_name(sub) in F else None
for kind in ('Affine','SyN'):
    r2=ants.registration(fixed=tpl,moving=S,type_of_transform=kind,random_seed=1)
    q=ants.apply_transforms_to_points(3,P,r2['fwdtransforms']); q=ants.apply_transforms_to_points(3,q[list('xyz')],r1['fwdtransforms'],whichtoinvert=[True])
    E=np.c_[q[list('xyz')].to_numpy()*[-1,-1,1],np.ones(len(q))].T
    ts=np.arange(10,372,3)
    out=np.array([ndimage.gaussian_filter(ndimage.map_coordinates(raw[...,t].astype(np.float32),(inv@A._rigid(mov[t])@E)[:3],order=1).reshape(A.SHAPE),s) for t in ts])
    np.save(f'/tmp/claude-1001/mean{sub}{kind}.npy',out.mean(0)); print(kind,time.time()-t0,'coverage of mask',(out.mean(0)[m]>.3*np.median(out.mean(0)[m])).mean())
    if dep is not None:
        a=out[:,m][:,::7].astype(float); b=dep[ts-10][:,m][:,::7].astype(float); a-=a.mean(0)*1; 
        r_sp=np.corrcoef(out.mean(0)[m],dep[ts-10].mean(0)[m])[0,1]; b-=b.mean(0)
        k=lambda x:x-np.outer(np.arange(len(x))-len(x)/2,((np.arange(len(x))-len(x)/2)@x)/((np.arange(len(x))-len(x)/2)**2).sum())
        a,b=k(a),k(b); r=(a*b).sum(0)/np.sqrt((a**2).sum(0)*(b**2).sum(0)+1e-9); print('   spatial r',r_sp,'temporal r 10/50/90%',np.percentile(r,[10,50,90]))
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OPENBLAS_NUM_THREADS=1
for s in 37 36 38; do timeout 600 $TMPDIR/v/bin/python $TMPDIR/pre2.py $s > $TMPDIR/p2$s.log 2>&1 & done; wait; tail -n 14 $TMPDIR/p2*.log; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  git ls-remote https://github.com/spm/spm8 HEAD; cat > $TMPDIR/d2.py <<'E'
import sys; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, gzip, nibabel as nib
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
m=A.brain_mask(); F=A.files()
fig,ax=plt.subplots(4,3,figsize=(9,11))
T=nib.Nifti1Image.from_bytes(gzip.decompress(A.fetch(F['sub-38/anat/sub-38_T1w.nii.gz']['url'])))
h,raw=A.image(F,A.raw_name(F,'38')); 
rows=[('own 38 affine',np.load('/tmp/claude-1001/mean38Affine.npy')),('own 36 affine',np.load('/tmp/claude-1001/mean36Affine.npy')),('raw EPI 38',raw[...,20]),('T1 38',np.squeeze(T.get_fdata()))]
for i,(n,v) in enumerate(rows):
    c=[k//2 for k in v.shape]
    for j,s in enumerate((v[c[0]],v[:,c[1]],v[:,:,c[2]])):
        ax[i,j].imshow(s.T,origin='lower',cmap='gray'); ax[i,j].axis('off')
        if i<2: ax[i,j].contour((m[c[0]],m[:,c[1]],m[:,:,c[2]])[j].T,levels=[.5],colors='r',linewidths=.6)
    ax[i,0].set_title(n)
plt.savefig('/tmp/claude-1001/d2.png',dpi=65)
v=rows[0][1]; xyz=np.indices(A.SHAPE).reshape(3,-1).T@A.AFFINE[:3,:3].T+A.AFFINE[:3,3]; Z=xyz[:,2].reshape(A.SHAPE); lo=m&(v<=.3*np.median(v[m]))
print('uncovered mask voxels by z:',{int(z):round(float(lo[Z==z].sum()/max(m[Z==z].sum(),1)),2) for z in np.unique(Z)[::5]}, h.get_best_affine().round(1).tolist())
E
$TMPDIR/v/bin/python $TMPDIR/d2.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d2.png"
}
```

```
29d67c03ecd49bac7daca905c734aacc15dadc78	HEAD
uncovered mask voxels by z: {-50: 0.87, -40: 0.76, -30: 0.62, -20: 0.36, -10: 0.22, 0: 0.18, 10: 0.11, 20: 0.02, 30: 0.0, 40: 0.0, 50: 0.0, 60: 0.0, 70: 0.0, 80: 0.0} [[-3.0, -0.0, -0.0, 106.5], [-0.0, -3.0, -0.0, 106.5], [0.0, 0.0, 3.0, -64.5], [0.0, 0.0, 0.0, 1.0]]
```

Result: no output.

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/flip.py <<'E'
import sys,time; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, nibabel as nib, gzip, ants
F=A.files(); sub=sys.argv[1]
def nim(a,aff):
    L=np.diag([-1.,-1,1])@aff[:3,:3]; sp=np.linalg.norm(L,axis=0)
    return ants.from_numpy(np.ascontiguousarray(a,np.float32),origin=list(aff[:3,3]*[-1,-1,1]),spacing=list(map(float,sp)),direction=L/sp)
T1=nib.Nifti1Image.from_bytes(gzip.decompress(A.fetch(F[f'sub-{sub}/anat/sub-{sub}_T1w.nii.gz']['url'])))
h,raw=A.image(F,A.raw_name(F,sub)); aff=h.get_best_affine(); v=raw[...,10:30].mean(-1)
t1=np.squeeze(T1.get_fdata()).astype(np.float32); T=nim(t1,T1.affine)
print(sub,A.raw_name(F,sub).split('/')[-1],'q',int(h['qform_code']),'s',int(h['sform_code']),'pixdim0',float(h['pixdim'][0]),'diag',np.diag(aff)[:3].round(2),'T1',nib.aff2axcodes(T1.affine),'EPI',nib.aff2axcodes(aff),'descrip',h['descrip'])
B=v>.3*np.percentile(v,98)
for name,ax in (('as is',()),('y',(1,)),('x',(0,)),('xy',(0,1))):
    w=np.flip(v,ax) if ax else v
    r=[]
    for seed in (1,2):
        e=nim(w,aff); g=ants.registration(fixed=e,moving=T,type_of_transform='Rigid',random_seed=seed)
        o=g['warpedmovout'].numpy(); k=(np.flip(B,ax) if ax else B)
        H=np.histogram2d(w[k],o[k],bins=32)[0]; p=H/H.sum(); px,py=p.sum(1,keepdims=True),p.sum(0,keepdims=True)
        r.append(round(float((p[p>0]*np.log(p[p>0]/(px@py)[p>0])).sum()),4))
    print('   flip',name,'MI',r)
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OPENBLAS_NUM_THREADS=1
echo 38 37 36 35 39 41 | xargs -n1 -P4 -I{} sh -c 'timeout 300 $TMPDIR/v/bin/python $TMPDIR/flip.py {} > $TMPDIR/fl{}.log 2>&1'; echo 38 37 36 35 39 41 | tr ' ' '\n' | while read s; do cat $TMPDIR/fl$s.log; done; date -u
```

```
Thu Dec 31 06:35:48 UTC 2026
xargs: warning: options --max-args and --replace/-I/-i are mutually exclusive, ignoring previous --max-args value
cat: /tmp/claude-1001/fl38.log: No such file or directory
cat: /tmp/claude-1001/fl37.log: No such file or directory
cat: /tmp/claude-1001/fl36.log: No such file or directory
cat: /tmp/claude-1001/fl35.log: No such file or directory
cat: /tmp/claude-1001/fl39.log: No such file or directory
cat: /tmp/claude-1001/fl41.log: No such file or directory
Thu Dec 31 06:36:26 UTC 2026
```

**Agent**

The `xargs` flags were wrong, so all the participants went to a single call. I'm rerunning with four at a time.

**Agent calls Bash**

```bash
cd  ls $TMPDIR/fl*; export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OPENBLAS_NUM_THREADS=1
printf '%s\n' 38 37 36 35 39 41 23 30 | xargs -P4 -I{} sh -c 'timeout 200 $TMPDIR/v/bin/python $TMPDIR/flip.py {} > $TMPDIR/fl{}.log 2>&1'; for s in 38 37 36 35 23 30 39 41; do tail -5 $TMPDIR/fl$s.log; done; date -u
```

```
/tmp/claude-1001/fl38
/tmp/claude-1001/flip.py
38 sub-38_task-alice_bold.nii.gz q 1 s 1 pixdim0 1.0 diag [-3. -3.  3.] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.0329, 0.0327]
   flip y MI [0.2137, 0.2148]
   flip x MI [0.0299, 0.0285]
   flip xy MI [0.1828, 0.1831]
37 sub-37_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3.   -2.99  2.99] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.2342, 0.2356]
   flip y MI [0.0357, 0.0466]
   flip x MI [0.192, 0.1895]
   flip xy MI [0.0431, 0.0548]
36 sub-36_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3. -3.  3.] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.1982, 0.1963]
   flip y MI [0.0764, 0.0722]
   flip x MI [0.1587, 0.1561]
   flip xy MI [0.0755, 0.0745]
35 sub-35_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3. -3.  3.] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.1854, 0.1886]
   flip y MI [0.0512, 0.0547]
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OPENBLAS_NUM_THREADS=1
sed -e "s/(('as is',()),('y',(1,)),('x',(0,)),('xy',(0,1)))/(('as is',()),('y',(1,)))/" -e "s/seed in (1,2)/seed in (1,)/" $TMPDIR/flip.py > $TMPDIR/flip2.py; grep -c "('xy'" $TMPDIR/flip2.py
sed -e "s/h,raw=A.image(F,A.raw_name(F,sub)); aff/h,raw=A.image(F,A.raw_name(F,sub)); raw=raw[:,::-1] if sub=='38' else raw; aff/" -e "s/('Affine','SyN')/('Affine',)/" -e "s/mean{sub}{kind}/fix{sub}{kind}/" $TMPDIR/pre2.py > $TMPDIR/pre3.py
printf '%s\n' "pre3.py 38" "flip2.py 18" "flip2.py 22" "flip2.py 24" "flip2.py 26" "flip2.py 28" "flip2.py 31" "flip2.py 42" "flip2.py 43" "flip2.py 44" "flip2.py 45" "flip2.py 46" "flip2.py 47" "flip2.py 48" "flip2.py 49" "flip2.py 50" "flip2.py 51" "flip2.py 52" "flip2.py 53" | xargs -P4 -L1 sh -c 'timeout 200 $TMPDIR/v/bin/python $TMPDIR/$0 $1 > "$TMPDIR/all_$1.log" 2>&1'
cat $TMPDIR/all_*.log | cut -c1-150; grep -n "github\|urlopen\|http" tools/entry.py | head; date -u
```

```
Thu Dec 31 06:38:22 UTC 2026
0
18 sub-18_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3. -3.  3.] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.1865]
   flip y MI [0.0498]
22 sub-22_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3.   -2.97  2.97] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.1778]
   flip y MI [0.0684]
24 sub-24_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3. -3.  3.] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.1467]
   flip y MI [0.0404]
26 sub-26_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3.   -2.99  2.99] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.173]
   flip y MI [0.1197]
28 sub-28_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3.   -2.96  2.96] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.1701]
   flip y MI [0.0522]
31 sub-31_task-alice_bold.nii.gz q 1 s 2 pixdim0 1.0 diag [-3. -3.  3.] T1 ('L', 'P', 'S') EPI ('L', 'P', 'S') descrip np.bytes_(b'')
   flip as is MI [0.2189]
   flip y MI [0.0434]
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cp entries/brennan-2016/alice.py $TMPDIR/alice_old.py; cp entries/brennan-2016/reproduce_brennan_2016.ipynb $TMPDIR/nb_old.ipynb; cp attempts/brennan-2016-01.yaml $TMPDIR/rec_old.yaml
cat > $TMPDIR/edit.py <<'E'
p='entries/brennan-2016/alice.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''  orthogonal to Word Rate too. Both readings are run through the localizer, the region models and the
  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal.
''','''  orthogonal to Word Rate too. Both readings are run through the localizer, the region models and the
  whole brain model: (a) "asis", not orthogonal, and (b) "orth", orthogonal. Reading (b) is adopted, an
  assumption: it alone gives the paper's correlation of -0.54 between cfg.surp and word frequency (2.5).
- sampling at the start of each volume: an assumption, as Figure 2 says only "sampled at 0.5 Hz". It is
  the default of SPM8, the paper's software (fmri_t0 = 1 in spm_defaults.m, github.com/spm/spm8 at commit
  29d67c0; SPM12 changed it to the middle of the volume).
- areas of the whole brain claims: each voxel has the most probable cortical label of the Harvard-Oxford
  atlas, an assumption, as the criteria name the labels and no probability. label_reach() shows others.
''')
r('''  batch files (reference first volume, 5 mm smoothing, 4 mm sampling), as they are not deposited.
''','''  batch files (reference first volume, 5 mm smoothing, 4 mm sampling), as they are not deposited.
- sub-38 has no preprocessed image. own_series() makes one from the raw image for a variant, after the
  steps of the deposited batch files, with SPM8's T1 template and an affine fit by ANTs.
''')
r('''         "093fe0f360941a89bcc3e019ffbe54c57fc083e5/atlasreader/data/atlases/")
''','''         "093fe0f360941a89bcc3e019ffbe54c57fc083e5/atlasreader/data/atlases/")
SPM_T1 = "https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/templates/T1.nii"
''')
r('''def brain_mask():''','''# sub-38's raw image is stored with its second axis reversed against its header (cell finding-sub38-reversed)
REVERSED = {"38"}


def _ants(a, affine):
    """An array with a RAS affine as an ANTs image (LPS)."""
    import ants
    L = np.diag([-1., -1, 1]) @ affine[:3, :3]
    size = np.linalg.norm(L, axis=0)
    return ants.from_numpy(np.ascontiguousarray(a, np.float32), origin=list(affine[:3, 3] * [-1, -1, 1]),
                           spacing=[float(v) for v in size], direction=L / size)


def t1_image(F, sub):
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(F[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["url"])))
    return np.squeeze(im.get_fdata()).astype(np.float32), im.affine, im.header.get_zooms()[:3]


def flip_fit(args):
    """Mutual information of the raw EPI with the participant's own T1 after a rigid fit, by flip of the EPI.

    flips: names -> axes reversed. The header's affine is kept, so the best flip should be none.
    """
    import ants
    F, sub, flips = args
    t1, a1, _ = t1_image(F, sub)
    h, raw = image(F, raw_name(F, sub))
    v = raw[..., 10:30].mean(-1)
    out = {}
    for name, ax in flips.items():
        w = np.flip(v, ax) if ax else v
        fit = ants.registration(fixed=_ants(w, h.get_best_affine()), moving=_ants(t1, a1),
                                type_of_transform="Rigid", random_seed=1)
        o, k = fit["warpedmovout"].numpy(), w > .3 * np.percentile(w, 98)
        p = np.histogram2d(w[k], o[k], bins=32)[0]
        p /= p.sum()
        q = p.sum(1, keepdims=True) @ p.sum(0, keepdims=True)
        out[name] = round(float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum()), 3)
    return sub, out


def own_series(F, sub, raw, h, mov):
    """A preprocessed series made here from the raw one: (volumes kept, x, y, z).

    The steps of the deposited batch files: realign to the first volume, T1 to the mean EPI (rigid, mutual
    information), T1 smoothed by 8 mm to SPM8's T1 template, write at 2 mm, smooth by 3 mm. The last fit is
    affine, by ANTs, where SPM8 adds smooth warps. All transforms are applied in one linear interpolation.
    """
    import ants
    aff = h.get_best_affine()
    inv = np.linalg.inv(aff)
    pull = lambda t, xyz: ndimage.map_coordinates(raw[..., t].astype(np.float32), (inv @ _rigid(mov[t]) @ xyz)[:3], order=1)
    g = np.indices(raw.shape[:3]).reshape(3, -1)
    g = aff @ np.vstack([g, np.ones(g.shape[1])])
    mean = np.mean([pull(t, g) for t in range(NDROP, NVOL, 20)], 0).reshape(raw.shape[:3])
    t1, a1, size = t1_image(F, sub)
    tpl = nib.Nifti1Image.from_bytes(fetch(SPM_T1))
    coreg = ants.registration(fixed=_ants(mean, aff), moving=_ants(t1, a1), type_of_transform="Rigid", random_seed=1)
    norm = ants.registration(fixed=_ants(tpl.get_fdata(), tpl.affine), type_of_transform="Affine", random_seed=1,
                             moving=_ants(ndimage.gaussian_filter(t1, 8 / 2.3548 / np.array(size)), a1))
    lps = np.array([-1, -1, 1])
    xyz = np.indices(SHAPE).reshape(3, -1).T @ AFFINE[:3, :3].T + AFFINE[:3, 3]
    q = pd.DataFrame(xyz * lps, columns=list("xyz")).astype(float)
    q = ants.apply_transforms_to_points(3, q, norm["fwdtransforms"])[list("xyz")]
    q = ants.apply_transforms_to_points(3, q, coreg["fwdtransforms"], whichtoinvert=[True])[list("xyz")]
    q = np.c_[q.to_numpy() * lps, np.ones(len(q))].T
    return np.array([ndimage.gaussian_filter(pull(t, q).reshape(SHAPE), 3 / 2.3548 / 2)
                     for t in range(NDROP, NVOL)], np.float32)


def brain_mask():''')
r('''    sampled at the middle of each volume (SPM's default), a variant.
''','''    sampled at the middle of each volume, a variant. "host", "orth_host": clitics added to the word before
    them, a variant for the localizer and the region models only.
''')
r('''    M = predictors(a, power, onset, shift=TR / 2)
''','''    M = predictors(a, power, onset, shift=TR / 2)
    H = predictors(a, power, onset, clitics="host")
''')
r('''                orth_mid=orth_controls(M))
''','''                orth_mid=orth_controls(M), host=H, orth_host=orth_controls(H))
''')
r('''def subject(F, sub, P, mask, area, XYZ, centre):''','''def subject(F, sub, P, mask, area, XYZ, centre, own=False):''')
r('''    The localizer is fitted with each table, and with Word Rate alone ("alone"); the whole brain
    model with each table.
    """
    h, raw = image(F, raw_name(F, sub))
''','''    The localizer is fitted with each table, and with Word Rate alone ("alone"); the whole brain
    model with each table but the two with clitics added. own: preprocess here (own_series).
    """
    h, raw = image(F, raw_name(F, sub))
    if sub in REVERSED:
        raw = raw[:, ::-1]
''')
r('''    del raw
    img, first = preprocessed(F, sub)
''','''    # Does the preprocessed series start at the first scan? Volume to volume change of a central block in both.
    c = [slice(int(.3 * s), int(.65 * s)) for s in nraw[:3]]
    rg = raw[(*c, slice(None))].astype(np.float32).mean((0, 1, 2))
    img, first = (own_series(F, sub, raw, h, mov), NDROP) if own else preprocessed(F, sub)
    del raw
    pg = img[:, 25:55, 30:65, 20:45].astype(np.float32).mean((1, 2, 3))
    offset = {o: round(float(np.corrcoef(np.diff(rg[first + o:first + o + len(pg)])[:len(pg) - 3],
                                         np.diff(pg)[:len(pg) - 3])[0, 1]), 2) for o in (-2, -1, 0, 1, 2)}
''')
r('''    for loc, T in P.items():
        W = T[CTRL''','''    for loc, T in P.items():
        if "host" in loc:
            continue
        W = T[CTRL''')
r('''                auditory=stl)
''','''                auditory=stl, offset=offset, mean=img.mean(0)[mask],
                check=dct_filter(img.reshape(len(img), -1)[:, flat[::23]].astype(np.float64)))
''')
r('''def _extract(sub):
    t = time.time()
''','''def _extract(job):
    sub, own = job
    t = time.time()
''')
r('''_G["XYZ"], _G["centre"])
''','''_G["XYZ"], _G["centre"], own)
''')
r('''    """subject() for every participant; about 3 GB of memory per process."""''','''    """subject() for every (participant, own); about 3 GB of memory per process."""''')
r('''            bold="raw", hp=False, sound="conv", corr=True, ctrl="asis")''','''            bold="raw", hp=False, sound="conv", corr=True, ctrl="orth")''')
r('''# The main reading: the first the criteria list for every open detail.
''','''# The main reading: the first the criteria list for every open detail, but for the control predictors (ctrl),
# where the second is adopted.
''')
r('''def cluster_table(g, L''','''def label_reach(g, P, lab, p, kmin, names, sign=1):
    """For each cluster, its voxels in each named area under other labelling rules than the most probable label.

    names: name -> list of label numbers. Rules: probability of any of them above 0, 25 or 50 percent.
    """
    out = []
    cl, num = g.clusters(p, kmin, sign)
    for c in cl:
        m = num == c["id"]
        q = {n: P[..., i].max(-1)[m] for n, i in names.items()}
        x = np.argwhere(m) @ AFFINE[:3, :3].T + AFFINE[:3, 3]
        out.append(dict(k=c["k"], p_fwe=round(c["p_fwe"], 3), extent=[(int(a), int(b)) for a, b in zip(x.min(0), x.max(0))],
                        **{f"{n} >{u}%": int((v > u).sum()) for n, v in q.items() for u in (0, 25, 50)}))
    return out


def cluster_table(g, L''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit.py && printf 'antspyx\n' >> entries/brennan-2016/requirements.in && cat entries/brennan-2016/requirements.in | tail -3; grep -n "def extract" -A8 entries/brennan-2016/alice.py; date -u
```

```
soundfile
statsmodels
antspyx
858:def extract(subs, workers=3, **shared):
859-    """subject() for every (participant, own); about 3 GB of memory per process."""
860-    import multiprocessing as mp
861-    _G.update(shared)
862-    with mp.get_context("fork").Pool(workers, maxtasksperchild=1) as pool:
863-        return pool.map(_extract, subs, chunksize=1)
864-
865-
866-def prediction_sets(R, a, x, orth=False, **kw):
Thu Dec 31 06:40:09 UTC 2026
```

**Agent calls Bash**

```bash
cd  date -u; sed -i 's/astype(np.float64)))$/astype(np.float64)).astype(np.float32))/' entries/brennan-2016/alice.py; grep -n "flat\[::23\]" entries/brennan-2016/alice.py
(python tools/entry.py lock entries/brennan-2016 2>&1 | tail -3; git diff --stat entries/brennan-2016/requirements.lock.txt) &
cat > $TMPDIR/ext.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
import sys,pickle,time; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np
if __name__=='__main__':
    t=time.time(); F=A.files(); a=A.words(A.table(F,'code/annotations.tsv')); power,_=A.sound(F); mask=A.brain_mask(); P,lab,XYZ=A.atlas()
    jobs=eval(sys.argv[1]) if len(sys.argv)>1 else [(s,True) for s in ('38','37','36')]+[(k.split('/')[0][4:],False) for k in sorted(F) if k.endswith('events.tsv') and A.pre_name(k.split('/')[0][4:]) in F]
    R=A.extract(jobs,F=F,a=a,power=power,mask=mask,area=A.areas(P,lab,XYZ),XYZ=XYZ,centre=A.opercularis_centre(P,lab,XYZ))
    pickle.dump(R,open('/tmp/claude-1001/R%s.pkl'%('t' if len(sys.argv)>1 else ''),'wb'))
    for r in R: print(r['sub'],r['offset'],round(r['seconds']),r['first'],len(r['peaks']),round(r['grand_mean']))
    print(len(R),time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/ext.py "[('37',True),('53',False)]" & wait; date -u
```

```
Thu Dec 31 06:40:22 UTC 2026
563:                check=dct_filter(img.reshape(len(img), -1)[:, flat[::23]].astype(np.float64)).astype(np.float32))
wrote brennan-2016/requirements.lock.txt (Python 3.13, with hashes)
 entries/brennan-2016/requirements.lock.txt | 117 ++++++++++++++++++++++++++++-
 1 file changed, 113 insertions(+), 4 deletions(-)
37 {-2: -0.34, -1: 0.2, 0: 0.79, 1: 0.03, 2: -0.3} 53 10 396 3161
53 {-2: -0.4, -1: 0.28, 0: 0.81, 1: 0.03, 2: -0.45} 31 15 396 3109
2 58.50643062591553
Thu Dec 31 06:41:21 UTC 2026
[This command modified 1 file you've previously read: entries/brennan-2016/alice.py. Call Read before editing.]
```

**Agent calls Bash**

```bash
cd  date -u; git diff entries/brennan-2016/requirements.lock.txt | grep '^[-+][a-z]' ; $TMPDIR/v/bin/python $TMPDIR/ext.py > $TMPDIR/ext.log 2>&1; cat $TMPDIR/ext.log; date -u
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/alice_add.py <<'E'
p='entries/brennan-2016/alice.py'; s=open(p).read()
a='''def group_maps(R, mask'''
assert s.count(a)==1
s=s.replace(a,'''def _variant(kw):
    return variant(**kw)


def variants(jobs, workers=4):
    """variant() for several sets of arguments at once: name -> its keyword arguments."""
    import multiprocessing as mp
    with mp.get_context("fork").Pool(workers) as pool:
        return dict(zip(jobs, pool.map(_variant, list(jobs.values()), chunksize=1)))


def inflation(D, names=CTRL):
    """Variance inflation factor of each predictor among names."""
    return {c: float(D[c].var() / residualise(D, c, [n for n in names if n != c]).var(ddof=1)) for c in names}


def group_maps(R, mask''',1)
open(p,'w').write(s)
E
python3 $TMPDIR/alice_add.py
cat > $TMPDIR/build.py <<'E'
import nbformat,json
from nbformat.v4 import new_code_cell as C,new_markdown_cell as MD
nb=nbformat.read('/tmp/claude-1001/nb_old.ipynb',4); c=nb.cells
def r(i,a,b,n=1):
    assert c[i].source.count(a)==n,(i,c[i].source.count(a),a); c[i].source=c[i].source.replace(a,b)
new={}   # index -> cells to insert after it
def after(i,*x): new.setdefault(i,[]).extend(x)
def tag(cell,*t): cell.metadata['tags']=list(t); return cell

r(1,'os.environ["OPENBLAS_NUM_THREADS"] = "1"','os.environ["OPENBLAS_NUM_THREADS"] = "1"\nos.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"')
after(6,tag(C('''import json
import multiprocessing as mp
flips = {"as deposited": (), "front-back reversed": (1,), "left-right reversed": (0,), "both reversed": (0, 1)}
two = {k: flips[k] for k in ("as deposited", "front-back reversed")}
full = ["38", "23", "30", "36", "37", "39", "41"]
with mp.get_context("fork").Pool(4) as pool:
    fits = dict(pool.map(A.flip_fit, [(F, s, flips if s in full else two) for s in subs], chunksize=1))
fits = pd.DataFrame(fits).T
print("Mutual information of the raw EPI with the participant's own T1, after a rigid fit:")
print(fits.to_string(na_rep=""))
print("\\nReversing front and back fits better in:", list(fits.index[fits["front-back reversed"] > fits["as deposited"]]), "of", len(fits), "participants")
h = A.image(F, A.raw_name(F, "38"))[0]
print("sub-38, axes by its header:", "".join(nib.aff2axcodes(h.get_best_affine())) if "nib" in globals() else h.get_best_affine().round(1).tolist())
q = 'query { snapshot(datasetId: "ds002322", tag: "%s") { files(recursive: true) { filename id } } }'
for version in ("1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.0.4"):
    got = json.loads(A.fetch("https://openneuro.org/crn/graphql", json.dumps({"query": q % version}).encode(),
                             {"content-type": "application/json"}))["data"]["snapshot"]["files"]
    print("snapshot", version, [x["id"] for x in got if x["filename"] == A.raw_name(F, "38")])'''),'finding-sub38-reversed'))
c13=c[13]
r(13,'''R = A.extract(have, F=F,''','''jobs = [(s, False) for s in have] + [(s, True) for s in ("38", "36", "37")]      # True: preprocessed here
got = A.extract(jobs, F=F,''')
r(13,'''print(pd.DataFrame([dict(''','''R, (R38, *own) = got[:len(have)], got[len(have):]
print(pd.DataFrame([dict(''')
r(13,'''      max_shift_mm=''','''      starts_at_scan=max(r["offset"], key=r["offset"].get), r_with_raw=max(r["offset"].values()), max_shift_mm=''')
r(13,'''sum(v > 1 for v in shift), "of", len(shift), "participants")''','''sum(v > 1 for v in shift), "of", len(shift), "participants")
step = [np.abs(np.diff(r["move"][:, :3], axis=0)).max() for r in R]
mean_ = [np.abs(r["move"][:, :3] - r["move"][:, :3].mean(0)).max() for r in R]
print("More than 1 mm from one volume to the next:", sum(v > 1 for v in step), "; from the mean position:", sum(v > 1 for v in mean_))''')
after(13,tag(C('''import scipy.io as sio
rows = []
for s in subs:
    n = f"derivatives/sub-{s}/sub-{s}_preprocess.mat"
    if n in F:
        m = sio.loadmat(io.BytesIO(A.fetch(F[n]["url"])), struct_as_record=False, squeeze_me=True)["matlabbatch"]
        g = m[0].spm.spatial.realign.estwrite
        name = lambda x: str(x).split("/")[-1]
        rows.append(dict(sub=s, scans=len(g.data), first=name(g.data[0]), last=name(g.data[-1]), realigned_to="mean" if g.eoptions.rtm else "first",
                         smoothing_mm=tuple(int(q) for q in m[4].spm.spatial.smooth.fwhm)))
print("Scans the authors' batch files list, and two of their settings:")
print(pd.DataFrame(rows).to_string(index=False))

print("\\nPreprocessed here against the deposited image, for two participants who have both:")
for q in own:
    d = next(r for r in R if r["sub"] == q["sub"])
    x, y = (k["check"] - k["check"].mean(0) for k in (q, d))
    t = (x * y).sum(0) / np.sqrt((x ** 2).sum(0) * (y ** 2).sum(0) + 1e-9)
    print(f"  sub-{q['sub']}: mean image r {np.corrcoef(q['mean'], d['mean'])[0, 1]:.3f}; voxel time courses r, 10th, 50th and 90th percentile", np.percentile(t, [10, 50, 90]).round(2))
print(f"  sub-38, voxels of the mask with signal: {(R38['mean'] > .3 * np.median(R38['mean'])).mean():.0%}; others", [f"{(q['mean'] > .3 * np.median(q['mean'])).mean():.0%}" for q in own])'''),'sanity'))
r(20,'''    "variant: clitics added": six(A.predictors(a, power, clitics="host")),''','''    "variant: clitics added, a": six(A.predictors(a, power, clitics="host")),
    "variant: clitics added, b": six(A.orth_controls(A.predictors(a, power, clitics="host"))),''')
r(20,'''    print("reading", c, "within''','''    print("reading", c.replace("variant: ", ""), "within''')
r(20,'''table.columns[1:5]''','''[*table.columns[1:5], *[k for k in table if "clitics" in k]]''')
c[20].source+='''
print("\\nHow word frequency is built, and its r with cfg.surp (paper -0.54), (a) not orthogonal, (b) orthogonal:")
f, t = a.freq, a.off.notna()
for name, v in {"as deposited": f, "centred over words": f - f[t].mean(), "z-scored over words": (f - f[t].mean()) / f[t].std()}.items():
    q = A.predictors(a.assign(freq=v), power)
    print(f"  {name}: (a) {q['cfg.surp'].corr(q.freq):.3f}, (b) {A.orth_controls(q)['cfg.surp'].corr(A.orth_controls(q).freq):.3f}")'''
r(23,'''paper_n = dict(''','''print("Can the localizer separate Word Rate from the other non-syntactic predictors?")
for name, q in (("(a) not orthogonal", main), ("(b) orthogonal", A.orth_controls(main))):
    print(f"  {name}: r of Word Rate with frequency {q.rate.corr(q.freq):.3f}, with breaks {q.rate.corr(q.breaks):.3f}; variance inflation", {k: round(v, 1) for k, v in A.inflation(q).items()})
paper_n = dict(''')
a=c[23].source.index('    n = {str(k)'); b=c[23].source.index('print(f"Participants with a region')
c[23].source=c[23].source[:a]+'''    n = lambda loc=None, **kw: len(A.select(R, roi, dict(m, loc=loc) if loc else m, **kw))
    ok = lambda k, ref: abs(k - ref) <= .1 * ref
    b, k = n(ctrl="orth"), n(ctrl="asis")
    scaled = paper_n[roi] * len(R) / 26
    rows.append(dict(roi=roi, paper=paper_n[roi], adopted_b=b, within=ok(b, paper_n[roi]), reading_a=k, within_a=ok(k, paper_n[roi]),
        paper_scaled=round(scaled, 1), within_scaled=ok(b, scaled), within_scaled_a=ok(k, scaled),
        word_rate_alone=n("alone"), sound_raw_b=n(sound="raw", ctrl="orth"), sound_raw_a=n(sound="raw", ctrl="asis"),
        mid_b=n("orth_mid"), mid_a=n("mid"), clitics_b=n("orth_host"), clitics_a=n("host")))
'''+c[23].source[b:]
r(23,'(peaks.loc[:, "loc"] == "full")','(peaks.loc[:, "loc"] == "orth")')
r(23,'''of {len(R)}:")''','''of {len(R)} (paper_scaled: the paper's count times 23/26):")''')
s=c[26].source
s=s.replace('''D = sets["conv", "asis"]
M = A.variant(R, D)                                          # reading (a) of the control predictors
Mb = A.variant(R, sets["conv", "orth"], "orth")              # reading (b), in the localizer and the models''','''D = sets["conv", "orth"]
M = A.variant(R, D, "orth")                                  # reading (b) of the control predictors, adopted
Ma = A.variant(R, sets["conv", "asis"])                      # reading (a), in the localizer and the models''')
s=s.replace('A.select(R, "LATL", A.main_key("LATL"))','A.select(R, "LATL", A.main_key("LATL"), ctrl="orth")')
a=s.index('same = A.variant'); b=s.index('READ = {')
s=s[:a]+'''same = A.variant(R, D)                                       # regions of (a), models of (b)
print("Same regions, controls orthogonal or not: largest change in a nested p", max(float((same[r_].p - Ma[r_].p).abs().max()) for r_ in A.ROIS),
      "; in a single-predictor coefficient", max(float((same[r_].b1 - Ma[r_].b1).abs().max()) for r_ in A.ROIS))
jobs = {}
for ctrl in ("orth", "asis"):
    o, loc, q = ctrl == "orth", "orth" if ctrl == "orth" else "full", sets["conv", ctrl]
    pre = "orth_" if o else ""
    host = A.prediction_sets(R, a, power, orth=o, clitics="host")
    jobs |= {("mid-volume sampling", ctrl): dict(R=R, D=A.prediction_sets(R, a, power, orth=o, shift=1.0), loc=pre + "mid"),
             ("sound as RMS, same regions", ctrl): dict(R=R, D=A.prediction_sets(R, a, rms, orth=o), loc=loc),
             ("clitics added, regions refitted", ctrl): dict(R=R, D=host, loc=pre + "host"),
             ("clitics added, same regions", ctrl): dict(R=R, D=host, loc=loc),
             ("without sub-53", ctrl): dict(R=R, D=q, loc=loc, drop=("53",)),
             ("with sub-38, preprocessed here", ctrl): dict(R=R + [R38], D=A.prediction_sets(R + [R38], a, power, orth=o), loc=loc),
             ("AR(1) residuals", ctrl): dict(R=R, D=q, loc=loc, ar1=True)}
V = A.variants(jobs)
print("Regions with sub-38 added, (b):", {r_: int(V["with sub-38, preprocessed here", "orth"][r_].n.iloc[0]) for r_ in A.ROIS})

'''+s[b:]
s=s.replace('''READ = {"asis": "Reading (a), frequency and breaks not orthogonal to Word Rate (adopted)", "orth": "Reading (b), both orthogonal to Word Rate"}''','''READ = {"orth": "Reading (b), frequency and breaks orthogonal to Word Rate (adopted)", "asis": "Reading (a), neither orthogonal"}''')
assert s.count('(("asis", M), ("orth", Mb))')==2
s=s.replace('(("asis", M), ("orth", Mb))','(("orth", M), ("asis", Ma))')
a=s.index('    print("Variants, orders'); s=s[:a]+'''    print("Variants, orders (a), (b), under reading (b) of the controls | under reading (a):")
    for k in dict.fromkeys(k for k, _ in V):
        print(f"  {k}: " + " | ".join(f"{A.judge(V[k, q])[c]}, {A.judge(V[k, q], 'p_step', 'b_step')[c]}" for q in ("orth", "asis")))
'''
c[26].source=s
r(27,'A.main_key(roi))','A.main_key(roi), ctrl="orth")')
r(43,'(("asis", M), ("orth", Mb))','(("orth", M), ("asis", Ma))')
s=c[76].source
a=s.index('main, orth, mid ='); b=s.index('W = {}')
s=s[:a]+'''main, asis, mid = "adopted: controls orthogonal, sound convolved, 2 mm", "controls not orthogonal, sound convolved, 2 mm", "variant: mid-volume sampling, 2 mm"
main3, no53 = "controls orthogonal, sound convolved, 3 mm", "variant: without sub-53, 2 mm"
mid_a, with38 = "variant: mid-volume sampling, controls not orthogonal, 2 mm", "variant: with sub-38, preprocessed here, 2 mm"
R24 = R + [R38]
readings = [(main, "orth", 2, R), ("controls orthogonal, sound not convolved, 2 mm", "orth_nosconv", 2, R),
            (main3, "orth", 3, R), ("controls orthogonal, sound not convolved, 3 mm", "orth_nosconv", 3, R),
            (asis, "full", 2, R), ("controls not orthogonal, sound not convolved, 2 mm", "nosconv", 2, R),
            ("controls not orthogonal, sound convolved, 3 mm", "full", 3, R),
            ("controls not orthogonal, sound not convolved, 3 mm", "nosconv", 3, R),
            (mid, "orth_mid", 2, R), (mid_a, "mid", 2, R),
            (no53, "orth", 2, [r for r in R if r["sub"] != "53"]),
            ("variant: without sub-53, controls not orthogonal, 2 mm", "full", 2, [r for r in R if r["sub"] != "53"]),
            (with38, "orth", 2, R24), ("variant: with sub-38, controls not orthogonal, 2 mm", "full", 2, R24)]
'''+s[b:]
s=s.replace('for title, loc, v, drop in readings:','for title, loc, v, who in readings:').replace('A.group_maps(R, mask, loc, n, v, drop)','A.group_maps(who, mask, loc, n, v)')
c[76].source=s
s=c[77].source; a=s.index('show_ = ['); b=s.index('fig, ax =')
c[77].source=s[:a]+'''show_ = [("Word Rate, reading (b),\\ncontrols orthogonal", main, "rate"), ("Word Rate, reading (a)", asis, "rate"),
         ("Word Rate, reading (a),\\nvariant, mid-volume", mid_a, "rate"), ("2gram.p, reading (b)", main, "2gram.p")]
'''+s[b:]
c[79].source='''print("Reading (b) of point (4), frequency and breaks orthogonal to Word Rate (adopted):")
clusters("rate")
print("Reading (a), neither orthogonal:")
clusters("rate", title=asis)
print("Variant, reading (a) sampled at mid-volume:")
clusters("rate", signs=(1,), title=mid_a)
by_reading("fig5-word-rate-localizer")'''
r(85,'(main, main3, no53)','(main, main3, no53, with38)')
c[91].source+='''
print("\\nHow the labelling rule matters. Voxels of each positive cluster in the two gyri at the right central sulcus:")
print("  by the most probable label (the rule used):", [dict(k=q["k"], precentral=q["R_precentral"], postcentral=q["R_postcentral"]) for q in
      A.cluster_table(g0["cfg.surp"], LM[2], .01, 50, 1, [("Right", "precentral"), ("Right", "postcentral")])])
gyri = {"precentral": A.parts(lab, "Right", "Precentral"), "postcentral": A.parts(lab, "Right", "Postcentral")}
print("  by a probability above 0, 25 or 50%, with the cluster's extent in x, y, z (mm):")
reach = pd.DataFrame(A.label_reach(g0["cfg.surp"], P, lab, .01, 50, gyri))
print(reach.to_string(index=False))
ant = {"left anterior temporal": A.parts(lab, "Left", "Superior_Temporal", "Middle_Temporal", "Inferior_Temporal", "Temporal_Pole")}
heschl = P[..., A.parts(lab, "Left", "Heschl")[0]].astype(float)
front = XYZ[..., 1] > (heschl * XYZ[..., 1]).sum() / heschl.sum()
q = pd.DataFrame(A.label_reach(g0["cfg.surp"], P * front[..., None], lab, .01, 50, ant))
print("  left temporal lobe in front of Heschl's gyrus, same clusters:")
print(q[[k for k in q if k.startswith("left") or k == "k"]].to_string(index=False))
for u in (0, 25, 50):
    b = bool(((reach[f"precentral >{u}%"] > 0) & (reach[f"postcentral >{u}%"] > 0) & (reach.p_fwe > .05)).any())
    print(f"  outcome with a probability above {u}% as the rule:", ["not_reproduced", "partially_reproduced", "reproduced"][b + bool((q[f"left anterior temporal >{u}%"] > 0).any())])'''
s=c[100].source
s=s.replace('first, second = {**A.judge(M), **W[main][1]}, {**A.judge(Mb), **W[orth][1]}','first, second = {**A.judge(M), **W[main][1]}, {**A.judge(Ma), **W[asis][1]}').replace('(a) {first[c]:22s} (b) {second[c]:22s}','adopted (b) {first[c]:22s} (a) {second[c]:22s}')
s=s.replace('all else at its first reading (order (a)).','all else at its first reading (order (a)).')
c[100].source=s
exec(open('/tmp/claude-1001/text.py').read()) if __import__('os').path.exists('/tmp/claude-1001/text.py') else None
out=[]
for i,x in enumerate(c):
    out.append(x); out+=new.get(i,[])
nb.cells=out
for x in nb.cells:
    if x.cell_type=='code': x.outputs=[]; x.execution_count=None
nbformat.write(nb,'entries/brennan-2016/reproduce_brennan_2016.ipynb')
E
python3 $TMPDIR/build.py && git diff --stat
```

```
Thu Dec 31 06:41:39 UTC 2026
+antspyx==0.5.3 \
+pyyaml==6.0.5 \
+webcolors==26.12.1 \
38 {-2: 0.03, -1: 0.27, 0: 0.63, 1: 0.31, 2: -0.37} 70 10 396 3472
37 {-2: -0.34, -1: 0.2, 0: 0.79, 1: 0.03, 2: -0.31} 54 10 396 3163
36 {-2: 0.08, -1: 0.14, 0: 0.78, 1: 0.08, 2: -0.2} 67 10 396 3158
18 {-2: -0.23, -1: 0.31, 0: 0.75, 1: 0.19, 2: -0.37} 41 10 396 3201
22 {-2: -0.28, -1: 0.25, 0: 0.71, 1: 0.05, 2: -0.27} 38 10 396 3164
23 {-2: -0.04, -1: 0.14, 0: 0.74, 1: 0.06, 2: -0.36} 43 10 396 3222
24 {-2: -0.22, -1: 0.21, 0: 0.75, 1: 0.03, 2: -0.17} 38 10 396 3072
26 {-2: -0.05, -1: 0.04, 0: 0.93, 1: 0.12, 2: -0.13} 41 10 396 3528
28 {-2: -0.18, -1: -0.01, 0: 0.87, 1: -0.14, 2: -0.15} 38 10 396 3332
30 {-2: -0.45, -1: 0.1, 0: 0.75, 1: -0.08, 2: -0.33} 37 10 396 3231
31 {-2: -0.13, -1: 0.3, 0: 0.67, 1: 0.08, 2: -0.25} 39 10 396 3357
35 {-2: -0.04, -1: -0.07, 0: 0.84, 1: -0.18, 2: -0.06} 38 10 396 3220
36 {-2: 0.08, -1: 0.14, 0: 0.78, 1: 0.07, 2: -0.2} 38 10 396 3165
37 {-2: -0.34, -1: 0.19, 0: 0.79, 1: 0.02, 2: -0.3} 40 10 396 3187
39 {-2: -0.18, -1: 0.15, 0: 0.52, 1: -0.04, 2: -0.15} 37 10 396 2994
41 {-2: -0.04, -1: 0.11, 0: 0.66, 1: -0.17, 2: -0.18} 35 10 396 3103
[... 12 more lines not kept]
```

```
entries/brennan-2016/alice.py                     | 150 +++++++++++++--
 entries/brennan-2016/reproduce_brennan_2016.ipynb | 225 ++++++++++++++++------
 entries/brennan-2016/requirements.in              |   1 +
 entries/brennan-2016/requirements.lock.txt        | 117 ++++++++++-
 4 files changed, 417 insertions(+), 76 deletions(-)
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "^antspyx" -A4 entries/brennan-2016/requirements.lock.txt | cut -c1-90; uv pip install -q --python $TMPDIR/v/bin/python --only-binary antspyx -r entries/brennan-2016/requirements.lock.txt 2>&1 | tail -4; $TMPDIR/v/bin/python -c "import ants;print(ants.__version__)"
cat > $TMPDIR/dev.py <<'E'
import json,pickle,sys,time,os,matplotlib; matplotlib.use('Agg'); os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/brennan-2016')
nb=json.load(open('entries/brennan-2016/reproduce_brennan_2016.ipynb')); g={'__name__':'__main__'}
skip=set((sys.argv[1] if len(sys.argv)>1 else '').split(','))
import alice as A
R_=pickle.load(open('/tmp/claude-1001/R.pkl','rb')); order=R_[3:]+R_[:1]+[R_[2],R_[1]]
A.extract=lambda jobs,**k: order
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source']); tg=c['metadata'].get('tags','')
    if any(x and x in str(tg) for x in skip): continue
    t=time.time(); print(f'\n######## {i} {tg}',flush=True)
    exec(compile(s,f'cell{i}','exec'),g); print(f'-- {time.time()-t:.1f}s',flush=True)
E
timeout 900 $TMPDIR/v/bin/python $TMPDIR/dev.py finding-sub53,finding-volumes > $TMPDIR/dev.log 2>&1; tail -5 $TMPDIR/dev.log; grep -E "^-- |^####" $TMPDIR/dev.log | paste - - | awk '{print}' | sort -t'-' -k4 | head -70; date -u
```

```
Thu Dec 31 06:48:00 UTC 2026
3:antspyx==0.5.3 \
4-    --hash=sha256:123cc8cfde7e364feed3125e15947eb14a89171476230521433b41283a1876d1 \
5-    --hash=sha256:1a395b525456b49df34e2aad69a1c4e4444e5ab6ca81b7ea7bfb958b9f872372 \
6-    --hash=sha256:2a37b3ec92c06e8593a35e3fd1679742349013860b47c3e83ebccce20ce1a463 \
7-    --hash=sha256:32ea933af5b7cdf8f320e62ade0e3ef6f455208fbcb43396c3124d4c2200f48c \
error: No solution found when resolving dependencies
  cause: Because antspyx==0.5.3 has no usable wheels and you require antspyx==0.5.3, we can conclude that your requirements are unsatisfiable.

hint: Wheels are required for `antspyx` because building from source is disabled for `antspyx` (i.e., with `--no-build-package antspyx`)
0.6.3
  File "/tmp/claude-1001/dev.py", line 13, in <module>
    exec(compile(s,f'cell{i}','exec'),g); print(f'-- {time.time()-t:.1f}s',flush=True)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell15", line 6, in <module>
NameError: name 'io' is not defined. Did you mean: 'sio'? Or did you forget to import 'io'?
######## 1 	-- 0.5s
######## 14 ['sanity']	-- 4.9s
######## 15 ['sanity']	
######## 12 ['finding-annotations', 'sanity']	-- 0.0s
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; sed -n '/finding-sub38/,/^-- /p' $TMPDIR/dev.log
sed -i 's/^antspyx$/antspyx==0.6.3/' entries/brennan-2016/requirements.in; git show HEAD:entries/brennan-2016/requirements.lock.txt > entries/brennan-2016/requirements.lock.txt; python tools/entry.py lock entries/brennan-2016 2>&1 | tail -8; git diff entries/brennan-2016/requirements.lock.txt | grep '^[-+][a-z]'
uv pip install --python $TMPDIR/v/bin/python --only-binary :all: -r entries/brennan-2016/requirements.lock.txt 2>&1 | tail -4
sed -i "s/g={'__name__':'__main__'}/g={'__name__':'__main__'}; import io,gzip,zlib,json as _j,nibabel; g.update(io=io,gzip=gzip,json=_j,nib=nibabel)/" $TMPDIR/dev.py
timeout 900 $TMPDIR/v/bin/python $TMPDIR/dev.py finding-sub53,finding-volumes,finding-sub38 > $TMPDIR/dev.log 2>&1; tail -5 $TMPDIR/dev.log; grep -E "^-- |^####" $TMPDIR/dev.log | paste - - | sort -t'-' -k4 -n | awk '{gsub("--","");if($NF+0>5)print}'; date -u
```

```
Thu Dec 31 06:50:04 UTC 2026
######## 7 ['finding-sub38-reversed']
Mutual information of the raw EPI with the participant's own T1, after a rigid fit:
    as deposited  front-back reversed  left-right reversed  both reversed
18         0.184                0.054                                    
22         0.180                0.058                                    
23         0.187                0.049                0.162          0.046
24         0.146                0.058                                    
26         0.180                0.101                                    
28         0.164                0.053                                    
30         0.199                0.036                0.183          0.046
31         0.219                0.034                                    
35         0.185                0.047                                    
36         0.203                0.075                0.158          0.081
37         0.225                0.046                0.189          0.044
38         0.032                0.211                0.040          0.181
39         0.192                0.066                0.173          0.053
41         0.217                0.061                0.162          0.057
42         0.223                0.047                                    
43         0.241                0.042                                    
[... 38 more lines not kept]
```

**Agent**

That ran through. Now I'll read the results, starting with the region tests and the predictors.

**Agent calls Bash**

```bash
sed -n '/^######## 14/,/^######## 30/p' $TMPDIR/dev.log | cut -c1-420
```

```
<persisted-output>
Output too large (90.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9fb2a6ef-d388-4e73-acdb-415376542e16/tool-results/b2obnq9o1.txt

Preview (first 2KB):
######## 14 ['sanity']
sub               raw  first_volume  onset  mean_signal  ar1  voxels_without_data  starts_at_scan  r_with_raw  max_shift_mm  max_rotation_deg
 18 (72, 72, 44, 374)            10 0.6570         3201 0.22                    0               0        0.75          1.08              0.54
 22 (72, 72, 44, 374)            10 0.4270         3164 0.33                    0               0        0.71          1.06              0.27
 23 (72, 72, 44, 374)            10 0.2820         3222 0.30                    0               0        0.74          1.01              1.17
 24 (72, 72, 44, 374)            10 0.8020         3072 0.44                    0               0        0.75          0.84              0.75
 26 (72, 72, 44, 374)            10 0.8370         3528 0.52                    0               0        0.93          1.32              0.61
 28 (72, 72, 44, 374)            10 0.6650         3332 0.49                    0               0        0.87          2.55              1.50
 30 (72, 72, 44, 374)            10 0.2910         3231 0.25                    0               0        0.75          0.52              1.44
 31 (72, 72, 44, 374)            10 0.2550         3357 0.21                    0               0        0.67          1.31              0.22
 35 (72, 72, 44, 374)            10 0.8020         3220 0.30                    0               0        0.84          0.50              0.19
 36 (72, 72, 44, 374)            10 0.3480         3165 0.27                    0               0        0.78          1.21              0.39
 37 (72, 72, 44, 374)            10 0.6610         3187 0.32                    0               0        0.79          0.47              0.53
 39 (64, 64, 33, 390)            10 0.0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^######## 32/,/^######## 60/p' $TMPDIR/dev.log | cut -c1-330
```

```
######## 32 ['claim:fig4-cfg-surprisal-all-rois']
Reading (b), frequency and breaks orthogonal to Word Rate (adopted); the first reading of every other point, 95% Wald interval
  LATL (n = 21)
    cfg.surp  b +0.903 [+0.536, +1.271] *   significant in  79% of readings, positive in 100%
  RATL (n = 17)
    cfg.surp  b -0.008 [-0.412, +0.397]     significant in   2% of readings, positive in  41%
  LIFG (n = 12)
    cfg.surp  b +0.318 [-0.231, +0.867]     significant in  25% of readings, positive in  83%
  LPTL (n = 19)
    cfg.surp  b +0.862 [+0.413, +1.311] *   significant in  84% of readings, positive in 100%
  LIPL (n = 19)
    cfg.surp  b -0.323 [-0.764, +0.119]     significant in  38% of readings, positive in  84%
  LPreM (n = 20)
    cfg.surp  b +0.159 [-0.173, +0.490]     significant in  41% of readings, positive in  62%
Reading (a), neither orthogonal; the first reading of every other point, 95% Wald interval
  LATL (n = 21)
    cfg.surp  b +0.476 [+0.109, +0.842] *   significant in  65% of readings, positive in  98%
  RATL (n = 21)
    cfg.surp  b -0.469 [-0.908, -0.030] *   significant in  48% of readings, positive in  23%
  LIFG (n = 16)
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^######## 60/,/^######## 81/p' $TMPDIR/dev.log | cut -c1-330
```

```
######## 60 ['claim:table1-lifg-no-hierarchical']
Reading (b), frequency and breaks orthogonal to Word Rate (adopted); the first reading of every other point
  LIFG (n = 12)
    cfg.surp  (a) chi2   0.74 p 0.39074 b +0.274     (b) chi2   1.29 p 0.25583 b +0.318     significant in   0% /   6% of readings
    cfg.bu    (a) chi2   6.03 p 0.01408 b -0.617     (b) chi2   5.39 p 0.02025 b -0.575     significant in  19% /   8% of readings
    cfg.td    (a) chi2  13.26 p 0.00027 b +0.985 *   (b) chi2   4.16 p 0.04145 b +0.498     significant in 100% /  14% of readings
    mg.bu     (a) chi2   2.93 p 0.08670 b +0.453     (b) chi2   2.60 p 0.10686 b +0.382     significant in   3% /   2% of readings
    mg.td     (a) chi2   0.32 p 0.57447 b +0.337     (b) chi2   5.34 p 0.02080 b +0.549     significant in   0% /   2% of readings
Reading (a), neither orthogonal; the first reading of every other point
  LIFG (n = 16)
    cfg.surp  (a) chi2   3.84 p 0.05014 b -0.418     (b) chi2   0.43 p 0.51313 b -0.122     significant in   3% /   0% of readings
    cfg.bu    (a) chi2  17.18 p 0.00003 b -0.694 *   (b) chi2  16.38 p 0.00005 b -0.666 *   significant in  59% /  38% of readings
    cfg.td    (a) chi2  13.66 p 0.00022 b +0.665 *   (b) chi2  10.30 p 0.00133 b +0.566 *   significant in  69% /  14% of readings
    mg.bu     (a) chi2   0.39 p 0.53296 b -0.110     (b) chi2   0.00 p 0.98014 b -0.004     significant in   3% /   2% of readings
    mg.td     (a) chi2   5.28 p 0.02162 b +0.920     (b) chi2   1.28 p 0.25838 b +0.192     significant in   8% /   6% of readings

Outcome, comparison orders (a), (b):
  Reading (b), frequency and breaks orthogonal to Word Rate (adopted): not_reproduced, reproduced
    over its joint readings: {'not_reproduced': '60.2%', 'reproduced': '39.8%'}
  Reading (a), neither orthogonal: not_reproduced, not_reproduced
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^######## 81/,$p' $TMPDIR/dev.log | cut -c1-330
```

```
######## 81 ['claim:fig5-word-rate-localizer']
Reading (b) of point (4), frequency and breaks orthogonal to Word Rate (adopted):
  rate + at voxel p < 0.001, 50 voxels or more: 5 clusters
    k   936  corrected p 1.69e-14  t 5.98  at (-50, -66, -4)  mostly Left_Middle_Temporal_Gyrus_temporooccipital_part
    k   451  corrected p 1.43e-08  t 5.26  at (-54, 22, 36)  mostly Left_Middle_Frontal_Gyrus
    k   198  corrected p 0.00014  t 4.99  at (-56, -20, -14)  mostly Left_Middle_Temporal_Gyrus_posterior_division
    k   110  corrected p 0.0082  t 5.47  at (-12, -66, 60)  mostly Left_Lateral_Occipital_Cortex_superior_division
    k   100  corrected p 0.0138  t 5.31  at (-8, 46, 34)  mostly Left_Frontal_Pole
  rate - at voxel p < 0.001, 50 voxels or more: 8 clusters
    k   927  corrected p 2.13e-14  t 5.46  at (22, -68, 20)  mostly Right_Precuneous_Cortex
    k   230  corrected p 3.74e-05  t 6.49  at (0, 10, -4)  mostly Left_Frontal_Orbital_Cortex
    k   144  corrected p 0.00155  t 4.77  at (28, 6, -2)  mostly Right_Insular_Cortex
    k   112  corrected p 0.00741  t 4.39  at (10, 38, 2)  mostly Right_Cingulate_Gyrus_anterior_division
    k   104  corrected p 0.0112  t 5.25  at (58, -34, 14)  mostly Right_Supramarginal_Gyrus_posterior_division
    k    93  corrected p 0.02  t 5.04  at (-10, -48, 2)  mostly Left_Cingulate_Gyrus_posterior_division
    k    58  corrected p 0.146  t 5.56  at (-16, 42, -8)  mostly Left_Frontal_Medial_Cortex
    k    55  corrected p 0.174  t 4.38  at (6, 32, 18)  mostly Right_Cingulate_Gyrus_anterior_division
Reading (a), neither orthogonal:
  rate + at voxel p < 0.001, 50 voxels or more: 2 clusters
    k    63  corrected p 0.108  t 5.73  at (-58, -12, -8)  mostly Left_Middle_Temporal_Gyrus_posterior_division
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^######## 14/,/^######## 30/p' $TMPDIR/dev.log > $TMPDIR/p.log; sed -n '26,75p' $TMPDIR/p.log | cut -c1-700
```

```
More than 1 mm from the first volume, by this estimate: 14 of 23 participants
More than 1 mm from one volume to the next: 0 ; from the mean position: 8

Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 8 s so far
-- 4.6s

######## 15 ['sanity']
Scans the authors' batch files list, and two of their settings:
sub  scans                                      first                                       last realigned_to smoothing_mm
 18    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 22    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 23    372              epiRTwm2_scan_0005__003.nii,1            epiRTwm2_scan_0005__003.nii,372        first    (3, 3, 3)
 24    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 26    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 28    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 30    372                          epi-s30-obl.nii,1                        epi-s30-obl.nii,372        first    (3, 3, 3)
 31    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 35    372              epiRTwm2_scan_0004__003.nii,1            epiRTwm2_scan_0004__003.nii,372        first    (3, 3, 3)
 36    372                          epi-s36-obl.nii,1                        epi-s36-obl.nii,372        first    (3, 3, 3)
 37    372                          epi-s37-obl.nii,1                        epi-s37-obl.nii,372        first    (3, 3, 3)
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '76,170p' $TMPDIR/p.log | cut -c1-520
```

```
Correlation with the mean of the other participants, by shift in volumes: {-6: -0.007, -5: -0.016, -4: -0.002, -3: 0.015, -2: 0.019, -1: 0.078, 0: 0.152, 1: 0.076, 2: 0.023, 3: 0.019, 4: 0.001, 5: -0.013, 6: -0.007}
Participants whose best shift is not 0: {'23': (2, 0.06), '24': (-2, 0.01), '26': (-5, 0.08), '30': (-1, 0.12), '41': (4, 0.07), '43': (-6, 0.08), '49': (5, 0.1), '53': (-2, 0.13)}
Largest correlation between two participants: 0.24 (a copy would give 1)
Response of the mean auditory timecourse to sound, by delay in s (x100): {-8: -1.2, -7: -1.0, -6: -0.7, -5: -1.1, -4: 0.1, -3: -0.2, -2: 0.8, -1: 0.1, 0: 1.0, 1: 0.3, 2: 3.0, 3: 4.0, 4: 3.0, 5: 0.7, 6: 0.1, 7: -0.5, 8: 0.4, 9: 0.5, 10: 0.5, 11: 0.6, 12: -0.8, 13: 0.6, 14: -0.4, 15: -0.5, 16: -0.3}
-- 2.7s

######## 19 ['claim:quiz-scores-above-chance']
score 7 or more (the paper's exclusion applied): n = 24, median 10.0, range 7 to 12
all 26 deposited: n = 26, median 10.0, range 5 to 12
P(score >= 7) by guessing = 0.0143; paper 0.014
-- 0.0s

######## 22 ['claim:predictor-correlations']
                    paper   a, a   a, b   b, a   b, b  variant: mid-volume  variant: clitics added, a  variant: clitics added, b  variant: frequency centred over words  words, no convolution
2gram.p ~ 3gram.p    0.84  0.845  0.845  0.942  0.942                0.844                      0.847                      0.847                                  0.845                  0.869
cfg.surp ~ freq     -0.54 -0.082 -0.517  0.866 -0.213               -0.082                     -0.007                     -0.031                                 -0.436                 -0.733
cfg.surp ~ 2gram.p   0.45  0.425  0.425  0.825  0.825                0.423                      0.468                      0.468                                  0.425                  0.261
cfg.surp ~ 3gram.p   0.45  0.384  0.384  0.825  0.825                0.383                      0.428                      0.428                                  0.384     
[... 76 more lines not kept]
```

**Agent**

Every number I need is now in hand. I'll write the conclusions, summary and header against these outputs before the full run, so that a single clean run is enough.

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import re
r(0,'''**Outside inputs.** The Harvard-Oxford''','''**Outside inputs.** SPM8's T1 template (`spm/spm8`, commit 29d67c0), for one variant. The Harvard-Oxford''')
s=c[0].source; a=s.index('**Choices.**'); b=s.index('| Claim | Status |')
c[0].source=s[:a]+'''**Choices.** The paper leaves many details open. The main reading takes, for each detail a criterion
lists, the first reading listed, with one exception given below. Predictors are sampled at the start of each
volume, a point the claims file does not list (Figure 2E says only "sampled at 0.5 Hz"); that is the default
of SPM8, the paper's software. Every other reading was run too and is shown. No dated record shows that the
main reading was fixed before outcomes were seen, so it should not be relied on as such. No random numbers are
drawn by the analysis, so no seed is taken from a claim; ANTs, used for one variant, has a fixed seed.

**The control predictors, changed after the first verification.** Point (4) of `fig4-cfg-surprisal-all-rois`
gives two readings for word frequency and prosodic breaks: (a) not orthogonal to Word Rate, and (b) both
orthogonal. The first version of this notebook adopted (a). The verifier found (b) better supported, and
(b) is adopted now. The reasons use no brain data:

- The paper reports r = -0.54 between CFG surprisal and word frequency. Reading (b) gives -0.52 and reading (a)
  -0.08. Centring frequency over words, the other treatment tried, gives -0.44 under (a), outside the 10% tolerance.
- Under (a) Word Rate and word frequency correlate at 0.987, so the localizer can hardly tell them apart.

Against (b), the criterion notes that the paper's wording favours (a): it describes the step for "all syntactic
predictors" and is silent on the other two. The change was made when the outcomes under both readings were known. It
moves four claims towards the paper and three away from it. Both readings are shown for every claim, and an
outcome that differs between them is marked as resting on this assumption.

'''+s[b:]
c[6].source='''sub-38 has the batch file of its preprocessing but no image, and sub-46 and sub-52 have neither. The
main analysis therefore uses 23 participants. No movement parameters are deposited. They are estimated here
from the raw images.

sub-38 scored 10 on the quiz and has a raw image, a T1 and an onset, so it can be preprocessed here. It is
added as a variant and not to the main analysis, because the software differs from the authors'. Its raw image
has a problem of its own, shown next.'''
after(6,MD('''The raw functional image of sub-38 is stored with front and back reversed against its header. It fits the
participant's own T1 only when that axis is turned round, and it is the only one of 26 where this is so. Turning
round left and right as well fits less well, and in the six other participants tested a left-right reversal
also lowers the fit. So the stored image is, as far as this test shows, a mirror image, and only the
front-back axis is wrong. All five snapshots hold the same file. It is turned round before it is used here.'''))
new[6][0].source=new[6][0].source.replace('import multiprocessing as mp\n','import multiprocessing as mp\nimport nibabel as nib\n').replace('''print("sub-38, axes by its header:", "".join(nib.aff2axcodes(h.get_best_affine())) if "nib" in globals() else h.get_best_affine().round(1).tolist())''','''print("sub-38, the directions its header gives the three axes:", nib.aff2axcodes(h.get_best_affine()), "(left, posterior, superior)")''')
r(12,'a variant adds them to that word.','variants add them to that word.')
after(13,MD('''Every preprocessed series starts at the first scan of its raw series: the volume to volume changes agree best at
no offset in all 23, and the authors' batch files list scans 1 to 372. The batch file of sub-38 differs from the
others. It lists 374 scans, realigns to the mean and smooths by 6 mm where the paper and the other files have 3 mm.

The steps used here for sub-38 were tried on two participants who also have the authors' image. The mean images
correlate at 0.93 and 0.98 and the voxel time courses at a median of 0.79 and 0.91, so the
substitute is close but not the same.'''))
s=c[15].source
s=s.replace('''The participants share one clock:''','''The participants share one clock:''').replace('''the variant that samples predictors at mid-volume bears on it.''','''the variant that samples predictors at mid-volume bears on it. The clock of each participant
rests on the scan lists and the offset check above, not on this test, which is weak for one participant.''')
s=s.replace('''so the paper must have measured
movement in another way.''','''so the paper may have measured
movement in another way. From one volume to the next no participant moves more than 1 mm, and from their
mean position eight do.''')
c[15].source=s
r(25,'the localizer and the models together).','the localizer and the models together). A share of readings is a\ncount, not a weight of evidence: many readings are near copies of each other, and settings of other regions multiply\nthem.')
r(25,'''(b) with the last that improved the fit.''','''(b) with the last that improved the fit.

The criterion models no serial correlation in the residuals, as the paper mentions none. Variants with a first-order
model of it are shown for each claim. They matter: ignoring it makes p-values too small. Clitics are left out,
which fits the paper's correlations better than adding them (five of six values against four); both are shown.''')
r(75,'''the one the authors used; 3 mm is still shown.''','''the one the authors used; 3 mm is still shown. The two readings of the control predictors give the
same model, so the effects of the syntactic predictors and of frequency are the same up to rounding. Only
the Word Rate effect changes.''')

L={'R':'Reproduced','P':'Partially reproduced','N':'Not reproduced'}
RES={}
def res(i,cid,o,text,fragile=''):
    assert c[i].source.startswith('**Result:'),i
    RES[cid]=(o,' '.join(text.split())); c[i].source=f"**Result: {L[o]}{fragile}.** "+' '.join(text.split())
AS=', resting on an assumption'
res(21,'predictor-correlations','P','''No combination of readings gives all six values. In the adopted reading, with the syntactic predictors and word frequency orthogonal to Word Rate, five of six are within 10% of the paper: 0.845 against 0.84, -0.517 against -0.54, 0.425 against 0.45, 0.420 against 0.43 and 0.904 against 0.90. cfg.surp with 3gram.p is 0.384 against about 0.45. With word frequency not orthogonal, four of six agree, as cfg.surp with word frequency is then -0.082. The value -0.517 helped to choose the adopted reading, so it is not independent support for it here. Before the syntactic predictors are orthogonalised one of six agrees. If frequency is centred over words and not orthogonal, its correlation is -0.436. With clitics added to the word before, four of six agree under either reading.''')
res(24,'table1-roi-timecourse-counts','P','''In the adopted reading, with frequency and breaks orthogonal to Word Rate, LATL (21 against 23) is within 10%, and RATL (17 against 22), LIFG (12 against 21), LPTL (19 against 24), LIPL (19 against 24) and LPreM (20 against 24) are below. With neither orthogonal, reading (a), the counts are 21, 21, 16, 16, 15 and 11, and LATL and RATL are within 10%. With Word Rate alone they are 22, 22, 12, 21, 20 and 16, and two are. No set of rules gives more than two of six under any covariates, and some give none. The paper had 26 participants and there are 23 here. Against the paper's counts scaled by 23/26, LATL and LPreM are within 10% in the adopted reading, and LATL and RATL under (a). Under (a) Word Rate correlates with word frequency at 0.987 (variance inflation 43), so that localizer can hardly separate the two; under (b) the inflation is 1.3. The authors picked peaks by eye, and their coordinates (Table S1) were not available.''')
res(31,'fig4-cfg-surprisal-all-rois','P','''In the adopted reading, reading (b) of the control predictors, CFG surprisal has an interval that excludes zero, with a positive coefficient, in two of six regions, LATL (+0.903) and LPTL (+0.862). It is not significant in RATL, LIFG, LIPL or LPreM. Under reading (a) it is significant in LATL, RATL, LPTL and LPreM, but negative in RATL and LPreM. No joint reading gives all six regions, and every variant, with serial correlation modelled or not, gives some.''')
res(34,'fig4-pos-ngrams-four-rois','P','''Of the eight tests two are significant in the adopted reading, 2gram.p in LATL (+0.534) and in LPTL (+0.547), both positive. Under reading (a) two are as well, 2gram.p and 3gram.p in LPTL. No joint reading gives all eight. In LIPL, where the paper mentions no effect, both are significant and negative in the adopted reading, and so is 3gram.p in LPreM. With serial correlation modelled none of the eight is significant in the adopted reading, which would be not reproduced.''')
res(37,'fig4-cfg-node-counts-latl-lptl','P','''In the adopted reading cfg.td is significant in LPTL (+0.705) and neither count is in LATL. There are also effects where the paper finds none: cfg.td in RATL (+0.654) and LIFG (+0.498), and cfg.bu, negative, in LIFG and LIPL. Under reading (a) it is the other way round: cfg.td is significant in LATL (+0.411) and neither count is in LPTL. No joint reading reproduces the claim. With serial correlation modelled the outcome is the same in the adopted reading and not reproduced under (a).''')
res(40,'fig4-mg-node-counts-four-rois','R','''In the adopted reading at least one MG node count is significant and positive in each of the four regions: both in LATL, RATL and LPTL, and mg.td in LIFG (+0.549, interval +0.084 to +1.015). Both are also significant in LPreM, where the claim does not place them. Under reading (a) both are significant in LATL and neither is elsewhere among the four, which would be partially reproduced. The result is fragile. Only 3.1% of the joint readings under (b) give all four regions, and none under (a). LIFG rests on 12 timecourses. Without sub-53, or with serial correlation modelled, it is partially reproduced. It holds with sub-38 added, at mid-volume, and with clitics added.''',AS)
res(44,'table1-latl-markov','R','''In the adopted reading both additions pass 0.0083 in LATL, in both orders: 3gram.l (p = 0.0029 in order (a), 0.0028 in (b)) and 2gram.p (0.0006 and 0.0007). Added directly to the null model both pass too (0.0028 and 0.0008). The coefficient of 3gram.l is negative; the criterion does not ask for a sign. Under reading (a) neither passes (0.068 and 0.205 in order (a)), which would be not reproduced. The joint readings disagree: under (b) 41.0% give neither, 40.2% one and 18.8% both. With serial correlation modelled neither passes under either reading. It holds without sub-53, with sub-38 and with clitics added.''',AS)
res(47,'table1-latl-cfg','P','''In the adopted reading adding cfg.surp improves the fit in LATL (chi-square 13.29, p = 0.0003) and adding cfg.td does not (0.17, p = 0.676), in both orders. Under reading (a) it is cfg.td that passes in order (a) (11.84, p = 0.0006) and cfg.surp that does not (2.49, p = 0.115), and in order (b) neither does. So one of the two holds in order (a) either way, but not the same one. With serial correlation modelled neither passes under either reading. With clitics added the outcome is the same in the adopted reading and reproduced under (a).''')
res(50,'table1-latl-mg','N','''In the adopted reading adding mg.td does not improve the fit in LATL (chi-square 3.22, p = 0.073 in order (a); 2.94, p = 0.086 in order (b)). Its coefficient is positive. Under reading (a) it does in both orders (p = 0.0057 and 0.00008), which would be reproduced. Few joint readings give the effect, 2.9% under (b) and 4.1% under (a), nearly all in order (b) of the comparisons. The variants do not agree: with serial correlation modelled the effect passes in the adopted reading in both orders, and without sub-53 in order (b) only. With sub-38, at mid-volume and with clitics added it does not. This is the region result that bears most on the paper's main conclusion, and these data do not settle it.''',AS)
res(53,'table1-ratl-pos-bigram-cfg-surprisal','N','''In the adopted reading neither 2gram.p (p = 0.215) nor cfg.surp (0.511) passes 0.0083 in RATL in order (a), and 3gram.p (0.0014) and cfg.td (0.0001), which the paper does not find, do. Under reading (a) no predictor passes; the nearest is cfg.surp (p = 0.016), with a negative coefficient. No joint reading gives all of the claim; 24.4% give part of it under (b) and 49.2% under (a). Only one variant gives part of it, mid-volume sampling in the adopted reading.''')
res(56,'table1-lifg-markov','N','''In the adopted reading, with 12 timecourses, none of the three additions passes 0.0083 in LIFG: 2gram.l p = 0.032, 3gram.l 0.013 and 2gram.p 0.366 in order (a), and none does in order (b). Under reading (a), with 16 timecourses, 3gram.l passes in order (a) (p = 0.0043, negative) and just misses in order (b) (0.0085), which would be partially reproduced in order (a). With sub-38 added one passes in the adopted reading too, in order (a). So the outcome is close to the threshold and rests on few participants. No joint reading gives all three; 69.5% give some under (b) and 56.2% under (a).''',AS)
res(59,'table1-lifg-no-hierarchical','N','''In the adopted reading adding cfg.td improves the fit in LIFG in order (a), the paper's test (chi-square 13.26, p = 0.0003, positive). cfg.bu (p = 0.014), cfg.surp (0.391), mg.bu (0.087) and mg.td (0.574) do not. In order (b), shown as a variant, nothing passes. Under reading (a) cfg.bu (p = 0.00003, negative) and cfg.td (0.0002) both pass in order (a), and also in order (b). 39.8% of the joint readings under (b) and 29.7% under (a) find no such effect, as the paper does. So do, in the adopted reading, mid-volume sampling and the model with serial correlation.''')
res(62,'table1-lptl-markov','P','''In the adopted reading 2gram.p improves the fit in LPTL (chi-square 7.16, p = 0.0075, positive), and 2gram.l (p = 0.031) and 3gram.l (0.011) would pass without the correction but not with it. Under reading (a) 2gram.l (p = 0.0003) and 3gram.l (0.0058, negative) pass and 2gram.p just misses (0.00997). With clitics added all three pass in the adopted reading. With sub-38 added all three pass under (a), and the outcome is the same as here in the adopted reading. With serial correlation modelled none passes under either reading.''')
res(65,'table1-lptl-cfg','P','''In the adopted reading, in order (a), adding cfg.td improves the fit in LPTL (chi-square 13.20, p = 0.0003) and adding cfg.surp does not reach 0.0083 (4.93, p = 0.026). In order (b) both pass (cfg.surp p = 0.0045, cfg.td p = 0.0019), which would be reproduced. Under reading (a) neither passes in either order (p = 0.226 and 0.026 in order (a)), which would be not reproduced. With serial correlation modelled the outcome is the same in the adopted reading. With clitics added, or at mid-volume, both pass in the adopted reading in both orders.''',AS)
res(68,'table1-lptl-mg','N','''In LPTL adding mg.bu (p = 0.575) or mg.td (p = 0.972) does not improve the fit in the adopted reading, and neither does under reading (a) (0.492 and 0.750). The coefficients are positive. No joint reading and no variant gives any part of the claim.''')
res(71,'table1-lipl-lprem-cfg-surprisal-only','N','''In the adopted reading adding cfg.surp improves the fit in neither LIPL (p = 0.851) nor LPreM (p = 0.072). Other predictors do: 2gram.p (p = 0.0077) and cfg.bu (0.0005) in LIPL, both negative, and mg.bu in LPreM (0.0002). Under reading (a) cfg.surp does not either (0.215 and 0.355), and cfg.bu does in LIPL, with a negative coefficient. 74.2% of the joint readings under (b) and 78.9% under (a) give none of the claim. Every variant agrees in the adopted reading; under (a) adding clitics without refitting the regions gives part of it in order (a).''')
res(74,'table1-mg-absent-outside-left-temporal','N','''In the adopted reading adding mg.bu improves the fit in LPreM (chi-square 14.11, p = 0.0002, positive; 20 timecourses). No other of the eight tests passes; the next smallest p is 0.011 (mg.td in LPreM, negative). Under reading (a), where LPreM has only 11 timecourses, none passes (smallest p = 0.022), which would be reproduced; an absence with so few is weak evidence. 63.3% of the joint readings under (b) and 62.7% under (a) find no effect. With serial correlation modelled no effect passes under either reading. With sub-38, without sub-53, at mid-volume and with clitics added the effect stands in the adopted reading.''',AS)
res(80,'fig5-word-rate-localizer','R','''In the adopted reading, with frequency and breaks orthogonal to Word Rate, five positive clusters survive correction, of 100 to 936 voxels, in the temporal and frontal lobes among others. All are on the left, and the peak t is higher there (5.98 against 4.95), as in the paper. It holds with sound convolved or not, at 2 and 3 mm, at mid-volume, without sub-53 and with sub-38. Under reading (a) two positive clusters pass the voxel threshold, one left temporal (63 voxels) and one left frontal (56), and neither survives correction (p = 0.108 and 0.163), which would be not reproduced. There Word Rate shares nearly all its variance with word frequency (r = 0.987), so little is left to detect. Even so, sampled at mid-volume, reading (a) also gives left temporal and left frontal clusters.''',AS)
res(83,'fig5-pos-bigram-posterior-temporal','R','''Part-of-speech bigram surprisal has positive clusters in the posterior superior and middle temporal gyri on the left (747 voxels, corrected p = 4.7e-13) and on the right (232 voxels, p = 1.7e-05, and 81 voxels, p = 0.029). Every reading and variant gives the same outcome.''')
res(86,'fig5-pos-bigram-fusiform','R','''Positive clusters reach into the fusiform gyrus on the right (93 of 359 voxels, corrected p = 1.2e-07) and on the left (63 of 90 voxels, p = 0.017), in its occipital part. The left cluster is the weaker: with images at 3 mm it has 30 voxels, below the limit of 50, and without sub-53 its corrected p is 0.066, which would be partially reproduced. With sub-38 added it is stronger (113 voxels, p = 0.0044). Both readings of the control predictors give the same outcome.''')
res(89,'whole-brain-no-cfg-mg-effects','N','''At the threshold of the paper cfg.surp has one significant cluster, negative, in the right temporal lobe (148 voxels, corrected p = 0.0012), and mg.td has a positive one in LIFG (97 voxels, p = 0.0068) and a negative one in the right angular gyrus (71 voxels, p = 0.035). At 3 mm, where 50 voxels are a volume 3.4 times larger, there are none, but the authors' batch files write 2 mm. Both readings of the control predictors give the same outcome, and so do all variants.''')
res(92,'fig5-cfg-surprisal-uncorrected-trends','N','''At voxel p < 0.01 cfg.surp has two positive clusters of 50 voxels or more. The larger (218 voxels, peak at (52, -20, 58), corrected p = 0.168) lies beside the right central sulcus and may be the counterpart of the paper's cluster, which has p = 0.277. It is mostly postcentral. Whether it spans the sulcus depends on how voxels are labelled, which the criterion does not say. By the most probable label, the rule used, none of its voxels is precentral. None has a precentral probability above 25% either; 46 have one above 0. Counting those would make the claim partially reproduced. The other cluster is mostly in the right insula. No cluster of that size is in the left anterior temporal lobe under any labelling rule. With no size limit the largest there has 13 voxels, and with sound not convolved the two clusters that then count as reproduced have 17 and 41 voxels, the second far from the paper's; these are not convincing matches. Sampled at mid-volume there is a left anterior temporal one of 97 voxels.''',AS)
res(95,'whole-brain-mg-no-clusters-liberal','N','''At voxel p < 0.01 mg.td has 18 positive clusters of 50 voxels or more, the largest 461 voxels, and four have a corrected p below 0.05. Every reading and variant finds some.''')
res(98,'whole-brain-frequency-lifg','R','''Word frequency has a significant cluster in the pars triangularis of LIFG (100 voxels, corrected p = 0.0146). The effect is negative: rarer words go with a stronger signal. It is fragile. With images at 3 mm, or without sub-53, no cluster survives, which would be not reproduced. With sub-38 added there is one (98 voxels, p = 0.014). Both readings of the control predictors give the same outcome.''')
RES['quiz-scores-above-chance']=('R',None)
s=c[99].source; tb=s.index('| Claim | Outcome'); te=s.index('\n\nA failure to reproduce')
rows=[]
for ln in s[tb:te].split('\n'):
    k=ln.split('|')[1].strip()
    if k in RES: ln=f"| {k} | {L[RES[k][0]]} | {ln.split('|')[3].strip()} |"
    rows.append(ln)
TABLE='\n'.join(rows)
a=s.index('How firm the region outcomes are.'); d=s.index("Differences from the paper's method:"); e=s.index('What was found about the dataset.')
c[99].source=s[:tb]+TABLE+s[te:a]+'''How firm the region outcomes are. They depend heavily on how regions are chosen and models are set
up, which the paper leaves open and partly did by eye. Each region claim's section gives the outcome under both readings of
the control predictors, the share of 4096 joint readings with each outcome, and seven variants. The shares count
readings and are not weights of evidence. The steadiest results are that adding MG node counts does not
improve the fit in LPTL (all readings) and that CFG surprisal alone is significant in some regions but not all.

Serial correlation. The criterion models none. With a first-order model of it, in the adopted reading, eight of the fifteen
region outcomes change:

| Claim | Adopted | With serial correlation modelled |
|---|---|---|
| fig4-pos-ngrams-four-rois | Partially reproduced | Not reproduced |
| fig4-mg-node-counts-four-rois | Reproduced | Partially reproduced |
| table1-latl-markov | Reproduced | Not reproduced |
| table1-latl-cfg | Partially reproduced | Not reproduced |
| table1-latl-mg | Not reproduced | Reproduced |
| table1-lifg-no-hierarchical | Not reproduced | Reproduced |
| table1-lptl-markov | Partially reproduced | Not reproduced |
| table1-mg-absent-outside-left-temporal | Not reproduced | Reproduced |

What the first verification changed. The adopted reading of the control predictors is now (b), word frequency and
breaks orthogonal to Word Rate, where it was (a). The header gives the reasons. With every other point at its first
reading, seven outcomes differ between the two:

| Claim | Adopted, reading (b) | Reading (a), adopted before |
|---|---|---|
| fig4-mg-node-counts-four-rois | Reproduced | Partially reproduced |
| table1-latl-markov | Reproduced | Not reproduced |
| table1-latl-mg | Not reproduced | Reproduced |
| table1-lifg-markov | Not reproduced | Partially reproduced |
| table1-lptl-cfg | Partially reproduced | Not reproduced |
| table1-mg-absent-outside-left-temporal | Not reproduced | Reproduced |
| fig5-word-rate-localizer | Reproduced | Not reproduced |

'''+s[d:e].replace('''and one
  (sub-38) has no preprocessed image.''','''and one
  (sub-38) has no preprocessed image; a variant adds it, preprocessed here with an affine fit to SPM8's template.''').replace('''  were not available.
''','''  were not available. The paper's preference for anterior peaks "non-contiguous with posterior temporal activity"
  is not implemented.
''').replace('''  sampled. Sampling at mid-volume changes the outcome of the Word Rate map to reproduced.''','''  sampled. The start is SPM8's default. Sampling at mid-volume is a variant for every region and whole brain claim.
- Voxels take their most probable cortical label in the whole brain claims, which the criteria leave open.''')+'''What was found about the dataset. The preprocessed image of sub-53 is damaged and opens without an
error. The raw functional image of sub-38 is stored with front and back reversed against its header. Preprocessed
images are missing for three participants. Two participants fall below the paper's
quiz cut, and two women the paper analysed are absent. The README says the preprocessed images are filtered
and lack the first ten volumes, and they are not and do not. Movement parameters are not deposited, and
the word annotations have no data dictionary and some irregular rows.

A point about the paper. Its correlation of -0.54 between CFG surprisal and word frequency is matched
here when frequency is made orthogonal to Word Rate (-0.52), and not when it is left as it is (-0.08) or
only centred over words (-0.44). The text describes the step for the syntactic predictors and is silent on
frequency and breaks, so the question is for the authors. Under (b) the paper's Word Rate map is reproduced, and
the MG effect in LATL is not.
'''
import json; json.dump(dict(RES=RES,TABLE=TABLE),open('/tmp/claude-1001/res.json','w'))
E
cd  python3 $TMPDIR/build.py && grep -n "ROWS\|starts, with" /dev/null; grep -n "—\|–\| rather " entries/brennan-2016/alice.py; python3 - <<'E'
import nbformat
nb=nbformat.read('entries/brennan-2016/reproduce_brennan_2016.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type=='markdown':
        for w in ('—',' rather','not orthogonal to Word Rate (adopted'): 
            if w in c.source: print(i,w)
print(nb.cells[-2].source[:200]); print(nb.cells[17].source)
E
grep -A3 "AR(1)" $TMPDIR/dev.log | grep -c AR; date -u
```

```
## Summary

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| quiz-scores-above-chance | Reproduced | no |
| table1-roi-timecourse-counts | Partially reproduced | yes |
| predictor-correlat
Every preprocessed series starts at the first scan of its raw series: the volume to volume changes agree best at
no offset in all 23, and the authors' batch files list scans 1 to 372. The batch file of sub-38 differs from the
others. It lists 374 scans, realigns to the mean and smooths by 6 mm where the paper and the other files have 3 mm.

The steps used here for sub-38 were tried on two participants who also have the authors' image. The mean images
correlate at 0.93 and 0.98 and the voxel time courses at a median of 0.79 and 0.91, so the
substitute is close but not the same.
15
Thu Dec 31 06:56:01 UTC 2026
```

**Agent calls Bash**

```bash
cd  date -u
sed -i "s/the second far from the paper's; these are not convincing matches/the second peaking well in front of the sulcus at (64, 8, 20); these are not convincing matches/; s/Centring frequency over words, the other treatment tried, gives/Centring or z-scoring frequency over words, the other treatments tried, gives/" $TMPDIR/text.py
python3 $TMPDIR/build.py
python3 - <<'E'
import json,re
d=json.load(open('/tmp/claude-1001/res.json'))
p='entries/brennan-2016/README.md'; s=open(p).read()
a=s.index('| Claim | Outcome'); b=s.index('\n\nA failure to reproduce'); s=s[:a]+d['TABLE']+s[b:]
a=s.index('The region outcomes depend heavily'); b=s.index('Checks made:')
s=s[:a]+'''The region outcomes depend heavily on details the paper leaves open. The notebook runs every reading, and
seven variants. One detail matters most: whether word frequency and prosodic breaks were made orthogonal to
Word Rate. The outcomes above take them as orthogonal, since only then does the paper's correlation of -0.54
between CFG surprisal and word frequency come out (-0.52, against -0.08). This was changed after the first
verification, when the results of both readings were known. With the other reading seven outcomes would differ,
among them the Word Rate map (not reproduced) and the Minimalist Grammar effect in LATL (reproduced). Modelling serial
correlation, which the paper does not mention, would change eight region outcomes. The notebook's summary
lists both. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brennan-2016-01.yaml`](../../attempts/brennan-2016-01.yaml).

'''+s[b:]
s=s.replace('preprocessed images against the raw ones;','preprocessed images against the raw ones, for every participant; the raw images against the T1 images;')
s=s.replace('It takes about six minutes, half of it reading images.','It takes about a quarter of an hour, half of it reading images.')
s=s.replace('23 participants can be used.','23 participants can be used, and a variant adds one more, preprocessed here.')
open(p,'w').write(s)
p='entries/brennan-2016/entry.yaml'; s=open(p).read(); s=s.replace('runtime_minutes: 6','runtime_minutes: 15'); open(p,'w').write(s)
E
sed -n 1,12p entries/brennan-2016/README.md; tail -34 entries/brennan-2016/README.md
python tools/entry.py check entries/brennan-2016 2>&1 | tail -15; date -u
```

```
Thu Dec 31 06:56:22 UTC 2026
# Brennan et al. (2016) from OpenNeuro ds002322

Tests the findings of [Brennan et al. (2016)](https://doi.org/10.1016/j.bandl.2016.04.008) on
[ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4: fMRI of people
listening to the first chapter of *Alice in Wonderland*, with the authors' word by word values of the
syntactic predictors. 23 participants can be used, and a variant adds one more, preprocessed here.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| quiz-scores-above-chance | Reproduced | no |
| table1-roi-timecourse-counts | Partially reproduced | yes |
| predictor-correlations | Partially reproduced | no |
| table1-lifg-no-hierarchical | Not reproduced | yes |
| table1-lptl-markov | Partially reproduced | yes |
| table1-lptl-cfg | Partially reproduced | yes |
| table1-lptl-mg | Not reproduced | no |
| table1-lipl-lprem-cfg-surprisal-only | Not reproduced | yes |
| table1-mg-absent-outside-left-temporal | Not reproduced | yes |
| fig5-word-rate-localizer | Reproduced | yes |
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/brennan-2016 > $TMPDIR/run.log 2>&1; tail -8 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 460,560p schemas/attempt.schema.json
cat > $TMPDIR/record.py <<'E'
import yaml,json,re,textwrap
d=yaml.safe_load(open('/tmp/claude-1001/rec_old.yaml')); J=json.load(open('/tmp/claude-1001/res.json'))['RES']
FULL={'R':'reproduced','P':'partially_reproduced','N':'not_reproduced'}
old={o['claim']:o['outcome'] for o in d['outcomes']}
d['inputs'].append(dict(what="SPM8's T1 template (templates/T1.nii), to which the authors' batch files normalise, for the variant that preprocesses sub-38 here",
  source='https://github.com/spm/spm8 at commit 29d67c03ecd49bac7daca905c734aacc15dadc78'))
Q_ROI="Question for the paper's authors. What were the region centres (Table S1), the scale of the BOLD timecourses, and the filtering of the predictors, and were word frequency and breaks orthogonal to Word Rate? The passages are Methods 2.4.2, 2.4.3 and 2.5; the notebook shows how the readings differ, and reading (b) is assumed for the last."
Q={'table1-roi-timecourse-counts':"Question for the paper's authors. Which covariates did the single participant localizer have, were frequency and breaks orthogonal to Word Rate in it, and what were the centres in Table S1?",
 'predictor-correlations':"Question for the paper's authors. Was word frequency made orthogonal to Word Rate, as r = -0.54 suggests? Methods 2.4.2 says so for 'all syntactic predictors' and is silent on word frequency.",
 'fig5-word-rate-localizer':"Question for the paper's authors. Were frequency and breaks orthogonal to Word Rate in the whole brain model, and where in the volume were predictors sampled?",
 'fig5-cfg-surprisal-uncorrected-trends':"Question for the paper's authors. What cluster size was shown at p < 0.01, and by what rule was a cluster said to span the central sulcus?"}
A_MAIN="Assumption. Word frequency and prosodic breaks are made orthogonal to Word Rate, reading (b) of point (4) of fig4-cfg-surprisal-all-rois, in the localizer and the models. The r of -0.54 between cfg.surp and word frequency in Methods 2.5 comes out under (b) (-0.52) and not under (a) (-0.08), and under (a) Word Rate and frequency correlate at 0.987. The wording of Methods 2.4.2 ('We orthogonalize all syntactic predictors against this baseline') favours (a), which is run too. The choice was changed from (a) after the first verification, when the outcomes under both were known."
for o in d['outcomes']:
    k=o['claim']; oc,t=J[k]; o['outcome']=FULL[oc]
    if t:
        o['notes']=t+(' '+(Q.get(k) or (Q_ROI if o['output'].startswith(('claim:fig4','claim:table1')) and o.get('assumed') else '')) if (k in Q or o.get('assumed')) and k!='whole-brain-mg-no-clusters-liberal' else '')
        o['notes']=o['notes'].strip()
    if k=='whole-brain-no-cfg-mg-effects': o['notes']+=" Both signs are tested, as the paper says 'any statistically reliable correlations'. Positive effects alone still give the mg.td cluster in LIFG."
    if k=='table1-roi-timecourse-counts': o['measured']=[21,17,12,19,19,20]
    if k=='predictor-correlations': o['measured']=[0.845,-0.517,0.425,0.384,0.42,0.904]
    dv=[]
    for x in o['deviations']:
        if x.startswith('23 participants, where'):
            x+=' A variant adds sub-38, preprocessed here with an affine fit to SPM8\'s template and its reversed axis put right.'
        if 'sampled at the start of each volume' in x:
            x=x[:x.index('Mid-volume')]+"The start is SPM8's default (fmri_t0 = 1 in spm_defaults.m). Mid-volume sampling is shown as a variant."
            if k=='predictor-correlations': x+=' It changes no correlation by more than 0.003.'
        if 'For each detail the criteria list as open' in x:
            pre='Assumption. ' if x.startswith('Assumption') else ''
            tail='and disagree' if pre else 'and agree'
            x=pre+f"For each other detail the criteria list as open, the outcome is that of the first reading listed (localizer with all non-syntactic predictors, highest peak, summed 50% rule, temporal pole included, centre of Heschl's gyrus, whole middle frontal gyrus, BOLD as extracted, predictors not filtered, sound convolved, correlated random effects). These follow the paper's wording most closely (Methods 2.4.2, 2.4.3 and 2.5). All readings are run {tail}."
            dv.append(A_MAIN if pre else A_MAIN.replace('Assumption. ','')+' Both give the same outcome.')
        if 'not made orthogonal to Word Rate, reading (a)' in x:
            x=A_MAIN if x.startswith('Assumption') else "Word frequency and prosodic breaks are made orthogonal to Word Rate, reading (b) of point (4) of fig4-cfg-surprisal-all-rois. Reading (a) is run and gives the same outcome."
        if x.startswith('Peaks are picked by rule'):
            x="Peaks are picked by rule, where the authors chose among them by eye (Methods 2.4.3). Their preference for anterior peaks with 'non-contiguity with posterior temporal activity' is not implemented."
        if 'The measured values are those of the first' in x:
            x=x[:x.index('The measured values')]+"The measured values are those of the adopted reading, syntactic predictors and word frequency both orthogonal to Word Rate."
        dv.append(x)
    if k=='fig5-cfg-surprisal-uncorrected-trends':
        dv.append('Assumption. Each voxel has its most probable cortical label in the Harvard-Oxford atlas. The criterion names the gyri and no probability. Rules of any probability above 25% or 50% give the same outcome; above 0 it would be partially reproduced.')
    if k in('fig5-word-rate-localizer','fig5-pos-bigram-posterior-temporal','fig5-pos-bigram-fusiform','whole-brain-frequency-lifg'):
        dv.append('Each voxel has its most probable cortical label in the Harvard-Oxford atlas, as the criterion names areas and no probability.')
    if k.startswith(('fig4','table1-')) and k!='table1-roi-timecourse-counts':
        dv.append('Serial correlation of the residuals is not modelled, as the criterion says. A first-order model is a variant.')
    if k=='table1-lptl-cfg':
        dv.append("Assumption. Where the two orders of comparison disagree, order (a) is adopted, each model against the one a letter before, as Table 1 says 'add' and Methods 2.6 residualises against all lower-level predictors.")
    o['deviations']=dv
f=d['findings']
f[2]['statement']=f[2]['statement'].rstrip()+' The batch file of sub-38 also differs from the others and the paper: it smooths by 6 mm, not 3 mm, and realigns to the mean image.'
f[6]['statement']="Methods 2.4.2 says the syntactic predictors were made orthogonal to Word Rate, and does not say how word frequency was treated. The reported correlation of cfg.surp with word frequency (-0.54) is matched with the authors' values when frequency is made orthogonal too (-0.52), and not when it is left as it is (-0.08) or only centred over words (-0.44). To the authors, was this done for word frequency and prosodic breaks? This attempt assumes it was. It changes what Word Rate measures in the localizer and the whole brain model, and seven outcomes. With it the Word Rate map has left temporal and left frontal clusters, as in Figure 5, and without it no positive cluster survives correction."
f[7]['statement']="To the authors, where in each volume were the predictors sampled? Figure 2 says only 'sampled at 0.5 Hz'. The start of the volume, SPM8's default, is assumed here. With word frequency and breaks not orthogonal to Word Rate, the start leaves the Word Rate map with no significant positive cluster and the middle gives left temporal and left frontal ones; with both orthogonal, both do."
f[9]['statement']=f[9]['statement'].rstrip()+' None moves more than 1 mm from one volume to the next.'
f.append(dict(kind='metadata_error',severity='critical',versions=['1.0.0','1.0.1','1.0.2','1.0.3','1.0.4'],notebook='reproduce_brennan_2016.ipynb',output='finding-sub38-reversed',
 statement="The raw functional image of sub-38 (sub-38/func/sub-38_task-alice_bold.nii.gz) is stored with front and back reversed against its header. After a rigid fit to the participant's own T1 its mutual information is 0.03 as deposited and 0.21 with that axis turned round. For each of the other 25 participants the image as deposited fits better. Turning round left and right as well fits less well (0.18), and a left-right reversal also lowers the fit in all six other participants tested, so the stored image appears to be a mirror image. The header gives no sign of it, and alignment or normalisation that trusts the header goes wrong."))
# ---- verification round 1
rep=open('transcripts/brennan-2016/verifier-1-report.md').read()
rows={}
for ln in rep[:rep.index('## B.')].split('\n'):
    m=re.match(r'\| ([a-z0-9-]+) \| (\w+)(.*?) \| (.*) \|$',ln)
    if m and m[1]!='Claim': rows[m[1]]=(m[2],m[3],m[4])
B="Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1)."
SW="Outcome changed. Reading (b) of the control predictors is adopted, as the verifier argued, and both readings stand side by side. "
resp={
'quiz-scores-above-chance':'No change.',
'table1-roi-timecourse-counts':"No change of outcome. The measured counts are now those of reading (b), which is adopted. The notebook prints the collinearity asked for (Word Rate with frequency r = 0.987 and variance inflation 43 under (a), 1.3 under (b)) and the counts scaled by 23/26. It now says that shares of readings are not weights of evidence, and that the preference for peaks not contiguous with posterior temporal activity is not implemented. Movement of more than 1 mm is still unexplained; no participant moves more than 1 mm between volumes.",
'predictor-correlations':"No change of outcome. The measured values are now those of reading (b). The notebook adds the clitics variant under (b), which gives four of six, and word frequency centred and z-scored, and says that -0.517 helped to choose the reading.",
'fig4-cfg-surprisal-all-rois':"No change of outcome. It now rests on reading (b), with (a) beside it. Clitics added with the regions refitted, serial correlation, and sub-38 added are run under both readings and give the same outcome.",
'fig4-pos-ngrams-four-rois':"No change of outcome under the adopted reading (b). The new variants under (b) show that with serial correlation modelled it would be not reproduced, and the conclusion says so.",
'fig4-cfg-node-counts-latl-lptl':"No change of outcome. Under the adopted reading (b) it stays partially reproduced with serial correlation modelled; only under (a) does that make it not reproduced.",
'fig4-mg-node-counts-four-rois':SW+"The conclusion says that it is fragile, with the variants for serial correlation, sub-53, sub-38 and clitics under both readings.",
'table1-latl-markov':SW+"The serial correlation variant, now run under (b) too, gives not reproduced, and the conclusion says so.",
'table1-latl-cfg':"No change of outcome. The clitics variant is run with the regions refitted and under (b), where it stays partially reproduced. With serial correlation modelled it is not reproduced under both readings, and the conclusion says so.",
'table1-latl-mg':SW+"The conclusion gives the variants that still find the effect, serial correlation modelled under (b) among them.",
'table1-ratl-pos-bigram-cfg-surprisal':"No change of outcome. Reading (b) is adopted, with (a) beside it.",
'table1-lifg-markov':SW+"With sub-38 added one of the three passes in order (a), and the conclusion says that the outcome is close to the threshold.",
'table1-lifg-no-hierarchical':"No change of outcome. The conclusion says that with serial correlation modelled under (b) no effect is found.",
'table1-lptl-markov':"No change of outcome. Reading (b) is adopted. sub-38 is added as a variant, as the verifier asked: under (a) all three then pass, and under (b) the outcome stays. Clitics added and serial correlation are run under both readings.",
'table1-lptl-cfg':SW+"Order (a) is adopted where the orders disagree. Clitics added, with regions refitted, gives reproduced under (b), and serial correlation leaves the outcome as it is.",
'table1-lptl-mg':'No change of outcome. No reading and no variant, old or new, gives another.',
'table1-lipl-lprem-cfg-surprisal-only':"No change of outcome. Reading (b) is adopted. Every variant under it agrees.",
'table1-mg-absent-outside-left-temporal':SW+"LPreM now has 20 timecourses. The conclusion says that an absence with 11 is weak evidence, and that with serial correlation modelled no effect is found.",
'fig5-word-rate-localizer':SW+"The collinearity of the localizer is printed, and the text now says that start of volume sampling is SPM8's default, which was checked in spm_defaults.m.",
'fig5-pos-bigram-posterior-temporal':"No change. A variant with sub-38 gives the same outcome.",
'fig5-pos-bigram-fusiform':"No change of outcome. The conclusion keeps the dependence on sub-53 and 3 mm. With sub-38 added the left cluster has 113 voxels, p = 0.0044.",
'whole-brain-no-cfg-mg-effects':'No change.',
'fig5-cfg-surprisal-uncorrected-trends':"Outcome kept, and the labelling rule is now stated as an assumption. The notebook prints for each cluster its extent and its voxels with precentral and postcentral probability above 0, 25 and 50%. The large cluster has no voxel above 25% precentral, so rules of 25% and 50% give the same outcome; above 0 (46 voxels) it would be partially reproduced. The text says that the matches with no size limit are not convincing.",
'whole-brain-mg-no-clusters-liberal':'No change.',
'whole-brain-frequency-lifg':"No change of outcome. The conclusion now calls it fragile. With sub-38 added there is a cluster (98 voxels, p = 0.014)."}
res=[]
for o in d['outcomes']:
    k=o['claim']; oc,x,why=rows[k]
    r=why+(' '+B if '†' in x else '')+(' Marked as fragile.' if 'fragile' in x else '')
    res.append(dict(claim=k,agrees=oc==old[k],outcome=oc,reason=r,response=resp[k]))
    assert (old[k]!=o['outcome'])==resp[k].startswith('Outcome changed'),k
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The handover of the first version, the executed notebook with the conclusions and summary removed, the helper module and the claims file, with the paper under paper/. The verifier tested helper functions on synthetic data and read the archive\'s file list, the word annotations and some batch files. It did not re-run the notebook.',results=res)]
class D(yaml.SafeDumper): pass
D.increase_indent=lambda s,flow=False,indentless=False: yaml.SafeDumper.increase_indent(s,flow,True)
D.ignore_aliases=lambda *a: True
D.add_representer(str,lambda dm,v: dm.represent_scalar('tag:yaml.org,2002:str',v))
open('attempts/brennan-2016-01.yaml','w').write(yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=105))
print({k:sum(o['outcome']==k for o in d['outcomes']) for k in FULL.values()},'agrees',sum(r['agrees'] for r in res),len(res))
E
echo ok
```

```
Thu Dec 31 06:56:40 UTC 2026

real	13m15.050s
user	28m30.777s
sys	4m12.096s
Installed kernelspec registry-brennan-2016 in executed/brennan-2016/.venv/share/jupyter/kernels/registry-brennan-2016
0 error(s)
pass  reproduce_brennan_2016.ipynb  (782 s)
Thu Dec 31 07:09:55 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

The clean run passed in 13 minutes. Now I'll write the record, compare the clean run's numbers with the log I wrote the conclusions from, and run the checks.

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/record.py; python tools/entry.py check entries/brennan-2016 2>&1 | tail; 
cat > $TMPDIR/cmp.py <<'E'
import json,re,difflib
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb')); new=[]
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        tx=''.join(''.join(o.get('text',[])) if o['output_type']=='stream' else '' for o in c['outputs']); er=[o for o in c['outputs'] if o['output_type']=='error']; assert not er
        new.append((i,tx))
dev={}
for b in re.split(r'\n######## ',open('/tmp/claude-1001/dev.log').read()):
    m=re.match(r'(?:######## )?(\d+) .*\n',b)
    if m: dev[int(m[1])]=re.sub(r'\n?-- [\d.]+s\s*$','',b[m.end():])
for i,t in new:
    if i in dev:
        a,b=dev[i].strip().split('\n'),t.strip().split('\n')
        df=[l for l in difflib.unified_diff(a,b,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---')]
        if df: print('cell',i,len(df)); [print('  ',l[:260]) for l in df[:14]]
    elif i in (7,9,11): print('new',i,t[:1900])
E
python3 $TMPDIR/cmp.py
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/brennan-2016-01.yaml'))
o={x['claim']:x for x in d['outcomes']}
for k in ('table1-lptl-mg','fig5-cfg-surprisal-uncorrected-trends','predictor-correlations','fig5-pos-bigram-fusiform'): print(yaml.dump(o[k],width=140,allow_unicode=True))
print(yaml.dump([r for r in d['verifications'][0]['results'] if r['claim'] in('fig5-word-rate-localizer','table1-latl-mg','table1-lptl-markov')],width=140))
t=open('attempts/brennan-2016-01.yaml').read(); print([w for w in ('—',' rather ') if w in t])
print([x['claim'] for x in d['outcomes'] if x.get('assumed')].__len__())
E
git status --short | grep -v '^??'; ls executed/brennan-2016
```

```
{'reproduced': 7, 'partially_reproduced': 8, 'not_reproduced': 10} agrees 25 25
error: attempts/brennan-2016-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
new 7 Mutual information of the raw EPI with the participant's own T1, after a rigid fit:
    as deposited  front-back reversed  left-right reversed  both reversed
18         0.186                0.051                                    
22         0.177                0.069                                    
23         0.189                0.053                0.156          0.051
24         0.140                0.045                                    
26         0.182                0.113                                    
28         0.159                0.056                                    
30         0.197                0.033                0.185          0.051
31         0.218                0.039                                    
35         0.191                0.048                                    
36         0.203                0.073                0.157          0.073
37         0.234                0.043                0.194          0.042
38         0.034                0.215                0.030          0.183
[... 74 more lines not kept]
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 127, in compose_mapping_node
    while not self.check_event(MappingEndEvent):
              ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/parser.py", line 98, in check_event
    self.current_event = self.state()
[... 26 more lines not kept]
```

**Agent**

Two slips in my scripts, neither in the analysis. My YAML dumper setting broke the indentation, and the comparison matched cells by number, which shifted when I added text cells. I'll fix both.

**Agent calls Bash**

```bash
cd  sed -i '/^D.increase_indent/d' $TMPDIR/record.py; python3 $TMPDIR/record.py; python tools/entry.py check entries/brennan-2016 2>&1 | tail -4
cat > $TMPDIR/cmp2.py <<'E'
import json,re,difflib
nb=json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb'))
new=[]
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        t=str(c['metadata'].get('tags',''))
        if any(k in t for k in('finding-sub53','finding-volumes','finding-sub38')): continue
        new.append((i,t,''.join(''.join(o.get('text',[])) for o in c['outputs'] if o['output_type']=='stream')))
dev=[re.sub(r'\n?-- [\d.]+s\s*$','',b.split('\n',1)[1]) for b in re.split(r'(?:^|\n)######## ',open('/tmp/claude-1001/dev.log').read()) if b.strip()]
print(len(new),len(dev))
for (i,tg,t),b in zip(new,dev):
    x=[l.rstrip() for l in b.strip().split('\n')]; y=[l.rstrip() for l in t.strip().split('\n')]
    df=[l for l in difflib.unified_diff(x,y,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---')]
    if df: print('cell',i,tg,len(df)); [print('  ',l[:230]) for l in df[:16]]
E
python3 $TMPDIR/cmp2.py
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/brennan-2016-01.yaml'))
o={x['claim']:x for x in d['outcomes']}
for k in ('table1-lptl-mg','fig5-cfg-surprisal-uncorrected-trends','predictor-correlations','fig5-pos-bigram-fusiform'): print(yaml.dump(o[k],width=140,allow_unicode=True))
print(yaml.dump([r for r in d['verifications'][0]['results'] if r['claim'] in('fig5-word-rate-localizer','table1-latl-mg','table1-lptl-markov')],width=140))
t=open('attempts/brennan-2016-01.yaml').read(); print([w for w in ('—',' rather ') if w in t], [q for q in t.split('\n') if q.startswith(' ')][:0])
E
```

```
{'reproduced': 7, 'partially_reproduced': 8, 'not_reproduced': 10} agrees 25 25
0 error(s)
37 37
cell 15 ['sanity'] 2
   -Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 8 s so far
   +Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 528 s so far
cell 16 ['sanity'] 6
   -  sub-36: mean image r 0.976; voxel time courses r, 10th, 50th and 90th percentile [0.75 0.91 0.97]
   -  sub-37: mean image r 0.931; voxel time courses r, 10th, 50th and 90th percentile [0.53 0.79 0.94]
   -  sub-38, voxels of the mask with signal: 97%; others ['95%', '94%']
   +  sub-36: mean image r 0.947; voxel time courses r, 10th, 50th and 90th percentile [0.43 0.75 0.94]
   +  sub-37: mean image r 0.940; voxel time courses r, 10th, 50th and 90th percentile [0.63 0.88 0.97]
   +  sub-38, voxels of the mask with signal: 98%; others ['94%', '94%']
cell 83 ['claim:fig5-word-rate-localizer'] 4
   -  variant: with sub-38, preprocessed here, 2 mm: reproduced  {'n': 5, 'temporal': True, 'frontal': True, 'left': 2241, 'right': 0, 't_left': 5.88, 't_right': 4.98}
   -  variant: with sub-38, controls not orthogonal, 2 mm: partially_reproduced  {'n': 1, 'temporal': True, 'frontal': False, 'left': 79, 'right': 0, 't_left': 5.86, 't_right': 5.01}
   +  variant: with sub-38, preprocessed here, 2 mm: reproduced  {'n': 5, 'temporal': True, 'frontal': True, 'left': 2201, 'right': 0, 't_left': 5.77, 't_right': 5.07}
   +  variant: with sub-38, controls not orthogonal, 2 mm: partially_reproduced  {'n': 1, 'temporal': True, 'frontal': False, 'left': 78, 'right': 0, 't_left': 6.05, 't_right': 4.9}
cell 89 ['claim:fig5-pos-bigram-fusiform'] 13
   -    k 545 corrected p 1.68e-10 at (36, -78, -14) voxels in fusiform: left 0 right 122
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/det.py <<'E'
import os,sys; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
if 'seedenv' in sys.argv[1]: os.environ["ANTS_RANDOM_SEED"]="1"
sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np, ants, inspect, scipy.io, tempfile
F=A.files(); t1,a1,z=A.t1_image(F,'37'); h,raw=A.image(F,A.raw_name(F,'37')); v=raw[...,10:30].mean(-1)
kw={} 
if 'full' in sys.argv[1]: kw=dict(aff_random_sampling_rate=1.0)
f,m=A._ants(v,h.get_best_affine()),A._ants(t1,a1)
for k in range(2):
    g=ants.registration(fixed=f,moving=m,type_of_transform='Rigid',random_seed=1,**kw)
    print(sys.argv[1],k,ants.read_transform(g['fwdtransforms'][0]).parameters.round(5))
if sys.argv[1]=='plain':
    s=inspect.getsource(ants.registration); i=[j for j,l in enumerate(s.split('\n')) if 'seed' in l.lower()]; print('\n'.join(s.split('\n')[j] for j in i))
E
for m in plain seedenv full seedenvfull; do $TMPDIR/v/bin/python $TMPDIR/det.py $m & done; wait; date -u
```

```
plain 0 [ 0.99989 -0.00767  0.0125   0.00788  0.99982 -0.01754 -0.01237  0.01763
  0.99977  0.33214 -0.26257  0.01896]
plain 1 [ 0.99989  0.00217  0.01464 -0.00198  0.99991 -0.01324 -0.01467  0.01321
  0.99981  0.31436 -0.3778   0.28545]
    if ants.config._random_seed is not None:
        args.append("--random-seed")
        args.append(str(ants.config._random_seed))
seedenv 0 [ 0.99988 -0.00976  0.01165  0.01015  0.9994  -0.03312 -0.01132  0.03323
  0.99938  0.18004 -0.65085  0.896  ]
seedenv 1 [ 0.99988 -0.00976  0.01165  0.01015  0.9994  -0.03312 -0.01132  0.03323
  0.99938  0.18004 -0.65085  0.896  ]
full 0 [ 0.99997  0.00459  0.00685 -0.00448  0.99986 -0.0162  -0.00692  0.01616
  0.99985  0.20934 -0.23683  0.31846]
full 1 [ 9.9998e-01  5.7700e-03  5.7000e-04 -5.7600e-03  9.9974e-01 -2.1900e-02
 -7.0000e-04  2.1900e-02  9.9976e-01  2.4006e-01 -3.4715e-01  1.6787e-01]
seedenvfull 0 [ 9.9997e-01 -3.0000e-05  7.4500e-03  1.6000e-04  9.9985e-01 -1.7510e-02
 -7.4500e-03  1.7510e-02  9.9982e-01  5.5490e-02 -2.7674e-01  3.0081e-01]
seedenvfull 1 [ 9.9997e-01 -3.0000e-05  7.4500e-03  1.6000e-04  9.9985e-01 -1.7510e-02
 -7.4500e-03  1.7510e-02  9.9982e-01  5.5490e-02 -2.7674e-01  3.0081e-01]
Thu Dec 31 07:11:13 UTC 2026
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
p='entries/brennan-2016/alice.py'; s=open(p).read()
s=s.replace('import json\nimport time\nimport urllib.request\n','import json\nimport os\nimport time\nimport urllib.request\nimport zlib\n',1)
s=s.replace('''        import zlib
''','')
s=s.replace('''DATASET, TAG =''','''# ANTs samples its fits with a random jitter and takes its seed from the environment (with one thread, a fit is
# then repeatable). Used only for flip_fit() and own_series(); the seed is that of the claim on the regions.
os.environ["ANTS_RANDOM_SEED"] = str(zlib.crc32(b"brennan-2016/table1-roi-timecourse-counts") % 2 ** 31)

DATASET, TAG =''',1)
assert s.count('type_of_transform="Rigid", random_seed=1)')==2 and s.count('type_of_transform="Affine", random_seed=1,')==1
i=s.index('def own_series')
s=s[:i].replace('type_of_transform="Rigid", random_seed=1)','type_of_transform="Rigid")')+s[i:].replace('type_of_transform="Rigid", random_seed=1)','type_of_transform="Rigid",\n                              aff_random_sampling_rate=1.0)').replace('type_of_transform="Affine", random_seed=1,','type_of_transform="Affine", aff_random_sampling_rate=1.0,')
open(p,'w').write(s)
t=open('/tmp/claude-1001/text.py').read()
a="No random numbers are\ndrawn by the analysis, so no seed is taken from a claim; ANTs, used for one variant, has a fixed seed."
assert a in t
t=t.replace(a,"The analysis draws no\nrandom numbers. ANTs, used for the sub-38 variant and the orientation check, does in its fits; its seed is that\nof `table1-roi-timecourse-counts`, and those fits were not repeated under other seeds, as no outcome rests on them.")
open('/tmp/claude-1001/text.py','w').write(t)
E
grep -n "zlib\|random_s\|sampling_rate" entries/brennan-2016/alice.py
cat > $TMPDIR/s38.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="1"
import sys,pickle; sys.path.insert(0,'entries/brennan-2016')
import alice as A, numpy as np
if __name__=='__main__':
    F=A.files(); a=A.words(A.table(F,'code/annotations.tsv')); power,_=A.sound(F); mask=A.brain_mask(); P,lab,XYZ=A.atlas()
    N=A.extract([(s,True) for s in('38','37','36')],F=F,a=a,power=power,mask=mask,area=A.areas(P,lab,XYZ),XYZ=XYZ,centre=A.opercularis_centre(P,lab,XYZ))
    old=pickle.load(open('/tmp/claude-1001/R.pkl','rb')); R=old[3:]; pickle.dump(N+R,open('/tmp/claude-1001/R.pkl','wb')); R24=R+[N[0]]
    for q in N[1:]:
        d=next(r for r in R if r['sub']==q['sub']); x,y=(k['check']-k['check'].mean(0) for k in(q,d)); t=(x*y).sum(0)/np.sqrt((x**2).sum(0)*(y**2).sum(0)+1e-9)
        print(q['sub'],np.corrcoef(q['mean'],d['mean'])[0,1].round(3),np.percentile(t,[10,50,90]).round(2))
    print('cover',[(q['mean']>.3*np.median(q['mean'])).mean().round(3) for q in N],N[0]['offset'])
    V=A.variants({c:dict(R=R24,D=A.prediction_sets(R24,a,power,orth=c=='orth'),loc='orth' if c=='orth' else 'full') for c in('orth','asis')},2)
    j={c:(A.judge(V[c]),A.judge(V[c],'p_step','b_step')) for c in V}
    for k in j['orth'][0]: print(k,'|',*[j[c][i][k][:8] for c in('orth','asis') for i in(0,1)])
    L=A.label_masks(P,lab,XYZ,2); G={n:A.group_maps(R24,mask,'orth',n) for n in A.WHOLE}; o,d=A.judge_maps(G,L)
    for k in o: print(k,o[k],str(d.get(k,''))[:150])
    for q in A.cluster_table(G['2gram.p'],L,.001,50,1,[("Left","fusiform"),("Right","fusiform")]): print(q['k'],round(q['p_fwe'],5),q['L_fusiform'],q['R_fusiform'])
E
time $TMPDIR/v/bin/python $TMPDIR/s38.py; date -u
```

```
Thu Dec 31 07:11:36 UTC 2026
37:import zlib
47:os.environ["ANTS_RANDOM_SEED"] = str(zlib.crc32(b"brennan-2016/table1-roi-timecourse-counts") % 2 ** 31)
281:        raw = zlib.decompressobj(-15).decompress(b[start:])
347:                              aff_random_sampling_rate=1.0)
348:    norm = ants.registration(fixed=_ants(tpl.get_fdata(), tpl.affine), type_of_transform="Affine", aff_random_sampling_rate=1.0,
37 0.945 [0.63 0.89 0.97]
36 0.967 [0.64 0.86 0.97]
cover [np.float64(0.976), np.float64(0.942), np.float64(0.946)] {-2: 0.03, -1: 0.27, 0: 0.63, 1: 0.3, 2: -0.37}
fig4-cfg-surprisal-all-rois | partiall partiall partiall partiall
fig4-pos-ngrams-four-rois | partiall partiall partiall partiall
fig4-cfg-node-counts-latl-lptl | partiall partiall partiall partiall
fig4-mg-node-counts-four-rois | reproduc reproduc partiall partiall
table1-latl-markov | reproduc reproduc not_repr not_repr
table1-latl-cfg | partiall partiall partiall partiall
table1-latl-mg | not_repr not_repr reproduc reproduc
table1-ratl-pos-bigram-cfg-surprisal | not_repr not_repr not_repr not_repr
table1-lifg-markov | partiall not_repr partiall not_repr
table1-lifg-no-hierarchical | not_repr reproduc not_repr not_repr
table1-lptl-markov | partiall partiall reproduc reproduc
[... 23 more lines not kept]
```

**Agent**

The fits are now repeatable, and every sub-38 outcome is the same as before. I'll update the few numbers that moved and do the final clean run.

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
def sub(p,L):
    t=open(p).read()
    for a,b in L: assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
sub('/tmp/claude-1001/text.py',[('correlate at 0.93 and 0.98 and the voxel time courses at a median of 0.79 and 0.91','correlate at 0.95 and 0.97 and the voxel time courses at a median of 0.86 and 0.89'),
 ('(113 voxels, p = 0.0044)','(112 voxels, p = 0.0046)'),('(98 voxels, p = 0.014)','(95 voxels, p = 0.017)')])
sub('/tmp/claude-1001/record.py',[('113 voxels, p = 0.0044','112 voxels, p = 0.0046'),('98 voxels, p = 0.014','95 voxels, p = 0.017')])
E
python3 $TMPDIR/build.py; python3 $TMPDIR/record.py; python tools/entry.py all entries/brennan-2016 > $TMPDIR/run.log 2>&1; tail -3 $TMPDIR/run.log
python3 $TMPDIR/cmp2.py | cut -c1-200; python3 - <<'E'
import json
for c in json.load(open('executed/brennan-2016/reproduce_brennan_2016.ipynb'))['cells']:
    if 'finding-sub38-reversed' in str(c['metadata'].get('tags')): print(''.join(''.join(o.get('text',[])) for o in c['outputs'])[:3300])
E
date -u
```

```
Thu Dec 31 07:13:37 UTC 2026
{'reproduced': 7, 'partially_reproduced': 8, 'not_reproduced': 10} agrees 25 25
Installed kernelspec registry-brennan-2016 in executed/brennan-2016/.venv/share/jupyter/kernels/registry-brennan-2016
0 error(s)
pass  reproduce_brennan_2016.ipynb  (807 s)
37 37
cell 15 ['sanity'] 2
   -Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 8 s so far
   +Brain mask 230571 voxels of 2 mm; 743.6 s of audio; 559 s so far
cell 16 ['sanity'] 6
   -  sub-36: mean image r 0.976; voxel time courses r, 10th, 50th and 90th percentile [0.75 0.91 0.97]
   -  sub-37: mean image r 0.931; voxel time courses r, 10th, 50th and 90th percentile [0.53 0.79 0.94]
   -  sub-38, voxels of the mask with signal: 97%; others ['95%', '94%']
   +  sub-36: mean image r 0.967; voxel time courses r, 10th, 50th and 90th percentile [0.64 0.86 0.97]
   +  sub-37: mean image r 0.945; voxel time courses r, 10th, 50th and 90th percentile [0.63 0.89 0.97]
   +  sub-38, voxels of the mask with signal: 98%; others ['95%', '94%']
cell 83 ['claim:fig5-word-rate-localizer'] 4
   -  variant: with sub-38, preprocessed here, 2 mm: reproduced  {'n': 5, 'temporal': True, 'frontal': True, 'left': 2241, 'right': 0, 't_left': 5.88, 't_right': 4.98}
   -  variant: with sub-38, controls not orthogonal, 2 mm: partially_reproduced  {'n': 1, 'temporal': True, 'frontal': False, 'left': 79, 'right': 0, 't_left': 5.86, 't_right': 5.01}
   +  variant: with sub-38, preprocessed here, 2 mm: reproduced  {'n': 5, 'temporal': True, 'frontal': True, 'left': 2268, 'right': 0, 't_left': 5.88, 't_right': 5.24}
[... 76 more lines not kept]
```

**Agent**

The clean run matches every number in the text. One value in the new finding needs its rounding updated (0.22, not 0.21), then the final checks.

**Agent calls Bash**

```bash
cd  sed -i 's/is 0.03 as deposited and 0.21 with/is 0.03 as deposited and 0.22 with/' $TMPDIR/record.py; python3 $TMPDIR/record.py; python tools/entry.py check entries/brennan-2016 | tail -2; python tools/entry.py run entries/brennan-2016 2>&1 | tail -2
python3 - <<'E'
import yaml,json,re
d=yaml.safe_load(open('attempts/brennan-2016-01.yaml')); nb=json.load(open('entries/brennan-2016/reproduce_brennan_2016.ipynb'))
L={'Reproduced':'reproduced','Partially reproduced':'partially_reproduced','Not reproduced':'not_reproduced'}
md=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown']
res=[m for m in md if m.startswith('**Result:')]; summ=next(m for m in md if m.startswith('## Summary')); rd=open('entries/brennan-2016/README.md').read()
for o,m in zip(d['outcomes'],res):
    lab=L[re.match(r'\*\*Result: ([A-Za-z ]+)',m)[1].strip()]
    for t in (summ,rd):
        row=re.search(r'\| '+re.escape(o['claim'])+r' \| ([^|]+) \| (\w+) \|',t); assert L[row[1]]==o['outcome']==lab and (row[2]=='yes')==bool(o.get('assumed')),(o['claim'],row[0],lab)
print(len(res),'conclusions, summary, README and record agree')
txt='\n'.join(md)+rd+open('attempts/brennan-2016-01.yaml').read()+open('entries/brennan-2016/alice.py').read(); print([w for w in('—','–',' rather') if w in txt])
print([ (i+1,f['kind'],f.get('severity')) for i,f in enumerate(d['findings'])])
E
git status --short | grep -v '^??'; date -u
```

```
{'reproduced': 7, 'partially_reproduced': 8, 'not_reproduced': 10} agrees 25 25
0 error(s)
pass  reproduce_brennan_2016.ipynb  (807 s, reused)
reused the executed copies of 2026-12-31 07:27 UTC: nothing the run reads has changed since (hash 53ad83cf47ac). Nothing was executed and no environment was built; --fresh runs it again.
25 conclusions, summary, README and record agree
[]
[(1, 'format_error', 'critical'), (2, 'metadata_error', 'major'), (3, 'data_missing', 'major'), (4, 'selection_undocumented', 'major'), (5, 'data_missing', 'minor'), (6, 'metadata_insufficient', 'minor'), (7, 'paper_inconsistency', None), (8, 'methods_unavailable', None), (9, 'methods_unavailable', None), (10, 'methods_unavailable', None), (11, 'metadata_error', 'critical')]
 M attempts/brennan-2016-01.yaml
 M entries/brennan-2016/README.md
 M entries/brennan-2016/alice.py
 M entries/brennan-2016/entry.yaml
 M entries/brennan-2016/reproduce_brennan_2016.ipynb
 M entries/brennan-2016/requirements.in
 M entries/brennan-2016/requirements.lock.txt
Thu Dec 31 07:27:37 UTC 2026
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of reproduction attempt `brennan-2016-01` (entry `entries/brennan-2016`) in the reproduction registry at ` The user asked me to follow `docs/protocol.md` step 6 ("Hand over for verification") for the **round-1** verifier report `transcripts/brennan-2016/verifier-1-report.md`:
- For each point: fix it or say why not, and add any output it asked for. Where it disagrees with an outcome, change it and say why, or keep it and record the disagreement. (After round 1, outcomes MAY change; the `proposed` route is only for round 2 on.)
- Re-run with `python tools/entry.py all entries/brennan-2016` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/brennan-2016-01.yaml` (per claim: agrees, the verifier's outcome, its reason in its own words, my `response`).
- Keep findings in order and add new ones at the end. Do not change claims' statements, expected values or criteria. If the verifier reports that the claims file misreads the paper, add a question to `questions/brennan-2016.yaml` (it reported **no** misreading, so none is needed).
- Write prose plainly: no em dashes, never the word "rather", and no `: ` in YAML plain scalars.
- **Do not commit or push** (the workflow commits).
- Final message: a short report of what changed in the outcomes, what I added or corrected, and anything I did not do and why.
- Run every command in the foreground. The run started at 06:04 UTC, is stopped at 11:04 UTC, and I stop analysing at 10:19 UTC. The last clock reading was 07:27 UTC.

## 2. Key Technical Concepts
fMRI (OpenNeuro ds002322 v1.0.4); Word Rate localizer; mixed-effects models with nested likelihood ratio tests (threshold raw p < 0.0083); random field theory cluster inference; point (4) readings: (a) "asis", word frequency and breaks not orthogonal to Word Rate, and (b) "orth", both orthogonal; ANTs registration (antspyx 0.6.3) to SPM8's T1 template; SPM8's `fmri_t0 = 1` (start-of-volume sampling is SPM8's default, SPM12's is 8); Harvard-Oxford labels.

## 3. Files and Code Sections (all edits are uncommitted in the working tree)
- `entries/brennan-2016/alice.py`:
  - `MAIN["ctrl"]="orth"` (reading (b) adopted); docstring updated.
  - `SPM_T1` constant (spm/spm8 commit 29d67c03ecd49bac7daca905c734aacc15dadc78).
  - `ANTS_RANDOM_SEED` environment variable set from crc32 of `brennan-2016/table1-roi-timecourse-counts` % 2**31.
  - New `REVERSED={"38"}`, `_ants`, `t1_image`, `flip_fit`, `own_series`, `variants`, `inflation`, `label_reach`.
  - `subject(..., own=False)` now also returns `offset`, `mean` and `check`; `tables()` gained "host"/"orth_host"; `extract` takes (sub, own) jobs.
- `entries/brennan-2016/reproduce_brennan_2016.ipynb`: rebuilt from the old notebook by `$TMPDIR/build.py` + `$TMPDIR/text.py`. It has a new cell `finding-sub38-reversed`, a batch-file and own-preprocessing check cell, collinearity/VIF, scaled counts, frequency constructions, seven variants under both readings, the labelling-rule table, and rewritten header, conclusions and summary.
- `entries/brennan-2016/README.md`, `entry.yaml` (runtime_minutes 15), `requirements.in` (+`antspyx==0.6.3`), `requirements.lock.txt` (re-locked; numpy went 2.6.0→2.3.5 and scipy 1.18.1→1.15.3).
- `attempts/brennan-2016-01.yaml`: regenerated by `$TMPDIR/record.py` from the old record (new outcomes, notes, deviations, measured values, SPM template input, updated findings 3, 7, 8 and 10, new finding 11, `verifications` round 1 with 25 results).
- Not modified: `claims/brennan-2016.yaml`, `questions/brennan-2016.yaml`, `docs/`, `tools/`, the transcripts.
- Scratch files and backups are in `$TMPDIR` = `/tmp/claude-1001` (`alice_old.py`, `nb_old.ipynb`, `rec_old.yaml`, `res.json`, `R.pkl`, `dev.log`, `cmp2.py`). `executed/brennan-2016/` was regenerated by the runs (git ignores it).

## 4. Errors and fixes
- The venv tried to build antspyx from source (lock chose 0.5.3, which has no cp313 wheel): pinned 0.6.3 and re-locked.
- My first sub-38/37 normalisation was wrong because nilearn's template is skull-stripped. Fixed with SPM8's T1 template, T1 smoothed 8 mm, and an affine fit (SyN agreed worse with the deposited images).
- An early "temporal r = 0.9999" check was invalid (mean not removed); it was redone centred.
- sub-38 aligned back to front, which led to the dataset finding below.
- ANTs ignored `random_seed`, so the sub-38 variant moved slightly between runs. Fixed with the `ANTS_RANDOM_SEED` environment variable and full sampling in `own_series`; a repeat-fit test with the variable set gave identical transforms.
- A YAML dumper override broke the record (check reported invalid YAML); I removed the override.
- System messages in the tool results repeatedly noted slow commands and asked that slow commands be made quicker (parallelise independent parts, keep measuring scripts to about a minute where reliable) while still running every check, not overloading the machine, not damaging the project, and asking before deleting things I did not create that hold anything unmentioned.

## 5. Problem Solving: results
**Outcomes now: 7 reproduced, 8 partially reproduced, 10 not reproduced, 0 blocked** (before: 6/9/10). Adopting reading (b), as the verifier argued, changed seven:
- fig4-mg-node-counts-four-rois: partially → reproduced (fragile)
- table1-latl-markov: not → reproduced
- table1-latl-mg: reproduced → not reproduced
- table1-lifg-markov: partially → not reproduced
- table1-lptl-cfg: not → partially reproduced
- table1-mg-absent-outside-left-temporal: reproduced → not reproduced
- fig5-word-rate-localizer: not → reproduced

Reasons, using no brain data: the paper's r = -0.54 comes out as -0.52 under (b) and -0.08 under (a) (-0.44 if frequency is centred or z-scored); under (a) Word Rate and frequency correlate at 0.987 (VIF 43, against 1.3 under (b)). The change was made with the outcomes under both readings known, and this is disclosed; the criterion says the wording favours (a). Both readings are shown for every claim.

Verifier points:
- (1) Adopted (b).
- (2) Clitics added, with the localizer refitted and under both readings: run.
- (3) AR(1) run under (b): it would change eight of the fifteen region outcomes, listed in the summary.
- (4) Labelling rule stated as an assumption and tabulated: the 218-voxel cluster has 0 voxels above 25% precentral and 46 above 0%. Outcome kept as not reproduced; it would be partial at >0%.
- (5) sub-38 preprocessed here and added as a **variant** only (different software, affine fit only). In the adopted reading only table1-lifg-markov differs (partial in order (a)); the left fusiform cluster becomes 112 voxels, p = 0.0046.
- (6) Dependence on sub-53 stated and run under both readings.
- (7) Shares of readings described as counts, not weights of evidence.
- (8) Scaled counts printed (LATL and LPreM within 10%).
- (9) Movement over 1 mm (14 of 23) is still unexplained; none moves over 1 mm between volumes, 8 do from their mean position.
- (10) All 23 preprocessed series start at scan 1 (offset 0 best in all; batch files list scans 1 to 372).
- (11) SPM8 default confirmed in `spm_defaults.m`.
- (12) The non-contiguity preference is recorded as not implemented.
- That the main reading was fixed before outcomes were seen cannot be shown (no dated record), and the header now says so. The authors' Supplementary Tables were not supplied.

New finding 11 (metadata_error, critical, all five snapshots): sub-38's raw EPI is stored front-back reversed against its header (mutual information with its T1 0.033 as deposited, 0.217 reversed, 0.179 with left-right reversed too; the other 25 fit best as deposited, and a left-right flip lowers the fit in all six controls tested). Also found: sub-38's batch file smooths at 6 mm and realigns to the mean; the other 23 use 3 mm and the first volume.

## Checks run and results
- `python tools/entry.py check`: 0 errors after the YAML fix.
- `python tools/entry.py all entries/brennan-2016`, final run ended about 07:27 UTC: **0 error(s), pass, 807 s**. An earlier clean run also passed (782 s) before the ANTs seed fix.
- Comparison of the final executed notebook with the development log: main analysis and region cells identical; only timings and the sub-38 variant/own-preprocessing numbers differ, and the text already uses the final values (mean image r 0.95 and 0.97; medians 0.86 and 0.89; 112 voxels p = 0.0046; 95 voxels p = 0.017).
- Statement search: no em dash or " rather " in the record, helper or notebook markdown when last checked (before the small later text edits, which added neither).
- The final run's record was written just before the run by `record.py`, and `all` includes the check, so the record passed with it.

## 6. All user messages
- One user message: the task above (author revision after verifier round 1), with the time limits and writing rules quoted in section 1. Constraints to keep: "Do not commit or push: the workflow commits your changes."; "do not change a claim's statement, expected values or criterion"; "Run every command in the foreground and wait for it to finish"; prose with "no em dashes, never the word "rather"", "YAML plain scalars must not contain ": "".
- Standing system constraints: stay within the sandbox by default; treat user and project details as private in outside requests; never stage, commit or delete the sandbox placeholder files (`.bashrc`, `.mcp.json`, etc., shown as `??` in git status).
- The latest message asks only for this summary, as text with no tool calls.

## 7. Pending Tasks
None of the analysis is outstanding. Only the final short report to the user remains.

## 8. Current Work
The final clean run had just finished and its output matched the text and record. Nothing in the entry has been edited since, so the executed copy is current.

## 9. Optional Next Step
Give the final message the user asked for: "a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why." Any further edit to files under `entries/brennan-2016` would require another `entry.py all` run (about 13.5 minutes). A quick optional check first: finding 11 in the record says 0.03, 0.21 and 0.18, while the final run prints 0.033, 0.217 and 0.179, so 0.21 should read 0.22 (`attempts/brennan-2016-01.yaml` only, no re-run needed; then run `python tools/entry.py check entries/brennan-2016`).

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9fb2a6ef-d388-4e73-acdb-415376542e16.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I've answered round 1 of the verifier's report for `brennan-2016-01`, and seven of the 25 outcomes changed. The full run, `python tools/entry.py all entries/brennan-2016`, passes with 0 errors in 807 s. The notebook, README and record agree on every outcome, and nothing is committed or pushed.

## What changed in the outcomes
The totals are now **7 reproduced, 8 partially reproduced and 10 not reproduced**; before they were 6, 9 and 10.

All seven changes come from one decision. I adopted the verifier's reading of the control predictors, with word frequency and breaks both made orthogonal to Word Rate.

| Claim | Before | Now |
|---|---|---|
| `fig4-mg-node-counts-four-rois` | partially | reproduced (fragile) |
| `table1-latl-markov` | not | reproduced |
| `table1-latl-mg` | reproduced | not reproduced |
| `table1-lifg-markov` | partially | not reproduced |
| `table1-lptl-cfg` | not | partially reproduced |
| `table1-mg-absent-outside-left-temporal` | reproduced | not reproduced |
| `fig5-word-rate-localizer` | not | reproduced |

- **Why I switched:** the paper reports a correlation of -0.54. The new reading gives -0.52 and the old one gives -0.08. This check uses no brain data.
- **Caveat:** I knew the outcomes under both readings when I switched, and the claim's criterion says the paper's wording favours the old one. The entry says both, and shows both readings for every claim.

## What I added or corrected
- **New finding 11 (critical):** sub-38's raw functional images are stored front to back relative to their header, in all five dataset snapshots.
- **sub-38:** I preprocessed this participant here and ran the result as a variant. Only `table1-lifg-markov` would differ, becoming partially reproduced.
- **Extra variants:** I ran clitics, AR(1) errors and leaving out sub-53 under both readings. AR(1) would change eight of the fifteen region outcomes.
- **Other output:** I added scaled node counts, collinearity figures, a table for the cluster labelling rule, and checks of scan timing and SPM8 defaults.
- **Wording:** shares of readings are now described as counts, not weights of evidence.
- **Record:** I updated findings 3, 7, 8 and 10, and recorded the round claim by claim under `verifications`.
- **Dependencies:** adding `antspyx` moved numpy from 2.6.0 to 2.3.5 and scipy from 1.18.1 to 1.15.3 in the lock file.

## What I did not do, and why
- **sub-38 is not in the main analysis.** My preprocessing used different software and only an affine fit, so it isn't equivalent to the authors'.
- **The precentral label stays not reproduced.** None of the 218 voxels in that cluster passes the 25% labelling threshold. Counting any probability above 0% would make it partially reproduced, and the threshold is now stated as an assumption.
- **The preference for non-contiguous clusters is not implemented.** It is recorded as a deviation.
- **Head movement is still unexplained.** 14 of 23 participants exceed 1 mm, and I found no reason for it.
- **I cannot show that the original main reading was fixed before outcomes were seen.** There is no dated record, and the notebook header now says so.
- **The authors' Supplementary Tables were not available,** so nothing was checked against them.
- **I added no question about the claims file,** because the verifier reported no misreading of the paper.

## End of run

59 turns, 61 minutes, $6.05 at API prices, result: success.
