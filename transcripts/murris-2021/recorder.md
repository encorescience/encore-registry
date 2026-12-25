# murris-2021 · recorder · run 51690134658

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py murris-2021; ls -la transcripts/murris-2021 summaries | head -40; wc attempts/murris-2021-01.yaml claims/murris-2021.yaml; grep -n -B5 -A25 2WE9 targets/dandisets.json
```

```
<persisted-output>
Output too large (41.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5afda2df-d38f-43f3-816f-9013c3479cd3/tool-results/bzcwheb51.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/murris-2021.yaml; for f in $(ls transcripts/murris-2021/*-report.md); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (113.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5afda2df-d38f-43f3-816f-9013c3479cd3/tool-results/b999f2ey3.txt

Preview (first 2KB):
# Claims for Murris, Arsenault, Raman, Vogels & Vanduffel (2021), Neuron 109:1381-1395,
# "Electrical stimulation of the macaque ventral tegmental area drives category-selective
# learning without attention", doi:10.1016/j.neuron.2021.02.013, on EBRAINS dataset 2WE9-RYF
# (doi:10.25493/2WE9-RYF).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record (PDF supplied by a person, text extracted with PyMuPDF), with
# its Results, figure legends and STAR Methods, and the supplement (Figures S1 to S6, Tables S1
# to S6). The second supplement PDF holds the article and the same supplement again; a line by
# line comparison of the texts found nothing new in it. Videos S1 and S2 are not under paper/; no
# claim rests on them. The first reader could not render the PDF and read the figures by their
# legends only; the check of 2026-12-22 rendered Figures 1 to 6 and S2 to S6 and used what they show.
# In the main text a minus sign prints as an unreadable glyph and a multiplication sign as "3".
# Minus signs of model estimates were confirmed from Table S3, which prints them; those of the
# Table 1 coordinates and the Figure 4B positions are read from the glyph alone. Quotes are cut
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/murris-2021-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: murris-2021-01
3	datasets:
4	- archive: ebrains
5	  id: 2we9-ryf
6	  version: v1
7	  doi: 10.25493/2WE9-RYF
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2021.02.013
10	date: '2026-12-22'
11	entry: murris-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1312 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5afda2df-d38f-43f3-816f-9013c3479cd3/tool-results/bzcwheb51.txt); wc -c $f; head -c 24000 $f
```

```
42406 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5afda2df-d38f-43f3-816f-9013c3479cd3/tool-results/bzcwheb51.txt
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5afda2df-d38f-43f3-816f-9013c3479cd3/tool-results/bzcwheb51.txt); tail -c +24001 $f
```

```
ecause the CO2 shrimp at 20 min are
not in the deposit. Body size, seawater chemistry, mean depth and ERG amplitude
attenuation are blocked. The transcriptomic claims were tested on the authors'
saved DESeq2 and GSEA objects in `Squid.RData`, not re-run, as R,
clusterProfiler and the authors' AnnotationForge database were not available,
so they show agreement with the authors' saved results; a new cell confirmed
that the saved DESeq2 fits use the deposited counts. `fig4a-pca` gives PC1 35.0%
and PC2 15.0%, but chronic-OA lies within the range of the control samples on
PC2 (reproduced if spread means their SD), `rnaseq-assembly` lacks the mapping
rate, and `optic-lobe-no-ion-regulation` fails on three up-regulated chronic-OA
ion transport terms. The only outside input is the TSA record's sequence count.
Two questions to a reader, on the 36 sets of Figure 4B and the heatmap counts of
Figure 4F to 4H, were answered before round 1 by adding the readings of the
deposited script to the criteria, and both claims moved from partially
reproduced to reproduced. Round 1 found that the GSEA claims were not an
independent recomputation, that the shrimp two-way ANOVA took a copied column as
data, that the fig4a outcome hinged on the undefined spread and that the fig2g
test and its variant were in the wrong order; in reply a batch-coding bug in
reading (b) of fig4a was found and fixed, and three questions went to a reader
in `questions/allen-2026.yaml` (FFT rounding in fig3c, the spread in fig4a and
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/murris-2021; cat transcripts/murris-2021/author-report.md
```

```
total 1012
drwxr-xr-x   2 runner runner   4096 Dec 24 23:58 .
drwxr-xr-x 503 runner runner  20480 Dec 24 23:58 ..
-rw-r--r--   1 runner runner   5935 Dec 24 23:58 author-report.md
-rw-r--r--   1 runner runner   2776 Dec 24 23:58 author-revise-1-report.md
-rw-r--r--   1 runner runner 172857 Dec 24 23:58 author-revise-1.md
-rw-r--r--   1 runner runner   2733 Dec 24 23:58 author-revise-2-report.md
-rw-r--r--   1 runner runner 151102 Dec 24 23:58 author-revise-2.md
-rw-r--r--   1 runner runner 405990 Dec 24 23:58 author.md
-rw-r--r--   1 runner runner   3553 Dec 24 23:58 claims-check-report.md
-rw-r--r--   1 runner runner  30143 Dec 24 23:58 claims-check.md
-rw-r--r--   1 runner runner   3015 Dec 24 23:58 claims-report.md
-rw-r--r--   1 runner runner  89485 Dec 24 23:58 claims.md
-rw-r--r--   1 runner runner  12613 Dec 24 23:58 verifier-1-report.md
-rw-r--r--   1 runner runner  54162 Dec 24 23:58 verifier-1.md
-rw-r--r--   1 runner runner   9922 Dec 24 23:58 verifier-2-report.md
-rw-r--r--   1 runner runner  38834 Dec 24 23:58 verifier-2.md
The Murris 2021 attempt is finished. Of 37 claims, 31 are reproduced, 1 partially reproduced, 1 not reproduced and 4 blocked. All three notebooks pass in the clean environment, `check` gives 0 errors, and the handover is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/murris-2021; for f in $(ls *-report.md | grep -v '^author-report'); do echo "== $f"; wc -c $f; done; cat verifier-2-report.md | head -c 25000
```

```
== author-revise-1-report.md
2776 author-revise-1-report.md
== author-revise-2-report.md
2733 author-revise-2-report.md
== claims-check-report.md
3553 claims-check-report.md
== claims-report.md
3015 claims-report.md
== verifier-1-report.md
12613 verifier-1-report.md
== verifier-2-report.md
9922 verifier-2-report.md
# Verifier report, round 2: murris-2021-01

Counts from the claims file and attempt record: 37 claims and 37 outcomes. These are 32 reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked. Cell indices are 0-based and belong to `reproduce_murris_2021.ipynb` unless another notebook is named. I read the code, the printed outputs and two of the figures. I did not re-run anything or open the dataset. `docs/protocol.md` is not in the directory, so I could not check the rules the record attributes to it.

## 1. Outcomes and assumptions

I agree with all 37 stated outcomes. Those that need comment are below.

[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "^ *- id:|statement:|role|central|display|source:" claims/murris-2021.yaml | cut -c1-400 | head -c 28000
```

```
grep: claims/murris-2021.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  for r in author-revise-1 author-revise-2 claims claims-check; do echo "== $r"; cat transcripts/murris-2021/$r-report.md; done; grep -n -i -B12 -A25 2we9 targets/dandisets.json | cut -c1-600 | head -90; cat summaries/README.md; for f in arsenault-2019-01 allen-2026-01 alonso-2020-01 athalye-2023-01; do echo "== $f"; cat summaries/$f.md; done; grep -n -i -A12 "with_inputs\|Order\|column" tools/readme_row.py | head -60
```

```
== author-revise-1
I've revised `murris-2021-01` for all 11 points in the round-1 report. The final clean run passed all four notebooks, the entry check gives 0 errors and the handover is built. Nothing is committed.

The record now has 32 claims reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| figs5-pixel-svm | not reproduced | reproduced | My code summed the image samples as 8-bit integers, which wrapped around and gave dark, speckled faces. At 5% SNR (native size), faces now reach 99.9% and bodies 96.5 to 98.0%, under every reading. |
| tables6-no-tsnr-asymmetry | blocked | not reproduced, on assumptions | I ran both readings on all 203 raw runs. Every version finds a hemisphere difference in at least two of the four tests. |

- **Reason changed only:** the two Figure 4B claims stay blocked, now as `data_missing`.
- **Assumption dropped:** figs5-alexnet-svm stays reproduced and no longer rests on an assumption, because all its readings pass on the corrected images.

## Disagreement kept
The verifier would call fig3b-dprime-snr2-rvf partially reproduced. I kept it as reproduced because the protocol takes the outcome from the claim's own seed. With 100,000 simulations the lower bound is zero within noise, and the record says so.

## Added or corrected
- **New outputs:**
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 20,420p claims/murris-2021.yaml
```

```
# Code read: none. The paper says the scripts that generate the main figures and statistical
# outcomes are "available in the same online repository" as the data (EBRAINS 2WE9-RYF), and the
# reader does not open the dataset's files. They may settle details named as open below (the
# handling of hit rates of 0 and 1, the random-effects structure, the scope of the bins, the
# labels of Table S5, the type of bootstrap). The author should read them and record what they fix.
#
# The dataset's archive title is "Stimulation of the ventral tegmental area in macaques drives
# category-selective learning in the absence of attention"; its description is close to the
# paper's abstract and covers the behavior and the fMRI. Title and description were read from
# the DOI's DataCite record, as the archive page did not answer. The paper calls the deposit "the
# behavioral and functional datasets" and says raw data can be had on request, so what is
# deposited may be processed data; that is the author's to find.
#
# Data the paper used, as it reports them. Two adult male rhesus monkeys (M1, about 6.5 kg, 7
# years; M2, about 8.5 kg, 8 years; Table S6 calls them D and T, and its run counts match M1 to D
# and M2 to T), each with a 34-wire micro-brush array in the right VTA. VTA-EM was 200 ms at 100
# Hz, starting at cue offset; bipolar in M1, unipolar in M2.
# - Profile task: report the left or right orientation of a face or body by saccade; cue at 3
#   degrees in the lower left (LVF) or lower right (RVF) visual field, for 100 ms (M1) or 150 ms
#   (M2), in 60 Hz noise. Six SNR levels, called 0 to 5: faces 0, 5, 10, 15, 25, 50%; bodies 0, 7,
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -nE "^ *- id:|^ *source:|location:|^ *data:|abstract" claims/murris-2021.yaml | cut -c1-300; cat transcripts/murris-2021/verifier-1-report.md | head -c 13000
```

```
28:# paper's abstract and covers the behavior and the fMRI. Title and description were read from
118:- id: fig1d-parathreshold-snr
121:  source: Results, Establishing parathreshold cue parameters, last paragraph; Figure 1D
148:- id: threshold-snr-interference-m1
151:  source: Results, Establishing parathreshold cue parameters, last paragraph
171:- id: fig1e-high-snr-cue-effect
174:  source: Results, Attention was not oriented toward irrelevant cues, paragraph 3; Figure 1E, right;
199:- id: fig1e-parathreshold-duration-effect
203:  source: Results, Attention was not oriented toward irrelevant cues, paragraph 3; Figure 1E, left;
233:- id: fig1e-parathreshold-no-cue-effect
235:  source: Results, Attention was not oriented toward irrelevant cues, paragraph 3; Figure 1E, left;
248:- id: fig2c-duration-effect
251:  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
286:- id: fig2c-no-cue-effect
289:  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
312:- id: fig2c-no-visual-field-effect
315:  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
332:- id: fig2d-association-no-condition-difference
335:  source: Results, Attention is not oriented toward cues before, during, and after VTA-EM association
350:- id: fig2d-no-hemifield-effect
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        s=json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}).lower()+p.lower()
        if any(x in s for x in('2we9','murris','87a63af5')): print(p,json.dumps(o)[:2500]); return
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
print(type(d), str(d)[:600])
E
grep -ril "2we9\|murris" targets docs/agents questions | head; git status --short
grep -n "catalystneuro" docs/agents/recorder.md
for i in fig3a-dprime-general fig4a-increased fig4a-decreased figs6a fig4b-right fig4b-left fig5b fig5c tables4-right tables6 fig6-plast figs5-pixel figs5-monkeys fig3d-criterion-bias fig3c-rt-inter fig3b-dprime-snr5; do grep -A5 "^- id: $i" claims/murris-2021.yaml; done
```

```
<class 'dict'> {'schema_version': 1, 'generated': '2026-12-21T00:16:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral appro
targets/ebrains_choices.yaml
targets/ebrains.json
questions/murris-2021.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
3:1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
5:   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
- id: fig3a-dprime-general-improvement
  statement: Sensitivity also improved after association at SNR levels 2 to 4 without selectivity fo
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/murris-2021-01.md <<'E'
# murris-2021, Murris et al. 2021

29 claims reproduced on the dataset, one partially, one not reproduced and
three blocked, all three for missing data; the three claims that also use
outside inputs (`with_inputs`: `fig6-plasticity-location-differs`,
`figs5-alexnet-svm` and `figs5-monkeys-below-classifiers`) are counted apart,
all reproduced. Four outcomes rest on an assumption:
`fig4a-increased-categorical-response` on p < 0.005 for the group map,
`figs6a-conjunction` on a one-sided p, `fig6-plasticity-location-differs` on
p < 0.0025 being the joint p of two monkeys, and `tables6-no-tsnr-asymmetry` on
a definition of temporal SNR (tSNR) the paper does not give. The first
verification round agreed with 35 of the 37 outcomes and gave
`fig3b-dprime-snr2-rvf` as partially reproduced where the record had
reproduced, and `figs5-pixel-svm` as blocked, for wrongly rebuilt images, where
it had not reproduced. The author kept the first and corrected the images,
which changed the second to reproduced. The second round agreed with all 37,
and nothing was proposed after it, so there was no third round. It pins version
v1. The paper, Murris, Arsenault, Raman, Vogels and Vanduffel, "Electrical
stimulation of the macaque ventral tegmental area drives category-selective
learning without attention" (Neuron 109:1381-1395), pairs task-irrelevant faces
or bodies near threshold with stimulation of the ventral tegmental area (VTA-EM)
in two monkeys, and reports better profile discrimination for the paired
category without attention to the cues, and fMRI changes in visual and other
regions. The claims were written from the version of record and its supplement;
the authors' scripts, deposited with the data, were read by the author and
settled the random effects and the run lists. The behavioral claims reproduce,
often with the paper's values: the gain in d-prime for the paired category at
the highest SNR is 0.408 (paper 0.41), 0.516 in M1 and 0.284 in M2, and color
task performance does not differ between association trials with and without
VTA-EM (p = 0.80). `fig3b-dprime-snr2-rvf` is borderline, as its interval
excludes zero under two of five seeds. The two whole-brain claims of Figure 4A,
the conjunction and Figure 6 were tested on the authors' own t and p maps, so
they confirm the maps and not the analysis behind them; under the Methods'
p < 0.002 the V1 cluster of Figure 4A is absent, and a two-sided p leaves six of
the eight conjunction peaks. The patch claims of Figure 5 reproduce from the
deposited patch means. `tables4-right-patches-more-affected` is partial because
4 left patches increase where the paper has 5, and it would be reproduced with
the bootstrap of the authors' scripts, which resamples rows; with that bootstrap
`tables4-no-categorical-change-in-patches` would not reproduce under the claim's
own seed. `tables6-no-tsnr-asymmetry` moved from blocked to not reproduced in
the first revision, when both readings were run on all 203 raw runs: every
combination has p < 0.05 in at least two of the four tests. The record says the
failure may come from the substitute preprocessing. The blocked claims are the
two on positions along the temporal lobe (Figure 4B) and the M1 interference
test at the 70% threshold SNR. Round 1 found the image fault, a sum of 8-bit
integers that wrapped around, and that trial results were cited without
numbers. Round 2 found sentences the outputs did not support, among them that a
variant added seven tests where it adds four, and asked for a tSNR run with
drift removed, which was added and changed nothing. Questions went to a reader
in `questions/murris-2021.yaml` on the cue coding of Table S2, the model of
Table S3 and the type of bootstrap. The first three notebooks took 10, 20 and 42
minutes. In the second revision the full run hit the two-hour limit on a single
command after four of the five notebooks, so `tsnr.ipynb` was run separately,
and the main AlexNet notebook took 59 minutes.

In M1 two pairs of patches hold the same betas in every run and condition, the
left face patches al and mf, whose mask files are also identical, and the right
object patches mf and ml, whose masks share no voxel, so one patch of each pair
does not have its own data (critical); taken as given, they change the count of
right patches with an increased visual response from 10 of 22 to 11 of 23 and
the paired network's estimate from 0.557 to 0.520. The betas per run and voxel,
the maps of each monkey after association, the group map of the localizer, the
realigned images and the transformations to D99 are not deposited, which blocks
Figure 4B (major). The interference test of M1 at the 70% threshold SNR is
missing, and the files of the Figure 1E test do not say which SNR a run used
(major). The folder for the behavior in the scanner holds 69 files that are byte
for byte those of the sessions outside it, and 319 of their 339 runs have VTA-EM
trials, which the fMRI runs did not (major). The table the scripts of Figure 5
read has an empty beta column in all 18,240 rows, though the uncleaned table
next to it has the values (major). Four files among the interference tests are
association sessions, and one of them, m2_20180803, is included in the script of
Figure 2C and Table S2 (major). The cluster files behind Table 1 have no stated
threshold, and most sizes are those of p < 0.003 and p < 0.07, which the paper
does not give (major). The classifier images and full base images are not
deposited, and the samples cover 93% (faces) and 95% (bodies) of the silhouette
pixels (major). A group t map is a text file that reads like a history of shell
commands, which the owner may want to remove; all 203 raw fMRI runs have 450
volumes where the Methods give 500, and one is compressed twice; the Figure 1E
files date from October 29 to November 30, 2018, after the first association
session of June 25, where the paper presents the test as made before the main
experiment; and the SNR test's run counts differ from the paper's (all minor).
In the paper, the files settle four points on which it disagrees with itself:
the numbers of fMRI runs, the run counts of the two Figure 1E tests, the pairing
order of Figure 2B and which network has the larger estimate in Figure 5B. Five
questions are put to the paper's authors: the map thresholds with the sidedness
of p and the type of conjunction, how the classifier images, folds and AlexNet
responses were made, how tSNR was defined, which bootstrap was used, and which
models give the two printed visual field F values.

The author's points on the protocol: the file address in
`docs/archives/ebrains.md` returns 404 for this dataset, and dropping `v1.0/`
from the name and starting the path with `%2F` worked; the entry check rejects
`Image.open` as reading a figure when the files are the dataset's stimuli, and
PIL's parser was used instead, which the author asks to have confirmed or
exempted; it does not say how to treat claims when only the authors' result maps
are deposited, and the maps were tested with that limit stated; it does not say
whether a reading settled by the authors' scripts is an assumption, and it was
treated as a cited detail; "Count each recording once" conflicts with Table S4,
which lists one copied pair once and the other twice, and the table was followed
with the other count shown; five seeds do not fit the time limit for heavy
computations, and fewer noise instances were used for the other seeds of AlexNet
Model II; it does not say how to report a trial that failed its own validation,
and the fMRI trial was described without numbers; and any text edit forces a
full re-run, 72 minutes here.
E
cat > summaries/murris-2021-01.md <<'E'
Most of the paper's main findings hold up in this data, though the whole-brain fMRI changes could be checked only on the authors' own statistical maps. After faces or bodies were paired with ventral tegmental stimulation, both monkeys discriminated the paired category better at the highest signal-to-noise ratio, and color task performance gave no sign that the cues drew attention. Visual responses in category-selective patches rose more in the right hemisphere, the side of the electrodes. Where along the temporal lobe the category response changed could not be tested, as the voxelwise response estimates are not deposited. A supplementary control, equal temporal signal-to-noise in both hemispheres, did not reproduce, perhaps because the original preprocessing had to be substituted.
E
wc -w summaries/murris-2021-01.md; awk 'length>80' docs/pilot-notes/murris-2021-01.md; grep -niE "rather|—|\*\*" docs/pilot-notes/murris-2021-01.md summaries/murris-2021-01.md; sed -n 1,200p questions/murris-2021.yaml | grep -nE "claim|question" | cut -c1-200; git status --short docs summaries
```

```
118 summaries/murris-2021-01.md
1:# Questions from attempt murris-2021-01 (author-revise-1 and author-revise-2, 2026-12-22) about claims/murris-2021.yaml, asked
2:# under docs/protocol.md, "Hand over for verification". The claims are tested as the claims file has them.
4:questions:
5:- claim: fig2c-no-cue-effect
7:  question: The criterion codes the cue factor as face, body or none, from the Methods, and shows paired,
18:- claim: tables3-lvf-sensitivity
20:  question: The criterion fits d-prime on visual field, the field paired with VTA-EM and pairing, the
32:- claim: tables4-no-categorical-change-in-patches
34:  question: The criterion uses a parametric bootstrap, since the paper does not state the type for the linear
36:    bootstrap, as the header of the claims file asks the author to record what the scripts fix?
40:  why: Raised by the round-2 verifier. With resampled rows and the claim's own seed one of the 45 intervals excludes
43:- claim: tables4-right-patches-more-affected
45:  question: The criterion takes the bootstrap of tables4-no-categorical-change-in-patches, which is parametric. Should
50:    claim's own seed.
?? docs/pilot-notes/murris-2021-01.md
?? summaries/murris-2021-01.md
```

**Agent calls Bash**

```bash
sed -i 's/both monkeys discriminated the paired category better at the highest/both monkeys improved more on the paired category at the highest/' summaries/murris-2021-01.md
python - <<'E'
p='docs/pilot-notes/murris-2021-01.md'
s=open(p).read()
a="""The folder for the behavior in the scanner holds 69 files that are byte
for byte those of the sessions outside it, and 319"""
assert a in s
s=s.replace(a,"""The folder for the behavior in the scanner holds 69 files that are byte
for byte those of `data_all_sessions`, and 319""")
open(p,'w').write(s)
E
wc -w summaries/murris-2021-01.md; cat docs/pilot-notes/murris-2021-01.md summaries/murris-2021-01.md
```

```
119 summaries/murris-2021-01.md
# murris-2021, Murris et al. 2021

29 claims reproduced on the dataset, one partially, one not reproduced and
three blocked, all three for missing data; the three claims that also use
outside inputs (`with_inputs`: `fig6-plasticity-location-differs`,
`figs5-alexnet-svm` and `figs5-monkeys-below-classifiers`) are counted apart,
all reproduced. Four outcomes rest on an assumption:
`fig4a-increased-categorical-response` on p < 0.005 for the group map,
`figs6a-conjunction` on a one-sided p, `fig6-plasticity-location-differs` on
p < 0.0025 being the joint p of two monkeys, and `tables6-no-tsnr-asymmetry` on
a definition of temporal SNR (tSNR) the paper does not give. The first
verification round agreed with 35 of the 37 outcomes and gave
`fig3b-dprime-snr2-rvf` as partially reproduced where the record had
reproduced, and `figs5-pixel-svm` as blocked, for wrongly rebuilt images, where
it had not reproduced. The author kept the first and corrected the images,
which changed the second to reproduced. The second round agreed with all 37,
and nothing was proposed after it, so there was no third round. It pins version
v1. The paper, Murris, Arsenault, Raman, Vogels and Vanduffel, "Electrical
stimulation of the macaque ventral tegmental area drives category-selective
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/murris-2021-01.md'
s=open(p).read()
a="""Round 1 found the image fault, a sum of 8-bit
integers that wrapped around, and that trial results were cited without
numbers. Round"""
assert a in s
s=s.replace(a,"""Round 1 found the image fault, which the
author traced to a sum of 8-bit integers that wrapped around, and that trial
results were cited without numbers. Round""")
open(p,'w').write(s)
E
git status --short docs summaries
```

```
?? docs/pilot-notes/murris-2021-01.md
?? summaries/murris-2021-01.md
```

**Agent**

# murris-2021, Murris et al. 2021

29 claims reproduced on the dataset, one partially, one not reproduced and three blocked, all three for missing data; the three claims that also use outside inputs (`with_inputs`: `fig6-plasticity-location-differs`, `figs5-alexnet-svm` and `figs5-monkeys-below-classifiers`) are counted apart, all reproduced. Four outcomes rest on an assumption: `fig4a-increased-categorical-response` on p < 0.005 for the group map, `figs6a-conjunction` on a one-sided p, `fig6-plasticity-location-differs` on p < 0.0025 being the joint p of two monkeys, and `tables6-no-tsnr-asymmetry` on a definition of temporal SNR (tSNR) the paper does not give. The first verification round agreed with 35 of the 37 outcomes and gave `fig3b-dprime-snr2-rvf` as partially reproduced where the record had reproduced, and `figs5-pixel-svm` as blocked, for wrongly rebuilt images, where it had not reproduced. The author kept the first and corrected the images, which changed the second to reproduced. The second round agreed with all 37, and nothing was proposed after it, so there was no third round. It pins version v1. The paper, Murris, Arsenault, Raman, Vogels and Vanduffel, "Electrical stimulation of the macaque ventral tegmental area drives category-selective learning without attention" (Neuron 109:1381-1395), pairs task-irrelevant faces or bodies near threshold with stimulation of the ventral tegmental area (VTA-EM) in two monkeys, and reports better profile discrimination for the paired category without attention to the cues, and fMRI changes in visual and other regions. The claims were written from the version of record and its supplement; the authors' scripts, deposited with the data, were read by the author and settled the random effects and the run lists. The behavioral claims reproduce, often with the paper's values: the gain in d-prime for the paired category at the highest SNR is 0.408 (paper 0.41), 0.516 in M1 and 0.284 in M2, and color task performance does not differ between association trials with and without VTA-EM (p = 0.80). `fig3b-dprime-snr2-rvf` is borderline, as its interval excludes zero under two of five seeds. The two whole-brain claims of Figure 4A, the conjunction and Figure 6 were tested on the authors' own t and p maps, so they confirm the maps and not the analysis behind them; under the Methods' p < 0.002 the V1 cluster of Figure 4A is absent, and a two-sided p leaves six of the eight conjunction peaks. The patch claims of Figure 5 reproduce from the deposited patch means. `tables4-right-patches-more-affected` is partial because 4 left patches increase where the paper has 5, and it would be reproduced with the bootstrap of the authors' scripts, which resamples rows; with that bootstrap `tables4-no-categorical-change-in-patches` would not reproduce under the claim's own seed. `tables6-no-tsnr-asymmetry` moved from blocked to not reproduced in the first revision, when both readings were run on all 203 raw runs: every combination has p < 0.05 in at least two of the four tests. The record says the failure may come from the substitute preprocessing. The blocked claims are the two on positions along the temporal lobe (Figure 4B) and the M1 interference test at the 70% threshold SNR. Round 1 found the image fault, which the author traced to a sum of 8-bit integers that wrapped around, and that trial results were cited without numbers. Round 2 found sentences the outputs did not support, among them that a variant added seven tests where it adds four, and asked for a tSNR run with drift removed, which was added and changed nothing. Questions went to a reader in `questions/murris-2021.yaml` on the cue coding of Table S2, the model of Table S3 and the type of bootstrap. The first three notebooks took 10, 20 and 42 minutes. In the second revision the full run hit the two-hour limit on a single command after four of the five notebooks, so `tsnr.ipynb` was run separately, and the main AlexNet notebook took 59 minutes.

In M1 two pairs of patches hold the same betas in every run and condition, the left face patches al and mf, whose mask files are also identical, and the right object patches mf and ml, whose masks share no voxel, so one patch of each pair does not have its own data (critical); taken as given, they change the count of right patches with an increased visual response from 10 of 22 to 11 of 23 and the paired network's estimate from 0.557 to 0.520. The betas per run and voxel, the maps of each monkey after association, the group map of the localizer, the realigned images and the transformations to D99 are not deposited, which blocks Figure 4B (major). The interference test of M1 at the 70% threshold SNR is missing, and the files of the Figure 1E test do not say which SNR a run used (major). The folder for the behavior in the scanner holds 69 files that are byte for byte those of `data_all_sessions`, and 319 of their 339 runs have VTA-EM trials, which the fMRI runs did not (major). The table the scripts of Figure 5 read has an empty beta column in all 18,240 rows, though the uncleaned table next to it has the values (major). Four files among the interference tests are association sessions, and one of them, m2_20180803, is included in the script of Figure 2C and Table S2 (major). The cluster files behind Table 1 have no stated threshold, and most sizes are those of p < 0.003 and p < 0.07, which the paper does not give (major). The classifier images and full base images are not deposited, and the samples cover 93% (faces) and 95% (bodies) of the silhouette pixels (major). A group t map is a text file that reads like a history of shell commands, which the owner may want to remove; all 203 raw fMRI runs have 450 volumes where the Methods give 500, and one is compressed twice; the Figure 1E files date from October 29 to November 30, 2018, after the first association session of June 25, where the paper presents the test as made before the main experiment; and the SNR test's run counts differ from the paper's (all minor). In the paper, the files settle four points on which it disagrees with itself: the numbers of fMRI runs, the run counts of the two Figure 1E tests, the pairing order of Figure 2B and which network has the larger estimate in Figure 5B. Five questions are put to the paper's authors: the map thresholds with the sidedness of p and the type of conjunction, how the classifier images, folds and AlexNet responses were made, how tSNR was defined, which bootstrap was used, and which models give the two printed visual field F values.

The author's points on the protocol: the file address in `docs/archives/ebrains.md` returns 404 for this dataset, and dropping `v1.0/` from the name and starting the path with `%2F` worked; the entry check rejects `Image.open` as reading a figure when the files are the dataset's stimuli, and PIL's parser was used instead, which the author asks to have confirmed or exempted; it does not say how to treat claims when only the authors' result maps are deposited, and the maps were tested with that limit stated; it does not say whether a reading settled by the authors' scripts is an assumption, and it was treated as a cited detail; "Count each recording once" conflicts with Table S4, which lists one copied pair once and the other twice, and the table was followed with the other count shown; five seeds do not fit the time limit for heavy computations, and fewer noise instances were used for the other seeds of AlexNet Model II; it does not say how to report a trial that failed its own validation, and the fMRI trial was described without numbers; and any text edit forces a full re-run, 72 minutes here.

---

Most of the paper's main findings hold up in this data, though the whole-brain fMRI changes could be checked only on the authors' own statistical maps. After faces or bodies were paired with ventral tegmental stimulation, both monkeys improved more on the paired category at the highest signal-to-noise ratio, and color task performance gave no sign that the cues drew attention. Visual responses in category-selective patches rose more in the right hemisphere, the side of the electrodes. Where along the temporal lobe the category response changed could not be tested, as the voxelwise response estimates are not deposited. A supplementary control, equal temporal signal-to-noise in both hemispheres, did not reproduce, perhaps because the original preprocessing had to be substituted.

---

`targets/dandisets.json` has no entry for this EBRAINS dataset, so there was no `catalystneuro` field to read and the notes say nothing about a conversion.

## End of run

16 turns, 1 minutes, $1.28 at API prices, result: success.
