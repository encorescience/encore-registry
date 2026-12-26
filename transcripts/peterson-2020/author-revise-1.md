# peterson-2020 · author-revise-1 · run 51943161028

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/peterson-2020 | head -60; cat transcripts/peterson-2020/verifier-1-report.md; ls paper questions transcripts/peterson-2020
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbe45b31-0f8e-4660-8ccb-59d0170b5b30/tool-results/byz62601e.txt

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
Sat Dec 26 11:57:13 UTC 2026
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
[... 427 more lines not kept]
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

**Agent calls Bash**

```bash
wc entries/peterson-2020/* claims/peterson-2020* attempts/*peterson-2020* transcripts/peterson-2020/*; cat entries/peterson-2020/entry.yaml entries/peterson-2020/README.md; cat transcripts/peterson-2020/author-report.md; tail -60 transcripts/peterson-2020/author.md; date -u
```

**Agent calls Bash**

```bash
cat claims/peterson-2020*
```

```
# Claims for Peterson, Galván, Hernández & Spies (2020), Heliyon 6(3):e03425, "A feasibility
# study of a complete low-cost consumer-grade brain-computer interface system", on
# OpenNeuro ds003810.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC7056654), in
# paper/10.1016-j.heliyon.2020.e03425.txt: abstract, all sections, figure legends (Figures 1 to
# 11). The paper has no tables and states that no additional information is available, so there
# is no supplement. No PDF was supplied, so the figures could not be read. Values shown only in
# figures (per-subject accuracies in Figure 9, maps in Figure 10, KVIQ-10 scores, R and p in
# Figure 11) are not known here.
#
# Code read.
# C1 github.com/vpeterson/MI-OpenBCI, commit 57b4c04fd9f3d02bac85380cd86ddbad74973000, the
#    repository the paper links. Read: Matlab files (EEG and EMG processing), OpenViBE scenario
#    and Lua stimulator, README and general information notes. It also holds raw EEG and EMG
#    recordings, which were not opened. It has no code for CSP, PFBCSP, PTFBCSP, the
#    cross-validation, the maps or the KVIQ correlation.
# C2 The RCSP toolbox of F. Lotte (GPL version, files dated 2010-10-28), which the paper names
[... 389 more lines not kept]
```

```
43    420   2609 entries/peterson-2020/README.md
    22    133    959 entries/peterson-2020/entry.yaml
   584   3341  25636 entries/peterson-2020/mibci.py
  1253   7660  61997 entries/peterson-2020/reproduce_peterson_2020.ipynb
     5      5     36 entries/peterson-2020/requirements.in
   715   1450  58250 entries/peterson-2020/requirements.lock.txt
   409   4840  29919 claims/peterson-2020.yaml
   321   3031  19830 attempts/peterson-2020-01.yaml
    61    874   5347 transcripts/peterson-2020/author-report.md
  3758  26250 211531 transcripts/peterson-2020/author.md
    19    346   2179 transcripts/peterson-2020/claims-check-report.md
   326   2757  18983 transcripts/peterson-2020/claims-check.md
    44    475   2826 transcripts/peterson-2020/claims-report.md
  1016   8141  56619 transcripts/peterson-2020/claims.md
    80   1559   9287 transcripts/peterson-2020/verifier-1-report.md
   723   5019  43881 transcripts/peterson-2020/verifier-1.md
  9379  66301 549889 total
schema_version: 1
name: peterson-2020
type: reproduction
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/*peterson-2020*
```

**Agent calls Bash**

```bash
cat entries/peterson-2020/mibci.py
```

```
schema_version: 3
id: peterson-2020-01
datasets:
- archive: openneuro
  id: ds003810
  version: 2.0.2
  doi: 10.18112/openneuro.ds003810.v2.0.2
  relation: primary
paper: doi:10.1016/j.heliyon.2020.e03425
date: 2026-12-26
entry: peterson-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 301 more lines not kept]
```

```
"""Loading and measures for OpenNeuro ds003810 (Peterson et al. 2020, doi:10.1016/j.heliyon.2020.e03425).

Where each parameter comes from. M1 to M7 and O1 to O7 are the method notes in the opening comment
of claims/peterson-2020.yaml, which cite the paper, the code it links (C1, vpeterson/MI-OpenBCI at
57b4c04), the RCSP toolbox (C2) and the first author's GSDA code (C3, vpeterson/gsda at ff7c693).

- Trials, 4-s epochs, 1 to 40 Hz zero-phase filter on each continuous run: M1 to M3.
- 8 to 30 Hz 5th order Butterworth, 3 pairs of CSP filters: M4, O2 (a).
- 17 sub-bands of 4 Hz, one pair each, window 0.5 to 2.5 s: M5. Five 2-s windows: M6.
- 5th order means butter(5, [low, high]), the call C1 makes in ExtractTrialsMI.m.
- A 2-s window holds 251 samples, both ends included, as C1 cuts its epochs (M3).
- The 0-based first sample of an epoch is round(onset x 125). This reproduces, sample for sample,
  the 4-s epochs the authors released (Database-MIOpenBCI); the notebook shows it.
- Filter padding at segment edges is scipy's default, a standard choice.
- EMG: the criterion of emg-one-subject-excluded, from the paper's section on corrupted trials and
  C1's EMG code, each cited at the function.
- GSDA: C3's gslda.m, BestBeta.m, larsen.m, kld.m and Example_sda_gsda.m, ported below (O5).
"""

import hashlib
[... 564 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/peterson-2020; python3 -c "
import json
nb=json.load(open('reproduce_peterson_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'##### {i} [{c[\"cell_type\"]}] tags={c[\"metadata\"].get(\"tags\")}')
    print(''.join(c['source']))
"
```

```
<persisted-output>
Output too large (47.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbe45b31-0f8e-4660-8ccb-59d0170b5b30/tool-results/bdage5irl.txt

Preview (first 2KB):
##### 0 [markdown] tags=None
# Reproducing Peterson et al. (2020) from OpenNeuro ds003810

Paper. Peterson V, Galván C, Hernández H, Spies R (2020). A feasibility study of a complete low-cost
consumer-grade brain-computer interface system. *Heliyon* 6(3), e03425.
[doi:10.1016/j.heliyon.2020.e03425](https://doi.org/10.1016/j.heliyon.2020.e03425). The claims file was written from
the version of record in PubMed Central (PMC7056654).

Dataset. [OPENNEURO:ds003810](https://openneuro.org/datasets/ds003810/versions/2.0.2), snapshot 2.0.2,
doi:10.18112/openneuro.ds003810.v2.0.2. The paper cites no version, so the most recent snapshot is pinned. The files
read are the 50 `*_eeg.edf`, `participants.tsv`, `task-MIvsRest_channels.tsv`, `task-MIvsRest_events.json`, one EEG
sidecar and the README. The `id` of each EDF file is a git-annex key that holds its MD5, and the loader checks every
file against it.

Outside inputs. The EMG recordings are in the repository the paper links, vpeterson/MI-OpenBCI at commit 57b4c04
(C1 below). The epochs the authors released, NiCALab-IMAL/Database-MIOpenBCI at commit d3367b6, are used only to check
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/peterson-2020 executed/peterson-2020/handover; python3 -c "
import json
nb=json.load(open('executed/peterson-2020/reproduce_peterson_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f'##### {i} {c[\"metadata\"].get(\"tags\")}', c['metadata'].get('execution',{}).get('iopub.execute_input'))
    for o in c['outputs']:
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t))
"
```

```
Exit code 1
ls: cannot access 'executed/peterson-2020': No such file or directory
ls: cannot access 'executed/peterson-2020/handover': No such file or directory
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    nb=json.load(open('executed/peterson-2020/reproduce_peterson_2020.ipynb'))
                 ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'executed/peterson-2020/reproduce_peterson_2020.ipynb'
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise* 2>/dev/null | head -80; cat questions/README.md; ls questions/peterson-2020*; cat questions/adams-2017.yaml | head -40; grep -n -i "spatial filter\|RUN4\|4th run\|pair" paper/*.txt | cut -c1-900; which python uv; ls ~/.cache 2>/dev/null; grep -ln "^verifications" attempts/*.yaml | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls executed/ | head; ls -R executed/peterson-2020; ls docs/agents; cat docs/agents/author-revise-1.md 2>/dev/null; cat questions/adams-2017.yaml | head -30; grep -n -i "spatial filter\|4th run\|pairs" paper/*.txt | cut -c1-1200; ls attempts | head; grep -ln "^verifications" attempts/*.yaml | head -4; uv --version
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbe45b31-0f8e-4660-8ccb-59d0170b5b30/tool-results/bdage5irl.txt",
 "limit": 620
}
```

```
1	##### 0 [markdown] tags=None
2	# Reproducing Peterson et al. (2020) from OpenNeuro ds003810
3	
4	Paper. Peterson V, Galván C, Hernández H, Spies R (2020). A feasibility study of a complete low-cost
5	consumer-grade brain-computer interface system. *Heliyon* 6(3), e03425.
6	[doi:10.1016/j.heliyon.2020.e03425](https://doi.org/10.1016/j.heliyon.2020.e03425). The claims file was written from
7	the version of record in PubMed Central (PMC7056654).
8	
9	Dataset. [OPENNEURO:ds003810](https://openneuro.org/datasets/ds003810/versions/2.0.2), snapshot 2.0.2,
10	doi:10.18112/openneuro.ds003810.v2.0.2. The paper cites no version, so the most recent snapshot is pinned. The files
11	read are the 50 `*_eeg.edf`, `participants.tsv`, `task-MIvsRest_channels.tsv`, `task-MIvsRest_events.json`, one EEG
12	sidecar and the README. The `id` of each EDF file is a git-annex key that holds its MD5, and the loader checks every
13	file against it.
14	
15	Outside inputs. The EMG recordings are in the repository the paper links, vpeterson/MI-OpenBCI at commit 57b4c04
16	(C1 below). The epochs the authors released, NiCALab-IMAL/Database-MIOpenBCI at commit d3367b6, are used only to check
17	the trials and labels. GSDA follows the first author's code, vpeterson/gsda at commit ff7c693.
18	
19	M1 to M7 and O1 to O7 are the method notes in the opening comment of `claims/peterson-2020.yaml`. Each random draw
20	uses the seed the protocol derives from the claim's name.
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbe45b31-0f8e-4660-8ccb-59d0170b5b30/tool-results/bdage5irl.txt",
 "offset": 620
}
```

```
620	print(table.assign(ratio=line.round(2)).to_string())
621	for k, name in enumerate(("CSP", "PFBCSP", "PTFBCSP")):
622	    r = stats.spearmanr(line.to_numpy(), diff[0, :, k, 0, 0])
623	    print(f"Variant, {name} accuracy against the 50 Hz ratio over subjects: Spearman {r.statistic:.2f}, p = {r.pvalue:.2f}")
624	print(f"sub-10, CSP on noisy signals: {diff[0, 8, 0, 0, 1]:.1f}% (seeds {diff[:, 8, 0, 0, 1].min():.1f} to {diff[:, 8, 0, 0, 1].max():.1f})")
625	##### 52 [code] tags=None
626	# Variant: does the 31.25 Hz line change the accuracies? A notch (Q 30, forward and backward) before the 1 to 40 Hz filter, same folds.
627	b, a = iirnotch(31.25, 30, fs=m.FS)
628	rows = []
629	for i, s in enumerate(m.SUBJECTS):
630	    notched = {(s, r): {**REC[s, r], "x": filtfilt(b, a, REC[s, r]["x"])} for r in range(1, 5)}
631	    p, y, fold = m.prepare(m.epochs(notched, s)[0], 0), EPOCHS[s][1], FOLDSN[0, s, 0]
632	    c = m.cv_csp(p["csp"][0][0], p["csp"][1][0], y, fold).mean((1, 2))
633	    k = m.cv_bank(*p["bank"], y, fold, len(m.BANDS), m.SINGLE, BOTH, BOTH, BOTH[:1])[:, :, 0].mean((2, 3))
634	    rows.append(100 * np.stack([c, k[0], k[1]]) - diff[0, i, :, :, 0])
635	print("Notched minus not notched, mean over subjects, rows CSP, PFBCSP, PTFBCSP, columns variance, log variance:")
636	print(np.mean(rows, axis=0).round(2))
637	##### 53 [markdown] tags=None
638	**Result: reproduced.** Using the signals as recorded changes the average by -0.36 points for CSP, -0.07 for PFBCSP and +0.14 for
639	PTFBCSP, within the bounds of 2.12, 1.82 and 3.08, and so does every seed. Single subjects change by up to 6.1 points. For Subject 9, CSP
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise.md; cat executed/peterson-2020/result.json; grep -n -A45 "^verifications" attempts/adams-2017-01.yaml; python3 -c "
import json
nb=json.load(open('executed/peterson-2020/reproduce_peterson_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f'##### {i} {c[\"metadata\"].get(\"tags\")}')
    for o in c['outputs']:
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(''.join(t))
" > $TMPDIR/out1.txt; wc $TMPDIR/out1.txt; grep -n -A40 "round\b\|verifications" schemas/*.json | grep -n "verif\|agree\|response\|reviewed" | head -30
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,560p $TMPDIR/out1.txt; date -u
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbe45b31-0f8e-4660-8ccb-59d0170b5b30/tool-results/b96cxqgu9.txt

Preview (first 2KB):
 participant_id gender  age dominant hand
        sub-02      M   28             R
        sub-03      F   29             R
        sub-04      M   30             R
        sub-05      M   29             R
        sub-06      M   30             R
        sub-07      F   20             R
        sub-08      M   25             R
        sub-09      F   28             R
        sub-10      F   22             R
        sub-12      M   20             R

mean age 26.1, SD 4.0; paper, for 12 subjects: 25.9, 3.7

##### 5 ['sanity', 'finding-released-epochs-unfiltered']
Distinct file checksums: 50 of 50
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 395,525p schemas/attempt.schema.json; grep -n "def \|venv\|uv" tools/entry.py | head -80; nproc; free -g | head -2; git status --short | head
```

```
}
          }
        ]
      }
    },
    "verifications": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "by",
          "results"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 110,400p $TMPDIR/out1.txt
```

```
sub-02 run-1: 40 cues, last at 433 s of 447 s
sub-02 run-2: 40 cues, last at 424 s of 437 s
sub-02 run-3: 30 cues, last at 330 s of 339 s
sub-02 run-4: 40 cues, last at 417 s of 431 s

##### 11 ['finding-no-kviq-no-emg']
participants.tsv columns: ['participant_id', 'gender', 'age', 'dominant hand']

top-level files that name KVIQ: none
files that name EMG: none

channel types: ['EEG']

##### 12 ['finding-events-and-filters']
events.tsv files: 0
levels in task-MIvsRest_events.json: {'7': 'MI (in raw edf file as OVTK_GDF_Right)', '9': 'Rest (in raw edf file as OVTK_GDF_Tongue)'}
annotation names: ['OVTK_GDF_Correct', 'OVTK_GDF_Cross_On_Screen', 'OVTK_GDF_End_Of_Session', 'OVTK_GDF_End_Of_Trial', 'OVTK_GDF_Feedback_Continuous', 'OVTK_GDF_Incorrect', 'OVTK_GDF_Right', 'OVTK_GDF_Start_Of_Trial', 'OVTK_GDF_Tongue', 'OVTK_StimulationId_BaselineStart', 'OVTK_StimulationId_BaselineStop', 'OVTK_StimulationId_Beep', 'OVTK_StimulationId_ExperimentStart', 'OVTK_StimulationId_ExperimentStop', 'OVTK_StimulationId_Train']

SoftwareFilters in the sidecar: n/a
README: During acquisition, the EEG signals were filtered between 0.5 and 45 Hz with a 3rd order Butterworth bandpass-filter.
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,560p $TMPDIR/out1.txt; uv venv -q $TMPDIR/v --python 3.13 && uv pip install -q --python $TMPDIR/v/bin/python -r entries/peterson-2020/requirements.lock.txt && echo ok
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl; cd dl; for u in "https://sites.google.com/site/fabienlotte/code-and-softwares/rcsp-toolbox" "https://ri.conicet.gov.ar/handle/11336/108838" "https://api.unpaywall.org/v2/10.1088/1741-2552/aaf046?email=[removed: an e-mail address]" "https://api.openalex.org/works/doi:10.1088/1741-2552/aaf046" "https://api.datacite.org/dois?query=vpeterson" "https://raw.githubusercontent.com/vpeterson/gsda/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9/README.md"; do echo "== $u"; curl -sL -m 40 -o f -w '%{http_code} %{content_type} %{size_download}\n' "$u"; head -c 700 f | tr -d '\n'; echo; done; grep -n -i "datacite\|rcsp\|11336\|zenodo" transcripts/peterson-2020/{author,claims,verifier-1}.md | cut -c1-260 | head -50
```

```
mean: {'CSP var': 81.2, 'CSP log': 82.8, 'PFBCSP var': 87.7, 'PFBCSP log': 89.0, 'PTFBCSP var': 91.6, 'PTFBCSP log': 97.0}

##### 39 None
CSP plotted: [76.9, 68.6, 80.6, 85.8, 77.2, 74.2, 64.9, 89.9, 60.1, 77.7, 75.6]
PFBCSP plotted: [77.3, 69.9, 80.1, 86.2, 73.6, 80.4, 66.4, 87.2, 57.1, 78.2, 75.6]
PTFBCSP plotted: [75.7, 85.3, 68.9, 80.8, 75.4, 74.2, 53.9, 90.1, 65.2, 71.2, 74.1]

<Figure size 1100x360 with 1 Axes>
##### 42 ['claim:fig9-time-frequency-improves']
                    O1         O6           O3     O5   CSP  PFBCSP  PTFBCSP  PTFBCSP - CSP  min seeds  max seeds  subjects up
cut-filter, zero-phase stratified     variance GSDA a 75.59   75.65    74.07          -1.52      -1.72      -1.38            3
cut-filter, zero-phase stratified     variance GSDA b 75.59   74.59    73.34          -2.25      -3.07      -2.25            3
cut-filter, zero-phase stratified log variance GSDA a 77.46   77.21    78.61           1.15       0.08       1.15            7
cut-filter, zero-phase stratified log variance GSDA b 77.46   77.21    77.23          -0.23      -1.15      -0.23            6
cut-filter, zero-phase     random     variance GSDA a 76.28   75.48    74.55          -1.73      -2.14      -1.37            4
cut-filter, zero-phase     random     variance GSDA b 76.28   74.42    72.84          -3.44      -3.56      -2.78            3
cut-filter, zero-phase     random log variance GSDA a 77.95   77.37    78.03           0.07       0.07       0.68            4
cut-filter, zero-phase     random log variance GSDA b 77.95   77.14    76.62          -1.33      -1.33      -0.67            3
   cut-filter, forward stratified     variance GSDA a 75.32   75.63    74.83          -0.48      -1.11      -0.48            4
   cut-filter, forward stratified     variance GSDA b 75.32   74.11    73.66          -1.66      -2.19      -1.66            3
[... 142 more lines not kept]
```

```
== https://sites.google.com/site/fabienlotte/code-and-softwares/rcsp-toolbox
404 text/html; charset=utf-8 114669
<!DOCTYPE html><html lang="en-US" itemscope itemtype="http://schema.org/WebPage"><head><script nonce="gAH_9a1CZOLd-SeLmnZhVw">window['ppConfig'] = {productName: '6b8ce7c01e3dacd3d2c7a8cd322ff979', deleteIsEnforced:  false , sealIsEnforced:  false , heartbeatRate:  0.5 , periodicReportingRateMillis:  60000.0 , disableAllReporting:  false };(function(){'use strict';function k(a){var b=0;return function(){return b<a.length?{done:!1,value:a[b++]}:{done:!0}}}function l(a){var b=typeof Symbol!="undefined"&&Symbol.iterator&&a[Symbol.iterator];if(b)return b.call(a);if(typeof a.length=="number")return{next:k(a)};throw Error(String(a)+" is not an iterable or ArrayLike");}function m(a,b){var c;b&&!b.do
== https://ri.conicet.gov.ar/handle/11336/108838
200 text/html; charset=utf-8 1227
<!DOCTYPE html><html data-beasties-container><head>  <meta charset="UTF-8">  <base href="/">  <title>DSpace</title>  <meta name="viewport" content="width=device-width,minimum-scale=1">  <meta http-equiv="cache-control" content="no-store"><style>@media screen and (-webkit-min-device-pixel-ratio:0){}</style><link rel="stylesheet" href="/res/styles.39be4579664c3a48.css" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="/res/styles.39be4579664c3a48.css"></noscript><script id="hashed-file-mapping" type="application/json">{"assets/config.json":"/res/assets/config.f76c44c49916c3cb7bc6cd4193681118.json","dspace-theme.css":"/res/dspace-theme.8d235edbf278879aa4712
== https://api.unpaywall.org/v2/10.1088/1741-2552/aaf046?email=[removed: an e-mail address]
200 application/json 3515
{"best_oa_location":{"endpoint_id":"lgc82j9sgncqlccpuv8n","evidence":"deprecated","host_type":"repository","is_best":true,"license":"cc-by-nc-sa","oa_date":"2019-01-09","pmh_id":"oai:ri.conicet.gov.ar:11336/108838","repository_institution":"Consejo Nacional de Investigaciones Cient\u00edficas y T
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
R=$PWD; mkdir -p $TMPDIR/dev $TMPDIR/dl; cp entries/peterson-2020/mibci.py $TMPDIR/dev/
sed -n 395,432p transcripts/peterson-2020/claims.md | cut -c1-1200
sed -n 440,470p transcripts/peterson-2020/claims.md | cut -c1-1500
sed -n 1750,1776p transcripts/peterson-2020/author.md | cut -c1-600
```

````
```bash
cd "$TMPDIR/code"; for t in 1 2; do curl -sL -m 15 https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/HEAD/README.md | head -60 | grep -v Varnish; done; curl -s -m 20 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1088/1741-2552/aaf046&format=json&resultType=core" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('isOpenAccess'),r.get('abstractText'))"; curl -s -m 20 "https://api.openalex.org/works/doi:10.1088/1741-2552/aaf046" | python3 -c "
import json,sys
for l in json.load(sys.stdin)['locations']: print(l['landing_page_url'],l['pdf_url'],l['is_oa'])"
```

Result: the fetched text is not kept.

**Agent**

Reference [26], which the paper follows for PTFBCSP, has an open repository copy. I'll read its method section along with the toolbox code.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; (cd dl; Z=0B93wwoGtlGkmazNiaE9hanlRQk0; for f in CSP_Algorithms/CSP/learnCSP.m CSP_Algorithms/extractCSPFeatures.m LDA_Classification/LDA_Train.m; do echo "== $f"; unzip -p $Z RCSP_Toolbox_GPL/$f; done; unzip -p $Z RCSP_Toolbox_GPL/Evaluations/evaluateRCSPAlgo.m | head -120)
curl -sL -m 40 http://hdl.handle.net/11336/108838 > h.html; wc -c h.html; grep -oE '[^"]*bitstream[^"]*' h.html | sort -u | head
```
[... 75 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > prof.py <<'E'
import os
for n in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
import time,pickle,numpy as np, mibci as m
t=time.time(); F=m.list_files(); R=m.load_recordings(F); print("load",time.time()-t)
pickle.dump(R,open("rec.pkl","wb"))
x,y=m.epochs(R,"03"); t=time.time(); P=m.prepare(x,0); print("prep",time.time()-t)
fold=m.folds(y,np.random.default_rng(1),True); tr=fold[0]!=0
m.bank_features(*P["bank"],y,tr); t=time.time(); v=m.bank_features(*P["bank"],y,tr); print("features ms",1e3*(time.time()-t))
for o3 in (0,1):
    f=np.log(v) if o3 else v.copy()
    for s in (0,1):
        m.gsda(f,y,tr,s); t=time.time(); [m.gsda(f,y,tr,s) for _ in range(5)]; print("gsda",o3,s,"ms",200*(time.time()-t))
E
timeout 170 $TMPDIR/v/bin/python prof.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl; B=https://ri.conicet.gov.ar/server/api
(curl -sL -m 30 "$B/pid/find?id=11336/108838" -H 'Accept: application/json' | head -c 1500; echo) &
for q in 'creators.name:Peterson AND titles.title:"motor imagery"' '"Ant Neuro" AND "motor imagery"' '"motor imagery" AND EEG AND Spies'; do (curl -s -m 40 -G https://api.datacite.org/dois --data-urlencode "query=$q" --data-urlencode "page[size]=10" -o "dc_$(echo $q|md5sum|cut -c1-5)" -w "datacite %{http_code} $q\n") & done
for q in '"Peterson" "motor imagery"' '"Ant Neuro" "motor imagery"'; do (curl -s -m 40 -G https://zenodo.org/api/records --data-urlencode "q=$q" -d size=10 -o "z_$(echo $q|md5sum|cut -c1-5)" -w "zenodo %{http_code} $q\n") & done
wait; for f in dc_* z_*; do echo "== $f"; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]))
if 'data' in d: print(d['meta']['total']); [print(' ',r['id'],r['attributes']['titles'][0]['title'][:100]) for r in d['data']]
elif 'hits' in d: print(d['hits']['total']); [print(' ',r.get('doi'),r['metadata']['title'][:100]) for r in d['hits']['hits']]
else: print(str(d)[:200])" $f; done
```

```
load 3.7919836044311523
prep 1.4659559726715088
features ms 10.624408721923828
gsda 0 0 ms 7.623577117919922
gsda 0 1 ms 1.544046401977539
gsda 1 0 ms 8.855867385864258
gsda 1 1 ms 1.5818595886230469
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; G=https://raw.githubusercontent.com/vpeterson/gsda/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9
curl -s "https://api.github.com/repos/vpeterson/gsda/git/trees/ff7c693298c6fa6d40e13fe126e57e0cf6924fc9?recursive=1" -o tree.json &
(mkdir -p rcsp; curl -sL -m 50 -o rcsp/t.zip "https://drive.usercontent.google.com/download?id=0B93wwoGtlGkmazNiaE9hanlRQk0&export=download&confirm=t" -w 'drive %{http_code} %{size_download}\n'; file rcsp/t.zip) &
wait
P=$(python3 -I -c "
import json
for t in json.load(open('tree.json'))['tree']:
    if 'BasicLDA' in t['path'] or 'Example' in t['path']: print(t['path'])"); echo "$P"
for p in $P; do echo "== $p"; curl -s "$G/$p"; done
if unzip -l rcsp/t.zip >/dev/null 2>&1; then for f in CSP_Algorithms/extractCSPFeatures.m CSP_Algorithms/CSP/learnCSP.m LDA_Classification/LDA_Train.m; do echo "== $f"; unzip -p rcsp/t.zip RCSP_Toolbox_GPL/$f; done; unzip -p rcsp/t.zip RCSP_Toolbox_GPL/Evaluations/evaluateRCSPAlgo.m | grep -n -i "nbFilterPairs\|butter\|LDA"; fi
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > epo.py <<'E'
import pickle,numpy as np, mibci as m
from concurrent.futures import ThreadPoolExecutor
R=pickle.load(open("rec.pkl","rb"))
def f(s):
    n,xr,yr=m.released_epochs(s); x,y=m.epochs(R,s,noisy=True)
    d=np.abs(x-xr); return s,xr.shape,x.shape,xr.dtype,float(np.abs(x).max()),float(d.max()),float((d.max((0,2))).max()), R[s,1]["channels"]
for r in ThreadPoolExecutor(3).map(f,m.SUBJECTS): print(r)
E
cat > emg.py <<'E'
import pickle,numpy as np, mibci as m
R=pickle.load(open("rec.pkl","rb")); E=m.load_emg(m.SUBJECTS+["13"]); pickle.dump(E,open("emg.pkl","wb"))
def lagcurve(s,lags):
    on,lab=m.cues(R[s,0]); env=m.emg_envelope(m.emg_filtered(E[s,0])); z=np.log(np.clip(env,1e-3,None)); z=(z-z.mean(0))/z.std(0); 
    c=np.vstack([np.zeros(2),np.cumsum(z,0)]); out=[]
    for L in lags:
        a=np.round((on+L)*200).astype(int); ok=(a>=0)&(a+800<=len(z))
        v=np.full((len(on),2),np.nan); v[ok]=(c[a[ok]+800]-c[a[ok]])/800
        out.append(np.nanmean(v[lab==1],0)-np.nanmean(v[lab==0],0) if (ok&(lab==1)).sum()>=4 and (ok&(lab==0)).sum()>=4 else [np.nan]*2)
    return np.array(out), len(env)/200, R[s,0]["x"].shape[1]/125
lags=np.arange(-20,20.01,.1)
for s in m.SUBJECTS:
    c,le,lx=lagcurve(s,lags); k=np.nanargmax(c,0); z=np.argmin(abs(lags))
    print(s,"dur emg %.0f eeg %.0f"%(le,lx),"best lag",lags[k].round(1),"contrast",c[k,[0,1]].round(2),"at 0",c[z].round(2), "95pct null-ish", np.nanpercentile(c,95,0).round(2))
E
P=$TMPDIR/v/bin/python; $P epo.py & $P emg.py & wait
```

```
('02', (150, 15, 501), (150, 15, 501), dtype('<f8'), 711.5494287937745, 0.07058135393003795, 0.07058135393003795, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('03', (160, 15, 501), (160, 15, 501), dtype('<f8'), 215.06630904097048, 0.021469807905560856, 0.021469807905560856, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('04', (160, 15, 501), (160, 15, 501), dtype('<f8'), 1486.0891286640724, 257.34823078709337, 257.34823078709337, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('05', (160, 15, 501), (160, 15, 501), dtype('<f8'), 601.176870069429, 37.53093781321345, 37.53093781321345, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('06', (160, 15, 501), (160, 15, 501), dtype('<f8'), 231.35086925764858, 185.8890317563356, 185.8890317563356, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('07', (160, 15, 501), (160, 15, 501), dtype('<f8'), 185.12072629129477, 50.10627929935408, 50.10627929935408, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('08', (160, 15, 501), (160, 15, 501), dtype('<f8'), 315.0028541939421, 0.021568379147794303, 0.021568379147794303, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('09', (160, 15, 501), (160, 15, 501), dtype('<f8'), 195.8263195223926, 127.65511858418151, 127.65511858418151, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('10', (160, 15, 501), (160, 15, 501), dtype('<f8'), 450.5813158922715, 299.1715566426543, 299.1715566426543, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', 'F4', 'Fz', 'T5', 'T3', 'F7', 'P3', 'C3', 'F3'])
('12', (160, 15, 501), (160, 15, 501), dtype('<f8'), 411.28923378347446, 0.06414035814910335, 0.06414035814910335, ['Pz', 'Cz', 'T6', 'T4', 'F8', 'P4', 'C4', '
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > epo2.py <<'E'
import pickle,numpy as np, mibci as m
from concurrent.futures import ThreadPoolExecutor
R=pickle.load(open("rec.pkl","rb"))
def f(s):
    n,xr,yr=m.released_epochs(s); x,y=m.epochs(R,s,noisy=True)
    d=np.abs(x-xr).max((1,2)); bad=np.flatnonzero(d>0.1); out=[]
    on=np.concatenate([m.cues(R[s,r])[0] for r in range(1,5)])
    for t in bad:
        best=[]
        for k in (-1,1):
            a,b=(x[t][:,1:],xr[t][:,:-1]) if k==1 else (x[t][:,:-1],xr[t][:,1:]); best.append(round(float(np.abs(a-b).max()),3))
        out.append((int(t),round(float(d[t]),1),best,round(float(on[t]*125)%1,4)))
    return s,"max diff other trials",round(float(np.delete(d,bad).max()),3),out
for r in ThreadPoolExecutor(3).map(f,m.SUBJECTS): print(r)
E
cat > emg2.py <<'E'
import pickle,numpy as np, mibci as m
R=pickle.load(open("rec.pkl","rb")); E=pickle.load(open("emg.pkl","rb"))
lags=np.arange(-20,20.01,.5)
for s in m.SUBJECTS:
    lim=m.emg_limit(E[s,0]); fl=np.zeros((len(lags),2)); mx=0; tot=0; dur=[]
    for r in range(1,5):
        env=m.emg_envelope(m.emg_filtered(E[s,r])); on=m.cues(R[s,r])[0]; dur.append((round(len(env)/200),round(R[s,r]["x"].shape[1]/125)))
        for i,L in enumerate(lags):
            n=m.active_windows(env,lim,on[on+L>0.5]+L); fl[i]+=(n>=50).sum(0); mx=max(mx,np.nanmax(n)); tot=len(on)
    print(s,"max flagged trials any lag, ch1 ch2",fl.max(0),"most windows",mx,"durations emg,eeg",dur)
E
P=$TMPDIR/v/bin/python; $P epo2.py & $P emg2.py & (cd $TMPDIR/dl; for u in "https://drive.google.com/uc?export=download&id=0B93wwoGtlGkmazNiaE9hanlRQk0" "https://docs.google.com/uc?export=download&confirm=t&id=0B93wwoGtlGkmazNiaE9hanlRQk0"; do curl -sL -m 40 -o rcsp/u -w 'drive %{http_code} %{size_download} %{content_type}\n' "$u"; file rcsp/u; done; grep -o '<title>[^<]*' rcsp/t.zip | head -3) & wait
```

```
drive 200 919634 text/html; charset=utf-8
rcsp/u: HTML document, ASCII text, with very long lines (65536), with no line terminators
drive 200 919759 text/html; charset=utf-8
rcsp/u: HTML document, ASCII text, with very long lines (65536), with no line terminators
<title>Google Drive: Sign-in
('02', 'max diff other trials', 0.071, [])
('03', 'max diff other trials', 0.021, [])
('04', 'max diff other trials', 0.037, [(51, 65.3, [58.405, 0.035], 0.4875), (91, 233.6, [168.809, 0.037], 0.4875), (110, 230.4, [170.852, 0.037], 0.5), (120, 0.3, [254.729, 254.945], 0.25), (121, 0.3, [263.065, 263.327], 0.5125), (122, 0.3, [400.427, 400.593], 0.875), (123, 0.3, [363.291, 363.537], 0.975), (124, 0.3, [265.64, 265.383], 0.2125), (125, 0.3, [263.834, 263.986], 0.2375), (126, 0.3, [265.068, 265.364], 0.6875), (127, 0.3, [270.516, 270.247], 0.3625), (128, 0.3, [264.468, 264.207], 0.3625), (129, 0.3, [268.33, 268.095], 0.4875), (130, 0.3, [268.464, 268.213], 0.1), (131, 0.3, [261.217, 261.478], 0.9125), (132, 0.3, [263.947, 263.671], 0.6625), (133, 0.3, [263.921, 263.708], 0.075), (134, 0.3, [262.984, 263.093], 0.2125), (135, 0.3, [260.853, 260.65], 0.75), (136, 0.3, [256.489, 256.261], 0.7375), (137, 0.3, [319.38, 319.663], 0.6125), (138, 0.3, [289.65, 289.809], 0.2625), (139, 0.3, [262.742, 262.524], 0.0875), (140, 0.3, [318.538, 318.824], 0.0375), (141, 257.3, [176.207, 0.343], 0.4875), (142, 0.3, [261.149, 261.0], 0.3), (143, 0.3, [260.795, 260.647], 0.0875), (144, 0.3, [300.466, 300.371], 0.9625), (145, 0.3, [255.265, 254.994], 0.8875), (146, 0.3, [298.769, 298.576], 0.9375), (147, 0.3, [265.774, 265.713], 0.425), (148, 0.3, [259.406, 259.484], 0.6625), (149, 0.3, [274.608, 274.729], 0.2875), (150, 0.3, [318.53, 318.841], 0.775), (151, 0.3, [303.684, 303.764], 0.6125), (152, 0.3, [312.942, 313.18], 0.1125), (153, 0.3, [262.933, 262.787], 0.3625), (154, 0.3, [251.626, 252.027], 0.4), (155, 0.3, [256.56, 256.364], 0.2375), (156, 0.3, [255.731, 255.571], 0.2125), (157, 0.3, [253.
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch_helper.py <<'E'
import sys
p="entries/peterson-2020/mibci.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""- The 0-based first sample of an epoch is round(onset x 125). This reproduces, sample for sample,
  the 4-s epochs the authors released (Database-MIOpenBCI); the notebook shows it.
""","""- The 0-based first sample of an epoch is round(onset x 125). The 4-s epochs the authors released
  (Database-MIOpenBCI) start at the same sample in most trials and one sample away in some whose cue
  falls near the middle between two samples; the notebook counts them.
""")
r("""- 8 to 30 Hz 5th order Butterworth, 3 pairs of CSP filters: M4, O2 (a).
""","""- 8 to 30 Hz 5th order Butterworth, 3 pairs of CSP filters: M4, O2 (a). Three filters in all, the
  other sense of "The number of spatial filters in CSP was set to 3" (MI detection performance,
  paragraph 3), is run as a variant under three choices of which three (cv_csp, assumed choices).
""")
r("""def cv_csp(norm, var, y, fold, filters_on_all=False):
    \"\"\"Accuracy per repetition and fold for CSP with 3 pairs and LDA, for both features of O3
    (variance, log variance). filters_on_all learns""","""def cv_csp(norm, var, y, fold, filters_on_all=False, choice=0):
    \"\"\"Accuracy per repetition and fold for CSP and LDA, for both features of O3 (variance, log
    variance). choice 0 is 3 pairs of filters, O2 (a). The others are three filters in all: 1 is two
    from the imagery end and one from the rest end, 2 is one and two, 3 is the three whose eigenvalue
    is furthest from 0.5. filters_on_all learns""")
r("""        w, _ = csp(norm, y, train | filters_on_all)
        p = w.shape[0]
        keep = np.array([0, 1, 2, p - 3, p - 2, p - 1])
""","""        w, lam = csp(norm, y, train | filters_on_all)
        p = w.shape[0]
        if choice == 0:
            keep = np.array([0, 1, 2, p - 3, p - 2, p - 1])
        elif choice == 1:
            keep = np.array([0, 1, p - 1])
        elif choice == 2:
            keep = np.array([0, p - 2, p - 1])
        else:
            keep = np.argsort(-np.abs(lam - 0.5))[:3]
""")
r("""    (sqrt(n0/n1), -sqrt(n1/n0)), so one call of BestBeta gives the converged solution.\"\"\"""","""    (sqrt(n0/n1), -sqrt(n1/n0)), so one call of BestBeta gives the converged solution. The LDA on the
    projection is BasicLDA.m (C3): pooled covariance divided by the number of trials, and priors
    from the class counts.\"\"\"""")
r("""    m1, m0 = score[tr][yt == 1].mean(), score[tr][yt == 0].mean()
    return beta, (score - (m1 + m0) / 2) * np.sign(m1 - m0)
""","""    s1, s0 = score[tr][yt == 1], score[tr][yt == 0]
    m1, m0 = s1.mean(), s0.mean()
    pooled = (np.sum((s1 - m1) ** 2) + np.sum((s0 - m0) ** 2)) / (n1 + n0)
    return beta, (score - (m1 + m0) / 2) * (m1 - m0) / pooled + np.log(n1 / n0)
""")
r("""def active_windows(""","""def grasp_contrast(envelope, onsets, labels, lags):
    \"\"\"How much more EMG there is in the 4 s after imagery cues (grasps in RUN0) than after rest cues, when
    the cues are moved by each lag in seconds. In SD of the log envelope, averaged over the two channels;
    nan where fewer than 4 trials of either kind lie inside the recording.\"\"\"
    z = np.log(np.clip(envelope, 1e-3, None))
    total = np.vstack([np.zeros(2), np.cumsum((z - z.mean(0)) / z.std(0), axis=0)])
    n, out = 4 * FS_EMG, np.full(len(lags), np.nan)
    for i, lag in enumerate(lags):
        a = np.round((onsets + lag) * FS_EMG).astype(int)
        ok = (a >= 0) & (a + n < len(total))
        if min((ok & (labels == 1)).sum(), (ok & (labels == 0)).sum()) >= 4:
            level = np.full(len(a), np.nan)
            level[ok] = ((total[a[ok] + n] - total[a[ok]]) / n).mean(1)
            out[i] = np.nanmean(level[labels == 1]) - np.nanmean(level[labels == 0])
    return out


def active_windows(""")
r("""        if i + n <= len(envelope):""","""        if 0 <= i and i + n <= len(envelope):""")
r("""trials that run past the end are nan.""","""trials that run past an end are nan.""")
open(p,"w").write(s)
E
python3 $TMPDIR/dev/patch_helper.py && cp entries/peterson-2020/mibci.py $TMPDIR/dev/
cd $TMPDIR/dev; cat > t1.py <<'E'
import os
for n in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
import pickle,time,numpy as np, mibci as m
from concurrent.futures import ThreadPoolExecutor
R=pickle.load(open("rec.pkl","rb")); SH=(0,1000,2000,3000,4000)
def folds(claim,Y):
    out={}
    for sh in SH:
        g=np.random.default_rng(m.seed(claim,sh))
        for s in m.SUBJECTS:
            for o6 in (0,1): out[sh,s,o6]=m.folds(Y[s],g,o6==0)
    return out
for noisy in (False,True):
    X={s:m.epochs(R,s,noisy=noisy) for s in m.SUBJECTS}; Y={s:X[s][1] for s in X}
    P={(s,o):m.covariances(X[s][0],8,30,[.5],o) for s in m.SUBJECTS for o in range(4)}
    F=folds("fig9-csp-accuracy",Y); t=time.time()
    A=np.array([[[[[m.cv_csp(P[s,o][0][0],P[s,o][1][0],Y[s],F[sh,s,o6],False,ch).mean((1,2)) for o6 in (0,1)] for o in range(4)] for s in m.SUBJECTS] for sh in SH] for ch in range(4)])*100
    print("noisy" if noisy else "clean",time.time()-t)
    for ch in range(4):
        me=A[ch].mean(1); print(ch,"claim seed %.2f-%.2f"%(me[0].min(),me[0].max()),"adopted",me[:,0,0,0].round(2),"in tol per seed",(abs(me-73.15)<=2.12).reshape(5,-1).sum(1),"sub10 %.2f-%.2f"%(A[ch][0,8].min(),A[ch][0,8].max()),"adopted",A[ch][:,8,0,0,0].round(2),"below per seed",(A[ch][:,8]<56.25).reshape(5,-1).sum(1))
E
$TMPDIR/v/bin/python t1.py; date -u
```

**Agent calls Bash**

```bash
sed -n 85,130p paper/*.txt | cut -c1-1800; grep -n "\[28\]\|unfiltered\|noisy" paper/*.txt | cut -c1-900 | tail -5
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/t1.py", line 17, in <module>
    A=np.array([[[[[m.cv_csp(P[s,o][0][0],P[s,o][1][0],Y[s],F[sh,s,o6],False,ch).mean((1,2)) for o6 in (0,1)] for o in range(4)] for s in m.SUBJECTS] for sh in SH] for ch in range(4)])*100
                    ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 441, in _compile_for_args
    raise e
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 374, in _compile_for_args
    return_val = self.compile(tuple(argtypes))
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 919, in compile
    cres = self._compiler.compile(args, return_type)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 80, in compile
    status, retval = self._compile_cached(args, return_type)
                     ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 94, in _compile_cached
    retval = self._compile_core(args, return_type)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 107, in _compile_core
    cres = compiler.compile_extra(self.targetdescr.typing_context,
                                  self.targetdescr.target_context,
    ...<2 lines>...
                                  flags=flags, locals=self.locals,
[... 55 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/p2.py <<'E'
p="entries/peterson-2020/mibci.py"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""        if choice == 0:
            keep = np.array([0, 1, 2, p - 3, p - 2, p - 1])
        elif choice == 1:
            keep = np.array([0, 1, p - 1])
        elif choice == 2:
            keep = np.array([0, p - 2, p - 1])
        else:
            keep = np.argsort(-np.abs(lam - 0.5))[:3]
        v = projected_variance(w[keep], var)
""","""        v = projected_variance(w[kept_filters(lam, choice)], var)
""")
r("""        w, lam = csp(norm, y, train | filters_on_all)
        p = w.shape[0]
""","""        w, lam = csp(norm, y, train | filters_on_all)
""")
r("""@nb.njit(parallel=True, cache=True)
def cv_csp(""","""@nb.njit(cache=True)
def kept_filters(lam, choice):
    \"\"\"Which CSP filters give the features, from the eigenvalues in descending order (see cv_csp).\"\"\"
    order = np.arange(len(lam))
    if choice == 0:
        return np.concatenate((order[:3], order[-3:]))
    if choice < 3:
        return np.concatenate((order[:3 - choice], order[-choice:]))
    return np.argsort(-np.abs(lam - 0.5))[:3]


@nb.njit(parallel=True, cache=True)
def cv_csp(""")
open(p,"w").write(s)
E
python3 $TMPDIR/dev/p2.py && cp entries/peterson-2020/mibci.py $TMPDIR/dev/
cd $TMPDIR/dev; cat > t2.py <<'E'
import pickle,numpy as np, mibci as m
R=pickle.load(open("rec.pkl","rb")); E=pickle.load(open("emg.pkl","rb"))
lam=np.linspace(.9,.2,15); print([m.kept_filters(lam,c).tolist() for c in range(4)])
lags=np.arange(-20,20.05,.1)
for s in m.SUBJECTS:
    on,lab=m.cues(R[s,0]); env=m.emg_envelope(m.emg_filtered(E[s,0])); c=m.grasp_contrast(env,on,lab,lags); k=np.nanargmax(c); near=abs(lags)<=2
    act=m.active_windows(env,m.emg_limit(E[s,0]),on+lags[k])[lab==1].max(1)
    print(s,"at0 %.2f"%c[np.argmin(abs(lags))],"best %.1f %.2f"%(lags[k],c[k]),"best outside 2 s of it %.2f"%np.nanmax(np.where(abs(lags-lags[k])>3,c,np.nan)),"flagged at best",int((act>=50).sum()),len(act),act)
E
$TMPDIR/v/bin/python t2.py & $TMPDIR/v/bin/python t1.py & wait; date -u
```

```
[[0, 1, 2, 12, 13, 14], [0, 1, 14], [0, 13, 14], [0, 1, 2]]
02 at0 0.53 best 0.8 0.67 best outside 2 s of it 0.17 flagged at best 0 5 [49. 28. 19. 31. 29.]
03 at0 0.30 best 2.0 0.46 best outside 2 s of it 0.22 flagged at best 1 5 [24. 34. 38. 42. 53.]
04 at0 0.68 best 0.8 0.78 best outside 2 s of it 0.65 flagged at best 1 5 [14. 16. 43. 32. 51.]
05 at0 1.61 best 1.0 1.97 best outside 2 s of it 0.68 flagged at best 5 5 [98. 94. 94. 94. 86.]
06 at0 1.14 best 0.8 1.38 best outside 2 s of it 0.55 flagged at best 5 5 [77. 78. 67. 68. 77.]
07 at0 1.50 best 0.7 1.72 best outside 2 s of it 0.73 flagged at best 5 5 [ 95.  96. 100.  99.  96.]
08 at0 1.28 best 0.7 1.55 best outside 2 s of it 0.45 flagged at best 5 5 [60. 66. 70. 67. 61.]
09 at0 0.05 best -14.0 1.25 best outside 2 s of it 0.44 flagged at best 0 5 [ 0.  5. 10. 28. 12.]
10 at0 1.34 best 0.3 1.38 best outside 2 s of it 0.46 flagged at best 5 5 [70. 70. 60. 59. 62.]
12 at0 1.68 best 0.5 1.80 best outside 2 s of it 0.49 flagged at best 4 5 [70. 65. 60. 51. 46.]
clean 27.523212671279907
0 claim seed 75.32-77.95 adopted [75.59 75.82 75.76 76.1  75.83] in tol per seed [0 0 2 0 0] sub10 57.50-60.94 adopted [60.06 60.12 57.63 58.   59.06] below per seed [0 0 0 0 1]
1 claim seed 74.05-76.18 adopted [74.51 74.47 74.46 74.31 74.3 ] in tol per seed [ 8 10 10 11  9] sub10 53.37-58.88 adopted [58.5  58.81 58.63 58.13 58.5 ] below per seed [10  9  8 10 10]
2 claim seed 73.80-76.40 adopted [74.91 75.   75.41 75.11 75.41] in tol per seed [ 8 10  8  9  6] sub10 52.25-59.25 adopted [58.13 58.81 58.69 59.13 57.81] below per seed [ 8  9 12 10  8]
3 claim seed 73.59-75.30 adopted [73.76 73.88 74.07 73.63 74.12] in tol per seed [15 14 14 16 14] sub10 52.00-57.63 adopted [55.62 55.5  54.87 54.37 55.62] below per seed [12 15 11 16 16]
noisy 13.407130479812622
0 claim seed 74.73-77.97 adopted [75.59 75.5  75.35 75.86 75.26] in tol per seed [2 4 4 1 3] sub10 53.00-60.81 adopted [55.94 54.94 53.56 54.69 55.31] below per seed [6 6 6 6 6]
1 c
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > sp.py <<'E'
import os
for n in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"): os.environ[n]="1"
import pickle,time,numpy as np, numba as nb, mibci as m
R=pickle.load(open("rec.pkl","rb")); x,y=m.epochs(R,"03"); norm,var=m.prepare(x,0)["bank"]
tr=np.arange(160)%10!=0
@nb.njit(cache=True, fastmath={"reassoc","contract","nsz"})
def pv(w,var):
    n,p=var.shape[0],w.shape[1]; out=np.empty((n,w.shape[0]))
    for f in range(w.shape[0]):
        a=w[f]
        for t in range(n):
            tot=0.0
            for i in range(p):
                s=0.0; row=var[t,i]
                for j in range(p): s+=row[j]*a[j]
                tot+=s*a[i]
            out[t,f]=tot
    return out
@nb.njit
def lp(n,w,var,new):
    q=0.0
    for _ in range(n):
        q+= (pv(w,var) if new else m.projected_variance(w,var))[0,0]
    return q
w,_=m.csp(norm[20],y,tr); w2=np.stack((w[0],w[-1]))
a,b=pv(w2,var[20]),m.projected_variance(w2,var[20]); print("rel diff",np.abs(a/b-1).max())
for new in (0,1):
    lp(1,w2,var[20],new); t=time.time(); lp(850,w2,var[20],new); print(new,"ms per fold",(time.time()-t)*100)
@nb.njit
def lc(n):
    for _ in range(n): m.csp(norm_g[20],y_g,tr_g)
f=nb.njit(lambda n,N,y,tr:[m.csp(N,y,tr)[1][0] for _ in range(n)]); f(1,norm[20],y,tr); t=time.time(); f(850,norm[20],y,tr); print("csp ms per fold",(time.time()-t)*100)
fold=m.folds(y,np.random.default_rng(0),True)
B=np.array([0,1]); a=lambda:m.cv_bank(norm,var,y,fold,17,1,np.array([1]),B,B)
a(); t=time.time(); a(); print("cv_bank s",time.time()-t)
E
timeout 170 $TMPDIR/v/bin/python sp.py
```

```
rel diff 7.993605777301127e-15
0 ms per fold 3.3413171768188477
1 ms per fold 1.1870861053466797
csp ms per fold 3.8953304290771484
cv_bank s 1.0025339126586914
Shell cwd was reset to
```

**Agent**

The faster projection agrees to within 1e-14, so I'm adopting it. Now the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nbedit.py <<'E'
import json
p="entries/peterson-2020/mibci.py"; s=open(p).read()
a=s.index("@nb.njit(cache=True)\ndef projected_variance"); b=s.index("@nb.njit(cache=True)\ndef lda_weights")
s=s[:a]+'''@nb.njit(cache=True, fastmath={"reassoc", "contract", "nsz"})  # lets loops vectorise
def projected_variance(w, var):
    """Variance of each trial projected on each filter, trials x filters."""
    trials, p = var.shape[0], w.shape[1]
    out = np.empty((trials, w.shape[0]))
    for f in range(w.shape[0]):
        a = w[f]
        for t in range(trials):
            total = 0.0
            for i in range(p):
                row, s = var[t, i], 0.0
                for j in range(p):
                    s += row[j] * a[j]
                total += s * a[i]
            out[t, f] = total
    return out


'''+s[b:]
s=s.rstrip("\n")+'''


def match_released(x, released):
    """Per trial, the largest absolute difference from the released epoch over all channels and samples, and the
    same after moving one of the two by one sample where that fits better."""
    here = np.abs(x - released).max((1, 2))
    moved = np.minimum(np.abs(x[..., 1:] - released[..., :-1]).max((1, 2)), np.abs(x[..., :-1] - released[..., 1:]).max((1, 2)))
    return here, np.minimum(here, moved)


def search(url, titles):
    """Titles a public search returns, or the error, printed as such, when it fails."""
    try:
        return titles(json.loads(fetch(url)))
    except (OSError, ValueError, KeyError) as error:
        return f"SEARCH FAILED: {error}"
'''
open(p,"w").write(s)

N="entries/peterson-2020/reproduce_peterson_2020.ipynb"
nb=json.load(open(N)); C=nb["cells"]
src=lambda i:"".join(C[i]["source"])
def put(i,t): C[i]["source"]=t.splitlines(keepends=True)
def r(i,a,b):
    t=src(i); assert t.count(a)==1,(i,t.count(a),a); put(i,t.replace(a,b))
import copy
def cell(kind,t,tags=None):
    c={"cell_type":kind,"id":None,"metadata":({"tags":tags} if tags else {}),"source":t.strip("\n").splitlines(keepends=True)}
    if kind=="code": c.update(outputs=[],execution_count=None)
    return c
new={}  # after which old index
# --- released epochs
r(5,"""    r = lambda a: np.median(""","""    here, best = m.match_released(x, x_rel)
    r = lambda a: np.median(""")
r(5,""""r C3, as recorded": round(r(x), 4),""",""""trials within 1 uV": int((here < 1).sum()),
            "one sample apart": int(((here >= 1) & (best < 1)).sum()), "largest difference (uV)": round(float(best.max()), 3), "r C3, as recorded": round(r(x), 4),""")
r(5,"""print("\\nReleased epochs against this dataset (median correlation over trials):")""","""print("\\nReleased epochs against this dataset. Differences are the largest over the 15 channels and 501 samples of a trial; the largest")
print("difference is over all trials, after moving by one sample those that are one sample apart. r is the median over trials.")""")
# --- EMG clock
new[19]=[cell("code","""
# How well the EMG clock fits the cues: move the cues of RUN0 from 20 s earlier to 20 s later and compare grasps with rest.
LAGS = np.arange(-200, 201) / 10
rows = []
for s in m.SUBJECTS:
    onsets, labels = m.cues(REC[s, 0])
    env = m.emg_envelope(m.emg_filtered(EMG[s, 0]))
    c = m.grasp_contrast(env, onsets, labels, LAGS)
    k = int(np.nanargmax(c))
    active = m.active_windows(env, m.emg_limit(EMG[s, 0]), onsets + LAGS[k])[labels == 1].max(1)
    rows.append({"subject": s, "EMG s": len(env) / m.FS_EMG, "EEG s": REC[s, 0]["x"].shape[1] / m.FS, "contrast at 0": c[200], "best lag s": LAGS[k],
                 "contrast there": c[k], "highest over 3 s away": np.nanmax(c[np.abs(LAGS - LAGS[k]) > 3]),
                 "grasps flagged there": int((active >= 50).sum()), "of": int((~np.isnan(active)).sum())})
print("RUN0, EMG after imagery cues minus after rest cues (SD of the log envelope), against the lag of the EMG clock:")
print(pd.DataFrame(rows).round(2).to_string(index=False))

# RUN1 to RUN4 hold no grasps to fit a lag to, so the count of contaminated trials is repeated for every lag.
lags = np.arange(-40, 41) / 2
rows = []
for s in m.SUBJECTS:
    limit, flagged = m.emg_limit(EMG[s, 0]), np.zeros(len(lags))
    for r in range(1, 5):
        env, onsets = m.emg_envelope(m.emg_filtered(EMG[s, r])), m.cues(REC[s, r])[0]
        flagged += [(m.active_windows(env, limit, onsets + lag) >= 50).any(1).sum() for lag in lags]
    rows.append({"subject": s, "contaminated trials at lag 0": int(flagged[40]), "most at any lag": int(flagged.max())})
print("\\nRUN1 to RUN4, contaminated trials (either channel) with the cues moved by -20 to 20 s:")
print(pd.DataFrame(rows).to_string(index=False))
""")]
# --- shared preparation
r(29,"""    PREP = {k: job.result() for k, job in jobs.items()}
""","""    PREP = {k: job.result() for k, job in jobs.items()}
    jobs = {(s, o): pool.submit(m.prepare, m.epochs(REC, s, noisy=True)[0], o) for s in m.SUBJECTS for o in range(4)}
    PREP_RAW = {k: job.result() for k, job in jobs.items()}  # the same from the signals as recorded, without the 1 to 40 Hz filter
""")
r(29,"""    mean = 100 * acc.mean((-1, -2)).mean(1)
    rows = []""","""    mean = 100 * acc.mean((-1, -2)).mean(1)
    nine = 100 * acc[:, m.SUBJECTS.index("10")].mean((-1, -2))
    rows = []""")
r(29,""""SD reps": a, "SD of mean": b, "SD subjects": c})""",""""SD reps": a, "SD of mean": b, "SD subjects": c,
                     "sub-10": nine[(0, *idx)], "sub-10 min": nine[(slice(None), *idx)].min(), "sub-10 max": nine[(slice(None), *idx)].max()})""")
r(29,"""def per_subject(acc, idx):""","""def in_tolerance(acc, value, tolerance):
    \"\"\"Readings within tolerance, per seed.\"\"\"
    return (np.abs(100 * acc.mean((-1, -2)).mean(1) - value) <= tolerance).reshape(len(SHIFTS), -1).sum(1).tolist()


def per_subject(acc, idx):""")
# --- CSP variants
new[31]=[cell("markdown","""
**Two variants outside the criterion.** They do not decide the outcome.

- Three filters in all. The paper says "The number of spatial filters in CSP was set to 3" (MI detection performance,
  paragraph 3). The claims file reads this as 3 pairs, O2 (a), and does not run three filters in all, because the text does
  not say which three. Three choices are run here, all assumed: two filters from the imagery end and one from the rest end, one and
  two, and the three with eigenvalues furthest from 0.5.
- Signals as recorded, without the 1 to 40 Hz filter of M2. The epochs the authors released are of this kind (see the data
  check), so the paper's accuracies may have been computed on them, though its text and GenerateData.m (C1) apply the filter.
"""),cell("code","""
started = time.time()
SIGNAL, THREE = ["filtered", "recorded"], ["3 pairs", "2 imagery, 1 rest", "1 imagery, 2 rest", "3 furthest"]
# seed, subject, signal, which filters, O1, O6, O3, repetition, fold; same folds as above
CSPV = np.array([[[[np.stack([[m.cv_csp(prep[s, o]["csp"][0][0], prep[s, o]["csp"][1][0], EPOCHS[s][1], FOLDS[shift, s, o6], False, choice)
                               for o6 in (0, 1)] for o in range(4)]) for choice in range(4)] for prep in (PREP, PREP_RAW)]
                  for s in m.SUBJECTS] for shift in SHIFTS])
print("Filtered signals and 3 pairs equal the criterion's run:", np.array_equal(CSPV[:, :, 0, 0], CSP))
report(CSPV, 73.15, 2.12, [SIGNAL, THREE, O1, O6, O3])
print("\\nBy signal and filters. In tolerance: readings of 16, per seed. Sub-10 below the MCAT of 56.25: readings of 16, per seed.")
for a, b in np.ndindex(2, 4):
    part = CSPV[:, :, a, b]
    v, nine = 100 * part.mean((-1, -2)).mean(1), 100 * part[:, m.SUBJECTS.index("10")].mean((-1, -2))
    print(f"  {SIGNAL[a]:8s} {THREE[b]:17s}: average {v[0].min():.2f} to {v[0].max():.2f}, adopted {v[0, 0, 0, 0]:.2f}, in tolerance {in_tolerance(part, 73.15, 2.12)}; "
          f"sub-10 {nine[0].min():.2f} to {nine[0].max():.2f}, adopted {nine[0, 0, 0, 0]:.2f}, below {(nine < MCAT['10']).reshape(5, -1).sum(1).tolist()}")
print(f"{time.time() - started:.0f} s")
""")]
# --- bank with recorded signals
r(34,"""def bank(claim, method):""","""def bank(claim, method, prep=PREP):""")
r(34,"m.cv_bank(*PREP[s, o]","m.cv_bank(*prep[s, o]")
rec=lambda var,claim,k,v,t:cell("code",f"""
# Variant outside the criterion: the signals as recorded, without the 1 to 40 Hz filter, on the same folds.
started = time.time()
{var}_RAW = bank("{claim}", {k}, PREP_RAW)
report({var}_RAW, {v}, {t}, [O1, O6, O3, O5])
print("\\nReadings in tolerance per seed, recorded signals:", in_tolerance({var}_RAW, {v}, {t}), "of 32")
print(f"{{time.time() - started:.0f}} s")
""")
new[34]=[rec("PF","fig9-pfbcsp-accuracy",0,"77.21","1.82")]
new[37]=[rec("PTF","fig9-ptfbcsp-accuracy",1,"83.80","3.08")]
# --- time-frequency variants
new[42]=[cell("code","""
# Variants outside the criterion: CSP with three filters in all, and the signals as recorded (both methods on the same signals).
print("PTFBCSP minus CSP, average over subjects, 32 readings:")
for a, many in enumerate((PTF, PTF_RAW)):
    for b in range(4):
        d = (100 * many.mean((-1, -2)) - 100 * CSPV[:, :, a, b].mean((-1, -2))[..., None]).mean(1)
        print(f"  {SIGNAL[a]:8s} CSP with {THREE[b]:17s}: above CSP in {(d > 0).reshape(5, -1).sum(1).tolist()} of 32 per seed "
              f"(variance {int((d[0, :, :, 0] > 0).sum())} of 16, log variance {int((d[0, :, :, 1] > 0).sum())} of 16), "
              f"{d[0].min():.2f} to {d[0].max():.2f}; adopted reading per seed {d[:, 0, 0, 0, 0].round(2).tolist()}")
""")]
# --- noisy
r(51,"""with ThreadPoolExecutor(4) as pool:
    NOISY = dict(zip(m.SUBJECTS, pool.map(lambda s: m.prepare(m.epochs(REC, s, noisy=True)[0], 0), m.SUBJECTS)))
""","")
r(51,"(PREP[s, 0], NOISY[s])","(PREP[s, 0], PREP_RAW[s, 0])")
new[51]=[cell("code","""
# Every reading of the accuracy claims, on the folds of those claims: signals as recorded minus filtered, average over subjects.
for name, a, b, bound in (("CSP", CSPV[:, :, 1, 0], CSPV[:, :, 0, 0], 2.12), ("PFBCSP", PF_RAW, PF, 1.82), ("PTFBCSP", PTF_RAW, PTF, 3.08)):
    d = 100 * (a - b).mean((-1, -2)).mean(1)
    print(f"{name}: {d[0].min():+.2f} to {d[0].max():+.2f} over {d[0].size} readings, {d.min():+.2f} to {d.max():+.2f} over the five seeds; "
          f"beyond the bound of {bound} per seed: {(np.abs(d) > bound).reshape(5, -1).sum(1).tolist()}")
""")]
# --- searches
new[56]=[cell("code","""
# Where the data of the blocked claims were looked for. A search that fails says so. Results as of the date of this run.
quote = urllib.parse.quote
names = lambda d: [t["path"] for t in d["tree"] if t["type"] == "blob"]
for repo, commit in (("vpeterson/MI-OpenBCI", "57b4c04fd9f3d02bac85380cd86ddbad74973000"), ("NiCALab-IMAL/Database-MIOpenBCI", "d3367b617bbc5b15aba87d8e9ac1d61397c59cfe")):
    paths = m.search(f"https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1", names)
    if isinstance(paths, str):
        print(repo, paths)
        continue
    hit = lambda *words: [p for p in paths if any(w in p.lower() for w in words)] or "none"
    print(f"{repo}: {len(paths)} files; names with kviq or questionnaire: {hit('kviq', 'question')}; with ant or eego: {hit('antneuro', 'ant_neuro', 'ant neuro', 'eego')}")
    print("   names with S13:", hit("s13"))
for owner in ("vpeterson", "NiCALab-IMAL"):
    print(f"GitHub repositories of {owner}:", m.search(f"https://api.github.com/users/{owner}/repos?per_page=100", lambda d: sorted(r["name"] for r in d)))
for q in ('creators.name:Peterson AND titles.title:"motor imagery"', '"Ant Neuro" AND "motor imagery"', '"motor imagery" AND EEG AND Spies'):
    print(f"\\nDataCite, {q}:")
    found = m.search("https://api.datacite.org/dois?page%5Bsize%5D=50&query=" + quote(q), lambda d: [d["meta"]["total"]] + [f"{r['id']}  {r['attributes']['titles'][0]['title'][:90]}" for r in d["data"]])
    print("  ", found if isinstance(found, str) else "\\n   ".join(map(str, found)))
for q in ('+"motor imagery" +creators.name:Peterson', '+"motor imagery" +"Ant Neuro"'):
    print(f"\\nZenodo, {q}:")
    found = m.search("https://zenodo.org/api/records?size=25&q=" + quote(q), lambda d: [d["hits"]["total"]] + [f"{r.get('doi')}  {r['metadata']['title'][:90]}" for r in d["hits"]["hits"]])
    print("  ", found if isinstance(found, str) else "\\n   ".join(map(str, found)))
""")]
r(1,"import time\nfrom concurrent","import time\nimport urllib.parse\nfrom concurrent")
out=[]
for i,c in enumerate(C):
    out.append(c)
    for x in new.get(i,[]): out.append(x)
import hashlib
for i,c in enumerate(out):
    if c.get("id",1) is None: c["id"]=hashlib.md5("".join(c["source"]).encode()).hexdigest()[:8]
nb["cells"]=out
json.dump(nb,open(N,"w"),indent=1,ensure_ascii=False); open(N,"a").write("\n")
E
cp entries/peterson-2020/reproduce_peterson_2020.ipynb $TMPDIR/dev/orig.ipynb; cp entries/peterson-2020/mibci.py $TMPDIR/dev/mibci_before.py
python3 $TMPDIR/dev/nbedit.py && git diff --stat && cp entries/peterson-2020/mibci.py $TMPDIR/dev/
# quick version: 3 subjects-equivalent folds, two seeds, to exercise every cell
cd $TMPDIR/dev; cat > quick.py <<'E'
import json,re,sys
nb=json.load(open("entries/peterson-2020/reproduce_peterson_2020.ipynb"))
code=[("#"*5+f" {i}\n"+"".join(c["source"])) for i,c in enumerate(nb["cells"]) if c["cell_type"]=="code"]
t="import matplotlib; matplotlib.use('Agg')\n"+"\n".join(code)
# cheap stand-in for the slowest fit, only to exercise the cells: PTFBCSP is computed with PFBCSP's window
t=t.replace("np.array([method]), BOTH, BOTH)[method]","np.array([0]), BOTH, BOTH)[0]")
open("quick_run.py","w").write(t)
E
python3 quick.py; time timeout 900 $TMPDIR/v/bin/python quick_run.py > quick.txt 2>&1; tail -5 quick.txt; wc quick.txt; date -u
```

```
entries/peterson-2020/mibci.py                     | 100 ++++++++---
 .../peterson-2020/reproduce_peterson_2020.ipynb    | 192 ++++++++++++++++++++-
 2 files changed, 263 insertions(+), 29 deletions(-)

real	0m0.020s
user	0m0.018s
sys	0m0.002s
  File "/tmp/claude-1001/dev/quick_run.py", line 83
    print(pd.DataFrame(pool.map(compare, enumerate(m.SUBJECTS))).to_string(index=False))
IndentationError: unexpected indent
  3   9 177 quick.txt
Sat Dec 26 12:03:13 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -i 's/^    "print(\\"difference is over all trials/    "    print(\\"difference is over all trials/' entries/peterson-2020/reproduce_peterson_2020.ipynb; grep -n 'difference is over all' entries/peterson-2020/*.ipynb
cd $TMPDIR/dev; python3 quick.py; timeout 900 $TMPDIR/v/bin/python quick_run.py > quick.txt 2>&1; tail -5 quick.txt; wc quick.txt; date -u; sed -i 's/ x$/&/' quick.txt; cat quick.txt | cut -c1-230 | grep -v "^cut-filter.*GSDA\|^ *cut-filter.*GSDA\|filter-cut.*GSDA" | sed -n 60,420p
```

```
<persisted-output>
Output too large (48.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbe45b31-0f8e-4660-8ccb-59d0170b5b30/tool-results/b4chc3jsf.txt

Preview (first 2KB):
182:    "    print(\"difference is over all trials, after moving by one sample those that are one sample apart. r is the median over trials.\")\n",
   0
Averages here (claim's seed) against the clinical-grade averages printed in the paper. A variant that does not test the claim.
  CSP: adopted reading 75.59, all readings 75.32 to 77.95; clinical 77.12; adopted difference 1.53, sum of the printed spreads 3.58
  PFBCSP: adopted reading 75.63, all readings 73.71 to 80.51; clinical 78.29; adopted difference 2.66, sum of the printed spreads 3.77
  PTFBCSP: adopted reading 76.15, all readings 73.37 to 80.65; clinical 84.84; adopted difference 8.69, sum of the printed spreads 5.7
   803  10897 102058 quick.txt
Sat Dec 26 12:11:49 UTC 2026
        sub-04      M   30             R
        sub-05      M   29             R
        sub-06      M   30             R
        sub-07      F   20             R
        sub-08      M   25             R
        sub-09      F   28             R
        sub-10      F   22             R
        sub-12      M   20             R
[... 12 more lines not kept]
```

**Agent**

All cells run from start to finish. Reading the output of the new cells, leaving out the PTFBCSP numbers because this quick run used a stand-in for them.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 83,100p quick.txt; grep -n -A32 "against the lag of the EMG" quick.txt; grep -n -A10 "By signal and filters" quick.txt; grep -n -A9 "PTFBCSP minus CSP, average" quick.txt; grep -n "over the five seeds; beyond" quick.txt; grep -n "recorded signals:\| s$" quick.txt
```

```
S09.mat          S08       sub-09                8              160          160           160                 157                 3                    0.020                1.0                  0.6446
      S10.mat          S09       sub-10                9              160          160           160                 149                11                    0.112                1.0                  0.1937
      S12.mat          S10       sub-12               10              160          160           160                 160                 0                    0.064                1.0                  0.1436
CSP accuracy (%), log variance features, 10 x 10 folds:
subject  task  before cue
     02  79.1        54.5
     03  73.8        55.1
     04  83.1        51.5
     05  88.0        51.6
     06  80.0        49.9
     07  77.8        48.9
     08  67.1        48.6
     09  89.3        49.1
     10  59.8        46.5
     12  77.8        43.8
mean: {'task': 77.6, 'before cue': 50.0}
sub-02 run-1: 40 cues, last at 433 s of 447 s
sub-02 run-2: 40 cues, last at 424 s of 437 s
161:RUN0, EMG after imagery cues minus after rest cues (SD of the log envelope), against the lag of the EMG clock:
162-subject  EMG s  EEG s  contrast at 0  best lag s  contrast there  highest over 3 s away  grasps flagged there  of
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; L=$(grep -n "MI-OpenBCI: \|MI-OpenBCI SEARCH" quick.txt | head -1 | cut -d: -f1); sed -n "$L,\$p" quick.txt | cut -c1-1500; grep -n "3 furthest\|PFBCSP: readings below\|CSP: readings below" quick.txt | cut -c1-230
```

```
vpeterson/MI-OpenBCI: 161 files; names with kviq or questionnaire: none; with ant or eego: none
   names with S13: ['EMG Data/S13/OpenBCI-RAW-S13_S1R0.txt', 'EMG Data/S13/OpenBCI-RAW-S13_S1R1.txt', 'EMG Data/S13/OpenBCI-RAW-S13_S1R2.txt', 'EMG Data/S13/OpenBCI-RAW-S13_S1R3.txt', 'EMG Data/S13/OpenBCI-RAW-S13_S1R4.txt', 'EMG Data/S13/OpenBCI-RAW-S13_S1REST.txt', 'EMG Data/S13/info']
NiCALab-IMAL/Database-MIOpenBCI: 13 files; names with kviq or questionnaire: none; with ant or eego: none
   names with S13: none
GitHub repositories of vpeterson: ['MI-OpenBCI', 'OV-OBCI', 'gsda', 'icn', 'mne-python', 'otda-mibci']
GitHub repositories of NiCALab-IMAL: ['Database-MIOpenBCI', 'OpenBeta', 'SupportiveBackwardAdaptation']

DataCite, creators.name:Peterson AND titles.title:"motor imagery":
   16
   10.3217/978-3-85125-962-9-134  Co-adaptive BCI based on supervised domain adaptation: results in motor imagery simulated 
   10.6084/m9.figshare.31890007  Exploring Sex-Related Biases in Deep Learning Models for Motor Imagery Brain-Computer Inte
   10.6084/m9.figshare.31890007.v1  Exploring Sex-Related Biases in Deep Learning Models for Motor Imagery Brain-Computer Inte
   10.82901/nemar.on003810  Motor Imagery vs Rest - Low-Cost EEG System
   10.82901/nemar.on003810.v1.0.0  Motor Imagery vs Rest - Low-Cost EEG System
   10.18112/openneuro.ds003810.v2.0.1  Motor Imagery vs Rest - Low-Cost EEG System
   10.18112/openneuro.ds003810.v2.0.2  Motor Imagery vs Rest - Low-Cost EEG System
   10.18112/openneuro.ds003810.v2.0.0  Motor Imagery vs Rest - Low-Cost EEG System
   10.18112/openneuro.ds003810.v1.0.1  Motor Imagery vs Rest - Low-Cost EEG System
   10.18112/openneuro.ds003810.v1.0.0  Motor Imagery vs Rest - Low-Cost EEG System
   10.5281/zenodo.13760209  Neurophysiologically meaningful motor imagery EEG simulated data
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed 's/np.array(\[0\]), BOTH, BOTH)\[0\]/np.array([method]), BOTH, BOTH)[method]/' quick_run.py > full_run.py; grep -c "np.array(\[method\])" full_run.py; date -u; timeout 3400 $TMPDIR/v/bin/python full_run.py > full.txt 2>&1; tail -3 full.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl; q(){ curl -s -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "$1"; }
q '{"query":"{ dataset(id:\"ds003722\"){ id public latestSnapshot{ tag description{Name Authors DatasetDOI} readme files(recursive:true){filename size} } snapshots{tag} } }"}' > d.json; python3 -I -c "
import json
d=json.load(open('d.json')); print(str(d)[:200]) if not (d.get('data') or {}).get('dataset') else None
s=d['data']['dataset']; print(s['snapshots']); l=s['latestSnapshot']; print(l['tag'],l['description']); print((l['readme'] or '')[:1500]); f=l['files']; print(len(f)); print([ (x['filename'],x['size']) for x in f if 'eeg.edf' not in x['filename'] or '1_' in x['filename']][:60]); print(sum('eeg.edf' in x['filename'] for x in f), sorted({x['filename'].split('/')[0] for x in f}))"
curl -s -m 30 https://api.datacite.org/dois/10.18112/openneuro.ds003722.v1.0.0 | head -c 1500; cat papers/datasets/peterson-2020.yaml
```

```
1
Sat Dec 26 12:12:06 UTC 2026
  CSP: adopted reading 75.59, all readings 75.32 to 77.95; clinical 77.12; adopted difference 1.53, sum of the printed spreads 3.58
  PFBCSP: adopted reading 75.63, all readings 73.71 to 80.51; clinical 78.29; adopted difference 2.66, sum of the printed spreads 3.77
  PTFBCSP: adopted reading 74.07, all readings 72.84 to 80.34; clinical 84.84; adopted difference 10.77, sum of the printed spreads 5.7
Sat Dec 26 12:35:15 UTC 2026
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent**

`ds003722` was deleted as a duplicate, so it adds nothing. The full numbers are ready, and I'll use them to write the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep -n "Paper 77.21\|Paper 83.8\|in tolerance per seed\|^mean:\|Notched" full.txt; awk '/Paper 77.21/{n++} n==1' full.txt | sed -n '1,45p' | cut -c1-215; echo; grep -n -A33 "Paper 83.8" full.txt | cut -c1-220; grep -n "^CSP\|^PF\|^PTF" full.txt; grep -n -A9 "PTFBCSP minus CSP, average" full.txt
```

```
98:mean: {'task': 77.6, 'before cue': 50.0}
279:Readings in tolerance per seed: [0, 0, 2, 0, 0] of 16
426:Paper 77.21, tolerance 1.82 (75.39 to 79.03)
461:Readings in tolerance per seed: [19, 21, 20, 20, 22] of 32
467:Paper 77.21, tolerance 1.82 (75.39 to 79.03)
502:Readings in tolerance per seed, recorded signals: [20, 20, 21, 21, 19] of 32
504:Paper 83.8, tolerance 3.08 (80.72 to 86.88)
539:Readings in tolerance per seed: [0, 0, 0, 0, 0] of 32
545:Paper 83.8, tolerance 3.08 (80.72 to 86.88)
580:Readings in tolerance per seed, recorded signals: [0, 0, 0, 0, 0] of 32
595:mean: {'CSP var': 81.2, 'CSP log': 82.8, 'PFBCSP var': 87.7, 'PFBCSP log': 89.0, 'PTFBCSP var': 91.6, 'PTFBCSP log': 97.0}
706:Notched minus not notched, mean over subjects, rows CSP, PFBCSP, PTFBCSP, columns variance, log variance:
Paper 77.21, tolerance 1.82 (75.39 to 79.03)
                    r0         r1           r2     r3  claim's seed  min of 5 seeds  max of 5 seeds  in tolerance  seeds in  SD reps  SD of mean  SD subjects  sub-10  sub-10 min  sub-10 max
cut-filter, zero-phase stratified     variance GSDA a         75.63           75.56           76.23          True         5     2.13        0.72         9.21   57.12       57.12       59.94
cut-filter, zero-phase stratified     variance GSDA b         74.57           74.35           75.04         False         0     2.36        0.89         8.78   58.94       58.88       60.44
cut-filter, zero-phase stratified log variance GSDA a         77.21           77.21           77.99          True         5     2.36        0.84         9.19   57.94       57.94       59.56
cut-filter, zero-phase stratified log variance GSDA b         77.21           77.09           77.48          True         5     2.60        0.71         8.69   61.38       59.62       61.81
cut-filter, zero-phase     random     variance GSDA a         75.29           75.24           75.58         False         2     2.30        0.42         9.21   57.00       57.00       58.25
cut-
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; L=$(grep -n "min seeds  max seeds" full.txt | cut -d: -f1); sed -n "$L,$((L+42))p" full.txt; L=$(grep -n "^Subject 9 (sub-10), CSP" full.txt | cut -d: -f1); sed -n "$L,$((L+80))p" full.txt;  grep -n -A22 "Highest count over all" full.txt; grep -n -A6 "Per subject, adopted" full.txt | grep -v "^--"; grep -n -B12 "'CSP var'" full.txt; diff <(sed -n 1,420p quick.txt | grep -v " s$") <(sed -n 1,420p full.txt | grep -v " s$") | head -5; cut -c1-170 quick.txt | sed -n 76,87p
```

```
O1         O6           O3     O5   CSP  PFBCSP  PTFBCSP  PTFBCSP - CSP  min seeds  max seeds  subjects up
cut-filter, zero-phase stratified     variance GSDA a 75.59   75.63    74.07          -1.53      -1.72      -1.37            3
cut-filter, zero-phase stratified     variance GSDA b 75.59   74.57    73.33          -2.26      -3.08      -2.26            3
cut-filter, zero-phase stratified log variance GSDA a 77.46   77.21    78.60           1.14       0.08       1.14            7
cut-filter, zero-phase stratified log variance GSDA b 77.46   77.21    77.23          -0.23      -1.15      -0.23            6
cut-filter, zero-phase     random     variance GSDA a 76.28   75.29    74.50          -1.78      -2.15      -1.43            4
cut-filter, zero-phase     random     variance GSDA b 76.28   74.35    72.84          -3.44      -3.60      -2.77            3
cut-filter, zero-phase     random log variance GSDA a 77.95   77.29    77.96           0.01       0.01       0.61            4
cut-filter, zero-phase     random log variance GSDA b 77.95   76.98    76.62          -1.33      -1.33      -0.68            3
   cut-filter, forward stratified     variance GSDA a 75.32   75.61    74.83          -0.49      -1.11      -0.49            4
   cut-filter, forward stratified     variance GSDA b 75.32   74.11    73.66          -1.65      -2.19      -1.65            3
   cut-filter, forward stratified log variance GSDA a 76.99   77.21    78.98           1.99       1.88       2.13            7
   cut-filter, forward stratified log variance GSDA b 76.99   76.68    77.66           0.67       0.07       0.67            6
   cut-filter, forward     random     variance GSDA a 75.50   74.98    74.27          -1.23      -1.34      -0.78            4
   cut-filter, forward     random     variance GSDA b 75.50   73.71    73.46          -2.04      -2.75      -1.91            3
   cut-filter, forward     random log variance GSDA a 77.44   77.11    78.80           1.36       1.34       1.71  
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
import json
N="entries/peterson-2020/reproduce_peterson_2020.ipynb"; nb=json.load(open(N))
def r(a,b):
    hit=[c for c in nb["cells"] if c["cell_type"]=="markdown" and a in "".join(c["source"])]
    assert len(hit)==1,(len(hit),a)
    t="".join(hit[0]["source"]); assert t.count(a)==1,a; hit[0]["source"]=t.replace(a,b).splitlines(keepends=True)
r("""here, so Subject 1 of the paper is `sub-02` and Subject 9 is `sub-10`. Their traces equal the signal as
recorded, not the filtered one, though that repository describes them as filtered 1 to 40 Hz.""","""here, so Subject 1 of the paper is `sub-02` and Subject 9 is `sub-10`. Their traces are the signal as recorded, not the
filtered one, though that repository describes them as filtered 1 to 40 Hz. Over all channels and samples they differ from
the epochs here by at most 0.35 uV, except in 21 of the 1590 trials, which are cut one sample apart.""")
r("""combinations. S13 stands far apart from the other ten, as the paper says, but whether it passes 50% cannot be settled. In
RUN0 the EMG rises in the grasp trials of nine of the ten subjects, so there the two clocks agree. In `sub-09` it does not.
The paper's rule flags most of the real grasps of RUN0 in six subjects and none in the other four, so it misses some real movement.""","""combinations. S13 stands far apart from the other ten, but whether it passes 50% cannot be settled.

The clocks. In RUN0 of nine subjects the EMG fits the grasps best when it lags the cues by 0.3 to 2.0 s, which leaves room for both a
reaction time and a small offset. In `sub-09` it does not fit at lag 0, and fits at -14 s, so the EMG file of that run starts about 14 s
after the EEG. Whether its RUN1 to RUN4 are offset too cannot be told, as they hold no grasps. The result for the ten kept subjects does
not depend on it: with the cues moved by anything from -20 to 20 s, at most 2 trials of a subject are contaminated.

The detector is insensitive in some subjects. At lag 0 the paper's rule flags most of the real grasps of RUN0 in six subjects and none in
`sub-02`, `sub-03`, `sub-04` and `sub-09`. Zero contaminated trials in those four is weak evidence that they did not move.""")
r("""at 50 Hz in 22 of 50 runs, so the line is strongly reduced but not always gone. The outcome rests on reading (b).""","""at 50 Hz in 22 of 50 runs, so the line is strongly reduced but not always gone. The outcome rests on reading (b) alone.""")
r("""upper bound of 75.27%. The nearest reading misses it by 0.05 points. With one of the four other seeds, two readings fall within
tolerance, so the outcome depends on the seed. The accuracy here is higher than the paper's, by 2.4 points under the adopted reading.""","""upper bound of 75.27%. The nearest reading misses it by 0.05 points. With one of the four other seeds, two readings fall within
tolerance, so the outcome depends on the seed. The accuracy here is higher than the paper's, by 2.4 points under the adopted reading.

This is a near miss that rests on two choices the variants above show to matter.

- The outcome holds for 3 pairs of filters, the reading the claims file fixes. With three filters in all, the average is within tolerance in 8
  of 16 readings for either split of two and one, and in 15 of 16 for the three filters furthest from 0.5 (73.76% with the other choices as
  adopted). A reader is asked whether the claims file should allow it (`questions/peterson-2020.yaml`).
- On the signals as recorded, with 3 pairs, 2 of 16 readings are within tolerance under the claim's seed and 1 to 4 under the five seeds.""")
r("""**Result: reproduced.** The average is 75.65% under the adopted reading, and 20 of 32 readings are within tolerance under the claim's
seed. The adopted reading is within tolerance under all five seeds. With log variance and the other choices as adopted it is 77.21%.""","""**Result: reproduced.** The average is 75.63% under the adopted reading, and 19 of 32 readings are within tolerance under the claim's
seed. The adopted reading is within tolerance under all five seeds. With log variance and the other choices as adopted it is 77.21%.
On the signals as recorded, 20 of 32 readings are within tolerance.""")
r("""bound of 80.72% under every reading and seed. When the CSP filters are learned on all trials, test trials included, the average is
91.6% with variance and 97.0% with log variance. The paper does not say whether its filters were learned within the training folds.""","""bound of 80.72% under every reading and seed. On the signals as recorded it is 70.83 to 79.56%, also below under every reading and seed.

This is a failure under two assumed settings of GSDA, not under the paper's own, which are not known: they come from the first author's
example code (O5), because the paper's reference 26, which describes PTFBCSP, could not be read.

Learning the CSP filters on all trials, test trials included, does not explain the paper's values. It gives 81.2 to 82.8% for CSP, 87.7 to 89.0% for
PFBCSP and 91.6 to 97.0% for PTFBCSP, all above the paper's 73.15, 77.21 and 83.80%. The paper does not say how its filters were learned.""")
r("""one, where PTFBCSP is lower by 1.52 points (1.38 to 1.72 over the seeds). With log variance it is higher in 11 of 16 readings, by
at most 3.45 points. The first part of the claim holds, as the CSP average is above 73% in every reading. No reading reaches 83%.""","""one, where PTFBCSP is lower by 1.53 points (1.37 to 1.72 over the seeds). The first part of the claim holds, as the CSP average is above
73% in every reading. No reading reaches 83%.

The outcome rests on the assumption that features are variances, as the paper's text says. The toolbox the paper names takes the
logarithm (O3). With variance PTFBCSP is higher in 2 of 16 readings, with log variance in 11 of 16, by at most 3.45 points, and with log
variance and GSDA (a) in all 8. It also rests on 3 pairs of CSP filters. Against CSP with the three filters furthest from 0.5, PTFBCSP is higher in 26 of
32 readings, but by only 0.31 points under the adopted one (0.00 to 0.91 over the seeds).""")
r("""the lowest of the ten subjects under the adopted reading. One reading under one of the four other seeds gives
56.06%, below the threshold, so the outcome depends on the seed. PTFBCSP leaves Subject 7 (`sub-08`) below the threshold in 6 of 32 readings.""","""the lowest of the ten subjects under the adopted reading. One reading under one of the four other seeds gives
56.06%, below the threshold, so the outcome depends on the seed. PTFBCSP leaves Subject 7 (`sub-08`) below the threshold in 6 of 32 readings.

The outcome also rests on the filtered signal and on 3 pairs of filters. In the variants under fig9-csp-accuracy, Subject 9 is below the threshold in
6 of 16 readings on the signals as recorded (55.94% under the adopted one), and with three filters in all in 8 to 12 of 16 on the filtered signals (55.62%
under the adopted one with the three furthest from 0.5). The paper's finding may therefore come from either choice.""")
r("""**Result: reproduced, narrowly.** The separation holds""","""**Result: reproduced, narrowly, and only under readings other than the adopted one.** The separation holds""")
r("""not more than half. For the outermost""","""not more than half, and over the five seeds the count runs from 4 to 6. The criterion accepts any one reading. For the outermost""")
r("""**Result: reproduced.** Using the signals as recorded changes the average by -0.36 points for CSP, -0.07 for PFBCSP and +0.14 for
PTFBCSP, within the bounds of 2.12, 1.82 and 3.08, and so does every seed.""","""**Result: reproduced.** Using the signals as recorded changes the average by -0.36 points for CSP, -0.06 for PFBCSP and +0.14 for
PTFBCSP, within the bounds of 2.12, 1.82 and 3.08, and so does every seed. This is the adopted reading, on which the criterion decides. Over the
other readings the change stays within the bounds for CSP and PFBCSP under the claim's seed and passes the bound for PTFBCSP in one of 32 (-3.44 points).""")
r("""**Result: partially reproduced.** For PFBCSP""","""**Result: partially reproduced, and only under readings other than the adopted one.** For PFBCSP""")
r("""  no location for them. The first author's GitHub repositories, those of the laboratory, and searches of Zenodo and DataCite showed no copy.""","""  no location for them. The cell above lists the GitHub repositories of the first author and the laboratory, the files of the two that hold
  recordings, and searches of DataCite and Zenodo. None is a copy of those recordings.""")
r("""  neither the paper nor the linked repositories give them.""","""  no file of the linked repositories is named for them (the cell above). The paper gives none.""")
r("""| fig8-csp-variance-separation | reproduced (assumption) |""","""| fig8-csp-variance-separation | reproduced (assumption; not under the adopted reading) |""")
r("""| fig9-csp-accuracy | not reproduced (depends on the seed) |""","""| fig9-csp-accuracy | not reproduced (assumption; near miss, depends on the seed) |""")
r("""| fig9-ptfbcsp-accuracy | not reproduced |""","""| fig9-ptfbcsp-accuracy | not reproduced (assumption) |""")
r("""| fig9-subject9-below-mcat | not reproduced (depends on the seed) |""","""| fig9-subject9-below-mcat | not reproduced (assumption; depends on the seed) |""")
r("""| fig10-maps-contralateral-motor | partially reproduced (assumption) |""","""| fig10-maps-contralateral-motor | partially reproduced (assumption; not under the adopted reading) |""")
r("""same, and PTFBCSP worse, so the gain the paper reports from several time windows is not found.
""","""same, and PTFBCSP worse, so the gain the paper reports from several time windows is not found.

Three of the outcomes that are not reproduced (the CSP accuracy, Subject 9 and the gain from several bands and windows) depend on what "The number of
spatial filters in CSP was set to 3" means. The claims file takes it as 3 pairs. With three filters in all, CSP is within the paper's tolerance and Subject 9 below the
threshold in many readings. This is asked of a reader, and the outcomes stay as tested on the claims file.
""")
r("""the training folds. Every reading named in the claims file was run, with all learning inside the training folds.""","""the training folds. Every reading named in the claims file was run, with all learning inside the training folds, and so were three
filters in all and the signals as recorded, as variants.""")
r("""- The epochs the authors released elsewhere as filtered 1 to 40 Hz are the signal as recorded.""","""- The epochs the authors released elsewhere as filtered 1 to 40 Hz are the signal as recorded.

Outside the dataset, the EMG file of RUN0 of S09 in the linked repository starts about 14 s after the EEG.""")
nb["cells"]=nb["cells"]
json.dump(nb,open(N,"w"),indent=1,ensure_ascii=False); open(N,"a").write("\n")

p="entries/peterson-2020/README.md"; s=open(p).read()
def q(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
q("Reproduced (75.65%)","Reproduced (75.63%)")
q("""| CSP filters separate the conditions by variance | Reproduced |""","""| CSP filters separate the conditions by variance | Reproduced, not under the adopted reading |""")
q("""| Maps of Subject 2 point to the area around C3 | Partially reproduced |""","""| Maps of Subject 2 point to the area around C3 | Partially reproduced, not under the adopted reading |""")
q("""random seed of the folds.
""","""random seed of the folds. They also depend on what the paper means by 3 spatial filters. The claims file takes 3 pairs. With three
filters in all, run as a variant, CSP comes within the paper's tolerance and Subject 9 below the threshold in many readings, and a
reader is asked about it in [`questions/peterson-2020.yaml`](../../questions/peterson-2020.yaml).
""")
q("""deposited twice, the cues against the signal (decoding before and after the cue), and the trials and
labels against the epochs the authors released elsewhere.""","""deposited twice, the cues against the signal (decoding before and after the cue), and the trials and
labels against the epochs the authors released elsewhere (equal within 0.35 uV, 21 of 1590 trials cut one sample apart).""")
q("""It takes about 14 minutes, most of it the
  cross-validation of PTFBCSP under 32 readings and five seeds.""","""It takes about 25 minutes, most of it the
  cross-validation of PTFBCSP under 32 readings and five seeds, on filtered and unfiltered signals.""")
open(p,"w").write(s)
p="entries/peterson-2020/entry.yaml"; s=open(p).read(); q("runtime_minutes: 14","runtime_minutes: 25"); open(p,"w").write(s)
E
python3 $TMPDIR/dev/text.py && grep -n $'\u2014\|rather' entries/peterson-2020/{README.md,mibci.py,reproduce_peterson_2020.ipynb}; cat schemas/question* 2>/dev/null | head -60; head -12 questions/adams-2017.yaml >/dev/null; grep -n "Decoding\|sub-02\` run 3" entries/peterson-2020/*.ipynb | head -3
awk '/GSDA a/ && /log variance/' $TMPDIR/dev/full.txt | sed -n '/ [0-9]$/p' | awk '{print $(NF-3)}' | tail -8 | tr '\n' ' '; date -u
```

```
128:    "`sub-02` run 3, with 15 and 15 cues. Cues start 33 s into a run and follow each other by 9 to 11 s, which fits\n",
239:    "Decoding is at chance before the cue (50.0% on average) and at 77.6% in the task window, so the cues fit the signal. In\n",
0.01 1.99 1.36 1.37 0.64 3.45 2.62 T5 Sat Dec 26 12:36:06 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/(0.00 to 0.91 over the seeds)/(from about 0 to 0.91 over the seeds)/; s/In RUN0 of nine subjects the EMG fits the grasps best when it lags the cues by 0.3 to 2.0 s, which/In RUN0 of nine subjects the EMG fits the grasps best when it lags the cues by 0.3 to 2.0 s (weakly in `sub-03` and `sub-04`), which/' entries/peterson-2020/reproduce_peterson_2020.ipynb
cat > questions/peterson-2020.yaml <<'E'
# Questions from attempt peterson-2020-01 (author revision after verifier round 1, 2026-12-26) about
# the claims file claims/peterson-2020.yaml. It is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: openneuro:ds003810
paper: doi:10.1016/j.heliyon.2020.e03425
questions:
- claim: fig9-csp-accuracy
  asked: 2026-12-26
  question: O2 reads "The number of spatial filters in CSP was set to 3" as 3 pairs (6 features) and says
    that three filters in all "cannot be run as written because the text does not say which three". It can
    be run under stated choices, two filters from one end and one from the other, both ways, or the three
    with eigenvalues furthest from 0.5. Should O2 (b) become a reading of the criterion, with those choices,
    for this claim and for the two that use its CSP accuracies, fig9-time-frequency-improves and
    fig9-subject9-below-mcat?
  passage: MI detection performance, paragraph 3, "The number of spatial filters in CSP was set to 3, as
    recommended in [28]", and "Here only one CSP pair of spatial filters was used for feature extraction" for
    PFBCSP in the next sentences. Paragraph 2 says "the CSP features are obtained as the variance of a small
    number of pairs of spatial patterns".
  why: With 3 pairs no reading of 16 is within tolerance under the claim's seed, and the claim is not
    reproduced. With three filters in all, run as a variant, 8 of 16 readings are within tolerance for each
    split of two and one, and 15 of 16 for the three furthest from 0.5, which would make the claim reproduced.
    Subject 9 is then below the threshold in 8 to 12 of 16 readings, against none with 3 pairs, which would
    make fig9-subject9-below-mcat reproduced. PTFBCSP exceeds CSP in 21 to 26 of 32 readings, against 13. Under
    the adopted choices the difference is -0.85 to +0.31 points, so the outcome of
    fig9-time-frequency-improves could change too, for the three furthest from 0.5.
E
cat > $TMPDIR/dev/rec.py <<'E'
import re,yaml
P="attempts/peterson-2020-01.yaml"; d=yaml.safe_load(open(P)); O={o["claim"]:o for o in d["outcomes"]}
def n(c,a,b):
    t=O[c]["notes"]; assert t.count(a)==1,(c,a); O[c]["notes"]=t.replace(a,b)
n("emg-one-subject-excluded","In RUN0 the EMG rises in the grasp trials of nine of ten subjects (not sub-09), which supports the alignment of the two recordings.",
"In RUN0 the EMG fits the grasps best 0.3 to 2.0 s after the cues in nine of ten subjects, and 14 s before them in sub-09, whose EMG file starts late. With the cues of RUN1 to RUN4 moved by anything from -20 to 20 s, at most 2 trials of a kept subject are contaminated. The rule flags no real grasp of RUN0 in sub-02, sub-03, sub-04 and sub-09, so zero contamination there is weak evidence.")
n("fig8-csp-variance-separation","so this is a narrow pass.","so this is a narrow pass that rests on readings other than the adopted one.")
n("fig9-csp-accuracy","The question for the authors is in the first finding about the methods.","Two variants outside the criterion change the result. With three filters in all in place of 3 pairs, 8 of 16 readings are within tolerance for each split of two and one, and 15 of 16 for the three filters furthest from 0.5 (73.76% with the other choices as adopted). On the signals as recorded, with 3 pairs, 2 of 16 are (1 to 4 over the five seeds), from 74.73%. A reader is asked in questions/peterson-2020.yaml whether three filters in all should be a reading of the criterion. The questions for the authors are in the findings about the methods.")
O["fig9-csp-accuracy"]["deviations"]+=[
"The number of filters is 3 pairs, O2 (a), as the claims file fixes. The paper says \"The number of spatial filters in CSP was set to 3\" (MI detection performance, paragraph 3). Three filters in all was run as a variant under three assumed choices of which three.",
"The 1 to 40 Hz filter is applied, as M2 and the paper say. The epochs the authors released are unfiltered, so the accuracies were also computed on the signals as recorded, as a variant."]
n("fig9-pfbcsp-accuracy","75.65% under the adopted reading (75.59 to 76.24 over the five seeds)","75.63% under the adopted reading (75.56 to 76.23 over the five seeds)")
n("fig9-pfbcsp-accuracy","Over the 32 readings 73.90 to 80.68, with 20 within tolerance under the claim's seed and 20 to 22 over the five.","Over the 32 readings 73.71 to 80.51, with 19 within tolerance under the claim's seed and 19 to 22 over the five. On the signals as recorded 20 of 32 are.")
n("fig9-pfbcsp-accuracy","2.13 (a), 0.71 (b) and 9.21 (c)","2.13 (a), 0.72 (b) and 9.21 (c)")
O["fig9-pfbcsp-accuracy"]["measured"]=75.63
n("fig9-ptfbcsp-accuracy","below the lower bound of 80.72% under every reading and seed.","below the lower bound of 80.72% under every reading and seed. On the signals as recorded it is 70.83 to 79.56%, also below under every reading and seed. The failure is one under two assumed GSDA settings from the first author's example code, as the paper's own are not known.")
n("fig9-ptfbcsp-accuracy","so where the filters were learned matters much for this method.","above the printed 83.80%, so it does not explain the paper's value.")
n("fig9-time-frequency-improves","is 1.52 points lower (1.38 to 1.72 over the five seeds)","is 1.53 points lower (1.37 to 1.72 over the five seeds)")
n("fig9-time-frequency-improves","PFBCSP is 0.06 points above CSP there.","PFBCSP is 0.04 points above CSP there.")
n("fig9-time-frequency-improves","PTFBCSP is 1.15 points higher.","PTFBCSP is 1.14 points higher, and with log variance and GSDA (a) it is higher in all 8 readings. The outcome therefore rests on taking the variance, as the paper's text says, where the toolbox the paper names takes the logarithm. It also rests on 3 pairs of CSP filters. Against CSP with the three filters furthest from 0.5, a variant, PTFBCSP is higher in 26 of 32 readings, and by 0.31 points under the adopted one (about 0 to 0.91 over the five seeds).")
n("fig9-subject9-below-mcat","On the signals as recorded, without the 1 to 40 Hz filter, CSP gives this subject 55.9% (54.7 to 56.4).","Two variants outside the criterion put this subject below the threshold. On the signals as recorded 6 of 16 readings are below, with 55.94% under the adopted one. With three filters in all 8 to 12 of 16 are below, with 55.62% under the adopted one for the three furthest from 0.5.")
O["fig9-subject9-below-mcat"]["assumed"]=True
O["fig9-subject9-below-mcat"]["deviations"]+=["The outcome assumes 3 pairs of CSP filters, O2 (a) of the claims file, and the signal after the 1 to 40 Hz filter (M2). Three filters in all and the signals as recorded were run as variants, on which the result changes."]
O["fig9-time-frequency-improves"]["deviations"]+=["The CSP accuracies assume 3 pairs of filters, O2 (a) of the claims file. Three filters in all was run as a variant."]
n("comparable-to-clinical-grade","No copy was found in the GitHub repositories of the first author and the laboratory, on Zenodo or through DataCite.","No copy was found in the GitHub repositories of the first author and the laboratory, on Zenodo or through DataCite. The notebook prints the searches and what they return.")
n("comparable-to-clinical-grade","1.53 (CSP), 2.64 (PFBCSP)","1.53 (CSP), 2.66 (PFBCSP)")
n("noisy-signals-same-accuracy","Noisy minus clean is -0.36 points for CSP, -0.07 for PFBCSP and +0.14 for PTFBCSP, within 2.12, 1.82 and 3.08. Over the five seeds -0.66 to -0.36, -0.13 to +0.28 and -0.16 to +0.85. With log variance -0.45, +0.29 and +0.57.","Noisy minus clean is -0.36 points for CSP, -0.06 for PFBCSP and +0.14 for PTFBCSP, within 2.12, 1.82 and 3.08. Over the five seeds -0.66 to -0.36, -0.12 to +0.29 and -0.16 to +0.86. With log variance -0.45, +0.28 and +0.58. Over every reading of the accuracy claims the change is within the bounds under the claim's seed except for PTFBCSP in one of 32 (-3.44 points).")
n("fig10-maps-contralateral-motor","all with the 4-s epoch filtered forward and backward before cutting.","all with the 4-s epoch filtered forward and backward before cutting, so the partial result rests on readings other than the adopted one.")
n("fig11-kviq-no-correlation","and neither the paper nor the linked repositories give them.","the paper does not give them, and no file of the linked repositories is named for them.")
F=d["findings"]
s=F[8]["statement"]; F[8]["statement"]="The epochs the authors released (Database-MIOpenBCI) are described as filtered 1 to 40 Hz. They are the signal as recorded in the dataset. Over all channels and samples they differ from it by at most 0.35 uV, except in 21 of 1590 trials that are cut one sample apart. With the filtered signal their correlation at C3 is 0.13 to 0.95."
F+=[{"kind":"methods_unavailable","statement":"Questions for the authors on the CSP accuracies of Figure 9. Does \"The number of spatial filters in CSP was set to 3\" mean 3 pairs or three filters in all, and if three, which? Were the accuracies computed after the 1 to 40 Hz filter, or on the signals as recorded, like the released epochs? With 3 pairs on filtered signals the average is 75.32 to 77.95% and Subject 9 is above the threshold in every reading. With three filters in all, or on the signals as recorded, the printed 73.15% and Subject 9 below the threshold are met in some readings."},
{"kind":"other","about":"paper","notebook":"reproduce_peterson_2020.ipynb","output":"finding-emg-clock-s09","statement":"In the repository the paper links, the EMG file of RUN0 of S09 starts about 14 s after the EEG. The grasps fit the EMG only when the cues are moved by -14 s (0.3 to 2.0 s in the other nine subjects), and the file is 115 s long against 126 s of EEG. The two recordings were started by hand, and nothing in the repository gives the offset."}]
R={}
def v(c,o,reason,resp): R[c]=dict(claim=c,agrees=True,outcome=o,reason=reason,response=resp)
v("mcat-trial-counts","reproduced","Cell 16 gives 150 trials for sub-02 and 160 for the other nine, with MCATs 85/150 = 56.667% and 90/160 = 56.25%. I recomputed both thresholds. The short run is run 3, not RUN4 as the paper says (cell 10).","No change.")
v("emg-one-subject-excluded","blocked","Metadata insufficient. S13's cue times are missing. The 10 retained subjects have 0% contaminated trials (cell 19). With cue times borrowed from other runs, S13 gets 36 to 56%, and more than half of its trials in only 6% of combinations. (B6) The EMG detector is insensitive in some subjects. It flags none of the real grasps in RUN0 for sub-02, sub-03, sub-04 and sub-09. sub-09 shows no grasp-related rise at all, so its 0% contamination is weak evidence. (C4) Needs the RUN0 envelope aligned to cues for each subject, with an estimated EMG-to-EEG offset.","Added the offset estimate for each subject. The EMG fits the grasps 0.3 to 2.0 s after the cues in nine subjects and 14 s before them in sub-09, which is why sub-09 showed no rise. Added the contamination of RUN1 to RUN4 for every offset from -20 to 20 s, at most 2 trials in any kept subject. The result now says the detector is insensitive in four subjects. A finding on the S09 offset was added.")
v("fig7-filter-removes-50hz","reproduced","Reading (b) holds in 50 of 50 runs, with ratios of at most 0.052 (cell 21). Reading (a) fails, as a residual 50 Hz peak remains in 22 of 50 runs with 2-s segments.","The result now says that the outcome rests on reading (b) alone.")
v("fig7-50hz-noise-2-to-4-times","reproduced","With 2-s segments, runs of five subjects fall within 1.8 to 4.4 under reading (a) and of four under reading (b) (cell 23). Some runs exceed the range, up to 8.97.","No change.")
v("fig8-csp-variance-separation","reproduced","Reproduced, fragile. It holds for 6 of 10 subjects under some readings, which meets \"more than half under one reading\". The adopted reading gives 5 of 10, and the count runs from 4 to 6 across seeds (cell 39). (B4) The outcome rests on a subset of readings, fails under the adopted reading and passes only because the criterion accepts any one reading. This should be reported with the outcome.","The result, the summary table, the README and the notes now say that it is reproduced only under readings other than the adopted one.")
v("fig9-csp-accuracy","not_reproduced","Not reproduced, near miss. At the claim's seed, 0 of 16 readings are within 71.03 to 75.27. They run from 75.32 to 77.95, so the lowest misses by 0.05 points, and all are above the paper's value (cell 27). (B1) \"Three spatial filters\" was never run. The claims file says three filters in all \"cannot be run\". It can be run under stated choices, two from one end and one from the other, both ways, or the three eigenvalues furthest from 0.5, and this could change the outcome. (B2) The unfiltered signal was not run as a reading. The criterion and GenerateData.m specify the 1 to 40 Hz filter, so my outcomes stand as the claims file is written, but any conclusion should state this.","Ran the three choices of three filters and the signals as recorded, over all 16 readings and five seeds, with sub-10 listed. With three filters in all 8, 8 and 15 of 16 readings are within tolerance, and on the signals as recorded with 3 pairs 2 of 16. The criterion fixes 3 pairs and the filter, so the outcome stays, and both variants are stated in the conclusion. The reading of O2 is asked of a reader in questions/peterson-2020.yaml, and of the authors in a new finding.")
v("fig9-pfbcsp-accuracy","reproduced","20 of 32 readings are in tolerance. The adopted one gives 75.65 and stays in tolerance on all five seeds (cell 29). (B7) gsda omits the class priors that O5 specifies. This matters only when training classes are unequal. (C2) Unfiltered input needs the table on recorded signals over all readings and seeds, with sub-10 listed.","The class priors of O5 were added to gsda. The adopted reading now gives 75.63%, and 19 of 32 readings are within tolerance. Added the table on the signals as recorded, where 20 of 32 are.")
v("fig9-ptfbcsp-accuracy","not_reproduced","0 of 32 readings are in tolerance on any of five seeds. The highest is 80.34 against a lower bound of 80.72, and the adopted reading gives 74.07 (cell 31). (B5) The GSDA settings are not the paper's. They come from the first author's example code, because reference [26] could not be read. The PTFBCSP failure is therefore a failure under two assumed settings. The shortfall is not explained by a porting error. (B9) The leakage diagnostic does not explain the paper's values. Learning filters on all trials gives 81 to 83% for CSP and 92 to 97% for PTFBCSP, both above the paper.","The conclusion now says that the failure is one under two assumed settings and that learning the filters on all trials does not explain the paper's values. Added the table on the signals as recorded, where 0 of 32 readings are within tolerance on any seed. The class priors of O5 were added and leave the adopted value at 74.07%. Reference 26 could still not be read.")
v("fig9-time-frequency-improves","not_reproduced","Not reproduced, rests on an assumption. PTFBCSP exceeds CSP in only 13 of 32 readings. The adopted reading gives -1.52 points, negative on all five seeds (cell 35). (B3) It depends on the choice between variance and log variance. Variance features give a gain in 2 of 16 readings, and log variance in 11 of 16. With log variance and GSDA (a), all 8 readings are positive. Adopting variance follows the paper's text. The adoption is reasonable but is an assumption, and the conclusion must say so. No reading reaches 83%.","The conclusion now says that the outcome rests on taking the variance, with the counts for both features. Added the comparison with three CSP filters in all and on the signals as recorded. Against the three filters furthest from 0.5 PTFBCSP is higher in 26 of 32 readings, by 0.31 points under the adopted one. The question to a reader covers this claim.")
v("fig9-subject9-below-mcat","not_reproduced","sub-10 scores 57.50 to 60.94% at the claim's seed, above 56.25% in all 16 readings (cell 37). It is the lowest-scoring subject under the adopted reading. (B2) On recorded signals, sub-10's CSP accuracy is 55.9% (seeds 54.7 to 56.4), below the MCAT. Any conclusion should state this. (B1) Three spatial filters could also change it.","The conclusion now states both variants. Subject 9 is below the threshold in 6 of 16 readings on the signals as recorded and in 8 to 12 of 16 with three filters in all. The outcome stays on the criterion and is now marked as assumed. The question to a reader covers this claim.")
v("comparable-to-clinical-grade","blocked","Data missing. The Ant Neuro recordings are not in the snapshot or the linked repositories. (C7) I checked the linked repositories, the authors' GitHub listings and two Zenodo queries, but not DataCite. The notebook states its own search in prose with no output, so the queries and results should be printed.","Added a cell that runs the searches of GitHub, DataCite and Zenodo and prints the queries and results. None is a copy of the recordings.")
v("noisy-signals-same-accuracy","reproduced","Differences are -0.36, -0.07 and +0.14 points, against bounds of 2.12, 1.82 and 3.08. They stay within bounds on all seeds and with log variance (cell 41).","With the class priors added the PFBCSP difference is -0.06. Added the change over every reading, which passes the bound only for PTFBCSP in one of 32 under the claim's seed.")
v("fig10-maps-contralateral-motor","partially_reproduced","The PFBCSP pattern peaks at C3 or a neighbour in up to 70 of 100 training sets, and CSP in at most 30 (cell 44). PFBCSP passes only with \"filter, then cut, zero-phase\", and the adopted reading gives 15 to 25. (B4) It fails under the adopted reading and passes only because the criterion accepts any one reading. This should be reported with the outcome.","The result, the summary table, the README and the notes now say that it holds only under readings other than the adopted one.")
v("fig11-kviq-no-correlation","blocked","Data missing. participants.tsv holds only ID, gender, age and handedness. No KVIQ scores are deposited.","The new search cell also lists that no file of the linked repositories is named for the KVIQ.")
v("cost-10-to-20-percent","blocked","Data missing. The paper gives no prices and names no comparison device for the cost.","No change.")
v("unstable-communication","blocked","Data missing. There is no log or count. The criterion sets no outcome.","No change.")
assert list(R)==[o["claim"] for o in d["outcomes"]]
V={"date":"2026-12-26","kind":"agent","by":"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
"reviewed":"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module mibci.py and the claims file, with the paper's full text. The verifier tested the CSP, LDA and GSDA functions on synthetic data against its own ports, and queried the archive for snapshot 2.0.2. It had no attempt record. Its cell numbers are those of the handover notebook. Its report is transcripts/peterson-2020/verifier-1-report.md.","results":list(R.values())}
d.pop("verifications",None); out={}
for k,x in d.items():
    if k=="findings": out["verifications"]=[V]
    out[k]=x
class D(yaml.SafeDumper):
    ignore_aliases=lambda s,x:True
D.add_representer(__import__("datetime").date,lambda s,x:s.represent_scalar("tag:yaml.org,2002:timestamp",x.isoformat()))
open(P,"w").write(yaml.dump(out,Dumper=D,sort_keys=False,allow_unicode=True,width=105))
E
python3 $TMPDIR/dev/rec.py; git diff --stat; grep -c $'\u2014\|rather' attempts/peterson-2020-01.yaml questions/peterson-2020.yaml
# tag the EMG clock cell
python3 - <<'E'
import json
N="entries/peterson-2020/reproduce_peterson_2020.ipynb"; nb=json.load(open(N))
for c in nb["cells"]:
    if "How well the EMG clock fits" in "".join(c["source"]): c["metadata"]["tags"]=["finding-emg-clock-s09"]
json.dump(nb,open(N,"w"),indent=1,ensure_ascii=False); open(N,"a").write("\n")
E
ls attempts/adams* >/dev/null; python tools/entry.py check entries/peterson-2020; ls tests tools | head -60; date -u
```

```
attempts/peterson-2020-01.yaml                     | 497 ++++++++++++++-------
 entries/peterson-2020/README.md                    |  16 +-
 entries/peterson-2020/entry.yaml                   |   2 +-
 entries/peterson-2020/mibci.py                     | 100 ++++-
 .../peterson-2020/reproduce_peterson_2020.ipynb    | 286 ++++++++++--
 5 files changed, 681 insertions(+), 220 deletions(-)
attempts/peterson-2020-01.yaml:0
questions/peterson-2020.yaml:0
0 error(s)
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
[... 50 more lines not kept]
```

**Agent**

Checks pass. One response still needs the epoch-match correction, then the real run from a clean environment.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
P="attempts/peterson-2020-01.yaml"; s=open(P).read(); d=yaml.safe_load(s)
r=d["verifications"][0]["results"][0]
r["reason"]+=" (B8) The helper docstring overstates one check. It says the notebook shows epochs match the released ones \"sample for sample\". Cell 5 shows a median correlation of 1.0 on C3 only. (C3) Needs the maximum absolute difference over all channels, trials and samples."
r["response"]="Added the largest absolute difference from the released epochs over all channels, trials and samples. It is at most 0.35 uV, except in 21 of 1590 trials that are cut one sample apart. The docstring was corrected. Outcome unchanged."
class D(yaml.SafeDumper):
    ignore_aliases=lambda s,x:True
import datetime
D.add_representer(datetime.date,lambda s,x:s.represent_scalar("tag:yaml.org,2002:timestamp",x.isoformat()))
open(P,"w").write(yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=105))
E
date -u; python tools/entry.py all entries/peterson-2020 2>&1 | tail -15; date -u; cat executed/peterson-2020/result.json
```

```
Sat Dec 26 12:37:20 UTC 2026
Installed kernelspec registry-peterson-2020 in executed/peterson-2020/.venv/share/jupyter/kernels/registry-peterson-2020
0 error(s)
pass  reproduce_peterson_2020.ipynb  (1428 s)
Sat Dec 26 13:01:24 UTC 2026
{
 "entry": "peterson-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_peterson_2020.ipynb",
   "ok": true,
   "seconds": 1428,
   "error": null
  }
 ]
}
```

**Agent**

The run passed in 24 minutes. Now I'm comparing its outputs with the run I wrote the conclusions from.

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('executed/peterson-2020/reproduce_peterson_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        if o.get('output_type')=='stream': print(''.join(o['text']))
        if o.get('output_type')=='error' : print('ERROR',i)
" > $TMPDIR/dev/exec.txt
cd $TMPDIR/dev; f(){ grep -v " s$\| s; every\|^$\|^time" $1; }; diff <(f full.txt) <(f exec.txt) | head -40; grep -c "SEARCH FAILED" exec.txt
cd - >/dev/null; grep -n "sub-10 .* below\|In tolerance" $TMPDIR/dev/exec.txt | cut -c1-200 | head -9
python tools/entry.py check entries/peterson-2020; git diff 5808c5c9 --stat -- claims docs; git status --short | grep -v '^??'; git status --short questions executed; python tools/entry.py handover entries/peterson-2020 2>&1 | tail -3; sed -n '/^questions/,$p' questions/peterson-2020.yaml | head -5; date -u
```

```
736d735
<    10.60692/8h200-b7f72  Neurophysiologically meaningful motor imagery EEG simulation with applications to data aug
737a737
>    10.60692/8h200-b7f72  Neurophysiologically meaningful motor imagery EEG simulation with applications to data aug
741d740
<    10.5281/zenodo.17980607  An annotated 32-channel EEG dataset of hand and ankle motor tasks for brain-computer inter
742a742
>    10.5281/zenodo.17980607  An annotated 32-channel EEG dataset of hand and ankle motor tasks for brain-computer inter
751d750
<    10.18112/openneuro.ds003810.v2.0.2  Motor Imagery vs Rest - Low-Cost EEG System
752a752
>    10.18112/openneuro.ds003810.v2.0.2  Motor Imagery vs Rest - Low-Cost EEG System
758d757
<    10.60692/8h200-b7f72  Neurophysiologically meaningful motor imagery EEG simulation with applications to data aug
759a759
>    10.60692/8h200-b7f72  Neurophysiologically meaningful motor imagery EEG simulation with applications to data aug
0
440:By signal and filters. In tolerance: readings of 16, per seed. Sub-10 below the MCAT of 56.25: readings of 16, per seed.
441:  filtered 3 pairs          : average 75.32 to 77.95, adopted 75.59, in tolerance [0, 0, 2, 0, 0]; sub-10 57.50 to 60.94, adopted 60.06, below [0, 0, 0, 0, 1]
442:  filtered 2 imagery, 1 rest: average 74.05 to 76.18, adopted 74.51, in tolerance [8, 10, 10, 11, 9]; sub-10 53.37 to 58.88, adopted 58.50, below [10, 9, 8, 10, 10]
[... 20 more lines not kept]
```

**Agent**

The round 1 revision of `peterson-2020-01` is finished. The entry passes its checks and a clean run (24 minutes), and every number in that run matches the ones the conclusions use. Nothing was committed or pushed.

## Outcomes
**No outcome changed, and the verifier agreed with all 16:** 6 reproduced, 1 partially reproduced, 4 not reproduced, 5 blocked. `fig9-subject9-below-mcat` is now marked as resting on an assumption.

**Three of the "not reproduced" outcomes depend on how one sentence is read.** The paper says "The number of spatial filters in CSP was set to 3", and the claims file takes this as 3 pairs. I ran three filters in all as a variant, with three choices of which three:

| Claim | 3 pairs (claims file) | Three filters in all |
|---|---|---|
| CSP accuracy within tolerance | 0 of 16 readings | 8, 8 or 15 of 16 |
| Subject 9 below the threshold | 0 of 16 | 8 to 12 of 16 |
| PTFBCSP above CSP | 13 of 32 | 21 to 26 of 32 |

Because the criterion fixes 3 pairs, I kept the outcomes and asked a reader about it in `questions/peterson-2020.yaml`.

## Added
- **Unfiltered signals:** all three methods were run over every reading and seed.
  - CSP falls within tolerance in 2 of 16 readings.
  - Subject 9 falls below the threshold in 6 of 16.
  - PTFBCSP is still never within tolerance.
- **EMG timing:** the `sub-09` RUN0 EMG file starts about 14 s after the EEG, which explains why the verifier saw no grasps there. Moving the cues by up to 20 s either way leaves at most 2 contaminated trials in any kept subject.
- **Released epochs:** they match the dataset within 0.35 uV, except for 21 of 1,590 trials cut one sample apart.
- **Data searches:** the GitHub, DataCite and Zenodo queries and their results are now printed.
- **Findings:** two new ones, the S09 EMG offset and a question to the paper's authors about the CSP filters and the filtering.

## Corrected
- **Class priors:** the GSDA classifier now includes them. PFBCSP moves from 75.65% to 75.63%, with 19 of 32 readings in tolerance instead of 20.
- **Helper docstring:** it no longer claims a sample-for-sample match with the released epochs.
- **Conclusions:** they now say that:
  - the Figure 8 and 10 results hold only under readings other than the adopted one;
  - the time-frequency result depends on using variance features;
  - the PTFBCSP failure is under assumed GSDA settings;
  - learning the filters on all trials does not explain the paper's values.

## Not done
- **Reference 26 and the RCSP toolbox:** I could not check either. The reference's repository copy asked an earlier run for a login, and the toolbox download led to a Google sign-in page. The paper's own GSDA settings remain unknown.
- **Figures 9 to 11:** they were not supplied, so per-subject values and maps could not be compared.
- **EMG offsets in RUN1 to RUN4:** these cannot be estimated, because those runs contain no grasps.

## End of run

42 turns, 65 minutes, $3.53 at API prices, result: success.
