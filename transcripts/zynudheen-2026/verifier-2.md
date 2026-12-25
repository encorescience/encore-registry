# zynudheen-2026 · verifier-2 · run 49000099671

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 380
drwxr-xr-x 6 runner runner    4096 Dec 12 17:07 .
drwxr-xr-x 8 runner runner    4096 Dec 12 17:07 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 16:51 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 16:51 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 17:07 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 17:07 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 16:51 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 16:51 .github
-rw-r--r-- 1 runner runner       0 Dec 12 17:07 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 16:51 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 16:51 .mcp.json
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; cat zynudheen-2026-01.yaml
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/bevu8kwkj.txt

Preview (first 2KB):
# Aliyam Veetil Zynudheen et al. (2026) from dandiset 002133

Tests the findings of [Aliyam Veetil Zynudheen et al. (2026)](https://doi.org/10.3389/fphys.2026.1898182)
on [DANDI:002133](https://dandiarchive.org/dandiset/002133/0.261207.1523), version 0.261207.1523,
which holds the sorted spike times of mushroom body output neuron units recorded with tetrodes in
the vertical lobe of 45 honeybees, during light, odour and light-odour compound stimuli.

| Claim | Outcome |
|---|---|
| 140 units from 43 bees | Reproduced |
| Recording depths 108.3 to 226.1 um | Reproduced |
| Response categories (20% light, 34% odour, 11% bimodal, 30% none, 7 compound only) | Not reproduced |
| Units with a compound response (15 bimodal, 18 light, 39 odour) | Partially reproduced (assumed) |
| Bimodal MBONs show enhancement and suppression, rarely additivity | Reproduced (assumed) |
| Bimodal latencies: compound as fast as light, odour slower | Reproduced (assumed) |
| Unimodal contrasts: 17 near 0, 29 decreased, 24 increased | Partially reproduced (assumed) |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat zynudheen-2026.yaml
```

```
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
# and 2.10), the figure legends or the supplement, and the details they leave open are named in
# the criteria.
#
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat zynudheen-2026-01.yaml
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/bugid92ke.txt

Preview (first 2KB):
schema_version: 3
id: zynudheen-2026-01
datasets:
- archive: dandi
  id: "002133"
  version: 0.261207.1523
  doi: 10.48324/dandi.002133/0.261207.1523
  relation: primary
paper: doi:10.3389/fphys.2026.1898182
date: 2026-12-12
entry: zynudheen-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/bugid92ke.txt"
}
```

```
1	schema_version: 3
2	id: zynudheen-2026-01
3	datasets:
4	- archive: dandi
5	  id: "002133"
6	  version: 0.261207.1523
7	  doi: 10.48324/dandi.002133/0.261207.1523
8	  relation: primary
9	paper: doi:10.3389/fphys.2026.1898182
10	date: 2026-12-12
11	entry: zynudheen-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 516 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_zynudheen_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    if c['cell_type']=='markdown':
        print(f"=== [{i}] MD\n{src}\n")
    else:
        out=''
        for o in c.get('outputs',[]):
            if 'text' in o: out+=''.join(o['text'])
            elif 'data' in o and 'text/plain' in o['data']: out+=''.join(o['data']['text/plain'])
        print(f"=== [{i}] CODE (src {len(src)} chars) first line: {src.splitlines()[0] if src else ''}\n--- out:\n{out}\n")
E
```

```
<persisted-output>
Output too large (177.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/b6nwvq0zm.txt

Preview (first 2KB):
=== [0] MD
# Reproducing Aliyam Veetil Zynudheen et al. (2026) from dandiset 002133

Paper: Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler and Strube-Bloss (2026), "Form
informs function: innervation patterns of projection neurons correspond to response profiles of
mushroom body output neurons during olfactory-visual integration", Frontiers in Physiology,
doi:10.3389/fphys.2026.1898182.

Dataset: [DANDI:002133](https://dandiarchive.org/dandiset/002133/0.261207.1523), version
0.261207.1523 (doi:10.48324/dandi.002133/0.261207.1523).

Why this version. The paper cites no version. Two versions are published, 0.261207.1508 and
0.261207.1523, both from 2026-12-07. Their 45 assets are the same files (the same asset
identifiers, paths and sizes; checked below); their metadata differ only in the order and roles
of the contributors. The most recent, 0.261207.1523, is pinned, as the protocol asks when no
version is cited and no earlier one fits the claims file better.
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/b6nwvq0zm.txt",
 "limit": 700
}
```

```
1	=== [0] MD
2	# Reproducing Aliyam Veetil Zynudheen et al. (2026) from dandiset 002133
3	
4	Paper: Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler and Strube-Bloss (2026), "Form
5	informs function: innervation patterns of projection neurons correspond to response profiles of
6	mushroom body output neurons during olfactory-visual integration", Frontiers in Physiology,
7	doi:10.3389/fphys.2026.1898182.
8	
9	Dataset: [DANDI:002133](https://dandiarchive.org/dandiset/002133/0.261207.1523), version
10	0.261207.1523 (doi:10.48324/dandi.002133/0.261207.1523).
11	
12	Why this version. The paper cites no version. Two versions are published, 0.261207.1508 and
13	0.261207.1523, both from 2026-12-07. Their 45 assets are the same files (the same asset
14	identifiers, paths and sizes; checked below); their metadata differ only in the order and roles
15	of the contributors. The most recent, 0.261207.1523, is pinned, as the protocol asks when no
16	version is cited and no earlier one fits the claims file better.
17	
18	Text the claims file was written from: the version of record (Europe PMC JATS text, the
19	publisher's PDF for the equations) and the Supplementary Material (DataSheet1.pdf). The claims are
20	in `claims/zynudheen-2026.yaml`.
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/b6nwvq0zm.txt",
 "offset": 700,
 "limit": 600
}
```

```
700	26            50 ms  a      own    c      2   2            NaN         NaN          NaN          NaN          NaN     NaN     NaN     NaN       NaN       NaN       NaN     NaN     NaN     NaN         NaN
701	27            50 ms  a   either    a      2   2            NaN         NaN          NaN          NaN          NaN     NaN     NaN     NaN       NaN       NaN       NaN     NaN     NaN     NaN         NaN
702	28            50 ms  a   either    b      2   2            NaN         NaN          NaN          NaN          NaN     NaN     NaN     NaN       NaN       NaN       NaN     NaN     NaN     NaN         NaN
703	29            50 ms  a   either    c      2   2            NaN         NaN          NaN          NaN          NaN     NaN     NaN     NaN       NaN       NaN       NaN     NaN     NaN     NaN         NaN
704	30            50 ms  b      own    a     24  21           9.61      0.0082       1.7619       2.5476       1.6905  0.0281  0.9706  0.0144    0.0155    0.7527    0.0889  0.1027  0.1800  0.1221         not
705	31            50 ms  b      own    b     24  24           5.81      0.0548       1.7708       2.3958       1.8333  0.0732  0.9740  0.1199    0.0010    0.4534    0.0340  0.0756  0.1656  0.1045         not
706	32            50 ms  b      own    c     24  24          14.08      0.0009       1.5208       2.5833       1.8958  0.0006  0.3919  0.0440    0.0001    0.0718    0.0788  0.0833  0.1820  0.1331  reproduced
707	33            50 ms  b   either    a     26  21           9.61      0.0082       1.7619       2.5476       1.6905  0.0281  0.9706  0.0144    0.0155    0.7527    0.0889  0.1027  0.1800  0.1221         not
708	34            50 ms  b   either    b     26  26           3.31      0.1907       1.8654       2.2885       1.8462  0.2721  0.9973  0.2412    0.0081    0.6366    0.0832  0.0842  0.1585  0.1061         not
709	35            50 ms  b   either    c     26  26           9.34      0.0094       1.6346       2.4615       1.9038  0.0077  0
[... 590 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c8fc6dfa-8d39-4ceb-ab2e-80b0652b54f3/tool-results/b6nwvq0zm.txt",
 "offset": 1300
}
```

```
1300	7             20 ms  b   either       22       45        0.0355        0.1780         0.0000          True
1301	8             50 ms  a      own        5       35        0.0210        0.1450         0.0006          True
1302	9             50 ms  a   either        5       35        0.0210        0.1450         0.0006          True
1303	10            50 ms  b      own       20       53        0.0090        0.1580         0.0000          True
1304	11            50 ms  b   either       20       53        0.0090        0.1580         0.0000          True
1305	12           100 ms  a      own        3       44        0.0290        0.1015         0.0053          True
1306	13           100 ms  a   either        3       44        0.0290        0.1015         0.0053          True
1307	14           100 ms  b      own        6       57        0.0510        0.1180         0.0261          True
1308	15           100 ms  b   either        6       57        0.0510        0.1180         0.0261          True
1309	16     stored rates  a      own        3       17        0.0010        0.1540         0.0035          True
1310	17     stored rates  a   either        3       17        0.0010        0.1540         0.0035          True
1311	18     stored rates  b      own       20       45        0.0305        0.1740         0.0000          True
1312	19     stored rates  b   either       20       45        0.0305        0.1740         0.0000          True
1313	all responses, main reading: median latency light 0.058 s (n 65), odour 0.186 s (n 101)
1314	
1315	
1316	=== [50] MD
1317	**Result: reproduced.** With the adopted reading the median light latency of unimodal light MBONs
1318	is 0.031 s (20 rows) against 0.174 s for the odour latency of unimodal odour MBONs (44 rows),
1319	Mann-Whitney p < 0.0001; every reading, with either compound selection, gives a lower light
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_zynudheen_2026.ipynb'))
for i in (24,55):
    print(f"=== [{i}]\n"+''.join(nb['cells'][i]['source']))
E
grep -n "def simulate" -A60 mbon.py | head -90
```

```
=== [24]
# The same categories with every onset moved 0.5 s earlier (sigma from -0.9 to -0.5 s, test in -0.5 to -0.1 s,
# before any stimulus): how many units each category gets from threshold crossings that are not responses
sh6 = paper_units(shifted)
rows = []
for R in RS:
    c_true = collections.Counter(CATS[(mbon.MAIN_KERNEL, R)][1])
    c_null = collections.Counter(mbon.categories(mbon.response_matrix(sh6, R)))
    for k in ["unimodal light", "unimodal odour", "bimodal", "non-responsive", "compound only"]:
        rows.append(dict(R=R, category=k, true_onsets=c_true[k], onsets_minus_0_5s=c_null[k]))
chance = pd.DataFrame(rows).pivot(index="category", columns="R", values=["true_onsets", "onsets_minus_0_5s"])
print("authors' kernel, 140 units:")
print(chance.to_string())
print("responding unit-stimulus pairs of the 140 units, R(b): true onsets", int(paper_units(main).resp_b.sum()),
      "| onsets 0.5 s earlier", int(sh6.resp_b.sum()), "of", len(sh6))

=== [55]
def seed_of(claim):
    return zlib.crc32(f"zynudheen-2026/{claim}".encode())

[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 25,200p README.md
```

```
"Assumed" marks an outcome that rests on a method choice the paper leaves open: the kernel width,
the response test, the AUC window, which compound responders form the bimodal group (for the
bimodal latencies), or, for the model, reading "only during the compound" as "only in the compound
condition" (the model's basal ring KCs also respond after the compound's offset). The notebook
shows every reading.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper links no code. The rate kernel is the one the files' own description gives for the
authors' script, and the rate computed from the spike times matches the authors' stored rates.
Under every reading, 30 or 31 of the 140 units come out bimodal, about twice the paper's 15 to 18,
so the groups of the later claims are larger than the paper's. With the onsets moved 0.5 s
earlier the response test makes about 5 units bimodal by chance, and most bimodal units cross the
threshold by a small margin; computing the threshold from single trials leaves 118 to 137 units
non-responsive.

Checks made in the notebook: the two published versions hold the same files; trial counts (80 per
bee, 10 per stimulus), stimulus labels, onset intervals (62.9 to 63.1 s) and the stored depth
against Table S2; that spike times lie within the stored trial windows; the helper's rate against
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; f=10.3389-fphys.2026.1898182.txt; for p in "140 units from 43" "0.6273" "0.3711" "0.1489" "Seventeen" "only respond during" "34%" "rarely" "0.0005" "few neurons also" "random integer"; do echo "--- $p"; grep -o ".\{0,200\}$p.\{0,200\}" $f | head -3; done
```

```
--- 140 units from 43
y an individual neuron and therefore called a ‘unit’. The timestamps of all spikes obtained from an individual unit were further analysed in MATLAB (version R2022b, MathWorks). In total, we extracted 140 units from 43 animal preparations.
R2022b, MathWorks). In total, we extracted 140 units from 43
--- 0.6273
ound with the latencies induced by the single elements revealed that the fast light response dominated the compound-induced latency, since there was no difference between compound and light (p value: 0.6273, post-hoc test: Tukey-Kramer Test), but a significantly slower response was induced by the odour stimulus (p value: 0.0005, post-hoc test: Tukey-Kramer Test) ( Figure 4B ).
and light (p value: 0.6273, post-hoc test: Tukey-Kramer Test), but a
--- 0.3711
ues of -0.05 and +0.05, respectively. The boxplot below illustrates the distribution of the contrasts. (B) Latencies of light- and compound-induced responses in unimodal light MBONs (Friedman test, p=0.3711; n.s.) and (C) latencies of odour- and compound-induced responses in unimodal odour MBONs (Friedman test, p= 0.1489; n.s.) were not different.
ues of -0.05 and +0.05, respectively. The boxplot below illustrates the distribution of the contrasts. (B) Latencies of light- and compound-induced responses in unimodal light MBONs (Friedman test, p=0.3711; n.s.) and (C) latencies of odour- and compound-induced responses in unimodal odour MBONs (Friedman test, p= 0.1489; n.s.) were not different.
light- and compound-induced responses in unimodal light MBONs (Friedman test, p=0.3711; n.s.) and (C) latencies of odour- and compound-
--- 0.1489
 of light- and compound-induced responses in unimodal light MBONs (Friedman test, p=0.3711; n.s.) and (C) latencies of odour- and compound-induced responses in unimodal odour MBONs (Friedman test, p= 0.1489; n.s.) were not different.
 of light- and compound-induced responses in unimodal light MBONs (Friedman test, p=0.3711; n.s.) and (C) latencies of odour- 
[... 24 more lines not kept]
```

**Agent**

**Verifier report, round 2: zynudheen-2026-01**

**1. Outcomes and assumptions**

The claims file has 15 claims and the attempt record has 15 outcomes: 9 reproduced, 2 partially_reproduced and 2 not_reproduced, plus 3 model outcomes counted among the reproduced. I agree with all 15.

- **No assumption needed:** methods-units-bees, supp-table-s2-depth, fig3c (no reading matches), fig5b (every rows-(a) reading gives p ≥ 0.05, cell 45), fig5bc (every reading has a lower light median, cell 49), fig7 and fig8. None of these is marked `assumed`.
- **`assumed: true`, all stated and reasonable:**
  - methods-compound-responders: kernel and R(b).
  - fig4a: R(b). The deviation also lists the AUC window, but every R(b) reading passes under both A readings.
  - fig4b: kernel, R(b) and the own-element selection.
  - fig5a-counts: kernel, R(b) and AUC window.
  - fig5a-both-directions: R(b).
  - fig5c: kernel.
  - fig3a: kernel.
  - figs2: "only during the compound" read as "in the compound condition".
- **figs2:** the claims file's wording can fairly be read the stricter way, by time. The record says so openly, and under that reading the claim fails. Acceptable.
- **fig3a:** the record says the outcome rests on the kernel because "the 100 ms kernel meets the whole criterion". The 20 ms kernel with R(b) at the 0.25 variant also passes (cell 52, row 9: 0.008 vs 0.000). My round-1 report missed this too. It does not change the outcome.

**2. Sentences the outputs do not support**

- **README:** "Under every reading, 30 or 31 of the 140 units come out bimodal." Only under every R(b) reading. R(a) gives 1 to 9 bimodal units and the single-trial readings give 0 or 1 (cell 22).
- **README:** "onset intervals (62.9 to 63.1 s)". Cell 5 prints 62.89 to 64.76 s.
- **README:** "about nine minutes". Cell 64 prints 7.1 min. Trivial.
- **Cell 26:** "Under R(a) 98 to 110 units are non-responsive at the three narrower kernels." The 50 ms kernel gives 89 (cell 22, row 16). The record's "68 to 110" is correct.
- **Cell 26:** "only the non-responsive share, under the second bimodal reading (28%), is within tolerance." 27.1% is also within 30 ± 3 under the first reading; cell 22 rows 2 and 3 both mark it within.
- **Cell 26, the record's finding 4 and the notebook Summary:** the stored rates give "the same counts"/"the same categories". Cell 22 row 34 gives 24/38/31/37/10 against 24/37/31/38/10, which is close but not the same.
- **Cell 40 and the record's fig5a notes:** "with A(a) at most one count is [within tolerance] … so the outcome rests on the AUC reading."
  - Cell 39, rows 97 (100 ms, R(a), pairs b) and 104 (100 ms, R(b), pairs a), are A(a) readings with 2 of 3 counts within tolerance, which is partial.
  - The record's own next sentence ("The 100 ms kernel … also gives two of three counts") refers to these A(a) rows.
  - The statement holds only for the adopted kernel.
- **Everything else checks out** against cells 5–63. This covers all other "**Result:" sentences, the Summary, the record's notes, the model numbers, and the KC_br offset numbers. The onset and offset peaks are equal because the PNs reach steady state, which is consistent with Equation 1.
- **My round-1 reasons:** the `verifications` block states them faithfully in its own words, for all 15 claims and problems 1 to 11.

**3. Round-1 points**

**Resolved:**
- **Problem 1:** single-trial sigma is now run (cells 22, 28, 39, 42).
- **Problem 2:** the chance-crossing control is applied to the categories (cell 24) and interpreted in cell 26: about 5 of 31 bimodal units come from chance.
- **Problem 5:** the kernel is now recorded as an assumption, with its reason.
- **Problem 6:** stated as a deviation.
- **Problem 7:** the kernels are called nominal and their actual SDs are printed (cell 7).
- **Problem 8:** stated as a deviation.
- **Problems 9, 10 and 11:** no change was needed.
- **Section C:** the kernel description is printed (cell 7), there is a per-unit bimodal table (cell 25), and the KC_br offset trace is shown (cell 55).

**Remaining items that bear on a conclusion (all disclosed):**
- **Problem 3, group sizes:** neither compound selection matches the paper's groups (27 or 28 bimodal units against 15), so fig4a, fig4b and fig5 are tested on different populations.
- **Problem 4, fig4b:** "reproduced" holds in 4 of 30 combinations, never under rows (a) at the adopted kernel, with p = 0.0009 against a 0.001 cutoff (cell 36). The criterion allows it, but the outcome is fragile.
- **fig5a "rests on the AUC reading":** misstated, as quoted in part 2.
- **Figure values:** still unavailable.

**4. Critical findings**

No finding in the attempt record is rated `critical`.
- **Findings 1 and 2** are rated minor, and their cells show what they state:
  - Finding 1, cell 12: bee038 has 4 units and bee039 has 2; 146 against 140.
  - Finding 2, cell 13: 8 stimuli, 80 trials, 82.9 min.
  
  Minor is right for both. The data are not wrong: the extra stimuli are labelled correctly, and the extra bees are visible by comparison with Table S2.
- **Findings 3 to 7** have no severity: one paper inconsistency and four questions for the authors.
- **Cell 10** finds no unit deposited twice, and cell 7 shows the rates on one clock (lag 0).

## End of run

13 turns, 2 minutes, $1.37 at API prices, result: success.
