# howard-2022 · recorder · run 51726209523

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo ======; python tools/readme_row.py howard-2022; ls -la transcripts/howard-2022 summaries attempts/howard* ; wc attempts/howard-2022-01.yaml claims/howard-2022.yaml transcripts/howard-2022/*.md; grep -n -A25 -E '00029[23]' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/howard-2022.yaml
```

**Agent calls Bash**

```bash
cat transcripts/howard-2022/author-report.md
```

```
<persisted-output>
Output too large (77.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14d5c167-a794-48cb-af06-bfebe7af7168/tool-results/bera6yikp.txt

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

```
The Howard 2022 attempt is finished and handed over for verification: 23 claims reproduced, 3 partially reproduced, 3 not reproduced and none blocked. The entry check gives 0 errors, the clean run passes, and nothing is committed.

## 1. Outcomes

Both datasets are pinned at 0.220708.1652.

| Claim | Outcome | Main numbers |
|---|---|---|
| metadata-table-link (added by me) | reproduced | 132 of 132 files match one row of the paper's table |
| human-cells-subjects | partially reproduced, assumed | 118 files are 114 cells; 35 patient ids (17 M, 18 F) are 30 people |
| mouse-cells-subjects | partially reproduced | 11 cells match; the 5 mice cannot be identified |
| total-recordings | reproduced | 132 |
| table1-human-condition-counts | reproduced | all 12 counts |
| fig1-region-sex-counts | reproduced | 103, 60, 43, 8, 7 |
| human-age-distribution | reproduced | 40.2 ± 12.0 years, 21 to 59 |
| morphologies-neuromorpho | reproduced | 7 of 7 by one of the code's two lists, 6 of 7 by the other |
| qc-baseline-drift | partially reproduced | 2 of 132 recordings exceed 10 mV |
| stimulus-durations | not reproduced | 82.6% within range (90% needed); 23 files have 1.2 s steps |
| fig2-example-traces | not reproduced | holds in 1 of 3 cells; both human cells first spike at 150 pA, not 100 |
| fig3a, blockers and input resistance | reproduced | 208 against 80.9 MOhm, p = 9.3e-05 |
[... 55 more lines not kept]
```

```
<persisted-output>
Output too large (42.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14d5c167-a794-48cb-af06-bfebe7af7168/tool-results/b1klowx8k.txt

Preview (first 2KB):
# Claims for Howard et al. (2022), "An in vitro whole-cell electrophysiology dataset of human
# cortical neurons", GigaScience, doi:10.1093/gigascience/giac108, tested on DANDI:000292 (mouse
# cells) and DANDI:000293 (human cells).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, full text from PubMed Central (PMC9664072, JATS XML
# flattened), paper/10.1093-gigascience-giac108.txt: main text, Methods, Table 1, legends. No PDF
# was supplied. The images of Figures 1 to 6 were read on PubMed Central, because the counts of
# Figure 1 and the correlations of Figure 6 are printed only there. The supplementary material the
# article lists is the submission history, the reviewers' reports and the responses to them; it was
# not read, and no result in the text points to it.
#
# Code read. github.com/derekhoward/nwb_conversion (reference 37), commit
# 4d96fd5fc31438c5110c0521b53012f1e7d6c6e6. It holds the ABF to NWB conversion notebooks (02 to
# 05), metadata cleaning (01), quality control (06), IPFX feature extraction (07), the feature and
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls -t /home/runner/.claude/projects/*/*/tool-results/bera6yikp.txt); wc $f; head -c 28000 $f | tail -c +2000
```

```
1184 11931 79054 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14d5c167-a794-48cb-af06-bfebe7af7168/tool-results/bera6yikp.txt
of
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
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls -t /home/runner/.claude/projects/*/*/tool-results/bera6yikp.txt); tail -c 24000 $f
```

```
-  1 runner runner   735 Dec 25 04:41 lemessurier-2019-01.md
-rw-r--r--  1 runner runner   725 Dec 25 04:41 lensj-2024-01.md
-rw-r--r--  1 runner runner   743 Dec 25 04:41 lesica-2007-01.md
-rw-r--r--  1 runner runner   738 Dec 25 04:41 li-2015-01.md
-rw-r--r--  1 runner runner   831 Dec 25 04:41 li-2015-02.md
-rw-r--r--  1 runner runner   647 Dec 25 04:41 li-2016-01.md
-rw-r--r--  1 runner runner   754 Dec 25 04:41 li-2016-02.md
-rw-r--r--  1 runner runner   745 Dec 25 04:41 li-2021-01.md
-rw-r--r--  1 runner runner   692 Dec 25 04:41 li-2022-01.md
-rw-r--r--  1 runner runner   752 Dec 25 04:41 liao-2023-02.md
-rw-r--r--  1 runner runner   728 Dec 25 04:41 ling-2023-01.md
-rw-r--r--  1 runner runner   791 Dec 25 04:41 liu-2024-01.md
-rw-r--r--  1 runner runner   705 Dec 25 04:41 liu-2025-02.md
-rw-r--r--  1 runner runner   630 Dec 25 04:41 liu-2026-01.md
-rw-r--r--  1 runner runner   648 Dec 25 04:41 liu-2026-02.md
-rw-r--r--  1 runner runner   688 Dec 25 04:41 liu-2026-03.md
-rw-r--r--  1 runner runner   723 Dec 25 04:41 liu-2026-04.md
-rw-r--r--  1 runner runner   715 Dec 25 04:41 locatelli-2021-01.md
-rw-r--r--  1 runner runner   701 Dec 25 04:41 lohani-2022-01.md
-rw-r--r--  1 runner runner   709 Dec 25 04:41 lohuis-2022-01.md
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/howard-2022.yaml | tail -c +1900
```

```
and 12 mouse recordings before the quality control
# exclusion. Neither set an expected value; every expected value is the paper's.
#
# The datasets. The paper cites version 0.220708.1652 of both dandisets (references 35 and 36).
#
# Data the paper used, as it reports them.
# - Human: 118 neurons from 35 people (17 male, 18 female, 21 to 59 years), from resected temporal,
#   frontal or parietal cortex; layers L2&3 (L23), deep layer 3 (L3c) and L5.
# - Mouse: 11 L5 neurons from 5 mice, C57Bl/6J, postnatal day 21, somatosensory cortex.
# - Conditions: recording solution (standard aCSF, or aCSF with synaptic blockers) and slice cutting
#   solution (sucrose or NMDG). All mouse cells were recorded with blockers.
# - Recordings: current clamp, long-square current steps of 600 to 1,000 ms, digitized at 20 kHz,
#   one series of steps per recording.
# - Metadata: subject age, sex, years of seizure, diagnosis, resection location, cell layer,
#   solutions, epileptogenic label, putative interneuron label, maximum drift of the baseline. The
#   paper keeps them in the repository's metadata.csv (reference 37), keyed by dandi_id. Where the
#   NWB files lack one of these labels, that table is the paper's own source for it.
#
# Shared method, called "the shared method" in the criteria.
# - Features come from IPFX (Methods, Electrophysiology feature extraction). Notebook 07 runs
[... 506 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 claims/howard-2022.yaml
```

```
id: fig4b-cutting-solution-sag
  statement: Among human neurons recorded with synaptic blockers, layers pooled, sag ratio does not differ
    significantly between slices prepared in the NMDG and the sucrose solutions.
  source: Results, paragraph 5; Figure 4B
  quote: we compare the sag ratio across the same conditions and observe no significant difference across
    the brain slice preparations, t (13) = 0.317, p = 0.756
  statistics:
  - test: 2-sample t-test
    statistic: t(13) = 0.317
    p: 0.756
    n: 12 neurons from NMDG and 25 from sucrose slices (counts from the input resistance comparison)
  datasets:
  - "000293"
  data: with_inputs
  depends_on:
  - metadata-table-link
  - table1-human-condition-counts
  criterion: A claim of absence, judged on the paper's test, Welch's t-test (plots.R test_4b) on the sag
    ratio (shared method), on the cells of fig4a-nmdg-raises-input-resistance. Reproduced when p is
    0.05 or more; not reproduced when it is below. The two means and their difference are given either
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/howard-2022-01.yaml; ls -la transcripts/howard-2022; wc -c attempts/howard-2022-01.yaml transcripts/howard-2022/*.md; cat docs/pilot-notes/knierim-2000-02.md | head -5
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14d5c167-a794-48cb-af06-bfebe7af7168/tool-results/b6bqqgw22.txt

Preview (first 2KB):
schema_version: 3
id: howard-2022-01
datasets:
  - archive: dandi
    id: "000292"
    version: 0.220708.1652
    doi: 10.48324/dandi.000292/0.220708.1652
    relation: primary
  - archive: dandi
    id: "000293"
    version: 0.220708.1652
    doi: 10.48324/dandi.000293/0.220708.1652
    relation: primary
paper: doi:10.1093/gigascience/giac108
date: 2026-12-25
entry: howard-2022
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 attempts/howard-2022-01.yaml | tail -c +2600
```

```
the table. The drift agreement (94.7%) passes the 90% of
      the criterion and would miss 95%.
  - claim: human-cells-subjects
    outcome: partially_reproduced
    notebook: reproduce_howard_2022.ipynb
    output: claim:human-cells-subjects
    notes: Without the three deposited recordings that fail the paper's quality control there are 118
      files and 35 patient ids (17 M, 18 F), the paper's numbers. As deposited there are 121 files and 36
      patient ids (18 M, 18 F). The typed cell numbers show four cells recorded twice, so the 118 files
      are at most 114 distinct cells, within 10% of 118. Sixteen files have no typed number, in the
      comment or the rig sheet, so more repeats could be hidden; it would take eight more to leave the
      10%. The outcome counts subjects by patient id, the first part of subject_id. The other reading is
      people. The paper's code gives 15 of the 23 files under five dated ids the patient number of another
      id, the typed cell numbers never decrease in time across the two ids of each pair, and the lab's
      list of surgeries has one patient on each of the five recording days, which makes 30 people (31 with
      all files); then neither the cells nor the subjects match. The merge is an inference. Two of the
      pairs disagree on age, one of them also on sex, and a shared day alone proves nothing, as 1808 and
      1809 share one and were two surgeries. The full subject_id is different in every file, so the
      archive's own ids give 121 subjects. The archive's summary says 201, which the notebook does not
      explain.
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 51000 attempts/howard-2022-01.yaml | tail -c +27000
```

```
- Labels come from the paper's metadata table (metadata-table-link), as the files do not hold them.
      - The three deposited recordings that the paper's table marks QC_pass False are left out (Methods,
        Quality control of contributed neuron recordings, paragraph 1, "were not included in the final
        contributed dataset").
      - Stimulus onset and offset are recomputed from the deposited current with the rule of the paper's
        utils.get_stim_info, as the table of times the paper's notebook 07 reads is not in its repository.
        Onset at half the largest step is shown as a variant.
      - The claims file does not set the baseline interval of F2 and F3, and the paper fixes it only
        with the code's floors (notebook 07). They keep the interval of the recording's group; both
        intervals for all recordings are shown as variants, and no outcome changes.
  - claim: fig5d-sex-sag
    outcome: reproduced
    notebook: reproduce_howard_2022.ipynb
    output: claim:fig5d-sex-sag
    notes: 0.111 against 0.112, t(70.7) = -0.062, p = 0.951. The filter of plots.R removes no cell. With
      patient X2019.01.28 taken as female, p = 0.82.
    deviations:
      - Labels come from the paper's metadata table (metadata-table-link), as the files do not hold them.
      - The three deposited recordings that the paper's table marks QC_pass False are left out (Methods,
        Quality control of contributed neuron recordings, paragraph 1, "were not included in the final
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +51000 attempts/howard-2022-01.yaml
```

```
the difference falls
          from 127 to 72 to 78 MΩ but stays significant. This should be stated beside the result.
          (Problem 7) F2 and F3 change the floor but keep the baseline interval by group, and the
          notebook does not state the choice.'
        response: 'No change of outcome. The conclusion states the confounding and the smaller
          differences. The choice of interval is stated in the helper and as a deviation, and F2 and F3
          are also run with each interval for all recordings; no mean moves by more than 0.5 MOhm.'
      - claim: fig3c-blockers-no-effect-ap-width
        agrees: true
        outcome: reproduced
        reason: 'Cell 44: t(28.1) = 1.14, p = 0.265.'
        response: 'No change. The new sampling-rate check also bears on the widths of the cells with
          long steps, and supports their stored rates.'
      - claim: fig3e-blockers-no-effect-rate
        agrees: true
        outcome: reproduced
        reason: 'Cell 46: t(40.4) = 0.259, p = 0.797.'
        response: 'No change.'
      - claim: fig3b-species-input-resistance
        agrees: true
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/howard-2022; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md verifier-1-report.md
```

```
I've written `claims/howard-2022.yaml` with 28 claims. Every quote passes the checker, and the file fits the schema. The checker still exits non-zero: it flags three p-values (0.97, 0.86 and 0.35) because they are printed only inside the Figure 6 panels. I confirmed them by reading the figure.

**Text read**
- **Paper:** the version of record (PMC9664072), with main text, Methods, Table 1 and legends. No PDF was supplied, so I read the images of Figures 1 to 6 on PubMed Central.
- **Supplement:** it is only the submission history, reviewer reports and responses. I did not read it, and no result rests on it.
- **Code:** `derekhoward/nwb_conversion` at commit `4d96fd5`, plus the feature definitions in IPFX 1.0.3, the version it pins.
- **Data:** I opened no dandiset file and not the paper's per-cell metadata table. I did see the archive's file counts and the count summaries printed in one notebook. The file's opening comment says so, and neither set an expected value.

**Claims**

| | Count |
|---|---|
| Claims | 28 |
| With a quote | 22 |
| With an `inferred` note (Table 1, Figure 1, Figure 6) | 6 |
| With statistics | 16 |
| With expected values | 10 |
| With a criterion | 28 |

All 28 name their datasets. One, the NeuroMorpho reconstructions, is `data: elsewhere`.
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/howard-2022/verifier-2-report.md; python tools/readme_row.py howard-2022; for f in $(ls summaries | tail -n 4); do echo; echo "== $f"; cat summaries/$f; done; git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; tail -n 90 docs/pilot-notes/allen-2026-01.md | tail -n 14
```

```
cat: transcripts/howard-2022/verifier-2-report.md: No such file or directory
python: can't open file 'transcripts/howard-2022/tools/readme_row.py': [Errno 2] No such file or directory
ls: cannot access 'summaries': No such file or directory
tail: cannot open 'docs/pilot-notes/allen-2026-01.md' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/howard-2022/verifier-2-report.md; python tools/readme_row.py howard-2022; for f in $(ls summaries | tail -n 4); do echo; echo "== $f"; cat summaries/$f; done; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; wc -w $f; done; tail -n 14 docs/pilot-notes/allen-2026-01.md
```

**Agent calls Bash**

```bash
cd  && f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 5p); cat $f; git status --short
```

```
# Verifier report, round 2: howard-2022-01

I read the notebook, helper, claims file, record and README. I also recomputed the group tests of Figures 3 and 4A/4B from the per-recording table in cell 110, and they match the printed results. I did not re-run the notebook or open the paper's repository. Cell numbers are 0-based indices in the round-2 notebook.

## 1. Outcomes and assumptions

The claims file and the record both hold 29 claims: 23 reproduced, 3 partially reproduced and 3 not reproduced. **I agree with all 29 outcomes.**

| Claims | Basis |
|---|---|
| metadata-table-link | Cell 11: 132/132 matched, age and sex 121/121, solution 132/132, drift 125/132 |
| human-cells-subjects (partial) | Cell 25: 118 files, 114 cells, 35 ids (17 M, 18 F), 30 people |
| **mouse-cells-subjects (partial)** | **I change my round-1 view and now agree.** Cells 11 and 17 show the table's subject is blank for all 11 mice. Five mice therefore rests only on five recording days. |
| total-recordings, table1, fig1, age | Cells 31, 34, 37, 40 |
| morphologies | Cell 43: reading b gives 7 of 7 |
| qc-baseline-drift (partial) | Cell 46: 2 of 132 |
| stimulus-durations (not reproduced) | Cell 49: 109 of 132, 82.6% |
| fig2 (not reproduced) | Cell 52: 1 of 3 |
| fig4c | Cell 55: steps 8.3 to 9.1% apart, 71.3 against 41.3 mV |
| fig3a, 3c, 3e, 3b, 3f, 3d | Cells 58, 61, 64, 67, 70, 73 |
[... 120 more lines not kept]
```

```
# alonso-2020, Alonso et al. 2020

Eight claims reproduced on the dataset, five partially, five not reproduced and
four blocked, three for missing data and one, `fig8-up-down-ramps`, as too large
to run; the link claim `deposit-models`, that the deposit holds the paper's
models under the names the Methods give and that they give the control rhythm
they were fitted to, is counted apart and was not reproduced (3 of 38 models
within tolerance at 10 °C, against the criterion's 18). Eight outcomes rest on
an assumption, most on the -20 mV spike threshold and the test of firing order,
which the paper does not give, and `fig2-lp-spike-amplitude-threshold` on a rule
for where the spike region of the voltage distribution begins. The first
verification round agreed with 22 of the 23 outcomes and gave
`fig8-up-down-ramps` as not reproduced (provisional) where the record had
blocked; the author kept blocked, and the second round withdrew the objection on
the printed time estimate. The second round agreed with 21 outcomes and held
that `fig6s1-crash-mechanisms` should be blocked for missing data where the
record had not reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed. It pins version 94811, the only published
version. The paper, Alonso and Marder, "Temperature compensation in a small
rhythmic circuit" (eLife 9:e55470), simulates a three-cell model of the
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'EOF'
import textwrap
p1 = """Two claims reproduced on the dataset, one partially and one not reproduced; the 23 claims that also use the paper's own metadata table on GitHub (`with_inputs`) are counted apart, with 19 reproduced, two partially and two not reproduced. Two more are outside these counts, both reproduced: the link claim `metadata-table-link`, which the author added after joining the files to the table, and `morphologies-neuromorpho`, on NeuroMorpho.org (`data: elsewhere`). No claim is blocked. Three outcomes, `human-cells-subjects`, `table1-human-condition-counts` and `fig1-region-sex-counts`, rest on the assumption that people are counted by the patient id inside `subject_id`, as the paper's code does. The first verification round agreed with 28 of the 29 outcomes and gave `mouse-cells-subjects` as reproduced where the record had partially reproduced; the author kept it, and the second round agreed with all 29. Nothing was proposed after it, so there was no third round. It pins version 0.220708.1652 of both dandisets. The paper, Howard et al., "An in vitro whole-cell electrophysiology dataset of human cortical neurons" (GigaScience, giac108), describes patch-clamp recordings of 118 neurons from 35 people and 11 neurons from 5 mice, and compares input resistance, sag, spike width and firing rate between recording solutions, species, slice cutting solutions, cortical lobes and sexes, and against age and seizure duration. All its claims could be tested, but most need labels that are only in the paper's table. The claims were written from the version of record and the images of its figures, and the features were computed with IPFX 1.0.3, the version the paper's code pins. All 16 statistical comparisons of Figures 3 to 6 reproduce, most with nearly the paper's t and p. Human L5 input resistance is 208 MOhm with synaptic blockers against 80.9 without (p = 9.31e-05), but every blocker cell has a current floor of -100 pA and every aCSF cell one of -500 pA in the paper's code, and with one floor for all the difference falls to 208 against 130 or 153 against 81 MOhm. Human spikes are wider than mouse spikes (2.25 against 1.55 ms, p = 0.0355; p = 0.33 with one mean per subject). Input resistance is higher in NMDG than in sucrose slices (266 against 179.5 MOhm, p = 0.0235), where the cutting solution is confounded with layer and recording period, and one mean per subject gives p = 0.068. The absence of a sex difference in input resistance (p = 0.189) depends on the floor, as -100 pA for every cell gives p = 0.044. `human-cells-subjects` is partial because the 118 files are at most 114 distinct cells, `mouse-cells-subjects` because the five mice cannot be identified, and `qc-baseline-drift` because 2 of 132 recordings exceed 10 mV. `stimulus-durations` is not reproduced, as 23 recordings have steps of 1.2 s and 82.6% are in range against the 90% a partial outcome needs; `fig2-example-traces` holds in one of three cells, as both human cells first spike at 150 pA and not at 100; and for `epileptogenic-tissue-by-lobe` none of the 15 frontal and parietal cells carries the label in the paper's table, where it may be missing and not negative. Round 1 found that the sampling-rate check could not see a rate stored at half its true value, which would make `stimulus-durations` reproduced, that merging patient ids is an inference, and that the confounds of Figures 3A and 4A were not stated; in reply the check was replaced by one on the mains harmonics, which favours the stored rate in all 23 files, weakly in some, and the caveats were added. Round 2 found that the Table 1 and Figure 1 outcomes rested on the same unmarked assumption, sentences the outputs did not support, and contradictory labels on one cell deposited twice; following up the last led to the finding on 11 solution labels below, which was added after the round and which no verifier has reviewed. The notebook took about 90 s at first and the final full run 93 s. The first full run stopped at the entry check, on an `inferred` field the schema rejects on a link claim, and the attempt record was at first invalid YAML; both were fixed."""
p2 = """Five patients are deposited in 000293 under two patient ids each (critical), so the 36 ids are 31 people; this is an inference from the patient numbers in the paper's code, the shared recording days, the order of the typed cell numbers and the lab's list of surgeries. The demographics of a pair can disagree: 1902 is a woman of 29 and X2019.01.28 a man of 39. Four cells are deposited twice, each time under two patient ids, from recordings 2 to 5 minutes apart, with only the typed comment to show it, and the layer or solution labels conflict within two of the pairs (critical). Four mouse recordings of 2018 have a voltage scale twice too large, with spikes peaking at +113 to +163 mV (major). The paper's finding of no species difference in input resistance (p = 0.210) depends on them: without them the human cells are higher, 208 against 119 MOhm (p = 0.004), and with their scale corrected the means are 208 and 210 MOhm (p = 0.96). For 11 human recordings of 2019 deposited as aCSF, the paper's own sheet of solutions says synaptic blockers, and nothing in the files settles which is right (major); with the sheet's labels no test changes side of 0.05, but one mean in each of Figures 3A and 4A leaves its tolerance and Table 1 would have 70 and 48 cells and not 81 and 37. The voltage and current scales of the 20 recordings of 2018, among them all 13 human NMDG recordings, were inferred by the authors, which the files do not say (major); the human ones show no sign of a wrong voltage scale, and the current scale cannot be checked. Every file has its own `subject_id`, so the human patient can be read only from its first part and the 11 mouse cells cannot be assigned to the 5 mice (both major). Layer, resection location, cutting solution, seizure duration and the interneuron and epileptogenic labels are not in the files as fields, and neither dandiset links to the GitHub table that holds them or to the paper (major). Three human recordings that fail the paper's quality control are deposited unmarked, 37 files have wrong units or conversions and store the current as a voltage clamp series, and 94 of 132 files are sampled at 9.8 to 16.7 kHz where the Methods state 20 kHz (all minor). In the paper, the legend of Figure 6 names L5 neurons while the printed R and p match all 81 aCSF cells; for the 40 L5 cells alone, sag correlates with age (R = 0.33, p = 0.037) and seizure duration (R = 0.31, p = 0.048). Six questions are put to the paper's authors: whether the two current floors were intended, which cells are in Figure 6, whether the epileptogenic labels are missing for the frontal and parietal cells, which ids and demographics are right for the five patients and which mouse each file comes from, what the gain of the four mouse recordings was, and which solution was used for the 11 recordings. No question went to a reader."""
p3 = """The author's points on the protocol: it does not say whether a count claim means the files deposited or the cells the paper kept, and the paper's 118 were used with both shown; it is unclear whether labels from the paper's own table call for `with_labels` or `with_inputs`, and `with_inputs` was used on 23 claims; the author writes the link claim's criterion after seeing the join, so it is not blind; the schema rejects `inferred` on a link claim, which is not documented; it does not cover a default Python that cannot run the paper's IPFX 1.0.3, and Python 3.8 was used with a few extra version limits; and the hand-over removes whole cells that start with "**Result:", which the writing instructions do not say, so each result was given its own cell."""
w=lambda s: textwrap.fill(s,79,break_long_words=False,break_on_hyphens=False)
open("docs/pilot-notes/howard-2022-01.md","w").write("# howard-2022, Howard et al. 2022\n\n"+"\n\n".join(map(w,(p1,p2,p3)))+"\n")
s="""Most of the paper's main findings held up in this data. Synaptic blockers and NMDG slicing went with higher input resistance in human neurons, human spikes were wider than mouse spikes, and lobe, sex, age and seizure duration showed no significant effect. Human and mouse input resistance did not differ, as reported, but human values are higher if the mouse recordings with a wrong voltage scale are left out. The count of 118 human neurons held only in part, as some cells were deposited twice, leaving at most 114. The example traces did not reproduce, because both human cells needed more current to spike than the figure shows, and the paper's table does not label the frontal and parietal tissue as epileptogenic, possibly because labels are missing."""
open("summaries/howard-2022-01.md","w").write(s+"\n")
print(len(s.split()))
EOF
python $TMPDIR/n.py; grep -niE 'rather|—|\*\*' docs/pilot-notes/howard-2022-01.md summaries/howard-2022-01.md; wc -w docs/pilot-notes/howard-2022-01.md; git status --short docs summaries; grep -c '' summaries/zhu-2022-01.md; grep -A3 -n 'inferred' transcripts/howard-2022/author-report.md | head; grep -nE '^\s+test: |- test:' claims/howard-2022.yaml | wc -l
```

```
127
docs/pilot-notes/howard-2022-01.md:104:hand-over removes whole cells that start with "**Result:", which the writing
1349 docs/pilot-notes/howard-2022-01.md
?? docs/pilot-notes/howard-2022-01.md
?? summaries/howard-2022-01.md
1
65:4. The schema rejects `inferred` on a link claim, which is not documented. I removed the field.
66-5. The default Python cannot run the paper's IPFX 1.0.3, and the protocol does not cover this. I used Python 3.8 with a few extra version limits.
67-6. The hand-over removes whole cells that start with "**Result:". This is not in the writing instructions, so I gave each result its own cell.
68-
16
```

**Agent**

The notes are drafted. The summary is 127 words, over the limit, so I'm trimming it and removing a stray bold marker from the notes.

**Agent calls Bash**

```bash
python - <<'EOF'
import os,re
p=os.environ["TMPDIR"]+"/n.py"
t=open(p).read()
t=t.replace('removes whole cells that start with "**Result:", which','removes whole cells that start with a bold "Result:", which')
i=t.index('s="""'); j=t.index('"""',i+5)
s="""Most of the paper's main findings held up in this data. Synaptic blockers and NMDG slicing went with higher input resistance in human neurons, human spikes were wider than mouse spikes, and lobe, sex, age and seizure duration showed no significant effect. Human and mouse input resistance did not differ, as reported, but human values are higher if the mouse recordings with a wrong voltage scale are left out. The count of 118 human neurons held only in part, as some cells were deposited twice, leaving at most 114. The example traces did not reproduce, as both human cells needed more current to spike than the figure shows, probably because it draws only the mouse recording's current."""
t=t[:i]+'s="""'+s+t[j:]
open(p,"w").write(t)
EOF
python $TMPDIR/n.py; grep -niE 'rather|—|\*\*' docs/pilot-notes/howard-2022-01.md summaries/howard-2022-01.md; cat docs/pilot-notes/howard-2022-01.md; echo; cat summaries/howard-2022-01.md; git status --short docs summaries attempts claims entries
```

```
117
# howard-2022, Howard et al. 2022

Two claims reproduced on the dataset, one partially and one not reproduced; the
23 claims that also use the paper's own metadata table on GitHub
(`with_inputs`) are counted apart, with 19 reproduced, two partially and two
not reproduced. Two more are outside these counts, both reproduced: the link
claim `metadata-table-link`, which the author added after joining the files to
the table, and `morphologies-neuromorpho`, on NeuroMorpho.org (`data:
elsewhere`). No claim is blocked. Three outcomes, `human-cells-subjects`,
`table1-human-condition-counts` and `fig1-region-sex-counts`, rest on the
assumption that people are counted by the patient id inside `subject_id`, as
the paper's code does. The first verification round agreed with 28 of the 29
outcomes and gave `mouse-cells-subjects` as reproduced where the record had
partially reproduced; the author kept it, and the second round agreed with all
29. Nothing was proposed after it, so there was no third round. It pins version
0.220708.1652 of both dandisets. The paper, Howard et al., "An in vitro
whole-cell electrophysiology dataset of human cortical neurons" (GigaScience,
giac108), describes patch-clamp recordings of 118 neurons from 35 people and 11
neurons from 5 mice, and compares input resistance, sag, spike width and firing
[... 90 more lines not kept]
```

**Agent**

I wrote both files, changed nothing else, and did not commit anything. `catalystneuro` is empty for both dandisets, so the notes leave out the conversion sentence.

**`docs/pilot-notes/howard-2022-01.md`**

# howard-2022, Howard et al. 2022

Two claims reproduced on the dataset, one partially and one not reproduced; the 23 claims that also use the paper's own metadata table on GitHub (`with_inputs`) are counted apart, with 19 reproduced, two partially and two not reproduced. Two more are outside these counts, both reproduced: the link claim `metadata-table-link`, which the author added after joining the files to the table, and `morphologies-neuromorpho`, on NeuroMorpho.org (`data: elsewhere`). No claim is blocked. Three outcomes, `human-cells-subjects`, `table1-human-condition-counts` and `fig1-region-sex-counts`, rest on the assumption that people are counted by the patient id inside `subject_id`, as the paper's code does. The first verification round agreed with 28 of the 29 outcomes and gave `mouse-cells-subjects` as reproduced where the record had partially reproduced; the author kept it, and the second round agreed with all 29. Nothing was proposed after it, so there was no third round. It pins version 0.220708.1652 of both dandisets. The paper, Howard et al., "An in vitro whole-cell electrophysiology dataset of human cortical neurons" (GigaScience, giac108), describes patch-clamp recordings of 118 neurons from 35 people and 11 neurons from 5 mice, and compares input resistance, sag, spike width and firing rate between recording solutions, species, slice cutting solutions, cortical lobes and sexes, and against age and seizure duration. All its claims could be tested, but most need labels that are only in the paper's table. The claims were written from the version of record and the images of its figures, and the features were computed with IPFX 1.0.3, the version the paper's code pins. All 16 statistical comparisons of Figures 3 to 6 reproduce, most with nearly the paper's t and p. Human L5 input resistance is 208 MOhm with synaptic blockers against 80.9 without (p = 9.31e-05), but every blocker cell has a current floor of -100 pA and every aCSF cell one of -500 pA in the paper's code, and with one floor for all the difference falls to 208 against 130 or 153 against 81 MOhm. Human spikes are wider than mouse spikes (2.25 against 1.55 ms, p = 0.0355; p = 0.33 with one mean per subject). Input resistance is higher in NMDG than in sucrose slices (266 against 179.5 MOhm, p = 0.0235), where the cutting solution is confounded with layer and recording period, and one mean per subject gives p = 0.068. The absence of a sex difference in input resistance (p = 0.189) depends on the floor, as -100 pA for every cell gives p = 0.044. `human-cells-subjects` is partial because the 118 files are at most 114 distinct cells, `mouse-cells-subjects` because the five mice cannot be identified, and `qc-baseline-drift` because 2 of 132 recordings exceed 10 mV. `stimulus-durations` is not reproduced, as 23 recordings have steps of 1.2 s and 82.6% are in range against the 90% a partial outcome needs; `fig2-example-traces` holds in one of three cells, as both human cells first spike at 150 pA and not at 100; and for `epileptogenic-tissue-by-lobe` none of the 15 frontal and parietal cells carries the label in the paper's table, where it may be missing and not negative. Round 1 found that the sampling-rate check could not see a rate stored at half its true value, which would make `stimulus-durations` reproduced, that merging patient ids is an inference, and that the confounds of Figures 3A and 4A were not stated; in reply the check was replaced by one on the mains harmonics, which favours the stored rate in all 23 files, weakly in some, and the caveats were added. Round 2 found that the Table 1 and Figure 1 outcomes rested on the same unmarked assumption, sentences the outputs did not support, and contradictory labels on one cell deposited twice; following up the last led to the finding on 11 solution labels below, which was added after the round and which no verifier has reviewed. The notebook took about 90 s at first and the final full run 93 s. The first full run stopped at the entry check, on an `inferred` field the schema rejects on a link claim, and the attempt record was at first invalid YAML; both were fixed.

Five patients are deposited in 000293 under two patient ids each (critical), so the 36 ids are 31 people; this is an inference from the patient numbers in the paper's code, the shared recording days, the order of the typed cell numbers and the lab's list of surgeries. The demographics of a pair can disagree: 1902 is a woman of 29 and X2019.01.28 a man of 39. Four cells are deposited twice, each time under two patient ids, from recordings 2 to 5 minutes apart, with only the typed comment to show it, and the layer or solution labels conflict within two of the pairs (critical). Four mouse recordings of 2018 have a voltage scale twice too large, with spikes peaking at +113 to +163 mV (major). The paper's finding of no species difference in input resistance (p = 0.210) depends on them: without them the human cells are higher, 208 against 119 MOhm (p = 0.004), and with their scale corrected the means are 208 and 210 MOhm (p = 0.96). For 11 human recordings of 2019 deposited as aCSF, the paper's own sheet of solutions says synaptic blockers, and nothing in the files settles which is right (major); with the sheet's labels no test changes side of 0.05, but one mean in each of Figures 3A and 4A leaves its tolerance and Table 1 would have 70 and 48 cells and not 81 and 37. The voltage and current scales of the 20 recordings of 2018, among them all 13 human NMDG recordings, were inferred by the authors, which the files do not say (major); the human ones show no sign of a wrong voltage scale, and the current scale cannot be checked. Every file has its own `subject_id`, so the human patient can be read only from its first part and the 11 mouse cells cannot be assigned to the 5 mice (both major). Layer, resection location, cutting solution, seizure duration and the interneuron and epileptogenic labels are not in the files as fields, and neither dandiset links to the GitHub table that holds them or to the paper (major). Three human recordings that fail the paper's quality control are deposited unmarked, 37 files have wrong units or conversions and store the current as a voltage clamp series, and 94 of 132 files are sampled at 9.8 to 16.7 kHz where the Methods state 20 kHz (all minor). In the paper, the legend of Figure 6 names L5 neurons while the printed R and p match all 81 aCSF cells; for the 40 L5 cells alone, sag correlates with age (R = 0.33, p = 0.037) and seizure duration (R = 0.31, p = 0.048). Six questions are put to the paper's authors: whether the two current floors were intended, which cells are in Figure 6, whether the epileptogenic labels are missing for the frontal and parietal cells, which ids and demographics are right for the five patients and which mouse each file comes from, what the gain of the four mouse recordings was, and which solution was used for the 11 recordings. No question went to a reader.

The author's points on the protocol: it does not say whether a count claim means the files deposited or the cells the paper kept, and the paper's 118 were used with both shown; it is unclear whether labels from the paper's own table call for `with_labels` or `with_inputs`, and `with_inputs` was used on 23 claims; the author writes the link claim's criterion after seeing the join, so it is not blind; the schema rejects `inferred` on a link claim, which is not documented; it does not cover a default Python that cannot run the paper's IPFX 1.0.3, and Python 3.8 was used with a few extra version limits; and the hand-over removes whole cells that start with a bold "Result:", which the writing instructions do not say, so each result was given its own cell.

**`summaries/howard-2022-01.md`**

Most of the paper's main findings held up in this data. Synaptic blockers and NMDG slicing went with higher input resistance in human neurons, human spikes were wider than mouse spikes, and lobe, sex, age and seizure duration showed no significant effect. Human and mouse input resistance did not differ, as reported, but human values are higher if the mouse recordings with a wrong voltage scale are left out. The count of 118 human neurons held only in part, as some cells were deposited twice, leaving at most 114. The example traces did not reproduce, as both human cells needed more current to spike than the figure shows, probably because it draws only the mouse recording's current.

## End of run

18 turns, 2 minutes, $1.16 at API prices, result: success.
