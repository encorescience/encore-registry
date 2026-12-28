# schneider-2019 · recorder · run 50190828279

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py schneider-2019; ls transcripts/schneider-2019/ summaries | head -50; cat attempts/schneider-2019-01.yaml
```

```
<persisted-output>
Output too large (47.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a07e03c-fa81-4956-9998-55dc4379e63f/tool-results/b7oqt00qz.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [EBRAINS:WQQ0-PSR](https://search.kg.ebrains.eu/instances/83181fdf-63ad-4e92-a541-a0af27efda16), [ZENODO:1489228](https://zenodo.org/records/1489228) | [Schneider et al. 2019](https://doi.org/10.1073/pnas.1814504116) | 2 | 2 | 0 | 19 | [`schneider-2019`](entries/schneider-2019) |
summaries:
README.md
adams-2017-01.md
aimon-2019-01.md
alasfour-2024-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/schneider-2019-01.yaml; ls transcripts/schneider-2019/; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; head -3 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (82.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a07e03c-fa81-4956-9998-55dc4379e63f/tool-results/br2w4v2ey.txt

Preview (first 2KB):
schema_version: 3
id: schneider-2019-01
datasets:
- archive: ebrains
  id: wqq0-psr
  version: v1
  doi: 10.25493/WQQ0-PSR
  relation: primary
- archive: zenodo
  id: "1489228"
  version: "1489228"
  doi: 10.5281/zenodo.1489228
  relation: primary
paper: doi:10.1073/pnas.1814504116
date: 2026-12-17
entry: schneider-2019
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a07e03c-fa81-4956-9998-55dc4379e63f/tool-results/br2w4v2ey.txt"
}
```

```
1	schema_version: 3
2	id: schneider-2019-01
3	datasets:
4	- archive: ebrains
5	  id: wqq0-psr
6	  version: v1
7	  doi: 10.25493/WQQ0-PSR
8	  relation: primary
9	- archive: zenodo
10	  id: "1489228"
11	  version: "1489228"
12	  doi: 10.5281/zenodo.1489228
13	  relation: primary
14	paper: doi:10.1073/pnas.1814504116
15	date: 2026-12-17
16	entry: schneider-2019
17	provenance:
18	  kind: agent
19	  accountable:
20	    name: CatalystNeuro
[... 785 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8a07e03c-fa81-4956-9998-55dc4379e63f/tool-results/br2w4v2ey.txt",
 "offset": 806,
 "limit": 460
}
```

```
806	ms though the timestamps show longer pauses, and hold times include 14,139
807	zeros, 6 negative values (5 near minus one day) and 643 values over 5 s;
808	which column is right could not be established. 1.9% of the keystroke rows
809	(178,486 of 9,316,024, in 93 users) repeat an earlier row of the same user in
810	every field, 80% of rows in user 0EA27ICBLF, and 32 of the 53 participants of
811	the analysis subset have repeats; the finding was rated major and lowered to
812	minor in round 2. 10 user files have no keystroke files and 49 users with
813	keystroke files (301,835 keystrokes) have no user file, so their disease
814	status is unknown. Four PD users have an empty Impact field, which Table 3's
815	68 Mild participants count as Mild without saying so, and UPDRS is "Don't
816	know" for 209 of the 217 users with keystrokes. The project page calls the
817	keystroke files comma separated where they are tab separated and omits Hand S
818	and Direction SS, and 834 of 9,316,858 lines do not parse. The keystroke dates
819	start on 7 June 2016, where the paper gives July 2016. The Group B dataset
820	holds no medication records, so the paper's levodopa filter cannot be formed,
821	and it gives 21 PD and 40 controls (14 PD in its de-novo set alone) against
822	the paper's 12 and 38. Four questions are put to the paper's author: how
823	Table 7 was evaluated, with the form of Eq 2 and the scikit-learn version,
824	whether the keystroke rows were cleaned, whether an empty Impact field
825	counted as Mild, and how levodopa status was known for Group B and which
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/schneider-2019/author-report.md; echo ======; cat transcripts/schneider-2019/author-revise-1-report.md; echo =====; cat transcripts/schneider-2019/author-revise-2-report.md
```

```
I ran steps 1 to 6 of the Author protocol and the handover is built. Four of the 23 claims could be tested, all four resting on a stated assumption; the other 19 are blocked. The final notebook run passed `entry.py all` (18.9 min, peak 7.1 GB), and its outputs match the earlier runs number for number. Nothing is committed.

The EBRAINS files could not be read: the data proxy lists all 141 files but returns HTTP 403 for every one ("underlying bucket is not public"). I read the paper's own Zenodo deposit instead (ZENODO:1489228, version 1.0.1, the newest), which EBRAINS names as its source. It holds the same files with the same names and byte sizes; only two small JSON files of sub-01 are EBRAINS-only. The registry should list the paper on ZENODO:1489228.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| hmt-localizer-bilateral | reproduced (assumed): FDR thresholds within 10% in 5 of 5 subjects under both FDR sets; clusters in both hemispheres at least 30 mm from the midline |
| physical-clusters | partially reproduced (assumed): clusters in every subject, but thresholds within tolerance in at most 3 of 5 (S3 and S9 always outside) |
| fig2b-physical-similar-pattern | reproduced (assumed): expected signs in all 5 subjects under 37 of 48 readings, 4 of 5 under the other 11 |
| tables2-physical-modulation | partially reproduced (assumed): signs match (all 20 under many readings), but at most 4 of 20 values within the paper's standard errors |
| 11 claims on ambiguous motion and behaviour | blocked, `data_missing` (no button presses) |
| 5 claims on control experiments I to III | blocked, `data_missing` (not deposited) |
| fig4d-columnarity-physical, figs10-directional-autocorrelation, tables3-cortical-thickness | blocked, `not_runnable` (BrainVoyager segmentation and grid sampling; the hand-polished segmentation and ROI are also not deposited) |

**(2) Dataset, assumptions and questions**

Findings about the data:
- **No events, behaviour or sidecar files.** The butto
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la transcripts/schneider-2019/; cat transcripts/schneider-2019/verifier-1-report.md transcripts/schneider-2019/verifier-2-report.md; grep -n -i -B2 -A12 'schneider\|wqq0' targets/dandisets.json | head -60
```

```
total 624
drwxr-xr-x   2 runner runner   4096 Dec 18 00:17 .
drwxr-xr-x 453 runner runner  20480 Dec 18 00:17 ..
-rw-r--r--   1 runner runner   6199 Dec 18 00:17 author-report.md
-rw-r--r--   1 runner runner   3960 Dec 18 00:17 author-revise-1-report.md
-rw-r--r--   1 runner runner 120837 Dec 18 00:17 author-revise-1.md
-rw-r--r--   1 runner runner   3496 Dec 18 00:17 author-revise-2-report.md
-rw-r--r--   1 runner runner  82397 Dec 18 00:17 author-revise-2.md
-rw-r--r--   1 runner runner 207281 Dec 18 00:17 author.md
-rw-r--r--   1 runner runner   2635 Dec 18 00:17 claims-check-report.md
-rw-r--r--   1 runner runner  22440 Dec 18 00:17 claims-check.md
-rw-r--r--   1 runner runner   4776 Dec 18 00:17 claims-report.md
-rw-r--r--   1 runner runner  73014 Dec 18 00:17 claims.md
-rw-r--r--   1 runner runner   7969 Dec 18 00:17 verifier-1-report.md
-rw-r--r--   1 runner runner  28606 Dec 18 00:17 verifier-1.md
-rw-r--r--   1 runner runner   8113 Dec 18 00:17 verifier-2-report.md
-rw-r--r--   1 runner runner  22035 Dec 18 00:17 verifier-2.md
**A. Outcomes** (24 claims in the claims file. The notebook tests 4 and marks 20 blocked.)

| Claim | My outcome | Reason |
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 6000 claims/schneider-2019.yaml; grep -n -E '^- id:|^  id:|figure:|central|abstract' claims/schneider-2019.yaml | head -80
```

```
# Claims for Schneider, Kemper, Emmerling, De Martino & Goebel (2019), PNAS 116(13), "Columnar
# clusters in the human motion complex reflect consciously perceived motion axis".
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6421420, open access JATS), main
# text, figure legends and Materials and Methods, with the SI Appendix (pnas.1814504116.sapp.pdf,
# 28 pages, SI Materials and Methods, SI Results, SI Discussion, Figs. S1 to S13 legends, Tables
# S1 to S4) from PMC's open-data files. The main-text reference list is not in the text; refs 43
# and 44 (data and scripts) were identified from the SI and the code repository's README. The main
# PDF is not under paper/, so numbers drawn only in main figures (Fig. 3B intervals, Fig. 4D
# intervals) cannot be read.
#
# Code read: github.com/MSchnei/motion_quartet_scripts at commit 68aa2c40b00cd66d78f1c6f73f02d5ddc1e8237a
# (2019-02-27), archived as Zenodo record 1489246. It holds the PsychoPy stimulus scripts
# (MotionQuartet/ambiguous.py and unambiguous.py, the hMT+ localizer, the random dot motion
# scripts for control experiments I and II) and the preprocessing scripts per subject and
# session (BrainVoyager slice scan time correction and high-pass filtering with a GLM Fourier
# basis of 5 cycles, SPM12 motion correction, FSL topup, FLIRT and FNIRT). It holds no code for
# the statistics (GLMs, permutation tests, correlations, grid sampling, Meng's test). The pRF
[... 103 more lines not kept]
```

**Agent**

Sources read. Checking whether the targets file has an entry for this EBRAINS dataset, and which version the attempt pins.

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
L=d if isinstance(d,list) else d.get('dandisets',d)
for e in L:
    s=json.dumps(e)
    if 'WQQ0' in s.upper() or '1489228' in s or 'schneider-2019' in s:
        print(json.dumps(e,indent=1))
E
sed -n 1,40p summaries/aimon-2019-01.md; cat summaries/alonso-2020-01.md
```

```
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not, in tests resting on a spike threshold and burst bounds the paper does not give. Slow time scales in crashed networks could not be tested, as three of their five models are not in the deposit.
```

**Agent calls Bash**

```bash
cd  grep -n -i 'wqq0\|83181fdf' -r targets/ | head; ls targets; grep -rn -i 'wqq0' targets/*.json | head -3
```

```
targets/ebrains_choices.yaml:40:  - 10.25493/WQQ0-PSR
targets/ebrains.json:13552:   "id": "wqq0-psr",
targets/ebrains.json:13553:   "kg_id": "83181fdf-63ad-4e92-a541-a0af27efda16",
targets/ebrains.json:13555:   "url": "https://search.kg.ebrains.eu/instances/83181fdf-63ad-4e92-a541-a0af27efda16",
targets/ebrains.json:13556:   "doi": "10.25493/WQQ0-PSR",
targets/ebrains.json:13560:    "10.25493/WQQ0-PSR"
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
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 13540,13600p targets/ebrains.json
```

```
"papers": [
    {
     "doi": "10.1186/s12915-022-01298-z",
     "title": "Transcriptomic underpinnings of high and low mirror aggression zebrafish behaviours",
     "relation": "IsDocumentedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "wqq0-psr",
   "kg_id": "83181fdf-63ad-4e92-a541-a0af27efda16",
   "name": "Columnar clusters in the human motion complex reflect consciously perceived motion axis",
   "url": "https://search.kg.ebrains.eu/instances/83181fdf-63ad-4e92-a541-a0af27efda16",
   "doi": "10.25493/WQQ0-PSR",
   "published_version": "v1",
   "latest": true,
   "versions": [
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/ebrains.json'));L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
e=[x for x in L if x.get('id')=='wqq0-psr'][0];print(e.get('catalystneuro'),e.get('papers'))"; grep -n "runtime_minutes\|runtime\|peak" attempts/schneider-2019-01.yaml entries/schneider-2019/entry.yaml | head
```

```
[] [{'doi': '10.1073/pnas.1814504116', 'title': 'Columnar clusters in the human motion complex reflect consciously perceived motion axis', 'relation': 'IsDocumentedBy', 'resource_type': 'JournalArticle', 'preprint': False}]
attempts/schneider-2019-01.yaml:330:    tested fdr_threshold, trough_to_peak, the HRF, the period counts, the leave-one-run-out split and ar2_glm_t on
entries/schneider-2019/entry.yaml:16:  runtime_minutes: 40
```

**Agent**

The target entry is in `targets/ebrains.json` (there is none in `dandisets.json`), and its `catalystneuro` field is empty. Writing both files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/schneider-2019-01.md",
 "content": "# schneider-2019, Schneider et al. 2019\n\nTwo claims reproduced on the dataset, two partially reproduced and 19 blocked,\n16 for missing data and three, `fig4d-columnarity-physical`,\n`figs10-directional-autocorrelation` and `tables3-cortical-thickness`, as not\nrunnable. All four tested outcomes rest on an assumption: the hMT+ ROI is taken\nas the localizer-significant voxels at least 25, 30 or 35 mm from the midline in\nplace of the hand-drawn grey-matter ROI, and the periods of physical motion come\nfrom the stimulus axis changes. The first verification round agreed with all 23\noutcomes, though it would have given the three not-runnable claims another\nblocked reason, which the author kept; the second round also agreed with all 23,\nand nothing was proposed after it, so there was no third round. It pins EBRAINS\nWQQ0-PSR v1, whose files return HTTP 403, and read the same files from the\npaper's own Zenodo deposit (record 1489228, version 1.0.1), which EBRAINS names\nas its source. The paper, Schneider, Kemper, Emmerling, De Martino and Goebel,\n\"Columnar clusters in the human motion complex reflect consciously perceived\nmotion axis\" (PNAS 116(13)), records 7 T fMRI at 0.8 mm in five subjects and\nreports that clusters in hMT+ tuned to horizontal or vertical physical motion\ntrack the perceived axis of an ambiguous motion quartet, that physical motion\npreferences are organized in columns, and control experiments on axis tuning,\nretinotopic matching and pRF coverage. The claims were written from the version\nof record and its SI Appendix, with the authors' stimulus and preprocessing code\n(MSchnei/motion_quartet_scripts), which holds no statistics code. The hMT+\nlocalizer reproduces, with FDR thresholds within 10% in all five subjects and a\nlateral cluster in each hemisphere. Horizontal and vertical physical motion\nclusters are found in every subject, but thresholds are within tolerance in at\nmost four (S1, S7, S8 and S9, only under OLS with the largest-cluster ROI), and\nS3 is outside under every reading (OLS 4.05 to 4.45 against 3.01).\n`fig2b-physical-similar-pattern` reproduces in 107 of 192 readings on all runs,\nbut the outcome rests on S3, whose clusters hold 0 to 12 voxels per fold. In\nTable S2 all 20 signs match, but at most 4 of 20 values are within the paper's\nstandard errors against the 16 required, with per-period means larger than the\npaper's (median ratio 1.56 to 2.76). The 11 ambiguous motion and behaviour\nclaims, the paper's main result among them, lack the button presses, the five\ncontrol experiment claims lack their sessions, and the columnarity and\nthickness claims need BrainVoyager grid sampling of a hand-polished\nsegmentation; an automatic segmentation of the deposited T1w and PDw images\ncould test them in part and was not attempted. Round 1 found that S3's\nsession-1 runs register poorly (r = 0.60 and 0.59), that the ROI proxy is\nlarger than Table S1, that only OLS was run, and that an empty cluster passed the\nsign test; in reply session-2-only readings, a largest-cluster ROI and an AR(2)\nGLM were added and the bug was fixed, and no outcome changed, while S9 came\nwithin tolerance. Round 2 found that the notebook's printed outputs did not\nmatch the prose, as S3's registration had landed on different optima in\ndifferent executions (r = 0.574 or 0.587) because the correlation cost varied\nwith the CPU's vector kernels; the cost is now rounded to 1e-9, two full runs\ngave identical outputs, and every number was re-derived. The author's session\ntook about 3 h (16:52 to 19:52 UTC), and the notebook ran in 19 to 39 minutes\ndepending on Zenodo's speed, with peak memory 6.5 to 7.1 GB. Along the way\nEBRAINS refused every file, a Zenodo HTTP 500 while reading the zip index led\nto retries, and a first registration misaligned sub-07 (r = 0.43) until it was\nbounded and searched along the slab normal.\n\nEBRAINS WQQ0-PSR v1 is marked free access and lists its files anonymously, but\nevery file, the README included, returns HTTP 403 (\"the underlying bucket is not\npublic\"); the Zenodo deposit holds the same files with the same names and sizes,\nwith two small JSON files of sub-01 only on EBRAINS (major). The dataset holds\nno events, behaviour or log files, so the button presses that define every\nperceptual period of the ambiguous motion experiment are missing, though the\npaper's code repository refers to stimulus information in `*.tsv` files; also\nmissing are the session-1 localizer run, control experiments I to III, and the\nhand-drawn hMT+ ROI and polished segmentation (major). No file gives the timing\nof the conditions; the physical motion design was rebuilt from the stimulus\nscript, and which of four condition files each localizer run used was found by\nfitting (run 1 file 1, run 2 file 2 in every subject) (minor). The four\nsession-1 ambiguous and physical motion runs of sub-01 have 301 volumes where\nthe SI states 300, and sub-07's session-1 phase1 field map has 6 volumes where 5\nare stated (minor). The SI describes physical motion in 40 s blocks, but the\nstimulus code builds 80 s blocks of eight alternating periods, which gives the\nstated 300 volumes; on the data the code's design finds clusters in every\nsubject and the 40 s design finds none. Two questions are put to the paper's\nauthors: whether the ROI masks or the segmentation could be deposited, and\nwhich predictors the physical motion GLM held, as the reported dof (1492 and\n1792) imply eight parameters whatever the number of runs. One question went to\na reader in `questions/schneider-2019.yaml`, whether the fig2b criterion should\nalso require the comparison with ambiguous motion.\n\nThe author's points on the protocol: it has no case for a target whose files\nare unreadable while an identical copy exists elsewhere, and the site build\ncrashed unless the attempt's datasets included EBRAINS, so both were listed and\nZenodo also put under `inputs`; when the dataset has no events the design must\ncome from the paper's code while the claims' `data` field stays `dataset`, and\nthe code was recorded under `inputs` only; `docs/archives/zenodo.md` says\nnothing about throughput, which needed 16 parallel range requests; editing only\nthe entry README invalidated the stamp and forced a full 19-minute re-run;\nconclusions written in the executed notebook need two full runs of a long\nnotebook; the clock check assumes trial tables, and a shifted design was used\ninstead; and the rule for `measured` does not cover the case where no reading\nmatches, so the reading with the most thresholds within tolerance was recorded.\n"
}
```

```
File created successfully at: docs/pilot-notes/schneider-2019-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/schneider-2019-01.md",
 "content": "The paper's main finding, that clusters in hMT+ tuned to horizontal or vertical motion track the consciously perceived axis of an ambiguous display, could not be tested, because the button presses that define the perceptual periods are not in the dataset. The columnar organization of motion preferences could not be tested either, as it rests on a hand-polished segmentation that is not deposited and on commercial software that could not be run. The hMT+ localizer reproduced in every subject. Horizontal and vertical clusters for physical motion appeared in every subject, with significance thresholds matching the paper in four of five. Their responses had the expected signs but were larger than reported, and the full pattern rests on one subject's very small clusters.\n"
}
```

```
File created successfully at: summaries/schneider-2019-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/schneider-2019-01.md; grep -c -i 'rather\|—' docs/pilot-notes/schneider-2019-01.md summaries/schneider-2019-01.md; git status --short
```

```
122 summaries/schneider-2019-01.md
docs/pilot-notes/schneider-2019-01.md:0
summaries/schneider-2019-01.md:0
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
?? docs/pilot-notes/schneider-2019-01.md
?? scripts
?? summaries/schneider-2019-01.md
```

**Agent**

The summary is 122 words, so I'll trim it below 120.

**Agent calls Write**

```json
{
 "file_path": "summaries/schneider-2019-01.md",
 "content": "The paper's main finding, that clusters in hMT+ tuned to horizontal or vertical motion track the consciously perceived axis of an ambiguous display, could not be tested, because the button presses that define the perceptual periods are not in the dataset. The columnar organization of motion preferences could not be tested either, as it rests on a hand-polished segmentation that is not deposited and on commercial software that could not be run. The hMT+ localizer reproduced in every subject. Horizontal and vertical clusters for physical motion appeared in every subject, with thresholds matching the paper in four of five. Their responses had the expected signs but were larger than reported, and the pattern rests on one subject's tiny clusters.\n"
}
```

```
The file summaries/schneider-2019-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/schneider-2019-01.md
```

```
119 summaries/schneider-2019-01.md
```

**Agent**

# schneider-2019, Schneider et al. 2019

Two claims reproduced on the dataset, two partially reproduced and 19 blocked,
16 for missing data and three, `fig4d-columnarity-physical`,
`figs10-directional-autocorrelation` and `tables3-cortical-thickness`, as not
runnable. All four tested outcomes rest on an assumption: the hMT+ ROI is taken
as the localizer-significant voxels at least 25, 30 or 35 mm from the midline in
place of the hand-drawn grey-matter ROI, and the periods of physical motion come
from the stimulus axis changes. The first verification round agreed with all 23
outcomes, though it would have given the three not-runnable claims another
blocked reason, which the author kept; the second round also agreed with all 23,
and nothing was proposed after it, so there was no third round. It pins EBRAINS
WQQ0-PSR v1, whose files return HTTP 403, and read the same files from the
paper's own Zenodo deposit (record 1489228, version 1.0.1), which EBRAINS names
as its source. The paper, Schneider, Kemper, Emmerling, De Martino and Goebel,
"Columnar clusters in the human motion complex reflect consciously perceived
motion axis" (PNAS 116(13)), records 7 T fMRI at 0.8 mm in five subjects and
reports that clusters in hMT+ tuned to horizontal or vertical physical motion
track the perceived axis of an ambiguous motion quartet, that physical motion
preferences are organized in columns, and control experiments on axis tuning,
retinotopic matching and pRF coverage. The claims were written from the version
of record and its SI Appendix, with the authors' stimulus and preprocessing code
(MSchnei/motion_quartet_scripts), which holds no statistics code. The hMT+
localizer reproduces, with FDR thresholds within 10% in all five subjects and a
lateral cluster in each hemisphere. Horizontal and vertical physical motion
clusters are found in every subject, but thresholds are within tolerance in at
most four (S1, S7, S8 and S9, only under OLS with the largest-cluster ROI), and
S3 is outside under every reading (OLS 4.05 to 4.45 against 3.01).
`fig2b-physical-similar-pattern` reproduces in 107 of 192 readings on all runs,
but the outcome rests on S3, whose clusters hold 0 to 12 voxels per fold. In
Table S2 all 20 signs match, but at most 4 of 20 values are within the paper's
standard errors against the 16 required, with per-period means larger than the
paper's (median ratio 1.56 to 2.76). The 11 ambiguous motion and behaviour
claims, the paper's main result among them, lack the button presses, the five
control experiment claims lack their sessions, and the columnarity and
thickness claims need BrainVoyager grid sampling of a hand-polished
segmentation; an automatic segmentation of the deposited T1w and PDw images
could test them in part and was not attempted. Round 1 found that S3's
session-1 runs register poorly (r = 0.60 and 0.59), that the ROI proxy is
larger than Table S1, that only OLS was run, and that an empty cluster passed the
sign test; in reply session-2-only readings, a largest-cluster ROI and an AR(2)
GLM were added and the bug was fixed, and no outcome changed, while S9 came
within tolerance. Round 2 found that the notebook's printed outputs did not
match the prose, as S3's registration had landed on different optima in
different executions (r = 0.574 or 0.587) because the correlation cost varied
with the CPU's vector kernels; the cost is now rounded to 1e-9, two full runs
gave identical outputs, and every number was re-derived. The author's session
took about 3 h (16:52 to 19:52 UTC), and the notebook ran in 19 to 39 minutes
depending on Zenodo's speed, with peak memory 6.5 to 7.1 GB. Along the way
EBRAINS refused every file, a Zenodo HTTP 500 while reading the zip index led
to retries, and a first registration misaligned sub-07 (r = 0.43) until it was
bounded and searched along the slab normal.

EBRAINS WQQ0-PSR v1 is marked free access and lists its files anonymously, but
every file, the README included, returns HTTP 403 ("the underlying bucket is not
public"); the Zenodo deposit holds the same files with the same names and sizes,
with two small JSON files of sub-01 only on EBRAINS (major). The dataset holds
no events, behaviour or log files, so the button presses that define every
perceptual period of the ambiguous motion experiment are missing, though the
paper's code repository refers to stimulus information in `*.tsv` files; also
missing are the session-1 localizer run, control experiments I to III, and the
hand-drawn hMT+ ROI and polished segmentation (major). No file gives the timing
of the conditions; the physical motion design was rebuilt from the stimulus
script, and which of four condition files each localizer run used was found by
fitting (run 1 file 1, run 2 file 2 in every subject) (minor). The four
session-1 ambiguous and physical motion runs of sub-01 have 301 volumes where
the SI states 300, and sub-07's session-1 phase1 field map has 6 volumes where 5
are stated (minor). The SI describes physical motion in 40 s blocks, but the
stimulus code builds 80 s blocks of eight alternating periods, which gives the
stated 300 volumes; on the data the code's design finds clusters in every
subject and the 40 s design finds none. Two questions are put to the paper's
authors: whether the ROI masks or the segmentation could be deposited, and
which predictors the physical motion GLM held, as the reported dof (1492 and
1792) imply eight parameters whatever the number of runs. One question went to
a reader in `questions/schneider-2019.yaml`, whether the fig2b criterion should
also require the comparison with ambiguous motion.

The author's points on the protocol: it has no case for a target whose files
are unreadable while an identical copy exists elsewhere, and the site build
crashed unless the attempt's datasets included EBRAINS, so both were listed and
Zenodo also put under `inputs`; when the dataset has no events the design must
come from the paper's code while the claims' `data` field stays `dataset`, and
the code was recorded under `inputs` only; `docs/archives/zenodo.md` says
nothing about throughput, which needed 16 parallel range requests; editing only
the entry README invalidated the stamp and forced a full 19-minute re-run;
conclusions written in the executed notebook need two full runs of a long
notebook; the clock check assumes trial tables, and a shifted design was used
instead; and the rule for `measured` does not cover the case where no reading
matches, so the reading with the most thresholds within tolerance was recorded.

---

The paper's main finding, that clusters in hMT+ tuned to horizontal or vertical motion track the consciously perceived axis of an ambiguous display, could not be tested, because the button presses that define the perceptual periods are not in the dataset. The columnar organization of motion preferences could not be tested either, as it rests on a hand-polished segmentation that is not deposited and on commercial software that could not be run. The hMT+ localizer reproduced in every subject. Horizontal and vertical clusters for physical motion appeared in every subject, with thresholds matching the paper in four of five. Their responses had the expected signs but were larger than reported, and the pattern rests on one subject's tiny clusters.

---

`targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/ebrains.json`, where the `catalystneuro` field is empty, so the findings paragraph doesn't open with the conversion sentence.

## End of run

17 turns, 2 minutes, $0.94 at API prices, result: success.
