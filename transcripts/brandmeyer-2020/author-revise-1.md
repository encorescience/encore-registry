# brandmeyer-2020 · author-revise-1 · run 53154662814

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/brandmeyer-2020/verifier-1-report.md; git ls-files | grep -i brandmeyer; ls
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/b65fcsudg.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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
Fri Jan  1 15:01:09 UTC 2027
Two notes on scope. `docs/protocol.md` and `docs/archives/` are not in the working directory, so I followed the instructions in the request. I made only small archive requests: file list, README, participants table, sinfo lists, task scripts and 256-byte headers. No recording was downloaded.

## A. Outcomes (23 claims: 13 tested, 10 blocked)

| Claim | My outcome | Reason |
|---|---|---|
| fig7-nback-rt-group-session-interaction | not_reproduced | Under the best-supported reading, O1(a) with the 1500 ms limit, F(1,108) = 2.47, p = .119 (log of mean: p = .095). The direction matches (NF −0.023, sham +0.003). Single trials give p < .0001, but the criterion prefers (a) when readings disagree (cell 19). |
| fig7-nback-rt-means | partially_reproduced | All four signs agree in every reading. At best 3 of 4 means are within tolerance; sham pre is 2.806 against 2.786. No combination puts all four contrasts on the paper's side of .05 (cell 21). |
| nback-2back-rt-group-difference | not_reproduced (borderline) | With the 1500 ms limit, the interaction has p = .056 (log of mean: .101), and NF vs sham after training has p = .37 (GLM) and .62 (t-test). It falls below .05 only on single trials (.013) or with no limit (.030) (cell 23). |
| table1-nback-correct-condition | reproduced | F(2,238) = 105.2, p < .0001; correct responses fall 273.7 > 247.4 > 226.1 (cell 26). |
| table1-nback-correct-session | reproduced | F(1,238) = 4.75, p = .030, more correct after training. All variants have p < .05 (cell 28). |
| table1-nback-correct-response-type | reproduced | Response F = 12146 and condition × response F = 16.3, both p < .001. The response F is about 13 times the paper's 900.74 (cell 30). |
| table1-nback-correct-no-group-effect | reproduced (depends on the exclusion) | None of the eight group terms has p < .05; the smallest is group × response, .066. With the two copied recordings kept, group × response has p = .037, which would be partially_reproduce
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1000p docs/protocol.md
```

```
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Set an L2 size when you fix OpenBLAS's processor type.** Some entries set
  `OPENBLAS_CORETYPE="Haswell"`, so that every machine rounds the same way.
  With OpenBLAS 0.3.34, which numpy 2.5.2 to 2.6.0 include, that setting
  alone can crash on AMD Zen 4 and 5 processors, and GitHub sometimes assigns
  one. The run then ends in a segmentation fault or a `BrokenProcessPool`
  error. Set `OPENBLAS_L2_SIZE="2048"` as well, before numpy is imported, and
  leave the processor type as it is. The L2 size has no effect on other
  processors. The bug is OpenMathLib/OpenBLAS#6021.
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/brandmeyer-2020-01.yaml
```

```
schema_version: 3
id: brandmeyer-2020-01
datasets:
- archive: openneuro
  id: ds004350
  version: 2.0.0
  doi: 10.18112/openneuro.ds004350.v2.0.0
  relation: primary
paper: doi:10.3389/fnhum.2020.00246
date: 2027-01-01
entry: brandmeyer-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/brandmeyer-2020; cat README.md entry.yaml requirements.in battery.py; ls -la . ../../questions ../../executed ../../paper; python - <<'E'
import json
for i,c in enumerate(json.load(open('reproduce_brandmeyer_2020.ipynb'))['cells']):print(f"\n##### {i} {c['cell_type']} {c.get('id')}");print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (111.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blirffehf.txt

Preview (first 2KB):
# Brandmeyer & Delorme (2020) from OpenNeuro ds004350

Tests the findings of [Brandmeyer & Delorme (2020)](https://doi.org/10.3389/fnhum.2020.00246) that can be tested on
[OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapshot 2.0.0. It holds the behaviour and
64-channel EEG of 24 participants in three tasks (n-back, SART, local-global) before and after eight days of frontal midline
theta neurofeedback or sham feedback. The training recordings are not in it.

| Claim | Outcome |
|---|---|
| N-back reaction times change differently in the two groups | Not reproduced (rests on an assumption) |
| Mean n-back reaction times of Figure 7 | Partially reproduced |
| 2-back reaction times faster with neurofeedback than sham | Not reproduced (rests on an assumption) |
| Correct n-back responses fall with memory load | Reproduced |
| Correct n-back responses differ between sessions | Reproduced |
| Correct n-back responses depend on response type, and load acts differently on the two | Reproduced |
| No group effect on correct n-back responses | Reproduced |
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blirffehf.txt; wc $F; head -c 29000 $F
```

```
1759  14938 114075 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blirffehf.txt
# Brandmeyer & Delorme (2020) from OpenNeuro ds004350

Tests the findings of [Brandmeyer & Delorme (2020)](https://doi.org/10.3389/fnhum.2020.00246) that can be tested on
[OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapshot 2.0.0. It holds the behaviour and
64-channel EEG of 24 participants in three tasks (n-back, SART, local-global) before and after eight days of frontal midline
theta neurofeedback or sham feedback. The training recordings are not in it.

| Claim | Outcome |
|---|---|
| N-back reaction times change differently in the two groups | Not reproduced (rests on an assumption) |
| Mean n-back reaction times of Figure 7 | Partially reproduced |
| 2-back reaction times faster with neurofeedback than sham | Not reproduced (rests on an assumption) |
| Correct n-back responses fall with memory load | Reproduced |
| Correct n-back responses differ between sessions | Reproduced |
| Correct n-back responses depend on response type, and load acts differently on the two | Reproduced |
| No group effect on correct n-back responses | Reproduced |
| No behavioural change in the SART | Reproduced |
| No behavioural change in the local-global task | Not reproduced |
| Gamma power rises in the 2-back with neurofeedback | Not reproduced (it falls) |
[... 554 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blirffehf.txt; tail -c +29001 $F | head -c 29000
```

```
er runner  5199 Jan  1 14:53 clark-2026.yaml
-rw-r--r--  1 runner runner  3082 Jan  1 14:53 coen-cagli-2015.yaml
-rw-r--r--  1 runner runner  2126 Jan  1 14:53 cogno-2023.yaml
-rw-r--r--  1 runner runner  1980 Jan  1 14:53 collins-2025.yaml
-rw-r--r--  1 runner runner  2475 Jan  1 14:53 collomb-clerc-2023.yaml
-rw-r--r--  1 runner runner  1201 Jan  1 14:53 costabile-2023.yaml
-rw-r--r--  1 runner runner  2577 Jan  1 14:53 cowley-2024.yaml
-rw-r--r--  1 runner runner  4695 Jan  1 14:53 cross-2024.yaml
-rw-r--r--  1 runner runner  4018 Jan  1 14:53 cserpan-2021.yaml
-rw-r--r--  1 runner runner  8867 Jan  1 14:53 curic-2024.yaml
-rw-r--r--  1 runner runner  1268 Jan  1 14:53 dalley-2026.yaml
-rw-r--r--  1 runner runner  4690 Jan  1 14:53 dana-2016.yaml
-rw-r--r--  1 runner runner  1782 Jan  1 14:53 dard-2022.yaml
-rw-r--r--  1 runner runner  3453 Jan  1 14:53 daste-2025.yaml
-rw-r--r--  1 runner runner  5292 Jan  1 14:53 daume-2024-phase.yaml
-rw-r--r--  1 runner runner  4788 Jan  1 14:53 daume-2024.yaml
-rw-r--r--  1 runner runner  1908 Jan  1 14:53 day-2011.yaml
-rw-r--r--  1 runner runner  1965 Jan  1 14:53 decramer-2019.yaml
-rw-r--r--  1 runner runner  4065 Jan  1 14:53 deweese-2004.yaml
-rw-r--r--  1 runner runner  5442 Jan  1 14:53 dias-2025.yaml
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blirffehf.txt; tail -c +58001 $F | head -c 29000
```

```
ses-pre, NB2: {len(a)} and {len(b)} events, same onsets and codes:",
          bool(np.array_equal(a.onset, b.onset) and np.array_equal(a.value, b.value)))
src = [f"sourcedata/{p}/{p}1_{t}_BDFdata_Testdata-Deci.bdf" for pair in names.values() for p in pair[::-1] for t in ("NB1", "NB2", "NB3")]
src += ["sourcedata/CH/CH1_NB2_BDFdata_Testdata-Deci.bdf(bad)", "sourcedata/GE/GE1_NB2_1_BDFdata_Testdata-Deci.bdf"]
head = pd.DataFrame([bt.bdf_header(files, n) for n in src])
print("\nHeaders of the source files (date dd.mm.yy; CC is sub-006, CH sub-007, DR sub-009, GE sub-012):")
print(head.to_string(index=False))
same = pd.Series({n: f["id"] for n, f in files.items() if n.startswith("sourcedata")})
print("\nSource files with the same checksum:", [list(v.index.str.split("/").str[-1]) for _, v in same.groupby(same) if len(v) > 1])
for tag in ("1.0.0", "1.1.1", "1.1.2"):
    old = bt.list_files(tag)
    n = (lambda s: bt.path(s, "pre", "NB2", "events.tsv")) if tag == "1.1.2" else (lambda s: f"sub-{s}/ses-1/eeg/sub-{s}_ses-1_task-NB_run-2_events.tsv")
    on = lambda s: pd.read_csv(io.BytesIO(bt.fetch(old[n(s)])), sep="\t").onset.to_numpy()
    print(f"snapshot {tag}: same onsets in sub-7 and sub-6:", np.array_equal(on(7), on(6)), "; sub-12 and sub-9:", np.array_equal(on(12), on(9)))

fig, axes = plt.subplots(2, 2, figsize=(10, 4.6), sharex=True, constrained_layout=True)
t = np.arange(512) / 256
for row, ((s, _, _), o) in zip(axes, bt.COPIES.items()):
    for ax, task, title in ((row[0], "NB2", "2-back, pre: one recording, filed twice"), (row[1], "NB1", "1-back, pre: two recordings (what right looks like)")):
        tr = {}
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blirffehf.txt; tail -c +87001 $F
```

```
5.4, 3), constrained_layout=True)
o = dd.sort_values()
ax.bar(range(len(o)), o, 0.75, color=[COLOR[g] for g, _ in o.index]); ax.axhline(0, color="#333", lw=1)
ax.set_xticks(range(len(o)), [s for _, s in o.index], fontsize=7); ax.set_xlabel("participant"); ax.set_ylabel("change in correct responses")
ax.set_title("Correct n-back responses, post minus pre, three levels summed")
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=COLOR[g]) for g in COLOR], labels=list(COLOR), frameon=False)
plt.show()

##### 33 markdown cell-33
**Result: reproduced.** The session effect is F(1, 238) = 4.75, p = 0.030 (paper 8.60, p = .0037), and it is below 0.05 under every
variant. There are more correct responses after training, 13.9 more of 840 on average, and more in 18 of 22 participants. The
effect is weaker than the paper's on raw counts, where missing letters in sub-004 after training lower the count, and close to it
per 280 letters with the copies in (F = 8.38).

##### 34 markdown cell-34
**Claim table1-nback-correct-response-type.** "The number of correct n-back responses depends on response type (hit or true
negative), and the effect of memory load differs between the two types."

##### 35 code cell-35
for e, pf in (("resp", "900.74, printed with 2 df"), ("cond:resp", "17.82")):
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; pwd; cat claims/brandmeyer-2020.yaml; ls questions executed executed/* paper | head -60; git log --oneline | head -3; grep -n "verifications" -A30 attempts/*.yaml | head -80
```

```
<persisted-output>
Output too large (47KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/blbf9p8ql.txt

Preview (first 2KB):

# Claims for Brandmeyer & Delorme (2020), Frontiers in Human Neuroscience 14:246, "Closed-Loop
# Frontal Midline Theta Neurofeedback: A Novel Approach for Training Focused-Attention Meditation",
# doi:10.3389/fnhum.2020.00246. Dataset OPENNEURO:ds004350.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC7344173, JATS flattened), in
# paper/10.3389-fnhum.2020.00246.txt: main text, Materials and Methods, Table 1 and the figure
# legends. The footnote of Table 1, lost in the flattening, was read in the JATS at Europe PMC. No PDF
# was supplied; Figures 5 to 8 were read as images at the publisher's site, because they print numbers
# and labels found nowhere in the text (p-values in Figure 7, the 30-45 Hz band in Figure 8). Values
# read off an image are marked so. The supplement is one video of a feedback block (Video_1.mov);
# no result rests on it and it was not viewed.
#
# Code read. https://github.com/arnodelorme/neurofeedbacklab, HEAD d15ae199 (2026-04-23), and the
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,150p claims/brandmeyer-2020.yaml; ls -R executed | head -30; ls questions | grep brandm; cat questions/README.md; ls schemas; grep -ln "^verifications" attempts/*.yaml | tail -5
```

```
# 2048 Hz, 64 channels on days 1 and 8 and 8 channels (Fpz, Fz, F7, F8, Cz, P7, P8, Oz) on days 2 to 7.
# On day 1 (pre, before training) and day 8 (post, after training), an executive functioning battery
# with 64-channel EEG.
#   n-back: letters A to D, 1, 2 and 3-back, 280 stimuli per condition, 1 s on and 500 ms fixation,
#     space bar on targets within 1500 ms, reaction times recorded.
#   SART: digits 0 to 9 for 400 ms, 2 s inter-stimulus interval, 250 digits, press for all but 3.
#   Local-global: H or T made of small Hs or Ts, congruent or incongruent, shown until the response,
#     4 runs of 50 trials; runs 1 and 3 attend to the large letter, runs 2 and 4 to the small letters.
#
# Where the data are. The title and description of ds004350 on the archive name the three battery
# tasks, two sessions, 24 participants. They do not name the eight days of training recordings. The
# paper's Data Availability Statement points to OpenNeuro ds001787, which the archive describes as
# another study (meditation with interruptions about every 2 minutes). So no public source is known
# here for the training recordings. Claims on training carry the default `data`, as the paper
# describes recording them. All comparisons of groups need to know who was in which group.
#
# Methods fixed by the paper, cited in the criteria.
# M1 Behaviour GLM (Results, Behavioral Results on Executive Functioning Tasks; Table 1). A general
#    linear model with group, condition (1, 2, 3-back), session (pre, post), response type (hit, true
#    negative) and all their interactions, and subject as a factor nested in group. Table 1 fixes the
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/brandmeyer-2020.yaml'))
for x in c['claims']:
  if any(k in x['id'] for k in('rt','table1','sart','local','gamma')): print(x['id'],'\n  CRIT:',x.get('criterion'),'\n')
E
python3 - <<'E'
import json,glob
p=[x for x in glob.glob('executed/brandmeyer-2020/**/*.ipynb',recursive=True)];print(p)
p=[x for x in p if 'handover' not in x][0]
for i,c in enumerate(json.load(open(p))['cells']):
  for o in c.get('outputs',[]):
    t=o.get('text') or o.get('data',{}).get('text/plain')
    if t: print('## OUT',i); print(''.join(t)[:6000])
E
```

```
<persisted-output>
Output too large (52KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/bpnmowe0i.txt

Preview (first 2KB):
nonresponders-quarter 
  CRIT: The tolerance is zero because this is a count of participants. Which values are compared with which mean is open. Readings are (a) each participant's total theta power against the mean and SD over participants (Results); (b) each participant's daily scores against the mean and SD of the daily scores of the group (Figure 5B legend). Under (a) the count cannot be 3, as at most one of 12 values, or two of the 24 of both groups, can lie 3 SD from their own mean. Reproduced when one reading gives exactly 3. 

strategy-self-report 
  CRIT: Counts of participants from the daily question asked after training (Methods, same paragraph), so the tolerance is zero. Reproduced when both counts match. The wording of the question and how eight daily answers become one per participant are not given. 

fig7-nback-rt-group-session-interaction 
  CRIT: Log reaction times of correct responses (hits) over the 1, 2 and 3-back conditions, in the GLM of M1 without response type, that is group, condition, session, their interactions and subject nested in group. The paper prints no F or p for the interaction. Reproduced when the group by session interaction has p < 0.05 and the post minus pre change is lower (faster) in the neurofeedback group than in the sham group. Readings as in O1, no cleaning (O2); when they disagree, O1 (a) is the one the paper supports best. 

fig7-nback-rt-means 
  CRIT: The same reaction times as fig7-nback-rt-group-session-interaction, averaged per group and session. The tolerance is the error bar drawn in Figure 7, about 0.0075 in all four bars. The log base and unit follow from the axis (O1). Contrasts as in O3. Reproduced when, under one combination of the readings of O1 and O3, all four means are within 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; f=$(grep -ln "^verifications" attempts/*.yaml | tail -1); echo $f; sed -n '/^verifications/,$p' $f | head -90; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*'):
  if 'attempt' in f: 
    s=json.load(open(f)) if f.endswith('json') else None
    if s: print(json.dumps(s['properties'].get('verifications'),indent=1)[:5000])
E
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/bpnmowe0i.txt; head -c 27000 $F | tail -c +900
```

```
orrect responses (hits) over the 1, 2 and 3-back conditions, in the GLM of M1 without response type, that is group, condition, session, their interactions and subject nested in group. The paper prints no F or p for the interaction. Reproduced when the group by session interaction has p < 0.05 and the post minus pre change is lower (faster) in the neurofeedback group than in the sham group. Readings as in O1, no cleaning (O2); when they disagree, O1 (a) is the one the paper supports best. 

fig7-nback-rt-means 
  CRIT: The same reaction times as fig7-nback-rt-group-session-interaction, averaged per group and session. The tolerance is the error bar drawn in Figure 7, about 0.0075 in all four bars. The log base and unit follow from the axis (O1). Contrasts as in O3. Reproduced when, under one combination of the readings of O1 and O3, all four means are within tolerance and the four contrasts fall on the same side of p = 0.05 with the same signs. Partially reproduced when the signs of all four differences agree but a mean or a contrast does not. 

nback-2back-rt-group-difference 
  CRIT: The Results report the effect over all n-back conditions and give no test for 2-back alone. Log reaction times of hits in the 2-back condition, per subject and session (O1, O2). Readings are (a) the group by session interaction of the GLM restricted to 2-back (group, session, subject nested in group); (b) neurofeedback against sham after training, in 2-back, as the contrasts of O3. Reproduced when one reading has p < 0.05 with the neurofeedback group faster, or speeding more, than the sham group. 

table1-nback-correct-condition 
  CRIT: GLM of M1 on the number of correct responses per subject, condition, session and response type. Reproduced when the condition effect has p < 0.05 and the mean number of correct responses falls from 1-back to 2-back to 3-back. The F value is reported beside the paper's. 

table1-nback-correct-session 
  CRIT: Same GLM as table1-nback-correct-condition. R
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c646a49-cd97-4ddb-819e-812a12d7c4fb/tool-results/bpnmowe0i.txt; tail -c +27001 $F
```

```
4.8117   20.0 0.0403    -0.0381      -0.0020             -0.0125     0.2738        0.5680
 (a) mean of logs, 1500 ms, with copies             3.7393   22.0 0.0661    -0.0326      -0.0015             -0.0108     0.3537        0.6192
               (a) log of mean, 1500 ms             2.9630   20.0 0.1006    -0.0325      -0.0072             -0.0056     0.5817        0.7900
              (a) log of mean, no limit             3.3075   20.0 0.0840    -0.0346       0.0070             -0.0223     0.1632        0.4292
     (a) log of mean, no limit, no gaps             3.5989   20.0 0.0724    -0.0346      -0.0075             -0.0078     0.4268        0.7127
  (a) log of mean, 1500 ms, with copies             2.5877   22.0 0.1220    -0.0294      -0.0072             -0.0056     0.5749        0.7900
             (b) single trials, 1500 ms             6.1799 2163.0 0.0130    -0.0321      -0.0018             -0.0091     0.2713           NaN
            (b) single trials, no limit             8.5163 2172.0 0.0036    -0.0336       0.0031             -0.0155     0.0700           NaN
(b) single trials, 1500 ms, with copies             5.5672 2277.0 0.0184    -0.0294      -0.0018             -0.0098     0.2380           NaN

Participants with both sessions: {'NF': 10, 'sham': 12} ; faster after training: {'NF': 9, 'sham': 8}

## OUT 25
<Figure size 800x330 with 2 Axes>
## OUT 29
GLM on the number of correct responses, copies left out: 284 values
                     df  dfe           F       p  partial_eta2  paper F  paper p
effect                                                                          
group                 1  238      0.0128  0.9100        0.0001     0.36   0.5516
cond                  2  238    105.1556  0.0000        0.4691   127.36   0.0000
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import sys,json,urllib.request
sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt
f=bt.list_files()
print(bt.fetch(f['README']).decode()[:6000])
for n in f:
    if n.startswith('sourcedata/GE') or '(bad)' in n or n.startswith('sourcedata/CH') or n.startswith('code/'): print(n,f[n]['size'])
    if 'sub-011' in n and 'NB2' in n: print(n,f[n]['size'])
    if 'sub-018' in n and 'SART' in n: print(n,f[n]['size'])
c=bt.cleaning_lists(f)
for k in [(11,'pre','NB2'),(18,'pre','SART'),(12,'pre','NB2')]: 
    print(k,c[k]['name'],len(c[k]['maps']),c[k]['ranges'],c[k]['bad'])
nm=c[11,'pre','NB2']['name']; nm2=c[18,'pre','SART']['name']
for n in f:
    if n.startswith(f'sourcedata/{nm}/') or n.startswith(f'sourcedata/{nm2}/'): print(n,f[n]['size'])
E
which python uv; ls ~/.cache 2>/dev/null; sed -n 1,80p tools/entry.py; python $TMPDIR/p.py
```

```
Exit code 1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
claude
claude-cli-nodejs
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; uv venv -q $TMPDIR/v --python 3.13 && uv pip install -q --python $TMPDIR/v/bin/python -r entries/brandmeyer-2020/requirements.lock.txt ipykernel nbconvert 2>&1 | tail -3
sed -i 's/^for n in f:$/for n in sorted(f):/' $TMPDIR/p.py; $TMPDIR/v/bin/python $TMPDIR/p.py
```

```
/tmp/claude-1001
## Executive Functioning Tasks

The data of this dataset was collected as part of an executive functioning battery consisting of three separate tasks: 

1) N-Back (NB)

2) Sustained Attention to Response Task (SART)

3) Local Global (LG)

The original experiment details in which these tasks were conducted in addition to can be read about here (https://doi.org/10.3389/fnhum.2020.00246).

**Experiment Design:** Two sessions of each task were conducted on the first and last day of the neurofeedback experiment with 24 participants (mentioned above).

**[N-Back (NB)]** Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back. The visual stimuli consisted of a sequence of 4 letters (A, B, C, D) presented black on a gray background. Participants observed stimuli on a visual display and responded using the spacebar on a provided keyboard. In the 1-back condition, the target was any letter identical to the trial immediately preceding one. In the 2-back and 3-back conditions, the target was any letter that was presented two or three trials back, respectively. The stimuli were presented on a screen for a duration of 1 s, after which a fixation cross was presented for 500 ms. Participants responded to each stimulus by pressing the spacebar with their right hand upon target presentation. If no spacebar was pressed within 1500 ms of the stimulus presentation, a new stimulus was presented. Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool.

**[Sustained Attention to Response Task (SART)]** Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 - the same digit could not be presented twice in a row) and instructed to press the spacebar for each digit, except for when presented with the digit 3. Each number was presented for 400 ms in white on a gray background. The inter-stimulus 
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import sys,io
sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt, numpy as np, scipy.io
f=bt.list_files()
for n in ['sourcedata/GE/GE1_NB2_1BDFdata_Testdata-Deci.bdf','sourcedata/GE/GE1_SART1_BDFdata_Testdata-Deci.bdf','sourcedata/GE/GE_BDFdata_Testdata.bdf','sourcedata/MA/MA1_SART_BDFdata_Testdata-Deci.bdf','sourcedata/FL/FL1_NB2_BDFdata_Testdata-Deci.fdt']:
    print('\n##',n,bt.fetch(f[n],0,256)[:200])
def mat(n):
    m=scipy.io.loadmat(io.BytesIO(bt.fetch(f[n])),squeeze_me=True,struct_as_record=False)
    print('\n==',n,{k:(type(v).__name__,getattr(v,'shape','')) for k,v in m.items()})
    e=m.get('EEG',None); g=(lambda k:getattr(e,k,None)) if e is not None else m.get
    for k in ('setname','filename','filepath','nbchan','pnts','srate','xmax','comments','history','subject'): print(k,':',str(g(k))[:600])
    ev=g('event'); 
    if ev is not None and np.size(ev):
        ty=[str(x.type) for x in np.atleast_1d(ev)]; print(len(ty),ty[:30]); import collections; print(collections.Counter(ty).most_common(12)); print([x.latency for x in np.atleast_1d(ev)[:5]])
    return m
ms={}
for n in ['sourcedata/GE/GE1_NB2_1BDFdata_Testdata-Deci.bdf','sourcedata/GE/GE1_SART1_BDFdata_Testdata-Deci.bdf','sourcedata/MA/MA1_SART_BDFdata_Testdata-Deci.bdf']:
    try: ms[n]=mat(n)
    except Exception as x: print(n,repr(x))
c=bt.cleaning_lists(f)
for a,b in((7,6),(12,9)):
    A,B=c[a,'pre','NB2'],c[b,'pre','NB2']
    print(a,b,'ranges',A['ranges'],B['ranges'],'bad',A['bad'],B['bad'],'maps',[len(x) for x in A['maps']],[len(x) for x in B['maps']])
    if A['maps'] and B['maps'] and len(A['maps'][0])==len(B['maps'][0]): print(np.corrcoef(A['maps'],B['maps'])[:len(A['maps']),len(A['maps']):].round(3))
E
$TMPDIR/v/bin/python $TMPDIR/q.py
grep -n "GE\b\|FL1\|sub.*11\|18\|bad\|exclu" -i <($TMPDIR/v/bin/python -c "
import sys;sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt;f=bt.list_files();print(bt.fetch(f['code/bids_script.m']).decode('utf8','replace'))") | head -60
```

```
## sourcedata/GE/GE1_NB2_1BDFdata_Testdata-Deci.bdf b'MATLAB 5.0 MAT-file, Platform: MACI64, Created on: Thu May 12 12:35:33 2016                                         \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00\xd0\xf0\xd2\x00\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xa8\x02\x00\x00setname\x00'

## sourcedata/GE/GE1_SART1_BDFdata_Testdata-Deci.bdf b'MATLAB 5.0 MAT-file, Platform: MACI64, Created on: Thu Jul 28 22:52:52 2016                                         \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00\xd0\xca@\x00\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xa8\x02\x00\x00setname\x00'

## sourcedata/GE/GE_BDFdata_Testdata.bdf b'\xffBIOSEMIGrace_day8_LG                                                                                                                                                   05.11.1510.07.2816896   24BIT   '

## sourcedata/MA/MA1_SART_BDFdata_Testdata-Deci.bdf b'MATLAB 5.0 MAT-file, Platform: MACI64, Created on: Wed Jul 27 21:32:55 2016                                         \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00P\xd2\x8c\x01\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xa8\x02\x00\x00setname\x00'

## sourcedata/FL/FL1_NB2_BDFdata_Testdata-Deci.fdt b'\xc20M\xc0\x12\x93E\xc0BP\xde\xbf\xb8\xcf\xff\xbf\x9f\xb8\xa3\xbf\xfa\x00\x11?\x88\x16\x05?J\xca\xc4\xbe\xf0\x17\xa6=\xc1v\xac\xbf\xc8&\xe0\xbf\xf8\xd1\x9c\xbf\xc1\xc3\n\xc0k\xfd\x0e\xbf\xda\xa2\x97\xc0\x8f\x15\xdb\xbf\xb8\xf5\x14@\x18\xed\x88\xbf\xa7\xc23\xbf\xe0\t\xd0A\x83a\xb7\xbf
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import sys,io
sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt, numpy as np, scipy.io, collections
f=bt.list_files()
L=lambda n: scipy.io.loadmat(io.BytesIO(bt.fetch(f[n])),squeeze_me=True,struct_as_record=False)
ev=bt.all_events(f)
# dup check
sig=collections.defaultdict(list)
for k,e in ev.items(): sig[tuple(e.onset[:60].round(3))].append(k)
print('dups',[v for v in sig.values() if len(v)>1])
sid=collections.defaultdict(list)
for n,x in f.items():
    if n.endswith('.set'): sid[x['id']].append(n)
print('dup set ids',[v for v in sid.values() if len(v)>1])
# sub-011
X,ch,_,_=bt.read_set(f[bt.path(11,'pre','NB2')]); print('set',X.shape)
F=np.frombuffer(bt.fetch(f['sourcedata/FL/FL1_NB2_BDFdata_Testdata-Deci.fdt']),'<f4').reshape(-1,64).T
print('fdt',F.shape,'set mean',np.abs(X.mean(1))[:4],'fdt mean',np.abs(F.mean(1))[:4],np.median(abs(X.mean(0))),np.median(abs(F.mean(0))))
n=min(X.shape[1],F.shape[1])
print('corr per chan (first 5)',[np.corrcoef(X[i,5000:n-5000],F[i,5000:n-5000])[0,1].round(3) for i in range(5)], 'max abs diff',np.abs(X[:,:n]-F[:,:n]).max())
for s in range(1,25):
    for ses in('pre','post'):
        Y=bt.read_set(f[bt.path(s,ses,'NB2')])[0]
        m=np.median(abs(Y.mean(1))); 
        if m<500 or s in(11,): print('NB2 offsets small',s,ses,m,np.median(abs(Y.mean(0))))
Y=bt.read_set(f[bt.path(18,'pre','SART')])[0]; M=L('sourcedata/MA/MA1_SART_BDFdata_Testdata-Deci.bdf')['EEG']
print('sub18',Y.shape,M.data.shape,np.abs(Y[:,:M.data.shape[1]]-M.data[:Y.shape[0],:Y.shape[1]]).max())
# own NB2 of sub-12
g=L('sourcedata/GE/GE1_NB2_1BDFdata_Testdata-Deci.bdf')['EEG']
print(g.data.shape,[c.labels for c in g.chanlocs] if np.size(g.chanlocs) else None, g.data[:3,:3])
t=np.array([x.latency for x in g.event],float); ty=np.array([str(x.type) for x in g.event])
s=np.flatnonzero(ty!='8'); print('letters',len(s),'gap s',np.median(np.diff(t[s]))/256, 'span',t[s][[0,-1]]/256)
for nb in(1,2,3):
    le=ty[s]; tar=np.zeros(len(s),bool); tar[nb:]=le[nb:]==le[:-nb]
    ans=np.array([i+1<len(ty) and ty[i+1]=='8' for i in s]); print(nb,'targets',tar.sum(),'hit',(ans&tar).sum(),'FA',(ans&~tar).sum())
# match against any events table?
inv=dict(zip('ABCD','1234'))
seq=''.join(ty[s]); 
for k,e in ev.items():
    if k[2][:2]=='NB':
        q=''.join(inv.get(v,'') for v in e.value.astype(str))
        if seq[:40] in q: print('same letters as',k)
# authors' lists
c=bt.cleaning_lists(f); names=ch
for a,b in((7,6),(12,9)):
    A,B=c[a,'pre','NB2'],c[b,'pre','NB2']
    ga=[x for x in names if x not in A['bad']]; gb=[x for x in names if x not in B['bad']]; co=[x for x in names if x in ga and x in gb]
    for i,m in enumerate(A['maps']):
        print(a,i,[round(np.corrcoef(m[[ga.index(x) for x in co]],w[[gb.index(x) for x in co]])[0,1],3) for w in B['maps']])
# any other shared range lists
r=collections.defaultdict(list)
for k,v in c.items():
    if v['ranges']: r[tuple(v['ranges'])].append(k)
print('shared ranges',[v for v in r.values() if len(v)>1])
print({k:c[7,'pre',k[2]]['ranges'] for k in c if k[0]==7 and k[1]=='pre'})
print(bt.fetch(f['code/tasks/README.md']).decode(), bt.fetch(f['code/README.md']).decode())
print(bt.fetch(f['code/tasks/nback.m']).decode('utf8','replace')[:6500])
E
$TMPDIR/v/bin/python $TMPDIR/r.py
```

```
dups [[(6, 'pre', 'NB2'), (7, 'pre', 'NB2')], [(9, 'pre', 'NB2'), (12, 'pre', 'NB2')]]
dup set ids []
set (64, 118272)
fdt (64, 118272) set mean [2.0184338 2.367938  1.0983378 0.7272468] fdt mean [2.0184338 2.367938  1.0983378 0.7272468] 4.3306355 4.3306355
corr per chan (first 5) [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)] max abs diff 0.0
NB2 offsets small 11 pre 1.2372351 4.3306355
NB2 offsets small 11 post 3581.0044 19238.246
sub18 (64, 97792) (64, 97792) 0.0
(71, 47104) ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8', 'A9', 'A10', 'A11', 'A12', 'A13', 'A14', 'A15', 'A16', 'A17', 'A18', 'A19', 'A20', 'A21', 'A22', 'A23', 'A24', 'A25', 'A26', 'A27', 'A28', 'A29', 'A30', 'A31', 'A32', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9', 'B10', 'B11', 'B12', 'B13', 'B14', 'B15', 'B16', 'B17', 'B18', 'B19', 'B20', 'B21', 'B22', 'B23', 'B24', 'B25', 'B26', 'B27', 'B28', 'B29', 'B30', 'B31', 'B32', 'GSR1', 'GSR2', 'Erg1', 'Erg2', 'Resp', 'Plet', 'Temp'] [[-21671.756 -21680.225 -21682.006]
 [-20605.479 -20609.572 -20608.51 ]
 [-16402.516 -16431.422 -16410.766]]
letters 110 gap s 1.5625 span [ 12.046875 182.484375]
1 targets 22 hit 8 FA 27
2 targets 34 hit 31 FA 4
3 targets 25 hit 6 FA 29
7 0 [np.float64(0.993), np.float64(0.157), np.float64(-0.081), np.float64(-0.05), np.float64(0.015)]
7 1 [np.float64(-0.992), np.float64(-0.215), np.float64(0.064), np.float64(0.06), np.float64(-0.02)]
12 0 [np.float64(1.0)]
12 1 [np.float64(0.278)]
12 2 [np.float64(0.017)]
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
p='entries/brandmeyer-2020/battery.py'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''FS = 256

''','''# what is left of sub-012's own 2-back before training: 184 s saved as a MATLAB file, and a 77 s BDF file
OWN_12 = ("sourcedata/GE/GE1_NB2_1BDFdata_Testdata-Deci.bdf", "sourcedata/GE/GE1_NB2_1_BDFdata_Testdata-Deci.bdf")
FS = 256

''')
rep('''# ---------------------------------------------------------------- trials
''','''def _codes_to_events(sample, code):
    """An events table like the dataset's, from trigger codes (1 to 4 letters A to D, 8 the space bar; code/tasks/nback.m)."""
    value = np.array([dict(zip("1234", "ABCD")).get(str(c), "rt" if str(c) == "8" else "") for c in code])
    ok = value != ""
    return pd.DataFrame(dict(value=value[ok], sample=np.asarray(sample, float)[ok], response_type=None, stimulus=None))


def mat_struct(rec):
    """The EEGLAB structure of a source file that is named .bdf but is a MATLAB file."""
    return scipy.io.loadmat(io.BytesIO(fetch(rec)), squeeze_me=True, struct_as_record=False)["EEG"]


def mat_events(eeg):
    return _codes_to_events([e.latency for e in eeg.event], [e.type for e in eeg.event])


def bdf_events(rec):
    """Events from the trigger (last) channel of a small source BDF file with 1 s records at 256 Hz."""
    b = fetch(rec)
    n = int(b[252:256])
    d = np.frombuffer(b[256 * (n + 1):], np.uint8)
    d = d[:len(d) // (n * FS * 3) * n * FS * 3].reshape(-1, n, FS, 3)[:, -1].reshape(-1, 3)
    code = d[:, 0].astype(int)
    on = np.flatnonzero((np.diff(code, prepend=code[0]) != 0) & (code > 0))
    return _codes_to_events(on + 1, code[on])


# ---------------------------------------------------------------- trials
''')
rep('''def spline_matrix(''','''def map_checks(maps, xyz):
    """Does the listed channel order fit the maps? Each electrode's value is predicted from the others by spherical
    splines; the correlation of predicted and listed values, for the order used and for the map moved by one channel."""
    A = np.array(maps).T
    W = np.zeros((len(xyz), len(xyz)))
    for i in range(len(xyz)):
        o = np.arange(len(xyz)) != i
        W[i, o] = spline_matrix(xyz[o], xyz[i:i + 1])[0]
    r = lambda M: [float(np.corrcoef(a, b)[0, 1]) for a, b in zip(M.T, (W @ M).T)]
    return r(A), r(np.roll(A, 1, axis=0))


def spline_matrix(''')
rep('''    X, names, xyz, fs = read_set(rec)
''','''    X, names, xyz, fs = read_set(rec["like"] if "like" in rec else rec)
    if "like" in rec:             # sub-012's own 2-back: Biosemi order A1 to B32, the order of the .set files
        m = mat_struct(rec)
        X, fs = m.data[:64], float(m.srate)
''')
rep('''    I = np.eye(64)[:, good]
''','''    if fits:
        out["map_r"], out["map_r_moved"] = map_checks(clean["maps"], xyz[good])
        A = np.array(clean["maps"]).T
        act = np.linalg.lstsq(A, (X - Y)[:, keep], rcond=None)[0]     # time courses of the removed components
        front = X[[gn.index(c) for c in ("Fp1", "Fpz", "Fp2", "AF7", "AF8") if c in gn]][:, keep].mean(0)
        out["front_r"] = [float(abs(np.corrcoef(a, front)[0, 1])) for a in act]
        out["maps"] = [(gn, m) for m in clean["maps"]]
    I = np.eye(64)[:, good]
''')
rep('''            out[lab, r] = band_db(spectra(Z, st))
''','''            P = spectra(Z, st)
            out[lab, r] = band_db(P)
            if r == "a" and task == "NB2":
                out["spectrum", lab] = (10 * np.log10(P[:, 1:101])).astype(np.float32)    # 1 to 100 Hz
''')
open(p,'w').write(s)
E
python $TMPDIR/edit.py
cat > $TMPDIR/stage.py <<'E'
import os,sys,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    t=time.time(); f=bt.list_files(); ev=bt.all_events(f); c=bt.cleaning_lists(f); g=bt.groups(f)
    tr={k:bt.nback_trials(e,int(k[2][2])) if k[2][:2]=='NB' else bt.sart_trials(e) if k[2]=='SART' else bt.lg_trials(e) for k,e in ev.items()}
    own=bt.mat_events(bt.mat_struct(f[bt.OWN_12[0]])); b2=bt.bdf_events(f[bt.OWN_12[1]])
    for e in(own,b2): 
        d=bt.nback_trials(e,2); print(len(d),d.target.sum(),d.hit.sum(),(~d.target&d.answered).sum(),d.rt[d.hit].median(),''.join(e.value[e.value!='rt']))
    tasks=sys.argv[1:]
    jobs=[(f[bt.path(*k)],k,tr[k],c[k]) for k in ev if k[2] in tasks]
    if 'NB2' in tasks:
        bad=c[12,'pre','NB1']['bad']|c[12,'pre','NB3']['bad']; print('bad in NB1/NB3',c[12,'pre','NB1']['bad'],c[12,'pre','NB3']['bad'])
        jobs.append((dict(f[bt.OWN_12[0]],like=f[bt.path(12,'pre','NB1')]),(12,'own','NB2'),bt.nback_trials(own,2),dict(bad=bad,ranges=[],maps=[])))
    with ProcessPoolExecutor(4) as p: eeg={o['key']:o for o in p.map(bt.eeg_measures,jobs)}
    pickle.dump(dict(eeg=eeg,tr=tr,ev=ev,c=c,g=g,own=own,b2=b2),open(f"{os.environ['TMPDIR']}/{'_'.join(tasks)}.pkl",'wb')); print(len(eeg),time.time()-t)
E
time $TMPDIR/v/bin/python $TMPDIR/stage.py NB2; date -u
```

```
110 34 31 4 828.125 CBDBDBACCCABDACCCCCADCDBDADABAACBCACCDBDBBACDADCDAADACCCBABBACBCBABBACBCCADCBACACCDBDDADBCCDBBBADABCBAABBDBDAB
38 8 6 0 949.21875 CDDAACCBABDDCDCBAADABAABBBCBBACADCCBAD
bad in NB1/NB3 set() set()
49 27.740402460098267

real	0m29.026s
user	1m9.695s
sys	0m17.382s
Fri Jan  1 15:04:10 UTC 2027
```

**Agent**

Sub-012's own 2-back comes to 148 letters in two parts, with 37 of 42 targets hit. I'm running the gamma analyses on the saved 2-back results now, while the other two tasks process alongside.

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import os,sys,pickle,zlib
sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt,numpy as np,pandas as pd
from scipy import stats
D=pickle.load(open(os.environ['TMPDIR']+'/NB2.pkl','rb')); eeg,g=D['eeg'],D['g']; names=eeg[1,'pre','NB2']['names']
assert eeg[12,'own','NB2']['names']==names
ix=lambda l:[names.index(c) for c in l]; NAMED=["AFz","Fz","C5","C3","CP5","CP3","TP7"]
def change(rd=('ica','a'),band='gamma',copies=False,skip=(),own=False):
    o={'NF':[],'sham':[]}
    for s in range(1,25):
        if s in skip: continue
        pre=(s,'pre','NB2')
        if pre in bt.COPIES and not copies:
            if s==12 and own: pre=(12,'own','NB2')
            else: continue
        o[g[s]].append(eeg[s,'post','NB2'][rd][band]-eeg[pre][rd][band])
    return {k:np.array(v) for k,v in o.items()}
seed=zlib.crc32(b"brandmeyer-2020/gamma-no-group-interaction-2back")
for lab,kw in [('main',{}),('no sub-011',dict(skip=(11,))),('own12',dict(own=True)),('own12,no 11',dict(own=True,skip=(11,))),('no 18 19 24',dict(skip=(18,19,24))),('no 11 18 19 24',dict(skip=(11,18,19,24))),('copies',dict(copies=True)),('copies no 11',dict(copies=True,skip=(11,)))]:
  for rd in [('ica','a'),('ica','b'),('ica','c'),('noica','a')]:
    d=change(rd,**kw); out=[lab,rd,len(d['NF']),len(d['sham'])]
    for k in('NF','sham'):
        t,p=bt.paired_permutation(d[k]); q=bt.fdr(p); out+=[k,round(q.min(),4),int(((q<.05)&(t>0)).sum()),int(((q<.05)&(t<0)).sum())]
    r=[bt.fdr(bt.unpaired_permutation(d['NF'],d['sham'],np.random.default_rng(seed+j))[1]) for j in(0,1000,2000,3000,4000)]
    print(*out,'INT',[round(x.min(),4) for x in r],[int((x<.05).sum()) for x in r])
print('\nlevels gamma (mean 64), temporal, central, pre/post, ica')
T=ix("T7 T8 FT7 FT8 TP7 TP8 F7 F8".split());C=ix("C1 Cz C2 FC1 FCz FC2 CP1 CPz CP2".split())
rows=[]
for s in range(1,25):
    pre=(12,'own','NB2') if s==12 else (s,'pre','NB2')
    if s==7: continue
    a,b=eeg[pre],eeg[s,'post','NB2']
    G=lambda o,i,l='ica':o[l,'a']['gamma'][i].mean(); H=lambda o,i:o['spectrum','ica'][i][:,64:95].mean()
    rows.append(dict(s=s,g=g[s],pre=G(a,slice(None)),post=G(b,slice(None)),dT=G(b,T)-G(a,T),dC=G(b,C)-G(a,C),dhighT=H(b,T)-H(a,T),dhighC=H(b,C)-H(a,C),d60=(b['spectrum','ica'][:,59]-a['spectrum','ica'][:,59]).mean(),dref=a['raw_mean'],rr=a['raw_ref'],noica=(b['noica','a']['gamma']-a['noica','a']['gamma']).mean(),sec=a['seconds'],postsec=b['seconds']))
R=pd.DataFrame(rows);print(R.round(1).to_string());print(R.groupby('g').mean(numeric_only=True).round(2).to_string())
x=[(k,min(o['map_r']),np.median(o['map_r']),np.median(o['map_r_moved']),[round(v,2) for v in o['front_r']]) for k,o in eeg.items() if o['maps_fit']]
mr=np.concatenate([o['map_r'] for o in eeg.values() if o['maps_fit']]);mm=np.concatenate([o['map_r_moved'] for o in eeg.values() if o['maps_fit']]);fr=np.concatenate([o['front_r'] for o in eeg.values() if o['maps_fit']])
print('maps',len(mr),np.quantile(mr,[0,.1,.5,.9]).round(2),np.quantile(mm,[0,.1,.5,.9]).round(2),'beat',np.mean(mr>mm),'front',np.quantile(fr,[0,.1,.5,.9]).round(2),'recs with max front>.5',np.mean([max(o['front_r'])>.5 for o in eeg.values() if o['maps_fit']]))
for v in x: print(v[0],round(v[1],2),round(v[2],2),round(v[3],2),v[4])
E
$TMPDIR/v/bin/python $TMPDIR/stage.py SART > $TMPDIR/s.log 2>&1 &
S=$!
$TMPDIR/v/bin/python $TMPDIR/a.py; wait $S; cat $TMPDIR/s.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import os,sys,pickle
sys.path.insert(0,'entries/brandmeyer-2020')
import battery as bt,numpy as np,pandas as pd
from scipy import stats
D=pickle.load(open(os.environ['TMPDIR']+'/NB2.pkl','rb')); ev,tr,g=D['ev'],D['tr'],D['g']
own=pd.concat([bt.nback_trials(D['own'],2),bt.nback_trials(D['b2'],2)])
def rtc(log='trial',limit=1500.,skip=(),own12=False,copies=False):
    r=[]
    for k,e in ev.items():
        if k[2][:2]!='NB' or k in skip: continue
        d=bt.nback_trials(e,int(k[2][2]),limit)
        if k in bt.COPIES and not copies:
            if k[0]==12 and own12: d=pd.concat([bt.nback_trials(D[x],2,limit) for x in('own','b2')])
            else: continue
        x=d.rt[d.hit].to_numpy(); r.append(dict(sub=k[0],group=g[k[0]],ses=k[1],cond=k[2][2],lrt=np.log10(x).mean() if log=='trial' else np.log10(x.mean())))
    return pd.DataFrame(r)
S=[(11,'pre','NB2')]
for lab,kw in [('main',{}),('no11',dict(skip=S)),('own12',dict(own12=True)),('both',dict(skip=S,own12=True)),('copies no11',dict(copies=True,skip=S))]:
  for log in('trial','mean'):
    d=rtc(log,**kw); t=bt.GLM(d,'lrt',['group','cond','ses']).table().loc['group:ses']; m2=bt.GLM(d[d.cond=='2'],'lrt',['group','ses']); u=m2.table().loc['group:ses']; c=m2.contrast(dict(group='NF',ses='post'),dict(group='sham',ses='post'))
    w=d.pivot_table(index=['group','sub'],columns=['ses','cond'],values='lrt').dropna(); ch=w['post'].mean(axis=1)-w['pre'].mean(axis=1)
    mu=d.groupby(['group','ses']).lrt.mean()
    print(lab,log,'all F%.2f p%.3f'%(t.F,t.p),'2b F%.2f df%d p%.3f post p%.3f'%(u.F,u.dfe,u.p,c[2]),'participants p%.3f'%stats.ttest_ind(ch['NF'],ch['sham']).pvalue,mu.round(4).to_dict())
def cc(skip=(),own12=False,copies=False,scale=False):
    r=[]
    for k,d in tr.items():
        if k[2][:2]!='NB' or k in skip: continue
        f=1
        if k in bt.COPIES and not copies:
            if k[0]==12 and own12: d=own; f=280/len(own)
            else: continue
        if scale: f=280/len(d)
        for n,v in(('hit',d.hit.sum()),('tn',d.true_negative.sum())): r.append(dict(sub=k[0],group=g[k[0]],ses=k[1],cond=k[2][2],resp=n,y=v*f))
    return pd.DataFrame(r)
for lab,kw in [('main',{}),('no11',dict(skip=S)),('own12',dict(own12=True)),('both',dict(skip=S,own12=True)),('copies no11',dict(copies=True,skip=S))]:
    t=bt.GLM(cc(**kw),'y',['group','cond','ses','resp']).table(); print(lab,(t.F.round(2).astype(str)+' p'+t.p.round(4).astype(str))[['cond','ses','resp','cond:resp','group','group:cond','group:ses','group:resp','group:ses:resp']].to_dict())
# SART
r=[]
for k,d in tr.items():
    if k[2]=='SART':
        go,no=d[~d.nogo],d[d.nogo];x=go.rt[go.correct]; r.append(dict(sub=k[0],group=g[k[0]],ses=k[1],press=go.correct.sum(),withhold=no.correct.sum(),lrt=np.log10(x).mean()))
s=pd.DataFrame(r); s=s[~((s['sub']==18)&(s.ses=='pre'))]
l=pd.concat([s[['sub','group','ses']].assign(resp=c,y=s[c].astype(float)) for c in('press','withhold')])
print('SART no18 count',bt.GLM(l,'y',['group','ses','resp']).table().p[['ses','group:ses']].round(3).to_dict(),'rt',bt.GLM(s,'lrt',['group','ses']).table().p[['ses','group:ses']].round(3).to_dict())
r=[]
for k,d in tr.items():
    if k[2]=='LG':
        for(lv,co),x in d.groupby(['level','congruent']): r.append(dict(sub=k[0],group=g[k[0]],ses=k[1],level=lv,cong=str(co),n=x.correct.sum(),N=len(x),rate=x.correct.mean(),lrt=np.log10(x.rt[x.correct]).mean()))
q=pd.DataFrame(r); z=q[~q['sub'].isin([4,12,14,22])]
for lab,a in(('all',q),('few out',z)):
    a=a.assign(prop=a.n/a.N*200); 
    for y in('n','rate','lrt'):
        t=bt.GLM(a,y,['group','ses','level','cong']).table(); w=a.groupby(['group','sub','ses'])[y].mean().unstack(); c=w.post-w.pre
        print('LG',lab,y,'ses F%.2f p%.4f gs F%.2f p%.4f'%(t.F['ses'],t.p['ses'],t.F['group:ses'],t.p['group:ses']),'participants ses %.3f gs %.3f'%(stats.ttest_1samp(c,0).pvalue,stats.ttest_ind(c['NF'],c['sham']).pvalue),c.groupby('group').mean().round(4).to_dict())
E
$TMPDIR/v/bin/python $TMPDIR/stage.py LG > $TMPDIR/l.log 2>&1 & S=$!
$TMPDIR/v/bin/python $TMPDIR/b.py; wait $S; cat $TMPDIR/l.log; date -u
```

```
main ('ica', 'a') 10 12 NF 0.0179 0 31 sham 0.999 0 0 INT [np.float64(0.0712), np.float64(0.0568), np.float64(0.0664), np.float64(0.0688), np.float64(0.0728)] [0, 0, 0, 0, 0]
main ('ica', 'b') 10 12 NF 0.0179 0 31 sham 0.9933 0 0 INT [np.float64(0.0736), np.float64(0.0592), np.float64(0.0768), np.float64(0.075), np.float64(0.0757)] [0, 0, 0, 0, 0]
main ('ica', 'c') 10 12 NF 0.0179 0 31 sham 0.9941 0 0 INT [np.float64(0.0848), np.float64(0.0757), np.float64(0.0853), np.float64(0.0875), np.float64(0.0824)] [0, 0, 0, 0, 0]
main ('noica', 'a') 10 12 NF 0.025 0 20 sham 0.8125 0 0 INT [np.float64(0.144), np.float64(0.1344), np.float64(0.1552), np.float64(0.1504), np.float64(0.1824)] [0, 0, 0, 0, 0]
no sub-011 ('ica', 'a') 10 11 NF 0.0179 0 31 sham 0.9824 0 0 INT [np.float64(0.059), np.float64(0.0654), np.float64(0.0658), np.float64(0.0651), np.float64(0.0587)] [0, 0, 0, 0, 0]
no sub-011 ('ica', 'b') 10 11 NF 0.0179 0 31 sham 0.995 0 0 INT [np.float64(0.0672), np.float64(0.069), np.float64(0.0748), np.float64(0.0631), np.float64(0.0603)] [0, 0, 0, 0, 0]
no sub-011 ('ica', 'c') 10 11 NF 0.0179 0 31 sham 0.998 0 0 INT [np.float64(0.0608), np.float64(0.064), np.float64(0.069), np.float64(0.0645), np.float64(0.0608)] [0, 0, 0, 0, 0]
no sub-011 ('noica', 'a') 10 11 NF 0.025 0 20 sham 0.9933 0 0 INT [np.float64(0.0912), np.float64(0.1216), np.float64(0.0848), np.float64(0.1024), np.float64(0.0848)] [0, 0, 0, 0, 0]
own12 ('ica', 'a') 11 12 NF 0.0089 0 41 sham 0.999 0 0 INT [np.float64(0.0352), np.float64(0.0378), np.float64(0.0429), np.float64(0.0435), np.float64(0.032)] [15, 14, 13, 14, 15]
own12 ('ica', 'b') 11 12 NF 0.0089 0 40 sham 0.9933 0 0 INT [np.float64(0.0379), np.float64(0.0408), np.float64(0.0439), np.float64(0.0468), np.float64(0.0393)] [11, 14, 13, 14, 13]
own12 ('ica', 'c') 11 12 NF 0.0089 0 41 sham 0.9941 0 0 INT [np.float64(0.0416), np.float64(0.0416), np.float64(0.046), np.float64(0.0463), np.float64(0.0421)] [12, 14, 11, 11, 12]
own12 ('noica', 'a') 11 12 NF 0.
[... 100 more lines not kept]
```

```
main trial all F2.47 p0.119 2b F4.10 df20 p0.056 post p0.367 participants p0.177 {('NF', 'post'): 2.796, ('NF', 'pre'): 2.8165, ('sham', 'post'): 2.809, ('sham', 'pre'): 2.806}
main mean all F2.84 p0.095 2b F2.96 df20 p0.101 post p0.582 participants p0.131 {('NF', 'post'): 2.8193, ('NF', 'pre'): 2.8373, ('sham', 'post'): 2.8295, ('sham', 'pre'): 2.825}
no11 trial all F2.76 p0.100 2b F4.15 df19 p0.056 post p0.377 participants p0.194 {('NF', 'post'): 2.796, ('NF', 'pre'): 2.8165, ('sham', 'post'): 2.809, ('sham', 'pre'): 2.8032}
no11 mean all F3.30 p0.072 2b F3.34 df19 p0.083 post p0.586 participants p0.138 {('NF', 'post'): 2.8193, ('NF', 'pre'): 2.8373, ('sham', 'post'): 2.8295, ('sham', 'pre'): 2.8221}
own12 trial all F2.77 p0.099 2b F4.90 df21 p0.038 post p0.357 participants p0.190 {('NF', 'post'): 2.796, ('NF', 'pre'): 2.8192, ('sham', 'post'): 2.809, ('sham', 'pre'): 2.806}
own12 mean all F3.18 p0.077 2b F3.59 df21 p0.072 post p0.574 participants p0.141 {('NF', 'post'): 2.8193, ('NF', 'pre'): 2.8397, ('sham', 'post'): 2.8295, ('sham', 'pre'): 2.825}
both trial all F3.07 p0.082 2b F4.93 df20 p0.038 post p0.366 participants p0.207 {('NF', 'post'): 2.796, ('NF', 'pre'): 2.8192, ('sham', 'post'): 2.809, ('sham', 'pre'): 2.8032}
both mean all F3.67 p0.058 2b F4.01 df20 p0.059 post p0.577 participants p0.148 {('NF', 'post'): 2.8193, ('NF', 'pre'): 2.8397, ('sham', 'post'): 2.8295, ('sham', 'pre'): 2.8221}
copies no11 trial all F2.82 p0.096 2b F3.83 df21 p0.064 post p0.363 participants p0.195 {('NF', 'post'): 2.796, ('NF', 'pre'): 2.819, ('sham', 'post'): 2.809, ('sham', 'pre'): 2.8032}
copies no11 mean all F3.38 p0.069 2b F2.98 df21 p0.099 post p0.578 participants p0.129 {('NF', 'post'): 2.8193, ('NF', 'pre'): 2.8398, ('sham', 'post'): 2.8295, ('sham', 'pre'): 2.8221}
main {'cond': '105.16 p0.0', 'ses': '4.75 p0.0303', 'resp': '12145.62 p0.0', 'cond:resp': '16.32 p0.0', 'group': '0.01 p0.91', 'group:cond': '2.31 p0.1017', 'group:ses': '1.41 p0.2363', 'group:resp': '3.4
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,re
P='entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def rep(i,*prs):
    c=C['cell-%02d'%i]; s=''.join(c['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    c['source']=s.splitlines(True)
def after(i,id,src,tags=(),kind='code'):
    c=dict(cell_type=kind,id=id,metadata={'tags':list(tags)} if tags else {},source=src.strip('\n').splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    ids=[x['id'] for x in nb['cells']]; nb['cells'].insert(ids.index(i)+1,c); C[id]=c
# ---- findings
rep(5,('''fig, axes = plt.subplots(2, 2, figsize=(10, 4.6)''','''# The authors' own cleaning lists for the two files: made on the copies?
for (s, ses, task), o in bt.COPIES.items():
    A, B = clean[s, ses, task], clean[o, ses, task]
    ga, gb = ([c for c in bt.read_set(files[bt.path(1, "pre", "NB1")])[1] if c not in x["bad"]] for x in (A, B))
    both = [c for c in ga if c in gb]
    r = [max(abs(np.corrcoef([m[ga.index(c)] for c in both], [w[gb.index(c)] for c in both])[0, 1]) for w in B["maps"]) for m in A["maps"]]
    print(f"cleaning lists of sub-{s:03d} and sub-{o:03d}, ses-pre, NB2: {len(A['ranges'])} and {len(B['ranges'])} bad segments, identical: {A['ranges'] == B['ranges']}; "
          f"best |r| of each listed component map of sub-{s:03d} with one of sub-{o:03d}: {np.round(r, 2).tolist()}")

fig, axes = plt.subplots(2, 2, figsize=(10, 4.6)'''))
after('cell-06','cell-06a','''
# What is left of sub-012's own 2-back before training, and source files named .bdf that are MATLAB files
for n in sorted(files):
    if n.startswith("sourcedata") and n.endswith(".bdf") and bt.fetch(files[n], 0, 6) == b"MATLAB":
        m = bt.mat_struct(files[n])
        print(f"{n}: MATLAB file, {m.nbchan} channels, {m.pnts / m.srate:.0f} s, {len(m.event)} events; its history reads {str(m.history).split('(')[1].split(',')[0].split('/')[-1]}")
own_parts = [bt.mat_events(bt.mat_struct(files[bt.OWN_12[0]])), bt.bdf_events(files[bt.OWN_12[1]])]
print("\\nsub-012's own 2-back before training (72-channel files, like its 1-back and 3-back; the copy has 65):")
for n, e in zip(bt.OWN_12, own_parts):
    for back in (1, 2, 3):
        d = bt.nback_trials(e, back)
        print(f"  {n.split('/')[-1]}, scored as {back}-back: {len(d)} letters, hits {d.hit.sum()} of {d.target.sum()} targets, false alarms {int((~d.target & d.answered).sum())}")
# no plot: the counts show that the task is the 2-back
''',['finding-own-2back'])
rep(9,('''# no plot: each of these''','''print("\\nMedian absolute channel mean and mean over channels (uV), sub-011 and the same files of sub-010:")
for s in (10, 11):
    for task in ("NB1", "NB2", "NB3"):
        X, ch, _, fs = bt.read_set(files[bt.path(s, "pre", task)])
        print(f"  sub-{s:03d} ses-pre {task}: {np.median(np.abs(X.mean(1))):8.1f} {np.median(np.abs(X.mean(0))):8.1f}")
F = np.frombuffer(bt.fetch(files["sourcedata/FL/FL1_NB2_BDFdata_Testdata-Deci.fdt"]), "<f4").reshape(-1, 64).T
X = bt.read_set(files[bt.path(11, "pre", "NB2")])[0]
print("sub-011 ses-pre NB2 against its only source file (.fdt):", X.shape, F.shape, "largest difference", np.abs(X - F).max(), "uV")
X = bt.read_set(files[bt.path(18, "pre", "SART")])[0]; M = bt.mat_struct(files["sourcedata/MA/MA1_SART_BDFdata_Testdata-Deci.bdf"]).data
print("sub-018 ses-pre SART against its source file (a MATLAB file named .bdf):", X.shape, M.shape, "largest difference", np.abs(X - M).max(), "uV")
# no plot: each of these'''))
# ---- EEG
rep(12,('''with ProcessPoolExecutor(4) as pool:
''','''# sub-012's own 184 s of 2-back, for a variant: no cleaning list exists for it, so a blink component is removed and nothing else
jobs.append((dict(files[bt.OWN_12[0]], like=files[bt.path(12, "pre", "NB1")]), (12, "own", "NB2"), bt.nback_trials(own_parts[0], 2), dict(bad=set(), ranges=[], maps=[])))
with ProcessPoolExecutor(4) as pool:
'''),('''print(f"{len(eeg)} recordings in''','''own_eeg = eeg.pop((12, "own", "NB2"))
print(f"{len(eeg)} recordings, and sub-012's own 2-back, in'''))
after('cell-13','cell-13a','''
# Do the listed maps fit the channel order used? Each electrode of a map is predicted from the others (splines), and the time course of
# the removed component that follows the frontal electrodes best is compared with them.
def scalp(ax, v, sig, title, lim, label=(), nm=None, size=110):
    nm = nm or names; P = np.array([xyz[names.index(c)] for c in nm])
    th = np.arccos(np.clip(P[:, 2], -1, 1)); r = th / np.hypot(P[:, 0], P[:, 1]).clip(1e-9); x, y = -P[:, 1] * r, P[:, 0] * r
    im = ax.scatter(x, y, c=v, s=size, cmap="RdBu_r", vmin=-lim, vmax=lim, edgecolor=["#111" if s else "#bbb" for s in sig], linewidth=[2 if s else 0.5 for s in sig])
    for c in label: ax.text(x[nm.index(c)], y[nm.index(c)] - 0.16, c, ha="center", va="top", fontsize=6)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title); return im
FRONT = {"Fp1", "Fpz", "Fp2", "AF7", "AF8", "AF3", "AFz", "AF4"}
rows = []
for k, o in eeg.items():
    if o["maps_fit"]:
        i = int(np.argmax(o["front_r"])); gn, m = o["maps"][i]; top = [gn[j] for j in np.argsort(-np.abs(m))[:3]]
        rows.append(dict(task=k[2], components=len(o["maps"]), front_r=o["front_r"][i], r=o["map_r"][i], r_moved=o["map_r_moved"][i], top_frontal=sum(c in FRONT for c in top)))
fit = pd.DataFrame(rows)
print("The blink component of each recording whose maps fit: |r| with the frontal electrodes, r of the map with its spline prediction in the order used and moved by one channel,")
print("and how many of its three largest electrodes are frontal (Fp, AF):")
print(fit.groupby("task").agg(recordings=("r", "size"), front_r_min=("front_r", "min"), front_r_median=("front_r", "median"), r_median=("r", "median"), r_moved_median=("r_moved", "median"),
                              frontal_3_of_3=("top_frontal", lambda x: int((x == 3).sum())), frontal_0=("top_frontal", lambda x: int((x == 0).sum()))).round(2).to_string())
print("recordings where the order used predicts the map better than the moved one:", int((fit.r > fit.r_moved).sum()), "of", len(fit))
show = [k for k in eeg if k[2] == "NB2" and eeg[k]["maps_fit"]][::9][:5]
fig, axes = plt.subplots(1, 5, figsize=(11, 2.5), constrained_layout=True)
for ax, k in zip(axes, show):
    i = int(np.argmax(eeg[k]["front_r"])); gn, m = eeg[k]["maps"][i]
    scalp(ax, m / np.abs(m).max(), np.zeros(len(m)), f"sub-{k[0]:03d} {k[1]}, |r| = {eeg[k]['front_r'][i]:.2f}", 1, nm=gn, size=45)
fig.suptitle("Listed map of the blink component, five 2-back recordings (every ninth; scaled to 1, nose up)", fontsize=10); plt.show()
''')
# ---- RT
rep(19,('copies=False, gaps=True):','copies=False, gaps=True, own=False, skip=()):'),
 ('''        if k[2] not in NBACK or (not copies and k in bt.COPIES):
            continue
        d = bt.nback_trials(e, int(k[2][2]), limit)
''','''        mine = own and k == (12, "pre", "NB2")         # sub-012's own 2-back from sourcedata, in place of the copy
        if k[2] not in NBACK or k in skip or (not copies and not mine and k in bt.COPIES):
            continue
        d = pd.concat([bt.nback_trials(x, 2, limit) for x in own_parts]) if mine else bt.nback_trials(e, int(k[2][2]), limit)
'''),
 ('''PAIRS = [''','''README_OUT = [(11, "pre", "NB2"), (18, "pre", "SART")]     # recordings the README says were excluded
EXTRA = (("1500 ms, no sub-011 pre 2-back", dict(skip=README_OUT)), ("1500 ms, own 2-back of sub-012", dict(own=True)))

PAIRS = ['''),
 ('''("1500 ms, with copies", dict(copies=True))):
            yield f"(a)''','''("1500 ms, with copies", dict(copies=True))) + EXTRA:
            yield f"(a)'''),
 ('''("1500 ms, with copies", dict(copies=True))):
        yield f"(b)''','''("1500 ms, with copies", dict(copies=True))) + EXTRA:
        yield f"(b)'''))
# ---- counts
rep(29,('def count_cells(copies=False, scale=None):','def count_cells(copies=False, scale=None, own=False, skip=()):'),
 ('''        if k[2] in NBACK and (copies or k not in bt.COPIES):
''','''        mine = own and k == (12, "pre", "NB2")
        if k[2] in NBACK and k not in skip and (copies or mine or k not in bt.COPIES):
            if mine:
                d = pd.concat([bt.nback_trials(x, 2) for x in own_parts])
'''),
 ('len(d) / 280 if scale == "all" else 1)','len(d) / 280 if scale == "all" or mine else 1)'),
 ('''print("\\nVariants, F (p):")
print(alt.to_string())''','''alt2 = pd.DataFrame({lab: bt.GLM(d, "y", F4).table()[["F", "p"]].round(4).agg(lambda r: f"{r.F:.2f} ({r.p:.4f})", axis=1)
                     for lab, d in (("counts, no sub-011 pre 2-back", count_cells(skip=README_OUT)), ("counts, own 2-back of sub-012 (x 280/148)", count_cells(own=True)),
                                    ("per 280 letters, own 2-back of sub-012", count_cells(scale="all", own=True)))})
print("\\nVariants, F (p):")
print(alt.to_string())
print(); print(alt2.to_string())'''))
rep(32,('alt.loc["ses"].to_dict())','alt.loc["ses"].to_dict(), alt2.loc["ses"].to_dict())'))
rep(35,('variants {alt.loc[e].to_dict()}")','variants {alt.loc[e].to_dict()} {alt2.loc[e].to_dict()}")'))
rep(38,('print("variants:"); print(alt.loc[terms].to_string())','print("variants:"); print(alt.loc[terms].to_string()); print(alt2.loc[terms].to_string())'))
# ---- SART, LG
rep(42,('''for lab, t in (("correct rate", bt''','''no18 = sart[~((sart["sub"] == 18) & (sart.ses == "pre"))]
for lab, t in (("count without sub-018 before training (README)", bt.GLM(long(no18, "press", "withhold"), "y", ["group", "ses", "resp"]).table()),
               ("reaction time without sub-018 before training (README)", bt.GLM(no18, "lrt", ["group", "ses"]).table()), ("correct rate", bt'''))
rep(45,('''               ("correct rate", bt.GLM(lgc, "rate", F).table()),''','''               ("correct rate", bt.GLM(lgc, "rate", F).table()), (f"correct rate without participants {[int(x) for x in few]}", bt.GLM(lgc[~lgc["sub"].isin(few)], "rate", F).table()),'''),
 ('''print("participant-level tests of the change in log10 reaction time: session p = %.3f, between groups p = %.3f" % (stats.ttest_1samp(g_.lrt.post - g_.lrt.pre, 0).pvalue,
      stats.ttest_ind((g_.lrt.post - g_.lrt.pre).loc["NF"], (g_.lrt.post - g_.lrt.pre).loc["sham"]).pvalue))
''','''print("\\nParticipant-level tests of the change (one value per participant), p of session and of the difference between groups:")
for lab, v in (("number correct", g_.n), ("correct rate", g_.n / g_.N), ("log10 reaction time", g_.lrt)):
    v = v.post - v.pre
    for who_, x in (("all", v), ("without " + str([int(x) for x in few]), v[~v.index.get_level_values("sub").isin(few)])):
        print(f"  {lab}, {who_}: {stats.ttest_1samp(x, 0).pvalue:.3f}, {stats.ttest_ind(x.loc['NF'], x.loc['sham']).pvalue:.3f}")
'''))
# ---- gamma
rep(49,('def change(task, reading, band="gamma", copies=False, skip=()):','def change(task, reading, band="gamma", copies=False, skip=(), own=False):'),
 ('''        if s not in skip and (copies or (s, "pre", task) not in bt.COPIES):
            out[group[s]].append(eeg[s, "post", task][reading][band] - eeg[s, "pre", task][reading][band])
''','''        mine = own and s == 12 and task == "NB2"
        if s not in skip and (copies or mine or (s, "pre", task) not in bt.COPIES):
            out[group[s]].append(eeg[s, "post", task][reading][band] - (own_eeg if mine else eeg[s, "pre", task])[reading][band])
'''),
 ('(("ica", "a"), False, "(a) whole recording"), (("ica", "b"), False, "(b) 0-1.5 s, all letters"), (("ica", "c"), False, "(c) 0-1.5 s, correct")','(("ica", "a"), {}, "(a) whole recording"), (("ica", "b"), {}, "(b) 0-1.5 s, all letters"), (("ica", "c"), {}, "(c) 0-1.5 s, correct")'),
 ('(("noica", "a"), False, "(a), no component removal"), (("ica", "a"), True, "(a), with copies"), (("ica", "b"), True, "(b), with copies"), (("ica", "c"), True, "(c), with copies")]',
  '''(("noica", "a"), {}, "(a), no component removal")]
READ += [((m, r), kw, f"({r}), {lab}{', no component removal' if m == 'noica' else ''}") for lab, kw in (("no sub-011", dict(skip=(11,))), ("with copies", dict(copies=True)), ("own 2-back of sub-012", dict(own=True)))
         for m, r in (("ica", "a"), ("ica", "b"), ("ica", "c"), ("noica", "a"))] + [(("ica", "a"), dict(skip=(18, 19, 24)), "(a), no sub-018, 019, 024 (maps do not fit)")]'''),
 ('''def scalp(ax, v, sig, title, lim):
    th = np.arccos(np.clip(xyz[:, 2], -1, 1)); r = th / np.hypot(xyz[:, 0], xyz[:, 1]).clip(1e-9); x, y = -xyz[:, 1] * r, xyz[:, 0] * r
    im = ax.scatter(x, y, c=v, s=110, cmap="RdBu_r", vmin=-lim, vmax=lim, edgecolor=["#111" if s else "#bbb" for s in sig], linewidth=[2 if s else 0.5 for s in sig])
    for c, i in zip(ALLN, IX): ax.text(x[i], y[i] - 0.16, c, ha="center", va="top", fontsize=6)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title); return im
''',''),
 ('change("NB2", rd, copies=cp)["NF"]','change("NB2", rd, **cp)["NF"]'),
 ('''lim); scalp(ax[1]''','''lim, ALLN); scalp(ax[1]'''),('''n = {len(D['sham'])}", lim)''','''n = {len(D['sham'])}", lim, ALLN)'''))
after('cell-50','cell-50a','''
# What kind of change is it? Levels per participant, scalp split, higher frequencies, and the same participants in the other two tasks
REG = {"temporal": ["F7", "F8", "FT7", "FT8", "T7", "T8", "TP7", "TP8"], "central": ["FC1", "FCz", "FC2", "C1", "Cz", "C2", "CP1", "CPz", "CP2"]}
RI = {k: [names.index(c) for c in v] for k, v in REG.items()}
hi = lambda o, i: float(o["spectrum", "ica"][i][:, 64:95].mean())          # 65-95 Hz; bin 0 is 1 Hz
rows = []
for s in range(1, 25):
    if (s, "pre", "NB2") in bt.COPIES: continue
    a, b = eeg[s, "pre", "NB2"], eeg[s, "post", "NB2"]; r = {"sub": s, "group": group[s]}
    for k, i in RI.items():
        r[f"{k} pre"], r[f"{k} post"] = a["ica", "a"]["gamma"][i].mean(), b["ica", "a"]["gamma"][i].mean(); r[f"{k} change"] = r[f"{k} post"] - r[f"{k} pre"]
        r[f"{k} 65-95 Hz change"] = hi(b, i) - hi(a, i)
    r["all, 2-back change"] = (b["ica", "a"]["gamma"] - a["ica", "a"]["gamma"]).mean()
    for t_, n_t in (("SART", "SART"), ("LG", "local-global")): r[f"all, {n_t} change"] = (eeg[s, "post", t_]["ica", "a"]["gamma"] - eeg[s, "pre", t_]["ica", "a"]["gamma"]).mean()
    rows.append(r)
lv = pd.DataFrame(rows)
print("30-45 Hz level (dB) before and after training, and changes, per participant:"); print(lv.sort_values(["group", "sub"]).round(1).to_string(index=False))
print("\\nGroup means:"); print(lv.drop(columns="sub").groupby("group").mean().round(2).T.to_string())
nf = lv[lv.group == "NF"]
print("\\nNF, temporal minus central change: %.2f dB, paired t-test p = %.3f" % ((nf["temporal change"] - nf["central change"]).mean(), stats.ttest_rel(nf["temporal change"], nf["central change"]).pvalue))
for t_ in ("SART", "local-global"): print(f"change in the 2-back against the {t_} task, all participants: r = {np.corrcoef(lv['all, 2-back change'], lv[f'all, {t_} change'])[0, 1]:.2f}")
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), constrained_layout=True)
fr = np.arange(1, 101)
for ax, (k, i) in zip(axes, RI.items()):
    for g in COLOR:
        dd_ = np.array([eeg[s, "post", "NB2"]["spectrum", "ica"][i].mean(0) - eeg[s, "pre", "NB2"]["spectrum", "ica"][i].mean(0) for s in lv[lv.group == g]["sub"]])
        m, e = dd_.mean(0), dd_.std(0, ddof=1) / np.sqrt(len(dd_)); ax.plot(fr, m, color=COLOR[g], lw=2, label=g); ax.fill_between(fr, m - e, m + e, color=COLOR[g], alpha=0.2, lw=0)
    ax.axvspan(30, 45, color="#ddd", zorder=0, label="30-45 Hz"); ax.axhline(0, color="#333", lw=1, ls="--"); ax.set_ylim(-9.5, 3); ax.set_xlabel("frequency (Hz)"); ax.set_title(f"{k} electrodes")
axes[0].set_ylabel("2-back power, post - pre (dB)"); axes[0].legend(frameon=False, loc="lower left")
for g in COLOR:
    x = lv[lv.group == g]; axes[2].plot(x["central change"], x["temporal change"], "o", ms=6, color=COLOR[g], alpha=0.8)
lo, up = lv[["central change", "temporal change"]].min().min() - 0.5, lv[["central change", "temporal change"]].max().max() + 0.5
axes[2].plot([lo, up], [lo, up], color="#333", lw=1, ls="--"); axes[2].set_xlabel("central change, 30-45 Hz (dB)"); axes[2].set_ylabel("temporal change, 30-45 Hz (dB)"); axes[2].set_title("one point per participant")
fig.suptitle("Change of 2-back power after training (mean and SE over participants)", fontsize=10); plt.show()
''')
rep(52,('for rd, cp, lab in READ[:4]:','for rd, cp, lab in READ[:8]:'),('change("NB2", rd)["sham"]','change("NB2", rd, **cp)["sham"]'))
rep(55,('change("NB2", rd, copies=cp)','change("NB2", rd, **cp)'))
rep(58,('''fig, axes = plt.subplots(1, 2, figsize=(9, 3.2)''','''d = {lab: change("SART", rd, skip=(18,)) for rd, lab in ((("ica", "a"), "(a)"), (("ica", "b"), "(b)"))}
print("\\nSART gamma without sub-018, whose recording before training the README says was excluded; smallest corrected p for NF, sham and the interaction:")
for lab, x in d.items():
    print(" ", lab, *(f"{bt.fdr(bt.paired_permutation(x[g])[1]).min():.3f}" for g in COLOR), f"{bt.fdr(bt.unpaired_permutation(x['NF'], x['sham'], np.random.default_rng(seed))[1]).min():.3f}")
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2)'''))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
head -c 700 entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb; python $TMPDIR/nb.py && git diff --stat
cat > $TMPDIR/dev.py <<'E'
# dev copy: EEG stage from the saved pickles
import json,os
nb=json.load(open('entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb')); T=os.environ['TMPDIR']
for c in nb['cells']:
    if c['id']=='cell-12':
        s=''.join(c['source']); a='''with ProcessPoolExecutor(4) as pool:
    eeg = {o["key"]: o for o in pool.map(bt.eeg_measures, jobs)}'''
        assert a in s
        c['source']=s.replace(a,f'''import pickle
eeg = {{}}
for t_ in ("NB2", "SART", "LG"): eeg.update(pickle.load(open("{T}/" + t_ + ".pkl", "rb"))["eeg"])''')
json.dump(nb,open(T+'/dev/dev.ipynb','w'))
E
mkdir -p $TMPDIR/dev; cp entries/brandmeyer-2020/battery.py $TMPDIR/dev/; python $TMPDIR/dev.py; cd $TMPDIR/dev && time $TMPDIR/v/bin/python -m nbconvert --to notebook --execute --output out.ipynb dev.ipynb 2>&1 | tail -25
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-00",
   "metadata": {},
   "source": [
    "# Reproducing Brandmeyer & Delorme (2020) from OpenNeuro ds004350\n",
    "\n",
    "**Paper.** Brandmeyer T, Delorme A (2020). Closed-Loop Frontal Midline Theta Neurofeedback: A Novel Approach for\n",
    "Training Focused-Attention Meditation. *Frontiers in Human Neuroscience* 14:246.\n",
    "[doi:10.3389/fnhum.2020.00246](https://doi.org/10.3389/fnhum.2020.00246). The claims file was written from the version of\n",
    "record (PMC7344173) and the images of its figures.\n",
    "\n",
    "**Dataset.** [OPENNEURO:ds004350](https://openneuro.org/datasets/ds004350/versions/2.0.0), snapsh entries/brandmeyer-2020/battery.py                 |  58 +++++-
 .../reproduce_brandmeyer_2020.ipynb                | 204 +++++++++++++++++----
 2 files changed, 229 insertions(+), 33 deletions(-)
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1592161 bytes to out.ipynb
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys,base64,os
p=sys.argv[1]; ids=sys.argv[2:]
for c in json.load(open(p))['cells']:
    if c['id'][5:] in ids:
        print('#####',c['id']); k=0
        for o in c.get('outputs',[]):
            if 'text' in o: print(''.join(o['text']))
            d=o.get('data',{})
            if 'image/png' in d:
                k+=1; open(f"{os.environ['TMPDIR']}/{c['id']}-{k}.png",'wb').write(base64.b64decode(d['image/png']))
E
python - <<'E'
import os
p=os.environ.get('TMPDIR')+'/dev/out.ipynb'
import json
for c in json.load(open(p))['cells']:
    e=c.get('metadata',{}).get('execution',{})
    if 'iopub.execute_input' in e and 'shell.execute_reply' in e:
        from datetime import datetime as D
        f=lambda x:D.fromisoformat(x.replace('Z','+00:00')); t=(f(e['shell.execute_reply'])-f(e['iopub.execute_input'])).total_seconds()
        if t>3: print(c['id'],t)
E
python $TMPDIR/show.py $TMPDIR/dev/out.ipynb 05 06a 09 13a 19 22 25
```

```
cell-01 3.775805
cell-05 8.076823
cell-06a 27.731705
cell-09 4.62054
cell-19 4.672594
cell-22 4.367544
cell-25 4.445435
cell-58 3.258452
##### cell-05
sub-007 and sub-006, ses-pre, NB2: 372 and 372 events, same onsets and codes: True
sub-012 and sub-009, ses-pre, NB2: 354 and 354 events, same onsets and codes: True


Headers of the source files (date dd.mm.yy; CC is sub-006, CH sub-007, DR sub-009, GE sub-012):
                                  file     date     time  records  channels             checksum
     CC1_NB1_BDFdata_Testdata-Deci.bdf 15.03.16 15.23.57      478        65 --e4ac8e2df6f539af37
     CC1_NB2_BDFdata_Testdata-Deci.bdf 15.03.16 15.32.18      465        65 --6dd5856798d570450c
     CC1_NB3_BDFdata_Testdata-Deci.bdf 15.03.16 15.40.58      469        65 --620be0b56bce784572
     CH1_NB1_BDFdata_Testdata-Deci.bdf 12.01.16 17.11.59      459        80 --17eb0bbba47395db52
     CH1_NB2_BDFdata_Testdata-Deci.bdf 15.03.16 15.32.18      465        65 --6dd5856798d570450c
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py $TMPDIR/dev/out.ipynb 29 32 35 38 42 45 | grep -v "^ *subject"
```

```
##### cell-29
GLM on the number of correct responses, copies left out: 284 values
                     df  dfe           F       p  partial_eta2  paper F  paper p
effect                                                                          
group                 1  238      0.0128  0.9100        0.0001     0.36   0.5516
cond                  2  238    105.1556  0.0000        0.4691   127.36   0.0000
ses                   1  238      4.7513  0.0303        0.0196     8.60   0.0037
resp                  1  238  12145.6225  0.0000        0.9808   900.74   0.0000
group:cond            2  238      2.3075  0.1017        0.0190     0.84   0.4319
group:ses             1  238      1.4099  0.2363        0.0059     0.14   0.7136
cond:ses              2  238      2.4427  0.0891        0.0201      NaN      NaN
group:resp            1  238      3.4175  0.0658        0.0142     2.00   0.1582
cond:resp             2  238     16.3171  0.0000        0.1206    17.82   0.0000
ses:resp              1  238      1.4721  0.2262        0.0061      NaN      NaN
group:cond:ses        2  238      0.1200  0.8870        0.0010     0.05   0.9542
group:cond:resp       2  238      1.8333  0.1621        0.0152     2.43   0.0904
group:ses:resp        1  238      1.9252  0.1666        0.0080     0.39   0.5356
cond:ses:resp         2  238      0.1564  0.8553        0.0013      NaN      NaN
group:cond:ses:resp   2  238      0.3934  0.6752        0.0033     1.34   0.2638

[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py $TMPDIR/dev/out.ipynb 49 50a 52 55; python $TMPDIR/show.py $TMPDIR/dev/out.ipynb 58 | tail -5; ls $TMPDIR/*.png
```

```
##### cell-49
NF group, 2-back, post against pre: electrodes up or down at FDR-corrected p below 0.01 and 0.05, of 64, and in the named regions
                                         reading  n  smallest corrected p  up<0.01  down<0.01  midline up<0.01  left up<0.01  up<0.05  down<0.05  midline up<0.05  left up<0.05
                             (a) whole recording 10                0.0179        0          0                0             0        0         31                0             0
                        (b) 0-1.5 s, all letters 10                0.0179        0          0                0             0        0         31                0             0
                            (c) 0-1.5 s, correct 10                0.0179        0          0                0             0        0         31                0             0
                       (a), no component removal 10                0.0250        0          0                0             0        0         20                0             0
                                 (a), no sub-011 10                0.0179        0          0                0             0        0         31                0             0
                                 (b), no sub-011 10                0.0179        0          0                0             0        0         31                0             0
                                 (c), no sub-011 10                0.0179        0          0                0             0        0         31                0             0
           (a), no sub-011, no component removal 10                0.0250        0          0                0             0        0         20                0             0
                                (a), with copies 12                0.0078        0         10                0             0        0         34                0             0
                                (b), with copies 12                0.0078        0          4   
[... 139 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/cell-13a-1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/cell-50a-1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/cell-49-1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
import json
for c in json.load(open('entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb'))['cells']:
    if c['metadata'].get('tags'): print(c['id'],c['metadata']['tags'])
E
grep -n "1500\|Statistica\|epoch" paper/*.txt | cut -c1-500 | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Plots read correctly. The NF decrease spreads over all frequencies above about 15 Hz and grows with frequency, so it isn't specific to gamma. Now I'm updating the conclusions, summary and README.

**Agent calls Bash**

```bash
cat > $TMPDIR/txt.py <<'E'
import json
exec(open(__import__('os').environ['TMPDIR']+'/nb.py').read().split('# ---- findings')[0])
def setc(i,s): C[i]['source']=s.strip('\n').splitlines(True)
rep(0,('''(shown below). Each recording is counted once, so those two are left out; every result is also given with them in.''','''(shown below). Each recording is counted once, so those two are left out. The n-back and 2-back results are also given with the
copies in, as the authors' cleaning lists show they had them, with what is left of sub-012's own 2-back in place of its copy, and
without the 2-back of sub-011 and the SART of sub-018 that the README says were excluded.'''))
s=''.join(C['cell-06a']['source'])
a='''for n in sorted(files):
    if n.startswith("sourcedata") and n.endswith(".bdf") and bt.fetch(files[n], 0, 6) == b"MATLAB":
'''
assert a in s
s=s.replace(a,'''src = sorted(n for n in files if n.startswith("sourcedata") and n.endswith(".bdf"))
with bt.ThreadPoolExecutor(16) as pool:
    starts = list(pool.map(lambda n: bt.fetch(files[n], 0, 6), src))
print("source files named .bdf:", len(src))
for n, b in zip(src, starts):
    if b == b"MATLAB":
''').replace(".split('/')[-1]}",".split('/')[-1].rstrip(chr(39))}")
C['cell-06a']['source']=s.splitlines(True)
setc('cell-06','''
The 2-back recording filed under sub-007 before training was made on 15 March 2016 at 15:32, between the other tasks of
sub-006. The other recordings of sub-007's first session are from 12 January 2016, and its own 2-back file is the one marked
`(bad)`, which holds no data records. In the same way sub-012's file is sub-009's. Both are in the NF group. The copies are in all
four snapshots looked at.

The authors' cleaning lists were made on the copies. Sub-012's list has the same seven bad segments as sub-009's, to the sample, and
one of its component maps equals sub-009's only one. Both of sub-007's component maps match maps of sub-006 (|r| = 0.99). So the
authors' EEG processing most likely took sub-006 and sub-009 twice.
''')
after('cell-06a','cell-06b','''
Part of sub-012's own 2-back survives in `sourcedata/GE`, in two files: 184 s saved as a MATLAB file under a `.bdf` name, and a 77 s
BDF file. Scored as a 2-back, they have 148 letters and 37 of 42 targets answered with 4 false alarms. Scored as a 1-back or 3-back,
most targets are missed, so this is the 2-back. It is about half of a full recording, has no cleaning list, and is not in the
dataset's `sub-012` folder. It is used here for a variant only. The third MATLAB file, `GE1_SART1`, holds 62 s of sub-012's SART.
''',kind='markdown')
after('cell-09','cell-09a','''
Both recordings that the README says were excluded are complete and equal to their source files. The source of sub-011's 2-back is not
a BDF file, and its signal has almost no offset and is average referenced (1 and 4 uV), unlike every other file printed here. It was
processed before it was saved. Sub-018's SART is a MATLAB file under a `.bdf` name. Both are kept in the main analysis, and each
result they enter is also given without them.
''',kind='markdown')
s=''.join(C['cell-13']['source'])
C['cell-13']['source']=(s+'''

The next cell checks that the listed maps follow the channel order used here.''').splitlines(True)
after('cell-13a','cell-13b','''
In all 124 recordings whose maps fit, the blink component's map is predicted better from neighbouring electrodes in the order used than when it
is moved by one channel (median r 0.98 to 0.99 against 0.66 to 0.67), and its largest electrodes are frontal. So the channel order is right
for the component that matters most. The other removed components are often local and cannot be checked this way.
''',kind='markdown')
rep(17,('''recording does not depend on event times.''','''recording, reading (a), does not depend on event times. Readings (b) and (c) of the 2-back do, and are weaker evidence for that reason.'''))
setc('cell-20','''
**Result: not reproduced, on an assumption.** On participant means the group by session interaction is not significant,
F(1, 108) = 2.47, p = 0.119. The direction is the paper's: the NF group changes by -0.023 log10 ms and the sham group by +0.003.
It stays above 0.05 with the log of the mean (p = 0.095), with the two copied recordings in (p = 0.115), without sub-011's 2-back before
training (p = 0.100) and with sub-012's own 2-back (p = 0.099).

With single trials as the unit the interaction is strong (F = 20.8, p below 0.0001), but that treats the trials of a participant as
independent, and the claims file ranks participant means first. The error term of this GLM leaves out how much participants differ in
their change, so it tends to give small p-values. A t-test on one change per participant gives p = 0.177.

Without the 1500 ms limit, the log of the mean gives p = 0.011. This does not support the claim: hits without the limit include
"reaction times" of up to 22 s next to gaps in the events table, and without the letters before a gap p is 0.070.
''')
rep(23,('''On participant
means neither group difference''','''This holds with
the copies in, without sub-011's 2-back, and with sub-012's own 2-back. On participant
means neither group difference'''))
setc('cell-26','''
**Result: not reproduced, on an assumption, and borderline.** After training the NF group is faster than the sham group in the 2-back by 0.011
log10 ms, which is not significant (p = 0.37 by the GLM's error term, 0.62 by t-test). The NF group speeds up more than the sham
group (-0.037 against -0.002), and this interaction is just short of the threshold, F(1, 20) = 4.10, p = 0.056 (0.101 with the log
of the mean). With two sessions per participant this is a participant-level test.

The result depends on which recordings are used. It is p = 0.066 with the copies in and 0.056 without sub-011's recording, but
p = 0.038 when the surviving half of sub-012's own 2-back (37 hits) takes the place of the copy (0.072 with the log of the mean).
That recording is incomplete and not among the dataset's `sub-012` files, so it does not decide. Single trials give p = 0.013, with the
limits named above. The p = 0.030 found with no 1500 ms limit includes artefacts and is not counted as support.
''')
setc('cell-33','''
**Result: reproduced.** The session effect is F(1, 238) = 4.75, p = 0.030 (paper 8.60, p = .0037). There are more correct responses after
training, 13.9 more of 840 on average, and more in 18 of 22 participants. It is below 0.05 in every variant but one: with sub-012's own
half recording scaled up to 280 letters and the other counts left as they are, p = 0.060 (0.009 when every recording is put on 280 letters).
Without sub-011's 2-back before training p = 0.043. The effect is weaker than the paper's on raw counts, where missing letters in sub-004
after training lower the count, and close to it per 280 letters with the copies in (F = 8.38).
''')
rep(36,('''No
variant gives the paper's value.''','''No
variant gives the paper's value: rates instead of numbers give 499.5, the others 11888 or more. The paper may have scaled the responses
in another way, so the measure behind its F is uncertain. The claim's two effects do not depend on this.'''))
setc('cell-39','''
**Result: reproduced, but it depends on leaving out the copies.** None of the eight group terms has p below 0.05; the smallest is group by
response type, p = 0.066. Group by session has F(1, 238) = 1.41, p = 0.24. Against participants as the error term, group has F(1, 22) = 0.003.
Without sub-011's 2-back the smallest p is 0.069.

With the two copied recordings in, as the files are deposited and as the authors very likely had them, group by response type has p = 0.037.
The claim would then be partially reproduced. With sub-012's own 2-back the same term has p = 0.052 on counts and 0.049 per 280 letters.
Group by session, the term that would show an effect of training, is far from significant in every variant (p of 0.19 or more).
''')
rep(43,('''without them that interaction has p = 0.15.''','''without them that interaction has p = 0.15.
Without sub-018's recording before training, which the README says was excluded, it is p = 0.14 and the other three are 0.24 or more.'''))
setc('cell-46','''
**Result: not reproduced by the paper's test, which is not evidence of a training effect on accuracy.** On the number of correct responses,
group by session is significant, F(1, 154) = 12.2, p = 0.0006, and reaction times differ between sessions, F(1, 154) = 8.89, p = 0.0033
(faster after training).

The first largely measures missing data. Sub-014 and sub-022 (NF) have short recordings before training and sub-004 (sham) after it; sub-012
(NF) has short ones in both sessions. For the rate of correct responses group by session has p = 0.67 (session p = 0.040). Without these
four participants, the rate shows neither effect (session p = 0.12, group by session p = 0.15) and the count has p = 0.087.

The reaction time effect does not come from missing trials. Without the four participants session has p = 0.0034 and group by session
p = 0.026, so the criterion still fails. With correct rates and every participant's reaction times (group by session p = 0.068) the claim
would be partially reproduced. None of these effects is significant when each participant gives one value: p = 0.16 or more in all
participants, 0.13 or more without the four. With attended level alone the count interaction (p = 0.023) and the session effect of reaction
time (p = 0.042) stay. The paper does not say how it treated the recordings with missing trials.
''')
setc('cell-50','''
**Result: not reproduced.** No electrode shows a significant increase at either threshold, in any time range, with or without
component removal, with the copied recordings in, without sub-011, or with sub-012's own 2-back. Gamma power went down in the NF group: by 2.6 dB at
Fz and 3.3 dB at C5, in 8 or more of 10 participants at each named electrode. The decrease is significant at 31 of 64 electrodes
(FDR-corrected p below 0.05) and covers both named regions. With the copies in, 34 electrodes go down, and with sub-012's own recording 41.
Without the three participants whose component maps did not fit, the decrease stays near 2 dB, but with 7 participants it is no longer
significant.
''')
after('cell-50a','cell-50b','''
**Result: the fall in gamma is not specific to gamma.** In the NF group power falls at all frequencies above about 15 Hz, and more the higher the
frequency: at temporal electrodes by 2.5 dB in 30-45 Hz and 4.3 dB in 65-95 Hz, at central ones by 1.3 and 3.6 dB. That is the shape of a change
in muscle activity or recording noise, and should not be read as a neural effect. It is not proof of it: the larger fall at temporal than central electrodes is
not significant (p = 0.16), and the participants' changes in the 2-back hardly go with their changes in the SART (r = 0.25) and the
local-global task (r = 0.06) of the same two days, so it is not a fixed difference between the days' recordings either. This attempt cannot say
why the direction is the opposite of the text's; the claims file notes that the maps of Figure 8 do not show the direction plainly.
''',kind='markdown')
rep(53,('''component removal).''','''component removal). Without sub-011's recording before training the smallest is 0.98.'''))
setc('cell-56','''
**Result: reproduced with the copies left out, and fragile.** No electrode is significant after correction in any time range, under any of the five
seeds (smallest corrected p 0.057 to 0.088 over ranges and seeds), nor without sub-011 (0.059 to 0.075) or without component removal (0.13 or more).
This is close to the threshold: 24 of 64 electrodes have an uncorrected p below 0.05, and the NF group's gamma falls 2.1 to 3.8 dB more than the
sham group's at the named electrodes.

The outcome rests on how the two copied recordings are treated. With them in, as deposited and as the authors very likely had them, 10 or 11
electrodes are significant under the claim's seed. With sub-012's own 2-back in place of its copy, 11 to 15 are (none without component
removal). Either would make the claim not reproduced. They do not decide here: a copy is not a second participant, and sub-012's own recording is
184 s long with no list of its bad electrodes, segments or components. The absence of a difference between the groups is therefore weakly supported, and what difference
there is goes against the paper's increase.
''')
rep(59,('''and under all five seeds.''','''and under all five seeds. Leaving out sub-018's SART before training changes nothing (0.75 or more).'''))
s=''.join(C['cell-60']['source'])
for a,b in [('interaction p = 0.056; after training p = 0.37 |','interaction p = 0.056, 0.038 with sub-012\'s own 2-back; after training p = 0.37 |'),
 ('| smallest p 0.066 |','| smallest p 0.066; 0.037 with the copies in |'),
 ('group by session of counts p = 0.0006, from missing trials; session of reaction times p = 0.0033','group by session of counts p = 0.0006, largely from missing trials; session of reaction times p = 0.0033'),
 ('| gamma falls, at 31 of 64 electrodes |','| power falls, at 31 of 64 electrodes, and at all frequencies above about 15 Hz |'),
 ('| gamma-no-group-interaction-2back | reproduced | smallest corrected p 0.071 |','| gamma-no-group-interaction-2back | reproduced (assumption) | smallest corrected p 0.071; significant with the copies in or with sub-012\'s own 2-back |'),
 ('''are those of 24 complete participants). The''','''are those of 24 complete participants, and their cleaning lists show that they had the copies). The'''),
 ('The 2-back recordings before training of sub-007 and sub-012 are those of sub-006 and sub-009.\n','The 2-back recordings before training of sub-007 and sub-012 are those of sub-006 and sub-009.\nAbout half of sub-012\'s own 2-back is in `sourcedata`, most of it in a MATLAB file with a `.bdf` name.\n'),
 ('unfiltered, where the README says they were filtered and re-referenced.','unfiltered, where the README says they were filtered and re-referenced, except for sub-011\'s 2-back before training, which was processed.')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
C['cell-60']['source']=s.splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/brandmeyer-2020/README.md'; s=open(p).read()
for a,b in [('| No group by session interaction in gamma | Reproduced |','| No group by session interaction in gamma | Reproduced (rests on leaving out two copied recordings) |'),
 ('| No group effect on correct n-back responses | Reproduced |','| No group effect on correct n-back responses | Reproduced (partially with the copied recordings in) |'),
 ('They are left out of sub-007 and sub-012 here, and the results are also given with them in.','''They are left out of sub-007 and sub-012 here, and the results are also given with them in, as the authors' cleaning lists show
they had them. About half of sub-012's own 2-back survives in `sourcedata` and is used for a variant. The absence of a group by
session interaction in gamma does not hold with the copies in or with that recording, so it is weakly supported.'''),
 ('dates of the source files of the copied recordings, and the alignment','dates of the source files of the copied recordings, the channel order of the authors\' component maps, and the alignment')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python $TMPDIR/txt.py && grep -c . entries/brandmeyer-2020/README.md && (time python tools/entry.py all entries/brandmeyer-2020) 2>&1 | tail -30; date -u
```

```
36
Installed kernelspec registry-brandmeyer-2020 in executed/brandmeyer-2020/.venv/share/jupyter/kernels/registry-brandmeyer-2020
0 error(s)
pass  reproduce_brandmeyer_2020.ipynb  (153 s)

real	2m53.112s
user	5m22.603s
sys	1m9.499s
Fri Jan  1 15:12:53 UTC 2027
```

**Agent**

The entry runs clean in 153 s. Two sentences still lack a printed number (power by frequency band, and the non-blink components), so I'm adding those, then writing the record before the final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/fin.py <<'E'
import json,os
exec(open(os.environ['TMPDIR']+'/nb.py').read().split('# ---- findings')[0])
rep_=lambda i,a,b:(globals().__setitem__('_s',''.join(C[i]['source'])),)and None
def r2(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(True)
r2('cell-13a','show = [k for k','''rest = [o["map_r"][j] for o in eeg.values() if o["maps_fit"] for j in range(len(o["maps"])) if j != int(np.argmax(o["front_r"]))]
print(f"the other {len(rest)} removed components: median r of the map with its spline prediction {np.median(rest):.2f}")
show = [k for k''')
r2('cell-50a','nf = lv[lv.group == "NF"]','''print("\\nChange by frequency (dB, mean over participants):")
bt_ = {"4-8 Hz": (4, 8), "8-12 Hz": (8, 12), "15-25 Hz": (15, 25), "30-45 Hz": (30, 45), "65-95 Hz": (65, 95)}
print(pd.DataFrame({(g, k): {b: np.mean([(eeg[s, "post", "NB2"]["spectrum", "ica"] - eeg[s, "pre", "NB2"]["spectrum", "ica"])[i][:, lo_ - 1:hi_].mean() for s in lv[lv.group == g]["sub"]])
                                 for b, (lo_, hi_) in bt_.items()} for g in COLOR for k, i in RI.items()}).round(2).to_string())
nf = lv[lv.group == "NF"]''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python $TMPDIR/fin.py
grep -n "yaml.*dump\|width" tools/*.py | head; head -5 attempts/brandmeyer-2020-01.yaml
cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/brandmeyer-2020-01.yaml'; d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def n(c,*prs):
    for a,b in prs:
        assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
n('fig7-nback-rt-group-session-interaction',
 ('no 1500 ms limit p = 0.054 (mean of logs) and 0.011 (log of the mean, 0.070 without letters followed by a gap in the events table); copied recordings in, p = 0.115.',
  'copied recordings in, p = 0.115; without sub-011\'s 2-back before training, which the README says was excluded, 0.100; with what is left of sub-012\'s own 2-back in place of its copy, 0.099. Without the 1500 ms limit p = 0.054 (mean of logs) and 0.011 (log of the mean), which is no support, as it includes artefacts of up to 22 s next to gaps in the events table (0.070 without letters followed by a gap).'),
 ('A t-test of participants\' changes','The GLM\'s error term leaves out how much participants differ in their change; a t-test of participants\' changes'))
n('fig7-nback-rt-means',('(single trials without the limit give three of four contrasts)','(single trials without the limit, or without sub-011\'s 2-back before training, give three of four contrasts)'))
n('nback-2back-rt-group-difference',
 ('The result rests on the 1500 ms limit; without it (a) has p = 0.030 (mean of logs; 0.040 without letters followed by a gap) and 0.084 (log of the mean).',
  'The result is borderline and depends on the recordings used. Copied recordings in, p = 0.066; without sub-011\'s recording before training, 0.056; with the surviving half of sub-012\'s own 2-back in place of its copy, 0.038 (0.072 with the log of the mean), which would reproduce the claim. Without the 1500 ms limit (a) has p = 0.030 (0.084 with the log of the mean), but those values include artefacts and are not counted as support.'),
 (' Copied recordings in, p = 0.066.',''))
n('table1-nback-correct-session',('Below 0.05 under every variant; per 280 letters with the copies F = 8.38.',
  'Without sub-011\'s 2-back before training p = 0.043; per 280 letters with the copies F = 8.38. Above 0.05 in one variant, with sub-012\'s own half recording scaled up to 280 letters (p = 0.060; 0.009 when all recordings are put on 280 letters).'))
n('table1-nback-correct-response-type',('no variant run gives it.','no variant run gives it (rates 499.5, the others 11888 or more), so the measure the paper used is uncertain.'))
n('table1-nback-correct-no-group-effect',
 ('With the copied recordings in, as deposited, group by response has p = 0.037, which would be partially reproduced.',
  'The outcome depends on leaving the copies out. With them in, as deposited and as the authors very likely had them, group by response has p = 0.037, which would be partially reproduced. With sub-012\'s own 2-back in place of its copy it has p = 0.052 (counts) and 0.049 (per 280 letters); without sub-011\'s 2-back before training, 0.069. Group by session has p of 0.19 or more in every variant.'))
n('sart-no-behavioural-change',('(p = 0.15 for the interaction)','(p = 0.15 for the interaction), and without sub-018\'s recording before training, which the README says was excluded (p = 0.14)'))
n('localglobal-no-behavioural-change',
 ('The count effect comes from missing trials (sub-014 and sub-022 before training, sub-004 after); for correct rates the interaction has p = 0.67 and session p = 0.040, and without the four participants with missing trials the count has p = 0.087. The reaction time effect stays without them (p = 0.0034), but a participant-level test gives p = 0.16.',
  'The count effect largely measures missing trials (sub-014 and sub-022 before training, sub-004 after, sub-012 in both), so the outcome is not evidence of a training effect on accuracy. For correct rates the interaction has p = 0.67 and session p = 0.040; without the four participants with missing trials 0.15 and 0.12, and the count has p = 0.087. Reaction times without them have p = 0.0034 (session) and 0.026 (interaction), so the criterion fails there too. Rates with every participant\'s reaction times would give partially reproduced. With one value per participant no effect is significant (p = 0.16 or more; 0.13 or more without the four).'))
n('fig8-nf-gamma-increase-2back',
 ('with or without component removal or the copied recordings.','with or without component removal, with the copied recordings in, without sub-011, or with sub-012\'s own 2-back.'),
 ('with the copies in (12), 10 electrodes fall.','with the copies in (12), 10 electrodes fall. Without the three participants whose component maps do not fit, the fall stays near 2 dB but is not significant (n = 7). Power falls at all frequencies above about 15 Hz, more at higher ones (temporal electrodes 2.5 dB in 30-45 Hz, 4.3 dB in 65-95 Hz), which looks like muscle activity or recording noise and should not be read as a neural effect; its cause is not established.'),
 ('which time range and spectral estimate were used, and were the two copied recordings in the analysis?','and which time range and spectral estimate were used?'))
n('fig8-sham-gamma-no-change-2back',('0.81 without component removal)','0.81 without component removal, 0.98 without sub-011\'s recording before training)'))
o=O['gamma-no-group-interaction-2back']; o['assumed']=True
n('gamma-no-group-interaction-2back',('With the copied recordings in, as deposited, 10 or 11 electrodes are significant under the claim\'s seed.',
  'Without sub-011 the range is 0.059 to 0.075. The outcome rests on the treatment of the two copied recordings. With them in, as deposited and as the authors very likely had them, 10 or 11 electrodes are significant under the claim\'s seed. With sub-012\'s own 2-back in place of its copy 11 to 15 are, and none without component removal. Either would be not reproduced, so the absence is weakly supported. Question for the authors, were the 2-back recordings filed under sub-007 and sub-012 in the analysis?'))
o['deviations'].insert(1,'Assumed that sub-007 and sub-012 are left out, and that what is left of sub-012\'s own 2-back (184 s in sourcedata, with no list of bad electrodes, segments or components) does not replace its copy. A copy is not a second participant. The paper does not mention either problem; the outcome changes under both alternatives.')
n('sart-localglobal-eeg-no-change',('0.090 to 0.173 over seeds).','0.090 to 0.173 over seeds), nor in the SART without sub-018\'s recording before training (0.75 or more).'))
# key order: assumed after output
for c in d['outcomes']:
    if 'assumed' in c and list(c).index('assumed')>list(c).index('notes'):
        v={}; 
        for k in c:
            if k=='notes': v['assumed']=True
            if k!='assumed': v[k]=c[k]
        c.clear(); c.update(v)
F=d['findings']
def f(i,a,b): assert F[i]['statement'].count(a)==1,(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
f(0,'Of sub-012\'s own 2-back recording a 77 s fragment remains in sourcedata.','About half of sub-012\'s own 2-back recording remains in sourcedata, in two files of 184 s and 77 s.')
f(5,'The .set files hold unfiltered signals with offsets of thousands of microvolts, and both recordings are there.','The .set files hold unfiltered signals with offsets of thousands of microvolts, except sub-011\'s 2-back before training, which was processed before it was saved (offset 1 microvolt). Both recordings are there, complete and equal to their source files.')
f(11,'and whether the 2-back recordings filed under sub-007 and sub-012 were used?','and whether the 2-back recordings filed under sub-007 and sub-012, on which the cleaning lists for these participants were made, were used?')
F.append(dict(kind='format_error',statement='Three source files named .bdf are MATLAB files (GE1_NB2_1BDFdata, GE1_SART1 and MA1_SART), so a BDF reader fails on them. The first holds 184 s of sub-012\'s own 2-back before training (110 letters, 31 of 34 targets answered), which the folder of sub-012 lacks. With the 77 s BDF file GE1_NB2_1 it gives 148 letters.',severity='minor',notebook='reproduce_brandmeyer_2020.ipynb',output='finding-own-2back'))
F.append(dict(kind='other',statement='The authors\' cleaning lists for the 2-back before training of sub-007 and sub-012 were made on the copied recordings. Sub-012\'s list has the same seven bad segments as sub-009\'s, and its and sub-007\'s component maps match those of sub-009 and sub-006 (|r| of 0.99 or more). The paper\'s 24 complete participants therefore very likely count sub-006 and sub-009 twice in the 2-back.',about='paper'))
V=[]
def v(c,o,reason,resp): V.append(dict(claim=c,agrees=True,outcome=o,reason=reason,response=resp))
NR,PR,R='not_reproduced','partially_reproduced','reproduced'
v('fig7-nback-rt-group-session-interaction',NR,'Under the best-supported reading, O1(a) with the 1500 ms limit, F(1,108) = 2.47, p = .119 (log of mean p = .095). The direction matches (NF -0.023, sham +0.003). Single trials give p < .0001, but the criterion prefers (a) when readings disagree. (Problem 3) The GLM error term ignores between-person variation in change; this is the paper\'s own method, so it is not an error by the analyst. In the verifier\'s simulation with no group effect, group by session was significant in 22% of runs when participants varied in their change, and in 8% when they did not. (Problem 5) The no limit variants contain artefacts, with "reaction times" up to 22 s next to gaps in the events, and should not count as support. (Problem 4) A variant without sub-011\'s pre 2-back is needed.',
 'The result now says that the error term leaves out variation between participants, gives the participant-level test (p = 0.177) next to it, and no longer counts the no-limit results as support. Variants without sub-011\'s 2-back before training (p = 0.100) and with sub-012\'s own 2-back (p = 0.099) are added. Outcome unchanged.')
v('fig7-nback-rt-means',PR,'All four signs agree in every reading. At best 3 of 4 means are within tolerance; sham pre is 2.806 against 2.786. No combination puts all four contrasts on the paper\'s side of .05.','The two added variants give the same: 3 of 4 means, 4 of 4 signs, and no reading with all four contrasts. Outcome unchanged.')
v('nback-2back-rt-group-difference',NR,'Borderline. With the 1500 ms limit, the interaction has p = .056 (log of mean .101), and NF vs sham after training has p = .37 (GLM) and .62 (t-test). It falls below .05 only on single trials (.013) or with no limit (.030). (Problem 4) The p = .056 is close enough to .05 that a variant without sub-011\'s pre 2-back is needed. (Problem 5) The significant no-limit results should not count as support.',
 'Without sub-011\'s recording p = 0.056. Recovering sub-012\'s own 2-back (Problem 9) adds a variant the verifier did not see, p = 0.038 (0.072 with the log of the mean), which would reproduce the claim. It does not decide, as the recording is about half complete and not among the dataset\'s sub-012 files. The result and notes now call the outcome borderline and give this. Outcome unchanged.')
v('table1-nback-correct-condition',R,'F(2,238) = 105.2, p < .0001; correct responses fall 273.7 > 247.4 > 226.1.','No change to the result. The added variants agree.')
v('table1-nback-correct-session',R,'F(1,238) = 4.75, p = .030, more correct after training. All variants have p < .05.','Without sub-011 p = 0.043. One added variant is above 0.05, sub-012\'s own half recording scaled up to 280 letters (p = 0.060), so the result no longer says that every variant is below it. Outcome unchanged.')
v('table1-nback-correct-response-type',R,'Response F = 12146 and condition by response F = 16.3, both p < .001. The response F is about 13 times the paper\'s 900.74. (Problem 10) The paper probably scaled the responses differently; rates give 499.5. The notebook should say that the measure is uncertain.','The result and the notes now say that the measure behind the paper\'s F is uncertain. Outcome unchanged.')
v('table1-nback-correct-no-group-effect',R,'Depends on the exclusion. None of the eight group terms has p < .05; the smallest is group by response, .066. With the two copied recordings kept, group by response has p = .037, which would be partially_reproduced. (Problem 1) The exclusion is justified, but the paper\'s 242 error df need all 288 cells, so the authors evidently had a value in the two affected cells, probably from these copies. The conclusion should state this dependence.',
 'The result, the summary, the README and the notes now open with this dependence. The authors\' cleaning lists, compared in the finding\'s cell, support the verifier\'s inference that they had the copies. Without sub-011 the smallest p is 0.069. Outcome unchanged.')
v('sart-no-behavioural-change',R,'Session and group by session, counts p = .73 and .83; RT p = .31 and .090. (Problem 4) The README says sub-018\'s pre SART was excluded, and it is used without comment or a variant.','A variant without that recording is added (counts p = 0.72 and 0.83, reaction times 0.24 and 0.14). Outcome unchanged.')
v('localglobal-no-behavioural-change',NR,'Group by session on counts has p = .0006 (O4 b .023), and session on RT has p = .003. The count effect comes largely from missing trials. Without those four participants it is .087, but RT group by session becomes .026, so the criterion fails either way. (Problem 2) "Not reproduced" should not be presented as a training effect on accuracy; combining rate with full-sample RT (.068) would give partially_reproduced. (Problem 3) Participant-level tests are not significant (.158 and .379). It asked for group by session on correct rate without subs 4, 12, 14 and 22.',
 'The rate without the four participants is added (group by session p = 0.15, session p = 0.12), with participant-level tests for counts, rates and reaction times, all not significant. The result now opens by saying that it is not evidence of a training effect on accuracy, and states the reading that would give partially reproduced. Outcome unchanged.')
v('fig8-nf-gamma-increase-2back',NR,'No electrode increases under any reading. Gamma decreases at 31 of 64 electrodes at FDR .05, including AFz, Fz and four of the five named left electrodes. (Problem 7) Component removal has a fallback in 20 of 144 recordings, three of them 2-back recordings, all in NF; without component removal NF still shows 20 decreases and no increase. (Problem 8) The decrease is not explained. It could be muscle or recording-noise differences between days and should not be read as a neural effect. It asked for levels per participant, a spectrum up to 100 Hz, a split by temporal and central electrodes, and a check of the component maps\' channel order.',
 'All are added. Power falls at all frequencies above about 15 Hz and more at higher ones, so the fall is not specific to gamma, and the result says it should not be read as neural. The temporal fall is larger than the central one, but not significantly (p = 0.16), and the changes do not go with those in the other two tasks, so the cause stays open. The blink component\'s map fits the channel order in all 124 recordings whose maps fit. Without subs 18, 19 and 24 the decrease is not significant (n = 7). Outcome unchanged.')
v('fig8-sham-gamma-no-change-2back',R,'No significant electrode in any time range; smallest corrected p is at least .99, or .81 without component removal.','Variants without sub-011, a sham participant, are added (smallest corrected p 0.98). Outcome unchanged.')
v('gamma-no-group-interaction-2back',R,'Depends on the exclusion. No significant electrode in (a), (b) or (c); smallest corrected p is .057 to .088 across seeds. With the copies kept, 10 to 11 electrodes are significant in the main run, which would be not_reproduced. (Problem 1) The conclusion should state this dependence. (Problem 4) About .07 is close enough to .05 that a variant without sub-011 is needed.',
 'Without sub-011 no electrode is significant (0.059 to 0.075). Sub-012\'s own 2-back, recovered for Problem 9 and not seen by the verifier, makes 11 to 15 electrodes significant. The result, summary, README and notes now say that the outcome rests on the treatment of the copies and that the absence is weakly supported, and the outcome is marked as resting on an assumption. Outcome unchanged; round 2 should look at this choice.')
v('sart-localglobal-eeg-no-change',R,'On the claims file\'s assumption. Gamma shows no significant electrode in either task, group test or interaction; smallest corrected p is .09.','SART gamma without sub-018\'s recording before training is added (smallest corrected p 0.75 or more). Outcome unchanged.')
for o in d['outcomes']:
    if o['outcome']=='blocked':
        q='participants.tsv holds only id and group; there is no questionnaire file.' if o['claim']=='strategy-self-report' else 'The file list (1325 files) holds only LG, NB1-3 and SART recordings, with no training or baseline files in sub-*, sourcedata or code. ds001787 (v1.1.1) has one task, "meditation", and three sessions. No part is testable.'
        v(o['claim'],'blocked','data_missing. '+q,'No change.')
order=[o['claim'] for o in d['outcomes']]; V.sort(key=lambda x:order.index(x['claim']))
d['verifications']=[dict(date='2027-01-01',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s full text. The verifier tested the helpers on synthetic data and read the archive\'s file list, README, participants table, cleaning lists, task scripts and file headers. Its report is transcripts/brandmeyer-2020/verifier-1-report.md. Problems it tied to no single claim: 6 (2-back event timing unsettled, which weakens readings (b) and (c)) is now said in the notebook; 9 (sub-012\'s own 2-back is described incompletely) is corrected, with the file read and used for a variant; 11 (O8 and the header of the claims file, where it found no misreading of the paper that changes a criterion) needs no question to a reader.',results=V)]
class D(yaml.SafeDumper): pass
yaml.dump(d,open(P,'w'),Dumper=D,sort_keys=False,width=120,allow_unicode=True)
t=open(P).read(); print('dash' ,'—' in t,'rather' in t)
E
python $TMPDIR/rec.py && git diff --stat && python tools/entry.py check entries/brandmeyer-2020 | tail -5
(time python tools/entry.py all entries/brandmeyer-2020) 2>&1 | tail -6
python $TMPDIR/show.py executed/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb 06a 13a 50a 61 | grep -v "^  *[0-9]* *\(NF\|sham\) "
grep -rn "rather\|—" entries/brandmeyer-2020/*.md entries/brandmeyer-2020/battery.py entries/brandmeyer-2020/*.ipynb | head; date -u
```

```
tools/author_notes.py:105:    path(key).write_text(yaml.safe_dump(body, sort_keys=False, allow_unicode=True, width=100))
tools/author_notes.py:114:        print(yaml.safe_dump({"notes": load(paper_records.resolve(argv[1]))}, sort_keys=False, allow_unicode=True))
tools/authors.py:96:                   + yaml.safe_dump({"schema_version": 1, "papers": dict(sorted(known.items()))}, sort_keys=False,
tools/authors.py:97:                                    allow_unicode=True, width=120))
tools/build_reuse_targets.py:146:                            + yaml.safe_dump(body, sort_keys=False, width=100, allow_unicode=True))
tools/build_reuse_targets.py:153:    reuse_path.write_text(HEADER + yaml.safe_dump({"schema_version": 1, "papers": listed}, sort_keys=False,
tools/build_reuse_targets.py:154:                                                  width=110, allow_unicode=True))
tools/build_site.py:112:               f'<path d="{MARK_LOOP}" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>'
tools/build_site.py:113:               f'<path class="tick" d="{MARK_TICK}" fill="none" stroke-width="3.4" stroke-linecap="round" '
tools/build_site.py:119:    return (f'<g transform="translate({cx - 6.72:.2f} {cy - 6.72:.2f}) scale(.42)" stroke-width="3.6">'
schema_version: 3
id: brandmeyer-2020-01
datasets:
- archive: openneuro
  id: ds004350
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 47, in <module>
    f(11,'and whether the 2-back recordings filed under sub-007 and sub-012 were used?','and whether the 2-back recordings filed under sub-007 and sub-012, on which the cleaning lists for these participants were made, were used?')
    ~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/rec.py", line 44, in f
[... 71 more lines not kept]
```

**Agent**

The run passed, but the record script stopped on an off-by-one in a finding's index, before writing anything. I'm fixing that, plus one sentence on the non-blink components (median r = 0.62).

**Agent calls Bash**

```bash
sed -i "s/^f(11,/f(10,/" $TMPDIR/rec.py
python - <<'E'
import json
P='entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb'; nb=json.load(open(P))
for c in nb['cells']:
    if c['id']=='cell-13b':
        s=''.join(c['source']); a='The other removed components are often local and cannot be checked this way.'; assert a in s
        c['source']=s.replace(a,'The maps of the other\nremoved components follow their neighbours less closely (median r 0.62), so this check says less about them.').splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python $TMPDIR/rec.py && python tools/entry.py check entries/brandmeyer-2020 | tail -5
(time python tools/entry.py all entries/brandmeyer-2020) 2>&1 | tail -6
python - <<'E'
import json,re
a,b=[json.load(open(p)) for p in('executed/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb',__import__('os').environ['TMPDIR']+'/dev/out.ipynb')]
g=lambda n:{c['id']:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in n['cells']}
A,B=g(a),g(b); print('cells differing from dev run:',[k for k in A if A[k].split()!=B.get(k,'').split() and A[k]])
import yaml
d=yaml.safe_load(open('attempts/brandmeyer-2020-01.yaml')); print(len(d['outcomes']),len(d['verifications'][0]['results']),len(d['findings']),[ (o['claim'],o['outcome']) for o in d['outcomes'] if o['outcome']!='blocked'])
E
git status --short; python $TMPDIR/show.py executed/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb 05 13a 49 50a 52 55 58 >/dev/null; date -u
```

```
dash False False
0 error(s)
0 error(s)
pass  reproduce_brandmeyer_2020.ipynb  (151 s)

real	2m50.561s
user	5m24.676s
sys	1m3.479s
cells differing from dev run: ['cell-01', 'cell-06a', 'cell-12', 'cell-13a', 'cell-50a', 'cell-61']
23 23 15 [('fig7-nback-rt-group-session-interaction', 'not_reproduced'), ('fig7-nback-rt-means', 'partially_reproduced'), ('nback-2back-rt-group-difference', 'not_reproduced'), ('table1-nback-correct-condition', 'reproduced'), ('table1-nback-correct-session', 'reproduced'), ('table1-nback-correct-response-type', 'reproduced'), ('table1-nback-correct-no-group-effect', 'reproduced'), ('sart-no-behavioural-change', 'reproduced'), ('localglobal-no-behavioural-change', 'not_reproduced'), ('fig8-nf-gamma-increase-2back', 'not_reproduced'), ('fig8-sham-gamma-no-change-2back', 'reproduced'), ('gamma-no-group-interaction-2back', 'reproduced'), ('sart-localglobal-eeg-no-change', 'reproduced')]
 M attempts/brandmeyer-2020-01.yaml
 M entries/brandmeyer-2020/README.md
 M entries/brandmeyer-2020/battery.py
 M entries/brandmeyer-2020/reproduce_brandmeyer_2020.ipynb
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
[... 7 more lines not kept]
```

**Agent**

I've worked through round 1: no outcome changed, and the verifier's outcomes match mine on all 23 claims. The entry passes its checks and a clean run (151 s), and nothing is committed. One outcome, the gamma group by session interaction, is fragile and needs a close look in round 2.

**For round 2 to check**
- **The copied 2-back files:** the authors' own cleaning lists for sub-007 and sub-012 were made on the copied recordings, so the paper very likely counted sub-006 and sub-009 twice.
- **Sub-012's own 2-back:** about half of it survives in `sourcedata`, mostly in a MATLAB file named `.bdf`. I use it only as a variant, because it is incomplete and has no cleaning list.
- **Gamma interaction (`gamma-no-group-interaction-2back`):** I kept it as reproduced, but marked it as resting on an assumption.
  - With the two copied recordings left out, no electrode is significant.
  - With the copies in, 10 or 11 electrodes are significant; with sub-012's own recording, 11 to 15 are. Either would make it not reproduced.
- **2-back reaction times:** still not reproduced, but borderline. The interaction has p = 0.056, or 0.038 with sub-012's own recording.

**Added or corrected**
- **README exclusions:** results without sub-011's 2-back and sub-018's SART, which the README says were excluded. No outcome changes.
- **Gamma fall:** levels per participant, spectra to 100 Hz and a temporal/central split. Power falls at all frequencies above about 15 Hz, so I no longer present it as a gamma effect. Its cause is still unknown.
- **Component maps:** the channel order fits the blink component in all 124 recordings whose maps fit.
- **Local-global task:** correct rates without the four participants with missing trials, plus participant-level tests. The text now says the result is not evidence of a training effect on accuracy.
- **Smaller text fixes:**
  - Reaction times without the 1500 ms limit no longer count as support.
  - The conclusions say which results depend on leaving out the copies.
  - The session effect on correct responses is no longer described as significant in every variant.
- **Findings:** two new ones at the end of the list (the misnamed MATLAB files and the authors' use of the copies), and corrections to three existing ones.

**Not done**
- I did not test the 2-back event timing one recording at a time. The notebook says this weakens the two readings that depend on it.
- I added no question for a reader, because the verifier found no misreading of the paper that changes a criterion.
- I did not repeat the verifier's simulation of the statistical model; participant-level tests cover that point.

## End of run

35 turns, 19 minutes, $3.33 at API prices, result: success.
