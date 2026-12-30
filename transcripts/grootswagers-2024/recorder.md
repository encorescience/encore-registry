# grootswagers-2024 · recorder · run 52663895452

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; echo == knierim; head -3 docs/pilot-notes/knierim-2000-02.md; python tools/readme_row.py grootswagers-2024; ls -la transcripts/grootswagers-2024 summaries | head -60; wc attempts/grootswagers-2024-01.yaml claims/grootswagers-2024.yaml
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results/bx8us23la.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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

**Agent calls Bash**

```bash
cat claims/grootswagers-2024.yaml; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds004357' in v for v in o.values()): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if 'ds004357' in k: print(k,v)
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat attempts/grootswagers-2024-01.yaml
```

```
<persisted-output>
Output too large (57.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results/bsx6xb914.txt

Preview (first 2KB):
# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
# OpenNeuro ds004357.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
#
# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
[... 9 more lines not kept]
```

```
<persisted-output>
Output too large (72.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results/b46nlqr7b.txt

Preview (first 2KB):
schema_version: 3
id: grootswagers-2024-01
datasets:
  - archive: openneuro
    id: ds004357
    version: 1.0.1
    doi: 10.18112/openneuro.ds004357.v1.0.1
    relation: primary
paper: doi:10.1371/journal.pcbi.1011760
date: 2026-12-29
entry: grootswagers-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/grootswagers-2024 && for f in *-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results/br494thi4.txt

Preview (first 2KB):
=== author-report.md
The reproduction of doi:10.1371/journal.pcbi.1011760 on ds004357 (snapshot 1.0.1) is finished: all 33 claims are `reproduced`, and one of them depends on an assumption about the EEG reference. `entry.py check` gives 0 errors, both notebooks passed the clean run, and the handover is written. Nothing was committed and no claim was changed. I did not verify my own work.

## 1. Outcome per claim

Times are in ms. "Subsets" are the 120 leave-two-participants-out subsets, and BF is the Bayes factor.

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-features-decodable | reproduced | All four features at both rates; orientation starts after 90 ms, as in Table 1 |
| table1-feature-onsets | reproduced | 8 of 8 within tolerance, 7 equal |
| table1-feature-peaks | reproduced | 8 of 8 within tolerance, 7 equal |
| fig2a-peak-order | reproduced | Holds at both rates in 120 of 120 subsets |
| fig2a-orientation-weakest | reproduced | Peak 0.266 and 0.263; lowest in 16 of 16 participants |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms |
| fig2a-20hz-later-onset | reproduced | 72 to 80 for colour and contrast |
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; head -c 24000 $P/bx8us23la.txt
```

```
== docs/pilot-notes/abramson-2023-01.md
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; tail -c +24001 $P/bx8us23la.txt
```

```
8 ms; the paper has six pairs,
over all six coloured pairs the mean is 93.5 ms, outside, and with the labels
swapped the claw-like component would lead. Photobleaching after 30 s is 14.5%
for 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s
means, both inside, but ArcLight is inside under one reading of four, at about
half the paper's value. Every claim that needs a brain region (Figure 2, the
component sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the
ArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4
and TH and DDC claims lack their flies or their behaviour. The author's work
ran from 02:20 to about 03:28 UTC, and each full run of the first notebook took
11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development
runs failed on bugs in the notebook, both fixed. In the first revision a run of
all 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim
stayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over
the 60-minute limit, and the run kept with the record 13.2 min, as the read time
depends on the download speed from the archive; at the end the main notebook ran
in 625 s and `photobleaching.ipynb` in 794 s.

The TemplateAlignment folders hold the landmark coordinates in each fly's
background volume and that volume, but not the template's landmarks, the
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; head -c 28000 $P/br494thi4.txt
```

```
=== author-report.md
The reproduction of doi:10.1371/journal.pcbi.1011760 on ds004357 (snapshot 1.0.1) is finished: all 33 claims are `reproduced`, and one of them depends on an assumption about the EEG reference. `entry.py check` gives 0 errors, both notebooks passed the clean run, and the handover is written. Nothing was committed and no claim was changed. I did not verify my own work.

## 1. Outcome per claim

Times are in ms. "Subsets" are the 120 leave-two-participants-out subsets, and BF is the Bayes factor.

| Claim | Outcome | Main result |
|---|---|---|
| fig2a-features-decodable | reproduced | All four features at both rates; orientation starts after 90 ms, as in Table 1 |
| table1-feature-onsets | reproduced | 8 of 8 within tolerance, 7 equal |
| table1-feature-peaks | reproduced | 8 of 8 within tolerance, 7 equal |
| fig2a-peak-order | reproduced | Holds at both rates in 120 of 120 subsets |
| fig2a-orientation-weakest | reproduced | Peak 0.266 and 0.263; lowest in 16 of 16 participants |
| fig2a-onset-overlap | reproduced | The three intervals share 72 ms |
| fig2a-20hz-later-onset | reproduced | 72 to 80 for colour and contrast |
| fig2a-peaks-same-across-rates | reproduced | Differences of 4, 0, 0 and 0 |
| fig2a-higher-accuracy-667 | reproduced | All four features |
| fig2a-central-occipital | reproduced | 16 of 16 maps (wider channel set), 15 of 16 (narrower) |
| fig2a-double-peak | reproduced | All four features at both rates |
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; tail -c +28001 $P/br494thi4.txt
```

```
bour list from that layout would allow it.
- **Pre-stimulus SF points:** their times and Bayes factors are not printed.
- **S1 to S8 Figs:** the image files were not supplied, and I did not open the repository's versions.
=== verifier-2-report.md
**Verifier report, round 2: doi:10.1371/journal.pcbi.1011760 on ds004357 v1.0.1**

The claims file has 33 claims and the attempt record has 33 outcomes, all "reproduced". D = `reproduce_decoding.ipynb`, S = `reproduce_similarity.ipynb`; cell numbers are from this round.

## 1. Outcomes and assumptions

**I agree with all 33 outcomes.** I recomputed the group results from the accuracies now attached in D cell 113, using my own Bayes factor code. All feature and conjunction onsets, peaks, peak accuracies and counts of points with BF > 10 match the printed values. I did not recompute the interaction or time-generalisation Bayes factors.

These outcomes hold only under conditions, which the record states:

| Claim | Condition |
|---|---|
| fig2b-two-stages | Holds under the lenient reading (b) only; weak for orientation (D54). |
| disc-prolonged-decoding | Holds under reading (c) only, whose threshold is the registry's (D61). |
| fig4-no-orientation-interactions | Largest BF is 6.87 as recorded and 12.6 with the average reference (D78). |
| s6-interactions-20hz | Covers the five named interactions only (D84). |
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; head -c 28000 $P/b46nlqr7b.txt
```

```
schema_version: 3
id: grootswagers-2024-01
datasets:
  - archive: openneuro
    id: ds004357
    version: 1.0.1
    doi: 10.18112/openneuro.ds004357.v1.0.1
    relation: primary
paper: doi:10.1371/journal.pcbi.1011760
date: 2026-12-29
entry: grootswagers-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; tail -c +28001 $P/b46nlqr7b.txt | head -c 28000
```

```
. The Methods also say that decoding used "the 128 electrodes" (Stimulus feature decoding),
        which neither the recordings nor these results have. In round 1 the reference was recorded as an assumption. The
        average reference of the deposited epochs was run as a variant and gives the other outcome.
  - claim: fig4-orientation-above-chance
    outcome: reproduced
    notebook: reproduce_decoding.ipynb
    output: claim:fig4-orientation-above-chance
    notes: Reading (a) holds; the mean is above 0.25 in 12 of 12 subsets (0.256 to 0.266). Reading (b) holds in
      9 of 12; the others have BF 2.2 (spatial frequency level 1), 3.2 and 7.7 (contrast levels 2 and 4). Between
      10 and 15 of 16 participants are above 0.25 in each subset.
    deviations:
      - Preprocessing and LDA are written in Python after EEGLAB's defaults and cosmo_classify_lda (regularisation
        0.01). On all 127 channels at nine times the epochs correlate at 0.9999 or more with the authors' deposited
        ones under the matching reference.
      - The paper (Methods, EEG recording and preprocessing) and run_preprocessing.m name no reference but the online
        one, FCz, so the data are used as recorded. The authors' published results for each participant (results/ in
        the paper's repository) have 127 channels, as the recordings do (the Methods say 128 electrodes), and agree
        with the data as recorded. The authors' deposited epochs have an average reference for sub-07 to sub-16; that
        variant was run and gives the same outcome.
      - sub-02 has 60 whole sequences (29 at 6.67 Hz, 31 at 20 Hz) and not 80. Its event rows come from the authors'
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; tail -c +56001 $P/b46nlqr7b.txt; echo; echo =====TARGET; grep -n -A60 '"identifier"\|"dandiset"' $P/bsx6xb914.txt | tail -60
```

```
needed pairs have BF > 10 (cell 49).
      - claim: fig4-sf-by-contrast
        agrees: true
        outcome: reproduced
        reason: Level 1 is highest. BF is 16.3 against level 3 and 3.2e4 against level 4 (cell 51).
      - claim: fig4-colour-not-by-contrast
        agrees: true
        outcome: reproduced
        reason: No pair has BF > 10, and the largest BF is 0.177 (cell 53).
      - claim: fig4-no-orientation-interactions
        agrees: true
        outcome: reproduced
        reason: 0 of 36 pairs have BF > 10 as recorded. The deposited variant has 1 of 36 (cell 55; see B1). Problem
          1 of the report adds that the outcome depends on the reference, that the recorded reference is the better
          main analysis, and that the conclusion should state this sensitivity.
        response: Outcome kept. The conclusion states the dependence on the reference and the counts of exact matches
          to Table 1 are printed (problem 1). The authors' published results for each participant were then compared.
          They have 127 channels and agree with the data as recorded, so the reference is no longer recorded as
          an assumption.
      - claim: fig4-orientation-above-chance
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; head -c 28000 $P/bsx6xb914.txt
```

```
# Claims for Grootswagers, Robinson, Shatek & Carlson (2024), PLoS Computational Biology, tested on
# OpenNeuro ds004357.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10798643, JATS), main text, Methods,
# Table 1, all figure legends and the captions of S1 to S8 Figs. The two supplementary documents
# supplied (s009, s010) are the reviewers' comments and the authors' response, used only as background.
# The S1 to S8 image files were not supplied. Figures 2, 3, 4, 5, 6 and the supplementary searchlight
# (6.67 Hz) and 20 Hz interaction figures were viewed as the image files in the paper's repository.
#
# Code read: github.com/Tijl/features-eeg at commit dfc05dc5fb88d074b4e96cbf9f100b76b71faf3c. It holds
# the experiment script, the MATLAB scripts for preprocessing, decoding, statistics and figures, the
# raw text of the online triplet task (data_online_triplets/) and the paper's result files (results/).
# The result files were not opened. The default of the LDA classifier was read in CoSMoMVPA
# (mvpa/cosmo_classify_lda.m, master branch, 2026-12-29). The dataset's data were not looked at.
#
# Data the paper used. EEG: 16 participants (11 female, 5 male, 18 to 27 years), 128 channels, BrainVision
# ActiChamp, online reference FCz, 1000 Hz. 256 gratings, all combinations of 4 orientations (22.5, 67.5,
# 112.5, 157.5 degrees), 4 spatial frequencies (2.17, 1.58, 0.98, 0.39 cycles per degree), 4 colours (RGB
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; tail -c +28001 $P/bsx6xb914.txt
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results/bn3w23vg9.txt

Preview (first 2KB):
vels 3 and 4 (RGB 221,81,58 and 252,165,10 with
    their blue complements) are bluer/redder, levels 1 and 2 (66,10,104 and 147,38,103 with their green
    complements) greener/purpler. Reproduced when, for both features, levels 3 and 4 each have a higher
    mean than levels 1 and 2 and these pairs have BF > 10, except contrast levels 2 and 4, which the
    figure does not mark; partially reproduced when, for both features, the mean of levels 3 and 4 is
    above that of levels 1 and 2 and at least one such pair has BF > 10.'
- id: fig4-sf-by-contrast
  statement: Spatial frequency decoding varies with contrast and is highest at the highest contrast.
  source: Results, Interactions and conjunctions of feature coding, paragraph 1; Figure 4, row 2, Contrast
    column
  quote: Spatial frequency, but not colour, varied by contrast, such that the highest contrast resulted
    in the highest decoding accuracy.
  criterion: Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. At 6.67 Hz. Figure
    4 marks every pair except levels 1 and 2. Reproduced when level 1 (contrast 0.9) has the highest
    mean and differs from levels 3 and 4 with BF > 10; partially reproduced when level 1 differs from
    level 4 with BF > 10 and is higher, but the rest does not hold.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23aca0f7-54fa-4ea3-81fd-cae22644ad4c/tool-results; tail -c +2000 $P/bn3w23vg9.txt | head -c 25000 | grep -v "^ *\(low\|high\|level\|unit\|ci\|test\|n\):"
```

```
Bayes factors and differences are given either way,
    as BF below 10 is not by itself evidence for the null.
- id: fig4-no-orientation-interactions
  statement: Decoding of spatial frequency, colour and contrast does not vary consistently with orientation,
    and orientation decoding does not vary reliably with the levels of the other features.
  source: Results, Interactions and conjunctions of feature coding, paragraph 1; Figure 4, row 1 and
    Orientation column
  quote: Classification of each feature did not vary consistently as a function of orientation, and
    orientation coding did not vary reliably across the levels of the other features.
  criterion: Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. At 6.67 Hz. The orientation
    window is centred on 120 ms as the Methods and code have it; 124 ms, the Table 1 peak, is a variant.
    A claim of absence, judged on the paper's test. Reproduced when none of the 36 pairs (six feature
    and level combinations, six pairs each) has BF > 10, as Figure 4 marks none; not reproduced when
    any has. The number and size of any differences are given.
- id: fig4-orientation-above-chance
  statement: Orientation decoding is low but above chance within every level of the other features.
  source: Results, Interactions and conjunctions of feature coding, paragraph 1; Figure 4, top row
  quote: classification appeared above chance for each subset, showing that orientation information
    was reliably present in the neural responses despite its low signal
  criterion: Windows and pairwise Bayes factors as in fig4-colour-contrast-by-sf. At 6.67 Hz, 12 subsets
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if 'ds004357' in json.dumps({k:v for k,v in o.items() if isinstance(v,(str,int))}): print(p,json.dumps(o,indent=1)[:4000]); return
        for k,v in o.items():
            if 'ds004357' in k: print(k,json.dumps(v,indent=1)[:4000])
            else: w(v,p+'/'+k)
    elif isinstance(o,list):
        for v in o: w(v,p)
w(d)
E
cat summaries/README.md summaries/abramson-2023-01.md summaries/adams-2017-01.md summaries/alasfour-2024-01.md summaries/aksenov-2026-01.md; git status --short
grep -n "with_inputs\|elsewhere" claims/grootswagers-2024.yaml; grep -il "all .* claims reproduced\|catalystneuro (" docs/pilot-notes/*.md | head -5; grep -h -m1 -A2 "converted by CatalystNeuro" docs/pilot-notes/*.md | head -8
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode,
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "ds004357\|grootswagers" -r targets | cut -c1-700 | head; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),len(d));
x=d if isinstance(d,list) else list(d.items());print(json.dumps(x[0])[:900])"; sed -n 1,60p tools/readme_row.py
```

```
targets/openneuro.json:5851:   "id": "ds004357",
targets/openneuro.json:5853:   "url": "https://openneuro.org/datasets/ds004357/versions/1.0.1",
targets/openneuro.json:5854:   "doi": "10.18112/openneuro.ds004357.v1.0.1",
<class 'dict'> 5
["schema_version", 1]
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/id: fig6d-neural-behaviour-sustained/,$p' claims/grootswagers-2024.yaml; grep -h -A7 "^# " docs/pilot-notes/{alasfour-2024-01,amjad-2025-01,ammann-2025-01}.md; grep -l "^All \|^Every claim" docs/pilot-notes/*.md | head; grep -h -A4 "^All .*claims" docs/pilot-notes/*.md | head -20
```

```
- id: fig6d-neural-behaviour-sustained
  statement: The correlation between neural and perceptual dissimilarity remains for hundreds of milliseconds.
  source: Results, Representations of visual features and their relationship to behaviour, paragraph
    2; Figure 6D
  quote: the neural-perceptual correlation remained for hundreds of milliseconds, suggesting that prolonged
    neural feature representations are useful and important for perception
  data: with_inputs
  depends_on:
  - fig6d-neural-behaviour-timing
  criterion: Correlations and Bayes factors as in fig6d-neural-behaviour-timing. The time from the onset
    to the last point of the last run of three consecutive points with BF > 10. "Hundreds of milliseconds"
    is taken as at least 200 ms. The text does not say which rate is meant. The readings are (a) 6.67
    Hz, the rate of the 80 ms onset the paragraph quotes; (b) both rates. Reproduced when the duration
    is at least 200 ms under one reading; not reproduced otherwise. Both durations are reported.
checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 5845,5885p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json targets/dandisets.json; grep -c ds004357 targets/dandisets.json
```

```
"pmcid": "PMC9129875"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds004357",
   "name": "Features-EEG",
   "url": "https://openneuro.org/datasets/ds004357/versions/1.0.1",
   "doi": "10.18112/openneuro.ds004357.v1.0.1",
   "published_version": "1.0.1",
   "git_commit": "c5b0cd6e66c9ffc4408de3c8ed93a8e8b1fb7b9a",
   "versions": 2,
   "latest": true,
   "published": "2024-01-10",
   "license": "CC0",
   "bids_version": "1.0.2",
   "modalities": [
    "eeg"
   ],
[... 24 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`; its target entry is in `targets/openneuro.json`, so I'm reading the `catalystneuro` field there, then writing both files.

**Agent calls Bash**

```bash
python3 -c "
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='ds004357': print({k:o.get(k,'ABSENT') for k in ('name','papers','paper','catalystneuro','description','related')}, list(o))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"
```

```
{'name': 'Features-EEG', 'papers': [{'doi': '10.1371/journal.pcbi.1011760', 'title': 'Mapping the dynamics of visual feature coding: Insights into perception and integration', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '38190390', 'pmcid': 'PMC10798643'}], 'paper': 'ABSENT', 'catalystneuro': [], 'description': 'ABSENT', 'related': 'ABSENT'} ['id', 'name', 'url', 'doi', 'published_version', 'git_commit', 'versions', 'latest', 'published', 'license', 'bids_version', 'modalities', 'subjects', 'sessions', 'tasks', 'asset_count', 'size_gb', 'snapshot_size_gb', 'data_standards', 'validation', 'events', 'derivatives', 'layout', 'files', 'readme', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro']
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/grootswagers-2024-01.md <<'E'
# grootswagers-2024, Grootswagers et al. 2024

Thirty claims reproduced on the dataset, none partially, none not reproduced
and none blocked; the two claims that correlate the EEG with the online
odd-one-out judgements, read from the paper's code repository (`with_inputs`),
are counted apart and both reproduced, and `fig6b-behaviour-feature-models`,
tested on those judgements alone (`data: elsewhere`), reproduced as well. No
outcome rests on an assumption: `fig4-no-orientation-interactions` was first
recorded as resting on the EEG reference, and this was dropped after round 1.
Both verification rounds agreed with all 33 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.1. The paper,
Grootswagers, Robinson, Shatek and Carlson, "Mapping the dynamics of visual
feature coding: Insights into perception and integration" (PLoS Computational
Biology, doi:10.1371/journal.pcbi.1011760), records 128-channel EEG from 16
participants who saw 256 gratings varying in orientation, spatial frequency,
colour and contrast at 6.67 and 20 Hz, and reports that all four features are
decodable from early stages of processing and overlap in time, that decoding of
some features depends on the level of others, that conjunctions of features are
coded slightly later than the features themselves, and that neural dissimilarity
follows perceptual dissimilarity from 80 ms. The claims were written from the
version of record and the authors' code (Tijl/features-eeg at commit dfc05dc),
without the image files of S1 to S8 Figs, and every claim could be tested. Of
the 41 times of Table 1, 39 are matched exactly; the other two, the onset of
spatial frequency at 6.67 Hz (68 against 72 ms) and the peak of contrast at
20 Hz (96 against 100 ms), are within tolerance. Peak accuracy at 6.67 Hz is
0.266 for orientation and 0.343 to 0.381 for the others, against a chance of
0.25. The four reliable conjunctions start at 80, 84, 88 and 104 ms, 8 to 16 ms
after the later of their features, and the correlation with behaviour starts at
80 ms and lasts 268 ms at 6.67 Hz, but 104 ms at 20 Hz. Several outcomes hold
under only one of the readings their criterion allows. `fig2b-two-stages` rests
on the more lenient one, and below-chance generalisation in both directions is
firm for spatial frequency and contrast only and weak for orientation;
`disc-prolonged-decoding` meets only the registry's own threshold of more than
half the time points, and the end times the paper states are not recovered in
every case; `fig3-individual-subjects` holds with 15 of 16 participants for
orientation, whose similar dynamics across participants are not shown.
`fig4-no-orientation-interactions` depends on the reference: as recorded none of
36 pairs differs (largest BF 6.9), while with the average reference of the
deposited epochs one does (BF 12.6) and the claim would be not reproduced. The
20 Hz interaction claim covers the five interactions its criterion names, as
some absences reported at 6.67 Hz do not hold at 20 Hz. Round 1 asked for these
limits to be stated, and in reply the authors' published results for each
participant were compared with the data: they have 127 channels throughout and
are nearer to the data as recorded in all ten participants whose deposited
epochs differ, which settled the reference. Round 2 found nine sentences the
outputs did not support or that needed tightening, among them that the
deposited epochs change one outcome where they change two, and all were
corrected. The verifiers did not run the notebooks on the recordings again. The
author asked a reader no questions. The author's work took about four hours, and
the two notebooks ran in 37 and 19 minutes at first and 51 and 23 minutes at the
end. During development the fast solver did not converge for sub-05, sub-09 and
sub-14, where a direct solution is now used, and one scratch script timed out;
nothing failed in the final run.

The `events.tsv` of sub-02 lists the wrong stimuli for its recording (critical):
the recording holds sequences 20 to 79, after the last 220 stimuli of sequence
19, while the table lists sequences 0 to 59, in both versions of the dataset.
With its labels spatial frequency, colour and contrast cannot be decoded from
this participant (highest accuracy 0.265, chance 0.25), and with the rows of the
authors' deposited epochs, which were used here, they reach 0.351, 0.355 and
0.333 at 6.67 Hz. The deposited epochs are not referenced alike (major): those
of sub-01 to sub-06 have the 127 channels as recorded, while those of sub-07 to
sub-16 have 128, with the online reference added as a second channel named Cz
and the average of the 128 subtracted, which neither the dataset, the paper nor
its preprocessing script says. The other findings on the data are minor.
`task-rsvp_eeg.json` gives 63 EEG channels and a Cz reference, where the
recordings have 127 channels and the paper names FCz; event durations are in
milliseconds, the `sample` column is not described, and there are no
`channels.tsv` or `electrodes.tsv` files. The stimulus logs are missing for five
participants, sub-02 among them, and sub-02 has 60 whole sequences of the 80 the
paper describes, which neither the paper nor the dataset says. In the paper's
code, the decoding scripts read the deposited epochs, but the results published
in the same repository were not computed from the deposited files of sub-07 to
sub-16; running the scripts on those files would make
`fig4-no-orientation-interactions` not reproduced and, with the scripts'
neighbour count of 4, `fig2a-central-occipital` partially reproduced. The time
generalisation script uses two folds where the Methods imply leaving one of 40
sequences out, one statistics script compares the interactions with 0.5 where
chance is 0.25, and the searchlight's count of 4 includes the channel itself
where the Methods say 4 neighbours. In the paper, the Results put all four
onsets below 90 ms while Table 1 gives 92 and 96 ms for orientation, the
Discussion starts 20 Hz decoding of spatial frequency and contrast at about
100 ms where Table 1 gives 72 and 80 ms, and the Methods speak of 128 electrodes
where the recordings have 127 channels. One question is put to the paper's
authors: whether the deposited epochs of sub-07 to sub-16 were made again after
the analyses.

The author's points on the protocol: it does not say which is the paper's method
when the paper and the deposited derivatives disagree, and the Methods were
followed with both run; it was unclear whether `assumed` applies when only a
variant changes the outcome; it has no rule for wrong event labels that can be
repaired from the dataset's own derivatives, and the repaired rows were used
with a finding and a deviation recorded; developing on a subset does not suit
group statistics that need every participant, so cached results from all 16 were
used; any text edit voids the clean run and costs another of about 56 minutes;
listing the `id` of every file read is long for 16 participants, so the
notebooks print it; and the OpenNeuro advice does not cover parallel range
requests or reading HDF5 derivatives remotely, for which helpers were written.
E
cat > summaries/grootswagers-2024-01.md <<'E'
The paper's main findings held up in this data: orientation, spatial frequency, colour and contrast can all be decoded from the EEG within about 100 ms of stimulus onset, and conjunctions of features are coded slightly later than the features themselves. Neural dissimilarity also followed perceptual dissimilarity from 80 ms, using behavioural judgements from the authors' code repository. Decoding of some features depended on the level of others as reported, but the absence of interactions with orientation holds only with the EEG reference as recorded, not with that of the deposited epochs. The two processing stages reported for each feature are clear for spatial frequency and contrast and weak for orientation. Minor claims on timing, scalp location and individual participants also reproduced.
E
wc -w summaries/grootswagers-2024-01.md; grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/grootswagers-2024-01.md summaries/grootswagers-2024-01.md; awk 'length>80' docs/pilot-notes/grootswagers-2024-01.md; git status --short docs summaries attempts claims entries
```

```
122 summaries/grootswagers-2024-01.md
?? docs/pilot-notes/grootswagers-2024-01.md
?? summaries/grootswagers-2024-01.md
```

**Agent**

The summary is a few words over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/grootswagers-2024-01.md <<'E'
The paper's main findings held up in this data: orientation, spatial frequency, colour and contrast can all be decoded from the EEG within about 100 ms of stimulus onset, and conjunctions of features are coded slightly later. Neural dissimilarity also followed perceptual dissimilarity from 80 ms, using behavioural judgements from the authors' code repository. Decoding of some features depended on the level of others as reported, but the absence of interactions with orientation holds only with the EEG reference as recorded, not with that of the deposited epochs. The two processing stages reported for each feature are clear for spatial frequency and contrast but weak for orientation. Minor claims on timing, scalp location and individual participants also reproduced.
E
wc -w summaries/grootswagers-2024-01.md; cat docs/pilot-notes/grootswagers-2024-01.md | head -3
```

```
118 summaries/grootswagers-2024-01.md
# grootswagers-2024, Grootswagers et al. 2024

Thirty claims reproduced on the dataset, none partially, none not reproduced
```

**Agent**

I wrote both files, `docs/pilot-notes/grootswagers-2024-01.md` and `summaries/grootswagers-2024-01.md`, and changed nothing else. The dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes have no CatalystNeuro sentence. I also took the paper's title from that entry.

**Notes**

# grootswagers-2024, Grootswagers et al. 2024

Thirty claims reproduced on the dataset, none partially, none not reproduced and none blocked; the two claims that correlate the EEG with the online odd-one-out judgements, read from the paper's code repository (`with_inputs`), are counted apart and both reproduced, and `fig6b-behaviour-feature-models`, tested on those judgements alone (`data: elsewhere`), reproduced as well. No outcome rests on an assumption: `fig4-no-orientation-interactions` was first recorded as resting on the EEG reference, and this was dropped after round 1. Both verification rounds agreed with all 33 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.1. The paper, Grootswagers, Robinson, Shatek and Carlson, "Mapping the dynamics of visual feature coding: Insights into perception and integration" (PLoS Computational Biology, doi:10.1371/journal.pcbi.1011760), records 128-channel EEG from 16 participants who saw 256 gratings varying in orientation, spatial frequency, colour and contrast at 6.67 and 20 Hz, and reports that all four features are decodable from early stages of processing and overlap in time, that decoding of some features depends on the level of others, that conjunctions of features are coded slightly later than the features themselves, and that neural dissimilarity follows perceptual dissimilarity from 80 ms. The claims were written from the version of record and the authors' code (Tijl/features-eeg at commit dfc05dc), without the image files of S1 to S8 Figs, and every claim could be tested. Of the 41 times of Table 1, 39 are matched exactly; the other two, the onset of spatial frequency at 6.67 Hz (68 against 72 ms) and the peak of contrast at 20 Hz (96 against 100 ms), are within tolerance. Peak accuracy at 6.67 Hz is 0.266 for orientation and 0.343 to 0.381 for the others, against a chance of 0.25. The four reliable conjunctions start at 80, 84, 88 and 104 ms, 8 to 16 ms after the later of their features, and the correlation with behaviour starts at 80 ms and lasts 268 ms at 6.67 Hz, but 104 ms at 20 Hz. Several outcomes hold under only one of the readings their criterion allows. `fig2b-two-stages` rests on the more lenient one, and below-chance generalisation in both directions is firm for spatial frequency and contrast only and weak for orientation; `disc-prolonged-decoding` meets only the registry's own threshold of more than half the time points, and the end times the paper states are not recovered in every case; `fig3-individual-subjects` holds with 15 of 16 participants for orientation, whose similar dynamics across participants are not shown. `fig4-no-orientation-interactions` depends on the reference: as recorded none of 36 pairs differs (largest BF 6.9), while with the average reference of the deposited epochs one does (BF 12.6) and the claim would be not reproduced. The 20 Hz interaction claim covers the five interactions its criterion names, as some absences reported at 6.67 Hz do not hold at 20 Hz. Round 1 asked for these limits to be stated, and in reply the authors' published results for each participant were compared with the data: they have 127 channels throughout and are nearer to the data as recorded in all ten participants whose deposited epochs differ, which settled the reference. Round 2 found nine sentences the outputs did not support or that needed tightening, among them that the deposited epochs change one outcome where they change two, and all were corrected. The verifiers did not run the notebooks on the recordings again. The author asked a reader no questions. The author's work took about four hours, and the two notebooks ran in 37 and 19 minutes at first and 51 and 23 minutes at the end. During development the fast solver did not converge for sub-05, sub-09 and sub-14, where a direct solution is now used, and one scratch script timed out; nothing failed in the final run.

The `events.tsv` of sub-02 lists the wrong stimuli for its recording (critical): the recording holds sequences 20 to 79, after the last 220 stimuli of sequence 19, while the table lists sequences 0 to 59, in both versions of the dataset. With its labels spatial frequency, colour and contrast cannot be decoded from this participant (highest accuracy 0.265, chance 0.25), and with the rows of the authors' deposited epochs, which were used here, they reach 0.351, 0.355 and 0.333 at 6.67 Hz. The deposited epochs are not referenced alike (major): those of sub-01 to sub-06 have the 127 channels as recorded, while those of sub-07 to sub-16 have 128, with the online reference added as a second channel named Cz and the average of the 128 subtracted, which neither the dataset, the paper nor its preprocessing script says. The other findings on the data are minor. `task-rsvp_eeg.json` gives 63 EEG channels and a Cz reference, where the recordings have 127 channels and the paper names FCz; event durations are in milliseconds, the `sample` column is not described, and there are no `channels.tsv` or `electrodes.tsv` files. The stimulus logs are missing for five participants, sub-02 among them, and sub-02 has 60 whole sequences of the 80 the paper describes, which neither the paper nor the dataset says. In the paper's code, the decoding scripts read the deposited epochs, but the results published in the same repository were not computed from the deposited files of sub-07 to sub-16; running the scripts on those files would make `fig4-no-orientation-interactions` not reproduced and, with the scripts' neighbour count of 4, `fig2a-central-occipital` partially reproduced. The time generalisation script uses two folds where the Methods imply leaving one of 40 sequences out, one statistics script compares the interactions with 0.5 where chance is 0.25, and the searchlight's count of 4 includes the channel itself where the Methods say 4 neighbours. In the paper, the Results put all four onsets below 90 ms while Table 1 gives 92 and 96 ms for orientation, the Discussion starts 20 Hz decoding of spatial frequency and contrast at about 100 ms where Table 1 gives 72 and 80 ms, and the Methods speak of 128 electrodes where the recordings have 127 channels. One question is put to the paper's authors: whether the deposited epochs of sub-07 to sub-16 were made again after the analyses.

The author's points on the protocol: it does not say which is the paper's method when the paper and the deposited derivatives disagree, and the Methods were followed with both run; it was unclear whether `assumed` applies when only a variant changes the outcome; it has no rule for wrong event labels that can be repaired from the dataset's own derivatives, and the repaired rows were used with a finding and a deviation recorded; developing on a subset does not suit group statistics that need every participant, so cached results from all 16 were used; any text edit voids the clean run and costs another of about 56 minutes; listing the `id` of every file read is long for 16 participants, so the notebooks print it; and the OpenNeuro advice does not cover parallel range requests or reading HDF5 derivatives remotely, for which helpers were written.

**Summary**

The paper's main findings held up in this data: orientation, spatial frequency, colour and contrast can all be decoded from the EEG within about 100 ms of stimulus onset, and conjunctions of features are coded slightly later. Neural dissimilarity also followed perceptual dissimilarity from 80 ms, using behavioural judgements from the authors' code repository. Decoding of some features depended on the level of others as reported, but the absence of interactions with orientation holds only with the EEG reference as recorded, not with that of the deposited epochs. The two processing stages reported for each feature are clear for spatial frequency and contrast but weak for orientation. Minor claims on timing, scalp location and individual participants also reproduced.

## End of run

22 turns, 1 minutes, $1.16 at API prices, result: success.
