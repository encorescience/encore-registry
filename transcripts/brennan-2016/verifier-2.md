# brennan-2016 · verifier-2 · run 52923794153

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./.claude' | head -50 | xargs ls -la; cat round-1-report.md
```

```
-rw-r--r-- 1 runner runner   3584 Dec 31 07:44 ./README.md
-rw-r--r-- 1 runner runner  51655 Dec 31 07:44 ./alice.py
-rw-r--r-- 1 runner runner  93692 Dec 31 07:44 ./brennan-2016-01.yaml
-rw-r--r-- 1 runner runner  44078 Dec 31 07:44 ./brennan-2016.yaml
-rw-r--r-- 1 runner runner  72001 Dec 31 08:05 ./paper/10.1016-j.bandl.2016.04.008.txt
-rw-r--r-- 1 runner runner 385268 Dec 31 07:44 ./reproduce_brennan_2016.ipynb
-rw-r--r-- 1 runner runner  11678 Dec 31 07:44 ./round-1-report.md
## A. Outcomes

These follow the notebook's adopted reading: the first reading listed for each open point, comparison order (a), 2 mm voxels. "(b)" means point (4) reading (b), with word frequency and prosodic breaks made orthogonal to Word Rate. A † marks an outcome that changes under (b), which I think is the better-supported reading (problem 1).

The claims file has 25 claims, all tested and none blocked. My count is 6 reproduced, 9 partially reproduced and 10 not reproduced.

| Claim | Outcome | Reason |
|---|---|---|
| quiz-scores-above-chance | reproduced | Cell 17: median 10, range 7 to 12, P = 0.0143. This is on 24 of the paper's 26 participants; two women are not deposited. |
| table1-roi-timecourse-counts | partially_reproduced | Cell 21: LATL 21 and RATL 21 are within tolerance. LIFG 16, LPTL 16, LIPL 15 and LPreM 11 are not. No uniform set of rules gives more than 2 of 6. |
| predictor-correlations | partially_reproduced | Cell 19: 4 of 6 under (a, a), and 5 of 6 at best under (a, b). cfg.surp with 3gram.p is 0.384, below the 0.405 limit. |
| fig4-cfg-surprisal-all-rois | partially_reproduced | Cell 27: significant in LATL, RATL, LPTL and LPreM, but negative in RATL and LPreM. Not significant in LIFG or LIPL. |
| fig4-pos-ngrams-four-rois | partially_reproduced | Cell 29: 2 of 8 tests are significant, both in LPTL. |
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; cat brennan-2016-01.yaml | head -c 50000
```

```
<persisted-output>
Output too large (52.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c473a39-b47e-4ed7-8100-20e5ca7a4f51/tool-results/b4v1xh9l0.txt

Preview (first 2KB):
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
| fig4-cfg-surprisal-all-rois | Partially reproduced | yes |
| fig4-pos-ngrams-four-rois | Partially reproduced | yes |
| fig4-cfg-node-counts-latl-lptl | Partially reproduced | yes |
| fig4-mg-node-counts-four-rois | Reproduced | yes |
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat brennan-2016-01.yaml | tail -c +50001
```

```
<persisted-output>
Output too large (42.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c473a39-b47e-4ed7-8100-20e5ca7a4f51/tool-results/bzaq2kbaq.txt

Preview (first 2KB):
 orthogonal to Word Rate, reading (b) of point (4) of fig4-cfg-surprisal-all-rois,
    in the localizer and the models. The r of -0.54 between cfg.surp and word frequency in Methods 2.5 comes
    out under (b) (-0.52) and not under (a) (-0.08), and under (a) Word Rate and frequency correlate at 0.987.
    The wording of Methods 2.4.2 ('We orthogonalize all syntactic predictors against this baseline') favours
    (a), which is run too. The choice was changed from (a) after the first verification, when the outcomes
    under both were known. Both give the same outcome.
  - For each other detail the criteria list as open, the outcome is that of the first reading listed (localizer
    with all non-syntactic predictors, highest peak, summed 50% rule, temporal pole included, centre of Heschl's
    gyrus, whole middle frontal gyrus, BOLD as extracted, predictors not filtered, sound convolved, correlated
    random effects). These follow the paper's wording most closely (Methods 2.4.2, 2.4.3 and 2.5). All readings
    are run and agree.
  - Predictors are sampled at the start of each volume. Figure 2, legend, says only 'sampled at 0.5 Hz to match
    the sampling rate of the collected data'. The start is SPM8's default (fmri_t0 = 1 in spm_defaults.m).
    Mid-volume sampling is shown as a variant.
  - Peaks are picked by rule, where the authors chose among them by eye (Methods 2.4.3). Their preference for
    anterior peaks with 'non-contiguity with posterior temporal activity' is not implemented.
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E' > nb.txt
import json
n=json.load(open('reproduce_brennan_2016.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n##### CELL {i} {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('evalue','')
        print('--- OUT'); print(''.join(t)[:12000])
E
wc nb.txt; head -c 45000 nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c473a39-b47e-4ed7-8100-20e5ca7a4f51/tool-results/bkmjuwmdy.txt

Preview (first 2KB):
  2514  24738 185407 nb.txt

##### CELL 0 markdown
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

[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +45001 nb.txt | head -c 50000
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c473a39-b47e-4ed7-8100-20e5ca7a4f51/tool-results/bw71w8m1c.txt

Preview (first 2KB):
he paper reports. This is 24 participants, where the paper has 26. The lower end follows partly from the cut. Among all 26 deposited participants two score below 7 (range 5 to 12).

##### CELL 23 markdown
## Predictors

### predictor-correlations

**Claim.** The predictors are correlated with each other. 2gram.p and 3gram.p correlate at 0.84; cfg.surp correlates at -0.54 with unigram frequency and at about 0.45 with 2gram.p and 3gram.p; cfg.td and cfg.bu correlate at 0.43, and mg.bu and mg.td at 0.9.

> Of the target syntactic predictors, 2gram.p and 3gram.p were highly correlated with each other ( r = 0.84). The cfg.surp model was anti-correlated with unigram frequency ( r = −0.54), and positively correlated with 2gram.p and 3gram.p ( r ≈ 0.45). The node count models were moderately-to-highly correlated with each other

(Methods, 2.5 ROI statistical analysis using stepwise model comparison, paragraph 1)

##### CELL 24 code
pairs = [("2gram.p", "3gram.p", .84), ("cfg.surp", "freq", -.54), ("cfg.surp", "2gram.p", .45),
         ("cfg.surp", "3gram.p", .45), ("cfg.td", "cfg.bu", .43), ("mg.bu", "mg.td", .90)]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +95001 nb.txt | head -c 60000
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7c473a39-b47e-4ed7-8100-20e5ca7a4f51/tool-results/bstxn6u4p.txt

Preview (first 2KB):
eproduced': '54.1%', 'not_reproduced': '38.8%', 'reproduced': '7.2%'}
Variants, orders (a), (b), under reading (b) of the controls | under reading (a):
  mid-volume sampling: partially_reproduced, partially_reproduced | not_reproduced, not_reproduced
  sound as RMS, same regions: partially_reproduced, partially_reproduced | partially_reproduced, not_reproduced

--- OUT
  clitics added, regions refitted: partially_reproduced, partially_reproduced | reproduced, reproduced
  clitics added, same regions: partially_reproduced, partially_reproduced | reproduced, partially_reproduced

--- OUT
  without sub-53: partially_reproduced, partially_reproduced | partially_reproduced, not_reproduced
  with sub-38, preprocessed here: partially_reproduced, partially_reproduced | partially_reproduced, partially_reproduced
  AR(1) residuals: not_reproduced, not_reproduced | not_reproduced, not_reproduced


##### CELL 51 markdown
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c 1600 README.md; head -c 27000 brennan-2016-01.yaml
```

```
e paper's method.

The region outcomes depend heavily on details the paper leaves open. The notebook runs every reading, and
seven variants. One detail matters most: whether word frequency and prosodic breaks were made orthogonal to
Word Rate. The outcomes above take them as orthogonal, since only then does the paper's correlation of -0.54
between CFG surprisal and word frequency come out (-0.52, against -0.08). This was changed after the first
verification, when the results of both readings were known. With the other reading seven outcomes would differ,
among them the Word Rate map (not reproduced) and the Minimalist Grammar effect in LATL (reproduced). Modelling serial
correlation, which the paper does not mention, would change eight region outcomes. The notebook's summary
lists both. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brennan-2016-01.yaml`](../../attempts/brennan-2016-01.yaml).

Checks made: participants, scores and sex against the paper; file integrity; the volumes in the
preprocessed images against the raw ones, for every participant; the raw images against the T1 images; the word annotations; the movement estimate on a volume moved by
known amounts; the shared clock, from auditory cortex; the mixed-model code against statsmodels.

- `reproduce_brennan_2016.ipynb`: the analysis. It takes about a quarter of an hour, half of it reading images.
- `alice.py`: loading the images and annotations, the predictors, movement, regions, mixed models and
  cluster inference. Other notebooks on this dataset can import it.
schema_version: 3
[... 347 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "limit": 420
}
```

```
1	
2	##### CELL 0 markdown
3	# Reproducing Brennan et al. (2016) from OpenNeuro ds002322
4	
5	**Paper.** Brennan JR, Stabler EP, Van Wagenen SE, Luh WM, Hale JT (2016). Abstract linguistic
6	structure correlates with temporal activity during naturalistic comprehension. *Brain and Language*
7	157, 81-94. [doi:10.1016/j.bandl.2016.04.008](https://doi.org/10.1016/j.bandl.2016.04.008). The claims
8	file was written from the accepted manuscript in PubMed Central (PMC4893969). The supplement was not
9	supplied, so Tables S1 to S8 were not available to the claims file or to this analysis.
10	
11	**Dataset.** [ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4,
12	doi:10.18112/openneuro.ds002322.v1.0.4. The paper names no deposit, so the most recent snapshot is
13	pinned. The file `CHANGES` says that 1.0.1 added the word annotations and 1.0.4 replaced the audio file;
14	the damaged file described below has the same checksum in all five snapshots.
15	
16	**What it holds.** Raw fMRI of 26 participants, the authors' SPM8 preprocessed images for 23 of them, the
17	audio, and the authors' word by word values of all nine syntactic predictors, word frequency and
18	prosodic breaks. It does not hold the movement parameters, the sound power predictor, or the regions.
19	
20	**Outside inputs.** SPM8's T1 template (`spm/spm8`, commit 29d67c0), for one variant. The Harvard-Oxford probabilistic atlas the paper names (copy in
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l brennan-2016-01.yaml; grep -nE '^[a-z_]+:|^- claim|severity|outcome:|^  *- (summary|title|problem)|assumed' brennan-2016-01.yaml | head -200
```

```
1214 brennan-2016-01.yaml
1:schema_version: 3
2:id: brennan-2016-01
3:datasets:
9:paper: doi:10.1016/j.bandl.2016.04.008
10:date: '2026-12-31'
11:entry: brennan-2016
12:provenance:
23:inputs:
33:outcomes:
34:- claim: quiz-scores-above-chance
35:  outcome: reproduced
50:- claim: table1-roi-timecourse-counts
51:  outcome: partially_reproduced
95:  assumed: true
96:- claim: predictor-correlations
97:  outcome: partially_reproduced
126:- claim: fig4-cfg-surprisal-all-rois
127:  outcome: partially_reproduced
137:    shows how the readings differ, and reading (b) is assumed for the last.
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('brennan-2016-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']))
seen=set(sum([o.get('deviations',[]) for o in d['outcomes'][:9]],[]))
for o in d['outcomes'][9:]:
    print('\n##',o['claim'],o['outcome'],o.get('measured'),'assumed',o.get('assumed'));print(o['notes'])
    for x in o.get('deviations',[]):
        if x not in seen: print('  DEV:',x)
        else: print('  dev seen:',x[:60], '...',x[-45:])
        seen.add(x)
E
```

```
Counter({'not_reproduced': 10, 'partially_reproduced': 8, 'reproduced': 7})

## table1-latl-mg not_reproduced None assumed True
In the adopted reading adding mg.td does not improve the fit in LATL (chi-square 3.22, p = 0.073 in order (a); 2.94, p = 0.086 in order (b)). Its coefficient is positive. Under reading (a) it does in both orders (p = 0.0057 and 0.00008), which would be reproduced. Few joint readings give the effect, 2.9% under (b) and 4.1% under (a), nearly all in order (b) of the comparisons. The variants do not agree: with serial correlation modelled the effect passes in the adopted reading in both orders, and without sub-53 in order (b) only. With sub-38, at mid-volume and with clitics added it does not. This is the region result that bears most on the paper's main conclusion, and these data do not settle it. Question for the paper's authors. What were the region centres (Table S1), the scale of the BOLD timecourses, and the filtering of the predictors, and were word frequency and breaks orthogonal to Word Rate? The passages are Methods 2.4.2, 2.4.3 and 2.5; the notebook shows how the readings differ, and reading (b) is assumed for the last.
  dev seen: 23 participants, where the paper has 26 (two are not deposit ... 8's template and its reversed axis put right.
  dev seen: The six movement parameters are estimated here from the raw  ... tch files, as the authors' are not deposited.
  dev seen: Sound power is the mean squared amplitude of the deposited a ... and no more); its root is shown as a variant.
  dev seen: Assumption. Word frequency and prosodic breaks are made orth ... ion, when the outcomes under both were known.
  dev seen: Assumption. For each other detail the criteria list as open, ...  and 2.5). All readings are run and disagree.
  dev seen: Assumption. Predictors are sampled at the start of each volu ... ). Mid-volume sampling is shown as a variant.
  dev seen: Peaks are picked by rule, where the authors chose among them ... terior tempor
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 918,1214p brennan-2016-01.yaml
```

```
- Each voxel has its most probable cortical label in the Harvard-Oxford atlas, as the criterion names areas
    and no probability.
findings:
- kind: format_error
  severity: critical
  versions:
  - 1.0.0
  - 1.0.1
  - 1.0.2
  - 1.0.3
  - 1.0.4
  notebook: reproduce_brennan_2016.ipynb
  output: finding-sub53-damaged
  statement: The preprocessed image of sub-53 (derivatives/sub-53/sub-53_task-alice_bold_preprocessed.nii.gz)
    is damaged as deposited. It matches its registered MD5 but fails its own gzip check and decompresses to
    600 bytes too many. Nibabel opens it without an error and returns volumes 11 to 14 scrambled and volumes
    15 to 371 displaced (correlation with volume 5 is 0.46, where it should be above 0.99). Counted from the
    end of the file, volumes 15 to 371 are intact.
- kind: metadata_error
  severity: major
[... 277 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 420,
 "limit": 600
}
```

```
420	986      onto  6.36650841321678,6.94140128932559  1.51257684139316,7.92572180313468
421	1166  Alice's  5.58306489130818,5.30887294635255  4.77058771784988,5.48257656643651
422	1463       me  2.15629674570085,7.97731134644896  2.61467299387995,5.48257656643651
423	
424	Offset before onset:
425	         Words  Word Onset  Word Offset
426	102  suddenly   53.184579    52.403635
427	
428	Surprisal exactly 0: 15 ['chain', 'pocket', 'pocket', 'hole', 'hole', 'on', 'room', 'time', 'legged', 'hole', 'of', 'the', 'way', 'hot', 'tart']
429	Rows with LogFreq 0: ['TRUE', 'curtseying']
430	Missing values: {'Word Onset': 31, 'Word Offset': 31, 'POS': 19, 'ProsBreak': 38, '2-gram lexSurprisal': 1, '3-gram lexSurprisal': 1, '2-gram posSurprisal': 1, '3-gram posSurprisal': 1, 'CFG BU nodeCount': 6, 'CFG TD nodeCount': 6, 'MG BU nodeCount': 6, 'MG TD nodeCount': 6}
431	Data dictionary for the columns: []
432	
433	Word offsets 20.64 to 743.39 s;       freq  breaks  2gram.l  3gram.l  2gram.p  3gram.p  cfg.surp  cfg.bu  cfg.td  mg.bu  mg.td
434	min   0.00     0.0     0.00     0.00     0.00     0.00      0.00     0.0     0.0    0.0    1.0
435	max  16.96     4.0    13.31    12.56    11.88    10.48     15.91    40.0     8.0   75.0   48.0
436	
437	
438	##### CELL 14 markdown
439	The columns hold what the paper describes, under names that can be matched one to one, but there is
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 1020,
 "limit": 480
}
```

```
1020	  clitics added, regions refitted: partially_reproduced, partially_reproduced | partially_reproduced, partially_reproduced
1021	  clitics added, same regions: partially_reproduced, partially_reproduced | partially_reproduced, partially_reproduced
1022	  without sub-53: partially_reproduced, partially_reproduced | partially_reproduced, partially_reproduced
1023	  with sub-38, preprocessed here: partially_reproduced, partially_reproduced | partially_reproduced, partially_reproduced
1024	  AR(1) residuals: partially_reproduced, partially_reproduced | partially_reproduced, partially_reproduced
1025	
1026	
1027	##### CELL 35 markdown
1028	**Result: Partially reproduced.** In the adopted reading, reading (b) of the control predictors, CFG surprisal has an interval that excludes zero, with a positive coefficient, in two of six regions, LATL (+0.903) and LPTL (+0.862). It is not significant in RATL, LIFG, LIPL or LPreM. Under reading (a) it is significant in LATL, RATL, LPTL and LPreM, but negative in RATL and LPreM. No joint reading gives all six regions, and every variant, with serial correlation modelled or not, gives some.
1029	
1030	##### CELL 36 markdown
1031	### fig4-pos-ngrams-four-rois
1032	
1033	**Claim.** Taken alone with the non-syntactic predictors, the part-of-speech 2-gram and 3-gram surprisals are significant predictors in LATL, RATL, LIFG and LPTL.
1034	
1035	> Treated independently of each other, significant correlations were observed for unlexicalized 2- and 3-gram models in LATL, RATL, LIFG and LPTL.
1036	
1037	(Results, 3.2 fMRI Region of Interest Results, paragraph 1; Figure 4)
1038	
1039	##### CELL 37 code
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 1500,
 "limit": 520
}
```

```
1500	Variants, orders (a), (b), under reading (b) of the controls | under reading (a):
1501	  mid-volume sampling: not_reproduced, not_reproduced | partially_reproduced, not_reproduced
1502	  sound as RMS, same regions: not_reproduced, not_reproduced | partially_reproduced, partially_reproduced
1503	  clitics added, regions refitted: not_reproduced, not_reproduced | partially_reproduced, partially_reproduced
1504	  clitics added, same regions: not_reproduced, not_reproduced | partially_reproduced, partially_reproduced
1505	  without sub-53: not_reproduced, not_reproduced | partially_reproduced, partially_reproduced
1506	  with sub-38, preprocessed here: partially_reproduced, not_reproduced | partially_reproduced, not_reproduced
1507	  AR(1) residuals: not_reproduced, not_reproduced | not_reproduced, not_reproduced
1508	
1509	
1510	##### CELL 60 markdown
1511	**Result: Not reproduced, resting on an assumption.** In the adopted reading, with 12 timecourses, none of the three additions passes 0.0083 in LIFG: 2gram.l p = 0.032, 3gram.l 0.013 and 2gram.p 0.366 in order (a), and none does in order (b). Under reading (a), with 16 timecourses, 3gram.l passes in order (a) (p = 0.0043, negative) and just misses in order (b) (0.0085), which would be partially reproduced in order (a). With sub-38 added one passes in the adopted reading too, in order (a). So the outcome is close to the threshold and rests on few participants. No joint reading gives all three; 69.5% give some under (b) and 56.2% under (a).
1512	
1513	##### CELL 61 markdown
1514	### table1-lifg-no-hierarchical
1515	
1516	**Claim.** In LIFG, neither the CFG predictors nor the Minimalist Grammar predictors improve the fit once the n-gram models are taken into account.
1517	
1518	> but neither CFG nor MG hierarchical models led to a significant improvement in regression fits. While CFG surprisal did show a significant correlation when considered alone (see Figure 4 ), this model was not significant when variance due 
[... 501 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nb.txt",
 "offset": 2020,
 "limit": 500
}
```

```
2020	    k   359  corrected p 1.17e-07  t 5.69  at (36, -78, -14)  mostly Right_Lateral_Occipital_Cortex_inferior_division
2021	    k   232  corrected p 1.71e-05  t 6.06  at (66, -28, 16)  mostly Right_Superior_Temporal_Gyrus_posterior_division
2022	    k    90  corrected p 0.0169  t 4.80  at (-40, -70, -14)  mostly Left_Occipital_Fusiform_Gyrus
2023	    k    81  corrected p 0.0286  t 5.35  at (68, -16, 4)  mostly Right_Superior_Temporal_Gyrus_posterior_division
2024	  2gram.p - at voxel p < 0.001, 50 voxels or more: 10 clusters, largest 8 shown
2025	    k  1801  corrected p 3.33e-24  t 6.83  at (8, -36, 24)  mostly Right_Precuneous_Cortex
2026	    k   343  corrected p 2.11e-07  t 5.40  at (46, -74, 30)  mostly Right_Lateral_Occipital_Cortex_superior_division
2027	    k   300  corrected p 1.08e-06  t 5.37  at (22, 10, 66)  mostly Right_Superior_Frontal_Gyrus
2028	    k   278  corrected p 2.58e-06  t 5.10  at (-32, -88, 26)  mostly Left_Lateral_Occipital_Cortex_superior_division
2029	    k   151  corrected p 0.000672  t 5.35  at (-22, 4, 56)  mostly Left_Superior_Frontal_Gyrus
2030	    k   135  corrected p 0.00149  t 6.03  at (-30, -42, -18)  mostly Left_Temporal_Fusiform_Cortex_posterior_division
2031	    k   109  corrected p 0.00583  t 4.66  at (30, 30, 42)  mostly Right_Middle_Frontal_Gyrus
2032	    k    77  corrected p 0.0363  t 5.59  at (30, -38, -18)  mostly Right_Temporal_Fusiform_Cortex_posterior_division
2033	
2034	--- OUT
2035	    k 747 corrected p 4.67e-13 voxels in posterior temporal: left 652 right 0
2036	    k 359 corrected p 1.17e-07 voxels in posterior temporal: left 0 right 0
2037	    k 232 corrected p 1.71e-05 voxels in posterior temporal: left 0 right 156
2038	    k 90 corrected p 0.0169 voxels in posterior temporal: left 0 right 0
2039	    k 81 corrected p 0.0286 voxels in posterior temporal: left 0 right 23
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml,json,re
d=yaml.safe_load(open('brennan-2016.yaml'))
print([k for k in d]); cs=d['claims']; print(len(cs))
for c in cs: print('\n##',c.get('id'),{k:v for k,v in c.items() if k not in('id','quote','statement','source','claim')})
E
```

```
['schema_version', 'paper', 'claims', 'checks']
25

## quiz-scores-above-chance {'expected': [{'quantity': 'median quiz score of the analysed participants', 'value': 10, 'tolerance': 1, 'unit': 'correct answers of 12'}, {'quantity': 'lowest quiz score of the analysed participants', 'value': 7, 'tolerance': 0, 'unit': 'correct answers of 12'}, {'quantity': 'highest quiz score of the analysed participants', 'value': 12, 'tolerance': 0, 'unit': 'correct answers of 12'}, {'quantity': 'probability of 7 or more correct by guessing', 'value': 0.014, 'tolerance': 0.0014}], 'criterion': "Scores are correct answers out of twelve questions with four options each (Results, 3.1), over the 26 analysed participants. The probability is the upper tail of a binomial with 12 trials and success probability 1/4. The two ends of the range have no tolerance because scores are whole numbers and the participants are the paper's own. Reproduced when all four values agree. Partially reproduced when the median agrees and every score is 7 or more, but an end of the range differs."}

## table1-roi-timecourse-counts {'expected': [{'quantity': 'participants with an LATL timecourse', 'value': 23, 'tolerance': 2.3}, {'quantity': 'participants with an RATL timecourse', 'value': 22, 'tolerance': 2.2}, {'quantity': 'participants with an LIFG timecourse', 'value': 21, 'tolerance': 2.1}, {'quantity': 'participants with an LPTL timecourse', 'value': 24, 'tolerance': 2.4}, {'quantity': 'participants with an LIPL timecourse', 'value': 24, 'tolerance': 2.4}, {'quantity': 'participants with an LPreM timecourse', 'value': 24, 'tolerance': 2.4}], 'criterion': 'From Methods 2.4.3. Per participant, a region is a sphere of 10 mm radius centred on a peak of the Word Rate localizer with t of at least 2.0, and its timecourse is the mean over all voxels in the sphere. The peak must lie, with more than 50% probability in the Harvard-Oxford atlas, in the superior, middle or inferior temporal gyrus anterior to Heschl\'s 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml,json,re
r=yaml.safe_load(open('brennan-2016-01.yaml'))
rep=open('round-1-report.md').read()
tab={m[0].strip():(m[1],m[2].strip()) for m in re.findall(r'^\| ([\w-]+) \| ([^|]+) \| (.+) \|$',rep,re.M)}
for v in r['verifications'][0]['results']:
    o,t=tab[v['claim']]
    if v['reason']!=t: print(v['claim'],'\n  R:',v['reason'].replace(t,'<SAME>'))
    if v['outcome'] not in o: print('OUTDIFF',v,o)
n=json.load(open('reproduce_brennan_2016.ipynb'))
for i,c in enumerate(n['cells']):
    print(i,c['cell_type'],c.get('id'),c['metadata'], [ (o.get('metadata')) for o in c.get('outputs',[])][:1])
# notes vs conclusions
for o in r['outcomes']:
    tx=[ ''.join(c['source']) for c in n['cells'] if ''.join(c['source']).startswith('**Result:')]
    nrm=lambda s:' '.join(s.split())
    b=[t for t in tx if nrm(re.sub(r'^\*\*Result:.*?\*\*','',t)).strip()[:300] in nrm(o['notes'])]
    print(o['claim'],len(b), 'extra:' , nrm(o['notes']).replace(nrm(re.sub(r'^\*\*Result:.*?\*\*','',b[0])),'') if b else 'NONE')
    dv=o.get('deviations',[])
    print('   order-assump:',[x for x in dv if 'orders' in x], 'disagree/agree:',[x[-35:] for x in dv if x.startswith(('Assumption. For each','For each'))])
E
sed -n 40,60p README.md
```

```
fig4-mg-node-counts-four-rois 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1).
table1-latl-markov 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1).
table1-latl-mg 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1). Marked as fragile.
table1-lifg-markov 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1).
table1-lptl-cfg 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1).
table1-mg-absent-outside-left-temporal 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1). Marked as fragile.
fig5-word-rate-localizer 
  R: <SAME> Its outcome is marked as one that changes under reading (b) of point (4), which it thinks is the better-supported reading (problem 1).
whole-brain-frequency-lifg 
  R: <SAME> Marked as fragile.
0 markdown c00 {} []
1 code c01 {'execution': {'iopub.execute_input': '2026-12-31T07:30:45.585898Z', 'iopub.status.busy': '2026-12-31T07:30:45.585745Z', 'iopub.status.idle': '2026-12-31T07:30:50.399271Z', 'shell.execute_reply': '2026-12-31T07:30:50.398561Z'}} [None]
2 markdown c02 {} []
3 code c03 {'execution': {'iopub.execute_input': '2026-12-31T07:30:50.400806Z', 'iopub.status.busy': '2026-12-31T07:30:50.400664Z', 'iopub.status.idle': '2026-12-31T07:30:52.889411Z', 'shell.execute_reply': '2026-12-31T07:30:52.888781Z'}, 'tags': ['sanity', 'finding-participants']} [None]
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -iE "orthogonal|1 ?mm|sampled|liberal|robust|threshold|central sulcus|localizer" paper/*.txt | cut -c1-900 | head -50; grep -nE "^def |^    def " alice.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -iE "residuali[sz]ed against lower|lower-level cov" brennan-2016.yaml brennan-2016-01.yaml README.md nb.txt round-1-report.md; sed -n 189,192p paper/*.txt; sed -n 1,30p brennan-2016.yaml; sed -n 115,131p alice.py; sed -n 159,205p alice.py; sed -n 293,358p alice.py; sed -n 454,580p alice.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 760,855p alice.py; sed -n 872,1057p alice.py; tail -60 brennan-2016.yaml | cut -c1-600
```

```
def region_keys(roi):
    """Every reading of a region's definition (criterion of table1-roi-timecourse-counts)."""
    from itertools import product
    o = dict(loc=("full", "alone"), pick=("max",), rule50=(None,), pole=(None,), heschl=(None,), mfg=(None,))
    if roi in ("LATL", "RATL"):
        o.update(pick=("max", "pref"), rule50=("sum", "one"), pole=("pole", "nopole"), heschl=("centre", "edge"))
    elif roi == "LPTL":
        o.update(rule50=("sum", "one"), heschl=("centre", "edge"))
    elif roi == "LIFG":
        o.update(pick=("max", "pref"), rule50=("sum", "one"))
    elif roi == "LIPL":
        o.update(rule50=("sum", "one"))
    else:
        o.update(mfg=("whole", "half"))
    return [dict(zip(o, v)) for v in product(*o.values())]


def main_key(roi):
    return next(k for k in region_keys(roi) if all(v is None or v == MAIN[n] for n, v in k.items()))

[... 323 more lines not kept]
```

**Agent**

# Verifier report, round 2: brennan-2016-01

I read the outputs and code and did not re-run anything. Cell numbers are those of the current notebook.

## 1. Outcomes and assumptions

**The record has 25 outcomes: 7 reproduced, 8 partially reproduced and 10 not reproduced. I agree with all 25 as the result of the stated main reading.** They match the printed verdicts (cells 21 to 101, and cell 104) and the criteria as coded in `judge` and `judge_maps`. For `fig5-word-rate-localizer` my agreement is conditional (second bullet below).

18 outcomes carry `assumed: true`. My view of each assumption:

- **Frequency and breaks orthogonal to Word Rate, reading (b): stated and reasonable, but the support is weaker than the text says.**
  - The match to r = −0.54 also depends on dropping the clitics. With clitics added, reading (b) gives −0.031, not −0.517 (cell 24). No text says this.
  - Cell 29 in turn defends dropping clitics by "five of six values against four". That holds only under (b); under (a) it is four against four. The two choices support each other.
  - The −0.54 concerns the predictors. The six region outcomes that change do so because the localizer picks different spheres. With the same regions, the largest change in a nested p is 0.024 and in a coefficient 0.010 (cell 30). The text never says this.
- **The same assumption for `fig5-word-rate-localizer`: incompletely stated.**
  - Results 3.3, paragraph 1, says the predictors were entered "along with non-syntactic control predictors, including the language localizer Word Rate predictor after being residualized against lower-level covariates".
  - The sentence is ambiguous. If it applies to Word Rate, the map tests Word Rate's unique effect, which is what reading (a) estimates.
  - Reading (a) gives not reproduced as adopted, and reproduced at mid-volume.
  - The claims file, the notebook and the record all omit this passage, and I missed it in round 1.
- **Start-of-volume sampling:** stated and reasonable.
- **First-listed readings, and comparison order (a) where the orders disagree:** stated and reasonable. For `table1-lifg-no-hierarchical` the criterion itself fixes order (a).
- **50 voxels, and the most probable label:** stated and reasonable. See section 2 for a consequence that is not stated.
- **Sound convolved:** stated and reasonable.

The seven outcomes without the flag are acceptable. Three of them change at 3 mm (`fig5-pos-bigram-fusiform`, `whole-brain-no-cfg-mg-effects`, `whole-brain-frequency-lifg`). Cell 80 shows that all 23 batch files write 2 mm, which settles that reading.

**Claims file.** I found no misquoted value. One omission: point (4) of `fig5-word-rate-localizer` should cite the Results 3.3 sentence above.

## 2. Sentences against outputs

The numbers in the "**Result:**" conclusions, the Summary tables, the README table and the record's notes agree with the outputs, except as follows.

**Not supported**
- **Cell 12 and finding 2:** "Anyone who took the README at its word would place every event 20 s late." / "places every event 20 s late". The direction is wrong. Someone who believes ten volumes were removed subtracts 20 s from each onset, but the series starts at scan 1 (cells 11 and 15). Events are then placed 20 s too early.
- **Finding 7 (`paper_inconsistency`):** "without it no positive cluster survives correction". This is true only for the adopted sampling and sound. Under (a), cell 83 shows two surviving clusters at mid-volume, one with sound not convolved (2 mm) and one with sub-38 added. Finding 8 states the mid-volume exception.
- **README:** "One detail matters most: whether word frequency and prosodic breaks were made orthogonal". That choice changes seven outcomes. The README's next lines say serial correlation changes eight.

**Incomplete**
- **Cell 96 and its note:** "With no size limit the largest there has 13 voxels". The criterion lists "no size limit" as a reading, and it gives *partially reproduced* in the adopted model (cell 95). Mid-volume sampling also gives partially reproduced. Neither outcome is stated.
- **Cell 25 and its note:** "With clitics added to the word before, four of six agree under either reading." This omits that the frequency correlation falls to −0.031 under (b).
- **Cell 44 and its note:** "at least one MG node count" is the criterion's second reading. The first, both counts in all four regions, fails because mg.bu in LIFG is not significant (cell 43). The text does not say so.
- **Finding 3:** the 6 mm smoothing and realignment to the mean are shown in cell 16, not in the cell it names (cell 5).

**Round-1 reasons in the record.** All 25 begin with my text verbatim, and the outcomes match. Eight have added sentences that turn my † and "(fragile)" marks into prose, such as "which it thinks is the better-supported reading (problem 1)". These are accurate but are not my words.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Reading of point (4) | Resolved: (b) adopted, both readings shown, late change disclosed. The gaps in section 1 remain. |
| 2. Clitics | Resolved: regions refitted and run under both readings. The dependence of −0.52 on dropping them is not stated. |
| 3. Serial correlation | Resolved as disclosure: run under (b), eight changes tabulated. |
| 4. Labelling rule | Resolved: rule stated and thresholds printed (cell 95). |
| 5. sub-38 | Resolved: added as a variant. No adopted region outcome changes except `table1-lifg-markov`, in order (a). |
| 6. Dependence on sub-53 | Resolved: stated in the affected conclusions. |
| 7. Shares of readings | Resolved: said not to be weights of evidence. |
| 8. Scaled counts | Resolved (cell 27). |
| 9. Movement above 1 mm | Disclosed, still unexplained. |
| 10. Clock | Resolved: offset 0 for all 23, and scan lists printed. |
| 11. SPM8 default | Resolved. |
| 12. Contiguity preference | Disclosed, not implemented. |

**What remains that bears on a conclusion**
1. Quote the Results 3.3 sentence in `fig5-word-rate-localizer`, and weigh it against reading (b).
2. State that the −0.54 match needs both reading (b) and dropped clitics.
3. State that the six region changes come only from where the localizer puts the regions. Outcomes for the "Word Rate alone" localizer, which Methods 2.4.3 literally names, are pooled into the shares and not shown separately.
4. State the partially reproduced outcome of the "no size limit" reading in cell 96.
5. Eight region outcomes change with serial correlation modelled, including `table1-latl-markov` and `table1-latl-mg`. This is disclosed, but those outcomes are not firm.

Correcting "20 s late" and finding 7 does not change an outcome.

## 4. Findings rated `critical`

**Finding 1, sub-53 preprocessed image damaged (`finding-sub53-damaged`, cell 9)**
- **Shown: yes.**
  - The MD5 matches, the gzip CRC check fails, and the stream is 600 bytes too long.
  - nibabel opens the file without an error.
  - Correlation with volume 5 is 0.034 to 0.422 for volumes 11 to 14, and about 0.46 at volumes 15, 20, 100 and 371.
  - Counted from the end of the file, the sampled volumes from 15 to 371 correlate at 0.999 to 1.0.
- **Versions:** the same file key is printed for all five snapshots, 1.0.0 to 1.0.4. No `fixed_in` is given, which is consistent.
- **Rating: `critical` is right.** A strict gzip check does reveal the damage, so it is not wholly hidden. But the usual reader returns a full-size series without an error, with most volumes displaced.

**Finding 11, sub-38 raw image reversed front to back (`finding-sub38-reversed`, cell 7)**
- **Shown: yes for the mismatch.**
  - Mutual information with the T1 is 0.033 as deposited, 0.217 with front and back reversed, and 0.179 with both axes reversed.
  - The other 25 participants all fit better as deposited.
  - A left-right reversal lowers the fit in all six others tested.
- **Not directly shown:** that the functional image is the wrong one and not the T1. The test only compares the two. Comparing each with the template would settle it.
- **Versions:** the same functional file key is printed for all five snapshots. The fit itself was run on 1.0.4 only, which suffices for the functional image. The T1's key is not printed for the other versions. No `fixed_in` is given.
- **Rating: `critical` is right.** The printed header directions give no warning, and a rigid fit that trusts them fails. A visual check of the registration would reveal it.

No other finding is rated `critical`, and I would not raise any of the others to it.

## End of run

21 turns, 2 minutes, $1.98 at API prices, result: success.
