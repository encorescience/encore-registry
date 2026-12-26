# jamshidi-2025 · claims · run 51926690840

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*; grep -n '^#' docs/protocol.md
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
ls paper/ | grep -i jamshidi; ls paper | wc -l; ls paper | head; ls tools; grep -n '^#' docs/protocol.md; ls claims/*jamshidi* papers* 2>/dev/null | head; git grep -il ds007020 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/jamshidi-2025.yaml papers/match/openneuro-ds007020.yaml; grep -n -A12 jamshidi papers/manifest.yaml; cat transcripts/match/openneuro-ds007020/paper-match-report.md
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.prdoa.2025.100409
title: Linear predictive coding electroencephalography algorithms predict mortality in Parkinson’s disease
datasets:
- archive: openneuro
  id: ds007020
  relation: primary
# Whether each paper OpenNeuro:ds007020 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds007020
date: '2026-12-26'
papers:
- doi: 10.1016/j.prdoa.2025.100409
  relation: metadata
  checks:
    text: true
    title_in_text: true
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27900 paper/*.txt; mkdir -p $TMPDIR/s; for i in 1 2 3; do echo "=== mmc$i"; python3 -I - paper/10.1016-j.prdoa.2025.100409.supp-mmc$i.docx <<'E'
import sys,zipfile,re
z=zipfile.ZipFile(sys.argv[1]); print([ (n.filename,n.file_size) for n in z.infolist() if 'media' in n.filename])
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x); x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:tr>','\n##\n',x)
print(re.sub(r'\n( \| )',r'\1',re.sub(r'<[^>]+>','',x)))
E
done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -60; ls ~/work 2>/dev/null; for u in https://narayanan.lab.uiowa.edu https://api.github.com/search/repositories?q=LEAPD; do echo "== $u"; curl -sSL -m 40 "$u" | head -c 6000; done
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 210 more lines not kept]
```

**Agent**

The full text, Methods and all three supplements are present. Next I'll look for the paper's code on the lab site it names, and recover the supplement's equations, which are images the text drops.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 40 https://narayanan.lab.uiowa.edu -o h.html; python3 -I - <<'E'
import re
h=open('h.html').read()
for m in sorted(set(re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',h,re.S))): print(m[0],'|',re.sub(r'<[^>]+>|\s+',' ',m[1])[:80])
E
for u in "https://api.github.com/search/repositories?q=LEAPD+EEG" "https://api.github.com/search/repositories?q=LEAPD+parkinson" "https://api.github.com/search/repositories?q=linear+predictive+coding+EEG+parkinson" "https://api.github.com/search/repositories?q=user:MDFahimAnjum"; do echo "== $u"; curl -sSL -m 40 "$u" | grep -E '"(full_name|description|total_count)"'; done; which soffice libreoffice convert inkscape wmf2svg
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 -I - paper/10.1016-j.prdoa.2025.100409.supp-mmc3.docx <<'E'
import sys,zipfile,struct,re
z=zipfile.ZipFile(sys.argv[1])
rel=dict((b,a) if 0 else (a,b) for a,b in [(re.search(r'Id="([^"]+)"',r).group(1),re.search(r'Target="([^"]+)"',r).group(1)) for r in re.findall(r'<Relationship [^>]+>',z.read('word/_rels/document.xml.rels').decode())])
for rid,t in sorted(rel.items(),key=lambda k:int(re.sub(r'\D','',k[0]) or 0)):
    if not t.endswith('.wmf'): continue
    d=z.read('word/'+t); p=22 if d[:4]==b'\xd7\xcd\xc6\x9a' else 0
    p+=18; out=[]
    while p<len(d):
        sz,fn=struct.unpack('<IH',d[p:p+6])
        if sz<3: break
        r=d[p+6:p+2*sz]
        if fn==0x0a32:
            y,x,n,o=struct.unpack('<hhhH',r[:8]); k=8+(8 if o&6 else 0); out.append((y,x,r[k:k+n].decode('cp1252','replace')))
        elif fn==0x0521:
            n=struct.unpack('<h',r[:2])[0]; s=r[2:2+n]; y,x=struct.unpack('<hh',r[2+n+n%2:6+n+n%2]); out.append((y,x,s.decode('cp1252','replace')))
        p+=2*sz
    print(rid,t,sorted(out,key=lambda a:a[1]))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement's Eq. 10 agrees with the main text on the index's direction: the distance to the living hyperplane is the numerator. Next, the lab's datasets and open-science pages, for code only.

**Agent calls Bash**

```bash
cd $TMPDIR; for p in datasets open-science; do echo "=== $p"; curl -sSL -m 40 https://narayanan.lab.uiowa.edu/$p -o p.html; python3 -I - <<'E'
import re
h=open('p.html').read(); h=h[h.find('<main'):]
h=re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)
h=re.sub(r'<a [^>]*href="([^"]+)"[^>]*>',r'[\1] ',h)
print(re.sub(r'\s*\n\s*','\n',re.sub(r'<[^>]+>','',h))[:9000])
E
done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat schemas/claims.schema.json; sed -n 60,200p tools/claims_check.py; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if 'ds007020' in json.dumps(o.get('id',o.get('dataset',''))): print(json.dumps(o,indent=1)[:5000]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 539 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for u in http://bit.ly/2QD3N7j https://bit.ly/33AAL2d https://bit.ly/CogPDEEG; do curl -sIL -m 40 "$u" | grep -iE '^(HTTP|location|content-(type|length|disp))'; echo; done
```

**Agent calls Bash**

```bash
curl -sL -m 40 https://api.github.com/search/repositories?q=user:MDFahimAnjum+LPC | grep full_name; curl -sL -m 40 "https://api.github.com/search/users?q=Jamshidi+Simin" | grep login; curl -sL -m 40 "https://api.github.com/search/repositories?q=EEG+mortality+parkinson" | grep full_name
```

```
HTTP/1.1 301 Moved Permanently
Content-Type: text/html; charset=utf-8
Content-Length: 117
Location: https://www.dropbox.com/s/neaxtum8zb9xmnc/Data and Code.zip?dl=0
HTTP/2 302 
content-type: text/html; charset=utf-8
location: https://www.dropbox.com/scl/fi/lghvbni8j2fkcftu8bhrc/Data-and-Code.zip?rlkey=u2uvhy8emjamdloofcv2d6sap&dl=0
HTTP/2 302 
content-type: text/html; charset=utf-8
location: https://ucd03eeb3d753c296441eabe9ae4.dl.dropboxusercontent.com/cd/0/inline/DOjuyDrJaxUANVflMd0PiCfOYPYlGTZxBPHqy3unGCGuSY3IFqKFgSxTVwOfqC40zbwVE14mDkaQT_7krCuLAVVMyC13zyGgtPezd6F_C8cgHJWxFZl7KgzcoMxFr0TeONXYquuQHI06JT4r_snFaFpn/file#
HTTP/2 302 
content-type: application/json
location: /cd/0/inline2/DOhkMMl6ThfaO297riP_X6BtSgpec5huBituLhDa44P4yEMlid3WT2N2J_8A1v_hhOT7ydLZHF9L97qEYVtI9f5nBmJ4h-ysukKN0nMrGafgr_8ekIodU_0yGr1Hlc2hjfGrgxucjOcKXOKV360PaJQpz3HVmhJ3Whk08fbs92uz1Eq8WhOIW7I1bap6I6BahXIjaj-mQNGHnmwtmwq86dZkhWhN-aXokFpgRDPgz4AgcSP8ZYEkYlQmMnUQOLAw9G5_b4khI-cy6GekwjkOk1FzVsWIFG8un0u-W_PZGvV7uxBRXW80PQ9zMJgcW9WT5-9sWOPl0tH-hdMJJNRGYNq3aGqrAkgC1jl4TMkXjdd4Dl4SCJF2v30GIWuhyx0-mM0/file
HTTP/2 200 
content-type: application/json
content-disposition: inline; filename="Data and Code.zip"; filename*=UTF-8''Data%20and%20Code.zip
content-length: 8208565407

HTTP/2 301 
content-type: text/html; charset=utf-8
[... 20 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The Anjum 2020 archive is 8 GB and includes recordings. HTTP range requests let me list it and extract only the `.m` source files, so I touch no data.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/scr $TMPDIR/code; cat > $TMPDIR/scr/rz.py <<'E'
import sys,io,zipfile,urllib.request,os,re
class H(io.RawIOBase):
    def __init__(s,u):
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'Range':'bytes=0-0','User-Agent':'Mozilla/5.0'}),timeout=60)
        assert r.status==206,(r.status,r.headers)
        s.u=r.geturl(); s.n=int(r.headers['Content-Range'].split('/')[1]); s.p=0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else (s.p+o if w==1 else s.n+o); return s.p
    def readinto(s,b):
        if s.p>=s.n: return 0
        e=min(s.p+len(b),s.n)-1
        d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{e}','User-Agent':'Mozilla/5.0'}),timeout=60).read()
        b[:len(d)]=d; s.p+=len(d); return len(d)
z=zipfile.ZipFile(io.BufferedReader(H(sys.argv[1]),1<<18)); out=sys.argv[2]
from collections import Counter
print(len(z.namelist()),Counter(os.path.splitext(n)[1].lower() for n in z.namelist()))
for i in z.infolist():
    if re.search(r'\.(m|py|txt|md|docx?)$',i.filename,re.I) and i.file_size<200000:
        print(i.filename,i.file_size)
        if re.search(r'\.(m|py|txt|md)$',i.filename,re.I):
            open(os.path.join(out,re.sub(r'[^\w.]+','_',i.filename)),'wb').write(z.read(i))
E
cd $TMPDIR/scr; mkdir -p ../code/a ../code/b; python3 -I rz.py 'https://www.dropbox.com/scl/fi/lghvbni8j2fkcftu8bhrc/Data-and-Code.zip?rlkey=u2uvhy8emjamdloofcv2d6sap&dl=1' ../code/a | head -80
echo ======; python3 -I rz.py 'https://www.dropbox.com/scl/fi/a5ib07b51iutjrr20dryx/public-folder-Fahim-Anjum.zip?rlkey=ulq1416i7l9fi0ckxooakzzh1&dl=1' ../code/b | head -80
```

```
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1495, in _RealGetContents
    endrec = _EndRecData(fp)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 329, in _EndRecData
    data = fpin.read(sizeEndCentDir)
  File "/tmp/claude-1001/scr/rz.py", line 14, in readinto
    d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{e}','User-Agent':'Mozilla/5.0'}),timeout=60).read()
      ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 189, in urlopen
    return opener.open(url, data, timeout)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 495, in open
    response = meth(req, response)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 604, in http_response
    response = self.parent.error(
        'http', request, response, code, msg, hdrs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 533, in error
    return self._call_chain(*args)
           ~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 466, in _call_chain
[... 26 more lines not kept]
```

**Agent**

The resolved URL is single-use, so I'll go back through the public link on each range request.

**Agent calls Bash**

```bash
cd $TMPDIR/scr; sed -i 's/s.u=r.geturl()/s.u=u/' rz.py; python3 -I rz.py 'https://www.dropbox.com/scl/fi/lghvbni8j2fkcftu8bhrc/Data-and-Code.zip?rlkey=u2uvhy8emjamdloofcv2d6sap&dl=1' ../code/a 2>&1 | tail -80; ls ../code/a | wc -l
```

```
sharable code/Vanneste 2018/Code/sLoretaoutputFiles/913_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/sLoretaoutputFiles/914_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/boxplotCustom.m 690
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/classification_step.m 1767
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/import_for_weka.m 3165
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/New Result after 64 chanel and 1024 length.txt 29558
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/801_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/802_2_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/804_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/805_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/8060_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/806_2_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/8070_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/807_2_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/808_2_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/809_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/810_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code/Vanneste 2018/Code/wekaFiles/import to weka/outputFrom sLoreta/811_1_128_PD_REST-LogVoxW-sLorRoi.txt 1050
sharable code
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/a; ls | grep -v -E 'Vanneste|Yuvaraj' | grep -E '\.(m|md|txt)$' | grep -v -i sloreta | head -150; echo; grep -lE 'arburg|butter|filtfilt|designfilt' *.m | grep -v Vanneste | head -60
```

```
Dataset_IowaDataset_CodesForProcess_EEGProjectDataProcess_master_ImporterWithGUI.m
Dataset_IowaDataset_CodesForProcess_EEGProjectDataProcess_master_LICENSE.txt
Dataset_IowaDataset_CodesForProcess_EEGProjectDataProcess_master_OrganizerWithGUI.m
Dataset_IowaDataset_CodesForProcess_EEGProjectDataProcess_master_README.md
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_Contents.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_README.md
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_eeglab.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_eeglablicense.txt
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_abouteeglab.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_biosigpathfirst.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_biosigpathlast.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_cache.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_checkchanlocs.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_checkset.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_eval.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_getdatact.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_getversion.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_global.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_helpadmin.m
Dataset_IowaDataset_CodesForProcess_eeglab_current_eeglab2019_1_functions_adminfunc_eeg_helpgui.m
[... 176 more lines not kept]
```

**Agent**

The LEAPD method's code is there and settles the filter questions. Reading it now.

**Agent calls Bash**

```bash
cd $TMPDIR/code/a; p=sharable_code_Best_Channel_Selection_OptVer_Code_; ls -la $p* | awk '{print $5,$9}'; for f in FilterDataNewGeneralized YWcalculateGeneralized create_filter; do echo "#### $f"; cat $p$f.m; done; md5sum sharable_code_*create_filter.m sharable_code_*FilterDataNewG*.m; ls sharable_code_ValidationTests_Code_*; grep -lE 'svd|pca|princomp' $(ls sharable_code_*.m)
```

```
416 sharable_code_Best_Channel_Selection_OptVer_Code_FilterDataNewGeneralized.m
754 sharable_code_Best_Channel_Selection_OptVer_Code_PreFilterDataNewGeneralized.m
292 sharable_code_Best_Channel_Selection_OptVer_Code_YWcalculateGeneralized.m
3680 sharable_code_Best_Channel_Selection_OptVer_Code_arburg_ongpu.m
403 sharable_code_Best_Channel_Selection_OptVer_Code_best_channel_finder.m
507 sharable_code_Best_Channel_Selection_OptVer_Code_create_filter.m
714 sharable_code_Best_Channel_Selection_OptVer_Code_data_formatter.m
1003 sharable_code_Best_Channel_Selection_OptVer_Code_data_load.m
170 sharable_code_Best_Channel_Selection_OptVer_Code_data_splitter_CV.m
972 sharable_code_Best_Channel_Selection_OptVer_Code_file_load.m
3914 sharable_code_Best_Channel_Selection_OptVer_Code_hyperparameter_finder.m
2212 sharable_code_Best_Channel_Selection_OptVer_Code_hyperplane_classifier.m
979 sharable_code_Best_Channel_Selection_OptVer_Code_hyperplane_finder.m
977 sharable_code_Best_Channel_Selection_OptVer_Code_kfold_cv.m
3599 sharable_code_Best_Channel_Selection_OptVer_Code_lpf_smooth_x4.m
4486 sharable_code_Best_Channel_Selection_OptVer_Code_parfor_wait.m
580 sharable_code_Best_Channel_Selection_OptVer_Code_pca2.m
839 sharable_code_Best_Channel_Selection_OptVer_Code_training_test_get_fold.m
#### FilterDataNewGeneralized
%% calculate YW of N order then avg
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/a; p=sharable_code_Best_Channel_Selection_OptVer_Code_; q=sharable_code_ValidationTests_Code_; for f in ${p}hyperparameter_finder ${p}hyperplane_classifier ${p}hyperplane_finder ${p}pca2 ${p}kfold_cv ${p}training_test_get_fold ${p}PreFilterDataNewGeneralized ${q}combined_classifier ${q}performance_evaluation ${q}create_filter ${q}hyperplane_classifier; do echo "#### $f"; cat $f.m; echo; done; diff ${q}create_filter.m sharable_code_RealTimeTest_OptVer_Code_create_filter.m;  diff ${q}create_filter.m sharable_code_EyesOpenAnalysis_OptVer_Code_create_filter.m; grep -n butter *create_filter.m; grep -n filtfilt sharable*Filter*.m
```

```
#### sharable_code_Best_Channel_Selection_OptVer_Code_hyperparameter_finder
function []=hyperparameter_finder()

[EEG_UNM,~,Channel_location_UNM,~,~,FileNameNewMaxico]=file_load();
EEG_UIOWA=[];
Channel_location_UIOWA=[];
FileNameIowa=[];

is_normalized_projection=0;
kfdata=load('KfoldData.mat','KFoldData','KFoldUsedLabels');
KFoldData=kfdata.KFoldData;
KFoldUsedLabels=kfdata.KFoldUsedLabels;

allN=[2:10];
firstFiltercutoffs=[2.5];
secondFiltercutoffs=[8:1:14];

allchanfile=load('AllChannels.mat','common_channels');
common_channels=allchanfile.common_channels;
AllChanResult=cell(length(common_channels),1);
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re,math
t=open('paper/10.1016-j.prdoa.2025.100409.txt').read()
s=t[t.index('LOOCV Accuracy (%)\nC3'):t.index('##### Supplement: mmc2')].split('\n')[1:]
s=[x for x in s if x]; d=dict(zip(s[::2],map(float,s[1::2])))
from collections import Counter; print(len(d),Counter(d.values()),{k:d[k] for k in 'CP4 PO4 FCz P2 P5 CP2 FC5 F4 C1 P6 AFz AF7 Cz AF4 POz'.split()})
def chi(a,b,c,e,y):
    n=a+b+c+e; x=n*max(abs(a*e-b*c)-(n/2 if y else 0),0)**2/((a+b)*(c+e)*(a+c)*(b+e)); return math.erfc(math.sqrt(x/2))
print('sex p',chi(47,25,16,6,0),chi(47,25,16,6,1))
for k in range(40,52):
  p=k/57
  for j in (5,6,7): 
    m=(j/7+p)/2; sd=.5*math.sqrt(p*(1-p)/7*50/56)
    if abs(m-.83)<.006 and abs(sd-.07)<.006: print(j,k,m,sd)
print(41/44*100,28/30*100,43/44,37/44,36/44,32/44)
try:
    from scipy.stats import t as T
    for r in (.862,.832,.811,.798,.796): print(r,2*T.sf(r*math.sqrt(20/(1-r*r)),20))
except ImportError as e: print(e)
print([1-6*x/336 for x in (102,92)])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The numbers agree except in a few places, which I'll record: 93.33% can't occur with 44 subjects, and P6 and PO4 are described differently in the text and Table A1. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/jamshidi-2025.yaml <<'E'
# Claims for Jamshidi et al. (2025), "Linear predictive coding electroencephalography algorithms
# predict mortality in Parkinson's disease".
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the published open access article as Europe PMC serves it (PMC12719220, JATS), with its
# Methods and all three supplementary files (Table A1, single-channel accuracies; Table A2,
# hyperparameters; Supplementary Data 3, the mathematics of LEAPD). The equations of Supplementary
# Data 3 are images missing from the text file; their symbols were read from the images in the docx.
# The figures were not available, so no claim rests on a value readable only from a figure.
#
# Data the paper used, as it reports them: 94 patients with Parkinson's disease from the University of
# Iowa, 72 "living" and 22 "deceased" by chart review in 2023 to 2024; one resting-state EEG each,
# two minutes, medication ON, 64-channel actiCAP, 500 Hz, reference Pz; 59 channels kept (Pz, TP9,
# TP10, FT9 and FT10 excluded). Per patient also age, sex, disease duration, Hoehn-Yahr stage, UPDRS
# III, LEDD, MoCA and, for the deceased, the days from EEG to death. The archive's description says it
# shares the living or deceased label and no other clinical information. No data file was opened.
#
# Code: the paper promises "essential analysis codes" at narayanan.lab.uiowa.edu and OpenNeuro. On
# 2026-12-26 the lab's Datasets page had no entry for this paper, so its own analysis code was not
# found there. That page links the code of the earlier LEAPD paper that Supplementary Data 3 cites as
# [1] for the filter and the method (Anjum et al. 2020; http://bit.ly/2QD3N7j, "Data and Code.zip", no
# repository or commit; folders "sharable code/Best Channel Selection OptVer" and "ValidationTests").
# Only its source files were read. It is called "the 2020 code" below. It settles details this paper
# leaves out, but it is another paper's code, so where it differs from these Methods it is a variant.
#
# LEAPD, used by every EEG claim below ("the LEAPD method"):
#   1. Per channel, the signal is scaled to unit energy and band-pass filtered with a 6th-order
#      Butterworth filter (Supplementary Data 3). The 2020 code calls butter(6, band), as second-order
#      sections, and applies it forwards and backwards (create_filter.m, FilterDataNewGeneralized.m).
#      The scaling does not alter the LPC coefficients.
#   2. LPC coefficients of order n by Burg's method (Supplementary Data 3); the leading 1 is left out
#      (YWcalculateGeneralized.m). They are the subject's feature vector.
#   3. For each group, subtract the group's mean vector and take the first m principal directions by
#      SVD (Supplementary Data 3, Eq. 5 to 8). Mean and directions define the group's hyperplane.
#   4. The distance to a hyperplane is the norm of what is left of (vector - group mean) after its
#      projection on the m directions (Eq. 9; is_normalized_projection = 0 in the 2020 code).
#   5. Index = distance to living / (distance to living + distance to deceased) (Methods, LEAPD and
#      Feature Extraction; Eq. 10). Above 0.5 is deceased. The Methods put exactly 0.5 with the
#      deceased and Supplementary Data 3 with the living; this cannot matter in practice.
#   A tuple (low cutoff Hz, high cutoff Hz, LPC order, hyperplane dimension) gives the hyperparameters.
#
# Details the paper leaves open, with the readings it allows (named O1 to O6 in the criteria):
#   O1 Which 22 of the 72 living patients form the balanced 44. Reading (a): the selection the dataset
#      or its documentation marks, if any. Reading (b), when it marks none: random draws of 22 living
#      patients, the result being the median over draws, with the central 95% range and the paper's
#      value placed in it. Use 1,000 draws for fixed hyperparameters and at least 20 where the
#      hyperparameters are searched again (the numbers are this file's, not the paper's).
#   O2 Which 15 deceased and 15 living form the training 30. The text says it was drawn from the 44
#      and that participants were randomly apportioned. Readings as in O1; under (b), random splits
#      that leave 7 deceased and 57 living for testing.
#   O3 The search grid. Fixed by the paper: filter range 0.1 to 100 Hz, LPC order 2 to 10. Open: the
#      steps, and the range of the low cutoff. Reading (a): low cutoff 0.1 to 0.5 Hz in steps of 0.1
#      and high cutoff in steps of 1 Hz to 100 Hz, which holds every tuple the paper reports.
#      Reading (b): the same with low cutoffs of 1 Hz and up in steps of 1 Hz added. (b) contains (a),
#      so its best in-sample value cannot be worse. In both, dimensions 1 to order - 1 and bands wider
#      than 4 Hz, as in the 2020 code (hyperparameter_finder.m). Supplementary Data 3 names a 0.5 to
#      10 Hz range, which contradicts the Methods and the reported tuples; the Methods are followed.
#   O4 "Centered by subtracting their mean" (Methods). Reading (a): the group mean of each coefficient,
#      step 3 above (Supplementary Data 3, Eq. 5 and 7; 2020 code). Reading (b): each vector's own mean
#      over its coefficients is subtracted first, then step 3. (a) is the better supported.
#   O5 The two minutes used, if a recording is longer. Readings: (a) the recording as deposited;
#      (b) its first 120 s.
#   O6 Artifact handling beyond dropping channels (FASTER and pop_rejchan are named, with no settings,
#      and no other step). The signals are used as deposited, with the Pz reference kept.
# Where readings of O1 to O6 give different outcomes, docs/protocol.md, Reader, step 3 applies.
#
# Inconsistencies in the paper, recorded here and in the claims they touch: the lowest single-channel
# accuracy is 93.33% in the Results and 93.182% in Table A1 (only the second, 41 of 44, is possible with
# 44 subjects); P6 has 100% accuracy in the Results and 95.455% in Table A1; PO4 is a "top 5" channel
# but has 95.455% in Table A1; the class is called death "within 3 years", yet all 22 deceased are in
# it with a median time to death of 45 months (range 9 to 79), so the label tested is living or
# deceased at chart review; Table 1 and the Results differ on Hoehn-Yahr stage and LEDD.
schema_version: 2
paper: doi:10.1016/j.prdoa.2025.100409
claims:
- id: table1-deceased-older-more-severe
  statement: Deceased patients were older than living patients and had more advanced disease, with
    higher Hoehn-Yahr stage and higher UPDRS III motor scores.
  source: Results, Patient characteristics, paragraph 1; Table 1
  quote: "On average, the deceased group was older (median [range]: 72 [64–82] vs. 68 [57–82] years,
    p = 0.004) and had more advanced disease severity, evidenced by higher Hoehn-Yahr stage (2.5
    [1–6] vs. 1.8 [0–4], p = 0.002) and greater motor impairment, as assessed by UPDRS III (17.5
    [4–28] vs. 12 [1–26], p = 0.0004)"
  statistics:
  - about: age
    test: Mann-Whitney U
    p: 0.004
    n: 72 living and 22 deceased patients
  - about: Hoehn-Yahr stage
    test: Mann-Whitney U
    p: 0.002
    n: 72 living and 22 deceased patients
  - about: UPDRS III
    test: Mann-Whitney U
    p: 0.0004
    n: 72 living and 22 deceased patients
  expected:
  - quantity: median age, deceased
    value: 72
    tolerance: 7.2
    unit: years
  - quantity: median age, living
    value: 68
    tolerance: 6.8
    unit: years
  - quantity: median Hoehn-Yahr stage, deceased
    value: 2.5
    tolerance: 0.25
  - quantity: median UPDRS III, deceased
    value: 17.5
    tolerance: 1.75
  - quantity: median UPDRS III, living
    value: 12
    tolerance: 1.2
  criterion: Mann-Whitney U tests of the 72 living against the 22 deceased patients (Table 1), at the
    table's threshold of p < 0.05. The tests are taken as two-sided, a standard choice, as the paper
    does not say. Reproduced when all three measures are significantly higher in the deceased and the
    medians are within tolerance; partially reproduced when the direction and significance hold for
    one or two measures, or for all three with a median outside tolerance. The living group's
    Hoehn-Yahr stage is 2 in Table 1 and 1.8 in the Results, so it has no expected value and is
    reported against both.
- id: table1-deceased-lower-moca
  statement: Cognitive function was lower in the deceased group (median MoCA 23 against 26).
  source: Results, Patient characteristics, paragraph 1; Table 1
  quote: "Cognitive function was also significantly lower in the deceased group (MoCA: 23 [16–28] vs.
    26 [11–30], p = 0.009)"
  statistics:
  - test: Mann-Whitney U
    p: 0.009
    n: 72 living and 22 deceased patients
  expected:
  - quantity: median MoCA, deceased
    value: 23
    tolerance: 2.3
  - quantity: median MoCA, living
    value: 26
    tolerance: 2.6
  criterion: Mann-Whitney U test of living against deceased patients (Table 1), taken as two-sided, a
    standard choice. Reproduced when p < 0.05 with the deceased lower and both medians are within
    tolerance; partially reproduced when the test holds and a median is outside tolerance.
- id: table1-no-difference-duration-ledd-sex
  statement: The two groups did not differ significantly in disease duration, levodopa equivalent daily
    dose or sex distribution.
  source: Results, Patient characteristics, paragraph 1; Table 1
  quote: No significant differences were observed in disease duration in living group vs the deceased
    group (4 [0–24] vs. 5 [1–12] years, p = 0.15), levodopa equivalent daily dose (LEDD) (935.7
    [300–2075] vs. 798.8 [150–1700] mg/day, p = 0.18), or sex distribution (72.7 % vs. 65.3 % male,
    p = 0.53)
  statistics:
  - about: disease duration
    test: Mann-Whitney U
    p: 0.15
    n: 72 living and 22 deceased patients
  - about: LEDD
    test: Mann-Whitney U
    p: 0.18
    n: 72 living and 22 deceased patients
  - about: sex distribution
    test: Chi-square
    p: 0.53
    n: 72 living and 22 deceased patients
  criterion: A claim of absence, judged on the paper's tests (Table 1), Mann-Whitney U for disease
    duration and LEDD and Chi-square for sex, at p < 0.05. Reproduced when none of the three is
    significant, not reproduced when any is. The group medians and percentages are reported either
    way. Whether the Chi-square test used a continuity correction is not stated; both forms are
    shown and the uncorrected one is judged, being the closer to the printed p for the printed
    percentages (47 of 72 and 16 of 22 give 0.52 without and 0.70 with it). The LEDD values differ
    between the Results (935.7 and 798.8) and Table 1 (950 and 750), so neither is an expected value.
- id: fig1e-single-channel-loocv
  statement: In a balanced set of 22 deceased and 22 living patients, single-channel LEAPD classified
    mortality status with high leave-one-out accuracy at every one of 59 channels; most channels
    reached 100% and the lowest was about 93%.
  source: Results, Initial classification and truncation analysis, paragraph 1; Figure 1E;
    Supplementary Data 1, Table A1
  quote: Classification performance was assessed independently for each EEG channel, with most channels
    achieving 100 % accuracy and the lowest observed accuracy being 93.33 %, indicating strong
    discriminative power
  expected:
  - quantity: lowest leave-one-out accuracy over the 59 channels
    value: 93.182
    tolerance: 9.3182
    unit: "%"
  criterion: The LEAPD method, per channel, over the 59 channels, on 22 deceased and 22 living
    patients. For each channel the tuple giving the highest leave-one-out (LOOCV) accuracy on these
    same 44 subjects is found and that accuracy is the channel's value (Methods, LEAPD and Feature
    Extraction, paragraph 3, and LOOCV classification, paragraph 1). In each fold the held-out
    subject is left out of both hyperplanes. The value is thus the best in-sample one, as in the
    paper. Open details O1, O3, O4, O5 and O6. Reproduced when more than half of the 59 channels
    reach 100% (39 do in Table A1) and the lowest channel is within tolerance; partially reproduced
    when one of the two holds; not reproduced otherwise. Under O1 (b) both quantities are medians
    over draws. The expected lowest value is Table A1's (C3, 41 of 44); the 93.33% of the Results is
    not a possible value with 44 subjects and lies inside the tolerance. Each channel is also listed
    beside its value in Table A1.
- id: fig1f-truncation-top5
  statement: The five channels CP4, PO4, FCz, P2 and P5 kept strong classification performance when the
    recordings were cut to 90%, 66% and 50% of their length without optimizing the parameters again.
  source: Results, Initial classification and truncation analysis, paragraph 2; Figure 1F
  quote: The top 5 performing channels (CP4, PO4, FCz, P2, and P5) maintained strong classification
    performance across all truncation levels, as shown in the accuracy heatmap
  criterion: The LEAPD method on the 44 subjects with the reported tuples, CP4 (0.1, 79, 10, 1), PO4
    (0.1, 17, 3, 1), FCz (0.1, 33, 7, 1), P2 (0.1, 84, 5, 1) and P5 (0.2, 61, 9, 1), and leave-one-out
    accuracy at 100%, 90%, 66% and 50% of the recording, cut from its end (Methods, LOOCV
    classification, paragraph 2). The Methods keep "the previously optimized hyperparameters and
    hyperplanes" at each level. How this joins with LOOCV is open. Readings, (T1) the hyperplanes come
    from the full-length data of the other 43 subjects and the held-out subject is truncated; (T2)
    they come from the full-length data of all 44, so the subject tested is in them; (T3) they are
    built again from the truncated data of the other 43, which the Results allow ("without
    re-optimizing LEAPD parameters") but the Methods do not. T1 is the best supported. Whether data
    are cut before or after filtering is also open; both are run, before being the main one since
    the test stands for an interrupted recording. "Strong" is given no threshold; the lowest accuracy
    the text reports for these channels is 72.7% (P5 at 50%), so the bound used is that value less
    10%, 65.4%. Reproduced when all five channels are at or above 65.4% at every level; partially
    reproduced when three or four are; not reproduced otherwise. Open details O1, O4, O5 and O6. The
    values of CP4, PO4 and P2 are printed only in the heatmap and were not read. PO4 has 95.455% at
    full length in Table A1, below 39 other channels, so why it is in the top 5 is not clear.
- id: fig1f-fcz-truncation
  statement: Channel FCz classified with 100.0%, 97.7%, 84.1% and 81.8% accuracy when 100%, 90%, 66% and
    50% of the recording was kept.
  source: Results, Initial classification and truncation analysis, paragraph 2; Figure 1F
  quote: FCz achieved 100.0 %, 97.7 %, 84.1 %, and 81.8 % accuracy at 100 %, 90 %, 66 %, and 50 % data
    retention, respectively
  expected:
  - quantity: FCz accuracy, 100% of the data
    value: 100.0
    tolerance: 10.0
    unit: "%"
  - quantity: FCz accuracy, 90% of the data
    value: 97.7
    tolerance: 9.77
    unit: "%"
  - quantity: FCz accuracy, 66% of the data
    value: 84.1
    tolerance: 8.41
    unit: "%"
  - quantity: FCz accuracy, 50% of the data
    value: 81.8
    tolerance: 8.18
    unit: "%"
  criterion: As in fig1f-truncation-top5, with the reported tuple FCz (0.1, 33, 7, 1), the same
    readings T1 to T3 and the same open details. Reproduced when all four accuracies are within
    tolerance; partially reproduced when the full-length one and at least one truncated one are; not
    reproduced otherwise. If the reported tuple fails at full length, the result with a tuple found
    again on the 44 subjects (O3) is shown as a variant.
- id: fig1f-p5-truncation
  statement: Channel P5 classified with 100%, 100%, 81.8% and 72.7% accuracy when 100%, 90%, 66% and 50%
    of the recording was kept.
  source: Results, Initial classification and truncation analysis, paragraph 2; Figure 1F
  quote: P5 sustained performance with 100 %, 100 %, 81.8 %, and 72.7 % accuracy
  expected:
  - quantity: P5 accuracy, 100% of the data
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: P5 accuracy, 90% of the data
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: P5 accuracy, 66% of the data
    value: 81.8
    tolerance: 8.18
    unit: "%"
  - quantity: P5 accuracy, 50% of the data
    value: 72.7
    tolerance: 7.27
    unit: "%"
  criterion: As in fig1f-truncation-top5, with the reported tuple P5 (0.2, 61, 9, 1), the same readings
    T1 to T3 and the same open details. Reproduced when all four accuracies are within tolerance;
    partially reproduced when the full-length one and at least one truncated one are; not reproduced
    otherwise. If the reported tuple fails at full length, the result with a tuple found again on the
    44 subjects (O3) is shown as a variant.
- id: fig2ab-p5-truncation-auc
  statement: The LEAPD indices of deceased and living patients at P5 stayed distinct as the data were
    shortened, with ROC areas of 1.00 at 100% and 90% of the data, 0.89 at 66% and 0.74 at 50%.
  source: Results, Initial classification and truncation analysis, paragraph 3; Figure 2A and 2B
  quote: the distributions between the deceased and living groups remained distinct even as the EEG data
    were reduced. The corresponding ROC curves ( Fig. 2b ) show AUCs of 1.00 (100 % and 90 %
    truncation), 0.89 (66 %), and 0.74 (50 %)
  depends_on:
  - fig1f-p5-truncation
  expected:
  - quantity: P5 AUC, 100% of the data
    value: 1.0
    tolerance: 0.1
  - quantity: P5 AUC, 90% of the data
    value: 1.0
    tolerance: 0.1
  - quantity: P5 AUC, 66% of the data
    value: 0.89
    tolerance: 0.089
  - quantity: P5 AUC, 50% of the data
    value: 0.74
    tolerance: 0.074
  criterion: The area under the ROC curve of the 44 indices behind fig1f-p5-truncation, deceased as the
    positive class with higher indices (Methods, Performance metrics and LEAPD and Feature
    Extraction), at each length and under the same readings. Reproduced when all four areas are within
    tolerance; partially reproduced when the full-length one and at least one truncated one are; not
    reproduced otherwise. The paper gives no test for "distinct"; the median index of each group is
    reported at each length.
- id: oos-five-channel-accuracy
  statement: With parameters and hyperplanes from a separate training set of 30 patients, a five-channel
    LEAPD classifier (CP2, FC5, F4, PO4, CP4) reached a mean accuracy of 83% (SD 7%) over 10,000
    balanced comparisons of 7 deceased with 7 randomly chosen living patients not used in training.
  source: Results, Out-of-Sample Classification, 7-vs-7 testing, paragraph 2
  quote: A 5-channel combination (CP2, FC5, F4, PO4, CP4) was evaluated across all 10,000 randomized
    7-vs-7 comparisons, yielding a mean classification accuracy of 83 % with a standard deviation of
    7 %
  expected:
  - quantity: mean accuracy over the 10,000 comparisons
    value: 83
    tolerance: 7
    unit: "%"
  criterion: The LEAPD method on 15 deceased and 15 living patients for training; the other 7 deceased
    and 57 living for testing. For each of the five channels the two hyperplanes come from the 30
    training subjects, and a test subject's index is the geometric mean of its five channel indices
    (Methods, LEAPD and Feature Extraction, paragraph 3), deceased at 0.5 or more. The 7 deceased are
    fixed and 7 of the 57 living are drawn at random 10,000 times; accuracy is averaged over the draws
    (Methods, Five-Channel classification, paragraph 2). The tolerance is the paper's own SD. The
    training set is open (O2), and so is where the tuples come from once it is unknown. Readings,
    (P1) the reported tuples of Supplementary Table A2, CP2 (0.1, 44, 9, 4), FC5 (0.1, 6, 3, 2), F4
    (0.3, 40, 9, 1), PO4 (0.1, 17, 3, 1) and CP4 (0.1, 79, 10, 1), with only the hyperplanes built
    from each training set; (P2) the tuples of these five channels searched again on each training
    set for the highest leave-one-out accuracy (O3), which keeps the paper's separation of training
    from testing. Under O2 (b), P1 is not strictly out of sample, since the tuples were chosen on
    patients who may fall in the test set, and the notes must say so. How the five channels were
    chosen ("best-performing") is not stated, nor whether test data were used; choosing them again
    on each training set is a variant, if run. Under O2 (b), use 1,000 splits for P1 and at least 20
    for P2. Reproduced when the mean accuracy (the median over splits) is within tolerance; partially
    reproduced when it is not but at least 95% of splits have a mean accuracy above 50%; not
    reproduced otherwise. Open details O4, O5 and O6 also apply. Reported as well, the SD over the
    10,000 comparisons beside the paper's 7%, sensitivity and specificity, and the place of 83% in the
    distribution over splits. Variant, the 2020 code combines channels by the geometric mean g of
    index / (1 - index), then takes g / (1 + g) (combined_classifier.m).
- id: fig2cd-oos-five-channel-auc
  statement: Out of sample, the five-channel LEAPD indices of deceased and living patients remained well
    separated, with an area under the ROC curve of 0.80.
  source: Results, Out-of-Sample Classification, 7-vs-7 testing, paragraph 2; Figure 2C and 2D
  quote: the LEAPD indices remained well separated between the deceased and living groups. The
    corresponding ROC curve in Fig. 2d demonstrates strong discriminative performance, with an AUC of
    0.80 for the 5-channel classifier
  depends_on:
  - oos-five-channel-accuracy
  expected:
  - quantity: AUC of the five-channel classifier, out-of-sample data
    value: 0.80
    tolerance: 0.08
  criterion: The area under the ROC curve of the five-channel indices of oos-five-channel-accuracy, under
    the same readings and open details. The curve can be read as (a) that of the 7 deceased and all 57
    living test patients, or (b) the mean over the 10,000 comparisons of 7 with 7 (Methods,
    Five-Channel classification, paragraph 2). The two agree up to sampling error, as (a) is what (b)
    estimates. Reproduced when the area (the median over splits under O2 (b)) is within tolerance;
    partially reproduced when it is not but at least 95% of splits have an area above 0.5; not
    reproduced otherwise. The medians of the two groups' indices are reported.
- id: corr-top5-time-to-death
  statement: Among the 22 deceased patients, higher LEAPD indices went with shorter time from EEG to
    death; the five strongest channels were F4, AFz, AF7, Cz and AF4, with Spearman's rho from -0.862
    to -0.796.
  source: Results, Correlation between LEAPD indices and survival duration, paragraph 1
  quote: The 5 channels with the strongest negative correlations were F4 (ρ = –0.862, p = 1.49 × 10 −6 ),
    AFz (ρ = –0.832, p = 1.24 × 10 −6 ), AF7 (ρ = –0.811, p = 4.93 × 10 −6 ), Cz (ρ = –0.798, p = 1.11
    × 10 −5 ), and AF4 (ρ = –0.796, p = 1.26 × 10 −5 )
  statistics:
  - about: F4
    test: Spearman's rank correlation
    statistic: rho = -0.862
    p: 1.49e-6
    n: 22 deceased patients
  - about: AFz
    test: Spearman's rank correlation
    statistic: rho = -0.832
    p: 1.24e-6
    n: 22 deceased patients
  - about: AF7
    test: Spearman's rank correlation
    statistic: rho = -0.811
    p: 4.93e-6
    n: 22 deceased patients
  - about: Cz
    test: Spearman's rank correlation
    statistic: rho = -0.798
    p: 1.11e-5
    n: 22 deceased patients
  - about: AF4
    test: Spearman's rank correlation
    statistic: rho = -0.796
    p: 1.26e-5
    n: 22 deceased patients
  expected:
  - quantity: Spearman's rho, F4
    value: -0.862
    tolerance: 0.0862
  - quantity: Spearman's rho, AFz
    value: -0.832
    tolerance: 0.0832
  - quantity: Spearman's rho, AF7
    value: -0.811
    tolerance: 0.0811
  - quantity: Spearman's rho, Cz
    value: -0.798
    tolerance: 0.0798
  - quantity: Spearman's rho, AF4
    value: -0.796
    tolerance: 0.0796
  criterion: The LEAPD method. Each deceased patient is left out in turn, the hyperplanes are built from
    the other 21 deceased and all 22 living patients, and the index of the one left out is computed;
    Spearman's rho is taken between the 22 indices and the days from EEG to death (Methods,
    Correlation analysis, paragraph 1). The reported tuples are used, F4 (0.3, 36, 10, 5), AFz (0.4,
    29, 4, 3), AF7 (0.2, 10, 9, 8), Cz (0.3, 25, 6, 4) and AF4 (0.2, 11, 10, 6), which the paper chose
    on these same patients for the most negative rho. Reproduced when all five values are within
    tolerance; partially reproduced when all five are negative with p < 0.05 but not all are within
    tolerance; not reproduced otherwise. Open details O1 (it changes the living hyperplane), O4, O5
    and O6. A tuple found again on the data (O3) is a variant. Whether these five rank first needs
    the search of corr-all-channels and is reported there. The printed p for F4 is larger than for
    AFz although its rho is stronger with the same n, so the p-values are not used in the criterion.
- id: corr-all-channels
  statement: Most EEG channels showed strong negative correlations between LEAPD index and time to death,
    and even the weakest, at POz, had a Spearman's rho of -0.59.
  source: Results, Correlation between LEAPD indices and survival duration, paragraphs 1 and 2
  quote: Most EEG channels exhibited strong negative correlations, supporting the hypothesis that higher
    LEAPD indices are associated with shorter survival durations. ... even the weakest correlation
    across all channels (observed at POZ) was still substantial (ρ = –0.59)
  expected:
  - quantity: weakest (least negative) Spearman's rho over the 59 channels
    value: -0.59
    tolerance: 0.059
  criterion: As in corr-top5-time-to-death, for each of the 59 channels, with the tuple that gives that
    channel the most negative rho on these same patients (Methods, Correlation analysis, paragraphs 1
    and 2). A claim about how strong the correlations are at least, so a weakest rho more negative
    than the expected value also meets it. Reproduced when the least negative rho over channels is
    -0.531 or below (-0.59 less 10%); partially reproduced when more than half of the channels are at
    -0.531 or below; not reproduced otherwise. Open details O1, O3, O4, O5 and O6. The weakest channel
    and the five strongest are named beside the paper's.
- id: corr-out-of-sample
  statement: With parameters and hyperplanes from the training set of 30, the LEAPD index of the 7
    remaining deceased patients correlated negatively with time to death at channels C1 (rho -0.821)
    and P6 (rho -0.642).
  source: Results, Correlation between LEAPD indices and survival duration, paragraph 2
  quote: In the out-of-sample correlation analysis, channel C1 yielded ρ = –0.821, and P6 showed ρ =
    –0.642
  expected:
  - quantity: out-of-sample Spearman's rho, C1
    value: -0.821
    tolerance: 0.0821
  - quantity: out-of-sample Spearman's rho, P6
    value: -0.642
    tolerance: 0.0642
  criterion: The LEAPD method with hyperplanes from 15 deceased and 15 living patients, and Spearman's rho
    between index and time to death over the 7 deceased not in training (Study design, paragraph 4;
    Methods, Correlation analysis, paragraph 4). The training set is open (O2). Readings for the
    tuples, (P1) the reported ones, C1 (0.1, 11, 2, 1) and P6 (0.5, 18, 6, 1); (P2) those searched
    again on each training set for the most negative rho (O3). How rho is computed inside the
    training set is not stated for this analysis; leave-one-out over its 15 deceased, as in the
    analysis of 22, is the reading the text supports. Under O2 (b), with 1,000 splits for P1 and at
    least 20 for P2, the value is the median over splits. Reproduced when both values are within
    tolerance; partially reproduced when both are negative and at least one is outside tolerance; not
    reproduced otherwise. The paper gives no p-value, and does not say how these two channels were
    chosen or what the other 57 gave; all 59 are to be shown under P2. Open details O4, O5 and O6 also
    apply.
- id: corr-channels-loocv-accuracy
  statement: Channels whose index correlates strongly with time to death also classify almost without
    error, C1, AFz, AF7, AF4 and P6 with 100% leave-one-out accuracy and F4 and Cz with 97.727%.
  source: Results, Correlation between LEAPD indices and survival duration, paragraph 3
  quote: Among these channels with high correlation, several, viz C1, AFz, AF7, AF4 and P6 exhibit 100 %
    LOOCV accuracy. Even the F4 and Cz have an accuracy of 97.727 %
  depends_on:
  - fig1e-single-channel-loocv
  expected:
  - quantity: leave-one-out accuracy, lowest of C1, AFz, AF7, AF4 and P6
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: leave-one-out accuracy, F4
    value: 97.727
    tolerance: 9.7727
    unit: "%"
  - quantity: leave-one-out accuracy, Cz
    value: 97.727
    tolerance: 9.7727
    unit: "%"
  criterion: The leave-one-out accuracies of these seven channels from fig1e-single-channel-loocv, with
    tuples chosen for accuracy, since the Methods train separately for classification and correlation
    (Correlation analysis, paragraph 5) and Table A1 gives the same values for all of them but P6. The
    text could also be read as the accuracy at the tuples chosen for correlation (those in
    corr-top5-time-to-death and corr-out-of-sample); this second reading is run too. Reproduced when
    all seven channels are within tolerance; partially reproduced when at least four are; not
    reproduced otherwise. Table A1 gives P6 95.455%, not 100%; both are inside the tolerance.
- id: corr-adjusted-for-covariates
  statement: The correlations between LEAPD index and time to death stayed virtually unchanged after
    adjusting separately for age, UPDRS III score and MoCA score.
  source: Results, Correlation between LEAPD indices and survival duration, paragraph 3
  quote: After adjusting each correlation value separately for age, UPDRS III score, and MoCA score,
    correlations remained virtually unchanged
  depends_on:
  - corr-top5-time-to-death
  criterion: Partial Spearman correlations between index and time to death over the 22 deceased patients,
    controlling for one covariate at a time (Methods, Correlation analysis, paragraph 3; Results,
    "separately"). The paper gives no adjusted values and no bound for "virtually unchanged"; the
    registry's usual 10% of the unadjusted rho is used. Which channels are meant ("each correlation
    value") is open. Readings, (a) the five of corr-top5-time-to-death; (b) all 59 of
    corr-all-channels. Reproduced when every adjusted rho is within 10% of its unadjusted value;
    partially reproduced when every one stays negative with p < 0.05 but some move by more than 10%;
    not reproduced otherwise. Partial correlation is computed on ranks, the standard form for
    Spearman's rho.
- id: corr-five-channel-set
  statement: The five channels of the most accurate combination also correlated with time to death, with
    rho of -0.6861 at CP2, -0.6793 at FC5, -0.8622 at F4, -0.7516 at PO4 and -0.7369 at CP4.
  source: Results, Correlation between LEAPD indices and survival duration, paragraph 3
  quote: "The five channels whose combination yielded highest accuracy, the correlations were CP2:
    –0.6861, FC5: –0.6793, F4: –0.8622, PO4: –0.7516 and CP4: –0.7369"
  expected:
  - quantity: Spearman's rho, CP2
    value: -0.6861
    tolerance: 0.06861
  - quantity: Spearman's rho, FC5
    value: -0.6793
    tolerance: 0.06793
  - quantity: Spearman's rho, F4
    value: -0.8622
    tolerance: 0.08622
  - quantity: Spearman's rho, PO4
    value: -0.7516
    tolerance: 0.07516
  - quantity: Spearman's rho, CP4
    value: -0.7369
    tolerance: 0.07369
  criterion: Computed as in corr-top5-time-to-death over the 22 deceased patients. The tuples are not
    given except for F4 (0.3, 36, 10, 5). Readings, (a) for each channel the tuple with the most
    negative rho on these patients (O3), which the Methods prescribe for correlation (Correlation
    analysis, paragraph 5) and which F4's value, equal to that of the top-five list, supports; (b) the
    classification tuples of Supplementary Table A2. (a) is the best supported. Reproduced when all
    five values are within tolerance; partially reproduced when all five are negative with p < 0.05
    but not all are within tolerance; not reproduced otherwise. Open details O1, O4, O5 and O6.
E
python tools/claims_check.py claims/jamshidi-2025.yaml paper/10.1016-j.prdoa.2025.100409.txt
grep -nP '—|\brather\b' claims/jamshidi-2025.yaml; git status --short | head
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/jamshidi-2025.yaml'))['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected')))
for x in c:
  if 'e-' in str([s['p'] for s in x.get('statistics',[])]): print([type(s['p']) for s in x['statistics']])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/full length in Table A1, below 39 other channels, so/full length in Table A1, below 54 other channels, so/' claims/jamshidi-2025.yaml; grep -c 'below 54' claims/jamshidi-2025.yaml
python tools/claims_check.py claims/jamshidi-2025.yaml paper/10.1016-j.prdoa.2025.100409.txt; git status --short claims papers docs tools; rm -rf $TMPDIR/code $TMPDIR/scr $TMPDIR/s $TMPDIR/h.html $TMPDIR/p.html
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jamshidi-2025.yaml` with 16 claims. The quote checker reports 0 problems, and nothing is committed.

## Text read
- **Paper:** the published open-access article (PMC12719220), including the Methods and all three supplements. The text file drops the equations of Supplement 3, so I recovered their symbols from the images in the docx.
- **Paper's own code:** not found. The lab's Datasets page has no entry for this paper.
- **Earlier code:** that page does link the code of the 2020 LEAPD paper, which the supplement cites for the method. I read only its source files, not its recordings. It settles the zero-phase filtering, the distance formula and the range of hyperplane dimensions. Where it differs from this paper's Methods, it is named as a variant.

## Counts

| | Claims |
|---|---|
| Total | 16 |
| With quotes | 16 |
| With statistics | 4 (12 p-values) |
| With criteria | 16 |
| With expected values | 13 |

## Details left open, and the readings named
- **Which 22 living patients form the 44, and which 30 form the training set:** the dataset's own marking if there is one, otherwise random draws.
- **Search grid steps and low cutoffs:** 0.1 to 0.5 Hz, or the same plus 1 Hz and up.
- **"Centered by subtracting their mean":** the group mean, or each vector's own mean first.
- **Two-minute segment:** the recording as deposited, or its first 120 s.
- **Artifact handling:** no settings are given, so the signals are used as deposited.
- **Truncation hyperplanes:** full-length data from the other 43 subjects, from all 44, or rebuilt from truncated data. Cutting before or after filtering is also open.
- **Out-of-sample tuples:** the reported ones, or searched again on each training set. With random splits, the reported ones are not strictly out of sample.
- **Out-of-sample AUC:** over 7 deceased and 57 living, or the mean over the 7-vs-7 draws.
- **"Virtually unchanged" correlations:** the top five channels, or all 59. The 10% bound is the registry's.
- **Accuracy of the strongly correlating channels:** at the tuples chosen for accuracy, or those chosen for correlation.
- **Tuples behind the five-channel correlations:** searched again, or those of Table A2.

The rules for summarising random draws, the number of draws and the thresholds for partial reproduction are mine, not the paper's.

## Missing from the paper
- Subject lists for the 44 and the 30, and how the five channels were chosen.
- Adjusted correlation values, and p-values for the out-of-sample correlations.
- The figures were not supplied, so the truncation accuracies of CP4, PO4 and P2 were not read.
- **Dataset limit:** the archive's description says only the living or deceased label is shared. The three clinical claims and six time-to-death claims may therefore not be testable.

## Inconsistencies recorded in the file
- The lowest accuracy is 93.33% in the text and 93.182% in Table A1. Only the second is possible with 44 subjects.
- P6 has 100% accuracy in the text and 95.455% in Table A1.
- PO4 is called a top-five channel but has 95.455% in Table A1.
- The Hoehn-Yahr and LEDD values differ between Table 1 and the text.
- Mortality is called "3-year", but the median time to death is 45 months.
- The p-value for F4 is larger than for AFz, although its correlation is stronger.

## End of run

25 turns, 6 minutes, $1.84 at API prices, result: success.
