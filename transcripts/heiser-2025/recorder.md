# heiser-2025 · recorder · run 48992495402

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py heiser-2025; ls transcripts/heiser-2025/; wc -c attempts/heiser-2025-02.yaml claims/heiser-2025.yaml transcripts/heiser-2025/*; ls docs/pilot-notes | grep -- -02
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [001184](https://dandiarchive.org/dandiset/001184) | [Heiser et al. 2025](https://doi.org/10.1038/s41467-025-58688-4) | 7 | 9 | 1 | 28 | [`heiser-2025`](entries/heiser-2025) |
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
reconcile-report.md
reconcile.md
verifier-1-report.md
verifier-1.md
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; grep -n "^| Dandiset\|^| ---" README.md | head; grep -n -A12 '"001184"' targets/dandisets.json; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/beq3phbon.txt

Preview (first 2KB):
=== adams-2017-01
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
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/beq3phbon.txt"
}
```

```
1	=== adams-2017-01
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 530 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep heiser; ls docs/pilot-notes | grep heiser; ls summaries | grep heiser; sed -n 5745,5775p targets/dandisets.json; grep -n "| Dandiset" README.md; cat tools/readme_row.py | head -60; cat summaries/alasfour-2024-01.md
```

```
heiser-2025-01.yaml
heiser-2025-02.yaml
   "approaches": [
    "microscopy approach; cell population imaging",
    "behavioral approach"
   ],
   "papers": [
    {
     "doi": "10.1038/s41467-025-58688-4",
     "title": "Brain-wide microstrokes affect the stability of memory circuits in the hippocampus",
     "relation": "IsDescribedBy",
     "resource_type": null,
     "preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "001187",
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/heiser-2025-02.yaml
```

```
<persisted-output>
Output too large (65.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/bsyq51eta.txt

Preview (first 2KB):
schema_version: 3
id: heiser-2025-02
datasets:
- archive: dandi
  id: "001184"
  version: 0.240829.1458
  doi: 10.48324/dandi.001184/0.240829.1458
  relation: primary
paper: doi:10.1038/s41467-025-58688-4
date: 2026-12-12
entry: heiser-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/bsyq51eta.txt"
}
```

```
1	schema_version: 3
2	id: heiser-2025-02
3	datasets:
4	- archive: dandi
5	  id: "001184"
6	  version: 0.240829.1458
7	  doi: 10.48324/dandi.001184/0.240829.1458
8	  relation: primary
9	paper: doi:10.1038/s41467-025-58688-4
10	date: 2026-12-12
11	entry: heiser-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 941 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/bsyq51eta.txt",
 "offset": 962
}
```

```
962	  - claim: fig2c-early-turnover
963	    agrees: true
964	    outcome: blocked
965	    reason: Cell 16, across all 295 files, analysis/ is empty, the only reference images are the mean
966	      and correlation images, and the TwoPhotonSeries has shape (0, 0, 0).
967	    response: No change.
968	  - claim: fig2c-late-reconsolidation
969	    agrees: true
970	    outcome: blocked
971	    reason: Cell 16, across all 295 files, analysis/ is empty, the only reference images are the mean
972	      and correlation images, and the TwoPhotonSeries has shape (0, 0, 0).
973	    response: No change.
974	  - claim: fig2d-sham-class-maintenance
975	    agrees: true
976	    outcome: blocked
977	    reason: Cell 16, across all 295 files, analysis/ is empty, the only reference images are the mean
978	      and correlation images, and the TwoPhotonSeries has shape (0, 0, 0).
979	    response: No change.
980	  - claim: fig2d-stroke-class-loss
981	    agrees: true
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
head -1 docs/pilot-notes/*-02.md | grep '^#' | sort | uniq -c | sort -rn | head; head -1 docs/pilot-notes/*-02.md | grep '^#' | head -20; ls -t docs/pilot-notes/*-02.md | head -3
```

```
1 # zhu-2023, Zhu et al. 2023, second attempt
      1 # zhai-2025, Zhai et al. 2025, again on the draft (2026-11-15)
      1 # zaki-2024, Zaki et al. 2024, second attempt
      1 # yang-2025, Yang et al. 2025, second attempt
      1 # valero-2022, Valero et al. 2022, again on version 0.261203.0131
      1 # tingley-2019, Tingley et al. 2019, second attempt
      1 # tingley-2018 again, Tingley et al. 2018
      1 # sylwestrak-2022, Sylwestrak et al. 2022, second attempt
      1 # senzai-2017, Senzai et al. 2017, second attempt
      1 # sabatini-2024, Sabatini et al. 2024, second attempt
# amjad-2025, Amjad et al. 2025, second attempt
# arbabi-2023, Arbabi et al. 2023, second attempt
# asari-2009, Asari et al. 2009, second attempt
# boran-2022, Boran et al. 2022, again (blind repeat of boran-2022-01)
# calvigioni-2023, Calvigioni et al. 2023, second attempt
# 001933 again, Chen et al. 2026, under pilot-7 (2026-10-15)
# choi-2025, Choi et al. 2025, second attempt
# 000138, Churchland et al. 2010
# churchland-2012, Churchland et al. 2012, second attempt
# dard-2022, Dard et al. 2022, second attempt
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/zhu-2023-02.md docs/pilot-notes/yang-2025-02.md; cd transcripts/heiser-2025; for f in author-report.md author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md reconcile-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (36.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/bpfw149f6.txt

Preview (first 2KB):
# zhu-2023, Zhu et al. 2023, second attempt

Seven claims reproduced on the dataset, four partially, seven not reproduced
and 23 blocked, 21 for missing data and two, `fig3e-medial-vs-lateral` and
`ed7d-dentate-no-localization`, as `metadata_insufficient`; the claim that
also uses the MouseLight database (`with_inputs`), `ed2-mouselight-divergent`,
is counted apart and blocked, as the ALM-recipient pons it needs is not in the
dataset and the NeuronBrowser database has no version that could be pinned.
Twelve outcomes rest on an assumption, most on the one the region claims
share: the dataset has no unit positions, so each unit is placed in the lobule
its craniotomy targeted, and of four readings for the two sites the
coordinates do not settle, reading b was adopted because under it the Purkinje
cells per region match the paper's (104, 74 and 71 against 103, 74 and 67).
Three outcomes are seed-sensitive. The first verification round agreed with
all 42 outcomes but raised ten problems, among them that the notebook used
recording sites as regions for Figure 5c while blocking every other region
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c756971d-89ef-454b-87a4-c52c3158efbe/tool-results/bpfw149f6.txt"
}
```

```
1	# zhu-2023, Zhu et al. 2023, second attempt
2	
3	Seven claims reproduced on the dataset, four partially, seven not reproduced
4	and 23 blocked, 21 for missing data and two, `fig3e-medial-vs-lateral` and
5	`ed7d-dentate-no-localization`, as `metadata_insufficient`; the claim that
6	also uses the MouseLight database (`with_inputs`), `ed2-mouselight-divergent`,
7	is counted apart and blocked, as the ALM-recipient pons it needs is not in the
8	dataset and the NeuronBrowser database has no version that could be pinned.
9	Twelve outcomes rest on an assumption, most on the one the region claims
10	share: the dataset has no unit positions, so each unit is placed in the lobule
11	its craniotomy targeted, and of four readings for the two sites the
12	coordinates do not settle, reading b was adopted because under it the Purkinje
13	cells per region match the paper's (104, 74 and 71 against 103, 74 and 67).
14	Three outcomes are seed-sensitive. The first verification round agreed with
15	all 42 outcomes but raised ten problems, among them that the notebook used
16	recording sites as regions for Figure 5c while blocking every other region
17	claim, the two scales of the laser trace and a bias from measuring control
18	selectivity on the trials that selected the cells; in reply 12 outcomes
19	changed, six of them from blocked once units were assigned by site. The second round
20	agreed with 41 and held that `methods-purkinje-count` should be partially
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cat verifier-1-report.md verifier-2-report.md; head -60 ../../claims/heiser-2025.yaml
```

```
**Verifier report, round 1: Heiser et al. 2025 on DANDI:001184 (0.240829.1458)**

The claims file has 45 claims. The notebook tests 16, one of them only in part (fig1g, firing-rate part blocked), and marks 29 as blocked.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-expert-licking | reproduced | Cell 25: the mean over 20 mice is 88.8% of licks in zones, and 20 of 20 mice are above 60%. Anticipatory lickers average 84.3%. |
| fig1g-performance-neural-correlations | partially_reproduced | Cell 33, early phase: place cell ratio r = 0.75 [0.47, 0.90]; within-session stability r = 0.86 (all cells) and 0.51 [0.09, 0.78] (place cells). Two of three metrics hold. Firing rate was not computed. |
| figs2-no-licking-speed-change | reproduced | Cell 27: no between-group comparison reaches p < 0.05 under Tukey (either reading) or Bonferroni, for speed or licks. The closest is healthy speed, Tukey p = 0.052. |
| fig3a-outcome-groups | partially_reproduced | Cell 21: both readings give 4 No Recovery and 5 Recovery, matching Table S2. Mouse 108 (early 0.775, late 0.697) falls outside the rule's classes; the paper's own animal_groups.csv gives the same late value of 0.697. One mouse differs. |
| fig3a-performance-time-course | reproduced | Cell 23: interaction F(22, 181) = 5.87, p = 2e-12. On day 3, No Recovery vs Sham p = 0.0001 and Recovery vs Sham p = 0.0006. |
| fig3d-decoder-healthy-above-chance | partially_reproduced | Cell 37: sensitivity is above chance in all three groups. Accuracy is above chance in Sham and No Recovery, but not in Recovery (Bonferroni p = 0.089; 0.090 without mouse 89). The per-mouse test excludes no mouse, while the paper excluded one. |
| fig3de-decoder-early-loss | partially_reproduced | Cell 39: all three required comparisons hold under the within-phase Tukey reading (p = 0.004, 0.004, 0.004) but not under the all-cells reading (accuracy p = 0.062, 0.067). Only 1 of 6 values is within tolerance (Recovery accuracy 12.40); sens
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; python -c "
import yaml;d=yaml.safe_load(open('claims/heiser-2025.yaml'))
for c in d['claims']: print(c['id'],'|',c.get('source',{}) if not isinstance(c.get('source'),dict) else c['source'].get('section'),'|',' '.join(c['statement'].split())[:220])
"; grep -n -i "abstract" claims/heiser-2025.yaml | head -20; git log --oneline -3 -- attempts/heiser-2025-01.yaml
```

```
figs1-spheres-under-window | Results, Microstrokes impair spatial memory and place cell stability, paragraph 2; Figure S1A | Microspheres were directly visible under the hippocampal imaging window in 4 of 20 animals.
figs1e-lesion-sphere-correlation | Results, Microstrokes impair spatial memory and place cell stability, paragraph 2; Figure S1E | Lesion volume and microsphere load are strongly correlated across mice (Spearman rho 0.84, p < 0.001; linear regression R2 0.94, slope 0.001).
figs1f-region-distribution | Results, Microstrokes impair spatial memory and place cell stability, paragraph 2; Figure S1F | Most microspheres and lesions lie in the neocortex (spheres 39.3%, lesions 31.3%) and the hippocampus (spheres 13.8%, lesions 14.2%), with others in subcortical regions such as thalamus and striatum.
fig1e-expert-licking | Results, Microstrokes impair spatial memory and place cell stability, paragraph 3; Figure 1E | Expert mice lick mainly in the reward zones, with more than 60% of licks inside them.
fig1f-spheres-performance | Results, Microstrokes impair spatial memory and place cell stability, paragraph 4; Figure 1F | The more microspheres a mouse has, the worse its VR task performance, most clearly early after stroke (Pearson r = -0.53, p = 0.01).
fig1g-performance-neural-correlations | Results, Microstrokes impair spatial memory and place cell stability, paragraph 4; Figure 1G | After microstrokes, mice with poor task performance have lower mean firing rates of CA1 neurons, a lower place cell ratio and lower within-session stability; task performance correlates positively with these three metric
figs1h-no-region-effect | Results, Microstrokes impair spatial memory and place cell stability, paragraph 4; Figure S1H | Regression models find no significant association between the number of microspheres in any brain region and the early post-stroke task performance or metrics of neural coding.
figs1g-visual-areas | Results, Microstrokes impair spatial memory and
[... 38 more lines not kept]
```

**Agent**

Second attempt, blind to heiser-2025-01. I have what I need from the sources and am writing both files.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/heiser-2025-02.md",
 "content": "# heiser-2025, Heiser et al. 2025, second attempt\n\nSeven claims reproduced, nine partially, one not reproduced and 28 blocked,\nall 28 for missing data. Five outcomes rest on an assumption, the claims\nheader's reading (b) of the Tukey family (groups within each phase, and for\nphases within a group Tukey-Kramer on the RM ANOVA's within-subject error):\n`figs2-no-licking-speed-change`, `fig3de-decoder-early-loss`,\n`fig3de-decoder-recovery-late`, `figs5b-noncoding-synchronous-pairs` and\n`fig5e-spatial-synchrony-decline`. The first verification round agreed with 43\nof the 45 outcomes; it gave `fig5d-synchronous-place-cell-pairs` as partially\nreproduced (weak) where the record had not reproduced, which the author kept\nand the verifier accepted in round 2, and held that `figs8-no-sex-difference`\nwas partly testable where the record had blocked it, which the author took.\nThe second round agreed with all 45, and nothing was proposed after it, so\nthere was no third round. The attempt was made blind to the first\n(heiser-2025-01), an author run marked as failed whose record has no\nverification rounds. It pins version 0.240829.1458, the version the paper\ncites and the only published one. The paper, Heiser, Kiessler, Roggenbach,\nIbanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl, \"Brain-wide microstrokes\naffect the stability of memory circuits in the hippocampus\" (Nature\nCommunications), images CA1 in mice running a 4 m virtual corridor with four\nreward zones before and after microsphere injection or sham surgery, and\nreports that microstrokes impair task performance, with four mice that do not\nrecover and five that do, that they reduce stable place cells and cause place\ncell turnover, that the loss of within-session and cross-session decoding and\nof stable network structure tracks the outcome, and that highly synchronous\nplace cells of recovered mice gather close to reward zones. The claims were\nwritten from the version of record and its supplement, with details the\nMethods leave open taken from the paper's code (Wahl-lab/Heiser_BrainwideMicrostrokes\nat commit 2bc9f98), which is the attempt's only outside input. The behaviour\nclaims reproduce: 88.8% of licks fall in the reward zones, the group by time\ninteraction is F(22, 183) = 6.16 (paper F(22, 180) = 5.38), and running speed\nand licks do not differ between groups after surgery. The outcome groups match\nTable S2 except mouse 108, injected and Sham in Table S2, which has a late-only\ndeficit (77.5% early, 69.7% late) that the Methods' rule assigns to no group.\nPlace cell ratio and within-session stability correlate with performance early\nafter stroke (r = 0.71 and 0.82), but the firing rate part was not tested, as\nthe dataset holds no CASCADE output and CASCADE was not run. The decoder is\nabove chance in five of six healthy tests (Recovery accuracy p = 0.089 after\nBonferroni), and the early loss and the Recovery rise hold under reading (b)\nwith values partly outside tolerance. `fig5d-synchronous-place-cell-pairs` is\nnot reproduced with the Methods' place cells (p = 0.29 and 0.15) and is\nreproduced in full with the code's place cell parameters, a variant;\n`fig5g-sham-reward-zones` reproduces under reading (c) of \"close\" and\n`fig5g-recovery-close-fields` holds in part only under reading (a), so no\nsingle reading supports both. The 28 blocked claims are 18 on cells matched\nacross sessions (stable place cells, transitions, the cross-session decoder,\npopulation vector correlations, network similarity), eight on histology and\ntwo on sensorimotor tests; `figs8-no-sex-difference` was tested on VR\nperformance alone (sex effect p = 0.57). The reconciliation traced the two\noutcomes that differ from the earlier attempt: `fig3a-outcome-groups`, reproduced there,\nto an error in the earlier rule, which called mouse 108 Sham without testing the\nlate phase (high confidence), and `figs8-no-sex-difference`, blocked there, to\nlabelling (medium confidence). Round 1 found that two sessions had been\ndropped on network errors and reported as missing from the dataset, that the\nwidened Methods zones gave a sensitivity chance of 53.0% against the paper's\n43.75%, that reading (b) used paired t-tests in place of Tukey-Kramer, that\nartefact ROIs and the held-out trial entered the decoder, and that figs8 was\npartly testable; in reply failed sessions are retried, sensitivity uses the\ncode's 35 of 80 reward-zone bins (chance 44.4%), Tukey-Kramer on the RM error\nmoved `fig5e-spatial-synchrony-decline` from partially reproduced to\nreproduced, runs without the artefact ROIs and with cells ranked on training\ntrials changed no outcome, and a question on the claims header's zones went\nto a reader in `questions/heiser-2025.yaml`. Round 2 found sentences the\noutputs did not support, among them a p bound of 0.27 for 0.265 and that the\nartefact ROIs left p-values unchanged, which were corrected, and noted that\nthe RM-error test has no GG correction and gives p-values far smaller than the\npaired tests' and the paper's (0.0013 against 0.071 and 0.026 for fig5e). The\nnotebook ran in 36 minutes at first, 29 of them streaming all 295 sessions\nwith 4 processes, 40 minutes after round 1 and about 45 after round 2. A first\nfull processing run of about 28 minutes was lost to an empty-bin indexing bug,\nand the author finished three minutes past the cutoff. The reconciliation\nfound the earlier entry missing from `earlier-entry/` and recovered it from a\nseparate clone.\n\nThe files hold no matches of cells across sessions, no CASCADE spike\nprobabilities, no raw or red-channel imaging (the TwoPhotonSeries is an empty\nexternal link, and the only reference images are the GCaMP mean and local\ncorrelation images), no histology and no sensorimotor tests, though the paper\nsays raw and processed data are on DANDI; the analysis/ group is empty in all\n295 files, and 28 of the 45 claims cannot be tested and two more only in part\n(major). In 18 sessions (mouse 63 days 1 to 12, mouse 89 days -13 to -6 except\n-11, mouse 95 days -13 to -6) the position runs from 0 to 1.70 m in place of 0\nto 4 m, with nothing in the files saying so, and the attempt rescales them by\n4/1.7 (major). The reward zones in the files are 33.3 cm wide, as in the code,\nwhere the Methods say 40 cm. Table S2 lists one session more than the dataset\nholds for 9 mice, in each the last one; the session of mouse 115 on 2022-08-21\nhas NaN for every timestamp; 21 ROIs in four sessions of mice 41 and 85 have\ndF/F from about -548000 to 157000, which changes no conclusion; mouse 121 is in\nthe dataset but not in the paper, and no file gives a mouse's outcome group;\nand the trials table's si_perf cannot be recomputed from the licks with the\nMethods' formula (Pearson r 0.44 to 0.72). All 13 findings of the earlier\nattempt are still present. In the paper, mouse 108's grouping fits no group of\nthe Methods' rule, and the code's place cell classifier smooths with a boxcar\nof six bins in place of a Gaussian of 5 cm and compares summed transient dF/F\nin criterion 3. Five questions are put to the paper's authors: which\ncomparisons form the Tukey family, which Bonferroni family the decoder tests\nuse and which Recovery mouse was excluded from Figure 3D to F, whether Figure\n5 uses the Methods' or the code's place cells, how close to a reward zone is\ndefined, and which running velocity Figure S2D shows.\n\nThe author's points on the protocol: it has no rule for claims that can be\ntested only in part, and the criterion's partial clause was used for fig1g\nwhile figs8 was first blocked; for outcomes no criterion clause covers\n(figs5b, fig3d) the protocol's general definition of partially reproduced was\nused; the rule on stated chance levels covers selections only, and the\ndecoder's differing chance was reported without blocking; and seed\nsensitivity was checked on six sessions under five seeds, as a full rerun\nwould take about two hours.\n"
}
```

```
File created successfully at: docs/pilot-notes/heiser-2025-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat > summaries/heiser-2025-02.md <<'EOF'
The paper's behavioural findings held up in this data: mice lose task performance after microstrokes and split into four that do not recover and five that do, though one sham mouse fits no group under the paper's rule. Its central findings on place cell stability, place cell turnover and network structure could not be tested, as they need cells matched across sessions, which the dataset does not hold. The loss of position decoding after stroke and its return in recovered mice held in part, and only under one reading of the post-hoc test. The smaller share of place cells among synchronous pairs in non-recovering mice did not reproduce with the Methods' place cells, but did with those of the paper's code. Histology and sensorimotor data are not deposited, so those claims could not be tested.
EOF
wc -w summaries/heiser-2025-02.md; grep -c '—' docs/pilot-notes/heiser-2025-02.md summaries/heiser-2025-02.md; grep -ci rather docs/pilot-notes/heiser-2025-02.md summaries/heiser-2025-02.md; git status --short
```

```
135 summaries/heiser-2025-02.md
docs/pilot-notes/heiser-2025-02.md:0
summaries/heiser-2025-02.md:0
docs/pilot-notes/heiser-2025-02.md:0
summaries/heiser-2025-02.md:0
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
?? docs/pilot-notes/heiser-2025-02.md
?? scripts
?? summaries/heiser-2025-02.md
```

**Agent calls Bash**

```bash
cat > summaries/heiser-2025-02.md <<'EOF'
The paper's behavioural findings held up: mice lose task performance after microstrokes and split into four that do not recover and five that do, though one sham mouse fits no group under the paper's rule. Its central findings on place cell stability, turnover and network structure could not be tested, as they need cells matched across sessions, which the dataset lacks. The loss of position decoding after stroke and its return in recovered mice held in part, under one reading of the post-hoc test. Fewer synchronous place cell pairs in non-recovering mice did not reproduce with the Methods' place cells, but did with the code's. Histology and sensorimotor data are not deposited, so those claims could not be tested.
EOF
wc -w summaries/heiser-2025-02.md
```

```
119 summaries/heiser-2025-02.md
```

**Agent**

# heiser-2025, Heiser et al. 2025, second attempt

Seven claims reproduced, nine partially, one not reproduced and 28 blocked,
all 28 for missing data. Five outcomes rest on an assumption, the claims
header's reading (b) of the Tukey family (groups within each phase, and for
phases within a group Tukey-Kramer on the RM ANOVA's within-subject error):
`figs2-no-licking-speed-change`, `fig3de-decoder-early-loss`,
`fig3de-decoder-recovery-late`, `figs5b-noncoding-synchronous-pairs` and
`fig5e-spatial-synchrony-decline`. The first verification round agreed with 43
of the 45 outcomes; it gave `fig5d-synchronous-place-cell-pairs` as partially
reproduced (weak) where the record had not reproduced, which the author kept
and the verifier accepted in round 2, and held that `figs8-no-sex-difference`
was partly testable where the record had blocked it, which the author took.
The second round agreed with all 45, and nothing was proposed after it, so
there was no third round. The attempt was made blind to the first
(heiser-2025-01), an author run marked as failed whose record has no
verification rounds. It pins version 0.240829.1458, the version the paper
cites and the only published one. The paper, Heiser, Kiessler, Roggenbach,
Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl, "Brain-wide microstrokes
affect the stability of memory circuits in the hippocampus" (Nature
Communications), images CA1 in mice running a 4 m virtual corridor with four
reward zones before and after microsphere injection or sham surgery, and
reports that microstrokes impair task performance, with four mice that do not
recover and five that do, that they reduce stable place cells and cause place
cell turnover, that the loss of within-session and cross-session decoding and
of stable network structure tracks the outcome, and that highly synchronous
place cells of recovered mice gather close to reward zones. The claims were
written from the version of record and its supplement, with details the
Methods leave open taken from the paper's code (Wahl-lab/Heiser_BrainwideMicrostrokes
at commit 2bc9f98), which is the attempt's only outside input. The behaviour
claims reproduce: 88.8% of licks fall in the reward zones, the group by time
interaction is F(22, 183) = 6.16 (paper F(22, 180) = 5.38), and running speed
and licks do not differ between groups after surgery. The outcome groups match
Table S2 except mouse 108, injected and Sham in Table S2, which has a late-only
deficit (77.5% early, 69.7% late) that the Methods' rule assigns to no group.
Place cell ratio and within-session stability correlate with performance early
after stroke (r = 0.71 and 0.82), but the firing rate part was not tested, as
the dataset holds no CASCADE output and CASCADE was not run. The decoder is
above chance in five of six healthy tests (Recovery accuracy p = 0.089 after
Bonferroni), and the early loss and the Recovery rise hold under reading (b)
with values partly outside tolerance. `fig5d-synchronous-place-cell-pairs` is
not reproduced with the Methods' place cells (p = 0.29 and 0.15) and is
reproduced in full with the code's place cell parameters, a variant;
`fig5g-sham-reward-zones` reproduces under reading (c) of "close" and
`fig5g-recovery-close-fields` holds in part only under reading (a), so no
single reading supports both. The 28 blocked claims are 18 on cells matched
across sessions (stable place cells, transitions, the cross-session decoder,
population vector correlations, network similarity), eight on histology and
two on sensorimotor tests; `figs8-no-sex-difference` was tested on VR
performance alone (sex effect p = 0.57). The reconciliation traced the two
outcomes that differ from the earlier attempt: `fig3a-outcome-groups`, reproduced there,
to an error in the earlier rule, which called mouse 108 Sham without testing the
late phase (high confidence), and `figs8-no-sex-difference`, blocked there, to
labelling (medium confidence). Round 1 found that two sessions had been
dropped on network errors and reported as missing from the dataset, that the
widened Methods zones gave a sensitivity chance of 53.0% against the paper's
43.75%, that reading (b) used paired t-tests in place of Tukey-Kramer, that
artefact ROIs and the held-out trial entered the decoder, and that figs8 was
partly testable; in reply failed sessions are retried, sensitivity uses the
code's 35 of 80 reward-zone bins (chance 44.4%), Tukey-Kramer on the RM error
moved `fig5e-spatial-synchrony-decline` from partially reproduced to
reproduced, runs without the artefact ROIs and with cells ranked on training
trials changed no outcome, and a question on the claims header's zones went
to a reader in `questions/heiser-2025.yaml`. Round 2 found sentences the
outputs did not support, among them a p bound of 0.27 for 0.265 and that the
artefact ROIs left p-values unchanged, which were corrected, and noted that
the RM-error test has no GG correction and gives p-values far smaller than the
paired tests' and the paper's (0.0013 against 0.071 and 0.026 for fig5e). The
notebook ran in 36 minutes at first, 29 of them streaming all 295 sessions
with 4 processes, 40 minutes after round 1 and about 45 after round 2. A first
full processing run of about 28 minutes was lost to an empty-bin indexing bug,
and the author finished three minutes past the cutoff. The reconciliation
found the earlier entry missing from `earlier-entry/` and recovered it from a
separate clone.

The files hold no matches of cells across sessions, no CASCADE spike
probabilities, no raw or red-channel imaging (the TwoPhotonSeries is an empty
external link, and the only reference images are the GCaMP mean and local
correlation images), no histology and no sensorimotor tests, though the paper
says raw and processed data are on DANDI; the analysis/ group is empty in all
295 files, and 28 of the 45 claims cannot be tested and two more only in part
(major). In 18 sessions (mouse 63 days 1 to 12, mouse 89 days -13 to -6 except
-11, mouse 95 days -13 to -6) the position runs from 0 to 1.70 m in place of 0
to 4 m, with nothing in the files saying so, and the attempt rescales them by
4/1.7 (major). The reward zones in the files are 33.3 cm wide, as in the code,
where the Methods say 40 cm. Table S2 lists one session more than the dataset
holds for 9 mice, in each the last one; the session of mouse 115 on 2022-08-21
has NaN for every timestamp; 21 ROIs in four sessions of mice 41 and 85 have
dF/F from about -548000 to 157000, which changes no conclusion; mouse 121 is in
the dataset but not in the paper, and no file gives a mouse's outcome group;
and the trials table's si_perf cannot be recomputed from the licks with the
Methods' formula (Pearson r 0.44 to 0.72). All 13 findings of the earlier
attempt are still present. In the paper, mouse 108's grouping fits no group of
the Methods' rule, and the code's place cell classifier smooths with a boxcar
of six bins in place of a Gaussian of 5 cm and compares summed transient dF/F
in criterion 3. Five questions are put to the paper's authors: which
comparisons form the Tukey family, which Bonferroni family the decoder tests
use and which Recovery mouse was excluded from Figure 3D to F, whether Figure
5 uses the Methods' or the code's place cells, how close to a reward zone is
defined, and which running velocity Figure S2D shows.

The author's points on the protocol: it has no rule for claims that can be
tested only in part, and the criterion's partial clause was used for fig1g
while figs8 was first blocked; for outcomes no criterion clause covers
(figs5b, fig3d) the protocol's general definition of partially reproduced was
used; the rule on stated chance levels covers selections only, and the
decoder's differing chance was reported without blocking; and seed
sensitivity was checked on six sessions under five seeds, as a full rerun
would take about two hours.

---

The paper's behavioural findings held up: mice lose task performance after microstrokes and split into four that do not recover and five that do, though one sham mouse fits no group under the paper's rule. Its central findings on place cell stability, turnover and network structure could not be tested, as they need cells matched across sessions, which the dataset lacks. The loss of position decoding after stroke and its return in recovered mice held in part, under one reading of the post-hoc test. Fewer synchronous place cell pairs in non-recovering mice did not reproduce with the Methods' place cells, but did with the code's. Histology and sensorimotor data are not deposited, so those claims could not be tested.

## End of run

16 turns, 2 minutes, $1.27 at API prices, result: success.
