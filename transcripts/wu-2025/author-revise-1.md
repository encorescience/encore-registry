# wu-2025 · author-revise-1 · run 52218868598

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/wu-2025 | head -80; ls transcripts/wu-2025 questions paper | head -60; cat transcripts/wu-2025/verifier-1-report.md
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
Mon Dec 28 04:00:32 UTC 2026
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
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | head; cat attempts/wu-2025-01.yaml; ls executed/wu-2025 executed/wu-2025/*; ls questions/wu-2025.yaml && cat questions/wu-2025.yaml; cat entries/wu-2025/entry.yaml; wc entries/wu-2025/*
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/b291cd2vt.txt

Preview (first 2KB):
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
schema_version: 3
id: wu-2025-01
datasets:
- archive: dandi
  id: "001063"
  version: 0.250125.0601
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/wu-2025.yaml
```

```
<persisted-output>
Output too large (57.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/bd78rrnnz.txt

Preview (first 2KB):
# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
# detection", PNAS, doi:10.1073/pnas.2410768122.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
# has to be given to the quote checker with the main text.
#
# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wu-2025/trsym.py entries/wu-2025/README.md; ls transcripts/wu-2025; ls attempts | tail -5; nproc; free -g
```

```
"""Loading and measures for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual
motion detection", doi:10.1073/pnas.2410768122.

Sources
- DANDI:001063, version 0.250125.0601, the version the paper cites (SI Methods, "Data and code
  availability"). Turning velocity of flies shown the 24 edge-tile stimuli. Streamed, never saved.
- github.com/ClarkLabCode/TimeReversalSymmetry at COMMIT, the paper's repository (same passage). It gives the
  names S1 to S24, the edge-tile encodings, the recordings behind Figure 1 and Figure S2, and the
  responses of the authors' trained networks. Read over HTTPS into memory.

Letters (R), (M), (T4), (T5), (L), (N) are the shared methods in the header of claims/wu-2025.yaml.

Where each parameter comes from
- Response window, 0.05 s after onset to 0.05 s after offset: criterion (R); SaveTurningData.m, startTime and
  endTime. On the code's time axis (PlotTimeTraces_Nathan.m, timeX) this is samples onset+2 to onset+181 of a
  3 s stimulus at 60 Hz.
- Trials dropped near the ends of a recording: GetProcessedTrials.m and FilterStartTimes.m. A trial is
  kept when onset - 60 samples is inside the recording and onset + (longest stimulus + 2.5 s) - 30 samples
  is too (LEAD_FIGURE1: XTFlipFigure.m and XTFlipFigureSelfSymmetry.m, ttSnipShift -1000 ms). SaveTurningData.m,
  which made the values of Figures 4 iii, 5, S3 and S4, shifts by -1020 ms, 61 samples (LEAD_TILES). The first
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls executed/wu-2025/*.ipynb | head -1); python3 - "$f" <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells'][:58]):
    print(f"##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or ''
        print('--- out:',''.join(t)[:3500])
E
```

```
<persisted-output>
Output too large (58.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/b3ym2zm3e.txt

Preview (first 2KB):
##### [0] markdown  id=cell-000
# Reproducing Wu et al. (2025), "Broken time-reversal symmetry in visual motion detection"

**Paper.** Wu N, Zhou B, Agrochao M, Clark DA (2025). Broken time-reversal symmetry in visual motion detection. *PNAS*. [doi:10.1073/pnas.2410768122](https://doi.org/10.1073/pnas.2410768122). The claims file was written from the version of record (PubMed Central PMC11912477) and the SI Appendix.

**Dataset.** [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601. It is pinned because the paper cites it (SI Methods, "Data and code availability"). It is also the only published version.

**What it holds.** Turning velocity of tethered flies shown the 24 edge-tile stimuli of Figures 4, 5, S3 and S4. The recordings of Figures 1 and S2 are not in it. They are in the paper's code repository, [ClarkLabCode/TimeReversalSymmetry](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6, and are read from there.

**Networks (Figures 6 and 7).** No network was trained here. The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026: their library closes access from outside from 23 December 2026 to 4 January 2027. The claims are tested on the responses of the authors' own trained networks, which the repository stores for each network. So these claims check what the paper concludes from its networks, not the training.

**Letters** (R), (M), (T4), (T5), (L) and (N) are the shared methods in the header of `claims/wu-2025.yaml`. Loading and measures are in `trsym.py`, which says where each parameter comes from. S_t, S_c and S_ct are stimulus S reversed in time, in contrast, and in both.

| Claims | Data | Status |
|---|---|---|
| stimulus-label-lin
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls executed/wu-2025/*.ipynb | head -1); python3 - "$f" <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if i<58: continue
    print(f"##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or ''
        print('--- out:',''.join(t)[:3500])
E
```

```
<persisted-output>
Output too large (72.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/bczfhulj4.txt

Preview (first 2KB):
##### [58] code ['claim:fig4-s2-s20-contrast-and-contrast-time'] id=cell-058
for name, data in variants.items():
    print(name, {f"{l} {k}": f"mean {pick(data, l, k)['mean']:.2f}, p (i) {pick(data, l, k).p_i:.2g}, (ii) {pick(data, l, k).p_ii:.2g}"
                 for l in ("S2", "S20") for k in ("contrast", "contrast-time")})
print("\nVariant (T4), unpooled, six tests:")
for s in (2, 20):
    t4 = ts.figure4_tests(resp, s)
    print(f"S{s}"); print(t4[t4.metric != "time"].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
    by_fly(s, "contrast"); by_fly(s, "contrast-time")
--- out: main {'S2 contrast': 'mean 10.87, p (i) 0.00034, (ii) 0.0005', 'S2 contrast-time': 'mean 2.46, p (i) 0.26, (ii) 0.78', 'S20 contrast': 'mean -15.08, p (i) 0.00054, (ii) 0.0012', 'S20 contrast-time': 'mean -15.08, p (i) 0.00054, (ii) 0.0011'}
first trial {'S2 contrast': 'mean 10.65, p (i) 0.00028, (ii) 0.00042', 'S2 contrast-time': 'mean 2.68, p (i) 0.23, (ii) 0.68', 'S20 contrast': 'mean -15.08, p (i) 0.00054, (ii) 0.0012', 'S20 contrast-time': 'mean -15.08, p (i) 0.00054, (ii) 0.0011'}
onset to offset {'S2 contrast': 'mean 10.53, p (i) 0.00038, (ii) 0.00057', 'S2 contrast-time': 'mean 2.44, p (i) 0.26, (ii) 0.78', 'S20 contrast': 'mean -14.92, p (i) 0.00061, (ii) 0.0013', 'S20 contrast-time': 'mean -14.92, p (i) 0.00061, (ii) 0.0012'}
averaged {'S2 contrast': 'mean 10.87, p (i) 0.0086, (ii) 0.013', 'S2 contrast-time': 'mean 2.46, p (i) 0.34, (ii) 1', 'S20 contrast': 'mean -15.08, p (i) 0.016, (ii) 0.033', 'S20 contrast-time': 'mean -15.08, p (i) 0.016, (ii) 0.033'}
both runs {'S2 contrast': 'mean 10.87, p (i) 0.00034, (ii) 0.0005', 'S2 contrast-time': 'mean 2.46, p (i) 0.26, (ii) 0.78', 'S20 contrast': 'mean -15.08, p (i) 0.00054, (ii) 0.0012', '
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/b291cd2vt.txt",
 "allow_large": true
}
```

```
1	 M tools/build_site.py
2	 M tools/site_assets/app.css
3	 M tools/site_assets/list.js
4	?? .bash_profile
5	?? .bashrc
6	?? .gitconfig
7	?? .idea
8	?? .mcp.json
9	?? .profile
10	?? .ripgreprc
11	schema_version: 3
12	id: wu-2025-01
13	datasets:
14	- archive: dandi
15	  id: "001063"
16	  version: 0.250125.0601
17	  doi: 10.48324/dandi.001063/0.250125.0601
18	  relation: primary
19	paper: doi:10.1073/pnas.2410768122
20	date: 2026-12-28
[... 612 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/bd78rrnnz.txt",
 "allow_large": true
}
```

```
1	# Claims for Wu, Zhou, Agrochao & Clark (2025), "Broken time-reversal symmetry in visual motion
2	# detection", PNAS, doi:10.1073/pnas.2410768122.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (PubMed Central PMC11912477, JATS XML flattened), with its Summary
7	# Methods, and the SI Appendix PDF (26 pages: Figures S1 to S6, Methods, Appendices 1 and 2). Two quotes
8	# are from the SI Appendix (figs2cd-opposite-directions, appendix2-space-time-symmetric-null), whose text
9	# has to be given to the quote checker with the main text.
10	#
11	# Code read: github.com/ClarkLabCode/TimeReversalSymmetry, commit
12	# 7ebd6d636450402f3fb243738fcbc12748122eb1 (2025-02-25), named in the SI Methods. It holds the MATLAB code
13	# of Figures 1 and 4, the notebooks of Figures 1 to 7, the edge-tile definitions (tiled_edge_stimuli.csv)
14	# and the network code. It also holds a copy of the behavioural data. No data file and no notebook output
15	# was opened, but a listing of the repository showed the names of the NWB files in that copy. The panels
16	# of Figures 1E to 1H, 4A and 4B, which the text supplied lacks, were read from the image files in its
17	# figures folder; they may differ in detail from the printed panels. On the archive, only the dataset's
18	# title and description were read.
19	#
20	# Dataset version the paper cites: DANDI:001063/0.250125.0601 (Data Availability; SI Methods, Data and code
[... 955 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/b3ym2zm3e.txt",
 "allow_large": true
}
```

```
1	##### [0] markdown  id=cell-000
2	# Reproducing Wu et al. (2025), "Broken time-reversal symmetry in visual motion detection"
3	
4	**Paper.** Wu N, Zhou B, Agrochao M, Clark DA (2025). Broken time-reversal symmetry in visual motion detection. *PNAS*. [doi:10.1073/pnas.2410768122](https://doi.org/10.1073/pnas.2410768122). The claims file was written from the version of record (PubMed Central PMC11912477) and the SI Appendix.
5	
6	**Dataset.** [DANDI:001063](https://dandiarchive.org/dandiset/001063/0.250125.0601), version 0.250125.0601. It is pinned because the paper cites it (SI Methods, "Data and code availability"). It is also the only published version.
7	
8	**What it holds.** Turning velocity of tethered flies shown the 24 edge-tile stimuli of Figures 4, 5, S3 and S4. The recordings of Figures 1 and S2 are not in it. They are in the paper's code repository, [ClarkLabCode/TimeReversalSymmetry](https://github.com/ClarkLabCode/TimeReversalSymmetry) at commit 7ebd6d6, and are read from there.
9	
10	**Networks (Figures 6 and 7).** No network was trained here. The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026: their library closes access from outside from 23 December 2026 to 4 January 2027. The claims are tested on the responses of the authors' own trained networks, which the repository stores for each network. So these claims check what the paper concludes from its networks, not the training.
11	
12	**Letters** (R), (M), (T4), (T5), (L) and (N) are the shared methods in the header of `claims/wu-2025.yaml`. Loading and measures are in `trsym.py`, which says where each parameter comes from. S_t, S_c and S_ct are stimulus S reversed in time, in contrast, and in both.
13	
14	| Claims | Data | Status |
15	|---|---|---|
16	| stimulus-label-link | dandiset, names from the repository | tested |
17	| fig1e, fig1f, fig1g, fig1h, figs2a, figs2b, figs2cd (2) | repository recordings | tested |
18	| fig3-symmetry-suite | repository, stimulus 
[... 821 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/184663bf-e6b9-482d-91e4-7665aeb867b1/tool-results/bczfhulj4.txt",
 "allow_large": true
}
```

```
1	##### [58] code ['claim:fig4-s2-s20-contrast-and-contrast-time'] id=cell-058
2	for name, data in variants.items():
3	    print(name, {f"{l} {k}": f"mean {pick(data, l, k)['mean']:.2f}, p (i) {pick(data, l, k).p_i:.2g}, (ii) {pick(data, l, k).p_ii:.2g}"
4	                 for l in ("S2", "S20") for k in ("contrast", "contrast-time")})
5	print("\nVariant (T4), unpooled, six tests:")
6	for s in (2, 20):
7	    t4 = ts.figure4_tests(resp, s)
8	    print(f"S{s}"); print(t4[t4.metric != "time"].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
9	    by_fly(s, "contrast"); by_fly(s, "contrast-time")
10	--- out: main {'S2 contrast': 'mean 10.87, p (i) 0.00034, (ii) 0.0005', 'S2 contrast-time': 'mean 2.46, p (i) 0.26, (ii) 0.78', 'S20 contrast': 'mean -15.08, p (i) 0.00054, (ii) 0.0012', 'S20 contrast-time': 'mean -15.08, p (i) 0.00054, (ii) 0.0011'}
11	first trial {'S2 contrast': 'mean 10.65, p (i) 0.00028, (ii) 0.00042', 'S2 contrast-time': 'mean 2.68, p (i) 0.23, (ii) 0.68', 'S20 contrast': 'mean -15.08, p (i) 0.00054, (ii) 0.0012', 'S20 contrast-time': 'mean -15.08, p (i) 0.00054, (ii) 0.0011'}
12	onset to offset {'S2 contrast': 'mean 10.53, p (i) 0.00038, (ii) 0.00057', 'S2 contrast-time': 'mean 2.44, p (i) 0.26, (ii) 0.78', 'S20 contrast': 'mean -14.92, p (i) 0.00061, (ii) 0.0013', 'S20 contrast-time': 'mean -14.92, p (i) 0.00061, (ii) 0.0012'}
13	averaged {'S2 contrast': 'mean 10.87, p (i) 0.0086, (ii) 0.013', 'S2 contrast-time': 'mean 2.46, p (i) 0.34, (ii) 1', 'S20 contrast': 'mean -15.08, p (i) 0.016, (ii) 0.033', 'S20 contrast-time': 'mean -15.08, p (i) 0.016, (ii) 0.033'}
14	both runs {'S2 contrast': 'mean 10.87, p (i) 0.00034, (ii) 0.0005', 'S2 contrast-time': 'mean 2.46, p (i) 0.26, (ii) 0.78', 'S20 contrast': 'mean -15.08, p (i) 0.00054, (ii) 0.0012', 'S20 contrast-time': 'mean -15.08, p (i) 0.00054, (ii) 0.0011'}
15	
16	Variant (T4), unpooled, six tests:
17	S2
18	       metric base  n  mean  sem       p  p_holm
19	     contrast    S 10  11.4 3.09 0.
[... 900 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; tail -60 transcripts/wu-2025/author-report.md; grep -n -i "2689637\|closed\|closes\|403" transcripts/wu-2025/author.md | cut -c1-300 | head -40; grep -n -i "oregon\|wild type\|wildtype\|strain" paper/*.txt | cut -c1-400 | head; ls executed | wc -l; python3 -c "import numpy,scipy,h5py" ; ls ~/.cache 2>/dev/null; which uv
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/r; cd $TMPDIR/r; C=7ebd6d636450402f3fb243738fcbc12748122eb1; curl -s "https://api.github.com/repos/ClarkLabCode/TimeReversalSymmetry/git/trees/$C?recursive=1" > tree.json; python3 -I - <<'E'
import json
t=json.load(open('tree.json'))['tree']
p=[(x['path'],x.get('size')) for x in t]
for a,s in p:
    if any(k in a.lower() for k in('y_test','y_pred','selfsymmetry','figure1.m','select_trained','xtflipfigure.m')) or a.startswith('raw_data/variables') and ('perform' not in a): print(a,s)
E
curl -s "https://raw.githubusercontent.com/ClarkLabCode/TimeReversalSymmetry/$C/$(python3 -I -c "
import json,urllib.parse
print(urllib.parse.quote([x['path'] for x in json.load(open('tree.json'))['tree'] if x['path'].endswith('XTFlipFigureSelfSymmetry.m')][0]))")" | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/r; C=7ebd6d636450402f3fb243738fcbc12748122eb1; R=https://raw.githubusercontent.com/ClarkLabCode/TimeReversalSymmetry/$C
for u in https://pub.uni-bielefeld.de/record/2689637 https://doi.org/10.4119/unibi/2689637; do curl -sL -m 40 -o r.html -w '%{http_code} %{url_effective} %{size_download}\n' $u; done
python3 -I -c "
import re,html;t=open('r.html').read();t=re.sub(r'<(style|script).*?</\1>','',t,flags=re.S);print(re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t)))[:2500])"
python3 -I - <<'E'
import json,collections
t=json.load(open('tree.json'))['tree']
P=[x['path'] for x in t]
print(collections.Counter(p.split('.')[-1] for p in P if '/' in p).most_common(25))
print([p for p in P if 'sawtooth' in p.lower() and 'raw_data' not in p][:60])
print([p for p in P if p.startswith('figures')][:80])
print([p for p in P if 'performance' in p.lower()][:5])
print([p for p in P if p.lower().endswith(('.pt','.pth','.h5','.ckpt','.pkl'))][:10])
E
curl -s $R/lib/python/analysis/select_trained_models.py | head -110
which pdftotext
```

```
Exit code 1
403 https://pub.uni-bielefeld.de/record/2689637 6244
403 https://pub.uni-bielefeld.de/record/2689637 6244
 UB Bielefeld: Weihnachtsschließung English version Weihnachtsschließung: Eingeschränkter Zugang zu digitalen Bibliotheksdiensten Im Rahmen der Weihnachtsschließung der Universität bleibt die Bibliothek vom 23. Dezember 2026, 15:00 Uhr, bis zum 4. Januar 2027, 8:00 Uhr, geschlossen. Während dieses Zeitraums kommt es zu Einschränkungen beim Zugriff auf die von der Bibliothek betriebenen digitalen Dienste. Hintergrund sind vorbeugende Sicherheitsmaßnahmen, die angesichts der erhöhten Gefahr möglicher Cyberangriffe während der Weihnachtsschließung geboten sind. Infolge der getroffenen Sicherheitsvorkehrungen sind während der Weihnachtsschließung unter anderem folgende digitale Dienste außerhalb des Campusnetzes ausschließlich über eine sichere VPN-Verbindung erreichbar: Katalog.plus! und Ausleihkonto Digitale Sammlungen Repositorium PUB und BieJournals Den VPN-Zugang können nur Hochschulangehörige nutzen. Hinweise zum Herunterladen und Installieren des VPN-Clients finden Sie auf der entsprechenden Informationsseite des Bielefelder IT-Servicezentrums (BITS): VPN-Software herunterladen Der Besuch unserer Website, die Nutzung von BASE oder unseres KI-Chatbots ist während der Weihnachtsschließung weiterhin ohne VPN möglich. Wir bitten um Entschuldigung für etwaige Unannehmlichkeiten und danken Ihnen für Ihr Verständnis für die getroffenen Sicherheitsvorkehrungen. Ab Montag, dem 4. Januar, stehen Bibliotheksangebote wieder in gewohnter Weise zur Verfügung. Christmas closure: Restricted access to digital library services As part of the university’s Christmas closure, the library will be closed from 15.00 on 23 December 2026 until 8.00 on 4 January 2027. During this period, there will be restrictions on access to the digital services operated by the library. This is due to precautionary security measures that are necessary in view of the increased risk of pote
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/r; C=7ebd6d636450402f3fb243738fcbc12748122eb1; R=https://raw.githubusercontent.com/ClarkLabCode/TimeReversalSymmetry/$C
curl -s $R/lib/python/data/sawtooth_gradient.py | head -80
curl -s $R/figure_scripts/figure1.m
F=$R/figures/fig1
curl -s -o sine.png "$F/all_glidersSine%20wave%20grating.png"
curl -s -o uneven.png "$F/UnevenSquareGratingScreen_60px_medium_1sUneven%20square%20wave%20grating.png"
curl -s -o saw.png "$F/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3Stationary%20sawtooth.png"
curl -s -o drift.png "$F/sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1Sawtooth%20grating.png"
file *.png
python3 -I - <<'E'
import json
P=[x['path'] for x in json.load(open('tree.json'))['tree']]
print([p for p in P if p.endswith('.m') and any(k in p.lower() for k in('saw','grating','stimulus','ramp'))][:40])
print(sorted({p.split('/')[1] for p in P if p.startswith('raw_data/')}))
E
cd - >/dev/null; uv venv -q --python 3.13 $TMPDIR/venv && uv pip install -q --python $TMPDIR/venv/bin/python --require-hashes -r entries/wu-2025/requirements.lock.txt 2>&1 | tail -3; ls $TMPDIR/venv/bin | head -3
```

```
import matplotlib.pyplot as plt
import numpy as np

def get_bitmap(direction = "r", xtess = 2, x = 720, t = 500, output_range = (-1, 1)) -> np.ndarray:
    bitmap = np.zeros((t, x))

    if x%(xtess) == 0:
        xstep = (int)(x/xtess)
        if direction == "r":
            for xiter in range(xtess):
            
                bitmap[:, xiter*xstep:(xiter+1)*xstep] = np.meshgrid(np.zeros(t),(np.linspace(0, 1, xstep)),  indexing = 'ij')[1]
        elif direction == "l":
            for xiter in range(xtess):
            
                bitmap[:, xiter*xstep:(xiter+1)*xstep] = np.meshgrid(np.zeros(t),(np.linspace(1, 0, xstep)),  indexing = 'ij')[1]
        else:
            print("Enter l or r for the direction.")
        
        center = (output_range[0] + output_range[1])/2
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/r; cat > ../m.py <<'E'
import sys,matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
f,a=plt.subplots(1,4,figsize=(20,8))
for x,n in zip(a,["sine","uneven","saw","drift"]): x.imshow(plt.imread(n+".png"));x.axis("off");x.set_title(n)
plt.tight_layout();plt.savefig("all4.png",dpi=80)
E
$TMPDIR/venv/bin/python ../m.py; pwd; ls executed; python3 -I - <<'E'
import json
P=[x['path'] for x in json.load(open('tree.json'))['tree']]
print([p for p in P if 'xtplot' in p.lower() and 'raw_data' in p][:20])
E
```

**Agent calls Bash**

```bash
sed -n 1,400p tools/entry.py | grep -n "def \|add_parser\|LANG\|never\|rather\|—" | head -80; python3 - <<'E'
import json
nb=json.load(open('entries/wu-2025/reproduce_wu_2025.ipynb'))
print(nb['metadata'],[c.get('id') for c in nb['cells']][:5],len(nb['cells']))
E
grep -rl "disagre" attempts/*.yaml | head -3; for f in $(grep -l "agrees: false" attempts/*.yaml | head -2); do grep -n -A40 "^verifications" $f | head -70; done; ls schemas; grep -n "verifications" -A90 schemas/attempt*.json | head -170
```

```
/tmp/claude-1001/r
wu-2025
['raw_data/xtplot', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/UnevenSquareGratingScreen_60px_medium_1s.txt', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/chosenparams.mat', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/filebackup.zip', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/fileinfo.txt', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/metadata.txt', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/respdata.mat', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/runDetails.mat', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/seedState.mat', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/stimdata.mat', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/textRespData.csv', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/textStimData.csv', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/xtPlot.xtp', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_09', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_09/14_45_42', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_09/14_45_42/UnevenSquareGratingScreen_60px_medium_1s.txt']
Shell cwd was reset to
```

```
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
341:        # "Notes from the paper's authors"), so that the authors' input is never used unseen.
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python'}} ['cell-000', 'cell-001', 'cell-002', 'cell-003', 'cell-004'] 139
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alonso-2020-01.yaml
[... 178 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/all4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > q.py <<'E'
import sys; sys.path.insert(0,'entries/wu-2025')
import trsym as ts, scipy.io, io, numpy as np
P=ts.repo_paths()
f="raw_data/"+ts.EXPERIMENTS["sawtooth"][0]+"/"
c=[p for p in P if p.startswith(f) and p.endswith("chosenparams.mat")][0]
pr=scipy.io.loadmat(io.BytesIO(ts.fetch(c)),squeeze_me=True)["params"]
for i in (3,4,5,6): print(i+1,{k:pr[k][i] for k in pr.dtype.names if np.size(pr[k][i])==1 and str(pr[k][i])!='0'})
print([p for p in P if p.startswith(c.rsplit("/",1)[0])])
print([p for p in P if 'xtp' in p.lower() and 'saw' in p.lower()][:10])
print({k:sorted({p.split('/')[1] for p in P if v[0] in p and p.startswith('raw_data')}) for k,v in ts.EXPERIMENTS.items()})
print(sorted({p.split('/')[2] for p in P if p.startswith('raw_data/Nathan_IsoD1/')}))
# extra checks
n=ts.network_outputs()
a=n["natural",2,1]; print(a[:3],np.unique(a[:,1],return_counts=True),np.median(a[:,2]))
v=ts.network_metric(n,"sawtooth","Gaussian",4,1); print(np.percentile(v,[5,25,50,75,95]),(v>0).mean(),np.sort(np.abs(v))[-10:])
E
venv/bin/python q.py
```

**Agent calls Bash**

```bash
which pdftotext mutool; $TMPDIR/venv/bin/python -c "import pypdf" ; uv pip install -q --python $TMPDIR/venv/bin/python pypdf ruamel.yaml pyyaml; $TMPDIR/venv/bin/python -I - <<'E'
import pypdf,re
t="\n".join(p.extract_text() for p in pypdf.PdfReader("paper/10.1073-pnas.2410768122.supp-pnas.2410768122.sapp.pdf").pages)
open("/tmp/claude-1001/si.txt","w").write(t)
for k in("Oregon","strain","Holm","comparisons","half","halves","split","initializ","reversed in space"):
    for m in re.finditer(k,t): print(k,"|",t[max(0,m.start()-150):m.end()+200].replace("\n"," "));print()
E
```

```
4 {'stimtype': 10056, 'epochName': 'rampUp', 'ordertype': 4, 'repeats': 5, 'duration': 120, 'lambda': 45, 'numDeg': 1, 'framesPerUp': 3, 'contrast': 1, 'mlum': 0.5, 'polarity': 1, 'jitterStepDeg': 5}
5 {'stimtype': 10056, 'epochName': 'rampDown', 'ordertype': 4, 'repeats': 5, 'duration': 120, 'lambda': 45, 'numDeg': 1, 'framesPerUp': 3, 'contrast': 1, 'mlum': 0.5, 'polarity': -1, 'jitterStepDeg': 5}
6 {'stimtype': 10056, 'epochName': 'rampUp', 'ordertype': 4, 'repeats': 5, 'duration': 120, 'lambda': 45, 'numDeg': 1, 'framesPerUp': 3, 'contrast': 1, 'mlum': 0.5, 'polarity': 1, 'jitterFreqHz': 20, 'jitterStepDeg': 5}
7 {'stimtype': 10056, 'epochName': 'rampDown', 'ordertype': 4, 'repeats': 5, 'duration': 120, 'lambda': 45, 'numDeg': 1, 'framesPerUp': 3, 'contrast': 1, 'mlum': 0.5, 'polarity': -1, 'jitterFreqHz': 20, 'jitterStepDeg': 5}
['raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/chosenparams.mat', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/filebackup.zip', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/fileinfo.txt', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/metadata.txt', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/respdata.mat', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/runDetails.mat', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2020/10_29/16_07_04/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3.txt', 'raw_data/IsoD1_margarida/sawtoothSpatial_lam45_C1_sinewave_5sec_ji
[... 9 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

The repository also stores the frames recorded from the fly display (`xtPlot.xtp`). If I can read them, the notebook can show the sawtooth's orientation from numbers instead of a drawing.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > x.py <<'E'
import sys; sys.path.insert(0,'entries/wu-2025')
import trsym as ts
P=ts.repo_paths()
f=[p for p in P if p.lower().endswith('.m') and ('xt' in p.lower().split('/')[-1])]
print(f)
x=[p for p in P if p.endswith('.xtp')]; print(x)
for p in f:
    t=ts.fetch(p).decode(errors='replace')
    if '.xtp' in t.lower() or 'fread' in t: print('=====',p); print(t[:5000] if 'fread' in t else [l for l in t.splitlines() if 'xtp' in l.lower()][:20])
b=ts.fetch([p for p in x if 'saw' in p and 'jitter' in p][0]); print(len(b)); open('saw.xtp','wb').write(b); print(b[:64])
E
venv/bin/python x.py
```

```
['lib/matlab/packages/matnwb/+types/+core/FeatureExtraction.m', 'lib/matlab/packages/matnwb/+types/+hdmf_experimental/ExternalResources.m', 'lib/matlab/packages/matnwb/+types/+untyped/ExternalLink.m', 'lib/matlab/packages/matnwb/generateExtension.m', 'lib/matlab/utils/AnalyzeXtPlot.m', 'lib/matlab/utils/GetXtPlot.m', 'lib/matlab/utils/XTFlipFigure.m', 'lib/matlab/utils/XTFlipFigureSelfSymmetry.m']
['raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_02/18_25_34/xtPlot.xtp', 'raw_data/xtplot/UnevenSquareGratingScreen_60px_medium_1s/2024/02_09/14_45_42/xtPlot.xtp', 'raw_data/xtplot/all_gliders/2024/01_15/14_42_58/xtPlot.xtp', 'raw_data/xtplot/movingEdges_spatialTemporalIntegration/2024/01_31/12_01_09/xtPlot.xtp', 'raw_data/xtplot/sawtoothSpatial_lam45_C1_sinewave_5sec_jitter_variousFreqsAndSteps3/2023/06_02/20_52_04/xtPlot.xtp', 'raw_data/xtplot/sawtoothSpatial_stat_mov_lam45_C1_sinewave_5sec_moreVels_2_numDeg1/2023/05_31/20_47_14/xtPlot.xtp']
===== lib/matlab/packages/matnwb/generateExtension.m
function generateExtension(varargin)
    % GENERATEEXTENSION Generate Matlab classes from NWB extension schema file
    %   GENERATEEXTENSION(extension_path...)  Generate classes
    %   (Matlab m-files) from one or more NWB schema extension namespace
    %   files.  A registry of already generated core types is used to resolve
    %   dependent types.
    %
    %   A cache of schema data is generated in the 'namespaces' subdirectory in
    %   the current working directory.  This is for allowing cross-referencing
    %   classes between multiple namespaces.
    %
    %   Output files are generated placed in a '+types' subdirectory in the
    %   current working directory.
    %
    %   Example:
    %      generateExtension('schema\myext\myextension.namespace.yaml', 'schema\myext2\myext2.namespace.yaml');
    %
[... 49 more lines not kept]
```

**Agent**

CSV text, so the stimulus itself is readable. I'll check the layout against the code that plots it.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > x2.py <<'E'
import sys,re; sys.path.insert(0,'entries/wu-2025')
import trsym as ts, numpy as np
for n in("GetXtPlot","AnalyzeXtPlot"): print(ts.fetch(f"lib/matlab/utils/{n}.m").decode(errors='replace')[:5000]); print("=======")
t=ts.fetch("lib/matlab/utils/XTFlipFigure.m").decode(errors='replace').splitlines()
for i,l in enumerate(t):
    if re.search('xt|epoch',l,re.I): print(i,l[:160])
a=[l.split(',') for l in open('saw.xtp').read().splitlines()]
print(len(a),{len(r) for r in a[:-1]}, len(a[-1]))
A=np.array([[float(v) if v else np.nan for v in r] for r in a if len(r)==len(a[0])]); print(A.shape,A[:3,:5],np.unique(A[:,2],return_counts=True))
for e in (4,5):
    x=A[A[:,2]==e][:,3:]; print(e,x.shape,np.nanstd(x,axis=0).max(),x[5][:140].tolist() if len(x) else None)
E
venv/bin/python x2.py
```

```
/tmp/claude-1001/venv/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1998: RuntimeWarning: Degrees of freedom <= 0 for slice.
  var = nanvar(a, axis=axis, dtype=dtype, out=out, ddof=ddof,
function [xtPlot,params] = GetXtPlot(dataPathIn)
    if nargin<1
        dataPathIn = [];
    end
    
    sysConfig = GetSystemConfiguration();
    dataLocation = sysConfig.dataPath;

    if isempty(dataPathIn)
        dataPathIn = UiPickFiles('FilterSpec',fullfile(dataLocation,'xtplot'),'Prompt','Choose folders containing the files to be analyzed');
        dataPath = dataPathIn{1};
    else
        dataPath = fullfile(dataLocation,dataPathIn);
    end
    
    xtPlotsInSubDir = DirRec(dataPath,'xtPlot*')';
    paramsInSubDir = DirRec(dataPath,'chosenparams*')';

[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > x3.py <<'E'
import sys,re; sys.path.insert(0,'entries/wu-2025')
import trsym as ts, numpy as np, json
P=ts.repo_paths()
for p in P:
    if p.endswith(('.py','.ipynb')) and 'packages' not in p:
        t=ts.fetch(p).decode(errors='replace')
        if 'sawtooth' in t:
            if p.endswith('.ipynb'): t="\n".join("".join(c['source']) for c in json.loads(t)['cells'] if c['cell_type']=='code')
            L=t.splitlines(); hit=[(i,l.strip()[:170]) for i,l in enumerate(L) if re.search('sawtooth|get_bitmap',l) and 'np.load' not in l]
            print('##',p); [print('  ',*h) for h in hit[:14]]
import io,pandas as pd
A=pd.read_csv('saw.xtp',header=None).to_numpy(float)
for e in (4,5,6,7):
    x=A[A[:,2]==e][:,3:]; x=x[:,~np.isnan(x).any(0)]
    up=(np.diff(x[0])>0).mean()
    # shift in pixels rel frame 0
    f0=np.fft.fft(x[0]-x[0].mean()); 
    k=8; ph=np.angle(np.fft.fft(x-x.mean(1,keepdims=True),axis=1)[:,k]*np.conj(f0[k]))/ (2*np.pi)*45
    ch=np.flatnonzero(np.abs(np.diff(ph))>.5)
    print(e,x.shape,"share rising",round(up,3),"shift deg",np.unique(ph.round(1)),"changes at frame",ch[:8]+1, "rate/s",180)
E
venv/bin/python x3.py
```

```
## figure_scripts/.ipynb_checkpoints/figure5-checkpoint.ipynb
   41 import sawtooth_gradient
   307 # static sawtooth
   308 def illustrate_one_static_sawtooth(xtess, rescalev):
   309 importlib.reload(sawtooth_gradient)
   312 stimr = sawtooth_gradient.get_bitmap(direction = 'r', xtess = xtess, x = 720, t = 500)
   316 stiml = sawtooth_gradient.get_bitmap(direction = 'l', xtess = xtess, x = 720, t = 500)
   328 S_raw = moving_edges.get_bitmap(s_14, s_14_shape, xtess = 12, ttess = 1, t = 500) / 2 * resc
   344 # static sawtooth
   345 stim_bundler, _ = illustrate_one_static_sawtooth(xtess=8, rescalev=0.05)
   386 # static sawtooth
   414 plt.savefig(figure_folder_paper + f'synthetic_test_stimuli_sawtooth.pdf', bbox_inches='tight')
   453 print(sawtooth_results_all.shape)
   469 sawtooth_results_C2D1 = sawtooth_results_all[ii, indC, indD, indr, :, :][R_performance_array]
   470 print(sawtooth_results_C2D1.shape)
## figure_scripts/figure3.ipynb
   220 #stationary sawtooth: t, xc, xct
   221 #Jittered sawtooth: t, xc, xct
   227 #xct: sawtooth grating, single edge, uneven square grating
   229 #t, xc, xct: stationary sawtooth, jittered sawtooth, opposing edges
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; C=7ebd6d636450402f3fb243738fcbc12748122eb1; curl -s https://raw.githubusercontent.com/ClarkLabCode/TimeReversalSymmetry/$C/lib/python/analysis/test_on_synthetic_stimuli.ipynb | python3 -I -c "
import json,sys
L='\n'.join(''.join(c['source']) for c in json.load(sys.stdin)['cells'] if c['cell_type']=='code').splitlines()
print('\n'.join(L[103:126])); print('.....'); print('\n'.join(L[440:482]))"
cd - >/dev/null; grep -n "cell-0*\(16\|18\)\b" -r entries/wu-2025/*.ipynb | head; sed -n 182,330p tools/entry.py; python3 - <<'E'
import re
t=open('attempts/wu-2025-01.yaml').read()
print(t[:300]); print(open('entries/wu-2025/reproduce_wu_2025.ipynb').read()[:500])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
H='entries/wu-2025/trsym.py'; t=open(H).read()
new='''def displayed(paths, experiment):
    """What the screen showed in an experiment, by epoch: intensity 0 to 1 [frame, degree of space], from the frames
    the rig recorded (raw_data/xtplot, xtPlot.xtp: time, frame, epoch, then one value per degree; GetXtPlot.m and
    AnalyzeXtPlot.m, which plot space from left to right). Also the frame rate."""
    stimulus = EXPERIMENTS[experiment][0].split("/")[-1]
    path = next(p for p in paths if p.startswith(f"raw_data/xtplot/{stimulus}/") and p.endswith("xtPlot.xtp"))
    table = pd.read_csv(io.BytesIO(fetch(path)), header=None).to_numpy(float)
    epoch, frames = table[:, 2].astype(int), table[:, 3:]
    out = {int(e): frames[epoch == e] for e in np.unique(epoch)}
    return {e: x[:, ~np.isnan(x).any(axis=0)] for e, x in out.items()}, round(len(table) / (table[-1, 0] - table[0, 0]))


def experiment_trials('''
assert t.count("def experiment_trials(")==1
t=t.replace("def experiment_trials(",new); open(H,'w').write(t)

N='entries/wu-2025/reproduce_wu_2025.ipynb'; nb=json.load(open(N)); C={c['id']:c for c in nb['cells']}
g=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=g(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def after(i,new):
    k=[c['id'] for c in nb['cells']].index(i); nb['cells'].insert(k+1,new); C[new['id']]=new
def code(id,src,tags=()): return {"cell_type":"code","execution_count":None,"id":id,"metadata":({"tags":list(tags)} if tags else {}),"outputs":[],"source":src.splitlines(keepends=True)}
def md(id,src): return {"cell_type":"markdown","id":id,"metadata":{},"source":src.splitlines(keepends=True)}

rep('cell-000','The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026: their library closes access from outside from 23 December 2026 to 4 January 2027.','The training images (doi:10.4119/unibi/2689637) could not be fetched on 28 December 2026. The attempt is shown at the head of the section on Figures 6 and 7.')
rep('cell-015','The random halves are drawn',"The folders of the recordings carry the names of the fly lines, and none is Oregon R, the strain the Methods name. The paper does not say how the names relate to it.\n\nThe random halves are drawn")
rep('cell-016','"with two runs": sum(v[2] > 1 for v in flies[k].values())} for k in flies]','"with two runs": sum(v[2] > 1 for v in flies[k].values()),\n                     "line in the folder name": ts.EXPERIMENTS[k][0].split("/")[0]} for k in flies]')
put('cell-016',g('cell-016').rstrip()+'''
print("folders of the edge-tile recordings:", sorted({p.split("/")[1] for p in paths if p.startswith("raw_data/") and "/movingEdges_nosymm_1/" in p
                                                     and not p.startswith("raw_data/xtplot")}), "; strain in the dandiset:", {r["subject"]["strain"] for r in unique})
screen, frame_rate = ts.displayed(paths, "sawtooth")''')
rep('cell-018','many = np.array([ts.ttest(ts.split_metric(trials, 2, 3, -1, rng))["p"] for _ in range(1000)])','splits = pd.DataFrame([ts.ttest(ts.split_metric(trials, 2, 3, -1, rng)) for _ in range(1000)])\nmany = splits.p')
rep('cell-018','every = ts.','print(f"mean metric over these splits {splits[\'mean\'].mean():.2f} degrees/s, 5 to 95% {splits[\'mean\'].quantile(.05):.1f} to {splits[\'mean\'].quantile(.95):.1f}")\nevery = ts.')
put('cell-018',g('cell-018').rstrip()+';')
put('cell-019','''**Result: not reproduced.** The paper's test is met or missed by a random split of the trials, and the criterion does not say which split decides. The protocol does (Author, step 3): the outcome is the one under the claim's own seed, and it is marked as sensitive to the seed when four others differ. Under the claim's seed the test finds an effect: mean 13.05 degrees/s, p = 0.046, n = 10 flies, against a mean response of 101.7. The other four seeds give p = 0.47, 0.095, 0.69 and 0.27 (means 3.97, 7.53, -1.81 and -8.32). Of 1000 further splits 4.2% have p < 0.05, about the 5% expected when there is no effect. Judged by the share of splits, the claim would hold. So the outcome follows from the draw and is not evidence against the paper's finding.

The test says little either way. The reversed grating is the mirror image of the original, so the metric compares two random halves of the same mirrored trials, and its expected value is 0 whatever the fly does. This comes from the paper's own method.''')
put('cell-030',g('cell-030').rstrip()+'''
dropped = [k for k in all_flies["drifting sawtooth"] if k not in flies["drifting sawtooth"]]
total = dict(zip(all_flies["drifting sawtooth"], fly_values("drifting sawtooth", (16, 5), 2, True) + fly_values("drifting sawtooth", (4, 17), 2, True)))
print("sum in the flies the code drops:", [round(float(total[k]), 1) for k in dropped])''')
rep('cell-032',"Their jitter frequency parameter is 20 Hz, a step every 1/20 s, so a period of 1/10 s.","The frames the rig recorded show the jitter.")
put('cell-033','''for e in (6, 7):
    x = screen[e]
    steps = np.flatnonzero((np.diff(x, axis=0) != 0).any(axis=1)) + 1
    size = {k for k in range(-22, 23) if np.array_equal(np.roll(x[0], k), x[steps[0]])}
    print(f"epoch {e}: {len(x)} frames at {frame_rate} per s, first steps at frames {steps[:4].tolist()}, frames between steps {set(np.diff(steps).tolist())}, "
          f"first step {size} degrees, back at the start after two: {np.array_equal(x[0], x[steps[1]])}")
'''+g('cell-033'))

put('cell-101',g('cell-101').rstrip()+'''

So each claim below is a claim about the authors' stored outputs. The step from those outputs to the conclusion is checked, and the training, the test stimuli and the split into training and test data are not. The claims file names a variant in which the counterpart of each training movie is reversed in space and time. It needs new training and was not run.

The first cell shows why the networks were not trained again, and that the predictions behind the stored r2 are not in the repository.''')
after('cell-101',code('cell-101a','''import html
import re

import requests

print("trained networks (.pth) and test predictions (y_test_all, y_pred_all) in the repository:",
      [p for p in paths if p.endswith(".pth") or "y_test" in p or "y_pred" in p])
try:
    answer = requests.get("https://doi.org/10.4119/unibi/2689637", timeout=60)
    print("training images, doi:10.4119/unibi/2689637: HTTP", answer.status_code, "from", answer.url)
    page = re.sub(r"<(style|script).*?</\\1>", " ", answer.text, flags=re.S)
    page = re.sub(r"\\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
    print("what the page says:", [s.strip() for s in re.split(r"(?<=[.:])\\s", page) if "January" in s or "VPN connection" in s])
except requests.RequestException as error:
    print("training images: no answer,", type(error).__name__)'''))
rep('cell-104','first = networks["natural"','print("stored values and how many networks have each:", dict(zip(*[v.tolist() for v in np.unique(r2, return_counts=True)])))\nfirst = networks["natural"')
rep('cell-112','For the sawtooth, contrast rises from left to right in the networks\' stimulus and in epoch 4 of the flies, "rampUp" (polarity 1); that epoch 4 rises to the right is taken from the drawing of the stimulus in the repository\'s figures folder, not shown here.','For the sawtooth, the cell first shows that contrast rises from left to right in both: in epoch 4 of the flies from the frames the rig recorded, and in the first of the networks\' two sawtooths from the code that made them.')
put('cell-113','''for e in (4, 5):
    row = screen[e][0]
    print(f"flies, epoch {e}: intensity over the first 45 degrees {row[:45:5].tolist()}, rising from one degree to the next in {np.mean(np.diff(row) > 0):.3f} of steps")
source = "lib/python/analysis/test_on_synthetic_stimuli.ipynb"
print("networks, first of the two stored responses:")
for file, words in ((source, ("stimr = sawtooth_gradient", "enumerate([stim_bundler", "gradient_results_all[indm")), ("lib/python/data/sawtooth_gradient.py", ("np.linspace(0, 1",))):
    found = re.findall("|".join(f"[^\\\\n\\"]*{re.escape(w)}[^\\\\n\\"]*" for w in words), ts.fetch(file).decode())
    print(" ", file, *dict.fromkeys(f.strip().removesuffix("\\\\n") for f in found), sep="\\n    ")
print()
'''+g('cell-113'))
put('cell-126',g('cell-126').rstrip()+'''
print("\\nsawtooth, 4 channels, 1 layer, metric over networks (degrees/s):")
rows = []
for t in ts.TRAINING:
    v = ts.network_metric(networks, "sawtooth", t, 4, 1)
    rows.append({"training": t, "n": len(v), "5%": np.percentile(v, 5), "25%": np.percentile(v, 25), "median": np.median(v), "75%": np.percentile(v, 75),
                 "95%": np.percentile(v, 95), "MAD": np.abs(v).mean(), "median |metric|": np.median(np.abs(v)), "share positive": np.mean(v > 0),
                 "share |metric| > 30": np.mean(np.abs(v) > 30)})
print(pd.DataFrame(rows).round(2).to_string(index=False))''')
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
E
git diff --stat -- entries; tail -c 50 entries/wu-2025/reproduce_wu_2025.ipynb | xxd | tail -1
python3 $TMPDIR/edit.py && git diff --stat -- entries && (time python tools/entry.py all entries/wu-2025) 2>&1 | tail -25
```

```
00000030: 0a7d                                     .}
 entries/wu-2025/reproduce_wu_2025.ipynb | 91 ++++++++++++++++++++++++++++-----
 entries/wu-2025/trsym.py                | 12 +++++
 2 files changed, 90 insertions(+), 13 deletions(-)
Installed kernelspec registry-wu-2025 in executed/wu-2025/.venv/share/jupyter/kernels/registry-wu-2025
0 error(s)
pass  reproduce_wu_2025.ipynb  (256 s)

real	4m31.568s
user	3m0.842s
sys	0m9.652s
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/wu-2025/reproduce_wu_2025.ipynb'))
for c in nb['cells']:
    if c.get('id') in('cell-016','cell-018','cell-030','cell-033','cell-101a','cell-104','cell-113','cell-126'):
        print('###',c['id'])
        for o in c['outputs']: print(''.join(o.get('text') or o.get('data',{}).get('text/plain','') or str(o)[:500]))
E
```

```
### cell-016
       experiment  runs  flies  kept  with two runs line in the folder name
         sinusoid     6     15    10              8            Nathan_IsoD1
         sawtooth     6     15    12             10         IsoD1_margarida
drifting sawtooth     8     20    17             15   w_+;+;+(empty single)
            edges     4      9     8              8            Nathan_IsoD1
    uneven square     8     20    14             11            Nathan_IsoD1
legends: sinusoid 9, all others 8
folders of the edge-tile recordings: ['Nathan_IsoD1'] ; strain in the dandiset: {'Oregon R'}

### cell-018
epochs {2: {'epochName': 'sineR', 'duration': 60}, 3: {'epochName': 'sineL', 'duration': 60}}
response of each fly: [221.7, 49.6, 34.9, 155.7, 99.9, 78.9, 116.3, 66.7, 15.6, 177.3]
mean response R                                n 10  mean  101.66  SEM 20.97  p 0.00091  positive 10
metric, claim's seed                           n 10  mean   13.05  SEM  5.64  p 0.046  positive 9
metric, seed + 1000                            n 10  mean    3.97  SEM  5.29  p 0.47  positive 6
metric, seed + 2000                            n 10  mean    7.53  SEM  4.04  p 0.095  positive 6
metric, seed + 3000                            n 10  mean   -1.81  SEM  4.34  p 0.69  positive 2
metric, seed + 4000                            n 10  mean   -8.32  SEM  7.07  p 0.27  positive 5

[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import json
H='entries/wu-2025/trsym.py'; t=open(H).read()
a='''    return {e: x[:, ~np.isnan(x).any(axis=0)] for e, x in out.items()}, round(len(table) / (table[-1, 0] - table[0, 0]))'''
b='''    last = table[epoch == epoch[-1], 0] if epoch[-1] > 1 else table[epoch == epoch.max(), 0]    # one unbroken epoch
    return {e: x[:, ~np.isnan(x).any(axis=0)] for e, x in out.items()}, round((len(last) - 1) / (last[-1] - last[0]))'''
b='''    time = table[epoch == epoch.max(), 0]          # the last epoch, shown once and without a break
    return {e: x[:, ~np.isnan(x).any(axis=0)] for e, x in out.items()}, round((len(time) - 1) / (time[-1] - time[0]))'''
assert t.count(a)==1; open(H,'w').write(t.replace(a,b))
N='entries/wu-2025/reproduce_wu_2025.ipynb'; nb=json.load(open(N)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
s=''.join(C['cell-030']['source'])+'''
furthest = max(dropped, key=lambda k: abs(total[k]))
line("variant: only the furthest of these dropped", np.array([v for k, v in total.items() if k != furthest]));'''
C['cell-030']['source']=s.splitlines(keepends=True)
rep('cell-113','    print(" ", file, *dict.fromkeys(f.strip().removesuffix("\\\\n") for f in found), sep="\\n    ")','    print("  " + file, *dict.fromkeys(f.strip().removesuffix("\\\\n") for f in found), sep="\\n    ")')
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
E
python3 $TMPDIR/e2.py
cat > $TMPDIR/q2.py <<'E'
import sys; sys.path.insert(0,'entries/wu-2025')
import trsym as ts, numpy as np
P=ts.repo_paths(); s,r=ts.displayed(P,"sawtooth"); print(r,{e:x.shape for e,x in s.items()})
f,a,_=ts.repo_flies(P,ts.EXPERIMENTS["drifting sawtooth"][0])
T=ts.experiment_trials(a,5); v=np.array([ts.mirrored(t,16,5)+ts.mirrored(t,4,17) for t in T])
print([k for k in a if k not in f]); print(ts.ttest(v),ts.ttest(np.delete(v,np.argmin(v))))
E
$TMPDIR/venv/bin/python $TMPDIR/q2.py; $TMPDIR/venv/bin/python - <<'E'
import json
nb=json.load(open('entries/wu-2025/reproduce_wu_2025.ipynb'))
for i in('cell-113','cell-101a'): print(''.join(next(c for c in nb['cells'] if c['id']==i)['source'])[:1300])
E
```

```
180 {1: (5040, 360), 2: (45, 360), 3: (45, 360), 4: (360, 360), 5: (360, 360), 6: (360, 360), 7: (360, 360), 8: (360, 360), 9: (360, 360), 10: (360, 360), 11: (360, 360), 12: (360, 360), 13: (360, 360), 14: (360, 360), 15: (360, 360)}
[(12474418306066696426, 0), (12474418306066696426, 2), (8953635972376005337, 0)]
{'n': 20, 'mean': np.float64(5.495428291037823), 'sem': np.float64(3.8545010239565345), 'p': np.float64(0.17017316368406288)} {'n': 19, 'mean': np.float64(8.271331623962464), 'sem': np.float64(2.8188923809696464), 'p': np.float64(0.008863997250548946)}
for e in (4, 5):
    row = screen[e][0]
    print(f"flies, epoch {e}: intensity over the first 45 degrees {row[:45:5].tolist()}, rising from one degree to the next in {np.mean(np.diff(row) > 0):.3f} of steps")
source = "lib/python/analysis/test_on_synthetic_stimuli.ipynb"
print("networks, first of the two stored responses:")
for file, words in ((source, ("stimr = sawtooth_gradient", "enumerate([stim_bundler", "gradient_results_all[indm")), ("lib/python/data/sawtooth_gradient.py", ("np.linspace(0, 1",))):
    found = re.findall("|".join(f"[^\\n\"]*{re.escape(w)}[^\\n\"]*" for w in words), ts.fetch(file).decode())
    print("  " + file, *dict.fromkeys(f.strip().removesuffix("\\n") for f in found), sep="\n    ")
print()
fly = {"light edges": np.mean(light - dark), "sawtooth": 2 * fly_values("sawtooth", (4, 5)).mean(), "S14": pick(m, "S14", "time")["mean"]}
for s in ts.STIMULI:
    by_contrast = {c: round(float(np.median(ts.network_metric(networks, s, contrast=c))), 2) for c in ts.CONTRASTS[s]}
    model = by_contrast[.05]
    print(f"{s}: flies {fly[s]:+.1f}, networks at 0.05 {model:+.2f}, same sign {np.sign(model) == np.sign(fly[s])}; "
          f"by contrast {by_contrast}, sign changes {len({np.sign(v) for v in by_contrast.values()}) > 1}")
import html
import re
[... 13 more lines not kept]
```

**Agent**

Leaving out only that one fly gives p = 0.0089 (n = 19), so figs2a rests on a single fly. That's a sharper statement than the original one. Now the conclusions, README and record.

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import json,re,yaml
N='entries/wu-2025/reproduce_wu_2025.ipynb'; nb=json.load(open(N)); C={c['id']:c for c in nb['cells']}
A='attempts/wu-2025-01.yaml'; raw=open(A).read(); rec=yaml.safe_load(raw)
O={o['claim']:o for o in rec['outcomes']}
g=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=g(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def both(i,claim,a,b):
    """same change in the notebook's conclusion and in the record's notes"""
    rep(i,a,b); n=O[claim]['notes']; assert n.count(a)==1,(claim,a); O[claim]['notes']=n.replace(a,b)
def add(i,claim,s):
    put(i,g(i).rstrip()+' '+s); O[claim]['notes']=O[claim]['notes'].rstrip()+' '+s

O['fig1e-sinusoid-obeys-symmetry']['notes']=g('cell-019').replace('**Result: not reproduced.** ','').replace('\n\n',' ')
both('cell-031','figs2a-drifting-sawtooth','The result depends on the choice of flies the paper does not mention. With no fly dropped (n = 20) the sum is 5.50, p = 0.17.',
 'The result depends on a choice of flies that is in the code and not in the paper. With no fly dropped (n = 20) the sum is 5.50, p = 0.17. Of the three flies dropped, two have sums near 0 and one has -47.2. Leaving out that fly alone gives 8.27, p = 0.0089 (n = 19), so the outcome turns on one fly.')
add('cell-034','figs2b-jittered-sawtooth','The recorded frames show a step of 5 degrees every 9 frames at 180 per second and back again, a period of 1/10 s, as the SI table of stimuli says.')
D=O['figs2b-jittered-sawtooth']['deviations']; k=[i for i,d in enumerate(D) if d.startswith('Epochs 6 and 7')][0]
D[k]='Epochs 6 and 7 are used, as in figure1.m.'
both('cell-056','fig4b-s20-time','The claim is reproduced because its criterion accepts either reading.','The claim is reproduced because its criterion accepts either reading and takes the correction of the code as the main one. It holds only under that correction.')
both('cell-062','fig5a-many-break-time','With the correction for six tests 7 are significant, and with the two values of a fly averaged first 8.','With the correction for six tests 7 are significant, outside 9 +- 1, so the outcome holds only under the correction of the code, which the claims file makes the main one. With the two values of a fly averaged first, so that each fly counts once, 8 are significant.')
both('cell-065','fig5b-many-break-contrast-time','With the correction for six tests 8 are significant, and with the two values of a fly averaged first 5.','With the correction for six tests 8 are significant. With the two values of a fly averaged first 5 are, outside the tolerance, so the count depends on taking them as separate observations, as the code does.')
both('cell-068','figs4c-many-break-contrast','With the two values of a fly averaged first it is 7, four of them without net edges.','With the two values of a fly averaged first it is 7, outside 9 +- 1, four of them without net edges, so the count depends on taking them as separate observations, as the code does.')
both('cell-088','fig5d-symmetry-model-time','The missing runs of S15 and S16 explain it, as','The missing runs of S15 and S16 explain it, so the outcome reflects what the dandiset lacks and not a failure of the paper\'s analysis:')
add('cell-088','fig5d-symmetry-model-time','With the two pooled values of a fly averaged first, the smallest p of the six moves to the weight on time symmetry (+3.21, p = 0.048), and that on space-contrast-time symmetry has p = 0.058.')
both('cell-077','fig5b-strongest-contrast-time-net-zero','so the order of the two rests on one trial per recording.','so the outcome rests on a near tie (7.27 against 7.09 degrees/s) that one trial per recording decides.')
stored={'fig6-model-performance':'cell-105','fig6g-models-edges':'cell-108','fig6hi-models-sawtooth-s14':'cell-111','fig6-models-same-direction-as-flies':'cell-114','fig7bc-contrast-reversed-training':'cell-117','fig7ef-symmetric-training-preserves':'cell-120','fig7dg-s14-training':'cell-123','fig7ij-depth-restores-symmetry':'cell-127','fig7k-depth-s14':'cell-130'}
for c,i in stored.items():
    s=g(i); s=re.sub(r'\*\*Result: ([a-z ]+)\.\*\*',r"**Result: \1, on the authors' stored network outputs.**",s,count=1); assert 'stored network outputs' in s; put(i,s)
    O[c]['notes']="Tested on the authors' stored network outputs, without training. "+O[c]['notes']
add('cell-105','fig6-model-performance','The r2 are the authors\' own, stored rounded to two decimals, so this reads their result again and does not compute it. The predictions behind them are not in the repository.')
add('cell-114','fig6-models-same-direction-as-flies','The sawtooth rises from left to right in both, as the frames of the flies\' stimulus and the code of the networks\' stimulus show.')
D=O['fig6-models-same-direction-as-flies']['deviations']; k=[i for i,d in enumerate(D) if d.startswith('That the sawtooth')][0]; del D[k]
both('cell-127','fig7ij-depth-restores-symmetry','with a MAD of 16.4 degrees/s against 5.77 and 5.46 for natural and contrast reversed training. The fall with depth is not steady: with 4 channels the MAD for edges is highest at 2 layers.',
 'with a MAD of 16.4 degrees/s against 5.77 and 5.46 for natural and contrast reversed training. These networks do not share a direction. Their median is -0.78, half of them lie between -2.75 and 1.30, and 31% are beyond 30 degrees/s on either side (5 to 95%: -50.2 to 50.5), where none of the natural and contrast reversed networks are. So the mean of the absolute values comes from a wide scatter around 0, but many of the networks taken one by one do break the symmetry. The fall with depth is not steady: for natural and contrast reversed training with 4 channels the MAD for edges is highest at 2 layers.')
s=g('cell-138')
for c in stored:
    s,n=re.subn(r'(\| '+c+r' \| [^|]+\| (?:partially )?reproduced) \|',r'\1 (stored outputs) |',s); assert n==1
a="- The recordings of Figures 1 and S2 give more flies"; assert s.count(a)==1
s=s.replace(a,"- The drifting sawtooth of Figure S2A breaks the symmetry only with the choice of flies of the code, and one fly decides it.\n- The Figure 5 legend corrects for six tests and the code for fewer. The claims file takes the code's. fig4b and fig5a-many hold only under it.\n- The two pooled values of a fly count as separate observations, as in the code. Averaged first, the counts for contrast-time (5) and contrast (7) fall outside their tolerances.\n"+a)
a="- Turning, epoch codes, units, rate"; assert s.count(a)==1
s=s.replace(a,"- It gives the strain as Oregon R, as the paper does. The folders of the same recordings in the repository are named Nathan_IsoD1.\n"+a)
put('cell-138',s)
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')

R='entries/wu-2025/README.md'; t=open(R).read()
for c in stored:
    t,n=re.subn(r'(\| '+c+r' \| [^|]+\| (?:partially )?reproduced) \|',r'\1 (stored outputs) |',t); assert n==1
def rr(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
rr('about what chance gives.','about what chance gives. The metric compares two random halves of the same mirrored trials, so its expected value is 0 whatever the fly does.\n\n**Outcomes that depend on a choice.** The drifting sawtooth (Figure S2A) breaks the symmetry with the flies the code selects (p = 0.0088) and not with all of them (p = 0.17), and one fly makes the difference. S20 (Figure 4B) and the count of stimuli in Figure 5A hold with the correction for multiple tests in the code and not with the one in the Figure 5 legend. The counts for Figures 5B and S4C rest on taking two values of a fly as separate observations.')
rr('It takes about three minutes','It takes about five minutes')
open(R,'w').write(t)
E_='entries/wu-2025/entry.yaml'; e=open(E_).read(); assert 'runtime_minutes: 3' in e; open(E_,'w').write(e.replace('runtime_minutes: 3','runtime_minutes: 5'))

for c in ('fig1e-sinusoid-obeys-symmetry','fig1g-light-edges','fig1h-uneven-square-wave','figs2cd-opposing-alternating-edges','figs2cd-opposite-directions'):
    O[c]['deviations'].append('The recordings are in a folder named Nathan_IsoD1, where the Methods name Oregon R.')
for c in ('fig1f-stationary-sawtooth','figs2b-jittered-sawtooth'):
    O[c]['deviations'].append('The recordings are in a folder named IsoD1_margarida, where the Methods name Oregon R.')
O['fig1e-sinusoid-obeys-symmetry']['deviations'][-2]="The split uses the claim's seed, not the code's seed 14. How MATLAB's randperm turns its random stream into an order is not documented, so that split could not be repeated with confidence."
O['fig6-model-performance']['deviations']=[d.replace('The r2 of the 23 networks','The stored r2 are rounded to two decimals. The r2 of the 23 networks') for d in O['fig6-model-performance']['deviations']]
F=rec['findings']
f=F[5]; assert f['kind']=='selection_undocumented'
f['statement']=f['statement'].replace('(20 flies, p = 0.17).','(20 flies, p = 0.17), and one dropped fly makes the difference.')
f=F[7]; assert 'one strain' in f['statement']
f['statement']='The Methods name one strain, Oregon R, and gray periods of 2 to 3 s. The repository files the recordings under other names. The drifting sawtooth is under the genotype w_+;+;+(empty single), the other sawtooths under IsoD1_margarida, and the remaining recordings, those of the dandiset among them, under Nathan_IsoD1. The paper does not say how these names relate to Oregon R. The gray between the edge-tile stimuli lasts 1 s in the files.'
f=F[8]; f['statement']=f['statement'].replace('and S20 no longer does.','and S20 no longer does. With the two values of a fly averaged, 5 measurements break contrast-time symmetry in place of 9.')

# round 1
rows={}
for l in open('transcripts/wu-2025/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| ((?:partially_|not_)?reproduced)[^|]*\| (.*) \|$',l.strip())
    if m: rows[m[1]]=(m[2],m[3].strip())
assert set(rows)==set(O),set(O)^set(rows)
B={
'fig1e-sinusoid-obeys-symmetry':' (B1) The pre-set seed gives p = 0.046, which read literally is "not reproduced". The criterion does not say whether the first seed or the share of splits decides. The conclusion must state this and must not quote only the favourable seeds. The test is also close to empty. Its expected value is 0 whatever the fly does. This limit comes from the paper\'s own method.',
'figs2a-drifting-sawtooth':' (B3) The result needs a fly filter that the paper never mentions. With all 20 flies p = 0.17, and with the 17 kept p = 0.0088. The dependence should be stated.',
'fig4b-s20-time':' (B4) The claims file makes p_i the main result, so my outcomes stand. fig4b and fig5a-many hold only under the code\'s correction.',
'fig5a-many-break-time':' (B4) The time count under p_ii is 7 of 32, outside 9 ± 1. fig4b and fig5a-many hold only under the code\'s correction. (B6) Averaging within fly gives a count of 8.',
'fig5b-many-break-contrast-time':' (B6) Two values from one fly are treated as independent, which inflates n. Averaging within fly gives 5, which would fall outside tolerance.',
'figs4c-many-break-contrast':' (B6) Averaging within fly gives 7, which would fall outside tolerance.',
'fig5b-strongest-contrast-time-net-zero':' (B7) In the "first trial" variant the sixth-ranked response is S6 and the sentence in the paper would hold. The partial outcome rests on a near tie (7.27 against 7.09).',
'fig5d-symmetry-model-time':' (B5) With both runs, the r2 is 0.2524 and XCT has p = 0.0065, matching the paper. The partial outcome therefore reflects an incomplete deposit, not a failed analysis. (B6) Averaged within fly, the smallest p moves from XCT (0.058) to T (0.048).',
'fig6-model-performance':' (B2) fig6-model-performance only re-reads the authors\' rounded r2. Each outcome should carry the same qualification.',
'fig6-models-same-direction-as-flies':' (B11) The sawtooth orientation is asserted from a drawing "not shown here". I checked the repository\'s panel and sawtooth_gradient.py: contrast rises left to right in both, so the assumption is correct.',
'fig7ij-depth-restores-symmetry':' (C) The notebook prints only the MAD. My own check gives a median of -0.8 and a 5 to 95% range of -50 to +50, so these networks scatter around 0 and do not share a bias. The median and percentiles from depth should be printed.',
}
B['fig7ij-depth-restores-symmetry']=B['fig7ij-depth-restores-symmetry'].replace('and do not share a bias','"rather than share a bias"') if False else B['fig7ij-depth-restores-symmetry']
st='The conclusion, the notes and the summary now say that the claim is tested on the authors\' stored outputs. '
RESP={
'fig1e-sinusoid-obeys-symmetry':'Kept as not reproduced, and the disagreement is recorded. The criterion gives the test and asks for the share of splits only as a report. The protocol (Author, step 3) settles which split decides, the claim\'s own seed, and has the outcome marked as seed sensitive, which it is. The conclusion now states this rule, all five seeds, that the claim would hold by the share of splits, and that the metric has an expected value of 0 whatever the fly does. The mean over the 1000 splits is printed (0.01 degrees/s). The split of MATLAB seed 14 was not emulated, as the way randperm uses its random stream is not documented.',
'figs2a-drifting-sawtooth':'The dependence is stated in the conclusion, the summary and the README. The sums of the three dropped flies are now printed. One of them (-47.2 degrees/s) makes the difference, and leaving out that fly alone gives p = 0.0089. Outcome unchanged.',
'fig4b-s20-time':'The conclusion and the summary now say that the outcome holds only under the correction of the code. Outcome unchanged.',
'fig5a-many-break-time':'The conclusion now says that 7 is outside the tolerance and that the outcome holds only under the correction of the code. Outcome unchanged.',
'fig5b-many-break-contrast-time':'The conclusion now says that the averaged count is outside the tolerance and that the count depends on taking the two values of a fly as separate observations. Outcome unchanged.',
'figs4c-many-break-contrast':'The conclusion now says that the averaged count is outside the tolerance. Outcome unchanged.',
'fig5b-strongest-contrast-time-net-zero':'The conclusion now gives the near tie. Outcome unchanged.',
'fig5d-symmetry-model-time':'The conclusion now says that the outcome reflects what the dandiset lacks, and gives the averaged variant. Outcome unchanged.',
'fig6-model-performance':st+'It also says that the r2 are read again and not computed, and the cell prints the rounded values. The predictions (y_test_all, y_pred_all) that a new computation needs are not in the repository, as a new cell shows. The same cell shows the attempted download of the training images, with the closure dates on the page returned. Outcome unchanged.',
'fig6-models-same-direction-as-flies':st+'The cell now prints the orientation from the frames recorded from the flies\' stimulus and from the code of the networks\' stimulus, in place of the drawing. Outcome unchanged.',
'fig7ij-depth-restores-symmetry':st+'The median, the percentiles and the share of large values are now printed for the failing case and the three other training sets, and the conclusion describes the scatter. Outcome unchanged.',
'figs2b-jittered-sawtooth':'No change of outcome. The period of the jitter is now shown from the recorded frames.',
}
res=[]
for o in rec['outcomes']:
    c=o['claim']; v,why=rows[c]
    why=(why+(B.get(c) or (' (B2) The Figure 6 and 7 claims are computed from the authors\' stored network responses. This checks the summary step, not the training or the simulated stimuli. Each outcome should carry the same qualification.' if c in stored else ''))).replace('−','-').replace('`','').replace('±','+-')
    res.append({'claim':c,'agrees':v==o['outcome'],'outcome':v,'reason':why,'response':RESP.get(c) or (st+'Outcome unchanged.' if c in stored else 'No change.')})
rec['verifications']=[{'date':'2026-12-28','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':'Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module trsym.py and the claims file, with the paper\'s full text. Its report is transcripts/wu-2025/verifier-1-report.md. Points on no single claim were answered as follows. Fly numbers (B8), kept as a question to the authors in the findings. Genotype (B9), the folder names are now printed, added as deviations and in the finding on the strain. The claims file header repeats the paper\'s own statement, so no question to a reader was added. Training counterparts reversed in space and time (B10), the notebook now says that this variant needs new training and was not run.',
 'results':res}]
class Dm(yaml.SafeDumper): pass
out=yaml.dump(rec,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
out=out.replace("id: '001063'",'id: "001063"')
open(A,'w').write(out)
print([r['claim'] for r in res if not r['agrees']],len(res))
E
python3 -c "import yaml" 2>&1; python3 $TMPDIR/e3.py && git diff --stat -- entries attempts && git diff -- attempts | grep '^-' | wc -l; date -u
(python tools/entry.py check entries/wu-2025 | tail -5) & (time python tools/entry.py all entries/wu-2025) 2>&1 | tail -8; wait
grep -n "—\|rather" attempts/wu-2025-01.yaml entries/wu-2025/{README.md,trsym.py,reproduce_wu_2025.ipynb}
```

```
Exit code 1
['fig1e-sinusoid-obeys-symmetry'] 38
 attempts/wu-2025-01.yaml                | 427 +++++++++++++++++++++++++++-----
 entries/wu-2025/README.md               |  24 +-
 entries/wu-2025/entry.yaml              |   2 +-
 entries/wu-2025/reproduce_wu_2025.ipynb | 149 ++++++++---
 entries/wu-2025/trsym.py                |  13 +
 5 files changed, 504 insertions(+), 111 deletions(-)
61
Mon Dec 28 04:10:06 UTC 2026
0 error(s)
Installed kernelspec registry-wu-2025 in executed/wu-2025/.venv/share/jupyter/kernels/registry-wu-2025
0 error(s)
pass  reproduce_wu_2025.ipynb  (248 s)

real	4m23.309s
user	2m59.039s
sys	0m8.890s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q3.py <<'E'
import sys; sys.path.insert(0,'entries/wu-2025')
import trsym as ts,numpy as np
n=ts.network_outputs()
for t in ts.TRAINING:
    v=np.abs(ts.network_metric(n,"sawtooth",t,4,1)); print(t,(v>30).sum(),v.max())
E
$TMPDIR/venv/bin/python $TMPDIR/q3.py & 
python3 - <<'E'
import json
nb=json.load(open('executed/wu-2025/reproduce_wu_2025.ipynb'))
for c in nb['cells']:
    if c['id'] in('cell-030','cell-033','cell-101a','cell-113'):
        print('##',c['id'],''.join(''.join(o.get('text','')) for o in c['outputs'])[-1500:] if c['id']!='cell-033' else c['outputs'][0]['text'])
    if c['cell_type']=='markdown' and '**Result' in ''.join(c['source']) and any(k in ''.join(c['source']) for k in('stored','one fly','outside','near tie','under that','lacks and')): print('>>',c['id'],''.join(c['source'])[:1300],'\n')
E
wait; git diff -- attempts | grep '^-' | cut -c1-150 | head -70; grep -n "wu-2025" -r .gitignore; git status --short | grep -v '^??'
```

```
## cell-030 epochs {16: {'epochName': 'rampUp', 'velocity': 1.5, 'duration': 300}, 5: {'epochName': 'rampDown', 'velocity': -1.5, 'duration': 300}, 4: {'epochName': 'rampUp', 'velocity': -1.5, 'duration': 300}, 17: {'epochName': 'rampDown', 'velocity': 1.5, 'duration': 300}}
          0     1    2     3     4    5     6     7     8     9     10    11    12    13    14   15   16
R[S]     8.2  21.2  0.0  13.2  27.7 -1.6  10.9  18.9  22.8   4.8 -11.7  10.2   5.1   4.3   6.9  4.7  5.6
R[S_t]   3.3  -2.5 -3.1  -1.1   0.8 -3.7  22.3 -13.6  -4.6 -13.5   4.5 -19.8   6.9  14.6  17.7  1.4  1.8
sum     11.6  18.7 -3.1  12.2  28.4 -5.3  33.2   5.4  18.2  -8.7  -7.2  -9.6  11.9  18.9  24.7  6.1  7.4
R[S], epochs 16 and 5                          n 17  mean    8.89  SEM  2.37  p 0.0017  positive 15
R[S_t], epochs 4 and 17                        n 17  mean    0.68  SEM  2.65  p 0.8  positive 9
R[S] + R[S_t]                                  n 17  mean    9.57  SEM  3.21  p 0.0088  positive 12
variant: onset to offset                       n 17  mean    9.55  SEM  3.17  p 0.0083  positive 12
variant: no fly dropped                        n 20  mean    5.50  SEM  3.85  p 0.17  positive 12
sum in the flies the code drops: [-0.7, -0.0, -47.2]
variant: only the furthest of these dropped    n 19  mean    8.27  SEM  2.82  p 0.0089  positive 12

>> cell-031 **Result: reproduced.** The sum of the two responses is 9.57 degrees/s (SEM 3.21, n = 17 flies), p = 0.0088, positive in 12 of 17. It comes from one direction of drift (8.89, p = 0.0017), the other gives 0.68 (p = 0.8). The result depends on a choice of flies that is in the code and not in the paper. With no fly dropped (n = 20) the sum is 5.50, p = 0.17. Of the three flies dropped, two have sums near 0 and one has -47.2. Leaving out that fly alone gives 8.27, p = 0.0089 (n = 19), so the outcome turns on one fly. 

## cell-033 ['epoch 6: 360 frames at 180 per s, first steps at frames [9, 18, 27, 36], frames between steps {9}, first step
[... 121 more lines not kept]
```

**Agent**

That check caught an error: one natural-scene network does exceed 30, so "none" was wrong. I'll print counts in place of rounded shares, correct the sentence, and run the final check and execution.

**Agent calls Bash**

```bash
cat > $TMPDIR/e4.py <<'E'
import json,yaml
N='entries/wu-2025/reproduce_wu_2025.ipynb'; nb=json.load(open(N)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
rep('cell-126','"share |metric| > 30": np.mean(np.abs(v) > 30)','"n with |metric| > 30": np.sum(np.abs(v) > 30)')
a='and 31% are beyond 30 degrees/s on either side (5 to 95%: -50.2 to 50.5), where none of the natural and contrast reversed networks are.'
b='and 154 of the 500 are beyond 30 degrees/s on either side (5 to 95%: -50.2 to 50.5), against 1 of the 491 natural and none of the 500 contrast reversed networks.'
rep('cell-127',a,b)
json.dump(nb,open(N,'w'),indent=1,ensure_ascii=False); open(N,'a').write('\n')
A='attempts/wu-2025-01.yaml'; r=yaml.safe_load(open(A)); o=next(o for o in r['outcomes'] if o['claim'].startswith('fig7ij')); assert o['notes'].count(a)==1; o['notes']=o['notes'].replace(a,b)
for v in r['verifications'][0]['results']:
    if v['claim'].startswith('fig7ij'): v['response']=v['response'].replace('the share of large values','the number of large values')
open(A,'w').write(yaml.safe_dump(r,sort_keys=False,allow_unicode=True,width=100).replace("id: '001063'",'id: "001063"'))
E
python3 $TMPDIR/e4.py && python tools/entry.py all entries/wu-2025 2>&1 | tail -4
python3 - <<'E'
import json,yaml
nb=json.load(open('executed/wu-2025/reproduce_wu_2025.ipynb')); C={c['id']:c for c in nb['cells']}
print(''.join(''.join(o.get('text','')) for o in C['cell-126']['outputs'])[-900:])
r=yaml.safe_load(open('attempts/wu-2025-01.yaml'))
import collections; print(collections.Counter(o['outcome'] for o in r['outcomes']),r['datasets'])
S=''.join(C['cell-138']['source'])+open('entries/wu-2025/README.md').read()
norm=lambda s:' '.join(s.split())
notes={o['claim']:norm(o['notes']) for o in r['outcomes']}
res=[c for c in nb['cells'] if '**Result' in ''.join(c['source'])]
cells=[ (c['metadata'].get('tags') or [None])[0] for c in nb['cells']]
last=None
for c in nb['cells']:
    t=[x for x in c['metadata'].get('tags',[]) if x.startswith('claim:')]
    if t:last=t[0][6:]
    s=''.join(c['source'])
    if s.startswith('**Result'):
        body=norm(s.split('.** ',1)[1]); n=notes[last].replace("Tested on the authors' stored network outputs, without training. ",'')
        if body!=n: print('DIFF',last,'\n ',body[:3000],'\n ',n[:3000])
for v in r['verifications'][0]['results']:
    if v['claim'] in('fig1e-sinusoid-obeys-symmetry','fig7ij-depth-restores-symmetry','fig3-symmetry-suite'): print(v)
E
date -u; git status --short | grep -v '^??'; ls questions/wu-2025.yaml 2>&1
```

```
Exit code 2
Installed kernelspec registry-wu-2025 in executed/wu-2025/.venv/share/jupyter/kernels/registry-wu-2025
0 error(s)
pass  reproduce_wu_2025.ipynb  (242 s)
6, depths at or above it []
sawtooth, 4 channels, Gaussian: bound 5.46, depths at or above it [(1, 16.37)]
part 1: MAD lower with 4 layers than with 1 in 8 of 8 cases
part 2: MAD below the 1-layer natural and contrast reversed networks in 31 of 32 cases

sawtooth, 4 channels, 1 layer, metric over networks (degrees/s):
         training   n     5%   25%  median   75%   95%   MAD  median |metric|  share positive  n with |metric| > 30
          natural 491  -8.82 -7.16   -6.00 -4.31 -1.81  5.77             6.01            0.02                     1
contrast reversed 500   1.46  4.22    5.57  6.86  9.02  5.46             5.57            0.99                     0
 phase randomized 500  -4.05 -3.09   -2.72 -2.23  5.24  5.36             2.99            0.19                    16
         Gaussian 500 -50.21 -2.75   -0.78  1.30 50.45 16.37             2.39            0.36                   154

Counter({'reproduced': 33, 'partially_reproduced': 4, 'not_reproduced': 1}) [{'archive': 'dandi', 'id': '001063', 'version': '0.250125.0601', 'doi': '10.48324/dandi.001063/0.250125.0601', 'relation': 'primary'}]
DIFF stimulus-label-link 
  Twenty-two stimuli give the published per-fly values exactly under this naming. S15 and S16 differ from them by up to 7.7 and 17.6 degrees/s because the dandiset lacks one of their two runs, and agree exactly with the run it does hold. For all 24 the best match is the stimulus of the same name. 
  Twenty-two stimuli give the published per-fly values exactly under this naming. S15 and S16 differ from them by up to 7.7 and 17.6 degrees/s, because the dandiset lacks one of their two runs, and agree exactly with the run it holds. For all 24 the best match is the stimulus of the same name.
[... 13 more lines not kept]
```

**Agent**

I answered every point in the round-1 report, and no outcome changed: 33 claims are reproduced, 4 partially reproduced and 1 not reproduced. The verifier agreed on 37 of 38. The entry re-ran cleanly (0 errors, about 4 minutes), and I checked the conclusions against the new outputs. I did not commit or push.

## Disagreement kept
**fig1e** stays not reproduced, where the verifier would say reproduced. The protocol says the claim's own seed decides, and that seed gives p = 0.046. The conclusion now states that rule and gives all five seeds. It also says the claim would hold if judged by the share of splits, and that the test's expected value is 0 whatever the fly does.

## Added or corrected
- **figs2a:** the result depends on one fly. The code drops three flies, and one of them has a sum of -47.2. Leaving out only that fly gives p = 0.0089; keeping all 20 gives p = 0.17.
- **fig7ij:** the median and percentiles are now printed for the failing case. Those networks scatter widely around 0 (median -0.78), and 154 of 500 are beyond 30 degrees/s.
- **Figures 6 and 7:** all nine claims now say they were tested on the authors' stored network outputs. The performance claim says it only re-reads the authors' rounded r2.
- **Training images:** the notebook now shows the failed download (HTTP 403) and the library's closure dates.
- **Sawtooth orientation and jitter period:** these are now shown from the recorded stimulus frames and the network code, not from a drawing.
- **Choice of correction and averaging:** fig4b and fig5a-many hold only under the code's correction. The fig5b-many and figs4c counts fall outside tolerance if each fly counts once.
- **fig5d and fig5b-strongest:** the conclusions now say that missing runs explain the first and a near tie decides the second.
- **Fly strain:** the repository's folder names do not say Oregon R, as the paper does. This is now in the notebook and the findings.

## Not done
- **MATLAB seed 14 split (fig1e):** not emulated, because how `randperm` uses its random stream is not documented.
- **Test r2 from predictions:** not recomputed, because the predictions are not in the repository.
- **Training movies reversed in space and time:** not run, because this needs new training; the notebook now says so.
- **Question for a reader:** none added. The strain statement in the claims file matches the paper, so it is not a misreading.

Three modified files under `tools/` were there before I started, and I left them alone.

## End of run

31 turns, 19 minutes, $3.32 at API prices, result: success.
