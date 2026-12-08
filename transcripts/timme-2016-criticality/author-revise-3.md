# timme-2016-criticality · author-revise-3 · run 48009777975

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/timme-2016-criticality/verifier-3-report.md; ls entries/timme-2016-criticality entries/timme-2016-criticality/*; grep -n "step 6\|^## \|^### " docs/protocol.md | head -60
```

```
Tue Dec  8 07:27:05 UTC 2026
# Round 3 verifier report: timme-2016-criticality-01

I count proposals from the attempt record (`timme-2016-criticality-01.yaml`). Only one claim has a `proposed` field: fig8-exponents-match-literature. Its current outcome is blocked (other).

| claim id | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| fig8-exponents-match-literature | reproduced | yes | — | See below. |

## Reason for fig8-exponents-match-literature

**The means come from the data.** The full-system and sub-sampled means are computed over all 435 recordings in culture_criticality.ipynb cell 15:
- tau: 2.491 full, 2.106 sub-sampled
- alpha: 2.928 full, 2.730 sub-sampled
- 1/σνz (size given duration): 1.411 full, 1.360 sub-sampled

These are the same values I verified for fig8-subsampling-exponents in round 1. Cell 20 takes them straight from the `fig8` table and compares them with the reference values listed in cell 19. Nothing is re-entered by hand.

**The reference values were not picked to get this result.** Cell 18 sets the main reading before the analysis:
- Mazzoni et al. (2007), hippocampal networks, definition 1 (tau 1.55, alpha 2.1). That paper says it used definition 1 for its later analysis.
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 495,533p docs/protocol.md; sed -n 639,700p docs/protocol.md; ls attempts 2>/dev/null | head; find . -name "timme-2016-criticality-01.yaml" -not -path "./node_modules/*"
```

```
### 6. Hand over for verification

Do not verify your own attempt. Give the verifier:

- the executed notebook with the conclusion cells and the summary removed;
- the helper module;
- the claims file.

`python tools/entry.py handover entries/<name>` builds these in
`executed/<name>/handover/` from the executed copy. The verifier also gets the
paper, under `paper/`, but checks the analysis against the claims file, and a
method detail the author took from the paper against the passage the author
cites. A place where the claims file misreads the paper is reported; the
revision adds it to `questions/<paper>.yaml` as a question for a reader, as in
step 1.6, and does not change the claim. A reader answers it after the
attempt, in an `answer` run started by hand; the claim's outcome stays as
tested on the claims file, and a later attempt takes up any change.

After the first round, fix what it found, re-run, and hand over the full
executed notebook for the second round. Record each round under
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/timme-2016-criticality-01.yaml; cat entries/timme-2016-criticality/README.md
```

```
<persisted-output>
Output too large (54.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/82a12614-d2ea-46de-8c35-d5de4575d600/tool-results/ba8jqbvbr.txt

Preview (first 2KB):
schema_version: 3
id: timme-2016-criticality-01
datasets:
- archive: crcns
  id: hc-8
  version: unversioned
  doi: 10.6080/K0PC308P
  relation: primary
paper: doi:10.3389/fphys.2016.00425
date: 2026-11-09
entry: timme-2016-criticality
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep -v -- -01.yaml | head; grep -l "round: 3" attempts/*.yaml | head -3
```

```
chen-2026-02.yaml
churchland-2010-02.yaml
churchland-2010-03.yaml
churchland-2010-04.yaml
economo-2018-02.yaml
fujimoto-2026-02.yaml
fujisawa-2008-02.yaml
gao-2025-02.yaml
gao-2025-03.yaml
gillon-2023-02.yaml
```

**Agent calls Bash**

```bash
cd attempts; grep -n "fig8-exponents-match-literature" -A40 timme-2016-criticality-01.yaml | head -80; grep -n "^verifications\|^- round\|^  round\|round:" timme-2016-criticality-01.yaml
```

```
31:    statistics, Figure 9), reference values for fig8-exponents-match-literature.
32-  source: Mazzoni et al. (2007), PLoS ONE 2:e439, doi:10.1371/journal.pone.0000439 (full text read
33-    at Europe PMC, PMC1857824)
34-- what: Critical exponents tau, alpha and 1/sigma nu z of the critical data sets (main text after Eqs.
35:    1 to 3, and the Figure 2 legend), reference values for fig8-exponents-match-literature.
36-  source: Friedman et al. (2012), Phys. Rev. Lett. 108:208102, doi:10.1103/PhysRevLett.108.208102
37-    (accepted manuscript at link.aps.org/accepted/10.1103/PhysRevLett.108.208102)
38-outcomes:
39-- claim: culture-counts
40-  outcome: reproduced
41-  notebook: culture_criticality.ipynb
42-  output: claim:culture-counts
43-  measured:
44-  - 435
45-  - 39529
46-  - 91
47-  notes: The data set holds 435 recordings and 39529 neurons (data.nNeurons, equal to the number of
48-    spike trains in every file), as the paper states. The median number of neurons per recording is
49-    91 and the Terrell-Scott histogram mode 93.3. Firing rates over the first 59 min have 5th and
50-    95th percentiles of 0.04548 Hz and 7.70 Hz, inside the criterion's range of 0.045 to 22 Hz,
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 405,700p attempts/timme-2016-criticality-01.yaml
```

```
give, the cut keeps a median of 10 of 90 subset sizes in the real culture data and 74 in
    shuffled data, the cut complexity of one recording varies with a median coefficient of variation
    of 0.78 over repeated draws, and shuffling raises complexity, unlike Figures 10A and 12B. Without
    the cut the results agree with the paper. How often did the cut apply in the paper's culture
    analysis, and was it applied to the randomized data in the same way?
- kind: methods_unavailable
  statement: Question for the authors. Methods 2.4 give p_trans from 0.2 to 0.3 in increments of
    0.05, which cannot place a peak at 0.265 (Results 3.2); what grid was used for Figure 7?
verifications:
- date: '2026-11-09'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
  reviewed: Round 1. The three executed notebooks with the conclusion cells and the summaries removed,
    the helper modules hc8.py and models.py and the claims file, with the paper's full text. The verifier
    tested the helpers on synthetic inputs (complexity with 10 and 100 subsets, fdr, branching_new, wls_intercept,
    shape_collapse, plmle_full) and checked the archive's file list and the Data.zip MD5. It could not
    reach the toolbox's site. It reported seven problems; B1 (10 subsets per size make the cut complexity
    noisy) and B2 (fig7ab blocked although its susceptibility half fails) affect conclusions.
  results:
  - claim: fig3-chain-model-complexity
[... 276 more lines not kept]
```

**Agent**

Reading the record. One proposal (fig8-exponents-match-literature, blocked → reproduced), and the verifier agreed. Now locating every place the old outcome is described.

**Agent calls Bash**

```bash
cd  sed -n 700,760p attempts/timme-2016-criticality-01.yaml; grep -n "^[a-z_]*:" attempts/timme-2016-criticality-01.yaml; grep -ln "reviewed: Round 3" attempts/*.yaml | head -2
```

```
under the weakest randomization" leaves out that fig10b passes only under susceptibility reading
      (b) with Benjamini-Hochberg. The unlisted jitter deviation touches fig10b reading (a).
    response: The README now says the susceptibility behaves as reported under one of its two readings
      with one of the two corrections. The jitter now moves one spike at a time, as randomizeasdf2.m,
      and the sanity cell prints the fraction of spikes held in place (0.449, 0.135, 0.054 for 1-, 10-
      and 100-bin jitter). Re-run, reading (b) with Benjamini-Hochberg still passes (1-bin jitter
      corrected p 0.0227) and reading (a) still fails (0.091). Outcome unchanged.
  - claim: fig10c-curvature-randomization
    agrees: true
    outcome: partially_reproduced
    reason: Agrees with the outcome. The criterion defines no partial outcome; the record's partially
      reproduced follows fig11bd's rule, which the verifier finds reasonable. The jitter deviation
      touches this comparison, which fails under 1-bin jitter.
    response: Added the missing partial rule as a question for a reader. With the jitter ported one
      spike at a time, 1-bin jitter still raises the curvature (2.45, corrected p 0.313) and the other
      four lower it. Outcome unchanged.
  - claim: fig11ac-fit-range-randomization
    agrees: true
    outcome: reproduced
    reason: Agrees with the outcome as the criterion is written.
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 760,900p attempts/timme-2016-criticality-01.yaml; grep -n "reviewed: Round 3" -B4 -A25 attempts/bech-2026-01.yaml | head -50
```

```
only because of a few large values (Spearman 0.533), and the 180-recording run of round 1 found
      a significant 65% decrease. The outcome could flip with more recordings; running only the real
      and swapped conditions on more recordings would settle it.
    response: Added complexity_swap.ipynb, which runs the real and swapped data on 200 recordings (the
      40 give the same values). The rank sum test still finds no change (uncorrected p 0.933), the
      criterion's rule, so the outcome stays reproduced; Pearson r falls to 0.658, below the 0.7
      reading, so the statement's strong correlation does not hold on the larger set, as the notes
      say. All 435 would take about 85 min, over the notebook limit.
  - claim: fig12b-shuffle-lowers-complexity
    agrees: true
    outcome: not_reproduced
    reason: Agrees with the outcome as the criterion is written.
    response: Re-run with the jitter ported; shuffling does not use it and the numbers are unchanged.
      Outcome unchanged.
  - claim: fig3-chain-model-complexity
    agrees: true
    outcome: reproduced
    reason: Agrees with the outcome as the criterion is written.
    response: No change.
  - claim: fig5d-bethe-small-avalanches
[... 94 more lines not kept]
```

**Agent**

Now the README, notebook summary/conclusion cells, and any other mentions.

**Agent calls Bash**

```bash
cd  grep -n -i "blocked\|literature\|exponents-match\|Pasquale\|Mazzoni" entries/timme-2016-criticality/README.md; python - <<'E'
import json
nb=json.load(open('entries/timme-2016-criticality/culture_criticality.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if any(k in s for k in ['literature','Summary','summary','blocked','Conclusion']):
        print('=====',i,c['cell_type'],c.get('metadata',{}).get('tags'));print(s[:3000])
E
```

```
32:p_trans range with no peak. Two model claims are blocked for time.
===== 0 markdown None
# Timme et al. (2016) on CRCNS hc-8: avalanches, exponents, branching ratio and randomizations

Paper: Timme, Marshall, Bennett, Ripp, Lautzenhiser & Beggs (2016), "Criticality Maximizes
Complexity in Neural Tissue", Front. Physiol. 7:425, doi:10.3389/fphys.2016.00425. The claims file
`claims/timme-2016-criticality.yaml` was written from the version of record
(PMC5037237) with its supplement, and checked by a second reader.

Dataset: CRCNS hc-8, doi:10.6080/K0PC308P, read from the public bucket
`crcnsarchive/hc-8/live/Data.zip` (435 files `Data/CultureXDIVY.mat`). Version: CRCNS data sets
are not versioned, so the version is `unversioned` (docs/archives.md). The zip read is the one
whose MD5 the data set's `checksums.md5` gives as `bd4e2a8685df3e55e1a3c04fbe09d9ce`; the data
description is version 0.9 (Sept. 28, 2016). This is the only published copy (the bucket's
`hc-8/orig/` holds a draft description, no data), and the paper names no version, so it is the
one pinned.

This notebook covers the culture claims that do not need the complexity. The complexity claims are
in `complexity_culture.ipynb` and the model claims in `models.ipynb`. The measures port the NCC
MATLAB toolbox the paper cites (see `hc8.py`).
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/timme-2016-criticality/README.md; grep -n "literature\|blocked" entries/timme-2016-criticality/entry.yaml; sed -n 380,412p attempts/timme-2016-criticality-01.yaml | grep -n -i "literature\|Pasquale"
```

```
# Timme et al. (2016) on CRCNS hc-8

Tests the findings of Timme, Marshall, Bennett, Ripp, Lautzenhiser and Beggs (2016), "Criticality
Maximizes Complexity in Neural Tissue", Front. Physiol. 7:425 (doi:10.3389/fphys.2016.00425), on
CRCNS data set hc-8 (doi:10.6080/K0PC308P), the spike-sorted spontaneous activity of 435 recordings
from 28 dissociated rat hippocampal cultures. The files are read in place from the public bucket
`crcnsarchive/hc-8/live/Data.zip`; CRCNS data sets are not versioned, so the zip's MD5 from the
data set's `checksums.md5` pins it.

- `culture_criticality.ipynb`: counts, network ISI, avalanches, critical exponents with and without
  sub-sampling, branching ratios, susceptibility, shape collapse curvature and fit ranges, and how
  they change under randomization (all 435 recordings, about 39 min with 4 processes).
- `complexity_culture.ipynb`: neural complexity of the real and randomized data (40 recordings,
  100 subsets per size, about 31 min).
- `complexity_swap.ipynb`: complexity of the real and spike-swapped data alone on 200 recordings
  (about 40 min).
- `models.ipynb`: the chain model, the Bethe lattice and the cortical branching model (about 9 min).
- `hc8.py`: loading, and a Python port of the NCC MATLAB toolbox functions the paper used
  (`plparams`, `plmle`, `pvcalc`, `avprops`, `rebin`, `avgshapes`, `avshapecollapse`,
  `sizegivdurwls`, `complexity`, `randomizeasdf2`, `brestimate`). `models.py`: the models.
[... 17 more lines not kept]
```

**Agent**

Only one proposal, and the verifier agreed. The README already describes the result, so it needs no change. Applying the change to the record now.

**Agent calls Read**

```json
{
 "file_path": "attempts/timme-2016-criticality-01.yaml",
 "offset": 94,
 "limit": 30
}
```

```
94	- claim: fig8-exponents-match-literature
95	  outcome: blocked
96	  blocked_by: other
97	  notebook: culture_criticality.ipynb
98	  output: claim:fig8-exponents-match-literature
99	  notes: The test needs the exponents reported by Mazzoni et al. (2007), Pasquale et al. (2008) and
100	    Friedman et al. (2012). They were not retrieved before round 2, which verified the outcome as
101	    blocked. In the round-2 revision two of the three were read (inputs). For tau the sub-sampled
102	    mean 2.106 is closer than the full-system mean 2.491 to Mazzoni et al. (1.55, hippocampal
103	    networks, definition 1) and to Friedman et al. (1.6); for alpha 2.730 is closer than 2.928 to 2.1
104	    and 1.7. Every variant of the reference values (Mazzoni et al.'s other definitions and the leech
105	    networks, Friedman et al.'s Figure 2 sample) and the full system's bin for the sub-samples give
106	    the same. 1/sigma nu z from size given duration is 1.411 (full) and 1.360 (sub-sampled) against
107	    1.3 in Friedman et al. Both means remain 0.51 to 1.03 above the cited values. No open full text of
108	    Pasquale et al. (2008) was found (Europe PMC, Unpaywall, ScienceDirect, the University of Genoa
109	    repository), and its abstract gives no exponents.
110	  deviations:
111	  - Pasquale et al. (2008) is left out; with two of the three papers, most of the cited papers means
112	    both, and the third could not reverse a two-of-two result.
113	  - Which value of each paper is meant is not stated; the main reading takes Mazzoni et al.'s
[... 10 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/timme-2016-criticality-01.yaml",
 "old_string": "  outcome: blocked\n  blocked_by: other\n  notebook: culture_criticality.ipynb\n  output: claim:fig8-exponents-match-literature\n  notes: The test needs the exponents reported by Mazzoni et al. (2007), Pasquale et al. (2008) and\n    Friedman et al. (2012). They were not retrieved before round 2, which verified the outcome as\n    blocked. In the round-2 revision two of the three were read (inputs). For tau",
 "new_string": "  outcome: reproduced\n  notebook: culture_criticality.ipynb\n  output: claim:fig8-exponents-match-literature\n  notes: The test needs the exponents reported by Mazzoni et al. (2007), Pasquale et al. (2008) and\n    Friedman et al. (2012). They were not retrieved before round 2, which verified the outcome as\n    blocked. In the round-2 revision two of the three were read (inputs), and round 3 agreed with the\n    change to reproduced. For tau"
}
```

```
The file attempts/timme-2016-criticality-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/timme-2016-criticality-01.yaml",
 "old_string": "    et al.'s main-text values; the others are variants.\n  proposed:\n    outcome: reproduced\n    reason: The reference values of two of the three cited papers were read after round 2. For both\n      exponents and both papers, under every variant of the values and of the rebinning, the\n      sub-sampled mean is closer to the cited value than the full-system mean, so the sub-sampled\n      exponents agree better with the literature for most of the cited papers, as the criterion\n      asks (culture_criticality.ipynb, fig8-exponents-match-literature).\n",
 "new_string": "    et al.'s main-text values; the others are variants.\n"
}
```

```
The file attempts/timme-2016-criticality-01.yaml has been updated successfully.
```

**Agent**

Now the round-3 verification entry, appended at the end of the file.

**Agent calls Bash**

```bash
cd  tail -c 200 attempts/timme-2016-criticality-01.yaml | od -c | tail -3; cat >> attempts/timme-2016-criticality-01.yaml <<'E'
- date: '2026-12-08'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
  reviewed: Round 3. Only the change of outcome proposed after round 2, for
    fig8-exponents-match-literature, with the executed notebook culture_criticality.ipynb, the attempt
    record and the claims file. Report in transcripts/timme-2016-criticality/verifier-3-report.md.
  results:
  - claim: fig8-exponents-match-literature
    agrees: true
    outcome: reproduced
    reason: The means come from the data (cell 15, all 435 recordings) and cell 20 takes them from the
      fig8 table; nothing is re-entered by hand. The main reading of the reference values is set in
      cell 18 before the analysis, and the result does not depend on it; every other definition and
      preparation in Mazzoni et al., the Friedman et al. Figure 2 sample and the full-system-bin
      rebinning give the same, because all cited values lie below the midpoint between the two means
      (2.30 for tau, 2.83 or 2.64 for alpha). The verifier did not re-read the two papers, but a small
      transcription error could not change the outcome. Pasquale et al. (2008) cannot change it either
      (2 of 3 or 2 of 2), so leaving it out is a deviation, not a block. That both means remain 0.51 to
      1.03 above the cited values is accurate and does not affect the outcome, since the criterion asks
      only which mean is closer.
    response: Outcome set to reproduced, blocked_by and the proposal removed. The notebook's conclusion
      and summary say reproduced; the README already described the result.
E
```

```
0000260   .   2   8   .       O   u   t   c   o   m   e       u   n   c
0000300   h   a   n   g   e   d   .  \n
0000310
```

**Agent**

Now the notebook: intro table row, cell 18's last paragraph, cell 21 result, and the summary.

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
p='entries/timme-2016-criticality/culture_criticality.ipynb'
nb=json.load(open(p))
def rep(i,old,new):
    s=''.join(nb['cells'][i]['source']); assert old in s,(i,old); s=s.replace(old,new)
    nb['cells'][i]['source']=s.splitlines(keepends=True)
rep(0,"| fig8-exponents-match-literature | blocked in the record (round 2); tested here on two of the three cited papers, and a change is proposed |","| fig8-exponents-match-literature | tested on two of the three cited papers |")
rep(18,"""The outcome in the record stays
blocked, as round 2 verified it, and the change is proposed there.""","""Round 2 verified the outcome as
blocked, before the values were read; round 3 agreed with the change to reproduced.""")
rep(21,"**Result: reproduced on two of the three cited papers (the record keeps the round-2 outcome, blocked, and proposes reproduced).**","**Result: reproduced on two of the three cited papers.**")
rep(49,"| fig8-exponents-match-literature | blocked (round 2 outcome; reproduced is proposed from two of the three cited papers) |","| fig8-exponents-match-literature | reproduced (two of the three cited papers) |")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat entries/; grep -rn "propos" entries/timme-2016-criticality/*.ipynb entries/timme-2016-criticality/README.md | grep -v '"image\|outputs' | head
```

```
entries/timme-2016-criticality/culture_criticality.ipynb | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
entries/timme-2016-criticality/complexity_swap.ipynb:24:    "| fig12a-swap-preserves-complexity | tested on more recordings (the outcome is recorded from `complexity_culture.ipynb`; a change is proposed from here) |"
```

**Agent**

The diff is clean. complexity_swap.ipynb still says a change is proposed for fig12a, but the record has no such proposal, so that text is stale. Checking it.

**Agent calls Bash**

```bash
cd  git diff entries/ | head -60; grep -n "propos" entries/timme-2016-criticality/complexity_swap.ipynb entries/timme-2016-criticality/complexity_culture.ipynb entries/timme-2016-criticality/models.ipynb; grep -n "fig12a-swap" -A6 attempts/timme-2016-criticality-01.yaml | head -8
```

```
diff --git a/entries/timme-2016-criticality/culture_criticality.ipynb b/entries/timme-2016-criticality/culture_criticality.ipynb
index 169aaad..a77ff82 100644
--- a/entries/timme-2016-criticality/culture_criticality.ipynb
+++ b/entries/timme-2016-criticality/culture_criticality.ipynb
@@ -30,7 +30,7 @@
     "| fig2d-network-isi | tested |\n",
     "| fig2e-avalanche-count | tested |\n",
     "| fig8-subsampling-exponents | tested |\n",
-    "| fig8-exponents-match-literature | blocked in the record (round 2); tested here on two of the three cited papers, and a change is proposed |\n",
+    "| fig8-exponents-match-literature | tested on two of the three cited papers |\n",
     "| fig8-sigmanuz-methods-agree | tested |\n",
     "| eq4-exponent-relation | tested |\n",
     "| eq4-relation-randomized | tested |\n",
@@ -430,8 +430,8 @@
     "  the abstract gives no exponents. It is left out.\n",
     "\n",
     "The criterion counts the cited papers that report each exponent; with two of three, \"most\" needs\n",
-    "both, and a third paper could not reverse a two-of-two result. The outcome in the record stays\n",
-    "blocked, as round 2 verified it, and the change is proposed there."
+    "both, and a third paper could not reverse a two-of-two result. Round 2 verified the outcome as\n",
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('entries/timme-2016-criticality/complexity_swap.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print('=====',i);print(''.join(c['source'])[:2500])
E
```

```
===== 0
# Timme et al. (2016) on CRCNS hc-8: complexity under spike swapping on more recordings

Paper: Timme et al. (2016), Front. Physiol. 7:425, doi:10.3389/fphys.2016.00425; claims file
`claims/timme-2016-criticality.yaml` (version of record, PMC5037237, with the supplement). Dataset:
CRCNS hc-8, doi:10.6080/K0PC308P, `hc-8/live/Data.zip` (MD5 `bd4e2a8685df3e55e1a3c04fbe09d9ce` in the
data set's `checksums.md5`), version `unversioned`: CRCNS data sets carry no versions and this is the
only published copy (see `culture_criticality.ipynb`).

`complexity_culture.ipynb` decides fig12a-swap-preserves-complexity on 40 recordings, because it
computes the complexity of all eight conditions. The verifier of the second round asked for the
real and swapped conditions alone on more recordings. This notebook computes them, with the same
method and generators, on 200 recordings: the 40 of `complexity_culture.ipynb` (their values are
the same here) and 160 more drawn with a fixed seed. Each recording takes about 12 s of wall time
with 4 processes, so all 435 would take about 85 min, over the 60 min limit of a notebook.

| claim | here |
|---|---|
| fig12a-swap-preserves-complexity | tested on more recordings (the outcome is recorded from `complexity_culture.ipynb`; a change is proposed from here) |
===== 3
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
p='entries/timme-2016-criticality/complexity_swap.ipynb'
nb=json.load(open(p))
s=''.join(nb['cells'][0]['source']); old="; a change is proposed from here) |"; assert old in s
nb['cells'][0]['source']=s.replace(old,") |").splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat entries/; python tools/entry.py --help 2>&1 | head -20; date -u
```

```
entries/timme-2016-criticality/complexity_swap.ipynb     |  2 +-
 entries/timme-2016-criticality/culture_criticality.ipynb | 10 +++++-----
 2 files changed, 6 insertions(+), 6 deletions(-)
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.
[... 4 more lines not kept]
```

**Agent**

Record and notebook text are updated. Running the check first, then looking at how long the full run takes.

**Agent calls Bash**

```bash
cd  python tools/entry.py --help 2>&1 | sed -n 20,80p; python tools/entry.py check entries/timme-2016-criticality 2>&1 | tail -20
```

```
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
- each notebook has a cell tagged `sanity` that prints what was loaded;
- no notebook or helper embeds a large literal array or an encoded image, or
  reads a figure from somewhere else.

`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.
[... 29 more lines not kept]
```

**Agent**

Check passes with 0 errors. Before the full run, checking how long the last run took, since the four notebooks together may take close to 2 hours.

**Agent calls Bash**

```bash
cd  ls -la executed/timme-2016-criticality/ 2>&1; cat executed/timme-2016-criticality/.clean-run.json 2>/dev/null | head -40; nproc
```

```
total 440
drwxr-xr-x 3 runner runner   4096 Dec  8 07:15 .
drwxr-xr-x 3 runner runner   4096 Dec  8 07:26 ..
-rw-r--r-- 1 runner runner    811 Dec  8 07:15 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec  8 04:11 .venv
-rw-r--r-- 1 runner runner 109478 Dec  8 05:54 complexity_culture.ipynb
-rw-r--r-- 1 runner runner  63239 Dec  8 07:02 complexity_swap.ipynb
-rw-r--r-- 1 runner runner 211480 Dec  8 05:03 culture_criticality.ipynb
-rw-r--r-- 1 runner runner  37817 Dec  8 07:15 models.ipynb
-rw-r--r-- 1 runner runner    476 Dec  8 07:15 result.json
{
 "entry": "timme-2016-criticality",
 "hash": "ec5d70d0cdfa9064f4f6e2b0b37f1d62401994b8798ac6d12fa7cdc70f1a2d14",
 "finished": 1796714138,
 "results": [
  {
   "notebook": "culture_criticality.ipynb",
   "ok": true,
   "seconds": 3125,
   "sha256": "0e9a7c810b8a68ab8c8654ff940e9afb6797eac7208d255f723e61a7e97d563d"
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def \|clean-run\|reuse\|fresh\|max_minutes" tools/entry.py | head -80
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
32:copy. `run` asked again with nothing changed since reuses those copies and says
33:so, without executing anything; --fresh executes all the same.
65:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
77:    def __init__(self):
80:    def error(self, where, message: str) -> None:
85:def dataset_id(record: dict) -> str | None:
94:def dataset_ids(record: dict) -> list[str]:
99:def claims_paths() -> list[Path]:
105:def claims_target(data: dict) -> tuple:
110:def lookup(index: dict, attempt: dict):
119:def schema(name: str) -> Draft202012Validator:
130:def _parsed(text: str):
138:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
144:def load(report: Report, path: Path):
152:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
161:def _plain(value):
172:def code_of(notebook_path: Path) -> str:
179:def check(entry_dir: Path) -> Report:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 593,690p tools/entry.py; sed -n 729,790p tools/entry.py | grep -n "max.minutes\|default"
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 84 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "max-minutes|max_minutes",
 "path": "
 "glob": "!executed/**",
 "output_mode": "content"
}
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/82a12614-d2ea-46de-8c35-d5de4575d600/tool-results/toolu_014UJ1oBnoe6ouF5YaPbTpZ1.txt

Preview (first 2KB):
docs/pilot-notes.md:410:limit is now 60 minutes a notebook (`tools/entry.py --max-minutes`), with CI's
tests/test_entry_tool.py:212:    assert tool.run(repo / "entries" / "demo", out, timeout=60, max_minutes=30) == 0
tools/entry.py:29:that takes longer than --max-minutes fails, even if it ran without error.
tools/entry.py:559:                   max_minutes: float) -> int:
tools/entry.py:565:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
tools/entry.py:612:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
tools/entry.py:623:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
tools/entry.py:630:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
tools/entry.py:632:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
tools/entry.py:668:        if ok and seconds > max_minutes * 60:
tools/entry.py:670:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
tools/entry.py:737:    parser.add_argument("--max-minutes", type=float, default=60,
tools/entry.py:778:                              args.timeout, args.max_minutes)
tools/entry.py:788:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
transcripts/qi-2026/author-answers.md:204:4066:373:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
transcripts/qi-2026/author-revise-1.md:2323:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float) -> int:
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "entry.py all\|entry.py run\|max-minutes" transcripts/timme-2016-criticality/author-revise-2*.md 2>/dev/null | grep -v "^.*usage" | tail -15; ls transcripts/timme-2016-criticality/
```

```
transcripts/timme-2016-criticality/author-revise-2-report.md:3:**How the re-run was done.** The four notebooks together take about 2 h 20 min, which is longer than one foreground command can run (2 h). So instead of a single `entry.py all`, I ran `entry.py run` twice. Each time I trimmed `entry.yaml` to two notebooks, then put the full file back and ran `entry.py check` on it. All four notebooks pass:
transcripts/timme-2016-criticality/author-revise-2.md:2306:cd ../.. && date -u && time python tools/entry.py all entries/timme-2016-criticality 2>&1 | tail -20; date -u
transcripts/timme-2016-criticality/author-revise-2.md:2330:date -u && time python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -20; date -u
transcripts/timme-2016-criticality/author-revise-2.md:2359:cd ../.. && date -u && time python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -20; date -u
transcripts/timme-2016-criticality/author-revise-2.md:2726:Run with `python tools/entry.py all entries/timme-2016-criticality`.
transcripts/timme-2016-criticality/author-revise-2.md:3430:**How the re-run was done.** The four notebooks together take about 2 h 20 min, which is longer than one foreground command can run (2 h). So instead of a single `entry.py all`, I ran `entry.py run` twice. Each time I trimmed `entry.yaml` to two notebooks, then put the full file back and ran `entry.py check` on it. All four notebooks pass:
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; nohup setsid python tools/entry.py all entries/timme-2016-criticality > $TMPDIR/run.log 2>&1 < /dev/null & echo $! > $TMPDIR/run.pid; sleep 60; cat $TMPDIR/run.log; ps aux | grep -c "[n]bconvert"
```

```
Tue Dec  8 07:28:40 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
1
```

**Agent**

The run is going: environment built, first notebook (culture_criticality) executing. I'll poll about once an hour.

**Agent calls Bash**

```bash
sleep 3300; date -u; cat $TMPDIR/run.log | tail -5
```

```
Tue Dec  8 08:24:43 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
```

**Agent calls Bash**

```bash
sleep 600; date -u; tail -5 $TMPDIR/run.log; ps aux | grep "[n]bconvert" | grep -o "\-\-output [a-z_]*\.ipynb"
```

```
Tue Dec  8 08:34:46 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
```

**Agent calls Bash**

```bash
ps aux | grep -E "[e]ntry.py|[j]upyter|[i]pykernel" | cut -c1-250; ls -la --time-style=+%H:%M executed/timme-2016-criticality/ 2>/dev/null || ls -la --time-style=+%H:%M executed/timme-2016-criticality/
```

```
total 436
drwxr-xr-x 3 runner runner   4096 07:28 .
drwxr-xr-x 3 runner runner   4096 07:26 ..
drwxr-xr-x 5 runner runner   4096 07:28 .venv
-rw-r--r-- 1 runner runner 109478 05:54 complexity_culture.ipynb
-rw-r--r-- 1 runner runner  63239 07:02 complexity_swap.ipynb
-rw-r--r-- 1 runner runner 211480 05:03 culture_criticality.ipynb
-rw-r--r-- 1 runner runner  37817 07:15 models.ipynb
-rw-r--r-- 1 runner runner    476 07:15 result.json
```

**Agent calls Bash**

```bash
cd  cat entries/timme-2016-criticality/entry.yaml | grep -n "notebooks" -A20 | head -30
```

```
12:notebooks:
13-- path: culture_criticality.ipynb
14-  title: Avalanches, exponents, branching ratio and randomizations in the culture recordings
15-  runtime_minutes: 39
16-- path: complexity_culture.ipynb
17-  title: Complexity of the culture recordings and of their randomizations
18-  runtime_minutes: 31
19-- path: complexity_swap.ipynb
20-  title: Complexity of the real and spike-swapped data on 200 recordings
21-  runtime_minutes: 40
22-- path: models.ipynb
23-  title: The chain, Bethe lattice and cortical branching models
24-  runtime_minutes: 9
25-helpers:
26-- hc8.py
27-- models.py
28-related:
29-- id: crcns:hc-8/unversioned
30-  relation: uses_data
31-- id: doi:10.3389/fphys.2016.00425
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  E=entries/timme-2016-criticality/entry.yaml; cp $E $TMPDIR/entry.yaml.full; python - <<'P'
p='entries/timme-2016-criticality/entry.yaml'
s=open(p).read()
for nb in ['complexity_culture','complexity_swap']:
    import re
    s=re.sub(r"- path: %s\.ipynb\n(  .*\n)+?(?=- path|helpers)"%nb,"",s)
open(p,'w').write(s)
P
grep -n "path:" $E; date -u; python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -15; date -u; cp $TMPDIR/entry.yaml.full $E; git diff --stat $E
```

```
13:- path: culture_criticality.ipynb
16:- path: models.ipynb
Tue Dec  8 08:35:06 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
pass  culture_criticality.ipynb  (2190 s)
pass  models.ipynb  (478 s)
Tue Dec  8 09:19:39 UTC 2026
```

**Agent**

First piece passed in 45 min (culture_criticality 2190 s, models 478 s), faster than last time. It's 09:19, so there may be time for both remaining notebooks. Running complexity_swap next.

**Agent calls Bash**

```bash
cd  E=entries/timme-2016-criticality/entry.yaml; python - <<'P'
import re
p='entries/timme-2016-criticality/entry.yaml'
s=open(p).read()
for nb in ['complexity_culture','culture_criticality','models']:
    s=re.sub(r"- path: %s\.ipynb\n(  .*\n)+?(?=- path|helpers)"%nb,"",s)
open(p,'w').write(s)
P
grep -n "path:" $E; date -u; python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -15; date -u; cp $TMPDIR/entry.yaml.full $E; git diff --stat $E
```

```
13:- path: complexity_swap.ipynb
Tue Dec  8 09:19:44 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
pass  complexity_swap.ipynb  (2370 s)
Tue Dec  8 09:59:19 UTC 2026
```

**Agent**

complexity_swap passed (2370 s). It's 10:00, and complexity_culture took 51 min last time, which fits before 11:36. Running it.

**Agent calls Bash**

```bash
cd  E=entries/timme-2016-criticality/entry.yaml; python - <<'P'
import re
p='entries/timme-2016-criticality/entry.yaml'
s=open(p).read()
for nb in ['complexity_swap','culture_criticality','models']:
    s=re.sub(r"- path: %s\.ipynb\n(  .*\n)+?(?=- path|helpers)"%nb,"",s)
open(p,'w').write(s)
P
grep -n "path:" $E; date -u; python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -15; date -u; cp $TMPDIR/entry.yaml.full $E; git diff --stat $E
```

```
13:- path: complexity_culture.ipynb
Tue Dec  8 09:59:22 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
pass  complexity_culture.ipynb  (1777 s)
Tue Dec  8 10:29:05 UTC 2026
```

**Agent**

All four notebooks passed. Now checking the executed numbers against what the record cites, and that the full entry.yaml is restored and the check passes.

**Agent calls Bash**

```bash
cd  git diff --stat entries/ attempts/; python tools/entry.py check entries/timme-2016-criticality 2>&1 | tail -5; python - <<'P'
import json
nb=json.load(open('executed/timme-2016-criticality/culture_criticality.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code' and 'fig8-exponents-match-literature' in ''.join(c['source']):
        for o in c.get('outputs',[]):
            t=o.get('text') or ''.join(o.get('data',{}).get('text/plain',''))
            print(''.join(t)[:2500])
P
```

```
attempts/timme-2016-criticality-01.yaml            | 35 +++++++++++++++-------
 .../timme-2016-criticality/complexity_swap.ipynb   |  2 +-
 .../culture_criticality.ipynb                      | 10 +++----
 3 files changed, 31 insertions(+), 16 deletions(-)
0 error(s)
```

**Agent calls Bash**

```bash
cd  python - <<'P'
import json
nb=json.load(open('executed/timme-2016-criticality/culture_criticality.ipynb'))
for i in (15,20):
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(i,''.join(t)[:1800])
P
```

```
15   rebinning exponent  full_mean  full_sd  full_n  ss_mean  ss_sd  ss_n  rel_change
0       own      tau      2.491    0.623     435    2.106  0.407   435      -0.155
1       own    alpha      2.928    0.648     434    2.730  0.579   435      -0.068
2       own      sgd      1.411    0.157     434    1.360  0.226   435      -0.036
3       own   sc_exp      1.467    0.204     435    1.490  0.337   435       0.016
4     fixed      tau      2.491    0.623     435    1.745  0.465   435      -0.299
5     fixed    alpha      2.928    0.648     434    2.356  0.504   435      -0.195
6     fixed      sgd      1.411    0.157     434    1.383  0.206   435      -0.019
7     fixed   sc_exp      1.467    0.204     435    1.517  0.297   435       0.034

[own bin] tau lower: True, tau SD lower: True; alpha lower: True, alpha SD lower: True; |change| sgd 0.036, shape collapse 0.016 (criterion < 0.10)

[fixed bin] tau lower: True, tau SD lower: True; alpha lower: True, alpha SD lower: True; |change| sgd 0.019, shape collapse 0.034 (criterion < 0.10)

all recordings with finite values (exclusion reading b):
tau full 2.491 +/- 0.623 (n=435) | sub-sampled (own bin) 2.106 +/- 0.407 (n=435)
alpha full 2.928 +/- 0.648 (n=434) | sub-sampled (own bin) 2.730 +/- 0.579 (n=435)
sgd full 1.411 +/- 0.157 (n=434) | sub-sampled (own bin) 1.360 +/- 0.226 (n=435)
sc_exp full 1.467 +/- 0.204 (n=435) | sub-sampled (own bin) 1.490 +/- 0.337 (n=435)

[... 27 more lines not kept]
```

**Agent**

The numbers match the record (tau 2.491/2.106, alpha 2.928/2.730, 1/σνz 1.411/1.360, 2 of 2 papers). Last check: timings the record quotes from printed outputs.

**Agent calls Bash**

```bash
cd  grep -n -o "[0-9.]* min[^a-z][^,;]*" attempts/timme-2016-criticality-01.yaml | sed -n 1,40p | grep -v "^4[0-9][0-9]:\|^[5-9][0-9][0-9]:"; python - <<'P'
import json,re
for n in ['complexity_culture','complexity_swap','culture_criticality','models']:
    nb=json.load(open(f'executed/timme-2016-criticality/{n}.ipynb'))
    for c in nb['cells']:
        for o in c.get('outputs',[]):
            t=''.join(o.get('text','') or '')
            for m in re.findall(r".{0,60}\d+\.\d+ min.{0,30}",t): print(n,'|',m)
P
```

```
49:59 min have 5th and
69:59 min to the mean network ISI
212:28.1 min with 4 processes (complexity_culture.ipynb
213:60 min limit of a notebook. The first version used 10 subsets on 180
361:60 min limit of a
387:59 min of each file
complexity_culture | 40 recordings in 26.9 min; peak memory of this process 
complexity_culture | 10 recordings x 3 draws x 2 subset numbers in 2.6 min
complexity_swap | 200 recordings in 39.3 min; peak memory of this process 
culture_criticality | 435 recordings analysed in 34.4 min; peak memory of this process 
culture_criticality | last spike time: 59.16 to 74.54 min
culture_criticality | layout (b) on Data/Culture25DIV27.mat: 1980 sub-samples in 1.9 min
models | ng models: 330 (30 per p_trans, 11 values, 300000 steps) in 7.1 min
models | run time of this notebook so far: 7.9 min; peak memory 0.32 GB
```

**Agent**

The record's fig10a notes still quote 28.1 min, and this run printed 26.9 min. Round 2 flagged exactly this kind of mismatch, so I'm updating it and checking the notebook prose for the same figure.

**Agent calls Bash**

```bash
cd  sed -n 210,214p attempts/timme-2016-criticality-01.yaml; grep -n "28\.1\|39\.3 min\|34\.[0-9] min\|7\.1 min\|1\.9 min\|2\.6 min" entries/timme-2016-criticality/*.ipynb entries/timme-2016-criticality/README.md attempts/timme-2016-criticality-01.yaml
```

```
deviations:
  - 40 of the 435 recordings, drawn with a fixed seed. With the 100 subsets per size of Methods 2.9
    the 40 recordings took 28.1 min with 4 processes (complexity_culture.ipynb, first code cell), so
    all 435 would exceed the 60 min limit of a notebook. The first version used 10 subsets on 180
    recordings.
entries/timme-2016-criticality/complexity_culture.ipynb:389:    "100 subsets per size of Methods 2.9 the 40 recordings took 28.1 min with 4 processes (first code\n",
attempts/timme-2016-criticality-01.yaml:212:    the 40 recordings took 28.1 min with 4 processes (complexity_culture.ipynb, first code cell), so
attempts/timme-2016-criticality-01.yaml:725:    reason: Agrees with the outcome. The Summary and the record say the run "took 34.2 min for 40
attempts/timme-2016-criticality-01.yaml:728:    response: The timing now quotes the printed value of the re-run (28.1 min) and the fold change is
```

**Agent**

The same 28.1 min sits in a complexity_culture markdown cell. I'll update both to this run's 26.9 min and re-execute complexity_culture, about 30 min, which still finishes before 11:36.

**Agent calls Bash**

```bash
cd  sed -i '212s/took 28\.1 min/took 26.9 min/' attempts/timme-2016-criticality-01.yaml; sed -i '389s/took 28\.1 min/took 26.9 min/' entries/timme-2016-criticality/complexity_culture.ipynb; git diff entries/timme-2016-criticality/complexity_culture.ipynb | grep "^[+-] "; sed -n 212p attempts/timme-2016-criticality-01.yaml
E=entries/timme-2016-criticality/entry.yaml; python - <<'P'
import re
p='entries/timme-2016-criticality/entry.yaml'
s=open(p).read()
for nb in ['complexity_swap','culture_criticality','models']:
    s=re.sub(r"- path: %s\.ipynb\n(  .*\n)+?(?=- path|helpers)"%nb,"",s)
open(p,'w').write(s)
P
grep -n "path:" $E; date -u; python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -5; date -u; cp $TMPDIR/entry.yaml.full $E; git diff --stat $E; python tools/entry.py check entries/timme-2016-criticality 2>&1 | tail -3
```

```
-    "100 subsets per size of Methods 2.9 the 40 recordings took 28.1 min with 4 processes (first code\n",
+    "100 subsets per size of Methods 2.9 the 40 recordings took 26.9 min with 4 processes (first code\n",
    the 40 recordings took 26.9 min with 4 processes (complexity_culture.ipynb, first code cell), so
13:- path: complexity_culture.ipynb
Tue Dec  8 10:29:32 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
pass  complexity_culture.ipynb  (1838 s)
Tue Dec  8 11:00:15 UTC 2026
0 error(s)
```

**Agent calls Bash**

```bash
cd  python - <<'P'
import json,re
nb=json.load(open('executed/timme-2016-criticality/complexity_culture.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        t=''.join(o.get('text','') or '')
        for m in re.findall(r"40 recordings in [\d.]+ min",t): print(m)
P
git status --short entries attempts
```

```
40 recordings in 27.7 min
 M attempts/timme-2016-criticality-01.yaml
 M entries/timme-2016-criticality/complexity_culture.ipynb
 M entries/timme-2016-criticality/complexity_swap.ipynb
 M entries/timme-2016-criticality/culture_criticality.ipynb
```

**Agent calls Bash**

```bash
cd  sed -i '212s/took 26\.9 min/took about 28 min/' attempts/timme-2016-criticality-01.yaml; sed -i '389s/took 26\.9 min/took about 28 min/' entries/timme-2016-criticality/complexity_culture.ipynb; sed -n 211,214p attempts/timme-2016-criticality-01.yaml; sed -n 388,391p entries/timme-2016-criticality/complexity_culture.ipynb
E=entries/timme-2016-criticality/entry.yaml; python - <<'P'
import re
p='entries/timme-2016-criticality/entry.yaml'
s=open(p).read()
for nb in ['complexity_swap','culture_criticality','models']:
    s=re.sub(r"- path: %s\.ipynb\n(  .*\n)+?(?=- path|helpers)"%nb,"",s)
open(p,'w').write(s)
P
date -u; python tools/entry.py run entries/timme-2016-criticality 2>&1 | tail -3; date -u; cp $TMPDIR/entry.yaml.full $E; git diff --stat $E; python tools/entry.py check entries/timme-2016-criticality 2>&1 | tail -2
```

```
- 40 of the 435 recordings, drawn with a fixed seed. With the 100 subsets per size of Methods 2.9
    the 40 recordings took about 28 min with 4 processes (complexity_culture.ipynb, first code cell), so
    all 435 would exceed the 60 min limit of a notebook. The first version used 10 subsets on 180
    recordings.
    "Differences from the paper's method: 40 of the 435 recordings, drawn with a fixed seed. With the\n",
    "100 subsets per size of Methods 2.9 the 40 recordings took about 28 min with 4 processes (first code\n",
    "cell), so all 435 would exceed the 60 min limit of a notebook. The first version used 10 subsets on\n",
    "180 recordings. `complexity_swap.ipynb` runs the real and swapped data alone on 200 recordings.\n",
Tue Dec  8 11:00:29 UTC 2026
Installed kernelspec registry-timme-2016-criticality in executed/timme-2016-criticality/.venv/share/jupyter/kernels/registry-timme-2016-criticality
pass  complexity_culture.ipynb  (1840 s)
Tue Dec  8 11:31:15 UTC 2026
0 error(s)
```

**Agent**

The verifier agreed with the one proposal, so one outcome changed and no proposals remain.

**Outcome changed**
- `fig8-exponents-match-literature`: blocked (other) → **reproduced**. I removed `blocked_by` and `proposed` from the record. The verifier agreed for these reasons: the means come from the data, every variant of the reference values gives the same answer, and the unread Pasquale et al. (2008) paper could not change the count (2 of 3 or 2 of 2).

**Proposals that stand:** none. That was the only one.

**Other changes**
- I recorded round 3 under `verifications` with that one claim: the verifier's agreement, its reasons in its own words, and my response.
- In `culture_criticality.ipynb` I updated the claim table, the method note, the result line and the summary to say reproduced. The README already described the result correctly, so it is unchanged.
- In `complexity_swap.ipynb`, the claim table still said "a change is proposed" for fig12a, but the record has no such proposal. I removed that phrase.
- The record and `complexity_culture.ipynb` quoted a run time of 28.1 min. Re-runs today printed 26.9 and 27.7 min, so both now say "about 28 min".

**Re-run.** All four notebooks pass, `entry.py check` reports 0 errors, and the fig8 numbers match the record (tau 2.491 vs 2.106, alpha 2.928 vs 2.730, 2 of 2 papers). I did not run the single `python tools/entry.py all` you asked for:
- A detached full run started at 07:28 was killed when its launching command returned, which lost an hour.
- The full set takes too long for one foreground command (2-hour limit), so I ran the notebooks in separate `entry.py run` calls, trimming `entry.yaml` each time and restoring it afterwards.
- Because the run was split, there is no single clean-run stamp covering all four notebooks.

Nothing is committed.

## End of run

40 turns, 244 minutes, $1.18 at API prices, result: success.
