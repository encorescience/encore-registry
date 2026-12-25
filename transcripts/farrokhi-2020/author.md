# farrokhi-2020 · author · run 51084321387

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives tools; wc paper/* docs/protocol.md README.md docs/design.md; nproc; free -g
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/farrokhi-2020.yaml"
}
```

```
1	# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
4	# published description was read only to know which experiments it holds.
5	#
6	# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
7	# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
8	# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
9	# code ("customized algorithms written in MATLAB", Results, paragraph 2). Figures 1 to 15 were
10	# read from the PDF where the text loses their content.
11	#
12	# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
13	# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
14	# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
15	# Food retrieval from an experimenter at random locations, no cues.
16	#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
17	#   contralateral   left hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
18	#   bilateral       hands alternate every 2 min, 6 sessions of 12 min; first 8 min training, last 4 testing
19	#
20	# COMMON METHOD, cited in the criteria as D1 to D8. All from the paper.
[... 719 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls paper entries/fouke-2025 docs/archives papers | head -60; wc paper/*; cat docs/archives/crcns.md; cat paper/*description*; cat papers/datasets/farrokhi-2020.yaml; ls papers/author-notes questions | grep -i farr; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md | cut -c1-900 | head -420
```

```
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
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives.md | cut -c1-1200 | head -500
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
[... 480 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ab848b.txt",
 "limit": 1700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=mc-1/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls tools; ls entries | wc -l; ls claims | grep -i crcns; grep -l crcns entries/*/entry.yaml | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 1700,3155p paper/10.1088-1741-2552-ab848b.txt | grep -vE '^[0-9 ]*$' | head -420 | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/checksums.md5; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/filelist.txt; which uv python3 pdftoppm; python3 -c "import numpy,scipy,h5py,fsspec,sklearn; print('ok')"; python3 --version; df -h . | tail -1; sed -n 1,80p tools/entry.py; ls -d .venv* ~/.cache/uv 2>/dev/null; grep -n "local path\|to disk\|embedded\|def check" tools/entry.py | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810/tool-results/b9t3n30u5.txt; tail -c +1900 $F | head -c 28000
```

```
performance 
obtained in one session. For the correlation coefficients, all the results are over the diagonal line which 
indicates the method in y-axis (i.e. proposed method) outperforms the method in x-axis (e.g., PLSR). For 
NRMS errors, most of the results for the ipsilateral decoding and all the results for contralateral decoding 
are below the diagonal line. In this case, for the values below the diagonal line, the method in y-axis (i.e. 
proposed method) outperforms the method in x-axis. 
NRMSX= 0.13 
NRMSY= 0.11 
NRMSZ= 0.10 
NRMSX= 0.17 
NRMSY= 0.22 
NRMSZ= 0.25 
NRMSX= 0.16 
NRMSY= 0.12 
NRMSZ= 0.09 
   Estimated trajectory     Estimated start point      Measured trajectory      Measured start point 
Page 19 of 33
AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2
=== page 20 ===
Figure 11. Scatter plots comparing the decoding performances obtained by the state-based method, PLSR, 
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cd $TMPDIR && uv venv -q -p 3.13 v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q numpy scipy pandas matplotlib h5py fsspec aiohttp requests scikit-learn pymupdf numba 2>&1 | tail -3; ls
```

```
/tmp/claude-1001
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
plugin-tool-staging
v
Shell cwd was reset to
```

**Agent**

I've read the protocol, claims and paper. The data is one 5.5 GB tar.gz, so I'll stream it sequentially, starting with a survey of its contents.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && cat > survey.py <<'E'
import tarfile,urllib.request,time,io,sys
import h5py,scipy.io,numpy as np
u="https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/data.tar.gz"
t=time.time()
r=urllib.request.urlopen(u)
tf=tarfile.open(fileobj=r,mode="r|gz",bufsize=2**20)
import hashlib
for m in tf:
    s=f"{m.name} {m.size} {time.time()-t:.0f}s"
    if m.isfile() and m.name.endswith('.mat'):
        b=tf.extractfile(m).read()
        s+=" "+hashlib.md5(b).hexdigest()[:8]+" "+repr(b[:19])
        try:
            if b[:10]==b'MATLAB 7.3':
                f=h5py.File(io.BytesIO(b)); 
                s+=" "+str({k:(v.shape,str(v.dtype)) for k,v in f.items() if hasattr(v,'shape')})
            else: s+=" "+str(scipy.io.whosmat(io.BytesIO(b)))
        except Exception as e: s+=repr(e)
    print(s,flush=True)
print('done',time.time()-t)
E
time ../v/bin/python -I survey.py 2>&1 | tee survey.txt
```

```
data 0 0s
data/Contralateral 0 0s
data/Contralateral/2018-04-15_(S6) 0 0s
data/Contralateral/2018-04-15_(S6)/ECoG.mat 212674970 0s 0ec422f4 b'MATLAB 5.0 MAT-file' [('ECoG', (927498, 64), 'double'), ('ECoG_time', (927498, 1), 'double'), ('Fs', (1, 1), 'double')]
data/Contralateral/2018-04-15_(S6)/Motion.mat 1172144 3s 57f80080 b'MATLAB 5.0 MAT-file' [('Fsm', (1, 1), 'double'), ('Left_Wrist', (46467, 3), 'double'), ('Motion_time', (46467, 1), 'double')]
data/Contralateral/2018-04-22_(S9) 0 3s
data/Contralateral/2018-04-22_(S9)/ECoG.mat 215576445 3s ca005013 b'MATLAB 5.0 MAT-file' [('ECoG', (928198, 64), 'double'), ('ECoG_time', (928198, 1), 'double'), ('Fs', (1, 1), 'double')]
data/Contralateral/2018-04-22_(S9)/Motion.mat 1168674 7s c7805e81 b'MATLAB 5.0 MAT-file' [('Fsm', (1, 1), 'double'), ('Left_Wrist', (46543, 3), 'double'), ('Motion_time', (46543, 1), 'double')]
data/Contralateral/2018-03-15_(S1) 0 7s
data/Contralateral/2018-03-15_(S1)/ECoG.mat 207458285 7s 64bc2468 b'MATLAB 5.0 MAT-file' [('ECoG', (907298, 64), 'double'), ('ECoG_time', (907298, 1), 'double'), ('Fs', (1, 1), 'double')]
data/Contralateral/2018-03-15_(S1)/Motion.mat 1141096 9s a58b2814 b'MATLAB 5.0 MAT-file' [('Fsm', (1, 1), 'double'), ('Left_Wrist', (45529, 3), 'double'), ('Motion_time', (45529, 1), 'double')]
data/Contralateral/2018-04-08_(S2) 0 9s
data/Contralateral/2018-04-08_(S2)/ECoG.mat 217340919 9s 9844f366 b'MATLAB 5.0 MAT-file' [('ECoG', (934898, 64), 'double'), ('ECoG_time', (934898, 1), 'double'), ('Fs', (1, 1), 'double')]
data/Contralateral/2018-04-08_(S2)/Motion.mat 1182096 12s 8be8d12d b'MATLAB 5.0 MAT-file' [('Fsm', (1, 1), 'double'), ('Left_Wrist', (46857, 3), 'double'), ('Motion_time', (46857, 1), 'double')]
data/Contralateral/2018-04-22_(S7) 0 13s
data/Contralateral/2018-04-22_(S7)/ECoG.mat 214413605 13s 8270163a b'MATLAB 5.0 MAT-file' [('ECoG', (928398, 64), 'double'), ('ECoG_time', (928398, 1), 'double'), ('Fs', (1, 1), 'double')]
data/Contralateral/2018-04-22_(S7)/Motion.mat 1
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/farrokhi-2020 && cat > entries/farrokhi-2020/mc1.py <<'E'
"""Streaming and low-level features for CRCNS mc-1 (Farrokhi and Erfanian 2020).

The data set is one tar.gz in the public bucket crcnsarchive. `stream_sessions` reads it once, as a
stream, holding one session in memory at a time and writing nothing to disk. `band_power` reduces each
session to the paper's low-level features.

Where the parameters come from (paper section numbers; D and O codes are those of the claims file):
- common average reference (2.3); AR model of order 20 by the modified covariance method, 1 s interval,
  100 ms step, seven bands, mean power, log (2.4.1; D1).
- the frequency grid on which the AR spectrum is averaged is not given: 40 equally spaced points per band, a
  standard choice; the notebook compares it with 160 points.
- the lower edge of delta is the Methods' 0.3 Hz (D1).
"""
import hashlib
import io
import tarfile
import urllib.request

import numba
import numpy as np
import scipy.io

URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/data.tar.gz"  # crcns:mc-1/unversioned
CHECKSUMS = "https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/checksums.md5"
BANDS = ["delta", "theta-alpha", "beta", "gamma1", "gamma2", "gamma3", "hfECoG"]
EDGES = [(0.3, 5), (5, 15), (15, 30), (30, 50), (50, 100), (100, 200), (200, 400)]
ORDER, WIN, STEP, FS = 20, 1000, 100, 1000.0


def _grid(n):
    f = np.concatenate([np.linspace(a, b, n) for a, b in EDGES])
    k = np.arange(ORDER + 1)
    w = 2 * np.pi * f[:, None] * k / FS
    return np.cos(w), np.sin(w)


@numba.njit(parallel=True, cache=False, fastmath=True)
def _ar_bands(x, starts, C, S, nper):
    """x: channels x samples. Returns windows x channels x bands, log mean AR power."""
    p, N = ORDER, WIN
    nch, nw, nb = x.shape[0], len(starts), C.shape[0] // nper
    out = np.full((nw, nch, nb), np.nan, np.float32)
    for c in numba.prange(nch):
        xc = x[c]
        G = np.empty((p + 1, p + 1))
        L = np.zeros((p, p))
        a = np.empty(p + 1)
        z = np.empty(p)
        r = np.empty(p + 1)
        for iw in range(nw):
            s = starts[iw]
            # covariance matrix c(i,j) = sum_{n=p}^{N-1} x[n-i] x[n-j]; first row directly, the rest by recursion
            K = np.empty((p + 1, p + 1))
            for j in range(p + 1):
                v = 0.0
                for n in range(s + p, s + N):
                    v += xc[n] * xc[n - j]
                r[j] = v
                K[0, j] = v
                K[j, 0] = v
            for i in range(p):
                for j in range(i, p):
                    v = (K[i, j] + xc[s + p - 1 - i] * xc[s + p - 1 - j]
                         - xc[s + N - 1 - i] * xc[s + N - 1 - j])
                    K[i + 1, j + 1] = v
                    K[j + 1, i + 1] = v
            for i in range(p + 1):          # forward plus backward errors
                for j in range(p + 1):
                    G[i, j] = K[i, j] + K[p - i, p - j]
            ok = True                       # Cholesky of G[1:,1:]
            for i in range(p):
                for j in range(i + 1):
                    v = G[i + 1, j + 1]
                    for k in range(j):
                        v -= L[i, k] * L[j, k]
                    if i == j:
                        if not v > 0:
                            ok = False
                            break
                        L[i, i] = np.sqrt(v)
                    else:
                        L[i, j] = v / L[j, j]
                if not ok:
                    break
            if not ok:
                continue
            for i in range(p):
                v = -G[i + 1, 0]
                for k in range(i):
                    v -= L[i, k] * z[k]
                z[i] = v / L[i, i]
            for i in range(p - 1, -1, -1):
                v = z[i]
                for k in range(i + 1, p):
                    v -= L[k, i] * a[k + 1]
                a[i + 1] = v / L[i, i]
            a[0] = 1.0
            e = 0.0
            for j in range(p + 1):
                e += G[0, j] * a[j]
            e /= 2 * (N - p)
            for b in range(nb):
                acc = 0.0
                for q in range(b * nper, (b + 1) * nper):
                    re = 0.0
                    im = 0.0
                    for k in range(p + 1):
                        re += C[q, k] * a[k]
                        im += S[q, k] * a[k]
                    acc += 1.0 / (re * re + im * im)
                out[iw, c, b] = np.log(e * acc / nper)
    return out


def band_power(ecog, nper=40, max_windows=None):
    """Log band power, windows x 64 x 7, and the index of the last sample of each window.
    ecog is samples x channels at 1 kHz; the common average is removed here."""
    x = ecog - ecog.mean(1, keepdims=True)
    x = np.ascontiguousarray(x.T)
    starts = np.arange(0, x.shape[1] - WIN + 1, STEP)
    if max_windows:
        starts = starts[:max_windows]
    C, S = _grid(nper)
    return _ar_bands(x, starts, C, S, nper), starts + WIN - 1


def stream_sessions(url=URL):
    """Yield (paradigm, session, ecog dict, motion dict, md5 of ECoG.mat) one session at a time."""
    with urllib.request.urlopen(url) as r, tarfile.open(fileobj=r, mode="r|gz", bufsize=2**20) as tf:
        held = {}
        for m in tf:
            if not m.name.endswith(".mat"):
                continue
            _, paradigm, session, fname = m.name.split("/")
            raw = tf.extractfile(m).read()
            held.setdefault((paradigm, session), {})[fname] = (
                scipy.io.loadmat(io.BytesIO(raw)), hashlib.md5(raw).hexdigest())
            del raw
            h = held[(paradigm, session)]
            if len(h) == 2:
                del held[(paradigm, session)]
                yield paradigm, session, h["ECoG.mat"][0], h["Motion.mat"][0], h["ECoG.mat"][1]
E
cat > $TMPDIR/w/ext.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,sys.argv[1])
import mc1,numpy as np
t=time.time(); D={}
for p,s,e,m,h in mc1.stream_sessions():
    X=e['ECoG']; te=e['ECoG_time'].ravel(); tm=m['Motion_time'].ravel()
    t1=time.time(); lp,end=mc1.band_power(X); t2=time.time()
    pos={k:m[k] for k in ('Right_Wrist','Left_Wrist') if k in m}
    D[p,s]=dict(lp=lp,end=end,te_end=te[end],tm=tm,pos=pos)
    dt=np.diff(te); dm=np.diff(tm)
    sub=X[::50]; cc=np.corrcoef(sub.T)
    print(p,s,'Fs',e['Fs'].item(),m['Fsm'].item(),'te',te[0],te[-1],'dt',dt.min(),np.median(dt),dt.max(),'tm',tm[0],tm[-1],'dm',dm.min().round(4),np.median(dm).round(4),dm.max().round(4),
      'nan',np.isnan(X).sum(),{k:int(np.isnan(v).sum()) for k,v in pos.items()},'lpnan',np.isnan(lp).sum(),
      'sd',np.percentile(X.std(0),[0,50,100]).round(2),'max',np.abs(X).max().round(1),'cc',np.median(cc).round(2),
      'maxoff',(cc-np.eye(64)).max().round(4),{k:(v.mean(0).round(2),v.std(0).round(2),v.min(0).round(1),v.max(0).round(1)) for k,v in pos.items()},f'feat {t2-t1:.0f}s',flush=True)
pickle.dump(D,open(sys.argv[2],'wb'),4)
import resource; print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w && ../v/bin/python -I ext.py $OLDPWD/entries/farrokhi-2020 feats.pkl 2>&1 | tee ext.txt; date -u
```

```
Contralateral 2018-04-15_(S6) Fs 1000 50 te 0.0 927.497 dt 0.0009999999999763531 0.0009999999999763531 0.00100000000009004 tm 0.0 929.573 dm 0.014 0.02 0.202 nan 0 {'Left_Wrist': 0} lpnan 0 sd [155.75 313.27 479.56] max 3413.3 cc 0.56 maxoff 0.9722 {'Left_Wrist': (array([-0.,  0., -0.]), array([1., 1., 1.]), array([-2.5, -1.9, -1.1]), array([3.5, 3.4, 2.6]))} feat 7s
Contralateral 2018-04-22_(S9) Fs 1000 50 te 0.0 928.197 dt 0.0009999999999763531 0.0009999999999763531 0.00100000000009004 tm 0.0 931.07 dm 0.009 0.02 0.17 nan 0 {'Left_Wrist': 0} lpnan 0 sd [184.31 498.15 833.34] max 3413.3 cc 0.8 maxoff 0.9919 {'Left_Wrist': (array([ 0., -0., -0.]), array([1., 1., 1.]), array([-1.5, -2.6, -0.8]), array([3.9, 4.2, 3.2]))} feat 4s
Contralateral 2018-03-15_(S1) Fs 1000 50 te 0.0 907.297 dt 0.0009999999999763531 0.0009999999999763531 0.00100000000009004 tm 0.0 910.724 dm 0.003 0.02 0.118 nan 0 {'Left_Wrist': 0} lpnan 0 sd [171.34 254.16 427.69] max 3413.3 cc 0.42 maxoff 0.9351 {'Left_Wrist': (array([-0., -0., -0.]), array([1., 1., 1.]), array([-1.9, -1.1, -1.3]), array([4.4, 5.5, 3.5]))} feat 4s
Contralateral 2018-04-08_(S2) Fs 1000 50 te 0.0 934.897 dt 0.0009999999999763531 0.0009999999999763531 0.00100000000009004 tm 0.0 937.324 dm 0.015 0.02 0.147 nan 0 {'Left_Wrist': 0} lpnan 0 sd [202.7  463.59 743.19] max 3413.3 cc 0.76 maxoff 0.9881 {'Left_Wrist': (array([-0.,  0., -0.]), array([1., 1., 1.]), array([-2.6, -1.7, -1.6]), array([3. , 4.4, 2.7]))} feat 4s
Contralateral 2018-04-22_(S7) Fs 1000 50 te 0.0 928.397 dt 0.0009999999999763531 0.0009999999999763531 0.00100000000009004 tm 0.0 931.073 dm 0.009 0.02 0.144 nan 0 {'Left_Wrist': 0} lpnan 0 sd [170.41 379.22 606.8 ] max 3413.3 cc 0.65 maxoff 0.9815 {'Left_Wrist': (array([-0., -0.,  0.]), array([1., 1., 1.]), array([-1.7, -1.5, -0.9]), array([5.6, 3.2, 2.9]))} feat 4s
Contralateral 2018-04-12_(S3) Fs 1000 50 te 0.0 923.697 dt 0.0009999999999763531 0.0009999999999763531 0.00100000000009004 tm 0.0 927.005 dm 0.003 0.02 0
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > pg.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for p,z in ((5,2.2),(16,2),(18,2.4),(22,2.2),(19,2),(20,2)):
    d[p-1].get_pixmap(matrix=fitz.Matrix(z,z)).save(f'p{p}.png')
E
../v/bin/python -I pg.py $OLDPWD/paper/10.1088-1741-2552-ab848b.pdf; ls -la *.png; pwd
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p18.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p22.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p19.png"
}
```

Result: no output.

**Agent**

Figure 7 uses session time, so it can also link a session to the data. Matching the reach patterns of Figures 7, 9 and 13 against the measured trajectories now.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > reach.py <<'E'
import pickle,numpy as np
D=pickle.load(open('feats.pkl','rb'))
def runs(m):
    d=np.diff(np.r_[0,m.astype(int),0]); return np.where(d==1)[0],np.where(d==-1)[0]
def peaks(tm,z,th=1.0,gap=2.0):
    s,e=runs(z>th); out=[]
    for a,b in zip(s,e):
        if out and tm[a]-tm[out[-1][1]-1]<gap: out[-1][1]=b
        else: out.append([a,b])
    return np.array([tm[a+np.argmax(z[a:b])] for a,b in out])/60, np.array([tm[b-1]-tm[a] for a,b in out])
pat={'9a':('Ipsilateral','Right_Wrist',[.1,.68,1.35,2.04,2.61],3),'9b':('Contralateral','Left_Wrist',[.39,.89,1.05,1.21,1.83,2.45,2.77],3),
'7a':('Ipsilateral','Right_Wrist',[13.58,13.975,14.31,14.6],None),'7b':('Contralateral','Left_Wrist',[12.86,13.155,13.345,13.545,13.905],None)}
P={}
for k,d in D.items():
    for h,p in d['pos'].items():
        pk,du=peaks(d['tm'],p[:,2]); P[k,h]=pk
        print(k,h,len(pk),'med dur',np.median(du).round(1),'max',du.max().round(1),'late:',pk[pk>(8 if k[0]=='Bilateral' else 10)].round(2))
def score(pk,pt,L,lo,hi):
    # best offset: mean abs error with exact count in the window
    best=(9,)
    for o in np.arange(lo,hi-L,0.01):
        q=pk[(pk>=o)&(pk<=o+L)]-o
        if len(q)==len(pt): best=min(best,(np.abs(q-pt).max().round(3),o.round(2)))
    return best
for n in ('9a','9b'):
    pg,h,pt,L=pat[n]; print(n,sorted((score(P[k,h],np.array(pt),L,0,17.5),k[1]) for k in D if k[0]==pg)[:4])
for n,(lo,hi) in {'7a':(13.32,14.8),'7b':(12.7,14.2)}.items():
    pg,h,pt,_=pat[n]
    r=[]
    for k in D:
        if k[0]!=pg: continue
        q=P[k,h]; q=q[(q>lo)&(q<hi)]; r.append((np.abs(q-pt).max().round(3) if len(q)==len(pt) else 9,k[1],q.round(2)))
    print(n,sorted(r,key=lambda x:x[0])[:3])
l=[.255,.63,.89,1.1]; rr=[1.38,1.81,2.19,2.38]
for k in D:
    if k[0]=='Bilateral':
        b=(9,)
        for o in np.arange(0,17,.01):
            a=P[k,'Left_Wrist'];c=P[k,'Right_Wrist']; a=a[(a>=o)&(a<=o+2.6)]-o; c=c[(c>=o)&(c<=o+2.6)]-o
            if len(a)==4 and len(c) in(4,5,6): b=min(b,(np.abs(a-l).max().round(3),o.round(2),tuple(c.round(2))))
        print('13',k[1],b)
E
../v/bin/python -I reach.py
```

```
('Contralateral', '2018-04-15_(S6)') Left_Wrist 99 med dur 1.6 max 8.7 late: [10.1  10.33 10.49 10.58 10.72 11.01 11.13 11.19 11.38 11.44 11.66 11.83
 11.9  12.08 12.14 12.25 12.33 12.61 12.68 12.88 12.97 13.14 13.27 13.51
 13.61 13.76 13.95 14.08 14.18 14.41 14.63 14.82 15.04 15.44]
('Contralateral', '2018-04-22_(S9)') Left_Wrist 76 med dur 1.9 max 8.3 late: [10.15 10.25 10.47 10.66 11.13 11.73 12.16 12.46 12.59 12.81 13.22 13.37
 13.51 13.88 14.14 14.51 14.9  15.12 15.38]
('Contralateral', '2018-03-15_(S1)') Left_Wrist 44 med dur 2.2 max 8.2 late: [10.12 10.73 11.26 11.66 12.14 12.58 12.98 13.13 13.36 13.74 14.41 14.84
 15.09]
('Contralateral', '2018-04-08_(S2)') Left_Wrist 76 med dur 1.7 max 14.1 late: [10.04 10.13 10.34 10.42 10.52 10.73 10.92 11.27 11.44 11.66 11.79 12.23
 12.4  12.8  13.   13.07 13.37 13.45 13.91 14.07 14.31 14.63 14.86 14.99
 15.04 15.36]
('Contralateral', '2018-04-22_(S7)') Left_Wrist 80 med dur 1.9 max 14.8 late: [10.23 10.33 10.46 10.84 10.93 11.07 11.13 11.2  11.53 11.99 12.08 12.24
 12.34 12.71 12.91 13.01 13.4  13.66 13.76 13.84 13.93 14.28 14.46 14.9
 15.34]
('Contralateral', '2018-04-12_(S3)') Left_Wrist 95 med dur 1.6 max 6.6 late: [10.19 10.45 10.69 10.96 11.39 11.64 11.87 12.04 12.12 12.36 12.79 13.35
 13.64 13.71 14.02 14.26 14.33 14.46 14.57 14.79 14.86 15.06 15.11 15.44]
('Contralateral', '2018-04-12_(S5)') Left_Wrist 79 med dur 1.6 max 8.7 late: [10.04 10.15 10.3  10.37 10.42 10.86 10.95 11.25 11.31 11.69 12.25 12.54
 12.65 12.9  13.16 13.34 13.41 13.61 13.67 14.01 14.09 14.24 14.29 14.7
 14.9  15.32 15.4 ]
('Contralateral', '2018-05-31_(S10)') Left_Wrist 58 med dur 1.8 max 8.2 late: [10.06 10.28 10.7  11.09 11.29 11.71 12.08 12.23 12.29 12.47 12.88 13.17
 13.36 13.55 13.91 14.25 14.48 14.78 14.93 15.1  15.26]
[... 54 more lines not kept]
```

**Agent**

Figure 9(a), 9(b), 7(a) and 7(b) each match exactly one session, to within 0.02 min. Figure 13 needs a closer look.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > f13.py <<'E'
import pickle,numpy as np
D=pickle.load(open('feats.pkl','rb'))
# envelopes read from fig 13 (Z): (start,end) min above rest
L=[(.24,.27),(.61,.65),(.875,.905),(1.085,1.125)]; R=[(1.345,1.375),(1.395,1.42),(1.785,1.83),(2.18,2.205),(2.37,2.395)]
g=np.arange(0,2.6,1/600)
def env(I): 
    v=np.zeros(len(g)); 
    for a,b in I: v[(g>=a)&(g<=b)]=1
    return v
from scipy.ndimage import gaussian_filter1d as gf
eL,eR=gf(env(L),12),gf(env(R),12)
for k,d in D.items():
    if k[0]!='Bilateral': continue
    t=np.arange(0,d['tm'][-1]/60,1/600)
    zl=gf((np.interp(t*60,d['tm'],d['pos']['Left_Wrist'][:,2])>1).astype(float),12); zr=gf((np.interp(t*60,d['tm'],d['pos']['Right_Wrist'][:,2])>1).astype(float),12)
    a=np.r_[eL,eR]; res=[]
    for o in range(0,len(t)-len(g),6):
        b=np.r_[zl[o:o+len(g)],zr[o:o+len(g)]]
        res.append((np.corrcoef(a,b)[0,1] if b.std()>0 else 0,t[o]))
    res.sort(reverse=True); print(k[1],[(round(r,2),round(o,2)) for r,o in res[:1]], 'after 8:',[(round(r,2),round(o,2)) for r,o in res if o>=7.9][:1],'zmax',d['pos']['Left_Wrist'][:,2].max().round(1),d['pos']['Right_Wrist'][:,2].max().round(1))
E
../v/bin/python -I f13.py
```

```
2018-07-19_(S2) [(np.float64(0.36), np.float64(6.65))] after 8: [(np.float64(0.28), np.float64(10.81))] zmax 5.3 4.2
2018-09-27_(S5) [(np.float64(0.41), np.float64(0.82))] after 8: [(np.float64(0.34), np.float64(9.24))] zmax 4.3 4.7
2018-07-12_(S1) [(np.float64(0.44), np.float64(7.59))] after 8: [(np.float64(0.4), np.float64(11.73))] zmax 6.0 4.6
2018-07-26_(S3) [(np.float64(0.35), np.float64(7.65))] after 8: [(np.float64(0.32), np.float64(11.31))] zmax 5.4 4.8
2018-10-04_(S6) [(np.float64(0.4), np.float64(5.43))] after 8: [(np.float64(0.37), np.float64(9.65))] zmax 3.2 4.3
2018-08-14_(S4) [(np.float64(0.4), np.float64(10.17))] after 8: [(np.float64(0.4), np.float64(10.17))] zmax 5.4 5.8
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > pl.py <<'E'
import pickle,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pickle.load(open('feats.pkl','rb'))
f,ax=plt.subplots(6,1,figsize=(22,16))
for a,(k,d) in zip(ax,[x for x in D.items() if x[0][0]=='Bilateral']):
    for h,c in (('Left_Wrist','r'),('Right_Wrist','b')): a.plot(d['tm']/60,d['pos'][h][:,2],c,lw=.8)
    a.set_title(k[1]); a.set_xticks(range(0,18)); a.margins(x=0)
plt.tight_layout(); plt.savefig('bi.png',dpi=60)
k=('Ipsilateral','2018-05-03_(S5)');f,ax=plt.subplots(4,1,figsize=(22,12))
for a,k,h in zip(ax,[k,('Ipsilateral','2018-05-10_(S8)'),('Contralateral','2018-04-12_(S4)'),('Contralateral','2018-04-22_(S7)')],['Right_Wrist']*2+['Left_Wrist']*2):
    d=D[k]; [a.plot(d['tm']/60,d['pos'][h][:,i],lw=.7) for i in range(3)]; a.set_title(k); a.margins(x=0)
plt.tight_layout(); plt.savefig('uni.png',dpi=60)
E
../v/bin/python -I pl.py
```

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/bi.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/uni.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > vec.py <<'E'
import pymupdf as fitz,sys
d=fitz.open(sys.argv[1])
for p in (5,17,18,19,20,21,22): print(p,len(d[p-1].get_drawings()),[(i['bbox'],i['width'],i['height']) for i in d[p-1].get_image_info()])
pg=d[18]; pg.get_pixmap(matrix=fitz.Matrix(6,6),clip=fitz.Rect(70,300,560,450)).save('f10.png')
r=[i['bbox'] for i in d[4].get_image_info()]
d[4].get_pixmap(matrix=fitz.Matrix(3.5,3.5),clip=fitz.Rect(60,60,560,420)).save('f1.png')
E
../v/bin/python -I vec.py $OLDPWD/paper/10.1088-1741-2552-ab848b.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f10.png"
}
```

Result: no output.

## Prompt

[Image: original 2940x900, displayed at 2000x612. Multiply coordinates by 1.47 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p20.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > vec2.py <<'E'
import pymupdf as fitz,sys
d=fitz.open(sys.argv[1])
def show(p,minseg):
    for g in d[p].get_drawings():
        n=len(g['items'])
        if n>=minseg: print(p+1,n,g.get('color'),g.get('fill'),g['type'],[round(v,1) for v in g['rect']],g['items'][0][:2], g['width'])
show(18,3); print(); show(17,20); print(); show(21,20)
E
../v/bin/python -I vec2.py $OLDPWD/paper/10.1088-1741-2552-ab848b.pdf | cut -c1-260 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

Figure 10 is vector-drawn, with path vertices about 100 ms apart. That may be enough to identify the reach from its measured path alone, so I'll try it.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > f10.py <<'E'
import pickle,numpy as np
D=pickle.load(open('feats.pkl','rb'))
V=np.array([(156.4,403.2),(154.9,402.55),(152.45,400.15),(149.35,396.65),(146.35,391.55),(142.95,385.45),(138.9,377.7),(136.25,366.6),(149.35,357.0),(155.35,353.05)])
def proj(p):
    X,Y,Z=p.T
    return np.c_[147.75+(X+2)/8*57.5-(Y+2)/6*44.1, 422.1-(X+2)/8*19.8-(Y+2)/6*25.7-(Z+2)/2*16.0]
for step in (.1,.02,.04,.06,.2):
  res=[]
  for k,d in D.items():
    for h,p in d['pos'].items():
        t=np.arange(0,d['tm'][-1]-2.5,.01); idx=np.zeros(1)
        q=np.stack([np.interp(t,d['tm'],c) for c in proj(p).T],1)
        n=int(round(step*100)); L=len(q)-n*len(V)
        e=np.stack([np.hypot(*(q[i*n:i*n+L]-V[i]).T) for i in range(len(V))],1)
        r=np.sqrt((e**2).mean(1)); 
        i=r.argmin(); res.append((r[i].round(2),k[0][:4],k[1],h[0],(t[i]/60).round(3)))
        r=r.copy(); r[max(0,i-300):i+300]=99; j=r.argmin(); res.append((r[j].round(2),k[0][:4],k[1],h[0],(t[j]/60).round(3)))
  print(step,sorted(res)[:5])
E
../v/bin/python -I f10.py
```

```
0.1 [(np.float64(2.66), 'Cont', '2018-04-22_(S7)', 'L', np.float64(6.16)), (np.float64(2.81), 'Cont', '2018-04-22_(S7)', 'L', np.float64(4.319)), (np.float64(3.33), 'Cont', '2018-04-22_(S8)', 'L', np.float64(14.485)), (np.float64(3.86), 'Cont', '2018-04-22_(S8)', 'L', np.float64(1.058)), (np.float64(5.0), 'Cont', '2018-05-31_(S10)', 'L', np.float64(11.689))]
0.02 [(np.float64(7.88), 'Cont', '2018-04-22_(S9)', 'L', np.float64(0.36)), (np.float64(9.04), 'Bila', '2018-10-04_(S6)', 'R', np.float64(3.306)), (np.float64(9.59), 'Cont', '2018-04-12_(S5)', 'L', np.float64(12.645)), (np.float64(10.05), 'Cont', '2018-04-12_(S5)', 'L', np.float64(14.69)), (np.float64(10.07), 'Cont', '2018-04-12_(S4)', 'L', np.float64(9.937))]
0.04 [(np.float64(6.09), 'Ipsi', '2018-05-03_(S3)', 'R', np.float64(0.386)), (np.float64(6.24), 'Cont', '2018-05-31_(S10)', 'L', np.float64(14.47)), (np.float64(6.54), 'Ipsi', '2018-05-03_(S3)', 'R', np.float64(0.096)), (np.float64(6.93), 'Bila', '2018-10-04_(S6)', 'R', np.float64(4.021)), (np.float64(7.06), 'Cont', '2018-05-31_(S10)', 'L', np.float64(13.349))]
0.06 [(np.float64(3.86), 'Ipsi', '2018-05-03_(S3)', 'R', np.float64(3.015)), (np.float64(4.02), 'Cont', '2018-05-31_(S10)', 'L', np.float64(13.347)), (np.float64(4.3), 'Cont', '2018-05-31_(S10)', 'L', np.float64(15.237)), (np.float64(4.62), 'Ipsi', '2018-05-03_(S3)', 'R', np.float64(1.408)), (np.float64(4.87), 'Cont', '2018-04-22_(S7)', 'L', np.float64(0.079))]
0.2 [(np.float64(4.36), 'Cont', '2018-04-22_(S8)', 'L', np.float64(0.239)), (np.float64(4.67), 'Cont', '2018-04-22_(S8)', 'L', np.float64(3.151)), (np.float64(4.85), 'Cont', '2018-04-22_(S7)', 'L', np.float64(0.152)), (np.float64(5.08), 'Cont', '2018-04-22_(S7)', 'L', np.float64(7.203)), (np.float64(5.56), 'Ipsi', '2018-05-03_(S3)', 'R', np.float64(12.004))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > f10b.py <<'E'
import pickle,numpy as np
exec(open('f10.py').read().split('for step')[0])
V=np.vstack([V,[(158.2,352.05),(159.4,351.2),(161.6,350.45),(163.9,350.35)]])
res=[]
for k,d in D.items():
    if k[0]!='Contralateral': continue
    p=d['pos']['Left_Wrist']; t=np.arange(0,d['tm'][-1],.01); q=np.stack([np.interp(t,d['tm'],c) for c in proj(p).T],1)
    z=np.interp(t,d['tm'],p[:,2])
    on=np.where((z[1:]>.5)&(z[:-1]<=.5))[0]
    for o in on:
        s=q[max(0,o-100):o+200]
        # monotone path distance (DTW-free): each vertex to nearest path point, order respected
        dd=np.hypot(s[:,None,0]-V[None,:,0],s[:,None,1]-V[None,:,1])
        C=np.minimum.accumulate(dd[:,0]**2)
        for j in range(1,len(V)): C=np.minimum.accumulate(C+dd[:,j]**2)
        res.append((round(float(np.sqrt(C[-1]/len(V))),2),k[1],round(t[o]/60,3)))
res.sort(); print(len(res)); print('all',res[:8]); print('test',[r for r in res if r[2]>10][:8])
E
../v/bin/python -I f10b.py
```

```
904
all [(1.28, '2018-04-22_(S7)', np.float64(4.732)), (1.67, '2018-04-22_(S7)', np.float64(13.9)), (1.85, '2018-04-22_(S7)', np.float64(6.167)), (1.86, '2018-04-22_(S7)', np.float64(7.219)), (1.97, '2018-04-22_(S7)', np.float64(14.272)), (1.99, '2018-04-22_(S7)', np.float64(4.932)), (2.18, '2018-04-22_(S8)', np.float64(12.571)), (2.2, '2018-04-22_(S7)', np.float64(2.318))]
test [(1.67, '2018-04-22_(S7)', np.float64(13.9)), (1.97, '2018-04-22_(S7)', np.float64(14.272)), (2.18, '2018-04-22_(S8)', np.float64(12.571)), (2.22, '2018-04-22_(S7)', np.float64(11.184)), (2.26, '2018-04-22_(S7)', np.float64(11.976)), (2.48, '2018-04-22_(S7)', np.float64(11.523)), (2.56, '2018-04-22_(S8)', np.float64(14.818)), (2.67, '2018-04-22_(S8)', np.float64(10.023))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > entries/farrokhi-2020/decode.py <<'E'
"""Decoders, tests and measures of Farrokhi and Erfanian (2020), on the features made by mc1.py.

Every detail is from the claims file's common method (D1 to D8), which cites the paper, except:
- ASSUMPTIONS on what the paper leaves open (O1 to O8 of the claims file). `BASE` holds the base reading of
  each and `READINGS` varies them one at a time, as the claims file asks.
- O1 thresholds. The paper gives no rule. (a) "cycle": the hand is away from rest while its height Z is more
  than 0.5 (0.25, 1.0) session SD above the session's median height; Z is flat at rest and raised throughout an
  excursion in Figures 7, 9 and 13. (b) "speed": 3-D speed of the z-scored wrist position, smoothed
  over 0.1 s, above 1.0 (0.5, 2.0) SD per s.
- testing data. "the last 5 min data for testing" (2.2) of a "15 min" session. The recordings are longer than
  15 (12) min. Base reading: minutes 10 to 15 (8 to 12), the session as the paper describes it. Other reading:
  the last 5 (4) min of the recording.
- highest order searched in cross-validation: 40 for PLS, 100 for PCA (or the number of inputs, if fewer).
- a ridge of 1e-8 of the mean variance keeps covariances invertible (standard numerical choice).
"""
import numpy as np
from scipy.stats import friedmanchisquare, ranksums, studentized_range, rankdata

DIRS = "XYZ"
BASE = dict(label="cycle", thr=0.5, place="end", folds="blocks", const=False, test="nominal",
            kstate="pva", kjoint=False, scale_v=False)
READINGS = {
    "base": {},
    "O1a low": dict(thr=0.25), "O1a high": dict(thr=1.0),
    "O1b speed": dict(label="speed", thr=1.0), "O1b low": dict(label="speed", thr=0.5),
    "O1b high": dict(label="speed", thr=2.0),
    "O2b centred": dict(place="centre"),
    "O3b random folds": dict(folds="random"),
    "O4b constant": dict(const=True),
    "O5b position": dict(kstate="p"), "O5b joint": dict(kjoint=True),
    "test = last min": dict(test="last"),
}


# ---------- samples ----------
def interp_pos(d, t):
    return {h: np.stack([np.interp(t, d["tm"], p[:, i]) for i in range(3)], 1) for h, p in d["pos"].items()}


def moving(d, t, label="cycle", thr=0.5):
    """One boolean array per hand: is it moving at times t (O1)."""
    out = {}
    for h, p in d["pos"].items():
        if label == "cycle":
            m = p[:, 2] - np.median(p[:, 2]) > thr
            out[h] = np.interp(t, d["tm"], m.astype(float)) > 0.5
        else:
            g = np.arange(0, d["tm"][-1], 0.02)
            q = np.stack([np.interp(g, d["tm"], p[:, i]) for i in range(3)], 1)
            c = np.vstack([np.zeros(3), np.cumsum(q, 0)])
            s = (c[5:] - c[:-5]) / 5                       # 0.1 s running mean, centred on g[2:-2]
            v = np.linalg.norm(s[2:] - s[:-2], axis=1) / 0.04
            out[h] = np.interp(t, g[3:-3], v[: len(g) - 6]) > thr
    return out


def times(d, place="end"):
    return d["te_end"] - (0.5 if place == "centre" else 0.0)


def split(paradigm, t, test="nominal"):
    a, b = (480, 240) if paradigm == "Bilateral" else (600, 300)
    lo = a if test == "nominal" else max(a, t[-1] - b)
    return t < a, (t >= lo) & (t < lo + b + 1e-6)


# ---------- PLS and PCA with cross-validated order, in covariance form ----------
def pls1(C, c, L):
    """PLS1 weights: R (p x l), scores (x - mean) R, for l = 1..L, and cumulative coefficients B."""
    p = len(c)
    V, R, B = np.zeros((p, L)), np.zeros((p, L)), np.zeros((p, L))
    s, b, l = c.copy(), np.zeros(p), 0
    for l in range(L):                                    # SIMPLS (de Jong 1993), one target
        r = s.copy()
        Cr = C @ r
        tt = r @ Cr
        if not tt > 1e-12 * max(np.trace(C) / p, 1e-300) * (r @ r):
            return R[:, :l], B[:, :l]
        r, Cr = r / np.sqrt(tt), Cr / np.sqrt(tt)
        v = Cr - V[:, :l] @ (V[:, :l].T @ Cr)
        v -= V[:, :l] @ (V[:, :l].T @ v)
        v /= np.linalg.norm(v)
        V[:, l], R[:, l] = v, r
        b = b + r * (r @ c)
        B[:, l] = b
        s = s - v * (v @ s)
        s = s - V[:, :l] @ (V[:, :l].T @ s)
    return R, B


def pcr(C, c, L):
    w, E = np.linalg.eigh(C)
    w, E = w[::-1][:L], E[:, ::-1][:, :L]
    return E, np.cumsum(E * ((E.T @ c) / np.maximum(w, 1e-10 * w[0])), 1)


def fold_ids(n, how, rng):
    f = np.minimum(np.arange(n) * 10 // n, 9)
    return f if how == "blocks" else rng.permutation(f)


class Moments:
    """Cross-products of the inputs per fold, reused for every target."""
    def __init__(self, X, folds):
        self.X, self.f, self.n = X, folds, len(X)
        self.idx = [np.where(folds == k)[0] for k in range(10)]
        self.S = [X[i].T @ X[i] for i in self.idx]
        self.m = [X[i].sum(0) for i in self.idx]
        self.eig = {}

    def fit(self, y, method="pls", Lmax=40):
        """Order by 10-fold cross-validation with minimum squared error of the linear model (2.4.2; 3.5)."""
        algo = pls1 if method == "pls" else pcr
        L = min(Lmax, self.X.shape[1])
        c = [self.X[i].T @ y[i] for i in self.idx]
        sy = [y[i].sum() for i in self.idx]
        St, mt, ct, syt = sum(self.S), sum(self.m), sum(c), y.sum()
        err = np.zeros(L)
        for k, i in enumerate(self.idx):
            n = self.n - len(i)
            mx, my = (mt - self.m[k]) / n, (syt - sy[k]) / n
            C = St - self.S[k] - n * np.outer(mx, mx)
            _, B = algo(C, ct - c[k] - n * mx * my, L)
            if B.shape[1] < L:
                B = np.hstack([B, np.repeat(B[:, -1:], L - B.shape[1], 1)])
            e = y[i, None] - my - (self.X[i] - mx) @ B
            err += (e ** 2).sum(0)
        l = int(err.argmin()) + 1
        mx, my = mt / self.n, syt / self.n
        R, B = algo(St - self.n * np.outer(mx, mx), ct - self.n * mx * my, l)
        return dict(R=R, b=B[:, -1], mx=mx, my=my, order=R.shape[1], cv=err / self.n, top=l == L)


# ---------- decoders ----------
def posterior(xtr, s, x):
    """P(k | xs) from one Gaussian per state (equations 6, 8, 9); states in the order of np.unique(s)."""
    lp = []
    for k in np.unique(s):
        a = xtr[s == k]
        S = np.atleast_2d(np.cov(a.T, bias=True))
        S = S + 1e-8 * np.trace(S) / len(S) * np.eye(len(S))
        Lc = np.linalg.cholesky(S)
        z = np.linalg.solve(Lc, (x - a.mean(0)).T)
        lp.append(np.log(len(a) / len(s)) - np.log(np.diag(Lc)).sum() - 0.5 * (z ** 2).sum(0))
    lp = np.array(lp).T
    lp -= lp.max(1, keepdims=True)
    p = np.exp(lp)
    return p / p.sum(1, keepdims=True)


def state_model(xtr, ytr, s, P, x, const):
    """Equations 7 and 10: sum over states of P(k|xs) times a least-squares linear model of state k."""
    if const:
        xtr, x = np.c_[xtr, np.ones(len(xtr))], np.c_[x, np.ones(len(x))]
    f = [x @ np.linalg.lstsq(xtr[s == k], ytr[s == k], rcond=None)[0] for k in np.unique(s)]
    return (P * np.array(f).T).sum(1)


def kalman(Ztr, Ytr, Z, kstate):
    """Kalman filter (3.5; Wu et al. 2006). State: position, velocity, acceleration of each column of Ytr
    ("pva") or position alone ("p"); A, W, H, Q by least squares on the training data."""
    my = Ytr.mean(0)
    Y = Ytr - my
    st = [Y]
    if kstate == "pva":
        v = np.vstack([np.zeros(Y.shape[1]), np.diff(Y, axis=0)])
        st += [v, np.vstack([np.zeros(Y.shape[1]), np.diff(v, axis=0)])]
    S = np.hstack(st)[2:]
    mz = Ztr.mean(0)
    O = (Ztr - mz)[2:]
    A = np.linalg.lstsq(S[:-1], S[1:], rcond=None)[0].T
    E = S[1:] - S[:-1] @ A.T
    W = E.T @ E / len(E)
    H = np.linalg.lstsq(S, O, rcond=None)[0].T
    E = O - S @ H.T
    Q = E.T @ E / len(E)
    Q += 1e-8 * np.trace(Q) / len(Q) * np.eye(len(Q))
    n = S.shape[1]
    P, x, out = np.cov(S.T).reshape(n, n), np.zeros(n), np.empty((len(Z), Y.shape[1]))
    K, steady = None, False
    HtQi = np.linalg.solve(Q, H).T
    HQH = HtQi @ H
    for i, z in enumerate(Z - mz):
        if not steady:
            Pm = A @ P @ A.T + W
            P = np.linalg.solve(np.eye(n) + Pm @ HQH, Pm)
            Kn = P @ HtQi
            steady = K is not None and np.abs(Kn - K).max() < 1e-12 * max(np.abs(Kn).max(), 1e-300)
            K = Kn
        x = A @ x
        x = x + K @ (z - H @ x)
        out[i] = x[: Y.shape[1]]
    return out + my


def score(yhat, y):
    """r and NRMS (equations 11 and 12)."""
    return np.corrcoef(yhat, y)[0, 1], np.sqrt(np.mean((yhat - y) ** 2)) / (y.max() - y.min())


def lda_filters(X, s, states=(1, -1, 0)):
    """One-versus-all Fisher discriminant weights, target state positive (D3): 64 x 3 (right, left, idle)."""
    W = []
    for k in states:
        a, b = X[s == k], X[s != k]
        Sw = (np.cov(a.T, bias=True) * len(a) + np.cov(b.T, bias=True) * len(b)) / len(X)
        W.append(np.linalg.solve(Sw + 1e-8 * np.trace(Sw) / len(Sw) * np.eye(len(Sw)), a.mean(0) - b.mean(0)))
    return np.array(W).T


def prepare(key, d, o, bands=range(7)):
    """Samples of a session under the reading o: z-scored features, positions, states, train and test masks."""
    t = times(d, o["place"])
    pos = interp_pos(d, t)
    tr, te = split(key[0], t, o["test"])
    U = d["lp"][:, :, list(bands)].astype(float)
    U = (U - U[tr].mean(0)) / U[tr].std(0)
    mv = moving(d, t, o["label"], o["thr"])
    if key[0] == "Bilateral":
        r, l = mv["Right_Wrist"], mv["Left_Wrist"]
        s = np.where(r & ~l, 1, np.where(l & ~r, -1, 0))
        both = r & l                                    # both moving: the hand further from rest in height
        zr = pos["Right_Wrist"][:, 2] - np.median(pos["Right_Wrist"][:, 2])
        zl = pos["Left_Wrist"][:, 2] - np.median(pos["Left_Wrist"][:, 2])
        s[both] = np.where(zr[both] >= zl[both], 1, -1)
    else:
        s, both = next(iter(mv.values())).astype(int), np.zeros(len(t), bool)
    return dict(t=t, pos=pos, tr=tr, te=te, U=U, s=s, both=both)


def run(key, d, reading=None, bands=range(7), methods=("state", "kalman", "plsr"), feats=("main",), seed=0,
        window=None, keep=False):
    """Decode one session. Returns {(feature set, method, hand, direction): (r, NRMS)} on the testing data and
    an info dict. `window`: (start, end) in s, a stretch of the testing data on which to score as well."""
    o = {**BASE, **(reading or {})}
    q = prepare(key, d, o, bands)
    tr, te, s, t = q["tr"], q["te"], q["s"], q["t"]
    U = q["U"].reshape(len(t), -1)
    fold = fold_ids(tr.sum(), o["folds"], np.random.default_rng(seed))
    bi = key[0] == "Bilateral"
    out, info, pred = {}, dict(n_train=int(tr.sum()), n_test=int(te.sum()), both=int(q["both"].sum()),
                               state_frac={int(k): round(float((s[tr] == k).mean()), 3) for k in np.unique(s)}), {}
    V = None
    if bi and any(f in ("main", "LDA+PCA") for f in feats):
        V = np.hstack([q["U"][:, :, b] @ lda_filters(q["U"][tr][:, :, b], s[tr]) for b in range(q["U"].shape[2])])
        if o["scale_v"]:
            V = V / V[tr].std(0)
    for fs in feats:
        X = V if (bi and fs in ("main", "LDA+PCA")) else U
        how = "pca" if fs.startswith("PCA") or fs == "LDA+PCA" else "pls"
        M = Moments(X[tr], fold)
        Lm = 40 if how == "pls" else 100
        ms = M.fit(s[tr].astype(float), how, Lm)
        xs = (X - ms["mx"]) @ ms["R"]
        info[fs, "order_state"] = ms["order"]
        P = posterior(xs[tr], s[tr], xs[te]) if fs != "PCA same" else None
        if P is not None:
            info[fs, "state_acc"] = float((np.unique(s[tr])[P.argmax(1)] == s[te]).mean())
        joint = []
        for h, p in q["pos"].items():
            for i in range(3):
                y = p[:, i]
                m = M.fit(y[tr], how, Lm)
                x = (X - m["mx"]) @ m["R"]
                info[fs, "order", h, DIRS[i]] = m["order"]
                res = {}
                if "state" in methods:
                    Pi = posterior(x[tr], s[tr], x[te]) if P is None else P
                    res["state"] = state_model(x[tr], y[tr], s[tr], Pi, x[te], o["const"])
                if "plsr" in methods and fs == "main":
                    res["plsr"] = m["my"] + (X[te] - m["mx"]) @ m["b"]
                if "kalman" in methods and fs == "main":
                    if o["kjoint"]:
                        joint.append((h, i, x, y))
                    else:
                        res["kalman"] = kalman(x[tr], y[tr, None], x[te], o["kstate"])[:, 0]
                for k, e in res.items():
                    pred[fs, k, h, DIRS[i]] = (e, y[te])
        if joint:
            Z, Y = np.hstack([a[2] for a in joint]), np.stack([a[3] for a in joint], 1)
            e = kalman(Z[tr], Y[tr], Z[te], o["kstate"])
            for j, (h, i, _, y) in enumerate(joint):
                pred[fs, "kalman", h, DIRS[i]] = (e[:, j], y[te])
    tt = t[te]
    for k, (e, y) in pred.items():
        out[k] = score(e, y)
        if window is not None:
            w = (tt >= window[0]) & (tt <= window[1])
            out[k + ("window",)] = score(e[w], y[w])
    if keep:
        info["pred"], info["t"] = {k: (a.astype(np.float32), b.astype(np.float32)) for k, (a, b) in pred.items()}, tt
    return out, info


# ---------- tests (D8) ----------
def tukey_friedman(M):
    """Friedman test on blocks x methods, then Tukey-Kramer on mean ranks (as MATLAB multcompare does)."""
    M = np.asarray(M, float)
    n, k = M.shape
    R = np.apply_along_axis(rankdata, 1, M)
    p = friedmanchisquare(*M.T).pvalue
    se = np.sqrt(R.var(1, ddof=1).mean() / n)
    mr = R.mean(0)
    q = np.abs(mr[:, None] - mr[None]) / se
    return p, np.where(q > 0, studentized_range.sf(q, k, 1e6), 1.0)


def rank_sum(a, b):
    return ranksums(a, b).pvalue


# ---------- mutual information (O8) ----------
def mi_hist(X, y, bins=16):
    """Histogram estimate with equal-width bins, bits, for every column of X with y."""
    def code(a):
        lo, hi = a.min(0), a.max(0)
        return np.minimum(((a - lo) / (hi - lo) * bins).astype(int), bins - 1)
    cx, cy, out = code(X), code(y), np.empty(X.shape[1])
    for j in range(X.shape[1]):
        c = np.bincount(cx[:, j] * bins + cy, minlength=bins * bins).reshape(bins, bins) / len(y)
        e = c.sum(1)[:, None] * c.sum(0)[None]
        nz = c > 0
        out[j] = (c[nz] * np.log2(c[nz] / e[nz])).sum()
    return out
E
cat > $TMPDIR/w/t1.py <<'E'
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
import sys,time,pickle; sys.path.insert(0,sys.argv[1])
import numpy as np, decode as de
from concurrent.futures import ProcessPoolExecutor
D=pickle.load(open('feats.pkl','rb'))
def f(a):
    k,n=a; o,i=de.run(k,D[k],de.READINGS[n]); return k,n,o,i
if __name__=="__main__":
    t=time.time(); f((('Ipsilateral','2018-05-03_(S5)'),'base')); print('one',time.time()-t)
    J=[(k,n) for n in (sys.argv[2:] or ['base']) for k in D]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(f,J))
    for n in sys.argv[2:] or ['base']:
      for pg in ('Ipsilateral','Contralateral','Bilateral'):
        for m in ('state','kalman','plsr'):
          for h in ('Right_Wrist','Left_Wrist'):
            A=np.array([[o[('main',m,h,d)] for d in 'XYZ'] for k,nn,o,i in R if k[0]==pg and nn==n and ('main',m,h,'X') in o])
            if len(A): print(f"{n:16s} {pg[:4]} {m:6s} {h[0]} r {A[...,0].mean():.3f}±{A[...,0].std():.2f} {A[...,0].mean(0).round(2)} nrms {A[...,1].mean():.3f}")
    if len(sys.argv)<4:
        for k,n,o,i in R: print(k, {a if isinstance(a,str) else '/'.join(a[1:]).replace('_Wrist',''):(round(b,2) if isinstance(b,float) else b) for a,b in i.items()})
    print(time.time()-t)
E
cd $TMPDIR/w; ../v/bin/python t1.py $OLDPWD/entries/farrokhi-2020 base
```

```
one 0.3416004180908203
base             Ipsi state  R r 0.737±0.11 [0.73 0.73 0.76] nrms 0.134
base             Ipsi kalman R r 0.626±0.11 [0.6  0.63 0.65] nrms 0.183
base             Ipsi plsr   R r 0.635±0.10 [0.62 0.63 0.66] nrms 0.149
base             Cont state  L r 0.765±0.08 [0.72 0.73 0.85] nrms 0.133
base             Cont kalman L r 0.699±0.09 [0.64 0.66 0.79] nrms 0.156
base             Cont plsr   L r 0.719±0.08 [0.66 0.69 0.81] nrms 0.140
base             Bila state  R r 0.632±0.16 [0.54 0.6  0.75] nrms 0.130
base             Bila state  L r 0.612±0.12 [0.51 0.61 0.71] nrms 0.131
base             Bila kalman R r 0.511±0.12 [0.47 0.46 0.6 ] nrms 0.173
base             Bila kalman L r 0.496±0.11 [0.42 0.5  0.56] nrms 0.163
base             Bila plsr   R r 0.506±0.12 [0.45 0.47 0.6 ] nrms 0.147
base             Bila plsr   L r 0.502±0.11 [0.43 0.5  0.57] nrms 0.144
('Contralateral', '2018-04-15_(S6)') {'n_train': 5991, 'n_test': 3000, 'both': 0, 'state_frac': {0: 0.691, 1: 0.309}, 'order_state': 7, 'state_acc': 0.88, 'order/Left/X': 12, 'order/Left/Y': 5, 'order/Left/Z': 7}
('Contralateral', '2018-04-22_(S9)') {'n_train': 5991, 'n_test': 3000, 'both': 0, 'state_frac': {0: 0.771, 1: 0.229}, 'order_state': 5, 'state_acc': 0.91, 'order/Left/X': 6, 'order/Left/Y': 5, 'order/Left/Z': 6}
('Contralateral', '2018-03-15_(S1)') {'n_train': 5991, 'n_test': 3000, 'both': 0, 'state_frac': {0: 0.833, 1: 0.167}, 'order_state': 6, 'state_acc': 0.96, 'order/Left/X': 4, 'order/Left/Y': 2, 'order/Left/Z': 6}
('Contralateral', '2018-04-08_(S2)') {'n_train': 5991, 'n_test': 3000, 'both': 0, 'state_frac': {0: 0.755, 1: 0.245}, 'order_state': 6, 'state_acc': 0.91, 'order/Left/X': 4, 'order/Left/Y': 5, 'order/Left/Z': 7}
('Contralateral', '2018-04-22_(S7)') {'n_train': 5991, 'n_test': 3000, 'both': 0, 'state_frac': {0: 0.739, 1: 0.261}, 'order_state': 5, 'state_acc': 0.91, 'order/Left/X': 4, 'order/Left/Y': 5, 'order/Left/Z': 8}
('Contralateral', '2018-04-12_(S3)') {'n_train': 599
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=$OLDPWD/entries/farrokhi-2020; ../v/bin/python t1.py $E "O1a low" "O1a high" "O1b speed" "O1b low" "O1b high" "O2b centred" "O3b random folds" "O4b constant" "O5b position" "O5b joint" "test = last min" | grep -v "O5b.*\(state\|plsr\)"
cat > s3.py <<'E'
import pickle,sys,numpy as np; sys.path.insert(0,sys.argv[1]); import decode as de
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=pickle.load(open('feats.pkl','rb')); k=('Ipsilateral','2018-05-03_(S3)'); d=D[k]
o,i=de.run(k,d,keep=True); print({a[1:]:np.round(b,2) for a,b in o.items()})
f,ax=plt.subplots(4,1,figsize=(22,13)); p=d['pos']['Right_Wrist']
[ax[0].plot(d['tm']/60,p[:,j],lw=.6) for j in range(3)]; ax[0].margins(x=0)
for a,m in zip(ax[1:],('state','plsr','kalman')):
    e,y=i['pred'][('main',m,'Right_Wrist','Z')]; a.plot(i['t']/60,y); a.plot(i['t']/60,e,lw=.6); a.set_title(m); a.margins(x=0)
plt.tight_layout(); plt.savefig('s3.png',dpi=55)
for k,d in D.items():
    for h,p in d['pos'].items():
        m=np.median(p[:,2]); t=d['tm']; 
        print(k[0][:4],k[1],h[0],'median Z',m.round(2),'per 3 min',[np.median(p[(t>=a)&(t<a+180),2]).round(2) for a in range(0,900,180)])
E
../v/bin/python s3.py $E
```

```
one 0.3432173728942871
O1a low          Ipsi state  R r 0.738±0.11 [0.73 0.73 0.76] nrms 0.133
O1a low          Ipsi kalman R r 0.626±0.11 [0.6  0.63 0.65] nrms 0.183
O1a low          Ipsi plsr   R r 0.635±0.10 [0.62 0.63 0.66] nrms 0.149
O1a low          Cont state  L r 0.764±0.08 [0.72 0.73 0.84] nrms 0.133
O1a low          Cont kalman L r 0.699±0.09 [0.64 0.66 0.79] nrms 0.156
O1a low          Cont plsr   L r 0.719±0.08 [0.66 0.69 0.81] nrms 0.140
O1a low          Bila state  R r 0.576±0.17 [0.51 0.53 0.7 ] nrms 0.136
O1a low          Bila state  L r 0.611±0.11 [0.51 0.61 0.71] nrms 0.131
O1a low          Bila kalman R r 0.460±0.14 [0.45 0.39 0.54] nrms 0.183
O1a low          Bila kalman L r 0.484±0.11 [0.4  0.49 0.56] nrms 0.168
O1a low          Bila plsr   R r 0.452±0.14 [0.41 0.4  0.55] nrms 0.152
O1a low          Bila plsr   L r 0.493±0.11 [0.41 0.49 0.58] nrms 0.145
O1a high         Ipsi state  R r 0.741±0.11 [0.73 0.73 0.76] nrms 0.134
O1a high         Ipsi kalman R r 0.626±0.11 [0.6  0.63 0.65] nrms 0.183
O1a high         Ipsi plsr   R r 0.635±0.10 [0.62 0.63 0.66] nrms 0.149
O1a high         Cont state  L r 0.769±0.08 [0.72 0.73 0.85] nrms 0.132
O1a high         Cont kalman L r 0.699±0.09 [0.64 0.66 0.79] nrms 0.156
O1a high         Cont plsr   L r 0.719±0.08 [0.66 0.69 0.81] nrms 0.140
O1a high         Bila state  R r 0.636±0.15 [0.56 0.6  0.75] nrms 0.129
[... 132 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ax.py <<'E'
import pickle,sys,numpy as np; sys.path.insert(0,sys.argv[1]); import decode as de
D=pickle.load(open('feats.pkl','rb'))
for k,d in sorted(D.items()):
    for h,p in d['pos'].items():
        m=p[:,2]-np.median(p[:,2])>1.5; r=~(p[:,2]-np.median(p[:,2])>.5)
        c=p[m].mean(0)-p[r].mean(0)
        print(k[0][:5],k[1],h[0],'reach-rest',c.round(2),'corr XZ,YZ',np.corrcoef(p.T)[2,:2].round(2),'frac moving',m.mean().round(2))
d=D['Ipsilateral','2018-05-03_(S3)']
for a in (13.57,13.97,14.31,14.6):
    w=np.abs(d['tm']/60-a)<.05; q=d['pos']['Right_Wrist'][w]; print('S3',a,'max',q.max(0).round(1),'min',q.min(0).round(1))
d=D['Contralateral','2018-05-31_(S10)']
for a in (12.88,13.17,13.36,13.55,13.91):
    w=np.abs(d['tm']/60-a)<.05; q=d['pos']['Left_Wrist'][w]; print('S10',a,'max',q.max(0).round(1),'min',q.min(0).round(1))
# duplicates: motion cross-session
ks=[(k,h) for k in D for h in D[k]['pos']]
g=np.arange(0,750,.1); Z=np.array([np.interp(g,D[k]['tm'],D[k]['pos'][h][:,2]) for k,h in ks])
F=np.fft.rfft((Z-Z.mean(1,keepdims=True))/Z.std(1,keepdims=True),2*len(g)); b=0
for i in range(len(ks)):
    for j in range(i):
        c=np.fft.irfft(F[i]*F[j].conj()).max()/len(g)
        if c>b: b,bb=c,(ks[i],ks[j])
print('max cross-session lagged corr of Z',b,bb)
E
../v/bin/python ax.py $OLDPWD/entries/farrokhi-2020
cat > clk.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import pickle,sys,numpy as np; sys.path.insert(0,sys.argv[1]); import decode as de
D=pickle.load(open('feats.pkl','rb'))
lags=np.arange(-6,6.01,.2)
for k,d in sorted(D.items()):
    q=de.prepare(k,d,de.BASE); X=q['U'].reshape(len(q['t']),-1); t=q['t']; h=list(q['pos'])[0]
    y=(q['s']!=0).astype(float); n=len(t)
    # cross-validated estimate of "moving", 10 blocks over the session
    f=np.arange(n)*10//n; S=X.T@X; e=np.zeros(n)
    for b in range(10):
        a=f!=b; R=X[a]; m=R.mean(0); C=R.T@R-a.sum()*np.outer(m,m); B=de.pls1(C,R.T@(y[a]-y[a].mean()),6)[1][:,-1]; e[~a]=(X[~a]-m)@B
    e_=e
    def lag(sel):
        r=[]
        for L in lags:
            v=(de.moving(d,t[sel]+L)); v=np.any(list(v.values()),0) if len(v)>1 else list(v.values())[0]
            r.append(np.corrcoef(e_[sel],v)[0,1])
        return lags[int(np.argmax(r))].round(1),round(max(r),2),round(r[0],2)
    print(k[0][:5],k[1],'extra motion s',round(d['tm'][-1]-d['te_end'][-1],1),'all',lag(slice(None)),'first third',lag(slice(0,n//3)),'last third',lag(slice(2*n//3,None)),flush=True)
E
../v/bin/python clk.py $OLDPWD/entries/farrokhi-2020; date -u
```

```
Bilat 2018-07-12_(S1) R reach-rest [1.97 3.08 3.79] corr XZ,YZ [0.52 0.77] frac moving 0.07
Bilat 2018-07-12_(S1) L reach-rest [ 2.68 -3.81  4.56] corr XZ,YZ [ 0.53 -0.84] frac moving 0.05
Bilat 2018-07-19_(S2) R reach-rest [2.3  2.3  3.55] corr XZ,YZ [0.61 0.67] frac moving 0.08
Bilat 2018-07-19_(S2) L reach-rest [2.6  2.72 4.13] corr XZ,YZ [0.68 0.65] frac moving 0.06
Bilat 2018-07-26_(S3) R reach-rest [2.86 3.35 4.02] corr XZ,YZ [0.79 0.79] frac moving 0.06
Bilat 2018-07-26_(S3) L reach-rest [ 3.26 -3.2   4.21] corr XZ,YZ [ 0.76 -0.74] frac moving 0.06
Bilat 2018-08-14_(S4) R reach-rest [2.86 3.44 4.13] corr XZ,YZ [0.7  0.85] frac moving 0.06
Bilat 2018-08-14_(S4) L reach-rest [ 1.87 -3.53  4.19] corr XZ,YZ [ 0.46 -0.77] frac moving 0.06
Bilat 2018-09-27_(S5) R reach-rest [-1.3   1.48  3.42] corr XZ,YZ [-0.3   0.47] frac moving 0.08
Bilat 2018-09-27_(S5) L reach-rest [1.8  2.57 3.27] corr XZ,YZ [0.54 0.79] frac moving 0.1
Bilat 2018-10-04_(S6) R reach-rest [ 2.35 -1.77  3.23] corr XZ,YZ [ 0.69 -0.59] frac moving 0.1
Bilat 2018-10-04_(S6) L reach-rest [1.58 2.3  2.72] corr XZ,YZ [0.58 0.83] frac moving 0.15
Contr 2018-03-15_(S1) L reach-rest [1.72 1.89 2.8 ] corr XZ,YZ [0.58 0.64] frac moving 0.14
Contr 2018-04-08_(S2) L reach-rest [1.74 2.2  2.46] corr XZ,YZ [0.66 0.86] frac moving 0.2
Contr 2018-04-12_(S3) L reach-rest [2.07 2.23 2.44] corr XZ,YZ [0.83 0.88] frac moving 0.2
Contr 2018-04-12_(S4) L reach-rest [2.5  2.62 2.82] corr XZ,YZ [0.87 0.9 ] frac moving 0.14
Contr 2018-04-12_(S5) L reach-rest [2.32 2.49 2.71] corr XZ,YZ [0.86 0.9 ] frac moving 0.15
Contr 2018-04-15_(S6) L reach-rest [1.81 2.   2.38] corr XZ,YZ [0.78 0.82] frac moving 0.22
Contr 2018-04-22_(S7) L reach-rest [1.75 2.09 2.5 ] corr XZ,YZ [0.74 0.84] frac moving 0.19
Contr 2018-04-22_(S8) L reach-rest [2.1  2.38 2.55] corr XZ,YZ [0.87 0.93] frac moving 0.17
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/farrokhi-2020 && python3 - <<'E'
s=open('mc1.py').read()
s=s.replace("import io\nimport tarfile\nimport urllib.request\n","import io\nimport queue\nimport tarfile\nimport threading\nimport urllib.request\n")
s+='''

def summarise(paradigm, session, e, m, md5):
    """Features, motion and the checks' numbers for one session."""
    X, te, tm = e["ECoG"], e["ECoG_time"].ravel(), m["Motion_time"].ravel()
    lp, end = band_power(X)
    clip = np.abs(X) >= 3413.0
    car = X[::5] - X[::5].mean(1, keepdims=True)
    return dict(lp=lp, te_end=te[end], tm=tm, pos={k: m[k] for k in ("Right_Wrist", "Left_Wrist") if k in m},
                fs=float(e["Fs"].item()), fsm=float(m["Fsm"].item()), dur=float(te[-1]), n=len(X),
                nan=int(np.isnan(X).sum()) + sum(int(np.isnan(m[k]).sum()) for k in m if k.endswith("Wrist")),
                dt=(float(np.diff(te).min()), float(np.diff(te).max())),
                dm=(float(np.diff(tm).min()), float(np.median(np.diff(tm))), float(np.diff(tm).max())),
                sd=X.std(0), xmax=float(np.abs(X).max()), clip=float(clip.any(1).mean()), cc=np.corrcoef(car.T),
                raw_cc=np.corrcoef(X[::50].T), md5=md5)


def load_all():
    """Every session, {(paradigm, session): summary}. Reading runs in a thread, one session ahead."""
    q, D = queue.Queue(maxsize=1), {}

    def read():
        try:
            for item in stream_sessions():
                q.put(item)
            q.put(None)
        except Exception as err:                    # pass a failed download on to the caller
            q.put(err)
    threading.Thread(target=read, daemon=True).start()
    while (item := q.get()) is not None:
        if isinstance(item, Exception):
            raise item
        D[item[0], item[1]] = summarise(*item)
        del item
    number = lambda k: int(k[1].split("(S")[1][:-1])
    return dict(sorted(D.items(), key=lambda kv: (kv[0][0], number(kv[0]))))


@numba.njit(parallel=True)
def mi_knn(X, Y, k=3):
    """Kraskov, Stoegbauer and Grassberger (2004) estimate 1, k = 3, in bits. X: samples x features,
    Y: samples x targets, both scaled to unit SD. Returns features x targets."""
    n, nx, ny = X.shape[0], X.shape[1], Y.shape[1]
    psi = np.empty(n + 2)
    psi[1] = -0.5772156649015329
    for i in range(1, n + 1):
        psi[i + 1] = psi[i] + 1.0 / i
    out = np.empty((nx, ny))
    for f in numba.prange(nx):
        order = np.argsort(X[:, f])
        x = X[order, f]
        for t in range(ny):
            y = Y[order, t]
            ys = np.sort(y)
            acc = 0.0
            for i in range(n):
                best = np.full(k, np.inf)
                l, r = i - 1, i + 1
                while True:                         # walk outwards in x until no closer point is possible
                    dl = x[i] - x[l] if l >= 0 else np.inf
                    dr = x[r] - x[i] if r < n else np.inf
                    if min(dl, dr) >= best[k - 1]:
                        break
                    if dl <= dr:
                        d = max(dl, abs(y[l] - y[i]))
                        l -= 1
                    else:
                        d = max(dr, abs(y[r] - y[i]))
                        r += 1
                    if d < best[k - 1]:
                        j = k - 1
                        while j > 0 and best[j - 1] > d:
                            best[j] = best[j - 1]
                            j -= 1
                        best[j] = d
                e = best[k - 1]
                a = np.searchsorted(x, x[i] + e, side="left") - np.searchsorted(x, x[i] - e, side="right") - 1
                b = np.searchsorted(ys, y[i] + e, side="left") - np.searchsorted(ys, y[i] - e, side="right") - 1
                acc += psi[max(a, 0) + 1] + psi[max(b, 0) + 1]
            out[f, t] = max(psi[k] + psi[n] - acc / n, 0.0) / np.log(2)
    return out


def electrodes():
    """Electrode positions of Figure 1(c), in mm, by electrode number (1 to 64): rows of 3 or 4 from posterior
    to anterior, numbered from lateral to medial, alternate rows offset by half the 5 mm spacing."""
    xy, n = {}, 1
    for row in range(17):
        cols = {0: (2, 1, 0), 1: (2, 1, 0), 4: (3, 2, 1), 16: (3, 2, 1)}.get(row, (3, 2, 1, 0))
        for c in cols:
            xy[n] = (5 * c + (2.5 if row % 2 else 0), 2.3 * row)
            n += 1
    return np.array([xy[i] for i in range(1, 65)])
'''
open('mc1.py','w').write(s)
d=open('decode.py').read()
d=d.replace('''def pcr(C, c, L):
    w, E = np.linalg.eigh(C)
''','''def pcr(C, c, L, cache=None, k=None):
    if cache is None or k not in cache:
        we = np.linalg.eigh(C)
        if cache is not None:
            cache[k] = we
    else:
        we = cache[k]
    w, E = we
''')
d=d.replace('''        algo = pls1 if method == "pls" else pcr
''','''        algo = (lambda C, c, L, k: pls1(C, c, L)) if method == "pls" else (lambda C, c, L, k: pcr(C, c, L, self.eig, k))
''')
d=d.replace("_, B = algo(C, ct - c[k] - n * mx * my, L)","_, B = algo(C, ct - c[k] - n * mx * my, L, k)")
d=d.replace("ct - self.n * mx * my, l)","ct - self.n * mx * my, l, \"all\")")
d=d.replace('''    "test = last min": dict(test="last"),
''','''    "test = last min": dict(test="last"),
    "v standardised": dict(scale_v=True),
''')
d=d.replace('''- a ridge of 1e-8''','''- scaling of the LDA outputs v before PLS or PCA: none (base) or unit variance ("v standardised").
- PCA: the components of the training data, ordered by variance; the state probability uses components chosen
  for the state label ("PCA") or those of the position ("PCA same"), the two readings of the claims file.
- a ridge of 1e-8''')
open('decode.py','w').write(d)
E
cat > $TMPDIR/w/ld.py <<'E'
import sys,time,pickle,resource; sys.path.insert(0,sys.argv[1]); import mc1,numpy as np
t=time.time(); D=mc1.load_all(); print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(D,open('D.pkl','wb'),4)
from sklearn.feature_selection import mutual_info_regression as mi
r=np.random.default_rng(0); x=r.normal(size=(2300,5)); y=x[:,:2]+r.normal(size=(2300,2)); 
a=mc1.mi_knn(x/x.std(0),y/y.std(0)); t=time.time(); mc1.mi_knn(np.repeat(x,20,1),y); print('knn time per 200',time.time()-t); print(a.round(3)); print(mi(x,y[:,0])/np.log(2), .5*np.log2(2))
# AR check against direct least squares
k=list(D)[0]
z=r.normal(size=(1500,3)).cumsum(0)*.1+r.normal(size=(1500,3)); lp,_=mc1.band_power(z); xx=(z-z.mean(1,keepdims=True))[100:1100,1]
F=np.array([xx[i-20:i+1][::-1] for i in range(20,1000)]); B=np.array([xx[i:i+21] for i in range(0,980)]); M=np.vstack([F,B]); c,res,_,_=np.linalg.lstsq(M[:,1:],-M[:,0],rcond=None)
A=np.r_[1,c]; e=res[0]/len(M); f=np.linspace(15,30,40); print(np.log(np.mean(e/abs(np.exp(-2j*np.pi*f[:,None]*np.arange(21)/1000)@A)**2)), lp[1,1,2])
print(mc1.electrodes()[[0,2,3,6,9,63,61]])
E
cd $TMPDIR/w && ../v/bin/python ld.py $OLDPWD; date -u
```

```
156.9140980243683 2.506748
knn time per 200 0.16572237014770508
[[0.494 0.013]
 [0.    0.471]
 [0.    0.   ]
 [0.    0.   ]
 [0.011 0.022]]
[0.49362455 0.         0.         0.         0.01162552] 0.5
-0.14873977695171178 -0.14873977
[[10.   0. ]
 [ 0.   0. ]
 [12.5  2.3]
 [15.   4.6]
 [ 0.   4.6]
 [ 5.  36.8]
 [15.  36.8]]
Tue Dec 22 15:08:16 UTC 2026
Shell cwd was reset to
```

**Agent**

Loading takes 157 s for everything, and the AR spectrum and mutual information code match independent implementations. Now the full analysis cells, run in development against the in-memory features.

**Agent calls Bash**

```bash
cat > entries/farrokhi-2020/judge.py <<'E'
"""Running the readings of a claim and applying its criterion.

`grid` decodes sessions under readings; `verdict` applies the rule of the protocol (Reader, step 3; Author, step
1.6): the outcome is the one all readings give; when they differ it is that of the base reading, marked as resting
on an assumption. The base reading is the first the claims file lists for every open detail."""
import os
import zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import numpy as np

import decode as de

PAPER = "farrokhi-2020"
FULL, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"


def seeds(claim):
    s = zlib.crc32(f"{PAPER}/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]


def _one(job):
    tag, key, d, kw = job
    return tag, key, de.run(key, d, **kw)


def grid(D, jobs, workers=4):
    """jobs: (tag, session key, keyword arguments of decode.run). Returns {tag: {key: (scores, info)}}."""
    for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"                          # read by the spawned workers
    out = {}
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        for tag, key, r in ex.map(_one, [(t, k, D[k], kw) for t, k, kw in jobs], chunksize=2):
            out.setdefault(tag, {})[key] = r
    return out


def table(res, method, measure="r", hand=None, feat="main", paradigm=None):
    """Sessions x directions, in session order."""
    m = 0 if measure == "r" else 1
    rows = []
    for k in sorted(res, key=lambda k: (k[0], int(k[1].split("(S")[1][:-1]))):
        if paradigm and k[0] != paradigm:
            continue
        h = hand or {"Ipsilateral": "Right_Wrist", "Contralateral": "Left_Wrist"}[k[0]]
        rows.append([res[k][0][feat, method, h, d][m] for d in de.DIRS])
    return np.array(rows)


def units(a, unit):
    """O6: (a) each session and direction is a value; (b) one value per session."""
    return a.ravel() if unit == "a" else a.mean(1)


def pvals(tabs, unit="a", test="a"):
    """First table against each other one. O7: (a) Friedman then Tukey-Kramer, (b) pairwise rank-sum."""
    v = [units(t, unit) for t in tabs]
    if test == "a":
        return list(de.tukey_friedman(np.array(v).T)[1][0, 1:])
    return [de.rank_sum(v[0], x) for x in v[1:]]


def verdict(claim, f, runs, stat=(("a", "a"),), base="base"):
    """f(result, unit, test) -> (outcome, text). `runs`: {reading: result}. Statistical readings are varied on the
    base decoding, decoding readings under the first statistical one."""
    rows = [(f"{base} | unit {u}, test {t}" if len(stat) > 1 else base,) + f(runs[base], u, t) for u, t in stat]
    rows += [(n,) + f(r, *stat[0]) for n, r in runs.items() if n != base]
    for n, o, txt in rows:
        print(f"{n:34s} {o:21s} {txt}")
    outs = {o for _, o, _ in rows}
    print(f"==> {claim}: {rows[0][1]}" + ("" if len(outs) == 1 else f"  (rests on the base reading; readings give {sorted(outs)})"))
    return rows[0][1], len(outs) > 1


def within(got, want, tol):
    return np.abs(np.asarray(got) - np.asarray(want)) <= np.asarray(tol) + 1e-9
E
cat > $TMPDIR/w/build.py <<'E'
# builds the notebook from cells.txt: blocks "#%% md" / "#%% code tag1,tag2"
import sys,nbformat as nb,re
src=open(sys.argv[1]).read(); n=nb.v4.new_notebook(); i=0
for part in re.split(r'(?m)^#%% ',src)[1:]:
    head,body=part.split('\n',1); body=body.strip('\n'); kind,*tags=head.split()
    c=nb.v4.new_markdown_cell(body) if kind=='md' else nb.v4.new_code_cell(body)
    c['id']=f"c{i:03d}"; i+=1
    if tags: c['metadata']['tags']=tags[0].split(',')
    n.cells.append(c)
n.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}}
nb.write(n,sys.argv[2])
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cells.txt <<'E'
#%% md
HEADER
#%% code
import time, warnings
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon, ranksums
import decode as de, judge as ju, mc1
from judge import FULL, PART, NOT, table, verdict, within, seeds, pvals
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
T0 = time.time()
print(open("mc1.py").read().split('"""')[1][:300])
#%% md
## Data

The data set is one archive (`data.tar.gz`, crcns:mc-1/unversioned). It is streamed once; each session is reduced to band power, the wrist position and the numbers the checks need as it loads.
#%% code
import urllib.request
print(urllib.request.urlopen(mc1.CHECKSUMS).read().decode())
D = mc1.load_all()
print(f"{len(D)} sessions in {time.time() - T0:.0f} s")
#%% md
### Data check

Every quantity used is checked against the data set's description: channels, sampling rates, durations, units, missing values.
#%% code sanity
rows = []
for k, d in D.items():
    rows.append(dict(paradigm=k[0], session=k[1], hands="/".join(h[0] for h in d["pos"]), channels=d["lp"].shape[1], Fs=d["fs"], Fs_motion=d["fsm"],
                     ecog_min=round(d["dur"] / 60, 2), motion_minus_ecog_s=round(d["tm"][-1] - d["dur"], 1), nan=d["nan"],
                     motion_dt_ms="%.0f/%.0f/%.0f" % tuple(1000 * x for x in d["dm"]), sd_uV="%.0f-%.0f" % (d["sd"].min(), d["sd"].max()),
                     ecog_max=round(d["xmax"], 1), clipped_pct=round(100 * d["clip"], 2), md5=d["md5"][:8]))
info = pd.DataFrame(rows)
print(info.groupby("paradigm").session.count().to_dict())
print(info.to_string(index=False))
z = np.array([[p.mean(0), p.std(0)] for d in D.values() for p in d["pos"].values()])
print("wrist positions: |mean| below %.1e, SD %.4f to %.4f (z-scored per session, as described)" % (np.abs(z[:, 0]).max(), z[:, 1].min(), z[:, 1].max()))
print("position range: %.1f to %.1f SD" % (min(p.min() for d in D.values() for p in d["pos"].values()), max(p.max() for d in D.values() for p in d["pos"].values())))
print("ECoG time steps: %.4f to %.4f ms" % (1000 * min(d["dt"][0] for d in D.values()), 1000 * max(d["dt"][1] for d in D.values())))
print("log band power: range by band", {b: (round(float(min(d["lp"][:, :, i].min() for d in D.values())), 1), round(float(max(d["lp"][:, :, i].max() for d in D.values())), 1)) for i, b in enumerate(mc1.BANDS)},
      "failed AR fits:", sum(int(np.isnan(d["lp"]).sum()) for d in D.values()))
#%% md
**Clock.** Movement is decoded from ECoG by cross-validation over ten blocks, and the estimate is compared with the movement labels shifted in time. A shared clock puts the peak near 0 s, and in the first and last thirds alike if there is no drift. **Duplicates.** The height of each hand is correlated with that of every other session at every lag.
#%% code
lags = np.arange(-6, 6.01, 0.2)
def clock(k, d):
    q = de.prepare(k, d, de.BASE); X = q["U"].reshape(len(q["t"]), -1); t = q["t"]; n = len(t)
    y = (q["s"] != 0).astype(float); f = np.arange(n) * 10 // n; e = np.zeros(n)
    for b in range(10):
        a = f != b; m = X[a].mean(0); R = X[a] - m
        e[~a] = (X[~a] - m) @ de.pls1(R.T @ R, R.T @ (y[a] - y[a].mean()), 6)[1][:, -1]
    out = []
    for sel in (slice(None), slice(0, n // 3), slice(2 * n // 3, None)):
        r = [np.corrcoef(e[sel], np.any(list(de.moving(d, t[sel] + L).values()), 0))[0, 1] for L in lags]
        out += [round(lags[int(np.argmax(r))], 1) + 0.0, round(max(r), 2)]
    return out + [round(float(np.median(np.abs(r))), 2)]
ck = pd.DataFrame([(k[0], k[1], *clock(k, d)) for k, d in D.items()], columns=["paradigm", "session", "lag_s", "r", "lag_first", "r_first", "lag_last", "r_last", "median_abs_r_other_lags"])
print(ck.to_string(index=False)); print("lags of the peak: all", ck.lag_s.min(), "to", ck.lag_s.max(), "| first third", ck.lag_first.min(), "to", ck.lag_first.max(), "| last third", ck.lag_last.min(), "to", ck.lag_last.max())
g = np.arange(0, 750, 0.1); names = [(k, h) for k, d in D.items() for h in d["pos"]]
Z = np.array([np.interp(g, D[k]["tm"], D[k]["pos"][h][:, 2]) for k, h in names]); Z = (Z - Z.mean(1, keepdims=True)) / Z.std(1, keepdims=True)
F = np.fft.rfft(Z, 2 * len(g)); best = max((np.fft.irfft(F[i] * F[j].conj()).max() / len(g), names[i], names[j]) for i in range(len(names)) for j in range(i))
print("largest correlation of height between two recordings, any lag:", round(best[0], 2), best[1:], "| distinct ECoG md5:", len({d["md5"] for d in D.values()}))
#%% md
**Session matching.** Figures 7 and 9 draw stretches of measured trajectory. Reaches (height more than 1 SD, merged when under 2 s apart) are compared with the reach times read from the figures. Figure 7 has session time on its axis; Figure 9 starts at an unknown time in the testing data. Only the measured trajectory is used.
#%% code
def reaches(d, h, th=1.0, gap=2.0):
    z, tm = d["pos"][h][:, 2], d["tm"]; e = np.diff(np.r_[0, (z > th).astype(int), 0]); out = []
    for a, b in zip(np.where(e == 1)[0], np.where(e == -1)[0]):
        if out and tm[a] - tm[out[-1][1] - 1] < gap: out[-1][1] = b
        else: out.append([a, b])
    return np.array([tm[a + np.argmax(z[a:b])] / 60 for a, b in out])
HAND = {"Ipsilateral": "Right_Wrist", "Contralateral": "Left_Wrist"}
def match(paradigm, times, length, lo, hi=None):
    res = []
    for k, d in D.items():
        if k[0] != paradigm: continue
        pk, b = reaches(d, HAND[paradigm]), (9.0, None)
        for o in np.arange(lo, (hi if hi is not None else d["dur"] / 60 - length) + 1e-9, 0.01):
            q = pk[(pk >= o) & (pk <= o + length)] - o
            if len(q) == len(times): b = min(b, (round(float(np.abs(q - times).max()), 3), round(float(o), 2)))
        res.append((*b, k[1]))
    return sorted(res, key=lambda r: r[0])[:3]
print("Figure 7(a), ipsilateral, session time:", match("Ipsilateral", np.array([13.58, 13.98, 14.31, 14.6]) - 13.3, 1.5, 13.3, 13.3))
print("Figure 7(b), contralateral, session time:", match("Contralateral", np.array([12.86, 13.16, 13.35, 13.55, 13.9]) - 12.7, 1.5, 12.7, 12.7))
m9a = match("Ipsilateral", np.array([0.1, 0.7, 1.35, 2.05, 2.6]), 3, 10); m9b = match("Contralateral", np.array([0.4, 0.9, 1.05, 1.2, 1.8, 2.45, 2.8]), 3, 10)
print("Figure 9(a):", m9a); print("Figure 9(b):", m9b, "\n(largest error in min, start of the stretch in min, session; 9.0: no stretch with that number of reaches)")
#%% md
### Problems found in the data
#%% code finding-y-axis-sign
# Mean Y (and X) during reaches (height > 1.5 SD above its median) minus rest, per session and hand
s = pd.DataFrame([(k[0], k[1], h[0], *np.round(p[p[:, 2] - np.median(p[:, 2]) > 1.5].mean(0) - p[p[:, 2] - np.median(p[:, 2]) < 0.5].mean(0), 2)) for k, d in D.items() for h, p in d["pos"].items()], columns=["paradigm", "session", "hand", "X", "Y", "Z"])
print(s.to_string(index=False))
d = D["Ipsilateral", "2018-05-03_(S3)"]
for a in (13.58, 13.98, 14.31, 14.6):       # the four reaches of Figure 7(a), drawn there with Y falling to about -3.5 to -4
    w = np.abs(d["tm"] / 60 - a) < 0.05; print("Figure 7(a) reach at", a, "min: Y from", d["pos"]["Right_Wrist"][w, 1].min().round(1), "to", d["pos"]["Right_Wrist"][w, 1].max().round(1))
#%% code finding-fig13-session
# Figure 13: left hand peaks at .25 .6 .9 1.1 min, right hand at 1.4 1.8 2.2 2.4 min of a 2.6 min stretch; right hand reaches Z of about 5.7 and Y of about -4.4
L13, R13 = np.array([0.25, 0.6, 0.9, 1.1]), np.array([1.4, 1.8, 2.2, 2.4])
for k, d in D.items():
    if k[0] != "Bilateral": continue
    txt = []
    for lo, name in ((8, "testing data"), (0, "whole session")):
        b = (9.0, None)
        for gap in (2, 5):
            for A, B in (("Left_Wrist", "Right_Wrist"), ("Right_Wrist", "Left_Wrist")):
                a, c = reaches(d, A, gap=gap), reaches(d, B, gap=gap)
                for o in np.arange(lo, d["dur"] / 60 - 2.6, 0.01):
                    x, y = a[(a >= o) & (a <= o + 2.6)] - o, c[(c >= o) & (c <= o + 2.6)] - o
                    if len(x) == 4 and len(y) == 4: b = min(b, (round(float(max(np.abs(x - L13).max(), np.abs(y - R13).max())), 2), round(float(o), 2)))
        txt.append(f"{name}: best largest error {b[0]} min")
    r = d["pos"]["Right_Wrist"]; print(k[1], "|", "; ".join(txt), "| right hand max Z %.1f, Y at its highest reaches %.1f" % (r[:, 2].max(), r[r[:, 2] > np.percentile(r[:, 2], 97), 1].mean()))
#%% code finding-session-length
print(info.groupby("paradigm").ecog_min.describe()[["count", "min", "50%", "max"]].round(2), "\ndescribed: 15 min unilateral, 12 min bilateral")
print("bilateral:", dict(zip(info[info.paradigm == "Bilateral"].session, info[info.paradigm == "Bilateral"].ecog_min)))
#%% code finding-saturation
print("percent of samples with any channel at the +-3413 limit of the recorder:"); print(info.groupby("paradigm").clipped_pct.describe()[["min", "50%", "max"]].round(3))
#%% code finding-motion-sampling
print("motion time steps, ms (described: 20):  smallest %.0f, median %.0f, largest %.0f; motion record longer than ECoG by %.1f to %.1f s" % (1000 * min(d["dm"][0] for d in D.values()), 1000 * np.median([d["dm"][1] for d in D.values()]), 1000 * max(d["dm"][2] for d in D.values()), info.motion_minus_ecog_s.min(), info.motion_minus_ecog_s.max()))
#%% md
### Movement labels, and the decoding runs

The paper gives no rule for labelling samples idle or movement (O1). `decode.py` states the assumed rules. The cell below shows them on one session of each kind and the fraction of samples labelled movement, then runs all decoders under every reading. Random folds (O3 b) are run per claim, under the claim's five seeds.
#%% code
fig, ax = plt.subplots(3, 1, figsize=(14, 6))
for a, k in zip(ax, [("Ipsilateral", m9a[0][2]), ("Contralateral", m9b[0][2]), ("Bilateral", "2018-08-14_(S4)")]):
    d = D[k]; t = np.arange(600, 720, 0.1); c = de.moving(d, t); v = de.moving(d, t, "speed", 1.0)
    for i, h in enumerate(d["pos"]):
        a.plot(t / 60, np.interp(t, d["tm"], d["pos"][h][:, 2]), color="C%d" % (3 * i), lw=1, label="height, " + h[:5])
        a.fill_between(t / 60, -1.5 - .4 * i, -1.2 - .4 * i, where=c[h], color="C%d" % (3 * i)); a.fill_between(t / 60, -2.6 - .4 * i, -2.3 - .4 * i, where=v[h], color="gray")
    a.set(title=f"{k[0]} {k[1]}: bars mark movement by cycle (colour) and by speed (gray)", ylim=(-3.2, 7), ylabel="z-score"); a.legend(loc="upper right", ncol=2)
ax[-1].set_xlabel("time (min)"); plt.tight_layout(); plt.show()
fr = pd.DataFrame([{**dict(paradigm=k[0]), **{n: np.mean([m.mean() for m in de.moving(d, d["te_end"], r.get("label", "cycle"), r.get("thr", 0.5)).values()]) for n, r in de.READINGS.items() if n == "base" or n.startswith("O1")}} for k, d in D.items()])
print("fraction of samples labelled movement, per hand:"); print(fr.groupby("paradigm").mean().round(3).to_string())
UNI = [k for k in D if k[0] != "Bilateral"]; IPS = [k for k in D if k[0] == "Ipsilateral"]; CON = [k for k in D if k[0] == "Contralateral"]; BIL = [k for k in D if k[0] == "Bilateral"]
def slim(d, b=None): return {n: (d[n] if n != "lp" else d[n] if b is None else d[n][:, :, [b]]) for n in ("lp", "te_end", "tm", "pos")}
S = {k: slim(d) for k, d in D.items()}
DEC = {n: r for n, r in de.READINGS.items() if n != "O3b random folds"}
R8 = {n: r for n, r in DEC.items() if not n.startswith("O5") and n != "v standardised"}
FS = ("main", "PLS", "PCA", "PCA same", "LDA+PCA")
W9 = {("Ipsilateral", m9a[0][2]): (60 * m9a[0][1], 60 * m9a[0][1] + 180), ("Contralateral", m9b[0][2]): (60 * m9b[0][1], 60 * m9b[0][1] + 180)}
rnd = dict(folds="random")
t = time.time()
G = ju.grid(S, [(n, k, dict(reading=r, window=W9.get(k))) for n, r in DEC.items() for k in S if k[0] == "Bilateral" or n != "v standardised"])
print("all decoders, every reading: %.0f s" % (time.time() - t)); t = time.time()
need = {**{c: UNI for c in ("fig11ab-r-all-above-diagonal", "fig11ab-nrms-below-diagonal", "fig12-unilateral-nrms", "fig12-unilateral-nrms-improvement", "ipsi-contra-no-difference")},
        **{c: IPS for c in ("fig12-ipsi-performance", "fig12-ipsi-improvement")}, **{c: CON for c in ("fig12-contra-performance", "fig12-contra-improvement")},
        "fig9a-ipsi-example": [k for k in W9 if k[0] == "Ipsilateral"], "fig9b-contra-example": [k for k in W9 if k[0] == "Contralateral"],
        **{c: BIL for c in ("fig11c-bilateral-better-than-others", "fig14-right-hand-performance", "fig14-left-hand-performance", "fig14-average-performance", "fig14-right-hand-improvement", "fig14-left-hand-improvement", "left-right-hand-no-difference")}}
RND = ju.grid(S, [((c, i), k, dict(reading=rnd, seed=s, window=W9.get(k))) for c, ks in need.items() for i, s in enumerate(seeds(c)) for k in ks])
print("random folds: %.0f s" % (time.time() - t)); t = time.time()
C15 = ("fig15-right-hand-lda-pls-better", "fig15-left-hand-lda-pls-better", "fig15-lda-pca-no-difference")
R15 = {n: r for n, r in DEC.items() if not n.startswith("O5")}
G15 = ju.grid(S, [(n, k, dict(reading=r, methods=("state",), feats=FS)) for n, r in R15.items() for k in BIL])
G15r = ju.grid(S, [((c, i), k, dict(reading=rnd, seed=s, methods=("state",), feats=FS)) for c in C15 for i, s in enumerate(seeds(c)) for k in BIL])
print("feature sets: %.0f s" % (time.time() - t)); t = time.time()
C8 = {"fig8-contra-better-high-bands": UNI, "fig8-ipsi-better-low-bands": UNI, "fig8-ipsi-best-bands": IPS, "fig8-contra-best-bands": CON}
SB = {(k, b): slim(D[k], b) for k in UNI for b in range(7)}
def bands_grid(jobs):
    g = ju.grid({(k[0], k[1], b): v for (k, b), v in SB.items()}, jobs); out = {}
    for tag, r in g.items(): out[tag] = {b: {k[:2]: v for k, v in r.items() if k[2] == b} for b in range(7)}
    return out
G8 = bands_grid([(n, (k[0], k[1], b), dict(reading=r, bands=[0], methods=("state",))) for n, r in R8.items() for k in UNI for b in range(7)])
G8r = bands_grid([((c, i), (k[0], k[1], b), dict(reading=rnd, seed=s, bands=[0], methods=("state",))) for c, ks in C8.items() for i, s in enumerate(seeds(c)) for k in ks for b in range(7)])
print("single bands: %.0f s" % (time.time() - t))
print("orders chosen (base):", {p: dict(position=(min(o), int(np.median(o)), max(o))) for p in ("Ipsilateral", "Contralateral", "Bilateral") for o in [[v for k in S if k[0] == p for n, v in G["base"][k][1].items() if "order" in n]]})
print("orders chosen, PCA on low-level features:", sorted(v for k in BIL for n, v in G15["base"][k][1].items() if n[0] == "PCA" and "order" in n[1])[::6], "(limit 100)")
print("samples where both hands move, bilateral, of the session:", {k[1]: G["base"][k][1]["both"] for k in BIL})
def runs(claim, g=None, r=None, keep=lambda n: True):
    """Every reading of the decoding for a claim, with the random folds under the claim's own seed."""
    g, r = g or G, r or RND
    return {**{n: v for n, v in g.items() if keep(n)}, "O3b random folds (own seed)": r[claim, 0]}
noK = lambda n: not n.startswith("O5")
uniR = lambda n: n != "v standardised"
def five(claim, f, r=None):
    print("random folds, five seeds:", [f((r or RND)[claim, i]) for i in range(5)])
STAT = (("a", "a"), ("b", "a"), ("a", "b"), ("b", "b"))
#%% md
### Overview of decoding

Mean and SD over sessions and directions under the base reading, beside the paper's averages.
#%% code
rows = []
for p, h in (("Ipsilateral", "Right_Wrist"), ("Contralateral", "Left_Wrist"), ("Bilateral", "Right_Wrist"), ("Bilateral", "Left_Wrist")):
    for m in ("state", "kalman", "plsr"):
        a, b = table(G["base"], m, "r", h, paradigm=p), table(G["base"], m, "NRMS", h, paradigm=p)
        rows.append((p, h[:5], m, *a.mean(0).round(2), a.mean().round(3), a.std(ddof=1).round(2), b.mean().round(3), b.std(ddof=1).round(2)))
print(pd.DataFrame(rows, columns=["paradigm", "hand", "method", "r X", "r Y", "r Z", "r mean", "r SD", "NRMS mean", "NRMS SD"]).to_string(index=False))
print("\nstate-based r by session (X, Y, Z):"); [print(k, [round(G["base"][k][0]["main", "state", h, x][0], 2) for h in D[k]["pos"] for x in "XYZ"]) for k in D]
null = [np.corrcoef(np.roll(e, len(e) // 2), y)[0, 1] for k in UNI for (e, y) in [de.run(k, S[k], keep=True, methods=("state",))[1]["pred"]["main", "state", HAND[k[0]], "Z"]]]
print("reference: r in Z with the estimate shifted by half the testing data: mean %.3f, range %.2f to %.2f" % (np.mean(null), min(null), max(null)))
#%% md
## Mutual information maps (Figure 4)
MDMI
#%% code
def mi_maps(place="end", est="hist", bins=16, train=False):
    out = {}
    for k in UNI:
        d = D[k]; t = de.times(d, place); p = de.interp_pos(d, t)[HAND[k[0]]]; X = d["lp"].reshape(len(t), -1).astype(float)
        if train: X, p = X[t < 600], p[t < 600]
        if est == "hist": v = np.mean([de.mi_hist(X, p[:, i], bins) for i in range(3)], 0)
        else: X, p = X[::2], p[::2]; v = mc1.mi_knn(X / X.std(0), p / p.std(0)).mean(1)
        out[k] = v.reshape(64, 7)
    return {p: np.mean([out[k] for k in UNI if k[0] == p], 0) for p in ("Ipsilateral", "Contralateral")}
t = time.time()
MI = {"base": mi_maps(), "8 bins": mi_maps(bins=8), "32 bins": mi_maps(bins=32), "O8b nearest neighbours": mi_maps(est="knn"), "O2b centred": mi_maps("centre"), "training data": mi_maps(train=True)}
print("%.0f s" % (time.time() - t))
xy = mc1.electrodes()
fig, ax = plt.subplots(2, 7, figsize=(15, 7))
for i, p in enumerate(MI["base"]):
    for b in range(7):
        v = MI["base"][p][:, b]; s = ax[i, b].scatter(*xy.T, c=v, s=60, cmap="viridis"); ax[i, b].set(title=f"{p[:5]} {mc1.BANDS[b]}", xticks=[], yticks=[], aspect="equal"); plt.colorbar(s, ax=ax[i, b], shrink=.6)
plt.suptitle("Mutual information (bits) on the layout of Figure 1(c); anterior up, medial left"); plt.tight_layout(); plt.show()
for p in MI["base"]: print(p, "bits, mean (range) over channels:", {b: "%.3f (%.3f-%.3f)" % (v.mean(), v.min(), v.max()) for b, v in zip(mc1.BANDS, MI["base"][p].T)})
#%% md
The claim on regions needs electrode positions, which the files do not give. If the channel order is the numbering of Figure 1(c), neighbouring electrodes should be the more correlated ones. The correlation of the common average referenced signals (mean over sessions) is compared with distance on that layout, against random orders and against orders that change the layout only a little.
#%% code
c = np.mean([d["cc"] for d in D.values()], 0); iu = np.triu_indices(64, 1)
def rho(p): q = xy[p]; return spearmanr(np.hypot(*(q[iu[0]] - q[iu[1]]).T), c[iu])[0]
own = rho(np.arange(64)); rows_ = [np.where(np.isclose(xy[:, 1], y))[0] for y in np.unique(xy[:, 1])]
def flip(rs): p = np.arange(64); [p.__setitem__(r, r[::-1]) for r in rs]; return p
for sd in seeds("fig4-informative-sites-low-bands"):
    g = np.random.default_rng(sd); a = [rho(g.permutation(64)) for _ in range(500)]; b = []
    for _ in range(500): p = np.arange(64); [p.__setitem__(r, g.permutation(r)) for r in rows_]; b.append(rho(p))
    print("rank correlation of correlation with distance: Figure 1(c) order %.3f | 500 random orders, lowest %.3f | shuffled within rows, lowest %.3f, share at or below %.3f" % (own, min(a), min(b), np.mean(np.array(b) <= own)))
print("every second row reversed: %.3f, all rows reversed (mirror image): %.3f, reversed order 64 to 1: %.3f" % (rho(flip(rows_[1::2])), rho(flip(rows_)), rho(np.arange(64)[::-1])))
nb = np.argsort(-(c - 2 * np.eye(64)), 1)[:, 0]; print("each channel's most correlated partner is at 5.5 mm or less on this layout for %d of 64 (random order: %.1f expected)" % ((np.hypot(*(xy - xy[nb]).T) < 5.5).sum(), 64 * np.mean(np.hypot(*(xy[iu[0]] - xy[iu[1]]).T) < 5.5)))
#%% code claim:fig4-informative-sites-low-bands
PS = np.array([30, 34, 38, 42, 43, 46, 50, 51, 54, 55, 58, 59, 60, 62, 63, 64]) - 1
CA = {"a": np.r_[1:19, 20, 21, 24, 25, 29, 33] - 1, "b": np.array([7, 11, 12, 13, 15, 16, 17, 18, 20, 21, 24, 29, 33]) - 1}
SUL = np.array([27, 35, 47, 52, 56, 61, 19, 22, 23, 26, 28, 32, 37]) - 1
def regions(res, u, _):
    pairs = [(0, PS, PS), (1, CA[u], CA[u]), (3, CA[u], CA[u]), (2, CA[u], np.r_[CA[u], PS]), (2, PS, np.r_[CA[u], PS])]; n, txt = 0, []
    for p in res:
        for (b, reg, named), nm in zip(pairs, ("delta Ps", "theta-alpha Cs-As", "gamma1 Cs-As", "beta Cs-As", "beta Ps")):
            o = np.setdiff1d(np.arange(64), np.r_[named, SUL]); v = res[p][:, b]; x = v[reg].mean() / v[o].mean(); n += x > 1; txt.append(f"{p[0]} {nm} {x:.2f}")
    return (FULL if n == 10 else PART if n >= 6 else NOT), f"{n}/10; region/outside: " + ", ".join(txt)
O = {}
O["fig4-informative-sites-low-bands"] = verdict("fig4-informative-sites-low-bands", regions, MI, (("a", ""), ("b", "")))
#%% md
RES fig4-informative-sites-low-bands
#%% code claim:fig4-high-bands-widespread
def cover(res, *_):
    c = {p: (v >= v.max(0) / 2).mean(0) for p, v in res.items()}; ok = sum(x[4:].mean() > x[:4].mean() for x in c.values())
    return (FULL if ok == 2 else PART if ok == 1 else NOT), "; ".join(f"{p[:5]} high {x[4:].mean():.2f} low {x[:4].mean():.2f} by band {x.round(2)}" for p, x in c.items())
O["fig4-high-bands-widespread"] = verdict("fig4-high-bands-widespread", cover, MI)
print("other cut-offs (base), high minus low coverage:", {f: [round(float((lambda x: x[4:].mean() - x[:4].mean())((v >= v.max(0) * f).mean(0))), 2) for v in MI["base"].values()] for f in (0.3, 0.4, 0.5, 0.6, 0.7)})
#%% md
RES fig4-high-bands-widespread
#%% code claim:fig4-ipsi-contra-maps-differ
def differ(res, u, t):
    A, B = res["Ipsilateral"], res["Contralateral"]
    r = np.array([np.corrcoef(A[:, b], B[:, b])[0, 1] for b in range(7)]); l = np.abs(A - B).mean(0) / ((A + B) / 2).mean(0)
    x = -r if t == "shape" else l; ref = [0, 2] if u == "delta, beta" else [4, 5, 6]; n = sum(x[b] > x[ref].max() for b in (1, 3))
    return [NOT, PART, FULL][n], f"map correlation {r.round(2)}, level difference {l.round(2)}"
O["fig4-ipsi-contra-maps-differ"] = verdict("fig4-ipsi-contra-maps-differ", differ, MI, [(u, t) for u in ("delta, beta", "high bands") for t in ("shape", "level")])
#%% md
RES fig4-ipsi-contra-maps-differ
#%% md
## LDA maps (Figures 5 and 6)
MDLDA
#%% code
R5 = {n: r for n, r in de.READINGS.items() if n == "base" or n[:3] in ("O1a", "O1b", "O2b")}
def lda_maps(r):
    W = []
    for k in BIL:
        q = de.prepare(k, D[k], {**de.BASE, **r}); W.append(np.stack([de.lda_filters(q["U"][q["tr"]][:, :, b], q["s"][q["tr"]]) for b in range(7)], 2))
    return np.array(W)                       # sessions x channels x (right, left, idle) x bands
LM = {n: lda_maps(r) for n, r in R5.items()}
avg = lambda W, u: (W if u == "a" else W / np.linalg.norm(W, axis=1, keepdims=True)).mean(0)
fig, ax = plt.subplots(3, 7, figsize=(15, 10))
for i, nme in enumerate(("right", "left", "idle")):
    for b in range(7):
        v = avg(LM["base"], "a")[:, i, b]; m = np.abs(v).max(); s = ax[i, b].scatter(*xy.T, c=v, s=50, cmap="RdBu_r", vmin=-m, vmax=m); ax[i, b].set(title=f"{nme} {mc1.BANDS[b]}", xticks=[], yticks=[], aspect="equal"); plt.colorbar(s, ax=ax[i, b], shrink=.6)
plt.suptitle("LDA weights, mean over 6 sessions"); plt.tight_layout(); plt.show()
#%% code claim:fig5-lda-patterns-differ
def patterns(W, u, _):
    M = avg(W, u); c = np.array([[np.corrcoef(M[:, i, b], M[:, j, b])[0, 1] for b in range(7)] for i, j in ((0, 1), (0, 2), (1, 2))]); n = int((c < 0.5).all(0).sum())
    return (FULL if n == 7 else PART if n >= 4 else NOT), f"{n}/7 bands; right-left {c[0].round(2)}, right-idle {c[1].round(2)}, left-idle {c[2].round(2)}"
O["fig5-lda-patterns-differ"] = verdict("fig5-lda-patterns-differ", patterns, LM, (("a", ""), ("b", "")))
same = np.array([[np.mean([np.corrcoef(LM["base"][a, :, i, b], LM["base"][c, :, i, b])[0, 1] for a in range(6) for c in range(a)]) for b in range(7)] for i in range(3)])
print("reference, same map between sessions, mean correlation: right", same[0].round(2), "left", same[1].round(2), "idle", same[2].round(2))
print("bands passing at other cut-offs (base):", {t: int(sum(all(np.corrcoef(avg(LM["base"], "a")[:, i, b], avg(LM["base"], "a")[:, j, b])[0, 1] < t for i, j in ((0, 1), (0, 2), (1, 2))) for b in range(7))) for t in (0.0, 0.25, 0.5, 0.75)})
#%% md
RES fig5-lda-patterns-differ
#%% code claim:fig5-idle-weights-opposite-sign
def signs(W, u, how):
    M = avg(W, u); f = np.array([(np.sign(M[:, 2]) != np.sign(M[:, i])).mean(0) for i in (0, 1)]); n = [(f[0] > .5).sum(), (f[1] > .5).sum(), (f > .5).all(0).sum()][("right", "left", "both").index(how)]
    return (FULL if n == 7 else PART if n >= 4 else NOT), f"{n}/7; opposite to right {f[0].round(2)}, to left {f[1].round(2)}"
O["fig5-idle-weights-opposite-sign"] = verdict("fig5-idle-weights-opposite-sign", signs, LM, [(u, h) for h in ("right", "left", "both") for u in "ab"])
#%% md
RES fig5-idle-weights-opposite-sign
#%% code claim:fig6-lda-separates-states
def sep(P, s):
    m = P.mean(0); Sw = sum(np.cov(P[s == k].T, bias=True) * (s == k).sum() for k in np.unique(s)); Sb = sum((s == k).sum() * np.outer(P[s == k].mean(0) - m, P[s == k].mean(0) - m) for k in np.unique(s))
    return np.trace(np.linalg.solve(Sw, Sb))
def pc2(Xtr, X): m = Xtr.mean(0); return (X - m) @ np.linalg.eigh(np.cov(Xtr.T))[1][:, ::-1][:, :2]
F6, demo = {}, {}
for n, r in R5.items():
    F6[n] = []
    for k in BIL:
        q = de.prepare(k, D[k], {**de.BASE, **r}); tr, te, s = q["tr"], q["te"], q["s"]; V = np.hstack([q["U"][:, :, b] @ de.lda_filters(q["U"][tr][:, :, b], s[tr]) for b in range(7)])
        Uz, Ul = q["U"].reshape(len(s), -1), D[k]["lp"].reshape(len(s), -1).astype(float); o = {}
        for nm, X in (("v", V), ("z", Uz), ("log", Ul)):
            P = pc2(X[tr], X); o[nm, "train"], o[nm, "test"] = sep(P[tr], s[tr]), sep(P[te], s[te])
            if n == "base" and k == BIL[0]: demo[nm] = P[tr]; demo["s"] = s[tr]
        F6[n].append(o)
def f6(L, u, w):
    a, b = np.array([o["v", w] for o in L]), np.array([o[u, w] for o in L]); n = int((a > b).sum())
    return (FULL if n >= 5 else PART if n >= 3 else NOT), f"{n}/6 sessions; LDA {a.round(2)}, low-level {b.round(2)}"
O["fig6-lda-separates-states"] = verdict("fig6-lda-separates-states", f6, F6, (("z", "train"), ("z", "test"), ("log", "train"), ("log", "test")))
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for a, nm in zip(ax, ("z", "v")):
    for st, c in ((0, "0.7"), (1, "C0"), (-1, "C3")): a.scatter(*demo[nm][demo["s"] == st].T, s=3, c=c, label={0: "idle", 1: "right hand", -1: "left hand"}[st])
    a.set(title={"z": "low-level features u", "v": "LDA outputs v"}[nm] + ", " + BIL[0][1] + ", training data", xlabel="PC1", ylabel="PC2"); a.legend(markerscale=4)
plt.show()
#%% md
RES fig6-lda-separates-states
#%% md
## Power changes with movement (Figure 7)
MDERD
#%% code
def changes(r, baseline="a", after=None):
    """Per session, normalised power averaged over channels: mean in the event samples and in the baseline, 7 bands."""
    o = {**de.BASE, **r}; out = {}
    for k in UNI:
        q = de.prepare(k, D[k], o); P, mv, t = q["U"].mean(1), q["s"] != 0, q["t"]; ends = t[np.where(mv[:-1] & ~mv[1:])[0]]
        last = np.searchsorted(ends, t, side="right") - 1; since = np.where(last >= 0, t - ends[np.maximum(last, 0)], np.inf)
        if after is None: ev, bl = mv, ~mv & (since > 6 if baseline == "b" else True)
        else: ev = ~mv & (since > 0) & (since <= after); bl = ~mv & ~ev
        out[k] = np.array([P[ev].mean(0), P[bl].mean(0)])
    return {p: np.array([out[k] for k in UNI if k[0] == p]) for p in ("Ipsilateral", "Contralateral")}
ERD = {n: changes(r) for n, r in R5.items()}; ERD["idle > 6 s after movement"] = changes({}, "b")
AFT = {(n, w): changes(r, after=w) for n, r in R5.items() for w in (3, 6)}
def eff(E): return {p: ((v[:, 0] - v[:, 1]).mean(0), np.array([ranksums(v[:, 0, b], v[:, 1, b]).pvalue for b in range(7)])) for p, v in E.items()}
for p, (d_, pv) in eff(ERD["base"]).items(): print(p, "movement minus idle, z:", dict(zip(mc1.BANDS, d_.round(2))), "p:", dict(zip(mc1.BANDS, pv.round(5))))
#%% code claim:fig7-erd-theta-alpha-beta
def erd(E, *_):
    e = eff(E); n = sum(e[p][0][b] < 0 and e[p][1][b] < .05 for p in e for b in (1, 2))
    return (FULL if n == 4 else PART if n >= 2 else NOT), f"{n}/4; " + "; ".join(f"{p[:5]} theta-alpha {d_[1]:+.2f} (p={pv[1]:.1g}) beta {d_[2]:+.2f} (p={pv[2]:.1g})" for p, (d_, pv) in e.items())
O["fig7-erd-theta-alpha-beta"] = verdict("fig7-erd-theta-alpha-beta", erd, ERD)
print("variant, signed-rank test on the session differences (base):", {p[:5]: [round(wilcoxon(v[:, 0, b], v[:, 1, b]).pvalue, 4) for b in (1, 2)] for p, v in ERD["base"].items()}, "| sessions with a fall:", {p[:5]: [int((v[:, 0, b] < v[:, 1, b]).sum()) for b in (1, 2)] for p, v in ERD["base"].items()})
#%% md
RES fig7-erd-theta-alpha-beta
#%% code claim:fig7-weak-ers-delta
def ers(E, *_):
    e = eff(E); up = [d_[0] > 0 and pv[0] < .05 for d_, pv in e.values()]; small = all(abs(d_[0]) < min(abs(d_[1]), abs(d_[2])) for d_, _ in e.values())
    return (FULL if all(up) and small else PART if any(up) else NOT), "; ".join(f"{p[:5]} delta {d_[0]:+.2f} (p={pv[0]:.1g}), theta-alpha {d_[1]:+.2f}, beta {d_[2]:+.2f}" for p, (d_, pv) in e.items())
O["fig7-weak-ers-delta"] = verdict("fig7-weak-ers-delta", ers, ERD)
print("sessions with a rise (base):", {p[:5]: int((v[:, 0, 0] > v[:, 1, 0]).sum()) for p, v in ERD["base"].items()}, "| signed-rank p:", {p[:5]: round(wilcoxon(v[:, 0, 0], v[:, 1, 0]).pvalue, 4) for p, v in ERD["base"].items()})
#%% md
RES fig7-weak-ers-delta
#%% code claim:fig7-ers-gamma-after-movement
def aft(E, *_):
    e = eff(E); n = sum(d_[b] > 0 and pv[b] < .05 for d_, pv in e.values() for b in range(3, 7))
    return (FULL if n == 8 else PART if n >= 4 else NOT), f"{n}/8; " + "; ".join(f"{p[:5]} gamma1..hf {d_[3:].round(2)} p {np.array([float('%.1g' % x) for x in pv[3:]])}, delta {d_[0]:+.2f}" for p, (d_, pv) in e.items())
O["fig7-ers-gamma-after-movement"] = verdict("fig7-ers-gamma-after-movement", aft, {(n if w == 3 else f"{n}, 0-6 s"): E for (n, w), E in AFT.items()})
print("sessions with a rise (base), gamma1 to hfECoG:", {p[:5]: (v[:, 0, 3:] > v[:, 1, 3:]).sum(0) for p, v in AFT["base", 3].items()})
#%% md
RES fig7-ers-gamma-after-movement
#%% md
## Decoding from single bands (Figure 8)
MD8
#%% code
def bt(res, p): return np.array([table(res[b], "state", paradigm=p) for b in range(7)])     # bands x sessions x directions
for p in ("Ipsilateral", "Contralateral"): v = bt(G8["base"], p); print(p, "mean r by band:", dict(zip(mc1.BANDS, v.mean((1, 2)).round(3))), "| SD over sessions:", v.mean(2).std(1, ddof=1).round(2))
fig, ax = plt.subplots(figsize=(9, 3.5))
for i, p in enumerate(("Ipsilateral", "Contralateral")): v = bt(G8["base"], p).mean(2); ax.bar(np.arange(7) + .4 * i, v.mean(1), .38, yerr=v.std(1, ddof=1), label=p, color=["C0", "C3"][i])
ax.set_xticks(np.arange(7) + .2, mc1.BANDS); ax.set(ylabel="r, mean over directions", ylim=(0, 1)); ax.legend(); plt.show()
def r8(c): return runs(c, G8, G8r)
def versus(sign, sets):
    def f(res, u, t):
        A, B = bt(res, "Contralateral"), bt(res, "Ipsilateral"); how, bs = t.split(" "); bs = sets[bs]; un = lambda v: v.reshape(len(v), -1) if u == "a" else v.mean(2)
        a, b = un(A)[bs], un(B)[bs]; df = sign * (a.mean(1) - b.mean(1)); pv = np.array([ju.de.rank_sum(x, y) for x, y in zip(a, b)]); pool = ju.de.rank_sum(a.ravel(), b.ravel())
        n = int(((df > 0) & (pv < .05)).sum()); ok = (n == len(bs)) if how == "i" else (df.mean() > 0 and pool < .05)
        return (FULL if ok else PART if how == "i" and n else NOT), f"difference {df.round(3)}, p {np.array([float('%.1g' % x) for x in pv])}; pooled {df.mean():+.3f}, p {pool:.2g}"
    return f
#%% code claim:fig8-contra-better-high-bands
c = "fig8-contra-better-high-bands"; f = versus(1, {"4bands": [3, 4, 5, 6], "3bands": [4, 5, 6]})
O[c] = verdict(c, f, r8(c), [(u, f"{h} {s}") for h in ("i", "ii") for s in ("4bands", "3bands") for u in "ab"]); five(c, lambda r: f(r, "a", "i 4bands"), G8r)
#%% md
RES fig8-contra-better-high-bands
#%% code claim:fig8-ipsi-better-low-bands
c = "fig8-ipsi-better-low-bands"; f = versus(-1, {"low": [1, 2]})
O[c] = verdict(c, f, r8(c), [(u, f"{h} low") for h in ("i", "ii") for u in "ab"]); five(c, lambda r: f(r, "a", "i low"), G8r)
#%% md
RES fig8-ipsi-better-low-bands
#%% code claim:fig8-ipsi-best-bands
def bestb(p, bs):
    def f(res, u, t):
        v = bt(res, p); m = v.mean((1, 2)); order = np.argsort(-m); med = order[3]; w = v.reshape(7, -1) if u == "a" else v.mean(2)
        pv = [ju.de.rank_sum(w[b], w[med]) for b in bs] if t == "a" else [de.tukey_friedman(w.T)[1][b, med] for b in bs]
        sig = [m[b] > m[med] and x < .05 and b != med for b, x in zip(bs, pv)]; top = [b in order[:2] for b in bs]; good = [a and b for a, b in zip(sig, top)]
        return (FULL if all(good) else PART if any(good) or all(top) else NOT), f"order {[mc1.BANDS[i] for i in order]}, median band {mc1.BANDS[med]} {m[med]:.2f}; " + ", ".join(f"{mc1.BANDS[b]} {m[b]:.2f} p={x:.2g}" for b, x in zip(bs, pv))
    return f
c = "fig8-ipsi-best-bands"; f = bestb("Ipsilateral", (2, 4)); O[c] = verdict(c, f, r8(c), STAT); five(c, lambda r: f(r, "a", "a"), G8r)
#%% md
RES fig8-ipsi-best-bands
#%% code claim:fig8-contra-best-bands
c = "fig8-contra-best-bands"; f = bestb("Contralateral", (4, 5)); O[c] = verdict(c, f, r8(c), STAT); five(c, lambda r: f(r, "a", "a"), G8r)
#%% md
RES fig8-contra-best-bands
#%% md
## Example sessions (Figures 9 and 10)
MD9
#%% code claim:fig9a-ipsi-example
def example(k, want, order):
    h = HAND[k[0]]; want = np.array(want); tol = np.maximum(0.1 * np.abs(want), 0.01)
    def f(res, u, _):
        g = lambda m, i: np.array([res[k][0][("main", m, h, x) + (("window",) if u == "3 min" else ())][i] for x in "XYZ"])
        sr, sn, pr, pn = g("state", 0), g("state", 1), g("plsr", 0), g("plsr", 1); q = dict(dr=sr - pr, dn=pn - sn, sr=sr, pr=pr, sn=sn, pn=pn)
        v = np.concatenate([q[o] for o in order]); n = int(within(v, want, tol).sum()); better = (sr > pr).all() and (sn < pn).all()
        return (FULL if n == len(want) else PART if better else NOT), f"{n}/{len(want)} within tolerance; state r {sr.round(2)} NRMS {sn.round(3)}, PLSR r {pr.round(2)} NRMS {pn.round(3)}"
    return f
c = "fig9a-ipsi-example"; ka = need[c][0]; f = example(ka, [.19, .19, .20, .02, .03, .03, .71, .72, .75, .52, .53, .55, .10, .12, .12, .12, .15, .15], ("dr", "dn", "sr", "pr", "sn", "pn"))
print("session", ka, "stretch from", W9[ka][0] / 60, "min"); O[c] = verdict(c, f, runs(c, keep=uniR), (("3 min", ""), ("5 min", ""))); five(c, lambda r: f(r, "3 min", "")[1])
fig, ax = plt.subplots(3, 2, figsize=(14, 5), sharex=True); i_ = de.run(ka, S[ka], keep=True)[1]; t_ = (i_["t"] - W9[ka][0]) / 60
for r_, x in enumerate("XYZ"):
    for c_, m in enumerate(("state", "plsr")): e, y = i_["pred"]["main", m, HAND[ka[0]], x]; ax[r_, c_].plot(t_, y, "b", lw=1); ax[r_, c_].plot(t_, e, "r", lw=.7); ax[r_, c_].set(xlim=(0, 3), ylabel=x, title=m if r_ == 0 else "")
plt.suptitle("Figure 9(a) stretch: measured blue, estimated red (z-scores against min)"); plt.show()
#%% md
RES fig9a-ipsi-example
#%% code claim:fig9b-contra-example
c = "fig9b-contra-example"; kb = need[c][0]; f = example(kb, [.79, .81, .90, .55, .60, .66, .03, .03, .06, .09, .09, .10, .12, .12, .16], ("sr", "pr", "dn", "sn", "pn"))
print("session", kb, "stretch from", W9[kb][0] / 60, "min"); O[c] = verdict(c, f, runs(c, keep=uniR), (("3 min", ""), ("5 min", ""))); five(c, lambda r: f(r, "3 min", "")[1])
#%% md
RES fig9b-contra-example
#%% md
**Figure 10.** The measured path is drawn in 3-D without times. Its 14 vertices, read from the drawing in page points and mapped with the drawn axes, are compared with the projection of every contralateral reach, allowing any timing.
#%% code claim:fig10-contra-reach-example
V = np.array([(156.4, 403.2), (154.9, 402.55), (152.45, 400.15), (149.35, 396.65), (146.35, 391.55), (142.95, 385.45), (138.9, 377.7), (136.25, 366.6), (149.35, 357.0), (155.35, 353.05), (158.2, 352.05), (159.4, 351.2), (161.6, 350.45), (163.9, 350.35)])
def proj(p): x, y, z = p.T; return np.c_[147.75 + (x + 2) / 8 * 57.5 - (y + 2) / 6 * 44.1, 422.1 - (x + 2) / 8 * 19.8 - (y + 2) / 6 * 25.7 - (z + 2) / 2 * 16.0]
res = []
for k in CON:
    d = D[k]; p = d["pos"]["Left_Wrist"]; t = np.arange(0, d["dur"], .01); q = np.stack([np.interp(t, d["tm"], a) for a in proj(p).T], 1); z = np.interp(t, d["tm"], p[:, 2])
    for o in np.where((z[1:] > .5) & (z[:-1] <= .5))[0]:
        s = q[max(0, o - 100):o + 200]; dd = ((s[:, None] - V[None]) ** 2).sum(2); C = np.minimum.accumulate(dd[:, 0])
        for j in range(1, len(V)): C = np.minimum.accumulate(C + dd[:, j])          # vertices met in order
        res.append((round(float(np.sqrt(C[-1] / len(V))), 2), k[1], round(float(t[o] / 60), 2)))
print(len(res), "threshold crossings; RMS distance in points (8 points are 1 SD of height), session, min"); print("closest, all:", sorted(res)[:5]); print("closest, testing data (10 min on):", sorted(r for r in res if r[2] > 10)[:5])
#%% md
RES fig10-contra-reach-example
#%% md
## Decoding methods, unilateral movement (Figures 11 and 12)
#%% code claim:fig11ab-r-all-above-diagonal
def above(meas):
    def f(res, *_):
        n = {(p[:5], m): int(((lambda a, b: a > b if meas == "r" else a < b)(table(res, "state", meas, paradigm=p), table(res, m, meas, paradigm=p))).sum()) for p in ("Ipsilateral", "Contralateral") for m in ("kalman", "plsr")}
        v = list(n.values()); full = sum(v) == 120 if meas == "r" else (min(v[:2]) > 15 and v[2] == v[3] == 30)
        return (FULL if full else PART if min(v) > 15 else NOT), f"{sum(v)}/120: " + ", ".join(f"{a} {b} {x}/30" for (a, b), x in n.items())
    return f
c = "fig11ab-r-all-above-diagonal"; f = above("r"); O[c] = verdict(c, f, runs(c, keep=uniR)); five(c, lambda r: f(r)[1])
fig, ax = plt.subplots(2, 4, figsize=(15, 7))
for i, p in enumerate(("Ipsilateral", "Contralateral")):
    for j, (meas, m) in enumerate((("r", "kalman"), ("r", "plsr"), ("NRMS", "kalman"), ("NRMS", "plsr"))):
        a, b = table(G["base"], m, meas, paradigm=p), table(G["base"], "state", meas, paradigm=p); lim = (.3, 1) if meas == "r" else (0, .45)
        [ax[i, j].plot(a[:, x], b[:, x], "o", ms=4, label="XYZ"[x]) for x in range(3)]; ax[i, j].plot(lim, lim, "k", lw=.5); ax[i, j].set(xlim=lim, ylim=lim, xlabel=m, ylabel="state-based", title=f"{p[:5]} {meas}, outside axes: {int(((a < lim[0]) | (a > lim[1]) | (b < lim[0]) | (b > lim[1])).sum())}")
ax[0, 0].legend(); plt.tight_layout(); plt.show()
#%% md
RES fig11ab-r-all-above-diagonal
#%% code claim:fig11ab-nrms-below-diagonal
c = "fig11ab-nrms-below-diagonal"; f = above("NRMS"); O[c] = verdict(c, f, runs(c, keep=uniR)); five(c, lambda r: f(r)[1])
#%% md
RES fig11ab-nrms-below-diagonal
#%% code claim:fig12-ipsi-performance
def perf(p, want, tol):
    def f(res, *_):
        v = [table(res, m, paradigm=p) for m in ("state", "kalman", "plsr")]; m = np.array([x.mean() for x in v]); ok = within(m.round(2), want, tol)
        return (FULL if ok.all() else PART if ok[0] else NOT), f"state, Kalman, PLSR {m.round(3)} (SD {np.array([x.std(ddof=1) for x in v]).round(2)}); paper {want}"
    return f
c = "fig12-ipsi-performance"; f = perf("Ipsilateral", [.76, .66, .63], [.07, .08, .07]); O[c] = verdict(c, f, runs(c, keep=uniR)); five(c, lambda r: f(r)[1])
#%% md
RES fig12-ipsi-performance
#%% code claim:fig12-ipsi-improvement
def gain(p, want, tol):
    def f(res, u, t):
        v = [table(res, m, paradigm=p) for m in ("state", "kalman", "plsr")]; g = np.array([v[0].mean() - x.mean() for x in v[1:]]); pv = np.array(pvals(v, u, t)); sig = (g > 0) & (pv < .05)
        return (FULL if sig.all() and within(g, want, tol).all() else PART if sig.any() and (g > 0).all() else NOT), f"gain over Kalman {g[0]:+.3f} (p={pv[0]:.2g}), PLSR {g[1]:+.3f} (p={pv[1]:.2g})"
    return f
c = "fig12-ipsi-improvement"; f = gain("Ipsilateral", [.10, .13], [.01, .013]); O[c] = verdict(c, f, runs(c, keep=uniR), STAT); five(c, lambda r: f(r, "a", "a")[1])
#%% md
RES fig12-ipsi-improvement
#%% code claim:fig12-contra-performance
c = "fig12-contra-performance"; f = perf("Contralateral", [.78, .73, .62], [.09, .08, .08]); O[c] = verdict(c, f, runs(c, keep=uniR)); five(c, lambda r: f(r)[1])
#%% md
RES fig12-contra-performance
#%% code claim:fig12-contra-improvement
c = "fig12-contra-improvement"; f = gain("Contralateral", [.05, .16], [.01, .016]); O[c] = verdict(c, f, runs(c, keep=uniR), STAT); five(c, lambda r: f(r, "a", "a")[1])
#%% md
RES fig12-contra-improvement
#%% code claim:fig12-unilateral-nrms
def nrms(res, *_):
    v = [table(res, "state", "NRMS", paradigm=p) for p in ("Ipsilateral", "Contralateral")]; m = np.array([x.mean() for x in v]); n = int(within(m.round(2), [.12, .12], [.03, .02]).sum())
    return [NOT, PART, FULL][n], f"ipsilateral {m[0]:.3f} (SD {v[0].std(ddof=1):.2f}), contralateral {m[1]:.3f} (SD {v[1].std(ddof=1):.2f}); paper 0.12, 0.12"
c = "fig12-unilateral-nrms"; O[c] = verdict(c, nrms, runs(c, keep=lambda n: uniR(n) and noK(n))); five(c, lambda r: nrms(r)[1])
#%% md
RES fig12-unilateral-nrms
#%% code claim:fig12-unilateral-nrms-improvement
def nimp(res, u, t):
    n, txt = 0, []
    for p in ("Ipsilateral", "Contralateral"):
        v = [table(res, m, "NRMS", paradigm=p) for m in ("state", "kalman", "plsr")]
        for m, x, pv in zip(("Kalman", "PLSR"), v[1:], pvals(v, u, t)): g = x.mean() - v[0].mean(); n += g > 0 and pv < .05; txt.append(f"{p[:5]} {m} -{g:.3f} (p={pv:.2g})")
    return (FULL if n == 4 else PART if n >= 2 else NOT), f"{n}/4; reduction: " + ", ".join(txt)
c = "fig12-unilateral-nrms-improvement"; O[c] = verdict(c, nimp, runs(c, keep=uniR), STAT); five(c, lambda r: nimp(r, "a", "a")[1])
#%% md
RES fig12-unilateral-nrms-improvement
#%% code claim:ipsi-contra-no-difference
def absent(get):
    def f(res, u, _):
        n, txt = 0, []
        for meas in ("r", "NRMS"): a, b = get(res, meas); p = de.rank_sum(ju.units(a, u), ju.units(b, u)); n += p < .05; txt.append(f"{meas} {a.mean():.3f} against {b.mean():.3f}, p={p:.2g}")
        return [FULL, PART, NOT][n], "; ".join(txt)
    return f
c = "ipsi-contra-no-difference"; f = absent(lambda r, m: (table(r, "state", m, paradigm="Contralateral"), table(r, "state", m, paradigm="Ipsilateral"))); O[c] = verdict(c, f, runs(c, keep=lambda n: uniR(n) and noK(n)), (("a", ""), ("b", ""))); five(c, lambda r: f(r, "a", "")[1])
#%% md
RES ipsi-contra-no-difference
#%% md
## Bilateral movement (Figures 11(c), 13 and 14)
MDB
#%% code claim:fig11c-bilateral-better-than-others
H2 = ("Right_Wrist", "Left_Wrist")
def both(res, m, meas): return np.vstack([table(res, m, meas, h, paradigm="Bilateral") for h in H2])
def f11c(res, u, t):
    ok, txt = {}, []
    for meas in ("r", "NRMS"):
        v = [both(res, m, meas) for m in ("state", "plsr", "kalman")]
        for m, x, pv in zip(("PLSR", "Kalman"), v[1:], pvals(v, u, t)): g = (v[0].mean() - x.mean()) * (1 if meas == "r" else -1); ok[meas, m] = g > 0 and pv < .05; txt.append(f"{meas} {m} {g:+.3f} (p={pv:.2g})")
    return (FULL if all(ok.values()) else PART if all(ok["r", m] or ok["NRMS", m] for m in ("PLSR", "Kalman")) else NOT), "state-based better by: " + ", ".join(txt)
c = "fig11c-bilateral-better-than-others"; O[c] = verdict(c, f11c, runs(c), STAT); five(c, lambda r: f11c(r, "a", "a")[1])
print("points with the state-based method better, of 36 (base):", {(meas, m): int(((both(G["base"], "state", meas) - both(G["base"], m, meas)) * (1 if meas == "r" else -1) > 0).sum()) for meas in ("r", "NRMS") for m in ("plsr", "kalman")})
#%% md
RES fig11c-bilateral-better-than-others
#%% code claim:fig14-right-hand-performance
def hand(h, want, tol, alt=None):
    def f(res, *_):
        m = np.r_[table(res, "state", "r", h, paradigm="Bilateral").mean(0), table(res, "state", "NRMS", h, paradigm="Bilateral").mean(0)]; ok = within(m.round(2), want, tol)
        if alt: ok[2] |= within(m[2].round(2), *alt)
        return (FULL if ok.all() else PART if ok.sum() >= 3 else NOT), f"{ok.sum()}/6; r {m[:3].round(3)}, NRMS {m[3:].round(3)}; paper {want}"
    return f
c = "fig14-right-hand-performance"; f = hand("Right_Wrist", [.60, .65, .77, .13, .12, .12], [.11, .14, .09, .05, .04, .02]); O[c] = verdict(c, f, runs(c, keep=noK)); five(c, lambda r: f(r)[1])
#%% md
RES fig14-right-hand-performance
#%% code claim:fig14-left-hand-performance
c = "fig14-left-hand-performance"; f = hand("Left_Wrist", [.56, .66, .75, .13, .11, .13], [.09, .10, .07, .04, .02, .04], (.77, .09)); O[c] = verdict(c, f, runs(c, keep=noK)); five(c, lambda r: f(r)[1])
#%% md
RES fig14-left-hand-performance
#%% code claim:fig14-average-performance
def f14(res, *_):
    m = np.array([table(res, "state", meas, h, paradigm="Bilateral").mean() for meas in ("r", "NRMS") for h in H2]); n = int(within(m.round(2), [.67, .66, .12, .13], [.13, .11, .04, .03]).sum())
    return (FULL if n == 4 else PART if n >= 2 else NOT), f"{n}/4; r right {m[0]:.3f}, left {m[1]:.3f}; NRMS right {m[2]:.3f}, left {m[3]:.3f}; paper 0.67, 0.66, 0.12, 0.13"
c = "fig14-average-performance"; O[c] = verdict(c, f14, runs(c, keep=noK)); five(c, lambda r: f14(r)[1])
#%% md
RES fig14-average-performance
#%% code claim:fig14-right-hand-improvement
def four(get, want, tol, names):
    def f(res, u, t):
        g, pv = [], []
        for meas, s in (("r", 1), ("NRMS", -1)): v = get(res, meas); g += [s * (v[0].mean() - x.mean()) for x in v[1:3]]; pv += pvals(v, u, t)[:2]
        g, pv = np.array(g), np.array(pv); sig = (g > 0) & (pv < .05)
        return (FULL if sig.all() and within(g, want, tol).all() else PART if (g > 0).all() and sig.sum() >= 2 else NOT), "; ".join(f"{n} {a:+.3f} (p={b:.2g})" for n, a, b in zip(names, g, pv)) + f"; paper {want}"
    return f
nm14 = ("r over Kalman", "r over PLSR", "NRMS below Kalman", "NRMS below PLSR"); g14 = lambda h: (lambda res, meas: [table(res, m, meas, h, paradigm="Bilateral") for m in ("state", "kalman", "plsr")])
c = "fig14-right-hand-improvement"; f = four(g14("Right_Wrist"), [.14, .15, .10, .02], [.014, .015, .01, .01], nm14); O[c] = verdict(c, f, runs(c), STAT); five(c, lambda r: f(r, "a", "a")[1])
#%% md
RES fig14-right-hand-improvement
#%% code claim:fig14-left-hand-improvement
c = "fig14-left-hand-improvement"; f = four(g14("Left_Wrist"), [.14, .13, .08, .01], [.014, .013, .01, .01], nm14); O[c] = verdict(c, f, runs(c), STAT); five(c, lambda r: f(r, "a", "a")[1])
#%% md
RES fig14-left-hand-improvement
#%% code claim:left-right-hand-no-difference
c = "left-right-hand-no-difference"; f = absent(lambda r, m: tuple(table(r, "state", m, h, paradigm="Bilateral") for h in H2)); O[c] = verdict(c, f, runs(c, keep=noK), (("a", ""), ("b", ""))); five(c, lambda r: f(r, "a", "")[1])
#%% md
RES left-right-hand-no-difference
#%% md
## Feature sets, bilateral movement (Figure 15)
MD15
#%% code
def r15(c):
    out = {n: (r, "PCA") for n, r in G15.items()}; out["PCA states from position components"] = (G15["base"], "PCA same"); out["O3b random folds (own seed)"] = (G15r[c, 0], "PCA"); return out
for h in H2:
    for fs in FS: print(h[:5], f"{fs:9s} r XYZ", table(G15["base"], "state", "r", h, fs).mean(0).round(2), "mean %.3f" % table(G15["base"], "state", "r", h, fs).mean(), " NRMS %.3f" % table(G15["base"], "state", "NRMS", h, fs).mean())
g15 = lambda h: (lambda res, meas: [table(res[0], "state", meas, h, fs) for fs in ("main", "PLS", res[1], "LDA+PCA")])
nm15 = ("r over PLS", "r over PCA", "NRMS below PLS", "NRMS below PCA")
#%% code claim:fig15-right-hand-lda-pls-better
c = "fig15-right-hand-lda-pls-better"; f = four(g15("Right_Wrist"), [.18, .35, .02, .04], [.018, .035, .01, .01], nm15); O[c] = verdict(c, f, r15(c), STAT); five(c, lambda r: f((r, "PCA"), "a", "a")[1], G15r)
#%% md
RES fig15-right-hand-lda-pls-better
#%% code claim:fig15-left-hand-lda-pls-better
c = "fig15-left-hand-lda-pls-better"; f = four(g15("Left_Wrist"), [.25, .36, .02, .03], [.025, .036, .01, .01], nm15); O[c] = verdict(c, f, r15(c), STAT); five(c, lambda r: f((r, "PCA"), "a", "a")[1], G15r)
#%% md
RES fig15-left-hand-lda-pls-better
#%% code claim:fig15-lda-pca-no-difference
def nodiff(res, u, t):
    n, txt = 0, []
    for h in H2:
        for meas in ("r", "NRMS"): v = g15(h)(res, meas); p = pvals(v, u, t)[2]; n += p < .05; txt.append(f"{h[:5]} {meas} {v[0].mean() - v[3].mean():+.3f} (p={p:.2g})")
    return (FULL if n == 0 else PART if n == 1 else NOT), "LDA+PLS minus LDA+PCA: " + ", ".join(txt)
c = "fig15-lda-pca-no-difference"; O[c] = verdict(c, nodiff, r15(c), STAT); five(c, lambda r: nodiff((r, "PCA"), "a", "a")[1], G15r)
#%% md
RES fig15-lda-pca-no-difference
#%% md
SUMMARY
#%% code
for b in ("fig10-contra-reach-example", "fig13-bilateral-example"): O[b] = ("blocked", False)
print(pd.DataFrame([(c, o, "yes" if a else "") for c, (o, a) in O.items()], columns=["claim", "outcome", "rests on an assumption"]).to_string(index=False)); print(pd.Series([o for o, _ in O.values()]).value_counts().to_dict(), "| %.0f min" % ((time.time() - T0) / 60))
E
cd $TMPDIR/w; cat > dev.py <<'E'
import re,sys,time,pickle,os
sys.path.insert(0,sys.argv[1]); os.environ['PYTHONPATH']=sys.argv[1]; os.chdir(sys.argv[1])
if __name__=="__main__":
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, mc1
    W=os.path.dirname(os.path.abspath(__file__)); mc1.load_all=lambda: pickle.load(open(W+'/D.pkl','rb')); nf=[0]
    def show(): nf[0]+=1; plt.savefig(f'{W}/fig{nf[0]}.png',dpi=55); plt.close('all')
    plt.show=show; ns={'__name__':'nbk'}
    for part in re.split(r'(?m)^#%% ',open(W+'/cells.txt').read())[1:]:
        h,b=part.split('\n',1)
        if h.startswith('code'):
            print('\n=====',h,flush=True); t=time.time(); exec(compile(b,h,'exec'),ns); print(f'[{time.time()-t:.0f}s]',flush=True)
E
../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err; tail -5 dev.err; wc dev.txt; grep -E "^\[|s$|===" dev.txt | grep -B1 -E "^\[[0-9]{2,}" ; date -u
```

```
900  14457 118372 dev.txt
     paradigm          session  lag_s    r  lag_first  r_first  lag_last  r_last  median_abs_r_other_lags
[10s]
--
single bands: 85 s
[396s]
--
63 s
[64s]
--
===== code
[16s]
Tue Dec 22 15:20:22 UTC 2026
Shell cwd was reset to
```

**Agent**

Everything ran on the first try, in about 9 minutes, with plenty of time left. Reading the results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "==>" dev.txt; sed -n 1,175p dev.txt | cut -c1-330
```

```
251:==> fig4-informative-sites-low-bands: reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
261:==> fig4-high-bands-widespread: reproduced
275:==> fig4-ipsi-contra-maps-differ: partially_reproduced  (rests on the base reading; readings give ['not_reproduced', 'partially_reproduced', 'reproduced'])
290:==> fig5-lda-patterns-differ: reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
308:==> fig5-idle-weights-opposite-sign: reproduced
322:==> fig6-lda-separates-states: reproduced
339:==> fig7-erd-theta-alpha-beta: reproduced
352:==> fig7-weak-ers-delta: partially_reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
371:==> fig7-ers-gamma-after-movement: not_reproduced
398:==> fig8-contra-better-high-bands: partially_reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
416:==> fig8-ipsi-better-low-bands: partially_reproduced  (rests on the base reading; readings give ['not_reproduced', 'partially_reproduced', 'reproduced'])
434:==> fig8-ipsi-best-bands: partially_reproduced  (rests on the base reading; readings give ['not_reproduced', 'partially_reproduced'])
452:==> fig8-contra-best-bands: partially_reproduced
471:==> fig9a-ipsi-example: partially_reproduced
490:==> fig9b-contra-example: not_reproduced  (rests on the base reading; readings give ['not_reproduced', 'partially_reproduced'])
513:==> fig11ab-r-all-above-diagonal: partially_reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
530:==> fig11ab-nrms-below-diagonal: partially_reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
547:==> fig12-ipsi-performance: reproduced
567:==> fig12-ipsi-improvement: partially_reproduced
584:==> fig12-contra-performance: partially_reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 175,330p dev.txt | cut -c1-420
```

```
feature sets: 117 s
single bands: 85 s
orders chosen (base): {'Ipsilateral': {'position': (2, 7, 20)}, 'Contralateral': {'position': (2, 7, 15)}, 'Bilateral': {'position': (2, 3, 10)}}
orders chosen, PCA on low-level features: [1, 1, 8, 17, 23, 50, 74] (limit 100)
samples where both hands move, bilateral, of the session: {'2018-07-12_(S1)': 0, '2018-07-19_(S2)': 0, '2018-07-26_(S3)': 0, '2018-08-14_(S4)': 0, '2018-09-27_(S5)': 25, '2018-10-04_(S6)': 2}
[396s]

===== code
     paradigm  hand method  r X  r Y  r Z  r mean  r SD  NRMS mean  NRMS SD
  Ipsilateral Right  state 0.73 0.73 0.76   0.737  0.11      0.134     0.05
  Ipsilateral Right kalman 0.60 0.63 0.65   0.626  0.12      0.183     0.06
  Ipsilateral Right   plsr 0.62 0.63 0.66   0.635  0.11      0.149     0.04
Contralateral Left_  state 0.72 0.73 0.85   0.765  0.08      0.133     0.02
Contralateral Left_ kalman 0.64 0.66 0.79   0.699  0.09      0.156     0.03
Contralateral Left_   plsr 0.66 0.69 0.81   0.719  0.08      0.140     0.02
    Bilateral Right  state 0.54 0.60 0.75   0.632  0.16      0.130     0.03
    Bilateral Right kalman 0.47 0.46 0.60   0.511  0.12      0.173     0.05
    Bilateral Right   plsr 0.45 0.47 0.60   0.506  0.12      0.147     0.03
    Bilateral Left_  state 0.51 0.61 0.71   0.612  0.12      0.131     0.03
    Bilateral Left_ kalman 0.42 0.50 0.56   0.496  0.11      0.163     0.04
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > swap.py <<'E'
import pickle,sys,numpy as np; sys.path.insert(0,sys.argv[1]); import decode as de, mc1
D=pickle.load(open('D.pkl','rb'))
def mp(k,place='end'):
    q=de.prepare(k,D[k],{**de.BASE,'place':place}); s=q['s']; return {int(v):(q['U'][s==v].mean(0)-q['U'][s==0].mean(0)) for v in np.unique(s) if v}
M={k:mp(k) for k in D}
I=[M[k][1] for k in M if k[0]=='Ipsilateral']; C=[M[k][1] for k in M if k[0]=='Contralateral']
# leave-one-out validation on unilateral, using late sessions; signature = ipsi - contra, per-channel deviation within band
cen=lambda m:(m-m.mean(0))
sig=cen(np.mean(I,0)-np.mean(C,0))
def r(a,b,bands=slice(None)): return round(float(np.corrcoef(a[:,bands].ravel(),b[:,bands].ravel())[0,1]),2)
print('unilateral check (corr of map with signature, leave-one-out): ')
for n,L,O,s in (('I',I,C,1),('C',C,I,-1)):
    print(n,[r(cen(L[i]),s*cen(np.mean(np.delete(L,i,0),0)-np.mean(O,0))*s) for i in range(10)])
for k in M:
    if k[0]=='Bilateral':
        d=cen(M[k][1]-M[k][-1]); print(k[1],'right-left vs ipsi-contra all',r(d,sig),'by band',[r(d,sig,[b]) for b in range(7)], 'halves', )
        q=de.prepare(k,D[k],de.BASE); n=len(q['s'])//2; print('   halves',[r(cen(q['U'][h][q['s'][h]==1].mean(0)-q['U'][h][q['s'][h]==-1].mean(0)),sig) for h in (slice(0,n),slice(n,None))])
E
../v/bin/python swap.py entries/farrokhi-2020; sed -n 326,470p dev.txt | cut -c1-400
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 470,900p dev.txt | cut -c1-330
```

```
unilateral check (corr of map with signature, leave-one-out): 
I [0.41, 0.39, 0.19, 0.39, 0.39, 0.23, 0.3, 0.34, 0.01, -0.02]
C [0.32, 0.31, 0.38, 0.38, 0.26, 0.46, 0.23, 0.24, 0.12, 0.08]
2018-07-12_(S1) right-left vs ipsi-contra all -0.02 by band [-0.31, 0.4, 0.45, 0.04, -0.21, -0.16, -0.26] halves
   halves [-0.01, -0.01]
2018-07-19_(S2) right-left vs ipsi-contra all 0.01 by band [-0.22, 0.36, 0.25, 0.18, -0.0, -0.21, -0.44] halves
   halves [-0.03, 0.03]
2018-07-26_(S3) right-left vs ipsi-contra all 0.08 by band [-0.15, 0.35, 0.43, 0.29, 0.01, -0.24, -0.27] halves
   halves [0.09, 0.04]
2018-08-14_(S4) right-left vs ipsi-contra all -0.05 by band [-0.15, -0.11, 0.31, 0.15, -0.15, -0.33, -0.3] halves
   halves [-0.01, -0.08]
2018-09-27_(S5) right-left vs ipsi-contra all 0.08 by band [0.12, 0.11, 0.21, -0.14, 0.01, 0.17, 0.41] halves
   halves [0.14, 0.02]
2018-10-04_(S6) right-left vs ipsi-contra all 0.15 by band [0.62, -0.28, -0.36, 0.13, -0.03, 0.13, 0.31] halves
   halves [-0.02, 0.26]
Ipsilateral movement minus idle, z: {'delta': np.float64(0.05), 'theta-alpha': np.float64(-1.0), 'beta': np.float64(-0.99), 'gamma1': np.float64(-0.18), 'gamma2': np.float64(0.01), 'gamma3': np.float64(-0.47), 'hfECoG': np.float64(-0.38)} p: {'delta': np.float64(0.87983), 'theta-alpha': np.float64(0.00016), 'beta': np.float64(0.00016), 'gamma1': np.float64(0.32575), 'gamma2': np.float64(0.40568), 
Contralateral movement minus idle, z: {'delta': np.float64(0.34), 'theta-alpha': np.float64(-0.78), 'beta': np.float64(-0.96), 'gamma1': np.float64(-0.53), 'gamma2': np.float64(-0.25), 'gamma3': np.float64(-0.44), 'hfECoG': np.float64(-0.6)} p: {'delta': np.float64(0.00016), 'theta-alpha': np.float64(0.00016), 'beta': np.float64(0.00016), 'gamma1': np.float64(0.00088), 'gamma2': np.float64(0.05878
[16s]

===== code claim:fig7-erd-theta-alpha-beta
[... 141 more lines not kept]
```

```
<persisted-output>
Output too large (57.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810/tool-results/bic37op80.txt

Preview (first 2KB):
O3b random folds (own seed)        partially_reproduced  9/18 within tolerance; state r [0.6  0.7  0.69] NRMS [0.143 0.117 0.159], PLSR r [0.53 0.57 0.59] NRMS [0.156 0.161 0.179]
==> fig9a-ipsi-example: partially_reproduced
random folds, five seeds: ['9/18 within tolerance; state r [0.6  0.7  0.69] NRMS [0.143 0.117 0.159], PLSR r [0.53 0.57 0.59] NRMS [0.156 0.161 0.179]', '9/18 within tolerance; state r [0.6  0.7  0.69] NRMS [0.143 0.117 0.159], PLSR r [0.53 0.57 0.59] NRMS [0.156 0.161 0.179]', '9/18 within tolerance; state r [0.6  0.7  0.69] NR
[1s]

===== code claim:fig9b-contra-example
session ('Contralateral', '2018-04-12_(S4)') stretch from 11.52 min
base | unit 3 min, test            not_reproduced        2/15 within tolerance; state r [0.71 0.76 0.84] NRMS [0.114 0.119 0.163], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
base | unit 5 min, test            not_reproduced        4/15 within tolerance; state r [0.74 0.75 0.84] NRMS [0.108 0.112 0.149], PLSR r [0.71 0.68 0.82] NRMS [0.104 0.128 0.133]
O1a low                            not_reproduced        2/15 within tolerance; state r [0.71 0.75 0.83] NRMS [0.113 0.121 0.165], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O1a high                           not_reproduced        4/15 within tolerance; state r [0.72 0.78 0.86] NRMS [0.109 0.116 0.143], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O1b speed                          not_reproduced        2/15 within tolerance; state r [0.73 0.72 0.82] NRMS [0.103 0.131 0.153], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O1b low                            not_reproduced        2/15 within tolerance; state r [0.73 0.73 0.84] NRMS [0.103 0.131 0.141], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O1b high          
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 483,690p dev.txt | grep -v "^\[\|^$\|O1a low \|O1b low \|O1b high" | cut -c1-290
```

```
O2b centred                        partially_reproduced  3/15 within tolerance; state r [0.71 0.7  0.86] NRMS [0.109 0.143 0.129], PLSR r [0.63 0.65 0.81] NRMS [0.125 0.155 0.132]
O4b constant                       not_reproduced        0/15 within tolerance; state r [0.65 0.73 0.74] NRMS [0.13  0.126 0.197], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O5b position                       not_reproduced        2/15 within tolerance; state r [0.71 0.76 0.84] NRMS [0.114 0.119 0.163], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O5b joint                          not_reproduced        2/15 within tolerance; state r [0.71 0.76 0.84] NRMS [0.114 0.119 0.163], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
test = last min                    not_reproduced        2/15 within tolerance; state r [0.71 0.76 0.84] NRMS [0.114 0.119 0.163], PLSR r [0.7  0.69 0.82] NRMS [0.106 0.137 0.141]
O3b random folds (own seed)        partially_reproduced  3/15 within tolerance; state r [0.71 0.72 0.86] NRMS [0.11  0.128 0.134], PLSR r [0.66 0.66 0.81] NRMS [0.114 0.138 0.143]
==> fig9b-contra-example: not_reproduced  (rests on the base reading; readings give ['not_reproduced', 'partially_reproduced'])
random folds, five seeds: ['3/15 within tolerance; state r [0.71 0.72 0.86] NRMS [0.11  0.128 0.134], PLSR r [0.66 0.66 0.81] NRMS [0.114 0.138 0.143]', '3/15 within tolerance; state r [0.71 0.72 0.86] NRMS [0.11  0.128 0.134], PLSR r [0.66 0.66 0.81] NRMS [0.114 0.138 0.143]', '3/15 withi
===== code claim:fig10-contra-reach-example
900 threshold crossings; RMS distance in points (8 points are 1 SD of height), session, min
closest, all: [(1.28, '2018-04-22_(S7)', 4.73), (1.67, '2018-04-22_(S7)', 13.9), (1.85, '2018-04-22_(S7)', 6.17), (1.86, '2018-04-22_(S7)', 7.22), (1.97, '2018-04-22_(S7)', 14.27)]
closest, testing data (10 min on): [(1.67, '2018-04-22_(S7)', 13.9), (1.97, '2018-04-22_(S7)', 14.27), (2.18, '2018-04-22_(S8)', 12.57), (2.22, '2018-04-22_(S7)', 11.18), (2.26, '2018-
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 690,900p dev.txt | grep -v "^\[\|^$\|O1b low \|O1b high" | cut -c1-290; cat dev.err | head
```

```
test = last min                    partially_reproduced  5/6; r [0.46  0.556 0.713], NRMS [0.147 0.15  0.129]; paper [0.6, 0.65, 0.77, 0.13, 0.12, 0.12]
v standardised                     reproduced            6/6; r [0.552 0.594 0.753], NRMS [0.133 0.134 0.122]; paper [0.6, 0.65, 0.77, 0.13, 0.12, 0.12]
O3b random folds (own seed)        reproduced            6/6; r [0.532 0.528 0.717], NRMS [0.135 0.137 0.129]; paper [0.6, 0.65, 0.77, 0.13, 0.12, 0.12]
==> fig14-right-hand-performance: reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
random folds, five seeds: ['6/6; r [0.532 0.528 0.717], NRMS [0.135 0.137 0.129]; paper [0.6, 0.65, 0.77, 0.13, 0.12, 0.12]', '6/6; r [0.526 0.547 0.714], NRMS [0.135 0.136 0.129]; paper [0.6, 0.65, 0.77, 0.13, 0.12, 0.12]', '6/6; r [0.521 0.551 0.712], NRMS [0.136 0.136 0.13 ]; paper [0.6
===== code claim:fig14-left-hand-performance
base                               reproduced            6/6; r [0.509 0.612 0.714], NRMS [0.132 0.122 0.138]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
O1a low                            reproduced            6/6; r [0.508 0.613 0.712], NRMS [0.133 0.124 0.138]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
O1a high                           reproduced            6/6; r [0.495 0.607 0.72 ], NRMS [0.133 0.122 0.137]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
O1b speed                          partially_reproduced  3/6; r [0.452 0.54  0.626], NRMS [0.136 0.129 0.15 ]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
O2b centred                        reproduced            6/6; r [0.516 0.578 0.697], NRMS [0.131 0.125 0.138]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
O4b constant                       reproduced            6/6; r [0.527 0.625 0.724], NRMS [0.139 0.12  0.135]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
test = last min                    partially_reproduced  4/6; r [0.436 0.558 0.637], NRMS [0.15  0.131 0.142]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edit1.py <<'E'
s=open('cells.txt').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
rep('''print("Figure 9(a):", m9a)''','''L13, R13 = np.array([0.25, 0.6, 0.9, 1.1]), np.array([1.4, 1.8, 2.2, 2.4])      # Figure 13: peaks of the hand drawn as left, then as right
def match13(k, a, b, lo=8):
    d, best = D[k], (9.0, None)
    for gap in (2, 5):                                  # Figure 13 draws a double peak near 1.4 min, about 4 s apart
        x, y = reaches(d, a, gap=gap), reaches(d, b, gap=gap)
        for o in np.arange(lo, d["dur"] / 60 - 2.6, 0.01):
            u, v = x[(x >= o) & (x <= o + 2.6)] - o, y[(y >= o) & (y <= o + 2.6)] - o
            if len(u) == 4 and len(v) == 4: best = min(best, (round(float(max(np.abs(u - L13).max(), np.abs(v - R13).max())), 3), round(float(o), 2)))
    return best
m13 = sorted([(*match13(k, a, b), k[1], f"figure's left = file's {a}") for k in D if k[0] == "Bilateral" for a, b in (("Left_Wrist", "Right_Wrist"), ("Right_Wrist", "Left_Wrist"))], key=lambda r: r[0])
print("Figure 13, testing data (8 min on), both assignments of the hands:"); [print("   ", r) for r in m13]
print("Figure 9(a):", m9a)''')
a=s.index('#%% code finding-fig13-session'); b=s.index('#%% code finding-session-length')
s=s[:a]+'''#%% code finding-bilateral-hands
# Figure 13 (Results 3.5.2) and the file of the one session that matches it name the hands the other way round
k13 = ("Bilateral", m13[0][2]); d, o = D[k13], m13[0][1]; w = (d["tm"] / 60 >= o) & (d["tm"] / 60 <= o + 2.6)
print(k13[1], f"stretch from {o} min"); print("figure: hand drawn as left peaks at .25 .6 .9 1.1 min with Y rising to about 3; hand drawn as right at 1.4 1.8 2.2 2.4 min with Z to 5.7 and Y falling to about -4.4")
for h, p in d["pos"].items():
    q = reaches(d, h, gap=5); print(f"file, {h}: peaks at", (q[(q >= o) & (q <= o + 2.6)] - o).round(2), "| Z max %.1f, Y range %.1f to %.1f" % (p[w, 2].max(), p[w, 1].min(), p[w, 1].max()))
sg = {k[1]: {h[0]: "+-"[int(np.corrcoef(p[:, 1], p[:, 2])[0, 1] < 0)] for h, p in d_["pos"].items()} for k, d_ in D.items() if k[0] == "Bilateral"}
print("direction of Y in reaches, bilateral:", sg, "\\nunilateral: left hand + in", sum(np.corrcoef(d_["pos"]["Left_Wrist"].T)[1, 2] > 0 for k, d_ in D.items() if k[0] == "Contralateral"), "of 10, right hand - in", sum(np.corrcoef(d_["pos"]["Right_Wrist"].T)[1, 2] < 0 for k, d_ in D.items() if k[0] == "Ipsilateral"), "of 10")
SWAP = [k for k in D if k[0] == "Bilateral" and sg[k[1]] == {"R": "+", "L": "-"}]; print("sessions with both signs reversed, as if the hands were exchanged:", [k[1] for k in SWAP])
'''+s[b:]
rep('''W9 = {''','''W13 = (60 * m13[0][1], 60 * m13[0][1] + 156)
W9 = {k13: W13, ''')
rep('''        "fig9a-ipsi-example": [k for k in W9''','''        "fig13-bilateral-example": [k13], "fig9a-ipsi-example": [k for k in W9''')
rep('''STAT = (("a", "a")''','''def swapped(res):
    """Variant, not a reading of the paper: the hands exchanged in the sessions SWAP (see the finding above). The three-state decoder is symmetric in the two hands, so only the names change."""
    ex = {"Right_Wrist": "Left_Wrist", "Left_Wrist": "Right_Wrist"}
    return {k: ({(n[0], n[1], ex[n[2]] if k in SWAP else n[2], *n[3:]): v for n, v in r[0].items()}, r[1]) for k, r in res.items()}
STAT = (("a", "a")''')
# variants
for c,e in (("fig14-right-hand-performance","f(swapped(G['base']))"),("fig14-left-hand-performance","f(swapped(G['base']))"),("fig14-average-performance","f14(swapped(G['base']))"),
  ("fig14-right-hand-improvement",'f(swapped(G["base"]), "a", "a")'),("fig14-left-hand-improvement",'f(swapped(G["base"]), "a", "a")'),("left-right-hand-no-difference",'f(swapped(G["base"]), "a", "")'),
  ("fig15-right-hand-lda-pls-better",'f((swapped(G15["base"]), "PCA"), "a", "a")'),("fig15-left-hand-lda-pls-better",'f((swapped(G15["base"]), "PCA"), "a", "a")'),("fig15-lda-pca-no-difference",'nodiff((swapped(G15["base"]), "PCA"), "a", "a")')):
    e=e.replace("G['base']",'G["base"]')
    rep(f'\n#%% md\nRES {c}\n',f'\nprint("variant, hands exchanged in S1, S3 and S4:", {e})\n#%% md\nRES {c}\n')
rep('''same = np.array([[''','''LMS = LM["base"].copy(); ix = [i for i, k in enumerate(BIL) if k in SWAP]; LMS[ix] = LMS[ix][:, :, [1, 0, 2]]
print("variant, hands exchanged in S1, S3 and S4:", patterns(LMS, "a", ""))
same = np.array([[''')
rep('''\n#%% md\nRES fig5-idle-weights-opposite-sign''','''\nprint("variant, hands exchanged in S1, S3 and S4:", signs(LMS, "a", "both"))\n#%% md\nRES fig5-idle-weights-opposite-sign''')
rep('''\n#%% md\nRES fig7-ers-gamma-after-movement''','''
lagt = np.arange(-3, 15.1, 1.0); TC = {}
for k in UNI:
    q = de.prepare(k, D[k], de.BASE); mv, t, P = q["s"] != 0, q["t"], q["U"].mean(1); ends = t[np.where(mv[:-1] & ~mv[1:])[0]]; cl = [e for e, n in zip(ends, np.r_[ends[1:], np.inf]) if not mv[(t > e + .25) & (t < e + 15)].any() and e + 15 < t[-1] and e > 3]
    if cl: TC[k] = (np.array([[P[np.abs(t - e - L).argmin()] for L in lagt] for e in cl]).mean(0) - P[~mv].mean(0), len(cl))
fig, ax = plt.subplots(1, 2, figsize=(13, 3.6), sharey=True)
for a, p in zip(ax, ("Ipsilateral", "Contralateral")):
    m = np.mean([v[0] for k, v in TC.items() if k[0] == p], 0); [a.plot(lagt, m[:, b], label=mc1.BANDS[b]) for b in range(7)]; a.axvline(0, color="k", lw=.5); a.axhline(0, color="k", lw=.5); a.set(title=f"{p}: z-power minus idle", xlabel="s after movement end")
    print(p, "movements followed by 15 s of rest:", sum(v[1] for k, v in TC.items() if k[0] == p), "in", sum(k[0] == p for k in TC), "sessions; gamma3 minus idle at -1, 1, 2, 3, 5, 8, 12 s:", [round(float(m[int(x + 3), 5]), 2) for x in (-1, 1, 2, 3, 5, 8, 12)], "hfECoG:", [round(float(m[int(x + 3), 6]), 2) for x in (-1, 1, 2, 3, 5, 8, 12)])
ax[0].legend(ncol=2); plt.show()
dur = {p[:5]: [round(float((aft_[:, 0, b] - mov_[:, 0, b]).mean()), 2) for b in range(3, 7)] for p in ERD["base"] for aft_, mov_ in [(AFT["base", 3][p], ERD["base"][p])]}
print("variant, 0-3 s after movement minus during movement, gamma1 to hfECoG:", dur, "p:", {p[:5]: [float("%.1g" % ranksums(AFT["base", 3][p][:, 0, b], ERD["base"][p][:, 0, b]).pvalue) for b in range(3, 7)] for p in ERD["base"]})
print("sessions drawn in Figure 7, after minus idle, gamma1 to hfECoG:", {n: (lambda v: (v[0, 3:] - v[1, 3:]).round(2))(AFT["base", 3][p][i]) for n, p, i in (("ipsilateral S3", "Ipsilateral", 2), ("contralateral S10", "Contralateral", 9))})
#%% md
RES fig7-ers-gamma-after-movement''')
rep('''#%% md
RES fig11c-bilateral-better-than-others''','''#%% md
RES fig11c-bilateral-better-than-others
#%% code claim:fig13-bilateral-example
A13 = "Right_Wrist" if "Right" in m13[0][3] else "Left_Wrist"; B13 = [h for h in H2 if h != A13][0]
def f13(res, u, names="matched"):
    L, R = (A13, B13) if names == "matched" else ("Left_Wrist", "Right_Wrist"); g = lambda h, i: np.array([res[k13][0][("main", "state", h, x) + (("window",) if u == "2.6 min" else ())][i] for x in "XYZ"])
    v = np.concatenate([g(R, 1), g(L, 1), g(R, 0), g(L, 0)]); w = np.array([.11, .12, .10, .16, .12, .11, .66, .73, .78, .58, .78, .85]); n = int(within(v, w, np.maximum(.1 * w, .01)).sum())
    return (FULL if n == 12 else PART if n >= 6 else NOT), f"{n}/12; drawn as right: NRMS {v[:3].round(3)} r {v[6:9].round(2)}; drawn as left: NRMS {v[3:6].round(3)} r {v[9:].round(2)}"
c = "fig13-bilateral-example"; print("session", k13[1], "stretch from", m13[0][1], "min; the figure's left hand is the file's", A13)
O[c] = verdict(c, f13, runs(c, keep=noK), (("2.6 min", "matched"), ("4 min", "matched"))) if False else verdict(c, lambda r, u, _: f13(r, u), runs(c, keep=noK), (("2.6 min", ""), ("4 min", ""))); five(c, lambda r: f13(r, "2.6 min")[1])
print("variant, hands as the file names them:", f13(G["base"], "2.6 min", "file"))
#%% md
RES fig13-bilateral-example''')
rep(''' if False else verdict(c, lambda r, u, _: f13(r, u), runs(c, keep=noK), (("2.6 min", ""), ("4 min", "")))''','')
rep('''verdict(c, f13, runs(c, keep=noK), (("2.6 min", "matched"), ("4 min", "matched")))''','''verdict(c, lambda r, u, _: f13(r, u), runs(c, keep=noK), (("2.6 min", ""), ("4 min", "")))''')
rep('for b in ("fig10-contra-reach-example", "fig13-bilateral-example"): O[b] = ("blocked", False)','O["fig10-contra-reach-example"] = ("blocked", False)')
open('cells.txt','w').write(s)
d=open('dev.py').read()
if 'gcache' not in d:
    d=d.replace("    plt.show=show;","    import judge,hashlib; og=judge.grid\n    def gcache(D,jobs,workers=4):\n        h=hashlib.md5(repr(jobs).encode()).hexdigest(); f=f'{W}/g_{h}.pkl'\n        if os.path.exists(f): return pickle.load(open(f,'rb'))\n        r=og(D,jobs,workers); pickle.dump(r,open(f,'wb')); return r\n    judge.grid=gcache\n    plt.show=show;")
    open('dev.py','w').write(d)
E
python3 edit1.py; ../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err; tail -5 dev.err; grep -n "variant\|Figure 13\|    (" dev.txt | cut -c1-420; grep -A8 "finding-bilateral" dev.txt; grep -A22 "claim:fig13" dev.txt| cut -c1-300; grep -A4 "movements followed" dev.txt; date -u
```

```
return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
ValueError: zero-size array to reduction operation maximum which has no identity
89:Figure 13, testing data (8 min on), both assignments of the hands:
90:    (0.039, 9.51, '2018-07-12_(S1)', "figure's left = file's Right_Wrist")
91:    (0.144, 8.63, '2018-07-19_(S2)', "figure's left = file's Right_Wrist")
92:    (0.165, 11.7, '2018-07-12_(S1)', "figure's left = file's Left_Wrist")
93:    (0.185, 8.68, '2018-08-14_(S4)', "figure's left = file's Right_Wrist")
94:    (0.226, 10.77, '2018-08-14_(S4)', "figure's left = file's Left_Wrist")
95:    (0.227, 10.57, '2018-07-19_(S2)', "figure's left = file's Left_Wrist")
96:    (0.326, 9.38, '2018-09-27_(S5)', "figure's left = file's Left_Wrist")
97:    (1.626, 9.38, '2018-09-27_(S5)', "figure's left = file's Right_Wrist")
98:    (9.0, None, '2018-07-26_(S3)', "figure's left = file's Left_Wrist")
99:    (9.0, None, '2018-07-26_(S3)', "figure's left = file's Right_Wrist")
100:    (9.0, None, '2018-10-04_(S6)', "figure's left = file's Left_Wrist")
101:    (9.0, None, '2018-10-04_(S6)', "figure's left = file's Right_Wrist")
===== code finding-bilateral-hands
2018-07-12_(S1) stretch from 9.51 min
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/farrokhi-2020 && python3 - <<'E'
d=open('decode.py').read()
d=d.replace('''    lo = a if test == "nominal" else max(a, t[-1] - b)
    return t < a, (t >= lo) & (t < lo + b + 1e-6)''','''    if test == "rest":
        return t < a, t >= a
    lo = a if test == "nominal" else max(a, t[-1] - b)
    return t < a, (t >= lo) & (t < lo + b + 1e-6)''')
d=d.replace('''    "test = last min": dict(test="last"),
''','''    "test = last min": dict(test="last"), "test = all after training": dict(test="rest"),
''')
d=d.replace('''15 (12) min. Base reading: minutes 10 to 15 (8 to 12), the session as the paper describes it. Other reading:
  the last 5 (4) min of the recording.''','''15 (12) min. Base reading: minutes 10 to 15 (8 to 12), the session as the paper describes it. Other readings:
  the last 5 (4) min of the recording, and all of it after the training data (Figure 13 runs to minute 12.1).''')
d=d.replace("            out[k + (\"window\",)] = score(e[w], y[w])","            if w.any():\n                out[k + (\"window\",)] = score(e[w], y[w])")
open('decode.py','w').write(d)
E
grep -n "Other readings\|w.any" decode.py
cd $TMPDIR/w; python3 - <<'E'
s=open('cells.txt').read()
s=s.replace('verdict(c, lambda r, u, _: f13(r, u), runs(c, keep=noK)','verdict(c, lambda r, u, _: f13(r, u), runs(c, keep=lambda n: noK(n) and n != "test = last min")')
s=s.replace('print("variant, hands as the file names them:"','print("the last 4 min of the recording (from %.1f min) do not contain the stretch, so that reading is not run" % (D[k13]["dur"] / 60 - 4)); print("variant, hands as the file names them:"')
open('cells.txt','w').write(s)
E
../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err; tail -5 dev.err; grep -n "variant" dev.txt | cut -c1-420;  grep -A22 "claim:fig13" dev.txt| cut -c1-300; grep -A7 "movements followed" dev.txt; grep "==>\|all after" dev.txt | cut -c1-230; date -u
```

```
11:  15 (12) min. Base reading: minutes 10 to 15 (8 to 12), the session as the paper describes it. Other readings:
301:            if w.any():
305:variant, hands exchanged in S1, S3 and S4: ('reproduced', '7/7 bands; right-left [0.25 0.3  0.09 0.42 0.16 0.08 0.31], right-idle [-0.67 -0.68 -0.68 -0.81 -0.7  -0.6  -0.64], left-idle [-0.87 -0.9  -0.78 -0.86 -0.8  -0.84 -0.92]')
324:variant, hands exchanged in S1, S3 and S4: ('reproduced', '7/7; opposite to right [0.75 0.72 0.75 0.8  0.88 0.67 0.61], to left [0.91 0.86 0.78 0.89 0.66 0.88 0.88]')
356:variant, signed-rank test on the session differences (base): {'Ipsil': [np.float64(0.002), np.float64(0.002)], 'Contr': [np.float64(0.002), np.float64(0.002)]} | sessions with a fall: {'Ipsil': [10, 10], 'Contr': [10, 10]}
391:variant, 0-3 s after movement minus during movement, gamma1 to hfECoG: {'Ipsil': [0.15, -0.01, 0.54, 0.36], 'Contr': [0.49, 0.29, 0.56, 0.66]} p: {'Ipsil': [0.4, 0.6, 0.003, 0.03], 'Contr': [0.0005, 0.01, 0.0005, 0.0002]}
734:variant, hands as the file names them: ('not_reproduced', '3/12; drawn as right: NRMS [0.149 0.117 0.075] r [0.59 0.86 0.92]; drawn as left: NRMS [0.127 0.138 0.129] r [0.59 0.71 0.76]')
752:variant, hands exchanged in S1, S3 and S4: ('partially_reproduced', '5/6; r [0.45  0.534 0.698], NRMS [0.137 0.136 0.13 ]; paper [0.6, 0.65, 0.77, 0.13, 0.12, 0.12]')
770:variant, hands exchanged in S1, S3 and S4: ('reproduced', '6/6; r [0.603 0.677 0.769], NRMS [0.128 0.12  0.13 ]; paper [0.56, 0.66, 0.75, 0.13, 0.11, 0.13]')
788:variant, hands exchanged in S1, S3 and S4: ('reproduced', '4/4; r right 0.561, left 0.683; NRMS right 0.135, left 0.126; paper 0.67, 0.66, 0.12, 0.13')
811:variant, hands exchanged in S1, S3 and S4: ('partially_reproduced', 'r over Kalman +0.121 (p=0.0025); r over PLSR +0.121 (p=0.00072); NRMS below Kalman +0.037 (p=1.6e-08); NRMS below PLSR +0.015 (p=0.021); paper [0.14, 0.15, 0.1, 0.02]')
834:variant, hands exchanged in S1, S3 and S4: ('partially_reproduced', 'r o
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
rows=[];cur=None
for l in open('dev.txt'):
    if l.startswith('===== code claim:'): cur=[];name=l.split('claim:')[1].strip()
    m=re.match(r'(.{34}) (reproduced|partially_reproduced|not_reproduced) ',l)
    if m and cur is not None: cur.append((m[1].strip(),m[2]))
    if l.startswith('==>') and cur:
        b=cur[0][1]; print(name,b,len(cur),[(a,o[:4]) for a,o in cur if o!=b]); 
E
grep -n "random folds, five" dev.txt | grep -o "'[a-z_]*reproduced'" | sort | uniq -c
cd  ls schemas; python3 -c "
import yaml,json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s)[:7000])"; cat questions/farrell-2020.yaml | head -30; git status --short | head
```

```
fig4-informative-sites-low-bands reproduced 7 [('base | unit b, test', 'part'), ('8 bins', 'part'), ('O2b centred', 'part')]
fig4-high-bands-widespread reproduced 6 []
fig4-ipsi-contra-maps-differ not_reproduced 7 [('base | unit high bands, test level', 'repr'), ('8 bins', 'part'), ('32 bins', 'part'), ('O8b nearest neighbours', 'part'), ('O2b centred', 'part'), ('training data', 'part')]
fig5-lda-patterns-differ reproduced 8 [('base | unit b, test', 'part'), ('O1a high', 'part')]
fig5-idle-weights-opposite-sign reproduced 12 []
fig6-lda-separates-states reproduced 10 []
fig7-erd-theta-alpha-beta reproduced 8 []
fig7-weak-ers-delta partially_reproduced 8 [('O1b low', 'repr')]
fig7-ers-gamma-after-movement not_reproduced 14 []
fig8-contra-better-high-bands partially_reproduced 19 [('base | unit a, test i 3bands', 'repr'), ('base | unit a, test ii 4bands', 'repr'), ('base | unit b, test ii 4bands', 'repr'), ('base | unit a, test ii 3bands', 'repr'), ('base | unit b, test ii 3bands', 'repr')]
fig8-ipsi-better-low-bands partially_reproduced 14 [('base | unit a, test ii low', 'repr'), ('base | unit b, test ii low', 'repr'), ('O2b centred', 'not_'), ('O3b random folds (own seed)', 'not_')]
fig8-ipsi-best-bands partially_reproduced 14 [('base | unit b, test b', 'not_')]
fig8-contra-best-bands partially_reproduced 14 []
fig9a-ipsi-example partially_reproduced 14 []
fig9b-contra-example not_reproduced 14 [('O2b centred', 'part'), ('O3b random folds (own seed)', 'part')]
fig11ab-r-all-above-diagonal partially_reproduced 13 [('O1b low', 'repr')]
fig11ab-nrms-below-diagonal partially_reproduced 13 [('O1b low', 'repr'), ('O3b random folds (own seed)', 'repr')]
fig12-ipsi-performance reproduced 13 []
fig12-ipsi-improvement partially_reproduced 16 []
fig12-contra-performance partially_reproduced 13 [('O3b random folds (own seed)', 'repr')]
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for c in fig4-informative fig8-contra-better fig11ab-r fig12-unilateral-nrms-imp ; do :; done; grep -E "O1b low|O1b high|O1a low" dev.txt | grep -n "120\|fig" | cut -c1-200; grep -A24 "claim:ipsi-contra\|claim:left-right" dev.txt | grep "O1b low\|O2b" | cut -c1-200; cat entries/fouke-2025/README.md | head -60; python3 - <<'E'
import json
s=json.load(open('schemas/entry.schema.json')); print(json.dumps(s)[:3000])
E
sed -n 180,330p tools/entry.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig7.png"
}
```

```
41:O1a low                            partially_reproduced  116/120: Ipsil kalman 27/30, Ipsil plsr 29/30, Contr kalman 30/30, Contr plsr 30/30
42:O1b low                            reproduced            120/120: Ipsil kalman 30/30, Ipsil plsr 30/30, Contr kalman 30/30, Contr plsr 30/30
43:O1b high                           partially_reproduced  116/120: Ipsil kalman 27/30, Ipsil plsr 30/30, Contr kalman 30/30, Contr plsr 29/30
44:O1a low                            partially_reproduced  111/120: Ipsil kalman 29/30, Ipsil plsr 26/30, Contr kalman 29/30, Contr plsr 27/30
45:O1b low                            reproduced            117/120: Ipsil kalman 29/30, Ipsil plsr 28/30, Contr kalman 30/30, Contr plsr 30/30
46:O1b high                           partially_reproduced  116/120: Ipsil kalman 29/30, Ipsil plsr 29/30, Contr kalman 29/30, Contr plsr 29/30
O1b low                            reproduced            r 0.747 against 0.726, p=0.67; NRMS 0.134 against 0.133, p=0.24
O2b centred                        partially_reproduced  r 0.785 against 0.707, p=0.005; NRMS 0.127 against 0.139, p=0.69
O1b low                            partially_reproduced  r 0.587 against 0.504, p=0.05; NRMS 0.138 against 0.142, p=0.73
O2b centred                        reproduced            r 0.624 against 0.597, p=0.38; NRMS 0.135 against 0.131, p=0.8
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
[... 177 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls fig*.png | wc -l; ../v/bin/python - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt,glob
f=[f'fig{i}.png' for i in range(1,11)]
fig,ax=plt.subplots(5,2,figsize=(20,26))
for a,n in zip(ax.flat,f):
    try: a.imshow(plt.imread(n)); a.set_title(n)
    except Exception as e: print(e)
    a.axis('off')
plt.tight_layout(); plt.savefig('all.png',dpi=65)
E
```

```
8
[Errno 2] No such file or directory: 'fig9.png'
[Errno 2] No such file or directory: 'fig10.png'
Shell cwd was reset to
```

**Agent**

The decoded traces even show the paper's false positives near 1.9 min in Figure 9(a). A quick look at the other figures, then I'll write the text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; ../v/bin/python - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,2,figsize=(20,20))
for a,i in zip(ax.flat,range(1,9)): a.imshow(plt.imread(f'fig{i}.png')); a.axis('off')
plt.tight_layout(); plt.savefig('all.png',dpi=70)
E
cat entries/fouke-2025/requirements.lock.txt | head -5; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))['properties']['findings']; print(json.dumps(s)[:3500])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
# This file was autogenerated by uv via the following command:
#    uv pip compile --python-version 3.13 requirements.in -o requirements.lock.txt
acres==0.5.0
    # via bidsschematools
aiohappyeyeballs==2.7.1
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included
[... 1 more lines not kept]
```

Result: no output.

**Agent**

Now computing the `measured` values, and applying small fixes: units wording, print format, and saturation by channel.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('cells.txt').read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('pd.set_option(','np.set_printoptions(legacy="1.25", linewidth=200); pd.set_option(')
rep('sd_uV=','sd=')
rep('''+ ", " + BIL[0][1] + ", training data"''','')
rep('''print("percent of samples with any channel at the +-3413 limit of the recorder:"); print(info.groupby("paradigm").clipped_pct.describe()[["min", "50%", "max"]].round(3))''',
'''# share of samples with a channel at the limit of the recorder (+-3413 in the file's units), and the channels that reach it
for k, d in D.items():
    if d["clip"] > 0.001: print(k, "%.1f%% of samples; channels clipped in more than 0.1%% of samples: %d, worst channel %d in %.1f%%" % (100 * d["clip"], (d["clip_ch"] > .001).sum(), d["clip_ch"].argmax() + 1, 100 * d["clip_ch"].max()))
print("sessions with less than 0.1%:", sum(d["clip"] <= 0.001 for d in D.values()), "of", len(D))''')
# claims-quoting: electrode cell tag
rep('''#%% code
c = np.mean([d["cc"]''','''#%% code finding-electrode-order
c = np.mean([d["cc"]''')
open('cells.txt','w').write(s)
E
cd - >/dev/null; sed -i 's/clip=float(clip.any(1).mean()), /clip=float(clip.any(1).mean()), clip_ch=clip.mean(0), /' entries/farrokhi-2020/mc1.py; grep -c clip_ch entries/farrokhi-2020/mc1.py
cd $TMPDIR/w; (sed 's/^r=np.random.*//;/^from sklearn/,$d' ld.py > ld2.py; ../v/bin/python ld2.py entries/farrokhi-2020; cat >> dev.py <<'E'
    exec('''
import json
b=G["base"]; M={}
def ex(k,h,i,m,w): return np.array([b[k][0][("main",m,h,x)+(("window",) if w else ())][i] for x in "XYZ"])
sr,sn,pr,pn=[ex(ka,HAND[ka[0]],i,m,1) for m,i in (("state",0),("state",1),("plsr",0),("plsr",1))]; M["fig9a-ipsi-example"]=[sr-pr,pn-sn,sr,pr,sn,pn]
sr,sn,pr,pn=[ex(kb,HAND[kb[0]],i,m,1) for m,i in (("state",0),("state",1),("plsr",0),("plsr",1))]; M["fig9b-contra-example"]=[sr,pr,pn-sn,sn,pn]
M["fig13-bilateral-example"]=[ex(k13,B13,1,"state",1),ex(k13,A13,1,"state",1),ex(k13,B13,0,"state",1),ex(k13,A13,0,"state",1)]
for p,c in (("Ipsilateral","ipsi"),("Contralateral","contra")):
    v=[table(b,m,paradigm=p).mean() for m in ("state","kalman","plsr")]; M[f"fig12-{c}-performance"]=[v]; M[f"fig12-{c}-improvement"]=[[v[0]-v[1],v[0]-v[2]]]
M["fig12-unilateral-nrms"]=[[table(b,"state","NRMS",paradigm=p).mean() for p in ("Ipsilateral","Contralateral")]]
for h,c in zip(H2,("right","left")):
    M[f"fig14-{c}-hand-performance"]=[table(b,"state","r",h).mean(0),table(b,"state","NRMS",h).mean(0)]
    g=lambda res,ms,meas,s: [s*(ms(meas)[0].mean()-x.mean()) for x in ms(meas)[1:3]]
    M[f"fig14-{c}-hand-improvement"]=[g(0,lambda q:g14(h)(b,q),"r",1),g(0,lambda q:g14(h)(b,q),"NRMS",-1)]
    M[f"fig15-{c}-hand-lda-pls-better"]=[g(0,lambda q:g15(h)((G15["base"],"PCA"),q),"r",1),g(0,lambda q:g15(h)((G15["base"],"PCA"),q),"NRMS",-1)]
M["fig14-average-performance"]=[[table(b,"state",q,h).mean() for q in ("r","NRMS") for h in H2]]
json.dump({c:[round(float(x),3) for v in l for x in v] for c,l in M.items()},open(W_+"/measured.json","w"),indent=0)
json.dump(O,open(W_+"/O.json","w"))
''',{**ns,'W_':W})
E
../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err); tail -3 dev.err; tr -d '\n' < measured.json; grep -A22 "finding-satur" dev.txt; grep "fig9b" -A3 dev.txt | cut -c1-300; grep "worst\|state-based r by" -A2 dev.txt | head -5; date -u
```

```
1
161.42876386642456 2.413028
    rows.append([res[k][0][feat, method, h, d][m] for d in de.DIRS])
                 ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
KeyError: ('main', 'state', 'Right_Wrist', 'X')
/bin/bash: line 42: measured.json: No such file or directory
===== code finding-saturation
('Ipsilateral', '2018-04-29_(S2)') 1.9% of samples; channels clipped in more than 0.1% of samples: 7, worst channel 30 in 0.8%
('Ipsilateral', '2018-05-03_(S3)') 0.2% of samples; channels clipped in more than 0.1% of samples: 1, worst channel 7 in 0.2%
('Ipsilateral', '2018-05-03_(S4)') 3.5% of samples; channels clipped in more than 0.1% of samples: 6, worst channel 7 in 3.3%
('Ipsilateral', '2018-05-03_(S5)') 7.5% of samples; channels clipped in more than 0.1% of samples: 64, worst channel 7 in 7.1%
('Ipsilateral', '2018-05-06_(S6)') 5.6% of samples; channels clipped in more than 0.1% of samples: 13, worst channel 7 in 4.1%
('Ipsilateral', '2018-05-10_(S7)') 10.4% of samples; channels clipped in more than 0.1% of samples: 14, worst channel 7 in 9.2%
('Ipsilateral', '2018-05-10_(S8)') 13.3% of samples; channels clipped in more than 0.1% of samples: 13, worst channel 7 in 11.6%
sessions with less than 0.1%: 19 of 26
[0s]

===== code finding-motion-sampling
motion time steps, ms (described: 20):  smallest 3, median 20, largest 249; motion record longer than ECoG by 1.8 to 7.0 s
[0s]
[... 30 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (first message) asked me to act as **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/farrokhi-2020`), following `docs/protocol.md` exactly (version **`pilot-20`**), Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/farrokhi-2020`. Target: paper doi:10.1088/1741-2552/ab848b (Farrokhi & Erfanian 2020), dataset CRCNS:mc-1. Key instructions:
- Claims file `claims/farrokhi-2020.yaml` is binding: do not change a claim's statement, expected values or criterion. Method details it lacks come from the paper, with the passage cited; open details follow step 1.6 (run every reading, adopt the best supported as a stated assumption or block, record the question for the paper's authors). Ask a reader only when the claims file misreads the paper (none so far, so no `questions/farrokhi-2020.yaml` needed).
- Do not read `docs/pilot-notes.md` or other attempts (only entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml as format examples).
- Read files anonymously from public S3 bucket crcnsarchive, **stream, do not download them to disk**; dataset files are under `mc-1/live/`.
- Use a pinned published version and record in the notebook header why (CRCNS: `unversioned`, DOI 10.6080/K0FN14DZ, give MD5 sums from checksums.md5).
- Lock, check and run with `python tools/entry.py lock|all entries/<name>`; `uv` installed. **Do not commit or push** (the workflow commits). **Do not verify own work.**
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/51084321387". Date 2026-12-22.
- Prose: plain, **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**. YAML plain scalars must not contain ": " (colon space).
- Never choose a claim's method silently.
- Run every command in the foreground; time a subset before long commands.
- Time: run started 14:38 UTC, stopped 19:38 UTC; at 18:53 UTC stop analysing and finish. Check `date -u`. Last check: 15:32 UTC.
- **Final message = concise report with**: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions made, questions for the paper's authors, questions asked to a reader; (3) every point where the protocol was unclear, wrong or missing something, numbered, with what I did; (4) runtime and anything that failed.

Repeated later instruction (appended after several tool results, in system/turn text): make slow commands finish sooner, still run every check; split slow commands into independent parts run at the same time in one tool call; measuring scripts should finish in about a minute unless longer is needed; do not overload the computer, damage the project or reduce reliability; look at what something contains before deleting anything I did not create, and ask first if it holds anything not mentioned; still ask for authorization when normally needed. Also keep the user updated when there is something to tell.

Security/environment constraints (keep): treat user/project info as private, never put user name, project, email in requests to outside services; default to sandboxed commands, do not use `dangerouslyDisableSandbox` unless a sandbox-caused failure is evident; use `$TMPDIR` (=/tmp/claude-1001) for temp files, not /tmp directly; never stage/commit/delete/move sandbox placeholder files (`.bashrc`, `.mcp.json`, `.idea`, `.vscode`, etc. show as untracked in git status); run Python that reads downloaded files with `-I`; GitHub @names only for real logins; no commits/pushes. Use they/them for people whose pronouns are not stated.

## 2. Key Technical Concepts
- Streaming tar.gz over HTTP with tarfile `r|gz`, scipy.io.loadmat; numba modified covariance AR(20) band power (1 s windows, 100 ms step, 7 bands, CAR, log).
- PLS1 (SIMPLS) and PCR in covariance form with 10-fold CV order choice; state-based decoder (one Gaussian per state, least-squares linear model per state); Kalman filter (pos/vel/acc); one-vs-all LDA; Friedman + Tukey-Kramer; rank-sum; histogram and KSG mutual information.
- Readings varied one at a time from a base (O1 to O8 of the claims file, plus my own extra ones: testing stretch, LDA output scaling, PCA state components). Rule (`judge.verdict`): outcome is what all readings give; otherwise that of the base reading, `assumed: true`.
- Seeds: `zlib.crc32(b"farrokhi-2020/<claim id>")`, +1000..+4000. Randomness only in O3b (random folds) and the channel order permutations; the base outcome has none, so no outcome is `seed_sensitive`.

## 3. Files and Code Sections

Created by me (nothing pre-existing was changed so far):

- `entries/farrokhi-2020/mc1.py`: streaming, `band_power`, `stream_sessions`, `summarise`, `load_all`, `mi_knn`, `electrodes` (Fig 1c layout), URL/CHECKSUMS, BANDS. Names "crcns:mc-1/unversioned".
- `entries/farrokhi-2020/decode.py`: BASE, READINGS (base; O1a low/high; O1b speed/low/high; O2b centred; O3b random folds; O4b constant; O5b position/joint; "test = last min"; "test = all after training"; "v standardised"), `interp_pos, moving, times, split, pls1, pcr, Moments.fit, posterior, state_model, kalman, score, lda_filters, prepare, run, tukey_friedman, rank_sum, mi_hist`. Docstring states assumptions (thresholds, test stretch, order limits 40/100, ridge, v scaling, PCA).
- `entries/farrokhi-2020/judge.py`: `seeds, grid` (4 spawned processes), `table, units, pvals, verdict, within`, FULL/PART/NOT.
- STILL MISSING in the entry: `entry.yaml`, `requirements.in`, `requirements.lock.txt`, the notebook (e.g. `reproduce_farrokhi_2020.ipynb`), `README.md`; and `attempts/farrokhi-2020-01.yaml`.

Dev files in `$TMPDIR/w` (/tmp/claude-1001/w):
- `cells.txt`: full notebook source, blocks `#%% md` / `#%% code tag`. It has placeholders still to be replaced: `HEADER`, `MDMI`, `MDLDA`, `MDERD`, `MD8`, `MD9`, `MDB`, `MD15`, `RES <claim id>` (one per claim, to become "**Result: <outcome>.** ..." markdown), `SUMMARY` (must become a "## Summary" heading section, since handover strips from "## Summary" on).
- `build.py cells.txt out.ipynb`: builds the notebook. `dev.py <entry dir>`: runs cells with features from `D.pkl` and cached decoding grids (`g_*.pkl`), figures `fig1..8.png`; run with `../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err`. `dev.txt` holds the latest complete output. Venv: `$TMPDIR/v` (numpy scipy pandas matplotlib h5py fsspec aiohttp requests scikit-learn pymupdf numba).
- entry needs (requirements.in): numba, numpy, scipy, pandas, matplotlib.

Planned edits to cells.txt before building: 
  - insert before each claim code cell a md cell `### <id>` with the claim's quote, statement and source (auto-generate from claims yaml);
  - add `np.set_printoptions(legacy="1.25")` in the import cell to avoid `np.float64(...)` prints;
  - rename `sd_uV` column to `sd` (file gives no unit for ECoG);
  - add/tag finding cells: `finding-channel-order` on the electrode layout cell, and a small ECoG-unit/description one if used (variable names `ECoG_time`, `Motion_time`, `Right_Wrist`, `Left_Wrist`, `Fsm` differ from the description's);
  - existing finding tags: `finding-y-axis-sign`, `finding-bilateral-hands`, `finding-session-length`, `finding-saturation`, `finding-motion-sampling`;
  - notebook header: paper, dataset/version and why (unversioned, only published files, MD5s data.tar.gz 67c01682ae5f67077783f105d59dee54), text the claims file was written from (revised manuscript JNE-103206.R2, header calls it version of record), table of claims tested/blocked, assumptions with reasons.
  - minor: shorten Fig 6 titles (they overlap) and xlabel clipping in the time course figure.

Format facts: entry.yaml fields as in fouke-2025 (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[path,title,runtime_minutes], helpers list, related: `crcns:mc-1/unversioned` uses_data, `doi:10.1088/1741-2552/ab848b` reproduces; `python` is set by lock). Attempt: schema_version 3, id farrokhi-2020-01, datasets [{archive crcns, id mc-1, version unversioned, doi 10.6080/K0FN14DZ, relation primary}], paper, date, entry, provenance, outcomes (claim, outcome, blocked_by, notebook, output `claim:<id>`, measured, assumed, notes, deviations), findings (kind, about, statement, severity for data findings, notebook, output). README and summary must include: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Checker rejects outputs in the committed notebook, >200-number literals, local paths, embedded images.

## 4. Errors and fixes
- `python3` of the system lacks numpy: made a uv venv in `$TMPDIR/v`.
- `vec2.py | head` BrokenPipe: harmless.
- First Figure 13 search wrongly concluded no session matches (gap merging and hand assignment); corrected by allowing merge gap 5 s and both hand assignments: S1 matches with hands exchanged.
- dev run crashed ("zero-size array") because the Fig 13 stretch lies outside the "last 4 min" testing data: `run` now scores a window only `if w.any()`, and fig13 excludes the "test = last min" reading, with a printed explanation. Added reading "test = all after training". The rerun completed with no error.
- User feedback: only the repeated request to make slow commands faster (see section 1).

## 5. Checks run and results
- Survey: 26 sessions (10 Contralateral, 10 Ipsilateral, 6 Bilateral), 64 channels, 1 kHz, motion 50 Hz, no NaN, ~74 s to stream; full `load_all` 157 s, peak 2.5 GB. Full analysis on first run about 8 min plus load (grids: decoders 43 s, random folds 151 s, feature sets 117 s, single bands 85 s, MI 63 s) so ~11 to 13 min expected; not yet run through `entry.py`.
- AR power matches a direct least-squares computation (-0.1487 both). kNN MI agrees with sklearn (0.494, theory 0.5). No failed AR fits. (The planned 40 vs 160 point frequency grid comparison mentioned in mc1.py's docstring, "the notebook compares it with 160 points", has NOT been implemented: add a small cell or remove the sentence.)
- Clock: decoded movement peaks at lag -0.2 to 0.2 s in all sessions, first and last thirds alike, so clock shared, no drift; extra motion (1.8 to 7.0 s) is at the end. No duplicates (max cross-session height correlation 0.28; 26 distinct ECoG md5).
- Session matches by trajectory: Fig 7(a)=Ipsilateral 2018-05-03_(S3) (0.011 min), Fig 7(b)=Contralateral 2018-05-31_(S10) (0.023), Fig 9(a)=Ipsilateral 2018-05-03_(S5) from 10.91 min (0.017; next 0.148), Fig 9(b)=Contralateral 2018-04-12_(S4) from 11.52 min (0.031; next 0.373), Fig 13=Bilateral 2018-07-12_(S1) from 9.51 min (0.039; next 0.144) with hands exchanged.
- Channel order: rank correlation of signal correlation with distance on Fig 1(c) layout -0.739; random orders lowest about -0.13; shuffled within rows lowest about -0.70, share at or below 0; mirror -0.726; alternate rows reversed -0.683; nearest partner adjacent for 61 of 64 (6.6 expected). Consistent with Figure 1(c) numbering.
- Hand swap from ECoG (swap.py, not in notebook): inconclusive (right-left map vs ipsi-contra signature -0.05 to 0.15).
- Fig 10: closest testing reaches all similar (contralateral 04-22 S7 at 13.90 min 1.67 pt, S7 14.27 1.97, S8 12.57 2.18; best overall S7 4.73 min 1.28), no unique reach.
- Null reference: r in Z with estimate shifted mean -0.015, range -0.21 to 0.13.

### Outcomes (base reading; "A" = assumed true because readings differ) and key numbers
1. fig4-informative-sites-low-bands: reproduced, A. 10/10 pairs (ratios I: delta Ps 1.31, theta-alpha 1.52, gamma1 1.12, beta Cs-As 1.90, beta Ps 1.56; C: 1.61, 1.73, 1.05, 2.13, 1.95). Partial (9/10) under region reading b, 8 bins, centred.
2. fig4-high-bands-widespread: reproduced (all). Coverage high vs low I 0.99/0.59, C 0.96/0.45.
3. fig4-ipsi-contra-maps-differ: partially, A. Base (shape vs delta,beta): map correlations [.85 .91 .92 .42 .03 .44 .33]; only gamma1 differs more. Level vs delta,beta not; shape vs high bands not; level vs high bands reproduced (level diff [.30 .19 .19 .21 .16 .16 .10]).
4. fig5-lda-patterns-differ: reproduced, A. 7/7 (right-left r 0.23 to 0.46; with idle -0.68 to -0.91); unit norm and O1a high give 6/7 partial. Same map across sessions correlates only 0.06 to 0.23 (idle 0.30 to 0.51). Swap variant 7/7.
5. fig5-idle-weights-opposite-sign: reproduced (all), fractions 0.69 to 0.88. Swap variant reproduced.
6. fig6-lda-separates-states: reproduced (all), 6/6; LDA train 1.73 to 3.42, test 1.34 to 2.00; low-level 0.23 to 0.53. Training favours v.
7. fig7-erd-theta-alpha-beta: reproduced (all). I -1.00/-0.99, C -0.78/-0.96, p 0.00016; 10/10 sessions; signed-rank 0.002.
8. fig7-weak-ers-delta: partially, A. I +0.05 (p 0.88), C +0.34 (p 0.00016); O1b low gives reproduced (I +0.12, p 0.05).
9. fig7-ers-gamma-after-movement: not reproduced (all readings; 0/8, one gives 1/8). I [-0.05 -0.00 0.08 -0.01], C [-0.08 0.03 0.15 0.06], delta +0.21/+0.17. Nuance: after isolated movements (295 I, 143 C followed by 15 s rest) gamma3 minus idle at 2 to 3 s is +0.27/0.37 (I) and +0.62/0.57 (C), decaying over about 10 s, so elevated power remains in the criterion's idle baseline; after vs during movement gamma3 +0.54/+0.56, hf +0.36/+0.66 (p .003/.0005, .03/.0002); Fig 7 sessions S3 [-0.12 -0.11 0.27 0.13], S10 [0.29 0.61 0.57 0.42].
10. fig8-contra-better-high-bands: partially, A. Differences gamma1..hf +0.033 (p .6), +0.097 (.03), +0.130 (1e-5), +0.166 (4e-4); pooled +0.107 p 5.7e-7. Reproduced for 3 band reading (unit a) and pooled tests. 
11. fig8-ipsi-better-low-bands: partially, A. theta-alpha +0.075 (p .001), beta +0.026 (.2); pooled +0.051 p .0015 (reproduced); centred and random folds not reproduced.
12. fig8-ipsi-best-bands: partially, A. Order theta-alpha .75, beta .74, delta, gamma3 (median, .61), gamma1, gamma2 .54, hfECoG .42; beta p 1.4e-5, gamma2 below median; not reproduced for unit b/test b (p .058).
13. fig8-contra-best-bands: partially (all). gamma3 .74 (p 7.4e-5) top, beta, theta-alpha, gamma2 .64 is the median band.
14. fig9a-ipsi-example: partially (all). 14/18 (3 min), 16/18 (5 min); state r .70 .75 .78 NRMS .112 .105 .130; PLSR r .49 .54 .56 NRMS .127 .143 .153. measured order: dr, dn, state r, PLSR r, state NRMS, PLSR NRMS.
15. fig9b-contra-example: not reproduced, A. 2/15; state r .71 .76 .84 NRMS .114 .119 .163; PLSR r .70 .69 .82 NRMS .106 .137 .141 (PLSR much better than paper); centred and random folds give partial. measured order: state r, PLSR r, dNRMS, state NRMS, PLSR NRMS.
16. fig10-contra-reach-example: blocked, metadata_insufficient (reach/session not identified in paper; no unique match).
17. fig11ab-r-all-above-diagonal: partially, A. 116/120 (I Kalman 27, PLSR 29, C 30, 30); O1b low 120/120 reproduced.
18. fig11ab-nrms-below-diagonal: partially, A. I 29, 26; C 29, 27; O1b low and random folds reproduced.
19. fig12-ipsi-performance: reproduced (all). .737/.626/.635 (SD .11 .12 .11).
20. fig12-ipsi-improvement: partially (all). +0.111 (p 7e-7), +0.103 (p 3e-6); p<0.0001 reached under unit a/Friedman; PLSR gain outside tolerance.
21. fig12-contra-performance: partially, A. .765/.699/.719 (PLSR above .62±.08); random folds reproduced (.723 .672 .686).
22. fig12-contra-improvement: partially (all). +0.067 (p 2.8e-14), +0.046 (p 3e-4).
23. fig12-unilateral-nrms: reproduced (all). .134 (SD .05), .133 (SD .02).
24. fig12-unilateral-nrms-improvement: reproduced, A. 4/4: I Kalman .048 (2e-11), PLSR .014 (.013); C Kalman .023 (9e-12), PLSR .008 (.0055); other unit/tests give 2 to 3 of 4 partial.
25. ipsi-contra-no-difference: reproduced, A. r .765 vs .737 p .45; NRMS .133 vs .134 p .32; centred gives partial (r p .005).
26. fig11c-bilateral-better-than-others: reproduced, A. r PLSR +.118 (9e-8), Kalman +.118 (2e-8), NRMS +.015 (1e-4), +.038 (6e-16); unit b/rank-sum partial (NRMS PLSR p .065). Points better 34,34,35,36 of 36.
27. fig13-bilateral-example: partially, A. 7/12 with matched (exchanged) hands: drawn as right NRMS .127 .138 .129 r .59 .71 .76; drawn as left NRMS .149 .117 .075 r .59 .86 .92 (measured order: right NRMS, left NRMS, right r, left r); 4 min reading 1/12, speed labels and random folds 5/12 not reproduced; with file's hand names 3/12. Stretch 9.51 to 12.11 min runs past minute 12, so base testing data misses the last 0.11 min.
28. fig14-right-hand-performance: reproduced, A. r .544 .599 .753 NRMS .133 .134 .122; last min/all after training partial (5/6). Swap variant partial 5/6 (r .45 .534 .698).
29. fig14-left-hand-performance: reproduced, A. r .509 .612 .714 NRMS .132 .122 .138; speed labels, other test stretches, random folds partial. Swap variant reproduced (r .603 .677 .769).
30. fig14-average-performance: reproduced, A. r .632/.612 NRMS .130/.131; speed, last min partial 3/4. Swap 4/4 (r .561/.683).
31. fig14-right-hand-improvement: partially, A. +.121 (.0025), +.126 (9e-5), NRMS .043 (2e-8), .018 (.021); unit b/test b not reproduced.
32. fig14-left-hand-improvement: partially (all). +.115 (4e-6), +.110 (7e-4), .032 (2e-8), .013 (.0044).
33. left-right-hand-no-difference: reproduced, A. r .632 vs .612 p .53; NRMS .130 vs .131 p .95; O1b low partial (r p .05). Swap variant partial (r .561 vs .683 p .015).
34. fig15-right-hand-lda-pls-better: partially, A. +.172 (4e-4), +.286 (1.5e-9), .022 (4e-4), .030 (8e-9); centred and constant reproduced; unit b/test b not. Swap partial.
35. fig15-left-hand-lda-pls-better: reproduced, A. +.242 (2e-4), +.373 (6.5e-10), .020 (6e-4), .031 (6.5e-10); most other readings partial. Swap partial.
36. fig15-lda-pca-no-difference: reproduced (all). Right r +.044 (p .16), NRMS -.005 (.27), left r +.050 (.57), NRMS -.005 (.41); p does not exceed 0.5 for all.
Totals: 17 reproduced, 16 partially, 2 not reproduced, 1 blocked. (Recheck exact numbers against the final executed notebook.)

### Findings to record
Data: (a) hands exchanged in bilateral S1 (2018-07-12) between file and Figure 13; peak times .25 .63 .88 1.10 (file Right) and 1.36 1.81 2.19 2.38 (file Left), Z max 4.6/5.9; Y signs reversed the same way in S1, S3 (07-26), S4 (08-14), suggesting the same exchange there (unproven for S3, S4; ECoG did not settle it), metadata_error, **critical**, tag finding-bilateral-hands. (b) Y axis sign: ipsilateral S3 is the mirror of Figure 7(a) (Y to +3.4..+3.8 where figure shows -3.5..-4), other 9 ipsilateral negative; bilateral S2 and S5 have Y positive for both hands (S5 right X negative), metadata_error, major, finding-y-axis-sign. (c) session lengths longer than described (unilateral 15.12 to 17.23 min; bilateral 12.58 to 17.07 vs 12), minor. (d) recorder saturation at ±3413 in ipsilateral sessions, up to 13.26% of samples with a clipped channel (S8 13.26, S7 10.39, S5 7.51, S6 5.61, S4 3.49, S2 1.89), minor, finding-saturation. (e) motion timestamps irregular (3 to 249 ms, median 20), motion longer than ECoG, minor. (f) no electrode positions, channel order or ECoG unit in files; variable names differ from description, metadata_insufficient minor, finding-channel-order.
Paper: methods_unavailable (no code; questions for authors): movement label rule (O1); testing stretch for longer recordings and interval place, folds, constant term (O2 to O4); Kalman state (O5); MI estimator (O8); test and unit behind p-values (O6, O7) and what ± is; Figure 10 session/reach not identified; Figure 7 measure/baseline. paper_inconsistency: values/p bounds listed in the claims file header (left hand Z r .75±.07 vs .77±.09, SDs, p bounds, 3.1 vs 4.4).
Reasons for base readings: O1a Fig 2 and Fig 7 dashed lines enclose whole excursions; O2a asynchronous decoding from the interval up to t; O3a windows overlap 900 ms so random folds leak; O4a eq. 10 as printed; O5a ref 77 and Fig 3 separate directions; O6a Fig 11 points, Fig 12 spread; O7a "Friedman test followed by Tukey-Kramer" for >2 methods; O8a histogram standard; testing data minutes 10 to 15 / 8 to 12 per section 2.2.

Protocol points noted for the report (candidates): claims file defines base readings but protocol is silent on which reading wins when several are "varied one at a time"; seeds when a random reading is not the base; recordings longer than described leave test stretch open; protocol/crcns.md speaks of zip but this is a tar.gz that can only be streamed sequentially; how to test hand-specific claims when labels conflict with the paper (kept file labels, showed swap variant); a cell for each finding "loads only what it needs" is impractical with a single 5.5 GB stream; "attempts" harness/provenance strings; blocked reason for unidentified example (metadata_insufficient vs methods_underspecified); vector figure reading for matching.

## 6. All user messages
1. The full task message (summarised in section 1), with system-reminders on git status and attribution.
2. A message containing only an image coordinate note: "[Image: original 2940x900, displayed at 2000x612. Multiply coordinates by 1.47 to map to original image.]" (no new request).
3. The present request for a text-only summary.
(Speed instructions quoted in section 1 arrived with tool results as system text.)

## 7. Pending Tasks
- Write text into cells.txt (header, section intros, Results, Summary), do the planned edits, build the notebook into the entry.
- Write entry.yaml, requirements.in, README.md; run `python tools/entry.py lock entries/farrokhi-2020` then `all`; read executed copy in `executed/farrokhi-2020/` and confirm numbers.
- Write `attempts/farrokhi-2020-01.yaml`; re-run check (needs system python with pyyaml, jsonschema, nbformat; verify or install in a venv).
- Run `python tools/entry.py handover entries/farrokhi-2020`.
- Final report. No commit or push.

## 8. Current Work
All analysis is developed and ran without error in dev mode (last at 15:32 UTC); I had just viewed all figures (fine except overlapping Fig 6 titles) and the attempt/entry schemas, and said: "A quick look at the other figures, then I'll write the text."

## 9. Optional Next Step
Write the markdown (HEADER, MD*, RES, SUMMARY placeholders and per-claim quote cells) into `$TMPDIR/w/cells.txt`, build `entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb` with build.py, add entry.yaml, requirements.in and README.md, then lock and run, per the task: "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`", followed by the attempt record and handover.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The `measured` block failed on a missing key. I'll look at the traceback and the functions it uses.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat dev.err; echo ------; cat dev.py; echo ------; grep -n "def g14\|def g15\|g14(\|g15(\|table(" cells.txt | cut -c1-260; ls -la
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 18, in <module>
        exec('''
        ~~~~^^^^
    import json
    ^^^^^^^^^^^
    ...<15 lines>...
    json.dump(O,open(W_+"/O.json","w"))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ''',{**ns,'W_':W})
    ^^^^^^^^^^^^^^^^^^
  File "<string>", line 12, in <module>
  File "entries/farrokhi-2020/judge.py", line 48, in table
    rows.append([res[k][0][feat, method, h, d][m] for d in de.DIRS])
                 ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
KeyError: ('main', 'state', 'Right_Wrist', 'X')
------
import re,sys,time,pickle,os
sys.path.insert(0,sys.argv[1]); os.environ['PYTHONPATH']=sys.argv[1]; os.chdir(sys.argv[1])
if __name__=="__main__":
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/farrokhi-2020/judge.py; ls entries/farrokhi-2020
```

```
"""Running the readings of a claim and applying its criterion.

`grid` decodes sessions under readings; `verdict` applies the rule of the protocol (Reader, step 3; Author, step
1.6): the outcome is the one all readings give; when they differ it is that of the base reading, marked as resting
on an assumption. The base reading is the first the claims file lists for every open detail."""
import os
import zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import numpy as np

import decode as de

PAPER = "farrokhi-2020"
FULL, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"


def seeds(claim):
    s = zlib.crc32(f"{PAPER}/{claim}".encode())
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/cells.txt
```

```
<persisted-output>
Output too large (53.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810/tool-results/bhzmwr0ur.txt

Preview (first 2KB):
#%% md
HEADER
#%% code
import time, warnings
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon, ranksums
import decode as de, judge as ju, mc1
from judge import FULL, PART, NOT, table, verdict, within, seeds, pvals
np.set_printoptions(legacy="1.25", linewidth=200); pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
T0 = time.time()
print(open("mc1.py").read().split('"""')[1][:300])
#%% md
## Data

[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "five\b\|five(" cells.txt | head -5 | cut -c1-900; grep -n "seed" cells.txt | cut -c1-400 | head -30; grep -n "seed\|rng\|perm\|random" entries/farrokhi-2020/decode.py; grep "five seeds" dev.txt | cut -c1-420 | head -40
```

```
130:The paper gives no rule for labelling samples idle or movement (O1). `decode.py` states the assumed rules. The cell below shows them on one session of each kind and the fraction of samples labelled movement, then runs all decoders under every reading. Random folds (O3 b) are run per claim, under the claim's five seeds.
183:def five(claim, f, r=None):
184:    print("random folds, five seeds:", [f((r or RND)[claim, i]) for i in range(5)])
407:O[c] = verdict(c, f, r8(c), [(u, f"{h} {s}") for h in ("i", "ii") for s in ("4bands", "3bands") for u in "ab"]); five(c, lambda r: f(r, "a", "i 4bands"), G8r)
412:O[c] = verdict(c, f, r8(c), [(u, f"{h} low") for h in ("i", "ii") for u in "ab"]); five(c, lambda r: f(r, "a", "i low"), G8r)
10:from judge import FULL, PART, NOT, table, verdict, within, seeds, pvals
130:The paper gives no rule for labelling samples idle or movement (O1). `decode.py` states the assumed rules. The cell below shows them on one session of each kind and the fraction of samples labelled movement, then runs all decoders under every reading. Random folds (O3 b) are run per claim, under the claim's five seeds.
158:RND = ju.grid(S, [((c, i), k, dict(reading=rnd, seed=s, window=W9.get(k))) for c, ks in need.items() for i, s in enumerate(seeds(c)) for k in ks])
163:G15r = ju.grid(S, [((c, i), k, dict(reading=rnd, seed=s, methods=("state",), feats=FS)) for c in C15 for i, s in enumerate(seeds(c)) for k in BIL])
172:G8r = bands_grid([((c, i), (k[0], k[1], b), dict(reading=rnd, seed=s, bands=[0], methods=("state",))) for c, ks in C8.items() for i, s in enumerate(seeds(c)) for k in ks for b in range(7)])
178:    """Every reading of the decoding for a claim, with the random folds under the claim's own seed."""
180:    return {**{n: v for n, v in g.items() if keep(n)}, "O3b random folds (own seed)": r[claim, 0]}
184:    print("random folds, five seeds:", [f((r or RND)[claim, i]) for i in range(5)])
234:for sd in seeds("fig4-informative-sites-low-bands"):
624:    ou
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat entries/farrokhi-2020/decode.py; python3 - <<'E'
s=open('dev.py').read()
s=s.replace('table(b,"state","r",h).mean(0),table(b,"state","NRMS",h).mean(0)','table(b,"state","r",h,paradigm="Bilateral").mean(0),table(b,"state","NRMS",h,paradigm="Bilateral").mean(0)').replace('table(b,"state",q,h).mean()','table(b,"state",q,h,paradigm="Bilateral").mean()')
open('dev.py','w').write(s)
E
```

```
"""Decoders, tests and measures of Farrokhi and Erfanian (2020), on the features made by mc1.py.

Every detail is from the claims file's common method (D1 to D8), which cites the paper, except:
- ASSUMPTIONS on what the paper leaves open (O1 to O8 of the claims file). `BASE` holds the base reading of
  each and `READINGS` varies them one at a time, as the claims file asks.
- O1 thresholds. The paper gives no rule. (a) "cycle": the hand is away from rest while its height Z is more
  than 0.5 (0.25, 1.0) session SD above the session's median height; Z is flat at rest and raised throughout an
  excursion in Figures 7, 9 and 13. (b) "speed": 3-D speed of the z-scored wrist position, smoothed
  over 0.1 s, above 1.0 (0.5, 2.0) SD per s.
- testing data. "the last 5 min data for testing" (2.2) of a "15 min" session. The recordings are longer than
  15 (12) min. Base reading: minutes 10 to 15 (8 to 12), the session as the paper describes it. Other readings:
  the last 5 (4) min of the recording, and all of it after the training data (Figure 13 runs to minute 12.1).
- highest order searched in cross-validation: 40 for PLS, 100 for PCA (or the number of inputs, if fewer).
- scaling of the LDA outputs v before PLS or PCA: none (base) or unit variance ("v standardised").
- PCA: the components of the training data, ordered by variance; the state probability uses components chosen
  for the state label ("PCA") or those of the position ("PCA same"), the two readings of the claims file.
- a ridge of 1e-8 of the mean variance keeps covariances invertible (standard numerical choice).
"""
import numpy as np
from scipy.stats import friedmanchisquare, ranksums, studentized_range, rankdata
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('cells.txt').read()
i=s.index("def five(claim, f, r=None):"); print(s[s.rindex("#%%",0,i):s.index("#%%",i)])
E
(../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err); tail -3 dev.err; tr -d '\n' < measured.json; date -u
../v/bin/python - <<'E'
import pickle,glob,sys,collections
for f in glob.glob('g_*.pkl'):
    r=pickle.load(open(f,'rb'))
    for t in list(r)[:0]+[t for t in r if (isinstance(t,tuple) and t[1:2]==(0,) and 'fig12-ipsi-performance' in str(t)) or t=="base"]:
        for p in ("Ips","Con","Bil"):
            o=[v for k,(a,i) in r[t].items() if k[0][:3]==p for q,v in i.items() if isinstance(q,tuple) and q[0]=="main" and q[1]=="order"]
            if o: print(f[:8],t,p,len(o),"at 40:",sum(x==40 for x in o),"median",sorted(o)[len(o)//2])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 25,330p cells.txt | cut -c1-420
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 331,760p cells.txt | cut -c1-330
```

**Agent calls Bash**

```bash
cat claims/farrokhi-2020.yaml
```

```
#%% code
fig, ax = plt.subplots(3, 1, figsize=(14, 6))
for a, k in zip(ax, [("Ipsilateral", m9a[0][2]), ("Contralateral", m9b[0][2]), ("Bilateral", "2018-08-14_(S4)")]):
    d = D[k]; t = np.arange(600, 720, 0.1); c = de.moving(d, t); v = de.moving(d, t, "speed", 1.0)
    for i, h in enumerate(d["pos"]):
        a.plot(t / 60, np.interp(t, d["tm"], d["pos"][h][:, 2]), color="C%d" % (3 * i), lw=1, label="height, " + h[:5])
        a.fill_between(t / 60, -1.5 - .4 * i, -1.2 - .4 * i, where=c[h], color="C%d" % (3 * i)); a.fill_between(t / 60, -2.6 - .4 * i, -2.3 - .4 * i, where=v[h], color="gray")
    a.set(title=f"{k[0]} {k[1]}: bars mark movement by cycle (colour) and by speed (gray)", ylim=(-3.2, 7), ylabel="z-score"); a.legend(loc="upper right", ncol=2)
ax[-1].set_xlabel("time (min)"); plt.tight_layout(); plt.show()
fr = pd.DataFrame([{**dict(paradigm=k[0]), **{n: np.mean([m.mean() for m in de.moving(d, d["te_end"], r.get("label", "cycle"), r.get("thr", 0.5)).values()]) for n, r in de.READINGS.items() if n == "base" or n.startswith("O1")}} for k, d in D.items()])
print("fraction of samples labelled movement, per hand:"); print(fr.groupby("paradigm").mean().round(3).to_string())
UNI = [k for k in D if k[0] != "Bilateral"]; IPS = [k for k in D if k[0] == "Ipsilateral"]; CON = [k for k in D if k[0] == "Contralateral"]; BIL = [k for k in D if k[0] == "Bilateral"]
def slim(d, b=None): return {n: (d[n] if n != "lp" else d[n] if b is None else d[n][:, :, [b]]) for n in ("lp", "te_end", "tm", "pos")}
S = {k: slim(d) for k, d in D.items()}
DEC = {n: r for n, r in de.READINGS.items() if n != "O3b random folds"}
R8 = {n: r for n, r in DEC.items() if not n.startswith("O5") and n != "v standardised"}
FS = ("main", "PLS", "PCA", "PCA same", "LDA+PCA")
W13 = (60 * m13[0][1], 60 * m13[0][1] + 156)
W9 = {k13: W13, ("Ipsilateral", m9a[0][2]): (60 * m9a[0][1], 60 * m9a[0][1] + 180), ("Contralateral", m9b[0][2]): (60 * m9b[0][1], 60 * m9b[0][1] + 180)}
rnd = dict(folds="random")
[... 49 more lines not kept]
```

```
Every quantity used is checked against the data set's description: channels, sampling rates, durations, units, missing values.
#%% code sanity
rows = []
for k, d in D.items():
    rows.append(dict(paradigm=k[0], session=k[1], hands="/".join(h[0] for h in d["pos"]), channels=d["lp"].shape[1], Fs=d["fs"], Fs_motion=d["fsm"],
                     ecog_min=round(d["dur"] / 60, 2), motion_minus_ecog_s=round(d["tm"][-1] - d["dur"], 1), nan=d["nan"],
                     motion_dt_ms="%.0f/%.0f/%.0f" % tuple(1000 * x for x in d["dm"]), sd="%.0f-%.0f" % (d["sd"].min(), d["sd"].max()),
                     ecog_max=round(d["xmax"], 1), clipped_pct=round(100 * d["clip"], 2), md5=d["md5"][:8]))
info = pd.DataFrame(rows)
print(info.groupby("paradigm").session.count().to_dict())
print(info.to_string(index=False))
z = np.array([[p.mean(0), p.std(0)] for d in D.values() for p in d["pos"].values()])
print("wrist positions: |mean| below %.1e, SD %.4f to %.4f (z-scored per session, as described)" % (np.abs(z[:, 0]).max(), z[:, 1].min(), z[:, 1].max()))
print("position range: %.1f to %.1f SD" % (min(p.min() for d in D.values() for p in d["pos"].values()), max(p.max() for d in D.values() for p in d["pos"].values())))
print("ECoG time steps: %.4f to %.4f ms" % (1000 * min(d["dt"][0] for d in D.values()), 1000 * max(d["dt"][1] for d in D.values())))
print("log band power: range by band", {b: (round(float(min(d["lp"][:, :, i].min() for d in D.values())), 1), round(float(max(d["lp"][:, :, i].max() for d in D.values())), 1)) for i, b in enumerate(mc1.BANDS)},
      "failed AR fits:", sum(int(np.isnan(d["lp"]).sum()) for d in D.values()))
#%% md
**Clock.** Movement is decoded from ECoG by cross-validation over ten blocks, and the estimate is compared with the movement labels shifted in time. A shared clock puts the peak near 0 s, and in the first and last thirds alike if there is no drift. **Duplicates.** The height of each hand is correlated with that of every other session at every lag.
#%
[... 286 more lines not kept]
```

```
plt.show()
#%% md
RES fig6-lda-separates-states
#%% md
## Power changes with movement (Figure 7)
MDERD
#%% code
def changes(r, baseline="a", after=None):
    """Per session, normalised power averaged over channels: mean in the event samples and in the baseline, 7 bands."""
    o = {**de.BASE, **r}; out = {}
    for k in UNI:
        q = de.prepare(k, D[k], o); P, mv, t = q["U"].mean(1), q["s"] != 0, q["t"]; ends = t[np.where(mv[:-1] & ~mv[1:])[0]]
        last = np.searchsorted(ends, t, side="right") - 1; since = np.where(last >= 0, t - ends[np.maximum(last, 0)], np.inf)
        if after is None: ev, bl = mv, ~mv & (since > 6 if baseline == "b" else True)
        else: ev = ~mv & (since > 0) & (since <= after); bl = ~mv & ~ev
        out[k] = np.array([P[ev].mean(0), P[bl].mean(0)])
    return {p: np.array([out[k] for k in UNI if k[0] == p]) for p in ("Ipsilateral", "Contralateral")}
ERD = {n: changes(r) for n, r in R5.items()}; ERD["idle > 6 s after movement"] = changes({}, "b")
AFT = {(n, w): changes(r, after=w) for n, r in R5.items() for w in (3, 6)}
def eff(E): return {p: ((v[:, 0] - v[:, 1]).mean(0), np.array([ranksums(v[:, 0, b], v[:, 1, b]).pvalue for b in range(7)])) for p, v in E.items()}
[... 304 more lines not kept]
```

```
<persisted-output>
Output too large (54.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810/tool-results/b5i4scb7x.txt

Preview (first 2KB):
# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
# published description was read only to know which experiments it holds.
#
# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
# code ("customized algorithms written in MATLAB", Results, paragraph 2). Figures 1 to 15 were
# read from the PDF where the text loses their content.
#
# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
# Food retrieval from an experimenter at random locations, no cues.
#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/farrokhi-2020/mc1.py; cat $TMPDIR/w/build.py; nproc; free -g | head -2
```

```
"""Streaming and low-level features for CRCNS mc-1 (Farrokhi and Erfanian 2020).

The data set is one tar.gz in the public bucket crcnsarchive. `stream_sessions` reads it once, as a
stream, holding one session in memory at a time and writing nothing to disk. `band_power` reduces each
session to the paper's low-level features.

Where the parameters come from (paper section numbers; D and O codes are those of the claims file):
- common average reference (2.3); AR model of order 20 by the modified covariance method, 1 s interval,
  100 ms step, seven bands, mean power, log (2.4.1; D1).
- the frequency grid on which the AR spectrum is averaged is not given: 40 equally spaced points per band, a
  standard choice; the notebook compares it with 160 points.
- the lower edge of delta is the Methods' 0.3 Hz (D1).
"""
import hashlib
import io
import queue
import tarfile
import threading
import urllib.request

[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; sed -n 1,140p attempts/fouke-2025-01.yaml; ls entries/fouke-2025
```

```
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
- id: doi:10.1016/j.cub.2025.04.027
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
nb=json.load(open(glob.glob('entries/fouke-2025/*.ipynb')[0]))
for c in nb['cells'][:4]+nb['cells'][-3:]: print('##',c['cell_type'],c['metadata']); print(''.join(c['source'])[:3500])
E
sed -n '/Author/,$p' docs/protocol.md | head -330
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810/tool-results/bqdcbf0zl.txt

Preview (first 2KB):
## markdown {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 22,150p claims/farrokhi-2020.yaml
```

```
#    autoregressive power spectrum (order 20, modified covariance) of a 1 s interval, stepped by 100 ms.
#    Power averaged in 7 bands, then log transformed: delta 0.3-5, theta-alpha 5-15, beta 15-30,
#    gamma1 30-50, gamma2 50-100, gamma3 100-200, hfECoG 200-400 Hz. Each feature z-scored with the
#    training data's mean and variance. 64 channels x 7 bands = 448 features. (The Introduction says
#    0.1 Hz for the lowest edge; the Methods' 0.3 Hz is followed.)
# D2 Unilateral features (2.4.2, 1; Figure 3a). One PLS per direction (X, Y, Z) from u to the hand
#    position, giving x; one more, PLSs, from u to the state label (0 idle, 1 movement), giving xs. PLS
#    order by 10-fold cross-validation, minimum decoding error of a linear model.
# D3 Bilateral features (2.4.2, 2; Figure 3b). For each band, three one-versus-all LDA filters on its 64
#    channels (right hand movement, left hand movement, idle); the 21 outputs are v. One PLS per hand and
#    direction from v to position, and PLSs from v to the label (1 right, 0 idle, -1 left).
# D4 State-based decoder (2.4.3, 2.5; Figure 3). Estimate = sum over states k of P(k|xs) fk(x). P(k|xs)
#    by Bayes rule from one Gaussian per state (equation 8) and P(k) = Nk/N (equation 9). fk is a linear
#    model fitted by least squares to the training samples of state k (equation 10). K = 2 unilateral,
#    K = 3 bilateral. EM for a single Gaussian per labelled state gives the sample mean and covariance.
# D5 PLSR (3.5, paragraph 1). Trained on u (unilateral) or v (bilateral), latent variables by 10-fold
#    cross-validation with minimum prediction error.
# D6 Kalman filter (3.5, paragraph 1; reference 77, Wu et al. 2006). Trained on the PLS features
#    (unilateral) or LDA+PLS features (bilateral).
# D7 Performance (equations 11 and 12), on the testing data. r is the Pearson correlation of measured and
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,420p claims/farrokhi-2020.yaml
```

```
quote: The results show that the spatial patterns of the three movement states in all frequency bands
    are different
  criterion: The three one-versus-all LDA filters per band (D3), trained on each bilateral session's
    training data, target state positive; weights averaged over the 6 sessions (3.2). Labels are open
    (O1), as is the interval's place (O2). The scaling of the weights is not given; correlation does not
    depend on one scale per map, but the average over sessions does, so readings are (a) weights as
    fitted and (b) weights scaled to unit norm per session. The paper gives no measure of difference, so
    one is fixed here. Two maps differ when their Pearson correlation over the 64 channels is below 0.5.
    Reproduced when all three pairs differ in all 7 bands; partially reproduced when in at least 4 bands.
- id: fig5-idle-weights-opposite-sign
  statement: The LDA weights of the idle state have signs different from those of the left or right hand
    movement states.
  source: Results, 3.2 Spatial LDA mapping, paragraph 1; Figure 5
  quote: the signs of the LDA weights of idle state are different from the LDA weights of the left or right
    hand movement states
  criterion: Averaged weights as in fig5-lda-patterns-differ (D3, O1, O2). No count is given. Per band, the
    fraction of the 64 channels at which the idle weight has the sign opposite to (a) the right hand
    weight and (b) the left hand weight. "Left or right" is read as either (a) or (b), or as both.
    Reproduced when, under a reading, the fraction exceeds one half in all 7 bands; partially reproduced
    when in at least 4.
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#\|^[0-9]\.[0-9]*\|^[0-9]*\. " docs/protocol.md | cut -c1-140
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
219:1. List the dataset's files and read its metadata from the archive. Open a
221:2. Work out which of the subjects, sessions, conditions and measured
228:3. Choose the version to pin. Pin the version the paper cites, as the claims
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
292:5. Decide now which claims are blocked, and why; a block that depends on a
318:6. Take from the paper what the claims file does not say. When a claim needs
374:### 2. Check the data against its description
398:### 3. Write the entry
457:1. **Header.** The paper, the dataset and version, the text the claims file
459:2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^## Author/,/^## Verif/p' docs/protocol.md | cut -c1-1200 | head -c 29000
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s)[:9000] if s else __import__('subprocess').getoutput('ls; ls */ | head -80'))
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -70; python3 -c "import yaml,jsonschema,nbformat" ; which uv
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 71 more lines not kept]
```

**Agent**

The formats are clear. I'll pull the latest per-claim output so that each sentence I write is backed by a printed number.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
s=open('dev.txt').read()
for sec in re.split(r'\n===== ',s):
    if sec.startswith('code claim:') :
        for l in sec.split('\n'):
            if l.startswith('random folds, five') or l.startswith('['): continue
            print(l[:330])
E
```

```
<persisted-output>
Output too large (86KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/758feeb4-9ca6-4b85-8e89-6417578b3810/tool-results/bit95x0iz.txt

Preview (first 2KB):
code claim:fig4-informative-sites-low-bands
base | unit a, test                reproduced            10/10; region/outside: I delta Ps 1.31, I theta-alpha Cs-As 1.52, I gamma1 Cs-As 1.12, I beta Cs-As 1.90, I beta Ps 1.56, C delta Ps 1.61, C theta-alpha Cs-As 1.73, C gamma1 Cs-As 1.05, C beta Cs-As 2.13, C beta Ps 1.95
base | unit b, test                partially_reproduced  9/10; region/outside: I delta Ps 1.31, I theta-alpha Cs-As 1.23, I gamma1 Cs-As 1.03, I beta Cs-As 1.14, I beta Ps 1.01, C delta Ps 1.61, C theta-alpha Cs-As 1.54, C gamma1 Cs-As 0.97, C beta Cs-As 1.44, C beta Ps 1.27
8 bins                             partially_reproduced  9/10; region/outside: I delta Ps 1.54, I theta-alpha Cs-As 1.64, I gamma1 Cs-As 1.20, I beta Cs-As 2.24, I beta Ps 1.77, C delta Ps 2.05, C theta-alpha Cs-As 1.92, C gamma1 Cs-As 0.97, C beta Cs-As 2.45, C beta Ps 2.21
32 bins                            reproduced            10/10; region/outside: I delta Ps 1.15, I theta-alpha Cs-As 1.36, I gamma1 Cs-As 1.07, I beta Cs-As 1.59, I beta Ps 1.36, C delta Ps 1.29, C theta-alpha Cs-As 1.49, C gamma1 Cs-As 1.08, C beta Cs-As 1.74, C beta Ps 1.63
O8b nearest neighbours             reproduced            10/10; region/outside: I delta Ps 1.28, I theta-alpha Cs-As 1.42, I gamma1 Cs-As 1.02, I beta Cs-As 1.68, I beta Ps 1.48, C delta Ps 1.51, C theta-alpha Cs-As 1.73, C gamma1 Cs-As 1.25, C beta Cs-As 2.01, C beta Ps 1.92
O2b centred                        partially_reproduced  9/10; region/outside: I delta Ps 1.12, I theta-alpha Cs-As 1.41, I gamma1 Cs-As 1.08, I beta Cs-As 1.78, I beta Ps 1.54, C delta Ps 1.42, C theta-alpha Cs-As 1.62, C gamma1 Cs-As 0.98, C beta Cs-As 2.01, C beta Ps 2.00
training data                      reproduced            10/10; r
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
s=open('dev.txt').read()
for sec in re.split(r'\n===== ',s):
    if sec.startswith('code') and not sec.startswith('code claim:') :
        print('=====',sec[:4500])
E
```

**Agent calls Bash**

```bash
sed -n 420,760p claims/farrokhi-2020.yaml; grep -n raw_cc $TMPDIR/w/cells.txt; ls protocol docs 2>/dev/null; cat docs/crcns.md 2>/dev/null | head -60; cat papers/datasets/farrokhi-2020.yaml
```

```
===== code
Streaming and low-level features for CRCNS mc-1 (Farrokhi and Erfanian 2020).

The data set is one tar.gz in the public bucket crcnsarchive. `stream_sessions` reads it once, as a
stream, holding one session in memory at a time and writing nothing to disk. `band_power` reduces each
session to the pap
[0s]

===== code
67c01682ae5f67077783f105d59dee54  data.tar.gz
2863dbee4ea191a725565f0d8d77ee24  docs/crcns_mc-1_data_description.docx
3ef144203ca958ded70c9bdd2b058995  docs/crcns_mc-1_data_description.pdf
88d468e8b2c5b12c399dd9b8e933e605  filelist.txt

26 sessions in 0 s
[0s]

===== code sanity
{'Bilateral': 6, 'Contralateral': 10, 'Ipsilateral': 10}
     paradigm          session hands  channels     Fs  Fs_motion  ecog_min  motion_minus_ecog_s  nan motion_dt_ms       sd  ecog_max  clipped_pct      md5
[... 302 more lines not kept]
```

```
p_relation: "<"
    n: 10 ipsilateral sessions
  expected:
  - {quantity: "r gain over Kalman", value: 0.10, tolerance: 0.01}
  - {quantity: "r gain over PLSR", value: 0.13, tolerance: 0.013}
  depends_on: [fig12-ipsi-performance]
  criterion: Values of fig12-ipsi-performance, tested as in D8 with O6 and O7 open. Reproduced when both gains
    are within tolerance and significant at p < 0.05; partially reproduced when both are positive and
    significant but a size differs, or only one is significant. The notes say whether p < 0.0001 is reached.
- id: fig12-contra-performance
  statement: For contralateral movement, r averaged over directions and sessions is 0.78 with the state-based
    method, 0.73 with the Kalman filter and 0.62 with PLSR.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 5; Figure 12, right
  quote: For the contralateral movements, the average correlation coefficients are 0.78 ± 0.09, 0.73 ± 0.08,
    and 0.62 ± 0.08 using the state-based method, Kalman and PLSR, respectively
  expected:
  - {quantity: "state-based r", value: 0.78, tolerance: 0.09}
  - {quantity: "Kalman r", value: 0.73, tolerance: 0.08}
  - {quantity: "PLSR r", value: 0.62, tolerance: 0.08}
  criterion: As fig12-ipsi-performance, for the 10 contralateral sessions.
[... 326 more lines not kept]
```

**Agent**

I only need the base line, the outcome under each reading, and the extra lines, so I'll print a compact version.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > compact.py <<'E'
import re,sys,collections
s=open(sys.argv[1]).read()
for sec in re.split(r'\n===== ',s):
    if not sec.startswith('code claim:'): continue
    L=sec.split('\n'); print('##',L[0][11:]); g=collections.defaultdict(list); first=True
    for l in L[1:]:
        m=re.match(r'(.{34}) (reproduced|partially_reproduced|not_reproduced) +(.*)',l)
        if m:
            g[m[2]].append(m[1].strip()+('' if not re.search('^(base|O1b|O3b|O2b|test)',l) else ''))
            if first: print('BASE',m[3][:420]); first=False
        elif l.startswith('random folds, five'): print('five:',collections.Counter(re.findall(r"'(reproduced|partially_reproduced|not_reproduced)'",l)))
        elif not l.startswith('[') and l.strip(): print('  ',l[:520])
    for k,v in g.items(): print('  -',k,len(v),v if len(g)>1 and len(v)<9 else '')
E
python3 compact.py dev.txt > compact.txt; wc -c compact.txt; head -c 24000 compact.txt
```

```
18348 compact.txt
## fig4-informative-sites-low-bands
BASE 10/10; region/outside: I delta Ps 1.31, I theta-alpha Cs-As 1.52, I gamma1 Cs-As 1.12, I beta Cs-As 1.90, I beta Ps 1.56, C delta Ps 1.61, C theta-alpha Cs-As 1.73, C gamma1 Cs-As 1.05, C beta Cs-As 2.13, C beta Ps 1.95
   ==> fig4-informative-sites-low-bands: reproduced  (rests on the base reading; readings give ['partially_reproduced', 'reproduced'])
  - reproduced 4 ['base | unit a, test', '32 bins', 'O8b nearest neighbours', 'training data']
  - partially_reproduced 3 ['base | unit b, test', '8 bins', 'O2b centred']
## fig4-high-bands-widespread
BASE Ipsil high 0.99 low 0.59 by band [0.16 0.59 0.66 0.97 1.   0.97 1.  ]; Contr high 0.96 low 0.45 by band [0.17 0.33 0.55 0.75 0.97 0.92 1.  ]
   ==> fig4-high-bands-widespread: reproduced
   other cut-offs (base), high minus low coverage: {0.3: [0.06, 0.27], 0.4: [0.27, 0.4], 0.5: [0.4, 0.51], 0.6: [0.5, 0.62], 0.7: [0.66, 0.57]}
  - reproduced 6 
## fig4-ipsi-contra-maps-differ
   base | unit delta, beta, test shape partially_reproduced  map correlation [0.85 0.91 0.92 0.42 0.03 0.44 0.33], level difference [0.3  0.19 0.19 0.21 0.16 0.16 0.1 ]
   base | unit delta, beta, test level not_reproduced        map correlation [0.85 0.91 0.92 0.42 0.03 0.44 0.33], level difference [0.3  0.19 0.19 0.21 0.16 0.16 0.1 ]
BASE map correlation [0.85 0.91 0.92 0.42 0.03 0.44 0.33], level difference [0.3  0.19 0.19 0.21 0.16 0.16 0.1 ]
   ==> fig4-ipsi-contra-maps-differ: partially_reproduced  (rests on the base reading; readings give ['not_reproduced', 'partially_reproduced', 'reproduced'])
  - not_reproduced 1 ['base | unit high bands, test shape']
  - reproduced 1 ['base | unit high bands, test level']
  - partially_reproduced 5 ['8 bins', '32 bins', 'O8b nearest neighbours', 'O2b centred', 'training data']
## fig5-lda-patterns-differ
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +24001 compact.txt; cd - >/dev/null; sed -n 1,40p docs/protocol.md; ls papers | head; ls docs/archives; ls executed 2>/dev/null; date -u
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
[... 40 more lines not kept]
```

**Agent**

All the numbers are in hand. First, a quick in-memory check of the archive's description document, so the finding about variable names and units rests on its actual wording.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > desc.py <<'E'
import urllib.request,pymupdf
b=urllib.request.urlopen("https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/docs/crcns_mc-1_data_description.pdf").read()
print("\n".join(p.get_text() for p in pymupdf.open(stream=b,filetype="pdf"))[:7000])
E
../v/bin/python -I desc.py; ../v/bin/python - <<'E'
import pickle
D=pickle.load(open('D.pkl','rb')); print(D[next(iter(D))].keys())
E
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/filelist.txt | head -8; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/mc-1/live/filelist.txt | wc -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/farrokhi-2020; python3 - <<'E'
s=open('mc1.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("""standard choice; the notebook compares it with 160 points.""","""standard choice; the notebook compares it with 160 points on the first minute of each session.""")
r("                raw_cc=np.corrcoef(X[::50].T), md5=md5)","                names=sorted(k for k in (*e, *m) if k[0] != \"_\"), grid=_grid_check(X, lp), md5=md5)")
r("def summarise(","""def _grid_check(X, lp):
    \"\"\"Largest difference in log power between 40 and 160 frequencies per band, first minute, in SD of the session.\"\"\"
    fine, _ = band_power(X, 160, max_windows=600)
    fine0 = band_power(X[:60900], 160)[0] if len(fine) == 0 else fine
    return (np.abs(fine0 - lp[:600]) / lp.std(0)).max((0, 1))


def summarise(""")
r("""    fine0 = band_power(X[:60900], 160)[0] if len(fine) == 0 else fine
    return (np.abs(fine0 -""","""    return (np.abs(fine -""")
open('mc1.py','w').write(s)
E
cd $TMPDIR/w; cp cells.txt cells.bak; python3 - <<'E'
s=open('cells.txt').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('''      "failed AR fits:", sum(int(np.isnan(d["lp"]).sum()) for d in D.values()))''','''      "failed AR fits:", sum(int(np.isnan(d["lp"]).sum()) for d in D.values()))
gr = np.array([d["grid"] for d in D.values()]); print("40 against 160 frequencies per band, first minute, largest difference in log power in SD of the feature: median over sessions", dict(zip(mc1.BANDS, np.median(gr, 0).round(4))), "largest", gr.max().round(4))''')
r('''#%% md
### Movement labels, and the decoding runs''','''#%% code finding-description
# Names in the files, against the description's ECoG, ECoGtime, Fs and Right_wrist, Left_wrist, Motiontime, Fsm; neither holds an electrode position, a channel label or an ECoG unit
for p in ("Ipsilateral", "Contralateral", "Bilateral"): print(p, "variables:", sorted({tuple(d["names"]) for k, d in D.items() if k[0] == p}))
print("SD of the ECoG channels, in the files' numbers: %.0f to %.0f; absolute maximum over sessions %.0f to %.0f" % (info.sd.str.split("-").str[0].astype(float).min(), info.sd.str.split("-").str[1].astype(float).max(), info.ecog_max.min(), info.ecog_max.max()))
#%% md
### Movement labels, and the decoding runs''')
r('''def runs(claim, g=None, r=None, keep=lambda n: True):''','''o_ = {p: [v for t_, g_ in RND.items() if t_[1] == 0 for k, x in g_.items() if k[0] == p for n, v in x[1].items() if n[:2] == ("main", "order")] for p in ("Ipsilateral", "Contralateral", "Bilateral")}
print("orders chosen with random folds, share of position models at the limit of 40:", {p: round(float(np.mean(np.array(v) == 40)), 2) for p, v in o_.items()}, "| base:", {p: round(float(np.mean([v == 40 for k, x in G["base"].items() if k[0] == p for n, v in x[1].items() if n[:2] == ("main", "order")])), 2) for p in o_})
def runs(claim, g=None, r=None, keep=lambda n: True):''')
r('a.set(title={"z": "low-level features u", "v": "LDA outputs v"}[nm] ,','a.set(title={"z": "u (low-level)", "v": "v (LDA)"}[nm],')
open('cells.txt','w').write(s)
d=open('dev.py').read()
d=d.replace("mc1.load_all=lambda: pickle.load(open(W+'/D.pkl','rb'));","_D=pickle.load(open(W+'/D.pkl','rb')); [x.setdefault('grid',__import__('numpy').zeros(7)) for x in _D.values()]; [x.setdefault('names',['dev']) for x in _D.values()]; mc1.load_all=lambda: _D;")
open('dev.py','w').write(d)
E
grep -c "names" dev.py
cat > gc.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import mc1
g=np.random.default_rng(0); X=np.cumsum(g.normal(size=(120000,64)),0)*.02+g.normal(size=(120000,64)); lp,_=mc1.band_power(X); t=time.time(); print(mc1._grid_check(X,lp),time.time()-t)
E
../v/bin/python gc.py entries/farrokhi-2020
```

```
1
[0.44645694 0.08481141 0.02462746 0.03882752 0.1286356  0.19925973
 0.25653046] 0.49213695526123047
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/farrokhi-2020; python3 - <<'E'
s=open('mc1.py').read()
a="    return (np.abs(fine - lp[:600]) / lp.std(0)).max((0, 1))"
assert a in s
s=s.replace(a,"    e = fine - lp[:600]                             # a constant offset per feature is removed by the z-score\n    return (np.abs(e - e.mean(0)) / lp.std(0)).max((0, 1))")
open('mc1.py','w').write(s)
c=open('/tmp/claude-1001/w/cells.txt').read()
c=c.replace("largest difference in log power in SD of the feature: median","largest difference in log power beyond a constant offset, in SD of the feature: median")
open('/tmp/claude-1001/w/cells.txt','w').write(c)
E
cat > $TMPDIR/w/text.py <<'E'
# one source for the notebook's conclusions, the attempt's notes and deviations, and the README
R,P,N,B="reproduced","partially_reproduced","not_reproduced","blocked"
LAB="Assumed (O1) that a sample is movement while the hand's height is more than 0.5 session SD above its median, that is from leaving the rest position to returning to it. The paper gives no rule. Its Figure 2 treats Resting as a phase of its own and the dashed lines of Figure 7 enclose whole excursions. Heights of 0.25 and 1 SD and a speed rule at 0.5, 1 and 2 SD per s are run as well."
INT="Assumed (O2) that the 1 s interval ends at the sampling time t. Section 2.4.1 says only \"at the sampling time t from the 1-s time interval\", and a decoder that runs as the data arrive can use no later sample. An interval centred on t is run as well."
FOLD="Assumed (O3) that the ten folds are contiguous blocks, since neighbouring 1 s intervals overlap by 900 ms and random folds put near copies of a test sample in the training folds. Random folds are run as well. The highest order searched, not in the paper, is 40 for PLS and 100 for PCA."
CONST="Assumed (O4) no constant term in the state models, as equation 10 is printed. A constant is run as well."
TST="Assumed that the testing data are minutes 10 to 15 (unilateral) and 8 to 12 (bilateral), as section 2.2 describes sessions of 15 and 12 min. The recordings are longer. The last 5 or 4 min of the recording, and all of it after the training data, are run as well."
KAL="Assumed (O5) a Kalman state of position, velocity and acceleration, one filter per direction on that direction's PLS features, as Figure 3 keeps the directions apart. The paper refers to Wu et al. (2006) and gives no more. Position alone and one joint filter are run as well."
UT="Assumed (O6, O7) that each session and direction is a value, as Figure 11 plots them, and that three or more methods are compared by the Friedman test followed by Tukey-Kramer (Results, paragraph 2). One value per session and pairwise rank-sum tests are run as well."
U="Assumed (O6) that each session and direction is a value, as Figure 11 plots them. One value per session is run as well."
MIA="Assumed (O8) a histogram estimate of mutual information with 16 equal-width bins on the whole session, a common choice where the paper names none. 8 and 32 bins, a nearest-neighbour estimate (k = 3) and the training data alone are run as well."
CHAN="Assumed that the channel order in the files is the electrode numbering of Figure 1(c). The files do not say. Signal correlation falls with distance on that layout more than on any of 2500 random orders, which is consistent with it and does not prove it."
EYE="The paper judges the figure by eye. The measure and cut-off are those of the claim's criterion."
HAND="Hands are taken as the files name them. In one session they are exchanged against Figure 13, and in two more the sign of Y suggests the same. The result with the hands of these three sessions exchanged is shown as a variant."
VSC="The 21 LDA outputs enter PLS and PCA unscaled. The paper does not say; unit variance is run as well."
DEC=[LAB,INT,FOLD,CONST,TST]
T={}
T["fig4-informative-sites-low-bands"]=(R,1,"All ten region and band pairs carry more information than the rest of the array. The ratios are 1.12 to 1.90 for ipsilateral and 1.05 to 2.13 for contralateral movement, gamma1 being the smallest (1.12 and 1.05). With only the electrodes anterior to the unlabelled curve, with 8 bins and with a centred interval, contralateral gamma1 falls to 0.97 to 0.98 and nine of ten pairs hold, which is partial. The outcome rests on the base reading and on the channel order being that of Figure 1(c).",[CHAN,MIA,INT,EYE])
T["fig4-high-bands-widespread"]=(R,0,"The mean coverage of gamma2, gamma3 and hfECoG is 0.99 for ipsilateral and 0.96 for contralateral movement, against 0.59 and 0.45 for the four lower bands. Every estimator, interval and sample choice gives the same outcome, and so do cut-offs of 0.3 to 0.7 of the largest value. Gamma1 is as widespread as the high bands for ipsilateral movement (0.97).",[EYE,"The mutual information estimator is not given (O8). Histograms of 8, 16 and 32 bins and a nearest-neighbour estimate were run and agree."])
T["fig4-ipsi-contra-maps-differ"]=(P,1,"In shape, the gamma1 maps of the two paradigms are less alike (r 0.42) than those of delta (0.85) and beta (0.92), but the theta-alpha maps are alike (0.91). One of the two bands differs more than the bands read against. The outcome depends on the reading: against the three high bands neither differs in shape (their r is 0.03 to 0.44), and both do in level (0.19 and 0.21 against 0.10 to 0.16).",[MIA,INT,"Assumed the first reading of the criterion, shape against delta and beta, since section 3.1 names only theta-alpha and gamma1. The other three combinations of band set and measure are shown.",EYE])
T["fig5-lda-patterns-differ"]=(R,1,"All three pairs of maps correlate below 0.5 in all seven bands. Right and left hand maps correlate at 0.23 to 0.46, and the idle map at -0.68 to -0.91 with either. With weights scaled to unit norm, or a height of 1 SD for movement, one band passes the cut-off and the outcome is partial. The measure is weak evidence for three patterns: the same map correlates only 0.06 to 0.23 between sessions for either hand (idle 0.30 to 0.51), so right and left maps are as alike as two sessions' maps of one hand or more so. With the hands of three sessions exchanged, seven of seven bands still pass.",[LAB,INT,"Assumed the weights are averaged as fitted. The paper does not give their scaling; unit norm per session is run as well.",HAND,EYE])
T["fig5-idle-weights-opposite-sign"]=(R,0,"In every band most channels have an idle weight of the sign opposite to the right hand weight (0.77 to 0.88 of channels) and to the left hand weight (0.69 to 0.88). All readings give this. Exchanging the hands of three sessions does not change it.",[EYE,HAND,"Movement labels (O1), the interval's place (O2) and the scaling of the weights are not given; every reading was run and agrees."])
T["fig6-lda-separates-states"]=(R,0,"The states are further apart in the plane of the LDA outputs than in that of the low-level features in all six sessions, 1.73 to 3.42 against 0.25 to 0.53 on training samples. The testing samples, to which the filters were not fitted, and the unnormalised log power give the same outcome in all readings. The training reading favours the LDA outputs, which are fitted to the labels of those samples.",[EYE,"The session and samples drawn are not named. All six sessions, training and testing samples were run and agree."])
T["fig7-erd-theta-alpha-beta"]=(R,0,"During movement theta-alpha and beta power fall by 1.00 and 0.99 SD for ipsilateral and by 0.78 and 0.96 SD for contralateral movement (rank-sum p = 0.0002 each). They fall in 10 of 10 sessions of each paradigm. All readings agree.",["Tested over all ten sessions of each paradigm, where Figure 7 draws one unnamed session of each.","The idle baseline is not given. All idle samples, and idle samples more than 6 s after a movement, were run and agree."])
T["fig7-weak-ers-delta"]=(P,1,"Delta power rises by 0.34 SD during contralateral movement (p = 0.0002, 10 of 10 sessions) and is smaller in size than the fall in theta-alpha and beta. For ipsilateral movement it does not rise clearly (+0.05 SD, p = 0.9, 5 of 10 sessions). Only the speed label with the lowest threshold gives a significant rise in both.",[LAB,INT,"Tested over all ten sessions of each paradigm, where Figure 7 draws one unnamed session of each."])
T["fig7-ers-gamma-after-movement"]=(N,0,"In the 3 s after movement none of the eight band and paradigm pairs rises significantly above the other idle samples (-0.08 to +0.15 SD, all p at or above 0.3). No reading of label, window or interval reaches the four pairs needed. A rise of another kind is there: after isolated movements gamma3 power is 0.27 to 0.62 SD above idle at 2 s and is still falling at 12 s, and against the movement itself gamma3 is higher by 0.54 and 0.56 SD (p = 0.003 and 0.0005) in the 3 s after it. The rise lasts so long that the criterion's idle baseline contains it. In the two sessions that match Figure 7, gamma3 rises by 0.27 and 0.57 SD.",["Tested over all ten sessions of each paradigm, where Figure 7 draws one unnamed session of each.","The baseline is the criterion's, idle samples outside the window after movement. The paper does not give one. A comparison with the movement samples and the time course after isolated movements are shown as variants.","Movement labels (O1), the window (3 or 6 s) and the interval's place (O2) are not given; all were run and none changes the outcome."])
T["fig8-contra-better-high-bands"]=(P,1,"Contralateral decoding is significantly better from gamma2 (+0.10 in r, p = 0.03), gamma3 (+0.13, p = 1e-5) and hfECoG (+0.17, p = 0.0004), but not from gamma1 (+0.03, p = 0.6). Pooled over the four bands the difference is +0.11 (p = 6e-7), below the paper's bound of 0.001. The claim is therefore reproduced under the pooled test, and under a test per band when only gamma2 and above are meant (section 4.5).",DEC+[U,"Assumed the first reading of the criterion, a test in each of gamma1, gamma2, gamma3 and hfECoG (section 3.4). The three-band and pooled readings are shown."])
T["fig8-ipsi-better-low-bands"]=(P,1,"Ipsilateral decoding is better from theta-alpha (+0.075 in r, p = 0.001) and not significantly from beta (+0.026, p = 0.2). Pooled, the difference is +0.051 (p = 0.0015), significant but above the paper's bound of 0.001. The finding is not found with a centred interval or with random folds.",DEC+[U,"Assumed the first reading of the criterion, a test in each band. The pooled test is shown."])
T["fig8-ipsi-best-bands"]=(P,1,"For ipsilateral movement beta (mean r 0.74) is among the two best bands and above the median band, gamma3 (0.61, p = 1.4e-5). Gamma2 (0.54) is below the median. The best band is theta-alpha (0.75). With one value per session and the Friedman test beta is not significant.",DEC+[U,"Assumed the rank-sum test for the comparison with the median band, as named in the same paragraph. Friedman with Tukey-Kramer is run as well."])
T["fig8-contra-best-bands"]=(P,0,"For contralateral movement gamma3 is the best band (mean r 0.74) and above the median (p = 7e-5, within the paper's bound of 0.0001). Gamma2 (0.64) is itself the median band, below beta and theta-alpha. All readings agree.",["The paper marks hfECoG as the median band; here hfECoG is the lowest (0.59).","Open details O1 to O4, O6 and O7 were each run; none changes the outcome."])
T["fig9a-ipsi-example"]=(P,0,"One ipsilateral session matches the drawn trajectory (2018-05-03_(S5) from 10.91 min, largest error 0.017 min, the next session 0.148 min). There the state-based method is better than PLSR on all six comparisons, and 14 of the 18 printed values are within tolerance over the 3 min drawn. State-based r is 0.70, 0.75 and 0.78, and PLSR r is 0.49, 0.54 and 0.56. All readings give the partial outcome.",["The session is identified by its measured trajectory, as the criterion asks.","Open details O1 to O4 and the stretch scored (3 or 5 min) were each run; none changes the outcome."])
T["fig9b-contra-example"]=(N,1,"One contralateral session matches the drawn trajectory (2018-04-12_(S4) from 11.52 min, largest error 0.031 min, the next session 0.373 min). There 2 of 15 values are within tolerance, and PLSR has the lower NRMS in X (0.106 against 0.114) and Z (0.141 against 0.163). PLSR does much better here than printed (r 0.70, 0.69 and 0.82 against 0.55, 0.60 and 0.66), while the state-based r (0.71, 0.76 and 0.84) is below the printed 0.79, 0.81 and 0.90. With a centred interval or random folds the state-based method is better on all six comparisons, which is partial.",DEC+["The session is identified by its measured trajectory, as the criterion asks.","Assumed the values cover the 3 min drawn. The 5 min of testing data are run as well."])
T["fig10-contra-reach-example"]=(B,0,"Not tested. The figure names neither session nor reach and draws a short path without times. Its 14 vertices, projected with the drawn axes, lie close to many contralateral reaches: 1.67, 1.97 and 2.18 points RMS for the three nearest in the testing data, where 8 points are 1 SD of height, and the nearest of all (1.28) is a reach at 4.73 min, in the training data. No reach stands out, so the claim cannot be judged.",[])
T["fig11ab-r-all-above-diagonal"]=(P,1,"The state-based method has the higher r in 116 of 120 comparisons. All 60 contralateral points are above the diagonal, with 27 of 30 ipsilateral points against the Kalman filter and 29 of 30 against PLSR. With movement labelled by speed at the lowest threshold it is 120 of 120.",DEC+[KAL])
T["fig11ab-nrms-below-diagonal"]=(P,1,"The state-based NRMS is lower in 29 and 26 of 30 ipsilateral points (Kalman, PLSR), which is most of them. It is lower in 29 and 27 of 30 contralateral points, where the paper has all. With movement labelled by speed at the lowest threshold, or with random folds, all contralateral points are below the diagonal.",DEC+[KAL])
T["fig12-ipsi-performance"]=(R,0,"Mean r is 0.737 with the state-based method, 0.626 with the Kalman filter and 0.635 with PLSR, against 0.76, 0.66 and 0.63. All readings are within tolerance. The SD over sessions and directions is 0.11 to 0.12, larger than the paper's 0.07 to 0.08.",["Open details O1 to O5 and the testing stretch were each run; none changes the outcome."])
T["fig12-ipsi-improvement"]=(P,0,"The state-based method raises r by 0.111 over the Kalman filter (p = 7e-7) and by 0.103 over PLSR (p = 3e-6). Both are significant, and below the paper's bound of 0.0001, but the gain over PLSR is less than the paper's 0.13 by more than the tolerance. All readings give the partial outcome.",["Open details O1 to O7 and the testing stretch were each run; none changes the outcome. The p-values given are for values per session and direction with Friedman and Tukey-Kramer."])
T["fig12-contra-performance"]=(P,1,"Mean r is 0.765 with the state-based method and 0.699 with the Kalman filter, within tolerance of 0.78 and 0.73. PLSR reaches 0.719, above the paper's 0.62 by more than the tolerance. With random folds PLSR gives 0.686 and all three are within tolerance.",DEC+[KAL])
T["fig12-contra-improvement"]=(P,0,"The state-based method raises r by 0.067 over the Kalman filter (p = 3e-14) and by 0.046 over PLSR (p = 0.0003). Both are significant and below the paper's bound of 0.001, but the gain over PLSR is under a third of the paper's 0.16, because PLSR does better here. All readings give the partial outcome.",["Open details O1 to O7 and the testing stretch were each run; none changes the outcome. The p-values given are for values per session and direction with Friedman and Tukey-Kramer."])
T["fig12-unilateral-nrms"]=(R,0,"The state-based NRMS is 0.134 (SD 0.05) for ipsilateral and 0.133 (SD 0.02) for contralateral movement, within tolerance of 0.12. All readings agree.",["Open details O1 to O4 and the testing stretch were each run; none changes the outcome."])
T["fig12-unilateral-nrms-improvement"]=(R,1,"The state-based NRMS is lower than that of both methods in both paradigms: by 0.048 and 0.014 for ipsilateral (p = 2e-11 against Kalman, 0.013 against PLSR) and by 0.023 and 0.008 for contralateral movement (p = 9e-12 and 0.0055). With one value per session, or with rank-sum tests, not all four comparisons are significant and the outcome is partial.",DEC+[KAL,UT])
T["ipsi-contra-no-difference"]=(R,1,"No difference is found between contralateral and ipsilateral movement in r (0.765 against 0.737, p = 0.45) or NRMS (0.133 against 0.134, p = 0.32). With a centred interval r differs and the outcome is partial.",DEC+[U])
T["fig11c-bilateral-better-than-others"]=(R,1,"Over both hands the state-based method is better than PLSR (r +0.118, p = 9e-8; NRMS lower by 0.015, p = 1e-4) and than the Kalman filter (r +0.118, p = 2e-8; NRMS lower by 0.038, p = 6e-16). These are below the paper's bounds of 0.01 and 0.0001. It is better at 34 to 36 of 36 points. Only one value per session with rank-sum tests loses a comparison, NRMS against PLSR.",DEC+[KAL,UT,VSC])
T["fig13-bilateral-example"]=(P,1,"One bilateral session matches the drawn trajectories (2018-07-12_(S1) from 9.51 min, largest error 0.039 min, the next session 0.144 min), with the hands named the other way round in the file. With the figure's hands, 7 of 12 values are within tolerance over the stretch drawn. The hand drawn as left reaches r 0.59, 0.86 and 0.92, and the hand drawn as right 0.59, 0.71 and 0.76. Over the whole testing data, with two of the speed labels and with random folds fewer than six match. With the hands as the file names them 3 of 12 match.",DEC+["The hands are matched to Figure 13 by their trajectories, which exchanges the file's Right_Wrist and Left_Wrist.","The stretch drawn runs 0.11 min past minute 12, the end of the assumed testing data, and that part is not scored.","Assumed the values cover the stretch drawn. The 4 min of testing data are run as well.",VSC])
T["fig14-right-hand-performance"]=(R,1,"The right hand is decoded with r 0.544, 0.599 and 0.753 and NRMS 0.133, 0.134 and 0.122 in X, Y and Z, all within tolerance. Each r is below the paper's (0.60, 0.65, 0.77). With later testing data one value leaves its tolerance and the outcome is partial. With the hands of three sessions exchanged five of six match, r in X falling to 0.450.",DEC+[HAND,VSC])
T["fig14-left-hand-performance"]=(R,1,"The left hand is decoded with r 0.509, 0.612 and 0.714 and NRMS 0.132, 0.122 and 0.138 in X, Y and Z, all within tolerance. Speed labels, later testing data and random folds give partial outcomes. With the hands of three sessions exchanged all six match and are closer to the paper (r 0.603, 0.677 and 0.769 against 0.56, 0.66 and 0.75) in Y and Z.",DEC+[HAND,VSC])
T["fig14-average-performance"]=(R,1,"Averaged over directions, r is 0.632 for the right and 0.612 for the left hand and NRMS is 0.130 and 0.131, all within tolerance of 0.67, 0.66, 0.12 and 0.13. Two of the speed labels and the last 4 min as testing data give partial outcomes. With the hands of three sessions exchanged r is 0.561 and 0.683 and all four match.",DEC+[HAND,VSC])
T["fig14-right-hand-improvement"]=(P,1,"For the right hand the state-based method raises r by 0.121 over the Kalman filter (p = 0.0025) and 0.126 over PLSR (p = 9e-5) and lowers NRMS by 0.043 (p = 2e-8) and 0.018 (p = 0.021). All four have the stated sign and are significant, but both gains in r and the NRMS reduction from Kalman (paper 0.10) are too small. The bound of 0.001 for r is met against PLSR only. With one value per session and rank-sum tests fewer than two are significant.",DEC+[KAL,UT,HAND,VSC])
T["fig14-left-hand-improvement"]=(P,0,"For the left hand the state-based method raises r by 0.115 over the Kalman filter (p = 4e-6) and 0.110 over PLSR (p = 0.0007) and lowers NRMS by 0.032 (p = 2e-8) and 0.013 (p = 0.0044). All four are significant within the paper's bounds. The gains in r and the NRMS reduction from Kalman (paper 0.08) are smaller than the paper's by more than the tolerance. All readings give the partial outcome.",["Open details O1 to O7 and the testing stretch were each run; none changes the outcome. The p-values given are for values per session and direction with Friedman and Tukey-Kramer.",HAND])
T["left-right-hand-no-difference"]=(R,1,"No difference is found between right and left hand in r (0.632 against 0.612, p = 0.53) or NRMS (0.130 against 0.131, p = 0.95). The speed label at its lowest threshold gives a partial outcome. The hand names matter here: with the hands of three sessions exchanged r differs (0.561 against 0.683, p = 0.015) and NRMS does not (p = 0.45), which would be partial.",DEC+[U,HAND,VSC])
T["fig15-right-hand-lda-pls-better"]=(P,1,"For the right hand LDA+PLS raises r by 0.172 over PLS (p = 0.0004) and 0.286 over PCA (p = 2e-9) and lowers NRMS by 0.022 (p = 0.0004) and 0.030 (p = 8e-9). All are significant and three are within tolerance; the gain over PCA is below the paper's 0.35. The bound of 0.0001 for r is met against PCA only. With a centred interval or a constant term all four are within tolerance. With one value per session and rank-sum tests the outcome is not reproduced.",DEC+[UT,"Assumed that under PCA the state probability uses components whose number is chosen for the state label, as PLSs is. The components of the position are run as well.",HAND,VSC])
T["fig15-left-hand-lda-pls-better"]=(R,1,"For the left hand LDA+PLS raises r by 0.242 over PLS (p = 0.0002) and 0.373 over PCA (p = 7e-10) and lowers NRMS by 0.020 (p = 0.0006) and 0.031 (p = 7e-10), all within tolerance and within the paper's bounds. The sizes are sensitive: most other readings move at least one difference out of tolerance and give a partial outcome, as does exchanging the hands of three sessions.",DEC+[UT,"Assumed that under PCA the state probability uses components whose number is chosen for the state label, as PLSs is. The components of the position are run as well.",HAND,VSC])
T["fig15-lda-pca-no-difference"]=(R,0,"LDA+PLS and LDA+PCA do not differ significantly for either hand: r +0.044 (p = 0.16) and +0.050 (p = 0.57), NRMS lower by 0.005 (p = 0.27) and 0.005 (p = 0.41) for right and left. All readings agree. The paper's p > 0.5 holds for one of the four.",["Open details O1 to O4, O6 and O7 were each run; none changes the outcome.",HAND])
E
python3 - <<'E'
import sys; sys.path.insert(0,'/tmp/claude-1001/w'); import text,json,yaml,re
O=json.load(open('/tmp/claude-1001/w/O.json')); ids=[c['id'] for c in yaml.safe_load(open('claims/farrokhi-2020.yaml'))['claims']]
assert set(ids)==set(text.T); 
for c in ids: assert tuple(O[c])==(text.T[c][0],bool(text.T[c][1])),(c,O[c],text.T[c][:2])
print('match'); print(re.findall(r'\brather\b|—|\*\*',open('/tmp/claude-1001/w/text.py').read()))
E
grep -A20 "claim:fig14-right-hand-improvement" $TMPDIR/w/dev.txt | grep "unit b, test b"; grep -A20 "claim:fig15-right-hand-lda" $TMPDIR/w/dev.txt | grep "unit b, test b"; grep -A12 "claim:ipsi-contra-no" $TMPDIR/w/dev.txt | grep centred; grep -A20 "claim:fig7-ers-gamma" $TMPDIR/w/dev.txt | grep "/8" | cut -c1-65; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'claims/farrokhi-2020.yaml'
base | unit b, test b              not_reproduced        r over Kalman +0.121 (p=0.11); r over PLSR +0.126 (p=0.078); NRMS below Kalman +0.043 (p=0.15); NRMS below PLSR +0.018 (p=0.2); paper [0.14, 0.15, 0.1, 0.02]
base | unit b, test b              not_reproduced        r over PLS +0.172 (p=0.11); r over PCA +0.286 (p=0.01); NRMS below PLS +0.022 (p=0.2); NRMS below PCA +0.030 (p=0.078); paper [0.18, 0.35, 0.02, 0.04]
O2b centred                        partially_reproduced  r 0.785 against 0.707, p=0.005; NRMS 0.127 against 0.139, p=0.69
base                               not_reproduced        0/8; Ips
base, 0-6 s                        not_reproduced        0/8; Ips
O1a low                            not_reproduced        0/8; Ips
O1a low, 0-6 s                     not_reproduced        0/8; Ips
O1a high                           not_reproduced        0/8; Ips
O1a high, 0-6 s                    not_reproduced        0/8; Ips
O1b speed                          not_reproduced        0/8; Ips
O1b speed, 0-6 s                   not_reproduced        0/8; Ips
O1b low                            not_reproduced        0/8; Ips
O1b low, 0-6 s                     not_reproduced        0/8; Ips
O1b high                           not_reproduced        0/8; Ips
O1b high, 0-6 s                    not_reproduced        0/8; Ips
O2b centred                        not_reproduced        0/8; Ips
O2b centred, 0-6 s                 not_reproduced        1/8; Ips
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/make.py <<'E'
import sys,re,yaml,textwrap,json,subprocess
W='/tmp/claude-1001/w/'; sys.path.insert(0,W); import text
E='entries/farrokhi-2020/'; C=yaml.safe_load(open('claims/farrokhi-2020.yaml'))['claims']; T=text.T
NAME={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced","blocked":"Blocked, metadata insufficient"}
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
table="| Claim | Outcome | Rests on an assumption |\n|---|---|---|\n"+"\n".join(f"| {c['id']} | {NAME[T[c['id']][0]]} | {'yes' if T[c['id']][1] else ''} |" for c in C)
hdr=f"""# Reproducing Farrokhi and Erfanian (2020) from CRCNS mc-1

**Paper.** Farrokhi B, Erfanian A (2020). A state-based probabilistic method for decoding hand position during movement from ECoG signals in non-human primate. *Journal of Neural Engineering* 17, 026042. [doi:10.1088/1741-2552/ab848b](https://doi.org/10.1088/1741-2552/ab848b).

**Text the claims were written from.** The full text in the registry. Its header calls it the version of record, but its pages are stamped as the revised manuscript, JNE-103206.R2.

**Dataset.** CRCNS mc-1, [doi:10.6080/K0FN14DZ](https://doi.org/10.6080/K0FN14DZ), version `unversioned`. The paper cites no version, and CRCNS publishes one set of files without a version number. The archive's MD5 sum of `data.tar.gz`, printed below from its `checksums.md5`, says which files these are (67c01682ae5f67077783f105d59dee54). The description in the archive is version 0.6 of Dec 30, 2022.

**What it holds.** 64-channel ECoG at 1 kHz and wrist positions at 50 Hz of one macaque, in 10 ipsilateral, 10 contralateral and 6 bilateral sessions, which are the sessions of the paper. No outside data are used.

**What the paper leaves open.** It links no code. The claims file lists eight open details, O1 to O8. Each is run under every reading, varied one at a time from a base reading, the first the claims file lists. The outcome is the one all readings give. Where they differ it is that of the base reading and rests on an assumption. The assumptions and their reasons:

- O1, movement labels. {text.LAB.split(') that ',1)[1][:1].upper()+text.LAB.split(') that ',1)[1][1:]}
- O2, interval. The 1 s interval ends at the sampling time, as a decoder that runs while data arrive can use no later sample.
- O3, folds. Contiguous blocks, since neighbouring intervals overlap by 900 ms and random folds put near copies of a sample on both sides.
- O4, constant. None, as equation 10 is printed.
- O5, Kalman filter. Position, velocity and acceleration, one filter per direction, as Figure 3 keeps the directions apart.
- O6 and O7, tests. Each session and direction is a value, as Figure 11 plots them; Friedman then Tukey-Kramer for three or more methods, the rank-sum test for two groups.
- O8, mutual information. A histogram with 16 equal-width bins.
- Testing data. Minutes 10 to 15 (8 to 12 bilateral), since the recordings are longer than the 15 and 12 min of section 2.2.

**Random numbers.** Only the random folds of O3 and the shuffled electrode orders draw any. Both use the seed of the claim and four more. No outcome rests on them.

| Claim | Source | Status |
|---|---|---|
"""+"\n".join(f"| {c['id']} | {c['source'].split('; ')[1] if '; ' in c['source'] else c['source'].split(',')[0]} | {'blocked' if T[c['id']][0]=='blocked' else 'tested'} |" for c in C)
MD=dict(
MDMI="Information between each log band power and the wrist position, averaged over X, Y and Z and over the ten sessions of a paradigm (section 3.1). The estimator is open (O8).",
MDLDA="Three one-versus-all filters per band and session, fitted to the training data (section 2.4.2), averaged over the six bilateral sessions (section 3.2). The hands are those the files name; a variant exchanges them in the three sessions flagged above.",
MDERD="z-scored band power averaged over the 64 channels, per session. The rank-sum test compares the ten sessions' means in the event samples with their means in the baseline.",
MD8="The state-based decoder on the 64 features of one band at a time (section 4.5).",
MD9="The sessions were found above from the drawn trajectories alone. r and NRMS are taken over the stretch drawn (first reading) or all testing data.",
MDB="Three states, LDA filters and then PLS (section 2.4.2). Each hand is scored on all of the testing data, including the time in which the other hand is fed.",
MD15="The state-based decoder on LDA+PLS (`main`), PLS and PCA of the low-level features, and LDA+PCA. `PCA same` feeds the state probability the components chosen for the position.")
summ=f"""## Summary

{FAIL}

{table}

**How the analysis differs from the paper's.** The rule for movement labels, the folds, the Kalman state, the mutual information estimator, the unit of the tests and the testing stretch of the longer recordings are assumptions, listed at the top. Findings the paper judges by eye are tested with measures fixed in the claims file. The decoders are the paper's as printed.

**What holds and what does not.** The state-based decoder reaches the paper's average performance for every paradigm and hand and beats both other methods on average. Its advantage over PLSR in contralateral movement is much smaller than printed, since PLSR does better here (r 0.72 against 0.62). The rise of gamma power after movement is not found with the criterion's baseline, though the time course shows a slow rise.

**What was found about the dataset.**

- In the bilateral session that matches Figure 13 (2018-07-12_(S1)) the files name the hands the other way round. Two more sessions (2018-07-26_(S3), 2018-08-14_(S4)) have the same reversed signs of Y.
- The sign of Y differs between sessions. In the ipsilateral session of Figure 7(a) it is the opposite of the figure.
- Recordings are longer than described, by up to 2.2 min (unilateral) and 5.1 min (bilateral).
- In six ipsilateral sessions 1.9 to 13.3% of samples have a channel at the limit of the recorder.
- The files give no electrode positions, channel order, unit of the ECoG or positive direction of Y. The channel order is consistent with the numbering of Figure 1(c).
- Motion samples are irregular (3 to 249 ms apart)."""
s=open(W+'cells.txt').read()
s=re.sub(r'(?m)^HEADER$',lambda m:hdr,s)
for k,v in MD.items(): s,n=re.subn(rf'(?m)^{k}$',lambda m:v,s); assert n==1,k
s,n=re.subn(r'(?m)^SUMMARY$',lambda m:summ,s); assert n==1
for c in C:
    i=c['id']; o,a,t,d=T[i]
    q=f"#%% md\n### {i}\n\n> {' '.join(c['quote'].split())}\n\n{c['source']}. Claim: {' '.join(c['statement'].split())}\n"
    assert s.count(f"#%% code claim:{i}\n")==1,i
    s=s.replace(f"#%% code claim:{i}\n",q+f"#%% code claim:{i}\n")
    lab={"reproduced":"reproduced","partially_reproduced":"partially reproduced","not_reproduced":"not reproduced","blocked":"blocked, metadata insufficient"}[o]
    s,n=re.subn(rf'(?m)^RES {re.escape(i)}$',lambda m:f"**Result: {lab}.** {t}",s); assert n==1,i
assert not re.search(r'(?m)^(RES |MD\w+$)',s)
open(W+'final.txt','w').write(s)
subprocess.check_call([W+'../v/bin/python',W+'build.py',W+'final.txt',E+'reproduce_farrokhi_2020.ipynb'])
open(E+'requirements.in','w').write("matplotlib\nnumba\nnumpy\npandas\nscipy\n")
import os
rt=int(sys.argv[1]) if len(sys.argv)>1 else 13
new=f"""schema_version: 1
name: farrokhi-2020
type: reproduction
title: Decoding hand position from ECoG with a state-based method (Farrokhi and Erfanian 2020)
description: Tests the findings of Farrokhi and Erfanian (2020) on CRCNS mc-1, which holds the ECoG
  and wrist positions of one macaque in 26 sessions of ipsilateral, contralateral and bilateral
  reaching. It maps the information and LDA weights per band, measures power changes around
  movement, and compares a state-based decoder with a Kalman filter and partial least squares.
license: Apache-2.0
notebooks:
- path: reproduce_farrokhi_2020.ipynb
  title: Reproducing Farrokhi and Erfanian (2020) from CRCNS mc-1
  runtime_minutes: {rt}
helpers:
- mc1.py
- decode.py
- judge.py
related:
- id: crcns:mc-1/unversioned
  relation: uses_data
- id: doi:10.1088/1741-2552/ab848b
  relation: reproduces
"""
old=open(E+'entry.yaml').read() if os.path.exists(E+'entry.yaml') else ''
py=re.search(r'(?m)^python:.*\n',old)
open(E+'entry.yaml','w').write(new+(py[0] if py else ''))
S=lambda c:' '.join(c['statement'].split())
open(E+'README.md','w').write(f"""# Farrokhi and Erfanian (2020) from CRCNS mc-1

Tests the findings of [Farrokhi and Erfanian (2020)](https://doi.org/10.1088/1741-2552/ab848b) on
[CRCNS mc-1](https://doi.org/10.6080/K0FN14DZ), the ECoG and wrist positions of one macaque in 10
ipsilateral, 10 contralateral and 6 bilateral sessions of reaching for food.

{table}

{FAIL}

The paper links no code and leaves open how movement is labelled, how the cross-validation folds are
formed, the state of the Kalman filter, the mutual information estimator and the test behind most
p-values. Every reading was run. An outcome that rests on an assumption is one that changes with the
reading, and is given under the best supported one.

Checks made on the data: channel count, sampling rates, durations, missing values and scaling
against the description; that ECoG and motion share a clock in every session, by decoding movement
with the labels shifted in time; that no recording is deposited twice; that the channel order is
consistent with the electrode numbering of Figure 1(c); and which sessions the paper's example
figures show. The hands of one bilateral session are named the other way round in the paper's
Figure 13. This and the other problems found are in the attempt record,
[`attempts/farrokhi-2020-01.yaml`](../../attempts/farrokhi-2020-01.yaml).

- `reproduce_farrokhi_2020.ipynb`: the analysis, about {rt} minutes.
- `mc1.py`: streams the archive's one tar.gz a session at a time and computes the log band power of
  an autoregressive model. Other notebooks on this dataset can import it.
- `decode.py`: the decoders, tests and measures, with every assumption in its docstring.
- `judge.py`: runs the readings of a claim and applies its criterion.
""")
E
python3 - <<'E'
p='/tmp/claude-1001/w/text.py'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("The measure is weak evidence for three patterns: the same map correlates only 0.06 to 0.23 between sessions for either hand (idle 0.30 to 0.51), so right and left maps are as alike as two sessions' maps of one hand or more so.","The hand maps are not stable: the same map correlates only 0.06 to 0.23 between two sessions for either hand (idle 0.30 to 0.51).")
r("are closer to the paper (r 0.603, 0.677 and 0.769 against 0.56, 0.66 and 0.75) in Y and Z","are closer to the paper (r 0.603, 0.677 and 0.769 against 0.56, 0.66 and 0.75)")
open(p,'w').write(s)
import json,yaml,sys; sys.path.insert(0,'/tmp/claude-1001/w'); import text
O=json.load(open('/tmp/claude-1001/w/O.json')); ids=[c['id'] for c in yaml.safe_load(open('claims/farrokhi-2020.yaml'))['claims']]
assert set(ids)==set(text.T)
print([(c,O[c],text.T[c][:2]) for c in ids if tuple(O[c])!=(text.T[c][0],bool(text.T[c][1]))])
E
python3 $TMPDIR/w/make.py && grep -nE "\brather\b|—" -r entries/farrokhi-2020 --include=* | cut -c1-160; time python tools/entry.py lock entries/farrokhi-2020 2>&1 | tail -5; date -u
```

```
[]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build.py", line 2, in <module>
    import sys,nbformat as nb,re
ModuleNotFoundError: No module named 'nbformat'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/make.py", line 72, in <module>
    subprocess.check_call([W+'../v/bin/python',W+'build.py',W+'final.txt',E+'reproduce_farrokhi_2020.ipynb'])
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/subprocess.py", line 420, in check_call
    raise CalledProcessError(retcode, cmd)
subprocess.CalledProcessError: Command '['/tmp/claude-1001/w/../v/bin/python', '/tmp/claude-1001/w/build.py', '/tmp/claude-1001/w/final.txt', 'entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb']' returned non-zero exit status 1.
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
entry.py: error: [PosixPath('entries/farrokhi-2020')] has no entry.yaml

real	0m0.122s
user	0m0.107s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s#\[W+'../v/bin/python',W#[sys.executable,W#" $TMPDIR/w/make.py; python3 $TMPDIR/w/make.py && { grep -nE "\brather\b|—" -r entries/farrokhi-2020 | cut -c1-160; time python tools/entry.py lock entries/farrokhi-2020 2>&1 | tail -5; cat entries/farrokhi-2020/entry.yaml | tail -8; python tools/entry.py check entries/farrokhi-2020; sed -n 1,40p $TMPDIR/w/final.txt | cut -c1-500; }
```

```
wrote farrokhi-2020/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.212s
user	0m0.149s
sys	0m0.026s
- mc1.py
- decode.py
- judge.py
related:
- id: crcns:mc-1/unversioned
  relation: uses_data
- id: doi:10.1088/1741-2552/ab848b
  relation: reproduces
0 error(s)
#%% md
# Reproducing Farrokhi and Erfanian (2020) from CRCNS mc-1

**Paper.** Farrokhi B, Erfanian A (2020). A state-based probabilistic method for decoding hand position during movement from ECoG signals in non-human primate. *Journal of Neural Engineering* 17, 026042. [doi:10.1088/1741-2552/ab848b](https://doi.org/10.1088/1741-2552/ab848b).

**Text the claims were written from.** The full text in the registry. Its header calls it the version of record, but its pages are stamped as the revised manuscript, JNE-103206.R2.
[... 34 more lines not kept]
```

**Agent**

Lock and check pass. The no-bold rule applies to the header and run-in headings too, so I'll strip those. The full clean run goes alongside writing the attempt record, since the two are independent.

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/w/make.py'; s=open(p).read()
a="open(W+'final.txt','w').write(s)"
assert a in s
s=s.replace(a,"s='#%% '.join((re.sub(r'\\*\\*(?!Result)([^*\\n]+?)\\*\\*',r'\\1',x) if x.startswith('md') else x) for x in s.split('#%% '))\n"+a)
open(p,'w').write(s)
E
python3 $TMPDIR/w/make.py && grep -n '\*\*' $TMPDIR/w/final.txt | grep -v "Result:" | grep '^[0-9]*:[A-Z*|-]' | cut -c1-120; date -u; (time python tools/entry.py all entries/farrokhi-2020) 2>&1 | tail -25; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/attempt.py <<'E'
import sys,yaml,json
W='/tmp/claude-1001/w/'; sys.path.insert(0,W); import text
C=yaml.safe_load(open('claims/farrokhi-2020.yaml'))['claims']; M=json.load(open(W+'measured.json')); T=text.T
NB='reproduce_farrokhi_2020.ipynb'
Q={ # what is open, for the paper's authors
"lab":" For the paper's authors, by what rule was a sample labelled idle or movement?",
"dec":" For the paper's authors, how were movement samples labelled, where does the 1 s interval lie about the sampling time, how were the ten folds formed, does the state model have a constant term, and which minutes of the longer recordings were tested?",
"mi":" For the paper's authors, which estimator of mutual information was used, on which samples?",
"tests":" Which test, and which unit, lies behind the p-value is also open.",
}
q={}
for i in ("fig4-informative-sites-low-bands","fig4-ipsi-contra-maps-differ"): q[i]=Q["mi"]
q["fig4-informative-sites-low-bands"]+=" Is the channel order in the deposited files the numbering of Figure 1(c)?"
for i in ("fig5-lda-patterns-differ","fig7-weak-ers-delta"): q[i]=Q["lab"]
for i in ("fig8-contra-better-high-bands","fig8-ipsi-better-low-bands","fig8-ipsi-best-bands","fig12-unilateral-nrms-improvement","ipsi-contra-no-difference","fig11c-bilateral-better-than-others","fig14-right-hand-improvement","left-right-hand-no-difference","fig15-right-hand-lda-pls-better","fig15-left-hand-lda-pls-better"): q[i]=Q["dec"]+Q["tests"]
for i in ("fig9b-contra-example","fig11ab-r-all-above-diagonal","fig11ab-nrms-below-diagonal","fig12-contra-performance","fig13-bilateral-example","fig14-right-hand-performance","fig14-left-hand-performance","fig14-average-performance"): q[i]=Q["dec"]
q["fig7-ers-gamma-after-movement"]=" For the paper's authors, against what baseline is the rise after movement measured?"
q["fig10-contra-reach-example"]=" For the paper's authors, which session and which reach does Figure 10 show, and do the printed values cover that reach or the testing data?"
out=[]
for c in C:
    i=c['id']; o,a,t,d=T[i]; x=dict(claim=i,outcome=o)
    if o=='blocked': x['blocked_by']='metadata_insufficient'
    x.update(notebook=NB,output='claim:'+i)
    if i in M and o!='blocked': x['measured']=M[i]; assert len(M[i])==len(c['expected']),i
    if a: x['assumed']=True
    x['notes']=t+q.get(i,'')
    if d: x['deviations']=d
    if 'expected' in c and o!='blocked': assert i in M,i
    out.append(x)
def data(kind,sev,tag,st,about=None):
    f=dict(kind=kind); 
    if about: f['about']=about
    f.update(statement=st,severity=sev)
    if tag: f.update(notebook=NB,output=tag)
    return f
F=[
data('metadata_error','major','finding-bilateral-hands',"In bilateral session 2018-07-12_(S1) Motion.mat and the paper's Figure 13 name the two hands the other way round. The session matches the figure from 9.51 min with a largest error of 0.039 min in eight peak times (next session 0.144 min) only when Right_Wrist is taken as the hand drawn as left. The figure agrees with the unilateral sessions, where Y rises in reaches of the left hand (10 of 10) and falls in reaches of the right (9 of 10), and the file does not. Sessions 2018-07-26_(S3) and 2018-08-14_(S4) have the same reversed signs of Y, as if their hands were exchanged too, but no figure settles it. The files alone do not show whether the file or the figure is wrong. If it is the file, any result per hand from these sessions is wrong."),
data('metadata_error','major','finding-y-axis-sign',"The direction of Y differs between sessions. In ipsilateral session 2018-05-03_(S3) Y rises to between 3.4 and 3.8 SD in the four reaches that Figure 7(a) draws falling to about -3.5 to -4, and the other nine ipsilateral sessions have Y falling. In bilateral sessions 2018-07-19_(S2) and 2018-09-27_(S5) Y rises for both hands, where the other sessions have opposite signs for the two. The description names the axis right-left and does not say which way is positive. Decoding within a session is not affected; pooling Y over sessions is."),
data('metadata_insufficient','minor','finding-description',"The files and description give no electrode positions, no channel order and no unit for the ECoG. The channel order is consistent with the numbering of Figure 1(c) of the paper, since signal correlation falls with distance on that layout (rank correlation -0.739, the lowest of 2500 random orders being -0.132). The variables are named ECoG_time, Motion_time, Right_Wrist and Left_Wrist where the description has ECoGtime, Motiontime, Right_wrist and Left_wrist."),
data('metadata_error','minor','finding-session-length',"The description gives 15 min for unilateral and 12 min for bilateral sessions. The recordings last 15.12 to 17.23 min and 12.58 to 17.07 min, four of the six bilateral ones more than 16 min. It is not said which part the paper used, so its testing data cannot be placed exactly."),
data('other','minor','finding-saturation',"In six of the ten ipsilateral sessions, 2018-04-29_(S2) and 2018-05-03_(S4) to 2018-05-10_(S8), 1.9 to 13.3% of samples have at least one channel at the limit of the recorder (3413 in the file's units), mostly channel 7. A common average reference spreads these samples to all channels. Neither the description nor the paper mentions it.","data"),
data('other','minor','finding-motion-sampling',"Wrist positions are described as sampled at 50 Hz, but the time steps range from 3 to 249 ms (median 20), so Motion_time must be used and not the sampling rate. The motion record runs 1.8 to 7.0 s past the end of the ECoG.","data"),
dict(kind='methods_unavailable',statement="No code is linked and the paper does not say how samples were labelled idle or movement, on which the state-based decoder, the LDA filters and the power changes depend. By what rule and threshold was it done, and how were samples labelled in which both hands move?"),
dict(kind='methods_unavailable',statement="Several details of the decoders are not given. Where does the 1 s interval lie about the sampling time, how were the ten cross-validation folds formed and what was the highest order searched, does each state's linear model have a constant term, are the LDA outputs scaled before PLS and PCA, and which minutes of recordings longer than 15 and 12 min were used for testing? In unilateral sessions random folds always choose the highest order allowed (40), where blocks choose a median of 7."),
dict(kind='methods_unavailable',statement="The Kalman filter is given by a reference only. Is its state position alone or position, velocity and acceleration, and is there one filter per direction or one for all?"),
dict(kind='methods_unavailable',statement="The paper names a rank-sum test and a Friedman test with Tukey-Kramer, but for most p-values not which was used, nor whether a value is a session or a session and direction, nor what the values after the plus-minus sign are. With one value per session several comparisons of 3.5.2 lose significance."),
dict(kind='methods_unavailable',statement="The estimator of the mutual information of Figure 4, and the samples it was computed on, are not given."),
dict(kind='methods_unavailable',statement="The sessions of Figures 6, 7, 9, 10 and 13 are not named. Figures 7(a), 7(b), 9(a), 9(b) and 13 could be matched to 2018-05-03_(S3), 2018-05-31_(S10), 2018-05-03_(S5), 2018-04-12_(S4) and 2018-07-12_(S1) by their trajectories. Which session and reach does Figure 10 show? The baseline of the power changes in Figure 7 is not given either; power after movement stays raised for many seconds, so the choice decides whether a rise is found."),
dict(kind='paper_inconsistency',statement="Values given for the same analysis differ. For the left hand, r in Z is 0.75 with a spread of 0.07 on Figure 14 and 0.77 with 0.09 on Figure 15 (both 3.5.2). The bound for LDA+PLS against PLS and PCA is p < 0.001 in 4.2 and p < 0.01 for the left hand's r in 3.5.2. The bound for the state-based method in bilateral movement is p < 0.01 in 4.1 and p < 0.05 for NRMS in 3.5.2. Section 3.1 calls the information maps of theta-alpha and gamma1 different between paradigms, and 4.4 those of delta, theta-alpha, beta and gamma1."),
]
A=dict(schema_version=3,id='farrokhi-2020-01',datasets=[dict(archive='crcns',id='mc-1',version='unversioned',doi='10.6080/K0FN14DZ',relation='primary')],
 paper='doi:10.1088/1741-2552/ab848b',date='2026-12-22',entry='farrokhi-2020',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
   runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51084321387')),
 outcomes=out,findings=F)
import re
def walk(x):
    if isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
    elif isinstance(x,str) and (': ' in x or re.search(r'\brather\b|—|\*\*',x)): print('CHECK',x[:200])
walk(A)
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
from datetime import date; A['date']=date(2026,12,22)
open('attempts/farrokhi-2020-01.yaml','w').write(yaml.dump(A,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/w/attempt.py; python3 - <<'E'
import yaml,json,jsonschema
a=yaml.safe_load(open('attempts/farrokhi-2020-01.yaml')); s=json.load(open('schemas/attempt.schema.json')); a['date']=str(a['date'])
print([e.message[:200] for e in jsonschema.Draft202012Validator(s).iter_errors(a)][:8], len(a['outcomes']), len(a['findings']))
E
head -60 attempts/farrokhi-2020-01.yaml; ls tools; git status --short | head -20
```

```
Tue Dec 22 15:44:45 UTC 2026
Installed kernelspec registry-farrokhi-2020 in executed/farrokhi-2020/.venv/share/jupyter/kernels/registry-farrokhi-2020
0 error(s)
pass  reproduce_farrokhi_2020.ipynb  (710 s)

real	11m59.356s
user	40m35.418s
sys	1m47.:00s
Tue Dec 22 15:56:44 UTC 2026
```

```
CHECK In shape, the gamma1 maps of the two paradigms are less alike (r 0.42) than those of delta (0.85) and beta (0.92), but the theta-alpha maps are alike (0.91). One of the two bands differs more than the
CHECK All three pairs of maps correlate below 0.5 in all seven bands. Right and left hand maps correlate at 0.23 to 0.46, and the idle map at -0.68 to -0.91 with either. With weights scaled to unit norm, or
CHECK In the 3 s after movement none of the eight band and paradigm pairs rises significantly above the other idle samples (-0.08 to +0.15 SD, all p at or above 0.3). No reading of label, window or interval
CHECK Not tested. The figure names neither session nor reach and draws a short path without times. Its 14 vertices, projected with the drawn axes, lie close to many contralateral reaches: 1.67, 1.97 and 2.1
CHECK The state-based NRMS is lower than that of both methods in both paradigms: by 0.048 and 0.014 for ipsilateral (p = 2e-11 against Kalman, 0.013 against PLSR) and by 0.023 and 0.008 for contralateral mo
CHECK No difference is found between right and left hand in r (0.632 against 0.612, p = 0.53) or NRMS (0.130 against 0.131, p = 0.95). The speed label at its lowest threshold gives a partial outcome. The ha
CHECK For the left hand LDA+PLS raises r by 0.242 over PLS (p = 0.0002) and 0.373 over PCA (p = 7e-10) and lowers NRMS by 0.020 (p = 0.0006) and 0.031 (p = 7e-10), all within tolerance and within the paper'
CHECK LDA+PLS and LDA+PCA do not differ significantly for either hand: r +0.044 (p = 0.16) and +0.050 (p = 0.57), NRMS lower by 0.005 (p = 0.27) and 0.005 (p = 0.41) for right and left. All readings agree. 
[] 36 13
schema_version: 3
id: farrokhi-2020-01
datasets:
- archive: crcns
  id: mc-1
  version: unversioned
  doi: 10.6080/K0FN14DZ
  relation: primary
paper: doi:10.1088/1741-2552/ab848b
date: 2026-12-22
entry: farrokhi-2020
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ver.py <<'E'
import nbformat,re,yaml,sys,difflib
nb=nbformat.read('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb',4); out=[]
for c in nb.cells:
    if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[]); tx=''.join(o.get('text','') for o in c.outputs)
    err=[o for o in c.outputs if o.output_type=='error' or o.get('name')=='stderr']
    if err: print('ERR',tags,str(err)[:300])
    out.append(('code '+','.join(tags)).strip()+'\n'+tx)
open('/tmp/claude-1001/w/exec.txt','w').write('\n===== '+'\n===== '.join(out))
A={o['claim']:o for o in yaml.safe_load(open('attempts/farrokhi-2020-01.yaml'))['outcomes']}
last=out[-1]; bad=[]; n=0
for l in last.split('\n'):
    m=re.match(r'\s*(\S+)\s+(reproduced|partially_reproduced|not_reproduced|blocked)\s*(yes)?\s*$',l)
    if m: n+=1; o=A[m[1]]; bad+=[m[1]]*((o['outcome'],o.get('assumed',False))!=(m[2],bool(m[3])))
print('outcomes',n,'mismatches',bad); print(last[-120:])
g=lambda f:[re.sub(r'^\[\d+s\]$','',l).rstrip() for l in open('/tmp/claude-1001/w/'+f).read().split('\n')]
a=[l for l in g('dev.txt') if l]; b=[l for l in g('exec.txt') if l]
d=[l[:420] for l in difflib.unified_diff(a,b,lineterm='',n=0) if not l.startswith('@@')]
print(len(d)); print('\n'.join(d[:60]))
E
python3 $TMPDIR/w/ver.py
```

```
outcomes 36 mismatches []
ocked                       
{'reproduced': 17, 'partially_reproduced': 16, 'not_reproduced': 2, 'blocked': 1} | 12 min

23
--- 
+++ 
-26 sessions in 0 s
+26 sessions in 172 s
+40 against 160 frequencies per band, first minute, largest difference in log power beyond a constant offset, in SD of the feature: median over sessions {'delta': 0.0979, 'theta-alpha': 0.0297, 'beta': 0.0213, 'gamma1': 0.3074, 'gamma2': 1.1464, 'gamma3': 0.1016, 'hfECoG': 0.1366} largest 4.406
+===== code finding-description
+Ipsilateral variables: [('ECoG', 'ECoG_time', 'Fs', 'Fsm', 'Motion_time', 'Right_Wrist')]
+Contralateral variables: [('ECoG', 'ECoG_time', 'Fs', 'Fsm', 'Left_Wrist', 'Motion_time')]
+Bilateral variables: [('ECoG', 'ECoG_time', 'Fs', 'Fsm', 'Left_Wrist', 'Motion_time', 'Right_Wrist')]
+SD of the ECoG channels, in the files' numbers: 124 to 2366; absolute maximum over sessions 2348 to 3413
-all decoders, every reading: 0 s
-random folds: 0 s
-feature sets: 0 s
-single bands: 0 s
+all decoders, every reading: 47 s
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py --help 2>&1 | head -8; python tools/entry.py --help | head -20; grep -rn "attempts" .github/workflows/*.yml | grep -i "python\|check\|valid" | head
```

```
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/grid.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import mc1
n=0
for p,s,e,m,_ in mc1.stream_sessions():
    X=e['ECoG'][:180000]; L={}
    for g in (40,80,160,640):
        t=time.time(); L[g]=mc1.band_power(X,g)[0]; dt=time.time()-t; print(g,'%.1fs'%dt,end=' ')
    print('\n',p,s)
    for b,nm in enumerate(mc1.BANDS):
        r=lambda a,c:np.array([np.corrcoef(L[a][:,ch,b],L[c][:,ch,b])[0,1] for ch in range(64)])
        print('  %-12s'%nm,'r with 640 pts, median (min) over channels:',{a:'%.3f (%.3f)'%(np.median(r(a,640)),r(a,640).min()) for a in (40,80,160)})
    f=np.linspace(45,105,6001); x=(X-X.mean(1,keepdims=True))[60000:120000]; from scipy.signal import welch
    w,P=welch(x,1000,nperseg=4000,axis=0); q=P.mean(1); print('  Welch power at 49,50,51,75,99,100,101,150 Hz over neighbours:',[(h,round(float(q[np.argmin(abs(w-h))]/np.median(q[(abs(w-h)<4)&(abs(w-h)>1)])),1)) for h in (49,50,51,75,99,100,101,150)])
    n+=1
    if n==2: break
E
time $TMPDIR/v/bin/python $TMPDIR/w/grid.py entries/farrokhi-2020
```

```
40 2.7s 80 1.0s 160 1.3s 640 3.0s 
 Contralateral 2018-04-15_(S6)
  delta        r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  theta-alpha  r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  beta         r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  gamma1       r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  gamma2       r with 640 pts, median (min) over channels: {40: '0.999 (0.992)', 80: '1.000 (0.998)', 160: '1.000 (1.000)'}
  gamma3       r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  hfECoG       r with 640 pts, median (min) over channels: {40: '1.000 (0.999)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  Welch power at 49,50,51,75,99,100,101,150 Hz over neighbours: [(49, 1.1), (50, 115.6), (51, 1.0), (75, 1.1), (99, 0.9), (100, 18.0), (101, 1.0), (150, 1.7)]
40 0.9s 80 1.0s 160 1.3s 640 3.0s 
 Contralateral 2018-04-22_(S9)
  delta        r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  theta-alpha  r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  beta         r with 640 pts, median (min) over channels: {40: '1.000 (1.000)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  gamma1       r with 640 pts, median (min) over channels: {40: '0.998 (0.993)', 80: '0.999 (0.998)', 160: '1.000 (1.000)'}
  gamma2       r with 640 pts, median (min) over channels: {40: '0.961 (0.789)', 80: '0.991 (0.950)', 160: '0.998 (0.991)'}
  gamma3       r with 640 pts, median (min) over channels: {40: '0.999 (0.998)', 80: '1.000 (1.000)', 160: '1.000 (1.000)'}
  hfECoG       r with 640 pts, median (min) over channels: {40: '0.996 (0.940)', 80: '1.000 (0.99
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "notch\|line noise\|50 Hz\|power line\|filter" paper/10.1088-1741-2552-ab848b.txt | cut -c1-200 | head -20
cd entries/farrokhi-2020; python3 - <<'E'
import re
def edit(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
s=open('mc1.py').read()
i=s.index("- the frequency grid on which"); j=s.index("- the lower edge of delta")
s=s[:i]+"""- the frequencies on which the AR spectrum is averaged are not given. Mains interference at 50 Hz, on the border
  of gamma1 and gamma2, makes a peak so narrow that the number matters. 160 equally spaced points per band
  (`lp`) agree closely with 640, which the notebook checks; 40 points (`lp40`) are kept as another reading.
"""+s[j:]
i=s.index("def _grid_check"); j=s.index("def summarise(")
s=s[:i]+'''def _grid_check(X, lp):
    """Correlation over the first minute between the features on 160 and on 640 points, channels x bands."""
    a, b = lp[:600] - lp[:600].mean(0), band_power(X[:60900], 640)[0]
    b = b - b.mean(0)
    return (a * b).sum(0) / np.sqrt((a ** 2).sum(0) * (b ** 2).sum(0))


def mains(X, freqs=(50, 100, 150)):
    """Power at the mains frequency and two harmonics over the median of its neighbours (1 to 4 Hz away), median
    over channels, first two minutes, after the common average is removed."""
    f, P = scipy.signal.welch(X[:120000] - X[:120000].mean(1, keepdims=True), FS, nperseg=4000, axis=0)
    near = lambda h: (np.abs(f - h) > 1) & (np.abs(f - h) < 4)
    return [float(np.median(P[np.argmin(np.abs(f - h))] / np.median(P[near(h)], 0))) for h in freqs]


'''+s[j:]
open('mc1.py','w').write(s)
edit('mc1.py',[("import scipy.io\n","import scipy.io\nimport scipy.signal\n"),
 ("def band_power(ecog, nper=40, max_windows=None):","def band_power(ecog, nper=160):"),
 ("    if max_windows:\n        starts = starts[:max_windows]\n",""),
 ("    return dict(lp=lp, te_end","    return dict(lp=lp, lp40=band_power(X, 40)[0], mains=mains(X), te_end")])
edit('decode.py',[('kstate="pva", kjoint=False, scale_v=False)','kstate="pva", kjoint=False, scale_v=False, grid=160)'),
 ('    "v standardised": dict(scale_v=True),\n','    "v standardised": dict(scale_v=True),\n    "AR spectrum on 40 points": dict(grid=40),\n'),
 ('- PCA: the components','- frequencies on which the AR spectrum is averaged: 160 per band (base), or 40; see mc1.py.\n- PCA: the components'),
 ('def times(d, place="end"):','def features(d, o):\n    return d["lp40"] if o["grid"] == 40 and "lp40" in d else d["lp"]\n\n\ndef times(d, place="end"):'),
 ('    U = d["lp"][:, :, list(bands)].astype(float)','    U = features(d, o)[:, :, list(bands)].astype(float)')])
edit('judge.py',[('def grid(D, jobs, workers=4):','def _pick(d, kw):\n    """Only the features the reading needs, so that they alone are sent to the worker."""\n    lp = de.features(d, {**de.BASE, **(kw.get("reading") or {})})\n    return {**{k: v for k, v in d.items() if k != "lp40"}, "lp": lp}\n\n\ndef grid(D, jobs, workers=4):'),
 ('[(t, k, D[k], kw) for t, k, kw in jobs]','[(t, k, _pick(D[k], kw), kw) for t, k, kw in jobs]')])
E
cd $TMPDIR/w; cp cells.txt cells.bak2; python3 - <<'E'
s=open('cells.txt').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index('gr = np.array([d["grid"]'); j=s.index('\n',i)
s=s[:i]+'''g640 = np.array([d["grid"] for d in D.values()]); g40 = np.array([[[np.corrcoef(d["lp"][:, c, b], d["lp40"][:, c, b])[0, 1] for b in range(7)] for c in range(64)] for d in D.values()])
print("features with the AR spectrum on 160 points per band against 640 (first minute), r over channels and sessions: median", np.median(g640, (0, 1)).round(3), "lowest", g640.min((0, 1)).round(3))
print("features on 160 points against 40 (whole session): median", np.median(g40, (0, 1)).round(3), "lowest", g40.min((0, 1)).round(3))'''+s[j:]
r('return {n: (d[n] if n != "lp" else d[n] if b is None else d[n][:, :, [b]]) for n in ("lp", "te_end", "tm", "pos")}','return {n: (d[n] if n[:2] != "lp" else d[n] if b is None else d[n][:, :, [b]]) for n in ("lp", "lp40", "te_end", "tm", "pos")}')
r('n[:3] in ("O1a", "O1b", "O2b")}','n[:3] in ("O1a", "O1b", "O2b", "AR ")}')
r('def mi_maps(place="end", est="hist", bins=16, train=False):','def mi_maps(place="end", est="hist", bins=16, train=False, lp="lp"):')
r('X = d["lp"].reshape(len(t), -1).astype(float)\n        if train','X = d[lp].reshape(len(t), -1).astype(float)\n        if train')
r('"training data": mi_maps(train=True)}','"training data": mi_maps(train=True), "AR spectrum on 40 points": mi_maps(lp="lp40")}')
r('Uz, Ul = q["U"].reshape(len(s), -1), D[k]["lp"].reshape(len(s), -1).astype(float)','Uz, Ul = q["U"].reshape(len(s), -1), de.features(D[k], {**de.BASE, **r}).reshape(len(s), -1).astype(float)')
r('#%% code finding-motion-sampling','''#%% code finding-mains-noise
# power at 50, 100 and 150 Hz over that 1 to 4 Hz away, median over channels, first two minutes, common average removed
mn = pd.DataFrame([(k[0], k[1], *np.round(d["mains"], 1)) for k, d in D.items()], columns=["paradigm", "session", "50 Hz", "100 Hz", "150 Hz"])
print(mn.to_string(index=False)); print(mn.groupby("paradigm")[["50 Hz", "100 Hz", "150 Hz"]].median())
#%% code finding-motion-sampling''')
open('cells.txt','w').write(s)
d=open('dev.py').read()
i=d.index("_D=pickle.load"); j=d.index("mc1.load_all=lambda: _D;")
d=d[:i]+"_ol=mc1.load_all; _f=W+'/D160.pkl'; _D=pickle.load(open(_f,'rb')) if os.path.exists(_f) else _ol(); (None if os.path.exists(_f) else pickle.dump(_D,open(_f,'wb'))); "+d[j:]
open('dev.py','w').write(d)
E
grep -n "lp\b\|\[\"lp\"\]" cells.txt | cut -c1-140
rm -f g_*.pkl D.pkl feats.pkl; free -g | sed -n 2p; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper mentions no notch filter. Now rerunning the whole analysis with the corrected features. It already uses all four cores, so there's nothing to gain by splitting it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp dev.txt dev40.txt; cp compact.txt compact40.txt; cp measured.json measured40.json; cp O.json O40.json; time ../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err; tail -3 dev.err; python3 compact.py dev.txt > compact.txt; grep -A3 "features with the AR\|features on 160" dev.txt | cut -c1-300; grep -A36 "finding-mains" dev.txt; python3 - <<'E'
import json
a,b=[json.load(open('/tmp/claude-1001/w/'+f)) for f in ('O40.json','O.json')]
print([(k,a[k],b[k]) for k in a if a[k]!=b[k]])
E
date -u
```

```
real	15m1.105s
user	52m23.420s
sys	1m55.867s
features with the AR spectrum on 160 points per band against 640 (first minute), r over channels and sessions: median [1. 1. 1. 1. 1. 1. 1.] lowest [ 1.     1.     1.    -0.201  0.709  0.983  0.427]
features on 160 points against 40 (whole session): median [1.    1.    1.    1.    0.998 1.    1.   ] lowest [ 0.999  1.     1.    -0.511  0.644  0.749  0.402]
[3s]

===== code
===== code finding-mains-noise
     paradigm          session  50 Hz  100 Hz  150 Hz
    Bilateral  2018-07-12_(S1)   94.0     5.8     0.9
    Bilateral  2018-07-19_(S2)   12.7     1.4     1.1
    Bilateral  2018-07-26_(S3)   99.4     6.7     1.2
    Bilateral  2018-08-14_(S4)  125.6    10.0     1.5
    Bilateral  2018-09-27_(S5)  106.2     5.5     0.9
    Bilateral  2018-10-04_(S6)   10.1     1.7     1.0
Contralateral  2018-03-15_(S1)   55.2     7.5     1.3
Contralateral  2018-04-08_(S2)  719.0   117.1     7.3
Contralateral  2018-04-12_(S3)   63.9    10.3     1.5
Contralateral  2018-04-12_(S4)  101.3    17.2     2.2
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > conv.py <<'E'
import pickle,numpy as np
D=pickle.load(open('D160.pkl','rb')); B=["delta","theta","beta","g1","g2","g3","hf"]
g=np.array([d['grid'] for d in D.values()]); K=list(D)
print('share of channel-sessions with r(160,640)<.95:',(g<.95).mean((0,1)).round(4),'<.99:',(g<.99).mean((0,1)).round(4))
for i,k in enumerate(K):
    n=(g[i]<.95).sum(0)
    if n.any(): print(k,'channels <.95 per band',n,'mains',np.round(D[k]['mains'],0),'clip %.3f'%D[k]['clip'])
g40=np.array([[[np.corrcoef(d["lp"][:,c,b],d["lp40"][:,c,b])[0,1] for b in range(7)] for c in range(64)] for d in D.values()])
print('r(160,40)<.95:',(g40<.95).mean((0,1)).round(4))
E
../v/bin/python conv.py; cat compact.txt | grep -A9 "fig8-contra-better\|fig15-right\|fig8-contra-best\|fig7-weak"; python3 - <<'E'
import json
a,b=[json.load(open('/tmp/claude-1001/w/'+f)) for f in ('measured40.json','measured.json')]
for k in a: print(k,a[k],'\n   ->',b[k])
E
```

```
share of channel-sessions with r(160,640)<.95: [0.     0.     0.     0.0312 0.0667 0.     0.0072] <.99: [0.     0.     0.     0.0517 0.1809 0.0012 0.021 ]
('Ipsilateral', '2018-04-29_(S1)') channels <.95 per band [ 0  0  0  4 15  0  0] mains [2754.  380.   30.] clip 0.000
('Ipsilateral', '2018-04-29_(S2)') channels <.95 per band [ 0  0  0 17 30  0  9] mains [4564.  366.    8.] clip 0.019
('Ipsilateral', '2018-05-03_(S4)') channels <.95 per band [ 0  0  0  5 16  0  0] mains [4521.  475.   16.] clip 0.035
('Ipsilateral', '2018-05-03_(S5)') channels <.95 per band [ 0  0  0 11 21  0  0] mains [3162.  200.    4.] clip 0.075
('Ipsilateral', '2018-05-06_(S6)') channels <.95 per band [0 0 0 7 9 0 3] mains [3855.  310.    5.] clip 0.056
('Ipsilateral', '2018-05-10_(S8)') channels <.95 per band [ 0  0  0  8 20  0  0] mains [7522.  485.   68.] clip 0.133
r(160,40)<.95: [0.     0.     0.     0.1298 0.1647 0.012  0.1142]
## fig7-weak-ers-delta
BASE Ipsil delta +0.04 (p=0.9), theta-alpha -1.00, beta -0.99; Contr delta +0.33 (p=0.0002), theta-alpha -0.79, beta -0.96
   ==> fig7-weak-ers-delta: partially_reproduced
   sessions with a rise (base): {'Ipsil': 5, 'Contr': 10} | signed-rank p: {'Ipsil': 0.5566, 'Contr': 0.002}
  - partially_reproduced 9 
## fig7-ers-gamma-after-movement
BASE 0/8; Ipsil gamma1..hf [-0.03 -0.06  0.07  0.02] p [0.9 0.4 0.5 0.8], delta +0.21; Contr gamma1..hf [-0.08  0.02  0.15  0.05] p [0.7 0.9 0.3 0.7], delta +0.17
   ==> fig7-ers-gamma-after-movement: not_reproduced
   sessions with a rise (base), gamma1 to hfECoG: {'Ipsil': array([3, 3, 7, 6]), 'Contr': array([3, 3, 6, 4])}
   Ipsilateral movements followed by 15 s of rest: 295 in 10 sessions; gamma3 minus idle at -1, 1, 2, 3, 5, 8, 12 s: [-0.61, 0.02, 0.28, 0.38, 0.35, 0.28, 0.08] hfECoG: [-0.32, -0.08, 0.16, 0.26, 0.19, 0.19, 0.1]
   Contralateral movements followed by 15 s of rest: 143 in 10 sessions; gamma3 minus idle at -1, 1, 2, 3, 5, 8, 12 s: [-0.34, 0.5, 0.62, 0.57, 0.5, 0.45, 0.24] hfECoG: [-0.
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > noise.py <<'E'
# across sessions: does single-band decoding fall with mains noise and clipping, within a paradigm?
import pickle,glob,re,numpy as np
from scipy.stats import spearmanr
D=pickle.load(open('D160.pkl','rb')); s=open('dev.txt').read()
r=None
for f in glob.glob('g_*.pkl'):
    G=pickle.load(open(f,'rb')); ks=list(G['base'])if 'base' in G else []
    if ks and len(ks[0])==3: r=G['base']
B=["delta","theta","beta","g1","g2","g3","hf"]
for p in ("Ipsilateral","Contralateral"):
    K=[k for k in D if k[0]==p]; h={"Ipsilateral":"Right_Wrist","Contralateral":"Left_Wrist"}[p]
    R=np.array([[np.mean([r[k[0],k[1],b][0]["main","state",h,x][0] for x in "XYZ"]) for b in range(7)] for k in K]); m=np.log10([D[k]['mains'][0] for k in K]); c=np.array([D[k]['clip'] for k in K])
    print(p,'rho r~mains',{B[b]:round(spearmanr(m,R[:,b])[0],2) for b in range(7)},'rho r~clip',{B[b]:round(spearmanr(c,R[:,b])[0],2) for b in range(7)})
    for i,k in enumerate(K): print('  ',k[1],'mains %.0f clip %.3f'%(10**m[i],c[i]),R[i].round(2))
E
../v/bin/python noise.py
```

```
Ipsilateral rho r~mains {'delta': np.float64(0.3), 'theta': np.float64(-0.22), 'beta': np.float64(-0.18), 'g1': np.float64(-0.44), 'g2': np.float64(0.44), 'g3': np.float64(-0.3), 'hf': np.float64(-0.36)} rho r~clip {'delta': np.float64(0.5), 'theta': np.float64(0.01), 'beta': np.float64(0.03), 'g1': np.float64(-0.54), 'g2': np.float64(0.61), 'g3': np.float64(-0.36), 'hf': np.float64(-0.33)}
   2018-04-29_(S1) mains 2754 clip 0.000 [0.55 0.7  0.62 0.45 0.44 0.56 0.27]
   2018-04-29_(S2) mains 4564 clip 0.019 [0.72 0.82 0.81 0.49 0.67 0.67 0.19]
   2018-05-03_(S3) mains 811 clip 0.002 [0.55 0.58 0.6  0.39 0.29 0.48 0.07]
   2018-05-03_(S4) mains 4521 clip 0.035 [0.6  0.76 0.76 0.42 0.66 0.56 0.11]
   2018-05-03_(S5) mains 3162 clip 0.075 [0.53 0.7  0.71 0.24 0.46 0.56 0.13]
   2018-05-06_(S6) mains 3855 clip 0.056 [ 0.71  0.78  0.72 -0.06  0.64  0.66  0.52]
   2018-05-10_(S7) mains 138 clip 0.104 [0.75 0.84 0.84 0.45 0.68 0.64 0.25]
   2018-05-10_(S8) mains 7522 clip 0.133 [0.69 0.73 0.74 0.42 0.69 0.34 0.14]
   2018-05-17_(S9) mains 140 clip 0.000 [0.5  0.78 0.81 0.55 0.64 0.73 0.3 ]
   2018-05-24_(S10) mains 136 clip 0.000 [0.57 0.8  0.81 0.66 0.52 0.63 0.48]
Contralateral rho r~mains {'delta': np.float64(-0.2), 'theta': np.float64(0.19), 'beta': np.float64(-0.32), 'g1': np.float64(-0.03), 'g2': np.float64(-0.5), 'g3': np.float64(-0.5), 'hf': np.float64(-0.45)} rho r~clip {'delta': np.float64(-0.6), 'theta': np.float64(-0.33), 'beta': np.float64(-0.47), 'g1': np.float64(-0.52), 'g2': np.float64(-0.26), 'g3': np.float64(-0.69), 'hf': np.float64(-0.29)}
   2018-03-15_(S1) mains 55 clip 0.000 [0.6  0.55 0.72 0.5  0.72 0.75 0.63]
   2018-04-08_(S2) mains 719 clip 0.000 [0.65 0.65 0.7  0.54 0.59 0.71 0.56]
   2018-04-12_(S3) mains 64 clip 0.000 [0.65 0.68 0.72 0.62 0.64 0.75 0.56]
   2018-04-12_(S4) mains 101 clip 0.000 [0.64 0.75 0.76 0.51 0.61 0.71 0.57]
   2018-04-12_(S5) mains 106 clip 0.000 [0.64 0.66 0.67 0.61 0.67 0.75 0.62]
   2018-04-15_(S6) mains 87 clip 0.000 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/farrokhi-2020; python3 - <<'E'
s=open('mc1.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("- the frequencies on which the AR"); j=s.index("- the lower edge of delta")
s=s[:i]+"""- the paper does not say at which frequencies the AR spectrum is averaged. Mains interference at 50 Hz, on the
  border of gamma1 and gamma2, makes peaks far narrower than any usual spacing, so a grid misjudges them. The base
  (`lp`) is the mean of the AR spectrum over the band itself: a sum over 40 midpoints after every sharp peak is
  subtracted as a Lorentzian, plus the Lorentzians' exact integrals. The notebook checks it against 20000
  points. The mean over 40 equally spaced points per band (`lp40`) is kept as another reading.
"""+s[j:]
i=s.index("def _grid(n):"); j=s.index("@numba.njit(parallel=True, cache=False, fastmath=True)")
s=s[:i]+'''def _grid(n, mid=False):
    """Frequencies in radians per sample, n per band, and the cosines and sines of their multiples."""
    f = np.concatenate([a + (b - a) * ((np.arange(n) + .5) / n if mid else np.linspace(0, 1, n)) for a, b in EDGES])
    w = 2 * np.pi * f / FS
    k = np.arange(ORDER + 1)
    return w, np.cos(w[:, None] * k), np.sin(w[:, None] * k)


@numba.njit(fastmath=False)
def _peak(a, w):
    """Newton steps from w to the nearest minimum of |A|^2. Returns its place, its value and half its curvature."""
    for it in range(12):
        re = im = r1 = i1 = r2 = i2 = 0.0
        c, s, ck, sk = np.cos(w), np.sin(w), 1.0, 0.0
        for k in range(len(a)):
            re += a[k] * ck
            im += a[k] * sk
            r1 -= k * a[k] * sk
            i1 += k * a[k] * ck
            r2 -= k * k * a[k] * ck
            i2 -= k * k * a[k] * sk
            ck, sk = ck * c - sk * s, sk * c + ck * s
        d1 = 2 * (re * r1 + im * i1)
        d2 = 2 * (r1 * r1 + i1 * i1 + re * r2 + im * i2)
        if not d2 > 0:
            return w, 0.0, -1.0
        if abs(d1 / d2) < 1e-13 or it == 11:
            break
        w -= d1 / d2
    return w, re * re + im * im, d2 / 2


@numba.njit(fastmath=False)
def _band_means(a, w, C, S, edges, nper, out):
    """Mean of 1 / |A|^2 over each band; w holds the midpoints."""
    nq, nb = len(w), len(edges)
    P = np.empty(nq)
    for q in range(nq):
        re = im = 0.0
        for k in range(len(a)):
            re += C[q, k] * a[k]
            im += S[q, k] * a[k]
        P[q] = re * re + im * im
    pw, pm, pk, n = np.empty(20), np.empty(20), np.empty(20), 0
    for q in range(1, nq - 1):
        if P[q] <= P[q - 1] and P[q] < P[q + 1] and n < 20:
            v, m, k = _peak(a, w[q])
            gap = max(w[q + 1] - w[q], w[q] - w[q - 1])
            if k > 0 and m > 0 and abs(v - w[q]) < 2 * gap and np.sqrt(m / k) < 4 * gap:      # narrower than the grid resolves
                pw[n], pm[n], pk[n] = v, m, k
                n += 1
    for b in range(nb):
        lo, hi = edges[b, 0], edges[b, 1]
        v = 0.0
        for q in range(b * nper, (b + 1) * nper):
            v += 1 / P[q]
            for i in range(n):
                v -= 1 / (pm[i] + pk[i] * (w[q] - pw[i]) ** 2)
        v /= nper
        for i in range(n):
            t = np.sqrt(pk[i] / pm[i])
            v += (np.arctan((hi - pw[i]) * t) - np.arctan((lo - pw[i]) * t)) / np.sqrt(pm[i] * pk[i]) / (hi - lo)
        out[b] = v


'''+s[j:]
r("@numba.njit(parallel=True, cache=False, fastmath=True)\ndef _ar_bands(x, starts, C, S, nper):","@numba.njit(parallel=True, cache=False, fastmath=True)\ndef _ar_bands(x, starts, w, Cm, Sm, C, S, edges, nper):")
r('''    """x: channels x samples. Returns windows x channels x bands, log mean AR power."""''','''    """x: channels x samples. Returns windows x channels x bands, log mean AR power, over the band and on the grid C, S."""''')
r("nw, nb = x.shape[0], len(starts), C.shape[0] // nper","nw, nb = x.shape[0], len(starts), len(edges)")
r("    out = np.full((nw, nch, nb), np.nan, np.float32)\n","    out, grid = np.full((nw, nch, nb), np.nan, np.float32), np.full((nw, nch, nb), np.nan, np.float32)\n")
r("        r = np.empty(p + 1)\n","        r = np.empty(p + 1)\n        bm = np.empty(nb)\n")
r("            for b in range(nb):\n                acc = 0.0","            _band_means(a, w, Cm, Sm, edges, Cm.shape[0] // nb, bm)\n            for b in range(nb):\n                out[iw, c, b] = np.log(e * bm[b])\n                acc = 0.0")
r("                out[iw, c, b] = np.log(e * acc / nper)\n    return out","                grid[iw, c, b] = np.log(e * acc / nper)\n    return out, grid")
i=s.index("def band_power("); j=s.index("def stream_sessions(")
s=s[:i]+'''def band_power(ecog, nper=40, max_windows=None):
    """Log band power, windows x 64 x 7: the mean over the band and the mean over `nper` equally spaced points;
    and the index of the last sample of each window. ecog is samples x channels at 1 kHz; the common average is
    removed here."""
    x = ecog - ecog.mean(1, keepdims=True)
    x = np.ascontiguousarray(x.T)
    starts = np.arange(0, x.shape[1] - WIN + 1, STEP)[:max_windows]
    w, Cm, Sm = _grid(40, mid=True)
    _, C, S = _grid(nper)
    lp, grid = _ar_bands(x, starts, w, Cm, Sm, C, S, 2 * np.pi * np.array(EDGES) / FS, nper)
    return lp, grid, starts + WIN - 1


'''+s[j:]
i=s.index("def _grid_check"); j=s.index("def mains(")
s=s[:i]+'''def _grid_check(X):
    """Largest difference of log power per band between the band mean and 20000 points, 5 windows 10 s apart."""
    Y = np.concatenate([X[k * 10000:k * 10000 + WIN] - X[k * 10000:k * 10000 + WIN].mean(1, keepdims=True) for k in range(5)])
    w, Cm, Sm = _grid(40, mid=True)
    _, C, S = _grid(20000)
    a, b = _ar_bands(np.ascontiguousarray(Y.T), np.arange(5) * WIN, w, Cm, Sm, C, S, 2 * np.pi * np.array(EDGES) / FS, 20000)
    return np.abs(a - b).max((0, 1))


'''+s[j:]
r("    lp, end = band_power(X)\n","    lp, lp40, end = band_power(X)\n")
r("lp40=band_power(X, 40)[0]","lp40=lp40"); r("grid=_grid_check(X, lp)","grid=_grid_check(X)")
open('mc1.py','w').write(s)
d=open('decode.py').read()
a="- frequencies on which the AR spectrum is averaged: 160 per band (base), or 40; see mc1.py."
assert a in d
d=d.replace(a,"- average of the AR spectrum: over the band itself (base), or over 40 points in it; see mc1.py.").replace("scale_v=False, grid=160)","scale_v=False, grid=None)")
open('decode.py','w').write(d)
E
grep -n "raw_cc\|max_windows\|band_power(" *.py
cat > $TMPDIR/w/ex.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import mc1
for p,s,e,m,_ in mc1.stream_sessions():
    X=e['ECoG']; Y=X[:60000]
    if 'S8' in s or 'S1)' in s or 'S9' in s:
        t=time.time(); L,g,_e=mc1.band_power(X); dt=time.time()-t; t=time.time(); chk=mc1._grid_check(X); 
        print(p,s,'full %.1fs check %.1fs'%(dt,time.time()-t),'mains %.0f'%mc1.mains(X)[0],'nan',np.isnan(L).sum(),'| max |exact-20000|',chk.round(4),'| max |exact-40|',np.abs(L-g).max((0,1)).round(2),flush=True)
E
cd  time $TMPDIR/v/bin/python $TMPDIR/w/ex.py entries/farrokhi-2020
```

```
mc1.py:182:def band_power(ecog, nper=40, max_windows=None):
mc1.py:188:    starts = np.arange(0, x.shape[1] - WIN + 1, STEP)[:max_windows]
mc1.py:233:    lp, lp40, end = band_power(X)
Contralateral 2018-04-22_(S9) full 8.7s check 0.2s mains 1023 nan 0 | max |exact-20000| [0.0002 0.0003 0.0001 0.0007 0.011  0.0007 0.002 ] | max |exact-40| [0.19 0.02 0.02 0.27 1.61 0.15 0.52]
Contralateral 2018-03-15_(S1) full 5.5s check 0.2s mains 55 nan 0 | max |exact-20000| [0.0002 0.0003 0.0001 0.0004 0.0037 0.0008 0.0008] | max |exact-40| [0.08 0.02 0.02 0.07 0.19 0.06 0.08]
Contralateral 2018-04-22_(S8) full 5.8s check 0.2s mains 559 nan 0 | max |exact-20000| [0.0003 0.0003 0.0001 0.0007 0.0114 0.0007 0.002 ] | max |exact-40| [0.19 0.02 0.02 0.12 0.86 0.12 0.36]
Bilateral 2018-07-12_(S1) full 6.4s check 0.2s mains 94 nan 0 | max |exact-20000| [0.0001 0.0003 0.0001 0.0006 0.0093 0.0006 0.0006] | max |exact-40| [0.12 0.03 0.02 0.12 0.73 0.06 0.08]
Ipsilateral 2018-05-17_(S9) full 5.8s check 0.3s mains 140 nan 0 | max |exact-20000| [0.0002 0.0003 0.0001 0.0005 0.0085 0.0008 0.0009] | max |exact-40| [0.19 0.03 0.02 0.14 0.6  0.07 0.1 ]
Ipsilateral 2018-05-10_(S8) full 6.0s check 0.2s mains 7522 nan 0 | max |exact-20000| [0.0003 0.0003 0.0001 0.0027 0.0288 0.0037 0.0048] | max |exact-40| [0.2  0.02 0.01 4.01 4.95 1.12 0.88]
Ipsilateral 2018-04-29_(S1) full 6.2s check 0.3s mains 2754 nan 0 | max |exact-20000| [0.0007 0.0003 0.0001 0.0034 0.0341 0.0041 0.0045] | max |exact-40| [0.18 0.02 0.02 3.95 4.74 1.1  1.15]

real	2m58.938s
user	4m11.319s
sys	0m12.127s
```

**Agent**

The band mean now agrees with 20,000 points to within 0.034 log units, even in the noisiest sessions, where the 40-point grid was off by up to 4.95. Updating the notebook checks and rerunning.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('cells.txt').read()
i=s.index('g640 = np.array'); j=s.index('print("features on 160 points against 40')
k=s.index('\n',j)
s=s[:i]+'''ex = np.array([d["grid"] for d in D.values()]); g40 = np.array([[[np.corrcoef(d["lp"][:, c, b], d["lp40"][:, c, b])[0, 1] for b in range(7)] for c in range(64)] for d in D.values()])
print("mean of the AR spectrum over the band against 20000 points, 5 windows per session, all channels: largest difference in log power by band", ex.max(0).round(4))
print("mean over the band against 40 points, whole session, r over channels and sessions: median", np.median(g40, (0, 1)).round(3), "lowest", g40.min((0, 1)).round(3), "share below 0.95", (g40 < .95).mean((0, 1)).round(3))'''+s[k:]
# relation of noise to single-band decoding, beside the Figure 8 claim
a='''def r8(c): return runs(c, G8, G8r)'''
assert s.count(a)==1
s=s.replace(a,'''mz = {p: np.array([D[k]["mains"][0] for k in UNI if k[0] == p]) for p in ("Ipsilateral", "Contralateral")}
print("mains interference at 50 Hz, median over sessions:", {p: round(float(np.median(v))) for p, v in mz.items()}, "| hfECoG and gamma1 r in the 3 ipsilateral sessions below 200:", bt(G8["base"], "Ipsilateral").mean(2)[[6, 3]][:, mz["Ipsilateral"] < 200].mean(1).round(2), "in the 7 others:", bt(G8["base"], "Ipsilateral").mean(2)[[6, 3]][:, mz["Ipsilateral"] >= 200].mean(1).round(2), "| contralateral:", bt(G8["base"], "Contralateral").mean((1, 2))[[6, 3]].round(2))
lowm = [i for i, v in enumerate(mz["Ipsilateral"]) if v < 200]
print("variant, contralateral against those 3 ipsilateral sessions only, r difference by band:", dict(zip(mc1.BANDS, (bt(G8["base"], "Contralateral").mean((1, 2)) - bt(G8["base"], "Ipsilateral")[:, lowm].mean((1, 2))).round(3))), "p:", dict(zip(mc1.BANDS, [float("%.1g" % de.rank_sum(a.ravel(), b[lowm].ravel())) for a, b in zip(bt(G8["base"], "Contralateral"), bt(G8["base"], "Ipsilateral"))])))
'''+a)
open('cells.txt','w').write(s)
d=open('dev.py').read().replace('D160.pkl','Dex.pkl'); open('dev.py','w').write(d)
p='entries/farrokhi-2020/mc1.py'; m=open(p).read()
m=m.replace("def band_power(ecog, nper=40, max_windows=None):","def band_power(ecog, nper=40):").replace("STEP)[:max_windows]","STEP)"); open(p,'w').write(m)
E
rm -f g_*.pkl D160.pkl; cp dev.txt dev160.txt; time ../v/bin/python dev.py entries/farrokhi-2020 > dev.txt 2> dev.err; tail -3 dev.err; python3 compact.py dev.txt > compact.txt; grep "mean of the AR\|mean over the band\|^mains int\|contralateral against those" dev.txt; python3 - <<'E'
import json
a,b=[json.load(open('/tmp/claude-1001/w/'+f)) for f in ('O40.json','O.json')]
print([(k,a[k],b[k]) for k in a if a[k]!=b[k]])
E
date -u; cat compact.txt | head -c 20000
```

```
real	12m30.560s
user	42m45.115s
sys	1m51.226s
mean of the AR spectrum over the band against 20000 points, 5 windows per session, all channels: largest difference in log power by band [0.0112 0.0003 0.0001 0.0227 0.0543 0.0045 0.0062]
mean over the band against 40 points, whole session, r over channels and sessions: median [1.    1.    1.    1.    0.996 1.    1.   ] lowest [ 0.997  1.     1.    -0.463  0.051  0.502  0.633] share below 0.95 [0.    0.    0.    0.132 0.276 0.021 0.113]
mains interference at 50 Hz, median over sessions: {'Ipsilateral': 2958, 'Contralateral': 104} | hfECoG and gamma1 r in the 3 ipsilateral sessions below 200: [0.3  0.61] in the 7 others: [0.14 0.35] | contralateral: [0.61 0.59]
variant, contralateral against those 3 ipsilateral sessions only, r difference by band: {'delta': 0.025, 'theta-alpha': -0.136, 'beta': -0.106, 'gamma1': -0.019, 'gamma2': 0.043, 'gamma3': 0.064, 'hfECoG': 0.303} p: {'delta': 0.5, 'theta-alpha': 4e-05, 'beta': 0.0005, 'gamma1': 0.8, 'gamma2': 0.2, 'gamma3': 0.02, 'hfECoG': 7e-06}
[('fig7-weak-ers-delta', ['partially_reproduced', True], ['partially_reproduced', False]), ('fig8-contra-better-high-bands', ['partially_reproduced', True], ['reproduced', True]), ('fig8-contra-best-bands', ['partially_reproduced', False], ['partially_reproduced', True]), ('fig12-ipsi-improvement', ['partially_reproduced', False], ['partially_reproduced', True]), ('fig15-right-hand-lda-pls-better', ['partially_reproduced', True], ['reproduced', True]), ('fig15-left-hand-lda-pls-better', ['reproduced', True], ['partially_reproduced', True])]
Tue Dec 22 16:30:15 UTC 2026
## fig4-informative-sites-low-bands
BASE 10/10; region/outside: I delta Ps 1.27, I theta-alpha Cs-As 1.51, I gamma1 Cs-As 1.04, I beta Cs-As 1.90, I beta Ps 1.56, C delta Ps 1.62, C theta-alpha Cs-As 1.73, C gamma1 Cs-As 1.05, C beta Cs-As 2.13, C beta Ps 1.95
   ==> fig4-informative-sites-low-bands: reproduced  (rests on the base reading; readings give ['partially_reproduce
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep "orders chosen" dev.txt | cut -c1-330; sed -n '/code claim:fig8-contra-better/,/^\[/p' dev.txt | cut -c1-190 | head -26; grep -A2 "Contralateral mean r by band\|Ipsilateral mean r by band" dev.txt | cut -c1-260; tr -d '\n' < measured.json; for c in fig15-left fig15-right fig12-ipsi-imp; do sed -n "/code claim:$c/,/==>/p" dev.txt | cut -c1-215; done; sed -n '/code finding-electrode/,/^\[/p' dev.txt | tail -5; grep -A17 "^     paradigm  hand method" dev.txt
```

```
orders chosen (base): {'Ipsilateral': {'position': (2, 7, 24)}, 'Contralateral': {'position': (2, 7, 19)}, 'Bilateral': {'position': (2, 3, 7)}}
orders chosen, PCA on low-level features: [1, 1, 7, 17, 22, 45, 70] (limit 100)
orders chosen with random folds, share of position models at the limit of 40: {'Ipsilateral': 1.0, 'Contralateral': 0.93, 'Bilateral': 0.0} | base: {'Ipsilateral': 0.0, 'Contralateral': 0.0, 'Bilateral': 0.0}
===== code claim:fig8-contra-better-high-bands
base | unit a, test i 4bands       reproduced            difference [0.16  0.068 0.152 0.418], p [2.e-04 2.e-02 2.e-06 3.e-11]; pooled +0.200, p 1.5e-13
base | unit b, test i 4bands       partially_reproduced  difference [0.16  0.068 0.152 0.418], p [0.05   0.2    0.001  0.0002]; pooled +0.200, p 1.3e-05
base | unit a, test i 3bands       reproduced            difference [0.068 0.152 0.418], p [2.e-02 2.e-06 3.e-11]; pooled +0.213, p 4.5e-11
base | unit b, test i 3bands       partially_reproduced  difference [0.068 0.152 0.418], p [0.2    0.001  0.0002]; pooled +0.213, p 6.2e-05
base | unit a, test ii 4bands      reproduced            difference [0.16  0.068 0.152 0.418], p [2.e-04 2.e-02 2.e-06 3.e-11]; pooled +0.200, p 1.5e-13
base | unit b, test ii 4bands      reproduced            difference [0.16  0.068 0.152 0.418], p [0.05   0.2    0.001  0.0002]; pooled +0.200, p 1.3e-05
base | unit a, test ii 3bands      reproduced            difference [0.068 0.152 0.418], p [2.e-02 2.e-06 3.e-11]; pooled +0.213, p 4.5e-11
base | unit b, test ii 3bands      reproduced            difference [0.068 0.152 0.418], p [0.2    0.001  0.0002]; pooled +0.213, p 6.2e-05
O1a low                            reproduced            difference [0.161 0.068 0.161 0.407], p [2.e-04 2.e-02 2.e-06 1.e-10]; pooled +0.199, p 1.9e-13
O1a high                           reproduced            difference [0.154 0.072 0.151 0.429], p [3.e-04 9.e-03 2.e-06 4.e-11]; pooled +0.201, p 1.2e-13
O1b speed                          partia
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for c in fig4-informative fig5-lda fig6-lda; do sed -n "/code claim:$c/,/==>/p" dev.txt | cut -c1-330; done; for c in fig9b fig11ab-r fig11ab-n fig12-uni ipsi-contra fig13 fig14-right-hand-perf fig14-av fig12-contra-perf fig8-ipsi-best fig8-contra-best left-right fig8-ipsi-bet; do echo "## $c"; sed -n "/code claim:$c/,/==>/p" dev.txt | grep "partially\|not_rep" | grep -v "^base  *part\|==>" | cut -c1-200; done
```

```
===== code claim:fig4-informative-sites-low-bands
base | unit a, test                reproduced            10/10; region/outside: I delta Ps 1.27, I theta-alpha Cs-As 1.51, I gamma1 Cs-As 1.04, I beta Cs-As 1.90, I beta Ps 1.56, C delta Ps 1.62, C theta-alpha Cs-As 1.73, C gamma1 Cs-As 1.05, C beta Cs-As 2.13, C beta Ps 1.95
base | unit b, test                partially_reproduced  8/10; region/outside: I delta Ps 1.27, I theta-alpha Cs-As 1.22, I gamma1 Cs-As 1.00, I beta Cs-As 1.14, I beta Ps 1.01, C delta Ps 1.62, C theta-alpha Cs-As 1.54, C gamma1 Cs-As 0.97, C beta Cs-As 1.44, C beta Ps 1.27
8 bins                             partially_reproduced  9/10; region/outside: I delta Ps 1.48, I theta-alpha Cs-As 1.64, I gamma1 Cs-As 1.07, I beta Cs-As 2.24, I beta Ps 1.76, C delta Ps 2.07, C theta-alpha Cs-As 1.91, C gamma1 Cs-As 0.98, C beta Cs-As 2.46, C beta Ps 2.21
32 bins                            reproduced            10/10; region/outside: I delta Ps 1.14, I theta-alpha Cs-As 1.36, I gamma1 Cs-As 1.04, I beta Cs-As 1.59, I beta Ps 1.36, C delta Ps 1.30, C theta-alpha Cs-As 1.48, C gamma1 Cs-As 1.08, C beta Cs-As 1.74, C beta Ps 1.63
O8b nearest neighbours             reproduced            10/10; region/outside: I delta Ps 1.25, I theta-alpha Cs-As 1.42, I gamma1 Cs-As 1.05, I beta Cs-As 1.68, I beta Ps 1.48, C delta Ps 1.52, C theta-alpha Cs-As 1.73, C gamma1 Cs-As 1.25, C beta Cs-As 2.01, C beta Ps 1.92
O2b centred                        partially_reproduced  9/10; region/outside: I delta Ps 1.10, I theta-alpha Cs-As 1.41, I gamma1 Cs-As 1.02, I beta Cs-As 1.78, I beta Ps 1.54, C delta Ps 1.43, C theta-alpha Cs-As 1.61, C gamma1 Cs-As 0.99, C beta Cs-As 2.01, C beta Ps 2.00
training data                      reproduced            10/10; region/outside: I delta Ps 1.23, I theta-alpha Cs-As 1.47, I gamma1 Cs-As 1.04, I beta Cs-As 1.77, I beta Ps 1.48, C delta Ps 1.46, C theta-alpha Cs-As 1.66, C gamma1 Cs-As 1.10, C beta Cs-As 1.95, C beta Ps 1.80
AR spectrum on
[... 155 more lines not kept]
```

**Agent**

All the numbers are in. Rewriting the conclusions, deviations, findings and summary to match.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > upd.py <<'E'
import re
p='/tmp/claude-1001/w/text.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# spectrum assumption
r('DEC=[LAB,INT,FOLD,CONST,TST]','ARD="Assumed that \\"the average of the power\\" in a band (section 2.4.1) is the mean of the AR spectrum over the whole band. Mains interference makes peaks that a coarse grid of frequencies misjudges. The mean over 40 points per band is run as well."\nDEC=[LAB,INT,FOLD,CONST,TST,ARD]')
def T(i,new,o=None,a=None,dev=None):
    global s
    m=re.search(rf'(?m)^T\["{re.escape(i)}"\]=\((\w),(\d),"(.*?)",(\[.*|DEC.*)\)$',s); assert m,i
    s=s[:m.start()]+f'T["{i}"]=({o or m[1]},{m[2] if a is None else a},"{new}",{dev or m[4]})'+s[m.end():]
T("fig4-informative-sites-low-bands","All ten region and band pairs carry more information than the rest of the array. The ratios are 1.04 to 1.90 for ipsilateral and 1.05 to 2.13 for contralateral movement. Gamma1 is close to no difference in both (1.04 and 1.05). With only the electrodes anterior to the unlabelled curve, with 8 bins and with a centred interval one or both gamma1 pairs fail (ratios 0.97 to 1.00) and the outcome is partial. The outcome rests on the base reading and on the channel order being that of Figure 1(c).")
T("fig4-high-bands-widespread","The mean coverage of gamma2, gamma3 and hfECoG is 0.98 for ipsilateral and 0.89 for contralateral movement, against 0.61 and 0.45 for the four lower bands. Every estimator, interval and sample choice gives the same outcome, and so do cut-offs of 0.3 to 0.7 of the largest value. Gamma1 is as widespread as the high bands for ipsilateral movement (1.00).")
T("fig4-ipsi-contra-maps-differ","In shape, the gamma1 maps of the two paradigms are less alike (r 0.46) than those of delta (0.83) and beta (0.92), but the theta-alpha maps are alike (0.91). One of the two bands differs more than the bands read against. Against the three high bands neither band differs more, in shape (their r is 0.25 to 0.46) or in level (0.19 and 0.20 against 0.11 to 0.20), and in level neither differs more than delta (0.30). Those readings are not reproduced.")
r("and the idle map at -0.68 to -0.91 with either","and the idle map at -0.67 to -0.91 with either")
r("to the right hand weight (0.77 to 0.88 of channels) and to the left hand weight (0.69 to 0.88)","to the right hand weight (0.78 to 0.88 of channels) and to the left hand weight (0.70 to 0.84)")
r("in all six sessions, 1.73 to 3.42 against 0.25 to 0.53 on training samples","in all six sessions, 1.72 to 3.45 against 0.25 to 0.54 on training samples")
r("by 0.78 and 0.96 SD for contralateral","by 0.79 and 0.96 SD for contralateral")
T("fig7-weak-ers-delta","Delta power rises by 0.33 SD during contralateral movement (p = 0.0002, 10 of 10 sessions) and is smaller in size than the fall in theta-alpha and beta. For ipsilateral movement it does not rise clearly (+0.03 SD, p = 0.9, 5 of 10 sessions). All readings give the partial outcome.",a=0,dev='["Tested over all ten sessions of each paradigm, where Figure 7 draws one unnamed session of each.","Movement labels (O1), the interval\'s place (O2) and the idle baseline are not given; all were run and none changes the outcome."]')
r("(-0.08 to +0.15 SD, all p at or above 0.3)","(-0.11 to +0.15 SD, all p at or above 0.3)")
r("gamma3 power is 0.27 to 0.62 SD above idle at 2 s and is still falling at 12 s, and against the movement itself gamma3 is higher by 0.54 and 0.56 SD (p = 0.003 and 0.0005) in the 3 s after it","gamma3 power is 0.28 (ipsilateral) and 0.62 SD (contralateral) above idle at 2 s and still 0.08 and 0.24 SD above it at 12 s, and against the movement itself gamma3 is higher by 0.63 and 0.57 SD (p = 0.002 and 0.0005) in the 3 s after it")
r("gamma3 rises by 0.27 and 0.57 SD.","gamma3 rises by 0.29 and 0.57 SD.")
T("fig8-contra-better-high-bands","Contralateral decoding is significantly better from gamma1 (+0.16 in r, p = 0.0002), gamma2 (+0.07, p = 0.02), gamma3 (+0.15, p = 2e-6) and hfECoG (+0.42, p = 3e-11). Pooled the difference is +0.20 (p = 1.5e-13), below the paper's bound of 0.001. With one value per session, two of the speed labels or a coarse frequency grid not every band is significant and the outcome is partial. Recording quality is a rival explanation. Mains interference is a median 2958 times its surroundings in the ipsilateral and 104 times in the contralateral sessions, and against the three ipsilateral sessions where it is below 200 only gamma3 (+0.06, p = 0.02) and hfECoG (+0.30, p = 7e-6) remain significantly better, and gamma1 does not (-0.02, p = 0.8). The data do not show that the difference is one of hand.",o="R")
T("fig8-ipsi-better-low-bands","Ipsilateral decoding is better from theta-alpha (+0.075 in r, p = 0.001) and not significantly from beta (+0.027, p = 0.2). Pooled, the difference is +0.051 (p = 0.0013), significant but above the paper's bound of 0.001. The finding is not found with a centred interval or with random folds.")
T("fig8-ipsi-best-bands","For ipsilateral movement beta (mean r 0.74) is among the two best bands and above the median band (p = 9e-6). Gamma2 (0.61) is itself the median band. The best band is theta-alpha (0.75). With one value per session and the Friedman test beta is not significant (p = 0.058) and the outcome is not reproduced.")
T("fig8-contra-best-bands","For contralateral movement gamma3 is the best band (mean r 0.74) and above the median band, theta-alpha (0.67, p = 0.004), which is above the paper's bound of 0.0001. Gamma2 (0.68) is third, below beta, and not significantly above the median (p = 0.94). With one value per session and the Friedman test gamma3 is not significant either and the outcome is not reproduced.",a=1,dev='DEC+[U,"Assumed the rank-sum test for the comparison with the median band, as named in the same paragraph. Friedman with Tukey-Kramer is run as well.","The paper marks hfECoG as the median band; here theta-alpha is."]')
r("State-based r is 0.70, 0.75 and 0.78, and PLSR r is 0.49, 0.54 and 0.56.","State-based r is 0.71, 0.75 and 0.80, and PLSR r is 0.49, 0.53 and 0.56.")
r("There 2 of 15 values are within tolerance, and PLSR has the lower NRMS in X (0.106 against 0.114) and Z (0.141 against 0.163). PLSR does much better here than printed (r 0.70, 0.69 and 0.82 against 0.55, 0.60 and 0.66), while the state-based r (0.71, 0.76 and 0.84) is below the printed 0.79, 0.81 and 0.90. With a centred interval or random folds the","There 3 of 15 values are within tolerance, and PLSR has the lower NRMS in X (0.105 against 0.112) and Z (0.141 against 0.161). PLSR does much better here than printed (r 0.71, 0.70 and 0.83 against 0.55, 0.60 and 0.66), while the state-based r (0.71, 0.77 and 0.84) is below the printed 0.79, 0.81 and 0.90. With a height of 1 SD or the lowest speed for movement, a centred interval or random folds the")
T("fig11ab-r-all-above-diagonal","The state-based method has the higher r in 118 of 120 comparisons. All 60 contralateral points are above the diagonal, with 29 of 30 ipsilateral points against each of the Kalman filter and PLSR. With movement labelled by speed at 0.5 or 1 SD per s it is 120 of 120.")
T("fig11ab-nrms-below-diagonal","The state-based NRMS is lower in 30 and 28 of 30 ipsilateral points (Kalman, PLSR), which is most of them. It is lower in 29 and 27 of 30 contralateral points, where the paper has all. With random folds all contralateral points are below the diagonal.")
T("fig12-ipsi-performance","Mean r is 0.739 with the state-based method, 0.610 with the Kalman filter and 0.624 with PLSR, against 0.76, 0.66 and 0.63. All readings are within tolerance. The SD over sessions and directions is 0.09 to 0.11, larger than the paper's 0.07 to 0.08.")
T("fig12-ipsi-improvement","The state-based method raises r by 0.129 over the Kalman filter (p = 9e-9) and by 0.116 over PLSR (p = 3e-6). Both are significant and below the paper's bound of 0.0001. The first gain is more than the paper's 0.10 and the second less than its 0.13, each by more than the tolerance. With a centred interval both are within tolerance.",a=1,dev="DEC+[KAL,UT]")
r("Mean r is 0.765 with the state-based method and 0.699","Mean r is 0.767 with the state-based method and 0.699"); r("PLSR reaches 0.719, above","PLSR reaches 0.721, above")
T("fig12-unilateral-nrms","The state-based NRMS is 0.133 for both ipsilateral (SD 0.06) and contralateral movement (SD 0.02), within tolerance of 0.12. All readings agree.")
r("by 0.048 and 0.014 for ipsilateral (p = 2e-11 against Kalman, 0.013 against PLSR) and by 0.023 and 0.008 for","by 0.055 and 0.018 for ipsilateral (p = 6e-13 against Kalman, 0.0014 against PLSR) and by 0.022 and 0.007 for")
r("in r (0.765 against 0.737, p = 0.45) or NRMS (0.133 against 0.134, p = 0.32)","in r (0.767 against 0.739, p = 0.41) or NRMS (0.133 against 0.133, p = 0.15)")
r("(r +0.118, p = 9e-8; NRMS lower by 0.015, p = 1e-4) and than the Kalman filter (r +0.118, p = 2e-8; NRMS lower by 0.038, p = 6e-16)","(r +0.116, p = 9e-8; NRMS lower by 0.015, p = 1e-4) and than the Kalman filter (r +0.117, p = 2e-7; NRMS lower by 0.037, p = 6e-16)")
r("It is better at 34 to 36 of 36 points","It is better at 33 to 36 of 36 points")
r("The hand drawn as left reaches r 0.59, 0.86 and 0.92, and the hand drawn as right 0.59, 0.71 and 0.76.","The hand drawn as left reaches r 0.58, 0.85 and 0.91, and the hand drawn as right 0.58, 0.71 and 0.76.")
r("with r 0.544, 0.599 and 0.753 and NRMS 0.133, 0.134 and 0.122","with r 0.542, 0.596 and 0.752 and NRMS 0.133, 0.135 and 0.123")
r("with r 0.509, 0.612 and 0.714 and NRMS 0.132, 0.122 and 0.138","with r 0.507, 0.609 and 0.714 and NRMS 0.133, 0.123 and 0.138")
r("Speed labels, later testing data and random folds give partial outcomes.","Speed labels and later testing data give partial outcomes.")
r("(r 0.603, 0.677 and 0.769 against","(r 0.600, 0.673 and 0.766 against")
r("r is 0.632 for the right and 0.612 for the left","r is 0.630 for the right and 0.610 for the left"); r("exchanged r is 0.561 and 0.683 and all","exchanged r is 0.561 and 0.679 and all")
r("raises r by 0.121 over the Kalman filter (p = 0.0025) and 0.126 over PLSR (p = 9e-5) and lowers NRMS by 0.043 (p = 2e-8) and 0.018 (p = 0.021)","raises r by 0.120 over the Kalman filter (p = 0.0044) and 0.125 over PLSR (p = 4e-5) and lowers NRMS by 0.043 (p = 2e-8) and 0.017 (p = 0.021)")
T("fig14-left-hand-improvement","For the left hand the state-based method raises r by 0.114 over the Kalman filter (p = 2e-5) and 0.108 over PLSR (p = 0.0014) and lowers NRMS by 0.032 (p = 2e-8) and 0.013 (p = 0.0044). All four are significant at 0.05; the paper's bound of 0.001 for r is met against the Kalman filter only. The gains in r and the NRMS reduction from Kalman (paper 0.08) are smaller than the paper's by more than the tolerance. All readings give the partial outcome.")
r("in r (0.632 against 0.612, p = 0.53) or NRMS (0.130 against 0.131, p = 0.95)","in r (0.630 against 0.610, p = 0.53) or NRMS (0.130 against 0.131, p = 0.97)")
r("r differs (0.561 against 0.683, p = 0.015) and NRMS does not (p = 0.45)","r differs (0.561 against 0.679, p = 0.014) and NRMS does not (p = 0.49)")
T("fig15-right-hand-lda-pls-better","For the right hand LDA+PLS raises r by 0.173 over PLS (p = 0.0006) and 0.318 over PCA (p = 8e-9) and lowers NRMS by 0.022 (p = 0.0004) and 0.032 (p = 8e-9). All are significant and within tolerance, two of them at its edge (0.318 against 0.35, 0.032 against 0.04). The paper's bound of 0.0001 for r is met against PCA only. Most other readings, the exchange of hands and the coarse frequency grid among them, move a difference out of tolerance and are partial, and one value per session with rank-sum tests is not reproduced.",o="R")
T("fig15-left-hand-lda-pls-better","For the left hand LDA+PLS raises r by 0.222 over PLS (p = 0.0004) and 0.361 over PCA (p = 7e-10) and lowers NRMS by 0.018 (p = 0.001) and 0.029 (p = 2e-9). All are significant, and the bound of 0.01 for r is met. Three are within tolerance; the gain over PLS is 0.028 below the paper's 0.25, where 0.025 is allowed. With the AR spectrum on 40 points all four are within tolerance.",o="P")
r("r +0.044 (p = 0.16) and +0.050 (p = 0.57), NRMS lower by 0.005 (p = 0.27) and 0.005 (p = 0.41) for right and left. All readings agree. The paper's p > 0.5 holds for one of the four.","r +0.039 (p = 0.21) and +0.044 (p = 0.49), NRMS lower by 0.005 (p = 0.27) and 0.004 (p = 0.57) for right and left. All readings agree. The paper's p > 0.5 holds for one of the four.")
# interval-dependent assumed claims outside DEC that average the spectrum
r('[LAB,INT,"Assumed the weights are averaged','[LAB,INT,ARD,"Assumed the weights are averaged')
r('[CHAN,MIA,INT,EYE]','[CHAN,MIA,INT,ARD,EYE]'); r('[MIA,INT,"Assumed the first','[MIA,INT,ARD,"Assumed the first')
open(p,'w').write(s)
m=open('make.py').read()
def q(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a); m=m.replace(a,b)
q("- Testing data. Minutes","- Band power. The mean of the AR spectrum over the whole band. Mains interference makes peaks that a coarse grid of frequencies misjudges, by up to 5 log units in the noisiest sessions tried while preparing. The mean over 40 points per band is a further reading.\n- Testing data. Minutes")
q("in contralateral movement is much smaller than printed, since PLSR does better here (r 0.72 against 0.62).","in contralateral movement is much smaller than printed, since PLSR does better here (r 0.72 against 0.62). High bands decode contralateral movement better, but the ipsilateral sessions also carry far more mains interference, so the difference cannot be put down to the hand.")
q("- The files give no electrode","- Mains interference at 50 Hz, on the border of gamma1 and gamma2, was not removed. It is 10 to 7522 times the power beside it, and far stronger in seven of the ten ipsilateral sessions than elsewhere.\n- The files give no electrode")
q("the mutual information estimator, the unit of the tests and","the mutual information estimator, how the spectrum is averaged in a band, the unit of the tests and")
q("figures show. The hands","figures show. The mean of the AR spectrum over a band was checked against 20000 frequencies. The hands")
m=m.replace(", by up to 5 log units in the noisiest sessions tried while preparing","")
open('make.py','w').write(m)
a=open('attempt.py').read()
def q2(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x); a=a.replace(x,y)
q2('''data('other','minor','finding-motion-sampling',''','''data('other','minor','finding-mains-noise',"The ECoG holds mains interference that neither the description nor the paper mentions. Power at 50 Hz, on the border of the paper's gamma1 and gamma2 bands, is 10 to 7522 times that beside it, with harmonics at 100 and 150 Hz. It is much stronger in ipsilateral (median 2958) than in contralateral (104) or bilateral sessions (97), so comparisons of high bands between the paradigms are confounded unless it is removed, and an AR spectrum sampled at a few frequencies misjudges it.","data"),
data('other','minor','finding-motion-sampling',''')
q2("In unilateral sessions random folds always choose the highest order allowed (40), where blocks choose a median of 7.","In unilateral sessions random folds choose the highest order allowed (40) for 97% of position models, where blocks choose a median of 7. At which frequencies is the AR spectrum averaged, and was the 50 Hz interference removed?")
q2('''"fig15-left-hand-lda-pls-better"): q[i]''','''"fig15-left-hand-lda-pls-better","fig8-contra-best-bands","fig12-ipsi-improvement"): q[i]''')
q2('''"fig5-lda-patterns-differ","fig7-weak-ers-delta"''','''"fig5-lda-patterns-differ",''')
open('attempt.py','w').write(a)
E
python3 upd.py; cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json,yaml,sys; sys.path.insert(0,'/tmp/claude-1001/w'); import text
O=json.load(open('/tmp/claude-1001/w/O.json'))
print([(c,O[c],text.T[c][:2]) for c in O if tuple(O[c])!=(text.T[c][0],bool(text.T[c][1]))])
E
sed -n "/finding-mains/,/^\[/p" $TMPDIR/w/dev.txt | tail -34 | awk '{print $(NF-2)}' | sort -g | sed -n '1p;$p'; python3 $TMPDIR/w/make.py 13 && python3 $TMPDIR/w/attempt.py | wc -l; grep -nE "\brather\b|—" -r entries/farrokhi-2020 attempts/farrokhi-2020-01.yaml; python tools/entry.py check entries/farrokhi-2020; date -u
```

```
[]
awk: cmd. line:1: (FILENAME=- FNR=30) fatal: attempt to access field -1
=====
7521.9
6
0 error(s)
Tue Dec 22 16:31:33 UTC 2026
```

**Agent**

Outcomes in the text match. My new assumption puts a phrase in quotation marks as the paper's wording, so I'll check it against the paper before the final run.

**Agent calls Bash**

```bash
sed -n 572,600p paper/10.1088-1741-2552-ab848b.txt; grep -n -i "average.*power\|power.*averag\|from the 1-s\|time t from" paper/10.1088-1741-2552-ab848b.txt; grep -n "Resting" paper/10.1088-1741-2552-ab848b.txt | head -4; grep -n "last 5 min\|last 4 min\|15 min\|12 min" paper/10.1088-1741-2552-ab848b.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/Assumed that \\"the average of the power\\" in a band (section 2.4.1) is/Assumed that \\"the average of the power spectrum at seven frequency bands\\" (section 2.4.1) is/' $TMPDIR/w/text.py; grep -c "power spectrum at seven" $TMPDIR/w/text.py
grep -n "O1a\|resting\|rest position" -i paper/10.1088-1741-2552-ab848b.txt | head -5
python3 $TMPDIR/w/make.py 13 && python3 $TMPDIR/w/attempt.py >/dev/null; (time python tools/entry.py all entries/farrokhi-2020) 2>&1 | tail -6; python3 $TMPDIR/w/ver.py; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nums.py <<'E'
import nbformat,re,yaml
nb=nbformat.read('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb',4); C={c['id']:c for c in yaml.safe_load(open('claims/farrokhi-2020.yaml'))['claims']}
F=r'\d+\.?\d*(?:e[-+]?\d+)?'
allout=''.join(o.get('text','') for c in nb.cells if c.cell_type=='code' for o in c.outputs)
last=''
for c in nb.cells:
    if c.cell_type=='code':
        t=c.metadata.get('tags',[])
        if t and t[0].startswith('claim:'): last=t[0][6:]; buf=''.join(o.get('text','') for o in c.outputs)+str(C[last])
    elif c.source.startswith('**Result'):
        have=[float(x) for x in re.findall(F,buf)]; ha=[float(x) for x in re.findall(F,allout)]
        def ok(x,L):
            v=float(x); d=len(x.split('e')[0].split('.')[1]) if '.' in x else 0
            if 'e' in x: return any(h and abs(h/v-1)<.12 for h in L)
            return any(abs(round(h,d)-v)<1e-9 or abs(abs(h)-v)<=.5*10**-d*1.001 for h in L)
        body=re.sub(r'\d{4}-\d\d-\d\d_\(S\d+\)|gamma\d|Figure \S+|section \S+','',c.source)
        miss=[x for x in re.findall(F,body) if not ok(x,have)]
        print(last,'| not in the cell:',miss,'| nowhere:',[x for x in miss if not ok(x,ha)]) if miss else None
E
python3 $TMPDIR/w/nums.py
```

```
fig8-contra-better-high-bands | not in the cell: ['2958', '104', '200', '0.30', '7e-6', '0.8'] | nowhere: []
fig9a-ipsi-example | not in the cell: ['0.017', '0.148'] | nowhere: []
fig9b-contra-example | not in the cell: ['0.031', '0.373'] | nowhere: []
fig11ab-r-all-above-diagonal | not in the cell: ['60', '0.5'] | nowhere: ['60']
fig12-contra-performance | not in the cell: ['0.686'] | nowhere: []
fig13-bilateral-example | not in the cell: ['0.039'] | nowhere: []
fig14-right-hand-improvement | not in the cell: ['2e-8'] | nowhere: ['2e-8']
fig14-left-hand-improvement | not in the cell: ['2e-8'] | nowhere: ['2e-8']
fig15-left-hand-lda-pls-better | not in the cell: ['2e-9'] | nowhere: ['2e-9']
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/farrokhi-2020 2>&1 | tail -5; ls -la executed/farrokhi-2020/handover; python3 - <<'E'
import nbformat,glob,yaml,json,jsonschema,re
for f in glob.glob('executed/farrokhi-2020/handover/*.ipynb'):
    n=nbformat.read(f,4); t='\n'.join(c.source for c in n.cells); print(f,len(n.cells),'Result openers:',t.count('**Result'),'Summary:', '## Summary' in t)
    print([c.source[:90] for c in n.cells[-3:]])
a=yaml.safe_load(open('attempts/farrokhi-2020-01.yaml')); s=json.load(open('schemas/attempt.schema.json')); a['date']=str(a['date'])
print('schema',[e.message[:200] for e in jsonschema.Draft202012Validator(s).iter_errors(a)])
nb=json.load(open('entries/farrokhi-2020/reproduce_farrokhi_2020.ipynb')); tags={t for c in nb['cells'] for t in c['metadata'].get('tags',[])}
print('missing tags',[x['output'] for x in a['outcomes']+a['findings'] if 'output' in x and x['output'] not in tags], 'outputs in notebook',sum(bool(c.get('outputs')) for c in nb['cells']))
E
python tools/entry.py check entries/farrokhi-2020; git status --short entries attempts claims executed docs
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,base64
nb=nbformat.read('executed/farrokhi-2020/reproduce_farrokhi_2020.ipynb',4); i=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        d=o.get('data',{}).get('image/png')
        if d: i+=1; open(f'/tmp/claude-1001/w/x{i}.png','wb').write(base64.b64decode(d))
print(i)
E
cd $TMPDIR/w; ../v/bin/python - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,a=plt.subplots(4,2,figsize=(20,22))
for i,x in enumerate(a.flat):
    try: x.imshow(plt.imread(f'x{i+1}.png'))
    except Exception as e: print(e)
    x.axis('off')
plt.tight_layout(); plt.savefig('all.png',dpi=70)
E
```

```
wrote executed/farrokhi-2020/handover
total 1976
drwxr-xr-x 2 runner runner    4096 Dec 22 16:45 .
drwxr-xr-x 4 runner runner    4096 Dec 22 16:44 ..
-rw-r--r-- 1 runner runner   15291 Dec 22 16:44 decode.py
-rw-r--r-- 1 runner runner   55823 Dec 22 16:45 farrokhi-2020.yaml
-rw-r--r-- 1 runner runner    3450 Dec 22 16:44 judge.py
-rw-r--r-- 1 runner runner   14151 Dec 22 16:44 mc1.py
-rw-r--r-- 1 runner runner 1918604 Dec 22 16:44 reproduce_farrokhi_2020.ipynb
executed/farrokhi-2020/handover/reproduce_farrokhi_2020.ipynb 110 Result openers: 0 Summary: False
['c = "fig15-left-hand-lda-pls-better"; f = four(g15("Left_Wrist"), [.25, .36, .02, .03], [.', '### fig15-lda-pca-no-difference\n\n> there is no significant difference between the decoding', 'def nodiff(res, u, t):\n    n, txt = 0, []\n    for h in H2:\n        for meas in ("r", "NRMS']
schema []
missing tags [] outputs in notebook 0
0 error(s)
?? attempts/farrokhi-2020-01.yaml
?? entries/farrokhi-2020/
```

```
8
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n "/code claim:fig12-contra-perf/,/^=====/p" $TMPDIR/w/exec.txt | grep "O3b" ; python3 - <<'E'
import nbformat
n=nbformat.read('executed/farrokhi-2020/handover/reproduce_farrokhi_2020.ipynb',4)
import re
t=[c.source for c in n.cells if c.cell_type=='markdown' and re.search('reproduced|not reproduced|confound',c.source)]
print([x[:200] for x in t])
E
```

```
O3b random folds (own seed)        reproduced            state, Kalman, PLSR [0.726 0.676 0.69 ] (SD [0.11 0.1  0.1 ]); paper [0.78, 0.73, 0.62]
[]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -i 's/With random folds PLSR gives 0.686 and/With random folds PLSR gives 0.690 and/' $TMPDIR/w/text.py; python3 $TMPDIR/w/make.py 13 && python3 $TMPDIR/w/attempt.py >/dev/null; sed -n 1,20p entries/farrokhi-2020/README.md; sed -n '/^findings/,$p' attempts/farrokhi-2020-01.yaml | grep -n "kind\|severity"; (time python tools/entry.py all entries/farrokhi-2020) 2>&1 | tail -5; python3 $TMPDIR/w/ver.py | head -8; python3 $TMPDIR/w/nums.py | grep contra-perf; python tools/entry.py handover entries/farrokhi-2020 | tail -1; ls entries/farrokhi-2020; git status --short attempts entries claims questions docs executed; date -u
```

```
# Farrokhi and Erfanian (2020) from CRCNS mc-1

Tests the findings of [Farrokhi and Erfanian (2020)](https://doi.org/10.1088/1741-2552/ab848b) on
[CRCNS mc-1](https://doi.org/10.6080/K0FN14DZ), the ECoG and wrist positions of one macaque in 10
ipsilateral, 10 contralateral and 6 bilateral sessions of reaching for food.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| fig4-informative-sites-low-bands | Reproduced | yes |
| fig4-high-bands-widespread | Reproduced |  |
| fig4-ipsi-contra-maps-differ | Partially reproduced | yes |
| fig5-lda-patterns-differ | Reproduced | yes |
| fig5-idle-weights-opposite-sign | Reproduced |  |
| fig6-lda-separates-states | Reproduced |  |
| fig7-erd-theta-alpha-beta | Reproduced |  |
| fig7-weak-ers-delta | Partially reproduced |  |
| fig7-ers-gamma-after-movement | Not reproduced |  |
| fig8-contra-better-high-bands | Reproduced | yes |
| fig8-ipsi-better-low-bands | Partially reproduced | yes |
| fig8-ipsi-best-bands | Partially reproduced | yes |
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/farrokhi-2020/__pycache__ && rm -r entries/farrokhi-2020/__pycache__; python tools/entry.py check entries/farrokhi-2020; ls executed/farrokhi-2020/handover; git log --oneline -1
```

```
decode.cpython-313.pyc
judge.cpython-313.pyc
mc1.cpython-313.pyc
0 error(s)
decode.py
farrokhi-2020.yaml
judge.py
mc1.py
reproduce_farrokhi_2020.ipynb
6db3eac9 Agent run on farrokhi-2020: claims-check (success)
```

**Agent**

The Farrokhi & Erfanian (2020) attempt is finished: of 36 claims, 18 are reproduced, 15 partially reproduced, 2 not reproduced and 1 blocked. The entry passes its checks, runs from a clean environment, and is handed over for verification. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

"A" marks an outcome that rests on an assumption, meaning the possible readings of the paper disagree.

| Claim | Outcome | A | Key result |
|---|---|---|---|
| fig4-informative-sites-low-bands | Reproduced | A | 10 of 10 regions; gamma1 only just (1.04, 1.05) |
| fig4-high-bands-widespread | Reproduced | | coverage 0.98 / 0.89 against 0.61 / 0.45 |
| fig4-ipsi-contra-maps-differ | Partial | A | gamma1 differs, theta-alpha does not |
| fig5-lda-patterns-differ | Reproduced | A | 7 of 7 bands |
| fig5-idle-weights-opposite-sign | Reproduced | | 7 of 7 bands |
| fig6-lda-separates-states | Reproduced | | 6 of 6 sessions |
| fig7-erd-theta-alpha-beta | Reproduced | | falls of 0.79 to 1.00 SD |
| fig7-weak-ers-delta | Partial | | contralateral only |
| fig7-ers-gamma-after-movement | Not reproduced | | 0 of 8 significant rises |
| fig8-contra-better-high-bands | Reproduced | A | all 4 bands, but confounded by mains noise |
| fig8-ipsi-better-low-bands | Partial | A | theta-alpha only |
| fig8-ipsi-best-bands | Partial | A | beta yes, gamma2 no |
| fig8-contra-best-bands | Partial | A | gamma3 yes, gamma2 no |
| fig9a-ipsi-example | Partial | | 14 of 18 values |
| fig9b-contra-example | Not reproduced | A | 3 of 15 values; PLSR much better than printed |
| fig10-contra-reach-example | Blocked (metadata insufficient) | | the reach cannot be identified |
| fig11ab-r-all-above-diagonal | Partial | A | 118 of 120 points |
| fig11ab-nrms-below-diagonal | Partial | A | contralateral 29 and 27 of 30 |
| fig12-ipsi-performance | Reproduced | | r 0.74 / 0.61 / 0.62 |
| fig12-ipsi-improvement | Partial | A | +0.129, +0.116; both significant |
| fig12-contra-performance | Partial | A | PLSR 0.72 against the paper's 0.62 |
| fig12-contra-improvement | Partial | | +0.067, +0.046 (paper 0.05, 0.16) |
| fig12-unilateral-nrms | Reproduced | | 0.133, 0.133 |
| fig12-unilateral-nrms-improvement | Reproduced | A | 4 of 4 comparisons |
| ipsi-contra-no-difference | Reproduced | A | p = 0.41, 0.15 |
| fig13-bilateral-example | Partial | A | 7 of 12 values, with the file's hand names exchanged |
| fig11c-bilateral-better-than-others | Reproduced | A | all comparisons p ≤ 1e-4 |
| fig14-right-hand-performance | Reproduced | A | 6 of 6 values |
| fig14-left-hand-performance | Reproduced | A | 6 of 6 values |
| fig14-average-performance | Reproduced | A | r 0.63, 0.61 |
| fig14-right-hand-improvement | Partial | A | significant, but gains too small |
| fig14-left-hand-improvement | Partial | | significant, but gains too small |
| left-right-hand-no-difference | Reproduced | A | p = 0.53, 0.97 |
| fig15-right-hand-lda-pls-better | Reproduced | A | two values at the edge of tolerance |
| fig15-left-hand-lda-pls-better | Partial | A | one gain just outside tolerance |
| fig15-lda-pca-no-difference | Reproduced | | all p ≥ 0.21 |

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Hands (major):** the session matching Figure 13 (2018-07-12_(S1)) names the hands the other way round from the figure. Two more sessions show the same reversed Y signs. The files alone do not show whether the file or the figure is wrong.
- **Y axis (major):** its sign varies between sessions. In one ipsilateral session it is the opposite of Figure 7(a).
- **Mains noise (minor):** 50 Hz interference was not removed. It is about 30 times stronger in ipsilateral than contralateral sessions, so the high-band comparison in Figure 8 cannot be put down to the hand used.
- **Other minor problems:**
  - Recordings are longer than described.
  - Some ipsilateral channels are clipped.
  - Motion sampling is irregular.
  - There is no electrode map, channel order or ECoG unit.

**Assumptions**
- Movement is a wrist height more than 0.5 SD above its median.
- The 1 s window ends at the sample, and cross-validation folds are contiguous blocks.
- The state models have no constant term.
- The Kalman state is position, velocity and acceleration.
- Each session and direction counts as one value in the tests.
- Mutual information uses a 16-bin histogram.
- Testing data are minutes 10 to 15 (8 to 12 for bilateral sessions).
- Band power is the mean over the whole band.

**Questions for the paper's authors**
- How was movement labelled?
- What were the window position, folds, constant term, testing minutes and frequency grid, and was mains noise removed?
- What was the Kalman state?
- Which test and unit lie behind each p-value?
- Which mutual information estimator was used?
- Which session and reach does Figure 10 show, and what is Figure 7's baseline?

**Questions to a reader:** none.

## 3. Protocol points

1. **Which reading decides:** it does not say which reading counts as the base when they disagree. I used the first one the claims file lists.
2. **Seeds:** it does not cover a random method that is only an alternative reading. I ran all five seeds and marked nothing seed-sensitive.
3. **Recordings longer than described:** there is no rule for the testing stretch. I used the nominal minutes and ran two alternatives.
4. **Hand labels that contradict the paper:** there is no guidance. I kept the file's names and showed the exchanged version as a variant. For Figure 13 I matched hands by trajectory.
5. **Severity:** wrong labels count as critical, but unsettled cases are capped at major. I rated the hands finding major, so no verifier is required to review it.
6. **Finding cells that load only what they need:** this is impractical with a single 5.5 GB archive. They use the data already loaded.
7. **Blocked reason for an unidentified example:** either `metadata_insufficient` or `methods_underspecified` could apply. I chose the first.
8. **Numerical choices:** the protocol treats these as harmless standard choices, but one was not (see section 4). A convergence check would be a useful addition.

## 4. Runtime and failures

- The notebook takes about 13 minutes, and the whole run took about 2 h 20 min.
- **Numerical flaw, fixed:** my first full version averaged the spectrum on 40 frequencies per band, which misjudged the mains peak. I replaced it with an exact band mean, checked against 20,000 frequencies. An intermediate 160-point version was also not accurate enough.
- **Effect on outcomes:** I chose the exact method before seeing its results, but had already seen the 40- and 160-point ones. Compared with 40 points, two claims moved from partial to reproduced (`fig8-contra-better-high-bands`, `fig15-right-hand-lda-pls-better`) and one from reproduced to partial (`fig15-left-hand-lda-pls-better`). The 40-point version is still shown as a reading.
- No claim was dropped for time, and no spectral fits failed.

The analysis is in `entries/farrokhi-2020/`, the record is `attempts/farrokhi-2020-01.yaml`, and the verifier's package is in `executed/farrokhi-2020/handover/`.

## End of run

106 turns, 126 minutes, $10.76 at API prices, result: success.
