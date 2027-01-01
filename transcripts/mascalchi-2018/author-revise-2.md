# mascalchi-2018 · author-revise-2 · run 53110845669

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/mascalchi-2018 transcripts/mascalchi-2018 questions paper; wc docs/protocol.md; cat transcripts/mascalchi-2018/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9859e0b7-34c7-4884-ba2b-86c5f1bd05bc/tool-results/b0qqm7nkh.txt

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
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9859e0b7-34c7-4884-ba2b-86c5f1bd05bc/tool-results/bm9o5ef6l.txt

Preview (first 2KB):
Fri Jan  1 08:28:52 UTC 2027
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9859e0b7-34c7-4884-ba2b-86c5f1bd05bc/tool-results/b0qqm7nkh.txt",
 "allow_large": true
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
ls -la transcripts/mascalchi-2018; wc transcripts/mascalchi-2018/verifier-2-report.md; cat transcripts/mascalchi-2018/verifier-2-report.md
```

```
total 604
drwxr-xr-x   2 runner runner   4096 Jan  1 08:15 .
drwxr-xr-x 720 runner runner  24576 Jan  1 08:15 ..
-rw-r--r--   1 runner runner   5238 Jan  1 08:15 author-report.md
-rw-r--r--   1 runner runner   3247 Jan  1 08:15 author-revise-1-report.md
-rw-r--r--   1 runner runner 129412 Jan  1 08:15 author-revise-1.md
-rw-r--r--   1 runner runner 268624 Jan  1 08:15 author.md
-rw-r--r--   1 runner runner   2708 Jan  1 08:15 claims-check-report.md
-rw-r--r--   1 runner runner  28384 Jan  1 08:15 claims-check.md
-rw-r--r--   1 runner runner   2963 Jan  1 08:15 claims-report.md
-rw-r--r--   1 runner runner  41775 Jan  1 08:15 claims.md
-rw-r--r--   1 runner runner   9428 Jan  1 08:15 verifier-1-report.md
-rw-r--r--   1 runner runner  27733 Jan  1 08:15 verifier-1.md
-rw-r--r--   1 runner runner   8813 Jan  1 08:15 verifier-2-report.md
-rw-r--r--   1 runner runner  33435 Jan  1 08:15 verifier-2.md
 106 1537 8813 transcripts/mascalchi-2018/verifier-2-report.md
**Verifier report, round 2: mascalchi-2018**

I checked the printed outputs, figures, `sca2.py`, claims file, README, attempt record and paper text. I did not re-run anything. Cell numbers are indices in the present notebook, counted from 0.

[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep mascalchi; ls executed | grep mascalchi; ls questions | grep mascalchi; wc -c attempts/mascalchi* claims/mascalchi*; cat entries/mascalchi-2018/entry.yaml entries/mascalchi-2018/README.md; ls -la ~ data 2>/dev/null | head -40; nproc; free -g; df -h .
```

```
mascalchi-2018-02.yaml
mascalchi-2018
26313 attempts/mascalchi-2018-02.yaml
32447 claims/mascalchi-2018.yaml
58760 total
schema_version: 1
name: mascalchi-2018
type: reproduction
title: Diffusion histograms of the brainstem and cerebellum in SCA2 (Mascalchi et al. 2018)
description: Tests the findings of Mascalchi et al. (2018) on OpenNeuro ds001378, which holds T1 and
  diffusion-weighted images of nine SCA2 patients and sixteen controls, each scanned twice. Every scan is
  segmented, corrected for motion, fitted with a tensor by RESTORE and reduced to histograms of five
  diffusion indices in the cerebrum and the brainstem-cerebellum, which are compared between groups at
  baseline, at follow-up and in their rates of change. SynthSeg stands in for FreeSurfer with manual
  edits. The clinical scores are not in the dataset, so the claims that need them are blocked.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_mascalchi_2018.ipynb
  title: Reproducing Mascalchi et al. (2018) from OpenNeuro ds001378
[... 90 more lines not kept]
```

**Agent**

The entry here may not be the one the verifier reviewed: the report names `sca2.py` and different outcomes from this README. I'll check the record, the executed copies and the round-1 material.

**Agent calls Bash**

```bash
cat attempts/mascalchi-2018-02.yaml
```

```
schema_version: 3
id: mascalchi-2018-02
datasets:
- archive: openneuro
  id: ds001378
  version: '00003'
  doi: 10.18112/openneuro.ds001378.v00003
  relation: primary
paper: doi:10.1371/journal.pone.0200258
date: 2027-01-01
entry: mascalchi-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR executed/mascalchi-2018 2>/dev/null; ls executed | head; cat questions/mascalchi-2018.yaml papers/datasets/mascalchi-2018.yaml; cat transcripts/mascalchi-2018/author-revise-1-report.md transcripts/mascalchi-2018/author-report.md; grep -rl "sca2.py\|sca2dti" --include=* entries attempts transcripts tools docs executed 2>/dev/null | head -20
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/mascalchi-2018/reproduce_mascalchi_2018.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c['metadata'].get('tags'),repr(''.join(c['source'])[:110]))
E
git status 2>&1 | head; cat tools/blind.sh | head -60; cat docs/agents/author-revise-2.md 2>/dev/null; ls docs/agents
```

```
<persisted-output>
Output too large (3MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9859e0b7-34c7-4884-ba2b-86c5f1bd05bc/tool-results/bdvqg6iuz.txt

Preview (first 2KB):
executed/mascalchi-2018:
total 1608
drwxr-xr-x 4 runner runner    4096 Jan  1 08:03 .
drwxr-xr-x 3 runner runner    4096 Jan  1 08:28 ..
-rw-r--r-- 1 runner runner     323 Jan  1 08:02 .clean-run.json
drwxr-xr-x 6 runner runner    4096 Jan  1 07:19 .venv
drwxr-xr-x 2 runner runner    4096 Jan  1 08:04 handover
-rw-r--r-- 1 runner runner 1621306 Jan  1 08:02 reproduce_mascalchi_2018.ipynb
-rw-r--r-- 1 runner runner     177 Jan  1 08:02 result.json

executed/mascalchi-2018/.venv:
total 36
drwxr-xr-x 6 runner runner 4096 Jan  1 07:19 .
drwxr-xr-x 4 runner runner 4096 Jan  1 08:03 ..
-rw-r--r-- 1 runner runner    1 Jan  1 07:19 .gitignore
-rw-r--r-- 1 runner runner    0 Jan  1 07:19 .lock
[... 27 more lines not kept]
```

```
0 markdown None '# Diffusion histograms of the brainstem and cerebellum in SCA2 (Mascalchi et al. 2018)\n\n**Paper.** Mascalchi M'
1 code None 'import io\nimport time\nimport warnings\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport matplotlib.pyp'
2 code None '# the files read, with their checksums in the snapshot (git-annex keys with an MD5, git blob SHA-1 for small f'
3 markdown None '## Data check\n\n`participants.tsv` and the gradient tables first, then every image is read and processed once ('
4 code ['sanity', 'finding-intervals'] 'years = people["days_interval_between_ses01_and_ses02"] / 365.25\nfor g, paper in (("CONTROL", "16: 7 f, 9 m; a'
5 code ['finding-no-clinical-data'] 'print("columns of participants.tsv:", [people.index.name, *people.columns])\ntables = [f for f in files if f.en'
6 code ['finding-missing-directions'] 'gradients = {x: (s.read_table(files[f"{x[0]}/{x[1]}/dwi/{x[0]}_{x[1]}_dwi.bval"])[0],\n                 s.read_'
7 code ['finding-t1-orientation'] 'import nibabel as nib\nt1, affine, zooms = s.read_image(files["sub-control01/ses-01/anat/sub-control01_ses-01_T'
8 markdown None '### Processing every examination\n\n`run_session` does, for each examination: segmentation of the T1 image (Synt'
9 code None 'net = s.SynthSeg()\nprint("SynthSeg 1.0 weights, MD5", net.md5)\npool, reader = ThreadPoolExecutor(4), ThreadPoo'
10 markdown None '### Checks on the processed images\n\n- Ventricle MD: free water at body temperature has an MD near 3 x 10^-3 mm'
11 code ['sanity'] 'info = pd.DataFrame({x: r["info"] for x, r in results.items()}).T\nvol = pd.DataFrame({x: r["volumes"] for x, r'
12 code ['sanity'] '# Are the two examinations of a subject the same person, and in order? Match by the volumes of the segmented s'
13 code None 'fig, axes = plt.subplots(5, 10, figsize=(20, 8.5))\nfor ax, (x, r) in zip(axes.flat, results.items()):\n    im, '
14 markdown None '**What the checks show.** Counts and sexes of the subjects match the paper. The
[... 121 more lines not kept]
```

**Agent**

The record has no `verifications` and its outcomes differ from the ones the verifier lists. I need to know whether the report describes this entry at all.

**Agent calls Bash**

```bash
cd transcripts/mascalchi-2018; cat author-report.md; echo =======; cat author-revise-1-report.md; echo ======; cat verifier-1-report.md; echo =====; cat claims-report.md claims-check-report.md; cd ../..; ls questions/mascalchi-2018* ; cat papers/datasets/mascalchi-2018.yaml docs/agents/author-revise.md
```

```
The repeat attempt at `mascalchi-2018` is finished. The final clean run passed, `entry.py check` gives 0 errors with the record in place, and the handover is built. Nothing was committed, and I saw no earlier attempt's results.

Of the 16 claims, 10 are reproduced (one rests on an assumption), 2 partially, 2 are not reproduced and 2 are blocked.

## 1. Outcomes

Values are controls, then SCA2, and p is corrected. Diffusivities are in 10^-3 mm2/s. BC is the brainstem-cerebellum.

| Claim | Outcome | Result |
|---|---|---|
| `baseline-bc-diffusivity-medians` | partially reproduced | MD 0.819, 1.246; AD 1.055, 1.460; RD 0.713, 1.154; all p 2.9e-05; 2 of 6 values within tolerance |
| `baseline-bc-fa-median` | reproduced | 0.198, 0.142; p 2.9e-05 |
| `baseline-bc-mo-median` | reproduced | 0.355, 0.245; p 0.008 (the paper has p < 0.001) |
| `baseline-bc-diffusivity-peak-locations` | reproduced | all 6 values within tolerance; largest p 1.1e-03 |
| `baseline-bc-fa-peak-location` | reproduced | 0.152, 0.121; p 5.2e-04 |
| `baseline-bc-fa-peak-height` | reproduced | 0.133, 0.191; p 2.9e-05 |
| `baseline-bc-diffusivity-mo-peak-heights` | partially reproduced | all four lower in SCA2; 3 of 8 values within tolerance |
| `baseline-bc-mo-peak-location-same` | reproduced | 0.917 in both groups |
| `baseline-cerebrum-no-difference` | reproduced, on an assumption | smallest p 0.056; 0.045 under the other reading |
| `fig3b-mo-negative-values` | reproduced | SCA2 higher in 12 of 12 bins |
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/mascalchi-2018/.clean-run.json executed/mascalchi-2018/result.json; ls -la executed/mascalchi-2018/handover; cd transcripts/mascalchi-2018; for f in author author-revise-1 verifier-1 verifier-2; do echo "$f: sca2.py $(grep -c 'sca2\.py' $f.md) sca2dti $(grep -c sca2dti $f.md) -02.yaml $(grep -c 'mascalchi-2018-02' $f.md) -01 $(grep -c 'mascalchi-2018-01' $f.md)"; head -12 $f.md | cut -c1-400; done
```

```
{
 "entry": "mascalchi-2018",
 "hash": "28495005da972effecb3a1b47c95d61f83e1eb6afc8e7bb2bd6c4bae40a1f6ea",
 "finished": 1798790563,
 "results": [
  {
   "notebook": "reproduce_mascalchi_2018.ipynb",
   "ok": true,
   "seconds": 2588,
   "sha256": "0e71c56281f08f479df9ede81b0816dd6f632e20afd15b71a4f6ac5c78036897"
  }
 ]
}
{
 "entry": "mascalchi-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_mascalchi_2018.ipynb",
   "ok": true,
[... 63 more lines not kept]
```

**Agent**

The verifier's round-2 report appears to be about a different attempt, `mascalchi-2018-01`. I'll confirm that, and look for how it got here, before touching anything.

**Agent calls Bash**

```bash
cd  grep -n 'mascalchi-2018-0[12]' transcripts/mascalchi-2018/*.md | cut -c1-260; echo ----; sed -n 60,140p tools/blind.sh; echo ----; ls -d transcripts/*/attempt-* | head; grep -n "sca2" transcripts/mascalchi-2018/verifier-2.md | cut -c1-200 | head; grep -rn "verifier-.*report\|attempt-" docs/pipeline.md | head -20
```

```
transcripts/mascalchi-2018/author-report.md:71:The record is `attempts/mascalchi-2018-02.yaml`, the entry is in `entries/mascalchi-2018`, and the verifier's files are in `executed/mascalchi-2018/handover`.
transcripts/mascalchi-2018/author-revise-1-report.md:1:The round 1 revision for `mascalchi-2018-01` is done, and no outcomes changed. The verifier agreed with all 16, and they stand at 10 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. The 
transcripts/mascalchi-2018/author-revise-1.md:98:cat attempts/mascalchi-2018-01.yaml
transcripts/mascalchi-2018/author-revise-1.md:103:id: mascalchi-2018-01
transcripts/mascalchi-2018/author-revise-1.md:1705:p="attempts/mascalchi-2018-01.yaml"; d=yaml.safe_load(open(p)); O={o["claim"]:o for o in d["outcomes"]}
transcripts/mascalchi-2018/author-revise-1.md:1780:python3 $TMPDIR/rec.py; git diff --stat; sed -n 1,45p attempts/mascalchi-2018-01.yaml; grep -n "rather\|—" attempts/mascalchi-2018-01.yaml
transcripts/mascalchi-2018/author-revise-1.md:1796: attempts/mascalchi-2018-01.yaml                    | 937 ++++++++++++---------
transcripts/mascalchi-2018/author-revise-1.md:1803:id: mascalchi-2018-01
transcripts/mascalchi-2018/author-revise-1.md:1842:import yaml;d=yaml.safe_load(open('attempts/mascalchi-2018-01.yaml'));from collections import Counter;print(Counter(o['outcome'] for o in d['outcomes']),len(d['verifications'][0]['results']),len(d['findings'])
transcripts/mascalchi-2018/author-revise-1.md:1871:The round 1 revision for `mascalchi-2018-01` is done, and no outcomes changed. The verifier agreed with all 16, and they stand at 10 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. The clea
transcripts/mascalchi-2018/author.md:3771:I am the **author** of a **blind repeat attempt** in the reproduction registry (repo checked out at ` paper key `mascalchi-2018`, doi:10.1371/journal.pone.0200258, dataset OPENNEURO:ds001378 snapshot 00003 (DOI 10.1811
transcripts/mascalchi-2018/author.md:3798:**
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/mascalchi-2018 2>&1 | tail -15; python3 - <<'E'
import json
nb=json.load(open('executed/mascalchi-2018/reproduce_mascalchi_2018.ipynb'))
print(len(nb['cells']))
for i in (19,52,55,58):
    for o in nb['cells'][i].get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(i,''.join(t)[:1800])
E
date -u
```

```
0 error(s)
61
19 MD median         controls  0.819 (IQR 0.034, range 0.745 to 0.971); paper 0.8 +/- 0.03: within
MD median         SCA2      1.246 (IQR 0.212, range 1.039 to 1.675); paper 1.11 +/- 0.12: OUTSIDE
   p = 9.8e-07; corrected: a 2.9e-05, b 1.5e-05, c 5.9e-05
AD median         controls  1.055 (IQR 0.043, range 0.961 to 1.249); paper 1.0 +/- 0.05: OUTSIDE
AD median         SCA2      1.460 (IQR 0.184, range 1.249 to 1.886); paper 1.3 +/- 0.12: OUTSIDE
   p = 9.8e-07; corrected: a 2.9e-05, b 1.5e-05, c 5.9e-05
RD median         controls  0.713 (IQR 0.036, range 0.645 to 0.849); paper 0.7 +/- 0.03: within
RD median         SCA2      1.154 (IQR 0.217, range 0.951 to 1.575); paper 1.03 +/- 0.11: OUTSIDE
   p = 9.8e-07; corrected: a 2.9e-05, b 1.5e-05, c 5.9e-05
medians (controls, SCA2) and corrected p in every reading and variant:
   main                   MD 0.819, 1.246, p 2.9e-05; AD 1.055, 1.460, p 2.9e-05; RD 0.713, 1.154, p 2.9e-05 
   M1(b) no deep gray     MD 0.819, 1.246, p 2.9e-05; AD 1.055, 1.460, p 2.9e-05; RD 0.713, 1.154, p 2.9e-05 
   M4(b) trilinear        MD 0.820, 1.251, p 2.9e-05; AD 1.056, 1.464, p 2.9e-05; RD 0.713, 1.158, p 2.9e-05 
   M5(b) tensor voxels    MD 0.832, 1.258, p 2.9e-05; AD 1.068, 1.470, p 5.1e-05; RD 0.726, 1.165, p 2.9e-05 
   M5(c) above zero       MD 0.834, 1.259, p 2.9e-05; AD 1.069, 1.470, p 5.1e-05; RD 0.730, 1.166, p 2.9e-05 
   air noise level        MD 0.820, 1.246, p 2.9e-05; AD 1.063, 1.461, p 2.9e-05; RD 0.711, 1.149, p 2.9e-05   (decides nothing)
   BET 0.3                MD 0.821, 1.249, p 2.9e-05; AD 1.057, 1.463, p 5.1e-05; RD 0.715, 1.158, p 2.9e-05   (decides nothing)
   BET 0.7                MD 0.818, 1.245, p 2.9e-05; AD 1.047, 1.459, p 2.9e-05; RD 0.712, 1.153, p 2.9e-05   (decides nothing)
[... 79 more lines not kept]
```

**Agent**

I changed nothing and recorded no verification round. The report I was given reviews a different attempt: `verifier-2-report.md` is about `mascalchi-2018-01`, and this attempt is `mascalchi-2018-02`. I found no verifier report for `-02`, in round 1 or round 2.

## How I know
- **Record reviewed:** the round-2 verifier's transcript opens `mascalchi-2018-01.yaml` and `sca2.py`. This entry has `sca2dti.py` and no `sca2.py`.
- **Round 1:** `verifier-1` and `author-revise-1` also worked with `sca2.py`, and the `author-revise-1` report names `-01`. The `-02` record has no `verifications` block.
- **Notebook:** the report cites cells up to 70, but this notebook has 61 (0 to 60). It discusses CSF cuts and an adopted reading M5 c, which this notebook doesn't use.
- **Results:** the numbers differ throughout, and so do two outcomes:

| Claim | Report (`-01`) | This attempt (`-02`) |
|---|---|---|
| `rate-bc-md-median` | partially reproduced | reproduced |
| `srm-bc-md-median` | reproduced (1.17 and 1.25) | not reproduced (1.56 and 1.53) |

## Why I stopped
Recording this round would show `-02` as independently verified when nobody has reviewed it. The report's corrections also concern sentences, cells and variants of the other attempt. Using them here would bring `-01`'s results into an attempt that is meant to be blind.

## State of `-02`
- All 16 outcomes stand as the author run left them: 10 reproduced, 2 partially reproduced, 2 not reproduced and 2 blocked. They are **unverified**.
- `entry.py check` gives 0 errors. I did not re-run the notebook, because nothing in the entry changed.
- I added no reader question, as the report found no misreading in the claims file.

## What needs to be done
1. **Move the old transcripts.** `-01`'s verifier and `author-revise-1` files are still at the top of `transcripts/mascalchi-2018/`, where `-02`'s runs look for theirs. They probably belong in `transcripts/mascalchi-2018/attempt-01/`, as for other papers.
2. **Start `-02` at `verifier-1`.** Its handover is already built in `executed/mascalchi-2018/handover/`. Then run `author-revise-1`, `verifier-2` and `author-revise-2`.
3. **Note the break in blindness.** This run read `-01`'s reports, including its outcomes and numbers. None of that went into `-02`, but the reconcile step should know, and later author runs should start from a fresh context.
4. **Check a privacy point about `-01`.** Its revision report says the public image headers may contain people's names, and that its first author transcript prints some of them. It asked for OpenNeuro and the data owner to be told privately, and for the transcript to be redacted. I did not check whether either was done.

One error to fix in `-02`'s next revision: its `README.md` says the cerebrum claim would have "the other outcome" only under the cruder masks. The record shows it also changes when voxels without a diffusion value are left out (corrected p 0.045).

## End of run

13 turns, 1 minutes, $0.72 at API prices, result: success.
