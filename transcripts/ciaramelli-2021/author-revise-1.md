# ciaramelli-2021 · author-revise-1 · run 52295810110

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ciaramelli-2021/verifier-1-report.md; ls -R entries/ciaramelli-2021 questions paper | head -80; wc docs/protocol.md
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
Mon Dec 28 12:47:31 UTC 2026
**Verifier report, round 1: doi:10.7554/elife.67387, Dryad w3r2280qf v134318**

Of the 20 claims in the claims file, my outcomes are 17 reproduced, 1 partially reproduced and 2 blocked.

I did not download the dataset or re-run the notebook. I recomputed the subjective-value (SV) claims by running the helper module on the SVs in `paper/…fig3-figsupp1-data1.xlsx`. The AuC, inconsistent-choice, R2, Bayes and non-monotonic results I printed match the notebook. I also compared the notebook with the paper's Source data 1 (`…data1.doc`).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-matching | reproduced | Cell 14: 12/41 participants, 8/35 men, education 13.42/13.20, chi2 = 2.12. Mid-decade ages of 56.17/60.84 are within 10%, and all three p ≥ 0.05. Age is only known by decade, so its t (1.95, p = 0.057) is approximate. |
| r2-condition | partially_reproduced | Cell 16: under the allowed reading "7 points, R2 a", Condition has p = 0.002 with EFT lower, and the patients' drop is larger. The means (0.39/−0.20) and F values (10.6, 5.1) are out of tolerance. Under R2 b, Condition is not significant (p = 0.12). The deposited R2 column gives the paper's F = 7.20 and 4.00, but it is not a recomputation under a permitted reading. |
| fig3-nonmonotonic-curves | reproduced | Cell 18: 23/24 patient EFT curves rise somewhere (0.96), against 0.83, 0.88 and 0.76 in the other cells. I found patients' EFT share still highest when only rises above 0.1%–10% of the amount count. |
| auc-magnitude-effect | reproduced | F = 13.17, p = 0.00066, partial eta2 = 0.205, large higher (cells 20, 22). |
| auc-group-by-magnitude | reproduced | F = 9.49, p = 0.0033, partial eta2 = 0.157; difference 0.141 in controls, 0.011 in patients. |
| auc-controls-magnitude | reproduced | Fisher p = 4.5e-9, paired t-test p = 3.6e-8, large higher. |
| auc-patients-no-magnitude | reproduced | Fisher p = 0.757 (paper 0.76); difference 0.011. |
| auc-group-large | re
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/ciaramelli-2021-01.yaml; cat entries/ciaramelli-2021/{README.md,entry.yaml,discounting.py}; ls executed/ciaramelli-2021 transcripts/ciaramelli-2021 questions/ciaramelli-2021.yaml; cat questions/README.md; cat papers/datasets/ciaramelli-2021.yaml; git status --short
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b88de2b6-fd0d-49b4-b12f-ed484ff755f2/tool-results/bh9tz451d.txt

Preview (first 2KB):
schema_version: 3
id: ciaramelli-2021-01
datasets:
- archive: dryad
  id: w3r2280qf
  version: '134318'
  doi: 10.5061/dryad.w3r2280qf
  relation: primary
paper: doi:10.7554/elife.67387
date: '2026-12-28'
entry: ciaramelli-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ciaramelli-2021.yaml
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b88de2b6-fd0d-49b4-b12f-ed484ff755f2/tool-results/bkazjls23.txt

Preview (first 2KB):
# Claims for Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and
# Rosenbaum (2021), eLife, doi:10.7554/elife.67387, on Dryad w3r2280qf.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC8331177, JATS
# flattened to paper/10.7554-elife.67387.txt). Main text, Results, Discussion, Materials and
# methods, Tables 1 and 2, figure legends and Appendix 1 (patient recruitment, assessment of
# EFT, the control analysis on testing site). No PDF was supplied. Figures 1 (lesion overlap), 3
# (group mean discounting curves), its figure supplement 1 (individual curves) and 4 (individual
# AuCs) are plots; the text states every statistic they support, so they were not needed. The
# source data files (Figure 3 and 4 source data, Figure 3 figure supplement 1 source data, and
# Source data 1, "Statistical analyses") were not supplied; no claim rests on a number found only
# in them. The reference list is not in the extracted text.
#
# Code read: none. The paper links no analysis code. Fits were made in Statistica (StatSoft) and
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
nb=json.load(open('entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n#### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}");print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b88de2b6-fd0d-49b4-b12f-ed484ff755f2/tool-results/bsgsplsf9.txt

Preview (first 2KB):
#### [0] markdown id=c000 tags=None
# Ciaramelli et al. (2021) from Dryad w3r2280qf

Paper: Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and Rosenbaum, "The role of
ventromedial prefrontal cortex in reward valuation and future thinking during intertemporal choice", eLife 2021,
[doi:10.7554/elife.67387](https://doi.org/10.7554/elife.67387). The claims file was written from the version of record
(open access text, Europe PMC PMC8331177).

Dataset: [doi:10.5061/dryad.w3r2280qf](https://doi.org/10.5061/dryad.w3r2280qf), version id **134318**. The paper cites the
DOI without a version, and 134318 is the only version Dryad's public API lists. Files read, with the SHA-256 of Dryad's file list (checked on reading):

| File | SHA-256 |
|---|---|
| Data_forRepository_Aug132021.xls | 7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954 |
| README.docx | fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c |
| vmpfc_nii.zip | 6420711d91944106048147e846bbc541c2657b9040ed263bc7005fc0ceea0e77 |
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b88de2b6-fd0d-49b4-b12f-ed484ff755f2/tool-results/bh9tz451d.txt"
}
```

```
1	schema_version: 3
2	id: ciaramelli-2021-01
3	datasets:
4	- archive: dryad
5	  id: w3r2280qf
6	  version: '134318'
7	  doi: 10.5061/dryad.w3r2280qf
8	  relation: primary
9	paper: doi:10.7554/elife.67387
10	date: '2026-12-28'
11	entry: ciaramelli-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 733 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b88de2b6-fd0d-49b4-b12f-ed484ff755f2/tool-results/bkazjls23.txt"
}
```

```
1	# Claims for Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and
2	# Rosenbaum (2021), eLife, doi:10.7554/elife.67387, on Dryad w3r2280qf.
3	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC8331177, JATS
7	# flattened to paper/10.7554-elife.67387.txt). Main text, Results, Discussion, Materials and
8	# methods, Tables 1 and 2, figure legends and Appendix 1 (patient recruitment, assessment of
9	# EFT, the control analysis on testing site). No PDF was supplied. Figures 1 (lesion overlap), 3
10	# (group mean discounting curves), its figure supplement 1 (individual curves) and 4 (individual
11	# AuCs) are plots; the text states every statistic they support, so they were not needed. The
12	# source data files (Figure 3 and 4 source data, Figure 3 figure supplement 1 source data, and
13	# Source data 1, "Statistical analyses") were not supplied; no claim rests on a number found only
14	# in them. The reference list is not in the extracted text.
15	#
16	# Code read: none. The paper links no analysis code. Fits were made in Statistica (StatSoft) and
17	# the Bayesian t-tests in JASP (Results, DD rates, paragraphs 1 and 3). Every method below comes
18	# from the Results and the Materials and methods.
19	#
20	# Data the paper used: 12 patients with vmPFC lesions (8 men; 4 tested in Cesena, Italy, P1 to
[... 854 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b88de2b6-fd0d-49b4-b12f-ed484ff755f2/tool-results/bsgsplsf9.txt"
}
```

```
1	
2	#### [0] markdown id=c000 tags=None
3	# Ciaramelli et al. (2021) from Dryad w3r2280qf
4	
5	Paper: Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and Rosenbaum, "The role of
6	ventromedial prefrontal cortex in reward valuation and future thinking during intertemporal choice", eLife 2021,
7	[doi:10.7554/elife.67387](https://doi.org/10.7554/elife.67387). The claims file was written from the version of record
8	(open access text, Europe PMC PMC8331177).
9	
10	Dataset: [doi:10.5061/dryad.w3r2280qf](https://doi.org/10.5061/dryad.w3r2280qf), version id **134318**. The paper cites the
11	DOI without a version, and 134318 is the only version Dryad's public API lists. Files read, with the SHA-256 of Dryad's file list (checked on reading):
12	
13	| File | SHA-256 |
14	|---|---|
15	| Data_forRepository_Aug132021.xls | 7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954 |
16	| README.docx | fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c |
17	| vmpfc_nii.zip | 6420711d91944106048147e846bbc541c2657b9040ed263bc7005fc0ceea0e77 |
18	
19	Outside input, for `lesion-overlap` only: the Brodmann template distributed with MRIcron (github.com/neurolabusc/MRIcron,
20	commit ac40c6a), which the claims file names as the reading of the paper's unnamed atlas.
[... 525 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/w3r2280qf/134318; grep -ln "round: 1" attempts/*.yaml | tail -3; f=$(grep -l "^verifications" attempts/*.yaml | tail -1); echo $f; grep -n -A45 "^verifications" $f; ls questions/*.yaml | tail -2; tail -25 questions/adams-2017.yaml; grep -l "protocol: pilot-20\|pilot-20" attempts/*.yaml | wc -l; tail -40 transcripts/ciaramelli-2021/author-report.md
python3 -c "
import json;s=json.load(open('schema/attempt.schema.json')) if __import__('os').path.exists('schema/attempt.schema.json') else 0
print(json.dumps(s['properties']['verifications'],indent=1) if s else '')"; ls; grep -rl '"verifications"' --include=*.json . | head
nl -ba paper/10.7554-elife.67387.txt | grep -n -i "bilateral\|left-lat\|unilateral\|R 2 value\|hyperbol\|SOURCE DATA\|weeks" | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; (strings -n 6 *data1.doc | head -150 | cut -c1-300); cd ..; which uv; ls executed .venv* ~/.cache/uv 2>/dev/null | head; sed -n 1,60p docs/archives/dryad.md
```

```
Main ANOVA on AREA UNDER THE CURVE (AUC)- Results section
Degr. of Freedom
Intercept
24.75198
24.75198
224.9857
0.000000
0.35367
0.35367
3.2148
0.078908
5.61081
0.11002
CONDITION
1.75315
1.75315
54.3325
0.000000
CONDITION*GROUP
0.07036
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ciaramelli-2021; cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, io, gzip, urllib.request, nibabel as nib
import discounting as dd
people,curves=dd.load(); patient=(people.group=="vmPFC").to_numpy()
W=7*np.array([1,4,14,28,52,156,520.])
D={**dd.DAYS,'w':W}
for d,v in D.items():
    f=pd.DataFrame([dd.fit_r2(v,s,origin=True) for s in curves.sv],columns=list("kab"))
    g=(f.a.clip(lower=0)-curves.r2_dd).abs()
    a,_=dd.anova(dd.table(curves,f.a.clip(lower=0)),patient)
    print(d,(g<.01).sum(),(g<.001).sum(),(g<1e-4).sum(),(g<1e-5).sum(),g.median(),a.loc[["Condition","Group:Condition"]].values.tolist())
print(dd.readme())
x=dd.workbook()
for n in list(x)[53:]: print(n,x[n].shape)
print(x[list(x)[-1]].to_string()[:1500])
for p in dd.IDS[:12]: print(p,x[p].iloc[26:,0].dropna().tolist(), x["data DD"].iloc[2:14,0:2].values.tolist() if p=="P1" else "")
im=nib.Nifti1Image.from_bytes(dd._zip().read("vmpfc_nii/overlap.nii")); print(im.affine,im.header['sform_code'],im.header['qform_code'],im.header['descrip'],im.shape)
b=nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(dd.ATLAS_URL).read())); print(b.affine,b.header['sform_code'],b.header['qform_code'],b.shape)
E
date -u; time uv run --no-project --python 3.13 --with-requirements requirements.lock.txt python $TMPDIR/x.py; cd ../..
cat schemas/attempt.schema.json | python3 -c "
import json,sys;s=json.load(sys.stdin);print(json.dumps(s['properties'].get('verifications') or s.get('\$defs'),indent=1)[:5000])"
python3 - <<'E'
import json
nb=json.load(open('executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'))
for i in (9,17,64,67):
    print('##',i)
    for o in nb['cells'][i]['outputs']: print(''.join(o.get('text',[])))
E
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i openpyxl; python3 - <<'E'
import zipfile,re,glob
for f in sorted(glob.glob('paper/*.xlsx')):
    z=zipfile.ZipFile(f); s=z.read('xl/sharedStrings.xml').decode() if 'xl/sharedStrings.xml' in z.namelist() else ''
    t=re.findall(r'<t[^>]*>([^<]*)</t>',s); print(f,z.namelist()[-6:],len(t),t[:60])
E
```

```
Mon Dec 28 12:48:05 UTC 2026
Downloading kiwisolver (1.4MiB)
Downloading fonttools (6.4MiB)
Downloading numpy (15.0MiB)
Downloading scipy (33.7MiB)
Downloading pillow (6.8MiB)
Downloading matplotlib (9.4MiB)
Downloading pandas (11.4MiB)
Downloading nibabel (3.2MiB)
 Downloaded kiwisolver
 Downloaded nibabel
 Downloaded fonttools
 Downloaded pillow
 Downloaded matplotlib
 Downloaded pandas
 Downloaded numpy
 Downloaded scipy
Installed 15 packages in 36ms
a 206 140 57 39 0.0005335097236515707 [[7.763115898022852, 51.0, 0.00746941227446543, 0.1321086497777775], [3.635074398715728, 51.0, 0.06221562379580749, 0.06653371371269104]]
b 206 197 149 94 1.8650759881111423e-05 [[7.786590759825121, 51.0, 0.007385874069173159, 0.13245521911004393], [3.649187234540551, 51.0, 0.06172716758799314, 0.06677477597021084]]
[... 377 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import zipfile,re
for n in ("fig3-data1","fig3-figsupp1-data1"):
    z=zipfile.ZipFile(f"paper/10.7554-elife.67387.supp-elife-67387-{n}.xlsx"); x=z.read('xl/worksheets/sheet1.xml').decode()
    for r in re.findall(r'<row .*?</row>',x,re.S)[:6]: print(n,re.findall(r'<c r="(\w+)"([^>]*)>.*?<v>([^<]*)</v>',r)[:40])
E
python3 -I $TMPDIR/y.py; strings -n 3 paper/*data1.doc | grep -n -i "R2\|hyperb\|inconsist\|ANOVA\|site\|\.312\|\.0075" | head -40
strings -n 3 paper/*data1.doc | grep -n -i -A60 "ANOVA on R\|R squared\|R2 " | head -90
grep -n "questions" tools/*.py | head -20; ls schemas; python3 -c "
import yaml,glob
print(set(k for f in glob.glob('questions/*.yaml') for q in yaml.safe_load(open(f)).get('questions',[]) for k in q)); print(open('questions/zhu-2022.yaml').read()[:900])"; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

Both points hold. The figure source data give delays as 1, 4, 14, 28, 52, 156 and 520 weeks, and Source data 1 uses the between-subject error alone. Next come the notebook and helper edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
hp='entries/ciaramelli-2021/discounting.py'; h=open(hp).read()
def r(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
h=r(h,'''- Bounds and grid of the search''','''- Delays in weeks ("weeks" in DAYS): the row under the delay names in the paper's Figure 3 source data 1 and Figure 3
  figure supplement 1 source data 1 (1, 4, 14, 28, 52, 156 and 520). The Methods say days, and the claims file
  names readings a and b only. Shown as a variant.
- Bounds and grid of the search''')
h=r(h,'''1095.75, 3652.5])}''','''1095.75, 3652.5]),
        "weeks": 7 * np.array([1, 4, 14, 28, 52, 156, 520.])}''')
h=r(h,'''def bf10(''','''def lsm_tests(M, group, site, ms):
    """Fisher LSD, large against small rewards within each group, on least squares means (sites weighted equally).
    The error is the Magnitude within-subject mean square of the model with site, as in posthoc."""
    d = M @ np.array(_WITHIN["Magnitude"]) / 2.0
    mw, dw = ms["Magnitude"]
    rows = []
    for g, gn in ((False, "controls"), (True, "patients")):
        cells = [d[(group == g) & (site == s)] for s in (False, True)]
        diff, se = np.mean([c.mean() for c in cells]), np.sqrt(mw * sum(1 / len(c) for c in cells) / 4)
        rows.append({"comparison": f"{gn}: large - small", "difference": diff, "p_fisher": 2 * stats.t.sf(abs(diff) / se, dw)})
    return pd.DataFrame(rows).set_index("comparison")


def bf10(''')
h=r(h,'''def overlap_map():
    """The deposited overlap of the 12 lesions, and the x coordinate (mm) of each column."""
    im = nib.Nifti1Image.from_bytes(_zip().read("vmpfc_nii/overlap.nii"))
''','''def overlap_image():
    return nib.Nifti1Image.from_bytes(_zip().read("vmpfc_nii/overlap.nii"))


def overlap_map():
    """The deposited overlap of the 12 lesions, and the x coordinate (mm) of each column."""
    im = overlap_image()
''')
h=r(h,'def brodmann():','def brodmann_image():')
h=r(h,'''    return np.asarray(nib.Nifti1Image.from_bytes(gzip.decompress(data)).dataobj).astype(int)''','''    return nib.Nifti1Image.from_bytes(gzip.decompress(data))''')
open(hp,'w').write(h)

p='entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'; raw=open(p).read(); nb=json.loads(raw)
print('roundtrip', json.dumps(nb,indent=1,ensure_ascii=False)+'\n'==raw)
C={c['id']:c for c in nb['cells']}
def e(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs: s=r(s,a,b)
    C[i]['source']=s.splitlines(True)
def add(after,cell):
    k=[c['id'] for c in nb['cells']].index(after); nb['cells'].insert(k+1,cell)
def md(i,s): return {"cell_type":"markdown","id":i,"metadata":{},"source":s.splitlines(True)}
def code(i,s): return {"cell_type":"code","execution_count":None,"id":i,"metadata":{},"outputs":[],"source":s.splitlines(True)}

e('c000',('No step uses random numbers.','No outcome uses random numbers. One check in `sample-matching` draws ages within their decades, with the seed of the claim.'))
add('c004',code('c069','''print("The README in full:\\n"); print("\\n".join(l for l in dd.readme().splitlines() if l.strip()))
book = dd.workbook()
print("\\nSheets after the 53 participants, rows and columns with content:", {n: book[n].dropna(how="all").dropna(axis=1, how="all").shape for n in list(book)[53:]})
print("\\nLabels at the foot of the patients' sheets:")
for i in people.index[patient]:
    print(" ", [str(v).strip() for v in book[i].iloc[26:, 0].dropna()])'''))
add('c069',md('c070','''The README names no cue-word scores, no R2 column and no testing site, and `Sheet1` is empty. The patients' sheets label P3, P6, P7 and P8 as "extending into LPFC".'''))
e('c006',('for d in "ab"}','for d in dd.DAYS}'),
 ('print("The others,','''print("Values matched within 0.0001, by the delays used in the fit:", {d: int(((f.a.clip(lower=0) - curves.r2_dd).abs() < 1e-4).sum()) for d, f in ORIGIN.items()}, "(a 30-day months, b average months, weeks as in the paper's figure source data)")
print("The others,'''))
e('c009',('print("Only left:"','''im = dd.overlap_image()
print("Affine of overlap.nii (x grows to the right in MNI space):", im.affine.tolist(), "; sform and qform codes", int(im.header["sform_code"]), int(im.header["qform_code"]))
print("Only left:"'''))
e('c012',)
e('c013',('A constant added to every code leaves the t-test unchanged.','''A constant added to every code leaves the t-test unchanged.
As the codes hide the exact ages, a check draws each age at random among the ten whole years of its decade, 2,000 times per seed, and shows how often the t-test gives p >= 0.05.'''))
e('c014',('chi = stats','''import zlib
seed = zlib.crc32(b"ciaramelli-2021/sample-matching")
for s in range(5):
    rng = np.random.default_rng(seed + 1000 * s)
    p = np.array([stats.ttest_ind(H.age_code + rng.integers(0, 10, len(H)), P.age_code + rng.integers(0, 10, len(P))).pvalue for _ in range(2000)])
    print(f"ages drawn within decades, seed + {1000 * s}: median p {np.median(p):.3f}, 5th to 95th percentile {np.quantile(p, .05):.3f} to {np.quantile(p, .95):.3f}, share with p >= 0.05 {np.mean(p >= 0.05):.3f}")
chi = stats'''))
e('c016',('Then two variants the paper does\nnot describe: the same fits with the point (delay 0, value 1) and negative R2 set to 0, which is how the deposited column was made (`finding-r2-column`), and the deposited column itself.',
'''The delays in weeks of the paper's figure source data (1, 4, 14, 28, 52, 156, 520) are run as a further variant ("weeks"). Then two variants
the paper does not describe and the criterion does not allow: the same fits with the point (delay 0, value 1) and negative R2 set to 0, a rule found by matching the deposited column (`finding-r2-column`), and the deposited column itself.
They explain the printed values and do not decide the outcome.'''))
s=''.join(C['c017']['source']); assert s.count('for d in "ab":')==2; C['c017']['source']=s.replace('for d in "ab":','for d in dd.DAYS:').splitlines(True)
e('c064',('    small, large =','''    print("Fisher tests on least squares means (sites weighted equally), type 3 model:"); print(dd.lsm_tests(M, patient, canada, dd.anova(M, patient, canada, 3)[1]).to_string())
    small, large ='''))
e('c066',('others are shown.','others are shown. The statement also has two left-lateralized lesions, which the criterion does not test; the sides are in `finding-laterality`.'))
e('c067',('ba = dd.brodmann()\n','''atlas = dd.brodmann_image(); ba = np.asarray(atlas.dataobj).astype(int)
print("Affine of the Brodmann template:", atlas.affine.tolist(), "; equal to that of overlap.nii:", bool(np.allclose(atlas.affine, dd.overlap_image().affine)), "; shapes", atlas.shape, overlap.shape)
print("Mean cc in BAs 11, 10, 32, as deposited and with the lesions mirrored left to right:", [[round(float(np.mean([(v[::f] & (ba == b)).sum() / 1000 for v in lesions.values()])), 2) for b in (11, 10, 32)] for f in (1, -1)])
'''))
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python3 $TMPDIR/edit.py && time python tools/entry.py all entries/ciaramelli-2021 2>&1 | tail -20
python3 - <<'E'
import json
nb=json.load(open('executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'))
for c in nb['cells']:
    if c['id'] in ('c069','c006','c009','c014','c017','c064','c067'):
        print('##',c['id'])
        for o in c['outputs']: print(''.join(o.get('text',o.get('traceback',[]))))
E
```

```
roundtrip True
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to '7cbcef81'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to '676a537e'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to 'fbafffce'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to '0864bde3'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to '6ace7e22'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to '51337ae5'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to '412980cf'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'c069' detected. Corrected to 'b66ecb9f'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
head -8 $(grep -l "dryad\|^paper" questions/*.yaml | tail -3) | cut -c1-200
cat > $TMPDIR/edit2.py <<'E'
import json
p='entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'; nb=json.load(open(p))
new=[c for c in nb['cells'] if ''.join(c['source']).startswith(('print("The README in full','The README names no'))]
assert len(new)==2; new[0]['id']='c080'; new[1]['id']='c081'
ids=[c['id'] for c in nb['cells']]; assert len(ids)==len(set(ids)),ids
C={c['id']:c for c in nb['cells']}
def e(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:80]); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)
e('c014',('''    p = np.array([stats.ttest_ind(H.age_code + rng.integers(0, 10, len(H)), P.age_code + rng.integers(0, 10, len(P))).pvalue for _ in range(2000)])
''','''    p = stats.ttest_ind(H.age_code.to_numpy() + rng.integers(0, 10, (2000, len(H))), P.age_code.to_numpy() + rng.integers(0, 10, (2000, len(P))), axis=1).pvalue
'''))
e('c015',("closer to the threshold than the paper's 0.11 on exact ages.","closer to the threshold than the paper's 0.11 on exact ages.\nThe decades alone do not settle the age test: with ages drawn at random within them, @AGE@. The outcome rests on the test on the codes."))
e('c018',("The paper's numbers come from fits that add the point (0, 1) with negative R2 set to 0. Those give means",
"Delays in weeks, as in the paper's figure source data, change none of this (F = 10.62, interaction p = 0.027; squared correlation p = 0.126).\n\nThe outcome is decided there. The deposited R2 values show where the printed numbers come from: fits that add the point (0, 1), with negative R2 set to 0. The paper states neither step, the rule was found here by matching the deposited column, and the criterion does not allow it. Those fits give means"),
("just outside the criterion's 0.04 to 0.06. ","just outside the criterion's 0.04 to 0.06. With delays in weeks the interaction is F = 3.71, p = 0.0598, and every value is in tolerance, but weeks are not how the deposited values were made: 41 of 212 agree within 0.0001, against 149 with average months.\n"))
s=''.join(C['c065']['source']); C['c065']['source']=(s.rstrip('\n')+"\nFisher tests on least squares means give the same pattern, with differences of 0.144 in controls (p = 1.5e-08) and 0.017 in patients (p = 0.663).").splitlines(True)
C['c068']['source']='''**Result: reproduced on the criterion, on an assumption; the statement's "left-lateralized in 2" is not reproduced.** Mean volumes are 12.50 (SD 10.79), 5.70 (6.46) and 3.71 cc (3.64) in BAs 11, 10 and 32, the paper's values. All 9-patient overlap is in BA 11, all 8-patient overlap in BAs 11 and 10, and the 7-patient overlap is
in BAs 11 (651 voxels), 32 (422) and 10 (187) apart from 23 voxels, 2 of them in BA 25, which therefore also reaches 7.

Ten lesions have voxels on both sides of the midline, the plain meaning of bilateral, adopted here as an assumption. The count depends on it: it falls to 9, 8 and 7 when the smaller side must hold more than 1%, 2% and 10% of the lesion, and the criterion would then not be met.

The other two lesions are not both on the left, as the paper has them: P5 is only left and P3 only right (42,330 voxels). Mirroring the maps would still leave one on each side. The two lesions mostly on the left are P5 and P10 (94% left); P3, P7 and P11 are 98.9% or more on the right.

The lesion maps and the Brodmann template have the same grid and affine. The volumes equal the paper's as deposited (12.50, 5.70, 3.71) and not when mirrored (12.40, 5.70, 3.73), which supports the orientation in the header.'''.splitlines(True)
e('ZZ') if 0 else None
summ=[c for c in nb['cells'] if ''.join(c['source']).startswith('## Summary')][0]['id']
e(summ,('| lesion-overlap | reproduced (rests on an assumption) |','| lesion-overlap | reproduced on its criterion (rests on an assumption); "left-lateralized in 2" does not hold |'),
 ("**How the analysis differs from the paper's.** Python replaces Statistica and JASP. Age is known to the decade.","**How the analysis differs from the paper's.** Python replaces Statistica and JASP. Age is known to the decade, which leaves the age test close to its threshold."))
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
python3 $TMPDIR/edit2.py; grep -n '"id": "c0[68][0189]"' entries/ciaramelli-2021/*.ipynb
cat > $TMPDIR/t.py <<'E'
import sys,time; sys.path.insert(0,'entries/ciaramelli-2021')
import discounting as dd, numpy as np, zlib
from scipy import stats
t=time.time(); people,curves=dd.load(); print('load',time.time()-t)
P,H=people[people.group=="vmPFC"],people[people.group!="vmPFC"]
seed=zlib.crc32(b"ciaramelli-2021/sample-matching")
for s in range(5):
    rng=np.random.default_rng(seed+1000*s)
    p=stats.ttest_ind(H.age_code.to_numpy()+rng.integers(0,10,(2000,len(H))),P.age_code.to_numpy()+rng.integers(0,10,(2000,len(P))),axis=1).pvalue
    print(s,np.median(p),np.quantile(p,[.05,.95]),(p>=.05).mean())
t=time.time(); [dd.fit_r2(dd.DAYS['b'],v) for v in curves.sv]; print('212 fits',time.time()-t)
t=time.time(); [dd.decode_roi(dd.lesion_bytes(f"P{i}")) for i in range(1,13)]; print('rois',time.time()-t)
E
executed/ciaramelli-2021/.venv/bin/python $TMPDIR/t.py
```

```
==> questions/zhai-2025.yaml <==
# Questions from attempt zhai-2025-03 (author-revise-1, 2026-11-26) about the claims file
# claims/zhai-2025.yaml, raised by the round-1 verifier and asked under docs/protocol.md, "Hand over for
# verification". The attempt applied the criterion as far as it can be applied and showed the
# paper's unit as the main reading.
dataset: DANDI:001538
paper: doi:10.1126/sciadv.adv8224
questions:
- claim: link-grab-rois

==> questions/zhong-2026.yaml <==
dandiset: "000207"
paper: doi:10.7554/elife.109538
questions:
- claim: methods-subjects-included
  asked: 2026-12-08
  question: >-
    The criterion expects 18 subjects with encoding data in DANDI:000207 0.220216.0323, taking the
    paper's "four subjects out of eighteen in [41]". The dataset holds 19 such subjects, and so do

[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'; s=open(p).read(); assert s.count('@AGE@')==1
s=s.replace('@AGE@','p is 0.05 or more in 68 to 71% of draws (five seeds; median p 0.073 to 0.076)'); open(p,'w').write(s)
f='attempts/ciaramelli-2021-01.yaml'; raw=open(f).read(); a=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('yaml roundtrip',dump(a)==raw)
O={o['claim']:o for o in a['outcomes']}
def n(c,old,new):
    assert O[c]['notes'].count(old)==1,(c,old); O[c]['notes']=O[c]['notes'].replace(old,new)
n('sample-matching','in patients and between 56.34 and 65.34 in controls.','in patients and between 56.34 and 65.34 in controls. The decades alone do not settle the age test. With ages drawn at random within them, p is 0.05 or more in 69%, 68%, 69%, 71% and 68% of 2,000 draws under the five seeds (median p 0.073 to 0.076). The outcome rests on the test on the codes.')
n('r2-condition','The two readings of delays in days agree. The deposited R2 column shows',"The two readings of delays in days agree, and so do delays in weeks as in the paper's figure source data (F = 10.62, interaction p = 0.027; squared correlation p = 0.126). The outcome is decided on these fits. The deposited R2 column shows")
n('r2-condition','outside the criterion\'s 0.04 to 0.06, so this variant is also partially reproduced.',"outside the criterion's 0.04 to 0.06. With delays in weeks they give interaction F = 3.71, p = 0.0598, and every value in tolerance. The paper describes neither the added point nor the floor, the rule was found by matching the deposited column, and the criterion does not allow it, so it does not raise the outcome. Weeks are not how the deposited values were made, as 41 of 212 agree within 0.0001 against 149 with average months.")
O['r2-condition']['deviations'].append('Delays in weeks (1, 4, 14, 28, 52, 156, 520), from the row under the delay names in Figure 3 source data 1 and Figure 3 figure supplement 1 source data 1, are run as a variant beside the two readings in days the claims file names.')
n('site-control','(0.528, 0.384, 0.371, 0.354) are also within tolerance.','(0.528, 0.384, 0.371, 0.354) are also within tolerance, and Fisher tests on them give the same pattern (differences 0.144, p = 1.5e-08, in controls and 0.017, p = 0.663, in patients).')
n('lesion-overlap','(187), apart from 23.','(187), apart from 23, of which 2 are in BA 25, so BA 25 also reaches 7.')
n('lesion-overlap',"The statement's two left-lateralized lesions do not hold with ten bilateral ones, as P5 is only left and P3 only right.","The statement's \"left-lateralized in 2\", which the criterion does not test, is not reproduced. P5 is only left and P3 only right, and mirroring the maps would still leave one on each side. The maps and the Brodmann template share one affine, and the volumes equal the paper's as deposited but not when mirrored (12.40, 5.70 and 3.73 cc). It is asked of a reader whether the criterion should test the sides.")
for c in ('auc-group-large','auc-group-small-none','inconsistent-preferences'):
    O[c]['notes']+=" It is asked of a reader whether the claims file's pooled error term is the one the paper used."
R={}
def v(c,reason,resp,outcome=None):
    R[c]={'claim':c,'agrees':True,'outcome':outcome or O[c]['outcome'],'reason':reason,'response':resp}
v('sample-matching','Cell 14 gives 12/41 participants, 8/35 men, education 13.42/13.20, chi2 = 2.12. Mid-decade ages of 56.17/60.84 are within 10%, and all three p >= 0.05. Age is only known by decade, so its t (1.95, p = 0.057) is approximate. (Problem 7, not affecting a conclusion) The age p of 0.057 is close to the threshold because of decade coding. The exact patient ages in Table 1 (mean 57.42, SD 8.21), with the paper\'s printed control mean and SD, give t = 1.61, p = 0.11. The notebook could have shown this.',
 'The test from Table 1 and the printed control mean and SD is not added, as it would use only the paper\'s own printed numbers and the notebook computes every result from the data. In its place, ages are drawn at random within the deposited decades under the claim\'s five seeds, which gives p >= 0.05 in 68 to 71% of draws. The conclusion and notes now say that the decades alone do not settle the age test.')
v('r2-condition','Cell 16, under the allowed reading "7 points, R2 a", Condition has p = 0.002 with EFT lower, and the patients\' drop is larger. The means (0.39/-0.20) and F values (10.6, 5.1) are out of tolerance. Under R2 b, Condition is not significant (p = 0.12). The deposited R2 column gives the paper\'s F = 7.20 and 4.00, but it is not a recomputation under a permitted reading. (Problem 1, affects a conclusion) The paper\'s values are approached only by adding the point (0, 1) and flooring R2 at 0, a recipe found by matching the deposited R2 column. The notebook says openly that the paper does not describe it, so it should not lift the outcome above partial. Even then the recomputed interaction p is 0.062, outside the 0.04 to 0.06 window. (Problem 3, not affecting a conclusion) The paper\'s figure source data list delays as 1, 4, 14, 28, 52, 156 and 520 weeks, and the notebook ran only the two readings in the claims file. Run with weeks, the seven-point readings still give partial; with (0, 1) and the floor every value is in tolerance (F = 7.72 and 3.71, interaction p = 0.0598), which still relies on the undescribed recipe.',
 'The outcome stays partially reproduced. The conclusion now says that it is decided on the seven-point fits and that the (0, 1) and floor rule, found by matching the deposited column, is not in the paper or the criterion and does not raise it. Delays in weeks are added to every reading and give the numbers the verifier found. A count added to the R2 finding\'s cell shows that the deposited values follow average months (149 of 212 within 0.0001), not weeks (41).')
v('fig3-nonmonotonic-curves','Cell 18, 23/24 patient EFT curves rise somewhere (0.96), against 0.83, 0.88 and 0.76 in the other cells. I found patients\' EFT share still highest when only rises above 0.1%-10% of the amount count.','No change.')
v('auc-magnitude-effect','F = 13.17, p = 0.00066, partial eta2 = 0.205, large higher (cells 20, 22).','No change.')
v('auc-group-by-magnitude','F = 9.49, p = 0.0033, partial eta2 = 0.157; difference 0.141 in controls, 0.011 in patients.','No change.')
v('auc-controls-magnitude','Fisher p = 4.5e-9, paired t-test p = 3.6e-8, large higher.','No change.')
v('auc-patients-no-magnitude','Fisher p = 0.757 (paper 0.76); difference 0.011.','No change.')
v('auc-group-large','Patients are lower by 0.162. p = 0.007 (pooled error), 0.009 (t-test), 0.040 (between-subject error, the paper\'s value). (Problem 4, not affecting a conclusion) The claims file\'s Fisher reading (a) says Statistica uses a pooled between and within error for group comparisons. Source data 1 shows the paper used the between-subject error alone (p = .040143, .669291, .312151, .007542). The notebook adds this as p_between_error and cites its source. Every verdict holds under all three versions.',
 'No change to the analysis. The point about the claims file is added to questions/ciaramelli-2021.yaml.')
v('auc-group-small-none','p = 0.57 (pooled), 0.56 (t-test), 0.669 (between-subject error; paper 0.67).','No change to the analysis. The question on the error term (auc-group-large) covers this claim.')
v('auc-eft-effect','F = 54.33, p = 1.4e-9, partial eta2 = 0.516; EFT effect +0.261 in controls, +0.174 in patients.','No change.')
v('auc-no-group-by-condition','Interaction F = 2.18, p = 0.146. The other three effects have p = 0.079, 0.39 and 0.72.','No change.')
v('bayes-eft-effect','BF10 = 0.742 at scale 0.707; means and SDs are within tolerance (cell 38).','No change.')
v('bayes-magnitude-effect','BF10 = 11.46; patients 0.0115 (SD 0.108), controls 0.1405 (SD 0.132) (cell 40).','No change.')
v('auc-without-lateral','Cell 42, F = 4.80, 13.32, 33.84 and 2.89. Means are 0.527/0.387 and 0.359/0.394; post hoc p = 3.7e-9 and 0.43. All other effects have p >= 0.23. (Could not check) The "extending into LPFC" labels for P3, P6, P7 and P8 rest on cell 3. Cell 50 supports them, with lateral shares of 4.6-7.0% in those four, against the paper\'s ~5%. Printing the label cells would settle it.',
 'A cell in the data check now prints the label at the foot of each patient\'s sheet. P3, P6, P7 and P8 read "LESION: VMPFC, extending into LPFC" and the other eight "LESION: VMPFC".')
v('lateral-vs-confined-magnitude','-0.035 against 0.105, t(10) = -2.60, p = 0.026 (cell 44).','No change to the test. The labels that define the two groups are now printed (auc-without-lateral).')
v('inconsistent-preferences','Cell 46, F = 5.01, p = 0.030. Reading (a) means are 0.75/0.94/1.125/0.61. The EFT post hoc is p < 0.05 and the Standard one p > 0.3 under every error term. All other effects have p >= 0.137.','No change to the analysis. The question on the error term (auc-group-large) covers this claim.')
v('site-control','Cell 48, type III, F = 12.93, 7.97, 45.84 and 1.44; every site term has p >= 0.14. Raw and least squares means are both within tolerance. (Problem 8, not affecting a conclusion) Fisher tests were run on raw means only; least squares means are printed without a test. The differences are 0.144 in controls and 0.017 in patients, so the pattern would not change.',
 'Fisher tests on the least squares means are added (p = 1.5e-08 in controls and 0.663 in patients).')
v('eft-ability-italy','Dryad\'s API lists three files for version 134318, the workbook, the README and the lesion zip. The abstract mentions only SVs, AuC and inconsistent choices. The keyword search (cell 11) finds no cue-word or detail scores. Table 2\'s group means and SDs, and the patients\' z-scores in Table 1, cannot supply the within-subject ANOVA. No part can be tested from the dataset. (Could not check) Printing the full README and the contents of Sheet1 would let a reader confirm it.',
 'The data check now prints the README in full and the size of every summary sheet. Sheet1 is empty.')
v('eft-ability-canada','As eft-ability-italy. No part can be tested from the dataset.','As eft-ability-italy.')
v('lesion-overlap','Reproduced on the criterion. Cell 50 gives 12.50/5.70/3.71 cc, with SDs also equal to the paper\'s. Peak overlap is 9, 8 and 7 patients in BAs 11, 10 and 32. Ten lesions are bilateral if any voxel on each side counts. The statement\'s "left-lateralized in 2" is not reproduced. (Problem 2, affects a conclusion) The count of 10 depends on the any-voxel definition; it falls to 9 at a 1% minor-side share, 8 at 2% and 7 at 10%. The two unilateral lesions are P5 (left only) and P3 (right only, 42,330 voxels), where the paper says both are left-lateralized, and a left-right flip would still give one of each. The conclusion should state this mismatch. (Problem 5) The statement includes "left-lateralized in 2", but the criterion never tests it. (Problem 10) BA 25 also reaches an overlap of 7, equal to BA 32, but in 2 voxels against 422. (Could not check) The notebook does not print the affines of overlap.nii and the Brodmann template; printing both would settle orientation and alignment.',
 'The outcome is kept, as the criterion decides it. The conclusion now opens with the mismatch, says that the criterion would not be met under the stricter definitions, and mentions BA 25. Both affines are printed and are equal. Volumes with the maps mirrored are added (12.40, 5.70 and 3.73 cc) and do not equal the paper\'s. The untested part of the statement is added to questions/ciaramelli-2021.yaml.')
assert list(R)and set(R)==set(O)
a['verifications']=[{'date':'2026-12-28','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':'The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s full text and source data. It did not download the dataset or re-run the notebook. It recomputed the subjective-value claims with the helper module on the values in the paper\'s source data, and tested fit_r2 and decode_roi on synthetic inputs. Its problem 9 lists deposited data anomalies (R2 values, the 1 mm offset of P1 to P4, three values off the grid) as all disclosed and not affecting a conclusion. Its report is transcripts/ciaramelli-2021/verifier-1-report.md.',
 'results':[R[c] for c in O]}]
for x in a['findings']:
    if x.get('output')=='finding-laterality': x['statement']=x['statement'].rstrip()+' Mirroring the maps would still leave one lesion on each side.'
open(f,'w').write(dump(a))
q={'paper':'doi:10.7554/elife.67387','questions':[
 {'claim':'auc-group-large','asked':'2026-12-28' ,'question':'The opening comment gives reading (a) of the Fisher post hoc tests as the error term Statistica uses, "the pooled between and within error, with Satterthwaite df, for comparisons between groups". Source data 1, which the claims file says was not supplied but is under paper/, holds the paper\'s own post hoc tables. Their p-values for comparisons between groups follow from the between-subject error of the ANOVA alone. Should reading (a) use that error for comparisons between groups, here and in auc-group-small-none and inconsistent-preferences?',
  'passage':'Source data 1, Fisher post hoc comparison for the main ANOVA on AuC (MAGNITUDE by group), p = 0.040143 for large and 0.669291 for small rewards; and for the ANOVA on the number of inconsistent choices, p = 0.312151 (Standard) and 0.007542 (EFT). The Results print them as p = 0.04, 0.67, 0.31 and 0.007.',
  'why':'The two error terms give different p-values (0.0071 against 0.040 for large rewards), so a result near 0.05 could change sides. Here it does not. The outcomes of the three claims are the same under the pooled error, the between-subject error and the t-tests, and the attempt shows all three.'},
 {'claim':'lesion-overlap','asked':'2026-12-28','question':'The statement says that lesions are "bilateral in 10 patients and left-lateralized in 2", but the criterion tests only the count of 10 bilateral lesions. Should the criterion also require that the other two lesions are on the left, or should that part leave the statement?',
  'passage':'Materials and methods, Participants, paragraph 1, which gives the counts of bilateral and left-lateralized lesions as the statement has them.',
  'why':'In the deposited maps the two lesions that are not bilateral are P5, only on the left, and P3, only on the right. The claim is reproduced on the criterion as written. If the criterion tested the sides, it would not be fully reproduced.'},
 {'claim':'sample-matching','asked':'2026-12-28','question':'The opening comment says that the source data files were not supplied, but the figure source data and Source data 1 are under paper/. It also says that all participants are aged 49 to 78, while Table 1 lists patient P2 as 46. Should the comment be corrected on both points?',
  'passage':'Materials and methods, Participants, paragraph 1, "mean age = 57.41 years, SD = 8.20, range = 49–76" for patients and "range = 49–78" for controls; Table 1, age of P2. The paper disagrees with itself on the patients\' range.',
  'why':'Neither point changes an outcome of this attempt. The source data bear on the readings the comment names, such as the Fisher error term (asked under auc-group-large) and the delays, which the figure source data give in weeks (1, 4, 14, 28, 52, 156, 520).'}]}
for x in q['questions']: x['asked']=__import__('datetime').date(2026,12,28)
open('questions/ciaramelli-2021.yaml','w').write('# Questions from attempt ciaramelli-2021-01 (author-revise-1, 2026-12-28) about the claims file\n# claims/ciaramelli-2021.yaml, raised by the round-1 verifier (docs/protocol.md, "Hand over for\n# verification"). The attempt tested every claim as the file has it.\n'+dump(q))
r='entries/ciaramelli-2021/README.md'; s=open(r).read()
x='| Lesion volumes and overlap by Brodmann area | Reproduced, on an assumption |'; assert x in s
s=s.replace(x,'| Lesion volumes, overlap by Brodmann area and ten bilateral lesions | Reproduced, on an assumption; the other two lesions are not both on the left, as the paper says |')
open(r,'w').write(s)
E
python3 $TMPDIR/rec.py
grep -n -i "Lesion.*bilateral\|left-lat\|lateralized" paper/*.txt | grep -o -i ".\{120\}bilateral.\{120\}" | head -4
time python tools/entry.py all entries/ciaramelli-2021 2>&1 | grep -v "Warn\|_validate" | tail
python3 - <<'E'
import json
nb=json.load(open('executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'))
for c in nb['cells']:
    if c['id'] in ('c014',):
        for o in c['outputs']: print(''.join(o.get('text',[])))
print(sum(o['output_type']=='error' for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs']))
E
git status --short; grep -rn "—\|rather" entries/ciaramelli-2021 attempts/ciaramelli-2021-01.yaml questions/ciaramelli-2021.yaml | cut -c1-160 | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Lesions were bilateral in 10" paper/*.txt | cut -c1-60
python3 - <<'E'
import yaml
f='questions/ciaramelli-2021.yaml'; s=open(f).read(); head=''.join(l for l in s.splitlines(True) if l.startswith('#'))
q=yaml.safe_load(s)
q['questions'][1]['passage']='Materials and methods, Participants, paragraph 1, "Lesions were bilateral in 10 cases and left-lateralized in the remaining two cases."'
open(f,'w').write(head+yaml.safe_dump(q,sort_keys=False,allow_unicode=True,width=100))
E
python tools/entry.py check entries/ciaramelli-2021 2>&1 | grep -v "Warn\|_validate" | tail -4 & 
cat questions/ciaramelli-2021.yaml | head -30; wait
python3 - <<'E'
import yaml,re,json
a=yaml.safe_load(open('attempts/ciaramelli-2021-01.yaml')); c=yaml.safe_load(open('claims/ciaramelli-2021.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']),len(a['verifications'][0]['results']),[x['id'] for x in c['claims']]==[r['claim'] for r in a['verifications'][0]['results']])
nb=json.load(open('executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb'))
for k in nb['cells']:
    if k['id'] in('c015','c016','c018','c065','c068'): print('##',''.join(k['source']))
E
git diff --stat -- claims; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

That combined command was denied, so I'm not retrying it. I'll fix the quoted passage with the edit tool and run the entry's check by itself.

**Agent calls Read**

```json
{
 "file_path": "questions/ciaramelli-2021.yaml"
}
```

```
1	# Questions from attempt ciaramelli-2021-01 (author-revise-1, 2026-12-28) about the claims file
2	# claims/ciaramelli-2021.yaml, raised by the round-1 verifier (docs/protocol.md, "Hand over for
3	# verification"). The attempt tested every claim as the file has it.
4	paper: doi:10.7554/elife.67387
5	questions:
6	- claim: auc-group-large
7	  asked: 2026-12-28
8	  question: The opening comment gives reading (a) of the Fisher post hoc tests as the error term Statistica
9	    uses, "the pooled between and within error, with Satterthwaite df, for comparisons between groups".
10	    Source data 1, which the claims file says was not supplied but is under paper/, holds the paper's
11	    own post hoc tables. Their p-values for comparisons between groups follow from the between-subject
12	    error of the ANOVA alone. Should reading (a) use that error for comparisons between groups, here and
13	    in auc-group-small-none and inconsistent-preferences?
14	  passage: Source data 1, Fisher post hoc comparison for the main ANOVA on AuC (MAGNITUDE by group), p
15	    = 0.040143 for large and 0.669291 for small rewards; and for the ANOVA on the number of inconsistent
16	    choices, p = 0.312151 (Standard) and 0.007542 (EFT). The Results print them as p = 0.04, 0.67, 0.31
17	    and 0.007.
18	  why: The two error terms give different p-values (0.0071 against 0.040 for large rewards), so a result
19	    near 0.05 could change sides. Here it does not. The outcomes of the three claims are the same under
20	    the pooled error, the between-subject error and the t-tests, and the attempt shows all three.
[... 22 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "Lesions were bilateral in 10 cases and left-lateralized in the remaining two cases\\.",
 "path": "paper",
 "output_mode": "content",
 "-o": true
}
```

```
paper/10.7554-elife.67387.txt:121:Lesions were bilateral in 10 cases and left-lateralized in the remaining two cases.
```

**Agent calls Grep**

```json
{
 "pattern": "Result: |five seeds|did not|is decided there|Mirroring",
 "path": "executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb",
 "output_mode": "content"
}
```

```
627:    "**Result: reproduced.** The counts are exact (12 and 41, 8 and 35 men). Education is 13.42 and 13.20 years (t = -0.22,\n",
630:    "The decades alone do not settle the age test: with ages drawn at random within them, p is 0.05 or more in 68 to 71% of draws (five seeds; median p 0.073 to 0.076). The outcome rests on the test on the codes."
772:    "**Result: partially reproduced.** On the seven values with R2 as 1 - SSres/SStot, R2 is lower in the EFT condition (F = 10.62, p = 0.002) and the\n",
776:    "The outcome is decided there. The deposited R2 values show where the printed numbers come from: fits that add the point (0, 1), with negative R2 set to 0. The paper states neither step, the rule was found here by matching the deposited column, and the criterion does not allow it. Those fits give means of 0.639 and\n",
883:    "**Result: reproduced.** 23 of 24 patient curves in the EFT condition rise somewhere (0.958), the highest share of the four cells (patients Standard 0.833,\n",
1045:    "**Result: reproduced.** F(1,51) = 13.17, p = 0.00066, partial eta squared 0.205, large rewards higher by 0.111 on average (reading b; reading a gives 13.18)."
1097:    "**Result: reproduced.** F(1,51) = 9.49, p = 0.0033, partial eta squared 0.157. The magnitude effect is 0.141 in controls and 0.011 in patients (reading b; reading a gives F = 9.48)."
1151:    "**Result: reproduced.** Controls have 0.527 for large and 0.387 for small rewards; Fisher LSD p = 4.5e-09 and paired t-test p = 3.6e-08."
1205:    "**Result: reproduced.** The Fisher test finds no difference (0.365 against 0.354, difference 0.011, p = 0.757; paired t-test p = 0.720)."
1261:    "**Result: reproduced.** Patients are lower by 0.162 (0.365 against 0.527), p = 0.0071 with the pooled error, 0.0090 by t-test, and 0.040 with the between-subject error, the value printed."
1317:    "**Result: reproduced.** The groups differ by 0.033 (0.354 against 0.387), p = 0.573 with the pooled error, 0.564 by t-test and 
[... 10 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "questions/ciaramelli-2021.yaml",
 "old_string": "paragraph 1, which gives the counts of bilateral and left-lateralized\n    lesions as the statement has them.",
 "new_string": "paragraph 1, \"Lesions were bilateral in 10 cases\n    and left-lateralized in the remaining two cases.\""
}
```

```
The file questions/ciaramelli-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/ciaramelli-2021
```

**Agent calls Bash**

```bash
git diff --stat
```

```
0 error(s)
```

```
attempts/ciaramelli-2021-01.yaml                   | 232 +++++-
 entries/ciaramelli-2021/README.md                  |   2 +-
 entries/ciaramelli-2021/discounting.py             |  29 +-
 .../reproduce_ciaramelli_2021.ipynb                |  83 ++-
 tools/api_schemas/common.schema.json               |   6 +-
 tools/backfill_summaries.py                        |   2 +-
 tools/build_site.py                                | 792 ++++++++++++++-------
 tools/site_assets/app.css                          |  47 +-
 tools/site_assets/list.js                          |  31 +-
 9 files changed, 895 insertions(+), 329 deletions(-)
```

**Agent**

**No outcome changed in the round-1 revision.** The verifier agreed with all 20: 17 reproduced, 1 partially reproduced (`r2-condition`) and 2 blocked (`eft-ability-italy`, `eft-ability-canada`). The re-run passed in 40 s, and the entry's checks give 0 errors. Nothing is committed.

## Corrected
- **`r2-condition`:** the conclusion now says the outcome is decided on the seven-point fits. Adding the point (0, 1) and setting negative R² to 0 was found by matching the deposited column. It is not in the paper or the criterion, so it does not raise the outcome.
- **`lesion-overlap`:** the conclusion now opens by saying "left-lateralized in 2" is not reproduced, because P5 is only on the left and P3 only on the right. It also says that stricter definitions of "bilateral" would miss the criterion, and that BA 25 reaches the same overlap as BA 32, in 2 voxels.
- **`sample-matching`:** the notes now say the decade-coded ages do not settle the age test. With ages drawn at random within their decades, p is 0.05 or more in 68 to 71% of draws. The outcome rests on the test on the codes (p = 0.057).

## Added
- **Delays in weeks:** they are now run for every R² reading and match the verifier's numbers. The deposited R² values follow average months (149 of 212 within 0.0001), not weeks (41).
- **Site control:** Fisher tests on least squares means show the same pattern (p = 1.5e-08 in controls, 0.663 in patients).
- **Requested outputs:**
  - The README is printed in full, with the sheet sizes (`Sheet1` is empty) and each patient's lesion label.
  - Both affines are printed and are equal.
  - Mirrored lesion volumes do not equal the paper's, which supports the deposited orientation.
- **Reader questions:** there are three in `questions/ciaramelli-2021.yaml`. They cover the Fisher error term, the untested "left-lateralized in 2", and two errors in the claims file's opening comment.
- **Round 1 record:** it is under `verifications`. No finding is rated `critical`, so there were none to review.

## Not done
- **Age t-test from Table 1:** I did not add it, because it would use only the paper's printed numbers and the notebook must compute results from the data. The random-age check stands in for it.
- **Data not deposited:** exact control ages, the six choices behind each subjective value and the cue-word scores are not in the dataset.
- **One denied command:** a combined command to fix a quote in the questions file and re-check everything was refused permission. I made the fix with the edit tool and ran the entry's checks separately. A scripted recount of the outcomes in that command did not run.

The changes under `tools/` were there before this run, and I did not touch them.

## End of run

24 turns, 5 minutes, $2.01 at API prices, result: success.
