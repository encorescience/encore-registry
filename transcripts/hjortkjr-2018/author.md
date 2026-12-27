# hjortkjr-2018 · author · run 52065276563

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives; cat docs/protocol.md
```

```
<persisted-output>
Output too large (82.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da3cf66-a752-419a-ab58-1e6ed3809393/tool-results/bdfi6qfzb.txt

Preview (first 2KB):
Sun Dec 27 06:09:24 UTC 2026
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/hjortkjr-2018.yaml; cat docs/archives/zenodo.md; grep -rl "1158410\|hjortkjr" --exclude-dir=.git . | head
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3da3cf66-a752-419a-ab58-1e6ed3809393/tool-results/b83d1hte9.txt

Preview (first 2KB):
# Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
# "Cortical oscillations and entrainment in speech processing during working memory load",
# doi:10.1111/ejn.13855.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
# paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
# 4, Discussion, Limitations, data statement), and its one supplied supplement,
# EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
# responses). The responses describe methods and are cited below as "Response". The text lists
# a second supporting file with no name or description; it was not supplied, and no result or
# method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
# Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
# prediction accuracies, and the noise floor) are not known here.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md; head -c 28000 docs/protocol.md
```

```
819  8295 50016 docs/protocol.md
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
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 docs/protocol.md | head -c 28000
```

```
s, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
   by subject, session and condition, and the ranges and units of every
   variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 docs/protocol.md
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 29000 claims/hjortkjr-2018.yaml
```

**Agent calls Bash**

```bash
tail -c +29001 claims/hjortkjr-2018.yaml; cat docs/archives/zenodo.md; grep -rl "1158410\|hjortkjr" --exclude-dir=.git --exclude-dir=node_modules . | head; ls -la paper
```

```
# Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
# "Cortical oscillations and entrainment in speech processing during working memory load",
# doi:10.1111/ejn.13855.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
# paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
# 4, Discussion, Limitations, data statement), and its one supplied supplement,
# EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
# responses). The responses describe methods and are cited below as "Response". The text lists
# a second supporting file with no name or description; it was not supplied, and no result or
# method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
# Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
# prediction accuracies, and the noise floor) are not known here.
#
# Code read. The Methods link http://www.ine-web.org/software/decoding for the TRF models. That
# address now serves an unrelated site. Its Internet Archive copy of 2018-12-28 is the page of the
# Telluride Decoding Toolbox and points to github.com/Neuromorphs/telluride-decoding-toolbox,
# read at commit 4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f (2017-03-24, the last before the paper).
[... 381 more lines not kept]
```

```
h noise;
      not reproduced otherwise. The group means of the conditions and the effect size are reported
      either way.
  - id: trf-peak-no-nback-effect
    statement: The n-back level changes neither the amplitude nor the latency of the late TRF peak
      significantly.
    source: Results, Influence of WM load on speech envelope entrainment, paragraph 1; Figure 4C
    quote: No significant changes in peak amplitude ... or latency ... were found for the change in
      n-back level
    statistics:
      - about: peak amplitude
        test: repeated measures ANOVA, main effect of n-back
        statistic: F(1, 18) = 0.80
        p: 0.381
        n: 19 subjects
      - about: peak latency
        test: repeated measures ANOVA, main effect of n-back
        statistic: F(1, 18) = 0.84
        p: 0.371
        n: 19 subjects
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/zenodo-1158410.yaml papers/datasets/hjortkjr-2018.yaml; ls papers/author-notes 2>/dev/null | grep hjort; python - <<'E'
import json
t=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,list):
        for x in o: f(x)
    elif isinstance(o,dict):
        if '1158410' in json.dumps(o)[:3000] and ('files' in o): print(json.dumps(o,indent=1)[:9000])
        else:
            for v in o.values():
                if isinstance(v,(list,dict)): f(v)
f(t)
E
curl -s https://zenodo.org/api/records/1158410 | head -c 6000; curl -s "https://zenodo.org/api/records?q=conceptrecid:1158409&all_versions=1" | head -c 1500; nproc; free -g
```

**Agent calls Bash**

```bash
ls -R entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 14000
```

**Agent calls Bash**

```bash
cat README.md | head -150; cat docs/design.md | head -c 12000; ls tools; ls questions | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -c 29000 paper/10.1111-ejn.13855.txt
```

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 285 more lines not kept]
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
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 paper/10.1111-ejn.13855.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/10.1111-ejn.13855.txt | head -c 13000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "pdf|scipy|numpy|mne|h5py|fsspec"; which pdftotext uv; pdftotext -layout paper/*.pdf $TMPDIR/s.txt && wc $TMPDIR/s.txt; grep -n -i -E "ICA|filter|window|reject|bad|lambda|average" $TMPDIR/s.txt | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/requirements.lock.txt | head -20; tail -c 5500 attempts/fouke-2025-01.yaml; ls schemas; ls -d entries/*/ | wc -l; ls tests; sed -n 1,80p tools/entry.py; date -u
```

```
# This file was autogenerated by uv via the following command:
#    uv pip compile --python-version 3.13 requirements.in -o requirements.lock.txt
acres==0.5.0
    # via bidsschematools
aiohappyeyeballs==2.7.1
    # via aiohttp
aiohttp==3.14.5
    # via nwbinspector
aiosignal==1.4.0
    # via aiohttp
annotated-types==0.8.0
    # via pydantic
arrow==1.4.0
    # via isoduration
attrs==26.1.0
    # via
    #   aiohttp
    #   jsonschema
    #   referencing
bids-validator-deno==3.0.2
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q v --python 3.12; uv pip install -q --python v/bin/python numpy scipy h5py fsspec aiohttp requests mne pandas matplotlib scikit-learn python-picard threadpoolctl joblib nbformat pyyaml jsonschema 2>&1 | tail -3
cat > ls.py <<'E'
import fsspec, zipfile, time
u="https://zenodo.org/api/records/1158410/files/DATA.zip/content"
f=fsspec.open(u,block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size,i.compress_size,i.compress_type,i.header_offset)
t=time.time()
for i in z.infolist():
    if i.filename.endswith('.mat') and 'MACOSX' not in i.filename:
        print(z.open(i).read(128)); print(z.open(i).read(8)); break
print(time.time()-t)
E
v/bin/python -I ls.py
```

```
data_03.mat 146569012 146360885 8 0
data_17.mat 147110156 146900548 8 146360958
data_16.mat 146863458 146665143 8 293261579
data_02.mat 147149661 146940110 8 439926795
data_14.mat 148870067 148663482 8 586866978
data_01.mat 148557216 148348143 8 735530533
data_15.mat 148061115 147851844 8 883878749
data_11.mat 147716952 147512566 8 1031730666
data_05.mat 147124906 146915354 8 1179243305
data_04.mat 147519296 147309839 8 1326158732
data_10.mat 147177385 146974431 8 1473468644
data_06.mat 147440412 147230923 8 1620443148
data_12.mat 146417373 146210717 8 1767674144
data_13.mat 147843846 147642882 8 1913884934
data_07.mat 147817029 147617723 8 2061527889
data_22.mat 146989517 146785492 8 2209145685
data_09.mat 143716297 143512010 8 2355931250
data_21.mat 148199557 147993895 8 2499443333
data_20.mat 145994494 145790217 8 2647437301
data_08.mat 146988295 146786581 8 2793227591
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q --python v/bin/python pypdf; v/bin/python -I -c "
import pypdf,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
print(len(r.pages)); open('s.txt','w').write('\n'.join(p.extract_text() for p in r.pages))"
wc s.txt; grep -n -i -E "ICA\b|filter|window|reject|bad |lambda|averag|electrod|excluded|permut|normaliz" s.txt | cut -c1-260
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > insp.py <<'E'
import fsspec, zipfile, time, io, resource, sys
import numpy as np, scipy.io as sio
u="https://zenodo.org/api/records/1158410/files/DATA.zip/content"
f=fsspec.open(u,block_size=2**20).open()
z=zipfile.ZipFile(f)
for n in sys.argv[1:]:
    t=time.time(); b=z.read(n); t1=time.time()
    m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    print(n,'dl',t1-t,'parse',time.time()-t1,[k for k in m])
    k=[k for k in m if k[0]!='_'][0]; d=m[k]
    print(d._fieldnames)
    for q in d._fieldnames:
        v=getattr(d,q); print(q,type(v),getattr(v,'shape',v),getattr(v,'dtype',''))
        if hasattr(v,'_fieldnames'): print('   ',v._fieldnames)
    print(list(d.label)); print(d.trialinfo)
    X=d.trial; print(X[0].shape,{x.shape for x in X},{(x[0],x[-1],len(x)) for x in d.time})
    a=np.concatenate(list(X),1); 
    print('sd',np.round(a.std(1),1)); print('mean',np.round(a.mean(1),1)); print('env',a[69].min(),a[69].max())
    tm=d.time[0]; e=np.stack([x[69] for x in X]); print('env by t',[(round(tm[i],2),round(e[:,i:i+64].mean(),4)) for i in range(0,1300,64)]); print('tail',e[:,-300:].mean(1)[:6])
    print('avg64 check', np.abs(a[:64].mean(0)).max(), np.abs((a[64]+a[65])/2).max())
    s=np.linalg.svd(np.cov(a[:64]),compute_uv=0); print('eig tail',s[:3],s[-12:])
    if hasattr(d,'cfg'): 
        def w(o,p,dep=0):
            for q in getattr(o,'_fieldnames',[]):
                v=getattr(o,q)
                if hasattr(v,'_fieldnames'):
                    if dep<6: w(v,p+'.'+q,dep+1)
                else: print(p+'.'+q, str(v)[:150].replace('\n',' '))
        w(d.cfg,'cfg')
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python -I insp.py data_01.mat
```

```
Exit code 1
data_01.mat dl 45.167359828948975 parse 0.6294863224029541 ['__header__', '__version__', '__globals__', 'data']
['trial', 'trialinfo', 'time', 'label', 'fsample']
trial <class 'numpy.ndarray'> (40,) object
trialinfo <class 'numpy.ndarray'> (40,) uint8
time <class 'numpy.ndarray'> (40,) object
label <class 'numpy.ndarray'> (70,) object
fsample <class 'int'> 128 
['Fp1', 'AF7', 'AF3', 'F1', 'F3', 'F5', 'F7', 'FT7', 'FC5', 'FC3', 'FC1', 'C1', 'C3', 'C5', 'T7', 'TP7', 'CP5', 'CP3', 'CP1', 'P1', 'P3', 'P5', 'P7', 'P9', 'PO7', 'PO3', 'O1', 'Iz', 'Oz', 'POz', 'Pz', 'CPz', 'Fpz', 'Fp2', 'AF8', 'AF4', 'AFz', 'Fz', 'F2', 'F4', 'F6', 'F8', 'FT8', 'FC6', 'FC4', 'FC2', 'FCz', 'Cz', 'C2', 'C4', 'C6', 'T8', 'TP8', 'CP6', 'CP4', 'CP2', 'P2', 'P4', 'P6', 'P8', 'P10', 'PO8', 'PO4', 'O2', 'L_mastoid', 'R_mastoid', 'HEOG', 'VLEOG', 'VREOG', 'Audio_env']
[4 3 1 2 1 4 2 3 2 4 1 3 1 2 4 3 1 4 3 2 2 4 3 1 4 3 1 2 4 1 2 3 3 4 2 1 1
 3 4 2]
(70, 7442) {(70, 6727), (70, 6193), (70, 6797), (70, 7303), (70, 7190), (70, 7071), (70, 7251), (70, 7263), (70, 7403), (70, 6988), (70, 6878), (70, 6704), (70, 6649), (70, 7442), (70, 6905), (70, 6679), (70, 6685), (70, 6874), (70, 6099), (70, 7243)} {(np.float64(-2.0), np.float64(55.046875), 7303), (np.float64(-2.0), np.float64(56.1328125), 7442), (np.float64(-2.0), np.float64(51.9375), 6905), (np.float64(-2.0), np.float64(54.734375), 7263), (np.float64(-2.0), np.float64(54.578125), 7243), (np.float64(-2.0), np.float64(54.640625), 7251), (np.float64(-2.0), np.float64(46.375), 6193), (np.float64(-2.0), np.float64(52.5859375), 6988), (np.float64(-2.0), np.float64(50.3671875), 6704), (np.float64(-2.0), np.float64(51.09375), 6797), (np.float64(-2.0), np.float64(50.21875), 6685), (np.float64(-2.0), np.float64(55.828125), 7403), (np.float64(-2.0), np.float64(51.7265625), 6878), (np.float64(-2.0), np.float64(51.6953125), 6874), (np.float64(-2.0), np.float64(53.234375), 7071), (np.float64(-2.0), np.float64(45.640625), 6099), (np.float64(-2.0), np.fl
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dev; cat > fetch.py <<'E'
import fsspec, zipfile, time, io, sys, os, zlib, struct
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, scipy.io as sio
from scipy.signal import firwin, fftconvolve
from concurrent.futures import ThreadPoolExecutor
u="https://zenodo.org/api/records/1158410/files/DATA.zip/content"
fs=fsspec.filesystem('https')
f=fs.open(u,block_size=2**20); z=zipfile.ZipFile(f)
infos=sorted(z.infolist(),key=lambda i:i.header_offset)
size=3233215648
ends=[i.header_offset for i in infos[1:]]+[size]
h=firwin(845,0.5,pass_zero=False,fs=128)
def get(k):
    i=infos[k]; t=time.time()
    raw=fs.cat_file(u,start=i.header_offset,end=ends[k])
    t1=time.time()
    n,e=struct.unpack('<HH',raw[26:30]); 
    b=zlib.decompressobj(-15).decompress(raw[30+n+e:]); assert zlib.crc32(b)==i.CRC; del raw
    d=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)['data']; del b
    X=[np.asarray(x) for x in d.trial]
    out={}
    r=np.array([[x[:64].std(), np.abs(x[:64]).max()] for x in X])
    s=i.filename[5:7]
    env=np.array([np.r_[x[69],np.full(7600-x.shape[1],np.nan)] for x in X],'f4')
    hp=[]
    for x in X:
        y=x[:69]; y=y-y.mean(1,keepdims=True)
        # odd reflection
        p=422; yy=np.concatenate([2*y[:,:1]-y[:,p:0:-1],y,2*y[:,-1:]-y[:,-2:-p-2:-1]],1)
        hp.append(fftconvolve(yy,h[None],mode='valid',axes=1)[:,:47*128].astype('f4'))
    hp=np.stack(hp)
    np.savez(f'dev/s{s}.npz',hp=hp,env=env,ti=d.trialinfo,lab=np.array(list(d.label),str),n=[x.shape[1] for x in X],t0=[t[0] for t in d.time])
    return s,round(t1-t,1),round(time.time()-t1,1),[x.shape for x in X][:2],sorted({x.shape[0] for x in X}),np.bincount(d.trialinfo),len(X),{t[0] for t in d.time},d.fsample,hp.shape
t=time.time()
ks=range(len(infos)) if len(sys.argv)<2 else range(*map(int,sys.argv[1:]))
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(get,ks): print(*r,flush=True)
print(time.time()-t)
E
v/bin/python -I fetch.py; date -u; ls -la dev | head -3
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 310,345p s.txt; sed -n 405,435p s.txt; sed -n 640,760p s.txt; sed -n 805,830p s.txt; sed -n 885,900p s.txt
```

```
03 126.1 1.3 [(70, 6797), (70, 6193)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
17 118.3 1.3 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
16 76.7 1.3 [(70, 6727), (70, 6679)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
02 47.2 1.2 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
14 30.8 1.2 [(70, 7442), (70, 7403)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
01 23.3 1.3 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
15 21.4 1.1 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
11 28.0 1.2 [(70, 6099), (70, 6099)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
05 29.8 1.1 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
04 42.2 1.2 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
10 48.4 1.1 [(70, 7263), (70, 7251)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
06 32.9 1.2 [(70, 7442), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
12 24.3 1.2 [(70, 7251), (70, 7251)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
13 27.1 1.2 [(70, 6099), (70, 7071)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
07 40.5 1.2 [(70, 6704), (70, 6988)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
22 33.4 1.2 [(70, 6685), (70, 6685)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
09 29.0 1.2 [(70, 7243), (70, 6685)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
21 32.1 1.1 [(70, 6649), (70, 6874)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
20 33.6 1.2 [(70, 6685), (70, 6685)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016)
08 49.5 1.1 [(70, 7303), (70, 6905)] [70] [ 0 10 10 10 10] 40 {np.float64(-2.0)} 128 (40, 69, 6016
[... 8 more lines not kept]
```

```
represent an unknown physiological effect. Following the reviewer’s comment, we have examined the 
correlation between the EEG trace in alpha and theta power and the pupil dilations, but this did not reveal 
any significant relationship. It is still possible that a more thorough analysis of the relation between the EEG 
and pupil data could be interesting, but we think that this would be outside the scope the current paper. 
 
4. Regarding the ICA artefact rejection procedure: It would be good to state what kind of components 
were removed, how many of each kind, and based on which criteria those components were selected. 
 
We have now inserted this information in the paper (P10, L287-292). ICA components were rejected based 
on three categories of artefactual content: EOG artefacts, muscle artefacts, and cardiac-related artefacts. On 
average, 4.2 +/- 1.7 components were rejected from each subject (range 2-7), comparable with previous 
literature. Of the rejected components, 2.4+/- 1.3 components were attributed to EOG artefacts, as they 
were highly correlated with the EOG electrodes with strong weights at frontal scalp regions. The remaining 
1.8 +/- 1.4 components were attributed to either muscle or cardiac-related artefacts.  
 
5. P11 “Theta power was defined relative to the IAF as the frequency range from IAF/2 to IAF/2+2 
Hz.” Why? Please explain and provide reference for this procedure.  
 
Concerns regarding the definition and use of IAF were also raised by Reviewer 3. We have now changed the 
analysis to rely on fixed frequency bands instead. 
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > qc.py <<'E'
import numpy as np
from joblib import Parallel,delayed
def q(s):
    d=np.load(f'dev/s{s:02d}.npz'); hp=d['hp'];env=d['env'];ti=d['ti'];n=d['n'];lab=d['lab']
    m=hp[:,64:66]; rm=hp[:,:64]-m.mean(1,keepdims=True)
    L=np.median(rm.std(2),0); 
    ms=np.round(np.median(m.std(2),0),0); mdiff=np.median((m[:,0]-m[:,1]).std(1))
    # avg ref sd for channel badness
    ar=hp[:,:64]-np.median(hp[:,:64],1,keepdims=True); A=np.median(ar.std(2),0)
    lz=np.log(A); lz=(lz-np.median(lz))/(1.4826*np.median(abs(lz-np.median(lz))))
    e=env[:,:5500]; 
    on=[int(np.argmax(x>0.02))/128-2 for x in np.nan_to_num(env)]
    sz=np.median(rm.std(2),1)
    print(s,'mast sd',ms,'mdiff',round(float(mdiff),1),'scalp med',round(float(np.median(L)),1),'EOG',np.round(np.median(hp[:,66:].std(2),0)),'bad',[(lab[i],round(float(lz[i]),1)) for i in np.where(abs(lz)>3)[0]],'flat',int((A<.5).sum()),'maxtrialsd',np.round(np.sort(sz)[-3:]),'env on',min(on),max(on))
    return env,ti,n,hp[:,28,:2000],lab
R=Parallel(4)(delayed(q)(s) for s in range(1,23))
import hashlib
ids={}
for s,(env,ti,n,_,lab) in enumerate(R,1):
    k=[hashlib.md5(np.round(np.nan_to_num(e),4).tobytes()).hexdigest()[:6] for e in env]
    for a,c,nn in zip(k,ti,n): ids.setdefault((nn,a),[]).append((s,int(c)))
print(len(ids)); 
from collections import Counter
for k,v in ids.items(): print(k,len(v),dict(Counter(c for s,c in v)), 'maxper subj',max(Counter(s for s,c in v).values()), 'missing',set(range(1,23))-{s for s,c in v})
print(len({tuple(r[4]) for r in R}))
P=np.stack([r[3].reshape(-1) for r in R]); C=np.corrcoef(P)-np.eye(22); print('max subj corr',np.abs(C).max())
# duplicate trials
Q=np.concatenate([r[3] for r in R]); C=np.corrcoef(Q)-np.eye(len(Q)); print('max trial corr',C.max())
E
time v/bin/python qc.py
```

```
20
(np.int64(7442), '43ec5a') 44 {4: 22, 3: 22} maxper subj 2 missing set()
(np.int64(6988), '1be369') 44 {3: 22, 4: 22} maxper subj 2 missing set()
(np.int64(7263), '8d9f62') 44 {1: 22, 2: 22} maxper subj 2 missing set()
(np.int64(6099), '064d7f') 44 {2: 22, 1: 22} maxper subj 2 missing set()
(np.int64(6679), '89fd35') 44 {1: 22, 2: 22} maxper subj 2 missing set()
(np.int64(7303), '748c2e') 44 {4: 22, 3: 22} maxper subj 2 missing set()
(np.int64(6685), 'e39535') 44 {2: 22, 1: 22} maxper subj 2 missing set()
(np.int64(6193), 'e5930b') 44 {2: 22, 1: 22} maxper subj 2 missing set()
(np.int64(6727), '05b9b9') 44 {4: 22, 3: 22} maxper subj 2 missing set()
(np.int64(6797), '5a7d5d') 44 {3: 22, 4: 22} maxper subj 2 missing set()
(np.int64(6874), 'd32d00') 44 {1: 22, 2: 22} maxper subj 2 missing set()
(np.int64(7071), '3e6a5e') 44 {4: 22, 3: 22} maxper subj 2 missing set()
(np.int64(7251), '50229a') 44 {3: 22, 4: 22} maxper subj 2 missing set()
(np.int64(6649), '298bdf') 44 {4: 22, 3: 22} maxper subj 2 missing set()
(np.int64(6905), '87c752') 44 {2: 22, 1: 22} maxper subj 2 missing set()
(np.int64(6878), '1dd3f3') 44 {2: 22, 1: 22} maxper subj 2 missing set()
(np.int64(7243), '521fd4') 44 {4: 22, 3: 22} maxper subj 2 missing set()
(np.int64(7403), '3038bb') 44 {1: 22, 2: 22} maxper subj 2 missing set()
(np.int64(7190), '81c230') 44 {4: 22, 3: 22} maxper subj 2 missing set()
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > qc2.py <<'E'
import numpy as np
from joblib import Parallel,delayed
from scipy.signal import firwin,fftconvolve
h=firwin(423,[1,13],pass_zero=False,fs=128)
def q(s):
    d=np.load(f'dev/s{s:02d}.npz'); lab=list(d['lab']); hp=d['hp']; m=hp[:,64:66].mean(1)
    ix=[lab.index(c) for c in ['FC3','FC1','FC2','FC4','F1','F2']]
    x=np.median(hp[:,ix],1)-m; x=fftconvolve(x,h[None],mode='same',axes=1)
    ti=d['ti']
    # ERP
    erp=np.array([np.median(x[ti==c],0)[:640] for c in (1,2,3,4)])
    env=np.nan_to_num(d['env'][:,:6016]); n=d['n']
    # xcorr over lag, matching vs shuffled
    a=192+256; b=6016-300
    lags=range(-128,129,4); cc=[]
    for L in lags:
        cc.append(np.mean([np.corrcoef(env[i,a:b],x[i,a+L:b+L])[0,1] for i in range(40) ]))
    return erp,cc,[(int(np.where(e>0.02)[0][-1]),int(k)) for e,k in zip(env,n)] if s==1 else None
R=Parallel(4)(delayed(q)(s) for s in range(1,23))
erp=np.mean([r[0] for r in R],0)
t=np.arange(640)/128-2
for lo,nm in((-0.1,'noise on'),(1.4,'speech on')):
    print(nm); 
    for k in range(int((lo+2)*128),int((lo+2.5)*128),3): print(round(t[k],3),np.round(erp[:,k],2))
cc=np.array([r[1] for r in R]); print([(round(l/128*1000),round(c,3)) for l,c in zip(range(-128,129,4),cc.mean(0))])
lag=np.arange(-128,129,4); w=(lag>=0)&(lag<=52); print('per subj peak lag ms',[round(1000*lag[np.argmax(c)]/128) for c in cc])
D=[np.load(f'dev/s{s:02d}.npz') for s in range(1,23)]
e=D[0]['env'][np.argsort(D[0]['n'])]; n=np.sort(D[0]['n'])
print([(int(k),round((k-1)/128-2-1.508,2),round((np.where(x[:k]>.02)[0][-1])/128-2-1.508,2)) for x,k in zip(e,n)][::2])
print('gap env pre', np.nanmax(np.abs(D[0]['env'][:,:448]),1)[:5], 'nan',np.isnan(D[0]['env'][0,:n.min()]).sum())
Q=np.concatenate([d['hp'][:,28,:2000] for d in D]); C=np.triu(np.corrcoef(Q),1)
for k in np.argsort(-C.ravel())[:6]: i,j=divmod(k,len(Q)); print(i//40+1,i%40,j//40+1,j%40,round(C[i,j],3), Q[i].std(),Q[j].std())
E
time v/bin/python qc2.py
```

```
noise on
-0.102 [-0.03 -1.56 -2.31 -0.97]
-0.078 [-1.25 -2.   -2.44 -1.5 ]
-0.055 [-0.95 -1.58 -1.66 -1.78]
-0.031 [-1.08 -2.03 -1.12 -2.9 ]
-0.008 [-0.99 -2.32 -1.31 -2.96]
0.016 [-1.66 -2.33 -1.69 -2.52]
0.039 [-2.93 -2.07 -1.77 -2.03]
0.062 [-3.11 -1.76 -1.79 -1.49]
0.086 [-2.93 -1.75 -2.42 -2.22]
0.109 [-3.56 -3.97 -4.74 -6.68]
0.133 [-5.67 -5.53 -6.05 -8.9 ]
0.156 [-7.35 -5.37 -4.09 -4.05]
0.18 [-3.14 -1.24  2.69  3.02]
0.203 [3.37 4.53 9.16 9.14]
0.227 [ 7.88  7.92 12.27 10.9 ]
0.25 [ 8.07  9.28 10.45  9.17]
0.273 [7.45 7.57 6.35 5.12]
0.297 [5.21 4.57 2.83 0.96]
0.32 [2.94 2.66 0.77 0.57]
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ica.py <<'E'
import os; os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,time,mne,sys
from joblib import Parallel,delayed
from scipy.signal import firwin,fftconvolve,welch
from picard import picard
mne.set_log_level('ERROR')
mt=mne.channels.make_standard_montage('biosemi64'); P=mt.get_positions()['ch_pos']
def bp(x,lo,hi,n=423):
    h=firwin(n,[lo,hi] if hi else lo,pass_zero=False,fs=128); p=n//2
    y=np.concatenate([2*x[...,:1]-x[...,p:0:-1],x,2*x[...,-1:]-x[...,-2:-p-2:-1]],-1)
    return fftconvolve(y,h.reshape((1,)*(x.ndim-1)+(-1,)),mode='valid',axes=-1)
def q(s):
    d=np.load(f'dev/s{s:02d}.npz'); lab=list(d['lab'])[:64]; hp=d['hp']
    pos=np.array([P[c] for c in lab]); D=np.linalg.norm(pos[:,None]-pos[None],axis=2)*1000
    nb=(D<40)&(D>0)
    x=hp[:,:69]; e=x[:,:64]; med=np.median(e,1,keepdims=True)
    y=bp(x[:,:66]-med,1,45,129)  # median ref
    hf=bp(x[:,:66]-med,30,55,129)
    a=np.median(y.std(2),0); b=np.median(hf.std(2),0)
    def rz(v): l=np.log(v[:64]); m=np.median(l); k=1.4826*np.median(abs(l-m)); return (np.log(v)-m)/k
    za,zb=rz(a),rz(b)
    C=np.median([np.corrcoef(t[:64]) for t in y],0)
    nc=np.array([np.max(C[i][nb[i]]) for i in range(64)])
    bad=np.where((za[:64]>4)|(zb[:64]>5)|(nc<.4))[0]
    out=f"{s} nb {nb.sum(1).mean():.2f} mast z {np.round(za[64:],1)} {np.round(zb[64:],1)} bad: "+' '.join(f'{lab[i]}({za[i]:.1f},{zb[i]:.1f},{nc[i]:.2f})' for i in np.where((za[:64]>3)|(zb[:64]>3.5)|(nc<.6))[0])+f' | n={len(bad)}'
    good=[i for i in range(64) if i not in bad]
    r=e-x[:,64:66].mean(1,keepdims=True)
    for i in bad: 
        g=[j for j in good if nb[i,j]]; r[:,i]=r[:,g].mean(1)
    eog=x[:,66:69]-0
    r1=bp(r,1,None,423) ; e1=bp(np.stack([eog[:,0],eog[:,1],eog[:,2]],1),1,None,423)
    X=r1.transpose(1,0,2).reshape(64,-1); X=X-X.mean(1,keepdims=True)
    k=len(good); U,S,_=np.linalg.svd(np.cov(X)); W0=(U[:,:k]/np.sqrt(S[:k])).T
    Z=W0@X[:,::2]
    t=time.time(); _,W,Y,nit=picard(Z,ortho=False,extended=False,whiten=False,centering=False,max_iter=300,tol=1e-5,random_state=s,return_n_iter=True) 
    out+=f' ica {time.time()-t:.0f}s it {nit}'
    W=W@W0; A=U[:,:k]@np.diag(np.sqrt(S[:k]))@np.linalg.inv(W@(U[:,:k]*np.sqrt(S[:k])))
    np.savez(f'dev/ica{s:02d}.npz',W=W,A=A,bad=bad,D=D)
    src=W@X; E=e1.transpose(1,0,2).reshape(3,-1)
    cc=np.abs(np.corrcoef(np.r_[src,E]))[:k,k:]
    out+=' eogr '+str([(int(i),*np.round(cc[i],2)) for i in np.argsort(-cc.max(1))[:7]])
    f,p=welch(src,128,nperseg=256); mu=p[:,(f>=20)&(f<=60)].mean(1)/p[:,(f>=2)&(f<20)].mean(1); 
    out+=' musc '+str(np.round(np.sort(mu)[::-1][:8],2))
    return out
ss=list(map(int,sys.argv[1:])) or range(1,23)
t=time.time()
for o in Parallel(4,return_as='generator')(delayed(q)(s) for s in ss): print(o,flush=True)
print(time.time()-t)
E
timeout 300 v/bin/python ica.py 1 8 14 21
```

```
1 nb 3.84 mast z [0.7 1. ] [1.1 1.2] bad: POz(0.2,8.7,0.92) P2(-0.1,7.9,0.93) | n=2 ica 37s it 140 eogr [(60, np.float64(0.11), np.float64(0.95), np.float64(0.93)), (36, np.float64(0.84), np.float64(0.1), np.float64(0.12)), (27, np.float64(0.09), np.float64(0.01), np.float64(0.01)), (59, np.float64(0.09), np.float64(0.03), np.float64(0.01)), (4, np.float64(0.06), np.float64(0.07), np.float64(0.05)), (17, np.float64(0.05), np.float64(0.0), np.float64(0.0)), (43, np.float64(0.05), np.float64(0.02), np.float64(0.02))] musc [3.52 2.57 2.31 1.82 1.77 1.45 1.36 1.28]
8 nb 3.84 mast z [0.4 0.4] [0.6 0.5] bad: P9(0.1,0.2,0.57) P2(1.4,7.8,1.00) PO4(1.4,7.8,1.00) O2(1.4,7.8,1.00) | n=3 ica 46s it 203 eogr [(59, np.float64(0.49), np.float64(0.07), np.float64(0.02)), (0, np.float64(0.18), np.float64(0.45), np.float64(0.41)), (24, np.float64(0.04), np.float64(0.21), np.float64(0.1)), (30, np.float64(0.03), np.float64(0.07), np.float64(0.2)), (3, np.float64(0.15), np.float64(0.04), np.float64(0.06)), (46, np.float64(0.14), np.float64(0.13), np.float64(0.08)), (21, np.float64(0.0), np.float64(0.07), np.float64(0.13))] musc [2.68 2.56 1.62 1.54 1.39 1.32 1.26 1.17]
14 nb 3.84 mast z [1.3 1.4] [1.1 1.2] bad: TP7(7.5,15.3,0.01) P3(11.9,19.9,-0.00) P9(9.6,12.9,-0.04) Iz(10.1,17.8,0.00) T8(1.9,2.0,0.34) TP8(7.2,15.3,0.04) P2(6.8,15.1,0.09) PO8(1.3,5.4,0.84) | n=8 ica 26s it 99 eogr [(47, np.float64(0.35), np.float64(0.91), np.float64(0.88)), (3, np.float64(0.41), np.float64(0.01), np.float64(0.02)), (41, np.float64(0.19), np.float64(0.02), np.float64(0.01)), (2, np.float64(0.13), np.float64(0.07), np.float64(0.06)), (40, np.float64(0.11), np.float64(0.0), np.float64(0.01)), (31, np.float64(0.1), np.float64(0.01), np.float64(0.01)), (19, np.float64(0.1), np.float64(0.02), np.float64(0.01))] musc [2.74 1.91 1.32 1.   0.87 0.83 0.81 0.67]
21 nb 3.84 mast z [0.4 0.4] [0.6 0.3] bad:  | n=0 ica 41s it 168 eogr [(9, np.float64(0.2), np.float64(0.9), np.float64(0.91)), (46, np.float64(0.71), n
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import mne,numpy as np
P=mne.channels.make_standard_montage('biosemi64').get_positions()['ch_pos']; p=np.array(list(P.values()));print(np.linalg.norm(p,axis=1)[:4])
for r in range(70,96,1):
    q=p/np.linalg.norm(p,axis=1,keepdims=True)*r; D=np.linalg.norm(q[:,None]-q[None],axis=2); print(r,((D<40)&(D>0)).sum(1).mean(),end='; ')
E
sed -i "s/D=np.linalg.norm(pos\[:,None\]-pos\[None\],axis=2)\*1000/pos=pos\/np.linalg.norm(pos,axis=1,keepdims=True)*RAD; D=np.linalg.norm(pos[:,None]-pos[None],axis=2)/; s/random_state=s,/w_init=np.eye(k),/; s/^mt=/RAD=RADV\nmt=/" ica.py; grep -n RAD ica.py
```

```
[0.095 0.095 0.095 0.095]
70 6.53125; 71 6.53125; 72 6.53125; 73 6.15625; 74 6.03125; 75 5.90625; 76 5.53125; 77 5.28125; 78 5.15625; 79 5.03125; 80 4.78125; 81 4.46875; 82 4.21875; 83 4.21875; 84 4.21875; 85 4.09375; 86 4.09375; 87 3.96875; 88 3.96875; 89 3.96875; 90 3.96875; 91 3.96875; 92 3.96875; 93 3.84375; 94 3.84375; 95 3.84375; 7:RAD=RADV
15:    pos=np.array([P[c] for c in lab]); pos=pos/np.linalg.norm(pos,axis=1,keepdims=True)*RAD; D=np.linalg.norm(pos[:,None]-pos[None],axis=2)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/^RAD=RADV/RAD=95/' ica.py; sed -i "s/^    np.savez(f'dev\/ica.*$/    ICA_SAVE/" ica.py; python - <<'E'
s=open('ica.py').read().replace("    ICA_SAVE\n","")
s=s.replace("    out+=' musc '","    ku=((src-src.mean(1,keepdims=True))**4).mean(1)/src.var(1)**2\n    fr=np.abs(A[[lab.index(c) for c in ['Fp1','Fpz','Fp2','AF7','AF8','AF3','AF4']]]).mean(0)/np.abs(A).mean(0)\n    np.savez(f'dev/ica{s:02d}.npz',W=W,A=A,bad=bad,cc=cc,mu=mu,ku=ku,fr=fr,p=p,f=f)\n    out+=' musc '")
s=s.replace("g=[j for j in good if nb[i,j]]; ","g=[j for j in good if nb[i,j]] or sorted(good,key=lambda j:D[i,j])[:4]; ")
s=s.replace("print(o,flush=True)","print(o.split(' eogr')[0],flush=True)")
open('ica.py','w').write(s)
E
time timeout 600 v/bin/python ica.py
```

```
1 nb 3.84 mast z [0.7 1. ] [1.1 1.2] bad: POz(0.2,8.7,0.92) P2(-0.1,7.9,0.93) | n=2 ica 43s it 170
2 nb 3.84 mast z [0.8 1.4] [0.9 1.6] bad: TP7(2.4,2.7,0.60) POz(0.6,7.1,0.99) Pz(0.5,6.9,0.99) Fp2(14.9,15.1,0.03) T8(1.0,1.6,0.55) P2(0.6,7.1,0.99) | n=4 ica 60s it 221
3 nb 3.84 mast z [1.1 1.2] [1. 1.] bad: P1(0.3,3.7,0.76) P2(0.1,3.7,0.88) | n=0 ica 27s it 100
4 nb 3.84 mast z [1.2 1.7] [1.6 2. ] bad: Pz(0.5,7.4,0.99) P2(0.3,6.4,0.99) | n=2 ica 27s it 95
5 nb 3.84 mast z [1.1 1.1] [1.1 1.2] bad: P9(0.7,0.9,0.39) Iz(1.4,1.3,0.52) P2(3.8,9.5,0.14) P10(0.6,0.6,0.47) | n=2 ica 63s it 226
6 nb 3.84 mast z [0.7 0.9] [0.9 0.9] bad: F6(0.9,2.7,0.52) FC6(3.5,10.1,0.28) C4(-0.7,0.5,0.56) C6(-0.0,3.3,0.51) P2(4.1,10.9,0.17) | n=2 ica 86s it 289
7 nb 3.84 mast z [1.2 0.8] [1.1 1.2] bad: O1(0.1,3.9,0.83) POz(1.0,8.3,1.00) P2(1.1,8.4,1.00) P4(1.0,8.3,1.00) PO4(1.1,8.3,1.00) O2(1.1,8.3,1.00) | n=5 ica 36s it 136
8 nb 3.84 mast z [0.4 0.4] [0.6 0.5] bad: P9(0.1,0.2,0.57) P2(1.4,7.8,1.00) PO4(1.4,7.8,1.00) O2(1.4,7.8,1.00) | n=3 ica 41s it 148
9 nb 3.84 mast z [1.8 2.7] [0.9 1. ] bad: Iz(4.2,5.3,0.60) P2(0.3,3.6,0.99) | n=1 ica 49s it 176
10 nb 3.84 mast z [1.1 0.7] [1.4 1.2] bad: O1(3.2,0.2,0.89) Fz(-0.2,5.1,0.92) P2(1.4,11.8,0.85) | n=2 ica 38s it 127
11 nb 3.84 mast z [2.4 2. ] [2.4 1.6] bad: FC3(2.9,5.0,0.36) P9(1.0,1.6,0.52) P2(3.9,17.0,0.59) | n=2 ica 47s it 182
12 nb 3.84 mast z [1.  0.7] [2.  1.7] bad: T7(1.5,4.9,0.58) TP7(2.0,11.7,0.46) FT8(4.2,17.0,0.54) FC6(9.2,23.2,0.54) T8(6.7,20.1,0.47) P6(4.5,18.2,0.55) PO8(2.1,13.5,0.55) | n=6 ica 51s it 220
13 nb 3.84 mast z [2.2 2.6] [0.3 0.2] bad: AF7(3.9,2.0,0.69) F3(1.9,4.6,0.70) F5(2.9,1.8,0.57) P9(0.7,0.1,0.37) Iz(2.9,0.2,0.50) CP2(0.5,4.4,0.77) P2(0.7,4.5,0.79) | n=1 ica 56s it 201
14 nb 3.84 mast z [1.3 1.4] [1.1 1.2] bad: TP7(7.5,15.3,0.01) P3(11.9,19.9,-0.00) P9(9.6,12.9,-0.04) Iz(10.1,17.8,0.00) T8(1.9,2.0,0.34) TP8(7.2,15.3,0.04) P2(6.8,15.1,0.09) PO8(1.3,5.4,0.84) | n=8 ica 29s it 121
15 nb 3.84 mast z [0.9 0.9] [0.8 0
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > comp.py <<'E'
import numpy as np
T=[]
for s in range(1,23):
    d=np.load(f'dev/ica{s:02d}.npz'); cc=d['cc'].max(1); mu=d['mu']; k=len(mu)
    o=np.argsort(-cc)[:5]; m=np.argsort(-mu)[:8]
    print(s,k,'eog',[(int(i),round(float(cc[i]),2),round(float(d['fr'][i]),1)) for i in o],'mu',np.round(mu[m],2))
    T.append((cc,mu))
for ct in (.4,.5,.6):
  for mt in (1,1.5,2,2.5):
    e=[int((c>ct).sum()) for c,m in T]; mm=[int(((m>mt)&(c<=ct)).sum()) for c,m in T]; t=np.add(e,mm)
    print(ct,mt,'eog %.1f±%.1f mus %.1f±%.1f tot %.1f±%.1f'%(np.mean(e),np.std(e),np.mean(mm),np.std(mm),t.mean(),t.std()),t.min(),t.max())
E
v/bin/python comp.py
```

```
1 62 eog [(0, 0.95, 2.9), (4, 0.84, 1.8), (28, 0.1, 0.9), (11, 0.08, 1.5), (5, 0.07, 2.5)] mu [3.5  2.57 2.31 1.82 1.77 1.45 1.36 1.28]
2 60 eog [(1, 0.86, 3.0), (12, 0.23, 0.4), (32, 0.19, 1.3), (50, 0.19, 1.3), (8, 0.17, 0.8)] mu [2.08 1.74 1.59 1.53 1.29 1.24 1.14 0.96]
3 64 eog [(4, 0.63, 2.8), (6, 0.52, 0.5), (5, 0.27, 0.6), (0, 0.13, 1.0), (57, 0.1, 0.7)] mu [6.41 2.52 1.96 1.28 1.25 1.09 1.09 1.07]
4 62 eog [(3, 0.79, 2.6), (16, 0.27, 1.1), (4, 0.13, 1.3), (0, 0.11, 1.7), (2, 0.11, 0.7)] mu [3.4  2.84 2.52 2.44 2.03 2.03 1.83 1.55]
5 62 eog [(3, 0.98, 2.7), (4, 0.62, 1.8), (11, 0.1, 0.8), (12, 0.08, 0.8), (1, 0.06, 0.6)] mu [1.56 1.28 1.02 1.01 0.8  0.79 0.76 0.58]
6 62 eog [(1, 0.89, 2.8), (58, 0.59, 2.8), (22, 0.57, 2.2), (38, 0.45, 1.2), (9, 0.27, 1.1)] mu [2.04 1.48 1.3  0.95 0.61 0.56 0.55 0.51]
7 59 eog [(3, 0.96, 3.0), (2, 0.48, 1.0), (54, 0.12, 0.1), (23, 0.1, 1.4), (10, 0.09, 3.4)] mu [1.3  1.26 1.19 1.13 0.99 0.93 0.84 0.8 ]
8 61 eog [(5, 0.5, 1.3), (3, 0.45, 2.4), (10, 0.2, 4.5), (39, 0.2, 1.8), (17, 0.14, 0.9)] mu [2.68 2.62 1.62 1.53 1.31 1.27 1.17 1.12]
9 63 eog [(4, 0.81, 2.5), (23, 0.22, 1.1), (25, 0.19, 1.9), (38, 0.17, 0.9), (24, 0.16, 0.9)] mu [2.99 2.82 2.38 2.38 2.13 2.09 1.19 1.19]
10 62 eog [(7, 0.75, 3.1), (5, 0.45, 1.4), (8, 0.29, 0.6), (34, 0.23, 0.4), (48, 0.18, 1.6)] mu [2.49 1.55 1.25 0.97 0.8  0.75 0.66 0.59]
11 62 eog [(19, 0.29, 1.3), (21, 0.27, 1.4), (13, 0.25, 3.0), (10, 0.23, 1.1), (2, 0.16, 1.0)] mu [0.82 0.81 0.32 0.23 0.2  0.2  0.2  0.2 ]
12 58 eog [(4, 0.76, 2.3), (15, 0.65, 1.3), (2, 0.17, 0.5), (9, 0.11, 0.7), (13, 0.09, 1.3)] mu [1.47 0.76 0.64 0.33 0.29 0.28 0.26 0.24]
13 63 eog [(2, 0.84, 3.0), (13, 0.36, 0.9), (8, 0.25, 1.8), (26, 0.2, 1.3), (20, 0.12, 1.7)] mu [8.14 7.49 3.04 2.86 2.54 1.94 1.85 1.57]
14 56 eog [(31, 0.91, 2.4), (7, 0.42, 0.9), (21, 0.18, 1.5), (6, 0.12, 1.0), (14, 0.1, 0.6)] mu [2.74 1.91 1.33 1.   0.87 0.83 0.81 0.66]
15 61 eog [(4, 0.95, 3.0), (2, 0.47, 1.7), (17, 0.18, 3.2), (3, 0.15, 2.2), (3
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > clean.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,mne,time
from joblib import Parallel,delayed
import importlib.util,re
src=open('ica.py').read().split('\nss=')[0]; exec(src)
def c(s):
    d=np.load(f'dev/s{s:02d}.npz'); lab=list(d['lab'])[:64]; x=d['hp']; I=np.load(f'dev/ica{s:02d}.npz')
    pos=np.array([P[q] for q in lab]); D=np.linalg.norm(pos[:,None]-pos[None],axis=2)*1000; bad=I['bad']; good=[i for i in range(64) if i not in bad]
    r=x[:,:64].copy()
    for i in bad:
        g=[j for j in good if 0<D[i,j]<40] or sorted(good,key=lambda j:D[i,j])[:4]; r[:,i]=r[:,g].mean(1)
    r-=x[:,64:66].mean(1,keepdims=True)
    W,A=I['W'],I['A']
    if s==18: # avg reference: redo later
        pass
    rm=np.where((I['cc'].max(1)>.25)|(I['mu']>2))[0]
    M=np.eye(64)-A[:,rm]@W[rm]
    y=np.einsum('ij,tjk->tik',M,r).astype('f4')
    np.save(f'dev/c{s:02d}.npy',y)
    z=y[:,:,int(3.5*128):]
    seg=z[:,:,:43*128].reshape(40,64,43,128); pp=np.ptp(seg,axis=3)
    a=[(pp>th).any(1).mean(1) for th in (100,150,200)]
    sd=z.std(2); return s,len(rm),d['ti'],np.array(a),np.sort(sd,1)[:,-3:],np.abs(z).max((1,2)),np.median(sd)
R=Parallel(4)(delayed(c)(s) for s in range(1,23))
import pickle; pickle.dump(R,open('dev/R.pkl','wb'))
print('removed',[r[1] for r in R],np.mean([r[1] for r in R]),np.std([r[1] for r in R]))
for r in R: print(r[0],'medsd',round(float(r[6]),1),'frac>100/150/200',np.round(r[3].mean(1),3),'maxabs q',np.round(np.percentile(r[5],[10,50,75,90,100])),'sd3',np.round(np.percentile(r[4][:,0],[10,50,90,100]),1))
def rej(f):
    n=[];ex=[]
    for r in R:
        b=f(r); n.append(int(b.sum())); 
        if max(b[r[2]==c].sum() for c in (1,2,3,4))>5: ex.append(r[0])
    return n,ex
for th in (120,150,200,250,300,400): n,ex=rej(lambda r:r[5]>th); print('abs',th,n,round(np.mean(n),1),round(np.std(n),1),ex)
for k in range(3):
  for q in (.02,.05,.1,.2): n,ex=rej(lambda r:r[3][k]>q); print('frac',(100,150,200)[k],q,n,round(np.mean(n),1),round(np.std(n),1),ex)
E
time v/bin/python clean.py
```

```
removed [5, 2, 5, 8, 2, 6, 2, 4, 7, 4, 3, 2, 7, 3, 4, 4, 3, 2, 7, 6, 3, 5] 4.2727272727272725 1.8630819574471995
1 medsd 10.6 frac>100/150/200 [0.085 0.012 0.002] maxabs q [ 55.  70.  93. 135. 181.] sd3 [11.7 13.5 15.8 18.7]
2 medsd 8.0 frac>100/150/200 [0.028 0.015 0.009] maxabs q [ 43.  55.  93. 249. 648.] sd3 [ 8.5  9.  14.5 22.4]
3 medsd 8.8 frac>100/150/200 [0.041 0.002 0.   ] maxabs q [ 54.  62.  70.  82. 102.] sd3 [10.5 11.3 12.1 13.6]
4 medsd 8.5 frac>100/150/200 [0.013 0.003 0.001] maxabs q [ 43.  53.  62.  71. 143.] sd3 [10.4 11.2 12.  13.4]
5 medsd 9.6 frac>100/150/200 [0.315 0.015 0.001] maxabs q [ 64.  76.  97. 109. 153.] sd3 [12.4 13.5 15.  16. ]
6 medsd 7.1 frac>100/150/200 [0.123 0.057 0.032] maxabs q [ 42.  92. 168. 217. 236.] sd3 [ 8.4 10.  30.4 39.5]
7 medsd 9.7 frac>100/150/200 [0.032 0.001 0.   ] maxabs q [ 47.  53.  60.  67. 108.] sd3 [10.7 11.1 11.7 12.5]
8 medsd 12.2 frac>100/150/200 [0.288 0.006 0.002] maxabs q [ 71.  81.  92.  98. 171.] sd3 [15.9 17.4 18.5 19.1]
9 medsd 8.7 frac>100/150/200 [0.089 0.002 0.   ] maxabs q [ 50.  62.  70.  87. 132.] sd3 [13.4 14.4 20.  20.7]
10 medsd 12.3 frac>100/150/200 [0.372 0.015 0.002] maxabs q [ 74.  86.  94. 106. 214.] sd3 [15.5 16.3 17.5 19.6]
11 medsd 9.0 frac>100/150/200 [0.014 0.001 0.001] maxabs q [ 50.  57.  64.  72. 110.] sd3 [10.7 12.  12.9 15.2]
12 medsd 10.7 frac>100/150/200 [0.401 0.07  0.011] maxabs q [ 62.  79.  96. 140. 249.] sd3 [13.  13.8 14.7 16.2]
13 medsd 10.1 frac>100/150/200 [0.16  0.02  0.013] maxabs q [ 65.  77. 159. 177. 376.] sd3 [12.8 14.2 15.7 17.1]
14 medsd 7.2 frac>100/150/200 [0.209 0.018 0.002] maxabs q [ 46.  84. 100. 121. 223.] sd3 [ 8.1  9.4 12.8 17.1]
15 medsd 7.6 frac>100/150/200 [0.015 0.004 0.003] maxabs q [ 43.  52.  56.  89. 354.] sd3 [ 8.7  9.   9.6 10.5]
16 medsd 7.7 frac>100/150/200 [0.002 0.    0.   ] maxabs q [39. 43. 48. 54. 79.] sd3 [ 8.6  8.9  9.6 11. ]
17 medsd 7.6 frac>100/150/200 [0.008 0.002 0.001] maxabs q [ 39.  50.  60.  67. 136.] sd3 [ 8.5  9.1  9.
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import pickle,numpy as np
R=pickle.load(open('dev/R.pkl','rb'))
for th in (70,75,80,85,90,95,100,110):
    n=[int((r[5]>th).sum()) for r in R]; mx=[max((r[5]>th)[r[2]==c].sum() for c in (1,2,3,4)) for r in R]
    ex=[r[0] for r,m in zip(R,mx) if m>5]; k=[40-a for a,r in zip(n,R) if r[0] not in ex]
    print(th,n,round(np.mean(n),1),round(np.std(n),1),'ex',ex,'kept/cond',round(np.mean(k)/4,2))
E
```

```
70 [20, 12, 10, 5, 25, 25, 2, 37, 11, 38, 5, 27, 30, 27, 9, 2, 3, 1, 22, 13, 19, 4] 15.8 11.5 ex [1, 2, 5, 6, 8, 10, 12, 13, 14, 19, 21] kept/cond 8.52
75 [17, 12, 8, 3, 21, 22, 2, 34, 6, 35, 4, 25, 22, 25, 6, 2, 3, 1, 16, 5, 13, 4] 13.0 10.4 ex [2, 5, 6, 8, 10, 12, 13, 14, 21] kept/cond 8.52
80 [15, 12, 5, 3, 17, 21, 2, 23, 5, 26, 1, 19, 19, 22, 5, 0, 2, 1, 13, 0, 10, 4] 10.2 8.5 ex [2, 5, 6, 8, 10, 12, 13, 14] kept/cond 8.82
85 [13, 12, 4, 3, 15, 20, 2, 13, 5, 22, 1, 17, 17, 20, 5, 0, 2, 1, 8, 0, 7, 3] 8.6 7.2 ex [2, 6, 8, 10, 12, 13, 14] kept/cond 8.85
90 [11, 11, 4, 3, 13, 20, 2, 11, 3, 14, 1, 11, 17, 17, 4, 0, 2, 0, 6, 0, 5, 3] 7.2 6.1 ex [6, 10, 13, 14] kept/cond 8.75
95 [9, 9, 2, 3, 11, 20, 2, 7, 3, 7, 1, 11, 17, 14, 4, 0, 2, 0, 6, 0, 4, 3] 6.1 5.5 ex [6, 13] kept/cond 8.78
100 [9, 9, 1, 3, 9, 20, 1, 4, 3, 6, 1, 9, 16, 9, 4, 0, 2, 0, 5, 0, 4, 3] 5.4 5.1 ex [6] kept/cond 8.83
110 [9, 7, 0, 3, 4, 18, 0, 3, 1, 3, 1, 7, 13, 7, 3, 0, 1, 0, 5, 0, 3, 2] 4.1 4.5 ex [] kept/cond 8.98
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/Neuromorphs/telluride-decoding-toolbox/4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f; curl -s "https://api.github.com/repos/Neuromorphs/telluride-decoding-toolbox/git/trees/4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f?recursive=1" | grep -o '"path": *"[^"]*\.m"' | grep -i -E "trf|lag|demo"
P=$(curl -s "https://api.github.com/repos/Neuromorphs/telluride-decoding-toolbox/git/trees/4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f?recursive=1" | grep -o '"path": *"[^"]*FindTRF.m"' | head -1 | sed 's/.*: *"//;s/"//'); curl -s "$B/${P// /%20}" | sed -n '1,400p'
for q in "Hjortkjaer+n-back" "Hjortkjaer+working+memory+pupil" "Fuglsang+Hjortkjaer" "Marcher-Rorsted"; do echo "== $q"; curl -s "https://zenodo.org/api/records?q=$q&size=10" | python -c "import json,sys;[print(h['id'],h['metadata']['title'][:110]) for h in json.load(sys.stdin)['hits']['hits']]"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/hjortkjr-2018; cat > entries/hjortkjr-2018/nback.py <<'E'
"""Loading, cleaning and measures for Zenodo record 1158410 (Hjortkjaer et al. 2018).

DATA.zip holds one MATLAB file per subject: 40 trials of 70 channels at 128 Hz (64 scalp, two
mastoids, three EOG, one speech envelope), raw except for the resampling. `load_all` streams the
zip once, checks its MD5, and reduces each subject in a worker process to what the claims need:
band power in 5 s windows, and the sums of products from which any TRF is fitted and scored.

Where each parameter comes from. "M" and "O" numbers are those of claims/hjortkjr-2018.yaml.

From the paper (EEG data pre-processing, and M1 to M9 of the claims file)
- HP_HZ, ICA_HP_HZ, BANDS, the 5 s windows with 0.5 s steps, LAGS (0 to 51 samples), LAMBDA, the
  electrodes FRONTAL, the 100 to 300 ms peak window, the 40 mm neighbourhood, P < 0.01.
- One subject re-referenced to the mean of the scalp electrodes for noisy mastoids.
- PENALTY: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
  4d64f96b), 'Ridge' with its default order 1: tridiagonal 2, -1 with 1 at the two corners.

Assumptions (O1a: automatic rules in place of cleaning by eye, set to give the paper's counts,
before any claim was tested)
- BAD_*: a channel is bad when its log SD (1-45 Hz) is more than 4 robust SD above the median
  channel, or its log SD at 30-55 Hz more than 5, or its best correlation with a neighbour is under
  0.4. Target, 2.4 +/- 1.9 channels per subject.
- MASTOID_Z: mastoids are noisy when their 30-55 Hz log SD is more than 3.5 robust SD above the
  scalp channels. Target, one subject.
- EOG_R, MUSCLE_RATIO: an ICA component is ocular when |r| with an EOG channel is over 0.25, and
  muscular when its power density at 20-60 Hz is over 2 times that at 2-20 Hz. Target, 4.2 +/- 1.7
  components, 2.4 +/- 1.3 of them ocular (Response to Reviewer 1, point 4). Cardiac components are
  not looked for, as there is no ECG.
- REJECT_UV: a trial is rejected when any cleaned scalp channel exceeds this absolute value between
  0 and 45 s of speech. Target, 7.6 +/- 4.2 trials per subject and three subjects over 50% in a
  condition. The paper's rule on detected targets cannot be applied (no button presses).

Assumption on the clock: speech starts at SPEECH_ON samples (1.508 s on the files' clock), where the
envelope starts in every trial. The files' own time 0 is the noise onset. Both are run.

Standard choices that the paper does not give
- FIR filters: Hamming windowed sinc, zero phase, odd reflection at the trial's ends. Order 422 (3.3
  s, transition 1 Hz, at least three cycles of the lowest frequency) for every band; order 844 for
  the 0.5 Hz high-pass.
- ICA: Picard with ortho=False and extended=False, which maximises the likelihood of logistic
  infomax, from an identity start (no random draw), fitted on every second sample.
- Electrode positions: MNE's biosemi64 template (sphere of 95 mm).
"""

from __future__ import annotations

import hashlib
import io
import multiprocessing as mp
import struct
import time
import zipfile
import zlib
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, ThreadPoolExecutor, wait

import fsspec
import numpy as np
from scipy import stats
from scipy.signal import fftconvolve, firwin, welch

URL = "https://zenodo.org/api/records/1158410/files/DATA.zip/content"
MD5 = "0cef9e94fb5f6deec8ee5fec8ca54187"
SIZE = 3233215648

FS = 128
SPEECH_ON = 449          # sample index of the envelope's onset, (1.508 + 2) s * 128
FILE_ZERO = 256          # sample index of the files' time 0
N45 = 45 * FS
HP_HZ, ICA_HP_HZ = 0.5, 1.0
BANDS = {"broad": (1, 13), "delta": (1, 3), "theta": (4, 7), "alpha": (8, 13)}
BN = list(BANDS)
NLAG = 52
LAMBDA = 2.0 ** 12
FRONTAL = ["FC5", "FC3", "FC1", "FC2", "FC4", "FC6", "F5", "F3", "F1", "F2", "F4", "F6"]
WIN, STEP = 5 * FS, FS // 2
STARTS = np.arange(-3.5, 40.01, 0.5)   # window starts, seconds from speech onset
BAD_Z, BAD_HF_Z, BAD_R = 4.0, 5.0, 0.4
MASTOID_Z = 3.5
EOG_R, MUSCLE_RATIO = 0.25, 2.0
REJECT_UV = 92.0
CLEAN = ("a", "b")       # O1: (a) automatic cleaning, (b) M1 only
COND = {1: "1-back low", 2: "2-back low", 3: "1-back high", 4: "2-back high"}


# ---------------------------------------------------------------- electrodes
def positions(labels):
    import mne
    pos = mne.channels.make_standard_montage("biosemi64").get_positions()["ch_pos"]
    return np.array([pos[c] for c in labels]) * 1000


def distances(labels):
    p = positions(labels)
    return np.linalg.norm(p[:, None] - p[None], axis=2)


# ---------------------------------------------------------------- filters
def fir(x, lo, hi, order=422):
    """Zero-phase FIR along the last axis; hi=None is a high-pass."""
    h = firwin(order + 1, [lo, hi] if hi else lo, pass_zero=False, fs=FS)
    p = order // 2
    y = np.concatenate([2 * x[..., :1] - x[..., p:0:-1], x,
                        2 * x[..., -1:] - x[..., -2:-p - 2:-1]], -1)
    return fftconvolve(y, h.reshape((1,) * (x.ndim - 1) + (-1,)), mode="valid", axes=-1)


# ---------------------------------------------------------------- cleaning (O1a)
def _robust_z(v, ref):
    l = np.log(ref)
    m = np.median(l)
    return (np.log(v) - m) / (1.4826 * np.median(np.abs(l - m)))


def find_bad(X, D):
    """Bad channels and the mastoids' noise. X: list of trials, 66 channels, high-passed."""
    med = [x[:66] - np.median(x[:64], 0) for x in X]
    y = [fir(x, 1, 45, 128) for x in med]
    a = np.median([v.std(1) for v in y], 0)
    b = np.median([fir(x, 30, 55, 128).std(1) for x in med], 0)
    za, zb = _robust_z(a, a[:64]), _robust_z(b, b[:64])
    C = np.median([np.corrcoef(v[:64]) for v in y], 0)
    near = (D < 40) & (D > 0)
    r = np.array([C[i][near[i]].max() for i in range(64)])
    bad = np.where((za[:64] > BAD_Z) | (zb[:64] > BAD_HF_Z) | (r < BAD_R))[0]
    twins = np.argwhere(np.triu(C > 0.98, 1))
    return bad, zb[64:], twins, C


def ica_clean(R, eog, n_good):
    """Remove ocular and muscle components. R: list of trials (64, t), eog: list of (3, t)."""
    from picard import picard
    X = np.concatenate([fir(r, ICA_HP_HZ, None) for r in R], 1)
    E = np.concatenate([fir(e, ICA_HP_HZ, None) for e in eog], 1)
    X -= X.mean(1, keepdims=True)
    U, S, _ = np.linalg.svd(np.cov(X))
    U, S = U[:, :n_good], S[:n_good]
    W0 = (U / np.sqrt(S)).T
    _, W, _, nit = picard(W0 @ X[:, ::2], ortho=False, extended=False, whiten=False,
                          centering=False, w_init=np.eye(n_good), max_iter=400, tol=1e-5,
                          return_n_iter=True)
    A = (U * np.sqrt(S)) @ np.linalg.inv(W)
    W = W @ W0
    src = W @ X
    r = np.abs(np.corrcoef(np.r_[src, E]))[:n_good, n_good:].max(1)
    f, p = welch(src, FS, nperseg=256)
    ratio = p[:, (f >= 20) & (f <= 60)].mean(1) / p[:, (f >= 2) & (f < 20)].mean(1)
    eogc, mus = r > EOG_R, (ratio > MUSCLE_RATIO) & (r <= EOG_R)
    rm = np.where(eogc | mus)[0]
    M = np.eye(64) - A[:, rm] @ W[rm]
    return [(M @ x) for x in R], int(eogc.sum()), int(mus.sum()), int(nit)


# ---------------------------------------------------------------- sums of products for the TRFs
def lagged(env, start, T):
    """Lag matrix (T, NLAG) of the envelope from sample `start`; lag 0 is the first column."""
    e = np.r_[np.zeros(NLAG), env]
    s = start + NLAG
    return np.stack([e[s - l:s - l + T] for l in range(NLAG)], 1)


def moments(X, Y):
    """X (T, lags), Y (T, outputs)."""
    return dict(n=len(X), sx=X.sum(0), sy=Y.sum(0), xx=X.T @ X, xy=X.T @ Y, yy=(Y ** 2).sum(0))


# ---------------------------------------------------------------- one subject
def reduce_subject(raw, crc, name):
    """All that the claims need from one subject's compressed file."""
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1):
        return _reduce_subject(raw, crc, name)


def _reduce_subject(raw, crc, name):
    import scipy.io as sio
    n, e = struct.unpack("<HH", raw[26:30])
    blob = zlib.decompressobj(-15).decompress(raw[30 + n + e:])
    assert zlib.crc32(blob) == crc, name
    d = sio.loadmat(io.BytesIO(blob), squeeze_me=True, struct_as_record=False)["data"]
    del blob, raw
    trials = [np.asarray(x, float) for x in d.trial]
    labels = [str(c) for c in d.label]
    out = dict(subject=int(name[5:7]), labels=labels, cond=np.asarray(d.trialinfo, int),
               n=np.array([x.shape[1] for x in trials]), fs=int(d.fsample),
               fields=list(d._fieldnames), t0=np.array([t[0] for t in d.time]),
               dt=np.array([np.ptp(np.diff(t)) for t in d.time]),
               dc=np.array([np.abs(x[:64].mean(1)).max() for x in trials]),
               nan=int(sum(np.isnan(x).sum() for x in trials)))
    envs = [x[69].copy() for x in trials]
    out["list"] = np.array([hashlib.md5(np.round(v, 6).tobytes()).hexdigest()[:8] for v in envs])
    out["env_on"] = np.array([np.argmax(v > 0.02) for v in envs])
    out["env"] = {k: v for k, v in zip(out["list"], envs)}

    D = distances(labels[:64])
    hp = [fir(x[:69] - x[:69].mean(1, keepdims=True), HP_HZ, None, 844) for x in trials]
    del trials, d
    bad, mz, twins, C = find_bad(hp, D)
    good = [i for i in range(64) if i not in bad]
    noisy_mastoid = bool(mz.max() > MASTOID_Z)
    out.update(bad=[labels[i] for i in bad], mastoid_z=mz, noisy_mastoid=noisy_mastoid,
               twins=[(labels[i], labels[j], float(C[i, j])) for i, j in twins])
    out["scalp_sd"] = np.median([x[:64].std(1) for x in hp], 0)

    def reref(x, scalp):
        return scalp - (scalp.mean(0) if noisy_mastoid else x[64:66].mean(0))

    interp = []
    for x in hp:
        s = x[:64].copy()
        for i in bad:
            g = [j for j in good if D[i, j] < 40] or sorted(good, key=lambda j: D[i, j])[:4]
            s[i] = x[g].mean(0)
        interp.append(reref(x, s))
    ya, out["n_eog"], out["n_muscle"], out["ica_iter"] = ica_clean(
        interp, [x[66:69] for x in hp], len(good) - noisy_mastoid)
    out["n_comp"] = len(good) - noisy_mastoid
    versions = {"a": ya, "b": [reref(x, x[:64]) for x in hp]}
    del interp, hp
    seg = slice(SPEECH_ON, SPEECH_ON + N45)
    out["peak_uv"] = {k: np.array([np.abs(y[:, seg]).max() for y in v]) for k, v in versions.items()}

    fr = [labels.index(c) for c in FRONTAL]
    lists = sorted(out["env"])
    out["power"], out["mom"], out["mis"] = {}, {}, {}
    idx = SPEECH_ON + np.round(STARTS * FS).astype(int)
    for k, ys in versions.items():
        pw = np.full((2, 40, 64, len(STARTS)), np.nan, "f4")
        mom = {"speech": [], "file": []}
        mis = np.zeros((40, len(lists), NLAG + 2, len(fr), len(BN)), "f4")
        for t, y in enumerate(ys):
            F = np.stack([fir(y, *BANDS[b]) for b in BN])                    # band, channel, time
            for bi, b in enumerate(("theta", "alpha")):
                c = np.concatenate([np.zeros((64, 1)), np.cumsum(F[BN.index(b)] ** 2, 1)], 1)
                ok = idx + WIN <= y.shape[1]
                pw[bi, t][:, ok] = c[:, idx[ok] + WIN] - c[:, idx[ok]]
            for clock, st in (("speech", SPEECH_ON), ("file", FILE_ZERO)):
                T = min(N45, y.shape[1] - st)
                mom[clock].append(moments(lagged(envs[t], st, T), F[:, :, st:st + T].reshape(-1, T).T))
            for j, l in enumerate(lists):                                     # nonmatching envelopes
                T = min(N45, y.shape[1] - SPEECH_ON, len(out["env"][l]) - SPEECH_ON)
                Y = F[:, fr, SPEECH_ON:SPEECH_ON + T]
                mis[t, j, :NLAG] = np.einsum("tl,bct->lcb", lagged(out["env"][l], SPEECH_ON, T), Y)
                mis[t, j, NLAG], mis[t, j, NLAG + 1] = Y.sum(2).T, (Y ** 2).sum(2).T
        out["power"][k], out["mom"][k], out["mis"][k] = pw, mom, mis
        if k == "a":     # evoked responses on the files' clock, mean of FC1, FC2, FCz, Cz
            c = [labels.index(q) for q in ("FC1", "FC2", "FCz", "Cz")]
            out["erp"] = np.stack([fir(y, 1, 13)[c].mean(0)[:5 * FS] for y in ys])
    return out


# ---------------------------------------------------------------- streaming
def _fetch(start, end, tries=5):
    for k in range(tries):
        try:
            b = fsspec.filesystem("https", skip_instance_cache=True).cat_file(URL, start=start, end=end)
            if len(b) == end - start:
                return b
        except Exception as err:   # network errors only; the MD5 below settles the content
            print(f"retry {k + 1} at byte {start}: {type(err).__name__}")
        time.sleep(5 * (k + 1))
    raise OSError(f"could not read bytes {start} to {end}")


def load_all(subjects=None, workers=4):
    """Stream DATA.zip in order, check its MD5 when it is read whole, reduce every subject."""
    with fsspec.open(URL, block_size=2 ** 20) as f:
        infos = sorted(zipfile.ZipFile(f).infolist(), key=lambda i: i.header_offset)
    ends = [i.header_offset for i in infos[1:]] + [SIZE]
    todo = [(i, a) for i, a in zip(infos, ends) if subjects is None or int(i.filename[5:7]) in subjects]
    md5, done, running = hashlib.md5(), [], set()
    with ThreadPoolExecutor(4) as net, \
            ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as cpu:
        q = [net.submit(_fetch, i.header_offset, a) for i, a in todo[:4]]
        for k, (i, _) in enumerate(todo):
            raw = q[k].result()
            q[k] = None
            if k + 4 < len(todo):
                q.append(net.submit(_fetch, todo[k + 4][0].header_offset, todo[k + 4][1]))
            md5.update(raw)
            while len(running) >= workers + 1:
                fin, running = wait(running, return_when=FIRST_COMPLETED)
                done += [r.result() for r in fin]
            running.add(cpu.submit(reduce_subject, raw, i.CRC, i.filename))
            del raw
        done += [r.result() for r in running]
    digest = md5.hexdigest() if subjects is None else None
    if digest is not None and digest != MD5:
        raise ValueError(f"MD5 {digest} differs from the record's {MD5}")
    return sorted(done, key=lambda s: s["subject"]), digest


# ---------------------------------------------------------------- which trials are kept
def keep_mask(s, clean="a", thr=REJECT_UV):
    """Trials kept: all of them under O1(b)."""
    return s["peak_uv"]["a"] <= thr if clean == "a" else np.ones(40, bool)


def included(S, clean="a", thr=REJECT_UV):
    """Subjects with at least half of the trials left in every condition (M2)."""
    if clean == "b":
        return list(S)
    return [s for s in S if min(keep_mask(s, clean, thr)[s["cond"] == c].sum() for c in COND) >= 5]


# ---------------------------------------------------------------- statistics
def anova2x2(v):
    """Repeated measures ANOVA. v: (subjects, 4), conditions 1 to 4. With two levels F = t**2."""
    v = np.asarray(v, float)
    con = {"nback": (v[:, 1] + v[:, 3] - v[:, 0] - v[:, 2]) / 2,
           "noise": (v[:, 2] + v[:, 3] - v[:, 0] - v[:, 1]) / 2,
           "inter": (v[:, 0] - v[:, 2]) - (v[:, 1] - v[:, 3])}
    out = {}
    for k, d in con.items():
        t, p = stats.ttest_1samp(d, 0)
        out[k] = dict(diff=d.mean(), F=t ** 2, p=p, dz=d.mean() / d.std(ddof=1), n=len(d))
    return out


def clusters(t, crit, adj):
    """Clusters of electrodes over the threshold, by sign: list of (sum of t, electrodes)."""
    res = []
    for sign in (1, -1):
        left = set(np.where(sign * t > crit)[0])
        while left:
            stack = [left.pop()]
            comp = []
            while stack:
                i = stack.pop()
                comp.append(i)
                nb = [j for j in left if adj[i, j]]
                left.difference_update(nb)
                stack += nb
            res.append((t[comp].sum(), sorted(comp)))
    return res


def cluster_test(d, adj, rng, n_perm=5000, p_elec=0.01, tail=0):
    """Cluster permutation test on paired differences d (subjects, electrodes), M4.

    Exchanging the two labels within a subject changes the sign of its difference. As
    ft_freqstatistics does, positive clusters are compared with the largest positive cluster of
    each permutation and negative ones with the smallest negative one. tail=0 thresholds
    electrodes two-sided, tail=1 one-sided.
    """
    n = len(d)
    crit = stats.t.ppf(1 - p_elec / (2 if tail == 0 else 1), n - 1)
    ss = (d ** 2).sum(0)

    def tval(m):
        return m / np.sqrt((ss / n - m ** 2) / (n - 1))
    obs = clusters(tval(d.mean(0)), crit, adj)
    T = tval(rng.choice([-1.0, 1.0], (n_perm, n)) @ d / n)
    hi, lo = np.zeros(n_perm), np.zeros(n_perm)
    for k in np.where((np.abs(T) > crit).any(1))[0]:
        c = [s for s, _ in clusters(T[k], crit, adj)]
        hi[k], lo[k] = max(c + [0]), min(c + [0])
    return sorted([dict(sum_t=s, p=(1 + ((hi >= s) if s > 0 else (lo <= s)).sum()) / (n_perm + 1),
                        electrodes=e) for s, e in obs], key=lambda c: c["p"])


# ---------------------------------------------------------------- band power (M3, O2, O3)
def window_mask(o2="a", clock="speech"):
    """O2: (a) windows inside 5-45 s, (b) windows centred from 5 s on, up to the 45 s epoch's end."""
    lo, hi = {"a": (5, 40), "b": (2.5, 40)}[o2]
    if clock == "file":
        lo, hi = lo - 1.5, hi - 1.5
    return (STARTS >= lo) & (STARTS <= hi)


def norm_power(s, band, clean="a", o2="a", o3="a", span="i", clock="speech", thr=REJECT_UV):
    """Normalized power of the kept trials (trials, electrodes, windows) and their conditions."""
    k = keep_mask(s, clean, thr)
    P = s["power"][clean][("theta", "alpha").index(band)][k].astype(float)
    m = window_mask(o2, clock) if span == "i" else np.ones(len(STARTS), bool)
    div = np.nanmean(np.nanmean(P[:, :, m], 2), 0)
    return P / (div[None, :, None] if o3 == "a" else div.mean()), s["cond"][k]


def power_table(S, band, **kw):
    """(subjects, 4, electrodes) mean normalized power."""
    m = window_mask(kw.get("o2", "a"), kw.get("clock", "speech"))
    out = []
    for s in S:
        P, c = norm_power(s, band, **kw)
        tr = np.nanmean(P[:, :, m], 2)
        out.append([tr[c == q].mean(0) for q in COND])
    return np.array(out)


# ---------------------------------------------------------------- TRFs (M5 to M8, O4 to O6)
def penalty(o4="a"):
    if o4 == "b":
        return np.eye(NLAG)
    M = 2 * np.eye(NLAG) - np.eye(NLAG, k=1) - np.eye(NLAG, k=-1)
    M[0, 0] = M[-1, -1] = 1
    return M


def stack(ms):
    return {k: np.stack([m[k] for m in ms]) for k in ms[0]}


def fit(m, M):
    """TRFs from summed moments with leading batch axes, both signals standardized over them."""
    n = np.asarray(m["n"], float)[..., None]
    sx, sy = m["sx"], m["sy"]
    mx = sx[..., :1] / n
    vx = m["xx"][..., 0, 0][..., None] / n - mx ** 2
    my = sy / n
    vy = m["yy"] / n - my ** 2
    a = mx[..., None]
    XX = (m["xx"] - a * (sx[..., None] + sx[..., None, :]) + n[..., None] * a ** 2) / vx[..., None]
    XY = (m["xy"] - a * sy[..., None, :] - (sx - n * mx)[..., None] * my[..., None, :]) \
        / np.sqrt(vx[..., None] * vy[..., None, :])
    return np.linalg.solve(XX + LAMBDA * M, XY)


def scores(w, m):
    """Covariance and variances of prediction and recording on held-out moments (same batch axes)."""
    n = np.asarray(m["n"], float)[..., None]
    cxx = m["xx"] - m["sx"][..., None] * m["sx"][..., None, :] / n[..., None]
    cxy = m["xy"] - m["sx"][..., None] * m["sy"][..., None, :] / n[..., None]
    cov = np.einsum("...lc,...lc->...c", w, cxy)
    vp = np.einsum("...lc,...lk,...kc->...c", w, cxx, w)
    return cov, vp, m["yy"] - m["sy"] ** 2 / n


def loo_weights(m, o4="a", o5="a"):
    M = penalty(o4)
    if o5 == "a":
        return fit({k: v.sum(0, keepdims=True) - v for k, v in m.items()}, M)
    w = fit(m, M)
    return (w.sum(0, keepdims=True) - w) / (len(w) - 1)


def pearson(w, m, o6="a"):
    """O6: (a) mean of the held-out trials' r, (b) one r over all held-out trials joined.

    For (b) each held-out trial is standardized on its own, as FindTRF.m does for each call.
    """
    cov, vp, vy = scores(w, m)
    if o6 == "a":
        return (cov / np.sqrt(vp * vy)).mean(0)
    n = m["n"][:, None].astype(float)
    vx = (m["xx"][:, 0, 0] / m["n"] - (m["sx"][:, 0] / m["n"]) ** 2)[:, None]
    sy = np.sqrt(vy / n)
    return (cov / sy / np.sqrt(vx)).sum(0) / np.sqrt((vp / vx).sum(0) * n.sum(0))


def entrain_table(S, clean="a", o4="a", o5="a", o6="a", clock="speech", thr=REJECT_UV):
    """Prediction accuracy (subjects, 4 conditions, bands, 64 electrodes)."""
    out = []
    for s in S:
        k = keep_mask(s, clean, thr)
        row = []
        for c in COND:
            m = stack([s["mom"][clean][clock][t] for t in np.where(k & (s["cond"] == c))[0]])
            row.append(pearson(loo_weights(m, o4, o5), m, o6).reshape(len(BN), 64))
        out.append(row)
    return np.array(out)


def trf_table(S, clean="a", o4="a", o5="a", clock="speech", thr=REJECT_UV):
    """Broadband TRFs averaged over the 12 electrodes (subjects, 4 conditions, lags)."""
    fr = [S[0]["labels"].index(c) for c in FRONTAL]
    out = []
    for s in S:
        k = keep_mask(s, clean, thr)
        row = []
        for c in COND:
            m = stack([s["mom"][clean][clock][t] for t in np.where(k & (s["cond"] == c))[0]])
            w = fit({q: v.sum(0) for q, v in m.items()}, penalty(o4)) if o5 == "a" \
                else fit(m, penalty(o4)).mean(0)
            row.append(w.reshape(NLAG, len(BN), 64)[:, BN.index("broad"), fr].mean(1))
        out.append(row)
    return np.array(out)


LAG_MS = np.arange(NLAG) / FS * 1000
PEAK = np.where((LAG_MS >= 100) & (LAG_MS <= 300))[0]


def peaks(w):
    """Amplitude and latency (ms) of the maximum between 100 and 300 ms, over the last axis."""
    i = w[..., PEAK].argmax(-1)
    return np.take_along_axis(w[..., PEAK], i[..., None], -1)[..., 0], LAG_MS[PEAK[i]]


# ---------------------------------------------------------------- noise floor (O7)
class Floor:
    """Chance r from envelopes of nonmatching lists, at the 12 electrodes, for one subject."""

    def __init__(self, s, clean="a", thr=REJECT_UV):
        self.lists = sorted(s["env"])
        self.own = np.array([self.lists.index(l) for l in s["list"]])
        self.kept = {c: np.where(keep_mask(s, clean, thr) & (s["cond"] == c))[0] for c in COND}
        self.s, self.clean = s, clean
        self.fr = [s["labels"].index(c) for c in FRONTAL]
        L = {l: len(e) - SPEECH_ON for l, e in s["env"].items()}
        self.xx = {}
        for j, l in enumerate(self.lists):
            for T in {min(N45, a, L[l]) for a in L.values()}:
                X = lagged(s["env"][l], SPEECH_ON, T)
                self.xx[j, T] = (X.sum(0), X.T @ X)
        self.T = np.array([[min(N45, s["n"][t] - SPEECH_ON, L[l]) for l in self.lists] for t in range(40)])

    def pair(self, t, j):
        """Moments of trial t's EEG with list j's envelope."""
        q = self.s["mis"][self.clean][t, j].astype(float)
        sx, xx = self.xx[j, self.T[t, j]]
        q = q.transpose(0, 2, 1).reshape(NLAG + 2, -1)          # band, electrode
        return dict(n=self.T[t, j], sx=sx, sy=q[NLAG], xx=xx, xy=q[:NLAG], yy=q[NLAG + 1])

    def heldout(self, o4="a", o5="a"):
        """r of every kept trial with each nonmatching list, TRF fitted on matching trials:
        condition -> (trials, 19 lists, bands), averaged over the 12 electrodes."""
        out = {}
        sel = (np.arange(len(BN))[:, None] * 64 + np.array(self.fr)[None]).ravel()
        for c, tr in self.kept.items():
            m = stack([self.s["mom"][self.clean]["speech"][t] for t in tr])
            w = loo_weights(m, o4, o5)[:, :, sel]
            r = []
            for a, t in enumerate(tr):
                mm = stack([self.pair(t, j) for j in range(20) if j != self.own[t]])
                cov, vp, vy = scores(np.broadcast_to(w[a], (19,) + w[a].shape), mm)
                r.append((cov / np.sqrt(vp * vy)).reshape(19, len(BN), -1).mean(2))
            out[c] = np.array(r)
        return out

    def refit(self, rng, n_perm, o4="a", o5="a"):
        """Chance r with the TRF itself fitted on nonmatching pairs: (n_perm, 4 conditions, bands)."""
        out = np.zeros((n_perm, 4, len(BN)))
        for ci, (c, tr) in enumerate(self.kept.items()):
            P = {(t, j): self.pair(t, j) for t in tr for j in range(20) if j != self.own[t]}
            for k in range(n_perm):
                while True:       # a different list for every trial, none its own
                    js = rng.permutation(20)[:len(tr)]
                    if (js != self.own[tr]).all():
                        break
                m = stack([P[t, j] for t, j in zip(tr, js)])
                out[k, ci] = pearson(loo_weights(m, o4, o5), m).reshape(len(BN), -1).mean(1)
        return out
E
cd $TMPDIR; cat > t1.py <<'E'
import sys; sys.path.insert(0,'entries/hjortkjr-2018')
import nback as nb,time,pickle,resource
if __name__=='__main__':
    t=time.time(); S,dg=nb.load_all(); print(time.time()-t,dg)
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(S,open('dev/S.pkl','wb'))
    for s in S: print(s['subject'],s['bad'],s['noisy_mastoid'],s['n_eog'],s['n_muscle'],s['ica_iter'],set(s['env_on']))
E
date -u; time v/bin/python t1.py; date -u
```

```
Sun Dec 27 06:25:52 UTC 2026
580.8770344257355 0cef9e94fb5f6deec8ee5fec8ca54187
2.529268 1.646072
1 ['POz', 'P2'] False 2 3 160 {np.int64(449)}
2 ['POz', 'Pz', 'Fp2', 'P2'] False 2 1 111 {np.int64(449)}
3 [] False 3 2 136 {np.int64(449)}
4 ['Pz', 'P2'] False 2 6 114 {np.int64(449)}
5 ['P9', 'P2'] False 2 0 202 {np.int64(449)}
6 ['FC6', 'P2'] False 5 1 173 {np.int64(449)}
7 ['POz', 'P2', 'P4', 'PO4', 'O2'] False 2 0 252 {np.int64(449)}
8 ['P2', 'PO4', 'O2'] False 2 2 177 {np.int64(449)}
9 ['Iz'] False 1 6 141 {np.int64(449)}
10 ['P2'] False 3 1 120 {np.int64(449)}
11 ['FC3', 'P2'] False 2 0 283 {np.int64(449)}
12 ['TP7', 'FT8', 'FC6', 'T8', 'P6', 'PO8'] False 2 0 303 {np.int64(449)}
13 ['AF7', 'P9'] False 3 6 174 {np.int64(449)}
14 ['TP7', 'P3', 'P9', 'Iz', 'T8', 'TP8', 'P2', 'PO8'] False 2 1 189 {np.int64(449)}
15 ['POz', 'CP2', 'P2'] False 2 2 239 {np.int64(449)}
16 ['P9', 'P10'] False 2 2 147 {np.int64(449)}
17 ['PO4'] False 2 0 147 {np.int64(449)}
[... 11 more lines not kept]
```

**Agent**

The full pipeline streams and reduces all 22 files in 10 minutes, and the MD5 matches. I'll now fix the trial-rejection threshold from the counts alone, before looking at any claim.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'E'
import sys; sys.path.insert(0,'entries/hjortkjr-2018')
import nback as nb,pickle,numpy as np
S=pickle.load(open('dev/S.pkl','rb'))
c=[s['n_eog']+s['n_muscle'] for s in S]; print('comp',np.mean(c),np.std(c,ddof=1),min(c),max(c),'eog',np.mean([s['n_eog'] for s in S]),np.std([s['n_eog'] for s in S],ddof=1),'pct',np.mean([100*x/s['n_comp'] for x,s in zip(c,S)]))
b=[len(s['bad']) for s in S]; print('bad',np.mean(b),np.std(b,ddof=1))
for th in range(70,126,2):
    k=[nb.keep_mask(s,'a',th) for s in S]; n=[40-x.sum() for x in k]; I=nb.included(S,'a',th); 
    ids=[s['subject'] for s in I]; per=[nb.keep_mask(s,'a',th)[s['cond']==q].sum() for s in I for q in nb.COND]
    print(th,'rej %.1f±%.1f'%(np.mean(n),np.std(n,ddof=1)),'excl',sorted(set(range(1,23))-set(ids)),'kept/cond %.1f±%.1f'%(np.mean(per),np.std(per,ddof=1)))
print([int((~nb.keep_mask(s,'a',92)).sum()) for s in S])
E
v/bin/python t2.py
```

```
comp 4.409090909090909 2.281584472604007 2 9 eog 2.227272727272727 0.812510406193767 pct 7.108425038036924
bad 2.272727272727273 1.9804236723685975
70 rej 16.3±12.2 excl [1, 2, 5, 6, 8, 10, 12, 13, 14, 19, 21] kept/cond 8.5±1.5
72 rej 15.0±11.8 excl [2, 5, 6, 8, 10, 12, 13, 14, 19, 21] kept/cond 8.5±1.5
74 rej 13.9±11.5 excl [2, 5, 6, 8, 10, 12, 13, 14, 19, 21] kept/cond 8.8±1.4
76 rej 12.9±10.8 excl [2, 5, 6, 8, 10, 12, 13, 14, 19, 21] kept/cond 8.8±1.3
78 rej 11.7±10.3 excl [2, 5, 6, 8, 10, 12, 13, 14, 19] kept/cond 8.9±1.3
80 rej 10.7±9.2 excl [2, 5, 6, 8, 10, 12, 13, 14] kept/cond 8.7±1.6
82 rej 10.0±8.5 excl [2, 5, 6, 8, 10, 12, 13, 14] kept/cond 8.8±1.5
84 rej 9.3±7.9 excl [2, 6, 8, 10, 12, 13, 14] kept/cond 8.7±1.5
86 rej 8.7±7.3 excl [2, 6, 10, 12, 13, 14] kept/cond 8.7±1.4
88 rej 8.1±6.8 excl [2, 6, 10, 12, 13, 14] kept/cond 8.8±1.4
90 rej 7.5±6.3 excl [6, 10, 13, 14] kept/cond 8.6±1.4
92 rej 7.2±6.2 excl [6, 10, 13] kept/cond 8.6±1.5
94 rej 6.8±6.0 excl [6, 13] kept/cond 8.6±1.4
96 rej 6.1±5.7 excl [6] kept/cond 8.6±1.4
98 rej 5.8±5.5 excl [6] kept/cond 8.7±1.4
100 rej 5.6±5.4 excl [6] kept/cond 8.8±1.4
102 rej 5.3±5.1 excl [6] kept/cond 8.8±1.3
104 rej 5.0±4.9 excl [6] kept/cond 8.9±1.2
[... 12 more lines not kept]
```

**Agent**

92 µV it is: 7.2 trials rejected per subject, three subjects excluded, 19 left, as in the paper. That is now fixed, so I can test the claims under every reading.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t3.py <<'E'
import sys; sys.path.insert(0,'entries/hjortkjr-2018')
import nback as nb,pickle,numpy as np,time,itertools,warnings; warnings.simplefilter('ignore')
S=pickle.load(open('dev/S.pkl','rb')); t0=time.time()
lab=S[0]['labels'][:64]; oz,af=lab.index('Oz'),lab.index('AFz')
f=lambda a,ks=('nback','noise','inter'):' '.join(f"{k} {a[k]['diff']:+.4f} F{a[k]['F']:.2f} p{a[k]['p']:.4f};" for k in ks)
for cl,thr in (('a',92),('b',92),('a',80),('a',100)):
  I=nb.included(S,cl,thr)
  for o2,o3,sp,ck in ([(x,y,z,'speech') for x in 'ab' for y in 'ab' for z in ('i','ii')]+[('a','a','i','file')] if thr==92 else [('a','a','i','speech')]):
    kw=dict(clean=cl,o2=o2,o3=o3,span=sp,clock=ck,thr=thr)
    print(cl,thr,len(I),o2,o3,sp,ck,'| alphaOz',f(nb.anova2x2(nb.power_table(I,'alpha',**kw)[:,:,oz])),'| thetaAFz',f(nb.anova2x2(nb.power_table(I,'theta',**kw)[:,:,af])))
print(time.time()-t0)
fr=[lab.index(c) for c in nb.FRONTAL]
for cl,thr,ck in (('a',92,'speech'),('b',92,'speech'),('a',92,'file'),('a',80,'speech'),('a',100,'speech')):
  I=nb.included(S,cl,thr)
  for o4,o5 in itertools.product('ab','ab') if ck=='speech' and thr==92 else [('a','a')]:
    w=nb.trf_table(I,cl,o4,o5,ck,thr); A,L=nb.peaks(w); g=w.mean(0)
    print('TRF',cl,thr,ck,o4,o5,'peaks',nb.peaks(g)[1].round(0),nb.peaks(g)[0].round(4),'grand',nb.peaks(g.mean(0))[1].round(1),'mean ind',L.mean().round(1),L.mean(0).round(0),'LAT',f(nb.anova2x2(L)),'AMP',f(nb.anova2x2(A)))
    for o6 in 'ab':
      r=nb.entrain_table(I,cl,o4,o5,o6,ck,thr); R=r[...,fr].mean(-1); m=r[:,:,0].mean((0,1)); rest=[i for i in range(64) if i not in fr]
      print('  r',o6,'topo',m[fr].mean().round(4),m[rest].mean().round(4),[lab[i] for i in np.argsort(-m)[:6]])
      for bi,b in enumerate(nb.BN): print('    ',b,R[:,:,bi].mean(0).round(4),f(nb.anova2x2(R[:,:,bi])))
print(time.time()-t0)
E
v/bin/python t3.py
```

```
a 92 19 a a i speech | alphaOz nback -0.1151 F11.11 p0.0037; noise +0.0170 F0.69 p0.4178; inter +0.0037 F0.01 p0.9177; | thetaAFz nback +0.0933 F10.88 p0.0040; noise +0.0009 F0.00 p0.9620; inter +0.0220 F0.23 p0.6355;
a 92 19 a a ii speech | alphaOz nback -0.1144 F11.36 p0.0034; noise +0.0180 F0.79 p0.3850; inter +0.0039 F0.01 p0.9104; | thetaAFz nback +0.0956 F10.83 p0.0041; noise +0.0010 F0.00 p0.9582; inter +0.0210 F0.20 p0.6575;
a 92 19 a b i speech | alphaOz nback -0.1165 F5.68 p0.0284; noise +0.0323 F0.76 p0.3945; inter +0.0008 F0.00 p0.9856; | thetaAFz nback +0.2032 F10.45 p0.0046; noise +0.0264 F0.40 p0.5364; inter +0.0063 F0.00 p0.9564;
a 92 19 a b ii speech | alphaOz nback -0.1175 F5.76 p0.0274; noise +0.0333 F0.82 p0.3783; inter +0.0015 F0.00 p0.9742; | thetaAFz nback +0.2067 F10.31 p0.0048; noise +0.0273 F0.41 p0.5308; inter +0.0043 F0.00 p0.9707;
a 92 19 b a i speech | alphaOz nback -0.1189 F12.19 p0.0026; noise +0.0197 F0.97 p0.3387; inter +0.0105 F0.09 p0.7668; | thetaAFz nback +0.0880 F10.25 p0.0049; noise +0.0044 F0.06 p0.8128; inter +0.0241 F0.26 p0.6155;
a 92 19 b a ii speech | alphaOz nback -0.1178 F12.24 p0.0026; noise +0.0203 F1.06 p0.3172; inter +0.0106 F0.09 p0.7634; | thetaAFz nback +0.0900 F10.25 p0.0049; noise +0.0048 F0.07 p0.8002; inter +0.0237 F0.24 p0.6312;
a 92 19 b b i speech | alphaOz nback -0.1237 F6.65 p0.0189; noise +0.0329 F0.76 p0.3942; inter +0.0119 F0.06 p0.8043; | thetaAFz nback +0.1912 F10.61 p0.0044; noise +0.0358 F0.58 p0.4563; inter +0.0188 F0.02 p0.8775;
a 92 19 b b ii speech | alphaOz nback -0.1239 F6.64 p0.0190; noise +0.0333 F0.79 p0.3858; inter +0.0124 F0.07 p0.7955; | thetaAFz nback +0.1939 F10.50 p0.0045; noise +0.0371 F0.60 p0.4499; inter +0.0177 F0.02 p0.8869;
a 92 19 a a i file | alphaOz nback -0.1197 F12.02 p0.0028; noise +0.0176 F0.76 p0.3958; inter +0.0005 F0.00 p0.9875; | thetaAFz nback +0.0913 F10.80 p0.0041; noise +0.0018 F0.01 p0.9218; inter +0.0134 F0.08 p0.7743;
b 92 22 a a i speech | alphaOz nback -0.
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t4.py <<'E'
import sys; sys.path.insert(0,'entries/hjortkjr-2018')
import nback as nb,pickle,numpy as np,time,itertools,warnings,zlib; warnings.simplefilter('ignore')
from scipy import stats
S=pickle.load(open('dev/S.pkl','rb')); t0=time.time()
lab=S[0]['labels'][:64]; oz,af=lab.index('Oz'),lab.index('AFz'); D=nb.distances(lab)
for d in (40,50,55,58,60,62,65,70): print(d,((D<d)&(D>0)).sum(1).mean(),end=' ; ')
seed=lambda c:zlib.crc32(b'hjortkjr-2018/'+c)
for cl in 'ab':
  I=nb.included(S,cl)
  for o2,o3,sp in itertools.product('ab','ab',('i','ii')):
    if (o2,sp)!=('a','i') and cl=='b': continue
    al=nb.power_table(I,'alpha',clean=cl,o2=o2,o3=o3,span=sp); th=nb.power_table(I,'theta',clean=cl,o2=o2,o3=o3,span=sp)
    con=lambda v:{'nb':(v[:,1]+v[:,3]-v[:,0]-v[:,2])/2,'no':(v[:,2]+v[:,3]-v[:,0]-v[:,1])/2}
    for dist in (40,60) if (o2,sp)==('a','i') else (40,):
      adj=(D<dist)&(D>0)
      for nm,v,k in (('alpha nb',al,'nb'),('theta nb',th,'nb'),('theta no',th,'no')):
        for tail in (0,1):
          r=nb.cluster_test(con(v)[k],adj,np.random.default_rng(seed(b'alpha-nback-cluster')),5000,tail=tail)
          print('\n',cl,o2,o3,sp,dist,nm,'tail',tail,[(round(c['sum_t'],1),round(c['p'],4),len(c['electrodes']),' '.join(lab[i] for i in c['electrodes'])) for c in r[:2]],end='')
print('\n',time.time()-t0)
for cl in 'ab':
  I=nb.included(S,cl); 
  for o3,sp in itertools.product('ab',('i','ii')):
    tr=[]
    for s in I:
      P,c=nb.norm_power(s,'theta',cl,'a',o3,sp); P=P[:,af]
      tr.append([np.nanmean(P[np.isin(c,q)],0) for q in ((1,3),(2,4))])
    g=np.nanmean(tr,0); at=lambda x:g[:,np.argmin(abs(nb.STARTS-x))]; m=g[:,nb.window_mask('a')].mean(1)
    print('rise',cl,o3,sp,'start0',at(0),'cent0',at(-2.5),'end10',at(5),'cent10',at(7.5),'mean',m,'pre',at(-3.5)); 
    if (o3,sp)==('a','i'): print(g[:,::4].round(2))
def trend(I,band,ch,meas,**kw):
  out=[]
  for s in I:
    P,c=nb.norm_power(s,band,**kw); P=P[:,ch]; m=nb.window_mask(kw.get('o2','a')); x=nb.STARTS[m]+2.5
    row=[]
    for q in nb.COND:
      y=np.nanmean(P[c==q],0)[m]
      row.append(np.polyfit(x,y,1)[0]*40 if meas=='slope' else y[x>=35].mean()-y[x<=15].mean())
    out.append(row)
  return np.array(out)
for cl in 'ab':
  I=nb.included(S,cl)
  for o2,o3 in itertools.product('ab','ab'):
   for band,ch in (('theta',af),('alpha',oz)):
    for meas in ('slope','quarter'):
      v=trend(I,band,ch,meas,clean=cl,o2=o2,o3=o3); a=nb.anova2x2(v)['nback']; print(cl,o2,o3,band,meas,v.mean(0).round(3),'%.3f F%.2f p%.3f'%(a['diff'],a['F'],a['p']))
print(time.time()-t0)
E
cat > t5.py <<'E'
import sys; sys.path.insert(0,'entries/hjortkjr-2018')
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import nback as nb,pickle,numpy as np,time,zlib
from joblib import Parallel,delayed
S=pickle.load(open('dev/S.pkl','rb'));
I=nb.included(S); seed=zlib.crc32(b'hjortkjr-2018/band-entrainment-above-noise-floor')
t=time.time(); F=[nb.Floor(s) for s in I]; H=[f.heldout() for f in F]; print('held',time.time()-t)
rng=np.random.default_rng(seed); n=1000
X=np.stack([np.stack([h[c][np.arange(h[c].shape[0])[None],rng.integers(19,size=(n,h[c].shape[0]))].mean(1) for c in nb.COND],1) for h in H]) # subj,perm,cond,band
print(X.shape,'group mean chance',X.mean((0,1,2)).round(4))
print('a mean4',np.percentile(X.mean((0,2)),97.5,axis=0).round(4),'each',np.percentile(X.mean(0),97.5,axis=0).round(4))
print('b mean4',np.percentile(X.mean(2).reshape(-1,4),97.5,axis=0).round(4),'each',np.percentile(X.transpose(0,1,2,3).reshape(-1,4,4),97.5,axis=0).round(4))
t=time.time(); Y=np.stack(Parallel(4)(delayed(f.refit)(np.random.default_rng([seed,s['subject']]),20) for f,s in zip(F,I))); print('refit 20 perms',time.time()-t)
print('refit a mean4',np.percentile(Y.mean((0,2)),97.5,axis=0).round(4),'b',np.percentile(Y.mean(2).reshape(-1,4),97.5,axis=0).round(4), 'mean',Y.mean((0,1,2)).round(4))
E
(v/bin/python t5.py > o5.txt 2>&1 &  v/bin/python t4.py > o4.txt 2>&1; wait); cat o5.txt; cut -c1-420 o4.txt; date -u
```

```
held 5.016293287277222
(19, 1000, 4, 4) group mean chance [ 0.0002  0.0003 -0.0004  0.0002]
a mean4 [0.0027 0.0044 0.0035 0.0033] each [[0.0068 0.0093 0.0077 0.0062]
 [0.0055 0.0089 0.0076 0.0062]
 [0.0046 0.0085 0.007  0.0048]
 [0.0045 0.0081 0.0072 0.0067]]
b mean4 [0.012  0.0191 0.0166 0.0143] each [[0.0252 0.0386 0.0347 0.0297]
 [0.0248 0.0399 0.0351 0.029 ]
 [0.0227 0.0382 0.0337 0.0269]
 [0.022  0.0356 0.0317 0.026 ]]
refit 20 perms 2.658205032348633
refit a mean4 [0.0048 0.0064 0.004  0.0049] b [0.017  0.0278 0.0226 0.018 ] mean [ 0.001   0.0014  0.0011 -0.    ]
40 3.84375 ; 50 5.53125 ; 55 6.59375 ; 58 7.34375 ; 60 8.09375 ; 62 8.21875 ; 65 8.53125 ; 70 10.09375 ; 
 a a a i 40 alpha nb tail 0 [(np.float64(-142.6), np.float64(0.0016), 39, 'FT7 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 PO7 PO3 Oz POz CPz F8 FT8 FC6 FC4 Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 P4 P6 P8 P10 PO8 PO4 O2')]
 a a a i 40 alpha nb tail 1 [(np.float64(-169.8), np.float64(0.0018), 49, 'FT7 FC5 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 PO7 PO3 Oz POz Pz CPz Fpz Fp2 AF4 AFz F4 F6 F8 FT8 FC6 FC4 FC2 FCz Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 P4 P6 P8 P10 PO8 PO4 O2')]
 a a a i 40 theta nb tail 0 [(np.float64(6.5), np.float64(0.025), 2, 'Fpz AFz')]
 a a a i 40 theta nb tail 1 [(np.float64(20.0), np.float64(0.0222), 7, 'Fp1 AF3 F1 Fpz AF4 AFz Fz'), (np.float64(-5.2), np.float64(0.0522), 2, 'PO4 O2')]
 a a a i 40 theta no tail 0 []
 a a a i 40 theta no tail 1 []
 a a a i 60 alpha nb tail 0 [(np.float64(-142.6), np.float64(0.0016), 39, 'FT7 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 PO7 PO3 Oz POz CPz F8 FT8 FC6 FC4 Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 P4 P6 P8 P10 PO8 PO4 O2')]
[... 129 more lines not kept]
```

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/22d7f0821e9fea8d9bb28dd4e02863af/dataviz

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
cat schemas/attempt.schema.json | python -c "
import json,sys; d=json.load(sys.stdin); print(json.dumps(d['properties'].get('findings'))[:3500]); print(json.dumps(d['properties']['outcomes'])[:3500]); print(d.get('required'))"; cat schemas/entry.schema.json | head -c 3000; python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1800],'\n---')
print(nb['metadata'])
E
cat questions/README.md | head -30; ls -t attempts | head -3; grep -n "pilot-2" -l attempts/*.yaml | tail -2
```

```
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check that passed is not a finding). Required from protocol pilot-18.", "enum": ["critical", "ma
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t6.py <<'E'
import sys; sys.path.insert(0,'entries/hjortkjr-2018')
import nback as nb,pickle,numpy as np
from collections import Counter
S=pickle.load(open('dev/S.pkl','rb'))
for s in S: print(s['subject'],[(a,b,round(c,4)) for a,b,c in s['twins'] if c>.985][:14])
print(Counter(b for s in S for b in s['bad']).most_common(8))
print('dc max',max(s['dc'].max() for s in S),'nan',sum(s['nan'] for s in S),'dt',max(s['dt'].max() for s in S),{s['fs'] for s in S})
E
v/bin/python t6.py
```

```
1 [('POz', 'P2', 0.9895)]
2 [('F1', 'Fz', 0.9867), ('F5', 'FC5', 0.9873), ('F5', 'FC3', 0.986), ('FC5', 'FC3', 0.987), ('P1', 'PO3', 0.9908), ('P3', 'P5', 0.9866), ('POz', 'Pz', 0.9936), ('POz', 'P2', 0.9947), ('Pz', 'P2', 0.9925), ('F4', 'F6', 0.9875), ('TP8', 'P8', 0.9933)]
3 []
4 [('P1', 'PO3', 0.9912), ('P5', 'P7', 0.9951), ('Pz', 'P2', 0.986), ('F4', 'F6', 0.9917), ('P6', 'P8', 0.994)]
5 [('Fp1', 'AF7', 0.9872), ('Fp1', 'AF3', 0.9871), ('Fp1', 'Fpz', 0.9954), ('AF7', 'AF3', 0.999), ('F1', 'Fz', 0.9944), ('F3', 'F5', 0.9978), ('CP5', 'P3', 0.9928), ('CP5', 'P5', 0.9929), ('CP5', 'P7', 0.9927), ('P1', 'PO3', 0.9969), ('P1', 'O1', 0.9967), ('P3', 'P5', 0.993), ('P3', 'P7', 0.9925), ('P5', 'P7', 0.9931)]
6 [('F5', 'F7', 0.9962), ('P5', 'P7', 0.9864), ('P6', 'PO8', 0.9939), ('P8', 'P10', 0.9962)]
7 [('AF7', 'F7', 0.9987), ('F1', 'F3', 0.9957), ('F1', 'F5', 0.9954), ('F3', 'F5', 0.9956), ('P1', 'Pz', 0.9887), ('P5', 'PO7', 0.9944), ('POz', 'P2', 0.9971), ('POz', 'P4', 0.9973), ('POz', 'PO4', 0.9973), ('POz', 'O2', 0.9973), ('Pz', 'CPz', 0.9866), ('F2', 'F4', 0.9942), ('P2', 'P4', 0.9973), ('P2', 'PO4', 0.9978)]
8 [('AF7', 'AF3', 0.9978), ('F3', 'F5', 0.9916), ('F7', 'FT7', 0.996), ('CP5', 'CP3', 0.995), ('P1', 'PO3', 0.9987), ('P5', 'P7', 0.9975), ('POz', 'Pz', 0.9986), ('F4', 'F6', 0.9965), ('P2', 'PO4', 0.9989), ('P2', 'O2', 0.9987), ('P6', 'P8', 0.9987), ('PO4', 'O2', 0.999)]
9 [('AF7', 'AF3', 0.9946), ('F3', 'F5', 0.9907), ('P1', 'P3', 0.9902), ('POz', 'P2', 0.9938), ('POz', 'PO4', 0.9916), ('POz', 'O2', 0.989), ('F2', 'F4', 0.993), ('F2', 'F6', 0.991), ('F4', 'F6', 0.9936), ('P2', 'PO4', 0.9893), ('P2', 'O2', 0.987), ('PO4', 'O2', 0.9936)]
10 [('F5', 'F7', 0.9966), ('P1', 'PO3', 0.9887)]
11 [('AF3', 'F3', 0.9932), ('P5', 'P7', 0.9947), ('Fz', 'F2', 0.9927), ('F4', 'F6', 0.9922)]
12 [('Fz', 'F2', 0.9911), ('Fz', 'F4', 0.989), ('F2', 'F4', 0.9916)]
13 [('P1', 'PO3', 0.9951), ('P5', 'P7', 0.9894), ('CP4', 'P4', 0.9909)]
14 [('P1', 'PO3', 0.9897)]
15 [('POz', 'CP2',
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A14 -i "categorical" /tmp/claude-1001/bundled-skills/2.1.354/22d7f0821e9fea8d9bb28dd4e02863af/dataviz/references/palette.md | grep -i "#" | head -16
cd entries/hjortkjr-2018; python - <<'E'
s=open('nback.py').read()
s=s.replace('''# ---------------------------------------------------------------- one subject
def reduce_subject''','''# ---------------------------------------------------------------- one subject
def parse(raw, crc, name):
    """The MATLAB struct in one compressed zip member, after a check of its CRC."""
    import scipy.io as sio
    n, e = struct.unpack("<HH", raw[26:30])
    blob = zlib.decompressobj(-15).decompress(raw[30 + n + e:])
    assert zlib.crc32(blob) == crc, name
    return sio.loadmat(io.BytesIO(blob), squeeze_me=True, struct_as_record=False)["data"]


@functools.lru_cache(1)
def open_subject(number):
    """One subject's struct as deposited (fields trial, trialinfo, time, label, fsample)."""
    (i, end), = [(i, e) for i, e in members() if int(i.filename[5:7]) == number]
    return parse(_fetch(i.header_offset, end), i.CRC, i.filename)


def reduce_subject''')
s=s.replace('''    import scipy.io as sio
    n, e = struct.unpack("<HH", raw[26:30])
    blob = zlib.decompressobj(-15).decompress(raw[30 + n + e:])
    assert zlib.crc32(blob) == crc, name
    d = sio.loadmat(io.BytesIO(blob), squeeze_me=True, struct_as_record=False)["data"]
    del blob, raw
''','''    d = parse(raw, crc, name)
    del raw
''')
s=s.replace('''def load_all(''','''def members():
    """The zip's files in the order they are stored, each with the byte where it ends."""
    with fsspec.open(URL, block_size=2 ** 20) as f:
        infos = sorted(zipfile.ZipFile(f).infolist(), key=lambda i: i.header_offset)
    return list(zip(infos, [i.header_offset for i in infos[1:]] + [SIZE]))


def load_all(''')
s=s.replace('''    with fsspec.open(URL, block_size=2 ** 20) as f:
        infos = sorted(zipfile.ZipFile(f).infolist(), key=lambda i: i.header_offset)
    ends = [i.header_offset for i in infos[1:]] + [SIZE]
    todo = [(i, a) for i, a in zip(infos, ends) if''','''    todo = [(i, a) for i, a in members() if''')
s=s.replace("import hashlib\n","import functools\nimport hashlib\n",1)
s=s.replace('''def trf_table(''','''def trial_r(s, clean="a"):
    """Broadband r of each kept trial (mean of the 12 electrodes), main reading; NaN if dropped."""
    fr = np.array([s["labels"].index(c) for c in FRONTAL]) + 64 * BN.index("broad")
    out, k = np.full(40, np.nan), keep_mask(s, clean)
    for c in COND:
        tr = np.where(k & (s["cond"] == c))[0]
        m = stack([s["mom"][clean]["speech"][t] for t in tr])
        cov, vp, vy = scores(loo_weights(m), m)
        out[tr] = (cov / np.sqrt(vp * vy))[:, fr].mean(1)
    return out


def trf_table(''')
s=s.replace('''# ---------------------------------------------------------------- TRFs (M5''','''def trend_table(S, band, electrode, measure, **kw):
    """Change of a band's power over 5-45 s (subjects, 4): "slope" is the linear slope times 40 s,
    "quarter" the last minus the first quarter (windows centred in each)."""
    ch = S[0]["labels"].index(electrode)
    m = window_mask(kw.get("o2", "a"))
    x = STARTS[m] + 2.5
    out = []
    for s in S:
        P, c = norm_power(s, band, **kw)
        row = []
        for q in COND:
            y = np.nanmean(P[c == q, ch], 0)[m]
            row.append(np.polyfit(x, y, 1)[0] * 40 if measure == "slope"
                       else y[x >= 35].mean() - y[x <= 15].mean())
        out.append(row)
    return np.array(out)


def theta_traces(S, **kw):
    """Normalized theta at AFz per window (subjects, 1-back and 2-back, windows)."""
    ch = S[0]["labels"].index("AFz")
    out = []
    for s in S:
        P, c = norm_power(s, "theta", **kw)
        out.append([np.nanmean(P[np.isin(c, q), ch], 0) for q in ((1, 3), (2, 4))])
    return np.array(out)


# ---------------------------------------------------------------- TRFs (M5''',1)
s=s.replace('''REJECT_UV: a trial is rejected''','''REJECT_UV: a trial is rejected''')
s=s.rstrip()+'''


def _refit_job(job):
    from threadpoolctl import threadpool_limits
    floor, seed, n_perm = job
    with threadpool_limits(1):
        return floor.refit(np.random.default_rng(seed), n_perm)


def refit_all(floors, seed, n_perm, workers=4):
    """`Floor.refit` for every subject, in parallel: (subjects, n_perm, 4, bands)."""
    jobs = ((f, [seed, f.s["subject"]], n_perm) for f in floors)
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as cpu:
        return np.stack(list(cpu.map(_refit_job, jobs)))
'''
open('nback.py','w').write(s)
E
cat > requirements.in <<'E'
aiohttp
fsspec
matplotlib
mne
numpy
pandas
python-picard
requests
scipy
threadpoolctl
E
cat > entry.yaml <<'E'
schema_version: 1
name: hjortkjr-2018
type: reproduction
title: EEG power and speech envelope entrainment during an n-back task (Hjortkjaer et al. 2018)
description: Tests the EEG findings of Hjortkjaer, Marcher-Rorsted, Fuglsang and Dau (2018) on Zenodo
  record 1158410, which holds the EEG and clean speech envelopes of 22 listeners doing a 1-back or
  2-back task on spoken numbers in low or high noise. It compares theta and alpha power and the
  tracking of the speech envelope between conditions. The behaviour, the pupil sizes and the noisy
  speech of the paper are not in the record.
license: Apache-2.0
notebooks:
- path: reproduce_hjortkjr_2018.ipynb
  title: Reproducing Hjortkjaer et al. (2018) from Zenodo record 1158410
  runtime_minutes: 16
helpers:
- nback.py
related:
- id: zenodo:1158410/1158410
  relation: uses_data
- id: doi:10.1111/ejn.13855
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/hjortkjr-2018 2>&1 | tail -3; cat entries/hjortkjr-2018/entry.yaml | grep python
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
35-  --surface-1:      #191919;
47:## Categorical palette
54-| 1 | blue | `#257de0` | `#338ced` |
55-| 2 | orange | `#f47230` | `#e76624` |
56-| 3 | aqua | `#00b894` | `#00a888` |
57-| 4 | yellow | `#f2a600` | `#d28e05` |
58-| 5 | magenta | `#ee7fac` | `#e24d8b` |
59-| 6 | green | `#008a17` | `#0aac23` |
60-| 7 | violet | `#6a4ce2` | `#9887ef` |
61-| 8 | red | `#ec4647` | `#eb6263` |
98-| 100 | `#cce3fd` | 250 | `#84b9f3` | 400 | `#338ced` | 550 | `#1b64be` |
wrote hjortkjr-2018/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/b; cd $TMPDIR/b; cat > nbsrc.py <<'E'
#%% md header
@@HEADER@@
#%% code
import itertools
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd
from scipy import stats

import nback as nb

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_colwidth", 120)
warnings.filterwarnings("ignore", message="Mean of empty slice")      # windows past a list's end
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 90})
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#777777"                    # 1-back, 2-back, reference

started = time.time()
S, md5 = nb.load_all()
print(f"streamed and reduced {len(S)} files of Zenodo record 1158410 in {time.time() - started:.0f} s")
print("MD5 of DATA.zip:", md5, "(the record gives", nb.MD5 + ")")
LAB = S[0]["labels"][:64]
FR = [LAB.index(c) for c in nb.FRONTAL]
D = nb.distances(LAB)
CN = list(nb.COND.values())


def seeds(claim):
    s = zlib.crc32(f"hjortkjr-2018/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]
#%% md
## Data check

The record's description gives the channels, the condition codes and the rate. The first cell sets them
against the values.
#%% code sanity
print("Fields:", S[0]["fields"], "| channels:", len(S[0]["labels"]), "same in all files:", len({tuple(s["labels"]) for s in S}) == 1)
print("Last six channels:", S[0]["labels"][64:])
print("Sampling rate:", {s["fs"] for s in S}, "Hz; largest irregularity of a time axis:", max(s["dt"].max() for s in S), "s; NaN values:", sum(s["nan"] for s in S))
print("Trials per subject:", {len(s["cond"]) for s in S}, "; per condition:", {tuple(np.bincount(s["cond"])[1:].tolist()) for s in S})
print("First time stamp:", {float(t) for s in S for t in s["t0"]}, "s; last time stamp from", min(s["n"].min() for s in S) / 128 - 2, "to", max(s["n"].max() for s in S) / 128 - 2, "s")
print("Largest channel offset (mean of a trial):", round(max(s["dc"].max() for s in S)), "; median SD of a scalp channel after the 0.5 Hz high-pass:",
      round(float(np.median([s["scalp_sd"] for s in S])), 1), "(consistent with microvolts, raw BioSemi offsets; the record states no unit)")
env = S[0]["env"]
print("Envelope range over the lists:", round(min(e.min() for e in env.values()), 4), "to", round(max(e.max() for e in env.values()), 4))
lists = sorted(env)
rows = []
for l in lists:
    c = np.concatenate([s["cond"][s["list"] == l] for s in S])
    e = env[l]
    last = np.where(e > 0.02)[0][-1]
    rows.append(dict(list=l, trials=len(c), conditions=sorted({CN[q - 1] for q in c}), after_onset_s=round((len(e) - nb.SPEECH_ON) / 128, 2),
                     speech_span_s=round((last - nb.SPEECH_ON) / 128, 2), mean_env=round(e[nb.SPEECH_ON:last].mean(), 4)))
L = pd.DataFrame(rows)
print("\nDistinct envelopes:", len(lists), "; every subject has each of them twice:", all((np.unique(s["list"], return_counts=True)[1] == 2).all() for s in S))
print(L.to_string(index=False))
X = np.stack([np.concatenate([e for e in s["erp"]]) for s in S])
R = np.corrcoef(X.reshape(-1, X.shape[1] // 40)) - np.eye(len(S) * 40)
print("\nLargest correlation between any two trials (1-13 Hz, fronto-central, first 5 s):", round(R.max(), 3), "so no trial or subject is deposited twice")
#%% md
The files hold all 22 subjects and 40 trials each, 10 per condition, as described. They are raw except for the
resampling to 128 Hz: the offsets are those of a BioSemi recording, nothing is re-referenced or cleaned, and no
trial is missing. So the cleaning has to be done here (reading O1a below).

**The clock.** The next cell asks what time 0 is, and whether EEG and envelope share a clock in every subject.
#%% code sanity
print("Sample where the envelope first exceeds 0.02, all trials:", {int(v) for s in S for v in s["env_on"]}, "=", nb.SPEECH_ON / 128 - 2, "s on the files' clock")
low = np.mean([s["erp"][s["cond"] <= 2].mean(0) for s in S], 0)
high = np.mean([s["erp"][s["cond"] > 2].mean(0) for s in S], 0)
for name, at in (("time 0 of the files", nb.FILE_ZERO), ("envelope onset", nb.SPEECH_ON)):
    w = slice(at + 10, at + 45)
    base = slice(at - 64, at)
    print(f"evoked response after {name} (80-350 ms, peak to peak, uV): low noise {np.ptp(low[w]):.1f}, high noise {np.ptp(high[w]):.1f}; "
          f"in the 500 ms before: {np.ptp(low[base]):.1f}, {np.ptp(high[base]):.1f}")
pp = np.array([[np.ptp(s["erp"][(s["cond"] > 2) == h].mean(0)[nb.FILE_ZERO + 10:nb.FILE_ZERO + 45]) for h in (False, True)] for s in S])
floors = {k: [nb.Floor(s, k) for s in nb.included(S, k)] for k in nb.CLEAN}
held = {k: [f.heldout() for f in v] for k, v in floors.items()}
rng = np.random.default_rng(seeds("clock")[0])
r_all = {k: nb.entrain_table(nb.included(S, k), k)[..., FR].mean(-1) for k in nb.CLEAN}
zs = []
for i, h in enumerate(held["b"]):
    null = np.mean([h[c][np.arange(len(h[c])), rng.integers(19, size=(2000, len(h[c])))][:, :, 0].mean(1) for c in nb.COND], 0)
    zs.append((r_all["b"][i, :, 0].mean() - null.mean()) / null.std())
clock = pd.DataFrame(dict(subject=[s["subject"] for s in S], noise_on_low=pp[:, 0].round(1), noise_on_high=pp[:, 1].round(1),
                          r_matching=r_all["b"][:, :, 0].mean(1).round(4), z_vs_nonmatching=np.round(zs, 1)))
print("\nPer subject: response at time 0 (uV), and broadband r with the trial's own envelope against 2000 draws of nonmatching ones (no cleaning, all trials):")
print(clock.to_string(index=False))
print("Subjects with z below 3:", clock.subject[clock.z_vs_nonmatching < 3].tolist())
#%% md
@@CLOCK@@
#%% code finding-time-zero
import nback as nb
import numpy as np

d = nb.open_subject(7)            # the struct as deposited
t = np.asarray(d.time[0], float)
on = [np.argmax(x[69] > 0.02) for x in d.trial]
print("data.time starts at", t[0], "s; speech envelope starts at", {float(t[i]) for i in on}, "s in all", len(on), "trials")
print("so the epochs start", round(float(t[on[0]] - t[0]), 2), "s before the speech; the paper's start 5 s before it")
#%% code finding-raw-uncleaned
import nback as nb
import numpy as np

d = nb.open_subject(7)
print("fields:", d._fieldnames)   # no list of rejected channels, components, trials or subjects
print("trials:", len(d.trial), "; largest offset of a scalp channel:", round(max(abs(x[:64].mean(1)).max() for x in d.trial)))
print("channels:", list(d.label[64:]))
#%% code finding-shared-noise
import nback as nb
import numpy as np

d = nb.open_subject(7)
lab = list(d.label[:64])
x = np.diff(np.asarray(d.trial[0], float)[:64], axis=1)      # differences bring out the fast noise
x = x - np.median(x, 0)
i = [lab.index(c) for c in ("P2", "POz", "P4", "PO4", "O2")]
print("subject 7, trial 1, correlation of P2 with POz, P4, PO4, O2:", np.corrcoef(x[i])[0, 1:].round(4))
print("SD of sample differences, those five:", x[i].std(1).round(1), "; median of all channels:", round(float(np.median(x.std(1))), 1))
#%% code finding-lists-nested-in-noise
print("speech lists:", len(L), "; lists heard at both noise levels:", int(sum(len({c.split()[1] for c in v}) == 2 for v in L.conditions)))
print("low noise lists:", int(sum("1-back low" in v for v in L.conditions)), "; high noise lists:", int(sum("1-back high" in v for v in L.conditions)), "; the same in all", len(S), "subjects")
#%% md
@@FINDINGS@@

### Cleaning (reading O1a)

The paper removed channels, components and trials by eye and gives only counts. The rules here are automatic, and
their thresholds were set on those counts before any claim was tested (`nback.py`).
#%% code sanity
KEEP = {s["subject"]: nb.keep_mask(s) for s in S}
A = nb.included(S)                      # O1a
B = nb.included(S, "b")                 # O1b: no cleaning, all subjects
t = pd.DataFrame([dict(subject=s["subject"], bad_channels=" ".join(s["bad"]), n_bad=len(s["bad"]), noisy_mastoid=s["noisy_mastoid"], ocular=s["n_eog"], muscle=s["n_muscle"],
                       pct_components=round(100 * (s["n_eog"] + s["n_muscle"]) / s["n_comp"], 1), rejected=int((~KEEP[s["subject"]]).sum()),
                       kept=[int(KEEP[s["subject"]][s["cond"] == c].sum()) for c in nb.COND], included=s in A) for s in S])
print(t.to_string(index=False))
ms = lambda v: f"{np.mean(v):.1f} +/- {np.std(v, ddof=1):.1f}"
kc = np.array(t.kept[t.included].tolist())
print("\n                         here          paper")
print("bad channels             ", ms(t.n_bad), "  2.4 +/- 1.9\ncomponents removed (%)   ", ms(t.pct_components), "  6.9 +/- 2.6\ncomponents removed       ", ms(t.ocular + t.muscle), "  4.2 +/- 1.7, range",
      (t.ocular + t.muscle).min(), "to", (t.ocular + t.muscle).max(), "here, 2 to 7 in the paper")
print("ocular components        ", ms(t.ocular), "  2.4 +/- 1.3\ntrials rejected          ", ms(t.rejected), "  7.6 +/- 4.2\nsubjects left            ", int(t.included.sum()), "           19\ntrials per condition     ", ms(kc), "  8.1 +/- 1.4")
print("mastoids too noisy: subject", t.subject[t.noisy_mastoid].tolist(), "(largest robust z of 30-55 Hz noise", round(max(s["mastoid_z"].max() for s in S), 1), ", next", round(sorted(s["mastoid_z"].max() for s in S)[-2], 1), "); paper: one subject")
print("excluded:", t.subject[~t.included].tolist())
a = nb.anova2x2(10 - kc)
print("trials rejected by condition, ANOVA p: " + ", ".join(f"{k} {a[k]['p']:.2f}" for k in a), "(paper: no difference)")
#%% md
@@CLEANING@@

## Band power

Shared by the power claims: the normalized band power (M3) and its ANOVA (M9) under the readings. O1: (a) automatic
cleaning, (b) none. O2: (a) windows inside 5 to 45 s, (b) centred from 5 s. O3: divisor (a) per electrode, (b) over
all electrodes, over (i) 5 to 45 s or (ii) the whole epoch. The main reading is the first of each. The
clock variant takes the files' time 0 as speech onset, in case the authors did.
#%% code
P_READ = [dict(clean=c, o2=a, o3=b, span=s) for c in "ab" for a in "ab" for b in "ab" for s in ("i", "ii")]
P_VAR = [dict(clean="a", clock="file"), dict(clean="a", thr=80.0), dict(clean="a", thr=100.0)]
POWER = {(b, str(k)): nb.power_table(nb.included(S, k["clean"], k.get("thr", nb.REJECT_UV)), b, **k) for b in ("alpha", "theta") for k in P_READ + P_VAR}


def lab_p(k):
    return f"O1{k['clean']} O2{k.get('o2', 'a')} O3{k.get('o3', 'a')}{k.get('span', 'i')}" + (" files' clock" if "clock" in k else "") + (f" reject>{k['thr']:.0f}uV" if "thr" in k else "")


def anova_rows(tables, effect, sign):
    """One row per reading: the effect, its F and p, and whether it goes the claimed way (sign) at p < 0.05."""
    rows = []
    for name, v in tables:
        a = nb.anova2x2(v)[effect]
        rows.append(dict(reading=name, n=a["n"], diff=round(a["diff"], 4), F=round(a["F"], 2), p=float(f"{a['p']:.2g}"), dz=round(a["dz"], 2), holds=bool(a["p"] < 0.05 and np.sign(a["diff"]) == sign) if sign else bool(a["p"] >= 0.05)))
    return pd.DataFrame(rows)


def report(tables, effect, sign, digits=3, n_read=None):
    """Main reading in full, by subject, then every reading."""
    v = tables[0][1]
    a = nb.anova2x2(v)[effect]
    print("Main reading:", tables[0][0], "| means (SEM):", "; ".join(f"{c} {m:.{digits}f} ({e:.{digits}f})" for c, m, e in zip(CN, v.mean(0), stats.sem(v))))
    d = {"nback": (v[:, 1] + v[:, 3] - v[:, 0] - v[:, 2]) / 2, "noise": (v[:, 2] + v[:, 3] - v[:, 0] - v[:, 1]) / 2, "inter": v[:, 0] - v[:, 2] - v[:, 1] + v[:, 3]}[effect]
    print(f"{effect}: difference {a['diff']:.4f}, F(1, {a['n'] - 1}) = {a['F']:.2f}, p = {a['p']:.4f}, dz = {a['dz']:.2f}; subjects with a negative difference {int((d < 0).sum())} of {len(d)}; Shapiro-Wilk p of the differences {stats.shapiro(d).pvalue:.2f}")
    t = anova_rows(tables, effect, sign)
    print(t.to_string(index=False))
    n_read = n_read or len(t)
    m = t.iloc[:n_read]
    print(f"readings where the {'claimed effect is found' if sign else 'effect is absent (p >= 0.05)'}: {int(m.holds.sum())} of {len(m)}")
    return t


def ptab(band, el):
    return [(lab_p(k), POWER[band, str(k)][:, :, LAB.index(el)]) for k in P_READ + P_VAR]


fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
for a, (band, el) in zip(ax, (("theta", "AFz"), ("alpha", "Oz"))):
    for q, col, name in (((1, 3), BLUE, "1-back"), ((2, 4), ORANGE, "2-back")):
        y = []
        for s in A:
            Pn, c = nb.norm_power(s, band)
            y.append(np.nanmean(Pn[np.isin(c, q), LAB.index(el)], 0))
        m, e = np.mean(y, 0), stats.sem(y)
        x = nb.STARTS + 2.5
        a.fill_between(x, m - e, m + e, color=col, alpha=0.2, lw=0)
        a.plot(x, m, color=col, lw=2, label=name)
        print(band, el, name, "group trace from", m.min().round(3), "to", m.max().round(3))
    a.axvline(0, color=GREY, lw=1)
    a.set(title=f"{band} power at {el}", xlabel="centre of the 5 s window (s from speech onset)", ylabel="normalized power")
    a.legend(frameon=False)
fig.tight_layout()
plt.show()
#%% claim alpha-oz-decreases-2back
_ = report(ptab("alpha", "Oz"), "nback", -1, n_read=16)
#%% claim alpha-no-noise-effect
_ = report(ptab("alpha", "Oz"), "noise", 0, n_read=16)
#%% claim theta-afz-increases-2back
_ = report(ptab("theta", "AFz"), "nback", 1, n_read=16)
#%% claim theta-no-noise-effect
_ = report(ptab("theta", "AFz"), "noise", 0, n_read=16)
#%% claim alpha-nback-cluster
ADJ = {"40 mm": (D < 40) & (D > 0), "60 mm": (D < 60) & (D > 0)}
print("neighbours per electrode on the template: " + ", ".join(f"{k} {v.sum(1).mean():.1f}" for k, v in ADJ.items()), "(paper: 40 mm, 7.6 on average)")
NB = lambda v: (v[:, 1] + v[:, 3] - v[:, 0] - v[:, 2]) / 2
NO = lambda v: (v[:, 2] + v[:, 3] - v[:, 0] - v[:, 1]) / 2
POST = {e for e in LAB if e[0] in "PO" or e == "Iz"}
CENT = {e for e in LAB if e[0] == "C"}


def cluster_rows(effect_of, name, seed, keep=None):
    rows = []
    for k in P_READ:
        for adj, tail in ((("40 mm", 0), ("40 mm", 1), ("60 mm", 0)) if k == P_READ[0] or k == P_READ[8] else (("40 mm", 0),)):
            cl = nb.cluster_test(effect_of(POWER[name, str(k)]), ADJ[adj], np.random.default_rng(seed), tail=tail)
            for c in cl[:1] or [dict(sum_t=np.nan, p=1.0, electrodes=[])]:
                e = {LAB[i] for i in c["electrodes"]}
                rows.append(dict(reading=lab_p(k), neighbours=adj, sided="two" if tail == 0 else "one", sum_t=round(c["sum_t"], 1), P=round(c["p"], 4), electrodes=len(e), posterior=len(e & POST), central=len(e & CENT)))
    return pd.DataFrame(rows)


sd = seeds("alpha-nback-cluster")
main = [nb.cluster_test(NB(POWER["alpha", str(P_READ[0])]), ADJ["40 mm"], np.random.default_rng(q)) for q in sd]
c = main[0][0]
print(f"main reading: {len(main[0])} cluster(s); sum of t {c['sum_t']:.1f}, P = {c['p']:.4f}, {len(c['electrodes'])} electrodes:", " ".join(LAB[i] for i in c["electrodes"]))
print("P under the five seeds:", [round(m[0]["p"], 4) for m in main])
print(cluster_rows(NB, "alpha", sd[0]).to_string(index=False))
v = NB(POWER["alpha", str(P_READ[0])])
tt = stats.ttest_1samp(v, 0).statistic
info = mne.create_info(LAB, 128, "eeg")
info.set_montage("biosemi64")
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4))
for a, (band, vals) in zip(ax, (("alpha", tt), ("theta", stats.ttest_1samp(NB(POWER["theta", str(P_READ[0])]), 0).statistic))):
    m = np.isin(np.arange(64), c["electrodes"]) if band == "alpha" else None
    im, _ = mne.viz.plot_topomap(vals, info, axes=a, show=False, cmap="RdBu_r", vlim=(-6, 6), mask=m, contours=0)
    a.set_title(f"{band}, 2-back minus 1-back")
    print(band, "t values from", vals.min().round(2), "to", vals.max().round(2))
fig.colorbar(im, ax=ax, label="t", shrink=0.7)
plt.show()
#%% claim theta-no-clusters
sd = seeds("theta-no-clusters")
for name, f in (("n-back", NB), ("noise", NO)):
    ps = [nb.cluster_test(f(POWER["theta", str(P_READ[0])]), ADJ["40 mm"], np.random.default_rng(q)) for q in sd]
    print(f"{name}, main reading: smallest cluster P under the five seeds:", [round(p[0]["p"], 4) if p else "no cluster" for p in ps], "| electrodes:", [LAB[i] for i in ps[0][0]["electrodes"]] if ps[0] else [])
    print(cluster_rows(f, "theta", sd[0]).to_string(index=False), "\n")
#%% claim theta-rises-at-trial-start
rows = []
for k in P_READ:
    if k["o2"] == "b":
        continue                    # O2 only sets the 5-45 s mean; both are shown below
    g = np.nanmean(nb.theta_traces(nb.included(S, k["clean"]), clean=k["clean"], o3=k["o3"], span=k["span"]), 0)
    at = lambda s: g[:, np.where(nb.STARTS == s)[0][0]]
    for first, s0 in (("(a) starts at onset", 0.0), ("(b) centred on onset", -2.5)):
        cmp = {"ends 10 s": at(5.0), "centred 10 s": at(7.5), "mean 5-45": g[:, nb.window_mask("a")].mean(1), "mean, centred": g[:, nb.window_mask("b")].mean(1)}
        rows.append(dict(reading=lab_p(k).replace("O2a ", ""), first_window=first, first=at(s0).round(3), **{n: v.round(3) for n, v in cmp.items()}, holds=bool(all((at(s0) < v).all() for v in cmp.values()))))
print("values are 1-back, 2-back")
print(pd.DataFrame(rows).to_string(index=False))
k = P_READ[0]
T = nb.theta_traces(A)
j0, j1 = np.where(nb.STARTS == 0)[0][0], np.where(nb.STARTS == 5)[0][0]
print("main reading, subjects whose window ending at 10 s is above the first: 1-back", int((T[:, 0, j1] > T[:, 0, j0]).sum()), "and 2-back", int((T[:, 1, j1] > T[:, 1, j0]).sum()), "of", len(T))
print("group trace every 5 s from the window starting at onset: 1-back", T.mean(0)[0, j0::10].round(2), "2-back", T.mean(0)[1, j0::10].round(2))
print("window before the noise (3.5 s before speech onset on):", T.mean(0)[:, 0].round(2))
#%% claim no-2back-specific-decline-in-power-or-pupil
rows = []
for k in P_READ:
    if k["span"] == "ii":
        continue
    for band, el in (("theta", "AFz"), ("alpha", "Oz")):
        for meas in ("slope", "quarter"):
            v = nb.trend_table(nb.included(S, k["clean"]), band, el, meas, clean=k["clean"], o2=k["o2"], o3=k["o3"])
            a = nb.anova2x2(v)["nback"]
            rows.append(dict(reading=lab_p(k), band=band, measure=meas, one_back=round(v[:, [0, 2]].mean(), 3), two_back=round(v[:, [1, 3]].mean(), 3), diff=round(a["diff"], 3), F=round(a["F"], 2), p=round(a["p"], 3)))
t = pd.DataFrame(rows)
print("change over 5-45 s in units of normalized power; a negative diff is a larger fall in 2-back")
print(t.to_string(index=False))
print("comparisons:", len(t), "; smallest p:", t.p.min(), "; with p < 0.05 and a larger fall in 2-back:", int(((t.p < 0.05) & (t["diff"] < 0)).sum()))
#%% md
## Envelope entrainment

Shared by the TRF claims (M5 to M8). O4: penalty (a) first derivative, (b) identity. O5: (a) training trials joined for one
fit, (b) TRFs of single trials averaged. O6: (a) r averaged over held-out trials, (b) one r over them joined. The main reading is (a) of each: the
derivative is the linked toolbox's default, a joined fit is the plain reading of TRFs "fitted separately on
the data from each subject in each of the four experimental conditions", and the toolbox's demonstration averages r over trials.
#%% code
T_READ = [dict(clean=c, o4=a, o5=b) for c in "ab" for a in "ab" for b in "ab"]
T_VAR = [dict(clean="a", clock="file"), dict(clean="a", thr=80.0), dict(clean="a", thr=100.0)]


def lab_t(k, o6=None):
    return f"O1{k['clean']} O4{k.get('o4', 'a')} O5{k.get('o5', 'a')}" + (f" O6{o6}" if o6 else "") + (" files' clock" if "clock" in k else "") + (f" reject>{k['thr']:.0f}uV" if "thr" in k else "")


inc = lambda k: nb.included(S, k["clean"], k.get("thr", nb.REJECT_UV))
TRF = [(k, nb.trf_table(inc(k), **k)) for k in T_READ + T_VAR]
ENT = [(k, o6, nb.entrain_table(inc(k), o6=o6, **k)) for ks in (T_READ, T_VAR) for k in ks for o6 in ("ab" if ks is T_READ else "a")]
N_ENT, N_TRF = 2 * len(T_READ), len(T_READ)
etab = lambda band: [(lab_t(k, o6), v[:, :, nb.BN.index(band)][..., FR].mean(-1)) for k, o6, v in ENT]
ptrf = lambda i: [(lab_t(k), nb.peaks(w)[i]) for k, w in TRF]

w = TRF[0][1]
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6))
for i, (col, ls) in enumerate(((BLUE, "-"), (ORANGE, "-"), (BLUE, "--"), (ORANGE, "--"))):
    ax[0].plot(nb.LAG_MS, w[:, i].mean(0), color=col, ls=ls, lw=2, label=CN[i] + " noise")
ax[0].axhline(0, color=GREY, lw=0.8)
ax[0].set(xlabel="lag (ms)", ylabel="TRF weight (standardized)", title="Broadband TRF, mean of 12 electrodes")
ax[0].legend(frameon=False, fontsize=8)
print("group TRFs from", w.mean(0).min().round(4), "to", w.mean(0).max().round(4))
for b, band in enumerate(nb.BN):
    v = etab(band)[0][1]
    for i, (col, mk) in enumerate(((BLUE, "o"), (ORANGE, "o"), (BLUE, "s"), (ORANGE, "s"))):
        ax[1].errorbar(b + (i - 1.5) * 0.16, v[:, i].mean(), stats.sem(v[:, i]), color=col, marker=mk, ms=7, mfc=col if i < 2 else "white", lw=1.5, label=CN[i] + " noise" if b == 0 else None)
ax[1].set_xticks(range(4), ["broad 1-13", "delta 1-3", "theta 4-7", "alpha 8-13"])
ax[1].set(ylabel="prediction accuracy r (mean, SEM)", ylim=(0, None), title="Prediction accuracy, 12 electrodes")
ax[1].legend(frameon=False, fontsize=8)
fig.tight_layout()
plt.show()
#%% claim trf-late-positive-peak
rows = []
for k, w in TRF:
    g = w.mean(0)
    pk = nb.PEAK
    inner = [any(g[c, i] > g[c, i - 1] and g[c, i] > g[c, i + 1] and g[c, i] > 0 for i in pk) for c in range(4)]
    a, b = nb.peaks(g.mean(0))[1], nb.peaks(w)[1].mean()
    rows.append(dict(reading=lab_t(k), peak_of_each_condition=nb.peaks(g)[1].round(0), amplitudes=nb.peaks(g)[0].round(4), local_maximum=all(inner), a_mean_TRF_ms=round(float(a), 1), b_mean_of_latencies_ms=round(b, 1),
                     within_153_187=(bool(abs(a - 170) <= 17), bool(abs(b - 170) <= 17))))
print(pd.DataFrame(rows).to_string(index=False))
A0, L0 = nb.peaks(TRF[0][1])
edge = np.isin(L0, nb.LAG_MS[nb.PEAK[[0, -1]]])
print("main reading: individual latencies from", L0.min().round(1), "to", L0.max().round(1), "ms; at the window's edge:", int(edge.sum()), "of", edge.size, "; peaks not above zero:", int((A0 <= 0).sum()))
#%% claim trf-peak-latency-noise
_ = report(ptrf(1), "noise", 1, 1, N_TRF)
#%% claim trf-peak-amplitude-noise
_ = report(ptrf(0), "noise", -1, 4, N_TRF)
#%% claim trf-peak-no-nback-effect
print("AMPLITUDE")
_ = report(ptrf(0), "nback", 0, 4, N_TRF)
print("\nLATENCY (ms)")
_ = report(ptrf(1), "nback", 0, 1, N_TRF)
#%% claim entrainment-topography
rest = [i for i in range(64) if i not in FR]
rows = []
for k, o6, v in ENT:
    m = v[:, :, 0].mean((0, 1))
    per = v[:, :, 0].mean(1)
    rows.append(dict(reading=lab_t(k, o6), frontal12=m[FR].mean().round(4), other52=m[rest].mean().round(4), subjects_higher=f"{int((per[:, FR].mean(1) > per[:, rest].mean(1)).sum())} of {len(per)}", highest=" ".join(LAB[i] for i in np.argsort(-m)[:8])))
print(pd.DataFrame(rows).to_string(index=False))
m = ENT[0][2][:, :, 0].mean((0, 1))
print("main reading: range over the scalp", m.min().round(4), "to", m.max().round(4), "; of the 12 highest electrodes,", len(set(np.argsort(-m)[:12]) & set(FR)), "are among the 12")
fig, a = plt.subplots(figsize=(4, 3.4))
im, _ = mne.viz.plot_topomap(m, info, axes=a, show=False, cmap="Blues", vlim=(0, m.max()), mask=np.isin(np.arange(64), FR), contours=0)
fig.colorbar(im, ax=a, label="r", shrink=0.8)
a.set_title("Broadband prediction accuracy")
plt.show()
#%% claim broadband-entrainment-decreases-nback
_ = report(etab("broad"), "nback", -1, 4, N_ENT)
#%% md
**Speech list and noise level.** Each list was heard at one noise level only, so a noise effect on entrainment can come from the
lists as well as from the noise. The next cell takes the list as the unit, for the claims on noise below.
#%% code lists
by = np.full((len(A), 20, 2), np.nan)
for i, s in enumerate(A):
    r = nb.trial_r(s)
    for j, l in enumerate(lists):
        for t in np.where(s["list"] == l)[0]:
            by[i, j, (s["cond"][t] - 1) % 2] = r[t]
hi = np.array(["1-back high" in v for v in L.conditions])
li = np.nanmean(by, (0, 2))
print("broadband r per list (mean over subjects and n-back): low noise lists", np.sort(li[~hi]).round(3), "| high noise lists", np.sort(li[hi]).round(3))
t1 = stats.ttest_ind(li[~hi], li[hi])
print(f"low minus high with the 20 lists as the unit: {li[~hi].mean() - li[hi].mean():.4f}, t(18) = {t1.statistic:.2f}, p = {t1.pvalue:.3f}")
nbl = np.nanmean(by, 0)
t2 = stats.ttest_rel(nbl[:, 1], nbl[:, 0])
print(f"2-back minus 1-back within list: {np.mean(nbl[:, 1] - nbl[:, 0]):.4f}, t(19) = {t2.statistic:.2f}, p = {t2.pvalue:.4f}")
#%% claim broadband-entrainment-decreases-noise
_ = report(etab("broad"), "noise", -1, 4, N_ENT)
#%% claim broadband-entrainment-interaction
_ = report(etab("broad"), "inter", 1, 4, N_ENT)
v = etab("broad")[0][1]
d1, d2 = v[:, 0] - v[:, 2], v[:, 1] - v[:, 3]
ci = stats.t.interval(0.95, len(v) - 1, (d1 - d2).mean(), stats.sem(d1 - d2))
print(f"low minus high noise: 1-back {d1.mean():.4f} (p = {stats.ttest_1samp(d1, 0).pvalue:.3f}), 2-back {d2.mean():.4f} (p = {stats.ttest_1samp(d2, 0).pvalue:.3f}); difference {np.mean(d1 - d2):.4f}, 95% CI {ci[0]:.4f} to {ci[1]:.4f}")
#%% claim band-entrainment-above-noise-floor
BANDS3 = ["delta", "theta", "alpha"]
bi = [nb.BN.index(b) for b in BANDS3]


def draw(h, rng, n):
    """n permutations: each held-out trial gets a random nonmatching list. (subjects, n, 4, bands)"""
    return np.stack([np.stack([x[c][np.arange(len(x[c])), rng.integers(19, size=(n, len(x[c])))].mean(1) for c in nb.COND], 1) for x in h])[..., bi]


def compare(null, r):
    """The floors of O7 and whether r (subjects, 4, bands) is above them, by band."""
    q = lambda x: np.percentile(x, 97.5, axis=0)
    out = {}
    for name, mean4, each in (("O7a group mean", q(null.mean((0, 2))), q(null.mean(0))), ("O7b pooled subjects", q(null.mean(2).reshape(-1, 3)), q(null.reshape(-1, 4, 3)))):
        out[name, "mean of 4"] = (r.mean((0, 1)), mean4, r.mean((0, 1)) > mean4)
        out[name, "each"] = (r.mean(0).min(0), each.max(0), (r.mean(0) > each).sum(0))
    return out


def verdict(above, each):
    a = [x == 4 if each else bool(x) for x in above]
    al = above[2] > 0 if each else bool(above[2])
    return "reproduced" if a[0] and a[1] and not al else "partially" if a[0] or a[1] else "not"


N_PERM = 5000
sd = seeds("band-entrainment-above-noise-floor")
rows = []
r0 = {(k["clean"], k.get("o4"), k.get("o5"), o6): v[..., FR].mean(-1)[..., bi] for k, o6, v in ENT if "o4" in k}
for q in sd:
    for (nm, how), (r, fl, ab) in compare(draw(held["a"], np.random.default_rng(q), N_PERM), r0["a", "a", "a", "a"]).items():
        rows.append(dict(seed=q, floor=nm, compared=how, r=r.round(4), floor_r=fl.round(4), above=ab.tolist(), verdict=verdict(ab, how == "each")))
print("main reading of O1, O4, O5, O6. Values are delta, theta, alpha. For 'each', the lowest r and the highest floor of the four conditions, and the number of conditions above their own floor")
print(pd.DataFrame(rows).to_string(index=False))
rows = []
for (c, o4, o5, o6), r in r0.items():
    h = held[c] if (o4, o5) == ("a", "a") else [f.heldout(o4, o5) for f in floors[c]]
    for (nm, how), (rr, fl, ab) in compare(draw(h, np.random.default_rng(sd[0]), 1000), r).items():
        rows.append(dict(reading=f"O1{c} O4{o4} O5{o5} O6{o6}", floor=nm, compared=how, r=rr.round(4), floor_r=fl.round(4), above=ab.tolist(), verdict=verdict(ab, how == "each")))
t = pd.DataFrame(rows)
print("\nEvery reading (the floor averages r over trials in both readings of O6):")
print(t.groupby(["floor", "compared", "verdict"]).size().to_string())
print(t[t.compared == "mean of 4"].to_string(index=False))
again = nb.refit_all(floors["a"], sd[0] + 1, 1000)[..., bi]
print("\nVariant, the TRF itself also fitted on nonmatching pairs (1000 permutations, main reading):")
for (nm, how), (rr, fl, ab) in compare(again, r0["a", "a", "a", "a"]).items():
    print("  ", nm, how, "floor", fl.round(4), "above", ab.tolist(), verdict(ab, how == "each"))
#%% claim delta-entrainment-decreases-noise
_ = report(etab("delta"), "noise", -1, 4, N_ENT)
#%% claim delta-entrainment-decreases-nback
_ = report(etab("delta"), "nback", -1, 4, N_ENT)
#%% claim theta-entrainment-decreases-noise
_ = report(etab("theta"), "noise", -1, 4, N_ENT)
#%% claim theta-entrainment-decreases-nback
_ = report(etab("theta"), "nback", -1, 4, N_ENT)
print(f"\nnotebook run time: {(time.time() - started) / 60:.1f} min")
#%% md
@@BLOCKED@@
#%% md
@@SUMMARY@@
E
cat > dev.py <<'E'
# run the notebook's code against the reduced intermediates
import re,sys,pickle,io,contextlib,types,time
E='entries/hjortkjr-2018'; sys.path.insert(0,E)
import matplotlib; matplotlib.use('Agg')
if __name__=='__main__':
    import nback as nb, matplotlib.pyplot as plt
    nb.load_all=lambda: (pickle.load(open('../dev/S.pkl','rb')),nb.MD5)
    n=[0]
    def show(): n[0]+=1; plt.savefig(f'f{n[0]}.png',bbox_inches='tight'); plt.close('all')
    plt.show=show
    g={'__name__':'nbk'}
    for c in re.split(r'^#%% ',open('nbsrc.py').read(),flags=re.M)[1:]:
        h,b=c.split('\n',1)
        if h.startswith('md'): continue
        print('\n=====',h,flush=True); t=time.time(); exec(compile(b,h,'exec'),g); print('--',round(time.time()-t,1),'s')
E
time ../v/bin/python dev.py > dev.txt 2>&1; tail -5 dev.txt; wc dev.txt; date -u
```

```
real	3m9.636s
user	4m25.600s
sys	0m4.068s
O1a O4a O5a O6a reject>100uV 21 -0.0125 7.50 0.0130 -0.60   True
readings where the claimed effect is found: 16 of 16

notebook run time: 3.1 min
-- 0.0 s
  761  8145 55738 dev.txt
Sun Dec 27 06:42:55 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; head -c 28500 dev.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; tail -c +28501 dev.txt; ls *.png
```

```
===== code
streamed and reduced 22 files of Zenodo record 1158410 in 0 s
MD5 of DATA.zip: 0cef9e94fb5f6deec8ee5fec8ca54187 (the record gives 0cef9e94fb5f6deec8ee5fec8ca54187)
-- 1.2 s

===== code sanity
Fields: ['trial', 'trialinfo', 'time', 'label', 'fsample'] | channels: 70 same in all files: True
Last six channels: ['L_mastoid', 'R_mastoid', 'HEOG', 'VLEOG', 'VREOG', 'Audio_env']
Sampling rate: {128} Hz; largest irregularity of a time axis: 0.0 s; NaN values: 0
Trials per subject: {40} ; per condition: {(10, 10, 10, 10)}
First time stamp: {-2.0} s; last time stamp from 45.6484375 to 56.140625 s
Largest channel offset (mean of a trial): 128280 ; median SD of a scalp channel after the 0.5 Hz high-pass: 10.2 (consistent with microvolts, raw BioSemi offsets; the record states no unit)
Envelope range over the lists: -0.0056 to 0.1922

Distinct envelopes: 20 ; every subject has each of them twice: True
    list  trials                 conditions  after_onset_s  speech_span_s  mean_env
103b3c03      44   [1-back low, 2-back low]          48.67          47.01    0.0763
23ba66a8      44 [1-back high, 2-back high]          51.09          49.63    0.0786
30e3dd0c      44   [1-back low, 2-back low]          48.87          47.51    0.0753
352dbeed      44 [1-back high, 2-back high]          49.59          47.97    0.0764
[... 380 more lines not kept]
```

```
.0139, 0.0134, 0.0085, 0.0073]           True          156.2                   167.3   (True, True)
main reading: individual latencies from 109.4 to 257.8 ms; at the window's edge: 0 of 76 ; peaks not above zero: 0
-- 0.0 s

===== claim trf-peak-latency-noise
Main reading: O1a O4a O5a | means (SEM): 1-back low 160.8 (5.6); 2-back low 158.3 (6.3); 1-back high 180.1 (6.0); 2-back high 175.6 (8.2)
noise: difference 18.2977, F(1, 18) = 7.17, p = 0.0153, dz = 0.61; subjects with a negative difference 3 of 19; Shapiro-Wilk p of the differences 0.00
                 reading  n    diff     F        p   dz  holds
             O1a O4a O5a 19 18.2977  7.17 0.015000 0.61   True
             O1a O4a O5b 19 20.7648 25.03 0.000092 1.15   True
             O1a O4b O5a 19 18.0921  6.97 0.017000 0.61   True
             O1a O4b O5b 19 19.7368 29.21 0.000039 1.24   True
             O1b O4a O5a 22 24.5028 21.68 0.000140 0.99   True
             O1b O4a O5b 22 20.0639 31.69 0.000014 1.20   True
             O1b O4b O5a 22 24.5028 21.43 0.000140 0.99   True
             O1b O4b O5b 22 21.1293 36.60 0.000005 1.29   True
O1a O4a O5a files' clock 19 20.7648 26.69 0.000065 1.19   True
 O1a O4a O5a reject>80uV 14 23.4375 31.81 0.000081 1.51   True
O1a O4a O5a reject>100uV 21 17.6711  8.22 0.009500 0.63   True
readings where the claimed effect is found: 8 of 8
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; ../v/bin/python -c "
from PIL import Image
ims=[Image.open(f'f{i}.png').convert('RGB') for i in (1,2,3,4)]
W=max(i.width for i in ims);H=sum(i.height for i in ims);o=Image.new('RGB',(W,H),'white');y=0
for i in ims: o.paste(i,(0,y));y+=i.height
o.save('all.png')"
cat > ../t7.py <<'E'
import pickle,numpy as np
S=pickle.load(open('../dev/S.pkl','rb')); X=np.concatenate([s['erp'] for s in S]); C=np.triu(np.corrcoef(X),1)
for k in np.argsort(-C.ravel())[:4]:
  i,j=divmod(k,len(X)); print(i//40+1,i%40,j//40+1,j%40,C[i,j],np.ptp(X[i]),np.ptp(X[j]))
E
../v/bin/python ../t7.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b/all.png"
}
```

```
19 23 22 31 0.9192281723442889 324.43495380882507 127.80370442007789
10 35 17 28 0.913776012843195 218.09234279145764 180.98311453962117
10 35 22 22 0.9124546283603847 218.09234279145764 134.91266226572432
16 7 19 23 0.9119390671687024 136.46764524432623 324.43495380882507
Shell cwd was reset to
```

Result: no output.

**Agent**

The figures read well. Now I'm writing the conclusions, building the notebook, and starting the clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/b; cat > build.py <<'E'
import re, nbformat, yaml
from nbformat.v4 import *
E=''
s=open('nbsrc.py').read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('''X = np.stack([np.concatenate([e for e in s["erp"]]) for s in S])
R = np.corrcoef(X.reshape(-1, X.shape[1] // 40)) - np.eye(len(S) * 40)
print("\\nLargest correlation between any two trials (1-13 Hz, fronto-central, first 5 s):", round(R.max(), 3), "so no trial or subject is deposited twice")''',
'''X = np.diff(np.concatenate([s["erp"] for s in S]), 2, axis=1)
R = np.corrcoef(X) - np.eye(len(X))
print("\\nLargest correlation between any two of the", len(X), "trials (second difference of the 1-13 Hz fronto-central EEG, first 5 s):", round(R.max(), 3), "; a trial deposited twice would give 1")''')
rep('[round(m[0]["p"], 4) for m in main]','[round(float(m[0]["p"]), 4) for m in main]')
rep('[round(p[0]["p"], 4) if p else','[round(float(p[0]["p"]), 4) if p else')
rep('p = {t1.pvalue:.3f}")\nnbl','p = {t1.pvalue:.2g}")\nnbl')
rep('p=float(f"{a[\'p\']:.2g}")','p=f"{a[\'p\']:.2g}"')
rep('differences {stats.shapiro(d).pvalue:.2f}','differences {stats.shapiro(d).pvalue:.2g}')
C=yaml.safe_load(open(E+'claims/hjortkjr-2018.yaml'))['claims']
ST={c['id']:c for c in C}
A="Reproduced, on an assumption"
OUT={
'behaviour-dprime-lower-2back':'Blocked: data missing','behaviour-dprime-no-noise-effect':'Blocked: data missing','behaviour-2back-declines-over-trial':'Blocked: data missing',
'pupil-dilation-time-course':'Blocked: data missing','pupil-larger-2back':'Blocked: data missing','pupil-no-noise-effect':'Blocked: data missing',
'alpha-oz-decreases-2back':'Reproduced','alpha-nback-cluster':'Reproduced','theta-afz-increases-2back':'Reproduced','theta-rises-at-trial-start':A,'theta-no-clusters':A,
'alpha-no-noise-effect':'Reproduced','theta-no-noise-effect':A,'no-2back-specific-decline-in-power-or-pupil':A+' (EEG part only)','trf-late-positive-peak':'Reproduced','trf-peak-latency-noise':'Reproduced',
'trf-peak-amplitude-noise':'Reproduced','trf-peak-no-nback-effect':A,'entrainment-topography':'Reproduced','broadband-entrainment-decreases-nback':'Reproduced','broadband-entrainment-decreases-noise':'Reproduced',
'broadband-entrainment-interaction':'Not reproduced','band-entrainment-above-noise-floor':'Partially reproduced, on an assumption','delta-entrainment-decreases-noise':'Reproduced','delta-entrainment-decreases-nback':A,
'theta-entrainment-decreases-noise':A,'theta-entrainment-decreases-nback':'Reproduced','clean-envelope-predicts-better-than-noisy':'Blocked: data missing'}
assert set(OUT)==set(ST)
RES={
'alpha-oz-decreases-2back':"Alpha power at Oz is lower in 2-back, by 0.115 of the subject's mean power (F(1, 18) = 11.11, p = 0.0037, 16 of 19 subjects). All 16 readings and the three variants find it. The paper's F is larger (30.15).",
'alpha-no-noise-effect':"No effect of noise on alpha power at Oz: F(1, 18) = 0.69, p = 0.42, a difference of 0.017. It is absent in all 16 readings.",
'theta-afz-increases-2back':"Theta power at AFz is higher in 2-back, by 0.093 (F(1, 18) = 10.88, p = 0.0040, 12 of 19 subjects). All 16 readings and the three variants find it. The F equals the paper's 10.88 to two decimals; since the cleaning differs from the paper's, that is taken as chance.",
'theta-no-noise-effect':"With the automatic cleaning there is no effect of noise on theta power at AFz (F(1, 18) = 0.00, p = 0.96, difference 0.0009), in all eight readings. With no cleaning and all 22 subjects (O1b), theta is lower in high noise (difference -0.050, p = 0.0013), so the absence rests on cleaning the data, as the paper did.",
'alpha-nback-cluster':"One negative cluster of 39 electrodes covers posterior (16) and central (14) sites, P = 0.0016 (0.0004 to 0.0016 over five seeds). Every reading, both neighbourhoods and the one-sided threshold give a cluster with P of 0.0020 or less that includes both regions.",
'theta-no-clusters':"No cluster reaches P < 0.01 for n-back (smallest P = 0.023, at Fpz and AFz; 0.021 to 0.026 over five seeds) or noise (no electrode passes the threshold) with the automatic cleaning, in any of its readings. With no cleaning (O1b) the noise effect has a frontal cluster (21 electrodes, P = 0.0014), so the outcome rests on cleaning the data, as the paper did.",
'theta-rises-at-trial-start':"In both n-back levels the first window (0.86 and 0.87 of the mean) is below the window ending at 10 s (0.98 and 0.98) and the mean over 5 to 45 s (0.95 and 1.04), under both readings of the first window. 15 of 19 subjects show the rise at each level. Without cleaning (O1b) the window centred on speech onset is higher than the later ones, so the outcome rests on the cleaning. Theta is also high in the window before the noise starts (1.16 and 1.12).",
'no-2back-specific-decline-in-power-or-pupil':"Neither theta at AFz nor alpha at Oz falls more over the trial in 2-back than in 1-back: 32 comparisons, smallest p = 0.137. The main reading's slopes differ by -0.061 (theta, p = 0.40) and -0.031 (alpha, p = 0.48) over 40 s. Pupil size could not be tested, as the record has none.",
'trf-late-positive-peak':"Each condition's TRF has a positive peak, at 148 to 164 ms. The peak of the TRF averaged over conditions is at 156.2 ms and the mean of the individual latencies is 168.7 ms. Both are within 153 to 187 ms, in every reading.",
'trf-peak-latency-noise':"The peak is later in high noise, by 18.3 ms (F(1, 18) = 7.17, p = 0.015; 3 of 19 subjects go the other way). All eight readings find it. The differences are not normally distributed in the main reading (Shapiro-Wilk p < 0.01).",
'trf-peak-amplitude-noise':"The peak is smaller in high noise (difference -0.0042, F(1, 18) = 19.08, p = 0.0004, 16 of 19 subjects). All eight readings find it.",
'trf-peak-no-nback-effect':"N-back level changes neither the peak's amplitude (F(1, 18) = 1.32, p = 0.27) nor its latency (F(1, 18) = 0.30, p = 0.59). For latency all eight readings agree. For amplitude six of eight do; with the identity penalty and averaged TRFs (O4b with O5b) the amplitude is smaller in 2-back (p = 0.026). The outcome rests on the main reading of O4 and O5.",
'entrainment-topography':"Prediction accuracy is higher at the 12 electrodes (r = 0.073) than at the other 52 (0.049), in all 19 subjects and every reading. The highest values are at FC3, FC1, FC5, C3 and FCz.",
'broadband-entrainment-decreases-nback':"Broadband r is lower in 2-back, by 0.0116 (F(1, 18) = 16.06, p = 0.0008, 15 of 19 subjects), in all 16 readings.",
'broadband-entrainment-decreases-noise':"Broadband r is lower in high noise, by 0.0153 (F(1, 18) = 12.26, p = 0.0025, 14 of 19 subjects), in all 16 readings. With the lists as the unit the difference is 0.0176 (p = 0.0001), so it is larger than the variation between lists. As no list was heard at both levels, the data cannot fully separate the noise from the lists.",
'broadband-entrainment-interaction':"There is no interaction: F(1, 18) = 0.23, p = 0.64, and none of the 16 readings has p < 0.05. The noise effect is 0.0165 in 1-back and 0.0141 in 2-back; the difference, 0.0023, has the claimed sign and a 95% interval of -0.0078 to 0.0124.",
'band-entrainment-above-noise-floor':"Delta (r = 0.078) and theta (0.065) are above the noise floor under every reading. Alpha is not clearly below it. The group mean r of alpha (0.0143) is above the 97.5th percentile of the group mean under permutation (0.0031), and so is each condition. It is under the floor only when the floor is that of single subjects' r: for each condition always (floor 0.030), for the mean of the four conditions at the margin (floor 0.014). The group level is adopted, as the claim is about group means, which makes the claim partially reproduced. The five seeds agree.",
'delta-entrainment-decreases-noise':"Delta r is lower in high noise, by 0.0180 (F(1, 18) = 14.81, p = 0.0012, 15 of 19 subjects), in all 16 readings.",
'delta-entrainment-decreases-nback':"Delta r is lower in 2-back, by 0.0125 (F(1, 18) = 4.94, p = 0.039, 14 of 19 subjects). It is close to the threshold: p = 0.052 to 0.061 when r is computed over joined trials (O6b), and p = 0.11 to 0.14 without cleaning (O1b). The direction is the same in all 16 readings, and four pass. The outcome rests on the main reading.",
'theta-entrainment-decreases-noise':"Theta r is lower in high noise, by 0.0170 (F(1, 18) = 4.67, p = 0.044, 12 of 19 subjects). It is close to the threshold: ten of 16 readings pass, and the six that do not have p = 0.054 to 0.072. The direction is the same in all. The outcome rests on the main reading.",
'theta-entrainment-decreases-nback':"Theta r is lower in 2-back, by 0.0131 (F(1, 18) = 7.02, p = 0.016, 13 of 19 subjects), in all 16 readings.",
}
title={}
table="| Claim | Status |\n|---|---|\n"+"\n".join(f"| {c} | {'blocked, data missing' if o.startswith('Blocked') else 'tested'} |" for c,o in OUT.items())
T={}
T['HEADER']=f"""# Reproducing Hjortkjaer et al. (2018) from Zenodo record 1158410

**Paper.** Hjortkjaer J, Marcher-Rorsted J, Fuglsang SA, Dau T (2018). Cortical oscillations and entrainment in speech
processing during working memory load. *European Journal of Neuroscience*.
[doi:10.1111/ejn.13855](https://doi.org/10.1111/ejn.13855). The claims file was written from the full text in Europe PMC
(PMC7155003) and the published peer review file, whose author responses give details of the methods ("Response" below).

**Dataset.** [Zenodo 1158410](https://zenodo.org/records/1158410), doi:10.5281/zenodo.1158410, record 1158410. It is the
record the paper names and the only version of the deposit. It holds one file, `DATA.zip` (3.2 GB, MD5
0cef9e94fb5f6deec8ee5fec8ca54187), with one MATLAB file per subject. The zip is streamed in full and its MD5 checked.

**What it holds.** For 22 subjects, 40 trials each of raw EEG (64 scalp channels, mastoids, EOG) and the envelope of the
clean speech, at 128 Hz, with a condition code. There are no button presses, pupil sizes, noise or noisy speech.

**Readings.** The claims file lists the details the paper leaves open as O1 to O7, with the readings it allows. Every
reading is run. The main reading is (a) of each. Under O1 that is automatic cleaning in place of the cleaning by eye.
Where the readings give different outcomes, the outcome is the main reading's and is marked as resting on an assumption.
Condition means are given over the 19 subjects left after cleaning.

**Random numbers.** Only the cluster tests and the noise floor draw them. Seeds are `zlib.crc32(b"hjortkjr-2018/<claim id>")`,
and that plus 1000 to 4000.

{table}
"""
T['CLOCK']="""Time 0 of the files is the onset of the noise: the EEG has a large evoked response there, larger in high noise. The
speech envelope starts 1.51 s later in every trial, which matches the 1.5 s of noise the paper describes. So "5 to 45 s" of
speech is 6.5 to 46.5 s on the files' clock. This notebook counts from the envelope's onset; a variant counts from the
files' 0. In every subject the EEG is predicted better by the trial's own envelope than by those of other lists (smallest z
is 6.1), so EEG, envelope and trial order agree. The response at noise onset fits the noise codes at group level. No independent record
of the n-back level exists in the files, so that code is taken as given.

### What is wrong or missing in the files

The next cells each show one point and can be run alone (they stream one subject's file)."""
T['FINDINGS']="""The epochs begin 3.5 s before the speech where the paper's begin 5 s before, and time 0 is not explained. The files
have no record of the channels, components, trials and subjects the paper rejected. In subject 7, five neighbouring
electrodes carry the same fast noise, about 60 times the size of the other channels' sample differences; P2 is flagged as bad in 12 of the 22 subjects (table
below). Each speech list was used at one noise level only."""
T['CLEANING']="""The counts come close to the paper's, and the same number of subjects is left. Whether they are the same subjects cannot
be known. Two things differ. Fewer trials are rejected in 2-back than in 1-back (p = 0.02), where the paper finds no
difference. And trials with under 25% of the targets detected cannot be found, as there are no button presses. O1b, with no
rejection, has equal trial numbers."""
T['BLOCKED']="""## Claims that could not be tested

The record has no button presses, so the three behavioural claims are blocked (`data_missing`). It has no pupil sizes,
which blocks the three pupil claims. It has no recording of the noise or of the mixture that the listeners heard, and the noise differed on
every trial, so the noisy envelope of `clean-envelope-predicts-better-than-noisy` cannot be made. A search of Zenodo for
the authors' other records found none of these data, and the paper names no other archive."""
rows="\n".join(f"| {c} | {o} |" for c,o in OUT.items())
T['SUMMARY']=f"""## Summary

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

**How this differs from the paper.**
- Cleaning is automatic, with thresholds set on the paper's counts. The paper cleaned by eye and does not name the channels,
  components, trials or subjects removed.
- Trials with few detected targets are not removed, as the behaviour is missing.
- Speech runs to at most 44.1 and 44.9 s after onset in two lists, so their last windows are missing.
- The filters, the electrode template and the ICA algorithm (Picard, which maximises the infomax likelihood) are standard
  choices.
- On the template, 40 mm gives 3.8 neighbours per electrode where the paper has 7.6. A 60 mm neighbourhood (8.1) gives the same clusters.

**What was found about the dataset.**
- It is complete for the EEG and clean envelopes it describes, and it supports most of the EEG findings.
- The behaviour, the pupil sizes and the noisy speech are not in it.
- The data are raw, with no list of what the paper rejected.
- Time 0 is the noise onset, which is not documented. Speech starts at 1.51 s.
- P2 and its neighbours are bad in many subjects, which is not documented.
- Every speech list belongs to one noise level, so effects of noise are also differences between lists."""
cells=[]
def tidy(b): return b.strip('\n')
for c in re.split(r'^#%% ',s,flags=re.M)[1:]:
    h,b=c.split('\n',1); h=h.split(); b=tidy(b)
    if h[0]=='md':
        b=re.sub(r'@@(\w+)@@',lambda m:T[m[1]],b); cells.append(new_markdown_cell(b)); continue
    if h[0]=='claim':
        q=ST[h[1]]
        cells.append(new_markdown_cell(f"### {h[1]}\n\nClaim: {q['statement']}\n\nPaper ({q['source']}): \"{q['quote']}\""))
        x=new_code_cell(b); x.metadata['tags']=['claim:'+h[1]]; cells.append(x)
        cells.append(new_markdown_cell(f"**Result: {OUT[h[1]].lower()}.** {RES[h[1]]}")); continue
    x=new_code_cell(b)
    if len(h)>1: x.metadata['tags']=[h[1]]
    cells.append(x)
n=new_notebook(cells=cells); n.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
for i,c in enumerate(n.cells): c['id']=f'c{i:03d}'
nbformat.write(n,E+'entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb')
import json; json.dump(dict(OUT=OUT,RES=RES),open('out.json','w'))
rd="\n".join(f"| {ST[c]['statement']} | {o} |" for c,o in OUT.items())
open(E+'entries/hjortkjr-2018/README.md','w').write(f"""# Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018) from Zenodo record 1158410

Tests the findings of [Hjortkjaer et al. (2018)](https://doi.org/10.1111/ejn.13855) on
[Zenodo 1158410](https://zenodo.org/records/1158410), which holds raw EEG and clean speech envelopes of 22 listeners who did a
1-back or 2-back task on spoken numbers in low or high noise.

| Claim | Outcome |
|---|---|
{rd}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper cleaned the EEG by eye and does not list what it removed. Here the cleaning is automatic, with thresholds set to
give the paper's counts before any claim was tested. "On an assumption" means that another reading of the paper's methods
gives a different outcome.

Checks made on the data: the file's MD5, channel names, sampling rate, trial and condition counts, repeated trials, the
envelope of each speech list, the evoked response at noise onset, and, for each subject, that the EEG follows the envelope of
its own trial. The record of the attempt, with reasons and findings, is
[`attempts/hjortkjr-2018-01.yaml`](../../attempts/hjortkjr-2018-01.yaml).

- `reproduce_hjortkjr_2018.ipynb`: the analysis. Most of its run time is streaming and cleaning the EEG.
- `nback.py`: streams the zip, cleans each subject, and computes band power, TRFs, prediction accuracy, the noise floor and
  the statistics. Other notebooks on this record can import it.
""")
E
../v/bin/python build.py && cd - && (time python tools/entry.py all entries/hjortkjr-2018) 2>&1 | tail -15; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/b/build.py", line 147, in <module>
    nbformat.write(n,E+'entries/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb')
    ^^^^^^^^^^^^^^
AttributeError: 'int' object has no attribute 'write'
Sun Dec 27 06:44:13 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/b; sed -i 's/^from nbformat.v4 import \*/from nbformat.v4 import new_notebook,new_markdown_cell,new_code_cell/' build.py; ../v/bin/python build.py && cd - && python tools/entry.py check entries/hjortkjr-2018; (time python tools/entry.py all entries/hjortkjr-2018) 2>&1 | tail -15; date -u
```

```
0 error(s)
Installed kernelspec registry-hjortkjr-2018 in executed/hjortkjr-2018/.venv/share/jupyter/kernels/registry-hjortkjr-2018
0 error(s)
pass  reproduce_hjortkjr_2018.ipynb  (684 s)

real	11m40.486s
user	28m22.136s
sys	2m47.689s
Sun Dec 27 06:56:08 UTC 2026
```

**Agent**

The clean run passes in 11.4 minutes. I'm comparing its outputs with the conclusions I wrote from the development run.

**Agent calls Bash**

```bash
cat > $TMPDIR/ex.py <<'E'
import nbformat,sys
n=nbformat.read('executed/hjortkjr-2018/reproduce_hjortkjr_2018.ipynb',4)
for c in n.cells:
    if c.cell_type=='code':
        t=''.join(o.get('text','') for o in c.outputs)
        print('=====',c.metadata.get('tags')); print(t)
        if any(o.get('name')=='stderr' for o in c.outputs): print('STDERR above')
E
python $TMPDIR/ex.py > $TMPDIR/ex.txt; cd $TMPDIR
# numeric comparison against dev output
norm(){ grep -v -E '^(--|=====|streamed|notebook run)' $1 | sed 's/np.float64(\([^)]*\))/\1/g' | grep -v '^ *$'; }
diff <(norm b/dev.txt) <(norm ex.txt) | head -90 | cut -c1-230; grep -n -E "streamed|run time|MD5|STDERR|Largest corr" ex.txt; ls -la executed/hjortkjr-2018
```

```
31c31
< Largest correlation between any two trials (1-13 Hz, fronto-central, first 5 s): 0.919 so no trial or subject is deposited twice
---
> Largest correlation between any two of the 880 trials (second difference of the 1-13 Hz fronto-central EEG, first 5 s): 0.821 ; a trial deposited twice would give 1
110,118c110,118
<              O1a O2a O3ai 19 -0.1151 11.11 0.00370 -0.76   True
<             O1a O2a O3aii 19 -0.1144 11.36 0.00340 -0.77   True
<              O1a O2a O3bi 19 -0.1165  5.68 0.02800 -0.55   True
<             O1a O2a O3bii 19 -0.1175  5.76 0.02700 -0.55   True
<              O1a O2b O3ai 19 -0.1189 12.19 0.00260 -0.80   True
<             O1a O2b O3aii 19 -0.1178 12.24 0.00260 -0.80   True
<              O1a O2b O3bi 19 -0.1237  6.65 0.01900 -0.59   True
<             O1a O2b O3bii 19 -0.1239  6.64 0.01900 -0.59   True
<              O1b O2a O3ai 22 -0.1190 14.57 0.00100 -0.81   True
---
>              O1a O2a O3ai 19 -0.1151 11.11  0.0037 -0.76   True
>             O1a O2a O3aii 19 -0.1144 11.36  0.0034 -0.77   True
>              O1a O2a O3bi 19 -0.1165  5.68   0.028 -0.55   True
>             O1a O2a O3bii 19 -0.1175  5.76   0.027 -0.55   True
>              O1a O2b O3ai 19 -0.1189 12.19  0.0026 -0.80   True
[... 82 more lines not kept]
```

**Agent**

The clean run gives the same numbers as development, down to the last digit. Now the attempt record.

**Agent calls Bash**

```bash
grep -n -E "Shapiro.*p of the" $TMPDIR/ex.txt | sed -n '9p' | cut -c1-260; grep -n "20 lists as" $TMPDIR/ex.txt
cat > $TMPDIR/b/rec.py <<'E'
import json,yaml,textwrap
E=''
d=json.load(open('out.json')); OUT,RES=d['OUT'],d['RES']
NBK='reproduce_hjortkjr_2018.ipynb'
CLEAN="O1. The paper cleaned by eye and lists nothing it removed (EEG data pre-processing, paragraph 2). Automatic rules stand in for the eye, with thresholds set on the paper's counts before any claim was tested. They give 2.3 bad channels, 4.4 components and 7.2 rejected trials per subject and leave 19 subjects (paper 2.4, 4.2, 7.6 and 19). Trials with under 25% of targets detected could not be removed, as there are no button presses."
AS="Assumed. The main reading, automatic cleaning with 19 subjects (O1a), is adopted because the paper analysed cleaned data from 19 subjects. "
CLK="Speech onset is taken as the onset of the envelope, 1.51 s after time 0 of the files, following 'epoched from 5 s before the onset of the speech stimulus to 45 s after the speech onset' (EEG data pre-processing, paragraph 1). Taking the files' time 0 gives the same outcome."
PW="Power is normalized per electrode over 5 to 45 s (O3a, i) in windows inside 5 to 45 s (O2a). The other readings of O2 and O3 were run."
TR="Main reading of O4 to O6 where they apply (derivative penalty, joined trials, r averaged over trials). The other readings were run."
SRC="Two of the 20 lists end 44.1 and 44.9 s after speech onset, so their trials stop short of 45 s."
LST="Each speech list was heard at one noise level only, so the noise effect is also a difference between two sets of ten lists."
Q={
'theta-no-noise-effect':"Question for the authors. Which channels, components, trials and subjects were removed?",
'theta-no-clusters':"Question for the authors. Which channels, components, trials and subjects were removed?",
'theta-rises-at-trial-start':"Question for the authors. Which channels, components, trials and subjects were removed, and which window of Figure 3A is the first?",
'no-2back-specific-decline-in-power-or-pupil':"Question for the authors. What comparison is behind this statement? The paper names none.",
'trf-peak-no-nback-effect':"Question for the authors. Was the quadratic penalty the first-derivative one of FindTRF.m or the identity, and were TRFs fitted on joined trials or averaged over trials?",
'band-entrainment-above-noise-floor':"Question for the authors. Is the noise floor the 97.5th percentile of the group mean or of single subjects' (or trials') r, how many permutations were made, and was the TRF refitted on the nonmatching envelopes?",
'delta-entrainment-decreases-nback':"Question for the authors. Was r averaged over held-out trials or computed over them joined, and what was removed in cleaning?",
'theta-entrainment-decreases-noise':"Question for the authors. Were TRFs fitted on joined trials or averaged over trials, and was r averaged over held-out trials?",
}
ASS={
'theta-no-noise-effect':AS+"Without cleaning (O1b, 22 subjects) theta is lower in high noise, p = 0.0013, and the claim would not be reproduced.",
'theta-no-clusters':AS+"Without cleaning (O1b) the noise effect has a frontal cluster with P = 0.0014 and the claim would not be reproduced.",
'theta-rises-at-trial-start':AS+"Without cleaning (O1b) the first window centred on speech onset is above the later ones.",
'no-2back-specific-decline-in-power-or-pupil':"Assumed. The paper names no test. The change over 5 to 45 s, as a linear slope or last minus first quarter, is compared between n-back levels by ANOVA, as the criterion has it.",
'trf-peak-no-nback-effect':"Assumed. The derivative penalty (O4a) is adopted as the default of the toolbox the Methods link, and joined trials (O5a) as the plain reading of 'fitted separately on the data from each subject in each of the four experimental conditions'. With O4b and O5b together the amplitude is smaller in 2-back, p = 0.026.",
'band-entrainment-above-noise-floor':"Assumed. The floor is taken at the level of the group mean (O7a), because the claim compares group means with it. The paper says only 'The 97.5% percentile of the chance distribution was defined as the noise floor'. With the floor of single subjects' r for each condition (O7b) the claim would be reproduced.",
'delta-entrainment-decreases-nback':AS+"r is averaged over held-out trials (O6a), as in the toolbox's demonstration. With r over joined trials p is 0.052 to 0.061, and without cleaning 0.11 to 0.14, so the claim would not be reproduced.",
'theta-entrainment-decreases-noise':"Assumed. Joined training trials (O5a) and r averaged over held-out trials (O6a) are adopted, the first as the plain reading of the Methods and the second as in the toolbox's demonstration. Six of 16 readings have p from 0.054 to 0.072, and with those the claim would not be reproduced.",
}
POWERC={'alpha-oz-decreases-2back','alpha-no-noise-effect','theta-afz-increases-2back','theta-no-noise-effect','alpha-nback-cluster','theta-no-clusters','theta-rises-at-trial-start','no-2back-specific-decline-in-power-or-pupil'}
BL={}
for c in OUT:
    if c.startswith('behaviour'): BL[c]="The record holds no button presses or other behavioural data. Its files have the fields trial, trialinfo, time, label and fsample only, and the 70 channels are EEG, mastoids, EOG and the speech envelope. The paper names no other archive, and a search of Zenodo for the authors' records found none with these data."
    if c.startswith('pupil'): BL[c]="The record holds no pupil sizes (70 channels, EEG, mastoids, EOG and the speech envelope). The paper names no other archive, and a search of Zenodo for the authors' records found none with these data."
BL['clean-envelope-predicts-better-than-noisy']="The record holds the envelope of the clean speech only. The test needs the noise or the mixture of each trial, and 'Different speech-shaped noise tokens were used in every trial'. Neither these nor the speech audio, from which a mixture could be simulated, are in the record or in another record of the authors on Zenodo."
oc=[]
for c,o in OUT.items():
    if o.startswith('Blocked'): oc.append(dict(claim=c,outcome='blocked',blocked_by='data_missing',notes=BL[c])); continue
    r=dict(claim=c,outcome={'R':'reproduced','P':'partially_reproduced','N':'not_reproduced'}[o[0]],notebook=NBK,output='claim:'+c)
    if c=='trf-late-positive-peak': r['measured']=156.2
    if c in ASS: r['assumed']=True
    n=RES[c].replace(': F(',', F(').replace(': p = ',', p = ').replace(': 32',', 32')
    if 'noise' in c and 'entrainment-decreases-noise' in c and 'broadband' not in c: n+=" No list was heard at both noise levels, so noise and lists cannot be fully separated."
    if c in Q: n+=' '+Q[c]
    r['notes']=n
    dv=([ASS[c]] if c in ASS else [])+[CLEAN,CLK]+([PW] if c in POWERC else [TR])
    if 'cluster' in c: dv.append("On the BioSemi template 40 mm gives 3.8 neighbours per electrode, where the paper reports 7.6. A 60 mm neighbourhood (8.1) gives the same outcome.")
    if c.startswith('no-2back'): dv.append("Pupil size is not in the record, so only theta and alpha power were tested. The behavioural decline the claim refers to could not be tested either.")
    if c in('trf-peak-latency-noise','trf-peak-amplitude-noise','broadband-entrainment-decreases-noise','delta-entrainment-decreases-noise','theta-entrainment-decreases-noise'): dv.append(LST)
    dv.append(SRC); r['deviations']=dv
    oc.append(r)
F=[
dict(kind='data_missing',about='data',severity='major',notebook=NBK,output='finding-raw-uncleaned',statement="The behavioural data (button presses) and the pupil sizes of 15 subjects that the paper analyses are not in the record. The files hold EEG, mastoid and EOG channels, the clean speech envelope and a condition code. Six claims cannot be tested, nor can the paper's rule that removes trials with under 25% of targets detected be applied."),
dict(kind='data_missing',about='data',severity='major',notebook=NBK,output='sanity',statement="The record has the envelope of the clean speech only. The noise, the noisy mixture and the audio are missing, so the paper's comparison of clean and noisy envelopes cannot be tested."),
dict(kind='metadata_insufficient',about='data',severity='major',notebook=NBK,output='finding-raw-uncleaned',statement="The EEG is raw apart from resampling (offsets up to about 128,000 in the units of the file, no re-referencing), with all 22 subjects and 40 trials each. Nothing says which channels, components and trials the paper removed, which three subjects it excluded, or which subject had noisy mastoids. The effects near the threshold depend on this cleaning."),
dict(kind='metadata_insufficient',about='data',severity='minor',notebook=NBK,output='finding-time-zero',statement="The record does not say what time 0 is. It is the onset of the noise, where the EEG has a large evoked response. The speech starts at 1.51 s in every trial, so the paper's 5 to 45 s after speech onset is 6.5 to 46.5 s in data.time. The epochs start 3.5 s before the speech, where the paper's start 5 s before it."),
dict(kind='metadata_insufficient',about='data',severity='minor',notebook=NBK,output='finding-shared-noise',statement="Bad electrodes are not marked. P2 is flagged as bad by this attempt's rules in 12 of 22 subjects. In subject 7, P2, POz, P4, PO4 and O2 carry the same fast noise (r = 0.9999 between sample differences, about 60 times the size in other channels), so these electrodes hold little usable signal without cleaning."),
dict(kind='selection_undocumented',about='paper',statement="Each of the 20 speech lists was presented at one noise level only, ten at each, the same in all 22 subjects. The paper says that the same lists were used at both n-back levels but not that lists and noise level go together. Every effect of noise is therefore also a difference between two sets of lists. Broadband entrainment differs between the sets by more than lists vary within them (0.0176, p = 0.0001 with lists as the unit)."),
dict(kind='methods_unavailable',statement="Questions for the authors on the cleaning. Which channels, components, trials and subjects were removed, and which subject had noisy mastoids? The absence of a noise effect on theta power, the absence of theta clusters, the rise of theta at the trial start and the effect of n-back on delta entrainment hold with automatic cleaning and not without cleaning."),
dict(kind='methods_unavailable',statement="Questions for the authors on the TRFs. Was the quadratic penalty the first-derivative one that FindTRF.m applies by default or the identity? Were the trials joined for one fit or fitted one by one and averaged? Was r averaged over held-out trials or computed over them joined? The effect of n-back on delta entrainment, that of noise on theta entrainment and the absence of an n-back effect on the TRF peak's amplitude change with these choices."),
dict(kind='methods_unavailable',statement="Question for the authors on the noise floor. At what level is the 97.5th percentile taken (the group mean, single subjects or trials), with how many permutations, and was the TRF refitted on nonmatching envelopes? Alpha entrainment is above a floor for the group mean and below one for single subjects in each condition."),
dict(kind='methods_unavailable',statement="The paper's analysis code is not public. The address the Methods give for the TRF code no longer serves it, and the toolbox it led to holds general functions only."),
dict(kind='paper_inconsistency',statement="The cluster test is said to use neighbours within 40 mm, on average 7.6 electrodes. On the BioSemi 64 template (95 mm sphere) 40 mm gives 3.8 neighbours on average, and about 60 mm is needed for 7.6. The outcomes are the same with both."),
]
rec=dict(schema_version=3,id='hjortkjr-2018-01',datasets=[dict(archive='zenodo',id='1158410',version='1158410',doi='10.5281/zenodo.1158410',relation='primary')],paper='doi:10.1111/ejn.13855',date=__import__('datetime').date(2026,12,27),entry='hjortkjr-2018',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52065276563')),
 inputs=[dict(what="Default form of the ridge penalty (first derivative, lambda not divided by the number of samples) and per-call standardization, read from FindTRF.m of the Telluride Decoding Toolbox, which the Methods link. No data were taken from it.",source='https://github.com/Neuromorphs/telluride-decoding-toolbox at commit 4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f')],
 outcomes=oc,findings=F)
class D(yaml.SafeDumper): 
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
yaml.dump(rec,open(E+'attempts/hjortkjr-2018-01.yaml','w'),Dumper=D,sort_keys=False,width=100,allow_unicode=True)
E
cd $TMPDIR/b && ../v/bin/python rec.py && cd - >/dev/null; python tools/entry.py all entries/hjortkjr-2018 | tail -4; python tools/entry.py handover entries/hjortkjr-2018; ls executed/hjortkjr-2018/handover
grep -n -i -E "—|\brather\b" entries/hjortkjr-2018/* attempts/hjortkjr-2018-01.yaml | grep -v lock | head; grep -n -E "^ +(notes|statement): .*[^ ]: " attempts/hjortkjr-2018-01.yaml | head; grep -c assumed attempts/hjortkjr-2018-01.yaml; grep -E "outcome:" attempts/hjortkjr-2018-01.yaml | sort | uniq -c; git status --short; date -u
```

```
478:nback: difference -0.0116, F(1, 18) = 16.06, p = 0.0008, dz = -0.92; subjects with a negative difference 15 of 19; Shapiro-Wilk p of the differences 0.64
503:low minus high with the 20 lists as the unit: 0.0176, t(18) = 4.94, p = 0.00011
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
wrote executed/hjortkjr-2018/handover
hjortkjr-2018.yaml
nback.py
reproduce_hjortkjr_2018.ipynb
grep: entries/hjortkjr-2018/__pycache__: Is a directory
8
      7 outcome: blocked
      1 outcome: not_reproduced
      1 outcome: partially_reproduced
     19 outcome: reproduced
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 14,32p attempts/hjortkjr-2018-01.yaml; python tools/entry.py check entries/hjortkjr-2018 2>&1 | head; python -c "import yaml;yaml.safe_load(open('attempts/hjortkjr-2018-01.yaml'))" 2>&1 | tail -5
```

```
kind: agent
accountable:
name: CatalystNeuro
agent:
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-20
runner:
platform: GitHub Actions
url: https://github.com/encorescience/encore-registry/actions/runs/52065276563
inputs:
-
what: Default form of the ridge penalty (first derivative, lambda not divided by the number of samples)
and per-call standardization, read from FindTRF.m of the Telluride Decoding Toolbox, which the Methods
link. No data were taken from it.
source: https://github.com/Neuromorphs/telluride-decoding-toolbox at commit 4d64f96b4d0ca3932ad56fe2a31558c4b8510c5f
outcomes:
-
claim: behaviour-dprime-lower-2back
error: attempts/hjortkjr-2018-01.yaml: not valid YAML: while scanning a simple key
[... 9 more lines not kept]
```

**Agent**

My YAML writer dropped the indentation; that's a one-word fix.

**Agent calls Bash**

```bash
cd $TMPDIR/b && sed -i 's/super().increase_indent(flow,True)/super().increase_indent(flow,False)/' rec.py && ../v/bin/python rec.py; cd - >/dev/null; rm -rf entries/hjortkjr-2018/__pycache__
python tools/entry.py all entries/hjortkjr-2018 | tail -4; python tools/entry.py handover entries/hjortkjr-2018
sed -n 1,40p attempts/hjortkjr-2018-01.yaml; grep -n -A30 "claim: theta-no-clusters" attempts/hjortkjr-2018-01.yaml; ls entries/hjortkjr-2018; python -c "
import nbformat;n=nbformat.read('executed/hjortkjr-2018/handover/reproduce_hjortkjr_2018.ipynb',4);print(sum('Result:' in c.source for c in n.cells),any('## Summary' in c.source for c in n.cells))"; python -m pytest -q tests/test_build_site.py 2>&1 | tail -3
```

```
0 error(s)
pass  reproduce_hjortkjr_2018.ipynb  (684 s, reused)
reused the executed copies of 2026-12-27 06:56 UTC: nothing the run reads has changed since (hash 10f9cc6b0a77). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/hjortkjr-2018/handover
schema_version: 3
id: hjortkjr-2018-01
datasets:
  - archive: zenodo
    id: '1158410'
    version: '1158410'
    doi: 10.5281/zenodo.1158410
    relation: primary
paper: doi:10.1111/ejn.13855
date: 2026-12-27
entry: hjortkjr-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 63 more lines not kept]
```

**Agent**

One deviation overstates what ran: the files'-time-0 variant wasn't run for the cluster, time-course or noise-floor claims. I'm correcting the record.

**Agent calls Bash**

```bash
cd $TMPDIR/b && python - <<'E'
s=open('rec.py').read()
s=s.replace("+[CLEAN,CLK]+","+[CLEAN,CLK if c not in NOCLK else CLK.replace('Taking the files\\' time 0 gives the same outcome.','The variant that takes the files\\' time 0 was not run for this claim.')]+")
s=s.replace("BL={}\n","BL={}\nNOCLK={'alpha-nback-cluster','theta-no-clusters','theta-rises-at-trial-start','no-2back-specific-decline-in-power-or-pupil','band-entrainment-above-noise-floor'}\n",1)
open('rec.py','w').write(s)
E
../v/bin/python rec.py; cd - >/dev/null; grep -c "was not run for this" attempts/hjortkjr-2018-01.yaml; python tools/entry.py check entries/hjortkjr-2018; ls executed/hjortkjr-2018/handover; rm -rf $TMPDIR/dev; git status --short attempts entries claims questions; date -u
```

```
5
0 error(s)
hjortkjr-2018.yaml
nback.py
reproduce_hjortkjr_2018.ipynb
?? attempts/hjortkjr-2018-01.yaml
?? entries/hjortkjr-2018/
Sun Dec 27 06:58:58 UTC 2026
```

**Agent**

The attempt on `hjortkjr-2018` is recorded and the handover is built. Of 28 claims, 19 are reproduced (7 of them on an assumption), 1 partially reproduced, 1 not reproduced and 7 blocked. The entry passes its checks and a clean run. I did not verify, commit or push anything.

## 1. Outcomes

F values are for 19 subjects after automatic cleaning. "Assumed" means another reading of the paper's methods gives a different outcome, or the paper names no test.

| Claim | Outcome | Result |
|---|---|---|
| alpha-oz-decreases-2back | Reproduced | F = 11.11, p = 0.0037 |
| alpha-nback-cluster | Reproduced | 39 electrodes, P = 0.0016 |
| alpha-no-noise-effect | Reproduced | p = 0.42 |
| theta-afz-increases-2back | Reproduced | F = 10.88, p = 0.0040 |
| theta-rises-at-trial-start | Reproduced, assumed | 0.86 and 0.87, rising to 0.98 |
| theta-no-clusters | Reproduced, assumed | smallest P = 0.023 |
| theta-no-noise-effect | Reproduced, assumed | p = 0.96; without cleaning p = 0.0013 |
| no-2back-specific-decline-in-power-or-pupil | Reproduced, assumed | EEG part only; smallest p = 0.137 |
| trf-late-positive-peak | Reproduced | 156 or 169 ms, by reading |
| trf-peak-latency-noise | Reproduced | +18.3 ms, p = 0.015 |
| trf-peak-amplitude-noise | Reproduced | p = 0.0004 |
| trf-peak-no-nback-effect | Reproduced, assumed | p = 0.27 (amplitude), 0.59 (latency) |
| entrainment-topography | Reproduced | r = 0.073 against 0.049, 19 of 19 subjects |
| broadband-entrainment-decreases-nback | Reproduced | p = 0.0008 |
| broadband-entrainment-decreases-noise | Reproduced | p = 0.0025 |
| broadband-entrainment-interaction | **Not reproduced** | F = 0.23, p = 0.64; 0 of 16 readings |
| band-entrainment-above-noise-floor | **Partially reproduced**, assumed | delta and theta are above the floor, but so is alpha |
| delta-entrainment-decreases-noise | Reproduced | p = 0.0012 |
| delta-entrainment-decreases-nback | Reproduced, assumed | p = 0.039; 4 of 16 readings |
| theta-entrainment-decreases-noise | Reproduced, assumed | p = 0.044; 10 of 16 readings |
| theta-entrainment-decreases-nback | Reproduced | p = 0.016 |
| Behaviour (3), pupil (3), clean against noisy envelope (1) | Blocked | `data_missing` |

## 2. The dataset, assumptions and questions

**Dataset**
- It holds what its description lists: 22 subjects with 40 trials each, 10 per condition. The MD5 matches, and the EEG follows each trial's own envelope in every subject.
- Button presses, pupil sizes, noise and noisy speech are missing (major).
- The EEG is raw, with no list of what the paper rejected (major).
- Time 0 is the noise onset, not the speech onset, and this is not documented. Speech starts at 1.51 s (minor).
- P2 is flagged as bad in 12 of 22 subjects, and in subject 7 it shares the same fast noise with four neighbours (minor).
- Each speech list was heard at only one noise level, which the paper does not say. Noise effects are therefore also differences between lists.

**Main assumptions**
- Automatic cleaning replaces cleaning by eye. I set its thresholds on the paper's counts before testing any claim.
- The noise floor is taken at the level of the group mean.
- The TRF settings follow the linked toolbox's defaults and the plain reading of the Methods.

**Questions for the paper's authors**
- What was removed in cleaning?
- Which penalty was used, and how were trials joined and r averaged?
- How was the noise floor computed?
- What comparison lies behind the "no similar pattern" statement?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **MD5 of a zip opened in place.** Reading members in place gives no whole-file checksum. I streamed the whole zip in order, hashed it, and checked each member's CRC.
2. **When agreement removes an assumption.** The claims file says an outcome resting on an open detail is assumed; the protocol says the outcome is the one all readings give. I set `assumed` only where readings differ or the paper names no test.
3. **Claims only partly testable.** There is no rule for a claim with one of its measures missing (here, pupil size). I tested the EEG part and recorded the gap as a deviation.
4. **Calibrating on the paper's counts.** The protocol does not cover this. I followed the claims file (O1) and show 80 and 100 µV variants.
5. **Findings cells that "load only what they need".** Each file is about 147 MB. These cells stream one subject and share it through a cache; the speech-list and missing-audio findings use tables already loaded.
6. **Development on streamed data.** The protocol does not say whether derived intermediates may be kept on disk. I kept filtered and reduced arrays in the temporary folder and deleted them; the entry itself writes no data to disk.
7. **40 mm neighbourhood.** On the standard template this gives 3.8 neighbours, not the paper's 7.6. I ran 40 and 60 mm on the first power reading, with and without cleaning, and the outcomes match.

## 4. Runtime and failures

- The notebook takes 11.4 minutes, about 9 of them streaming and cleaning. The whole session took under an hour.
- Nothing failed in the final run. Two script errors on the way, in the notebook builder and the record's YAML, were fixed.
- `tests/test_build_site.py` was not run, because pytest is not installed here.
- The variant using the files' own time 0 was not run for five claims (both cluster claims, the theta rise, the 2-back decline and the noise floor). The record says so.

## End of run

51 turns, 50 minutes, $5.08 at API prices, result: success.
