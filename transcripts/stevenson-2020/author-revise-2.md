# stevenson-2020 · author-revise-2 · run 51908584530

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/stevenson-2020/verifier-2-report.md; ls -R entries/stevenson-2020 | head -60; ls paper questions transcripts/stevenson-2020; wc docs/protocol.md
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
Sat Dec 26 06:32:25 UTC 2026
**Round 2 verification: Stevenson et al. (2020), Figshare 11841708 v1**

"Cell" is the 0-based index in the current notebook. The claims file has 38 claims. The attempt record has 29 reproduced, 3 not reproduced and 6 blocked. I recomputed nothing from the workbook.

## 1. Outcomes and assumptions

**I agree with all 38 outcomes.** Each follows its criterion on the printed outputs.

- **Not reproduced (3)**
  - `table2-hunger-fullness-thirst-change-same`: Day effect on fullness, p = 0.0197 (type III) and 0.0205 (type II), cell 37.
  - `mood-arousal-no-group-differences`: alertness Day x Group, p = 0.047, cell 44. This is weak evidence against the paper, as the record says.
  - `ws-group-day8-equivalent-decline`: falls of 27.54 and 18.9, p = 0.0042, cell 83.
- **Blocked (6):** `anthropometrics-stable-across-days`, `compliance-with-intervention`, `prebreakfast-lower-ratings-ws`, `prebreakfast-no-group-interactions`, `table3-hvlt-scores` and `memory-and-craving-questionnaires-same`. The header (cell 3) and the column search (cell 6) confirm that the data are absent. The supplement supplied with the paper has the MD5 that cell 1 prints for the Figshare file, so it adds nothing.
- **Reproduced (29):** all the remaining claims. The added sensitivity runs (cells 87, 120 and 121) are correctly treated as variants that decide no outcome.

**Assumptions.** No outcome is marked `assumed: true`, and none needs to be. Two readings of the columns are stated as deviations, and both are reasonable:
- The order of the two mood ratings cannot change p (cell 44).
- The diary values are taken as two-day means. This cannot be checked from the deposit.

[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/stevenson-2020/README.md entries/stevenson-2020/entry.yaml; cat attempts/stevenson-2020-01.yaml; ls executed/stevenson-2020; ls questions/stevenson-2020.yaml
```

```
Exit code 2
# Stevenson et al. (2020) from Figshare 11841708

Tests the findings of [Stevenson et al. (2020)](https://doi.org/10.1098/rsos.191338) on the workbook
deposited with the paper, [Figshare 11841708, version 1](https://doi.org/10.6084/m9.figshare.11841708.v1).
It holds one row for each of 105 adults who ate a Western-style diet or their habitual diet for a week.

Of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked because the workbook lacks the data.
The analyses behind the paper's main findings give its printed statistics.
Three of those results, the two wanting and liking interactions and memory retention on Day 8, are not significant
without the 30 participants whose Day 1 values fall outside an inclusion criterion. Leaving out 30 participants at
random has the same effect in 44 to 64% of draws.

| Claim | Outcome |
|---|---|
| The WS-diet and control groups did not differ significantly on any baseline measure taken on Day 1 (gender, age, body mass index, waist, mood, WS-diet score, activity, eating attitudes, sleep quality and matrix reasoning). | Reproduced |
| Both groups' Western-style dietary intake scores fell around 0.7 s.d. below the normative mean for students, indicating a generally healthier diet than average. | Reproduced |
| Energy intake at the laboratory breakfast was higher in the WS-diet group than in controls on Days 1 and 8, and did not change between days or differently by group. | Reproduced |
| The volume eaten at breakfast did not differ by day, by group or by their interaction. | Reproduced |
| Blood glucose rose significantly across breakfast. | Reproduced |
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/stevenson-2020/reproduce_stevenson_2020.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (72.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/bjfs1wwrp.txt

Preview (first 2KB):
=== 0 markdown 
# Reproducing Stevenson et al. (2020) from Figshare 11841708

**Paper.** Stevenson RJ, Francis HM, Attuquayefio T, Gupta D, Yeomans MR, Oaten MJ, Davidson T (2020).
Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet.
*Royal Society Open Science* 7: 191338. [doi:10.1098/rsos.191338](https://doi.org/10.1098/rsos.191338).
The claims file was written from the open-access full text (PMC7062097).

**Dataset.** [Figshare 11841708](https://doi.org/10.6084/m9.figshare.11841708.v1), version 1. It is the
only published version, and the paper cites none (its data statement points to the electronic
supplementary material, whose file has the same MD5; compared outside this notebook, not run here). One file is read, `rsos191338_si_001.xlsx` (file id 21697299,
MD5 4c287d1e431a070c4215573236d89652). It is streamed into memory and checked against that list's MD5.

**What it holds.** One row for each of 105 adults, 54 given a Western-style (WS) diet for a week and 51
controls, with derived scores for Days 1, 8 and 29. The group is `Treatment` for the WS diet.

[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,200p entries/stevenson-2020/README.md; cat entries/stevenson-2020/entry.yaml; ls executed/stevenson-2020; ls questions/stevenson-2020.yaml; wc -l attempts/stevenson-2020-01.yaml; head -c 26000 attempts/stevenson-2020-01.yaml
```

```
| Digit span on Day 29 did not differ between groups. | Reproduced |
| Both groups learned the HVLT word list over three trials and kept most of it at the delayed trial on every test day, with the mean scores of Table 3. | Blocked: data missing |
| The everyday memory scale and the food craving measure showed no group effects on Day 8 or Day 29. | Blocked: data missing |
| The appetitive control score changed from Day 1 to Day 8 by 9.5 in the WS-diet group, a loss of control, and by -3.5 in controls. | Reproduced |
| Over all participants, a larger fall in HVLT retention from Day 1 to Day 8 went with a larger loss of appetitive control (Spearman's rho 0.25). | Reproduced |
| In the WS-diet group, the fall in HVLT retention was strongly correlated with the loss of appetitive control (Spearman's rho 0.46). | Reproduced |
| In controls, the change in HVLT retention was not related to the change in appetitive control (Spearman's rho 0.01). | Reproduced |
| The correlation between HVLT change and appetitive control change was reliably stronger in the WS-diet group than in controls. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: counts by group, gender and day against the paper; the group means against
Tables 1 to 3; the DASS total against its subscales; the diary percentages against 100; the two
derived difference columns against the columns they come from; and the helper's ANOVA against nested
least-squares models. The problems found are in the attempt record,
[`attempts/stevenson-2020-01.yaml`](../../attempts/stevenson-2020-01.yaml), with the reasons for each
outcome and the differences from the paper's method.

- `reproduce_stevenson_2020.ipynb`: the analysis. It takes about a minute.
- `wsdiet.py`: reads the workbook, names its columns, and holds the ANOVA, ANCOVA, bootstrap and
[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26001 attempts/stevenson-2020-01.yaml | head -c 28000
```

```
, fullness and blood glucose are
    post minus pre. The gender codes (0 female, 1 male) and the order of the two mood ratings of a day
    are not stated either. Table 1 and Table 2 of the paper settle the directions and the gender codes.
  notebook: reproduce_stevenson_2020.ipynb
  output: finding-undocumented-columns
- kind: metadata_error
  about: data
  severity: minor
  statement: The change in thirst on Day 8 is named D1chthir, the name of the Day 1 column. Its position
    in the Day 8 block and its group means (13.2 and 13.9, as in Table 2 for Day 8) show that it is the
    Day 8 value. The mood and DASS columns also repeat their names in each session block.
  notebook: reproduce_stevenson_2020.ipynb
  output: finding-day8-thirst-label
- kind: other
  about: data
  severity: minor
  statement: Subject 80 (control) has a digit span score of 0 on Days 1, 8 and 29, with retention of 90
    to 100%, while no one else scores below 6. The zeros look like missing values entered as 0; the file
    does not say. The digit span results do not change without this participant.
  notebook: reproduce_stevenson_2020.ipynb
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +54001 attempts/stevenson-2020-01.yaml | head -c 29000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 28000 ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/bjfs1wwrp.txt
```

```
=== 0 markdown 
# Reproducing Stevenson et al. (2020) from Figshare 11841708

**Paper.** Stevenson RJ, Francis HM, Attuquayefio T, Gupta D, Yeomans MR, Oaten MJ, Davidson T (2020).
Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet.
*Royal Society Open Science* 7: 191338. [doi:10.1098/rsos.191338](https://doi.org/10.1098/rsos.191338).
The claims file was written from the open-access full text (PMC7062097).

**Dataset.** [Figshare 11841708](https://doi.org/10.6084/m9.figshare.11841708.v1), version 1. It is the
only published version, and the paper cites none (its data statement points to the electronic
supplementary material, whose file has the same MD5; compared outside this notebook, not run here). One file is read, `rsos191338_si_001.xlsx` (file id 21697299,
MD5 4c287d1e431a070c4215573236d89652). It is streamed into memory and checked against that list's MD5.

**What it holds.** One row for each of 105 adults, 54 given a Western-style (WS) diet for a week and 51
controls, with derived scores for Days 1, 8 and 29. The group is `Treatment` for the WS diet.

Random numbers are used only for bootstrap intervals, seeded from the claim.

| Claim | Status |
|---|---|
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/bjfs1wwrp.txt | head -c 28000
```

```
taken as the mean of
the two diary days (Method, Analysis, paragraph 2: "intakes were averaged across the two record days").

=== 47 markdown 
### table2-diary-intake

> During the intervention the WS-diet group's diaries showed higher saturated fat and sugar intake and greater overall energy intake than controls'.

Source: Results, Group and manipulation check data, last paragraph; Table 2, Day 2 to 7.

=== 48 code ['claim:table2-diary-intake']
print(wsdiet.against_paper(wsdiet.group_means(df, ["diary_energy", "diary_satfat", "diary_sugar"]), [(10127.4, 788.9), (8548.8, 803.7), (9.6, 0.5), (6.8, 0.8), (25.0, 1.7), (20.4, 2.5)]).to_string(index=False))
print("\n", pd.DataFrame([wsdiet.ttest(df, c, ev) for c in ["diary_energy", "diary_satfat", "diary_sugar"] for ev in (True, False)]).to_string(index=False))

=== 49 markdown 
**Result: reproduced.** Energy (p = 0.019), saturated fat (p = 5.3e-08) and sugar (p = 0.0042) are higher in the WS-diet group, with the same outcome under Welch's test, and all six means are within tolerance. The outcome carries a reservation, as the energy values do not give the paper's numbers. The means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and p is 0.019 where the paper prints 0.003 and its own printed means and intervals imply about 0.005. Either the workbook differs from the diary data analysed or the table has errors.

=== 50 markdown 
### table2-diary-macronutrients

[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/bjfs1wwrp.txt
```

```
= 0.019) with 1.06/(n - 3). Both are within tolerance, and the second is nearer the printed 2.35.

=== 119 markdown 
## Without the participants outside the inclusion criteria

The Day 1 values of 30 participants fall outside the body mass index, DASS or WS-diet score limits of the
Method, Participants (data check). The paper's n and degrees of freedom need all 105, so the claims above
keep everyone. The main tests are repeated here without the 30, as a variant that decides no outcome.

=== 120 code ['sensitivity-inclusion-criteria']
outside = (df.bmi < 17) | (df.bmi > 26) | (df.dass >= 25) | (df.wsdiet >= 61.5)
print("Kept:", df[~outside].group.value_counts().to_dict(), "; left out:", df[outside].group.value_counts().to_dict())


def key_tests(d):
    """F, rho or Z, with p and effect size, of the main tests on the participants in d."""
    wl, three = ["want", "liking"], "Rating x Day x Group"
    ws, control = d[d.group == WS], d[d.group == CONTROL]
    rows = {}
    for label, res, effect in (
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/stevenson-2020/wsdiet.py; python3 - <<'E'
import json
n=json.load(open('executed/stevenson-2020/reproduce_stevenson_2020.ipynb'))
for i in (1,3,4,7,12,13,16,22,40,44,48,51,55,65,80,86,87,97,120,121):
    c=n['cells'][i]
    print(f"\n=== {i}"); 
    for o in c['outputs']: print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:4500])
E
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/b3mpe3new.txt

Preview (first 2KB):
"""Loading and tests for the Western-style diet data of Stevenson et al. (2020).

Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten & Davidson (2020), Royal Society Open
Science 7: 191338, doi:10.1098/rsos.191338. Data: Figshare item 11841708, version 1
(doi:10.6084/m9.figshare.11841708.v1), one workbook with one sheet, one row per participant.
The workbook is read from Figshare into memory; nothing is written to disk.

Where the parameters come from:

- Difference scores (pre minus post breakfast) of ratings averaged over the six foods: Method,
  Analysis, paragraph 1. The workbook holds these scores already computed (`prepos1_want` and so
  on); it does not hold the ratings before and after breakfast.
- The tests (independent t-tests, univariate ANCOVAs, mixed-design ANOVAs): Method, Analysis,
  paragraph 2. No sphericity correction: the claims file, from the printed degrees of freedom.
- Type III and type II sums of squares are the two readings of the claims file. With one between
  factor and complete within-participant data they differ only for effects without Group: type III
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/stevenson-2020/result.json | head -40; grep -n -i -E "diar(y|ies)|exclud|omitted|outlier|visual analogue|want more|rating" paper/*.txt | cut -c1-900 | head -40; sed -n 1,400p tools/entry.py | grep -n "findings\|verifications" ; git status --short; which uv python3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; sed -n 225,330p paper/10.1098-rsos.191338.txt | tr '\n' '|' | cut -c1-3500; ls -la scripts | head; grep -n "stevenson" -r papers/datasets/stevenson-2020.yaml | head -3; sed -n 340,380p tools/entry.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/b3mpe3new.txt; sed -n 45,330p $f | cut -c1-260
```

```
# Our name for each column used: (name in the sheet, occurrence of that name from the left).
# The sheet repeats names across its three session blocks, so the occurrence matters.
COLUMNS = {
    "id": ("Subject_Number", 1), "group": ("Group", 1), "age": ("Age", 1), "gender": ("Gender", 1),
    "weight": ("Weight", 1), "height": ("Height", 1), "waist": ("Waist", 1),
    "ipaq": ("IPAQmetmins", 1), "sleep": ("Sleep quality", 1), "wsdiet": ("Western-style diet", 1),
    "tfeq_res": ("TFEQ-RES", 1), "tfeq_dis": ("TFEQ-DIS", 1), "tfeq_hun": ("TFEQ-HUN", 1),
    "matrix": ("Matrix reasoning", 1), "dass": ("DASS total", 1),
    "dass_s": ("DASS-S", 1), "dass_d": ("DASS-D", 1), "dass_a": ("DASS-A", 1),
    "like_1": ("Like BREKKY 1", 1), "like_8": ("Like BREKKY 2", 1),
    "filling_1": ("Filling BREKKY 1", 1), "filling_8": ("Filling BREKKY 2", 1),
    "span_1": ("Digit_Span1", 1), "span_8": ("Digit Span2", 1), "span_29": ("Digit Span3", 1),
    "ret_1": ("%Del Ret 1", 1), "ret_8": ("%Del Ret 2", 1), "ret_29": ("%Del Ret 3", 1),
    "want_1": ("prepos1_want", 1), "liking_1": ("prepos1_like", 1), "more_1": ("prepos1_wantmore", 1),
    "want_8": ("prepos2_want", 1), "liking_8": ("prepos2_like", 1), "more_8": ("prepos2_wantmore", 1),
    "glucose_1": ("change_Bloodgluc1", 1), "glucose_8": ("change_Bloodgluc2", 1),
    "hunger_1": ("D1chhung", 1), "fullness_1": ("D1chfull", 1), "thirst_1": ("D1chthir", 1),
    "hunger_8": ("D8chhung", 1), "fullness_8": ("D8chfull", 1), "thirst_8": ("D1chthir", 2),
    "energy_1": ("Brek1_energy", 1), "energy_8": ("Brek8_energy", 1),
    "volume_1": ("Brek1_vol", 1), "volume_8": ("Brek8_vol", 1),
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
f=~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/b3mpe3new.txt; grep -n -A60 -E "=== (13|40|48|51|87|120|121)$" $f | cut -c1-240; cd entries/stevenson-2020; cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'entries/stevenson-2020')
import wsdiet, itertools, numpy as np
d=wsdiet.load(wsdiet.read_workbook()[0]); w=d[(d.group=="Treatment")&d.diary_energy.notna()]
c=["diary_energy","diary_satfat","diary_sugar","diary_protein","diary_fat","diary_carb"]
p=np.array([10127.4,9.6,25.0,23.3,23.3,53.4]); tol=np.array([.06]+[.0501]*5)
print(w[c].mean())
for n in (1,2):
  for i in itertools.combinations(w.index,n):
    m=w.drop(list(i))[c].mean().to_numpy(); ok=(abs(m-p)<=tol).sum()
    if ok>=5: print(w.loc[list(i),'id'].tolist(),ok,m.round(2))
print(w.drop(w.index[w.id==7])[c].mean())
E
python3 -c "import openpyxl,fsspec,pandas,scipy" && python3 $TMPDIR/x.py
```

```
Exit code 1
371:=== 13
372-BMI below 17: 2 ; above 26: 7 ; range 16.7 to 26.9
373-DASS total of 25 or more: 8 ; highest 32.0
374-WS-diet score at or above the normative mean of 61.5: 18 ; highest 85.0
375-Participants outside at least one: 30 of 105 {'Control': 14, 'Treatment': 16}
376-
377-
378-=== 16
379-variable   group  n   mean  ci_low  ci_high  paper  tolerance  within
380-     age WS-diet 54  22.02   20.89    23.15     22        1.2    True
381-     age control 51  22.59   21.44    23.73   22.6        1.2    True
382-     bmi WS-diet 54  22.04   21.36    22.72     22        0.7    True
383-     bmi control 51   21.7   21.06    22.35   21.7        0.6    True
384-   waist WS-diet 54  77.75   74.93    80.57   77.8        2.9    True
385-   waist control 51  77.35   75.39    79.32   77.4          2    True
386-    dass WS-diet 54  10.44   8.298    12.59   10.4        2.2    True
387-    dass control 51  10.45   8.376    12.53   10.5        2.1    True
388-  wsdiet WS-diet 54  50.65    48.1    53.19   50.7        2.6    True
389-  wsdiet control 51  52.88   50.13    55.63   52.9        2.8    True
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv run --no-project --with openpyxl --with fsspec --with aiohttp --with requests --with pandas --with scipy --with numpy python $TMPDIR/x.py 2>&1 | tail -40; grep -n -A14 -E "=== (48|51)$" ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/b3mpe3new.txt; f=~/.claude/projects/-home-runner-work-encore-registry-encore-registry/eb0f2a06-17e0-4834-b0bb-b447b573919f/tool-results/b3mpe3new.txt; grep -n -A36 -E "=== (87|7|55)$" $f
```

```
Downloading numpy (15.0MiB)
Downloading pandas (11.4MiB)
Downloading aiohttp (1.8MiB)
Downloading scipy (33.7MiB)
 Downloaded aiohttp
 Downloaded pandas
 Downloaded numpy
 Downloaded scipy
Installed 21 packages in 24ms
diary_energy     10244.707547
diary_satfat         9.443774
diary_sugar         24.593208
diary_protein       23.440755
diary_fat           23.005472
diary_carb          53.553585
dtype: float64
diary_energy     10219.596154
diary_satfat         9.524423
diary_sugar         24.723077
diary_protein       23.494038
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rt.py <<'E'
import yaml
s=open('attempts/stevenson-2020-01.yaml').read(); d=yaml.safe_load(s)
for w in (95,98,100,102,105,110):
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True); print(w,o==s,sum(a!=b for a,b in zip(o.split('\n'),s.split('\n'))))
E
uv run --no-project --with pyyaml python $TMPDIR/rt.py; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps((s or {}).get('properties',{}).get('verifications'),indent=1)[:5000])
E
ls schemas* tools | head -40; grep -ln "Round 2" attempts/*.yaml | head -3
python3 - <<'E'
s=open('entries/stevenson-2020/reproduce_stevenson_2020.ipynb').read()
import json; d=json.loads(s)
for ind in (1,2): 
    for ea in (True,False): print(ind,ea,json.dumps(d,indent=ind,ensure_ascii=ea)+"\n"==s)
E
```

```
95 False 817
98 False 505
100 True 0
102 False 544
105 False 806
110 False 791
{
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
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/nb.py <<'E'
import json
P='entries/stevenson-2020/reproduce_stevenson_2020.ipynb'
d=json.load(open(P)); C=d['cells']
def rep(i,old,new):
    s=''.join(C[i]['source']); assert s.count(old)==1,(i,s.count(old),old)
    C[i]['source']=s.replace(old,new).splitlines(keepends=True)
# cell 7: what settles each direction and the gender codes
rep(7,"# Direction of the change columns, which nothing states: mean change by group beside Table 2 (post minus pre).",
 "# Direction of the change columns and the gender codes, which nothing states, beside what settles them.")
rep(7,'glucose 1.9")','''glucose 1.9")
names = [str(c.value) for c in wsdiet.read_workbook()[0].worksheets[0][1]]
print("\\nWanting and liking columns:", [n for n in names if n.startswith("prepos")])
print(data.groupby("group")[["want_1", "liking_1", "more_1", "want_8", "liking_8", "more_8"]].mean().round(1).to_string())
print('No table gives these. The Method, Analysis, says "difference scores (pre-post breakfast)", and a positive mean is then a fall.')
print("\\nGender codes by group:", {g: x.value_counts().to_dict() for g, x in data.groupby("group").gender})
print("Table 1: WS-diet 33 female and 21 male, control 30 female and 21 male")''')
# cell 12: all diary measures
rep(12,"# Diary energy in the workbook against Table 2 and the p-value of the Results.","# Diary values in the workbook against Table 2 and the p-values of the Results.")
C[12]['source']=''.join(C[12]['source']).rstrip('\n')
C[12]['source']=(C[12]['source']+'''
printed = {"diary_energy": (10127.4, 8548.8), "diary_protein": (23.3, 26.5), "diary_fat": (23.3, 19.5),
           "diary_satfat": (9.6, 6.8), "diary_carb": (53.4, 54.1), "diary_sugar": (25.0, 20.4)}
print("\\nMeans of all six diary measures, and whether each rounds to the printed value")
for c, both in printed.items():
    for g, value in zip(("Treatment", "Control"), both):
        m = data[data.group == g][c].mean()
        print(f"  {c}, {g}: {m:.2f}, Table 2 {value}, {'same' if abs(m - value) <= 0.0501 else 'differs'}")
print(f"Sugar: p = {wsdiet.ttest(data, 'diary_sugar')['p']:.4f}; Results: p = 0.003")''').splitlines(keepends=True)
# cell 87: three-rating interaction with the group difference removed
rep(87,"# Each day's own intake as a covariate that varies by day","""print("\\nInteraction of the three ratings, covariate as entered and centred within group")
for c in ("energy_1", "energy_8", "energy_mean"):
    within = data.assign(within=data[c] - data.groupby("group")[c].transform("mean"))
    for label, cov in ((c, c), (f"{c}, centred within group", "within")):
        r = wl_anova(tests["three ratings"][0], covariates=[cov], data=within).set_index("effect").loc["Rating x Day x Group"]
        print(f"  {label}: F({r.df1:.0f},{r.df2:.0f}) = {r.F:.3f}, p = {r.p:.4f}, d = {r.d:.4f} (without: {base['three ratings']:.4f})")
# Each day's own intake as a covariate that varies by day""")
json.dump(d,open(P,'w'),indent=1); open(P,'a').write('\n')
E
cp entries/stevenson-2020/reproduce_stevenson_2020.ipynb $TMPDIR/orig.ipynb; python3 $TMPDIR/nb.py; git diff --stat
cat > $TMPDIR/run.py <<'E'
import json,sys; sys.path.insert(0,'entries/stevenson-2020')
import matplotlib; matplotlib.use('Agg')
C=json.load(open('entries/stevenson-2020/reproduce_stevenson_2020.ipynb'))['cells']; g={}
for i in (1,7,12,86,87):
    print('=====',i); exec(''.join(C[i]['source']),g)
E
uv run --no-project --with openpyxl --with fsspec --with aiohttp --with requests --with pandas --with scipy --with matplotlib python $TMPDIR/run.py 2>&1 | grep -v -i download
```

```
.../stevenson-2020/reproduce_stevenson_2020.ipynb  | 28 ++++++++++++++++++----
 1 file changed, 24 insertions(+), 4 deletions(-)
Installed 29 packages in 33ms
===== 1
rsos191338_si_001.xlsx file id 21697299 MD5 4c287d1e431a070c4215573236d89652 size 52994
===== 7
           hunger_1  thirst_1  fullness_1  glucose_1
group                                               
Control        55.6      16.3        60.4        1.7
Treatment      52.5       6.5        56.7        1.9
Table 2, WS-diet, post minus pre: hunger -52.5, thirst -6.5, fullness 56.7, glucose 1.9

Wanting and liking columns: ['prepos1_want', 'prepos1_like', 'prepos1_wantmore', 'prepos2_want', 'prepos2_like', 'prepos2_wantmore']
           want_1  liking_1  more_1  want_8  liking_8  more_8
group                                                        
Control        36      19.3    39.8    37.5      17.4    38.3
Treatment    34.7      16.6    34.6    27.5      18.9    31.4
No table gives these. The Method, Analysis, says "difference scores (pre-post breakfast)", and a positive mean is then a fall.

Gender codes by group: {'Control': {0.0: 30, 1.0: 21}, 'Treatment': {0.0: 33, 1.0: 21}}
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ed.py <<'E'
import json, yaml, re
P='entries/stevenson-2020/reproduce_stevenson_2020.ipynb'; A='attempts/stevenson-2020-01.yaml'; R='entries/stevenson-2020/README.md'
d=json.load(open(P)); C=d['cells']; a=yaml.safe_load(open(A)); O={o['claim']:o for o in a['outcomes']}; F=a['findings']; rd=open(R).read()
def one(s,old,new,w):
    assert s.count(old)==1,(w,s.count(old),old); return s.replace(old,new)
def nb(i,old,new): C[i]['source']=one(''.join(C[i]['source']),old,new,i).splitlines(keepends=True)
def both(i,claim,old,new):
    nb(i,old,new); O[claim]['notes']=one(O[claim]['notes'],old,new,claim)
def find(n,old,new):
    F[n-1]['statement']=one(F[n-1]['statement'],old,new,n); nb(125,old,new)
# 6. liking p by type
both(41,'table2-breakfast-evaluations-same','(smallest p = 0.592)','(smallest p = 0.592 with type III and 0.587 with type II, Day)')
# 1. tests the paper does not specify
both(38,'table2-hunger-fullness-thirst-change-same','the absence of a day effect does not hold for fullness.','the absence of a day effect does not hold for fullness. The test is the mixed-design ANOVA of the criterion. The paper lists that test among those it used and does not say which one gave this result, so a different test by the authors could change the outcome.')
both(45,'mood-arousal-no-group-differences',"over all 105 participants it is weak evidence against the paper's statement.","over all 105 participants it is weak evidence against the paper's statement. The paper names no test for these ratings, so a different test by the authors could change the outcome.")
# 3. diary
both(49,'table2-diary-intake','as the energy values do not give the paper\'s numbers. The means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and p is 0.019 where the paper prints 0.003 and its own printed means and intervals imply about 0.005.',
 "as the diary values do not give all of the paper's numbers. The energy means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and p is 0.019 where the paper prints 0.003 and its own printed means and intervals imply about 0.005 to 0.006. The WS-diet means also differ for saturated fat (9.44 against 9.6) and sugar (24.59 against 25.0), and sugar gives p = 0.0042 where the paper prints 0.003. The control means of these two agree.")
both(52,'table2-diary-macronutrients','All six means are within tolerance.',"All six means are within tolerance, but four do not round to the printed values. They are the WS-diet means of protein (23.44 against 23.3), fat (23.01 against 23.3) and carbohydrate (53.55 against 53.4), and the control mean of protein (26.42 against 26.5). The reservation about the diary values in table2-diary-intake applies here too.")
s7="The diary values in the workbook do not all give Table 2. The WS-diet means differ for all six measures (energy 10244.7 KJ against 10127.4, protein 23.44 against 23.3, fat 23.01 against 23.3, saturated fat 9.44 against 9.6, carbohydrate 53.55 against 53.4, sugar 24.59 against 25.0) and the control means for energy (8836.7 against 8548.8) and protein (26.42 against 26.5). The t-test gives p = 0.019 for energy where the paper prints 0.003 (its printed means and intervals imply about 0.005 to 0.006), and p = 0.0042 for sugar where it prints 0.003. The directions and significance hold. The outputs do not show which source is wrong."
nb(125,F[6]['statement'],s7); F[6]['statement']=s7
nb(125,"The diary energy values do not give the paper's means or p-value.","The diary values do not give the paper's WS-diet means for any of the six measures, nor its p-values for energy and sugar.")
# 2. extrapolation
both(88,'energy-covariate-enlarges-effects','Most of the rise for wanting against liking comes from extrapolation.','Most of the rise, for the three ratings and for wanting against liking, comes from adjusting for the group difference in energy, which we read as relying on extrapolation because the groups overlap little.')
both(88,'energy-covariate-enlarges-effects','and the adjusted group difference grows from 12.95','and the adjusted group difference for wanting against liking grows from 12.95')
both(88,'energy-covariate-enlarges-effects','d is 0.482 to 0.490, against 0.475 without the covariate.','d is 0.482 to 0.490, against 0.475 without the covariate; for the three ratings d is then 0.376 to 0.379, against 0.372.')
nb(125,"""The larger
wanting against liking effect with breakfast energy as a covariate rests mostly on extrapolation, as energy is strongly tied to group.""",
"""The larger
effects with breakfast energy as a covariate (three ratings, and wanting against liking) come mostly from adjusting for the group
difference in energy. We read this as relying on extrapolation, as energy is strongly tied to group.""")
# 5. each
nb(125,"""a loss that omitting 30 at random also gives in 44 to 64% of draws.""","""a loss that omitting 30 at random also gives for each of them, taken separately, in 44 to 64% of draws.""")
find(8,'as happens in 44 to 64% of random omissions of 30.','as happens to each of them, taken separately, in 44 to 64% of random omissions of 30 (cells tagged sensitivity-inclusion-criteria and sensitivity-random-omission).')
rd=one(rd,"""Leaving out 30 participants at
random has the same effect in 44 to 64% of draws.""","""Leaving out 30 participants at
random has the same effect on each of the three, taken separately, in 44 to 64% of draws.""",'R')
# 4. directions
find(2,'Table 1 and Table 2 of the paper settle the directions and the gender codes.','Table 2 of the paper settles the directions of hunger, thirst, fullness and blood glucose, and Table 1 the gender codes. No table gives wanting and liking; their direction is read from the column names (prepos), the Method ("difference scores (pre–post breakfast)") and the positive means. Nothing settles the order of the mood ratings but the order of events in the Method.')
# 1. questions
f=F[14]['statement']
s15="Questions for the authors. The answers to the first three would change no outcome here; the answer to the last could change two that are not reproduced, for fullness and for alertness. How was"+one(f,"Questions for the authors, none of which changes an outcome here. How was","",15)
nb(125,f,s15); F[14]['statement']=s15
# 7. run time
rd=one(rd,"the analysis. It takes about a minute.","the analysis.",'R')
# verification rounds
v=a['verifications']; v[0]['reviewed']+=" The cell numbers in the reasons are those of that first notebook; cells were added since, so they no longer match (its cell 30 is now 37 and its cell 64 is now 86)."
json.dump(d,open(P,'w'),indent=1); open(P,'a').write('\n'); open(R,'w').write(rd)

AG="Agrees. The outcome follows the criterion on the printed outputs."
rs={}
rs['table2-hunger-fullness-thirst-change-same']=("Day effect on fullness, p = 0.0197 (type III) and 0.0205 (type II), cell 37. (2.1) \"None of which changes an outcome here\" is not supported for the question of what test was used for mood and for fullness. A different test by the authors could change either one.",
 "Finding 15, the result and the notes now say that a different test could change this outcome. Outcome unchanged.")
rs['mood-arousal-no-group-differences']=("Alertness Day x Group, p = 0.047, cell 44. This is weak evidence against the paper, as the record says. The order of the two mood ratings cannot change p (cell 44). (2.1) A different test by the authors could change the outcome, so finding 15 should not say the answer changes nothing.",
 "Finding 15, the result and the notes now say that a different test could change this outcome. Outcome unchanged.")
rs['ws-group-day8-equivalent-decline']=("Falls of 27.54 and 18.9, p = 0.0042, cell 83.","No change.")
B="The header (cell 3) and the column search (cell 6) confirm that the data are absent. The supplement supplied with the paper has the MD5 that cell 1 prints for the Figshare file, so it adds nothing."
for c,o in O.items():
    if o['outcome']=='blocked': rs[c]=(B,"No change.")
rs['table2-breakfast-evaluations-same']=("All the remaining claims are reproduced. (2.6) \"No effect on liking (smallest p = 0.592)\" is the type III value. Type II gives 0.587 (cell 40).","The result and notes now give both values. Outcome unchanged.")
rs['table2-diary-intake']=("All the remaining claims are reproduced. The diary values are taken as two-day means, which is reasonable and cannot be checked from the deposit. (2.3) \"As the energy values do not give the paper's numbers\" is true but incomplete. The WS-diet means for the other diary measures also differ from Table 2: saturated fat 9.44 against 9.6, sugar 24.59 against 25.0 (cell 48). Sugar has p = 0.0042, against 0.003 printed. The diary reservation should cover all the WS-diet means, not only energy.",
 "The reservation in the result, the notes, the summary and finding 7 now covers all six WS-diet means and the p for sugar. The cell finding-diary-energy prints all twelve means beside Table 2, which also shows that the control mean of protein differs. Outcome unchanged.")
rs['table2-diary-macronutrients']=("All the remaining claims are reproduced. (2.3) The WS-diet means also differ from Table 2: protein 23.44 against 23.3, fat 23.01 against 23.3, carbohydrate 53.55 against 53.4 (cell 51). Cell 52 mentions no mismatch.",
 "The result and notes now name the four means that do not round to the printed values and carry the reservation. Outcome unchanged.")
rs['energy-covariate-enlarges-effects']=("All the remaining claims are reproduced. (2.2) Cell 87 shows that most of the rise disappears when the group difference is taken out of the covariate (d 0.482 to 0.490, against 0.570 to 0.696). It also shows limited overlap between the groups. That makes extrapolation a fair interpretation, but it is not a printed result. Better wording: \"comes from adjusting for the group difference in energy, which relies on extrapolation\". The three-rating effect was not decomposed.",
 "The result, the notes and the summary use this wording and give extrapolation as our reading. The three-rating effect is now run with the group difference taken out of the covariate (d 0.376 to 0.379, against 0.372 without the covariate and 0.455 to 0.551 with it as entered), so the statement covers it too. Outcome unchanged.")
S="All the remaining claims are reproduced. The added sensitivity runs (cells 87, 120 and 121) are correctly treated as variants that decide no outcome. Three main results lose significance without the 30 participants (p = 0.183, 0.117 and 0.075), and random omissions often do the same. (2.5) Cell 121 gives this rate for each result separately. The README's sentence can be read as all three results failing together, which was not computed. Add \"each\"."
for c in ('wl-three-way-interaction','fig1ef-wanting-liking-interaction','table3-hvlt-day8-retention'):
    rs[c]=(S,"The README, the summary and finding 8 now say that the rate is for each result taken separately. Outcome unchanged.")
res=[]
for c,o in O.items():
    r,p=rs.get(c,("Reproduced (29): all the remaining claims. Each follows its criterion on the printed outputs.","No change."))
    r=r.replace("All the remaining claims are reproduced.","Reproduced (29): all the remaining claims.")
    res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=r,response=p))
v.append(dict(date='2026-12-26',kind='agent',by=v[0]['by'],
 reviewed="Round 2. The full executed notebook with its conclusions and summary, the README, this record, the helper module and the claims file, with the paper's full text. The verifier recomputed nothing from the workbook. It agreed with all 38 outcomes and found no misreading of the paper in the claims file that affects a test. No finding is rated critical, so it reviewed none as such; it would raise none to critical and called the ratings of findings 1 and 3 to 8 right or acceptable. Points on no single claim were answered as follows. Finding 2 and its cell now say what settles the direction of wanting and liking and print the gender codes (2.4); finding 8 names the cells that show its effect on the main results; the README no longer gives a run time, which no output shows (2.7); and the round 1 entry says that its cell numbers are those of the first notebook. Its report is transcripts/stevenson-2020/verifier-2-report.md.",
 results=res))
open(A,'w').write(yaml.safe_dump(a,sort_keys=False,width=100,allow_unicode=True))
E
uv run --no-project --with pyyaml python $TMPDIR/ed.py && git diff --stat && time python tools/entry.py all entries/stevenson-2020 2>&1 | tail -30; date -u
```

```
attempts/stevenson-2020-01.yaml                    | 329 +++++++++++++++++++--
 entries/stevenson-2020/README.md                   |   4 +-
 .../stevenson-2020/reproduce_stevenson_2020.ipynb  |  55 ++--
 3 files changed, 339 insertions(+), 49 deletions(-)
Installed kernelspec registry-stevenson-2020 in executed/stevenson-2020/.venv/share/jupyter/kernels/registry-stevenson-2020
0 error(s)
pass  reproduce_stevenson_2020.ipynb  (33 s)

real	0m48.728s
user	0m23.646s
sys	0m2.232s
Sat Dec 26 06:35:24 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ed2.py <<'E'
import json,yaml
P='entries/stevenson-2020/reproduce_stevenson_2020.ipynb'; A='attempts/stevenson-2020-01.yaml'
old='because the groups overlap little.'; new='because most WS-diet participants ate more than any control.'
d=json.load(open(P)); s=''.join(d['cells'][88]['source']); assert s.count(old)==1
d['cells'][88]['source']=s.replace(old,new).splitlines(keepends=True); json.dump(d,open(P,'w'),indent=1); open(P,'a').write('\n')
a=yaml.safe_load(open(A)); o=[o for o in a['outcomes'] if o['claim']=='energy-covariate-enlarges-effects'][0]
assert o['notes'].count(old)==1; o['notes']=o['notes'].replace(old,new)
open(A,'w').write(yaml.safe_dump(a,sort_keys=False,width=100,allow_unicode=True))
E
uv run --no-project --with pyyaml python $TMPDIR/ed2.py
cat > $TMPDIR/ck.py <<'E'
import json,yaml,subprocess,re
A='attempts/stevenson-2020-01.yaml'; a=yaml.safe_load(open(A)); b=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+A]))
print('outcomes same:',[(o['claim'],o['outcome'],o.get('measured')) for o in a['outcomes']]==[(o['claim'],o['outcome'],o.get('measured')) for o in b['outcomes']])
print('rounds',len(a['verifications']),[len(v['results']) for v in a['verifications']],'findings',len(a['findings']))
C=json.load(open('entries/stevenson-2020/reproduce_stevenson_2020.ipynb'))['cells']
S=''.join(C[125]['source']); print('findings not in summary:',[i for i,f in enumerate(a['findings'],1) if f['statement'] not in S])
print('outputs stored:',sum(bool(c.get('outputs')) for c in C))
for n,t in (('yaml',open(A).read()),('nb',''.join(''.join(c['source']) for c in C)),('readme',open('entries/stevenson-2020/README.md').read())):
    print(n,'em dash',t.count('\u2014'),'rather',len(re.findall(r'\brather\b',t)))
E
(python tools/entry.py all entries/stevenson-2020 > $TMPDIR/all.log 2>&1; echo exit $? >> $TMPDIR/all.log) &
uv run --no-project --with pyyaml python $TMPDIR/ck.py &
wait; tail -4 $TMPDIR/all.log
python3 - <<'E'
import json
C=json.load(open('executed/stevenson-2020/reproduce_stevenson_2020.ipynb'))['cells']
for i in (12,37,44,87):
    print('==',i); print(''.join(''.join(o.get('text',[])) for o in C[i]['outputs'])[-1500:])
print(''.join(C[88]['source']))
E
git status --short | grep -v '^??'; date -u
```

```
outcomes same: True
rounds 2 [38, 38] findings 15
findings not in summary: []
outputs stored: 0
yaml em dash 0 rather 0
nb em dash 0 rather 0
readme em dash 0 rather 0
Installed kernelspec registry-stevenson-2020 in executed/stevenson-2020/.venv/share/jupyter/kernels/registry-stevenson-2020
0 error(s)
pass  reproduce_stevenson_2020.ipynb  (32 s)
exit 0
== 12
    variable   group  n    mean  ci_low  ci_high
diary_energy WS-diet 53 10244.7  9486.2  11003.3
diary_energy control 51  8836.7  7921.8   9751.5
Table 2: WS-diet 10127.4 (9338.9 to 10916.3), control 8548.8 (7745.1 to 9292.5); Results: p = 0.003
p implied by the printed means and half the width of each printed interval: 0.0050
p implied by the printed means and the wider side of each printed interval: 0.0059
{'t': 2.3865, 'p': 0.0189, 'd': 0.4681}

[... 111 more lines not kept]
```

**Agent**

**Round 2 is answered and recorded, and no outcome changed.** The verifier agreed with all 38: 29 reproduced, 3 not reproduced and 6 blocked. I proposed no changes, so a third round is not needed. The entry re-ran cleanly (0 errors, notebook passes in 32 s), and I updated the conclusions to match the new outputs.

**Outputs added**
- **Diary values:** the notebook now prints all 12 group means beside Table 2. All six WS-diet means differ from the paper, and so do the control means for energy and protein. All remain within tolerance.
- **Energy covariate:** the three-rating effect is now also run with the group difference in energy removed. The effect size d is then 0.376 to 0.379, against 0.372 without the covariate and 0.455 to 0.551 with it as entered.
- **Undocumented columns:** the notebook now prints the wanting and liking column names and means, and the gender codes.

**Text corrected**
- **Questions for the authors (finding 15):** it no longer says the answers change nothing. A different test could change the "not reproduced" results for fullness and alertness, and both claims now say so.
- **Diary reservation:** it now covers all the diary measures and the p-value for sugar (0.0042, where the paper prints 0.003). It also appears under the macronutrient claim.
- **Extrapolation:** this is now worded as our interpretation of the energy adjustment.
- **Random omissions:** the 44 to 64% rate is now stated as applying to each of the three results separately.
- **Smaller fixes:**
  - The breakfast liking result gives p for both types of sums of squares.
  - Finding 2 says what settles each column's direction.
  - Finding 8 names the cells that show its effect.
  - The README no longer gives a run time.
  - The round 1 entry notes that its cell numbers are those of the first notebook.

**Not done, and why**
- **No reader question:** the verifier found no misreading of the paper that affects a test.
- **No `findings` block for round 2:** no finding is rated critical. The verifier would raise none, and I changed no severity.
- **Diary mismatch unexplained:** in a check outside the notebook, leaving out any one or two WS-diet participants did not reproduce the printed means. This is not in the record.

## End of run

21 turns, 4 minutes, $1.58 at API prices, result: success.
