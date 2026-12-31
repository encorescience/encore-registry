# gurunandan-2020 · recorder · run 52992249981

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; ls -t summaries | head -4; ls transcripts/gurunandan-2020; python tools/readme_row.py gurunandan-2020; wc -c attempts/gurunandan-2020-01.yaml claims/gurunandan-2020.yaml transcripts/gurunandan-2020/*.md; grep -n -A25 -B5 'ds003545\|ds003542' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/gurunandan-2020-01.yaml
```

**Agent calls Bash**

```bash
cat claims/gurunandan-2020.yaml
```

**Agent calls Bash**

```bash
cat transcripts/gurunandan-2020/author-report.md
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98dbc0b9-ab6d-478c-bf04-d578fb038b8d/tool-results/bkl70ru0t.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
The attempt on gurunandan-2020 is finished and handed over: 18 claims reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. The entry passes its checks and ran from a clean environment, and I have not verified my own work. One data problem matters most: the after-training English scores in ds003545 look corrupted.

## 1. Outcomes

An asterisk marks an outcome that depends on which laterality indices (LIs) are left out or which subjects are used (`assumed: true`, 10 claims).

| Claim | Outcome |
|---|---|
| exp1-ln-proficiency | Reproduced (52.67 and 88.13) |
| exp1-groups-matched | Reproduced; IQ is not in the data |
| exp2-ln-proficiency | Not reproduced (58.00 to 60.84, p = 0.32); the scores look faulty |
| exp1-accuracy-interaction, exp2-accuracy-language-modality | Reproduced |
| exp1-rt-language, exp2-rt-training, exp1-fluency-interaction, exp2-fluency-language | Blocked, `data_missing` |
| fig2a-modality-differences* | Partial; reading against speech p = 0.077 |
| fig2b-modality-differences | Reproduced; printed W values matched exactly |
| fig2a-comprehension-variable-production-left* | Not reproduced; the range falls short of the bounds |
| fig2b-comprehension-variable-production-left* | Reproduced |
| l1-laterality-differs-between-experiments | Reproduced |
| fig3a-l1-ln-correlation-reverses | Reproduced |
| fig3b-l1-ln-correlation-reverses* | Not reproduced; production r is -0.07 after training |
[... 49 more lines not kept]
```

```
<persisted-output>
Output too large (62.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98dbc0b9-ab6d-478c-bf04-d578fb038b8d/tool-results/b8n9hl9wm.txt

Preview (first 2KB):
schema_version: 3
id: gurunandan-2020-01
datasets:
- archive: openneuro
  id: ds003545
  version: 1.0.0
  doi: 10.18112/openneuro.ds003545.v1.0.0
  relation: primary
- archive: openneuro
  id: ds003542
  version: 1.0.0
  doi: 10.18112/openneuro.ds003542.v1.0.0
  relation: primary
paper: doi:10.1523/jneurosci.0851-20.2020
date: '2026-12-31'
entry: gurunandan-2020
[... 38 more lines not kept]
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98dbc0b9-ab6d-478c-bf04-d578fb038b8d/tool-results/bbjsc65c4.txt

Preview (first 2KB):
# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
# OPENNEURO:ds003545 (Experiment II).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
#
# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
#
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98dbc0b9-ab6d-478c-bf04-d578fb038b8d/tool-results/bkl70ru0t.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 531 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/gurunandan-2020-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: gurunandan-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds003545
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds003545.v1.0.0
8	  relation: primary
9	- archive: openneuro
10	  id: ds003542
11	  version: 1.0.0
12	  doi: 10.18112/openneuro.ds003542.v1.0.0
13	  relation: primary
14	paper: doi:10.1523/jneurosci.0851-20.2020
15	date: '2026-12-31'
16	entry: gurunandan-2020
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 1029 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gurunandan-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
2	# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
3	# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
4	# OPENNEURO:ds003545 (Experiment II).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
6	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
7	#
8	# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
9	# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
10	# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
11	# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
12	# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
13	# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
14	#
15	# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
16	#
17	# Datasets. The titles and archive descriptions only were read. ds003542 "Adult language learners" (34
18	# learners, "intermediate or advanced") is Experiment I, and ds003545 "Adolescent language learners" (24
19	# learners, two time points 3 months apart) is Experiment II. Each description says that its derivatives
20	# folder contains the laterality index data for that experiment's results. The paper gives no version of
[... 822 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/gurunandan-2020; cat author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md
```

```
The round-1 revision is finished: one outcome changed, and every point in the report is either fixed or answered. The final full run passes with 0 errors. The record, notebook conclusions, summary and README agree on all 32 outcomes. Nothing is committed.

## Outcomes
There are now 17 reproduced, 7 partially reproduced, 4 not reproduced and 4 blocked. The verifier agreed with all 32 original outcomes.

**`fig5ib-comprehension-production-dissociate` goes from reproduced to partially reproduced.** The verifier suspected that my robust ellipse fit ran longer than the R routine it cites.
- **Cause:** the source of that routine, `cov.trob`, confirms it stops earlier. Run that way, the index rises 39.34%, outside the 42.64 to 52.12 tolerance. My fully converged fit had given 43.62%.
- **Why it decides:** the criterion names the default of common plotting software, so the default run sets the outcome. The converged result is shown as a variant.
- **Other claims:** no other outcome changes under the corrected fit.

## Added
- A table of every laterality index with its outlier mark.
- The values behind each laterality claim, under all five selections of the indices.
- The fig5ib percentage at five stopping tolerances.
- A check of the printed W = 1998.5 for reading against speech in Experiment I. It fits 56 and 57 values, but the workbook has 56 of each.
- A new finding on the paper: two Figure 2 labels in Experiment I may be exchanged.
- Two questions for a reader: whether the paper supports a "fall" in cluster separation (`fig5iib-reading-speech-converge`), and which sample the laterality claims should use.

## Corrected
- The `exp2-ln-proficiency` failure is now attributed to the deposited score column, where the last eight subjects all have 46.
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/gurunandan-2020/verifier-1-report.md transcripts/gurunandan-2020/verifier-2-report.md
```

```
Exit code 2
cat: transcripts/gurunandan-2020/verifier-1-report.md: No such file or directory
cat: transcripts/gurunandan-2020/verifier-2-report.md: No such file or directory
```

**Agent calls Bash**

```bash
grep -n -i 'gurunandan\|ds00354' -r targets | cut -c1-600; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if any('ds00354' in str(v) or 'gurunandan' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds00354' in str(k): print(p,k,json.dumps(v,indent=1))
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
for f in zhu-2026-01 zynudheen-2026-01; do cat summaries/$f.md; done; ls -t docs/pilot-notes | head -3; cat docs/pilot-notes/knierim-2000-02.md | head -5
```

```
grep: targets: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
cat: summaries/zhu-2026-01.md: No such file or directory
cat: summaries/zynudheen-2026-01.md: No such file or directory
ls: cannot access 'docs/pilot-notes': No such file or directory
cat: docs/pilot-notes/knierim-2000-02.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat transcripts/gurunandan-2020/verifier-1-report.md transcripts/gurunandan-2020/verifier-2-report.md
```

```
**Round 1 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

I count 32 claims in the claims file. My outcomes are 18 reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. They use the notebook's main selection of laterality indices (LIs), `marked`, meaning the authors' yellow values are left out.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| exp1-ln-proficiency | reproduced | Cell 19: 52.67 v 88.13, t(19.5) = -6.98, p = 1e-6. Both means are within tolerance. |
| exp1-groups-matched | reproduced | Cell 21: age p = 0.57, L1 p = 0.65, sex p = 0.59. IQ is not in the archive and was not tested; the outcome must say so. |
| exp2-ln-proficiency | not_reproduced | Cell 23: p = 0.32 (n = 19) and p = 0.68 (n = 24). The after-training column looks defective (B1), so this is not evidence against the paper. |
| exp1-accuracy-interaction | reproduced | Cell 26: F(1,27) = 29.92; Ln one-sided p = 0.0013; L1 p = 0.71. All sample variants agree. |
| exp1-fluency-interaction | blocked (data_missing) | There are no fluency scores or recordings. |
| exp1-rt-language | blocked (data_missing) | There are no response times. |
| exp2-accuracy-language-modality | reproduced | Cell 28: Language F(1,18) = 475, Modality F = 35.3, both in the stated direction. |
| exp2-fluency-language | blocked (data_missing) | As for Experiment I fluency. |
| exp2-rt-training | blocked (data_missing) | As for Experiment I response times. |
| fig2a-modality-differences | partially_reproduced | Cell 31: both comparisons with production hold. Reading v speech has p = 0.096 (signed rank) and 0.077 (rank sum). |
| fig2b-modality-differences | reproduced | Cell 33: all three tests are significant under both readings. Rank-sum W = 1099, 729.5 and 3840 equal the printed values. |
| fig2a-comprehension-variable-production-left | not_reproduced | Cell 35: the ranges are -0.69 to 0.75 (reading) and -0.47 to 0.61 (speech), short of ±0.8. The partial rule also fails, becau
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if any('ds00354' in str(v) or 'gurunandan' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds00354' in str(k): print(p,k,json.dumps(v,indent=1))
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
grep -rln 'ds003545' targets docs | head
for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -4); do cat $f; echo; done; head -5 docs/pilot-notes/knierim-2000-02.md; cat questions/gurunandan-2020.yaml
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
targets/openneuro.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.

The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, th
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/gurunandan-2020-01.md <<'E'
# gurunandan-2020, Gurunandan et al. 2020

Seventeen claims reproduced on the two datasets, seven partially and four not
reproduced, and four blocked for missing data. Ten outcomes rest on an
assumption: eight on leaving out the laterality indices (LIs) that the authors
marked yellow as outliers, which the datasets' README says they did and the
paper does not mention, one on a robust fit of the data ellipse, and one on
both. The first verification round agreed with all 32 outcomes but suspected
that the ellipse fit ran longer than the R routine it cites; the source of
`cov.trob` confirmed it, and the author changed
`fig5ib-comprehension-production-dissociate` from reproduced to partially
reproduced. The second round agreed with all 32 outcomes and nothing was
proposed after it, so there was no third round. It pins version 1.0.0 of both
datasets. The paper, Gurunandan, Arnaez-Telleria, Carreiras and Paz-Alonso,
"Converging Evidence for Differential Specialization and Plasticity of Language
Systems" (Journal of Neuroscience, doi:10.1523/jneurosci.0851-20.2020), scans
29 Spanish adults learning Basque at a basic or advanced level (Experiment I,
ds003542) and 19 Spanish adolescents before and after three months of English
training (Experiment II, ds003545), and reports that production is left
lateralized while reading and speech comprehension vary, that with proficiency
the native (L1) and new (Ln) languages move to opposite hemispheres in
comprehension but not in production, and that comprehension and production
dissociate while reading and speech converge. The claims were written from the
text without the figure images, and the paper links no code, so the r, q, d and
index values printed only in Figures 3 to 5 are judged on sign, order and size
words. The laterality, proficiency and accuracy claims could be tested, the
former on the LIs the authors deposited, which were not recomputed from the
images; the two reaction time and two fluency claims could not. In Experiment
II the rank-sum W of Figure 2 (1099, 729.5 and 3840) and the V of Figure 4
(374.5, 15, 53 and 78) are the printed values. The increase in dissociation
reproduces in both experiments on the absolute L1 to Ln difference; the signed
index that Figure 4 plots does not show it in Experiment I (p = 0.79 across
modalities). `fig2a-modality-differences` is partial because reading against
speech has p = 0.077 (rank sum), and becomes reproduced if the 2 SD rule is
applied strictly in place of the marks. `fig3b-l1-ln-correlation-reverses` is
not reproduced because production also turns negative after training, with an r
of -0.07 that cannot be told from 0 (p = 0.81), and
`fig2a-comprehension-variable-production-left` because the LIs stop short of
the bounds set for the full range. In Figure 5 the dissociation of
comprehension and production rises by 5702% or 2038% in Experiment I against
1042%, from a basic-group angle of only 2 to 5 degrees, and by 39.34% in
Experiment II against 47.38%, where the converged fit gives 43.62%, inside
tolerance, and the sample covariance a fall of 58.07%. The convergence of
reading and speech reproduces in Experiment I only with the robust fit
(89.56%), and is not reproduced in Experiment II, where distances grow after
training (median 0.628 to 0.712, p = 0.0031). Round 1 also found that eight
outcomes change with the selection of LIs, that the failure of
`exp2-ln-proficiency` had to be attributed to the deposited column and that the
sample of Experiment I matches the paper on group sizes only; in reply every LI
and the values under all five selections were printed. Round 2 found sentences
the outputs did not support, among them that the marks with the 2 SD rule added
are probably what the authors used, where the rule alone gives the same
statistics, and these were corrected. The author asked a reader no questions at
first; three were added in the revisions, in `questions/gurunandan-2020.yaml`,
on whether the paper supports a fall in cluster separation, which sample the
laterality claims should use, and a remark of the claims file on a printed p.
The author's session ran from about 12:57 to 13:09 UTC, and the notebook ran in
23 s at first and 22 s at the end. Early scripts had a few coding errors, all
fixed, and in the second revision one shell command hung for an hour without
changing anything.

In ds003545, `Ln_ses-02` in participants.tsv is 46 for each of the last eight
subjects (sub-17 to sub-24), whose scores before training run from 40 to 75, as
if one value had been filled down the column (critical). Five of them are in
the final sample, whose mean before training equals Table 1 exactly (58.00)
while the mean after is 60.84 where the paper prints 62.89, and the reported
increase in English is not significant (p = 0.32); without the eight it is
(58.00 to 66.14, p = 0.00046), a subset chosen after seeing the data. For the
printed mean the five would need to average 53.8, so the deposited values
cannot be the ones behind Table 1. Neither dataset holds response times or
fluency scores, which blocks four claims, and ds003542 lacks the IQ scores on
which the groups were matched (major). In ds003545, 11 functional runs of
session 1 are missing for sub-15, sub-17, sub-21 and sub-23, though the LI
workbook has values for them, sub-24 has functional images for one session only
and no events, and one events file stops after 24 of 37 rows; in ds003542 one
events file holds only its header, sub-32 has comprehension images without
events, and sub-34 has two functional runs and no events (major). The other
findings on the data are minor. The outlier marks of Experiment I do not follow
the README's 2 SD rule: sub-25, reading in Ln (z = -2.25), is not marked, while
the speech values in Ln of sub-22 (z = -1.77) and sub-10 (z = 0.08) are, and
with sub-25 also out Figure 4A gives the printed W (584.5 and 41, against 613.5
and 47 with the marks alone). In the comprehension events a wrong response and
no response are both coded 0, and sub-28 of ds003542 has no correct response in
any of six runs, which suggests that responses were not recorded. Nothing
labels the final samples of 29 and 19 or those left out for head motion. The
adolescents' mean age is 16.2 where the paper gives 17.2, and the 15 advanced
adults are 10 F and 5 M, where the paper has 8 and 7, with their course level
given as C2 and not C1. In the paper, the tests of Figure 2 are called
signed-rank tests but the printed W for Experiment II are rank-sum values, the
W and V of Figure 4 are those of the absolute difference, with most p-values
one-sided without saying so, and two labels in the Figure 2 statistics of
Experiment I may be exchanged. The final sample of Experiment II is given as
19, but the printed reading and speech statistics are matched only with all 21
subjects of the workbook, and Table 1 has 23 degrees of freedom. The Methods
name one scanner, a Siemens Trio, while 11 of the 24 adolescents were scanned
on a Prisma. Five questions are put to the paper's authors: which LIs were left
out and by which rule, which test the MANOVA with fractional degrees of freedom
is, as its printed F values are those of a rank-based ANOVA-type statistic, how
the ellipses were fitted, what the divisor of Cohen's d in Figure 4 is and
whether d is taken on the signed index, and which subjects and values gave W =
1998.5 for reading against speech in Experiment I.

The author's points on the protocol: it lists the paper and its code as sources
of method, while the rule for excluding LIs is only in the datasets' README,
which was used, cited and marked as an assumption where it changes the result;
the rule that any matching reading counts covers the readings a criterion names
and not selections of the data, so one main selection was judged and the others
shown; it is unclear whether a claim that fails on visibly bad data is
`not_reproduced` or `blocked`, and the first was used; it says what to give as
`measured` when several readings match but not when none does, and the first
reading listed was given; finding cells should load only what they need but also
be short, and these need the notebook's loading cell first; with 364
comprehension events files, the header prints the ids of the main files and one
checksum over the rest; and "lower SD" in the criterion of
`fig2a-comprehension-variable-production-left` does not say whether languages
are pooled, so both were shown.
E
cat > summaries/gurunandan-2020-01.md <<'E'
Most of the paper's main findings held up in this data: speech production was more left lateralized than reading or listening, and the laterality of native and new languages diverged with proficiency, notably in reading. Comprehension and production also grew more distinct, though by different amounts than reported, as the paper does not say how it fitted its ellipses. The reported convergence of reading and listening held in adults but not in adolescents, whose deposited laterality indices moved apart after training. The adolescents' gain in English did not reproduce, most likely because eight subjects carry the same, apparently faulty, score after training. Response times and speaking fluency could not be tested because they are not in the dataset.
E
wc -w summaries/gurunandan-2020-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/gurunandan-2020-01.md summaries/gurunandan-2020-01.md; awk 'length>80' docs/pilot-notes/gurunandan-2020-01.md; git status --short
python - <<'E'
import json
for x in json.load(open('targets/openneuro.json'))['targets']:
    if 'ds00354' in json.dumps(x): print({k:v for k,v in x.items() if k in('id','dataset','identifier','catalystneuro')})
E
```

```
118 summaries/gurunandan-2020-01.md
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
?? docs/pilot-notes/gurunandan-2020-01.md
?? scripts
?? summaries/gurunandan-2020-01.md
{'id': 'ds003542', 'catalystneuro': []}
{'id': 'ds003545', 'catalystneuro': []}
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/gurunandan-2020-01.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""The laterality, proficiency and accuracy claims could be tested, the
former on the LIs the authors deposited, which were not recomputed from the
images;""","""The laterality, proficiency and accuracy claims could be tested, those
on laterality with the LIs the authors deposited, not recomputed from the
images;""")
r("Round 1 also found that eight\noutcomes change","Round 1 also found that nine\noutcomes change")
r("with the selection of LIs, that","with the selection of LIs (eight after the revision), that")
import textwrap
h,*ps=s.strip().split('\n\n')
s='\n\n'.join([h]+[textwrap.fill(' '.join(q.split()),79,break_long_words=False,break_on_hyphens=False) for q in ps])+'\n'
open(p,'w').write(s)
open('summaries/gurunandan-2020-01.md','w').write("Most of the paper's main findings held up in this data: verbal production was more left lateralized than reading or listening, and the laterality of native and new languages diverged with proficiency, notably in reading. Comprehension and production also grew more distinct, though by different amounts than reported; the paper does not say how it fitted its ellipses. The reported convergence of reading and listening held in adults but not in adolescents, whose deposited laterality indices moved apart after training. The adolescents' gain in English did not reproduce, most likely because eight subjects carry the same, apparently faulty, score after training. Response times and production fluency are not in the dataset and could not be tested.\n")
E
wc -w summaries/gurunandan-2020-01.md; cat docs/pilot-notes/gurunandan-2020-01.md; git status --short --untracked-files=all | grep -v '^?? \.'; git diff --stat
```

```
116 summaries/gurunandan-2020-01.md
# gurunandan-2020, Gurunandan et al. 2020

Seventeen claims reproduced on the two datasets, seven partially and four not
reproduced, and four blocked for missing data. Ten outcomes rest on an
assumption: eight on leaving out the laterality indices (LIs) that the authors
marked yellow as outliers, which the datasets' README says they did and the
paper does not mention, one on a robust fit of the data ellipse, and one on
both. The first verification round agreed with all 32 outcomes but suspected
that the ellipse fit ran longer than the R routine it cites; the source of
`cov.trob` confirmed it, and the author changed
`fig5ib-comprehension-production-dissociate` from reproduced to partially
reproduced. The second round agreed with all 32 outcomes and nothing was
proposed after it, so there was no third round. It pins version 1.0.0 of both
datasets. The paper, Gurunandan, Arnaez-Telleria, Carreiras and Paz-Alonso,
"Converging Evidence for Differential Specialization and Plasticity of Language
Systems" (Journal of Neuroscience, doi:10.1523/jneurosci.0851-20.2020), scans
29 Spanish adults learning Basque at a basic or advanced level (Experiment I,
ds003542) and 19 Spanish adolescents before and after three months of English
training (Experiment II, ds003545), and reports that production is left
[... 100 more lines not kept]
```

**Agent**

# gurunandan-2020, Gurunandan et al. 2020

Seventeen claims reproduced on the two datasets, seven partially and four not reproduced, and four blocked for missing data. Ten outcomes rest on an assumption: eight on leaving out the laterality indices (LIs) that the authors marked yellow as outliers, which the datasets' README says they did and the paper does not mention, one on a robust fit of the data ellipse, and one on both. The first verification round agreed with all 32 outcomes but suspected that the ellipse fit ran longer than the R routine it cites; the source of `cov.trob` confirmed it, and the author changed `fig5ib-comprehension-production-dissociate` from reproduced to partially reproduced. The second round agreed with all 32 outcomes and nothing was proposed after it, so there was no third round. It pins version 1.0.0 of both datasets. The paper, Gurunandan, Arnaez-Telleria, Carreiras and Paz-Alonso, "Converging Evidence for Differential Specialization and Plasticity of Language Systems" (Journal of Neuroscience, doi:10.1523/jneurosci.0851-20.2020), scans 29 Spanish adults learning Basque at a basic or advanced level (Experiment I, ds003542) and 19 Spanish adolescents before and after three months of English training (Experiment II, ds003545), and reports that production is left lateralized while reading and speech comprehension vary, that with proficiency the native (L1) and new (Ln) languages move to opposite hemispheres in comprehension but not in production, and that comprehension and production dissociate while reading and speech converge. The claims were written from the text without the figure images, and the paper links no code, so the r, q, d and index values printed only in Figures 3 to 5 are judged on sign, order and size words. The laterality, proficiency and accuracy claims could be tested, those on laterality with the LIs the authors deposited, not recomputed from the images; the two reaction time and two fluency claims could not. In Experiment II the rank-sum W of Figure 2 (1099, 729.5 and 3840) and the V of Figure 4 (374.5, 15, 53 and 78) are the printed values. The increase in dissociation reproduces in both experiments on the absolute L1 to Ln difference; the signed index that Figure 4 plots does not show it in Experiment I (p = 0.79 across modalities). `fig2a-modality-differences` is partial because reading against speech has p = 0.077 (rank sum), and becomes reproduced if the 2 SD rule is applied strictly in place of the marks. `fig3b-l1-ln-correlation-reverses` is not reproduced because production also turns negative after training, with an r of -0.07 that cannot be told from 0 (p = 0.81), and `fig2a-comprehension-variable-production-left` because the LIs stop short of the bounds set for the full range. In Figure 5 the dissociation of comprehension and production rises by 5702% or 2038% in Experiment I against 1042%, from a basic-group angle of only 2 to 5 degrees, and by 39.34% in Experiment II against 47.38%, where the converged fit gives 43.62%, inside tolerance, and the sample covariance a fall of 58.07%. The convergence of reading and speech reproduces in Experiment I only with the robust fit (89.56%), and is not reproduced in Experiment II, where distances grow after training (median 0.628 to 0.712, p = 0.0031). Round 1 also found that nine outcomes change with the selection of LIs (eight after the revision), that the failure of `exp2-ln-proficiency` had to be attributed to the deposited column and that the sample of Experiment I matches the paper on group sizes only; in reply every LI and the values under all five selections were printed. Round 2 found sentences the outputs did not support, among them that the marks with the 2 SD rule added are probably what the authors used, where the rule alone gives the same statistics, and these were corrected. The author asked a reader no questions at first; three were added in the revisions, in `questions/gurunandan-2020.yaml`, on whether the paper supports a fall in cluster separation, which sample the laterality claims should use, and a remark of the claims file on a printed p. The author's session ran from about 12:57 to 13:09 UTC, and the notebook ran in 23 s at first and 22 s at the end. Early scripts had a few coding errors, all fixed, and in the second revision one shell command hung for an hour without changing anything.

In ds003545, `Ln_ses-02` in participants.tsv is 46 for each of the last eight subjects (sub-17 to sub-24), whose scores before training run from 40 to 75, as if one value had been filled down the column (critical). Five of them are in the final sample, whose mean before training equals Table 1 exactly (58.00) while the mean after is 60.84 where the paper prints 62.89, and the reported increase in English is not significant (p = 0.32); without the eight it is (58.00 to 66.14, p = 0.00046), a subset chosen after seeing the data. For the printed mean the five would need to average 53.8, so the deposited values cannot be the ones behind Table 1. Neither dataset holds response times or fluency scores, which blocks four claims, and ds003542 lacks the IQ scores on which the groups were matched (major). In ds003545, 11 functional runs of session 1 are missing for sub-15, sub-17, sub-21 and sub-23, though the LI workbook has values for them, sub-24 has functional images for one session only and no events, and one events file stops after 24 of 37 rows; in ds003542 one events file holds only its header, sub-32 has comprehension images without events, and sub-34 has two functional runs and no events (major). The other findings on the data are minor. The outlier marks of Experiment I do not follow the README's 2 SD rule: sub-25, reading in Ln (z = -2.25), is not marked, while the speech values in Ln of sub-22 (z = -1.77) and sub-10 (z = 0.08) are, and with sub-25 also out Figure 4A gives the printed W (584.5 and 41, against 613.5 and 47 with the marks alone). In the comprehension events a wrong response and no response are both coded 0, and sub-28 of ds003542 has no correct response in any of six runs, which suggests that responses were not recorded. Nothing labels the final samples of 29 and 19 or those left out for head motion. The adolescents' mean age is 16.2 where the paper gives 17.2, and the 15 advanced adults are 10 F and 5 M, where the paper has 8 and 7, with their course level given as C2 and not C1. In the paper, the tests of Figure 2 are called signed-rank tests but the printed W for Experiment II are rank-sum values, the W and V of Figure 4 are those of the absolute difference, with most p-values one-sided without saying so, and two labels in the Figure 2 statistics of Experiment I may be exchanged. The final sample of Experiment II is given as 19, but the printed reading and speech statistics are matched only with all 21 subjects of the workbook, and Table 1 has 23 degrees of freedom. The Methods name one scanner, a Siemens Trio, while 11 of the 24 adolescents were scanned on a Prisma. Five questions are put to the paper's authors: which LIs were left out and by which rule, which test the MANOVA with fractional degrees of freedom is, as its printed F values are those of a rank-based ANOVA-type statistic, how the ellipses were fitted, what the divisor of Cohen's d in Figure 4 is and whether d is taken on the signed index, and which subjects and values gave W = 1998.5 for reading against speech in Experiment I.

The author's points on the protocol: it lists the paper and its code as sources of method, while the rule for excluding LIs is only in the datasets' README, which was used, cited and marked as an assumption where it changes the result; the rule that any matching reading counts covers the readings a criterion names and not selections of the data, so one main selection was judged and the others shown; it is unclear whether a claim that fails on visibly bad data is `not_reproduced` or `blocked`, and the first was used; it says what to give as `measured` when several readings match but not when none does, and the first reading listed was given; finding cells should load only what they need but also be short, and these need the notebook's loading cell first; with 364 comprehension events files, the header prints the ids of the main files and one checksum over the rest; and "lower SD" in the criterion of `fig2a-comprehension-variable-production-left` does not say whether languages are pooled, so both were shown.

---

Most of the paper's main findings held up in this data: verbal production was more left lateralized than reading or listening, and the laterality of native and new languages diverged with proficiency, notably in reading. Comprehension and production also grew more distinct, though by different amounts than reported; the paper does not say how it fitted its ellipses. The reported convergence of reading and listening held in adults but not in adolescents, whose deposited laterality indices moved apart after training. The adolescents' gain in English did not reproduce, most likely because eight subjects carry the same, apparently faulty, score after training. Response times and production fluency are not in the dataset and could not be tested.

## End of run

15 turns, 1 minutes, $1.13 at API prices, result: success.
