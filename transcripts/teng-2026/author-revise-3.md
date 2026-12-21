# teng-2026 · author-revise-3 · run 50747964572

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md | sed -n '/step 6/,/^## /p' | head -80; ls entries/teng-2026 transcripts/teng-2026
```

```
Mon Dec 21 07:15:40 UTC 2026
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^### 6" -A60 docs/protocol.md; cat transcripts/teng-2026/verifier-3-report.md
```

```
186:### 6. Answer questions
187-
188-A reader is asked only when the author or a verifier believes the claims file
189-misreads the paper: a wrong expected value, the wrong panel, a claim that does
190-not say what the paper says (author, step 1.6, and "Hand over for
191-verification"). A method detail the claims file lacks is not asked: the author
192-takes it from the paper. The reader, who has not seen the data, checks each
193-question against the paper and decides whether the claims file is to change.
194-Where it is, the reader amends the claim, and the question's `answer` says
195-what changed and why, citing the passage; where it is not, the answer says why
196-the claim stands. The reader marks each question answered in
197-`questions/<paper>.yaml`.
198-
199-## Author
200-
201-The workflow puts the paper under `paper/`, as for the reader. Read it to
202-understand the claims, their data and their figures. The claims file still
203-decides what is tested: do not change a claim's statement, expected values or
204-criterion. A method detail the claims file lacks is taken from the paper
205-(step 6).
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/teng-2026; wc -l entry.yaml README.md; grep -n "fig3efg-dee-reproduces-behavior" -A40 entry.yaml | head -80; grep -n "^[a-z_]*:" entry.yaml
```

```
23 entry.yaml
  52 README.md
  75 total
1:schema_version: 1
2:name: teng-2026
3:type: reproduction
4:title: Human learning of probability distributions biased toward moderate complexity (Teng, Wenliang & Zhang 2026)
5:description: Tests the findings of Teng, Wenliang and Zhang (2026) on OSF project nk5z7, which holds
11:license: Apache-2.0
12:python: "3.13"
13:notebooks:
17:helpers:
19:related:
```

**Agent calls Bash**

```bash
cd  ls attempts/ 2>/dev/null | grep teng; f=$(git ls-files | grep "teng-2026-01.yaml"); echo $f; wc -l $f; grep -n "fig3efg-dee-reproduces-behavior" $f
```

```
teng-2026-01.yaml
attempts/teng-2026-01.yaml
962 attempts/teng-2026-01.yaml
286:- claim: fig3efg-dee-reproduces-behavior
289:  output: claim:fig3efg-dee-reproduces-behavior
648:  - claim: fig3efg-dee-reproduces-behavior
896:  - claim: fig3efg-dee-reproduces-behavior
```

**Agent calls Bash**

```bash
cd  sed -n 1,40p attempts/teng-2026-01.yaml; echo ----; sed -n 270,330p attempts/teng-2026-01.yaml; echo ----; grep -n "^[a-z_]*:\|^- round\|^  - round\|round:" attempts/teng-2026-01.yaml
```

```
schema_version: 3
id: teng-2026-01
datasets:
- archive: osf
  id: nk5z7
  version: "2026-07-04T15:19:47.117830"
  doi: 10.17605/OSF.IO/NK5Z7
  relation: primary
paper: doi:10.1038/s41467-026-76247-3
date: 2026-12-21
entry: teng-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 465,480p attempts/teng-2026-01.yaml; echo ...; sed -n 860,962p attempts/teng-2026-01.yaml
```

```
verifications:
- date: '2026-12-21'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the
    helper module teng.py and the claims file, with the paper's full text. The verifier tested the
    helper functions on synthetic data; it could not read the code zip or the OSF file listing from
    its sandbox. It had no attempt record. Its report is transcripts/teng-2026/verifier-1-report.md.
  results:
  - claim: methods-participants
    agrees: true
    outcome: reproduced
    reason: Cell 9 counts 21, 20, 18/18, 31, 33, 55, 67 and 216 participants. The Exp 2, 6, 7 and 8
      exclusions can't be re-applied because the excluded people are not in the tables. Cell 9 finds no
      remaining Exp 2 participant beyond 3 SD (lowest z = -1.58). (Problem 6) Exp 4 to 7 lack 134, 148,
      59 and 43 trials against the design, and the paper states no trial exclusion; the notebook does
...
    outcome: reproduced
    reason: Agrees with the stated outcome.
    response: No change.
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- date" -A10 attempts/teng-2026-01.yaml | grep -v "^.*- claim" | head -50; sed -n 404,412p attempts/teng-2026-01.yaml; grep -rn "propos" entries/teng-2026/README.md notes 2>/dev/null; ls; git ls-files | grep -i "teng" | grep -v transcripts
```

```
466:- date: '2026-12-21'
467-  kind: agent
468-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
469-  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the
470-    helper module teng.py and the claims file, with the paper's full text. The verifier tested the
471-    helper functions on synthetic data; it could not read the code zip or the OSF file listing from
472-    its sandbox. It had no attempt record. Its report is transcripts/teng-2026/verifier-1-report.md.
473-  results:
475-    agrees: true
476-    outcome: reproduced
--
724:- date: '2026-12-21'
725-  kind: agent
726-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
727-  reviewed: Round 2. The full executed notebook with the conclusions and the summary, the helper
728-    module teng.py, the claims file and this attempt record (after the round-1 revision), with the
729-    paper's full text. Its report is transcripts/teng-2026/verifier-2-report.md. No finding is rated
730-    critical, so none was reviewed as one.
731-  results:
733-    agrees: true
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/teng-2026/README.md; grep -n "^  [a-z_]*:" attempts/teng-2026-01.yaml | awk -F: '{print $3}' | sort | uniq -c
```

```
# Teng, Wenliang & Zhang (2026) from OSF nk5z7

Tests the findings of [Teng, Wenliang & Zhang (2026)](https://doi.org/10.1038/s41467-026-76247-3)
on [OSF project nk5z7](https://osf.io/nk5z7/), which holds the trial tables of the paper's eight
behavioural experiments (data/data_for_release_exp1-8.zip) and its code with the fitted models
(code/code_release_2026_June8.zip), both at version 1.

| Claim | Outcome |
|---|---|
| Participant counts of Experiments 1 to 8 | Reproduced |
| Experiment 1: density error below a shuffled baseline; falls with sample size | Reproduced |
| Experiment 1: moments of the report track the samples; slopes fall with moment order | Reproduced |
| Experiment 1: mostly 2 or 3 clusters; more with 70 samples; a Gaussian over-clustered; 4 clusters under-reported | Reproduced |
| Experiment 1: reported clusters barely overlap | Reproduced (on the criterion's 10% threshold) |
| Experiment 2: replicates; twin trials more consistent; 54% the same number | Reproduced (overlap under reading (b) only) |
| Experiment 3: over-clustering, no scale effect, scale-invariant distances, more clusters than visual | Reproduced |
| DEE beats the CRP and the variational GMM (Figure 3D) | Reproduced (deposited fits) |
| No CRP variant beats DEE (Figure S6) | Not reproduced (deposited fits) |
| Decay r above 0, distortion beta below 1 | Reproduced (deposited fits) |
| Relative prior width about one third | Partially reproduced (deposited fits) |
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/teng-2026; python - <<'E'
import json
nb=json.load(open('reproduce_teng_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'propos' in s.lower() or 'Summary' in s[:200]:
        print('=== cell',i,c['cell_type'],c.get('id')); print(s)
E
```

```
=== cell 81 markdown 58300e0a
**Result: partially reproduced, as recorded and verified in round 1, resting on the criterion's chosen measure; a change to not reproduced is proposed (below).** The simulated cluster properties covary with the human sign for all 7 pairs (for example weight and width 0.60 human against 0.51 simulated in Experiment 1), and the simulations reproduce the increase of cluster number with sample size in Experiments 1 and 3. But only 20 of 34 mean comparisons (58.8%) fall within 2 SEM of the human mean, below the 80% the criterion sets: the simulated slopes for SD and skewness in Experiment 1 are steeper than the human ones (0.88 to 0.90 against 0.62 to 0.71 for SD, 0.72 to 0.73 against 0.51 to 0.54 for skewness), and at 10 samples the simulations report more clusters than people in Experiments 1 and 3. Cluster numbers at 70 samples, the four Experiment 2 types and the overlap are matched. The criterion's rule counts only the human SEM. Two variants, not the criterion's measure, show how the share depends on that: adding the SEM of the simulated means, 27 of 34 (79.4%) agree; with the paired difference per participant, 12 of 34 (35.3%). Under both, the SD slopes of Experiments 1 and 2 and the skewness slopes of Experiment 1 still differ. The simulated reports are aligned with their trials: in Experiment 2 the simulated mean is closer to its own trial's sample mean than to its twin's on 2094 of 2240 trials (mean distance 0.0107 against 0.0947 screen heights, the twins' jitter being 0.0945). Why a change is proposed: the criterion says only when the claim is reproduced and, unlike those of fig3d, fig3c-expansion and fig4c, gives no rule for a partial outcome; the part that fails, the agreement of 20 of 34 means (58.8% against 80%), is the quantitative one, and it fails under all three agreement rules on the SD and skewness slopes, the moments the paper's sentence names. The attempt record keeps partially reproduced and proposes not reproduced fo
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/teng-2026; python - <<'E'
import json
nb=json.load(open('reproduce_teng_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'fig3efg' in s or ('partial' in s.lower() and c['cell_type']=='code'):
        print('=== cell',i,c['cell_type'],c.get('id')); print(s[:1500])
E
grep -n "proposed\|verifications\|round" schemas/*attempt* | head -40
```

```
=== cell 0 markdown e7d5b90a
# Reproducing Teng, Wenliang & Zhang (2026) from OSF nk5z7

Paper. Teng T, Wenliang LK, Zhang H (2026). Human learning of probability distributions is biased
toward moderate structural complexity. Nature Communications.
[doi:10.1038/s41467-026-76247-3](https://doi.org/10.1038/s41467-026-76247-3). The claims file
(`claims/teng-2026.yaml`) was written from the version of record (Europe PMC full text) and the
Supplementary Information.

Dataset. OSF project [nk5z7](https://osf.io/nk5z7/) (doi:10.17605/OSF.IO/NK5Z7), "Economically
expanding internal models in human density estimation", pinned as the target list read it on
2026-07-04T15:19:47.117830 (`published_version`). The project has no wiki and no README outside its
two zip files. OSF Storage keeps per-file versions; both files have only version 1, which is what
the paper's Data and Code availability statements point to, so version 1 of each is read:

| file | version | size (bytes) | SHA-256 |
|---|---|---|---|
| data/data_for_release_exp1-8.zip | 1 | 145756397 | 91769c24cbcff78bc18dfc912a862e9750ef303bfe714fc2f935b9c6f40e0d67 |
| code/code_release_2026_June8.zip | 1 | 757177974 | 06405af7eefaeb682fec9f94b85fc467b6c20e545b5dcc59c94cb4f2dc624e83 |

[... 58 more lines not kept]
```

**Agent**

The verifier agreed with the one proposal, so fig3efg-dee-reproduces-behavior becomes not reproduced. I'm updating the record now.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='attempts/teng-2026-01.yaml'
s=open(p).read()
old_start=s.index("- claim: fig3efg-dee-reproduces-behavior\n  outcome: partially_reproduced")
i=s.index("    criterion's 80%.", old_start)
seg_end=s.index("  deviations:\n", old_start)
new='''- claim: fig3efg-dee-reproduces-behavior
  outcome: not_reproduced
  notebook: reproduce_teng_2026.ipynb
  output: claim:fig3efg-dee-reproduces-behavior
  notes: The correlations between cluster weight, width and eccentricity have the human sign in all 7
    comparisons, and the increase in cluster number with sample size is reproduced in Experiments 1
    and 3. Only 20 of 34 mean comparisons (58.8%) are within 2 SEM of the human mean, below the
    criterion's 80%. The simulated SD and skewness slopes in Experiment 1 are steeper than the human
    ones (SD 0.88 to 0.90 against 0.62 to 0.71; skewness 0.72 to 0.73 against 0.51 to 0.54), and at 10
    samples the simulations report more clusters (2.72 to 2.82 against 2.46 to 2.61 in Experiment 1,
    3.29 to 3.35 against 2.71 to 2.95 in Experiment 3). The outcome rests on the measure the criterion
    chose. That rule counts only the human SEM; adding the SEM of the simulated means, 27 of 34
    comparisons (79.4%) agree, and with a paired difference per participant 12 of 34 (35.3%), so the
    criterion fails under both variants too, and the SD slopes (Experiments 1 and 2) and skewness
    slopes (Experiment 1) differ under all three. The criterion says only when the claim is
    reproduced and, unlike those of fig3d, fig3c-expansion and fig4c, gives no rule for a partial
    outcome. The part that fails is the quantitative agreement, on the moments the paper's sentence
    names, and the two parts that hold (the correlation signs and the sample-size direction) do not
    make up for it, so the claim is not reproduced. The simulated reports are aligned with their
    trials; in Experiment 2 the simulated mean is closer to its own trial's sample mean than to its
    twin's on 2094 of 2240 trials (0.0107 against 0.0947 screen heights). Round 1 verified partially
    reproduced; rounds 2 and 3 rated it not reproduced, and the change was made after round 3 agreed.
'''
s=s[:old_start]+new+s[seg_end:]
open(p,'w').write(s)
E
sed -n 284,320p attempts/teng-2026-01.yaml
```

```
blocks (5.0 to 6.0) is shown as a variant, with the same result to 0.01. Experiment 2 is divided by
    4.8/26.5 = 0.181 (the code uses 0.18).
- claim: fig3efg-dee-reproduces-behavior
  outcome: not_reproduced
  notebook: reproduce_teng_2026.ipynb
  output: claim:fig3efg-dee-reproduces-behavior
  notes: The correlations between cluster weight, width and eccentricity have the human sign in all 7
    comparisons, and the increase in cluster number with sample size is reproduced in Experiments 1
    and 3. Only 20 of 34 mean comparisons (58.8%) are within 2 SEM of the human mean, below the
    criterion's 80%. The simulated SD and skewness slopes in Experiment 1 are steeper than the human
    ones (SD 0.88 to 0.90 against 0.62 to 0.71; skewness 0.72 to 0.73 against 0.51 to 0.54), and at 10
    samples the simulations report more clusters (2.72 to 2.82 against 2.46 to 2.61 in Experiment 1,
    3.29 to 3.35 against 2.71 to 2.95 in Experiment 3). The outcome rests on the measure the criterion
    chose. That rule counts only the human SEM; adding the SEM of the simulated means, 27 of 34
    comparisons (79.4%) agree, and with a paired difference per participant 12 of 34 (35.3%), so the
    criterion fails under both variants too, and the SD slopes (Experiments 1 and 2) and skewness
    slopes (Experiment 1) differ under all three. The criterion says only when the claim is
    reproduced and, unlike those of fig3d, fig3c-expansion and fig4c, gives no rule for a partial
    outcome. The part that fails is the quantitative agreement, on the moments the paper's sentence
    names, and the two parts that hold (the correlation signs and the sample-size direction) do not
[... 17 more lines not kept]
```

**Agent**

Now append round 3 to `verifications`.

**Agent calls Bash**

```bash
cd  tail -c 1 attempts/teng-2026-01.yaml | xxd | head -1; cat >> attempts/teng-2026-01.yaml <<'E'
- date: '2026-12-21'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 3. Only the change proposed after round 2, on fig3efg-dee-reproduces-behavior, with
    the full executed notebook, the helper module teng.py, the claims file and this attempt record,
    with the paper's full text. Its report is transcripts/teng-2026/verifier-3-report.md.
  results:
  - claim: fig3efg-dee-reproduces-behavior
    agrees: true
    outcome: not_reproduced
    reason: The numbers come from the data (Cell 80); the simulated reports are the deposited DEE
      simulations, lined up with their trials (correlations 0.995, 0.982, 0.999; in Experiment 2 closer
      to their own trial than to the twin on 2094 of 2240 trials). The printed table gives 20 of 34
      comparisons within 2 SEM (58.8%). The rule (2 SEM, 80%) comes from the claims file and the
      notebook applies it as written; neither alternative would rescue the claim (27 of 34, 79.4%, and
      12 of 34, 35.3%), and under all three rules the simulated slopes are too steep for SD and
      skewness in Experiment 1 and for SD in Experiment 2. The criterion only says when the claim is
      reproduced and has no rule for a partial outcome, unlike fig3d-dee-best-model, fig4c and
      fig3c-expansion. The agreement condition fails, on the moments the quoted sentence names, so the
      claim is not reproduced; the two conditions that hold do not make up for it. Caveat, the outcome
      depends on the claims file's own measure, which the criterion, the record and Cell 81 say.
    response: The outcome is changed to not reproduced and the proposal removed. The notes, the result
      cell (Cell 81), the Summary and the README now give not reproduced.
E
python -c "import yaml;yaml.safe_load(open('attempts/teng-2026-01.yaml'))" && echo ok
```

```
00000000: 0a                                       .
ok
```

**Agent**

Now the notebook's result cell, Summary, and README.

**Agent calls Bash**

```bash
cd entries/teng-2026; python - <<'E'
import json
p='reproduce_teng_2026.ipynb'
nb=json.load(open(p))
def setsrc(c,s):
    lines=s.split('\n'); c['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]]
c=nb['cells'][81]; s=''.join(c['source'])
a="**Result: partially reproduced, as recorded and verified in round 1, resting on the criterion's chosen measure; a change to not reproduced is proposed (below).**"
assert a in s
s=s.replace(a,"**Result: not reproduced, resting on the criterion's chosen measure (changed from partially reproduced after the third verification round agreed; why below).**")
b=s.index("Why a change is proposed:")
s=s[:b]+"Why not reproduced and not partially: the criterion says only when the claim is reproduced and, unlike those of fig3d, fig3c-expansion and fig4c, gives no rule for a partial outcome; the part that fails, the agreement of 20 of 34 means (58.8% against 80%), is the quantitative one, and it fails under all three agreement rules on the SD and skewness slopes, the moments the paper's sentence names. The two parts that hold (correlation signs and the sample-size direction) do not make up for it.\n"
setsrc(c,s.rstrip('\n'))
c=nb['cells'][112]; s=''.join(c['source'])
a="| fig3efg-dee-reproduces-behavior | partially reproduced (deposited simulations; a change to not reproduced is proposed) |"
assert a in s
s=s.replace(a,"| fig3efg-dee-reproduces-behavior | not reproduced (deposited simulations) |")
setsrc(c,s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat; sed -i 's/| Simulated DEE behaviour matches the data | Partially reproduced (deposited simulations; a change to not reproduced is proposed) |/| Simulated DEE behaviour matches the data | Not reproduced (deposited simulations) |/' README.md; grep -n "Simulated DEE" README.md; git diff reproduce_teng_2026.ipynb | head -40
```

```
attempts/teng-2026-01.yaml                  | 49 +++++++++++++++++++----------
 entries/teng-2026/reproduce_teng_2026.ipynb |  4 +--
 2 files changed, 34 insertions(+), 19 deletions(-)
21:| Simulated DEE behaviour matches the data | Not reproduced (deposited simulations) |
diff --git a/entries/teng-2026/reproduce_teng_2026.ipynb b/entries/teng-2026/reproduce_teng_2026.ipynb
index 2489d12a..ba5c9831 100644
--- a/entries/teng-2026/reproduce_teng_2026.ipynb
+++ b/entries/teng-2026/reproduce_teng_2026.ipynb
@@ -1791,7 +1791,7 @@
    "id": "58300e0a",
    "metadata": {},
    "source": [
-    "**Result: partially reproduced, as recorded and verified in round 1, resting on the criterion's chosen measure; a change to not reproduced is proposed (below).** The simulated cluster properties covary with the human sign for all 7 pairs (for example weight and width 0.60 human against 0.51 simulated in Experiment 1), and the simulations reproduce the increase of cluster number with sample size in Experiments 1 and 3. But only 20 of 34 mean comparisons (58.8%) fall within 2 SEM of the human mean, below the 80% the criterion sets: the simulated slopes for SD and skewness in Experiment 1 are steeper than the human ones (0.88 to 0.90 against 0.62 to 0.71 for SD, 0.72 to 0.73 against 0.51 to 0.54 for skewness), and at 10 samples the simulations report more clusters than people in Experiments 1 and 3. Cluster numbers at 70 samples, the four Experiment 2 types and the overlap are matched. The criterion's rule counts only the human SEM. Two variants, not the criterion's measure, show how the share depends on that: adding the SEM of the simulated means, 27 of 34 (79.4%) agree; with the paired difference per participant, 12 of 34 (35.3%). Under both, the SD slopes of Experiments 1 and 2 and the skewness slopes of Experiment 1 still differ. The simulated reports are aligned with their trials: in Experiment 2 the simulated mean is closer to its own trial's sample mean than to its twin's on 209
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn "partially\|propos" entries/teng-2026/README.md attempts/teng-2026-01.yaml | grep -v "^.*reason:\|response:" | head; date -u; time python tools/entry.py all entries/teng-2026 2>&1 | tail -30
```

```
attempts/teng-2026-01.yaml:267:  outcome: partially_reproduced
attempts/teng-2026-01.yaml:306:    twin's on 2094 of 2240 trials (0.0107 against 0.0947 screen heights). Round 1 verified partially
attempts/teng-2026-01.yaml:630:    outcome: partially_reproduced
attempts/teng-2026-01.yaml:651:      reads an effect that holds only in part as partially reproduced. Added two variants of the
attempts/teng-2026-01.yaml:883:    outcome: partially_reproduced
attempts/teng-2026-01.yaml:897:      change to not reproduced is proposed under proposed. The criterion has no partial condition,
attempts/teng-2026-01.yaml:900:      README say a change is proposed.
attempts/teng-2026-01.yaml:958:  reviewed: Round 3. Only the change proposed after round 2, on fig3efg-dee-reproduces-behavior, with
Mon Dec 21 07:16:27 UTC 2026
Installed kernelspec registry-teng-2026 in executed/teng-2026/.venv/share/jupyter/kernels/registry-teng-2026
0 error(s)
pass  reproduce_teng_2026.ipynb  (120 s)

real	2m12.859s
user	1m2.737s
sys	0m11.101s
```

**Agent**

I changed one outcome. The verifier's round-3 report reviewed only the proposal on **fig3efg-dee-reproduces-behavior** and agreed with it, so that claim now stands as **not reproduced** where it was partially reproduced. No proposals remain.

The record now counts 30 reproduced, 1 partially reproduced and 2 not reproduced.

- **Attempt record** (`attempts/teng-2026-01.yaml`):
  - The claim's outcome is `not_reproduced` and the `proposed` block is gone. It had no `blocked_by`.
  - Its notes now explain why the outcome is not partial: the criterion has no rule for a partial result, and the quantitative agreement fails (20 of 34 means, 58.8% against 80%) on the moments the paper's sentence names.
  - Round 3 is recorded under `verifications` with one result for this claim: it agreed, its outcome is `not_reproduced`, its reason is in its own words, and my response says what I changed.
- **Notebook:** the result cell (Cell 81) and the Summary table now say not reproduced, and the text about a pending proposal is gone.
- **Entry README:** the outcome table row now says "Not reproduced (deposited simulations)".
- **Run:** `python tools/entry.py all entries/teng-2026` passed with 0 errors. The notebook ran in 120 s.

Nothing is committed or pushed.

## End of run

15 turns, 3 minutes, $0.50 at API prices, result: success.
