# epp-2025 · recorder · run 53301722786

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py epp-2025; ls -la transcripts/epp-2025 summaries | head -40; wc attempts/epp-2025-01.yaml claims/epp-2025.yaml transcripts/epp-2025/*.md
```

**Agent calls Bash**

```bash
cd  grep -n -B5 -A40 'ds004873' targets/dandisets.json | head -120; cat claims/epp-2025.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/epp-2025-01.yaml"
}
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4fb6fe45-7248-40d5-a34d-ec24f6fea1da/tool-results/b92j3wlip.txt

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

```
1	schema_version: 3
2	id: epp-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds004873
6	  version: 2.0.7
7	  doi: 10.18112/openneuro.ds004873.v2.0.7
8	  relation: primary
9	paper: doi:10.1038/s41593-025-02132-9
10	date: 2027-01-01
11	entry: epp-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1713 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/epp-2025/author-report.md"
}
```

```
1	The attempt on Epp et al. 2025 is finished: **36 claims reproduced, 19 partially reproduced, 8 not reproduced, none blocked**. `check` gives 0 errors, both notebooks ran through, and the handover is built. Nothing is committed.
2	
3	**Before you commit:**
4	- **Two Result texts are newer than the executed copy.** After the last run I corrected rounded numbers in `figs6-replication-discordant` and `figs6-replication-pls`, plus the matching text in the record. Code cells are identical and no outcome changed. The local executed copy still shows the old wording, and the next `run` will execute everything again.
5	- **Stage by name:** only `entries/epp-2025/` and `attempts/epp-2025-01.yaml` are mine. `git status` also listed `.bashrc`, `.mcp.json`, `.vscode`, `scripts` and similar. I didn't create these; most look like sandbox placeholders.
6	
7	## 1. Outcome per claim
8	
9	| Outcome | Claims |
10	|---|---|
11	| **Reproduced (36)** | table1-gm-baseline-values, fig2b-calc-positive-canonical, fig2b-calc-negative-near-zero, fig2c-native-calc-positive, tables1-oef-falls-calc-positive, figs2c-calc-rest-negative-none, figs2-pls-other-contrasts, figs2g-mem-positive, figs2g-mem-negative-none, figs2f-mem-positive-in-dmn, figs3a-cbf-peak-range, figs3b-negative-cbf-pattern-pet, figs3b-cbf-decreases-more-localized, figs3e-cbf-stable-6min, fig3c-discordant-share-dmn, fig3c-no-spatial-preference, abstract-forty-percent-discordant, fig3d-discordant-small-cbf, figs6-replication-small-cbf, figs6-replication-pls, figs7-davis-parameters, figs7-davis-discordant, fig3b-positive-voxels-above-unity, fig4b-concordant-only-canonical, fig4b-discordant-only-not-canonical, fig4b-mixed-voxels-cbf, fig4c-baseline-oef-order, fig5a-baseline-correlations, fig5-baseline-regression-concordant, fig5-baseline-regression-discordant, fig5-baseline-oef-dominates, fig5-discordant-lower-baseline-cmro2, fig5c-external-venous-density, fig5d-cmro2-cbf-correlation, fig5d-cmro2-oef-correlation, fig5d-cmro2-cbv-corr
[... 50 more lines not kept]
```

```
<persisted-output>
Output too large (89KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4fb6fe45-7248-40d5-a34d-ec24f6fea1da/tool-results/brikx2asr.txt

Preview (first 2KB):
# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
#
# TEXT READ. The version of record, open access, full text as served by PubMed Central
# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
# S8). The writer did not view the figures. The checker
# viewed those of the supplement (S1 to S4 and S6 to S8); the main figures were not at hand, and
# what is said of them comes from the text, the legends and the code. The Reporting Summary was not supplied and no claim rests on it.
# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
# Figures S3 and S7.
#
# CODE READ. https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/epp-2025-01.yaml",
 "offset": 1734
}
```

```
1734	    reason: CBF P = 0.17 and CMRO2 P = 0.74, but OEF rises with P = 0.019 (n = 39). (Problem 2) The negative
1735	      masks come from the author's own GLM, which agrees poorly with the stored maps (median Dice 0.41
1736	      for CALC and 0.30 for MEM). The OEF and T2* results in negative areas rest on this substitute GLM.
1737	      (Problem 8) sub-p067 is left out, and the notebook does not say that its raw BOLD and events file
1738	      are in the archive.
1739	    response: No change of outcome. Added nilearn's GLM with and without motion estimates, the overlap
1740	      of the negative areas with the stored positive ones (median 0.7%, at most 5.4%), and the tests by
1741	      kind of grey matter map, without the four flagged subjects and with sub-p067 from its raw series.
1742	      OEF loses significance only in the 17 subjects with segmented grey matter.
1743	  - claim: fig2c-no-negative-cbv-t2star
1744	    agrees: true
1745	    outcome: not_reproduced
1746	    reason: T2* falls with P = 0.0007. CBV P = 0.11 (n = 9). (Problem 2) The negative masks come from
1747	      the author's own GLM, which agrees poorly with the stored maps (median Dice 0.41 for CALC and 0.30
1748	      for MEM). The OEF and T2* results in negative areas rest on this substitute GLM. (Problem 3) The
1749	      follow-up T2* test in 23 subjects (P = 0.064) should not soften the T2* result.
1750	    response: No change of outcome. Removed the test in 23 subjects. Added the same checks as for fig2c-native-calc-negative-none,
1751	      with a plot; T2* falls significantly in all but the 17 subjects with segmented grey matter.
1752	  - claim: tables1-oef-falls-calc-positive
1753	    agrees: true
[... 939 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4fb6fe45-7248-40d5-a34d-ec24f6fea1da/tool-results/b92j3wlip.txt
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
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/readme_row.py epp-2025; ls -la transcripts/epp-2025 summaries | head -30; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x,p=''):
    if isinstance(x,dict):
        if 'ds004873' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(p,json.dumps(x)[:3000])
        for k,v in x.items(): w(v,p+'/'+k)
        for k in x:
            if 'ds004873' in k: print(p,k,json.dumps(x[k])[:3000])
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+'/'+str(i))
w(d)
E
for f in summaries/*.md; do echo "== $f"; cat $f; done | tail -n 40
```

**Agent calls Bash**

```bash
cd  sed -n '20,110p' claims/epp-2025.yaml; grep -nE '^ *(- id|claim|statement|figure|source|location|blocked|note):' claims/epp-2025.yaml | cut -c1-330 | head -230
```

```
| [OPENNEURO:ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7) | [Epp et al. 2025](https://doi.org/10.1038/s41593-025-02132-9) | 39 (+2) | 15 (+2) | 5 | 0 | [`epp-2025`](entries/epp-2025) |
summaries:
total 3544
drwxr-xr-x  2 runner runner 36864 Jan  2 13:08 .
drwxr-xr-x 19 runner runner  4096 Jan  2 13:09 ..
-rw-r--r--  1 runner runner   213 Jan  2 13:08 README.md
-rw-r--r--  1 runner runner   719 Jan  2 13:08 abramson-2023-01.md
-rw-r--r--  1 runner runner   762 Jan  2 13:08 adams-2017-01.md
-rw-r--r--  1 runner runner   767 Jan  2 13:08 aerts-2018-01.md
-rw-r--r--  1 runner runner   706 Jan  2 13:08 agarwal-2018-01.md
-rw-r--r--  1 runner runner   734 Jan  2 13:08 aimon-2019-01.md
-rw-r--r--  1 runner runner   758 Jan  2 13:08 aksenov-2026-01.md
-rw-r--r--  1 runner runner   701 Jan  2 13:08 alagapan-2016-01.md
-rw-r--r--  1 runner runner   721 Jan  2 13:08 alasfour-2024-01.md
-rw-r--r--  1 runner runner   701 Jan  2 13:08 alatorre-cruz-2022-01.md
-rw-r--r--  1 runner runner   716 Jan  2 13:08 ali-2023-01.md
-rw-r--r--  1 runner runner   756 Jan  2 13:08 allen-2026-01.md
-rw-r--r--  1 runner runner   715 Jan  2 13:08 alonso-2020-01.md
-rw-r--r--  1 runner runner   735 Jan  2 13:08 alvarez-estevez-2022-01.md
-rw-r--r--  1 runner runner   764 Jan  2 13:08 aminoff-2015-01.md
[... 51 more lines not kept]
```

```
# and task regressions were seen, and they equal the numbers printed in the paper but for one (the
# share of CBF in fig5-task-regression-concordant). The second repository
# named by the paper, https://gitlab.lrz.de/nmrm_lab/public_projects/mq-bold (MATLAB scripts that
# make the parameter maps), could not be reached and was not read.
# The dataset's files were not looked at, only its title and description on OpenNeuro.
#
# DATA THE PAPER USED
# Main study: 47 healthy adults enrolled, 7 excluded, 40 analysed (22 women, 18 men, 32.1 +- 9.2
# years), one session each, 3 T. Conditions: CALC (arithmetic), MEM (autobiographical memory),
# CTRL (low-level control) and REST. 30 subjects did all four; 10 did CALC and CTRL only, with a
# contrast-agent scan in each, which gives their change in blood volume. In the code the 30 are
# sub-p019 to sub-p055 and the 10 are sub-p058 to sub-p068 (numbers 58 to 61 and 63 to 68).
# Variables: BOLD fMRI (TR 1.2 s, TE 30 ms, 30-s blocks, four per condition); per condition T2*
# maps and pCASL blood flow (CBF, about 6 min); T2; blood volume (CBV) by DSC MRI during CTRL;
# hematocrit and arterial oxygen saturation. Derived: R2', oxygen extraction fraction (OEF) and
# oxygen metabolism (CMRO2).
# Control study: 18 adults (11 women, 7 men, 28.1 +- 4.8 years), BOLD only, CALC and MEM in 30-s
# and 3-min blocks.
# Replication study: 10 adults (5 women, 5 men, 31.8 +- 6.8 years), CALC and CTRL, matched voxel
# sizes, with the main study's group median CBV. In the code, sub-r070 to sub-r079.
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 '004873' targets/dandisets.json | head -60; ls -la transcripts/epp-2025; grep -nE '^- id|^  (data|blocked|with_inputs|inputs|depends|role|kind)' claims/epp-2025.yaml | grep -B1 -vE '^[0-9]+:- id'; cat summaries/README.md; wc -w docs/pilot-notes/a*-01.md | tail -n 5; sed -n 1,80p tools/readme_row.py
```

```
total 1752
drwxr-xr-x   2 runner runner   4096 Jan  2 13:09 .
drwxr-xr-x 776 runner runner  28672 Jan  2 13:09 ..
-rw-r--r--   1 runner runner   6561 Jan  2 13:09 author-report.md
-rw-r--r--   1 runner runner   3273 Jan  2 13:09 author-revise-1-report.md
-rw-r--r--   1 runner runner 394233 Jan  2 13:09 author-revise-1.md
-rw-r--r--   1 runner runner   2595 Jan  2 13:09 author-revise-2-report.md
-rw-r--r--   1 runner runner 251562 Jan  2 13:09 author-revise-2.md
-rw-r--r--   1 runner runner   2188 Jan  2 13:09 author-revise-3-report.md
-rw-r--r--   1 runner runner  83138 Jan  2 13:09 author-revise-3.md
-rw-r--r--   1 runner runner 594021 Jan  2 13:09 author.md
-rw-r--r--   1 runner runner   2689 Jan  2 13:09 claims-check-report.md
-rw-r--r--   1 runner runner  55958 Jan  2 13:09 claims-check.md
-rw-r--r--   1 runner runner   3168 Jan  2 13:09 claims-report.md
-rw-r--r--   1 runner runner 149015 Jan  2 13:09 claims.md
-rw-r--r--   1 runner runner  15368 Jan  2 13:09 verifier-1-report.md
-rw-r--r--   1 runner runner  60202 Jan  2 13:09 verifier-1.md
-rw-r--r--   1 runner runner  11457 Jan  2 13:09 verifier-2-report.md
-rw-r--r--   1 runner runner  41621 Jan  2 13:09 verifier-2.md
-rw-r--r--   1 runner runner   7752 Jan  2 13:09 verifier-3-report.md
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in transcripts/epp-2025/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; wc $f;; esac; done; git status --short | head
```

```
=== transcripts/epp-2025/author-revise-1-report.md
  39  507 3273 transcripts/epp-2025/author-revise-1-report.md
=== transcripts/epp-2025/author-revise-2-report.md
  26  413 2595 transcripts/epp-2025/author-revise-2-report.md
=== transcripts/epp-2025/author-revise-3-report.md
  20  378 2188 transcripts/epp-2025/author-revise-3-report.md
=== transcripts/epp-2025/claims-check-report.md
  37  399 2689 transcripts/epp-2025/claims-check-report.md
=== transcripts/epp-2025/claims-report.md
  45  565 3168 transcripts/epp-2025/claims-report.md
=== transcripts/epp-2025/verifier-1-report.md
  114  2503 15368 transcripts/epp-2025/verifier-1-report.md
=== transcripts/epp-2025/verifier-2-report.md
  136  1978 11457 transcripts/epp-2025/verifier-2-report.md
=== transcripts/epp-2025/verifier-3-report.md
  72 1329 7752 transcripts/epp-2025/verifier-3-report.md
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/epp-2025/{author-revise-1,author-revise-2,author-revise-3,claims-check,claims}-report.md; ls targets; grep -rlI 'ds004873' targets questions 2>/dev/null; head -c 600 targets/dandisets.json; grep -c catalystneuro targets/dandisets.json
```

```
The round-1 revision of `epp-2025-01` is finished and recorded under `verifications`. The final `python tools/entry.py all entries/epp-2025` passed both notebooks (42 and 11 minutes) with no check errors. The results are the same as in the run before it. Nothing is committed or pushed.

## Outcomes
The count went from 36 reproduced, 19 partial and 8 not reproduced to **38, 20 and 5**.

| Claim | Before | Now |
|---|---|---|
| `fig3c-discordant-shares-calc` | partial | reproduced |
| `fig3c-no-amplitude-preference` | partial | reproduced |
| `figs4-discordant-shares-other-contrasts` | partial | reproduced |
| `figs8-control-masks` | partial | reproduced |
| `fig4a-voxel-classes` | not | reproduced |
| `fig5a-task-involved-shares` | not | reproduced |
| `fig4b-voxel-class-location` | not | partial |
| `fig5c-external-qsm` | not | partial |
| `fig4b-mixed-voxels-cbf` | reproduced | partial |
| `fig5d-cmro2-cbf-correlation` | reproduced | partial |
| `fig5d-cmro2-cbv-correlation` | reproduced | partial |
| `fig5d-cmro2-oef-correlation` | reproduced | not |

[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/epp-2025/verifier-1-report.md
```

```
## A. Outcomes

No claim is treated as blocked. The claims file has 63 ids: 62 are tested in the main notebook and figs3d in the control-study notebook. My outcomes are 37 reproduced, 20 partially_reproduced, 6 not_reproduced and 0 blocked. Numbers in brackets are cell indices of the main notebook. "Single" and "voxelwise" are the two BOLD baselines.

| Claim | Outcome | Reason |
|---|---|---|
| table1-gm-baseline-values | reproduced | All five means are within tolerance under all four readings [30]. |
| fig2a-pls-first-latent-variable | partially_reproduced | BOLD, CBF, T2* and CMRO2 have P ≤ 0.0007. CBV has P = 0.049 (exact 0.0488), not < 0.001 [32]. |
| fig2b-calc-positive-canonical | reproduced | 0.36 / 6.50 / 3.07 and n = 2.12 as the ratio of medians. The voxelwise n-ratio (1.11) fails [35]. |
| fig2b-calc-negative-near-zero | reproduced | BOLD −0.262, 73% of the positive amplitude, CBF −0.86, CMRO2 +0.49 [37]. |
| fig2c-native-calc-positive | reproduced | P = 5e-8 and 2e-5. All values are in with stored masks, median, ROI-first BOLD and 1/0.75 scaling. With the author's own GLM masks the absolute CMRO2 change is out [40]. |
| fig2c-native-calc-negative-none | partially_reproduced | CBF P = 0.17 and CMRO2 P = 0.74, but OEF rises with P = 0.019 (n = 39) [42]. |
| fig2c-no-negative-cbv-t2star | not_reproduced | T2* falls with P = 0.0007. CBV P = 0.11 (n = 9) [44]. |
| tables1-oef-falls-calc-positive | reproduced | −0.0119 and −3.23%, P = 8e-10 (stored masks) [46]. |
| fig2d-cluster-counts | not_reproduced | No reading gives 8 and 9. Fused counts are 11 and 6–9 with the code's sizes, and 2–3 and 0 at 1,000 voxels [56]. |
| fig2d-cmro2-in-clusters | partially_reproduced | About half the positive clusters rise (5 of 11), but one negative cluster falls in every single-baseline run with the code's sizes. Both parts hold only in some voxelwise runs [58]. |
| fig2d-auditory-clusters-opposed | reproduced | Both clusters rise in 9 of 10 baseline and seed runs. In the main
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/epp-2025/verifier-2-report.md transcripts/epp-2025/verifier-3-report.md
```

```
# Verifier report, round 2

Cell numbers are those of `reproduce_epp_2025.ipynb`; "control [n]" is the control-study notebook. `docs/protocol.md` was not among my materials, so I applied its rules as the brief quotes them. I re-ran nothing. The claims file has 63 claims. The attempt record gives 38 reproduced, 20 partially reproduced, 5 not reproduced and 0 blocked, and the README agrees on every claim.

## 1. Outcomes and assumptions

**I agree with 62 of the 63 outcomes and disagree with one.**

- **fig2d-auditory-clusters-opposed: I would still give reproduced, depending on the seed.**
  - The stated reason is that the claim's own seed decides. At that same seed, the voxelwise baseline has both clusters rising: 5.57 to 13.71 and 2.66 to 8.87 [79].
  - Nine of the ten runs pass.
  - fig5c-external-qsm is recorded from the voxelwise baseline because the single baseline misses (P = 0.073) [211]. The two claims should follow one rule.

**I agree with these, with a reservation:**

- **fig2d-cmro2-in-clusters (partial).** The voxelwise baseline at the claim's seed gives 5 of 11 rises and 0 of 8 falls [76], which meets "reproduced". The notes give these numbers but not that consequence. Only two of five voxelwise seeds do this, so partial is fair.
- **fig4b-voxel-class-location (partial) and fig4b-mixed-voxels-cmro2-rises (partial).**
  - The first takes the one-direction reading because it is the better one. The second declines it, although with 40 CALC subjects it gives a ratio of 0.915 [181], within 10%.
  - The reason given, that the text "pools both kinds of mixed voxels", does not exclude that reading. The match of the voxel counts to both directions does.
- **fig5-baseline-regression-concordant (reproduced).**
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | sed -n 5p); cat $f; grep -A4 -E '^- id: (abstract-forty|fig2c-no-neg|fig5c-external-qsm|fig2c-native-calc-neg|fig5-task-regression-disc|fig5d-cmro2-oef|figs6-replication-disc|fig4b-mixed-voxels-cmro2|fig2a|fig4a|fig3c-discordant-shares|figs3d|fig2d-cmro2|fig2d-aud|fig2d-cluster|figs1|fig5d-cmro2-cb|figs6-replication-pls)' claims/epp-2025.yaml; grep -c 'assumed: true' attempts/epp-2025-01.yaml; grep -c 'seed_sensitive: true' attempts/epp-2025-01.yaml
```

```
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
colour three more flies changed the second to reproduced (assumed). The second
round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`
partially reproduced, which the author kept as reproduced with the
disagreement recorded, and held that `methods-photobleaching` had not been
shown too large; the author proposed reproduced, and a third round reviewed
that one claim and agreed. CRCNS has one published state of fly-1, recorded as
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if 'ds004873' in json.dumps(t): print(json.dumps(t,indent=1)[:2500])
E
cat > docs/pilot-notes/epp-2025-01.md <<'E'
# epp-2025, Epp et al. 2025

Thirty-nine claims reproduced on the dataset, fifteen partially and five not
reproduced; none is blocked. The four claims that also use outside data
(`with_inputs`) are counted apart, with two reproduced and two partially
reproduced. Nineteen outcomes rest on an assumption and three are marked seed
sensitive. The first verification round agreed with 60 of the 63 outcomes; it
gave `fig2d-auditory-clusters-opposed` as reproduced where the record had
partially reproduced, which the author kept, and `fig4a-voxel-classes` and
`fig4b-voxel-class-location` as partially reproduced where the record had not
reproduced, and both were changed. The second round agreed with 62 and still
disagreed on the auditory clusters, and asked for one rule for choosing between
readings; the author then proposed reproduced for three claims, and a third
round reviewed those three and agreed. It pins version 2.0.7. The paper, "BOLD
signal changes can oppose oxygen metabolism across the human cortex" (Nature
Neuroscience, doi:10.1038/s41593-025-02132-9), measures BOLD, blood flow (CBF),
blood volume (CBV), oxygen extraction (OEF) and oxygen metabolism (CMRO2) in 40
healthy adults during arithmetic (CALC), autobiographical memory (MEM), a
control task (CTRL) and rest, and reports that about 40% of voxels with a
significant BOLD change have a CMRO2 change of the opposite sign (discordant
voxels). The claims were written from the version of record, the supplement and
the authors' code, without the main figures. Every claim could be tested. The
central one holds, with 43.3% of the significant voxels of CALC against CTRL
discordant, 28.0% of the positive and 70.7% of the negative ones against 31 and
66% in the paper; the positive share is just above its lower limit of 27.9%, and
27.7% without sub-p067. In the group mask where BOLD falls, CBF changes by
-0.86% and CMRO2 by +0.49%, near zero as reported. In the subjects' own negative
areas CBF and CMRO2 do not change significantly either, but OEF rises (P =
0.019), which makes that claim partial, and T2* falls by 0.41% (P = 0.0007), so
`fig2c-no-negative-cbv-t2star` is not reproduced; these areas come from a
first-level GLM run here. The cluster counts of Figure 2d are 11 and 7 against 8
and 9, where the paper fused clusters by eye, and the masks of a second-level
GLM give a CBF fall of 1.38%, beyond the 1% allowed. In the replication study
34.8% of the positive and 53.2% of the negative voxels are discordant against 40
and 40%, and leaving one subject out moves the shares over 29 to 42% and 46 to
61%. Baseline OEF is 5.56% lower in discordant voxels, within tolerance, and OEF
explains most of their CMRO2 change, but 94.2% of the explained variance against
58%. Twelve outcomes hang on which BOLD-informed CMRO2 maps are used. Round 1
asked why one contrast used maps computed here and the others the stored ones;
in reply the stored maps were found not to follow from the deposited BOLD, and
all were computed from it, which changed 12 outcomes, with the results under
both in view. The voxel counts of Figures 4a and 5 fit the computed maps, but
the three correlations of Figure 5d fit the stored ones, so
`fig5d-cmro2-oef-correlation` is not reproduced (+0.046 in concordant voxels
against -0.41) and would be reproduced with the stored maps. Round 2 found
sentences the outputs did not support, which were corrected. The three changes
of round 3 hold under some readings only: CMRO2 rises in 5 of 11 positive
clusters and falls in no negative one in one of eight readings and two of five
seeds, the right auditory cluster has 31% of its voxels in a box where 30% was
asked for, and the equal CMRO2 rises of mixed voxels hold only in MEM-positive
and CALC-negative voxels, while in the voxel set that matches the paper's count
the second rise is about half the first. The author asked a reader no questions.
The entry check hung on a list of two-digit integers, which cost about 2.5
hours. The first full run took 22 min 50 s; in the last revision one run was cut
off by a one-hour command limit and repeated in full, with 52 minutes for the
main notebook and 13 for the control study.

In all 10 replication subjects the files named R2prime, for CALC and for CTRL,
are identical to the CALC blood flow file, so R2' of this study is not in the
dataset (critical). The OEF file of sub-r074 in CTRL is the CBV map of sub-r075
in CALC, and that of sub-r073 in CALC is the OEF file of sub-r074 (critical);
the CMRO2 files, which the claims use, were not made from these, and the OEF
files of sub-r076 to r079 also differ from the OEF implied by CMRO2 and CBF,
which was not settled. In MNI and T1w space the uncorrected CALC CMRO2 file of
sub-p029 is identical to the CTRL file (critical); the corrected map was used.
In 38 of the 39 main-study subjects that have both, the stored semi-quantitative
maps of CALC and MEM do not follow from the stored BOLD (major): the BOLD change
they imply correlates with the deposited one at a median of 0.27, and they seem
to share with the stored first-level maps a BOLD series that is not in the
dataset. No stored first-level z map has a value below zero, so the paper's
negative areas cannot be taken from the dataset, and for sub-p030, p033, p048
and p064 the stored CALC map does not match the subject's BOLD (major).
Preprocessed BOLD and first-level maps are missing for sub-p067, the events file
for sub-p028, T2-space grey matter maps for 17 subjects, the pCASL series of
sub-p020, the MEM maps in MNI space for all subjects but sub-p029 and every
fMRIPrep confounds file, and no replication subject has a hematocrit value
(major). The BOLD files of sub-p051 in MNI space and of sub-r076 end after
volumes 140 and 180 of 400, and the raw T1w image of sub-r079 returns "not
found" (major). In the control study the 3-min runs of sub-dp007, dp008 and
dp009 hold 2 of the 4 blocks of each task, and sub-dp021 has no run with 30-s
blocks (major). The proton-density image of the pCASL scan is the same file for
CTRL and REST of sub-p031 (major). The other findings on the data are minor: the
pCASL series have no list of volume types, and the events files do not name the
CTRL blocks and share one block order, where the paper says the order was
random. In the paper's code, CBF is divided by 0.75 where the Methods say it was
upscaled by 25%, the cluster minimum is 125 and 150 voxels where the Methods
give 1,000, T2* is thresholded where the Methods say T2', and limits on baseline
CMRO2 and OEF for Figure 5 and a 60% limit on changes in the replication study
are applied that the paper does not mention. In the paper, P < 0.001 for CBV in
10 subjects cannot come from exchanging conditions within subjects, which allows
no P below 0.002 and gives 0.049 here; the shares of explained variance of the
concordant task model add up to 103%; the legends of Figures S5 and S1 give
-0.6% and -1.46% for the same CMRO2 change; and Table S1 does not mark as not
significant a CBF change that the text calls so. The questions put to the
paper's authors are how the permutations for CBV were made, which CBF scaling is
meant, which voxels and subjects Figure 4 shows, whether the cluster map of
Figure 2d could be shared, what family-wise correction was used for Figure S1,
whether any agreement with the PET studies was computed, how the pCASL volumes
are ordered, how the percent change of Figure S3d was formed, and from which
BOLD series the stored semi-quantitative maps were made and which version each
figure uses.

The author's points on the protocol: the `LONG_LITERAL` pattern of `check`
backtracks exponentially on a list of about 40 two-digit integers, and the list
was written as ranges with the tool left alone; there is no rule for randomness
that cannot be seeded, as the ANTs registration differed between runs even with
a fixed seed and one thread, and rounded values were given with a stated
deviation; results are written before the run that prints them, so the text can
miss the executed values and correcting it makes the run stale; some criteria
leave cases open, such as only OEF failing in `fig2c-native-calc-negative-none`
and the comparison failing while the positive part holds in
`figs2c-calc-rest-positive`, and partial was recorded; and "under one reading"
does not say whether it covers partial outcomes or the choice of PLS baseline
for clusters, and every reading was run with the spread reported.
E
cat > summaries/epp-2025-01.md <<'E'
The paper's central finding, that about 40% of voxels with a significant BOLD change show an opposite change in oxygen metabolism, held up in this data (43.3%). Blood flow and metabolism stayed near zero on average where BOLD fell, and discordant voxels had lower baseline oxygen extraction, as reported. In single subjects T2* also fell in those areas, against the paper, though the areas had to be rebuilt because the stored maps omit them. Oxygen extraction dominated metabolic changes in discordant voxels, but the reported correlations matched only with stored maps that do not fit the deposited BOLD. The replication study's equal discordant shares for BOLD rises and falls did not reproduce, likely because its ten subjects make the shares depend on individuals.
E
wc -w docs/pilot-notes/epp-2025-01.md summaries/epp-2025-01.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/epp-2025-01.md summaries/epp-2025-01.md; awk 'length>80' docs/pilot-notes/epp-2025-01.md; git status --short docs summaries attempts claims entries
```

```
{
 "id": "ds004873",
 "name": "BOLD signal changes can oppose oxygen metabolism across the human cortex",
 "url": "https://openneuro.org/datasets/ds004873/versions/2.0.7",
 "doi": "10.18112/openneuro.ds004873.v2.0.7",
 "published_version": "2.0.7",
 "git_commit": "3c9b3df0dfbe5792f3b6002721eff8f3218fb679",
 "versions": 13,
 "latest": true,
 "published": "2026-04-01",
 "license": "CC0",
 "bids_version": "1.14.0",
 "modalities": [
  "mri"
 ],
 "subjects": 75,
 "sessions": [],
 "tasks": [
  "all",
  "localizer",
[... 123 more lines not kept]
```

**Agent**

The drafts are in place. I'm correcting one count (11 of the 12 round-1 changes came from the recomputed maps) and trimming the summary to under 120 words.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,re,textwrap
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if t.get('id')=='ds004873': print('catalystneuro' in t, t.get('catalystneuro'))
p='docs/pilot-notes/epp-2025-01.md'; s=open(p).read()
head,*paras=s.strip().split('\n\n')
paras=[' '.join(x.split('\n')) for x in paras]
t='\n\n'.join(paras)
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
r('which changed 12 outcomes, with the results under both in view','which raised seven outcomes and lowered four, with the results under both in view')
r('Round 1 asked why one contrast used maps computed here and the others the stored ones;','Round 1 pointed out that one contrast used maps computed here and the others the stored ones;')
r('in 40 healthy adults during arithmetic (CALC), autobiographical memory (MEM), a control task (CTRL) and rest,','in 40 healthy adults, 30 of them in all four conditions of arithmetic (CALC), autobiographical memory (MEM), a control task (CTRL) and rest,')
r('do not name the CTRL blocks and share one block order','do not name the CTRL blocks and, for subjects with four conditions, share one block order')
out=head+'\n\n'+'\n\n'.join(textwrap.fill(x,80,break_long_words=False,break_on_hyphens=False) for x in t.split('\n\n'))+'\n'
open(p,'w').write(out)
q='summaries/epp-2025-01.md'; u=open(q).read()
a="In single subjects T2* also fell in those areas, against the paper, though the areas had to be rebuilt because the stored maps omit them."
b="Within individual subjects, T2* fell in those areas, unlike in the paper, though the areas had to be rebuilt because the stored maps omit them."
assert a in u
u=u.replace(a,b)
a="The replication study's equal discordant shares for BOLD rises and falls did not reproduce, likely because its ten subjects make the shares depend on individuals."
b="The replication study's equal discordant shares for BOLD rises and falls did not reproduce, likely because they depend on single subjects."
assert a in u
u=u.replace(a,b).replace('stayed near zero on average where BOLD fell','stayed near zero where BOLD fell')
open(q,'w').write(u)
E
wc -w summaries/epp-2025-01.md docs/pilot-notes/epp-2025-01.md; grep -nE '—|–|rather|\*\*' summaries/epp-2025-01.md docs/pilot-notes/epp-2025-01.md; cat docs/pilot-notes/epp-2025-01.md summaries/epp-2025-01.md; git status --short docs summaries attempts claims entries tools targets
```

```
True []
 117 summaries/epp-2025-01.md
1480 docs/pilot-notes/epp-2025-01.md
1597 total
# epp-2025, Epp et al. 2025

Thirty-nine claims reproduced on the dataset, fifteen partially and five not
reproduced; none is blocked. The four claims that also use outside data
(`with_inputs`) are counted apart, with two reproduced and two partially
reproduced. Nineteen outcomes rest on an assumption and three are marked seed
sensitive. The first verification round agreed with 60 of the 63 outcomes; it
gave `fig2d-auditory-clusters-opposed` as reproduced where the record had
partially reproduced, which the author kept, and `fig4a-voxel-classes` and
`fig4b-voxel-class-location` as partially reproduced where the record had not
reproduced, and both were changed. The second round agreed with 62 and still
disagreed on the auditory clusters, and asked for one rule for choosing between
readings; the author then proposed reproduced for three claims, and a third
round reviewed those three and agreed. It pins version 2.0.7. The paper, "BOLD
signal changes can oppose oxygen metabolism across the human cortex" (Nature
Neuroscience, doi:10.1038/s41593-025-02132-9), measures BOLD, blood flow (CBF),
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import textwrap
p='docs/pilot-notes/epp-2025-01.md'; s=open(p).read()
head,*ps=s.strip().split('\n\n')
t='\n\n'.join(' '.join(x.split('\n')) for x in ps)
for a,b in [('where the record had not reproduced, and both were changed.','where the record had not reproduced, and the author changed the first to reproduced and the second to partially reproduced.'),
 ('The first full run took 22 min 50 s;',"The author's last run before verification took 22 min 50 s;")]:
    assert t.count(a)==1; t=t.replace(a,b)
open(p,'w').write(head+'\n\n'+'\n\n'.join(textwrap.fill(x,80,break_long_words=False,break_on_hyphens=False) for x in t.split('\n\n'))+'\n')
E
sed -n 3,22p docs/pilot-notes/epp-2025-01.md; git status --short docs summaries attempts claims entries
```

```
Thirty-nine claims reproduced on the dataset, fifteen partially and five not
reproduced; none is blocked. The four claims that also use outside data
(`with_inputs`) are counted apart, with two reproduced and two partially
reproduced. Nineteen outcomes rest on an assumption and three are marked seed
sensitive. The first verification round agreed with 60 of the 63 outcomes; it
gave `fig2d-auditory-clusters-opposed` as reproduced where the record had
partially reproduced, which the author kept, and `fig4a-voxel-classes` and
`fig4b-voxel-class-location` as partially reproduced where the record had not
reproduced, and the author changed the first to reproduced and the second to
partially reproduced. The second round agreed with 62 and still disagreed on the
auditory clusters, and asked for one rule for choosing between readings; the
author then proposed reproduced for three claims, and a third round reviewed
those three and agreed. It pins version 2.0.7. The paper, "BOLD signal changes
can oppose oxygen metabolism across the human cortex" (Nature Neuroscience,
doi:10.1038/s41593-025-02132-9), measures BOLD, blood flow (CBF), blood volume
(CBV), oxygen extraction (OEF) and oxygen metabolism (CMRO2) in 40 healthy
adults, 30 of them in all four conditions of arithmetic (CALC), autobiographical
memory (MEM), a control task (CTRL) and rest, and reports that about 40% of
voxels with a significant BOLD change have a CMRO2 change of the opposite sign
(discordant voxels). The claims were written from the version of record, the
[... 2 more lines not kept]
```

**Agent**

I wrote `docs/pilot-notes/epp-2025-01.md` and `summaries/epp-2025-01.md`, changed no other file, and committed nothing. The dataset isn't in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes have no CatalystNeuro sentence.

## Notes

# epp-2025, Epp et al. 2025

Thirty-nine claims reproduced on the dataset, fifteen partially and five not reproduced; none is blocked. The four claims that also use outside data (`with_inputs`) are counted apart, with two reproduced and two partially reproduced. Nineteen outcomes rest on an assumption and three are marked seed sensitive. The first verification round agreed with 60 of the 63 outcomes; it gave `fig2d-auditory-clusters-opposed` as reproduced where the record had partially reproduced, which the author kept, and `fig4a-voxel-classes` and `fig4b-voxel-class-location` as partially reproduced where the record had not reproduced, and the author changed the first to reproduced and the second to partially reproduced. The second round agreed with 62 and still disagreed on the auditory clusters, and asked for one rule for choosing between readings; the author then proposed reproduced for three claims, and a third round reviewed those three and agreed. It pins version 2.0.7. The paper, "BOLD signal changes can oppose oxygen metabolism across the human cortex" (Nature Neuroscience, doi:10.1038/s41593-025-02132-9), measures BOLD, blood flow (CBF), blood volume (CBV), oxygen extraction (OEF) and oxygen metabolism (CMRO2) in 40 healthy adults, 30 of them in all four conditions of arithmetic (CALC), autobiographical memory (MEM), a control task (CTRL) and rest, and reports that about 40% of voxels with a significant BOLD change have a CMRO2 change of the opposite sign (discordant voxels). The claims were written from the version of record, the supplement and the authors' code, without the main figures. Every claim could be tested. The central one holds, with 43.3% of the significant voxels of CALC against CTRL discordant, 28.0% of the positive and 70.7% of the negative ones against 31 and 66% in the paper; the positive share is just above its lower limit of 27.9%, and 27.7% without sub-p067. In the group mask where BOLD falls, CBF changes by -0.86% and CMRO2 by +0.49%, near zero as reported. In the subjects' own negative areas CBF and CMRO2 do not change significantly either, but OEF rises (P = 0.019), which makes that claim partial, and T2* falls by 0.41% (P = 0.0007), so `fig2c-no-negative-cbv-t2star` is not reproduced; these areas come from a first-level GLM run here. The cluster counts of Figure 2d are 11 and 7 against 8 and 9, where the paper fused clusters by eye, and the masks of a second-level GLM give a CBF fall of 1.38%, beyond the 1% allowed. In the replication study 34.8% of the positive and 53.2% of the negative voxels are discordant against 40 and 40%, and leaving one subject out moves the shares over 29 to 42% and 46 to 61%. Baseline OEF is 5.56% lower in discordant voxels, within tolerance, and OEF explains most of their CMRO2 change, but 94.2% of the explained variance against 58%. Twelve outcomes hang on which BOLD-informed CMRO2 maps are used. Round 1 pointed out that one contrast used maps computed here and the others the stored ones; in reply the stored maps were found not to follow from the deposited BOLD, and all were computed from it, which raised seven outcomes and lowered four, with the results under both in view. The voxel counts of Figures 4a and 5 fit the computed maps, but the three correlations of Figure 5d fit the stored ones, so `fig5d-cmro2-oef-correlation` is not reproduced (+0.046 in concordant voxels against -0.41) and would be reproduced with the stored maps. Round 2 found sentences the outputs did not support, which were corrected. The three changes of round 3 hold under some readings only: CMRO2 rises in 5 of 11 positive clusters and falls in no negative one in one of eight readings and two of five seeds, the right auditory cluster has 31% of its voxels in a box where 30% was asked for, and the equal CMRO2 rises of mixed voxels hold only in MEM-positive and CALC-negative voxels, while in the voxel set that matches the paper's count the second rise is about half the first. The author asked a reader no questions. The entry check hung on a list of two-digit integers, which cost about 2.5 hours. The author's last run before verification took 22 min 50 s; in the last revision one run was cut off by a one-hour command limit and repeated in full, with 52 minutes for the main notebook and 13 for the control study.

In all 10 replication subjects the files named R2prime, for CALC and for CTRL, are identical to the CALC blood flow file, so R2' of this study is not in the dataset (critical). The OEF file of sub-r074 in CTRL is the CBV map of sub-r075 in CALC, and that of sub-r073 in CALC is the OEF file of sub-r074 (critical); the CMRO2 files, which the claims use, were not made from these, and the OEF files of sub-r076 to r079 also differ from the OEF implied by CMRO2 and CBF, which was not settled. In MNI and T1w space the uncorrected CALC CMRO2 file of sub-p029 is identical to the CTRL file (critical); the corrected map was used. In 38 of the 39 main-study subjects that have both, the stored semi-quantitative maps of CALC and MEM do not follow from the stored BOLD (major): the BOLD change they imply correlates with the deposited one at a median of 0.27, and they seem to share with the stored first-level maps a BOLD series that is not in the dataset. No stored first-level z map has a value below zero, so the paper's negative areas cannot be taken from the dataset, and for sub-p030, p033, p048 and p064 the stored CALC map does not match the subject's BOLD (major). Preprocessed BOLD and first-level maps are missing for sub-p067, the events file for sub-p028, T2-space grey matter maps for 17 subjects, the pCASL series of sub-p020, the MEM maps in MNI space for all subjects but sub-p029 and every fMRIPrep confounds file, and no replication subject has a hematocrit value (major). The BOLD files of sub-p051 in MNI space and of sub-r076 end after volumes 140 and 180 of 400, and the raw T1w image of sub-r079 returns "not found" (major). In the control study the 3-min runs of sub-dp007, dp008 and dp009 hold 2 of the 4 blocks of each task, and sub-dp021 has no run with 30-s blocks (major). The proton-density image of the pCASL scan is the same file for CTRL and REST of sub-p031 (major). The other findings on the data are minor: the pCASL series have no list of volume types, and the events files do not name the CTRL blocks and, for subjects with four conditions, share one block order, where the paper says the order was random. In the paper's code, CBF is divided by 0.75 where the Methods say it was upscaled by 25%, the cluster minimum is 125 and 150 voxels where the Methods give 1,000, T2* is thresholded where the Methods say T2', and limits on baseline CMRO2 and OEF for Figure 5 and a 60% limit on changes in the replication study are applied that the paper does not mention. In the paper, P < 0.001 for CBV in 10 subjects cannot come from exchanging conditions within subjects, which allows no P below 0.002 and gives 0.049 here; the shares of explained variance of the concordant task model add up to 103%; the legends of Figures S5 and S1 give -0.6% and -1.46% for the same CMRO2 change; and Table S1 does not mark as not significant a CBF change that the text calls so. The questions put to the paper's authors are how the permutations for CBV were made, which CBF scaling is meant, which voxels and subjects Figure 4 shows, whether the cluster map of Figure 2d could be shared, what family-wise correction was used for Figure S1, whether any agreement with the PET studies was computed, how the pCASL volumes are ordered, how the percent change of Figure S3d was formed, and from which BOLD series the stored semi-quantitative maps were made and which version each figure uses.

The author's points on the protocol: the `LONG_LITERAL` pattern of `check` backtracks exponentially on a list of about 40 two-digit integers, and the list was written as ranges with the tool left alone; there is no rule for randomness that cannot be seeded, as the ANTs registration differed between runs even with a fixed seed and one thread, and rounded values were given with a stated deviation; results are written before the run that prints them, so the text can miss the executed values and correcting it makes the run stale; some criteria leave cases open, such as only OEF failing in `fig2c-native-calc-negative-none` and the comparison failing while the positive part holds in `figs2c-calc-rest-positive`, and partial was recorded; and "under one reading" does not say whether it covers partial outcomes or the choice of PLS baseline for clusters, and every reading was run with the spread reported.

## Summary

The paper's central finding, that about 40% of voxels with a significant BOLD change show an opposite change in oxygen metabolism, held up in this data (43.3%). Blood flow and metabolism stayed near zero where BOLD fell, and discordant voxels had lower baseline oxygen extraction, as reported. Within individual subjects, T2* fell in those areas, unlike in the paper, though the areas had to be rebuilt because the stored maps omit them. Oxygen extraction dominated metabolic changes in discordant voxels, but the reported correlations matched only with stored maps that do not fit the deposited BOLD. The replication study's equal discordant shares for BOLD rises and falls did not reproduce, likely because they depend on single subjects.

## End of run

18 turns, 2 minutes, $1.70 at API prices, result: success.
