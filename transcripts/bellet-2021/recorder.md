# bellet-2021 · recorder · run 51057760234

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py bellet-2021; ls -la transcripts/bellet-2021 summaries | head -60; grep -n -B12 -A25 'CJ9N-6CZ' targets/dandisets.json; wc attempts/bellet-2021-01.yaml claims/bellet-2021.yaml
```

**Agent calls Bash**

```bash
cat claims/bellet-2021.yaml
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22944491-5146-419d-b7d9-b7abc8b2840d/tool-results/bk8ak28eo.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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

**Agent calls Read**

```json
{
 "file_path": "attempts/bellet-2021-01.yaml"
}
```

```
1	schema_version: 3
2	id: bellet-2021-01
3	datasets:
4	- archive: ebrains
5	  id: cj9n-6cz
6	  version: v1
7	  doi: 10.25493/CJ9N-6CZ
8	  relation: primary
9	paper: doi:10.1101/2021.10.04.463064
10	date: '2026-12-22'
11	entry: bellet-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1235 more lines not kept]
```

```
<persisted-output>
Output too large (68.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22944491-5146-419d-b7d9-b7abc8b2840d/tool-results/b6csairlc.txt

Preview (first 2KB):
# Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
# "Spontaneously emerging internal models of visual sequences combine abstract and event-specific
# information in the prefrontal cortex".
# Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
# version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
# (Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
# supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.
#
# Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
# 10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
# Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
# Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
# (Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22944491-5146-419d-b7d9-b7abc8b2840d/tool-results/bk8ak28eo.txt; head -c 24000 $f
```

```
=== docs/pilot-notes/adams-2017-01.md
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
PD logged at home with the Tappy app, passes them through LDA and an
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22944491-5146-419d-b7d9-b7abc8b2840d/tool-results/bk8ak28eo.txt; tail -c +24001 $f
```

**Agent calls Bash**

```bash
head -c 29000 claims/bellet-2021.yaml | tail -c 27000
```

```
al because the CO2 shrimp at 20 min are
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
[... 221 more lines not kept]
```

```
aaaB or bbbA. Four blocks per session of about 200 trials
#   (frequent sequence aa, aB, bb, bA). The first 50 trials of a block are habituation, all of the
#   frequent sequence; of the other 150 (test trials) 20% are the rare sequence. Notation xY|xx is
#   an xY trial in an xx block. Rare is global deviant, xY is local deviant.
# - Variables: multi-unit spike times (MUA) per channel aligned to stimulus onsets, isolated single
#   units (11 per session on average in monkey A), stimulus identity, item number, block, date,
#   uncalibrated horizontal and vertical eye position, and trials aborted by a fixation break.
# - Control experiment: 2 sessions of monkey A with XXXX, XXXY, XYYZ and WXYZ chunks drawn from 948
#   grayscale images, deposited on its own at Figshare doi:10.6084/m9.figshare.24311929.v1. The
#   local-global data are at Figshare doi:10.6084/m9.figshare.24311767.v1. The description of
#   EBRAINS CJ9N-6CZ names the local-global recordings only (vlPFC, with parietal recordings that
#   this paper does not report), so the control claims are marked data elsewhere.
#
# Shared method, cited by number in the criteria.
# - M1, firing rates (Data preprocessing; code preprocessing.ipynb). Spike counts in non-overlapping 25
#   ms bins, as rates, smoothed with a Gaussian of 50 ms standard deviation. From the code, bins run
#   from -0.3 s to 1.6 s after the last onset, 4 standard deviations are cut at each edge, which
#   leaves about -0.1 to 1.4 s, and a bin is plotted at its end. For Figures 6 and S5 the Methods
#   give another rate, a moving average window of 50 ms moved in steps of 10 ms (see V6).
# - M2, normalisation (code only). Each channel is z-scored over all trials and bins of its session.
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/bellet-2021.yaml | grep -vE '^\s+(rationale)' | head -c 29000
```

```
d 10 of monkey H
  depends_on:
  - fig3di-local-deviance
  expected:
  - quantity: time of peak global deviance decoding, monkey A
    value: 0.5
    tolerance: 0.06
    unit: s
  - quantity: time of peak global deviance decoding, monkey H
    value: 0.5
    tolerance: 0.06
    unit: s
  criterion: Global axis, one regression per bin after the last onset, M1 to M5. Peak of the session-average
    AUROC. Reproduced when in both monkeys decoding is significant above chance, the peak is later than
    that of local deviance and its time is within tolerance (60 ms, for the reason given in fig3di-local-deviance);
    partially reproduced when decoding is significant and its peak later than the local one in both,
    but a peak time is outside tolerance, or when all holds in one monkey only. Figure 3J has a broad
    maximum, so the range of bins within 0.01 of the peak is reported. Variants V1 and V2.
- id: fig3ej-biphasic
  statement: Activity along the global deviance axis was biphasic. Until about 300 ms (200 ms in monkey
[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/bellet-2021/author-report.md; ls transcripts/bellet-2021
```

```
The attempt on Bellet et al. is finished through step 6. Of 38 claims, 26 are reproduced, 7 partially reproduced, 2 not reproduced and 3 blocked. Both notebooks pass in the locked environment, `check` reports 0 errors, and the handover is written. I committed nothing and did not verify my own work.

## 1. Outcomes

Claims marked † change outcome under some of the five seeds.

| Claim | Outcome | Main result |
|---|---|---|
| tables2-trial-counts | not reproduced | 0 of 16 totals match with habituation trials, 16 of 16 without (asked of a reader) |
| fig2d-selectivity-types | partial | 2 of 4 shares in tolerance |
| fig2-selectivity-variables | reproduced | order holds; 2 of 6 values outside tolerance |
| figs2-informative-channels | not reproduced | at most 2 of 6 named channels rank first |
| fig3af-stimulus-identity | partial | peaks at least 0.93 for items 1 to 3; last item 0.83 and 0.87 |
| fig3bg-serial-position | reproduced | all positions above 0.25, first and last highest |
| fig3bg-first-item-reactivation | reproduced | +0.295 and +0.227 |
| figs3-last-item-incomplete-trials | reproduced | under one of two windows |
| fig3ch-global-context | reproduced | 0.62 to 0.65 before onset |
| tables3-s4-context-channels | reproduced | 8 of 8 counts, with Holm-Sidak and test trials |
| figs4ab-example-channels | reproduced | 4 of 4, channels counted from 0 |
| fig3di-local-deviance | reproduced | 0.992 at 0.200 s, 0.921 at 0.175 s |
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bellet-2021; for f in claims-check answer author-answers verifier-1 ; do echo "=== $f"; cat $f-report.md; done | head -c 29500
```

```
=== claims-check
**Checker:** `claims/bellet-2021.yaml: 38 claims, 38 quotes, 28 statistical values, 0 problems`. It gave the same result before and after my edits.

I checked the claims against the main text, the Methods, the legends, the tables, Figures 3 to 6 and S3 to S6, and the authors' code at v1.2. I did not open the dataset's data. No statement, expected value, tolerance or id changed, and no claims were added or removed. The main findings each have a claim, and none comes from outside the paper.

## Changes by claim
- **Header (M1, new variant V6), `figs5cd-interactions-main-effects`, `figs5ab-deviance-without-eye-movements`:** the Methods compute Figure S5 rates with a 50 ms moving window in 10 ms steps. The file had missed this. It is now the main method, and the Figure 3 rates are a variant.
- **`fig5-generalization-context`, `-local-deviance`, `-global-deviance`:** the same-pair test listed n as all 6 and 10 sessions. Monkey A had 4 pairs in 6 sessions, so some sessions have no same-pair partner. The n and criteria now say so.
- **`fig3af-stimulus-identity`:** the 0.9 bound is now applied after rounding to one decimal, because monkey H's own peaks in Figure 3F sit at about 0.9. This slightly loosens the criterion.
- **`fig2d-selectivity-types`:** the p-value correction also covers the six effects, as in the code.
- **`fig6c-deviance-not-adaptation`:** p < 0.01 is printed for panel B only. For panel C it comes from the code.
- **`figs6-change-decoder`:** the code leaves out 567 images in turn for this decoder, not 757.
- **`participation-ratio`:** I repaired an incomplete sentence; the method is the same.
- **Header, O1:** added that Table S1 does not exactly give the Results percentages.

## Still open
- **Selectivity percentages:** Table S1 gives about 38% classical selectivity, against 33% in the Results. The table rounds its p-values and lists 66 neurons, where the code prints 67. The expected values stay those of the Results.
- **Unprinted p-values
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/bellet-2021; for f in author-revise-1 verifier-2 author-revise-2 ; do echo "=== $f"; cat $f-report.md; done | head -c 29500
```

```
/bin/bash: line 1: cd: transcripts/bellet-2021: No such file or directory
=== author-revise-1
Round 1 is recorded for `bellet-2021-01`. The verifier agreed with all 38 outcomes, and none changed: 28 reproduced, 6 partially reproduced, 1 not reproduced, 3 blocked. The final clean run of both notebooks passed (10 and 21 minutes) and the entry's checks report no errors. I have not committed or pushed anything.

**One flag changed.** `participation-ratio` stays partially reproduced but is now marked seed-sensitive.

**The two points that could have changed an outcome**
- **Across-session null (Figure 5):** I added label shuffles shared by all training axes, which is how the Methods word it, next to the code's separate shuffles. Both give the same outcomes. Context generalization in monkey H stays significant, but it is weak and not consistent across sessions (p = 0.24).
- **Participation ratio:** the code's measure now uses the code's own item decoder. 14 of 16 values are within tolerance, up from 12, and one of the five seeds would give a full reproduction.

**Other checks added**
- **Context decoding:** with whole blocks held out, context is not decoded before the sequence in either monkey. The check is hard on the claim, and the notebook says why. The outcome follows the criterion, but the caution is now stated.
- **Rare xx trials, monkey H:** the further deviation is 0.027, with an interval of -0.063 to 0.117, so it is not told from zero.
- **Habituation slopes:** halving the difference between blocks puts both slopes inside the paper's intervals. Neither the Methods nor the code does this, so the outcome stays partial.
- **Neuron selection:** the code's exact windows give 68 responsive neurons; the code itself prints 67.
- **Control experiment:** I tested the Methods' restriction on training images, and ranked and tested channels on separate halves of the trials. Under the restriction, the Figure 6C contrast is not significant.
- **Text:** I added the differences f
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'cj9n-6cz' targets/dandisets.json | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'cj9n-6cz' in v.lower() for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for k,v in o.items():
            if 'cj9n-6cz' in k.lower(): print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -n -A40 'id: fig6b-dev' claims/bellet-2021.yaml; tail -c 9000 claims/bellet-2021.yaml; cat summaries/README.md questions/bellet-2021.yaml; for f in adams-2017 aimon-2019 allen-2026 alonso-2020 bouabid-2026; do cat summaries/$f-01.md; done; git status --short; git log --format='%h %ad %s' --date=iso | head -20
```

```
grep: targets/dandisets.json: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
grep: claims/bellet-2021.yaml: No such file or directory
tail: cannot open 'claims/bellet-2021.yaml' for reading: No such file or directory
cat: summaries/README.md: No such file or directory
cat: questions/bellet-2021.yaml: No such file or directory
cat: summaries/adams-2017-01.md: No such file or directory
cat: summaries/aimon-2019-01.md: No such file or directory
cat: summaries/allen-2026-01.md: No such file or directory
cat: summaries/alonso-2020-01.md: No such file or directory
cat: summaries/bouabid-2026-01.md: No such file or directory
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -c 'cj9n-6cz' targets/dandisets.json; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'cj9n-6cz' in v.lower() for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for k,v in o.items():
            if 'cj9n-6cz' in k.lower(): print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -n -A300 'id: fig6b-dev' claims/bellet-2021.yaml; cat summaries/README.md; for f in adams-2017 aimon-2019 allen-2026 alonso-2020 bouabid-2026; do cat summaries/$f-01.md; echo; done; head -5 docs/pilot-notes/knierim-2000-02.md; grep -c . entries/bellet-2021/README.md
```

```
0
938:- id: fig6b-deviance-decoder
939-  statement: In the control experiment, a decoder of local deviance trained on XXXY against XXXX separated,
940-    for images left out of training, XXXY from XXXX, WXYZ from XXXX, and any transition from a single
941-    repeat.
942-  source: Figure 6B
943-  quote: All conditions could be decoded above chance level with p < 0.01 (random permutation test).
944-  statistics:
945-  - about: XXXY against XXXX
946-    test: random permutation test
947-    p: 0.01
948-    p_relation: <
949-    corrected: cluster-based, across time
950-    n: 2 sessions of monkey A
951-  - about: WXYZ against XXXX
952-    test: random permutation test
953-    p: 0.01
954-    p_relation: <
955-    corrected: cluster-based, across time
956-    n: 2 sessions of monkey A
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rn -i -l 'cj9n' --include=* . 2>/dev/null | grep -v '^./.git/' | head -20; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[:1])
s=json.dumps(d).lower()
for k in ('ebrains','bellet','c1f8fad9','2021.10.04.463064','24311767','catalystneuro'): print(k,s.count(k))
E
grep -rn -i 'cj9n' targets | cut -c1-1500 | head; grep -ln 'EBRAINS\|ebrains' docs/pilot-notes/* | head -5; grep -n '^The dataset was\|^The data' docs/pilot-notes/*.md | head -5; cat questions/bellet-2021.yaml | head -60; grep -n "findings\|too_large" docs/agents/recorder.md | head
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
./entries/bellet-2021/reproduce_bellet_2021.ipynb
./entries/bellet-2021/localglobal.py
./entries/bellet-2021/README.md
./entries/bellet-2021/entry.yaml
[... 79 more lines not kept]
```

**Agent**

`targets/dandisets.json` has no entry for this EBRAINS dataset; its entry is in `targets/ebrains.json`. I'm checking that one for a `catalystneuro` field before I write.

**Agent calls Bash**

```bash
sed -n 9560,9615p targets/ebrains.json; grep -c catalystneuro targets/ebrains.json; sed -n 1,80p docs/pilot-notes/domhof-2021-01.md; grep -n "runtime\|minutes" attempts/bellet-2021-01.yaml entries/bellet-2021/entry.yaml | head
```

```
"title": "Parameter tuning differentiates granule cell subtypes enriching transmission properties at the cerebellum input stage",
     "relation": "IsDocumentedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "cj9n-6cz",
   "kg_id": "c1f8fad9-0ea8-4a15-aace-e1c11c418f10",
   "name": "Ventrolateral prefrontal cortex and posterior parietal cortex multielectrode array recordings during local-global no-report task",
   "url": "https://search.kg.ebrains.eu/instances/c1f8fad9-0ea8-4a15-aace-e1c11c418f10",
   "doi": "10.25493/CJ9N-6CZ",
   "published_version": "v1",
   "latest": true,
   "versions": [
    "10.25493/CJ9N-6CZ"
   ],
   "released": "2024-02-09",
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9615,9660p targets/ebrains.json
cat > docs/pilot-notes/bellet-2021-01.md <<'E'
# bellet-2021, Bellet et al. 2021

Twenty-two claims reproduced on the dataset, six partially, one not reproduced
and three blocked, all three for missing data; the link claim
`tables2-trial-counts`, that the dataset holds the recordings of Table S2, is
counted apart and reproduced, as are the five claims on the control experiment
(`data: elsewhere`), tested on the paper's own Figshare deposit
(10.6084/m9.figshare.24311929.v1) and all reproduced. No outcome rests on an
assumption. Both verification rounds agreed with all 38 outcomes, and nothing
was proposed after the second, so there was no third round. It pins v1; the
EBRAINS search service timed out, so a later version could not be ruled out
there, and DataCite lists only v1. The paper, Bellet et al., "Spontaneously
emerging internal models of visual sequences combine abstract and
event-specific information in the prefrontal cortex" (Cell Reports 43, 113952,
first posted as bioRxiv 2021.10.04.463064), records from Utah arrays in the
ventrolateral prefrontal cortex of two macaques, A and H, during a visual
local-global paradigm, and reports that population activity carries stimulus
identity, serial position, global context, and local and global deviance, that
context is learned during habituation and updated upon errors, and that these
codes generalize across image pairs. The claims were written from the version
of record and its supplement, and the paper's code (PFCSequenceModels v1.2) was
read for method details. Context, local deviance (peak AUROC 0.992 at 0.200 s
in A and 0.921 at 0.175 s in H), global deviance (0.712 at 0.550 s and 0.651 at
0.475 s), its biphasic course, the drop in context signal after a global
deviant and the generalization across image pairs reproduce. Several of these
hold with thin support: with whole blocks held out, a check that is not in the
paper, context is not decoded before the sequence (mean AUROC 0.505 and 0.484),
so it cannot be told from differences between single blocks; in monkey H
context generalizes to other image pairs at a peak of only 0.521, and the
further deviation of rare xx trials is 0.027 (-0.063 to 0.117); and the
Figure 6C contrast is not significant under the training restriction the
Methods describe. Of the partial claims, stimulus identity peaks at 0.830 for
the last item in monkey A, below the 0.9 the claims file set; two of four
selectivity shares are within tolerance; the habituation slopes, 0.0127 and
0.0064, are about twice the paper's 0.0069 and 0.0031 with similar Z values;
14 of 16 participation ratios are within 10% with the code's measure and none
with the Methods'; the cross-condition decoder meets its criterion in monkey A
under one of two class balances; and stimulus decoding drops by 12.8% and 11.3%
when interactions are added, against the 10% allowed. `figs2-informative-channels`
is not reproduced, as at most two of the six named channels rank first, and the
paper does not say how they were chosen. The three eye movement claims of
Figure S5A,B are blocked. Five outcomes change under some of the five seeds and
are marked seed-sensitive. One question went to a reader in
`questions/bellet-2021.yaml`, whether Table S2 leaves out the 50 habituation
trials of each block; the claims file was amended before round 1, which moved
`tables2-trial-counts` from not reproduced to reproduced, with all 16 session
totals and all 128 counts by trial type equal. Round 1 found that the surrogate
null of the Figure 5 claims might be too narrow, that the code's participation
ratio was run without the code's own item decoder, that the twofold slope was
unexplained and that random folds mix trials of the same blocks; in reply
shared label shuffles, the code's decoder (14 values within 10% in place of
12), rescaled slopes and the held-out blocks were added, and no outcome changed.
Round 2 listed eleven sentences the outputs did not support, among them rate
differences given as t values for `fig6d-diverse-mua`, and all were corrected or
backed by an added output. The two notebooks ran in 7.5 and 18 min at first and
542 and 941 s at the end, and none failed.

The dataset has no eye position, which the paper's analysis of eye velocity and
of deviance responses without eye movements needs for every trial, and the
Figshare deposit of the local-global data holds the same four files (major). In
9 of 16 sessions, 1 to 8 pairs of prefrontal channels have spikes in the same
5 ms bins, such as channels 22 and 24 (counted from 0) of H07 on 20200626, where
93% of the bins with a spike on the less active channel also have one on the
other (6% expected by chance), though the data descriptor says that simultaneous
events across channels were excluded; the files do not show the cause (major).
The parietal column PPC_MU, which the paper does not use, has no spikes on any
channel in session 20200306 of A11 and in the five 2020 sessions of H07, and the
files do not say so (major). The descriptor says that spike times are in ms from
1000 ms before the first stimulus, where the files hold seconds from -0.4 to 1.6
around the onset of each row's item, so the same spike appears in the rows of
several items; the columns are not described, and blockType is a code from 0 to 3
without a legend; four completed trials of A11 and one of H07 lack the row of
their second or third item, so the paper's code mixes in an item of another
trial; the table of isolated neurons of H07 lacks session 20191127; and the
descriptor gives a 500 to 6000 Hz FIR filter where the Methods give 600 to 3000
Hz Butterworth (all minor). In the paper, the Methods cite Benjamini-Hochberg
where the code applies Holm-Sidak, and only the second matches the reported
channel counts; the participation ratio of the Methods is not the one the code
computes; the "757 unique images" said to occur in both XXXY and XXXX chunks are
the images at the last item of any chunk, and 38 are the last item of both; the
code's second responsiveness window starts 50 ms before the last onset; and one
section gives 7 sessions for monkey A where Table S2, the code and the dataset
have 6. Four questions are put to the paper's authors: whether Holm-Sidak was
used for all reported counts, what scale the habituation slopes have, whether
classes were balanced when the cross-condition decoder was trained, and how the
most informative channels of Figure S2 were chosen.

The author's points on the protocol: a criterion that rested on a misreading of
Table S2 was applied as written, with the other count as a variant and a question
to a reader; the "critical" example of one train holding another unit's spikes
could apply to the shared spikes, which were rated major as the files do not show
the cause; it gives one seed per claim, but three Figure 6 claims reuse the
classifiers of `fig6b-deviance-decoder` under its seeds; the control data outside
the dataset were listed as an input and a related dataset and tested in their own
notebook; the run hash covers the README and `entry.yaml`, so entering the true
`runtime_minutes` forces another run, and the entry was run twice; and the filter
mismatch, found from documents alone, has no data to show in a cell and was
recorded as minor without one.
E
cat > summaries/bellet-2021-01.md <<'E'
Most of the paper's main findings held up in this data: prefrontal population activity carried the global context of visual sequences and responses to local and global deviants, and these codes generalized across image pairs. Context decoding cannot be separated from differences between single blocks, and its generalization was weak in one monkey. Three main findings held only in part: image identity was decoded less well for the last item, context coding grew over habituation at about twice the reported slope, probably a scaling the paper does not describe, and the shares of selective neurons matched only partly. The control experiment's evidence for deviance detection over adaptation reproduced with the published code's training set. Eye movement controls could not be tested because the dataset has no eye position.
E
wc -w summaries/bellet-2021-01.md; grep -nE '—|\*\*|\brather\b' docs/pilot-notes/bellet-2021-01.md summaries/bellet-2021-01.md; awk 'length>84' docs/pilot-notes/bellet-2021-01.md; git status --short docs summaries attempts claims entries targets; git diff --stat
```

```
"path": "data-descriptor_e1c11c418f10.pdf",
     "size": 117109,
     "etag": "c2d9cf54166ed3076a28c040dcdf88fe"
    }
   ],
   "species": [],
   "approaches": [
    "electrophysiology"
   ],
   "techniques": [
    "abstract image visual stimulation",
    "visual stimulation"
   ],
   "keywords": [
    "image sequence",
    "multi-unit activity"
   ],
   "brain_regions": [
    "prefrontal cortex",
    "parietal cortex"
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/bellet-2021-01.md'
s=open(p).read()
a="""0.0064, are about twice the paper's 0.0069 and 0.0031 with similar Z values;
"""
assert a in s
s=s.replace(a,"""0.0064, are about twice the paper's 0.0069 and 0.0031, which looks like a
constant scale factor whose source is unknown;
""")
open(p,'w').write(s)
E
cat > summaries/bellet-2021-01.md <<'E'
Most of the paper's main findings held up in this data: prefrontal population activity carried the global context of visual sequences and responses to local and global deviants, and these codes generalized across image pairs. Context decoding cannot be separated from differences between single blocks, and its generalization was weak in one monkey. Three findings held only in part: image identity was decoded less well for the last item, context coding grew over habituation at about twice the reported slope, possibly an undescribed scaling, and the shares of selective neurons matched only partly. The control experiment's evidence for deviance detection over adaptation reproduced with the published code's training set. Eye movement controls could not be tested, as the dataset lacks eye position.
E
wc -w summaries/bellet-2021-01.md; cat docs/pilot-notes/bellet-2021-01.md; git status --short docs summaries attempts claims entries targets
```

```
122 summaries/bellet-2021-01.md
# bellet-2021, Bellet et al. 2021

Twenty-two claims reproduced on the dataset, six partially, one not reproduced
and three blocked, all three for missing data; the link claim
`tables2-trial-counts`, that the dataset holds the recordings of Table S2, is
counted apart and reproduced, as are the five claims on the control experiment
(`data: elsewhere`), tested on the paper's own Figshare deposit
(10.6084/m9.figshare.24311929.v1) and all reproduced. No outcome rests on an
assumption. Both verification rounds agreed with all 38 outcomes, and nothing
was proposed after the second, so there was no third round. It pins v1; the
EBRAINS search service timed out, so a later version could not be ruled out
there, and DataCite lists only v1. The paper, Bellet et al., "Spontaneously
emerging internal models of visual sequences combine abstract and
event-specific information in the prefrontal cortex" (Cell Reports 43, 113952,
first posted as bioRxiv 2021.10.04.463064), records from Utah arrays in the
ventrolateral prefrontal cortex of two macaques, A and H, during a visual
local-global paradigm, and reports that population activity carries stimulus
identity, serial position, global context, and local and global deviance, that
context is learned during habituation and updated upon errors, and that these
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/bellet-2021-01.md'
ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([ps[0]]+[textwrap.fill(' '.join(x.split('\n')),80,break_long_words=False,break_on_hyphens=False) for x in ps[1:]])+'\n')
E
cat > summaries/bellet-2021-01.md <<'E'
Most of the paper's main findings held up in this data: prefrontal population activity carried the global context of visual sequences and responses to local and global deviants, and these codes generalized across image pairs. Context decoding cannot be separated from differences between single blocks, and its generalization was weak in one monkey. Three findings held only in part: image identity was decoded less well for the last item, context coding grew over habituation at about twice the reported slope, possibly an undescribed scaling, and the shares of selective neurons matched only partly. The control experiment's evidence for deviance detection over adaptation reproduced with the published code's training set. Eye movement controls could not be tested without eye position data.
E
wc -w summaries/bellet-2021-01.md; head -50 docs/pilot-notes/bellet-2021-01.md | tail -25; grep -nE '—|\*\*|\brather\b' docs/pilot-notes/bellet-2021-01.md summaries/bellet-2021-01.md
```

```
120 summaries/bellet-2021-01.md
support: with whole blocks held out, a check that is not in the paper, context
is not decoded before the sequence (mean AUROC 0.505 and 0.484), so it cannot be
told from differences between single blocks; in monkey H context generalizes to
other image pairs at a peak of only 0.521, and the further deviation of rare xx
trials is 0.027 (-0.063 to 0.117); and the Figure 6C contrast is not significant
under the training restriction the Methods describe. Of the partial claims,
stimulus identity peaks at 0.830 for the last item in monkey A, below the 0.9
the claims file set; two of four selectivity shares are within tolerance; the
habituation slopes, 0.0127 and 0.0064, are about twice the paper's 0.0069 and
0.0031, which looks like a constant scale factor whose source is unknown; 14 of
16 participation ratios are within 10% with the code's measure and none with the
Methods'; the cross-condition decoder meets its criterion in monkey A under one
of two class balances; and stimulus decoding drops by 12.8% and 11.3% when
interactions are added, against the 10% allowed. `figs2-informative-channels` is
not reproduced, as at most two of the six named channels rank first, and the
paper does not say how they were chosen. The three eye movement claims of Figure
S5A,B are blocked. Five outcomes change under some of the five seeds and are
marked seed-sensitive. One question went to a reader in
`questions/bellet-2021.yaml`, whether Table S2 leaves out the 50 habituation
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/and the shares of selective neurons matched only partly/and shares of selective neurons matched partly/' summaries/bellet-2021-01.md; wc -w summaries/bellet-2021-01.md; cat docs/pilot-notes/bellet-2021-01.md summaries/bellet-2021-01.md; git status --short docs summaries attempts claims entries
```

```
118 summaries/bellet-2021-01.md
# bellet-2021, Bellet et al. 2021

Twenty-two claims reproduced on the dataset, six partially, one not reproduced
and three blocked, all three for missing data; the link claim
`tables2-trial-counts`, that the dataset holds the recordings of Table S2, is
counted apart and reproduced, as are the five claims on the control experiment
(`data: elsewhere`), tested on the paper's own Figshare deposit
(10.6084/m9.figshare.24311929.v1) and all reproduced. No outcome rests on an
assumption. Both verification rounds agreed with all 38 outcomes, and nothing
was proposed after the second, so there was no third round. It pins v1; the
EBRAINS search service timed out, so a later version could not be ruled out
there, and DataCite lists only v1. The paper, Bellet et al., "Spontaneously
emerging internal models of visual sequences combine abstract and event-specific
information in the prefrontal cortex" (Cell Reports 43, 113952, first posted as
bioRxiv 2021.10.04.463064), records from Utah arrays in the ventrolateral
prefrontal cortex of two macaques, A and H, during a visual local-global
paradigm, and reports that population activity carries stimulus identity, serial
position, global context, and local and global deviance, that context is learned
during habituation and updated upon errors, and that these codes generalize
[... 82 more lines not kept]
```

**Agent**

# bellet-2021, Bellet et al. 2021

Twenty-two claims reproduced on the dataset, six partially, one not reproduced and three blocked, all three for missing data; the link claim `tables2-trial-counts`, that the dataset holds the recordings of Table S2, is counted apart and reproduced, as are the five claims on the control experiment (`data: elsewhere`), tested on the paper's own Figshare deposit (10.6084/m9.figshare.24311929.v1) and all reproduced. No outcome rests on an assumption. Both verification rounds agreed with all 38 outcomes, and nothing was proposed after the second, so there was no third round. It pins v1; the EBRAINS search service timed out, so a later version could not be ruled out there, and DataCite lists only v1. The paper, Bellet et al., "Spontaneously emerging internal models of visual sequences combine abstract and event-specific information in the prefrontal cortex" (Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064), records from Utah arrays in the ventrolateral prefrontal cortex of two macaques, A and H, during a visual local-global paradigm, and reports that population activity carries stimulus identity, serial position, global context, and local and global deviance, that context is learned during habituation and updated upon errors, and that these codes generalize across image pairs. The claims were written from the version of record and its supplement, and the paper's code (PFCSequenceModels v1.2) was read for method details. Context, local deviance (peak AUROC 0.992 at 0.200 s in A and 0.921 at 0.175 s in H), global deviance (0.712 at 0.550 s and 0.651 at 0.475 s), its biphasic course, the drop in context signal after a global deviant and the generalization across image pairs reproduce. Several of these hold with thin support: with whole blocks held out, a check that is not in the paper, context is not decoded before the sequence (mean AUROC 0.505 and 0.484), so it cannot be told from differences between single blocks; in monkey H context generalizes to other image pairs at a peak of only 0.521, and the further deviation of rare xx trials is 0.027 (-0.063 to 0.117); and the Figure 6C contrast is not significant under the training restriction the Methods describe. Of the partial claims, stimulus identity peaks at 0.830 for the last item in monkey A, below the 0.9 the claims file set; two of four selectivity shares are within tolerance; the habituation slopes, 0.0127 and 0.0064, are about twice the paper's 0.0069 and 0.0031, which looks like a constant scale factor whose source is unknown; 14 of 16 participation ratios are within 10% with the code's measure and none with the Methods'; the cross-condition decoder meets its criterion in monkey A under one of two class balances; and stimulus decoding drops by 12.8% and 11.3% when interactions are added, against the 10% allowed. `figs2-informative-channels` is not reproduced, as at most two of the six named channels rank first, and the paper does not say how they were chosen. The three eye movement claims of Figure S5A,B are blocked. Five outcomes change under some of the five seeds and are marked seed-sensitive. One question went to a reader in `questions/bellet-2021.yaml`, whether Table S2 leaves out the 50 habituation trials of each block; the claims file was amended before round 1, which moved `tables2-trial-counts` from not reproduced to reproduced, with all 16 session totals and all 128 counts by trial type equal. Round 1 found that the surrogate null of the Figure 5 claims might be too narrow, that the code's participation ratio was run without the code's own item decoder, that the twofold slope was unexplained and that random folds mix trials of the same blocks; in reply shared label shuffles, the code's decoder (14 values within 10% in place of 12), rescaled slopes and the held-out blocks were added, and no outcome changed. Round 2 listed eleven sentences the outputs did not support, among them rate differences given as t values for `fig6d-diverse-mua`, and all were corrected or backed by an added output. The two notebooks ran in 7.5 and 18 min at first and 542 and 941 s at the end, and none failed.

The dataset has no eye position, which the paper's analysis of eye velocity and of deviance responses without eye movements needs for every trial, and the Figshare deposit of the local-global data holds the same four files (major). In 9 of 16 sessions, 1 to 8 pairs of prefrontal channels have spikes in the same 5 ms bins, such as channels 22 and 24 (counted from 0) of H07 on 20200626, where 93% of the bins with a spike on the less active channel also have one on the other (6% expected by chance), though the data descriptor says that simultaneous events across channels were excluded; the files do not show the cause (major). The parietal column PPC_MU, which the paper does not use, has no spikes on any channel in session 20200306 of A11 and in the five 2020 sessions of H07, and the files do not say so (major). The descriptor says that spike times are in ms from 1000 ms before the first stimulus, where the files hold seconds from -0.4 to 1.6 around the onset of each row's item, so the same spike appears in the rows of several items; the columns are not described, and blockType is a code from 0 to 3 without a legend; four completed trials of A11 and one of H07 lack the row of their second or third item, so the paper's code mixes in an item of another trial; the table of isolated neurons of H07 lacks session 20191127; and the descriptor gives a 500 to 6000 Hz FIR filter where the Methods give 600 to 3000 Hz Butterworth (all minor). In the paper, the Methods cite Benjamini-Hochberg where the code applies Holm-Sidak, and only the second matches the reported channel counts; the participation ratio of the Methods is not the one the code computes; the "757 unique images" said to occur in both XXXY and XXXX chunks are the images at the last item of any chunk, and 38 are the last item of both; the code's second responsiveness window starts 50 ms before the last onset; and one section gives 7 sessions for monkey A where Table S2, the code and the dataset have 6. Four questions are put to the paper's authors: whether Holm-Sidak was used for all reported counts, what scale the habituation slopes have, whether classes were balanced when the cross-condition decoder was trained, and how the most informative channels of Figure S2 were chosen.

The author's points on the protocol: a criterion that rested on a misreading of Table S2 was applied as written, with the other count as a variant and a question to a reader; the "critical" example of one train holding another unit's spikes could apply to the shared spikes, which were rated major as the files do not show the cause; it gives one seed per claim, but three Figure 6 claims reuse the classifiers of `fig6b-deviance-decoder` under its seeds; the control data outside the dataset were listed as an input and a related dataset and tested in their own notebook; the run hash covers the README and `entry.yaml`, so entering the true `runtime_minutes` forces another run, and the entry was run twice; and the filter mismatch, found from documents alone, has no data to show in a cell and was recorded as minor without one.

---

Most of the paper's main findings held up in this data: prefrontal population activity carried the global context of visual sequences and responses to local and global deviants, and these codes generalized across image pairs. Context decoding cannot be separated from differences between single blocks, and its generalization was weak in one monkey. Three findings held only in part: image identity was decoded less well for the last item, context coding grew over habituation at about twice the reported slope, possibly an undescribed scaling, and shares of selective neurons matched partly. The control experiment's evidence for deviance detection over adaptation reproduced with the published code's training set. Eye movement controls could not be tested without eye position data.

---

`targets/dandisets.json` has no entry for this dataset. I read its entry in `targets/ebrains.json` instead; the `catalystneuro` field there is empty, so the notes leave out the conversion sentence.

## End of run

19 turns, 2 minutes, $1.39 at API prices, result: success.
