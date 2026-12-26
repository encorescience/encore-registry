# fontenele-2024 · claims · run 51911050117

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1} /^## /&&!/[Rr]eader/{p=0} p' docs/protocol.md | head -c 28000; ls -la paper claims tools schemas; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -c 30000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

**Agent calls Bash**

```bash
sed -n 75,400p schemas/claims.schema.json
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
[... 180 more lines not kept]
```

```
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
          },
          "statement": {
            "description": "The finding in one or two sentences, in words. Not a copy of the figure.",
            "type": "string",
            "minLength": 1
          },
          "source": {
            "description": "Where the paper shows it, precise enough to find without searching: a figure panel, e.g. 'Figure 2B', or a section and paragraph, e.g. 'Results, Place fields, paragraph 3'.",
            "type": "string"
          },
          "kind": {
            "description": "A finding the paper reports (`finding`, the default), or a check the registry adds that the dataset is the data the paper's outside material describes (`link`: the paper's tables, source data, code or deposits). Links are not findings of the paper and are counted apart from them.",
            "enum": [
              "finding",
              "link"
            ]
          },
          "quote": {
            "description": "The sentence of the paper that states the finding, word for word, from the place `source` names, so a reader can check the statement against the paper. Cut with '...' where it runs long. From the full text.",
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*; head -c 1500 paper/*.txt; grep -rn "25451788" --include=* . -l | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers | head -30; wc paper/*.txt; head -c 1500 paper/*.txt; cat papers/datasets/fontenele-2024.yaml; grep -rln "25451788" . --exclude-dir=.git | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 22000
```

**Agent calls Bash**

```bash
tail -c +46001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -B5 -A25 "25451788" targets/figshare.json | cut -c1-3000; cat papers/match/figshare-25451788.yaml
```

```
1007-    }
1008-   ],
1009-   "catalystneuro": []
1010-  },
1011-  {
1012:   "id": "25451788",
1013-   "name": "High-density spike recordings from motor cortex in awake head-fixed mice [Shew Lab]",
1014:   "url": "https://figshare.com/articles/dataset/High-density_spike_recordings_from_motor_cortex_in_awake_head-fixed_mice_Shew_Lab_/25451788",
1015:   "doi": "10.6084/m9.figshare.25451788.v1",
1016-   "published_version": "1",
1017-   "versions": 1,
1018-   "item_type": "dataset",
1019-   "published": "2024-03-21",
1020-   "license": null,
1021-   "asset_count": 23,
1022-   "size_gb": 0.1288,
1023-   "data_standards": [
1024-    "CSV",
1025-    "text"
1026-   ],
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/ -R; grep -n -i -E "supplement" docs/*.md .github/workflows/papers.yml | cut -c1-400 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in claims/*.yaml; do sed '/^schema_version/q' $f | grep -i -H --label=$f -E -A2 "supplement.*(not|missing|absent|unavailable|without)|(not|missing|without).*supplement"; done | cut -c1-220 | head -120
```

```
claims/aimon-2019.yaml:# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/aimon-2019.yaml-# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
claims/aimon-2019.yaml-# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
claims/alonso-2020.yaml:# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
claims/alonso-2020.yaml-# paper/ beyond their titles, so their legends and panels were not read. The claims that rest
claims/alonso-2020.yaml-# on them use the sentences of the main text that describe them. The PDF could not be rendered
claims/anderson-2025.yaml:# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
claims/anderson-2025.yaml-# used. The flattened text drops the equations and the Data Availability statement, so both were read
claims/anderson-2025.yaml-# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
claims/andrews-2024.yaml:# ST6). The version of record was not read. The text cross-references its supplementary tables
claims/andrews-2024.yaml-# inconsistently (Extended Data legends point to ST4, ST5 and ST6 for the firing-rate p-values;
claims/andrews-2024.yaml-# the p-values are in ST2, ST3 and ST4; the Fig. 6 legend cites ST3 for a z-score that is in
claims/arbabi-2023.yaml:# STAR Methods. No PDF was supplied. Missing: the supplement. Document S1 (Figures S1 to S7 and
claims/arbabi-2023.yaml-# Tables S3 and S4) and Tables S1 and S2 appear only as titles. Every claim below rests on numbers
claims/arbabi-2023.yaml-# the main text states; the full tables of mixed-model results (Table S3, Berg and Gouwens; Table S4,
claims/arbabi-2023.yaml:# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
claims/arbabi-2023.yaml-# name have no claim.
claims/
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s $TMPDIR/m; cd $TMPDIR
curl -sS -m 90 -L -o s/supp.zip -w '%{http_code} %{size_download}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11051676/supplementaryFiles
curl -sS -m 60 -L https://api.figshare.com/v2/articles/24530434/versions/1 -w '\n%{http_code}\n' | head -c 4000
file s/*; unzip -l s/supp.zip
```

Result: the fetched text is not kept.

**Agent**

The supplement archive was arriving, just slowly. I'll retry it from Europe PMC with a 55 s cap and fetch the model script at the same time.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 55 -L -o s/supp2.zip -w 'supp %{http_code} %{size_download}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11051676/supplementaryFiles; python3 -I - s/supp2.zip s/supp.zip <<'E'
import sys,struct,zlib
# list the local entries of a possibly truncated zip
for p in sys.argv[1:]:
    b=open(p,'rb').read(); i=0
    print(p,len(b))
    while (i:=b.find(b'PK\x03\x04',i))>=0:
        n,x=struct.unpack('<HH',b[i+26:i+30]); print(i,b[i+30:i+30+n],struct.unpack('<HHH',b[i+4:i+10]),struct.unpack('<II',b[i+18:i+26])); i+=4
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 40 -L -o m/mhpSim.m https://ndownloader.figshare.com/files/43089007; md5sum m/mhpSim.m; cat m/mhpSim.m; which pdftotext; python3 -c "import pypdf" ; python3 -c "import fitz"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - s/supp.zip s <<'E'
import sys,struct,zlib
b=open(sys.argv[1],'rb').read(); i=0
while (i:=b.find(b'PK\x03\x04',i))>=0:
    n,x=struct.unpack('<HH',b[i+26:i+30]); nm=b[i+30:i+30+n].decode().replace('/','_')
    d=zlib.decompressobj(-15).decompress(b[i+30+n+x:]); open(sys.argv[2]+'/'+nm,'wb').write(d); print(nm,len(d)); i+=30+n
E
B=https://pmc.ncbi.nlm.nih.gov/articles/instance/11051676/bin
curl -sS -m 40 -L -o s/sm.pdf -w 'sm %{http_code} %{size_download} %{content_type}\n' $B/sciadv.adj9303_sm.pdf &
curl -sS -m 40 -o s/ls.xml -w 'ls %{http_code} %{size_download}\n' 'https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11051676' &
curl -sS -m 55 -L -o s/supp3.zip -w 'supp3 %{http_code} %{size_download}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11051676/supplementaryFiles &
wait; file s/*; head -c 3000 s/ls.xml; true
```

Result: the fetched text is not kept.

**Agent**

PMC's public open-access bucket has the supplement PDF and all four figures.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1; rm s/sm.pdf
for f in sciadv.adj9303_sm.pdf sciadv.adj9303-f1.jpg sciadv.adj9303-f2.jpg sciadv.adj9303-f3.jpg PMC11051676.1.xml; do curl -sS -m 40 -o s/$f -w "$f %{http_code} %{size_download}\n" $B/$f & done; wait
ls -la s; md5sum s/*_sm.pdf; which pdftoppm mutool gs qpdf; echo $TMPDIR; true
```

```
PMC11051676.1.xml 200 200135
sciadv.adj9303-f3.jpg 200 266669
sciadv.adj9303-f1.jpg 200 301449
sciadv.adj9303-f2.jpg 200 246046
sciadv.adj9303_sm.pdf 200 7113119
total 8696
drwxr-xr-x 2 runner runner    4096 Dec 26 07:04 .
drwx------ 8 runner runner    4096 Dec 26 07:04 ..
-rw-r--r-- 1 runner runner  200135 Dec 26 07:04 PMC11051676.1.xml
-rw-r--r-- 1 runner runner    3094 Dec 26 07:03 ls.xml
-rw-r--r-- 1 runner runner   67033 Dec 26 07:03 sciadv.adj9303-f1.gif
-rw-r--r-- 1 runner runner  301449 Dec 26 07:04 sciadv.adj9303-f1.jpg
-rw-r--r-- 1 runner runner  246046 Dec 26 07:04 sciadv.adj9303-f2.jpg
-rw-r--r-- 1 runner runner  266669 Dec 26 07:04 sciadv.adj9303-f3.jpg
-rw-r--r-- 1 runner runner   60858 Dec 26 07:03 sciadv.adj9303-f4.gif
-rw-r--r-- 1 runner runner  234345 Dec 26 07:03 sciadv.adj9303-f4.jpg
-rw-r--r-- 1 runner runner 7113119 Dec 26 07:04 sciadv.adj9303_sm.pdf
-rw-r--r-- 1 runner runner  343339 Dec 26 07:02 supp.zip
-rw-r--r-- 1 runner runner   19606 Dec 26 07:03 supp2.zip
-rw-r--r-- 1 runner runner   19606 Dec 26 07:04 supp3.zip
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303_sm.pdf",
 "pages": "1-14"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/sciadv.adj9303-f4.jpg"
}
```

Result: no output.

**Agent**

I have all four figures. This runner has no PDF renderer, so I'll extract the supplement's text and embedded images with a Python PDF library, installed in the temp directory only.

**Agent calls Bash**

```bash
cd $TMPDIR; timeout 50 pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -2
mkdir -p img; cat > ext.py <<'E'
import sys; sys.path.insert(0,sys.argv[3])
import fitz
d=fitz.open(sys.argv[1]); print(len(d))
t=''
for i,p in enumerate(d):
    t+=p.get_text(); p.get_pixmap(dpi=110).save(f"{sys.argv[2]}/p{i+1}.png")
open(sys.argv[2]+'/supp.txt','w').write(t); print(t[:24000])
E
python3 -I ext.py s/sciadv.adj9303_sm.pdf img $TMPDIR/py; ls img
```

```
/tmp/claude-1001/py/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
22
Supplementary Materials for
Low-dimensional criticality embedded in high-dimensional awake 
brain dynamics
Antonio J. Fontenele et al.
Corresponding author: Woodrow L. Shew, [removed: an e-mail address]
Sci. Adv. 17, eadj9303 (2024)
DOI: 10.1126/sciadv.adj9303
This PDF file includes:
Supplementary Text
Figs. S1 to S7
Table S1
References
Supplementary Text 
Long term (~30 min) stability of critical subspace 
In the main text, we described a cross-validation analysis to assess whether the critical subspace is 
stable over the duration of our recordings.  The results of this analysis are shown in Fig S1. 
Temporal coarse-graining reveals power-laws 
[... 354 more lines not kept]
```

**Agent**

The supplement is now complete: 22 pages, with every legend and the AIC method. Next I'll look at its figure pages.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in $(seq 1 14); do python3 -I -c "
import sys;sys.path.insert(0,'$TMPDIR/py')
import pymupdf
p=pymupdf.open('s/sciadv.adj9303_sm.pdf')[$i-1];print($i,len(p.get_images()),repr(p.get_text()[:70]))"; done
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p12.png"
}
```

```
1 0 'Supplementary Materials for\nLow-dimensional criticality embedded in hi'
2 0 'Supplementary Text \nLong term (~30 min) stability of critical subspace'
3 0 'The main results in Fig 3 are based on global random connectivity; eac'
4 1 'Fig. S1.  The critical subspace is stable over the duration of our rec'
5 1 'Fig. S2.  The critical subspace avalanche statistics are similar durin'
6 1 'Fig. S3.  The critical subspace is robust to subsampling the neural po'
7 1 'Fig S4. Temporal coarse-graining reveals critical dynamics using full '
8 1 '1175 \nFig. S5.  Without \n1176 \ntemporal coarse \n1177 \ngraining, \n1178 '
9 1 'Fig. S6. Effects of subsampling in the Hawkes process model. \n(A) In F'
10 1 'Fig. S7. Spatial translational invariance and local connectivity resul'
11 1 'Table S1.  Insufficient temporal coarse-graining explains previous dis'
12 0 'REFERENCES AND NOTES  \n1. C. Stringer, M. Pachitariu, N. Steinmetz, C.'
13 0 '8. P. Gao, S. Ganguli, On simplicity and complexity in the brave new w'
14 0 '19. J. Wilting, V. Priesemann, 25 years of criticality in neuroscience'
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import sys;sys.path.insert(0,'/tmp/claude-1001/py')
import pymupdf
p=pymupdf.Pixmap('s/sciadv.adj9303-f1.jpg')
d=pymupdf.open('s/sciadv.adj9303-f1.jpg')[0]
print(p.width,p.height,d.rect)
r=d.rect; c=pymupdf.Rect(r.width*.70,r.height*.72,r.width,r.height)
d.get_pixmap(matrix=pymupdf.Matrix(6,6),clip=c).save('img/f1k.png')
d=pymupdf.open('s/sciadv.adj9303-f4.jpg')[0]; r=d.rect
d.get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(r.width*.43,0,r.width,r.height)).save('img/f4r.png')
E
```

```
MuPDF error: format error: cmsOpenProfileFromMem failed

MuPDF error: format error: cmsOpenProfileFromMem failed

745 797 Rect(0.0, 0.0, 89.4000015258789, 95.63999938964844)
MuPDF error: format error: cmsOpenProfileFromMem failed
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f1k.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f4r.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,60p claims/bressan-2026.yaml; grep -n "supp" .github/workflows/papers.yml | head; python3 -c "
import re
t=open('$TMPDIR/s/PMC11051676.1.xml').read()
i=t.find('Avalanche analysis</title>'); print(re.sub(r'\s+',' ',t[i:i+2500]))"
```

```
# Claims for Bressan, Long, Jiang et al. (2026) on dandiset 001790.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: paper/10.1177-0271678x261492627.txt. It opens with the version of record's abstract
# (J Cereb Blood Flow Metab, doi:10.1177/0271678x261492627), followed by the full text of the
# bioRxiv preprint posted June 3, 2026 (doi:10.64898/2026.05.31.729102), with Introduction,
# Materials and Methods, Results, Discussion and figure legends. All claims are from the
# preprint. The version of record's body was not read. Its abstract differs from the preprint in
# two places (it says the effect spans "superficial" cortical regions and drops the statement
# that the effect lasted beyond 24 hours), and it gives 30% for the GENUS against Control
# difference at 30 min where the preprint's Results give 33%. No claim comes from that abstract.
# No PDF was supplied. Equations in the Methods are garbled in the text (the BFI formula, the
# definitions of the response variables, the model formulas' operators and the confidence
# interval formula); the readings used are stated where they matter.
#
# Missing. The supplement (Supplementary Tables ST1 to ST8, Supplementary Figures S1 to S11) is
# not in the text. The main results and their numbers are in the Results and legends, so claims
# are written; the claims that rest on the supplement (VOP across the stimulation hour, S6;
# whisking, S7; isoflurane, S11) are taken from the sentences of the Results that describe them,
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,glob,re
n=0
for f in sorted(glob.glob('claims/*.yaml')):
    for c in yaml.safe_load(open(f))['claims']:
        s=c['statement']+c.get('criterion','')
        if re.search(r'\b(simulat|network model|model neuron)',s) and re.search('model|simul',c['id']):
            n+=1
            if n<=16: print(f,c['id'],c.get('data'),'|',c.get('where','')[:90],'|',c.get('criterion','')[:260].replace('\n',' '),'\n')
E
```

```
claims/alonso-2020.yaml deposit-models None |  | Each model named in the Methods' list (Parameters used in this study) is found in the deposit, and the deposit holds 36 models (Results, Duty cycle and phase maintenance, paragraph 3). Every Q10 is within [1, 2] for maximal conductances and [1, 4] for time sca 

claims/alonso-2020.yaml all-models-compensated None |  | The search itself (a genetic algorithm with 1000 individuals for 10,000 generations) is not repeated; that several Q10 sets exist per model cannot be tested unless the deposit holds them, and the author says whether it does. Each of the 36 deposited models is  

claims/alonso-2020.yaml figs3-duty-cycle-variable-across-models None |  | The supplement's legend is not in the text read. For each of the 36 models, the per-burst duty cycles of LP over 10 to 25 degrees C (the ramp of Figure 1, figure supplement 2, 10 to 25 degrees C over 60 min, is the reading taken; simulations at the 16 temperat 

claims/andrews-2024.yaml simulation-dampening elsewhere | GitHub braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b | Run Simulation/simulation.py as published (NEST 3.4, NESTML, 1000 granule and 12 basket cells, channel reversal -85 mV, 20 pS, decay 50 ms, first second discarded; Methods, Simulation Prototype) with the opsin fraction 0, 0.10, 0.25 and 0.50. The measure of da 

claims/atanas-2023.yaml figs6a-simulated-control None |  | The change test on simulated neurons (figs2a-calibration) with the same parameters in both halves. The text gives no numbers. Reproduced when every simulated set has a lower fraction of changing neurons than every recorded animal, or, as a weaker reading, than 

claims/balakrishnan-2025.yaml figs6a-d-simulated-kinematics None |  | Stimulus model in the full gradient (18 to 32 C, length 2562 pixels), 200 simulations, bouts at least 4 mm from the edge, 13 bins of 1 C centred on 19 to 31 C, turns above 5 degrees, direction by a Prev dT beyond 0.052 C (Met
[... 20 more lines not kept]
```

**Agent**

Model claims follow the burman-2023 pattern: `elsewhere`, naming the public code. Writing the file now.

**Agent calls Bash**

```bash
cat > claims/fontenele-2024.yaml <<'E'
# Claims for Fontenele, Sooter, Norman, Gautam & Shew (2024), Sci Adv 10, eadj9303, on Figshare
# 25451788.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1126-sciadv.adj9303.txt, the version of record from PubMed Central
# (PMC11051676), with main text, legends and Materials and Methods. That file names the supplement
# but does not hold it. The supplement (sciadv.adj9303_sm.pdf, 22 pages, md5
# a9918d40131da1dea2396a4248d808bb, Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4
# were fetched in this run from the PubMed Central open access bucket
# (https://pmc-oa-opendata.s3.amazonaws.com/PMC11051676.1/) and read. They are not under paper/, so
# every quote below is from the main text, and what comes only from the supplement is marked so.
#
# Code. The paper links two deposits. (1) Figshare 24530434 version 1, one file, mhpSim.m (md5
# d06a51eb06b7ef7c26e953974cac5d10), read. It simulates the Hawkes process and returns spike times
# and unit numbers; it holds no avalanche analysis. Its local-connectivity option calls getLocCon,
# which is not in the deposit. (2) The analysis code, which the paper says is on Figshare 25451788
# with the spike data. It was NOT read, because a reader may not open the dataset's files. The
# author should read it first. Where it settles a detail named as open below, it is the paper's
# code and decides the reading (docs/protocol.md, Reader, steps 2 and 3).
#
# Seen of the dataset. Its title and archive record in targets/figshare.json, of which the lines
# printed gave the file count (23), README.txt and one name, SPK_Rec_2.csv. No file was opened.
#
# Data the paper used. Four adult male C57BL6/6J mice, 21 to 23 weeks old, awake, head-fixed on a
# wheel, free to run or rest. 19 recordings of about 45 min in right motor cortex, one Neuropixels
# 1.0 shank, tip about 1.2 mm deep, 30 kHz. Kilosort 3.0, then curation in phy. 104 +/- 43 single
# units and 44 +/- 18 multi-units per recording, up to 247 units. Wheel speed was recorded; Fig. S2
# shows 18 recordings, not 19. The example of Figure 1 has 208 units.
#
# Statistics. The paper reports no hypothesis test, p-value or confidence interval for any finding,
# so no claim has a statistics field. Where a finding compares conditions across recordings, the
# criterion compares what the paper plots (the mean, or the median for box plots, across
# recordings). The cut-offs that turn such a comparison into an outcome are the reader's and are
# said to be so. The count of recordings that follow the finding is reported each time.
#
# Common methods, cited in the criteria by letter.
# [A] Spike counts. A matrix of bins by units with bin dT; population sum X is the sum over units
#     (Methods, Avalanche analysis). dT is 50 ms and the threshold 8% unless said (Figure 1 legend).
#     "Neurons" in the analysis are all the units, single and multi, as Figure 1 gives N as units.
# [B] PCA. sklearn decomposition.PCA on the count matrix, columns as units (Methods, PCA), without
#     scaling, as none is described. Reconstruction from a set of PCs is Z V V' with only those
#     columns of V. The formula does not subtract the mean, while sklearn does. The two differ by a
#     constant per unit, which moves X and its percentile threshold together, so sizes, durations,
#     correlations, variance and skewness do not depend on it.
# [C] Avalanches. The threshold is a percentile of X ("defined as some percentile of X"), so 8% is
#     the 8th percentile, taken on the X being analysed. An avalanche runs from X exceeding the
#     threshold to its return below. Size is the sum of X minus threshold over it, duration its
#     length (Methods, Avalanche analysis). Avalanches cut by the ends of the recording are left
#     out, a standard choice that cannot change an outcome.
# [D] Power-law fit. Truncated power law by maximum likelihood for all pairs of minimum xm and
#     maximum xM; the fit kept is the one with the largest range log10(xM/xm) for which at least
#     0.8 of the points of the data's CDF, resampled at 10 log-spaced values per decade, lie within
#     0.03 of the fitted CDF (Methods, Avalanche analysis). Open, with readings. The likelihood is
#     (a) continuous for sizes and discrete for durations in bins, or (b) continuous for both. The
#     least number of avalanches a fit may rest on is not stated; the reading is none beyond a
#     defined fit, with the number reported. A log-spaced grid of candidate xm and xM may replace
#     all pairs to save computing, if a check on one recording shows the range is unchanged to 0.1.
# [E] Scaling law. 1/(sigma nu z) is the slope of a straight-line fit of log(S) on log(T) within the
#     fitted duration range; predicted tau_t is 1 - (1 - tau)/(sigma nu z), and predicted tau is
#     1 - (sigma nu z)(1 - tau_t) (Methods, Crackling noise scaling law). Open, with readings. The fit is to
#     (a) single avalanches, as Figure 1G plots them, or (b) the mean size at each duration, as the
#     law is written.
# [F] Critical dimension dc. PCs are removed from PC1 upward and dc is the smallest number whose
#     removal takes the size power-law range below 1.5 decades (Results, Critical subspace is
#     spanned by the first few principal components; Figure 1J). The wording ("the number of PCs
#     that can be removed ... before") could mean one fewer, but the paper calls the model
#     one-dimensional when removing PC1 alone takes it below 1.5 (Figure 3I), which fixes this.
# [G] <ISI> is the average interspike interval of the pooled spikes of all units (Results, Temporal
#     coarse-graining is required to reveal critical subspace).
# [H] The dT grid of Figure 2 is not listed. It spans 1 (or 3) to 500 ms, log-spaced. A standard grid
#     is used, at least 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100, 200 and 500 ms. For dT other than 50
#     ms, PCA is run on the matrix at that dT, and dc is open, with readings (a) the value found at
#     50 ms and 8%, held fixed, as the Figure 2 legend calls the subspace critical only "when dT is
#     large enough", or (b) found again at each dT.
# [I] Hawkes model. N = 10^4 units, connection probability 0.1, kernel exp(-t), noise mu = 6, C scaled
#     to largest eigenvalue L (Results, Theory of critical dynamics confirms experimental results).
#     A random 200 units are analysed. Open, with readings for mu, (a) a total rate of 6 shared as
#     6/N per unit, as mhpSim.m divides its rate argument by N, or (b) 6 per unit, as the equation
#     reads. The length is set so that the number of avalanches matches the experiments' average at
#     the same dT/<ISI> (Figure 3 legend). The seed is free.
# When readings are named, the notebook runs each of them.
schema_version: 2
paper: doi:10.1126/sciadv.adj9303
claims:
- id: recordings-and-units
  statement: The data are 19 recordings from the motor cortex of 4 awake mice, with up to 247 units,
    on average 104 single units and 44 multi-units per recording, lasting 44 min on average.
  source: Results, paragraph 1
  quote: We performed extracellular spike recordings of up to 247 units in the motor cortex of awake,
    behaving mice (4 mice, 19 recordings, n = 104 ± 43 single units, 44 ± 18 multi-units per
    recording, 44 ± 9 min recording duration
  expected:
  - quantity: number of recordings
    value: 19
    tolerance: 0
  - quantity: number of mice
    value: 4
    tolerance: 0
  - quantity: largest number of units in a recording
    value: 247
    tolerance: 0
    unit: units
  - quantity: mean single units per recording
    value: 104
    tolerance: 10.4
    unit: units
  - quantity: mean multi-units per recording
    value: 44
    tolerance: 4.4
    unit: units
  - quantity: mean recording duration
    value: 44
    tolerance: 4.4
    unit: min
  criterion: Counts are exact, since the same recordings are counted. The means take 10% and not the
    printed spread, which is between recordings and does not measure uncertainty of the mean over the
    same recordings. If single and multi-units are not labelled, their sum (148) is compared
    within 10%, and the split is reported as not testable. Reproduced when all testable values match,
    partially reproduced when the number of recordings and at least half of the others do.
- id: mean-firing-rate
  statement: The average single-neuron spike rate is about 3 Hz.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 1
  quote: For our recordings here, the average single-neuron spike rate was about 3 Hz
  expected:
    quantity: average spike rate per unit
    value: 3
    tolerance: 0.3
    unit: Hz
  criterion: Spikes of a unit over recording duration. The paper does not say how the average is
    taken. The readings are (a) over all units of all recordings pooled, and (b) over recordings of
    each recording's mean. Each is taken over all units, and over single units if they are labelled.
    Reproduced when one reading is within tolerance.
- id: fig1c-pcs-for-95-percent
  statement: The activity is high-dimensional but much less than N-dimensional; about 45% of the PCs
    are needed to explain 95% of the variance.
  source: Results, paragraph 1; Figure 1C
  quote: We performed PCA on each spike count matrix and found that the activity is high-dimensional
    but much less than N -dimensional; 45 ± 0.05% of PCs were needed to explain 95% of the variance
  expected:
    quantity: percentage of PCs needed for 95% of the variance, mean over recordings
    value: 45
    tolerance: 4.5
    unit: '%'
  criterion: Per recording, [A] and [B] at 50 ms, the smallest number of PCs whose eigenvalues sum to
    95% of the total, over N (Methods, PCA; Figure 1C legend), then the mean over recordings.
    The tolerance is 10% of the value. The printed spread, 0.05%, is not used, as it is probably a
    fraction (5 percentage points) printed beside a percentage.
- id: fig1ef-power-law-avalanches
  statement: Sizes and durations of avalanches of the full population sum are distributed as power
    laws over a wide range of scales at a bin of 50 ms.
  source: Results, Low-dimensional critical subspace, paragraph 1 after the Figure 1 legend; Figure 1E
    and 1F, purple
  quote: avalanche sizes and durations were power-law–distributed over a wide range of scales
  criterion: Per recording, [A], [C] and [D] on the full population sum at 50 ms and 8%. "Wide" has
    no number for this panel. The cut-off used is 1.5 decades, the paper's only one for a power-law
    range (Figure 1J legend). Reproduced when both the size and the duration range are at least 1.5
    decades in more than half of the recordings, partially reproduced when only one of them is. The
    majority rule is the reader's. The example recording (208 units), if it can be found by its unit
    count, is reported by itself.
- id: fig1g-crackling-noise
  statement: Avalanche sizes and durations of the full population sum follow the crackling noise
    scaling law at a bin of 50 ms.
  source: Figure 1G and its legend; Results, Low-dimensional critical subspace, paragraph 1 after the
    Figure 1 legend
  quote: Avalanche sizes and durations follow the predicted scaling law for original data
  depends_on:
  - fig1ef-power-law-avalanches
  criterion: Per recording, [A], [C], [D] and [E] on the full population sum at 50 ms and 8%.
    Compared are the fitted 1/(sigma nu z) and (tau_t - 1)/(tau - 1), the two lines of Figure 1G.
    The paper gives no number for agreement; the registry's default of 10% of the fitted value is
    used. Reproduced when the mean over recordings of the second is within 10% of the mean of the
    first, under either reading of [E]. The example recording (208 units) is reported if found.
- id: fig1ei-five-pcs-keep-criticality
  statement: In the example recording, activity reconstructed from the first five PCs keeps the
    power-law avalanche statistics and the scaling law of the original.
  source: Results, Critical subspace is spanned by the first few principal components, paragraph 1;
    Figure 1E, 1F and 1I, orange
  quote: the avalanche statistics for this five-dimensional reconstruction remained in good agreement
    with predictions for criticality
  criterion: Reconstruction from PCs 1 to 5 [B], then [C], [D] and [E] at 50 ms and 8%. The recording
    is the one with 208 units (Figure 1 legend). Reproduced when its size and duration ranges are at
    least 1.5 decades (the paper's cut-off, Figure 1J legend) and (tau_t - 1)/(tau - 1) is within 10%
    of the fitted 1/(sigma nu z), the registry's default as the paper gives no number. Partially
    reproduced when only the ranges hold. If no single recording has 208 units, the same test is
    made on every recording and judged on more than half of them.
- id: fig1ef-rest-not-power-law
  statement: In the example recording, activity reconstructed from PCs 6 to 208 does not have
    power-law distributed avalanche sizes and durations.
  source: Results, Critical subspace is spanned by the first few principal components, paragraph 1;
    Figure 1E and 1F, gray
  quote: if we reconstructed the data using PCs 6 to 208, then the avalanche sizes and durations were
    not power-law–distributed
  criterion: As fig1ei-five-pcs-keep-criticality, with PCs 6 to N. A range always comes out of [D], so
    "not power-law-distributed" is read by the paper's cut-off, a range below 1.5 decades
    (Figure 1J legend). Reproduced when both the size and duration ranges are below 1.5, partially
    reproduced when only the size range is.
- id: fig1j-first-pcs-carry-power-law
  statement: The size power-law range stays high whatever number of leading PCs is kept, but drops
    markedly once more than a few leading PCs are removed.
  source: Results, Critical subspace is spanned by the first few principal components, paragraph 2;
    Figure 1J
  quote: When reconstructed using PCs 1 through d c , the power-law range remained high, largely
    independent of d c ... When we reconstructed the data using PCs d c through N , the power-law
    range markedly dropped when d c exceeded a relatively small number
  criterion: Per recording at 50 ms and 8%, the size range [D] for PCs 1 to d and for PCs d+1 to N
    (Results, same paragraph), for d from 1 to N; a log-spaced set of d that includes 1 to 20 may
    replace all d. The cut-off is 1.5 decades (Figure 1J legend). Reproduced when, in more than half
    of the recordings, the range for PCs 1 to d is at least 1.5 at every d and the range for PCs d+1
    to N falls below 1.5 by d = 13, the largest dimension the paper reports. Partially reproduced
    when only one of the two holds. The majority rule is the reader's.
- id: fig1k-critical-dimension
  statement: The critical subspace is low-dimensional in every recording, rarely above 3 dimensions
    and at most 13.
  source: Results, Critical subspace is spanned by the first few principal components, paragraph 2;
    Figure 1K
  quote: we found that the critical subspace rarely had a dimensionality larger than 3 (13 at most
  expected:
    quantity: largest critical dimension over the recordings
    value: 13
    tolerance: 1.3
    unit: dimensions
  criterion: dc by [F] for each recording at 50 ms and 8%. "Rarely" has no number. It is read as fewer
    than half of the recordings, the weakest reading, and the count above 3 is reported; Figure 4F
    also plots several recordings above 3. Reproduced when the largest dc is within tolerance and
    fewer than half exceed 3. Partially reproduced when the largest is outside tolerance but fewer
    than half exceed 3. A recording whose range starts below 1.5, or never falls below it, has no dc;
    it is counted and reported, and left out of claims that need dc.
- id: figs1-subspace-stable
  statement: The critical subspace is stable between the halves of a recording; second-half activity
    rebuilt from first-half PCs correlates above 0.9 with that rebuilt from its own PCs in nearly
    every recording.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 2;
    Fig. S1D (supplement)
  quote: We found that this correlation was above 0.9 for nearly every recording
  depends_on:
  - fig1k-critical-dimension
  criterion: PCA on each half; the second half is rebuilt from PCs 1 to dc of each, scores being its
    projection on those PCs, and the two population sums are compared by Pearson's correlation
    (Results, same paragraph; Fig. S1 legend). The bin is open for the sentence; readings are (a) 50
    ms and (b) 500 ms, both in Fig. S1D. dc is open; readings are (c) from the whole recording and
    (d) from the second half ("the critical subspace for data B", Fig. S1 legend). "Nearly every" has
    no number and is read as at least 17 of 19 (90%), the reader's cut-off. Reproduced when one
    combination reaches it, partially reproduced when one has more than half of the recordings
    above 0.9. In Fig. S1D several 50 ms points lie visibly below 0.9, so the
    sentence and the figure do not fully agree; the count is reported for every combination.
- id: figs1-stability-needs-coarse-graining
  statement: The stability of the critical subspace between halves of a recording is seen only when
    the time bin is large enough; at 5 ms the two reconstructions are weakly correlated.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, last paragraph;
    Fig. S1D (supplement)
  quote: the long-term stability of the critical subspace discussed above is apparent only for
    sufficiently large Δ T
  depends_on:
  - fig1k-critical-dimension
  criterion: The correlation of figs1-subspace-stable at 5, 50 and 500 ms, the three bins of Fig. S1D,
    with dc at 5 ms by both readings of [H]. Reproduced when the median over recordings at 5 ms is
    below those at 50 and at 500 ms and more than half of the recordings are below 0.9 at 5 ms (0.9
    is the level the Results use). Partially reproduced when only the order of the medians holds.
- id: cv-spike-count-range
  statement: The coefficient of variation of the population spike count stays in a small range, 0.35
    to 0.55, so the mice show no synchronized state.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 3
  quote: We found that the range of CV SC was only 0.35 to 0.55 (min-max), which indicates that our
    mice did not exhibit synchronized states
  expected:
  - quantity: lowest CV of the population spike count
    value: 0.35
    tolerance: 0.035
  - quantity: highest CV of the population spike count
    value: 0.55
    tolerance: 0.055
  criterion: Standard deviation over mean of the population-summed count at 50 ms in a sliding 10 s
    window (Results, same paragraph). What the minimum and maximum are taken over is open. Readings
    are (a) all windows of all recordings, (b) each recording's mean over its windows, and (c) the
    mean over recordings at each time in the recording. The step of the window is not stated;
    1 s is a standard choice. As a reported range, it holds when all values lie within 0.315 to
    0.605. Reproduced when this holds under one reading. The minimum and maximum are given
    for each reading beside the expected bounds.
- id: cv-isi-range
  statement: The coefficient of variation of interspike intervals for the whole population stays in
    a small range, 1.05 to 1.25.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 3
  quote: We found that CV ISI , again in a sliding 10-s window, also had a small range, only 1.05 to
    1.25 (min-max)
  expected:
  - quantity: lowest CV of interspike intervals
    value: 1.05
    tolerance: 0.105
  - quantity: highest CV of interspike intervals
    value: 1.25
    tolerance: 0.125
  criterion: Standard deviation over mean of interspike intervals "for the whole population" in a
    sliding 10 s window (Results, same paragraph). Two details are open. The intervals are (a) those of
    the merged spike train of all units or (b) each unit's own intervals, pooled. The extremes are
    over (c) all windows, (d) each recording's mean or (e) the mean over recordings at each time. The
    step is 1 s, a standard choice. It holds when all values lie within 0.945 to 1.375 (the range
    widened by 10% of each bound). Reproduced when this holds under one combination.
- id: figs2-unrelated-to-running
  statement: Power-law ranges and exponents of avalanche sizes and durations in the critical subspace
    are unrelated to the fraction of time the mouse spends running.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 4;
    Fig. S2D to S2G (supplement)
  quote: We found that these avalanche statistics were unrelated to time spent running (fig. S2),
    indicating that the critical subspace dynamics persist whether the mice are running or quiescent
  depends_on:
  - fig1k-critical-dimension
  criterion: A claim of absence for which the paper names no test; it shows the values side by side
    for 18 recordings. Per recording, the fraction of time wheel speed exceeds 15% of its maximum
    (Fig. S2 legend), and the size and duration ranges and exponents [D] of the
    activity rebuilt from PCs 1 to dc at 50 ms and 8%. Pearson's correlation, the
    only measure of association the paper uses, relates the fraction to each of the four. The test at
    p < 0.05, two-sided and uncorrected, is a convention and not the paper's, so the outcome rests on
    an assumption. Reproduced when none of the four is significant, not reproduced when any is. All
    four correlations are given. The maximum speed is that of each recording ("max speed").
- id: figs3-discard-20-percent
  statement: Discarding a random 20% of the neurons changes the critical subspace very little; the
    subsampled and original activity correlate above 0.9 in 18 of 19 recordings.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 5;
    Fig. S3 (supplement)
  quote: discarding 20% of neurons caused very little change in the critical subspace (the correlation
    between the original and subsampled activity was >0.9 for 18 out of 19 recordings)
  depends_on:
  - fig1k-critical-dimension
  expected:
    quantity: recordings with a correlation above 0.9
    value: 18
    tolerance: 1.8
    unit: recordings
  criterion: Neurons are dropped at random, PCA is run again, and the population sum rebuilt from
    the first dc PCs of the rest is compared by Pearson's correlation with that rebuilt from the
    critical subspace of all neurons, dc being the original one. The value is the mean over 100
    random subsets per recording (Fig. S3 legend). 50 ms bins and dc by [F].
- id: figs3-discard-half
  statement: Discarding half of the recorded neurons still gives a correlation above 0.8 on average
    with the original critical subspace.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 5;
    Fig. S3 (supplement)
  quote: Even discarding half of the recorded neurons resulted in a correlation above 0.8, on average
  depends_on:
  - fig1k-critical-dimension
  criterion: As figs3-discard-20-percent, dropping half of the neurons. Reproduced when the mean over
    recordings of each recording's mean over 100 subsets exceeds 0.8. The case of 80% dropped, which
    the text names without a result, is reported.
- id: figs3-discard-top-loadings
  statement: Excluding the neurons with the top 2% loadings on each PC of the critical subspace still
    gives a correlation above 0.8 on average with the original.
  source: Results, Critical subspace is stable and distributed across the population, paragraph 5;
    Fig. S3 (supplement)
  quote: when we excluded the most important neurons based on loadings, the correlation was also above
    0.8, on average
  depends_on:
  - fig1k-critical-dimension
  criterion: As figs3-discard-20-percent, but dropping once the neurons with the top 2% loadings for
    each of PCs 1 to dc (Fig. S3 legend). Two details are open. The loadings are ranked by (a) absolute
    value or (b) signed value. The number per PC is 2% of N (c) rounded down or (d) rounded
    up. The legend gives 23 neurons for the example (208 units, dc = 5) as "the top 4 neurons for
    each of the 5 PCs", but 4 for each of 5 PCs is at most 20, so both are run. Reproduced when the
    mean over recordings exceeds 0.8.
- id: fig2a-variance-first-five-pcs
  statement: The variance explained by the first five PCs is relatively small for small time bins and
    rises above about 10 ms.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 2;
    Figure 2A
  quote: We found that the variance explained by the first five PCs is relatively small for small Δ T
    but rises sharply around Δ T ~ 10 ms
  criterion: Per recording and dT of [H], the sum of the first five eigenvalues over the total [B],
    averaged over recordings (Figure 2 legend). Reproduced when the mean at 500 ms exceeds that at 10
    ms, and the rise per decade of dT from 10 to 500 ms exceeds that from 3 to 10 ms (3 ms is where the
    axis starts). Partially reproduced when only the first holds. This form of "rises sharply around
    10 ms" is the reader's.
- id: fig2b-engaged-neurons
  statement: Few neurons are engaged with the low-dimensional subspace at small time bins, and a
    substantial fraction of the population is at large ones.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 2;
    Figure 2B
  quote: We found that the number of neurons engaged with this low-dimensional subspace is very small
    when Δ T is small but grows to a substantial fraction of the population for larger Δ T
  depends_on:
  - fig1k-critical-dimension
  criterion: Per recording and dT of [H], the number of units whose activity has a Pearson's
    correlation above 0.2 with the population sum rebuilt from PCs 1 to dc (Results, same paragraph).
    The unit's activity is open; readings are (a) its original counts and (b) its rebuilt counts.
    dc by both readings of [H]. Averaged over recordings. "Substantial" has no number.
    Reproduced when the mean count at 500 ms exceeds that at 50 ms, which exceeds that at 3 ms, and at
    500 ms the count is at least 20% of units on average while at 3 ms it is under 10%. Partially
    reproduced when only the order holds. The two fractions are the reader's cut-offs.
- id: fig2c-correlation-with-population-sum
  statement: The population sum rebuilt from the first five PCs is not strongly correlated with the
    original sum at small time bins, and the correlation increases with the bin.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 2;
    Figure 2C
  quote: We found that they were not strongly correlated for small Δ T ; this correlation sharply
    increased around Δ T ~ 10 ms
  criterion: Per recording and dT of [H], Pearson's correlation of the original population sum and
    that rebuilt from PCs 1 to 5 [B], averaged over recordings. Reproduced when the mean rises from
    1 to 10 ms and from 10 to 50 ms, is below 0.8 at 1 ms and above 0.9 at 50 ms. The levels 0.8 and 0.9
    are those the paper uses for good agreement of population sums (Results, Critical
    subspace is stable, paragraphs 2 and 5). Partially reproduced when only the rise holds.
- id: fig2d-range-needs-coarse-graining
  statement: The size power-law range is below two decades for bins under 10 ms, and larger above, for
    the original data and for PCs 1 to 5 alike.
  source: Figure 2D and its legend; Results, Temporal coarse-graining is required to reveal critical
    subspace, paragraph 3
  quote: The power-law range is less than two decades for Δ T < 10 ms for the original data and PCs 1
    to 5
  criterion: Per recording and dT of [H], the size range [D] at the 8% threshold for the full
    population sum and for that rebuilt from PCs 1 to 5, averaged over recordings (Figure 2 legend).
    The threshold of panel D is not stated; 8% is that of Figure 1 and of panel G. Reproduced when,
    for both signals, the mean is below 2 decades at every dT under 10 ms and at least 2 at some dT
    above 10 ms. Partially reproduced when this holds for one signal.
- id: fig2d-remaining-pcs-never-two-decades
  statement: For the subspace of PCs 6 to N the size power-law range never exceeds two decades at any
    time bin.
  source: Figure 2D legend, gray; Results, Temporal coarse-graining is required to reveal critical
    subspace, paragraph 3
  quote: For PCs 6 to N , the power-law range never exceeds two decades
  criterion: As fig2d-range-needs-coarse-graining, for the activity rebuilt from PCs 6 to N. Reproduced
    when the mean over recordings is at most 2 decades at every dT. The Results describe the same
    line as PCs dc to N; PCs dc+1 to N is shown as a variant. Single recordings above 2 are counted.
- id: fig2f-threshold-dependence
  statement: In the critical subspace, the emergence of a large size power-law range at larger time
    bins also depends on the avalanche threshold.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 3;
    Figure 2E and 2F
  quote: the emergence of a large power-law range at larger Δ T also depends on the threshold used for
    defining avalanches
  depends_on:
  - fig1k-critical-dimension
  criterion: Size ranges [D] in the subspace of PCs 1 to dc, for dT of [H] and thresholds of 2, 4, 6, 8
    and 10% (Figure 2F), averaged over recordings, and thresholds of 20, 30 and 40% (the span of
    Figure 2E). Reproduced when (i) for each of the five lower thresholds the largest mean range at dT
    of 10 ms or more is at least 2 decades and exceeds the range at 1 ms, and (ii) the largest
    mean range over dT at 40% is below that at every one of the five. Partially reproduced when
    only (i) holds.
- id: figs4-zero-threshold-misses-power-law
  statement: With an avalanche threshold of zero, the robust power-law statistics at larger time bins
    are missed.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 3;
    Fig. S4B and S4E (supplement)
  quote: we found that if the threshold is set to zero, then the emergence of robust power-law
    statistics at larger Δ T will be missed
  criterion: On the full population sum (Fig. S4 legend), size and duration ranges [D] for dT of [H] at
    a zero threshold and at 2, 4, 6, 8 and 10%, averaged over recordings. A zero threshold is open;
    readings are (a) a count of zero, an avalanche being a run of non-empty bins, and (b) the 0th
    percentile, the minimum of the sum. A recording with too few avalanches to fit has range 0, as
    Fig. S4B and S4E draw it. Reproduced when at every dT from 50 ms up the mean range at zero is
    below that at 8%, for sizes and durations; partially reproduced for sizes only.
- id: fig2g-size-exponent
  statement: At an 8% threshold the size exponent falls as the bin grows up to 10 ms, and is then
    relatively steady and close to 1.5.
  source: Figure 2G and its legend
  quote: the measured exponent τ (solid lines) of the size distribution power law decreases as Δ T
    increases for Δ T < 10 ms but is relatively steady and close to τ = 1.5 for Δ T > 10 ms
  depends_on:
  - fig1k-critical-dimension
  expected:
    quantity: size exponent for dT above 10 ms, mean over recordings
    value: 1.5
    tolerance: 0.15
  criterion: tau from [D] in the subspace of PCs 1 to dc at 8%, for dT of [H], averaged over
    recordings. How the value above 10 ms is summarized is open; readings are (a) the mean over dT
    above 10 and up to 500 ms, and (b) the value at 50 ms. Reproduced when one is within
    tolerance, the mean exponent at 1 ms exceeds that at 10 ms, and it changes more from 1 to 10 ms
    than between any two dT above 10 ms. Partially reproduced when only one of the value and the
    course holds.
- id: fig2gj-scaling-law-above-10-ms
  statement: Measured exponents agree with those predicted by the crackling noise scaling law only for
    time bins above about 10 ms.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 3;
    Figure 2G and 2J
  quote: we found that for Δ T < 10 ms, the exponents did not agree with the crackling noise scaling
    laws predicted at criticality ... For larger Δ T , the exponents were robust, less dependent on Δ
    T , and were in good agreement with crackling noise scaling laws
  depends_on:
  - fig1k-critical-dimension
  criterion: Measured and predicted tau and tau_t [D, E] in the subspace of PCs 1 to dc at 8%, for dT
    of [H], averaged over recordings. The paper gives no number for agreement, so the registry's
    default of 10% of the measured value is used. Compared is the mean, over dT, of the absolute
    difference of the two mean curves relative to the measured one. Reproduced when for both tau
    and tau_t it is at most 10% for dT above 10 ms and above 10% for dT below 10 ms. Partially
    reproduced when that holds for one exponent, or when for both it is smaller above 10 ms than below.
- id: figs5-exponential-without-coarse-graining
  statement: At small timescales avalanche distributions are better fit by an exponential than by a
    power law (in all recordings but one at a bin of one mean interspike interval).
  source: Results, Temporal coarse-graining is required to reveal critical subspace, paragraph 3;
    Supplementary Text, Temporal coarse-graining reveals power-laws, and Fig. S5, for the count
  quote: at small timescales, the power-law range is small and the avalanche distribution is better
    fit by an exponential distribution (fig. S5)
  expected:
    quantity: recordings better fit by an exponential at dT of one <ISI>
    value: 18
    tolerance: 1.8
    unit: recordings
  criterion: Bin of one <ISI> [G]. Maximum likelihood exponential and power-law fits to all
    avalanches, no cut-offs, compared by the Akaike information criterion with its small-sample term
    and one parameter each; power law minus exponential above zero favours the exponential
    (Supplementary Text). The supplement prints the log-likelihood without the usual factor 2, which
    cannot change the sign with equal parameters. Open. The signal is (a) the full population sum or
    (b) that rebuilt from PCs 1 to dc; the threshold is 8%, that of Figures 1 and 2G; densities start
    at the smallest avalanche. The likelihoods are continuous or, for durations, discrete. A recording
    counts when both size and duration favour the exponential, the white area of Fig. S5; the counts
    for each are reported. 18 is all 19 "except 1".
- id: figs5-power-law-with-coarse-graining
  statement: At a bin of 30 mean interspike intervals the power law fits better than an exponential in
    every recording.
  source: Supplementary Text, Temporal coarse-graining reveals power-laws; Fig. S5, right (supplement)
  inferred: Stated in the Supplementary Text ("the power-law was a better fit for all experiments
    when dT = 30 <ISI>"), which is not in the text under paper/; no sentence of the main text says it.
  expected:
    quantity: recordings better fit by a power law at dT of 30 <ISI>
    value: 19
    tolerance: 1.9
    unit: recordings
  criterion: As figs5-exponential-without-coarse-graining, with a bin of 30 <ISI>. A recording counts
    when both size and duration favour the power law (the brown area of Fig. S5).
- id: figs5-lognormal
  statement: A log-normal fits avalanche distributions better than a power law in every recording at a
    bin of one mean interspike interval, and generally still does at 30, as it does in the
    near-critical model.
  source: Supplementary Text, Temporal coarse-graining reveals power-laws; Fig. S5, diamonds
    (supplement)
  inferred: Stated only in the Supplementary Text and the Fig. S5 legend, which are not in the text
    under paper/. The supplement says both that at 30 <ISI> the distributions "were better fit by
    log-normal" and that, as in the data, the model's durations were better fit by a power law, so
    the part on 30 <ISI> is read for sizes.
  criterion: As figs5-exponential-without-coarse-graining, with a log-normal in place of the
    exponential. The supplement gives one fitting parameter for all fits, while a log-normal has two;
    readings are (a) one and (b) two parameters. Reproduced when the log-normal is better for sizes and
    durations in all recordings (17 or more of 19, 10%) at one <ISI>, and for sizes in more than half
    at 30 <ISI>. Partially reproduced when one of these holds. Durations at 30 <ISI> are
    reported. The model part is not judged here.
- id: fig3gh-experiments-in-isi-units
  statement: Binned in multiples of the mean interspike interval, the recordings' power-law ranges for
    size and duration become large only at large bins, above about 10 intervals.
  source: Results, Temporal coarse-graining is required to reveal critical subspace, last paragraph;
    Figure 3G and 3H, black
  quote: In our experiments, the critical subspace emerges for timescales above about 10 ms, but, as we
    show in the next section, a more general criterion may be that Δ T is greater than about 10〈ISI〉
  criterion: Size and duration ranges [D] of each recording for dT from 0.5 to 100 <ISI> [G], log-spaced
    (Figure 3G axis), averaged over recordings. The signal is open; readings are (a) the full population
    sum and (b) that rebuilt from PCs 1 to dc; the threshold is 8%. Reproduced when the mean
    size range is below 2 decades at one <ISI> and above 2 at every dT from 15 to 100 <ISI> (2 decades is the
    level of the Figure 2D and 3G legends, 15 the bin of Figure 3D), and the mean duration range is larger at
    15 to 100 than at one <ISI>. Partially reproduced when only the size part holds.
- id: fig3gh-isi-units-more-consistent
  statement: Setting the time bin as a multiple of the mean interspike interval, and not in
    milliseconds, makes the results of different recordings more consistent with each other.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 3; Figure 3D,
    3E, 3G and 3H
  quote: when we coarse-grained our experimental data using a Δ T set to a specified factor of 〈 ISI 〉
    (instead of a specified number of milliseconds), the results of different experiments were more
    consistent with each other
  criterion: The paper gives no measure of consistency. The measure used is the standard deviation over
    recordings of the size range, and of the duration range, at each dT, averaged over dT, for the two
    ways of setting dT. The dT compared are open; readings are (a) the whole axes of Figures 2 and 3
    (1 to 500 ms; 0.5 to 100 <ISI>) and (b) multiples of <ISI> against the same multiples of the mean
    <ISI> over recordings in ms. The signal is the full population sum at 8%, with PCs 1 to dc as a
    variant. Reproduced when the spread is smaller in <ISI> units for both ranges, partially for one.
    The outcome rests on an assumption, as the measure is the reader's.
- id: fig3c-model-critical-at-one
  statement: In the Hawkes model, firing rate and autocorrelation time diverge as the largest
    eigenvalue of the connectivity approaches 1.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 2; Figure 3C
  quote: As Λ approaches 1, firing rates and fluctuations become large and correlated and the
    autocorrelation time diverges
  data: elsewhere
  where: Not deposited; generated by the paper's simulation code, Figshare
    doi:10.6084/m9.figshare.24530434.v1 (mhpSim.m)
  criterion: Simulations by [I] for L from 0.85 to 0.99 or closer to 1 (Figure 3C axis). Firing rate, and the
    autocorrelation time of the population sum. How that time is measured for the model is open;
    readings are (a) the lag at which it falls below 0.1, as the Methods do for the data
    (Decorrelated subspace), and (b) an exponential fit. Reproduced when both rise with L at every
    step and more steeply per unit of L nearer 1.
- id: fig3dg-model-power-law-near-criticality
  statement: The model gives a large power-law range only near criticality (0.99) and with enough
    temporal coarse-graining; the subcritical model (0.9) never exceeds two decades.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 3; Figure 3D,
    3E, 3G and 3H and legend
  quote: When the model was subcritical (Λ = 0.9), the model dynamics were not power-law–distributed for
    any Δ T , demonstrating that temporal coarse-graining does not produce evidence for criticality
    unless the system is near criticality
  data: elsewhere
  where: Not deposited; generated by the paper's simulation code, Figshare
    doi:10.6084/m9.figshare.24530434.v1 (mhpSim.m)
  criterion: Simulations by [I] at L of 0.99 and 0.9, 200 units, with [C] and [D] on their population sum
    for dT of 0.5 to 100 <ISI> of those units. The threshold for the model is not stated; 8% is taken, as
    the text says the analysis was done as for the experiments. Reproduced when the size range at 0.9 is
    at most 2 decades at every dT, and at 0.99 is below 2 at one <ISI> and above 2 at every dT from
    15 <ISI>. Partially reproduced when one of the two models behaves so.
- id: fig3f-model-exponents-match
  statement: Near criticality the model obeys the crackling noise scaling law at a bin of 15 mean
    interspike intervals, and its three exponents match those of the recordings.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 3; Figure 3F
    and inset
  quote: The power-law scaling exponents from the model matched well with our experiments
  data: with_inputs
  criterion: tau, tau_t and 1/(sigma nu z) [D, E] at 15 <ISI> for each recording and for the model
    [I] at L of 0.99, simulated with Figshare 24530434. The inset shows the model's values
    against box plots over recordings, so a match is a model value inside the range of the recordings.
    Reproduced when all three lie inside, and the model's (tau_t - 1)/(tau - 1) is within 10% of its
    1/(sigma nu z) (the registry's default, as the paper gives no number). Partially reproduced when
    two of the three lie inside. Threshold and signal as in fig3gh-experiments-in-isi-units.
- id: fig3i-model-one-dimensional
  statement: The model's critical subspace is one-dimensional; removing the first PC takes the size
    power-law range below 1.5 decades.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 4; Figure 3I
    and legend
  quote: The model critical subspace is one-dimensional; the power-law range collapses to less than 1.5
    decades after excluding PC1
  data: elsewhere
  where: Not deposited; generated by the paper's simulation code, Figshare
    doi:10.6084/m9.figshare.24530434.v1 (mhpSim.m)
  criterion: Model [I] at L of 0.99, 200 units, with [B], [C] and [D] and 0 to 5 PCs removed (Figure 3I
    axis). The bin of this panel is not stated; readings are (a) 15 <ISI>, as in Figure 3D and 3F, and
    (b) 30 <ISI>, as in Fig. S7. Reproduced when the range is at least 1.5 decades with no PC removed
    and below 1.5 with PC1 removed.
- id: figs6-model-subsampling
  statement: The model's results are robust to the degree of subsampling; near criticality the
    power-law range is not sensitive to the number of units analysed.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 3; Fig. S6
    (supplement)
  quote: We note that our primary results are robust to different degrees of subsampling
  data: elsewhere
  where: Not deposited; generated by the paper's simulation code, Figshare
    doi:10.6084/m9.figshare.24530434.v1 (mhpSim.m)
  criterion: Model [I] at L of 0.99, 0.9 and 0.7 with 200, 1000, 5000 and 10000 units analysed, for dT of
    0.5 to 100 <ISI> of the units analysed (Fig. S6). "Not sensitive" has no measure. The one used is
    the spread (maximum minus minimum) of the size range over the four sample sizes, averaged
    over dT. Reproduced when the spread is smaller at 0.99 than at 0.9 and at 0.7, and with 200 units
    the range from 15 <ISI> up is larger at 0.99 than at 0.9 and 0.7. Partially reproduced when only
    the second holds. The outcome rests on an assumption, as the measure is the reader's.
- id: figs7-local-connectivity-higher-dimension
  statement: In the model, spatially local connectivity makes the critical dynamics higher
    dimensional; the wider the connections, the lower the critical dimension.
  source: Results, Theory of critical dynamics confirms experimental results, paragraph 4; Fig. S7C and
    Supplementary Text, Dimensionality of critical dynamics (supplement)
  quote: we show that the model can generate higher dimensional dynamics if we implement spatially
    dependent local connectivity
  data: elsewhere
  where: Not deposited; generated by the paper's simulation code, Figshare
    doi:10.6084/m9.figshare.24530434.v1 (mhpSim.m)
  criterion: Hawkes process on a 50 x 50 lattice, each site connected with equal weight to the sites
    of a square of side 3, 5, 7 or 9 centred on it, largest eigenvalue 0.99, mu = 6 (readings of [I]), a 15 x
    15 patch analysed at 30 <ISI> and dc by [F] (Fig. S7 legend and axis). The connectivity function
    is missing from the deposit and is written from the legend. Open are the lattice edge, (a) open or
    (b) periodic, and self-connections, (c) kept or (d) left out. Reproduced when dc falls from side 3
    to side 9 without a rise between and exceeds 1 at side 3.
- id: fig4cd-variance
  statement: Population activity fluctuates with much larger variance in the critical subspace than in
    the desynchronized subspace of the same dimension just beyond it.
  source: Results, Desynchronized subspace coexists with the critical subspace, paragraph 3; Figure 4B
    and 4C
  quote: the reconstructed population activity fluctuated with much larger amplitude (larger variance;
    Fig. 4, C and D ) in the critical subspace compared to the desynchronized subspace
  depends_on:
  - fig1k-critical-dimension
  criterion: Counts at 50 ms, rebuilt from PCs 1 to dc and from PCs dc+1 to 2dc, each unit filtered from
    0.1 to 100 Hz (Methods, Decorrelated subspace), then summed. At 50 ms the highest frequency
    is 10 Hz, so the filter acts only as a high pass at 0.1 Hz. Its type and order are open; a
    zero-phase Butterworth filter of order 2 is a standard choice, and the unfiltered result is shown as
    a variant. The variance of the sum is compared between subspaces. Reproduced when the
    median over recordings is larger in the critical subspace and more than half of the recordings
    agree. The median is what Figure 4C marks. The units of Figure 4C are not given, so no value is
    matched. The ratio is reported.
- id: fig4d-skewness
  statement: The distribution of population activity is close to Gaussian (low skewness) in the
    desynchronized subspace, and heavy-tailed and skewed in the critical subspace.
  source: Results, Desynchronized subspace coexists with the critical subspace, paragraph 3; Figure 4B
    and 4D
  quote: we found that the distribution of population activity in the desynchronized subspace was close
    to Gaussian (low skewness), while the critical subspace had heavy-tailed, skewed distributions
  depends_on:
  - fig1k-critical-dimension
  criterion: Activity as in fig4cd-variance; skewness of the population sum per subspace (Methods,
    Decorrelated subspace). Reproduced when the median over recordings is positive in the critical
    subspace and its absolute value is larger there than in the desynchronized one, and the median of the
    desynchronized subspace is below 0.5 in absolute value. The paper gives no bound for "low"; 0.5 is a
    common convention and the reader's cut-off. Partially reproduced when only the comparison holds.
- id: fig4e-autocorrelation
  statement: Temporal correlations are longer in the critical subspace than in the desynchronized one,
    where the autocorrelation drops sharply.
  source: Results, Desynchronized subspace coexists with the critical subspace, paragraph 3; Figure 4E
    and inset
  quote: We compared autocorrelation functions for the population activity in the two subspaces and
    found that the critical subspace had much greater correlations at long timescales
  depends_on:
  - fig1k-critical-dimension
  criterion: Activity as in fig4cd-variance; autocorrelation of the population sum in each subspace, and
    the correlation time as the lag beyond which it drops below 0.1 (Methods, Decorrelated subspace).
    Whether the lag is interpolated between bins is open and cannot change the order beyond a tie of
    one bin. Reproduced when the median correlation time over recordings is longer in the critical
    subspace and more than half of the recordings agree. The mean curves up to 1 s are shown.
- id: fig4f-pairwise-correlations
  statement: Pairwise correlations among the reconstructed units are always much higher in the critical
    subspace than in the desynchronized subspace of the same dimension.
  source: Results, Desynchronized subspace coexists with the critical subspace, paragraph 3; Figure 4F
  quote: we found that the critical subspace always had much higher pairwise correlations than the
    desynchronized subspace
  depends_on:
  - fig1k-critical-dimension
  criterion: Per recording, the mean over unit pairs of Pearson's correlation between rebuilt, filtered
    counts (as fig4cd-variance), in each subspace (Figure 4F legend, "mean pairwise correlations").
    Units with no variance are left out. Reproduced when the mean is higher in the critical subspace in
    every recording that has a dc ("always"). Partially reproduced when it is in more than half. The
    mean of absolute correlations is shown as a variant, since the legend says "closer to zero".
- id: fig4g-wheel-speed
  statement: Population activity in the critical subspace is correlated with wheel speed, while that in
    the desynchronized subspace is not.
  source: Results, Desynchronized subspace coexists with the critical subspace, last paragraph; Figure
    4G
  quote: We found that the critical subspace was correlated with wheel speed while the desynchronized
    subspace was not
  depends_on:
  - fig1k-critical-dimension
  criterion: Per recording, Pearson's correlation of wheel speed with the summed activity of each
    subspace (Results, same paragraph), at 50 ms, activity as in fig4cd-variance. The paper names no
    test, and its legend words the finding as "more strongly correlated". Open is the filter, (a) on
    the activity only, as the Methods say, (b) on both signals, or (c) on neither; wheel speed is
    averaged in the 50 ms bins. Reproduced when the median over recordings is positive in the critical
    subspace and larger than in the desynchronized one, and the latter median is under 0.1 in
    absolute value (the reader's cut-off for "not correlated"). Partially reproduced when only the
    comparison holds.
- id: tables1-previous-studies
  statement: Among 23 previous cases of avalanche analysis with single-neuron resolution in awake
    animals, the 10 that reported evidence for criticality used coarse-grained counts in bins above
    about 10 ms.
  source: Introduction, paragraph 4; Table S1 (supplement)
  quote: A distinguishing feature of the 10 cases that reported positive evidence for criticality was
    that they focused on relatively long timescale fluctuations; they considered coarse-grained spike
    counts in time bins larger than about 10 ms
  data: elsewhere
  where: Table S1 of the paper's supplement (sciadv.adj9303_sm.pdf in PMC11051676), a summary of
    published studies
  criterion: From Table S1, the bin and the verdict of each of the 23 rows. Reproduced when 10 cases are
    positive and each has a bin above 10 ms. The rows shaded as poor evidence and the text's count of
    negative cases (13) are compared, since the shading as read here does not plainly give 13. The
    table was not made from the recordings, and checking it against the cited studies is outside this
    claim.
E
python tools/claims_check.py claims/fontenele-2024.yaml paper/10.1126-sciadv.adj9303.txt; python tools/claims_check.py claims/fontenele-2024.yaml paper/10.1126-sciadv.adj9303.txt $TMPDIR/img/supp.txt
python3 - <<'E'
import yaml
t=open('claims/fontenele-2024.yaml').read(); c=yaml.safe_load(t)['claims']
print(len(c),sum('quote' in x for x in c),sum('inferred' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids], '—' in t,' rather' in t)
print([l for l in t.splitlines() if len(l)>112])
from collections import Counter; print(Counter(x.get('data','dataset') for x in c))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

One quote opened with "we" where the paper has "found that". I'll fix the quote, and I'll drop the journal volume from the header because the supplement prints a different number.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/fontenele-2024.yaml'; t=open(p).read()
for a,b in [("quote: we found that for Δ T < 10 ms, the","quote: found that for Δ T < 10 ms, the"),("Shew (2024), Sci Adv 10, eadj9303, on Figshare\n# 25451788.","Shew (2024), Science Advances, eadj9303, on\n# Figshare 25451788.")]:
    assert t.count(a)==1; t=t.replace(a,b)
open(p,'w').write(t)
E
python tools/claims_check.py claims/fontenele-2024.yaml paper/10.1126-sciadv.adj9303.txt; echo exit $?; grep -n "single points\|^#.*Sooter" claims/fontenele-2024.yaml; sed -n 40,100p claims/fontenele-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/fontenele-2024.yaml` with 43 claims. It passes the quote checker with 0 problems. Nothing was committed.

## Text read
- **Main text:** the version of record (PMC11051676), with legends and full Methods.
- **Supplement:** `paper/` names it but does not hold it. I fetched the PDF (Supplementary Text, Figs. S1 to S7, Table S1) and Figures 1 to 4 from PubMed Central's open access bucket and read them. The URL and the supplement's md5 are in the opening comment. Please add the PDF to `paper/` so the second reader has it.
- **Code read:** the Hawkes model script `mhpSim.m` (Figshare 24530434 v1).
- **Code not read:** the paper's analysis code, because it is inside Figshare 25451788, which I was told not to open. The author should read it first, since it may settle many of the open details below.
- **Seen of the dataset:** only its archive record in this repository, which showed its title, file count and two file names.

## Counts

| | Claims |
|---|---|
| With a quote (main text) | 41 |
| `inferred` (stated only in the supplement) | 2 |
| With `statistics` | 0 |
| With a criterion | 43 |
| With expected values | 10 |

The paper reports no p-value, test or confidence interval, so no claim has statistics. By data source, 36 claims use the dataset, 6 are `elsewhere` (5 model simulations and Table S1), and 1 is `with_inputs`.

## Details left open, with the readings named
- **Power-law fit:** continuous or discrete likelihood, and no stated minimum number of avalanches.
- **Scaling-law slope:** fitted to single avalanches or to the mean size at each duration.
- **Critical dimension at other time bins:** held at its 50 ms value or found again.
- **Stability between halves:** 50 or 500 ms bins, with the dimension taken from the whole recording or the second half.
- **Cortical state measures:** what the minimum and maximum are taken over, and whether interspike intervals are merged or per unit.
- **Top 2% loadings:** absolute or signed, rounded down or up.
- **Neurons engaged with the subspace:** original or rebuilt counts.
- **Zero threshold:** a count of zero or the 0th percentile.
- **Signal for Fig. S5 and the interspike-interval analyses:** full population sum or critical subspace.
- **Log-normal fit:** one or two parameters.
- **Wheel speed:** which signals are filtered.
- **Model:** noise rate per unit or in total, the time bin for Figure 3I, how autocorrelation time is measured, and lattice edges and self-connections.
- **Smaller choices:** the average for the firing rate, the summary of the size exponent above 10 ms, and the bins compared for consistency between recordings.

Cut-offs for words such as "wide", "rarely", "nearly every", "good agreement" and "low skewness" are mine or the registry's 10% default. The criteria say so. Three claims have no test or measure in the paper, so their outcomes rest on an assumption:
- `figs2-unrelated-to-running`
- `fig3gh-isi-units-more-consistent`
- `figs6-model-subsampling`

## Inconsistencies in the paper, for the second reader
- The text says the stability correlation is above 0.9 for nearly every recording, but several 50 ms points in Fig. S1D lie below that.
- "45 ± 0.05%" is probably a fraction printed beside a percentage.
- The Fig. S3 legend excludes 23 neurons, but the top 4 for each of 5 components gives at most 20.
- Fig. S2 shows 18 recordings, not 19.
- The shading in Table S1 does not plainly give the 13 negative cases the text counts.

## Missing for a claim
The connectivity function that Fig. S7 needs (`getLocCon`) is not in the model deposit, so that criterion rebuilds it from the legend.

## End of run

43 turns, 9 minutes, $2.13 at API prices, result: success.
