# feyerabend-2026 · author-answers · run 52406968207

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/feyerabend-2026 paper claims questions attempts 2>/dev/null | head -80; cat questions/feyerabend-2026.yaml; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/535159b7-1ff5-42db-86bc-67b2e972eb00/tool-results/bkrqhdioo.txt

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
Mon Dec 28 23:36:08 UTC 2026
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
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; sed -n 40,330p docs/protocol.md
```

**Agent calls Bash**

```bash
sed -n 330,819p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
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
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/feyerabend-2026 | head -60; ls -la paper; cat attempts/feyerabend-2026-02.yaml; ls attempts/feyer* claims/feyer* executed | grep -i feyer
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/535159b7-1ff5-42db-86bc-67b2e972eb00/tool-results/b47ftzpuy.txt

Preview (first 2KB):
entries/feyerabend-2026:
total 296
drwxr-xr-x   2 runner runner   4096 Dec 28 23:18 .
drwxr-xr-x 701 runner runner  24576 Dec 28 23:18 ..
-rw-r--r--   1 runner runner   4740 Dec 28 23:18 README.md
-rw-r--r--   1 runner runner    998 Dec 28 23:18 entry.yaml
-rw-r--r--   1 runner runner  45547 Dec 28 23:18 marmo.py
-rw-r--r--   1 runner runner 118140 Dec 28 23:18 reproduce_feyerabend_2026.ipynb
-rw-r--r--   1 runner runner     84 Dec 28 23:18 requirements.in
-rw-r--r--   1 runner runner  82836 Dec 28 23:18 requirements.lock.txt
total 2396
drwxr-xr-x  2 runner runner    4096 Dec 28 23:35 .
drwxr-xr-x 21 runner runner    4096 Dec 28 23:36 ..
-rw-r--r--  1 runner runner 2333568 Dec 28 23:35 10.1038-s41467-026-73734-5.supp-41467_2026_73734_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner  106835 Dec 28 23:35 10.1038-s41467-026-73734-5.txt
schema_version: 3
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A75 'id: fig5b-adaptation' claims/feyerabend-2026.yaml; echo; tail -40 claims/feyerabend-2026.yaml; echo =====; grep -n 'id:\|claim:\|outcome:\|assumed\|fig5b\|adaptation' attempts/feyerabend-2026-02.yaml; ls -la executed | grep -i feye; ls executed/feyerabend-2026
```

```
858:- id: fig5b-adaptation
859-  statement: The adaptation ratio was higher in LPFC than V1 for EXC (0.775 against 0.67), higher in
860-    V1 than LPFC for FSI (0.585 against 0.46), and did not differ for NFSI.
861-  source: Results, Differences in burst firing and adaptation, paragraph 1; Figure 5B; Table 1
862-  quote: This was the case for EXC neurons; adaptation ratios in LPFC were higher than in V1.
863-    However, this relationship was inverted in FSI neurons; adaptation ratios were significantly
864-    higher in V1 than in LPFC (0.46 vs. 0.585, adj. p = 0.012). Again, we found no differences
865-    between areas for NFSI.
866-  statistics:
867-  - about: EXC
868-    test: two-sided Wilcoxon rank-sum
869-    statistic: rank-biserial r = -0.214
870-    p: 0.009
871-    corrected: Benjamini-Hochberg
872-    n: 94 LPFC and 99 V1 EXC cells
873-  - about: FSI
874-    test: two-sided Wilcoxon rank-sum
875-    statistic: rank-biserial r = 0.440
876-    p: 0.012
877-    corrected: Benjamini-Hochberg
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feyerabend-2026/README.md entries/feyerabend-2026/entry.yaml; python3 - <<'E'
import json
nb=json.load(open('entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); t=c['metadata'].get('tags')
    hit=any(k in s.lower() for k in ['adaptation','question','reader'])
    print('####',i,c['cell_type'],c.get('id'),t,len(s),'HIT' if hit else '')
    if hit: print(s[:6000])
E
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/535159b7-1ff5-42db-86bc-67b2e972eb00/tool-results/bhd2ld019.txt

Preview (first 2KB):
# Feyerabend, Pommer et al. (2026) from dandiset 001776

Tests the findings of [Feyerabend, Pommer et al. (2026)](https://doi.org/10.1038/s41467-026-73734-5) on
[DANDI:001776](https://dandiarchive.org/dandiset/001776/0.261007.1914), which holds patch-clamp recordings of 483 neurons from the
lateral prefrontal cortex (LPFC) and V1 of 51 marmosets, with 24 reconstructions. EXC are excitatory cells, FSI fast-spiking
interneurons and NFSI other interneurons.

| Claim | Outcome |
|---|---|
| Cells can be given the paper's cell type and area | Partially reproduced (on an assumption) |
| 483 neurons passed quality control, 269 in LPFC and 214 in V1 | Reproduced |
| 33 male and 18 female animals, median age 5.08 years | Reproduced |
| In the shared UMAP, spiny cells lie with mouse EXC and aspiny cells form two groups | Reproduced (on an assumption) |
| UMAP features classify marmoset cells better than raw features | Not reproduced (on an assumption) |
| Raw features classify mouse cells better than UMAP features | Reproduced (on an assumption) |
| Human cells are classified less well, equally by both feature sets | Partially reproduced (on an assumption) |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'adapt' paper/*.txt entries/feyerabend-2026/marmo.py | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,60p attempts/feyerabend-2026-02.yaml; sed -n 208,232p attempts/feyerabend-2026-02.yaml; sed -n 430,475p attempts/feyerabend-2026-02.yaml; sed -n 620,900p attempts/feyerabend-2026-02.yaml; sed -n 1465,1545p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); t=c['metadata'].get('tags')
    print('####',i,c['cell_type'],t,len(s), s[:80].replace('\n',' | '))
E
```

```
#### 0 markdown None 4842 # Reproducing Feyerabend, Pommer et al. (2026) from DANDI:001776 |  | Paper: Feyerab
#### 1 code None 1085 import zlib, warnings | import numpy as np, pandas as pd | import matplotlib.pyplot 
#### 2 markdown None 386 ## Load the dataset |  | All 483 files are streamed, four at a time. `marmo.process_
#### 3 code None 638 assets = M.list_assets() | print(f"DANDI:{M.DANDISET} version {M.VERSION}: {len(as
#### 4 markdown None 112 ## Data check |  | Counts, units and ranges of every variable used, and the checks o
#### 5 code ['sanity'] 1737 print("cells by area, institution and amplifier"); print(d.groupby(["area", "ins
#### 6 code None 1770 # Is the table's pulse the pulse in the stimulus trace, in time and in size? (ev
#### 7 markdown None 946 What the checks show: |  | - All responses are in volts and every long pulse lasts 1
#### 8 markdown None 800 ## Link between the dataset and the paper's cells |  | > **etype-labels** (link clai
#### 9 code ['claim:etype-labels'] 1761 row, score, second = M.match_cells(P, d) | L = d.iloc[row].reset_index(drop=True) 
#### 10 code ['claim:etype-labels'] 1103 n = pd.crosstab(L.etype, L.area).loc[["EXC", "NFSI", "FSI"], ["LPFC", "V1"]] | pri
#### 11 markdown None 791 **Result: the match holds.** All 464 cells of the Source Data match one file eac
#### 12 markdown None 123 ## Cohort |  | > **cohort-qc**. Of 535 neurons recorded in 51 marmosets, 483 passed 
#### 13 code ['claim:cohort-qc'] 878 print("recorded location:", d.location.value_counts().to_dict()) | ok = [check("ne
#### 14 markdown None 370 **Result: reproduced.** 483 neurons, 269 in LPFC and 211 in V1, from 51 animals.
#### 15 markdown None 132 > **cohort-subjects**. The 51 marmosets were 33 male and 18 female, with a media
#### 16 code ['claim:cohort-subjects'] 879 a = d.groupby("subject_id").agg(sex=("sex", "first"), sexes=("sex", "nunique"), 
#### 17 markdown None 207 **Result: reproduced.** 33 male and 18 female, median age 5.08 years, minimum
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/feyerabend-2026/README.md | sed -n 28,80p; cat entries/feyerabend-2026/entry.yaml executed/feyerabend-2026/result.json; ls executed/feyerabend-2026/handover; tail -40 docs/agents/author-answers.md; head -60 claims/feyerabend-2026.yaml
```

```
| EXC dendritic surface rises with action potential width and capacitance | Partially reproduced |
| Mixed model of EXC action potential width | Reproduced (on an assumption) |
| FSI input resistance and action potential width correlate | Reproduced |
| In NFSI they do not | Reproduced |
| Sag ratio is higher in V1 for all three types | Reproduced |
| Burst index is higher in LPFC for EXC and FSI | Not reproduced |
| Burst index falls from EXC to NFSI to FSI | Partially reproduced |
| Adaptation is higher in LPFC for EXC and in V1 for FSI | Reproduced (on an assumption) |
| Burst index and adaptation correlate in V1 EXC, not in LPFC EXC or in FSI | Partially reproduced |
| 3 of 22 LPFC FSI burst at rheobase, none in V1 | Partially reproduced |
| FSI burst index rises with latency and with the trough after the spike | Partially reproduced |
| A passive model explains rheobase | Reproduced |
| Its residuals fall with burst index in FSI and rise in EXC | Partially reproduced |
| Seven further area differences of Table 1 | Partially reproduced |
| LPFC EXC have longer dendrites | Partially reproduced |
| LPFC EXC have more dendritic endings | Partially reproduced |
| LPFC EXC somata lie deeper | Blocked: data missing |
| Soma depth correlates with basal length | Blocked: data missing |
| LPFC FSI have larger axons | Blocked: data missing |
| FSI dendrites do not differ | Blocked: data missing |
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,95p claims/feyerabend-2026.yaml; python3 - <<'E'
import json
nb=json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
src=json.load(open('entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
print([i for i,(a,b) in enumerate(zip(nb['cells'],src['cells'])) if ''.join(a['source'])!=''.join(b['source'])],len(nb['cells']),len(src['cells']))
for i in [0,7,46,47,75,76,77,79,80,101,102,103,141]:
    c=nb['cells'][i]
    print('####',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('>>>',''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])))
E
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/535159b7-1ff5-42db-86bc-67b2e972eb00/tool-results/bciynv0ja.txt

Preview (first 2KB):
# Details the paper and code leave open, named in the claims that use them:
# - Input resistance. Table 1 says "R in"; the Figure 2 legend calls Rin the input resistance at
#   steady state (RinSS); the rheobase model uses RinHD (highest deflection). Readings: RinSS,
#   RinHD (both from getRin.m).
# - Burst index. Methods and Supplementary Table 2: 1 minus the first ISI over the mean of the
#   remaining ISIs of the hero sweep. MATFX getAPTrainParams.m halves the first ISI
#   (1 - (ISI1/2)/mean(ISI2..n)). The Methods come first; the code's is a variant.
# - Hero sweep. Supplementary Table 2: the sweep closest to 65% of the sweep with maximal rate.
#   MATFX LPsummary.m: among passing suprathreshold sweeps up to the one with maximal rate, the
#   sweep whose rate is closest to 0.65 times the range of rates (or, when the rheobase rate is
#   below 10, closest to half the maximum after subtracting the minimum), with fallbacks. The code
#   is followed as the implementation of the Supplementary Table 2 wording.
# - "adap. index" (Table 1) or "adaptation ratio" (Results). Readings: (a) AdaRatB1BLast, the
#   spike count of the last non-empty of 13 bins over that of the first bin, summed over sweeps
#   up to the one of maximal rate (Supplementary Table 2 "adaptation ratio (last bin)",
#   LPsummary.m); (b) AdaIdx, the adaptation index of the hero sweep without the first ISI
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 369p paper/*.txt; sed -n 415,425p paper/*.txt | grep -o '.\{400\}adaptation.\{300\}'; grep -n -i -B3 -A3 'burst index' paper/*.txt | sed -n '/^1[34]/p'; grep -n '1-Ratio' -B12 -A4 paper/*.txt; date -u; ls claims/ | grep feyer; python3 -c "import yaml;print(1)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
for i in [46,47,75,76,77,101,102,103]:
    c=nb['cells'][i]
    print('####',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('>>>',''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])))
E
```

```
#### 46
## Area comparisons

Cells: the 450 of layers I to III with the paper's label. Test: two-sided rank-sum test of LPFC against V1, Benjamini-Hochberg
over the three cell types of the feature. The paper's "rank-biserial correlation" is the correlation of the ranks with the
area (`r_paper`; it reproduces Supplementary Table 1 from the Source Data, checked below); the usual rank-biserial correlation is
`r_rb`. Each claim is also shown with the labels of the new classification, without the four cells the dataset puts below
layer III, on one median per animal, and leaving out one animal at a time.
#### 47
A = L[L.etype.notna()].copy()                               # the 450 cells
NAMES = dict(RinHD="Rin at the peak (RinHD, MOhm)", RinSS="Rin at steady state (RinSS, MOhm)", Rheo="rheobase (pA)", sagRat="sag ratio",
             widTP_LP="AP half-width (ms)", tau="time constant (ms)", Vrest="resting potential (mV)", lat="latency (ms)",
             medInstaRt="median instantaneous rate (Hz)", DFR_P90="DFRP90 (Hz)", DFR_IQR="DFRIQR (Hz)", fIslope="fI-slope (Hz/pA)",
             burst="burst index (Methods, hero sweep)", burst_matfx="burst index (code, first ISI halved)",
             burst_mean="burst index (mean over sweeps, as in the Source Data)", AdaRatB1BLast="(a) last bin over first bin",
             AdaIdx="(b) adaptation index", AdaRatB1B2="(c) second bin over first bin", adaptation="(d) 1 minus (a)")


def area(f, types, variants=True):
    """The comparison for a feature: main table, then the variants for the cell types of the claim."""
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
for i in [0,79,80,141]:
    c=nb['cells'][i]
    print('####',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('>>>',''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])))
E
```

```
#### 0
# Reproducing Feyerabend, Pommer et al. (2026) from DANDI:001776

Paper: Feyerabend, Pommer et al. (2026), "Intrinsic neuronal diversity as a substrate for cortical area specialization in
primate vision", Nature Communications, [doi:10.1038/s41467-026-73734-5](https://doi.org/10.1038/s41467-026-73734-5).

Dataset: [DANDI:001776](https://dandiarchive.org/dandiset/001776/0.261007.1914), version 0.261007.1914. The paper cites no
version. This is the only published one, so it is pinned.

Claims: `claims/feyerabend-2026.yaml`, written from the version of record, its supplement and the paper's code before
anyone looked at the data. Each claim below is judged by the criterion in that file.

Outside data: The paper's Source Data file (PubMed Central copy, PMC13402634, version 1) supplies the cell-type labels,
the dendritic types the files lack, and the mouse and human features of the classification. The feature code is ported from
[MATFX](https://github.com/mfeyerab/MATFX) at commit b825115519819d559fd941ffe24e8b7a54cff964.

Terms: LPFC, lateral prefrontal cortex; EXC, excitatory cells; FSI, fast-spiking interneurons; NFSI, interneurons that are not
fast-spiking; Rin, input resistance; AP, action potential.

| Claim | Finding | |
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'low adaptation\|AdaRat\|exhibit sustained' -r paper/*.txt | grep -o '.\{0,500\}low adaptation.\{0,300\}'; grep -n 'AdaRat\|AdaIdx' entries/feyerabend-2026/marmo.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,re
p='entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'
raw=open(p).read(); nb=json.loads(raw)
for ind in (1,2,4):
    for asc in (True,False):
        for nl in ("","\n"):
            if json.dumps(nb,indent=ind,ensure_ascii=asc)+nl==raw: fmt=(ind,asc,nl)
print(fmt)
def get(i): return ''.join(nb['cells'][i]['source'])
def put(i,s): nb['cells'][i]['source']=s.splitlines(True) if isinstance(nb['cells'][i]['source'],list) else s
def rep(i,a,b):
    s=get(i); assert s.count(a)==1,(i,a); put(i,s.replace(a,b))
for i in (0,141): rep(i,"| Adaptation is higher in LPFC for EXC and in V1 for FSI |","| Adaptation ratio is higher in LPFC for EXC and in V1 for FSI |")
put(75,"""> **fig5b-adaptation**. The adaptation ratio was higher in LPFC than V1 for EXC (0.775 against 0.67), higher in V1 than LPFC for FSI (0.585 against 0.46), and did not differ for NFSI.

The criterion lists readings (a) to (c) of the measure. Reading (d), 1 minus (a), is an assumption of this attempt. A reader checked
the question against the paper: the expected values and the criterion stand, "adaptation" in the claim became "adaptation ratio",
and the formula is a detail the paper leaves open. Supplementary Table 2 says "Ratio is calculated by first bin and last bin with
non-zero value", and the paper's code (LPsummary.m) divides the last bin by the first; neither subtracts from 1. The text points both ways.
"V1 FSIs exhibit sustained high firing rates, low adaptation" (Discussion) fits (a), while "increases in burst firing correlated with
increases in adaptation ratio" (Results, Differences in burst firing and adaptation, paragraph 1) fits (d). The last lines
below compare each reading with the paper's own value of each cell and with the sign of that correlation.""")
s=get(76); j=s.index("k = P.adaptation.notna()")
put(76,s[:j]+'''k = P.adaptation.notna()
print("\\nthe adaptation of the paper's Source Data (Figure 5, AdaptationRate) against each reading,", int(k.sum()), "cells")
x = A[(A.etype == "EXC") & (A.area == "V1")]
for f in ("AdaRatB1BLast", "AdaIdx", "AdaRatB1B2", "adaptation"):
    e = abs(P.adaptation - L[f])[k]
    r = stats.spearmanr(x.burst, x[f], nan_policy="omit")
    print(f"  {NAMES[f]}: within 0.006 in {np.mean(e < .006):.3f} of cells, median difference {e.median():.3g}; "
          f"rho with the burst index (Methods) in V1 EXC {r[0]:.3f} (paper 0.566)")
''')
put(77,"""**Result: reproduced, on an assumption.** As 1 minus the ratio of last to first bin (d), adaptation is 0.775 in LPFC and 0.68 in V1 for EXC (corrected p = 0.0080), 0.46 and 0.585 for FSI (p = 0.011), and does not differ in NFSI (0.50 and 0.50, p = 0.42). None of the three readings the criterion lists meets it, so the outcome rests on (d). Reading (a) gives 0.225, 0.32, 0.54 and 0.415 with the same p-values and the opposite directions, (b) shows no difference, and (c) has a difference in EXC in the opposite direction and none in FSI. The paper does not state the subtraction. The support for it is the match to the paper's own values, within 0.006 in 78.7% of 450 cells, and the positive correlation with the burst index in V1 EXC, which (a) turns negative. With the labels of the new classification the p-values are 0.093 and 0.11.""")
rep(141,"- The adaptation is taken as 1 minus the ratio the supplement defines, which is what the Source Data hold.",
"- The adaptation ratio is taken as 1 minus the ratio of last to first bin. The paper does not state the subtraction; it is assumed because the\n  Source Data agree with it in 78.7% of cells. With the ratio as the supplement and code give it, the directions of Figure 5B are reversed.")
open(p,'w').write(json.dumps(nb,indent=fmt[0],ensure_ascii=fmt[1])+fmt[2])

p='entries/feyerabend-2026/README.md'; s=open(p).read()
a="| Adaptation is higher in LPFC"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"| Adaptation ratio is higher in LPFC"))
E
python3 $TMPDIR/edit.py
grep -n 'import' <(python3 -c "
import json;print(''.join(json.load(open('entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))['cells'][1]['source']))")
grep -rln 'reader' attempts/*.yaml | wc -l; grep -A12 'id: fig5d-burst-ada' claims/feyerabend-2026.yaml | head -3; sed -n 936,965p claims/feyerabend-2026.yaml
time python tools/entry.py lock entries/feyerabend-2026 2>&1 | tail -5; date -u
```

```
(1, False, '\n')
1:import zlib, warnings
2:import numpy as np, pandas as pd
3:import matplotlib.pyplot as plt
4:import statsmodels.formula.api as smf
5:from scipy import stats
6:import marmo as M
471
- id: fig5d-burst-adaptation-correlation
  statement: Burst index and adaptation ratio correlated in V1 EXC cells (rho 0.566, n = 84) but
    not in LPFC EXC cells (rho 0.072, n = 70); in FSI the pattern was inverted, with the larger
    statistic: tau = 0.118
    p: 0.558
    n: 14 V1 FSI
  expected:
  - quantity: Spearman's rho, V1 EXC
    value: 0.566
    tolerance: 0.0566
  - quantity: Spearman's rho, LPFC EXC
    value: 0.072
[... 27 more lines not kept]
```

**Agent**

The edits are in and the lock is done. Next is the full check and run; the last one took about 27 minutes, so it fits easily in the time left.

**Agent calls Bash**

```bash
cp executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb $TMPDIR/old.ipynb; time python tools/entry.py all entries/feyerabend-2026 2>&1 | tail -30; date -u
```

```
Installed kernelspec registry-feyerabend-2026 in executed/feyerabend-2026/.venv/share/jupyter/kernels/registry-feyerabend-2026
0 error(s)
pass  reproduce_feyerabend_2026.ipynb  (2950 s)

real	49m26.901s
user	53m56.399s
sys	0m45.104s
Tue Dec 29 00:26:36 UTC 2026
```

**Agent**

The run passed, but took 49 minutes against 27 before. I'll compare every output with the earlier run and see where the time went.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,os,difflib
a=json.load(open(os.environ['TMPDIR']+'/old.ipynb'));b=json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
t=lambda c:''.join(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])) for o in c.get('outputs',[]))
from datetime import datetime as D
for i,(x,y) in enumerate(zip(a['cells'],b['cells'])):
    if x['cell_type']!='code': continue
    if t(x)!=t(y):
        print('## cell',i); print('\n'.join(l for l in difflib.unified_diff(t(x).splitlines(),t(y).splitlines(),lineterm='',n=0))[:2500])
    d=[]
    for c in (x,y):
        e=c['metadata'].get('execution',{})
        k=[e.get('iopub.execute_input'),e.get('shell.execute_reply')]
        if all(k): d.append((D.fromisoformat(k[1].replace('Z','+00:00'))-D.fromisoformat(k[0].replace('Z','+00:00'))).total_seconds())
    if d and max(d)>20: print('time cell',i,d)
E
python3 $TMPDIR/cmp.py; ls -la executed/feyerabend-2026; grep -n -i 'stamp\|def .*hash\|README' tools/entry.py | head -40; grep -n 'runtime_minutes' -r tools/*.py | head
```

```
time cell 3 [436.747541, 2171.637839]
## cell 23
--- 
+++ 
@@ -2,2 +2,2 @@
-         15             dataset       0     80           0.750      24            0.500             0.500            0.000
-         15 dataset, else paper       0    120           0.733      83            0.265             0.723            0.012
+         15             dataset       0     80           0.725      24            0.500             0.500            0.000
+         15 dataset, else paper       0    120           0.700      83            0.265             0.723            0.012
@@ -5,7 +5,7 @@
-         15 dataset, else paper    1000    120           0.700      83            0.265             0.723            0.012
-         15             dataset    2000     80           0.700      24            0.500             0.500            0.000
-         15 dataset, else paper    2000    120           0.667      83            0.265             0.735            0.000
-         15             dataset    3000     80           0.575      24            0.500             0.500            0.000
-         15 dataset, else paper    3000    120           0.542      83            0.265             0.735            0.000
-         15             dataset    4000     80           0.600      24            0.500             0.500            0.000
-         15 dataset, else paper    4000    120           0.567      83            0.265             0.723            0.012
+         15 dataset, else paper    1000    120           0.692      83            0.265             0.723            0.012
+         15             dataset    2000     80           0.725      24            0.500             0.500            0.000
+         15 dataset, else paper    2000    120           0.708      83            0.265             0.723            0.012
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/feyerabend-2026; sed -n 1,75p marmo.py; sed -n 715,1010p marmo.py; lscpu | sed -n '/Model name/p;/Flags/p' | cut -c1-1500; nproc
```

```
"""Loading and measures for DANDI:001776 (Feyerabend, Pommer et al. 2026).

Everything the notebook reuses is here: listing and streaming the files, the sweep quality control
and electrophysiological features of the paper's pipeline, the paper's Source Data file, matching
its cells to the dataset's, the classification, the statistics and the morphology.

Where the parameters come from
------------------------------
MATFX = github.com/mfeyerab/MATFX at commit b825115519819d559fd941ffe24e8b7a54cff964, the code the
paper links. Its functions are ported line by line: SweepwiseQC.m, BetweenSweepQC.m, int4APs.m,
estimatePeak.m, getSpikeParameter.m, getAPTrainParams.m, subThresFeatures.m, getRin.m, getRect.m and
LPsummary.m, with the values of Example_loadParams.m. Comments name the function a block ports.
The claims file names these files in its opening comment. Two things of the pipeline cannot be
ported. (1) The manual review of test pulses (Methods, "sweeps were flagged by manual curation"),
whose tables are not published. (2) MATLAB's own optimiser start points and robustfit; the same
models are fitted here (bisquare weights with MATLAB's documented tuning constant 4.685).
"""
import io
import json
import math
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 79,232p attempts/feyerabend-2026-02.yaml; grep -n -A45 'id: fig3d-ppv' claims/feyerabend-2026.yaml; sed -n 590,700p tools/entry.py; pwd
```

```
sed: can't read attempts/feyerabend-2026-02.yaml: No such file or directory
grep: claims/feyerabend-2026.yaml: No such file or directory
sed: can't read tools/entry.py: No such file or directory
entries/feyerabend-2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
for i in [1,3,9,21,22,23,25,26,27,30,33,36,38,39,40,41,42,44,45]:
    c=nb['cells'][i]
    print('####',i); print(''.join(c['source']))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'
```

**Agent calls Bash**

```bash
cd  sed -n 79,197p attempts/feyerabend-2026-02.yaml; grep -n -A45 'id: fig3d-ppv' claims/feyerabend-2026.yaml; sed -n 594,615p tools/entry.py
```

```
- claim: fig2b-aspiny-two-clusters
  outcome: reproduced
  notebook: reproduce_feyerabend_2026.ipynb
  output: claim:fig2b-aspiny-two-clusters
  assumed: true
  notes: With the dataset's dendritic types, 75.0% of 80 spiny cells have mouse EXC as the majority of
    their 15 nearest labelled mouse cells, and 50.0% of 24 aspiny cells lie near FSI and 50.0% near NFSI.
    Over the five seeds the spiny share is 57.5 to 75.0% and the aspiny shares do not change. With the
    paper's dendritic types where the files have none (120 spiny, 83 aspiny), the spiny share is 54.2
    to 73.3%, with 26.5% of aspiny cells near FSI. The paper's own coordinates give 54.2% and 26.5% by
    the same rule. The spiny result is a majority, not a clean match.
  deviations:
  - The paper gives no measure; the nearest-neighbour rule is the criterion's assumption.
  - The embedding holds 68 of the 401 human cells, as the Source Data give features for no others.
  - The scaling of the features is recovered from cells with raw and scaled values in the Source Data,
    as its constants are not given.
  - All 278 Goettingen files lack a dendritic type, so the main result rests on Western cells.
- claim: fig3b-marmoset-umap-better
  outcome: not_reproduced
  notebook: reproduce_feyerabend_2026.ipynb
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))
for i in [1,3,9,21,22,23,25,26,27,30,33,36,38,39,41,42,45]:
    c=nb['cells'][i]
    print('####',i); print(''.join(c['source']))
E
```

```
#### 1
import zlib, warnings
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy import stats
import marmo as M

warnings.simplefilter("ignore")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
seed = lambda claim: zlib.crc32(("feyerabend-2026/" + claim).encode())
EXTRA = (0, 1000, 2000, 3000, 4000)                     # the claim's seed and four more
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666", "font.size": 9,
                     "xtick.color": "#666666", "ytick.color": "#666666", "text.color": "#191919"})
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def check(what, got, want, tol=None):
    """Print a value beside the paper's with the claims file's tolerance (10% unless given); True when inside."""
    tol = abs(want) * .1 if tol is None else tol
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/simd.py <<'E'
import sys,os,time,hashlib
sys.path.insert(0,'entries/feyerabend-2026')
import marmo as M, numpy as np
# synthetic, so only the machine-dependence is tested
r=np.random.default_rng(0); Y=np.r_[r.normal(0,1,(1200,16)),r.normal(1.5,1,(800,16))]
t=time.time(); E=M.embed(Y,np.arange(1900),np.arange(1900,2000),3,.25,5)
X=r.normal(size=(2000,29)); p,_=M.ppca(X)
h=lambda a:hashlib.md5(a.tobytes()).hexdigest()[:8]
print(os.environ.get('NUMBA_CPU_NAME','native'),os.environ.get('OPENBLAS_CORETYPE','native'),'umap',h(E),E[0].round(4),'ppca',h(p),round(time.time()-t,1),'s',flush=True)
E
PY=executed/feyerabend-2026/.venv/bin/python
$PY $TMPDIR/simd.py; ( $PY $TMPDIR/simd.py &
NUMBA_CPU_NAME=generic NUMBA_CPU_FEATURES= $PY $TMPDIR/simd.py &
NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= $PY $TMPDIR/simd.py &
OPENBLAS_CORETYPE=Haswell $PY $TMPDIR/simd.py & wait )
date -u
```

```
native native umap 82f5ccc1 [17.5486  3.7599  5.0872] ppca afd32e65 2.9 s
native native umap 82f5ccc1 [17.5486  3.7599  5.0872] ppca afd32e65 4.4 s
native Haswell umap 82f5ccc1 [17.5486  3.7599  5.0872] ppca 18cf8b68 4.5 s
generic native umap 21dc8e84 [16.1336  0.5893  0.4635] ppca afd32e65 36.8 s
haswell native umap 82f5ccc1 [17.5486  3.7599  5.0872] ppca afd32e65 38.0 s
Tue Dec 29 00:27:59 UTC 2026
```

**Agent calls Bash**

```bash
PY=executed/feyerabend-2026/.venv/bin/python
grep -n -A32 'def classify_many\|def extract_all' entries/feyerabend-2026/marmo.py
P="OPENBLAS_CORETYPE=Haswell NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES="
$PY -c "import numpy as np;print(np.__version__);from numpy._core._multiarray_umath import __cpu_features__ as f,__cpu_dispatch__ as d;print(d,[k for k in d if f[k]])"
NPY="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"
( env $P $PY $TMPDIR/simd.py & env $P NPY_DISABLE_CPU_FEATURES="$NPY" $PY $TMPDIR/simd.py 2>&1 & wait )
cat > $TMPDIR/net.py <<'E'
import sys,time; sys.path.insert(0,'entries/feyerabend-2026')
import marmo as M
from concurrent.futures import ThreadPoolExecutor as T
a=M.list_assets()
print(a['size'].sum()/1e9)
for w,lo in ((1,0),(4,3),(12,20)):
    t=time.time(); n=2*w; s=sum(T(w).map(lambda u:len(M._get(u)),a.url[lo:lo+n])); print(w,'threads',round(s/1e6/(time.time()-t),1),'MB/s',flush=True)
E
timeout 100 $PY $TMPDIR/net.py; free -g | head -2; date -u
```

```
82:def extract_all(assets, workers=4):
83-    """process_url over every file, in parallel. Each file is held in memory only while it is reduced."""
84-    import multiprocessing as mp
85-    with mp.get_context("fork").Pool(workers, maxtasksperchild=40) as p:
86-        out = p.map(_job, list(zip(assets.path, assets.url)), chunksize=2)
87-    return out
88-
89-
90-def _job(a):
91-    r = process_url(a[1])
92-    r["path"] = a[0]
93-    return r
94-
95-
96:def classify_many(data, seeds, workers=4):
97-    """classify_once for every seed, in parallel."""
98-    import multiprocessing as mp
99-    with mp.get_context("spawn").Pool(workers, initializer=classifier_init, initargs=(data,)) as p:
100-        return p.map(classify_once, [int(s) for s in seeds], chunksize=2)
101-
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pin.py <<'E'
import json
p='entries/feyerabend-2026/marmo.py'; s=open(p).read()
a='''    os.environ.setdefault(_k, "1")                             # many small fits run in parallel
'''
assert s.count(a)==1
s=s.replace(a,a+'''# UMAP with one seed gives another embedding on another processor, because numba, OpenBLAS and numpy each choose
# their instructions by the processor and the last digits differ. All three are held to AVX2 here, which every
# recent x86 processor has. A standard choice, for repeatability; it must be set before numpy is first imported.
PINNED = "numpy" not in sys.modules
os.environ.update(OPENBLAS_CORETYPE="Haswell", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="", NPY_DISABLE_CPU_FEATURES=(
    "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"))
''').replace("import re\nimport time\n","import re\nimport sys\nimport time\n",1)
open(p,'w').write(s)
p='entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'; nb=json.load(open(p))
def rep(i,a,b):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(i,a); nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
rep(1,"from scipy import stats\nimport marmo as M\n","from scipy import stats\n")
rep(1,"import zlib, warnings\n","import marmo as M                                        # first: it fixes the instruction set before numpy loads\nimport zlib, warnings\n")
rep(22,'data["variants"] = False\n','data["variants"] = False\nprint("instruction set fixed before numpy was loaded:", M.PINNED)\n')
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python3 $TMPDIR/pin.py
cat > $TMPDIR/dev.py <<'E'
import sys,os,json,io,contextlib,pickle,time
if __name__=='__main__':
    os.environ['MPLBACKEND']='Agg'
    sys.path.insert(0,'entries/feyerabend-2026'); T=os.environ['TMPDIR']
    import marmo as M
    ex=M.extract_all
    def cached(a,workers=4):
        f=T+'/records.pkl'
        if os.path.exists(f): return pickle.load(open(f,'rb'))
        r=ex(a,workers); pickle.dump(r,open(f,'wb')); return r
    M.extract_all=cached
    nb=json.load(open('entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb')); g={'__name__':'nbdev'}
    upto=int(sys.argv[1]); out={}
    for i,c in enumerate(nb['cells'][:upto]):
        if c['cell_type']!='code': continue
        t=time.time(); b=io.StringIO()
        with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),f'cell{i}','exec'),g)
        out[i]=b.getvalue(); json.dump(out,open(T+'/dev.json','w'))
        if time.time()-t>10: print('cell',i,round(time.time()-t),'s',flush=True)
    print('done')
E
time executed/feyerabend-2026/.venv/bin/python $TMPDIR/dev.py 142; date -u
```

```
Exit code 143
Command timed out after 1h 6m 40s
```

**Agent**

That timed out after 67 minutes. I'll see what was saved and where it stalled.

**Agent calls Bash**

```bash
date -u; ls -la $TMPDIR; ps aux --sort=-%cpu | head -8 | cut -c1-150; free -g | head -2; python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/dev.json')); print(list(d)); print(d.get('3'), d.get('22'))
E
timeout 60 executed/feyerabend-2026/.venv/bin/python $TMPDIR/net.py
```

```
Tue Dec 29 01:37:13 UTC 2026
total 428
drwx------  3 runner runner    4096 Dec 28 23:36 -home-runner-work--temp
drwx------  3 runner runner    4096 Dec 28 23:36 -home-runner-work-encore-registry-encore-registry
drwx-----T  7 runner runner    4096 Dec 29 00:30 .
drwxrwxrwt 17 nobody nogroup   4096 Dec 29 01:37 ..
drwxr-xr-x  2 runner runner      40 Dec 29 01:37 bash-edit-diff
-rw-r--r--  1 runner runner     881 Dec 29 00:26 cmp.py
-rw-r--r--  1 runner runner       9 Dec 29 00:30 dev.json
-rw-r--r--  1 runner runner     964 Dec 29 00:30 dev.py
-rw-r--r--  1 runner runner    3919 Dec 28 23:37 edit.py
-rw-r--r--  1 runner runner     366 Dec 29 00:28 net.py
-rw-r--r--  1 runner runner  382754 Dec 28 23:37 old.ipynb
-rw-r--r--  1 runner runner    1573 Dec 29 00:30 pin.py
drwx------  2 runner runner    4096 Dec 28 23:36 plugin-tool-staging
-rw-r--r--  1 runner runner     580 Dec 29 00:27 simd.py
drwx------  2 runner runner    4096 Dec 28 23:37 tmp8hcv3j02_kernels
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 50.0  0.0  10624  6272 ?        S    01:37   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         6  0.0  0.0   9964  4148 ?        R    01:37   0:00 ps aux --sort=-%cpu
[... 10 more lines not kept]
```

**Agent**

The network is fine, so the extraction itself stalled. I'll time single files with and without the pin, under a hard limit.

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import sys,os,time
if os.environ.get('NOPIN'): import numpy
sys.path.insert(0,'entries/feyerabend-2026')
import marmo as M
if os.environ.get('NOPIN'): pass
a=M.list_assets(); g=M._get; T=[0]
def tg(u,tries=5):
    t=time.time(); r=g(u,tries); T[0]+=time.time()-t; return r
M._get=tg
for i in map(int,sys.argv[1:]):
    T[0]=0; t=time.time(); c=time.process_time(); M.process_url(a.url[i]); print(os.environ.get('NOPIN','pin'),i,round(a['size'][i]/1e6),'MB total',round(time.time()-t,1),'net',round(T[0],1),'cpu',round(time.process_time()-c,1),flush=True)
E
PY=executed/feyerabend-2026/.venv/bin/python
sed 's/^os.environ.update(OPENBLAS/dict(OPENBLAS/' entries/feyerabend-2026/marmo.py > /dev/null
mkdir -p $TMPDIR/nopin; sed 's/^os.environ.update(OPENBLAS/dict(OPENBLAS/' entries/feyerabend-2026/marmo.py > $TMPDIR/nopin/marmo.py
sed "s#'entries/feyerabend-2026'#'$TMPDIR/nopin'#" $TMPDIR/prof.py > $TMPDIR/prof2.py
( timeout 80 $PY $TMPDIR/prof.py 0 100 200 300 400 & timeout 80 env NOPIN=nopin $PY $TMPDIR/prof2.py 0 100 200 300 400 & wait ); date -u
```

```
pin 0 31 MB total 2.3 net 0.9 cpu 1.4
nopin 0 31 MB total 2.3 net 0.9 cpu 1.4
pin 100 21 MB total 1.7 net 0.8 cpu 1.0
nopin 100 21 MB total 1.8 net 0.9 cpu 0.9
nopin 200 48 MB total 2.2 net 1.1 cpu 1.2
pin 200 48 MB total 2.3 net 1.2 cpu 1.2
nopin 300 57 MB total 2.5 net 1.2 cpu 1.4
pin 300 57 MB total 2.4 net 1.2 cpu 1.4
nopin 400 40 MB total 2.2 net 1.0 cpu 1.2
pin 400 40 MB total 2.1 net 1.0 cpu 1.2
Tue Dec 29 01:37:41 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ext.py <<'E'
import sys,os,time,pickle,multiprocessing as mp
sys.path.insert(0,'entries/feyerabend-2026')
import marmo as M
D=os.environ['TMPDIR']+'/rec'; os.makedirs(D,exist_ok=True)
g=M._get; N=[0]
def tg(u,tries=5):
    t=time.time(); r=g(u,tries); N[0]+=time.time()-t; return r
M._get=tg
def job(a):
    i,p,u,s=a; f=f'{D}/{i}.pkl'
    if os.path.exists(f): return
    N[0]=0; t=time.time(); r=M._job((p,u)); pickle.dump(r,open(f+'.t','wb')); os.rename(f+'.t',f)
    if time.time()-t>15: print('slow',i,round(s/1e6),'MB',round(time.time()-t),'s net',round(N[0]),flush=True)
if __name__=='__main__':
    a=M.list_assets(); t=time.time()
    with mp.get_context('fork').Pool(4,maxtasksperchild=40) as p:
        for n,_ in enumerate(p.imap_unordered(job,list(zip(a.index,a.path,a.url,a['size'])),chunksize=2),1):
            if n%60==0: print(n,round(time.time()-t),'s',flush=True)
    r=[pickle.load(open(f'{D}/{i}.pkl','rb')) for i in a.index]; pickle.dump(r,open(os.environ['TMPDIR']+'/records.pkl','wb')); print('all',len(r))
E
timeout 600 executed/feyerabend-2026/.venv/bin/python $TMPDIR/ext.py; ls $TMPDIR/rec | wc -l; date -u
```

```
60 69 s
slow 11 20 MB 220 s net 219
slow 36 27 MB 237 s net 236
slow 67 22 MB 203 s net 202
slow 76 16 MB 40 s net 40
slow 43 39 MB 263 s net 261
slow 87 17 MB 16 s net 15
slow 85 12 MB 17 s net 16
slow 37 26 MB 57 s net 56
slow 80 19 MB 47 s net 46
120 339 s
slow 98 19 MB 30 s net 29
slow 99 14 MB 24 s net 24
slow 146 16 MB 20 s net 20
slow 130 33 MB 72 s net 71
slow 172 25 MB 54 s net 53
180 441 s
slow 158 31 MB 76 s net 74
slow 131 24 MB 51 s net 50
slow 184 49 MB 63 s net 60
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/get.py <<'E'
p='entries/feyerabend-2026/marmo.py'; s=open(p).read()
i=s.index("def _get(url, tries=5):"); j=s.index("def list_assets(")
s=s[:i]+'''def _get(url, tries=5, slow=30):
    """The bytes at a url. Some connections to the archive slow to a trickle while others are fast, so one that falls
    under 1 MB/s after its first 5 seconds is dropped and the rest is asked for on a new one, up to `slow` times."""
    got, size, errors, dropped = bytearray(), None, 0, 0
    while True:
        try:
            q = urllib.request.Request(url, headers={"Range": f"bytes={len(got)}-"} if got else {})
            with urllib.request.urlopen(q, timeout=120 if dropped >= slow else 15) as r:
                if got and r.status != 206:                    # the server sent the whole again
                    got = bytearray()
                if not got:
                    size = r.headers.get("Content-Length")
                t, n0 = time.time(), len(got)
                while b := r.read1(1 << 20):
                    got += b
                    dt = time.time() - t
                    if dropped < slow and dt > 5 and (len(got) - n0) / dt < 1e6:
                        break
            if size is None or len(got) >= int(size):
                if size is None and b:
                    raise OSError("dropped a reply of unknown length")
                return bytes(got)
            dropped += 1
        except Exception:
            errors += 1
            if errors >= tries + slow:
                raise
            time.sleep(min(2 * errors, 10))
            if size is None:
                got = bytearray()


'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/get.py
cat > $TMPDIR/chk.py <<'E'
import sys,hashlib; sys.path.insert(0,'entries/feyerabend-2026'); import marmo as M
a=M.list_assets(); print(len(a)); print([hashlib.sha256(M._get(a.url[i])).hexdigest()==a.sha256[i] for i in (11,36,67,85)])
E
PY=executed/feyerabend-2026/.venv/bin/python
timeout 120 $PY $TMPDIR/chk.py; timeout 700 $PY $TMPDIR/ext.py; date -u
```

```
483
[True, True, True, True]
60 0 s
120 0 s
180 0 s
240 0 s
300 34 s
slow 321 22 MB 15 s net 14
360 80 s
420 131 s
slow 369 49 MB 50 s net 48
slow 415 41 MB 16 s net 15
slow 453 28 MB 21 s net 20
480 173 s
slow 478 40 MB 26 s net 25
all 483
Tue Dec 29 01:51:25 UTC 2026
```

**Agent calls Bash**

```bash
time timeout 2400 executed/feyerabend-2026/.venv/bin/python $TMPDIR/dev.py 142; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/dev.json'))
for i in ['22','23','27','29','32','35','38','41','44','76']: print('##',i); print(d.get(i))
E
```

```
cell 23 11 s
cell 27 692 s
done
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/resource_tracker.py:479: UserWarning: resource_tracker: There appear to be 1 leaked semaphore objects to clean up at shutdown: {'/loky-9-rd_av_fr'}
  warnings.warn(

real	12m12.776s
user	43m34.468s
sys	0m7.112s
Tue Dec 29 02:03:42 UTC 2026
```

```
## 22
instruction set fixed before numpy was loaded: True
rows in the embedding: 2440 (mouse 1909 , marmoset 463 , human 68 ); marmoset cells dropped for more than 25% missing features: 20
variance kept by 16 components: 0.957 ; share of matched cells on the paper's scaling line, lowest feature: 0.78 HypRectInsta

## 23
 neighbours      dendritic type  seed +  spiny  spiny near EXC  aspiny  aspiny near FSI  aspiny near NFSI  aspiny near EXC
         15             dataset       0     80           0.750      24            0.500             0.500            0.000
         15 dataset, else paper       0    120           0.733      83            0.265             0.723            0.012
         15             dataset    1000     80           0.712      24            0.500             0.500            0.000
         15 dataset, else paper    1000    120           0.700      83            0.265             0.723            0.012
         15             dataset    2000     80           0.700      24            0.500             0.500            0.000
         15 dataset, else paper    2000    120           0.667      83            0.265             0.735            0.000
         15             dataset    3000     80           0.575      24            0.500             0.500            0.000
         15 dataset, else paper    3000    120           0.542      83            0.265             0.735            0.000
         15             dataset    4000     80           0.600      24            0.500             0.500            0.000
         15 dataset, else paper    4000    120           0.567      83            0.265             0.723            0.012

range over the five seeds, by number of neighbours
                               spiny near EXC        aspiny near FSI        aspiny near NFSI       
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp2.py <<'E'
import json,os
T=os.environ['TMPDIR']; a=json.load(open(T+'/old.ipynb'))['cells']; d=json.load(open(T+'/dev.json'))
def t(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]) if o['output_type']=='stream' and o['name']=='stdout')
n=0
for i,s in d.items():
    x=t(a[int(i)]).split('\n'); y=s.split('\n')
    m=[l for l in y if l not in x]; n+=1
    if m: print('cell',i,*m[:8],sep='\n   ')
print(n,'cells compared')
E
python3 $TMPDIR/cmp2.py
cat > $TMPDIR/text.py <<'E'
import json
p='entries/feyerabend-2026/reproduce_feyerabend_2026.ipynb'; nb=json.load(open(p))
def rep(i,a,b):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==1,(i,a); nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
rep(26,"The four further seeds are run with 50 repetitions each, to limit the time.","""The four further seeds are run with 50 repetitions each, to limit the time.

With one seed, UMAP gives another embedding on a processor with other instructions. `marmo.py` therefore holds the numerical
libraries to AVX2, so that a run on another recent x86 processor should give the same numbers.""")
rep(39,"and one of them (23.4%) is within the limit.","and one of them (23.4%) is within the limit. The outcome is this close to its limit that it depends on the seed, and an earlier run without a fixed instruction set (not run here) fell on the other side.".replace("is this close to its limit that it depends","is so close to the limit that it depends"))
rep(77,"within 0.006 in 78.7% of 450 cells, and","within 0.006 in 78.7% of 450 cells against 0.4 to 12.2% for (a) to (c), and")
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')

p='attempts/feyerabend-2026-02.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""    0.50, p = 0.42). The three readings the criterion lists do not give the paper's values; (a) is 0.225,
    0.32, 0.54 and 0.415 with the same p-values, and (b) shows no difference. The question is put to a
    reader. With the labels of the new classification the p-values are 0.093 and 0.11.
""","""    0.50, p = 0.42). None of the three readings the criterion lists meets it. (a) is 0.225, 0.32, 0.54
    and 0.415 with the same p-values and the opposite directions, (b) shows no difference, and (c) has
    the opposite direction in EXC and no difference in FSI. With the labels of the new classification
    the p-values are 0.093 and 0.11. A reader was asked whether 1 minus (a) should be among the readings.
    The answer changed "adaptation" in the statement to "adaptation ratio" and left the expected values,
    the readings and the criterion as they were. It left the formula to this attempt as an assumption,
    because the paper does not settle it. The outcome is the same as before the answer. The comparison
    of every reading with the paper's per-cell values was added.
""")
r("""  - Assumed measure is 1 minus reading (a). The Source Data's adaptation equals it within 0.006 in 78.7%
    of cells, and the paper's medians are matched. The paper does not describe the subtraction.
""","""  - Assumed measure is 1 minus reading (a), which the criterion does not list. Supplementary Table 2 says
    only "Ratio is calculated by first bin and last bin with non-zero value", and LPsummary.m divides the
    last bin by the first. The Source Data's adaptation agrees with 1 minus (a) within 0.006 in 78.7%
    of 450 cells, against 4.4% for (a), 0.4% for (b) and 12.2% for (c). "Increases in burst firing correlated
    with increases in adaptation ratio" (Results, Differences in burst firing and adaptation, paragraph
    1) also fits it, as the correlation in V1 EXC is 0.503 with it and -0.503 with (a). "Low adaptation"
    for V1 FSI (Discussion) fits (a) better.
""")
r("""    to 26.4%, and one of them (23.4%) is within the limit.
""","""    to 26.4%, and one of them (23.4%) is within the limit. The result also depends on the processor, as
    UMAP with one seed gives another embedding when the numerical libraries use other instructions. An
    earlier run without a fixed instruction set, not run in the notebook, fell within the limit. The
    entry now fixes the instruction set.
""")
r("""  statement: 'The adaptation of Figure 5B and Table 1 is not defined in the paper. It equals 1 minus the
    ratio of spike counts in the last and first bin, which Supplementary Table 2 defines. This was assumed.
    Question for the authors: is that the measure?'
""","""  statement: 'The paper does not say how the adaptation ratio of Figure 5B and Table 1 is computed. Supplementary
    Table 2 describes a ratio of the first and the last non-empty bin, and the published code divides
    the last by the first. Neither subtracts it from 1. The printed medians and 78.7% of the cells in
    the Source Data agree with 1 minus that ratio, and with the ratio itself the directions of Figure
    5B are reversed. The text points both ways, as V1 FSI are said to have low adaptation while their
    printed ratio is the higher one. 1 minus the ratio was assumed. Question for the authors: is that
    the measure?'
""")
open(p,'w').write(s)
import yaml; yaml.safe_load(s)
E
python3 $TMPDIR/text.py && python tools/entry.py lock entries/feyerabend-2026 | tail -2; grep -rn '—\|rather' entries/feyerabend-2026/{README.md,marmo.py,*.ipynb} attempts/feyerabend-2026-02.yaml | cut -c1-120; date -u
```

```
cell
   22
   instruction set fixed before numpy was loaded: True
cell
   27
   500 repetitions, 6.2 min
   with the four further seeds, 11.5 min
cell
   76
   the adaptation of the paper's Source Data (Figure 5, AdaptationRate) against each reading, 450 cells
     (a) last bin over first bin: within 0.006 in 0.044 of cells, median difference 0.42; rho with the burst index (Methods) in V1 EXC -0.503 (paper 0.566)
     (b) adaptation index: within 0.006 in 0.004 of cells, median difference 0.586; rho with the burst index (Methods) in V1 EXC 0.612 (paper 0.566)
     (c) second bin over first bin: within 0.006 in 0.122 of cells, median difference 0.3; rho with the burst index (Methods) in V1 EXC -0.456 (paper 0.566)
     (d) 1 minus (a): within 0.006 in 0.787 of cells, median difference 0; rho with the burst index (Methods) in V1 EXC 0.503 (paper 0.566)
58 cells compared
wrote feyerabend-2026/requirements.lock.txt (Python 3.13, with hashes)
Tue Dec 29 02:04:03 UTC 2026
```

**Agent**

All 58 code cells match the first run, apart from the lines I added and the timings. Starting the final clean run, which should take about 20 minutes.

**Agent calls Bash**

```bash
time timeout 4200 python tools/entry.py all entries/feyerabend-2026 2>&1 | tail -15; python tools/entry.py handover entries/feyerabend-2026 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
sed -i "s#d=json.load(open(T+'/dev.json'))#d={str(i):t(c) for i,c in enumerate(json.load(open('executed/feyerabend-2026/reproduce_feyerabend_2026.ipynb'))['cells']) if c['cell_type']=='code'}#; " $TMPDIR/cmp2.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/cmp2.py'; L=open(p).read().split('\n'); L=[L[0]]+[L[2],L[1]]+L[3:]; open(p,'w').write('\n'.join(L))
E
python3 $TMPDIR/cmp2.py; cat executed/feyerabend-2026/result.json; ls -la executed/feyerabend-2026/handover
python tools/entry.py check entries/feyerabend-2026; ls tools/*.py | head -40
python3 - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/feyerabend-2026-02.yaml')); print(collections.Counter(o['outcome'] for o in d['outcomes']))
E
```

```
Installed kernelspec registry-feyerabend-2026 in executed/feyerabend-2026/.venv/share/jupyter/kernels/registry-feyerabend-2026
0 error(s)
pass  reproduce_feyerabend_2026.ipynb  (1177 s)

real	19m51.837s
user	55m55.732s
sys	0m51.443s
wrote executed/feyerabend-2026/handover
Tue Dec 29 02:24:22 UTC 2026
```

```
cell
   22
   instruction set fixed before numpy was loaded: True
cell
   27
   500 repetitions, 6.5 min
   with the four further seeds, 12.0 min
cell
   76
   the adaptation of the paper's Source Data (Figure 5, AdaptationRate) against each reading, 450 cells
     (a) last bin over first bin: within 0.006 in 0.044 of cells, median difference 0.42; rho with the burst index (Methods) in V1 EXC -0.503 (paper 0.566)
     (b) adaptation index: within 0.006 in 0.004 of cells, median difference 0.586; rho with the burst index (Methods) in V1 EXC 0.612 (paper 0.566)
     (c) second bin over first bin: within 0.006 in 0.122 of cells, median difference 0.3; rho with the burst index (Methods) in V1 EXC -0.456 (paper 0.566)
     (d) 1 minus (a): within 0.006 in 0.787 of cells, median difference 0; rho with the burst index (Methods) in V1 EXC 0.503 (paper 0.566)
58 cells compared
{
 "entry": "feyerabend-2026",
 "python": "3.13",
 "results": [
  {
[... 55 more lines not kept]
```

**Agent**

The one answered question changed a word in the claim but no outcome: `fig5b-adaptation` is still reproduced on an assumption. The final clean run passed in 20 minutes with 0 check errors. The lock is current and the handover is written. Nothing was committed or pushed, and I did not verify my own work.

## The question: `fig5b-adaptation`

**Asked:** should the readings of the adaptation measure include 1 minus the ratio of the last to the first bin? The three listed readings cannot give the paper's values.

**Answer:** the reader changed "adaptation" to "adaptation ratio" in the statement. The expected values, readings and criterion stay as they were. The paper leaves the formula open, so it is for this attempt to settle as an assumption.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig5b-adaptation` | Reproduced, on an assumption | Reproduced, on an assumption |

- **Result:** with 1 minus the ratio, the medians are 0.775 and 0.68 for EXC (LPFC and V1; corrected p = 0.0080). For FSI they are 0.46 and 0.585 (p = 0.011). NFSI do not differ (p = 0.42).
- **What it rests on:** none of the three listed readings meets the criterion. The plain last-to-first ratio gives the opposite directions.
- **New check:** I compared each reading with the paper's own value for each cell. 1 minus the ratio agrees in 78.7% of 450 cells, and the listed readings agree in 0.4 to 12.2%.
- **Corrected wording:** the record had said the paper's measure "equals" 1 minus the ratio, which was too strong. The notes, deviation and finding now give the 78.7% and the passages on both sides. The finding asks the paper's authors to confirm the formula.

`fig5d-burst-adaptation-correlation` uses the same readings; it is still partially reproduced, with the same numbers.

## Two other changes to the entry

- **Classifier results depended on the processor.** My first re-run, on this runner's processor, moved `fig3d-ppv` across its limit with the same code and seeds. The share of true EXC among predicted NFSI went from 24.47% to 24.07%, against a limit of 24.09%.
    - `marmo.py` now fixes the instruction set, chosen before I saw its result. That gives the original numbers again.
    - `fig3d-ppv` stays partially reproduced and marked seed-sensitive, and its notes say how close it is. The verifier should look at this one.
- **Slow downloads.** Some connections to the archive slowed to a trickle; that first re-run took 49 minutes. The helper now drops a slow connection and resumes the download. Four files I checked match the archive's checksums.

All other printed results match the earlier run. The totals are unchanged: 17 reproduced, 15 partially reproduced, 3 not reproduced and 4 blocked.

## End of run

37 turns, 169 minutes, $2.99 at API prices, result: success.
