# li-2021 · author-revise-1 · run 50711180125

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/li-2021 transcripts/li-2021; cat transcripts/li-2021/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Mon Dec 21 02:06:05 UTC 2026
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
[... 114 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef4364ab-08a4-46eb-8fec-30621d3bcf9f/tool-results/bnd68ohsr.txt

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

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/Hand over for verification/,0' docs/protocol.md | head -250
```

```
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
795:### Round 2: with the author's conclusions
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep li; cat attempts/li-2021-01.yaml 2>/dev/null || ls attempts/*li-2021*; wc -l entries/li-2021/*; cat entries/li-2021/entry.yaml entries/li-2021/README.md; ls questions | grep li
```

```
<persisted-output>
Output too large (44.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef4364ab-08a4-46eb-8fec-30621d3bcf9f/tool-results/b2sjzwkwz.txt

Preview (first 2KB):
beinlich-2024-01.yaml
chaunsali-2025-01.yaml
ciliberti-2018-01.yaml
coen-cagli-2015-01.yaml
dvali-2025-01.yaml
elie-2019-01.yaml
elliott-2026-01.yaml
fiorilli-2024-01.yaml
li-2015-01.yaml
li-2015-02.yaml
li-2016-01.yaml
li-2016-02.yaml
li-2021-01.yaml
li-2022-01.yaml
liao-2023-01.yaml
liao-2023-02.yaml
[... 59 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/li-2021-01.yaml"
}
```

```
1	schema_version: 3
2	id: li-2021-01
3	datasets:
4	- archive: dryad
5	  id: 8931zcrq7
6	  version: '124618'
7	  doi: 10.5061/dryad.8931zcrq7
8	  relation: primary
9	paper: doi:10.7554/elife.67638
10	date: '2026-12-21'
11	entry: li-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 673 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "verifications:" attempts/*.yaml | head -3; grep -n "verifications" -A40 schemas/*.json 2>/dev/null | head -120; ls schemas
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
schemas/attempt.schema.json:400:    "verifications": {
schemas/attempt.schema.json-401-      "type": "array",
schemas/attempt.schema.json-402-      "items": {
schemas/attempt.schema.json-403-        "type": "object",
schemas/attempt.schema.json-404-        "additionalProperties": false,
schemas/attempt.schema.json-405-        "required": [
schemas/attempt.schema.json-406-          "date",
schemas/attempt.schema.json-407-          "kind",
schemas/attempt.schema.json-408-          "by",
schemas/attempt.schema.json-409-          "results"
schemas/attempt.schema.json-410-        ],
schemas/attempt.schema.json-411-        "properties": {
schemas/attempt.schema.json-412-          "date": {
schemas/attempt.schema.json-413-            "type": "string",
schemas/attempt.schema.json-414-            "format": "date"
schemas/attempt.schema.json-415-          },
schemas/attempt.schema.json-416-          "kind": {
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,520p schemas/attempt.schema.json; grep -n "verifications:" -A30 attempts/aimon-2019-01.yaml | head -50
```

```
"type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
                    "not_reproduced",
                    "blocked"
                  ]
                }
              }
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2021; cat README.md; python - <<'E'
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(src),'|',src[:100].replace('\n',' / '))
E
```

```
# Li et al. (2021) from Dryad dataset 8931zcrq7

Tests the findings of [Li et al. (2021)](https://doi.org/10.7554/elife.67638) on
[Dryad 8931zcrq7](https://doi.org/10.5061/dryad.8931zcrq7), version id 124618, the paper's source
data: one Excel workbook per figure or figure supplement, with one value per animal. The
histology counts, images and slice recordings are not in it.

| Claim | Outcome |
|---|---|
| Figure 1: optogenetic inhibition of DR 5-HT neurons lowers allogrooming, chasing and sociability; activation and the open field show no change (10 claims) | Reproduced |
| Figure 2: inhibition of ACC 5-HT terminals lowers allogrooming, chasing and sociability; activation raises female sociability (8 claims) | Reproduced |
| Activation of ACC 5-HT terminals does not change chasing or selfgrooming (female chasing p = 0.028 by the paper's own test) | Not reproduced |
| Figure 3: chemogenetic inhibition lowers allogrooming and sociability; no open-field or control-behaviour effect (4 claims) | Reproduced |
| Figures 4 and 5: DR activity and ACC 5-HT release rise at the onset of social behaviours and fall before their end; no change in controls (12 claims) | Reproduced |
| Metergoline blocks the 5-HT sensor response | Partially reproduced |
| 8-OH-DPAT prevents the CNO effect on allogrooming and sociability | Partially reproduced |
| 8-OH-DPAT reduces the CNO drop; MDL 100907 does not; no control-behaviour effects (3 claims) | Reproduced |
| Histology and slice electrophysiology (7 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
ls /tmp/dryad/8931zcrq7/124618/ 2>&1 | head; cat ../../docs/archives/dryad.md | head -80; cat ../../questions/li-2021.yaml 2>&1 | head -50
```

```
Figure_1_figure_supplement_4_source_data_1.xls
Figure_1_figure_supplement_5_source_data_1.xls
Figure_1_source_data_1.xls
Figure_2_figure_supplement_1_source_data_1.xls
Figure_2_figure_supplement_2_source_data_1.xlsx
Figure_2_source_data_1.xls
Figure_3_figure_supplement_2_source_data_1.xls
Figure_3_source_data_1.xls
Figure_4_figure_supplement_2_source_data_1.xls
Figure_4_source_data_1.xls
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 20 https://datadryad.org/api/v2/versions/124618/files | head -c 1500; echo; ls ../../questions | head;
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ../..; cat questions/README.md | head -60; cat questions/adams-2017.yaml | head -40
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
[... 27 more lines not kept]
```

**Agent**

Now the claims for fig6cd, fig6eh, fig6fg, figs5-2, and the paper's Figure 6D legend.

**Agent calls Bash**

```bash
ls claims | grep li-2021; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/li-2021.yaml'))
for cl in c['claims']:
    if cl['id'] in ('fig6cd-dpat-rescues-consolation-sociability','fig6eh-pharmacology-control-behaviours','fig6fg-mdl-no-rescue'):
        print(yaml.safe_dump(cl,width=120,sort_keys=False))
E
ls paper; grep -n "12.622" -r paper | head
```

```
li-2021.yaml
id: fig6cd-dpat-rescues-consolation-sociability
statement: Intra-ACC 8-OH-DPAT (5-HT1A agonist) prevents the reduction of allogrooming and of the social preference ratio
  caused by chemogenetic inhibition of DR 5-HT neurons; Veh + CNO differs from Veh + Saline, while 8-OH-DPAT + CNO does not.
source: Results, 5-HT1A receptors are involved, paragraph 1; Figure 6C and 6D
quote: Pretreatment with 8-OH-DPAT significantly reduced the impact of CNO
statistics:
- about: allogrooming, males, interaction
  test: two-way ANOVA
  statistic: F(1, 16) = 4.680; BF(incl) = 1.737
  p: 0.046
  n: 5 per group
- about: allogrooming, males, Veh + Saline against Veh + CNO
  test: post hoc comparison
  p: 0.013
- about: allogrooming, males, Veh + Saline against 8-OH-DPAT + CNO
  test: post hoc comparison
  p: 0.967
- about: allogrooming, females, interaction
  test: two-way ANOVA
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2021; python - <<'E'
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
for i in [0,1,3,8,9,10,11,12,131,133,134,139,140,142,143,145,146]:
    c=nb['cells'][i]
    print(f"=== {i}");print(''.join(c['source']))
E
```

```
=== 0
# Reproducing Li et al. (2021) from Dryad dataset 8931zcrq7

**Paper.** Li L-F, Zhang L-Z, He Z-X, Ma H, Zhang Y-T, Xun Y-F, Yuan W, Hou W-J, Li Y-T, Lv Z-J, Jia R,
Tai F-D (2021). Dorsal raphe nucleus to anterior cingulate cortex 5-HTergic neural circuit modulates
consolation and sociability. *eLife* 10:e67638.
[doi:10.7554/elife.67638](https://doi.org/10.7554/elife.67638). The claims file
(`claims/li-2021.yaml`) was written from the version of record in Europe PMC (PMC8213405), with the
legends of every figure supplement; this attempt read the same text.

**Dataset.** Dryad [doi:10.5061/dryad.8931zcrq7](https://doi.org/10.5061/dryad.8931zcrq7), version id
124618 (published 2021-06-13). The paper cites the dataset by its DOI, which resolves to the latest
version, and names no version. Dryad lists one published version for this dataset, 124618, so it is
both the newest and the only one; it is pinned here. Dryad's files need a token to download, so the
files of this version were staged before the run and checked against the SHA-256 digests in Dryad's
file list (docs/archives/dryad.md); the notebook reads them in place and prints each file's digest
below.

**What the dataset holds.** The paper's source data: 16 Excel workbooks, one per figure or figure
supplement, with one value per animal (behaviour time as a percentage, frequencies, social
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; ls executed/li-2021; python - <<'E'
import json
nb=json.load(open('executed/li-2021/reproduce_li_2021.ipynb'))
for i in [10,11,133,142]:
    c=nb['cells'][i]
    print(f"=== {i}")
    for o in c.get('outputs',[]): print(''.join(o.get('text',''))[:5000])
E
```

```
reproduce_li_2021.ipynb
result.json
=== 10
(OFF, ON) pairs held by more than one animal:
  centre   (8.42, 6.74): ['2H Female_Dio 2#', '2H Female_eNPHR3.0 2#']
  centre   (11.82, 9.57): ['2H Female_Dio 3#', '2H Female_eNPHR3.0 3#']
  centre   (12.02, 13.11): ['1K Female_Dio 6#', '1L Male_eNPHR3.0 5#']
  centre   (13.95, 11.93): ['1K Female_ChR2 7#', '1L Male_eNPHR3.0 8#']
  centre   (17.12, 13.99): ['2H Female_Dio 5#', '2H Female_eNPHR3.0 5#']
  centre   (20.77, 18.42): ['2H Female_Dio 4#', '2H Female_eNPHR3.0 4#']
  centre   (21.55, 17.26): ['1K Male_ChR2 6#', '1K Female_Dio 7#']
  centre   (22.74, 29.16): ['1K Male_ChR2 7#', '1K Female_Dio 8#']
  distance (1189.05, 1565.4): ['S2-1F Female_Dio 6#', 'S2-1F Female_eNPHR3.0 6#']
  distance (1711.5, 2128.0): ['S2-1F Female_Dio 5#', 'S2-1F Female_eNPHR3.0 5#']
  distance (1984.46, 1968.87): ['S2-1F Female_Dio 4#', 'S2-1F Female_eNPHR3.0 4#']
  distance (2118.94, 2854.98): ['S1-4E Male_Dio 5#', 'S2-1E Female_ChR2 4#']
  distance (2504.37, 2109.59): ['S2-1F Female_Dio 2#', 'S2-1F Female_eNPHR3.0 2#']
  distance (2899.95, 1844.73): ['S1-4E Male_ChR2 6#', 'S1-4E Female_Dio 7#']
  distance (3297.71, 4007.62): ['S1-4E Female_Dio 6#', 'S1-4F Male_eNPHR3.0 5#']
  distance (3324.48, 2924.05): ['S2-1F Female_Dio 8#', 'S2-1F Female_eNPHR3.0 8#']
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -o "Figure 6—figure supplement 2[^\n]\{0,2500\}" paper/10.7554-elife.67638.txt | head -3; grep -n "figs5-2" -A30 claims/li-2021.yaml | grep -n criterion -A6
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -o "supplement 2. [^(]\{0,200\}( A ) Effect of 8-OH-DPAT on selfgrooming.\{0,2200\}" paper/10.7554-elife.67638.txt | head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o "distance traveled[^.]\{0,30\}.\{0,1500\}" paper/10.7554-elife.67638.txt | grep -i "8-OH" | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o "0\.121.\{0,300\}" paper/10.7554-elife.67638.txt | head; grep -c "" paper/10.7554-elife.67638.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 307p paper/10.7554-elife.67638.txt; sed -n 305,306p paper/10.7554-elife.67638.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/li-2021; python - <<'E'
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
for i in [15,17,128,129]:
    print(f"=== {i}");print(''.join(nb['cells'][i]['source']))
E
grep -n "^def \|^DATA_DIR\|^DOI\|^VERSION" li2021.py
```

```
=== 15
# What the paper reports that the dataset does not hold.
sheets = [s for b in B.values() for s in b]
for panel, words in [("Figure 1 S1 (CTB images)", ["Supplemental_1", "S1-1"]), ("Figure 1 S2 (colocalisation counts)", ["Supplemental_2"]),
                     ("Figure 1E, 1F (slice recordings)", ["1E", "1F"]), ("Figure 3 S1 (colocalisation counts)", ["supplement_1"]),
                     ("Figure 3D to 3F (slice recordings)", ["3D", "3E", "3F"]), ("Figure 4 S1 (colocalisation counts)", ["Suppl 1"]),
                     ("photometry traces (Figures 4, 5)", ["trace", "raw"])]:
    found = [s for s in sheets if any(w in s for w in words) and not s.startswith(("Figure 2", "Figure 6"))]
    print(f"{panel:40s} sheets found: {found}")
print("\nFiles:", FILES)
=== 17
def it(a, b, label, alt="two-sided"):
    r = L.ttest_ind(a, b, alternative=alt)
    print(f"  {label}: t({r['df']}) = {r['t']:.3f}, p = {L.fmt_p(r['p'])} ({alt}); means {r['mean_a']:.3f} (n {r['n_a']}) and {r['mean_b']:.3f} (n {r['n_b']})")
    return r


def paired(a, b, label, alt="two-sided"):
    r = L.ttest_rel(a, b, alternative=alt)
    print(f"  {label}: t({r['df']}) = {r['t']:.3f}, p = {L.fmt_p(r['p'])} ({alt}); means {r['mean_a']:.4f} and {r['mean_b']:.4f}")
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2021; python -c "
import json;nb=json.load(open('reproduce_li_2021.ipynb'));print(nb['nbformat'],nb['nbformat_minor'],nb['cells'][3].keys(), nb['cells'][3].get('id'))"; sed -n 83,96p li2021.py; date -u
```

```
4 5 dict_keys(['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source']) dc13bebf
def groups(df: pd.DataFrame) -> dict[str, np.ndarray]:
    """A sheet with an 'Animals' header row and one column per group (Figure 1G, 2C ...)."""
    r, c = next((r, c) for r in range(df.shape[0]) for c in range(df.shape[1])
                if df.iat[r, c] == "Animals")
    out = {}
    for cc in range(c + 1, df.shape[1]):
        name = df.iat[r, cc]
        if not isinstance(name, str):
            continue
        vals = [_num(df.iat[rr, cc]) for rr in range(r + 1, df.shape[0])]
        out[name.strip()] = np.array([v for v in vals if v is not None])
    return out


Mon Dec 21 02:09:15 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/li-2021; python - <<'E'
import li2021 as L, pandas as pd
FILES = sorted(p.name for p in L.DATA_DIR.iterdir())
B = {f: L.book(f) for f in FILES if f.endswith((".xls", ".xlsx"))}
for f,b in B.items():
    for s,df in b.items():
        print(f, repr(s), df.shape)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "entries/li-2021/li2021.py", line 33, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py | grep -n "venv\|python" | head; ls -a entries/li-2021 executed/li-2021; ls ~/.cache 2>/dev/null | head
```

```
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
entries/li-2021:
.
..
.claude
README.md
__pycache__
entry.yaml
li2021.py
reproduce_li_2021.ipynb
requirements.in
requirements.lock.txt

executed/li-2021:
.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2021; PY=../../executed/li-2021/.venv/bin/python; $PY - <<'E'
import li2021 as L, pandas as pd
FILES = sorted(p.name for p in L.DATA_DIR.iterdir())
B = {f: L.book(f) for f in FILES if f.endswith((".xls", ".xlsx"))}
for f,b in B.items():
    for s,df in b.items():
        print(f, repr(s), df.shape)
E
```

```
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_4A' (10, 6)
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_4B' (10, 6)
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_4C' (11, 6)
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_4D' (14, 7)
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_4E' (11, 16)
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_4F' (11, 16)
Figure_1_figure_supplement_4_source_data_1.xls 'Figure_1_Supplemental_5' (45, 7)
Figure_1_figure_supplement_5_source_data_1.xls 'Figure_1_Supplemental_5' (46, 7)
Figure_1_source_data_1.xls 'Figure 1G' (10, 5)
Figure_1_source_data_1.xls 'Figure 1H' (10, 5)
Figure_1_source_data_1.xls 'Figure 1I' (10, 15)
Figure_1_source_data_1.xls 'Figure 1J' (10, 15)
Figure_1_source_data_1.xls 'Figure 1K' (10, 16)
Figure_1_source_data_1.xls 'Figure 1L' (10, 16)
Figure_2_figure_supplement_1_source_data_1.xls 'Figure 2_Supple_2A' (10, 6)
Figure_2_figure_supplement_1_source_data_1.xls 'Figure 2_Supple_2B' (10, 6)
Figure_2_figure_supplement_1_source_data_1.xls 'Figure 2_Supple_2C' (16, 7)
Figure_2_figure_supplement_1_source_data_1.xls 'Figure 2_Supple_2D' (15, 8)
Figure_2_figure_supplement_1_source_data_1.xls 'Figure 2_Supple_2E' (21, 15)
Figure_2_figure_supplement_1_source_data_1.xls 'Figure 2_Supple_2F' (21, 16)
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2021; sed -n 1,60p li2021.py; python - <<'E'
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
for i in [20,26,32,35,38,44,47,53,62,74,79,85,88,96,99,102,114,120]:
    print(f"=== {i}");print(''.join(nb['cells'][i]['source']))
E
```

```
"""Loading and statistics for Li et al. (2021), eLife 10:e67638, on Dryad dataset 8931zcrq7.

The dataset is the paper's source data: one Excel workbook per figure or figure supplement,
each holding one value per animal (behaviour percentages, ratios, distances, and the mean
dF/F before and after a behaviour for the photometry). Dryad downloads need a token, so the
files of the pinned version are staged, checked against Dryad's SHA-256 digests, in
``DATA_DIR`` before a run (docs/archives/dryad.md); they are read there in place.

Where each method comes from:

- Independent and paired t-tests, two-way (repeated measures) ANOVA, Tukey post hoc tests:
  Methods, Data analysis ("Comparisons between two groups were performed by unpaired or paired
  t- tests ... Two-way ANOVAs or two-way repeated measures ANOVAs ... Post-hoc comparisons were
  conducted using Tukey"), and the claims file's procedures IT, RM, CG, PH and FP.
- Sums of squares of type III: JASP's default, the software the Methods name (JASP 14.0). With one
  between and one two-level within factor, the interaction F is the one-way ANOVA of the
  difference scores and does not depend on the type.
- Tukey tests after a repeated measures ANOVA (``mixed_posthoc``): the paper says only "Tukey".
  Assumption: JASP's default, which compares every pair of cell means with the standard error of
  the multivariate model (the within-subject covariance pooled over groups, residual df = animals
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/li-2021; cat >> li2021.py <<'E'


def listed_digests(version: str = VERSION) -> dict[str, str]:
    """SHA-256 of each file as Dryad's public file list for the version gives it (docs/archives/dryad.md)."""
    import json
    import urllib.request

    url = f"https://datadryad.org/api/v2/versions/{version}/files"
    with urllib.request.urlopen(url, timeout=60) as r:
        files = json.load(r)["_embedded"]["stash:files"]
    return {f["path"]: f["digest"] for f in files if f["digestType"] == "sha-256"}
E
tail -5 li2021.py; grep -n "between_posthoc" li2021.py | head -3
```

```
url = f"https://datadryad.org/api/v2/versions/{version}/files"
    with urllib.request.urlopen(url, timeout=60) as r:
        files = json.load(r)["_embedded"]["stash:files"]
    return {f["path"]: f["digest"] for f in files if f["digestType"] == "sha-256"}
23:- Tukey tests after a between-subjects two-way ANOVA (``between_posthoc``): Tukey HSD over the
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/edit.py <<'PYEOF'
import json, uuid
P = "entries/li-2021/reproduce_li_2021.ipynb"
nb = json.load(open(P))
cells = nb["cells"]

def src(c): return "".join(c["source"])
def setsrc(c, s): c["source"] = s.splitlines(keepends=True)
def find(pred):
    m = [i for i, c in enumerate(cells) if pred(c)]
    assert len(m) == 1, m
    return m[0]
def bytag(t): return find(lambda c: t in (c["metadata"].get("tags") or []))
def bystart(s): return find(lambda c: src(c).startswith(s))
def new(kind, s, tag=None):
    c = {"cell_type": kind, "id": uuid.uuid4().hex[:8], "metadata": {"tags": [tag]} if tag else {}, "source": []}
    if kind == "code":
        c["execution_count"] = None; c["outputs"] = []
    setsrc(c, s); return c

# 1. Digests against Dryad's file list.
i = find(lambda c: src(c).startswith("for f in FILES:\n    print(f\"{f:52s} sha256"))
setsrc(cells[i], '''listed = L.listed_digests()   # Dryad's public file list for this version; a failed request stops the notebook
for f in FILES:
    d = L.sha256(f)
    print(f"{f:52s} sha256 {d}  {'matches' if listed.get(f) == d else 'DIFFERS FROM'} Dryad's list")
print(f"{sum(listed.get(f) == L.sha256(f) for f in FILES)} of {len(FILES)} files match; files in Dryad's list not read: {sorted(set(listed) - set(FILES))}")
print()
for f, book in B.items():
    for s, df in book.items():
        print(f"{short(f):42s} sheet {s!r:38s} {df.shape[0]:3d} rows x {df.shape[1]:2d} columns")
print("\\nMultiFiber_Readme.txt:", (L.DATA_DIR / "MultiFiber_Readme.txt").read_text().strip())
''')
j = find(lambda c: src(c).startswith("## Data check"))
setsrc(cells[j], src(cells[j]).replace("its SHA-256 (to compare with Dryad's file list)", "its SHA-256 compared with the digest in Dryad's public file list for the version"))

# 2. Chance estimate in the open-field cell.
i = bytag("finding-open-field-values-recur")
s = src(cells[i])
old = '''    lo, hi, step = vals.min(), vals.max(), 0.01
    n = len(vals)
    print(f"  values have 2 decimals over {lo:.2f} to {hi:.2f}: about {(hi - lo) / step:.0f} possible values; "
          f"by chance one would expect about {n * (n - 1) / 2 / ((hi - lo) / step):.2f} coinciding pairs")'''
assert old in s
new_ = '''    lo, hi, step = vals.min(), vals.max(), 0.01
    n = len(vals)
    print(f"  values have 2 decimals over {lo:.2f} to {hi:.2f}: about {(hi - lo) / step:.0f} possible values; "
          f"spread uniformly, chance would give about {n * (n - 1) / 2 / ((hi - lo) / step):.2f} coinciding pairs")
    # Chance under the observed (concentrated) distribution: P(two values fall on the same 0.01 step) = step * integral of f^2,
    # with f a Gaussian kernel density of the values themselves (Scott's bandwidth, and half of it for a more peaked f).
    # The repeated values are left in, which makes f more peaked and the estimate larger.
    grid = np.linspace(lo - (hi - lo) * 0.2, hi + (hi - lo) * 0.2, 20001)
    for bw in ["scott", 0.5]:
        kde = stats.gaussian_kde(vals.values) if bw == "scott" else stats.gaussian_kde(vals.values, bw_method=stats.gaussian_kde(vals.values).factor * bw)
        f2 = np.trapz(kde(grid) ** 2, grid)
        print(f"  under the values' own density ({'Scott bandwidth' if bw == 'scott' else 'half Scott bandwidth'}): about {n * (n - 1) / 2 * step * f2:.2f} coinciding pairs expected; "
              f"observed {int((rep * (rep - 1) / 2).sum())} coinciding pairs")'''
s = s.replace(old, new_)
s = "from scipy import stats\n\n" + s
setsrc(cells[i], s)

# 3. Listing of the parsed values for the panels the integrity findings are about, beside the raw sheets.
k = bytag("finding-photometry-derived-values")
listing = new("code", '''# The panels the integrity findings are about: each sheet as read (empty rows and columns dropped), then the values
# the loaders take from it, per group with the animal labels, so that the parsing can be checked against the sheet.
def raw(book, sheet):
    df = book[sheet].dropna(how="all").dropna(axis=1, how="all")
    print(f"--- {sheet}: sheet as read")
    print(df.to_string(na_rep=""))

for book, sheet, block in [(B1, "Figure 1K", 0), (B1, "Figure 1L", 0), (B2, "Figure 2H", 0), (B1s4, "Figure_1_Supplemental_4E", 0),
                           (B1s4, "Figure_1_Supplemental_4F", 0), (B2s1, "Figure 2_Supple_2E", 1), (B2s1, "Figure 2_Supple_2F", 1)]:
    raw(book, sheet)
    print(f"--- {sheet}: parsed (block {block})")
    for b in L.offon_sets(book[sheet])[block]:
        print(pd.DataFrame({"animal": b["animals"], "off": b["off"], "on": b["on"]}).set_index("animal").T.to_string(), f"   <- {b['title']}")
    print()
raw(B2, "Figure 2D")
print("--- Figure 2D: parsed (in row order)")
for k_, v in L.groups(B2["Figure 2D"]).items():
    print(f"  {k_}: {v.tolist()}")
raw(B2s2, "Figure 2_figure supplement_2")
print("--- Figure 2 supplement 2: parsed")
print(L.day_after(B2s2["Figure 2_figure supplement_2"]).to_string(index=False))
for book, sheet in [(B3, "Figure 3G"), (B3, "Figure 3I"), (B3s2, "Figure 3_figure supplement_2C")]:
    raw(book, sheet)
    print(f"--- {sheet}: parsed")
    print(L.chemo(book[sheet]).to_string(index=False))
for book, sheet in [(B4, "Figure_E2-I2"), (B5, "Figure 5_E2-I2")]:
    raw(book, sheet)
    print(f"--- {sheet}: parsed (female blocks)")
    for (beh, sex), d in L.photometry(book[sheet]).items():
        if sex == "Female":
            print(f"  {beh}:\\n" + d.to_string(index=False))
''', "parsing-listing")
cells.insert(k + 1, listing)

# 4. Figure 6: which design reproduces the printed F values; values that do not give the printed statistics.
i = find(lambda c: src(c).startswith("def ph(sheet, drug_name"))
fig6 = new("code", '''# The F values printed in the legends of Figure 6C to 6H and Figure 6 supplement 2 (treatment 1 = saline or CNO,
# treatment 2 = vehicle or drug, then the interaction), against the between-subjects ANOVA (A1) and the within-animal
# ANOVA with saline and CNO rows paired (A2) on the deposited values.
printed = {("6C", "Male"): (8.230, 4.926, 4.680), ("6C", "Female"): (5.632, 2.746, 4.320),
           ("6D", "Male"): (12.622, 4.993, 12.622), ("6D", "Female"): (10.820, 3.075, 5.437),
           ("6E", "Male"): (2.063, 0.759, 0.003), ("6E", "Female"): (0.144, 0.324, 0.227),
           ("6F", "Male"): (37.118, 3.094, 2.697), ("6F", "Female"): (36.168, 0.860, 1.554),
           ("6G", "Male"): (26.890, 0.124, 0.316), ("6G", "Female"): (13.991, 0.620, 0.071),
           ("6H", "Male"): (3.702, 0.415, 0.270), ("6H", "Female"): (1.506, 0.274, 1.305),
           ("S6-2A", "Male"): (1.266, 0.009, 0.126), ("S6-2A", "Female"): (1.292, 0.184, 0.165),
           ("S6-2B", "Male"): (0.964, 0.037, 0.329), ("S6-2B", "Female"): (0.121, 0.017, 0.238),
           ("S6-2C", "Male"): (0.272, 0.758, 0.017), ("S6-2C", "Female"): (0.026, 1.861, 1.904),
           ("S6-2D", "Male"): (0.794, 3.562, 0.075), ("S6-2D", "Female"): (6.695e-4, 0.453, 0.089)}
sheets6 = {"6C": (B6["Figure 6C"], "8-OH-DPAT"), "6D": (B6["Figure 6D"], "8-OH-DPAT"), "6E": (B6["Figure 6E"], "8-OH-DPAT"),
           "6F": (B6["Figure 6F"], "MDL 100907"), "6G": (B6["Figure 6G"], "MDL 100907"), "6H": (B6["Figure 6H"], "MDL 100907"),
           "S6-2A": (B6s2["Figure 6_figure supplement_2A"], "8-OH-DPAT"), "S6-2B": (B6s2["Figure 6_figure supplement_2B"], "8-OH-DPAT"),
           "S6-2C": (B6s2["Figure 6_figure supplement_2C"], "MDL 100907"), "S6-2D": (B6s2["Figure 6_figure supplement_2D"], "MDL 100907")}


def same(x, printed_value):
    """Equal to the printed value at its 3 decimals, or within 0.1 percent (the printed F can be rounded from either side)."""
    return abs(x - printed_value) <= max(0.0015, 0.001 * abs(printed_value))


rows6 = []
for (panel, sex), pr in printed.items():
    sheet, dn = sheets6[panel]
    d = L.drug(sheet, 0)
    s = d[(d.sex == sex) & d.drug.isin(["Vehicle", dn])]
    a1 = L.between_anova(s.value.values, s.drug.values, s.treatment.values)
    wide = [np.c_[s[(s.drug == g_) & (s.treatment == "Saline")].sort_values("row").value.values,
                  s[(s.drug == g_) & (s.treatment == "CNO")].sort_values("row").value.values] for g_ in ["Vehicle", dn]]
    a2 = L.mixed_anova(np.vstack(wide), np.array(["Vehicle"] * len(wide[0]) + [dn] * len(wide[1])))
    for eff, p_, f1, f2 in zip(["treatment 1", "treatment 2", "interaction"], pr, [a1["F_F2"], a1["F_F1"], a1["F_interaction"]],
                               [a2["F_within"], a2["F_group"], a2["F_interaction"]]):
        rows6.append({"panel": panel, "sex": sex, "effect": eff, "printed F": p_, "A1 F": round(f1, 4), "A1 same": same(f1, p_),
                      "A2 F": round(f2, 4), "A2 same": same(f2, p_)})
t6 = pd.DataFrame(rows6)
print(t6.to_string(index=False))
print(f"\\nprinted F values reproduced: A1 {int(t6['A1 same'].sum())} of {len(t6)}, A2 {int(t6['A2 same'].sum())} of {len(t6)}")
print("printed F values A1 does not reproduce:")
print(t6[~t6["A1 same"]][["panel", "sex", "effect", "printed F", "A1 F", "A2 F"]].to_string(index=False))
''', "finding-fig6-printed-mismatch")
md6 = new("markdown", '''The cell below compares every F value printed in the legends of Figure 6 and its supplement 2 with the two design readings. It shows which design the paper's F values come from (used for the claims of absence below), and the panels whose deposited values do not give the printed statistics.
''')
cells.insert(i + 1, md6)
cells.insert(i + 2, fig6)

# fig6fg: judge under both readings, as the criterion says.
i = bytag("claim:fig6fg-mdl-no-rescue")
s = src(cells[i])
old = 'verdict("fig6fg-mdl-no-rescue", "reproduced" if not [k for k in sig if " A2" not in k] else "not_reproduced")'
assert old in s
s = s.replace(old, '# Judged under both design readings (the criterion takes the readings of fig6cd); they give the same outcome.\nverdict("fig6fg-mdl-no-rescue", "reproduced" if not sig else "not_reproduced")')
setsrc(cells[i], s)

# fig6eh: reason for A1.
i = bytag("claim:fig6eh-pharmacology-control-behaviours")
s = src(cells[i])
old = "# A claim of absence is judged on the paper's test as printed: the between-subjects ANOVA whose df the legends give (A1); A2 is a variant.\n"
assert old in s
s = s.replace(old, "# The readings give different outcomes. A1 is the paper's computation: it reproduces the printed F values of 6E, 6H and\n"
              "# Figure 6 supplement 2A, 2C and 2D, and all but the female distance block of 2B (cell finding-fig6-printed-mismatch),\n"
              "# and its df are the printed df; A2 reproduces few of them. The claim is judged under A1; this rests on that choice.\n")
s = s.replace('print("tests with p < 0.05 per reading:", {k: len(v) for k, v in sig.items()})',
              'print("tests with p < 0.05 per reading:", {k: len(v) for k, v in sig.items()})\nfor panel in ["6E", "6H", "S6-2A", "S6-2B", "S6-2C", "S6-2D"]:\n'
              '    t_ = t6[t6.panel == panel]\n    print(f"  {panel}: printed F reproduced by A1 {int(t_[\'A1 same\'].sum())} of {len(t_)}, by A2 {int(t_[\'A2 same\'].sum())} of {len(t_)}")')
setsrc(cells[i], s)

# 5. Per-claim listing of the tested claims that rest on the anomalous panels.
i = find(lambda c: src(c).startswith("## Claims not tested"))
md = new("markdown", '''## Tested claims that rest on anomalous values

The integrity cells above (tags `finding-...`) show deposited values that cannot be independent measurements of the animals they are filed under. The statistics on them still match the printed ones, so a claim tested on such a panel can meet its criterion; its outcome then says that the deposit gives the paper's numbers, not that independent data support the claim. The cell below names, for each tested claim, the panels it uses that hold such values, as the integrity cells found them.
''')
code = new("code", '''anom = {}   # panel -> what the integrity cells found there, and the cell
ft = L.offon_sets(B2["Figure 2H"])[0]
if int((np.asarray(ft[2]["off"]) == np.asarray(ft[3]["off"])).sum()):
    anom["2H"] = "female mCherry and eNpHR3.0 columns share values (finding-fig2h-female-groups-shared)"
ff = L.offon_sets(B2s1["Figure 2_Supple_2F"])[1]
if int((np.asarray(ff[2]["off"]) == np.asarray(ff[3]["off"])).sum()):
    anom["S2-1F"] = "female mCherry and eNpHR3.0 distances share values (finding-fig2h-female-groups-shared)"
s22m = L.day_after(B2s2["Figure 2_figure supplement_2"])
s22m = s22m[(s22m.sex == "Male") & (s22m.day == "off")].sort_values("animal").allogrooming_time.values
if np.array_equal(s22m, L.groups(B2["Figure 2D"])["Female_Dio"][:len(s22m)]):
    anom["S2-2"] = "male 24 h allogrooming times are the female mCherry values of 2D (finding-fig2-s2-male-24h-is-female-control)"
for (kind, off, on), w in pairs.items():
    panels = sorted({x.split()[0] for x in w})
    for p_ in panels:
        anom.setdefault(p_, f"(OFF, ON) {kind} pairs shared with another animal (finding-open-field-values-recur)")
fig3name = {"Figure 3G": "3G", "Figure 3I": "3I", "Figure 3_figure supplement_2C": "S3-2C"}
for sh in dup.sheet.unique():
    anom[fig3name.get(sh, sh)] = "values shared by two animals (finding-fig3-values-shared)"
d_ap = (ap.after.values - sn.after.values)
if np.sum(np.isclose(d_ap, np.round(d_ap), atol=1e-6)) >= 4:
    anom["4 approaching (female)"] = "after values are the sniffing values plus a whole number (finding-photometry-derived-values)"
    anom["4 sniffing (female)"] = "the values the female approaching values are derived from (finding-photometry-derived-values)"
if np.sum(np.isclose(np.abs(sg4.after.values), np.abs(sg5.after.values))) >= 3:
    anom["4 selfgrooming (female)"] = "after values equal those of Figure 5 (finding-photometry-derived-values)"
    anom["5 selfgrooming (female)"] = "after values equal those of Figure 4 (finding-photometry-derived-values)"
d5 = ap5.after.values[4:6] - ap5.after.values[0:2]
if np.all(np.isclose(d5 * 10, np.round(d5 * 10), atol=1e-6)):
    anom["5 approaching (female)"] = "animals 5 and 6 differ from animals 1 and 2 by exact amounts (finding-photometry-derived-values)"

uses = {"fig1g-chr2-dr-no-allogrooming-change": ["1G"], "fig1h-enphr-dr-allogrooming-reduced": ["1G", "1H"],
        "fig1i-chr2-dr-no-sociability-change": ["1I"], "fig1j-enphr-dr-sociability-reduced": ["1J"],
        "fig1k-chr2-dr-no-open-field-change": ["1K"], "fig1l-enphr-dr-open-field-inconclusive": ["1L"],
        "figs1-4-chr2-dr-control-behaviours": ["S1-4A", "S1-4C", "S1-4E"], "figs1-4b-enphr-dr-chasing-reduced": ["S1-4A", "S1-4B"],
        "figs1-4d-enphr-dr-selfgrooming-unchanged": ["S1-4D", "S1-4F"], "figs1-5-dr-inhibition-not-lasting": ["S1-5"],
        "fig2c-chr2-acc-terminals-no-allogrooming-change": ["2C"], "figs2-1a-chr2-acc-terminals-chasing-selfgrooming": ["S2-1A", "S2-1C", "S2-1E"],
        "fig2d-enphr-acc-terminals-allogrooming-reduced": ["2C", "2D"], "figs2-1b-enphr-acc-terminals-chasing-reduced": ["S2-1B"],
        "figs2-1d-enphr-acc-terminals-control-behaviours": ["S2-1D", "2H", "S2-1F"], "fig2e-chr2-acc-terminals-female-sociability": ["2E"],
        "fig2f-enphr-acc-terminals-sociability-reduced": ["2F"], "fig2g-chr2-acc-terminals-no-open-field-change": ["2G"],
        "figs2-2-acc-inhibition-not-lasting": ["S2-2"], "fig3g-gi-cno-allogrooming-reduced": ["3G"], "fig3h-gi-cno-sociability-reduced": ["3H"],
        "fig3i-dreadd-open-field-inconclusive": ["3I"], "figs3-2-dreadd-control-behaviours": ["S3-2A", "S3-2B", "S3-2C"],
        "fig4e-dr-activity-allogrooming": ["4 allogrooming"], "fig4f-dr-activity-approaching": ["4 approaching (female)"],
        "fig4g-dr-activity-sniffing": ["4 sniffing (female)"], "fig4hi-dr-activity-not-selfgrooming-running": ["4 selfgrooming (female)", "4 running"],
        "fig4-gfp-controls-no-change": ["4 GFP"], "figs4-2-dr-activity-falls-before-end": ["S4-2"],
        "fig5e-acc-5ht-release-allogrooming": ["5 allogrooming"], "fig5f-acc-5ht-release-approaching": ["5 approaching (female)"],
        "fig5g-acc-5ht-release-sniffing": ["5 sniffing"], "fig5hi-acc-5ht-not-selfgrooming-running": ["5 selfgrooming (female)", "5 running"],
        "fig5-gfp-controls-no-change": ["5 GFP"], "figs5-1-acc-5ht-falls-before-end": ["S5-1"], "figs5-2-metergoline-blocks-sensor": ["S5-2"],
        "fig6cd-dpat-rescues-consolation-sociability": ["6C", "6D"], "figs6-1ab-dpat-reduces-cno-impact": ["S6-1A", "S6-1B"],
        "fig6fg-mdl-no-rescue": ["6F", "6G", "S6-1C", "S6-1D"], "fig6eh-pharmacology-control-behaviours": ["6E", "6H", "S6-2A", "S6-2B", "S6-2C", "S6-2D"]}
assert set(uses) == set(OUT), set(OUT) ^ set(uses)
print(f"panels holding values that cannot be independent measurements: {sorted(anom)}\\n")
n_flag = 0
for cid, panels in uses.items():
    hit = [p_ for p_ in panels if p_ in anom]
    n_flag += bool(hit)
    print(f"{cid:52s} {OUT[cid]:22s} " + ("; ".join(f"{p_}: {anom[p_]}" for p_ in hit) if hit else "no anomalous panel found"))
print(f"\\n{n_flag} of {len(uses)} tested claims use a panel with such values")
''', "integrity-by-claim")
cells.insert(i, md)
cells.insert(i + 1, code)

json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
print("ok")
PYEOF
python $TMPDIR/edit.py
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/li-2021; python - <<'E'
import json,re
nb=json.load(open('reproduce_li_2021.ipynb'))
start=[i for i,c in enumerate(nb['cells']) if 'finding-photometry-derived-values' in (c['metadata'].get('tags') or [])][0]
for i,c in enumerate(nb['cells'][start+1:],start+1):
    s=''.join(c['source'])
    if c['cell_type']!='code': continue
    for name in ['pairs','dup','ap','sn','sg4','sg5','ap5','t6','anom','rows6']:
        if re.search(rf'(^|[\s,(]){name}\s*(,[^=]*)?=(?!=)', s, re.M) or re.search(rf'for {name} in',s):
            print(i,name,(c['metadata'].get('tags')))
E
```

```
134 t6 ['finding-fig6-printed-mismatch']
134 rows6 ['finding-fig6-printed-mismatch']
148 anom ['integrity-by-claim']
```

**Agent**

Now a timing check and run of the entry.

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/li-2021 2>&1 | tail -30
```

```
Mon Dec 21 02:11:26 UTC 2026

distance: 250 values, 188 distinct; 43 values occur more than once (up to 5 times), 105 cells in all
  values have 2 decimals over 1026.93 to 4743.05: about 371612 possible values; spread uniformly, chance would give about 0.08 coinciding pairs
------------------

[31m---------------------------------------------------------------------------[39m
[31mAttributeError[39m                            Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[7][39m[32m, line 38[39m
[32m     34[39m     [38;5;66;03m# The repeated values are left in, which makes f more peaked and the estimate larger.[39;00m
[32m     35[39m     grid = np.linspace(lo - (hi - lo) * [32m0.2[39m, hi + (hi - lo) * [32m0.2[39m, [32m20001[39m)
[32m     36[39m     [38;5;28;01mfor[39;00m bw [38;5;28;01min[39;00m [[33m"scott"[39m, [32m0.5[39m]:
[32m     37[39m         kde = stats.gaussian_kde(vals.values) [38;5;28;01mif[39;00m bw == [33m"scott"[39m [38;5;28;01melse[39;00m stats.gaussian_kde(vals.values, bw_method=stats.gaussian_kde(vals.values).factor * bw)
[32m---> [39m[32m38[39m         f2 = np.trapz(kde(grid) ** [32m2[39m, grid)
[32m     39[39m         print(f"  under the values' own density ({'Scott bandwidth' if bw == 'scott' else 'half Scott bandwidth'}): about {n * (n - 1) / 2 * step * f2:.2f} coinciding pairs expected; "
[32m     40[39m               f"observed {int((rep * (rep - [32m1[39m) / [32m2[39m).sum())} coinciding pairs")

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/li-2021/.venv/lib/python3.13/site-packages/numpy/__init__.py:769[39m, in [36m__getattr__[39m[34m(attr)[39m
[32m    762[39m [38;5;28;01mif[39;00m attr [38;5;129;01min[39;00m __expired_attributes__:
[32m    763[39m     [38;5;28;01mraise[39;00m [38;5;167;01mAttributeError[39;00m(
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/np\.trapz(/np.trapezoid(/' entries/li-2021/reproduce_li_2021.ipynb && python tools/entry.py all entries/li-2021 2>&1 | tail -30
```

```
Installed kernelspec registry-li-2021 in executed/li-2021/.venv/share/jupyter/kernels/registry-li-2021
0 error(s)
pass  reproduce_li_2021.ipynb  (11 s)
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/li-2021/reproduce_li_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    t=(c['metadata'].get('tags') or [])
    if any(x in t for x in ['sanity','finding-open-field-values-recur','finding-fig6-printed-mismatch','integrity-by-claim','claim:fig6eh-pharmacology-control-behaviours','claim:fig6fg-mdl-no-rescue']) and (t!=['sanity'] or i<5):
        print('===',i,t)
        for o in c.get('outputs',[]): 
            txt=''.join(o.get('text','')) or str(o.get('data',{}).get('text/plain',''))
            print(txt[-4500:] if 'fig6eh' in str(t) else txt[:6000])
E
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef4364ab-08a4-46eb-8fec-30621d3bcf9f/tool-results/bfkwdzalw.txt

Preview (first 2KB):
=== 3 ['sanity']
Figure_1_figure_supplement_4_source_data_1.xls       sha256 0d79e63c9e90b65287f01abb0ace99fe12c28163f01fbe1bb5baa022ba81550f  matches Dryad's list
Figure_1_figure_supplement_5_source_data_1.xls       sha256 6991c4d51b51768f6eaecd359d88cd517bd63dbfb0ec5fdcb7b617cd0b0d10de  matches Dryad's list
Figure_1_source_data_1.xls                           sha256 abc1d388640504741719f744571ee9281e4d380808faa808135e1e4bab19017a  matches Dryad's list
Figure_2_figure_supplement_1_source_data_1.xls       sha256 54cefe601e00d1479824778d7e6cf26c16ebf0263058b17523c82c8037092bd4  matches Dryad's list
Figure_2_figure_supplement_2_source_data_1.xlsx      sha256 2e72f2ad703562862abef77f32733a6edc4f0f3447001ad34a3fbcd57415eaed  matches Dryad's list
Figure_2_source_data_1.xls                           sha256 788af6663153600f500229f5333d3c065fdda3e072cd30e3b7254d9d8a00bb68  matches Dryad's list
Figure_3_figure_supplement_2_source_data_1.xls       sha256 80e1709085f5a576a17c20e92a23e603456c33dbbc77bb40e1272ae448a9bc70  matches Dryad's list
Figure_3_source_data_1.xls                           sha256 0ac5c399c01cbbba2845325ff2f953a8fca905bbdb8ec096405013721d809585  matches Dryad's list
Figure_4_figure_supplement_2_source_data_1.xls       sha256 0c317ef985189776da7b96bb1fc000794060c39006f56cfeceedf55d044dc631  matches Dryad's list
Figure_4_source_data_1.xls                           sha256 7abfef9d1c4a0010d8ca6a32797d3adbf4a916395509cf7f8f9e2f59d1d5de10  matches Dryad's list
Figure_5_figure_supplement_1_source_data_1.xls       sha256 10cb4e681b68f7173d9b12def14e203d7a1ce77a2ff4f99700f1888e0ae976a9  matches Dryad's list
Figure_5_figure_supplement_2_source_data_1.xls       sha256 1358af052e720138368f7ccee44a9c3a87a76c8a1afec38a0b3f95ff3000dd03  matche
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 15,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef4364ab-08a4-46eb-8fec-30621d3bcf9f/tool-results/bfkwdzalw.txt | grep -v "^\s*$" | grep -v "^  \(allo\|soci\|8-OH\|MDL\|   means\)" | head -200
```

```
Figure_6_figure_supplement_1_source_data_1.xls       sha256 7732a720991d08a2fd3381cc939f3dc3f8684cddca8c5fd0eeaad66482e03502  matches Dryad's list
Figure_6_figure_supplement_2_source_data_1.xls       sha256 7dafff000daad121677dda379b2bc182f60900058be9ea5f5704e6af82b2a2e0  matches Dryad's list
Figure_6_source_data_1.xls                           sha256 1a9cc2bd8a7d771c6e71d87fa7a340e87d44b9d3f224cd2aae7ce9f02ec11d0b  matches Dryad's list
MultiFiber_Readme.txt                                sha256 3dcb4daffb3aa259f72c6b6094686b6255add99a1b1ee448ec612343f011dc4b  matches Dryad's list
17 of 17 files match; files in Dryad's list not read: []
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_4A'              10 rows x  6 columns
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_4B'              10 rows x  6 columns
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_4C'              11 rows x  6 columns
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_4D'              14 rows x  7 columns
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_4E'              11 rows x 16 columns
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_4F'              11 rows x 16 columns
Figure_1_figure_supplement_4               sheet 'Figure_1_Supplemental_5'               45 rows x  7 columns
Figure_1_figure_supplement_5               sheet 'Figure_1_Supplemental_5'               46 rows x  7 columns
Figure_1                                   sheet 'Figure 1G'                             10 rows x  5 columns
Figure_1                                   sheet 'Figure 1H'                             10 rows x  5 columns
Figure_1                                   sheet 'Figure 1I'                             10 rows x 15 columns
Figure_1                                   sheet 'Figure 1J'                             10 rows x 15 columns
Figure_1                           
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/li-2021/reproduce_li_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    t=(c['metadata'].get('tags') or [])
    if 'integrity-by-claim' in t or 'parsing-listing' in t or 'summary-table' in t:
        print('===',i,t)
        for o in c.get('outputs',[]):
            txt=''.join(o.get('text','')) or str(o)
            print(txt[:3000] if 'parsing' in str(t) else txt)
E
```

```
=== 13 ['parsing-listing']
--- Figure 1K: sheet as read
                                   1      2      3                                    5      6      7                                     9      10     11                                     13     14     15
0  Male_Dio_Central Area Time Percent                Male_ChR2_Central Area Time Percent                Female_Dio_Central Area Time_Percent                Female_ChR2_Central Area Time_Percent              
1                             Animals    OFF     ON                              Animals    OFF     ON                               Animals    OFF     ON                                Animals    OFF     ON
2                                  1#  13.28  10.23                                   1#  12.75  10.49                                    1#  11.59  12.18                                     1#   18.2  15.21
3                                  2#   19.5   13.3                                   2#  11.93   7.15                                    2#  18.81  16.62                                     2#   22.8  19.23
4                                  3#   6.74  17.66                                   3#  19.53   8.42                                    3#   7.47  15.35                                     3#  27.85  24.85
5                                  4#  14.34  18.19                                   4#  14.37  12.39                                    4#  14.08  17.13                                     4#  19.15  13.75
6                                  5#  11.05   9.11                                   5#  12.65  14.26                                    5#  17.06  23.08                                     5#   6.09   7.78
7                                  6#  21.44  27.99                                   6#  21.55  17.26                                    6#  12.02  13.11                                     6#  27.73  25.52
8                                  7#  19.57  23.14                     
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
import json
P = "entries/li-2021/reproduce_li_2021.ipynb"
nb = json.load(open(P)); cells = nb["cells"]
def src(c): return "".join(c["source"])
def setsrc(c, s): c["source"] = s.splitlines(keepends=True)
def one(prefix):
    m = [c for c in cells if src(c).startswith(prefix)]
    assert len(m) == 1, (prefix, len(m)); return m[0]
def app(prefix, text):
    c = one(prefix); setsrc(c, src(c).rstrip("\n") + " " + text + "\n")
def rep(prefix, old, new):
    c = one(prefix); s = src(c); assert old in s, (prefix, old); setsrc(c, s.replace(old, new))

FLAG = "so this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`)."
app("**Result: reproduced.** No light effect or interaction in either sex: males light p = 0.384",
    "Four centre-time (OFF, ON) pairs of this panel are each held by two animals, here or in Figure 1L (cell `finding-open-field-values-recur`), " + FLAG)
app("**Result: reproduced.** Light (p = 0.298 and 0.44)",
    "Two male eNpHR3.0 centre-time (OFF, ON) pairs are those of Figure 1K animals (cell `finding-open-field-values-recur`), " + FLAG)
app("**Result: reproduced.** None of the tests reaches p < 0.05: chasing p = 0.826",
    "Several (OFF, ON) distance pairs of Figure 1 supplement 4E are held by other animals of this and other experiments (cell `finding-open-field-values-recur`), " + FLAG)
app("**Result: reproduced.** Selfgrooming does not differ (t = -0.470",
    "One male eNpHR3.0 distance pair of Figure 1 supplement 4F is that of a female mCherry animal of 4E (cell `finding-open-field-values-recur`), " + FLAG)
app("**Result: not reproduced.** Female ChR2 animals chase more",
    "Two female ChR2 distance pairs of Figure 2 supplement 1E are those of male mCherry animals of Figure 1 supplement 4E (cell `finding-open-field-values-recur`); the distance tests do not decide the outcome.")
app("**Result: reproduced.** Selfgrooming p = 0.668 and 0.524", "So this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`).")
app("**Result: reproduced.** All eight one-tailed tests are significant (every p below 1e-04)", "So for that test this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`).")
app("**Result: reproduced.** Interaction F(2, 19) = 8.433",
    "Two Figure 3G values are each held by two animals (cell `finding-fig3-values-shared`), " + FLAG)
app("**Result: reproduced.** No treatment effect (males F(1, 19) = 4.305",
    "Three Figure 3I values are each held by two animals, male and female (cell `finding-fig3-values-shared`), " + FLAG)
rep("**Result: reproduced.** No treatment effect, interaction or within-group Tukey test reaches p < 0.05 for chasing",
    "read here as numbers.", "read here as numbers. Three distance values are each held by a male and a female animal (cell `finding-fig3-values-shared`), " + FLAG)
app("**Result: reproduced.** t(5) = -19.871", "So this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`).")
app("**Result: reproduced.** Females t(5) = -3.698",
    "The female approaching values are these sniffing values plus whole numbers for four animals (cell `finding-photometry-derived-values`); which block is the copy cannot be told, so the female result may rest on edited values.")
app("**Result: reproduced.** None of the four tests is significant: selfgrooming p = 0.35",
    "Three of the six female selfgrooming values after onset equal those of the different animals of Figure 5 (cell `finding-photometry-derived-values`), " + FLAG)
app("**Result: reproduced.** t(5) = -10.551", "So for females this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`).")
app("**Result: reproduced.** None of the four tests is significant (selfgrooming p = 0.838", "So this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`).")

app("**Result: partially reproduced.** Under the between-subjects reading (A1",
    "The male Figure 6D values do not give any of the printed male F values (drug F 2.47 against 4.993, treatment F 16.30 against 12.622, interaction 8.12 against 12.622; cell `finding-fig6-printed-mismatch`), so the outcome reflects a real difference between the deposited and the printed male values, whichever of the two printed 12.622 is right.")
rep("**Result: reproduced.** Under the paper's test (A1)", "Under the paper's test (A1)", "Under the paper's test (A1, which reproduces 52 of the 60 F values printed for Figure 6 and its supplement 2, against 2 for A2; cell `finding-fig6-printed-mismatch`)")
app("**Result: reproduced.** Under the paper's test (A1",
    "The outcome rests on taking A1 as the paper's test. The Figure 6 supplement 2B female distance values do not give the printed F values (0.272, 0.007 and 0.059 against 0.121, 0.017 and 0.238); none is near significance either way.")
rep("**Result: reproduced.** No interaction is significant under A1", "No interaction is significant under A1", "Under both design readings, as the criterion asks, no interaction is significant: under A1")

rep("# Reproducing Li et al. (2021)", "the notebook reads them in place and prints each file's digest\nbelow.",
    "the notebook reads them in place, and below compares each file's digest with Dryad's public file list.")

s0 = one("## Summary")
s = src(s0)
old = "where about 0.08 coincidences are expected by chance,"
assert old in s
s = s.replace(old, "where about 0.1 coinciding pairs are expected by chance (88 are found), centre times show 73 coinciding pairs where the values' own distribution gives about 15,")
old = "- Smaller problems:"
assert old in s
s = s.replace(old, "- In Figure 6, the male values of 6C and 6D and the female distances of Figure 6 supplement 2B do not give the printed\n  F values (the 6D male values give none of them), while the between-subjects ANOVA reproduces the other 52 of the 60\n  printed F values exactly.\n" + old)
s = s.rstrip("\n") + "\n\n15 of the 40 tested claims use a panel with such values (cell `integrity-by-claim`). For these an outcome of\nreproduced says that the deposit gives the paper's statistics; it does not show that independent measurements\nsupport the claim.\n"
setsrc(s0, s)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
print("ok")
PYEOF
python $TMPDIR/edit2.py
```

```
ok
```

**Agent calls Bash**

```bash
cd  git diff --stat; date -u
```

```
entries/li-2021/li2021.py               |  11 ++
 entries/li-2021/reproduce_li_2021.ipynb | 268 ++++++++++++++++++++++++++++----
 2 files changed, 251 insertions(+), 28 deletions(-)
Mon Dec 21 02:13:02 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "questions/li-2021.yaml",
 "content": "# Questions from attempt li-2021-01 (author revision after verifier round 1, 2026-12-21) about the\n# claims file claims/li-2021.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported. The attempt applied the criteria as written.\ndataset: dryad:8931zcrq7\npaper: doi:10.7554/elife.67638\nquestions:\n- claim: fig6cd-dpat-rescues-consolation-sociability\n  asked: 2026-12-21\n  question: The Figure 6D legend prints the same value, F(1,16) = 12.622, p = 0.003, for the male\n    treatment 1 effect and for the male treatment 1 x treatment 2 interaction, with different BF\n    (3.750 and 10.906). The claims file takes 12.622 as the expected male sociability interaction F\n    with a tolerance of 1.262 and does not note that one of the two may be a copy, as it does for\n    similar repeats elsewhere (for example the running statistics of Figure 4I). Should the expected\n    value carry that caveat, or be dropped from the tolerance check for this one test?\n  passage: Figure 6 legend, panel D, \"male - treatment 1 - F (1,16) = 12.622, p = 0.003, BF (incl) =\n    3.750 ... treatment 1 x treatment 2 - F (1,16) = 12.622, p = 0.003, BF (incl) = 10.906\".\n  why: The male sociability interaction F on the deposited values is 8.12 under A1 and 7.44 under\n    A2, outside the tolerance, and is the only reason the claim is partially reproduced under A1.\n    The deposited male 6D values also give none of the other printed male F values (drug 2.47\n    against 4.993, treatment 16.30 against 12.622) and a post hoc p of 0.335 against 0.788, so\n    the outcome would stay partial on those grounds only if the criterion counted them; as written\n    it counts only the interaction F.\n"
}
```

```
File created successfully at: questions/li-2021.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "questions/li-2021.yaml",
 "old_string": "    A2, outside the tolerance, and is the only reason the claim is partially reproduced under A1.\n    The deposited male 6D values also give none of the other printed male F values (drug 2.47\n    against 4.993, treatment 16.30 against 12.622) and a post hoc p of 0.335 against 0.788, so\n    the outcome would stay partial on those grounds only if the criterion counted them; as written\n    it counts only the interaction F.",
 "new_string": "    A2, outside the tolerance, and is the only reason the claim is partially reproduced under A1.\n    Without that expected value the claim would be reproduced under A1. The deposited male 6D\n    values also give none of the other printed male F values (drug 2.47 against 4.993, treatment\n    16.30 against 12.622) and a post hoc p of 0.335 against 0.788, which the criterion does not\n    count."
}
```

```
The file questions/li-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -n -i "cop\|repeat\|same value\|misprint" claims/li-2021.yaml | head -20
```

```
72:# 1L, 2E to 2H). Per sex, two-way repeated measures ANOVA, group (opsin, mCherry; between) by
81:# CG, chemogenetics (Figure 3 legend; Methods, Data analysis). Per sex, two-way repeated measures
222:    test: two-way repeated measures ANOVA
227:    test: two-way repeated measures ANOVA
242:    test: two-way repeated measures ANOVA
255:    test: two-way repeated measures ANOVA
286:    test: two-way repeated measures ANOVA
291:    test: two-way repeated measures ANOVA
304:    test: two-way repeated measures ANOVA
312:    test: two-way repeated measures ANOVA
320:    values in the legend repeat the male ones and are not used.
346:    test: two-way repeated measures ANOVA
350:    test: two-way repeated measures ANOVA
381:    Bayes factor of 53961, so they are taken as a copy error and not used as expected values.
401:    test: two-way repeated measures ANOVA
405:    test: two-way repeated measures ANOVA
530:    test: two-way repeated measures ANOVA
534:    test: two-way repeated measures ANOVA
617:    test: two-way repeated measures ANOVA
624:    test: two-way repeated measures ANOVA
```

**Agent calls Bash**

```bash
cd  sed -n 316,321p claims/li-2021.yaml; sed -n 377,382p claims/li-2021.yaml
```

```
criterion: A claim of absence, judged on procedure RM per sex. Reproduced when the light effect,
    the interaction and the Tukey eNpHR off against on test all have p >= 0.05 in both sexes; not
    reproduced when any has p < 0.05. The male group main effect (printed p = 0.026) is a
    difference between groups regardless of light and is reported, not judged. The female Tukey
    values in the legend repeat the male ones and are not used.
- id: figs1-4-chr2-dr-control-behaviours
    tolerance: 0.809
  criterion: Procedure IT per sex, against mCherry control (reading G1) and against ChR2 (G2),
    one-tailed as the legend states and two-tailed. The printed female t and p are those of the
    female selfgrooming panel (Figure 1 figure supplement 4C) and disagree with the printed female
    Bayes factor of 53961, so they are taken as a copy error and not used as expected values.
    Reproduced when males show less chasing with p < 0.05 and t within tolerance, and females show
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='questions/li-2021.yaml'
s=open(p).read()
s=s.replace("similar repeats elsewhere (for example the running statistics of Figure 4I). Should","similar repeats elsewhere (the female Tukey values of Figure 1L and the female t of Figure 1\n    supplement 4B). Should")
open(p,'w').write(s)
E
grep -n "similar" -A2 questions/li-2021.yaml
```

```
13:    similar repeats elsewhere (the female Tukey values of Figure 1L and the female t of Figure 1
14-    supplement 4B). Should the expected
15-    value carry that caveat, or be dropped from the tolerance check for this one test?
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='questions/li-2021.yaml'
s=open(p).read()
s=s.replace('''  passage: Figure 6 legend, panel D, "male - treatment 1 - F (1,16) = 12.622, p = 0.003, BF (incl) =
    3.750 ... treatment 1 x treatment 2 - F (1,16) = 12.622, p = 0.003, BF (incl) = 10.906".''','''  passage: Figure 6 legend, panel D, male, where treatment 1 is printed as F (1,16) = 12.622, p =
    0.003, BF (incl) = 3.750 and treatment 1 x treatment 2 as F (1,16) = 12.622, p = 0.003, BF
    (incl) = 10.906.''')
s=s.replace("supplement 4B). Should the expected\n    value carry","supplement 4B). Should the expected value carry")
open(p,'w').write(s)
import yaml; print(yaml.safe_load(open(p))['questions'][0]['passage'])
E
```

```
Figure 6 legend, panel D, male, where treatment 1 is printed as F (1,16) = 12.622, p = 0.003, BF (incl) = 3.750 and treatment 1 x treatment 2 as F (1,16) = 12.622, p = 0.003, BF (incl) = 10.906.
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
s=open('attempts/li-2021-01.yaml').read()
d=yaml.safe_load(s)
for w in [100,105,110]:
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    print(w, o==s, sum(a!=b for a,b in zip(o.splitlines(),s.splitlines())))
E
```

```
100 True 0
105 False 592
110 False 604
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'PYEOF'
import yaml
P = "attempts/li-2021-01.yaml"
d = yaml.safe_load(open(P))
O = {o["claim"]: o for o in d["outcomes"]}
FLAG = ("So this outcome shows that the deposit gives the printed statistics, not that independent measurements "
        "support the claim (cell integrity-by-claim).")
def add(cid, text):
    O[cid]["notes"] = O[cid]["notes"].rstrip() + " " + text

add("fig1k-chr2-dr-no-open-field-change", FLAG)
add("fig1l-enphr-dr-open-field-inconclusive", "Two male eNpHR3.0 centre-time (OFF, ON) pairs are those of Figure 1K "
    "animals (cell finding-open-field-values-recur). " + FLAG)
add("figs1-4-chr2-dr-control-behaviours", FLAG)
add("figs1-4d-enphr-dr-selfgrooming-unchanged", "One male eNpHR3.0 distance pair of Figure 1 supplement 4F is that of a "
    "female mCherry animal of 4E (cell finding-open-field-values-recur). " + FLAG)
add("figs2-1a-chr2-acc-terminals-chasing-selfgrooming", "Two female ChR2 distance pairs of Figure 2 supplement 1E are those "
    "of male mCherry animals of Figure 1 supplement 4E (cell finding-open-field-values-recur); the distance tests do not "
    "decide the outcome.")
add("figs2-1d-enphr-acc-terminals-control-behaviours", FLAG)
add("figs2-2-acc-inhibition-not-lasting", "For that test this outcome shows that the deposit gives the printed statistics, "
    "not that independent measurements support the claim (cell integrity-by-claim).")
add("fig3g-gi-cno-allogrooming-reduced", "Two Figure 3G values are each held by two animals (cell finding-fig3-values-shared). " + FLAG)
add("fig3i-dreadd-open-field-inconclusive", FLAG)
add("figs3-2-dreadd-control-behaviours", "Three distance values of Figure 3 supplement 2C are each held by a male and a female "
    "animal (cell finding-fig3-values-shared). " + FLAG)
add("fig4f-dr-activity-approaching", FLAG)
add("fig4g-dr-activity-sniffing", "The female approaching values are these sniffing values plus whole numbers for four "
    "animals (cell finding-photometry-derived-values); which block is the copy cannot be told, so the female result may rest "
    "on edited values.")
add("fig4hi-dr-activity-not-selfgrooming-running", "Three of the six female selfgrooming values after onset equal those of "
    "the different animals of Figure 5 (cell finding-photometry-derived-values). " + FLAG)
add("fig5f-acc-5ht-release-approaching", "For females this outcome shows that the deposit gives the printed statistics, not "
    "that independent measurements support the claim (cell integrity-by-claim).")
add("fig5hi-acc-5ht-not-selfgrooming-running", FLAG)

o = O["figs5-2-metergoline-blocks-sensor"]
o["deviations"].append("The criterion defines partial reproduction only as the pattern holding with an F outside tolerance; "
                       "recording the case where the interaction and the vehicle-after contrasts hold but two of the other "
                       "three cells differ as partial is this attempt's rule.")
o["assumed"] = True

o = O["fig6cd-dpat-rescues-consolation-sociability"]
add("fig6cd-dpat-rescues-consolation-sociability", "The male Figure 6D values give none of the printed male F values (drug "
    "2.47 against 4.993, treatment 16.30 against 12.622, interaction 8.12 against 12.622; cell finding-fig6-printed-mismatch), "
    "so the partial outcome reflects a difference between the deposited and the printed male values whichever printed 12.622 "
    "is right. Whether 12.622 should be the expected interaction F is asked in questions/li-2021.yaml.")

o = O["fig6fg-mdl-no-rescue"]
o["deviations"] = ["Judged under both design readings, as the criterion asks; neither interaction reading nor any difference "
                   "test reaches p < 0.05."]

o = O["fig6eh-pharmacology-control-behaviours"]
add("fig6eh-pharmacology-control-behaviours", "A1 reproduces 52 of the 60 F values printed for Figure 6 and its supplement 2, "
    "all those of 6E, 6H and supplement 2A, 2C and 2D among them, and A2 reproduces 2 (cell finding-fig6-printed-mismatch). "
    "The female distance values of supplement 2B give F = 0.272, 0.007 and 0.059 against the printed 0.121, 0.017 and 0.238, "
    "none near significance.")
o["deviations"] = ["The criterion lists readings A1 and A2, which give different outcomes here. The claim is judged under A1, "
                   "the between-subjects two-way ANOVA, because it reproduces the printed F values exactly (52 of 60 in Figure "
                   "6 and supplement 2, against 2 for A2) and its df are the printed df; under A2 alone the outcome would be "
                   "not reproduced (MDL 100907 male centre-time treatment p = 0.0443)."]
o["assumed"] = True

F = d["findings"]
f3 = F[2]
assert f3["output"] == "finding-open-field-values-recur"
old = "where about 0.08 coincidences are expected\n    by chance,".replace("\n    ", " ")
assert "where about 0.08 coincidences are expected by chance," in f3["statement"], f3["statement"]
f3["statement"] = f3["statement"].replace("where about 0.08 coincidences are expected by chance,",
    "where about 0.1 coinciding pairs are expected by chance under the values' own distribution (88 are found); centre "
    "times show 73 coinciding pairs where that distribution gives about 15;")
F.append({"kind": "other", "about": "data", "severity": "minor", "notebook": "reproduce_li_2021.ipynb",
          "output": "finding-fig6-printed-mismatch",
          "statement": "In Figure 6 the deposited values of three panels do not give the statistics the legends print, while the "
                       "between-subjects two-way ANOVA reproduces the other 52 of the 60 printed F values exactly. The male values "
                       "of Figure 6D give none of the printed male F values (drug 2.47 against 4.993, treatment 16.30 against "
                       "12.622, interaction 8.12 against 12.622) and a Veh + Saline against 8-OH-DPAT + CNO post hoc p of 0.335 "
                       "against 0.788; the male values of Figure 6C give treatment F = 8.40 and interaction F = 4.79 against "
                       "8.230 and 4.680; and the female distances of Figure 6 supplement 2B give F = 0.272, 0.007 and 0.059 "
                       "against 0.121, 0.017 and 0.238. The deposited values may differ from those the paper analysed."})
yaml.safe_dump(d, open(P, "w"), sort_keys=False, width=100, allow_unicode=True)
print("ok")
PYEOF
python $TMPDIR/rec.py
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'PYEOF'
import yaml
P = "attempts/li-2021-01.yaml"
d = yaml.safe_load(open(P))
FL = ("Added the cell integrity-by-claim, which names for each tested claim the panels it uses that hold anomalous values, "
      "and a sentence in the notebook result and the record notes saying that the outcome shows the deposit gives the printed "
      "statistics, not that independent measurements support the claim. Outcome unchanged.")
R = [
 ("figs1-1-ctb-dr-acc-projection", "blocked", "The deposit has no images or counts (cell 15). I confirmed this on Dryad: 17 files, all per-figure behaviour or photometry workbooks plus one readme.", "No change."),
 ("figs1-2-opsin-expression-specificity", "blocked", "No colocalisation counts anywhere in the deposit, so no part can be tested.", "No change."),
 ("fig1ef-light-responses", "blocked", "No slice recordings in the deposit.", "No change."),
 ("fig1g-chr2-dr-no-allogrooming-change", "reproduced", "t(14) = -0.340, p = 0.739 and t = 0.279, p = 0.785; both p >= 0.05.", "No change."),
 ("fig1h-enphr-dr-allogrooming-reduced", "reproduced", "Reading G1, t = 7.293 and 6.327, exactly as printed, both p < 1e-4.", "No change."),
 ("fig1i-chr2-dr-no-sociability-change", "reproduced", "Interaction F = 0.246 and 0.233 (as printed); light effect p = 0.48 and 0.68.", "No change."),
 ("fig1j-enphr-dr-sociability-reduced", "reproduced", "Interaction F = 22.959 and 33.771 (exact). eNpHR on < off with Tukey p < 1e-4; mCherry Tukey p = 0.981 and 0.879 (exact).", "No change."),
 ("fig1k-chr2-dr-no-open-field-change", "reproduced", "All light and interaction p >= 0.155. The open-field (OFF, ON) pairs are shared between different animals across experiments (problem 1).", FL),
 ("fig1l-enphr-dr-open-field-inconclusive", "reproduced", "All light and interaction p >= 0.087; male eNpHR Tukey p = 0.785 (exact). Affected by the shared (OFF, ON) pairs (problem 1).", FL),
 ("figs1-4-chr2-dr-control-behaviours", "reproduced", "None of the six tests or two light effects has p < 0.05. Affected by the shared (OFF, ON) pairs in S1-4E (problem 1).", FL),
 ("figs1-4b-enphr-dr-chasing-reduced", "reproduced", "G1, male t = 8.086 (exact). Female t = 9.022, p < 1e-6, which fits the printed BF of 53961 and not the printed t of -1.092.", "No change."),
 ("figs1-4d-enphr-dr-selfgrooming-unchanged", "reproduced", "No test has p < 0.05. Affected by the shared (OFF, ON) pairs (problem 1).", FL),
 ("figs1-5-dr-inhibition-not-lasting", "reproduced", "All 8 tests significant; all 6 expected t within tolerance (e.g. -11.702 against -11.707).", "No change."),
 ("fig2c-chr2-acc-terminals-no-allogrooming-change", "reproduced", "p = 0.992 and 0.539.", "No change."),
 ("figs2-1a-chr2-acc-terminals-chasing-selfgrooming", "not_reproduced", "Female chasing t(14) = 2.458, p = 0.0276, as the paper itself printed. The claims file says in advance that this absence claim then fails. Affected by the shared (OFF, ON) pairs in S2-1E (problem 1).", FL.replace("Outcome unchanged.", "The distance tests do not decide this outcome. Outcome unchanged.")),
 ("fig2d-enphr-acc-terminals-allogrooming-reduced", "reproduced", "G1, t = 8.441 and 12.174.", "No change."),
 ("figs2-1b-enphr-acc-terminals-chasing-reduced", "reproduced", "t = 14.635 and 9.384 (exact).", "No change."),
 ("figs2-1d-enphr-acc-terminals-control-behaviours", "reproduced", "No judged test has p < 0.05; male centre-time Tukey p = 0.086 (exact). The female data are compromised (problem 1).", FL),
 ("fig2e-chr2-acc-terminals-female-sociability", "reproduced", "Female interaction F = 6.297, p = 0.025; ChR2 Tukey p = 0.033 (pooled); mCherry p = 0.975. Male interaction F = 3.556, p = 0.080.", "No change."),
 ("fig2f-enphr-acc-terminals-sociability-reduced", "reproduced", "F = 10.843 and 65.062 (exact); eNpHR Tukey significant; mCherry not.", "No change."),
 ("fig2g-chr2-acc-terminals-no-open-field-change", "reproduced", "All p >= 0.37.", "No change."),
 ("figs2-2-acc-inhibition-not-lasting", "reproduced", "All 8 significant; 5 expected t within tolerance. The male 24 h data are compromised (problem 1).", FL),
 ("figs3-1-dreadd-expression-specificity", "blocked", "No counts in the deposit.", "No change."),
 ("fig3d-gq-cno-increases-firing", "blocked", "No recordings.", "No change."),
 ("fig3f-gi-cno-reduces-excitability", "blocked", "The Figure 3 workbook has only sheets 3G, 3H and 3I; no rheobase or spike-count values.", "No change."),
 ("fig3g-gi-cno-allogrooming-reduced", "reproduced", "Interaction F(2, 19) = 8.433 and F(2, 20) = 10.778 (exact). Gi Tukey p = 0.0019 and 0.0007; Gq and Dio p >= 0.97. Figure 3 values with 9 to 10 significant digits are shared between animals (problem 1).", FL),
 ("fig3h-gi-cno-sociability-reduced", "reproduced", "F = 2.990 and 8.923 (exact). Gi Tukey p = 0.046 and 0.0008; Gq and Dio p >= 0.31.", "No change."),
 ("fig3i-dreadd-open-field-inconclusive", "reproduced", "No judged p < 0.05; male treatment p = 0.052. Figure 3 values are shared between animals (problem 1).", FL),
 ("figs3-2-dreadd-control-behaviours", "reproduced", "No judged p < 0.05. Figure 3 values are shared between animals (problem 1).", FL),
 ("figs4-1-gcamp-specificity", "blocked", "No counts in the deposit.", "No change."),
 ("fig4e-dr-activity-allogrooming", "reproduced", "t = -5.967 and -7.420 (exact).", "No change."),
 ("fig4f-dr-activity-approaching", "reproduced", "t = -19.871 and -8.448 (exact). The female values are compromised (problem 1).", FL),
 ("fig4g-dr-activity-sniffing", "reproduced", "Male p = 0.0109 (printed 0.011); female t = -3.698, within tolerance.", "The integrity-by-claim cell also flags this claim, since the female approaching values are the female sniffing values plus whole numbers and which block is the copy cannot be told; a sentence saying so was added. Outcome unchanged."),
 ("fig4hi-dr-activity-not-selfgrooming-running", "reproduced", "All four p >= 0.35. Fig 5 female selfgrooming repeats Fig 4 female selfgrooming, with sign flips and shifted digits (problem 1).", FL),
 ("fig4-gfp-controls-no-change", "reproduced", "All ten p >= 0.14.", "No change."),
 ("figs4-2-dr-activity-falls-before-end", "reproduced", "Four t exact; sniffing not significant under both tail readings.", "No change."),
 ("fig5e-acc-5ht-release-allogrooming", "reproduced", "t exact.", "No change."),
 ("fig5f-acc-5ht-release-approaching", "reproduced", "t exact.", "The integrity-by-claim cell flags the female approaching block (animals 5 and 6 differ from animals 1 and 2 by exact amounts), and a sentence saying so was added. Outcome unchanged."),
 ("fig5g-acc-5ht-release-sniffing", "reproduced", "t exact.", "No change."),
 ("fig5hi-acc-5ht-not-selfgrooming-running", "reproduced", "All p >= 0.49. Fig 5 female selfgrooming repeats Fig 4 female selfgrooming (problem 1).", FL),
 ("fig5-gfp-controls-no-change", "reproduced", "Smallest p = 0.0549 (male sniffing, printed 0.055).", "No change."),
 ("figs5-1-acc-5ht-falls-before-end", "reproduced", "Reading T1, all six significant and within tolerance. Under T2, female sniffing p = 0.084.", "No change."),
 ("figs5-2-metergoline-blocks-sensor", "partially_reproduced", "F = 40.427 and 31.760 (exact). Veh-after exceeds every other cell (Tukey p < 0.003). In males, Veh-before vs Met-before has Tukey p = 0.043, so the other three do not differ fails. The criterion has no case for this; labelling it partial is the author's own rule. I reach the same outcome on the claim's substance: in males Met-before vs Met-after has p = 1, and the failing contrast is a 0.005 dF/F difference at baseline (problem 5).", "Kept. The record now states, as a deviation, that recording this case as partial is this attempt's rule, and marks the outcome as resting on it (assumed)."),
 ("fig6cd-dpat-rescues-consolation-sociability", "partially_reproduced", "The post hoc pattern holds in all four cases under A1 and A2. Male sociability interaction F = 8.12 (A1) against 12.622 +/- 1.262, out of tolerance; A2 is worse, with three of four F out. The legend prints 12.622 for both the male treatment 1 F and the interaction F, which the claims file does not note; the deposit also does not match the other male 6D statistics (drug F 2.47 against 4.993, treatment F 16.30 against 12.622, post hoc p = 0.335 against 0.788), so the partial outcome reflects a real mismatch whichever printed value is right (problem 2).", "Kept. The possible misreading of the expected 12.622 is asked in questions/li-2021.yaml. The new cell finding-fig6-printed-mismatch prints every printed Figure 6 F value against both design readings, including the male 6D mismatches, which are now in the notes and in a new finding (13)."),
 ("figs6-1ab-dpat-reduces-cno-impact", "reproduced", "Reading D2 (differences as deposited): t = 2.375, 2.638, 2.727 and 2.273, all p < 0.05. The row pairing reproduces all 16 per-animal difference lists of Fig 6 S1, so the pairing comes from the data and is not invented (problem 6).", "No change."),
 ("fig6fg-mdl-no-rescue", "reproduced", "No interaction (A1 or A2) and no difference test has p < 0.05. A1 F values match exactly. The verdict counts only reading A1, while the claims file says to judge under A1 and A2 (problem 4).", "The verdict now counts both readings, as the criterion says; neither has p < 0.05, so the outcome is unchanged."),
 ("fig6eh-pharmacology-control-behaviours", "reproduced", "0 of 36 effects significant under A1, the design whose F values match the legends exactly. Under A2, MDL male centre-time treatment p = 0.044. The verdict counts only A1 while the claims file says to judge under A1 and A2; the stronger reason than the printed df is that A1 reproduces every printed F in 6E to 6H and Fig 6 S2 A, C and D exactly. With A1 so supported, I accept that reading; under A2 alone it would be not reproduced (problem 4). The Fig 6 S2B female distance F values (printed 0.121, 0.017 and 0.238) are 0.272, 0.007 and 0.059 under A1, a mismatch the notebook does not record (problem 3).", "Kept, judged under A1, now marked as resting on that choice (assumed). The new cell finding-fig6-printed-mismatch shows A1 reproduces 52 of the 60 F values printed for Figure 6 and its supplement 2 and A2 only 2; the code comment and the deviation now give this reason. The S2B female distance mismatch is printed in that cell and recorded in the notes and in a new finding (13)."),
]
claims = [o["claim"] for o in d["outcomes"]]
assert [r[0] for r in R] == claims or set(r[0] for r in R) == set(claims), set(claims) ^ set(r[0] for r in R)
outc = {o["claim"]: o["outcome"] for o in d["outcomes"]}
results = []
for cid, out, reason, resp in R:
    results.append({"claim": cid, "agrees": out == outc[cid], "outcome": out, "reason": reason, "response": resp})
    assert out == outc[cid], cid
d["verifications"] = [{
  "date": "2026-12-21", "kind": "agent",
  "by": "Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
  "reviewed": ("The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims "
    "file, with the paper's full text. The verifier checked Dryad's file list for the blocked claims and tested the helpers "
    "mixed_anova, between_anova, between_tukey and mixed_posthoc on synthetic inputs against pingouin and statsmodels (problem 8: "
    "they agree, and the type III within effect is confirmed by the printed Figure 3I F). It had no attempt record. Its report is "
    "transcripts/li-2021/verifier-1-report.md. Other points of the report and the replies: the chance estimate for centre time "
    "assumed a uniform spread (problem 7), so the cell finding-open-field-values-recur now also gives the chance level under a "
    "kernel density of the values themselves (about 0.1 coinciding distance pairs against 88 found, about 15 centre-time pairs "
    "against 73), and finding 3 says so; the parsing could not be checked without a listing, so the new cell parsing-listing "
    "prints each sheet of the problem 1 panels as read beside the values the loaders take from it, with the animal labels; the "
    "file digests were not compared with Dryad's, so the data check cell now fetches Dryad's public file list for version 124618 "
    "and compares each digest (17 of 17 match); and the effect of the integrity findings on each verdict was not explicit, so the "
    "cell integrity-by-claim names, for each tested claim, the anomalous panels it uses (15 of 40). The photometry windows "
    "remain uncheckable, since the deposit holds only per-animal means."),
  "results": results}]
yaml.safe_dump(d, open(P, "w"), sort_keys=False, width=100, allow_unicode=True)
print("ok", sum(r["agrees"] for r in results), len(results))
PYEOF
python $TMPDIR/ver.py
```

```
ok 47 47
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/li-2021-01.yaml'));print(len(d['findings']))"; sed -i 's/a new finding (13)/a new finding (12)/g' attempts/li-2021-01.yaml; grep -c "finding (12)" attempts/li-2021-01.yaml; grep -n "—\|rather" attempts/li-2021-01.yaml questions/li-2021.yaml; python - <<'E'
import json,re
nb=json.load(open('entries/li-2021/reproduce_li_2021.ipynb'))
for c in nb['cells']:
    s=''.join(c['source'])
    if '—' in s and 'figure supplement 1' not in s: print('emdash', s[:80])
    if re.search(r'\brather\b', s): print('rather', s[:80])
E
```

```
12
2
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/li-2021/README.md",
 "old_string": "whole number, and a few Figure 3 values belong to two animals. Each is shown in its own cell of the\nnotebook (tags `finding-...`).",
 "new_string": "whole number, and a few Figure 3 values belong to two animals. Each is shown in its own cell of the\nnotebook (tags `finding-...`). 15 of the 40 tested claims use such a panel (cell\n`integrity-by-claim`); for them, reproduced means that the deposit gives the paper's statistics, not\nthat independent measurements support the claim. In Figure 6 the male values of 6C and 6D and the\nfemale distances of Figure 6 supplement 2B do not give the printed F values, while the other 52 of\nthe 60 printed F values come out exactly."
}
```

```
The file entries/li-2021/README.md has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/li-2021 2>&1 | tail -8; python tools/entry.py check entries/li-2021 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-li-2021 in executed/li-2021/.venv/share/jupyter/kernels/registry-li-2021
0 error(s)
pass  reproduce_li_2021.ipynb  (11 s)
0 error(s)
Mon Dec 21 02:15:43 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls tools | head -50; grep -n "attempts/" tools/entry.py | head
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls tools | sed -n 50,100p; grep -rn "attempt.schema" tools/*.py | head -5
```

```
stage_files.py
submission.py
targets_diff.py
transcript.py
use_protocol.py
tools/build_site.py:175:# What a finding is about when its record does not say (schemas/attempt.schema.json, `about`): the paper for these
```

**Agent calls Bash**

```bash
cd  grep -n "def check\|attempts\b\|verifications\|record" tools/entry.py | head -30; cat package.json | head -30
```

```
65:ROOT = REGISTRY   # the records (tools/roots.py)
88:def dataset_id(record: dict) -> str | None:
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
91:    if record.get("datasets"):
92:        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
93:    found = (record.get("dataset") or {}).get("id")
97:def dataset_ids(record: dict) -> list[str]:
98:    """The identifiers of every dataset an attempt record used."""
99:    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]
104:    to paper-first records (claims/<paper>/<folder>.yaml)."""
126:# Every entry's check reads every claims file and attempt record, so each text is parsed and validated once
182:def check(entry_dir: Path) -> Report:
254:    # Claims and attempts that go with this entry.
270:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
272:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
284:        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
287:            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
289:                report.error(where, f"reconciliation: no attempt record {rec.get('earlier')!r}")
302:                        report.error(where, f"reconciliation: finding {now} is not in this record")
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "about 15" attempts/li-2021-01.yaml entries/li-2021/reproduce_li_2021.ipynb entries/li-2021/README.md
```

```
attempts/li-2021-01.yaml:663:    pairs where that distribution gives about 15; and 17 (OFF, ON) pairs are each held by two animals,
entries/li-2021/reproduce_li_2021.ipynb:2526:    "  than once, where about 0.1 coinciding pairs are expected by chance (88 are found), centre times show 73 coinciding pairs where the values' own distribution gives about 15, and 17 (OFF, ON) pairs are\n",
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
P='attempts/li-2021-01.yaml'
d=yaml.safe_load(open(P))
f=d['findings'][2]; f['statement']=f['statement'].replace('gives about 15;','gives 14 to 15;')
v=d['verifications'][0]; assert 'about 15 centre-time pairs' in v['reviewed']; v['reviewed']=v['reviewed'].replace('about 15 centre-time pairs','14 to 15 centre-time pairs')
yaml.safe_dump(d,open(P,'w'),sort_keys=False,width=100,allow_unicode=True)
E
sed -i "s/values' own distribution gives about 15,/values' own distribution gives 14 to 15,/" entries/li-2021/reproduce_li_2021.ipynb
python tools/entry.py all entries/li-2021 2>&1 | tail -3
```

```
Installed kernelspec registry-li-2021 in executed/li-2021/.venv/share/jupyter/kernels/registry-li-2021
0 error(s)
pass  reproduce_li_2021.ipynb  (11 s)
```

**Agent calls Bash**

```bash
cd  git status --short; git diff --stat
```

```
M attempts/li-2021-01.yaml
 M entries/li-2021/README.md
 M entries/li-2021/li2021.py
 M entries/li-2021/reproduce_li_2021.ipynb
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
?? questions/li-2021.yaml
?? scripts
 attempts/li-2021-01.yaml                | 443 ++++++++++++++++++++++++++++++--
 entries/li-2021/README.md               |   6 +-
 entries/li-2021/li2021.py               |  11 +
 entries/li-2021/reproduce_li_2021.ipynb | 268 +++++++++++++++++--
[... 1 more lines not kept]
```

**Agent**

I've worked through the round-1 report. No outcome changed: the verifier agreed with all 47, and the round is recorded under `verifications` with its reasons and my responses. `python tools/entry.py all entries/li-2021` passes with 0 errors and the notebook runs in 11 s. The counts are unchanged: 37 reproduced, 2 partially reproduced (figs5-2, fig6cd), 1 not reproduced (figs2-1a), 7 blocked as data missing.

**Problem 1 (copied or edited values):** a new cell, `integrity-by-claim`, works out from the integrity checks which anomalous panels each tested claim uses. 15 of the 40 tested claims use one. Each of those now says, in the notebook and in the record notes, that "reproduced" means the deposit gives the paper's printed statistics, not that independent measurements support the claim. Two claims the verifier did not list are also flagged: fig4g, because the female approaching values are the female sniffing values plus whole numbers, and fig5f.

**Other changes:**
- **File digests:** the data check now fetches Dryad's public file list for version 124618 and compares each SHA-256. All 17 match.
- **Parsing:** a new cell, `parsing-listing`, prints each sheet behind the problem-1 panels as read, next to the values the loaders take from it, with animal labels.
- **Chance estimate (problem 7):** the open-field cell now also estimates chance from the values' own distribution, not just a uniform spread:
  - distances: about 0.1 coinciding pairs expected, 88 found;
  - centre times: 14 to 15 expected, 73 found.
  
  Finding 3 is updated to match.
- **Figure 6 (problems 2, 3, 4):** a new cell, `finding-fig6-printed-mismatch`, compares all 60 F values printed for Figure 6 and its supplement 2 with both designs. The between-subjects design (A1) reproduces 52 exactly, the within-animal design (A2) only 2. The 8 that don't match are the male values of 6C and 6D (6D males match none of the printed male F values) and the supplement 2B female distances. I added this as finding 12, rated minor.
- **fig6eh:** the reason for judging under A1 now rests on that 52 of 60 match. The outcome is marked as resting on this choice (`assumed`), because under A2 alone it would be not reproduced.
- **fig6fg:** the verdict now counts both designs, as the criterion says. Neither has p < 0.05, so the outcome is the same.
- **figs5-2 (problem 5):** I kept partially reproduced. The record now says that calling this case partial is my own rule, since the criterion doesn't cover it, and marks the outcome as resting on it.
- **Question for a reader:** I added the Figure 6D point to the new file `questions/li-2021.yaml`. The legend prints 12.622 for both the male treatment F and the male interaction F, and the claims file uses it as the expected interaction F without noting a possible copy. Without that expected value, fig6cd would be reproduced under A1. I did not change the claim.
- I also updated the entry README and the notebook summary.

**Not done:** the photometry windows and baseline still can't be checked, because the deposit holds only per-animal means before and after each behaviour. The report's "Not checked" section raises no other point. Nothing is committed, as instructed.

## End of run

54 turns, 11 minutes, $3.31 at API prices, result: success.
