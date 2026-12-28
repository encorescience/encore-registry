# forger-2011 · author · run 52176529906

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper entries claims attempts targets* tools docs docs/archives | head -100
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/physionet.md
```

```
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

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 504 more lines not kept]
```

```
<persisted-output>
Output too large (51.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19bf4905-fc61-4e2a-b4de-1b0f01ca6c05/tool-results/btfgyso5w.txt

Preview (first 2KB):
Sun Dec 27 22:23:24 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/forger-2011.yaml; ls -la paper; grep -rl sgamp --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

```
<persisted-output>
Output too large (41.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19bf4905-fc61-4e2a-b4de-1b0f01ca6c05/tool-results/b740pz9vi.txt

Preview (first 2KB):
# Claims for Forger, Paydarfar & Clay (2011), "Optimal Stimulus Shapes for Neuronal Excitation",
# PLoS Computational Biology. Dataset named by the registry: PhysioNet sgamp.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md (version pilot-20, Reader). The reader did not
# look at the dataset's data or files, only its title and description on the archive.
#
# Text read. The full text as served by PubMed Central (PMC3131391, open access JATS), in
# paper/10.1371-journal.pcbi.1002089.txt (main text, Methods, legends), and the supplement Text S1
# (paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc). No PDF was supplied. The images of
# Figures 2 to 7 were read from the journal's website for what the text does not give (axes, ranges);
# values read from them are approximate and are marked as read from the figure. Figures S1 and S2
# (TIF) were not seen by the reader; the checker read them. Equations 1, 3 and 4 are images missing
# from the text, as is the denominator in "d . s / was used in Figure 7".
#
# Code. The paper links none. It names Matlab's bvp4c and Mathematica for the calculus of variations
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/forger-2011.yaml",
 "allow_large": true
}
```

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
10	# (paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc). No PDF was supplied. The images of
11	# Figures 2 to 7 were read from the journal's website for what the text does not give (axes, ranges);
12	# values read from them are approximate and are marked as read from the figure. Figures S1 and S2
13	# (TIF) were not seen by the reader; the checker read them. Equations 1, 3 and 4 are images missing
14	# from the text, as is the denominator in "d . s / was used in Figure 7".
15	#
16	# Code. The paper links none. It names Matlab's bvp4c and Mathematica for the calculus of variations
17	# and LabView for the stimulus.
18	#
19	# The data the paper used.
20	# - Preparation: squid giant axons, membrane potential and applied current. Species, sampling rate
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper questions/* papers | head -40; ls entries claims attempts targets tools schemas; cat paper/10.1371-journal.pcbi.1002089.txt; cat papers/datasets/forger-2011.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/physionet.json'))
s=json.dumps(d)
def f(o):
    if isinstance(o,dict):
        if 'sgamp' in json.dumps(o.get('id',o.get('identifier',''))): return o
        for v in o.values():
            r=f(v)
            if r: return r
    if isinstance(o,list):
        for v in o:
            r=f(v)
            if r: return r
r=f(d)
t=json.dumps(r,indent=1); print(len(t)); 
for k,v in r.items():
    if k!='files': print(k,':',str(v)[:3000])
for k in r:
    if isinstance(r[k],list) and len(r[k])>20:
        print(k,len(r[k]))
        for x in r[k]: print(list(x.values()) if isinstance(x,dict) else x)
E
curl -sL https://physionet.org/files/sgamp/1.0.0/ | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; cat entries/fouke-2025/README.md; python3 -c "
import json;d=json.load(open('entries/fouke-2025/'+__import__('os').popen('ls entries/fouke-2025 | grep ipynb | head -1').read().strip()))
for c in d['cells'][:9]: print('---',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:3000])
print(d['metadata'],d['nbformat_minor'])"
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/19bf4905-fc61-4e2a-b4de-1b0f01ca6c05/tool-results/bgw3xdraz.txt

Preview (first 2KB):
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; sed -n 1,400p paper/10.1371-journal.pcbi.1002089.txt | cut -c1-6000 | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,400p paper/10.1371-journal.pcbi.1002089.txt | cut -c1-6000 | tail -c +24001 | head -c 24000; ls papers/author-notes papers/datasets | head -5; cat papers/datasets/forger-2011.yaml; file paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
U=https://physionet.org/files/sgamp/1.0.0; mkdir -p $TMPDIR/d; cd $TMPDIR/d; for f in Irms.txt RECORDS Recording-Info.ods raw/a1t01.hea raw/a1t02.hea; do curl -sL -o $(basename $f) $U/$f; done; cat Irms.txt; tr '\n' ' ' < RECORDS; cat *.hea; curl -sL https://physionet.org/content/sgamp/1.0.0/ | python3 -c "
import sys,re,html
s=sys.stdin.read(); s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S); s=html.unescape(re.sub(r'<[^>]+>',' ',s)); print(re.sub(r'\s*\n\s*','\n',s)[:6000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/d; curl -sL https://physionet.org/content/sgamp/1.0.0/ | python3 -c "
import sys,re,html
s=sys.stdin.read(); s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S); s=html.unescape(re.sub(r'<[^>]+>',' ',s)); s=re.sub(r'\s*\n\s*','\n',s); i=s.find('Data Desciption'); print(s[i:i+5000])"
python3 -I - <<'E'
import zipfile,re
import xml.etree.ElementTree as ET
z=zipfile.ZipFile('Recording-Info.ods'); r=ET.fromstring(z.read('content.xml'))
T='{urn:oasis:names:tc:opendocument:xmlns:table:1.0}'
for t in r.iter(T+'table'):
    print('##',t.get(T+'name'))
    for row in t.iter(T+'table-row'):
        o=[]
        for c in row:
            n=int(c.get(T+'number-columns-repeated','1')); x=' '.join(''.join(p.itertext()) for p in c)
            o+= [x]*(n if n<30 else 1)
        if any(o): print('|'.join(o).rstrip('|'))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; strings -n 3 "$OLDPWD/paper/"*.doc | head -60; which antiword catdoc soffice; nproc; free -g|head -2; python3 -V; pip list 2>/dev/null | grep -i -E "numpy|scipy|wfdb|pandas|matplotlib|uv"
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q numpy scipy wfdb pandas matplotlib requests nbformat pyyaml jsonschema odfpy 2>&1 | tail -3
cat > survey.py <<'E'
import json,requests,hashlib,time,os,re,io
import numpy as np
from concurrent.futures import ThreadPoolExecutor
R=''
def find(o):
    if isinstance(o,dict):
        if o.get('id')=='sgamp': return o
        o=list(o.values())
    if isinstance(o,list):
        for v in o:
            r=find(v)
            if r: return r
fl=find(json.load(open(R+'targets/physionet.json')))['files']
print(fl[0])
U='https://physionet.org/files/sgamp/1.0.0/'
os.makedirs('dec',exist_ok=True)
def rd(f):
    p=f['path'] if isinstance(f,dict) else f[0]; sh=f['sha256'] if isinstance(f,dict) else f[2]
    for k in range(5):
        r=requests.get(U+p,timeout=120)
        if r.ok: break
        time.sleep(2)
    assert hashlib.sha256(r.content).hexdigest()==sh,p
    return p,r.content
P={}
t=time.time()
def one(n):
    h=rd(D['raw/'+n+'.hea'])[1].decode(); d=rd(D['raw/'+n+'.dat'])[1]
    x=np.frombuffer(d,'<i2').reshape(-1,2)
    g=re.findall(r'16 ([\d.]+)\((-?\d+)\)/(\S+)',h)
    fs=int(h.split()[2])
    y=[(x[:,i]-float(g[i][1]))/float(g[i][0]) for i in range(2)]
    q=len(x)//10*10
    y2=np.stack([a[:q].reshape(-1,10).mean(1) for a in y]).astype('f4')
    np.save(f'dec/{n}.npy',y2)
    return n,fs,len(x),h,y[0].min(),y[0].max(),y[1].min(),y[1].max(),hashlib.md5(d).hexdigest()
D={(f['path'] if isinstance(f,dict) else f[0]):f for f in fl}
names=sorted(p[4:-4] for p in D if p.endswith('.hea'))
print(len(names))
with ThreadPoolExecutor(6) as ex: res=list(ex.map(one,names))
import pickle; pickle.dump(res,open('res.pkl','wb'))
print(time.time()-t)
from collections import Counter
print(Counter(r[1] for r in res), 'dupmd5',[k for k,v in Counter(r[8] for r in res).items() if v>1])
for r in res: print(r[0],r[2]/r[1],'V*100: %.1f %.1f  I*5: %.2f %.2f'%(r[4]*100,r[5]*100,r[6]*5,r[7]*5), set(re.findall(r'\)/(\S+)',r[3])))
E
python survey.py
```

```
Sun Dec 27 22:24:03 UTC 2026
{'path': 'Irms.txt', 'size': 2705, 'sha256': '61ed4c20c0f12794a49c560c271467d0c8ad566350add2371e484ad084d233ba'}
170
46.22401309013367
Counter({125000: 170}) dupmd5 []
a1t01 12.574408 V*100: -58.4 44.4  I*5: -1.72 2.02 {'V'}
a1t02 12.574408 V*100: -58.3 43.5  I*5: -1.72 2.01 {'V'}
a1t03 12.621008 V*100: -57.8 44.1  I*5: -1.72 2.03 {'V'}
a1t04 12.621008 V*100: -50.3 45.0  I*5: -1.72 2.01 {'V'}
a1t05 11.611328 V*100: -50.8 42.9  I*5: -1.71 2.01 {'V'}
a1t06 12.489048 V*100: -51.1 39.9  I*5: -1.72 2.02 {'V'}
a1t07 12.547408 V*100: -51.5 33.1  I*5: -3.42 4.00 {'V'}
a1t08 12.500008 V*100: -51.4 32.2  I*5: -6.83 7.99 {'V'}
a1t09 12.510136 V*100: -51.7 29.2  I*5: -6.82 7.98 {'V'}
a1t10 10.621528 V*100: -42.2 -39.4  I*5: -6.85 7.98 {'V'}
a1t11 12.523392 V*100: -56.2 37.1  I*5: -0.86 1.03 {'V'}
a1t12 12.516832 V*100: -56.0 37.3  I*5: -0.85 1.03 {'V'}
a1t13 12.516824 V*100: -57.4 40.6  I*5: -0.85 1.03 {'V'}
a1t14 12.50288 V*100: -52.2 33.1  I*5: -0.89 1.03 {'V'}
a1t15 12.506992 V*100: -57.6 39.7  I*5: -0.85 1.03 {'V'}
[... 156 more lines not kept]
```

**Agent**

Everything loads in 46 s with checksums matching. Next I'll characterise each trial: when the stimulus is on, spikes, RMS, mean, PSC decay, repeated noise, and pulse shapes.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s2.py <<'E'
import numpy as np,glob,os
from scipy.signal import find_peaks
fs=12500
info={}
irms={l.split()[0]:l.split()[1] for l in open('d/Irms.txt')}
def load(n):
    y=np.load(f'dec/{n}.npy'); return y[0]*100,y[1]*5
def spikes(v):
    p,_=find_peaks(v,height=0,distance=int(.003*fs),prominence=30); return p
def on(i):
    # moving sd in 20ms
    w=250; m=len(i)//w; s=i[:m*w].reshape(m,w).std(1); thr=max(.03*0+0.25*np.median(s[s>0.02]) if (s>0.02).any() else .02,.012)
    k=np.flatnonzero(s>thr); return k[0]*w,(k[-1]+1)*w
def acdecay(x):
    x=x-x.mean(); n=len(x); f=np.fft.rfft(x,2*n); a=np.fft.irfft(abs(f)**2)[:1500]; a/=a[0]
    r=lambda q: np.flatnonzero(a<q)[0]/fs*1e3 if (a<q).any() else np.nan
    return r(np.exp(-1)),r(.1)
sig={}
if __name__=='__main__':
  for f in sorted(glob.glob('dec/*.npy')):
    n=os.path.basename(f)[:-4]; v,i=load(n); a,b=on(i); off=np.r_[i[:max(a-125,0)],i[b+125:]]
    o=np.median(off) if len(off)>200 else np.nan
    s=spikes(v); x=i[a:b]-(o if o==o else 0)
    k=f'{n[1]}.{n[3:]}'; sig[n]=(i,a,b)
    print(n,irms[k],'on %.2f-%.2f of %.2f'%(a/fs,b/fs,len(i)/fs),'off %.3f mean %.3f rms %.3f sd %.3f'%(o,x.mean(),np.sqrt((x**2).mean()),x.std()),'ac1/e %.2f .1 %.2f'%acdecay(x),'skew %.2f'%(((x-x.mean())**3).mean()/x.std()**3),'nsp',len(s),'in',((s>=a)&(s<=b+125)).sum(),'rate %.2f'%(((s>=a)&(s<=b+125)).sum()/((b-a)/fs)),'Vrest %.1f'%np.median(v[:max(a,100)]))
E
python s2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s3.py <<'E'
import re
from s2 import *
for n in 'a1t18 a1t22 a2t11 a3t03 a4t13 a4t15 a6t12'.split():
    v,i=load(n); o=np.median(i); on_=(i-o)>.3
    d=np.diff(np.r_[0,on_.astype(int),0]); st=np.flatnonzero(d==1); en=np.flatnonzero(d==-1)
    s=spikes(v); print(n,'n pulses',len(st),'spikes',len(s))
    for a,b in list(zip(st,en))[:12]: print('  t %.3f dur %.2f ms amp %.2f'%(a/fs,(b-a)/fs*1e3,i[a:b].mean()-o),'spikes after',[round((q-a)/fs*1e3,1) for q in s if a<=q<a+500])
    print('  negative current min',(i-o).min())
E
python s3.py
```

```
a1t01 0.43470 on 1.06-11.58 of 12.57 off 0.010 mean -0.001 rms 0.434 sd 0.434 ac1/e 1.28 .1 2.56 skew 0.02 nsp 866 in 675 rate 64.16 Vrest -44.1
a1t02 0.43450 on 1.04-11.56 of 12.57 off 0.010 mean -0.001 rms 0.433 sd 0.433 ac1/e 1.28 .1 2.56 skew 0.02 nsp 733 in 551 rate 52.38 Vrest -43.4
a1t03 0.43435 on 1.06-11.58 of 12.62 off 0.011 mean -0.001 rms 0.434 sd 0.434 ac1/e 1.28 .1 2.56 skew 0.02 nsp 789 in 599 rate 56.94 Vrest -43.8
a1t04 0.43395 on 1.08-11.62 of 12.62 off 0.010 mean -0.001 rms 0.433 sd 0.433 ac1/e 1.28 .1 2.56 skew 0.02 nsp 1583 in 1321 rate 125.33 Vrest -42.5
a1t05 0.43500 on 1.04-10.56 of 11.61 off 0.009 mean -0.001 rms 0.434 sd 0.434 ac1/e 1.28 .1 2.48 skew 0.00 nsp 1427 in 1173 rate 123.21 Vrest -42.6
a1t06 0.43395 on 1.00-11.52 of 12.49 off 0.010 mean -0.001 rms 0.433 sd 0.433 ac1/e 1.28 .1 2.56 skew 0.02 nsp 1451 in 1223 rate 116.25 Vrest -42.6
a1t07 0.86720 on 1.08-11.60 of 12.55 off 0.011 mean -0.003 rms 0.866 sd 0.866 ac1/e 1.28 .1 2.56 skew 0.02 nsp 1315 in 1103 rate 104.85 Vrest -41.6
a1t08 1.73275 on 1.00-11.52 of 12.50 off 0.020 mean -0.005 rms 1.730 sd 1.730 ac1/e 1.28 .1 2.56 skew 0.02 nsp 1296 in 1092 rate 103.80 Vrest -41.1
a1t09 1.73190 on 1.00-11.52 of 12.51 off 0.021 mean -0.005 rms 1.730 sd 1.730 ac1/e 1.28 .1 2.56 skew 0.02 nsp 1167 in 987 rate 93.82 Vrest -41.1
a1t10 1.73690 on 0.98-9.58 of 10.62 off -0.325 mean 0.336 rms 1.765 sd 1.733 ac1/e 1.28 .1 2.64 skew 0.03 nsp 0 in 0 rate 0.00 Vrest -40.4
a1t11 0.21830 on 1.00-11.52 of 12.52 off 0.021 mean -0.001 rms 0.217 sd 0.217 ac1/e 1.28 .1 2.56 skew 0.01 nsp 109 in 19 rate 1.81 Vrest -40.7
a1t12 0.21840 on 1.00-11.52 of 12.52 off 0.021 mean -0.001 rms 0.217 sd 0.217 ac1/e 1.28 .1 2.56 skew 0.01 nsp 113 in 26 rate 2.47 Vrest -41.1
a1t13 0.21835 on 1.00-11.52 of 12.52 off 0.021 mean -0.001 rms 0.217 sd 0.217 ac1/e 1.28 .1 2.56 skew 0.01 nsp 361 in 269 rate 25.57 Vrest -40.1
a1t14 0.21835 on 1.00-11.50 of 12.50 off 0.020 mean -0.000 rms 0.217 sd 0.217 ac1/e 1.28 .1 2.56 skew 0.01 ns
[... 157 more lines not kept]
```

```
a1t18 n pulses 2 spikes 92
  t 1.000 dur 1.04 ms amp 4.79 spikes after [np.float64(1.1), np.float64(11.8), np.float64(22.6), np.float64(33.7)]
  t 1.888 dur 1.04 ms amp 4.78 spikes after [np.float64(1.0), np.float64(11.9), np.float64(22.9), np.float64(33.8)]
  negative current min -0.009165704
a1t22 n pulses 1 spikes 96
  t 1.000 dur 1.04 ms amp 4.78 spikes after [np.float64(1.1), np.float64(12.3), np.float64(23.8), np.float64(35.4)]
  negative current min -0.009154621
a2t11 n pulses 20 spikes 103
  t 1.218 dur 1.12 ms amp 4.46 spikes after [np.float64(1.1)]
  t 3.446 dur 1.04 ms amp 4.78 spikes after [np.float64(1.0)]
  t 4.308 dur 1.12 ms amp 4.46 spikes after [np.float64(1.0)]
  t 5.211 dur 1.12 ms amp 4.45 spikes after [np.float64(1.1), np.float64(19.0)]
  t 5.794 dur 1.04 ms amp 4.78 spikes after [np.float64(1.0), np.float64(18.2)]
  t 6.432 dur 1.12 ms amp 4.45 spikes after [np.float64(1.0), np.float64(17.8)]
  t 6.987 dur 1.04 ms amp 4.79 spikes after [np.float64(1.0), np.float64(17.8)]
  t 7.648 dur 1.04 ms amp 4.78 spikes after [np.float64(1.0), np.float64(17.7)]
  t 8.306 dur 1.04 ms amp 4.78 spikes after [np.float64(1.0), np.float64(17.8)]
  t 8.930 dur 1.04 ms amp 4.78 spikes after [np.float64(1.0), np.float64(17.7)]
  t 9.629 dur 1.12 ms amp 4.45 spikes after [np.float64(1.1), np.float64(17.8)]
  t 11.332 dur 1.12 ms amp 4.45 spikes after [np.float64(1.1), np.float64(17.5)]
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s4.py <<'E'
from s2 import *
from scipy.stats import kurtosis
S={}
for f in sorted(glob.glob('dec/*.npy')):
    n=os.path.basename(f)[:-4]; k=f'{n[1]}.{n[3:]}'
    if irms[k]=='PULSE': continue
    v,i=load(n); a,b=on(i); s=spikes(v); S[n]=(i,a,b,s,v)
print('low-rate')
for n,(i,a,b,s,v) in S.items():
    q=s[(s>=a)&(s<=b+125)]; r=len(q)/((b-a)/fs)
    if 0<r<=2.6:
        o=np.median(np.r_[i[:a-125],i[b+125:]]) 
        # early window onset spikes
        isipre=[round((x-s[s<x].max())/fs*1e3) if (s<x).any() else None for x in q]
        print(n,'rate %.2f'%r,'t rel on',np.round((q-a)/fs,3).tolist()[:30],'prevISI ms',isipre[:30],'pre-stim spikes',(s<a).sum(),'post',(s>b+125).sum())
# stimulus identity groups
print('kurt', {n:round(float(kurtosis(S[n][0][S[n][1]+200:S[n][2]-200])),2) for n in S if n.startswith('a6')})
names=list(S); seg={}
X={}
for n in names:
    i,a,b,_,_=S[n]; x=i[a+0:a+37500][::4].astype(float); x=(x-x.mean())/x.std(); X[n]=x
N=len(names); G={}; L=2**15
F={n:np.fft.rfft(X[n],L) for n in names if len(X[n])>5000}
used=set()
for n in names:
    if n in used or n not in F: continue
    g=[n]
    for m in names:
        if m!=n and m not in used and m in F:
            c=np.fft.irfft(F[n]*np.conj(F[m]),L).max()/min(len(X[n]),len(X[m]))
            if c>.8: g.append(m); used.add(m)
    used.add(n); print(len(g),' '.join(g))
E
python s4.py
```

```
low-rate
a1t11 rate 1.81 t rel on [0.001, 0.012, 0.022, 0.033, 0.065, 6.202, 6.212, 10.093, 10.104, 10.115, 10.136, 10.146, 10.157, 10.169, 10.18, 10.192, 10.203, 10.214, 10.224] prevISI ms [11, 10, 10, 11, 32, 6138, 10, 3881, 12, 10, 21, 11, 11, 12, 11, 12, 11, 11, 11] pre-stim spikes 90 post 0
a1t12 rate 2.47 t rel on [0.006, 0.018, 0.089, 0.101, 0.111, 0.123, 0.134, 0.145, 0.157, 0.169, 0.302, 0.314, 6.202, 6.213, 10.093, 10.104, 10.115, 10.136, 10.146, 10.157, 10.169, 10.18, 10.192, 10.203, 10.213, 10.224] prevISI ms [12, 12, 71, 11, 11, 12, 11, 10, 13, 12, 133, 12, 5888, 10, 3880, 12, 10, 21, 11, 11, 12, 11, 12, 11, 10, 11] pre-stim spikes 87 post 0
a1t14 rate 0.38 t rel on [0.09, 0.101, 0.112, 0.124] prevISI ms [96, 12, 11, 12] pre-stim spikes 83 post 0
a1t15 rate 2.47 t rel on [0.089, 0.1, 0.111, 0.132, 0.142, 0.154, 0.165, 0.176, 0.188, 0.199, 0.21, 0.22, 6.202, 6.212, 10.093, 10.104, 10.114, 10.135, 10.146, 10.157, 10.169, 10.179, 10.191, 10.203, 10.213, 10.224] prevISI ms [None, 12, 10, 21, 11, 11, 12, 11, 12, 11, 11, 11, 5981, 10, 3880, 12, 10, 21, 11, 11, 12, 11, 12, 11, 10, 11] pre-stim spikes 0 post 0
a2t01 rate 0.38 t rel on [0.094, 1.644, 4.48, 10.098] prevISI ms [None, 1550, 2836, 5618] pre-stim spikes 0 post 0
a3t05 rate 0.76 t rel on [0.007, 0.015, 0.024, 0.032, 0.04, 0.048, 0.056, 0.064] prevISI ms [8, 8, 8, 8, 8, 7, 8, 8] pre-stim spikes 798 post 0
a3t07 rate 1.99 t rel on [0.005, 0.012, 0.018, 0.025, 0.031, 0.038, 0.044, 0.05, 0.057, 0.063] prevISI ms [7, 7, 7, 6, 6, 7, 7, 6, 6, 6] pre-stim spikes 108 post 0
a5t06 rate 1.23 t rel on [2.318, 2.324, 2.338, 2.346, 3.297, 3.305, 3.402, 4.893, 5.104, 5.112, 9.063, 9.362, 9.605] prevISI ms [None, 6, 14, 8, 951, 8, 98, 1491, 211, 8, 3950, 299, 244] pre-stim spikes 0 post 0
a5t08 rate 2.38 t rel on [0.001, 0.008, 0.015, 0.022, 0.029, 0.036] prevISI ms [7, 7, 7, 7, 7, 7] pre-stim spikes 137 post 0
a5t10 rate 0.25 t rel on [0.001] prevISI ms [7] pre-stim spikes 150 post 0
a6t05 rate 0.28 t rel on [0.007,
[... 26 more lines not kept]
```

**Agent**

Another important fact: the noise is frozen. Trials in different axons replay the same few realisations. Before writing the helper I'll check the entry conventions and the schema.

**Agent calls Bash**

```bash
date -u; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; cat tools/entry.py | sed -n 1,330p
```

```
Sun Dec 27 22:26:25 UTC 2026
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 7000 entries/fouke-2025/README.md; sed -n 30,60p attempts/fouke-2025-01.yaml; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; ls entries | grep -i -E "sgamp" ; cat questions/README.md; head -30 questions/bayles-2019.yaml
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; cat schemas/attempt*.json | head -c 14000; cat schemas/entry*.json | head -c 5000
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
[... 505 more lines not kept]
```

**Agent**

Now the model side: Hodgkin-Huxley plus a minimum-norm optimal control solver.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; uv pip install -q numba; cat > hhopt.py <<'E'
"""Minimum-norm stimuli for the Hodgkin and Huxley model, as Forger, Paydarfar and Clay (2011) define them."""
import math
import numpy as np
from numba import njit

DT = 0.05          # msec, step of the stimulus and of the integration (checked against 0.025 in the notebook)
T_OPT = 20.0       # msec, "to find the optimal stimulus over 20 msec in duration" (Methods, Calculus of variations)
SPIKE_V = 60.0     # mV above rest: the paper plots V - 60, so this is the shared rule, a peak above 0 mV


@njit(cache=True)
def _vtrap(x, y):
    return y * (1 - x / y / 2) if abs(x / y) < 1e-6 else x / (math.exp(x / y) - 1)


@njit(cache=True)
def rhs(s, I, phi, kn):
    """Equations 1 and 2; kn is 80 in the original model and 20 in the revised one (Methods)."""
    V, m, n, h = s
    am = 0.1 * phi * _vtrap(25 - V, 10.0); bm = 4 * phi * math.exp(-V / 18)
    ah = 0.07 * phi * math.exp(-V / 20); bh = phi / (math.exp(0.1 * (30 - V)) + 1)
    an = 0.01 * phi * _vtrap(10 - V, 10.0); bn = 0.125 * phi * math.exp(-V / kn)
    out = np.empty(4)
    out[0] = I - 120 * m**3 * h * (V - 115) - 36 * n**4 * (V + 12) - 0.3 * (V - 10.613)
    out[1] = am * (1 - m) - bm * m
    out[2] = an * (1 - n) - bn * n
    out[3] = ah * (1 - h) - bh * h
    return out


@njit(cache=True)
def step(s, I, dt, phi, kn):
    k1 = rhs(s, I, phi, kn); k2 = rhs(s + dt / 2 * k1, I, phi, kn)
    k3 = rhs(s + dt / 2 * k2, I, phi, kn); k4 = rhs(s + dt * k3, I, phi, kn)
    return s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


@njit(cache=True)
def run(s0, I, dt, phi, kn):
    out = np.empty((len(I) + 1, 4)); out[0] = s0
    for k in range(len(I)):
        out[k + 1] = step(out[k], I[k], dt, phi, kn)
    return out


@njit(cache=True)
def rest(phi, kn):
    s = np.array([0.0, 0.053, 0.318, 0.596])
    for _ in range(40000):
        s = step(s, 0.0, 0.025, phi, kn)
    return s


@njit(cache=True)
def peak_after(s, phi, kn, t=25.0, dt=0.05):
    """Highest V in the 25 msec after the stimulus ends at state s."""
    top = s[0]
    for _ in range(int(t / dt)):
        s = step(s, 0.0, dt, phi, kn)
        if s[0] > top: top = s[0]
        if not (abs(s[0]) < 500): return -1.0
    return top


@njit(cache=True)
def _syn(g, V, esyn, z):
    """Current and its slopes for a conductance kept from being negative (Text S1)."""
    x = z * g
    f = 1 / (1 + math.exp(-x)) if x > -700 else 0.0
    return g * f * (esyn - V), (f + x * f * (1 - f)) * (esyn - V), -g * f


@njit(cache=True)
def solve(s0, target, u0, dt, phi, kn, esyn, z, iters, tol):
    """Smallest sum of u**2 that takes the model from s0 to target. u is the current, or, with z > 0, the
    conductance of Text S1. Each iteration takes the minimum-norm solution of the linearised end condition,
    whose fixed points satisfy the Euler equations of the constrained problem (u proportional to the
    costate of V). Returns u, the current, the end error, and the change in the last step."""
    N = len(u0); u = u0.copy(); eps = 1e-6
    sc = np.array([1.0, 0.01, 0.01, 0.01])
    err = 1e9; dn = 1e9
    J = np.empty((4, N)); x = np.empty((N + 1, 4)); I = np.empty(N)
    A = np.empty((N, 4, 4)); B = np.empty((N, 4))
    for it in range(iters):
        x[0] = s0
        for k in range(N):
            if z > 0:
                I[k], di, dv = _syn(u[k], x[k, 0], esyn, z)
            else:
                I[k] = u[k]; di = 1.0; dv = 0.0
            x[k + 1] = step(x[k], I[k], dt, phi, kn)
            for j in range(4):
                h = eps * (1.0 if j == 0 else 0.01)
                p = x[k].copy(); p[j] += h; q = x[k].copy(); q[j] -= h
                A[k, :, j] = (step(p, I[k], dt, phi, kn) - step(q, I[k], dt, phi, kn)) / (2 * h)
            b = (step(x[k], I[k] + 1e-4, dt, phi, kn) - step(x[k], I[k] - 1e-4, dt, phi, kn)) / 2e-4
            A[k, :, 0] += b * dv
            B[k] = b * di
        if not np.all(np.isfinite(x[N])): return u, I, 1e9, 1e9
        err = np.max(np.abs((x[N] - target) / sc))
        P = np.eye(4)
        for k in range(N - 1, -1, -1):
            J[:, k] = P @ B[k]
            P = P @ A[k]
        r = target - x[N] + J @ u
        M = np.empty((4, 4)); rr = r / sc
        for a in range(4):
            for c in range(4): M[a, c] = np.dot(J[a], J[c]) / (sc[a] * sc[c])
        lam = np.linalg.solve(M, rr)
        new = np.zeros(N)
        for a in range(4): new += J[a] / sc[a] * lam[a]
        d = new - u; dn = np.sqrt(np.sum(d * d) / max(np.sum(new * new), 1e-12))
        if err < tol and dn < tol * 10: return u, I, err, dn
        w = min(1.0, 0.5 / dn)
        u = u + w * d
    return u, I, err, dn


def optimum(s0, target, phi, kn=80.0, guess=None, dt=DT, T=T_OPT, esyn=0.0, z=0.0, iters=300, tol=1e-6):
    N = int(round(T / dt)); g = np.zeros(N) if guess is None else guess
    u, I, err, dn = solve(s0, np.asarray(target, float), g, dt, phi, kn, esyn, z, iters, tol)
    return dict(u=u, I=I, err=err, change=dn, ok=bool(err < 1e-4 and dn < 1e-3),
                rms=float(np.sqrt(np.mean(I**2))), x=run(s0, I, dt, phi, kn))


def pulse(dur, sign, phi, kn=80.0, above=1.001, dt=0.01):
    """Threshold of a rectangular pulse, and the state at the end of one `above` times it."""
    s0 = rest(phi, kn); n = int(round(dur / dt))
    f = lambda a: peak_after(run(s0, np.full(n, sign * a), dt, phi, kn)[-1], phi, kn) > SPIKE_V
    lo, hi = 0.0, 1.0
    while not f(hi):
        hi *= 1.5
        if hi > 500: return None
    for _ in range(40):
        mid = (lo + hi) / 2; lo, hi = (lo, mid) if f(mid) else (mid, hi)
    a = hi * above; x = run(s0, np.full(n, sign * a), dt, phi, kn)
    return dict(amp=sign * a, thr=hi, end=x[-1], s0=s0, dur=dur)
E
cat > m1.py <<'E'
import time; from hhopt import *
for kn in (80.,20.):
  for phi in (1.5,1.0):
    print('kn',kn,'phi',phi,'rest',rest(phi,kn))
    for dur,sg in ((4.,1),(10.,-1)):
        for ab in (1.001,1.02,1.05):
            p=pulse(dur,sg,phi,kn,ab)
            if p is None: print('none'); continue
            t=time.time(); o=optimum(p['s0'],p['end'],phi,kn)
            pr=[abs(p['amp'])*np.sqrt(dur/20),abs(p['amp'])]
            print(dur,ab,'thr %.4f'%p['thr'],'end',np.round(p['end'],4),'ok',o['ok'],'%.1e %.1e'%(o['err'],o['change']),'rms %.4f'%o['rms'],'red(a,b) %% %s'%[round(100*(1-o['rms']/q),1) for q in pr],'MS %.1f'%(100*(1-(o['rms']/pr[0])**2)),'peak after %.1f'%peak_after(o['x'][-1],phi,kn),'%.2fs'%(time.time()-t))
s0=rest(1.,80.)
for phi in (1.5,1.):
    s0=rest(phi,80.); 
    for T in ([7.91,.1173,.3548,.5954],):
        o=optimum(s0,T,phi); pp=pulse(4.,1,phi)['amp']; print('E1',phi,o['ok'],o['err'],o['change'],o['rms'],100*(1-o['rms']/(pp*np.sqrt(.2))),100*(1-o['rms']/pp),peak_after(o['x'][-1],phi,80.))
E
python m1.py
```

```
kn 80.0 phi 1.5 rest [0.00362067 0.05295509 0.3177324  0.59599412]
4.0 1.001 thr 2.9847 end [9.0531 0.1342 0.3761 0.4963] ok True 4.6e-10 2.6e-06 rms 1.1918 red(a,b) % [np.float64(10.8), 60.1] MS 20.4 peak after 90.6 2.75s
4.0 1.02 thr 2.9847 end [9.9384 0.1432 0.379  0.4912] ok True 2.9e-09 5.6e-06 rms 1.2048 red(a,b) % [np.float64(11.5), 60.4] MS 21.7 peak after 95.6 0.01s
4.0 1.05 thr 2.9847 end [11.848   0.1625  0.3844  0.4816] ok False 1.0e+09 1.0e+09 rms 16.9152 red(a,b) % [np.float64(-1106.9), -439.8] MS -14466.5 peak after -1.0 0.01s
10.0 1.001 thr 3.6977 end [-4.6634  0.0301  0.2512  0.7238] ok True 1.1e-10 2.3e-06 rms 2.4991 red(a,b) % [np.float64(4.5), 32.5] MS 8.8 peak after 94.3 0.01s
10.0 1.02 thr 3.6977 end [-4.7929  0.0296  0.2497  0.7264] ok True 1.1e-10 2.3e-06 rms 2.5467 red(a,b) % [np.float64(4.5), 32.5] MS 8.8 peak after 99.0 0.01s
10.0 1.05 thr 3.6977 end [-5.0007  0.0289  0.2473  0.7307] ok True 1.2e-10 2.4e-06 rms 2.6220 red(a,b) % [np.float64(4.5), 32.5] MS 8.8 peak after 100.7 0.01s
kn 80.0 phi 1.0 rest [0.00362067 0.05295509 0.3177324  0.59599412]
4.0 1.001 thr 2.5311 end [7.5309 0.1139 0.3536 0.5371] ok True 2.2e-09 7.7e-06 rms 1.0119 red(a,b) % [np.float64(10.7), 60.1] MS 20.2 peak after 96.3 0.01s
4.0 1.02 thr 2.5311 end [7.925  0.1174 0.3548 0.535 ] ok True 1.7e-10 2.2e-06 rms 1.0258 red(a,b) % [np.float64(11.2), 60.3] MS 21.1 peak after 99.8 0.01s
4.0 1.05 thr 2.5311 end [8.6278 0.1238 0.3569 0.5315] ok True 5.6e-10 3.6e-06 rms 1.0468 red(a,b) % [np.float64(11.9), 60.6] MS 22.4 peak after 100.7 0.01s
10.0 1.001 thr 2.8193 end [-3.4757  0.0347  0.2712  0.6804] ok True 1.8e-10 3.2e-06 rms 1.8780 red(a,b) % [np.float64(5.9), 33.5] MS 11.4 peak after 98.4 0.01s
10.0 1.02 thr 2.8193 end [-3.5624  0.0344  0.2703  0.6821] ok True 1.9e-10 3.3e-06 rms 1.9139 red(a,b) % [np.float64(5.9), 33.4] MS 11.4 peak after 101.8 0.01s
10.0 1.05 thr 2.8193 end [-3.7008  0.0338  0.2688  0.6847] ok True 2.1e-10 3.4e-06 rms 1.9706 red(a,b) % [np.float64(5.9),
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat >> hhopt.py <<'E'


def reach(s0, target, phi, kn=80.0, start=None, **kw):
    """`optimum` by continuation: the target is moved in steps from an end state already solved (`start`, a
    result of this function) or from rest, and a step that fails is halved."""
    target = np.asarray(target, float)
    a = s0 if start is None else start['x'][-1]; u = None if start is None else start['u']
    f, df, o = 0.0, 1.0, None
    while f < 1:
        g = min(1.0, f + df)
        new = optimum(s0, a + g * (target - a), phi, kn, guess=u, **kw)
        if new['ok']: f, u, o, df = g, new['u'], new, df * 2
        else: df /= 2
        if df < 1e-3: return new
    return o


def scipy_optimum(s0, target, phi, kn, guess):
    """The same problem as a boundary value problem on the Euler equations, with scipy's solve_bvp, the
    counterpart of Matlab's bvp4c that the paper used. The stimulus is half the costate of V."""
    from scipy.integrate import solve_bvp
    def f8(t, y):
        out = np.empty_like(y)
        for k in range(y.shape[1]):
            s, l = y[:4, k], y[4:, k]
            out[:4, k] = rhs(s, l[0] / 2, phi, kn)
            for j in range(4):
                h = 1e-5 * (1.0 if j == 0 else 0.01); p = s.copy(); p[j] += h; q = s.copy(); q[j] -= h
                out[4 + j, k] = -l @ (rhs(p, 0.0, phi, kn) - rhs(q, 0.0, phi, kn)) / (2 * h)
        return out
    t = np.linspace(0, T_OPT, len(guess['x'])); dt = t[1]
    lam = np.empty((4, len(t))); I = guess['I']
    # costates along the guess, from the end condition that reproduces its current
    P = np.eye(4); G = np.empty((len(t), 4, 4)); G[-1] = P
    for k in range(len(t) - 2, -1, -1):
        A = np.empty((4, 4))
        for j in range(4):
            h = 1e-5 * (1.0 if j == 0 else 0.01); p = guess['x'][k].copy(); p[j] += h; q = guess['x'][k].copy(); q[j] -= h
            A[:, j] = (step(p, I[k], dt, phi, kn) - step(q, I[k], dt, phi, kn)) / (2 * h)
        P = P @ A; G[k] = P
    end = np.linalg.lstsq(G[:-1, :, 0], 2 * I, rcond=None)[0]
    for k in range(len(t)): lam[:, k] = end @ G[k]
    r = solve_bvp(f8, lambda a, b: np.r_[a[:4] - s0, b[:4] - target], t, np.vstack([guess['x'].T, lam]), tol=1e-4,
                  max_nodes=20000)
    ts = np.linspace(0, T_OPT, 4001); i = r.sol(ts)[4] / 2
    return dict(ok=r.success, t=ts, I=i, rms=float(np.sqrt(np.trapezoid(i**2, ts) / T_OPT)))
E
cat > m2.py <<'E'
import time; from hhopt import *
for phi in (1.,1.5):
    s0=rest(phi,80.)
    p=pulse(4.,1,phi,above=1.02); o=reach(s0,p['end'],phi); b=abs(p['amp'])*.2**.5
    t=time.time(); q=scipy_optimum(s0,p['end'],phi,80.,o); print('bvp',q['ok'],q['rms'],o['rms'],np.abs(np.interp(np.arange(400)*.05+.025,q['t'],q['I'])-o['I']).max(),time.time()-t)
    print('T40',optimum(s0,p['end'],phi,T=40.)['rms']*2**.5, 'dt',optimum(s0,p['end'],phi,dt=.025)['rms'])
    E1=np.array([7.91,.1173,.3548,.5954]); e=reach(s0,E1,phi,start=o); print('E1',e['ok'],e['err'],'rms',e['rms'],'red a',100*(1-e['rms']/b),'b',100*(1-e['rms']/p['amp']),'peak',peak_after(e['x'][-1],phi,80.), 'I range',e['I'].min(),e['I'].max())
    ex=lambda i:[(round(k*.05,1),round(i[k],3)) for k in range(1,len(i)-1) if (i[k]-i[k-1])*(i[k+1]-i[k])<0]
    print(' extrema I',ex(o['I']),'last',o['I'][-1],'V',ex(o['x'][:,0]))
    print(' extrema E1',ex(e['I']),'last',e['I'][-1],'V',ex(e['x'][:,0]))
    rng=np.random.default_rng(1); found=set()
    for k in range(60):
        g=np.convolve(rng.normal(size=400+60),np.ones(60)/60,'valid')[:400]*rng.uniform(2,40)
        r=optimum(s0,p['end'],phi,guess=g)
        if r['ok']: found.add(round(r['rms'],4))
    print(' multistart rms',sorted(found))
E
python m2.py
```

```
bvp True 1.0256214283985705 1.0258079250157635 0.028382581840288967 0.642287015914917
T40 1.0247251674326023 dt 1.0256612735262058
E1 False 0.00017141603777215408 rms 4.391162902054914 red a -280.3230580432999 b -70.08564223908336 peak 101.1897964537508 I range -6.9183616477484975 7.838398537080195
 extrema I [(4.9, np.float64(0.582)), (12.6, np.float64(-0.649)), (17.4, np.float64(2.571)), (19.4, np.float64(1.16))] last 3.9347870313964735 V [(5.7, np.float64(0.932)), (13.3, np.float64(-1.294))]
 extrema E1 [(0.2, np.float64(-5.041)), (4.4, np.float64(-6.918)), (14.6, np.float64(-1.087)), (19.3, np.float64(-3.968))] last 7.838398537080195 V [(6.1, np.float64(-11.066)), (19.1, np.float64(7.12)), (19.7, np.float64(6.815))]
 multistart rms [1.0258]
bvp True 1.2043634188079424 1.2047723865680362 0.07269666390910867 0.589318037033081
T40 1.2043477654575838 dt 1.2044513139639532
E1 False 0.00039580306478548266 rms 4.589275222595652 red a -237.08068422303253 b -50.74706476496833 peak 98.19058903825895 I range -6.969071208383411 8.88830683197379
 extrema I [(1.0, np.float64(-0.004)), (7.8, np.float64(0.775)), (13.6, np.float64(-0.66)), (17.4, np.float64(3.47)), (19.5, np.float64(0.962))] last 4.679440063305387 V [(0.4, np.float64(0.005)), (1.5, np.float64(0.002)), (8.6, np.float64(1.076)), (14.3, np.float64(-1.249))]
 extrema E1 [(6.9, np.float64(-6.969)), (15.9, np.float64(-0.482)), (19.5, np.float64(-5.021))] last 8.88830683197379 V [(8.7, np.float64(-11.144)), (19.4, np.float64(7.927)), (19.8, np.float64(7.765))]
 multistart rms [1.2048, 1.5807]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat >> hhopt.py <<'E'


SCALE = np.array([1.0, 0.01, 0.01, 0.01])      # one step unit of V (mV), m, n, h


@njit(cache=True)
def _search(s0, e, u, phi, kn, moves, size, smallest, dt, limit):
    u, I, err, dn = solve(s0, e, u, dt, phi, kn, 0.0, 0.0, 100, 1e-6)
    best = np.sum(u * u); evals = 0
    sc = np.array([1.0, 0.01, 0.01, 0.01])
    while size > smallest and evals < limit:
        moved = False
        for k in range(len(moves)):
            while evals < limit:
                t = e + size * moves[k] * sc
                if peak_after(t, phi, kn) <= 60.0: break
                v, I, err, dn = solve(s0, t, u, dt, phi, kn, 0.0, 0.0, 60, 1e-6)
                evals += 1
                if err < 1e-5 and dn < 1e-4 and np.sum(v * v) < best * (1 - 1e-9):
                    best = np.sum(v * v); u = v; e = t; moved = True
                else: break
        if not moved: size /= 2
    return e, u, best, evals


def refine(s0, start, phi, kn=80.0, moves='any', size=0.4, smallest=1e-3, dt=0.1, limit=40000, extra=None):
    """The search of Figure 5A over the end state: a change that still gives a spike and lowers the RMS current
    is kept, and the step is halved when none does. moves='one' changes one variable at a time (Methods,
    Calculus of variations); 'any' changes one or more (Results, Comparison ..., paragraph 1: "small changes
    in one or more of the four parameters")."""
    M = np.array([[a, b, c, d] for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) for d in (-1, 0, 1)], float)
    k = np.abs(M).sum(1); M = M[(k == 1) if moves == 'one' else (k > 0)]
    if extra is not None: M = np.vstack([M, extra])
    o = reach(s0, start, phi, kn, dt=dt)
    e, u, best, evals = _search(s0, np.asarray(start, float), o['u'], phi, kn, M, size, smallest, dt, limit)
    r = optimum(s0, e, phi, kn, guess=u, dt=dt); r.update(end=e, evals=evals); return r
E
cat > m3.py <<'E'
import time,sys; from hhopt import *
phi,kn=float(sys.argv[1]),float(sys.argv[2]); s0=rest(phi,kn)
ex=lambda i,d:[(round(k*d,1),round(float(i[k]),3)) for k in range(1,len(i)-1) if (i[k]-i[k-1])*(i[k+1]-i[k])<0]
for dur,sg in ((4.,1),(10.,-1)):
    p=pulse(dur,sg,phi,kn,above=1.02)
    if p is None: print('none',dur); continue
    for mv in ('one','any'):
        for sz in (.4,.15):
            t=time.time(); r=refine(s0,p['end'],phi,kn,mv,sz)
            print(phi,kn,dur,mv,sz,'rms %.4f'%r['rms'],r['ok'],np.round(r['end'],4),r['evals'],'%.0fs'%(time.time()-t),ex(r['I'],.1),'last %.2f'%r['I'][-1],flush=True)
E
for a in "1 80" "1.5 80" "1 20" "1.5 20"; do timeout 400 python m3.py $a & sleep 8; done; wait
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s5.py <<'E'
from s2 import *
D={}
for f in sorted(glob.glob('dec/*.npy')):
    n=os.path.basename(f)[:-4]; k=f'{n[1]}.{n[3:]}'
    if irms[k]=='PULSE': continue
    v,i=load(n); a,b=on(i); o=np.median(np.r_[i[:a-125],i[b+125:]]); D[n]=(v,i-o,a,b,spikes(v))
W=250
def events(n,rd):
    v,i,a,b,s=D[n]; q=s[(s>=a)&(s<=b)]
    if rd=='A': return q
    prev=np.array([ (x-s[s<x].max()) if (s<x).any() else 10**9 for x in q]); return q[(prev>W)&(q-W>=a)]
def upstroke(v,p):
    d2=np.convolve(np.diff(v[p-70:p+1],2),np.ones(3)/3,'same'); lo=len(d2)-62; return p-70+1+lo+int(np.argmax(d2[lo:-3]))
for rd in 'ABC':
  for wn in ('W1','W2'):
    print('=====',rd,wn)
    for ax in range(1,9):
      for tau in (1,10):
        segs=[];tr=[]
        for n in D:
            if int(n[1])!=ax or (10 if 16<=int(n[3:])<=48 and ax==6 else 1)!=tau: continue
            v,i,a,b,s=D[n]; T=(b-a)/fs
            r=(len(events(n,'A')) if rd in 'AB' else len(events(n,'B')))/T
            if not .05<=r<=1: continue
            e=events(n,rd)
            for p in e:
                q=p if wn=='W1' else upstroke(v,p)
                if q>=W: segs.append(i[q-W:q])
            if len(e): tr.append(f'{n}:{len(e)}')
        if not segs: continue
        X=np.array(segs); m=X.mean(0); se=X.std(0,ddof=1)/len(X)**.5 if len(X)>1 else m*np.nan
        km=int(np.argmin(m)); kM=km+int(np.argmax(m[km:])) ; kg=int(np.argmax(m))
        print(ax,tau,'n',len(X),'min %.3f@-%.1f (%.1fse) max after %.3f@-%.1f (%.1fse) globalmax@-%.1f ratio %.2f'%(m[km],(W-km)*.08,m[km]/se[km],m[kM],(W-kM)*.08,m[kM]/se[kM],(W-kg)*.08,-m[km]/m[kM]),'early max %.3f'%(m[:km].max() if km else np.nan),tr[:14])
E
python s5.py
```

```
1.0 80.0 4.0 one 0.4 rms 0.8769 True [7.4187 0.1164 0.3548 0.538 ] 100 6s [(2.4, 0.125), (11.9, -1.053), (17.1, 2.142)] last 0.42
1.0 80.0 4.0 one 0.15 rms 0.8771 True [7.4093 0.1167 0.3548 0.5379] 95 0s [(2.4, 0.126), (11.9, -1.057), (17.1, 2.147)] last 0.11
1.5 80.0 4.0 one 0.4 rms 1.0072 True [9.0228 0.1381 0.379  0.4948] 417 1s [(5.3, 0.163), (12.8, -1.288), (17.2, 2.788)] last 0.16
1.5 80.0 4.0 one 0.15 rms 1.0072 True [9.0244 0.1381 0.379  0.4948] 476 1s [(5.3, 0.163), (12.8, -1.288), (17.2, 2.788)] last 0.21
1.0 80.0 4.0 any 0.4 rms 0.8772 True [7.3343 0.1154 0.3534 0.5404] 858 4s [(2.5, 0.121), (12.0, -1.06), (17.2, 2.14)] last 0.40
1.5 80.0 4.0 any 0.4 rms 1.0072 True [8.9822 0.1375 0.3783 0.4961] 982 4s [(5.3, 0.162), (12.8, -1.289), (17.2, 2.789)] last 0.16
1.0 80.0 4.0 any 0.15 rms 0.8774 True [7.2804 0.1147 0.3526 0.542 ] 816 3s [(2.5, 0.122), (12.0, -1.059), (17.3, 2.143)] last 0.43
1.0 80.0 10.0 one 0.4 rms 1.7977 True [-3.1296  0.0344  0.2708  0.6769] 135 0s [(5.3, 0.234), (17.2, -3.732)] last -0.23
1.0 80.0 10.0 one 0.15 rms 1.7983 True [-3.1359  0.0344  0.2708  0.6768] 139 0s [(5.4, 0.261), (17.2, -3.75)] last -0.17
1.5 80.0 4.0 any 0.15 rms 1.0072 True [8.9962 0.1377 0.3785 0.4957] 722 3s [(5.3, 0.163), (12.8, -1.287), (17.2, 2.79)] last 0.20
1.0 20.0 4.0 one 0.4 rms 0.9874 True [9.4964 0.1419 0.3876 0.5154] 424 2s [(4.7, 0.253), (12.3, -1.536), (16.8, 2.376)] last 0.16
1.5 80.0 10.0 one 0.4 rms 2.2458 True [-4.5429  0.0291  0.2501  0.7147] 288 1s [(1.7, -0.083), (8.0, 0.384), (17.4, -5.047)] last -0.24
1.0 80.0 10.0 any 0.4 rms 1.8017 True [-4.2234  0.0309  0.2713  0.6753] 812 3s [(5.5, 0.181), (17.7, -3.715)] last -1.71
1.0 20.0 4.0 one 0.15 rms 0.9873 True [9.4674 0.1416 0.3871 0.5161] 273 1s [(4.7, 0.252), (12.3, -1.536), (16.8, 2.374)] last 0.13
1.5 80.0 10.0 one 0.15 rms 2.2458 True [-4.5562  0.0291  0.2501  0.7147] 337 1s [(1.7, -0.083), (8.0, 0.382), (17.5, -5.046)] last -0.25
1.0 80.0 10.0 any 0.15 rms 1.7983 True [-3.1546  0.0343  0.2708
[... 14 more lines not kept]
```

```
===== A W1
1 1 n 4 min -0.193@-4.7 (-1.2se) max after 0.220@-2.1 (2.2se) globalmax@-13.0 ratio 0.88 early max 0.300 ['a1t14:4']
2 1 n 4 min -0.388@-6.2 (-2.8se) max after 0.665@-2.2 (9.1se) globalmax@-2.2 ratio 0.58 early max 0.322 ['a2t01:4']
3 1 n 8 min -0.121@-12.1 (-2.1se) max after 0.150@-6.2 (2.1se) globalmax@-14.1 ratio 0.81 early max 0.153 ['a3t05:8']
5 1 n 1 min -0.009@-10.8 (nanse) max after 0.009@-7.5 (nanse) globalmax@-14.7 ratio 0.93 early max 0.009 ['a5t10:1']
6 1 n 11 min -0.080@-19.0 (-2.1se) max after 0.103@-2.2 (1.9se) globalmax@-2.2 ratio 0.77 early max -0.037 ['a6t05:3', 'a6t07:2', 'a6t08:2', 'a6t11:4']
6 10 n 3 min -0.032@-19.0 (-1.0se) max after 0.042@-2.7 (1.9se) globalmax@-2.7 ratio 0.77 early max -0.027 ['a6t22:3']
===== A W2
1 1 n 4 min -0.193@-4.4 (-1.2se) max after 0.220@-1.8 (2.2se) globalmax@-12.6 ratio 0.88 early max 0.300 ['a1t14:4']
2 1 n 4 min -0.388@-5.9 (-2.8se) max after 0.665@-1.9 (9.1se) globalmax@-1.9 ratio 0.58 early max 0.322 ['a2t01:4']
3 1 n 8 min -0.122@-11.8 (-2.1se) max after 0.144@-6.3 (2.3se) globalmax@-13.8 ratio 0.84 early max 0.152 ['a3t05:8']
5 1 n 1 min -0.009@-10.5 (nanse) max after 0.009@-7.2 (nanse) globalmax@-14.4 ratio 0.93 early max 0.009 ['a5t10:1']
6 1 n 11 min -0.080@-18.7 (-2.1se) max after 0.103@-1.8 (1.9se) globalmax@-1.8 ratio 0.77 early max -0.031 ['a6t05:3', 'a6t07:2', 'a6t08:2', 'a6t11:4']
6 10 n 3 min -0.032@-18.6 (-1.0se) max after 0.042@-2.4 (1.9se) globalmax@-2.4 ratio 0.77 early max -0.019 ['a6t22:3']
===== B W1
1 1 n 1 min -0.460@-6.6 (nanse) max after 0.633@-3.1 (nanse) globalmax@-3.1 ratio 0.73 early max 0.624 ['a1t14:1']
2 1 n 4 min -0.388@-6.2 (-2.8se) max after 0.665@-2.2 (9.1se) globalmax@-2.2 ratio 0.58 early max 0.322 ['a2t01:4']
6 1 n 2 min -0.331@-12.4 (-10.0se) max after 0.391@-1.7 (2.4se) globalmax@-1.7 ratio 0.85 early max 0.152 ['a6t08:1', 'a6t11:1']
===== B W2
1 1 n 1 min -0.460@-6.3 (nanse) max after 0.633@-2.8 (nanse) globalmax@-2.8 ratio 0.73 early max 0.624 ['a1t14:1']
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; . v/bin/activate; cat > m4.py <<'E'
from hhopt import *
import time
cos=lambda a,b: float(a@b/np.sqrt((a@a)*(b@b)))
# revised model phi1.5 4 ms
s0=rest(1.5,20.)
for a in (3,4,5,6,8,12,20):
    x=run(s0,np.full(400,float(a)),.01,1.5,20.); print('amp',a,'end',np.round(x[-1],3),'peak in',x[:,0].max().round(1),'after',round(peak_after(x[-1],1.5,20.),1))
# E1 starts
for phi in (1.,1.5):
    s0=rest(phi,80.); p=pulse(4.,1,phi,above=1.02); E1=np.array([7.91,.1173,.3548,.5954]); t=time.time()
    o=reach(s0,p['end'],phi); f=0; cur=o
    for h in np.linspace(p['end'][3],.5954,60)[1:]:
        T=E1.copy(); T[:3]=p['end'][:3]+(E1[:3]-p['end'][:3])*(h-p['end'][3])/(.5954-p['end'][3]); T[3]=h
        n=optimum(s0,T,phi,guess=cur['u']); 
        if not n['ok']: print('fail at h',h,n['err'],n['change'],cur['rms']); break
        cur=n
    print('E1',phi,cur['ok'],cur['x'][-1],cur['rms'],'red a',100*(1-cur['rms']/(p['amp']*.2**.5)),time.time()-t)
# S1
for phi in (1.,1.5):
  s0=rest(phi,80.)
  F={25.:reach(s0,pulse(4.,1,phi,above=1.02)['end'],phi),-25.:reach(s0,pulse(10.,-1,phi,above=1.02)['end'],phi)}
  for E,T in ((25.,[7.2,.112,.3485,.5435]),(-25.,[-3.,.035,.270,.68])):
    T=np.array(T); u=reach(s0,T,phi)
    V=u['x'][:-1,0]; g0=np.maximum(u['I']/(E-V),0); 
    best=None
    for g in (g0,g0*2,np.full(400,.02),g0+.02):
        o=optimum(s0,T,phi,guess=g,esyn=E,z=50.,iters=600)
        if o['ok'] and (best is None or (o['u']@o['u'])<(best['u']@best['u'])): best=o
        print('   ',o['ok'],o['err'],o['change'],(o['u']@o['u']))
    if best: print('S1',phi,E,'rms unc %.3f con %.3f'%(u['rms'],best['rms']),'cos same',round(cos(u['I'],best['I']),3),'cos fig2',round(cos(F[E]['I'],best['I']),3),'spike',peak_after(T,phi,80.),'gmin',best['u'].min())
E
timeout 300 python m4.py
```

```
Sun Dec 27 22:29:39 UTC 2026
amp 3 end [3.313 0.081 0.375 0.529] peak in 4.6 after 3.3
amp 4 end [7.506 0.128 0.416 0.479] peak in 8.3 after 7.5
amp 5 end [53.018  0.968  0.773  0.113] peak in 96.7 after 53.0
amp 6 end [8.612 0.562 0.798 0.086] peak in 98.5 after 8.6
amp 8 end [-10.406   0.02    0.701   0.153] peak in 100.2 after 1.1
amp 12 end [-9.029  0.017  0.615  0.217] peak in 101.7 after 1.1
amp 20 end [-6.396  0.023  0.568  0.255] peak in 103.2 after 1.1
fail at h 0.5616279569090151 2.2504535465941693 0.032806446179212766 4.279405493604478
E1 1.0 True [7.91861547 0.11738532 0.35481575 0.56060456] 4.279405493604478 red a -270.64363592006833 0.9160745143890381
fail at h 0.5459715042462499 0.009205102967005274 0.003534808132279305 4.386846206999935
E1 1.5 True [8.9070189  0.13004671 0.3666838  0.5442062 ] 4.386846206999935 red a -222.2123427586463 0.7461185455322266
    True 1.5706129730119756e-09 9.966357041893039e-06 1.2205026600190703
    True 1.5341719006300991e-09 9.887071338333556e-06 1.220502660020184
    True 1.5562120481149577e-09 9.91296722000683e-06 1.2205026600196367
    True 1.5501164796205558e-09 9.902165572640208e-06 1.2205026600198745
S1 1.0 25.0 rms unc 1.169 con 1.183 cos same 0.988 cos fig2 0.874 spike 98.54887545210364 gmin -0.010928893455056616
    True 3.9203085222538903e-10 7.769297445160556e-06 3.1369253808816144
    True 3.5099700923524324e-10 6.117631449929e-06 3.136925381058453
    True 1.6752155218568987e-10 3.99635198997375e-06 3.136925381205729
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s6.py <<'E'
import sys; exec(open('s5.py').read().split("for rd in 'ABC'")[0])
print('free-running ISI, stimulus off: per axon, median and max of ISI<200ms; pct99')
for ax in range(1,9):
    z=[]
    for n,(v,i,a,b,s) in D.items():
        if int(n[1])==ax:
            for q in (s[s<a],s[s>b+125]): z+=list(np.diff(q)/fs*1e3)
    z=np.array(z); print(ax,len(z),np.round([np.median(z),np.percentile(z,99),np.percentile(z,99.9),z.max()],1) if len(z) else '')
def ev(n,Q):
    v,i,a,b,s=D[n]; q=s[(s>=a)&(s<=b)]
    prev=np.array([(x-s[s<x].max()) if (s<x).any() else 10**9 for x in q]); 
    return q[(prev>Q*fs/1e3)&(q-W>=a)] if len(q) else q
def idx(x,s): # d.s for 20 ms before each t
    return np.convolve(x,s[::-1],'valid')
for Q in (20,50,100):
  for wn in ('W1','W2'):
    print('== quiet',Q,wn)
    for ax in range(1,9):
        segs=[];tr=[];loc=[]
        for n in D:
            if int(n[1])!=ax or (ax==6 and 16<=int(n[3:])<=48): continue
            v,i,a,b,s=D[n]; e=ev(n,Q); r=len(e)/((b-a)/fs)
            if not .05<=r<=1: continue
            for p in e:
                q=p if wn=='W1' else upstroke(v,p)
                if q-W>=a: segs.append(i[q-W:q]); loc.append((n,q))
            tr.append(f'{n}:{len(e)}')
        X=np.array(segs)
        if len(X)<2: print(ax,'n',len(X)); continue
        m=X.mean(0); se=X.std(0,ddof=1)/len(X)**.5
        km=int(np.argmin(m)); kM=km+int(np.argmax(m[km:])); kg=int(np.argmax(m))
        S=m/np.sqrt(m@m); z=[];w1=[];w2=[];zl=[]
        cc=np.corrcoef(X); dist=1; reps=[0]
        for k in range(1,len(X)):
            if max(cc[k,j] for j in reps)<.95: reps.append(k)
        for n in {l[0] for l in loc}:
            v,i,a,b,s=D[n]; y=idx(i[a:b],S); mu,sd=y.mean(),y.std(); w1.append((abs(y-mu)<sd).mean()); w2.append((abs(y-mu)<2*sd).mean())
            for (nn,q),x in zip(loc,X):
                if nn==n:
                    z.append((x@S-mu)/sd)
        ek=m[:km]; el=slice(W-int(14/.08),W-int(8/.08)); 
        print(ax,'n',len(X),'distinct',len(reps),'min %.2f@-%.1f(%.1f) max %.2f@-%.1f(%.1f) gm@-%.1f ratio %.2f'%(m[km],(W-km)*.08,m[km]/se[km],m[kM],(W-kM)*.08,m[kM]/se[kM],(W-kg)*.08,-m[km]/m[kM]),'w1 %.3f-%.3f w2 %.3f-%.3f'%(min(w1),max(w1),min(w2),max(w2)),'>2SD %d/%d'%((np.array(z)>2).sum(),len(z)),'min z %.1f'%min(z),tr)
E
python s6.py
```

```
free-running ISI, stimulus off: per axon, median and max of ISI<200ms; pct99
1 2340 [10.2 12.3 13.4 13.8]
2 352 [15.4 16.5 16.5 16.5]
3 2238 [ 7.1  8.2  8.2 13.7]
4 1970 [11.8 13.3 19.7 24.2]
5 2089 [ 6.6 10.6 11.2 11.5]
6 4906 [ 8.7 10.9 11.  16.9]
7 1089 [ 9.4 10.2 10.3 13.1]
8 1097 [14.8 17.5 17.6 17.7]
== quiet 20 W1
1 n 15 distinct 9 min -0.39@-5.9(-24.3) max 0.46@-2.4(10.7) gm@-2.4 ratio 0.85 w1 0.681-0.682 w2 0.953-0.954 >2SD 13/15 min z 1.8 ['a1t11:4', 'a1t12:5', 'a1t14:1', 'a1t15:5']
2 n 4 distinct 3 min -0.39@-6.2(-2.8) max 0.66@-2.2(9.1) gm@-2.2 ratio 0.58 w1 0.685-0.685 w2 0.955-0.955 >2SD 4/4 min z 3.7 ['a2t01:4']
3 n 5 distinct 5 min -0.38@-4.6(-1.9) max 0.13@-0.8(0.8) gm@-9.4 ratio 2.99 w1 0.686-0.686 w2 0.952-0.953 >2SD 3/5 min z -0.6 ['a3t04:2', 'a3t08:3']
4 n 12 distinct 12 min -0.18@-6.4(-3.0) max 0.12@-1.4(2.5) gm@-1.4 ratio 1.50 w1 0.685-0.687 w2 0.952-0.953 >2SD 6/12 min z -0.4 ['a4t16:2', 'a4t18:10']
5 n 27 distinct 27 min -1.15@-4.5(-5.1) max 0.84@-0.6(6.0) gm@-0.6 ratio 1.36 w1 0.680-0.689 w2 0.956-0.957 >2SD 14/27 min z -0.3 ['a5t02:9', 'a5t03:6', 'a5t04:1', 'a5t06:8', 'a5t20:3']
6 n 11 distinct 11 min -0.28@-6.2(-4.4) max 0.22@-0.9(2.6) gm@-0.9 ratio 1.29 w1 0.682-0.686 w2 0.953-0.955 >2SD 4/11 min z 0.9 ['a6t01:1', 'a6t03:1', 'a6t08:1', 'a6t11:1', 'a6t49:2', 'a6t51:3', 'a6t52:2']
7 n 20 distinct 20 min -0.47@-5.4(-3.6) max 0.19@-1.8(2.8) gm@-1.8 ratio 2.51 w1 0.680-0.681 w2 0.956-0.957 >2SD 7/20 min z -1.5 ['a7t08:3', 'a7t09:9', 'a7t11:1', 'a7t12:7']
8 n 7 distinct 7 min -0.18@-10.6(-2.8) max 0.16@-2.3(3.7) gm@-2.3 ratio 1.09 w1 0.690-0.690 w2 0.952-0.952 >2SD 1/7 min z 0.7 ['a8t02:7']
== quiet 20 W2
1 n 15 distinct 9 min -0.39@-5.6(-25.3) max 0.46@-2.0(10.9) gm@-2.0 ratio 0.85 w1 0.681-0.682 w2 0.954-0.954 >2SD 13/15 min z 1.8 ['a1t11:4', 'a1t12:5', 'a1t14:1', 'a1t15:5']
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; . v/bin/activate; cat > s7.py <<'E'
exec(open('s5.py').read().split("for rd in 'ABC'")[0])
import zlib
def info(n,Q=50):
    v,i,a,b,s=D[n]; q=s[(s>=a)&(s<=b)]
    if not len(q): return q,q
    prev=np.array([(x-s[s<x].max()) if (s<x).any() else 10**9 for x in q]); return q,q[(prev>Q*fs/1e3)&(q-W>=a)]
one=[n for n in D if not(n[1]=='6' and 16<=int(n[3:])<=48)]
def two(X):
    m=X.mean(0); se=X.std(0,ddof=1)/len(X)**.5; km=int(np.argmin(m)); kM=km+int(np.argmax(m[km:])); return m[km]<-2*se[km] and m[kM]>2*se[kM] and kM>km
def zs(X,ends):
    m=X.mean(0); S=m/np.sqrt(m@m); return S
def run(R,wn='W1',trials=None):
    out={}
    for ax in range(1,9):
        L=[]
        for n in one:
            if int(n[1])!=ax: continue
            v,i,a,b,s=D[n]; q,e=info(n); T=(b-a)/fs; use=q if R=='R0' else e; r=(len(e) if R=='R2' else len(q))/T
            if .05<=r<=1:
                for p in use:
                    k=p if wn=='W1' else upstroke(v,p)
                    L.append((n,k))
        out[ax]=L
    return out
def evaluate(L):
    X=np.array([D[n][1][k-W:k] for n,k in L]); S=zs(X,0); z=[];loo=[]
    st={}
    for j,(n,k) in enumerate(L):
        v,i,a,b,s=D[n]
        def zz(S):
            y=np.convolve(i[a:b],S[::-1],'valid'); return (i[k-W:k]@S-y.mean())/y.std()
        z.append(zz(S))
        o=[q for q in range(len(L)) if q!=j and np.corrcoef(X[q],X[j])[0,1]<.95]
        if o: loo.append(zz(zs(X[o],0)))
    return X,np.array(z),np.array(loo)
def null(L,rng,B=300):
    p2=0;pz=0; fr=[]
    for _ in range(B):
        LL=[(n,int(rng.integers(D[n][2]+W,D[n][3]))) for n,_ in L]
        X=np.array([D[n][1][k-W:k] for n,k in LL]); p2+=two(X); S=zs(X,0)
        # z with trial sd approximated on a coarse subset
        zz=[]
        for (n,k),x in zip(LL,X):
            zz.append(x@S/SD(n,S))
        zz=np.array(zz); pz+=(zz>2).all(); fr.append((zz>2).mean())
    return p2/B,pz/B,np.mean(fr)
AC={}
def SD(n,S):
    if n not in AC:
        v,i,a,b,s=D[n]; x=i[a:b]-i[a:b].mean(); f=np.fft.rfft(x,2*len(x)); c=np.fft.irfft(abs(f)**2)[:W]/len(x)
        from scipy.linalg import toeplitz; AC[n]=toeplitz(c)
    return np.sqrt(S@AC[n]@S)
rng=np.random.default_rng(0)
for R in ('R0','R1','R2'):
    o=run(R)
    for ax,L in o.items():
        if R=='R0': L=[(n,k) for n,k in L if k>=W]
        if len(L)<2: print(R,ax,'n',len(L),L); continue
        X,z,l=evaluate(L); print(R,ax,'n',len(L),'two',bool(two(X)),'>2SD %d/%d min %.1f'%((z>2).sum(),len(z),z.min()),'LOO %d/%d %s'%((l>2).sum(),len(l),np.round(l,1)[:8]),'null two %.2f all>2 %.2f frac>2 %.2f'%null(L,rng))
E
python s7.py
```

```
Sun Dec 27 22:30:25 UTC 2026
R0 1 n 4 two False >2SD 2/4 min 1.1 LOO 0/4 [ 1.9 -0.2 -0.7  1. ] null two 0.26 all>2 0.03 frac>2 0.49
R0 2 n 4 two True >2SD 4/4 min 3.7 LOO 4/4 [2.5 3.  2.5 2.5] null two 0.21 all>2 0.01 frac>2 0.47
R0 3 n 8 two True >2SD 2/8 min -0.2 LOO 0/8 [ 0.  -0.2  0.2  1.   1.5  0.4  0.3  1.5] null two 0.19 all>2 0.00 frac>2 0.27
R0 4 n 0 []
R0 5 n 1 [('a5t10', np.int64(13766))]
R0 6 n 11 two False >2SD 3/11 min -0.7 LOO 0/11 [-0.8 -1.2  0.2  0.   0.  -0.6 -0.4 -0.4] null two 0.21 all>2 0.00 frac>2 0.19
R0 7 n 0 []
R0 8 n 0 []
R1 1 n 1 [('a1t14', np.int64(13619))]
R1 2 n 4 two True >2SD 4/4 min 3.7 LOO 4/4 [2.5 3.  2.5 2.5] null two 0.26 all>2 0.00 frac>2 0.47
R1 3 n 0 []
R1 4 n 0 []
R1 5 n 0 []
R1 6 n 2 two True >2SD 2/2 min 2.9 LOO 0/2 [1.  0.8] null two 0.27 all>2 0.60 frac>2 0.80
R1 7 n 0 []
R1 8 n 0 []
R2 1 n 10 two True >2SD 10/10 min 2.3 LOO 9/10 [3.  4.2 4.  1.9 3.4 3.9 3.7 3.9] null two 0.19 all>2 0.00 frac>2 0.20
R2 2 n 9 two True >2SD 5/9 min 0.8 LOO 3/9 [1.1 2.8 0.4 1.  1.5 1.3 2.7 1.3] null two 0.10 all>2 0.00 frac>2 0.23
R2 3 n 5 two False >2SD 4/5 min 1.6 LOO 0/5 [1.5 1.3 1.2 1.2 0.9] null two 0.17 all>2 0.01 frac>2 0.40
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > s8.py <<'E'
from s2 import *
for n in ('a1t08','a1t09','a1t10','a1t11'):
    v,i=load(n); a,b=on(i); print(n,'V sd stim %.2f before %.2f'%(v[a:b].std(),v[:a-100].std()),'V range',v.min(),v.max(),'I before',np.median(i[:a-125]),'I after',np.median(i[b+125:]),'mean during',i[a:b].mean(), 'corr V,I lag0 %.2f'%np.corrcoef(v[a:b],i[a:b])[0,1])
    k=[np.corrcoef(v[a+l:b],i[a:b-l])[0,1] for l in range(0,60)]; print('  best lag corr',max(k),np.argmax(np.abs(k))*.08)
# compare a1t10 stimulus to a1t08 aligned
v,i=load('a1t10'); print(i[:40].round(3)); 
for n in ('a1t10','a1t09'):
    v,i=load(n); a,b=on(i); print(n, 'sd first/last sec of V', v[a:a+12500].std(), 'V percentiles',np.percentile(v[a:b],[1,50,99]))
E
python s8.py
cat > m5.py <<'E'
from hhopt import *
import hhopt,time
cos=lambda a,b: float(a@b/np.sqrt((a@a)*(b@b)))
# E1 by scipy bvp / finer continuation
for phi in (1.,1.5):
    s0=rest(phi,80.); p=pulse(4.,1,phi,above=1.02); E1=np.array([7.91,.1173,.3548,.5954]); o=reach(s0,p['end'],phi); prev=None; f=0.;df=.01;t=time.time()
    while f<1 and df>1e-5 and time.time()-t<25:
        g=min(1,f+df); T=p['end']+g*(E1-p['end']); u=o['u'] if prev is None else o['u']+(o['u']-prev[1]['u'])*(g-f)/(f-prev[0])
        n=optimum(s0,T,phi,guess=u,iters=150)
        if n['ok']: prev=(f,o) ; f=g; o=n; df*=1.5
        else: df/=2
    print('E1',phi,'fraction',f,'rms',o['rms'],o['x'][-1],o['ok'],'min V',o['x'][:,0].min(),time.time()-t)
# S1 phi1.5 : is target even reached unconstrained, and with g continuation from phi 1
for E,T in ((25.,[7.2,.112,.3485,.5435]),(-25.,[-3.,.035,.270,.68])):
    T=np.array(T); o=optimum(rest(1.,80.),T,1.,guess=np.full(400,.02),esyn=E,z=50.); g=o['u']; last=1.
    for ph in np.linspace(1,1.5,101)[1:]:
        n=optimum(rest(ph,80.),T,ph,guess=g,esyn=E,z=50.)
        if not n['ok']: break
        g=n['u']; last=ph
    un=reach(rest(last,80.),T,last); print(E,'phi reached',last, n['err'],n['change'],'rms',np.sqrt(np.mean(n['I']**2)),'unc',un['ok'],un['rms'],'cos',cos(un['I'],n['I']))
E
timeout 200 python m5.py
```

```
a1t08 V sd stim 17.43 before 17.55 V range -51.00587 31.734732 I before 0.020148363 I after 0.020148363 mean during 0.01553472 corr V,I lag0 -0.01
  best lag corr 0.005645603436937956 2.64
a1t09 V sd stim 16.61 before 16.78 V range -51.350067 28.695887 I before 0.02074182 I after 0.02074182 mean during 0.015418008 corr V,I lag0 0.02
  best lag corr 0.021747409862112956 0.88
a1t10 V sd stim 0.47 before 0.46 V range -41.963203 -39.686584 I before 0.011610128 I after -0.32829732 mean during 0.010458794 corr V,I lag0 0.24
  best lag corr 0.23604260569270985 0.0
a1t11 V sd stim 2.88 before 16.63 V range -56.02064 35.94107 I before 0.02135383 I after 0.02135383 mean during 0.020331332 corr V,I lag0 0.25
  best lag corr 0.2965256958410982 0.56
[0.012 0.011 0.007 0.012 0.015 0.013 0.013 0.011 0.01  0.011 0.012 0.02
 0.009 0.006 0.005 0.012 0.009 0.009 0.009 0.012 0.013 0.012 0.012 0.013
 0.013 0.01  0.014 0.012 0.012 0.007 0.008 0.015 0.011 0.008 0.012 0.011
 0.012 0.01  0.009 0.011]
a1t10 sd first/last sec of V 0.4727451 V percentiles [-41.6366539  -40.44647598 -39.96124649]
a1t09 sd first/last sec of V 16.772459 V percentiles [-50.58868408 -40.76283073  26.32475853]
E1 1.0 fraction 0.43270823358529015 rms 4.40637830880849 [7.91855432 0.11738464 0.35481568 0.56114644] True min V -11.122922836809314 4.150062561035156
E1 1.5 fraction 0.5271129527688028 rms 4.610503316252547 [8.86929403 0.12956414 0.36623338 0.54614706] True min V -11.212223586986225 3.2623143196105957
25.0 phi reached 1.045 0.00047241017322630086 0.005680391024115581 rms 1.1938288573951397 unc True 1.17910366924871 cos 0.9873538165850213
-25.0 phi reached 1.175 0.0004630665611027318 0.003862335633480743 rms 1.731116677613687 unc True 1.7311336099465757 cos 0.9985651533379747
Shell cwd was reset to
```

**Agent**

Trial 1.10's voltage channel is dead, and the printed end state with h 0.5954 can't be reached cheaply. I have what I need, so I'll write the entry now, checking the chart guidance first.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/e38f8db26cc71dd10ebd9d0eaabb691f/dataviz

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
grep -n -i -E "#[0-9a-f]{6}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -30
mkdir -p entries/forger-2011; cd entries/forger-2011; cp $TMPDIR/hhopt.py .
printf 'ipykernel\nmatplotlib\nnumba\nnumpy\nodfpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: forger-2011
type: reproduction
title: Optimal stimulus shapes for exciting the squid giant axon (Forger et al. 2011)
description: Tests the findings of Forger, Paydarfar and Clay (2011) on PhysioNet's sgamp 1.0.0, which
  holds membrane potential and stimulus current of 8 squid giant axons in 170 trials. It takes
  spike-triggered averages of the noise current in the few trials with rare spikes, and computes the
  minimum-RMS stimuli of the Hodgkin and Huxley model from the paper's equations. The recordings with
  inhibitory currents only, 20 msec currents, raised pH and replayed averages are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_forger_2011.ipynb
  title: Reproducing Forger et al. (2011) from PhysioNet sgamp
  runtime_minutes: 5
helpers:
- squid.py
- hhopt.py
related:
- id: physionet:sgamp/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pcbi.1002089
  relation: reproduces
E
cat > squid.py <<'E'
"""Load PhysioNet sgamp 1.0.0 (squid giant axons) and take spike-triggered averages of its stimulus current.

Where each choice comes from:
- units: the project's page (membrane potential x 0.1; 1 V = 5 uA/cm2; the current with the stimulus off is zero);
- a spike is a peak above 0 mV, aligned at that peak, 20 msec window, W1/W2, 0.05 to 1 Hz: the claims file;
- upstroke (W2): the maximum second derivative of voltage in the 5 msec before the peak (claims file);
- samples are averaged in tens, 125 to 12.5 kHz: a standard choice (0.08 msec, against currents that rise in 0.25);
- which spikes count (`triggers`): an assumption, explained there.
"""
import hashlib
import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy.linalg import toeplitz
from scipy.signal import find_peaks

DATASET, VERSION = "sgamp", "1.0.0"
URL = f"https://physionet.org/files/{DATASET}/{VERSION}/"
SUMS_SHA256 = "2aef9d09de84c7a662289e2dba66ea63bd9cd574ad1b268354a006897d75a40f"   # of SHA256SUMS.txt, target list
FS = 12500.0           # Hz, after averaging samples in tens
W = 250                # samples in the 20 msec window
MS = 1000 / FS
QUIET = 50.0           # msec without a spike before a spike that counts as elicited (see `triggers`)
SUMS = {}


def fetch(path):
    """One file of the pinned version, checked against its published SHA-256."""
    for wait in (1, 3, 9, 27, 0):
        try:
            r = requests.get(URL + path, timeout=120)
            if r.ok: break
        except requests.RequestException:
            if not wait: raise
        time.sleep(wait)
    r.raise_for_status()
    digest = hashlib.sha256(r.content).hexdigest()
    expected = SUMS_SHA256 if path == "SHA256SUMS.txt" else SUMS[path]
    if digest != expected: raise ValueError(f"{path}: SHA-256 differs")
    return r.content


def load_sums():
    for line in fetch("SHA256SUMS.txt").decode().splitlines():
        digest, path = line.split(None, 1); SUMS[path.strip()] = digest
    return SUMS


def read_trial(name):
    """Both channels of raw/<name> in mV and uA/cm2, with the stimulus period and the spikes."""
    header = fetch(f"raw/{name}.hea").decode()
    x = np.frombuffer(fetch(f"raw/{name}.dat"), "<i2").reshape(-1, 2)
    fs = int(header.split()[2]); gains = re.findall(r"16 ([\d.]+)\((-?\d+)\)/(\S+)", header)
    q = len(x) // 10 * 10
    v, i = [((x[:q, k] - float(g[1])) / float(g[0])).reshape(-1, 10).mean(1) for k, g in enumerate(gains)]
    t = dict(name=name, axon=int(name[1]), trial=int(name[3:]), fs=fs, seconds=len(x) / fs, units=gains[0][2],
             v=(v * 100).astype("f4"), raw_i=(i * 5).astype("f4"))
    t["spikes"] = find_peaks(t["v"], height=0, distance=int(0.003 * FS), prominence=30)[0]
    sd = t["raw_i"][:len(t["raw_i"]) // W * W].reshape(-1, W).std(1)       # stimulus on: 20 msec blocks that vary
    on = np.flatnonzero(sd > max(0.25 * np.median(sd[sd > 0.02]) if (sd > 0.02).any() else 0.02, 0.012))
    a, b = on[0] * W, (on[-1] + 1) * W
    t["a"], t["b"] = int(a), int(b)
    t["zero"] = float(np.median(t["raw_i"][:a - 125]))
    t["i"] = t["raw_i"] - t["zero"]
    return t


def load_all(workers=6):
    names = sorted(p[4:-4] for p in SUMS if p.startswith("raw/") and p.endswith(".hea"))
    with ThreadPoolExecutor(workers) as pool:
        return {t["name"]: t for t in pool.map(read_trial, names)}


def tables():
    """Irms.txt and the trial table of Recording-Info.ods, one row a trial."""
    irms = {}
    for line in fetch("Irms.txt").decode().split("\n"):
        if line.strip():
            k, val = line.split(); a, n = k.split("."); irms[f"a{a}t{n}"] = val
    raw = pd.read_excel(io.BytesIO(fetch("Recording-Info.ods")), engine="odf", header=None, dtype=str)
    start = next(r for r in range(len(raw)) if str(raw.iloc[r, 0]).startswith("AXON 1")) + 2
    rows = []
    for ax in range(8):
        n = 0
        for r in range(start, len(raw)):
            c = [str(x) for x in raw.iloc[r, ax * 5:ax * 5 + 4]]
            if c[0] == "nan": continue
            n += 1; rows.append(dict(name=f"a{ax + 1}t{n:02d}", label=c[0], decay=c[1].strip(), interval=c[2], vrms=c[3]))
    return irms, pd.DataFrame(rows).set_index("name")


def decay_time(x):
    """Lag in msec at which the autocorrelation of the stimulus falls to 1/e, and to 0.1."""
    x = x - x.mean(); f = np.fft.rfft(x, 2 * len(x)); c = np.fft.irfft(np.abs(f)**2)[:1500]; c /= c[0]
    return [float(np.flatnonzero(c < q)[0] * MS) for q in (np.exp(-1), 0.1)]


def in_stimulus(t):
    s = t["spikes"]; return s[(s >= t["a"]) & (s <= t["b"])]


def silence_before(t):
    """msec since the previous spike of the record, for each spike during the stimulus."""
    s = t["spikes"]
    return np.array([(p - s[s < p].max()) * MS if (s < p).any() else np.inf for p in in_stimulus(t)])


def elicited(t, quiet=QUIET):
    s = in_stimulus(t)
    return s[(silence_before(t) > quiet) & (s - W >= t["a"])] if len(s) else s


def rate(t, spikes):
    return len(spikes) / ((t["b"] - t["a"]) / FS)


def upstroke(t, p):
    n = int(round(5 / MS)); d2 = np.convolve(np.diff(t["v"][p - n - 4:p + 1], 2), np.ones(3) / 3, "same")
    return p - n - 3 + int(np.argmax(d2[:-3]))


def triggers(trials, axon, rule="elicited", end="W1", quiet=QUIET):
    """Window ends (trial name, sample) of the spikes that enter one axon's average.

    The paper says that the intensity was set "so that spikes were elicited infrequently (0.05-1 Hz)" and that
    trials had "rare action potentials (<1 Hz)" (Results, Optimization using noisy perturbations, paragraph 1;
    Figure 3 legend). It describes axons that rest between spikes. Axons of this dataset also fire on their own,
    so the rule for which spikes count has readings the paper does not foresee:
      'all'      trials with 0.05 to 1 Hz counting every spike during the stimulus, and all those spikes;
      'elicited' the same trials, and only spikes after `quiet` msec of silence whose 20 msec window lies in the
                 stimulus: the noise cannot have elicited a spike of a train already running (the main analysis);
      'relaxed'  as 'elicited', but the rate of 0.05 to 1 Hz counts elicited spikes only. It admits trials that fire
                 at tens of Hz, which the legend excludes, and is a variant.
    """
    out = []
    for t in trials:
        if t["axon"] != axon: continue
        every, some = in_stimulus(t), elicited(t, quiet)
        r = rate(t, some if rule == "relaxed" else every)
        if not 0.05 <= r <= 1: continue
        for p in every if rule == "all" else some:
            q = int(p) if end == "W1" else upstroke(t, int(p))
            if q >= W: out.append((t["name"], q))
    return out


def segments(T, ends):
    return np.array([T[n]["i"][q - W:q] for n, q in ends], float)


def phases(X):
    """Average, its SEM, and the two-phase test: a minimum below -2 SEM followed by a maximum above 2 SEM."""
    m = X.mean(0); se = X.std(0, ddof=1) / np.sqrt(len(X))
    lo = int(np.argmin(m)); hi = lo + int(np.argmax(m[lo:])); g = int(np.argmax(m))
    return dict(mean=m, sem=se, tmin=(W - lo) * MS, tmax=(W - hi) * MS, tglobal=(W - g) * MS, min=m[lo], max=m[hi],
                zmin=m[lo] / se[lo], zmax=m[hi] / se[hi], ratio=-m[lo] / m[hi],
                two=bool(hi > lo and m[lo] < -2 * se[lo] and m[hi] > 2 * se[hi]))


def unit(s):
    return s / np.sqrt(s @ s)


def cosine(a, b):
    return float(unit(a) @ unit(b))


def index(t, s):
    """d . s for the 20 msec before every time point whose window lies in the stimulus (s has unit norm)."""
    return np.convolve(t["i"][t["a"]:t["b"]].astype(float), s[::-1], "valid")


def scores(T, ends, X, leave_out=False):
    """Similarity index of each spike in SD from its trial's mean. With leave_out, the average omits the spike and
    any other spike on the same stretch of repeated noise (correlation above 0.95)."""
    out = []
    for j, (n, q) in enumerate(ends):
        Y = X
        if leave_out:
            keep = [k for k in range(len(X)) if k != j and np.corrcoef(X[k], X[j])[0, 1] < 0.95]
            if not keep: continue
            Y = X[keep]
        s = unit(Y.mean(0)); y = index(T[n], s); out.append((X[j] @ s - y.mean()) / y.std())
    return np.array(out)


def null(T, ends, rng, repeats=300):
    """The same two tests with as many random times in the same trials: how often each is passed by chance."""
    cov = {}
    for n in {n for n, _ in ends}:
        x = T[n]["i"][T[n]["a"]:T[n]["b"]].astype(float); x = x - x.mean()
        cov[n] = toeplitz(np.fft.irfft(np.abs(np.fft.rfft(x, 2 * len(x)))**2)[:W] / len(x))
    two = above = 0
    for _ in range(repeats):
        e = [(n, int(rng.integers(T[n]["a"] + W, T[n]["b"]))) for n, _ in ends]
        X = segments(T, e); two += phases(X)["two"]; s = unit(X.mean(0))
        above += all(x @ s > 2 * np.sqrt(s @ cov[n] @ s) for (n, _), x in zip(e, X))
    return two / repeats, above / repeats
E
cat questions/x 2>/dev/null; sed -n '/^  - /p' /dev/null; node -v
```

```
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 11 more lines not kept]
```

**Agent**

Now the notebook itself, built from a script outside the entry. Code goes first; I'll write conclusions once I've seen the executed numbers.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/cells.py <<'PY'
C=[]
def md(s): C.append(('md',s.strip('\n'),[]))
def code(s,*tags): C.append(('code',s.strip('\n'),list(tags)))
exec(open(__import__('os').environ['TMPDIR']+'/text.py').read())   # TXT: markdown conclusions
md(TXT['header'])
code('''
import zlib
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import squid, hhopt
from squid import W, MS, FS
pd.set_option("display.width", 170, "display.max_columns", 30, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666", "font.size": 9,
                     "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666", "lines.linewidth": 1.6})
BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#9c9c9c"
AXONS = range(1, 9)
def rng(claim, k=0): return np.random.default_rng(zlib.crc32(f"forger-2011/{claim}".encode()) + k)
SEEDS = (0, 1000, 2000, 3000, 4000)
''')
md('''## Data check

Every signal file is read into memory, checked against its published SHA-256 and averaged in tens of samples (125 to
12.5 kHz). The scaling is the one the project's page gives.''')
code('''
sums = squid.load_sums()
T = squid.load_all()
irms, info = squid.tables()
noise = {n: t for n, t in T.items() if irms[n] != "PULSE"}
rows = []
for n, t in T.items():
    s = squid.in_stimulus(t); x = t["i"][t["a"]:t["b"]]
    rows.append(dict(name=n, axon=t["axon"], decay=info.decay[n] if n in noise else "pulse", on_s=(t["b"] - t["a"]) / FS,
        rms=np.sqrt((x**2).mean()), mean=x.mean(), skew=((x - x.mean())**3).mean() / x.std()**3,
        ac_1e=squid.decay_time(x)[0], spikes=len(s), rate=squid.rate(t, s), elicited=len(squid.elicited(t)),
        before=int((t["spikes"] < t["a"]).sum()), vmin=t["v"].min(), vmax=t["v"].max(), imin=t["i"].min(), imax=t["i"].max()))
trials = pd.DataFrame(rows).set_index("name")
print(len(sums), "files listed;", len(T), "trials read from", len({t["axon"] for t in T.values()}), "axons, sampling rates", {t["fs"] for t in T.values()},
      "Hz, header units", {t["units"] for t in T.values()})
print("record length %.1f to %.1f s; noise on for %.1f to %.1f s" % (min(t["seconds"] for t in T.values()), max(t["seconds"] for t in T.values()),
      trials.on_s[list(noise)].min(), trials.on_s[list(noise)].max()))
print("V %.0f to %.0f mV; I %.2f to %.2f uA/cm2" % (trials.vmin.min(), trials.vmax.max(), trials.imin.min(), trials.imax.max()))
print("\\ntrials by axon and labelled decay constant"); print(trials.groupby(["axon", "decay"]).size().unstack(fill_value=0))
print("\\nlabels of the interval between PSCs:", info.interval[list(noise)].str.strip().value_counts().to_dict())
def expected_lag(td, tr=0.25, step=0.08):
    l = np.arange(0, 60, step); c = (td * np.exp(-l / td) - tr * np.exp(-l / tr)) / (td - tr); return l[np.flatnonzero(c < np.exp(-1))[0]]
print("\\nlag at which the autocorrelation of the current falls to 1/e, msec, against that of PSCs with 0.25 msec rise")
for lab, td in (("1 msec", 1), ("10 msec", 10)):
    v = trials[trials.decay == lab].ac_1e; print("  labelled %-8s median %.2f, range %.2f to %.2f; expected %.2f" % (lab, v.median(), v.min(), v.max(), expected_lag(td)))
print("  expected for 20 msec: %.2f" % expected_lag(20))
print("\\nlargest |mean| / RMS of a noise trial: %.3f; skewness %.2f to %.2f" % ((trials.loc[list(noise), "mean"].abs() / trials.rms[list(noise)]).max(), trials["skew"][list(noise)].min(), trials["skew"][list(noise)].max()))
print("\\nspikes during the noise, all trials:", int(trials.spikes[list(noise)].sum()), "; trials with none:", int((trials.spikes[list(noise)] == 0).sum()))
print("noise trials by firing rate during the noise:", pd.cut(trials.rate[list(noise)], [-1, 0, 0.05, 1, 5, 20, 200], labels=["0", "0-0.05", "0.05-1", "1-5", "5-20", ">20"]).value_counts(sort=False).to_dict())
''', 'sanity')
code('''
print("SHA-256 of each file read (first 16 characters; each was checked in full)")
read = ["Irms.txt", "Recording-Info.ods"] + [f"raw/{n}.{e}" for n in T for e in ("hea", "dat")]
for k in range(0, len(read), 5): print("  ".join(f"{p.replace('raw/', '')} {sums[p][:16]}" for p in read[k:k + 5]))
''')
md('''### Which spikes can be used

The paper's axons rest until the noise elicits a spike. The axons here also fire on their own. The next cell measures that
firing with the stimulus off, and lists every noise trial with a rate of 0.05 to 1 Hz.''')
code('''
print("intervals between spikes with the stimulus off, under 200 msec")
for a in AXONS:
    z = np.concatenate([np.diff(q) * MS for t in T.values() if t["axon"] == a for q in (t["spikes"][t["spikes"] < t["a"]], t["spikes"][t["spikes"] > t["b"] + 125])])
    z = z[z < 200]; print("  axon %d: %4d intervals, median %.1f msec, longest %.1f" % (a, len(z), np.median(z), z.max()))
print("\\nnoise trials with 0.05 to 1 Hz, counting every spike during the noise")
for n in noise:
    if 0.05 <= trials.rate[n] <= 1:
        t = T[n]; s = squid.in_stimulus(t)
        print("  %s decay %-7s %.2f Hz, %2d spikes before the noise, sec after its start: %s; elicited %d" % (n, info.decay[n], trials.rate[n], trials.before[n], np.round((s - t["a"]) / FS, 3).tolist(), trials.elicited[n]))
one = [T[n] for n in noise if info.decay[n] == "1 msec"]
ten = [T[n] for n in noise if info.decay[n] == "10 msec"]
RULES = ("all", "elicited", "relaxed")
ends = {(r, e, a): squid.triggers(one, a, r, e) for r in RULES for e in ("W1", "W2") for a in AXONS}
print("\\nspikes entering each axon's average (trials pooled, T2)")
print(pd.DataFrame({r: {a: len(ends[r, "W1", a]) for a in AXONS} for r in RULES}).T.to_string())
print("\\n'relaxed' takes spikes from trials that fire at (Hz, every spike):", {r: round(float(np.median([trials.rate[n] for n in {n for a in AXONS for n, _ in ends['relaxed', 'W1', a]}])), 1) for r in ["median"]})
''')
md(TXT['rules'])
md('''### Problems found in the dataset

Each cell shows one problem and can be run after the loading cell.''')
code('''
# Conditions of the paper that no trial holds
print("decay constants in Recording-Info.ods:", sorted(info.decay[list(noise)].unique()), "(the paper: 1 and 20 msec)")
print("noise trials whose current is not balanced (|mean| > 0.2 RMS, as inhibitory currents alone would give):", int(((trials["mean"].abs() / trials.rms)[list(noise)] > 0.2).sum()))
print("longest noise stimulus %.1f sec (the paper: a 100 sec trial)" % trials.on_s[list(noise)].max())
text = " ".join(info.astype(str).values.ravel()).lower(); print("'ph' or 'inhibit' in the trial table:", "ph " in text, "inhibit" in text)
print("trials that are not noise:", [n for n in T if n not in noise], "(square pulses, listed below)")
for n in T:
    if n in noise: continue
    t = T[n]; up = t["i"] > 0.3; d = np.diff(np.r_[0, up.astype(int), 0]); s, e = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    follow = [((t["spikes"] >= x) & (t["spikes"] < x + 125)).any() for x in s]
    print("  %s %2d pulses, %.1f to %.1f msec, %.1f uA/cm2, lowest current %.2f; followed by a spike within 10 msec: %d" % (n, len(s), ((e - s) * MS).min(), ((e - s) * MS).max(), np.median([t["i"][x + 3:y - 3].mean() for x, y in zip(s, e)]), t["i"].min(), sum(follow)))
''', 'finding-conditions-missing')
code('''
# The same noise was replayed in most trials: correlate the first 2 sec of every pair of 1 msec stimuli, at any lag
seg = {n: (lambda x: (x - x.mean()) / x.std())(T[n]["i"][T[n]["a"]:T[n]["a"] + 25000:4].astype(float)) for n in noise if trials.on_s[n] > 2.1}
F = {n: np.fft.rfft(x, 2**14) for n, x in seg.items()}; left = list(seg); groups = []
while left:
    g = [m for m in left if np.fft.irfft(F[left[0]] * np.conj(F[m])).max() / len(seg[m]) > 0.8]; groups.append(g); left = [m for m in left if m not in g]
for g in sorted(groups, key=len, reverse=True)[:6]: print(len(g), "trials with the same noise, axons", sorted({int(n[1]) for n in g}), "decay", {info.decay[n] for n in g}, "e.g.", g[:6])
print(len(seg), "trials,", len(groups), "different stimuli (scaled copies count as the same)")
''', 'finding-repeated-noise')
code('''
# RMS currents in Irms.txt against the traces, with the stimulus-off current set to zero as the page asks
q = pd.DataFrame({"listed": {n: float(irms[n]) for n in noise}, "trace": trials.rms[list(noise)], "offset": {n: T[n]["zero"] for n in noise}})
q["listed/trace"] = q.listed / q.trace; q["trace with offset"] = np.sqrt(q.trace**2 + q.offset**2)
print(q[(q["listed/trace"] - 1).abs() > 0.03].round(4)); print("ratio in all others: %.3f to %.3f" % (q[(q["listed/trace"] - 1).abs() <= 0.03]["listed/trace"].min(), q[(q["listed/trace"] - 1).abs() <= 0.03]["listed/trace"].max()))
''', 'finding-irms')
code('''
# Trial 1.10: the voltage channel does not follow the axon
for n in ("a1t08", "a1t09", "a1t10"):
    t = T[n]; on = slice(t["a"], t["b"]); print("%s stimulus RMS %.2f, V %.1f to %.1f mV, SD during the noise %.2f mV, spikes %d, current before %.3f and after %.3f uA/cm2" % (n, trials.rms[n], t["v"].min(), t["v"].max(), t["v"][on].std(), len(t["spikes"]), t["zero"], np.median(t["raw_i"][t["b"] + 125:])))
''', 'finding-trial-1-10')
code('''
# Pulse trials: the label gives the pulse as 5 V = 25 uA/cm2
raw = pd.read_excel(squid.io.BytesIO(squid.fetch("Recording-Info.ods")), engine="odf", header=None, dtype=str)
print({x for x in raw.values.ravel() if isinstance(x, str) and "Pulse" in x})
for n in T:
    if n not in noise: print(n, "highest stimulus voltage recorded %.2f V = %.1f uA/cm2 at 5 uA/cm2 per V" % (trials.imax[n] / 5, trials.imax[n]))
''', 'finding-pulse-amplitude')

# ---------- averages
md('''## Spike-triggered averages (Figures 3 and 4)

The averages behind the claims below, for each axon and rule. A two-phase average has a minimum more than 2 SEM below zero,
then a maximum more than 2 SEM above it.''')
code('''
A = {}
for k, e in ends.items():
    if len(e) >= 2: A[k] = dict(squid.phases(squid.segments(T, e)), n=len(e), X=squid.segments(T, e), ends=e)
def table(rule, end):
    return pd.DataFrame([dict(axon=a, n=r["n"], min=r["min"], t_min=-r["tmin"], z_min=r["zmin"], max=r["max"], t_max=-r["tmax"], z_max=r["zmax"], t_global_max=-r["tglobal"], ratio=r["ratio"], two_phases=r["two"])
                         for (ru, en, a), r in A.items() if ru == rule and en == end]).set_index("axon").round(2)
for rule in RULES:
    for end in ("W1", "W2"): print(f"--- {rule}, {end} (uA/cm2; msec before the end of the window; z in SEM)"); print(table(rule, end))
fig, ax = plt.subplots(2, 4, figsize=(11, 4.6), sharex=True); tt = (np.arange(W) - W) * MS
for a, p in zip(AXONS, ax.flat):
    for rule, c in (("relaxed", GRAY), ("elicited", BLUE)):
        r = A.get((rule, "W1", a))
        if r is None: continue
        m = r["mean"] / r["max"]; se = r["sem"] / r["max"]; p.fill_between(tt, m - 2 * se, m + 2 * se, color=c, alpha=0.2, lw=0); p.plot(tt, m, color=c, label=f"{rule}, n = {r['n']}")
    p.axhline(0, color="#cccccc", lw=0.6, zorder=0); p.set_ylim(-4, 3); p.set_title(f"axon {a}", fontsize=9); p.legend(frameon=False, fontsize=7, loc="lower left")
for p in ax[1]: p.set_xlabel("msec before the peak voltage")
for p in ax[:, 0]: p.set_ylabel("current / late maximum")
fig.suptitle("Average current before a spike, with 2 SEM, scaled to its late maximum (1 msec currents)", fontsize=10); fig.tight_layout(); plt.show()
v = np.concatenate([np.r_[(r["mean"] - 2 * r["sem"]) / r["max"], (r["mean"] + 2 * r["sem"]) / r["max"]] for k, r in A.items() if k[1] == "W1" and k[0] != "all"]); print("plotted values run from %.1f to %.1f; the axes from -4 to 3" % (v.min(), v.max()))
''')
md(TXT['q_gauss'])
code('''
def shares(rule, end, by_trial=False):
    out = []
    for a in AXONS:
        if (rule, end, a) not in A: continue
        r = A[rule, end, a]; groups = {n: [e for e in r["ends"] if e[0] == n] for n in {n for n, _ in r["ends"]}}
        for n, e in groups.items():
            if by_trial and len(e) < 2: continue
            s = squid.unit(squid.segments(T, e).mean(0) if by_trial else r["mean"]); y = squid.index(T[n], s); z = (y - y.mean()) / y.std()
            out.append((a, n, 100 * (abs(z) < 1).mean(), 100 * (abs(z) < 2).mean(), (z**3).mean(), (z**4).mean() - 3, 100 * (z > 2).mean()))
    return pd.DataFrame(out, columns=["axon", "trial", "within 1 SD %", "within 2 SD %", "skewness", "excess kurtosis", "above 2 SD %"])
print("elicited, W1, trials pooled"); print(shares("elicited", "W1").round(2).to_string(index=False))
print("\\nrange over axons and trials (Gaussian: 68.3, 95.4; accepted 61.5 to 75.1 and 85.9 to 100)")
for rule in RULES:
    for end in ("W1", "W2"):
        for by in (False, True):
            d = shares(rule, end, by); print("  %-8s %s %s: %2d trials, %d axons, 1 SD %.1f to %.1f, 2 SD %.1f to %.1f" % (rule, end, "T1" if by else "T2", len(d), d.axon.nunique(), d.iloc[:, 2].min(), d.iloc[:, 2].max(), d.iloc[:, 3].min(), d.iloc[:, 3].max()))
''', 'claim:fig3d-index-gaussian')
md(TXT['r_gauss'])
md(TXT['q_2sd'])
code('''
Z = {}
for (rule, end, a), r in A.items():
    z = squid.scores(T, r["ends"], r["X"]); l = squid.scores(T, r["ends"], r["X"], leave_out=True); Z[rule, end, a] = z
    print("%-8s %s axon %d: above 2 SD %2d of %2d, lowest %5.2f | spike left out of the average: %2d of %2d" % (rule, end, a, (z > 2).sum(), len(z), z.min(), (l > 2).sum(), len(l)), "|", np.round(z, 1).tolist() if len(z) <= 4 else "")
print("\\nT1: one trial, a2t01, is the only one with two or more elicited spikes:", [n for n in noise if 0.05 <= trials.rate[n] <= 1 and trials.elicited[n] >= 2])
print("\\nwith as many random times in the same trials, share of repeats in which all exceed 2 SD, over five seeds (elicited, W1)")
NULL = {a: [squid.null(T, A["elicited", "W1", a]["ends"], rng("fig3d-spikes-above-2sd", k)) for k in SEEDS] for a in AXONS if ("elicited", "W1", a) in A}
for a, v in NULL.items(): print("  axon %d, n = %d:" % (a, A["elicited", "W1", a]["n"]), [round(x[1], 2) for x in v])
print("\\nsilence that a spike must follow to count as elicited, W1: spikes above 2 SD by axon")
for quiet in (30, 50, 100, 200):
    o = {}
    for a in AXONS:
        e = squid.triggers(one, a, "elicited", "W1", quiet)
        if len(e) >= 2: z = squid.scores(T, e, squid.segments(T, e)); o[a] = f"{(z > 2).sum()}/{len(z)}"
    print("  %3d msec:" % quiet, o)
''', 'claim:fig3d-spikes-above-2sd')
md(TXT['r_2sd'])
md(TXT['q_seven'])
code('''
rows = []
for a in AXONS:
    k = ("elicited", "W1", a); rows.append(dict(axon=a, elicited_spikes=len(ends[k]), stimulus_replayed="no", equal_RMS_pulses="no",
        gaussian_index=bool(k in A), spikes_above_2SD=f"{(Z[k] > 2).sum()}/{len(Z[k])}" if k in Z else "not testable"))
print(pd.DataFrame(rows).to_string(index=False))
''', 'claim:seven-axons-confirmed')
md(TXT['r_seven'])
md(TXT['q_two'])
code('''
for rule in RULES:
    for end in ("W1", "W2"):
        r = {a: A[rule, end, a]["two"] for a in AXONS if (rule, end, a) in A}; print("%-8s %s: two phases in %d of %d axons; without: %s" % (rule, end, sum(r.values()), len(r), [a for a, v in r.items() if not v]))
print("\\nT1, a2t01 alone is axon 2's average above")
print("\\nshare of averages of as many random times that pass the same test, over five seeds (elicited, W1)")
NULL2 = {a: [squid.null(T, A["elicited", "W1", a]["ends"], rng("fig4-two-phases", k))[0] for k in SEEDS] for a in AXONS if ("elicited", "W1", a) in A}
for a, v in NULL2.items(): print("  axon %d, n = %d:" % (a, A["elicited", "W1", a]["n"]), np.round(v, 2).tolist())
one_seed = {a: round(squid.null(T, A["relaxed", "W1", a]["ends"], rng("fig4-two-phases", 1))[0], 2) for a in AXONS if ("relaxed", "W1", a) in A}; print("  relaxed:", one_seed)
print("\\nrelaxed, W1, other silences: axons with two phases")
for quiet in (30, 50, 100):
    o = {a: squid.triggers(one, a, "relaxed", "W1", quiet) for a in AXONS}; p = {a: squid.phases(squid.segments(T, e)) for a, e in o.items() if len(e) >= 2}; print("  %3d msec: %d of %d, n = %s" % (quiet, sum(x["two"] for x in p.values()), len(p), {a: len(o[a]) for a in p}))
''', 'claim:fig4-two-phases')
md(TXT['r_two'])
md(TXT['q_peak'])
code('''
for rule in RULES:
    for end in ("W1", "W2"):
        shift = {a: (np.mean([q for _, q in ends[rule, "W1", a]]) - np.mean([q for _, q in ends[rule, end, a]])) * MS for a in AXONS if (rule, end, a) in A}
        r = {a: A[rule, end, a]["tglobal"] + shift[a] for a in shift}; print("%-8s %s: maximum within 5 msec before the peak voltage in %d of %d axons; msec before it:" % (rule, end, sum(v <= 5 for v in r.values()), len(r)), {a: round(float(v), 1) for a, v in r.items()})
''', 'claim:fig4-peak-few-msec')
md(TXT['r_peak'])
md(TXT['q_early'])
code('''
def early(r):
    m, se = r["mean"], r["sem"]; lo = int(np.argmin(m)); w = np.arange(W - int(14 / MS), min(W - int(8 / MS), lo))
    if not len(w): return None
    k = w[np.argmax(m[w])]; return dict(size=round(float(m[k] / r["max"]), 2), z=round(float(m[k] / se[k]), 1), at=round(float((W - k) * MS), 1), a=bool(m[k] > 2 * se[k]), b=bool(m[k] > 0.1 * r["max"]))
for rule in RULES:
    for end in ("W1", "W2"):
        print("---", rule, end)
        E = {a: early(A[rule, end, a]) for a in AXONS if (rule, end, a) in A}
        for a, v in E.items(): print("  axon", a, v if v else "minimum earlier than 14 msec before the end")
        for q in "ab": print("  reading (%s): seen in axons %s, not in %s" % (q, [a for a, v in E.items() if v and v[q]], [a for a, v in E.items() if not (v and v[q])]))
''', 'claim:fig4-early-depolarization-varies')
md(TXT['r_early'])

# ---------- model
md(TXT['model_intro'])
code('''
MODEL = {}
for phi in (1.5, 1.0):
    dep, hyp = hhopt.pulse(4.0, 1, phi, above=1.02), hhopt.pulse(10.0, -1, phi, above=1.02)
    MODEL[phi] = dict(rest=dep["s0"], dep=dep, hyp=hyp, odep=hhopt.reach(dep["s0"], dep["end"], phi), ohyp=hhopt.reach(hyp["s0"], hyp["end"], phi))
    print("phi %.1f rest %s | 4 msec threshold %.3f uA/cm2, end %s | 10 msec threshold %.3f, end %s" % (phi, np.round(dep["s0"], 4), dep["thr"], np.round(dep["end"], 4), hyp["thr"], np.round(hyp["end"], 4)))
print("printed: rest V .0036 m .0530 n .3177 h .5960; end of the 4 msec pulse V 7.91 m .1173 n .3548 h .5954")
def reductions(o, p):
    a = abs(p["amp"]) * np.sqrt(p["dur"] / 20); return dict(a=100 * (1 - o["rms"] / a), b=100 * (1 - o["rms"] / abs(p["amp"])), mean_square=100 * (1 - (o["rms"] / a)**2))
print("\\nchecks of the solver on the 4 msec case")
for phi, M in MODEL.items():
    o = M["odep"]; q = hhopt.scipy_optimum(M["rest"], M["dep"]["end"], phi, 80.0, o); fine = hhopt.reach(M["rest"], M["dep"]["end"], phi, dt=0.025); long = hhopt.optimum(M["rest"], M["dep"]["end"], phi, T=40.0)
    print("  phi %.1f: RMS %.4f; Euler equations with solve_bvp %.4f; half the step %.4f; 40 msec, as RMS over 20, %.4f" % (phi, o["rms"], q["rms"], fine["rms"], long["rms"] * 2**0.5))
    for k in SEEDS:
        g = rng("fig2b-depolarizing-rms", k); found = []
        for _ in range(12):
            r = hhopt.optimum(M["rest"], M["dep"]["end"], phi, guess=np.convolve(g.normal(size=459), np.ones(60) / 60, "valid") * g.uniform(2, 40))
            if r["ok"]: found.append(round(r["rms"], 3))
        print("    12 random starts, seed +%d: %d converged, RMS %s" % (k, len(found), sorted(set(found))))
''')
md(TXT['q_2b'])
code('''
for phi, M in MODEL.items():
    print("phi %.1f, E2: optimum RMS %.3f, pulse %.3f uA/cm2; reduction %%: (a) same 20 msec %.1f, (b) own durations %.1f; mean square over 20 msec %.1f" % ((phi, M["odep"]["rms"], M["dep"]["amp"]) + tuple(reductions(M["odep"], M["dep"]).values())))
    for above in (1.001, 1.01, 1.03):
        p = hhopt.pulse(4.0, 1, phi, above=above); print("    pulse %.1f%% above threshold: (a) %.1f (b) %.1f" % ((100 * (above - 1),) + tuple(reductions(hhopt.reach(p["s0"], p["end"], phi), p).values())[:2]))
E1 = np.array([7.91, 0.1173, 0.3548, 0.5954])
for phi, M in MODEL.items():      # E1: move from the model's own end state towards the printed one
    f, df, o = 0.0, 0.05, M["odep"]
    while f < 1 and df > 1e-3:
        r = hhopt.optimum(M["rest"], M["dep"]["end"] + min(1, f + df) * (E1 - M["dep"]["end"]), phi, guess=o["u"], iters=150)
        if r["ok"]: o = r; f = min(1, f + df)
        else: df /= 2
    MODEL[phi]["E1"] = o; print("phi %.1f, E1: solved for %.0f%% of the way to the printed state (h %.3f), RMS %.2f; reduction (a) %.0f%%, (b) %.0f%%" % ((phi, 100 * f, o["x"][-1, 3], o["rms"]) + tuple(reductions(o, M["dep"]).values())[:2]))
def draw(o, p, name):
    t = np.arange(400) * 0.05 - 20; n = int(p["dur"] / 0.05); u = np.zeros(400); u[-n:] = p["amp"]
    fig, ax = plt.subplots(1, 2, figsize=(9, 2.6))
    for y, c, l in ((u, BLUE, "rectangular pulse"), (o["I"], ORANGE, "optimized")):
        x = hhopt.run(p["s0"], np.r_[y, np.zeros(200)], 0.05, 1.0, 80.0)[:-1, 0]; ax[0].plot(t, y, color=c, label=l); ax[1].plot(np.arange(600) * 0.05 - 20, x, color=c, label=l)
    ax[0].set_ylabel("current, uA/cm2"); ax[1].set_ylabel("V above rest, mV"); ax[0].legend(frameon=False)
    for a in ax: a.set_xlabel("msec from the end of the stimulus")
    fig.suptitle(name + ", phi 1", fontsize=10); fig.tight_layout(); plt.show(); print("current %.2f to %.2f uA/cm2" % (min(u.min(), o["I"].min()), max(u.max(), o["I"].max())))
draw(MODEL[1.0]["odep"], MODEL[1.0]["dep"], "4 msec depolarizing pulse and its optimum")
''', 'claim:fig2b-depolarizing-rms')
md(TXT['r_2b'])
md(TXT['q_osc'])
code('''
def turns(y, step=0.05):
    return [(round(k * step - 20, 1), round(float(y[k]), 3)) for k in range(1, len(y) - 1) if (y[k] - y[k - 1]) * (y[k + 1] - y[k]) < 0]
for phi, M in MODEL.items():
    print("phi %.1f, E2: turning points (msec from the end, value) of the current %s; of V - rest %s; at the end I %.2f, V %.1f" % (phi, turns(M["odep"]["I"]), turns(M["odep"]["x"][:, 0] - M["rest"][0]), M["odep"]["I"][-1], M["odep"]["x"][-1, 0]))
''', 'claim:fig2b-oscillatory-component')
md(TXT['r_osc'])
md(TXT['q_2c'])
code('''
for phi, M in MODEL.items():
    print("phi %.1f: optimum RMS %.3f, pulse %.3f uA/cm2; reduction %%: (a) same 20 msec %.1f, (b) own durations %.1f; mean square over 20 msec %.1f" % ((phi, M["ohyp"]["rms"], M["hyp"]["amp"]) + tuple(reductions(M["ohyp"], M["hyp"]).values())))
draw(MODEL[1.0]["ohyp"], MODEL[1.0]["hyp"], "10 msec hyperpolarizing pulse and its optimum")
''', 'claim:fig2c-rebound-rms')
md(TXT['r_2c'])
md(TXT['q_s1'])
code('''
SYN = {}
for phi, M in MODEL.items():
    for esyn, end, fig2 in ((25.0, [7.2, 0.112, 0.3485, 0.5435], "odep"), (-25.0, [-3.0, 0.035, 0.270, 0.68], "ohyp")):
        free = hhopt.reach(M["rest"], end, phi); syn = hhopt.optimum(M["rest"], end, phi, guess=np.full(400, 0.02), esyn=esyn, z=50.0, iters=600); SYN[phi, esyn] = free, syn
        print("phi %.1f, E_syn %+.0f mV: solved %s; end state spikes (peak %.0f mV above rest); cosine with (a) the free optimum to the same end %s, (b) that of Figure 2 %s; RMS %.3f against %.3f" % (phi, esyn, free["ok"] and syn["ok"], hhopt.peak_after(np.array(end), phi, 80.0), round(squid.cosine(free["I"], syn["I"]), 3) if syn["ok"] else "-", round(squid.cosine(M[fig2]["I"], syn["I"]), 3) if syn["ok"] else "-", syn["rms"], free["rms"]))
''', 'claim:figs1-endogenous-similar')
md(TXT['r_s1'])
md(TXT['q_5a'])
code('''
SEARCH = {}
def search(phi, kn, start, kind):
    s0 = hhopt.rest(phi, kn); out = []
    for moves in ("one", "any"):
        for size in (0.4, 0.15):
            r = hhopt.refine(s0, start, phi, kn, moves, size); out.append(r)
            print("  phi %.1f %-4s %-3s step %.2f: RMS %.4f, end %s, %d solutions, peak after %.0f mV" % (phi, kind, moves, size, r["rms"], np.round(r["end"], 4), r["evals"], hhopt.peak_after(r["end"], phi, kn)))
    best = hhopt.optimum(s0, min(out, key=lambda r: r["rms"])["end"], phi, kn, guess=np.repeat(min(out, key=lambda r: r["rms"])["u"], 2)); assert best["ok"]; best["spread"] = max(r["rms"] for r in out) / min(r["rms"] for r in out) - 1; return best
for phi, M in MODEL.items():
    for kind, p in (("dep", M["dep"]), ("hyp", M["hyp"])): SEARCH[phi, 80.0, kind] = search(phi, 80.0, p["end"], kind)
    d, h = SEARCH[phi, 80.0, "dep"], SEARCH[phi, 80.0, "hyp"]
    print("phi %.1f: RMS %.3f (depolarizing) and %.3f (hyperpolarizing); the first is %.1f%% lower. Largest spread between searches %.2f%%" % (phi, d["rms"], h["rms"], 100 * (1 - d["rms"] / h["rms"]), 100 * max(d["spread"], h["spread"])))
    print("   main phase: depolarizing max %.2f min %.2f; hyperpolarizing max %.2f min %.2f; cosine between them %.2f" % (d["I"].max(), d["I"].min(), h["I"].max(), h["I"].min(), squid.cosine(d["I"], h["I"])))
    for kind in ("dep", "hyp"):       # each minimum perturbed, and searched again
        b = SEARCH[phi, 80.0, kind]; e = b["x"][-1] + np.array([0.6, 0.006, 0.0, 0.006]) * (1 if kind == "dep" else -1) * np.array([1, 1, 1, 1 if kind == "dep" else -1])
        r = hhopt.refine(M["rest"], e, phi, 80.0, "any", 0.15); print("   %s perturbed to %s returns to RMS %.4f (%.4f)" % (kind, np.round(e, 3), r["rms"], b["rms"]))
''', 'claim:fig5a-two-minima-rms')
md(TXT['r_5a'])
md(TXT['q_5b'])
code('''
def sample(o):      # the optimum on the recordings' time grid
    return np.interp((np.arange(W) + 0.5) * MS, (np.arange(400) + 0.5) * 0.05, o["I"])
N15 = int(15 / MS)
def compare(model, m):
    end = squid.cosine(model[-N15:], m[-N15:]); d = int(np.argmax(model)) - int(np.argmax(m))
    if d >= 0: x, y = model[:W - d] if d else model, m[:W - d] if d else m; x, y = model[d:], m[:W - d]
    else: x, y = model[:W + d], m[-d:]
    return end, squid.cosine(x[-N15:], y[-N15:])
def compare_all(kn):
    out = []
    for (rule, end, a), r in A.items():
        for phi in (1.5, 1.0):
            d, h = compare(sample(SEARCH[phi, kn, "dep"]), r["mean"]), compare(sample(SEARCH[phi, kn, "hyp"]), r["mean"]) if (phi, kn, "hyp") in SEARCH else (np.nan, np.nan)
            out.append(dict(rule=rule, end=end, axon=a, n=r["n"], phi=phi, cos_a=d[0], cos_b=d[1], hyp_a=h[0], hyp_b=h[1]))
    return pd.DataFrame(out)
B = compare_all(80.0); print("cosine with the depolarizing (cos) and hyperpolarizing (hyp) optimum, (a) ends and (b) maxima aligned"); print(B[B.rule == "elicited"].round(2).to_string(index=False))
print("\\naxons with a cosine of at least 0.6 that is higher than with the hyperpolarizing optimum")
for (rule, end, phi), g in B.groupby(["rule", "end", "phi"], sort=False): print("  %-8s %s phi %.1f: (a) %d of %d, (b) %d of %d; median (a) %.2f (b) %.2f" % (rule, end, phi, ((g.cos_a >= .6) & (g.cos_a > g.hyp_a)).sum(), len(g), ((g.cos_b >= .6) & (g.cos_b > g.hyp_b)).sum(), len(g), g.cos_a.median(), g.cos_b.median()))
fig, ax = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)
for p, a in zip(ax, (2, 6)):
    m = A["elicited", "W2", a]["mean"]; p.plot(tt[-N15:], (m / m.max())[-N15:], color=BLUE, label=f"axon {a} average, n = {A['elicited', 'W2', a]['n']}"); d = sample(SEARCH[1.0, 80.0, "dep"]); p.plot(tt[-N15:], (d / d.max())[-N15:], color=ORANGE, label="model optimum, phi 1"); p.legend(frameon=False, fontsize=7, loc="lower left"); p.set_xlabel("msec before the upstroke"); print("axon %d: average %.2f to 1, model %.2f to 1" % (a, (m / m.max())[-N15:].min(), (d / d.max()).min()))
ax[0].set_ylabel("current / maximum"); fig.tight_layout(); plt.show()
''', 'claim:fig5b-model-matches-noise')
md(TXT['r_5b'])
md(TXT['q_5c'])
code('''
def early_model(o):
    I = o["I"]; lo = int(np.argmin(I)); return float(I[:lo].max() / I.max()) if lo else 0.0
for phi in (1.5, 1.0):
    p = hhopt.pulse(4.0, 1, phi, 20.0, above=1.02); s0 = hhopt.rest(phi, 20.0)
    if p is None:      # no pulse ends before its spike: start from the original model's optimum, V raised until it spikes
        start = SEARCH[phi, 80.0, "dep"]["x"][-1].copy()
        while hhopt.peak_after(start, phi, 20.0) <= hhopt.SPIKE_V: start[0] += 0.25
        print("phi %.1f: no 4 msec pulse gives a spike after it ends; start %s" % (phi, np.round(start, 3)))
    else: start = p["end"]
    SEARCH[phi, 20.0, "dep"] = o = search(phi, 20.0, start, "dep")
    print("phi %.1f: revised model, early maximum / late maximum %.3f, turning points %s; original model %.3f" % (phi, early_model(o), turns(o["I"]), early_model(SEARCH[phi, 80.0, "dep"])))
R = compare_all(20.0); R["orig_a"], R["orig_b"] = B.cos_a, B.cos_b
print("\\ncosine with the revised (cos) and original (orig) optimum"); print(R[R.rule == "elicited"].drop(columns=["hyp_a", "hyp_b"]).round(2).to_string(index=False))
for (rule, end, phi), g in R.groupby(["rule", "end", "phi"], sort=False): print("  %-8s %s phi %.1f: axons with at least 0.6 and at least the original's: (a) %s (b) %s" % (rule, end, phi, g.axon[(g.cos_a >= .6) & (g.cos_a >= g.orig_a)].tolist(), g.axon[(g.cos_b >= .6) & (g.cos_b >= g.orig_b)].tolist()))
''', 'claim:fig5c-revised-model-matches')
md(TXT['r_5c'])
md(TXT['blocked_intro'])
code('''
# fig3b: noise time and spikes at each axon's stimulus settings, 1 msec currents (RMS within 3%)
rows = []
for a in AXONS:
    left = [t["name"] for t in one if t["axon"] == a]
    while left:
        g = [n for n in left if abs(trials.rms[n] / trials.rms[left[0]] - 1) < 0.03]; left = [n for n in left if n not in g]
        rows.append((a, trials.rms[g].median(), len(g), trials.on_s[g].sum(), int(trials.spikes[g].sum()), trials.spikes[g].sum() / trials.on_s[g].sum()))
S = pd.DataFrame(rows, columns=["axon", "RMS", "trials", "noise sec", "spikes", "rate Hz"]).sort_values("noise sec", ascending=False)
print(S.head(8).round(2).to_string(index=False)); print("settings with 90 sec or more:", int((S["noise sec"] >= 90).sum()), "; with a pooled rate of 0.05 to 1 Hz:"); print(S[S["rate Hz"].between(0.05, 1)].round(2).to_string(index=False))
# fig4-balanced-ratio: the half that can be measured
print("\\ndepth of the minimum over height of the maximum, balanced 1 msec currents, median over axons")
for rule in RULES:
    for end in ("W1", "W2"): v = [A[rule, end, a]["ratio"] for a in AXONS if (rule, end, a) in A]; print("  %-8s %s: %.2f (%.2f to %.2f, %d axons)" % (rule, end, np.median(v), min(v), max(v), len(v)))
''', 'blocked-checks')
code('''
# Figure 7 on what the dataset has instead: axon 6 with 10 msec in place of 20 msec currents. No outcome rests on this.
print("rate rule applied to the 10 msec trials: 'elicited'", len(squid.triggers(ten, 6, "elicited")), "spikes; 'relaxed'", len(squid.triggers(ten, 6, "relaxed")))
L = squid.triggers(ten, 6, "relaxed"); K = A["relaxed", "W1", 6]; X = squid.segments(T, L); m = X.mean(0); w = slice(W - int(10 / MS), W - int(5 / MS))
print("trials used:", {n: sum(e[0] == n for e in L) for n in {n for n, _ in L}})
print("mean current 10 to 5 msec before the peak: 1 msec %.2f, 10 msec %.2f uA/cm2" % (K["mean"][w].mean(), m[w].mean()))
print("median cosine of 1 msec segments with own %.2f, other %.2f; of 10 msec segments with own %.2f, other %.2f" % tuple(np.median([squid.cosine(x, y) for x in Q]) for Q, y in ((K["X"], K["mean"]), (K["X"], m), (X, m), (X, K["mean"]))))
''')
md(TXT['blocked'])
md(TXT['summary'])
PY
cat > $TMPDIR/build.py <<'PY'
import os,nbformat as nbf,re
exec(open(os.environ['TMPDIR']+'/cells.py').read())
nb=nbf.v4.new_notebook(); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}}
for k,(t,s,tags) in enumerate(C):
    c=(nbf.v4.new_markdown_cell if t=='md' else nbf.v4.new_code_cell)(s); c['id']=f'c{k:02d}'
    if tags: c.metadata['tags']=tags
    nb.cells.append(c)
nbf.write(nb,'entries/forger-2011/reproduce_forger_2011.ipynb')
PY
cat > $TMPDIR/text.py <<'PY'
from collections import defaultdict
TXT=defaultdict(lambda:'TODO')
PY
. $TMPDIR/v/bin/activate; python $TMPDIR/build.py; uv pip install -q ipykernel nbconvert; cd entries/forger-2011; time jupyter nbconvert --to notebook --execute --allow-errors --output-dir $TMPDIR/out reproduce_forger_2011.ipynb 2>&1 | tail -3
cat > $TMPDIR/show.py <<'PY'
import nbformat,sys,base64
nb=nbformat.read(sys.argv[1],4)
k=0
for c in nb.cells:
    if c.cell_type!='code': continue
    print('#####',c.metadata.get('tags'))
    for o in c.outputs:
        if o.output_type=='stream': print(o.text)
        elif o.output_type=='error': print('ERROR','\n'.join(o.traceback)[-1500:])
        elif 'image/png' in o.get('data',{}): open(f"{sys.argv[2]}/fig{k}.png",'wb').write(base64.b64decode(o.data['image/png'])); print('[fig',k,']'); k+=1
PY
python $TMPDIR/show.py $TMPDIR/out/reproduce_forger_2011.ipynb $TMPDIR/out > $TMPDIR/out/o.txt; wc $TMPDIR/out/o.txt; head -c 28000 $TMPDIR/out/o.txt
```

```
[NbConvertApp] Converting notebook reproduce_forger_2011.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 442327 bytes to /tmp/claude-1001/out/reproduce_forger_2011.ipynb

real	2m25.692s
user	1m42.866s
sys	0m1.949s
  606  6473 43082 /tmp/claude-1001/out/o.txt
##### None
##### ['sanity']
343 files listed; 170 trials read from 8 axons, sampling rates {125000} Hz, header units {'V'}
record length 2.0 to 39.4 s; noise on for 1.0 to 38.1 s
V -101 to 61 mV; I -8.53 to 9.97 uA/cm2

trials by axon and labelled decay constant
decay  1 msec  10 msec  pulse
axon                         
1          20        0      2
2          10        0      1
3           7        0      1
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; tail -c 15500 $TMPDIR/out/o.txt
```

```
maximum within 5 msec before the peak voltage in 8 of 8 axons; msec before it: {1: 2.6, 2: 1.2, 3: 0.4, 4: 2.0, 5: 0.8, 6: 1.3, 7: 1.7, 8: 0.9}

##### ['claim:fig4-early-depolarization-varies']
--- all W1
  axon 1 {'size': 1.37, 'z': 1.9, 'at': 13.0, 'a': False, 'b': True}
  axon 2 {'size': 0.48, 'z': 1.8, 'at': 12.6, 'a': False, 'b': True}
  axon 3 {'size': 0.99, 'z': 2.1, 'at': 14.0, 'a': True, 'b': True}
  axon 6 minimum earlier than 14 msec before the end
  reading (a): seen in axons [3], not in [1, 2, 6]
  reading (b): seen in axons [1, 2, 3], not in [6]
--- all W2
  axon 1 {'size': 1.37, 'z': 1.9, 'at': 12.6, 'a': False, 'b': True}
  axon 2 {'size': 0.48, 'z': 1.8, 'at': 12.3, 'a': False, 'b': True}
  axon 3 {'size': 1.05, 'z': 2.1, 'at': 13.8, 'a': True, 'b': True}
  axon 6 minimum earlier than 14 msec before the end
  reading (a): seen in axons [3], not in [1, 2, 6]
  reading (b): seen in axons [1, 2, 3], not in [6]
--- elicited W1
  axon 2 {'size': 0.48, 'z': 1.8, 'at': 12.6, 'a': False, 'b': True}
  axon 6 {'size': -0.07, 'z': -0.4, 'at': 14.0, 'a': False, 'b': False}
[... 229 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/fig0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/fig1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/fig3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/v/bin/activate; python - <<'E'
import os
p='entries/forger-2011/hhopt.py'; s=open(p).read()
s=s.replace("limit=40000, extra=None):","limit=40000, guess=None):")
s=s.replace('''    if extra is not None: M = np.vstack([M, extra])
    o = reach(s0, start, phi, kn, dt=dt)
''','''    o = reach(s0, start, phi, kn, dt=dt) if guess is None else optimum(s0, start, phi, kn, guess=guess, dt=dt)
''')
s=s.replace('''in one or more of the four parameters")."""''','''in one or more of the four parameters"). `guess` is a stimulus to start from in place of continuation from rest."""''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
s=s.replace("def search(phi, kn, start, kind):","def search(phi, kn, start, kind, guess=None):").replace("r = hhopt.refine(s0, start, phi, kn, moves, size); out","r = hhopt.refine(s0, start, phi, kn, moves, size, guess=guess); out")
s=s.replace("    if p is None:      # no pulse ends before its spike: start from the original model's optimum, V raised until it spikes\n","    guess = None\n    if p is None:      # no pulse ends before its spike: start from the original model's optimum, V raised until it spikes\n        guess = SEARCH[phi, 80.0, \"dep\"][\"u\"].reshape(-1, 2).mean(1)\n")
s=s.replace('search(phi, 20.0, start, "dep")','search(phi, 20.0, start, "dep", guess)')
s=s.replace('p.legend(frameon=False, fontsize=7, loc="lower left"); p.set_xlabel("msec before the upstroke")','p.set_ylim(-1.05, 1.6); p.legend(frameon=False, fontsize=7, loc="upper left"); p.set_xlabel("msec before the upstroke")')
open(p,'w').write(s)
E
cat > $TMPDIR/m6.py <<'E'
import sys; sys.path.insert(0,'entries/forger-2011'); from hhopt import *
phi=1.5; s8=rest(phi,80.); p=pulse(4.,1,phi,above=1.02); d=refine(s8,p['end'],phi); s0=rest(phi,20.); st=d['end'].copy()
while peak_after(st,phi,20.)<=60: st[0]+=.25
for g in (d['u'],d['u']*1.3):
  for mv in('one','any'):
    for z in (.4,.15):
        r=refine(s0,st,phi,20.,mv,z,guess=g); I=r['I']; lo=I.argmin(); print(mv,z,r['ok'],r['rms'],r['end'],'early',I[:lo].max()/I.max(),I.max(),I.min(),r['evals'])
E
python $TMPDIR/m6.py
```

```
one 0.4 False 557.9482455529097 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 525.3542236346565 -6098.945604609804 69
one 0.15 False 557.9482455529097 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 525.3542236346565 -6098.945604609804 64
any 0.4 False 557.9482455529097 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 525.3542236346565 -6098.945604609804 679
any 0.15 False 557.9482455529097 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 525.3542236346565 -6098.945604609804 633
one 0.4 False 326.39338352394464 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 1158.7714983968785 -2062.0163174499944 69
one 0.15 False 326.39338352394464 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 1158.7714983968785 -2062.0163174499944 64
any 0.4 False 326.39338352394464 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 1158.7714983968785 -2062.0163174499944 679
any 0.15 False 326.39338352394464 [9.98216763 0.13751421 0.37828989 0.49607522] early 1.0 1158.7714983968785 -2062.0163174499944 633
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/v/bin/activate; cat > $TMPDIR/m6.py <<'E'
import sys; sys.path.insert(0,'entries/forger-2011'); from hhopt import *
for phi in (1.5,1.):
    s8=rest(phi,80.); p=pulse(4.,1,phi,above=1.02); d=refine(s8,p['end'],phi); 
    for steps in (31,61):
        cur=d
        for kn in np.linspace(80,20,steps)[1:]:
            s0=rest(phi,kn); st=cur['end'].copy(); k=0
            while peak_after(st,phi,kn)<=60 and k<200: st[0]+=.02;k+=1
            g=cur['u']
            # small V steps
            n=refine(s0,st,phi,kn,'any',.1,guess=g,smallest=.01,limit=3000)
            if not n['ok'] or n['rms']>1.5*cur['rms']: print('fail',kn,n['rms'],k); break
            cur=n
        I=cur['I']; lo=I.argmin(); print(phi,steps,kn,cur['ok'],cur['rms'],cur['end'],'early',I[:lo].max()/I.max(),I.max(),I.min(),peak_after(cur['end'],phi,kn))
E
time python $TMPDIR/m6.py
```

```
1.5 31 20.0 True 1.1426616093817443 [8.74466763 0.13088921 0.36966489 0.53895022] early 0.10797015831225838 3.136463879431976 -1.9228185425066926 75.70817539120827
1.5 61 20.0 True 1.1458796325596754 [8.25216763 0.12401421 0.36016489 0.55082522] early 0.10093650421111056 3.125805682847253 -1.94876728096188 75.27953417500495
1.0 31 20.0 True 0.992970356614538 [7.47932518 0.11415118 0.3501867  0.56167593] early 0.10378803370776939 2.3887010527115766 -1.5628568603332842 88.29526397432411
1.0 61 20.0 True 0.9906898989410942 [7.73682518 0.11765118 0.3549367  0.55592593] early 0.10882657209275297 2.392018630461271 -1.5503418261292041 85.62204286515016

real	3m58.551s
user	3m59.087s
sys	0m0.069s
```

**Agent**

Tracking the solution as the parameter moves from 80 to 20 works (RMS 1.14, early phase about 0.11 of the maximum). I'll make that cheap and add a final polish.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/v/bin/activate; cat >> entries/forger-2011/hhopt.py <<'E'


def follow(found, phi, kn_to=20.0, steps=31):
    """Carry an optimum of the original model (kn 80, a result of `refine`) to the revised one in small steps of
    kn, refining the end state at each, for a phi at which the revised model has no 4 msec pulse to start from."""
    cur = found
    for kn in np.linspace(80.0, kn_to, steps)[1:]:
        e = cur["end"].copy()
        while peak_after(e, phi, kn) <= SPIKE_V: e[0] += 0.02
        cur = refine(rest(phi, kn), e, phi, kn, "one", 0.1, smallest=0.02, limit=300, guess=cur["u"])
        if not cur["ok"]: raise RuntimeError(f"no solution at kn {kn}")
    return cur
E
cat > $TMPDIR/m7.py <<'E'
import sys,time; sys.path.insert(0,'entries/forger-2011'); from hhopt import *
phi=1.5; s8=rest(phi,80.); p=pulse(4.,1,phi,above=1.02); d=refine(s8,p['end'],phi,moves='one'); t=time.time(); c=follow(d,phi); print(c['rms'],c['end'],time.time()-t)
s0=rest(phi,20.)
for mv in ('one','any'):
    for z in (.4,.15):
        r=refine(s0,c['end'],phi,20.,mv,z,guess=c['u']); I=r['I']; lo=I.argmin(); print(mv,z,r['ok'],r['rms'],r['end'],'early',I[:lo].max()/I.max(),r['evals'],time.time()-t,flush=True)
E
time timeout 170 python $TMPDIR/m7.py
```

```
1.1415296747300587 [9.16279263 0.13684234 0.37772739 0.52877835] 3.6333811283111572
one 0.4 True 1.1414327885147415 [9.16279263 0.13674859 0.37772739 0.52884085] early 0.10788744187649166 50 3.802855968475342
one 0.15 True 1.1414346008185574 [9.16279263 0.13674859 0.37772739 0.52884866] early 0.10740295854473848 49 3.943368911743164
any 0.4 True 1.141351926802561 [9.17060513 0.13701421 0.37797739 0.52852835] early 0.10737541079375786 571 6.126591205596924
any 0.15 True 1.141385331917878 [9.15341763 0.13674859 0.37763364 0.52896585] early 0.1072105480819505 419 7.539510011672974

real	0m17.181s
user	0m17.643s
sys	0m0.151s
```

**Agent**

Fast and converged now. Next come the notebook text, README and the attempt record.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/v/bin/activate; date -u; python - <<'E'
import os
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
a=s.index("    guess = None\n    if p is None:"); b=s.index("    SEARCH[phi, 20.0, \"dep\"] = o = search(")
s=s[:a]+'''    guess = None
    if p is None:      # no pulse ends before its spike: carry the original model's optimum over, beta_n's 80 to 20 in steps
        first = hhopt.follow(hhopt.refine(MODEL[phi]["rest"], MODEL[phi]["dep"]["end"], phi, moves="one"), phi); start, guess = first["end"], first["u"]
        print("phi %.1f: no 4 msec pulse gives a spike after it ends; the search starts from %s, RMS %.4f" % (phi, np.round(start, 4), first["rms"]))
    else: start = p["end"]
'''+s[b:]
open(p,'w').write(s)
E
cat > $TMPDIR/text.py <<'PY'
from collections import defaultdict
TXT={}
TXT['header']='''
# Reproducing Forger, Paydarfar & Clay (2011) from PhysioNet sgamp

**Paper.** Forger DB, Paydarfar D, Clay JR (2011), "Optimal Stimulus Shapes for Neuronal Excitation", PLoS Computational
Biology 7(7): e1002089, [doi:10.1371/journal.pcbi.1002089](https://doi.org/10.1371/journal.pcbi.1002089). The claims file
`claims/forger-2011.yaml` was written from the full text on PubMed Central (PMC3131391), Text S1 and the figures.

**Dataset.** [Squid Giant Axon Membrane Potential](https://physionet.org/content/sgamp/1.0.0/), PHYSIONET:sgamp, version
1.0.0, doi:10.13026/c25c73. It is the only published version; the paper cites none. The SHA-256 of the version's
`SHA256SUMS.txt` is `2aef9d09de84c7a662289e2dba66ea63bd9cd574ad1b268354a006897d75a40f`; every file read is checked against
that list, and the hashes are printed below.

The archive describes the data as those of an earlier paper by the same authors (Paydarfar, Forger & Clay 2006, J
Neurophysiol 96:3338), and says that they were "also used" in this one.

| Claim | Tested here |
|---|---|
| fig2b-depolarizing-rms, fig2b-oscillatory-component, fig2c-rebound-rms, figs1-endogenous-similar, fig5a-two-minima-rms | yes, on the model alone |
| fig3d-index-gaussian, fig3d-spikes-above-2sd, fig4-two-phases, fig4-peak-few-msec, fig4-early-depolarization-varies | yes, on the few trials with rare spikes |
| seven-axons-confirmed | in part |
| fig5b-model-matches-noise, fig5c-revised-model-matches | yes, model against recordings |
| fig3b-twenty-one-spikes, fig3c-optimal-elicits-spike, fig3c-rectangular-pulses-fail, results-model-waveforms-fail | blocked, data missing |
| fig6a-inhibitory-ratio, fig4-balanced-ratio, fig6b-inhibitory-matches-second-optimum | blocked, data missing |
| fig7a-short-excite-long-inhibit, fig7b-correlations, fig7c-high-ph-shapes, fig7c-difference-more-pronounced | blocked, data missing |
'''
TXT['rules']='''
**The rule for spikes (an assumption).** Nine noise trials have 0.05 to 1 Hz. In most, the spikes are the last ones of a
train that was already running when the noise began. The paper speaks of spikes "elicited" by the noise, at "0.05-1 Hz"
(Results, Optimization using noisy perturbations, paragraph 1), in trials with "rare action potentials (<1 Hz)" (Figure 3
legend), and of "the 20 msec signals that preceded each action potential" (same section, paragraph 2). The main analysis
therefore takes, from these trials, the spikes that follow at least 50 msec of silence and whose 20 msec lie in the noise
(`elicited`). The 50 msec is twice the longest interval of the free-running axons (24.2 msec). This leaves four spikes in
axon 2, two in axon 6 and one in axon 1. An average needs two spikes for its SEM.

Two other rules are shown throughout. `all` keeps every spike of the same trials. `relaxed` applies the 0.05 to 1 Hz to the
elicited spikes only. It gives 5 to 42 spikes in each of the eight axons, but from trials that fire at a median of 57 Hz
once started, which the Figure 3 legend excludes, so it does not decide an outcome.

W1 and W2 are the two ends of the window in the claims file (peak voltage, start of the upstroke). T1 (one trial) leaves only
trial 2.01 with two or more elicited spikes, so T1 is axon 2 alone, and T2 (trials pooled) is shown.
'''
q=lambda s:'\n## '+s.strip()+'\n'
TXT['q_gauss']=q('''Similarity index is near Gaussian (`fig3d-index-gaussian`)

> The results are given by the histogram in Figure 3D which is very close to a Gaussian distribution

The index is d . s, for the 20 msec before each time point and the average s of unit norm (Methods, Convolutions and
correlations). Reproduced when the shares within 1 and 2 SD are within 10% of 68.3% and 95.4%.''')
TXT['r_gauss']='''**Result: reproduced.** Between 67.5 and 69.5% of time points lie within 1 SD of the mean and 94.8 to 95.9% within 2 SD, under
every rule, window and pooling, in every axon with an average. The input is a sum of many small currents, so any fixed
template gives a near-Gaussian index; the result does not depend on the average being optimal.'''
TXT['q_2sd']=q('''Every spike follows a segment above 2 SD (`fig3d-spikes-above-2sd`)

> Every one of these signals that elicited an action potential (shown by arrows in Figure 3D) were greater than 2 standard
> deviations from the mean in this histogram

The example axon cannot be identified, so every axon must pass. The scored spike is part of the average, as in the paper. The
check with random times shows how often that alone puts all spikes above 2 SD.''')
TXT['r_2sd']='''**Result: reproduced under the assumed spike rule, on six spikes of two axons.** All four spikes of axon 2 (lowest 3.73 SD) and
both of axon 6 (lowest 2.86) exceed 2 SD, with either window. Axon 2 is a real test: its spikes also exceed 2 SD when left out
of the average, and four random times all pass in 1 to 2% of repeats. Axon 6 is not: two random times both pass in 49 to 58%
of repeats, and neither spike passes when left out. About 2.3% of all time points of trial 2.01 lie above 2 SD. The other rules
fail: with `all`, 2 of 4, 2 of 8 and 3 of 11 spikes pass in axons 1, 3 and 6, and with `relaxed` only axon 1 has every spike
above 2 SD.'''
TXT['q_seven']=q('''The results hold in all seven axons (`seven-axons-confirmed`)

> The experimental protocol and analysis illustrated in Figure 3 was carried out on a total of seven axon preparations. In all
> seven we confirmed the results shown in Figure 3B–D

Partially reproduced when the parts hold in some axons, or when only some parts can be tested in an axon and those hold.''')
TXT['r_seven']='''**Result: partially reproduced.** Two axons (2 and 6) have two or more elicited spikes, and in both the parts that can be tested
hold: the near-Gaussian index and the spikes above 2 SD. In the other six these cannot be tested. The replayed average and the
rectangular pulses of equal RMS are in no axon. The outcome rests on the assumed spike rule.'''
TXT['q_two']=q('''Two phases, hyperpolarizing then depolarizing (`fig4-two-phases`)

> The experimental results have two clear phases: a marked hyperpolarization followed by depolarizing phase just prior to spike
> initiation

Reproduced when every axon's average has a minimum below zero followed by a maximum above it, each more than 2 SEM from zero.''')
TXT['r_two']='''**Result: reproduced under the assumed spike rule, in the two axons that can be tested.** Axon 2 (4 spikes) has a minimum 2.83
SEM below zero followed by a maximum 9.13 SEM above it; axon 6 (2 spikes) 10.14 and 2.41 SEM. The test is weak at these counts:
averages of as many random times pass it in 18 to 26% (axon 2) and 25 to 33% (axon 6) of repeats. The `relaxed` rule gives
stronger support for the shape: 7 of 8 axons pass, all but axon 3, against 10 to 17% by chance. With `all`, 2 of 4 axons
pass.'''
TXT['q_peak']=q('''The maximum comes a few msec before the spike (`fig4-peak-few-msec`)

> Each signal was normalized to its maximum value that occurred within a few msec before a spike

Reproduced when the maximum of each axon's average is within 5 msec before the peak voltage.''')
TXT['r_peak']='''**Result: reproduced under the assumed spike rule, in the two axons that can be tested.** The maximum is 2.2 msec before the peak
voltage in axon 2 and 1.7 msec in axon 6. With `relaxed` it is within 5 msec in 7 of 8 axons (W1; axon 7 has an earlier maximum
at 11.5 msec) or 8 of 8 (W2), and with `all` in 2 of 4.'''
TXT['q_early']=q('''An early depolarization in some axons only (`fig4-early-depolarization-varies`)

> Both of these results have a slight depolarizing phase in the early portion of each respective signal, a feature not apparent in
> all experimental results (Figure 4)

Sought 8 to 14 msec before the end of the window and before the minimum: (a) more than 2 SEM above zero, or (b) more than 0.1 of the
late maximum. Reproduced when at least one axon has it and one lacks it.''')
TXT['r_early']='''**Result: reproduced under reading (b) and the assumed spike rule.** Axon 2 has an early maximum of 0.48 of the late one, at 12.6
msec, and axon 6 has none (-0.07). Reading (b) is adopted because Figure 4 shows curves scaled to their maximum, without SEM.
Under reading (a) neither axon has it (axon 2 is at 1.8 SEM). That axon 6 lacks it rests on an average of two spikes. With
`relaxed`, (a) finds it in 6 (W1) or 7 (W2) of 8 axons, so it varies, and (b) finds it in all eight.'''
TXT['model_intro']='''
## The Hodgkin and Huxley model (Figures 2, 5 and S1, S2)

These claims use no recordings. `hhopt.py` integrates equations 1 and 2 with the paper's rates and potentials and the 1952
conductances (120, 36, 0.3 mS/cm2). It finds the stimulus of least squared current over 20 msec that takes the model from rest to a
given state, by repeated minimum-norm solutions of the linearised problem. Its solutions are checked here against the Euler
equations solved with `solve_bvp`, a smaller step, a 40 msec stimulus and random starts. "Slightly suprathreshold" (Methods,
Calculus of variations) is taken as 2% above threshold, which with phi 1 gives the end state the paper prints (V 7.925 against
7.91, m 0.1174 against 0.1173, n 0.3548), except h (0.535 against 0.5954). A spike is a peak above 0 mV, 60 mV above rest.
'''
TXT['q_2b']=q('''Optimized against a 4 msec pulse (`fig2b-depolarizing-rms`)

> The RMS current of the calculus of variations stimulus over its 20 msec duration is approximately 40% less than that of the 4 msec
> duration rectangular pulse

Reproduced when the reduction is 36 to 44% under any reading: phi 1.5 or 1, end state E1 (as printed) or E2 (the model's own), and the
pulse's RMS over (a) the same 20 msec or (b) its own 4 msec.''')
TXT['r_2b']='''**Result: not reproduced.** The optimized stimulus uses 11.5% (phi 1.5) or 11.2% (phi 1) less RMS current over the same 20 msec, and
60.4 or 60.3% less when each RMS is over its own duration. Some reduction is certain, as the pulse is itself one way to the end
state, so the size is what is tested. For the printed end state (E1) the solver got 52% and 43% of the way, where the stimulus
already needs 3.4 and 3.8 times the pulse's RMS; the printed h is probably a misprint. As mean square over 20 msec, which does not
decide, the reduction is 21.7 or 21.1%. The solver's RMS agrees with `solve_bvp`, half the step and a 40 msec stimulus to 0.2%, and
no random start found a lower one.'''
TXT['q_osc']=q('''The oscillatory component (`fig2b-oscillatory-component`)

> the stimulus obtained from the calculus of variations contains an oscillatory component, seen as a loop around α0 in Figure 2A
> (arrow) coinciding with the oscillations in stimulus current and membrane potential shown in Figure 2B''')
TXT['r_osc']='''**Result: reproduced.** With phi 1 the current rises to 0.58, falls to -0.65 and rises to 2.57 uA/cm2, and V goes 0.93 mV above rest
and 1.30 mV below it before the final depolarization. With phi 1.5 the same sequence is 0.78, -0.66 and 3.47 uA/cm2, and 1.07
and 1.25 mV. Both are with end state E2.'''
TXT['q_2c']=q('''Optimized against a 10 msec hyperpolarizing pulse (`fig2c-rebound-rms`)

> In this case the RMS current throughout its 20 msec duration is ∼22% less than that of the 10 msec duration rectangular pulse

Reproduced when the reduction is 19.8 to 24.2% under any reading.''')
TXT['r_2c']='''**Result: not reproduced.** The reduction is 4.5% (phi 1.5) or 5.9% (phi 1) over the same 20 msec, and 32.5 or 33.4% with each RMS over
its own duration. As mean square, which does not decide, it is 8.8 or 11.4%.'''
TXT['q_s1']=q('''Stimuli made of synaptic conductances (`figs1-endogenous-similar`)

> are not substantially different from the results in Figure 2 at least when E syn is far from the membrane potential V(t)

The conductance is kept from being negative as in Text S1 (z = 50 kOhm cm2), and its squared integral is minimized, to the end states
of Text S1. Reproduced when the cosine with the unconstrained optimum is at least 0.6 for both reversal potentials, under any
reading. Equation S2 as extracted lacks the factor 2 that S1 implies; S1 is followed.''')
TXT['r_s1']='''**Result: reproduced.** With phi 1 the cosine is 0.988 (E_syn +25 mV) and 0.999 (-25 mV) against the free optimum to the same end state,
and 0.874 and 0.973 against those of Figure 2. With phi 1.5 the constrained problem was not solved. The end states of Text S1 do not
give a spike there (peaks of 8 and 3 mV above rest), while with phi 1 they do, which again points to phi 1.'''
TXT['q_5a']=q('''Two local minima after refining the end states (`fig5a-two-minima-rms`)

> the RMS current of the blue curve is 38% less than that of the green curve, which suggests that it is the more optimal result

The search changes the end state (V, m, n, h) and keeps a change that still gives a spike at a lower RMS. It is run with one variable
changed at a time (Methods, Calculus of variations) and with one or more (Results, Comparison of the noise and calculus of variations
methods, paragraph 1), each from two step sizes. Partially reproduced when the depolarizing optimum has the lower RMS but by an amount
outside 34.2 to 41.8%.''')
TXT['r_5a']='''**Result: partially reproduced.** There are two distinct minima, one mainly depolarizing and one mainly hyperpolarizing (cosine between them
-0.61 and -0.55), and the depolarizing one has the lower RMS current. It is 55.2% (phi 1.5) or 51.2% (phi 1) lower, against the paper's 38%.
The searches agree to 0.22%. After a perturbation the depolarizing search returns to within 0.2% and the hyperpolarizing one to within
2% of the RMS. E1 gives no starting point of its own, as its stimulus could not be solved.'''
TXT['q_5b']=q('''The model's optimum against the recorded average (`fig5b-model-matches-noise`)

> This waveform compares favorably with the optimal stimulus determined from the noise analysis in Figure 3, as shown in Figure 5B

Cosine over the last 15 msec, with (a) the ends and (b) the maxima aligned. The example axon cannot be identified, so more than half of
the axons must have at least 0.6, and more than with the hyperpolarizing optimum.''')
TXT['r_5b']='''**Result: partially reproduced.** Under the assumed spike rule one of two axons matches, not more than half. With the maxima aligned axon 2
has a cosine of 0.86 (phi 1.5) or 0.73 (phi 1), higher than with the hyperpolarizing optimum (0.65 and 0.53 to 0.54); axon 6, an average of two
spikes, has 0.32 to 0.44. With the ends aligned axon 2 has 0.72 with W1 and phi 1.5, and 0.44 to 0.58 otherwise. With `relaxed`, 5 to 8 of 8
axons match with the maxima aligned and none with the ends aligned: the recorded depolarization is briefer and later than the
model's.'''
TXT['q_5c']=q('''The revised model (`fig5c-revised-model-matches`)

> Analysis comparable to that of Figure 5A on our modified version of the Hodgkin & Huxley model noted above [14] produced a waveform
> without the initial depolarizing phase (Figure 5C). The revised model provides an excellent description of some of our results

The search is repeated with beta_n = 0.125 phi exp(-V/20). Reproduced when the early maximum is below 0.1 of the late one and at least one
axon has a cosine of at least 0.6 that is as high as with the original model; partially reproduced when one of the two holds.''')
TXT['r_5c']='''**Result: partially reproduced.** The match holds in axon 2 with phi 1: with the maxima aligned the cosine is 0.85 (W1) and 0.84 (W2), against 0.73
with the original model. The early phase does not go away: its maximum is 0.107 of the late one with phi 1.5 and with phi 1, just above the
0.1 allowed, and larger than in the original model (0.058). With phi 1.5 no 4 msec pulse
ends before its spike, so the start was carried over from the original model.'''
TXT['blocked_intro']='''
## Blocked claims: what the dataset does have

These cells back the reasons given below. They decide no outcome.
'''
TXT['blocked']='''
**Not testable, for lack of data.**

- `fig3b-twenty-one-spikes`: no noise stimulus lasts longer than 38.1 sec. One setting adds up to 90 sec or more (axon 5, RMS 0.87, 12 trials,
  115 sec), and it holds 9,503 spikes at 83 Hz. The settings with a rate of 0.05 to 1 Hz add up to 30 and 11 sec.
- `fig3c-optimal-elicits-spike`, `fig3c-rectangular-pulses-fail`, `results-model-waveforms-fail`: no trial replays an average or a model
  waveform. The seven pulse trials hold square pulses of about 1 or 5 msec at 5 or 10 uA/cm2, and each pulse is followed by a spike.
- `fig6a-inhibitory-ratio`, `fig6b-inhibitory-matches-second-optimum`: every noise trial is balanced. `fig4-balanced-ratio` compares with
  the inhibitory case and is blocked with them. Its other half, the ratio for balanced currents, has a median of 0.71 (`elicited`, two
  axons) or 1.11 (`relaxed`, eight axons), against an accepted range of 0.4 to 1.1.
- `fig7a-short-excite-long-inhibit`, `fig7b-correlations`: the longer currents decay in 10 msec, not 20, in one axon, and none of those trials
  has an elicited spike under the rate rule.
- `fig7c-high-ph-shapes`, `fig7c-difference-more-pronounced`: nothing in the files says that any trial had a raised internal pH, and the
  20 msec currents are missing here too.
'''
TXT['summary']='''
## Summary

| Claim | Outcome |
|---|---|
| fig2b-depolarizing-rms | not reproduced (11 or 60% against 40%) |
| fig2b-oscillatory-component | reproduced |
| fig2c-rebound-rms | not reproduced (5 or 33% against 22%) |
| figs1-endogenous-similar | reproduced |
| fig3b-twenty-one-spikes | blocked, data missing |
| fig3c-optimal-elicits-spike | blocked, data missing |
| fig3c-rectangular-pulses-fail | blocked, data missing |
| fig3d-index-gaussian | reproduced |
| fig3d-spikes-above-2sd | reproduced, on an assumption (six spikes, two axons) |
| seven-axons-confirmed | partially reproduced, on an assumption (two axons, two of four parts) |
| fig4-two-phases | reproduced, on an assumption (two axons) |
| fig4-peak-few-msec | reproduced, on an assumption (two axons) |
| fig4-early-depolarization-varies | reproduced, on an assumption (two axons) |
| results-model-waveforms-fail | blocked, data missing |
| fig5a-two-minima-rms | partially reproduced (51 to 55% against 38%) |
| fig5b-model-matches-noise | partially reproduced, on an assumption |
| fig5c-revised-model-matches | partially reproduced, on an assumption |
| fig6a-inhibitory-ratio | blocked, data missing |
| fig4-balanced-ratio | blocked, data missing |
| fig6b-inhibitory-matches-second-optimum | blocked, data missing |
| fig7a-short-excite-long-inhibit | blocked, data missing |
| fig7b-correlations | blocked, data missing |
| fig7c-high-ph-shapes | blocked, data missing |
| fig7c-difference-more-pronounced | blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's
method.

**How the analysis differs.** The recordings are mostly of axons that fire on their own, so the paper's rule of rare spikes leaves six usable
spikes in two axons. Which spikes count is an assumption. Samples are averaged in tens. The model's optimum is found by a minimum-norm
iteration, checked against a boundary value solver.

**About the dataset.** It holds the conditions of the 2006 paper, not those of Figures 3C, 6 and 7. Most trials replay the same stretch of
noise, in several axons, and nothing in the files says so. Trial 1.10 has no axon signal on its voltage channel. `Irms.txt` differs from the traces
in seven trials. The pulse trials are labelled 25 uA/cm2 and hold 5 or 10.
'''
PY
python $TMPDIR/build.py; date -u
python tools/entry.py lock entries/forger-2011 2>&1 | tail -3; python tools/entry.py all entries/forger-2011 2>&1 | tail -8; python $TMPDIR/show.py executed/forger-2011/reproduce_forger_2011.ipynb $TMPDIR/out > $TMPDIR/out/o2.txt; grep -c ERROR $TMPDIR/out/o2.txt; diff <(grep -v '^$' $TMPDIR/out/o.txt) <(grep -v '^$' $TMPDIR/out/o2.txt)
```

```
Exit code 1
Sun Dec 27 22:42:52 UTC 2026
Sun Dec 27 22:42:53 UTC 2026
wrote forger-2011/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-forger-2011 in executed/forger-2011/.venv/share/jupyter/kernels/registry-forger-2011
0 error(s)
pass  reproduce_forger_2011.ipynb  (136 s)
0
219d218
<     6 a6t08          68.12          95.60      0.00            -0.02          2.19
220a220
>     6 a6t08          68.12          95.60      0.00            -0.02          2.19
448,453c448,453
< phi 1.5: no 4 msec pulse gives a spike after it ends; start [10.023  0.138  0.379  0.495]
<   phi 1.5 dep  one step 0.40: RMS 2.4935, end [10.0228  0.1381  0.379   0.4948], 69 solutions, peak after 89 mV
<   phi 1.5 dep  one step 0.15: RMS 2.4935, end [10.0228  0.1381  0.379   0.4948], 64 solutions, peak after 89 mV
<   phi 1.5 dep  any step 0.40: RMS 2.4935, end [10.0228  0.1381  0.379   0.4948], 678 solutions, peak after 89 mV
<   phi 1.5 dep  any step 0.15: RMS 2.4935, end [10.0228  0.1381  0.379   0.4948], 632 solutions, peak after 89 mV
< phi 1.5: revised model, early maximum / late maximum -0.124, turning points [(-18.4, -2.006), (-14.8, 3.509), (-11.4, 0.001), (-11.2, 0.001), (-10.5, -0.004), (-10.3, -0.003), (-5.8, -1.311), (-2.1, 2.613), (-0.6, 1.015)]; original model 0.058
---
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/v/bin/activate; python - <<'E'
import os
T=os.environ['TMPDIR']
p=T+'/text.py'; s=open(p).read()
a=s.index("TXT['r_5c']='''"); b=s.index("TXT['blocked_intro']")
s=s[:a]+"""TXT['r_5c']='''**Result: partially reproduced.** The match holds. With phi 1.5, as the paper states, axon 2 has a cosine of 0.91 to 0.93 with either alignment
and window, against 0.58 to 0.86 with the original model. With phi 1 it has 0.84 to 0.85 with the maxima aligned (0.73 with the original) and 0.35 to
0.50 with the ends aligned. At least one axon also matches under the two other spike rules. The early phase does not go away: its maximum is 0.107
of the late one with phi 1.5 and with phi 1, just above the 0.1 allowed, and larger than in the original model (0.058). With phi 1.5 no 4 msec
pulse ends before its spike, so the start was carried over from the original model in small steps of the changed parameter.'''
"""+s[b:]
s=s.replace("""axons match with the maxima aligned and none with the ends aligned: the recorded depolarization is briefer and later than the
model's.""","""axons match with the maxima aligned and none with the ends aligned.""")
s=s.replace("| fig5c-revised-model-matches | partially reproduced, on an assumption |","| fig5c-revised-model-matches | partially reproduced |")
open(p,'w').write(s)
p=T+'/cells.py'; s=open(p).read()
s=s.replace('for n in {n for n, _ in r["ends"]}}','for n in sorted({n for n, _ in r["ends"]})}').replace('for n in {n for n, _ in L}})','for n in sorted({n for n, _ in L})})')
open(p,'w').write(s)
E
python $TMPDIR/build.py
cat > entries/forger-2011/README.md <<'E'
# Forger, Paydarfar & Clay (2011) from PhysioNet sgamp

Tests the findings of [Forger et al. (2011)](https://doi.org/10.1371/journal.pcbi.1002089) that can be tested on
[PHYSIONET:sgamp](https://physionet.org/content/sgamp/1.0.0/), version 1.0.0, which holds the membrane potential and stimulus
current of 8 squid giant axons in 170 trials. The paper's claims on the Hodgkin and Huxley model are computed from its equations.

| Claim | Outcome |
|---|---|
| Optimized stimulus has about 40% less RMS current than a 4 msec pulse | Not reproduced (11 or 60%) |
| It has an oscillatory component before the final depolarization | Reproduced |
| Optimized stimulus has about 22% less RMS current than a 10 msec hyperpolarizing pulse | Not reproduced (5 or 33%) |
| Stimuli made of synaptic conductances are similar | Reproduced |
| The similarity index is near Gaussian | Reproduced |
| Every spike follows a segment above 2 SD | Reproduced, on an assumption (six spikes, two axons) |
| Two phases, hyperpolarizing then depolarizing | Reproduced, on an assumption (two axons) |
| The maximum comes within a few msec of the spike | Reproduced, on an assumption (two axons) |
| Early depolarization in some axons only | Reproduced, on an assumption (two axons) |
| The results of Figure 3 hold in all seven axons | Partially reproduced (two axons, two of four parts) |
| Two local minima, the depolarizing one with 38% less RMS current | Partially reproduced (51 to 55%) |
| The model's optimum matches the recorded average | Partially reproduced |
| The revised model lacks the early phase and matches an axon | Partially reproduced |
| The 100 sec example trial, the replayed average, equal-RMS pulses, model waveforms (four claims) | Blocked: data missing |
| Inhibitory currents only, and the ratio of phases compared with it (three claims) | Blocked: data missing |
| 20 msec currents and raised internal pH (four claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

Most axons in the dataset fire on their own, and only nine noise trials have the paper's rate of 0.05 to 1 Hz. The averages rest on
the six spikes in them that followed a silence in axons with at least two. The notebook also shows a wider selection of 143 spikes
in all eight axons.

Checks made: the SHA-256 of every file; sampling rates, units and ranges; the decay constants against the autocorrelation of the
current; the balance of the current; the listed RMS currents against the traces; repeated stimuli.

The attempt record is [`attempts/forger-2011-01.yaml`](../../attempts/forger-2011-01.yaml).

- `reproduce_forger_2011.ipynb`: the analysis, about three minutes.
- `squid.py`: loads the trials in mV and uA/cm2, finds spikes and takes spike-triggered averages. Other notebooks on this dataset can
  import it.
- `hhopt.py`: the Hodgkin and Huxley model and its minimum-RMS stimuli.
E
cat > $TMPDIR/att.py <<'PY'
import yaml
NB='reproduce_forger_2011.ipynb'
RULE=('Which spikes enter an average is an assumption. Only trials with 0.05 to 1 Hz are used, counting every spike during the noise, and from them the spikes that follow at least 50 msec of silence and whose 20 msec window lies in the noise. The paper speaks of spikes "elicited infrequently (0.05-1 Hz)" and of "the 20 msec signals that preceded each action potential" (Results, Optimization using noisy perturbations, paragraphs 1 and 2), and of "rare action potentials (<1 Hz)" (Figure 3 legend). It does not foresee axons that fire on their own, as these do. 50 msec is twice their longest free-running interval (24.2 msec). Results with every spike of the same trials, and with the rate applied to elicited spikes only, are shown.')
FEW='Two axons (2 and 6), with four and two spikes, in place of seven; axon 1 has a single usable spike and the others none.'
DEC='Samples are averaged in tens, 125 to 12.5 kHz, a standard choice.'
W='The windows W1 and W2 and the poolings T1 and T2 are run; T1 leaves axon 2 alone.'
O=[]
def c(claim,outcome,notes,dev=(),**k):
    o=dict(claim=claim,outcome=outcome); 
    if outcome=='blocked': o['blocked_by']='data_missing'
    o['notebook']=NB; o['output']=k.pop('output','claim:'+claim); o.update(k); o['notes']=notes
    if dev: o['deviations']=list(dev)
    O.append(o)
SOLVER='The optimum is found by repeated minimum-norm solutions of the linearised problem, in place of bvp4c; solve_bvp on the Euler equations gives the same RMS to 0.1%.'
SLIGHT='"Slightly suprathreshold" (Methods, Calculus of variations) is taken as 2% above threshold, which with phi 1 gives the printed V, m and n. From 0.1 to 3% the reduction changes by about one percentage point.'
c('fig2b-depolarizing-rms','not_reproduced','Over the same 20 msec the optimized stimulus has 11.5% (phi 1.5) or 11.2% (phi 1) less RMS current, and with each RMS over its own duration 60.4 or 60.3% less, against 40 +/- 4%. A reduction is certain, since the pulse is itself one way to the end state, so its size is what is tested. For the printed end state (h 0.5954) the solver got 52% (phi 1.5) and 43% (phi 1) of the way, where the stimulus already needs 3.4 and 3.8 times the RMS of the pulse. As mean square, which does not decide, the reduction is 21.7 or 21.1%. Questions for the authors: is the 40% of RMS current or of another measure, over which time is the RMS of the pulse taken, and is the printed h a misprint?',[SOLVER,SLIGHT,'The measured value is that of the first reading (phi 1.5, the model\'s own end state, both RMS over 20 msec).','The end state E1 could not be solved to the end.'],measured=11.5)
c('fig2b-oscillatory-component','reproduced','With phi 1 the current rises to 0.58, falls to -0.65 and rises to 2.57 uA/cm2, and V goes 0.93 mV above and 1.30 mV below rest before the final depolarization. With phi 1.5 the sequence is the same (0.78, -0.66, 3.47 uA/cm2; 1.07 and 1.25 mV).',[SOLVER,SLIGHT,'Shown for the model\'s own end state (E2) only.'])
c('fig2c-rebound-rms','not_reproduced','The reduction is 4.5% (phi 1.5) or 5.9% (phi 1) over the same 20 msec, and 32.5 or 33.4% with each RMS over its own duration, against 22 +/- 2.2%. As mean square it is 8.8 or 11.4%. The question to the authors on fig2b-depolarizing-rms applies.',[SOLVER,'The amplitude is 2% above threshold, as for the depolarizing pulse.','The measured value is that of the first reading (phi 1.5, both RMS over 20 msec).'],measured=4.5)
c('figs1-endogenous-similar','reproduced','With phi 1 the cosine between the constrained and the free optimum to the same end state is 0.988 (E_syn +25 mV) and 0.999 (-25 mV), and 0.874 and 0.973 against the optima of Figure 2. With phi 1.5 the constrained problem was not solved, and the end states of Text S1 do not give a spike (peaks 8 and 3 mV above rest).',['Equation S2 as extracted lacks the factor 2 that S1 implies; S1 is followed.','The problem is solved by the minimum-norm iteration on the conductance, in place of the paper\'s Newton solution of S2 with the Euler equations.','Tested with phi 1 only, as the problem was not solved with phi 1.5.'])
c('fig3b-twenty-one-spikes','blocked','The example trial is not in the dataset. No noise stimulus lasts longer than 38.1 sec. One stimulus setting adds up to 90 sec or more (axon 5, RMS 0.87, 12 trials, 115 sec), with 9,503 spikes at 83 Hz. The settings with 0.05 to 1 Hz add up to 30 sec (9 spikes) and 11 sec (4 spikes).',output='blocked-checks')
c('fig3c-optimal-elicits-spike','blocked','No trial applies an average as a stimulus. The 170 trials are 163 of noise and 7 of square pulses.',output='finding-conditions-missing')
c('fig3c-rectangular-pulses-fail','blocked','No optimal stimulus was applied to any axon, so no pulse matches its RMS. The seven pulse trials hold pulses of about 1 or 5 msec at 5 or 10 uA/cm2, each followed by a spike within 10 msec.',output='finding-conditions-missing')
c('fig3d-index-gaussian','reproduced','Between 67.5 and 69.5% of time points lie within 1 SD and 94.8 to 95.9% within 2 SD, for every spike rule, window and pooling, in every axon with an average (two axons under the main rule, eight under the widest). Skewness and excess kurtosis are within 0.04 of zero under the main rule. The input is a sum of many small currents, so any fixed template gives this.',[DEC,'The example axon cannot be identified; all axons with an average are used.',W])
c('fig3d-spikes-above-2sd','reproduced','Six spikes in two axons. All four of axon 2 (lowest 3.73 SD) and both of axon 6 (lowest 2.86) exceed 2 SD, with W1 and W2. Left out of the average, the four of axon 2 still do and the two of axon 6 do not. As many random times all pass in 1 to 2% of repeats for axon 2 and 49 to 58% for axon 6, over five seeds, so axon 6 is no real test. With every spike of the same trials, 2 of 4, 4 of 4, 2 of 8 and 3 of 11 pass in axons 1, 2, 3 and 6 (W1). With the rate applied to elicited spikes only, 87 of 143 pass (W1), and all of them in axon 1 alone. Question for the authors: which spikes enter an average when an axon also fires on its own?',[RULE,FEW,W,DEC],assumed=True,measured=100)
c('seven-axons-confirmed','partially_reproduced','The near-Gaussian index and the spikes above 2 SD hold in the two axons that can be tested (2 and 6). The replayed average and the equal-RMS pulses are in no axon. The claim depends on two blocked claims; its criterion provides for axons in which only some parts can be tested, and is followed.',[RULE,FEW,'Two of the four parts can be tested.'],assumed=True,measured=2)
c('fig4-two-phases','reproduced','Axon 2 (4 spikes) has a minimum 2.83 SEM below zero and then a maximum 9.13 SEM above it, and axon 6 (2 spikes) 10.14 and 2.41 SEM. Averages of as many random times pass in 18 to 26% and 25 to 33% of repeats, over five seeds, so the test is weak at these counts. With the rate applied to elicited spikes only, 7 of 8 axons pass (5 to 42 spikes each), all but axon 3, against 10 to 17% by chance. With every spike of the rare-spike trials, 2 of 4 pass.',[RULE,FEW,W,DEC],assumed=True)
c('fig4-peak-few-msec','reproduced','The maximum is 2.2 msec before the peak voltage in axon 2 and 1.7 msec in axon 6. With the rate applied to elicited spikes only it is within 5 msec in 7 of 8 axons (W1) or 8 of 8 (W2); with every spike of the rare-spike trials in 2 of 4.',[RULE,FEW,W,DEC],assumed=True)
c('fig4-early-depolarization-varies','reproduced','Axon 2 has an early maximum of 0.48 of the late one, 12.6 msec before the peak, and axon 6 has none (-0.07 of it, an average of two spikes). Under reading (a), 2 SEM, neither axon has it (axon 2 at 1.8 SEM). With the rate applied to elicited spikes only, reading (a) finds it in 6 (W1) or 7 (W2) of 8 axons and reading (b) in all eight. Question for the authors: when is the phase counted as apparent?',[RULE,FEW,W,DEC,'Reading (b), more than 0.1 of the late maximum, is assumed, because Figure 4 shows curves scaled to their maximum and no SEM.'],assumed=True)
c('results-model-waveforms-fail','blocked','No trial applies a waveform of the model.',output='finding-conditions-missing')
c('fig5a-two-minima-rms','partially_reproduced','There are two distinct minima, one mainly depolarizing and one mainly hyperpolarizing (cosine -0.61 and -0.55). The first has 55.2% (phi 1.5) or 51.2% (phi 1) less RMS current, against 38 +/- 3.8%. Searches with two step sizes, changing one variable or several at a time, agree to 0.22%. Perturbed, the depolarizing search returns to within 0.2% of the RMS and the hyperpolarizing one to within 2%. Question for the authors: which phi and which refined end states gave Figure 5A?',[SOLVER,'The search runs with one variable changed at a time (Methods, Calculus of variations) and with "one or more" (Results, Comparison of the noise and calculus of variations methods, paragraph 1).','A spike is a peak above 0 mV, 60 mV above rest, within 25 msec of the end of the stimulus.','No search starts from the printed end state (E1), whose stimulus could not be solved.'],measured=55.2)
c('fig5b-model-matches-noise','partially_reproduced','One of two axons matches, which is not more than half. With the maxima aligned axon 2 has a cosine of 0.86 (phi 1.5) or 0.73 (phi 1), higher than with the hyperpolarizing optimum (0.65 and 0.53 to 0.54), and axon 6 (two spikes) 0.32 to 0.44. With the ends aligned axon 2 has 0.72 (W1, phi 1.5) and otherwise 0.44 to 0.58, and axon 6 is below zero. With the rate applied to elicited spikes only, 5 to 8 of 8 axons match with the maxima aligned and none with the ends aligned.',[RULE,FEW,W,DEC,'The outcome takes the maxima as aligned, as Figure 4 and 5 scale the curves to their maxima; with the ends aligned axon 2 matches in one of four combinations of window and phi.'],assumed=True)
c('fig5c-revised-model-matches','partially_reproduced','The match holds and the loss of the early phase does not. With phi 1.5 axon 2 has a cosine of 0.91 to 0.93 with either alignment and window, against 0.58 to 0.86 with the original model. With phi 1 it is 0.84 to 0.85 with the maxima aligned (original 0.73) and 0.35 to 0.50 with the ends aligned. At least one axon also matches under the two other spike rules. The early maximum is 0.107 of the late one with both phi, just above the 0.1 allowed, and larger than in the original model (0.058).',[RULE,FEW,'With phi 1.5 no 4 msec pulse of the revised model ends before its spike. The search there starts from the original model\'s optimum, carried over in small steps of the changed parameter.'])
c('fig6a-inhibitory-ratio','blocked','No trial has inhibitory currents only. In all 163 noise trials the mean current is below 0.13 of the RMS, and the trial table lists "EPSP/IPSP" for each.',output='finding-conditions-missing')
c('fig4-balanced-ratio','blocked','The claim compares with inhibitory currents, which are not in the dataset. For balanced currents alone the ratio has a median of 0.71 (0.58 and 0.85, axons 2 and 6), inside the accepted 0.4 to 1.1; with the rate applied to elicited spikes only the median over eight axons is 1.11 (W1) or 1.10 (W2).',output='blocked-checks')
c('fig6b-inhibitory-matches-second-optimum','blocked','No trial has inhibitory currents only. The hyperpolarizing optimum of the model is computed under fig5a-two-minima-rms.',output='finding-conditions-missing')
c('fig7a-short-excite-long-inhibit','blocked','No trial has 20 msec currents. The longer currents, in axon 6 only, decay in 10 msec, by their labels and their autocorrelation, and none of those trials has an elicited spike at 0.05 to 1 Hz. As a substitute that decides nothing, 20 spikes from faster-firing 10 msec trials have a mean current of -1.89 uA/cm2 from 10 to 5 msec before the peak, against 0.00 for 1 msec currents.',output='finding-conditions-missing')
c('fig7b-correlations','blocked','As fig7a-short-excite-long-inhibit, no trial has 20 msec currents.',output='finding-conditions-missing')
c('fig7c-high-ph-shapes','blocked','Nothing in the files or on the project page says that any trial had a raised internal pH, and there are no 20 msec currents.',output='finding-conditions-missing')
c('fig7c-difference-more-pronounced','blocked','As fig7c-high-ph-shapes.',output='finding-conditions-missing')
D=lambda kind,sev,st,out,**k: dict(kind=kind,**k,severity=sev,statement=st,notebook=NB,output=out)
F=[
D('data_missing','major','The dataset holds the conditions of the 2006 paper that the archive names as its source, not those of most of this paper, which the archive lists as also using it. There are no trials with inhibitory currents only, with 20 msec currents, with a replayed spike-triggered average or model waveform, with rectangular pulses of equal RMS current, or with a stated raised pH, and no 100 sec trial. Eleven of the paper\'s 24 claims cannot be tested.','finding-conditions-missing'),
D('metadata_insufficient','major','Most trials replay the same noise. Of 160 noise trials longer than 2.1 sec, 56 share one stimulus and 53 another, scaled in amplitude and across several axons, and the 160 hold only 15 different stimuli. Neither the trial table nor the project page says so. Trials and axons are not independent samples of the noise, and pooling them as if they were understates the error of an average.','finding-repeated-noise'),
D('data_missing','major','The voltage channel of trial 1.10 does not follow the axon. It stays between -42.0 and -39.7 mV (SD 0.47 mV), with no spike, under a stimulus that gives over 1,100 spikes and an SD of 17 mV in trials 1.08 and 1.09. The current channel shifts by -0.34 uA/cm2 after the stimulus. Nothing marks the trial as unusable.','finding-trial-1-10'),
D('metadata_error','minor','The RMS currents in Irms.txt differ from the traces by more than 3% in seven trials. Trial 2.07 is listed as 2.450 uA/cm2 and measures 2.161. In 6.02, 6.22, 6.36, 7.01, 7.02 and 7.03 the listed value is close to the RMS taken with the recording offset, which the page says is not applied current (7.01 is listed as 0.061 and measures 0.044).','finding-irms'),
D('metadata_error','major','The trial table labels the pulse trials as 5 V = 25 uA/cm2 pulses. The stimulus channel holds pulses of 1 V (5 uA/cm2) in five of the seven trials and 2 V (10 uA/cm2) in two. The files do not say whether the label or the scale of these trials is wrong.','finding-pulse-amplitude'),
dict(kind='methods_unavailable',statement='Which spikes enter a spike-triggered average, and how the rate of 0.05 to 1 Hz is counted, is not stated for axons that also fire on their own, as the axons of the dataset do. Did the authors use such axons, and did they leave out spikes that continue a train? This attempt takes spikes after 50 msec of silence in trials with 0.05 to 1 Hz counting every spike. The outcomes of fig3d-spikes-above-2sd, fig4-two-phases, fig4-peak-few-msec, fig4-early-depolarization-varies, fig5b-model-matches-noise and seven-axons-confirmed rest on it.'),
dict(kind='methods_unavailable',statement='Is an early depolarizing phase counted as apparent by its size against the late maximum or by its SEM? fig4-early-depolarization-varies takes the first, more than 0.1 of the maximum. How were the model and the recorded waveforms aligned in Figure 5B? fig5b-model-matches-noise takes the maxima as aligned.'),
dict(kind='methods_unavailable',statement='What do the reductions of about 40% and 22% measure? The paper says RMS current. From its equations the reductions are 11 and 5 to 6% over the same 20 msec, 60 and 33% with each RMS over its own duration, and 21 to 22 and 9 to 11% as mean square.'),
dict(kind='paper_inconsistency',statement='The Methods set phi to 1.5, but the printed end of the 4 msec pulse (V 7.91, m 0.1173, n 0.3548) is what the equations give with phi 1 and a pulse 2% above threshold (7.925, 0.1174, 0.3548). The end states of Text S1 give a spike with phi 1 and not with 1.5. The printed h (0.5954) is close to its resting value, where the equations give 0.535. Which phi was used for Figures 2, 5, S1 and S2?'),
dict(kind='paper_inconsistency',statement='The mean Poisson rate of each current type is 1 per msec in the legend of Figure 3 and 10 per msec in the Methods. The dataset\'s trial table gives 0.1 msec between currents for all 1 msec trials, which agrees with the Methods. The Methods give 10 sec periods and the Results a 100 sec trial; the dataset has periods of about 10 sec.'),
]
A=dict(schema_version=3,id='forger-2011-01',datasets=[dict(archive='physionet',id='sgamp',version='1.0.0',doi='10.13026/c25c73',relation='primary')],paper='doi:10.1371/journal.pcbi.1002089',date='2026-12-27',entry='forger-2011',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52176529906')),
 outcomes=O,findings=F)
class Dm(yaml.SafeDumper): 
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
    def ignore_aliases(self,d): return True
open('attempts/forger-2011-01.yaml','w').write(yaml.dump(A,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
from collections import Counter; print(Counter(o['outcome'] for o in O),len(O))
PY
python $TMPDIR/att.py
python tools/entry.py all entries/forger-2011 2>&1 | tail -4; python $TMPDIR/show.py executed/forger-2011/reproduce_forger_2011.ipynb $TMPDIR/out > $TMPDIR/out/o3.txt; diff <(grep -v '^$' $TMPDIR/out/o2.txt) <(grep -v '^$' $TMPDIR/out/o3.txt)
sed -n '/fig5c-revised/,/blocked-checks/p' $TMPDIR/out/o3.txt | grep -v '^$' | sed -n '12,36p'
grep -nE '—|rather|genuinely|\*\*[^R]' entries/forger-2011/README.md attempts/forger-2011-01.yaml | head; python tools/entry.py handover entries/forger-2011 | tail -2; git status --short; date -u
```

```
Counter({'blocked': 11, 'reproduced': 7, 'partially_reproduced': 4, 'not_reproduced': 2}) 24
error: attempts/forger-2011-01.yaml: claim 'fig2c-rebound-rms' was tested on data in another archive; list them under `inputs`
error: attempts/forger-2011-01.yaml: claim 'figs1-endogenous-similar' was tested on data in another archive; list them under `inputs`
error: attempts/forger-2011-01.yaml: claim 'fig5a-two-minima-rms' was tested on data in another archive; list them under `inputs`
5 error(s)
phi 1.0: revised model, early maximum / late maximum 0.107, turning points [(-15.4, 0.253), (-7.8, -1.536), (-3.3, 2.375)]; original model 0.058
cosine with the revised (cos) and original (orig) optimum
    rule end  axon  n  phi  cos_a  cos_b  orig_a  orig_b
elicited  W1     2  4  1.5   0.91   0.93    0.72    0.86
elicited  W1     2  4  1.0   0.50   0.85    0.56    0.73
elicited  W1     6  2  1.5   0.52   0.59   -0.02    0.44
elicited  W1     6  2  1.0  -0.26   0.39   -0.05    0.33
elicited  W2     2  4  1.5   0.93   0.93    0.58    0.86
elicited  W2     2  4  1.0   0.35   0.84    0.44    0.73
elicited  W2     6  2  1.5   0.39   0.59   -0.18    0.43
elicited  W2     6  2  1.0  -0.39   0.38   -0.17    0.32
  all      W1 phi 1.5: axons with at least 0.6 and at least the original's: (a) [2] (b) [2]
  all      W1 phi 1.0: axons with at least 0.6 and at least the original's: (a) [] (b) [2]
  all      W2 phi 1.5: axons with at least 0.6 and at least the original's: (a) [2] (b) [2]
  all      W2 phi 1.0: axons with at least 0.6 and at least the original's: (a) [] (b) [2]
[... 24 more lines not kept]
```

**Agent**

The only check failure is a missing `inputs` entry for the claims tested on the model alone. I'll add the source of the model's equations and do the clean run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/v/bin/activate; python - <<'E'
import os
p=os.environ['TMPDIR']+'/att.py'; s=open(p).read()
s=s.replace(" outcomes=O,findings=F)"," inputs=[dict(what='The Hodgkin and Huxley model, equations and constants, for the claims computed on the model. No recordings or other data. The rates and Nernst potentials are those printed in the paper (Methods, Hodgkin & Huxley model); the conductances (120, 36 and 0.3 mS/cm2) are those of the 1952 model it cites, as the claims file gives them.',source='https://doi.org/10.1371/journal.pcbi.1002089 and https://doi.org/10.1113/jphysiol.1952.sp004764')],outcomes=O,findings=F)")
s=s.replace("as Figure 4 and 5 scale","as Figures 4 and 5 scale").replace("paper\\'s 24 claims","24 claims read from the paper")
s=s.replace("the 1952 model it cites, as","the 1952 model it cites, as")
s=s.replace("just above the 0.1 allowed, and larger than in the original model (0.058).',[RULE,FEW,","just above the 0.1 allowed, and larger than in the original model (0.058).',[RULE+' The outcome is the same under all three rules, so it does not rest on this assumption.',FEW,W,DEC,")
open(p,'w').write(s)
E
python $TMPDIR/att.py; grep -n "24 claims" attempts/forger-2011-01.yaml
python tools/entry.py all entries/forger-2011 2>&1 | tail -4; python $TMPDIR/show.py executed/forger-2011/reproduce_forger_2011.ipynb $TMPDIR/out > $TMPDIR/out/o3.txt; diff <(grep -v '^$' $TMPDIR/out/o2.txt) <(grep -v '^$' $TMPDIR/out/o3.txt); python tools/entry.py handover entries/forger-2011 | tail -2; ls executed/forger-2011/handover; ls -la entries/forger-2011; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -nE '—|\brather\b|genuinely' entries/forger-2011/* attempts/forger-2011-01.yaml | grep -v lock | head; git status --short scripts; ls -la scripts | head -3; git diff --stat
```

```
Counter({'blocked': 11, 'reproduced': 7, 'partially_reproduced': 4, 'not_reproduced': 2}) 24
369:    trial. Eleven of the 24 claims read from the paper cannot be tested.
Installed kernelspec registry-forger-2011 in executed/forger-2011/.venv/share/jupyter/kernels/registry-forger-2011
0 error(s)
pass  reproduce_forger_2011.ipynb  (130 s)
158c158
< {'Current Pulse (5V = 25uA/cm2 Pulse)', 'Pulse (5V = 25uA/cm2 Pulse)'}
---
> {'Pulse (5V = 25uA/cm2 Pulse)', 'Current Pulse (5V = 25uA/cm2 Pulse)'}
219d218
<     6 a6t11          68.28          95.45     -0.00             0.02          2.18
220a220
>     6 a6t11          68.28          95.45     -0.00             0.02          2.18
504c504
< trials used: {'a6t26': 3, 'a6t46': 1, 'a6t48': 1, 'a6t25': 6, 'a6t18': 1, 'a6t17': 1, 'a6t31': 1, 'a6t30': 4, 'a6t32': 1, 'a6t43': 1}
---
> trials used: {'a6t17': 1, 'a6t18': 1, 'a6t25': 6, 'a6t26': 3, 'a6t30': 4, 'a6t31': 1, 'a6t32': 1, 'a6t43': 1, 'a6t46': 1, 'a6t48': 1}
wrote executed/forger-2011/handover
forger-2011.yaml
hhopt.py
[... 15 more lines not kept]
```

```
grep: entries/forger-2011/__pycache__: Is a directory
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 22:06 scripts
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; rm -r entries/forger-2011/__pycache__; find entries/forger-2011/.claude | head; git status --short -uall entries attempts
```

```
entries/forger-2011/.claude
entries/forger-2011/.claude/.cc-writes
?? attempts/forger-2011-01.yaml
?? entries/forger-2011/README.md
?? entries/forger-2011/entry.yaml
?? entries/forger-2011/hhopt.py
?? entries/forger-2011/reproduce_forger_2011.ipynb
?? entries/forger-2011/requirements.in
?? entries/forger-2011/requirements.lock.txt
?? entries/forger-2011/squid.py
```

**Agent**

The attempt on forger-2011 is recorded and the entry passes its checks. Of the 24 claims, 7 were reproduced, 4 partially reproduced, 2 not reproduced, and 11 are blocked because the data are missing. The final clean run took 130 s with 0 errors, and the handover package is built. Nothing is committed.

The record is `attempts/forger-2011-01.yaml` and the entry is `entries/forger-2011/`.

## 1. Outcomes

"Assumed" means the outcome rests on my rule for which spikes count (section 2).

| Claim | Outcome | Main numbers |
|---|---|---|
| `fig2b-depolarizing-rms` | not reproduced | 11% less RMS current over the same 20 msec, or 60% with each RMS over its own duration; paper 40% |
| `fig2b-oscillatory-component` | reproduced | current goes positive, negative, positive under both phi values |
| `fig2c-rebound-rms` | not reproduced | 5 to 6%, or 33%; paper 22% |
| `figs1-endogenous-similar` | reproduced | cosine 0.99 and 1.00 with phi 1; not solved with phi 1.5 |
| `fig3d-index-gaussian` | reproduced | holds under every reading |
| `fig3d-spikes-above-2sd` | reproduced, assumed | 6 of 6 spikes, in two axons |
| `fig4-two-phases` | reproduced, assumed | 2 of 2 axons; 7 of 8 with the wider spike selection |
| `fig4-peak-few-msec` | reproduced, assumed | 2.2 and 1.7 msec before the peak |
| `fig4-early-depolarization-varies` | reproduced, assumed | axon 2 has it, axon 6 does not |
| `seven-axons-confirmed` | partially reproduced, assumed | two axons, two of the four parts |
| `fig5a-two-minima-rms` | partially reproduced | 51 to 55% less RMS current; paper 38% |
| `fig5b-model-matches-noise` | partially reproduced, assumed | 1 of 2 axons, with the maxima aligned |
| `fig5c-revised-model-matches` | partially reproduced | cosine up to 0.93, but the early phase stays (0.107 of the maximum; limit 0.1) |
| `fig3b-twenty-one-spikes`, `fig3c-optimal-elicits-spike`, `fig3c-rectangular-pulses-fail`, `results-model-waveforms-fail` | blocked, data missing | no 100 sec trial, no replayed average or model waveform |
| `fig6a-inhibitory-ratio`, `fig4-balanced-ratio`, `fig6b-inhibitory-matches-second-optimum` | blocked, data missing | no trials with inhibitory currents only |
| `fig7a-short-excite-long-inhibit`, `fig7b-correlations`, `fig7c-high-ph-shapes`, `fig7c-difference-more-pronounced` | blocked, data missing | no 20 msec currents, no stated raised pH |

The assumed "reproduced" outcomes are thin: four spikes in axon 2 and two in axon 6. Random times pass the two-phase test in 18 to 33% of repeats. Only axon 2 gives a real test of the 2 SD claim.

## 2. Dataset, assumptions and questions

**Findings about the data**
- The archive names a 2006 paper by the same authors as the source, and most conditions specific to the 2011 paper are absent (major).
- The noise is replayed: two stimuli account for 109 of 160 noise trials, across several axons, and this is not documented (major).
- The voltage channel of trial 1.10 carries no axon signal (major).
- Pulse trials are labelled 25 uA/cm2, but the traces hold 5 or 10 (major).
- `Irms.txt` differs from the traces by more than 3% in seven trials (minor).

**Assumptions**
- Most axons fire on their own, which the paper does not foresee. I used trials with 0.05 to 1 Hz, counting every spike, and kept only spikes that follow 50 msec of silence. Two other rules are shown, and several outcomes would differ under them.
- For `fig4-early-depolarization-varies`, the early phase is judged by its size against the late maximum.
- For `fig5b-model-matches-noise`, the maxima are aligned.

**Questions for the paper's authors**
- Which spikes enter an average when an axon also fires on its own?
- When does an early phase count as apparent, and how were the curves in Figure 5B aligned?
- What do the 40% and 22% measure?
- Was phi 1 used? The printed end state fits phi 1, not the stated 1.5, and the printed h of 0.5954 looks like a misprint.
- Which Poisson rate and trial length are right? The paper gives two of each.

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies.** A claim that depends on a blocked claim must be blocked, but the criterion of `seven-axons-confirmed` allows a partial test. I followed the criterion there and blocked `fig4-balanced-ratio`.
2. **Few spikes.** There is no rule for a test that passes on very few samples. I reported how often random times pass.
3. **Readings that disagree.** For readings listed in a criterion, "matches under any" and "the outcome they all give" conflict. I adopted one reading as an assumption where the criterion did not say.
4. **A guaranteed direction.** The optimized stimulus always uses less current than the pulse, so "weaker effect" means little. I recorded "not reproduced" for `fig2b-depolarizing-rms` and `fig2c-rebound-rms`.
5. **Model-only claims.** The checker requires `inputs` for `data: elsewhere` even when no data are used. I listed the source of the equations.
6. **Substitute conditions.** It is unclear whether a near condition (10 msec for 20 msec) can test a claim. I blocked those claims and showed the substitute without an outcome.
7. **Hashes in the header.** Listing every file's hash there is impractical for over 300 files. The header gives the hash of the checksum list, and a cell prints the first 16 characters for each file.

## 4. Runtime and failures

- The work took from 22:23 to about 22:50 UTC.
- The model solver did not reach the printed end state (h 0.5954); it got 43 to 52% of the way.
- My first search of the revised model at phi 1.5 settled on a poor solution. I replaced it with a stepwise start before the final run.
- The first check of the record failed on the missing `inputs`, now fixed.

## End of run

45 turns, 27 minutes, $5.14 at API prices, result: success.
