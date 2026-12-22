# riefolo-2019 · author · run 51011743008

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper claims entries attempts docs docs/archives tools
```

```
<persisted-output>
Output too large (77.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c27660f-2fe3-4148-8830-7b402d724fbb/tool-results/buuevjvoh.txt

Preview (first 2KB):
Tue Dec 22 08:49:47 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/ebrains.md claims/riefolo-2019.yaml
```

```
<persisted-output>
Output too large (74KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c27660f-2fe3-4148-8830-7b402d724fbb/tool-results/b8x29aoal.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; ls -R paper claims docs/archives tools entries/fouke-2025; ls entries attempts
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2c27660f-2fe3-4148-8830-7b402d724fbb/tool-results/bfguh16ac.txt

Preview (first 2KB):
819 docs/protocol.md
claims:
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
arbabi-2023.yaml
armstrong-2026.yaml
arsenault-2019.yaml
asari-2009.yaml
[... 99 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/riefolo-2019.yaml"
}
```

```
1	# Claims for Riefolo, Matera, Garrido-Charles, Gomila, Sortino, Agnetta, Claro, Masgrau, Holzgrabe,
2	# Batlle, Decker, Guasch & Gorostiza (2019), "Optical Control of Cardiac Function with a
3	# Photoswitchable Muscarinic Agonist", J. Am. Chem. Soc., doi:10.1021/jacs.9b03505. Its data are in
4	# EBRAINS 10.25493/9V51-TJT.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
6	# protocol as stated in docs/protocol.md (pilot-20).
7	#
8	# Text read: paper/10.1021-jacs.9b03505.txt, whose header calls it the version of record with its
9	# supplements. It holds the main text with figure legends and the Supporting Information (SI, pages
10	# S1 to S23), which contains all the Methods. PDF pages 3 to 6 and SI pages S8, S9, S15, S20 and S22
11	# were opened to read figures. "By eye" marks a value read from a figure; none is used as an
12	# expected value, and one criterion takes its limit from one (fig6c-2p-near-ipx). Not supplied:
13	# Supporting Movie S1, an example only, on which no claim rests.
14	#
15	# Code: none. The paper links no repository. It names custom ImageJ and R scripts for the tadpole
16	# videos (SI 7.1) and FIJI for the calcium images (SI 4.1), without depositing them.
17	#
18	# Link to the dataset: the paper does not name the EBRAINS dataset. The archive's record names the
19	# paper. The dataset's title and description were read; they describe calcium imaging of HEK
20	# cells expressing M2 receptors under one-photon illumination, given as F/F0. The registry's record of
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/ebrains.md"
}
```

```
1	# EBRAINS
2	
3	- **Datasets.** A dataset version in the EBRAINS Knowledge Graph. The registry
4	  names it by its DOI's suffix: `10.25493/Q0FG-1X8` is `EBRAINS:Q0FG-1X8`, in
5	  folders `ebrains-q0fg-1x8` (EBRAINS DOIs ignore case). The version's
6	  Knowledge Graph id, a UUID, is `kg_id` in the registry's list,
7	  `targets/ebrains.json`; its record is at
8	  `https://search.kg.ebrains.eu/instances/<kg_id>`, and its public metadata,
9	  with no account, at
10	  `https://search.kg.ebrains.eu/api/groups/public/documents/<kg_id>`. Only
11	  datasets whose files the data proxy lists without an account can be read;
12	  most EBRAINS datasets need a login.
13	- **The target list.** `tools/build_ebrains_targets.py` builds
14	  `targets/ebrains.json`. The Knowledge Graph's search needs an account, but
15	  every EBRAINS DOI (prefix `10.25493`) is in DataCite, which is public. The
16	  builder reads them all and keeps the datasets that name a paper (a DOI
17	  outside `10.25493` that the DOI's record relates as `IsDocumentedBy`, or
18	  among the publications of the Knowledge Graph record), whose files the data
19	  proxy lists anonymously, one version per dataset (the newest it serves).
20	  Of these candidates, the registry chooses which become targets in
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420
}
```

```
420	  the notes. The outcome is the one under the claim's own seed: the criterion
421	  is applied as it is written. When the five do not all give that outcome,
422	  set `seed_sensitive: true` on the outcome (step 5).
423	- **Put loading and reusable measures in a helper module**, so later notebooks
424	  on the dataset can import it. Say in its docstring where a parameter comes
425	  from: the claim's criterion (which cites the paper or its code), the
426	  passage of the paper it was taken from (author, step 1.6), an assumption
427	  (say what and why), or a standard choice for a detail that cannot change a
428	  result (say so).
429	- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/riefolo-2019.yaml; ls papers/author-notes questions | head -50; ls attempts | head; ls docs/archives tools; ls schema* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
U=https://data-proxy.ebrains.eu/api/v1/public/datasets/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3; curl -sS "$U?limit=500"; echo; curl -sS https://search.kg.ebrains.eu/api/groups/public/documents/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3 | head -c 15000; grep -n -A60 '9V51' targets/ebrains.json | head -90
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/look.py <<'E'
import fsspec,io,openpyxl
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3/"
b=fsspec.open(U+"Characterization-of-PAI.xlsx").open().read()
wb=openpyxl.load_workbook(io.BytesIO(b),data_only=True)
for ws in wb:
    print("=====",ws.title,ws.dimensions,ws.sheet_state,"charts",len(ws._charts))
    for r in ws.iter_rows(min_row=1,max_row=9,max_col=14,values_only=True): print(r)
    for c in [c for row in ws.iter_rows() for c in row if c.comment]: print("comment",c.coordinate,c.comment.text)
E
cat > $TMPDIR/w/pdf.py <<'E'
import fsspec,io,pypdf
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3/"
for p in pypdf.PdfReader(io.BytesIO(fsspec.open(U+"DataDescriptor.pdf").open().read())).pages: print(p.extract_text())
E
(timeout 120 uv run -q --no-project --with fsspec,aiohttp,requests,openpyxl python -I $TMPDIR/w/look.py > $TMPDIR/w/look.txt 2>&1) &
(timeout 120 uv run -q --no-project --with fsspec,aiohttp,requests,pypdf python -I $TMPDIR/w/pdf.py > $TMPDIR/w/pdf.txt 2>&1) &
(timeout 40 curl -sS -m 35 https://search.kg.ebrains.eu/api/groups/public/documents/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3 > $TMPDIR/w/kg.txt 2>&1) &
wait; cut -c1-700 $TMPDIR/w/look.txt; echo; cat $TMPDIR/w/pdf.txt; head -c 5000 $TMPDIR/w/kg.txt
```

**Agent calls Bash**

```bash
grep -n -i "calcium\|HEK\|OGB\|F/F0\|iperoxo\|oscillat" paper/*.txt | cut -c1-400 | head -120
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 110,170p paper/*.txt; sed -n 925,1012p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/look2.py <<'E'
import fsspec,io,openpyxl
from openpyxl.utils import get_column_letter as L
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3/"
b=fsspec.open(U+"Characterization-of-PAI.xlsx").open().read()
wv=openpyxl.load_workbook(io.BytesIO(b),data_only=True); wf=openpyxl.load_workbook(io.BytesIO(b))
print(wv.sheetnames)
for r in wv["Overview"].iter_rows(values_only=True):
    if any(v is not None for v in r): print([v for v in r if v is not None])
for n in wv.sheetnames[1:]:
    v,f=wv[n],wf[n]
    print("=====",n,v.dimensions)
    # every text cell outside cell labels
    for row in v.iter_rows():
        for c in row:
            if isinstance(c.value,str) and not c.value.lower().startswith("cell"): print(c.coordinate,repr(c.value),end="; ")
    print()
    # columns: letter, header rows, first/last numeric row, count, formula sample
    for j in range(1,v.max_column+1):
        num=[i for i in range(1,v.max_row+1) if isinstance(v.cell(i,j).value,(int,float))]
        if num:
            fm=[f.cell(i,j).value for i in (5,6,7) if isinstance(f.cell(i,j).value,str) and str(f.cell(i,j).value).startswith("=")]
            print(L(j),[v.cell(i,j).value for i in (2,3,4)],num[0],num[-1],len(num),v.cell(num[1] if len(num)>1 else num[0],j).value,fm[:1])
    for ch in f._charts:
        a=ch.anchor._from; print("chart",type(ch).__name__,L(a.col+1),a.row+1,[(s.val.numRef.f if getattr(s,'val',None) else s.yVal.numRef.f) for s in ch.series][:12], "x", [s.xVal.numRef.f for s in ch.series if getattr(s,'xVal',None) and s.xVal.numRef][:2])
E
timeout 170 uv run -q --no-project --with fsspec,aiohttp,requests,openpyxl python -I $TMPDIR/w/look2.py > $TMPDIR/w/look2.txt 2>&1; wc $TMPDIR/w/look2.txt; grep -v "^[A-Z]*[A-Z] \['cell\|^[A-Z]* \[None, None, 'cell" $TMPDIR/w/look2.txt | cut -c1-2500 | head -150
```

**Agent calls Bash**

```bash
pdftoppm -r 130 -f 3 -l 3 -png paper/10.1021-jacs.9b03505.pdf $TMPDIR/w/p 2>&1; ls $TMPDIR/w; cat entries/fouke-2025/omr.py | head -60; cat attempts/fouke-2025-01.yaml | head -150
```

```
369  3514 24351 /tmp/claude-1001/w/look2.txt
['Overview', 'Fig. 3A', 'Fig. 3B', 'Fig. 3C', 'Fig. 3D']
['Characterization of a light-sensitive muscarinic agonist']
['Optical Control of Cardiac Function With a Photoswitchable Muscarinic Agonist']
['Fabio Riefolo,\xa0Carlo Matera,\xa0Aida Garrido-Charles,\xa0Alexandre M J Gomila,\xa0Rosalba Sortino,\xa0Luca Agnetta,\xa0Enrique Claro,\xa0Roser Masgrau,\xa0Ulrike Holzgrabe,\xa0Montserrat Batlle,\xa0Michael Decker,\xa0Eduard Guasch,\xa0Pau Gorostiza']
['Journal of the American Chemical Society\xa02019\xa0141\xa0(18), 7628-7636']
['DOI: 10.1021/jacs.9b03505']
['Fig. 3A', 'Calcium Imaging Assay of Iperoxo']
['Fig. 3B', 'Calcium Imaging Assay of PAI at 30 pM']
['Fig. 3C', 'Calcium Imaging Assay of PAI at 10 pM']
['Fig. 3D', 'Quantification of photoresponses to the application of PAI']
['For the full version of the figure, see:']
['https://pubs.acs.org/doi/10.1021/jacs.9b03505#fig3']
===== Fig. 3A A1:JM605
A1 'Fig. 3A'; BT2 'NORMALIZED TO BASELINE '; BX2 'FIRST TIME POINTS/SEC='; CB2 '60 SEC'; GY2 'NORMALIZED TO BASELINE '; HC2 'FIRST TIME POINTS/SEC='; HG2 '60 SEC'; JH2 'AVERAGE'; A3 'TIME'; B3 'Fluorescence of the cells (F)'; EL3 'WHOLE'; EP3 'sec'; JG3 'WHOLE'; A4 '(sec)'; EM4 'AVERAGE'; EN4 'n'; EO4 'SEM'; EP4 'TIME'; JH4 'AVERAGE'; JI4 'n'; JJ4 'SEM'; JL5 'AVERAGE'; JM5 'sem'; 
A [4, 'TIME', '(sec)'] 2 605 312 0 ['=A5+$A$2']
B [None, 'Fluorescence of the cells (F)', 'cell1'] 5 304 300 16554500 []
BT ['NORMALIZED TO BASELINE ', 1, 16542564.806451613] 3 304 302 16542564.806451613 ['=B5/BT$4']
BU [None, 2, 18218070.51612903] 3 304 302 18218070.51612903 ['=C5/BU$4']
BV [None, 3, 14082842.967741935] 3 304 302 14082842.967741935 ['=D5/BV$4']
[... 131 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^JF /,$p' $TMPDIR/w/look2.txt | cut -c1-1500 | head -150
```

```
JF [None, 60, 9679322.258064516] 3 154 152 9679322.258064516 ['=GX5/JF$4']
JH ['AVERAGE', None, 'AVERAGE'] 5 154 150 0.9997060548962028 ['=AVERAGE(GY5:JF5)']
JI [None, None, 'n'] 5 154 150 60 []
JJ [None, None, 'SEM'] 5 154 150 0.0022851367419377162 ['=STDEV(GY5:JF5)/SQRT(JI5)']
JL [None, None, None] 6 305 300 0.9984536560431919 []
JM [None, None, None] 6 305 300 0.002194307854692822 []
chart LineChart B 7 ["'Fig. 3A'!$EM$5:$EM$304"] x []
chart LineChart BD 310 ["'Fig. 3A'!$BS$5:$BS$304"] x []
===== Fig. 3B A1:T379
A1 'Fig. 3B'; B1 'Raw data'; K1 'Normalized to the baseline'; B2 'exp_2'; E2 'exp_5'; K2 'exp_2'; N2 'exp_5'; A3 'TIME'; B3 'Fluorescence of the cells (F)'; A4 '(sec)'; S4 'MEAN'; T4 'SEM'; 
A [4, 'TIME', '(sec)'] 2 379 376 0 ['=A5+$A$2']
B ['exp_2', 'Fluorescence of the cells (F)', 'cell12'] 5 379 375 241.2 []
C [None, None, 'cell15'] 5 379 375 356 []
D [None, None, 'cell19'] 5 379 375 330.5 []
E ['exp_5', None, 'cell2'] 5 379 375 2472039 []
F [None, None, 'cell4'] 5 379 375 2547893 []
G [None, None, 'cell6'] 5 379 375 2565431 []
H [None, None, 'cell7'] 5 379 375 2980396 []
I [None, None, 'cell8'] 5 379 375 2634765 []
K ['exp_2', 'cell 12', 254.19677419354838] 4 379 376 1.0153551350871184 []
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/look3.py <<'E'
import fsspec,io,openpyxl
from collections import Counter
import re
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3/"
b=fsspec.open(U+"Characterization-of-PAI.xlsx").open().read()
wv=openpyxl.load_workbook(io.BytesIO(b),data_only=True); wf=openpyxl.load_workbook(io.BytesIO(b))
for r in wv["Fig. 3D"].iter_rows(values_only=True): print(r)
for r in wf["Fig. 3D"].iter_rows(values_only=True): print(r)
v=wv["Fig. 3A"]; f=wf["Fig. 3A"]
for c in ["EM","EN","EO","JH","JI","JJ","JL","JM","BT","EA","EB","EK","GY","JF","EP","A"]:
    print(c,[(i,f[f"{c}{i}"].value,v[f"{c}{i}"].value) for i in (3,4,5,6,37,154,155,304,305,605) if v[f"{c}{i}"].value is not None or f[f"{c}{i}"].value is not None])
for n in ("Fig. 3B","Fig. 3C"):
    print("==",n)
    for i in (1,2,3,4,5,6,20,100,304,378,379,385,700,702):
        print(i,[(c.coordinate,c.value) for c in wf[n][i] if c.value is not None] if i<=wf[n].max_row else None)
# non-numeric cells, fills, hidden
for ws in wf:
    print(ws.title, Counter(c.fill.fgColor.rgb for row in ws.iter_rows() for c in row if c.fill.fill_type), [k for k,d in ws.column_dimensions.items() if d.hidden],[k for k,d in ws.row_dimensions.items() if d.hidden])
    for row in ws.iter_rows():
        for c in row:
            if c.fill.fill_type and c.column<=2 and c.row<700: print(c.coordinate,c.fill.fgColor.rgb,end=" ")
    print()
E
timeout 170 uv run -q --no-project --with fsspec,aiohttp,requests,openpyxl python -I $TMPDIR/w/look3.py > $TMPDIR/w/look3.txt 2>&1; cut -c1-3500 $TMPDIR/w/look3.txt
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1021-jacs.9b03505.pdf",
 "pages": "3"
}
```

```
('Fig. 3D', 'Amplitude quantification of average responses', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
(None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
(None, 'm2-0705', 'm2_2604', 'm2_2704', 'm2_2804', 'm2_2804', 'm2_1805', 'm2_1805', 'm2_0806', 'm2_0806', 'trans-PAI', 'SEM-m2', 365, 'm2-0705', 'm2_2604', 'm2_2704', 'm2_2804', 'm2_2804', 'm2_1805', 'm2_1805', 'm2_0806', 'm2_0806', 'cis-PAI', 'SEM')
('PAI (10pM)', 0.055069, None, None, 0.062521, 0.10851, 0.0030828, 0.0023365, None, None, 0.046303859999999995, 0.02001326552013939, 'PAI (10pM)', 0.0047061, None, None, 0.027808, 0.00064714, 0.00034295, 0.00047485, None, None, 0.006795807999999999, 0.005316385504975537)
('PAI (30pM)', 0.07182, 0.017486, 0.0059803, None, None, 0.011479, 0.0060109, 0.12306, 0.027548, 0.03762631428571429, 0.016661914199189613, 'PAI (30pM)', None, 0.006791, 0.00099634, None, None, 0.003962, 0.0056787, 0.056345, 0.0023246, 0.012682939999999998, 0.008775109571935082)
('ipx(30pm)', 0.17384, 0.01253, 0.014086, 0.21376, 0.28551, None, None, 0.32523, 0.071757, 0.1566732857142857, 0.05470912381897556, 'ipx(30pm)', 0.17384, 0.01253, 0.014086, 0.21376, 0.28551, None, None, 0.32523, 0.071757, None, None)
('Fig. 3D', 'Amplitude quantification of average responses', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
(None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
(None, 'm2-0705', 'm2_2604', 'm2_2704', 'm2_2804', 'm2_2804', 'm2_1805', 'm2_1805', 'm2_0806', 'm2_0806', 'trans-PAI', 'SEM-m2', 365, 'm2-0705', 'm2_2604', 'm2_2704', 'm2_2804', 'm2_2804', 'm2_1805', 'm2_1805', 'm2_0806', 'm2_0806', 'cis-PAI', 'SEM')
('PAI (10pM)', 0.055069, None, None,
[... 58 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ren.py <<'E'
import fitz,sys
d=fitz.open("paper/10.1021-jacs.9b03505.pdf"); p=d[2]
p.get_pixmap(dpi=110).save(sys.argv[1]+"/p3.png")
print(p.rect,[ (i[0],i[2],i[3],p.get_image_rects(i[0])) for i in p.get_images()], len(p.get_drawings()))
E
cat > $TMPDIR/w/dat.py <<'E'
import fsspec,io,openpyxl,numpy as np
U="https://data-proxy.ebrains.eu/api/v1/public/datasets/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3/"
b=fsspec.open(U+"Characterization-of-PAI.xlsx").open().read()
wv=openpyxl.load_workbook(io.BytesIO(b),data_only=True)
def g(ws,r0,r1,c0,c1): return np.array([[x if isinstance(x,(int,float)) else np.nan for x in r] for r in wv[ws].iter_rows(min_row=r0,max_row=r1,min_col=c0,max_col=c1,values_only=True)],float)
from openpyxl.utils import column_index_from_string as I
A1=g("Fig. 3A",5,304,2,71);A2=g("Fig. 3A",5,154,I("EQ"),I("GX"));B=g("Fig. 3B",5,379,2,9);C=g("Fig. 3C",4,699,2,8);tc=g("Fig. 3C",4,699,1,1)[:,0]
np.savez("/tmp/x" if 0 else __import__("os").environ["TMPDIR"]+"/w/d.npz",A1=A1,A2=A2,B=B,C=C)
for n,X in dict(A1=A1,A2=A2,B=B,C=C).items():
    print(n,X.shape,"nan",np.isnan(X).sum(),"range",np.nanmin(X),np.nanmax(X))
    ff=X/np.nanmean(X[:31],0); m=ff.mean(1); k=(~np.isnan(ff)).sum(1); s=ff.std(1,ddof=1)/np.sqrt(ff.shape[1])
    for i in range(0,len(m),8): print(round(i*4/60,1),np.round(np.nanmean(m[i:i+8]),4),np.round(np.nanmax(m[i:i+8]) if np.isfinite(m[i:i+8]).any() else np.nan,4),round(float(np.nanmean(s[i:i+8])),4),end=" | ")
    print()
    cc=np.corrcoef(np.nan_to_num(ff-1).T); np.fill_diagonal(cc,0); print("max corr",cc.max())
nr=np.where(np.isnan(C).any(1))[0]; print("C nan rows",nr,"t",tc[nr] if len(nr) else "")
x=np.corrcoef(np.vstack([A1[:150].T,A2.T]))[:70,70:]; print("cross corr",x.max())
print("nan t",np.isnan(tc).sum(), tc[-3:])
E
(timeout 90 uv run -q --no-project --with pymupdf python $TMPDIR/w/ren.py $TMPDIR/w) & (timeout 90 uv run -q --no-project --with fsspec,aiohttp,requests,openpyxl,numpy python -I $TMPDIR/w/dat.py > $TMPDIR/w/dat.txt 2>&1)& wait; cat $TMPDIR/w/dat.txt; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d2.py <<'E'
import numpy as np,os
d=np.load(os.environ["TMPDIR"]+"/w/d.npz"); A1,A2,B,C=[d[k] for k in("A1","A2","B","C")]
lab=[33,47,70,14,18,29,56]
for j,l in enumerate(lab):
    m=[i+1 for i in range(70) if np.array_equal(A1[:,i],C[396:,j])]; print("C cell",l,"= A1 cell",m)
from itertools import combinations
print("dup within A1",[(i,j) for i,j in combinations(range(70),2) if np.array_equal(A1[:,i],A1[:,j])],"A2",[(i,j) for i,j in combinations(range(60),2) if np.array_equal(A2[:,i],A2[:,j])])
f=lambda X:X/X[:31].mean(0)
def show(n,X,per):
    F=f(X); m=np.nanmean(F,1)
    for k,(a,b) in per.items():
        s=slice(int(a*15),int(b*15)); print(n,k,"P %.5f M %.5f T %.5f"%((np.nanmax(F[s],0)-1).mean(),np.nanmean(F[s])-1,np.nanmax(m[s])-1))
show("A1",A1,dict(drug=(3,10),l1=(10,15),l2=(15,20))); show("A1-60",A1[:,:60],dict(drug=(3,10)));show("A2",A2,dict(drug=(3,10)))
show("B",B,dict(drug=(3,10),l1=(10,15),l2=(15,20),l3=(20,25)));show("B123",B[:,:3],dict(drug=(3,10),l1=(10,15)));show("B5",B[:,3:],dict(drug=(3,10),l1=(10,15)));
show("C",C,dict(drug=(3,10),l1=(10,15),l2=(15,20),l3=(20,25)))
E
timeout 60 uv run -q --no-project --with numpy python $TMPDIR/w/d2.py
cat > $TMPDIR/w/ren2.py <<'E'
import pymupdf,sys
p=pymupdf.open("paper/10.1021-jacs.9b03505.pdf")[2]
p.get_pixmap(dpi=330,clip=pymupdf.Rect(95,375,520,655)).save(sys.argv[1]+"/f3.png")
E
timeout 60 uv run -q --no-project --with pymupdf python $TMPDIR/w/ren2.py $TMPDIR/w
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/d3.py <<'E'
import numpy as np,os,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
W=os.environ["TMPDIR"]+"/w/"; d=np.load(W+"d.npz"); A1,A2,B,C=[d[k] for k in("A1","A2","B","C")]
f=lambda X,n=45:X/X[:n].mean(0)
# slopes of the average in 2.5 min pieces and steps at boundaries
for n,X in dict(A1=A1,B=B,C=C[:375]).items():
    m=f(X).mean(1); t=np.arange(len(m))/15
    print(n,"slopes/min",[(k,round(np.polyfit(t[int(k*15):int((k+2.5)*15)],m[int(k*15):int((k+2.5)*15)],1)[0],4)) for k in np.arange(5,20,2.5)])
    dd=np.diff(m); sd=np.std(dd)
    for b in (150,225,300):
        if b<len(m): print("  steps near",b,np.round(dd[b-4:b+5]/sd,1))
    big=np.argsort(-abs(dd))[:12]; print("  biggest steps frame",sorted(big+1))
    cv=lambda s:np.std(np.diff(f(X)[s],axis=0),0).mean(); print("  frame noise",[round(cv(slice(a,b)),4) for a,b in((0,45),(100,150),(150,225),(225,300))])
# amplitude scan vs Fig. 3D ipx values
for n,X in dict(A1=A1,A1_60=A1[:,:60],A2=A2,B2=B[:,:3],B5=B[:,3:]).items():
    m=f(X,31).mean(1); print(n,"peak",round(m[45:150].max(),5),"minus base[a:b]",{(a,b):round(m[45:150].max()-m[a:b].mean(),4) for a,b in((0,15),(0,31),(0,45),(15,45),(30,45),(40,45))})
fig,ax=plt.subplots(9,1,figsize=(13,20))
F=f(C)
for j in range(7): ax[j].plot(np.arange(696)/15,F[:,j],lw=.7); ax[j].set_title(["33","47","70","14","18","29","56"][j],fontsize=7); [ax[j].axvline(v,c="r",lw=.5) for v in(3,10,15,20,25,26.4,29.4)]
ax[7].plot(np.arange(300)/15,f(A1).mean(1)); ax[7].plot(np.arange(150)/15,f(A2).mean(1)); ax[8].plot(np.arange(375)/15,f(B)[:,:],lw=.6); [ax[k].axvline(v,c="r",lw=.5) for v in(3,10,15,20) for k in (7,8)]
plt.tight_layout(); plt.savefig(W+"tr.png",dpi=65)
E
timeout 90 uv run -q --no-project --with numpy,matplotlib python $TMPDIR/w/d3.py
```

```
A1 slopes/min [(np.float64(5.0), np.float64(-0.0121)), (np.float64(7.5), np.float64(-0.0057)), (np.float64(10.0), np.float64(-0.0118)), (np.float64(12.5), np.float64(-0.0075)), (np.float64(15.0), np.float64(0.0007)), (np.float64(17.5), np.float64(-0.0033))]
  steps near 150 [-0.7  0.  -0.3 -0.5  0.2 -1.   0.6 -0.1  0.3]
  steps near 225 [ 0.  -0.2 -0.1 -0.9  0.3 -0.1  0.2  0.  -0. ]
  biggest steps frame [np.int64(18), np.int64(49), np.int64(50), np.int64(51), np.int64(52), np.int64(53), np.int64(54), np.int64(57), np.int64(60), np.int64(61), np.int64(65), np.int64(67)]
  frame noise [np.float64(0.0237), np.float64(0.0267), np.float64(0.0265), np.float64(0.0252)]
B slopes/min [(np.float64(5.0), np.float64(-0.0061)), (np.float64(7.5), np.float64(-0.0037)), (np.float64(10.0), np.float64(0.0108)), (np.float64(12.5), np.float64(0.0137)), (np.float64(15.0), np.float64(-0.0354)), (np.float64(17.5), np.float64(-0.0106))]
  steps near 150 [ 0.6 -0.  -1.3  1.  -1.2 -0.1  0.5 -0.1 -0.5]
  steps near 225 [ 1.   0.9  0.1  0.8 -1.   0.2  3.7  1.1 -1. ]
  steps near 300 [ 0.7  0.8 -0.9  0.2  0.3 -0.5  0.   0.4  0.4]
  biggest steps frame [np.int64(55), np.int64(56), np.int64(60), np.int64(65), np.int64(83), np.int64(191), np.int64(202), np.int64(228), np.int64(235), np.int64(261), np.int64(293), np.int64(373)]
  frame noise [np.float64(0.018), np.float64(0.0192), np.float64(0.0198), np.float64(0.027)]
C slopes/min [(np.float64(5.0), np.float64(-0.0382)), (np.float64(7.5), np.float64(0.0065)), (np.float64(10.0), np.float64(-0.0152)), (np.float64(12.5), np.float64(0.0014)), (np.float64(15.0), np.float64(-0.0109)), (np.float64(17.5), np.float64(-0.0162))]
  steps near 150 [-0.3 -0.5  0.2 -0.5 -1.3 -0.4 -0.9 -0.1  1. ]
  steps near 225 [ 1.5 -0.3  0.3  0.3 -0.2  3.9  2.4  2.1  0.1]
  steps near 300 [-0.9 -0.1  0.1  0.4  1.4 -1.9  1.  -0.1  0.6]
  biggest steps frame [np.int64(42), np.int64(60), np.int64(72), np.int64(82), np.int64(110), np.int64(156), np.int64(227), np.int64(228), np
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/tr.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"])
for c in nb["cells"][:7]: print("-----",c["cell_type"],c["metadata"],c.get("id")); print("".join(c["source"])[:1800])
for c in nb["cells"][-2:]: print("-----",c["cell_type"],c["metadata"]); print("".join(c["source"])[:3500])
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; grep -ln "ebrains:" entries/*/entry.yaml | wc -l; python - <<'E'
import json
s=json.load(open("schema/attempt.schema.json")); print(json.dumps(s)[:9000])
E
```

```
Exit code 1
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown {} 55a2264c
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py --help; grep -n "local path\|def check\|embedded\|image\|tag" tools/entry.py | head -60; grep -n "riefolo" -r README.md papers/*.yaml docs/*.md | head
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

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
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
find . -name "attempt.schema.json" -not -path "./.git/*"; S=$(find . -name attempt.schema.json -not -path "./.git/*"|head -1); python -c "
import json,sys
s=json.load(open('$S'))
def strip(o):
    return {k:strip(v) for k,v in o.items() if k!='description'} if isinstance(o,dict) else [strip(x) for x in o] if isinstance(o,list) else o
print(json.dumps(strip(s))[:9000])"
grep -n -i "ebrains" tools/entry.py tools/archives/*.py tools/datasets.py docs/archives.md | head -40; sed -n 240,330p tools/entry.py; cat tools/readme_row.py | head -30; grep -rhn "ebrains:" entries/*/entry.yaml | head; ls .github/workflows; grep -n "readme" -i .github/workflows/attempt.yml | head; cat questions/README.md | head -30
```

```
./tools/api_schemas/attempt.schema.json
./schemas/attempt.schema.json
{"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": "https://encorescience.org/api/schemas/attempt.schema.json", "title": "Encore registry API: an attempt", "type": "object", "allOf": [{"$ref": "common.schema.json#/$defs/attempt_fields"}], "properties": {"id": {"type": "string"}, "url": {"type": "string", "format": "uri"}, "page": {"type": "string"}, "generated": {"type": "string", "format": "date-time"}, "caution": {"type": "string"}, "paper_key": {"type": ["string", "null"]}, "paper_url": {"type": ["string", "null"], "format": "uri"}, "current": {"type": "boolean"}, "by_dataset": {"type": "array", "items": {"type": "object", "title": "Dataset of an attempt", "properties": {"key": {"type": "string"}, "label": {"type": "string"}, "dataset": {"$ref": "common.schema.json#/$defs/dataset_version"}, "dataset_version": {"type": "string"}, "findings": {"type": "array", "items": {"$ref": "common.schema.json#/$defs/finding"}}, "url": {"type": "string", "format": "uri"}, "api": {"type": "string", "format": "uri"}}, "required": ["key", "label", "dataset", "dataset_version", "findings", "url", "api"]}}, "transcripts": {"type": "array", "items": {"type": "string", "format": "uri"}}}, "required": ["id", "url", "page", "generated", "caution", "paper_key", "paper_url", "current", "by_dataset", "transcripts"]}
tools/archives/ebrains.py:6:    key="ebrains", label="EBRAINS", name="EBRAINS", url="https://doi.org/10.25493/{id}", case="upper",
tools/archives/ebrains.py:7:    access=("Read the files anonymously through the EBRAINS data proxy "
tools/archives/ebrains.py:8:            "(https://data-proxy.ebrains.eu/api/v1/public/datasets/{kg_id}/<file>), as "
tools/archives/ebrains.py:9:            "docs/archives/ebrains.md says: stream each file into memory with fsspec; do not download them to disk."),
tools/archives/ebrains.py:10:    list="ebrains.json", builder="tools/build_ebrains_targets.py", hosts=("
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,232p tools/entry.py; curl -sS -m 25 https://api.datacite.org/dois/10.25493/9V51-TJT | python -c "import json,sys; a=json.load(sys.stdin)['data']['attributes']; print({k:a[k] for k in ('titles','version','publicationYear','dates','relatedIdentifiers','url','registered','updated')})" & 
(curl -sS -m 40 https://search.kg.ebrains.eu/api/groups/public/documents/d1a381b3-fa2f-4801-89ca-7cacf61ec2b3 | head -c 6000 > $TMPDIR/w/kg.txt) 2>&1 & wait; echo; cat $TMPDIR/w/kg.txt
python -c "
import json,yaml
s=json.load(open('schemas/attempt.schema.json'))
c=json.load(open('schemas/entry.schema.json'))
print(json.dumps(c['properties'].get('related'))[:1500]); print(json.dumps(s)[:200]); print(list(s.get('\$defs',{})), list(s['properties']))
print(json.dumps(s['properties']['outcomes'])[:3000]); print(json.dumps(s['properties']['findings'])[:3000]); print(json.dumps(s['properties'].get('datasets'))[:1500])"
sed -n 1,40p $(ls attempts/*.yaml | tail -1 | xargs -I{} echo /dev/null)
```

Result: the fetched text is not kept.

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/239f73fe312850a52cbf1654e1ba0e4c/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
mkdir -p entries/riefolo-2019; cd entries/riefolo-2019
cat > requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
requests
scipy
E
cat > riefolo.py <<'E'
"""Loading and measures for the calcium imaging workbook of EBRAINS 9V51-TJT.

Riefolo et al. (2019), J. Am. Chem. Soc., doi:10.1021/jacs.9b03505. The dataset (DOI
10.25493/9V51-TJT) is one Excel workbook with the source data of Fig. 3a to 3d. EBRAINS gives the
version no name; it is the only one, and is called v1 here (ebrains:9V51-TJT/v1). The workbook is
streamed into memory from the EBRAINS data proxy and nothing is written to disk.

Where the parameters come from:

- FRAME_S, one image every 4 s: SI 4.1 ("an imaging interval of 4 seconds"), and the interval cell
  of each sheet.
- PERIODS, in minutes: the claims file's header, which reads them from the axes and bars of Fig. 3a
  and 3b, as the paper prints no times. Fig. 3c has a 2 min scale bar in place of an axis. Measured
  on it, the drug bar starts 3.0 min, the 365 nm bar 10.0 min and the 460 nm bar 15.0 min after the
  start of the traces, and the traces last 25 min, so the same periods are used for it.
- F0 (open in the paper; the claims file's two readings): `f_over_f0` uses the mean of the cell over
  the 3 min before the drug, and `Recording.supplied` holds F/F0 as the workbook supplies it, where
  F0 is the mean of the first 31 frames.
- Response sizes P, M and T, and the rule for a response on an average trace: the claims file's
  header. The paper gives neither.
- `classify`: an assumption, described there.
"""

from __future__ import annotations

import hashlib
import io
from dataclasses import dataclass
from functools import lru_cache

import fsspec
import numpy as np
import openpyxl
from openpyxl.utils import column_index_from_string
from scipy.signal import find_peaks

DATASET = "ebrains:9V51-TJT/v1"
KG_ID = "d1a381b3-fa2f-4801-89ca-7cacf61ec2b3"
URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
WORKBOOK = "Characterization-of-PAI.xlsx"

FRAME_S = 4.0
PERIODS = {"baseline": (0, 3), "drug": (3, 10), "365 nm": (10, 15), "460 nm": (15, 20), "after": (20, 25)}


@lru_cache(maxsize=None)
def workbook_bytes() -> bytes:
    with fsspec.open(URL + WORKBOOK) as f:
        return f.read()


def workbook_md5() -> str:
    return hashlib.md5(workbook_bytes()).hexdigest()


@lru_cache(maxsize=None)
def workbook(formulas: bool = False):
    """The workbook with its stored values, or with its formulas."""
    return openpyxl.load_workbook(io.BytesIO(workbook_bytes()), data_only=not formulas)


def block(sheet: str, first: str, last: str, row0: int, row1: int) -> np.ndarray:
    """A rectangle of numbers, rows by columns; anything that is not a number is NaN."""
    rows = workbook()[sheet].iter_rows(min_row=row0, max_row=row1, min_col=column_index_from_string(first),
                                       max_col=column_index_from_string(last), values_only=True)
    return np.array([[v if isinstance(v, (int, float)) else np.nan for v in r] for r in rows], float)


@dataclass
class Recording:
    name: str
    raw: np.ndarray       # fluorescence, frames by cells
    supplied: np.ndarray  # F/F0 as the workbook gives it
    cells: list

    @property
    def minutes(self):
        return np.arange(len(self.raw)) * FRAME_S / 60


def load() -> dict:
    """The recordings, each with the frames and cells of one block of the workbook."""
    names3c = [c.value for c in workbook()["Fig. 3C"][3][1:8]]
    names3b = [f"{e} {c.value}" for e, c in zip(["exp_2"] * 3 + ["exp_5"] * 5, workbook()["Fig. 3B"][4][1:9])]
    n1 = [f"cell{i}" for i in range(1, 71)]
    n2 = [f"cell{i}" for i in range(1, 61)]
    pai10 = block("Fig. 3C", "B", "H", 4, 699), block("Fig. 3C", "Q", "W", 4, 699)
    return {
        "ipx_1": Recording("30 pM IPX, first recording", block("Fig. 3A", "B", "BS", 5, 304),
                           block("Fig. 3A", "BT", "EK", 5, 304), n1),
        "ipx_2": Recording("30 pM IPX, second recording", block("Fig. 3A", "EQ", "GX", 5, 154),
                           block("Fig. 3A", "GY", "JF", 5, 154), n2),
        "pai_30": Recording("30 pM trans-PAI", block("Fig. 3B", "B", "I", 5, 379),
                            block("Fig. 3B", "K", "R", 5, 379), names3b),
        # The published panel shows the first 25 min (375 frames). The rest of the sheet is the
        # recording of the Fig. 3A sheet (see the notebook), so it is kept apart.
        "pai_10": Recording("10 pM trans-PAI", pai10[0][:375], pai10[1][:375], names3c),
        "pai_10_tail": Recording("rest of the Fig. 3C sheet", pai10[0][375:], pai10[1][375:], names3c),
    }


def frames(period, n: int) -> slice:
    """Frames of a period, given by name or as (start, end) in minutes, end excluded."""
    a, b = PERIODS[period] if isinstance(period, str) else period
    return slice(int(round(a * 60 / FRAME_S)), min(int(round(b * 60 / FRAME_S)), n))


def f_over_f0(rec: Recording, reading: str = "a") -> np.ndarray:
    """F/F0 per cell. Reading a: F0 is the mean over the 3 min before the drug. Reading b: as supplied."""
    if reading == "b":
        return rec.supplied
    return rec.raw / rec.raw[frames("baseline", len(rec.raw))].mean(axis=0)


def mean_sem(f: np.ndarray):
    return f.mean(axis=1), f.std(axis=1, ddof=1) / np.sqrt(f.shape[1])


def sizes(f: np.ndarray, period) -> dict:
    """Response size of a period under the claims file's readings P, M and T."""
    part = f[frames(period, len(f))]
    return {"P": float((part.max(axis=0) - 1).mean()), "M": float(part.mean() - 1),
            "T": float(part.mean(axis=1).max() - 1)}


def response(f: np.ndarray, period) -> dict:
    """The claims file's rule: the peak of the average trace minus its SEM is above the highest value of
    average plus SEM in the baseline."""
    mean, sem = mean_sem(f)
    s, base = frames(period, len(f)), frames("baseline", len(f))
    k = s.start + int(np.argmax(mean[s]))
    bound = float((mean[base] + sem[base]).max())
    return {"cells": f.shape[1], "peak": float(mean[k]), "peak_sem": float(sem[k]), "peak_min": k * FRAME_S / 60,
            "peak_minus_sem": float(mean[k] - sem[k]), "baseline_bound": bound,
            "holds": bool(mean[k] - sem[k] > bound)}


def classify(trace: np.ndarray, period, reference, k_sd: float = 3.0, prominence: float = 0.08) -> dict:
    """The time course of one cell in a period, after the three types of the claim's criterion.

    The paper defines no type and gives no threshold, so everything here is an assumption. The trace is
    smoothed over 3 frames. The level to compare with is the mean of the reference window plus `k_sd` of
    its standard deviations (3, a common choice). A peak has a prominence of at least `prominence` in
    F/F0. Oscillatory: two or more peaks. Transient: one peak, with the last minute of the period back
    below the level. Step: at least 90% of the frames from the first crossing of the level to the end of
    the period above it, and no two separate peaks. Anything else is given as none.
    """
    smooth = np.convolve(np.pad(trace, 1, mode="edge"), np.ones(3) / 3, mode="valid")
    ref, s = frames(reference, len(trace)), frames(period, len(trace))
    level = smooth[ref].mean() + k_sd * smooth[ref].std(ddof=1)
    part = smooth[s]
    # Prominence is measured with the minute before the period included, so that a rise at its start counts.
    pad = 15
    peaks, _ = find_peaks(smooth[s.start - pad:s.stop], prominence=prominence)
    n_peaks = int((peaks >= pad).sum())
    above = part > level
    first = int(np.argmax(above)) if above.any() else None
    stays = float(above[first:].mean()) if first is not None else 0.0
    end_above = bool(part[-15:].mean() > level)
    if n_peaks >= 2:
        kind = "oscillatory"
    elif n_peaks == 1 and not end_above:
        kind = "transient"
    elif first is not None and stays >= 0.9 and end_above:
        kind = "step"
    else:
        kind = "none"
    return {"type": kind, "peaks": n_peaks, "fraction_above": round(stays, 2), "end_above": end_above}
E
cat > $TMPDIR/w/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import riefolo as r, pandas as pd
R=r.load(); print(r.workbook_md5())
for k in R:
    if k!="pai_10_tail": print(k,r.response(r.f_over_f0(R[k]),"drug"), r.response(r.f_over_f0(R[k],"b"),"drug"))
f=r.f_over_f0(R["pai_10"])
for ks in (2,3,5):
  for pr in (.05,.08,.1,.15):
    print(ks,pr,[r.classify(f[:,j],"drug","baseline",ks,pr)["type"][:4] for j in range(7)],[r.classify(f[:,j],"460 nm",(14,15),ks,pr)["type"][:4] for j in range(7)])
print([r.classify(f[:,j],p,b) for j in range(7) for p,b in (("drug","baseline"),("460 nm",(14,15)))])
E
timeout 100 uv run -q --no-project --with-requirements requirements.in python $TMPDIR/w/t.py .
```

```
fd205635ff84766eaf45f9ca5de290ee
ipx_1 {'cells': 70, 'peak': 1.2681814005331242, 'peak_sem': 0.013403650615064149, 'peak_min': 3.6666666666666665, 'peak_minus_sem': 1.2547777499180601, 'baseline_bound': 1.012572206118771, 'holds': True} {'cells': 70, 'peak': 1.269338401923233, 'peak_sem': 0.013589679831976963, 'peak_min': 3.6666666666666665, 'peak_minus_sem': 1.255748722091256, 'baseline_bound': 1.013390439171417, 'holds': True}
ipx_2 {'cells': 60, 'peak': 1.1688340489658742, 'peak_sem': 0.011435985036064151, 'peak_min': 3.466666666666667, 'peak_minus_sem': 1.15739806392981, 'baseline_bound': 1.0230213790844858, 'holds': True} {'cells': 60, 'peak': 1.166345531297029, 'peak_sem': 0.011434005715085807, 'peak_min': 3.466666666666667, 'peak_minus_sem': 1.154911525581943, 'baseline_bound': 1.0205026250141553, 'holds': True}
pai_30 {'cells': 8, 'peak': 1.1318799762967835, 'peak_sem': 0.056876895807581186, 'peak_min': 4.6, 'peak_minus_sem': 1.0750030804892023, 'baseline_bound': 1.0513324666314612, 'holds': True} {'cells': 8, 'peak': 1.1318048977444812, 'peak_sem': 0.05679825089716906, 'peak_min': 4.6, 'peak_minus_sem': 1.075006646847312, 'baseline_bound': 1.048895025137589, 'holds': True}
pai_10 {'cells': 7, 'peak': 1.1779278110357831, 'peak_sem': 0.06149295880890824, 'peak_min': 4.866666666666666, 'peak_minus_sem': 1.116434852226875, 'baseline_bound': 1.0295932770786003, 'holds': True} {'cells': 7, 'peak': 1.1792506403989538, 'peak_sem': 0.06057380256869595, 'peak_min': 4.866666666666666, 'peak_minus_sem': 1.1186768378302578, 'baseline_bound': 1.0317332824174885, 'holds': True}
2 0.05 ['osci', 'osci', 'osci', 'tran', 'osci', 'tran', 'tran'] ['tran', 'tran', 'osci', 'tran', 'step', 'tran', 'tran']
2 0.08 ['osci', 'osci', 'osci', 'tran', 'none', 'tran', 'tran'] ['tran', 'tran', 'osci', 'tran', 'step', 'tran', 'tran']
2 0.1 ['osci', 'osci', 'osci', 'tran', 'none', 'tran', 'tran'] ['tran', 'tran', 'osci', 'tran', 'step', 'tran', 'tran']
2 0.15 ['none', 'none', 'osci', 'tran',
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "categorical" -A14 /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | grep "#" | head -12
cat > $TMPDIR/w/cells.py <<'E'
CODE={}
CODE["load"]='''import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import riefolo as r

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e6e6e3", "grid.linewidth": 0.6, "legend.frameon": False, "font.size": 9})
BLUE, ORANGE = "#2a78d6", "#eb6834"

rec = r.load()
print(f"dataset {r.DATASET}, file {r.WORKBOOK}, {len(r.workbook_bytes())} bytes, md5 {r.workbook_md5()}")'''
CODE["helpers"]='''def table(rows, digits=4):
    print(pd.DataFrame(rows).round(digits).to_string(index=False))


def show_traces(panels, spans=True, ylim=None):
    """Average F/F0 with a band of SEM. The y range covers every value of average plus or minus SEM."""
    fig, axes = plt.subplots(1, len(panels), figsize=(5.2 * len(panels), 3), squeeze=False)
    for ax, (title, series) in zip(axes[0], panels):
        for (label, f), color in zip(series, (BLUE, ORANGE)):
            m, s = r.mean_sem(f)
            t = np.arange(len(m)) * r.FRAME_S / 60
            ax.fill_between(t, m - s, m + s, color=color, alpha=0.25, lw=0)
            ax.plot(t, m, color=color, lw=1.5, label=label)
            print(f"{title}, {label}: average minus/plus SEM from {(m - s).min():.3f} to {(m + s).max():.3f}")
        ax.axvline(3, color="#777777", lw=0.8, ls=":")
        if spans:
            ax.axvspan(10, 15, color="#8a4fbf", alpha=0.10, lw=0)
            ax.axvspan(15, 20, color="#2a78d6", alpha=0.10, lw=0)
        ax.set(title=title, xlabel="time (min)", ylabel="F/F0")
        if len(series) > 1:
            ax.legend()
    plt.tight_layout()
    plt.show()'''
CODE["sanity"]='''print("Sheets:", r.workbook().sheetnames)
table([{"recording": v.name, "frames": v.raw.shape[0], "cells": v.raw.shape[1], "minutes": v.raw.shape[0] * r.FRAME_S / 60,
        "missing values": int(np.isnan(v.raw).sum()), "raw F min": np.nanmin(v.raw), "raw F max": np.nanmax(v.raw),
        "F/F0 min": np.nanmin(v.supplied), "F/F0 max": np.nanmax(v.supplied)} for v in rec.values()], 3)
print("\\nFrame interval written in the sheets (s):", r.workbook()["Fig. 3A"]["A2"].value, r.workbook()["Fig. 3B"]["A2"].value,
      r.workbook()["Fig. 3C"]["P1"].value)
print("\\nSupplied F/F0 against raw F over the mean of its first 31 frames (0 to 120 s), largest difference:")
for k in ("ipx_1", "ipx_2", "pai_30", "pai_10"):
    v = rec[k]
    print(f"  {v.name}: {np.abs(v.supplied - v.raw / v.raw[:31].mean(axis=0)).max():.2g}")
print("\\nIdentical pairs of cells within a recording:")
for k in ("ipx_1", "ipx_2", "pai_30", "pai_10"):
    x = rec[k].raw
    n = sum(np.array_equal(x[:, i], x[:, j]) for i in range(x.shape[1]) for j in range(i))
    print(f"  {rec[k].name}: {n}")
a, b = rec["ipx_1"].raw[:150], rec["ipx_2"].raw
print("Identical cells across the two IPX recordings:", sum(np.array_equal(a[:, i], b[:, j]) for i in range(70) for j in range(60)))
gap = np.isnan(rec["pai_10_tail"].raw).all(axis=1)
print(f"\\nFig. 3C sheet: {gap.sum()} empty frames after the first 375 (25 min), then {(~gap).sum()} frames with data")
print("\\nWhen the drug takes effect, as the first frame where the average is above its baseline mean by 5 SD (min):")
for k in ("ipx_1", "ipx_2", "pai_30", "pai_10"):
    m = r.f_over_f0(rec[k]).mean(axis=1)
    print(f"  {rec[k].name}: {np.argmax(m > m[:45].mean() + 5 * m[:45].std(ddof=1)) * r.FRAME_S / 60:.2f}")'''
CODE["f_ipx"]='''import numpy as np
import riefolo as r

pai_sheet = r.block("Fig. 3C", "B", "H", 4, 699)     # titled "28042017_10pM PAI TRANS"
ipx_sheet = r.block("Fig. 3A", "B", "BS", 5, 304)    # 30 pM IPX, first recording
print("Title of the Fig. 3C sheet:", r.workbook()["Fig. 3C"]["B1"].value)
for j in range(7):
    label = r.workbook()["Fig. 3C"].cell(3, 2 + j).value
    same = [f"cell{i + 1}" for i in range(70) if np.array_equal(pai_sheet[396:, j], ipx_sheet[:, i])]
    print(f"Fig. 3C {label}, frames 397 to 696 (from 26.4 min), identical to Fig. 3A {same}")
words = [c.value for row in r.workbook()["Fig. 3C"].iter_rows() for c in row if isinstance(c.value, str)]
print("The sheet mentions IPX or iperoxo:", any("ipx" in w.lower() or "iperoxo" in w.lower() for w in words))'''
CODE["f_events"]='''import riefolo as r

for sheet in ("Fig. 3A", "Fig. 3B", "Fig. 3C"):
    words = [str(c.value) for row in r.workbook()[sheet].iter_rows() for c in row if isinstance(c.value, str)]
    print(sheet, "text other than cell names:", sorted({w.strip() for w in words if not w.lower().startswith("cell")}))
    print("   comments:", sum(c.comment is not None for row in r.workbook()[sheet].iter_rows() for c in row))'''
CODE["f_avg"]='''import numpy as np
import riefolo as r

ws, wf = r.workbook()["Fig. 3A"], r.workbook(formulas=True)["Fig. 3A"]
print("AVERAGE:", wf["EM5"].value, "| n:", ws["EN5"].value, "| SEM:", wf["EO5"].value)
norm = r.block("Fig. 3A", "BT", "EK", 5, 304)
stored = r.block("Fig. 3A", "EM", "EM", 5, 304)[:, 0]
print("cells in columns BT to EK:", norm.shape[1], "| in BT to EA:", norm[:, :60].shape[1])
print("largest difference of the stored average from 60 cells:", np.abs(stored - norm[:, :60].mean(1)).max(),
      "and from 70 cells:", round(np.abs(stored - norm.mean(1)).max(), 4))
print("peak of the average, 60 cells:", round(stored.max(), 4), "| 70 cells:", round(norm.mean(1).max(), 4))
pooled, second = r.block("Fig. 3A", "JL", "JL", 6, 305)[:, 0], r.block("Fig. 3A", "GY", "JF", 5, 154)
of120 = np.hstack([norm[:150, :60], second]).mean(1)
print("pooled average (column JL), largest difference from the mean of 120 cells over 10 min:", np.abs(pooled[:150] - of120).max())
print("   after 10 min, from the 60 cells of the first recording:", np.abs(pooled[150:] - stored[150:]).max())'''
CODE["f_differs"]='''import numpy as np
import riefolo as r

first, second = r.block("Fig. 3A", "BT", "EK", 5, 304), r.block("Fig. 3A", "GY", "JF", 5, 154)
for name, f in (("first", first), ("second", second)):
    print(f"{name} IPX recording: {f.shape[1]} cells, {len(f) * 4 / 60:.0f} min")
both = np.hstack([first[:150], second])
k = both.mean(1).argmax()
print(f"130 cells pooled: peak {both.mean(1)[k]:.3f} at {k * 4 / 60:.1f} min, SEM there {both[k].std(ddof=1) / 130 ** 0.5:.3f}")
for a, b in ((5, 10), (10, 15), (15, 20)):
    print(f"first recording, {a} to {b} min: mean F/F0 {first[a * 15:b * 15].mean():.3f}")'''
CODE["f_missing"]='''import riefolo as r

print("cells with traces: 10 pM PAI", r.block("Fig. 3C", "B", "H", 4, 4).size, "of 356; 30 pM PAI", r.block("Fig. 3B", "B", "I", 5, 5).size, "of 293")
print("sheets:", r.workbook().sheetnames)
ws = r.workbook()["Fig. 3D"]
print("Fig. 3D columns:", [c.value for c in ws[3]])
print("cell counts or units given in the Fig. 3D sheet:", [c.value for row in ws.iter_rows() for c in row if isinstance(c.value, str) and ("n=" in c.value.lower() or "cells" in c.value.lower())])'''
CODE["f_scale"]='''import numpy as np
import riefolo as r

raw = r.block("Fig. 3B", "B", "I", 5, 379)
print("median raw F, exp_2 cells:", np.median(raw[:, :3], axis=0).round(1), "| exp_5 cells:", np.median(raw[:, 3:], axis=0).round(0))'''
CODE["f_3d"]='''import riefolo as r

ws, wf = r.workbook()["Fig. 3D"], r.workbook(formulas=True)["Fig. 3D"]
names = [ws.cell(3, c).value for c in range(2, 11)]
for row in (4, 5):
    print(ws.cell(row, 1).value)
    for i, n in enumerate(names):
        print("   ", n, "| trans", ws.cell(row, 2 + i).value, "| 365 nm", ws.cell(row, 14 + i).value)
    print("   SEM formulas:", wf.cell(row, 12).value, wf.cell(row, 24).value)
print("IPX row: mean", wf["K6"].value, "| SEM", wf["L6"].value)'''
CODE["c_ipx"]='''panels = []
rows = []
for reading in "ab":
    f1, f2 = r.f_over_f0(rec["ipx_1"], reading), r.f_over_f0(rec["ipx_2"], reading)
    both = np.hstack([f1[:150], f2])          # the 10 min the two recordings share
    for name, f in (("both", both), ("first", f1), ("second", f2), ("first, 60 cells averaged in the sheet", f1[:, :60])):
        rows.append({"F0": reading, "recordings": name, **r.response(f, "drug")})
    if reading == "a":
        panels = [("30 pM IPX", [("first recording", f1), ("second recording", f2)])]
table(rows)
print("\\nPeak minus SEM must be above baseline_bound, the highest average plus SEM of 0 to 3 min.")
f = np.hstack([r.f_over_f0(rec["ipx_1"])[:150], r.f_over_f0(rec["ipx_2"])])
own = f[45:].max(0) > f[:45].max(0)
print(f"Cells whose highest F/F0 after IPX is above their highest before: {own.sum()} of {own.size} "
      f"({own[:70].sum()} of 70 and {own[70:].sum()} of 60)")
show_traces(panels, spans=False)'''
CODE["c_light"]='''def light_test(f):
    mean, sem = r.mean_sem(f)
    s365, s460 = r.frames("365 nm", len(f)), r.frames("460 nm", len(f))
    level365, sem365 = mean[s365].mean(), sem[s365].mean()
    k = s460.start + mean[s460].argmax()
    out = []
    for reading, window in (("a, 9 to 10 min", (9, 10)), ("b, 5 to 10 min", (5, 10))):
        before = mean[r.frames(window, len(f))].mean()
        out.append({"level before": reading, "before": before, "365 mean": level365, "change": level365 - before, "SEM": sem365,
                    "not below by more than SEM": bool(level365 >= before - sem365), "460 peak": mean[k],
                    "460 peak - SEM": mean[k] - sem[k], "no rise under 460": bool(mean[k] - sem[k] <= level365)})
    return out

rows = []
for reading in "ab":
    rows += [{"F0": reading, **x} for x in light_test(r.f_over_f0(rec["ipx_1"], reading))]
print("First IPX recording, 70 cells, at the light times of the published figure (the second ends at 10 min):")
table(rows)

print("\\nSlope of the average F/F0 (per min) in 2.5 min windows, and the change between the 20 s before and after each time")
print("in units of the SD of such changes over 5 to 20 min:")
m = r.f_over_f0(rec["ipx_1"]).mean(1)
print("  slopes:", {a: round(np.polyfit(np.arange(38) / 15, m[int(a * 15):int(a * 15) + 38], 1)[0], 4) for a in (5, 7.5, 10, 12.5, 15, 17.4)})
step = np.array([m[i:i + 5].mean() - m[i - 5:i].mean() for i in range(75, 295)])
print("  steps:", {b: round((step[b * 15 - 75] - step.mean()) / step.std(ddof=1), 2) for b in (10, 15)})
show_traces([("30 pM IPX, first recording", [("70 cells", r.f_over_f0(rec["ipx_1"]))])])'''
CODE["c_trans"]='''rows = []
for k, dose in (("pai_30", "30 pM"), ("pai_10", "10 pM")):
    for reading in "ab":
        f = r.f_over_f0(rec[k], reading)
        rows.append({"dose": dose, "F0": reading, "cells from": "all", **r.response(f, "drug")})
        if k == "pai_30":
            rows.append({"dose": dose, "F0": reading, "cells from": "exp_2", **r.response(f[:, :3], "drug")})
            rows.append({"dose": dose, "F0": reading, "cells from": "exp_5", **r.response(f[:, 3:], "drug")})
table(rows)
print("\\nPeak of F/F0 of each cell, 0 to 3 min and 3 to 10 min:")
for k in ("pai_30", "pai_10"):
    f = r.f_over_f0(rec[k])
    table([{"recording": rec[k].name, "cell": c, "before": f[:45, j].max(), "after": f[45:150, j].max()} for j, c in enumerate(rec[k].cells)], 3)
show_traces([("30 pM trans-PAI, 8 cells", [("mean", r.f_over_f0(rec["pai_30"]))]), ("10 pM trans-PAI, 7 cells", [("mean", r.f_over_f0(rec["pai_10"]))])])'''
CODE["c_uv"]='''ws = r.workbook()["Fig. 3D"]
print("Sheet title:", ws["B1"].value, "\\n")
amp = {}
for row, dose in ((4, "10 pM"), (5, "30 pM")):
    trans = np.array([ws.cell(row, c).value for c in range(2, 11)], float)
    cis = np.array([ws.cell(row, c).value for c in range(14, 23)], float)
    amp[dose] = trans, cis
rows = []
for dose, (trans, cis) in amp.items():
    pair = ~np.isnan(trans) & ~np.isnan(cis)
    for name, t, c in (("all values", trans[~np.isnan(trans)], cis[~np.isnan(cis)]), ("experiments with both", trans[pair], cis[pair])):
        rows.append({"dose": dose, "experiments": name, "n trans": len(t), "n 365": len(c), "trans": t.mean(), "trans SEM": t.std(ddof=1) / len(t) ** 0.5,
                     "365 nm": c.mean(), "365 SEM": c.std(ddof=1) / len(c) ** 0.5, "lower under 365 nm": bool(c.mean() < t.mean()),
                     "experiments lower": f"{(cis[pair] < trans[pair]).sum()} of {pair.sum()}"})
print("Mean over experiments of the amplitudes in the Fig. 3D sheet:")
table(rows, 5)

print("\\nThe same comparison on the cells whose traces are deposited, 3 to 10 min against 10 to 15 min:")
rows = []
groups = {("30 pM", "all 8"): ("pai_30", slice(None)), ("30 pM", "exp_2, 3 cells"): ("pai_30", slice(0, 3)),
          ("30 pM", "exp_5, 5 cells"): ("pai_30", slice(3, 8)), ("10 pM", "all 7"): ("pai_10", slice(None))}
for (dose, cells), (k, sel) in groups.items():
    for reading in "ab":
        f = r.f_over_f0(rec[k], reading)[:, sel]
        before, under = r.sizes(f, "drug"), r.sizes(f, "365 nm")
        for size in "PMT":
            rows.append({"dose": dose, "cells": cells, "F0": reading, "size": size, "trans": before[size], "365 nm": under[size], "lower": under[size] < before[size]})
table(rows)
f = r.f_over_f0(rec["pai_30"])
print("\\n30 pM, all 8 cells, mean dF/F0 (M) in each minute under 365 nm:", [round(float(f[m * 15:(m + 1) * 15].mean() - 1), 3) for m in range(10, 15)])'''
CODE["c_uvfig"]='''fig, axes = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
for ax, (dose, (trans, cis)) in zip(axes, amp.items()):
    for t, c in zip(trans, cis):
        ax.plot([0, 1], [t, c], color="#888888", lw=1, marker="o", ms=5)
    ax.errorbar([0, 1], [np.nanmean(trans), np.nanmean(cis)],
                [np.nanstd(v, ddof=1) / np.sqrt((~np.isnan(v)).sum()) for v in (trans, cis)], color=ORANGE, lw=2, marker="s", ms=8, label="mean and SEM")
    ax.set(xticks=[0, 1], xticklabels=["trans-PAI", "365 nm"], xlim=(-0.4, 1.4), title=f"{dose} PAI, one line per experiment", ylabel="dF/F0")
axes[0].legend()
plt.tight_layout()
plt.show()
print("range of the plotted amplitudes:", np.nanmin(np.concatenate([np.concatenate(v) for v in amp.values()])), "to", np.nanmax(np.concatenate([np.concatenate(v) for v in amp.values()])))'''
CODE["c_blue"]='''def restores(f, uv=(10, 15), blue=(15, 20)):
    mean, sem = r.mean_sem(f)
    s = r.frames(blue, len(f))
    k = s.start + mean[s].argmax()
    level = mean[r.frames(uv, len(f))].mean()
    a, b = r.sizes(f, uv), r.sizes(f, blue)
    out = {f"{z} 365": a[z] for z in "PMT"} | {f"{z} 460": b[z] for z in "PMT"}
    return out | {"larger under": "".join(z for z in "PMT" if b[z] > a[z]), "460 peak - SEM": mean[k] - sem[k], "365 mean": level, "rule": bool(mean[k] - sem[k] > level)}

rows = []
for dose, k, sel, cells in (("30 pM", "pai_30", slice(None), "all 8"), ("30 pM", "pai_30", slice(0, 3), "exp_2, 3 cells"),
                            ("30 pM", "pai_30", slice(3, 8), "exp_5, 5 cells"), ("10 pM", "pai_10", slice(None), "all 7")):
    for reading in "ab":
        rows.append({"dose": dose, "cells": cells, "F0": reading, **restores(r.f_over_f0(rec[k], reading)[:, sel])})
table(rows, 3)
print("\\nCells with a higher peak, and a higher mean, under 460 nm than under 365 nm:")
for k in ("pai_30", "pai_10"):
    f = r.f_over_f0(rec[k])
    print(f"  {rec[k].name}: {(f[225:300].max(0) > f[150:225].max(0)).sum()} and {(f[225:300].mean(0) > f[150:225].mean(0)).sum()} of {f.shape[1]}")'''
CODE["c_types"]='''f = r.f_over_f0(rec["pai_10"])
windows = {"before light, 3 to 10 min": ("drug", "baseline"), "460 nm, 15 to 20 min": ("460 nm", (14, 15))}
rows = []
for j, c in enumerate(rec["pai_10"].cells):
    for name, (period, ref) in windows.items():
        rows.append({"cell": c, "period": name, **r.classify(f[:, j], period, ref)})
table(rows)
print("\\nNumbers of cells of each type:")
print(pd.crosstab(pd.DataFrame(rows).period, pd.DataFrame(rows).type).to_string())

print("\\nThe same under other thresholds (oscillatory, transient, step, none), of 7 cells:")
grid = []
for k_sd in (2, 3, 5):
    for prom in (0.05, 0.08, 0.10, 0.15):
        row = {"SD": k_sd, "prominence": prom}
        for name, (period, ref) in windows.items():
            kinds = [r.classify(f[:, j], period, ref, k_sd, prom)["type"] for j in range(7)]
            row[name] = [kinds.count(t) for t in ("oscillatory", "transient", "step", "none")]
        row["all types seen"] = all(sum(row[n][i] for n in windows) > 0 for i in range(3))
        grid.append(row)
table(grid)

fig, axes = plt.subplots(7, 1, figsize=(9, 9), sharex=True)
for j, ax in enumerate(axes):
    ax.plot(rec["pai_10"].minutes, f[:, j], color=BLUE, lw=1)
    ax.axvspan(10, 15, color="#8a4fbf", alpha=0.10, lw=0)
    ax.axvspan(15, 20, color="#2a78d6", alpha=0.10, lw=0)
    ax.axvline(3, color="#777777", lw=0.8, ls=":")
    kinds = [x["type"] for x in rows if x["cell"] == rec["pai_10"].cells[j]]
    ax.set_title(f"{rec['pai_10'].cells[j]}: {kinds[0]} before light, {kinds[1]} under 460 nm", fontsize=8, loc="left")
axes[-1].set_xlabel("time (min)")
fig.supylabel("F/F0")
plt.tight_layout()
plt.show()
print(f"range of the plotted traces: {f.min():.3f} to {f.max():.3f}")'''
CODE["c_pico"]='''rows = []
for reading in "ab":
    ipx = np.hstack([r.f_over_f0(rec["ipx_1"], reading)[:150], r.f_over_f0(rec["ipx_2"], reading)])
    for name, f in (("30 pM IPX", ipx), ("30 pM trans-PAI", r.f_over_f0(rec["pai_30"], reading)), ("10 pM trans-PAI", r.f_over_f0(rec["pai_10"], reading))):
        rows.append({"F0": reading, "drug": name, **r.response(f, "drug")})
table(rows)
same = r.f_over_f0(rec["pai_10"])[45:150].mean(1).max()
tail = r.block("Fig. 3C", "B", "H", 400, 699)
print(f"\\nThe 7 cells given 10 pM PAI and later 30 pM IPX: peak of their average {same:.3f} with PAI and "
      f"{(tail / tail[:45].mean(0))[45:150].mean(1).max():.3f} with IPX")'''
E
cat > $TMPDIR/w/build.py <<'E'
import sys,os,nbformat as nf
W=os.environ["TMPDIR"]+"/w"; sys.path.insert(0,W)
from cells import CODE
import text
nb=nf.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
n=0
for kind,key,*tag in text.ORDER:
    c=nf.v4.new_markdown_cell(text.T[key]) if kind=="m" else nf.v4.new_code_cell(CODE[key])
    if tag: c.metadata["tags"]=list(tag)
    c["id"]=f"c{n:02d}"; n+=1; nb.cells.append(c)
nf.write(nb,"entries/riefolo-2019/reproduce_riefolo_2019.ipynb")
E
cat > $TMPDIR/w/run.py <<'E'
import sys,os; os.environ["MPLBACKEND"]="Agg"; sys.path[:0]=["entries/riefolo-2019",os.environ["TMPDIR"]+"/w"]
from cells import CODE
g={}
for k,c in CODE.items(): print("#####",k); exec(c,g)
E
timeout 150 uv run -q --no-project --with-requirements entries/riefolo-2019/requirements.in python $TMPDIR/w/run.py 2>&1
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
35-  --surface-1:      #191919;
47:## Categorical palette
54-| 1 | blue | `#257de0` | `#338ced` |
55-| 2 | orange | `#f47230` | `#e76624` |
56-| 3 | aqua | `#00b894` | `#00a888` |
57-| 4 | yellow | `#f2a600` | `#d28e05` |
58-| 5 | magenta | `#ee7fac` | `#e24d8b` |
##### load
dataset ebrains:9V51-TJT/v1, file Characterization-of-PAI.xlsx, 1605461 bytes, md5 fd205635ff84766eaf45f9ca5de290ee
##### helpers
##### sanity
Sheets: ['Overview', 'Fig. 3A', 'Fig. 3B', 'Fig. 3C', 'Fig. 3D']
                  recording  frames  cells  minutes  missing values  raw F min  raw F max  F/F0 min  F/F0 max
 30 pM IPX, first recording     300     70     20.0               0  9294487.0 37811320.0     0.832     1.585
30 pM IPX, second recording     150     60     10.0               0  6478143.0 22193605.0     0.892     1.379
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 1012,1110p paper/*.txt; mkdir -p $TMPDIR/dock; cd $TMPDIR/dock
(curl -sS -m 30 -o 4mqt.pdb -w "%{http_code}\n" https://files.rcsb.org/download/4MQT.pdb; grep -c CA 4mqt.pdb; grep "^HETNAM\|^HET " 4mqt.pdb) &
(timeout 60 uv run -q --no-project --python 3.12 --with vina,meeko,rdkit,gemmi,numpy,scipy,setuptools python -c "import vina,meeko,rdkit;print('vina',vina.__version__,'meeko',meeko.__version__,rdkit.__version__)" 2>&1 | tail -5) & wait
```

**Agent calls Bash**

```bash
grep -n "python" entries/fouke-2025/requirements.lock.txt | head -3; grep -n "registry's current\|DEFAULT_PY\|PYTHON *=" tools/entry.py; grep -n "Phthalimide-Azo-Iperoxo, PAI (1)" -A18 paper/*.txt; ls docs/ ; nproc
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd 
cat > entries/riefolo-2019/docking.py <<'E'
"""Docking of PAI to the active human M2 receptor, after SI 5.1 of Riefolo et al. (2019).

From SI 5.1: PDB 4MQT chain A without ligands, ions and water; new side-chain rotamers for Tyr-104,
Tyr-403 and Tyr-426 and nothing else moved; a rigid receptor; every rotatable bond of the ligand
free; the grid box below; exhaustiveness 8, other settings at their defaults; three runs per isomer
and the best pose of each.

What differs or is chosen here:
- The rotamers are not given in the paper. Every combination of the common tyrosine rotamers of the
  penultimate rotamer library (Lovell et al. 2000: p90, t80, m-85, m-30) and of the crystal
  conformation is built, and those without a clash are docked (`receptor_models`).
- AutoDock Vina 1.2 replaces the Vina in PyRx 0.8, with the same (`vina`) scoring function.
- Hydrogens come from PDBFixer (receptor) and RDKit (ligand), and the ligand geometry from RDKit's
  MMFF94 in place of Chem3D's MM2. The Vina score uses no charges, so none are assigned.
- A pose is assigned to the orthosteric site by distance (`site_of`), as the paper judged it by eye.
"""

from __future__ import annotations

import io
import itertools
import os
import tempfile

import fsspec
import numpy as np
from meeko import MoleculePreparation, PDBQTWriterLegacy
from openmm.app import PDBFile
from pdbfixer import PDBFixer
from rdkit import Chem
from rdkit.Chem import AllChem
from scipy.spatial import cKDTree
from vina import Vina

PDB_URL = "https://files.rcsb.org/download/4MQT.pdb"
CENTER, SIZE = [-2.98, -11.92, -12.00], [10.08, 27.44, 28.96]   # SI 5.1
EXHAUSTIVENESS = 8                                              # SI 5.1
LID = ("104", "403", "426")                                     # SI 5.1
ROTAMERS = {"p90": (62, 90), "t80": (-177, 80), "m-85": (-65, -85), "m-30": (-65, -30)}
CLASH = 3.0      # heavy atoms closer than this (Angstrom) clash; a standard, lenient cut-off
SMILES = {iso: f"O=C1c2ccccc2C(=O)N1CCC[N+](C)(C)Cc1ccc(/N=N{b}c2ccc(C[N+](C)(C)CC#CCOC3=NOCC3)cc2)cc1"
          for iso, b in (("trans", "/"), ("cis", "\\"))}
RING = Chem.MolFromSmarts("C1=NOCC1")                   # the isoxazoline of the iperoxo moiety
IPX_N = Chem.MolFromSmarts("[N+](C)(C)CC#C")            # its ammonium, first atom
PHT = Chem.MolFromSmarts("O=C1c2ccccc2C(=O)N1")


def pdb_text() -> str:
    with fsspec.open(PDB_URL, "rt") as f:
        return f.read()


def iperoxo(text: str) -> np.ndarray:
    """Heavy atoms of the iperoxo of the crystal structure (residue IXO of chain A)."""
    return np.array([[float(x[30:38]), float(x[38:46]), float(x[46:54])] for x in text.splitlines()
                     if x.startswith("HETATM") and x[17:20] == "IXO" and x[21] == "A"])


def receptor_atoms(text: str) -> list:
    """Chain A with missing side-chain atoms and hydrogens added: residue number, residue, atom, element, xyz."""
    chain = "\n".join(x for x in text.splitlines() if x.startswith("ATOM") and x[21] == "A" and x[16] in " A")
    fixer = PDBFixer(pdbfile=io.StringIO(chain + "\nEND\n"))
    fixer.missingResidues = {}          # the gap of the third intracellular loop is left open
    fixer.findNonstandardResidues()
    fixer.findMissingAtoms()
    fixer.addMissingAtoms(seed=1)
    fixer.addMissingHydrogens(7.4)
    out = io.StringIO()
    PDBFile.writeFile(fixer.topology, fixer.positions, out, keepIds=True)
    atoms = []
    for x in out.getvalue().splitlines():
        if x.startswith("ATOM") or x.startswith("HETATM"):
            atoms.append([x[22:26].strip(), x[17:20], x[12:16].strip(), x[76:78].strip(),
                          np.array([float(x[30:38]), float(x[38:46]), float(x[46:54])])])
    return atoms


def dihedral(p):
    b0, b1, b2 = p[0] - p[1], p[2] - p[1], p[3] - p[2]
    b1 = b1 / np.linalg.norm(b1)
    v, w = b0 - (b0 @ b1) * b1, b2 - (b2 @ b1) * b1
    return np.degrees(np.arctan2(np.cross(b1, v) @ w, v @ w))


def turn(x, a, b, degrees):
    """Rotate points x about the axis from a to b."""
    k = (b - a) / np.linalg.norm(b - a)
    t = np.radians(degrees)
    v = x - a
    return a + v * np.cos(t) + np.cross(k, v) * np.sin(t) + np.outer(v @ k, k) * (1 - np.cos(t))


def set_rotamer(names, xyz, chi1, chi2):
    """The atoms of one tyrosine with its side chain turned to chi1 and chi2 (degrees)."""
    at = {n: i for i, n in enumerate(names)}
    xyz = xyz.copy()
    back = {"N", "CA", "C", "O", "H", "HA", "CB"}
    for quad, target, fixed in ((("N", "CA", "CB", "CG"), chi1, back), (("CA", "CB", "CG", "CD1"), chi2, back | {"HB2", "HB3", "CG"})):
        move = [i for n, i in at.items() if n not in fixed]
        now = dihedral([xyz[at[n]] for n in quad])
        xyz[move] = turn(xyz[move], xyz[at[quad[1]]], xyz[at[quad[2]]], target - now)
    return xyz


def receptor_models(atoms) -> list:
    """Every combination of rotamers at the three tyrosines, with the closest heavy-atom contact of the turned
    side chains to the rest of the protein and to each other."""
    xyz = np.array([a[4] for a in atoms])
    heavy = np.array([a[3] != "H" for a in atoms])
    where = {n: np.array([i for i, a in enumerate(atoms) if a[0] == n]) for n in LID}
    side = {n: np.array([i for i in where[n] if atoms[i][2] in ("CG", "CD1", "CD2", "CE1", "CE2", "CZ", "OH")]) for n in LID}
    lid = np.concatenate([where[n] for n in LID])
    rest = np.array([i for i in np.flatnonzero(heavy) if i not in set(lid)])
    tree = cKDTree(xyz[rest])
    options = {}
    for n in LID:
        names = [atoms[i][2] for i in where[n]]
        options[n] = [("crystal", xyz[where[n]])] + [(k, set_rotamer(names, xyz[where[n]], *v)) for k, v in ROTAMERS.items()]
    models = []
    for combo in itertools.product(*(options[n] for n in LID)):
        new = xyz.copy()
        for n, (_, x) in zip(LID, combo):
            new[where[n]] = x
        turned = [n for n, (k, _) in zip(LID, combo) if k != "crystal"]
        d = [np.inf]
        for n in turned:
            d.append(tree.query(new[side[n]])[0].min())
            others = np.concatenate([[i for i in where[m] if heavy[i]] for m in LID if m != n])
            d.append(cKDTree(new[others]).query(new[side[n]])[0].min())
        models.append({"rotamers": tuple(k for k, _ in combo), "closest": float(min(d)), "xyz": new})
    return models


AROMATIC = {"PHE": {"CG", "CD1", "CD2", "CE1", "CE2", "CZ"}, "TYR": {"CG", "CD1", "CD2", "CE1", "CE2", "CZ"},
            "TRP": {"CG", "CD1", "CD2", "CE2", "CE3", "CZ2", "CZ3", "CH2"}, "HIS": {"CG", "CD2", "CE1"}}


def receptor_pdbqt(atoms, xyz) -> str:
    """AutoDock atom types, with polar hydrogens only. Charges are written as 0, which the Vina score does not use."""
    heavy = np.array([a[3] != "H" for a in atoms])
    tree = cKDTree(xyz[heavy])
    index = np.flatnonzero(heavy)
    parent = {i: index[tree.query(xyz[i])[1]] for i in np.flatnonzero(~heavy)}
    has_h = {j for j in parent.values()}
    lines = []
    for i, (num, res, name, el, _) in enumerate(atoms):
        if el == "H":
            if atoms[parent[i]][3] not in "NOS":
                continue
            kind = "HD"
        elif el == "C":
            kind = "A" if name in AROMATIC.get(res, ()) else "C"
        elif el == "N":
            kind = "NA" if res == "HIS" and name in ("ND1", "NE2") and i not in has_h else "N"
        else:
            kind = {"O": "OA", "S": "SA"}[el]
        lines.append(f"ATOM  {len(lines) + 1:5d} {name:<4s} {res} A{int(num):4d}    {xyz[i][0]:8.3f}{xyz[i][1]:8.3f}{xyz[i][2]:8.3f}"
                     f"  1.00  0.00     0.000 {kind:<2s}")
    return "\n".join(lines) + "\n"


def ligand(isomer: str):
    """The molecule in RDKit and its PDBQT."""
    mol = Chem.AddHs(Chem.MolFromSmiles(SMILES[isomer]))
    AllChem.EmbedMolecule(mol, randomSeed=1)       # a start geometry: Vina samples every torsion again
    AllChem.MMFFOptimizeMolecule(mol, maxIters=5000)
    setup = MoleculePreparation().prepare(mol)[0]
    text, ok, message = PDBQTWriterLegacy.write_string(setup)
    if not ok:
        raise RuntimeError(message)
    return mol, text


def azo_dihedral(mol) -> float:
    m = mol.GetSubstructMatch(Chem.MolFromSmarts("cN=Nc"))
    return abs(dihedral(mol.GetConformer().GetPositions()[list(m)]))


def pose_xyz(pose: str, ligand_text: str, n_atoms: int) -> np.ndarray:
    """Heavy-atom coordinates of the first pose in RDKit's atom order, from Meeko's index map."""
    pairs = []
    for x in ligand_text.splitlines():
        if x.startswith("REMARK SMILES IDX"):
            v = [int(k) for k in x.split()[3:]]
            pairs += list(zip(v[::2], v[1::2]))
    at = {int(x[6:11]): [float(x[30:38]), float(x[38:46]), float(x[46:54])] for x in pose.split("ENDMDL")[0].splitlines()
          if x.startswith(("ATOM", "HETATM"))}
    out = np.full((n_atoms, 3), np.nan)
    for smiles_index, serial in pairs:
        out[smiles_index - 1] = at[serial]
    return out


def docker(receptor_text: str, cpu: int, seed: int) -> Vina:
    v = Vina(sf_name="vina", cpu=cpu, seed=seed, verbosity=0)
    with tempfile.NamedTemporaryFile("w", suffix=".pdbqt", delete=False) as f:   # Vina reads a receptor from a file only
        f.write(receptor_text)
    try:
        v.set_receptor(f.name)
    finally:
        os.unlink(f.name)
    v.compute_vina_maps(center=CENTER, box_size=SIZE)
    return v


def site_of(mol, xyz, ipx) -> dict:
    """Distance of the centres of the iperoxo moiety (from its ammonium to its isoxazoline) and of the
    phthalimide to the centre of the crystal's iperoxo. The part in the orthosteric site is the one within 4
    Angstrom of it, about half the length of iperoxo (an assumption)."""
    match = mol.GetSubstructMatch(Chem.MolFromSmarts("[N+](C)(C)CC#CCOC1=NOCC1"))
    d_ipx = float(np.linalg.norm(xyz[list(match)].mean(0) - ipx.mean(0)))
    d_pht = float(np.linalg.norm(xyz[list(mol.GetSubstructMatch(PHT))].mean(0) - ipx.mean(0)))
    part = "iperoxo" if d_ipx <= min(4, d_pht) else "phthalimide" if d_pht <= 4 else "neither"
    return {"iperoxo_dist": d_ipx, "phthalimide_dist": d_pht, "orthosteric": part}


def dock(job) -> dict:
    """One Vina run: receptor text, ligand, seed. Returns the best pose's affinity and place."""
    name, receptor_text, isomer, mol, ligand_text, seed, ipx, exhaustiveness = job
    v = docker(receptor_text, 1, seed)
    v.set_ligand_from_string(ligand_text)
    v.dock(exhaustiveness=exhaustiveness, n_poses=9)
    if len(v.energies(n_poses=1)) == 0:
        return {"model": name, "isomer": isomer, "seed": seed, "affinity": np.nan}
    xyz = pose_xyz(v.poses(n_poses=1), ligand_text, mol.GetNumAtoms())
    return {"model": name, "isomer": isomer, "seed": seed, "affinity": float(v.energies(n_poses=1)[0][0]), **site_of(mol, xyz, ipx)}
E
printf 'aiohttp\nfsspec\ngemmi\nmatplotlib\nmeeko\nnumpy\nopenmm\nopenpyxl\npandas\npdbfixer\nrdkit\nrequests\nscipy\nvina\n' > entries/riefolo-2019/requirements.in
cat > $TMPDIR/w/dt.py <<'E'
import sys,time; sys.path.insert(0,"entries/riefolo-2019")
import docking as d, numpy as np
t=d.pdb_text(); ipx=d.iperoxo(t); print("ipx",ipx.shape,ipx.mean(0)); print([x for x in t.splitlines() if x.startswith("REVDAT")][:2])
a=d.receptor_atoms(t); print(len(a))
xyz=np.array([x[4] for x in a])
for n in d.LID:
    p={x[2]:x[4] for x in a if x[0]==n}; print(n,[x[1] for x in a if x[0]==n][0],round(d.dihedral([p[k] for k in("N","CA","CB","CG")])),round(d.dihedral([p[k] for k in("CA","CB","CG","CD1")])))
M=d.receptor_models(a); c=np.array([m["closest"] for m in M])
print(len(M),{k:int((c>=k).sum()) for k in (2.5,2.8,3.0,3.2)}); print([(m["rotamers"],round(m["closest"],2)) for m in M if m["closest"]>=3.0])
for iso in("trans","cis"):
    mol,txt=d.ligand(iso); print(iso,round(d.azo_dihedral(mol)),txt.count("BRANCH")//2)
    q=[m for m in M if m["closest"]>=3.0][-1]
    s=time.time(); print(d.dock((q["rotamers"],d.receptor_pdbqt(a,q["xyz"]),iso,mol,txt,1,ipx,8)),round(time.time()-s,1),"s on 1 cpu",flush=True)
E
timeout 600 uv run -q --no-project --python 3.13 --with-requirements entries/riefolo-2019/requirements.in python $TMPDIR/w/dt.py 2>&1 | tail -30
```

```
self.find_sources()
             ~~~~~~~~~~~~~~~~~^^
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/command/egg_info.py", line 350, in find_sources
             mm.run()
             ~~~~~~^^
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/command/egg_info.py", line 572, in run
             self.add_defaults()
             ~~~~~~~~~~~~~~~~~^^
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/command/egg_info.py", line 610, in add_defaults
             sdist.add_defaults(self)
             ~~~~~~~~~~~~~~~~~~^^^^^^
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/command/sdist.py", line 113, in add_defaults
             super().add_defaults()
             ~~~~~~~~~~~~~~~~~~~~^^
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/_distutils/command/sdist.py", line 256, in add_defaults
             self._add_defaults_ext()
             ~~~~~~~~~~~~~~~~~~~~~~^^
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/_distutils/command/sdist.py", line 340, in _add_defaults_ext
             build_ext = self.get_finalized_command('build_ext')
           File "/home/runner/.cache/uv/builds-v0/.tmpoEpq3A/lib/python3.13/site-packages/setuptools/_distutils/cmd.py", line 319, in get_finalized_command
[... 10 more lines not kept]
```

**Agent**

Vina has no Python 3.13 build but installs on 3.12, and the entry can be locked to that version.

**Agent calls Bash**

```bash
cd  timeout 600 uv run -q --no-project --python 3.12 --with-requirements entries/riefolo-2019/requirements.in python $TMPDIR/w/dt.py 2>&1 | tail -30
```

```
ipx (14, 3) [-4.14614286 -9.4325     -2.6885    ]
['REVDAT   7   06-NOV-24 4MQT    1       REMARK                                   ', 'REVDAT   6   20-SEP-23 4MQT    1       REMARK SEQADV                            ']
4452
104 TYR -80 70
403 TYR 155 89
426 TYR -112 -118
125 {2.5: 2, 2.8: 1, 3.0: 1, 3.2: 1}
[(('crystal', 'crystal', 'crystal'), inf)]
trans 180 14
{'model': ('crystal', 'crystal', 'crystal'), 'isomer': 'trans', 'seed': 1, 'affinity': -9.655, 'iperoxo_dist': 18.30114058302369, 'phthalimide_dist': 13.528749045251043, 'orthosteric': 'neither'} 174.5 s on 1 cpu
cis 179 14
{'model': ('crystal', 'crystal', 'crystal'), 'isomer': 'cis', 'seed': 1, 'affinity': -9.913, 'iperoxo_dist': 16.077226027973815, 'phthalimide_dist': 19.36862285891154, 'orthosteric': 'neither'} 174.6 s on 1 cpu
```

**Agent**

Two things look wrong before I dock anything more: the "cis" ligand came out trans (179°), and every rotated tyrosine clashes. I'm checking both with quick geometry tests, no docking.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/g.py <<'E'
import sys; sys.path.insert(0,"entries/riefolo-2019")
import docking as d, numpy as np, itertools
from scipy.spatial import cKDTree
from rdkit import Chem
from rdkit.Chem import AllChem
for i,s in d.SMILES.items():
    m=Chem.MolFromSmiles(s); print(i,s[40:75],[str(b.GetStereo()) for b in m.GetBonds() if b.GetBondTypeAsDouble()==2 and b.GetBeginAtom().GetSymbol()==b.GetEndAtom().GetSymbol()=="N"])
    h=Chem.AddHs(m); AllChem.EmbedMolecule(h,randomSeed=1); print(" embed",d.azo_dihedral(h)); AllChem.MMFFOptimizeMolecule(h,maxIters=5000); print(" mmff",d.azo_dihedral(h))
a=d.receptor_atoms(d.pdb_text()); xyz=np.array([x[4] for x in a]); heavy=np.array([x[3]!="H" for x in a])
side=("CG","CD1","CD2","CE1","CE2","CZ","OH")
for n in d.LID:
    w=[i for i,x in enumerate(a) if x[0]==n]; names=[a[i][2] for i in w]; at={k:i for i,k in enumerate(names)}
    rest=[i for i in np.flatnonzero(heavy) if a[i][0]!=n]; tr=cKDTree(xyz[rest]); s=[at[k] for k in side]
    print(n,names); print("  crystal closest",round(tr.query(xyz[w][s])[0].min(),2))
    for k,v in d.ROTAMERS.items():
        x=d.set_rotamer(names,xyz[w],*v); dd,ii=tr.query(x[s]); j=dd.argmin(); q=a[rest[ii[j]]]
        chk=[round(d.dihedral([x[at[u]] for u in z])) for z in(("N","CA","CB","CG"),("CA","CB","CG","CD1"))]
        print("  ",k,chk,"bond",round(np.linalg.norm(x[at["CB"]]-x[at["CG"]]),2),round(np.linalg.norm(x[at["CZ"]]-x[at["OH"]]),2),"closest",round(dd[j],2),side[j],q[:3])
    # chi grid: fraction of free conformers
    g=[(c1,c2,tr.query(d.set_rotamer(names,xyz[w],c1,c2)[s])[0].min()) for c1 in range(-180,180,10) for c2 in range(-90,90,10)]
    print("  free at 3.0/2.8/2.5:",[sum(z[2]>=t for z in g) for t in(3.0,2.8,2.5)], "chi1 values at 2.8",sorted({z[0] for z in g if z[2]>=2.8}))
E
timeout 100 uv run -q --no-project --python 3.12 --with-requirements entries/riefolo-2019/requirements.in python $TMPDIR/w/g.py
```

```
trans N=N/c2ccc(C[N+](C)(C)CC#CCOC3=NOCC3 ['STEREOE']
 embed 179.96931626842314
 mmff 179.5652606620046
cis N=N\c2ccc(C[N+](C)(C)CC#CCOC3=NOCC3 ['STEREOZ']
 embed 0.01445803821696337
 mmff 178.78586680969528
104 ['N', 'H', 'CA', 'HA', 'C', 'O', 'CB', 'HB2', 'HB3', 'CG', 'CD1', 'HD1', 'CD2', 'HD2', 'CE1', 'HE1', 'CE2', 'HE2', 'CZ', 'OH', 'HH']
  crystal closest 2.91
   p90 [62, 90] bond 1.51 1.38 closest 1.54 CE2 ['101', 'ALA', 'CA']
   t80 [-177, 80] bond 1.51 1.38 closest 0.61 CE2 ['155', 'TRP', 'CD2']
   m-85 [-65, -85] bond 1.51 1.38 closest 2.38 CD2 ['100', 'LEU', 'O']
   m-30 [-65, -30] bond 1.51 1.38 closest 2.51 OH ['426', 'TYR', 'OH']
  free at 3.0/2.8/2.5: [np.int64(0), np.int64(18), np.int64(57)] chi1 values at 2.8 [-80]
403 ['N', 'H', 'CA', 'HA', 'C', 'O', 'CB', 'HB2', 'HB3', 'CG', 'CD1', 'HD1', 'CD2', 'HD2', 'CE1', 'HE1', 'CE2', 'HE2', 'CZ', 'OH', 'HH']
  crystal closest 2.99
   p90 [62, 90] bond 1.51 1.38 closest 1.35 OH ['400', 'TRP', 'CE3']
   t80 [-177, 80] bond 1.51 1.38 closest 2.37 CE1 ['422', 'TRP', 'CZ3']
   m-85 [-65, -85] bond 1.51 1.38 closest 0.37 CE2 ['425', 'GLY', 'O']
   m-30 [-65, -30] bond 1.51 1.38 closest 0.69 CZ ['425', 'GLY', 'C']
  free at 3.0/2.8/2.5: [np.int64(6), np.int64(14), np.int64(59)] chi1 values at 2.8 [130, 140, 150]
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p="entries/riefolo-2019/docking.py"; s=open(p).read()
s=s.replace('''CLASH = 3.0      # heavy atoms closer than this (Angstrom) clash; a standard, lenient cut-off''','''CLASH = 2.3      # heavy atoms closer than this (Angstrom) clash. Lenient: at 2.6 no library rotamer fits (see the notebook)''')
s=s.replace('''    AllChem.MMFFOptimizeMolecule(mol, maxIters=5000)
''','''    # MMFF94 turns the cis azo group to trans when it is free, so its dihedral is held: 180 degrees in
    # trans, and 10 in cis, about its value in crystals of cis-azobenzene.
    props = AllChem.MMFFGetMoleculeProperties(mol)
    field = AllChem.MMFFGetMoleculeForceField(mol, props)
    low, high = (-10, 10) if isomer == "cis" else (170, 190)
    field.MMFFAddTorsionConstraint(*mol.GetSubstructMatch(Chem.MolFromSmarts("cN=Nc")), False, low, high, 1000.0)
    field.Minimize(maxIts=20000)
''')
s=s.replace("trans, and 10 in cis, about its value in crystals of cis-azobenzene.","trans, and within 10 of planar in cis, near its value in cis-azobenzene.")
open(p,"w").write(s)
E
cat > $TMPDIR/w/sv.py <<'E'
import sys,time; sys.path.insert(0,"entries/riefolo-2019")
import docking as d, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    ex=int(sys.argv[1]); t=d.pdb_text(); ipx=d.iperoxo(t); a=d.receptor_atoms(t)
    M=[m for m in d.receptor_models(a) if m["closest"]>=d.CLASH]
    print(len(M),[("/".join(m["rotamers"]),round(m["closest"],2)) for m in M])
    L={i:d.ligand(i) for i in d.SMILES}; print({i:round(d.azo_dihedral(L[i][0]),1) for i in L})
    J=[("/".join(m["rotamers"]),d.receptor_pdbqt(a,m["xyz"]),i,L[i][0],L[i][1],1,ipx,ex) for m in M for i in L]
    s=time.time()
    with ProcessPoolExecutor(4) as p: R=pd.DataFrame(list(p.map(d.dock,J)))
    print(round(time.time()-s),"s"); print(R.round(2).to_string())
E
timeout 900 uv run -q --no-project --python 3.12 --with-requirements entries/riefolo-2019/requirements.in python $TMPDIR/w/sv.py 1; date -u
```

```
12 [('crystal/crystal/crystal', inf), ('crystal/crystal/m-85', 2.34), ('crystal/t80/crystal', 2.37), ('crystal/t80/m-85', 2.34), ('m-85/crystal/crystal', 2.38), ('m-85/crystal/m-85', 2.34), ('m-85/t80/crystal', 2.37), ('m-85/t80/m-85', 2.34), ('m-30/crystal/crystal', 2.51), ('m-30/crystal/m-85', 2.34), ('m-30/t80/crystal', 2.37), ('m-30/t80/m-85', 2.34)]
{'trans': np.float64(179.6), 'cis': np.float64(10.0)}
/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=19) is multi-threaded, use of fork() may lead to deadlocks in the child.
  self.pid = os.fork()
289 s
                      model isomer  seed  affinity  iperoxo_dist  phthalimide_dist  orthosteric
0   crystal/crystal/crystal  trans     1     -9.94         14.79              4.31      neither
1   crystal/crystal/crystal    cis     1     -9.72         15.98             20.49      neither
2      crystal/crystal/m-85  trans     1     -8.70         20.11             15.98      neither
3      crystal/crystal/m-85    cis     1     -5.51         15.44              0.63  phthalimide
4       crystal/t80/crystal  trans     1     -9.66         14.68              4.13      neither
5       crystal/t80/crystal    cis     1     -9.48         12.39             19.15      neither
6          crystal/t80/m-85  trans     1     -8.04         16.36             16.23      neither
7          crystal/t80/m-85    cis     1     -8.35         18.73             14.53      neither
8      m-85/crystal/crystal  trans     1     -7.76         21.04             12.68      neither
9      m-85/crystal/crystal    cis     1    -10.07         17.40             17.69      neither
10        m-85/crystal/m-85  trans     1     -8.81         19.67             11.03      neither
11        m-85/crystal/m-85    cis     1     -9.26         17.79             20.41      neither
12         m-85/t80/crystal  trans     1     -8.84         15.73             15.38 
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/w/full.py <<'E'
import sys,time,zlib,warnings; warnings.filterwarnings("ignore"); sys.path.insert(0,"entries/riefolo-2019")
import docking as d, pandas as pd, os
from concurrent.futures import ProcessPoolExecutor, as_completed
if __name__=="__main__":
    t=d.pdb_text(); ipx=d.iperoxo(t); a=d.receptor_atoms(t)
    M=[m for m in d.receptor_models(a) if m["closest"]>=d.CLASH and m["rotamers"].count("crystal") in (0,3)]
    seed=zlib.crc32(b"riefolo-2019/figs5-1-docking-pose")%2**31
    L={i:d.ligand(i) for i in d.SMILES}
    J=[("/".join(m["rotamers"]),d.receptor_pdbqt(a,m["xyz"]),i,L[i][0],L[i][1],seed+k,ipx,8) for m in M for k in range(3) for i in L]
    s=time.time(); out=[]
    with ProcessPoolExecutor(4) as p:
        for f in as_completed([p.submit(d.dock,j) for j in J]):
            out.append(f.result()); pd.DataFrame(out).to_csv(os.environ["TMPDIR"]+"/w/full.csv",index=False)
    print(round(time.time()-s),"s"); print(pd.DataFrame(out).sort_values(["model","isomer","seed"]).round(2).to_string())
E
timeout 2700 uv run -q --no-project --python 3.12 --with-requirements entries/riefolo-2019/requirements.in python $TMPDIR/w/full.py; date -u
```

**Agent calls Bash**

```bash
cd 
sed -i 's/BLUE, ORANGE = "#2a78d6", "#eb6834"/BLUE, ORANGE = "#257de0", "#f47230"/' $TMPDIR/w/cells.py
cat > $TMPDIR/w/text.py <<'E'
import yaml
claims={c["id"]:c for c in yaml.safe_load(open("claims/riefolo-2019.yaml"))["claims"]}
def q(i,extra=""):
    c=claims[i]; return f"## {i}\n\n> {c['statement']}\n\nSource: {c['source']}.\n\n{extra}".rstrip()
TESTED={"fig3a-ipx-response":"tested","fig3a-ipx-light-no-effect":"blocked, no light times (analysis shown)","fig3bc-trans-pai-activates":"tested","fig3bcd-uv-reduces":"tested","fig3bc-blue-restores":"tested","fig3c-diverse-time-courses":"tested","picomolar-potency":"tested",
"figs5-1-docking-pose":"see docking_riefolo_2019.ipynb","tables1-docking-affinity":"see docking_riefolo_2019.ipynb"}
T={}
T["head"]="""# Reproducing Riefolo et al. (2019) from EBRAINS 9V51-TJT

**Paper.** Riefolo F, Matera C, Garrido-Charles A, et al. (2019). Optical Control of Cardiac Function with a
Photoswitchable Muscarinic Agonist. *J. Am. Chem. Soc.*
[doi:10.1021/jacs.9b03505](https://doi.org/10.1021/jacs.9b03505). The claims file was written from the version of
record with its Supporting Information (SI).

**Dataset.** [EBRAINS 9V51-TJT](https://doi.org/10.25493/9V51-TJT), "Characterization of a light-sensitive muscarinic
agonist", released 2020-03-06. The paper cites no dataset. This is the only published version, so it is the one pinned.
EBRAINS gives it no version name; it is recorded as v1 (`ebrains:9V51-TJT/v1`), and the md5 of the workbook is
printed below.

**What the dataset holds.** One Excel workbook with the source data of Fig. 3a to 3d, one-photon calcium imaging of HEK
cells expressing the M2 receptor. The workbook has no data for Fig. 2, 4, 5 and 6 or for the figures of the SI.

No random numbers are drawn in this notebook. The two docking claims, which use a public crystal structure, are in
`docking_riefolo_2019.ipynb`.

| Claim | Data | Status |
|---|---|---|
"""+"\n".join(f"| {i} | {claims[i].get('data','dataset')} | {TESTED.get(i,'blocked, data missing')} |" for i in claims)
T["periods"]="""The paper prints no times for the drug or the light. The claims file reads them from the figures: drug from 3 min,
365 nm from 10 to 15 min, 460 nm from 15 to 20 min. Fig. 3c has a scale bar in place of an axis, and measured on it
its bars fall at the same times.

F0 is not defined in the paper, so each result is given under the claims file's two readings: (a) the mean of the 3 min
before the drug, (b) F/F0 as supplied. A response on an average trace is judged by the claims file's rule: the peak
minus its SEM is above the highest value of average plus SEM in the first 3 min. The rule is the registry's and not the
paper's, so outcomes that use it rest on an assumption."""
T["check"]="## Data check\n\nEach check of the metadata against the values is stated under its output."
T["checked"]="""- The frame interval in the sheets is 4 s, as in SI 4.1.
- The supplied F/F0 equals raw fluorescence over the mean of its first 31 frames, 0 to 120 s. The Fig. 3A sheet labels
  this baseline "FIRST TIME POINTS/SEC= 60 SEC".
- The cell counts are those of the paper for IPX (70 and 60, together 130) and for 30 pM PAI (8). For 10 pM PAI there
  are 7 single cells.
- The average rises 3.2 to 4.4 min into each recording, which is consistent with a drug given at 3 min.
- No cell is deposited twice within a recording or across the two IPX recordings. The Fig. 3C sheet does share data with
  the Fig. 3A sheet (next section)."""
T["find"]="## Problems found in the dataset\n\nEach cell below shows one problem and can be run on its own."
T["f_ipx"]="### The Fig. 3C sheet ends with the IPX recording of the Fig. 3A sheet\n\nThe last 300 frames of the seven cells in the 10 pM PAI sheet are the same numbers as seven cells of the 30 pM IPX sheet, under the same cell names. Nothing in the Fig. 3C sheet says that the drug changed. The published Fig. 3c stops at 25 min, before this part."
T["f_events"]="### No sheet says when the drug or the light was applied"
T["f_avg"]="### The average and SEM of the Fig. 3A sheet leave out 10 of 70 cells"
T["f_differs"]="### The Fig. 3A sheet does not match the published Fig. 3a\n\nThe published panel is one trace of 25 min. By eye it peaks at about 1.24 with an SEM of about 0.06, stays near 1.05 before the light, and lies at about 1.05 to 1.10 during the light periods."
T["f_missing"]="### Traces are deposited for 15 of the 649 PAI cells"
T["f_scale"]="### Raw fluorescence in the Fig. 3B sheet is on two scales\n\nF/F0 removes the difference, so no result here depends on it."
T["f_3d"]="### Gaps in the Fig. 3D sheet\n\nThe 30 pM bar averages 7 experiments for trans-PAI and 6 under 365 nm, where the legend says 6. Two pairs of columns share a name in each condition. The SEM of the IPX row is taken over 5 of its 7 values."
T["q_ipx"]=q("fig3a-ipx-response","The two recordings are pooled over the 10 min they share, and shown apart.")
T["r_ipx"]="""**Result: reproduced (rests on an assumption, the rule for a response).** Over the 130 cells the average F/F0 peaks at
1.212 at 3.67 min, 40 s after the drug is given at 3 min. Its peak minus SEM (1.201) is above the baseline bound (1.017). The rule holds in each
recording and under both F0 readings, and 128 of 130 cells go above their highest value before the drug."""
T["q_light"]=q("fig3a-ipx-light-no-effect","Only the first recording lasts into the light periods, and no sheet says whether or when light was applied to it. The criterion is computed at the light times of the published figure.")
T["r_light"]="""**Result: blocked (metadata insufficient).** At the light times of the published figure, the criterion would not be
met: the mean under 365 nm is 0.044 to 0.056 below the level before it, with an SEM of 0.008, though there is no rise
under 460 nm. This cannot be put down to light. No sheet marks light, the average was already falling from 5 to 10 min
(0.006 to 0.012 per min, against 0.008 to 0.012 from 10 to 15 min), and the recording is not the published trace,
which is 25 min long and by eye does not fall under light. With no way to tell whether these 70 cells were
illuminated, the numbers say nothing about the claim."""
T["q_trans"]=q("fig3bc-trans-pai-activates","The average of 296 cells at 10 pM (Fig. S4.2B) is not deposited. The 10 pM test uses the seven single cells of Fig. 3c, which the authors chose as examples.")
T["r_trans"]="""**Result: reproduced (rests on an assumption, the rule for a response).** The rule holds at both concentrations and under
both F0 readings. At 30 pM the average peaks at 1.132 (peak minus SEM 1.075, bound 1.051 or 1.049), and at 10 pM at 1.178 or 1.179
(1.116 or 1.119, bound 1.030 or 1.032). At 30 pM the response comes mostly from the 3 cells of exp_2 (peak 1.300). The 5 cells
of exp_5 alone peak at 1.045 and do not pass the rule (1.024 against 1.040). The 7 cells at 10 pM are chosen examples, so they do not show
how common a response is."""
T["q_uv"]=q("fig3bcd-uv-reduces","The Fig. 3D sheet gives one amplitude per experiment and period, with no traces, no cell counts and no statement of the measure. Its title, \"Amplitude quantification of average responses\", suggests an amplitude read on each experiment's average trace (closest to reading T). The readings P, M and T can be run only on the 15 cells with traces.")
T["r_uv"]="""**Result: reproduced (rests on an assumption, that the amplitudes in the Fig. 3D sheet are the paper's response size).** The
mean amplitude falls from 0.0463 to 0.0068 at 10 pM (5 experiments) and from 0.0376 to 0.0127 at 30 pM (7 and 6 experiments, or
0.0319 to 0.0127 over the 6 with both). It is lower under 365 nm in all 5 and all 6 experiments. This repeats only the last
step of the paper's analysis. On the cells with traces the outcome depends on the measure: at 10 pM P, M and T all fall; at 30 pM P and T
fall, but the mean M rises from 0.029 to 0.045. That rise comes from the 3 cells of exp_2, and at 30 pM the mean climbs through the
365 nm period, from 0.017 in its first minute to 0.077 in its last."""
T["q_blue"]=q("fig3bc-blue-restores")
T["r_blue"]="""**Result: reproduced (rests on an assumption, the rule and the light times read from the figure).** At both
concentrations the response size is larger under 460 nm than under 365 nm by P, M and T and under both F0 readings.
By T it goes from 0.100 to 0.167 at 30 pM and from about 0.063 to 0.124 at 10 pM. The peak under 460 nm minus its SEM is above the mean
under 365 nm (1.098 against 1.046, and 1.080 against 1.011). It also holds in each of the two experiments at 30 pM. The
peak is higher under 460 nm in all 15 cells, and the mean in 12 of 15."""
T["q_types"]=q("fig3c-diverse-time-courses","The paper defines no type and no threshold. The definitions are in `riefolo.classify` and are an assumption, tried under 12 pairs of thresholds.")
T["r_types"]="""**Result: reproduced (rests on an assumption, the definitions of the three types).** Among the 7 cells, 3 are
oscillatory, 3 transient and 1 a step before light, and 1, 5 and 1 under 460 nm. All three types are seen under each of the
12 pairs of thresholds. The step rests on one cell, cell18, which gives it in both periods. The
seven cells were chosen by the authors, so the counts are not frequencies."""
T["q_pico"]=q("picomolar-potency")
T["r_pico"]="""**Result: reproduced (rests on an assumption, the rule for a response).** IPX at 30 pM and trans-PAI at 30 and 10 pM each
hold a response. At 30 pM the average peaks at 1.212 with IPX and 1.132 with trans-PAI, so the response to PAI is
smaller. In the seven cells given both, the average peaks at 1.178 with 10 pM PAI and 1.351 with 30 pM IPX. No dose-response curve is in
the paper or the dataset, so this shows activity at picomolar doses and not an equal potency."""
T["summary"]="SUMMARY"
ORDER=[("m","head"),("c","load"),("c","helpers"),("m","periods"),("m","check"),("c","sanity","sanity"),("m","checked"),("m","find")]
for k,tag in (("f_ipx","ipx-in-pai-sheet"),("f_events","no-event-times"),("f_avg","fig3a-average"),("f_differs","fig3a-not-published-trace"),("f_missing","traces-missing"),("f_scale","fig3b-two-scales"),("f_3d","fig3d-gaps")):
    ORDER+=[("m",k),("c",k,"finding-"+tag)]
for k,cid in (("ipx","fig3a-ipx-response"),("light","fig3a-ipx-light-no-effect"),("trans","fig3bc-trans-pai-activates"),("uv","fig3bcd-uv-reduces"),("blue","fig3bc-blue-restores"),("types","fig3c-diverse-time-courses"),("pico","picomolar-potency")):
    ORDER+=[("m","q_"+k),("c","c_"+k,"claim:"+cid)]
    if k=="uv": ORDER+=[("c","c_uvfig","claim:"+cid)]
    ORDER+=[("m","r_"+k)]
ORDER+=[("m","summary")]
E
echo ok
```

```
/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=25) is multi-threaded, use of fork() may lead to deadlocks in the child.
  self.pid = os.fork()
1715 s
                      model isomer        seed  affinity  iperoxo_dist  phthalimide_dist orthosteric
2   crystal/crystal/crystal    cis  1350145594     -9.34         12.49             19.04     neither
3   crystal/crystal/crystal    cis  1350145595     -9.64         13.33             16.00     neither
5   crystal/crystal/crystal    cis  1350145596     -9.24         12.59             19.15     neither
1   crystal/crystal/crystal  trans  1350145594    -10.27         21.97              7.74     neither
0   crystal/crystal/crystal  trans  1350145595    -10.00         15.65             20.00     neither
4   crystal/crystal/crystal  trans  1350145596     -9.66         18.22             13.91     neither
13            m-30/t80/m-85    cis  1350145594     -9.55          2.22             14.67     iperoxo
16            m-30/t80/m-85    cis  1350145595     -9.19         15.22             15.73     neither
17            m-30/t80/m-85    cis  1350145596     -8.58         15.24             18.02     neither
12            m-30/t80/m-85  trans  1350145594     -9.81          1.96             17.16     iperoxo
14            m-30/t80/m-85  trans  1350145595     -9.48          2.18             17.70     iperoxo
15            m-30/t80/m-85  trans  1350145596     -8.89         20.03             15.70     neither
7             m-85/t80/m-85    cis  1350145594     -8.40         15.41             17.92     neither
10            m-85/t80/m-85    cis  1350145595     -8.52         15.13             17.77     neither
11            m-85/t80/m-85    cis  1350145596     -9.30         18.03             20.17     neither
6             m-85/t80/m-85  trans  1350145594     -8.90         19.92             15.74     neither
[... 3 more lines not kept]
```

```
ok
```

**Agent calls Bash**

```bash
cd 
grep -c "jacs.9b03505" targets/*.json | grep -v ":0"
for u in "query=relatedIdentifiers.relatedIdentifier:%2210.1021/jacs.9b03505%22" "query=creators.familyName:Riefolo"; do curl -sS -m 25 "https://api.datacite.org/dois?$u&page[size]=50" -g | python -c "
import json,sys
for d in json.load(sys.stdin)['data']: a=d['attributes']; print(d['id'],a['publicationYear'],a['types'].get('resourceTypeGeneral'),a['titles'][0]['title'][:110])"; echo --; done
cat > $TMPDIR/w/more.py <<'E'
from cells import CODE
import text
T,q=text.T,text.q
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method."
T["f_3d"]=T["f_3d"].replace("Two pairs of columns share a name in each condition.","Three pairs of columns share a name (m2_2804, m2_1805, m2_0806).")
out={"fig3a-ipx-response":"Reproduced, assumed","fig3a-ipx-light-no-effect":"Blocked, metadata insufficient","fig3bc-trans-pai-activates":"Reproduced, assumed","fig3bcd-uv-reduces":"Reproduced, assumed","fig3bc-blue-restores":"Reproduced, assumed","fig3c-diverse-time-courses":"Reproduced, assumed","picomolar-potency":"Reproduced, assumed","figs5-1-docking-pose":"Blocked, methods underspecified","tables1-docking-affinity":"Blocked, methods underspecified"}
T["summary"]="## Summary\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {i} | {out.get(i,'Blocked, data missing')} |" for i in text.claims)+"""

"Assumed" marks an outcome that rests on a choice the paper does not make. """+SENT+"""

**How the analysis differs from the paper's**

- The paper defines neither F0, nor how a trace becomes one dF/F0 value, nor a response. The claims file's readings
  and rule are used, and all of them are shown.
- Light and drug times are read from the paper's figures, as the workbook has none.
- The claims at 10 pM use 7 cells the authors chose as examples, and those at 30 pM use 8 cells. The amplitudes of all
  experiments are taken as the Fig. 3D sheet gives them.

**What was found about the dataset**

- The last 20 min of the Fig. 3C sheet, titled 10 pM PAI, are the 30 pM IPX recording of the Fig. 3A sheet.
- No sheet marks when the drug or the light was applied.
- The Fig. 3A sheet does not match the published trace in length or in shape during the light periods.
- The averages in the Fig. 3A sheet use 60 of 70 cells and give n as 70.
- Traces are deposited for 15 of the 649 cells given PAI in Fig. 3d. The control recordings of Fig. S4.1 and S4.2,
  which the data descriptor cites as its validation, are not deposited.
- Raw fluorescence is on two scales in the Fig. 3B sheet, and the Fig. 3D sheet has gaps and no cell counts."""
CODE["d_load"]='''import multiprocessing
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

import docking as d

pd.set_option("display.width", 200)
pd.set_option("display.max_rows", 200)
text = d.pdb_text()
ipx = d.iperoxo(text)
atoms = d.receptor_atoms(text)
ligands = {isomer: d.ligand(isomer) for isomer in d.SMILES}
seed = zlib.crc32(b"riefolo-2019/figs5-1-docking-pose") % 2**31     # Vina takes a signed 32-bit seed'''
CODE["d_sanity"]='''print([x.strip() for x in text.splitlines() if x.startswith("REVDAT")][0])
print("receptor atoms, chain A, hydrogens included:", len(atoms), "| residues:", len({a[0] for a in atoms}))
print("crystal iperoxo:", len(ipx), "heavy atoms, centre", ipx.mean(0).round(2))
low, high = np.array(d.CENTER) - np.array(d.SIZE) / 2, np.array(d.CENTER) + np.array(d.SIZE) / 2
print("grid box of SI 5.1 from", low.round(2), "to", high.round(2), "| crystal iperoxo inside:", bool(((ipx > low) & (ipx < high)).all()))
for isomer, (mol, pdbqt) in ligands.items():
    print(f"{isomer}-PAI: {mol.GetNumHeavyAtoms()} heavy atoms, azo dihedral {d.azo_dihedral(mol):.0f} degrees, {pdbqt.count('ENDBRANCH')} rotatable bonds")
print("dataset of the entry, not used by these claims: ebrains:9V51-TJT/v1")'''
CODE["d_models"]='''models = d.receptor_models(atoms)
closest = np.array([m["closest"] for m in models])
print("combinations of rotamers:", len(models))
print("without a contact under a cut-off (Angstrom), the crystal included:", {c: int((closest >= c).sum()) for c in (2.0, 2.3, 2.4, 2.6, 3.0)})
allowed = [m for m in models if m["closest"] >= d.CLASH]
print(pd.DataFrame([{"Tyr-104": m["rotamers"][0], "Tyr-403": m["rotamers"][1], "Tyr-426": m["rotamers"][2], "closest contact": round(m["closest"], 2)} for m in allowed]).to_string(index=False))
chosen = [m for m in allowed if "crystal" not in m["rotamers"]]
print("\\nmodels with all three tyrosines turned:", ["/".join(m["rotamers"]) for m in chosen])'''
CODE["d_run"]='''jobs = [("/".join(m["rotamers"]), d.receptor_pdbqt(atoms, m["xyz"]), isomer, *ligands[isomer], seed + run, ipx, d.EXHAUSTIVENESS)
        for m in chosen for isomer in ligands for run in range(3)]
started = time.time()
with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context("spawn")) as pool:
    runs = pd.DataFrame(list(pool.map(d.dock, jobs)))
print(f"{len(runs)} runs in {(time.time() - started) / 60:.0f} min")'''
CODE["d_pose"]='''print("Best pose of each run. Distances (Angstrom) are from the centre of the crystal's iperoxo to the centre of each moiety.")
print(runs.round(2).to_string(index=False))
print("\\nWhat lies in the orthosteric site, of 3 runs:")
print(runs.groupby(["model", "isomer"]).orthosteric.agg(lambda x: dict(x.value_counts())).to_string())
best = runs.loc[runs.groupby(["model", "isomer"]).affinity.idxmin()]
print("\\nThe best of the three runs:")
print(best[["model", "isomer", "affinity", "orthosteric"]].round(2).to_string(index=False))'''
CODE["d_aff"]='''mean = runs.groupby(["model", "isomer"]).affinity.agg(["mean", "min", "max"]).reset_index()
expected = {"trans": (-11.5, 1.15), "cis": (-11.8, 1.18)}       # the claims file, from SI Table S1
mean["expected"] = [expected[i][0] for i in mean.isomer]
mean["within tolerance"] = [abs(m - expected[i][0]) <= expected[i][1] for m, i in zip(mean["mean"], mean.isomer)]
print("Affinity (kcal/mol) over the 3 runs of each model:")
print(mean.round(2).to_string(index=False))'''
T["d_head"]="""# Docking of PAI to the M2 receptor (Riefolo et al. 2019, SI section 5)

**Paper.** [doi:10.1021/jacs.9b03505](https://doi.org/10.1021/jacs.9b03505), version of record with its SI. The main
notebook of this entry is `reproduce_riefolo_2019.ipynb`.

**Data.** The two docking claims do not use the dataset (`ebrains:9V51-TJT/v1`, the only published version). They use
the crystal structure [PDB 4MQT](https://doi.org/10.2210/pdb4MQT/pdb), named in SI 5.1, streamed from the RCSB. The authors'
receptor model and poses are not deposited.

**Method.** SI 5.1, with the differences listed in `docking.py`. The seeds are the claim's seed and the next two, one for each of
the three runs the paper makes.

| Claim | Data | Status |
|---|---|---|
| figs5-1-docking-pose | with_inputs | blocked, methods underspecified (runs shown) |
| tables1-docking-affinity | with_inputs | blocked, methods underspecified (runs shown) |"""
T["d_check"]="## Data check"
T["d_models"]="""## Receptor models

SI 5.2 says that "different allowed conformers of each side chains" of Tyr-104, Tyr-403 and Tyr-426 were selected and
nothing else moved. It does not say which. Every combination of the four common tyrosine rotamers and the crystal
conformation is built, and the models with all three side chains turned and no contact under 2.3 Angstrom are docked."""
T["d_pose"]=q("figs5-1-docking-pose")
T["d_aff"]=q("tables1-docking-affinity","The runs are those above, as the criterion says.")
import textres
T.update(textres.R)
DORDER=[("m","d_head"),("c","d_load"),("m","d_check"),("c","d_sanity","sanity"),("m","d_models"),("c","d_models"),("c","d_run"),("m","d_pose"),("c","d_pose","claim:figs5-1-docking-pose"),("m","dr_pose"),("m","d_aff"),("c","d_aff","claim:tables1-docking-affinity"),("m","dr_aff"),("m","d_sum")]
E
cat > $TMPDIR/w/textres.py <<'E'
R={}
R["dr_pose"]="""**Result: blocked (methods underspecified).** The rotamers decide the receptor and the paper does not give them. In the
two models tried, the best trans poses have the iperoxo moiety in the orthosteric site in some runs and lie outside the site in others, and no best
cis pose has the phthalimide there. Runs of one model differ by up to about 1 kcal/mol and in where the ligand lies, so three runs at
exhaustiveness 8 do not settle the pose. Nothing in the paper favours one model over the other."""
R["dr_aff"]="""**Result: blocked (methods underspecified).** Neither model gives a mean within tolerance. The means are about 2 to 3
kcal/mol weaker than the paper's. No library rotamer fits the crystal structure without a close contact, so the authors' model must
differ from both of these, and the difference cannot be assigned to the paper's result or to the model built here."""
R["d_sum"]="""## Summary

| Claim | Outcome |
|---|---|
| figs5-1-docking-pose | Blocked, methods underspecified |
| tables1-docking-affinity | Blocked, methods underspecified |

The question for the paper's authors is which rotamers were used for Tyr-104, Tyr-403 and Tyr-426, or whether the
receptor model and the poses can be deposited. The differences from the paper's method are the receptor models, AutoDock Vina 1.2 in
place of the Vina of PyRx 0.8, MMFF94 in place of MM2, and hydrogens from PDBFixer and RDKit."""
E
python - <<'E'
import os
p=os.environ["TMPDIR"]+"/w/build.py"; s=open(p).read()
s=s.replace("import text\n","import text,more\n").replace("nb=nf.v4","def make(order,path):\n  global n\n  nb=nf.v4").split("n=0")[0]
s+='''  for n,(kind,key,*tag) in enumerate(order):
    c=nf.v4.new_markdown_cell(text.T[key]) if kind=="m" else nf.v4.new_code_cell(CODE[key])
    if tag: c.metadata["tags"]=list(tag)
    c["id"]=f"c{n:02d}"; nb.cells.append(c)
  nf.write(nb,path)
make(text.ORDER,"entries/riefolo-2019/reproduce_riefolo_2019.ipynb")
make(more.DORDER,"entries/riefolo-2019/docking_riefolo_2019.ipynb")
'''
open(p,"w").write(s.replace("  global n\n",""))
E
python $TMPDIR/w/build.py && cat > entries/riefolo-2019/entry.yaml <<'E'
schema_version: 1
name: riefolo-2019
type: reproduction
title: Light control of M2 receptors in calcium imaging (Riefolo et al. 2019)
description: Tests the one-photon calcium imaging findings of Riefolo et al. (2019) on EBRAINS dataset
  9V51-TJT, a workbook with the source data of Figure 3. It compares the responses of HEK cells
  expressing M2 receptors to iperoxo and to the photoswitchable agonist PAI before light, under 365 nm
  and under 460 nm. A second notebook docks PAI to the crystal structure of the receptor. The
  two-photon, rat, tadpole and photochemical data of the paper are not in the dataset.
license: Apache-2.0
python: "3.12"
notebooks:
- path: reproduce_riefolo_2019.ipynb
  title: Reproducing Riefolo et al. (2019) from EBRAINS 9V51-TJT
  runtime_minutes: 1
- path: docking_riefolo_2019.ipynb
  title: Docking of PAI to the M2 receptor
  runtime_minutes: 20
helpers:
- riefolo.py
- docking.py
related:
- id: ebrains:9V51-TJT/v1
  relation: uses_data
- id: doi:10.1021/jacs.9b03505
  relation: reproduces
E
timeout 300 python tools/entry.py lock --python 3.12 entries/riefolo-2019 2>&1 | tail -5; grep -n "^vina\|^openmm\|^pdbfixer\|python-version" entries/riefolo-2019/requirements.lock.txt
```

Result: the fetched text is not kept.

**Agent**

Only this one dataset names the paper. The entry is locked, so I'm running the full check and execution (about 20 minutes, nearly all of it docking) while writing the attempt record and README.

**Agent calls Bash**

```bash
cd  timeout 5000 python tools/entry.py run entries/riefolo-2019 2>&1 | tail -25; date -u
```

**Agent calls Bash**

```bash
cd  grep -n "fouke" README.md | head -3
cat > $TMPDIR/w/att.py <<'E'
import yaml
C=yaml.safe_load(open("claims/riefolo-2019.yaml"))["claims"]
NB,DN="reproduce_riefolo_2019.ipynb","docking_riefolo_2019.ipynb"
RULE="Assumption. The paper gives no test and no definition of a response on an average trace. The claims file's rule is used (peak minus SEM above the highest average plus SEM of the first 3 min), built on how the paper displays its traces."
TIMES="The workbook has no drug or light times. They are the claims file's, read from the axes and bars of Fig. 3a and 3b. Fig. 3c has a 2 min scale bar in place of an axis; measured on it, its bars start at the same times."
F0="The paper does not define F0. Both readings of the claims file are run (mean of the 3 min before the drug; F/F0 as supplied, over the first 31 frames), and they give the same outcome."
SEL="The 10 pM test uses the 7 single cells of Fig. 3c, chosen by the authors as examples; the average of 296 cells (Fig. S4.2B) is not deposited."
O={}
def rep(i,notes,dev): O[i]=dict(claim=i,outcome="reproduced",assumed=True,notebook=NB,output="claim:"+i,notes=notes,deviations=dev)
rep("fig3a-ipx-response","Over the 130 cells the average F/F0 peaks at 1.212 at 3.67 min (peak minus SEM 1.201, baseline bound 1.017). It holds in each recording alone (70 cells, peak 1.268; 60 cells, peak 1.169) and under both F0 readings. 128 of 130 cells go above their highest value before the drug. At least 7 of the 70 cells of the first recording had been given 10 pM PAI and light before IPX (they are the cells of Fig. 3c).",[RULE,TIMES,F0,"The two recordings are pooled over the 10 min they share."])
rep("fig3bc-trans-pai-activates","At 30 pM the average of 8 cells peaks at 1.132 (peak minus SEM 1.075, bound 1.051), and at 10 pM the average of 7 cells peaks at 1.178 (1.116, bound 1.030). Both hold under both F0 readings. At 30 pM the response comes mostly from the 3 cells of exp_2 (peak 1.300); the 5 cells of exp_5 alone peak at 1.045 and do not pass the rule (1.024 against 1.040).",[RULE,TIMES,F0,SEL])
rep("fig3bcd-uv-reduces","The mean amplitude in the Fig. 3D sheet falls from 0.0463 to 0.0068 at 10 pM (5 experiments) and from 0.0376 to 0.0127 at 30 pM (7 and 6 experiments; 0.0319 to 0.0127 over the 6 with both). It is lower under 365 nm in all 5 and all 6 experiments. This repeats the last step of the paper's analysis only, as the traces behind the amplitudes are not deposited. On the 15 cells with traces the measure matters. At 10 pM the readings P, M and T all fall. At 30 pM P (0.197 to 0.140) and T (0.132 to 0.100) fall and M rises (0.029 to 0.045), from the 3 cells of exp_2. Question for the authors. How is the dF/F0 of Fig. 3d computed from the traces, and what is F0? The legend and SI 4.1 do not say.",["Assumption. The amplitudes in the Fig. 3D sheet are taken as the paper's response size. The sheet does not say how they were measured; its title, Amplitude quantification of average responses, suggests a value read on each experiment's average trace. The readings P, M and T and the two F0 readings can be run only on 15 of the 649 cells.","The unit is the experiment, as the sheet gives one value per experiment. The reading over cells cannot be run.",TIMES])
rep("fig3bc-blue-restores","The response size is larger under 460 nm than under 365 nm at both concentrations by P, M and T. By T it goes from 0.100 to 0.167 at 30 pM and from 0.062 to 0.123 at 10 pM. The peak under 460 nm minus its SEM is above the mean under 365 nm (1.098 against 1.046 at 30 pM, 1.080 against 1.011 at 10 pM), and also in each of the two 30 pM experiments. The peak is higher under 460 nm in all 15 cells and the mean in 12 of 15.",["Assumption. The paper gives no test. The comparison of the peak minus SEM with the mean under 365 nm is the claims file's rule, and the light times are read from the figure.","The response size is not defined in the paper; the readings P, M and T give the same outcome.",F0,SEL])
rep("fig3c-diverse-time-courses","Of the 7 cells, 3 are oscillatory, 3 transient and 1 a step before light, and 1, 5 and 1 under 460 nm. All three types are seen under each of 12 pairs of thresholds. With the main thresholds the step is seen in one cell (cell18), in both periods.",["Assumption. The paper defines none of the types. The claims file's readings are made countable with choices of this attempt (3-frame smoothing, a level of the reference mean plus 3 SD, peaks of prominence 0.08 in F/F0, a step above the level for 90% of the frames to the end of the period); 11 other pairs of thresholds are shown.",TIMES,"The 7 cells were chosen by the authors, so the counts are not frequencies."])
rep("picomolar-potency","IPX at 30 pM (130 cells) and trans-PAI at 30 pM (8) and 10 pM (7) each hold a response. At 30 pM the average peaks at 1.212 with IPX and 1.132 with trans-PAI. In the 7 cells given both, the average peaks at 1.178 with 10 pM PAI and 1.351 with 30 pM IPX. No dose-response curve is available, so potency itself is not measured.",[RULE,TIMES,F0,SEL])
def blk(i,by,notes,nb=None,dev=None):
    O[i]=dict(claim=i,outcome="blocked",blocked_by=by)
    if nb: O[i].update(notebook=nb,output="claim:"+i)
    O[i]["notes"]=notes
    if dev: O[i]["deviations"]=dev
blk("fig3a-ipx-light-no-effect","metadata_insufficient","No sheet says when, or whether, light was applied to the IPX recordings, and the deposited trace is not the published one (20 min against 25 min, and by eye a different course during the light). Only the 70 cells of the first recording last beyond 10 min. Computed at the light times of Fig. 3a, the criterion would not be met. The mean under 365 nm is 0.044 to 0.056 below the level before it (SEM 0.008), with no rise under 460 nm. The average was already falling before the light time (0.006 to 0.012 per min from 5 to 10 min, 0.008 to 0.012 from 10 to 15 min), so the fall cannot be put down to light. Question for the authors. Was light applied to these recordings, and when, and where is the recording of the published Fig. 3a?",NB,[TIMES])
DOCK=["SI 5.1 and 5.2 name the three tyrosines but not the rotamers chosen. All combinations of the library rotamers p90, t80, m-85 and m-30 were built, and the two with all three side chains turned and no contact under 2.3 Angstrom were docked.","AutoDock Vina 1.2.7 in place of the Vina of PyRx 0.8; MMFF94 with the azo dihedral held in place of MM2; hydrogens from PDBFixer and RDKit in place of UCSF Chimera."]
blk("figs5-1-docking-pose","methods_underspecified","The tyrosine rotamers that define the receptor model are not given, and the authors' model is not deposited (not in the SI or the dataset). In the two models tried, some of the best trans poses have the iperoxo moiety in the orthosteric site and others lie outside it, and no best cis pose has the phthalimide there. Runs of one model do not agree. Nothing in the paper favours one model. Question for the authors. Which rotamers of Tyr-104, Tyr-403 and Tyr-426 were used, or can the model be deposited?",DN,DOCK)
blk("tables1-docking-affinity","methods_underspecified","Same open receptor model as figs5-1-docking-pose. The mean affinities are AFF. None is within the tolerance (-11.5 with 1.15 and -11.8 with 1.18), which cannot be told apart from a wrong receptor model.",DN,DOCK)
G={"chem":"The workbook holds calcium imaging only. No spectra, NMR, HPLC or synthesis records are in it, and no other public deposit is named in the paper.",
"si4":"The control recordings of SI section 4 are not in the workbook, which holds Fig. 3a to 3d only. The data descriptor cites this result without its data.",
"rat":"No ECG or other rat data are in the workbook, and the paper names no other deposit.",
"tad":"No tadpole video or heart rate is in the workbook, and the paper names no other deposit.",
"2p":"No two-photon recording is in the workbook. The dataset's description limits it to one-photon illumination."}
def grp(i):
    if i.startswith(("scheme1","figs2","fig2c","figs7-1")): return "chem"
    if i.startswith(("figs4","si43")): return "si4"
    if i.startswith(("fig4","rat","figs6")): return "rat"
    if i.startswith(("fig5","figs7")): return "tad"
    if i.startswith("fig6"): return "2p"
    raise KeyError(i)
for c in C:
    if c["id"] not in O: blk(c["id"],"data_missing",G[grp(c["id"])])
def f(kind,sev,st,tag=None,**k):
    d=dict(kind=kind,**k)
    if sev: d["severity"]=sev
    d["statement"]=st
    if tag: d.update(notebook=NB,output="finding-"+tag)
    return d
F=[f("metadata_error","critical","The last 300 frames (20 min, from 26.4 min) of the seven cells in the Fig. 3C sheet, titled 28042017_10pM PAI TRANS, are identical to the first IPX recording of the Fig. 3A sheet for the same cell names. The same traces are filed under 10 pM PAI in one sheet and under 30 pM IPX in the other, and the Fig. 3C sheet does not mention IPX. Read as titled, the sheet shows a large late response to PAI that is a response to IPX. It also means that these cells had been given PAI and light before IPX.","ipx-in-pai-sheet"),
f("metadata_insufficient","major","No sheet says when the drug was given or when the 365 nm and 460 nm light was on. The times have to be read from the paper's figures, and for the IPX recordings nothing shows whether light was applied.","no-event-times"),
f("data_missing","major","The Fig. 3A sheet is not the published Fig. 3a. It holds recordings of 20 min (70 cells) and 10 min (60 cells), where the figure shows one trace of 25 min. During the light periods the deposited average falls to 1.017 and 0.990, where the published one lies by eye at 1.05 to 1.10. The pooled SEM at the peak is 0.010, against about 0.06 by eye. The recording behind the light periods of the figure is not identified.","fig3a-not-published-trace"),
f("data_missing","major","Traces are deposited for 7 of the 356 cells given 10 pM PAI and 8 of the 293 given 30 pM. The other experiments of Fig. 3d are present only as one amplitude each, with no definition of the measure. The control recordings of Fig. S4.1 and S4.2 and the M1 comparison, which the data descriptor cites as its technical validation, are not deposited.","traces-missing"),
f("metadata_error","minor","In the Fig. 3A sheet the average and SEM of the first recording use columns BT to EA, 60 of the 70 cells, while n is given as 70. The pooled average (column JL) is of 120 cells, and after 10 min of 60. The peak is 1.287 in the sheet and 1.269 over all 70 cells. The formulas and the raw values are in the sheet, so it can be computed again.","fig3a-average"),
f("metadata_insufficient","minor","Raw fluorescence in the Fig. 3B sheet is in the hundreds for the exp_2 cells and in the millions for the exp_5 cells, with no unit or explanation. F/F0 removes the difference.","fig3b-two-scales"),
f("metadata_insufficient","minor","The Fig. 3D sheet has 7 experiments for 30 pM trans-PAI and 6 under 365 nm (m2-0705 is missing), where the legend says 6. Three pairs of columns share a name, no cell counts are given, and the SEM of the IPX row is taken over 5 of its 7 values.","fig3d-gaps"),
f("methods_unavailable",None,"The paper does not define F0, how a calcium trace becomes the dF/F0 of Fig. 3d, or what counts as a response. Question for the authors. Which baseline and which measure (peak or mean, per cell or on the average trace) give the amplitudes of Fig. 3d? On the 8 deposited cells at 30 pM the mean rises under 365 nm while the peak falls."),
f("methods_unavailable",None,"The paper gives no light times for the IPX recordings in words. Question for the authors. Which recording is shown in Fig. 3a, and was light applied to the two recordings deposited for it?"),
f("methods_unavailable",None,"SI 5.1 and 5.2 do not give the rotamers chosen for Tyr-104, Tyr-403 and Tyr-426, and the receptor model is not deposited. Question for the authors. Which rotamers were used? In chain A of 4MQT no combination of common library rotamers at all three avoids contacts under 2.4 Angstrom.")]
import pandas as pd,sys,re,json
aff=sys.argv[1] if len(sys.argv)>1 else "AFF"
for o in O.values(): o["notes"]=o["notes"].replace("AFF",aff)
rec=dict(schema_version=3,id="riefolo-2019-01",datasets=[dict(archive="ebrains",id="9V51-TJT",version="v1",doi="10.25493/9V51-TJT",relation="primary")],paper="doi:10.1021/jacs.9b03505",date="2026-12-22",entry="riefolo-2019",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51011743008")),
inputs=[dict(what="Crystal structure of the active human M2 receptor with iperoxo, chain A, used by the two docking claims (SI 5.1).",source="PDB 4MQT, doi:10.2210/pdb4MQT/pdb, revision 7 of 2024-11-06, from https://files.rcsb.org/download/4MQT.pdb")],
outcomes=[O[c["id"]] for c in C],findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda s,x: True
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-22'","date: 2026-12-22")
open("attempts/riefolo-2019-01.yaml","w").write(s)
N={"reproduced":"Reproduced","blocked":"Blocked"}
print({k:sum(o["outcome"]==k for o in O.values()) for k in N}, len(O))
E
python $TMPDIR/w/att.py
cat > $TMPDIR/w/readme.md <<'E'
# Riefolo et al. (2019) from EBRAINS 9V51-TJT

Tests the findings of [Riefolo et al. (2019)](https://doi.org/10.1021/jacs.9b03505) that can be
tested on [EBRAINS 9V51-TJT](https://doi.org/10.25493/9V51-TJT), a workbook with the source data of
Fig. 3, one-photon calcium imaging of HEK cells expressing the M2 receptor. The two-photon, rat,
tadpole and photochemical data of the paper are not in it.

| Claim | Outcome |
|---|---|
| Sharp response to 30 pM iperoxo (IPX) | Reproduced (assumed) |
| Light does not alter the response to IPX | Blocked: metadata insufficient |
| Trans-PAI induces responses at 10 and 30 pM | Reproduced (assumed) |
| 365 nm light reduces the responses | Reproduced (assumed) |
| 460 nm light restores them | Reproduced (assumed) |
| Diverse time courses in single cells | Reproduced (assumed) |
| PAI is active at picomolar doses, like IPX | Reproduced (assumed) |
| Docking pose and affinity (two claims) | Blocked: methods underspecified |
| Chemistry, SI controls, rats, tadpoles, two-photon (28 claims) | Blocked: data missing |

"Assumed" marks an outcome that rests on a choice the paper does not make. The paper gives no test
or threshold for a response in Fig. 3, so the claims file's rule is used. A failure to reproduce
here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

Before using the dataset, note that the last 20 minutes of the Fig. 3C sheet, titled 10 pM PAI, are
the IPX recording of the Fig. 3A sheet, and that no sheet gives the drug or light times. The attempt
record is [`attempts/riefolo-2019-01.yaml`](../../attempts/riefolo-2019-01.yaml).

- `reproduce_riefolo_2019.ipynb`: the calcium imaging claims and the data checks. It takes under a minute.
- `docking_riefolo_2019.ipynb`: the docking runs, about 20 minutes on 4 CPUs.
- `riefolo.py`: loading the workbook, F/F0, response sizes and the response rule.
- `docking.py`: the receptor models, the ligands and the docking runs.
E
echo done
```

```
Installed kernelspec registry-riefolo-2019 in executed/riefolo-2019/.venv/share/jupyter/kernels/registry-riefolo-2019
pass  reproduce_riefolo_2019.ipynb  (13 s)
pass  docking_riefolo_2019.ipynb  (1133 s)
Tue Dec 22 09:58:58 UTC 2026
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/att.py", line 55, in <module>
    import pandas as pd,sys,re,json
ModuleNotFoundError: No module named 'pandas'
done
```

**Agent**

Both notebooks pass. Now I'll compare the executed outputs with my written conclusions, and check whether adding the README would force a re-run.

**Agent calls Bash**

```bash
cd 
python - <<'E'
import json
for n,k in (("docking",range(20)),("reproduce",range(60))):
    nb=json.load(open(f"executed/riefolo-2019/{n}_riefolo_2019.ipynb"))
    for i,c in enumerate(nb["cells"]):
        if c["cell_type"]!="code": continue
        t="".join("".join(o.get("text","")) for o in c["outputs"]); png=sum("image/png" in o.get("data",{}) for o in c["outputs"])
        if n=="docking" or any(x in str(c["metadata"]) for x in ("claim:fig3a-ipx-resp","uv-red")): print("##",n,i,c["metadata"].get("tags"),png); print(t[:3500])
        for j,o in enumerate(c["outputs"]):
            if "image/png" in o.get("data",{}):
                import base64,os; open(os.environ["TMPDIR"]+f"/w/fig_{n}_{i}_{j}.png","wb").write(base64.b64decode(o["data"]["image/png"]))
E
ls $TMPDIR/w/fig*; grep -n "def entry_hash\|def .*hash\|README" tools/entry.py; sed -n "$(grep -n 'def .*hash' tools/entry.py | head -1 | cut -d: -f1),+30p" tools/entry.py
```

```
## docking 1 None 0

## docking 3 ['sanity'] 0
REVDAT   7   06-NOV-24 4MQT    1       REMARK
receptor atoms, chain A, hydrogens included: 4452 | residues: 275
crystal iperoxo: 14 heavy atoms, centre [-4.15 -9.43 -2.69]
grid box of SI 5.1 from [ -8.02 -25.64 -26.48] to [2.06 1.8  2.48] | crystal iperoxo inside: True
trans-PAI: 46 heavy atoms, azo dihedral 180 degrees, 14 rotatable bonds
cis-PAI: 46 heavy atoms, azo dihedral 10 degrees, 14 rotatable bonds
dataset of the entry, not used by these claims: ebrains:9V51-TJT/v1

## docking 5 None 0
combinations of rotamers: 125
without a contact under a cut-off (Angstrom), the crystal included: {2.0: 15, 2.3: 12, 2.4: 2, 2.6: 1, 3.0: 1}
Tyr-104 Tyr-403 Tyr-426  closest contact
crystal crystal crystal              inf
crystal crystal    m-85             2.34
crystal     t80 crystal             2.37
crystal     t80    m-85             2.34
   m-85 crystal crystal             2.38
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
sed -i 's/^import pandas as pd,sys,re,json/import sys/' $TMPDIR/w/att.py
sed -i "s/The means are about 2 to 3$/The means are 2.1 to 3.1/" $TMPDIR/w/textres.py; grep -n "2.1 to 3.1" $TMPDIR/w/textres.py
python $TMPDIR/w/att.py "-9.39 and -9.12 kcal/mol for trans-PAI and -9.11 and -8.74 for cis-PAI in the two models (three runs each)"
grep -c "data_missing" attempts/riefolo-2019-01.yaml; python -c "
import yaml;print(sum(o.get('blocked_by')=='data_missing' for o in yaml.safe_load(open('attempts/riefolo-2019-01.yaml'))['outcomes']))"
uv run -q --no-project --with pillow python - <<'E'
import os,glob
from PIL import Image
W=os.environ["TMPDIR"]+"/w/"; I=[Image.open(f).convert("RGB") for f in sorted(glob.glob(W+"fig_*.png"))]
o=Image.new("RGB",(max(i.width for i in I),sum(i.height for i in I)),"white"); y=0
for i in I: o.paste(i,(0,y)); y+=i.height
o.save(W+"all.png")
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
6:R["dr_aff"]="""**Result: blocked (methods underspecified).** Neither model gives a mean within tolerance. The means are 2.1 to 3.1
{'reproduced': 6, 'blocked': 34} 40
33
31
```

Result: no output.

**Message**

[Image: original 1033x2065, displayed at 1000x2000. Multiply coordinates by 1.03 to map to original image.]

**Agent calls Bash**

```bash
cd 
sed 's/(28 claims)/(31 claims)/' $TMPDIR/w/readme.md > entries/riefolo-2019/README.md
python $TMPDIR/w/build.py && rm -rf entries/riefolo-2019/__pycache__
python tools/entry.py check entries/riefolo-2019; C=$?
grep -nP "—|\brather\b" -r entries/riefolo-2019/*.{py,md,ipynb,yaml} attempts/riefolo-2019-01.yaml
[ $C = 0 ] && timeout 3000 python tools/entry.py all entries/riefolo-2019 2>&1 | tail -5 && python tools/entry.py handover entries/riefolo-2019
date -u; ls -R executed/riefolo-2019/handover | head -20; git status --short
```

```
0 error(s)
Installed kernelspec registry-riefolo-2019 in executed/riefolo-2019/.venv/share/jupyter/kernels/registry-riefolo-2019
0 error(s)
pass  reproduce_riefolo_2019.ipynb  (12 s)
pass  docking_riefolo_2019.ipynb  (1169 s)
wrote executed/riefolo-2019/handover
Tue Dec 22 10:19:36 UTC 2026
executed/riefolo-2019/handover:
docking.py
docking_riefolo_2019.ipynb
reproduce_riefolo_2019.ipynb
riefolo-2019.yaml
riefolo.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open("executed/riefolo-2019/docking_riefolo_2019.ipynb"))
print("".join("".join(o.get("text","")) for o in nb["cells"][11]["outputs"]))
for n in("docking","reproduce"):
    h=json.load(open(f"executed/riefolo-2019/handover/{n}_riefolo_2019.ipynb")); print(n,"results left in handover:",sum("**Result:" in "".join(c["source"]) for c in h["cells"]))
E
ls -la scripts .idea .bashrc; find entries/riefolo-2019 attempts/riefolo-2019-01.yaml -type f; date -u
```

```
Affinity (kcal/mol) over the 3 runs of each model:
        model isomer  mean   min   max  expected  within tolerance
m-30/t80/m-85    cis -9.11 -9.55 -8.58     -11.8             False
m-30/t80/m-85  trans -9.39 -9.81 -8.89     -11.5             False
m-85/t80/m-85    cis -8.74 -9.30 -8.40     -11.8             False
m-85/t80/m-85  trans -9.12 -9.48 -8.90     -11.5             False

docking results left in handover: 0
reproduce results left in handover: 0
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 08:26 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 08:26 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 08:26 scripts
entries/riefolo-2019/README.md
entries/riefolo-2019/__pycache__/riefolo.cpython-312.pyc
entries/riefolo-2019/__pycache__/docking.cpython-312.pyc
entries/riefolo-2019/requirements.in
entries/riefolo-2019/riefolo.py
entries/riefolo-2019/requirements.lock.txt
entries/riefolo-2019/docking.py
entries/riefolo-2019/docking_riefolo_2019.ipynb
[... 4 more lines not kept]
```

**Agent**

# Reproduction attempt riefolo-2019-01: report

The attempt is recorded and handed over: of 40 claims, 6 are reproduced and 34 blocked. The dataset holds only the source data of Fig. 3, so 31 of the blocked claims have no data to test. The entry passes its checks with 0 errors, and both notebooks ran from a clean environment. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig3a-ipx-response | Reproduced (assumed) | 130 cells, average F/F0 peaks at 1.212 |
| fig3bc-trans-pai-activates | Reproduced (assumed) | peaks of 1.132 at 30 pM (8 cells) and 1.178 at 10 pM (7 cells) |
| fig3bcd-uv-reduces | Reproduced (assumed) | 0.0463 to 0.0068 at 10 pM; 0.0376 to 0.0127 at 30 pM |
| fig3bc-blue-restores | Reproduced (assumed) | larger under 460 nm than 365 nm by every measure |
| fig3c-diverse-time-courses | Reproduced (assumed) | all three types seen in 7 cells, under 12 threshold pairs |
| picomolar-potency | Reproduced (assumed) | iperoxo (IPX) and both PAI doses give a response |
| fig3a-ipx-light-no-effect | Blocked, `metadata_insufficient` | nothing shows whether light was applied |
| figs5-1-docking-pose, tables1-docking-affinity | Blocked, `methods_underspecified` | mean affinities -8.7 to -9.4 kcal/mol, against -11.5 and -11.8 |
| The other 31 (chemistry, SI controls, rats, tadpoles, two-photon) | Blocked, `data_missing` | not in the workbook |

- **Weakest result, trans-PAI at 30 pM:** the response comes mostly from 3 cells of one experiment. The other 5 cells alone do not pass the rule.
- **UV reduction:** this repeats only the paper's last averaging step. On the 8 deposited cells at 30 pM, the peak falls under UV but the mean rises.

## 2. The dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** the last 20 minutes of the Fig. 3C sheet, titled 10 pM PAI, are the IPX recording from the Fig. 3A sheet (identical values, same cell names).
- **Major:** no sheet gives drug or light times.
- **Major:** the Fig. 3A sheet does not match the published trace. It has 20 and 10 min recordings where the figure shows 25 min, and it falls during the light periods.
- **Major:** traces exist for only 15 of the 649 PAI cells in Fig. 3d.
- **Minor:** the Fig. 3A averages use 60 of 70 cells but state n = 70. The Fig. 3B raw values are on two scales. The Fig. 3D sheet has gaps and no cell counts.

**Assumptions**
- A response is judged by the claims file's rule, because the paper gives none.
- Light and drug times are read from the figures.
- The Fig. 3D amplitudes are taken as the paper's response size.
- The definitions of the three time-course types are mine.

**Questions for the paper's authors**
- How are F0 and the dF/F0 of Fig. 3d computed?
- Which recording is shown in Fig. 3a, and was light applied to the two deposited ones?
- Which rotamers were used for Tyr-104, Tyr-403 and Tyr-426?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **No version name:** EBRAINS gives this dataset none, but the entry needs one. I recorded `v1` with the DOI, and the notebook prints the file's md5.
2. **Claim computable, but its condition not shown to exist:** the protocol does not say whether the IPX light claim is then "not reproduced" or "blocked". I blocked it and showed the numbers, which would not meet the criterion.
3. **Only derived values deposited (Fig. 3D):** the protocol does not say whether averaging them counts as a test. I counted it, marked it as assumed and stated the limit.
4. **Same data under two labels:** the severity table has no exact case for this. I rated it critical, for the verifier to review.
5. **Fig. 3c times:** the claims file gives none for this panel. I measured them from its scale bar.
6. **`assumed` on a blocked outcome:** the schema does not allow it, so those choices are listed as deviations.
7. **Seeds when a claim is blocked:** the five-seed rule does not cover this. I ran only the paper's three docking runs per isomer and model.
8. **README and the run stamp:** editing the README forces a full re-run. I finished it before the last run; the protocol could say so.

## 4. Runtime and failures

- **Runtime:** the main notebook takes 12 s and the docking notebook about 19.5 min. The work finished at 10:19 UTC.
- **Python version:** the entry is locked to 3.12, because AutoDock Vina would not install on 3.13.
- **EBRAINS metadata:** the Knowledge Graph record timed out on all three tries. I used the file listing, the data descriptor, DataCite and the registry's own list instead.
- **Search for sibling datasets:** a DataCite search by paper DOI found only this dataset. The search by author name timed out.
- **Docking bug, fixed before the final runs:** energy minimisation had turned the cis ligand into trans.

## End of run

49 turns, 90 minutes, $4.17 at API prices, result: success.
