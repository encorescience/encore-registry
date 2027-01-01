# cera-2014 · author-revise-2 · run 53113821447

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls -R entries/cera-2014 transcripts/cera-2014 questions paper | head -80; cat transcripts/cera-2014/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md; wc -c entries/cera-2014/*
```

```
<persisted-output>
Output too large (49.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e9a49fc-ff58-4075-9c83-0c291f274c7f/tool-results/b10ysr3p1.txt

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

```
Fri Jan  1 08:57:36 UTC 2027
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
entries/cera-2014:
README.md
entry.yaml
insula_fc.py
reproduce_cera_2014.ipynb
requirements.in
requirements.lock.txt

paper:
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,330p docs/protocol.md
```

```
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md; wc entries/cera-2014/*
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cera-2014/entry.yaml; ls records* -d; grep -rl "cera-2014" --include=*.yaml --include=*.json --include=*.md . | head -20
```

**Agent calls Bash**

```bash
cat entries/cera-2014/README.md; wc -l entries/cera-2014/insula_fc.py; sed -n 1,400p tools/entry.py
```

```
# Cera, Tartaro & Sensi (2014) from OpenNeuro ds000133

Tests the findings of [Cera et al. (2014)](https://doi.org/10.1371/journal.pone.0107145) on
[OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), resting-state fMRI of 26 men
before and after modafinil (13) or placebo (13).

| Claim | Outcome |
|---|---|
| No group difference before treatment | Reproduced |
| Regions connected with the anterior insula seeds at T0 | Not reproduced |
| Regions connected with the posterior insula seeds at T0 | Not reproduced |
| Anterior and posterior seeds have distinct patterns | Partially reproduced |
| Anterior seeds' maps are similar at T1 | Reproduced |
| Anterior seeds are also connected with STG and dlPFC at T1 | Partially reproduced |
| Regions connected with the posterior insula seeds at T1 | Not reproduced |
| No drug effect for the other three seeds | Not reproduced |
| Modafinil increases the connectivity of the right posterior insula | Not reproduced |
| The regions and clusters of that increase (six claims) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
[... 424 more lines not kept]
```

```
schema_version: 1
name: cera-2014
type: reproduction
title: Modafinil and the resting connectivity of the insula (Cera, Tartaro and Sensi 2014)
description: Tests the findings of Cera, Tartaro and Sensi (2014) on OpenNeuro ds000133, resting-state fMRI
  of 13 men given modafinil and 13 given placebo, before and after the pill. It preprocesses all 156 runs
  from the archive, maps the connectivity of four insular seeds, and tests the change with the drug against
  placebo.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_cera_2014.ipynb
  title: Reproducing Cera, Tartaro and Sensi (2014) from OpenNeuro ds000133
  runtime_minutes: 50
helpers:
- insula_fc.py
related:
- id: openneuro:ds000133/00001
  relation: uses_data
- id: doi:10.1371/journal.pone.0107145
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cera-2014-01.yaml
```

```
schema_version: 3
id: cera-2014-01
datasets:
- archive: openneuro
  id: ds000133
  version: "00001"
  doi: 10.18112/openneuro.ds000133.v00001
  relation: primary
paper: doi:10.1371/journal.pone.0107145
date: 2026-12-31
entry: cera-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 452 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/cera-2014; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open('executed/cera-2014/reproduce_cera_2014.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- out'); print(t)
E
python -I $TMPDIR/dump.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; grep -n "^=== " $TMPDIR/nb.txt
```

```
total 3864
drwxr-xr-x 3 runner runner    4096 Jan  1 08:06 .
drwxr-xr-x 3 runner runner    4096 Jan  1 08:57 ..
-rw-r--r-- 1 runner runner     313 Jan  1 08:06 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 07:18 .venv
-rw-r--r-- 1 runner runner 3934957 Jan  1 08:06 reproduce_cera_2014.ipynb
-rw-r--r-- 1 runner runner     167 Jan  1 08:06 result.json
  2638  24974 228745 /tmp/claude-1001/nb.txt
1:=== 0 markdown None
47:=== 1 code None
79:=== 2 markdown None
83:=== 3 code ['sanity']
189:=== 4 markdown None
199:=== 5 code None
283:=== 6 markdown None
289:=== 7 code None
325:=== 8 code None
401:=== 9 markdown None
407:=== 10 code None
628:=== 11 code ['sanity', 'finding-slice-timing']
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,830p nb.txt | cut -c1-260
```

```
<persisted-output>
Output too large (65.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e9a49fc-ff58-4075-9c83-0c291f274c7f/tool-results/bo0xcgt7l.txt

Preview (first 2KB):
=== 0 markdown None
# Reproducing Cera, Tartaro and Sensi (2014) from OpenNeuro ds000133

**Paper.** Cera N, Tartaro A, Sensi SL (2014). Modafinil Alters Intrinsic Functional Connectivity of the
Right Posterior Insula: A Pharmacological Resting State fMRI Study. *PLoS ONE* 9(9): e107145.
[doi:10.1371/journal.pone.0107145](https://doi.org/10.1371/journal.pone.0107145). The claims file was
written from the full text of the version of record and its two supplementary files.

**Dataset.** [OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), snapshot
00001 ([doi:10.18112/openneuro.ds000133.v00001](https://doi.org/10.18112/openneuro.ds000133.v00001)).
The paper cites no version, and this is the only snapshot. Files are read into memory at the addresses
the archive pins to the snapshot. The `id` (checksum) of each file read is printed below.

**What it holds.** Resting-state fMRI of 26 men, 13 given modafinil and 13 placebo, in a session
before (`pre`, T0) and one after (`post`, T1) the pill, with three runs and a T1w image per session.

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 830,1300p nb.txt | cut -c1-260
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e9a49fc-ff58-4075-9c83-0c291f274c7f/tool-results/bl3rtnguk.txt

Preview (first 2KB):
=== 18 markdown None
The T1w and EPI headers of a session disagree by about 7 mm along z, always the same way, by two
methods: matching the images at their header positions, and the coregistration. Which of the two is
wrong cannot be told. The analysis is not affected, as it coregisters the images.

The ghost lies along the second image axis (j, anterior to posterior) in every subject, so the
`PhaseEncodingDirection` of `i` in the sidecars does not fit the images. The analysis does not use it.
=== 19 markdown None
## How the claims are tested

Each claim is a function that applies its criterion to one reading. Readings F (F1, F2), K (K1, K2)
and, for between-group maps, B (B1, B2) are those of the claims file; F1, K1, B1 is the main one.
Choices that the paper leaves open and the claims file does not list are varied one at a time,
each with every F, K and B reading:

- `descending`, `ascending`, `interleaved desc.`, `interleaved asc.`: slice timing correction for that order, with
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1390,1400p nb.txt; sed -n 1475,1500p nb.txt;  sed -n 1555,1570p nb.txt; sed -n 1630,1915p nb.txt | cut -c1-260
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1916,2640p nb.txt | cut -c1-400
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e9a49fc-ff58-4075-9c83-0c291f274c7f/tool-results/b8nzmhv0b.txt

Preview (first 2KB):
=== 37 markdown None
**Result: partially reproduced.** The anterior seed has the larger share of the frontal set (IFG and SFG) in
all four comparisons, in every row. The posterior seed has the larger share of the sensorimotor
set (putamen, precentral and postcentral gyri) in 2 of 4, both in the left hemisphere, under the main
reading, and in 0 to 3 in the others. In total 6 of 8 comparisons go the stated way. All 40 rows give a
partial outcome.
=== 38 markdown None
## Within-group maps at T1

> At T1, both study groups showed FC maps for AIlh and AIrh that were largely similar to the ones found at T0.

Main reading: reproduced; outcomes over the claims file's readings: {'reproduced': 2, 'partially_reproduced': 2}; over all settings: {'partially_reproduced': 24, 'reproduced': 16}
AIlh MODAFINIL post: 356 voxels (9612 mm3); IFG L 70 (max t 32.3), post insula L 28 (max t 15.4), aMCC 0 (max t 8.1), ACC 0 (max t 8.1), SFG 0 (max t 5.9), ant insula R 16 (max t 11.3), post insula R 0 (max t 8.3)
AIlh PLACEBO   post: 376 voxels (10152 mm3); IFG L 103 (max t 32.1), post insula L 11 (max t 12.2), aMCC 0 (max t 7.1), ACC 0 (max t 7.1), SFG 0 (max t 8.3), ant insula R 30 (max t 13.3), post insula R 1 (max t 9.4)
AIrh MODAFINIL post: 324 voxels (8748 mm3); IFG R 53 (max t 26.5), post insula R 3 (max t 9.3), aMCC 0 (max t 8.5), ACC 0 (max t 8.5), SFG 0 (max t 7.9), ant insula L 1 (max t 9.7), post insula L 0 (max t 7.9)
AIrh PLACEBO   post: 416 voxels (11232 mm3); IFG R 86 (max t 28.2), post insula R 0 (max t 7.6), aMCC 1 (max t 9.5), ACC 1 (max t 9.5), SFG 0 (max t 6.8), ant insula L 36 (max t 14.8), post insula L 6 (max t 10.5)
[... 7 more lines not kept]
```

```
<persisted-output>
Output too large (59.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e9a49fc-ff58-4075-9c83-0c291f274c7f/tool-results/bnisdeqpu.txt

Preview (first 2KB):
=== 54 code ['claim:drug-effect-pirh']
def judge(fk, b, kw):
    t, pos, neg = effect("PIrh", fk, b, kw)
    others = sum(int(p.sum() + n.sum()) for s in ("AIlh", "AIrh", "PIlh") for _, p, n in [effect(s, fk, b, kw)])
    holds = pos.sum() > neg.sum()
    return ("not_reproduced" if not holds else "reproduced" if others == 0 and OUT["no-drug-effect-other-seeds"] == "reproduced" else "partially_reproduced"), {
        "PIrh t range": f"{t.min():.2f}..{t.max():.2f}", "PIrh +": int(pos.sum()), "PIrh -": int(neg.sum()), "smallest q": round(smallest_q(t), 3), "other seeds' voxels": others}


_ = run_readings("drug-effect-pirh", judge)
print("\nWhere PIrh voxels pass FDR, in any setting:")
passing(("PIrh",))
print(f"\nWith 13 subjects per group, t = {fc.T_CUT} is a group difference of {fc.T_CUT * np.sqrt(2 / 13):.2f} standard deviations of the change")
--- out
          setting  F  K  B              outcome PIrh t range  PIrh +  PIrh -  smallest q  other seeds' voxels
             main F1 K1 B1       not_reproduced  -5.15..4.66       0       0       1.000                    1
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '400,410p;600,760p' $TMPDIR/nb.txt | cut -c1-330
```

```
=== 9 markdown None
In every session the template's outline follows the brain in the T1w image and in the EPI, and the seeds lie in
the insula. The correlation with the template (0.60 to 0.68) is low because its contrast differs from that of
these T1w images. Against the other subjects' normalized images it is 0.82 to 0.88 for the T1w image and 0.69
to 0.85 for the EPI. The EPI signal at every seed is 0.91 to 1.32 of the brain's median, so no seed falls in a
region of signal loss. The share of grey matter at a seed varies between sessions, from 0.33 to 0.92.
=== 10 code None
# The id (checksum) of every file read, as the snapshot lists it.
used = ["participants.tsv", "README", "dataset_description.json", "task-rest_bold.json", fc.bold_name("01", "pre", 1).replace(".nii.gz", ".json")]
used += [fc.t1_name(s, e) for s in fc.SUBJECTS for e in fc.SESSIONS if fc.t1_name(s, e) in files]
sub-22_ses-post_task-rest_run-01_bold.nii.gz MD5E-s15004591--d7f1b26323cc926a4417cd093cf924cb.nii.gz
sub-22_ses-post_task-rest_run-02_bold.nii.gz MD5E-s14843628--25f0fe9662f1363c4c5072072a949cc4.nii.gz
sub-22_ses-post_task-rest_run-03_bold.nii.gz MD5E-s14715758--0a08957bf8c3157a77bc8c38c1e7fe68.nii.gz
sub-23_ses-pre_task-rest_run-01_bold.nii.gz MD5E-s16025112--5f9d4883185135fcbed602bc4aa2d46f.nii.gz
sub-23_ses-pre_task-rest_run-02_bold.nii.gz MD5E-s15582457--9ca5c59096ab6421e2fdfe0aec189729.nii.gz
sub-23_ses-pre_task-rest_run-03_bold.nii.gz MD5E-s15607065--974b7f8d7099abef3b0b6118a5ff6aba.nii.gz
sub-23_ses-post_task-rest_run-01_bold.nii.gz MD5E-s15753015--b4be83a45d91d55da8a5d18accc4c832.nii.gz
sub-23_ses-post_task-rest_run-02_bold.nii.gz MD5E-s16075954--988b8de0f5bfaacfa4349b0e4dc23ccc.nii.gz
sub-23_ses-post_task-rest_run-03_bold.nii.gz MD5E-s15088278--9be06b0f9e968d1989797548f6a0b5d7.nii.gz
sub-24_ses-pre_task-rest_run-01_bold.nii.gz MD5E-s13478925--b6aa246625c453caf20a86731175ae3e.nii.gz
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '410,470p' $TMPDIR/nb.txt | cut -c1-330; sed -n '766,800p;851,912p' $TMPDIR/nb.txt | cut -c1-260
```

```
used += [fc.t1_name(s, e) for s in fc.SUBJECTS for e in fc.SESSIONS if fc.t1_name(s, e) in files]
used += [fc.bold_name(s, e, r) for s in fc.SUBJECTS for e in fc.SESSIONS for r in fc.RUNS]
for n in used:
    print(n.split("/")[-1], files[n]["id"])
--- out
participants.tsv 475deea71f1e8f3fdfdaf2d71b8817e1d3f6bcc2
README aa96187d8efb2bc54a333c795963d3f75f521bab
dataset_description.json bc5913e57fb7780b8d515934813d9e6ea28736f8
task-rest_bold.json 7a6fecc12fb32a2f110ce8d5d645ba0f43578b0d
sub-01_ses-pre_task-rest_run-01_bold.json 6d4fb54479861b5c8a7218a684316882d8a8ec58
sub-01_ses-pre_T1w.nii.gz MD5E-s7049865--1a55fe9c29a66cc07788b244e15c89b8.nii.gz
sub-01_ses-post_T1w.nii.gz MD5E-s6946191--2054e24b05f83eb70ce16f770b8ae6b5.nii.gz
sub-02_ses-pre_T1w.nii.gz MD5E-s7676845--325fc9662fd821515158a7f64ed8c11c.nii.gz
sub-02_ses-post_T1w.nii.gz MD5E-s7359773--ff21ccfb8f4d7b6584d160626f7ebfa4.nii.gz
sub-03_ses-pre_T1w.nii.gz MD5E-s6737336--67f79d8632b1df88ac4a07a36c298f5e.nii.gz
sub-03_ses-post_T1w.nii.gz MD5E-s7059993--501b321106a532cb22ebf7b2474fc04e.nii.gz
sub-04_ses-pre_T1w.nii.gz MD5E-s6648163--a0f9bee4c804e0a4c0cb3e16f68f80e4.nii.gz
sub-04_ses-post_T1w.nii.gz MD5E-s6786356--d6126658ad10f923d9bd69684c99e8f9.nii.gz
sub-05_ses-pre_T1w.nii.gz MD5E-s7308964--70113444ac4d7f7b64529b670f4118ad.nii.gz
sub-05_ses-post_T1w.nii.gz MD5E-s7268249--69a2ca0411cd4bbc2ecc20db0984e925.nii.gz
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1012,1035p;1085,1122p;1170,1293p;1481,1494p' $TMPDIR/nb.txt | cut -c1-300
```

```
=== 23 markdown None
**Result: reproduced.** No voxel passes FDR q < 0.02 for any seed, with the ANOVA's pooled error or with
the two-sample test, under any F and K reading or setting. The largest |t| are 4.10 (AIlh), 5.07 (AIrh), 4.71
(PIlh) and 4.06 (PIrh). With the fixed cut t > 3.93 in place of FDR (B2), 2, 31, 3 and 3 voxels pass under F1 and K1. The paper
states FDR for this test, and the criterion judges absence on it.
=== 24 markdown None
## Within-group maps at T0

> AIlh and AIrh showed significant FC with the ipsilateral inferior frontal gyrus (IFG), the posterior insular cortex, the anterior middle cingulate cortex (aMCC), the ACC, the superior frontal gyrus (SFG), the contralateral anterior and posterior insula.

`t0-anterior-insula-fc`
=== 25 code ['claim:t0-anterior-insula-fc']
def anterior_regions(s):
    return [f"IFG {IPSI[s]}", f"post insula {IPSI[s]}", "aMCC", "ACC", "SFG", f"ant insula {CONTRA[s]}", f"post insula {CONTRA[s]}"]


def posterior_regions(s):
    return ["putamen L", "putamen R", "dACC", "precentral", "postcentral", f"ant insula {CONTRA[s]}", f"post insula {CONTRA[s]}"]


[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1559,1568p;1636,1760p' $TMPDIR/nb.txt | cut -c1-300
```

```
=== 43 markdown None
**Result: partially reproduced, resting on the value taken to the group level.** The STG is found in all four maps at
T1 and the dlPFC in none (largest t 8.1), so 4 of 8 pairs are found under reading (a), exactly the
bound for partial. The STG is also found in all four maps at T0, so it is not an addition at T1, as
Table 2 also shows. With the regression weight (F2) 3 (K1) or 2 (K2) of 8 pairs are found, which would
not be reproduced.
=== 44 markdown None
> At T1, maps for PIlh and PIrh indicated FC with the contralateral posterior/middle insula, the putamen, the parahyppocampus, the MCC, the precentral/postcentral gyri, and the superior parietal lobule (SPL).

`t1-posterior-insula-fc`
=== 46 markdown None
**Result: not reproduced.** 10 of the 28 pairs are found, 8 to 11 over the claims file's readings and 6 to 13 over
all 40 rows. Counting a region found in either group, 6 of 14 are found. The precentral gyrus is found in all
four maps and the putamen for PIrh. The parahippocampal gyrus is found in one map, by one voxel. The MCC and the
SPL are found in none; the largest t in the SPL is 4.2. At FDR q < 0.05 all 28 pairs are found.
=== 47 markdown None
### The nearest voxel to the coordinates of Table 2

The claims file asks for the nearest voxel above the threshold to each coordinate of the tables, and its
distance. It does not decide. These are the clusters of Table 2 in the regions the claims name: the
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1757,1775p;1815,1915p' $TMPDIR/nb.txt | cut -c1-330
```

**Agent calls Bash**

```bash
sed -n '1985,2125p;2165,2180p' $TMPDIR/nb.txt | cut -c1-330
```

**Agent calls Bash**

```bash
sed -n '2275,2304p;2378,2640p' $TMPDIR/nb.txt | cut -c1-360
```

```
=== 51 code ['claim:no-drug-effect-other-seeds']
def effect(seed, fk, b, kw):
    """The drug effect's t map, and its positive and negative voxels above the cut."""
    t, df = G.drug_effect(seed, fk, **kw)
    return (t, *fc.above(t, fc.cut(t, df, b)))


def smallest_q(t):
    p = np.sort(2 * fc.stats.t.sf(np.abs(t), 24))
    return float((p * len(p) / np.arange(1, len(p) + 1)).min())


def passing(seeds):
    """Every voxel of the drug effect that passes FDR (B1), in any setting and reading."""
    rows = []
    for name, kw in SETTINGS.items():
        g = COVERAGE[kw.get("voxels", "covered")][0]
        for s in seeds:
            for fk in fc.FK:
        ascending F1 K1 B1     reproduced  -5.70..5.06       0       0   0.220  -5.25..4.30       0       0   0.909  -6.76..4.02       0       0   0.024
[... 100 more lines not kept]
```

```
N2 F2 K2 B1       not_reproduced  -3.55..5.16       0       0       0.999                    0
               N2 F2 K2 B2 partially_reproduced  -3.55..5.16       8       0       0.999                   43
       unsmoothed F1 K1 B1       not_reproduced  -4.74..4.38       0       0       1.000                    0
       unsmoothed F1 K1 B2       not_reproduced  -4.74..4.38       2      15       1.000                  127
       unsmoothed F1 K2 B1       not_reproduced  -4.56..4.47       0       0       0.999                    0
       unsmoothed F1 K2 B2 partially_reproduced  -4.56..4.47       6       4       0.999                   85
       unsmoothed F2 K1 B1       not_reproduced  -4.25..4.39       0       0       1.000                    0
       unsmoothed F2 K1 B2       not_reproduced  -4.25..4.39       2       3       1.000                   77
       unsmoothed F2 K2 B1       not_reproduced  -3.51..4.95       0       0       0.998                    0
       unsmoothed F2 K2 B2 partially_reproduced  -3.51..4.95       7       0       0.998                   50
           eroded F1 K1 B1       not_reproduced  -4.61..4.31       0       0       1.000                    0
           eroded F1 K1 B2       not_reproduced  -4.61..4.31       3       7       1.000                  124
           eroded F1 K2 B1       not_reproduced  -4.24..5.08       0       0       0.999                    0
           eroded F1 K2 B2 partially_reproduced  -4.24..5.08      14       4       0.999                   69
           eroded F2 K1 B1       not_reproduced  -4.08..4.40       0       0       1.000                    0
           eroded F2 K1 B2 partially_reproduced  -4.08..4.40       4       1       1.000                   74
           eroded F2 K2 B1       not_reproduced  -3.84..4.98       0       0       1.000                    0
           eroded F2 K2 B2 partially_reproduced  -3.84..4.98       8       0       1.000                   46
        all brain F1 K1 B1       no
[... 138 more lines not kept]
```

```
=== 70 markdown None
**Result: not reproduced.** No positive voxel passes in the MCC, neither in the contrast against placebo (a)
nor in the change within the modafinil group (b), in any of the 80 rows. The largest t of (b) in the MCC is
2.45 under F1 and K1, and 3.00 over all rows.
=== 71 markdown None
> Table 1: Precuneus (right), dorsal PCC (right), Anterior prefrontal cortex (left)

`pirh-table1-only-regions`
=== 72 code ['claim:pirh-table1-only-regions']
def judge(fk, b, kw):
    f = found_in(effect("PIrh", fk, b, kw)[1], ["precuneus R", "dPCC R", "aPFC L"])
    n = sum(v > 0 for v in f.values())
    return ("reproduced" if n == 3 else "partially_reproduced" if n else "not_reproduced"), f


_ = run_readings("pirh-table1-only-regions", judge, counts=["precuneus R", "dPCC R", "aPFC L"])
--- out
No reading finds a voxel.
Readings with no voxel in precuneus R, dPCC R, aPFC L: 80 of 80, all ['not_reproduced']

[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "sided\|ipsilateral\|nearest\|Bonferroni" claims/cera-2014.yaml | cut -c1-400; grep -n -i "table 2\|Insular\|IFG\|Ventral" paper/*.txt | cut -c1-240 | head -80; ls questions/cera-2014.yaml; git status --short entries attempts
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def nearest\|def bonferroni_t\|def one_sample\|def within\|def fdr_t" -A14 entries/cera-2014/insula_fc.py; grep -n -i "interleav\|slice" entries/cera-2014/insula_fc.py | head -60; sed -n 1,40p entries/cera-2014/insula_fc.py; grep -rn "severity\|findings" schemas/attempt.schema.json | head; ls attempts | head -3; grep -n "sessions_shown" -r attempts | head -2; sed -n 1569,1636p $TMPDIR/nb.txt | head -20
```

```
690:    def within(self, group, ses, seed, fk, **kw):
691-        """[W] one-sample t, and the threshold at p < 0.05, two-sided, Bonferroni over the mask."""
692-        return one_sample(self.z(group, ses, seed, fk, **kw))
693-
694-    def drug_effect(self, seed, fk, **kw):
695-        """[B] t of T1(drug>placebo) > T0(drug>placebo), the group by time interaction."""
696-        d = [self.z(g, "post", seed, fk, **kw) - self.z(g, "pre", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO")]
697-        return two_sample(*d)
698-
699-    def baseline(self, seed, fk, pooled=True, **kw):
700-        """T0(drug>placebo). pooled: against the ANOVA's between-subject and interaction errors together."""
701-        a, b = (self.z(g, "pre", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO"))
702-        if not pooled:
703-            return two_sample(a, b)
704-        a1, b1 = (self.z(g, "post", seed, fk, **kw) for g in ("MODAFINIL", "PLACEBO"))
--
729:def one_sample(x):
730-    n = _n(x)
731-    return _full(np.nanmean(x, 0) / np.sqrt(_ss(x) / (n - 1) / n), n - 1, len(x) - 1)
732-
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 296,308p entries/cera-2014/insula_fc.py; python3 - <<'E'
import glob
L=[l.strip() for l in open(glob.glob('paper/*.txt')[0]) if l.strip()]
i=next(k for k,l in enumerate(L) if 'pars opercularis' in l); 
j=next(k for k,l in enumerate(L) if l.startswith('Table indicates brain regions showing seed-based'))
print(' | '.join(L[i-25:j]))
E
grep -n "tal_coords\|TABLE2" -r claims/cera-2014.yaml | head; sed -n 50,85p claims/cera-2014.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1036,1060p $TMPDIR/nb.txt; sed -n 1293,1345p $TMPDIR/nb.txt; sed -n 1400,1475p $TMPDIR/nb.txt; sed -n 1494,1558p $TMPDIR/nb.txt; sed -n 1773,1795p $TMPDIR/nb.txt; grep -n "fc.load_all\|results = \|COVERAGE =" $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
sed -n 79,400p $TMPDIR/nb.txt | grep -v "^sub-" | cut -c1-240; sed -n 620,815p entries/cera-2014/insula_fc.py
```

```
return graded(sum(n.values()), total), {f"{s} {g[:4]}": v for (s, g), v in n.items()} | {"pairs found": sum(n.values()), "of": total}
    return judge


def show_regions(seeds, names, ses, fk=("F1", "K1")):
    """Voxels above the threshold in each region, and the region's largest t, main setting."""
    for s in seeds:
        for g in GROUPS:
            m, t = within_map(g, ses, s, fk)
            print(f"{s} {g:9} {ses}: {int(m.sum())} voxels ({int(m.sum() * 27)} mm3);",
                  ", ".join(f"{n} {k} (max t {t[REG[n]].max():.1f})" for n, k in found_in(m, names(s)).items()))


show_regions(("AIlh", "AIrh"), anterior_regions, "pre")
print()
_ = run_readings("t0-anterior-insula-fc", judge_regions(("AIlh", "AIrh"), anterior_regions, "pre"), between=False)
--- out
AIlh MODAFINIL pre: 244 voxels (6588 mm3); IFG L 56 (max t 58.5), post insula L 5 (max t 9.9), aMCC 0 (max t 6.0), ACC 0 (max t 6.0), SFG 0 (max t 6.2), ant insula R 7 (max t 10.4), post insula R 0 (max t 5.8)
AIlh PLACEBO   pre: 314 voxels (8478 mm3); IFG L 55 (max t 41.3), post insula L 16 (max t 11.5), aMCC 0 (max t 6.6), ACC 0 (max t 6.6), SFG 0 (max t 5.8), ant insula R 22 (max t 13.6), post insula R 0 (max t 7.6)
AIrh MODAFINIL pre: 270 voxels (7290 mm3); IFG R 48 (max t 25.6), post insula R 3 (max t 9.7), aMCC 0 (max t 5.6), ACC 0 (max t 7.8), SFG 0 (max t 6.7), ant insula L 0 (max t 8.5), post insula L 0 (max t 8.7)
[... 225 more lines not kept]
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e9a49fc-ff58-4075-9c83-0c291f274c7f/tool-results/b95xpiv1x.txt

Preview (first 2KB):
=== 2 markdown None
## Data check

What was loaded, and each description checked against the files.
=== 3 code ['sanity']
runs = pd.DataFrame([{k: v for k, v in i.items() if k not in ("slices", "slices_after")} for r in results for i in r["info"]])
print("Participants by group:", participants.study_group.value_counts().to_dict(), "; sex:", participants.gender.unique().tolist(),
      "; handedness:", participants.handedness.unique().tolist())
print("Runs per session:", runs.groupby(["sub", "ses"]).size().unique().tolist(), "; runs in all:", len(runs))
print("Image shapes:", runs["shape"].value_counts().to_dict())
print(f"TR in the headers: {runs.tr.min():.4f} to {runs.tr.max():.4f} s (original study: 1671 ms)")
print("Runs with the same voxel data as another run:", int(runs.data_md5.duplicated().sum()))
print("All runs of a session share one affine:", bool(runs.affine_same.all()))
print(f"Mean signal of the first 5 volumes over the rest: {runs.first5.min():.4f} to {runs.first5.max():.4f}")
md5_ok = all(files[fc.bold_name(r.sub, r.ses, r.run)]["id"].endswith(f"--{r.md5}.nii.gz") for r in runs.itertuples())
print("Every BOLD file matches the MD5 in its snapshot id:", md5_ok)
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 766,800p $TMPDIR/nb.txt | grep -n "dz (mm) that" | cut -c1-900; sed -n 1005,1011p $TMPDIR/nb.txt; grep -n -i "problem\|interleav\|cancel" transcripts/cera-2014/verifier-1-report.md | cut -c1-900 | head -40; cat $TMPDIR/nb.txt | sed -n '50,78p'; sed -n 199,205p $TMPDIR/nb.txt;  sed -n 283,290p $TMPDIR/nb.txt
```

```
21:print("dz (mm) that best matches the two headers, every third subject:", dz)
26:dz (mm) that best matches the two headers, every third subject: {('01', 'pre'): -6, ('01', 'post'): -7, ('04', 'pre'): -7, ('04', 'post'): -7, ('07', 'pre'): -5, ('07', 'post'): -6, ('10', 'pre'): -5, ('10', 'post'): -3, ('13', 'pre'): -9, ('13', 'post'): -10, ('16', 'pre'): -5, ('16', 'post'): -5, ('19', 'pre'): -9, ('19', 'post'): -9, ('22', 'pre'): -7, ('22', 'post'): -8, ('25', 'pre'): -8, ('25', 'post'): -9}
        all brain F2 K1 B1     reproduced         4.10       0                  0         4.78       0                  0         4.61       0                  0         4.02       0                  0
        all brain F2 K1 B2 not_reproduced         4.10       3                  5         4.78      14                 10         4.61       2                 19         4.02       2                  7
        all brain F2 K2 B1     reproduced         3.87       0                  0         5.28       0                  0         3.85       0                  0         3.95       0                  0
        all brain F2 K2 B2 not_reproduced         3.87       0                  2         5.28      28                 22         3.85       0                  5         3.95       1                  6

Main reading: reproduced; outcomes over the claims file's readings: {'reproduced': 4, 'not_reproduced': 4}; over all settings: {'reproduced': 40, 'not_reproduced': 40}

15:| drug-effect-pirh | not_reproduced | Cell 38: no PIrh voxel passes B1 (smallest q 0.482). B2 gives 2 positive and 20 negative voxels, when about 28 of 44178 are expected by chance. The outcome depends on slice order (problem 1). |
23:**B. Problems**
25:1. **[affects a conclusion] Cells 6 and 7: the slice-order check does not exclude interleaved acquisition.**
26:   - **Flaw:** the code sums cross-spectra over all neighbouring pairs. In interleaved data, odd-to-even and even-to-odd pairs have lags of opposite sign
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "round: 2\|^- date" attempts/*.yaml | head -3; python3 - <<'E'
import yaml,glob
for p in sorted(glob.glob('attempts/*.yaml'))[:60]:
    d=yaml.safe_load(open(p)); v=d.get('verifications') or []
    if len(v)==2 and (d['provenance'].get('agent') or {}).get('protocol')=='pilot-20':
        print(p); print(yaml.safe_dump(v[1],width=110)[:3500]); break
E
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'],indent=1)[:6000])"
```

```
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
attempts/agarwal-2018-01.yaml
attempts/abramson-2023-01.yaml
by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
date: '2026-12-27'
kind: agent
results:
- agrees: true
  claim: fig1bc-session-types
  outcome: partially_reproduced
  reason: 15 of 15 types hold, with 31 to 57 runs; 32 of 645 runs are too slow (cell 19).
  response: No change.
- agrees: true
  claim: cells-analysed
  outcome: not_reproduced
  reason: 760 / 485 / 285 / 200; no reading is in tolerance (cell 22).
  response: No change.
- agrees: true
  claim: fig2-time-and-distance-cells
[... 183 more lines not kept]
```

**Agent**

Every correction can be made. I'll cache the preprocessed sessions once (about 45 min) so I can build the new outputs before the final clean run.

**Agent calls Bash**

```bash
ls executed/cera-2014/.venv/bin | head -5; free -g | head -2; cat > $TMPDIR/pre.py <<'E'
import sys,pickle,time
sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc
if __name__=='__main__':
    t=time.time()
    files=fc.list_files(); template=fc.load_template()
    r=fc.load_all(files,template)
    import os
    with open(os.environ['TMPDIR']+'/results.pkl','wb') as f: pickle.dump(r,f,protocol=4)
    print(len(r),(time.time()-t)/60)
E
executed/cera-2014/.venv/bin/python $TMPDIR/pre.py; ls -la $TMPDIR/results.pkl; date -u
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
52 46.39660162130992
-rw-r--r-- 1 runner runner 1814557151 Jan  1 09:45 /tmp/claude-1001/results.pkl
Fri Jan  1 09:45:34 UTC 2027
```

**Agent**

Cache is ready, so new cells can be tested in under a minute each. Now the code edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_code.py <<'E'
import json
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
# 20: one-sided switch, judges kept
rep(20,'OUT, TABLES = {}, {}\n','OUT, TABLES, WITHIN = {}, {}, {}\nSIDES = 2  # the within-group maps are tested two-sided, as the claims file chooses; one-sided is shown after the last of them\n')
s=src(20)
a=s.index('def run_readings'); b=s.index('def within_map')
new='''def readings(judge, between=True):
    """judge(fk, b, kw) -> (outcome, detail), for every setting and reading."""
    global G, REG, NVOX
    rows = []
    for name, kw in SETTINGS.items():
        G, REG, NVOX = COVERAGE[kw.get("voxels", "covered")]
        kw = {k: v for k, v in kw.items() if k != "voxels"}
        for fk in fc.FK:
            for b in fc.B_READINGS if between else ("",):
                outcome, detail = judge(fk, b, kw)
                rows.append({"setting": name, "F": fk[0], "K": fk[1], **({"B": b} if between else {}), "outcome": outcome, **detail})
    G, REG, NVOX = COVERAGE["covered"]
    return pd.DataFrame(rows)


def run_readings(claim, judge, between=True, counts=None):
    """Prints every reading and keeps the main one.

    With `counts`, readings in which all of these columns are zero are counted in one line and not printed.
    """
    t = readings(judge, between)
    OUT[claim], TABLES[claim] = t.outcome[0], t
    if not between:
        WITHIN[claim] = judge
    some = t[counts].any(axis=1) if counts else np.ones(len(t), bool)
    print(t[some].to_string(index=False) if some.any() else "No reading finds a voxel.")
'''
mid=s[a:b]; k=mid.index('    if counts:\n'); put(20,s[:a]+new+mid[k:]+s[b:])
rep(20,'return t >= fc.bonferroni_t(df, NVOX), t','return t >= fc.bonferroni_t(df, NVOX * SIDES / 2), t  # one-sided at p is two-sided at 2p')
# 48: ipsilateral insula clusters
ips={('AIlh','T0','drug'):(-41.3,0.5,2.6),('AIlh','T0','placebo'):(-42.5,-0.9,3.5),('AIlh','T1','drug'):(-44.4,-6.6,4.1),('AIlh','T1','placebo'):(-42.2,-1.1,3.1),
('AIrh','T0','drug'):(39.8,-2.0,6.6),('AIrh','T0','placebo'):(41.1,-3.5,7.9),('AIrh','T1','drug'):(39.5,-0.9,7.7),('AIrh','T1','placebo'):(40,-2,5.3),
('PIlh','T0','drug'):(-44.7,-8,6.7),('PIlh','T0','placebo'):(-43.6,-8.7,7.7),('PIlh','T1','drug'):(-46.5,-9.4,8.2),('PIlh','T1','placebo'):(-45.5,-11.1,8.3),
('PIrh','T0','drug'):(43.4,-7.6,6.3),('PIrh','T0','placebo'):(40.8,-7.6,10.6),('PIrh','T1','drug'):(43.4,-9.1,10),('PIrh','T1','placebo'):(43.9,-8.9,9.7)}
it=[f'("{s}", "{w}", "{g}", "ipsilateral insula", {x}, {y}, {z})' for (s,w,g),(x,y,z) in ips.items()]
blk='    # The seed\'s own side. These clusters also hold the IFG, putamen, STG and, for the posterior seeds, often the pre and postcentral gyri.\n'+''.join('    '+', '.join(it[i:i+2])+',\n' for i in range(0,16,2))
s=src(48); e=s.index(']\nrows = []'); put(48,s[:e]+blk+s[e:])
# 76: every reading
s=src(76); put(76,s.rstrip('\n')+'''

far, empty = [], 0
for name, kw in SETTINGS.items():
    g = COVERAGE[kw.get("voxels", "covered")][0]
    for fk in fc.FK:
        t, df = g.drug_effect("PIrh", fk, **{k: v for k, v in kw.items() if k != "voxels"})
        for b in fc.B_READINGS:
            pos = fc.above(t, fc.cut(t, df, b))[0]
            empty += not pos.any()
            if pos.any():
                far += [(fc.nearest(g, pos, [r.x, r.y, r.z])[1], name, *fk, b, r.cluster) for r in TABLE1.itertuples()]
print(f"\\nOver all 80 rows (every F, K and B): {empty} have no positive voxel; in the others the distance is {min(far)[0]:.1f} to {max(far)[0]:.1f} mm")
print("Nearest of all:", min(far)[1:], "; rows with a voxel within 10 mm of a coordinate:", len({f[1:5] for f in far if f[0] <= 10}))
''')
# 82: readings by F,K,B in main setting
rep(82,'print()\nprint(pd.Series(OUT)','''print("\\nEach claim in the main setting, under every F, K and B reading (B applies to the between-group maps):")
for between in (False, True):
    d = {c: t[t.setting == "main"].assign(reading=lambda x: x.F + " " + x.K + (" " + x["B"] if between else "")).set_index("reading").outcome.map(short)
         for c, t in TABLES.items() if ("B" in t) == between}
    print(pd.DataFrame(d).T.to_string(), "\\n")
print(pd.Series(OUT)''')
# new cells after 46
def cell(t,s,id_,**m):
    c={'cell_type':t,'id':id_,'metadata':m,'source':s.splitlines(keepends=True)}
    if t=='code': c|={'execution_count':None,'outputs':[]}
    return c
n1=cell('markdown','''### Two-sided or one-sided

The paper does not say whether its within-group maps were tested two-sided or one-sided. The claims file tests
them two-sided, as its own choice, and that decides the outcomes above. Here the six claims on these maps
are judged again with the one-sided Bonferroni threshold, in every setting and reading.
''','sides-text')
n2=cell('code','''SIDES = 1
print(f"One-sided: t(12) > {fc.bonferroni_t(12, NVOX * SIDES / 2):.2f}, in place of {fc.bonferroni_t(12, NVOX):.2f}")
one = {c: readings(j, between=False) for c, j in WITHIN.items()}
SIDES = 2
short = {"reproduced": "R", "partially_reproduced": "P", "not_reproduced": "n"}
rows = []
for c in WITHIN:
    row = {"claim": c}
    for name, t in (("two-sided", TABLES[c]), ("one-sided", one[c])):
        o = t.outcome.map(short)
        row |= {f"{name}, main": o[0], f"{name}, F1K1 F1K2 F2K1 F2K2": " ".join(o[:4]), f"{name}, 40 rows": str(o.value_counts().to_dict())}
    rows.append(row)
print(pd.DataFrame(rows).to_string(index=False))
print("\\nCounts behind the one-sided outcomes, main setting:")
for c in WITHIN:
    print(c)
    print(one[c][one[c].setting == "main"].drop(columns="setting").to_string(index=False))
print("\\nPairs found one-sided under F1 and K1, by setting:")
print(pd.DataFrame({c: t[(t.F == "F1") & (t.K == "K1")].set_index("setting")[col] for c, col in
                    (("t0-anterior-insula-fc", "pairs found"), ("t0-posterior-insula-fc", "pairs found"), ("t1-posterior-insula-fc", "pairs in both groups")) for t in [one[c]]}).T.to_string())
''','sides-code')
C[47:47]=[n1,n2]
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git show HEAD:entries/cera-2014/reproduce_cera_2014.ipynb | python3 -c "
import json,sys;r=sys.stdin.read();n=json.loads(r);print(json.dumps(n,indent=1,ensure_ascii=False)+'\n'==r, [c.get('id') for c in n['cells'][:3]])"
python3 $TMPDIR/edit_code.py; git diff --stat
cat > $TMPDIR/tryit.py <<'E'
# run the notebook's code cells on the cached sessions
import sys,json,os,pickle,re,io,contextlib
sys.path.insert(0,'entries/cera-2014')
import matplotlib; matplotlib.use('Agg')
import insula_fc as fc
fc.load_all=lambda *a,**k: pickle.load(open(os.environ['TMPDIR']+'/results.pkl','rb'))
C=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))['cells']
skip=set(map(int,sys.argv[1].split(','))) if len(sys.argv)>1 and sys.argv[1] else set()
ns={'__name__':'nb'}
for i,c in enumerate(C):
    if c['cell_type']!='code' or i in skip: continue
    print('=== cell',i); sys.stdout.flush()
    s=''.join(c['source'])
    exec(compile(s,f'cell{i}','exec'),ns)
E
(time executed/cera-2014/.venv/bin/python $TMPDIR/tryit.py 3,7,8,10,11,13,14,15,16,17 > $TMPDIR/try.txt) 2>&1 | tail -20; tail -3 $TMPDIR/try.txt
```

```
True ['cell000', 'cell001', 'cell002']
 entries/cera-2014/reproduce_cera_2014.ipynb | 95 ++++++++++++++++++++++++++---
 1 file changed, 85 insertions(+), 10 deletions(-)

real	0m57.759s
user	0m53.355s
sys	0m1.126s
pirh-table1-clusters                        not_reproduced

Whole notebook: 1 min
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/=== cell 48/,/=== cell 50/' try.txt | cut -c1-260; grep -n "ipsilateral insula" try.txt; grep -n "Over all 80 rows" -A3 try.txt; awk '/Each claim in the main setting/,0' try.txt; python3 - <<'E'
import json
def outs(nb):
    return [''.join(o.get('text',[])) for c in nb['cells'] for o in c.get('outputs',[]) ]
old='\n'.join(outs(json.load(open('executed/cera-2014/reproduce_cera_2014.ipynb')))).splitlines()
new=set(l.rstrip() for l in open('try.txt'))
m=[l for l in old if l.strip() and l.rstrip() not in new]
print('old lines absent from new',len(m)); print('\n'.join(x[:150] for x in m[-15:]))
E
```

```
=== cell 48
One-sided: t(12) > 8.40, in place of 8.98
                             claim two-sided, main two-sided, F1K1 F1K2 F2K1 F2K2 two-sided, 40 rows one-sided, main one-sided, F1K1 F1K2 F2K1 F2K2 one-sided, 40 rows
             t0-anterior-insula-fc               n                        n n n n  {'n': 39, 'P': 1}               P                        P n n n {'n': 23, 'P': 17}
            t0-posterior-insula-fc               n                        n n n n          {'n': 40}               n                        n n n n  {'n': 39, 'P': 1}
anterior-posterior-patterns-differ               P                        P P P P          {'P': 40}               P                        P P P P          {'P': 40}
t1-anterior-insula-largely-similar               R                        R R P P {'P': 24, 'R': 16}               P                        P R P P  {'P': 32, 'R': 8}
 t1-anterior-insula-adds-stg-dlpfc               P                        P P n n {'P': 24, 'n': 16}               P                        P P n P  {'P': 33, 'n': 7}
            t1-posterior-insula-fc               n                        n n n n          {'n': 40}               n                        n n n n  {'n': 37, 'P': 3}

Counts behind the one-sided outcomes, main setting:
t0-anterior-insula-fc
 F  K              outcome  AIlh MODA  AIlh PLAC  AIrh MODA  AIrh PLAC  pairs found  of
F1 K1 partially_reproduced          3          3          4          4           14  28
F1 K2       not_reproduced          3          3          4          3           13  28
F2 K1       not_reproduced          3          3          3          3           12  28
F2 K2       not_reproduced          3          3          4          3           13  28
t0-posterior-insula-fc
 F  K        outcome  PIlh MODA  PIlh PLAC  PIrh MODA  PIrh PLAC  pairs found  of
F1 K1 not_reproduced          5          2          2          2           11  28
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_text.py <<'E'
import json,re
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
def find(start):
    k=[i for i,c in enumerate(C) if src(i).startswith(start)]; assert len(k)==1,(start,k); return k[0]

put(find('**Interleaved reading is ruled out.**'),'''**The files hold no interleaved lag.** Interleaved reading would put neighbouring slices about 0.8 s apart, with
opposite sign for pairs that start at an even and at an odd slice. Kept apart, both kinds of pair have a lag within
0.06 s of zero one slice apart, and within 0.13 s up to five slices apart, in all three signals, with coherence of
0.52 to 0.85. This rules out interleaved acquisition only if the images were not already corrected for slice timing
before they were deposited. The files do not say. Images corrected for their true order would show a lag near zero
whatever that order was. An earlier version of this check pooled the two kinds of pair, which cancel, and could
not show this.

**No shift and descending order are not separated.** Three slices apart, a sequential order gives
0.167 s. The in-plane movement shows at most 0.015 s, and the control shows that the measure returns
0.14 to 0.19 s when a lag of 0.167 s is put in. The mean signal shows 0.04 to 0.05 s, in the direction of
ascending order. This measure is nearer to no shift. The test that allows for a turn of the head is less clear.
Along j the best time per slice is -0.030 and -0.045 s below 0.2 Hz, nearer to descending order (-0.056) than
to zero, and along i it is -0.015 s, nearer to zero. Below 0.2 Hz the shares of the movement that no shift
and descending order leave unexplained differ by at most 0.004. The clear preference for no shift comes from the band of
0.2 to 0.29 Hz, and that band is pulled to zero, as breathing faster than 0.3 Hz is seen there with its lag
reversed. Ascending order leaves more unexplained than both in all six rows. Slow signals also lag between slices for reasons of their
own.

**Assumption.** The main setting applies no shift. The lags between pairs of slices are nearer to it than to any
order, and it is the choice that changes the deposited images least. Descending order is about as well supported, and it
changes one outcome: `t1-anterior-insula-largely-similar` becomes partial.
Descending order was the main setting before this check was corrected, and its maps and those of
ascending order had been seen then. No shift was chosen from the lags, before any group map was computed
with it. The test that allows for a turn of the head was added after those maps were seen, and did not change
the choice. Every claim is also run with each of the four orders.
''')

i=find('The T1w and EPI headers of a session disagree')
rep(i,'methods: matching the images at their header positions, and the coregistration.','methods: matching the images at their header positions (18 sessions, every third subject), and the\ncoregistration (51 sessions).')

i=find('**Result: not reproduced, resting on how the WM and CSF signals are taken.**')
rep(i,'**Result: not reproduced, resting on how the WM and CSF signals are taken.**','**Result: not reproduced, resting on a two-sided test and on how the WM and CSF signals are taken.**')
rep(i,'This does not show that the connections are absent.','''The maps are tested two-sided, which is the claims file's choice; the paper does not say. With a one-sided test
(t > 8.40) 14 pairs are found under F1 and K1, which would be partial, and 12 or 13 under the other three
readings. Corrected over 5000 voxels in place of 44207 (t > 7.26), 18 are found. Both are shown below.

This does not show that the connections are absent.''')
i=find('**Result: not reproduced.** 9 of the 28 pairs')
rep(i,'is a result about the threshold and not about absent connections.','''is a result about the threshold and not about absent connections. A one-sided test gives 11, still below the bound;
a correction over 5000 voxels gives 16, which would be partial.''')
s=src(i); put(i,s)

i=find('**Result: reproduced, resting on the value taken')
rep(i,'**Result: reproduced, resting on the value taken to the group level and on the slice order.**','**Result: reproduced, resting on the value taken to the group level, the slice order and a two-sided test.**')
rep(i,'\n\nThe support is weak.',''' A one-sided threshold
adds three pairs at T0 and loses two of the 14 at T1 (shown below), partial as well.

The support is weak.''')
i=find('**Result: not reproduced.** 10 of the 28 pairs are found')
rep(i,'At FDR q < 0.05 all 28 pairs are found.','At FDR q < 0.05 all 28 pairs are found. A one-sided\ntest gives 12, and a correction over 5000 voxels 16, which would be partial.')

# after the one-sided cell
k=find('SIDES = 1\n')
C.insert(k+1,{'cell_type':'markdown','id':'sides-result','metadata':{},'source':'''Under the main reading a one-sided test would change two of the six outcomes, both to partial: the anterior seeds' regions
at T0 (14 of 28 pairs, exactly the bound) and the similarity of their maps at T1 (12 of 14 kept). The other four stay as
they are. Over all 40 rows the first is partial in 17, and the two posterior claims in 1 and 3. The outcomes above keep the
two-sided test, as the claims file has it. Whether the paper's test had one side or two is a question for its authors.
'''.splitlines(keepends=True)})

i=find('### The nearest voxel to the coordinates of Table 2')
rep(i,'These are the clusters of Table 2 in the regions the claims name: the\ncontralateral insula, the cingulate, SFG, dlPFC, STG and SPL.','''These are the clusters of Table 2 in the regions the claims name: the
insula of both sides (clusters that also hold the IFG, putamen and STG, and for the posterior seeds often the pre
and postcentral gyri), the cingulate, SFG, dlPFC, STG and SPL.''')
i=find('The contralateral insula has a voxel above the threshold')
put(i,'The ipsilateral insula has a voxel above the threshold 1 to 10 mm from Table 2\'s coordinate in all 16 clusters\n(median 2 mm). '+src(i).replace('The contralateral insula has a voxel above the threshold 2 to 26 mm from Table 2\'s coordinate in 15 of its 16\nclusters','The contralateral insula has one 2 to 26 mm away in 15 of its 16 clusters\n'))

put(find('**Result: not reproduced, by one voxel'),'''**Result: not reproduced, by one voxel, resting on the value taken to the group level (F), how the runs are combined (K), the
slice timing and how the WM and CSF signals are taken.** One voxel passes FDR q < 0.02 for
PIlh, a decrease with the drug in the right precuneus (t = -6.92 at 6, -69, 36; q = 0.016). By the letter of the
criterion, which asks that no voxel passes, the claim of absence does not hold. No voxel passes for AIlh
(largest |t| 5.75) or AIrh (5.01), and none for PIlh under F1 with K2 or under F2. Of the four readings with FDR
in the main setting, only F1 with K1 fails; the other three would be reproduced.

The evidence is thin. Under F1 and K1 one to three voxels at the same place pass with descending order,
both interleaved orders, 140 volumes and the wider mask. None passes with ascending order (q = 0.024), or when the
tissue signals are unsmoothed (q = 0.112), the mask is eroded (q = 0.041) or both (q = 0.167).
With the fixed cut t > 3.93 (B2) 20, 14 and 105 voxels pass, 95 of the 105 for PIlh as decreases.

In the first run of this notebook, with descending order, no voxel passed and the outcome was reproduced. The
change of slice timing does not explain the difference, as descending order now gives three voxels too. A likely
explanation, which no output here shows, is that the first run placed the EPI on the T1w image from an
image corrected for descending order, and this one from the uncorrected image. In the one session compared, outside this
notebook, the two placements differ by about 0.1 mm.
''')

i=find('**Result: not reproduced.** No voxel passes FDR q < 0.02 for PIrh')
i=find('**Result: not reproduced.** There is no cluster under FDR')
rep(i,'distance from. No cluster lies within 6 mm of a Table 1 coordinate on each axis, in any of the 80 rows. With the\nfixed cut t > 3.93 the nearest positive voxel is 20 to 85 mm from the eleven coordinates under the main\nsetting, and 18 to 86 mm over all settings.',
'''distance from. No cluster lies within 6 mm of a Table 1 coordinate on each axis, in any of the 80 rows. With the
fixed cut t > 3.93 and F1 and K1, the nearest positive voxel is 20 to 85 mm from the eleven coordinates in the main
setting, and 18 to 86 mm over all settings. Over all 80 rows, every F and K reading included, it is 17 to 106 mm where there is a
positive voxel, and 42 rows have none.''')

i=find('## Summary')
rep(i,'threshold in any setting, and at the places of Table 1 there is no increase without a threshold either. The\nclaim','threshold in any setting. Without a threshold there is no evidence of an increase at the places of Table 1 either: the change\nis larger with the drug at one to three of the eleven, with p of 0.60 or more. The\nclaim')
rep(i,'voxel passes in six of the ten settings under the main reading, and small changes in the preprocessing decide it.','voxel, or one to three at the same place, passes in six of the ten settings under the main reading, where the claim\nfails, and in none with F2 or K2, where the claim holds.')
a=src(i); x=a.index('**What the outcomes rest on.**'); y=a.index('**How the analysis differs')
put(i,a[:x]+'''**What the outcomes rest on.** The tables above give each claim's outcome in every setting, and under every reading of
the claims file.

- Slice timing changes two outcomes under the main reading: the similarity of the anterior seeds' maps (reproduced, or partial with a
  sequential order) and the absence of an effect for the other seeds (not reproduced, or reproduced with ascending
  order). How the tissue signals are taken changes the same two.
- F2 in place of F1 makes the similarity of the anterior seeds' maps partial and the addition of the STG and dlPFC not
  reproduced. K2 in place of K1, or F2, makes the absence of an effect for the other seeds reproduced.
- B2 in place of B1 makes the absence of a difference at T0 not reproduced and the increase in the left insula and temporal
  pole partial. With K2 as well, the effect for the right posterior insula is partial.
- A one-sided test makes the anterior seeds' regions at T0 and the similarity of their maps partial. A Bonferroni correction over 5000
  voxels would make all three region claims partial.

'''+a[y:])
rep(i,'The use of 145 or 140 volumes, where the tissue','The use of 145 or 140 volumes, the sides of the within-group tests, where the tissue')
rep(i,'The images rule out interleaved reading and show little or no time between slices.','''The images show little or no time between slices. They
  hold no interleaved lag, which rules out interleaved acquisition only if they were not already corrected, and they do not separate no shift from
  descending order.''')
rep(i,'disagree by about 7 mm along z.','disagree by about 7 mm along z (coregistration of 51 sessions; 18 also matched without registration).')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

def frep(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
H='entries/cera-2014/insula_fc.py'
frep(H,'''# "none" leaves the data as they are. It is the main setting, because the time between slices, measured on
# the images, is nearer to zero than to that of any order (slice_series, rigid_lag and the notebook's data
# check). Descending order is the runner-up.''','''# "none" leaves the data as they are. It is the main setting, because the lags between pairs of slices are nearer
# to zero than to those of any order (slice_lag), and it changes the deposited images least. With turns of the head
# allowed for (rigid_lag), no shift and descending order are not separated. See the notebook's data check.''')
R='entries/cera-2014/README.md'
s=open(R).read(); x=s.index('- No voxel of the right'); y=s.index('- The regions connected')
open(R,'w').write(s[:x]+'''- No voxel of the right posterior insula's map passes the paper's FDR threshold in any setting. At the t > 3.93
  the paper also prints, 20 voxels pass in the main setting, 18 of them decreases.
- The claim that the other three seeds show no effect fails by one voxel, a decrease for the left posterior insula.
  Under the main reading the claim fails in six of ten settings and holds in four. It also holds when
  the runs are combined the other way (K2) or regression weights are used (F2). This outcome is fragile.
- The paper corrected for slice timing without giving the order, and the files do not give it. The images hold
  no interleaved lag, which rules out interleaved acquisition only if they were not already corrected before deposit.
  They do not separate no shift from descending order. The main setting applies no shift, and every claim is also
  run with four orders. With descending order the similarity of the anterior seeds' maps would be partial.
- The within-group maps are tested two-sided, the claims file's choice. One-sided, the anterior seeds' regions at
  T0 and the similarity of their maps would both be partial.
'''+s[y:])
frep(R,'Three points bear','Five points bear')
E
python3 $TMPDIR/edit_text.py && git diff entries/cera-2014/README.md | head -50; python3 - <<'E'
import json
C=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))['cells']
for i,c in enumerate(C):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and i in (26,29,40,46,49,50,52,55,81,86): print('==',i,s,'\n')
    import re
    if re.search(r'\u2014|\brather\b',s): print('BAD',i)
E
date -u
```

```
diff --git a/entries/cera-2014/README.md b/entries/cera-2014/README.md
index 9eeaa978..9ca95bdc 100644
--- a/entries/cera-2014/README.md
+++ b/entries/cera-2014/README.md
@@ -20,14 +20,19 @@ before and after modafinil (13) or placebo (13).
 A failure to reproduce here may be a failure of this attempt, not of the paper: see the
 reasoning and the differences from the paper's method.
 
-Three points bear on how to read these outcomes.
+Five points bear on how to read these outcomes.
 
-- No voxel of the right posterior insula's map passes the paper's threshold in any setting. The claim that the
-  other three seeds show no effect fails by one voxel, a decrease for the left posterior insula. It passes in six
-  of ten settings, so this outcome is fragile.
-- The paper corrected for slice timing without giving the order, and the files do not give it. The images rule
-  out interleaved reading and fit no time shift best, with descending order next. The main setting applies no
-  shift, and every claim is also run with four orders.
+- No voxel of the right posterior insula's map passes the paper's FDR threshold in any setting. At the t > 3.93
+  the paper also prints, 20 voxels pass in the main setting, 18 of them decreases.
+- The claim that the other three seeds show no effect fails by one voxel, a decrease for the left posterior insula.
[... 168 more lines not kept]
```

**Agent**

Text reads correctly against the outputs. Now the record: corrected notes, findings and round-1 responses, plus the round-2 entry.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_rec.py <<'E'
import json,re,textwrap,yaml
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    if s.startswith('The ipsilateral insula has a voxel'):
        s=s.replace('clusters\n (median','clusters (median'); c['source']=s.splitlines(keepends=True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

A='attempts/cera-2014-01.yaml'
t=open(A).read(); before=yaml.safe_load(t)
def rep(a,b,indent=4):
    """replace text whatever its line breaks, and wrap the paragraph's replacement"""
    global t
    pat=r'\s+'.join(re.escape(w) for w in a.split())
    m=re.findall(pat,t); assert len(m)==1,(len(m),a[:70])
    new=textwrap.fill(b,106,subsequent_indent=' '*indent,break_on_hyphens=False,break_long_words=False)
    t=re.sub(pat,lambda _:new,t)
# common deviations
rep('The time between slices, measured on the images, rules out interleaved reading and is nearer to zero than to a sequential order, with descending order next. Whether the images were corrected before deposit is not known.',
 'The images hold no interleaved lag, which excludes interleaved acquisition only if they were not already corrected before deposit, and that is not known. Lags between pairs of slices are nearer to zero than to a sequential order, but once turns of the head are allowed for, no shift and descending order are not separated. No shift changes the deposited images least. With descending order t1-anterior-insula-largely-similar would be partial.')
rep('- >-\n    sub-08 has no T1w image after treatment',
 '- >-\n    XX sub-08 has no T1w image after treatment') if False else None
k='  - >-\n    sub-08 has no T1w image after treatment'
assert t.count(k)==1
t=t.replace(k,'''  - >-
    The within-group maps are tested two-sided, the claims file's choice, as the paper does not say. The six
    claims on them are also judged one-sided.
'''+k)
# notes
rep('In the version reviewed in round 1, with descending slice order, 140 volumes gave 15 and the changed tissue signals 16, so the outcome depends on details the paper leaves open. The outcome is about the threshold',
 "In the version reviewed in round 1, with descending slice order, 140 volumes gave 15 and the changed tissue signals 16, so the outcome depends on details the paper leaves open. It also depends on the two-sided test, which is the claims file's choice. One-sided (t > 8.40) 14 pairs are found, which would be partial, and 12 or 13 under the other three readings. Corrected over 5000 voxels, 18 are found. The outcome is about the threshold")
rep('Questions for the paper\'s authors, what number of voxels the Bonferroni correction used,','Questions for the paper\'s authors, what number of voxels the Bonferroni correction used, whether the test was one-sided or two-sided,')
rep('26 of 28 are found, so this outcome too is about the threshold, not about absent connections.','26 of 28 are found, so this outcome too is about the threshold, not about absent connections. One-sided 11 are found, and corrected over 5000 voxels 16, which would be partial.')
rep('unsmoothed tissue signals (12 of 13), which would be partial. The support is weak.','unsmoothed tissue signals (12 of 13), which would be partial. So would a one-sided test, with 12 of 14 kept. The support is weak.')
rep('the MCC and SPL in none. At FDR q < 0.05 all 28 are found.','the MCC and SPL in none. At FDR q < 0.05 all 28 are found. One-sided 12 are found, and corrected over 5000 voxels 16, which would be partial.')
rep('or for PIlh under F1 with K2 or under F2. The evidence is thin.','or for PIlh under F1 with K2 or under F2, so of the four FDR readings of the claims file only F1 with K1 fails. The outcome rests on F1 and K1, on the slice timing and on how the tissue signals are taken. The evidence is thin.')
rep('The outcome was reproduced in round 1. It changed when the slice timing assumption was revised, which was decided before the new maps were computed. With descending order, the round 1 setting, three voxels now pass as well, because the placement of the EPI on the T1w image changed slightly.',
 'The outcome was reproduced in round 1. The revised slice timing assumption does not explain the change, as three voxels now pass with descending order, the round 1 setting, too. A likely explanation, which no output shows, is that the EPI is now placed on the T1w image from an uncorrected image, where round 1 used one corrected for descending order.')
rep('the nearest positive voxel is 20 to 85 mm from the eleven coordinates.','under F1 and K1 the nearest positive voxel is 20 to 85 mm from the eleven coordinates, and 17 to 106 mm over every setting and reading that has one.')
# findings
rep('Matching the two images at their header positions, without registration, gives an offset of the same sign and size.','Matching the two images at their header positions, without registration, gives an offset of the same sign and similar size (3 to 10 mm) in the 18 sessions tried, those of every third subject.')
rep('The images rule out interleaved reading and fit no time between slices best, with descending order next, which would be expected of images corrected before deposit but does not show it.',
 'The images hold no interleaved lag, which excludes interleaved acquisition only if they were not already corrected. They show little or no time between slices, and do not separate no shift from descending order.')
rep('the number of voxels of the Bonferroni correction; and the voxels','the number of voxels of the Bonferroni correction, and whether that test was one-sided or two-sided; and the voxels')
# round 1
rep('Two of its points concern all claims. On the analysed mask','Three of its points concern all claims. On slice order (problem 1), it found that the check summed over all neighbouring pairs, where the odd-to-even and even-to-odd pairs of interleaved data have lags of opposite sign and largely cancel, so that interleaved acquisition was not excluded; the reply is under drug-effect-pirh. On the analysed mask')
rep('interleaved reading is ruled out, and no shift fits best with descending order next. Every','no interleaved lag is found, and no shift was taken as the main setting, with descending order next (round 2 corrected how strongly this was put). Every',6)
rep('Outcome changed to not_reproduced. In reply to problem 1 the main setting no longer corrects for descending order but applies no shift, chosen from the measured lags before any group map was computed with it. One voxel then passes',
 'Outcome changed to not_reproduced after this round, so the agreement recorded here is with the earlier outcome, reproduced. In reply to problem 1 the main setting no longer corrects for descending order but applies no shift, chosen from the measured lags before any group map was computed with it. That does not explain the change, as descending order now fails too. In the revised version one voxel passes',6)
rep('The same is given for the clusters of Table 2 in the regions the claims name. Table 2\'s other clusters','The same is given for clusters of Table 2, at first without those of the ipsilateral insula, which round 2 pointed out and which are now added. Table 2\'s other clusters',6)
# round 2
V=[
('t0-no-group-difference','No voxel passes FDR in any setting, with the pooled or the two-sample error (cell 22).','No change.'),
('t0-anterior-insula-fc','11 of 28 pairs, where 14 would be partial (cell 25). One assumption is not stated. The outcome depends on the two-sided test. Cell 33 shows that one-sided Bonferroni (t > 8.40) gives 14 of 28 pairs, which is partial. The claims file marks two-sided testing as its own choice. Correcting over 5000 voxels would make all three region claims partial (18, 16 and 16 pairs). Cell 26 and the notes should say this.',
 'No change of outcome, as the claims file sets the two-sided test. The conclusion, the notes, a deviation, the summary and the README now state the dependence, and the finding on open methods asks the authors. A new cell judges all six claims on within-group maps one-sided, in every setting and reading. It shows that one more outcome would change, t1-anterior-insula-largely-similar.'),
('t0-posterior-insula-fc','9 of 28 pairs, at most 13 (cell 28). Correcting over 5000 voxels would make it partial (16 pairs).','No change of outcome. The conclusion and the notes now give the counts one-sided (11) and over 5000 voxels (16).'),
('anterior-posterior-patterns-differ','6 of 8 comparisons. All 40 rows are partial (cell 36).','No change. It stays partial with a one-sided test, in all 40 rows.'),
('t1-anterior-insula-largely-similar','11 of 11 pairs (cell 39). F2, and both sequential orders under F1/K1, give partial. The slice-timing wording matters for this claim, which becomes partial under descending order.',
 'No change of outcome. The slice timing text now says that no shift and descending order are not separated, and that this outcome would be partial under descending order. The new one-sided cell shows that a one-sided test would also make it partial (12 of 14 pairs kept); the conclusion and the notes say so.'),
('t1-anterior-insula-adds-stg-dlpfc','4 of 8 pairs, exactly at the bound (cell 42). F2 gives not reproduced.','No change. A one-sided test gives the same outcome under F1 and K1.'),
('t1-posterior-insula-fc','10 of 28 pairs, and 6 of 14 in either group (cell 45). Correcting over 5000 voxels would make it partial (16 pairs).','No change of outcome. The conclusion and the notes now give the counts one-sided (12) and over 5000 voxels (16).'),
('no-drug-effect-other-seeds','One PIlh voxel passes (q = 0.016), and the criterion allows none (cell 51). Of the four B1 readings in the main setting, only F1/K1 fails. It needs the corrected account of why it changed, the README sentence fixed, and F and K named among what it rests on. Descending order, the round-1 setting, now also fails, with three voxels, so the revised assumption does not explain the change. The difference in EPI placement should be given as a likely explanation, as no output shows it.',
 'No change of outcome. The notes, the conclusion and the response to round 1 no longer give the slice timing as the reason for the change, and give the EPI placement as a likely explanation that no output shows. The README now says that the claim fails in six of ten settings and holds in four. F and K are named in the heading of the conclusion, the notes, the summary and the README, and a new table gives every claim under every F, K and B reading.'),
('drug-effect-pirh','No PIrh voxel passes FDR in any of the 40 rows (cell 54). The README sentence that no voxel passes the paper\'s threshold holds for FDR only, as 20 voxels pass the t > 3.93 that the paper also prints, in the main setting.',
 'No change of outcome. The README now says FDR threshold, and that 20 voxels pass t > 3.93, 18 of them decreases.'),
('pirh-sfg-putamen-acc-bilateral','One voxel in 80 rows (cell 60).','No change.'),
('pirh-right-mtg','No voxel in 80 rows (cell 63).','No change.'),
('pirh-left-insula-temporal-pole','Nothing passes B1. B2 would be partial (cell 66).','No change.'),
('pirh-mcc-increase','No voxel in 80 rows (cell 69).','No change.'),
('pirh-table1-only-regions','No voxel in 80 rows (cell 72).','No change.'),
('pirh-table1-clusters','No cluster in place in any row (cell 75). "18 to 86 mm over all settings" covers F1/K1 only. Cell 77 shows a slightly larger change with the drug at one place, and at one to three places across settings, so the summary can say "no evidence of an increase" but not that there is none. Cell 48 leaves out the ipsilateral insula clusters, which hold the IFG, putamen and precentral gyrus that the claims name.',
 'No change of outcome. The conclusion says that 18 to 86 mm is for F1 and K1, and the distances over every reading are now computed (17 to 106 mm). The summary now says no evidence of an increase. The 16 ipsilateral insula clusters of Table 2 are added to the table of distances; each has a voxel above the threshold within 1 to 10 mm.'),
]
reviewed='''The full executed notebook with the conclusions and the summary, the helper module, the README, the attempt record and the claims file, with the paper's text. The verifier agreed with all 15 outcomes, and ran the slice timing helpers on synthetic data. It did not download the images or rerun the notebook. Its report is transcripts/cera-2014/verifier-2-report.md. It found no place where the claims file misreads the paper. It reviewed no finding as critical, as none is rated so, and would raise none to critical. Its main point on all claims is that the evidence for applying no slice timing shift was described too strongly. The images rule out an interleaved lag in the files as deposited, not interleaved acquisition, as the files may have been corrected before deposit, and no shift and descending order cannot be separated. The README, the data check, the summary, the deviation, the finding and the helper's comment now say this, and the lowest coherence is corrected to 0.52. Finding 1 now says that the match without registration was made on 18 sessions. Cell numbers in the reasons are those of the version reviewed.'''
def block(key,s,ind):
    return ' '*ind+f'{key}: >-\n'+textwrap.fill(s,106,initial_indent=' '*(ind+2),subsequent_indent=' '*(ind+2),break_on_hyphens=False,break_long_words=False)+'\n'
out={o['claim']:o['outcome'] for o in before['outcomes']}
assert [v[0] for v in V]==list(out)
t=t.rstrip('\n')+"\n- date: '2027-01-01'\n  kind: agent\n  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)\n"+block('reviewed',reviewed,2)+'  results:\n'
for c,r,resp in V:
    t+=f'  - claim: {c}\n    agrees: true\n    outcome: {out[c]}\n'+block('reason',r,4)+block('response',resp,4)
open(A,'w').write(t)
d=yaml.safe_load(t)
assert [o['outcome'] for o in d['outcomes']]==[o['outcome'] for o in before['outcomes']]
assert [(f['kind'],f.get('severity')) for f in d['findings']]==[(f['kind'],f.get('severity')) for f in before['findings']]
assert '\u2014' not in t and not re.search(r'\brather\b',t)
E
python3 $TMPDIR/edit_rec.py && python tools/entry.py check entries/cera-2014; git diff attempts | grep '^[-+]' | head -150; date -u
```

```
0 error(s)
--- a/attempts/cera-2014-01.yaml
+++ b/attempts/cera-2014-01.yaml
-    without the order, and the files do not give it. The time between slices, measured on the images, rules
-    out interleaved reading and is nearer to zero than to a sequential order, with descending order next.
-    Whether the images were corrected before deposit is not known. Every claim is also run with descending,
+    without the order, and the files do not give it. The images hold no interleaved lag, which excludes interleaved acquisition only if they were not already
+    corrected before deposit, and that is not known. Lags between pairs of slices are nearer to zero than
+    to a sequential order, but once turns of the head are allowed for, no shift and descending order are
+    not separated. No shift changes the deposited images least. With descending order
+    t1-anterior-insula-largely-similar would be partial. Every claim is also run with descending,
+  - >-
+    The within-group maps are tested two-sided, the claims file's choice, as the paper does not say. The six
+    claims on them are also judged one-sided.
-    eroded mask and both give 13 each. In the version reviewed in round 1, with descending slice order, 140
-    volumes gave 15 and the changed tissue signals 16, so the outcome depends on details the paper leaves
-    open. The outcome is about the threshold, not about absent connections. At FDR q < 0.05 all 28 pairs are
+    eroded mask and both give 13 each. In the version reviewed in round 1, with descending slice order, 140 volumes gave 15 and the changed
+    tissue signals 16, so the outcome depends on details the paper leaves open. It also depends on the
+    two-sided test, which is the claims file's choice. One-sided (t > 8.40) 14 pairs are found, which
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/wrap.py <<'E'
import yaml,textwrap,re
A='attempts/cera-2014-01.yaml'; t=open(A).read(); d=yaml.safe_load(t)
L=t.split('\n'); out=[]; i=0
while i<len(L):
    out.append(L[i]); m=re.search(r'>-$',L[i]); i+=1
    if m:
        j=i; ind=len(L[i])-len(L[i].lstrip())
        while j<len(L) and L[j].strip() and len(L[j])-len(L[j].lstrip())>=ind: j+=1
        b=L[i:j]
        if max(map(len,b))>112:
            b=textwrap.fill(' '.join(x.strip() for x in b),106,initial_indent=' '*ind,subsequent_indent=' '*ind,break_on_hyphens=False,break_long_words=False).split('\n')
        out+=b; i=j
n='\n'.join(out); assert yaml.safe_load(n)==d; open(A,'w').write(n)
E
python3 $TMPDIR/wrap.py; awk 'length>125' attempts/cera-2014-01.yaml | cut -c1-90
rm $TMPDIR/results.pkl
python tools/entry.py all entries/cera-2014 2>&1 | tail -15; date -u
```

```
11.3 mm along z, always in the same direction. Matching the two images at their header
    and similar size (3 to 10 mm) in the 18 sessions tried, those of every third subject. 
    analysis that overlays the images by their headers is off by nearly two EPI slices; on
  statement: The paper leaves open details that decide outcomes here. Questions for its au
    were acquired, and whether the deposited images are already corrected for it; whether 
    three runs of a session were combined; whether WM and CSF signals were taken before or
    volumes were used; the number of voxels of the Bonferroni correction, and whether that
  statement: The printed threshold, "q<0.02 corresponding to t>3.93", and Table 1 are hard
    at t(24) = 3.93 means that 1.6% (one-sided) to 3.1% (two-sided) of the tested voxels p
    volume tested here. Table 1's clusters sum to 8.4 cm3 if its voxels are 1 mm and 228 c
  statement: The tables' voxel counts cannot be in the 3 mm voxels of the Methods, as Tabl
    which would be 2.5 litres. Table 1 also prints the y coordinate of the right middle te
Installed kernelspec registry-cera-2014 in executed/cera-2014/.venv/share/jupyter/kernels/registry-cera-2014
0 error(s)
pass  reproduce_cera_2014.ipynb  (2909 s)
Fri Jan  1 10:38:06 UTC 2027
```

**Agent**

The clean run passed in 48 min. I'm now comparing its outputs with the previous run and with the outputs behind my text.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,os
T=os.environ['TMPDIR']
def outs(nb): return '\n'.join(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) for c in nb['cells'] for o in c.get('outputs',[])).splitlines()
new=outs(json.load(open('executed/cera-2014/reproduce_cera_2014.ipynb')))
ns={l.rstrip() for l in new}
old=open(T+'/nb.txt').read()
oldout=[]; on=False
for l in old.splitlines():
    if l.startswith('=== '): on=False
    elif l=='--- out': on=True
    elif on: oldout.append(l)
print('previous-run lines missing from this run:'); print('\n'.join(l[:160] for l in oldout if l.strip() and l.rstrip() not in ns))
tr=[l.rstrip() for l in open(T+'/try.txt') if l.strip() and not l.startswith('=== ')]
print('cached-run lines missing from this run:'); print('\n'.join(l[:160] for l in tr if l not in ns))
E
python3 $TMPDIR/cmp.py
python tools/entry.py check entries/cera-2014; git status --short entries attempts questions claims; git diff --stat
python3 -c "
import json;print(sum(bool(c.get('outputs')) for c in json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))['cells']))"
```

```
previous-run lines missing from this run:
52 sessions of ds000133 snapshot 00001 preprocessed in 45 min
cached-run lines missing from this run:
52 sessions of ds000133 snapshot 00001 preprocessed in 0 min
Whole notebook: 1 min
0 error(s)
 M attempts/cera-2014-01.yaml
 M entries/cera-2014/README.md
 M entries/cera-2014/insula_fc.py
 M entries/cera-2014/reproduce_cera_2014.ipynb
 attempts/cera-2014-01.yaml                  | 335 +++++++++++++++++++++-------
 entries/cera-2014/README.md                 |  19 +-
 entries/cera-2014/insula_fc.py              |   6 +-
 entries/cera-2014/reproduce_cera_2014.ipynb | 223 +++++++++++++-----
 4 files changed, 440 insertions(+), 143 deletions(-)
0
```

**Agent**

The round-2 revision of `cera-2014-01` is done. No outcome changed, and no changes are proposed for a third round. `python tools/entry.py all entries/cera-2014` passes with 0 errors; the notebook took 48 minutes. Every number from the previous run came out the same, and the conclusions match them. Nothing is committed.

**Outcomes:** the verifier agreed with all 15: 2 reproduced, 2 partially reproduced and 11 not reproduced.

**Outputs added**
- **One-sided test:** the six claims on within-group maps are now also judged one-sided, in every setting and reading.
  - `t0-anterior-insula-fc` would become partial (14 of 28 pairs), as the verifier said.
  - `t1-anterior-insula-largely-similar` would also become partial (12 of 14 pairs kept), which the report did not mention.
  - Both outcomes stay, because the claims file sets a two-sided test. The dependence is now stated wherever it matters.
- **Table 2 distances:** the 16 ipsilateral insula clusters are added. Each has a voxel above the threshold within 1 to 10 mm.
- **Table 1 distances:** these now cover all 80 rows (17 to 106 mm), not only F1/K1.
- **Readings table:** every claim is shown under each F, K and B reading.

**Text corrected**
- **Slice timing:** interleaved acquisition is excluded only if the files were not corrected before deposit. No shift and descending order are not separated. The lowest coherence is 0.52, not 0.56.
- **`no-drug-effect-other-seeds`:**
  - The slice timing change no longer appears as the reason the outcome changed after round 1. The EPI placement is given as a likely explanation that no output shows.
  - The README now says the claim fails in six of ten settings and holds in four.
  - F and K are named among what the outcome rests on.
- **Smaller points:**
  - The README says "FDR threshold" and gives the 20 voxels above t > 3.93.
  - The summary says "no evidence of an increase".
  - Finding 1 says the match without registration used 18 sessions.
- **Round 1 record:** three responses and the description of what was reviewed are corrected. The verifier's reasons and `agrees` values are untouched.

**Not done**
- I did not test whether the EPI placement caused the `no-drug-effect-other-seeds` change. That would mean preprocessing every session again with the round-1 placement, and no outcome depends on it.
- There is no questions file, because the verifier found no misreading of the paper.
- The round has no `findings` block, because no finding is rated `critical`.

## End of run

34 turns, 101 minutes, $2.29 at API prices, result: success.
