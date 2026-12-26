# anderson-2025 · recorder · run 51856586734

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py anderson-2025; ls -la transcripts/anderson-2025 summaries | head -60; wc attempts/anderson-2025-01.yaml claims/anderson-2025.yaml transcripts/anderson-2025/*.md
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55144f72-f425-4699-873d-507054cc30bd/tool-results/b847ubi9c.txt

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
cat attempts/anderson-2025-01.yaml
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55144f72-f425-4699-873d-507054cc30bd/tool-results/brpkcnqav.txt

Preview (first 2KB):
schema_version: 3
id: anderson-2025-01
datasets:
- {archive: dandi, id: "000888", version: 0.241014.2127, doi: 10.48324/dandi.000888/0.241014.2127, relation: primary}
- {archive: dandi, id: "000889", version: 0.241014.2127, doi: 10.48324/dandi.000889/0.241014.2127, relation: primary}
- {archive: dandi, id: "000485", version: 0.241014.2127, doi: 10.48324/dandi.000485/0.241014.2127, relation: primary}
- {archive: dandi, id: "000486", version: 0.241014.2127, doi: 10.48324/dandi.000486/0.241014.2127, relation: primary}
paper: doi:10.1371/journal.pcbi.1013134
date: 2026-12-25
entry: anderson-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/anderson-2025.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        s=json.dumps(o)
        if any(k in s for k in('000486','000485','000888','000889')):
            if any(isinstance(v,str) and '0004' in v or isinstance(v,str) and '0008' in v for v in o.values()): print(s[:3000])
            for k,v in o.items():
                if any(x in k for x in('000486','000485','000888','000889')): print(k,json.dumps(v)[:3000])
                else: w(v)
    elif isinstance(o,list):
        for x in o:w(x)
w(d)
E
```

**Agent calls Bash**

```bash
cat transcripts/anderson-2025/author-report.md
```

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55144f72-f425-4699-873d-507054cc30bd/tool-results/bey5f7sk7.txt

Preview (first 2KB):
# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
# and 000486.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# used. The flattened text drops the equations and the Data Availability statement, so both were read
# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
# the publisher; a value read from a figure by eye is marked as such.
#
# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
#
[... 12 more lines not kept]
```

```
I tested all 29 claims, and none is blocked: 22 are reproduced, 5 partially reproduced and 2 not reproduced. `entry.py check` gives 0 errors and the handover is written. I have not done a single uninterrupted `entry.py run` of the final entry (see section 4).

## 1. Outcomes

| Claims | Outcome |
|---|---|
| fig1c-temperature-position, fig1c-temperature-range | reproduced |
| fig1e-plaid-bout-vs-random, fig1e-plaid-vs-replay, fig1e-replay-no-difference | reproduced |
| fig2a-ibi-plaid-replay, fig2a-short-ibi-replay, fig2a-ibi-vs-baseline | reproduced |
| fig2b-displacement-plaid-replay, fig2b-displacement-vs-baseline, fig2c-turn-plaid-replay | reproduced |
| fig2c-turn-vs-baseline | reproduced, depends on the seed (p 0.0489 to 0.054) |
| figs1a-autocorrelation, figs1b-weight-decay, figs1c-epochs | reproduced |
| fig3b-auc-68 (0.703 and 0.692), fig3b-plaid-better-than-replay | reproduced |
| fig3c-mixed-sign, fig3e-wider-modulation, fig3f-sd-per-experiment | reproduced |
| figs1d-calibration, fig3c-larger-magnitude, fig3d-refractory-transition, fig3d-history-differences | partially reproduced; rest on an assumption and depend on the seed |
| fig3c-600ms-negative | not reproduced |
| classifier-inputs-link (the link claim I added) | partially reproduced |
| fig4-pca-variance (90.6%), fig4d-neurons-above-chance | reproduced |
| fig4d-inputs-need-10s | not reproduced, depends on the seed (one reading holds in 3 of 5 seeds) |

[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55144f72-f425-4699-873d-507054cc30bd/tool-results; head -c 24000 $F/b847ubi9c.txt | tail -c +1900 | head -c 22000
```

```
sis subset of 53 exactly
under its assumption. No reading of Table 7 comes within tolerance in any of
192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
class, cut from P_PD itself, which gives a large F by construction (118 of
120 Group A readings on random features); grouped by true status they do
not, and the record says the match is not evidence. Round 1 found that
circular grouping, that schemes b, c and e-b are biased upward, that the
Group B levodopa reading rested on an unmarked assumption, and that the
no-LDA arm is in effect a seven-model ensemble, as QDA failed in 436 of 480
group fits; in reply a random-feature baseline was added, the Fig 7 and Fig 9
question went to a reader in `questions/adams-2017.yaml`, and a new check of
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/55144f72-f425-4699-873d-507054cc30bd/tool-results; tail -c +24000 $F/b847ubi9c.txt
```

```
because the CO2 shrimp at 20 min are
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
[... 235 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/anderson-2025-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: anderson-2025-01
3	datasets:
4	- {archive: dandi, id: "000888", version: 0.241014.2127, doi: 10.48324/dandi.000888/0.241014.2127, relation: primary}
5	- {archive: dandi, id: "000889", version: 0.241014.2127, doi: 10.48324/dandi.000889/0.241014.2127, relation: primary}
6	- {archive: dandi, id: "000485", version: 0.241014.2127, doi: 10.48324/dandi.000485/0.241014.2127, relation: primary}
7	- {archive: dandi, id: "000486", version: 0.241014.2127, doi: 10.48324/dandi.000486/0.241014.2127, relation: primary}
8	paper: doi:10.1371/journal.pcbi.1013134
9	date: 2026-12-25
10	entry: anderson-2025
11	provenance:
12	  kind: agent
13	  accountable:
14	    name: CatalystNeuro
15	  agent:
16	    harness: Claude Code
17	    model: claude-opus-5-6
18	    protocol: pilot-20
19	  runner:
20	    platform: GitHub Actions
[... 836 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/anderson-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
2	# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
3	# and 000486.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
8	# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
9	# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
10	# used. The flattened text drops the equations and the Data Availability statement, so both were read
11	# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
12	# the publisher; a value read from a figure by eye is marked as such.
13	#
14	# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
15	# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
16	#
17	# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
18	# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
19	# 0.241014.2127 of each of the four. The analysis
20	# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
[... 761 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/anderson-2025; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and any(x in v for x in('000486','000485','000888','000889')) for v in o.values()): print(p,json.dumps(o)[:2500])
        for k,v in o.items():
            if any(x in k for x in('000486','000485','000888','000889')): print(p,k,json.dumps(v)[:2500])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for x in o:w(x,p)
w(d)
E
```

```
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
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
/targets {"dandiset": "000485", "name": "Thermal Plaid Experiments", "published_version": "0.241014.2127", "asset_count": 37, "size_gb": 1.3, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Danio rerio - Zebra fish"], "approaches": ["behavioral approach"], "papers": [{"doi": "10.1371/journal.pcbi.1013134", "title": "Sensorimotor integration enhances temperature stimulus processing", "relation": "IsDescribedBy", "resource_type": null, "preprint": false, "source": "description"}], "catalystneuro": []}
/targets {"dandiset": "000486", "name": "Thermal Plaid Replay Experiments", "published_version": "0.241014.2127", "asset_count": 36, "size_gb": 1.27, "data_standards": [], "species": [], "approaches": [], "papers": [{"doi": "10.1371/journal.pcbi.1013134", "title": "Sensorimotor integration enhances temperature stimulus processing", "relation": "IsDescribedBy", "resource_type": null, "preprint": false, "source": "description"}], "catalystneuro": []}
/targets {"dandiset": "000888", "name": "Thermal Plaid Experiments - steep gradients", "published_version": "0.241014.2127", "asset_count": 52, "size_gb": 1.83, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Danio rerio - Zebra fish"], "approaches": ["behavioral approach"], "papers": [{"doi": "10.1371/journal.pcbi.1013134", "title": "Sensorimotor integration enhances temperature stimulus processing", "relation": "IsDescribedBy", "resource_type": null, "preprint": false, "source": "description"}], "catalystneuro": []}
/targets {"dandiset": "000889", "name": "Thermal Plaid Replay Experiments - steep gradients", "published_version": "0.241014.2127", "asset_count": 52, "size_gb": 1.83, "data_standards": [], "species": [], "approaches": [], "p
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/anderson-2025; cat author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md
```

**Agent calls Bash**

```bash
cd transcripts/anderson-2025; cat verifier-1-report.md
```

```
## A. Outcomes

I compared the port with the authors' code at the cited commit. The archive lists 52, 52, 37 and 36 assets for the four pinned versions, all valid.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-temperature-position | reproduced | Median error against Equation 1 is 0.0069 in Plaid and 0.299 in Replay. There are 52 distinct partners with identical power sequences at a lag of 1 tracked frame (behavior [10]). |
| fig1c-temperature-range | reproduced | All three readings are within 0.3 C: 28.27/25.07, 28.19/25.13 and 28.27/25.07 C ([12]). |
| fig1e-plaid-bout-vs-random | reproduced | Medians are 0.1533 and 0.0840 C, z = 7.81, stable over seeds and both edge readings ([16]). |
| fig1e-plaid-vs-replay | reproduced | Medians are 0.1533 and 0.0789 C, z = 7.99 ([18]). |
| fig1e-replay-no-difference | reproduced | Medians are 0.0789 and 0.0798 C, p = 0.92. Every seed gives p ≥ 0.8 ([20]). |
| fig2a-ibi-plaid-replay | reproduced | KS = 0.0512, p = 0.278. The four readings give p of 0.278 to 0.346 ([24]). |
| fig2a-short-ibi-replay | reproduced | 0.793 in Plaid against 0.741 in Replay, same direction in every reading and variant ([26]). |
| fig2a-ibi-vs-baseline | reproduced | Both p < 1e-16. Medians are 0.604 and 0.636 s against 0.828 s, and all readings agree ([28]). |
| fig2b-displacement-plaid-replay | reproduced | KS = 0.0715, p = 0.228; the other reading gives 0.231 ([30]). |
| fig2b-displacement-vs-baseline | reproduced | p = 1.5e-11 and 0.0012. Medians are 2.11 and 1.98 mm against 1.71 mm ([32]). |
| fig2c-turn-plaid-replay | reproduced | p = 0.862 and 0.804 ([34]). |
| fig2c-turn-vs-baseline | reproduced, not robust | At the claim's seed, Plaid against baseline gives p = 0.054 (`start`) and 0.0525 (`both`), and Replay gives 0.137 and 0.121. Other seeds put the Plaid p on either side of 0.05 ([36]; B1). |
| figs1a-autocorrelation | reproduced | The mean curve reaches 0.5 at 1.398 s and zero at 3.713 s ([38]). |
| fig3b-auc-68 | reproduced | Media
[... 75 more lines not kept]
```

```
The round-1 revision is written and `entry.py check` gives 0 errors, but I did not complete the full `entry.py all` run you asked for. The notebooks together take about 3 h 35 min on this runner, longer than the 2 h limit on one foreground command. I ran each notebook separately to completion, with the environment and command that `all` uses.

- **Conclusions in the executed copies:** for every notebook except `behavior.ipynb`, I edited the conclusions after the run. Those executed copies have the current code and outputs but the older text, so the next `all` will run everything again.
- **Notebook time limit:** `networks.ipynb` took 63 min here, over the 60-min limit. On this kind of machine it needs `--max-minutes 80`.

## Outcomes
- **`figs1c-epochs`** changes from reproduced to partially reproduced, and is marked seed sensitive. I trained separate networks for 1 and 100 epochs, as the paper's code does. The median AUC is 0.6779 at 100 epochs and 0.6797 at 500, so the "no gain beyond 100" part fails.
- **`fig3e-wider-modulation` and `fig3f-sd-per-experiment`** stay reproduced but now rest on an assumption. At 100 epochs, removing the frames of excluded bouts reverses both.
- The other 26 outcomes are unchanged, and nothing is blocked.

## Added or corrected
- **Turn angles:** with 1,000,000 resamples, p is 0.0518 and 0.0504 (standard error 0.0002), so both edge readings settle just above 0.05.
- **Network readings at 100 epochs:** the other two edge readings and the no-exclusion variant are now run. `fig3c-600ms-negative` fails under every edge rule and holds without the exclusion, and the text now says so.
- **Calibration:** the failing part comes from a bin with a single Plaid frame, so the text no longer reads as worse calibration in Plaid.
- **Neuron classifier:** 200 label exchanges give p = 0.010.
- **Inputs at 10 s:** neither reading holds over the pooled 500 splits. Scored on the same splits, the inputs do about as well as the neurons at 10 s, so the evid
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/anderson-2025; cat verifier-2-report.md
```

```
/bin/bash: line 1: cd: transcripts/anderson-2025: No such file or directory
# Round 2 verification: anderson-2025-01

**Main problem.** The text of `networks.ipynb`, `network_readings.ipynb` and `hyperparameters.ipynb` [10]/[11], and the matching record notes, come from a different run than the printed outputs. One outcome changes: fig3d-history-differences is printed as `reproduced`, but it is concluded and recorded as partially reproduced. `behavior.ipynb` and `classifier.ipynb` agree with their outputs.

The claims file and the record both hold 29 claims. The record gives 21 reproduced, 6 partially reproduced and 2 not reproduced.

## 1. Outcomes and assumptions

I agree with 28 of the 29 stated outcomes.

**Disagree: fig3d-history-differences (partially_reproduced).**
- networks [29] prints `100 epochs: reproduced`. At -0.44 s the difference is +0.0355, with p = 0.0012 in the table of [26], below 0.002.
- The start-and-end reading is also printed as reproduced (network_readings [5]). Only the frames-removed reading is partial ([6]).
- The main-reading p at this point has been 0.0033 in round 1, 0.008 in the author's text and 0.0012 now. Draws of 25 fits give partial in 89.4% ([32]).
- On these outputs the outcome under the stated assumption is reproduced, and it is strongly run-dependent.

**Agree, with a qualification**

| Claim | Qualification |
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd summaries; tail -n +1 README.md alonso-2020-01.md allen-2026-01.md andrews-2024-01.md armstrong-2026-01.md; cd ..; cat entries/anderson-2025/README.md | head -80; head -c 2500 paper/10.1371-journal.pcbi.1013134.txt; ls questions | grep anderson; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && tail -n +1 summaries/README.md summaries/alonso-2020-01.md summaries/allen-2026-01.md summaries/andrews-2024-01.md; head -90 entries/anderson-2025/README.md; head -c 1500 paper/10.1371-journal.pcbi.1013134.txt; ls questions | grep anderson; git status --short; grep -n -i "abstract" -A12 paper/10.1371-journal.pcbi.1013134.txt | cut -c1-2500 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/anderson-2025-01.md <<'E'
# anderson-2025, Anderson et al. 2025

Nineteen claims reproduced on the datasets, five partially and one not
reproduced; the three claims that also use the authors' Zenodo deposit of
predicted neuron responses (`with_inputs`) are counted apart, with two
reproduced and one not reproduced, and the link claim `classifier-inputs-link`,
which the author added, is partially reproduced. No claim is blocked. Six
outcomes, all on the networks of Figure 3 and S1D Fig, rest on an assumption:
that a bout counts as near the edge by its start position, that the frames of
excluded bouts stay in the data, and that the networks had 100 epochs. The
first verification round agreed with all 29 outcomes; in reply `figs1c-epochs`
moved from reproduced to partially reproduced, as networks trained separately
for each number of epochs, which is what the paper's code trains, do not meet
its second part. The second round agreed with 28 and gave
`fig3d-history-differences` as reproduced where the record had partially
reproduced; the author kept it with the disagreement recorded, and no change
was proposed, so there was no third round. It pins version 0.241014.2127 of
each of the four dandisets. The paper, "Sensorimotor integration enhances
temperature stimulus processing" (PLOS Computational Biology,
doi:10.1371/journal.pcbi.1013134), compares larval zebrafish whose temperature
follows their position in the arena (Plaid) with yoked fish that receive the
same temperatures regardless of position (Replay), and reports similar swim
statistics, networks that predict swims slightly better and have larger
temperature coefficients in Plaid, and mixed-selectivity neurons whose
predicted activity separates the two conditions. The claims were written from
the version of record, and the paper's code (haesemeyer/plaid_pub) was read but
not run. All twelve claims of Figures 1 and 2 reproduce, `fig2c-turn-vs-baseline`
only just, with p = 0.0518 and 0.0504 for Plaid against baseline over 1,000,000
resamples. The networks give a median AUC of 0.7029 for Plaid and 0.6913 for
Replay against the paper's 68%, and Plaid is predicted better, though not with
the 10 s history that the Methods and the Figure 3A legend state. The more
negative coefficient 600 ms before a swim is not reproduced (-0.0404 against
-0.0383, p = 0.087 against a threshold of 0.002) under any form of the Methods'
4 mm edge exclusion, and holds without it; with the settings of the published
code (no exclusion, 10 epochs, 30 fits) all ten network claims are reproduced.
The wider modulation of bout frequency with the Plaid field (Figure 3E and 3F)
reproduces under the main reading but reverses after 100 epochs when the frames
of excluded bouts are removed. On the deposited responses, ten components
explain 90.61% of the variance and the neurons separate the conditions with a
median AUC of 0.5686; that the inputs match them only at 10 s is not
reproduced, with weak evidence, as one reading holds in three of five seeds.
The neuron models were not rerun, and no numba network fit was compared with
one in TensorFlow. Round 1 found that the other edge readings had been run only
at 10 epochs and that the failing part of `figs1d-calibration` rested on one
sparse bin; the readings were then run at 100 epochs with 15 fits, against 50
for the main reading. Round 2 found that the text of the network notebooks came
from a different run than their outputs: fits after 100 epochs differ slightly
between runners, most likely through approximate processor instructions, and at
the point that decides `fig3d-history-differences` p was 0.0012 on one and 0.008
on another. No notebook failed in the author's first runs. The notebooks were
run one at a time, as the full run exceeds the 2 h limit on one command, and
`networks.ipynb` took 64 min, over the 60-minute default.

The findings on the datasets are all minor. The plaid offset in the notes of
the 000888 files does not describe the laser pattern: Equation 1 fits the
recorded power at the fish's position with a median relative error of 0.0069
without the offset and 0.34 with it. The hyperparameter set (000485 and 000486)
was recorded with 50 to 1000 mW and a plaid period of 20 mm, where the Methods
give 500 to 2000 mW and 15 mm and mention no difference, and it holds 37 Plaid
and 36 Replay files, as Plaid 10 has no Replay file. The first 120 s of every
recording in 000888 and 000889 are missing: the phase before the laser holds 8
min, while the notes give a habituation of 600 s. The codes of the experimental
phase (0, 1 and 9) have no description in those files; the laser power shows
that they are habituation without laser, baseline and stimulus. In the paper,
the Methods limit the analysis to bouts at least 4 mm from the arena's edge, but
the published code has no such step, the deposited classifier inputs contain
those bouts, and the published KS statistics of Figure 2 match the files to
within 0.0007 when no bout is excluded. The networks' history is 1 s in the
Results and the code and 10 s in the Figure 3A legend and the Methods. In the
Zenodo deposit two of the 52 numbered pairs are swapped: Plaid_5 was yoked to
Replay_6 and Plaid_6 to Replay_5. Two questions are put to the paper's authors:
whether and how the edge exclusion was applied to the network data, and whether
the published networks were trained for 100 epochs, as S1C Fig states, or 10, as
the code sets.

The author's points on the protocol: a full run of about 140 minutes is longer
than one command may take, and it does not say how to run an entry in parts;
conclusions are written after the run, but any text edit invalidates the run
stamp; five seeds are required even for expensive network fits, and fewer or
smaller ones were used; it does not say whether other readings may use fewer
fits than the main one; it has no rule for the outcome when the Methods and the
published code disagree, and the Methods were followed with the code's version
shown; and it does not say where a problem in an authors' deposit outside the
listed datasets belongs, which was recorded as a finding about the paper.
E
cat > summaries/anderson-2025-01.md <<'E'
Most of the paper's main findings hold up in this data: zebrafish larvae swim much alike whether temperature follows their position or is replayed, yet networks predict their swims slightly better with that feedback. Feedback also widened the predicted modulation of swim frequency, though this reverses under one reading of the paper's edge exclusion. Larger temperature coefficients and a sharper end to the refractory period reproduced only in part, and more negative coefficients 600 ms before a swim did not, probably because the published code omits the edge exclusion the Methods describe. Predicted activity of mixed-selectivity neurons separated the two conditions. That temperature and behavior inputs match those neurons only when integrated over 10 s did not reproduce, but this depended on the random seed.
E
wc -w summaries/anderson-2025-01.md; grep -nE "—|rather|\*\*" docs/pilot-notes/anderson-2025-01.md summaries/anderson-2025-01.md; git status --short docs summaries; wc docs/pilot-notes/{anderson-2025-01,a[dil]*}.md | head; awk 'length>80' docs/pilot-notes/anderson-2025-01.md
```

```
125 summaries/anderson-2025-01.md
?? docs/pilot-notes/anderson-2025-01.md
?? summaries/anderson-2025-01.md
   84  1040  6117 docs/pilot-notes/anderson-2025-01.md
   93  1134  6600 docs/pilot-notes/adams-2017-01.md
   99  1230  7293 docs/pilot-notes/aimon-2019-01.md
  102  1255  7429 docs/pilot-notes/alasfour-2024-01.md
   99  1196  7247 docs/pilot-notes/allen-2026-01.md
  111  1459  8254 docs/pilot-notes/alonso-2020-01.md
   79   984  5690 docs/pilot-notes/alvarez-estevez-2022-01.md
  667  8298 48630 total
not run. All twelve claims of Figures 1 and 2 reproduce, `fig2c-turn-vs-baseline`
```

**Agent**

The notes are written. The summary came out at 125 words, over the 120 limit, so I'm tightening it.

**Agent calls Bash**

```bash
cat > summaries/anderson-2025-01.md <<'E'
Most of the paper's main findings hold up in this data: larval zebrafish swim much alike whether temperature follows their position or is replayed, yet networks predict swims slightly better with that feedback. Feedback also widened the predicted modulation of swim frequency, though one reading of the paper's edge exclusion reverses this. Larger temperature coefficients and a sharper end to the refractory period reproduced only in part. More negative coefficients 600 ms before a swim did not reproduce, likely because the published code lacks the edge exclusion the Methods describe. Predicted activity of mixed-selectivity neurons separated the conditions, but that raw inputs match it only when integrated over 10 s did not reproduce, a result that depends on the random seed.
E
wc -w summaries/anderson-2025-01.md; cat docs/pilot-notes/anderson-2025-01.md; git status --short docs summaries attempts claims entries
```

```
121 summaries/anderson-2025-01.md
# anderson-2025, Anderson et al. 2025

Nineteen claims reproduced on the datasets, five partially and one not
reproduced; the three claims that also use the authors' Zenodo deposit of
predicted neuron responses (`with_inputs`) are counted apart, with two
reproduced and one not reproduced, and the link claim `classifier-inputs-link`,
which the author added, is partially reproduced. No claim is blocked. Six
outcomes, all on the networks of Figure 3 and S1D Fig, rest on an assumption:
that a bout counts as near the edge by its start position, that the frames of
excluded bouts stay in the data, and that the networks had 100 epochs. The
first verification round agreed with all 29 outcomes; in reply `figs1c-epochs`
moved from reproduced to partially reproduced, as networks trained separately
for each number of epochs, which is what the paper's code trains, do not meet
its second part. The second round agreed with 28 and gave
`fig3d-history-differences` as reproduced where the record had partially
reproduced; the author kept it with the disagreement recorded, and no change
was proposed, so there was no third round. It pins version 0.241014.2127 of
each of the four dandisets. The paper, "Sensorimotor integration enhances
temperature stimulus processing" (PLOS Computational Biology,
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/ did not reproduce, a result that depends on the random seed\./ did not reproduce, depending on the random seed./; s/larval zebrafish swim much alike/larval zebrafish swim alike/' summaries/anderson-2025-01.md; wc -w summaries/anderson-2025-01.md; cat summaries/anderson-2025-01.md
```

```
117 summaries/anderson-2025-01.md
Most of the paper's main findings hold up in this data: larval zebrafish swim alike whether temperature follows their position or is replayed, yet networks predict swims slightly better with that feedback. Feedback also widened the predicted modulation of swim frequency, though one reading of the paper's edge exclusion reverses this. Larger temperature coefficients and a sharper end to the refractory period reproduced only in part. More negative coefficients 600 ms before a swim did not reproduce, likely because the published code lacks the edge exclusion the Methods describe. Predicted activity of mixed-selectivity neurons separated the conditions, but that raw inputs match it only when integrated over 10 s did not reproduce, depending on the random seed.
```

**Agent calls Bash**

```bash
sed -i 's/zebrafish swim alike whether/zebrafish swim similarly whether/' summaries/anderson-2025-01.md; wc -w summaries/anderson-2025-01.md; cut -c1-160 summaries/anderson-2025-01.md
```

```
117 summaries/anderson-2025-01.md
Most of the paper's main findings hold up in this data: larval zebrafish swim similarly whether temperature follows their position or is replayed, yet networks
```

**Agent**

I wrote `docs/pilot-notes/anderson-2025-01.md` and `summaries/anderson-2025-01.md` (117 words). I changed no other file, and nothing is committed. The `catalystneuro` field is empty for all four dandisets, so the notes do not carry the conversion sentence.

## Notes

# anderson-2025, Anderson et al. 2025

Nineteen claims reproduced on the datasets, five partially and one not reproduced; the three claims that also use the authors' Zenodo deposit of predicted neuron responses (`with_inputs`) are counted apart, with two reproduced and one not reproduced, and the link claim `classifier-inputs-link`, which the author added, is partially reproduced. No claim is blocked. Six outcomes, all on the networks of Figure 3 and S1D Fig, rest on an assumption: that a bout counts as near the edge by its start position, that the frames of excluded bouts stay in the data, and that the networks had 100 epochs. The first verification round agreed with all 29 outcomes; in reply `figs1c-epochs` moved from reproduced to partially reproduced, as networks trained separately for each number of epochs, which is what the paper's code trains, do not meet its second part. The second round agreed with 28 and gave `fig3d-history-differences` as reproduced where the record had partially reproduced; the author kept it with the disagreement recorded, and no change was proposed, so there was no third round. It pins version 0.241014.2127 of each of the four dandisets. The paper, "Sensorimotor integration enhances temperature stimulus processing" (PLOS Computational Biology, doi:10.1371/journal.pcbi.1013134), compares larval zebrafish whose temperature follows their position in the arena (Plaid) with yoked fish that receive the same temperatures regardless of position (Replay), and reports similar swim statistics, networks that predict swims slightly better and have larger temperature coefficients in Plaid, and mixed-selectivity neurons whose predicted activity separates the two conditions. The claims were written from the version of record, and the paper's code (haesemeyer/plaid_pub) was read but not run. All twelve claims of Figures 1 and 2 reproduce, `fig2c-turn-vs-baseline` only just, with p = 0.0518 and 0.0504 for Plaid against baseline over 1,000,000 resamples. The networks give a median AUC of 0.7029 for Plaid and 0.6913 for Replay against the paper's 68%, and Plaid is predicted better, though not with the 10 s history that the Methods and the Figure 3A legend state. The more negative coefficient 600 ms before a swim is not reproduced (-0.0404 against -0.0383, p = 0.087 against a threshold of 0.002) under any form of the Methods' 4 mm edge exclusion, and holds without it; with the settings of the published code (no exclusion, 10 epochs, 30 fits) all ten network claims are reproduced. The wider modulation of bout frequency with the Plaid field (Figure 3E and 3F) reproduces under the main reading but reverses after 100 epochs when the frames of excluded bouts are removed. On the deposited responses, ten components explain 90.61% of the variance and the neurons separate the conditions with a median AUC of 0.5686; that the inputs match them only at 10 s is not reproduced, with weak evidence, as one reading holds in three of five seeds. The neuron models were not rerun, and no numba network fit was compared with one in TensorFlow. Round 1 found that the other edge readings had been run only at 10 epochs and that the failing part of `figs1d-calibration` rested on one sparse bin; the readings were then run at 100 epochs with 15 fits, against 50 for the main reading. Round 2 found that the text of the network notebooks came from a different run than their outputs: fits after 100 epochs differ slightly between runners, most likely through approximate processor instructions, and at the point that decides `fig3d-history-differences` p was 0.0012 on one and 0.008 on another. No notebook failed in the author's first runs. The notebooks were run one at a time, as the full run exceeds the 2 h limit on one command, and `networks.ipynb` took 64 min, over the 60-minute default.

The findings on the datasets are all minor. The plaid offset in the notes of the 000888 files does not describe the laser pattern: Equation 1 fits the recorded power at the fish's position with a median relative error of 0.0069 without the offset and 0.34 with it. The hyperparameter set (000485 and 000486) was recorded with 50 to 1000 mW and a plaid period of 20 mm, where the Methods give 500 to 2000 mW and 15 mm and mention no difference, and it holds 37 Plaid and 36 Replay files, as Plaid 10 has no Replay file. The first 120 s of every recording in 000888 and 000889 are missing: the phase before the laser holds 8 min, while the notes give a habituation of 600 s. The codes of the experimental phase (0, 1 and 9) have no description in those files; the laser power shows that they are habituation without laser, baseline and stimulus. In the paper, the Methods limit the analysis to bouts at least 4 mm from the arena's edge, but the published code has no such step, the deposited classifier inputs contain those bouts, and the published KS statistics of Figure 2 match the files to within 0.0007 when no bout is excluded. The networks' history is 1 s in the Results and the code and 10 s in the Figure 3A legend and the Methods. In the Zenodo deposit two of the 52 numbered pairs are swapped: Plaid_5 was yoked to Replay_6 and Plaid_6 to Replay_5. Two questions are put to the paper's authors: whether and how the edge exclusion was applied to the network data, and whether the published networks were trained for 100 epochs, as S1C Fig states, or 10, as the code sets.

The author's points on the protocol: a full run of about 140 minutes is longer than one command may take, and it does not say how to run an entry in parts; conclusions are written after the run, but any text edit invalidates the run stamp; five seeds are required even for expensive network fits, and fewer or smaller ones were used; it does not say whether other readings may use fewer fits than the main one; it has no rule for the outcome when the Methods and the published code disagree, and the Methods were followed with the code's version shown; and it does not say where a problem in an authors' deposit outside the listed datasets belongs, which was recorded as a finding about the paper.

## Summary

Most of the paper's main findings hold up in this data: larval zebrafish swim similarly whether temperature follows their position or is replayed, yet networks predict swims slightly better with that feedback. Feedback also widened the predicted modulation of swim frequency, though one reading of the paper's edge exclusion reverses this. Larger temperature coefficients and a sharper end to the refractory period reproduced only in part. More negative coefficients 600 ms before a swim did not reproduce, likely because the published code lacks the edge exclusion the Methods describe. Predicted activity of mixed-selectivity neurons separated the conditions, but that raw inputs match it only when integrated over 10 s did not reproduce, depending on the random seed.

## End of run

19 turns, 1 minutes, $1.12 at API prices, result: success.
