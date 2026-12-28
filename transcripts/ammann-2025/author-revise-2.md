# ammann-2025 · author-revise-2 · run 52084404625

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/ammann-2025 transcripts/ammann-2025 paper attempts* questions 2>/dev/null; cat transcripts/ammann-2025/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8ce6ce6-5f6d-42fe-af8b-202bc6690916/tool-results/buannv4ma.txt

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
Output too large (77.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8ce6ce6-5f6d-42fe-af8b-202bc6690916/tool-results/bwfwb65mg.txt

Preview (first 2KB):
Sun Dec 27 09:09:26 UTC 2026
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
[... 43 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/ammann-2025/verifier-2-report.md"
}
```

```
1	## 1. Outcomes
2	
3	The claims file has 30 claims and the attempt record has 30 outcomes: 12 reproduced, 3 partially reproduced and 15 blocked. **I agree with all 30.** The README and Summary tables match the record.
4	
5	I recomputed the subject-level t-tests and correlations from the rounded per-subject table (cell 17). They agree with the notebook, within the effect of rounding. I could not recompute the ANOVAs, the hemisphere tests or the trial-level variants from that table.
6	
7	| Claim | Outcome | Basis |
8	|---|---|---|
9	| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 22: BF+0 0.352 and 0.580 |
10	| `fig2ab-isi-similar` | reproduced | Cell 26: BFincl 0.24/0.162 (patients), 0.353/0.192 (controls) |
11	| `fig2-hemispheres-similar` | reproduced | Cell 29: 0.478/0.417, 0.81/0.667, paired 0.551 |
12	| `fig2c-sici-reduced-in-pd` | reproduced | Cell 32: BF+0 3.57, a thin margin over 3 |
13	| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 35: 0.488 and 0.727 |
14	| `fig3a-sst12-lower-in-pd` | reproduced | Cell 38: BF-0 7.98e4 |
15	| `fig3b-deficit-not-item-specific` | reproduced | Cell 42: 4.09e9, 8.27e3, 0.00686 |
16	| `anosmia-proportions` | partially reproduced | Cell 45: 51.1% matches; 5.7% is outside 9.3 ± 0.93 |
17	| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 48: 0.552 and 0.351 |
18	| `fig4a-sici-sst12-all` | reproduced | Cell 51: 1.46e4 and 5.55e3 |
19	| `fig4b-sici-sst12-patients` | reproduced | Cell 55: 38.4 and 39.1 |
20	| `fig4c-sici-sst12-controls` | reproduced | Cell 58: 34.6 and 10.6 |
[... 64 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "attempts/ammann-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: ammann-2025-01
3	datasets:
4	- archive: zenodo
5	  id: '15053174'
6	  version: '15053174'
7	  doi: 10.5281/zenodo.15053174
8	  relation: primary
9	paper: doi:10.1002/mds.30171
10	date: 2026-12-27
11	entry: ammann-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 645 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/ammann-2025 entries/ammann-2025/* transcripts/ammann-2025 paper executed | grep -v -- '-20[0-9][0-9].*ipynb' | head -80; ls questions | grep ammann; wc claims/ammann-2025.yaml; git log --oneline | head; which python; nproc; free -g
```

```
-rw-r--r-- 1 runner runner   3166 Dec 27 08:55 entries/ammann-2025/README.md
-rw-r--r-- 1 runner runner   1043 Dec 27 08:55 entries/ammann-2025/entry.yaml
-rw-r--r-- 1 runner runner     63 Dec 27 08:55 entries/ammann-2025/requirements.in
-rw-r--r-- 1 runner runner 130432 Dec 27 08:55 entries/ammann-2025/requirements.lock.txt
-rw-r--r-- 1 runner runner  19228 Dec 27 08:55 entries/ammann-2025/sici.py

entries/ammann-2025:
total 248
drwxr-xr-x   2 runner runner   4096 Dec 27 08:55 .
drwxr-xr-x 619 runner runner  20480 Dec 27 08:55 ..
-rw-r--r--   1 runner runner   3166 Dec 27 08:55 README.md
-rw-r--r--   1 runner runner   1043 Dec 27 08:55 entry.yaml
-rw-r--r--   1 runner runner  57819 Dec 27 08:55 reproduce_ammann_2025.ipynb
-rw-r--r--   1 runner runner     63 Dec 27 08:55 requirements.in
-rw-r--r--   1 runner runner 130432 Dec 27 08:55 requirements.lock.txt
-rw-r--r--   1 runner runner  19228 Dec 27 08:55 sici.py

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 27 09:09 .
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ammann-2025/README.md questions/ammann-2025.yaml; find executed/ammann-2025; python - <<'E'
import json,glob
nb=json.load(open(glob.glob('executed/ammann-2025/*.ipynb')[0]))
src=json.load(open('entries/ammann-2025/reproduce_ammann_2025.ipynb'))
print(len(nb['cells']),len(src['cells']))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags','')} {'SAME' if s==''.join(src['cells'][i]['source']) else 'DIFF'}\n{s}")
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain',''); print('--out--\n'+''.join(t)[:6000])
E
```

```
<persisted-output>
Output too large (1.9MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8ce6ce6-5f6d-42fe-af8b-202bc6690916/tool-results/b473biwf3.txt

Preview (first 2KB):
# Ammann et al. (2025) from Zenodo 15053174

Tests the findings of [Ammann et al. (2025)](https://doi.org/10.1002/mds.30171) on
[ZENODO:15053174](https://zenodo.org/records/15053174), which holds paired-pulse TMS recordings from
both hemispheres of 45 patients with Parkinson's disease and 35 controls, with their SST-12, total
MDS-UPDRS-III and resting motor thresholds.

| Claim | Outcome |
|---|---|
| Patients and controls matched for age and gender | Blocked: data missing |
| RMT and test MEP similar between groups | Reproduced |
| SICI similar at 2 and 3 ms | Reproduced |
| SICI similar between hemispheres | Reproduced |
| Less SICI in patients | Reproduced |
| SICI does not correlate with MDS-UPDRS-III | Reproduced |
| SICI and lateralized MDS-UPDRS-III | Blocked: data missing |
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ammann-2025/sici.py; grep -n "sicf\|icf" -i claims/ammann-2025.yaml | cut -c1-260; grep -n -i "sicf\|ICF" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat questions/ammann-2025.yaml; sed -n 32,80p entries/ammann-2025/README.md; find executed/ammann-2025; sed -n 1017,1056p claims/ammann-2025.yaml; python - <<'E' > $TMPDIR/nb.txt
import json,glob
nb=json.load(open(glob.glob('executed/ammann-2025/*.ipynb')[0]))
src=json.load(open('entries/ammann-2025/reproduce_ammann_2025.ipynb'))
print(len(nb['cells']),len(src['cells']))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags','')} {'SAME' if s==''.join(src['cells'][i]['source']) else 'DIFF'}\n{s}")
    for o in c.get('outputs',[]):
        if o.get('data',{}).get('image/png'): print('--IMG--'); continue
        t=o.get('text') or o.get('data',{}).get('text/plain',''); print('--out--\n'+''.join(t)[:5000])
E
wc $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (1.8MB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8ce6ce6-5f6d-42fe-af8b-202bc6690916/tool-results/br7rep829.txt

Preview (first 2KB):
# Questions from attempt ammann-2025-01 (author revision after verifier round 1, 2026-12-27) about
# the claims file claims/ammann-2025.yaml. Asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criterion as written.
dataset: zenodo:15053174
paper: doi:10.1002/mds.30171
questions:
- claim: supp-pd-not-moderator-facilitation
  asked: 2026-12-27
  question: The criterion runs the four regressions "as in fig5a and fig5b", so with age as a
    predictor. The paragraphs of Data S1 on ICF and SICF do not say that age was in these models.
    Should the criterion allow a reading without age, beside the one with it?
  passage: Data S1, Supplementary Results, Analysis of ICF and SICF, paragraph 2, "moderation
    analysis did not provide evidence that the disease affected the ability of ICF to predict SST-12
    scores (ICF×group, BFincl=0.91) or viceversa (SST-12×group, BFincl=0.39)", and the same for SICF
    in paragraph 3. Neither names age. Statistical analyses 2 describes the moderation
    models for SICI and SST-12 only, "adding group as a moderator ... age as a confounder, and
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 32,80p entries/ammann-2025/README.md; sed -n 1017,1056p claims/ammann-2025.yaml;find executed/ammann-2025 -maxdepth 2 | head -30; wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
tail -c +45001 $TMPDIR/nb.txt | head -c 48000
```

**Agent calls Bash**

```bash
tail -c +93001 $TMPDIR/nb.txt | head -c 48000
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f8ce6ce6-5f6d-42fe-af8b-202bc6690916/tool-results/bkqsjc3fl.txt

Preview (first 2KB):
| Disease does not moderate SST-12 to SICI | Blocked: data missing |
| The indirect effect favours model 1 | Blocked: data missing |
| Direct effect equal in the two models | Blocked: data missing |
| ICF and SICF not increased in patients | Reproduced |
| ICF correlates with SST-12 in patients | Partially reproduced |
| SICF and SST-12 | Partially reproduced |
| Disease does not moderate ICF or SICF and SST-12 | Blocked: data missing |
| Only SICI predicts SST-12 | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made: the MD5 of the file, the counts of subjects, hemispheres and trials, duplicate traces, the
sampling rate and units, the timing of the stimuli against the state codes, the item sums of the SST-12, and
the match of the hands between a subject's two recordings. The recording with the least clear target hand was
also run with the other hand and left out: only the ICF correlation depends on it. The attempt record, with the reasons, the
differences from the paper's method and the problems found in the files, is
[... 11 more lines not kept]
```

```
F It11  SNIFF It12
group                                                                                                                                       
HC            77         74         54         94         80         51         80         91         69          80          89          94
PD            67         61         33         70         39         30         39         67         48          48          67          73


=====[43] markdown  SAME
**Result: reproduced.** BFincl is 4.1e9 for items, 8.3e3 for group and 0.0069 for their interaction. The F values equal the printed ones, and the five seeds change the Bayes factors by about 1%.

=====[44] markdown  SAME
## `anosmia-proportions`

> Anosmia (SST-12 of 6 or less) was present in 51.1% of patients and 9.3% of controls.

=====[45] code ['claim:anosmia-proportions'] SAME
for c in (5, 6, 7):
    print(f"SST-12 <= {c}: patients {(PD.SST <= c).sum()} of {len(PD)} ({100 * (PD.SST <= c).mean():.1f}%), controls {(HC.SST <= c).sum()} of {len(HC)} ({100 * (HC.SST <= c).mean():.1f}%)")
printed(patients="51.1%", controls="9.3%")
print("controls' scores:", HC.SST.value_counts().sort_index().to_dict())
--out--
[... 449 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent**

The report agrees with all 30 outcomes, so this round is text corrections, flags and any missing outputs. I'm reading the rest of the executed notebook before editing.

**Agent calls Bash**

```bash
head -c 24000 $TMPDIR/nb.txt; date -u
```

```
75 75

=====[0] markdown  SAME
# Reproducing Ammann et al. (2025) from Zenodo 15053174

**Paper.** Ammann C, Pagge C, et al. (2025). Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
Parkinson's Disease. *Movement Disorders*. [doi:10.1002/mds.30171](https://doi.org/10.1002/mds.30171). The claims
were written from the open access full text (PMC12160977) with Data S1 and Tables S1 and S2.

**Dataset.** [ZENODO:15053174](https://zenodo.org/records/15053174), DOI 10.5281/zenodo.15053174. This is the record
the paper cites in its data statement, and the only version of the deposit. It holds one file, `RAW data.zip`
(281,638,707 bytes, MD5 `0db6108aaee970a9cdabf2cba0886bee`), read into memory and checked against that MD5 below.

**What it holds.** 160 EMG recordings (45 patients and 35 controls, both hemispheres) and a spreadsheet with SST-12
totals and items, total MDS-UPDRS-III and resting motor thresholds. It has no age, gender, levodopa status or
lateralized MDS-UPDRS-III. No outside data are used.

| Claim | Status |
|---|---|
| `tables2-rmt-test-amplitude-similar` | tested |
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/nb.txt | head -c 21500; sed -n 1017,1046p claims/ammann-2025.yaml; ls -a executed/ammann-2025; sed -n '/seed_sensitive/,+3p' schemas/*.json | head -20; grep -n "assumed\|findings\b" -r tools/entry.py | head -20; grep -n '"verifications"' -A60 schemas/attempt*.json | head -120
```

```
D  -89.2   49.2   47.8     22.3     56.1     65.0  0.871    9   18.0  52.5      left
PD21       PD  -58.4    2.9   26.6     50.4     19.6      9.8  1.331   11   13.0  40.5     right
PD22       PD  -81.9   15.7   33.3     67.0     30.0      2.8  1.546    9   15.0  49.0      left
PD23       PD  -80.8   30.2    1.9     18.2     -1.1    -11.4  1.922    9   19.0  43.5     right
PD25       PD  -63.6  139.1  135.6    142.6    142.6    121.6  1.744    8    9.0  56.0     right
PD26       PD   -8.8  133.3  143.9    159.9    154.4    117.4  1.412    3   17.0  42.0     right
PD28       PD  -25.1   73.4  122.1    126.1    146.2     94.0  1.681    6   20.0  46.0     right
PD29       PD  -23.9   61.0   52.3     38.1     52.2     66.6  1.458    6   21.0  42.5      left
PD30       PD  -47.8    0.5  140.9    117.2    162.8 

=====[18] markdown  SAME
### The recording with the least clear target hand

In PD41's more-affected recording the chosen FDI responds only 1.8 times as much as the other. The next cell repeats
every result that uses this recording with the other FDI, and without the subject.

=====[19] code ['check-pd41'] SAME
for r in recs:
    if r["subject"] == "PD41":
        print(r["file"], "target", r["muscle"], f"FDI, median test MEP {r['med_target']:.2f} mV; other FDI {r['med_other']:.2f} mV")
[... 433 more lines not kept]
```

**Agent**

Everything needed is there. Next I check what the record schema and checker allow for `assumed` and the round's `findings`, and how other attempts recorded round 2.

**Agent calls Bash**

```bash
sed -n 300,440p tools/entry.py; sed -n 460,540p schemas/attempt*.json; grep -l "Round 2" attempts/*.yaml | wc -l; grep -h -A3 "Round 2" attempts/a*.yaml | head -30; grep -n "docx\|Statistical analyses 2\|adding group as a moderator" -i paper/*.txt | cut -c1-1500 | tail -4
python - <<'E'
import yaml,glob
n=0
for f in glob.glob('attempts/*.yaml'):
    if 'Round 2' not in open(f).read(): continue
    a=yaml.safe_load(open(f)); F=a.get('findings') or []
    for v in a.get('verifications') or []:
        for x in v.get('findings') or []:
            s=F[x['finding']-1].get('severity')
            if s!='critical' : n+=1; print(f,x['finding'],s)
print(n)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/ammann-2025/reproduce_ammann_2025.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub(4,'print(n.agg(["median", "min", "max"]).to_string())\n','''print(n.agg(["median", "min", "max"]).to_string())
one = tr[tr.state.isin((1, 8))].groupby(["subject", "hemi", "state"]).size().unstack()
print("test stimulus, each state alone (median, min, max):", {f"state {s}": one[s].agg(["median", "min", "max"]).astype(int).tolist() for s in (1, 8)},
      "; states 1 and 8 together: more than 14 trials in", int((n.TS > 14).sum()), "of", len(n), "recordings")
''')
sub(6,'''States 1 and 8 are both the test
stimulus alone and are pooled: only together do they give the "12-14 trials for the test stimulus" of Data S1.''','''States 1 and 8 are both the test
stimulus alone and are pooled. Together they give a median of 14 trials, the top of the "12-14 trials for the test
stimulus" of Data S1, and up to 18, so some recordings exceed that range. One state alone gives about half as many.''')
C[7]['source']=(''.join(C[7]['source'])+'''
print("\\nwhat the artifacts say (rows: state 1 to 8; artifact over baseline at each time before the test stimulus, median of 160 recordings)")
print(pd.DataFrame(np.median(B, 0), index=range(1, 9), columns=["0 ms", "-2 ms", "-3 ms", "-10 ms"]).round(1).assign(
    last_artifact_ms=np.median(L, 0), read_as=[sici.CONDITIONS[s] for s in range(1, 9)]).to_string())
print("states 5, 6, 7: the artifact ends later in that order in", int(((d[:, 0] < d[:, 1]) & (d[:, 1] < d[:, 2])).sum()), "of 160")''').splitlines(keepends=True)
C[8]['source']=(''.join(C[8]['source'])+'''
print("fields of a recording:", w._fieldnames, "; of each frame:", w.frameinfo[0]._fieldnames, "; of each channel:", w.chaninfo[0]._fieldnames)''').splitlines(keepends=True)
C[12]['source']=(''.join(C[12]['source'])+'''
codes = {s: str(c) for s, c in zip(table.subject, table["PD CODE"]) if s in PD.index}
exact = [s for s, c in codes.items() if c in files[s]]
number_first = [s for s, c in codes.items() if c[0].isdigit()]
print("patients whose code names a file exactly:", len(exact), "of", len(codes), "; code starts with a number that the files lack:", len(number_first))
print("the other patients whose code names no file:", {codes[s]: sorted(files[s]) for s in codes if s not in exact and s not in number_first})''').splitlines(keepends=True)
sub(13,'files, they would make most patients left-handed,','files, they would make 21 of the 39 patients whose two thresholds differ left-handed,')
new=dict(cell_type='code',execution_count=None,metadata={'tags':['check-sicf-criterion']},outputs=[],source='''# the claim's full criterion for every choice of intervals and test trials, under the three readings of the outlier
def sicf_criterion(d):
    t = readings("SICF", d).astype(float); met = []
    for k in "abc":
        a, p, h = (t.loc[f"({k}) {g}"] for g in ("all", "PD", "HC"))
        absent = max(a.BF_r, a.BF_tau, h.BF_r, h.BF_tau) < 1 / 3
        level = min(p.BF_r, p.BF_tau) > 1 and max(p.BF_r, p.BF_tau) > 3
        if absent and level and abs(p.r + 0.27) <= 0.027 and abs(p.tau + 0.22) <= 0.022:
            met.append(k)
    p, h = t.loc["(a) PD"], t.loc["(a) HC"]
    return {"PD r": p.r, "BF of r": p.BF_r, "PD tau": p.tau, "BF of tau": p.BF_tau, "HC r": h.r, "HC tau": h.tau, "full criterion met under": ", ".join(met) or "none"}


rows = {}
for il, cs in (("three intervals", isi), *((c[4:] + " ms", [c]) for c in isi)):
    for sl, st, how in (("states 1+8", (1, 8), np.mean), ("state 1", (1,), np.mean), ("state 8", (8,), np.mean), ("states 1+8, median", (1, 8), np.median)):
        rows[f"{il}, {sl}"] = sicf_criterion(sub.assign(SICF=sici.change(tr, cs, st, how).mean(axis=1)))
print("coefficients under reading (a)"); show(pd.DataFrame(rows).T)
printed(PD="-0.27 (1.7), -0.22 (3.5)", HC="-0.01, -0.03")'''.splitlines(keepends=True))
if 'id' in C[0]: new['id']='check-sicf-criterion'
C.insert(71,new)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
E
python $TMPDIR/edit.py; git diff --stat
python - <<'E'
p='entries/ammann-2025/sici.py'; s=open(p).read()
a='''- Two states hold the test stimulus alone. They are pooled, as Data S1 gives 12 to 14 test trials
  and 6 to 7 per interval.'''
assert a in s
s=s.replace(a,'''- Two states hold the test stimulus alone. They are pooled: Data S1 gives 12 to 14 test trials and 6 to
  7 per interval, and the two together have a median of 14 (14 to 18), one alone about half.''')
open(p,'w').write(s)
E
time python tools/entry.py all entries/ammann-2025 2>&1 | tail -30; date -u
```

```
entries/ammann-2025/reproduce_ammann_2025.ipynb | 56 ++++++++++++++++++++++---
 1 file changed, 51 insertions(+), 5 deletions(-)
Installed kernelspec registry-ammann-2025 in executed/ammann-2025/.venv/share/jupyter/kernels/registry-ammann-2025
0 error(s)
pass  reproduce_ammann_2025.ipynb  (75 s)

real	1m32.165s
user	1m12.494s
sys	0m5.983s
Sun Dec 27 09:12:57 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
from datetime import datetime as D
nb=json.load(open('executed/ammann-2025/reproduce_ammann_2025.ipynb'))
T=[]
for i,c in enumerate(nb['cells']):
    e=c['metadata'].get('execution',{})
    if e: 
        g=lambda k:D.fromisoformat(e[k].replace('Z','+00:00')); 
        T.append((i,(g('shell.execute_reply')-g('iopub.execute_input')).total_seconds(),g('iopub.execute_input'),g('shell.execute_reply')))
if T: print('total',(T[-1][3]-T[0][2]).total_seconds(),'slowest',sorted([t[:2] for t in T],key=lambda t:-t[1])[:4])
for i in map(int,sys.argv[1:]):
    print('=====',i,nb['cells'][i]['metadata'].get('tags'))
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text','')))
E
python $TMPDIR/show.py 4 7 8 12 71; sed -n '/seed\|no-age/p' /dev/null; git status --short
```

```
total 71.624834 slowest [(2, 52.257165), (1, 4.228987), (26, 3.997805), (29, 3.990356)]
===== 4 ['sanity']
recordings 160  subjects 80  spreadsheet rows 80  subjects in one only: set()
group  hemi
HC     D       35
       ND      35
PD     LA      45
       MA      45
identical traces deposited twice: 0
sampling interval (s): {0.0002}  units: {'mV'}  first channels: {('rfdi', 'lfdi')}

trials per recording and condition (median, min, max)
cond    ICF10  SICF1.2  SICF1.4  SICF1.6  SICI2  SICI3    TS
median    7.0      7.0      7.0      7.0    7.0    7.0  14.0
min       7.0      6.0      4.0      6.0    5.0    6.0  14.0
max       9.0      9.0      9.0      9.0    9.0    9.0  18.0
test stimulus, each state alone (median, min, max): {'state 1': [7, 6, 9], 'state 8': [7, 7, 9]} ; states 1 and 8 together: more than 14 trials in 5 of 160 recordings

artifact over baseline, median of 160 recordings (rows: state 1 to 8)
    0 ms  -2 ms  -3 ms  -10 ms  last_artifact_ms  read_as
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,yaml
P='entries/ammann-2025/reproduce_ammann_2025.ipynb'
raw=open(P).read(); nb=json.loads(raw); C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub(6,'and up to 18, so some recordings exceed that range.','and more than 14, up to 18, in 5 of the 160 recordings.')
sub(65,'The outcome also depends on one recording.','The outcome also rests on an assumption about one recording: which hand is the target.')
sub(72,'''No single interval gives the six printed values, and neither does either test state alone or the median.''',
'''No single interval gives the six printed values, and neither does either test state alone or the median.

The outcome depends on which intervals and test trials enter SICF, which Data S1 does not say. The claims file pools the three intervals, and that is the assumption used. Under other choices the claim's full criterion, which leaves the controls' coefficients out, is met (cell `check-sicf-criterion`, 4 of 16 combinations): the 1.4 ms interval alone (patients' r = -0.277, BF-0 = 1.85, and tau = -0.218, BF-0 = 3.31, with BF-0 of 0.112 and 0.193 across all subjects and 0.131 and 0.145 in controls), test state 8 alone with the intervals pooled (-0.270, 1.70, and -0.237, 4.96), 1.6 ms with test state 8 alone (-0.249 and -0.233), and 1.6 ms with all test trials when the outlier is left out of both coefficients. In all four the controls' coefficients under reading (a) are still positive, at 0.07 or more, where the paper prints values just below zero.''')
sub(75,'''The recorded hand was taken as
the one with the larger response.''','''The recorded hand was taken as
the one with the larger response. Two outcomes rest on an assumption: that of ICF on the target hand in one of PD41's
recordings, and that of SICF on pooling its three intervals over all trials.''')
sub(75,'''  correlation in controls does not (r = 0.20 against -0.01).''','''  correlation in controls does not (r = 0.20 against -0.01). With the 1.4 ms interval alone, or test state 8 alone, the
  SICF claim would meet its full criterion.''')
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))

p='entries/ammann-2025/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('''The recording with the least clear target hand was
also run with the other hand and left out: only the ICF correlation depends on it.''','''The recording with the least clear target hand
(PD41, more-affected side) was also run with the other hand, and the analyses were repeated without that subject: only
the outcome of the ICF correlation depends on it. The outcome of the SICF correlation depends on which intervals and test
trials are pooled. Both are marked as resting on an assumption.''')
r('It takes about two minutes, most of it reading the file.','It takes about 75 seconds, most of it reading the file.')
open(p,'w').write(s)

R='attempts/ammann-2025-01.yaml'; t=open(R).read(); A=yaml.safe_load(t)
O={o['claim']:o for o in A['outcomes']}
old='States 1 and 8 both hold the test stimulus alone and are pooled, which gives the "12-14 trials for the test stimulus" of Data S1. Results with each state alone are shown.'
new='States 1 and 8 both hold the test stimulus alone and are pooled. Together they have a median of 14 trials (14 to 18, more than 14 in 5 of 160 recordings), against the "12-14 trials for the test stimulus" of Data S1; one state alone has a median of 7. Results with each state alone are shown.'
n=0
for o in A['outcomes']:
    d=o.get('deviations') or []
    for i,x in enumerate(d):
        if x==old: d[i]=new; n+=1
print('deviations',n)
def put(o,**kw):   # keep `assumed` next to the outcome
    items=list(o.items()); o.clear()
    for k,v in items:
        o[k]=v
        if k=='outcome': o.update(kw)
icf,sicf=O['supp-icf-sst12-correlation'],O['supp-sicf-sst12-correlation']
put(icf,assumed=True); put(sicf,assumed=True)
icf['deviations'].append("Assumption. In PD41's more-affected recording the right FDI is taken as the target, because it has the larger response (0.71 against 0.39 mV) and the subject's other recording clearly shows the left. The files do not name the stimulated hemisphere, and the paper names no rule for telling it. The outcome depends on this choice; the results with the other FDI and without the subject are shown.")
icf['notes']+=" Open for the paper's authors: which hand is the target in this recording."
a='With test state 8 alone, 7 of the 14 test trials,'
assert a in sicf['notes']
sicf['notes']=sicf['notes'].replace(a,"The outcome depends on which intervals and test trials are pooled. With the 1.4 ms interval alone the full criterion would be met: the patients' r is -0.277 (BF-0 1.85) and tau -0.218 (3.31), with BF-0 of 0.112 and 0.193 across all subjects and 0.131 and 0.145 in controls. It would also be met with 1.6 ms and test state 8 alone, and with 1.6 ms and all test trials when the outlier is left out of both coefficients (cell check-sicf-criterion, 4 of 16 combinations). "+a)
i=[k for k,x in enumerate(sicf['deviations']) if x.startswith('Data S1 does not say how the three')][0]
sicf['deviations'][i]='Assumption. '+sicf['deviations'][i]+' With all test trials. It is the only pooling rule the paper gives for paired-pulse measures. The outcome depends on it; every interval and test state alone is shown.'
F=A['findings']
F[0]['statement']+=" The cell prints the spreadsheet's columns and the recordings' fields."
F[3]['statement']='The spreadsheet codes of eight controls (CTRL10, 11, 16, 23, 26, 29, 32 and 33) name no file, as they end in _DC where the file has _SICI or the reverse. Only 3 of the 45 patients\' codes name a file exactly. 33 start with a number that the file names lack (05_PD5_SICI for PD5_SICI), and the other nine differ in the case or wording of the ending (SMACR01_PRE for SMACR01_pre). Subjects can be matched by prefix and number.'
F[4]['statement']+=' With the 1.4 ms interval alone, or with one of the two test states alone, the patients\' values and the levels of evidence do fit.'
F[4].update(notebook='reproduce_ammann_2025.ipynb',output='check-sicf-criterion')
F[5].update(notebook='reproduce_ammann_2025.ipynb',output='claim:anosmia-proportions')
F.append(dict(kind='methods_unavailable',statement="Question for the paper's authors. Which hand was the target in PD41's more-affected recording (PD41_SICI_001.mat)? The files do not say. The right FDI responds 1.8 times as much as the left there, against a median ratio of 42, and was taken as the target. The correlation of ICF with SST-12 in patients depends on it: BF-0 is 12.2 and 6.0 with the right FDI, and 1.68 and 1.73 with the left.",notebook='reproduce_ammann_2025.ipynb',output='check-pd41'))
B=dict(
 tables2='Cell 22: BF+0 0.352 and 0.580.')
reason={
'tables2-rmt-test-amplitude-similar':'BF+0 0.352 and 0.580 (cell 22).',
'fig2ab-isi-similar':'BFincl 0.24/0.162 (patients), 0.353/0.192 (controls) (cell 26).',
'fig2-hemispheres-similar':'0.478/0.417, 0.81/0.667, paired 0.551 (cell 29).',
'fig2c-sici-reduced-in-pd':'BF+0 3.57, a thin margin over 3 (cell 32).',
'fig2d-sici-updrs-no-correlation':'0.488 and 0.727 (cell 35).',
'fig3a-sst12-lower-in-pd':'BF-0 7.98e4 (cell 38).',
'fig3b-deficit-not-item-specific':'4.09e9, 8.27e3, 0.00686 (cell 42).',
'anosmia-proportions':'51.1% matches; 5.7% is outside 9.3 ± 0.93 (cell 45).',
'fig3c-sst12-updrs-no-correlation':'0.552 and 0.351 (cell 48).',
'fig4a-sici-sst12-all':'1.46e4 and 5.55e3 (cell 51).',
'fig4b-sici-sst12-patients':'38.4 and 39.1 (cell 55).',
'fig4c-sici-sst12-controls':'34.6 and 10.6 (cell 58).',
'supp-facilitation-not-increased':'0.217 and 0.0954 (cell 61).',
'supp-icf-sst12-correlation':'All-subject Pearson BF-0 is 3.09 to 3.10, above the maximum of 3 (cell 64). Its outcome depends on the PD41 choice (cell 19), so it has the strongest case for the assumed flag. The record discloses the dependence in full. The outcome depends on one recording and on a margin of 0.09 in a Bayes factor; both are disclosed.',
'supp-sicf-sst12-correlation':"Patients' r is -0.237 or -0.318, outside -0.27 ± 0.027 (cell 67). Two of the variants would meet the claim's full criterion: the 1.4 ms interval alone (r = -0.277, BF-0 1.85, and tau = -0.218, 3.31), which neither the notebook text nor the record says, and test state 8 alone, which the record's notes say but cell 71 does not. The main analysis still follows the claims file, so partially reproduced stands. The text should say that it depends on the pooling. The cause of the SICF mismatch is still unknown.",
'fig4d-sici-sst12-levodopa-naive':'Metadata insufficient: no treatment field, and no prefix marks 20 patients (cells 8 and 10).',
'tables1-groups-matched':'Data missing: no age or gender (cells 7 and 8).',
'sici-lateralized-updrs-no-correlation':'Data missing: only the total score (cell 8).',
'supp-pd-not-moderator-facilitation':'Data missing: no age, which the criterion needs (cells 7 and 8). This is a possible over-reading in the claims file. Data S1 describes age as a confounder for the SICI and SST-12 models and does not repeat it for ICF and SICF. If age were dropped, the outcome would depend on the outlier: the largest BFincl is 1.53 with it and 3.75 without it (cell 73).'}
pool="No change of outcome. The deviation on pooling states 1 and 8 now gives the trial counts (median 14, 14 to 18), as the report pointed out that some recordings exceed the paper's 12 to 14."
resp={
'supp-icf-sst12-correlation':'No change of outcome. The outcome is now marked assumed, with the choice of hand in this recording stated as an assumption, and a question to the paper\'s authors is added as finding 7. '+pool.replace('No change of outcome. ',''),
'supp-sicf-sst12-correlation':"No change of outcome. The conclusion, the notes, the summary and the README now say that the outcome depends on the pooling, with the 1.4 ms and state 8 results. The new cell check-sicf-criterion applies the full criterion to 16 combinations of interval and test trials: four meet it, the two the verifier named and two with the 1.6 ms interval. The outcome is marked assumed. The cause stays open as a question for the paper's authors (finding 5). "+pool.replace('No change of outcome. ',''),
'supp-pd-not-moderator-facilitation':'No change of outcome, as the claims file decides the test. The question is already put to a reader in questions/ammann-2025.yaml, with these values.',
'tables1-groups-matched':"No change of outcome. The cell finding-missing-variables now prints the recordings' fields beside the spreadsheet's columns."}
res=[]
for o in A['outcomes']:
    c=o['claim']
    res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=reason.get(c,'Data missing: no age, which the criterion needs (cells 7 and 8).'),
      response=resp.get(c, pool if new in (o.get('deviations') or []) else 'No change.'))) 
A['verifications'].append(dict(date='2026-12-27',kind='agent',by=A['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebook after the round-1 revision, with its conclusion cells and summary, the attempt record and the README. The verifier agreed with all 30 outcomes, called the assumptions reasonable and found no misreading of the paper in the claims file beyond the one already asked. It recomputed the subject-level t-tests and correlations from the rounded per-subject table; it did not download the data, so the raw-data steps stay unchecked by it. Cell numbers in the reasons are those of the round-2 notebook; one cell is added after its cell 70. No finding is rated critical and it would not raise any, so there was none to review. It agreed with the ratings of findings 1 to 4 and noted that finding 3's cell did not show the key to the states or the 155 of 160, and that finding 4's sentence on the patients' prefixes was too general. In reply, the first cell now prints both, the statement of finding 4 is corrected with counts over all 45 patients, and findings 5 and 6 name their cells. The text of cell 13 (most patients left-handed) is corrected to 21 of the 39 whose thresholds differ, and the README's run time and its sentence on PD41 are corrected. Its report is transcripts/ammann-2025/verifier-2-report.md.",
 results=res))
h=yaml.safe_dump(yaml.safe_load(t),sort_keys=False,allow_unicode=True,width=105)
print('roundtrip',h==t)
open(R,'w').write(yaml.safe_dump(A,sort_keys=False,allow_unicode=True,width=105))
E
python $TMPDIR/edit2.py && git diff --stat && (time python tools/entry.py all entries/ammann-2025 2>&1 | tail -8) && python $TMPDIR/show.py 71 && git diff attempts entries/ammann-2025/README.md | head -330; date -u
```

```
deviations 11
roundtrip False
 attempts/ammann-2025-01.yaml                    | 750 +++++++++++++++---------
 entries/ammann-2025/README.md                   |   8 +-
 entries/ammann-2025/reproduce_ammann_2025.ipynb |  66 ++-
 entries/ammann-2025/sici.py                     |   4 +-
 4 files changed, 549 insertions(+), 279 deletions(-)
Installed kernelspec registry-ammann-2025 in executed/ammann-2025/.venv/share/jupyter/kernels/registry-ammann-2025
0 error(s)
pass  reproduce_ammann_2025.ipynb  (71 s)

real	1m27.951s
user	1m12.513s
sys	0m5.072s
total 67.927669 slowest [(2, 48.470883), (29, 4.287878), (26, 4.095177), (1, 3.930993)]
===== 71 ['check-sicf-criterion']
coefficients under reading (a)
                                       PD r BF of r   PD tau BF of tau    HC r    HC tau full criterion met under
three intervals, states 1+8          -0.237    1.15   -0.218      3.31     0.2     0.147                     none
three intervals, state 1             -0.214   0.893   -0.143       0.9  0.0783     0.033                     none
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fin.py <<'E'
import json,yaml,subprocess
R='attempts/ammann-2025-01.yaml'
old=subprocess.run(['git','show','HEAD:'+R],capture_output=True,text=True).stdout
w=next((w for w in range(80,130) if yaml.safe_dump(yaml.safe_load(old),sort_keys=False,allow_unicode=True,width=w)==old),None)
print('width',w)
A=yaml.safe_load(open(R))
for o in A['outcomes']:
    d=o.get('deviations') or []
    for i,x in enumerate(d):
        d[i]=x.replace('is used, as in the claims file. With all test trials. It is','is used with all test trials, as in the claims file. It is')
assert 'is used with all test trials' in str(A)
open(R,'w').write(yaml.safe_dump(A,sort_keys=False,allow_unicode=True,width=w or 100))
P='entries/ammann-2025/reproduce_ammann_2025.ipynb'
raw=open(P).read(); a='- Eight controls have spreadsheet codes that differ from their file names.'
assert raw.count(a)==1
open(P,'w').write(raw.replace(a,'- The spreadsheet codes of eight controls and of 42 of the 45 patients name no file exactly.'))
O=yaml.safe_load(old)
print('outcomes same',[(o['claim'],o['outcome'],o.get('blocked_by'),o.get('measured')) for o in O['outcomes']]==[(o['claim'],o['outcome'],o.get('blocked_by'),o.get('measured')) for o in A['outcomes']], 'round1 same',O['verifications'][0]==A['verifications'][0])
E
python $TMPDIR/fin.py
cp executed/ammann-2025/reproduce_ammann_2025.ipynb $TMPDIR/prev.ipynb
python tools/entry.py all entries/ammann-2025 2>&1 | tail -4
python - <<'E'
import json,os
f=lambda p:[''.join(o.get('text','')) for c in json.load(open(p))['cells'] for o in c.get('outputs',[])]
print('outputs identical to previous run:',''.join(f(os.environ['TMPDIR']+'/prev.ipynb'))==''.join(f('executed/ammann-2025/reproduce_ammann_2025.ipynb')))
E
git diff -U0 | grep '^+' | grep -n -i '—\|\brather\b'; git diff --stat; git status --short | grep '^ M'; git diff attempts | grep '^[-+]' | cut -c1-400; date -u
```

```
width 100
outcomes same True round1 same True
Installed kernelspec registry-ammann-2025 in executed/ammann-2025/.venv/share/jupyter/kernels/registry-ammann-2025
0 error(s)
pass  reproduce_ammann_2025.ipynb  (66 s)
outputs identical to previous run: True
 attempts/ammann-2025-01.yaml                    | 311 +++++++++++++++++++++---
 entries/ammann-2025/README.md                   |   8 +-
 entries/ammann-2025/reproduce_ammann_2025.ipynb |  68 +++++-
 entries/ammann-2025/sici.py                     |   4 +-
 4 files changed, 340 insertions(+), 51 deletions(-)
 M attempts/ammann-2025-01.yaml
 M entries/ammann-2025/README.md
 M entries/ammann-2025/reproduce_ammann_2025.ipynb
 M entries/ammann-2025/sici.py
--- a/attempts/ammann-2025-01.yaml
+++ b/attempts/ammann-2025-01.yaml
-  - States 1 and 8 both hold the test stimulus alone and are pooled, which gives the "12-14 trials for
-    the test stimulus" of Data S1. Results with each state alone are shown.
+  - States 1 and 8 both hold the test stimulus alone and are pooled. Together they have a median of 14
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
R='attempts/ammann-2025-01.yaml'; A=yaml.safe_load(open(R)); v=A['verifications'][1]
def r(d,k,a,b): assert d[k].count(a)==1,a; d[k]=d[k].replace(a,b)
s=next(x for x in v['results'] if x['claim']=='supp-sicf-sst12-correlation')
r(s,'response','The conclusion, the notes, the summary and the README now say that the outcome depends on the pooling, with the 1.4 ms and state 8 results.','The conclusion, the notes and the summary now give the 1.4 ms and state 8 results and, with the README, say that the outcome depends on the pooling.')
r(v,'reviewed','called the assumptions reasonable and',"called the assumptions reasonable (the target hand well supported except for PD41's more-affected recording) and")
r(v,'reviewed','It agreed with the ratings of findings 1 to 4 and noted','It agreed with the ratings of findings 1 to 4, called finding 2 (the RMT side labels) the closest to critical, and noted')
open(R,'w').write(yaml.safe_dump(A,sort_keys=False,allow_unicode=True,width=100))
E
python tools/entry.py all entries/ammann-2025 2>&1 | tail -4; git status --short | grep '^ M'
```

```
0 error(s)
pass  reproduce_ammann_2025.ipynb  (66 s, reused)
reused the executed copies of 2026-12-27 09:16 UTC: nothing the run reads has changed since (hash eb57834adadc). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/ammann-2025-01.yaml
 M entries/ammann-2025/README.md
 M entries/ammann-2025/reproduce_ammann_2025.ipynb
 M entries/ammann-2025/sici.py
```

**Agent**

## Round-2 revision of `ammann-2025-01`

**Outcomes:** none changed and none proposed. The verifier agreed with all 30: 12 reproduced, 3 partially reproduced and 15 blocked. The entry re-ran with 0 errors, and every previously reported number is unchanged.

**Two outcomes are now marked `assumed: true`.** Each rests on a choice the paper does not settle:
- **`supp-icf-sst12-correlation`** depends on which hand is taken as the target in PD41's more-affected recording. I added a question to the paper's authors about this as finding 7.
- **`supp-sicf-sst12-correlation`** depends on which intervals and test trials are pooled.

**Added**
- **SICF check:** a new cell, `check-sicf-criterion`, applies the full SICF criterion to 16 combinations of interval and test trials. Four meet it:
  - the 1.4 ms interval alone and test state 8 alone, the two the verifier named;
  - two more with the 1.6 ms interval.

  The conclusion, summary and notes now say this.
- **More output in three cells:** trial counts for each test state, the key to the state codes, and the fields of the recordings.
- **Record:** round 2 is under `verifications`. No finding is rated `critical`, so there was none to review.

**Corrected**
- **Pooled test trials:** the median is 14, but 5 of 160 recordings have more, up to 18, against the paper's 12 to 14.
- **"Most patients left-handed":** now 21 of the 39 patients whose two thresholds differ.
- **README:** PD41 was left out as a whole subject, and the run takes about 75 seconds.
- **Finding 4:** the statement on patients' codes was too general. Only 3 of 45 name a file exactly.
- **Findings 5 and 6:** they now name the cells that show them.

**Not done, and why**
- **SICF mismatch:** the cause is still unknown. It stays a question for the paper's authors (finding 5).
- **Age in the ICF and SICF moderation models:** this was already put to a reader in `questions/ammann-2025.yaml` after round 1, so I added nothing and left the claim as it is.
- **Raw-data steps:** the verifier did not download the data, so these remain unchecked by it.

Nothing was committed or pushed.

## End of run

21 turns, 8 minutes, $1.84 at API prices, result: success.
