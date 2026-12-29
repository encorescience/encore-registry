# vinje-2000 · verifier-1 · run 51802442094

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c $(find . -name '*.py' -o -name '*.md' -o -name '*.y*ml' -o -name '*.ipynb' | grep -v '^./\.')
```

```
./vinje-2000.yaml
./paper/pvc-4.data-description.txt
./paper/10.1126-science.287.5456.1273.pdf
./paper/10.1126-science.287.5456.1273.txt
./vinje.py
./reproduce_vinje_2000.ipynb
 34989 ./vinje-2000.yaml
 11255 ./vinje.py
147885 ./reproduce_vinje_2000.ipynb
     0 ./pnpm-lock.yaml
194129 total
```

**Agent calls Bash**

```bash
cat vinje-2000.yaml
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/005d2619-7064-4397-8772-cde47fe34301/tool-results/b6hfsr2a0.txt

Preview (first 2KB):
# Claims for Vinje & Gallant (2000), "Sparse Coding and Decorrelation in Primary Visual Cortex
# During Natural Vision", Science 287, 1273-1276.
# Source: the version of record (PDF, text extracted from it), read in full. The Methods are the
# paper's numbered "References and Notes" (notes 9 to 24). The paper has no supplement and links
# no code or data, so no code was read. Figures 1 to 4 were read from the PDF. The counts of
# significant neurons in Figure 2 were read from the heights of its bars in the PDF's vector
# drawing; the bars of each panel add up to the n printed in it.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md. The reader had seen the description of the
# dataset on the archive (its readme), and none of its data.
#
# The data the paper used
# - Subjects: two awake, behaving macaques (Macaca mulatta); extracellular recordings of 61
#   well-isolated single V1 neurons (note 11). Fixation within 0.35 degrees. CRF diameters about
#   20 to 50 min of arc; manual estimates confirmed by reverse correlation in 38 of 61 (note 15).
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat vinje.py paper/pvc-4.data-description.txt
```

**Agent calls Bash**

```bash
cat paper/10.1126*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_vinje_2000.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        print('--- OUT', o['output_type'], list(d))
        print(''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])))
        if o['output_type']=='error': print(o['ename'],o['evalue'])
E
```

```
<persisted-output>
Output too large (64.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/005d2619-7064-4397-8772-cde47fe34301/tool-results/bpou484oo.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Vinje and Gallant (2000) from CRCNS pvc-4

**Paper.** Vinje WE, Gallant JL (2000). Sparse coding and decorrelation in primary visual cortex
during natural vision. *Science* 287, 1273-1276.
[doi:10.1126/science.287.5456.1273](https://doi.org/10.1126/science.287.5456.1273). The claims file
was written from the version of record, whose Methods are its notes 9 to 24.

**Data set.** [CRCNS pvc-4](https://crcns.org/data-sets/vc/pvc-4) (doi:10.6080/K0CC0XMD), version
`unversioned`: CRCNS does not version its data sets, so there is no other version to choose, and the
paper cites none. The MD5 sums the data set publishes in `checksums.md5` for the files read are
`6d228adcd35813efa5d75f6616b48982` (crcns-pvc4-data.zip) and `13907a6faa0b3fcffefcb75107a51142`
(crcns-pvc4-readme.txt); a later change to the files would change them. The sums are quoted, not
recomputed, as the zip is read in place and never downloaded whole. Its file CONDITIONS.txt names this
paper and David, Vinje and Gallant (2004) as the articles where the data appeared.

[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "vinje-2000.yaml"
}
```

```
1	# Claims for Vinje & Gallant (2000), "Sparse Coding and Decorrelation in Primary Visual Cortex
2	# During Natural Vision", Science 287, 1273-1276.
3	# Source: the version of record (PDF, text extracted from it), read in full. The Methods are the
4	# paper's numbered "References and Notes" (notes 9 to 24). The paper has no supplement and links
5	# no code or data, so no code was read. Figures 1 to 4 were read from the PDF. The counts of
6	# significant neurons in Figure 2 were read from the heights of its bars in the PDF's vector
7	# drawing; the bars of each panel add up to the n printed in it.
8	#
9	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
10	# 2026-12-25, protocol as stated in docs/protocol.md. The reader had seen the description of the
11	# dataset on the archive (its readme), and none of its data.
12	#
13	# The data the paper used
14	# - Subjects: two awake, behaving macaques (Macaca mulatta); extracellular recordings of 61
15	#   well-isolated single V1 neurons (note 11). Fixation within 0.35 degrees. CRF diameters about
16	#   20 to 50 min of arc; manual estimates confirmed by reverse correlation in 38 of 61 (note 15).
17	# - Natural vision movies: gray-scale patches of a natural scene along a simulated scan path,
18	#   fixations drawn from a gaussian (mean 350 ms, SD 50 ms; note 9), 13.8-ms frames at 72 Hz,
19	#   5 to 10 s long, shown in 5-s segments on successive trials, sizes interleaved. Patches one,
20	#   two, three and four times the CRF diameter; Figure 2 prints n = 47, 39, 30 and 38 neurons.
[... 511 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/005d2619-7064-4397-8772-cde47fe34301/tool-results/b7ordowqz.txt"
}
```

```
1	DOI: 10.1126/science.287.5456.1273
2	Version: version of record
3	Source: PDF supplied by a person
4	Stored: 2026-12-20
5	Extracted: PyMuPDF, dehyphenated, NFKC
6	------------------------------------------------------------------------
7	
8	=== page 1 ===
9	Sparse Coding and
10	Decorrelation in Primary Visual
11	Cortex During Natural Vision
12	William E. Vinje1,2 and Jack L. Gallant1,3*
13	Theoretical studies suggest that primary visual cortex (area V1) uses a sparse
14	code to efficiently represent natural scenes. This issue was investigated by
15	recording from V1 neurons in awake behaving macaques during both free
16	viewing of natural scenes and conditions simulating natural vision. Stimulation
17	of the nonclassical receptive field increases the selectivity and sparseness of
18	individual V1 neurons, increases the sparseness of the population response
19	distribution, and strongly decorrelates the responses of neuron pairs. These
20	effects are due to both excitatory and suppressive modulation of the classical
[... 561 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/005d2619-7064-4397-8772-cde47fe34301/tool-results/bpou484oo.txt"
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Vinje and Gallant (2000) from CRCNS pvc-4
4	
5	**Paper.** Vinje WE, Gallant JL (2000). Sparse coding and decorrelation in primary visual cortex
6	during natural vision. *Science* 287, 1273-1276.
7	[doi:10.1126/science.287.5456.1273](https://doi.org/10.1126/science.287.5456.1273). The claims file
8	was written from the version of record, whose Methods are its notes 9 to 24.
9	
10	**Data set.** [CRCNS pvc-4](https://crcns.org/data-sets/vc/pvc-4) (doi:10.6080/K0CC0XMD), version
11	`unversioned`: CRCNS does not version its data sets, so there is no other version to choose, and the
12	paper cites none. The MD5 sums the data set publishes in `checksums.md5` for the files read are
13	`6d228adcd35813efa5d75f6616b48982` (crcns-pvc4-data.zip) and `13907a6faa0b3fcffefcb75107a51142`
14	(crcns-pvc4-readme.txt); a later change to the files would change them. The sums are quoted, not
15	recomputed, as the zip is read in place and never downloaded whole. Its file CONDITIONS.txt names this
16	paper and David, Vinje and Gallant (2004) as the articles where the data appeared.
17	
18	**What the data set holds.** Responses of 52 V1 neurons to natural vision movies, with the movies, and
19	of subsets of them to dynamic gratings and natural images. The paper's main manipulation, one movie shown at one, two, three
20	and four times the diameter of the classical receptive field (CRF), is not in it: each neuron has a given
[... 786 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/a; cd $TMPDIR/a
for f in filelist.txt checksums.md5 crcns-pvc4-conditions.txt CONDITIONS.txt; do echo "== $f"; curl -sS -m 60 -o $f -w '%{http_code} %{size_download}\n' https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-4/$f; done
curl -sS -m 60 "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-4/" | head -c 2500; echo; head -c 1500 filelist.txt; python3 -c "import fsspec,scipy,numpy,aiohttp;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import numpy as np, vinje as v
print(v.sparseness([1,1,1,1]),v.sparseness([0,0,0,5]),v.sparseness([1,2,3]))
rng=np.random.default_rng(0)
# synthetic movie change trace
ch=[np.nan];truth=[];t=0
for k in range(40):
    f=int(rng.normal(25,3.6)); s=int(rng.integers(2,5)); a=len(ch)-1; ch+= [0.1]*(f-1); truth.append((a,a+f)); ch+=[30.]*(s+1)
ch=np.array(ch); fx=v.fixations(ch); print(fx[:4],truth[:4], [ (a,b) for _,a,b in fx]==truth)
# latency + fixation means
r=np.full(len(ch),.1)
for a,b in truth: r[a+4:b+4]+=.5; 
for i in np.where(np.nan_to_num(ch)>1)[0]:
    if i+4<len(r): r[i+4]+=2
rec={'movie':0,'r':r,'fixations':fx}
print('lat',v.latency([rec],{0:{'change':ch}}))
print(v.fixation_means(rec,4)[0][:4])
print('kurt gauss',v.kurtosis(rng.normal(size=10**6)))
# false-positive rates
P=[(v.paired_p(rng.normal(size=20),rng.normal(size=20),rng),v.label_p(rng.normal(size=20),rng.normal(size=20),rng,300)) for _ in range(300)]
print('FPR',(np.array(P)<.05).mean(0))
print('nominal',[ (c,v.nominal_size(c)) for c in (1,1.44,1.54,1.67,2.5,2.85,3.12,3.56,5.8)])
# single-trial bias: same rate, 1 vs 20 repeats
rate=.2*np.exp(rng.normal(size=3475)*.8)
for n in (1,5,20): 
    x=rng.poisson(rate,(n,3475)).mean(0); fm=x[:3475//25*25].reshape(-1,25).mean(1); print(n,v.sparseness(x),v.sparseness(fm))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv ve 2>&1 | tail -1; ve/bin/pip install -q numpy scipy fsspec aiohttp 2>&1 | tail -3; ve/bin/python -c "import numpy,scipy,fsspec,aiohttp; print('ok')"
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/s/ls.py <<'E'
import urllib.request,io,zipfile
U="https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-4/crcns-pvc4-data.zip"
class R(io.RawIOBase):
    n=1721456663;p=0
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0): s.p=[0,s.p,s.n][w]+o; return s.p
    def readinto(s,b):
        if s.p>=s.n or not len(b): return 0
        e=min(s.n,s.p+len(b))-1
        d=urllib.request.urlopen(urllib.request.Request(U,headers={"Range":f"bytes={s.p}-{e}"})).read(); b[:len(d)]=d; s.p+=len(d); return len(d)
z=zipfile.ZipFile(io.BufferedReader(R(),1<<18))
for i in z.infolist(): print(i.file_size,"%04d-%02d-%02d"%i.date_time[:3],i.filename)
for i in z.infolist():
    if i.filename.split('/')[-1].lower().startswith(('condition','readme')) and i.file_size<20000: print('=====',i.filename); print(z.read(i).decode('latin1'))
E
python3 -I $TMPDIR/s/ls.py > $TMPDIR/list.txt; wc -l $TMPDIR/list.txt; grep -v 'PublicData/\(Nat\|DGrat\|NatRev\)/' $TMPDIR/list.txt | head -80; grep 'Nat/' $TMPDIR/list.txt | grep -iE 'r0081A|r0076B|r0143C|r0170A|r0065A|r0112A|r0169B|r0208D|r0031A|size'
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/ve/bin/python3 -m pip install --upgrade pip
ok
Shell cwd was reset to
```

```
756 /tmp/claude-1001/list.txt
737 2008-06-25 PublicData/CONDITIONS.txt
0 2008-07-21 PublicData/functions/
4359 2007-08-23 PublicData/functions/loadimfile.m
3086 2007-01-18 PublicData/functions/openimfile.m
3191 2007-01-18 PublicData/functions/respload.m
708 2007-01-18 PublicData/functions/strsep.m
7391 2008-07-21 PublicData/functions/readfromimfile.m
2753 2008-07-21 PublicData/readme3.txt
221 2008-06-25 PublicData/RESTRICTIONS.txt
===== PublicData/CONDITIONS.txt
These data are given freely for use by researchers with a University affiliation. In publications, 
we ask that you cite the following articles where these data appeared originally, and where the 
data acquisition protocols are presented in detail:

1. Vinje, W.E. & Gallant, J.L. (2000). Sparse coding and decorrelation in primary visual cortex 
during natural vision. Science, 287, 1273-1276.

2. David, S.V., Vinje, W.E. & Gallant, J.L. (2004). Natural stimulus statistics alter the receptive 
field structure of V1 neurons. Journal of Neuroscience, 24, 6991-7006.
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/syn.py <<'E'
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'
import numpy as np, vinje as v
print(v.sparseness([1,1,1,1]),v.sparseness([0,0,0,5]),v.sparseness([1,2,3]))
rng=np.random.default_rng(0)
ch=[np.nan];truth=[]
for k in range(40):
    f=int(rng.normal(25,3.6)); s=int(rng.integers(2,5)); a=len(ch)-1; ch+=[0.1]*(f-1); truth.append((a,a+f)); ch+=[30.]*(s+1)
ch=np.array(ch); fx=v.fixations(ch); print('fix ok',[(a,b) for _,a,b in fx]==truth)
r=np.full(len(ch),.1)
for a,b in truth: r[a+4:b+4]+=.5
for i in np.where(np.nan_to_num(ch)>1)[0]:
    if i+4<len(r): r[i+4]+=2
rec={'movie':0,'r':r,'fixations':fx}
print('lat (true 4)',v.latency([rec],{0:{'change':ch}}),'means',v.fixation_means(rec,4)[0][:4])
nl=[v.latency([{'movie':0,'r':rng.poisson(.05,len(ch)).astype(float)}],{0:{'change':ch}}) for _ in range(300)]
print('latency on noise',np.bincount(nl,minlength=13)[1:])
print('kurt gauss',v.kurtosis(rng.normal(size=10**6)))
P=[(v.paired_p(rng.normal(size=20),rng.normal(size=20),rng),v.label_p(rng.normal(size=20),rng.normal(size=20),rng,300)) for _ in range(400)]
print('FPR',(np.array(P)<.05).mean(0))
rate=.2*np.exp(rng.normal(size=3475)*.8)
for n in (1,5,20):
    x=rng.poisson(rate,(n,3475)).mean(0); fm=x[:3475//25*25].reshape(-1,25).mean(1); print('repeats',n,round(v.sparseness(x),3),round(v.sparseness(fm),3))
# exact label test for the printed 1x-3x values
import itertools
D={1:[(58.1,45.5),(38.4,11.5),(68.0,20.2)],2:[(27.6,13.7),(94.7,81.7),(65.1,7.7),(76.4,45.4),(97.2,82.9)],3:[(87.0,70.5),(49.0,30.5),(93.1,87.9),(90.4,88.3),(89.9,50.1)]}
for z,d in D.items():
    d=np.array(d);x=np.r_[d[:,0],d[:,1]];k=len(d);o=abs(d[:,0].mean()-d[:,1].mean())
    al=[abs(x[list(c)].mean()-(x.sum()-x[list(c)].sum())/k) for c in itertools.combinations(range(2*k),k)]
    pr=[abs((np.array(s)*(d[:,0]-d[:,1])).mean()) for s in itertools.product((-1,1),repeat=k)]
    print(z,'exact label p',np.mean(np.array(al)>=o-1e-9),'min possible',2/len(al),'exact paired',np.mean(np.array(pr)>=o-1e-9))
E
$TMPDIR/ve/bin/python $TMPDIR/s/syn.py
sed -i '/^for i in z.infolist/,$d' $TMPDIR/s/ls.py; cat >> $TMPDIR/s/ls.py <<'E'
for f in ('respload.m','readfromimfile.m'): print('=====',f); print(z.read('PublicData/functions/'+f).decode('latin1'))
E
python3 -I $TMPDIR/s/ls.py
```

```
0.0 1.0 0.21428571428571433
fix ok True
lat (true 4) 4 means [0.6        0.67407407 0.68       0.67692308]
latency on noise [24 27 33 34 29 20 21 27 15 18 24 28]
kurt gauss 3.0050698579258976
FPR [0.0625 0.0475]
repeats 1 0.82 0.145
repeats 5 0.646 0.063
repeats 20 0.544 0.045
1 exact label p 0.2 min possible 0.1 exact paired 0.25
2 exact label p 0.25396825396825395 min possible 0.007936507936507936 exact paired 0.0625
3 exact label p 0.2222222222222222 min possible 0.007936507936507936 exact paired 0.0625
===== respload.m
% function r=respload(respfile,[respvarname],[respfiletype],[setnan=0],[psthonly=0])
%
% respfiletype - 0 matlab, 1 ascii
% setnan - set -1's to Nan. (default=0);
% psthonly - return only first column of response (not individual
%            trials... only average across trials). (default=0)
%
[... 384 more lines not kept]
```

**Agent**

The helpers behave correctly on synthetic data. Last check: the claims file against the printed figures and P symbols, which the text extraction garbles.

**Agent calls Bash**

```bash
cd $TMPDIR; ve/bin/pip install -q pymupdf 2>&1 | grep -v notice; ve/bin/python - <<'E'
import fitz
d=fitz.open('paper/10.1126-science.287.5456.1273.pdf')
for i,p in enumerate(d):
    if i<3: p.get_pixmap(dpi=110).save(f's/p{i}.png')
p=d[1]; r=p.rect
for w in p.search_for('Fig. 2.'): print(w)
p.get_pixmap(dpi=220,clip=fitz.Rect(r.width*.3,0,r.width,r.height*.72)).save('s/fig.png')
p=d[0]
for q in ('0.01','0.05'):
    for w in p.search_for(q): print(q,w); 
w=p.search_for('0.05')[0]; p.get_pixmap(dpi=400,clip=fitz.Rect(w.x0-120,w.y0-25,w.x1+60,w.y1+25)).save('s/p05.png')
E
echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/fig.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p05.png"
}
```

Result: no output.

**Agent**

## A. Outcomes

The claims file has 20 claims: the notebook tests 1 and treats 19 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fixation-average-lowers-sparseness | **partially_reproduced** (rests on 4x only) | At 4x (44 neurons), S falls from 72.2 to 45.9% (paper 45 ± 4.5), lower in 44/44, p = 0.001 on both tests (cell 19). At 1x, 2x and 3x (n = 3, 5, 5) the means are 25.7, 46.3 and 65.5% against 23, 34 and 42, all outside tolerance. S is lower in all 13, but no test reaches p < 0.05. **Read literally, the criterion's "partial" level is not met either**, because it needs significance at every size. I do not call it not_reproduced: the paired test cannot reach 0.05 at n = 3 or 5, and all sizes pooled give 57/57 lower, p = 0.001. |
| fig2-mean-sparseness | blocked: data_missing | 3, 5 and 5 neurons at 1x to 3x, against 47, 39 and 30. The 4x mean can be tested and misses 62 ± 6.2 under both readings (72.2 and 69.9%). With 10 or more repeats it is 63.6%. |
| sparseness-increases-with-size, sparseness-saturates, fig2-sshift, fig2-individual-neurons | blocked: data_missing | No neuron has one scan path at two nominal sizes (cell 8). |
| fixation-average-still-increases | blocked: data_missing | See problem 3: the means exist, but they come from different, tiny samples. |
| fig1-example-neuron | blocked: data_missing | The neuron is unnamed, and no neuron has a movie at both 1x and 4x. |
| frames-modulated, suppression-exceeds-excitation, excitation-at-onset | blocked: data_missing | They need the same frames at 1x and 4x. |
| population-kurtosis | blocked: data_missing | Only 3 cells at 1x. The 4x value alone is 11.6 (PSTHs) or 13.1 (trials), against 10.2 ± 1.02. |
| fig3-separation-angle, decorrelation-other-measures, decorrelation-identical-crf-size | blocked: data_missing | No neuron pair at 1x. The 4x angle alone is 74.2° over 195 pairs, just outside 67 ± 6.7. It is 69.5° for cells up to r0170A. |
| gratings-as-sparse-as-movies | blocked: data_missing | Neurons with both gratings and movies: 1 at 1x, 3 at 2x (cell 25). |
| ring-control, free-viewing-matches-movies | blocked: data_missing | No such recordings in the zip. |
| fig4-diverse-ncrf-domains, fig4-example-neurons | blocked: data_missing | No compound-grating recordings. The Figure 4 neurons are also unnamed. |

**Archive check.** I listed the bucket and read the zip's directory remotely.
- The bucket holds one data zip, the readme, a file list and checksums. The zip has only DGrat, Nat and NatRev, plus loader functions and text files.
- No file name points to ring, free-viewing or probe data.
- Files named "4sizes" or "2sizes" have only an `svsizemult1.0` response file, so the other sizes were recorded but not deposited.
- r0081A has clowngrid at 1.00x. Its 3.64x "clowngrid.size80" recording is listed in the summary, but its files are absent (cell 9). This was the closest thing to a 1x/4x pair.
- The blocks hold. Only the 4x halves of fig2-mean-sparseness, population-kurtosis and fig3-separation-angle can be tested, and the notebook already prints them.

## B. Problems

1. **[affects a conclusion] Too little power at 1x to 3x (cells 19–20).**
   - The smallest possible paired p is 0.25 at n = 3 and 0.0625 at n = 5. The notebook prints this limit for the paired test only.
   - The label test's limits are 0.10 at n = 3 and 0.008 at n = 5, so it could have been significant at 2x and 3x. It was not: my exact p values are 0.25 and 0.22.
   - Missing significance here is not evidence against the paper. The conclusion must be limited to 4x.

2. **[affects a conclusion] The 4x agreement depends on the sample (cells 19–21).**
   - The main sample mixes repeated movies with many 25 to 50 s movies shown about once. Note 18 warns that S from single spike trains is biased upward.
   - In my simulation of one fixed firing rate, S was 0.82 with 1 repeat and 0.54 with 20.
   - Frame-based S at 4x (72.2%) misses the paper's 62%, so the drop is 26 points against the paper's 17.
   - Restricted to the paper's 5 to 10 s movies, the 4x fixation mean is 37.3%, outside tolerance. With 10 or more repeats it is 42.4%, inside.
   - Of the 16 readings, 13 are within tolerance at 4x. The three misses are 38.7, 40.4 and 40.5%.
   - The significant decrease at 4x holds in every reading and sample. The match to 45% is less secure.

3. **[affects a conclusion] Uneven treatment of the small samples (cells 0, 19).**
   - fixation-average-lowers-sparseness is judged on the 3, 5 and 5 neurons at 1x to 3x. Claims that use the same neurons are blocked for having too few.
   - fixation-average-still-increases is judged on means alone. Applied literally to the main reading (25.7, 46.3, 65.5, 45.9), it would be "partially reproduced".
   - I agree with blocking it, since the sizes come from different neurons and movies. The notebook should state this and apply the same caution to the 1x to 3x part of the tested claim.

4. **[affects a conclusion] The per-size significance rule is the claims file's choice.** Page 1273 gives one global statement (P < 0.05), and note 14 lists only means. The criterion says this openly. With the pooled test, which the notebook shows as a variant, the significance part is met.

5. **[does not affect a conclusion] Many neurons cannot be from the paper (cells 4, 17).**
   - Cell 4 says up to 52 of the 61 neurons could be here. Cell 17 shows that the 17 cells from r0206B on have files dated October 2000 or later, after acceptance, so the likely limit is 35.
   - These cells are in the main sample. Without them, 4x gives 46.7%, still within tolerance.

6. **[does not affect a conclusion] `latency` always returns a lag.** It has no significance check, and on pure noise it returned lags spread over 1 to 12. The 4x latencies span the whole range (1 to 12), so some are probably noise. The 12-frame limit is a stated assumption that was never varied. The no-delay readings do not depend on it.

7. **[does not affect a conclusion] `nominal_size` bins are wide.** For example, 1.67 counts as 2x, 2.5 as 3x and 5.8 as 4x. The strict 10% variant was run and gives 44.1% at 4x.

8. **[does not affect a conclusion] `same_scan` is not validated.** The 0.8 threshold on 16 central pixels has no check that it groups one scan path stored at different scales. A miss could hide a two-size pair. File names show no such pair with usable data. r0208D has "mountlake" at 2x and 4x, but the 4x file has no spikes.

9. **[does not affect a conclusion] The reading of `svsizemult1.0` is inferred.** The notebook says so. The supporting comparison (difference −1.2 points, n = 10) uses different movies.

**Checked and found correct**
- `sparseness`, `fixations`, `fixation_means`, `latency` (on a real signal) and `kurtosis` gave the right answers on synthetic input. `paired_p` and `label_p` had false-positive rates near 5%.
- Column handling matches the archive's `respload.m`.
- Fixation durations (median 361 ms) fit note 9, and the threshold hardly matters (45.3 to 46.5% at 4x).
- Every number derives from loaded data, all 16 readings were run, and there is no training/test split to leak.
- The exclusion of foreign trials in r0217B is justified by cell 10.

**Claims file against the paper.** I found no misreading. Figure 2's bars give 25, 22 and 33 significant neurons, and the n values in Figures 2 and 3 match.

## C. What I could not check

- **The numbers themselves.** I did not re-run the notebook or download the data, so I rely on its printed outputs.
- **4x with several restrictions at once.** A row for cells up to r0170A, movies of 5 to 10 s and 10 or more repeats, with both frame and fixation S, would show how close the most paper-like sample comes.
- **Which latencies are reliable.** Per-neuron latency scores with a shuffled control would show this.
- **Scan-path grouping.** The full `same_scan` matrix with movie names, or a rescaled-movie test, would confirm that no two-size pair was missed.
- **Which neurons were in the paper, and from which animal.** The files name no animal and give no recording dates, only file dates. No notebook output could settle this.
- **Protocol wording.** `docs/protocol.md` and `docs/archives/` were not among my files. I could not check how the protocol treats a claim that is testable at only one of four sizes, which decides between partially_reproduced and another label in section A.

## End of run

17 turns, 2 minutes, $1.18 at API prices, result: success.
