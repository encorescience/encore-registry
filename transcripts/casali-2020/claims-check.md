# casali-2020 · claims-check · run 50174057782

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i casali; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80; cat claims/casali-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; awk '/^## Reader/,/^## Author/' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/casali-2020.yaml paper/10.1038-s42003-020-01360-y.txt; wc -l claims/casali-2020.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/casali-2020.yaml"
}
```

```
1	# Claims for Casali, Tognolina, Gandolfi, Mapelli & D'Angelo (2020), "Cellular-resolution mapping
2	# uncovers spatial adaptive filtering at the rat cerebellum input stage", Communications Biology 3,
3	# 635, on EBRAINS dataset 10.25493/XMPH-MTS.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-17,
5	# protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the version of record (open access), as Europe PMC JATS (PMC7599228) flattened to
8	# paper/10.1038-s42003-020-01360-y.txt: main text, figure legends and Methods; the Supplementary
9	# Information PDF (Supplementary Note 1 on model construction and the plasticity rule,
10	# Supplementary Table s1, Supplementary Figures s1 to s5); the Description of Additional
11	# Supplementary Files. Supplementary Data 1 (source data for Figures 1 to 8, xlsx) was read from the
12	# file under paper/. The two display equations of the Methods (the E-I balance and the sigmoidal
13	# gain function) are images missing from the text; they were read from the HTML version of record
14	# at nature.com (Equations 1 and 2). The Supplementary Movies were not read.
15	#
16	# Code read: github.com/dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7
17	# ("First commit", 2020-09-24), the link in Code availability. It holds the NEURON + Python network
18	# model (cell and synapse templates and .mod files, network_structure_file.hdf5, simulation_setup.py,
19	# preprocess.py, weasel_run.py), a plasticity distribution (plastDistroFinal.npy) and a 3D
20	# excitatory/inhibitory mapping routine (toolbox.get_ex_inh_balance). Its default setup stimulates
[... 653 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt",
 "offset": 182,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes with 0 problems. Now reading the supplement and source data to verify numbers and method details.

**Agent calls Bash**

```bash
cd paper; for f in *MOESM1*.pdf *MOESM3*.pdf; do echo "=== $f"; pdftotext -layout "$f" - 2>/dev/null | head -400; done
```

```
=== 10.1038-s42003-020-01360-y.supp-42003_2020_1360_MOESM1_ESM.pdf
=== 10.1038-s42003-020-01360-y.supp-42003_2020_1360_MOESM3_ESM.pdf
```

**Agent calls Bash**

```bash
cd paper; which pdftotext; python -c "import pypdf" && echo pypdf; python -c "import fitz" && echo fitz; python -c "import openpyxl" && echo openpyxl
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import openpyxl
ModuleNotFoundError: No module named 'openpyxl'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.supp-42003_2020_1360_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement shows Figure s5a lists the mechanisms switched off, though the claim says it doesn't. Next I'll check the Methods equations on the version of record and the source data.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch",
 "max_results": 1
}
```

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://www.nature.com/articles/s42003-020-01360-y",
 "prompt": "In the Methods, give exactly the two display equations: the E-I balance equation (Equation 1, after \"the excitatory-inhibitory (E-I) balance maps were computed for each experiment as\") and the sigmoidal gain function g(f) (Equation 2). If the equations are images, give the image URLs (alt text or src)."
}
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7599228/fullTextXML",
 "prompt": "Return verbatim the XML of the two <disp-formula> elements in the Methods (E-I balance, and the sigmoidal function g(f)), including any MathML, TeX or graphic href."
}
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7599228/",
 "prompt": "In the Methods, give exactly the two display equations: the E-I balance equation (after \"the excitatory-inhibitory (E-I) balance maps were computed for each experiment as\") and the sigmoidal function g(f). Transcribe them as math; if they are images give the image alt text and URL."
}
```

Result: the fetched text is not kept.

**Agent**

Equations confirmed against PMC. Now the source data.

**Agent calls Bash**

```bash
cd paper; python - <<'EOF'
import zipfile,re
z=zipfile.ZipFile([f for f in __import__('os').listdir('.') if f.endswith('.xlsx')][0])
ss=[]
if 'xl/sharedStrings.xml' in z.namelist():
    x=z.read('xl/sharedStrings.xml').decode()
    for si in re.findall(r'<si>(.*?)</si>',x,re.S):
        ss.append(''.join(re.findall(r'<t[^>]*>(.*?)</t>',si,re.S)))
wb=z.read('xl/workbook.xml').decode()
names=re.findall(r'<sheet [^>]*name="([^"]+)"',wb)
for i,n in enumerate(names,1):
    x=z.read(f'xl/worksheets/sheet{i}.xml').decode()
    print('=====',n)
    for row in re.findall(r'<row[^>]*>(.*?)</row>',x,re.S)[:70]:
        out=[]
        for c in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)',row,re.S):
            attrs,body=c
            v=re.search(r'<v>(.*?)</v>',body or '')
            r=re.search(r'r="([A-Z]+\d+)"',attrs).group(1)
            if not v: continue
            val=v.group(1)
            if 't="s"' in attrs: val=ss[int(val)]
            out.append(f'{r}={val[:12]}')
        if out: print(' '.join(out)[:300])
EOF
```

```
<persisted-output>
Output too large (58.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f738fad-0696-4ed9-a4c3-96d3f11e916d/tool-results/bbhpezo8l.txt

Preview (first 2KB):
===== Fig. 1
B2=Figure 1d
B3=E-I balance 
C4=Sagittal E4=Coronal
C5=E D5=I E5=E F5=I
B6=s1 C6=13.8056 D6=-5.283120000 E6=5.3195300000 F6=-0.647869999
B7=s2 C7=8.6667000000 D7=-62.70541999 E7=45.059669999 F7=-54.82009
B8=s3 C8=12.803459999 D8=-22.48211999 E8=14.091519999 F8=-12.81053
B9=s4 C9=30.031089999 D9=-53.94545999 E9=8.6438400000 F9=-30.78207000
B10=s5 C10=14.565300000 D10=-141.5585399
===== Fig. 2
B2=Figure 2a R2=Figure 2c Z2=Figure 2d
B3=Time courses R3=Bar graphs Z3=Radial profi
B4=Control J4=Gabazine R4=Control V4=Gabazine Z4=Control AE4=Gabazine
B5=Time (min) C5=CaR-P D5=SEM CaR-P E5=No Change F5=SEM No Chang G5=CaR-D H5=SEM CaR-D J5=Time (min) K5=CaR-P L5=SEM CaR-P M5=No Change N5=SEM No Chang O5=CaR-D P5=SEM CaR-D R5=CaR-P S5=No change T5=CaR-D  V5=CaR-P W5=No change X5=CaR-D  Z5=CaR-P AB5=CaR-D AE5=CaR-P AG5=CaR-D
R6=0.1857 S6=0.3357 T6=0.4786000000 V6=0.5770999999 W6=0.2872000000 X6=0.1356 Z6=x AA6=y AB6=x AC6=y AE6=x AF6=y AG6=x AH6=y
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f738fad-0696-4ed9-a4c3-96d3f11e916d/tool-results/bbhpezo8l.txt; sed -n '/===== Fig. 2/,/===== Fig. 4/p' $f | cut -c1-260 | head -60; grep -n "=====" $f
```

```
===== Fig. 2
B2=Figure 2a R2=Figure 2c Z2=Figure 2d
B3=Time courses R3=Bar graphs Z3=Radial profi
B4=Control J4=Gabazine R4=Control V4=Gabazine Z4=Control AE4=Gabazine
B5=Time (min) C5=CaR-P D5=SEM CaR-P E5=No Change F5=SEM No Chang G5=CaR-D H5=SEM CaR-D J5=Time (min) K5=CaR-P L5=SEM CaR-P M5=No Change N5=SEM No Chang O5=CaR-D P5=SEM CaR-D R5=CaR-P S5=No change T5=CaR-D  V5=CaR-P W5=No change X5=CaR-D  Z5=CaR-P AB5=CaR-D AE5
R6=0.1857 S6=0.3357 T6=0.4786000000 V6=0.5770999999 W6=0.2872000000 X6=0.1356 Z6=x AA6=y AB6=x AC6=y AE6=x AF6=y AG6=x AH6=y
B7=-25 C7=2.82917 D7=5.8392999999 E7=6.5241499999 F7=3.1823800000 G7=9.3146299999 H7=2.37473 J7=-25 K7=8.1744199999 L7=11.888159999 M7=6.4439599999 N7=4.1030499999 O7=8.2009000000 P7=4.4479800000 Z7=18 AA7=5.71 AB7=18 AC7=8.57 AE7=18 AF7=15.69 AG7=18 AH7=4.25
B8=-20 C8=-7.409919999 D8=5.08805 E8=-2.449269999 F8=2.8685299999 G8=-1.39601 H8=1.5865 J8=-20 K8=-12.79242 L8=1.2948299999 M8=-4.906010000 N8=0.8811600000 O8=1.21648 P8=1.94356 Z8=54 AA8=1.42 AB8=54 AC8=5 AE8=54 AF8=16.75 AG8=54 AH8=4.25
B9=-15 C9=-6.396429999 D9=4.3197400000 E9=-2.104159999 F9=1.2475799999 G9=-3.626000000 H9=1.37758 J9=-15 K9=-4.341750000 L9=1.1161099999 M9=-0.252960000 N9=0.8354899999 O9=2.0627399999 P9=1.9718500000 Z9=90 AA9=3.57 AB9=90 AC9=7.14 AE9=90 AF9=14.89 AG9=90 AH9=
B10=-10 C10=4.5098399999 D10=2.4661200000 E10=3.8796599999 F10=1.31477 G10=1.0967899999 H10=1.5730999999 J10=-10 K10=-3.94076 L10=5.0478500000 M10=3.0601400000 N10=3.4573700000 O10=-2.686030000 P10=2.1545700000 Z10=126 AA10=2.14 AB10=126 AC10=6.42 AE10=126 AF1
B11=-5 C11=7.0181500000 D11=4.1779099999 E11=-2.774929999 F11=1.27251 G11=-4.59544 H11=1.3391500000 J11=-5 K11=15.02407 L11=1.28823 M11=4.2236500000 N11=0.8390100000 O11=-3.718129999 P11=1.95425 AB11=162 AC11=12.14 AE11=162 AF11=0.8 AG11=162 AH11=0.53
B12=2 C12=97.460539999 D12=28.334379999 E12=2.40259 F12=1.8130599999 G12=-15.86111 H12=1.8343499999 J12=2 K12=57.184570000 L12=3.79704 M12=4.1555099999 N12=0.8827500000 O12=
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f738fad-0696-4ed9-a4c3-96d3f11e916d/tool-results/bbhpezo8l.txt; sed -n '128,135p;199,240p' $f | cut -c1-400
```

```
===== Fig.6
B2=Figure 6a V2=Figure 6b AC2=Figure 6d
B3=Plasticity m L3=Bar graphs V3=Bar graph AC3=Synaptic cur
B4= Inhibition  G4=Inhibition O L4=Inhibition O O4=Inhibition O V4=10 Hz Y4=100 Hz AC4=Pre  AH4=Post
B5=x C5=y D5=z E5=% Change G5=x H5=y I5=z J5=% Change L5=LTP M5=LTD O5=LTP P5=LTD W5=Post / Pre Z5=Post / Pre AC5=distance AD5=AMPA AE5=NMDA AF5=GABA AH5=distance AI5=AMPA AJ5=NMDA AK5=GABA
B6=-6.886462887 C6=-9.898587168 D6=-82.76716230 E6=24.304431265 G6=-6.886462887 H6=-9.898587168 I6=-82.76716230 J6=23.692601466 L6=0.3683000000 M6=0.6316000000 O6=0.6384999999 P6=0.3614 V6=# firing cel W6=1.6666666666 Y6=# firing cel Z6=1 AC6=5.1867193159 AD6=-29.63281869 AE6=-12.35321259 AF6=16.730
B7=20.897373095 C7=-0.789991989 D7=-99.29883288 E7=-24.03669710 G7=20.897373095 H7=-0.789991989 I7=-99.29883288 J7=23.057587941 V7=spike freque W7=1.2307692307 Y7=sp. frequenc Z7=1.0760869565 AC7=8.0764890411 AD7=-27.93069434 AE7=-10.78694880 AF7=13.651022791 AH7=8.0764890411 AI7=-34.68580937 AJ7=-1
B8=12.948487098 C8=38.863672270 D8=-62.49973682 E8=-4.391524812 G8=12.948487098 H8=38.863672270 I8=-62.49973682 J8=-18.96562269 V8=spike number W8=1.4230769230 Y8=sp. Num. Z8=1.3709677419 AC8=10.966258766 AD8=-26.83832708 AE8=-10.18082430 AF8=12.702606492 AH8=10.966258766 AI8=-33.39253828 AJ8=-12.07
===== Fig. 7
B2=Figure 7 a AA2=Figure 7 c
B3=Model N3=VSDi AA3=Pre-plastici AF3=Post-plastic
C4=Pre-plastici O4=Pre-plastici AA4=Cutoff AB4=Integrated N AC4=SEM AE4=Cutoff AF4=Integrated N AG4=SEM
B5=Cutoff C5=10-20Hz E5=20-50Hz G5=50-100Hz I5=100-200Hz K5=200-500Hz N5=Cutoff O5=10-20Hz Q5=20-50Hz S5=50-100Hz U5=100-200Hz W5=200-500Hz AA5=10-20Hz AB5=-4.973771254 AC5=0.1851145878 AE5=10-20Hz AF5=-6.225655635 AG5=0.3087680023
B6=Input Freque C6=average Gain D6=SEM E6=average Gain F6=SEM G6=average Gain H6=SEM I6=average Gain J6=SEM K6=average Gain L6=SEM N6=Input Freque O6=average Gain P6=SEM Q6=average Gain R6=SEM S6=average Gain T6=SEM U6=average Gain V6=SEM W6=average Gain X6=SEM AA6
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0f738fad-0696-4ed9-a4c3-96d3f11e916d/tool-results/bbhpezo8l.txt; sed -n '129,140p' $f | grep -o 'V[0-9]*=[^ ]*\|W[0-9]*=[^ ]*\|Y[0-9]*=[^ ]*\|Z[0-9]*=[^ ]*' | head -30
```

```
V2=Figure
V3=Bar
V4=10
Y4=100
W5=Post
Z5=Post
V6=#
W6=1.6666666666
Y6=#
Z6=1
V7=spike
W7=1.2307692307
Y7=sp.
Z7=1.0760869565
V8=spike
W8=1.4230769230
Y8=sp.
Z8=1.3709677419
V9=first-spike
W9=0.5744622924
[... 10 more lines not kept]
```

**Agent**

Source data also show the Fig. 6b post/pre gain for firing cells at 100 Hz is exactly 1.0, which contradicts the fig6b criterion. Checking the schema before editing.

**Agent calls Bash**

```bash
cd  grep -n "test\b\|'test'\|\"test\"\|checks\|ready\|changes" tools/claims_check.py | head -40; grep -l "kind: agent" claims/*.yaml | head -2
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
claims/adams-2017.yaml
claims/aimon-2019.yaml
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'))
d=s.get('\$defs',s.get('definitions',{}))
for k,v in d.items():
  if 'stat' in k.lower() or 'check' in k.lower(): print(k,json.dumps(v)[:800])
print(json.dumps(s['properties'].get('checks'))[:800])
"; sed -n '/^checks:/,$p' claims/aimon-2019.yaml | head -20
```

```
statistic {"type": "object", "additionalProperties": false, "anyOf": [{"required": ["p"]}, {"required": ["ci"]}], "properties": {"about": {"description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.", "type": "string"}, "test": {"description": "The test as the paper names it, e.g. 'Wilcoxon rank-sum', 'two-tailed t-test'.", "type": "string"}, "statistic": {"description": "The test statistic as reported, e.g. 't(14) = 3.2', 'F(2, 40) = 5.1', 'r = 0.38'.", "type": "string"}, "p": {"description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.", "type": "number", "minimum": 0, "maximum"
{"description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "ready"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person"]}, "model": {"type": "string"}, "by": {"type": "string"}, "ready": {"type": "boolean"}, "changes": {"type": "array", "items": {"type": "string", "minLength": 1}}}}}
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
  - s2-psf-resolution. The where field now points to the S1 Data file under paper/. The criterion now says that the expected bounds are judged as a range widened by 10% of each bound (protocol, expected), since the per-bound tolerances alone would fail the paper's own S1 Data (20x axial 6.7 to 31.1 um against 6 and 35 um). The S1 Data ranges are given.
  - fig2c-stimulus-regions. Add
[... 11 more lines not kept]
```

**Agent**

Now applying the edits.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/casali-2020.yaml'
s=open(p).read()
for about in ['no-change cells, control','no-change cells, gabazine']:
    old=f"  - about: {about}\n    test: unpaired t-test\n    p: 0.1\n"
    assert old in s
    s=s.replace(old,f"  - about: {about}\n    p: 0.1\n")
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now fig3c's criterion.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "    potential as for the recordings (Methods, Data analysis). Reproduced when the surround (E-I < 0)\n    area is a minor part at 10 glomeruli or fewer and both centre and surround areas are larger at 50\n    and 120 than at 20 glomeruli. How glomeruli are chosen as contiguous is not stated beyond the\n    code's spot of radius 27.7 um; the code's spot selection is used.",
 "new_string": "    potential as for the recordings (Methods, Data analysis). The source data give centre and\n    surround areas (sagittal; coronal) of 199 and 0 (204 and 0) at 2 glomeruli, 19.8 and 61.4 (23.4\n    and 43.4) at 5, 4.1 and 120.4 (2.5 and 110.9) at 10, 41.6 and 96.0 (31.4 and 136.6) at 20, 53.9\n    and 189.1 (60.2 and 242.6) at 50, and 136.5 and 248.7 (112.3 and 314.5) at 120. So below 20\n    glomeruli either the surround or the centre is missing or nearly so. The paper gives no rule for\n    when a C/S structure has emerged; the reading taken here is that both areas are present and the\n    centre is at least a fifth of the surround (true at 20, 50 and 120, false at 2 and 10, borderline\n    at 5 with 0.32 sagittal and 0.54 coronal), a choice fixed here. Reproduced when at 2 glomeruli\n    there is no surround, at 10 the centre is less than a fifth of the surround, at 20, 50 and 120\n    both are present with the centre at least a fifth of the surround, and both areas are larger at\n    50 and 120 than at 20. How glomeruli are chosen as contiguous is not stated beyond the code's spot\n    of radius 27.7 um; the code's spot selection is used."
}
```

```
The file claims/casali-2020.yaml has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "  criterion: 50 glomeruli, 10 pulses at 50 Hz. The paper reports no test; Spearman correlation of\n    first-spike delay and of spike number with distance from the unit centre, with inhibition ON.",
 "new_string": "  criterion: 50 glomeruli, 10 pulses at 50 Hz. The paper reports no test; Spearman correlation of\n    first-spike delay and of spike number with distance from the unit centre, with inhibition ON, is\n    a standard choice made here. The direction for spike number is from Supplementary Note 1 (1 to 5\n    spikes in the centre, decreasing from core to periphery); the direction for delay is not stated\n    and is taken here as rising with distance."
}
```

```
The file claims/casali-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "    number the spot selects. Reproduced when the three counts are within tolerance.",
 "new_string": "    number the spot selects. The same note also gives 330 granule cells responding with spikes, and\n    Supplementary Figure s2 gives 300; the firing count is reproduced within 10% of either 300 or 330.\n    Reproduced when the three counts are within tolerance."
}
```

```
The file claims/casali-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "    (plastDistroFinal.npy holds a plasticity distribution)\n  criterion: Plasticity from the rule",
 "new_string": "    (plastDistroFinal.npy holds a plasticity distribution)\n  expected:\n  - quantity: fraction of cells with LTP, inhibition ON (Supplementary Data 1, sheet Fig.6)\n    value: 0.368\n    tolerance: 0.037\n  - quantity: fraction of cells with LTD, inhibition ON\n    value: 0.632\n    tolerance: 0.063\n  - quantity: fraction of cells with LTP, inhibition OFF\n    value: 0.638\n    tolerance: 0.064\n  - quantity: fraction of cells with LTD, inhibition OFF\n    value: 0.361\n    tolerance: 0.036\n  criterion: Plasticity from the rule"
}
```

```
The file claims/casali-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "    plasticity of fig6a-model-ltp-core-ltd-periphery, inhibition ON. Reproduced when the post/pre\n    ratio exceeds 1 for firing cells, spike frequency and spike number and is below 1 for first-spike\n    delay at both frequencies, and the frequency and delay changes are larger within the inner than\n    the outer half of the unit radius.",
 "new_string": "    plasticity of fig6a-model-ltp-core-ltd-periphery, inhibition ON. The source data (Supplementary\n    Data 1, sheet Fig.6) give post/pre ratios at 10 Hz of 1.67 (firing cells), 1.23 (spike\n    frequency), 1.42 (spike number) and 0.57 (first-spike delay), and at 100 Hz of 1.00, 1.08, 1.37\n    and 0.82; each is matched within 10%. Reproduced when these ratios are within tolerance, the\n    ratio exceeds 1 for spike frequency and spike number and is below 1 for first-spike delay at\n    both frequencies, firing cells exceed 1 at 10 Hz (at 100 Hz the paper's own value is 1.00), and\n    the frequency and delay changes are larger within the inner than the outer half of the unit\n    radius; partially reproduced when the directions hold and a ratio is out of tolerance."
}
```

```
The file claims/casali-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "    the inner half of the unit radius, (b) within 20 um of the centre (the dotted core of Figure 7b is\n    not dimensioned). Whether the figures are before or after plasticity is not stated; both are\n    shown. Reproduced when both ratios are within tolerance and the spike frequency and number ratios\n    are between 1 and 1.5 under one reading.",
 "new_string": "    the inner half of the unit radius, (b) within 20 um of the centre; both radii are choices made\n    here, since the dotted core of Figure 7b is not dimensioned. Whether the figures are before or\n    after plasticity is not stated; both are shown. The text cites Figure 6b, whose bars give post/pre\n    gains at 10 and 100 Hz for the whole unit, not 100 Hz against 10 Hz values, so the numbers are\n    read from Supplementary Figure s4b (values against input frequency) restricted to the core.\n    Reproduced when both ratios are within tolerance and the spike frequency and number ratios are\n    between 1 and 1.5 under one reading; the bound of 1.5 for \"only slightly\" is a choice made here."
}
```

```
The file claims/casali-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "  criterion: The mechanisms switched off one at a time are not listed in the legend; readings are the\n    connections the Methods name as new in this model (ascending axon to Golgi cell, Golgi-Golgi\n    inhibition, Golgi gap junctions). Reproduced when each single removal changes the LTP/LTD count\n    ratio by less than a quarter of the change produced by switching off all inhibition. The quarter\n    is a standard choice; the paper gives no measure of \"not much\".",
 "new_string": "  criterion: The mechanisms switched off one at a time are the bars of Supplementary Figure s5a,\n    AA-OFF, PF-OFF, GoCGoC-OFF, GJ-OFF and GLOM-GoC OFF, against Control (LTP/LTD ratio about 0.58,\n    which matches 0.368/0.632 of Supplementary Data 1, sheet Fig.6). The last bar, GrC-GoC OFF (about\n    1.85), is read as the full switch-off of inhibition, since it matches the inhibition OFF ratio of\n    the source data (0.638/0.361 = 1.77). How each mechanism is switched off in the code is not\n    stated. Reproduced when each single removal changes the LTP/LTD count ratio by less than a\n    quarter of the change produced by switching off all inhibition. The quarter is a choice made\n    here; the paper gives no measure of \"not much\". In the figure the largest single change (AA-OFF,\n    to about 0.65) is well inside it."
}
```

```
The file claims/casali-2020.yaml has been updated successfully.
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  cat >> claims/casali-2020.yaml <<'EOF'
checks:
- date: 2026-12-17
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig2-control-carp-card and fig2-gabazine-carp-card. Removed "unpaired t-test" from the no-change statistics; the paper gives only "p = 0.1, N.S." there and names no test.
  - fig3c-model-cs-needs-10-glomeruli. The criterion required the surround to be a minor part at 10 glomeruli or fewer, but Supplementary Data 1 (sheet Fig.3) gives a surround of 120 against a centre of 4 at 10 glomeruli, so the paper's own data would fail it. The criterion now lists the source values and judges emergence by both areas being present, with a centre to surround threshold of one fifth labelled as a choice made here.
  - fig4b-firing-patterns-by-position. Marked the Spearman test as a standard choice, took the direction for spike number from Supplementary Note 1, and named the delay direction as not stated.
  - model-unit-size. Supplementary Note 1 also gives 330 spiking granule cells; the criterion now accepts 300 or 330.
  - fig6a-model-ltp-core-ltd-periphery. Added the LTP and LTD fractions of Supplementary Data 1 (sheet Fig.6, 0.368 and 0.632 ON, 0.638 and 0.361 OFF) as expected values, with 10% tolerance.
  - fig6b-plasticity-speeds-and-boosts-firing. The criterion required the firing-cell ratio to exceed 1 at 100 Hz, but the source data give 1.00. It now gives the eight post/pre ratios of Supplementary Data 1 (sheet Fig.6) and requires the firing-cell increase at 10 Hz only.
  - discussion-core-10-to-100-hz. Labelled the 20 um core radius and the 1.5 bound as choices made here, and noted that Figure 6b gives post/pre gains, so the 10 against 100 Hz comparison is read from Supplementary Figure s4b.
  - supp-s5-inhibition-mechanisms-ltp-ltd. The criterion said the mechanisms are not listed, but Supplementary Figure s5a names them (AA, PF, GoC-GoC, gap junctions, GLOM-GoC). The criterion now uses those bars, and reads GrC-GoC OFF as the full inhibition switch-off because its ratio matches the source data.
  - Verified without change. The E-I equation (E_norm - I_norm)/E_norm and the gain function were checked against the PMC version of record. The Fig. 2 means equal the means over post-HFS time points in Supplementary Data 1. The Fig. 2c fractions and Fig. 2d radial extents match sheet Fig. 2.
  - Open. The SLM-2PM criteria rest on choices the paper does not make, and the criteria name them as readings. These are the rule for a responding cell, what "persistently" beyond 20% means, what the unpaired t-tests of Figure 2 compare, and the centre used for the radial profiles.
  - Open. Several model criteria depend on unstated simulation details (unit positions, input durations, core radius, projection depth, what n = 50 counts in the VSDi comparison), as each criterion says.
  - Open. Figure 5 (voltage, NMDA current and calcium during induction mapped over the unit) has no claim of its own; it is the mechanism behind fig6a and is not a separate main finding.
EOF
python tools/claims_check.py claims/casali-2020.yaml paper/10.1038-s42003-020-01360-y.txt; grep -n ' — \|rather' claims/casali-2020.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is fixed and ready for an attempt. Nothing is committed or pushed.

**Checker result** (same before and after my edits): `claims/casali-2020.yaml: 26 claims, 26 quotes, 12 statistical values, 0 problems`

**Changes, by claim**
- **fig2-control-carp-card, fig2-gabazine-carp-card:** I removed "unpaired t-test" from the no-change statistics. The paper only prints "p = 0.1, N.S." there and doesn't name a test.
- **fig3c-model-cs-needs-10-glomeruli:** the criterion was wrong. It required the surround to be small at 10 glomeruli or fewer, but the paper's source data (Supplementary Data 1, sheet Fig.3) give a surround of 120 against a centre of 4 at 10 glomeruli, so the paper's own numbers would fail it. The criterion now lists the source values. It counts the centre/surround structure as present when both areas exist and the centre is at least a fifth of the surround; that one-fifth threshold is my choice, and the criterion labels it as such.
- **fig4b-firing-patterns-by-position:** the Spearman test is now marked as a standard choice. The direction for spike number now comes from Supplementary Note 1; the direction for first-spike delay is named as not stated.
- **model-unit-size:** Supplementary Note 1 also gives 330 spiking granule cells, so the criterion now accepts 300 or 330.
- **fig6a-model-ltp-core-ltd-periphery:** I added the LTP and LTD fractions from the source data as expected values: 0.368 and 0.632 with inhibition on, 0.638 and 0.361 with it off.
- **fig6b-plasticity-speeds-and-boosts-firing:** the criterion required more firing cells after plasticity at 100 Hz, but the paper's post/pre ratio there is 1.00. It now gives the eight post/pre ratios from the source data and requires the increase at 10 Hz only.
- **discussion-core-10-to-100-hz:** the 20 um core radius and the 1.5 bound for "only slightly" are now labelled as choices made in the file. Figure 6b only shows post/pre gains, so the 10 Hz against 100 Hz comparison is now read from Supplementary Figure s4b.
- **supp-s5-inhibition-mechanisms-ltp-ltd:** the criterion said the legend doesn't list the mechanisms, but Figure s5a names them. The criterion now uses those bars. It reads the GrC-GoC OFF bar as the full switch-off of inhibition because its ratio matches the source data.
- **Checked and left alone:** the E-I equation and the gain-fit equation (checked against the PubMed Central copy of the paper), the Figure 2 means, the Figure 2c fractions and the Figure 2d radial extents.

**Still open** (recorded under `checks`)
- The imaging criteria depend on details the paper doesn't fix: what counts as a responding cell, what "persistently" beyond ±20% means, what the Figure 2 t-tests compare, and where the radial profiles are centred. Each criterion lists the readings the text allows.
- Several model criteria depend on unstated simulation details: unit positions, input durations, core radius, projection depth, and what n = 50 counts in the voltage-dye comparison.
- Figure 5 (voltage, NMDA current and calcium during induction) has no claim of its own. I treated it as the mechanism behind fig6a, not a separate main finding.

**Ready:** yes (`ready: true` in the new `checks` entry).

## End of run

29 turns, 3 minutes, $1.86 at API prices, result: success.
