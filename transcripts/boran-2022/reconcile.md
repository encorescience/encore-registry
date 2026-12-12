# boran-2022 · reconcile · run 48964584778

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cd  grep -n "^#" docs/protocol.md | head -80; ls; ls attempts | grep boran; ls entries/boran-2022 earlier-entry
```

```
Sat Dec 12 10:53:51 UTC 2026
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 677,765p docs/protocol.md
```

```
## Repeat attempts

When a dataset changes after an attempt, for example after its owners fix
what an attempt found, or when the protocol changes, a new attempt tests the
dataset again. It is made blind: it is an attempt in its own right, not a
check of the one before it.

- **Blind.** The author's runs (author, author-answers and each
  author-revise) see no earlier attempt on the dataset: not its record, entry,
  questions, transcripts or notes, and not the repository's history.
  `tools/blind.sh` takes them out of the checkout before each run and puts
  them back after it, and the run may not fetch the registry's website. The
  author keeps the claims file, unless the earlier attempt is deprecated and
  a reader wrote it again, and writes a new entry under the same name, a new
  notebook from scratch, and the record under the next number (`-02`). The
  verifiers see only this attempt, as always. Each finding is recorded as the
  attempt found it, with nothing about earlier attempts in its statement.
- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
  (`docs/agents/reconcile.md`), compares it with the attempt before it and
  writes a `reconciliation` block in the new record. It first checks, with
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/boran-2022-01.yaml; echo ======; cat attempts/boran-2022-02.yaml
```

```
<persisted-output>
Output too large (103.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a55800b1-c01a-4f2d-827c-c0accdff0350/tool-results/bl6sas17o.txt

Preview (first 2KB):
schema_version: 3
id: boran-2022-01
datasets:
- archive: dandi
  id: "000575"
  version: 0.231010.1811
  doi: 10.48324/dandi.000575/0.231010.1811
  relation: primary
paper: doi:10.1016/j.neuroimage.2022.119123
date: 2026-10-30
entry: boran-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
for f in ['attempts/boran-2022-01.yaml','attempts/boran-2022-02.yaml']:
  d=yaml.safe_load(open(f))
  print('=====',f, list(d.keys()))
  print(d['provenance'], d.get('dataset'), d.get('datasets'))
  for o in d['outcomes']: print(o['claim'], o['outcome'], o.get('reason',''), o.get('measured',''))
"
```

```
===== attempts/boran-2022-01.yaml ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications', 'findings_review']
{'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-5', 'protocol': 'pilot-12'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/catalystneuro/encore/actions/runs/41115883209'}} None [{'archive': 'dandi', 'id': '000575', 'version': '0.231010.1811', 'doi': '10.48324/dandi.000575/0.231010.1811', 'relation': 'primary'}]
behavior-accuracy-by-set-size reproduced  [97.76, 97.9, 84.32, 72.6, 88.15, 89.78]
behavior-capacity reproduced  [3.23, 2.25, 5.0, 3.0, 2.11, 4.5]
table1-capacity-and-neurons reproduced  [33, 36, 106, 85, 29, 96, 48, 150, 23, 62, 11, 57, 73, 2.41, 2.25, 3.04, 3.0, 2.87, 3.88, 3.0, 3.23, 3.58, 3.81, 5.0, 3.83, 4.5]
behavior-rt-set-size partially_reproduced  [2678, 68.8, 48.47]
neurons-recorded reproduced  [809, 467, 196, 146, 50.6, 25.4, 11, 96]
spike-sorting-quality not_reproduced  [0.79, 1.77, 5.93, 2.31]
firing-rates-by-period reproduced  [1.079, 1.111, 1.089, 1.091, 1.033, 0.531, 2.45, 0.536, 2.524, 0.511, 2.516, 0.537, 2.508, 0.509, 2.338]
fig2c-maintenance-neurons reproduced  [58, 21, 15]
fig2d-workload-modulated-maintenance-neurons not_reproduced  [2, 0, 2, 2, 1]
maintenance-neurons-correct-vs-incorrect not_reproduced  [56, 18]
fig3b-test-neurons partially_reproduced  [86, 35, 34, 17]
fig4a-dpca-separates-set-sizes not_reproduced  [32.88, 81.41]
fig4b-speed-lowest-in-maintenance reproduced  
fig4c-distance-largest-in-maintenance partially_reproduced  
fig4d-decode-workload-all not_reproduced  [44.2, 44.2, 45.8]
fig4d-decode-workload-regions not_reproduced  [46.7, 47.5]
decode-performance-not-significant reproduced  [46.2, 48.1, 53.8, 46.2]
===== attempts/boran-2022-02.yaml ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verificati
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
for f in ['attempts/boran-2022-01.yaml','attempts/boran-2022-02.yaml']:
  d=yaml.safe_load(open(f))
  print('=====',f)
  for i,x in enumerate(d['findings'],1): print(i, yaml.safe_dump(x, width=150)); print()
"
```

```
===== attempts/boran-2022-01.yaml
1 about: data
kind: other
statement: 'The spikes may be misaligned with the trial table. Workload information in the spikes (squared t of low against high workload, summed over units)
  is at chance in every session when the spikes of trial window i are paired with the label of trial i (p = 0.12 to 0.94 against shuffled labels). Pooled
  over the 7 sessions with all 192 trials it peaks when they are paired with the label of trial i + 3 (corrected p = 0.005), and decoding workload from
  all neurons gives 0.46 as deposited, below scrambled labels, against 0.60 with every session moved by three trials. Session by session the shift is supported
  less: of the 7 complete sessions only P03S1 and P06S1 have p < .05 at a shift of three trials, P02S1 has p = 0.95 there and four others peak at other
  shifts, and the pooled peak is weighted toward P03S1 and P06S1 (52 and 96 units). In the 9 sessions with fewer trials no single shift carries the information,
  and the trial table holds no source numbering that would show where trials were left out. A single offset is therefore not established. Within trials,
  the spikes are consistent with the epochs.'


2 kind: metadata_error
statement: The location of each unit is the atlas label of the macro contact whose number equals the unit's microwire number (for example the units on wire
  AHL6 get the label of contact AHL6, in the middle temporal gyrus). The microwires protrude from the tip of the electrode, so these are not the units'
  locations; 614 of 809 units get a label outside hippocampus, parahippocampal gyrus and amygdala.


3 kind: metadata_insufficient
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,path=''):
  if isinstance(o,dict):
    for k,v in o.items():
      if k=='reconciliation': print(path, json.dumps(v,indent=1))
      find(v,path+'/'+k)
find(s)
"; grep -n '"found"' -A12 schemas/attempt.schema.json | head -30; grep -rn "reconciliation" attempts/*.yaml | head
```

```
/properties {
 "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "earlier",
  "date",
  "blind",
  "findings"
 ],
 "properties": {
  "earlier": {
   "description": "The id of the attempt compared with.",
   "type": "string"
  },
  "date": {
   "type": "string",
   "format": "date"
  },
  "blind": {
[... 147 more lines not kept]
```

**Agent**

Now the blind audit.

**Agent calls Bash**

```bash
cd  tools/blind.sh audit boran-2022 2>&1 | head -80
```

```
transcripts/boran-2022/author-revise-1.md:78:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/boran-2022/author-revise-1.md:106:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/boran-2022/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/boran-2022/author.md:2652: "content": "schema_version: 3\nid: boran-2022-02\ndatasets:\n- archive: dandi\n  id: \"000575\"\n  version: 0.231010.1811\n  doi: 10.48324/dandi.000575/0.231010.1811\n  relation: primary\npaper: doi:10.1016/j.neuroimage.2022.119123\ndate: 2026-12-12\nentry: boran-2022\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48912095986\noutcomes:\n- claim: behavior-accuracy-by-set-size\n  outcome: reproduced\n  notebook: reproduce_boran_2022.ipynb\n  output: claim:behavior-accuracy-by-set-size\n  measured: [97.8, 97.9, 84.3, 72.6, 88.2, 89.78]\n  notes: Reading (a), trials pooled over the 16 sessions, gives 97.8, 97.9, 84.3 and 72.6% at set sizes\n    1, 2, 4 and 6 and 88.2% overall; reading (b), the mean of session percentages, gives 97.7, 97.9,\n    84.4, 72.5 and 88.1%. The repeated-measures F(3, 45) is 89.78 against the paper's 89.79, with\n    permutation p = 0.0002 (4999 within-session shuffles) under all five seeds.\n  deviations:\n  - The permutation scheme of the repeated-measures ANOVA (set-size labels shuffled within each\n    session, 4999 shuffles) is the claims file's reading; the paper does not give it.\n- claim: behavior-capacity\n  outcome: reproduced\n  notebook: reproduce_boran
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls transcripts/boran-2022/; grep -n -o ".\{80\}boran-2022-01.\{80\}" transcripts/boran-2022/*.md | head; grep -n -o -i ".\{60\}\(earlier attempt\|previous attempt\|second independent\|attempt again\).\{60\}" transcripts/boran-2022/author*.md | head -20
```

```
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
transcripts/boran-2022/author.md:1829: is run where the data allow\nit. Repeat attempt, blind: no earlier attempt on this dataset was seen.\n\nSeeds: each claim's generator 
transcripts/boran-2022/author.md:2643:le step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md
```

**Agent calls Bash**

```bash
cd  ls claims | grep boran; python -c "
import yaml
c=yaml.safe_load(open('claims/boran-2022.yaml'))
for x in c['claims']:
  if x['id'] in ('neurons-recorded','fig2c-maintenance-neurons','fig4c-distance-largest-in-maintenance','fig4a-dpca-separates-set-sizes','fig4b-speed-lowest-in-maintenance'): print(yaml.safe_dump(x,width=150))
" ; git log --oneline -- claims/boran-2022.yaml | head
```

```
boran-2019.yaml
boran-2022.yaml
criterion: The paper groups neurons by "anatomical region" (Methods 2.5) and shows the microwire tip locations colour-coded by region (Figure 1d legend),
  but does not say how a neuron's region is assigned. Readings (a) by the anatomical location of the microwire tips, as Figure 1d shows them, and (b) by
  electrode name, hippocampus the head and body electrodes (AH and PH, Table 1 legend), entorhinal cortex EC and amygdala A. The per-region claims (fig2c,
  fig2d, fig3b, fig4d) use the reading under which this claim is judged. Reproduced when, under one reading, all values are within tolerance.
expected:
- quantity: neurons, all
  tolerance: 80.9
  value: 809
- quantity: neurons, hippocampus
  tolerance: 45.4
  value: 454
- quantity: neurons, entorhinal cortex
  tolerance: 20.9
  value: 209
- quantity: neurons, amygdala
  tolerance: 14.6
  value: 146
- quantity: mean neurons per session
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git log --oneline | wc -l; c=$(git log -1 --format=%H -- attempts/boran-2022-01.yaml); echo $c; git show $c --stat | head; diff <(git show $c:entries/boran-2022/entry.yaml) earlier-entry/entry.yaml && echo same; cat earlier-entry/README.md | head -30
```

```
1
a059a617ba35c07a0a0618cc7482236cd89f15f5
commit a059a617ba35c07a0a0618cc7482236cd89f15f5
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Sat Dec 12 10:42:10 2026 +0000

    Agent run on boran-2022: author-revise-2 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48956841359
    
    Account: unverified

4c4
< title: Persistent firing in the human medial temporal lobe during visual working memory (Boran et al. 2022)
---
> title: Persistent firing of human MTL neurons in visual working memory (Boran et al. 2022)
6,9c6,9
<   000575, which holds the behaviour and the sorted units of 13 epilepsy patients (16 sessions, 809
<   neurons) in a change detection task with set sizes 1, 2, 4 and 6. It recomputes the behaviour and
<   capacities, the neuron counts and spike sorting quality, the maintenance and test neurons, the
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
d=yaml.safe_load(open('attempts/boran-2022-01.yaml'))
for o in d['outcomes']:
  if o['claim'] in ('neurons-recorded','fig2c-maintenance-neurons','fig4c-distance-largest-in-maintenance','fig4b-speed-lowest-in-maintenance','fig4a-dpca-separates-set-sizes'): print(yaml.safe_dump(o,width=150))
"
```

```
assumed: true
claim: neurons-recorded
deviations:
- 'Reading (a) takes the location of the microwire tips from the atlas labels of each bundle''s contacts, as the microwires protrude 4 mm from the electrode
  tip (Methods 2.3) and Figure 1d shows the "Location of the microelectrodes at the tip of the depth electrodes" color-coded by region. The files hold no
  location for the wires themselves. PhG (parahippocampal gyrus) is read as entorhinal cortex. The tip contact (contact 1) gives the region where it has
  an MTL label. Assumption (a2), for the 133 units whose tip contact is labelled unspecific or FuG (all on hippocampal electrodes), the label of the contact
  nearest the tip with an MTL label, and the electrode name where no contact has one (60 units). It is preferred to the electrode name (a1) because it uses
  the bundle''s own atlas labels before its target name; both are shown, and Figure 1d colours every site as one of the three regions. The grounding is
  weak: (a2) differs from (a1) only for the 28 units on PHR of participant 8, and it places them by contacts 2 and 3, which lie further from the protruding
  wire tips than contact 1. Under (a1) the entorhinal count is 168, below the tolerance floor of 188.1.'
measured:
- 809
- 467
- 196
- 146
- 50.6
- 25.4
- 11
- 96
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
d=yaml.safe_load(open('attempts/boran-2022-02.yaml'))
for o in d['outcomes']:
  if o['claim'] in ('neurons-recorded','fig2c-maintenance-neurons','fig4c-distance-largest-in-maintenance','fig4b-speed-lowest-in-maintenance','fig4a-dpca-separates-set-sizes'): print(yaml.safe_dump(o,width=150))
"
```

```
claim: neurons-recorded
deviations:
- The files give no region per unit and no microwire location. Reading (a) takes the atlas label of contact 1 of the unit's macro shaft, the contact nearest
  the microwire tips (paper 2.3, "a bushel of nine microelectrodes protruding 4 mm from its tip"), and maps Hipp, Amyg and PhG to the three regions; the
  mapping of PhG (parahippocampal gyrus) to entorhinal cortex is an assumption, as the atlas has no entorhinal label at these contacts. Reading (b) reads
  AH, PH and H as hippocampus.
measured:
- 809
- 362
- 168
- 146
- 50.6
- 25.4
- 11
- 96
notebook: reproduce_boran_2022.ipynb
notes: The files hold 809 neurons in 16 sessions, 50.6 plus or minus 25.4 per session (SD with n minus 1; 24.6 with n), range 11 to 96, all as printed.
  Neither reading of the regions gives the paper's split. By the atlas label of the deepest contact of the unit's shaft (a) the counts are hippocampus 362,
  entorhinal 168 and amygdala 146 (equal to the paper), with 133 units on shafts whose deepest contact has no MTL label (participants 5, 6, 7, 8 and 13).
  By shaft name (b) they are 364, 217 and 226, with 2 units on a shaft named PCL. Hippocampus is outside 454 plus or minus 45.4 under both. The measured
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "^#" docs/pilot-notes.md | sed -n '1,200p' | grep -n -i "pilot"
```

```
Sat Dec 12 10:54:56 UTC 2026
1:1:# Pilot notes
2:16:## Protocol pilot-3 (2026-10-13)
3:59:## Protocol pilot-4 (2026-10-14)
4:88:## Protocol pilot-5 (2026-10-14)
5:113:## Protocol pilot-6 (2026-10-14), at the end of the pilot
6:138:## After the pilot: the first batch (2026-10-14)
7:156:## Protocol pilot-7 (2026-10-15): data in other archives
8:218:## Protocol pilot-8 (2026-10-19): the paper's own words
9:281:## Protocol pilot-9 (2026-10-20): the full text or nothing
10:320:## Protocol pilot-10 (2026-10-20): the reader and the author
11:381:## Protocol pilot-12 (2026-10-27): blind repeat attempts
12:403:## Protocol pilot-13 (2026-10-31): a notebook may take an hour
13:414:## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on
```

**Agent calls Bash**

```bash
cd  grep -n "^## " docs/pilot-notes.md | tail -20; wc -l docs/pilot-notes.md
```

```
16:## Protocol pilot-3 (2026-10-13)
59:## Protocol pilot-4 (2026-10-14)
88:## Protocol pilot-5 (2026-10-14)
113:## Protocol pilot-6 (2026-10-14), at the end of the pilot
138:## After the pilot: the first batch (2026-10-14)
156:## Protocol pilot-7 (2026-10-15): data in other archives
218:## Protocol pilot-8 (2026-10-19): the paper's own words
281:## Protocol pilot-9 (2026-10-20): the full text or nothing
320:## Protocol pilot-10 (2026-10-20): the reader and the author
381:## Protocol pilot-12 (2026-10-27): blind repeat attempts
403:## Protocol pilot-13 (2026-10-31): a notebook may take an hour
414:## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on
423 docs/pilot-notes.md
```

**Agent calls Bash**

```bash
cd  sed -n 381,423p docs/pilot-notes.md; cat protocol.lock 2>/dev/null | head -30; grep -rn "pilot-1[5-9]\|pilot-20" docs/*.md | head -20
```

```
## Protocol pilot-12 (2026-10-27): blind repeat attempts

A repeat attempt used to start from the attempt before it: its author read the
earlier record, edited the earlier entry in place, and said for each earlier
finding whether it was fixed, with the earlier outcome next to each new one.
That anchored it. An error in the earlier attempt was re-checked, not
questioned; a problem the earlier attempt missed was less likely to be looked
for; and two attempts on the same version could not be counted as two
readings, which the registry's paper needs to measure how far results repeat
(the attempts on 001754 are the example: attempt 03 marks each of its findings
"still present" or "new").

Now the author's runs are blind to earlier attempts (`tools/blind.sh` takes
them, and the history, out of the checkout), and a separate run, `reconcile`,
compares the verified attempt with the one before it, in a structured
`reconciliation` block: each earlier finding fixed, partly fixed, still present
or not checked, with a pointer to the new finding; findings the blind attempt
missed but the comparison found are marked `found: on_prompt`; outcomes that
differ get a reason. Finding statements no longer carry the comparison in
their opening words.
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 595,640p docs/protocol.md; grep -rn "pilot-1[5-9]\|pilot-20" --include=*.md . 2>/dev/null | grep -v node_modules | grep -v transcripts | head -20
```

```
the archive names them, including the one the attempt read if it is there
  too. When you looked for it in a later version and it was gone, give
  `fixed_in`, the first such version. The finding stays in the record: the
  dataset's page then shows it as fixed, under the version that had it, and
  it still counts for a paper that used that version. A check that only
  passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in attempts/*-0[2-9].yaml; do python - "$f" <<'EOF'
import yaml,sys
d=yaml.safe_load(open(sys.argv[1]))
r=d.get('reconciliation')
if r and r.get('protocol'): print(sys.argv[1], d['provenance']['agent'].get('protocol'), '|', r['protocol'][:700]); print()
EOF
done 2>/dev/null | tail -30
```

```
attempts/pasquereau-2013-03.yaml pilot-19 | Of the versions after pilot-10, docs/pilot-notes.md describes pilot-12 (blind repeat attempts, compared afterwards by a separate reconcile run), pilot-13 (a notebook may take 60 minutes) and pilot-14 (records filed by paper, using every dataset the paper rests on). Pilot-12 is why this attempt wrote a new entry and notebook without seeing the earlier attempt, and why its finding statements no longer open with still present or new; it is also why findings 3, 6 and 7 of the earlier attempt, which this attempt did not report, were checked here and added with found on_prompt. Pilot-13 and pilot-14 changed nothing here, as the main notebook ran in 851 s and the paper rests on one dataset. The not

attempts/pelot-2020-02.yaml pilot-18 | docs/pilot-notes.md has no section for any version after pilot-14, so what pilot-17 and pilot-18 changed is not recorded there. tools/entry.py gives two rules. From pilot-17 an attempt names the notes of the paper's authors it used; pelot-2020 has no author notes, so this changed nothing. From pilot-18 each finding about the data gives its severity; pelot-2020-02's data findings carry one and pelot-2020-01's do not, and no outcome depends on it. The larger differences between the attempts come from the claims file, rewritten under pilot-18 for all seven datasets of the paper (pelot-2020-01 tested sparc-60 and read the others as inputs), not from a protocol rule.

attempts/petersen-2020-02.yaml pilot-15 | pilot-8 to pilot-10 moved the writing of claims to a reader working from the paper's full text, with every method cited from the paper and each open choice run as named readings, so that no method comes from the code or data the author picks. The claims file of this paper was rewritten that way on 2026-11-15; it drops the session lists and thresholds the earlier version took from the first author's unlinked code, adds eight claims, and fixes the surface fit for fig5cg-compression, and it is the l
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "a2\|nearest" earlier-entry/mtl_wm.py | head -20; grep -n -i "edge_free\|edge-free\|edgefree" entries/boran-2022/mtlwm.py | head -10; grep -n "def region\|133\|deepest" entries/boran-2022/mtlwm.py | head
```

```
23:  of the contact nearest the tip that has one (a2, adopted as an assumption) or the electrode name
533:    span: only time points inside it are averaged; an edge-free span (3 kernel SD from the trial
148:def region_by_name(label: str) -> str:
162:def region_by_atlas(location: str) -> str:
163:    """Reading (a): the atlas label of the shaft's deepest contact (contact 1, the one nearest the
```

**Agent calls Bash**

```bash
cd  sed -n 15,35p earlier-entry/mtl_wm.py; grep -n "def .*region\|tip_contact\|PHR" earlier-entry/mtl_wm.py | head; sed -n 520,545p entries/boran-2022/mtlwm.py
```

```
encoding 0.9 to 1.7 s, maintenance 1.7 to 2.6 s, test 2.6 to 4.6 s. These are the durations of
  the claims file's opening comment (Methods 2.2 and 2.3); the notebook checks them against the
  epochs table of every file.
- Region of a unit: the claims file (neurons-recorded) names two readings. `region_of` gives
  reading (b), the electrode name of the unit's microwire bundle, AH and PH hippocampus, EC
  entorhinal cortex, A amygdala (Table 1 legend). Reading (a), the anatomical location of the
  microwire tips (Figure 1d legend), is built in the notebook's data check from the atlas label of
  each bundle's tip contact. For the units whose tip contact has no MTL label, it takes the label
  of the contact nearest the tip that has one (a2, adopted as an assumption) or the electrode name
  (a1). The `location` column is not used; see the notebook's data check.
- Response time: the files' response timestamps are the conversion's `Response time` plus the
  trial start plus 1.7 s (usz-neuro-conversion, convert_Human_MTL_units_visual_WM.ipynb,
  `write_behavior` and `_get_time_offset`, commit c31dad914fd3f63476750dffff30f119386f60ec).
  `RT_OFFSET_S` recovers the stored `Response time`, read here as the time from test array onset
  (an assumption, checked in the notebook; the Figure 1c legend measures RT from test onset).
- Permutation tests: `perm_ttest` is the two-sided permutation t-test of EEGLAB statcond that
  Methods 2.6 names, paired (sign flips of the per-trial differences) or unpaired (shuffling the
  pooled values between the two groups). The number of permutations (1000) is the claims file's
  standard choice.
"""
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -15 attempts/boran-2022-02.yaml; echo ----; sed -n '/^reconciliation:/,/^[a-z_]*:$/p' attempts/valero-2022-02.yaml | head -40
```

```
response: "Kept critical. The statement now says that only the shared identifier inside the files
      marks the copies. No versions or fixed_in are given because the version read, 0.231010.1811, is
      the only published version of the dandiset (the draft has the same 18 assets), so there is no
      later version to look in."
  - finding: 2
    agrees: true
    reason: "The output shows it. Cell 8 (finding-unit-electrodes) prints ECR contacts spaced 4.1 to
      6.3 mm apart, about 36 mm over seven gaps; units sit on rows ECR1 to ECR8, and ECR3 to 8 are
      labelled superior temporal gyrus; 614 of 809 units get a non-MTL region. That these row numbers
      are microwire numbers is an inference, but it fits the units' spread over rows 1 to 8 and the
      paper's statement that the microwires protrude 4 mm from the tip. Critical is right; units are
      filed under the wrong area, nothing in the files flags it, and region analyses that take
      location as given come out wrong. No versions or fixed_in are given."
    response: "Kept critical. No versions or fixed_in, as for finding 1, because 0.231010.1811 is the
      only published version."
----
reconciliation:
  earlier: valero-2022-01
  date: '2026-12-03'
  blind: true
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> attempts/boran-2022-02.yaml <<'EOF'
reconciliation:
  earlier: boran-2022-01
  date: '2026-12-12'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 4
    note: >-
      Finding 4 reports the same problem on the same labels and spikes: workload is not in the spikes
      with the deposited set-size labels (decoder at 44.2%, against 0.46 here), and whether the labels
      are misaligned could not be settled. It does not repeat the earlier evidence for a shift of three
      trials; its circular shifts of 1 to 173 trials restore no workload signal.
  - finding: 2
    status: still_present
    now: 2
    note: >-
      Finding 2 reports the same electrode rows: each unit points to the macro contact numbered like its
      microwire, and 614 of 809 units get a location outside hippocampus, amygdala and parahippocampal
      gyrus, the earlier count.
  - finding: 3
    status: still_present
    now: 5
    note: >-
      Finding 5 (with question 10) reports that the files give no region per unit and no microwire
      location, with the same atlas counts of 362, 168 and 146 and 133 units unassigned. The earlier
      remark that five units sit on bundles (PCL, HL, HR) the subject descriptions do not list is not
      repeated; boran-2022-02 mentions only the 2 units on PCL, in neurons-recorded.
  - finding: 4
    status: still_present
    now: 1
    note: >-
      Finding 1 reports participant 12's two sessions each deposited twice (obj-1h9ryn9 and obj-p4v231,
      obj-16z48k1 and obj-cpvbt2), and finding 7 the shared session start time of 2016-12-17 10:38.
  - finding: 5
    status: still_present
    now: 3
    note: >-
      Finding 3 reports the same response timestamps preceding the test array onset, in 45.6% of trials,
      the earlier 1385 of 3038, with nothing saying what they are relative to.
  - finding: 6
    status: still_present
    now: 6
    note: >-
      Finding 6 reports the same 174 to 192 trials per session (3038 of 3072) against the 192 the paper
      and the dandiset give, with no reason for the missing trials.
  - finding: 7
    status: still_present
    now: 9
    note: >-
      Finding 9 reports spikes stored only inside the 4.6 s trial rows. The earlier remark that the
      fixation period is a fixed 0.9 s where the task description has a jittered dot is not repeated
      there.
  - finding: 8
    status: still_present
    now: 11
    note: >-
      Finding 11, a question for the authors, reports the same values; F = 48.47 comes from per-session
      medians, the slope on set size is 69 to 76 ms, and 118.1 ms is the least-squares slope of the
      medians on the step of set size. boran-2022-02 files it as a question where boran-2022-01 filed it
      as a paper inconsistency.
  outcomes:
  - claim: neurons-recorded
    earlier: reproduced
    cause: reading
    choice: >-
      Where a unit's shaft has no MTL label on its deepest contact (133 units), boran-2022-01 placed it by
      the nearest contact of the shaft that has an MTL label, or by the shaft name where none has one,
      and boran-2022-02 left it without a region.
    note: >-
      Both attempts give 809 neurons, 50.6 plus or minus 25.4 per session, and the same atlas counts for
      the deepest contact (362, 168, 146). boran-2022-01's reading (a2) gives 467, 196 and 146, all
      within tolerance, while its own (a1) and boran-2022-02's variant (d) put the 133 units by name and
      give 495 or 493, 168 and 146, entorhinal outside; (a2) differs from (a1) only by moving the 28 PHR
      units of participant 8 by contacts 2 and 3, and was chosen after seeing the counts, as its record
      says.
    supports: partially_reproduced
    confidence: high
  - claim: fig2c-maintenance-neurons
    earlier: reproduced
    cause: reading
    choice: >-
      The same region assignment as in neurons-recorded, which the per-region claims inherit;
      boran-2022-01 placed the 133 units without an MTL label on the deepest contact by the nearest
      labelled contact and boran-2022-02 left them out.
    note: >-
      The selections agree (94 paired-test maintenance neurons in both, each region p = 0.002). With the
      133 units placed by name, boran-2022-02's variant (d) gives 59, 20 and 15 and boran-2022-01's (a1)
      59, 20 and 15, within tolerance; leaving them out gives boran-2022-02's 46, 20 and 15, hippocampus
      outside 55 plus or minus 5.5. boran-2022-01 also took 5000 permutations per neuron, where 1000 gave
      55 to 61 over draws, a smaller effect than the region rule.
    confidence: high
  - claim: fig4c-distance-largest-in-maintenance
    earlier: partially_reproduced
    cause: reading
    choice: >-
      Since spikes are stored only inside trials, boran-2022-01 averaged distance over each whole period
      with edge-corrected rates, and boran-2022-02 judged it on the time points at least 3 kernel SD from
      the trial edges, so fixation is read from 0.6 to 0.9 s.
    note: >-
      Over the whole trial with edge-corrected rates the two agree, fixation largest (5.777 and 5.78)
      and maintenance above encoding (5.375 against 5.013, 5.39 against 5.00 on the edge-free points).
      On the edge-free points boran-2022-02 has maintenance 5.39 above fixation 5.26 with the claim's
      seed only; with other seeds fixation is larger or equal, maintenance is largest in 47% of runs,
      and with trials subsampled fixation is larger (29.01 against 27.94), so only the first condition
      holds robustly.
    supports: partially_reproduced
    confidence: high
  protocol: >-
    boran-2022-01 was made under pilot-12 and boran-2022-02 under pilot-20. docs/pilot-notes.md has
    sections only up to pilot-14. Pilot-12 itself, blind repeat attempts with this reconcile step, is why
    boran-2022-02 wrote a new entry and notebook without seeing the earlier attempt and why its statements
    carry no comparison. Pilot-13 raised the notebook limit to 60 minutes; both notebooks ran within 35
    minutes, so it changed nothing here. Pilot-14 files records by paper; the paper rests on one dandiset,
    so it changed nothing here. The later versions have no notes; from docs/protocol.md, pilot-18 has
    findings rated by severity (boran-2022-01's were rated afterwards under findings_review), pilot-19
    has each finding give its notebook and output cell, and pilot-20 stops recording passed checks as
    findings. None of these touches a criterion or an analysis rule, and no outcome difference comes from
    the protocol.
EOF
python tools/entry.py check entries/boran-2022 2>&1 | tail -20
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/boran-2022-02.yaml'
s=open(p).read()
a=s.index('reconciliation:\n')
r=s[a:]
r=r.replace("(decoder at 44.2%, against 0.46 here)","(a decoder at 44.2%, and 0.46 in boran-2022-01)")
r=r.replace("The selections agree (94 paired-test maintenance neurons in both, each region p = 0.002).","The selections agree (94 paired-test maintenance neurons in both, at 5000 permutations per neuron in boran-2022-01, each region p = 0.002).")
assert '—' not in r and 'rather' not in r
open(p,'w').write(s[:a]+r)
EOF
python tools/entry.py check entries/boran-2022 2>&1 | tail -3; git status --short
```

```
0 error(s)
 M attempts/boran-2022-02.yaml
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
?? earlier-entry/
?? scripts
```

**Agent calls Bash**

```bash
cd  git diff --stat; git diff | grep '^-' | grep -v '^---' | head; ls -la .bashrc .idea scripts | head
```

```
attempts/boran-2022-02.yaml | 119 ++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 119 insertions(+)
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 10:42 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 10:42 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 10:42 scripts
```

**Agent**

I've written the `reconciliation` block at the end of `attempts/boran-2022-02.yaml` (119 added lines, nothing else changed), and `python tools/entry.py check entries/boran-2022` reports 0 errors. No `earlier_findings.ipynb` was needed: boran-2022-02 reports all eight earlier findings itself, so none was checked again on the data and none was added with `found: on_prompt`.

**(1) Blind: yes.** `tools/blind.sh audit` printed four lines. Three are the generic link to docs/pilot-notes.md in the author prompts. The fourth is the author writing its own boran-2022-02 record. In the transcripts, the author knew this was a blind repeat attempt but never mentions boran-2022-01 or its results.

**(2) Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Spikes may be misaligned with the trial table; workload signal at chance | still_present | 4 |
| 2 | Unit location is the label of the macro contact numbered like the microwire | still_present | 2 |
| 3 | No unit region or microwire location in the files | still_present | 5 |
| 4 | Participant 12's sessions deposited twice, same start time | still_present | 1 |
| 5 | Response timestamps fall before test onset | still_present | 3 |
| 6 | 174 to 192 trials per session, gaps not documented | still_present | 6 |
| 7 | Spikes stored only inside trial windows | still_present | 9 |
| 8 | F = 48.47 comes from medians; 118 ms matches the slope on the set-size step | still_present | 11 |

Some parts of earlier findings are not repeated in 02, and the notes say so:
- **Finding 1:** the evidence for a shift of three trials. Finding 4 of 02 found that no circular shift brings the signal back.
- **Finding 3:** the five units on bundles PCL, HL and HR that the subject descriptions do not list.
- **Finding 7:** the fixation period being a fixed 0.9 s where the task description says it is jittered.

**(3) New findings in boran-2022-02:** 8 (ECL and LR shafts labelled in the wrong hemisphere), 10, 12, 13, 14 and 15. Finding 7 is the part of earlier finding 4 about the shared start time.

**(4) Outcomes that changed.** All three are `reading` with high confidence:
- **neurons-recorded** (reproduced, now partially_reproduced): 133 units have no MTL label on their shaft's deepest contact. 01 placed them by the nearest contact with an MTL label, giving 467, 196 and 146. 02 left them without a region, giving 362, 168 and 146. Putting them by shaft name gives 495 or 493, 168 and 146, so the entorhinal count is outside tolerance either way. 01 chose its rule after seeing the counts, as its own record says. Supports partially_reproduced.
- **fig2c-maintenance-neurons** (reproduced, now partially_reproduced): it inherits that region choice. With the 133 units placed by name, both attempts get 59, 20 and 15; leaving them out gives 46 in hippocampus. I gave no supported outcome here.
- **fig4c-distance-largest-in-maintenance** (partially_reproduced, now reproduced): on the same whole-trial analysis the numbers agree, with fixation largest (5.777 and 5.78). 02 judged the claim only on time points away from the trial edges. There, maintenance is largest only with the claim's seed, in 47% of runs, and fixation is larger when trials are subsampled. Supports partially_reproduced.

**(5) What did not fit the protocol**
- docs/pilot-notes.md has sections only up to pilot-14, so nothing there describes pilot-15 to pilot-20. I took the pilot-18 to pilot-20 changes from docs/protocol.md instead: findings rated by severity, each finding pointing to its notebook cell, and passed checks no longer recorded as findings. None of these explains an outcome difference.
- The repository has a single commit, so the "entry as of the earlier record" is the current commit. I used the `earlier-entry/` copy for the earlier code.
- `git status` lists some untracked dotfiles plus `scripts`. The ones I looked at (`.bashrc`, `.idea`, `scripts`) are null-device placeholders from the sandbox, dated 10:42, before this run's work began. I didn't create or touch them.

## End of run

24 turns, 2 minutes, $1.01 at API prices, result: success.
