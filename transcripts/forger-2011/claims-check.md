# forger-2011 · claims-check · run 52172905800

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper docs claims; cat docs/protocol.md; for t in paper/*.txt; do wc $t; python tools/claims_check.py claims/forger-2011.yaml $t; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/forger-2011.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Forger, Paydarfar & Clay (2011), "Optimal Stimulus Shapes for Neuronal Excitation",
2	# PLoS Computational Biology. Dataset named by the registry: PhysioNet sgamp.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md (version pilot-20, Reader). The reader did not
6	# look at the dataset's data or files, only its title and description on the archive.
7	#
8	# Text read. The full text as served by PubMed Central (PMC3131391, open access JATS), in
9	# paper/10.1371-journal.pcbi.1002089.txt (main text, Methods, legends), and the supplement Text S1
10	# (paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc). No PDF was supplied. The images
11	# of Figures 2 to 7 were read from the journal's website for what the text does not give (axes,
12	# ranges); values read from them are approximate and are marked as read from the figure. Figures S1
13	# and S2 (TIF) were not seen. Equations 1, 3 and 4 are images missing from the text, as is the
14	# denominator in "d . s / was used in Figure 7".
15	#
16	# Code. The paper links none. It names Matlab's bvp4c and Mathematica for the calculus of variations
17	# and LabView for the stimulus.
18	#
19	# The data the paper used.
20	# - Preparation: squid giant axons, membrane potential and applied current. Species, sampling rate
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; for t in paper/*.txt; do wc $t; python tools/claims_check.py claims/forger-2011.yaml $t; done; grep -n '^#' docs/protocol.md; wc docs/protocol.md; git status --short|head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.1371-journal.pcbi.1002089.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.1371-journal.pcbi.1002089.txt | tail -c +28001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 docs/protocol.md | head -c 29000; echo; echo =====; grep -ln "^checks:" claims/*.yaml | head -4 | while read f; do grep -A25 "^checks:" $f; done
```

```
<persisted-output>
Output too large (30.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/37599c61-5bd4-4212-bf8b-9debbbc8418d/tool-results/buxf8y0ab.txt

Preview (first 2KB):
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
grep -A22 "^checks:" claims/abadchi-2020.yaml claims/bakker-2025.yaml claims/chen-2017.yaml | cut -c1-400; echo; which antiword catdoc libreoffice soffice; python - <<'E'
import re
b=open('paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc','rb').read()
for m in re.findall(rb'[\x09\x0a\x0d\x13-\x15\x20-\x7e\x80-\xff]{40,}',b): print(m.decode('cp1252','replace').replace('\r','\n'));print('--')
for m in re.findall(rb'(?:[\x09\x0a\x0d\x20-\x7e]\x00){30,}',b): print('U',m.decode('utf-16le').replace('\r','\n'))
E
cat .gitignore | head -20; sed -n 1,200p tools/claims_check.py | grep -n "checks"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; for g in 002 003 004 005 006 007; do curl -sL -m 60 -o g$g.png "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1002089.g$g"; done; for s in 001 002; do curl -sL -m 60 -o s$s.tif "https://journals.plos.org/ploscompbiol/article/file?type=supplementary&id=10.1371/journal.pcbi.1002089.s$s"; done; file *; pwd
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; python -c "
from PIL import Image
for s in ('s001','s002'): Image.open(s+'.tif').convert('RGB').save(s+'.png')
for g in ('g004','g005','g006'):
  i=Image.open(g+'.png').convert('RGB'); i.resize((i.width*2,i.height*2),3).save(g+'x.png')
"; ls
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g002.png"
}
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
g002.png
g003.png
g004.png
g005.png
g006.png
g007.png
s001.tif
s002.tif
Shell cwd was reset to
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g003.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g007.png"
}
```

Result: no output.

## Prompt

[Image: original 2009x1087, displayed at 2000x1082. Multiply coordinates by 1.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g004.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g005.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g006.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; which convert tiffinfo ffmpeg gm; python -c "import numpy" ; python -c "import scipy"; python -c "import tifffile"; python -c "import cv2"; ls /tmp/claude-1001/fig -la | head -3
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy
ModuleNotFoundError: No module named 'scipy'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import tifffile
ModuleNotFoundError: No module named 'tifffile'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import cv2
ModuleNotFoundError: No module named 'cv2'
total 980
drwxr-xr-x 2 runner runner   4096 Dec 27 21:42 .
drwx------ 7 runner runner   4096 Dec 27 21:42 ..
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; (python -m pip install -q --target $TMPDIR/lib numpy scipy pillow 2>&1 || uv pip install --target $TMPDIR/lib numpy scipy pillow) | tail -3
mkdir -p scr; cat > scr/hh.py <<'E'
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
phi=1.5
def rates(V,b2=80):
    f=lambda x: np.where(np.abs(x)<1e-6,10.0,x/(np.exp(.1*x)-1+1e-300))
    return (.1*phi*f(25-V),4*phi*np.exp(-V/18),.01*phi*f(10-V),.125*phi*np.exp(-V/b2),.07*phi*np.exp(-V/20),phi/(np.exp(.1*(30-V))+1))
def rhs(t,y,I,b2=80):
    V,m,n,h=y; am,bm,an,bn,ah,bh=rates(V,b2)
    return [I-120*m**3*h*(V-115)-36*n**4*(V+12)-.3*(V-10.613),am*(1-m)-bm*m,an*(1-n)-bn*n,ah*(1-h)-bh*h]
def rest(b2=80):
    s=solve_ivp(rhs,(0,400),[0,.053,.318,.596],args=(0,b2),rtol=1e-9,atol=1e-10,method='LSODA');return s.y[:,-1]
def pulse(A,T,b2=80):
    a=solve_ivp(rhs,(0,T),rest(b2),args=(A,b2),rtol=1e-9,atol=1e-10,method='LSODA').y[:,-1]
    p=solve_ivp(rhs,(0,40),a,args=(0,b2),rtol=1e-8,atol=1e-9,method='LSODA').y[0].max()
    return a,p
def thr(T,sgn):
    lo,hi=0,20
    for _ in range(40):
        mid=(lo+hi)/2
        if pulse(sgn*mid,T)[1]>60: hi=mid
        else: lo=mid
    return hi
if __name__=='__main__':
    print('rest',rest())
    for T,s in((4,1),(10,-1)):
        A=thr(T,s); print(T,s,'A',A,pulse(s*A,T)); print(' 2% over',pulse(s*A*1.02,T))
    a=[7.91,.1173,.3548,.5954]
    for h in(.5954,.5254,.52): 
        a[3]=h; print(h, solve_ivp(rhs,(0,40),a,args=(0,),rtol=1e-8,method='LSODA').y[0].max())
E
PYTHONPATH=$TMPDIR/lib python scr/hh.py
PYTHONPATH=$TMPDIR/lib python - <<'E'
from PIL import Image
import os
d=os.environ['TMPDIR']+'/fig/'
for s in('s001','s002'):
    i=Image.open(d+s+'.tif').convert('RGB');print(i.size);i.save(d+s+'.png')
i=Image.open(d+'g004.png').convert('RGB');i.crop((380,0,941,200)).resize((1683,600),3).save(d+'z4.png')
i=Image.open(d+'g003.png').convert('RGB');i.crop((1170,50,1450,430)).resize((1120,1520),3).save(d+'z3.png')
E
```

```
rest [0.00362067 0.05295509 0.3177324  0.59599412]
4 1 A 20 (array([-7.25197231,  0.02106494,  0.60296474,  0.23055092]), np.float64(0.6538345204861031))
 2% over (array([-7.15217029,  0.02131378,  0.60196605,  0.23145091]), np.float64(0.6536328590204037))
10 -1 A 3.697699862495938 (array([-4.65665745,  0.03010517,  0.25132486,  0.72361162]), np.float64(60.008320573554236))
 2% over (array([-4.79293039,  0.02960317,  0.249733  ,  0.72643666]), np.float64(99.37717373879704))
0.5954 100.01985430911192
0.5254 92.71593535412707
0.52 9.893330702827468
(981, 905)
(981, 905)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > scr/a.py <<'E'
from hh import *
import numpy as np
def full(A,T):
    r=solve_ivp(rhs,(0,T),rest(),args=(A,),rtol=1e-9,atol=1e-10,method='LSODA').y
    p=solve_ivp(rhs,(0,40),r[:,-1],args=(0,),rtol=1e-8,atol=1e-9,method='LSODA').y[0].max()
    return r[:,-1].round(4),max(p,r[0].max()).round(2)
for A in(1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.7,3): print('dep',A,*full(A,4))
for A in(-1.8,-2,-2.2,-2.5,-3,-3.5,-3.7,-4): print('hyp',A,*full(A,10))
for a in([7.2,.112,.3485,.5435],[-3,.035,.27,.68]): print(a,solve_ivp(rhs,(0,40),a,args=(0,),rtol=1e-8,method='LSODA').y[0].max())
E
PYTHONPATH=lib:scr python scr/a.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s001.png"
}
```

```
dep 1.7 [2.8968 0.0743 0.3423 0.5544] 2.97
dep 1.8 [3.1196 0.0762 0.3441 0.5514] 3.2
dep 1.9 [3.3559 0.0783 0.3459 0.5482] 3.43
dep 2 [3.6084 0.0805 0.3479 0.5449] 3.68
dep 2.1 [3.8807 0.083  0.3499 0.5415] 3.94
dep 2.2 [4.1775 0.0857 0.352  0.5379] 4.23
dep 2.3 [4.505  0.0888 0.3542 0.5341] 4.54
dep 2.4 [4.8719 0.0923 0.3566 0.53  ] 4.89
dep 2.5 [5.2899 0.0963 0.3591 0.5256] 5.29
dep 2.7 [6.3569 0.1069 0.3649 0.5157] 6.36
dep 3 [9.2302 0.136  0.3767 0.4953] 93.57
hyp -1.8 [-1.7554  0.0429  0.289   0.6538] 1.62
hyp -2 [-2.0085  0.0416  0.2854  0.6608] 1.87
hyp -2.2 [-2.2736  0.0403  0.2816  0.6679] 2.13
hyp -2.5 [-2.6943  0.0383  0.2759  0.6788] 2.58
hyp -3 [-3.4579  0.0349  0.2659  0.6972] 3.55
hyp -3.5 [-4.3011  0.0315  0.2555  0.7161] 5.35
hyp -3.7 [-4.6609  0.0301  0.2513  0.7237] 93.72
hyp -4 [-5.2249  0.0281  0.2448  0.7352] 101.81
[7.2, 0.112, 0.3485, 0.5435] 8.13024016347492
[... 2 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s002.png"
}
```

Result: no output.

**Agent**

The paper's printed end state doesn't come out of its model at the stated phi of 1.5. I'm checking whether another phi reproduces it.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > scr/b.py <<'E'
import hh, numpy as np
from hh import *
def full(A,T):
    r=solve_ivp(rhs,(0,T),R,args=(A,),rtol=1e-9,atol=1e-10,method='LSODA').y
    p=solve_ivp(rhs,(0,60),r[:,-1],args=(0,),rtol=1e-8,atol=1e-9,method='LSODA').y[0].max()
    return r[:,-1],max(p,r[0].max())
for ph in(1,1.1,1.25,1.5):
    hh.phi=ph; R=rest()
    for T,s in((4,1),(10,-1)):
        lo,hi=0,8
        for _ in range(35):
            mid=(lo+hi)/2
            if full(s*mid,T)[1]>50: hi=mid
            else: lo=mid
        for k in(1,1.01,1.03): print(ph,T,s*round(hi*k,4),full(s*hi*k,T)[0].round(4))
    for a in([7.91,.1173,.3548,.5954],[7.2,.112,.3485,.5435],[-3,.035,.27,.68]): print('  ',a,solve_ivp(rhs,(0,60),a,args=(0,),rtol=1e-8,method='LSODA').y[0].max().round(1))
E
PYTHONPATH=lib:scr python scr/b.py
cat > scr/bvp.py <<'E'
import hh, numpy as np
from hh import *
from scipy.integrate import solve_bvp
def F(x):  # state f without I, x (4,N)
    V,m,n,h=x; am,bm,an,bn,ah,bh=rates(V)
    return np.array([-120*m**3*h*(V-115)-36*n**4*(V+12)-.3*(V-10.613),am*(1-m)-bm*m,an*(1-n)-bn*n,ah*(1-h)-bh*h])
def ode(t,y):
    x=y[:4];l=y[4:];f=F(x);f0=f.copy();f0[0]+=l[0]/2   # I=lV/2 minimises I^2 - lV*I
    dl=np.empty_like(l)
    for i in range(4):
        e=1e-5;xp=x.copy();xm=x.copy();xp[i]+=e;xm[i]-=e
        dl[i]=-(l*(F(xp)-F(xm))/(2*e)).sum(0)
    return np.vstack([f0,dl])
def opt(end,T=20,guess=None):
    R=rest();t=np.linspace(0,T,201);best=None
    y=np.zeros((8,201));y[:4]=R[:,None]
    for s in np.linspace(.1,1,10):
        tgt=R+s*(np.array(end)-R)
        S=solve_bvp(ode,lambda a,b:np.r_[a[:4]-R,b[:4]-tgt],t,y,tol=1e-5,max_nodes=20000)
        if not S.success: return None
        t,y=S.x,S.y
    tt=np.linspace(0,T,4001);I=S.sol(tt)[4]/2
    return tt,I,np.trapezoid(I**2,tt)
def rep(name,end,A,Tp):
    r=opt(end)
    if r is None: print(name,'no conv');return
    t,I,E=r;P=A*A*Tp
    print(name,'E',round(E,3),'pulse',round(P,3),'RMS red same window %.1f own dur %.1f mean-square %.1f'%(100*(1-(E/P)**.5),100*(1-(E/20/(P/Tp))**.5),100*(1-E/P)),'I at',I[::400].round(2))
for ph in(1,1.5):
    hh.phi=ph;R=rest()
    def full(A,T):
        r=solve_ivp(rhs,(0,T),R,args=(A,),rtol=1e-9,atol=1e-10,method='LSODA').y
        p=solve_ivp(rhs,(0,60),r[:,-1],args=(0,),rtol=1e-8,atol=1e-9,method='LSODA').y[0].max()
        return r[:,-1],max(p,r[0].max())
    for T,s in((4,1),(10,-1)):
        lo,hi=0,8
        for _ in range(35):
            mid=(lo+hi)/2
            if full(s*mid,T)[1]>50: hi=mid
            else: lo=mid
        A=hi*1.005; rep(f'phi{ph} T{T} own end',full(s*A,T)[0],A,T)
        if s>0: rep(f'phi{ph} printed',[7.91,.1173,.3548,.5954],A,T); rep(f'phi{ph} h.5254',[7.91,.1173,.3548,.5254],A,T)
E
PYTHONPATH=lib:scr timeout 1200 python scr/bvp.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > scr/dig.py <<'E'
from PIL import Image
import numpy as np
im=np.array(Image.open('fig/g002.png').convert('RGB')).astype(int)
def tr(x0,x1,y0,y1,c):
    s=im[y0:y1,x0:x1];m=(s[...,0]>180)&(s[...,1]<120)&(s[...,2]<120) if c=='r' else (s[...,2]>180)&(s[...,0]<120)&(s[...,1]<120)
    return np.array([y0+np.nonzero(m[:,i])[0].mean() if m[:,i].any() else np.nan for i in range(x1-x0)])
for n,x0,x1,y0,y1,base,xs,T in(('B',1354,1670,355,430,408,(1612,1666),4),('C',1355,1630,945,1025,956,(1486,1619),10)):
    r=tr(x0,x1,y0,y1,'r')-base; r=np.nan_to_num(r)
    b=tr(xs[0]+5,xs[1]-5,y0,y1,'b')-base; A=np.nanmedian(b)
    E=(r**2).sum();P=A*A*(xs[1]-xs[0]);print(n,'A',A,'peak',r.min(),r.max(),'RMS red',1-(E/P)**.5,'MS red',1-E/P)
im=np.array(Image.open('fig/g005.png').convert('RGB')).astype(int)
s=im[50:240,106:766]
bl=(s[...,2]>200)&(s[...,0]<90);gr=(s[...,1]>100)&(s[...,0]<120)&(s[...,2]<80)
def t(m): return np.array([50+np.nonzero(m[:,i])[0].mean() if m[:,i].any() else np.nan for i in range(m.shape[1])])
B=(149-t(bl))/77.5;G=(149-t(gr))/77.5
b,g=np.nanmean(B**2),np.nanmean(G**2);print('5A',np.nanmax(B),np.nanmin(G),'RMS red',1-(b/g)**.5,'MS',1-b/g,'nan',np.isnan(B).sum(),np.isnan(G).sum())
E
PYTHONPATH=lib python scr/dig.py
```

```
1 4 2.5311 [7.5112 0.1137 0.3535 0.5372]
1 4 2.5564 [7.7132 0.1155 0.3542 0.5361]
1 4 2.607 [8.1473 0.1195 0.3555 0.5339]
1 10 -2.8193 [-3.4712  0.0348  0.2713  0.6804]
1 10 -2.8475 [-3.5167  0.0346  0.2708  0.6812]
1 10 -2.9039 [-3.6083  0.0342  0.2698  0.6829]
   [7.91, 0.1173, 0.3548, 0.5954] 102.6
   [7.2, 0.112, 0.3485, 0.5435] 98.6
   [-3, 0.035, 0.27, 0.68] 101.8
1.1 4 2.6152 [7.8072 0.1175 0.3578 0.5296]
1.1 4 2.6414 [8.0407 0.1197 0.3586 0.5284]
1.1 4 2.6937 [8.5499 0.1244 0.3601 0.5257]
1.1 10 -2.9829 [-3.6528  0.034   0.2675  0.6885]
1.1 10 -3.0127 [-3.702   0.0338  0.267   0.6894]
1.1 10 -3.0724 [-3.801   0.0334  0.2659  0.6914]
   [7.91, 0.1173, 0.3548, 0.5954] 102.1
   [7.2, 0.112, 0.3485, 0.5435] 96.8
   [-3, 0.035, 0.27, 0.68] 5.1
1.25 4 2.7483 [8.2544 0.1234 0.3644 0.5178]
1.25 4 2.7758 [8.5468 0.1263 0.3654 0.5161]
[... 25 more lines not kept]
```

```
B A -42.0 peak -42.0 11.0 RMS red 0.22389602141754705 MS red 0.3976626144284875
C A 45.5 peak 0.0 55.0 RMS red 0.101802653484529 MS red 0.193241526712567
5A 1.0 -0.9935483870967742 RMS red 0.09626828100969986 MS 0.18326898009083714 nan 0 21
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/c.py <<'E'
import hh
from hh import *
hh.phi=1;R=rest()
f=lambda A:solve_ivp(rhs,(0,4),R,args=(A,),rtol=1e-9,atol=1e-10,method='LSODA').y[:,-1]
A=brentq(lambda a:f(a)[0]-7.91,2.3,2.8);print(A,f(A))
hh.phi=1.5;A=brentq(lambda a:f(a)[0]-7.91,2.3,3.2);print(A,f(A))
E
PYTHONPATH=$TMPDIR/lib:$TMPDIR/scr python $TMPDIR/scr/c.py
cat > $TMPDIR/scr/edit.py <<'E'
import re
p='claims/forger-2011.yaml'; s=open(p).read()
def r(a,b):
    global s
    pat=re.compile(r'\s+'.join(map(re.escape,a.split())))
    assert len(pat.findall(s))==1,(len(pat.findall(s)),a)
    s=pat.sub(lambda m:b,s)
r("Figures S1\n# and S2 (TIF) were not seen.","Figures S1\n# and S2 (TIF) were not seen by the reader; the checker read them.")
r("# Neither enters a criterion except the trial length in fig3b-twenty-one-spikes.",
"""# - Number of axons in Figure 4: seven (legend), but eight traces can be told apart in the image.
# - Length of the optimal stimulus: 20 msec (Results; Methods), but the stimulus applied in Figure 3C is
#   drawn about 35 msec long (read from the figure).
# - Temperature parameter and end state of the model: see the model readings below.
# The rates do not enter a criterion.
#
# Model readings. The claims on the model call them "the model readings". The author runs each.
# - phi: (P1) 1.5, as stated (Methods, Hodgkin & Huxley model); (P2) 1. The end state printed for the 4
#   msec pulse (Methods, Calculus of variations: V 7.91 mV, m 0.1173, n 0.3548) is what the equations
#   give with phi 1 (a pulse of about 2.58 uA/cm2), and not with 1.5, where n is 0.369 at that V.
# - End state for the depolarizing pulse: (E1) as printed, with h 0.5954; (E2) the model's own state at
#   the end of a slightly suprathreshold 4 msec pulse. The printed h is almost the resting value
#   (0.5960), while Figure 2A draws it well below rest, and the equations give 0.535 with phi 1 at the
#   printed V, m and n. The printed h is probably a misprint. E2 is the better supported.""")
r("Figure 3C cuts the\n#   stimulus near the upstroke, and the average peaks about 3 msec before the peak voltage in Figure\n#   3B but about 2 msec before time 0 in Figure 4, which suggests W2 for Figures 4 to 7.",
"The\n#   average peaks about 3 msec before the peak voltage in Figure 3B, but about 2 msec before the end\n#   of the applied stimulus in Figure 3C and before time 0 in Figure 4 (read from the figures), which\n#   suggests W2 for Figures 3C and 4 to 7.")
# 2b rms
r("The model of Methods, Hodgkin & Huxley model (phi 1.5, the stated rates and Nernst potentials;","The model of Methods, Hodgkin & Huxley model (the stated rates and Nernst\n    potentials;")
r("is minimized from the resting state to V 7.91 mV, m 0.1173, n 0.3548, h 0.5954 (Methods, Calculus of variations) by",
"is minimized from the resting state to the state at the end of the\n    pulse (Methods, Calculus of variations), by")
r("The readings are (a) both over the same 20 msec, and (b) each over its own duration, 20 and 4 msec. Reproduced when the reduction is within tolerance under either.",
"""The readings
    are (a) both over the same 20 msec, and (b) each over its own duration, 20 and 4 msec. The model
    readings of phi (P1, P2) and of the end state (E1, E2) in the opening comment apply as well.
    Reproduced when the reduction is within tolerance under any combination. The reduction in mean
    squared current over the same 20 msec is reported as a variant and does not decide, because the
    paper says RMS; the traces drawn in Figure 2B give about 22% as RMS and about 40% as mean square
    (read from the figure).""")
r("From the optimized stimulus of fig2b-depolarizing-rms. Reproduced","From the optimized stimulus of fig2b-depolarizing-rms, under its model readings. Reproduced")
r("the membrane potential goes above and then below rest before the final depolarization.","the membrane potential goes above and then below rest before the final depolarization, under any of\n    the model readings.")
r("Reproduced when the reduction is within tolerance under either.\n- id: figs1",
"""The model
    readings of phi (P1, P2) apply as well. Reproduced when the reduction is within tolerance under any
    combination. The reduction in mean squared current is reported as a variant and does not decide; the
    traces drawn in Figure 2C give about 10% as RMS over the same window and about 19% as mean square
    (read from the figure).
- id: figs1""")
r("the readings are (a) the same end state and (b) that of Figure 2.","the\n    readings are (a) the same end state and (b) that of Figure 2 (fig2b-depolarizing-rms and\n    fig2c-rebound-rms). The model readings of phi (P1, P2) apply.")
r("Reproduced when the cosine is at least 0.6 for both values of E_syn, partially reproduced for one.","Reproduced when the cosine is at least 0.6 for both values of E_syn under any of these\n    readings, partially reproduced for one.")
# 3c
r("Reproduced when the trial in the example axon has a spike (peak above 0 mV) during the stimulus or directly after it.",
"Reproduced when the\n    trial in the example axon has a spike (peak above 0 mV) during the stimulus or directly after it, or\n    the trials of every axon with such a stimulus do if the example cannot be identified.")
r("How close in amplitude the applied stimulus was to the average is not stated and is reported.",
"How close in amplitude and length the applied stimulus was to\n    the average is not stated and is reported; Figure 3C draws it about 35 msec long.")
r("is then equal to that of the optimal stimulus. This is checked","is then equal to\n    that of the optimal stimulus. The optimal stimulus is taken as (a) its last 20 msec (Results) or (b)\n    all of the applied stimulus, drawn about 35 msec long in Figure 3C. This is checked")
r("in the example axon; not reproduced when any does.","in the\n    example axon, or in every axon with both stimuli if the example cannot be identified; not reproduced\n    when any does.")
# seven
r("The results of Figure 3B to 3D, a consistent average stimulus, a spike evoked by it but not by rectangular pulses of the same RMS current, and an index above 2 SD before spikes, were confirmed in all seven axons tested.",
"The results of Figure 3B to 3D, an average stimulus before the spikes, a spike evoked by it but\n    not by rectangular pulses of the same RMS current, and a near-Gaussian similarity index that is above\n    2 SD before spikes, were confirmed in all seven axons tested.")
r("- fig3c-rectangular-pulses-fail\n  - fig3d-spikes-above-2sd","- fig3c-rectangular-pulses-fail\n  - fig3d-index-gaussian\n  - fig3d-spikes-above-2sd")
r("the tests of the three claims it depends on.","the tests of the four claims it depends\n    on. The average of Figure 3B has no test of its own in the paper; it enters through these, and its\n    shape is tested in fig4-two-phases.")
# 5
r("which the author shows with two step sizes.","which the author shows with two step sizes. The model\n    readings (P1, P2, E1, E2) in the opening comment apply.")
r("Reproduced when two distinct minima are found and the reduction is within tolerance; partially","Reproduced when two distinct minima are found and the\n    reduction is within tolerance under any of them; partially")
r("computed from the equations in the paper, against the average of the example axon,","computed from the equations in the paper\n    under the model readings, against the average of the example axon under the shared readings,")
r("The initial values for this model are only said","The model readings of phi and,\n    for the starting point, E2 apply. The initial values for this model are only said")
r("as high as or higher than with the original model; partially","as high as or higher than with the original model, which the paper says it\n    slightly improves on (Discussion, paragraph 1); partially")
# 7a
r("The measure is the mean current from 10 to 5 msec before the spike.",
"The paper\n    gives no measure. The readings are (i) the mean current from 10 to 5 msec before the spike, and (ii)\n    the current at the time in that interval when the two signals differ most, as the legend calls them\n    particularly different there.")
r("below the baseline in more than half of the axons with both conditions. Partially","below the baseline, under any combination of readings, in more than half of\n    the axons with both conditions. Partially")
r("and then falls to its minimum (read from the figure), so","and then falls to its minimum, so that its mean over\n    the interval is below that level (read from the figure), so")
r("Noise segments before spikes correlate well with the average stimulus of their own PSC duration and poorly with that of the other duration.",
"Noise segments before spikes with short PSCs correlate well with the short PSC average stimulus\n    and poorly with the long PSC one. Figure 7B shows the same order for spikes with long PSCs, higher\n    correlations with their own average than with the other.")
r("and that with long PSCs is mainly inhibitory.","and that with long PSCs is mainly\n    inhibitory, with a less prominent sinusoidal fluctuation.")
r("Reproduced when both hold in more than half of the axons with the condition, partially reproduced when one does.",
"The size of the\n    fluctuation in the long average, its largest rise from a minimum to the next maximum before the final\n    minimum, is reported against that in the short one and does not decide. Reproduced when both hold in\n    more than half of the axons with the condition, partially reproduced when one does.")
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, Text S1, and the images of Figures 2 to 7, S1 and S2 from the journal's
    website. The model's pulse responses were computed from the equations in the paper to check its
    printed values. The dataset was not looked at.
  - Opening comment, fig2b-depolarizing-rms, fig2b-oscillatory-component, fig2c-rebound-rms,
    figs1-endogenous-similar, fig5a-two-minima-rms, fig5b-model-matches-noise and
    fig5c-revised-model-matches, the criteria allowed only phi 1.5. The printed end state (V, m, n)
    follows from the equations with phi 1 and not with 1.5, so phi 1 is added as a reading.
  - fig2b-depolarizing-rms, the criterion fixed the end state at the printed h of 0.5954, which
    contradicts Figure 2A and the paper's equations (0.535). The model's own state at the end of the
    pulse is added as a reading.
  - fig2b-depolarizing-rms and fig2c-rebound-rms, the reduction in mean squared current is added as a
    variant that does not decide, because the traces in Figure 2 give the paper's 40% as mean square
    and about 22% as RMS.
  - Opening comment, the text said Figure 3C cuts the stimulus near the upstroke; the figure draws its
    end at the peak of the evoked spike. The argument for W2 now rests on the time of the maximum.
  - Opening comment, two disagreements within the paper added, eight traces in Figure 4 against seven
    axons in its legend, and a stimulus about 35 msec long in Figure 3C against 20 msec in the text.
  - fig3c-optimal-elicits-spike and fig3c-rectangular-pulses-fail, no rule was given for when the example
    axon cannot be identified; every axon with the stimuli must then pass, as in fig3d-spikes-above-2sd.
  - fig3c-rectangular-pulses-fail, the part of the optimal stimulus that sets the RMS is open (20 msec or
    all that was applied); both are now readings.
  - seven-axons-confirmed, the paper confirms all of Figure 3B to 3D, which includes the Gaussian
    histogram; it is added to the statement, depends_on and criterion. The word "consistent" is removed
    from the statement because the paper does not say it.
  - fig5c-revised-model-matches, the comparison with the original model had no source; the Discussion is
    now cited.
  - fig7a-short-excite-long-inhibit, the mean over the interval was the only measure and is not in the
    paper, and the paper's own Figure 7A would fail it against the early level. The current at the time
    of the largest difference is added as a reading, from the legend.
  - fig7b-correlations, the statement gave the text's conclusion on short PSC spikes to long PSC spikes
    too; the text draws none for them, so the statement now says that part is what Figure 7B shows.
  - fig7c-high-ph-shapes, the statement left out the less prominent fluctuation of the long PSC signal;
    added, and reported without deciding, as the paper gives no measure.
  - Open, fig2b-depolarizing-rms and fig2c-rebound-rms, whether the paper's percentages are of RMS or of
    mean squared current; a question for the paper's authors.
  - Open, which phi the paper used for Figures 2, 5, S1 and S2; a question for the paper's authors.
  - Open, fig5a-two-minima-rms, the legend says both curves are scaled to the maximum of the blue one, but
    the green one reaches almost exactly -1, as if scaled to itself, so the figure cannot confirm the 38%.
  - Open, the paper gives no threshold for "close", "similar", "approximately the same", "a few msec" or
    "apparent", and no number of axons for Figures 6 and 7. The cosine of 0.6, the ranges read from the
    figures and the rule of more than half of the axons are the reader's choices, named as such.
'''
open(p,'w').write(s)
E
python $TMPDIR/scr/edit.py && python tools/claims_check.py claims/forger-2011.yaml paper/10.1371-journal.pcbi.1002089.txt; awk 'length>112{print FILENAME": "FNR": "length}' claims/forger-2011.yaml; grep -nP '—|\brather\b' claims/forger-2011.yaml; git status --short | grep -v '^??'; git diff claims | grep '^[-+]' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/scr/wrap.py <<'E'
import re,textwrap,yaml
p='claims/forger-2011.yaml'; s=open(p).read(); before=yaml.safe_load(s)
L=s.split('\n'); out=[];i=0
while i<len(L):
    if re.match(r'  (statement|criterion): \S',L[i]):
        j=i+1
        while j<len(L) and L[j].startswith('    '): j+=1
        out+=textwrap.wrap(' '.join(x.strip() for x in L[i:j]),104,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
        i=j
    else: out.append(L[i]); i+=1
s='\n'.join(out)
assert yaml.safe_load(s)==before
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("where n is 0.369 at that V","where n is 0.372 at that V")
r("# The rates do not enter a criterion.","# The Poisson rates do not enter a criterion; the trial length enters fig3b-twenty-one-spikes only.")
r("give the paper's 40% as mean square\n    and about 22% as RMS.","give 40% (B) and\n    19% (C) as mean square, near the paper's 40% and 22%, but only 22% and 10% as RMS.")
def para(start,end):
    global s
    a=s.index(start);b=s.index(end)
    t=' '.join(x.lstrip('# ').strip() for x in s[a:b].strip().split('\n'))
    lead='# - ' if start.startswith('# - ') else '# '
    t=t[2:] if t.startswith('- ') else t
    s=s[:a]+'\n'.join(textwrap.wrap(t,102,initial_indent=lead,subsequent_indent='#   ' if lead=='# - ' else '# ',break_on_hyphens=False))+'\n'+s[b:]
para("# Text read. The full","#\n# Code. The paper")
para("# - End of the 20 msec window","# - Trials entering one")
open(p,'w').write(s)
E
python $TMPDIR/scr/wrap.py && python tools/claims_check.py claims/forger-2011.yaml paper/10.1371-journal.pcbi.1002089.txt; awk 'length>108' claims/forger-2011.yaml; sed -n 1,85p claims/forger-2011.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/forger-2011.yaml: 24 claims, 24 quotes, 0 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). Only `claims/forger-2011.yaml` changed, and no claim ids changed. I read the text, Text S1 and Figures 2 to 7, S1 and S2 from the journal's site. I also ran the paper's model equations to check its printed values. I did not look at the dataset.

**Changes, by claim**
- **All seven model claims** (`fig2b-depolarizing-rms`, `fig2b-oscillatory-component`, `fig2c-rebound-rms`, `figs1-endogenous-similar`, `fig5a`, `fig5b`, `fig5c`): phi = 1 is added as a reading beside the stated 1.5. The printed end state (V, m, n) follows from the equations with phi = 1, not 1.5.
- **`fig2b-depolarizing-rms`**: the criterion fixed h at the printed 0.5954, probably a misprint. The equations give 0.535, and Figure 2A also draws h well below rest. The model's own end state is added as a reading.
- **`fig2b-depolarizing-rms`, `fig2c-rebound-rms`**: mean squared current is added as a variant that does not decide the outcome (see the first open item).
- **`fig3c` (both claims)**: there is now a rule for when the example axon cannot be identified. The same-RMS check now has two readings, the last 20 msec or the whole applied stimulus.
- **`seven-axons-confirmed`**: the Gaussian histogram is added, since the paper confirms all of Figure 3B to 3D. The unsupported word "consistent" is removed.
- **`fig5c-revised-model-matches`**: the comparison with the original model now cites the Discussion.
- **`fig7a-short-excite-long-inhibit`**: the only measure, a mean over 5 to 10 msec, is not in the paper, and the paper's own figure would fail it against the early-level baseline. A second reading, based on the legend, is added.
- **`fig7b-correlations`**: the statement no longer credits the text with a conclusion about long-PSC spikes that only the figure shows.
- **`fig7c-high-ph-shapes`**: the omitted weaker fluctuation in the long-PSC signal is added.
- **Opening comment**: the description of where Figure 3C cuts the stimulus is corrected. Two disagreements within the paper are added: eight traces in Figure 4 for seven axons, and a stimulus about 35 msec long in Figure 3C against 20 msec in the text.

Each main finding has a claim, and every claim comes from this paper.

**Still open**
- **RMS or mean square:** it is unclear which the paper's percentages describe. This is a question for the paper's authors.

| Traces | Paper says | As RMS | As mean square |
|---|---|---|---|
| Figure 2B | 40% | about 22% | about 40% |
| Figure 2C | 22% | about 10% | about 19% |

- **Phi:** which value was used for Figures 2, 5, S1 and S2 is also a question for the authors.
- **The 38% in Figure 5A:** the figure cannot confirm it, because the green curve looks scaled to itself, against the legend.
- **Thresholds:** the paper gives none for "close", "similar" or "a few msec", and no axon counts for Figures 6 and 7. The file's values for these are the first reader's choices and are named as such.

## End of run

29 turns, 4 minutes, $1.51 at API prices, result: success.
