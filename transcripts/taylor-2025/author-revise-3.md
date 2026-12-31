# taylor-2025 · author-revise-3 · run 52738879153

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/taylor-2025/verifier-3-report.md; ls -la entries/taylor-2025 transcripts/taylor-2025; git status --short | head; wc docs/protocol.md; grep -rn "proposed" docs tools --include=*.md --include=*.py | head -40
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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

```
Wed Dec 30 11:37:19 UTC 2026
**Round 3 verification, taylor-2025-01**

The attempt record holds 10 proposed changes among its 33 outcomes. **I agree with none of them. All ten verified outcomes should stand for now.**

The reason is the same for all ten: the analysis behind them did not run in the re-executed notebook. This is a lack of evidence, not evidence that the proposed outcomes are wrong.

Cell numbers are 0-based. A = `arial_light_and_networks`, R = `reproduce_taylor_2025`, G = `geometric_variants`.

## 1. What the re-executed notebook shows

- **The server refused again.** A1 prints "the authors' repository answered HTTP 403" for tries 1 to 4 of 4.
- **Nothing was computed.** The other ten code cells (A2, A4, A5, A8, A11, A14, A17, A20, A23, A26) print only "NOT RUN: the authors' server refused the repository…". There are no distances, fits, figures or outcome table.
- **The proposed numbers appear only as typed text.** They are in A6, A9, A12, A15, A18, A21, A24 and A27, and in the record. I cannot trace any of them to the data.
- **The cells the record cites are empty of results.** These are `arial-light-planned` (A11), `arial-light-controls` (A17), `arial-light-geometry` (A20) and `arial-light-networks` (A23).

## 2. Proposed changes

| Claim | Proposed outcome | Agree | My outcome | Reason |
|---|---|---|---|---|
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep taylor; wc attempts/taylor-2025-01.yaml; ls -laR executed 2>/dev/null | head -40; cat entries/taylor-2025/README.md entries/taylor-2025/entry.yaml entries/taylor-2025/authors_repo.py; git diff tools/runner/chain.sh | head -30
```

```
taylor-2025-01.yaml
 1415 14961 96910 attempts/taylor-2025-01.yaml
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 30 11:37 .
drwxr-xr-x 21 runner runner 4096 Dec 30 11:37 ..
drwxr-xr-x  3 runner runner 4096 Dec 30 10:55 taylor-2025

executed/taylor-2025:
total 1020
drwxr-xr-x 3 runner runner   4096 Dec 30 10:55 .
drwxr-xr-x 3 runner runner   4096 Dec 30 11:37 ..
-rw-r--r-- 1 runner runner    827 Dec 30 10:55 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 09:17 .venv
-rw-r--r-- 1 runner runner  52121 Dec 30 10:55 arial_light_and_networks.ipynb
-rw-r--r-- 1 runner runner 196988 Dec 30 10:53 geometric_variants.ipynb
-rw-r--r-- 1 runner runner 310687 Dec 30 10:13 ica_and_distance_checks.ipynb
-rw-r--r-- 1 runner runner 455167 Dec 30 09:48 reproduce_taylor_2025.ipynb
-rw-r--r-- 1 runner runner    492 Dec 30 10:55 result.json

[... 231 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/taylor-2025-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: taylor-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005594
6	  version: 1.0.3
7	  doi: 10.18112/openneuro.ds005594.v1.0.3
8	  relation: primary
9	paper: doi:10.1162/nol.a.19
10	date: '2026-12-30'
11	entry: taylor-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1396 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/taylor-2025; python3 - <<'E'
import json
nb=json.load(open('arial_light_and_networks.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== A{i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b46d900a-c890-4bb7-aef2-df2b12f94203/tool-results/be4ybl9n3.txt

Preview (first 2KB):
=== A0 markdown None
# Taylor et al. (2025), OPENNEURO:ds005594: the paper's own font, and the neural networks

Fourth notebook of the entry, added after the second round of verification. It repeats the tests of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) that need letter images with **Arial Light, the paper's own font**, and tests the three claims of Figure 8 on the authors' network RDMs. EEG: 15 participants of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, Methods' preprocessing.

**Why now.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa, commit cb102ba9, the one the claims file cites) refused every request in the first two author runs (HTTP 403) and answered in the third. `authors_repo.py` reads it and lists what is used. If the server refuses again, the cells below say so.

**What it decides.** The outcomes in the attempt record are those the verifier agreed with, from the other notebooks, where the letters are drawn in a stand-in font. Where this notebook gives another outcome, the record holds it as *proposed*, for a further round of verification. The criteria are those of the claims file.

**Main analysis and variants.** The Methods decide the main analysis: samples concatenated, reading (a) of O1. V1 averages the samples over time, V2 mislabels the last four letters, "O1 b" is the other reading of the response rule. V3 (the code's ICA) was not run with this font.

| Claims | Data | Inputs from the authors' repository |
|---|---|---|
| Figures 2D, 4, 5, Supplement F | dataset (2D uses no EEG) | the font |
| Supplement D (five claims) | with inputs | the font, frequency and phoneme RDMs |
| Figure 7 (six claims) | dataset | the font, Grom
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 20000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b46d900a-c890-4bb7-aef2-df2b12f94203/tool-results/be4ybl9n3.txt
```

```
=== A0 markdown None
# Taylor et al. (2025), OPENNEURO:ds005594: the paper's own font, and the neural networks

Fourth notebook of the entry, added after the second round of verification. It repeats the tests of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) that need letter images with **Arial Light, the paper's own font**, and tests the three claims of Figure 8 on the authors' network RDMs. EEG: 15 participants of [OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), snapshot 1.0.3, Methods' preprocessing.

**Why now.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa, commit cb102ba9, the one the claims file cites) refused every request in the first two author runs (HTTP 403) and answered in the third. `authors_repo.py` reads it and lists what is used. If the server refuses again, the cells below say so.

**What it decides.** The outcomes in the attempt record are those the verifier agreed with, from the other notebooks, where the letters are drawn in a stand-in font. Where this notebook gives another outcome, the record holds it as *proposed*, for a further round of verification. The criteria are those of the claims file.

**Main analysis and variants.** The Methods decide the main analysis: samples concatenated, reading (a) of O1. V1 averages the samples over time, V2 mislabels the last four letters, "O1 b" is the other reading of the response rule. V3 (the code's ICA) was not run with this font.

| Claims | Data | Inputs from the authors' repository |
|---|---|---|
| Figures 2D, 4, 5, Supplement F | dataset (2D uses no EEG) | the font |
| Supplement D (five claims) | with inputs | the font, frequency and phoneme RDMs |
| Figure 7 (six claims) | dataset | the font, Gromov-Wasserstein distances |
| Figure 8 (three claims) | with inputs | the font, layer RDMs of the six networks |

=== A1 code None
import os
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +20001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b46d900a-c890-4bb7-aef2-df2b12f94203/tool-results/be4ybl9n3.txt
```

```
in >= 50) & (t.bin < 150)]; early = early.loc[early.Jp.idxmax()]
        print(f"{run:12s} peaks W {a.W:.4f} at {a.bin:.0f}, J {b.J:.4f} at {b.bin:.0f}; partial W {c.Wp:.3f} at {c.bin:.0f}, J {d.Jp:.3f} at {d.bin:.0f} (before 150 ms {early.Jp:.3f} at {early.bin:.0f}) | mean W - J {m:+.4f}, largest {e.max():.3f} at {e.idxmax()} | "
              f"least BF 70 to 100 ms {f[(f.index >= 70) & (f.index < 100)].min():.4g}, 130 to 160 ms {f[(f.index >= 130) & (f.index < 160)].min():.4g}, median later {late:.3g} | J below zero in {neg}, HDI in {below} of 60 | {' '.join(v.values())}")
    print("outcomes in the order: early-peak, partial-peaks, poi-difference, evidence-periods, jaccard-negative-late")
    TC = {k: course(k) for k in RUNS}
    for k, t in TC.items(): fig5(k, t)
    for k in (1000, 2000, 3000, 4000): fig5(f"seed +{k}", course("main", k), keep=False)
    fig5("1 ms later", course("main", shift=1), keep=False)
    fig, ax = plt.subplots(figsize=(8, 3)); t = TC["main"]
    for m, c in (("W", "tab:blue"), ("J", "tab:orange")): ax.plot(t.bin + 5, t[m], c=c, label=m); ax.plot(t.bin + 5, t[m + "p"], c=c, ls="--", lw=.8, label=m + " partial")
    ax.legend(fontsize=7); ax.set_xlabel("ms from stimulus onset"); ax.set_ylabel("correlation (median)"); plt.show()
    print(f"range of the plotted medians {t[['W', 'J', 'Wp', 'Jp']].values.min():.3f} to {t[['W', 'J', 'Wp', 'Jp']].values.max():.3f}", clock())

=== A15 markdown None
**Result with the paper's font.** All five outcomes are those of the main notebook. fig5a-early-peak is reproduced (0.169 at 100 ms, 0.126 at 110 ms, also with four more seeds and with bins one sample later), and no longer by a hair, but with V2 the Jaccard height (0.117) is below its lower limit of 0.12. fig5b-partial-peaks is partially reproduced, as the largest Jaccard partial correlation (0.057) comes at 290 ms. fig5a-poi-difference (+0.018, largest at 140 ms), fig5c-evidence-periods and fig5a-jaccard-negative-late (58 of 60 bins, HDI below zero
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat executed/taylor-2025/.clean-run.json executed/taylor-2025/result.json; python3 - <<'E'
import json
nb=json.load(open('executed/taylor-2025/arial_light_and_networks.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        for o in c['outputs']: print(i, str(o.get('text',o))[:700])
for f in ['reproduce_taylor_2025','geometric_variants','ica_and_distance_checks']:
    nb=json.load(open(f'entries/taylor-2025/{f}.ipynb'))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if c['cell_type']=='markdown' and (i==0 or any(k in s.lower() for k in ['third','arial_light','propos','own font','own neural','repository','server','summary'])):
            print(f'\n=== {f} {i}\n{s}')
E
```

```
{
 "entry": "taylor-2025",
 "hash": "0577d8d80dd92c939651349ac093092035ee2f05edc6aa552f269998a343116a",
 "finished": 1798628116,
 "results": [
  {
   "notebook": "reproduce_taylor_2025.ipynb",
   "ok": true,
   "seconds": 1847,
   "sha256": "799b1f5eabecc6312e3b0bc3ae550b646bdcda0b6f91b796a42cece29e4a9369"
  },
  {
   "notebook": "ica_and_distance_checks.ipynb",
   "ok": true,
   "seconds": 1542,
   "sha256": "da50c370646af656ca63094d52aeebd2f2396ac0dd35689a934659d7a154578b"
  },
  {
   "notebook": "geometric_variants.ipynb",
   "ok": true,
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n -iE "403|refus|answer(ed|s)|HTTP 200|authors' repository read" transcripts/taylor-2025/author-revise-2.md | cut -c1-260 | head -60; echo; cat transcripts/taylor-2025/author-revise-2-report.md; grep -n "0.0402\|0\.0480\|+0.048\|holds for 50\|closest_for\|HDI 0.002" transcripts/taylor-2025/author-revise-2.md | cut -c1-300 | head -30
```

```
Wed Dec 30 11:37:36 UTC 2026
334:1 {'kind': 'metadata_insufficient', 'severity': 'major', 'notebook': 'reproduce_taylor_2025.ipynb', 'output': 'finding-no-stimuli', 'statement': "The snapshot holds no stimulus images and no font file, only the letter's identity and, in its title and task 
444:THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
445:every request from the machines of both author runs (HTTP 403), and is not free. The main stand-in is Arimo, an open font
490:# Text read. The published article as served by PubMed Central (PMC12534030, open access JATS): main
809:server refused every request (HTTP 403) in the first two author runs of this attempt and answered in the third, so it is
810:asked several times, and `load` returns None when it refuses: the sections that need it then say that they were not run.
875:    """The repository at COMMIT, or None when the server refuses every try."""
884:        print(f"the authors' repository answered {why} (try {k + 1} of {tries})")
1509:NOT_RUN = "NOT RUN: the authors' server refused the repository. The text around this cell describes the run in which it answered."
1512:    print(clock(), "authors' repository read at commit", A.COMMIT[:8], "; files:", len(repo.names))
1815:[0.0 min] authors' repository read at commit cb102ba9 ; files: 506
1933:f=$(grep -ln "proposed:" attempts/*.yaml | head -1); echo $f; grep -n "proposed:" -B3 -A12 $f | head -40; grep -n "403\|refused\|GIN" entries/taylor-2025/*.py entries/taylor-2025/README.md | cut -c1-200
1954:entries/taylor-2025/authors_repo.py:4:server refused every request (HTTP 403) in the first two author runs of this attempt and answered in the third, so it is
1956:entries/taylor-2025/controls.py:7:refused access. The transcriptions below are standard German ones. While preparing, each was compared with the 24 PanPhon
1982:**Why now.** The authors' repository (https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa, 
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  curl -sS -o /dev/null -w "%{http_code} %{size_download} %{content_type}\n" -r 0-1000 --max-time 120 https://gin.g-node.org/JackEdTaylor/lettersim-ot-rsa/archive/cb102ba93b93bb3aa8ae1e5c411bbb7ff503814a.zip; sed -n 1,80p tools/entry.py; grep -n "agrees\|proposed\|blocked_by" tools/entry.py tools/*.py schemas/* 2>/dev/null | head -40; grep -ln "Round 3" attempts/*.yaml | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  sed -n 2085,2132p transcripts/taylor-2025/author-revise-2.md | cut -c1-900; ls schemas* */*schema* 2>/dev/null | head; sed -n 405,460p tools/entry.py; python3 - <<'E'
import json,glob
for f in glob.glob('**/attempt*.json',recursive=True)[:3]:
    s=json.load(open(f)); print(f); print(json.dumps(s['properties'].get('verifications') or s,indent=0)[:3500]); print(list(s['properties'])); print(json.dumps(s['properties']['findings'])[:3000])
E
grep -n "V2\|sharp s\|umlaut" claims/taylor-2025.yaml | head -20; grep -rn "third\b" entries/taylor-2025/*.py
```

````
EOF
executed/taylor-2025/.venv/bin/python -W ignore $TMPDIR/nb/dev2.py $TMPDIR | cut -c1-700; date -u
```

```
#### []
[0.0 min] authors' repository read at commit cb102ba9 ; files: 506
#### ['sanity']
[0.0 min] recordings processed: 15 ; letter epochs kept: {1: 705, 2: 748, 3: 746, 4: 745, 6: 743, 7: 744, 8: 747, 9: 750, 10: 749, 11: 750, 12: 749, 13: 750, 14: 730, 15: 749, 16: 715}
channels: posterior 30 , all 64 ; amplitude range of the mean ERPs (uV): [-19.9, 13.6]
#### ['sanity', 'arial-light-distances']
Arial Light, 250 pixels: rho of Jaccard and Wasserstein 0.574; the authors' stored tables 0.574
against the stored tables: Jaccard differs by at most 0.00013, Wasserstein by at most 2.10%; letter sizes by at most 0.018%
pairs aligned differently when the first of several equal peaks is taken: 39, 27 of them with i or l
stand-in font with the code's rule: rho 0.599; rank correlation with Arial Light, Jaccard 0.964, Wasserstein 0.911
ink per letter of the stand-in, Arimo lightened (main): over that of Arial Light 1.009 on average (0.912 to 1.120, spread 4.1%), rank correlation 0.990
ink per letter of the stand-in, Arimo eroded (first round): over that of Arial Light 1.018 on average (0.918 to 1.165, spread 5.7%), rank correlation 0.978
[0.1 min]
#### ['arial-light-controls']
posterior, main: W +0.0473 partial -0.0094 [-0.030, +0.010]; J +0.0402 partial +0.0188 [-0.001, +0.038]; size +0.0957 partial +0.0847 [+0.065, +0.104]; phoneme +0.0047 partial -0.0028 [-0.023, +0.017]; name +0.0249 partial +0.0213 [+0.002, +0.041] | (a) False (b) False, phonological HDIs include zero: plain False, partial False
[... 248 more lines not kept]
````

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    t=open(f).read()
    if 'proposed:' not in t or 'Round 3' not in t: continue
    d=yaml.safe_load(t)
    p=[o for o in d['outcomes'] if o.get('proposed')]
    if p and len(d['verifications'])>=3:
        print(f); print(p[0]['proposed']); v=d['verifications'][-1]; print({k:x for k,x in v.items() if k!='results'}); print(v['results'][:2]); n+=1
    if n==3: break
E
git log -3 --format='%h %ad %s'; grep -rn "taylor-2025" --include=*.md --include=*.yaml --include=*.json -l . 2>/dev/null | grep -v "^./executed\|transcripts" | head
```

```
attempts/gabriel-2025-01.yaml
{'outcome': 'partially_reproduced', 'reason': "The shuffled-label control the round-2 report asked for shows the shocked mice's pre-shock value under C1 N1 equals their value with shuffled outcomes (0.489 against 0.476), and above the shuffled values the pre-shock difference is not significant in any cohort or coding (p >= 0.55); the C1 N1 difference there comes from the non-shocked mice scoring below their own shuffled values (0.108 against 0.230). The shock epoch difference stays above the shuffled values (C1 N1 p = 0.046 to 0.054, C2 N1 p = 0.0018 to 0.013). The claim holds for the shock epoch and not for the pre-shock epoch. The round-3 verifier did not agree and would keep reproduced (assumed C1 N1 and the clock tone windows). The criterion asks only for shocked mice higher with Sidak p < 0.05 in the pre-shock and shock epochs, which C1 N1 meets in all three cohorts; the shuffled-label control is not in the criterion or the paper, so its result belongs in the notes as a caveat. Under C1 N1 with all mice the shock epoch above the shuffled values also fails (p = 0.054), and citing C2 N1 for it mixes readings. The control uses 5 permutations per mouse and is degenerate in 5 of 16 mice."}
{'date': '2026-11-16', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': 'Round 3. Only the two changes of outcome proposed after round 2 (figs2-innate-behaviors and fig3a-decoding-shock-gt-ns) and the analysis behind them in the re-executed notebook (cells 56 to 58 and 71 to 74), with the claims file and the paper. Report in transcripts/gabriel-2025/verifier-3-report.md.'}
[{'claim': 'figs2-innate-behaviors', 'agrees': True, 'outcome': 'not_reproduced', 'reason': 'The numbers come from the data (cell 57): escape frames are the calcium frames off the platform in the last 2 s of each tone, as the STAR Methods and the claims file define them, escape cells are called 
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
t=open('attempts/taylor-2025-01.yaml').read(); d=yaml.safe_load(t)
for w in range(95,125):
    if yaml.dump(d,sort_keys=False,allow_unicode=True,width=w)==t: print('roundtrip width',w)
import difflib
o=yaml.dump(d,sort_keys=False,allow_unicode=True,width=100)
print(len([l for l in difflib.unified_diff(t.splitlines(),o.splitlines(),lineterm='')]))
E
sed -n 1,40p entries/taylor-2025/letter_models.py; sed -n 1,20p entries/taylor-2025/controls.py; sed -n 1,20p entries/taylor-2025/networks.py
python3 - <<'E'
import json,re
for f in ['reproduce_taylor_2025','geometric_variants','ica_and_distance_checks']:
    nb=json.load(open(f'entries/taylor-2025/{f}.ipynb'))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        for m in re.finditer(r"[^.\n]*(arial_light|third|own font|own neural|refus|GIN)[^\n]{0,160}",s):
            print(f[:9],i,c['cell_type'],m.group(0)[:330])
E
```

```
roundtrip width 100
0
"""Letter images and model RDMs: Jaccard, Wasserstein and Gromov-Wasserstein distance (Taylor et al. 2025).

"M" and "G" are the definitions in the opening comment of claims/taylor-2025.yaml (Methods, Model RDMs and
Analyses of Geometric Invariance; Supplement A; the paper's 00_get_orth_model_rdms.py as the claims file reports it).

THE FONT IS A STAND-IN. The paper's Arial Light (Arial-Lgt.ttf) is in the authors' GIN repository, which refused
every request in the first two author runs (HTTP 403), and is not free. The fourth notebook uses it (authors_repo.py). The main stand-in is Arimo, an open font
drawn to Arial's metrics, made lighter along its own weight axis: each outline point is moved from the regular weight by
0.73 of the step from bold to regular, continued in the same direction (`lighten`). The amount makes the mean ink per
letter equal to that in the paper's Supplementary Figure 8 (letter size, pixel sums at 250 pixels, read from the figure
while preparing). This replaces the first round's stand-in, Arimo with its strokes eroded by 0.0134 em on every side, which
also shortened the letters. Over the 30 letters the ink of the lightened font agrees better with the figure (rank
correlation 0.99 against 0.98; spread of the ratio 4.2% against 5.5%). It was chosen on those numbers alone, before it was
compared with neural data. The other fonts are shown as variants.

Assumption on the optimiser (G): for a given transport plan the best rotation, scale and translation of the point
cloud are found with Nelder-Mead, and the plan is solved again, until the distance stops falling. The starting values are
the paper's five equidistant ones for rotation and scale; translation starts where the centres of mass meet (T alone also
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR; cat > $TMPDIR/nbedit.py <<'EOF'
import nbformat
D='entries/taylor-2025/'
def edit(name,subs):
    raw=open(D+name).read(); nb=nbformat.read(D+name,4)
    print(name,'roundtrip',nbformat.writes(nb).strip()==raw.strip())
    for i,a,b in subs:
        c=nb.cells[i]; assert c.source.count(a)==1,(name,i,a,c.source.count(a)); c.source=c.source.replace(a,b)
    nbformat.write(nb,D+name)
def pyf(name,subs):
    s=open(D+name).read()
    for a,b in subs: assert s.count(a)==1,(name,a); s=s.replace(a,b)
    open(D+name,'w').write(s)
A="`arial_light_and_networks.ipynb`"
edit('reproduce_taylor_2025.ipynb',[
 (0,"added after the second round of verification, repeats the tests with the paper's own font and tests Figure 8 on the authors' network RDMs.","added after the second round of verification, is written to repeat the tests with the paper's own font and to test Figure 8 on the authors' network RDMs. It needs the authors' server, and prints no result when that refuses."),
 (0,"refused every request in the first two author runs (HTTP 403) and answered in the third.","refused every request in the first two author runs (HTTP 403), answered in the third, and refused again when the entry was executed for the third round of verification."),
 (0,"The outcomes stated here are the verified ones. Ten of them change with the authors' files, as "+A+" shows, and the attempt record holds those changes as proposed.","The outcomes stated here are the verified ones. In the third author run ten of them changed with the authors' files. The third round of verification did not agree with the ten changes, because the executed "+A+" shows no result. They stay in the attempt record as proposed and decide nothing here."),
 (33," With the paper's own font ("+A+") the Jaccard median is below the Wasserstein median and the outcome would be partially reproduced."," A change to partially reproduced, from a test with the paper's own font, is proposed in the attempt record. The third round of verification did not agree with it, as the executed notebooks do not show that test."),
 (36," With the paper's own font ("+A+") the claim is reproduced."," A change to reproduced, from a test with the paper's own font, is proposed in the attempt record. The third round of verification did not agree with it, as the executed notebooks do not show that test."),
 (39," With the paper's own font ("+A+") it is positive as well.",""),
 (42," With the paper's own font ("+A+") both are above 1 and below 15, which would be partially reproduced."," A change to partially reproduced, from a test with the paper's own font, is proposed in the attempt record. The third round of verification did not agree with it, as the executed notebooks do not show that test."),
 (45," The authors' own neural RDMs, compared in "+A+", confirm it."," The comparison with the authors' own neural RDMs in "+A+" needs their server and is not relied on here."),
 (48," With the paper's own font ("+A+") it holds for all 50 with concatenated samples too."," A change to reproduced, from a sweep with the paper's own font, is proposed in the attempt record. The third round of verification did not agree with it, as the executed notebooks do not show that sweep."),
 (66,"With concatenated samples it fails with all five fonts, and with the paper's own font ("+A+") too, so here","With concatenated samples it fails with all five fonts, so here"),
 (79,"which refused every request until the third author run. "+A+" now tests the three claims on them; the outcomes stay blocked until a further round has reviewed that.","which refused every request in the first two author runs, answered in the third, and refused again when the entry was executed for the third round of verification. "+A+" is written to test the three claims on them, but its executed copy shows no result, so the third round did not agree with the proposed change to reproduced and the claims stay blocked."),
 (80,A+" replaces the stand-in font and the phoneme transcriptions by the authors' own.",A+" is written to replace the stand-in font and the phoneme transcriptions by the authors' own, when their server answers."),
 (80,"The noise ceiling does not depend on the font, and the authors' own neural RDMs match averaged samples in all 15 participants ("+A+").","The noise ceiling does not depend on the font."),
 (80,"The paper's own font settles them: with it, and with concatenated samples, fig4-partial-wasserstein, supp-f-prior-sensitivity, supp-d-all-channels-similar and fig7-invariance-no-gain-poi are reproduced, fig4-jaccard-correlation and fig4-h2-wasserstein-above-jaccard partially reproduced, and supp-d-no-phonological-effect, with the authors' transcriptions, not reproduced. The three claims of Figure 8 can then be tested and are reproduced. These ten changes are proposed in the attempt record and are not in the table above.",
  "The paper's own font could settle them, but no executed notebook shows a test with it.\n\n**Ten proposed changes, not agreed.** In the third author run, the only one in which the authors' server answered, the tests with the paper's font and files gave another outcome for ten claims: fig4-jaccard-correlation, fig4-partial-wasserstein, fig4-h2-wasserstein-above-jaccard, supp-f-prior-sensitivity, supp-d-no-phonological-effect, supp-d-all-channels-similar, fig7-invariance-no-gain-poi and the three claims of Figure 8. The server refused when the entry was executed again, so the third round of verification could trace none of these results to the data and agreed with none of the changes. It called this a lack of evidence, not evidence that the changes are wrong. They stay as proposed in the attempt record and are not in the table above."),
])
edit('geometric_variants.ipynb',[
 (0,A+" repeats the tests with Arial Light and all six networks.",A+" is written to repeat the tests with Arial Light and all six networks, when the authors' server answers."),
 (8," With the paper's own font ("+A+") none is, with concatenated samples either."," A change to reproduced, from a test with the paper's own font, is proposed in the attempt record. The third round of verification did not agree with it, as the executed notebooks do not show that test. Roboto Light, the one other font shown here, fails as well."),
 (24,"but its server refused every request until the third author run (HTTP 403),","but its server refused every request (HTTP 403) in the first two author runs, and again when the entry was executed for the third round of verification,"),
 (24,A+" now tests the claims on all six.",A+" is written to test the claims on all six and prints no result when the server refuses."),
 (26," "+A+" shows that some do.",""),
 (27,"brings the paper's result back, and so does the paper's own font.","brings the paper's result back. A change of this claim and of the three on Figure 8 to reproduced is proposed in the attempt record; the third round of verification did not agree, as the executed notebooks show no result for it."),
])
S="**Seen in the third author run only, not verified.** The executed copy shows no numbers for this section when the server refuses. "
edit('arial_light_and_networks.ipynb',[
 (0,"It repeats the tests of","It is written to repeat the tests of"),
 (0,"and tests the three claims of Figure 8","and to test the three claims of Figure 8"),
 (0,"and answered in the third. `authors_repo.py` reads it and lists what is used. If the server refuses again, the cells below say so.","and answered in the third. It refused again when the entry was executed for the third round of verification. `authors_repo.py` reads it and lists what is used. When the server refuses, the cells below print NOT RUN and nothing is computed."),
 (0,"Where this notebook gives another outcome, the record holds it as *proposed*, for a further round of verification.","In the third author run this notebook gave another outcome for ten claims, and the record holds these as *proposed*. The third round of verification reviewed them and agreed with none, because the executed copy it was given shows no result. It called this a lack of evidence, not evidence that the proposed outcomes are wrong.\n\n**How to read the text below.** Every number in the text cells was printed in the third author run. Where the cell above it prints NOT RUN, the number cannot be checked in this copy and supports no outcome. A run in which the server answers prints all of them."),
 (6,"**The distances.** With",S+"\n\n**The distances.** With"),
 (9,"**What the authors' files show.** In all",S+"\n\n**What the authors' files show.** In all"),
 (12,"**Result with the paper's font, samples concatenated (Methods).** fig2d",S+"\n\n**With the paper's font, samples concatenated (Methods).** fig2d"),
 (12,"Two causes are thus kept apart. The stand-in font caused the failures of fig4-partial-wasserstein and supp-f-prior-sensitivity. What remains of the failures of fig4-jaccard-correlation, fig4-partial-jaccard and fig4-h2-wasserstein-above-jaccard comes from the paper's text and code disagreeing on concatenation.","Two causes would thus be kept apart: the stand-in font for the failures of fig4-partial-wasserstein and supp-f-prior-sensitivity, and the paper's text and code disagreeing on concatenation for what remains of the failures of fig4-jaccard-correlation, fig4-partial-jaccard and fig4-h2-wasserstein-above-jaccard. The rows with the stand-in font and the code's rule for equal peaks are there to tell the font from that rule, and are missing too when the server refuses."),
 (15,"**Result with the paper's font.** All",S+"\n\n**With the paper's font.** All"),
 (18,"**Result with the paper's font and the authors' control RDMs.** supp",S+"\n\n**With the paper's font and the authors' control RDMs.** supp"),
 (21,"**Result with the paper's font.** fig7",S+"\n\n**With the paper's font.** fig7"),
 (24,"**Result.** All three claims are **reproduced** by",S+"\n\n**With the six networks.** All three claims are **reproduced** by"),
 (24,"With all three training sets this is no longer so,","With all three training sets this was no longer so,"),
 (25,"The outcome the criterion gives for each claim, with","The outcome the criterion gives for each claim when the server answers, with"),
 (27,"Claims whose outcome with the paper's font differs from the verified one. The record holds each change under `proposed`.","This notebook decides no outcome. In the third author run, the only one in which the authors' server answered, ten claims had another outcome with the paper's font and files than the verified one. The third round of verification agreed with none of the ten changes, because the executed copy shows no result. The verified outcomes stand, and the record keeps each change under `proposed` with the verifier's view."),
 (27,"| Claim | Data | Verified outcome (stand-in font) | With the paper's font |","| Claim | Data | Outcome (stand-in font) | Proposed from the third author run, not agreed |"),
 (27,"The other claims that need letter images keep their outcome:","In that run the other claims that need letter images kept their outcome:"),
 (27,"**What was learned about the paper.** Its printed numbers come from neural RDMs averaged over time, where the Methods concatenate, and with four letters mislabelled. Its stored Jaccard variant with translation compares letters in Arial Light with letters in Arial regular. Neither changes the paper's main conclusion here: with averaged samples and correct labels, Wasserstein distance is above Jaccard distance with a Bayes factor of 90.","**What that run suggested about the paper, not verified.** The authors' stored neural RDMs matched samples averaged over time, where the Methods concatenate, with four letters mislabelled. The stored Jaccard variant with translation matched letters in Arial Light compared with letters in Arial regular. With averaged samples and correct labels, Wasserstein distance was above Jaccard distance with a Bayes factor of 90."),
 (27,"**How this differs","**What would settle it.** An execution of this notebook in which the server answers, or a public copy of the files at the cited commit that it can read. The ten changes can then be reviewed on printed numbers.\n\n**How this differs"),
])
pyf('authors_repo.py',[("server refused every request (HTTP 403) in the first two author runs of this attempt and answered in the third, so it is\nasked several times,","server refused every request (HTTP 403) in the first two author runs of this attempt, answered in the third, and refused\nagain when the entry was executed for the third round of verification, so it is asked several times,")])
pyf('letter_models.py',[("The fourth notebook uses it (authors_repo.py).","The fourth notebook uses it when the server answers (authors_repo.py).")])
pyf('controls.py',[("the fourth notebook uses the authors' RDMs instead (authors_repo.py)","the fourth notebook uses the authors' RDMs when the server answers (authors_repo.py)")])
pyf('networks.py',[("(authors_repo.py reads them for the fourth notebook)","(authors_repo.py reads them for the fourth notebook when the server answers)")])
pyf('entry.yaml',[("drawn in a stand-in font in three notebooks and in the paper's own font, Arial Light, in the fourth.","drawn in a stand-in font in three notebooks. The fourth uses the paper's own font, Arial Light, and\n  gives results only when the authors' server answers.")])
EOF
python3 $TMPDIR/nbedit.py && git diff --stat && cat entries/taylor-2025/entry.yaml | head -12; grep -rn "\brather\b\|—" entries/taylor-2025/*.ipynb entries/taylor-2025/*.py | head
```

```
reproduce_taylor_2025.ipynb roundtrip True
geometric_variants.ipynb roundtrip True
arial_light_and_networks.ipynb roundtrip True
 entries/taylor-2025/arial_light_and_networks.ipynb | 48 +++++++++++++++-------
 entries/taylor-2025/authors_repo.py                |  4 +-
 entries/taylor-2025/controls.py                    |  2 +-
 entries/taylor-2025/entry.yaml                     |  3 +-
 entries/taylor-2025/geometric_variants.ipynb       | 10 ++---
 entries/taylor-2025/letter_models.py               |  2 +-
 entries/taylor-2025/networks.py                    |  2 +-
 entries/taylor-2025/reproduce_taylor_2025.ipynb    | 30 +++++++-------
 tools/runner/chain.sh                              |  9 +++-
 9 files changed, 68 insertions(+), 42 deletions(-)
schema_version: 1
name: taylor-2025
type: reproduction
title: Letter shape distances and the EEG response to letters (Taylor et al. 2025)
description: Tests the findings of Taylor, Sinn, Iaia and Fiebach (2025) on OpenNeuro ds005594, EEG of
  15 people reading single letters. It preprocesses the recordings, builds neural dissimilarity
  matrices, and compares them with Jaccard, Wasserstein and Gromov-Wasserstein distances between
[... 5 more lines not kept]
```

**Agent**

Notebook text is done. Next, the attempt record and README.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'EOF'
import yaml,re
P='attempts/taylor-2025-01.yaml'
d=yaml.safe_load(open(P)); before=[(o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),o.get('measured'),(o.get('proposed') or {}).get('outcome')) for o in d['outcomes']]
O={o['claim']:o for o in d['outcomes']}
def n(c,a,b,k='notes'):
    x=O[c]; assert x[k].count(a)==1,(c,a); x[k]=re.sub(' +',' ',x[k].replace(a,b)).strip()
# deviations
cnt=0
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations') or []):
        y=x.replace("It answered in the third, and arial_light_and_networks.ipynb repeats the test with that font.","It answered in the third and refused again when the entry was executed for round 3, so arial_light_and_networks.ipynb, written to repeat the test with that font, shows no result.")
        y=y.replace("(arial_light_and_networks.ipynb uses the authors' RDMs)","(arial_light_and_networks.ipynb uses the authors' RDMs when their server answers)")
        cnt+=y!=x; o['deviations'][i]=y
print('deviations changed',cnt)
n('preprocessing-epochs-kept',"The authors' table of excluded epochs, read in the third author run, confirms it. It has 43 for sub-01 and 0 for sub-07, who pressed the key in six letter trials.","The authors' own table of excluded epochs was read in the third author run only. No executed notebook shows it, and it is not relied on here.")
same={'fig2d-model-rdm-correlation':" With the paper's own font the correlation is 0.574, that of the authors' stored RDMs.",
'fig4-h1-wasserstein-positive':" With the paper's own font the outcome is the same (median 0.048, Bayes factor far above 15).",
'fig4-partial-jaccard':" With the paper's own font the outcome is the same (0.016; -0.011 with V1).",
'supp-d-controls-do-not-explain':" With the paper's own font and the authors' control RDMs the outcome is the same (-0.009 and 0.019; 0.023 and -0.008 with V1).",
'supp-d-visual-size-early':" With the paper's own font the outcome is the same (0.066 to 0.137).",
'supp-d-letter-frequency-late':" With the paper's own font and the authors' frequency RDM the outcome is the same.",
'fig5a-early-peak':" With the paper's own font the outcome is the same and less marginal (0.169 and 0.126), but the Jaccard height still falls below the limit with V2 (0.117).",
'fig5b-partial-peaks':" With the paper's own font the outcome is the same (0.057 at 290 ms).",
'fig5a-poi-difference':" With the paper's own font the outcome is the same (+0.018, largest at 140 ms).",
'fig5c-evidence-periods':" With the paper's own font the outcome is the same.",
'fig5a-jaccard-negative-late':" With the paper's own font the outcome is the same (58 of 60 bins, HDI below zero in 41).",
'fig7a-p1-gromov-lowest':" With the paper's own font it is the same (0.130, and four of eight).",
'fig7b-p1-jaccard-variability':" With the paper's own font it is the same (0.118 against 0.056, S best).",
'fig7b-jaccard-translation-worst':" With the paper's own font it is the lowest (0.040).",
'fig7-wasserstein-outperforms-jaccard':" With the paper's own font it is 10 of 16 and 4 of 8.",
'fig7a-gromov-later':" With the paper's own font it is the same (155 ms, 0.151 against 0.097, 68 bins)."}
for c,s in same.items(): n(c,s,'')
R=" The authors' own neural RDMs match averaged samples in all 15 participants."
for c in ('fig4-jaccard-correlation','fig4-partial-wasserstein','fig4-partial-jaccard','fig4-h2-wasserstein-above-jaccard','supp-f-prior-sensitivity','supp-d-controls-do-not-explain'): n(c,R,'')
n('fig4-noise-ceiling',"The authors' stored noise ceiling and neural RDMs confirm it."+R,"A comparison with the authors' own neural RDMs and stored noise ceiling was made in the third author run only. No executed notebook shows it, and it is not relied on here.")
for c in ('fig8-anns-similar-to-wasserstein','fig8-architectures-compared','fig8-deep-not-final-layers'):
    n(c,"It answered in the third author run, and the claim is now tested in arial_light_and_networks.ipynb; see the proposed change.","It answered in the third author run and refused again when the entry was executed for round 3, so arial_light_and_networks.ipynb, written to test the claim, shows no result and the claim stays blocked. A change to reproduced is proposed, and the round-3 verifier did not agree with it.")
# proposals
C={'arial-light-planned','arial-light-controls','arial-light-geometry','arial-light-networks'}
V={
'fig4-jaccard-correlation':("not_reproduced","A11 did not run. The 0.040 against 0.048 is only in A12. The executed main analysis has Jaccard 0.0402 above Wasserstein 0.0363 (R29). The four other stand-in fonts would give partial (R29), so the proposal is plausible."),
'fig4-partial-wasserstein':("partially_reproduced","A11 did not run. The 0.030 (0.010 to 0.049) is only in A12. The executed main analysis gives 0.0146 with an HDI that includes zero (R29). All four other fonts meet the full criterion (R29), so this is plausible too."),
'fig4-h2-wasserstein-above-jaccard':("not_reproduced","A11 did not run. The Bayes factors of 2.8 are only in A12. The executed main analysis gives 0.55 for both (R29). The other fonts give 1.8 to 10.6, which would be partial."),
'supp-f-prior-sensitivity':("not_reproduced","A11 did not run. \"All 50 values\" is only in A12. The executed sweep holds for 0 of 50 (R47). No sweep with another font was executed with concatenated samples."),
'supp-d-no-phonological-effect':("reproduced","A17 did not run. The HDI of 0.002 to 0.041 is only in A18. In the executed main analysis all four HDIs include zero (R74). The lower bound is close to zero, so this needs the printed output."),
'supp-d-all-channels-similar':("partially_reproduced","A17 did not run. The negative Jaccard partial is only in A18, and is 0.0002 or less in size. The executed value is +0.0015, so part (b) fails (R77). The four other fonts give the pattern (R77). Even if confirmed, this would meet the criterion by almost nothing. A18 says half the draws are above zero. The outcome should say so."),
'fig7-invariance-no-gain-poi':("not_reproduced","A20 did not run. \"No variant above\" is only in A21. In the executed run Jaccard RS lies wholly above \"-\" by about 0.006 with all five seeds (G7). Roboto Light also fails, so other fonts do not support the change."),
'fig8-anns-similar-to-wasserstein':("blocked","A23 did not run, so the six networks' RDMs were not read in this execution. With the two public networks, the best ResNet-50 layer overlaps Wasserstein in neither window (G25). Blocked (other)."),
'fig8-architectures-compared':("blocked","A23 did not run. The training-set ranges (0.008 and 0.009 against 0.032 and 0.065) are only in A24. The public networks cannot test that part. Blocked (other)."),
'fig8-deep-not-final-layers':("blocked","A23 did not run. \"8 of 12\" is only in A24. In the main analysis of the public networks, one of four cases qualifies (G25). By A24's own text it would hold only under reading (a). At 150 to 225 ms it holds in 2 of 6 cases. Blocked (other)."),
}
VIEW={
'fig4-jaccard-correlation':"The executed main analysis has Jaccard distance (0.0402) above Wasserstein distance (0.0363). The verifier calls the change plausible, as the four other stand-in fonts would give partially reproduced.",
'fig4-partial-wasserstein':"The executed main analysis gives 0.0146 with an HDI that includes zero. The verifier calls the change plausible, as all four other fonts meet the full criterion.",
'fig4-h2-wasserstein-above-jaccard':"The executed main analysis gives 0.55 for both Bayes factors. The other fonts give 1.8 to 10.6, which would be partially reproduced.",
'supp-f-prior-sensitivity':"The executed sweep holds for 0 of 50 values, and no sweep with another font was executed with concatenated samples.",
'supp-d-no-phonological-effect':"In the executed main analysis all four HDIs include zero. The lower bound proposed here is close to zero, so the change needs the printed output.",
'supp-d-all-channels-similar':"The executed value is +0.0015, so part (b) fails, though the four other fonts give the pattern. Even if confirmed, the change would meet the criterion by almost nothing, and the outcome should say so.",
'fig7-invariance-no-gain-poi':"In the executed run the Jaccard variant RS lies wholly above the default one by about 0.006 with all five seeds. Roboto Light also fails, so other fonts do not support the change.",
'fig8-anns-similar-to-wasserstein':"The RDMs of the six networks were not read in the executed notebook. With the two public networks, the best ResNet-50 layer overlaps Wasserstein distance in neither window.",
'fig8-architectures-compared':"The ranges over the training sets are not in any output, and the two public networks cannot test that part.",
'fig8-deep-not-final-layers':"In the main analysis of the two public networks one of four cases qualifies. The change would hold only under reading (a), and at 150 to 225 ms in 2 of 6 cases.",
}
KEEP={'blocked':'blocked (other)','not_reproduced':'not reproduced','partially_reproduced':'partially reproduced','reproduced':'reproduced'}
EXTRA={
'fig4-jaccard-correlation':"The notes no longer cite the authors' neural RDMs.",
'fig4-partial-wasserstein':"The notes no longer cite the authors' neural RDMs.",
'fig4-h2-wasserstein-above-jaccard':"The notes no longer cite the authors' neural RDMs.",
'supp-f-prior-sensitivity':"The notes no longer cite the authors' neural RDMs, and the notebook no longer says that the stand-in font caused this failure.",
'supp-d-no-phonological-effect':"",
'supp-d-all-channels-similar':"The proposal keeps the statement that its margin is 0.0002 or less with half of the draws above zero.",
'fig7-invariance-no-gain-poi':"The notebook's conclusion now says that Roboto Light fails as well.",
'fig8-anns-similar-to-wasserstein':"The notes now say that the server refused again and that the claim stays blocked.",
'fig8-architectures-compared':"The notes now say that the server refused again and that the claim stays blocked.",
'fig8-deep-not-final-layers':"The notes now say that the server refused again and that the claim stays blocked. The proposal keeps the statement that it rests on reading (a) and on 2 of 6 cases in the later window.",
}
res=[]
assert set(V)=={o['claim'] for o in d['outcomes'] if o.get('proposed')}
for o in d['outcomes']:
    c=o['claim']
    if c not in V: continue
    out,why=V[c]; assert out==o['outcome'],c
    p=o['proposed']; m=re.search(r"Shown in arial_light_and_networks\.ipynb, cell (arial-light-\w+)\.$",p['reason']); assert m and m[1] in C,c
    p['reason']=p['reason'][:m.start()]+f"These values were printed in the third author run, the only one in which the authors' server answered; the cell is {m[1]} in arial_light_and_networks.ipynb. The round-3 verifier did not agree. That cell did not run in the re-executed notebook, as the server refused again, so none of these values can be traced to the data. This is a lack of evidence, not evidence that the proposed outcome is wrong. "+VIEW[c]+f" The verifier would keep {KEEP[out]} until a re-executed notebook shows the output."
    res.append(dict(claim=c,agrees=False,outcome=out,reason=why,response=re.sub(' +',' ',f"Outcome kept as {KEEP[out]}. The proposal stays, with the verifier's view added to its reason. The authors' server refused this run too (HTTP 403), so the missing output could not be added. The notebooks' text and the README now say that the change was reviewed and not agreed. "+EXTRA[c]).strip()))
# inputs, findings
i=d['inputs'][-1]; assert "for the proposed changes" in i['what']
i['what']=i['what'].rstrip('.')+". Read in the third author run only; the server refused in every other run, so no outcome uses them."
F=d['findings']
def f(k,a,b):
    assert F[k-1]['statement'].count(a)==1,(k,a); F[k-1]['statement']=re.sub(' +',' ',F[k-1]['statement'].replace(a,b)).strip()
f(1,"refused every request in the first two author runs of this attempt and answered in the third.","refused every request in the first two author runs of this attempt, answered in the third and refused again after it.")
f(5," With the paper's own font the same holds (Jaccard 0.014 and partial -0.011 with averaging). The authors' own neural RDMs, stored in their repository, are closer to averaged samples than to concatenated ones in all 15 participants, so the printed numbers come from averaged vectors."," This points to averaged vectors as the source of the printed numbers.")
F[4].update(notebook='reproduce_taylor_2025.ipynb',output='claim:fig4-noise-ceiling')
f(6," The authors' table of excluded epochs has 43 for sub-01 and none for sub-07, who pressed the key in six letter trials.","")
F[5].update(notebook='reproduce_taylor_2025.ipynb',output='claim:preprocessing-epochs-kept')
f(7,"refused every request in the first two author runs of this attempt (HTTP 403) and answered in the third.","refused every request in the first two author runs of this attempt (HTTP 403), answered in the third and refused again after it.")
assert F[8]['statement'].startswith('Four letters'); 
for k in (8,9): F[k].pop('notebook'); F[k].pop('output')
F[8]['statement']=("Four letters may be mislabelled in the authors' neural RDMs. The code, as the claims file reads it, sorts the sharp s before the three umlauts and labels it after them. "
 "That would concern 110 of the 435 pairs in every comparison with a model RDM, and not the noise ceiling. It is not confirmed on the authors' stored RDMs. In the third author run these matched the dataset best with the four wrong labels, "
 "but the executed notebook shows no output for this (arial_light_and_networks.ipynb, cell authors-neural-rdms, which needs the authors' server). Question for the authors. Can the labels be confirmed and, if they are wrong, the numbers be given with the right ones?")
F[9]['statement']=("Not confirmed. The authors' stored Jaccard distances with translation (stim_sim/jacc_geom), one of the variants behind Figure 7, may compare letters in two different fonts, Arial Light for the first letter of a pair and Arial regular for the second, where the Methods describe one font. "
 "This was seen in the third author run only. The executed notebook shows no output for it (arial_light_and_networks.ipynb, cell geometry-fonts, which needs the authors' server). Question for the authors. Were the variants of Figure 7 calculated from Arial Light for both letters?")
assert len(d['verifications'])==2
d['verifications'].append(dict(date='2026-12-30',kind='agent',by=d['verifications'][1]['by'],
 reviewed=("Round 3. Only the ten changes of outcome proposed after round 2, with the re-executed notebooks, the claims file and the attempt record. The verifier agreed with none, for one reason. The authors' server refused every request of the re-execution (HTTP 403), so the analysis behind the changes did not run. "
 "It found no error in the unexecuted code or its criteria that would change an outcome. In its reasons, A is arial_light_and_networks.ipynb, R is reproduce_taylor_2025.ipynb and G is geometric_variants.ipynb, with cells counted from 0. Its report is transcripts/taylor-2025/verifier-3-report.md. "
 "It also noted that many responses of round 2 say the test with the paper's own font gives the same outcome, and that no executed output shows this. Those responses describe the third author run and are left as written; the outcome notes and findings no longer rely on that run, and the two findings that rest on it say that they are not confirmed."),
 results=res))
after=[(o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),o.get('measured'),(o.get('proposed') or {}).get('outcome')) for o in d['outcomes']]
assert before==after
open(P,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=100))
# README
p='entries/taylor-2025/README.md'; s=open(p).read()
def r(a,b,k=1):
    global s; assert s.count(a)==k,(s.count(a),a); s=s.replace(a,b)
r("""which refused access in the first two author runs. It answered in the third, after the second round of verification. The
fourth notebook repeats the tests with Arial Light and tests Figure 8 on the authors' network RDMs. Ten outcomes change;
they stay as verified until a further round has reviewed the change, and the last column gives what is proposed.
""","""which refused access in the first two author runs, answered in the third, and refused again when the entry was executed for
the third round of verification. The fourth notebook is written to repeat the tests with Arial Light and to test Figure 8
on the authors' network RDMs, but its executed copy shows no result.

**Ten changes of outcome are proposed and not agreed.** They come from the third author run, the one time the server
answered. The third round of verification agreed with none of them, because no executed output shows them. It called this a
lack of evidence, not evidence that they are wrong. The outcomes stay as verified, and the last column gives the proposals.
""")
r("| Claim | Outcome | Proposed |","| Claim | Outcome | Proposed, not agreed |")
r("(the server refused access until the third author run)","(the authors' server refused access)",3)
r("""The authors' own
neural RDMs match averaged samples (with four letters mislabelled) in all 15 participants, so the printed numbers come from
these. The second is the font: several outcomes change when the letters are drawn in Arial Light. In the repository, the
Jaccard distances with translation behind Figure 7 compare letters in Arial Light with letters in Arial regular.
""","""The noise
ceiling, which uses no font, is close to the paper's with averaged samples only, which points to them as the source of the
printed numbers. The second is the font: several outcomes differ between the stand-in font and the four other fonts shown.
Two suspected problems in the authors' files, four mislabelled letters and a distance table that mixes two fonts, are in
the attempt record as not confirmed.
""")
r("""the tests with the paper's own font, Figure 8 on all six networks, and the authors'
  neural RDMs against those made here (about 40 minutes). It needs the authors' server, and says so if that refuses.""","""written for the tests with the paper's own font, Figure 8 on all six networks, and the
  authors' neural RDMs against those made here (about 40 minutes). It needs the authors' server. When that refuses, as in
  the executed copy, it computes nothing, and the numbers in its text are those of the third author run.""")
open(p,'w').write(s)
EOF
cp attempts/taylor-2025-01.yaml $TMPDIR/att.bak; python3 $TMPDIR/rec.py && python tools/entry.py check entries/taylor-2025; sed -n 1,20p entries/taylor-2025/README.md; grep -n "own font\|own neural\|third author run" attempts/taylor-2025-01.yaml | grep -vn "^1[0-9][0-9][0-9]" | cut -c1-170 | head -60; grep -n "rather\|—" attempts/taylor-2025-01.yaml entries/taylor-2025/README.md; date -u
```

```
deviations changed 28
0 error(s)
# Taylor, Sinn, Iaia & Fiebach (2025) from OpenNeuro ds005594

Tests the findings of [Taylor et al. (2025)](https://doi.org/10.1162/nol.a.19) on
[OPENNEURO:ds005594](https://openneuro.org/datasets/ds005594/versions/1.0.3), EEG of 15 people reading single letters.

**The outcomes below that use letter shapes rest on a stand-in font.** The paper's Arial Light is in the authors' GIN repository,
which refused access in the first two author runs, answered in the third, and refused again when the entry was executed for
the third round of verification. The fourth notebook is written to repeat the tests with Arial Light and to test Figure 8
on the authors' network RDMs, but its executed copy shows no result.

**Ten changes of outcome are proposed and not agreed.** They come from the third author run, the one time the server
answered. The third round of verification agreed with none of them, because no executed output shows them. It called this a
lack of evidence, not evidence that they are wrong. The outcomes stay as verified, and the last column gives the proposals.

| Claim | Outcome | Proposed, not agreed |
|---|---|---|
| preprocessing-epochs-kept | Not reproduced | |
| preprocessing-channels-interpolated | Reproduced | |
[... 36 more lines not kept]
```

**Agent**

Record checks pass. One wording fix: the round-1 verifier's machine did reach the server, so "the one time it answered" must say author runs. After that comes the full run.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
def r(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
r('entries/taylor-2025/README.md',"They come from the third author run, the one time the server\nanswered.","They come from the third author run, the one author run in\nwhich the server answered.")
import yaml
P='attempts/taylor-2025-01.yaml'; d=yaml.safe_load(open(P))
w=d['inputs'][-1]['what']; assert "refused in every other run" in w
d['inputs'][-1]['what']=w.replace("refused in every other run","refused in every other author run")
open(P,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=100))
E
mkdir -p $TMPDIR/old && cp executed/taylor-2025/*.ipynb $TMPDIR/old/; date -u; python tools/entry.py all entries/taylor-2025 2>&1 | tail -30; date -u
```

```
Wed Dec 30 11:40:16 UTC 2026
Installed kernelspec registry-taylor-2025 in executed/taylor-2025/.venv/share/jupyter/kernels/registry-taylor-2025
0 error(s)
pass  reproduce_taylor_2025.ipynb  (1403 s)
pass  ica_and_distance_checks.ipynb  (1120 s)
pass  geometric_variants.ipynb  (1668 s)
pass  arial_light_and_networks.ipynb  (96 s)
Wed Dec 30 12:52:22 UTC 2026
```

**Agent**

All four notebooks ran. Comparing the new outputs with the ones the verifier saw, and with the numbers in the text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os,difflib
T=os.environ['TMPDIR']
def outs(p):
    r=[]
    for i,c in enumerate(json.load(open(p))['cells']):
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain') or ''
            r+= [f'{i}: {l}' for l in ''.join(t).splitlines()]
    return r
for f in ['reproduce_taylor_2025','ica_and_distance_checks','geometric_variants','arial_light_and_networks']:
    a,b=outs(f'{T}/old/{f}.ipynb'),outs(f'executed/taylor-2025/{f}.ipynb')
    d=[l[:420] for l in difflib.unified_diff(a,b,lineterm='',n=0) if l[:2] not in('--','++','@@')]
    print('=====',f,len(a),len(b),'changed',len(d)); print('\n'.join(d[:70]))
print('\n'.join(outs('executed/taylor-2025/arial_light_and_networks.ipynb')))
E
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b46d900a-c890-4bb7-aef2-df2b12f94203/tool-results/b0w1hqcjr.txt

Preview (first 2KB):
===== reproduce_taylor_2025 834 836 changed 188
-10: [0;93m2026-12-30 09:20:34.190946469 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
-10: [0;93m2026-12-30 09:20:40.123251590 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
-10: [0;93m2026-12-30 09:20:43.323762553 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
-10: [0;93m2026-12-30 09:21:38.650620895 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-520c7ef76171" because filename "5620e0c7-8062-4dce-aeb7-520c7ef76171" did not match expected pattern of [0-9a-f]+:[0-9a-f]+:[0-9a-f]+[.][0-9a-f]+[m
-10: [0;93m2026-12-30 09:26:18.038605353 [W:onnxruntime:Default, device_discovery.cc:95 GetPciBusId] Skipping pci_bus_id for PCI path at "/sys/devices/LNXSYSTM:00/LNXSYBUS:00/ACPI0004:00/MSFT1000:00/5620e0c7-8062-4dce-aeb7-52
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/taylor-2025; git status --short | grep -v '^??'; python3 - <<'E'
import yaml,subprocess
a=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/taylor-2025-01.yaml'])); b=yaml.safe_load(open('attempts/taylor-2025-01.yaml'))
k=lambda d:[(o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),o.get('measured'),(o.get('proposed')or{}).get('outcome')) for o in d['outcomes']]
print('outcomes same',k(a)==k(b),'rounds 1-2 same',a['verifications']==b['verifications'][:2],len(b['verifications'][2]['results']))
E
```

```
0 error(s)
 M attempts/taylor-2025-01.yaml
 M entries/taylor-2025/README.md
 M entries/taylor-2025/arial_light_and_networks.ipynb
 M entries/taylor-2025/authors_repo.py
 M entries/taylor-2025/controls.py
 M entries/taylor-2025/entry.yaml
 M entries/taylor-2025/geometric_variants.ipynb
 M entries/taylor-2025/letter_models.py
 M entries/taylor-2025/networks.py
 M entries/taylor-2025/reproduce_taylor_2025.ipynb
 M tools/runner/chain.sh
outcomes same True rounds 1-2 same True 10
```

**Agent**

Outcomes and earlier rounds are unchanged. Now the result cells themselves against the text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
def cells(p): return json.load(open(p))['cells']
def out(c): return [l for o in c.get('outputs',[]) for l in ''.join(o.get('text') or []).splitlines() if 'onnxruntime' not in l and 'min]' not in l]
for f in ['reproduce_taylor_2025','ica_and_distance_checks','geometric_variants','arial_light_and_networks']:
    A,B=cells(f'{T}/old/{f}.ipynb'),cells(f'executed/taylor-2025/{f}.ipynb'); print('=====',f)
    for i,(a,b) in enumerate(zip(A,B)):
        x,y=out(a),out(b)
        if x!=y:
            print('--',i,b['metadata'].get('tags'),len(x),len(y),sum(p!=q for p,q in zip(x,y)))
            for p,q in [(p,q) for p,q in zip(x,y) if p!=q][:5]: print('   old',p[:330]); print('   new',q[:330])
print('\n'.join(l for c in B for l in out(c)))
E
```

```
===== reproduce_taylor_2025
-- 26 ['claim:fig2d-model-rdm-correlation'] 13 15 7
   old 
   new executed/taylor-2025/.venv/lib/python3.13/site-packages/ot/datasets.py:204: SyntaxWarning: invalid escape sequence '\d'
   old rank correlation of each font's RDMs with those of the main font (Jaccard, Wasserstein):
   new   positive floating numbers corresponding to the isotropic variances in the principal subspace, for the source and target distributions, respectively. The same as \delta in :ref:`[1] <references-make_gauss-hd>`, Proposition 2.2
   old   Arimo lightened (main) 1.000 1.000
   new 
   old   Arimo eroded           0.987 0.938
   new rank correlation of each font's RDMs with those of the main font (Jaccard, Wasserstein):
   old   Arimo regular          0.979 0.894
   new   Arimo lightened (main) 1.000 1.000
-- 29 ['claim:fig4-h1-wasserstein-positive'] 47 47 15
   old    W          r = +0.0363 [+0.017, +0.056]   partial = +0.0146 [-0.005, +0.034]
   new    W          r = +0.0363 [+0.017, +0.056]   partial = +0.0146 [-0.006, +0.034]
   old    J          r = +0.0402 [+0.020, +0.060]   partial = +0.0228 [+0.003, +0.043]
   new    J          r = +0.0402 [+0.020, +0.060]   partial = +0.0229 [+0.003, +0.043]
   old    BF H1 508, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
   new    BF H1 504, H2a 0.55, H2b 0.55; acceptance of the sampler 0.86
   old seeds: [(0, np.float64(0.0363), np.float64(0.0402), 507.8, 0.6, 0.6), (1000, np.float64(0.0363), np.float64(0.0403), 596.5, 0.6, 0.6), (2000, np.float64(0.0362), np.float64(0.0402), 644.7, 0.6, 0.6), (3000, np.float64(0.0362), np.float64(0.0402), 528.4, 0.6, 0.6), (4000, np.float64(0.0363), np.float64(0.0403), 548.6, 0.6, 0.6)]
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def entry_hash" -A32 tools/entry.py; python3 - <<'E'
import json,re
for f in ['reproduce_taylor_2025','geometric_variants']:
    C=json.load(open(f'executed/taylor-2025/{f}.ipynb'))['cells']
    for i,c in enumerate(C):
        s=''.join(c['source'])
        for m in re.finditer(r"[^.]*\b(508|0\.54)\b[^.]*",s):
            if c['cell_type']=='markdown': print('TEXT',f[:5],i,m.group(0)[:250])
        t=c['metadata'].get('tags') or []
        if f[0]=='r' and i in (41,50,53,56) or f[0]=='g' and i in (7,22):
            L=[l for o in c.get('outputs',[]) for l in ''.join(o.get('text') or []).splitlines()]
            print('--',i,t); print('\n'.join(l[:330] for l in L if re.match(r'\s*(main|seed|stand|\(|1 ms|V1|V2|O1|Ari|Rob|Open)',l))[:3800])
E
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -o "[^.]\{0,120\}57[^0-9][^.]\{0,60\}" entries/taylor-2025/geometric_variants.ipynb | head -5
python3 - <<'E'
import yaml
P='attempts/taylor-2025-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def n(c,a,b):
    x=O[c]; assert x['notes'].count(a)==1,(c,a); x['notes']=x['notes'].replace(a,b)
n('fig4-h1-wasserstein-positive',"Bayes factor is 508,","Bayes factor is 508 (504 in the run of round 3, with the code unchanged),")
n('fig7a-gromov-later',"above the best variant in 57 bins)","above the best variant in 57 bins, 56 in the run of round 3)")
open(P,'w').write(yaml.dump(d,sort_keys=False,allow_unicode=True,width=100))
E
time python tools/entry.py all entries/taylor-2025 | tail -8; git diff attempts/taylor-2025-01.yaml | grep '^+' | sed -n '/date:/,$p' | head -75; sed -n 48,85p entries/taylor-2025/README.md; date -u
```

```
0 error(s)
pass  reproduce_taylor_2025.ipynb  (1403 s, reused)
pass  ica_and_distance_checks.ipynb  (1120 s, reused)
pass  geometric_variants.ipynb  (1668 s, reused)
pass  arial_light_and_networks.ipynb  (96 s, reused)
reused the executed copies of 2026-12-30 12:52 UTC: nothing the run reads has changed since (hash 1ea6ee289aee). Nothing was executed and no environment was built; --fresh runs it again.

real	0m8.860s
user	0m8.550s
sys	0m0.300s
+- date: '2026-12-30'
+  kind: agent
+  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
+  reviewed: Round 3. Only the ten changes of outcome proposed after round 2, with the re-executed notebooks,
+    the claims file and the attempt record. The verifier agreed with none, for one reason. The authors'
+    server refused every request of the re-execution (HTTP 403), so the analysis behind the changes did
+    not run. It found no error in the unexecuted code or its criteria that would change an outcome. In
+    its reasons, A is arial_light_and_networks.ipynb, R is reproduce_taylor_2025.ipynb and G is geometric_variants.ipynb,
+    with cells counted from 0. Its report is transcripts/taylor-2025/verifier-3-report.md. It also noted
+    that many responses of round 2 say the test with the paper's own font gives the same outcome, and
[... 92 more lines not kept]
```

**Agent**

**No outcomes changed in round 3 for `taylor-2025-01`.** The verifier agreed with none of the ten proposed changes, so every outcome stays as verified and all ten proposals stand.

The reason is the same for all ten: the authors' server refused the re-execution (HTTP 403), so no executed output shows the analysis behind the changes. The verifier called this a lack of evidence, not evidence that the proposals are wrong. The server refused my run too, so I could not add the missing output.

| Claim | Outcome (kept) | Proposal that stands |
|---|---|---|
| fig4-jaccard-correlation | not reproduced | partially reproduced |
| fig4-partial-wasserstein | partially reproduced | reproduced |
| fig4-h2-wasserstein-above-jaccard | not reproduced | partially reproduced |
| supp-f-prior-sensitivity | not reproduced | reproduced |
| supp-d-no-phonological-effect | reproduced | not reproduced |
| supp-d-all-channels-similar | partially reproduced | reproduced |
| fig7-invariance-no-gain-poi | not reproduced | reproduced |
| fig8-anns-similar-to-wasserstein | blocked (other) | reproduced |
| fig8-architectures-compared | blocked (other) | reproduced |
| fig8-deep-not-final-layers | blocked (other) | reproduced |

**What I changed**
- **Record:** round 3 is under `verifications` with ten results, and each proposal's reason now carries the verifier's view.
- **Unsupported statements:** the outcome notes no longer cite results from the paper's own font or the authors' neural RDMs.
- **Findings:** the mislabelled letters and the two-font distance table are now marked as not confirmed. The averaging and excluded-epochs findings now point to cells that did run.
- **Notebooks and README:** both say the ten changes were reviewed and not agreed. In the fourth notebook, the numbers in the text are labelled as seen in the third author run only.

**Run:** all four notebooks passed with `entry.py all`, and the entry's checks give 0 errors. The fourth notebook computed nothing, because the server refused.

**Still open**
- Two figures in the notebook text differ slightly from this run: a Bayes factor of 508 (now 504) and a Roboto Light count of 57 bins (now 56). No outcome is affected, and the record gives both values.
- The round 2 responses that say the paper's own font "gives the same outcome" are left as written. The round 3 entry says that no executed output shows this.
- Settling the proposals needs a run in which the server answers, or a public copy of the authors' files at the cited commit.

## End of run

22 turns, 76 minutes, $3.52 at API prices, result: success.
