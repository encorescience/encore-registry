# emmorey-2025 · author-revise-2 · run 52555014964

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/emmorey-2025 paper transcripts/emmorey-2025 questions; cat transcripts/emmorey-2025/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/bvik58016.txt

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
Tue Dec 29 15:54:54 UTC 2026
.:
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
[... 504 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,420p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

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
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md; ls attempts | grep emm; git log --oneline | head; ls ~/data data /mnt 2>/dev/null; cat entries/emmorey-2025/entry.yaml; df -h . | tail -1
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/emmorey-2025-01.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/emmorey-2025-01.yaml'))
print(d.keys())
for k in d:
    if k not in('outcomes','verifications','findings'): print(k, yaml.dump(d[k],allow_unicode=True,width=200)[:3500])
v=d['verifications']
for r in v:
    print({k:x for k,x in r.items() if k!='claims'})
    print(yaml.dump(r['claims'][:4],width=200))
print(yaml.dump(d['findings'],width=200))
E
```

```
Exit code 1
 1326 13524 89095 attempts/emmorey-2025-01.yaml
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications'])
schema_version 3
...

id emmorey-2025-01
...

datasets - archive: openneuro
  doi: 10.18112/openneuro.ds005296.v1.0.1
  id: ds005296
  relation: primary
  version: 1.0.1

paper doi:10.1016/j.neuropsychologia.2025.109171
...

date '2026-12-29'

[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/emmorey-2025.yaml entries/emmorey-2025/README.md; ls executed/emmorey-2025; python3 - <<'E'
import json
n=json.load(open('entries/emmorey-2025/reproduce_emmorey_2025.ipynb'))
c=n['cells'];print(len(c))
for i in [0,1,2,3,4,10,*range(56,67),*range(148,len(c))]:
    if i<len(c): print(f"\n#### {i} {c[i]['cell_type']} {c[i].get('id')} {c[i]['metadata']}\n"+''.join(c[i]['source']))
E
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/btr4gpqn2.txt

Preview (first 2KB):
# Emmorey et al. (2025) from OpenNeuro ds005296

Tests the findings of [Emmorey, Akers, Martinez, Midgley and Holcomb (2025)](https://doi.org/10.1016/j.neuropsychologia.2025.109171)
on [OpenNeuro ds005296](https://openneuro.org/datasets/ds005296/versions/1.0.1), snapshot 1.0.1: EEG,
responses and reading scores of 31 deaf signers and 31 hearing readers who judged sentences with
semantic, verb agreement, double and word order violations.

| Claim | Outcome |
|---|---|
| The deaf and hearing groups did not differ significantly in English vocabulary, passage comprehension or reading fluency. | Reproduced |
| Mean accuracy in the acceptability judgment task was 79 to 92% for control, semantic, double and word order sentences in both groups, and much lower for agreement violations (37% in deaf and 46% in hearing readers). | Reproduced |
| Hearing readers were more sensitive (higher d') than deaf readers to semantic, double and word order violations, and to violations overall. | Reproduced (assumption) |
| Deaf and hearing readers did not differ in sensitivity (d') to verb agreement violations, which both groups detected poorly. | Not reproduced (assumption) |
| In both groups d' was lower for agreement violations than for semantic, double or word order violations. | Reproduced |
| In neither group did d' differ between semantic and double violations, and in deaf readers word order violations did not differ from semantic or double violations. | Not reproduced (assumption) |
| Hearing readers were more sensitive to word order violations than to semantic or double violations. | Reproduced (assumption) |
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
f=$(ls executed/emmorey-2025/*.ipynb|head -1); echo $f; python3 - $f <<'E'
import json,sys
c=json.load(open(sys.argv[1]))['cells']
for i in [9,59,65,*range(149,len(c))]:
    if c[i]['cell_type']=='code':
        print(f"\n#### {i}")
        for o in c[i]['outputs']:
            print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
```

```
executed/emmorey-2025/reproduce_emmorey_2025.ipynb

#### 9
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

[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/emmorey-2025-01.yaml'))
for o in d['outcomes']:
    if o.get('assumed') or o['claim'] in('fig6-double-p600-group-interaction','table5-deaf-erp-reading-none'): print(yaml.dump(o,width=200,allow_unicode=True,sort_keys=False))
print([ (o['claim'],o['outcome']) for o in d['outcomes']])
E
```

```
<persisted-output>
Output too large (35.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/b471029rh.txt

Preview (first 2KB):
claim: fig3-hearing-better-dprime
outcome: reproduced
notebook: reproduce_emmorey_2025.ipynb
output: claim:fig3-hearing-better-dprime
assumed: true
notes: 'Under the adopted reading all four d'' scores are higher in hearing participants with one-tailed p < 0.05 (semantic 0.0057, double 0.0468, word order 0.0034, overall 0.0046). Double violations are
  at the edge: two-tailed p = 0.0935, and with own controls and the log-linear correction one-tailed p = 0.0509, which would make the outcome partially reproduced. The t values run from 1.70 to 2.81, a
  narrower range than the paper''s 1.57 to 3.96, and none reaches the paper''s p < .002. Question for the authors: how was d'' calculated (which control sentences, which correction for rates of 0 or 1)?'
deviations:
- Assumed, since the named readings give different outcomes. False alarms come from each violation's own control (Sentence stimuli has type 1 as the control of types 2 to 4 and type 6 as that of type 5),
  and rates of 0 or 1 are replaced by 1/(2N) and 1 - 1/(2N), a standard choice. No dated record shows that the d' formula was chosen before the results were seen.
- Overall d' pools the hits of the four violation types and the false alarms of all controls.

claim: fig3-agreement-dprime-no-group-difference
outcome: not_reproduced
notebook: reproduce_emmorey_2025.ipynb
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/btr4gpqn2.txt | tail -c +2000 | head -c 24000
```

```
in the deaf readers only. | Reproduced (assumption) |
| Across groups, semantic violations produced a larger negativity than control sentences in the N400 window at the critical word. | Reproduced |
| The N400 effect of semantic violations was larger in deaf than in hearing readers. | Reproduced |
| Deaf readers showed an N400 effect to semantic violations, largest over central-posterior sites. | Partially reproduced (assumption) |
| Hearing readers showed no significant N400 effect to semantic violations, only a trend in its interaction with Anteriority. | Not reproduced (assumption) |
| The N400 response to the correct target words did not differ between deaf and hearing readers. | Reproduced (assumption) |
| In the P600 window semantic violations had no main effect, but hearing readers showed a greater positivity to them over right hemisphere sites, and the groups differed in this. | Reproduced (assumption) |
| Deaf readers showed no effect of semantic violations in the P600 window. | Reproduced (assumption) |
| The final word of sentences with a semantic violation elicited a larger negativity than the final word of control sentences. | Reproduced |
| Verb agreement violations had no effect in the N400 window at the critical word, and no interaction with group or scalp site. | Reproduced |
| The P600 effect of verb agreement violations differed between the groups, being larger in hearing than in deaf readers. | Not reproduced (assumption) |
| Hearing readers showed a P600 to verb agreement violations, a larger positivity than to control sentences. | Reproduced |
| Deaf readers showed no P600 effect to verb agreement violations. | Reproduced |
| The final word of sentences with a verb agreement violation elicited a larger negativity than the final word of control sentences. | Reproduced (assumption) |
| Across groups, double violations produced a larger negativity than control sentences in the N400 window at the critical word. | Reproduced |
| Deaf readers showed 
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cat /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/btr4gpqn2.txt | tail -c +25900
```

```
upby("sub")})
q = tr[tr.final < 0]
print("Sentences whose final word has no code or follows a pause of over 10 s:", list(zip(q["sub"], q.trial + 1)))
print("Sentences without a response code, by recording:", tr[tr.resp == 0].groupby("sub").size().to_dict())

#### 152 code c153 {'tags': ['finding-descriptions']}
# Descriptions of the variables
for k in files:
    if k.endswith("_events.json"):
        print(k, dr.get(files, k).decode().strip())
print({k: v.get("Description") for k, v in json.loads(dr.get(files, "participants.json")).items()})
print(dr.read_tsv(files, dr.path(1, "channels.tsv")).head(3).to_string(index=False))
print(" ".join(dr.get(files, "README").decode().split())[:560])

#### 153 code c154 {'tags': ['finding-selection']}
# Original file names in the .set headers: running number, group letter (the lab's own number is hidden)
def original(s):
    head = dr.get(files, dr.path(s, "eeg.set"), 6000).replace(b"\0", b"").decode("latin1")
    m = re.search(r"curry\\+_?(\d+)_\d+([A-Z])_3SV", head)
    return (int(m[1]), m[2]) if m else (None, None)
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/b471029rh.txt
```

```
claim: fig3-hearing-better-dprime
outcome: reproduced
notebook: reproduce_emmorey_2025.ipynb
output: claim:fig3-hearing-better-dprime
assumed: true
notes: 'Under the adopted reading all four d'' scores are higher in hearing participants with one-tailed p < 0.05 (semantic 0.0057, double 0.0468, word order 0.0034, overall 0.0046). Double violations are
  at the edge: two-tailed p = 0.0935, and with own controls and the log-linear correction one-tailed p = 0.0509, which would make the outcome partially reproduced. The t values run from 1.70 to 2.81, a
  narrower range than the paper''s 1.57 to 3.96, and none reaches the paper''s p < .002. Question for the authors: how was d'' calculated (which control sentences, which correction for rates of 0 or 1)?'
deviations:
- Assumed, since the named readings give different outcomes. False alarms come from each violation's own control (Sentence stimuli has type 1 as the control of types 2 to 4 and type 6 as that of type 5),
  and rates of 0 or 1 are replaced by 1/(2N) and 1 - 1/(2N), a standard choice. No dated record shows that the d' formula was chosen before the results were seen.
- Overall d' pools the hits of the four violation types and the false alarms of all controls.

claim: fig3-agreement-dprime-no-group-difference
outcome: not_reproduced
notebook: reproduce_emmorey_2025.ipynb
output: claim:fig3-agreement-dprime-no-group-difference
assumed: true
notes: 'd'' for agreement violations is 0.79 in deaf and 1.27 in hearing participants, t = 1.70, one-tailed p = 0.0471, where the paper has t = 0.43. The two-tailed p is 0.0943. Of the four readings, three
  give p < 0.05 and one (own control, log-linear) gives p = 0.0574. The t is 1.60 or more in all of them, so none comes near the paper''s value. The paper calls this accuracy near chance. Here d'' is above
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24400 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/24cb0f9a-f074-4e9a-a074-07f599b6ea94/tool-results/b471029rh.txt; grep -n "^findings" -A200 attempts/emmorey-2025-01.yaml | head -190; grep -n "^verifications" -A32 attempts/emmorey-2025-01.yaml
```

```
earest to the paper's 9.3% and 7.8% (100 uV on eye and scalp channels, giving 8.1% and 8.8%; 70 uV on the eye channels, giving 9.6% and 7.5%).
- The deposited EEG was already band-pass filtered at 0.01 to 30 Hz. The 15 Hz low-pass is a zero-phase second-order Butterworth filter, a standard choice. The 0.01 Hz high-pass is therefore part of every
  reading, though the paper states none.
- The prefrontal and frontal sites (Fp1, Fpz, Fp2, F3, Fz, F4) are the claims file's reading, since Figure 2 was not available.
- 'Assumed, since the named readings give different outcomes. Artifacts are sought on the eye and scalp channels, because the paper''s wording, artifact including eye movements and blinks, is wider than
  eye artifacts, and the left mastoid stays the reference, as recorded, because no re-referencing is stated. The rejection rates favour the other reading: 70 uV on the eye channels comes nearer to the paper''s
  rates and keeps its order of the groups, which the adopted set reverses. The wording was preferred. No dated record shows that this choice came before the results were seen.'

claim: fig7-word-order-p600
outcome: reproduced
notebook: reproduce_emmorey_2025.ipynb
output: claim:fig7-word-order-p600
assumed: true
notes: Word order violations are more positive than controls by 1.39 uV, F(1,60) = 16.62, p = 0.0001 (paper 22.84), and no interaction with Group is significant (smallest p = 0.2906). All four readings
  agree. The part about the groups depends on the names of the frontal sites, which are a reading. With F7 and F8 in place of F3 and F4, a variant, the four-way interaction with Group has p = 0.0201, which
  would make the outcome partially reproduced.
deviations:
- The paper gives no artifact method (Methods, Data acquisition and analysis, paragraph 2, only says that trials with artifact, including eye movements and blinks, within 1000 ms were removed). A voltage
  threshold is used, set to the value whose rejection rates are nearest to the paper'
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
c=json.load(open('entries/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells']
for i,x in enumerate(c):
    s=''.join(x['source'])
    if x['cell_type']=='markdown' and i not in (0,) and i<148 and '**Result' in s: print(f"\n#### {i}\n{s}")
for i in (30,31,155): print(f"\n#### {i}\n"+''.join(c[i]['source']))
E
grep -n "findings" -A60 schemas/*attempt* | grep -n "agrees\|verification" ; tail -c 3500 transcripts/emmorey-2025/author-revise-1-report.md
```

```
#### 15
**Result: reproduced.** No score differs between the groups at p < 0.05, one-tailed (PPVT p =
0.105, Passage Comprehension p = 0.074, Reading Fluency p = 0.109) or two-tailed (p = 0.148 or
more). The Passage Comprehension means match Table 1; the deaf means of the other two are 0.3 and
0.5 points below it.

#### 18
**Result: reproduced.** All ten means are within 10% of Table 3 with either reading of the control
row. The largest gap is 2.3 points (hearing, word order violations, 94.3 against 92). Agreement
violations are far the lowest, at 36.6% in deaf and 46.9% in hearing participants.

#### 22
**Result: reproduced.** Under the adopted reading all four d' scores are higher in hearing
participants with one-tailed p < 0.05 (semantic 0.0057, double 0.0468, word order 0.0034, overall
0.0046). Double violations are at the edge: two-tailed p = 0.0935, and with own controls and the
log-linear correction one-tailed p = 0.0509, which would make the outcome partially reproduced.
The t values run from 1.70 to 2.81, a narrower range than the paper's 1.57 to 3.96, and none
reaches the paper's p < .002. The outcome rests on the adopted reading, an assumption.

#### 25
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "artifact\|eye chan\|reading (a)\|(a)\|F7\|(b)" claims/emmorey-2025.yaml | head -60; python3 - <<'E'
import json
c=json.load(open('executed/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells']
import re
for i,x in enumerate(c):
    if x['cell_type']!='code' or i<44: continue
    t=''.join(''.join(o.get('text','')) for o in x['outputs'])
    m=re.search(r'^\[eye\+scalp threshold, left.*?\] (.+)$',t,re.M)
    if not m or 'Variants' not in t: continue
    base=m[1]; L=t.splitlines()
    print(f'\n## {i}',x['metadata'].get('tags'),base)
    for k,l in enumerate(L):
        q=re.match(r'\[(.*?)\] (.*)$',l)
        if q and q[2]!=base: print('  ',l,'|',' '.join(L[k+1:k+3]).strip()[:300])
E
```

```
Tue Dec 29 15:55:27 UTC 2026
16:# and two deaf participants were excluded (artifact rates in three, one deaf participant
29:# - Trials: all trials of a condition without artifact. The only trial rejection the paper
30:#   states is for artifacts, so correct and incorrect judgments are both kept.
35:# - Trials with artifact, including eye movements and blinks, within 1000 ms after word onset
56:#   For the other two rows the readings are (a) FP1, FPz, FP2 and F3, Fz, F4, the midline sites
57:#   and their nearest lateral neighbours, as in the rows that are named; (b) the sites joined by
58:#   black lines in Figure 2, if the author can see it and they differ, which then replaces (a).
67:#   as an active site; no re-referencing is stated. Readings: (a) left mastoid, as recorded;
68:#   (b) the average of the two mastoids.
69:# - Final-word N400 window: (a) 350 to 550 ms (the Methods give one N400 window, and the
70:#   legends of Figures 4 to 7 give it for the final word); (b) 350 to 500 ms (the headings of
72:# - Artifact criterion: no channels, method or threshold are given. Readings: (a) an amplitude
73:#   threshold on the two eye channels; (b) the same on the eye and the 29 scalp channels. The
88:# - Control sentences for the false alarm rate: (a) each violation's own control (type 1 for
89:#   types 2 to 4, type 6 for type 5; all controls for the overall d'); (b) all controls pooled,
91:# - Rates of 0 or 1: (a) replaced by 1/(2N) and 1 - 1/(2N); (b) the log-linear correction (add
197:    the mean. The control row can be read as (a) both control types pooled or (b) type 1 alone.
249:    not name the ANOVA behind them. Readings are (a) a repeated-measures one-way ANOVA with the
250:    participant as a factor, its error term used for Tukey; (b) a one-way ANOVA that treats the
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p entries/emmorey-2025/deafread.py | grep -n "final" ; python3 - <<'E'
import json
c=json.load(open('entries/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells']
for i in (45,46,47): print(i,''.join(c[i]['source']))
E
sed -n 440,520p schemas/attempt*.json; grep -n "cell_numbers\|def check" -A3 tools/entry.py | head -40
```

```
129:        ok_final = bool(fin) and (t[fin[0]] - t[i]) / FS < 10   # not across a pause
131:                         final=t[fin[0]] if ok_final else -1,
181:    for pos in ("crit", "final"):
281:    for pos in ("crit", "final"):
45 # participant averages at Cz, 100 Hz
CONTROL_COLOR, VIOLATION_COLOR, INK = "#257de0", "#f47230", "#444444"
ms = np.arange(110) * 10 - 100
wave = {}
for pos in ("crit", "final"):
    w = np.full((len(recs), len(dr.CONDS), 110), np.nan)
    for i, r in enumerate(recs):
        k = dr.keep(r, pos, THR["eye+scalp"], ALL)
        for c, cond in enumerate(dr.CONDS):
            w[i, c] = r[pos + "_cz"][k & (r["trials"].cond.values == cond)].mean(0)
    wave[pos] = w
fig, axes = plt.subplots(4, 4, figsize=(13, 11), sharex=True, sharey=True)
lo, hi = 0, 0
for i, v in enumerate("SADW"):
    for j, (pos, g) in enumerate([("crit", "deaf"), ("crit", "hearing"), ("final", "deaf"), ("final", "hearing")]):
        ax = axes[i, j]
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28,100p claims/emmorey-2025.yaml; sed -n 105,140p entries/emmorey-2025/deafread.py; grep -n "f\"{\|def variants\|def show\|def decide" -n /dev/null; python3 - <<'E'
import json
c=json.load(open('entries/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells']
for i in range(5,48):
    if c[i]['cell_type']=='code' and 'def variants' in ''.join(c[i]['source']): print(i,''.join(c[i]['source']))
E
python3 -c "
import yaml
d=yaml.safe_load(open('attempts/emmorey-2025-01.yaml'))
for o in d['outcomes']:
    if o['claim'] in ('fig5b-agreement-p600-hearing','fig6a-double-n400-deaf'): print(o)
for r in d['verifications'][0]['results']: print(r['claim'],'|',r['response'])
"; which python uv; cat .github/workflows/*.yml 2>/dev/null | grep -n "entry.py" | head; head -c 1500 executed/emmorey-2025/result.json
```

```
# analysis, unless another place is named.
# - Trials: all trials of a condition without artifact. The only trial rejection the paper
#   states is for artifacts, so correct and incorrect judgments are both kept.
# - Epochs: time-locked to the critical word (the matrix verb in types 1 to 4, a word after
#   the verb in types 5 and 6; see "Critical word" below) or to the sentence-final word, with a
#   100 ms pre-stimulus baseline. The baseline is stated for the critical word; the paper gives no other for the
#   final word, so the same is used.
# - Trials with artifact, including eye movements and blinks, within 1000 ms after word onset
#   are removed.
# - Averages per participant and condition, low-pass filtered at 15 Hz.
# - Measure: mean amplitude, N400 350 to 550 ms and P600 600 to 900 ms at the critical word;
#   N400 at the final word. ("Mean" is stated for the correlations: "taking the mean activity
#   of the violation condition minus the control condition".)
# - THE GROUP ANOVA: Group (deaf, hearing) x Violation (control, violation) x Laterality (left,
#   middle, right) x Anteriority (prefrontal, frontal, central, parietal, occipital), one for
#   each violation type, window and word position; Greenhouse-Geisser correction for effects
#   with more than one numerator degree of freedom. Only effects that involve Violation are
#   examined. Types 2, 3 and 4 are compared with type 1, and type 5 with type 6.
# - THE WITHIN-GROUP ANOVA: the same without Group, in one group.
# - "Significant" is p < 0.05. The paper states no alpha; it calls p = .0492 significant and
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json
P='entries/emmorey-2025/reproduce_emmorey_2025.ipynb'
raw=open(P).read(); n=json.loads(raw); c=n['cells']
def sub(i,a,b):
    s=''.join(c[i]['source'])
    # match ignoring line wrapping
    import re
    pat=r'\s+'.join(re.escape(w) for w in a.split())
    s2,k=re.subn(pat,lambda m:b,s)
    assert k==1,(i,k,a)
    c[i]['source']=s2.splitlines(keepends=True)
import textwrap
def wrap(i):
    s=''.join(c[i]['source']); assert '\n\n' not in s,i
    c[i]['source']=textwrap.fill(' '.join(s.split()),97,break_long_words=False,break_on_hyphens=False).splitlines(keepends=True)
sub(0,"The wording was preferred to the rates.","The wording was preferred to the rates. The claims file lists the eye channels as reading (a) and the wider set as (b), so this is the one open choice where the adopted reading is not the first it lists.")
sub(0,"A variant with F7 and F8 in place of F3 and F4 is run.","A variant with F7 and F8 in place of F3 and F4 is run. It changes five outcomes (Summary).")
sub(60,"Over 15 sites the difference is significant in two of the added variants, with F7 and F8 as the frontal sites (p just under 0.05) and with 20 or more trials per condition (p = 0.0344). The outcome rests on the adopted reading, an assumption.",
"Over 15 sites the difference is significant in five of the twelve variants: a 75 uV threshold (p = 0.0454), a 0.1 Hz high-pass (p = 0.0239), F7 and F8 as the frontal sites (p just under 0.05), 20 or more trials per condition (p = 0.0344), and the threshold on the eye channels and right mastoid with averaged mastoids (p = 0.0351). The outcome rests on the adopted reading, including the names of the frontal sites, an assumption.")
sub(66,"Three added variants also find an effect, F7 and F8 as the frontal sites (Violation x Laterality p = 0.0265) and a minimum of 15 or 20 trials per condition (main effect p = 0.0418 and 0.0205, both negative). The outcome rests on the adopted reading, an assumption.",
"Six of the twelve variants also find an effect. Four give a negative main effect: a 75 uV threshold (p = 0.0106), a minimum of 15 or 20 trials per condition (p = 0.0418 and 0.0205), and the threshold on the eye channels and right mastoid with averaged mastoids (p = 0.0460). Two give Violation x Laterality: a 150 uV threshold (p = 0.0413) and F7 and F8 as the frontal sites (p = 0.0265). The outcome rests on the adopted reading, including the names of the frontal sites, an assumption.")
sub(63,"the hearing group's interaction is not significant (p = 0.1011).","the hearing group's interaction is not significant (p = 0.1011), nor is it with a 0.1 Hz high-pass (p = 0.0662).")
sub(78,"All four readings agree.","All four readings agree. With a 150 uV threshold, a variant, p is 0.0611.")
sub(90,"All four readings agree.","All four readings agree. With a 0.1 Hz high-pass, a variant, the three-way interaction is not significant (p = 0.0761), which would make the outcome partially reproduced.")
sub(102,"The outcome rests on the adopted reading, an assumption.","The outcome rests on the adopted reading, including the names of the frontal sites, an assumption.")
sub(120,"and the claim is then reproduced.","and the claim is then reproduced. With a 0.1 Hz high-pass, a variant, neither effect is significant (p = 0.0664 and 0.0767).")
for i in (60,63,66,78,90,102,120): wrap(i)
s=''.join(c[151]['source'])
a='''print("Sentences whose final word has no code or follows a pause of over 10 s:", list(zip(q["sub"], q.trial + 1)))
'''
b='''print("Sentences without a usable final word (recording, sentence):")
for s, k, code, at in zip(q["sub"], q.trial, q.code, q.crit):
    e = events[s]
    e = e[e["sample"] >= at].iloc[:40]
    stop = np.flatnonzero((e.value.values == 101) | (e["sample"].values > at) & (e.value.values % 10 == 4) & np.isin(e.value.values // 10, list(dr.COND)))
    e = e.iloc[:stop[0]] if len(stop) else e
    fin = e["sample"].values[e.value.values == code + 2]
    print(f"   sub-{s}, {k + 1}:", f"final-word code {(fin[0] - at) / dr.FS:.1f} s after the critical word" if len(fin)
          else f"no final-word code; codes from the critical word on: {e.value.tolist()}")
'''
assert a in s
c[151]['source']=s.replace(a,b).splitlines(keepends=True)
s=''.join(c[155]['source'])
s=s.replace("# Site names, not a named reading, change these two; they are marked as resting on an assumption too.","# For these two only the site names, and no named reading, change the outcome; they are marked as resting on an assumption too.")
a='print(f"\\nWhole notebook'
assert a in s
s=s.replace(a,'''print("\\nClaims whose outcome each variant changes:")
for k in v:
    d = v.index[v[k] != t.iloc[:, 0].reindex(v.index)]
    print(f"{k}: {len(d)}" + "".join(f"\\n    {x} ({t.iloc[:, 0][x]} -> {v[k][x]})" for x in d))
'''+a)
c[155]['source']=s.splitlines(keepends=True)
sub(156,"""A minimum number of trials changes no final-word outcome. Taking F7""","""
A minimum number of trials changes no final-word outcome, but it changes nine critical-word outcomes.
With 15 or more trials per condition these are fig4a-semantic-p600-deaf-none,
fig6-double-p600-group-interaction and table5-deaf-erp-reading-none. With 20 or more they are
fig4a-semantic-n400-deaf, fig4b-semantic-n400-hearing-trend,
semantic-control-n400-no-group-difference, fig4b-semantic-p600-hearing-right,
fig4a-semantic-p600-deaf-none, fig5-agreement-p600-group-interaction,
fig6-double-p600-group-interaction and fig6b-double-p600-hearing-posterior.
A threshold of 75 uV changes four outcomes, one of 150 uV five, a peak-to-peak threshold three and
a 0.1 Hz high-pass seven; the table above names them. Without any rejection many effects are lost.
Taking F7""")
# tidy the join
s=''.join(c[156]['source']).replace("without it. \nA minimum","without it.\nA minimum").replace("without it.\n\nA minimum","without it.\nA minimum")
c[156]['source']=s.splitlines(keepends=True)
tail='\n' if raw.endswith('\n') else ''
ind=1 if raw.startswith('{\n "') else 2
new=json.dumps(n,indent=ind,ensure_ascii=False)+tail
open(P,'w').write(new)
E
python3 $TMPDIR/nb.py; git diff --stat; git diff entries | head -230
python3 - <<'E'
import yaml
s=open('attempts/emmorey-2025-01.yaml').read(); d=yaml.safe_load(s)
for w in (100,105,110): print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==s)
E
(time python tools/entry.py all entries/emmorey-2025) 2>&1 | tail -20
```

```
entries/emmorey-2025/reproduce_emmorey_2025.ipynb | 69 ++++++++++++++++-------
 1 file changed, 48 insertions(+), 21 deletions(-)
diff --git a/entries/emmorey-2025/reproduce_emmorey_2025.ipynb b/entries/emmorey-2025/reproduce_emmorey_2025.ipynb
index e9da0ff8..39954383 100644
--- a/entries/emmorey-2025/reproduce_emmorey_2025.ipynb
+++ b/entries/emmorey-2025/reproduce_emmorey_2025.ipynb
@@ -31,13 +31,13 @@
     "named after the results had been tabulated. So the choices rest on the reasons given here, not on\n",
     "their timing, and every reading is shown:\n",
     "\n",
-    "- Artifacts: a voltage threshold on the eye and scalp channels, because the paper removes \"trials with artifact, including eye movements and blinks\" and averages \"Artifact-free ERPs ... at 29 scalp sites\" (Methods, Data acquisition and analysis, paragraph 2), which is wider than eye artifacts. The other reading uses the eye channels alone. The rejection rates speak for that other reading: it comes nearer to the paper's and has the deaf group higher, as the paper does, while the adopted one reverses the groups (shown below). The wording was preferred to the rates.\n",
+    "- Artifacts: a voltage threshold on the eye and scalp channels, because the paper removes \"trials with artifact, including eye movements and blinks\" and averages \"Artifact-free ERPs ... at 29 scalp sites\" (Methods, Data acquisition and analysis, paragraph 2), which is wider than eye artifacts. The other reading uses the eye channels alone. The rejection rates speak for that other reading: it comes nearer to the paper's and has the deaf group higher, as the paper does, while the adopted one reverses the groups (shown below). The wording was preferred to the rates. The claims file lists the eye channels as reading (a) and the wider set as (b), so this is the one open choice where the adopted reading is not the first it lists.\n",
     "- Reference: the left mastoid, as recorded (\"the left mastoid electrode was used 
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json,subprocess
c=json.load(open('executed/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells']
g=lambda x:''.join(''.join(o.get('text','')) for o in x['outputs'])
print(g(c[151])); t=g(c[155]); print(t[t.index('Claims whose outcome each'):])
for i in (59,65): print(g(c[i])[-900:])
E
git status --short; head -c 700 attempts/emmorey-2025-01.yaml; grep -n "^    verif\|^- date" attempts/emmorey-2025-01.yaml
```

```
Tue Dec 29 15:57:58 UTC 2026
Undefined codes and their counts: {255: 116, 127: 17, 700001: 11, 239: 10, 254: 9, 129: 8, 191: 7, 253: 4, 7: 1, 152: 1, 4: 1, 2: 1, 165: 1, 96: 1} of 136580 events
Code before a 255: [(102, 66), (98, 18), (103, 10), (125, 6), (251, 3), (252, 2)]
Recordings with 700001 (their times in s): {21: [1851.798], 25: [1556.798], 35: [473.298, 1240.198, 1649.698, 1687.398], 41: [1486.098, 2199.798], 44: [1173.498], 54: [716.098], 56: [1342.698]}
Sentences without a usable final word (recording, sentence):
   sub-14, 155: no final-word code; codes from the critical word on: [124, 125, 255, 102, 251, 103]
   sub-27, 43: final-word code 22.1 s after the critical word
   sub-42, 140: final-word code 58.9 s after the critical word
   sub-43, 43: final-word code 55.6 s after the critical word
   sub-50, 74: no final-word code; codes from the critical word on: [124, 125, 98, 98, 255, 102, 251, 103]
Sentences without a response code, by recording: {4: 1, 17: 1, 19: 1, 21: 1, 22: 1, 35: 1, 41: 1, 43: 2, 44: 2, 46: 2, 50: 1, 56: 2, 59: 2}

Claims whose outcome each variant changes:
threshold 75 uV: 4
    semantic-control-n400-no-group-difference (yes -> NO)
    fig4a-semantic-p600-deaf-none (yes -> NO)
    fig5-agreement-p600-group-interaction (NO -> yes)
    table5-deaf-erp-reading-none (yes -> NO)
threshold 150 uV: 5
    fig4a-semantic-p600-deaf-none (yes -> NO)
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,difflib
p='entries/emmorey-2025/reproduce_emmorey_2025.ipynb'; s=open(p).read()
a="Without any rejection many effects are lost."; assert s.count(a)==1
open(p,'w').write(s.replace(a,"Without any rejection twelve change."))
p='entries/emmorey-2025/README.md'; s=open(p).read()
a="taken as the outer frontal sites in place of F3 and F4. The notebook's summary lists them. Nothing\ndated shows that the adopted readings were chosen before the results were seen."
assert a in s
s=s.replace(a,"taken as the outer frontal sites in place of F3 and F4. Requiring 15 or 20 trials per condition\nchanges nine outcomes at the critical word and none at the final word. The notebook's summary lists\nthem. Nothing dated shows that the adopted readings were chosen before the results were seen.")
open(p,'w').write(s)

P='attempts/emmorey-2025-01.yaml'; raw=open(P).read(); d=yaml.safe_load(raw)
O={o['claim']:o for o in d['outcomes']}
def rep(o,a,b):
    assert o['notes'].count(a)==1,(o['claim'],a); o['notes']=o['notes'].replace(a,b)
C='semantic-control-n400-no-group-difference'; DN='fig4a-semantic-p600-deaf-none'; HP='fig6b-double-p600-hearing-posterior'
rep(O[C],"the difference is significant in two of the added variants, with F7 and F8 as the frontal sites (p just under 0.05) and with 20 or more trials per condition (p = 0.0344).",
"the difference is significant in five of the twelve variants: a 75 uV threshold (p = 0.0454), a 0.1 Hz high-pass (p = 0.0239), F7 and F8 as the frontal sites (p just under 0.05), 20 or more trials per condition (p = 0.0344), and the threshold on the eye channels and right mastoid with averaged mastoids (p = 0.0351).")
rep(O[DN],"Three added variants also find an effect, F7 and F8 as the frontal sites (Violation x Laterality p = 0.0265) and a minimum of 15 or 20 trials per condition (main effect p = 0.0418 and 0.0205, both negative).",
"Six of the twelve variants also find an effect. Four give a negative main effect: a 75 uV threshold (p = 0.0106), a minimum of 15 or 20 trials per condition (p = 0.0418 and 0.0205), and the threshold on the eye channels and right mastoid with averaged mastoids (p = 0.0460). Two give Violation x Laterality: a 150 uV threshold (p = 0.0413) and F7 and F8 as the frontal sites (p = 0.0265).")
rep(O['fig4b-semantic-p600-hearing-right'],"is not significant (p = 0.1011).","is not significant (p = 0.1011), nor is it with a 0.1 Hz high-pass (p = 0.0662).")
O['fig5b-agreement-p600-hearing']['notes']+=" With a 150 uV threshold, a variant, p is 0.0611."
O['fig6a-double-n400-deaf']['notes']+=" With a 0.1 Hz high-pass, a variant, the three-way interaction is not significant (p = 0.0761), which would make the outcome partially reproduced."
rep(O['fig7b-word-order-p600-hearing'],"and the claim is then reproduced.","and the claim is then reproduced. With a 0.1 Hz high-pass, a variant, neither effect is significant (p = 0.0664 and 0.0767).")
SITE="The names of the frontal sites are assumed too, and they change the outcome. F3 and F4 are taken as the outer frontal sites, the only reading the claims file names without Figure 2. Yum et al. (2014), which the paper cites for its 15-channel grid, gives the five rows but not the sites. With F7 and F8, run as a variant, the outcome would be "
for k,r in ((C,'not reproduced'),(DN,'not reproduced'),(HP,'partially reproduced')):
    dv=O[k]['deviations']
    if k==C: dv.insert(2,next(x for x in O[DN]['deviations'] if x.startswith('The prefrontal and frontal sites')))
    dv.append("Assumed. "+SITE+r+".")
    q="and were the data re-referenced?"; rep(O[k],q,q+" Which sites form the prefrontal and frontal rows of Figure 2?")
n=0; ART=[]
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if 'The wording was preferred.' in x:
            o['deviations'][i]=x.replace('The wording was preferred.','The wording was preferred. The claims file lists the eye channels as reading (a) and the wider set as (b); this is the one open choice where the adopted reading is not the first listed.'); n+=1; ART.append(o['claim'])
print(n)
r1=d['verifications'][0]
a="found no misreading of the paper in the claims file."; assert a in r1['reviewed']
r1['reviewed']=r1['reviewed'].replace(a,"found no misreading of the paper that changes a test.")+" The cell numbers in the reasons below are those of the round-1 notebook and no longer match the current one (its cell 25 is now cell 30)."

base="Agrees with the stated outcome. It follows from the claims-file criterion applied to the printed numbers."
why={}
for k in ('fig3-hearing-better-dprime','fig3-agreement-dprime-no-group-difference','table4-reading-dprime-word-order-deaf-only'):
    why[k]="The assumption on the d' formula is stated and reasonable."
why['table4-reading-dprime-word-order-deaf-only']+=" It is reproduced under only one of four readings, and the record says so."
for k in ('dprime-semantic-double-no-difference','dprime-hearing-word-order-highest'):
    why[k]="The assumptions on the d' formula and the Tukey error are stated and reasonable. Repeated-measures error suits the design. The record says it was chosen after the results were tabulated."
for k in ART:
    why[k]="The assumption on the artifact set and reference is defensible, but the weakest. The only quantitative evidence, the rejection rates, favours the eye channels, and the record says so. The claims file lists eye-only as reading (a). For every other open choice the notebook adopts (a), but here it adopts (b), and the record does not mention this."
for k in ('fig4a-semantic-n400-deaf','fig7-word-order-p600'):
    why[k]="The assumption on the frontal site names is reasonable. F3/F4 is the only reading the claims file names."
why[C]+=' F7/F8 also changes this outcome, but the assumption text names only the artifact set and reference and the choice of 15 sites, and the entry has no deviation about site names at all. "Over 15 sites the difference is significant in two of the added variants" is not supported by the numbers. The output shows three: F7/F8, 20 or more trials, and eye+A2 with averaged mastoids (p = .0351). Two of the earlier variants are significant too: 75 uV (p = .0454) and 0.1 Hz high-pass (p = .0239). The error changes no outcome but understates how fragile the outcome is.'
why[DN]+=' F7/F8 also changes this outcome, but the assumption text names only the artifact set and reference. "Three added variants also find an effect" is not supported by the numbers. The output shows four, the missing one being eye+A2 (p = .0460). The earlier 75 uV (p = .0106) and 150 uV (p = .0413) variants find an effect too. The error changes no outcome but understates how fragile the outcome is.'
why[HP]+=' F7/F8 also changes this outcome, but the assumption text names only the artifact set and reference.'
T15=[DN,'fig6-double-p600-group-interaction','table5-deaf-erp-reading-none']
T20=['fig4a-semantic-n400-deaf','fig4b-semantic-n400-hearing-trend',C,'fig4b-semantic-p600-hearing-right',DN,'fig5-agreement-p600-group-interaction','fig6-double-p600-group-interaction',HP]
order="Outcome kept. The notebook header and the deviation now say that the adopted artifact reading is the claims file's (b), the one open choice where the first reading was not taken. The order carries no weight in docs/protocol.md, Author, step 1.6, which asks for the choice best supported by the paper."
resp={k:order for k in ART}
resp[C]+=" The conclusion and notes now give all five variants with their p-values. The assumption text now covers the site names, with a deviation of its own."
resp[DN]+=" The conclusion and notes now give all six variants with their p-values. The assumption text now covers the site names."
resp[HP]+=" The assumption text now covers the site names."
resp['fig4b-semantic-p600-hearing-right']+=" The conclusion and notes now also give the 0.1 Hz high-pass variant, which changes the outcome."
resp['fig7b-word-order-p600-hearing']+=" The conclusion and notes now also give the 0.1 Hz high-pass variant, which changes the outcome."
resp['fig5b-agreement-p600-hearing']="Outcome kept. The conclusion and notes now give the 150 uV variant, which changes the outcome and had not been mentioned."
resp['fig6a-double-n400-deaf']="Outcome kept. The conclusion and notes now give the 0.1 Hz high-pass variant, which changes the outcome and had not been mentioned."
res=[]
for o in d['outcomes']:
    k=o['claim']; w=base+(' '+why[k] if k in why else ''); r=resp.get(k,'No change.')
    v=[x for x,l in (('15',T15),('20',T20)) if k in l]
    if v:
        w+=" With "+" or more and with ".join(v)+" or more trials per condition the outcome changes, which the individual conclusion reports and the Summary does not."
        r=("Outcome kept." if r=='No change.' else r)+" The Summary now lists this claim among the nine that a minimum number of trials changes."
    res.append(dict(claim=k,agrees=True,outcome=o['outcome'],reason=w,response=r))
d['verifications'].append(dict(date='2026-12-29',kind='agent',by=r1['by'],reviewed=
"Round 2. The full executed notebook with its conclusions and summary, the helper modules, the README, the claims file, this record and the paper. The verifier did not re-run the notebook or download data. Its report is transcripts/emmorey-2025/verifier-2-report.md. It agreed with all 43 outcomes, found no misreading of the paper in the claims file that changes a test, and gave every round-1 point as resolved, the artifact reading as reporting only. What it says remains open, the artifact method, the d' formula, the final-word window and the site names of Figure 2, needs the authors or the figure. No finding is rated critical and it would raise none; it would keep finding 14 at minor. Points that bear on no single claim, with the reply to each. The Summary said that a minimum number of trials changes no final-word outcome and not that it changes nine critical-word ones: it now lists them, and the notebook prints the outcomes each variant changes. Finding 5 says that sub-14 and sub-50 each lack a final-word code, which the cited cell did not show: the cell now prints the reason for each of the five sentences. Those two have no such code, and in sub-27, sub-42 and sub-43 the final word comes 22 to 59 s after the critical word, so the finding stands. The round-1 entry had shortened the verifier's sentence on misreadings, and its cell numbers no longer match: both are corrected there.",
results=res))
class D(yaml.SafeDumper): pass
new=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
assert yaml.safe_load(new)==d
open(P,'w').write(new)
E
python3 $TMPDIR/rec.py && git diff --stat && git diff attempts | grep '^[-+]' | head -150; grep -nP "—|\brather\b" attempts/emmorey-2025-01.yaml entries/emmorey-2025/README.md entries/emmorey-2025/*.ipynb
python tools/entry.py all entries/emmorey-2025 2>&1 | tail -4; ls tools tests | head -60
```

```
10
 attempts/emmorey-2025-01.yaml                     | 1132 ++++++++++++++-------
 entries/emmorey-2025/README.md                    |    5 +-
 entries/emmorey-2025/reproduce_emmorey_2025.ipynb |   69 +-
 3 files changed, 823 insertions(+), 383 deletions(-)
--- a/attempts/emmorey-2025-01.yaml
+++ b/attempts/emmorey-2025-01.yaml
-  notes: All ten means are within 10% of Table 3 with either reading of the control row. The largest
-    gap is 2.3 points (hearing, word order violations, 94.3 against 92). Agreement violations are far
-    the lowest, at 36.6% in deaf and 46.9% in hearing participants.
+  notes: All ten means are within 10% of Table 3 with either reading of the control row. The largest gap
+    is 2.3 points (hearing, word order violations, 94.3 against 92). Agreement violations are far the
+    lowest, at 36.6% in deaf and 46.9% in hearing participants.
-    p < 0.05 (semantic 0.0057, double 0.0468, word order 0.0034, overall 0.0046). Double violations
-    are at the edge: two-tailed p = 0.0935, and with own controls and the log-linear correction one-tailed
+    p < 0.05 (semantic 0.0057, double 0.0468, word order 0.0034, overall 0.0046). Double violations are
+    at the edge: two-tailed p = 0.0935, and with own controls and the log-linear correction one-tailed
-    for the authors: how was d'' calculated (which control sentences, which correction for rates of
-    0 or 1)?'
+    for the authors: how was d'' calculated (which control sentences, which correction for rates of 0
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,subprocess
old=subprocess.run(['git','show','HEAD:attempts/emmorey-2025-01.yaml'],capture_output=True,text=True).stdout
d=yaml.safe_load(old)
best=min(range(90,110),key=lambda w:sum(a!=b for a,b in zip(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w).split('\n'),old.split('\n'))))
print(best, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=best)==old)
P='attempts/emmorey-2025-01.yaml'; n=yaml.safe_load(open(P))
open(P,'w').write(yaml.safe_dump(n,sort_keys=False,allow_unicode=True,width=best))
o1={o['claim']:(o['outcome'],o.get('assumed')) for o in d['outcomes']}; o2={o['claim']:(o['outcome'],o.get('assumed')) for o in n['outcomes']}
print('outcomes same',o1==o2,'findings same',d['findings']==n['findings'],len(n['verifications'][1]['results']))
E
git diff --stat; sed -n '/^- date/,$p' attempts/emmorey-2025-01.yaml | tail -n +330 | head -90
python tools/entry.py check entries/emmorey-2025 & python tools/protocol.sh 2>/dev/null; wait
python3 - <<'E'
import json
a=json.load(open('executed/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells'];b=json.load(open('entries/emmorey-2025/reproduce_emmorey_2025.ipynb'))['cells']
print('executed matches source',all(''.join(x['source'])==''.join(y['source']) for x,y in zip(a,b)), any(o['output_type']=='error' for x in a if x['cell_type']=='code' for o in x['outputs']))
E
git status --short; date -u
```

```
98 True
outcomes same True findings same True 43
 attempts/emmorey-2025-01.yaml                     | 490 ++++++++++++++++++++--
 entries/emmorey-2025/README.md                    |   5 +-
 entries/emmorey-2025/reproduce_emmorey_2025.ipynb |  69 ++-
 3 files changed, 510 insertions(+), 54 deletions(-)
    agrees: true
    outcome: partially_reproduced
    reason: Fragile. Agreement r = .406, p = .023; double r = .342, p = .060. The other three readings
      reproduce both (cell 96). (Problem 1) Eye+scalp at 100 uV rejects 8.1% of deaf and 8.8% of hearing
      trials, the reverse of the paper's group order, and eye-only at 70 uV gives 9.6% and 7.5%, much
      closer to the paper. The text reason for eye+scalp is defensible, but the notebook does not mention
      the mismatch. Nine outcomes change under eye-only with the left mastoid and "should be reported
      as depending on the reading".
    response: Outcome kept, marked as resting on an assumption as before. The notebook now states the
      mismatch beside the rejection rates, tabulates the outcome under each reading and lists the nine
      claims in the summary. The adopted set stays because the paper's wording is wider than eye artifacts
      and the verifier found that reason defensible. The deviation says that the rates favour the other
      reading.
  - claim: table5-final-word-reading-none
[... 93 more lines not kept]
```

**Agent**

No outcome changed in round 2. The verifier agreed with all 43: 30 reproduced, 3 partially reproduced, 8 not reproduced and 2 blocked. I proposed no changes, so no third round is needed. The entry re-ran from a clean environment with 0 errors, and the conclusions match the new outputs. Nothing is committed.

**Corrected**
- **`semantic-control-n400-no-group-difference`:** the text said two variants find a group difference. Five of the twelve do, and all five are now listed with their p-values.
- **`fig4a-semantic-p600-deaf-none`:** the text said three variants find an effect. Six of the twelve do, and all are now listed.
- **Frontal site names:** the assumptions for those two claims and for `fig6b-double-p600-hearing-posterior` now say that using F7/F8 in place of F3/F4 would change the outcome.
- **Artifact choice:** the notebook and the ten affected claims now say this is the one open choice where I did not adopt the first reading in the claims file. The protocol asks for the best-supported reading and gives the order no weight.
- **Round 1 record:** I restored the verifier's full wording on misreadings, and noted that its cell numbers refer to the older notebook.

**Added**
- **Trial minimum:** the Summary now lists the nine critical-word outcomes that change when at least 15 or 20 trials per condition are required.
- **Variants:** the notebook now prints which outcomes each variant changes. That showed four more claims where a variant changes the outcome but the text did not say so, and their conclusions now do.
- **Finding 5:** its cell now shows why each of the five final words is unusable. sub-14 and sub-50 have no final-word code; in sub-27, sub-42 and sub-43 the word comes 22 to 59 s late. The finding stands.
- **Round 2 record:** all 43 claims are recorded with the verifier's reason and my reply.

**Not done**
- **Open method questions:** the artifact method, the d' formula and the final-word window need the paper's authors, and the frontal site names need Figure 2. The outcomes that depend on them stay marked as assumptions.
- **Reader questions:** I added none, because the verifier found no misreading that changes a test.
- **Critical findings:** none are rated critical, so there was nothing to record there.

## End of run

21 turns, 6 minutes, $1.64 at API prices, result: success.
