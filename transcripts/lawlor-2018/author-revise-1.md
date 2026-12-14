# lawlor-2018 · author-revise-1 · run 49185174181

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/lawlor-2018/verifier-1-report.md; ls entries/lawlor-2018 entries/lawlor-2018/*; wc -l docs/protocol.md
```

```
Mon Dec 14 00:39:31 UTC 2026
**A. Outcomes**

There are 21 claims in `lawlor-2018.yaml`: 17 were tested and 4 are blocked. Reach set (ii) is the dataset's `visualize_data.m` rules. Cell 7 shows it is identical to the paper's own reach file, 368 of 368 reaches, so I take outcomes from (ii). The Methods widths are the main analysis and the code widths are a variant.

| Claim | Outcome | Reason |
|---|---|---|
| code-reach-set-link | reproduced | Cell 7: 368 and 368 reaches, 94 and 94 units. Spike counts, onset bins, directions and kinematics are all identical. |
| units-after-exclusion | reproduced | Cell 8: 48 units (MM) and 38 (MT), expected 48 ± 4.8 and 38 ± 3.8. The dataset holds 94 PMd units for MM where the paper says 95; MT matches at 49. |
| fig7-single-reach-corrections | reproduced | Cell 16, set (ii): LNP+DTW is better in 251 of 368 reaches. The panels show reach 154 shifted (+6.4 bins) and reach 315 stretched (spread ratio 1.21). Set (i) gives 40 of 81 (0.49), but set (i) is not the paper's reach set. |
| fig8-warp-paths | not_reproduced | Cell 17, Methods widths: reach 28 has the *smallest* diagonal share (0.033, against 0.10 and 0.067), so its test fails. The 154 and 315 tests pass. With code widths it passes only on a tie (0.133 = 0.133). The plotted path of reach 28 has long flat runs; it is not "relatively diagonal". |
| fig9-basic-sig-neurons | partially_reproduced | Cell 12, (ii): MM 24 (a) / 25 (b) and MT 23 significant, expected 28 ± 2.8. All are outside tolerance under every reading and both widths. "More than half" holds for MT, and for MM only under (b) (25 > 24). The criterion has no partial clause, so strictly this is a fail. |
| tab1-basic-time-warp-median | partially_reproduced | Cell 14, (ii): MM 0.00571 (inside, by 1e-5), MT 0.00783 (outside 0.0054–0.0066). Both are above zero. |
| tab1-shuffle-control | partially_reproduced | Cell 15, (ii): all medians are negative. MT is within tolerance (−0.0069 / −0.0065). MM is −0.0084 / −0.0078 / −0
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8ddf0c3-e267-46a8-9038-69a74b4b4a3e/tool-results/b7hce1thu.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8ddf0c3-e267-46a8-9038-69a74b4b4a3e/tool-results/b7hce1thu.txt"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/ | grep lawlor; ls transcripts/lawlor-2018/ questions/ | head -50; cat attempts/lawlor-2018-01.yaml; ls executed/lawlor-2018 2>/dev/null
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8ddf0c3-e267-46a8-9038-69a74b4b4a3e/tool-results/bti6fgjpy.txt

Preview (first 2KB):
lawlor-2018-01.yaml
questions/:
README.md
adams-2017.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
bennett-2024.yaml
berg-2020.yaml
bhogal-2017.yaml
boran-2022.yaml
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,2000p attempts/lawlor-2018-01.yaml | sed -n 30,700p
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8ddf0c3-e267-46a8-9038-69a74b4b4a3e/tool-results/besvsk3tg.txt

Preview (first 2KB):
- claim: code-reach-set-link
  outcome: reproduced
  notebook: reproduce_lawlor_2018.ipynb
  output: claim:code-reach-set-link
  notes: The paper's file (MM_S1_8cms.mat in the code repository at commit 0c0bc457) and the reach windows
    rebuilt from the dataset hold 368 reaches and 94 units each, and every reach has identical spike counts,
    onset bin, direction, direction bin and kinematics (maximum difference 0). The link holds fully, so
    the paper's reach numbers (Figures 7 and 8) index the same reaches here. Only Monkey M has such a
    file; Monkey T is rebuilt the same way without a reference.
  deviations:
  - The reach windows use the dataset's visualize_data.m, part 1, with save_data on, all reaches and directions,
    window 600 ms before to 400 ms after onset (the code's load_data.m reads such files).
- claim: units-after-exclusion
  outcome: reproduced
  notebook: reproduce_lawlor_2018.ipynb
  output: claim:units-after-exclusion
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c8ddf0c3-e267-46a8-9038-69a74b4b4a3e/tool-results/besvsk3tg.txt"
}
```

```
1	- claim: code-reach-set-link
2	  outcome: reproduced
3	  notebook: reproduce_lawlor_2018.ipynb
4	  output: claim:code-reach-set-link
5	  notes: The paper's file (MM_S1_8cms.mat in the code repository at commit 0c0bc457) and the reach windows
6	    rebuilt from the dataset hold 368 reaches and 94 units each, and every reach has identical spike counts,
7	    onset bin, direction, direction bin and kinematics (maximum difference 0). The link holds fully, so
8	    the paper's reach numbers (Figures 7 and 8) index the same reaches here. Only Monkey M has such a
9	    file; Monkey T is rebuilt the same way without a reference.
10	  deviations:
11	  - The reach windows use the dataset's visualize_data.m, part 1, with save_data on, all reaches and directions,
12	    window 600 ms before to 400 ms after onset (the code's load_data.m reads such files).
13	- claim: units-after-exclusion
14	  outcome: reproduced
15	  notebook: reproduce_lawlor_2018.ipynb
16	  output: claim:units-after-exclusion
17	  measured:
18	  - 48
19	  - 38
20	  notes: Monkey M (MM_S1) holds 94 PMd units; 2 are dropped as duplicates (pairs with r 0.64 and 0.73)
[... 504 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/lawlor-2018/ 2>&1; wc -l entries/lawlor-2018/lntwp.py; cat entries/lawlor-2018/entry.yaml; python - <<'E'
import json
nb=json.load(open('entries/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(s),s[:150].replace('\n',' | '))
E
```

```
total 624
drwxr-xr-x 3 runner runner   4096 Dec 14 00:10 .
drwxr-xr-x 3 runner runner   4096 Dec 14 00:39 ..
-rw-r--r-- 1 runner runner    317 Dec 14 00:10 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 13 23:45 .venv
-rw-r--r-- 1 runner runner 615868 Dec 14 00:10 reproduce_lawlor_2018.ipynb
-rw-r--r-- 1 runner runner    171 Dec 14 00:10 result.json
732 entries/lawlor-2018/lntwp.py
schema_version: 1
name: lawlor-2018
type: reproduction
title: Linear-nonlinear-time-warp-poisson models of PMd activity (Lawlor et al. 2018)
description: Tests the findings of Lawlor, Perich, Miller and Kording (2018) on CRCNS pmd-1, which
  holds the PMd recordings of two macaques during a sequential reaching task. It ports the paper's
  Matlab code (LNP with dynamic time warping, alternating fits, neuron-wise and reach-wise cross
  validation) to Python and tests the unit counts, the time-warp, spike-history and directional
  tuning effects of Table 1, the shuffle control, the example reaches of Figures 7 and 8, and the
  control analyses of the supplement. The simulations of Figures S1 and S2 are not deposited.
license: Apache-2.0
python: "3.13"
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/lawlor-2018/result.json; ls paper/; wc -c claims/lawlor-2018.yaml; cat questions/lawlor-2018.yaml 2>&1 | head -30; cat questions/README.md | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/lawlor-2018.yaml"
}
```

```
1	# Claims for Lawlor, Perich, Miller & Kording (2018), "Linear-nonlinear-time-warp-poisson
2	# models of neural activity", J Comput Neurosci, doi:10.1007/s10827-018-0696-6, tested on
3	# CRCNS pmd-1.
4	#
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-13, protocol as stated in docs/protocol.md (version pilot-20).
7	#
8	# Text read: the PMC author manuscript (PMC6409107, JATS XML flattened), main text, Methods,
9	# figure legends and Table 1, and the Electronic Supplementary Material
10	# (10827_2018_696_MOESM1_ESM.pdf from the publisher's site: Supplemental Results, Figures
11	# S1 to S6, Supplementary Methods). The version of record was not read. The Pseudo-R2
12	# equations (Eqns. 18 and 19) and several model equations are lost in the extracted text;
13	# their form is taken from the paper's code.
14	#
15	# Code read: github.com/pnlawlor/LNTWP at commit 0c0bc457a9bc623f43ec5a57358a4381aa3970ac
16	# (2018-01-23), the code the Methods link. It holds the Matlab model fitting (main.m,
17	# initialize.m, load_data.m, process.m, fit_model.m), the DTW (dtw/), the basis definitions
18	# (TW_define_filters.m, TW_define_filters2.m), Pseudo-R2 and relative Pseudo-R2
19	# (misc/compute_pseudo_R2.m, misc/compute_rel_pseudo_R2.m), duplicate-unit removal
20	# (misc/remove_duplicate_neurons.m), reach extraction (processing/clean_miller_data.m,
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
ls questions/ | head -3; cat questions/adams-2017.yaml | head -40; grep -l "verifications:" attempts/*.yaml | head -3
```

```
README.md
adams-2017.yaml
allen-2026.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
    classification probabilities" and the Fig 9 legend labels the groups PD and non-PD, which reads
    as true status; Group A's text groups by predicted class, but there every participant was
    classified correctly, so the two coincide. Should reading (b) be dropped for Group B, where
    predicted and true classes differ?
  passage: Results and discussion, Group B Participants, paragraph 2, "A one-way ANOVA showed a
    significant difference between the classification probabilities at the p < 0.01 level [Welch's
    F(1, 18.465) = 57.80, p < 0.001]"; Fig 9 legend.
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "verifications:" -A60 attempts/adams-2017-01.yaml | head -90; grep -rn "verifications" docs/*.md schema* tools/*.py 2>/dev/null | head -20
```

```
395:verifications:
396-- date: '2026-12-03'
397-  kind: agent
398-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
399-  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
400-    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
401-    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
402-    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
403-    transcripts/adams-2017/verifier-1-report.md.
404-  results:
405-  - claim: table3-all-participants
406-    agrees: true
407-    outcome: reproduced
408-    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
409-      within tolerance (Mild 64 against 68 +/- 6.8).
410-    response: No change.
411-  - claim: table3-analysis-subset
412-    agrees: true
413-    outcome: reproduced
414-    reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a
[... 61 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/lawlor-2018/lntwp.py"
}
```

```
1	"""Loading and model fitting for Lawlor et al. (2018), LNP+DTW models, on CRCNS pmd-1.
2	
3	A Python port of the parts of the paper's code (github.com/pnlawlor/LNTWP at commit
4	0c0bc457a9bc623f43ec5a57358a4381aa3970ac, "the code") and of the dataset's own scripts
5	(visualize_data.m, remove_duplicate_neurons.m in data_and_scripts.tar.gz) that the claims need.
6	
7	Where each parameter comes from:
8	- Reach windows (Data_win): visualize_data.m, part 1, of the dataset, with save_data on:
9	  movement onset is the first bin at least 100 ms after the target bin whose speed exceeds the
10	  threshold (8 cm/s; Methods, "Data acquisition and processing", paragraph 2), the reach is
11	  dropped when more than half of the 11 speed differences from onset to onset + 100 ms are
12	  negative, or when the largest speed in that span is under 12 cm/s (min_speed = 12; Methods,
13	  same paragraph: "minimum peak speed of 12 cm/s"), and spikes are kept from 600 ms before to
14	  400 ms after onset. The code's load_data.m reads such files (thresholds/MM_S1_8cms.mat).
15	- Unit selection: load_data.m (remove_duplicate_neurons, |r| > 0.4 on the Data_win spike
16	  counts, the lower-rate unit of each pair dropped) then initialize.m (mean rate in the
17	  trimmed window above FR_thresh = 2 spikes/s * dt). Claim units-after-exclusion.
18	- Analysis window 400 ms before to 200 ms after onset (Methods, "LNP: Temporal response
19	  parameterization"; initialize.m trim_times = [0.4, 0.2]).
20	- Basis functions and their shifts: TW_define_filters.m (model_num 8, 10, 11) and
[... 713 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 380,470p tools/entry.py; grep -n "def handover" -A60 tools/entry.py | grep -n -i "summary\|Result" | head; python -c "import json;s=json.load(open('schemas/attempt.schema.json'));import pprint;v=s['properties']['verifications'];print(json.dumps(v,indent=1)[:4000])"
```

```
Mon Dec 14 00:40:58 UTC 2026
                    report.error(where, f"finding {n}: `versions` and `fixed_in` are for a finding about the data")
                elif len(f.get("datasets") or used) > 1:
                    report.error(where, f"finding {n}: `versions` and `fixed_in` name versions of one dataset; give "
                                        f"the finding the one dataset they are of (`datasets:`)")
                if f.get("fixed_in") in (f.get("versions") or []):
                    report.error(where, f"finding {n}: version {f['fixed_in']} is both one it was seen in and the "
                                        f"one it was fixed in")
            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
            shown, tag = f.get("notebook"), f.get("output")
            if bool(shown) != bool(tag):
                report.error(where, f"finding {n}: give the notebook that shows it and its cell together "
                                    f"(`notebook` and `output`)")
            if (version and int(version[1]) >= 19 and about == "data" and f.get("severity") in ("critical", "major")
                    and not shown):
                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "handover" tools/entry.py | head; grep -n "def _strip\|Summary\|\"\*\*Result\|startswith" tools/entry.py | head -30
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
35:`handover` builds what a verifier is given in its first round
39:executed/<name>/handover/. Run the entry first.
689:# --- handover -----------------------------------------------------------------
705:def handover(entry_dir: Path, output_dir: Path) -> int:
707:    target = output_dir / "handover"
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
782:    if args.command == "handover":
783:        return handover(entry_dir, output_dir)
37:markdown cell that begins "**Result:" and everything from the "## Summary"
213:                  for line in lock.read_text().splitlines() if line and not line.startswith((" ", "#"))}
216:            if name and not name.startswith("#") and name not in pinned:
221:            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
223:                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
479:    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')
553:            if tag.startswith("claim:"):
696:        if cell.cell_type == "markdown" and text.startswith("## Summary"):
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
721:                 for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
```

**Agent calls Bash**

```bash
cd $TMPDIR && for f in TW_define_filters.m main.m fit_model.m; do curl -sfL -o $f "https://raw.githubusercontent.com/pnlawlor/LNTWP/0c0bc457a9bc623f43ec5a57358a4381aa3970ac/$f" && echo ok $f $(wc -l < $f); done; curl -s https://api.github.com/repos/pnlawlor/LNTWP/git/trees/0c0bc457a9bc623f43ec5a57358a4381aa3970ac?recursive=1 | grep '"path"' | grep -i "\.m\"" | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "model_num == 10\|model_num == 11\|model_num == 8" TW_define_filters.m | head; awk '/model_num == 10/{f=1} f{print NR": "$0; n++} n>70{exit}' TW_define_filters.m
```

```
713:elseif model_num == 8
1022:elseif model_num == 10 % ===== Model 10: Untuned =====
1199:elseif model_num == 11
1022: elseif model_num == 10 % ===== Model 10: Untuned =====
1023:     % Movement filter 1
1024:     filt_struct(idx).filt_name = 'Very narrow';
1025:     filt_struct(idx).cov_num_in = [1]; % 1 = untuned, 2 & 3 = sin and cos
1026:     filt_struct(idx).filt_func = rcos_basis(:,1);
1027: %     filt_struct(idx).filt_shift = -50;
1028:     filt_struct(idx).filt_shift = -round(0.5/dt); % -500 ms
1029:     idx = idx + 1;
1030:     
1031:     % Movement filter 1
1032:     filt_struct(idx).filt_name = 'Very narrow';
1033:     filt_struct(idx).cov_num_in = [1]; % sin and cos
1034:     filt_struct(idx).filt_func = rcos_basis(:,1);
1035: %     filt_struct(idx).filt_shift = -45;
1036:     filt_struct(idx).filt_shift = -round(0.45/dt); % -450 ms
1037:     idx = idx + 1;
1038:     
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 1022,1198p TW_define_filters.m | grep -n "cov_num_in\|filt_name\|filt_shift = \|% =====\|Kinematic\|speed\|vel\|acc" | grep -v "^\s*$" | awk '!/^[0-9]+: *%/' | head -80; sed -n 1,60p TW_define_filters.m | grep -n "rcos\|dt\|width"
```

```
1:elseif model_num == 10 % ===== Model 10: Untuned =====
3:    filt_struct(idx).filt_name = 'Very narrow';
4:    filt_struct(idx).cov_num_in = [1]; % 1 = untuned, 2 & 3 = sin and cos
7:    filt_struct(idx).filt_shift = -round(0.5/dt); % -500 ms
11:    filt_struct(idx).filt_name = 'Very narrow';
12:    filt_struct(idx).cov_num_in = [1]; % sin and cos
15:    filt_struct(idx).filt_shift = -round(0.45/dt); % -450 ms
19:    filt_struct(idx).filt_name = 'Very narrow';
20:    filt_struct(idx).cov_num_in = [1]; % sin and cos
23:    filt_struct(idx).filt_shift = -round(0.4/dt); % -400 ms
27:    filt_struct(idx).filt_name = 'Very narrow';
28:    filt_struct(idx).cov_num_in = [1]; % sin and cos
31:    filt_struct(idx).filt_shift = -round(0.35/dt); % -350 ms
35:    filt_struct(idx).filt_name = 'Very narrow';
36:    filt_struct(idx).cov_num_in = [1]; % sin and cos
39:    filt_struct(idx).filt_shift = -round(0.3/dt); % -300 ms
43:    filt_struct(idx).filt_name = 'Very narrow';
44:    filt_struct(idx).cov_num_in = [1]; % sin and cos
47:    filt_struct(idx).filt_shift = -round(0.25/dt); % -250 ms
51:    filt_struct(idx).filt_name = 'Very narrow';
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 1199,1410p TW_define_filters.m | grep -n "cov_num_in\|filt_name = 'Kin\|% ====" | sort -u -t: -k2 | head -20; grep -n "untuned\|LLHD_mean\|bootci\|model_num\|conv_thresh\|num_bs" main.m | head -60; grep -n "LLHD_mean\|LLHD\b\|conv" fit_model.m | head -30
```

```
85:    filt_struct(idx).cov_num_in = [1 2 3];
4:    filt_struct(idx).cov_num_in = [1 2 3]; % sin and cos
184:    filt_struct(idx).cov_num_in = [4 5 6 7 8];
183:    filt_struct(idx).filt_name = 'Kinematics: filtered with narrow rcos';
5:%     filt_struct(idx).cov_num_in = [1]; % sin and cos
6:model_num = 8; % 8 = basic, 10 = comprehensive without directional tuning, 11 = comprehensive
59:conv_thresh = 1e-4; % Tolerance for convergence detection when using 'relTol'. Equals dLLHD/LLHD. Default is 1e-4.
125:last_iter = find(~isnan(LLHD_mean),1,'last'); % Get last iteration number
185:last_iter = find(~isnan(LLHD_mean),1,'last'); % Get last iteration number
289:    plot(LLHD_mean(iters))
298:        LL0 = LLHD_mean(it-1);
299:        LL1 = LLHD_mean(it);
327:num_bs = 1000; % Number of bootstrap iterations if doing BS
341:    last_iter = find(~isnan(LLHD_mean),1,'last');
369:        bs_fit = bootci(num_bs,{@glmfit,data1,data2});
413:                PR2_x(nrn_idx,2:3) = bootci(num_bs,{@compute_pseudo_R2,y,pred_1,mean(y)},'Options',options);
414:                PR2_y(nrn_idx,2:3) = bootci(num_bs,{@compute_pseudo_R2,y,pred_2,mean(y)},'Options',options);
416:                % Fast version - no bootstrapping or invoking bootci
447:% Directional tuning: (LNP_comp + DTW + SH) - (LNP_comp_untuned + DTW + SH)
460:num_bs = 1000; % Number of bootstrap iterations if doing BS.
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sfL -o process.m https://raw.githubusercontent.com/pnlawlor/LNTWP/0c0bc457a9bc623f43ec5a57358a4381aa3970ac/process.m && grep -n "cov\|speed\|vel\|acc" process.m | head -30; sed -n 500,530p main.m; sed -n 80,90p fit_model.m; sed -n 186,200p fit_model.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i in [1,12,14,17,21,23,27,29,32,36,38,44,46,48]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
E
```

```
===== 1
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import io
import time
import zlib
import resource

import numpy as np
import matplotlib.pyplot as plt
import fsspec
import scipy.io as sio

import lntwp as L

KEY = "lawlor-2018"
SEEDS_PLUS = [0, 1000, 2000, 3000, 4000]

[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sfL https://raw.githubusercontent.com/pnlawlor/LNTWP/0c0bc457a9bc623f43ec5a57358a4381aa3970ac/misc/remove_duplicate_neurons.m | head -60; grep -n "raised cos\|width\|75,100\|rcos" paper/10.1007-s10827-018-0696-6.txt | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/lawlor-2018 && python - <<'E'
p='lntwp.py'; s=open(p).read()
old='''    if reading == "code":
        return [mround(0.03 / dt), mround(0.05 / dt), mround(0.075 / dt), mround(0.1 / dt)]
    return [0.0375 / dt, mround(0.05 / dt), mround(0.075 / dt), mround(0.1 / dt)]
'''
new='''    if reading == "code":
        return [mround(0.03 / dt), mround(0.05 / dt), mround(0.075 / dt), mround(0.1 / dt)]
    # Methods: not rounded to bins, so that the half-maximum widths are 75, 100, 150 and 200 ms
    # at every bin width (verifier round 1, problems 5 and 6). An earlier line of
    # TW_define_filters.m, left commented out, also passes the unrounded 7.5 bins.
    return [0.0375 / dt, 0.05 / dt, 0.075 / dt, 0.1 / dt]


def movement_cols_exact(onset, T, d, widths_s, use, dt):
    """Movement covariates of the Methods reading evaluated at the bin times, in seconds: the
    filter of shift s and width parameter w is centred 0.2 - s s after onset (offsets -300 to
    +100 ms), (1 + cos(pi u / (2 w))) / 2 for |u| <= 2 w. At 10 ms, where every shift is a
    whole number of bins, this equals the code's filter_and_insert with the same widths; at
    20 and 40 ms it keeps widths and offsets fixed in milliseconds, as the claim figs5-bin-duration
    says, where rounding shifts to bins would move them (verifier round 1, problem 5)."""
    tt = (np.arange(T) - onset) * dt
    ev = np.array([1.0, np.cos(d), np.sin(d)])[use]
    cols = []
    for bi, s in MOVE_FILTERS:
        w = widths_s[bi]
        u = (tt - (0.2 - s)) * np.pi / (2 * w)
        g = (np.cos(np.clip(u, -np.pi, np.pi)) + 1) / 2
        cols.append(g[:, None] * ev[None, :])
    return np.hstack(cols)
'''
assert old in s; s=s.replace(old,new)
old2='''        for bi, s in MOVE_FILTERS:
            sh = int(mround(s / dt))
            cols.append(_filt(mv[:, use], B[:, bi], sh))
'''
new2='''        if reading == "methods":
            cols.append(movement_cols_exact(o, T, d, [0.0375, 0.05, 0.075, 0.1], use, dt))
        else:
            for bi, s in MOVE_FILTERS:
                sh = int(mround(s / dt))
                cols.append(_filt(mv[:, use], B[:, bi], sh))
'''
assert old2 in s; s=s.replace(old2,new2)
s=s.replace('''            for sh in (c, int(mround(0.15 / dt)) + c):
                cols.append(_filt(kv, Bk, sh))''','''            # kinematic offsets 0 and -150 ms, rounded to bins (exact at 10 ms; the comprehensive
            # model is fitted only at 10 ms)
            for sh in (c, int(mround(0.15 / dt)) + c):
                cols.append(_filt(kv, Bk, sh))''')
s=s.replace('''    """Port of remove_duplicate_neurons.m (FR_thresh = 0). Returns''','''    """Port of remove_duplicate_neurons.m (FR_thresh = 0). As in the code, of a pair with equal
    mean rates both units are dropped (each order of the pair drops its first unit); no pair
    here has equal rates. Returns''')
open(p,'w').write(s)
E
python - <<'E'
import sys; sys.path.insert(0,'entries/lawlor-2018')
import numpy as np, lntwp as L
# equivalence at 10 ms of exact evaluation and filter_and_insert with the same (unrounded) widths
dt=0.01; T=100; o=60; d=0.7
W=[0.0375/dt,0.05/dt,0.075/dt,0.1/dt]; B=L.rcos_basis(W,dt)
mv=np.zeros((T,3)); mv[o]=[1,np.cos(d),np.sin(d)]
a=np.hstack([L._filt(mv,B[:,bi],int(L.mround(s/dt))) for bi,s in L.MOVE_FILTERS])
b=L.movement_cols_exact(o,T,d,[0.0375,0.05,0.075,0.1],[0,1,2],dt)
print(a.shape,b.shape,np.abs(a-b).max())
for dt in [0.02,0.04]:
    T=int(1/dt); o=int(0.6/dt)
    b=L.movement_cols_exact(o,T,d,[0.0375,0.05,0.075,0.1],[0],dt)
    print(dt, 'distinct cols', len({tuple(np.round(c,8)) for c in b.T}), 'of', b.shape[1])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import sys; sys.path.insert(0,'entries/lawlor-2018')
import numpy as np, lntwp as L
dt=0.01; T=100; o=60; d=0.7
W=[0.0375/dt,0.05/dt,0.075/dt,0.1/dt]; B=L.rcos_basis(W,dt)
mv=np.zeros((T,3)); mv[o]=[1,np.cos(d),np.sin(d)]
a=np.hstack([L._filt(mv,B[:,bi],int(L.mround(s/dt))) for bi,s in L.MOVE_FILTERS])
b=L.movement_cols_exact(o,T,d,[0.0375,0.05,0.075,0.1],[0,1,2],dt)
print(a.shape,b.shape,np.abs(a-b).max())
for dt in [0.02,0.04]:
    T=int(1/dt); o=int(0.6/dt)
    b=L.movement_cols_exact(o,T,d,[0.0375,0.05,0.075,0.1],[0],dt)
    print(dt, 'distinct cols', len({tuple(np.round(c,8)) for c in b.T}), 'of', b.shape[1], 'nonzero', (np.abs(b).sum(0)>0).sum())
E
```

```
(100, 60) (100, 60) 9.992007221626409e-16
0.02 distinct cols 20 of 20 nonzero 20
0.04 distinct cols 20 of 20 nonzero 20
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
nb=json.load(open('entries/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i in [0,19,25,30,40,42,49]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
E
```

```
===== 0
# Reproducing Lawlor, Perich, Miller and Kording (2018) on CRCNS pmd-1

**Paper.** Lawlor PN, Perich MG, Miller LE, Kording KP (2018). Linear-nonlinear-time-warp-poisson models of neural activity. *J Comput Neurosci*, doi:10.1007/s10827-018-0696-6.

**Dataset.** CRCNS pmd-1 (doi:10.6080/K0FT8J72), "Extracellular neural recordings from macaque primary and dorsal premotor motor cortex during a sequential reaching task", streamed from the public bucket `crcnsarchive` (`pmd-1/live/data_and_scripts.tar.gz`). CRCNS data sets are not versioned: the version is recorded as `unversioned`. The data set has one published release (data description version 0.61, 13 Dec 2018), so that is the one read; the MD5 sums from its `checksums.md5`, checked below against the stream, are `data_and_scripts.tar.gz` d3b4d1876dd7614ff380c7217809a218 and `docs/crcns_pmd-1_data_description.pdf` a0635bdd0e493ac8f0ec436327093849. The analysis uses the "processed" files (reach-aligned, 10 ms bins) for MM_S1 (Monkey M) and MT_S1 (Monkey T), as the claims file sets out.

**Text.** The claims file was written from the PMC author manuscript (PMC6409107) and the Electronic Supplementary Material; the code it cites is github.com/pnlawlor/LNTWP at commit 0c0bc457a9bc623f43ec5a57358a4381aa3970ac. This notebook ports the parts of that code the claims need to Python (`lntwp.py`, whose docstring says where each parameter comes from). The GLM is fitted with `glum` in place of Matlab's `lassoglm`, with the same objective.

**Outside input.** The code repository holds the paper's own reach-windowed data file for Monkey M (`source_data/processed/thresholds/MM_S1_8cms.mat`). It is read at the pinned commit only to test, in the link claim `code-reach-set-link`, that the reaches rebuilt from the dataset are the paper's reaches, and so that the reach numbers of Figures 7 and 8 refer to the same reaches.

| Claim | Tested or blocked |
|---|---|
| code-reach-set-link (link, added by the author) | tested |
| units
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
p='entries/lawlor-2018/reproduce_lawlor_2018.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def code(s,tags=None):
    c={"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(keepends=True)}
    if tags: c['metadata']['tags']=tags
    return c
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}

# cell 17: full precision
s=src(17).replace("median RPR2 MM {m[0]:.5f}","median RPR2 MM {m[0]:.7f}").replace("MT {m[1]:.5f}","MT {m[1]:.7f}")
s+='\nm = np.median(CMP[("MM_S1", "ii", "methods", "tw_basic")][:, 0])\nprint(f"reach set (ii) Methods widths, MM: distance to the upper bound 0.00572: {0.00572 - m:+.2e}")\n'
setsrc(17,s)

# cell 23: path shape
s=src(23)
s=s.replace('''        allr = [path_stats(t) for t in tau]''','''        allr = [path_stats(t) for t in tau]
        # Shape of the paths (verifier round 1): distance from the diagonal and overall slope
        dev = np.abs(tau - np.arange(T)[None, :])
        slope = np.array([np.polyfit(np.arange(T), t, 1)[0] for t in tau])
        for r in EX:
            print(f"   reach {r}: max |tau - t| {dev[r - 1].max()} bins, mean |tau - t| {dev[r - 1].mean():.2f} bins,"
                  f" slope of tau on t {slope[r - 1]:.3f}; rank of mean |tau - t| among {len(tau)} reaches"
                  f" {int(np.sum(dev.mean(1) < dev[r - 1].mean())) + 1} (1 = closest to the diagonal)")
        print(f"   all reaches: max |tau - t| median {np.median(dev.max(1)):.0f} (range {dev.max(1).min()} to {dev.max(1).max()}),"
              f" mean |tau - t| median {np.median(dev.mean(1)):.2f} (range {dev.mean(1).min():.2f} to {dev.mean(1).max():.2f}),"
              f" slope median {np.median(slope):.3f} (range {slope.min():.3f} to {slope.max():.3f})")''')
assert 'polyfit' in s
s=s.replace("f = FITS[(\"MM_S1\", \"ii\", \"methods\", \"basic\")]\nR, T, N = f[\"Y\"].shape\ntest","f = FITS[(\"MM_S1\", \"ii\", \"methods\", \"basic\")]\nR, T, N = f[\"Y\"].shape\ntest")
setsrc(23,s)

# cell 27: claims-file stopping rule on training LL
s=src(27)
s=s.replace('''                  f" training non-decreasing {bool(np.all(np.diff(lt) >= 0))} (largest drop {max(0, -np.diff(lt).min()):.1e})")''','''                  f" training non-decreasing {bool(np.all(np.diff(lt) >= 0))} (largest drop {max(0, -np.diff(lt).min()):.1e})")
            # the claims file's rule applied to the training LL (the code applies it to the held-out LL)
            rel = np.abs(np.diff(lt)) / np.minimum(np.abs(lt[:-1]), np.abs(lt[1:]))
            stop_tr = int(np.flatnonzero(rel < 1e-4)[0]) + 2 if np.any(rel < 1e-4) else None
            drops = [(i + 2, float(-x)) for i, x in enumerate(np.diff(lt)) if x < 0]
            print(f"      training LL at full precision {[float(x) for x in lt]}; relative changes {[float('%.2e' % x) for x in rel]};"
                  f" the rule on training LL would stop at iteration {stop_tr}; training LL decreases (iteration, size): {drops}")''')
setsrc(27,s)

# cell 32: precision
s=src(32).replace("MM median {vals['MM_S1'][0]:.5f}","MM median {vals['MM_S1'][0]:.7f}").replace("MT median {vals['MT_S1'][0]:.5f}","MT median {vals['MT_S1'][0]:.7f}")
setsrc(32,s)
# cell 44: precision
s=src(44).replace("median RPR2 {m:.5f}","median RPR2 {m:.7f}").replace("8 cm/s median 95% CI {ci[0][1]:.5f} to {ci[0][2]:.5f} [seeds: {[(round(c[1], 5), round(c[2], 5)) for c in ci]}]",
  "8 cm/s median 95% CI {ci[0][1]:.7f} to {ci[0][2]:.7f} [seeds: {[(round(c[1], 7), round(c[2], 7)) for c in ci]}]; margin of the 6 cm/s median above the lower bound {[float('%.2e' % (meds[6.0][0] - c[1])) for c in ci]}")
assert 'margin' in s
setsrc(44,s)

# cell 46: figs5 with exact ms (methods) plus code-rounded variant
s=src(46)
s=s.replace('''for rr in ["i", "ii"]:
    meds = {}
    for dt in [0.005, 0.01, 0.02, 0.04]:
        if dt == 0.01:
            f = FITS[("MM_S1", rr, "methods", "basic")]''','''# Methods widths are evaluated in seconds at every bin width (lntwp.movement_cols_exact), so that
# widths and offsets stay fixed in milliseconds; the code's widths, rounded to bins as
# TW_define_filters.m does through dt, are a variant on reach set (ii).
PCACHE = {}
for rr, width in [("i", "methods"), ("ii", "methods"), ("ii", "code")]:
    meds = {}
    for dt in [0.005, 0.01, 0.02, 0.04]:
        if dt == 0.01:
            f = FITS[("MM_S1", rr, width, "basic")]''')
s=s.replace('''            P = L.clean_raw(raw, dt)''','''            if dt not in PCACHE:
                PCACHE[dt] = L.clean_raw(raw, dt)
            P = PCACHE[dt]''')
s=s.replace('''            X, Y, SH = L.build_design(dw, units, "basic", dt=dt, reading="methods")''','''            X, Y, SH = L.build_design(dw, units, "basic", dt=dt, reading=width)
            dup = X[0].shape[1] - len({tuple(np.round(c, 10)) for c in np.vstack(X).T})''')
s=s.replace('''        print(f"reach set ({rr}) {dt * 1000:.0f} ms bins:''','''        print(f"reach set ({rr}) widths {width} {dt * 1000:.0f} ms bins:''')
s=s.replace('''        meds[dt] = np.median(r)''','''        meds[dt] = np.median(r)
        if dt != 0.01:
            print(f"   identical covariate columns: {dup}")''')
s=s.replace('''    print(f"   all above zero''','''    print(f"   ({rr}) {width}: all above zero''')
s=s.replace("del raw","del raw, PCACHE")
assert 'PCACHE[dt]' in s and 'reading=width' in s
setsrc(46,s)

# summary heading
setsrc(49,"## Summary\n\n"+src(49))

# new cells after 12
glum_check = code('''# glum against the lassoglm objective (verifier round 1, problem 8). lassoglm minimizes
# (1/N) Deviance + lambda * ((1 - alpha) / 2 * |b|^2 + alpha * |b|_1) on standardized covariates
# (Supplementary Eqns. 16 and 17); glum minimizes Deviance / (2N) + a * P, so a = lambda / 2.
# Here the objective is minimized directly (L-BFGS-B on b = b+ - b-) for three neurons of one
# training fold and compared with glum.
from scipy.optimize import minimize
from glum import GeneralizedLinearRegressor

f = FITS[("MM_S1", "ii", "methods", "basic")]
R, T, K = f["X"].shape
Xa = f["X"].reshape(R * T, K)
tr = (np.repeat(np.arange(R), T) % 2) == 1
Z = Xa[tr]; Z = (Z - Z.mean(0)) / np.where(Z.std(0) > 0, Z.std(0), 1)
lam, al = 0.05, 0.01


def objective(b0, b, y):
    eta = b0 + Z @ b; mu = np.exp(eta)
    dev = 2 * np.sum(np.where(y > 0, y * np.log(np.where(y > 0, y, 1) / mu), 0) - (y - mu))
    return dev / len(y) + lam * ((1 - al) / 2 * b @ b + al * np.abs(b).sum())


def direct(y):
    n = len(y)
    def fg(v):
        b0, bp, bm = v[0], v[1:K + 1], v[K + 1:]
        b = bp - bm; mu = np.exp(b0 + Z @ b)
        val = objective(b0, b, y)
        g = 2 * (mu - y) / n
        gb = Z.T @ g + lam * (1 - al) * b
        return val, np.concatenate([[g.sum()], gb + lam * al, -gb + lam * al])
    v0 = np.zeros(2 * K + 1); v0[0] = np.log(y.mean())
    r = minimize(fg, v0, jac=True, method="L-BFGS-B", bounds=[(None, None)] + [(0, None)] * 2 * K,
                 options=dict(maxiter=20000, ftol=1e-15, gtol=1e-10))
    return r.x[0], r.x[1:K + 1] - r.x[K + 1:]


for n in [0, 10, 30]:
    y = f["y"][tr, n]
    m = GeneralizedLinearRegressor(family="poisson", alpha=lam / 2, l1_ratio=al, fit_intercept=True,
                                   scale_predictors=False, max_iter=1000, gradient_tol=1e-9).fit(Z, y)
    d0, d = direct(y)
    print(f"neuron {n}: objective glum {objective(m.intercept_, m.coef_, y):.8f}, direct {objective(d0, d, y):.8f};"
          f" largest coefficient difference {np.abs(m.coef_ - d).max():.1e} (largest coefficient {np.abs(d).max():.2f});"
          f" zero coefficients glum {int(np.sum(m.coef_ == 0))}, direct {int(np.sum(np.abs(d) < 1e-6))}")
''')
code_lines = code('''# Lines of the paper's code at the pinned commit that the outcomes rest on (verifier round 1, section C):
# the covariates of the untuned model (model_num 10) against the comprehensive model (11), the
# untuned comparison in main.m, the bootstrap call, and the log likelihood of the stopping rule.
LNTWP = "https://raw.githubusercontent.com/pnlawlor/LNTWP/0c0bc457a9bc623f43ec5a57358a4381aa3970ac/"
src_m = {}
for fn in ["TW_define_filters.m", "process.m", "main.m", "fit_model.m", "misc/calc_LLHD.m"]:
    with fsspec.open(LNTWP + fn) as fh:
        src_m[fn] = fh.read().decode("latin-1").splitlines()


def show(fn, a, b, only=None):
    for i in range(a, b + 1):
        line = src_m[fn][i - 1]
        if only is None or any(o in line for o in only):
            print(f"{fn}:{i}: {line.rstrip()}")


show("TW_define_filters.m", 25, 34)
show("TW_define_filters.m", 1022, 1198, only=["model_num", "cov_num_in"])
show("TW_define_filters.m", 1199, 1410, only=["model_num", "cov_num_in = [4", "cov_num_in = [8"])
show("process.m", 58, 66)
show("main.m", 6, 6); show("main.m", 446, 447); show("main.m", 461, 461); show("main.m", 506, 523); show("main.m", 529, 529)
show("fit_model.m", 86, 88); show("fit_model.m", 186, 199)
print("calc_LLHD.m:"); print("\\n".join(src_m["misc/calc_LLHD.m"]))
''', tags=["claim:tab1-directional-tuning", "claim:figs6-convergence"])
C[13:13]=[glum_check, code_lines]
json.dump(nb,open(p,'w'),indent=1)
E
grep -c '"cell_type"' entries/lawlor-2018/reproduce_lawlor_2018.ipynb
```

```
52
```

**Agent calls Bash**

```bash
cd $TMPDIR && PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json,time
nb=json.load(open('entries/lawlor-2018/reproduce_lawlor_2018.ipynb'))
import numpy as np, fsspec
rng=np.random.default_rng(0)
R,T,K,N=368,61,60,48
X=rng.random((R,T,K)); 
eta=-2+X[...,:5].sum(-1,keepdims=True)*0.3
Y=rng.poisson(np.exp(eta)*np.ones(N))
FITS={("MM_S1","ii","methods","basic"):dict(X=X,y=Y.reshape(R*T,N))}
t=time.time()
exec(''.join(nb['cells'][13]['source']))
print('glum check s',time.time()-t)
exec(''.join(nb['cells'][14]['source']))
E
```

```
neuron 0: objective glum 0.81782809, direct 0.81782809; largest coefficient difference 1.4e-09 (largest coefficient 0.09); zero coefficients glum 3, direct 3
neuron 10: objective glum 0.81449842, direct 0.81449842; largest coefficient difference 2.4e-09 (largest coefficient 0.09); zero coefficients glum 1, direct 1
neuron 30: objective glum 0.83056891, direct 0.83056891; largest coefficient difference 4.4e-09 (largest coefficient 0.10); zero coefficients glum 0, direct 0
glum check s 1.96378493309021
TW_define_filters.m:25: rcos_center = round(0.2/dt); % 200 ms
TW_define_filters.m:26: basis_length = round(0.8/dt); % 800 ms
TW_define_filters.m:27: width1 = round(.03/dt); % 30 ms
TW_define_filters.m:28: width2 = round(.05/dt); % 50 ms
TW_define_filters.m:29: width3 = round(.075/dt); % 75 ms
TW_define_filters.m:30: width4 = round(.1/dt); % 100 ms
TW_define_filters.m:31: 
TW_define_filters.m:32: if model_num == 3 || model_num == 9
TW_define_filters.m:33: %     [~,rcos_basis] = rcosbasis(1:80,[20 20 20 20],[3 5 7.5 10]); % 1 = 200ms total width, 2 = 300, 3 = 400ms;
TW_define_filters.m:34:     [~,rcos_basis] = rcosbasis(1:basis_length,[rcos_center rcos_center rcos_center rcos_center],[width1 width2 width3 width4]);
TW_define_filters.m:1022: elseif model_num == 10 % ===== Model 10: Untuned =====
TW_define_filters.m:1025:     filt_struct(idx).cov_num_in = [1]; % 1 = untuned, 2 & 3 = sin and cos
TW_define_filters.m:1033:     filt_struct(idx).cov_num_in = [1]; % sin and cos
TW_define_filters.m:1041:     filt_struct(idx).cov_num_in = [1]; % sin and cos
TW_define_filters.m:1049:     filt_struct(idx).cov_num_in = [1]; % sin and cos
TW_define_filters.m:1057:     filt_struct(idx).cov_num_in = [1]; % sin and cos
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
nb=json.load(open('executed/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i in [1,12,29,46,48]:
    for o in nb['cells'][i]['outputs']:
        print(i, ''.join(o.get('text',''))[:1500])
E
```

```
1 streamed 403353201 bytes in 10 s; MD5 d3b4d1876dd7614ff380c7217809a218
checksums.md5 entry: ['d3b4d1876dd7614ff380c7217809a218  data_and_scripts.tar.gz']
MD5 matches: True

12 MM_S1 reach set (i) widths methods: 81 reaches, 47 units, basic model stopped at iteration 10 (converged False), 13 s

12 MM_S1 reach set (i) widths code: 81 reaches, 47 units, basic model stopped at iteration 10 (converged False), 24 s

12 MM_S1 reach set (ii) widths methods: 368 reaches, 48 units, basic model stopped at iteration 7 (converged True), 50 s

12 MM_S1 reach set (ii) widths code: 368 reaches, 48 units, basic model stopped at iteration 4 (converged True), 64 s

12 MT_S1 reach set (i) widths methods: 128 reaches, 38 units, basic model stopped at iteration 10 (converged False), 77 s

12 MT_S1 reach set (i) widths code: 128 reaches, 38 units, basic model stopped at iteration 10 (converged False), 90 s

12 MT_S1 reach set (ii) widths methods: 383 reaches, 38 units, basic model stopped at iteration 6 (converged True), 109 s

12 MT_S1 reach set (ii) widths code: 383 reaches, 38 units, basic model stopped at iteration 5 (converged True), 125 s
GLM fits so far: {'fits': 5292, 'warned': 2}
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
nb=json.load(open('entries/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': compile(''.join(c['source']),str(i),'exec')
print('ok')
E
date -u
```

```
ok
Mon Dec 14 00:43:22 UTC 2026
```

**Agent calls Bash**

```bash
timeout 7000 python tools/entry.py all entries/lawlor-2018 2>&1 | tail -30; date -u
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-lawlor-2018 in executed/lawlor-2018/.venv/share/jupyter/kernels/registry-lawlor-2018
0 error(s)
pass  reproduce_lawlor_2018.ipynb  (1587 s)
Mon Dec 14 01:10:08 UTC 2026
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E' > $TMPDIR/out.txt
import json
nb=json.load(open('executed/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    if i in (14,): continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o.get('output_type')=='stream')
    print('=====',i,c['metadata'].get('tags')); print(t[:6000])
E
wc -c $TMPDIR/out.txt
```

```
41996 /tmp/claude-1001/out.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out.txt"
}
```

```
1	===== 1 None
2	streamed 403353201 bytes in 11 s; MD5 d3b4d1876dd7614ff380c7217809a218
3	checksums.md5 entry: ['d3b4d1876dd7614ff380c7217809a218  data_and_scripts.tar.gz']
4	MD5 matches: True
5	
6	===== 3 ['sanity']
7	member files: [('data_and_scripts/clean_data.m', 13750), ('data_and_scripts/visualize_data.m', 26089), ('data_and_scripts/processing/reach_by_st_loc.m', 622), ('data_and_scripts/processing/remove_duplicate_neurons.m', 1613), ('data_and_scripts/processing/align_data.m', 1432), ('data_and_scripts/source_data/raw/MT_S1_raw.mat', 85569253), ('data_and_scripts/source_data/raw/MT_S3_raw.mat', 98268835), ('data_and_scripts/source_data/raw/MM_S1_raw.mat', 122368722), ('data_and_scripts/source_data/raw/MT_S2_raw.mat', 91479190), ('data_and_scripts/source_data/processed/MM_S1_processed.mat', 3723474), ('data_and_scripts/source_data/processed/MT_S3_processed.mat', 4140121), ('data_and_scripts/source_data/processed/MT_S1_processed.mat', 2739372), ('data_and_scripts/source_data/processed/MT_S2_processed.mat', 4114810)]
8	MM_S1: reaches 496 (description 496), PMd units 94 (94), M1 units 67 (67), trials 140 x 23 columns, result codes {np.float64(82.0): np.int64(140)}
9	   bin width 0.0100 to 0.0100 s; kinematics time column = timestamps (max diff 2.3e-13 s)
10	   x pos -12.0..7.7 cm, y pos -6.9..11.3 cm, speed max 35.4 cm/s, |acc| max 556 cm/s^2
11	   reach_dir -3.14..3.14 rad; reach_len 2.5..14.9 cm; spike counts per bin max 4
12	MT_S1: reaches 419 (description 419), PMd units 49 (49), M1 units 0 (0), trials 116 x 23 columns, result codes {np.float64(82.0): np.int64(116)}
13	   bin width 0.0100 to 0.0100 s; kinematics time column = timestamps (max diff 1.1e-13 s)
14	   x pos -9.7..10.0 cm, y pos -9.4..10.3 cm, speed max 40.5 cm/s, |acc| max 330 cm/s^2
15	   reach_dir -3.13..3.11 rad; reach_len 2.1..15.9 cm; spike counts per bin max 4
16	MT_S2: reaches 646 (description 646), PMd units 46 (46), M1 units 0 (0), trials 178 x 23 columns, result codes {np.float64(82.0): 
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
nb=json.load(open('entries/lawlor-2018/reproduce_lawlor_2018.ipynb'))
print(nb['nbformat'],nb['nbformat_minor'], [('id' in c) for c in nb['cells']][:5])
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and i not in (0,51):
        print('=====',i); print(''.join(c['source']))
E
```

```
4 5 [True, True, True, True, True]
===== 2
## Data check

The data description lists, per processed file, the number of reaches and of M1 and PMd units; the trial table (`block_info`) has 23 columns with result code 82 for rewarded trials; kinematics are in cm, cm/s and cm/s^2 at 10 ms. Each is checked against the values below. The clock between spikes, kinematics and the trial table is checked two ways: (1) the movement onset found from the kinematics (8 cm/s) against the trial table's own "time of movement onset" column; (2) reach direction decoded from PMd spike counts in 100 ms windows at lags around onset, against the same decoder with directions shuffled across reaches: a peak near onset shows that spikes and kinematics share a clock.
===== 6
## code-reach-set-link

The reaches and spike windows rebuilt from the dataset (the dataset's `visualize_data.m`, part 1, with 8 cm/s onset, ported in `make_data_win`) are compared with the paper's own file in its code repository, reach by reach: count, spike counts of every unit and bin, onset bin, direction and kinematics.
===== 8
**Result: the link holds.** The rebuilt reach set is the paper's: 368 reaches, 94 units, and identical spike counts, onsets, directions and kinematics for every reach, as printed above. Reach numbers in Figures 7 and 8 (1-based) therefore index the same reaches here.

## units-after-exclusion

> After excluding units below 2 spikes/s and one unit of each pair correlated above r = 0.4, 48 of 95 PMd units remain in Monkey M and 38 of 49 in Monkey T.
===== 11
**Result: reproduced.** The analysed counts are those of the paper: 48 units for Monkey M and 38 for Monkey T, printed above. Before exclusion the dataset holds 94 PMd units for MM_S1, where the paper reports 95 (so 46, not 47, are excluded); 49 for MT_S1 as in the paper. The paper's own data file in its code repository also has 94 units.

## Model fits

[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json, uuid
p='entries/lawlor-2018/reproduce_lawlor_2018.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old,new))
for c in C:
    c.setdefault('id', uuid.uuid4().hex[:8])

# figs5 print order
s=src(48)
s=s.replace('''        meds[dt] = np.median(r)
        if dt != 0.01:
            print(f"   identical covariate columns: {dup}")
''','''        meds[dt] = np.median(r)
''')
s=s.replace('''{f['y'].shape[1]} units, iterations {f['n_iter']}, median RPR2 {meds[dt]:.5f}, range {r.min():.4f} to {r.max():.4f}")''','''{f['y'].shape[1]} units, iterations {f['n_iter']}, median RPR2 {meds[dt]:.5f}, range {r.min():.4f} to {r.max():.4f}"
              + (f"; identical covariate columns {dup}" if dt != 0.01 else ""))''')
assert 'identical covariate columns {dup}' in s
setsrc(48,s)

rep(11, "- Basis widths: the Methods' widths (main, as the claims file's header directs) and the code's widths (variant); see `movement_widths` and `sh_basis`.",
 "- Basis widths: the Methods' widths (main, as the claims file's header directs: half-maximum widths of exactly 75, 100, 150 and 200 ms, evaluated in seconds at the bin times, `movement_cols_exact`) and the code's widths (variant, rounded to whole bins as `TW_define_filters.m` does, so that its \"150 ms\" filter is 160 ms wide at 10 ms); see `movement_widths` and `sh_basis`.")
rep(11, "- Untuned model: the comprehensive model without its 40 direction-tuned columns (the claims file's wording) and the code's model_num 10, which also leaves out velocity and acceleration (variant).",
 "- Untuned model: the code's model_num 10, which the criterion names (untuned responses and speed; it also leaves out velocity and acceleration, as the code printed below shows), and the comprehensive model without its 40 direction-tuned columns, as the criterion describes it. The two disagree; see tab1-directional-tuning.\n\nBelow the fits, two checks: `glum` against the `lassoglm` objective, and the lines of the paper's code that the untuned model and the stopping rule rest on.")

rep(18, src(18).split("\n\n## tab1")[0],
"**Result: partially reproduced.** On the paper's reach set (ii), time warping significantly improves more than half of the neurons in Monkey T (24 of 38 under either significance reading; 24 to 25 over the seeds) and, under reading (b), in Monkey M (25 of 48; 24 of 48, exactly half, under reading (a)). Both counts are below the paper's 28 and outside its tolerance (25.2 to 30.8) under every reading: Monkey M gives 24 to 26 (a) and 25 to 27 (b) over the seeds, so it enters the tolerance under some seeds, but Monkey T gives at most 25, so no seed puts both counts inside. Under reach set (i) only 7 of 47 and 14 of 38 neurons are significant. The code's basis widths give 24 and 22.")
rep(20, src(20).split("\n\n## tab1")[0],
"**Result: partially reproduced.** On reach set (ii) the medians are 0.0060301 for Monkey M, above the tolerance (0.00468 to 0.00572) by 3.1e-4, and 0.0067330 for Monkey T, above its tolerance (0.0054 to 0.0066) by 1.3e-4; both are above zero. The code's widths give 0.0053099 (inside) and 0.0076645 (outside). On reach set (i) Monkey M's median is 0.0010708 (outside) and Monkey T's 0.0057551 (inside).")
rep(22, src(22).split("\n\n## fig7")[0],
"**Result: partially reproduced.** Shuffled warps make predictions worse than no warp in every reading and seed: all medians are below zero. On reach set (ii), with 45 degree bins centred on multiples of 45 degrees (grouping a), Monkey T's median (-0.00754) and both counts under significance reading (a) (0 and 0) match the paper, but Monkey M's median (-0.00862) is less negative than the paper's -0.0099 and outside its tolerance (-0.01089 to -0.00891); over the five seeds it is -0.00765 to -0.00869, never inside. With edges at multiples of 45 degrees (grouping b) the medians are -0.00817 and -0.00593, and with the code's 22.5 degree bins -0.00823 and -0.00614. On reach set (i), under the claim's seed, no grouping puts both medians inside (grouping a -0.00861 and -0.00902, grouping b -0.00908 and -0.00934), but under seed + 2000 groupings a (-0.01013, -0.00786; counts 3 and 0) and b (-0.01078, -0.00753; counts 2 and 1) meet every condition, so the outcome depends on the seed on reach set (i). Under significance reading (b) many neurons count as significant because their intervals lie below zero (27 to 37 on reach set (ii)).")
rep(24, src(24).split("\n\n## fig8")[0],
"**Result: reproduced.** On the paper's reach set, the time-warp corrected predictions have a higher held-out log likelihood than the LNP's in 247 of 368 reaches (0.67; code widths 242), more than half. In the redrawn example reaches the corrected population prediction moves 6.3 bins later with little change of spread (ratio 1.07) in reach 154 (a shift, as Fig. 7A), moves 4.4 bins later and spreads by a factor 1.22 in reach 315 (a stretch, as Fig. 7B), and narrows by a factor 0.92 in reach 276 (briefer, as Fig. 7C); reach 28 changes least in log likelihood (+0.8, against -2.7 to +24.1 for the other three). On reach set (i), which has 81 reaches, the count is 46 of 81 (0.57). The per-reach count is the reader's addition to the paper's judgement by eye.")
rep(26, src(26).split("\n\n## figs3")[0],
"**Result: not reproduced.** Reach 154 has more horizontal steps in its first half than its second (17 against 11), and reach 315 has an interior run where horizontal steps exceed up-2 steps by 25, but reach 28 has the smallest share of diagonal steps of the four (0.033, against 0.067 for reaches 154 and 276), not the largest, so the criterion fails with the Methods' widths. With the code's widths (a variant) all three conditions hold, reach 28 tying with reach 276 (0.133). The paths follow the high-likelihood regions (mean z-scored log likelihood on the path 0.62 to 0.95). The criterion's tests discriminate little: the paths alternate horizontal and up-2 steps (median diagonal share 0.07 over all reaches), every reach has an interior run with an excess of at least 3, and 0.40 of reaches have more horizontal steps in their first half. Measured by its distance from the diagonal, which the criterion does not use, reach 28's path is among the most diagonal: mean |tau - t| 1.56 bins (10th smallest of 368; median 3.12), largest 5 bins (median 8), slope 1.026, against 6.56 and 6.90 bins for reaches 154 and 315. Whether the diagonal-step share is the right reading of \"relatively diagonal\" is asked of a reader (questions/lawlor-2018.yaml).")
rep(30, src(30).split("\n\n## Comprehensive")[0],
"**Result: reproduced.** For Monkey M on the paper's reach set, the basic model stops at iteration 5, inside 4.5 to 11, and the mean training log likelihood rises at every iteration (-0.177680, -0.176623, -0.176565, -0.176529, -0.176520); the claims file's rule applied to the training log likelihood also stops at iteration 5. The held-out log likelihood, which the code's rule uses (`LLHD_mean`, from `calc_LLHD` on the held-out predictions, printed in the code cell above), dips once by 1.5e-5. With the code's widths the fit stops at iteration 4, below the range. On reach set (i) the Monkey M fit hits the cap of 10 iterations without converging. This outcome changed from the first run, where the Methods' 150 ms filter was built 160 ms wide: that fit stopped at iteration 7 with a training dip of 1.5e-6.")
rep(33, src(33).split("\n\n## tab1")[0],
"**Result: reproduced** under the reading of Monkey T (basic model, reach set (ii): mean 1.000, s.d. 0.091), and of both monkeys pooled (1.000 and 0.098, inside the tolerance 0.081 to 0.099). For Monkey M, the code's default file, the s.d. is 0.103, outside it. The comprehensive model gives the same (Monkey T 1.001 and 0.093). The distribution is skewed to the right (skew 0.83 to 1.03, excess kurtosis 3.8 to 6.1 on reach set (ii)), so \"nearly normal\" holds loosely. Reach set (i) gives s.d. 0.111 to 0.135.")
rep(35, src(35).split("\n\n## tab1")[0],
"**Result: partially reproduced.** Time warping still improves the comprehensive model, with medians of 0.0033494 (Monkey M) and 0.0054887 (Monkey T) on reach set (ii), both above zero, but both outside their tolerances (0.00369 to 0.00451 and 0.00423 to 0.00517). Monkey M's count is 18 under reading (a) (paper 23, tolerance 20.7 to 25.3; 18 to 19 over the seeds) and Monkey T's 23 (paper 20, tolerance 18 to 22; 21 to 23 over the seeds). The code's widths give 0.0032472 and 0.0062395, with 20 and 20 neurons significant. On reach set (i) the Monkey M median is about zero (-0.0000019).")
rep(37, src(37).split("\n\n## tab1")[0],
"**Result: partially reproduced.** On reach set (ii) the medians match the paper (Monkey M 0.0130070, Monkey T 0.0134859; paper 0.013 for both) and Monkey M's count matches (40 of 48), but Monkey T's count is 30 of 38 (30 to 31 over the seeds), below the paper's 36 and outside the tolerance (32.4 to 39.6). The code's widths give 39 (a) or 40 (b) and 32. Reach set (i) gives lower medians and counts (0.0095923 and 0.0122284; 24 and 29).")
rep(37, "Main: untuned = comprehensive without the 40 tuned columns; variant: the code's model_num 10 (reach set (ii) only).",
 "Two untuned models: the code's model_num 10, which the criterion names (`tuning_code`, reach set (ii) only), and the comprehensive model without the 40 tuned columns, as the criterion describes it (`tuning`). The code lines printed after the model fits show that model_num 10 keeps only the untuned filters and speed (`cov_num_in = [8]`), where the comprehensive model has velocity, acceleration and speed (`[4 5 6 7 8]`).")
rep(39, src(39).split("\n\n## tab1")[0],
"**Result: partially reproduced, under the code's untuned model (an assumption; see the record).** With the code's model_num 10 as the untuned model, directional tuning has medians of 0.0102966 (Monkey M, outside 0.00774 to 0.00946) and 0.0135683 (Monkey T, inside 0.0117 to 0.0143), with 30 and 29 neurons significant under reading (a), both inside the count tolerances. Because model_num 10 also leaves out velocity and acceleration, this effect includes their loss. With the untuned model as the claims file describes it (the comprehensive model without its 40 tuned columns), the effect is much smaller: 0.0011800 and 0.0019250, with 13 and 17 neurons significant, and negative on reach set (i). The code's widths with model_num 10 give 0.0089751 and 0.0118844, both inside, with 29 and 29 (a) or 30 and 30 (b) neurons, so all four values are inside under reading (b) with that variant. The criterion names both models; the contradiction is asked of a reader (questions/lawlor-2018.yaml).")
rep(41, src(41).split("\n\n## prior")[0],
"**Result: reproduced, under the code's untuned model (an assumption).** With the directional tuning medians of model_num 10, on the paper's reach set the comprehensive time-warp effect (0.00335 and 0.00549) is below both the spike-history (0.01301 and 0.01349) and the tuning effects (0.01030 and 0.01357) and more than a tenth of each, and it is 44% (Monkey M) and 18% (Monkey T) lower than in the basic model, under half; the code's widths give the same (39% and 19%). With the untuned model as the claims file describes it, the tuning effect (0.00118 and 0.00192) is smaller than the time-warp effect, and the claim fails.")
rep(43, src(43).split("\n\n## lambda")[0],
"**Result: reproduced** under reading (b): on the paper's reach set the summed held-out log likelihood is highest for the uniform prior (-192284.1 against -192440.4 for 2:1:1 and -193011.5 for 3:1:1). Reading (a), the median pseudo-R2, prefers 2:1:1 (0.04810 against 0.04648). On reach set (i) both readings prefer 2:1:1. The result rests on one fit per prior and on reading (b).")
rep(45, src(45).split("\n\n## figs4")[0],
"**Result: not reproduced.** On the paper's reach set the median pseudo-R2 of the LNP is 78% (lambda 0.0005), 92% (0.005) and 49% (0.5) of its value at 0.05, so it falls by half at 0.5, outside the reader's 25% band; the mean falls to 63%. Below 0.05 the performance changes less (within 22%). Reach set (i) is more sensitive (from -55% to 66%). The grid and the 25% threshold are the reader's choices.")
rep(47, src(47).split("\n\n## figs5")[0],
"**Result: reproduced** on the paper's reach set (ii): the medians are above zero at all four thresholds (0.0044233, 0.0060301, 0.0070387 and 0.0098562 at 6, 8, 10 and 12 cm/s), the 6 cm/s median lies inside the 95% interval of the 8 cm/s median (0.0036528 to 0.0088409; 7.7e-4 to 8.5e-4 above its lower bound over the five seeds), and the 10 and 12 cm/s medians are above the 8 cm/s median. On reach set (i) the 6 cm/s median is negative (-0.0010280).")
rep(47, "> The time-warp effect size is reasonably consistent across time bins of 5, 10, 20 and 40 ms.",
 "> The time-warp effect size is reasonably consistent across time bins of 5, 10, 20 and 40 ms.\n\nWith the Methods' widths the basis functions are evaluated in seconds, so widths and offsets are the same in milliseconds at every bin width; the code's widths are rounded to whole bins, as `TW_define_filters.m` does through `dt`, and are a variant.")
rep(49, src(49).split("\n\n## Simulation")[0],
"**Result: reproduced** on the paper's reach set (ii): with the Methods' widths fixed in milliseconds, the medians are 0.00564, 0.00603, 0.00900 and 0.00835 at 5, 10, 20 and 40 ms bins, all above zero, at 0.94 to 1.49 times the 10 ms median, inside the factor of two. With the code's widths rounded to bins (15 identical covariate columns at 40 ms) they are 0.00550, 0.00531, 0.00957 and 0.00858 (ratios 1.04 to 1.80). The port of `clean_data.m` reproduces the processed file at 10 ms (496 reaches, identical spike counts). Under reach set (i) the single-peak rule keeps only 20 reaches at 5 ms and the medians change sign (-0.00932 to 0.00799).")
json.dump(nb,open(p,'w'),indent=1, ensure_ascii=False)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
p='entries/lawlor-2018/reproduce_lawlor_2018.ipynb'
nb=json.load(open(p))
C=nb['cells']
s=''.join(C[51]['source'])
assert s.startswith('## Summary')
new='''## Summary

| Claim | Outcome |
|---|---|
| code-reach-set-link | reproduced: the rebuilt reaches are the paper's (368, identical) |
| units-after-exclusion | reproduced: 48 and 38 units (MM_S1 holds 94 units, the paper says 95) |
| fig7-single-reach-corrections | reproduced: corrected predictions better in 247 of 368 reaches |
| fig8-warp-paths | not reproduced: reach 28 does not have the largest diagonal-step share (asked of a reader) |
| fig9-basic-sig-neurons | partially reproduced: 24 to 25 of 48 and 24 of 38, paper 28 and 28 |
| tab1-basic-time-warp-median | partially reproduced: 0.0060 and 0.0067, paper 0.0052 and 0.0060 |
| tab1-shuffle-control | partially reproduced: all medians negative; Monkey M -0.0086, paper -0.0099 (seed sensitive on reach set (i)) |
| tab1-comprehensive-time-warp | partially reproduced: 0.0033 and 0.0055, paper 0.0041 and 0.0047 |
| tab1-spike-history | partially reproduced: medians match; Monkey T count 30, paper 36 |
| tab1-directional-tuning | partially reproduced (assumed): 0.0103 and 0.0136, paper 0.0086 and 0.013 |
| tab1-effect-ordering | reproduced (assumed) |
| prior-selection | reproduced (summed log likelihood) |
| lambda-insensitivity | not reproduced: median falls by half at lambda 0.5 |
| figs3-gain | reproduced for Monkey T (mean 1.00, s.d. 0.091) |
| figs4-speed-threshold | reproduced |
| figs5-bin-duration | reproduced |
| figs6-convergence | reproduced: stops at iteration 5, training log likelihood rises at every step |
| figs1 and figs2 simulation claims (4) | blocked: not runnable (Matlab simulations, data not deposited) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The paper's Matlab code is ported to Python; `lassoglm` is replaced by `glum` with the same objective, which a direct minimization of that objective matches on three neurons (objectives equal to 8 digits). The main analysis uses the basis widths of the Methods, as the claims file directs, evaluated exactly in milliseconds; the code's widths, rounded to whole bins, are shown as a variant. Two reach sets are run for every claim: the Methods' exclusions read literally (reach set (i), 81 reaches for Monkey M) and the dataset's `visualize_data.m` rules (reach set (ii)), which give exactly the reaches of the paper's own file. For directional tuning the untuned model of the code (model_num 10, which also leaves out velocity and acceleration) and the claims file's description (only the 40 tuned columns left out) give very different effects; the outcome rests on the code's model, an assumption. Several values lie close to their tolerances, and the outcomes of the median claims move with small method details: correcting the Methods' 150 ms filter, built 160 ms wide in the first run, moved the Monkey M basic median from 0.00571 to 0.00603 and the stopping iteration from 7 to 5.

**What was found about the dataset.** The processed files match the data description (reach and unit counts, 10 ms bins, columns) and are rebuilt exactly from the raw file by a port of the dataset's own `clean_data.m`; the MM reach windows are identical to the paper's own file. MM_S1 holds 94 PMd units where the paper reports 95. Several units in a session share most of their spikes (MT_S1 units 19 to 22, r 0.78 to 0.83), which the paper removes as crosstalk duplicates but the description does not mention. `reach_st` is described as the time the reach started but holds the corrected cue time. The raw files hold fields the description does not list.
'''
C[51]['source']=new.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1, ensure_ascii=False)
E
date -u
```

```
Mon Dec 14 01:12:12 UTC 2026
```

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E'
import json
p='entries/lawlor-2018/reproduce_lawlor_2018.ipynb'
nb=json.load(open(p))
C=nb['cells']
def rep(i, old, new):
    s=''.join(C[i]['source']); assert old in s, (i, old[:60]); C[i]['source']=s.replace(old,new).splitlines(keepends=True)
rep(30," This outcome changed from the first run, where the Methods' 150 ms filter was built 160 ms wide: that fit stopped at iteration 7 with a training dip of 1.5e-6."," The outcome changed from the first run of this attempt (not run here), in which the Methods' 150 ms filter was built 160 ms wide and the training log likelihood dipped once.")
rep(51,"Several values lie close to their tolerances, and the outcomes of the median claims move with small method details: correcting the Methods' 150 ms filter, built 160 ms wide in the first run, moved the Monkey M basic median from 0.00571 to 0.00603 and the stopping iteration from 7 to 5.","Several values lie close to their tolerances (printed at full precision in their sections), so small method details can move them across: the first run of this attempt (not run here) built the Methods' 150 ms filter 160 ms wide, and its values differed.")
json.dump(nb,open(p,'w'),indent=1, ensure_ascii=False)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat entries/lawlor-2018/README.md
```

```
# Lawlor, Perich, Miller & Kording (2018) from CRCNS pmd-1

Tests the findings of [Lawlor et al. (2018)](https://doi.org/10.1007/s10827-018-0696-6), which models
PMd spiking during sequential reaching with a Linear-Nonlinear-Poisson model whose predictions are
time-warped reach by reach (dynamic time warping), on [CRCNS pmd-1](https://doi.org/10.6080/K0FT8J72),
the paper's own deposit: two monkeys (MM, MT), PMd units, reach-aligned and raw files.

| Claim | Outcome |
|---|---|
| The reaches rebuilt from the dataset are the paper's (link) | Reproduced |
| 48 and 38 units remain after exclusions | Reproduced |
| Time-warp corrections fit single reaches better (Fig. 7) | Reproduced |
| Shapes of the warp paths of the example reaches (Fig. 8) | Not reproduced |
| Time warping significantly improves 28 of 48 and 28 of 38 neurons | Partially reproduced |
| Median time-warp effect, basic model (Table 1) | Partially reproduced |
| Shuffled warps make predictions worse (Table 1) | Partially reproduced |
| Time-warp effect in the comprehensive model (Table 1) | Partially reproduced |
| Spike-history effect (Table 1) | Partially reproduced |
| Directional-tuning effect (Table 1) | Partially reproduced (assumed) |
| Ordering of the effects (Table 1) | Reproduced (assumed) |
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/lawlor-2018 && python3 - <<'E'
p='README.md'; s=open(p).read()
s=s.replace("| The alternating fit converges in 5 to 10 iterations (Fig. S6) | Partially reproduced |","| The alternating fit converges in 5 to 10 iterations (Fig. S6) | Reproduced |")
s=s.replace("""The basis widths follow the
Methods, as the claims file directs, with the code's widths shown as a variant.""","""The basis widths follow the
Methods, as the claims file directs, kept exactly in milliseconds, with the code's widths (rounded
to whole bins) shown as a variant. `glum` is checked against a direct minimization of the
`lassoglm` objective.""")
s=s.replace("It takes about twenty minutes; it streams the\n  dataset's 385 MB archive once and fits about 37,000 GLMs.","It takes about twenty-five minutes; it streams the\n  dataset's 385 MB archive once and fits about 37,000 GLMs.")
open(p,'w').write(s)
E
grep -n "Reproduced |$\|twenty" README.md | head -3; sed -i 's/runtime_minutes: 20/runtime_minutes: 27/' entry.yaml
```

```
10:| The reaches rebuilt from the dataset are the paper's (link) | Reproduced |
11:| 48 and 38 units remain after exclusions | Reproduced |
12:| Time-warp corrections fit single reaches better (Fig. 7) | Reproduced |
```

**Agent calls Bash**

```bash
cd  && timeout 7000 python tools/entry.py all entries/lawlor-2018 2>&1 | grep -v Warning | tail -5; date -u
```

```
Installed kernelspec registry-lawlor-2018 in executed/lawlor-2018/.venv/share/jupyter/kernels/registry-lawlor-2018
0 error(s)
pass  reproduce_lawlor_2018.ipynb  (1534 s)
Mon Dec 14 01:38:19 UTC 2026
```

**Agent**

Run finished. Now I'll check that the new outputs match the first revised run.

**Agent calls Bash**

```bash
PY=executed/lawlor-2018/.venv/bin/python; $PY - <<'E' > $TMPDIR/out2.txt
import json
nb=json.load(open('executed/lawlor-2018/reproduce_lawlor_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i==14: continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o.get('output_type')=='stream')
    print('=====',i,c['metadata'].get('tags')); print(t[:6000])
E
diff <(grep -v " s$\|run time\| s)$\|streamed\|^=====" $TMPDIR/out.txt) <(grep -v " s$\|run time\| s)$\|streamed\|^=====" $TMPDIR/out2.txt)
```

```
266,267c266
<    identical covariate columns: 0
< reach set (i) widths methods 5 ms bins: 20 reaches, 48 units, iterations 6, median RPR2 -0.00932, range -0.0710 to 0.0685
---
> reach set (i) widths methods 5 ms bins: 20 reaches, 48 units, iterations 6, median RPR2 -0.00932, range -0.0710 to 0.0685; identical covariate columns 0
269,272c268,269
<    identical covariate columns: 0
< reach set (i) widths methods 20 ms bins: 314 reaches, 46 units, iterations 5, median RPR2 0.00799, range -0.0182 to 0.0434
<    identical covariate columns: 0
< reach set (i) widths methods 40 ms bins: 347 reaches, 46 units, iterations 3, median RPR2 0.00655, range -0.0178 to 0.0462
---
> reach set (i) widths methods 20 ms bins: 314 reaches, 46 units, iterations 5, median RPR2 0.00799, range -0.0182 to 0.0434; identical covariate columns 0
> reach set (i) widths methods 40 ms bins: 347 reaches, 46 units, iterations 3, median RPR2 0.00655, range -0.0178 to 0.0462; identical covariate columns 0
274,275c271
<    identical covariate columns: 0
< reach set (ii) widths methods 5 ms bins: 368 reaches, 49 units, iterations 4, median RPR2 0.00564, range -0.0031 to 0.0365
---
> reach set (ii) widths methods 5 ms bins: 368 reaches, 49 units, iterations 4, median RPR2 0.00564, range -0.0031 to 0.0365; identical covariate columns 0
277,280c273,274
<    identical covariate columns: 0
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h "^dataset:" questions/*.yaml | sort | uniq -c | sort -rn | head; ls schemas/; grep -rn "questions" tools/entry.py | head -5
```

```
1 dataset: zenodo:3924718
      1 dataset: physionet:tappy
      1 dataset: physionet:culm
      1 dataset: dandi:001865
      1 dataset: dandi:001635
      1 dataset: dandi:001619
      1 dataset: dandi:001454
      1 dataset: dandi:001205
      1 dataset: dandi:000575
      1 dataset: dandi:000296
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Write**

```json
{
 "file_path": "questions/lawlor-2018.yaml",
 "content": "# Questions from attempt lawlor-2018-01 (author revision after verifier round 1, 2026-12-14) about\n# the claims file claims/lawlor-2018.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported. The attempt applied the criteria as written.\ndataset: crcns:pmd-1\npaper: doi:10.1007/s10827-018-0696-6\nquestions:\n- claim: tab1-directional-tuning\n  asked: 2026-12-14\n  question: The criterion says the untuned comprehensive model is \"model_num 10, the 40 direction-tuned\n    covariates left out\". In the code at the pinned commit these are two different models. Model 10 in\n    TW_define_filters.m keeps the 20 untuned movement filters and filters only covariate 8 (speed),\n    while the comprehensive model 11 filters covariates 4 to 8 (x and y velocity, x and y acceleration\n    and speed), so model 10 leaves out velocity and acceleration as well as the tuned covariates.\n    Which does the paper mean by the directional tuning effect, the code's model 10 or the comprehensive\n    model with only the 40 tuned covariates left out? The claim tab1-effect-ordering uses the same medians.\n  passage: Results, PMd recordings from monkeys during a reaching task, paragraph 10, on the comprehensive\n    model, \"we computed the predictive power lost by leaving it out\"; Table 1, row Comprehensive, Directional\n    tuning. Code, TW_define_filters.m lines 1022 to 1198 (model_num 10, cov_num_in [1] and [8]) and lines\n    1382 and 1389 (model_num 11, cov_num_in [4 5 6 7 8]); process.m lines 58 to 66; main.m lines 447 and\n    461 (do_untuned_model).\n  why: The two models give effects about seven times apart. On the paper's reach set with the Methods'\n    widths, model 10 gives medians of 0.0103 (Monkey M) and 0.0136 (Monkey T) with 30 and 29 neurons\n    significant, close to Table 1, and the time-warp effect is below the tuning effect, so tab1-effect-ordering\n    holds. Leaving out only the 40 tuned covariates gives 0.0012 and 0.0019 with 13 and 17 neurons, and\n    tab1-effect-ordering fails. The attempt adopts model 10 as an assumption.\n- claim: fig8-warp-paths\n  asked: 2026-12-14\n  question: The criterion reads \"a reach needing little correction (reach 28) as a relatively diagonal\n    path\" as reach 28 having the largest share of diagonal steps (tau + 1) of the four example reaches.\n    Under the uniform prior the inferred paths mostly alternate horizontal and up-2 steps, so a path\n    can stay close to the diagonal with few diagonal steps. Should \"relatively diagonal\" be read as\n    closeness of the path to the diagonal (for example the mean or largest |tau - t|), as Figure 8D\n    shows it, and not as the share of diagonal steps?\n  passage: Results, PMd recordings from monkeys during a reaching task, paragraph 7, and the legend\n    of Figure 8 (reach 28, little correction); Methods, DTW Priors (steps of 0, 1 or 2 bins).\n  why: Reach 28 has the smallest diagonal-step share of the four (0.033, against 0.067 for reaches 154\n    and 276), so the claim is not reproduced as written. Measured by distance from the diagonal, reach\n    28's path is among the most diagonal of all 368 reaches (mean |tau - t| 1.56 bins, 10th smallest;\n    largest 5 bins against a median of 8; slope 1.026), and the closest of the four examples, which\n    would make the claim reproduced. The verifier also found that the criterion's other two tests\n    discriminate little (every reach passes the stretch test and 0.40 of reaches pass the shift test).\n"
}
```

```
File created successfully at: questions/lawlor-2018.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -n 1,30p attempts/lawlor-2018-01.yaml | head -5; grep -n "width\|^  [a-z]" attempts/adams-2017-01.yaml | head -5; python3 -c "import yaml;print(yaml.__version__)"
```

```
schema_version: 3
id: lawlor-2018-01
datasets:
- archive: crcns
  id: pmd-1
5:  id: tappy
6:  version: 1.0.0
7:  doi: 10.13026/c2k08d
8:  relation: primary
13:  kind: agent
6.0.4
```

**Agent calls Bash**

```bash
cat > $TMPDIR/upd.py <<'E'
import yaml
p='attempts/lawlor-2018-01.yaml'
A=yaml.safe_load(open(p))
O={o['claim']:o for o in A['outcomes']}

OLD_W=("Basis widths follow the Methods (half-maximum widths 75, 100, 150 and 200 ms; spike history widths "
 "30, 40, 80, 140 and 270 ms centred at 10, 30, 40, 70 and 120 ms), as the claims file's header directs; "
 "the code's widths (60, 100, 150, 200 ms; getBasis spike history) are a variant.")
NEW_W=("Basis widths follow the Methods (half-maximum widths of exactly 75, 100, 150 and 200 ms, evaluated "
 "in seconds at the bin times; spike history widths 30, 40, 80, 140 and 270 ms centred at 10, 30, 40, 70 "
 "and 120 ms), as the claims file's header directs (Methods, LNP Basic and Comprehensive models, "
 "'widths = {75,100,150,200} ms'). The code's widths, rounded to whole bins (half-maximum 60, 100, 160 "
 "and 200 ms at 10 ms; getBasis spike history), are a variant. The first run of this attempt rounded "
 "the Methods' 150 ms width to 160 ms; corrected after verifier round 1.")
OLD_G=("lassoglm is replaced by glum with the same objective, (1/N) Deviance + lambda P_alpha (Supplementary "
 "Eqns. 16 and 17), alpha 0.01 and lambda 0.05; 12 of 37430 fits warned of slow convergence.")
NEW_G=("lassoglm is replaced by glum with the same objective, (1/N) Deviance + lambda P_alpha (Supplementary "
 "Eqns. 16 and 17), alpha 0.01 and lambda 0.05; a direct minimization of that objective matches glum on "
 "three neurons (objectives equal to 8 digits, coefficients within 7.3e-8); 8 of 35652 fits warned of "
 "slow convergence.")
for o in A['outcomes']:
    d=o.get('deviations') or []
    o_d=[]
    for x in d:
        x=' '.join(x.split())
        x=x.replace(' '.join(OLD_W.split()),NEW_W).replace(' '.join(OLD_G.split()),NEW_G)
        o_d.append(x)
    if d: o['deviations']=o_d
def notes(c,s): O[c]['notes']=' '.join(s.split())

notes('fig7-single-reach-corrections', """Reach set (ii), Methods widths, Monkey M, 48 units, the LNP+DTW predictions have the higher
 held-out log likelihood in 247 of 368 reaches (0.67; median gain 2.33 per reach); code widths 242 of 368. In the redrawn
 example reaches (directions 2 to 41 degrees) the population prediction moves 6.3 bins later with spread ratio 1.07 in
 reach 154 (shift, Fig. 7A), 4.4 bins later with spread ratio 1.22 in reach 315 (stretch, Fig. 7B), and narrows (ratio
 0.92) in reach 276 (briefer, Fig. 7C); reach 28 has the smallest log-likelihood change (+0.8, against -2.7 to +24.1).
 Reach set (i) gives 46 of 81 reaches (0.57). The per-reach count is the reader's addition to the paper's judgement by eye.""")
notes('fig8-warp-paths', """Neuron fold 1, last iteration, Monkey M, reach set (ii), Methods widths. Reach 154 has 17 horizontal
 steps in its first half against 11 in its second (holds); reach 315 has an interior run where horizontal steps exceed
 up-2 steps by 25 (holds); reach 28 has the smallest diagonal share of the four (0.033 against 0.067 for reaches 154 and
 276), not the largest (fails). With the code's widths (a variant) all three hold, reach 28 tying with reach 276 at 0.133.
 The paths follow high-likelihood regions (mean z-scored log likelihood on the path 0.62 to 0.95). The tests discriminate
 little, as the paths mostly alternate horizontal and up-2 steps (median diagonal share 0.07); every reach passes the
 stretch test and 0.40 pass the shift test. By distance from the diagonal, which the criterion does not use, reach 28 is
 among the most diagonal paths, mean |tau - t| 1.56 bins (10th smallest of 368, median 3.12), largest 5 bins (median 8),
 slope 1.026, against 6.56 and 6.90 bins for reaches 154 and 315. Whether the diagonal-step share is the right reading of
 'relatively diagonal' is asked of a reader (questions/lawlor-2018.yaml). Not run on reach set (i), where the paper's
 reach numbers do not apply.""")
O['fig9-basic-sig-neurons']['measured']=[24,24]
notes('fig9-basic-sig-neurons', """Reach set (ii), Methods widths. Monkey M 24 of 48 significant under reading (a) (interval above
 zero), 25 under (b); Monkey T 24 of 38 under both. Over the five seeds (claim seed plus 0 to 4000) Monkey M gives 24 to
 26 (a) and 25 to 27 (b), Monkey T 24 to 25, so Monkey T never reaches the tolerance (25.2 to 30.8) and no seed meets the
 criterion. More than half the neurons are significant in Monkey T and, under (b), in Monkey M, but no reading puts both
 counts within 28 +/- 2.8; the effect is present at a lower count. Reach set (i) gives 7 of 47 and 14 of 38. Code widths
 give 24 and 22. One Monkey M neuron has an interval wholly below zero.""")
O['tab1-basic-time-warp-median']['measured']=[0.00603,0.00673]
notes('tab1-basic-time-warp-median', """Reach set (ii), Methods widths, Monkey M 0.0060301 (above 0.00468 to 0.00572 by 3.1e-4),
 Monkey T 0.0067330 (above 0.0054 to 0.0066 by 1.3e-4); both above zero, so the criterion's partial clause applies. Code
 widths 0.0053099 (inside) and 0.0076645. Reach set (i), Monkey M 0.0010708, Monkey T 0.0057551 (inside). No reading
 puts both inside.""")
O['tab1-shuffle-control']['measured']=[-0.00862,-0.00754,0,0]
O['tab1-shuffle-control']['seed_sensitive']=True
notes('tab1-shuffle-control', """Every reading and seed gives negative medians. Reach set (ii), grouping (a) (bins centred on
 multiples of 45 degrees), Monkey M -0.00862 (outside -0.01089 to -0.00891), Monkey T -0.00754 (inside), significant under
 reading (a) 0 and 0 (inside). Grouping (b), -0.00817 and -0.00593; the code's 22.5 degree bins, -0.00823 and -0.00614.
 Over the seeds (claim seed plus 0 to 4000, for the permutation and the bootstrap) reach set (ii) grouping (a) gives Monkey
 M -0.00869 to -0.00765, never inside. Reach set (i), under the claim's seed, grouping (a) -0.00861 and -0.00902, (b)
 -0.00908 and -0.00934, code bins -0.01064 and -0.00227, none with both inside; under seed plus 2000, grouping (a) gives
 -0.01013 and -0.00786 with counts 3 and 0, and grouping (b) -0.01078 and -0.00753 with counts 2 and 1, which meet every
 condition, so the outcome is seed sensitive on reach set (i). Under significance reading (b) 27 to 37 neurons count as
 significant on reach set (ii) because their intervals lie below zero.""")
O['tab1-comprehensive-time-warp']['measured']=[0.00335,0.00549,18,23]
notes('tab1-comprehensive-time-warp', """Reach set (ii), Methods widths, medians Monkey M 0.0033494 (outside 0.00369 to 0.00451)
 and Monkey T 0.0054887 (outside 0.00423 to 0.00517); significant under reading (a) 18 of 48 (outside 23 +/- 2.3; 18 to 19
 over the seeds) and 23 of 38 (outside 20 +/- 2; 21 to 23 over the seeds); both medians above zero, so the partial clause
 applies. Code widths 0.0032472 and 0.0062395, 20 and 20 significant. Reach set (i), -0.0000019 and 0.0023601.""")
O['tab1-spike-history']['measured']=[0.01301,0.01349,40,30]
notes('tab1-spike-history', """Reach set (ii), Methods widths, medians 0.0130070 (Monkey M) and 0.0134859 (Monkey T), both inside
 0.013 +/- 0.0013; significant 40 of 48 (inside) and 30 of 38 (outside 36 +/- 3.6; 30 to 31 over the seeds). The criterion
 needs all four, so it is not met; three of four values match. Code widths give 39 (a) or 40 (b) and 32. Reach set (i),
 0.0095923 and 0.0122284, 24 and 29 significant.""")
O['tab1-directional-tuning']['measured']=[0.0103,0.01357,30,29]
notes('tab1-directional-tuning', """Two readings of the untuned model give very different effects. With the code's model_num 10
 (untuned responses and speed, no velocity or acceleration; TW_define_filters.m, printed in the notebook), which the criterion
 names, reach set (ii), Methods widths, medians 0.0102966 (outside 0.0086 +/- 0.00086) and 0.0135683 (inside 0.013 +/-
 0.0013), significant 30 of 48 and 29 of 38 under reading (a) (both inside); the effect is present, the Monkey M median is
 20% high. Because model_num 10 also leaves out velocity and acceleration, this effect includes their loss. Code widths with
 model_num 10, 0.0089751 and 0.0118844 (both inside), 29 and 29 under (a), 30 and 30 under (b) (all four inside under (b)).
 With the untuned model as the criterion describes it (the comprehensive model without the 40 tuned columns), 0.0011800 and
 0.0019250, 13 and 17 significant, and negative medians on reach set (i). The outcome rests on the model_num 10 reading
 (assumed). The criterion's two descriptions of the untuned model disagree; this is asked of a reader in
 questions/lawlor-2018.yaml. Question for the paper's authors, was Table 1's directional tuning effect computed against
 model_num 10 as coded, which also leaves out velocity and acceleration, or against the comprehensive model with only the
 tuned covariates left out, as the Results' 'predictive power lost by leaving it out' reads?""")
notes('tab1-effect-ordering', """With the directional tuning medians of model_num 10, reach set (ii), Methods widths, Monkey M
 time warp (comprehensive) 0.00335 against spike history 0.01301 and tuning 0.01030; Monkey T 0.00549 against 0.01349 and
 0.01357. Time warp is below both and more than a tenth of each, and 44% (Monkey M) and 18% (Monkey T) below the basic
 model's effect (0.00603, 0.00673), under half. Code widths give the same (39% and 19%). With the untuned model as the
 claims file describes it, tuning (0.00118, 0.00192) is below time warp and the claim fails; on reach set (i) it fails under
 both. The untuned model is asked of a reader (questions/lawlor-2018.yaml, claim tab1-directional-tuning).""")
notes('prior-selection', """Reach set (ii), Monkey M, summed held-out log likelihood (reading b) -192284.1 (1:1:1), -192440.4
 (2:1:1), -193011.5 (3:1:1), so the uniform prior is best. Median pseudo-R2 (reading a) 0.04648, 0.04810, 0.04346, which
 prefers 2:1:1. Reach set (i), both readings prefer 2:1:1. One fit per prior; the result rests on reading (b).""")
notes('lambda-insensitivity', """Reach set (ii), Monkey M, LNP basic, median held-out pseudo-R2 0.03230, 0.03822, 0.04138 and
 0.02047 at lambda 0.0005, 0.005, 0.05 and 0.5 (78%, 92%, 100% and 49% of the value at 0.05); means 90%, 97%, 100% and 63%.
 At 0.5 both fall outside the reader's 25% band. Below 0.05 performance changes by 22% or less. Reach set (i) is more
 sensitive (median from -55% to 66%). The four-value grid and the 25% threshold are the reader's choices; the paper does not
 give its grid.""")
O['figs3-gain']['measured']=[1.0,0.091]
notes('figs3-gain', """Reading Monkey T, basic model, reach set (ii), Methods widths, mean 1.000, s.d. 0.091 (both inside).
 Both monkeys pooled, 1.000 and 0.098 (inside 0.081 to 0.099). Monkey M, the code's default file, 1.000 and 0.103 (s.d.
 outside). The comprehensive model gives Monkey T 1.001 and 0.093. The distribution is right-skewed (skew 0.83 to 1.03,
 excess kurtosis 3.8 to 6.1), so 'nearly normal' holds loosely. Reach set (i) gives s.d. 0.111 to 0.135.""")
notes('figs4-speed-threshold', """Reach set (ii), Monkey M, medians 0.0044233, 0.0060301, 0.0070387 and 0.0098562 at 6, 8, 10 and
 12 cm/s (296, 368, 405 and 365 reaches; 48, 48, 48 and 49 units), all above zero; the 8 cm/s median's 95% BCa interval
 0.0036528 to 0.0088409 contains the 6 cm/s median under all five seeds (7.7e-4 to 8.5e-4 above the lower bound); 10 and
 12 cm/s are above 8 cm/s. Reach set (i), the 6 cm/s median is negative (-0.0010280).""")
notes('figs5-bin-duration', """Reach set (ii), Monkey M, Methods widths fixed in milliseconds, medians 0.00564, 0.00603, 0.00900
 and 0.00835 at 5, 10, 20 and 40 ms (368, 368, 377 and 402 reaches; 49, 48, 48 and 47 units), all above zero, 0.94 to 1.49
 times the 10 ms median, inside the reader's factor of two. The code's widths rounded to bins (15 identical covariate
 columns at 40 ms), 0.00550, 0.00531, 0.00957 and 0.00858 (ratios 1.04 to 1.80). The port of the dataset's clean_data.m
 used for other bin widths reproduces the processed file at 10 ms (496 reaches, identical spike counts, kinematics within
 4.2e-6). Reach set (i), the single-peak rule keeps 20 reaches at 5 ms and the medians range from -0.00932 to 0.00799.""")
d=O['figs5-bin-duration']['deviations']
d[-1]=("Binned data at 5, 20 and 40 ms are made from the raw file by a port of the dataset's clean_data.m with dt changed, "
 "then visualize_data.m's windows. With the Methods' widths the movement filters are evaluated in seconds at the bin times, "
 "so widths and offsets stay fixed in milliseconds as the criterion says; the code's widths are rounded to bins, as "
 "TW_define_filters.m does through dt, as a variant.")
O['figs6-convergence']['outcome']='reproduced'
O['figs6-convergence']['measured']=5
notes('figs6-convergence', """Monkey M, basic model, reach set (ii), Methods widths, the fit stops at iteration 5 (inside 4.5 to
 11) with the code's rule, and the mean training log likelihood rises at every iteration (-0.177680, -0.176623, -0.176565,
 -0.176529, -0.176520); the claims file's rule applied to the training log likelihood also stops at iteration 5. The
 held-out log likelihood the code's rule uses (LLHD_mean, from calc_LLHD on the held-out predictions; printed in the
 notebook) dips once by 1.5e-5. Code widths, stops at iteration 4, below the range. Reach set (i), Monkey M reaches the
 10-iteration cap without converging. The first run of this attempt, with the Methods' 150 ms filter built 160 ms wide,
 stopped at iteration 7 with a training dip of 1.5e-6 and was recorded as partially reproduced; the outcome changed with
 that correction.""")
F=A['findings']
F[4]['statement']=' '.join(F[4]['statement'].replace("Here the two give medians of 0.0105 and 0.0016 for Monkey M.","Here the two give medians of 0.0103 and 0.0012 for Monkey M.").split())
assert '0.0103' in F[4]['statement']
F[6]['statement']=' '.join(F[6]['statement'].replace("Basis widths differ between the Methods and the code, the narrowest movement filter has a half-maximum width of 60 ms in the code against 75 ms in the Methods,","Basis widths differ between the Methods and the code, the narrowest movement filter has a half-maximum width of 60 ms in the code against 75 ms in the Methods (and the code's 150 ms filter is 160 ms wide at 10 ms, as it rounds widths to whole bins),").split())
assert '160 ms' in F[6]['statement'], F[6]['statement']
F[7]['statement']=' '.join(F[7]['statement'].replace("give 0.0105 and 0.0016 (Monkey M)","give 0.0103 and 0.0012 (Monkey M)").split())
assert '0.0012 (Monkey M)' in F[7]['statement']
yaml.safe_dump(A,open(p,'w'),sort_keys=False,width=105,allow_unicode=True)
E
python3 $TMPDIR/upd.py && git diff --stat
```

```
attempts/lawlor-2018-01.yaml                    | 783 +++++++++++++-----------
 entries/lawlor-2018/README.md                   |   8 +-
 entries/lawlor-2018/entry.yaml                  |   2 +-
 entries/lawlor-2018/lntwp.py                    |  38 +-
 entries/lawlor-2018/reproduce_lawlor_2018.ipynb | 216 +++++--
 5 files changed, 636 insertions(+), 411 deletions(-)
```

**Agent calls Bash**

```bash
grep -c "evaluated in seconds at the bin times; spike" attempts/lawlor-2018-01.yaml; grep -c "8 of 35652" attempts/lawlor-2018-01.yaml; grep -c "37430" attempts/lawlor-2018-01.yaml; grep -n "0.0105\|251 of\|0.00571" attempts/lawlor-2018-01.yaml
```

```
0
13
0
```

**Agent calls Bash**

```bash
grep -c "corrected after verifier" attempts/lawlor-2018-01.yaml; grep -c "60, 100, 150, 200 ms; getBasis" attempts/lawlor-2018-01.yaml
```

```
15
0
```

**Agent calls Bash**

```bash
grep -n -B3 -A2 "getBasis spike history) are a variant" attempts/lawlor-2018-01.yaml | head -12
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'E'
import yaml
p='attempts/lawlor-2018-01.yaml'
A=yaml.safe_load(open(p))
def j(s): return ' '.join(s.split())
W=("Fixed the Methods' widths (problem 6): the 150 ms filter was built 160 ms wide; widths are now exact in milliseconds "
   "and every number was recomputed.")
R=[
('code-reach-set-link',True,'reproduced',"Cell 7: 368 and 368 reaches, 94 and 94 units. Spike counts, onset bins, directions and kinematics are all identical.","No change."),
('units-after-exclusion',True,'reproduced',"Cell 8: 48 units (MM) and 38 (MT), expected 48 +/- 4.8 and 38 +/- 3.8. The dataset holds 94 PMd units for MM where the paper says 95; MT matches at 49.","No change."),
('fig7-single-reach-corrections',True,'reproduced',"Cell 16, set (ii): LNP+DTW is better in 251 of 368 reaches. The panels show reach 154 shifted (+6.4 bins) and reach 315 stretched (spread ratio 1.21). Set (i) gives 40 of 81 (0.49), but set (i) is not the paper's reach set.",
 W+" Now 247 of 368 (0.67), reach 154 shifted +6.3 bins, reach 315 stretched (ratio 1.22); set (i) 46 of 81. Outcome unchanged."),
('fig8-warp-paths',True,'not_reproduced',"Cell 17, Methods widths: reach 28 has the smallest diagonal share (0.033, against 0.10 and 0.067), so its test fails. The 154 and 315 tests pass. With code widths it passes only on a tie (0.133 = 0.133). The plotted path of reach 28 has long flat runs; it is not 'relatively diagonal'. (Problem 2) Share of diagonal steps is a poor proxy for 'relatively diagonal'; the 315 stretch test passes for 100% of reaches and 43% pass the 154 test. This is a claims-file problem.",
 "Added the path shape the verifier asked for: for reaches 28, 154, 276 and 315 the largest and mean |tau - t| and the slope, against all reaches. Reach 28 is 10th closest to the diagonal of 368 by mean |tau - t| (1.56 bins, median 3.12; largest 5 bins, median 8), which does not support the verifier's reading of the plot. The criterion is applied as written and still fails (0.033 against 0.067); the outcome stays not reproduced. The proxy is asked of a reader in questions/lawlor-2018.yaml, as the protocol says for a claims-file problem."),
('fig9-basic-sig-neurons',True,'partially_reproduced',"Cell 12, (ii): MM 24 (a) / 25 (b) and MT 23 significant, expected 28 +/- 2.8. All are outside tolerance under every reading and both widths. 'More than half' holds for MT, and for MM only under (b) (25 > 24). The criterion has no partial clause, so strictly this is a fail.",
 W+" Now MM 24 (a) / 25 (b), MT 24; over the seeds MM reaches 27 under (b) but MT at most 25, so no seed meets the criterion. Outcome kept as partially reproduced, which the verifier also gives: the effect is present at a lower count."),
('tab1-basic-time-warp-median',True,'partially_reproduced',"Cell 14, (ii): MM 0.00571 (inside, by 1e-5), MT 0.00783 (outside 0.0054-0.0066). Both are above zero. (Problem 3) basic-median MM passes by less than the printed precision.",
 W+" Medians are now printed to seven digits: MM 0.0060301 (outside by 3.1e-4) and MT 0.0067330 (outside by 1.3e-4); both above zero. Outcome unchanged."),
('tab1-shuffle-control',True,'partially_reproduced',"Cell 15, (ii): all medians are negative. MT is within tolerance (-0.0069 / -0.0065). MM is -0.0084 / -0.0078 / -0.0080, outside -0.0109 to -0.0089 under every grouping and seed. Counts (a) are 0-1, within tolerance.",
 W+" Reach set (ii) grouping (a) now gives MM -0.00862 (never inside over the seeds) and MT -0.00754 (inside), counts 0 and 0. On reach set (i), seed plus 2000 meets every condition under groupings (a) and (b), so the outcome is now marked seed_sensitive. Outcome unchanged."),
('tab1-comprehensive-time-warp',True,'partially_reproduced',"Cell 23, (ii) Methods widths: MM 0.00460 (just outside), MT 0.00517 (on the bound), counts 24 (within) and 23 (outside, range 18-22). Code widths miss as well. Both medians are above zero. (Problem 3) MED is never printed at full precision; the MT count over seeds 21-23 straddles the bound of 22.",
 W+" Medians are printed to seven digits: MM 0.0033494 and MT 0.0054887, both outside and above zero; counts 18 (outside) and 23 (outside; 21 to 23 over the seeds). Outcome unchanged."),
('tab1-spike-history',True,'partially_reproduced',"Cell 24, (ii): medians 0.01300 and 0.01369 and the MM count of 40 are within tolerance. The MT count of 31 (32 with code widths) is outside 36 +/- 3.6. Three of four values match; the criterion is all-or-nothing.",
 W+" Now 0.0130070, 0.0134859, 40 and 30 (30 to 31 over the seeds). Outcome unchanged."),
('tab1-directional-tuning',True,'partially_reproduced',"Cell 25. With the code's model_num 10: Methods widths give MM 0.0105 and MT 0.0114 (both outside), counts 32 and 29 (within). Code widths with reading (b) put all four within tolerance. With the claims file's own description (only the 40 tuned columns removed), medians are 0.0016 and 0.0015, far off. The outcome rests on the choice of untuned model. (Problem 1) The criterion contradicts itself: it names model_num 10, which leaves out velocity and acceleration too, and also describes the model as the 40 direction-tuned covariates left out. This is a claims-file misreading. The contents of model_num 10 could not be verified; the tuning effect as reproduced includes the loss of the velocity and acceleration terms.",
 W+" Added a cell that prints the lines of TW_define_filters.m, process.m, main.m, fit_model.m and calc_LLHD.m at the pinned commit: model_num 10 filters only covariate 8 (speed) where model 11 filters 4 to 8 (velocity, acceleration, speed). Now model_num 10 gives MM 0.0102966 (outside) and MT 0.0135683 (inside), counts 30 and 29 (inside); the claims file's description gives 0.0011800 and 0.0019250. The contradiction is asked of a reader in questions/lawlor-2018.yaml; the notes and the result now say that the effect includes the loss of velocity and acceleration. Outcome and assumption unchanged."),
('tab1-effect-ordering',True,'reproduced',"Cell 26, (ii): all three conditions hold in both monkeys and both widths with the code's untuned model. They fail with the claims file's description, so this claim inherits problem 1.",
 W+" All three conditions still hold with model_num 10 (drops from the basic model 44% and 18%), and fail with the claims file's description. It shares the question asked for tab1-directional-tuning. Outcome unchanged."),
('prior-selection',True,'reproduced',"Cell 27, (ii): reading (b), summed held-out LL, puts 1:1:1 best (-192231 against -192444 for 2:1:1). Reading (a) puts 2:1:1 best, so the result is fragile and comes from a single fit.",
 W+" Now -192284.1 against -192440.4; reading (a) still prefers 2:1:1. The notes and the result now say that it rests on reading (b) and on one fit per prior. Outcome unchanged."),
('lambda-insensitivity',True,'not_reproduced',"Cell 28, (ii): the median at lambda 0.5 is 50% of the median at 0.05; the threshold is within 25%. The mean is 63%.",
 W+" Now 49% (mean 63%). Outcome unchanged."),
('figs3-gain',True,'reproduced',"Cell 18/22: Monkey T has mean 1.000 and s.d. 0.093; pooled has s.d. 0.0988, which is within tolerance. Monkey M, the code's default, has s.d. 0.103, outside. 'Nearly normal' is not tested: skew is about 0.9 and excess kurtosis about 4-5.",
 W+" Monkey T now 1.000 and 0.091, pooled 0.098. The notes already say that 'nearly normal' holds loosely (skew 0.83 to 1.03, excess kurtosis 3.8 to 6.1); the criterion does not test it. Outcome unchanged."),
('figs4-speed-threshold',True,'reproduced',"Cell 29, (ii): all medians are above zero. The 6 cm/s median (0.00400) lies inside the 8 cm/s CI, but only by about 3e-5. The 10 and 12 cm/s medians are above the 8 cm/s median. (Problem 3) 0.00400 against a CI lower bound of 0.00391-0.00397.",
 W+" The medians, interval and margin are now printed at full precision: 6 cm/s median 0.0044233 against a lower bound of 0.0036528, a margin of 7.7e-4 to 8.5e-4 over the five seeds. Outcome unchanged."),
('figs5-bin-duration',True,'reproduced',"Cell 30, (ii): ratios to the 10 ms median are 0.99, 1, 1.52 and 1.92, all positive. The 40 ms ratio is close to the factor-of-two limit. (Problem 5) Widths and shifts are rounded to whole bins, so they are not 'kept fixed in milliseconds' as the criterion says; at 40 ms the Methods widths come out at about 80, 160 and 240 ms where they should be 100, 150 and 200, and with code widths two columns are identical.",
 "Fixed: with the Methods' widths the movement filters are now evaluated in seconds at the bin times (lntwp.movement_cols_exact, equal to the code's filter to 1e-15 at 10 ms), so widths and offsets are fixed in milliseconds at every bin width. Ratios are now 0.94, 1, 1.49 and 1.38. The code's rounded widths are kept as a variant (ratios 1.04 to 1.80; 15 identical columns at 40 ms, printed). Outcome unchanged."),
('figs6-convergence',False,'partially_reproduced',"Cell 20, MM (ii) Methods widths: stops at iteration 7 (in range), but training LL drops once by 1.5e-6, which fails 'does not decrease'. Code widths stop at 4, below 4.5. (Problem 7) The stopping rule uses held-out LL (the code's LLHD_mean), while the claims file says training LL; applied to the training values, the claims file's rule would stop MM (ii) at iteration 5 instead of 7.",
 "Changed to reproduced. With the Methods' 150 ms filter corrected (problem 6), MM (ii) stops at iteration 5 and the training log likelihood rises at every iteration; the claims file's rule applied to the training log likelihood, now printed, also stops at 5. The cell printing the code shows that LLHD_mean is calc_LLHD on the held-out predictions; the held-out value dips once by 1.5e-5, which the criterion does not test. Code widths still stop at 4. Round 2 reviews this change."),
]
for c in ['figs1-warp-recovery-neurons','figs1-no-spurious-improvement','figs1-prior-effect','figs2-receptive-field-recovery']:
    R.append((c,True,'blocked',"Blocked (data_missing). Simulations are not deposited. The S3 listing has only data_and_scripts.tar.gz, docs/, checksums.md5 and filelist.txt, and the tar members in cell 3 contain no simulation files.",
     "Kept blocked, as the verifier gives, with blocked_by not_runnable and not data_missing: the claims file marks these claims data: elsewhere, and the protocol (Author, step 1.4) blocks such a claim for the reason it cannot be tested, never data_missing. The simulated data would have to be generated with the paper's Matlab simulation code, which is public but cannot run here, and the design needs about 300 LNP+DTW fits, roughly three hours."))
A['verifications']=[{
 'date':'2026-12-14','kind':'agent',
 'by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':j("""Round 1. The executed notebook of the first run with the conclusion cells removed, the helper module lntwp.py
 and the claims file, with the paper's full text. The summary cell was left in the handover by mistake, as it lacked its
 '## Summary' heading; the verifier says it derived its outcomes from the cell outputs. The verifier tested helper
 functions on synthetic inputs (the BCa bootstrap against scipy, a 6-bin DTW shift, the filter centres and offsets, the
 spike-history basis, pseudo-R2) and checked the S3 listing. Its report is transcripts/lawlor-2018/verifier-1-report.md.
 Other points, not tied to one claim, and the replies. Problem 4 (reach set (i) contradicted by the paper's own file), no
 change: outcomes are taken from reach set (ii) and set (i) is shown as the claims file asks. Problem 8 (standardizing over
 all bins; glum never checked against lassoglm), the standardization uses covariates only and glum rescales on the training
 bins, so no change there; a cell now minimizes the lassoglm objective directly and matches glum on three neurons
 (objectives equal to 8 digits). Problem 9 (both units of a pair with tied rates dropped), the code
 (remove_duplicate_neurons.m) does the same and no pair ties here; the docstring now says so. Problem 10 (summary left in
 the handover), the summary now has its heading, so that the handover tool removes it. Problem 6 (the 150 ms basis built
 160 ms wide, the first width unrounded; the full-support reading of the paper's formula not run), the Methods' widths are
 now exact in milliseconds and all numbers were recomputed; the full-support reading is not run, as the verifier also finds
 the half-maximum reading reasonable, since it makes the code and the Methods agree on three of four widths. Not done, the
 per-neuron comparison with Fig. 9 and 10, since the paper publishes those values only as plotted points."""),
 'results':[{'claim':c,'agrees':a,'outcome':o,'reason':j(r),'response':j(s)} for c,a,o,r,s in R]}]
yaml.safe_dump(A,open(p,'w'),sort_keys=False,width=105,allow_unicode=True)
E
python3 $TMPDIR/ver.py && python tools/entry.py check entries/lawlor-2018 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
sed -i "s/('figs6-convergence',False,/('figs6-convergence',True,/" $TMPDIR/ver.py && python3 $TMPDIR/ver.py && python3 - <<'E'
import yaml,re
for p in ['questions/lawlor-2018.yaml','attempts/lawlor-2018-01.yaml']:
    yaml.safe_load(open(p))
    for i,l in enumerate(open(p),1):
        body=l.strip()
        m=re.match(r'^(- )?[a-z_]+: (.*)$',body)
        rest=m.group(2) if m else body
        if ': ' in rest and not rest.startswith(("'",'"')): print(p,i,l.rstrip()[:120])
E
grep -n "—\|rather" questions/lawlor-2018.yaml attempts/lawlor-2018-01.yaml entries/lawlor-2018/README.md entries/lawlor-2018/lntwp.py | head; grep -c "rather\|—" entries/lawlor-2018/reproduce_lawlor_2018.ipynb
```

```
attempts/lawlor-2018-01.yaml 634     and the replies. Problem 4 (reach set (i) contradicted by the paper''s own file), no change: outcomes are
attempts/lawlor-2018-01.yaml 691       reproduced, which the verifier also gives: the effect is present at a lower count.'
attempts/lawlor-2018-01.yaml 698       now exact in milliseconds and every number was recomputed. Medians are now printed to seven digits: MM
attempts/lawlor-2018-01.yaml 718       now exact in milliseconds and every number was recomputed. Medians are printed to seven digits: MM 0.0033494
attempts/lawlor-2018-01.yaml 736       The outcome rests on the choice of untuned model. (Problem 1) The criterion contradicts itself: it names
attempts/lawlor-2018-01.yaml 742       process.m, main.m, fit_model.m and calc_LLHD.m at the pinned commit: model_num 10 filters only covariate
attempts/lawlor-2018-01.yaml 777       Monkey M, the code''s default, has s.d. 0.103, outside. ''Nearly normal'' is not tested: skew is about
attempts/lawlor-2018-01.yaml 791       at full precision: 6 cm/s median 0.0044233 against a lower bound of 0.0036528, a margin of 7.7e-4 to
attempts/lawlor-2018-01.yaml 823       claims file marks these claims data: elsewhere, and the protocol (Author, step 1.4) blocks such a claim
attempts/lawlor-2018-01.yaml 833       claims file marks these claims data: elsewhere, and the protocol (Author, step 1.4) blocks such a claim
attempts/lawlor-2018-01.yaml 843       claims file marks these claims data: elsewhere, and the protocol (Author, step 1.4) blocks such a claim
attempts/lawlor-2018-01.yaml 853       claims file marks these claims data: elsewhere, and the protocol (Author, step 1.4) blocks such a claim
0
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/lawlor-2018 2>&1 | tail -3; python tools/entry.py handover entries/lawlor-2018 2>&1 | tail -2; python3 - <<'E'
import json,glob
f=glob.glob('executed/lawlor-2018/handover/*.ipynb')[0]
nb=json.load(open(f)); print(f, len(nb['cells']), any(''.join(c['source']).startswith(('## Summary','**Result')) for c in nb['cells']))
E
python3 -c "
import json,jsonschema,yaml
s=json.load(open('schemas/attempt.schema.json')); jsonschema.validate(yaml.safe_load(open('attempts/lawlor-2018-01.yaml')),s); print('schema ok')"; git status --short; date -u
```

```
0 error(s)
wrote executed/lawlor-2018/handover
executed/lawlor-2018/handover/reproduce_lawlor_2018.ipynb 34 False
schema ok
 M attempts/lawlor-2018-01.yaml
 M entries/lawlor-2018/README.md
 M entries/lawlor-2018/entry.yaml
 M entries/lawlor-2018/lntwp.py
 M entries/lawlor-2018/reproduce_lawlor_2018.ipynb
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
?? questions/lawlor-2018.yaml
[... 2 more lines not kept]
```

**Agent**

I've revised the attempt for every point in the round-1 report. The entry was re-run from a clean environment: it passed in 26 minutes, and `entry.py check` and the attempt schema both report no errors. Nothing is committed.

**Outcome changes**
- **figs6-convergence: partially reproduced → reproduced.** Problem 6 was a real bug: the Methods' "150 ms" filter was built 160 ms wide. With that fixed, Monkey M's fit stops at iteration 5 and the training log likelihood rises at every step. The claims file's rule applied to training log likelihood also stops at 5. Round 2 reviews this change.
- **tab1-shuffle-control** keeps partially reproduced but is now marked `seed_sensitive`. On reach set (i), seed + 2000 meets every condition under groupings (a) and (b).
- **All other outcomes are unchanged in category.** The numbers moved:

| Claim | Before | Now |
|---|---|---|
| tab1-basic-time-warp-median, Monkey M | 0.00571 | 0.00603 (now outside tolerance) |
| tab1-comprehensive-time-warp | 0.00460 / 0.00517 | 0.00335 / 0.00549 |
| fig7-single-reach-corrections | 251 of 368 reaches | 247 of 368 |
| figs5-bin-duration, 40 ms ratio | 1.92 | 1.38 |

**Corrected or added**
- **Basis widths (problems 5 and 6):** the Methods' widths are now exact in milliseconds at every bin width, through a new `movement_cols_exact` in `lntwp.py`. At 10 ms it matches the code's filter to 1e-15. The code's rounded widths stay as a variant.
- **Code printout (section C):** a new cell prints the relevant lines of the paper's Matlab code at the pinned commit. They confirm that model_num 10 keeps only speed (it drops velocity and acceleration), that `LLHD_mean` is computed on held-out predictions, and the bootstrap call.
- **glum check (problem 8):** a cell minimizes the `lassoglm` objective directly. It matches glum on three neurons, with objectives equal to 8 digits.
- **Fig. 8 path shape:** the distance from the diagonal and the slope are now printed. Reach 28's path is the 10th closest to the diagonal of 368, which contradicts the verifier's reading of the plot. The outcome stays not reproduced, because the criterion as written fails.
- **Boundary values (problem 3):** medians and the figs4 interval margin are now printed at full precision. The figs4 margin is now 7.7e-4 to 8.5e-4, no longer about 3e-5.
- **figs6:** the claims file's stopping rule is now also applied to training log likelihood, and every decrease is listed.
- **Handover (problem 10):** the summary cell now has its `## Summary` heading, so the handover drops it; I checked this.
- **Questions:** I created `questions/lawlor-2018.yaml` with two questions for a reader. One is the contradiction in the untuned-model definition (problem 1). The other is whether the share of diagonal steps is the right test of "relatively diagonal" in fig8 (problem 2).
- **Record:** all notes, measured values, deviations, three findings, the README and the notebook conclusions now match the new numbers. Round 1 is recorded under `verifications`, with the verifier's reasons in its own words and my responses.

**Not done, and why**
- **Simulation claims:** they stay blocked as `not_runnable`, not `data_missing` as the verifier gave. The claims file marks them `data: elsewhere`, and the protocol forbids `data_missing` for those; the check tool enforces this. The disagreement is recorded.
- **Full-support reading of the basis formula:** not run. The verifier itself judged the half-maximum reading reasonable.
- **Per-neuron comparison with Fig. 9/10:** not done, because the paper publishes those values only as plotted points.
- **Problems 4 and 9:** no change; the replies are in the record. The tied-rate handling in problem 9 matches the paper's code, and the docstring now says so.

Some untracked dotfiles (`.bashrc`, `.gitconfig`, `.idea`, `scripts` and others) are in the repository root. I did not create them on purpose and left them alone; the workflow's commit should not pick them up.

## End of run

50 turns, 62 minutes, $4.26 at API prices, result: success.
