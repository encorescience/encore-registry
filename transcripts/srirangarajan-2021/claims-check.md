# srirangarajan-2021 · claims-check · run 53058728016

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper docs claims tools; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/srirangarajan-2021.yaml "$t"; done; cat claims/srirangarajan-2021.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/62076a29-05f3-4dfb-9524-abcd61cdb43e/tool-results/bg6i80za2.txt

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

**Agent calls Bash**

```bash
ls paper tools; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/srirangarajan-2021.yaml "$t"|tail -5; done; wc claims/srirangarajan-2021.yaml; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^##* .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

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
 "file_path": "claims/srirangarajan-2021.yaml"
}
```

```
1	# Claims for Srirangarajan, Mortazavi, Bortolini, Moll & Knutson (2021), "Multi-band FMRI compromises
2	# detection of mesolimbic reward responses", NeuroImage, doi:10.1016/j.neuroimage.2021.118617, tested on
3	# OpenNeuro dataset ds003858.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC8626533, JATS XML flattened to text), with
8	# Methods, figure legends and Tables 1 to 3, and the supplement (NIHMS1756243-supplement-1.docx) with
9	# Tables S1 and S2 and the images of Figures S1 to S5. Not supplied: the images of Figures 1 to 5, so no
10	# value was read from them. The preregistration (aspredicted.org, x=df4a9f) could not be opened, as the
11	# site asks for a browser check; the Methods state its power analysis and exclusion criteria.
12	# Code read: OSF project pef8g, folder code, four R Markdown files. OSF has no commits; the files are
13	# dated 2021-05-04 (Figure3B_timecourse_plots.Rmd, Figure3B_timecourse_stats.Rmd, Figure5_mediation.Rmd)
14	# and 2021-10-10 (Figure3A_effectSize_VOIcomparison.Rmd). They plot and test summary tables. The code that
15	# preprocessed the images, extracted the VOIs, computed the effect sizes, made the whole-brain maps,
16	# filtered the data or ran the meta-analysis is not there. The project's data folder was not opened.
17	# Seen of the dataset: no data and no file listing. The registry's record of the match between paper and
18	# dataset (papers/match/openneuro-ds003858.yaml) was read.
19	#
20	# Data the paper used.
[... 737 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2021.118617.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s $TMPDIR/osf; cd $TMPDIR/s && unzip -oq "$OLDPWD"/paper/*.docx && ls -la word/media; python3 -I -c "
import re;x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>(?! \|)','\n',x);print(re.sub(r'<[^>]+>','',x))"
cd $TMPDIR/osf; curl -sS -m 60 "https://api.osf.io/v2/nodes/pef8g/files/osfstorage/" | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; curl -sSL -m 60 -o prereg.pdf https://osf.io/download/cpgb9/; file prereg.pdf; pdftotext -layout prereg.pdf - 2>&1 | head -120
curl -sS -m 60 "https://api.osf.io/v2/nodes/pef8g/files/osfstorage/60907a1319183d02f654f278/?page[size]=50" -g > code.json
python3 -I - <<'E'
import json,urllib.request,re
for f in json.load(open('code.json'))['data']:
    a=f['attributes'];print('=====',a['name'],a['date_modified'],a['kind'])
    if a['kind']=='file':
        t=urllib.request.urlopen(f['links']['download'],timeout=60).read().decode('utf8','replace')
        open('code_'+a['name'],'w').write(t);print(len(t));print(t[:22000])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/s/word/media; python3 -c "
from PIL import Image
for i in range(1,7):
    im=Image.open(f'image{i}.tiff').convert('RGB');print(i,im.size);im.thumbnail((1800,1800));im.save(f'i{i}.png')
" || which convert pdftoppm ffmpeg; pwd
```

Result: the fetched text is not kept.

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
/tmp/claude-1001/s/word/media
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/prereg.pdf"
}
```

```
PDF file read: /tmp/claude-1001/osf/prereg.pdf (184.3KB)
```

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/pil pillow numpy 2>&1 | tail -2; cd $TMPDIR/s/word/media; PYTHONPATH=$TMPDIR/pil python3 -c "
from PIL import Image
for i in range(1,7):
    im=Image.open(f'image{i}.tiff').convert('RGB');print(i,im.size);im.thumbnail((1600,1600));im.save(f'i{i}.png')
"; grep -n "ds003858" -r $OLDPWD/papers 2>/dev/null | head; cat $OLDPWD/papers/match/openneuro-ds003858.yaml
```

```
1 (1176, 3000)
2 (1430, 1192)
3 (1602, 903)
4 (1431, 803)
5 (1429, 131)
6 (1431, 803)
papers/manifest.yaml:6238:  openneuro-ds003858:
papers/match/openneuro-ds003858.yaml:1:# Whether each paper OpenNeuro:ds003858 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/openneuro-ds003858.yaml:5:  id: ds003858
papers/datasets/srirangarajan-2021.yaml:7:  id: ds003858
# Whether each paper OpenNeuro:ds003858 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003858
date: '2026-12-31'
papers:
- doi: 10.1016/j.neuroimage.2021.118617
  relation: metadata
  checks:
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/i1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/i3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/i2.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/i4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/i5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cmp $TMPDIR/s/word/media/image4.tiff $TMPDIR/s/word/media/image6.tiff && echo same
cat > $TMPDIR/t2.py <<'E'
import re,sys,json
L=[l.strip() for l in open(sys.argv[1])][1690*0+260:1694]
L=[l for l in L if l]
rows=[];cur=[]
# new study when line followed by year
i=0;starts=[i for i in range(len(L)-1) if re.fullmatch(r'20[12]\d',L[i+1]) and 'et al' in L[i]]
for a,b in zip(starts,starts[1:]+[len(L)]): rows.append(L[a:b])
import numpy as np
print(len(rows))
D=[]
for r in rows:
    r=[x for x in r if not x.startswith('ANCOVA')]
    D.append(dict(s=r[0],y=int(r[1]),age=r[2],n=int(r[3]),br=r[4],T=float(r[5]),band=r[6].lower(),mb=int(r[7]),vol=float(r[10]),fa=float(r[11]),d=float(r[12]),se=float(r[13]),o=(float(r[15]),float(r[16]),r[17]) if len(r)>15 else None))
S=[x for x in D if x['band'][0]=='s'];M=[x for x in D if x['band'][0]=='m']
print(len(S),len(M),sum(x['n'] for x in D))
def wm(X,k='d'):
    d=np.array([x['d'] for x in X]);w=1/np.array([x['se'] for x in X])**2
    fe=(w*d).sum()/w.sum();Q=(w*(d-fe)**2).sum();C=w.sum()-(w**2).sum()/w.sum();t2=max(0,(Q-len(d)+1)/C);w2=1/(1/w+t2)
    return fe,(w2*d).sum()/w2.sum(),d.mean()
print('FE,RE,unw single',wm(S),'multi',wm(M))
n=np.array([x['n'] for x in M]);print('n weighted multi',(n*[x['d'] for x in M]).sum()/n.sum())
def t(a,b):
    a,b=map(np.array,(a,b));v=((a-a.mean())@(a-a.mean())+(b-b.mean())@(b-b.mean()))/(len(a)+len(b)-2);return (a.mean()-b.mean())/np.sqrt(v*(1/len(a)+1/len(b)))
g=lambda X:[x['d'] for x in X]
print('t band',t(g(S),g(M)))
O=[dict(d=x['o'][0],se=x['o'][1],v=x['o'][2]) for x in S if x['o']]
print('outcome',len(O),wm(O),'mpfc only',wm([x for x in O if 'MPFC' in x['v']]))
for k in('Siemens','GE','Philips'):
    z=np.array(g([x for x in D if x['br']==k]));print(k,len(z),z.mean(),z.std(ddof=1)/len(z)**.5)
a=[np.array(g([x for x in D if x['br']==k])) for k in('Siemens','GE','Philips')]
al=np.concatenate(a);ssb=sum(len(z)*(z.mean()-al.mean())**2 for z in a);ssw=sum(((z-z.mean())**2).sum() for z in a);print('F brand',ssb/2/(ssw/41))
for T in(1.5,3):
    z=np.array(g([x for x in D if x['T']==T]));print(T,len(z),z.mean(),z.std(ddof=1)/len(z)**.5)
print('t T',t(g([x for x in D if x['T']==1.5]),g([x for x in D if x['T']==3])))
for k in('Adolescents','Adults'):
    z=np.array(g([x for x in D if x['age']==k]));print(k,len(z),z.mean(),z.std(ddof=1)/len(z)**.5)
print('t age',t(g([x for x in D if x['age']=='Adults']),g([x for x in D if x['age']=='Adolescents'])))
d=np.array(g(D))
for k in('y','n','fa','vol'):
    r=np.corrcoef([x[k] for x in D],d)[0,1];print(k,r,r*(42/(1-r*r))**.5)
mb=[x['mb'] for x in M];rk=lambda v:np.array([sum(np.array(v)<q)+(sum(np.array(v)==q)+1)/2 for q in v])
print('mb r',np.corrcoef(mb,g(M))[0,1],'rho',np.corrcoef(rk(mb),rk(g(M)))[0,1])
def eg(X,re=0):
    d=np.array(g(X));s=np.array([x['se'] for x in X]);w=1/s**2;A=np.c_[np.ones(len(d)),s];
    V=np.linalg.inv(A.T@(A*w[:,None]));b=V@(A.T@(w*d));return b,np.sqrt(V[1,1]),b[1]/np.sqrt(V[1,1])
e1,e2=eg(S),eg(M);print('egger',e1,e2,'slope diff z',(e2[0][1]-e1[0][1])/np.hypot(e1[1],e2[1]))
# ANCOVA III sum contrasts
ag=np.array([1. if x['age']=='Adults' else -1 for x in D]);bd=np.array([1. if x in S else -1 for x in D])
X=np.c_[np.ones(44),ag,bd,ag*bd,[x['y']-2015 for x in D],[x['n'] for x in D],[x['fa'] for x in D]]
r=lambda X:((d-X@np.linalg.lstsq(X,d,rcond=None)[0])**2).sum()
f=r(X);print('resid',f,[((r(np.delete(X,j,1))-f)/(f/37)).round(3) for j in range(1,7)])
# Table S2 d
for v,q in {'M1':[(.51,.22,.15,.14),(.49,.24,.17,.12),(.45,.19,.14,.11)],'MPFC':[(-.02,.2,-.24,.17),(-.07,.14,-.22,.11),(-.03,.07,-.22,.26)],'NAcc':[(.19,.12,-.01,.08),(.15,.09,.01,.06),(.12,.07,.02,.09)],'AIns':[(.18,.08,-.01,.06),(.2,.09,.04,.05),(.19,.07,.03,.06)],'V1':[(.29,.22,-.04,.09),(.28,.14,.01,.015),(.24,.18,.003,.11)]}.items():
    print(v,[round((a-c)/((b*b+e*e)/2)**.5,2) for a,b,c,e in q])
E
PYTHONPATH=$TMPDIR/pil python3 $TMPDIR/t2.py paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/i6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat >> $TMPDIR/t2.py <<'E'
print('-----')
def mm(X,meth):
    d=np.array(g(X));s=np.array([x['se'] for x in X]);A=np.c_[np.ones(len(d)),s]
    def fit(t2):
        w=1/(s**2+t2);V=np.linalg.inv(A.T@(A*w[:,None]));b=V@(A.T@(w*d));r=d-A@b
        ml=-.5*(np.log(s**2+t2).sum()+(w*r*r).sum());reml=ml-.5*np.linalg.slogdet(A.T@(A*w[:,None]))[1]
        return b[1],V[1,1]**.5,(ml,reml)
    if meth=='DL':
        w=1/s**2;W=np.diag(w);P=W-W@A@np.linalg.inv(A.T@W@A)@A.T@W;t2=max(0,(d@P@d-len(d)+2)/np.trace(P))
    else:
        G=np.linspace(0,4,40001);t2=max(G,key=lambda t:fit(t)[2][meth=='REML'])
    b,se,_=fit(t2);return round(t2,4),b,se,b/se
for m in('REML','ML','DL'):
    a=mm(S,m);b=mm(M,m);print(m,a,b,'slope z',(b[1]-a[1])/np.hypot(a[2],b[2]))
def lm(X,wt):
    d=np.array(g(X));s=np.array([x['se'] for x in X]);w=1/s**2 if wt else np.ones(len(s));A=np.c_[np.ones(len(d)),s];V=np.linalg.inv(A.T@(A*w[:,None]));b=V@(A.T@(w*d));r=d-A@b;return b[1]/(V[1,1]*(w*r*r).sum()/(len(d)-2))**.5
print('lm t weighted/unw',[(lm(X,1),lm(X,0)) for X in(S,M)])
E
PYTHONPATH=$TMPDIR/pil python3 $TMPDIR/t2.py paper/*.txt | sed -n '/-----/,$p'
grep -l '^checks:' claims/*.yaml | head -3; f=$(grep -l '^checks:' claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re,textwrap
p='claims/srirangarajan-2021.yaml';s=open(p).read()
def c(a,b):
    global s
    # match old text irrespective of line wrapping
    pat=r'\s+(?:#\s+)?'.join(map(re.escape,a.split()))
    m=re.findall(pat,s);assert len(m)==1,(len(m),a);s=re.sub(pat,lambda _:b,s)
# header
c("The preregistration (aspredicted.org, x=df4a9f) could not be opened, as the # site asks for a browser check; the Methods state its power analysis and exclusion criteria.".replace(' # ',' '),
"The preregistration (AsPredicted 57984) was read by the checker from\n# preregistration.pdf in the OSF project; where it and the Methods differ, the Methods are followed.")
c("slice timing correction; motion correction; 4 mm","slice timing correction (sinc interpolation, printed \"sync\"); motion\n#    correction; 4 mm")
c("beyond three standard deviations.","beyond three standard deviations. The preregistration adds that a subject is left out when more than 1%\n#    of volumes move by more than 1 mm, or when under 30% of targets are hit in a condition; the 12 analysed\n#    are those left after exclusions.")
i=s.index("Outcome: the text says");j=s.index("# M6 Test across")
s=s[:i]+"""Outcome: +$5 trials minus +$0 trials, all trials of
#    each. The Task section defines nongain as +$0.00, the Figure 3 legend gives +$5.00 versus +$0.00 for
#    outcome in the MPFC, and Table S2 lists "+$5 gain outcome" and "+$0 gain outcome". The code differs:
#    it takes hits minus misses (gainhit_mean minus gainmiss_mean), and its plot uses +$5 trials only. The
#    Methods come first, so the code's contrast is a named variant (O3, reading c), always shown.
"""+s[j:]
c("without mb (R anova, which refits by maximum likelihood).","without mb (R anova, which refits by maximum likelihood). Pairwise form (code, NAcc): the same model and\n#    test on the 24 values of MB1 and MB4 only, or of MB1 and MB8 only. Where a criterion asks about MB4\n#    and MB8 separately, the pairwise form is used.")
c("where the paper prints 1.98, 1.77 and 1.21.","where the paper prints 1.98,\n#    1.77 and 1.21, and it also fits the M1 and AIns bars of Figure S3A. It does not fit the MPFC at MB1\n#    (about 1.19 from Table S2, 1.44 printed), nor V1 at MB4 unless the printed SD of 0.015 is 0.15.")
i=s.index("# O3 Outcome contrast.");j=s.index("# O4 Order")
s=s[:i]+"""# O3 Outcome contrast. Readings: (a) all +$5 trials minus all +$0 trials (M5); (b) +$5 hits minus +$0 hits,
#    as the Methods average hits and misses separately; (c) the code's, +$5 hits minus +$5 misses.
"""+s[j:]
# fig1
c("The weights are not stated. Standard errors","The weights are not stated in words. Standard errors")
c("so the readings are (a) inverse variance weights, the same as weighting by n, and (b) random effects weights.","so inverse variance weights are used; on Table 2 they give the printed 2.39 and 0.64, and random effects weights do not (2.63 and 1.47). The printed standard error of Green et al. does not fit its printed N of 14, so weighting by N differs slightly.")
c("so it compares 44 values in two groups; readings (a) unweighted t-test with equal variances, (b) regression on band weighted by inverse variance.","so it compares 44 values in two groups; the unweighted t-test with equal variances is used, which gives the printed 4.16 on Table 2.")
# egger
c("are positive","are positive") if False else None
c("for each group on the anticipation columns of Table 2. How the","for each group on the anticipation columns of Table 2. The printed z values do not follow from Table 2 with that model (it gives about 7.5 and 19.5), so they are not targets; a mixed effects model is shown as a variant. How the")
c("with the printed spread as tolerance, and do not decide the claim.","with the printed spread as tolerance, and do not decide the claim. The printed F of 2.15 does not follow from Table 2, where the three means give an F near 0.04; it is not a target.")
c("The printed r and t for voxel size do not agree with each other (r = -0.03 at 42 degrees of freedom gives t near -0.2), so its r is not a target.","The printed r and t for voxel size do not agree with each other (r = -0.03 at 42 degrees of freedom gives t near -0.2), and Table 2 gives r near 0.18 with t near 1.16, the printed t with the opposite sign, so neither is a target.")
# mpfc
c("outcome contrast as the code has it (+$5 hits minus +$5 misses). The absence is judged on the test of M6 with that contrast; the other contrasts of O3 are variants for the test and readings for the d values, computed by O1.","outcome contrast of M5 (+$5 trials minus +$0 trials). The absence is judged on the test of M6 with that contrast; the other contrasts of O3, the code's among them, are variants for the test and readings for the d values, computed by O1.")
c("with a likelihood ratio test of condition. Reproduced when condition","with a likelihood ratio test of condition. For the MPFC the two conditions are those of the outcome contrast, with the readings of O3 (the code has hits and misses). Reproduced when condition")
# fig4
A=" The paper gives no rule for this, so the outcome rests on an assumption."
c("by the same mixed model on the averages at p < 0.05;","by the pairwise form of M6 on the averages at p < 0.05;")
c("voxels significantly lower at p < 0.01 (the threshold in the Figure 4 legend)","voxels significantly lower at p < 0.01 (the Figure 4 legend gives this threshold for row 4 only)")
c("or for both measures in one protocol.","or for both measures in one protocol."+A)
c("Threshold p < 0.01, from the Figure 4 legend. Two parts.","Threshold p < 0.01, which the Figure 4 legend gives for row 4 only. Two parts.")
c("(b) the VOI average by the mixed model of M6. Second,","(b) the VOI average by the pairwise form of M6 at p < 0.05. Second,")
c("and the second does not, or both hold for one protocol.","and the second does not, or both hold for one protocol."+A)
c("Same rule for reproduced and partially reproduced.","Same rule for reproduced and partially reproduced, resting on the same assumption.")
c("The Methods say that t maps turned to Z scores went into the group analysis, while the figure and the Results speak of coefficients; the coefficient maps decide, as the claim is about them, and Z maps are a variant.","The Methods say that t maps turned to Z scores went into the group analysis, and the preregistration writes \"activation coefficients (Z-scores)\", so the Z maps decide; maps of the raw coefficients, the word of the Results and the figure, are a variant.")
c("p < 0.01 is taken from the legend. Reproduced","p < 0.01 is taken from row 4 of the legend. Reproduced")
c("or VOI average by the mixed model of M6 at p < 0.05)","or VOI average by the pairwise form of M6 at p < 0.05)")
c("and the second does not, or both parts hold for one protocol.","and the second does not, or both parts hold for one protocol."+A)
# rewrap claim criteria
def rw(m):
    t=' '.join(m.group(2).split());return textwrap.fill(t,100,initial_indent='  criterion: ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
s=re.sub(r'^(  criterion: )(.*\n(?:    .*\n)*)',rw,s,flags=re.M)
ch=["Read against the full text, the supplement with its six images, the four OSF code files and preregistration.pdf from the OSF project. No data file was opened. Table 2 was recomputed to test the meta-analysis criteria.",
"Opening comment, the preregistration is on OSF and was read; its subject exclusion rules are added to M3 and the slice timing interpolation to M1. It plans a 2 s anticipation window, the Methods use 4 s, and the Methods are followed.",
"M5 and O3, fig3a-mpfc-effect-size, fig3b-single-band-responses, the outcome contrast was the code's hits minus misses. The Task section, the Figure 3 legend and Table S2 say +$5 against +$0, and the protocol puts the Methods before the code, so +$5 minus +$0 is now the main contrast and the code's is a named variant. This also applies to the MPFC in order-effects and the low-pass filter claims.",
"M6, the pairwise form of the code is now described. fig4-mean-and-sd-lower, fig4-tsnr-subcortical, figs4-downsampled-tsnr and fig4-residual-sd-larger asked about MB4 and MB8 separately but cited a model with one slope for multi-band factor, which cannot answer that.",
"The same four claims, the p < 0.01 threshold is given in the Figure 4 legend for row 4 only, and the share-of-voxels rules are not in the paper; both are now said, and the outcomes are marked as resting on an assumption.",
"fig4-nacc-coefficient-not-lower, the deciding maps are now the Z maps, as the Methods state for the group analysis; raw coefficient maps are the variant.",
"fig1-nacc-single-vs-multi, readings closed, since inverse variance weights and an unweighted t-test give the printed 2.39, 0.64 and 4.16 from Table 2. Weighting by N is not the same, as one standard error does not fit its N.",
"fig2-publication-bias, meta-brand-field-strength and meta-covariates, noted that the printed Egger z values, the brand F and the sign of the voxel size t do not follow from Table 2.",
"O1, added what Table S2 supports and where it does not fit.",
"Not settled, MPFC effect sizes. Table S2 gives about 1.19 at MB1 under O1 reading (a), not the printed 1.44, so the printed d may come from the code's contrast or another formula.",
"Not settled, fig2-publication-bias, which model gave z of 2.64 and 5.64. Fixed effects and the usual mixed effects estimators were tried on Table 2 and none gives both.",
"Not settled, fig5-direct-effect, the text prints the total effect in place of the direct effect, so there is no value to match.",
"Not settled, O2 and O4 to O9 stay open in the paper, the supplement, the code and the preregistration, with the readings named. The images of Figures 1 to 5 were not supplied, so nothing was checked against them."]
s=s.rstrip('\n')+'\nchecks:\n- date: 2026-12-31\n  kind: agent\n  model: "claude-opus-5-6"\n  ready: true\n  changes:\n'+''.join(textwrap.fill(x,100,initial_indent='  - ',subsequent_indent='    ',break_on_hyphens=False,break_long_words=False)+'\n' for x in ch)
open(p,'w').write(s)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/srirangarajan-2021.yaml paper/*.txt; git status --short; sed -n 1,110p claims/srirangarajan-2021.yaml; git diff claims/srirangarajan-2021.yaml | sed -n '/^@@/,$p' | tail -n +90; grep -nE 'rather|—' claims/srirangarajan-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/and it also fits the M1 and AIns bars/and it also fits the left M1 and AIns bars/' claims/srirangarajan-2021.yaml
python tools/claims_check.py claims/srirangarajan-2021.yaml paper/*.txt
git show HEAD:claims/srirangarajan-2021.yaml > $TMPDIR/old.yaml
python3 - <<E
import yaml
a=yaml.safe_load(open("$TMPDIR/old.yaml"));b=yaml.safe_load(open("claims/srirangarajan-2021.yaml"))
for x,y in zip(a['claims'],b['claims']):
    assert x['id']==y['id']
    d=[k for k in y if x.get(k)!=y[k]]
    if d: print(x['id'],d)
print(type(b['checks'][0]['date']),len(b['checks'][0]['changes']),all(isinstance(c,str) for c in b['checks'][0]['changes']))
E
sed -n '60,85p' claims/srirangarajan-2021.yaml; git diff --stat; awk 'length>112' claims/srirangarajan-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**The file is ready for an attempt (`ready: true`).** I corrected 11 criteria and the shared methods. No id, statement, quote, statistic or expected value needed changing.

**Checker:** `claims/srirangarajan-2021.yaml: 27 claims, 26 quotes, 37 statistical values, 0 problems`

I read the full text, the supplement and its images, the four code files on OSF and the preregistration. I opened no data files. I also recomputed the meta-analysis from the paper's Table 2.

## Changes
- **Opening comment:** The preregistration, which the first reader could not open, is in the OSF project. I added its subject exclusion rules, the slice timing interpolation and the code's pairwise tests. I also added which values in Table S2 support the effect size formula.
- **`fig3a-mpfc-effect-size`, `fig3b-single-band-responses`:** The main outcome contrast is now +$5 minus +$0 trials, as the Task section, Figure 3 legend and Table S2 say. The code's hits minus misses is a named variant. Through the shared methods, this also affects the MPFC in `order-effects` and the two low-pass filter claims.
- **`fig4-nacc-coefficient-not-lower`:** The Z maps now decide, as the Methods state. Raw coefficient maps are the variant.
- **`fig4-mean-and-sd-lower`, `fig4-tsnr-subcortical`, `figs4-downsampled-tsnr`, `fig4-residual-sd-larger`:**
  - The cited model could not test MB4 and MB8 separately, so they now use the code's pairwise form.
  - Their voxel-share rules are not in the paper, so outcomes are marked as resting on an assumption.
- **`fig1-nacc-single-vs-multi`:** Inverse variance weights and an unweighted t-test give the printed 2.39, 0.64 and 4.16, so those readings are closed.
- **`fig2-publication-bias`, `meta-brand-field-strength`, `meta-covariates`:** The printed Egger z values, the brand F and the sign of the voxel size t do not follow from Table 2. The criteria now say they are not targets.

Every main finding has a claim, and none comes from outside this paper.

## Still open
- **MPFC effect sizes:** Table S2 gives about 1.19 at MB1, not the printed 1.44. The printed values may come from the code's contrast or another formula.
- **Egger test:** None of the models I tried gives both printed z values.
- **`fig5-direct-effect`:** The text prints the total effect where the direct effect should be, so there is no value to match.
- **Method details:** The per-subject effect size formula, order coding, outlier and motion rules, TSNR volumes and detrending, and the NAcc mask cut are not fixed anywhere. Their readings are named in the file.
- **Figures 1 to 5:** Their images were not supplied, so nothing was checked against them.

## End of run

22 turns, 3 minutes, $1.55 at API prices, result: success.
