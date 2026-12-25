# srinivasan-2023 · claims · run 51692453003

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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
ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt; grep -rn "000167" --include=* . -l | head; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat tools/claims_check.py; ls papers | head; cat papers/datasets/srinivasan-2023.yaml; ls papers/author-notes | head; ls tools schema* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in paper/*.txt; do echo "== $f"; head -c 2500 "$f"; echo; grep -nE "^(#|==)|^(Introduction|Results|Methods|Materials and methods|Discussion|Supporting information|References)" "$f" | head -80; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 9,150p paper/*.txt | cut -c1-9000 > $TMPDIR/a; wc -c $TMPDIR/a; sed -n 150,260p paper/*.txt > $TMPDIR/b; sed -n 259,632p paper/*.txt > $TMPDIR/c; wc -c $TMPDIR/*; sed -n 635,4006p paper/*.txt > $TMPDIR/d; wc $TMPDIR/d
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002206.txt",
 "offset": 9,
 "limit": 115,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002206.txt",
 "offset": 124,
 "limit": 134,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002206.txt",
 "offset": 258,
 "limit": 375,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the supplement, whose text layer probably garbles its figures.

**Agent calls Bash**

```bash
P=paper/10.1371-journal.pbio.3002206.txt; sed -n 633,4006p $P | awk 'length($0)>70' | cut -c1-1500 > $TMPDIR/e; wc $TMPDIR/e; grep -nE "=== page|#####" $P; grep -niE "zenodo|github|dandiarchive|gitlab" $P | cut -c1-300; for i in 1 2 3; do pdftotext -v 2>&1 | head -1; pdfinfo paper/*supp$i.pdf | grep -E "Pages|Title"; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://api.dandiarchive.org/api/dandisets/000167/" | head -c 3000; echo; curl -sS -m 60 "https://api.dandiarchive.org/api/dandisets/000167/versions/draft/" | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
P=paper/10.1371-journal.pbio.3002206.txt; sed -n 635,1600p $P | awk 'length($0)>45' | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.1371-journal.pbio.3002206.txt; sed -n 1700,1816p $P; sed -n 2060,2508p $P
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.1371-journal.pbio.3002206.txt; sed -n 2509,2660p $P; sed -n 2660,4006p $P | awk 'length($0)>60' | cut -c1-400 | grep -niE "mouse|mice|dataset|repository|zenodo|dandi|github|code" | head -80
```

Result: not kept, because it reads the paper's text.

**Agent**

The text lacks the Data Availability statement, which names the repositories. I'll fetch it from the journal and look for the linked code.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10618007/fullTextXML" -o x.xml; ls -la x.xml; python3 -I - <<'E'
import re
s=open('x.xml',encoding='utf8').read()
for m in re.finditer(r'(?i)data availab',s): print(re.sub('<[^>]+>',' ',s[m.start()-50:m.start()+1800])[:1200]); print('--')
print(set(re.findall(r'https?://[^"<> ]*(?:zenodo|dandi|github|gitlab|g-node)[^"<> ]*',s)))
E
P=$OLDPWD/paper/10.1371-journal.pbio.3002206.txt; sed -n 2660,3240p $P | awk 'length($0)>40' | cut -c1-400
```

**Agent calls Bash**

```bash
P=paper/10.1371-journal.pbio.3002206.txt; sed -n 3290,4006p $P | awk 'length($0)>40' | cut -c1-400; python3 -c "import fitz;print('fitz')"; python3 -c "import pypdf;print('pypdf')"; sed -n 1,80p schemas/claims.schema.json
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37885d77-0338-4da0-902f-6385459da9e1/tool-results; sed -n 2,40p $D/bho73fbwy.txt | cut -c1-3500; grep -niE "dissimilar|overlap|corr|threshold|top (25|10)" $D/bho73fbwy.txt | tail -60 | cut -c1-300
```

```
ta>  Data Availability  The mouse and fly datasets used in this paper are available at the following sites: Mouse:  https://doi.org/10.48324/dandi.000167/0.220928.1306  The repository contains the main dataset, which is the one used in all the main figures, and a supplementary set comprising 4 datasets, which were used in reporting statistics in Table E in  S1 Text . The main dataset is 164, and the supplementary datasets are 163, 7, 8, and 9. The statistics for all datasets are presented in Table E in  S1 Text . Fly:  https://doi.org/10.5281/zenodo.8166598  The repository contains the main dataset, which is the one used in all the main figures, and a supplementary set comprising 7 datasets, which were also used in Figs 4, 6, Fig C in  S1 Text  and Fig F in  S1 Text  as well as Table D in  S1 Text . The main dataset is labelled accordingly, and the supplementary datasets are 110107_1, 110108, 110109_1, 110109_2, 09042009, and 110106_4. Besides the main dataset, Fig 4 used datasets 110107_1, 110108, 110109_1, 110109_2, 09042009, Fig 6 used datasets 110107_1, 110108, 110109_1, 110109_2, 09042009, and Fig F in <xref rid="pbio.3002206.s001" re
--
>    Data Availability  The mouse and fly datasets used in this paper are available at the following sites: Mouse:  https://doi.org/10.48324/dandi.000167/0.220928.1306  The repository contains the main dataset, which is the one used in all the main figures, and a supplementary set comprising 4 datasets, which were used in reporting statistics in Table E in  S1 Text . The main dataset is 164, and the supplementary datasets are 163, 7, 8, and 9. The statistics for all datasets are presented in Table E in  S1 Text . Fly:  https://doi.org/10.5281/zenodo.8166598  The repository contains the main dataset, which is the one used in all the main figures, and a supplementary set comprising 7 datasets, which were also used in Figs 4, 6, Fig C in  S1 Text  and Fig F in  S1 Text  as well as Table D in  S1 Text . The main dataset is labelled
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37885d77-0338-4da0-902f-6385459da9e1/tool-results; tail -110 $D/bgkt3pe4m.txt; grep -niE "similar odor|threshold|correlation|average|cross|fold|gamma" $D/bgkt3pe4m.txt | head -70 | cut -c1-300
```

```
States of America, 102, 12449–12454. 961QC Times Cited:115 Cited References Count:28.
Li, F., Lindsey, J. W., Marin, E. C., Otto, N., Dreher, M., Dempsey, G., Stark, I., Bates, A. S., Pleijzier, M. W., Schlegel, P.,
Nern, A., Takemura, S.-y., Eckstein, N., Yang, T., Francis, A., Braun, A., Parekh, R., Costa, M., Scheffer, L. K., Aso, Y.,
Jefferis, G. S., Abbott, L. F., Litwin-Kumar, A., Waddell, S., & Rubin, G. M. (2020). The connectome of the adult drosophila
mushroom body provides insights into function. eLife, 9, e62576.
Lin, A. C., Bygrave, A. M., de Calignon, A., Lee, T., & Miesenbøck, G. (2014). Sparse, decorrelated odor coding in the
mushroom body enhances learned odor discrimination. Nature neuroscience, 17, 559–568.
Pouget, A., Beck, J. M., Ma, W. J., & Latham, P. E. (2013). Probabilistic brains: knowns and unknowns. Nature neuroscience,
Prisco, L., Deimel, S. H., Yeliseyeva, H., Fiala, A., & Tavosanis, G. (2021). The anterior paired lateral neuron normalizes
odour-evoked activity in the drosophila mushroom body calyx. Elife, 10, e74172.
Roland, B., Deneux, T., Franks, K. M., Bathellier, B., & Fleischmann, A. (2017). Odor identity coding by distributed ensembles
of neurons in the mouse olfactory cortex. Elife, 6.
Rule, M. E., O ˆA¿Leary, T., & Harvey, C. D. (2019). Causes and consequences of representational drift. Current opinion in
Schoonover, C. E., Ohashi, S. N., Axel, R., & Fink, A. J. (2021). Representational drift in primary olfactory cortex. Nature,
Stettler, D. D. & Axel, R. (2009). Representations of odor in the piriform cortex. Neuron, 63, 854–64.
Stevens, C. F. (2015). What the fly’s nose tells the fly’s brain. Proceedings of the National Academy of Sciences, 112,
Turner, G. C., Bazhenov, M., & Laurent, G. (2008).
Olfactory representations by drosophila mushroom body neurons.
Woods, N. I., Stefanini, F., Apodaca-Montano, D. L., Tan, I. M., Biane, J. S., & Kheirbek, M. A. (2020). The dentate gyrus
classifies cortical representations of learned st
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 30 https://zenodo.org/api/records/8166598 | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin); print(d['metadata']['title']); print(re.sub('<[^>]+>',' ',d['metadata']['description'])[:4000]); print([(f['key'],f['size']) for f in d['files']]); print(d['metadata'].get('related_identifiers'))" & 
curl -sS -m 30 "https://zenodo.org/api/records?q=%22stochastic+coding%22+olfactory&size=10" | python3 -I -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print('Z',h['id'],h['metadata']['title'],[f['key'] for f in h.get('files',[])][:8])" &
curl -sS -m 30 "https://api.github.com/search/repositories?q=stochastic+coding+olfactory" | python3 -I -c "
import json,sys
for h in json.load(sys.stdin).get('items',[]): print('GH',h['full_name'],h['description'])" &
curl -sS -m 30 "https://gitlab.com/api/v4/projects/fleischmann-lab%2Fdatasets%2Fdaste-odor-set-2021-11/repository/tree?recursive=true&per_page=100" | cut -c1-2500 & wait
python3 -c "import fitz" ; python3 -c "import pypdf"; which mutool gs pdftoppm qpdf
```

Result: the fetched text is not kept.

**Agent**

The paper links datasets but no analysis code. I'll check the S1-S6 Data tables (part of the supplement, not in the text file), which may settle details, and the relevant response-letter passages.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s && cd $TMPDIR/s; for i in 002 003 004 005 006 008 009 010 011 012 013 014; do curl -sSL -m 50 -o s$i.xlsx "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3002206.s$i" & done; wait; ls -la; file s002.xlsx; python3 -c "import openpyxl; print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
P=paper/10.1371-journal.pbio.3002206.txt; for k in "averaged response is obtained" "Why is overlap" "why is overlap calculated" "silent cells" "cross-validated accuracy" "lower than 0.5|AUC below" "top 10%|10% of cells" "Fig 3AB|cloud" ; do echo "=== $k"; grep -nE -B8 -A14 "$k" $P | sed -n '1,400p' | awk -F'[-:]' '$1>2500' | cut -c1-260 | head -45; done
```

Result: not kept, because it reads the paper's text.

**Agent**

Write a small stdlib reader for the xlsx tables.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/scr; cat > $TMPDIR/scr/x.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as E
n='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def load(p):
    z=zipfile.ZipFile(p); ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        ss=[''.join(t.text or '' for t in s.iter(n+'t')) for s in E.fromstring(z.read('xl/sharedStrings.xml'))]
    names=[s.get('name') for s in E.fromstring(z.read('xl/workbook.xml')).iter(n+'sheet')]
    fs=sorted([f for f in z.namelist() if f.startswith('xl/worksheets/sheet')],key=lambda f:int(re.findall(r'\d+',f)[-1]))
    out={}
    for nm,f in zip(names,fs):
        rows=[]
        for r in E.fromstring(z.read(f)).iter(n+'row'):
            row=[]
            for c in r:
                v=c.find(n+'v'); t=''.join(x.text or '' for x in c.iter(n+'t')) if v is None else v.text
                if c.get('t')=='s' and v is not None: t=ss[int(t)]
                try: t='%.4g'%float(t)
                except: pass
                row.append(t)
            rows.append(row)
        out[nm]=rows
    return out
if __name__=='__main__':
    k=int(sys.argv[1])
    for p in sys.argv[2:]:
        print('#####',p.split('/')[-1])
        for nm,rows in load(p).items():
            print('==',nm,len(rows),'rows')
            for r in rows[:k]: print('  ',' | '.join(r)[:260])
E
cd $TMPDIR/s; python3 -I $TMPDIR/scr/x.py 9 s002.xlsx s003.xlsx s004.xlsx s005.xlsx s006.xlsx s010.xlsx
```

```
##### s002.xlsx
== fig1c 11 rows
   rel. | unrel.
   (R)-(-)-Carvone | 6.667 | 39.65
   Air | 3.509 | 48.42
   benzyl isothiocyanate | 5.965 | 40.35
   cinnamaldehyde | 6.667 | 40
   Dihydrojasmone | 5.614 | 57.19
   Ethyl decanoate | 3.86 | 39.65
   Ethylene brassylate | 5.263 | 38.6
   Galaxolide | 4.561 | 42.46
== fig1d 81 rows
   rel. | unrel.
   (R)-(-)-Carvone.1 | 5.263 | 9.474
   (R)-(-)-Carvone.2 | 4.912 | 5.614
   (R)-(-)-Carvone.3 | 6.316 | 13.33
   (R)-(-)-Carvone.4 | 5.614 | 8.772
   (R)-(-)-Carvone.5 | 4.561 | 9.123
   (R)-(-)-Carvone.6 | 5.263 | 7.018
   (R)-(-)-Carvone.7 | 5.263 | 5.614
[... 395 more lines not kept]
```

**Agent**

These tables settle several details (pair lists, handling of zeros, fit method). I'll compute the summaries that reveal the paper's method and check them against the printed values.

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; cat > $TMPDIR/scr/y.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from x import load
import numpy as np
from scipy.stats import gamma,pearsonr,linregress
from scipy.optimize import curve_fit,least_squares
D=sys.argv[2]+'/'
def num(rows,skip):
    out=[]
    for r in rows[skip:]:
        v=[]
        for c in r:
            try:v.append(float(c))
            except:v.append(np.nan)
        out.append(v)
    w=max(map(len,out)); return np.array([v+[np.nan]*(w-len(v)) for v in out])
s2=load(D+'s002.xlsx')
for k in ['fig1c','fig1d','fig1f','fig1g']:
    a=num(s2[k],1)[:,-2:]; print(k,len(a),a.mean(0).round(2),(a.std(0,ddof=1)/len(a)**.5).round(2))
for k,n in (('fig1e',6),('fig1h',8)):
    a=num(s2[k],1); y=a[:,1]; x=np.arange(1,n+1); l=linregress(x,np.log(y)); print(k,'r',l.rvalue,'a',np.exp(l.intercept),'b',l.slope)
s3=load(D+'s003.xlsx')
for k in s3:
    a=num(s3[k],1)[:,-2:]; x,c=a.T
    f=lambda x,s,t:gamma.cdf(x,s,scale=t)
    try:p,_=curve_fit(f,x,c,p0=(.5,.3),bounds=(1e-3,20))
    except Exception as e:p=e
    print(k,'n',len(a),'xmin/max',x.min(),x.max(),'LSQ cdf fit',np.round(p,3),'rmse',np.sqrt(np.mean((f(x,*p)-c)**2)).round(3), 'c@<.2',c[x<.2].max())
    for q in {'fig2b':[(.64,.42)],'fig2e':[(.64,.28),(.64,.17)],'fig2c':[(.77,.28)],'fig2f':[(.7,.24)],'fig2d':[(.19,.6)],'fig2g':[(.18,.35)]}[k]: print('    paper',q,'rmse',np.sqrt(np.mean((f(x,*q)-c)**2)).round(3))
s4=load(D+'s004.xlsx')
for k in ['fig4a','fig4b','fig4c']:
    a=num(s4[k],1)[:,-2:]; a=a[~np.isnan(a).any(1)]; l=linregress(*a.T); print(k,len(a),'r',round(l.rvalue,2),'slope',round(l.slope,2),'thru0',round((a[:,0]@a[:,1])/(a[:,0]@a[:,0]),2))
for k in ['fig4d','fig4e','fig4f','fig4g']:
    a=num(s4[k],2)[:,1:]; m=np.nanmean(a,0); n=(~np.isnan(a)).sum(0); X=np.arange(1,a.shape[1]+1)
    xx=np.repeat(X[None],len(a),0)[~np.isnan(a)]; yy=a[~np.isnan(a)]
    l1=linregress(X,m); l2=linregress(xx,yy)
    print(k,'n',n,'means',m.round(3),'r means',round(l1.rvalue,2),'sl',round(l1.slope,3),'r cells',round(l2.rvalue,2),'sl',round(l2.slope,3),'frac zero',np.mean(yy==0).round(2))
s5=load(D+'s005.xlsx')
for k in s5:
    if k[:5] in('fig5a','fig5c'):
        a=num(s5[k],2)[:,1:]; a=num(s5[k],2)[:,-4:]; print(k,s5[k][0],len(a),'mean',a.mean(0).round(3),[r[0] for r in s5[k][2:]])
    else:
        a=num(s5[k],2)[:,1:]
        print(k,'colsum',np.nansum(a,0),'colmean',np.nanmean(a,0).round(2))
s6=load(D+'s006.xlsx')
for k in 'abcd':
    a=num(s6['fig6'+k],1)[:,-4:]; print('fig6'+k,s6['fig6'+k][0],len(a),'means',a.mean(0).round(3),'incr frac',np.mean(a[:,1]>a[:,0]))
print(set(r[0] for r in s6['fig6d'][1:]))
print([r[0] for r in s6['fig6c'][1:]])
s1=load(D+'s010.xlsx')
for k in ['figs3e','figs3f']:
    a=num(s1[k],1)[:,-3:]; print(k,len(a),'U on all',linregress(a[:,0],a[:,1])[:3],'R on all',linregress(a[:,0],a[:,2])[:3])
for k in ['figs3d','figs3d2']:
    a=num(s1[k],1)[:,-2:]; print(k,len(a),a.mean(0),a[:,0].min(),a[:,0].max())
E
python3 -I $TMPDIR/scr/y.py $TMPDIR/scr $TMPDIR/s
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy;print(numpy.__version__,scipy.__version__)
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/scr/y.py", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; python3 -I $TMPDIR/scr/x.py 14 s008.xlsx s009.xlsx s011.xlsx s012.xlsx s013.xlsx s014.xlsx; python3 -I $TMPDIR/scr/x.py 40 s005.xlsx | sed -n '/fig5c2/,/fig5c1/p'
```

```
##### s008.xlsx
== figs1a 7 rows
   resp.trial | resp.trial.sem
   1 | 0.02898 | 0.001174
   2 | 0.07964 | 0.006119
   3 | 0.1494 | 0.007514
   4 | 0.209 | 0.01975
   5 | 0.3312 | 0.04163
   6 | 0.8297 | 0.08318
== figs1b 9 rows
   resp.trial | resp.trial.sem
   1 | 1.727 | 0.1096
   2 | 3.264 | 0.2154
   3 | 5.385 | 0.4508
   4 | 7.768 | 0.7305
   5 | 11.26 | 0.8528
   6 | 17.64 | 2.128
   7 | 28.86 | 2.747
   8 | 74.27 | 11.37
== figs1c 164 rows
[... 425 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002206.supp2.pdf",
 "pages": "14-16"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pymupdf 2>&1 | tail -3; $TMPDIR/v/bin/python -I $TMPDIR/scr/y.py $TMPDIR/scr $TMPDIR/s
```

**Agent calls Bash**

```bash
P=$TMPDIR/scr/p.py; cat > $P <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); print(len(d))
for a in sys.argv[3:]:
    p,z=a.split('@'); d[int(p)-1].get_pixmap(dpi=int(z)).save(f"{sys.argv[2]}/p{p}.png")
E
sleep 0; for i in 1 2 3 4 5 6; do [ -x $TMPDIR/v/bin/pip ] && $TMPDIR/v/bin/python -I -c "import fitz" 2>/dev/null && break; sleep 4; done; $TMPDIR/v/bin/python -I $P $PWD/paper/10.1371-journal.pbio.3002206.supp2.pdf $TMPDIR 4@110 5@110 9@110 14@130
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
/tmp/claude-1001/scr/y.py:42: RuntimeWarning: Mean of empty slice
  print(k,'colsum',np.nansum(a,0),'colmean',np.nanmean(a,0).round(2))
fig1c 10 [ 4.42 43.09] [0.67 1.82]
fig1d 80 [3.4  8.66] [0.2  0.43]
fig1f 10 [ 4.42 43.09] [0.67 1.82]
fig1g 80 [1.19 3.04] [0.07 0.15]
fig1e r 0.9862486280671391 a 0.01938404202451908 b 0.6109604592314268
fig1h r 0.9911076842369276 a 1.1031778604171223 b 0.4899721882198735
fig2b n 6 xmin/max 0.1667 1.0 LSQ cdf fit [0.645 0.423] rmse 0.02 c@<.2 0.5344
    paper (0.64, 0.42) rmse 0.021
fig2c n 630 xmin/max 0.03958 2.321 LSQ cdf fit [1.89  0.173] rmse 0.041 c@<.2 0.384
    paper (0.77, 0.28) rmse 0.224
fig2d n 18 xmin/max 0.0 1.0 LSQ cdf fit [0.21  0.679] rmse 0.07 c@<.2 0.7817
    paper (0.19, 0.6) rmse 0.076
fig2e n 8 xmin/max 0.125 1.0 LSQ cdf fit [0.643 0.283] rmse 0.007 c@<.2 0.5561
    paper (0.64, 0.28) rmse 0.007
    paper (0.64, 0.17) rmse 0.081
fig2f n 2662 xmin/max 9.294e-06 2.914 LSQ cdf fit [0.699 0.249] rmse 0.01 c@<.2 0.6993
[... 30 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; $TMPDIR/v/bin/python -I - <<'E'
import re
s=open('x.xml',encoding='utf8').read()
i=s.find('There are 3 equations')
t=s[i-900:i+9000]
print(re.sub(r'\s+',' ',re.sub(r'<(?!/?mml:m?(frac|sub|sup|munder)|graphic|inline-graphic)[^>]+>','',t))[:3800])
for m in re.finditer(r'<disp-formula id="([^"]+)">(.*?)</disp-formula>',s,re.S): print(m.group(1), 'graphic' in m.group(2), re.sub(r'\s+','',re.sub('<[^>]+>','',m.group(2)))[:200])
E
cat > scr/z.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from x import load
import numpy as np
from collections import defaultdict
D=sys.argv[2]+'/'
s=load(D+'s013.xlsx'); print(list(s))
s=load(D+'s012.xlsx')
for k in ('figs5c','figs5f'): c=np.array([float(r[-2]) for r in s[k][1:]]); print(k,len(c),c.min(),c.max(),[(t,int((c>t).sum())) for t in (.25,.35,.5)],'<.15',(c<.15).sum(),'<.18',(c<.18).sum())
s=load(D+'s011.xlsx'); 
for f in ('s014.xlsx','s013.xlsx'):
  for nm,rows in load(D+f).items():
    if nm in('figs8a','figs8b'):
        g=defaultdict(list)
        for r in rows[1:]:
            a,p=r[0].split('.',1); g[a].append((p,float(r[1]),float(r[2])))
        for a,v in g.items():
            x=np.array([[q[1],q[2]] for q in v]); print(nm,a,len(v),'>.5',(x[:,0]>.5).sum()/2,'>.35',(x[:,0]>.35).sum()/2,'<.15',(x[:,0]<.15).sum()/2,'slope cos on corr',np.polyfit(x[:,0],x[:,1],1).round(2), 'r',np.corrcoef(x.T)[0,1].round(2),'mean',x[:,1].mean().round(2))
        print('  pairs>.5',sorted({tuple(sorted(q[0].split(','))) for q in g['100'] if q[1]>.5})); print('  pairs<.15',sorted({tuple(sorted(q[0].split(','))) for q in g['100'] if q[1]<.15}))
E
v/bin/python -I scr/z.py scr s; python3 -I scr/x.py 8 s/s014.xlsx s/s013.xlsx | grep -A9 "== figs[78]" | head -90
```

```
D?>D(A,B)=<mml:munder>∑x</mml:munder><mml:msub>Dx</mml:msub>(A,B) (2) There are 3 equations that effectively describe the contribution of KCs towards discrimination, when A is presented in a test trial. Intuitively, the contribution of x depends on how its response differs between both odors. Eq 1 describes the contributions (Dx) of x towards approach. Eq 2 describes the total discriminability of odor A from odor B, summed over all KCs x. The first factor (1/3) in Eq 1 represents the probability of activating cell x when A is presented. The second factor represents the difference in the synaptic weights (wx’s) of the connections from x to approach and avoid MBONs.The wx’s are determined by: <graphic xmlns:xlink="http://www.w3.org/1999/xlink" id="pbio.3002206.e005g" position="anchor" orientation="portrait" xlink:href="pbio.3002206.e005.jpg"><mml:msub>wx→approach</mml:msub>(t)=max(<mml:msub>wx→approach</mml:msub>(t−1)−δ×<mml:msub>rx</mml:msub>,0) (3) Eq 3 outlines how the weights wx→approach and wx→avoid (initially high and equal) change with each training trial. Consider exposure to A and reward: wx→avoid decreases in proportion to the size of x’s response (rx) and the learning rate δ. The same rules apply to exposure to B and punishment and wx→approach. The t variable represents trial number or time, and shows that wx will be updated differently depending on whether it is a reliable or unreliable KC synapse. The depression in synaptic weights is faster for reliable cells as they are active more often (83% of the time, Fig 1) with larger responses. Moreover, as synapses cannot decrease beyond 0 (0 term in Eq 3, saturation of synapses), reliable KC synapses will approach 0 quickly, i.e., after very few trials. By contrast, unreliable cell synapses will require many trials to reach 0 weight as they are active less often (25% of the time, Fig 1) with smaller responses.The wx’s (of reliable and unreliable cells) also depend on the amount of training they undergo. As per 
[... 51 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p14.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
p=s['properties']['claims']['items']['properties']
for k,v in p.items(): print(k,json.dumps(v)[:900])
print(json.dumps(s.get('$defs',{}))[:500])
E
grep -n -A6 "data: elsewhere" claims/*.yaml | grep -iE -A3 -B3 "where|zenodo" | head -40; head -40 claims/arbabi-2023.yaml
```

```
id {"description": "Stable within the file, e.g. fig2b.", "type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}
statement {"description": "The finding in one or two sentences, in words. Not a copy of the figure.", "type": "string", "minLength": 1}
source {"description": "Where the paper shows it, precise enough to find without searching: a figure panel, e.g. 'Figure 2B', or a section and paragraph, e.g. 'Results, Place fields, paragraph 3'.", "type": "string"}
kind {"description": "A finding the paper reports (`finding`, the default), or a check the registry adds that the dataset is the data the paper's outside material describes (`link`: the paper's tables, source data, code or deposits). Links are not findings of the paper and are counted apart from them.", "enum": ["finding", "link"]}
quote {"description": "The sentence of the paper that states the finding, word for word, from the place `source` names, so a reader can check the statement against the paper. Cut with '...' where it runs long. From the full text.", "type": "string", "minLength": 1}
inferred {"description": "For a finding with no quote: why the statement is the author's reading and not a sentence of the paper, e.g. 'Numbers from Supplementary Table 1; no sentence states them.'", "type": "string", "minLength": 1}
expected {"description": "The reported numbers the claim rests on, each with a tolerance: one, or a list.", "oneOf": [{"$ref": "#/$defs/expected"}, {"type": "array", "minItems": 1, "items": {"$ref": "#/$defs/expected"}}]}
statistics {"description": "The statistical support the paper reports for the finding: one entry per test or interval, as the paper gives it. A record of the paper, not a target with a tolerance (that is `expected`).", "type": "array", "minItems": 1, "items": {"$ref": "#/$defs/statistic"}}
criterion {"description": "For a claim without a number, how it will be judged. Written before the analysis is run.", "type": "string"}
depends_on {"description": "Ids of claims in this
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
P=$PWD/paper/10.1371-journal.pbio.3002206.txt; cd $TMPDIR/s; for i in 007 015; do curl -sSL -m 50 -o s$i.xlsx "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.3002206.s$i" & done; wait; python3 -I $TMPDIR/scr/x.py 8 s007.xlsx s015.xlsx; sed -n 2777,2812p $P; cat > $TMPDIR/scr/w.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from x import load
import numpy as np
D=sys.argv[2]+'/'
for k,q in (('c',64),('d',64)):
    rows=load(D+'s006.xlsx')['fig6'+k][1:]
    a=np.array([[float(c) for c in r[-4:]] for r in rows])
    print(k,'mult of 1/64 frac',[np.mean(np.abs(a[:,j]*q-np.round(a[:,j]*q))<.06*np.maximum(1,np.abs(a[:,j]))).round(2) for j in range(4)],'neg frac',(a<0).mean(0).round(2),'R E<=N',(a[:,3]<=a[:,2]+1e-9).mean().round(2),'med',np.median(a,0).round(2))
s=load(D+'s012.xlsx')
s=load(D+'s014.xlsx'); s=load(D+'s013.xlsx')
for r in s['figs6e'][-3:]+s['figs6d'][-3:]+s['figs6f'][-3:]: print(r)
s=load(D+'s009.xlsx')
for k in('figs2c','figs2d'):
    a=np.array([[float(c) for c in r[-2:]] for r in s[k][1:]]); print(k,len(a),'thru0',(a[:,0]@a[:,1])/(a[:,0]@a[:,0]),'ols',np.polyfit(*a.T,1),'r',np.corrcoef(a.T)[0,1])
for k in('figs2b1','figs2b2','figs2a1'):
    rows=s[k][1:]; w=max(map(len,rows)); m=[]
    for j in range(1,w): 
        v=[float(r[j]) for r in rows if j<len(r) and r[j] not in('na','NA','')]; m.append((len(v),round(np.mean(v),3)))
    print(k,m)
s=load(D+'s004.xlsx')
from scipy.stats import linregress
for k in ('fig4d','fig4e','fig4f','fig4g'):
    X=[];Y=[]
    for r in s[k][2:]:
        for j,c in enumerate(r[1:],1):
            if c.lower() not in('na',''): X.append(j);Y.append(float(c))
    X,Y=np.array(X),np.array(Y); print(k,len(X),'all',linregress(X,Y)[:3:2],linregress(X[Y>0],Y[Y>0])[:3:2],'slope thru0',(X@Y)/(X@X))
E
$TMPDIR/v/bin/python -I $TMPDIR/scr/w.py $TMPDIR/scr $TMPDIR/s
```

Result: the fetched text is not kept.

**Agent**

Least-squares fits of the CDF reproduce the printed Gamma parameters. I'll confirm that on the similar and dissimilar curves, along with the size scaling.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/q.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from x import load
import numpy as np
from scipy.stats import gamma,linregress
from scipy.optimize import curve_fit
D=sys.argv[2]+'/'
f=lambda x,s,t:gamma.cdf(x,s,scale=t)
def fl(c):
    try:return float(c)
    except:return None
s=load(D+'s012.xlsx')
for k in('figs5a1','figs5a2','figs5d1','figs5d2'):
    a=np.array([[float(c) for c in r[-2:]] for r in s[k][1:]]); print(k,np.round(curve_fit(f,*a.T,p0=(.5,.3),bounds=(1e-3,20))[0],3))
s1=load(D+'s008.xlsx'); v=[]
for r in s1['figs1d'][1:]: v+= [fl(c) for c in r[1:]]
v=np.sort([x for x in v if x is not None])
w=np.sort([float(r[-1-1]) for r in load(D+'s003.xlsx')['fig2f'][1:]])
print(len(v),len(w),v[:4],v[-4:],w[:4],w[-4:],'ratio',np.round(v[-4:]/w[-4:],2))
u=[]
for r in s1['figs1c'][1:]: u+=[fl(c) for c in r[1:]]
u=np.sort([x for x in u if x is not None]); t=np.sort([float(r[-2]) for r in load(D+'s003.xlsx')['fig2c'][1:]]); print(len(u),len(t),u[-3:],t[-3:],t[:3],u[:3])
c=np.sort([ x for x in w]); y=np.arange(1,len(c)+1)/len(c)
print('MLE',gamma.fit(c,floc=0),'moments',c.mean()**2/c.var(),c.var()/c.mean())
g=load(D+'s010.xlsx')['figs3f'][1:]; a=[[fl(c) for c in r[-3:]] for r in g]; a=np.array([r for r in a if None not in r]); print(len(a),'U',linregress(a[:,0],a[:,1])[:3:2],'R',linregress(a[:,0],a[:,2])[:3:2],'max',a[:,0].max())
for k in('figs3d','figs3d2'):print(k,load(D+'s010.xlsx')[k])
E
$TMPDIR/v/bin/python -I $TMPDIR/scr/q.py $TMPDIR/scr $TMPDIR/s; grep -liE "simulat" claims/*.yaml | head -30 | xargs grep -hE -A1 "^  where:.*([Ss]imul|model)" | head -12; sed -n '/"statistic"/,$p' schemas/claims.schema.json | head -80
```

```
figs5a1 [0.21  0.679]
figs5a2 [0.152 0.448]
figs5d1 [0.222 0.454]
figs5d2 [0.248 0.097]
1354 2662 [0.001798 0.002173 0.004014 0.005042] [115.  118.7 145.8 156.2] [9.294e-06 1.439e-04 1.613e-04 1.739e-04] [1.918 2.051 2.611 2.914] ratio [59.96 57.87 55.84 53.6 ]
305 630 [1.366 1.607 1.932] [2.143 2.154 2.321] [0.03958 0.0437  0.04706] [0.006596 0.007283 0.01005 ]
MLE (0.6890419539199204, 0, np.float64(0.28597046931018943)) moments 0.5012893348278559 0.39307768437673934
81 U (np.float64(0.09398153401005858), np.float64(0.34934211311744384)) R (np.float64(1.6161501192865775), np.float64(0.8999057970056399)) max 0.8034
figs3d [['tst1[tst3]', 'tst2[tst3]'], ['1', '0.8034', '0'], ['2', '0.6684', '0.125'], ['3', '0.2548', '0'], ['4', '-5.384e-05', '0.125'], ['5', '0.6289', '0'], ['6', '0.4577', '0.125'], ['7', '0.6565', '0'], ['8', '0.6309', '0'], ['9', '0.675', '0'], ['10', '0.5057', '0'], ['11', '0.4985', '0'], ['12', '0.6141', '0'], ['13', '0.3404', '0'], ['14', '0.1493', '0']]
figs3d2 [['tst1[tst3]', 'tst2[tst3]'], ['1', '0.5335', '0.875'], ['2', '0.4176', '1'], ['3', '-0.01846', '1'], ['4', '-0.01305', '1'], ['5', '0.544', '1'], ['6', '0.4138', '0.875'], ['7', '-0.003007', '1'], ['8', '0.449', '0.875'], ['9', '-0.005189', '0.875'], ['10', '0.3513', '1'], ['11', '-0.01404', '1']]
  where: A simulation; the reduced model is not in ModelDB 266900 (version 18), the paper's only
    model deposit, and its conductances are not given.
--
  where: A simulation; the conventional and shifted models of Figure 4A are not in ModelDB 266900
    (version 18). The experimental 0.3 nA trace of cell 203030003_R is there.
--
  where: A simulation; the Nap model is described in Document S1, section 2 (which says "used
    for Fig.5", while the main text places the Nap simulation in Fig. 4 B), and is not in
--
  where: ModelDB 266900, version 18 (2022-01-18), which holds the model and the experimental
[... 81 more lines not kept]
```

**Agent**

The S1-S14 tables settle most of the open choices (Gamma fit method, pair lists, decoder test-set size). Writing the claims file.

**Agent calls Bash**

```bash
cat > claims/srinivasan-2023.yaml <<'E'
# Claims for Srinivasan, Daste, Modi, Turner, Fleischmann & Navlakha (2023), "Effects of stochastic
# coding on olfactory discrimination in flies and mice", PLoS Biology, doi:10.1371/journal.pbio.3002206,
# tested on DANDI:000167.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The version of record (JATS from PubMed Central, PMC10618007), with S1 Text (Figures A to
# K, Tables A to E, supplementary methods) and the two published response letters, all in
# paper/10.1371-journal.pbio.3002206.txt. The text file lacks the Data Availability statement and the
# learning equations; both were read in the JATS XML at Europe PMC (PMC10618007). The numbers behind the
# figures (S1 to S14 Data, .xlsx, supplementary files s002 to s015 of the article at PLOS) are not under
# paper/; they were fetched from the journal and read as part of the supplement. They hold plotted
# summary values, not recordings. The NWB files were not opened.
#
# Code. The paper links none. It says only that the analyses used R. The dandiset's description links a
# showcase notebook (gitlab.com/fleischmann-lab/datasets/daste-odor-set-2021-11); the paper does not cite
# it and it was not read.
#
# Data the paper used.
# - Mouse, new recordings, DANDI:000167. The paper cites version 0.220928.1306
#   (doi:10.48324/dandi.000167/0.220928.1306). Two-photon GCaMP7f imaging of piriform cortex (PCx)
#   through a GRIN lens in head-fixed mice, three planes, 4.53 frames per second per plane, Suite2p
#   ROIs, neuropil subtracted with coefficient 0.7. Main dataset 164 (285 cells; every main figure).
#   Supplementary datasets 163 (318 cells), 7 (147), 8 (121) and 9 (209), used for Table E only. Each has
#   10 odors, 8 trials per odor, 80 interleaved trials of 30 s (10 s baseline, 1 s odor, 19 s after).
#   The odors of dataset 164, from S1 Data, are (R)-(-)-carvone, benzyl isothiocyanate, cinnamaldehyde,
#   dihydrojasmone, ethyl decanoate, ethylene brassylate, galaxolide, isoamyl phenylacetate and two
#   controls, air and mineral oil. The controls are counted among the 10 odors.
# - Fly, recordings of Campbell et al. 2013 (reference 9), Zenodo doi:10.5281/zenodo.8166598. GCaMP3
#   imaging of mushroom body Kenyon cells (KCs). Main dataset, 124 KCs, 7 odors, 6 trials. Supplementary
#   datasets 110107_1, 110108, 110109_1, 110109_2, 09042009, 110106_4 and 10062010. These claims are
#   data: elsewhere.
# - Odor responses of 24 fly olfactory receptor neuron types, Hallem & Carlson 2006 (reference 68), for
#   Figure 4A to 4C.
# - The circuit model of Figure 3 is a simulation. Its code is not deposited.
#
# Method shared by the claims, fixed once in the criterion of mouse-fig1f-per-trial and referred to as
# "responses as in mouse-fig1f-per-trial". A cell's reliability for an odor is its number of trials with a
# significant response. Reliable is more than half of the trials (5 to 8 of 8 in mice, 4 to 6 of 6 in
# flies), unreliable is 1 trial up to half, silent is none (Results, Fly, paragraph 1).
#
# Details the paper leaves open, with the readings used below.
# - Response window in mice. Methods give both 2.5 s from odor onset and 10 frames from odor onset, and
#   state a frame as 0.453 s although the rate is 4.53 frames per second (0.221 s).
# - Response size. Whether the window mean is taken as it is, minus the background mean, or as dF/F, and
#   whether trials without a significant response count as zero.
# - Similar and dissimilar odor pairs. Results give correlations above 0.5 and below 0.15 (3 similar and 7
#   dissimilar pairs in mice). Methods for Figure 4 give 0.35 and 0.18. S5 Data shows that Figure 6C and
#   6D used every pair of the 8 odorants as similar (28 pairs, both orders) and every pair with air or
#   mineral oil as dissimilar (17 pairs, both orders).
# - The learning model's initial weight, learning rate and response scale (Figure 6).
# - The decoders' settings and how the folds were formed (Figure 5E and 5F).
#
# Inconsistencies in the paper that bear on the claims. The scale of the mouse reliability Gamma is 0.28
# in the Results and 0.17 in the Figure 2 legend; the points in S2 Data give 0.28. Table C's kNN accuracies
# for unreliable and all cells are exchanged with respect to S9 Data. Figure F's legend says 544 mouse
# cells, but its predictions and the data row in S12 Data sum to 566. The Figure 5D legend says top and
# bottom 25%, the Methods say 10% for mice, and the counts in S4 Data fit 10%. In S3 Data the sheet fig4f
# has 8 reliability columns, so it holds mouse values, and fig4e has 6, so it holds fly values.
# The paper reports no p-values for its findings, so no claim has a statistics field.
schema_version: 2
paper: doi:10.1371/journal.pbio.3002206
claims:
- id: mouse-fig1f-per-trial
  statement: In an average odor trial, 3.3% of the 285 PCx cells of mouse 164 respond and are reliable
    for that odor, and a larger 8.7% respond and are unreliable.
  source: Results, Mouse, paragraph 2; Figure 1F; Table E in S1 Text, row 164
  quote: The percentage of responsive PCx cells that are reliable (3.3 ± 0.2%) and unreliable (8.7 ±
    0.4%) per trial.
  expected:
  - quantity: reliable cells responding per trial, mean over 80 odor trials
    value: 3.3
    tolerance: 0.33
    unit: percent of cells
  - quantity: unreliable cells responding per trial, mean over 80 odor trials
    value: 8.7
    tolerance: 0.87
    unit: percent of cells
  criterion: Mouse 164, all 10 odors including the two controls (Methods, Fig 1; S1 Data). For each cell
    and trial, the mean and SD of the background are taken over the approximately 10 s before odor onset
    of that trial, and the response is significant when the mean in the response window exceeds the
    background mean by more than 2.33 SDs (Methods, Fig 1 and Fig A in S1 Text). A cell is reliable for an
    odor when it responds in more than half of the 8 trials, unreliable when it responds in 1 to 4. Per
    odor trial, the cells that respond in that trial and are reliable, or unreliable, for the odor are
    counted and divided by the number of cells; the mean is over the 80 odor trials. The window is open;
    the readings are (a) the 10 frames from odor onset, as the mouse Methods say, (b) 2.5 s from odor
    onset, as the general Methods say, (c) 4.53 s, which is 10 frames at the 0.453 s the Methods state per
    frame. The trace is the neuropil-corrected fluorescence, F minus 0.7 times neuropil (Methods, Imaging
    data processing); dF/F with the trial's own background as baseline gives the same calls. If the
    dataset holds other traces only, that is a deviation. The tolerance is 10%, as the printed SEM is
    the spread over trials and Table E prints 3.40 and 8.66 for the same quantities. Reproduced when
    under one reading both values are within tolerance; partially reproduced when only the order
    (unreliable above reliable) holds. The reading that matches best here is the main one for every claim
    that uses these responses, and the others are shown.
- id: mouse-fig1g-across-trials
  statement: Across all 8 trials of an odor, 4.4% of the PCx cells of mouse 164 are reliable and 43.1% are
    unreliable, so unreliable cells are far more numerous.
  source: Results, Mouse, paragraph 2; Figure 1G; Table E in S1 Text, row 164
  quote: The percentage of PCx cells that are reliable (4.4 ± 0.7%) and unreliable (43.1 ± 1.8%) across
    all trials.
  expected:
  - quantity: reliable cells per odor, mean over 10 odors
    value: 4.4
    tolerance: 0.7
    unit: percent of cells
  - quantity: unreliable cells per odor, mean over 10 odors
    value: 43.1
    tolerance: 4.3
    unit: percent of cells
  criterion: Responses as in mouse-fig1f-per-trial. Per odor, the percentage of the 285 cells that are
    reliable and that are unreliable; the mean over the 10 odors (Figure 1G; S1 Data, one row per odor).
    The first tolerance is the printed SEM, the second is 10%. Reproduced when both are within
    tolerance under one reading of the window; partially reproduced when only unreliable cells are several
    times more numerous than reliable ones.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig1h-size-reliability
  statement: The mean response size of a PCx cell increases with its reliability, and the increase is well
    fit by an exponential (r = 0.98).
  source: Figure 1H; panel B in Fig A in S1 Text; Table E in S1 Text, row 164
  quote: The mean response of a PCx cell (y-axis) increases with the cell’s reliability (x-axis). The
    measure of the fit is shown in panel B in Fig A in S1 Text ( r = 0.98).
  expected:
  - quantity: r of the linear fit of log mean response on reliability
    value: 0.98
    tolerance: 0.098
  - quantity: exponent b of y = a exp(b x)
    value: 0.49
    tolerance: 0.049
    unit: per trial of reliability
  criterion: Responses as in mouse-fig1f-per-trial. Response sizes of all cell and odor pairs are averaged
    within each reliability from 1 to 8, and log(mean) is regressed on reliability by least squares (Fig A
    legend; Methods, Fig 1). An unweighted fit to the eight means in S1 Data gives Table E's a = 1.10 and
    b = 0.49, so that is the main fit; a fit weighted by the propagated log errors is shown. The size of a
    pair's response is, by the Methods, the expected value, the sum over trials of the probability of
    response times the response size. The readings are (a) the mean over the 8 trials with trials without a
    significant response counted as zero, and (b) the mean over significant trials only, as the response
    letter says. In each, the size in a trial is (i) the window mean, (ii) the window mean minus the
    background mean, (iii) dF/F. The constant a depends on the unit and is reported only. Reproduced
    when both expected values are met under one reading; partially reproduced when the mean size rises
    with reliability and r is met but b is not.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-table-e-fractions
  statement: The four other mice repeat the result. In each, few cells are reliable and many are unreliable,
    with the percentages of Table E.
  source: Results, Mouse, paragraph 2; Table E in S1 Text, rows 163, 7, 8 and 9
  quote: These results were repeatable for 4 other mice (Methods, Table E in S1 Text ).
  expected:
  - {quantity: mouse 163 reliable per trial, value: 1.30, tolerance: 0.13, unit: percent of cells}
  - {quantity: mouse 163 unreliable per trial, value: 7.04, tolerance: 0.70, unit: percent of cells}
  - {quantity: mouse 163 reliable per odor, value: 1.67, tolerance: 0.17, unit: percent of cells}
  - {quantity: mouse 163 unreliable per odor, value: 38.65, tolerance: 3.87, unit: percent of cells}
  - {quantity: mouse 7 reliable per trial, value: 1.62, tolerance: 0.16, unit: percent of cells}
  - {quantity: mouse 7 unreliable per trial, value: 9.66, tolerance: 0.97, unit: percent of cells}
  - {quantity: mouse 7 reliable per odor, value: 2.31, tolerance: 0.23, unit: percent of cells}
  - {quantity: mouse 7 unreliable per odor, value: 49.12, tolerance: 4.91, unit: percent of cells}
  - {quantity: mouse 8 reliable per trial, value: 2.44, tolerance: 0.24, unit: percent of cells}
  - {quantity: mouse 8 unreliable per trial, value: 6.60, tolerance: 0.66, unit: percent of cells}
  - {quantity: mouse 8 reliable per odor, value: 3.14, tolerance: 0.31, unit: percent of cells}
  - {quantity: mouse 8 unreliable per odor, value: 35.54, tolerance: 3.55, unit: percent of cells}
  - {quantity: mouse 9 reliable per trial, value: 2.39, tolerance: 0.24, unit: percent of cells}
  - {quantity: mouse 9 unreliable per trial, value: 10.30, tolerance: 1.03, unit: percent of cells}
  - {quantity: mouse 9 reliable per odor, value: 3.16, tolerance: 0.32, unit: percent of cells}
  - {quantity: mouse 9 unreliable per odor, value: 51.10, tolerance: 5.11, unit: percent of cells}
  criterion: The method of mouse-fig1f-per-trial and mouse-fig1g-across-trials, applied to each mouse with
    the same window reading. Table E gives 10 odors and 8 trials for each, and 318, 147, 121 and 209
    cells for mice 163, 7, 8 and 9. Reproduced when all 16 values are within 10%; partially reproduced
    when in every mouse unreliable cells outnumber reliable ones per trial and per odor but some values are
    outside.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-table-e-exponents
  statement: In the four other mice too, mean response size grows exponentially with reliability, with the fits
    and exponents of Table E.
  source: Table E in S1 Text, columns exp. fit, a and b, rows 163, 7, 8 and 9
  inferred: Numbers from Table E; the text says only that the results were repeatable in 4 other mice.
  expected:
  - {quantity: mouse 163 fit r, value: 0.98, tolerance: 0.098}
  - {quantity: mouse 163 exponent b, value: 0.42, tolerance: 0.042}
  - {quantity: mouse 7 fit r, value: 0.98, tolerance: 0.098}
  - {quantity: mouse 7 exponent b, value: 0.36, tolerance: 0.036}
  - {quantity: mouse 8 fit r, value: 0.96, tolerance: 0.096}
  - {quantity: mouse 8 exponent b, value: 0.42, tolerance: 0.042}
  - {quantity: mouse 9 fit r, value: 0.98, tolerance: 0.098}
  - {quantity: mouse 9 exponent b, value: 0.40, tolerance: 0.040}
  criterion: The fit of mouse-fig1h-size-reliability in each mouse, under the readings named there. The
    column "exp. fit" is read as r, since the row for mouse 164 is reproduced as r from S1 Data. A
    reliability level without cells is left out of the fit. Reproduced when all values are met under one
    reading; partially reproduced when every fit rises with r within tolerance but an exponent is outside.
  depends_on:
  - mouse-fig1h-size-reliability
- id: mouse-fig2e-reliability-gamma
  statement: The distribution of reliabilities of PCx cells is well fit by a Gamma distribution with shape
    0.64 and scale 0.28; most responsive cells have low reliability and the distribution is graded.
  source: Results, Cell reliability, response size, and odor specificity levels lie on a continuum,
    paragraph 2; Figure 2E
  quote: "The parameters of the 2 Gamma distributions were almost identical; fly: shape = 0.64, scale =
    0.42; mice: shape = 0.64, scale = 0.28."
  expected:
  - quantity: Gamma shape
    value: 0.64
    tolerance: 0.064
  - quantity: Gamma scale (reliability as a fraction of trials)
    value: 0.28
    tolerance: 0.028
  criterion: Responses as in mouse-fig1f-per-trial. All cell and odor pairs with at least one response,
    silent pairs left out, reliability divided by 8, and the cumulative frequency at each of the 8 values
    (Methods, Fig 2). The paper does not name the fitting method. Least squares of the Gamma cumulative
    distribution on the plotted points gives the printed parameters from S2 Data (0.643 and 0.283), so it is
    the main reading; maximum likelihood is shown as a variant. The Figure 2 legend prints a scale of 0.17,
    which S2 Data does not support. Reproduced when both values are within tolerance.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig2f-size-gamma
  statement: The distribution of response sizes of PCx cells is well fit by a Gamma distribution with shape
    0.70 (scale 0.24 in the paper's unit).
  source: Results, Cell reliability, response size, and odor specificity levels lie on a continuum,
    paragraph 3; Figure 2F
  quote: "Again, the fitted Gamma distributions were similar; fly: shape = 0.77, scale = 0.28; mouse:
    shape = 0.70, scale = 0.24."
  expected:
  - quantity: Gamma shape
    value: 0.70
    tolerance: 0.07
  criterion: Responses as in mouse-fig1f-per-trial. The sizes of all significant single-trial responses,
    over cells, odors and trials (S1 Text, Fig G in modeling supporting the main results, says Figure 2
    shows the sizes of all odor and cell pairs from every trial; S2 Data has about 2,750 points, the number
    of significant cell trials), their cumulative frequency, and a Gamma fit by least squares on
    the cumulative curve as in mouse-fig2e-reliability-gamma, with maximum likelihood as a variant. The
    size in a trial is read as in mouse-fig1h-size-reliability, (i) to (iii). The scale depends on a
    normalisation the paper does not give (sizes reach 2.9 in S2 Data and exceed 100 in S7 Data), so it is
    reported and not judged. Reproduced when the shape is within tolerance under one reading; partially
    reproduced when the largest distance between the fitted and the observed cumulative curve is below 0.1
    but the shape is outside.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig2g-overlap-gamma
  statement: The overlap of PCx cells between odor pairs, the product of a cell's response probabilities to the two
    odors, follows a Gamma distribution with shape 0.18 and scale 0.35.
  source: Results, Cell reliability, response size, and odor specificity levels lie on a continuum,
    paragraph 4; Figure 2G
  quote: "the distribution of overlap values of KCs and PCx cells to pairs of odors also followed a Gamma
    distribution in both flies ( Fig 2D ) and mice ( Fig 2G ), with similar parameters: fly: shape = 0.19,
    scale = 0.6; mouse: shape = 0.18, scale = 0.35"
  expected:
  - quantity: Gamma shape
    value: 0.18
    tolerance: 0.018
  - quantity: Gamma scale
    value: 0.35
    tolerance: 0.035
  criterion: Responses as in mouse-fig1f-per-trial. For each pair of odors A and B and each responsive cell,
    overlap is p(A) times p(B), with p the number of significant trials over 8. The cumulative
    frequency at each distinct value is fit with a Gamma by least squares, as in
    mouse-fig2e-reliability-gamma. Zeros are included, as S2 Data has a point at zero. Open are the pairs
    and the cells. Pairs are (a) all 45 pairs, as the Results say, (b) the similar pairs, as the points S2
    Data gives for Figure 2G are identical to those S11 Data gives for similar pairs in Fig E. Cells are (i)
    those that respond to the first odor of an ordered pair, as the Methods for Fig 4 assign reliability, (ii)
    those that respond to either odor. Reproduced when both values are within tolerance under one
    reading; partially reproduced when the fitted curve stays within 0.1 of the observed one but a
    parameter is outside.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig2g-overlap-low
  statement: Most cells have little overlap between odors; 80% of cells have an overlap below 0.2 and 40% are at the
    lowest overlap value.
  source: Results, Cell reliability, response size, and odor specificity levels lie on a continuum,
    paragraph 4; Figure 2D and 2G
  quote: The distribution implies that 80% of cells have overlap < 0.2 and 40% of cells are grouped at the
    lowest overlap value.
  expected:
  - quantity: cells with overlap below 0.2
    value: 80
    tolerance: 8
    unit: percent
  - quantity: cells at the lowest overlap value
    value: 40
    tolerance: 4
    unit: percent
  criterion: The mouse overlap values of mouse-fig2g-overlap-gamma, under the readings of pairs and cells
    named there. The sentence covers both species; only the mouse is judged here. "The lowest value" can
    be zero or the lowest value above zero, cumulatively. Reproduced when both percentages are met under
    one reading; partially reproduced when only the first is.
  depends_on:
  - mouse-fig2g-overlap-gamma
- id: mouse-fige-overlap-similar-vs-dissimilar
  statement: In mice, high overlap is much more probable for similar than for dissimilar odor pairs, while low
    overlap is about as probable for both; the Gamma fits have shape and scale 0.24 and 0.09 for dissimilar and
    0.22 and 0.45 for similar odors.
  source: Fig E in S1 Text, panels D and E, legend
  quote: The Gamma distribution for mouse is defined by shape and scale factors of 0.24 and 0.09 for dissimilar
    and 0.22 and 0.45 for similar odors.
  expected:
  - {quantity: dissimilar shape, value: 0.24, tolerance: 0.024}
  - {quantity: dissimilar scale, value: 0.09, tolerance: 0.009}
  - {quantity: similar shape, value: 0.22, tolerance: 0.022}
  - {quantity: similar scale, value: 0.45, tolerance: 0.045}
  criterion: Overlap and least-squares Gamma fit as in mouse-fig2g-overlap-gamma (the same fit to S11 Data
    returns these four values within 0.01). The legend defines similar pairs as correlation above 0.5 and
    dissimilar as below 0.15. Correlation is Pearson's, between the two odors' response vectors averaged
    over trials (Methods, Fig 4, paragraph 2). The readings of the pair sets are (a) those cut-offs, (b)
    above 0.35 and below 0.18, from the Methods, (c) the 28 pairs of the 8 odorants against the 17 pairs with
    air or mineral oil, as in S5 Data. The average is over all trials, with non-significant trials (i)
    kept at their measured value or (ii) set to zero. Reproduced when the four values are met under one
    reading; partially reproduced when the share of cells with overlap above 0.2 is higher for similar pairs
    but a parameter is outside.
  depends_on:
  - mouse-fig2g-overlap-gamma
- id: mouse-fige-similarity-uniform
  statement: The similarity of odor pairs is evenly spread in the mouse dataset, close to a uniform distribution on
    the interval from -0.01 to 0.52, so odor selection is unlikely to drive the overlap results.
  source: Fig E in S1 Text, panel F, legend; Results, Cell reliability, response size, and odor specificity
    levels lie on a continuum, paragraph 4
  quote: The plot shows the cumulative probability distribution is a good fit for a uniform distribution on the
    interval (-0.01,0.52).
  expected:
  - quantity: number of pairs with correlation above 0.5
    value: 3
    tolerance: 0.3
  criterion: Pearson correlations of the trial-averaged response vectors for the 45 pairs of the 10 odors
    (Methods, Fig 4, paragraph 2; S11 Data has 45 values from -0.07 to 0.54, 3 of them above 0.5), under the
    two readings of the average in mouse-fige-overlap-similar-vs-dissimilar. The paper names no test of fit;
    the largest distance between the empirical cumulative distribution and the uniform on (-0.01, 0.52) is
    judged against the 5% critical value of the one-sample Kolmogorov-Smirnov test, a standard choice.
    Reproduced when the distance is below it and 3 pairs exceed 0.5, the count the Results give for
    similar pairs; partially reproduced when only the distance is.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-figf-mixed-reliability
  statement: PCx cells that respond in only one of the first 3 trials respond in later trials over a range of
    frequencies, unlike a population with a fixed response probability of 1/3, so unreliable cells are a mix of
    cells with different reliabilities and can respond again.
  source: Fig F in S1 Text, panels B and E; Results, Cell reliability, response size, and odor specificity
    levels lie on a continuum, paragraph 6
  quote: We then calculated their response frequency in the remaining trials (trials 4–6 for flies and trials
    4–8 for mice) and found that responses did not match the predicted frequency of 1/3
  expected:
  - quantity: cell and odor pairs with exactly one response in trials 1 to 3
    value: 544
    tolerance: 54
  criterion: Responses as in mouse-fig1f-per-trial. All cell and odor pairs with one significant response in
    the odor's first 3 trials, over the 10 odors, and their number of responses in trials 4 to 8. The
    prediction is binomial with size 5 and probability 1/3 (S1 Text, Analysis of full range of cell
    reliabilities), computed exactly; the paper sampled it. The paper compares by eye. Reproduced when the count is within
    tolerance (S12 Data sums to 566, inside it), more pairs than predicted have no later response, more than
    predicted have 4 or 5, and pairs occur at every count from 0 to 5. The data row of S12 Data (314, 142, 66, 24, 13
    and 7 pairs) is given for comparison. Partially reproduced when the shape holds but the count is outside.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-figb-variability
  statement: In mice, the coefficient of variation (CV) and the Fano factor (FF) of responses are lower in the most reliable
    cells than in less reliable cells.
  source: Methods, Fig B in S1 Text, paragraph 2; Fig B in S1 Text, panel B
  quote: In mice, however, cells with the highest reliability, had a lower level of CV and FF indicating that they
    might carry more robust information than other cells.
  criterion: Responses as in mouse-fig1f-per-trial. For each cell and odor pair with reliability 2 to 8
    (the plots leave out reliability 1), CV is the SD over the mean and FF the variance over the mean of its
    response sizes across trials (Methods). The trials are (a) the significant ones, as the response letter says
    for mean sizes and as leaving out reliability 1 implies, or (b) all 8. Sizes are read as in
    mouse-fig1h-size-reliability. FF depends on the unit, so its level is not judged. The paper names no test for
    mice. Reproduced when, under a reading, mean CV and mean FF are both lowest at reliability 8 and their rank
    correlation with reliability over the 7 levels is negative; partially reproduced when that holds for one
    of them. S8 Data gives mean CVs falling from 0.79 to 0.41, for comparison.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-figb-sd-signal
  statement: In mice, the SD of a cell's response across trials increases with its size, with a slope of 0.5.
  source: Fig B in S1 Text, panel D
  quote: In both, flies, and mice, SD increases with increase in signal, and are fit for lines with slopes of
    0.52 and 0.5.
  expected:
  - quantity: slope of SD on mean response
    value: 0.5
    tolerance: 0.05
  criterion: Mean and SD per cell and odor pair as in mouse-figb-variability, reliability 2 to 8, and an ordinary
    least-squares line with intercept (this gives 0.52 on the mouse points of S8 Data; a line through the
    origin gives 0.60 and is shown as a variant). The slope is free of the unit. Reproduced when it is within
    tolerance under one reading; partially reproduced when it is positive.
  depends_on:
  - mouse-figb-variability
- id: figb-mouse-more-variable-than-fly
  statement: Responses of mouse PCx cells are more variable across trials than those of fly KCs, with a higher CV and FF.
  source: Fig B in S1 Text, legend title and panel B
  quote: CV is greater for the mouse compared to the fly, and decreases with lower cell reliabilities.
  data: with_inputs
  criterion: CV and FF as in mouse-figb-variability, for mouse 164 and for the fly main dataset (Zenodo
    doi:10.5281/zenodo.8166598, reliability 2 to 6). The sentence quoted says CV decreases with lower
    reliability, which contradicts the Methods and S8 Data; only the comparison of species is judged here. The
    paper names no test. Reproduced when the mean CV over cell and odor pairs is higher in the mouse;
    FF is reported with its unit, as it cannot be compared across units.
  depends_on:
  - mouse-figb-variability
- id: mouse-figc-unreliable-decorrelated
  statement: In mice, the similarity of odor pairs measured from reliable cells grows in proportion to the similarity
    from all cells, while the similarity from unreliable cells stays low for all pairs.
  source: Fig C in S1 Text, panel F; Results, Reliable and unreliable cells encode different amounts of odor
    information, paragraph 4
  quote: In both species, while Reliable cell similarity is proportional to odor–pair similarity of all cells, the
    Unreliable cell similarity remains low for all odor–pairs.
  criterion: Responses as in mouse-fig1f-per-trial. For each ordered pair (A, B), the cells reliable (or
    unreliable) for A are taken and their responses to A are correlated (Pearson) with their responses to B
    (Results, Preservation of odor similarity, paragraph 1). The correlation is (a) between trial-averaged
    vectors or (b) the mean of the correlations over trial pairs (Methods, Fig 4, paragraph 1). Each class's
    correlation is regressed on that from all cells, over the ordered pairs of the 10 odors. Reproduced when the slope for reliable cells is at
    least 0.5 and the slope for unreliable cells is below 0.25, limits set here between the two slopes in S9
    Data (1.6 and 0.09), and the mean correlation from unreliable cells is below 0.15, the paper's limit for
    dissimilar odors; partially reproduced when the slope for reliable cells is higher but a limit fails.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig4e-overlap-similar
  statement: For similar odors in mice, the more reliable a cell, the higher its overlap between the odors (r = 0.91,
    slope 0.10).
  source: Results, Reliable and unreliable cells encode different amounts of odor information, paragraph 6; Figure
    4E
  quote: "as reliability ( x -axis in Fig 4D and 4E ) increases, the overlap increases proportionally: fly: r =
    0.87, mouse: r = 0.91."
  expected:
  - quantity: Pearson r of overlap and reliability
    value: 0.91
    tolerance: 0.091
  - quantity: slope of overlap on reliability
    value: 0.10
    tolerance: 0.01
    unit: per trial of reliability
  criterion: Overlap p(A) times p(B) for every cell that responds to A, over the ordered similar pairs,
    against the cell's reliability for A in trials, 1 to 8 (Methods, Fig 4, paragraph 3). Pair sets and the averaging
    behind the correlations are read as in mouse-fige-overlap-similar-vs-dissimilar, (a) to (c); the Results
    count 3 similar pairs. Pearson's r and the least-squares slope are taken (i) over cells or (ii) over
    the means of the 8 reliability levels. In S3 Data the mouse points (sheet fig4f) give 0.86 and 0.091 over
    cells and 0.96 and 0.118 over means. Reproduced when both values are met under one reading; partially
    reproduced when r is above 0.5 and the slope positive.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig4g-overlap-dissimilar
  statement: For dissimilar odors in mice, overlap rises with reliability much more gradually than for similar odors (r =
    0.33, slope 0.009 against 0.10).
  source: Results, Reliable and unreliable cells encode different amounts of odor information, paragraph 6; Figure
    4G
  quote: "Conversely, for dissimilar odor pairs ( Fig 4F and 4G ), overlap increases with reliability more
    gradually: fly: r = 0.55, mouse: r = 0.33."
  expected:
  - quantity: Pearson r of overlap and reliability
    value: 0.33
    tolerance: 0.033
  - quantity: slope of overlap on reliability
    value: 0.009
    tolerance: 0.0009
    unit: per trial of reliability
  criterion: As mouse-fig4e-overlap-similar, for the dissimilar pairs under the same reading (the Results count
    7). The mouse points in S3 Data (sheet fig4g) give r = 0.78 and a slope of 0.059 over cells, so the
    supplement does not match the printed values. Reproduced when both values are met under one reading;
    partially reproduced when the slope is less than half of the slope for similar pairs under the same
    reading but a value is outside.
  depends_on:
  - mouse-fig4e-overlap-similar
- id: mouse-figd-class-sizes
  statement: The number of PCx cells in a reliability class falls as reliability increases.
  source: Fig D in S1 Text, panel E, legend
  quote: As reliability increases, the number of cells in that reliability class decreases, in both flies (D) and
    mice (E).
  criterion: Responses as in mouse-fig1f-per-trial. The number of cells at each reliability from 1 to 8 for each odor,
    averaged over the 10 odors (Methods, Fig 4, Panels D and E in Fig D). Reproduced when the mean falls at every
    step from 1 to 8; partially reproduced when the rank correlation with reliability is below -0.8 but a step
    does not fall. S10 Data gives 26.4, 9.6, 4.6, 2.5, 1.5, 1.4, 0.9 and 0.6 percent, for comparison.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-figd-bias
  statement: The bias of a reliability class, its measured overlap over the overlap expected if its cells were chosen at random,
    decreases as reliability decreases but stays above 1 (about 1.1) even at reliability 1.
  source: Fig D in S1 Text, panel G, legend; Results, Reliable and unreliable cells encode different amounts of odor
    information, paragraph 7
  quote: Note that for both flies and mice, the bias of reliability 1 cells is greater than 1 (≈1.1).
  expected:
  - quantity: bias at reliability 1
    value: 1.1
    tolerance: 0.11
  criterion: Per class k and odor pair, the first quantity is the number of cells that respond to both odors, and the second the
    number expected by chance, the number of cells times n_A/N times n_B/N, with n the number of cells of
    class k for that odor and N all cells (Methods, Panels F and G in Fig D; the legend says the same). Which
    cells count as overlapping is open. The readings are (a) cells of class k for both odors, (b) cells of class k
    for A that respond at all to B, against n_A/N times the responsive share of B. The class value is the mean
    over all odor pairs, and pairs with a zero expectation are left out. Reproduced when under one reading the value
    at reliability 1 is above 1 and within tolerance and bias rises with reliability (rank correlation above
    0.8 over the 8 levels); partially reproduced when only the rise holds. S10 Data gives 1.08 at reliability
    1 and 70.7 at 8.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig5c-sparsening
  statement: In mice, the cosine similarity of similar odors does not fall when only the top 25% of responsive cells are
    kept instead of the top 50%, and dissimilar odors are much less similar at every level.
  source: Results, Reliable cells cannot by themselves distinguish similar odors, paragraph 3; Figure 5C
  quote: Strikingly, we found that the cosine similarity of odors did not decrease from the top 50% of responsive
    cells to the top 25% of cells for similar odors
  criterion: Responses as in mouse-fig1f-per-trial. Per odor, responsive cells are ranked by the expected value of their
    response, and the top 100, 75, 50 and 25% are kept. Cosine similarity is computed between the average values of the
    kept cells for the two odors (Methods, Fig 5). The cells of a pair are (a) the union of the two odors' top
    sets, as "around 8 to 12 cells" in the Methods implies, with their average values for both odors, or (b) each odor's
    vector zero outside its own top set. Similar pairs have a correlation of average values above 0.5 and
    dissimilar pairs at most 0.15 (Methods, Fig 5). S4 Data lists 3 similar pairs (carvone with cinnamaldehyde,
    dihydrojasmone and ethyl decanoate) and 8 dissimilar pairs, each with mineral oil or isoamyl phenylacetate;
    these named pairs are used as a second reading of the pair sets. The paper uses no test. Reproduced when, under
    each reading, the mean over similar pairs at 25% is not below the mean at 50% and exceeds the mean
    over dissimilar pairs at all four levels. S4 Data gives 0.61 at 50% and 0.64 at 25% for similar pairs, and
    0.23 for dissimilar pairs.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig5d-top-bottom-cells
  statement: In mice, most of the most strongly responding cells are reliable, while nearly all of the weakest responding cells
    have the lowest reliability.
  source: Figure 5B and 5D legend; Results, Reliable cells cannot by themselves distinguish similar odors, paragraph 1
  quote: Most of the top 25% of cells are reliable, while nearly all of the bottom 25% of cells have the lowest
    reliability. ... The same plot for mice as (B), showing similar trends.
  criterion: Responsive cells of each odor are ranked by their expected response as in mouse-fig5c-sparsening, and the
    top and bottom groups are counted by reliability. The Methods use 10% for mice and the legend 25%; both are
    run, with 10% as the main reading because the counts in S4 Data are 14 or 15 cells per odor. "Most" is more than half of
    the top group with reliability 5 to 8, and "nearly all" is at least 90% of the bottom group with reliability 1
    (S4 Data has 60% and 98%). Reproduced when both hold at 10%, partially when one does.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-figh-top-quartile
  statement: In mice, the top 25% of responding cells track the similarity of odor pairs more faithfully than the
    other three quartiles, whose similarity changes less with odor similarity.
  source: Methods, Fig 5 and panels A and B in Fig H in S1 Text, last paragraph; Fig H in S1 Text, panel B
  quote: For both, flies and mice, the 25% quartile captures odor similarity information faithfully. ... The other 3
    quartiles have flatter slopes indicating that they carry less information that can distinguish odors.
  criterion: Per odor, responsive cells are ranked as in mouse-fig5c-sparsening and split into quartiles (0 to 25, 25 to
    50, 50 to 75 and 75 to 100%). Per odor pair and quartile, the cosine similarity of the two odors is computed under
    the two readings of the cells named there, and regressed on the pair's Pearson correlation of average
    responses over all 45 pairs. Reproduced when the top quartile's slope is the largest of the four under each reading;
    partially reproduced when that holds under one. S13 Data gives a slope of 0.88 for the top quartile and at most
    0.16 for the others.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig5e-lda-accuracy
  statement: A linear discriminant (LDA) decoder identifies the odor from mouse PCx much better with reliable cells
    (0.60 of test trials) than with unreliable cells (0.20); all cells (0.40) lie between.
  source: Figure 5E; Results, Discriminating odors using reliable and unreliable cells, paragraph 3; Table C in S1
    Text
  quote: Reliable cells (red bars; the bar heights represent the fraction of odors that were correctly classified, and
    the values are presented in Table C in S1 Text ) are much better at classification compared to unreliable cells
    (black bars). Classifying with all cells is significantly better than with unreliable cells, though not as good
    as reliable cells.
  expected:
  - {quantity: LDA accuracy with reliable cells, value: 0.60, tolerance: 0.06}
  - {quantity: LDA accuracy with unreliable cells, value: 0.20, tolerance: 0.05}
  - {quantity: LDA accuracy with all cells, value: 0.40, tolerance: 0.05}
  criterion: Input is one vector of 285 cell responses per trial, 80 trials and 10 odors. For the reliable set,
    in each trial of an odor every cell not reliable for that odor is set to 0; likewise for the unreliable set; the
    third set is all significantly responding cells (Methods, Fig 4 and panel D in Fig C in S1 Text). This zeroing
    uses the odor of test trials too and so leaks the label; it is the paper's method and is kept, with a variant that zeroes from training
    trials only. Open are the input values, (a) the measured responses or (b) zero where the
    response is not significant, and the folds. Folds are (i) 5-fold cross-validation stratified by odor, as
    the Methods say (fold size 20%, results averaged), or (ii) 2 of 8 trials per odor held out, averaged
    over 100 random splits, since the printed accuracies are multiples of 1/20 and imply 20 test trials. LDA
    settings are not given beyond R; an LDA solved by singular value decomposition with equal priors is the
    main choice and a shrinkage LDA the variant. The tolerance is one of the 20 test trials (0.05) where
    that exceeds 10%. Reproduced when the three values are met under one reading; partially reproduced
    when accuracy is higher with reliable than with unreliable cells and all cells are between them.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig5f-lda-auc
  statement: For telling pairs of odors apart in mice, the LDA decoder's mean pairwise AUC is highest for reliable cells
    (0.80), but unreliable cells (0.59) also carry information; all cells give 0.64.
  source: Figure 5F; Table C in S1 Text; Results, Discriminating odors using reliable and unreliable cells, paragraph 4
  quote: What is also evident, however, is that unreliable cells, too, provide significant distinguishing information
    between any pair of odors.
  expected:
  - {quantity: LDA AUC with reliable cells, value: 0.80, tolerance: 0.08}
  - {quantity: LDA AUC with unreliable cells, value: 0.59, tolerance: 0.059}
  - {quantity: LDA AUC with all cells, value: 0.64, tolerance: 0.064}
  criterion: The decoder and readings of mouse-fig5e-lda-accuracy. On the test set, AUC(i|j) follows Methods Eq 4 (the
    rank sum of the predicted probabilities of odor i for test trials of i against those of j), A(i, j) is the mean
    of AUC(i|j) and AUC(j|i), and the score is the mean over the 45 pairs. Ties take mid-ranks, a standard choice. With folds,
    each fold's score is averaged. Chance is 0.5. Reproduced when the three values are met under one reading;
    partially reproduced when reliable cells score highest and unreliable cells score above 0.5.
  depends_on:
  - mouse-fig5e-lda-accuracy
- id: mouse-figc-knn-svm
  statement: Linear SVM and k-nearest-neighbour (kNN) decoders of mouse PCx also classify odors better, and separate pairs better (AUC),
    with reliable than with unreliable cells.
  source: Fig C in S1 Text, panels G and H; Table C in S1 Text
  quote: Like LDA, SVM and kNN show that reliable cells are significantly better at classification than unreliable cells.
  expected:
  - {quantity: SVM accuracy with reliable cells, value: 0.55, tolerance: 0.055}
  - {quantity: SVM accuracy with unreliable cells, value: 0.20, tolerance: 0.05}
  - {quantity: SVM accuracy with all cells, value: 0.40, tolerance: 0.05}
  - {quantity: kNN accuracy with reliable cells, value: 0.40, tolerance: 0.05}
  - {quantity: kNN accuracy with unreliable cells, value: 0.10, tolerance: 0.05}
  - {quantity: kNN accuracy with all cells, value: 0.50, tolerance: 0.05}
  - {quantity: SVM AUC with reliable cells, value: 0.88, tolerance: 0.088}
  - {quantity: SVM AUC with unreliable cells, value: 0.70, tolerance: 0.07}
  - {quantity: SVM AUC with all cells, value: 0.84, tolerance: 0.084}
  - {quantity: kNN AUC with reliable cells, value: 0.74, tolerance: 0.074}
  - {quantity: kNN AUC with unreliable cells, value: 0.39, tolerance: 0.039}
  - {quantity: kNN AUC with all cells, value: 0.59, tolerance: 0.059}
  criterion: As mouse-fig5e-lda-accuracy and mouse-fig5f-lda-auc, with an SVM with a linear kernel and a kNN decoder. The
    kNN accuracies for unreliable and all cells are those of S9 Data (0.10 and 0.50); Table C prints them exchanged,
    against the legend's statement. The number of neighbours and the SVM penalty are not given. The readings are k = 1,
    3 and 5, and a penalty of 1 (R's default) or one chosen by cross-validation within the training set. Tolerances as in
    mouse-fig5e-lda-accuracy. Reproduced when accuracy and AUC are higher with reliable than with unreliable cells for
    both decoders under every reading and the values are met under one; partially reproduced when the order holds for both
    decoders under at least one reading but values are outside.
  depends_on:
  - mouse-fig5e-lda-accuracy
- id: mouse-figc-auc-similar-dissimilar
  statement: Odor pairs that the decoder confuses (low AUC, mean about 0.03) have highly correlated representations in mouse
    PCx, and pairs it separates (high AUC, mean about 0.95) have weakly correlated ones.
  source: Results, Discriminating odors using reliable and unreliable cells, paragraph 4; Fig C in S1 Text, panel D
  quote: In general, odor-pairs that had low AUC had highly correlated KC representations (panel D in Fig C in S1 Text
    similar, r ≥ 0.5, AUC:0.026), and odor pairs with high AUC had decorrelated KC representations (panel D in Fig C
    in S1 Text dissimilar, r < 0.25, AUC:0.95).
  expected:
  - {quantity: mean correlation of pairs with AUC below 0.25, value: 0.5, tolerance: 0.05}
  - {quantity: mean correlation of pairs with AUC above 0.75, value: 0.24, tolerance: 0.024}
  criterion: The kNN decoder on all cells of the mouse dataset (Methods, Fig 4 and panel D in Fig C, last paragraph),
    with pairwise AUC and readings as in mouse-figc-knn-svm. Correlation is Pearson's between trial-averaged response
    vectors. Pairs are grouped (a) by AUC, below 0.25 and above 0.75, as the Fig C legend says, or (b) by correlation, at
    least 0.5 and below 0.25, as the Results say. Under (a) the mean correlations of the groups are the
    expected values; under (b) the mean AUCs are 0.026 and 0.95 in the Results. Reproduced when (a) or (b) is met within
    10%; partially reproduced when AUC and correlation are negatively related over the 45 pairs (rank correlation below
    0, p < 0.05, a standard test) but the values are not met.
  depends_on:
  - mouse-figc-knn-svm
- id: mouse-fig6cd-unreliable-gain
  statement: In the learning model applied to mouse responses, extended training increases the contribution of unreliable
    cells to discrimination, for dissimilar and similar odor pairs, while the contribution of reliable cells does not
    increase.
  source: Results, The role of unreliable cells towards discriminating similar odors, paragraph 7; Figure 6C and 6D
  quote: Second, as reliable cell synapses are already saturated with (N)ormal training, their contributions do not
    increase for (E)xtended training. ... Third, unreliable cell contributions increase with extended training.
  criterion: Responses as in mouse-fig1f-per-trial. For an ordered pair, A rewarded and B punished, D_x(A,B) is the
    probability that cell x responds to A times (weight to approach minus weight to avoid) (Eq 1), and D(A,B) sums over
    cells (Eq 2), apart for cells reliable and unreliable for A. Training on A lowers the weight to avoid and training on B the
    weight to approach, never below 0 (Eq 3). The learning rate, initial weight and response scale are not given. The
    readings are (a) the Methods' simplification, equal initial weights of 1, weights of synapses active for a trained odor set to 0
    after normal training if the cell is reliable for that odor and left at 1 if unreliable, and set to 0 after extended
    training for both; (b) as (a), but normal training lowers a weight by the cell's response
    probability for the trained odor, which would give the multiples of 1/64 that S5 Data has for normal training; (c) Eq 3 simulated over 12
    (normal) and 100 (extended) trials (Methods, Fig 6), with initial weight 1 and the learning rate set so that the median
    reliable synapse reaches 0 at trial 12. Pair sets are those of S5 Data (28 similar pairs of the 8 odorants, 17
    dissimilar pairs with a control, both orders), with the cut-offs above 0.5 and below 0.15 of the legend as a second
    reading. Reproduced when, for both pair sets, the mean contribution of unreliable cells is larger after extended than after normal training
    and that of reliable cells is not larger; partially reproduced when only the first holds. If the readings disagree, (a) is
    the best supported, as the Methods say it was used for Fig 6. S5 Data gives means of 2.5 to 9.3 (dissimilar) and 1.8 to 7.9 (similar) for
    unreliable cells and 3.2 to 2.1 and 2.0 to 0.6 for reliable cells.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-fig6-similar-odors-harder
  statement: In the learning model on mouse responses, with normal training the whole population discriminates similar odor pairs
    less well than dissimilar pairs because reliable cells contribute less, and extended training raises
    discrimination of similar pairs again.
  source: Results, The role of unreliable cells towards discriminating similar odors, paragraph 8; Figure 6C and 6D
  quote: Thus, with normal training, the discrimination measure for the whole population is reduced from dissimilar to similar
    odor pairs because of the reduced contributions of reliable cells owing to the correlation in their responses to
    similar odors. With extended training, however, the discrimination measure for the population goes up again
  criterion: The model, readings and pair sets of mouse-fig6cd-unreliable-gain. D(A,B) is the sum of the reliable and
    unreliable parts. Reproduced when three things hold on means over pairs. After normal training D is lower
    for similar than for dissimilar pairs, the reliable part is lower for similar pairs, and D for similar pairs is higher after
    extended than after normal training. Partially reproduced when the last holds and one of the others does not.
  depends_on:
  - mouse-fig6cd-unreliable-gain
- id: mouse-fig6f-low-reliability-gain
  statement: In mice, the gain in discrimination of similar odors from normal to extended training is largest for cells with
    reliability 1 and decreases as reliability increases.
  source: Figure 6F legend; Results, The role of unreliable cells towards discriminating similar odors, paragraph 8
  quote: The highest contribution towards discrimination comes from cells with a reliability of 1, and the contributions decrease
    as the reliability increases.
  criterion: The model, readings and similar pairs of mouse-fig6cd-unreliable-gain. For each reliability level from 1 to 8, all
    cells with another reliability for the odor are silenced, D is computed after normal and extended training, and
    the gain is the difference, averaged over similar pairs (Methods, Fig 6, paragraph 5). Reproduced when the gain is
    largest at reliability 1 and falls with reliability (rank correlation below -0.8); partially reproduced when only one of
    the two holds. S5 Data gives 4.75, 3.83, 2.68, 1.73, 0.97, 0.60, 0.21 and -0.02.
  depends_on:
  - mouse-fig6cd-unreliable-gain
- id: mouse-figi-cell-numbers
  statement: In mice, raising the significance level from 0.0005 to 0.05 increases the numbers of reliable and unreliable cells
    in proportion; at 0.1 the unreliable cells no longer keep up.
  source: Fig I in S1 Text, panel D; Supplementary Methods, Analysis of imaging data to analyze effect of p-value
  quote: For p-value = 0.1, the increase in reliable cells is more than the increase in unreliable cells because there is a finite
    pool of cells that are available.
  criterion: The counts of reliable and unreliable cells per odor in mouse 164, as in mouse-fig1g-across-trials, at p = 0.0005,
    0.001, 0.005, 0.01, 0.05 and 0.1, each turned into a one-sided normal threshold in background SDs, as 0.01 is 2.33 SDs
    (Methods, Analysis of imaging data). Reproduced when both counts rise at every step, the ratio of unreliable to reliable cells at the five
    levels up to 0.05 stays within 30% of its value at 0.01 (a limit set here; the paper judges by eye), and the ratio at
    0.1 is the lowest of the six. Partially reproduced when both counts rise but one of the other conditions fails.
  depends_on:
  - mouse-fig1f-per-trial
- id: mouse-figi-discrimination-robust
  statement: In mice, the benefit of extended training for similar odors holds at every significance level tested, and similar odors are
    discriminated less well than dissimilar ones after normal training at levels of 0.01 and below.
  source: Fig I in S1 Text, panels E and F; Supplementary Methods, Analysis of imaging data to analyze effect of p-value
  quote: This change, however, does not affect the result of the paper, which is that unreliable cells with extended training improve
    discrimination of similar odors (panels B,E in Fig I), where p-values 0.01 and lower have a similar effect.
  criterion: The model of mouse-fig6cd-unreliable-gain, with its readings, at the six levels of mouse-figi-cell-numbers.
    The first measure is the mean D over similar pairs after extended training over that after normal training, the second
    the mean D of similar over dissimilar pairs after normal training (Fig I legend). Reproduced when the first is above 1
    at all six levels and the second below 1 at the four levels up to 0.01; partially reproduced when the first is above
    1 at the levels up to 0.01 but another condition fails. S14 Data gives 2.27 and 0.81 at 0.01, for comparison.
  depends_on:
  - mouse-fig6cd-unreliable-gain
- id: mouse-fig8-motion-negligible
  statement: Brain movement is negligible compared with the size of the mouse cells, whose ROIs range from 200 to 600 pixels, so it is
    unlikely to make reliable cells look unreliable.
  source: Methods, Analysis of imaging data, Mouse; Figure 8B and 8C
  quote: The distribution of cell sizes in Fig 8C shows that cell sizes range between 200 and 600 pixels, clearly an order of
    magnitude higher than the x and y movements.
  criterion: For mouse 164, the number of pixels of each segmented ROI, and the x and y registration shifts per frame from Suite2p (Fig 8B).
    The plane shown in Fig 8 is not named; S6 Data has 121 ROIs and 10,880 frames, which may identify it, and all planes
    are shown otherwise. Reproduced when at least 90% of ROIs have 200 to 600 pixels (each bound widened by 10%) and the
    largest absolute shift is below a tenth of the median ROI size in pixels. The paper compares a length with an area; the
    shift as a share of the ROI's diameter is reported too. If the shifts are not in the dataset, only the
    size range is tested, and the outcome is at most partially reproduced.
- id: fly-fig1cd-fractions
  statement: In the fly, 5.3% of 124 KCs are reliable and 7.2% unreliable in an average odor trial; across the 6 trials of an odor 6.1%
    are reliable and 29.0% unreliable.
  source: Figure 1C and 1D legend; Results, Fly, paragraph 2; Table D in S1 Text, row main
  quote: The percentage of responsive KCs that are reliable (5.26 ± 0.7%) and unreliable (7.23 ± 0.84%) per odor trial. ...
    The percentage of KCs that are reliable (6.1 ± 1.9%) and unreliable (29.0 ± 3.16%) across all trials.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  expected:
  - {quantity: reliable per trial, value: 5.26, tolerance: 0.7, unit: percent of cells}
  - {quantity: unreliable per trial, value: 7.23, tolerance: 0.84, unit: percent of cells}
  - {quantity: reliable per odor, value: 6.1, tolerance: 1.9, unit: percent of cells}
  - {quantity: unreliable per odor, value: 29.0, tolerance: 3.16, unit: percent of cells}
  criterion: As mouse-fig1f-per-trial and mouse-fig1g-across-trials, with 7 odors and 6 trials, the mean over 2.5 s from odor
    onset, and a threshold of 2.33 background SDs over the 10 s before onset (Methods, Fig 1). Reliable is 4 to 6 trials,
    unreliable 1 to 3. Tolerances are the printed SEMs. Reproduced when all four values are met; partially reproduced
    when only the order is.
- id: fly-fig1e-size-reliability
  statement: The mean response size of a KC increases exponentially with its reliability (r = 0.97), with exponent 0.61.
  source: Figure 1E; panel A in Fig A in S1 Text; Table D in S1 Text, row main
  quote: As the reliability of individual KCs increased, their mean response levels increased exponentially
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  expected:
  - {quantity: r of the fit, value: 0.97, tolerance: 0.097}
  - {quantity: exponent b, value: 0.61, tolerance: 0.061}
  criterion: As mouse-fig1h-size-reliability, over reliability 1 to 6, with its readings. An unweighted fit to S1 Data gives b =
    0.61.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-table-d-other-flies
  statement: The other flies show similar results, with few reliable and usually more unreliable cells, and the number of unreliable cells per
    odor increases with the number of trials.
  source: Results, Fly, paragraph 1; Table D in S1 Text
  quote: As can be observed, the average trend is that the number of unreliable cells increases with total trials.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly supplementary datasets 110107_1, 110108, 110109_1, 110109_2, 09042009, 110106_4)
  expected:
  - {quantity: 110107_1 unreliable per odor, value: 10.05, tolerance: 1.0, unit: percent of cells}
  - {quantity: 110108 unreliable per odor, value: 25.55, tolerance: 2.6, unit: percent of cells}
  - {quantity: 110109_1 unreliable per odor, value: 21.62, tolerance: 2.2, unit: percent of cells}
  - {quantity: 110109_2 unreliable per odor, value: 10.98, tolerance: 1.1, unit: percent of cells}
  - {quantity: 09042009 unreliable per odor, value: 13.35, tolerance: 1.3, unit: percent of cells}
  - {quantity: 110106_4 unreliable per odor, value: 23.04, tolerance: 2.3, unit: percent of cells}
  criterion: The method of fly-fig1cd-fractions in each fly, with the trials it has (Table D). Reproduced when the six values are met and
    unreliable cells outnumber reliable ones per odor in every fly; partially reproduced when only the latter holds. The other columns of Table
    D are reported, and the trend with trials is shown with the main fly added.
- id: fly-fig2-gammas
  statement: In the fly, reliabilities, response sizes and overlaps of KCs follow Gamma distributions with shape and scale 0.64 and 0.42,
    0.77 and 0.28, and 0.19 and 0.60.
  source: Figure 2B, 2C and 2D legend
  quote: The points are fit by Gamma distributions with shape = 0.64, scale = 0.42 (for B, fly) ... Gamma distributions with
    shape = 0.77, scale = 0.28 (for C, fly) ... Gamma distributions with shape = 0.19, scale = 0.60 (for D, fly)
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  expected:
  - {quantity: reliability shape, value: 0.64, tolerance: 0.064}
  - {quantity: reliability scale, value: 0.42, tolerance: 0.042}
  - {quantity: response size shape, value: 0.77, tolerance: 0.077}
  - {quantity: response size scale, value: 0.28, tolerance: 0.028}
  - {quantity: overlap shape, value: 0.19, tolerance: 0.019}
  - {quantity: overlap scale, value: 0.60, tolerance: 0.06}
  criterion: As mouse-fig2e-reliability-gamma, mouse-fig2f-size-gamma and mouse-fig2g-overlap-gamma, with their readings. The points for
    response size in S2 Data do not give the printed values by least squares (1.89 and 0.17), so maximum likelihood is a second
    reading there. Reproduced when all are met under one reading each; partially reproduced when those of reliability are.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-figf-mixed-reliability
  statement: KCs that respond in only one of the first 3 trials respond in trials 4 to 6 with a range of frequencies that a fixed
    probability of 1/3 does not predict.
  source: Fig F in S1 Text, panels A and D
  quote: In all three cases, cell responses in subsequent trials range over a spectrum of frequencies showing that cell reliabilities
    likely lie along a continuum.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset; the 16-trial panel uses supplementary set 10062010)
  expected:
  - {quantity: cell and odor pairs with one response in trials 1 to 3, value: 142, tolerance: 14}
  criterion: As mouse-figf-mixed-reliability, with a binomial of size 3. The legend names 6 odors, while the main dataset has 7; both are run.
    Reproduced when the count is met and more pairs than the predicted 42 have no later response. S12 Data gives 98, 33, 10 and 1 pairs.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-fig4abc-similarity-preserved
  statement: The similarity of odor pairs in the fly's olfactory sensory neurons is preserved in all KCs (r = 0.89, slope 0.78) and in
    reliable KCs (r = 0.80, slope 0.88), but hardly in unreliable KCs (r = 0.20, slope 0.05).
  source: Results, Reliable and unreliable cells encode different amounts of odor information, paragraphs 2 and 3; Figure 4A to 4C
  quote: we found that reliable KCs preserved the similarity of OSN representations and had a large slope ( r = 0.80, slope = 0.88;
    Fig 4B ) compared to unreliable KCs ( Fig 4C ), whose range of similarity values was much smaller
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (main dataset, 09042009, 110108, 110109_1, 110109_2) and the receptor responses of
    Hallem & Carlson 2006 (reference 68), for which the paper gives no archive
  expected:
  - {quantity: r with all KCs, value: 0.89, tolerance: 0.089}
  - {quantity: slope with all KCs, value: 0.78, tolerance: 0.078}
  - {quantity: r with reliable KCs, value: 0.80, tolerance: 0.08}
  - {quantity: slope with reliable KCs, value: 0.88, tolerance: 0.088}
  - {quantity: r with unreliable KCs, value: 0.20, tolerance: 0.02}
  - {quantity: slope with unreliable KCs, value: 0.05, tolerance: 0.005}
  criterion: For each odor pair common to both sources, Pearson's correlation across receptor types, and in KCs the mean over the 30 trial
    pairs with different trial numbers (Methods, Fig 4). Only pairs whose two correlations differ by at most 0.2 are kept. Reliable
    and unreliable sets are defined by the first odor of an ordered pair. The line is fit through the origin, as printed
    (y = 0.78x), or with an intercept. Reproduced when the six values are met under one reading; partially reproduced when the slope for
    unreliable KCs is less than a third of the slope for reliable KCs.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-fig4df-overlap
  statement: In the fly, overlap rises steeply with reliability for similar odors (r = 0.87, slope 0.15) and more gradually for dissimilar odors
    (r = 0.55, slope 0.05).
  source: Results, Reliable and unreliable cells encode different amounts of odor information, paragraph 6; Figure 4D and 4F
  quote: "For similar odors, in both flies and mice, the higher the average reliability of a cell for both odors, the higher the overlap"
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  expected:
  - {quantity: r for similar pairs, value: 0.87, tolerance: 0.087}
  - {quantity: slope for similar pairs, value: 0.15, tolerance: 0.015}
  - {quantity: r for dissimilar pairs, value: 0.55, tolerance: 0.055}
  - {quantity: slope for dissimilar pairs, value: 0.05, tolerance: 0.005}
  criterion: As mouse-fig4e-overlap-similar, over reliability 1 to 6. The Results count 4 similar and 8 dissimilar pairs. Over cells, S3
    Data gives 0.86 and 0.146 (sheet fig4d) and 0.53 and 0.056 (sheet fig4e). Reproduced when the four values are met under one reading;
    partially reproduced when the slope is lower for dissimilar pairs.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-fig5ab-sparsening
  statement: In the fly, the cosine similarity of similar odors does not decrease from the top 50% to the top 25% of responsive KCs, and most
    of the top 25% of KCs are reliable while nearly all of the bottom 25% have the lowest reliability.
  source: Figure 5A and 5B legend; Results, Reliable cells cannot by themselves distinguish similar odors
  quote: In other words, the top 25% most responsive cells have the highest overlap for similar odors, and thus they provide less
    discriminatory power, compared to cells in other percentiles. ... Most of the top 25% of cells are reliable, while nearly all of
    the bottom 25% of cells have the lowest reliability.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  criterion: As mouse-fig5c-sparsening and mouse-fig5d-top-bottom-cells, with 25% groups. S4 Data lists 5 similar pairs and 1
    dissimilar pair, with means of 0.68 at 50% and 0.76 at 25% for similar pairs; 36 of 77 top cells have reliability above 3, and 64 of
    77 bottom cells have reliability 1. "Nearly all" is therefore taken as at least 80%. Reproduced when the similarity at 25% is not below
    that at 50% and more top than bottom cells are reliable, with at least 80% of bottom cells at reliability 1; partially
    reproduced when one part holds.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-fig5ef-decoding
  statement: In the fly, LDA identifies odors better from reliable (0.57) than from unreliable KCs (0.28), with all KCs at 0.50; the pairwise AUCs
    are 0.72, 0.72 and 0.83.
  source: Figure 5E and 5F; Table C in S1 Text, row lda (fly)
  inferred: Numbers from Table C; the text states the order for both species without them.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  expected:
  - {quantity: accuracy with reliable cells, value: 0.57, tolerance: 0.07}
  - {quantity: accuracy with unreliable cells, value: 0.28, tolerance: 0.07}
  - {quantity: accuracy with all cells, value: 0.50, tolerance: 0.07}
  - {quantity: AUC with reliable cells, value: 0.72, tolerance: 0.072}
  - {quantity: AUC with unreliable cells, value: 0.72, tolerance: 0.072}
  - {quantity: AUC with all cells, value: 0.83, tolerance: 0.083}
  criterion: As mouse-fig5e-lda-accuracy and mouse-fig5f-lda-auc, with 42 trials of 7 odors. The printed accuracies are multiples of 1/14, so
    the second reading of the folds holds out 2 of 6 trials per odor, and the accuracy tolerance is one test trial (0.07). Reproduced when all are met
    under one reading; partially reproduced when accuracy is higher with reliable than with unreliable cells.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-fig6abe-learning
  statement: In the learning model on fly responses, extended training raises the contribution of unreliable KCs to match that of reliable KCs for dissimilar
    odors, raises it for similar odors, and the gain for similar odors is largest for KCs with reliability 1.
  source: Figure 6A, 6B and 6E legend
  quote: Unreliable cell contributions increase with extended training, to match the contributions of reliable cells. ... Here, too,
    extended training increases the discrimination contribution of unreliable (UR) cells.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (main dataset, 09042009, 110106_4, 110107_2 as the legend has it, 110109_1, 110109_2)
  criterion: The model and readings of mouse-fig6cd-unreliable-gain and mouse-fig6f-low-reliability-gain, with the correlation cut-offs above 0.5 and
    at most 0.15. The legend names a set 110107_2, which the Data Availability statement does not list (it has 110107_1). Reproduced when unreliable
    contributions rise for both pair sets, their mean for dissimilar pairs after extended training is within 25% of the
    reliable cells' mean (a limit set here; S5 Data has 4.25 against 4.10), and the gain is largest at reliability 1; partially reproduced
    when only the rise holds.
  depends_on:
  - fly-fig1cd-fractions
- id: fly-fig8-signal-above-noise
  statement: In the fly recordings, less than 10% of response magnitudes lie in the range of the baseline distribution, and in none of these is the
    signal mean below the baseline mean, so experimental noise contributes little.
  source: Methods, Analysis of imaging data, Fly, paragraph 3; Figure 8G to 8I
  quote: We observed that less than 10% of response magnitudes were within the range of the baseline distribution ( Fig 8G–8I ).
    Moreover, of that 10%, none of the cells had their signals means lower than the base means.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.8166598 (fly main dataset)
  criterion: Over significant responses as in fly-fig1cd-fractions, the mean dF/F in the 10 s before odor onset (base) and in the response window (signal).
    The legend counts 918 in all and about 90 signal means below the highest base mean, without saying what a unit is; the readings are
    each cell and odor pair, and each significant trial. Reproduced when under one reading the share of signal means
    below the highest base mean is at most 10% (11% with the 10% widening) and in all of them the signal exceeds the base. The second part follows
    from the significance rule and is stated as such.
  depends_on:
  - fly-fig1cd-fractions
- id: model-single-synapse-apl-noise
  statement: In a linear rate model of the fly circuit with one APL to KC synapse, only noise in the winner-take-all circuit at plausible levels reproduces the five
    features of the stochastic code; the best parameter sets have APL to KC noise of 15 to 30%.
  source: Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 5; Table B in S1 Text; Fig G in S1 Text
  quote: Of the 44,217 combinations tested, only 2,500 satisfied all 5 characteristics mentioned above, and the top 700 of them had noise in APL→KC
    connections in the 15% to 30% range.
  data: elsewhere
  where: A simulation; its code is not deposited. The parameters are in the Methods, Fig 3, and in S1 Text, Parameter explorations for the Single synapse
    model
  expected:
  - {quantity: parameter combinations that satisfy all 5 features, value: 2500, tolerance: 250}
  criterion: The model of Methods Eqs 5 to 11 with 50 PN types, 150 KCs, 6 odors and 6 trials, over the grid of S1 Text (APL gain 5 to 13, PN and PN to KC noise 0 to
    80% in steps of 5%, APL to KC noise 0 to 40% in steps of 2.5%), each run 7 to 10 times. The targets are the fly
    values of Figure 1, a ratio of reliable to unreliable cells of 0.72, and 5.3, 7.2, 6.1 and 29%, met when
    each falls within the printed mean and SEM; combinations are ranked by the summed normalised absolute error (S1 Text). S1 Text gives 1,290 viable combinations
    where the Results give 2,500, so either count is a reading. Reproduced when a count is met and the 700 best have APL to KC noise of
    15 to 30%; partially reproduced when at least 80% of the 700 best do.
- id: model-multi-synapse-apl-noise
  statement: In the model with several APL to KC synapses, every successful parameter set has noise in APL, in a narrow range with mean 0.28, while noise in the
    other components can be absent.
  source: Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 6; Figure 3E to 3G; Fig J in S1 Text
  quote: A systematic search through this parameter space showed that every successful parameter combination had noise in APL (panel C in Fig J in S1 Text ), and
    the noise fell within a small range that was normally distributed
  data: elsewhere
  where: A simulation; its code is not deposited. The parameters are in the Methods, Fig 3, and in S1 Text, List of parameters for the multi-synapse model
  expected:
  - {quantity: mean APL noise of successful sets, value: 0.28, tolerance: 0.028}
  criterion: As model-single-synapse-apl-noise, with independent noise in each of 15 to 20 synapses, noise in APL and KCs, and the ranges S1 Text lists for this model. S1
    Text searches APL noise only from 20 to 50%, so "every set had APL noise" is tested with 0 to 20% added. Reproduced when no
    successful set has zero APL noise and the mean is met; partially reproduced when only the first holds.
- id: model-fig3h-kc-apl-tradeoff
  statement: In the model, more KC noise reduces the APL noise needed to produce the stochastic code.
  source: Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 8; Figure 3H
  quote: We found that increasing KC firing noise reduces the amount of noise needed in APL to achieve the observed stochastic code.
  data: elsewhere
  where: A simulation; its code is not deposited. The parameters are in the Methods, Fig 3, and in S1 Text, Parameters used in figures
  criterion: Among the successful sets of model-multi-synapse-apl-noise, with KC noise 0 to 50% and APL noise 20 to 40% in steps of 10% (S1 Text), the mean APL noise per
    level of KC noise. Reproduced when it falls with KC noise (rank correlation below 0 and the mean at the highest level
    below that at the lowest).
  depends_on:
  - model-multi-synapse-apl-noise
- id: model-figk-size-independent
  statement: The model's results do not depend on the number of KCs, from 150 to 2,000.
  source: Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 4; Fig K in S1 Text, panels A to D
  quote: Additionally, the results are independent of MB size (i.e., number of KCs, panels A–D in Fig K in S1 Text ).
  data: elsewhere
  where: A simulation; its code is not deposited. The parameters are in S1 Text, Figures 3, J, and K, The multi-synapse model
  criterion: The multi-synapse model with APL gain 9, APL noise 35% and 10% noise in APL to KC, PN and PN to KC, for 150, 250, 500, 1,000 and 2,000 KCs (S1 Text). The five
    properties are the ratio of reliable to unreliable cells, the two percentages per odor, and the gain in discrimination from extended training for dissimilar and similar
    odors. The paper names no test. Reproduced when each property at every size is within 10% of its value at 2,000 KCs, a limit set here;
    partially reproduced when the first three are.
  depends_on:
  - model-multi-synapse-apl-noise
E
P=$TMPDIR/v/bin/python; $P -m pip -q install pyyaml jsonschema 2>&1 | grep -v notice; (python tools/claims_check.py claims/srinivasan-2023.yaml paper/10.1371-journal.pbio.3002206.txt || $P tools/claims_check.py claims/srinivasan-2023.yaml paper/10.1371-journal.pbio.3002206.txt); grep -nE "—|\brather\b" claims/srinivasan-2023.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re,os
s=open(os.environ['TMPDIR']+'/x.xml',encoding='utf8').read()
print(re.findall(r'<contrib contrib-type="author".*?<surname>(.*?)</surname>',s,re.S))
p='claims/srinivasan-2023.yaml'; t=open(p,encoding='utf8').read()
a="between the fitted and the observed cumulative curve is below 0.1\n    but the shape is outside."
b="reproduced when the fitted curve stays within 0.1 of the observed one but a\n    parameter is outside."
assert t.count(a)==1 and t.count(b)==1
t=t.replace(a,"between the fitted and the observed cumulative curve is below 0.1\n    (a limit set here) but the shape is outside.").replace(b,"reproduced when the fitted curve stays within 0.1 of the observed one (a limit set here)\n    but a parameter is outside.")
h="# The paper reports no p-values for its findings"
assert t.count(h)==1
t=t.replace(h,"# The paper judges many findings by eye. Where a criterion needs a cut-off the paper does not state (a\n# share, a rank correlation, a slope), it was set here before any analysis of the recordings, some of them\n# after seeing the paper's plotted values, and it is a choice of the reader.\n"+h)
open(p,'w',encoding='utf8').write(t)
E
$TMPDIR/v/bin/python tools/claims_check.py claims/srinivasan-2023.yaml paper/10.1371-journal.pbio.3002206.txt
$TMPDIR/v/bin/python - <<'E'
import yaml
c=yaml.safe_load(open('claims/srinivasan-2023.yaml'))['claims']
ids=[x['id'] for x in c]; print(len(ids),len(set(ids)),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
from collections import Counter
print(Counter(x.get('data','dataset') for x in c),'expected',sum('expected' in x for x in c),'criterion',sum('criterion' in x for x in c),'inferred',sum('inferred' in x for x in c))
E
git status --short papers claims docs tools paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/srinivasan-2023.yaml paper/10.1371-journal.pbio.3002206.txt; echo exit $?
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/srinivasan-2023.yaml`. The checker passes: 48 claims, 46 quotes, 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC10618007), S1 Text with its supplementary methods, and both response letters.
- The text file under `paper/` lacks the Data Availability statement and the learning equations, so I read those in the Europe PMC XML.
- I also fetched the S1 to S14 Data tables from the journal, since they are part of the supplement but not under `paper/`. They hold plotted values, not recordings.
- The paper links no analysis code. I did not open the dataset's files or the showcase notebook its description links.
- The paper cites dandiset version 0.220928.1306.

**Claims**

| Item | Count |
|---|---|
| Mouse claims on DANDI:000167 | 32 |
| Mouse against fly (`with_inputs`) | 1 |
| Fly claims (`elsewhere`, Zenodo 8166598; Fig 4A to 4C also needs Hallem & Carlson 2006) | 11 |
| Circuit model simulations (`elsewhere`) | 4 |
| Claims with expected values | 30 |
| Claims with a criterion | 48 |
| Claims with statistics (the paper reports no p-values) | 0 |
| Claims with an `inferred` note instead of a quote | 2 |

**Details the paper leaves open, with the readings named**
- **Mouse response window:** 10 frames, 2.5 s, or 4.53 s. The stated frame length and frame rate disagree.
- **Response size:** raw mean, background-subtracted, or dF/F. Non-significant trials either count as zero or are left out.
- **Similar and dissimilar odor pairs:** cut-offs of 0.5 and 0.15, cut-offs of 0.35 and 0.18, or the pair sets in S5 Data.
- **Overlap:** which pairs and which cells are included, and whether r is taken over cells or over class means.
- **Gamma fits:** the method is not named. Least squares on the cumulative curve returns the printed reliability parameters from S2 Data, so it is the main reading.
- **Decoders:** 5-fold cross-validation, or 2 trials per odor held out as the printed accuracies imply. Input values, kNN neighbours and the SVM penalty are also open.
- **Learning model:** initial weight, learning rate and response scale, with three readings.

**Inconsistencies in the paper, recorded in the file**
- The mouse reliability scale is 0.28 in the Results and 0.17 in the Figure 2 legend. S2 Data supports 0.28.
- Table C exchanges the kNN accuracies for unreliable and all cells, compared with S9 Data.
- The mouse Fig 4G values (r = 0.33, slope 0.009) do not match S3 Data (0.78, 0.059).
- Fig F gives 544 mouse cells, but S12 Data sums to 566.
- The count of viable model parameter sets is 2,500 in the Results and 1,290 in S1 Text.

**For the second reader**
- Where the paper judges by eye, I set some cut-offs myself, a few after seeing its plotted values. The header says so; not every such cut-off is marked in its own criterion.

**Missing for some claims**
- The circuit model code is not deposited.
- The paper gives no archive for the Hallem & Carlson responses.

## End of run

38 turns, 8 minutes, $3.66 at API prices, result: success.
