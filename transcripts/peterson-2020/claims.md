# peterson-2020 · claims · run 51922625273

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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
ls -laR paper | head -30; ls claims | head -50; wc paper/*.txt; grep -n "^#" docs/protocol.md; cat schemas/claims.schema.json
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.heliyon.2020.e03425.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -60 claims/alasfour-2024.yaml; ls papers papers/datasets 2>/dev/null | grep -i -A2 -B2 peterson; cat papers/datasets/peterson-2020.yaml; grep -rl ds003810 --include=*.yaml --include=*.json --include=*.md . | head
```

```
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
# figures (per-feature accuracies, confidence intervals, the finite chance level, the
# per-participant matrices and curves) are not known here.
#
# Code read. None. The paper links no analysis code and names no software or toolbox.
#
# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
# Post-surgical days 3 to 7 only. ECoG at 1 kHz, preprocessed as in AJILE12 (median removed,
[... 61 more lines not kept]
```

**Agent**

The full text has its Methods and no supplement is cited. Next is the paper's linked code.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/code" && git clone -q https://github.com/vpeterson/MI-OpenBCI "$TMPDIR/code/r" 2>&1 | tail -5; cd "$TMPDIR/code/r" && git log --format='%H %ad %s' | head -20 && git ls-files | head -100 && head -c 6000 README*
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003810.yaml; grep -n -A12 -i "ds003810" papers/manifest.yaml targets/openneuro.json | head -60
```

```
57b4c04fd9f3d02bac85380cd86ddbad74973000 Thu Mar 3 14:50:51 2022 -0300 Update CITATION.cff
f824b06aa78cc3b03a919c4d76367c30058e6d88 Thu Mar 3 14:35:51 2022 -0300 Update CITATION.cff
c1f40d5cdeb2e448efc1fc7b5bf7535f3f554d06 Thu Mar 3 12:31:54 2022 -0500 adding citation
35df30d158998e1a65d4678ad4be5e331ebbd6fd Tue Mar 2 15:19:13 2021 -0300 Update README.md
5778daea8a200265e7c44d4da50c176d53a7b672 Tue Mar 2 15:18:13 2021 -0300 add url to database
cbe5cd843994cd7e19c222b47fec859d79c2029f Wed Mar 18 12:49:20 2020 -0300 Update Format info
ed618e4e95e0f2412bba29597b15093152407450 Wed Mar 18 12:47:41 2020 -0300 Update EEG general info
8f4492e4a104aa3f5275f63d51ce7537fbf6e1d7 Wed Mar 18 12:43:30 2020 -0300 Update ExtractTrialsMI.m
9e4bff68758c2aa7fa7de508f515c3b45756a452 Wed Mar 18 12:40:39 2020 -0300 Update EMG general info
d774108ef98710cafdcdc40c1ad34f77a5a1e1e3 Tue Mar 17 20:19:07 2020 -0300 Update README.md
ad3ea90d9959e1864c58470c4b642848c67762a5 Tue Mar 17 20:18:26 2020 -0300 Rename Info to EMG general info
1c13aa9614877a6e55934dc6291042e37a4b232c Tue Mar 17 20:17:51 2020 -0300 Update and rename info to Format info
bef20d7020cd735f8911a79a8cb536ae8cfb48b3 Tue Mar 17 20:16:17 2020 -0300 Rename Info to EEG general info
7ba900c65b749fef299aea3233b44c10164be80f Tue Mar 17 20:15:19 2020 -0300 Update Info
6e493038dc94ac21c2dd932bee6d7b0980e5aa34 Tue Mar 17 15:52:43 2020 -0300 Update README.md
7720d6d4f4e128a7cbe23e75f1868d2faf862599 Tue Mar 17 15:48:41 2020 -0300 Update Info
c08c6c15fd51602359d1ae08e8894b9682585230 Tue Mar 17 11:38:32 2020 -0300 Add files via upload
945179e7d5547dc85034bd5fa61bf280d3a882e4 Tue Mar 17 10:15:01 2020 -0300 Add files via upload
74fbc3e892e68b3cbd56ab6d3c3b8efcd814fc07 Tue Mar 17 10:06:20 2020 -0300 Add files via upload
61475e021ff3013e11329742deb9eb9535c48557 Tue Mar 17 09:10:34 2020 -0300 Add files via upload
[... 124 more lines not kept]
```

```
# Whether each paper OpenNeuro:ds003810 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003810
date: '2026-12-26'
papers:
- doi: 10.1016/j.heliyon.2020.e03425
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: >-
    The dataset is the paper's low-cost OpenBCI EEG set, with the same authors, 10 subjects,
    dominant-hand grasp imagery against rest, and runs RUN0 to RUN4, and its
    metadata asks users to cite this paper. The file list shows EEG recordings only, so the
[... 43 more lines not kept]
```

**Agent**

The repository also holds the raw recordings, so I'll open only its code and general documentation, not the data files.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/r" && git ls-files | grep -vE '^(EEG data/Raw data/S|EMG Data/S)'; for f in "EEG data/EEG general info" "EEG data/Raw data/Format info" "EMG Data/EMG general info"; do echo "=== $f"; cat "$f"; done; git ls-files -z | grep -zE '\.(m|py|lua)$' | while IFS= read -r -d '' f; do echo "=== $f $(wc -l <"$f")"; done; git log --oneline | wc -l; git log --diff-filter=D --name-only --format= | grep -E '\.m$' | sort -u
```

```
CITATION.cff
EEG data/EEG general info
EEG data/Raw data/Format info
EMG Data/EMG general info
LICENSE
Matlab files/EEG processing/ExtractTrialsMI.m
Matlab files/EEG processing/GenerateData.m
Matlab files/EEG processing/info
Matlab files/EMG processing/ConvertEMGFiles.m
Matlab files/EMG processing/DetectEMGActivation.m
Matlab files/EMG processing/EMGdetect.m
Matlab files/EMG processing/EnvelopeEMG.m
Matlab files/EMG processing/ExtractRestEMG.m
Matlab files/EMG processing/ExtractTrialsEMG.m
Matlab files/EMG processing/filterRawEMG.m
Matlab files/EMG processing/info
Matlab files/info
OpenViBe Scenarios/Channels-names
OpenViBe Scenarios/info
OpenViBe Scenarios/mi-0-signal-monitoring.xml
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && for u in https://github.com/ProMABLab/Database-MIOpenBCI https://api.github.com/users/vpeterson/repos?per_page=100 https://api.github.com/orgs/ProMABLab/repos https://api.github.com/users/ProMABLab/repos; do echo "== $u"; curl -sL -m 30 "$u" | grep -oE '"full_name": "[^"]+"|<title>[^<]+' ; done
```

```
== https://github.com/ProMABLab/Database-MIOpenBCI
<title>GitHub - ProMABLab/Database-MIOpenBCI · GitHub
== https://api.github.com/users/vpeterson/repos?per_page=100
"full_name": "vpeterson/gsda"
"full_name": "vpeterson/icn"
"full_name": "vpeterson/MI-OpenBCI"
"full_name": "vpeterson/mne-python"
"full_name": "vpeterson/otda-mibci"
"full_name": "vpeterson/OV-OBCI"
== https://api.github.com/orgs/ProMABLab/repos
"full_name": "ProMABLab/Database-MIOpenBCI"
== https://api.github.com/users/ProMABLab/repos
"full_name": "ProMABLab/Database-MIOpenBCI"
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/r" && for f in "Matlab files/EEG processing/"*.m "Matlab files/EMG processing/"*.m "Matlab files/EEG processing/info" "Matlab files/EMG processing/info" "Matlab files/info" "OpenViBe Scenarios/motor-imagery-bci-graz-stimulator.lua" "OpenViBe Scenarios/info" "OpenViBe Scenarios/Channels-names"; do echo "=== $f"; cat "$f"; echo; done
```

```
=== Matlab files/EEG processing/ExtractTrialsMI.m
function [DataEEG, elecIndex]=ExtractTrialsMI(archive, opt, verbose)
%--------------------------------------------------------------------------
%Extract EEG trials from the data that have been converted from ov to mat. 
% for MI. We are using only two type of codes:
% 770-rigth hand (MI)
% 772-tonge (REST)

%outputs:
%data: a N x C x M matrix, where M is the number of observations (trials,
%epochs), N is the number of samples and C is the number of channels. 
%label: a M x 1 vector containing class labels. 1=MI, 2=REST. 

%inputs:
%archive: string. Name (if needed, with the direction) of the archive where the
%data in mat format is located. 
%opt: struct containing the options for the pre-processing steps. 
%If opt is empty or is not given then the default options are used:

%opt.filt.make=1; 1=do Butterworth filter, 0=do not filter, raw data
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && for r in gsda OV-OBCI otda-mibci; do git clone -q --filter=blob:none --no-checkout https://github.com/vpeterson/$r $r; echo "== $r"; git -C $r log -1 --format='%H %ad'; git -C $r ls-tree -r --name-only HEAD | head -60; git -C $r show HEAD:README.md | head -60; done; git clone -q --filter=blob:none --no-checkout https://github.com/ProMABLab/Database-MIOpenBCI db; git -C db log -1 --format='%H %ad'; git -C db ls-tree -r --name-only HEAD | head -40; git -C db show HEAD:README.md
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; curl -sL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22penalized%20time-frequency%20band%20common%20spatial%20pattern%22&format=json&resultType=core" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('title'),r.get('doi'),r.get('isOpenAccess'),r.get('pubYear')); print(r.get('abstractText','')[:1500])"; curl -s -m 30 -o /dev/null -w '%{http_code}\n' https://sites.google.com/site/fabienlotte/research/code-and-softwares; curl -s -m 30 -L "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7056654/fullTextXML" | grep -oE '<graphic[^>]*>|<ref id="[^"]*26".{0,900}' | head -30
```

```
== gsda
ff7c693298c6fa6d40e13fe126e57e0cf6924fc9 Thu Apr 13 10:42:14 2017 +0200
BasicLDA.m
BestBeta.m
EEGdata.mat
Example_sda_gsda.m
LDAClassify.m
LICENSE
README.md
compare.m
gslda.m
indKfold.mat
kld.m
spasm/center.m
spasm/choldelete.m
spasm/cholinsert.m
spasm/elasticnet.m
spasm/example_elasticnet.m
spasm/example_forwardselection.m
spasm/example_lar.m
[... 199 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; cat gsda/README.md 2>/dev/null; for f in Example_sda_gsda.m gslda.m BasicLDA.m LDAClassify.m BestBeta.m kld.m; do echo "=== $f"; git -C gsda show HEAD:$f; done; grep -rn -i kviq "r/OpenViBe Scenarios" r/README.md "r/Matlab files" | head
```

```
=== Example_sda_gsda.m
clear all
close all
clc

addpath(genpath('spasm'));
%% set parameters
dim=32;
channel=1:10;
time=0:1/dim:1-1/dim;
Delta=logspace(0, -6, 10);
CantChannels=10;
stop=round(0.2*dim*CantChannels);

method={'SDA','GSDA'};     

load('EEGdata');
     
  N=size(Datos, 1);
  kfold=3;
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; python3 - <<'E'
import re
t=open('r/OpenViBe Scenarios/mi-1-acquisition.xml',errors='replace').read()
for b in re.findall(r'<Box>.*?</Box>',t,re.S):
    n=re.search(r'<Name>(.*?)</Name>',b,re.S)
    s=re.findall(r'<Setting>.*?<Name>(.*?)</Name>.*?<Value>(.*?)</Value>',b,re.S)
    print(n and n.group(1),[(x,y[:70]) for x,y in s][:14])
E
python3 - <<'E'
from math import comb
for n in (150,160):
    c=0
    for k in range(n+1):
        c+=comb(n,k)/2**n
        if c>=.95: print(n,k,100*k/n);break
E
curl -sL -m 25 https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/HEAD/README.md | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; curl -sL -m 25 https://sites.google.com/site/fabienlotte/research/code-and-softwares | grep -oE 'https?://[^"<> ]*(zip|RCSP|drive)[^"<> ]*' | sort -u | head; curl -s -m 25 "https://api.github.com/search/repositories?q=RCSP+toolbox" | grep '"full_name"'; curl -s -m 25 "https://api.crossref.org/works?query.bibliographic=penalized+time-frequency+band+feature+selection+classification+motor+imagery+Peterson+Spies&rows=4" | python3 -c "
import json,sys
for i in json.load(sys.stdin)['message']['items']: print(i['DOI'],i.get('title'),i.get('container-title'),i.get('abstract','')[:1500])"; curl -s -m 25 "http://export.arxiv.org/api/query?search_query=au:Peterson_V+AND+all:%22motor+imagery%22&max_results=5" | grep -E '<title>|<id>'
```

Result: the fetched text is not kept.

**Agent**

The paper names the RCSP toolbox for CSP, so I'll read that too. It settles the feature definition.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; curl -sL -m 25 https://sites.google.com/site/fabienlotte/research/code-and-softwares > lotte.html; python3 -I - <<'E'
import re,html
t=open('lotte.html',errors='replace').read()
for m in re.finditer(r'drive\.google\.com/file/d/([\w-]+)',t):
    ctx=re.sub(r'<[^>]+>',' ',t[max(0,m.start()-1500):m.end()+800]); print(m.group(1),re.sub(r'\s+',' ',html.unescape(ctx))[-500:],'\n')
E
mkdir -p dl; for i in "0B93wwoGtlGkmYWJjODktVFNfUFU&resourcekey=0-cjG6MhcJMwLPaCQFNn4pLQ" "0B93wwoGtlGkmazNiaE9hanlRQk0&resourcekey=0-fi3GbtsExO-Z9NZj7rk7Qw" "0B93wwoGtlGkmdHItVHNQeVdQVDQ" "0B93wwoGtlGkmemZ0QmxDVnJzSHM"; do (n=${i%%&*}; curl -sL -m 45 -r 0-60000000 "https://drive.usercontent.google.com/download?id=$i&export=download&confirm=t" -o dl/$n; file dl/$n; python3 -I -m zipfile -l dl/$n 2>/dev/null | grep -iE '\.m |readme' | head -40) & done; wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for t in 1 2; do curl -sL -m 15 https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/HEAD/README.md | head -60 | grep -v Varnish; done; curl -s -m 20 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1088/1741-2552/aaf046&format=json&resultType=core" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print(r.get('isOpenAccess'),r.get('abstractText'))"; curl -s -m 20 "https://api.openalex.org/works/doi:10.1088/1741-2552/aaf046" | python3 -c "
import json,sys
for l in json.load(sys.stdin)['locations']: print(l['landing_page_url'],l['pdf_url'],l['is_oa'])"
```

Result: the fetched text is not kept.

**Agent**

Reference [26], which the paper follows for PTFBCSP, has an open repository copy. I'll read its method section along with the toolbox code.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; (cd dl; Z=0B93wwoGtlGkmazNiaE9hanlRQk0; for f in CSP_Algorithms/CSP/learnCSP.m CSP_Algorithms/extractCSPFeatures.m LDA_Classification/LDA_Train.m; do echo "== $f"; unzip -p $Z RCSP_Toolbox_GPL/$f; done; unzip -p $Z RCSP_Toolbox_GPL/Evaluations/evaluateRCSPAlgo.m | head -120)
curl -sL -m 40 http://hdl.handle.net/11336/108838 > h.html; wc -c h.html; grep -oE '[^"]*bitstream[^"]*' h.html | sort -u | head
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; for r in vpeterson/MI-OpenBCI NiCALab-IMAL/Database-MIOpenBCI; do curl -s -m 20 "https://api.github.com/repos/$r/git/trees/HEAD?recursive=1" | grep '"path"' | grep -vE 'S[01][0-9]/' | head -30; done; curl -sL -m 40 -o desc.pdf https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/main/MI_Open_BCI_Dataset_Description.pdf; file desc.pdf; which pdftotext; python3 -c "import fitz" ; python3 -c "import pypdf"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; python3 -I -c "
import re;print(re.sub(r'<[^>]+>|\s+',' ',open('h.html').read())[:600])"; 
(curl -sL -m 40 -o desc.pdf https://raw.githubusercontent.com/NiCALab-IMAL/Database-MIOpenBCI/HEAD/MI_Open_BCI_Dataset_Description.pdf; file desc.pdf) &
(curl -sL -m 40 https://ri.conicet.gov.ar/handle/11336/108838 -o h2.html; wc -c h2.html; grep -oE '[^"]*bitstream[^"]*' h2.html | sort -u | head) &
(curl -s -m 40 "https://api.semanticscholar.org/graph/v1/paper/DOI:10.1088/1741-2552/aaf046?fields=title,openAccessPdf,externalIds"; echo) &
(python3 -m pip install -q --target "$TMPDIR/py" pypdf 2>&1 | tail -1) & wait
```

Result: the fetched text is not kept.

**Agent**

DSpace 7 serves files through its API; one try there.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; B=https://ri.conicet.gov.ar/server/api; curl -sL -m 30 "$B/pid/find?id=11336/108838" -H 'Accept: application/json' > it.json; head -c 400 it.json; U=$(python3 -I -c "
import json;print(json.load(open('it.json'))['_links']['bundles']['href'])" 2>/dev/null); echo "U=$U"; [ -n "$U" ] && curl -sL -m 30 "$U?embed=bitstreams" | python3 -I -c "
import json,sys
for b in json.load(sys.stdin)['_embedded']['bundles']:
  for s in b['_embedded']['bitstreams']['_embedded']['bitstreams']: print(b['name'],s['name'],s['sizeBytes'],s['_links']['content']['href'])" | tee bs.txt
P=$(grep -iE '\.pdf ' bs.txt | grep ORIGINAL | awk '{print $NF}' | head -1); [ -n "$P" ] && curl -sL -m 60 "$P" -o ref26.pdf && file ref26.pdf
curl -sL -m 30 -o desc.pdf "https://github.com/NiCALab-IMAL/Database-MIOpenBCI/raw/HEAD/MI_Open_BCI_Dataset_Description.pdf"; file desc.pdf
for f in ref26 desc; do PYTHONPATH="$TMPDIR/py" python3 -c "
import sys,pypdf
open('$f.txt','w').write('\n'.join(p.extract_text() for p in pypdf.PdfReader('$f.pdf').pages))" 2>&1 | tail -1; wc $f.txt; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code"; head -c 500 ref26.pdf; echo; cat desc.txt
```

**Agent calls Bash**

```bash
sed -n 60,400p claims/alasfour-2024.yaml; grep -l "PTFBCSP\|common spatial pattern" claims/*.yaml | head
```

```
{"timestamp":"2026-12-26T08:52:38.143+00:00","status":401,"error":"Unauthorized","message":"Authentication is required","path":"/server/api/core/bitstreams/e4ec7a79-3441-4f00-b31b-eaa0bad9071e/content"}
MI-OPENBCI: GRASPING MOVEMENT VS. RELAX EEG
DATASET ACQUIRED WITH CONSUMER-GRADE DEVICES
Victoria Peterson*1, 2, Catalina Galv´an2, Hugo Hern´andez2 and Ruben Spies1, 3
1Instituto de Matem´atica Aplicada del Litoral, IMAL, CONICET-UNL, Santa Fe, Argentina.
2Facultad de Ingenier´ıa, Universidad Nacional de Entre R´ıos, FIUNER, Oro Verde, Entre R´ıos,
Argentina.
3Departamento de Matem´atica, Facultad de Ingenier´ıa Qu´ımica, Universidad Nacional del Litoral,
Santa Fe, Argentina
1 GENERAL INFORMATION
This data set consists of electroencephalography (EEG) signals from 10 healthy subjects (four
females, right-handed, mean age ± SD = 26.1 ± 4.0 years, as described in Table 1) of a study
published in [1]. The participants had no previous brain-computer interface (BCI) experience
and all gave their informed consent. The BCI protocol consisted of two conditions, namely
the kinesthetic imagination of grasping movement of the dominant hand and rest/idle condition.
Each subject participated in one single session, of about 1.5 hours. The session comprised four
(4) runs of forty (40) trials (20 trials per class, randomly presented), yielding a total of 160
trials at the end of the session. A modiﬁed version of the Graz protocol [2] was used for the
EEG data acquisition. The sampling frequency was set to 125 Hz. In order to ensure that the
subject was not making any real hand movement during the motor imagery (MI) trial, surface
[... 95 more lines not kept]
```

```
# M7 ANOVA. Two-way ANOVA on accuracy with ROI, band and their interaction (Methods 2.2;
#    Results 3.1).
# M8 Mean difference. For each fold model, the fitted class mean of Talking minus that of
#    Watching TV (positive means Talking higher, Results 3.1); 35 values per feature, a
#    two-sided Student's t-test against zero, BH FDR at alpha 0.01. A feature is consistent
#    when both this test and the accuracy test (M6) are significant (Methods 2.2; Figure 5
#    legend).
# M9 Participant matrices. Per participant, accuracy (Figure 4) and mean difference averaged
#    over the training folds (Figure 6, legend and Results 3.1) for each ROI and band.
# M10 Additivity. Per participant and band, ROIs ranked by performance on a validation set,
#    then the classifier refit starting from the top ROI and adding ROIs one at a time, in a
#    7-fold scheme with validation and test sets (Methods 2.2; Figure 7 legend).
#
# Details the paper leaves open, with the readings it allows. Criteria refer to these by
# number. An outcome that rests on one of them rests on an assumption.
# O1 Participant numbers. Table 1 numbers the five 1, 2, 4, 5 and 8 (AJILE12 numbers), but the
#    Results and legends name a Participant 3, who is not in Table 1. Readings: (a) the figures
#    number the five 1 to 5 in the order of Table 1 (figure 1, 2, 3, 4, 5 are Table 1's 1, 2, 4,
#    5, 8); (b) the figures use Table 1's numbers. Only (a) makes every sentence name an
#    analysed participant; (b) is run wherever it names one. Which dataset subject is which
[... 321 more lines not kept]
```

**Agent**

Reference [26]'s repository PDF needs a login (401), so I'll leave it unread and say so in the file. One last toolbox check before writing.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/dl"; unzip -p 0B93wwoGtlGkmazNiaE9hanlRQk0 RCSP_Toolbox_GPL/Evaluations/evaluateRCSPAlgo.m | grep -nE "nbFilterPairs|LDA_|butter|order" | head; unzip -p 0B93wwoGtlGkmazNiaE9hanlRQk0 RCSP_Toolbox_GPL/EEG_Data/ReadingDataCode/read_BCI_III_DSIIIa_LR.m | grep -nE "butter|filter|low|high" | head
cat > "$OLDPWD/claims/peterson-2020.yaml" <<'E'
E
cd  ls -la claims/peterson-2020.yaml; git status --short | head
```

```
85:addpath '..\LDA_Classification';
128:nbFilterPairs = 3; %we use 3 pairs of filters
133:order = 5; %we use a 5th-order butterworth filter
156:    trainingEEGSignals{s} = eegButterFilter(trainingEEGSignals{s}, low, high, order);
157:    testingEEGSignals{s} = eegButterFilter(testingEEGSignals{s}, low, high, order);
177:        bestGamma = DL_CSP_diffWithBestParams(trainingEEGSignals{s}, [gammaList;gammaList], k, nbFilterPairs);
182:        bestGamma = DL_CSPWithBestParams(trainingEEGSignals{s}, gammaList, k, nbFilterPairs);
187:        bestAlpha = TR_CSPWithBestParams(trainingEEGSignals{s}, alphaList, k, nbFilterPairs); 
193:        weightVector = learnWTR_CSP_WeightVector(trainingEEGSignals(otherSubjects), nbFilterPairs);
195:        bestAlpha = WTR_CSPWithBestParams(trainingEEGSignals{s}, weightVector, alphaList, k, nbFilterPairs);
26:%   filtering all the EEG signals this structure is such that:
27:%       passBand.low= low cut-off frequency (in Hz)
28:%       passBand.high= high cut-off frequency (in Hz)
29:%   by default no filtering is done
91:    %perform band-pass filtering with a butterworth filter if needed
93:        disp(['will band-pass filter all signals in ' num2str(passBand.low) '-' num2str(passBand.high) 'Hz']); 
95:        lowFreq = passBand.low * (2/fs);
96:        highFreq = passBand.high * (2/fs);
97:        [B A] = butter(order, [lowFreq highFreq]);
98:        s = filter(B,A,s);
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/peterson-2020.yaml <<'E'
# Claims for Peterson, Galván, Hernández & Spies (2020), Heliyon 6(3):e03425, "A feasibility
# study of a complete low-cost consumer-grade brain-computer interface system", on
# OpenNeuro ds003810.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC7056654), in
# paper/10.1016-j.heliyon.2020.e03425.txt: abstract, all sections, figure legends (Figures 1 to
# 11). The paper has no tables and states that no additional information is available, so there
# is no supplement. No PDF was supplied, so the figures could not be read. Values shown only in
# figures (per-subject accuracies in Figure 9, maps in Figure 10, KVIQ-10 scores, R and p in
# Figure 11) are not known here.
#
# Code read.
# C1 github.com/vpeterson/MI-OpenBCI, commit 57b4c04fd9f3d02bac85380cd86ddbad74973000, the
#    repository the paper links. Read: Matlab files (EEG and EMG processing), OpenViBE scenario
#    and Lua stimulator, README and general information notes. It also holds raw EEG and EMG
#    recordings, which were not opened. It has no code for CSP, PFBCSP, PTFBCSP, the
#    cross-validation, the maps or the KVIQ correlation.
# C2 The RCSP toolbox of F. Lotte (GPL version, files dated 2010-10-28), which the paper names
#    for its CSP (Methods footnote 8). Read: learnCSP.m, extractCSPFeatures.m, LDA_Train.m,
#    evaluateRCSPAlgo.m.
# C3 github.com/vpeterson/gsda, commit ff7c693298c6fa6d40e13fe126e57e0cf6924fc9, the first
#    author's implementation of GSDA, the algorithm of reference [27]. The paper cites [27] but
#    does not link this code, so its settings are readings, not the paper's method.
# Also read: the dataset description in github.com/NiCALab-IMAL/Database-MIOpenBCI, to which C1's
# README leads, for the data description only. Not read: reference [26] (doi:10.1088/1741-2552/aaf046),
# whose methodology the paper follows for PTFBCSP. It is not open at the publisher, and the
# repository copy (hdl.handle.net/11336/108838) asked for a login.
#
# Data the paper used. Twelve healthy right-handed subjects (4 female, 25.9 +/- 3.7 years), one
# session each of about 1.5 h; 10 kept for the EEG analyses. RUN0 is real grasping. RUN1 to RUN4
# are kinesthetic imagery of grasping with the dominant (right) hand against rest, 40 trials per
# run, 20 per class in random order. EEG at 125 Hz from 15 electrodes (Fz, F3, F4, F7, F8, Cz,
# C3, C4, T3, T4, Pz, P3, P4, T5, T6), reference left and ground right ear lobe, OpenBCI Cyton +
# Daisy. EMG at 200 Hz from two forearm muscles, OpenBCI Ganglion, on another computer,
# synchronised by hand. KVIQ-10 score per subject (5 kinesthetic items, 5 to 25). C1 lists the
# 10 subjects as S02 to S10 and S12, and GenerateData.m processes them in that order, so the
# paper's Subject 1 is read as S02, Subject 2 as S03 and Subject 9 as S10. C1 also names S13 as
# the subject excluded for EMG activity, and S01 and S11 as dismissed for acquisition problems.
#
# Outside data. The EMG recordings are deposited in C1 (folder "EMG Data"). The clinical-grade
# comparison uses the Ant Neuro dataset of reference [26]; the paper gives no location for it.
#
# Method fixed by the paper or the code it links.
# M1 Trials. t = 0 is the onset of the task period, which lasts 4 s (Experimental paradigm).
#    Stimulation codes 770 (imagery) and 772 (rest) mark it (C1, ExtractTrialsMI.m).
# M2 Filters before analysis. 0.5 to 45 Hz 3rd order Butterworth at acquisition (Experimental
#    paradigm), so already in the recorded signal; C1's scenario file has 1 to 45 Hz. Then a
#    backward-forward 5th order Butterworth bandpass, 1 to 40 Hz (Temporal and frequency
#    information), applied to each continuous run before epoching (C1, ExtractTrialsMI.m with
#    opt.filt = 1, as set in GenerateData.m).
# M3 Epochs. RUN1 to RUN4 pooled per subject; 0 to 4 s after t = 0, both end samples included
#    (C1, GenerateData.m and ExtractTrialsMI.m). The analysis windows are cut from these.
# M4 CSP. Window 0.5 to 2.5 s, each segment bandpass filtered 8 to 30 Hz with a 5th order
#    Butterworth filter, number of spatial filters 3 (MI detection performance, paragraph 3).
#    Filters from learnCSP.m: trial covariances normalised by their trace and averaged per
#    class, then whitening and an eigendecomposition (C2).
# M5 PFBCSP. Window 0.5 to 2.5 s, 17 sub-bands of 4 Hz overlapping by 2 Hz (4-8, 6-10, to 36-40
#    Hz), one pair of CSP filters per sub-band, so 34 features; selection and classification by
#    GSDA (MI detection performance, paragraphs 2 and 3).
# M6 PTFBCSP. As M5 in five 2-s windows overlapping by 1.5 s, so 170 features. Five such windows
#    span exactly 4 s, so they start at 0, 0.5, 1, 1.5 and 2 s in the epoch of M3.
# M7 Validation. 10 x 10-fold cross-validation per subject. Every step of the algorithm that
#    learns from data (CSP filters, scaling, GSDA, classifier) is fit on the training folds. A
#    subject's accuracy is the mean over the 10 x 10 folds, and the average is the mean over the
#    10 subjects (MI detection performance, paragraph 5; Figure 9 legend).
#
# Details the paper leaves open, with the readings it allows. Criteria refer to these by number.
# An outcome that rests on one of them rests on an assumption.
# O1 Filtering into bands. The text filters "each EEG segment" for CSP and gives no order of
#    steps for the sub-bands. Readings: (a) cut the 2-s window, then filter it; (b) filter the
#    4-s epoch, then cut. Phase is not given. Readings: (i) forward and backward, as in M2;
#    (ii) forward only. Filter type for the sub-bands is not given; the 5th order Butterworth
#    of M4 is used, the only analysis filter design the paper names.
# O2 Number of CSP filters. "The number of spatial filters in CSP was set to 3" is read as (a) 3
#    pairs, 6 features, since the paper speaks of "a small number of pairs" and C2 counts filters
#    in pairs. Reading (b), three filters in all, cannot be run as written because the text does
#    not say which three.
# O3 CSP feature. Readings: (a) the variance of the projected signal, as the text says; (b) its
#    logarithm, as extractCSPFeatures.m computes (C2). Applies to M4, M5 and M6.
# O4 Classifier after CSP. Not named. The one reading available is the linear discriminant of the
#    toolbox the paper used (C2, LDA_Train.m: mean of the two class covariances, equal priors).
# O5 GSDA settings. The penalties and the a-priori discriminative information are not given.
#    Readings, both from C3, with features standardised on the training folds, anisotropy
#    matrices built from the symmetric Kullback-Leibler divergence of each feature between
#    classes (100 bins) as in Example_sda_gsda.m, and an LDA on the projection: (a) the example's
#    settings, l2 weight searched over logspace(0, -6, 10) by BestBeta.m and an l1 bound of
#    round(0.2 x number of features); (b) the defaults of gslda.m, l2 weight 1e-6 and
#    ceil(half the number of features) nonzero coefficients. If the author can read reference
#    [26], the settings it states are the paper's method and replace these.
# O6 Folds. Not described beyond 10 x 10. Readings: (a) random folds stratified by class;
#    (b) random folds without stratification. Seeds are a standard choice.
# O7 Spread. What the "+/-" on the averages measures is not said. It is used here only as the
#    tolerance the paper gives. Candidates to report beside the averages are (a) the mean over
#    subjects of the SD over the 10 repetitions; (b) the SD over the 10 repetitions of the
#    average over subjects; (c) the SD over subjects.
schema_version: 2
paper: doi:10.1016/j.heliyon.2020.e03425
claims:
- id: mcat-trial-counts
  statement: Subject 1 has 150 trials, because RUN4 has 30 trials instead of 40, and every other
    subject has 160; the minimum classification accuracy threshold (MCAT) is therefore 56.66% for
    Subject 1 and 56.25% for the others.
  source: MI detection performance, paragraph 4
  quote: For Subject 1, due to communication problems between the boards and OpenViBE, the 4th run
    (RUN4) presents only 30 trials instead of 40. Thus, for this subject we have 150 trials to
    compute the MCAT, and 160 trials for all the other subjects. By using BCDF with a confidence
    level of 95%, and based on the number of trials performed by each subject, the minimum
    threshold is found to be 56.66% for Subject 1 and 56.25% for all the other subjects.
  expected:
  - quantity: trials of Subject 1, RUN1 to RUN4
    value: 150
    tolerance: 0
  - quantity: trials of each other subject, RUN1 to RUN4
    value: 160
    tolerance: 0
  - quantity: MCAT, Subject 1
    value: 56.66
    tolerance: 0.01
    unit: '%'
  - quantity: MCAT, other subjects
    value: 56.25
    tolerance: 0.01
    unit: '%'
  criterion: Trials are the imagery and rest cues of RUN1 to RUN4 (M1). The MCAT is the smallest
    number of correct trials at which the binomial cumulative distribution (chance 0.5, the
    paper's balanced binary case) reaches 0.95, divided by the number of trials. Counts are exact,
    and the MCAT is a fixed function of them, so its tolerance is only the rounding of the printed
    values (85/150 is 56.67). Reproduced when all four values match with 10 subjects; partially
    reproduced when the MCATs follow from the printed counts but a subject's count differs.
- id: emg-one-subject-excluded
  statement: In one subject more than half of the EEG trials were contaminated by muscle activity,
    and that subject was excluded.
  source: Detection of corrupted EEG trials with actual muscle activity
  quote: For one of the subjects, more than 50% of the trials were contaminated with EMG
    activations, reason for which this subject was not taken into account in the subsequent
    analyses.
  data: elsewhere
  where: GitHub vpeterson/MI-OpenBCI, commit 57b4c04fd9f3d02bac85380cd86ddbad74973000, folder
    "EMG Data", with the EEG cue times of the same repository
  expected:
  - quantity: subjects with more than 50% of trials contaminated
    value: 1
    tolerance: 0
  criterion: Method from the section at source, with C1 (EMG processing) where the text is silent.
    50 Hz notch (C1, iircomb with Q 35, zero phase), 5th order Butterworth high-pass at 10 Hz (C1,
    zero phase), mean removed and rectified, 3rd order zero-phase Butterworth low-pass at 40 Hz
    (C1 uses 4th order, a variant). Segments run from 0.5 s before to 0.5 s after each 4-s trial.
    The threshold is 5 times the SD of the envelope in a 0.25-s rest segment of RUN0, starting at
    10.2 s (C1, DetectEMGActivation.m). Windows of 0.05 s do not overlap (C1, EMGdetect.m) and are
    active when their mean exceeds the threshold. A trial is contaminated when 50% or more of its
    windows are active (C1 requires more than 50 of 100, a variant). How the two muscles combine
    is open. Readings are (a) either channel contaminated, (b) both channels, (c) each channel
    counted alone. Reproduced when, under one reading, exactly one subject has more than 50% of the
    trials of RUN1 to RUN4 contaminated. C1 names that subject as S13; whether it is the same one
    is reported.
- id: fig7-filter-removes-50hz
  statement: A 1 to 40 Hz bandpass filter applied after recording removes the 50 Hz noise
    component from the EEG.
  source: Temporal and frequency information; Figure 7
  quote: Note how after filtering, the signal quality in the temporal domain improves and the 50 Hz
    frequency component is discarded, as expected.
  criterion: The filter is M2, applied to the recorded signal. The paper shows spectra of four
    selected segments of four subjects, not identified, with no estimator and no measure of
    "discarded". The amplitude spectrum is computed before and after the filter for every channel
    and run of all subjects (Welch estimate, a standard choice). Readings of "discarded" are (a)
    after filtering no local peak remains at 50 Hz (49 to 51 Hz no higher than 45 to 48 Hz); (b)
    after filtering the 49 to 51 Hz amplitude is below the mean amplitude at 1 to 40 Hz.
    Reproduced when, under one reading, this holds in the channel average of every run. The
    improvement in the time domain was judged by eye in the paper and is shown, not scored.
- id: fig7-50hz-noise-2-to-4-times
  statement: In some sessions and subjects the 50 Hz noise recorded during acquisition was 2 to 4
    times larger than the ongoing EEG.
  source: Discussion, paragraph 1; Figure 7c and 7d
  quote: in some situations (sessions, subjects) the electromagnetic noise amplitude (50 Hz) was
    from 2 to 4 times higher than the ongoing EEG (e.g. Figs. 7 c and d)
  criterion: Measured on the signal as recorded, before the 1 to 40 Hz filter of M2. The measure is
    not given. Readings of the ratio are (a) peak spectral amplitude at 49 to 51 Hz over peak
    spectral amplitude at 1 to 40 Hz; (b) root mean square amplitude at 49 to 51 Hz over that at 1
    to 40 Hz. The segments are not identified, so the ratio is taken per run and channel and the
    median over channels is a run's value. Reproduced when, under one reading, runs of at least two
    subjects (Figures 7c and 7d are different subjects) have a ratio from 1.8 to 4.4, the reported
    range widened by 10% of each bound; partially reproduced when runs of one subject do. The ratio
    of every run is reported, with any above the range.
- id: fig8-csp-variance-separation
  statement: The CSP projections separate the two conditions by variance. The two filters at one end
    (CSP:F1 and CSP:F2) give larger variance for rest, and the two at the other end (CSP:L1 and
    CSP:L2) larger variance for motor imagery.
  source: Figure 8 legend; MI detection performance, paragraph 2
  quote: The spatial patterns associated to CSP:F1 and CSP:F2 present larger variances for the rest
    condition, while CSP:L1 and CSP:L2 have larger variances for the MI EEG segment.
  criterion: CSP as M4 (readings of O1). The figure shows two segments of an unnamed subject, and
    which end is called first depends only on the order of the classes, so the test is whether two
    filters at one end favour rest and the two at the other favour imagery. On the training trials
    this holds by construction, so it is judged on the held-out trials of M7. Reproduced when, for
    more than half of the 10 subjects, the mean variance over held-out trials is larger for rest
    for both filters at one end and larger for imagery for both at the other, under one reading;
    partially reproduced when it holds for at least one subject. The use of held-out trials and of
    a majority of subjects is this file's choice, as the paper shows one example, and the outcome
    rests on it.
- id: fig9-csp-accuracy
  statement: With traditional CSP the average accuracy of imagery against rest over the 10 subjects
    is 73.15%.
  source: Discussion, paragraph 2; Figure 9
  quote: for the OpenBCI dataset those values were found to be 73.15 ± 2.12 , 77.21 ± 1.82 and 83.80
    ± 3.08 , respectively (see Fig. 9 )
  expected:
    quantity: average accuracy over subjects, CSP
    value: 73.15
    tolerance: 2.12
    unit: '%'
  criterion: M1 to M4 and M7, under the readings of O1, O2 (a), O3, O4 and O6. The tolerance is the
    spread the paper prints (O7). Reproduced when the average is within tolerance under one
    combination of readings. Per-subject accuracies and the spreads of O7 are reported.
- id: fig9-pfbcsp-accuracy
  statement: With the single-window filter-bank method (PFBCSP) the average accuracy over the 10
    subjects is 77.21%.
  source: Discussion, paragraph 2; Figure 9
  quote: for the OpenBCI dataset those values were found to be 73.15 ± 2.12 , 77.21 ± 1.82 and 83.80
    ± 3.08 , respectively (see Fig. 9 )
  expected:
    quantity: average accuracy over subjects, PFBCSP
    value: 77.21
    tolerance: 1.82
    unit: '%'
  criterion: M1 to M3, M5 and M7, under the readings of O1, O3, O5 and O6. The tolerance is the
    spread the paper prints (O7). Reproduced when the average is within tolerance under one
    combination of readings. Per-subject accuracies and the spreads of O7 are reported.
- id: fig9-ptfbcsp-accuracy
  statement: With the multiple-window filter-bank method (PTFBCSP) the average accuracy over the 10
    subjects is 83.80%.
  source: Discussion, paragraph 2; Figure 9
  quote: for the OpenBCI dataset those values were found to be 73.15 ± 2.12 , 77.21 ± 1.82 and 83.80
    ± 3.08 , respectively (see Fig. 9 )
  expected:
    quantity: average accuracy over subjects, PTFBCSP
    value: 83.8
    tolerance: 3.08
    unit: '%'
  criterion: M1 to M3, M6 and M7, under the readings of O1, O3, O5 and O6. The tolerance is the
    spread the paper prints (O7). Reproduced when the average is within tolerance under one
    combination of readings. Per-subject accuracies and the spreads of O7 are reported.
- id: fig9-time-frequency-improves
  statement: Accuracy is good (above 73%) with traditional CSP and rises to 83% when multiple time
    and frequency bands are used.
  source: Conclusions; Figure 9
  quote: good classification performances were achieved ( > 73 % ) even with traditional CSP, rising
    up to 83% when multiple time-frequency bands were used for MI detection
  depends_on:
  - fig9-csp-accuracy
  - fig9-ptfbcsp-accuracy
  criterion: The paper reports no test between methods, so the claim is judged on the averages, whose
    values are tested in the claims this one depends on. Reproduced when the average over subjects
    of PTFBCSP exceeds that of CSP under every combination of readings run for those claims with the
    choices the two methods share (O1, O3, O6) held equal; when combinations disagree, the outcome
    is that of the reading the paper best supports, as an assumption. The place of PFBCSP and the
    number of subjects who improve are reported.
- id: fig9-subject9-below-mcat
  statement: Subject 9 does not reach the minimum classification accuracy threshold when CSP is used.
  source: Discussion, paragraph 4; Figure 9
  quote: we see that Subject 9 does not reach the minimum classification accuracy threshold (MCAT)
    when CSP is used for MI detection
  depends_on:
  - mcat-trial-counts
  - fig9-csp-accuracy
  criterion: Subject 9 is S10, the ninth in the order of GenerateData.m (C1). Reproduced when the
    subject's mean CSP accuracy over the 10 x 10 folds is below 56.25% under one combination of the
    readings of fig9-csp-accuracy. The paper names no other subject or method below the threshold;
    any found is reported.
- id: comparable-to-clinical-grade
  statement: Accuracy with the low-cost system is comparable to that with a clinical-grade system
    recorded under the same protocol, whose averages over 10 subjects, on the same 15 electrode
    positions, were 77.12% (CSP), 78.29% (PFBCSP) and 84.84% (PTFBCSP).
  source: Discussion, paragraph 2
  quote: In addition, the reached average classification levels are comparable to those reported in
    the literature for commercial BCI systems. ... For this clinical-grade dataset the average
    accuracy reached by each method was 77.12 ± 1.46 , 78.29 ± 1.95 and 84.84 ± 2.62 , respectively
  data: with_inputs
  depends_on:
  - fig9-csp-accuracy
  - fig9-pfbcsp-accuracy
  - fig9-ptfbcsp-accuracy
  expected:
  - quantity: average accuracy, clinical-grade dataset, CSP
    value: 77.12
    tolerance: 1.46
    unit: '%'
  - quantity: average accuracy, clinical-grade dataset, PFBCSP
    value: 78.29
    tolerance: 1.95
    unit: '%'
  - quantity: average accuracy, clinical-grade dataset, PTFBCSP
    value: 84.84
    tolerance: 2.62
    unit: '%'
  criterion: Needs the Ant Neuro dataset of reference [26] (10 subjects, 64 channels at 512 Hz),
    for which the paper gives no location. It was filtered 0.5 to 40 Hz, downsampled to 128 Hz,
    reduced to the 15 electrodes and run through M4 to M7. The paper names no test of
    "comparable". This file reads it as a difference between the two systems' averages no larger
    than the sum of the two printed spreads, for the two filter-bank methods, which are those the
    abstract calls similar; the printed values meet this for PFBCSP and PTFBCSP and miss it for CSP
    (3.97 against 3.58). Reproduced when the three clinical averages are within tolerance and the
    filter-bank differences meet that bound. Comparing the low-cost averages with the printed
    clinical ones alone does not test the claim and is shown only as a variant.
- id: noisy-signals-same-accuracy
  statement: For the classifier it makes no difference whether the clean or the noisy signals are
    used.
  source: Discussion, paragraph 2
  quote: In fact, from the classifier point of view, no differences were found when using the clean
    signals or the noisy ones.
  depends_on:
  - fig9-csp-accuracy
  - fig9-pfbcsp-accuracy
  - fig9-ptfbcsp-accuracy
  criterion: A claim of absence for which the paper names no test, threshold or method. Clean is read
    as the signal after the 1 to 40 Hz filter of M2 and noisy as the signal as recorded, the two
    versions the paper describes; the rest of the pipeline is the same, on the same folds. The only
    scale the paper gives is its printed spread, so, as an assumption, reproduced when the average
    accuracy differs between the two by no more than 2.12 points for CSP, 1.82 for PFBCSP and 3.08
    for PTFBCSP, and not reproduced when any differs by more, on the reading of O1 to O6 adopted for
    the accuracy claims. The differences are reported per method and subject. The sentence could
    also compare recordings with little and much noise; accuracy against the 50 Hz ratio of
    fig7-50hz-noise-2-to-4-times is shown as a variant.
- id: fig10-maps-contralateral-motor
  statement: For a right-handed subject (Subject 2), the most relevant spatial filter and pattern of
    the single-window methods (CSP and PFBCSP) point to the motor area, expected over the
    contralateral sensorimotor cortex around C3.
  source: Discussion, paragraph 3; Figure 10a and 10b
  quote: By analyzing the topographical maps of the filter and spatial patterns, a strong correlation
    between the MI mental task and the motor brain area is observed for the single time window
    methods (CSP and PFBCSP). For a right-handed subject, changes over the contralateral sensorimotor
    brain area (around electrode C3) should emerge while performing MI of the dominant hand.
  criterion: Subject 2 is S03 in the order of GenerateData.m (C1). Filters as M4 and M5; patterns are
    the columns of the transposed inverse of the filter matrix (MI detection performance, paragraph
    1). The paper judges the maps by eye for "a randomly selected trial" it does not identify, so
    the maps are computed on each of the 100 training sets of M7. The "most significant feature" is
    not defined. Readings for CSP are (a) the filter with the eigenvalue furthest from 0.5, or (b)
    the largest absolute LDA weight on standardised features; for PFBCSP it is the largest absolute
    GSDA coefficient (O5). "Around electrode C3" is read as the largest absolute weight of the
    pattern at (i) C3, or (ii) C3 or an electrode next to it (F3, T3, P3, Cz). Reproduced when, under
    one reading, this holds for both methods in more than half of the training sets; partially
    reproduced when it holds for one method. The majority rule is this file's choice. The same
    measure on the filters, and the PTFBCSP map, are reported.
- id: fig11-kviq-no-correlation
  statement: The KVIQ-10 score of motor imagery ability does not correlate significantly with the
    accuracy reached by any of the three methods.
  source: Motor imagery assessment via KVIQ results; Figure 11
  quote: no statistically significant correlation was found between the KVIQ-10 score and either one
    of the three methods considered
  depends_on:
  - fig9-csp-accuracy
  - fig9-pfbcsp-accuracy
  - fig9-ptfbcsp-accuracy
  criterion: A claim of absence, judged on the paper's test, Pearson's correlation over the 10
    subjects between the mean accuracy over the 10 x 10 cross-validation and the KVIQ-10 score (sum
    of the 5 items), one test per method. The level is not stated; 0.05 is used as the usual
    meaning of "statistically significant". Reproduced when p >= 0.05 for all three methods; not
    reproduced when any has p < 0.05. R and p are reported either way. The paper prints R and p only
    in the figure and tabulates no scores, so the scores must come with the data.
- id: cost-10-to-20-percent
  statement: A complete BCI recording EEG and EMG can be built for 10 to 20% of the cost of a
    clinical-grade device.
  source: Discussion, paragraph 5
  quote: we show that it is possible to construct a complete BCI (with simultaneous EEG and EMG
    recording) by spending between 10 and 20 percent of the cost of a clinical-grade device
  criterion: The paper gives no prices or price sources, and recordings cannot test it. It would need
    the prices of the parts named in the paper and of a named clinical-grade device in the same
    year, with the ratio between 9 and 22% (the reported range widened by 10% of each bound).
- id: unstable-communication
  statement: Wireless communication between the boards and the computer failed several times and the
    board had to be rebooted, but it could always be restored and the experiments were completed.
  source: Discussion, paragraph 5
  quote: during the experiments, several communication problems between the boards and the computer
    appeared. ... there was always the need to reboot the board for reestablishing the wireless
    communication. Although in the end the communication could always be established and the
    experiment was always successfully conducted
  criterion: An account of the experimenters' experience, with no count or measure in the paper. The
    recordings can show only its trace, the short RUN4 of Subject 1, which mcat-trial-counts tests,
    so no outcome is set here.
E
cd  python tools/claims_check.py claims/peterson-2020.yaml paper/10.1016-j.heliyon.2020.e03425.txt; grep -nE "—|–|\brather\b" claims/peterson-2020.yaml; awk 'length>104' claims/peterson-2020.yaml; git status --short | head
python3 -c "
import yaml;c=yaml.safe_load(open('claims/peterson-2020.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/peterson-2020.yaml';t=open(p).read()
a='''"a small number of pairs" and C2 counts filters
#    in pairs.'''
assert a in t
t=t.replace(a,'''"a small number of pairs" and C2 uses 3
#    pairs (nbFilterPairs = 3 in evaluateRCSPAlgo.m).''')
open(p,'w').write(t)
E
python tools/claims_check.py claims/peterson-2020.yaml paper/10.1016-j.heliyon.2020.e03425.txt; git status --short claims; sed -n 86,96p claims/peterson-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/peterson-2020.yaml` with 16 claims; the checker finds no schema or quote problems.

**Text read**
- I read the version of record (PMC7056654) in full, including the Methods and figure legends. The paper has no supplement and no tables.
- No PDF was supplied, so I could not read the figures.

**Code read**
- **The paper's repository:** `vpeterson/MI-OpenBCI` at commit 57b4c04. It covers epoching, filtering and EMG screening, but has no code for classification, the maps or the KVIQ correlation. It also holds raw recordings: I saw their file names but opened none.
- **The RCSP toolbox:** this is the one the paper names for CSP.
- **The first author's GSDA code:** the paper does not link it, so its settings are recorded only as readings.

**Counts**

| Claims | Quotes | Criteria | Expected values | Statistics |
|---|---|---|---|---|
| 16 | 16 | 16 | 6 | 0 |

No claim has statistics because the only test results (R and p for the KVIQ correlation) are printed in Figure 11, not in the text.

**Details the paper leaves open, with the readings named**
- **Band filtering:** cut the window then filter, or filter then cut; zero-phase or forward only.
- **CSP filters:** "3 spatial filters" is read as 3 pairs, as in the toolbox. Three filters in total cannot be run, because the text does not say which three.
- **CSP feature:** variance (the text) or log variance (the toolbox).
- **CSP classifier:** not named, so the toolbox's LDA is assumed.
- **GSDA penalties:** the example's settings or the function's defaults.
- **Folds:** stratified or unstratified.
- **Meaning of "±" on the averages:** three candidates to report; the printed value serves as the tolerance.
- **EMG:** how the two muscle channels combine (either, both, or each alone).
- **50 Hz noise:** two readings each for the noise ratio and for "discarded".
- **Maps:** which feature is "most significant", and what counts as "around C3".

Some criteria rest on thresholds I chose, each marked as an assumption or as this file's reading or choice:
- the majority rules for Figures 8 and 10
- the bound for "comparable" to clinical-grade systems
- the bound for "no differences" between clean and noisy signals
- the 0.05 level for the KVIQ correlation

**Missing**
- **Reference [26]:** the paper follows its methodology for PTFBCSP. The repository copy needs a login, so I did not read it. If it can be supplied, its GSDA settings should replace the readings above.
- **Clinical-grade (Ant Neuro) dataset:** the paper gives no location for it.
- **KVIQ-10 scores:** the paper does not tabulate them.
- **Figure-only values:** per-subject accuracies, and R and p for the KVIQ correlation.
- **Cost claim:** the paper gives no prices.
- **EMG recordings:** the EMG claim is marked `elsewhere`, pointing to the paper's GitHub repository.

## End of run

28 turns, 5 minutes, $1.76 at API prices, result: success.
