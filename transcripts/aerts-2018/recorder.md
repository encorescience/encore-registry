# aerts-2018 · recorder · run 53064542512

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; python tools/readme_row.py aerts-2018; ls -la transcripts/aerts-2018 summaries | head -60; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds001226' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1)[:5000]);return
        for k,v in x.items():
            if 'ds001226' in k: print(k,json.dumps(v)[:5000])
            else: w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a71e17c8-491a-458e-afe2-5c0a319b556a/tool-results/bcusn18df.txt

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

**Agent calls Bash**

```bash
wc -c attempts/aerts-2018-01.yaml claims/aerts-2018.yaml transcripts/aerts-2018/*-report.md; cat claims/aerts-2018.yaml
```

```
<persisted-output>
Output too large (46.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a71e17c8-491a-458e-afe2-5c0a319b556a/tool-results/bioli1hmn.txt

Preview (first 2KB):
 93359 attempts/aerts-2018-01.yaml
 46806 claims/aerts-2018.yaml
  6923 transcripts/aerts-2018/author-report.md
  3081 transcripts/aerts-2018/author-revise-1-report.md
  2581 transcripts/aerts-2018/author-revise-2-report.md
  2217 transcripts/aerts-2018/author-revise-3-report.md
  2587 transcripts/aerts-2018/claims-check-report.md
  2675 transcripts/aerts-2018/claims-report.md
 10514 transcripts/aerts-2018/verifier-1-report.md
  7878 transcripts/aerts-2018/verifier-2-report.md
  6686 transcripts/aerts-2018/verifier-3-report.md
185307 total
# Claims for "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro,
# 2018), doi:10.1523/eneuro.0083-18.2018 (aerts-2018), whose data are in OPENNEURO:ds001226.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/aerts-2018-01.yaml"
}
```

**Agent calls Bash**

```bash
for f in transcripts/aerts-2018/*-report.md; do echo "=== $f"; cat "$f"; done
```

```
1	schema_version: 3
2	id: aerts-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds001226
6	  version: 5.0.1
7	  doi: 10.18112/openneuro.ds001226.v5.0.1
8	  relation: primary
9	paper: doi:10.1523/eneuro.0083-18.2018
10	date: 2026-12-30
11	entry: aerts-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1285 more lines not kept]
```

```
<persisted-output>
Output too large (44.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a71e17c8-491a-458e-afe2-5c0a319b556a/tool-results/bke370ppn.txt

Preview (first 2KB):
=== transcripts/aerts-2018/author-report.md
The attempt on Aerts 2018 is finished: of 31 claims, 28 are reproduced (8 of them on an assumption), 3 are not, and none is blocked. Both notebooks pass `entry.py all`, the record is valid against its schema, and the handover is written. I have not verified my own work, and nothing is committed.

## 1. Outcome per claim

"Assumed" means the outcome rests on a choice the paper leaves open. "Seed" means it changes under some of the five seeds.

| Claim | Outcome | Key number (paper) |
|---|---|---|
| link-participants | Reproduced | 25 patients and 11 controls, all match Table 1 |
| model-fit-mean | Reproduced | 0.264 (0.33 ± 0.09) |
| model-fit-tracks-sc-fc | Reproduced, seed | r 0.815 (0.68, interval 0.45 to 0.82) |
| model-fit-no-group-difference | Reproduced | p 0.56 |
| model-fit-no-lesion-size-effect | Reproduced | p 0.87 |
| fig2-optimization-improves-fit | Reproduced | F 66.6 |
| fig2-individual-beats-average-parameters | **Not reproduced**, assumed, seed | gains 0.156 and 0.153 (0.063 and 0.066); same direction, larger |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a71e17c8-491a-458e-afe2-5c0a319b556a/tool-results; head -c 24000 $D/bcusn18df.txt
```

```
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a71e17c8-491a-458e-afe2-5c0a319b556a/tool-results; tail -c +24001 $D/bcusn18df.txt
```

```
st 68 ms; the paper has six pairs,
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
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 23000 claims/aerts-2018.yaml
```

```
# Claims for "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro,
# 2018), doi:10.1523/eneuro.0083-18.2018 (aerts-2018), whose data are in OPENNEURO:ds001226.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text from PubMed Central (PMC6001263, JATS flattened, in
# paper/10.1523-eneuro.0083-18.2018.txt): main text, Methods, Table 1, all figure legends and the
# published review synthesis. No PDF was supplied, so no figure was seen. Two extended data items
# were not supplied. Table 1-1 (a TIF) shows the percentage of voxels of each tumor node that the
# tumor affected; no result is computed from it, as the Methods define tumor nodes in words.
# Extended Data 1 (a ZIP) is the code, which was read from the repositories the paper names.
#
# Code read (called "the code" below).
# - github.com/haerts/The-Virtual-Brain-Tumor-Patient, commit
#   0e720abef9d5f6e8d6b9e6e4d5bcfed0d1e623c7. TVBii_run.sh (simulation settings), PSE.m (model fit,
#   optimal G, median J, region size correction, the four variants of Figure 2), GTA_SC.m (graph
#   metrics), descriptives.R (group tests, covariates), regression_models.R (Figures 5 and 6),
#   SanChecks_ModelFit.R (Figure 2), SanChecks_Ji.R (group tests of J corrected for in-strength or for
#   size; its comment gives the r of 0.80 without saying over what). It holds no data, but comments in the scripts print a few
#   results (the Tukey table of Figure 2, some Kolmogorov-Smirnov tests, r values for Figure 6).
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +23001 claims/aerts-2018.yaml
```

```
n
  statement: A region's in-strength in the structural network is strongly correlated with its size (r
    = 0.80).
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1
  quote: Given the high dependence between region in-strength and size ( r = 0.80), we regressed out
    only the effect of region size
  expected:
    quantity: correlation between region in-strength and region size
    value: 0.80
    tolerance: 0.08
  criterion: In-strength is the sum of a region's normalized SC weights (M1), size as in O2. The paper
    does not say over what r is taken. Readings (i) Pearson r over all 68 x 36 regions pooled; (ii)
    the mean over subjects of the r over 68 regions; (iii) r over 68 regions of values averaged over
    subjects. Reproduced when r is within tolerance under one of them.
- id: tumor-regions-larger
  statement: Regions affected by a tumor are larger than regions that are not.
  source: Results, Local model parameters altered in brain tumor patients, paragraph 1
  quote: tumor regions were significantly larger compared to non-tumor regions (Kruskal-Wallis X 2 (1)
    = 15.11, p = 0.0001)
  statistics:
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/aerts-2018; cat author-report.md author-revise-*-report.md claims-check-report.md claims-report.md
```

```
The attempt on Aerts 2018 is finished: of 31 claims, 28 are reproduced (8 of them on an assumption), 3 are not, and none is blocked. Both notebooks pass `entry.py all`, the record is valid against its schema, and the handover is written. I have not verified my own work, and nothing is committed.

## 1. Outcome per claim

"Assumed" means the outcome rests on a choice the paper leaves open. "Seed" means it changes under some of the five seeds.

| Claim | Outcome | Key number (paper) |
|---|---|---|
| link-participants | Reproduced | 25 patients and 11 controls, all match Table 1 |
| model-fit-mean | Reproduced | 0.264 (0.33 ± 0.09) |
| model-fit-tracks-sc-fc | Reproduced, seed | r 0.815 (0.68, interval 0.45 to 0.82) |
| model-fit-no-group-difference | Reproduced | p 0.56 |
| model-fit-no-lesion-size-effect | Reproduced | p 0.87 |
| fig2-optimization-improves-fit | Reproduced | F 66.6 |
| fig2-individual-beats-average-parameters | **Not reproduced**, assumed, seed | gains 0.156 and 0.153 (0.063 and 0.066); same direction, larger |
| fig2-average-sc-as-good | Reproduced | p 0.74 |
| fig3a-j-tumor-more-variable | Reproduced, assumed | p 0.0008 |
| fig3a-j-tumor-mean-trend | **Not reproduced**, assumed, seed | p 0.041, significant where the paper has a trend |
| fig3b-j-nontumor-no-difference | Reproduced | p 0.40 |
| region-strength-size-correlation | Reproduced | r 0.80 (0.80) |
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/aerts-2018/verifier-*-report.md
```

```
Exit code 1
cat: 'transcripts/aerts-2018/verifier-*-report.md': No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/aerts-2018/verifier-*-report.md; grep -n -A25 -B3 'ds001226' targets/dandisets.json | head -80; head -c 600 targets/dandisets.json; git status --short
```

```
**A. Outcomes** (31 claims: 27 reproduced, 1 partially reproduced, 3 not reproduced, 0 blocked)

"Rule (b)" is the 3.06 Hz rate tuning of the main notebook. "Rule (a)" is the input-current tuning in `seeds_and_tuning.ipynb`. "Seeds" are the five in that notebook.

| Claim | My outcome | Reason |
|---|---|---|
| link-participants | reproduced | 25 patients and 11 controls. No Table 1 ID is missing, there are no sex, age or group mismatches, and group ages and female counts are identical (cell 17). |
| model-fit-mean | reproduced | Mean is 0.264 (SD 0.086), against 0.33 ± 0.09. Seeds give 0.255–0.288 and rule (a) 0.296. It depends on G sitting at its upper limit (B1). |
| model-fit-tracks-sc-fc | reproduced, fragile | r = 0.816, just under the 0.82 limit. Four of five seeds exceed it (0.821–0.835), so they fail for being too strong. Rule (a) gives 0.763. |
| model-fit-no-group-difference | reproduced | p = 0.554, and ≥ 0.386 over the seeds. |
| model-fit-no-lesion-size-effect | reproduced | p = 0.869, n = 36. |
| fig2-optimization-improves-fit | reproduced | p < 1e-16, and D is above A and B in all 9 readings. F is 35–70, against 6.34 in the paper. |
| fig2-individual-beats-average-parameters | not_reproduced | With one J, D−A = 0.156 and D−B = 0.153, both outside tolerance. Only "A: J per region" gives a partial result (D−A = 0.060). Six readings fail and three are partial. |
| fig2-average-sc-as-good | reproduced | Tukey p is 0.57–0.99 in all readings. |
| fig3a-j-tumor-more-variable | reproduced | Levene p = 0.0007, and both patient SDs are larger. It fails with the neuroparc atlas at thresholds 0.25 and 0.1. |
| fig3a-j-tumor-mean-trend | not_reproduced | Means are higher in both patient groups, but p = 0.041, so the criterion fails. This is borderline: one seed, rule (a) (p = 0.096) and TemplateFlow thresholds 0.25 and 0.1 meet it. |
| fig3b-j-nontumor-no-difference | reproduced | p = 0.399. |
| region-strength-size-correlation | reproduced | r = 0.800 for voxels
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in abramson-2023 adams-2017 aimon-2019 aksenov-2026; do cat summaries/$f-01.md; echo; done; grep -rln 'ds001226' targets docs/pilot-notes | head; grep -n "catalystneuro" -r targets/*.json | cut -c1-200 | sort | uniq -c | head -5
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.

The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.

Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of 
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A25 -B5 'ds001226' targets/openneuro.json; grep -c . targets/dandisets.json; grep -n 'assumed: true' attempts/aerts-2018-01.yaml | wc -l; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/aerts-2018-01.yaml'))
for o in d['outcomes']: print(o['claim'],o['outcome'],o.get('assumed'),o.get('seed_sensitive'))
E
```

```
30541-    }
30542-   ],
30543-   "catalystneuro": []
30544-  },
30545-  {
30546:   "id": "ds001226",
30547-   "name": "BTC_preop",
30548:   "url": "https://openneuro.org/datasets/ds001226/versions/5.0.1",
30549:   "doi": "10.18112/openneuro.ds001226.v5.0.1",
30550-   "published_version": "5.0.1",
30551-   "git_commit": "359d372c5e972a161966312128adb365870df949",
30552-   "versions": 8,
30553-   "latest": true,
30554-   "published": "2026-03-31",
30555-   "license": "CC0",
30556-   "bids_version": "1.0.2",
30557-   "modalities": [
30558-    "mri"
30559-   ],
30560-   "subjects": 36,
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for t in json.load(open('targets/openneuro.json'))['targets']:
    if t.get('id')=='ds001226': print(t.get('catalystneuro'), t.get('papers'))
E
cat > docs/pilot-notes/aerts-2018-01.md <<'E'
# aerts-2018, Aerts et al. 2018

Twenty-six claims reproduced on the dataset, none partially and four not
reproduced, and none blocked; the link claim `link-participants`, which matches
the 25 patients and 11 controls to Table 1, is counted apart and reproduced.
Eleven outcomes rest on an assumption, eight of them on tumor regions rebuilt
here because the authors' are not deposited, and four are marked seed
sensitive. The first verification round agreed with 30 of the 31 outcomes and
gave `fig5-g-global-efficiency` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 31; after it
the author proposed three changes, and a third round reviewed those claims and
agreed with all three. It pins version 5.0.1. The paper, "Modeling Brain
Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro, 2018,
doi:10.1523/eneuro.0083-18.2018), fits a reduced Wong-Wang model to the
structural and functional connectivity of 11 glioma patients, 14 meningioma
patients and 11 controls the day before the patients' surgery, and reports that
individual tuning improves the fit, that local inhibition (J) corrected for
region size is lower in tumor regions and higher outside them than in controls,
and that the model parameters go with global efficiency and, in tumor regions,
with reaction time and sustained attention. The claims were written from the
full text and the authors' code, without the figures. Every claim could be
tested, but with a simulator written from the group's public C code and the
Methods, as the program the authors ran is not public. The mean fit is 0.264
against 0.33 +/- 0.09, and it depends on high values of the global coupling G:
23 of 36 subjects have their optimum at the highest value explored, and at G =
1.5 the mean fit is 0.191. Individual tuning beats average parameters by 0.156
and 0.152 where the paper has 0.063 and 0.066, so that claim fails for a larger
gain; with one J per region in both average variants the differences are 0.060
and 0.066. The three changes of outcome come from running the simulator in
steps of 0.1 ms, as in the linked C code, in place of 1 ms. The link of G with
global efficiency went to not reproduced (r = -0.264, p = 0.14, against r =
-0.635 at 1 ms and -0.67 in the paper), and it is also gone at 1 ms when G may
go up to 4.45 or 6. `model-fit-tracks-sc-fc` went to not reproduced only for
being stronger than the paper's interval (r = 0.845 against 0.45 to 0.82), and
`fig3a-j-tumor-mean-trend` to reproduced as a threshold result (p = 0.071, and
0.041 at 1 ms). The rule to prefer 0.1 ms was written after the results at both
steps were known, that run has one seed and holds its target rate less well (77%
of regions within 0.3 Hz, against 98%), and the three Figure 2 claims and
`tr-simulated-fc-similar` were not tested with it. The link of J outside the
tumor with global efficiency is not significant in any of twelve readings (r =
-0.225, p = 0.134, against -0.45). The size-corrected group differences of
Figure 3C and 3D reproduce (p = 0.001 and 0.007) but vanish when the size
regression has an intercept (p = 0.197 and 0.970), which the authors' code
leaves out. The link of J in tumor regions with reaction time holds (t = -5.20),
and that with sustained attention is fragile (p = 0.049, and with size in voxels
none of the eleven other definitions of the tumor regions reproduces it). Round
1 found that the ceiling on G was disclosed but not tested and that the second
tuning rule had been stopped too early; in reply G was run up to 6 and that rule
for up to 10,000 rounds. Round 2 found sentences the outputs did not support,
which were corrected, and no run of all subjects at 0.1 ms. Round 3 found
numbers in the record that came from another run of the same code and seed; the
simulations differ a little between runs, likely from rounding on another
processor, which was not traced, and both sets are now given. The author asked
a reader no questions. An early version of the tuning missed its target rate at
high G in about half of the subjects and was replaced after its outcomes had
been seen, which the record states. The main notebook took 28 minutes and the
seeds notebook 45 at first; in the second revision the full run took nearly two
hours and stopped in `seeds.ipynb` on a labelling error, which was fixed, and
all four notebooks passed a complete clean run at the end.

In `derivatives/tumor_masks`, 20 of the 25 subject folders hold another
patient's mask than the folder names, and the masks of PAT02, PAT03, PAT05 and
PAT06 are in `derivatives/mriqc`, in the folders of PAT27, PAT28, PAT29 and
PAT31 (major); the file names are right, as each mask lies on the voxel grid of
the T1 scan of the patient the file names, but a user who goes by folder
analyses the wrong patient's tumor. In `derivatives/mriqc`, none of the 32
subject folders with a functional report holds the report of the subject it
names (major). The FreeSurfer parcellations, the lists of regions counted as
tumor, the diffusion intensity normalization factors and the motion estimates
are not in the dataset, so the tumor regions of glioma patients cannot be
determined as in the paper (major). `tract_lengths.txt` is empty for 35 of 36
subjects, and the one of CON01 does not hold lengths (major). The other findings
on the data are minor. The tumor masks hold interpolated values from 0 to 1 with
no stated threshold, and counting every voxel above 0 gives volumes up to nine
times those of Table 1 (PAT27, 113.6 against 13.24 cm3), where 0.5 comes close
for most patients. The variables of `FC.mat` and the matrices in
`derivatives/TVB` are not described. The structural matrix of PAT26 has a region
without any link, where the paper says all networks remained fully connected.
The slice times run in sequence for all 36 subjects, where the paper says the
acquisition was interleaved, and the scan of CON09 has 46 slices where the
others have 42. The mean five-choice movement time of PAT29 in
`participants.tsv` is 4405 with a median of 440.5, likely a misplaced decimal
point. In the paper's code, the linked C code belongs to the group's hybrid
model and sets J_NMDA to 0, so as it stands it does not run the model the
Methods describe. In the paper, the Results give a negative association between
reaction time and J in tumor regions, while the Discussion says that patients
who did worse had higher values, and the sentence on cognitive scores without an
association names one measure twice. The questions put to the paper's authors
are how J was tuned, with what step, window and number of rounds, and how many
subjects had their optimal G at the limit of 3; which regions were counted as
tumor in each patient; whether J in the two average variants of Figure 2 was one
number, one per region or, for Figure 2A, tuned anew for each matrix; and which
regions entered the tests of size and connections, and whether they were pooled
or averaged per patient.

The author's points on the protocol: seeds are set per claim, but one set of
simulations serves 23 claims, and the seed of `model-fit-mean` was used for all
of them; it does not say what to do when five full runs exceed the time limit,
and the seeds were run on a coarser grid of G; it does not say whether a
stand-in for missing data counts as `assumed`, which was set only where another
reading or definition changes the outcome; the rule for several readings is said
not to apply to claims of absence but does not cover an open method upstream,
such as the simulator, and all readings were run; "filed under the wrong
subject" is an example of critical, but critical also requires that nothing in
the files shows it, and the misfiled data were rated major because the file
names do; the README is part of the run hash, so editing it forces a full rerun,
which the protocol does not warn of; and it has no rule for changing a method
after seeing results, which was disclosed in the record for the two claims whose
outcome changed.
E
cat > summaries/aerts-2018-01.md <<'E'
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program is not public and its tuning is not described. The gain from individual tuning was larger than reported, and the paper leaves open which average values it was compared with. Tumor regions had to be rebuilt, as the authors' lists are not deposited.
E
wc -w summaries/aerts-2018-01.md; grep -nE '—|–|\brather\b|\*\*' summaries/aerts-2018-01.md docs/pilot-notes/aerts-2018-01.md; awk 'length>80' docs/pilot-notes/aerts-2018-01.md; git status --short docs summaries
```

```
[] [{'doi': '10.1523/eneuro.0083-18.2018', 'title': 'Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '29911173', 'pmcid': 'PMC6001263'}]
128 summaries/aerts-2018-01.md
?? docs/pilot-notes/aerts-2018-01.md
?? summaries/aerts-2018-01.md
```

**Agent**

The notes are drafted. The summary is 128 words, over the 120 limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/aerts-2018-01.md <<'E'
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program is not public and its tuning is not described. Individual tuning gained more over average parameters than reported, and the paper leaves those averages undefined. Tumor regions had to be rebuilt, as the authors' lists are not deposited.
E
python - <<'E'
p='docs/pilot-notes/aerts-2018-01.md'
s=open(p).read()
a="""Round 2 found sentences the outputs did not support,
which were corrected, and no run of all subjects at 0.1 ms."""
assert a in s
s=s.replace(a,"""Round 2 found sentences the outputs did not support,
which were corrected, and noted that no run covered all subjects at 0.1 ms.""")
open(p,'w').write(s)
E
wc -w summaries/aerts-2018-01.md; cat docs/pilot-notes/aerts-2018-01.md | head -72 | tail -25; git status --short docs summaries
```

```
123 summaries/aerts-2018-01.md
tuning rule had been stopped too early; in reply G was run up to 6 and that rule
for up to 10,000 rounds. Round 2 found sentences the outputs did not support,
which were corrected, and noted that no run covered all subjects at 0.1 ms. Round 3 found
numbers in the record that came from another run of the same code and seed; the
simulations differ a little between runs, likely from rounding on another
processor, which was not traced, and both sets are now given. The author asked
a reader no questions. An early version of the tuning missed its target rate at
high G in about half of the subjects and was replaced after its outcomes had
been seen, which the record states. The main notebook took 28 minutes and the
seeds notebook 45 at first; in the second revision the full run took nearly two
hours and stopped in `seeds.ipynb` on a labelling error, which was fixed, and
all four notebooks passed a complete clean run at the end.

In `derivatives/tumor_masks`, 20 of the 25 subject folders hold another
patient's mask than the folder names, and the masks of PAT02, PAT03, PAT05 and
PAT06 are in `derivatives/mriqc`, in the folders of PAT27, PAT28, PAT29 and
PAT31 (major); the file names are right, as each mask lies on the voxel grid of
the T1 scan of the patient the file names, but a user who goes by folder
analyses the wrong patient's tumor. In `derivatives/mriqc`, none of the 32
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/aerts-2018-01.md'
parts=open(p).read().strip().split('\n\n')
parts=[parts[0]]+[textwrap.fill(' '.join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in parts[1:]]
open(p,'w').write('\n\n'.join(parts)+'\n')
p='summaries/aerts-2018-01.md'
s=open(p).read()
for a,b in [("simulation program is not public and its tuning is not described","simulation program and its tuning are not available"),("Tumor regions had to be rebuilt, as the authors' lists are not deposited.","Tumor regions were rebuilt, as the authors' lists are not deposited.")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
E
wc -w summaries/aerts-2018-01.md; cat docs/pilot-notes/aerts-2018-01.md summaries/aerts-2018-01.md
```

```
118 summaries/aerts-2018-01.md
# aerts-2018, Aerts et al. 2018

Twenty-six claims reproduced on the dataset, none partially and four not
reproduced, and none blocked; the link claim `link-participants`, which matches
the 25 patients and 11 controls to Table 1, is counted apart and reproduced.
Eleven outcomes rest on an assumption, eight of them on tumor regions rebuilt
here because the authors' are not deposited, and four are marked seed
sensitive. The first verification round agreed with 30 of the 31 outcomes and
gave `fig5-g-global-efficiency` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 31; after it
the author proposed three changes, and a third round reviewed those claims and
agreed with all three. It pins version 5.0.1. The paper, "Modeling Brain
Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro, 2018,
doi:10.1523/eneuro.0083-18.2018), fits a reduced Wong-Wang model to the
structural and functional connectivity of 11 glioma patients, 14 meningioma
patients and 11 controls the day before the patients' surgery, and reports that
individual tuning improves the fit, that local inhibition (J) corrected for
region size is lower in tumor regions and higher outside them than in controls,
and that the model parameters go with global efficiency and, in tumor regions,
[... 92 more lines not kept]
```

**Agent**

# aerts-2018, Aerts et al. 2018

Twenty-six claims reproduced on the dataset, none partially and four not reproduced, and none blocked; the link claim `link-participants`, which matches the 25 patients and 11 controls to Table 1, is counted apart and reproduced. Eleven outcomes rest on an assumption, eight of them on tumor regions rebuilt here because the authors' are not deposited, and four are marked seed sensitive. The first verification round agreed with 30 of the 31 outcomes and gave `fig5-g-global-efficiency` as partially reproduced where the record had reproduced; the author took it. The second round agreed with all 31; after it the author proposed three changes, and a third round reviewed those claims and agreed with all three. It pins version 5.0.1. The paper, "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro, 2018, doi:10.1523/eneuro.0083-18.2018), fits a reduced Wong-Wang model to the structural and functional connectivity of 11 glioma patients, 14 meningioma patients and 11 controls the day before the patients' surgery, and reports that individual tuning improves the fit, that local inhibition (J) corrected for region size is lower in tumor regions and higher outside them than in controls, and that the model parameters go with global efficiency and, in tumor regions, with reaction time and sustained attention. The claims were written from the full text and the authors' code, without the figures. Every claim could be tested, but with a simulator written from the group's public C code and the Methods, as the program the authors ran is not public. The mean fit is 0.264 against 0.33 +/- 0.09, and it depends on high values of the global coupling G: 23 of 36 subjects have their optimum at the highest value explored, and at G = 1.5 the mean fit is 0.191. Individual tuning beats average parameters by 0.156 and 0.152 where the paper has 0.063 and 0.066, so that claim fails for a larger gain; with one J per region in both average variants the differences are 0.060 and 0.066. The three changes of outcome come from running the simulator in steps of 0.1 ms, as in the linked C code, in place of 1 ms. The link of G with global efficiency went to not reproduced (r = -0.264, p = 0.14, against r = -0.635 at 1 ms and -0.67 in the paper), and it is also gone at 1 ms when G may go up to 4.45 or 6. `model-fit-tracks-sc-fc` went to not reproduced only for being stronger than the paper's interval (r = 0.845 against 0.45 to 0.82), and `fig3a-j-tumor-mean-trend` to reproduced as a threshold result (p = 0.071, and 0.041 at 1 ms). The rule to prefer 0.1 ms was written after the results at both steps were known, that run has one seed and holds its target rate less well (77% of regions within 0.3 Hz, against 98%), and the three Figure 2 claims and `tr-simulated-fc-similar` were not tested with it. The link of J outside the tumor with global efficiency is not significant in any of twelve readings (r = -0.225, p = 0.134, against -0.45). The size-corrected group differences of Figure 3C and 3D reproduce (p = 0.001 and 0.007) but vanish when the size regression has an intercept (p = 0.197 and 0.970), which the authors' code leaves out. The link of J in tumor regions with reaction time holds (t = -5.20), and that with sustained attention is fragile (p = 0.049, and with size in voxels none of the eleven other definitions of the tumor regions reproduces it). Round 1 found that the ceiling on G was disclosed but not tested and that the second tuning rule had been stopped too early; in reply G was run up to 6 and that rule for up to 10,000 rounds. Round 2 found sentences the outputs did not support, which were corrected, and noted that no run covered all subjects at 0.1 ms. Round 3 found numbers in the record that came from another run of the same code and seed; the simulations differ a little between runs, likely from rounding on another processor, which was not traced, and both sets are now given. The author asked a reader no questions. An early version of the tuning missed its target rate at high G in about half of the subjects and was replaced after its outcomes had been seen, which the record states. The main notebook took 28 minutes and the seeds notebook 45 at first; in the second revision the full run took nearly two hours and stopped in `seeds.ipynb` on a labelling error, which was fixed, and all four notebooks passed a complete clean run at the end.

In `derivatives/tumor_masks`, 20 of the 25 subject folders hold another patient's mask than the folder names, and the masks of PAT02, PAT03, PAT05 and PAT06 are in `derivatives/mriqc`, in the folders of PAT27, PAT28, PAT29 and PAT31 (major); the file names are right, as each mask lies on the voxel grid of the T1 scan of the patient the file names, but a user who goes by folder analyses the wrong patient's tumor. In `derivatives/mriqc`, none of the 32 subject folders with a functional report holds the report of the subject it names (major). The FreeSurfer parcellations, the lists of regions counted as tumor, the diffusion intensity normalization factors and the motion estimates are not in the dataset, so the tumor regions of glioma patients cannot be determined as in the paper (major). `tract_lengths.txt` is empty for 35 of 36 subjects, and the one of CON01 does not hold lengths (major). The other findings on the data are minor. The tumor masks hold interpolated values from 0 to 1 with no stated threshold, and counting every voxel above 0 gives volumes up to nine times those of Table 1 (PAT27, 113.6 against 13.24 cm3), where 0.5 comes close for most patients. The variables of `FC.mat` and the matrices in `derivatives/TVB` are not described. The structural matrix of PAT26 has a region without any link, where the paper says all networks remained fully connected. The slice times run in sequence for all 36 subjects, where the paper says the acquisition was interleaved, and the scan of CON09 has 46 slices where the others have 42. The mean five-choice movement time of PAT29 in `participants.tsv` is 4405 with a median of 440.5, likely a misplaced decimal point. In the paper's code, the linked C code belongs to the group's hybrid model and sets J_NMDA to 0, so as it stands it does not run the model the Methods describe. In the paper, the Results give a negative association between reaction time and J in tumor regions, while the Discussion says that patients who did worse had higher values, and the sentence on cognitive scores without an association names one measure twice. The questions put to the paper's authors are how J was tuned, with what step, window and number of rounds, and how many subjects had their optimal G at the limit of 3; which regions were counted as tumor in each patient; whether J in the two average variants of Figure 2 was one number, one per region or, for Figure 2A, tuned anew for each matrix; and which regions entered the tests of size and connections, and whether they were pooled or averaged per patient.

The author's points on the protocol: seeds are set per claim, but one set of simulations serves 23 claims, and the seed of `model-fit-mean` was used for all of them; it does not say what to do when five full runs exceed the time limit, and the seeds were run on a coarser grid of G; it does not say whether a stand-in for missing data counts as `assumed`, which was set only where another reading or definition changes the outcome; the rule for several readings is said not to apply to claims of absence but does not cover an open method upstream, such as the simulator, and all readings were run; "filed under the wrong subject" is an example of critical, but critical also requires that nothing in the files shows it, and the misfiled data were rated major because the file names do; the README is part of the run hash, so editing it forces a full rerun, which the protocol does not warn of; and it has no rule for changing a method after seeing results, which was disclosed in the record for the two claims whose outcome changed.

Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program and its tuning are not available. Individual tuning gained more over average parameters than reported, and the paper leaves those averages undefined. Tumor regions were rebuilt, as the authors' lists are not deposited.

## End of run

17 turns, 1 minutes, $1.30 at API prices, result: success.
