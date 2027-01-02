# kura-2025 · claims · run 53318473140

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls paper claims | head -50; grep -n "^#" docs/protocol.md; wc paper/*.txt docs/protocol.md claims/fouke-2025.yaml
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cut -c1-6000 paper/10.1117-1.nph.12.3.035010.txt | head -130; cat papers/datasets/kura-2025.yaml; grep -n -A12 "kura-2025" papers/keys.yaml | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cut -c1-9000 paper/10.1117-1.nph.12.3.035010.txt | tail -n +131
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls schemas; grep -ln "^datasets:\|^  datasets:" claims/*.yaml | head; cat tools/claims_check.py | head -80; grep -rlE "openneuro-ds0|fnirs|fNIRS" claims | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
claims/anderson-2025.yaml
claims/arbabi-2023.yaml
claims/aubonnet-2026.yaml
claims/balakrishnan-2025.yaml
claims/bezmaternykh-2021.yaml
claims/bjerke-2021.yaml
claims/carrier-2026.yaml
claims/chowdhury-2020.yaml
claims/costabile-2023.yaml
claims/domhof-2021.yaml
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
[... 85 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1117-1.nph.12.3.035010.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/kura-2025.yaml; grep -n -A12 "kura-2025" papers/keys.yaml | head -30; cat schemas/claims.schema.json; head -60 claims/aubonnet-2026.yaml; pdftotext -layout paper/*SD001.pdf $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; head -c 14000 $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

`pdftotext` is missing, so I'll look for another way to read the supplement.

**Agent calls Bash**

```bash
python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import pdfplumber"; which mutool qpdf gs pdftoppm uv pip; find node_modules -maxdepth 2 -iname "*pdf*" | head; sed -n '/"data"/,$p' schemas/claims.schema.json | head -230
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
          "data": {
            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
            "enum": [
              "dataset",
              "with_labels",
              "with_inputs",
[... 210 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1117-1.nph.12.3.035010.supp-NPh_012_035010_SD001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is complete and readable. Next I'll read the linked code and the archive descriptions.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/andersonjessie/WordColorStroop.git 2>&1 | tail -3; cd WordColorStroop && git log -3 --format='%H %ad %s' && git ls-files | head -80 && wc -c $(git ls-files | grep -iE "\.(py|md|txt|csv)$" | tr '\n' ' ') | tail -30
```

```
489d69758fd04a778b2cf191a650b316b0322f6c Tue Dec 17 17:59:01 2024 -0500 Update README.md
8c4398dad998e74206498f86febdc42d8b505981 Tue Dec 17 17:56:02 2024 -0500 Update README.md
c154f8b83f4f988180ceff679213e9dc56c023fd Tue Dec 17 17:54:40 2024 -0500 Add files via upload
README.md
Word-Color Stroop.psyexp
rows.xlsx
words.xlsx
2448 README.md
Shell cwd was reset to
```

**Agent calls Bash**

```bash
for d in ds006459 ds006460; do curl -s -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "{\"query\":\"{dataset(id:\\\"$d\\\"){name latestSnapshot{tag readme description{Name DatasetDOI}}}}\"}"; echo; done; curl -s -m 30 -o /dev/null -w '%{http_code}\n' https://pmc.ncbi.nlm.nih.gov/articles/PMC12412631/
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/WordColorStroop && cat README.md; grep -nE 'name="(text|nReps|conditionsFile|correctAns|stopVal|startVal|loopType|Code|Begin Routine|Begin Experiment|End Routine|Each Frame|Saved data folder|Data filename|allowedKeys)"|<Routine name|<Loop' "Word-Color Stroop.psyexp" | cut -c1-700 | head -230
cat > $TMPDIR/x.py <<'E'
import zipfile,re,sys
for f in sys.argv[1:]:
    z=zipfile.ZipFile(f); print(f,z.namelist())
    for n in z.namelist():
        if 'sharedStrings' in n or 'sheet1.xml' in n: print(n, re.sub(r'<[^>]+>',' ',z.read(n).decode())[:1500])
E
python3 -I $TMPDIR/x.py rows.xlsx words.xlsx
```

```
# WordColorStroop

### Word Color Stroop
The Word Color Stroop (WCS) paradigm is designed to involve inhibition cognitive behavior, eliciting functional brain activity in the dorsolateral prefrontal cortex. There are many different type of stroop paradigms (such as emotional stroop tasks). This one presents the name of colors (in english) on screen, with the font color often not agreeing with the meaning of the word itself. The task requires the observer's cognitive inhibition processing in order to accurately interact with it. This particular WCS was modified based off work by Jahani, _et al._, and was set up for an experiment using fNIRS to capture brain activity.
`https://doi.org/10.1109/ICBME.2015.7404124`

<img width="166" alt="Image" src="https://github.com/user-attachments/assets/2bb234c9-2e7c-4c03-b49b-b4446a0da2ef" />

<img width="163" alt="Image" src="https://github.com/user-attachments/assets/f1fbf1da-8f81-497f-b66f-d5a5da53950e" />

### Paradigm Setup
**Intro**
Instructions for Easy/Congruent task. 2 practices with feedback (untimed).
Instructions for Difficult/Incongruent task. 2 practices with feedback (untimed).

**Run**
Initial Rest (20s)
18 blocks (9 Easy/Congruent, 9 Difficult/Incongruent) in randomized order

Each block:
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p fig; cd fig; curl -s -m 60 https://pmc.ncbi.nlm.nih.gov/articles/PMC12412631/ -o a.html; ls -l a.html; grep -oE 'https://cdn.ncbi[^" ]+\.(jpg|png|gif)' a.html | sort -u; grep -c "recaptcha" a.html; curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12412631/fullTextXML" | grep -oE 'xlink:href="[^"]+\.(jpg|tif|gif)[^"]*"' | head
```

Result: the fetched text is not kept.

**Agent**

The main figures can be fetched from the article page. I'll read those panels, and decode the trigger codes.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; for u in $(grep -oE 'https://cdn.ncbi[^" ]+g00[1-7]\.jpg' a.html | sort -u); do curl -s -m 60 -O $u; done; ls -l; file *.jpg
cat > $TMPDIR/y.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as ET
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def rd(f):
    z=zipfile.ZipFile(f)
    ss=[''.join(t.text or '' for t in si.iter(N+'t')) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(N+'row'):
        o=[]
        for c in r.iter(N+'c'):
            v=c.find(N+'v'); v=None if v is None else v.text
            o.append(ss[int(v)] if c.get('t')=='s' and v else v)
        yield o
d=sys.argv[1]
for r in rd(d+'/rows.xlsx'): print(r)
for i,r in enumerate(rd(d+'/words.xlsx')): print(i-1,r)
E
python3 -I $TMPDIR/y.py $TMPDIR/code/WordColorStroop | cut -c1-200
```

```
total 1136
-rw-r--r-- 1 runner runner 168969 Jan  2 16:05 NPh-012-035010-g001.jpg
-rw-r--r-- 1 runner runner  81219 Jan  2 16:05 NPh-012-035010-g002.jpg
-rw-r--r-- 1 runner runner 151180 Jan  2 16:05 NPh-012-035010-g003.jpg
-rw-r--r-- 1 runner runner  65749 Jan  2 16:05 NPh-012-035010-g004.jpg
-rw-r--r-- 1 runner runner 127175 Jan  2 16:05 NPh-012-035010-g005.jpg
-rw-r--r-- 1 runner runner 159181 Jan  2 16:05 NPh-012-035010-g006.jpg
-rw-r--r-- 1 runner runner  87692 Jan  2 16:05 NPh-012-035010-g007.jpg
-rw-r--r-- 1 runner runner 306238 Jan  2 16:05 a.html
NPh-012-035010-g001.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 787x372, components 3
NPh-012-035010-g002.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 762x463, components 3
NPh-012-035010-g003.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 787x466, components 3
NPh-012-035010-g004.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 450x450, segment length 16, baseline, precision 8, 785x165, components 1
NPh-012-035010-g005.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 787x315, components 3
NPh-012-035010-g006.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 599x599, segment length 16, baseline, precision 8, 787x414, components 3
NPh-012-035010-g007.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 600x600, segment length 16, baseline, precision 8, 785x270, components 3
['rows', 'jitteredrest', 'marker']
['0:6', '13', '1']
['6:12', '13', '1']
['12:18', '10', '1']
[... 125 more lines not kept]
```

**Agent**

Marker 1 is congruent and marker 2 is incongruent. Now the figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/NPh-012-035010-g003.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/NPh-012-035010-g004.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/NPh-012-035010-g005.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/NPh-012-035010-g006.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/NPh-012-035010-g007.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/NPh-012-035010-g001.jpg"
}
```

Result: no output.

**Agent**

Figure 3 fixes the ROI channels, so I'll read it at higher magnification and check the linked array designs.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "import PIL,numpy,scipy" || (uv venv -q v && uv pip install -q --python v/bin/python pillow numpy scipy h5py); ls v/bin | head -3
curl -sL -m 60 https://openfnirs.org/hardware/ninjacap/ -o nc.html; grep -oiE 'href="[^"]+"' nc.html | grep -iE "stroop|sparse|dense|density|\.zip|\.snirf|\.sd|github|drive|dropbox|HD|frontotemp" | sort -u | head -40; grep -oiE '.{100}(frontotemporal|sparse).{200}' nc.html | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import re
s=open('nc.html',encoding='utf8',errors='ignore').read()
for m in re.finditer(r'drive\.google[^"]+',s):
    t=re.sub(r'<[^>]+>',' ',s[max(0,m.start()-900):m.end()+150]); print(m.group()[:90],'\n  ',re.sub(r'\s+',' ',t)[-330:])
from PIL import Image
im=Image.open('fig/NPh-012-035010-g003.jpg')
im.crop((40,0,470,225)).resize((1720,900),3).save('s.png')
im.crop((80,260,215,390)).resize((1350,1300),3).save('l.png')
im.crop((290,260,425,390)).resize((1350,1300),3).save('r.png')
E
```

```
drive.google.com/file/d/1aT38AfnXrbXJ-Cw8ZvshCUCS0YDV71ZA/view?usp=sharing 
    visit the Hardware Forum to discuss ninjaCap and post any questions you may have. Gallery You can click most images in the first and second column to download the probe.sd and STL files respectively. You also need chinstrap to hold the cap on the head firmly. Please download chinstrap stl file here . <p class="wp-block-paragrap
drive.google.com/file/d/1ig_pqxW_vjiUl3_EWDhziajSFGdbYiXl/view?usp=sharing 
   nd second column to download the probe.sd and STL files respectively. You also need chinstrap to hold the cap on the head firmly. Please download chinstrap stl file here . These are the files for our first whole head probe. <img decoding="async" style="width: 250px;" src="https://openfnirs.org/wp-content/uploads/2023/01/ninjaCap
drive.google.com/file/d/1AerVg77xXQ42qYiXTKUKgWLB3EmRZOZq/view?usp=sharing 
   s respectively. You also need chinstrap to hold the cap on the head firmly. Please download chinstrap stl file here . These are the files for our first whole head probe. <img decoding="async" style="width: 250px;" src="https://openfnirs.org/wp-content/uploads/2023/01/ninjaCap
drive.google.com/file/d/1BYB1b2n5Kw87W7UCwwImYUxFAPHLTnuo/view?usp=sharing 
    head probe designed in 2023. This version also has a neck strap along with a chinstrap. <a href="https://drive.google.com/file/d/1BYB1b2n5Kw87W7UCwwImYUxFAPHLTnuo/view?usp=sharing" data-type="link" data-id="https://drive.google.com/file/d/1BYB1b2n5Kw87W7UCwwImYUxFAPHLTnuo/view?usp=sharing" target="_blank" rel="noreferrer noopen
drive.google.com/file/d/1BYB1b2n5Kw87W7UCwwImYUxFAPHLTnuo/view?usp=sharing 
   inted-11x12.png 11w" sizes="(max-width: 250px) 100vw, 250px" /> Whole head high density design These are the files for our second whole head probe designed in 2023. This version also has a neck strap along with a chinstrap. <img decoding="async" width="250" height="247" class="wp-image-2952" style="width: 250px;" src="https://op
driv
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('fig/NPh-012-035010-g003.jpg').convert('L')).astype(int)
m=a<60; m=nd.binary_erosion(m,iterations=3)
l,n=nd.label(m)
for i,(y,x) in enumerate(nd.center_of_mass(m,l,range(1,n+1))):
    if x<470: print(round(x,1),round(y,1),int((l==i+1).sum()))
E
```

```
347.6 68.0 88
133.5 69.7 88
381.7 76.7 88
99.4 80.9 89
320.1 95.6 86
162.7 96.4 87
133.8 99.7 85
350.3 101.3 86
384.4 109.9 87
99.6 111.0 88
134.3 130.2 85
350.8 132.8 85
123.5 282.5 22
132.7 283.6 23
359.2 288.1 21
374.8 290.1 21
125.4 297.0 21
370.4 301.3 19
145.4 303.4 17
342.9 304.6 19
[... 43 more lines not kept]
```

**Agent**

Every HD dot is resolved (25 per side). I'll match their positions to the linked probe design files so the channels can be named.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl; for p in hd:1F0vQf_MK_7yrrecGvBcyfDhw11jHPeae sp:1DgbyJNWnO_XuuJsfOEXEJ9clUhxYkphH; do curl -sL -m 90 "https://drive.google.com/uc?export=download&id=${p#*:}" -o dl/${p%%:*}.bin -D - | grep -i "content-disp"; done; ls -l dl; file dl/*
cat > r.py <<'E'
import sys,numpy as np,scipy.io as sio
for f in sys.argv[1:]:
    try:
        d=sio.loadmat(f,squeeze_me=True,struct_as_record=False)
        for k,v in d.items():
            if k[:2]!='__':
                print(f,k,getattr(v,'_fieldnames',type(v)))
                for n in getattr(v,'_fieldnames',[]):
                    x=getattr(v,n); print('  ',n,getattr(x,'shape',x) if not hasattr(x,'_fieldnames') else x._fieldnames)
    except Exception as e: print(f,e)
E
v/bin/python -I r.py dl/hd.bin dl/sp.bin
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > m.py <<'E'
import numpy as np,scipy.io as sio
from PIL import Image
from scipy import ndimage as nd
from scipy.optimize import linear_sum_assignment as lsa
a=np.array(Image.open('fig/NPh-012-035010-g003.jpg').convert('L')).astype(int)
l,n=nd.label(nd.binary_erosion(a<60,iterations=3))
c=np.array([(x,y) for y,x in nd.center_of_mass(l>0,l,range(1,n+1))])
sets={'sp':c[(c[:,1]<220)&(c[:,0]<470)],'hd':c[(c[:,1]>260)&(c[:,0]<470)]}
lab={'hd':dict(S23=(136,271),S22=(200,245),S21=(292,242),S20=(364,276),S25=(61,390),S17=(93,435),S8=(137,419),S7=(157,373),S16=(110,377),S13=(253,263),S4=(264,316),S1=(361,427),S9=(398,441),S18=(441,401),S10=(391,381),S2=(337,374),S19=(407,330),D54=(249,238),D9=(136,445),D1=(354,450),D51=(428,366),D50=(439,425),D5=(246,313),D58=(54,427)),
'sp':dict(S16=(90,101),D15=(122,60),S10=(157,79),D4=(179,112),S5=(154,139),D10=(123,119),S15=(182,23),D14=(239,13),S14=(299,16),D13=(371,55),S13=(406,95),D12=(436,156),S12=(443,215),S17=(57,205),S6=(130,215),D11=(93,211),S1=(360,218),S2=(337,142),D7=(371,121),D2=(314,112),S8=(338,79),D3=(246,86))}
for k in ['sp','hd']:
    d=sio.loadmat(f'dl/{k}.bin',squeeze_me=True,struct_as_record=False)['SD']
    S,D,S3,D3=d.SrcPos2D,d.DetPos2D,d.SrcPos3D,d.DetPos3D
    p=lambda s:(S if s[0]=='S' else D)[int(s[1:])-1]
    P=np.array([p(s) for s in lab[k]]);Q=np.array(list(lab[k].values()),float)
    f=lambda X:np.c_[np.ones(len(X)),X,X**2,X[:,:1]*X[:,1:]] if 0 else np.c_[np.ones(len(X)),X]
    W=np.linalg.lstsq(f(P),Q,rcond=None)[0]
    print(k,'label fit residual px max',np.abs(f(P)@W-Q).max())
    M=d.MeasList; M=M[M[:,3]==1][:,:2].astype(int)
    dist=np.linalg.norm(S3[M[:,0]-1]-D3[M[:,1]-1],axis=1)
    print('channels',len(M),'dist hist',np.histogram(dist,[0,12,25,45])[0])
    mid=f((S[M[:,0]-1]+D[M[:,1]-1])/2)@W
    L=dist>12; M,mid,dist=M[L],mid[L],dist[L]
    for it in range(4):
        C=np.linalg.norm(sets[k][:,None]-mid[None],axis=2); i,j=lsa(C)
        W2=np.linalg.lstsq(np.c_[np.ones(len(j)),mid[j]],sets[k][i],rcond=None)[0]; mid=np.c_[np.ones(len(mid)),mid]@W2
    C=np.linalg.norm(sets[k][:,None]-mid[None],axis=2); i,j=lsa(C)
    s2=[np.sort(C[q])[1] for q in range(len(C))]
    print('dots',len(C),'match residual max',C[i,j].max().round(2),'min 2nd-best',min(s2).__round__(2))
    for side,t in (('L',sets[k][i,0]<250),('R',sets[k][i,0]>250)):
        for nm,g in (('short',dist[j]<25),('long',dist[j]>=25)):
            q=sorted(map(tuple,M[j[t&g]])); print(side,nm,len(q),', '.join(f'S{x}-D{y}' for x,y in q))
E
v/bin/python -I m.py
```

```
sp label fit residual px max 11.795415694642315
channels 60 dist hist [ 8  4 48]
dots 12 match residual max 6.51 min 2nd-best 24.15
L short 0 
L long 6 S5-D10, S10-D4, S10-D10, S10-D15, S16-D10, S16-D15
R short 0 
R long 6 S2-D7, S8-D2, S8-D7, S8-D13, S13-D7, S13-D13
hd label fit residual px max 12.250438037244066
channels 214 dist hist [  8 112  94]
dots 50 match residual max 8.14 min 2nd-best 6.42
L short 11 S6-D21, S15-D21, S15-D22, S15-D31, S15-D32, S15-D45, S15-D46, S23-D45, S23-D56, S24-D46, S24-D56
L long 14 S6-D22, S6-D31, S7-D21, S7-D32, S15-D7, S15-D20, S15-D23, S15-D44, S15-D47, S15-D56, S16-D46, S23-D46, S24-D32, S24-D45
R short 12 S3-D3, S3-D15, S11-D13, S11-D14, S11-D27, S11-D28, S11-D37, S11-D38, S19-D37, S19-D52, S20-D38, S20-D52
R long 13 S2-D14, S2-D27, S3-D28, S10-D37, S11-D3, S11-D12, S11-D15, S11-D36, S11-D39, S11-D52, S19-D27, S19-D38, S20-D37
Shell cwd was reset to
```

**Agent**

The left ROI matches the paper's 11 + 14 exactly. The right is one channel off, so I'll check it with a local warp and the left-right mirror.

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> m.py <<'E'
print('--- refine hd')
dots=sets['hd']; raw=(S[M[:,0]-1]+D[M[:,1]-1])/2
def q(X):
    X=(X-raw.mean(0))/raw.std(0); return np.c_[np.ones(len(X)),X,X**2,X[:,:1]*X[:,1:],X**3]
# start from the confident left-side matches and their mirrors, then each side on its own affine
for side,t in (('L',dots[:,0]<250),('R',dots[:,0]>250)):
    dd=dots[t]; C=np.linalg.norm(dd[:,None]-mid[None],axis=2); i,j=lsa(C)
    for it in range(30):
        W=np.linalg.lstsq(np.c_[np.ones(len(j)),raw[j]],dd[i],rcond=None)[0]
        pr=np.c_[np.ones(len(raw)),raw]@W; C=np.linalg.norm(dd[:,None]-pr[None],axis=2); i,j=lsa(C)
    s2=[np.sort(np.delete(C[a],b))[0] for a,b in zip(i,j)]
    print(side,'max resid',C[i,j].max().round(2),'min runner-up',min(s2).__round__(2))
    for nm,g in (('19',dist[j]<25),('33',dist[j]>=25)):
        z=sorted(map(tuple,M[j[g]])); print(side,nm,len(z),', '.join(f'S{x}-D{y}' for x,y in z))
# mirror of left set: optode pairs by 2D reflection
SL=np.array(S);DL=np.array(D); 
R=lambda X:np.c_[-X[:,0],X[:,1]] 
cx=0
for X in (S,D):
    for ax in (0,1):
        Y=X.copy(); Y[:,ax]=-(Y[:,ax]-X[:,ax].mean())+X[:,ax].mean()
        r=np.linalg.norm(Y[:,None]-X[None],axis=2); print('axis',ax,'mirror fit median',np.median(r.min(1)).round(2), {a+1:int(r[a].argmin())+1 for a in range(len(X))} if np.median(r.min(1))<8 else '')
E
v/bin/python -I m.py | sed -n '/refine/,$p'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r.png"
}
```

```
--- refine hd
L max resid 4.43 min runner-up 9.97
L 19 11 S6-D21, S15-D21, S15-D22, S15-D31, S15-D32, S15-D45, S15-D46, S23-D45, S23-D56, S24-D46, S24-D56
L 33 14 S6-D22, S6-D31, S7-D21, S7-D32, S15-D7, S15-D20, S15-D23, S15-D44, S15-D47, S15-D56, S16-D46, S23-D46, S24-D32, S24-D45
R max resid 2.89 min runner-up 9.68
R 19 11 S3-D14, S11-D13, S11-D14, S11-D27, S11-D28, S11-D37, S11-D38, S19-D37, S19-D52, S20-D38, S20-D52
R 33 14 S2-D14, S2-D27, S3-D13, S3-D28, S10-D37, S11-D3, S11-D12, S11-D15, S11-D36, S11-D39, S11-D52, S19-D27, S19-D38, S20-D37
axis 0 mirror fit median 0.02 {1: 8, 2: 7, 3: 6, 4: 5, 5: 4, 6: 3, 7: 2, 8: 1, 9: 17, 10: 16, 11: 15, 12: 14, 13: 13, 14: 12, 15: 11, 16: 10, 17: 9, 18: 25, 19: 24, 20: 23, 21: 22, 22: 21, 23: 20, 24: 19, 25: 18}
axis 1 mirror fit median 0.12 {1: 20, 2: 11, 3: 3, 4: 4, 5: 5, 6: 6, 7: 15, 8: 23, 9: 20, 10: 19, 11: 2, 12: 2, 13: 5, 14: 7, 15: 15, 16: 24, 17: 23, 18: 19, 19: 10, 20: 1, 21: 1, 22: 8, 23: 8, 24: 24, 25: 24}
axis 0 mirror fit median 0.02 {1: 9, 2: 8, 3: 7, 4: 6, 5: 5, 6: 4, 7: 3, 8: 2, 9: 1, 10: 25, 11: 24, 12: 23, 13: 22, 14: 21, 15: 20, 16: 19, 17: 18, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 33, 27: 32, 28: 31, 29: 30, 30: 29, 31: 28, 32: 27, 33: 26, 34: 49, 35: 48, 36: 47, 37: 46, 38: 45, 39: 44, 40: 43, 41: 42, 42: 41, 43: 40, 44: 39, 45: 38, 46: 37, 47: 36, 48: 35, 49: 34, 50: 58, 51: 57, 52: 56, 53: 55, 54: 54, 55: 53, 56: 52, 57: 51, 58: 50, 59: 8, 60: 6, 61: 5, 62: 3, 63: 46, 64: 43, 65: 38, 66: 35}
axis 1 mirror fit median 0.1 {1: 53, 2: 38, 3: 14, 4: 60, 5: 61, 6: 6, 7: 21, 8: 65, 9: 65, 10: 52, 11: 52, 12: 38, 13: 13, 14: 3, 15: 3, 16: 60, 17: 60, 18: 61, 19: 7, 20: 7, 21: 7, 22: 21, 23: 45, 24: 65, 25: 65, 26: 52, 27: 37, 28: 3, 29: 60, 30: 62, 31: 62, 32: 46, 33: 65, 34: 52, 35: 63, 36: 63, 37: 27, 38: 12, 39: 2, 40: 59, 41: 60, 42: 62, 43: 62, 44: 62, 45: 23, 46: 32, 47: 46, 48: 56, 49: 56, 50: 63, 51: 63, 52: 11, 53: 59, 54: 62, 55: 8, 56: 23, 57: 57, 58: 56, 59: 39, 60: 
[... 1 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -c "
from PIL import Image
im=Image.open('fig/NPh-012-035010-g004.jpg'); im.resize((im.width*2+400,im.height*3),3).save('f4.png')"
sed -n 980,1000p "code/WordColorStroop/Word-Color Stroop.psyexp"
curl -s https://api.github.com/repos/BUNPC/Homer3/commits/master | grep -m1 '"sha"'
for f in hmrR_PruneChannels hmrR_GLM hmrR_MotionCorrectSplineSG hmrR_OD2Conc; do curl -s -m 30 -o h_$f.m https://raw.githubusercontent.com/BUNPC/Homer3/master/FuncRegistry/UserFunctions/$f.m; wc -c h_$f.m; done
sed -n 1,140p h_hmrR_PruneChannels.m; sed -n 1,110p h_hmrR_GLM.m; sed -n 1,75p h_hmrR_OD2Conc.m; sed -n 1,45p h_hmrR_MotionCorrectSplineSG.m
```

**Agent calls Bash**

```bash
sed -n 80,200p tools/claims_check.py; grep -n "yblk\|yresid\|nTrials\|ynew" $TMPDIR/h_hmrR_GLM.m | head -30
```

Result: the fetched text is not kept.

```
texts = [t for p in paper_paths for t in flattenings(p.read_text(encoding="utf-8", errors="replace"))]
    problems = 0
    for err in schema("claims").iter_errors(_plain(doc)):
        print("SCHEMA", "/".join(str(x) for x in err.path) or "(top level)", err.message)
        problems += 1
    quotes = values = 0
    for c in doc.get("claims", []):
        if c.get("quote"):
            quotes += 1
            if not quote_found(c["quote"], texts):
                print("QUOTE NOT FOUND", c["id"])
                problems += 1
        for s in c.get("statistics", []):
            for v in [s.get("p")] + ([s["ci"]["low"], s["ci"]["high"]] if "ci" in s else []):
                if v is None:
                    continue
                values += 1
                if not any(f in t for f in printed_forms(v) for t in texts):
                    print("VALUE NOT FOUND (confirm by reading)", c["id"], v)
                    problems += 1
[... 43 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f4.png"
}
```

Result: no output.

**Agent**

I have everything the claims need, so I'm writing the file.

**Agent calls Bash**

```bash
cat > claims/kura-2025.yaml <<'EOF'
# Claims for "High-density multidistance fNIRS enhances detection of brain activity during a
# word-color Stroop task" (Neurophotonics 12(3), 035010, 2025), doi:10.1117/1.nph.12.3.035010,
# tested on OPENNEURO:ds006459 (Sparse array) and OPENNEURO:ds006460 (HD array).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The article as served by PubMed Central (PMC12412631, JATS flattened to text), with its
# Methods, and the whole supplement (SD001, PDF; Figures S1 to S12, Tables S1 and S2). Main Figures 1
# and 3 to 7 were read as images from the same PMC article, because the text holds only their
# legends; the numbers of Figure 4 are in the image alone.
#
# CODE AND DESIGNS READ.
# - github.com/andersonjessie/WordColorStroop at commit 489d697 (the PsychoPy task, no analysis).
#   Its rows.xlsx sends marker 1 at the onset of a congruent (easy) block and marker 2 at the onset
#   of an incongruent (difficult) block, 9 of each. Rows of words.xlsx are drawn per block. The
#   response component stores the last key pressed in the 3 s of a trial and scores it against the
#   correct arrow.
# - The array designs at openfnirs.org/hardware/ninjacap (Full_SD_Frontotemporal_anchoredTpZ_Ozmark.SD
#   and Full_HD_Frontotemporal_FpZ_Oz.SD), 17 sources, 24 detectors, 60 channels and 25 sources, 66
#   detectors, 214 channels, as the Methods say.
# - The paper links no analysis code. It names functions of Homer3 (github.com/BUNPC/Homer3, read at
#   commit a2bdfcf); their help text is cited below where it defines a parameter the Methods name.
#   The Homer3 version used is not stated.
# The datasets were known by title only. No data file was looked at.
#
# DATA THE PAPER USED. 23 healthy adults recruited, 17 analysed (8 female, 9 male, mean age 25.8 SD
# 4.3). Each did the same task twice in one session, once with each array, in random order. Sparse
# array, 52 channels of 30 mm and 8 short ones of 8 mm, 24.4 Hz. HD array, 112 channels of 19 mm, 94
# of 33 mm and 8 short ones of 8 mm, 17.5 Hz. NIRSport2, 760 and 850 nm. One run per array of about
# 11 min, with 20 s of rest, then 18 blocks of 18 s (9 congruent, 9 incongruent, random order; 6
# trials of 3 s each) separated by 10 to 15 s. Accuracy and response time for 16 of the 17. Sparse
# data are in ds006459 and HD data in ds006460, so every comparison of arrays needs both, paired by
# subject.
#
# SHARED METHOD, cited in the criteria by number.
# M1 Pruning (Data Pre-Processing). hmrPruneChannels. A channel is removed when its raw mean is below
#    0.001 or its SNR (raw mean over raw SD, per wavelength) is below 5. In Homer3 a channel that
#    fails at one wavelength is removed at both.
# M2 Preprocessing (same section). Intensity to OD; SplineSG motion correction (p = 0.99, 10 s
#    frame); low-pass at 0.5 Hz; OD to HbO and HbR by the Beer-Lambert law. Concentrations are
#    reported in uM mm, which is the unit hmrR_OD2Conc gives for a partial pathlength factor of 1 (no
#    division by channel length), so that factor is used.
# M3 Manual rejection of blocks with slow motion artifacts (same section); see O1.
# M4 GLM (same section). hmrR_GLM, -2 to 23 s, ordinary least squares, consecutive Gaussians of 1 s
#    width and step, for each long channel the 8 mm channel of greatest correlation as regressor,
#    polynomial drift of order 3.
# M5 Block values (Array comparison statistics). Per subject, array, condition, chromophore, channel
#    and block, the mean from 7 to 18 s after block onset minus the mean from -2 to 0 s. The subject's
#    value is the mean over blocks; the subject's t-statistic is that mean over its standard error
#    across blocks.
# M6 Channel ROIs (Region of interest; Figure 3, left panels, black dots at channel midpoints). 6
#    sparse channels, and 11 of 19 mm and 14 of 33 mm in HD, per side. The reader named the dots by
#    fitting their positions to the midpoints of the channels of the linked .SD designs; the fit gives
#    the stated numbers on each side, and the two sides are mirror images.
#    Sparse left S5-D10 S10-D4 S10-D10 S10-D15 S16-D10 S16-D15
#    Sparse right S2-D7 S8-D2 S8-D7 S8-D13 S13-D7 S13-D13
#    HD left 19 mm S6-D21 S15-D21 S15-D22 S15-D31 S15-D32 S15-D45 S15-D46 S23-D45 S23-D56 S24-D46
#      S24-D56
#    HD left 33 mm S6-D22 S6-D31 S7-D21 S7-D32 S15-D7 S15-D20 S15-D23 S15-D44 S15-D47 S15-D56 S16-D46
#      S23-D46 S24-D32 S24-D45
#    HD right 19 mm S3-D14 S11-D13 S11-D14 S11-D27 S11-D28 S11-D37 S11-D38 S19-D37 S19-D52 S20-D38
#      S20-D52
#    HD right 33 mm S2-D14 S2-D27 S3-D13 S3-D28 S10-D37 S11-D3 S11-D12 S11-D15 S11-D36 S11-D39
#      S11-D52 S19-D27 S19-D38 S20-D37
#    The numbering must be checked against the datasets' own probes; the dots of Figure 3 decide.
# M7 Selected channel (Array comparison statistics). Per subject, array, condition and ROI, the
#    unpruned ROI channel of highest t for HbO, and of lowest t for HbR. The concentration of that
#    channel enters the group mean and the tests.
# M8 Test (same section; Figure 7 legend). Two-tailed paired Student's t-test over the 17 subjects, on
#    the selected concentrations, between arrays or between conditions. Alpha 0.05 (legend), with no
#    correction for multiple comparisons mentioned.
# M9 Group maps (same section). Per channel or vertex, the mean and standard error over subjects of
#    their block averages, and t as their ratio, over the subjects whose channel was not pruned.
#    Channel maps are masked by a cluster-based permutation test (Functional Activation; radius 33 mm,
#    alpha 0.05, 5000 permutations, one per array and condition). Image maps are masked at |t| below
#    2.12 (Figure 6 legend; n = 17, two-tailed 0.05), uncorrected.
# M10 Images (Image Reconstruction; Array comparison statistics). Sensitivity matrix A by Monte Carlo
#    (MCXLAB through AtlasViewer, 1e7 photons per optode) on the Colin27 head, for the brain and scalp
#    surfaces. The peak minus baseline value of each block (M5), converted back to OD, is
#    reconstructed with equations 3 to 7, alpha_spatial = 0.001 and alpha_meas = 0.001. The subject's
#    vertex t-statistic is over blocks, as in M5.
# M11 Image ROIs (Region of interest). Vertices whose sensitivity to the HD ROI channels is above
#    0.01; of these, per side, the ones above the ROI's mean sensitivity. The same vertices serve both
#    arrays. The subject's value is the mean over the 25 ROI vertices of highest t for HbO, and of
#    lowest t for HbR (Figures S6 and S7 say 25 per ROI).
# The head atlas and forward model of M10 are outside data (Colin27, distributed with AtlasViewer), so
# claims in image space are `data: with_inputs`.
#
# OPEN DETAILS, which no source fixes, with the readings the text allows. An attempt runs each that
# could change an outcome and records it as a deviation.
# O1 Which blocks were rejected by eye. No list is given. Readings (a) the rejections recorded in the
#    datasets, if they hold any; (b) no rejection. Nothing in the paper lets (a) be rebuilt by rule.
# O2 The time course that gives one value per block. The GLM of M4 returns one HRF per condition, and
#    M5 needs one per block. Readings (a) blocks cut from the GLM's output with drift and short-channel
#    terms removed (ynew of hmrR_GLM, "the model of the HRF with the residual"); (b) blocks cut from
#    the preprocessed concentration of M2, with no short-channel regression ("the processed
#    concentration timeseries data"); (c) a GLM with a separate HRF for each block. (a) is the one
#    that agrees best with the Methods, which apply the regression to every long channel.
# O3 The upper limit of raw signal and the range of channel length in hmrPruneChannels are not stated.
#    None is applied, as the Methods name only the two lower limits.
# O4 The SNR of an array (Figure 4). Which wavelengths, and which channels. Readings (a) the mean of
#    both wavelengths or (b) each wavelength alone; over unpruned channels ("nonpruned channels",
#    Discussion, Signal Quality), (i) with the 8 mm channels ("all length HD channels") or (ii)
#    without them.
# O5 Cluster permutation test. The cluster-forming threshold, the cluster statistic, the null and the
#    distance are not stated. Readings, two-tailed p < 0.05 to form clusters and random sign flips of
#    subjects, with the statistic as (a) cluster size or (b) summed t; neighbours are channels whose
#    midpoints lie within 33 mm in the 3D probe. Positive and negative clusters apart.
# O6 Images. Whether the 8 mm channels enter the reconstruction, how a subject's pruned channels are
#    treated, and the wavelength of the sensitivity used in M11. Readings (a) long channels only or (b)
#    all channels; pruned channels dropped from A and y; sensitivity (i) at 760 or 850 nm or (ii)
#    their mean.
# O7 Performance. Whether a trial without a response counts as an error, and whether response times
#    are over all answered trials or correct ones. Readings (a) missed trials are errors or (b) are
#    left out; times over (i) all answered trials or (ii) correct trials. Which subject is the 17th,
#    without performance data, is not stated.
# O8 "Medial" in the activation maps has no stated limits. It is read as the channels outside the ROIs
#    labelled Anterior PFC or dlPFC (dorsal) in Figure 1, and, in images, the cortex under them.
#
# TOLERANCES. Table S1 and S2 give standard errors, used as they are. Table 1 and Figure 4 give the SD
# across subjects, which is not the uncertainty of a mean, so the tolerance is that SD over the square
# root of n (17, or 16 for performance). Counts of subjects have a tolerance of one subject.
#
# INCONSISTENCIES IN THE PAPER. (1) Figure S9 marks sparse against HD as significant for incongruent
# right HbO; Tables S1 and S2 (p = 0.660) and Figure 7 do not. (2) Right congruent HbR in images is
# p = 0.001 in the Results and p <= 0.001 in Table S1. (3) The first paragraph of Functional Activation
# gives medial deactivation in HD for both conditions; the Discussion says that it is absent in channel
# space for the congruent one, as Figure 5 shows. (4) The Discussion says the difference between
# conditions is larger on the left (Figure 7), which Table S1 does not bear out for sparse images.
#
# Not made into claims, because no result is shown for them: the reconstruction with spatial basis
# functions (Discussion) and the anecdotal remarks on hair and skin.
schema_version: 2
paper: doi:10.1117/1.nph.12.3.035010
claims:
- id: fig4-snr-arrays-similar
  statement: The raw-signal SNR of the channels does not differ significantly between the sparse array
    (54.9) and the HD array (51.6, channels of all lengths).
  source: Results, Data Quality and Retention, paragraph 1; Figure 4, column SNR
  quote: By two-tailed paired Student’s t -test, there was no significant difference between the SNR of
    the sparse array channels and the SNR of the HD Array channels ( p = 0.364 )
  statistics:
  - test: two-tailed paired Student's t-test
    p: 0.364
    n: 17 subjects
  expected:
  - quantity: mean SNR over subjects, sparse
    value: 54.9
    tolerance: 4.12
  - quantity: mean SNR over subjects, HD, all lengths
    value: 51.6
    tolerance: 3.86
  criterion: A claim of absence, judged on the paper's test. SNR per channel as in M1, averaged over the
    unpruned channels of each subject and array; two-tailed paired t-test over subjects at 0.05.
    Reproduced when the test is not significant, not reproduced when it is. The readings of O4 are all
    shown; the one whose group means match the expected values is the paper's, and the test under it
    decides. If none matches, unpruned channels of all lengths with both wavelengths averaged decide.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig4-snr-19mm-higher
  statement: In the HD array, unpruned 19 mm channels have a significantly higher raw-signal SNR (57.3)
    than unpruned 33 mm channels (40.9).
  source: Discussion, Channel and Image Statistics Array Comparison, paragraph 2; Figure 4, column SNR
  quote: the average raw signal SNR of un-pruned 19 mm channels ( 57.3 ± 18.6 ) was significantly higher
    than that of the un-pruned 33 mm channels ( 40.9 ± 13.5 )
  statistics:
  - test: two-tailed paired t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  expected:
  - quantity: mean SNR over subjects, HD 19 mm
    value: 57.3
    tolerance: 4.51
  - quantity: mean SNR over subjects, HD 33 mm
    value: 40.9
    tolerance: 3.27
  criterion: SNR and pruning as in M1, averaged per subject over the unpruned channels of each length;
    two-tailed paired t-test over subjects (Figure 4 legend, three asterisks, p <= 0.001). Reproduced
    when 19 mm is higher with p <= 0.05 and both means are within tolerance under one reading of the
    wavelengths in O4; partially reproduced when the test holds and a mean does not.
  datasets:
  - openneuro-ds006460
- id: fig4-hd-more-channels-pruned
  statement: Significantly more channels are pruned from the HD array (17.9 of 214, 8.4%) than from the
    sparse array (0.4 of 60, 0.6%), in number and in percentage.
  source: Results, Data Quality and Retention, paragraph 1; Figure 4, columns Ch Pruned, total
  quote: There was, however, a significant difference in the number and percentage of channels pruned
    from each cap ( p ≤ 0.001 for both) ... The number of channels kept (pruned) in the analysis were, on
    average, 196.1 ± 9.4 ( 17.9 ± 9.4 ) HD channels and 59.6 ± 0.9 ( 0.4 ± 0.9 ) sparse channels across
    the entire array
  statistics:
  - about: number of channels pruned
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  - about: percentage of channels pruned
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  expected:
  - quantity: mean number of channels pruned, HD
    value: 17.9
    tolerance: 2.28
  - quantity: mean number of channels pruned, sparse
    value: 0.4
    tolerance: 0.22
  - quantity: mean percentage of channels pruned, HD
    value: 8.4
    tolerance: 1.07
    unit: "%"
  - quantity: mean percentage of channels pruned, sparse
    value: 0.6
    tolerance: 0.34
    unit: "%"
  criterion: Pruning as in M1 over all channels, short ones included (kept and pruned add up to 214 and
    60); paired t-tests over subjects. Reproduced when HD is higher in number and percentage with
    p <= 0.05 and the means are within tolerance; partially reproduced when the tests hold and a mean
    is outside.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig4-hd-more-roi-channels-pruned
  statement: Within the dlPFC ROIs, too, significantly more channels are pruned from HD than from sparse,
    leaving on average 48.3 of 50 HD channels and 12.0 of 12 sparse channels.
  source: Results, Data Quality and Retention, paragraph 1; Figure 4, columns Ch Pruned, ROI
  quote: The differences were also significant when looking specifically within the ROIs ( p ≤ 0.001 for
    both) ... within our ROIs there were on average 48.3 ± 1.6 HD channels and 12.0 ± 0.1 sparse channels
    included in the analysis
  statistics:
  - about: number of ROI channels pruned
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  - about: percentage of ROI channels pruned
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  expected:
  - quantity: mean number of ROI channels kept, HD
    value: 48.3
    tolerance: 0.39
  - quantity: mean number of ROI channels kept, sparse (tolerance is the rounding of the printed value)
    value: 12.0
    tolerance: 0.05
  criterion: Pruning as in M1, over the ROI channels of both sides (M6). Paired t-tests over subjects on
    the number and the percentage pruned. Reproduced when both are higher for HD with p <= 0.05 and the
    means are within tolerance; partially reproduced when the tests hold and a mean is outside.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: figs12-hd-pruned-superior
  statement: The channels pruned from the HD array lie mainly in the superior part of the array.
  source: Discussion, Signal Quality and Data Collection, paragraph 1; Figure S12
  quote: The HD pruned channels were mainly located in the superior portions of the array so we conclude
    the increased proportion of pruned channels from the HD array was due to presence of hair
  criterion: Pruning as in M1. The paper judges this by eye from the maps of pruned channels in Figure S12
    and sets no limit for superior. Readings, by the height of the channel's midpoint in the 3D probe,
    (a) the upper half of all HD channels, or (b) the channels with an optode in the top row of
    sources or above it (the inner arc of Figure S12). Reproduced when, under one reading, more than
    half of all pruned channels, pooled over subjects, are superior and superior channels are pruned
    at a higher rate than the others. The cause (hair) is an inference and is not tested.
  depends_on:
  - fig4-hd-more-channels-pruned
  datasets:
  - openneuro-ds006460
- id: blocks-available-arrays-similar
  statement: The number of blocks available for a condition does not differ significantly between the
    arrays.
  source: Results, Data Quality and Retention, paragraph 1
  quote: There was no significant difference between the number of blocks available for a given WCS task
    when the subject wore the sparse array versus when they wore the HD array ( p = 0.361 for
    incongruent, p = 0.206 for congruent by two-tailed paired Student’s t -test)
  statistics:
  - about: incongruent blocks, sparse against HD
    test: two-tailed paired Student's t-test
    p: 0.361
    n: 17 subjects
  - about: congruent blocks, sparse against HD
    test: two-tailed paired Student's t-test
    p: 0.206
    n: 17 subjects
  criterion: A claim of absence, judged on the paper's test at 0.05. Blocks available are those left after
    manual rejection (M3), so the claim can be tested only on a record of the rejected blocks (O1,
    reading a); without rejection every count is 9 and the test is empty. Reproduced when neither test is
    significant.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: blocks-available-conditions-similar
  statement: The number of blocks available with a given array does not differ significantly between the
    incongruent and the congruent task.
  source: Results, Data Quality and Retention, paragraph 1
  quote: There was also no significant difference between the number of blocks available when wearing a
    given array for the incongruent versus congruent task ( p = 0.311 for the sparse array, p = 0.361 for
    the HD array via two-tailed paired Student’s t -test)
  statistics:
  - about: sparse, incongruent against congruent
    test: two-tailed paired Student's t-test
    p: 0.311
    n: 17 subjects
  - about: HD, incongruent against congruent
    test: two-tailed paired Student's t-test
    p: 0.361
    n: 17 subjects
  criterion: A claim of absence, judged as blocks-available-arrays-similar is, on the record of rejected
    blocks (O1, reading a), with the paper's paired t-test at 0.05 within each array. Reproduced when
    neither test is significant.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: table1-performance-arrays-similar
  statement: Accuracy and response time do not differ significantly between the arrays, in either
    condition.
  source: Results, Performance Metrics, paragraph 1; Table 1
  quote: Between arrays, there was no significant difference in the accuracy or RT ( p = 0.545 for
    congruent accuracy, p = 0.937 for incongruent accuracy, p = 0.398 for congruent RT, p = 0.990 for
    incongruent RT, two-tailed paired Student’s t -test)
  statistics:
  - about: congruent accuracy
    test: two-tailed paired Student's t-test
    p: 0.545
    n: 16 subjects
  - about: incongruent accuracy
    test: two-tailed paired Student's t-test
    p: 0.937
    n: 16 subjects
  - about: congruent response time
    test: two-tailed paired Student's t-test
    p: 0.398
    n: 16 subjects
  - about: incongruent response time
    test: two-tailed paired Student's t-test
    p: 0.99
    n: 16 subjects
  criterion: A claim of absence, judged on the paper's test at 0.05. Each subject's mean over trials per
    array and condition (Table 1 legend), paired t-tests between arrays over the subjects with
    performance data. Reproduced when none of the four is significant. The readings of O7 are all shown;
    the one whose group means match Table 1 (table1-accuracy-conditions-similar,
    table1-rt-slower-incongruent) decides.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: table1-accuracy-conditions-similar
  statement: Accuracy does not differ significantly between the congruent and the incongruent task, with
    either array (sparse 97.8 against 86.8%, HD 97.1 against 87.2%).
  source: Results, Performance Metrics, paragraph 1; Table 1
  quote: Accuracy did not significantly differ between congruent and incongruent tasks ( p = 0.051 for
    sparse array, p = 0.069 for HD array)
  statistics:
  - about: sparse
    test: two-tailed paired Student's t-test
    p: 0.051
    n: 16 subjects
  - about: HD
    test: two-tailed paired Student's t-test
    p: 0.069
    n: 16 subjects
  expected:
  - quantity: accuracy, congruent, sparse
    value: 97.8
    tolerance: 1.18
    unit: "%"
  - quantity: accuracy, incongruent, sparse
    value: 86.8
    tolerance: 5.48
    unit: "%"
  - quantity: accuracy, congruent, HD
    value: 97.1
    tolerance: 2.08
    unit: "%"
  - quantity: accuracy, incongruent, HD
    value: 87.2
    tolerance: 4.63
    unit: "%"
  criterion: A claim of absence, judged on the paper's test at 0.05. Accuracy is each subject's share of
    correct trials (54 per condition and array). Reproduced when neither paired t-test between conditions
    is significant. Missed trials as errors or left out (O7) are both shown; the reading whose four means
    match Table 1 decides, and missed trials as errors when both or neither match, since the task code
    scores every trial against an arrow key. Both p-values are close to 0.05, so their values are given.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: table1-rt-slower-incongruent
  statement: Responses are significantly slower in the incongruent than in the congruent task with both
    arrays (sparse 1.57 against 1.05 s, HD 1.57 against 1.08 s).
  source: Results, Performance Metrics, paragraph 1; Table 1
  quote: Response times differed significantly between the conditions, with slower responses in the
    incongruent task ( p ≤ 0.001 for both arrays’ RT, two-tailed paired Student’s t -test)
  statistics:
  - about: sparse
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 16 subjects
  - about: HD
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 16 subjects
  expected:
  - quantity: response time, congruent, sparse
    value: 1.05
    tolerance: 0.068
    unit: s
  - quantity: response time, incongruent, sparse
    value: 1.57
    tolerance: 0.06
    unit: s
  - quantity: response time, congruent, HD
    value: 1.08
    tolerance: 0.063
    unit: s
  - quantity: response time, incongruent, HD
    value: 1.57
    tolerance: 0.048
    unit: s
  criterion: Each subject's mean response time over trials per array and condition (Table 1 legend), over
    all answered trials or correct trials only (O7). Reproduced when, under one reading, both paired
    t-tests give p <= 0.05 with incongruent slower and the four means are within tolerance; partially
    reproduced when the tests hold and a mean is outside.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: subjects-per-channel
  statement: After pruning, a channel's group data come from 15.6 subjects on average in the HD array and
    16.9 in the sparse array.
  source: Results, Functional Activation, paragraph 1
  quote: On average, HD channels’ group data had 15.6 ± 2.4 subjects per channel, and sparse channels’
    group data had 16.9 ± 0.4 subjects per channel
  expected:
  - quantity: mean subjects per channel, HD (tolerance is the printed SD over the square root of 206
      channels, widened to half the smallest step that matters, 0.2)
    value: 15.6
    tolerance: 0.2
  - quantity: mean subjects per channel, sparse (tolerance as for HD)
    value: 16.9
    tolerance: 0.2
  criterion: For each channel, the number of subjects in whom it is not pruned (M1), averaged over
    channels. The paper does not say whether the 8 mm channels are counted; the readings are (a) long
    channels only, as in the maps of Figure 5, and (b) all channels. Reproduced when both means are within
    tolerance under one reading.
  depends_on:
  - fig4-hd-more-channels-pruned
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig5-incongruent-both-arrays-activate
  statement: In channel space, both arrays detect significant group-level HbO activation during the
    incongruent task.
  source: Discussion, Capturing Different Cognitive Load, paragraph 2; Figure 5, T-statistic, Incongruent
  quote: In channel space for the incongruent task, both arrays captured the presence of activation as
    seen in the statistical visualization of Fig. 5
  statistics:
  - test: cluster-based permutation test, radius 33 mm, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 17 subjects
  criterion: Group t maps of HbO per channel (M1 to M5, M9) with the cluster permutation test (O5).
    Reproduced when each array has at least one significant positive cluster in the incongruent task;
    partially reproduced when one array has. Figure 5 shows sparse clusters on the right only and HD
    clusters on both sides; where the clusters lie is reported.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig5-congruent-sparse-none
  statement: During the congruent task no sparse channel shows significant group-level HbO activation.
  source: Discussion, Capturing Different Cognitive Load, paragraph 2; Figure 5, T-statistic, Sparse,
    Congruent
  quote: by contrast the sparse array results have no channels at all that detect significant activation
    at the group level
  criterion: A claim of absence, judged on the paper's cluster-based permutation test (M9; radius 33 mm,
    alpha 0.05, 5000 permutations) of the group HbO t map of the sparse array in the congruent task, with
    the settings of O5. Reproduced when no channel is in a significant positive cluster. The number of
    channels with an uncorrected t above 2.12 is reported.
  datasets:
  - openneuro-ds006459
- id: fig5-congruent-hd-activates
  statement: During the congruent task the HD array detects significant group-level HbO activation in
    channel space, in lateral prefrontal channels.
  source: Discussion, Capturing Different Cognitive Load, paragraph 2; Figure 5, T-statistic, HD,
    Congruent
  quote: The HD array still captured robust activation patterns in channel space
  statistics:
  - test: cluster-based permutation test, radius 33 mm, 5000 permutations
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 17 subjects
  criterion: Group HbO t map (M1 to M5, M9) and cluster permutation test (O5). Reproduced when there is a
    significant positive cluster that includes channels of a dlPFC ROI (M6); partially reproduced when
    there is one and it includes none. Figure 5 shows the cluster on the right.
  datasets:
  - openneuro-ds006460
- id: fig5-incongruent-medial-deactivation
  statement: During the incongruent task both arrays show, in channel space, lateral HbO increases with
    medial prefrontal decreases.
  source: Discussion, Localization Comparison, paragraph 1; Figure 5, HbO Mean and T-statistic,
    Incongruent
  quote: lateral activation and medial deactivation, more strongly in the incongruent condition than in
    the congruent condition ( Figs. 5 and 6 ). This medial deactivation was observed in both channel and
    HD image space for the incongruent task
  criterion: Group HbO means and t map (M1 to M5, M9). Medial channels as in O8, lateral channels are the
    ROIs (M6). In Figure 5 the sparse decrease is in the mean map and is masked in the t map, so the sign
    of the mean is what the paper's statement rests on for sparse. Reproduced when, in each array, the
    mean over lateral channels is positive and some medial channels have a negative mean with the lowest
    group mean of the array among them, and HD has a significant negative medial cluster (O5); partially
    reproduced when the signs hold and the HD cluster does not.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig5-congruent-hd-no-medial-deactivation
  statement: During the congruent task, the HD array shows no medial deactivation in channel space; it
    appears only after image reconstruction.
  source: Discussion, Localization Comparison, paragraph 1; Figure 5, T-statistic, HD, Congruent
  quote: For the congruent task by HD array, however, it appeared only after image reconstruction, that
    is, in image space but not in channel space
  criterion: A claim of absence, judged on the paper's cluster-based permutation test (M9, O5) of the HD
    group HbO t map in the congruent task. Reproduced when no medial channel (O8) is in a significant
    negative cluster. The presence of the deactivation in images is tested in
    fig6-hd-lateral-activation-medial-deactivation.
  datasets:
  - openneuro-ds006460
- id: fig6-hd-lateral-activation-medial-deactivation
  statement: In image space the HD array shows lateral HbO activation and medial prefrontal deactivation
    for both conditions.
  source: Results, Functional Activation, paragraph 1; Figure 6, T-statistic, HD
  quote: Functional activation was present in the lateral regions for the HD array for both conditions.
    Functional deactivation was also present in the medial PFC for the HD array
  statistics:
  - test: group t-statistic per vertex against a critical value of 2.12, two-tailed
    p: 0.05
    p_relation: "<"
    n: 17 subjects
  data: with_inputs
  criterion: Group HbO t maps of the brain surface (M1 to M5, M9 to M11, O6), threshold |t| of 2.12.
    Reproduced when, in each condition, vertices above 2.12 lie in the right dlPFC ROI (M11; the side
    Figure 6 shows for both conditions) and vertices below -2.12 lie in medial cortex (O8); partially
    reproduced when this holds for one condition. The left side is reported.
  datasets:
  - openneuro-ds006460
- id: fig6-sparse-image-pattern-opposite
  statement: In image space the sparse array's pattern is nearly the opposite of the expected one, with
    more activation in medial PFC and more deactivation in dlPFC.
  source: Discussion, Channel and Image Statistics Array Comparison, paragraph 4; Figure 6, Sparse
  quote: the sparse array images are almost opposite, wherein there is more activation in mPFC and more
    deactivation in dlPFC
  data: with_inputs
  criterion: Sparse group HbO t maps (M1 to M5, M9 to M11, O6), threshold |t| of 2.12. The paper judges
    this by eye and gives no measure. Read as counts of vertices, reproduced when, in each condition, more
    vertices above 2.12 lie in medial cortex (O8) than in the dlPFC ROIs (M11), and more vertices below
    -2.12 lie in the ROIs than above 2.12 do; partially reproduced when this holds in one condition.
  datasets:
  - openneuro-ds006459
- id: fig6-congruent-sparse-no-roi-activation
  statement: During the congruent task the sparse array's image shows no HbO activation in the ROIs.
  source: Discussion, Capturing Different Cognitive Load, paragraph 2; Figure 6, T-statistic, Sparse,
    Congruent
  quote: Looking at image results in Fig. 6 , the sparse array is similarly devoid of activation in the
    ROIs
  data: with_inputs
  criterion: A claim of absence, judged on the paper's threshold, a group HbO t above 2.12 at a vertex of
    either dlPFC ROI (M9 to M11, O6), in the congruent task. Reproduced when no ROI vertex passes. The
    number that pass, and the number for HD, are reported.
  datasets:
  - openneuro-ds006459
- id: fig6-hd-better-localized
  statement: In images, the active region found by HD is continuous with a centred focus of higher
    activity, and the one found by sparse is discontinuous and has none, most clearly for the
    incongruent task.
  source: Discussion, Localization Comparison, paragraph 2; Figure 6, T-statistic
  quote: This is most dramatically illustrated in the reconstructed image data ( Fig. 6 ), for which the
    active region detected by HD is continuous and contains a relatively centered focus of higher
    activity. By contrast, the active region detected by sparse is discontinuous and lacks a centered
    focus of activity
  data: with_inputs
  criterion: The paper judges this by eye on the group HbO t maps thresholded at 2.12 (M9 to M11, O6) and
    gives no measure, which is an open detail. Read as the connected components, on the cortical mesh, of
    the vertices above 2.12 in the incongruent task, either (a) over the whole brain surface or (b) in the
    hemisphere with most such vertices. Reproduced when, under both readings, the largest component holds
    a larger share of the active vertices for HD than for sparse and HD has fewer components; partially
    reproduced under one. The place of the peak t within the largest component is reported.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-channel-hbo-right-congruent
  statement: In channel space, HbO of the selected right dlPFC channel is significantly greater with HD
    (51.20 uM mm) than with sparse (30.37) in the congruent task.
  source: Results, Statistical Comparison, paragraph 2; Figure 7, Channel-space, Right dlPFC; Table S1
  quote: The channel ROI data from the HD array was significantly greater in magnitude than that of the
    sparse array in the right ROI for both HbO and HbR congruent WCS data (right congruent channel HbO p =
    0.026
  statistics:
  - test: two-tailed paired Student's t-test
    p: 0.026
    n: 17 subjects
  expected:
  - quantity: selected-channel HbO, right, congruent, HD
    value: 51.2
    tolerance: 8.95
    unit: uM mm
  - quantity: selected-channel HbO, right, congruent, sparse
    value: 30.37
    tolerance: 6.94
    unit: uM mm
  criterion: M1 to M8 with the readings of O1 and O2. Reproduced when HD exceeds sparse with p <= 0.05 and
    both means are within tolerance; partially reproduced when the test holds and a mean is outside.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: figs8-channel-hbr-right-congruent
  statement: In channel space, the HbR decrease of the selected right dlPFC channel is significantly
    greater with HD (-14.44 uM mm) than with sparse (-5.75) in the congruent task.
  source: Results, Statistical Comparison, paragraph 2; Figure S8, Channel-space, Right dlPFC; Table S1
  quote: significantly greater in magnitude than that of the sparse array in the right ROI for both HbO
    and HbR congruent WCS data ... right congruent channel HbR p = 0.023
  statistics:
  - test: two-tailed paired Student's t-test
    p: 0.023
    n: 17 subjects
  expected:
  - quantity: selected-channel HbR, right, congruent, HD
    value: -14.44
    tolerance: 3.27
    unit: uM mm
  - quantity: selected-channel HbR, right, congruent, sparse
    value: -5.75
    tolerance: 2.0
    unit: uM mm
  criterion: M1 to M8 with the channel of lowest t (M7) and the readings of O1 and O2. Reproduced when HbR
    is lower with HD at p <= 0.05 and both means are within tolerance; partially reproduced when the test
    holds and a mean is outside.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-channel-other-comparisons-ns
  statement: In channel space the other six comparisons of HD with sparse (HbO and HbR, left ROI in both
    conditions and right ROI in the incongruent one) are not significant.
  source: Table S1, Channel-Space, rows p_value, array; Figures 7 and S8, Channel-space
  inferred: Read from the p-values of Table S1 and the absence of asterisks in Figures 7 and S8. The
    Results name only the significant comparisons.
  statistics:
  - about: HbO, left, congruent
    test: two-tailed paired Student's t-test
    p: 0.771
    n: 17 subjects
  - about: HbO, left, incongruent
    test: two-tailed paired Student's t-test
    p: 0.932
    n: 17 subjects
  - about: HbO, right, incongruent
    test: two-tailed paired Student's t-test
    p: 0.66
    n: 17 subjects
  - about: HbR, left, congruent
    test: two-tailed paired Student's t-test
    p: 0.278
    n: 17 subjects
  - about: HbR, left, incongruent
    test: two-tailed paired Student's t-test
    p: 0.717
    n: 17 subjects
  - about: HbR, right, incongruent
    test: two-tailed paired Student's t-test
    p: 0.183
    n: 17 subjects
  criterion: A claim of absence, judged on the paper's test (M8, alpha 0.05, uncorrected) on the channels of
    M7, with the readings of O1 and O2. Reproduced when none of the six is significant; partially
    reproduced when one is; not reproduced when more are. The differences are given.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-channel-hd-greater-throughout
  statement: In channel space the group-average amplitude is greater with HD than with sparse in all eight
    comparisons (HbO and HbR, two ROIs, two conditions), if only slightly in some.
  source: Results, Statistical Comparison, paragraph 2; Table S1, Channel-Space
  quote: In both channel and image space, the HD array consistently provided a greater average
    concentration amplitude than did the sparse array for both HbO and HbR, and per WCS condition
  expected:
  - quantity: HbO, left, congruent, sparse
    value: 23.71
    tolerance: 6.44
    unit: uM mm
  - quantity: HbO, left, congruent, HD
    value: 26.26
    tolerance: 5.78
    unit: uM mm
  - quantity: HbO, left, incongruent, sparse
    value: 38.51
    tolerance: 5.08
    unit: uM mm
  - quantity: HbO, left, incongruent, HD
    value: 39.22
    tolerance: 5.53
    unit: uM mm
  - quantity: HbO, right, incongruent, sparse
    value: 38.39
    tolerance: 5.62
    unit: uM mm
  - quantity: HbO, right, incongruent, HD
    value: 40.98
    tolerance: 7.38
    unit: uM mm
  - quantity: HbR, left, congruent, sparse
    value: -6.26
    tolerance: 1.86
    unit: uM mm
  - quantity: HbR, left, congruent, HD
    value: -9.15
    tolerance: 2.04
    unit: uM mm
  - quantity: HbR, left, incongruent, sparse
    value: -11.27
    tolerance: 2.82
    unit: uM mm
  - quantity: HbR, left, incongruent, HD
    value: -12.36
    tolerance: 2.25
    unit: uM mm
  - quantity: HbR, right, incongruent, sparse
    value: -8.98
    tolerance: 2.05
    unit: uM mm
  - quantity: HbR, right, incongruent, HD
    value: -12.93
    tolerance: 2.45
    unit: uM mm
  criterion: Group means of the selected channels (M1 to M7; O1, O2). The claim is the direction.
    Reproduced when HbO is higher and HbR lower with HD in all eight comparisons and at least nine of the
    twelve means here are within tolerance; partially reproduced when the direction holds in six or more.
    The right congruent means are in fig7-channel-hbo-right-congruent and
    figs8-channel-hbr-right-congruent. The image half of the sentence is in
    fig7-image-hd-greater-throughout.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-image-hbo-hd-greater
  statement: In image space HbO is significantly greater with HD than with sparse in both ROIs and both
    conditions.
  source: Results, Statistical Comparison, paragraph 2; Figure 7, Image-space; Table S1
  quote: The HbO image space results in both the left and right ROIs and for both WCS conditions were
    significantly greater from the HD array than from the sparse array (left congruent HbO p = 0.017 ,
    right congruent HbO p ≤ 0.001 , left incongruent HbO p = 0.015 , right incongruent HbO p = 0.019 )
  statistics:
  - about: left, congruent
    test: two-tailed paired Student's t-test
    p: 0.017
    n: 17 subjects
  - about: right, congruent
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  - about: left, incongruent
    test: two-tailed paired Student's t-test
    p: 0.015
    n: 17 subjects
  - about: right, incongruent
    test: two-tailed paired Student's t-test
    p: 0.019
    n: 17 subjects
  data: with_inputs
  expected:
  - quantity: HbO, left, congruent, sparse
    value: 5.88
    tolerance: 0.83
    unit: 1e-4 uM mm
  - quantity: HbO, left, congruent, HD
    value: 11.83
    tolerance: 1.98
    unit: 1e-4 uM mm
  - quantity: HbO, right, congruent, sparse
    value: 10.02
    tolerance: 1.89
    unit: 1e-4 uM mm
  - quantity: HbO, right, congruent, HD
    value: 35.64
    tolerance: 6.6
    unit: 1e-4 uM mm
  - quantity: HbO, left, incongruent, sparse
    value: 7.39
    tolerance: 1.29
    unit: 1e-4 uM mm
  - quantity: HbO, left, incongruent, HD
    value: 16.36
    tolerance: 2.56
    unit: 1e-4 uM mm
  - quantity: HbO, right, incongruent, sparse
    value: 12.93
    tolerance: 2.21
    unit: 1e-4 uM mm
  - quantity: HbO, right, incongruent, HD
    value: 39.11
    tolerance: 10.1
    unit: 1e-4 uM mm
  criterion: M1 to M5, M8, M10 and M11, with the readings of O1, O2 and O6. The absolute scale depends on
    the units of the sensitivity matrix, which the paper does not give, so the test decides and the
    values are compared as ratios of HD to sparse too. Reproduced when all four comparisons are greater
    with HD at p <= 0.05; partially reproduced when two or three are. Whether the means are within
    tolerance is reported.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: figs8-image-hbr-right-hd-greater
  statement: In image space the HbR decrease in the right ROI is significantly greater with HD than with
    sparse in both conditions, and that in the left ROI is not.
  source: Results, Statistical Comparison, paragraph 2; Figure S8, Image-space; Table S1
  quote: the HbR image space results in the right ROI during both WCS conditions were also significantly
    greater in amplitude from the HD array than from the sparse array (right congruent HbR p = 0.001 ,
    right incongruent HbR p = 0.021 )
  statistics:
  - about: right, congruent
    test: two-tailed paired Student's t-test
    p: 0.001
    n: 17 subjects
  - about: right, incongruent
    test: two-tailed paired Student's t-test
    p: 0.021
    n: 17 subjects
  - about: left, congruent (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.11
    n: 17 subjects
  - about: left, incongruent (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.533
    n: 17 subjects
  data: with_inputs
  expected:
  - quantity: HbR, right, congruent, sparse
    value: -6.2
    tolerance: 0.95
    unit: 1e-4 uM mm
  - quantity: HbR, right, congruent, HD
    value: -12.42
    tolerance: 2.05
    unit: 1e-4 uM mm
  - quantity: HbR, right, incongruent, sparse
    value: -9.0
    tolerance: 1.82
    unit: 1e-4 uM mm
  - quantity: HbR, right, incongruent, HD
    value: -14.35
    tolerance: 1.47
    unit: 1e-4 uM mm
  criterion: As fig7-image-hbo-hd-greater, with the 25 vertices of lowest t (M11). Reproduced when both
    right comparisons are lower with HD at p <= 0.05 and neither left one is significant; partially
    reproduced when at least one right comparison holds. Whether the means are within tolerance is
    reported.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-image-hd-greater-throughout
  statement: In image space the group-average amplitude is greater with HD than with sparse in all eight
    comparisons (HbO and HbR, two ROIs, two conditions).
  source: Results, Statistical Comparison, paragraph 2; Table S1, Brain and Scalp Image-Space
  quote: In both channel and image space, the HD array consistently provided a greater average
    concentration amplitude than did the sparse array for both HbO and HbR, and per WCS condition
  data: with_inputs
  criterion: Group means of the 25 selected vertices (M1 to M5, M10, M11; O1, O2, O6). Reproduced when HbO
    is higher and HbR lower with HD in all eight comparisons; partially reproduced when in six or seven.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-channel-incongruent-greater
  statement: In channel space, mean HbO is greater in the incongruent than in the congruent task in both
    ROIs with sparse and in the left ROI with HD; in the right ROI with HD it is greater in the congruent
    task. None of these differences is significant.
  source: Results, Statistical Comparison, paragraph 3; Figure 7, Channel-space; Table S1, p value,
    Condition
  quote: As a whole, in both channel and image space, the HbO statistics from the incongruent condition
    were greater than those from the congruent condition, with the exception of the right ROI for HD in
    channel space
  statistics:
  - about: sparse, left (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.118
    n: 17 subjects
  - about: sparse, right (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.371
    n: 17 subjects
  - about: HD, left (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.125
    n: 17 subjects
  - about: HD, right (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.182
    n: 17 subjects
  criterion: Group mean HbO of the channels selected in each condition (M1 to M8; O1, O2). Reproduced when
    incongruent exceeds congruent for sparse left, sparse right and HD left, and not for HD right;
    partially reproduced when three of the four directions hold. The paired t-tests between conditions are
    reported, with whether any reaches 0.05.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-image-hd-left-condition
  statement: In image space, mean HbO is greater in the incongruent than in the congruent task for both
    arrays and ROIs, and the difference is significant only in the left ROI with HD.
  source: Results, Statistical Comparison, paragraph 3; Figure 7, Image-space (blue asterisks); Table S1
  quote: The difference was significant in the left ROI for the HD array HbO data in image-space ( p ≤
    0.001 )
  statistics:
  - about: HD, left
    test: two-tailed paired Student's t-test
    p: 0.001
    p_relation: "<"
    n: 17 subjects
  - about: HD, right (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.603
    n: 17 subjects
  - about: sparse, left (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.22
    n: 17 subjects
  - about: sparse, right (Table S1)
    test: two-tailed paired Student's t-test
    p: 0.17
    n: 17 subjects
  data: with_inputs
  criterion: M1 to M5, M8, M10 and M11 (O1, O2, O6), paired t-tests between conditions. Reproduced when
    incongruent exceeds congruent in all four, with p <= 0.05 for HD left and for no other; partially
    reproduced when HD left is significant in that direction and another part fails.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-congruent-right-lateralized
  statement: In channel space the incongruent task gives similar HbO in the two ROIs, while the congruent
    task gives more in the right ROI than in the left.
  source: Discussion, Localization Comparison, paragraph 1; Figure 7, Channel-space
  quote: the incongruent task seemed to elicit a more uniformly bilateral response than the congruent task
    for which there is more activation present in the right ROI than the left
  criterion: Group mean HbO of the selected channels (M1 to M7; O1, O2). The paper compares the values by
    eye and reports no test between sides. Reproduced when, in each array, right exceeds left in the
    congruent task and the absolute difference between sides is smaller in the incongruent task; partially
    reproduced when this holds for one array. Paired tests between sides are shown as a variant.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: fig7-condition-difference-larger-left
  statement: The difference in HbO between the incongruent and the congruent task is larger in the left
    than in the right dlPFC.
  source: Discussion, Localization Comparison, paragraph 1; Figure 7
  quote: it follows that the difference of activation between congruent and incongruent tasks is greater in
    the left than right dlPFC which was true of our data as well ( Fig. 7 )
  criterion: Group mean HbO of the selected channels (M1 to M7; O1, O2), incongruent minus congruent, per
    ROI. The sentence does not say in which space or array; Table S1 bears it out in channel space for
    both arrays and in HD images, and not in sparse images. Judged in channel space. The difference is
    read as (a) signed, since the paper expects an increase, or (b) absolute. Reproduced when it is larger
    on the left in both arrays under one reading; partially reproduced in one array.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: selected-19mm-share
  statement: About half of the HD channels selected for the highest HbO t-statistic are 19 mm channels, 8
    of 17 in the incongruent task, and 8 of 17 (left) and 5 of 17 (right) in the congruent task.
  source: Results, Statistical Comparison, paragraph 1
  quote: Of the HD channels selected from each subjects’ ROI for its maximum HbO t -statistic during
    incongruent WCS, 8 out of the 17 were 19 mm. During congruent WCS, 8 of 17 channels selected in the
    left ROI and 5 of 17 in the right ROI were 19 mm
  expected:
  - quantity: subjects whose selected channel is 19 mm, incongruent (per ROI)
    value: 8
    tolerance: 1
  - quantity: subjects whose selected channel is 19 mm, congruent, left
    value: 8
    tolerance: 1
  - quantity: subjects whose selected channel is 19 mm, congruent, right
    value: 5
    tolerance: 1
  criterion: Length of the channel selected per subject (M1 to M7, HbO; O1, O2). For the incongruent task
    the paper gives one count and two ROIs; the readings are (a) 8 in each ROI, or (b) 8 in one of them.
    Reproduced when the three counts are within one subject under one reading; partially reproduced when
    two are.
  datasets:
  - openneuro-ds006460
- id: figs9-33mm-option-greater-than-sparse
  statement: The selected channel has a greater average amplitude than sparse in every comparison whether
    the HD channel is chosen from both lengths or from the 33 mm channels alone; with 33 mm alone the
    difference is significant in the right ROI in the congruent task.
  source: Discussion, Channel and Image Statistics Array Comparison, paragraph 3; Figure S9; Table S2
  quote: the option of selecting from both 19 and 33 mm HD array channels and the option of selecting only
    from 33 mm HD array channels consistently yielded greater average concentration (i.e., higher average
    HbO or lower average HbR)
  statistics:
  - about: 33 mm alone against sparse, HbO, right, congruent (Table S2)
    test: two-tailed paired Student's t-test
    p: 0.024
    n: 17 subjects
  - about: 33 mm alone against sparse, HbR, right, congruent (Table S2)
    test: two-tailed paired Student's t-test
    p: 0.02
    n: 17 subjects
  expected:
  - quantity: HbO, 33 mm alone, left, congruent
    value: 32.11
    tolerance: 7.58
    unit: uM mm
  - quantity: HbO, 33 mm alone, right, congruent
    value: 51.58
    tolerance: 9.38
    unit: uM mm
  - quantity: HbO, 33 mm alone, left, incongruent
    value: 43.79
    tolerance: 5.69
    unit: uM mm
  - quantity: HbO, 33 mm alone, right, incongruent
    value: 46.25
    tolerance: 7.74
    unit: uM mm
  - quantity: HbR, 33 mm alone, left, congruent
    value: -9.55
    tolerance: 2.01
    unit: uM mm
  - quantity: HbR, 33 mm alone, right, congruent
    value: -16.56
    tolerance: 3.63
    unit: uM mm
  - quantity: HbR, 33 mm alone, left, incongruent
    value: -11.74
    tolerance: 2.35
    unit: uM mm
  - quantity: HbR, 33 mm alone, right, incongruent
    value: -12.06
    tolerance: 2.27
    unit: uM mm
  criterion: As fig7-channel-hd-greater-throughout, with the HD choice limited to the 33 mm channels of M6.
    Reproduced when HbO is higher and HbR lower than sparse in all eight comparisons for each option, the
    two named tests give p <= 0.05, and at least six of the eight means are within tolerance; partially
    reproduced when the direction holds in six or more comparisons for the 33 mm option.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: figs9-33mm-greater-than-19mm
  statement: Choosing only among 33 mm channels gives a higher average amplitude than choosing only among 19
    mm channels, in every comparison.
  source: Discussion, Channel and Image Statistics Array Comparison, paragraph 3; Figure S9; Table S2
  quote: Selecting from only 33 mm channels consistently provided a higher average maximum concentration
    than selecting from only 19 mm channels
  expected:
  - quantity: HbO, 19 mm alone, left, congruent
    value: 23.39
    tolerance: 5.81
    unit: uM mm
  - quantity: HbO, 19 mm alone, right, congruent
    value: 28.75
    tolerance: 6.84
    unit: uM mm
  - quantity: HbO, 19 mm alone, left, incongruent
    value: 30.32
    tolerance: 6.01
    unit: uM mm
  - quantity: HbO, 19 mm alone, right, incongruent
    value: 31.66
    tolerance: 6.95
    unit: uM mm
  - quantity: HbR, 19 mm alone, left, congruent
    value: -5.07
    tolerance: 1.59
    unit: uM mm
  - quantity: HbR, 19 mm alone, right, congruent
    value: -6.75
    tolerance: 1.67
    unit: uM mm
  - quantity: HbR, 19 mm alone, left, incongruent
    value: -5.26
    tolerance: 0.98
    unit: uM mm
  - quantity: HbR, 19 mm alone, right, incongruent
    value: -8.03
    tolerance: 2.19
    unit: uM mm
  criterion: Selection of M7 within each length (M1 to M7; O1, O2). The paper gives no test between the
    lengths, so the direction is judged. Reproduced when HbO is higher and HbR lower for 33 mm in all
    eight comparisons and at least six of the eight 19 mm means are within tolerance; partially reproduced
    when the direction holds in six or more.
  datasets:
  - openneuro-ds006460
- id: selected-19mm-lower-se
  statement: The standard error of HbO across blocks is lower for the selected 19 mm channels than for the
    selected 33 mm channels, in both ROIs and both conditions.
  source: Discussion, Channel and Image Statistics Array Comparison, paragraph 2
  quote: we found that the average SE of the 33 mm channels selected for maximum t -statistic was
    consistently higher than that of the 19 mm channels selected for maximum t -statistic
  expected:
  - quantity: SE, congruent, left, 33 mm
    value: 1.13
    tolerance: 0.24
  - quantity: SE, congruent, left, 19 mm
    value: 0.99
    tolerance: 0.18
  - quantity: SE, congruent, right, 33 mm
    value: 1.76
    tolerance: 0.27
  - quantity: SE, congruent, right, 19 mm
    value: 1.32
    tolerance: 0.25
  - quantity: SE, incongruent, left, 33 mm
    value: 1.09
    tolerance: 0.16
  - quantity: SE, incongruent, left, 19 mm
    value: 0.98
    tolerance: 0.11
  - quantity: SE, incongruent, right, 33 mm
    value: 1.37
    tolerance: 0.24
  - quantity: SE, incongruent, right, 19 mm
    value: 1.11
    tolerance: 0.22
  criterion: Standard error across blocks of M5, averaged over subjects. Which channels are meant is open.
    The readings are (a) the channels selected from both lengths, grouped by their length, or (b) the
    channels selected within each length alone, as for Figure S9. The paper gives the values no unit, and
    does not say what the spread after each is; it is used as the tolerance. Reproduced when 33 mm is
    higher in all four comparisons under one reading, as the sentence claims only the direction; partially
    reproduced when in three. Whether the values match in uM mm is reported.
  datasets:
  - openneuro-ds006460
- id: fig1-hd-more-sensitive
  statement: Monte Carlo modelling shows a better sensitivity profile over the prefrontal cortex for the HD
    array than for the sparse array.
  source: Discussion, Localization Comparison, paragraph 2; Figure 1, Sensitivity Matrix
  quote: This validates the Monte Carlo simulated photon migration results which showed improved
    sensitivity in the HD array ( Fig. 1 )
  data: with_inputs
  criterion: Sensitivity of the brain surface summed over all channels of each array (M10; Image
    Reconstruction, paragraph 1), masked at 0.01 as in Figure 1. The paper judges the maps by eye and gives
    no measure. The readings are (a) the number of brain vertices above 0.01, or (b) the mean summed
    sensitivity over the vertices above 0.01 in either array. Reproduced when HD is higher under both;
    partially reproduced under one. Only the probe geometry of each dataset is used.
  datasets:
  - openneuro-ds006459
  - openneuro-ds006460
- id: figs10-sparse-brain-only-crosstalk
  statement: Reconstructing the sparse data on the brain surface alone gives HbO maps closer to the expected
    pattern, but with strong cross-talk between HbR and HbO that the brain and scalp reconstruction does
    not have.
  source: Discussion, Channel and Image Statistics Array Comparison, paragraph 6; Figure S10
  quote: we observe in the images and time course plots that while the HbO results appear more aligned with
    what is expected, there is strong cross-talk between the HbR and HbO data, which is not present in the
    regularized data
  data: with_inputs
  criterion: Sparse group maps of HbO and HbR by M10 with the scalp vertices and the spatially variant
    regularization left out. Figure S10 says "without regularization parameters" while the text names only
    the spatially variant one, so the readings are (a) Tikhonov regularization kept at alpha_meas = 0.001
    or (b) a minimum-norm inverse with none. The paper judges cross-talk by eye and gives no measure; it is
    read as the correlation across brain vertices of the group mean HbO and HbR maps, which cross-talk
    makes positive. Reproduced when, in both conditions and under one reading, the correlation is positive
    and higher than in the brain and scalp reconstruction, and mean HbO is higher in the ROIs (M11) than
    in medial cortex (O8); partially reproduced when only the correlation part holds.
  datasets:
  - openneuro-ds006459
EOF
python tools/claims_check.py claims/kura-2025.yaml paper/10.1117-1.nph.12.3.035010.txt; grep -n "—\|[Rr]ather" claims/kura-2025.yaml; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/kura-2025.yaml'))['claims']
ids=[x['id'] for x in c]; print(len(ids),len(set(ids)),[k+':'+str(sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')],sum(x.get('data')=='with_inputs' for x in c),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv pip install -q --python v/bin/python pypdf && v/bin/python -I - "$OLDPWD" <<'E'
import sys,glob
from pypdf import PdfReader
import scipy.io as sio
r=PdfReader(glob.glob(sys.argv[1]+'/paper/*SD001.pdf')[0])
for p in (8,10):
    for k,im in enumerate(r.pages[p].images):
        I=im.image.convert('RGB'); print(p,k,I.size); w=1800; I=I.resize((w,int(I.height*w/I.width))); I.save(f't{p}.png')
for k in('sp','hd'):
    d=sio.loadmat(f'dl/{k}.bin',squeeze_me=True,struct_as_record=False)['SD']; print(k,d.AnchorList.tolist(),d.nSrcs,d.nDets)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t10.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/kura-2025.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""  - quantity: mean subjects per channel, HD (tolerance is the printed SD over the square root of 206
      channels, widened to half the smallest step that matters, 0.2)
    value: 15.6
    tolerance: 0.2
""","""  - quantity: mean subjects per channel, HD (tolerance is the printed SD over the square root of 206
      channels)
    value: 15.6
    tolerance: 0.17
""")
r("""sparse (tolerance as for HD)
    value: 16.9
    tolerance: 0.2
""","""sparse (tolerance as for HD, with 52 channels)
    value: 16.9
    tolerance: 0.06
""")
r("""    The numbering must be checked""","""    The designs anchor sparse D14 and HD D54 at FPz, S12 at T8 and S17 at T7, so in Figure 3 the outer
#    arc is the lower edge of the array, the inner arc the upper edge, and the left of the page is left.
#    The numbering must be checked""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/kura-2025.yaml paper/10.1117-1.nph.12.3.035010.txt | tail -1; grep -nP "[^\x00-\x7F]" claims/kura-2025.yaml | grep -v "’\|≤\|±" | head; sed -n 60,90p claims/kura-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kura-2025.yaml` with 37 claims, and it passes the schema. All 36 quotes are verified word for word. The checker still exits with 13 "value not found" notices. All 13 are p-values from Tables S1 and S2, which exist only as images in the supplement. I confirmed each one, and the means and errors I took from those tables, by reading the tables at full resolution.

**Text read**
- **Article:** the PubMed Central version (PMC12412631) with its Methods, and the full supplement (Figures S1 to S12, Tables S1 and S2).
- **Main figures:** `paper/` had no main PDF, so I read Figures 1 and 3 to 7 from the article's page on PubMed Central. Figure 4's numbers exist only in that image.
- **Code:** the linked task code (commit 489d697) shows that marker 1 is congruent and marker 2 is incongruent. No analysis code is linked, so I used the help text of the Homer3 functions the paper names.
- **ROI channels:** I named them by fitting the dots in Figure 3 to the linked array designs. The fit gives exactly the stated 6, 11 and 14 channels per side.

**Claims**

| Item | Count |
|---|---|
| Claims | 37 |
| With a quote | 36 (1 `inferred`, from Table S1) |
| With statistics | 20 (47 p-values) |
| With a criterion | 37 |
| With expected values | 16 |
| On both datasets | 26 |
| On `openneuro-ds006459` only | 4 |
| On `openneuro-ds006460` only | 7 |
| `with_inputs` (Colin27 head model) | 10 |

**Details the paper leaves open, with the readings named**
- **Blocks rejected by eye:** use the rejections recorded in the datasets, or reject none. The two claims on block counts need that record.
- **Per-block time course:** blocks cut from the GLM output with nuisance terms removed (best supported), from the preprocessed signal, or from a separate fit per block.
- **SNR average:** both wavelengths or each alone, with or without the 8 mm channels.
- **Cluster test:** cluster size or summed t. The cluster-forming threshold and sign flips are standard choices, stated as such.
- **Images:** long channels only or all channels, and which wavelength sets the ROI.
- **Performance:** missed trials as errors or left out, and response times over all answered or only correct trials.
- **Visual judgements:** "medial", "superior", "localized", "cross-talk" and "sensitivity" have no measure in the paper. The measures in those criteria are my readings and are labelled as such.
- **Individual claims:** a few further ambiguities are named in the criteria they affect.

**Missing from the paper**
- The list of rejected blocks.
- The analysis code and the Homer3 version.
- The units of the sensitivity matrix, so the image claims are judged on the tests and not on absolute values.
- Which subject lacks performance data.

The file's opening comment also lists four places where the paper contradicts itself. One example is Figure S9, which marks a comparison as significant that Tables S1 and S2 give as p = 0.660.

## End of run

37 turns, 7 minutes, $2.87 at API prices, result: success.
