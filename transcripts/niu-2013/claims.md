# niu-2013 · claims · run 53337846048

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt docs/protocol.md claims/fouke-2025.yaml; cat claims/fouke-2025.yaml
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
 "file_path": "paper/10.1371-journal.pone.0072425.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0072425.txt",
 "offset": 331
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/niu-2013.yaml; grep -n -A12 'niu-2013' papers/keys.yaml; cat tools/claims_check.py | head -80; ls docs schema* 2>/dev/null; grep -rl "0072425" --include=*.yaml --include=*.md . | head
```

```
total 1060
drwxr-xr-x  2 runner runner    4096 Jan  2 18:31 .
drwxr-xr-x 20 runner runner    4096 Jan  2 18:31 ..
-rw-r--r--  1 runner runner 1003008 Jan  2 18:31 10.1371-journal.pone.0072425.supp-pone.0072425.s001.doc
-rw-r--r--  1 runner runner   71178 Jan  2 18:31 10.1371-journal.pone.0072425.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0072425
title: 'Test-Retest Reliability of Graph Metrics in Functional Brain Networks: A Resting-State fNIRS Study'
datasets:
- archive: openneuro
  id: ds007477
  relation: primary
591:  10.1371/journal.pone.0072425: niu-2013
592-  10.1371/journal.pone.0107145: cera-2014
593-  10.1371/journal.pone.0118504: melillo-2015
594-  10.1371/journal.pone.0124986: rioult-pedotti-2015
595-  10.1371/journal.pone.0127522: bursley-2016
596-  10.1371/journal.pone.0128840: aminoff-2015
597-  10.1371/journal.pone.0140894: escalona-vargas-2015
[... 117 more lines not kept]
```

**Agent**

The supplement is a .doc. I'll extract its text, then look for the figures, the equations (the flattened text dropped them) and the GRETNA code.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds007477.yaml; grep -n -B3 -A25 '0072425' papers/manifest.yaml | head -60; which antiword catdoc libreoffice soffice; file paper/*.doc; mkdir -p $TMPDIR/s; python3 -I -c "
import olefile" ; sed -n 80,200p tools/claims_check.py; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 -o niu.pdf -w '%{http_code} %{size_download}\n' 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0072425&type=printable'; file niu.pdf; git clone -q --depth 1 https://github.com/sandywang/GRETNA.git gretna && git -C gretna log -1 --format='%H %ad'; ls gretna
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; which pdftotext pdftoppm; python3 -m venv v && v/bin/pip -q install pymupdf olefile pillow 2>&1 | tail -2
cat > ex.py <<'E'
import fitz,olefile,re,sys
d=fitz.open('niu.pdf')
open('niu.txt','w').write('\n'.join(f'=== {i+1}\n'+p.get_text() for i,p in enumerate(d)))
for i,p in enumerate(d): p.get_pixmap(dpi=130).save(f'p{i+1}.png')
o=olefile.OleFileIO(sys.argv[1]); print(o.listdir())
w=o.openstream('WordDocument').read()
t=w.decode('utf-16le','ignore'); 
import struct
fl=struct.unpack('<H',w[10:12])[0]; tb='1Table' if fl&0x200 else '0Table'
T=o.openstream(tb).read(); fc,lc=struct.unpack('<II',w[0x1A2:0x1AA]); c=T[fc:fc+lc]
i=0
while c[i]==1: i+=3+struct.unpack('<H',c[i+1:i+3])[0]
L=struct.unpack('<I',c[i+1:i+5])[0]; P=c[i+5:i+5+L]; n=(L-4)//12
cp=struct.unpack(f'<{n+1}I',P[:4*(n+1)]); out=''
for k in range(n):
    f=struct.unpack('<I',P[4*(n+1)+8*k+2:4*(n+1)+8*k+6])[0]; m=cp[k+1]-cp[k]
    if f&0x40000000: a=(f&0x3fffffff)//2; out+=w[a:a+m].decode('cp1252','replace')
    else: out+=w[f:f+2*m].decode('utf-16le','replace')
open('supp.txt','w').write(out.replace('\r','\n').replace('\x07',' | '))
n=0
for s in o.listdir():
    b=o.openstream(s).read()
    for m in re.finditer(rb'\xff\xd8\xff|\x89PNG\r\n\x1a\n',b):
        q=b[m.start():]
        if q[:4]==b'\x89PNG': e=q.find(b'IEND')+8; x='png'
        else: e=q.find(b'\xff\xd9',1000)+2; x='jpg'
        n+=1; open(f's{n}.{x}','wb').write(q[:e]); print(s,n,x,e)
E
v/bin/python ex.py "$OLDPWD/paper/10.1371-journal.pone.0072425.supp-pone.0072425.s001.doc"; cat supp.txt
grep -n "^=== \|^Figure [0-9]*\.\|^Table" niu.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/gretna; ls NetFunctions RunFun PipeScript; cat README.md | head -40; for f in NetFunctions/{gretna_node_global_efficiency,gretna_node_local_efficiency,gretna_node_betweenness,gretna_node_degree,gretna_node_clustcoeff,gretna_node_shortestpathlength,gretna_modularity*,gretna_R2b,gretna_gen_random_network1,gretna_auc,gretna_rich*}.m; do [ -f $f ] && { echo "##### $f"; cat $f; }; done
```

Result: not kept, because it reads the paper's text.

```
NetFunctions:
gretna_R2b.m
gretna_assortativity.m
gretna_assortativity_weight.m
gretna_betweenness_centrality.m
gretna_degree_distribution.m
gretna_distance.m
gretna_distance_weight.m
gretna_edge_betweenness.m
gretna_edge_betweenness_weight.m
gretna_gen_random_network1.m
gretna_gen_random_network1_weight.m
gretna_gen_random_network2.m
gretna_gen_random_network2_weight.m
gretna_gen_regular_network.m
gretna_hierarchy.m
gretna_hierarchy_weight.m
gretna_modularity.m
gretna_modularity_Danon.m
gretna_modularity_Newman.m
[... 991 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gretna; cat NetFunctions/gretna_hierarchy.m NetFunctions/gretna_assortativity.m | grep -v '^%'; grep -v '^%' RunFun/gretna_RUN_SmallWorld.m; grep -v '^%' RunFun/gretna_RUN_ThresMat.m;  grep -rlni "icc\|auc" --include=*.m . | head -20; f=$(find . -iname '*icc*.m' | head -3); for x in $f; do echo "## $x"; cat $x; done; grep -v '^%' RunFun/gretna_RUN_Hierarchy.m; sed -n '/=== 3/,/=== 4/p' ../niu.txt; sed -n '/=== 15/,/=== 16/p' ../niu.txt | head -60
```

```
function [beta] = gretna_hierarchy(A, NumofRandom)


[~, ki] = gretna_node_degree(A);
[~, cci] = gretna_node_clustcoeff(A);

if all(cci == 0) || all(ki == 0)
    beta.real = nan;
else
    index1 = find(ki == 0);
    index2 = find(cci == 0);
    ki([index1 index2]) = [];
    cci ([index1 index2]) = [];
    
    % compute fitted beta
    stats = regstats(log(cci),log(ki),'linear','beta');
    beta.real = -stats.beta(2);
end

if NumofRandom ~= 0
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.png"
}
```

Result: no output.

## Prompt

[Image: original 1721x2074, displayed at 1660x2000. Multiply coordinates by 1.04 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5.png"
}
```

Result: no output.

**Agent**

Next I need the equations, Figures 3, 4 and 12, the bar heights in the ICA figures, and the cited procedure paper (ref. 12).

**Agent calls Bash**

```bash
cd $TMPDIR; cat > m.py <<'E'
import fitz,io
from PIL import Image
import numpy as np
d=fitz.open('niu.pdf')
for pg in (8,12,14):
  for k,im in enumerate(d[pg-1].get_images()):
    x=d.extract_image(im[0]); I=Image.open(io.BytesIO(x['image'])).convert('L'); print(pg,k,I.size)
    I.save(f'f{pg}_{k}.png'); a=np.array(I)<60
    h,w=a.shape
    # bars: columns with long vertical dark runs
    runs=[]
    for c in range(w):
      col=a[:,c]; s=None
      for r in range(h+1):
        v=col[r] if r<h else False
        if v and s is None: s=r
        if not v and s is not None:
          if r-s>h*0.006: runs.append((c,s,r))
          s=None
    # group wide
    out=[];runs.sort(key=lambda t:(t[2]//6,t[0]))
    cur=[runs[0]] if runs else []
    for t in runs[1:]:
      p=cur[-1]
      if t[0]-p[0]==1 and abs(t[1]-p[1])<4 and abs(t[2]-p[2])<4: cur.append(t)
      else:
        if len(cur)>w*0.02: out.append(cur)
        cur=[t]
    if len(cur)>w*0.02: out.append(cur)
    for c in out: print('  x',c[0][0],c[-1][0],'top',int(np.median([t[1] for t in c])),'bot',int(np.median([t[2] for t in c])))
    g=np.array(I); # gridlines
    lines=[r for r in range(h) if ((g[r]<215)&(g[r]>=0)).mean()>0.6]; print('  lines',lines)
E
v/bin/python m.py 2>/dev/null
curl -sSL -m 60 -o niu12.pdf 'https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0045771&type=printable'; v/bin/python -c "
import pymupdf
t='\n'.join(p.get_text() for p in pymupdf.open('niu12.pdf'));open('niu12.txt','w').write(t)
i=t.find('Network construction'); print(t[:300]); print(t[i-2500:i+9000])"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p14.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

Bar heights in Figure 10 average to the means printed in the text, so those readings are sound. Now the cited 2012 paper, for the details this one defers to it.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "negative\|absolute\|fisher\|random network\|sparsity\|optimi\|AUC\|area under\|detrend\|gretna\|averag" niu12.txt | head -60; grep -n -i "^\(40\|43\|44\|45\|46\|58\|33\|35\|12\|36\|37\)\. " niu.txt; grep -n -A12 "^TRT\|1ð\|ICC~\|ð4Þ" niu.txt | head -40; ls $TMPDIR/gretna/Stat; grep -n "Rand\|AUC\|Thres\|Sign" gretna/GUI/gretna_GUI_NetAnalysisInterface.m | head -60
```

```
146:The resulting correlation matrices were then averaged to obtain a
262:fNIRS channels). We then averaged all of the individual
266:that edges with absolute connectivity strengths, r(i,j), larger than T
272:terms of sparsity (S) measure that is defined as the number of
276:we thresholded the mean correlation matrix over the full sparsity
278:network behaviors as a function of sparsity level. Figure 1
307:comparable random null networks. The random networks were
314:standard deviation std(xrand) for 1000 random networks. A two-
346:into a series of brain networks over the whole sparsity range of
350:sparsity threshold. For both the real brain network and random
356:increased with sparsity threshold and that the characteristic path
361:) decreased monotonically with sparsity
379:of random networks over a sparsity
387:matched random networks over a sparsity range of 0.01,S,0.71
414:brain network and matched random networks monotonically
415:increased as a function of sparsity. Nevertheless, the real brain
441:(Fig. 3F). These findings suggest that relative to random networks,
448:steady state, and finally a gentle decline with increases in sparsity
449:(sparsity cutoffs were 18% and 80%). When compared to random
451:larger hierarchy coefficients over a sparsity range of 0.30,S,0.91,
[... 157 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '95,150p;250,345p;525,545p' niu12.txt
```

```
channels)
to
divide
the
brain
into
several
statistically
independent functional systems (i.e., components). Using these
two
approaches,
several
studies
have
demonstrated
strong
functional connectivity between bilateral sensorimotor, auditory
and visual systems in adults [20–22] and connectivity changes
during the normal development of early infancy [26] and in
neurological disorders [27]. Importantly, the resting-state func-
[... 154 more lines not kept]
```

**Agent**

I have what I need. One arithmetic check on the tables and the printed degrees of freedom, then I'll write the file.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/pip -q install scipy pyyaml 2>&1 | grep -v notice; cat > c.py <<'E'
import re,numpy as np
from scipy import stats
t=open('supp.txt').read(); t=t[t.find('| 1 | 0.55')-1:t.find('| mean')]
v=[float(x) for x in re.findall(r'\| (0\.\d\d) \|',t)]
a=np.array(re.findall(r'(?:\| (\d\.\d\d) \| [^|]+)',t),float).reshape(-1,3); print(a.shape,a.mean(0),a.std(0,ddof=1))
m=open([__import__('sys').argv[1]][0]).read(); m=m[m.find('Subject\n'):m.find('\nmean\n')]
b=[float(x) for x in re.findall(r'\n(0\.\d\d)\n',m)]; 
print(len(b)); b=np.array(b[:]);
print('F(2,18)=5.20',stats.f.sf(5.20,2,18),'F(2,9)',stats.f.sf(5.20,2,9),'F(2,90)=5.54',stats.f.sf(5.54,2,90),'F(2,45)',stats.f.sf(5.54,2,45))
z=lambda top,b0,l75:[round((b0-x)/(b0-l75)*.75,3) for x in top]
O=z([90,134,167,164,169,229,89,229,351,263],453.5,91.5);R=z([613,693,656,716,667,682,647,714,768,798],985.5,623.5);T=z([1264,1377,1518.5,1375,1461,1372,1145,1435,1292,1189],1518.5,1157.5)
for n,q in zip('ORT',(O,R,T)): print(n,q,np.mean(q).round(3))
print('R-O',stats.ttest_rel(R,O),'R-T',stats.ttest_rel(R,T))
q=np.array([O,R,T]).T;s=q-q.mean(1,keepdims=True)-q.mean(0)+q.mean();print('F',(10*((q.mean(0)-q.mean())**2).sum()/2)/((s**2).sum()/18))
for top,b0,l in (([186,175,313,201,321,155,77,169,246,349],448.5,89.5),([598,641,815,632,870,663,598,739,738,649],980.5,620.5),([1307,1451,1489,1345,1483,1245,1129,1283,1232,1247],1511.5,1151.5)): q=z(top,b0,l);print(q,np.mean(q).round(3))
E
v/bin/python c.py "$OLDPWD/paper/10.1371-journal.pone.0072425.txt"
```

Result: not kept, because it reads the paper's text.

**Agent**

The figure bars reproduce the printed F and p values. That settles the repeated-measures error df, and that the p = 0.03 is HbR against HbT. Writing the file.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'PY'
import yaml,sys
HEAD='''# Claims for Niu, Li, Liao, Wang, Zhao, Shu, Zhao & He (2013), PLoS ONE 8(9): e72425.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (PMC3767699, JATS), with its
# Supporting Information S1 (a .doc file with Figures S1 to S5 and Tables S1 and S2). The equations
# and the figures, which the text lacks, were read in the publisher's PDF. No data file of the
# dataset was seen; only its title and description, as quoted in the registry's match record.
#
# Code: the paper links none. It says the metrics were computed with "an in-house GRETNA package".
# The public GRETNA was read as the nearest source (github.com/sandywang/GRETNA, commit
# 65f43eddd585f677d619ae7f509ab38b80583a55, version 2.0.0 of 2019, later than the paper). It holds
# the network metrics, thresholding, random networks and AUC, and no ICC. Where a criterion takes a
# detail from it, the criterion says "GRETNA". The procedure the paper defers to is its reference 12
# (Niu et al. 2012, doi:10.1371/journal.pone.0045771), also read, cited as "ref. 12".
#
# Data the paper used: 21 healthy right-handed students (21 to 27 years, 17 male), 18 kept after
# three were excluded for poor probe contact. Each had two eyes-closed resting-state sessions of 11
# minutes, 20 minutes apart. CW6 system, 690 and 830 nm, 12 sources and 24 detectors, 46 channels
# over the whole head (3.2 cm separation), 25 Hz. HbO, HbR and HbT (their sum). The first minute was
# dropped, leaving 15,000 samples per session. Two versions of the signals were analysed, one
# band-passed at 0.009 to 0.08 Hz without ICA (the main results, Figures 3 to 9) and one denoised
# with temporal ICA (Figures 10, 11, 12D to 12F and Supporting Information S1). Claims whose id
# starts with "ica-" rest on the second, and the others on the first. The paper analysed each
# hemoglobin signal separately, so the ICA claims are given for HbO apart from HbR and HbT.
#
# Details the paper leaves open, named in the criteria they bear on:
# - whether the ICA-denoised signals were also band-passed (and the filter's type and order);
# - whether negative ICCs were set to zero before averages and correlations. The Methods say they
#   were; the histograms of Figure S2B and points of Figure S2C show negative values;
# - how path length is taken in a disconnected network, and how a metric that is undefined at some
#   sparsities (beta and r in very sparse or nearly full networks) enters the AUC;
# - the modularity algorithm, the edge-wise or node-wise form of assortativity, and the number of
#   random networks;
# - the settings of the correlation matrix randomization.
#
# Inconsistencies within the paper: the mean HbT ICC after ICA is 0.71 in the Results and 0.65 in
# Figure S2; the HbO and HbT columns of Table S2 are identical; the HbT standard deviation in Table
# S1 is printed as 0.23, and the 18 values above it give 0.13; the HbR counts of connections (244,
# 333, 328) add to 905 and not the 902 stated; the text excepts only beta in HbR from "not
# significantly different", and Table 2 also gives p = 0.02 for r in HbR; the printed error degrees
# of freedom of the ANOVAs (9 and 45) do not give the printed p-values, which follow from
# repeated-measures error degrees of freedom of 18 and 90.
#
# Tolerances are 10% of the reported value. The standard deviations the paper prints beside its
# means describe the spread over connections, subjects or nodes, not the uncertainty of the mean,
# and are not used as tolerances. Values read from a bar are marked "read from Figure".
'''
RULE=' Every reading named here is run, and the outcome is the one they all give.'
BP='Signals band-passed at 0.009 to 0.08 Hz with the first minute dropped, without ICA (Methods, Data acquisition and preprocessing); the filter type is not stated, and a zero-phase filter is a standard choice. '
IC=('ICA-denoised signals with the first minute dropped (Methods, Denoising using independent component analysis). The paper does not say whether they were also band-passed. The readings are (i) no further filter, as the Discussion contrasts "frequency-based and ICA-based denoising approaches, respectively", and (ii) the 0.009 to 0.08 Hz band-pass of the main analysis applied as well. ')
RS='Pearson correlation between the time series of every pair of the 46 channels, per subject and session (Methods, Network construction). '
ICC='ICC = (MSb - MSw) / (MSb + (k - 1) MSw) from a one-way ANOVA with random participant effects on the 18 x 2 matrix, k = 2 (Methods, Test-retest reliability analysis, equation 4). '
NEG='Negative ICCs are (a) set to zero, as the Methods state, or (b) kept, as Figure S2 shows for the ICA results. '
NET='Each correlation matrix is thresholded to a binary graph at sparsities 0.01 to 0.99 in steps of 0.01 (Methods, Network construction), keeping the largest absolute correlations (ref. 12, equation 1, and GRETNA). '
AUC='The AUC over sparsity is the trapezoidal sum (GRETNA). '
GL=('Cp, Lp, gamma, lambda, sigma, Eloc, Eglob, Q, beta and r as the Methods define them (Network analysis). Settled by a cited source: gamma and lambda divide by the mean over random networks with the same nodes, edges and degree distribution (Methods, Small-world), made by Maslov rewiring (its ref. 33; GRETNA tries twice as many swaps as edges); Q maximised with the spectral algorithm of Newman 2006 (the paper\'s ref. 35; GRETNA\'s greedy algorithm is a variant); beta is minus the slope of log clustering on log degree over nodes where both are above zero (equation 2, GRETNA). '
 'Open: Lp in a disconnected graph is (a) the harmonic mean (GRETNA) or (b) the mean over connected pairs (the Methods\' wording); r is (a) Newman\'s edge-wise coefficient (ref. 37, GRETNA) or (b) the correlation of a node\'s degree with the mean degree of its neighbors (the Methods\' wording); sparsities where a metric is undefined are (a) left out for all subjects and sessions or (b) counted as zero, for neither source says; the number of random networks is not stated, and is (a) 1000 (ref. 12) or (b) 100 (GRETNA\'s default). ')
ND='Nodal degree, efficiency (mean inverse shortest path length to all other nodes) and betweenness (equation 3) as in Methods, Nodal degree, efficiency, and betweenness. '
GR='Grades as in the Methods, with fair to excellent meaning ICC of 0.4 or more. '
def E(*a): return [dict(quantity=q,value=v,tolerance=t) for q,v,t in a]
def e(q,v): return (q,v,round(v*.1,4))
def S(about,test,p,rel=None,stat=None,n=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if n:d['n']=n
    return d
C=[]
def c(id,st,src,quote=None,stats=None,exp=None,crit=None,inf=None):
    d=dict(id=id,statement=st,source=src)
    if quote:d['quote']=quote
    if inf:d['inferred']=inf
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    if crit:d['criterion']=crit.strip()
    C.append(d)
N='1035 connections'; PC='Pearson correlation'
R1='Results, TRT reliability of RSFC maps, paragraph 1'; R2='Results, TRT reliability of RSFC maps, paragraph 2'
G1='Results, TRT reliability of global network metrics, paragraph 1'; G2='Results, TRT reliability of global network metrics, paragraph 2'
N1='Results, TRT reliability of nodal metrics, paragraph 1'; N2='Results, TRT reliability of nodal metrics, paragraph 2'
I='Results, TRT reliability of network metrics after denoising using ICA'
GRP='The group map of a session is the mean of the 18 subjects\' correlation matrices (ref. 12 averages the individual matrices; no Fisher transform is mentioned). The maps of the two sessions are compared over the 1035 connections by Pearson correlation. '
def three(f,a,b,d): return E(e('HbO '+f,a),e('HbR '+f,b),e('HbT '+f,d))
c('rsfc-group-similarity','The group-level RSFC maps of the two sessions are highly similar for HbO (r = 0.93), HbR (r = 0.89) and HbT (r = 0.92).',R1+'; Figure 3A to 3C',
 'the spatial patterns of the RSFC maps exhibited high similarity between sessions across HbO, HbR, and HbT ... (HbO: r = 0.93, p <0.0001; HbR: r = 0.89, p <0.0001; HbT: r = 0.92, p <0.0001)',
 [S(x,PC,.0001,'<','r = '+r,N) for x,r in (('HbO','0.93'),('HbR','0.89'),('HbT','0.92'))],three('correlation between session maps',.93,.89,.92),
 BP+RS+GRP+'Reproduced when all three values are within tolerance with p < 0.0001; partially when one or two are.')
c('rsfc-individual-similarity','Each participant\'s RSFC maps correlate between the two sessions (p < 0.001 for every participant and signal), with mean correlations of 0.70 for HbO, 0.67 for HbR and 0.69 for HbT.',R1+'; Table 1',
 'The RSFC maps between sessions also manifested high similarities ( p <0.001) for each participant and each hemoglobin concentration signal; the average correlation coefficients across subjects were 0.70±0.09 (mean and standard deviation) for HbO, 0.67±0.13 for HbR, and 0.69±0.10 for HbT',
 [S('each participant and signal',PC,.001,'<',n=N+' per participant')],three('mean individual correlation between sessions',.70,.67,.69),
 BP+RS+'For each subject, the Pearson correlation between sessions over the 1035 connections (Table 1). Reproduced when the three means are within tolerance and every correlation has p < 0.001; partially when this holds for one or two signals.')
c('rsfc-icc-mean','Resting-state functional connections have good test-retest reliability on average, with mean ICC over the 1035 connections of 0.70 for HbO, 0.65 for HbR and 0.71 for HbT.',R2+'; Figure 4A and 4B',
 'The average ICC values across all 1035 (i.e., 46×45/2) connections were 0.70±0.15 for HbO, 0.65±0.19 for HbR, and 0.71±0.17 for HbT',None,three('mean ICC over connections',.70,.65,.71),
 BP+RS+ICC+NEG+'Reproduced when the three means are within tolerance; partially when one or two are.'+RULE)
c('rsfc-icc-fair-to-excellent','Most connections have fair to excellent reliability, 985 of 1035 for HbO, 902 for HbR and 948 for HbT.',R2+'; Figure 4',
 'For HbO, 985 of 1035 (95%) functional connections exhibited fair to excellent reliability ... for HbR and HbT, 902 of 1035 (87%) and 948 of 1035 (92%) functional connections exhibited fair to excellent reliability',None,
 three('connections with ICC of 0.4 or more',985,902,948),BP+RS+ICC+GR+'Reproduced when the three counts are within tolerance; partially when one or two are. The grades printed for HbR (244, 333 and 328) add to 905, inside the tolerance. The split into fair, good and excellent is reported and not judged.')
STR='RSFC strength is the group-level correlation of a connection (Figure 4C legend). Its axis reads "Mean correlation", taken as the mean over subjects and both sessions; the paper does not say that both sessions enter, and the mean of session 1 alone and of session 2 alone are the other readings. Pearson correlation of strength with ICC over the 1035 connections. '
c('rsfc-strength-reliability-hbo-hbr','Stronger connections are more reliable for HbO (r = 0.26) and HbR (r = 0.25).',R2+'; Figure 4C',
 "a Pearson's correlation analysis revealed significant positive correlations between RSFC strength and reliability for HbO ( r = 0.26, p <0.0001) and HbR ( r = 0.25, p <0.0001) signals",
 [S('HbO',PC,.0001,'<','r = 0.26',N),S('HbR',PC,.0001,'<','r = 0.25',N)],E(e('HbO correlation of strength and ICC',.26),e('HbR correlation of strength and ICC',.25)),
 BP+RS+ICC+NEG+STR+'Reproduced when both correlations are within tolerance with p < 0.0001; partially when both are positive at p < 0.05, the threshold of the legend, outside the tolerance, or when one signal alone meets the full test.'+RULE)
c('rsfc-strength-reliability-hbt-absent','For HbT, connection strength and reliability are not correlated (r = 0.03).',R2+'; Figure 4C','whereas no significant correlations were found for HbT ( r = 0.03, p >0.05)',
 [S(None,PC,.05,'>','r = 0.03',N)],None,BP+RS+ICC+'Negative ICCs set to zero, as the Methods state (kept in a variant). Strength is the mean correlation over subjects and both sessions (Figure 4C axis; each session alone is a variant). A claim of absence, reproduced when the Pearson correlation over the 1035 connections has p > 0.05 and not reproduced otherwise. The coefficient is reported either way.')
TS='The paper shows this with graded maps and gives no test. '
c('global-reliability-threshold-sensitive','The reliability of the ten global network metrics varies considerably with the sparsity threshold, for all three signals.',G1+'; Figure 5',
 'In general, the reliability of the network metrics manifested considerable variation across the sparsity threshold values',None,None,
 BP+RS+NET+GL+ICC+'ICC of each metric at each sparsity. '+TS+'The Discussion extends it to "all global metrics". Reproduced when, for each signal, every metric\'s ICC falls in at least two of the five grades of Figure 5 across the thresholds; partially when this holds for at least half of the 30 metric and signal pairs.'+RULE)
c('eglob-fair-to-excellent-0.1-0.7'.replace('.',''),'Global efficiency has fair to excellent reliability at sparsities from 0.1 to 0.7 for each hemoglobin signal.',G1+'; Figure 5',
 'global efficiency E glob exhibited fair to excellent reliability in the threshold ranges of 0.1 to 0.7 for each hemoglobin signal',None,None,
 BP+RS+NET+'Eglob is the mean inverse shortest path length (Methods, Efficiency). '+ICC+'"In the threshold ranges of 0.1 to 0.7" can mean (a) every sparsity from 0.10 to 0.70, or (b) most of them (over half). Reproduced when, under one reading, the ICC is 0.4 or more for all three signals; partially when it is for one or two signals. The share of the 61 thresholds is reported.')
PT='Paired t-test across the 18 subjects, session 1 against session 2, on the AUC of each metric, at p of 0.05 without correction (none is mentioned). '
c('global-metrics-no-session-difference','The AUC of almost every global metric does not differ between sessions; the text names beta for HbR as the only exception.',G2+'; Table 2',
 'The results indicated that almost all parameters (except β in HbR) were not significantly different (paired t-tests, p >0.05, Table 2 )',
 [S('all metrics and signals except beta in HbR, as the text states','paired t-test',.05,'>',n='18 subjects'),S('beta in HbR (Table 2)','paired t-test',.03,None,'t = 2.44','18 subjects'),S('r in HbR (Table 2), which the text does not mention','paired t-test',.02,None,'t = -2.63','18 subjects')],None,
 BP+RS+NET+GL+AUC+PT+'A claim of absence for "almost all" of 30 tests; the paper\'s own table has 28 of 30 with p > 0.05. Reproduced when at least 28 tests have p > 0.05, and not reproduced otherwise. All t and p values are reported. Absence is judged with the first option of each open detail, and the others are variants.')
c('global-auc-icc-by-signal','From the AUC, almost all global metrics are fairly to excellently reliable for HbO (not beta) and HbR (not r), and four of ten for HbT. Averaged over metrics, the ICC is highest for HbR (0.60), then HbO (0.55), then HbT (0.36).',G2+'; Figure 6A to 6C',
 'For both HbO and HbR signals, almost all network metrics consistently exhibited fair to excellent reliability (except β in HbO and r in HbR showing poor and low reliability, respectively). In contrast, four of ten metrics showed fair to excellent reliability for HbT ( Fig. 6C ). Numerically, the ICC values for HbR were the highest ( ICC = 0.60, averaged across all metrics), followed by HbO (mean ICC = 0.55); HbT had the lowest relative ICC values (mean ICC = 0.36)',None,
 E(e('HbO mean ICC over the ten metrics',.55),e('HbR mean ICC over the ten metrics',.60),e('HbT mean ICC over the ten metrics',.36)),
 BP+RS+NET+GL+AUC+ICC+'Negative ICCs set to zero (Methods; gamma for HbT is drawn at zero in Figure 6C). '+GR+'Reproduced when the three means are within tolerance and in the stated order; partially when the order holds and not every value. The count of fair to excellent metrics (nine, nine and four in the text) is reported.'+RULE)
c('global-icc-differs-by-signal','The reliability of the global metrics differs between the three hemoglobin signals, and HbR has the best relative reliability.',G2,
 'the reliability of all network metrics from the three different hemoglobin concentration signals exhibited significant differences [F(2, 9) = 5.20; p = 0.017] and that HbR generally displayed the best relative reliability (paired t-tests, p = 0.03)',
 [S('three signals','one-way repeated measures ANOVA',.017,None,'F(2, 9) = 5.20','10 global metrics'),S('HbR against another signal, which the text does not name','paired t-test',.03,n='10 global metrics')],None,
 BP+RS+NET+GL+AUC+ICC+'One-way repeated measures ANOVA on the AUC-based ICCs, metrics as the repeated units and signal as the factor. The printed p follows from F(2, 18), so the error degrees of freedom are 18. The paired t-test can be read as HbR against (a) HbT, for which the bars of Figure 6 give p of about 0.03, or (b) HbO, for which they give about 0.13. Reproduced when the ANOVA has p < 0.05, HbR has the highest mean and, under one reading, the t-test has p < 0.05; partially when the ANOVA alone holds.'+RULE)
c('cp-eglob-most-reliable','The clustering coefficient and global efficiency are the most reliable global metrics, with an average ICC described as excellent (above 0.7) across the three signals.',G2+'; Figure 6; values in the Abstract',
 'the clustering coefficient C p and global efficiency measure E glob displayed relatively better reliability, with an average reliability level of excellent ( ICC > 0.7) across the HbO, HbR, and HbT signals',None,
 E(*[e(q,v) for q,v in (('Cp ICC, HbO',.76),('Cp ICC, HbR',.78),('Cp ICC, HbT',.53),('Eglob ICC, HbO',.76),('Eglob ICC, HbR',.70),('Eglob ICC, HbT',.78))]),
 BP+RS+NET+GL+AUC+ICC+'Reproduced when Cp and Eglob have the two highest ICCs averaged over the signals and at least four of the six values are within tolerance; partially when only one of these holds. The printed Cp values average 0.69, so the 0.7 is not applied to Cp as a strict bound.'+RULE)
c('nodal-betweenness-least-reliable-by-threshold','Nodal reliability changes with sparsity, and betweenness is the least reliable nodal metric across thresholds, while degree and efficiency are higher and comparable, for all three signals.',N1+'; Figure 7',
 'Visually, betweenness exhibited the worst reliability across the range of thresholds, while the reliabilities of degree and efficiency were higher and comparable to one another for the HbO, HbR, and HbT signals',None,None,
 BP+RS+NET+ND+ICC+TS+'At each sparsity the ICC is averaged over the 46 nodes. Reproduced when, for each signal, betweenness has the lowest mean ICC at more than half of the 99 thresholds and the mean ICC of every metric spans at least two grades; partially when this holds for one or two signals. "More than half" is a rule fixed here, since the paper judged by eye.')
c('nodal-fair-to-excellent-41-of-46','About 90% of the nodes (41 of 46) have fair to excellent reliability, spread over the whole brain.',N1+'; Figure 8A and 8B',
 'The nodes with fair to excellent reliability held ∼90% (41/46) of the total nodes and were distributed widely throughout the whole brain',None,E(e('nodes with ICC of 0.4 or more',41)),
 BP+RS+NET+ND+AUC+ICC+GR+'The text does not say which metric or signal the 41 counts. The readings, from the panels it cites (HbO and HbR), are (a) degree for HbO, (b) degree for HbR, (c) efficiency for HbO, (d) efficiency for HbR, and (e) the mean of these four. Reproduced when the count is within tolerance under one reading. The counts for betweenness and HbT are reported.')
AN='Two-factor repeated measures ANOVA on the AUC-based ICCs, nodes as the repeated units, with metric (three levels) and signal (three levels) as factors. '
c('nodal-icc-anova','Nodal reliability depends on the metric and on the hemoglobin signal, and the two factors interact.',N2+'; Figure 9A and 9B',
 'The results showed a significant main effect of network measures [ F (2, 45) = 63.47, p <0.0001] ( Fig. 9A ) and a significant main effect of concentration signals [ F (2, 45) = 5.54, p = 0.0054] ( Fig. 9B ). There was also a significant interaction between network measures and concentration signals [ F (2, 45) = 11.79, p <0.0001]',
 [S('main effect of nodal metric','two-factor repeated measures ANOVA',.0001,'<','F(2, 45) = 63.47','46 nodes'),S('main effect of signal','two-factor repeated measures ANOVA',.0054,None,'F(2, 45) = 5.54','46 nodes'),S('interaction','two-factor repeated measures ANOVA',.0001,'<','F(2, 45) = 11.79','46 nodes')],None,
 BP+RS+NET+ND+AUC+ICC+NEG+AN+'The printed p of 0.0054 follows from 90 error degrees of freedom. Reproduced when both main effects and the interaction have p < 0.05; partially when one or two do.'+RULE)
TT='Paired t-tests over the 46 nodes of the AUC-based ICCs, without correction (none is mentioned). '
def nod(a): return [(f'{s} mean nodal ICC, {m} (read from Figure {a})') for s in ('HbO','HbR','HbT') for m in ('degree','efficiency','betweenness')]
def nexp(a,v,sel): return E(*[e(q,x) for q,x in zip(nod(a),v) if q[:3] in sel])
V9=(.71,.70,.56,.67,.69,.37,.66,.66,.52);V11=(.69,.70,.52,.71,.74,.39,.63,.64,.46)
c('nodal-degree-efficiency-above-betweenness','Nodal degree and efficiency are more reliable than nodal betweenness for HbO, HbR and HbT.',N2+'; Figure 9A',
 'Post hoc comparisons (paired t-tests) showed that the reliability of degree and efficiency was concordant and was higher than that of betweenness ( p <0.0001) for HbO, HbR, and HbT',
 [S('degree and efficiency against betweenness, each signal','paired t-test',.0001,'<',n='46 nodes')],nexp('9A',V9,('HbO','HbR','HbT')),
 BP+RS+NET+ND+AUC+ICC+NEG+TT+'Reproduced when all six tests have p < 0.0001 with betweenness lower and at least six of the nine means are within tolerance; partially when betweenness is lower at p < 0.05 in all six tests, or the full test holds for one or two signals.'+RULE)
c('nodal-degree-efficiency-no-signal-difference','The reliability of nodal degree and of nodal efficiency does not differ among the three hemoglobin signals.',N2+'; Figure 9B',
 'The high reliability of degree and efficiency did not significantly differ among these three concentration signals ( p > 0.05)',
 [S('degree and efficiency, each pair of signals','paired t-test',.05,'>',n='46 nodes')],None,
 BP+RS+NET+ND+AUC+ICC+'Negative ICCs set to zero, as the Methods state (kept in a variant). '+TT+'A claim of absence, reproduced when none of the six tests (three pairs of signals, two metrics) has p < 0.05, and not reproduced when any does. The differences are reported.')
RM='gamma, lambda and sigma are recomputed with random networks from the correlation matrix randomization of the paper\'s ref. 58 (Zalesky et al. 2012), which draws random correlation matrices matched to the real one and thresholds them at the same sparsity. The paper gives no settings for it, and none of its sources read here does; the author takes them from ref. 58. '
RQ='We found that the reliability of these three metrics was largely improved ( Fig. 12 ) as compared to the results obtained from that topology randomization method ( Fig. 6 and Fig. 10 )'
D2='Discussion, TRT reliability of global network metrics, paragraph 2'
CMP=ICC+AUC+'Lp, undefined sparsities and the number of random networks are read as for the topology-randomized values (Lp harmonic or over connected pairs; undefined sparsities left out or zero; 1000 networks, ref. 12, or 100, GRETNA). '
c('correlation-randomization-improves-reliability','Normalizing by random networks from randomized correlation matrices, in place of rewired graphs, raises the reliability of gamma, lambda and sigma for all three signals.',D2+'; Figure 12A to 12C against Figure 6',RQ,None,None,
 BP+RS+NET+RM+CMP+'The paper gives no test. Reproduced when the ICC is higher than with degree-preserving rewiring for all nine metric and signal pairs; partially when it is for at least five.'+RULE)
# ICA
c('ica-rsfc-group-similarity-hbo','After ICA denoising, the group-level HbO RSFC maps of the two sessions are highly similar (r = 0.92).','Supporting Information S1, Figure S1A','High similarity between sessions was observed in both the qualitative visual inspection and quantitative correlational analysis. Figure S2, Reliability analysis of ICA-derived RSFC maps',
 [S('HbO',PC,0,None,'r = 0.92',N)],E(e('HbO correlation between session maps',.92)),IC+RS+GRP+'Reproduced when the correlation is within tolerance. The value is printed in the figure panel.'+RULE)
c('ica-rsfc-group-similarity-hbr-hbt','After ICA denoising, the group-level RSFC maps of the two sessions are highly similar for HbR (r = 0.90) and HbT (r = 0.91).','Supporting Information S1, Figure S1B and S1C','High similarity between sessions was observed in both the qualitative visual inspection and quantitative correlational analysis. Figure S2, Reliability analysis of ICA-derived RSFC maps',
 [S('HbR',PC,0,None,'r = 0.90',N),S('HbT',PC,0,None,'r = 0.91',N)],E(e('HbR correlation between session maps',.90),e('HbT correlation between session maps',.91)),IC+RS+GRP+'Reproduced when both correlations are within tolerance; partially when one is. The values are printed in the figure panels.'+RULE)
q='at the individual level, the RSFC maps still remain a high correlation between two sessions after denoising using ICA (Table S1 in Supporting Information S1 )'
IND='For each subject, the Pearson correlation between sessions over the 1035 connections (Table S1). The values of all subjects are shown beside the table\'s, sorted, as subject numbers may not correspond. '
c('ica-rsfc-individual-similarity-hbo','After ICA denoising, each participant\'s HbO RSFC maps still correlate between sessions, with a mean correlation of 0.66 over the 18 participants (range 0.36 to 0.84).',I+'; Table S1',q,[S('the weakest participant (18), HbO',PC,1.57e-32,None,'r = 0.36',N)],E(e('HbO mean individual correlation between sessions',.66)),
 IC+RS+IND+'Reproduced when the mean is within tolerance and every correlation is positive with p < 0.001, the bound the Results give for the analysis without ICA.'+RULE)
c('ica-rsfc-individual-similarity-hbr-hbt','After ICA denoising, each participant\'s RSFC maps still correlate between sessions, with mean correlations of 0.66 for HbR and 0.64 for HbT.',I+'; Table S1',q,None,E(e('HbR mean individual correlation between sessions',.66),e('HbT mean individual correlation between sessions',.64)),
 IC+RS+IND+'Reproduced when both means are within tolerance and every correlation is positive with p < 0.001, the bound the Results give for the analysis without ICA; partially when this holds for one signal.'+RULE)
c('ica-rsfc-icc-mean-hbo','After ICA denoising, the mean ICC of the 1035 HbO connections is 0.63, close to the value without ICA.',I+'; Figure S2A and S2B','the ICC values of RSFC maps with ICA denosing were 0.63±0.20 for HbO',None,E(e('HbO mean ICC over connections',.63)),IC+RS+ICC+NEG+'Reproduced when the mean is within tolerance. The standard deviation (0.20) is reported.'+RULE)
c('ica-rsfc-icc-mean-hbr-hbt','After ICA denoising, the mean ICC of the 1035 connections is 0.68 for HbR and 0.71 for HbT in the text (0.65 for HbT in Figure S2).',I+'; Figure S2A and S2B','0.68±0.20 for HbR, and 0.71±0.21 for HbT, which was highly compatible with the results without ICA analysis',None,E(e('HbR mean ICC over connections',.68),e('HbT mean ICC over connections, Results text',.71),e('HbT mean ICC over connections, Figure S2',.65)),
 IC+RS+ICC+NEG+'The paper gives two values for HbT, (a) 0.71 in the Results and (b) 0.65 in the panel and legend of Figure S2, and either may be matched. Reproduced when HbR and HbT are both within tolerance; partially when one is.'+RULE)
c('ica-rsfc-strength-reliability-hbo','After ICA denoising, stronger HbO connections are more reliable (r = 0.21).','Supporting Information S1, Figure S2C','positive correlations were found for HbO signals, suggesting stronger RSFC leads to higher reliability for this signal',[S('HbO',PC,.0001,'<','r = 0.21',N)],E(e('HbO correlation of strength and ICC',.21)),
 IC+RS+ICC+NEG+STR.replace('4C','S2C')+'Reproduced when the correlation is within tolerance with p < 0.0001; partially when it is positive at p < 0.05, the threshold of the legend, outside the tolerance.'+RULE)
C[-1]['quote']='Significant ( p <0.05) p ositive correlations were found for HbO signals, suggesting stronger RSFC leads to higher reliability for this signal'
c('ica-rsfc-strength-reliability-hbr-hbt-absent','After ICA denoising, connection strength and reliability are not correlated for HbR (r = 0.04) or HbT (r = 0.02).','Supporting Information S1, Figure S2C',None,[S('HbR',PC,.05,'>','r = 0.04',N),S('HbT',PC,.05,'>','r = 0.02',N)],None,
 IC.replace('The readings are (i)','The test is run with (i)').replace('and (ii)','and as a variant with (ii)')+RS+ICC+'Negative ICCs kept, as Figure S2C shows them (set to zero in a variant). Strength is the mean correlation over subjects and both sessions (the axis of Figure S2C; each session alone is a variant). A claim of absence, reproduced when neither Pearson correlation over the 1035 connections has p < 0.05, and not reproduced when either does. The coefficients are reported.',
 inf='Read from the values printed in the panels of Figure S2C. The legend names only HbO as significant, and no sentence states the absence for HbR and HbT.')
IG=IC+RS+NET+GL+AUC+ICC+'Negative ICCs set to zero (Methods). '+GR
c('ica-global-icc-hbo','After ICA denoising, the HbO global metrics have a mean AUC-based ICC of 0.48 over the ten metrics.',I+'; Figure 10A','followed by HbO (mean ICC = 0.48) and HbT (mean ICC = 0.40)',None,E(e('HbO mean ICC over the ten metrics',.48)),
 IG+'Reproduced when the mean is within tolerance. The ten ICCs are reported beside the bars of Figure 10A, which read about Cp 0.55, Lp 0.57, gamma 0.28, lambda 0.52, sigma 0.27, Eloc 0.61, Eglob 0.78, Q 0.58, beta 0.42 and r 0.21 (seven fair or better).'+RULE)
c('ica-global-icc-by-signal','After ICA denoising, the mean AUC-based ICC of the global metrics is highest for HbR (0.60), followed by HbO (0.48) and HbT (0.40).',I+'; Figure 10A to 10C','the ICC values for HbR were the highest ( ICC = 0.60, averaged across all metrics), followed by HbO (mean ICC = 0.48) and HbT (mean ICC = 0.40)',None,
 E(e('HbO mean ICC over the ten metrics',.48),e('HbR mean ICC over the ten metrics',.60),e('HbT mean ICC over the ten metrics',.40)),IG+'Reproduced when the three means are within tolerance and in the stated order; partially when the order holds and not every value.'+RULE)
EQ='the global efficiency E glob still displayed the highest reliability (the average ICC = 0.83 across the HbO, HbR, and HbT signals) among all 10 global metrics'
c('ica-eglob-most-reliable-hbo','After ICA denoising, global efficiency is the most reliable of the ten global metrics for HbO (ICC about 0.78).',I+'; Figure 10A',EQ,None,E(e('HbO Eglob ICC (read from Figure 10A)',.78)),
 IG+'Reproduced when Eglob has the highest ICC of the ten and its value is within tolerance; partially when one of these holds. The quoted average is over the three signals, and the HbO value is the bar of Figure 10A.'+RULE)
c('ica-eglob-most-reliable-all-signals','After ICA denoising, global efficiency is the most reliable of the ten global metrics, with an average ICC of 0.83 over the three signals.',I+'; Figure 10 and Figure S3',EQ,None,E(e('Eglob ICC averaged over HbO, HbR and HbT',.83)),
 IG+'The highest reliability is read as the highest ICC averaged over the three signals. Reproduced when Eglob has it and the value is within tolerance; partially when one of these holds.'+RULE)
SQ='There were no significant differences in the ICA-derived global network metrics between sessions (Table S2 in Supporting Information S1 )'
AB=' Absence is judged with the first option of each open detail, and the others are variants. The t and p values are reported.'
c('ica-global-metrics-no-session-difference-hbo','After ICA denoising, none of the ten global metrics (AUC) differs between sessions for HbO.',I+'; Table S2',SQ,[S('closest to significance, Q in HbO','paired t-test',.14,None,'t = 1.56','18 subjects')],None,
 IC+RS+NET+GL+AUC+PT+'A claim of absence, reproduced when no metric has p < 0.05 and not reproduced when any does. The HbO column of Table S2 is identical to the HbT column, so one of them may be a copying error and the match of single t values is not judged.'+AB)
c('ica-global-metrics-no-session-difference-hbr-hbt','After ICA denoising, none of the ten global metrics (AUC) differs between sessions for HbR or HbT.',I+'; Table S2',SQ,[S('closest to significance, Eglob in HbR','paired t-test',.22,None,'t = -1.27','18 subjects'),S('closest to significance, Q in HbT','paired t-test',.14,None,'t = 1.56','18 subjects')],None,
 IC+RS+NET+GL+AUC+PT+'A claim of absence, reproduced when no metric has p < 0.05 in either signal and not reproduced when any does.'+AB)
TQ='For global and nodal network metrics, the reliability was threshold-sensitive and varied among both network metrics and hemoglobin concentration signals'
def th(sig,fig): return IC+RS+NET+GL+ND+ICC+'ICC of each global metric, and of each nodal metric at each node, at each sparsity. '+TS+'Reproduced when '+sig+' every global metric\'s ICC, and every nodal metric\'s median ICC over nodes, falls in at least two of the five grades across the thresholds, as in Figures '+fig+'; partially when this holds for at least half of them.'+RULE
c('ica-reliability-threshold-sensitive-hbo','After ICA denoising, the reliability of HbO global and nodal metrics depends on the sparsity threshold and differs between metrics.',I+'; Figures S3A and S4A',TQ,None,None,th('for HbO','S3A and S4A'))
c('ica-reliability-threshold-sensitive-hbr-hbt','After ICA denoising, the reliability of HbR and HbT global and nodal metrics depends on the sparsity threshold and differs between metrics.',I+'; Figures S3B, S3C, S4B and S4C',TQ,None,None,th('for both HbR and HbT','S3 and S4'))
NQ='both the nodal degree and efficiency centralities showed higher ICC values than the betweenness centrality ( p <0.0001) for all three hemoglobin concentration signals'
ID=IC+RS+NET+ND+AUC+ICC+NEG
c('ica-nodal-degree-efficiency-above-betweenness-hbo','After ICA denoising, nodal degree and efficiency are more reliable than betweenness for HbO.',I+'; Figure 11A',NQ,[S('degree and efficiency against betweenness, HbO','paired t-test',.0001,'<',n='46 nodes')],nexp('11A',V11,('HbO',)),
 ID+TT+'Reproduced when both tests have p < 0.0001 with betweenness lower and the three means are within tolerance; partially when betweenness is lower at p < 0.05 in both tests and the rest does not hold.'+RULE)
c('ica-nodal-degree-efficiency-above-betweenness-hbr-hbt','After ICA denoising, nodal degree and efficiency are more reliable than betweenness for HbR and HbT.',I+'; Figure 11A',NQ,[S('degree and efficiency against betweenness, HbR and HbT','paired t-test',.0001,'<',n='46 nodes')],nexp('11A',V11,('HbR','HbT')),
 ID+TT+'Reproduced when all four tests have p < 0.0001 with betweenness lower and at least four of the six means are within tolerance; partially when betweenness is lower at p < 0.05 in all four tests, or the full test holds for one signal.'+RULE)
c('ica-nodal-fair-to-excellent-hbo','After ICA denoising, most nodes have fair to excellent reliability for HbO degree (43 of 46) and efficiency (42 of 46).','Supporting Information S1, Figure S5A',None,None,E(e('HbO nodes with degree ICC of 0.4 or more (counted in Figure S5A)',43),e('HbO nodes with efficiency ICC of 0.4 or more (counted in Figure S5A)',42)),
 IC+RS+NET+ND+AUC+ICC+GR+'Reproduced when both counts are within tolerance; partially when one is. The count for betweenness (32 of 46 in the figure) is reported.'+RULE,
 inf='Counted from the colors of the nodes in Figure S5A. The Results give a count (41 of 46) only for the analysis without ICA.')
c('ica-nodal-degree-efficiency-concordant-across-signals','After ICA denoising, the reliability of nodal degree and efficiency is concordant across HbO, HbR and HbT.','Figure 11B and legend','Each of these three concentration signals was denoised using ICA. Note that the reliability of nodal degree and efficiency is concordant across HbO, HbR, and HbT',None,None,
 IC+RS+NET+ND+AUC+ICC+'Negative ICCs set to zero, as the Methods state (kept in a variant). '+TT+'Figure 11B marks no difference between signals for degree or efficiency, and its only mark is for p < 0.0001. The Results use p > 0.05 for the same comparison without ICA, and that threshold is taken. A claim of absence, reproduced when none of the six tests (three pairs of signals, two metrics) has p < 0.05, and not reproduced when any does. Tests between 0.0001 and 0.05 are pointed out.')
c('ica-changes-reliability-of-single-metrics','Against the analysis without ICA, ICA denoising slightly raises the ICC of Eloc and Eglob for all three signals and slightly lowers that of Cp and Lp for HbO and HbT.',I+'; Figure 6 against Figure 10',
 'E loc and E glob slightly increased for HbO, HbR, and HbT signals, whereas the ICC values of C p and L p slightly decreased for HbO and HbT signals, as compared to the results without ICA denosing',None,None,
 'Needs both versions of the signals, band-passed at 0.009 to 0.08 Hz without ICA and ICA-denoised. '+IC+RS+NET+'Cp, Lp, Eloc and Eglob as the Methods define them; Lp in a disconnected graph is the harmonic mean (GRETNA) or the mean over connected pairs (Methods\' wording). '+AUC+ICC+'The paper gives no test. Reproduced when all ten changes have the stated sign; partially when at least six do.'+RULE)
c('ica-correlation-randomization-improves-reliability-hbo','After ICA denoising, normalizing by random networks from randomized correlation matrices raises the reliability of gamma, lambda and sigma for HbO.',D2+'; Figure 12D against Figure 10A',RQ,None,None,
 IC+RS+NET+RM+CMP+'The paper gives no test. Reproduced when the ICC is higher than with degree-preserving rewiring for all three metrics; partially when it is for two. The bars read about 0.77, 0.78 and 0.73 (Figure 12D) against 0.28, 0.52 and 0.27 (Figure 10A), and are reported and not judged.'+RULE)
c('ica-correlation-randomization-improves-reliability-hbr-hbt','After ICA denoising, normalizing by random networks from randomized correlation matrices raises the reliability of gamma, lambda and sigma for HbR and HbT.',D2+'; Figure 12E and 12F against Figure 10B and 10C',RQ,None,None,
 IC+RS+NET+RM+CMP+'The paper gives no test. Reproduced when the ICC is higher than with degree-preserving rewiring for all six metric and signal pairs; partially when it is for at least four.'+RULE)
class D(yaml.SafeDumper):
    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)
body=yaml.dump(dict(schema_version=2,paper='doi:10.1371/journal.pone.0072425',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=96)
assert '—' not in HEAD+body and 'rather' not in HEAD+body
open(sys.argv[1],'w').write(HEAD+body)
print(len(C),*[sum(k in x for x in C) for k in('quote','inferred','statistics','expected','criterion')])
PY
$TMPDIR/v/bin/python $TMPDIR/gen.py claims/niu-2013.yaml && python tools/claims_check.py claims/niu-2013.yaml paper/10.1371-journal.pone.0072425.txt; $TMPDIR/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open('claims/niu-2013.yaml'));
for i in ('ica-rsfc-strength-reliability-hbr-hbt-absent','ica-global-icc-hbo','ica-rsfc-strength-reliability-hbo'):
  print(yaml.dump([c for c in d['claims'] if c['id']==i],width=150,sort_keys=False,allow_unicode=True))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('gen.py').read()
s=s.replace(',Dumper=D,sort_keys',',sort_keys').replace("yaml.dump(dict(","yaml.safe_dump(dict(")
s=s.replace("q,[S('the weakest participant (18), HbO',PC,1.57e-32,None,'r = 0.36',N)],","q,None,")
s=s.replace("Tests between 0.0001 and 0.05 are pointed out.'","Tests between 0.0001 and 0.05 are pointed out.'+AB")
open('gen.py','w').write(s)
E
cd - >/dev/null; $TMPDIR/v/bin/python $TMPDIR/gen.py claims/niu-2013.yaml; python tools/claims_check.py claims/niu-2013.yaml paper/10.1371-journal.pone.0072425.txt; grep -c . claims/niu-2013.yaml; sed -n '44,110p' claims/niu-2013.yaml; $TMPDIR/v/bin/python - <<'E'
import yaml
d=yaml.safe_load(open('claims/niu-2013.yaml'))
for c in d['claims']:
  if c['id'] in ('ica-rsfc-strength-reliability-hbr-hbt-absent','ica-global-icc-hbo','eglob-fair-to-excellent-01-07','ica-nodal-degree-efficiency-above-betweenness-hbo','ica-reliability-threshold-sensitive-hbo'): print(c,'\n')
print([c['id'] for c in d['claims']])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i "s/^RULE=.*/RULE=' Every reading of an open method detail is run, and the outcome is the one they all give.'/; s/counted as zero, for neither source says; the number/counted as zero, as neither source settles it; the number/; s/ICC falls\? in at least two of the five grades of Figure 5/ICC falls in at least two of the five grades of Figure 5/" $TMPDIR/gen.py
$TMPDIR/v/bin/python $TMPDIR/gen.py claims/niu-2013.yaml
python tools/claims_check.py claims/niu-2013.yaml paper/10.1371-journal.pone.0072425.txt
python tools/claims_check.py claims/niu-2013.yaml paper/10.1371-journal.pone.0072425.txt $TMPDIR/supp.txt
grep -ci "rather\|—" claims/niu-2013.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/niu-2013.yaml` with 41 claims. All quotes pass the checker, but run as you specified, on the main text only, it still exits non-zero. It reports two values as not found, both p = 0.14. They come from Table S2, which is only in the supplement `.doc`. With my extracted text of the supplement added, it reports 0 problems. Nothing is committed.

## Text read
- **Paper:** the version of record (PMC3767699), plus Supporting Information S1 (Figures S1 to S5, Tables S1 and S2).
- **Fetched from the publisher:** the article PDF, because `paper/` had none and the text lacks the equations and figures. I also read the 2012 methods paper this one defers to (its reference 12).
- **Code:** the paper links none and only names "an in-house GRETNA package". I read the public GRETNA (commit `65f43ed`, 2019), which is later than the paper and has no ICC code.

## Claims

| | Count |
|---|---|
| Claims | 41 |
| With a quote | 39 |
| With an `inferred` note | 2 |
| With statistics | 17 |
| With expected values | 23 |
| With a criterion | 41 |

There are 18 claims on the band-passed signals and 23 on the ICA-denoised ones. Most ICA claims are split into HbO and HbR/HbT, because the paper analysed each signal separately. The nodal means for Figures 9 and 11 and the HbO global efficiency ICC were read off bars, and two node counts from Figure S5A; these are marked.

## Details the paper leaves open
- **Filtering after ICA:** no further filter, or the 0.009 to 0.08 Hz band-pass as well.
- **Negative ICCs:** set to zero (Methods), or kept (as Figure S2 shows).
- **Path length in disconnected graphs:** harmonic mean, or mean over connected pairs.
- **Assortativity:** Newman's edge-wise form, or the node-wise form in the Methods.
- **Sparsities where a metric is undefined:** left out, or counted as zero.
- **Number of random networks:** 1000 (reference 12), or 100 (GRETNA default).
- **RSFC strength:** mean of both sessions, or each session alone.
- **The "41 of 46" nodes:** degree or efficiency, for HbO or HbR, or the mean of the four.
- **HbR's p = 0.03:** against HbT or HbO. The Figure 6 bars point to HbT.
- **Modularity algorithm:** not stated. I used the spectral method the paper cites, with GRETNA's greedy method as a variant.

## Missing from the paper
- **Correlation-matrix randomization:** no settings are given (three claims). The criteria send the author to reference 58, which I did not read.
- **Threshold-sensitivity and randomization claims:** the paper gives no test for these, so I set the counting rules and the criteria say the paper gives none.

## Inconsistencies in the paper
These are listed in the file's opening comment.
- Mean HbT ICC after ICA is 0.71 in the text and 0.65 in Figure S2. The criterion accepts either.
- The HbO and HbT columns of Table S2 are identical.
- The HbT standard deviation in Table S1 is printed as 0.23, but its values give 0.13.
- The HbR connection counts add to 905, not the stated 902.
- Table 2 shows a second significant HbR metric (r, p = 0.02) that the text does not mention.
- The printed ANOVA error degrees of freedom do not give the printed p-values; 18 and 90 do.

The match record says the dataset was converted from an ICA-denoised file and includes a `code/` folder with at least one ICC script. I did not open it. It may settle some of the open details.

## End of run

35 turns, 5 minutes, $2.47 at API prices, result: success.
