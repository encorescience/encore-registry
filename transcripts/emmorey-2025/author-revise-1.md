# emmorey-2025 · author-revise-1 · run 52542439353

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/emmorey-2025 paper transcripts/emmorey-2025 questions | head -80; cat transcripts/emmorey-2025/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Tue Dec 29 14:53:54 UTC 2026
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
package.json
paper
papers
pnpm-lock.yaml
[... 196 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3d762d3-921a-49c2-8bf0-877216a8df1d/tool-results/bcq8izu0e.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3d762d3-921a-49c2-8bf0-877216a8df1d/tool-results/bcq8izu0e.txt",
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
cat entries/emmorey-2025/entry.yaml entries/emmorey-2025/README.md entries/emmorey-2025/criteria.py entries/emmorey-2025/deafread.py; ls -R attempts | grep -i -A5 emmorey; ls questions | grep emmorey; ls executed | grep emm; git log --stat -3 | head -40
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3d762d3-921a-49c2-8bf0-877216a8df1d/tool-results/b7386buph.txt

Preview (first 2KB):
schema_version: 1
name: emmorey-2025
type: reproduction
title: Sentence reading in deaf and hearing adults, N400 and P600 (Emmorey et al. 2025)
description: Tests the findings of Emmorey, Akers, Martinez, Midgley and Holcomb (2025) on OpenNeuro
  ds005296, the EEG, responses and reading scores of 31 deaf signers and 31 hearing readers who
  judged sentences with semantic, agreement, double and word order violations. It rebuilds the
  accuracy and d-prime scores, the N400 and P600 effects at the critical and final words, and their
  correlations with reading comprehension, under every reading of the methods the paper leaves open.
  The regressions need years of education, which are not in the dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_emmorey_2025.ipynb
  title: Reproducing Emmorey et al. (2025) from OpenNeuro ds005296
  runtime_minutes: 2
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3d762d3-921a-49c2-8bf0-877216a8df1d/tool-results/b7386buph.txt",
 "allow_large": true
}
```

```
1	schema_version: 1
2	name: emmorey-2025
3	type: reproduction
4	title: Sentence reading in deaf and hearing adults, N400 and P600 (Emmorey et al. 2025)
5	description: Tests the findings of Emmorey, Akers, Martinez, Midgley and Holcomb (2025) on OpenNeuro
6	  ds005296, the EEG, responses and reading scores of 31 deaf signers and 31 hearing readers who
7	  judged sentences with semantic, agreement, double and word order violations. It rebuilds the
8	  accuracy and d-prime scores, the N400 and P600 effects at the critical and final words, and their
9	  correlations with reading comprehension, under every reading of the methods the paper leaves open.
10	  The regressions need years of education, which are not in the dataset.
11	license: Apache-2.0
12	python: "3.13"
13	notebooks:
14	- path: reproduce_emmorey_2025.ipynb
15	  title: Reproducing Emmorey et al. (2025) from OpenNeuro ds005296
16	  runtime_minutes: 2
17	helpers:
18	- deafread.py
19	- criteria.py
20	related:
[... 886 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/emmorey-2025-01.yaml claims/emmorey-2025.yaml; ls -la executed/emmorey-2025 executed/emmorey-2025/*; python - <<'E'
import json
nb=json.load(open('entries/emmorey-2025/reproduce_emmorey_2025.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(''.join(c['source'])), ''.join(c['source'])[:80].replace('\n','|'))
E
```

```
849   8248  55241 attempts/emmorey-2025-01.yaml
  1091   9367  61710 claims/emmorey-2025.yaml
  1940  17615 116951 total
-rw-r--r-- 1 runner runner 633385 Dec 29 14:22 executed/emmorey-2025/reproduce_emmorey_2025.ipynb
-rw-r--r-- 1 runner runner    171 Dec 29 14:22 executed/emmorey-2025/result.json

executed/emmorey-2025:
total 640
drwxr-xr-x 3 runner runner   4096 Dec 29 14:22 .
drwxr-xr-x 3 runner runner   4096 Dec 29 14:53 ..
-rw-r--r-- 1 runner runner    317 Dec 29 14:22 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 29 14:20 .venv
-rw-r--r-- 1 runner runner 633385 Dec 29 14:22 reproduce_emmorey_2025.ipynb
-rw-r--r-- 1 runner runner    171 Dec 29 14:22 result.json
0 markdown None 4486 # Reproducing Emmorey et al. (2025) from OpenNeuro ds005296||**Paper.** Emmorey 
1 code None 950 import time|import warnings|from concurrent.futures import ThreadPoolExecutor||i
2 markdown None 91 ## Data check||Each check of the description against the values is stated under 
3 code ['sanity'] 494 old = dr.snapshot_files("1.0.0")|print("Files that differ between snapshots 1.0.
4 code ['sanity'] 1861 print("Participants:", people.groupby("group").size().to_dict())|for g, q in peo
5 code ['sanity'] 1206 import io|book = pd.read_excel(io.BytesIO(dr.get(files, "stimuli/sentece-lists.x
[... 150 more lines not kept]
```

**Agent**

Now the attempt record and the full executed notebook.

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('executed/emmorey-2025/reproduce_emmorey_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- out'); print(t)
E
wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt | head -c 24000; echo $TMPDIR
```

```
2831  23041 180413 /tmp/claude-1001/nb.txt

=====[0] markdown 
# Reproducing Emmorey et al. (2025) from OpenNeuro ds005296

**Paper.** Emmorey K, Akers EM, Martinez PM, Midgley KJ, Holcomb PJ (2025). Assessing sensitivity
to semantic and syntactic information in deaf readers: An ERP study. *Neuropsychologia*.
[doi:10.1016/j.neuropsychologia.2025.109171](https://doi.org/10.1016/j.neuropsychologia.2025.109171).
The claims file was written from the author manuscript in PubMed Central (PMC12302020), without
its figures.

**Dataset.** [OpenNeuro ds005296](https://openneuro.org/datasets/ds005296/versions/1.0.1),
snapshot 1.0.1,
[doi:10.18112/openneuro.ds005296.v1.0.1](https://doi.org/10.18112/openneuro.ds005296.v1.0.1). The
paper cites snapshot 1.0.0. The two differ only in `dataset_description.json` and `CHANGES` (shown
below), so 1.0.1, the newest, is read. The `id` (checksum) of every file read is printed below.

**What it holds.** Continuous EEG (32 channels, 500 Hz), event codes for every word and response,
the stimulus lists, and reading scores, for 62 participants, 31 per group. Years of education,
which the regressions use, are not in it.
[... 282 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/emmorey-2025-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: emmorey-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005296
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds005296.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neuropsychologia.2025.109171
10	date: '2026-12-29'
11	entry: emmorey-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 830 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/emmorey-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Emmorey, Akers, Martinez, Midgley & Holcomb (2025), Neuropsychologia,
2	# doi:10.1016/j.neuropsychologia.2025.109171, on OpenNeuro ds005296.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the full text in PubMed Central (PMC12302020, the NIH author manuscript
7	# NIHMS2096386): main text, Methods, figure legends and Tables 1 to 7. The text cites no
8	# supplement. No PDF and no figure image was available, so nothing below is read from a plot.
9	# Figure 2, which marks the 15 analysed sites, could not be seen (see "Sites").
10	#
11	# Code: the paper links none. Its data statement names only the stimuli and raw EEG on
12	# OpenNeuro (ds005296, v1.0.0).
13	#
14	# Data the paper used: 66 participants recorded, 62 analysed: 31 deaf ASL signers (mean age
15	# 33.1 years) and 31 hearing monolingual English speakers (mean age 32.0 years). Two hearing
16	# and two deaf participants were excluded (artifact rates in three, one deaf participant
17	# misunderstood the task); the paper does not identify them. Each participant has scores on
18	# the PPVT, Woodcock-Johnson IV (WJ) Passage Comprehension and Reading Fluency, years of
19	# education, and, if deaf, the ASL-SRT (one deaf participant did not take it). Task: 180 sentences shown word by word (600 ms word,
20	# 200 ms blank), each followed by an acceptability judgment. Six sentence types: 1 control for
[... 1072 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^=====\[4\]/{p=1} p' nb.txt > nb2.txt; wc -c nb2.txt; awk '/^=====\[4\]/{p=1} /^=====\[47\]/{exit} p' nb.txt > a.txt; awk '/^=====\[47\]/{p=1} /^=====\[100\]/{exit} p' nb.txt > b.txt;  awk '/^=====\[100\]/{p=1} p' nb.txt > c.txt; wc -c a.txt b.txt c.txt
```

```
154847 nb2.txt
 46972 a.txt
 47719 b.txt
 60156 c.txt
154847 total
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.txt",
 "allow_large": true
}
```

```
1	=====[4] code ['sanity']
2	print("Participants:", people.groupby("group").size().to_dict())
3	for g, q in people.groupby("group"):
4	    print(f"{g}: age {q.Age.mean():.1f} (SD {q.Age.std():.1f}, {q.Age.min()} to {q.Age.max()}), "
5	          f"men {(q.Gender == 'M').sum()}, not right-handed {(q.Handedness != 'R').sum()}")
6	print("Paper: deaf 33.1 (7.3, 18 to 53), 18 men, 4; hearing 32.0 (9.4, 20 to 58), 17 men, 4")
7	print("Distinct EEG files (checksums):", len({files[dr.path(s, "eeg.fdt")]["id"] for s in people.index}))
8	z = np.array([stats.zscore(r["crit"][:179, dr.SCALP, 0].ravel(), nan_policy="omit") for r in recs])
9	c = np.ma.corrcoef(np.ma.masked_invalid(z)); np.fill_diagonal(c, 0)
10	print(f"Largest correlation of single-trial N400 amplitudes between two recordings: {c.max():.2f}")
11	print("Channels, sampling rate as described:",
12	      all(r["n"] * 32 * 4 == files[dr.path(r["sub"], "eeg.fdt")]["size"] for r in recs))
13	print("Recording length (min): %.0f to %.0f" % tuple(np.array([min(r["n"] for r in recs), max(r["n"] for r in recs)]) / 30000))
14	sd = np.array([r["std"] for r in recs])
15	print(f"SD over the recording, scalp channels: median {np.median(sd[:, dr.SCALP]):.0f}, "
16	      f"5th to 95th percentile {np.percentile(sd[:, dr.SCALP], 5):.0f} to {np.percentile(sd[:, dr.SCALP], 95):.0f} "
17	      f"(consistent with microvolts); channels with SD below 1: {(sd < 1).sum()}")
18	tr = pd.concat([r["trials"].assign(sub=r["sub"], group=r["group"]) for r in recs])
19	print("\nSentences per participant and condition (paper: 30 of each violation, 60 controls):")
20	print(tr.groupby(["sub", "cond"]).size().unstack().agg(["min", "max"]).to_string())
[... 720 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "allow_large": true
}
```

```
1	=====[47] code ['claim:fig4-semantic-n400']
2	show("fig4-semantic-n400")
3	--- out
4	[eye+scalp threshold, left reference] reproduced
5	    Violation F(1,60) = 17.43, p < 0.0001; difference -0.92 uV (deaf -1.53, hearing -0.30)
6	[eye+scalp threshold, mastoids reference] reproduced
7	    Violation F(1,60) = 17.13, p = 0.0001; difference -0.90 uV (deaf -1.44, hearing -0.35)
8	[eye threshold, left reference] reproduced
9	    Violation F(1,60) = 10.07, p = 0.0024; difference -1.10 uV (deaf -1.92, hearing -0.28)
10	[eye threshold, mastoids reference] reproduced
11	    Violation F(1,60) = 11.14, p = 0.0015; difference -1.03 uV (deaf -1.73, hearing -0.33)
12	Named readings all agree.
13	participants with a negative difference over the 15 sites: 25 of 31 deaf, 17 of 31 hearing (adopted reading)
14	
15	Variants, which decide nothing (otherwise as the adopted reading):
16	[threshold 75 uV] reproduced
17	    Violation F(1,60) = 22.64, p < 0.0001; difference -1.00 uV (deaf -1.69, hearing -0.30)
18	[threshold 150 uV] reproduced
19	    Violation F(1,60) = 10.30, p = 0.0021; difference -0.85 uV (deaf -1.43, hearing -0.27)
20	[peak-to-peak threshold] reproduced
[... 808 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.txt",
 "allow_large": true
}
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "artifact|reject|reference|mastoid|filter|baseline|Figure 2|F7|black line|laterality" paper/*.txt | cut -c1-900 | head -40; ls schemas; grep -l "verifications:" attempts/*.yaml | wc -l
```

```
1	=====[100] markdown 
2	### fig6b-double-p600-hearing-posterior
3	
4	Hearing readers showed a P600 to double violations when only the nine central-posterior sites were
5	analysed (an exploratory test), and no significant effect over all 15 sites.
6	
7	> The hearing readers showed no significant Double violation effects ... we conducted a separate
8	exploratory analysis including only the posterior electrodes ... which revealed that the hearing
9	readers exhibited a significant main effect of Double violations (F(1,30) = 4.83, p = .0358
10	
11	Source: Results, Double violations, P600 epoch, critical word; Figure 6B.
12	
13	=====[101] code ['claim:fig6b-double-p600-hearing-posterior']
14	show("fig6b-double-p600-hearing-posterior")
15	--- out
16	[eye+scalp threshold, left reference] reproduced
17	    nine sites Violation F(1,30) = 5.58, p = 0.0249, difference +0.95 uV, interactions p 0.4663, 0.0197, 0.5656; 15 sites p 0.0764, 0.4493, 0.0799, 0.5706
18	[eye+scalp threshold, mastoids reference] partially reproduced
19	    nine sites Violation F(1,30) = 6.36, p = 0.0172, difference +0.97 uV, interactions p 0.4663, 0.0197, 0.5656; 15 sites p 0.0459, 0.4493, 0.0799, 0.5706
20	[eye threshold, left reference] not reproduced
[... 928 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls -la transcripts/emmorey-2025; cat docs/agents/author-revise*.md 2>/dev/null | head -80; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties'].get('verifications'),indent=1)); print(json.dumps(s.get('$defs',s.get('definitions',{})),indent=1)[:6000])
E
for f in $(grep -l "^verifications:" attempts/*.yaml | head -400 | tail -2); do echo "## $f"; awk '/^verifications:/{p=1} p' $f | head -60; done; python tools/entry.py --help; wc -l tools/entry.py; nproc
```

**Agent calls Bash**

```bash
grep -n "verif\|def check\|runtime\|proposed\|em dash\|rather\|stamp" tools/entry.py | head -80; ls transcripts/emmorey-2025; grep -il "Tukey" transcripts/emmorey-2025/* | head
```

```
Tue Dec 29 14:54:48 UTC 2026
total 360
drwxr-xr-x   2 runner runner   4096 Dec 29 14:34 .
drwxr-xr-x 683 runner runner  20480 Dec 29 14:34 ..
-rw-r--r--   1 runner runner   6016 Dec 29 14:34 author-report.md
-rw-r--r--   1 runner runner 183530 Dec 29 14:34 author.md
-rw-r--r--   1 runner runner   2669 Dec 29 14:34 claims-check-report.md
-rw-r--r--   1 runner runner  14737 Dec 29 14:34 claims-check.md
-rw-r--r--   1 runner runner   2871 Dec 29 14:34 claims-report.md
-rw-r--r--   1 runner runner  69726 Dec 29 14:34 claims.md
-rw-r--r--   1 runner runner  12500 Dec 29 14:34 verifier-1-report.md
-rw-r--r--   1 runner runner  34309 Dec 29 14:34 verifier-1.md
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. The verifier has reviewed the changes you proposed after round 2; its round-3 report is `{report}`. Follow docs/protocol.md, step 6.

For each proposed change the verifier agreed with, set the claim's `outcome` (and `blocked_by`) to the proposed one and remove `proposed`. For each it did not agree with, keep the outcome and leave `proposed` with the verifier's view added to its reason. Change nothing else in the outcomes. Update the notebook's conclusions and summary, the entry README and the attempt notes to match, re-run with `python tools/entry.py all entries/{entry}`, and record round 3 under `verifications` with one result for each claim the verifier reviewed: whether it agreed, the outcome it would give, its reason in its own words, and your response. Do not commit or push: the workflow commits your changes.

Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".

Your final message is a short report of which outcomes changed and which proposals stand.

[... 312 more lines not kept]
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
35:`handover` builds what a verifier is given in its first round
182:def check(entry_dir: Path) -> Report:
416:        # A verification round's review of a finding points at the finding by its number in the record.
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
425:        for rnd in (attempt.get("verifications") or [])[1:]:
444:            verified = agreed.get(outcome.get("claim"))
445:            if verified and outcome.get("outcome") != verified:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
448:                                    "and verify it in another round")
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/emmorey-2025/author-report.md; head -c 2500 transcripts/emmorey-2025/author.md; echo; echo ======; grep -n -i -E "adopt|eye\+scalp|tukey|calibrat|before (any|look|see)|repeated-measures|15 sites" transcripts/emmorey-2025/author.md | cut -c1-330 | head -90
```

```
The attempt on emmorey-2025 is finished: 41 of the 43 claims were tested and 2 are blocked. The entry passes its checks and runs from a clean environment. The verifier's package is built, and I have not verified my own work or committed anything.

## 1. Outcomes

30 claims were reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. An asterisk marks an outcome that rests on an assumption, because the readings of the method the claims file allows disagree.

| Claim | Outcome |
|---|---|
| table1-groups-reading-matched | reproduced |
| table3-accuracy (all ten means within 10%) | reproduced |
| fig3-hearing-better-dprime | reproduced* |
| fig3-agreement-dprime-no-group-difference | not reproduced* (one-tailed p = 0.047) |
| dprime-agreement-lowest | reproduced |
| dprime-semantic-double-no-difference | not reproduced* |
| dprime-hearing-word-order-highest | reproduced* |
| table4-reading-dprime-semantic-double-overall | reproduced |
| table4-reading-dprime-agreement-none | not reproduced (hearing r = .45) |
| table4-reading-dprime-word-order-deaf-only | reproduced* |
| fig4-semantic-n400 | reproduced |
| fig4-semantic-n400-group-interaction | reproduced |
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1080,1140p transcripts/emmorey-2025/author.md | cut -c1-1500; echo =====; sed -n 1575,1720p transcripts/emmorey-2025/author.md | cut -c1-1800
```

```
for i,r in enumerate(R):
    T=sig(np.delete(A,i,0).mean(0)); o=[lag(e,T) for e in (*r["word"],r["word_pause"])]
    lowch=[d.CHANNELS[c] for c in range(32) if r["std"][c]<2]; hi=[d.CHANNELS[c]+":%d"%r["std"][c] for c in d.SCALP if r["std"][c]>80]
    print(r["sub"],[(a,round(b,2),round(c,2)) for a,b,c in o],"pause %.0f"%r["pause_s"],"eye %.0f %.0f"%tuple(r["eye"]),lowch,hi,"stdLE %.0f HE %.0f"%(r["std"][0],r["std"][1]), "max %.0f"%r["max"].max())
E
cat > c2.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as d,numpy as np
R,ev,p=pickle.load(open("all.pkl","rb"))
for nm,ch in (("eye",d.EYE),("eye+scalp",d.EYE+d.SCALP)):
  for m in ("abs","ptp"):
    t=d.calibrate(R,ch,m); r=d.reject_rates(R,t,ch,m); rf=d.reject_rates(R,t,ch,m,"final")
    print(nm,m,t,{g:(v.mean().round(1),v.max().round(0),np.sort(v)[-6:].round(0)) for g,v in r.items()},{g:v.mean().round(1) for g,v in rf.items()})
    a,n=d.averages(R,t,ch,m); print(" min trials",{k:(v.min(),v.min(0)) for k,v in n.items()})
    for x in (75,100,150): print("   ",x,{g:v.mean().round(1) for g,v in d.reject_rates(R,x,ch,m).items()})
E
cat > c3.py <<'E'
import sys; sys.argv=["x"]; exec(open("val.py").read().split("import itertools")[0].replace("print(d.anova(x))","print(d.anova(x).F)"))
E
v/bin/python c1.py & v/bin/python c2.py > c2.txt & v/bin/python c3.py > c3.txt & wait; cat c2.txt; grep -A6 effect c3.txt | head -8
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1140,1260p transcripts/emmorey-2025/author.md | cut -c1-1200; which uv; ls executed/emmorey-2025/.venv/bin | head -40
```

```
out["word_pause"] = word_average(z, words[words >= tr.crit.values[gap.argmax() + 1]])
'''+s[b:]
s=s.replace("# clock checks: response to every word, split at the middle of the session, and eye activity","# clock checks: response to every word, by thirds of the session and after the longest pause,\n    # and eye activity")
s=s.replace('''def load_all(files, events, workers=3, subs=None):
    subs = subs or sorted(events)
    with cf.ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda s: process(files, s, events[s]), subs))
''','''def load_all(files, events, workers=4, subs=None):
    """Four processes, each holding one recording (about 150 MB) and its filtered copies."""
    subs = subs or sorted(events)
    with cf.ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process, [files] * len(subs), subs, [events[s] for s in subs]))


def lag_check(recs):
    """For each recording and part of the session, the shift (ms, circular over the 800 ms between
    words) at which its word response best matches the mean of the other recordings."""
    chans = SCALP
    norm = lambda m: (m[:, chans] - m[:, chans].mean(1, keepdims=True))
    full = {r["sub"]: norm(np.nanmean([m for m, n in r["word"]], 0)) for r in recs}
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1985,2015p transcripts/emmorey-2025/author.md | cut -c1-1500; grep -n "^\*\*Agent" transcripts/emmorey-2025/author.md | awk -F: '$1<2100' | grep -v "calls" ; grep -n "UTC 2026" transcripts/emmorey-2025/author.md; grep -n -i "first\b" transcripts/emmorey-2025/author.md | awk -F: '$1>1500 && $1<2100' | cut -c1-250
```

**Agent calls Bash**

```bash
sed -n 1720,1985p transcripts/emmorey-2025/author.md | cut -c1-1300
```

````
223:                out.append(f"{g} {dr.NAMES[v]} {w} r = {r.statistic:+.3f} ({pv(r.pvalue)})")
231:            f"r = {r.statistic:+.3f}, {pv(r.pvalue)}")
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > miss.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,criteria as c,numpy as np,pandas as pd
from scipy import stats
recs,ev,p=pickle.load(open("all.pkl","rb")); wj=p.WJ_passage_score.values.astype(float); g=p.group.values
S=dr.EYE+dr.SCALP; Rd={"a/left (adopted)":(100,S,"left"),"a/mast":(100,S,"mastoids"),"eye/left":(70,dr.EYE,"left"),"eye/mast":(70,dr.EYE,"mastoids")}
for k,(t,ch,r) in Rd.items():
    e=c.ERP(recs,wj,t,ch,ref=r)
    print(k,c.control_group(dr.GRID)(e),c.control_group(dr.CP9)(e))
    if k.startswith("a/left"):
        for cid in c.EFFECT: print(cid,c.count_line(e,cid))
        print("WO group N400",e.anova("W","crit","N400").round(4)[["F","p"]]); print(e.anova("D","crit","N400").loc["Group x "+c.VL])
[... 20 more lines not kept]
````

````
M={v+w:dr.diff_sites(E.amp,v,"crit",w,dr.CP9) for v,w in c2.CRIT5}
for g in("deaf","hearing"):
  q=(p.group==g).values
  for cols in([],["SN400","AP600","WP600"],["DN400","DP600"]):
    m=sm.OLS(E.scores[q],sm.add_constant(np.column_stack([p.yrs[q]]+[M[k][q] for k in cols]))).fit(); print(g,["yrs"]+cols,m.params[1:].round(3),m.pvalues[1:].round(3))
E
v/bin/python find.py; grep -A3 "fig5-agreement-p600-group\|final-word-reading\|p600-hearing-posterior\|deaf-right-neg\|== fig7b-word-order-p600\|== table5-hearing-p6" res.txt | cut -c1-600; date -u
```

```
1 [' 0.01 30'] rry\_01_####D_3SV_R1.dap ['loadcurry', 'pop_basicfilter', 'loadcurry', 'pop_taskinfo'] [1]
2 [' 0.01 30'] rry\_02_####D_3SV_R2.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [2]
3 [' 0.01 30'] rry\_03_####D_3SV_R3.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [3]
4 [' 0.01 30'] rry\_04_####D_3SV_R4.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [4]
5 [' 0.01 30'] rry\_06_####D_3SV_R6.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [6]
6 [' 0.01 30'] rry\_07_####D_3SV_R7.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [7]
7 [' 0.01 30'] rry\_08_####D_3SV_R8.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [8]
8 [' 0.01 30'] w\curry\09_####N_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [1]
9 [' 0.01 30'] rry\_10_####D_3SV_L2.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [2]
10 [' 0.01 30'] w\curry\11_####D_3SV.dap ['loadcurry', 'pop_basicfilter', 'pop_taskinfo'] [3]
[... 246 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 255,300p transcripts/emmorey-2025/author.md | cut -c1-1500; echo ....; sed -n 600,660p transcripts/emmorey-2025/author.md | cut -c1-2500; grep -n "ASSUMPTION\|named reading\|claims file's reading" transcripts/emmorey-2025/author.md | cut -c1-200
```

````
},
    "id": {
[... 828 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuropsychologia.2025.109171.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

[... 97 more lines not kept]
````

**Agent calls Bash**

```bash
cd entries/emmorey-2025; python3 - <<'E'
s=open("deafread.py").read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''- Reference: left mastoid as recorded, or the average of the mastoids (claims file readings).
''','''- Reference: left mastoid as recorded, or the average of the mastoids (claims file readings). The
  right mastoid is in neither channel set of the artifact readings; a variant screens it too.
- High-pass: none is applied here, but the deposited EEG was already band-pass filtered at 0.01 to
  30 Hz (the processing history in the .set files), so no reading is free of a high-pass filter.
''')
r('''FRONT6 = GRID[:2].ravel()                 # the other six
''','''FRONT6 = GRID[:2].ravel()                 # the other six
# variant: F7 and F8, the outer sites of the frontal row, in place of F3 and F4
GRID_F78 = GRID.copy()
GRID_F78[1] = [CHANNELS.index(c) for c in ("F7", "Fz", "F8")]
''')
r('''def process(files, s, ev):
    """Everything the analysis keeps of one recording."""
''','''def process(files, s, ev, shift=0):
    """Everything the analysis keeps of one recording. `shift` (ms) moves every event later, for the
    variant that corrects the recordings whose word response is late."""
    ev = ev.assign(sample=ev["sample"] + round(shift * FS / 1000))
''')
r('''def load_all(files, events, workers=4, subs=None):
    """Four processes, each holding one recording (about 150 MB) and its filtered copies."""
    subs = subs or sorted(events)
''','''def load_all(files, events, workers=4, subs=None, shifts=None):
    """Four processes, each holding one recording (about 150 MB) and its filtered copies."""
    subs = subs or sorted(events)
    shifts = shifts or {}
''')
r('''subs, [events[s] for s in subs]))''','''subs, [events[s] for s in subs],
                           [shifts.get(s, 0) for s in subs]))''')
r('''    a between-participants factor when `group` is given (equal group sizes). Greenhouse-Geisser p.
''','''    a between-participants factor when `group` is given. Greenhouse-Geisser p. With unequal groups
    (only in variants that leave participants out) the groups are weighted equally (Type III).
''')
r('''            ns = np.bincount(labels)
            assert len(set(ns)) == 1
''','''            ns = np.bincount(labels)
''')
r('''            todo = [(name, N * (z.mean(0) ** 2).sum(), q)]
            if G > 1:
                todo.append(("Group x " + name,
                             (ns[:, None] * (means - z.mean(0)) ** 2).sum(), (G - 1) * q))
''','''            todo = [(name, G ** 2 / (1 / ns).sum() * (means.mean(0) ** 2).sum(), q)]
            if G > 1:                          # two groups
                todo.append(("Group x " + name,
                             ((means[0] - means[1]) ** 2).sum() / (1 / ns).sum(), q))
''')
r('''def cells(amp, viol, pos, win, sel=None, rows=slice(None)):''','''def cells(amp, viol, pos, win, sel=None, rows=slice(None), grid=GRID):''')
r('''    g = GRID[rows]
''','''    g = grid[rows]
''')
open("deafread.py","w").write(s)

s=open("criteria.py").read()
r('''    """Averages under one reading, with the ANOVAs the paper runs on them."""

    def __init__(self, recs, scores, thr, chans, measure="abs", ref="left", hp=False,
                 final="N400"):
        self.amp, self.n = dr.averages(recs, thr, chans, measure, ref, hp)
''','''    """Averages under one reading, with the ANOVAs the paper runs on them.

    For variants only: `grid`, other names for the 15 sites; `leave_out`, participants; and
    `min_trials`, which leaves out a participant at a word position (critical or final) where any
    of the six conditions has fewer trials."""

    def __init__(self, recs, scores, thr, chans, measure="abs", ref="left", hp=False,
                 final="N400", grid=dr.GRID, leave_out=(), min_trials=0):
        self.amp, self.n = dr.averages(recs, thr, chans, measure, ref, hp)
        self.grid = grid
        stay = np.array([r["sub"] not in leave_out for r in recs])
        self.used = {pos: stay & (n.min(1) >= min_trials) for pos, n in self.n.items()}
''')
r('''        sel = None if group is None else self.group == group
        d = dr.cells(self.amp, viol, pos, self.window(pos, win), sel,
                     slice(2, None) if posterior else slice(None))
        return dr.anova(d, self.group if group is None else None)

    def diff(self, viol, pos, win, group=None, sites=dr.GRID):
        """mean violation minus control, uV"""
        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), sites)
        return d.mean() if group is None else d[self.group == group].mean()
''','''        sel = self.used[pos] & (True if group is None else self.group == group)
        d = dr.cells(self.amp, viol, pos, self.window(pos, win), sel,
                     slice(2, None) if posterior else slice(None), self.grid)
        return dr.anova(d, self.group[sel] if group is None else None)

    def sites(self, name):
        """all: the 15 sites; cp: the nine central-posterior; other: the other six; left, right"""
        g = self.grid
        return dict(all=g, cp=g[2:], other=g[:2], left=g[:, 0], right=g[:, 2])[name]

    def diff(self, viol, pos, win, group=None, sites="all"):
        """mean violation minus control, uV (both groups: the mean of the two group means)"""
        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), self.sites(sites))
        return np.mean([d[self.used[pos] & (self.group == g)].mean()
                        for g in ([D, H] if group is None else [group])])
''')
r('''        g = self.group == group
        return stats.pearsonr''','''        g = self.used[pos] & (self.group == group)
        return stats.pearsonr''')
r('''LEFT, RIGHT = dr.GRID[:, 0], dr.GRID[:, 2]
''','')
s=s.replace("(dr.GRID, dr.CP9, dr.FRONT6)",'("all", "cp", "other")').replace("(dr.CP9, dr.FRONT6)",'("cp", "other")').replace("(RIGHT, LEFT)",'("right", "left")').replace('"P600", H, dr.CP9)','"P600", H, "cp")')
r('''        a = e.amp["crit"][:, 0, :, 0][:, np.ravel(sites)].mean(1)
        r = stats.ttest_ind(a[e.group == D], a[e.group == H])
        return (R if r.pvalue >= A else N,
                f"deaf {a[e.group == D].mean():+.2f}, hearing {a[e.group == H].mean():+.2f} uV, "
                f"t(60)''','''        a = e.amp["crit"][:, 0, :, 0][:, np.ravel(e.sites(sites))].mean(1)
        d, h = (a[e.used["crit"] & (e.group == g)] for g in (D, H))
        r = stats.ttest_ind(d, h)
        return (R if r.pvalue >= A else N,
                f"deaf {d.mean():+.2f}, hearing {h.mean():+.2f} uV, "
                f"t({len(d) + len(h) - 2})''')
r('''    d = dr.diff_sites(e.amp, v, pos, e.window(pos, win), dr.GRID)
    sign''','''    d = dr.diff_sites(e.amp, v, pos, e.window(pos, win), e.grid)
    sign''')
r('''def dprime_agreement(d, g):''','''def above_zero(d, g, c="A"):
    """d' against zero, chance, in each group: one-sample t-test, two-tailed"""
    out = []
    for k in (D, H):
        x = d[c][g == k]
        t = stats.ttest_1samp(x, 0)
        out.append(f"{k} mean {x.mean():.2f} (SD {x.std():.2f}), t({len(x) - 1}) = {t.statistic:.2f}, "
                   f"{pv(t.pvalue)}, {(x <= 0).sum()} of {len(x)} at or below zero")
    return "; ".join(out)


def dprime_agreement(d, g):''')
open("criteria.py","w").write(s)
E
grep -n "dr\.GRID\|dr\.CP9\|dr\.FRONT6\|LEFT\|RIGHT" criteria.py; git diff --stat
cat > $TMPDIR/load.py <<'E'
import os,sys,pickle,time
sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr
if __name__=="__main__":
    t=time.time(); f=dr.snapshot_files(); p=dr.participants(f)
    from concurrent.futures import ThreadPoolExecutor as T
    with T(8) as ex: ev=dict(zip(p.index,ex.map(lambda s:dr.read_tsv(f,dr.path(s,"events.tsv")),p.index)))
    sh=dr.load_all(f,ev,subs=[10,16],shifts={10:56,16:40}); print(time.time()-t)
    R=dr.load_all(f,ev)
    for r in R+sh: r["group"]=p.group[r["sub"]]
    pickle.dump((R,sh,ev,p),open(sys.argv[1],"wb")); print(time.time()-t)
E
cd ../..; executed/emmorey-2025/.venv/bin/python -I $TMPDIR/load.py $TMPDIR/all.pkl
```

```
27:                 final="N400", grid=dr.GRID, leave_out=(), min_trials=0):
59:        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), dr.CP9)
 entries/emmorey-2025/criteria.py | 68 +++++++++++++++++++++++++++-------------
 entries/emmorey-2025/deafread.py | 34 +++++++++++++-------
 2 files changed, 68 insertions(+), 34 deletions(-)
8.810297727584839
90.87452483177185
```

**Agent**

The data loaded in 91 s and I've cached it, so later checks won't stream it again. Next I'm validating the generalised ANOVA and computing the variants, as two parallel jobs.

**Agent calls Bash**

```bash
cd  export OMP_NUM_THREADS=1
cat > $TMPDIR/av.py <<'E'
import sys; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,numpy as np,pandas as pd,statsmodels.api as sm
from scipy import stats
r=np.random.default_rng(1)
for n1,n2 in((31,31),(29,31),(14,25)):
    x=r.normal(size=(n1+n2,2,3,5))+r.normal(size=(n1+n2,1,1,1))*2; g=np.array(["deaf"]*n1+["hearing"]*n2); x[:n1,1]+=.3
    t=dr.anova(x,g)
    d=(x[:,1]-x[:,0]).mean((1,2)); c=np.where(g=="deaf",1.,-1.)
    m=sm.OLS(d,np.column_stack([np.ones(len(c)),c])).fit()   # sum coding: Type III
    print(n1,n2,"Violation",t.F["Violation"],m.tvalues[0]**2,"Group x",t.F["Group x Violation"],m.tvalues[1]**2,stats.ttest_ind(d[:n1],d[n1:]).statistic**2)
    # Violation x Laterality: multivariate-by-hand, pooled over orthonormal contrasts, sum-coded regressions
    y=(x[:,1]-x[:,0]).mean(2); C=np.linalg.svd(np.eye(3)-1/3)[0][:,:2]; z=y@C; X=np.column_stack([np.ones(len(c)),c])
    fits=[sm.OLS(z[:,k],X).fit() for k in range(2)]; ssr=sum(f.ssr for f in fits)/(2*(n1+n2-2))
    for j,nm in((0,"Violation x Laterality"),(1,"Group x Violation x Laterality")):
        ss=sum(f.tvalues[j]**2*f.mse_resid for f in fits)/2; print("   ",nm,t.F[nm],ss/ssr)
E
cat > $TMPDIR/var.py <<'E'
import sys,pickle; sys.path.insert(0,"entries/emmorey-2025")
import deafread as dr,criteria as cr,numpy as np,pandas as pd
R,sh,ev,p=pickle.load(open(sys.argv[1],"rb")); wj=p.WJ_passage_score.values.astype(float); g=p.group.values
ALL=dr.EYE+dr.SCALP
late=[r for r in R]; by={r["sub"]:r for r in sh}; RS=[by.get(r["sub"],r) for r in R]
print(dr.lag_check(RS).loc[[10,16],["all lag","all r"]])
A2=[dr.A2]
for nm,ch,t in(("eye+scalp",ALL,100),("eye+scalp+A2",ALL+A2,100),("eye",dr.EYE,70),("eye+A2",dr.EYE+A2,70),("A2",A2,100),("A2",A2,70)):
    for pos in("crit","final"): print(nm,t,pos,{k:(round(v.mean(),1),round(v.max(),1)) for k,v in dr.reject_rates(R,t,ch,pos=pos).items()})
print("recal",dr.calibrate(R,ALL+A2),dr.calibrate(R,dr.EYE+A2))
E={"main":cr.ERP(R,wj,100,ALL),"eye/left":cr.ERP(R,wj,70,dr.EYE),"all/mast":cr.ERP(R,wj,100,ALL,ref="mastoids"),"eye/mast":cr.ERP(R,wj,70,dr.EYE,ref="mastoids"),
"drop10,16":cr.ERP(R,wj,100,ALL,leave_out=(10,16)),"shift":cr.ERP(RS,wj,100,ALL),"F78":cr.ERP(R,wj,100,ALL,grid=dr.GRID_F78),"min15":cr.ERP(R,wj,100,ALL,min_trials=15),"min20":cr.ERP(R,wj,100,ALL,min_trials=20),
"A2+/mast":cr.ERP(R,wj,100,ALL+A2,ref="mastoids"),"eyeA2/mast":cr.ERP(R,wj,70,dr.EYE+A2,ref="mastoids")}
for k in("min15","min20"): print(k,{pos:pd.Series(g[E[k].used[pos]]).value_counts().to_dict() for pos in("crit","final")})
O={}
for cid,(t,f) in list(cr.TESTS.items())+[("semantic-control",(cr.control_group("all"),False))]:
    print("\n==",cid)
    for k,e in E.items():
        o,x=t(e); O.setdefault(cid,{})[k]=o[:1]; print("  ",k,o[:3],x[:400])
print(pd.DataFrame(O).T.to_string())
E
P=executed/emmorey-2025/.venv/bin/python
$P $TMPDIR/av.py > $TMPDIR/av.txt 2>&1 & (time $P $TMPDIR/var.py $TMPDIR/all.pkl) > $TMPDIR/var.txt 2>&1 & wait
cat $TMPDIR/av.txt; head -24 $TMPDIR/var.txt; tail -38 $TMPDIR/var.txt
```

```
31 31 Violation 8.640588525648058 8.640588525648067 Group x 6.099973910106137 6.099973910106138 6.099973910106134
    Violation x Laterality 1.3517400589876907 1.3517400589876922
    Group x Violation x Laterality 0.7891287614322214 0.7891287614322228
29 31 Violation 2.7509619367415783 2.7509619367415805 Group x 13.928078640292336 13.928078640292364 13.928078640292341
    Violation x Laterality 0.9505275110240845 0.9505275110240854
    Group x Violation x Laterality 2.7760898432218415 2.7760898432218455
14 25 Violation 7.276160349936435 7.276160349936431 Group x 6.209242913959593 6.209242913959587 6.209242913959589
    Violation x Laterality 0.04528651405993078 0.04528651405993052
    Group x Violation x Laterality 1.0458493644435765 1.0458493644435762
     all lag     all r
sub                   
10         0  0.599642
16         0  0.471577
eye+scalp 100 crit {'deaf': (np.float64(8.1), np.float64(45.0)), 'hearing': (np.float64(8.8), np.float64(33.9))}
eye+scalp 100 final {'deaf': (np.float64(12.2), np.float64(62.8)), 'hearing': (np.float64(16.0), np.float64(67.2))}
eye+scalp+A2 100 crit {'deaf': (np.float64(8.1), np.float64(45.0)), 'hearing': (np.float64(8.8), np.float64(33.9))}
eye+scalp+A2 100 final {'deaf': (np.float64(12.2), np.float64(62.8)), 'hearing': (np.float64(16.0), np.float64(67.2))}
eye 70 crit {'deaf': (np.float64(9.6), np.float64(56.1)), 'hearing': (np.float64(7.5), np.float64(39.4))}
eye 70 final {'deaf': (np.float64(12.4), np.float64(54.4)), 'hearing': (np.float64(13.2), np.float64(62.2))}
eye+A2 70 crit {'deaf': (np.float64(10.1), np.float64(62.8)), 'hearing': (np.float64(7.5), np.float64(39.4))}
[... 51 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n "Yum" paper/*.txt | cut -c1-900; awk '/^== /{c=$0} /drop10|shift|F78|min15|min20|A2/{print c" | "$0}' $TMPDIR/var.txt | grep -E "fig4a-|p600-group|p600-hearing-right|p600-deaf-none|fig6b-double-p600|fig7-word|semantic-control|table5-deaf|fig4b-semantic-n400|fig7b-word-order-p600|table5-hearing-p600|double-p600-group|final-word-reading" | cut -c1-420
```

Result: not kept, because it reads the paper's text.

**Agent calls WebSearch**

```json
{
 "query": "Yum Midgley Holcomb Grainger 2014 ERP study initial second language vocabulary learning 15 electrode sites \"FP1\" \"F3\" \"C3\" \"P3\" \"O1\" laterality anteriority ANOVA 3 x 5 grid prefrontal frontal central parietal occipital"
}
```

**Agent calls WebSearch**

```json
{
 "query": "Holcomb Midgley Emmorey deaf readers ERP 15 representative electrode sites Laterality Anteriority \"FP1\" \"FPz\" \"FP2\" \"F3\" \"Fz\" \"F4\" \"O1\" \"Oz\" \"O2\" 29-channel"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://neurocoglabs.sdsu.edu/manuscripts/YUM.PsychoPhys.2014.pdf",
 "prompt": "Quote word for word every sentence in the Methods / Data Analysis that says which electrode sites (names such as FP1, F3, F7, C3) entered the 15-site ANOVA and how they were assigned to laterality and anterior-posterior levels. If no names are given, say so."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://reference-global.com/download/article/10.5334/joc.326.pdf",
 "prompt": "Quote word for word every sentence that names the electrode sites used in the ANOVA (e.g. FP1, F3, F7, C3) and how they map to Laterality and Anterior-Posterior levels."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6781870/",
 "prompt": "Quote word for word every sentence, including figure legends, that names the 15 representative electrode sites (e.g. FP1, F3, F7) and the Laterality and Anteriority levels."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b3d762d3-921a-49c2-8bf0-877216a8df1d/tool-results; mkdir -p $TMPDIR/pd; which pdftotext; uv venv -q $TMPDIR/pv && uv pip install -q -p $TMPDIR/pv pypdf; cat > $TMPDIR/pt.py <<'E'
import sys,re
from pypdf import PdfReader
for f in sys.argv[1:]:
    t=" ".join(p.extract_text() for p in PdfReader(f).pages); t=re.sub(r"\s+"," ",t); print("##",f[-14:],len(t),t[:100])
    for m in re.finditer(r"FP1|Fp1|15 (?:electrode|site|channel|repres)|fifteen",t): print("  ..",t[max(0,m.start()-250):m.end()+250])
E
$TMPDIR/pv/bin/python -I $TMPDIR/pt.py $PWD/webfetch-*.pdf
```

```
fontTools is required to fully parse the encoding of a CFF Type1 font in font dictionary {'/Subtype': '/Type1', '/FontDescriptor': IndirectObject(56, 0, 140656093498064), '/LastChar': 215, '/Widths': [549, 549, 549, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 549], '/BaseFont': '/NCFLDN+BSSymbol-Medium', '/FirstChar': 60, '/ToUnicode': IndirectObject(58, 0, 140656093498064), '/Encoding': IndirectObject(59, 0, 140656093498064), '/Type': '/Font'}, but is not installed. Consider installing fontTools if you encounter encoding problems.
fontTools is required to fully parse the encoding of a CFF Type1 font in font dictionary {'/Subtype': '/Type1', '/FontDescriptor': IndirectObject(56, 0, 140656093498064), '/LastChar': 215, '/Widths': [549, 549, 549, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 250, 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pt2.py <<'E'
import sys,re
from pypdf import PdfReader
t=re.sub(r"\s+"," "," ".join(p.extract_text() for p in PdfReader(sys.argv[1]).pages))
for m in re.finditer(r"F3|prefrontal|frontal pole|lateral(?:ity)? \(|Laterality \(|electrodes? (?:sites|were)|Figure 2\.|Figure 1\.",t): print("..",t[max(0,m.start()-200):m.end()+300],"\n")
E
$TMPDIR/pv/bin/python -I $TMPDIR/pt2.py /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/webfetch-*7xw95k.pdf 2>/dev/null | head -c 7000; date -u
```

```
.. 0–500 ms. Data were analyzed with repeated measures and mixed design analysis of variance (ANOVA). Both sets of analyses included two within-subject factors of scalp distribution: anterior-posterior (prefrontal vs. frontal vs. temporal-parietal vs. occipital for average reference and prefrontal vs. frontal vs. central vs. parietal vs. occipital for mastoid reference) and laterality (left vs. right for average refer- ence and left vs. midline vs. right for mastoid reference). Also included in the analyses  

.. ance (ANOVA). Both sets of analyses included two within-subject factors of scalp distribution: anterior-posterior (prefrontal vs. frontal vs. temporal-parietal vs. occipital for average reference and prefrontal vs. frontal vs. central vs. parietal vs. occipital for mastoid reference) and laterality (left vs. right for average refer- ence and left vs. midline vs. right for mastoid reference). Also included in the analyses were the within-subject factor of session (Sessions 1 vs. 4 vs. 7 vs. 10) and the bet 

.. tion: anterior-posterior (prefrontal vs. frontal vs. temporal-parietal vs. occipital for average reference and prefrontal vs. frontal vs. central vs. parietal vs. occipital for mastoid reference) and laterality (left vs. right for average refer- ence and left vs. midline vs. right for mastoid reference). Also included in the analyses were the within-subject factor of session (Sessions 1 vs. 4 vs. 7 vs. 10) and the between-subject factor of learning rate (fast vs. slow). The Greenhouse-Geisser correction was 

.. d with N170 and N400 analyses, and this was done separately for the fast and slow learning groups. Behavioral Results The mean performance in backward translation across all 10 ses- sions is shown in Figure 1. A two-sample t test showed signiﬁcant differences in group means in all the sessions, t(1,26) > 3.59, p < .01. This grouping of participants was used in the contrasts of learning rate in the ERP analyses as well. Analyses of character co
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,textwrap,re
P="entries/emmorey-2025/reproduce_emmorey_2025.ipynb"
nb=json.load(open(P)); C=nb["cells"]
src=lambda i:"".join(C[i]["source"])
def put(i,s): C[i]["source"]=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
wrap=lambda t:textwrap.fill(" ".join(t.split()),97,break_long_words=False,break_on_hyphens=False)
rep(0,'''Where they give different outcomes, the outcome is that of the reading adopted here, as an
assumption, fixed before any ERP or d' comparison was looked at:''','''Where they give different outcomes, the outcome is that of the reading adopted here, as an
assumption (docs/protocol.md, Author, step 1.6). An earlier version of this notebook said that most of
these choices were fixed before any ERP or d' comparison was looked at. No dated record shows that: in
the transcript of the author's run (`transcripts/emmorey-2025/author.md`) the adopted readings are first
named after the results had been tabulated. So the choices rest on the reasons given here, not on
their timing, and every reading is shown:''')
s=src(0); a=s.index("- Artifacts:"); b=s.index("- Reference:")
s=s[:a]+'''- Artifacts: a voltage threshold on the eye and scalp channels, because the paper removes "trials with artifact, including eye movements and blinks" and averages "Artifact-free ERPs ... at 29 scalp sites" (Methods, Data acquisition and analysis, paragraph 2), which is wider than eye artifacts. The other reading uses the eye channels alone. The rejection rates speak for that other reading: it comes nearer to the paper's and has the deaf group higher, as the paper does, while the adopted one reverses the groups (shown below). The wording was preferred to the rates.
'''+s[b:]
a=s.index("- Tukey tests:"); b=s.index("No random numbers")
s=s[:a]+'''- Tukey tests: with the error term of a repeated-measures ANOVA, because each participant judged all types. The other treats the types as independent. This was settled after the results were first tabulated, and it decides one outcome (dprime-semantic-double-no-difference).
- Control words: compared over the 15 sites of the ANOVAs. The other is the nine central-posterior sites. This too was settled after the results were tabulated. Under the adopted threshold both give the same outcome.
- Sites: Fp1, Fpz, Fp2 and F3, Fz, F4 for the prefrontal and frontal rows, the only reading the claims file could name without Figure 2. The paper cites Yum et al. (2014, doi:10.1111/psyp.12183) for the grid, and that paper gives the five rows but not the sites. A variant with F7 and F8 in place of F3 and F4 is run.

**Filtering.** The deposited EEG had already been band-pass filtered at 0.01 to 30 Hz, so every reading includes a 0.01 Hz high-pass. None is added here, except in one variant.

'''+s[b:]
put(0,s)
put(8,'''Every recording holds a response locked to the word codes, at the same delay through the session
and after its longest pause, so the codes and the EEG share a clock. The participants blink more
after the cross that permits it, which ties the codes to the right part of the trial. In sub-10
and sub-16 the response comes 56 and 40 ms later than in the others. This could be a late response
or a constant offset, and cannot be settled here. Both are deaf participants and are kept. Two
variants below leave them out, or move their events later by those shifts.''')
rep(9,'''print(pd.DataFrame(rows).round(1).to_string(index=False))
''','''print(pd.DataFrame(rows).round(1).to_string(index=False))
print("\\nThe right mastoid (A2), in neither set but half of the averaged-mastoids reference:")
rows = []
for k, ch, t in (("A2 alone", [dr.A2], 100), ("A2 alone", [dr.A2], 70), ("eye+scalp+A2", ALL + [dr.A2], 100), ("eye+A2", dr.EYE + [dr.A2], 70)):
    for pos in ("crit", "final"):
        q = dr.reject_rates(recs, t, ch, pos=pos)
        rows.append(dict(channels=k, uV=t, word=pos, **{f"{g} mean %": v.mean() for g, v in q.items()}, **{f"{g} max %": v.max() for g, v in q.items()}))
print(pd.DataFrame(rows).round(1).to_string(index=False))
''')
rep(9,'''            "no rejection": cr.ERP(recs, reading, None, ALL)}
''','''            "no rejection": cr.ERP(recs, reading, None, ALL)}
# variants asked for in verification
LATE = {int(s): int(x) for s, x in lag["all lag"].items() if abs(x) >= 30}
moved = {r["sub"]: r for r in dr.load_all(files, events, subs=list(LATE), shifts=LATE)}
for s, r in moved.items():
    r["group"] = people.group[s]
moved = [moved.get(r["sub"], r) for r in recs]
print("\\nEvents moved later by (ms):", LATE, "; shift left after that:", dr.lag_check(moved)["all lag"][list(LATE)].to_dict())
T0 = THR["eye+scalp"]
VARIANTS |= {
    "without sub-10 and sub-16": cr.ERP(recs, reading, T0, ALL, leave_out=tuple(LATE)),
    "sub-10 and sub-16 moved": cr.ERP(moved, reading, T0, ALL),
    "F7 and F8 for F3 and F4": cr.ERP(recs, reading, T0, ALL, grid=dr.GRID_F78),
    "15 or more trials": cr.ERP(recs, reading, T0, ALL, min_trials=15),
    "20 or more trials": cr.ERP(recs, reading, T0, ALL, min_trials=20),
    "eye+scalp+A2 threshold, mastoids reference": cr.ERP(recs, reading, T0, ALL + [dr.A2], ref="mastoids"),
    "eye+A2 threshold, mastoids reference": cr.ERP(recs, reading, THR["eye"], dr.EYE + [dr.A2], ref="mastoids")}
for k in ("15 or more trials", "20 or more trials"):
    print(f"Participants with {k} in all six conditions:", {pos: {g: int((u & (group == g)).sum()) for g in ("deaf", "hearing")} for pos, u in VARIANTS[k].used.items()})
''')
put(10,'''The thresholds that bring the rejection rates nearest to the paper's are 100 uV over all channels
and 70 uV on the eye channels. The two sets do not match the paper equally well. The eye channels
give 9.6% in deaf and 7.5% in hearing participants, near the paper's 9.3% and 7.8%. The adopted eye
and scalp set gives 8.1% and 8.8%, with the groups in the reverse order. Which set is right cannot
be told from the paper, and the claims whose outcome depends on it are marked and listed in the
Summary.

The paper gives no rate for the final word, so the threshold is the one set at the critical word.
More trials are lost there, up to 67.2% in one participant, and as few as 6 are left in a
condition. Two variants require 15 or 20 trials in every condition at the word tested.

The right mastoid adds no rejected trials to the eye and scalp set at 100 uV. Added to the eye
channels at 70 uV it raises the deaf mean from 9.6% to 10.1%, with 53.9% of trials over the
threshold at that electrode in one participant. Two variants screen it.''')
put(11,'''OUTCOME, BY_READING, BY_VARIANT = {}, {}, {}
SHORT = {"reproduced": "yes", "partially_reproduced": "partly", "not_reproduced": "NO"}
def label(k, final):
    return f"{k[0]} threshold, {k[1]} reference" + (f", {'350-550' if k[2] == 'N400' else '350-500'} ms" if final else "")

def decide(cid, rows):
    got = cr.table(rows)
    agree = got.nunique() == 1
    OUTCOME[cid] = (got.iloc[0], not agree)
    print("Named readings " + ("all agree." if agree else "differ; the first is the adopted one."))

def variants(cid, test):
    print("\\nVariants, which decide nothing (otherwise as the adopted reading):")
    BY_VARIANT[cid] = cr.table([(k, test(e)) for k, e in VARIANTS.items()]).map(SHORT)

def show(cid):
    """A claim under every named reading, then the variants."""
    test, final = cr.TESTS[cid]
    decide(cid, [(label(k, final), test(e)) for k, e in ERPS.items() if final or k[2] == "N400"])
    BY_READING[cid] = {", ".join(k[:2]): SHORT[test(e)[0]] for k, e in ERPS.items() if k[2] == "N400"}
    if cid in cr.EFFECT:
        print(cr.count_line(MAIN, cid) + " (adopted reading)")
    variants(cid, test)
''')
put(24,src(24).rstrip()+'''
print("\\nAgainst chance (d' = 0), adopted reading:", cr.above_zero(DP["own", "2N"], group))
q = beh[beh.cond.isin(["A", "C"])].groupby(["group", "cond"]).bad.mean().unstack() * 100
print("Judged unacceptable, % of trials:", {g: f"agreement violations {q.A[g]:.1f}, their controls {q.C[g]:.1f}" for g in q.index})''')
put(59,'''cid = "semantic-control-n400-no-group-difference"
decide(cid, [(label(q, False) + f", {name} sites", cr.control_group(sites)(e)) for name, sites in (("15", "all"), ("9", "cp"))
             for q, e in ERPS.items() if q[2] == "N400"])
BY_READING[cid] = {", ".join(k[:2]): SHORT[cr.control_group("all")(e)[0]] for k, e in ERPS.items() if k[2] == "N400"}
variants(cid, cr.control_group("all"))''')
put(154,'''# Site names, not a named reading, change these two; they are marked as resting on an assumption too.
for cid in ("fig4a-semantic-n400-deaf", "fig7-word-order-p600"):
    OUTCOME[cid] = (OUTCOME[cid][0], True)
print(pd.DataFrame(OUTCOME, index=["outcome", "rests on an assumption"]).T.to_string())
t = pd.DataFrame(BY_READING).T
print("\\nIs the claim reproduced under each named reading of artifacts and reference? (final word: 350-550 ms; control words: 15 sites)")
print(t.to_string())
print("\\nClaims whose outcome differs between the two artifact readings, left mastoid:", int((t.iloc[:, 0] != t.iloc[:, 2]).sum()))
print(t[t.iloc[:, 0] != t.iloc[:, 2]].iloc[:, [0, 2]].to_string())
v = pd.DataFrame(BY_VARIANT).T
print("\\nIs the claim reproduced under each variant? (a: adopted reading)")
key = {k: chr(98 + i) for i, k in enumerate(v)}
print("; ".join(f"{b}: {k}" for k, b in key.items()))
print(v.rename(columns=key).assign(a=t.iloc[:, 0])[["a"] + list(key.values())].to_string())
print(f"\\nWhole notebook: {(time.time() - start) / 60:.1f} min")''')
# finding cell for the late responses, before the outcome table
new=dict(cell_type="code",execution_count=None,metadata={"tags":["finding-late-response"]},outputs=[],source='''# Delay of the brain response to each word against the other recordings, for the two that stand out
print(lag.loc[list(LATE), ["third1 lag", "third2 lag", "third3 lag", "all lag", "after pause lag"]].to_string())
rest = lag["all lag"].drop(list(LATE))
print(f"The other {len(rest)} recordings: {rest.min()} to {rest.max()} ms")'''.splitlines(keepends=True))
if "id" in C[153]: new["id"]="late-response"
C.insert(154,new)
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
E
git show HEAD:entries/emmorey-2025/reproduce_emmorey_2025.ipynb | tail -c 100 | xxd | tail -2
python3 $TMPDIR/edit.py && git diff --stat && (time python tools/entry.py all entries/emmorey-2025) 2>&1 | tail -30
```

```
00000050: 6266 6f72 6d61 745f 6d69 6e6f 7222 3a20  bformat_minor": 
00000060: 350a 7d0a                                5.}.
 entries/emmorey-2025/criteria.py                  |  68 ++++++++-----
 entries/emmorey-2025/deafread.py                  |  34 ++++---
 entries/emmorey-2025/reproduce_emmorey_2025.ipynb | 115 +++++++++++++++++++---
 3 files changed, 167 insertions(+), 50 deletions(-)
Installed kernelspec registry-emmorey-2025 in executed/emmorey-2025/.venv/share/jupyter/kernels/registry-emmorey-2025
0 error(s)
pass  reproduce_emmorey_2025.ipynb  (120 s)

real	2m19.040s
user	2m32.150s
sys	0m36.255s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json
nb=json.load(open('executed/emmorey-2025/reproduce_emmorey_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    if c['cell_type']=='markdown': print(''.join(c['source']))
    for o in c.get('outputs',[]): print('--- out\n'+(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))+''.join(o.get('evalue',''))))
E
python3 $TMPDIR/dump.py > $TMPDIR/new.txt
g(){ awk -v a="=====[$1]" 'index($0,a)==1{p=1;print;next} /^=====\[/{p=0} p' $TMPDIR/new.txt; }
g 9; g 24; g 154; g 155; g 132; g 135
echo; for i in 68 83 104 122 125 138; do g $i | grep -A1 "or more trials\]" | cut -c1-500; done
# old named-reading outputs unchanged?
diff <(grep -A1 "^\[eye\|^\[own\|^\[contr" $TMPDIR/nb.txt) <(grep -A1 "^\[eye\|^\[own\|^\[contr" $TMPDIR/new.txt | grep -v "A2" ) | head -20
```

```
=====[9] code ['sanity']
--- out
Paper: 9.3% of trials rejected in deaf, 7.8% in hearing participants (critical word)
 channels  uV  chosen  word  deaf mean %  hearing mean %  deaf max %  hearing max %
eye+scalp  75   False  crit         12.5            14.9        62.8           52.2
eye+scalp  75   False final         16.8            21.8        71.1           80.6
eye+scalp 100    True  crit          8.1             8.8        45.0           33.9
eye+scalp 100    True final         12.2            16.0        62.8           67.2
eye+scalp 150   False  crit          4.9             4.4        24.4           15.0
eye+scalp 150   False final          9.1            10.6        55.6           45.6
      eye  70    True  crit          9.6             7.5        56.1           39.4
      eye  70    True final         12.4            13.2        54.4           62.2
      eye  75   False  crit          8.1             6.4        50.6           30.6
      eye  75   False final         11.0            12.1        51.7           60.6
      eye 100   False  crit          4.7             3.3        33.9           14.4
      eye 100   False final          6.9             8.3        33.9           42.8
      eye 150   False  crit          2.2             1.0        13.9            7.8
      eye 150   False final          3.4             3.3        18.9           23.9

The right mastoid (A2), in neither set but half of the averaged-mastoids reference:
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,re,textwrap,yaml
norm=lambda t:" ".join(t.split())
wrap=lambda t:textwrap.fill(norm(t),97,break_long_words=False,break_on_hyphens=False)
ADD={
"fig3-agreement-dprime-no-group-difference":"The paper calls this accuracy near chance. Here d' is above zero in both groups (deaf t(30) = 3.65, p = 0.0010; hearing t(30) = 6.91, p < 0.0001), with 9 of 31 deaf and 3 of 31 hearing participants at or below zero, so detection was poor but not at chance.",
"dprime-semantic-double-no-difference":"With own controls the error term alone decides the outcome, and it was chosen after the results were first tabulated. The six readings with pooled controls or independent error reproduce the claim.",
"dprime-hearing-word-order-highest":"The error term was chosen after the results were first tabulated; with own controls either one gives this outcome.",
"table4-reading-dprime-word-order-deaf-only":"The adopted reading is the only one of the four that reproduces the claim, and the correction for rates of 0 or 1 changes 29 of the 62 word order hit rates.",
"fig4a-semantic-n400-deaf":"The outcome depends on the names of the frontal sites, which are a reading. With F7 and F8 in place of F3 and F4, a variant, both interactions are significant (Laterality p = 0.0010, Anteriority p = 0.0097) and the claim is reproduced. The same holds when only the 27 deaf participants with 20 or more trials per condition are used (p = 0.0054 and 0.0208).",
"fig4b-semantic-n400-hearing-trend":"With only the 27 hearing participants who have 20 or more trials per condition, a variant, no effect is significant either (smallest p = 0.1035).",
"semantic-control-n400-no-group-difference":"The 15 sites were chosen after the results were first tabulated; under the adopted threshold both site sets give this outcome. Over 15 sites the difference is significant in two of the added variants, with F7 and F8 as the frontal sites (p just under 0.05) and with 20 or more trials per condition (p = 0.0344).",
"fig4b-semantic-p600-hearing-right":"With only participants who have 20 or more trials per condition, a variant, the hearing group's interaction is not significant (p = 0.1011).",
"fig4a-semantic-p600-deaf-none":"Three added variants also find an effect, F7 and F8 as the frontal sites (Violation x Laterality p = 0.0265) and a minimum of 15 or 20 trials per condition (main effect p = 0.0418 and 0.0205, both negative).",
"fig5-agreement-p600-group-interaction":"The two deaf participants with late responses do not explain it. Without them p = 0.0631, and with their events moved p = 0.0697. With only participants who have 20 or more trials per condition p = 0.0153.",
"fig6-double-p600-group-interaction":"When 15 or 20 trials per condition are required, a variant, p rises to 0.0513 and 0.0796 and only the interaction with Laterality is significant.",
"fig6b-double-p600-hearing-posterior":"With F7 and F8 as the frontal sites one interaction over the 15 sites is significant (p = 0.0305), and with 20 or more trials per condition the nine-site effect is not (p = 0.0603).",
"fig7-word-order-p600":"The part about the groups depends on the names of the frontal sites, which are a reading. With F7 and F8 in place of F3 and F4, a variant, the four-way interaction with Group has p = 0.0201, which would make the outcome partially reproduced.",
"table5-deaf-erp-reading-none":"With 15 or more trials per condition it reaches r = .369, p = 0.0488, and with 20 or more r = .364, p = 0.0619.",
"table5-final-word-reading-none":"With 15 or 20 trials per condition required at the final word, two or three hearing correlations are still significant.",
}
FIN="With 15 or 20 trials per condition required at the final word (54 and 50 participants) the outcome is the same"
ADD.update({
"fig4cd-semantic-final-n400":FIN+" (p = 0.0005 and 0.0008).",
"fig5cd-agreement-final-n400":FIN+" (p = 0.0230 and 0.0143).",
"fig6cd-double-final-n400":FIN+" (p = 0.0002 and p < 0.0001).",
"fig7cd-word-order-final-n400":FIN+" (both p < 0.0001).",
"final-word-n400-no-group-difference":FIN+" (smallest p = 0.0630 and 0.1442)."})
# two outcomes newly marked
NEW={"fig4a-semantic-n400-deaf","fig7-word-order-p600"}
P="entries/emmorey-2025/reproduce_emmorey_2025.ipynb"; nb=json.load(open(P)); C=nb["cells"]
cur=None; done=set(); REST="The outcome rests on the adopted reading, an assumption."
for c in C:
    s="".join(c["source"]); m=re.match(r"### (\S+)",s)
    if m: cur=m[1]
    if s.startswith("**Result:") and cur in ADD:
        t=norm(s)
        t=t.replace(REST,ADD[cur]+" "+REST) if REST in t else t+" "+ADD[cur]
        if cur in NEW: t+=" The outcome rests on the reading of the sites, an assumption."
        c["source"]=wrap(t).splitlines(keepends=True); done.add(cur)
    if s.startswith("The thresholds that bring"):
        a="The right mastoid adds no rejected trials to the eye and scalp set at 100 uV."; assert a in s
        c["source"]=s.replace(a,"Adding the right mastoid to the eye and scalp set at 100 uV leaves the rates as they are.").splitlines(keepends=True)
    if s.startswith("## Summary"):
        for k in NEW:
            for o in ("reproduced","partially reproduced"): s=s.replace(f"| {k} | {o} |  |",f"| {k} | {o} | yes |")
            assert re.search(re.escape(k)+r".*yes \|",s)
        a=s.index("**How the analysis differs"); b=s.index("**What was found")
        s=s[:a]+wrap('''**How the analysis differs from the paper's.** The deposited EEG had already been band-pass
filtered at 0.01 to 30 Hz, so no reading is free of a high-pass filter. The paper does not say how artifacts were found, so a voltage threshold
set to its rejection rates stands in for its method. The names of the six prefrontal and frontal
sites are a reading, as Figure 2 was not available. The d' formula, the reference, the final-word
window and the error term of the Tukey tests are readings too. Where these change an outcome the
table says so.''')+"\n\n"+wrap('''**How much rests on the artifact reading.** Nine outcomes differ between the adopted threshold on the
eye and scalp channels and the threshold on the eye channels alone, with the left mastoid as the reference. The eye channels alone come
nearer to the paper's rejection rates; the paper's wording fits the wider set. With the eye channels alone four claims would do better
(fig4b-semantic-n400-hearing-trend, fig5-agreement-p600-group-interaction,
fig7b-word-order-p600-hearing and table5-hearing-p600-reading) and five worse
(semantic-control-n400-no-group-difference, fig4b-semantic-p600-hearing-right,
fig4a-semantic-p600-deaf-none, fig5cd-agreement-final-n400 and
fig6b-double-p600-hearing-posterior). These nine should be read as open until the authors say how
artifacts were found.''')+"\n\n"+wrap('''**Other choices.** Leaving out sub-10 and sub-16, or moving their events to undo their late
responses, changes no outcome. Screening the right mastoid gives the same outcomes as the
averaged-mastoids readings without it. A minimum number of trials changes no final-word outcome. Taking F7 and F8 as
the outer frontal sites changes five outcomes (fig4a-semantic-n400-deaf, semantic-control-n400-no-group-difference,
fig4a-semantic-p600-deaf-none, fig6b-double-p600-hearing-posterior and fig7-word-order-p600).''')+"\n\n"+s[b:].rstrip()+"\n- In sub-10 and sub-16 the brain response to each word comes 56 and 40 ms later than in the other recordings. Nothing in the dataset says why.\n"
        c["source"]=s.splitlines(keepends=True)
assert done==set(ADD),set(ADD)-done
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")

# ---- record
Y="attempts/emmorey-2025-01.yaml"; A=yaml.safe_load(open(Y)); by={o["claim"]:o for o in A["outcomes"]}
for k,t in ADD.items():
    o=by[k]; n=o["notes"]; q="Question for the authors:"
    o["notes"]=n.replace(q,t+" "+q) if q in n else n+" "+t
AS=" The rejection rates favour the other reading: 70 uV on the eye channels comes nearer to the paper's rates and keeps its order of the groups, which the adopted set reverses. The wording was preferred. No dated record shows that this choice came before the results were seen."
SITE="Assumed, since the site names change the outcome. F3 and F4 are taken as the outer frontal sites, the only reading the claims file names without Figure 2. Yum et al. (2014), which the paper cites for its 15-channel grid, gives the five rows but not the sites. F7 and F8 were run as a variant."
for o in A["outcomes"]:
    d=o.get("deviations",[])
    for i,x in enumerate(d):
        if x.startswith("Assumed") and "Artifacts are sought" in x: d[i]=x+AS
        if x.startswith("Assumed") and "Tukey" in x: d[i]=x+" The error term was chosen after the results were first tabulated."
        if x.startswith("Assumed") and "False alarms" in x: d[i]+=" No dated record shows that the d' formula was chosen before the results were seen."
        if x.startswith("The deposited EEG was already"): d[i]=x+" The 0.01 Hz high-pass is therefore part of every reading, though the paper states none."
    if o["claim"].startswith("semantic-control"): d[-1]+=" The 15 sites were chosen after the results were first tabulated."
    if o["claim"] in NEW:
        d.append(SITE); q=list(o.items()); o.clear()
        for a,b in q:
            if a=="notes": o["assumed"]=True
            o[a]=b
vs=A["findings"][0]["versions"]
A["findings"].append(dict(kind="other",statement="In two deaf participants' recordings, sub-10 and sub-16, the brain response to each word comes 56 and 40 ms later than in the others, whose shifts run from -24 to 26 ms. The delay is steady through the session. It could be a constant offset of the event codes or a slow response, and nothing in the dataset settles which. Correcting it or leaving the two out changes no outcome here.",about="data",severity="minor",versions=vs,notebook="reproduce_emmorey_2025.ipynb",output="finding-late-response"))
rows=re.findall(r"^\| ([a-z0-9-]+) \| ([^|]+) \| (.+) \|$",open("transcripts/emmorey-2025/verifier-1-report.md").read(),re.M)
assert len(rows)==43
B1='(Problem 1) Eye+scalp at 100 uV rejects 8.1% of deaf and 8.8% of hearing trials, the reverse of the paper\'s group order, and eye-only at 70 uV gives 9.6% and 7.5%, much closer to the paper. The text reason for eye+scalp is defensible, but the notebook does not mention the mismatch. Nine outcomes change under eye-only with the left mastoid and "should be reported as depending on the reading".'
R1="Outcome kept, marked as resting on an assumption as before. The notebook now states the mismatch beside the rejection rates, tabulates the outcome under each reading and lists the nine claims in the summary. The adopted set stays because the paper's wording is wider than eye artifacts and the verifier found that reason defensible. The deviation says that the rates favour the other reading."
B3="(Problem 3) Three outcomes rest on p = .047, .047 and .053 and change with the correction for extreme rates."
nine="fig4b-semantic-n400-hearing-trend fig5-agreement-p600-group-interaction fig7b-word-order-p600-hearing table5-hearing-p600-reading semantic-control-n400-no-group-difference fig4b-semantic-p600-hearing-right fig4a-semantic-p600-deaf-none fig5cd-agreement-final-n400 fig6b-double-p600-hearing-posterior".split()
B7="(Problem 7) Final-word rejection reaches 67%, leaving as few as 6 trials in a condition. The notebook gives the counts but tests no minimum."
B9="(Problem 9) Printed without comment: "
SAID="The conclusion cell already said this; it had been taken out of the notebook given to the verifier."
extra={
"fig3-hearing-better-dprime":(B3,"Outcome kept, marked as resting on an assumption. The notes already gave the dependence on the correction."),
"fig3-agreement-dprime-no-group-difference":(B3+' (Problem 10) The paper calls agreement detection near chance. The notebook\'s d\' is 0.79 (deaf) and 1.27 (hearing), with no comparison to zero.',"Outcome kept, marked as resting on an assumption. Added a test of d' against zero in each group. Both are above it."),
"dprime-semantic-double-no-difference":("(Problem 2) Tukey error term chosen after results were seen. Repeated-measures error is the sounder choice, but under the adopted d' it alone decides the claim: p = .012 against .115 with independent error.","Outcome kept, marked as resting on an assumption. The conclusion, notes and deviation now say that the error term decides it and was chosen after the results were tabulated."),
"dprime-hearing-word-order-highest":(None,"Outcome kept, marked as resting on an assumption. The notes now say when the error term was chosen."),
"table4-reading-dprime-word-order-deaf-only":(B3+" The adopted reading is the only one of four that reproduces the claim, and the correction touches 29 of 62 word order hit rates.","Outcome kept, marked as resting on an assumption. The conclusion and notes now say both things."),
"fig4a-semantic-n400-deaf":(None,"Outcome kept. The F7 and F8 run the verifier asked for would reproduce the claim, so the outcome is now marked as resting on the reading of the sites."),
"fig7-word-order-p600":(None,"Outcome kept. The F7 and F8 run the verifier asked for would make it partially reproduced, so the outcome is now marked as resting on the reading of the sites."),
"fig7a-word-order-n400-deaf-right":(B9+"Violation x Laterality p = .0014 in the group ANOVA, where the paper reports no word order effects (p > .186).",SAID),
"fig7a-word-order-p600-deaf":(B9+"site interactions p = .035 and .026, where the paper has all p > .07.",SAID),
"fig6-double-p600-group-interaction":(None,"Outcome kept. The notes now add that requiring 15 or 20 trials per condition leaves only the interaction with Laterality significant."),
"table5-final-word-reading-none":(B7,"Outcome kept. Variants with at least 15 or 20 trials per condition give the same outcome."),
}
for k in "fig4cd-semantic-final-n400 fig6cd-double-final-n400 fig7cd-word-order-final-n400 final-word-n400-no-group-difference".split(): extra[k]=(B7,"Added variants that require 15 or 20 trials per condition at the final word. The outcome is the same.")
sp={
"semantic-control-n400-no-group-difference":(" (Problem 4) The ANOVA site choice for the control words was also made after results were seen. Under the adopted threshold both site sets reproduce the claim."," The deviation says when the sites were chosen."),
"fig5-agreement-p600-group-interaction":(" (Problem 5) Late responses in sub-10 and sub-16. Both are deaf participants, so results such as the agreement P600 interaction (p = .061) could move."," Added runs without the two (p = 0.0631) and with their events moved (p = 0.0697). The outcome is the same."),
"fig5cd-agreement-final-n400":(" "+B7," Variants that require 15 or 20 trials per condition give the same outcome."),
"fig6b-double-p600-hearing-posterior":(" "+B9+"Anteriority p = .020 over nine sites, where the paper has p > .08."," The conclusion cell already gave the nine-site interaction; it had been taken out of the notebook given to the verifier.")}
res=[]
for k,o,why in rows:
    out=o.split(",")[0].split(" (")[0].strip(); assert out==by[k]["outcome"],(k,out)
    frag=o[len(out):].strip(" ,"); reason=(frag[0].upper()+frag[1:]+". " if frag and out!="blocked" else "")+why.strip(); resp="No change."
    if k in nine: a,b=sp.get(k,("","")); reason+=" "+B1+a; resp=R1+b
    elif k in extra: a,resp=extra[k]; reason+=" "+a if a else ""
    elif out=="blocked": reason+=" The archive has `Highest_degree` but no years of education, and no part of the claim can be tested as the criteria are written."
    elif k in ADD: resp="Outcome kept. The notes now give the variants with a minimum number of trials."
    res.append(dict(claim=k,agrees=True,outcome=out,reason=norm(reason),response=resp))
assert [r["claim"] for r in res]==[o["claim"] for o in A["outcomes"]]
A["verifications"]=[dict(date="2026-12-29",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
reviewed=norm('''Round 1. The first executed notebook with the conclusion cells and the summary removed (one cell still printed the outcomes), the
helper modules, the claims file and the paper. The verifier tested the helpers on synthetic data and checked the archive's file list,
participants files, CODING.xlsx, all 62 channels files and three events files. It did not re-run the notebook. Its report is
transcripts/emmorey-2025/verifier-1-report.md. It would give every claim the outcome recorded here and found no misreading of the paper
in the claims file. Points that bear on no single claim, with the reply to each. Problem 6, the right mastoid was not screened: its rejection
rates and two variants that screen it were added, and they give the same outcomes as the averaged-mastoids readings. Problem 8, the
deposited EEG is already filtered: now stated with the method. Sites: a run with F7 and F8 was added and changes five outcomes, all now marked as
resting on an assumption. When the choices were made: the notebook had said that most were fixed before any comparison was seen. No dated record shows
it, and in the transcript of the author's run the adopted readings are first named after the results were tabulated, so the statement was withdrawn.
The rule for differing readings: docs/protocol.md, Author, step 1.6, now cited in the notebook.'''),results=res)]
class Dm(yaml.SafeDumper): pass
yaml.dump(A,open(Y,"w"),Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
# ---- README
F="entries/emmorey-2025/README.md"; s=open(F).read()
for a in ("largest over central-posterior sites. | Partially reproduced |\n| Hearing readers showed no significant","with no significant difference between the groups. | Reproduced |"):
    assert s.count(a)==1; s=s.replace(a,a.replace("eproduced |","eproduced (assumption) |",1))
a="is marked as resting on an assumption.\n"; assert s.count(a)==1
s=s.replace(a,a+'''
Nine ERP outcomes change when artifacts are sought on the eye channels alone, which comes nearer to
the paper's rejection rates than the adopted eye and scalp channels. Five change when F7 and F8 are
taken as the outer frontal sites in place of F3 and F4. The notebook's summary lists them. Nothing
dated shows that the adopted readings were chosen before the results were seen.
''')
open(F,"w").write(s)
E
cp attempts/emmorey-2025-01.yaml $TMPDIR/old.yaml; cp entries/emmorey-2025/{README.md,reproduce_emmorey_2025.ipynb} $TMPDIR/
python3 $TMPDIR/edit2.py && python tools/entry.py check entries/emmorey-2025 && grep -niE "\brather\b|—" attempts/emmorey-2025-01.yaml entries/emmorey-2025/*.{py,md,ipynb} | head; git diff --stat; git diff attempts | head -60
```

```
0 error(s)
 attempts/emmorey-2025-01.yaml                     | 982 ++++++++++++++++------
 entries/emmorey-2025/README.md                    |   9 +-
 entries/emmorey-2025/criteria.py                  |  68 +-
 entries/emmorey-2025/deafread.py                  |  34 +-
 entries/emmorey-2025/reproduce_emmorey_2025.ipynb | 274 ++++--
 5 files changed, 1009 insertions(+), 358 deletions(-)
diff --git a/attempts/emmorey-2025-01.yaml b/attempts/emmorey-2025-01.yaml
index a4a66ce7..f93282e0 100644
--- a/attempts/emmorey-2025-01.yaml
+++ b/attempts/emmorey-2025-01.yaml
@@ -43,9 +43,9 @@ outcomes:
   - 46.9
   - 90.2
   - 94.3
-  notes: All ten means are within 10% of Table 3 with either reading of the control row. The largest
-    gap is 2.3 points (hearing, word order violations, 94.3 against 92). Agreement violations are far
-    the lowest, at 36.6% in deaf and 46.9% in hearing participants.
+  notes: All ten means are within 10% of Table 3 with either reading of the control row. The largest gap
+    is 2.3 points (hearing, word order violations, 94.3 against 92). Agreement violations are far the
[... 47 more lines not kept]
```

**Agent**

The record and entry pass the checks. Now the final full run, with a parallel scan for odd wording and for line-width changes in the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,os
old=open(os.environ["TMPDIR"]+"/old.yaml").read(); d=yaml.safe_load(old)
w=next((w for w in range(80,130) if yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==old),None); print("width",w)
Y="attempts/emmorey-2025-01.yaml"; A=yaml.safe_load(open(Y))
if w: yaml.safe_dump(A,open(Y,"w"),sort_keys=False,allow_unicode=True,width=w)
E
(python tools/entry.py all entries/emmorey-2025 2>&1 | tail -4) & 
python3 - <<'E'
import yaml
A=yaml.safe_load(open("attempts/emmorey-2025-01.yaml"))
from collections import Counter
print(Counter(o["outcome"] for o in A["outcomes"]),sum(bool(o.get("assumed")) for o in A["outcomes"]),len(A["findings"]))
for r in A["verifications"][0]["results"][:9]+A["verifications"][0]["results"][13:20]: print("-",r["claim"],"|",r["reason"][:330],"||",r["response"][:160])
E
wait; git diff --stat; python3 $TMPDIR/dump.py > $TMPDIR/new2.txt; diff $TMPDIR/new.txt $TMPDIR/new2.txt | grep -E "^[<>]" | grep -vE "Whole|loaded" | head -150; python tools/entry.py check entries/emmorey-2025; git status --short; date -u
```

```
width 98
Counter({'reproduced': 30, 'not_reproduced': 8, 'partially_reproduced': 3, 'blocked': 2}) 17 14
- table1-groups-reading-matched | One-tailed p = .105, .074 and .109; all two-tailed p > .14 (cell 14). || No change.
- table3-accuracy | 10 of 10 means are within 10% under both control readings (cell 16). || No change.
- fig3-hearing-better-dprime | Fragile. All four one-tailed p < .05, but double is p = .047. With the log-linear correction it is .051, which gives partial (cell 19). (Problem 3) Three outcomes rest on p = .047, .047 and .053 and change with the correction for extreme rates. || Outcome kept, marked as resting on an assumption. The notes already gave the dependence on the correction.
- fig3-agreement-dprime-no-group-difference | Fragile. t = 1.70, one-tailed p = .047, against the paper's .34. One of four readings gives p = .057; two-tailed p = .094 (cell 21). (Problem 3) Three outcomes rest on p = .047, .047 and .053 and change with the correction for extreme rates. (Problem 10) The paper calls agreement detection near chance. The notebook's d' is 0.79  || Outcome kept, marked as resting on an assumption. Added a test of d' against zero in each group. Both are above it.
- dprime-agreement-lowest | All six comparisons have p < .0001 in all eight readings (cell 23). || No change.
- dprime-semantic-double-no-difference | Fragile. Deaf word order minus semantic is +0.64, p = .012. Six of eight readings reproduce it (cell 25; B2). (Problem 2) Tukey error term chosen after results were seen. Repeated-measures error is the sounder choice, but under the adopted d' it alone decides the claim: p = .012 against .115 with independent error. || Outcome kept, marked as resting on an assumption. The conclusion, notes and deviation now say that the error term decides it and was chosen after the results we
- dprime-hearing-word-order-highest | Fragile. Both p < .0001. It fails with pooled controls and independent error (cell 27). || Outcome kept, marked as resting
[... 186 more lines not kept]
```

**Agent**

No outcome changed in this round: the verifier would give all 43 claims the outcome already recorded. That is 30 reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. I re-ran the entry from a clean environment, it passes its checks, and the original readings give the same numbers as before. Nothing is committed.

## Corrected
- **Timing of my choices:** the notebook said most readings were fixed before I looked at any comparison. No dated record shows that. In the author run's transcript, the adopted readings are first named after the results were tabulated, so I withdrew the statement.
- **Artifact rejection:** the notebook now says that using the eye channels alone comes closer to the paper's rejection rates, and that my eye and scalp set reverses the group order. I kept my choice because the paper's wording is broader than eye artifacts, and the verifier called that reason defensible. The nine claims that depend on it are listed in the summary as open.
- **Two more outcomes marked as assumptions:** `fig4a-semantic-n400-deaf` and `fig7-word-order-p600` depend on which frontal electrodes were used. 17 outcomes now carry that mark.
- **Smaller points:** the notebook now states the earlier filtering alongside the method, and says which choices came after the results were seen.

## Added
| Check | Result |
|---|---|
| Leaving out or time-shifting the two late recordings (sub-10, sub-16) | no outcome changes |
| Screening the right mastoid for artifacts | same outcomes as the averaged-mastoid readings |
| At least 15 or 20 trials per condition | no final-word outcome changes; several critical-word ones do |
| F7/F8 in place of F3/F4 | five outcomes change |
| Agreement d' against chance | above zero in both groups |

The notebook also has new tables of every ERP claim's outcome under each reading and variant. The late responses in sub-10 and sub-16 are recorded as a new minor finding, placed last.

## Not done
- **Electrode names:** Figure 2 was not available. [Yum et al. (2014)](https://neurocoglabs.sdsu.edu/manuscripts/YUM.PsychoPhys.2014.pdf), which the paper cites for its grid, gives the five rows but not the sites, so F3/F4 is still an assumption.
- **Late recordings:** the data cannot show whether the delay is a timing offset or a slow response.
- **Reader questions:** none added, because the verifier found no misreading of the paper that changes a test.
- **Critical findings:** none are rated critical, so there are none to review in round 2.

## End of run

38 turns, 12 minutes, $4.39 at API prices, result: success.
