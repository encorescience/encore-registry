# touryan-2005 · author · run 50978592823

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/bna4yi9lo.txt

Preview (first 2KB):
Tue Dec 22 05:30:41 UTC 2026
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
cat README.md docs/design.md docs/archives/crcns.md; ls paper entries entries/* claims attempts
```

```
<persisted-output>
Output too large (118.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/b9di0ua6t.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/touryan-2005.yaml; cat paper/pvc-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/touryan-2005.yaml",
 "allow_large": true
}
```

```
1	# Claims for Touryan, Felsen & Dan (2005), "Spatial Structure of Complex Cell Receptive Fields
2	# Measured with Natural Images", Neuron 45, 781-791, tested on CRCNS:pvc-2.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, main text and Experimental Procedures in full
7	# (paper/10.1016-j.neuron.2005.01.029.txt), with the PDF pages opened for Figures 2 to 8 and for the
8	# equations the text garbles. Supplement: two figures (S1 and S2, simulations of model cells) that are
9	# not under paper/ and were not read. No result on recorded cells rests on them. The two claims about
10	# them (figs1-, figs2-) are written from what the main text says and give no numbers.
11	# The paper links to no analysis code. pvc-2's documentation (its readme) was read as a description
12	# only; no data file was opened, and no claim comes from the readme.
13	#
14	# DATA THE PAPER USED
15	# Single units in area 17 (V1) of anesthetized adult cats (2 to 6.5 kg), tungsten electrodes, all
16	# layers. 25 complex cells form the main sample (Figures 2E and 4B), 14 of the complex cells were
17	# also tested with random stimuli (Figure 7). The number of cats is not given.
18	# Cell selection (Recording): excluded when the mean rate to natural images was below 1 spike/s or
19	# when responses were not significantly correlated between repeats of the same stimulus; simple cells
20	# (clear ON and OFF subregions and first harmonic to DC ratio above 1 for the best drifting grating)
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries claims attempts | head -80; cat docs/archives/crcns.md; wc -c README.md docs/design.md
```

```
attempts:
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
armstrong-2026-01.yaml
arsenault-2019-01.yaml
asari-2009-01.yaml
asari-2009-02.yaml
ashworth-2025-01.yaml
athalye-2023-01.yaml
azcorra-2023-01.yaml
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/pvc-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers papers/datasets/touryan* papers/author-notes 2>&1| head -30; cat papers/datasets/touryan*; ls questions | head -3; ls -la entries/fouke-2025 claims/fouke* attempts/fouke*; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 12000
```

```
ls: cannot access 'papers/author-notes': No such file or directory
-rw-r--r-- 1 runner runner 266 Dec 22 05:17 papers/datasets/touryan-2005.yaml

paper:
total 612
drwxr-xr-x  2 runner runner   4096 Dec 22 05:30 .
drwxr-xr-x 20 runner runner   4096 Dec 22 05:30 ..
-rw-r--r--  1 runner runner 549254 Dec 22 05:30 10.1016-j.neuron.2005.01.029.pdf
-rw-r--r--  1 runner runner  55234 Dec 22 05:30 10.1016-j.neuron.2005.01.029.txt
-rw-r--r--  1 runner runner   4609 Dec 22 05:30 pvc-2.data-description.txt

papers:
total 736
drwxr-xr-x  4 runner runner   4096 Dec 22 05:17 .
drwxr-xr-x 20 runner runner   4096 Dec 22 05:30 ..
-rw-r--r--  1 runner runner 290263 Dec 22 05:17 authors.yaml
drwxr-xr-x  2 runner runner  20480 Dec 22 05:17 datasets
-rw-r--r--  1 runner runner 148428 Dec 22 05:17 institutions.yaml
-rw-r--r--  1 runner runner  28308 Dec 22 05:17 journals.yaml
-rw-r--r--  1 runner runner  22409 Dec 22 05:17 keys.yaml
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/10.1016-j.neuron.2005.01.029.txt | cut -c1-400 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-2/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-2/checksums.md5; nproc; free -g|head -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/=== page 7/,$p' paper/10.1016-j.neuron.2005.01.029.txt | head -c 29500 | sed '/^References$/,$d'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; which uv; ls ~/work/encore-registry/encore-registry/.venv 2>/dev/null; cat > ls.py <<'E'
import fsspec,zipfile
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-2/'
print(fsspec.open(B+'filelist.txt').open().read().decode())
for f in ['crcns-pvc2.zip','crcns-pvc2-matlab-files.zip']:
    z=zipfile.ZipFile(fsspec.open(B+f,block_size=2**20).open())
    for i in z.infolist():
        if not i.filename.endswith('/'): print(i.file_size,i.compress_size,i.date_time[:3],i.filename)
E
uv venv -q -p 3.12 v && uv pip install -q -p v/bin/python fsspec aiohttp requests numpy scipy matplotlib pandas && v/bin/python -I ls.py
```

```
<persisted-output>
Output too large (170.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/bq50tq5co.txt

Preview (first 2KB):
/tmp/claude-1001
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
# CRCNS.org 'pvc-2' dataset files
# To use this for fetching files, comment out files that are
# not needed by putting a '#' as the first character on the line (default mode)
# or put a '+' as the first character to specifiy files to be fetched (+ mode).
# mode='default' (change to '+' for + mode).
 crcns-pvc2-matlab-files.zip	18452 (18.0 KB)
 crcns-pvc2-readme.pdf	64905 (63.3 KB)
 crcns-pvc2.zip	76075966 (72.5 MB)
 checksums.md5	214

1962 668 (2008, 1, 12) crcns-pvc2/1D_white_noise/Spike_and_Log_Files/000412.a01/000412.a01atune.log
2048 1095 (2008, 1, 12) crcns-pvc2/1D_white_noise/Spike_and_Log_Files/000412.a01/000412.a01atune.sa0
1790 618 (2008, 1, 12) crcns-pvc2/1D_white_noise/Spike_and_Log_Files/000412.a01/000412.a01bmsq.log
944 238 (2008, 1, 12) crcns-pvc2/1D_white_noise/Spike_and_Log_Files/000412.a01/000412.a01bmsq.sa0
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/bq50tq5co.txt; sed 's/,.*) /) /; s#crcns-pvc2/##' $F | grep -v 1D_white | awk '{print $1,$NF}'; grep 1D_white $F | awk '{print $NF}' | cut -d/ -f3,4 | sort | uniq -c | wc -l
sed -n '/=== page 10/,/^References/p' ~/work/encore-registry/encore-registry/paper/10.1016-j.neuron.2005.01.029.txt | head -110
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ls2.py <<'E'
import fsspec,zipfile,collections,io
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-2/'
b=fsspec.open(B+'crcns-pvc2.zip').open().read()
z=zipfile.ZipFile(io.BytesIO(b))
d=collections.defaultdict(list)
for i in z.infolist():
    p=i.filename.split('/')
    if '2D_n' in i.filename and 'Spike' in i.filename and p[-1]: d[p[3]].append((p[-1],i.file_size))
for k,v in d.items(): print(k,len(v),' '.join(n.replace(k,'~') for n,s in sorted(v) if n.endswith('.sa0')), '| logs-only:',[n for n,s in v if n.endswith('.log') and n[:-4]+'.sa0' not in [q[0] for q in v]])
print(z.read('crcns-pvc2/2D_noise_natural/Stimulus_Files/2d-noise-natural-stimulus-readme.txt').decode())
print([i.filename for i in z.infolist() if 'Stimulus_Files' in i.filename and '1D' in i.filename or i.filename.count('/')<3])
for i in z.infolist():
    if '031022.A.a02' in i.filename and i.filename.endswith(('iequalpower_C1.log','tune.log')): print(i.filename);print(z.read(i).replace(b'\0',b'~').decode('latin1'))
z2=zipfile.ZipFile(fsspec.open(B+'crcns-pvc2-matlab-files.zip').open())
for i in z2.infolist():
    print(i.filename)
    if i.filename.endswith('.m') : print(z2.read(i).decode('latin1'))
E
v/bin/python -I ls2.py > ls2.txt; wc ls2.txt; head -c 28000 ls2.txt
```

```
1712  5597 59072 ls2.txt
031022.A.a02 12 031021.A.a02iequalpower_C1.sa0 031021.A.a02jequalpower_C1.sa0 031021.A.a02kequalpower_C1.sa0 ~rwhitenednatural_A1.sa0 ~twhitenednatural_A1.sa0 ~vwhitenednatural_A1.sa0 | logs-only: []
030826.A.a01 10 ~fequalpower_C1.sa0 ~gequalpower_C1.sa0 ~hequalpower_C1.sa0 ~irandomphase_A1.sa0 ~krandomphase_A1.sa0 | logs-only: []
030605.A.b02 6 ~cequalpower_B3.sa0 ~dequalpower_B3.sa0 ~eequalpower_B3.sa0 | logs-only: []
030605.A.b03 4 ~bequalpower_B2.sa0 ~cequalpower_B2.sa0 | logs-only: []
030606.A.d02 4 ~jequalpower_B3.sa0 ~kequalpower_B3.sa0 | logs-only: []
030610.A.a02 8 ~bequalpower_B1.sa0 ~cequalpower_B1.sa0 ~dequalpower_B1.sa0 ~eequalpower_B1.sa0 | logs-only: []
030612.A.g03 4 ~jequalpower_B1.sa0 ~kequalpower_B1.sa0 | logs-only: []
030701.A.a01 4 ~fequalpower_C1.sa0 ~gequalpower_C1.sa0 | logs-only: []
030702.A.a02 10 ~jequalpower_C1.sa0 ~kequalpower_C1.sa0 ~nequalpower_C1.sa0 ~pequalpower_C1.sa0 ~requalpower_C1.sa0 | logs-only: []
030702.A.a03 8 ~hequalpower_C2.sa0 ~jequalpower_C2.sa0 ~lequalpower_C2.sa0 ~nequalpower_C2.sa0 | logs-only: []
030704.A.g01 8 ~bequalpower_C3.sa0 ~cequalpower_C3.sa0 ~eequalpower_C3.sa0 ~gequalpower_C3.sa0 | logs-only: []
030704.A.g02 10 ~bequalpower_C3.sa0 ~cequalpower_C3.sa0 ~eequalpower_C3.sa0 ~gequalpower_C3.sa0 ~iequalpower_C3.sa0 | logs-only: []
030709.A.b02 10 ~bequalpower_C1.sa0 ~cequalpower_C1.sa0 ~eequalpower_C1.sa0 ~gequalpower_C1.sa0 ~iequalpower_C1.sa0 | logs-only: []
030709.A.b03 10 ~cequalpower_C2.sa0 ~dequalpower_C2.sa0 ~eequalpower_C2.sa0 ~gequalpower_C2.sa0 ~iequalpower_C2.sa0 | logs-only: []
030710.A.d01 8 ~fequalpower_C1.sa0 ~gequalpower_C1.sa0 ~iequalpower_C1.sa0 ~kequalpower_C1.sa0 | logs-only: []
030710.A.d03 8 ~fequalpower_C2.sa0 ~gequalpower_C2.sa0 ~iequalpower_C2.sa0 ~kequalpower_C2.sa0 | logs-only: []
030715.A.a01 10 ~fequalpower_C1.sa0 ~gequalpower_C1.sa0 ~iequalpower_C1.sa0 ~kequalpower_C1.sa0 ~mequalpower_C1.sa0 | logs-only: []
030716.A.b02 4 ~mequalpower_C3.sa0 ~oequalpower_C3.
[... 669 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > logs.py <<'E'
import fsspec,zipfile,collections,io,re,numpy as np,hashlib
import scipy.io as sio
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-2/'
b=fsspec.open(B+'crcns-pvc2.zip').open().read()
z=zipfile.ZipFile(io.BytesIO(b))
N=z.namelist()
print('2D tune:',[n for n in N if '2D_n' in n and 'tune' in n][:5])
c1={n.split('/')[3] for n in N if '1D_w' in n and 'Spike' in n}-{''}; c2={n.split('/')[3] for n in N if '2D_n' in n and 'Spike' in n}-{''}
print(len(c1),len(c2),'overlap',c1&c2, sorted(c1)[:3],sorted(c1)[-3:])
import collections
v=collections.defaultdict(collections.Counter)
H={}
for n in N:
    if '2D_n' in n and 'Spike' in n and n.endswith('.sa0'):
        raw=z.read(n); a=np.frombuffer(raw[828:],'<i4') if raw[:7]==b'DAN_SPK' else np.frombuffer(raw,'<i4')
        log=z.read(n[:-4]+'.log').decode('latin1'); L={}
        for l in log.splitlines():
            m=re.match(r'([^\0]+)\0+(.*)',l)
            if m: L[m[1].strip()]=m[2].replace('\0','~').strip()
        for k in L: v[k][L[k]]+=1
        h=hashlib.md5(a.tobytes()).hexdigest()[:6]
        dup=H.get(h,''); H[h]=n
        off=np.frombuffer(raw[472:472+60],'<i4')
        print(n.split('/')[-1],len(a),a[:1],a[-1:]/1e4,'uns' if (np.diff(a)<0).any() else '',(np.diff(a)<10).mean().round(4),L.get('MovieList'),L.get('FrameRateFactor'),L.get('RefreshRate'),L.get('RemoteRefreshRate'),L.get('FileTime'),L.get('FinishedStatus'),L.get('StiW'),L.get('StiX'),L.get('StiY'),'DUP '+dup if dup else '',off.tolist())
for k in v:
    print(k,len(v[k]),v[k].most_common(3))
for n in N:
    if 'Stimulus_Files/' in n and '2D' in n and n.endswith('.mat'):
        m=sio.loadmat(io.BytesIO(z.read(n)))
        for k in m:
            if k[0]!='_':
                x=m[k].astype(float); f=x.reshape(144,-1)
                print(n.split('/')[-1],k,m[k].dtype,x.shape,x.min(),x.max(),'mean',f.mean().round(3),'framemean sd',f.mean(0).std().round(3),'rms',(f-f.mean(0)).std(0).mean().round(2),(f-f.mean(0)).std(0).std().round(2),hashlib.md5(m[k].tobytes()).hexdigest()[:6])
E
v/bin/python -I logs.py > logs.txt; cut -c1-330 logs.txt; date -u
```

```
<persisted-output>
Output too large (60.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/bt2zlu2ym.txt

Preview (first 2KB):
Traceback (most recent call last):
  File "/tmp/claude-1001/w/logs.py", line 32, in <module>
    x=m[k].astype(float); f=x.reshape(144,-1)
      ^^^^^^^^^^^^^^^^^^
ValueError: could not convert string to float: np.str_('broad movie')
2D tune: []
61 48 overlap set() ['000412.a01', '000413.b03', '000413.b04'] ['020308.A.d01', '020321.A.i01', '020321.A.i02']
031021.A.a02iequalpower_C1.sa0 3834 [1739] [1004.6662]  0.0 1 Equalpower_C1_25hz.mv 5 119.428780 119.426920 10/21/2003 20:39:31 finished 11.000000 2.500000 -4.000000  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 808530736, 1093546290, 842031406, 1970365801, 1869638753]
031021.A.a02jequalpower_C1.sa0 4308 [408] [1004.4965]  0.0002 1 Equalpower_C1_25hz.mv 5 119.428780 119.426920 10/21/2003 20:59:3 finished 11.000000 2.500000 -4.000000  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 808530736, 1093546290, 842031406, 1970365802, 1869638753]
031021.A.a02kequalpower_C1.sa0 4424 [1120] [1003.935]  0.0 1 Equalpower_C1_25hz.mv 5 119.428780 119.426920 10/21/2003 21:22:13 finished 11.000000 2.500000 -4.000000  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 808530736, 1093546290, 842031406, 1970365803, 1869638753]
031022.A.a02rwhitenednatural_A1.sa0 5829 [329] [1004.5545]  0.0005 1 WhitenedNatural_A1_25hz.mv 5 119.428780 119.426920 10/21/2003 23:59:0 finished 11.000000 2.500000 -4.000000  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 808530736, 1093546290, 842031406, 1768454002, 1701733748]
031022.A.a02twhitenednatural_A1.sa0 4753 [1642] [1004.6289]  0.0 1 WhitenedNatural_A1_25hz.mv 5 119.428780 119.426920 10/22/2003 0:45:55 finished 11.000000 2.500000 -4.000000  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 808530736, 1093546546, 842031406, 1768454004, 1701733748]
031022.A.a02vwhitenednatural_A1.sa0 4075 [1291] [1004.5808]  0.0002 1 WhitenedNatural_A1_25hz.mv 5 119.42878
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/if k\[0\]!='_':/if k[0]!='_' and m[k].size<1000: print(n.split('\/')[-1],k,m[k])\n            elif k[0]!='_':/" logs.py; sed -i "s/,off.tolist())/)/;s/,L.get('RefreshRate'),/,/" logs.py; v/bin/python -I logs.py > logs.txt 2>&1; grep -n '\.sa0' logs.txt | sed 's/_25hz.mv//;s/finished 11.000000/fin/' | awk '{$1=$1;print}' | cut -d: -f2- | cut -c1-230
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v '\.sa0 [0-9]' logs.txt | cut -c1-260 | tail -110
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/b5i8a342p.txt

Preview (first 2KB):
031021.A.a02iequalpower_C1.sa0 3834 [1739] [1004.6662] 0.0 1 Equalpower_C1 5 119.426920 10/21/2003 20:39:31 fin 2.500000 -4.000000
031021.A.a02jequalpower_C1.sa0 4308 [408] [1004.4965] 0.0002 1 Equalpower_C1 5 119.426920 10/21/2003 20:59:3 fin 2.500000 -4.000000
031021.A.a02kequalpower_C1.sa0 4424 [1120] [1003.935] 0.0 1 Equalpower_C1 5 119.426920 10/21/2003 21:22:13 fin 2.500000 -4.000000
031022.A.a02rwhitenednatural_A1.sa0 5829 [329] [1004.5545] 0.0005 1 WhitenedNatural_A1 5 119.426920 10/21/2003 23:59:0 fin 2.500000 -4.000000
031022.A.a02twhitenednatural_A1.sa0 4753 [1642] [1004.6289] 0.0 1 WhitenedNatural_A1 5 119.426920 10/22/2003 0:45:55 fin 2.500000 -4.000000
031022.A.a02vwhitenednatural_A1.sa0 4075 [1291] [1004.5808] 0.0002 1 WhitenedNatural_A1 5 119.426920 10/22/2003 1:21:22 fin 2.500000 -4.000000
030826.A.a01fequalpower_C1.sa0 1798 [1007] [1004.7093] 0.0 1 Equalpower_C1 5 119.426920 8/26/2003 19:28:39 finished 7.000000 -2.000000 6.500000
030826.A.a01gequalpower_C1.sa0 2110 [800] [1004.2167] 0.0 1 Equalpower_C1 5 119.426920 8/26/2003 19:45:41 finished 7.000000 -2.000000 6.500000
030826.A.a01hequalpower_C1.sa0 2393 [699] [1004.2188] 0.0 1 Equalpower_C1 5 119.426920 8/26/2003 20:4:19 finished 7.000000 -2.000000 6.500000
030826.A.a01irandomphase_A1.sa0 3535 [761] [1004.5704] 0.0 1 Randomphase_A1 5 119.426920 8/26/2003 20:22:9 finished 7.000000 -2.000000 6.500000
030826.A.a01krandomphase_A1.sa0 2403 [703] [1004.0708] 0.0 1 Randomphase_A1 5 119.426920 8/26/2003 21:1:15 finished 7.000000 -2.000000 6.500000
030605.A.b02cequalpower_B3.sa0 3465 [860] [1004.7783] 0.0089 1 Equalpower_B3 5 119.426926 6/5/2003 7:53:36 finished 14.000000 -2.000000 -3.000000
030605.A.b02dequalpower_B3.sa0 2878 [10121] [1004.7665] 0.0076 1 Equalpower_B3 5 119.
[... 4 more lines not kept]
```

```
CRFContrast 1 [('1.000000', 217)]
nCRFRatio 8 [('2.000000', 104), ('1.031250', 52), ('2.542211', 32)]
nCRFSize 40 [('22.178403', 16), ('11.245862', 13), ('17.448124', 12)]
nCRFDirection 24 [('0.000000', 36), ('10.000000', 31), ('150.000000', 22)]
nCRFContrast 2 [('1.000000', 198), ('0.900000', 19)]
OuterDirection 1 [('0.000000', 217)]
SingleTestTime 2 [('3', 214), ('2', 3)]
Interval 1 [('1', 217)]
DataPoints 3 [('16', 88), ('11', 71), ('24', 58)]
Repeats 3 [('2', 154), ('1', 61), ('3', 2)]
DirectionList 1 [('10 330.000000 345.000000 0.000000 15.000000 30.000000 150.000000 165.000000 180.000000 195.000000 210.000000', 217)]
SpatialList 3 [('17 0.031250 0.044200 0.050000 0.062500 0.070000 0.088400 0.100000 0.125000 0.140000 0.160000 0.177000 0.200000 0.220000 0.250000 0.300000 0.354000 0.500000', 109), ('16 0.050000 0.063000 0.080000 0.100000 0.126000 0.159000 0.200000 0.251000 0.
TemporalList 1 [('8 0.031250 0.062500 0.125000 0.250000 0.500000 1.000000 2.000000 4.000000', 217)]
TestSequence 55 [('0', 9), ('24 13 11 8 23 7 4 10 22 6 17 1 9 0 14 19 3 5 2 21 18 12 16 20 15', 7), ('22 3 4 8 6 9 10 7 1 2 0 5 4 8 5 7 9 2 0 1 3 10 6', 6)]
TestValueSequence 55 [('0', 9), ('24 195.00000 165.00000 120.00000 345.00000 105.00000 60.00000 150.00000 330.00000 90.00000 255.00000 15.00000 135.00000 0.00000 210.00000 285.00000 45.00000 75.00000 30.00000 315.00000 270.00000 180.00000 240.00000 300.00000 2
StiName 1 [('f21surround', 217)]
StiX 37 [('-2.000000', 14), ('-8.700000', 11), ('4.000000', 10)]
StiY 33 [('2.000000', 17), ('1.000000', 16), ('3.000000', 14)]
StiW 31 [('12.000000', 21), ('11.000000', 20), ('9.000000', 14)]
StiH 31 [('12.000000', 21), ('11.000000', 20), ('9.000000', 14)]
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v '\.sa0 [0-9]' logs.txt | cut -c1-260 | head -40; echo; grep '\.sa0 [0-9]' logs.txt | awk '{print $1,$2,$3,$4}' | sed 's/_25hz//' | tail -204 | paste - - | cut -c1-200; grep -n uns logs.txt | head; grep DUP logs.txt
```

```
2D tune: []
61 48 overlap set() ['000412.a01', '000413.b03', '000413.b04'] ['020308.A.d01', '020321.A.i01', '020321.A.i02']
FileType 1 [('f21lv test log file', 217)]
FileVersion 1 [('2.0', 217)]
FileVersionExt 2 [('2.1', 153), ('2.2', 64)]
FileName 217 [('031021.A.a02iequalpower_C1.log', 1), ('031021.A.a02jequalpower_C1.log', 1), ('031021.A.a02kequalpower_C1.log', 1)]
FileCreator 2 [('f21mlv.vi', 153), ('f21mlv.v2.vi', 64)]
FileTime 217 [('10/21/2003 20:39:31', 1), ('10/21/2003 20:59:3', 1), ('10/21/2003 21:22:13', 1)]
TestType 1 [('normal', 217)]
Testname 210 [('A.a01fequalpower_C1', 3), ('A.a01gequalpower_C1', 3), ('A.a02jequalpower_C1', 2)]
RemoteRefreshRate 15 [('119.426922', 32), ('119.426990', 30), ('119.426926', 29)]
RefreshRate 23 [('119.428767', 20), ('119.428885', 19), ('119.428771', 18)]
FrameRateFactor 1 [('5', 217)]
FrameRate 22 [('23.897548', 27), ('23.885753', 20), ('23.885777', 19)]
TCMode 4 [('Spatial_Fre', 88), ('Ori_CRF_Standard', 58), ('Ori_CRF_Static_nCRF_Partial', 39)]
CRFShowType 3 [('crf', 103), ('bar', 86), ('none', 28)]
OriX 57 [('-1.687500', 12), ('-8.500000', 11), ('-1.500000', 6)]
OriY 53 [('1.312500', 19), ('1.187500', 11), ('2.062500', 10)]
GratingsW 41 [('17.448124', 12), ('12.337686', 11), ('17.448126', 11)]
GratingsH 36 [('21.810157', 18), ('15.422110', 17), ('21.810156', 14)]
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep '\.sa0 [0-9]' logs.txt | grep -o 'sa0 .*' | awk '{print}' | grep -E 'uns|rep1' | head; grep -E 'rep1|040610|040909.A.c07|031021|030730|030605' logs.txt | cut -c1-260; grep '\.sa0 [0-9]' logs.txt | grep -oE '\] [ uns]*0?\.?[0-9.]* ?1 [A-Za-z_0-9]*(25hz|)\.mv [0-9] [0-9.]*' | awk '{print $NF,$(NF-1)}' | sort | uniq -c; date -u
```

```
031021.A.a02iequalpower_C1.sa0 3834 [1739] [1004.6662]  0.0 1 Equalpower_C1_25hz.mv 5 119.426920 10/21/2003 20:39:31 finished 11.000000 2.500000 -4.000000 
031021.A.a02jequalpower_C1.sa0 4308 [408] [1004.4965]  0.0002 1 Equalpower_C1_25hz.mv 5 119.426920 10/21/2003 20:59:3 finished 11.000000 2.500000 -4.000000 
031021.A.a02kequalpower_C1.sa0 4424 [1120] [1003.935]  0.0 1 Equalpower_C1_25hz.mv 5 119.426920 10/21/2003 21:22:13 finished 11.000000 2.500000 -4.000000 
030605.A.b02cequalpower_B3.sa0 3465 [860] [1004.7783]  0.0089 1 Equalpower_B3_25hz.mv 5 119.426926 6/5/2003 7:53:36 finished 14.000000 -2.000000 -3.000000 
030605.A.b02dequalpower_B3.sa0 2878 [10121] [1004.7665]  0.0076 1 Equalpower_B3_25hz.mv 5 119.426926 6/5/2003 8:10:40 finished 14.000000 -2.000000 -3.000000 
030605.A.b02eequalpower_B3.sa0 3582 [1366] [1002.9744]  0.0064 1 Equalpower_B3_25hz.mv 5 119.426926 6/5/2003 8:28:8 finished 14.000000 -2.000000 -3.000000 
030605.A.b03bequalpower_B2.sa0 9147 [351] [1004.6832]  0.009 1 Equalpower_B2_25hz.mv 5 119.426926 6/5/2003 15:7:53 finished 12.000000 1.200000 -0.700000 
030605.A.b03cequalpower_B2.sa0 8796 [1010] [1004.7707]  0.0103 1 Equalpower_B2_25hz.mv 5 119.426926 6/5/2003 15:27:33 finished 12.000000 1.200000 -0.700000 
030730.A.c03bequalpower_C3.sa0 4682 [5059] [1004.4862]  0.0066 1 Equalpower_C3_25hz.mv 5 119.426926 7/30/2003 11:28:50 finished 13.000000 -1.000000 5.500000 
030730.A.c03cequalpower_C3.sa0 4395 [1444] [1004.5806]  0.005 1 Equalpower_C3_25hz.mv 5 119.426926 7/30/2003 11:46:1 finished 13.000000 -1.000000 5.500000 
030730.A.c03dequalpower_C3.sa0 5399 [42] [1003.2626]  0.0039 1 Equalpower_C3_25hz.mv 5 119.426926 7/30/2003 12:3:36 finished 13.000000 -1.000000 5.500000 
030730.A.c03fequalpower_C1.sa0 9320 [274] [1004.7785]  0.0048 1 Equalpower_C1_25hz.mv 5 119.426926 7/30/2003 12:49:4 finished 13.000000 -1.000000 5.500000 
030730.A.c03hequalpower_C1.sa0 8638 [1168] [1004.7476]  0.0046 1 Equalpower_C1_25hz.mv 5 119.426926 7/30/2003 13:24:26 finishe
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -nE '^def |^    """|errors.append|problems.append|fail\(' tools/entry.py | head -90; wc -l tools/entry.py; python -c "import fitz" 2>&1; which pdftoppm; ls schemas; python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1800],'\n---')
print(nb['metadata'])
E
```

```
84:        self.errors.append(f"{where}: {message}")
88:def dataset_id(record: dict) -> str | None:
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
97:def dataset_ids(record: dict) -> list[str]:
98:    """The identifiers of every dataset an attempt record used."""
102:def claims_paths() -> list[Path]:
103:    """Every claims file: the papers' own (claims/<paper>.yaml), and the per-dataset ones from before the cutover
108:def claims_target(data: dict) -> tuple:
109:    """How a claims file is looked up: its paper, and its dataset for a per-dataset file."""
113:def lookup(index: dict, attempt: dict):
114:    """The claims an attempt was tested on: the per-dataset file of its one dataset if there is one, else the
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
148:    """The parsed file, or None after reporting that it is not valid YAML."""
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
165:    """YAML dates as strings, so JSON Schema's string formats apply."""
175:def code_of(notebook_path: Path) -> str:
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q -p v/bin/python pymupdf; v/bin/python -I - <<'E'
import fitz
d=fitz.open('paper/10.1016-j.neuron.2005.01.029.pdf')
for p in (2,4): d[p].get_pixmap(dpi=130).save(f'p{p+1}.png')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 182,505p tools/entry.py; grep -n '"findings"' -A70 schemas/attempt.schema.json | head -120
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p ~/work/encore-registry/encore-registry/entries/touryan-2005; cd ~/work/encore-registry/encore-registry/entries/touryan-2005; cat > pvc2.py <<'E'
"""Loading and measures for CRCNS pvc-2 (unversioned), written for Touryan, Felsen and Dan (2005).

Paper: doi:10.1016/j.neuron.2005.01.029. "M1" to "M5" and "O1" to "O10" are the method items and the open
details listed at the top of claims/touryan-2005.yaml, which cite the paper. Each function says where its
parameters come from: the claims file, a passage of the paper, an assumption, or a standard choice.
"""
import collections
import io
import re
import zipfile
import zlib
from datetime import datetime

import fsspec
import numpy as np
from scipy import io as sio
from scipy.optimize import curve_fit, least_squares

DATASET_ID = "pvc-2"
DATASET_VERSION = "unversioned"
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-2/"
ROOT = "crcns-pvc2/2D_noise_natural/"

N_PIX = 144            # 12 x 12 pixels (Natural Image Ensemble)
N_FRAMES = 24000       # images per ensemble (Natural Image Ensemble)
MONITOR_FRAMES = 5     # monitor frames per image (Random Stimulus Ensemble, last paragraph); in every log too
REVISED = datetime(2004, 11, 23)  # the paper's "Revised" date (page 790)


def seed(claim, offset=0):
    """The claim's seed, as docs/protocol.md gives it."""
    return zlib.crc32(f"touryan-2005/{claim}".encode()) + offset


# --- loading ---------------------------------------------------------------------------------------------

def open_zip(name="crcns-pvc2.zip"):
    """The zip opened in place over range requests."""
    return zipfile.ZipFile(fsspec.open(BASE + name, block_size=2**20).open())


def parse_log(raw):
    """A .log file's fields. Names and values are separated by null characters (data description)."""
    out = {}
    for line in raw.decode("latin1").splitlines():
        m = re.match(r"([^\0]+)\0+(.*)", line)
        if m:
            out[m[1].strip()] = m[2].replace("\0", " ").strip()
    return out


def parse_spikes(raw):
    """Spike times in seconds. 828-byte header, then int32 in 0.1 ms units (fget_spk.m; data description)."""
    assert raw[:7] == b"DAN_SPK"
    return np.frombuffer(raw[828:], "<i4") / 1e4


def load_runs(z):
    """Every 2D run: folder (the cell), file, stimulus named in the log, spike times, image duration."""
    runs = []
    for name in z.namelist():
        if not (name.startswith(ROOT + "Spike_and_Log_Files/") and name.endswith(".sa0")):
            continue
        log = parse_log(z.read(name[:-4] + ".log"))
        movie = log["MovieList"].split()[1].replace(".mv", "").replace("_25hz", "")
        # Image duration from the remote refresh rate: tori.m in the data set's MATLAB files uses it "because
        # spk has been corrected by remote rr".
        runs.append(dict(cell=name.split("/")[3], file=name.split("/")[-1], movie=movie,
                         spikes=parse_spikes(z.read(name)), log=log,
                         image_s=int(log["FrameRateFactor"]) / float(log["RemoteRefreshRate"]),
                         time=datetime.strptime(log["FileTime"], "%m/%d/%Y %H:%M:%S")))
    return runs


def load_movie(z, movie):
    """A stimulus as uint8, images by pixels (y varies slowest within an image: pixel = 12 * y + x)."""
    m = sio.loadmat(io.BytesIO(z.read(f"{ROOT}Stimulus_Files/{movie}_25hz.mat")))
    return m["mov"].transpose(2, 0, 1).reshape(N_FRAMES, N_PIX), str(m["other_notes"][0])


def to_contrast(mov):
    """Images as in the Natural Image Ensemble: luminance from -1 to 1 (0 to 255 here), mean removed."""
    s = mov.astype(float) / 127.5
    return s - s.mean(1, keepdims=True)


def counts(run, delay=1, n=N_FRAMES):
    """Spikes per image, for the image shown `delay` images before the one on screen at the spike.
    delay = 1 is the paper's (M1: "the natural image preceding each spike by one frame (41.8 ms)")."""
    k = np.floor(run["spikes"] / run["image_s"]).astype(int) - delay
    return np.bincount(k[(k >= 0) & (k < n)], minlength=n)


def burst_free(x):
    return x


class Cell:
    """One folder's natural image runs on the given ensembles, as counts per image and repeat."""

    def __init__(self, name, runs, movies, delay=1):
        self.name = name
        self.ensembles = sorted({r["movie"] for r in runs})
        self.date = min(r["time"] for r in runs)
        self.repeats = {e: np.array([counts(r, delay) for r in runs if r["movie"] == e]) for e in self.ensembles}
        self.image_s = runs[0]["image_s"]
        self.movies = movies
        self.n_runs = len(runs)
        self.duration = N_FRAMES * self.image_s * self.n_runs
        self.n_all = sum(len(r["spikes"]) for r in runs)
        self.rate = self.n_all / self.duration

    def data(self, keep=None):
        """Images, spikes summed over repeats and number of presentations per image, over all ensembles.
        `keep` is a mask over the 24,000 images of each ensemble."""
        keep = np.ones(N_FRAMES, bool) if keep is None else keep
        s = np.concatenate([self.movies[e][keep] for e in self.ensembles])
        n = np.concatenate([self.repeats[e].sum(0)[keep] for e in self.ensembles])
        w = np.concatenate([np.full(keep.sum(), len(self.repeats[e])) for e in self.ensembles])
        return s, n, w

    def repeat_correlation(self):
        """Pearson r of spike counts per image between repeats: mean r over pairs, and the pooled p-value.
        O4 reading (a). Pairs are pooled as one test per cell: the first pair of each ensemble joined."""
        from scipy import stats
        rs, a, b = [], [], []
        for x in self.repeats.values():
            for i in range(len(x)):
                for j in range(i + 1, len(x)):
                    rs.append(np.corrcoef(x[i], x[j])[0, 1])
            if len(x) > 1:
                a.append(x[0]); b.append(x[1])
        if not a:
            return np.nan, np.nan
        return np.mean(rs), stats.pearsonr(np.concatenate(a), np.concatenate(b))[1]


# --- spike-triggered correlation analysis (M2, M3) ----------------------------------------------------------

def second_moment(s, n):
    """(1/N) sum of S_m S_n over spikes (STC Analysis for White-Noise Stimuli)."""
    return (s * n[:, None]).T @ s / n.sum()


class Whitening:
    """Sw = S U D and V = Vw' D U^-1 (M2). The `cutoff` fraction of 144 eigenvectors with the largest
    eigenvalues are normalized (35% is 50 of 144). The rest are "not normalized": reading "one" gives them
    D = 1, reading "continuous" gives them the value at the cutoff (O2). The zero-variance mean is dropped."""

    def __init__(self, cs, cutoff, reading):
        lam, u = np.linalg.eigh(cs)
        lam, u = lam[::-1], u[:, ::-1]
        ok = lam > 1e-9 * lam[0]
        self.lam, self.u = lam[ok], u[:, ok]
        k = min(int(round(cutoff * N_PIX)), ok.sum())
        self.k = k
        beyond = {"one": 1.0, "continuous": 1 / np.sqrt(self.lam[k - 1])}.get(reading)
        if reading == "none":                       # no normalization at all (figs1-normalization-needed)
            k = 0; beyond = 1.0
        self.d = np.where(np.arange(len(self.lam)) < k, 1 / np.sqrt(self.lam), beyond)
        self.t = self.u * self.d                    # pixels to whitened space

    def eig(self, c):
        """Eigenvalues (descending) and eigenvectors of a pixel second-moment matrix in the whitened space."""
        w, v = np.linalg.eigh(self.t.T @ c @ self.t)
        return w[::-1], v[:, ::-1]

    def to_pixels(self, vw):
        v = (self.t @ vw).T
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    def linear_rf(self, sta):
        """STA normalized twice with the same cutoff, the linear analogue of V = Vw' D U^-1."""
        return self.t @ (self.t.T @ sta)


def control_counts(n_spikes, w, rng):
    """A random spike train: each spike assigned to a presentation uniformly at random (O3)."""
    return rng.multinomial(n_spikes, w / w.sum())


def controls(s, n, w, rng, n_control=50):
    """Second moments and STAs of 50 random spike trains with the same number of spikes (M3)."""
    cs, stas = [], []
    for _ in range(n_control):
        m = control_counts(int(n.sum()), w, rng)
        cs.append(second_moment(s, m)); stas.append(m @ s / m.sum())
    return np.array(cs), np.array(stas)


def n_significant(ev, control, sd=10):
    """The two criteria of M3. Returns the number passing both and the number passing the first alone.
    Second criterion: the interval is mean +/- 10 SD of the neighbor differences of eigenvalues that did not
    pass the first ("points between the dashed lines in Figure 2A"). A point beyond it at rank k, counted among
    the eigenvalues that passed the first criterion, makes ranks 1 to k pass."""
    mu, s = control.mean(0), control.std(0, ddof=1)
    above, below = ev > mu + sd * s, ev < mu - sd * s
    n1 = len(ev) if above.all() else int(np.argmin(above))      # leading run above the control
    d = ev[:-1] - ev[1:]
    inside = ~above & ~below
    dd = d[inside[:-1] & inside[1:]]
    if len(dd) < 3:                                              # too few points for an interval
        return 0, n1, (np.nan, np.nan)
    lo, hi = dd.mean() - sd * dd.std(ddof=1), dd.mean() + sd * dd.std(ddof=1)
    k = [i + 1 for i in range(min(n1, len(d))) if d[i] > hi]
    return (max(k) if k else 0), n1, (lo, hi)
E
sed -i '/^def burst_free/,/^    return x$/d' pvc2.py
cat > $TMPDIR/w/ex1.py <<'E'
import sys,time,numpy as np,pickle,collections
sys.path.insert(0,sys.argv[1])
import pvc2 as p
t=time.time()
z=p.open_zip(); runs=p.load_runs(z); print(len(runs),time.time()-t)
mv={}
for e in ['Equalpower_C1','Equalpower_C2','Equalpower_C3','Equalpower_B1','Equalpower_B2','Equalpower_B3']: mv[e]=p.to_contrast(p.load_movie(z,e)[0])
print(time.time()-t)
by=collections.defaultdict(list)
for r in runs:
    if r['movie'] in mv: by[r['cell']].append(r)
import scipy.linalg
for c,rs in by.items():
    cell=p.Cell(c,rs,mv)
    s,n,w=cell.data(); cs=p.second_moment(s,w)
    C=p.second_moment(s,n); cc,st=p.controls(s,n,w,np.random.default_rng(1),50)
    r,pv=cell.repeat_correlation()
    out=[]
    for rd in ('one','continuous'):
        for cut in (.35,.6):
            W=p.Whitening(cs,cut,rd); ev,_=W.eig(C); ce=np.array([W.eig(x)[0] for x in cc])
            k,n1,_=p.n_significant(ev,ce); out.append((k,n1))
            if rd=='continuous':
                sta=W.linear_rf(n@s/n.sum()); cst=np.array([abs(W.linear_rf(x)).max() for x in st]); zz=(abs(sta).max()-cst.mean())/cst.std()
                out.append(round(zz,1))
    # delay check
    dl=[]
    for d in range(-1,4):
        cl=p.Cell(c,rs,mv,d); s2,n2,_=cl.data(); W=p.Whitening(cs,.35,'continuous'); dl.append(round(W.eig(p.second_moment(s2,n2))[0][0],2))
    print(c,cell.ensembles and [e[-2:] for e in cell.ensembles],[len(x) for x in cell.repeats.values()],round(cell.rate,2),'rr %.3f p %.1e'%(r,pv),out,'delay',dl,flush=True)
print(time.time()-t)
E
cd $TMPDIR/w && OPENBLAS_NUM_THREADS=4 v/bin/python ex1.py ~/work/encore-registry/encore-registry/entries/touryan-2005
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ex1.py", line 5, in <module>
    z=p.open_zip(); runs=p.load_runs(z); print(len(runs),time.time()-t)
                         ^^^^^^^^^^^^^^
  File "entries/touryan-2005/pvc2.py", line 65, in load_runs
    movie = log["MovieList"].split()[1].replace(".mv", "").replace("_25hz", "")
            ~~~^^^^^^^^^^^^^
KeyError: 'MovieList'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python - ~/work/encore-registry/encore-registry/entries/touryan-2005 <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pvc2 as p
z=p.open_zip()
n=[n for n in z.namelist() if n.startswith(p.ROOT+'Spike') and n.endswith('.log')]
for x in n:
    L=p.parse_log(z.read(x))
    if 'MovieList' not in L: print(x,len(z.read(x)),list(L.items())[-12:],z.read(x)[-300:])
print(len(n))
E
```

```
crcns-pvc2/2D_noise_natural/Spike_and_Log_Files/030704.A.g01/030704.A.g01bequalpower_C3.log 3437 [] b'ile                       030703.A.g01bsequence_C1.log\r\nRa1File                       030703.A.g01bsequence_C1.ra1        1963912           35991\r\nSpikeFilea0                   030703.A.g01bsequence_C1.sa0        62388             15390\r\n\r\n[Misc]\r\nJournal                       7/3/2003 23:42:6\r\n\r\n\r\n'
crcns-pvc2/2D_noise_natural/Spike_and_Log_Files/030704.A.g01/030704.A.g01cequalpower_C3.log 3438 [] b'le                       030704.A.g01csequence_C1.log\r\nRa1File                       030704.A.g01csequence_C1.ra1        2004340           36538\r\nSpikeFilea0                   030704.A.g01csequence_C1.sa0        63176             15587\r\n\r\n[Misc]\r\nJournal                       7/3/2003 23:59:22\r\n\r\n\r\n'
219
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && E=~/work/encore-registry/encore-registry/entries/touryan-2005; v/bin/python - $E <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pvc2 as p
z=p.open_zip()
for f in 'bcg': print(z.read(p.ROOT+f'Spike_and_Log_Files/030704.A.g01/030704.A.g01{f}equalpower_C3.log').decode('latin1').replace('\0','~')[1900 if f=='g' else 0:])
E
sed -i 's/m = re.match(r"(\[^\\0\]+)\\0+(.\*)", line)/m = re.match(r"([^\\0]+?)(?:\\0+| {3,})(.*)", line)/; s/Names and values are separated by null characters (data description)./Names and values are separated by null characters (data description),\n    in two files by spaces./' $E/pvc2.py; grep -n -A8 'def parse_log' $E/pvc2.py; OPENBLAS_NUM_THREADS=4 v/bin/python ex1.py $E
```

```
[FileInfo]
FileType                      f21lv test log file
FileVersion                   2.0
FileVersionExt                2.1
FileName                      030704.A.g01bequalpower_C3.log
FileCreator                   f21mlv.vi
FileTime                      7/3/2003 23:59:8

[TestInfo]
TestType                      normal
Testname                      A.g01bsequence_C1
RemoteRefreshRate             119.426905
RefreshRate                   119.428771
FrameRateFactor               5
FrameRate                     23.885754

[TunningCurve]
TCMode                        Ori_CRF_Standard
CRFShowType                   bar
OriX                          -5.500000
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && E=~/work/encore-registry/encore-registry/entries/touryan-2005; cat > cache.py <<'E'
import os,sys,time,pickle,collections
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,sys.argv[1]); import pvc2 as p
z=p.open_zip(); runs=p.load_runs(z)
mv={e:p.to_contrast(p.load_movie(z,e)[0]) for e in ['Equalpower_C1','Equalpower_C2','Equalpower_C3','Equalpower_B1','Equalpower_B2','Equalpower_B3']}
by=collections.defaultdict(list)
for r in runs:
    if r['movie'] in mv: by[r['cell']].append(r)
def f(c):
    o={}
    for d in (0,1):
        cell=p.Cell(c,by[c],mv,d); s,n,w=cell.data()
        o[d]=(p.second_moment(s,n),n@s/n.sum())
    cc,st=p.controls(s,n,w,np.random.default_rng(1),50)
    return c,dict(C=o,cs=p.second_moment(s,w),cc=cc,st=st,rate=cell.rate,rr=cell.repeat_correlation(),ens=cell.ensembles,rep=[len(x) for x in cell.repeats.values()],date=cell.date)
if __name__=='__main__':
    t=time.time()
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(f,by))
    pickle.dump(R,open('cache.pkl','wb')); print(time.time()-t)
E
v/bin/python cache.py $E
cat > ex2.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
R=pickle.load(open('cache.pkl','rb'))
np.set_printoptions(precision=3,suppress=True,linewidth=200)
def crit(ev,ce,top=None):
    mu,s=ce.mean(0),ce.std(0,ddof=1); m=len(ev) if top is None else top
    ab=ev>mu+10*s; be=ev<mu-10*s; n1=int(np.argmin(ab)); d=ev[:-1]-ev[1:]
    ins=~ab&~be; g=(ins[:-1]&ins[1:]); g[m-1:]=False; dd=d[g]; 
    if len(dd)<3: return 0,n1,0,len(dd)
    hi=dd.mean()+10*dd.std(ddof=1); k=[i+1 for i in range(n1) if d[i]>hi]; return (max(k) if k else 0),n1,hi,len(dd)
for c,r in R.items():
    if r['date'].year==2003 and r['date'].month==6 and 'B' in r['ens'][0]: continue
    o=[]
    for rd in ('one','continuous'):
        W=p.Whitening(r['cs'],.35,rd); ce=np.array([W.eig(x)[0] for x in r['cc']])
        for d in (1,0):
            ev,_=W.eig(r['C'][d][0])
            if rd=='continuous' and d==1: show=ev[:7],(ce.mean(0)+10*ce.std(0))[:3]
            o.append([crit(ev,ce,t)[:2] for t in (None,50,40)]); 
            if rd=='continuous' and d==1: hh=crit(ev,ce,40)[2],crit(ev,ce,50)[2],crit(ev,ce)[2], crit(ev,ce,40)[3]
    print(c,r['rep'],'%.1f'%r['rate'],'p%.0e'%r['rr'][1],o,*show,'hi',np.round(hh,3))
E
v/bin/python ex2.py $E
```

```
41.61912965774536
031022.A.a02 [3] 4.2 p1e-07 [[(0, 15), (0, 15), (0, 15)], [(0, 0), (0, 0), (0, 0)], [(0, 16), (0, 16), (0, 16)], [(0, 0), (0, 0), (0, 0)]] [1.27  1.24  1.226 1.21  1.198 1.184 1.176] [1.24  1.22  1.196] hi [ 0.044  0.041  0.082 17.   ]
030826.A.a01 [3] 2.1 p3e-57 [[(0, 0), (0, 0), (0, 0)], [(0, 2), (2, 2), (2, 2)], [(0, 0), (0, 0), (0, 0)], [(2, 2), (2, 2), (2, 2)]] [1.338 1.309 1.271 1.247 1.225 1.213 1.197] [1.358 1.304 1.297] hi [ 0.072  0.069  0.071 37.   ]
030701.A.a01 [2] 7.5 p2e-74 [[(2, 13), (2, 13), (2, 13)], [(5, 7), (2, 7), (2, 7)], [(2, 19), (2, 19), (2, 19)], [(2, 7), (2, 7), (2, 7)]] [1.566 1.544 1.342 1.312 1.284 1.263 1.224] [1.231 1.205 1.188] hi [ 0.051  0.051  0.064 14.   ]
030702.A.a02 [5] 12.7 p1e-15 [[(6, 18), (6, 18), (6, 18)], [(6, 12), (2, 12), (2, 12)], [(2, 18), (6, 18), (2, 18)], [(2, 13), (3, 13), (3, 13)]] [1.314 1.291 1.2   1.181 1.161 1.154 1.123] [1.117 1.09  1.084] hi [ 0.031  0.03   0.081 18.   ]
030702.A.a03 [4] 86.8 p0e+00 [[(7, 16), (2, 16), (2, 16)], [(6, 14), (2, 14), (2, 14)], [(0, 16), (2, 16), (2, 16)], [(2, 16), (2, 16), (2, 16)]] [1.158 1.125 1.078 1.066 1.059 1.055 1.05 ] [1.046 1.035 1.035] hi [ 0.017  0.017  0.089 10.   ]
030704.A.g01 [4] 13.9 p7e-10 [[(0, 30), (0, 30), (0, 30)], [(2, 35), (2, 35), (7, 35)], [(0, 34), (0, 34), (0, 34)], [(2, 39), (7, 39), (0, 39)]] [1.236 1.217 1.193 1.171 1.159 1.155 1.141] [1.12  1.101 1.094] hi [0.028 0.029 0.054 5.   ]
030704.A.g02 [5] 11.8 p0e+00 [[(8, 18), (2, 18), (2, 18)], [(15, 15), (15, 15), (15, 15)], [(2, 19), (3, 19), (3, 19)], [(5, 17), (6, 17), (6, 17)]] [1.516 1.409 1.325 1.283 1.25  1.229 1.195] [1.117 1.097 1.093] hi [ 0.037  0.037  0.076 10.   ]
030709.A.b02 [5] 16.9 p5e-19 [[(0, 22), (1, 22), (2, 22)], [(0, 13), (2, 13), (2, 13)], [(0, 22), (2, 22), (2, 22)], [(0, 17), (2, 17), (2, 17)]] [1.217 1.153 1.124 1.12  1.107 1.097 1.089] [1.098 1.077 1.075] hi [ 0.026  0.028  0.089 17.   ]
030709.A.b03 [5] 4.5 p3e-04 [[(0, 3), (2, 3), (2, 3)], [(0, 0), (0
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/touryan-2005; python3 - <<'E'
s=open('pvc2.py').read()
a=s.index('class Cell:'); b=s.index('# --- spike-triggered correlation analysis')
s=s[:a]+'''class Cell:
    """One folder's natural image runs on the given ensembles, as counts per image and repeat."""

    def __init__(self, name, runs, movies, delay=1):
        self.name = name
        self.ensembles = sorted({r["movie"] for r in runs})
        self.date = min(r["time"] for r in runs)
        self.repeats = {e: np.array([counts(r, delay) for r in runs if r["movie"] == e]) for e in self.ensembles}
        self.image_s = runs[0]["image_s"]
        self.movies = movies
        self.n_runs = len(runs)
        self.rate = sum(len(r["spikes"]) for r in runs) / (N_FRAMES * self.image_s * self.n_runs)

    def data(self, keep=None):
        """Images, spikes summed over repeats and number of presentations per image, over all ensembles.
        `keep` is a mask over the 24,000 images of each ensemble."""
        keep = np.ones(N_FRAMES, bool) if keep is None else keep
        s = np.concatenate([self.movies[e][keep] for e in self.ensembles])
        n = np.concatenate([self.repeats[e].sum(0)[keep] for e in self.ensembles])
        w = np.concatenate([np.full(keep.sum(), len(self.repeats[e])) for e in self.ensembles])
        return s, n, w

    def repeat_correlation(self):
        """O4 reading (a): Pearson r of spike counts per image between repeats, averaged over pairs of repeats,
        with a two-sided p-value. For independent repeats the pair correlations are uncorrelated with each
        other and have SD 1/sqrt(images), so the mean over m pairs has SD 1/sqrt(images * m)."""
        rs = [np.corrcoef(x[i], x[j])[0, 1] for x in self.repeats.values()
              for i in range(len(x)) for j in range(i + 1, len(x))]
        if not rs:
            return np.nan, np.nan, 0
        r = float(np.mean(rs))
        return r, float(2 * stats.norm.sf(abs(r) * np.sqrt(N_FRAMES * len(rs)))), len(rs)

    def upper_bound(self, block=None):
        """Upper bound of Figure 6A (Estimation of Upper Bound): r(A, R_M) from r(R_1, R_2), the correlation of
        the averages of two halves of M repeats over all splits. For odd M, pairs of repeats (the claims file's
        reading). None when a half correlation is not positive or the cell has no repeats."""
        rs = []
        for x in self.repeats.values():
            x = x if block is None else x[:, block]
            m = len(x)
            if m < 2:
                continue
            if m % 2:
                rs += [np.corrcoef(x[i], x[j])[0, 1] for i, j in itertools.combinations(range(m), 2)]
            else:
                for h in itertools.combinations(range(m), m // 2):
                    if 0 in h:
                        rest = [i for i in range(m) if i not in h]
                        rs.append(np.corrcoef(x[list(h)].sum(0), x[rest].sum(0))[0, 1])
        r = np.mean(rs) if rs else np.nan
        return float(np.sqrt(2 / (1 + np.sqrt(1 / r**2)))) if r > 0 else np.nan


'''+s[b:]
s=s.replace('import collections\nimport io\nimport re','import io\nimport itertools\nimport re').replace('from scipy import io as sio\nfrom scipy.optimize import curve_fit, least_squares','from scipy import io as sio\nfrom scipy import stats\nfrom scipy.ndimage import map_coordinates\nfrom scipy.optimize import least_squares')
s=s.replace('''    s = mov.astype(float) / 127.5''','''    s = mov.astype(np.float32) / 127.5''')
s=s.replace('''    return (s * n[:, None]).T @ s / n.sum()''','''    return ((s * n[:, None].astype(np.float32)).T @ s).astype(float) / n.sum()''')
a=s.index('def n_significant'); s=s[:a]+'''def n_significant(ev, control, ranks=40, sd=10, low=False):
    """The two criteria of M3. Returns the number passing both and the number passing the first alone.

    First: the eigenvalue is above the mean + 10 SD of the control eigenvalues at its rank.
    Second: the interval is the mean +/- 10 SD of the differences between neighboring eigenvalues, "but only for
    the eigenvalues that did not pass the first criterion (points between the dashed lines in Figure 2A)". When
    the difference between ranks k and k + 1 is beyond it, ranks 1 to k pass.
    `ranks` is how many of the largest eigenvalues the interval is taken over. Figure 2A, which the sentence
    points to, shows "The 40 largest eigenvalues" (legend), so 40 is one reading; None (all of them) is the other.
    `low` applies the same rule from the smallest eigenvalue up (suppressive eigenvectors, Figure 8E)."""
    if low:
        ev, control = -ev[::-1], -control[:, ::-1]
    mu, s = control.mean(0), control.std(0, ddof=1)
    above, below = ev > mu + sd * s, ev < mu - sd * s
    n1 = len(ev) if above.all() else int(np.argmin(above))
    d = ev[:-1] - ev[1:]
    inside = ~above & ~below
    use = inside[:-1] & inside[1:]
    if ranks:
        use[ranks - 1:] = False
    if use.sum() < 3:                    # too few points for an interval: nothing can pass
        return 0, n1
    hi = d[use].mean() + sd * d[use].std(ddof=1)
    k = [i + 1 for i in range(min(n1, len(d))) if d[i] > hi]
    return (max(k) if k else 0), n1


# --- contrast-response functions (M4) ---------------------------------------------------------------------

def power(x, b, g, r0):
    return b * np.abs(x)**g + r0


def fit_power(x, r, weight=None):
    """r(x) = b|x|^g + r0 by least squares, b and r0 free, g from 0.05 to 10 (a numerical bound; hits are
    reported). For a given g the fit is linear, so g is found on a grid and refined."""
    w = np.ones_like(r) if weight is None else weight
    ax = np.abs(x)

    def solve(g):
        a = np.stack([ax**g, np.ones_like(ax)], 1)
        c, *_ = np.linalg.lstsq(a * w[:, None], r * w, rcond=None)
        return ((w * (a @ c - r))**2).sum(), c

    grid = np.geomspace(0.05, 10, 60)
    for _ in range(3):
        err = [solve(g)[0] for g in grid]
        i = int(np.argmin(err))
        best = grid[i]
        grid = np.linspace(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)], 25)
    c = solve(best)[1]
    return c[0], best, c[1]


def contrast_response(x, n, w, image_s, bins="width"):
    """Mean rate at each feature contrast (O5). "width": 15 equal bins from -0.08 to 0.08, as in Figure 3B;
    "number": 15 bins with equal numbers of images. Bins with fewer than 2 images are left out."""
    edges = np.linspace(-0.08, 0.08, 16) if bins == "width" else np.quantile(x, np.linspace(0, 1, 16))
    if bins == "number":
        edges[-1] += 1e-9
    i = np.digitize(x, edges) - 1
    out = []
    for b in range(15):
        m = i == b
        if m.sum() < 2:
            continue
        rate = n[m] / (w[m] * image_s)
        out.append((x[m].mean(), rate.mean(), rate.std(ddof=1) / np.sqrt(m.sum()), m.sum()))
    return np.array(out), float(np.mean((i < 0) | (i > 14)))


class CRF:
    """The fitted contrast-response function, positive and negative contrasts separately (M4). The bin around
    zero belongs to both sides, as in Figure 3B where the two fitted curves meet there."""

    def __init__(self, x, n, w, image_s, bins="width", weighted=False):
        self.points, self.outside = contrast_response(x, n, w, image_s, bins)
        self.fits = {}
        c, r, e = self.points[:, 0], self.points[:, 1], self.points[:, 2]
        middle = np.argmin(np.abs(c))
        for sign in (1, -1):
            m = (np.sign(c) == sign) | (np.arange(len(c)) == middle)
            wt = 1 / np.maximum(e[m], e[e > 0].min()) if weighted else None
            self.fits[sign] = fit_power(c[m], r[m], wt)
        self.max_contrast = float(np.abs(x).max())

    def __call__(self, x):
        return np.where(x >= 0, power(x, *self.fits[1]), power(x, *self.fits[-1]))


# --- derived tuning (M5) ----------------------------------------------------------------------------------

THETA = np.arange(0, 180, 3.0)                       # grating orientations in degrees (a plotting grid)
FREQ = np.geomspace(0.02, 0.5, 49)                   # cycles per pixel, to the Nyquist limit (a plotting grid)
_y, _x = np.mgrid[:12, :12] - 5.5
PHASES = np.arange(16) * 2 * np.pi / 16


def _axis(theta):
    """Unit vector across the bars of a grating of orientation theta (0 = horizontal bars, counterclockwise as
    displayed with y down)."""
    t = np.deg2rad(theta)
    return np.sin(t), np.cos(t)


def grating_projection(v, theta, freq):
    """Complex dot product of eigenvector(s) with a unit-amplitude grating: its real part times exp(i phase) is the
    dot product at that phase."""
    ax, ay = _axis(theta)
    arg = 2 * np.pi * freq * (ax * _x.ravel() + ay * _y.ravel())
    return v @ np.exp(1j * arg)


_P = np.array([[np.exp(2j * np.pi * f * (_axis(t)[0] * _x.ravel() + _axis(t)[1] * _y.ravel())) for f in FREQ]
               for t in THETA])                      # theta, freq, pixel


class Tuning:
    """Derived orientation and spatial frequency tuning of a cell from its first two eigenvectors (M5).
    phase: "mean" averages the response over grating phases, "best" takes the phase with the largest dot
    product. contrast: "rms" is a grating of root-mean-square contrast 0.32, "matched" scales it so that the
    largest feature contrast equals the largest measured one (O6)."""

    def __init__(self, vs, crfs, phase="mean", contrast="rms"):
        self.ori, self.sf, self.f0 = 0.0, 0.0, []
        for v, crf in zip(vs[:2], crfs[:2]):
            a = _P @ v / np.sqrt(N_PIX)              # feature contrast of a unit-amplitude grating (M4 scaling)
            i, j = np.unravel_index(np.argmax(np.abs(a)), a.shape)
            amp = 0.32 * np.sqrt(2) if contrast == "rms" else crf.max_contrast / np.abs(a[i, j])
            self.f0.append(FREQ[j])
            self.ori = self.ori + self._respond(a[:, j] * amp, crf, phase)
            self.sf = self.sf + self._respond(a[i, :] * amp, crf, phase)
        self.pref, self.sigma, self.base, self.height, self.r2 = fit_orientation(THETA, self.ori)
        self.peak_sf = FREQ[int(np.argmax(self.sf))]

    @staticmethod
    def _respond(a, crf, phase):
        if phase == "mean":
            return crf(np.real(a[:, None] * np.exp(1j * PHASES))).mean(1)
        return np.maximum(crf(np.abs(a)), crf(-np.abs(a)))

    @property
    def bandwidth(self):
        """Width at half height above the fitted baseline."""
        return 2 * np.sqrt(2 * np.log(2)) * self.sigma


def wrap(d, period=180):
    return (np.asarray(d) + period / 2) % period - period / 2


def fit_orientation(theta, r):
    """Gaussian on the 180 degree circle with an offset. Returns peak, SD, baseline, height, r squared."""
    lo, hi = r.min(), r.max()
    scale = hi - lo if hi > lo else 1.0
    y = (r - lo) / scale

    def model(p):
        return p[2] + p[3] * np.exp(-wrap(theta - p[0])**2 / (2 * p[1]**2))
    best = None
    for s0 in (10, 25):
        f = least_squares(lambda p: model(p) - y, [theta[np.argmax(r)], s0, 0, 1],
                          bounds=([-360, 2, -2, 0], [540, 90, 1, 5]))
        if best is None or f.cost < best.cost:
            best = f
    p = best.x
    return p[0] % 180, p[1], lo + p[2] * scale, p[3] * scale, 1 - 2 * best.cost / ((y - y.mean())**2).sum()


# --- spatial profiles and Gabor fits (Figure 3A) ------------------------------------------------------------

U = np.arange(-8, 8.01, 0.5)                          # pixels along the axis across the bars


def profile(v, theta, how="sum", center=None):
    """The eigenvector along the axis perpendicular to the preferred orientation (O7): "sum" sums along the
    preferred orientation, "cut" is a cut through `center`. Linear interpolation, zero outside the patch."""
    ax, ay = _axis(theta)
    bx, by = -ay, ax                                 # along the bars
    cx, cy = (0.0, 0.0) if how == "sum" else center
    t = np.arange(-8, 8.01, 0.5) if how == "sum" else np.zeros(1)
    xx = cx + U[:, None] * ax + t[None] * bx
    yy = cy + U[:, None] * ay + t[None] * by
    return map_coordinates(v.reshape(12, 12), [yy + 5.5, xx + 5.5], order=1, cval=0.0).sum(1)


def envelope_center(vs):
    """Center of the envelope: centroid of the summed squares of the eigenvectors, above a quarter of the peak
    after 3 x 3 smoothing (a standard choice)."""
    from scipy.ndimage import uniform_filter
    e = uniform_filter((np.asarray(vs)**2).sum(0).reshape(12, 12), 3)
    e = np.where(e > e.max() / 4, e, 0)
    return (e * _x).sum() / e.sum(), (e * _y).sum() / e.sum()


def gabor(u, a, u0, s, f, ph):
    return a * np.exp(-(u - u0)**2 / (2 * s**2)) * np.cos(2 * np.pi * f * (u - u0) + ph)


_LO, _HI = np.array([0, -7, 0.7, 0.02, -20]), np.array([10, 7, 8, 0.5, 20])


def _start(p):
    f = np.fft.rfftfreq(256, 0.5)
    k = f[np.argmax(np.abs(np.fft.rfft(p, 256))[:129] * (f <= 0.5))]
    e = p**2 / (p**2).sum()
    return np.clip(k, 0.05, 0.45), np.clip((e * U).sum(), -5, 5)


def fit_gabor(p):
    """Gabor fit to one profile by least squares from several starts. Returns a, u0, s, f, phase, r squared."""
    y = p / np.abs(p).max()
    f0, c0 = _start(y)
    best = None
    for s0 in (1.5, 3):
        for ph in (0, np.pi / 2, np.pi, -np.pi / 2):
            r = least_squares(lambda q: gabor(U, *q) - y, [1, c0, s0, f0, ph], bounds=(_LO, _HI))
            if best is None or r.cost < best.cost:
                best = r
    return np.append(best.x, 1 - 2 * best.cost / ((y - y.mean())**2).sum())


def fit_gabor_pair(p1, p2):
    """Both profiles with one center and one width, each with its own amplitude, frequency and phase."""
    y1, y2 = p1 / np.abs(p1).max(), p2 / np.abs(p2).max()
    (f1, c1), (f2, c2) = _start(y1), _start(y2)
    lo = np.array([-7, 0.7, 0, 0.02, -20, 0, 0.02, -20]); hi = np.array([7, 8, 10, 0.5, 20, 10, 0.5, 20])

    def res(q):
        return np.r_[gabor(U, q[2], q[0], q[1], q[3], q[4]) - y1, gabor(U, q[5], q[0], q[1], q[6], q[7]) - y2]
    best = None
    for s0 in (1.5, 3):
        for a in (0, np.pi / 2, np.pi, -np.pi / 2):
            for b in (0, np.pi / 2, np.pi, -np.pi / 2):
                r = least_squares(res, [(c1 + c2) / 2, s0, 1, f1, a, 1, f2, b], bounds=(lo, hi), max_nfev=60)
                if best is None or r.cost < best.cost:
                    best = r
    q = best.x
    return dict(f=(q[3], q[6]), phase=(q[4], q[7]), u0=q[0], s=q[1])


def phase_difference(a, b):
    """Absolute phase difference in degrees, folded to 0 to 180."""
    return float(np.abs(wrap(np.rad2deg(a - b), 360)))


# --- model cells (Figure 8, S1 and S2) ------------------------------------------------------------------------

def model_gabor(theta, freq, ph, sigma=2.0, x0=0.0, y0=0.0):
    """A unit-norm Gabor subunit on the 12 x 12 patch with its mean removed. The paper prints no parameters; the
    orientation, frequency and size used are read from the images of Figure 8A."""
    ax, ay = _axis(theta)
    u = ax * (_x - x0) + ay * (_y - y0)
    g = np.exp(-((_x - x0)**2 + (_y - y0)**2) / (2 * sigma**2)) * np.cos(2 * np.pi * freq * u + ph)
    g = g.ravel() - g.mean()
    return g / np.linalg.norm(g)


def model_rate(s, exc, sup=None, sigma=1.0, p=2.0):
    """R = sum F(k.s) / (sigma + sum F_j(k_j.s)) with F(x) = |x|^p (Figure 8A; energy model when `sup` is None).
    sigma is in units of the mean suppressive drive."""
    e = (np.abs(s @ np.array(exc).T)**p).sum(1)
    if sup is None:
        return e
    d = (np.abs(s @ np.array(sup).T)**p).sum(1)
    return e / (sigma + d / d.mean())
'''
open('pvc2.py','w').write(s)
E
cat > $TMPDIR/w/t1.py <<'E'
import sys,time,numpy as np; sys.path.insert(0,sys.argv[1]); import pvc2 as p
rng=np.random.default_rng(0)
for th in (0,30,75,120):
    a=p.model_gabor(th,.18,0);b=p.model_gabor(th,.18,np.pi/2)
    class C: 
        max_contrast=.08
        def __call__(s,x): return 1000*abs(x)**1.7+2
    t=time.time();T=p.Tuning(np.array([a,b]),[C(),C()]);t1=time.time()-t
    pa,pb=p.profile(a,T.pref),p.profile(b,T.pref); t=time.time(); ga,gb=p.fit_gabor(pa),p.fit_gabor(pb); g2=p.fit_gabor_pair(pa,pb);t2=time.time()-t
    print(th,T.pref.round(1),T.bandwidth.round(1),T.peak_sf.round(3),ga.round(2),gb.round(2),p.phase_difference(*g2['phase']),g2['f'],round(t1,3),round(t2,2))
x=np.linspace(-.08,.08,15);print(p.fit_power(x[x>=0],3000*abs(x[x>=0])**1.65+4))
E
cd $TMPDIR/w; OPENBLAS_NUM_THREADS=1 v/bin/python t1.py ~/work/encore-registry/encore-registry/entries/touryan-2005; date -u
```

```
0 0.0 47.0 0.183 [ 1.12 -0.    2.14  0.18 -0.    0.98] [1.21 0.   2.03 0.17 1.57 0.99] 90.00000003515846 (np.float64(0.17619537541350333), np.float64(0.1746278873136211)) 0.005 0.21
30 30.1 46.0 0.183 [ 1.   -0.    2.15  0.18 -0.    1.  ] [ 1.28 -0.    2.02  0.17  1.57  1.  ] 89.99999999965286 (np.float64(0.17608990551231576), np.float64(0.17281947021345953)) 0.005 0.21
75 74.9 46.1 0.183 [1.   0.   2.16 0.17 6.28 1.  ] [1.28 0.   2.04 0.17 1.57 1.  ] 90.00000000446188 (np.float64(0.1749323776942232), np.float64(0.1729154963370619)) 0.005 0.25
120 120.1 46.0 0.183 [ 1.   -0.    2.15  0.18 -0.    1.  ] [1.28 0.   2.02 0.17 1.57 1.  ] 90.00000000220382 (np.float64(0.1760899055128659), np.float64(0.17281947021439195)) 0.005 0.21
(np.float64(2997.470146500379), np.float64(1.64966294421093), np.float64(3.9979374373713314))
Tue Dec 22 05:38:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/touryan-2005; cat >> pvc2.py <<'E'


# --- everything the notebook needs from one cell's responses, computed once ------------------------------------

NATURAL = ("Equalpower_C1", "Equalpower_C2", "Equalpower_C3")       # one contrast for all images, as in the paper
EARLIER = ("Equalpower_B1", "Equalpower_B2", "Equalpower_B3")       # contrast varies between images
SPECTRA = [(r, c) for r in ("continuous", "one") for c in (0.35, 0.60)] + [("continuous", 1.0)]
BLOCK = 1000                                         # validation frames (Figure 6)
SEED_STEPS = (0, 1000, 2000, 3000, 4000)             # docs/protocol.md: the claim's seed and four more


def spatiotemporal_moment(cell, lags=3):
    """Second moments of the images one, two and three frames before each spike, side by side."""
    num, den, cs, wt = 0, 0, 0, 0
    for e in cell.ensembles:
        s = cell.movies[e]
        x = np.concatenate([s[lags - 1 - k:N_FRAMES - k] for k in range(lags)], 1)
        n = cell.repeats[e].sum(0)[lags - 1:].astype(np.float32)
        num = num + ((x * n[:, None]).T @ x).astype(float)
        den += n.sum()
        m = len(cell.repeats[e])
        cs = cs + m * (x.T @ x).astype(float)
        wt += m * len(x)
    return num / den, cs / wt


def prepare(cell, full=True):
    """Moments, block sums and control spectra of one cell. `full` False leaves out what only the main cells need."""
    s, n, w = cell.data()
    cs = second_moment(s, w)
    out = dict(name=cell.name, cs=cs, c=second_moment(s, n), sta=n @ s / n.sum(), n_spikes=int(n.sum()),
               rate=cell.rate, repeats={e: len(x) for e, x in cell.repeats.items()}, date=cell.date)
    out["repeat_r"], out["repeat_p"], out["pairs"] = cell.repeat_correlation()
    ws = {k: Whitening(cs, k[1], k[0]) for k in SPECTRA}
    out["control"], out["rf_control"], out["low_control"] = [], [], []
    for step in SEED_STEPS if full else SEED_STEPS[:1]:
        cc, _ = controls(s, n, w, np.random.default_rng(seed("fig2e-two-significant-eigenvectors", step)))
        out["control"].append({k: np.array([v.eig(c)[0] for c in cc]) for k, v in ws.items()})
    if not full:
        return out
    for step in SEED_STEPS:
        rng = np.random.default_rng(seed("fig2d-linear-rf-no-structure", step))
        st = np.array([control_counts(out["n_spikes"], w, rng) @ s / out["n_spikes"] for _ in range(50)])
        out["rf_control"].append({k: np.array([np.abs(ws[k].linear_rf(x)).max() for x in st]) for k in SPECTRA})
        cc, _ = controls(s, n, w, np.random.default_rng(seed("fig8e-no-suppressive-eigenvectors", step)))
        out["low_control"].append({k: np.array([v.eig(c)[0] for c in cc]) for k, v in ws.items()})
    # Sums over the 24 blocks of 1000 images (of each ensemble), so that a training set is total minus block.
    k = N_FRAMES // BLOCK
    idx = np.tile(np.arange(N_FRAMES) // BLOCK, len(cell.ensembles))
    out["block"] = [dict(c=second_moment(s[idx == b], n[idx == b]) * n[idx == b].sum(), n=int(n[idx == b].sum()),
                         cs=second_moment(s[idx == b], w[idx == b]) * w[idx == b].sum(), w=int(w[idx == b].sum()),
                         sta=n[idx == b] @ s[idx == b]) for b in range(k)]
    out["w_sum"] = int(w.sum())
    out["st_c"], out["st_cs"] = spatiotemporal_moment(cell)
    return out


def leading_eigenvalues(cell, cutoff=0.35):
    """Mean of the two largest eigenvalues at this cell's delay (continuous reading), for the delay check."""
    s, n, w = cell.data()
    return Whitening(second_moment(s, w), cutoff, "continuous").eig(second_moment(s, n))[0][:2].mean()
E
cat > $TMPDIR/w/prep.py <<'E'
import os,sys,time,pickle,collections
os.environ['OPENBLAS_NUM_THREADS']='1'
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,sys.argv[1]); import pvc2 as p
z=p.open_zip(); runs=p.load_runs(z); mv={e:p.to_contrast(p.load_movie(z,e)[0]) for e in p.NATURAL}
by=collections.defaultdict(list)
for r in runs:
    if r['movie'] in mv: by[r['cell']].append(r)
cells={c:p.Cell(c,rs,mv) for c,rs in by.items()}
def f(c): return p.prepare(cells[c])
t=time.time()
with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: R=dict(zip(cells,ex.map(f,cells)))
print(time.time()-t); pickle.dump(R,open('prep.pkl','wb'))
E
cd $TMPDIR/w; v/bin/python prep.py ~/work/encore-registry/encore-registry/entries/touryan-2005; ls -la prep.pkl
```

```
315.5556221008301
-rw-r--r-- 1 runner runner 610406205 Dec 22 05:43 prep.pkl
Shell cwd was reset to
```

**Agent**

The first full precompute took 5 min 15 s. I'm making the control step cheaper (same random draws, symmetric products, eigenvalues only) and checking that the results stay equal.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/touryan-2005; cp pvc2.py $TMPDIR/w/pvc2_old.py; python3 - <<'E'
s=open('pvc2.py').read()
s=s.replace('''    return ((s * n[:, None].astype(np.float32)).T @ s).astype(float) / n.sum()''','''    m = n > 0
    x = s[m] * np.sqrt(n[m], dtype=np.float32)[:, None]
    c = ssyrk(1.0, x.T, lower=1).astype(float)          # the lower triangle of x'x
    return (c + np.tril(c, -1).T) / n.sum()''')
s=s.replace('from scipy.ndimage import map_coordinates\n','from scipy.linalg.blas import ssyrk\nfrom scipy.ndimage import map_coordinates\n')
s=s.replace('''    def to_pixels(self, vw):''','''    def values(self, c):
        """The eigenvalues of `eig` alone (descending)."""
        return np.linalg.eigvalsh(self.t.T @ c @ self.t)[::-1]

    def to_pixels(self, vw):''')
s=s.replace('{k: np.array([v.eig(c)[0] for c in cc]) for k, v in ws.items()})\n    if not','{k: np.array([v.values(c) for c in cc]) for k, v in ws.items()})\n    if not')
s=s.replace('''out["low_control"].append({k: np.array([v.eig(c)[0] for c in cc]) for k, v in ws.items()})''','''out["low_control"].append({k: np.array([ws[k].values(c) for c in cc]) for k in LOW})''')
s=s.replace('BLOCK = 1000 ','LOW = [("continuous", 1.0), ("continuous", 0.35), ("one", 0.35)]     # Figure 8E: 100% cutoff, 35% as a variant\nBLOCK = 1000 ')
s=s.replace('for x in st]) for k in SPECTRA})','for x in st]) for k in LOW[1:]})')
# control stas only when wanted
s=s.replace('''def controls(s, n, w, rng, n_control=50):
    """Second moments and STAs of 50 random spike trains with the same number of spikes (M3)."""
    cs, stas = [], []
    for _ in range(n_control):
        m = control_counts(int(n.sum()), w, rng)
        cs.append(second_moment(s, m)); stas.append(m @ s / m.sum())
    return np.array(cs), np.array(stas)''','''def controls(s, n, w, rng, n_control=50):
    """Second moments of 50 random spike trains with the same number of spikes (M3)."""
    return np.array([second_moment(s, control_counts(int(n.sum()), w, rng)) for _ in range(n_control)])''')
s=s.replace('cc, _ = controls','cc = controls')
open('pvc2.py','w').write(s)
E
cd $TMPDIR/w; cat > cmp.py <<'E'
import os,sys,time,pickle
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
R=pickle.load(open('prep.pkl','rb')); z=p.open_zip(); runs=p.load_runs(z)
for c in ('030925.A.d04','040624.A.e05'):
    rs=[r for r in runs if r['cell']==c and r['movie'] in p.NATURAL]; mv={e:p.to_contrast(p.load_movie(z,e)[0]) for e in {r['movie'] for r in rs}}
    t=time.time(); o=p.prepare(p.Cell(c,rs,mv)); print(c,time.time()-t)
    print(abs(o['c']-R[c]['c']).max(),max(abs(o['control'][i][k]-R[c]['control'][i][k]).max() for i in range(5) for k in p.SPECTRA),max(abs(o['low_control'][i][k]-R[c]['low_control'][i][k]).max() for i in range(5) for k in p.LOW))
E
v/bin/python cmp.py ~/work/encore-registry/encore-registry/entries/touryan-2005
```

```
030925.A.d04 17.331355333328247
5.8652793802349557e-08 5.004309964640186e-06 7.0721630174297445e-06
040624.A.e05 9.362035274505615
7.434657203764239e-08 1.7712204509029776 2.345367580516341
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=~/work/encore-registry/encore-registry/entries/touryan-2005; v/bin/python - $E <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
R=pickle.load(open('prep.pkl','rb'))
for r in list(R.values())[:40]:
    l=np.linalg.eigvalsh(r['cs'])[::-1]; print(r['name'],l[[0,49,85,100,142]].round(5),l[143]/l[0], r['control'][0][('continuous',1.0)].shape)
E
```

```
031022.A.a02 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] 7.3612864009379434e-09 (50, 144)
030826.A.a01 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] 7.3612864009379434e-09 (50, 144)
030701.A.a01 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] -5.679502801384279e-09 (50, 143)
030702.A.a02 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] -1.3409637579996007e-09 (50, 143)
030702.A.a03 [2.98203e+00 2.98000e-02 1.13900e-02 8.10000e-03 2.86000e-03] -8.883740242124552e-09 (50, 143)
030704.A.g01 [2.91851e+00 2.89400e-02 1.11900e-02 8.20000e-03 2.83000e-03] -3.240627468458421e-09 (50, 143)
030704.A.g02 [2.91851e+00 2.89400e-02 1.11900e-02 8.20000e-03 2.83000e-03] -3.099745257780548e-09 (50, 143)
030709.A.b02 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] -1.3409637579996007e-09 (50, 143)
030709.A.b03 [2.98203e+00 2.98000e-02 1.13900e-02 8.10000e-03 2.86000e-03] -5.666591289699936e-10 (50, 143)
030710.A.d01 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] -5.679502801384279e-09 (50, 143)
030710.A.d03 [2.98203e+00 2.98000e-02 1.13900e-02 8.10000e-03 2.86000e-03] -8.883740242124552e-09 (50, 143)
030715.A.a01 [3.04436e+00 2.89300e-02 1.06800e-02 7.90000e-03 2.55000e-03] -1.3409637579996007e-09 (50, 143)
030716.A.b02 [2.91851e+00 2.89400e-02 1.11900e-02 8.20000e-03 2.83000e-03] -3.240627468458421e-09 (50, 143)
030730.A.c03 [2.96861e+00 2.89300e-02 1.10400e-02 8.08000e-03 2.77000e-03] 5.639972677867567e-09 (50, 144)
030925.A.d04 [2.98119e+00 2.89300e-02 1.09600e-02 8.04000e-03 2.75000e-03] -8.955489057493194e-09 (50, 143)
040402.A.h01 [2.91851e+00 2.89400e-02 1.11900e-02 8.20000e-03 2.83000e-03] -3.240627468458421e-09 (50, 143)
040610.A.g03 [2.96024e+00 2.89300e-02 1.11000e-02 8.10000e-03 2.79000e-03] -4.5548023080363565e-09 (50, 143)
040624.A.e04 [2.94986e+00 2.96600e-02 1.13800e-02 8.09000e-03 2.90000e-03] 1.5816529194450284e-08 (50, 144)
040624.A.e05 [3.00677e+00 2.94700e-02 1.11700e-02 7.9
[... 22 more lines not kept]
```

**Agent**

That comparison exposed a real bug: float rounding let the zero-variance mean component through in about half the cells. I'm raising the variance threshold and recomputing with the faster code.

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=~/work/encore-registry/encore-registry/entries/touryan-2005; sed -i 's/        ok = lam > 1e-9 \* lam\[0\]/        ok = lam > 1e-6 * lam[0]                    # float32 rounding leaves the mean near 1e-8, the rest above 8e-4/' $E/pvc2.py; grep -n 'ok = lam' $E/pvc2.py; v/bin/python prep.py $E
cat > ex3.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
R=pickle.load(open('prep.pkl','rb'))
print({r['control'][0][('continuous',1.0)].shape for r in R.values()})
for a in ('a','b'):
  for rd in ('continuous','one'):
    for cut in (.35,.6):
      for rk in (40,None):
        o=[]
        for si in range(5):
            k=[]
            for r in R.values():
                if r['date']>p.REVISED or r['rate']<1: continue
                if a=='a' and not (r['repeat_p']<.05 and r['repeat_r']>0): continue
                W=p.Whitening(r['cs'],cut,rd); ev=W.values(r['c']); k.append(p.n_significant(ev,r['control'][si][(rd,cut)],rk)[0])
            k=np.array(k); o.append([len(k)]+[(k==i).sum() for i in (0,1,2)]+[(k>2).sum()])
        print(a,rd,cut,rk,o, 'frac2 %.2f'%(o[0][2+1]/max(1,(o[0][0]-o[0][1]))))
print([(r['name'],round(r['repeat_r'],4),'%.2g'%r['repeat_p']) for r in R.values() if not r['repeat_p']<.05])
for rk in (40,None):
  for key in p.LOW:
    print(rk,key,[sum(p.n_significant(p.Whitening(r['cs'],key[1],key[0]).values(r['c']),r['low_control'][si][key],rk,low=True)[j]>0 for r in R.values()) for si in range(5) for j in (0,1)])
E
v/bin/python ex3.py $E
```

```
172:        ok = lam > 1e-6 * lam[0]                    # float32 rounding leaves the mean near 1e-8, the rest above 8e-4
136.65374302864075
{(50, 143)}
a continuous 0.35 40 [[36, np.int64(17), np.int64(3), np.int64(12), np.int64(4)], [36, np.int64(16), np.int64(3), np.int64(12), np.int64(5)], [36, np.int64(17), np.int64(3), np.int64(11), np.int64(5)], [36, np.int64(16), np.int64(3), np.int64(11), np.int64(6)], [36, np.int64(16), np.int64(3), np.int64(13), np.int64(4)]] frac2 0.63
a continuous 0.35 None [[36, np.int64(29), np.int64(1), np.int64(6), np.int64(0)], [36, np.int64(28), np.int64(1), np.int64(7), np.int64(0)], [36, np.int64(29), np.int64(1), np.int64(6), np.int64(0)], [36, np.int64(28), np.int64(1), np.int64(7), np.int64(0)], [36, np.int64(29), np.int64(1), np.int64(6), np.int64(0)]] frac2 0.86
a continuous 0.6 40 [[36, np.int64(24), np.int64(1), np.int64(7), np.int64(4)], [36, np.int64(24), np.int64(2), np.int64(6), np.int64(4)], [36, np.int64(24), np.int64(2), np.int64(7), np.int64(3)], [36, np.int64(24), np.int64(1), np.int64(6), np.int64(5)], [36, np.int64(25), np.int64(1), np.int64(6), np.int64(4)]] frac2 0.58
a continuous 0.6 None [[36, np.int64(26), np.int64(2), np.int64(7), np.int64(1)], [36, np.int64(26), np.int64(2), np.int64(7), np.int64(1)], [36, np.int64(27), np.int64(2), np.int64(6), np.int64(1)], [36, np.int64(26), np.int64(3), np.int64(6), np.int64(1)], [36, np.int64(26), np.int64(2), np.int64(7), np.int64(1)]] frac2 0.70
a one 0.35 40 [[36, np.int64(16), np.int64(5), np.int64(12), np.int64(3)], [36, np.int64(17), np.int64(4), np.int64(13), np.int64(2)], [36, np.int64(17), np.int64(4), np.int64(13), np.int64(2)], [36, np.int64(16), np.int64(5), np.int64(13), np.int64(2)], [36, np.int64(17), np.int64(4), np.int64(13), np.int64(2)]] frac2 0.60
a one 0.35 None [[36, np.int64(26), np.int64(2), np.int64(2), np.int64(6)], [36, np.int64(26), np.int64(2), np.int64(2), np.int64(6)], [36, np.int64(24), np.int64(1), np.int64(3), np.int64(8)], [36, np.
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E' 2>/dev/null
import fitz
d=fitz.open('paper/10.1016-j.neuron.2005.01.029.pdf')
r=d[6].rect; d[6].get_pixmap(dpi=170,clip=fitz.Rect(0,60,r.width*0.72,r.height*0.62)).save('p7.png')
E
cat > ex4.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
R=pickle.load(open('prep.pkl','rb')); key=('continuous',1.0)
for r in R.values():
    ev=p.Whitening(r['cs'],1.0,'continuous').values(r['c'])
    L=[(p.n_significant(ev,r['low_control'][i][key],rk,low=True)) for rk in (40,None) for i in range(5)]
    if any(a[1]>0 for a in L): print(r['name'],r['date'].date(),round(r['rate'],1),L,ev[-4:].round(3),(r['low_control'][0][key].mean(0)-10*r['low_control'][0][key].std(0))[-2:].round(3))
E
v/bin/python ex4.py ~/work/encore-registry/encore-registry/entries/touryan-2005
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p7.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/touryan-2005; cat >> pvc2.py <<'E'


# --- running over cells, and the per-cell analysis -------------------------------------------------------------

_JOBS = {}


def _call(job):
    f, key, arg = job
    return f(_JOBS["cells"][key], *arg) if key is not None else f(*arg)


def run_parallel(jobs, cells=None, workers=4):
    """Run (function, cell name or None, extra arguments) jobs in forked processes that share the loaded images."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    _JOBS["cells"] = cells
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_call, jobs))


class Analysis:
    """The paper's STC on one prepared cell for one reading of O2, one rank window and one cutoff.
    `k` fixes the number of eigenvectors in place of the significance test."""

    def __init__(self, cell, prep, reading="continuous", ranks=40, cutoff=0.35, step=0, k=None):
        self.cell, self.prep, self.name = cell, prep, prep["name"]
        self.w = Whitening(prep["cs"], cutoff, reading)
        self.ev, self.vw = self.w.eig(prep["c"])
        if k is None:
            self.control = prep["control"][step][(reading, cutoff)]
            self.k, self.k1 = n_significant(self.ev, self.control, ranks)
        else:
            self.k = k
        self.v = self.w.to_pixels(self.vw[:, :max(self.k, 1)])

    def crfs(self, bins="width", weighted=False):
        s, n, w = self.cell.data()
        return [CRF(s @ v / np.sqrt(N_PIX), n, w, self.cell.image_s, bins, weighted) for v in self.v[:self.k]]

    def tuning(self, phase="mean", contrast="rms", bins="width"):
        return Tuning(self.v[:self.k], self.crfs(bins)[:2], phase, contrast)


def lobes(p, level=0.2):
    """Whether a profile has a positive and a negative lobe, each at least `level` of the largest value."""
    q = p / np.abs(p).max()
    return bool(q.max() >= level and q.min() <= -level)


def gabor_summary(a, theta, how):
    """Gabor fits of the first two eigenvectors of an analysis along the axis across `theta`, both phase readings."""
    center = envelope_center(a.v[:2])
    ps = [profile(v, theta, how, center) for v in a.v[:2]]
    fits = [fit_gabor(p) for p in ps]
    out = dict(name=a.name, r2=[f[5] for f in fits], f=[f[3] for f in fits], s=[f[2] for f in fits], profiles=ps,
               fits=fits)
    if len(ps) == 2:
        pair = fit_gabor_pair(*ps)
        out["shared"] = phase_difference(*pair["phase"])
        mid = np.mean([f[1] for f in fits])
        out["separate"] = phase_difference(*[f[4] + 2 * np.pi * f[3] * (mid - f[1]) for f in fits])
    return out


def validate(cell, prep, k, reading="continuous", cutoff=0.35):
    """Figure 6: for each block of 1000 images, eigenvectors, contrast-response functions and linear RF from the
    other 23,000, and correlations of their predictions with the response averaged over repeats on the block.
    `k` (at most 2) eigenvectors are used, the number found significant on all images."""
    s, n, w = cell.data()
    idx = np.tile(np.arange(N_FRAMES) // BLOCK, len(cell.ensembles))
    rate = n / w
    rows = []
    for b, blk in enumerate(prep["block"]):
        nn = prep["n_spikes"] - blk["n"]
        ww = prep["w_sum"] - blk["w"]
        c = (prep["c"] * prep["n_spikes"] - blk["c"]) / nn
        cs = (prep["cs"] * prep["w_sum"] - blk["cs"]) / ww
        wh = Whitening(cs, cutoff, reading)
        v = wh.to_pixels(wh.eig(c)[1][:, :k])
        rf = wh.linear_rf((prep["sta"] * prep["n_spikes"] - blk["sta"]) / nn)
        rf /= np.linalg.norm(rf)
        test = idx == b
        x = s @ np.vstack([v, rf]).T / np.sqrt(N_PIX)
        pred = [CRF(x[~test, i], n[~test], w[~test], cell.image_s)(x[test, i]) for i in range(k + 1)]
        rows.append((np.corrcoef(np.sum(pred[:k], 0), rate[test])[0, 1],
                     np.corrcoef(x[test, k], rate[test])[0, 1],
                     np.corrcoef(pred[k], rate[test])[0, 1], cell.upper_bound(slice(b * BLOCK, (b + 1) * BLOCK))))
    return np.array(rows)


def spatiotemporal_match(a):
    """The STC on three frames together: |correlation| of each spatial eigenvector with the best matching profile at
    the 41.8 ms frame among the same number of leading spatiotemporal eigenvectors."""
    n = N_PIX
    cs, c = a.prep["st_cs"], a.prep["st_c"]
    t = np.zeros((3 * n, 3 * a.w.t.shape[1]))
    m = a.w.t.shape[1]
    for i in range(3):                                # each frame whitened as in the spatial analysis
        t[i * n:(i + 1) * n, i * m:(i + 1) * m] = a.w.t
    ev, vw = np.linalg.eigh(t.T @ c @ t)
    v = (t @ vw[:, ::-1][:, :a.k]).T
    first = v[:, :n]                                  # the frame one before the spike
    share = (first**2).sum(1) / (v**2).sum(1)
    first = first / np.linalg.norm(first, axis=1, keepdims=True)
    r = np.abs(a.v[:a.k] @ first.T)
    q, _ = np.linalg.qr(first.T)
    return r.max(1), np.linalg.norm(a.v[:a.k] @ q, axis=1), share


def simulate(images, seed_value, rate, repeats, exc, sup=None, sigma=1.0, p=2.0, conditions=(("continuous", 1.0),),
             ranks=40, image_s=5 / 119.427):
    """Poisson spikes of a model cell to one natural ensemble shown `repeats` times, and the STC on them.
    For each condition: eigenvalues, control mean and SD, counts at both ends, and the eigenvectors at both ends."""
    rng = np.random.default_rng(seed_value)
    s = images
    r = model_rate(s, exc, sup, sigma, p)
    n = rng.poisson(repeats * rate * image_s * r / r.mean())
    w = np.full(len(s), repeats)
    cs, c, cc = second_moment(s, w), second_moment(s, n), controls(s, n, w, rng)
    out = {}
    for cond in conditions:
        wh = Whitening(cs, cond[1], cond[0])
        ev, vw = wh.eig(c)
        ctl = np.array([wh.values(x) for x in cc])
        high = {q: n_significant(ev, ctl, q) for q in (ranks, None)}
        low = {q: n_significant(ev, ctl, q, low=True) for q in (ranks, None)}
        out[cond] = dict(ev=ev, mean=ctl.mean(0), sd=ctl.std(0, ddof=1), high=high, low=low,
                         top=wh.to_pixels(vw[:, :12]), bottom=wh.to_pixels(vw[:, ::-1][:, :4]))
    return out


def projection(target, vs):
    """Length of a unit vector's projection on the span of the rows of vs (0 when there are none)."""
    if len(vs) == 0:
        return 0.0
    q, _ = np.linalg.qr(np.asarray(vs).T)
    return float(np.linalg.norm(q.T @ target))
E
cat > $TMPDIR/w/ex5.py <<'E'
import os,sys,pickle,time,collections
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
from scipy import stats
R=pickle.load(open('prep.pkl','rb')); z=p.open_zip(); runs=p.load_runs(z); mv={e:p.to_contrast(p.load_movie(z,e)[0]) for e in p.NATURAL}
by=collections.defaultdict(list)
for r in runs:
    if r['movie'] in mv: by[r['cell']].append(r)
cells={c:p.Cell(c,rs,mv) for c,rs in by.items()}
sel=[c for c in R if R[c]['date']<p.REVISED and R[c]['rate']>=1 and R[c]['repeat_p']<.05 and R[c]['repeat_r']>0]
np.set_printoptions(precision=2,suppress=True,linewidth=180)
def go(c,rd):
    a=p.Analysis(cells[c],R[c],rd)
    if a.k==0: return None
    o=dict(name=c,k=a.k)
    for bins in ('width','number'):
        cr=a.crfs(bins); o['g_'+bins]=[cr[i].fits[s][1] for i in range(a.k) for s in (1,-1)]; o['b_'+bins]=[cr[i].fits[s][0] for i in range(a.k) for s in (1,-1)]; o['out']=max(x.outside for x in cr)
    T={}
    for ph in ('mean','best'):
        for co in ('rms','matched'):
            t=a.tuning(ph,co); T[ph,co]=(t.pref,t.bandwidth,t.peak_sf,t.r2)
    o['T']=T; o['G']={h:p.gabor_summary(a,T['mean','rms'][0],h) for h in ('sum','cut')}
    o['V']=p.validate(cells[c],R[c],min(a.k,2),rd); o['ub']=cells[c].upper_bound(); o['st']=p.spatiotemporal_match(a)
    o['cut']={}
    for cu in (.6,.4,.2):
        b=p.Analysis(cells[c],R[c],rd,cutoff=cu,k=min(a.k,2)); q=[]
        for ph in ('mean','best'):
            for co in ('rms','matched'):
                t=b.tuning(ph,co); q.append((t.pref,t.peak_sf))
        o['cut'][cu]=q,[(np.mean(g['s']),np.mean([.5/f for f in g['f']])) for g in [p.gabor_summary(b,q[0][0],h) for h in ('sum','cut')]]
    return o
t=time.time()
for rd in ('continuous','one'):
    res=[x for x in p.run_parallel([(go,None,(c,rd)) for c in sel]) if x]
    pickle.dump(res,open(f'ds_{rd}.pkl','wb'))
    print('=====',rd,len(res),time.time()-t)
    for o in res:
        print(o['name'],o['k'],'g',np.array(o['g_width']),'b+',[int(b>0) for b in o['b_width']],[int(b>0) for b in o['b_number']],'out %.2f'%o['out'],'T',[tuple(np.round(x[:3],2)) for x in o['T'].values()],'r2 %.2f'%o['T']['mean','rms'][3])
        for h in ('sum','cut'):
            G=o['G'][h]; print('    ',h,'r2',np.round(G['r2'],2),'f',np.round(G['f'],3),'ph',np.round([G.get('shared',np.nan),G.get('separate',np.nan)],0),end='')
        print('\n     V last',o['V'][-1],'first',o['V'][0],'mean',o['V'].mean(0),'ub',round(o['ub'],2),'st',o['st'][0],o['st'][2])
        print('     cut',{c:(np.round(q[0][0],2),np.round(q[1],2).tolist()) for c,q in o['cut'].items()})
E
cd $TMPDIR/w; v/bin/python ex5.py ~/work/encore-registry/encore-registry/entries/touryan-2005; date -u
```

```
===== continuous 19 27.811084508895874
030701.A.a01 2 g [1.7  1.93 3.27 2.11] b+ [1, 1, 1, 1] [1, 1, 1, 1] out 0.00 T [(np.float64(148.87), np.float64(30.85), np.float64(0.16)), (np.float64(148.47), np.float64(31.47), np.float64(0.16)), (np.float64(149.18), np.float64(29.11), np.float64(0.16)), (np.float64(148.75), np.float64(29.79), np.float64(0.16))] r2 1.00
     sum r2 [0.96 0.99] f [0.17 0.16] ph [85. 85.]     cut r2 [0.91 0.95] f [0.17 0.15] ph [93. 93.]
     V last [ 0.1  -0.03 -0.03  0.51] first [0.21 0.04 0.07 0.48] mean [0.15 0.03 0.04 0.43] ub 0.46 st [0.9  0.86] [0.42 0.49]
     cut {0.6: (array([148.43,   0.17]), [[2.2, 2.88], [2.08, 2.89]]), 0.4: (array([148.37,   0.16]), [[2.43, 3.04], [2.59, 3.13]]), 0.2: (array([147.31,   0.16]), [[2.66, 3.19], [2.83, 3.2]])}
030702.A.a02 2 g [1.52 1.73 0.93 0.74] b+ [1, 1, 1, 1] [1, 1, 1, 1] out 0.00 T [(np.float64(155.06), np.float64(26.33), np.float64(0.21)), (np.float64(155.0), np.float64(26.57), np.float64(0.21)), (np.float64(155.17), np.float64(25.18), np.float64(0.21)), (np.float64(155.12), np.float64(25.35), np.float64(0.21))] r2 1.00
     sum r2 [0.99 0.99] f [0.2  0.19] ph [90. 89.]     cut r2 [0.97 0.95] f [0.21 0.2 ] ph [91. 90.]
     V last [ 0.19 -0.03 -0.02  0.4 ] first [ 0.16 -0.    0.01  0.29] mean [0.17 0.01 0.01 0.31] ub 0.34 st [0.96 0.96] [0.6  0.67]
     cut {0.6: (array([154.94,   0.21]), [[1.95, 2.42], [1.92, 2.05]]), 0.4: (array([155.35,   0.21]), [[2.13, 2.49], [2.12, 2.37]]), 0.2: (array([155.41,   0.2 ]), [[2.6, 2.75], [2.82, 2.72]])}
030702.A.a03 2 g [1.15 1.93 0.79 4.49] b+ [1, 1, 1, 1] [1, 1, 1, 1] out 0.00 T [(np.float64(135.48), np.float64(24.92), np.float64(0.18)), (np.float64(136.01), np.float64(29.03), np.float64(0.18)), (np.float64(135.25), np.float64(22.47), np.float64(0.18)), (np.float64(135.42), np.float64(23.29), np.float64(0.18))] r2 1.00
     sum r2 [0.99 1.  ] f [0.16 0.18] ph [85. 85.]     cut r2 [0.98 0.99] f [0.17 0.18] ph [92. 92.]
     V last [0.29 0.18 0.18 0.88] firs
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/touryan-2005; cat >> pvc2.py <<'E'


O6 = [(ph, co) for ph in ("mean", "best") for co in ("rms", "matched")]       # grating phase and contrast
O7 = ("sum", "cut")                                                           # spatial profile


def _cutoff_series(cell, prep, reading, k):
    """The first k (at most 2) eigenvectors at the cutoffs of Figure 5: preferred orientation and peak spatial
    frequency under O6, and Gabor widths under O7."""
    out = {}
    for cut in (0.60, 0.40, 0.20):
        a = Analysis(cell, prep, reading, cutoff=cut, k=k)
        crf = a.crfs()
        t = {o: Tuning(a.v, crf, *o) for o in O6}
        g = {h: gabor_summary(a, t[O6[0]].pref, h) for h in O7}
        out[cut] = dict(v=a.v, pref={o: x.pref for o, x in t.items()}, peak={o: x.peak_sf for o, x in t.items()},
                        ori=t[O6[0]].ori, sf=t[O6[0]].sf,
                        half={h: float(np.mean(0.5 / np.array(x["f"]))) for h, x in g.items()},
                        sigma={h: float(np.mean(x["s"])) for h, x in g.items()})
    return out


def measure(cell, reading, k):
    """Everything the claims need from one cell with its first k eigenvectors at the 35% cutoff."""
    prep = _JOBS["prep"][cell.name]
    a = Analysis(cell, prep, reading, k=k)
    out = dict(name=cell.name, k=k, v=a.v, ev=a.ev)
    crf = {b: a.crfs(b) for b in ("width", "number", )}
    crf["weighted"] = a.crfs("width", weighted=True)
    out["fits"] = {b: np.array([[c.fits[s] for s in (1, -1)] for c in x]) for b, x in crf.items()}
    out["points"] = [c.points for c in crf["width"]]
    out["outside"] = [c.outside for c in crf["width"]]
    t = {o: Tuning(a.v, crf["width"], *o) for o in O6}
    out.update(pref={o: x.pref for o, x in t.items()}, bandwidth={o: x.bandwidth for o, x in t.items()},
               fit_r2=min(x.r2 for x in t.values()))
    out["gabor"] = {h: gabor_summary(a, t[O6[0]].pref, h) for h in O7}
    out["lobes"] = {h: all(lobes(p) for p in out["gabor"][h]["profiles"]) for h in O7}
    out["validation"] = validate(cell, prep, min(k, 2), reading)
    out["upper"] = cell.upper_bound()
    out["st"] = spatiotemporal_match(a)
    out["cutoffs"] = _cutoff_series(cell, prep, reading, min(k, 2))
    return out


def measure_all(combos, cells, prep):
    """measure() for each (cell, reading, k)."""
    _JOBS["prep"] = prep
    return dict(zip(combos, run_parallel([(measure, c, (r, k)) for c, r, k in combos], cells)))
E
cat > $TMPDIR/w/build.py <<'PYEOF'
"""Builds the notebook from cells written here. Usage: build.py out.ipynb"""
import sys, nbformat as nbf
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n')); 
    if tags: c.metadata['tags']=list(tags)
    C.append(c)
exec(open(sys.argv[2]).read())
nb=nbf.v4.new_notebook(cells=C); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}}
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,sys.argv[1])
open(sys.argv[3],'w').write('\n\n'.join(f"print('##### cell {i} {c.metadata.get('tags','')}',flush=True)\n"+c.source for i,c in enumerate(C) if c.cell_type=='code'))
PYEOF
cat > $TMPDIR/w/cells.py <<'PYEOF'
code('''
import collections
import os
import time
import warnings

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"      # many small fits: one linear-algebra thread per process

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import pvc2

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
warnings.filterwarnings("ignore", category=RuntimeWarning)

started = time.time()
archive = pvc2.open_zip()
print("checksums.md5 of", pvc2.DATASET_ID, "(" + pvc2.DATASET_VERSION + "):")
print(pvc2.fsspec.open(pvc2.BASE + "checksums.md5").open().read().decode())
runs = pvc2.load_runs(archive)
movies, notes = {}, {}
raw_stats = []
for e in pvc2.NATURAL + pvc2.EARLIER:
    mov, notes[e] = pvc2.load_movie(archive, e)
    f = mov.astype(np.float32)
    rms = f.std(1) / 127.5
    raw_stats.append(dict(stimulus=e, images=len(mov), min=mov.min(), max=mov.max(), mean_level=f.mean(),
                          rms_mean=rms.mean(), rms_sd=rms.std(), rms_min=rms.min(), rms_max=rms.max()))
    movies[e] = pvc2.to_contrast(mov)
print(f"{len(runs)} runs and {len(movies)} natural image stimuli loaded in {time.time() - started:.0f} s")
''')
md("## Data check")
code('''
table = pd.DataFrame([dict(cell=r["cell"], file=r["file"], movie=r["movie"], date=r["time"].date(), spikes=len(r["spikes"]),
                           last_spike_s=r["spikes"].max(), image_ms=1000 * r["image_s"],
                           short_isi=np.mean(np.diff(r["spikes"]) < 0.001)) for r in runs])
table["kind"] = table.movie.str.replace(r"_.*", "", regex=True)
print("Runs by stimulus kind:"); print(table.kind.value_counts().to_string())
print("\\nCells (folders):", table.cell.nunique(), "; recording dates", table.date.min(), "to", table.date.max())
print("Cells by stimulus kinds shown:")
print(table.groupby("cell").kind.agg(lambda k: ", ".join(sorted(set(k)))).value_counts().to_string())
print("\\nImage duration (ms), from the logs:", sorted(table.image_ms.round(4).unique()), "; paper: 41.8 ms")
full = table[~table.movie.str.contains("Rep")]
print(f"24,000 images last {24000 * full.image_ms.min() / 1000:.2f} s; last spike of each full run: "
      f"{full.last_spike_s.min():.2f} to {full.last_spike_s.max():.2f} s")
print(f"Spike intervals below 1 ms, fraction per run: median {table.short_isi.median():.4f}, max {table.short_isi.max():.4f}")
print("Spike times sorted in every run:", all((np.diff(r["spikes"]) >= 0).all() for r in runs))
print("\\nNatural image stimuli (levels 0 to 255; rms contrast in units of -1 to 1):")
print(pd.DataFrame(raw_stats).round(4).to_string(index=False))
for e in notes:
    print(" ", e, ":", notes[e])
''', "sanity")
md('''
The three `Equalpower_C` stimuli match the paper's ensemble: 24,000 patches of 12 x 12 pixels, three ensembles, one
contrast for every image (0.314 with levels scaled to -1 to 1; the paper prints 0.32, which is 40 grey levels over 125).
In the `Equalpower_B` stimuli the contrast varies between images, so cells shown only those are kept out of the main
sample and shown as a variant. Spike times end just before the 24,000 images do in every full run, so the image
duration from the logs fits. The next cell tests the clock.
''')
code('''
by_cell = collections.defaultdict(list)
for r in runs:
    by_cell[r["cell"]].append(r)


def natural_runs(c, kinds):
    return [r for r in by_cell[c] if r["movie"] in kinds]


cells = {c: pvc2.Cell(c, natural_runs(c, pvc2.NATURAL), movies) for c in sorted(by_cell) if natural_runs(c, pvc2.NATURAL)}
early = {c: pvc2.Cell(c, natural_runs(c, pvc2.EARLIER), movies) for c in sorted(by_cell)
         if natural_runs(c, pvc2.EARLIER) and c not in cells}
print(len(cells), "cells with Equalpower_C runs,", len(early), "with Equalpower_B runs only:", list(early))
info = []
for c in cells.values():
    r, p, pairs = c.repeat_correlation()
    info.append(dict(cell=c.name, date=c.date.date(), ensembles=" ".join(e[-2:] for e in c.ensembles),
                     repeats=" ".join(str(len(x)) for x in c.repeats.values()), rate=c.rate, repeat_r=r, repeat_p=p, pairs=pairs))
info = pd.DataFrame(info).set_index("cell")
info["in_time"] = [c.date < pvc2.REVISED for c in cells.values()]
info["rate_ok"] = info.rate >= 1
info["repeat_ok"] = (info.repeat_p < 0.05) & (info.repeat_r > 0)
print(info.round(4).to_string())
print("\\nRepeats of one ensemble, over cells and ensembles:",
      collections.Counter(len(x) for c in cells.values() for x in c.repeats.values()), "; paper: two to four")
print("Recorded after the paper was revised (November 23, 2004):", list(info.index[~info.in_time]))
print("Mean rate below 1 spike/s:", list(info.index[~info.rate_ok]))
print("Repeats not significantly correlated (p >= 0.05) or no repeat:", list(info.index[~info.repeat_ok]))
base = info[info.in_time & info.rate_ok]
print(f"\\nSelection: {len(base)} cells in time and at 1 spike/s or more; {base.repeat_ok.sum()} of them with correlated repeats")
''', "sanity")
code('''
# Does the spike clock share the images' clock? The two largest eigenvalues of the spike-triggered analysis should
# rise at the delay of a visual response and stay flat at delays where the image cannot have caused the spike.
delays = [-1, 0, 1, 2, 3]


def leading(cell, delay):
    return pvc2.leading_eigenvalues(pvc2.Cell(cell.name, natural_runs(cell.name, pvc2.NATURAL), movies, delay))


jobs = [(leading, c, (d,)) for c in base.index for d in delays]
lead = pd.DataFrame(np.reshape(pvc2.run_parallel(jobs, cells), (len(base), len(delays))), index=base.index, columns=delays)
print("Mean of the two largest eigenvalues by delay (images before the spike):")
print(lead.round(3).to_string())
print("\\nMedian over cells:", lead.median().round(3).to_dict())
best = lead.idxmax(axis=1)
print("Delay with the largest value:", best.value_counts().sort_index().to_dict())
gain = lead[1] - lead[[-1, 3]].max(axis=1)
print("Delay 1 above both reference delays (-1 and 3):", int((gain > 0).sum()), "of", len(base), "cells; not in:",
      list(base.index[gain <= 0]))
''', "sanity")
md('''
Delay 1, the paper's 41.8 ms, gives the largest value in most cells, and the values at -1 (an image shown after the spike)
and 3 are flat, so spikes and images share a clock in the cells that respond. A cell without a rise at any delay does not
show its clock; none of those ends up with a significant eigenvector in the main analysis unless the table says so.
''')
md('''
### Problems in the files

Each cell below shows one problem with the deposit.
''')
code('''
names = [n for n in archive.namelist() if not n.endswith("/")]
two_d = {n.split("/")[3] for n in names if "/2D_noise_natural/Spike_and_Log_Files/" in n}
one_d = {n.split("/")[3] for n in names if "/1D_white_noise/Spike_and_Log_Files/" in n}
tune = [n for n in names if "tune" in n.split("/")[-1]]
print("2D cells:", len(two_d), "; 1D cells:", len(one_d), "; cells in both:", len(two_d & one_d))
print("Tuning files (*tune*):", len(tune), ", of 2D cells:", sum("2D_noise" in n for n in tune))
print("Kinds of 2D run:", sorted({r["movie"].split("_")[0] for r in runs}))
''', "finding-no-grating-tuning")
code('''
shown = collections.Counter(r["movie"] for r in runs)
print("Stimuli named in the 2D logs, with runs:", dict(sorted(shown.items())))
for n in names:
    if "/2D_noise_natural/Stimulus_Files/" in n and n.endswith(".mat"):
        m = pvc2.sio.loadmat(pvc2.io.BytesIO(archive.read(n)), variable_names=["other_notes"])["other_notes"][0]
        print(f"  {n.split('/')[-1]:30s} runs {shown.get(n.split('/')[-1].replace('_25hz.mat', ''), 0):3d}  {m}")
''', "finding-no-contrast-matched-random")
code('''
stimuli = {n.split("/")[-1] for n in names if "/2D_noise_natural/Stimulus_Files/" in n}
for r in runs:
    if not any(s.startswith(r["movie"] + "_25hz") or s.startswith(r["movie"] + ".") for s in stimuli):
        print(r["file"], "log names", r["log"]["MovieList"], "; no such stimulus file; last spike at", r["spikes"].max(), "s")
''', "finding-rep1-stimulus-missing")
code('''
words = ("simple", "complex", "cat", "age", "sex", "weight", "unit", "quality")
fields = sorted({k for r in runs for k in r["log"]})
print("Fields of the 2D logs that could give the animal, the cell class or the isolation:",
      [f for f in fields if any(w in f.lower().split() for w in words)])
print("Log fields:", fields)
''', "finding-no-cell-class")
code('''
for r in runs:
    if r["cell"][:9] != r["file"][:9] or r["log"]["LogFile"] != r["file"].replace(".sa0", ".log"):
        print("folder", r["cell"], "| file", r["file"], "| LogFile field", r["log"]["LogFile"], "| stimulus", r["log"]["MovieList"])
''', "finding-names-disagree")
code('''
# The same recording twice? Correlate spikes per image between runs of different cells on the same stimulus.
rows = []
for e in sorted({r["movie"] for r in runs if "Rep" not in r["movie"]}):
    rr = [r for r in runs if r["movie"] == e]
    m = np.corrcoef([pvc2.counts(r, 0) for r in rr])
    for i in range(len(rr)):
        for j in range(i):
            rows.append(dict(a=rr[j]["file"], b=rr[i]["file"], same_cell=rr[i]["cell"] == rr[j]["cell"], r=m[i, j]))
pairs = pd.DataFrame(rows)
print("Highest correlations between runs of different cells:")
print(pairs[~pairs.same_cell].nlargest(5, "r").round(3).to_string(index=False))
print("Highest between runs of the same cell:", pairs[pairs.same_cell].r.max().round(3),
      "; a run deposited twice would give 1")
''', "sanity")
md('''
No run is deposited twice.
''')
md('''
## The spike-triggered analysis

Moments and control spectra are computed once per cell, for the claim seed of `fig2e-two-significant-eigenvectors` and four
more, and reused below. The readings that change which eigenvectors are significant are:

- **O2**, the components beyond the cutoff: `continuous` keeps the scale at the cutoff, `one` leaves them in the units of
  the images. Figure 5A shows the power falling smoothly from the edge of the normalized range, which is what `continuous`
  gives, so it is the main reading.
- **The interval of the second criterion.** The paper takes the mean and SD of the neighbor differences "only for the
  eigenvalues that did not pass the first criterion (points between the dashed lines in Figure 2A)". Figure 2A shows "The 40
  largest eigenvalues", and Figure 8 the 40 largest and the 40 smallest. Reading `40` uses those; reading `all` uses all 143.
  The claims file does not name this choice. It was noticed only after a first run with all ranks, in which few cells had
  any significant eigenvector, so it was not made blind to the result. It is an assumption, and both readings are shown.
- **O4**, whether cells without correlated repeats are removed (`repeats`), as the paper says it did, or kept (`all cells`).
''')
code('''
t0 = time.time()
others = {**early, **{c: cells[c] for c in info.index[~info.in_time]}}
prep = dict(zip(base.index, pvc2.run_parallel([(pvc2.prepare, c, ()) for c in base.index], cells)))
extra = dict(zip(others, pvc2.run_parallel([(pvc2.prepare, c, (False,)) for c in others], others)))
print(f"prepared {len(prep)} cells and {len(extra)} variant cells in {time.time() - t0:.0f} s")

READINGS = [(o2, ranks) for ranks in (40, None) for o2 in ("continuous", "one")]
MAIN = ("continuous", 40)
keep = {"repeats": list(base.index[base.repeat_ok]), "all cells": list(base.index)}
STEPS = range(len(pvc2.SEED_STEPS))


def count(p, reading, step=0, cutoff=0.35):
    """Significant eigenvectors by both criteria, and by the first alone."""
    ev = pvc2.Whitening(p["cs"], cutoff, reading[0]).values(p["c"])
    return pvc2.n_significant(ev, p["control"][step][(reading[0], cutoff)], reading[1])


K = {(c, rd, step): count(prep[c], rd, step) for c in prep for rd in READINGS for step in STEPS}


def with_vectors(reading=MAIN, o4="repeats", step=0):
    """The cells of a selection with at least one significant eigenvector, with their number."""
    return {c: K[c, reading, step][0] for c in keep[o4] if K[c, reading, step][0] > 0}


def label(reading, o4):
    return f"O2 {reading[0]:10s} | interval {str(reading[1] or 'all'):3s} | {o4}"
''')
md('''
### fig2e-two-significant-eigenvectors

> Most complex cells (18 of 25) have two significant eigenvectors in the spike-triggered correlation analysis of their responses to natural images.

Reproduced when the fraction of cells with exactly two, among cells with at least one, is 0.72 +/- 0.072; partially reproduced
when two is the most common number and holds for more than half of the cells.
''')
code('''
def distribution(ks):
    ks = np.array(list(ks))
    n = (ks > 0).sum()
    return dict(cells=len(ks), none=int((ks == 0).sum()), with_any=int(n), one=int((ks == 1).sum()), two=int((ks == 2).sum()),
                more=int((ks > 2).sum()), frac_one=(ks == 1).sum() / n, frac_two=(ks == 2).sum() / n, frac_more=(ks > 2).sum() / n)


rows = []
for rd in READINGS:
    for o4 in keep:
        rows.append(dict(reading=label(rd, o4), **distribution(K[c, rd, 0][0] for c in keep[o4])))
print("35% cutoff, the claim's seed (paper: 25 cells, 4 with one, 18 with two, 3 with more):")
print(pd.DataFrame(rows).round(3).to_string(index=False))

print("\\nMain reading under five seeds:")
seeds = pd.DataFrame([dict(seed_step=s, **distribution(K[c, MAIN, i][0] for c in keep["repeats"]))
                      for i, s in enumerate(pvc2.SEED_STEPS)])
print(seeds.round(3).to_string(index=False))

print("\\nVariants (main reading of O2 and of the interval):")
var = [dict(variant="60% cutoff", **distribution(count(prep[c], MAIN, 0, 0.60)[0] for c in keep["repeats"]))]
var.append(dict(variant="60% cutoff, all ranks", **distribution(count(prep[c], ("continuous", None), 0, 0.60)[0] for c in keep["repeats"])))
rf = {c: pvc2.Whitening(prep[c]["cs"], 0.35, "continuous").linear_rf(prep[c]["sta"]) for c in prep}
rf_ctl = {c: prep[c]["rf_control"][0][("continuous", 0.35)] for c in prep}
no_rf = [c for c in keep["repeats"] if np.abs(rf[c]).max() <= rf_ctl[c].mean() + 10 * rf_ctl[c].std(ddof=1)]
var.append(dict(variant="without cells whose linear RF is beyond control", **distribution(K[c, MAIN, 0][0] for c in no_rf)))
var.append(dict(variant="with Equalpower_B and 2005 cells added",
                **distribution([K[c, MAIN, 0][0] for c in base.index] + [count(p, MAIN)[0] for p in extra.values()])))
print(pd.DataFrame(var).round(3).to_string(index=False))

print("\\nPer cell, main reading: number by both criteria, number by the first alone, and number under the five seeds")
per = pd.DataFrame([dict(cell=c, date=base.date[c], rate=base.rate[c], repeat_r=base.repeat_r[c], correlated=base.repeat_ok[c],
                         both=K[c, MAIN, 0][0], first_only=K[c, MAIN, 0][1], seeds=[K[c, MAIN, i][0] for i in STEPS],
                         interval_all=K[c, ("continuous", None), 0][0], o2_one=K[c, ("one", 40), 0][0]) for c in base.index])
print(per.round(3).to_string(index=False))

fig, ax = plt.subplots(1, 3, figsize=(13, 3.4))
example = "030715.A.a01"
a = pvc2.Analysis(cells[example], prep[example])
rank = np.arange(1, 41)
mu, sd = a.control.mean(0)[:40], a.control.std(0, ddof=1)[:40]
ax[0].plot(rank, a.ev[:40], "ko", ms=3); ax[0].plot(rank, mu + 10 * sd, "k--", rank, mu - 10 * sd, "k--", lw=0.8)
ax[0].set(title=f"{example}: 40 largest eigenvalues", xlabel="rank", ylabel="eigenvalue")
ax[1].plot(rank, (a.ev[:-1] - a.ev[1:])[:40], "ko", ms=3)
ax[1].set(title="difference between neighbors", xlabel="rank")
main_k = [K[c, MAIN, 0][0] for c in keep["repeats"]]
ax[2].bar(range(1, 7), [main_k.count(i) for i in range(1, 7)], color="0.6", edgecolor="k")
ax[2].set(title="cells by number of significant eigenvectors", xlabel="number", ylabel="cells")
plt.tight_layout(); plt.show()
''', "claim:fig2e-two-significant-eigenvectors")
md("RESULT:fig2e-two-significant-eigenvectors")
md('''
### fig2e-one-or-more-than-two

> A few complex cells have only one significant eigenvector (4 of 25), and a few have more than two (3 of 25).

Expected fractions 0.16 and 0.12, each +/- 0.04.
''')
code('''
rows = []
for rd in READINGS:
    for o4 in keep:
        d = distribution(K[c, rd, 0][0] for c in keep[o4])
        rows.append(dict(reading=label(rd, o4), one=f"{d['one']}/{d['with_any']}", frac_one=d["frac_one"], one_in=abs(d["frac_one"] - 0.16) <= 0.04,
                         more=f"{d['more']}/{d['with_any']}", frac_more=d["frac_more"], more_in=abs(d["frac_more"] - 0.12) <= 0.04))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nMain reading, five seeds:")
s = seeds[["seed_step", "with_any", "one", "more", "frac_one", "frac_more"]].copy()
s["one_in"], s["more_in"] = (s.frac_one - 0.16).abs() <= 0.04, (s.frac_more - 0.12).abs() <= 0.04
print(s.round(3).to_string(index=False))
''', "claim:fig2e-one-or-more-than-two")
md("RESULT:fig2e-one-or-more-than-two")
md('''
## Measures of the cells with significant eigenvectors

The next cell computes, for every cell and number of eigenvectors that any reading or seed gives, the contrast-response fits,
derived tuning, Gabor fits, predictions and spatiotemporal analysis. The claims below then evaluate each reading from it.
''')
code('''
combos = sorted({(c, rd[0], K[c, rd, s][0]) for c in base.index for rd in READINGS for s in STEPS if K[c, rd, s][0] > 0})
t0 = time.time()
M = pvc2.measure_all(combos, cells, prep)
print(f"{len(combos)} combinations of cell, O2 reading and number of eigenvectors in {time.time() - t0:.0f} s")


def measured(reading=MAIN, o4="repeats", step=0):
    return [M[c, reading[0], k] for c, k in with_vectors(reading, o4, step).items()]


def by_reading(f, choices=(None,)):
    """f(list of cells, choice) for every reading of O2, the interval and O4, at the claim's seed."""
    return pd.DataFrame([dict(reading=label(rd, o4), **({} if ch is None else {"choice": str(ch)}), **f(measured(rd, o4), ch))
                         for rd in READINGS for o4 in keep for ch in choices])


def by_seed(f, choice=None):
    """f under the five seeds of the significance test, main reading."""
    return pd.DataFrame([dict(seed_step=s, **f(measured(MAIN, "repeats", i), choice)) for i, s in enumerate(pvc2.SEED_STEPS)])


print("Images outside the -0.08 to 0.08 range of Figure 3B, largest fraction over cells and eigenvectors:",
      round(max(max(m["outside"]) for m in M.values()), 4))
''')
md('''
### fig2c-oriented-on-off-subregions

> The significant eigenvectors have oriented ON and OFF subregions, resembling the receptive fields of simple cells.

Reproduced when, for most cells, the derived bandwidth is below 90 degrees and the profile across the preferred orientation has
a positive and a negative lobe. A lobe counts when it reaches 20% of the profile's largest value (a choice made here).
''')
code('''
def oriented(ms, ch):
    ori, prof = ch
    bw = np.array([m["bandwidth"][ori] for m in ms])
    lb = np.array([m["lobes"][prof] for m in ms])
    return dict(cells=len(ms), bw_median=np.median(bw), bw_max=bw.max(), bw_below_90=int((bw < 90).sum()), both_lobes=int(lb.sum()),
                both=int(((bw < 90) & lb).sum()))


choices = [(o, h) for o in pvc2.O6 for h in pvc2.O7]
t = by_reading(oriented, choices)
print("Choices are grating phase and contrast (O6) and profile (O7). Main selection:")
print(t[t.reading == label(MAIN, "repeats")].drop(columns="reading").round(1).to_string(index=False))
t["fraction"] = t.both / t.cells
print("\\nSmallest fraction of cells that meet both, over all", len(t), "combinations of readings:", t.fraction.min().round(3))
print("Smallest r2 of the Gaussian fits to the derived curves:", round(min(m["fit_r2"] for m in measured()), 3))
ms = measured()
rows = int(np.ceil(len(ms) / 5))
fig, axes = plt.subplots(rows, 15, figsize=(15, 1.35 * rows))
for a in axes.ravel():
    a.axis("off")
for i, m in enumerate(ms):
    for j, v in enumerate(m["v"][:3]):
        a = axes[i // 5, 3 * (i % 5) + j]
        a.imshow(v.reshape(12, 12), cmap="RdBu_r", vmin=-np.abs(v).max(), vmax=np.abs(v).max())
        if j == 0:
            a.set_title(m["name"], fontsize=6)
plt.suptitle("Significant eigenvectors of each cell (first three at most; each scaled to its largest value)"); plt.show()
print("Largest absolute pixel of the unit-norm eigenvectors:", round(min(np.abs(m["v"]).max() for m in ms), 3), "to",
      round(max(np.abs(m["v"]).max() for m in ms), 3))
print("Eigenvectors beyond the third, not drawn:", sum(max(m["k"] - 3, 0) for m in ms))
''', "claim:fig2c-oriented-on-off-subregions")
md("RESULT:fig2c-oriented-on-off-subregions")
md('''
### fig2d-linear-rf-no-structure

> The linear receptive field computed with a modified spike-triggered average fails to reveal the spatial structure of the complex cell receptive field.

Reproduced when most cells with significant eigenvectors have a linear RF whose largest absolute pixel is within the mean + 10 SD
of the same quantity from 50 random spike trains.
''')
code('''
def linear_rf_test(names, o2, step):
    z = []
    for c in names:
        w = pvc2.Whitening(prep[c]["cs"], 0.35, o2)
        ctl = prep[c]["rf_control"][step][(o2, 0.35)]
        z.append((np.abs(w.linear_rf(prep[c]["sta"])).max() - ctl.mean()) / ctl.std(ddof=1))
    return np.array(z)


rows = []
for rd in READINGS:
    for o4 in keep:
        z = linear_rf_test(with_vectors(rd, o4), rd[0], 0)
        rows.append(dict(reading=label(rd, o4), cells=len(z), within=int((z <= 10).sum()), fraction=(z <= 10).mean(), z_median=np.median(z), z_max=z.max()))
print("z: largest absolute pixel of the linear RF, in SDs above the mean of the random spike trains (10 is the limit)")
print(pd.DataFrame(rows).round(2).to_string(index=False))
names_ = list(with_vectors())
zs = np.array([linear_rf_test(names_, "continuous", i) for i in STEPS])
print("\\nFive seeds of the random trains, main cells: within control", (zs <= 10).sum(1), "of", len(names_))
print("Cells beyond 5 SD, a stricter limit:", int((zs[0] > 5).sum()), "; beyond 3 SD:", int((zs[0] > 3).sum()))
print("Per cell:", dict(zip(names_, zs[0].round(1).tolist())))
fig, axes = plt.subplots(2, 10, figsize=(14, 3))
for a in axes.ravel():
    a.axis("off")
for a, c in zip(axes.ravel(), names_):
    lim = rf_ctl[c].mean() + 10 * rf_ctl[c].std(ddof=1)
    a.imshow(rf[c].reshape(12, 12), cmap="RdBu_r", vmin=-lim, vmax=lim); a.set_title(c, fontsize=6)
plt.suptitle("Linear RFs; the color range is the control limit of each cell"); plt.show()
''', "claim:fig2d-linear-rf-no-structure")
md("RESULT:fig2d-linear-rf-no-structure")
md('''
### fig3a-gabor-profiles

> For cells with two significant eigenvectors, the profiles perpendicular to the preferred orientation are well approximated by Gabor functions, with similar spatial frequencies for the two in all cases.

Reproduced when the median variance explained is at least 0.8 and the two fitted frequencies differ by less than 20% of their
mean in every cell; partially when the frequencies meet this in most cells.
''')
code('''
def two(ms):
    return [m for m in ms if m["k"] == 2]


def gabors(ms, how):
    g = [m["gabor"][how] for m in two(ms)]
    r2 = np.array([x["r2"] for x in g])
    f = np.array([x["f"] for x in g])
    d = np.abs(f[:, 0] - f[:, 1]) / f.mean(1)
    return dict(cells=len(g), r2_median=np.median(r2), r2_min=r2.min(), df_median=np.median(d), df_max=d.max(), df_below_20pct=int((d < 0.2).sum()),
                reproduced=bool(np.median(r2) >= 0.8 and (d < 0.2).all()))


print("df: difference of the two fitted frequencies over their mean")
print(by_reading(gabors, pvc2.O7).round(3).to_string(index=False))
for how in pvc2.O7:
    print(f"\\nFive seeds, profile {how}:"); print(by_seed(gabors, how).round(3).to_string(index=False))
print("\\nPer cell, main reading:")
print(pd.DataFrame([dict(cell=m["name"], **{f"{h}_{q}{i + 1}": m["gabor"][h][q][i] for h in pvc2.O7 for q in ("r2", "f") for i in (0, 1)})
                    for m in two(measured())]).round(3).to_string(index=False))
fig, axes = plt.subplots(2, 6, figsize=(14, 4), sharex=True)
for a, m in zip(axes.ravel(), two(measured())):
    for p, f, col in zip(m["gabor"]["sum"]["profiles"], m["gabor"]["sum"]["fits"], ("k", "0.6")):
        a.plot(pvc2.U, p / np.abs(p).max(), color=col); a.plot(pvc2.U, pvc2.gabor(pvc2.U, *f[:5]), "--", color=col, lw=0.8)
    a.set_title(m["name"], fontsize=7); a.set_ylim(-1.3, 1.3)
plt.suptitle("Profiles summed along the preferred orientation (solid) and Gabor fits (dashed); each scaled to a largest value of 1"); plt.show()
''', "claim:fig3a-gabor-profiles")
md("RESULT:fig3a-gabor-profiles")
md('''
### fig3a-quadrature-phase

> The Gabor fits of the two significant eigenvectors of a cell differ in spatial phase by about 90 degrees (89.5 +/- 5.8, mean +/- SD).

Mean of the absolute phase difference, folded to 0 to 180 degrees, with the signs of the eigenvectors as computed; expected
89.5 +/- 5.8. The range over all sign choices is shown.
''')
code('''
def quadrature(ms, ch):
    how, center = ch
    d = np.array([m["gabor"][how][center] for m in two(ms)])
    low = np.minimum(d, 180 - d)
    return dict(cells=len(d), mean=d.mean(), sd=d.std(ddof=1), median=np.median(d), low_sign=low.mean(), high_sign=180 - low.mean(),
                in_tol=bool(abs(d.mean() - 89.5) <= 5.8), all_signs_in_tol=bool(low.mean() >= 83.7 and 180 - low.mean() <= 95.3))


choices = [(h, c) for h in pvc2.O7 for c in ("shared", "separate")]
print("Choices are the profile (O7) and the point the phase is measured from: one shared center and width, or separate fits and a common point.")
print("low_sign and high_sign: smallest and largest mean over all choices of the eigenvectors' signs")
print(by_reading(quadrature, choices).round(1).to_string(index=False))
for ch in choices:
    print("\\nFive seeds,", ch); print(by_seed(quadrature, ch).round(1).to_string(index=False))
# How often random signs put the mean within the tolerance.
rng = np.random.default_rng(pvc2.seed("fig3a-quadrature-phase"))
for ch in choices:
    d = np.array([m["gabor"][ch[0]][ch[1]] for m in two(measured())])
    flips = rng.random((20000, len(d))) < 0.5
    mean = np.where(flips, 180 - d, d).mean(1)
    print("random signs,", ch, ": fraction of means within 89.5 +/- 5.8:", (np.abs(mean - 89.5) <= 5.8).mean().round(3))
print("\\nPer cell, main reading:")
print(pd.DataFrame([dict(cell=m["name"], **{" ".join(ch): m["gabor"][ch[0]][ch[1]] for ch in choices}) for m in two(measured())]).round(1).to_string(index=False))
''', "claim:fig3a-quadrature-phase")
md("RESULT:fig3a-quadrature-phase")
md('''
### fig3b-polarity-invariant-response

> In all cells the firing rate increases with feature contrast at both positive and negative polarities.

An increase is a fit r(x) = b|x|^g + r0 with b > 0 and g > 0 at that polarity. Reproduced when it holds at both polarities for the
significant eigenvectors of every cell.
''')
code('''
def increases(ms, bins):
    ok = [bool(((m["fits"][bins][:, :, 0] > 0) & (m["fits"][bins][:, :, 1] > 0)).all()) for m in ms]
    fits = np.concatenate([m["fits"][bins].reshape(-1, 3) for m in ms])
    return dict(cells=len(ms), cells_all_increase=sum(ok), fraction=np.mean(ok), fits=len(fits), fits_increasing=int((fits[:, 0] > 0).sum()))


BINS = ("width", "number", "weighted")
print("Bins: equal width as in Figure 3B, equal numbers of images, and equal width with the fit weighted by 1/SEM (a variant)")
print(by_reading(increases, BINS).round(3).to_string(index=False))
print("\\nFive seeds, equal width:"); print(by_seed(increases, "width").to_string(index=False))


# A check that does not rest on the fit: the mean rate in the outer bins against the middle bin of the same function.
def outer_over_middle(p):
    mid = p[np.argmin(np.abs(p[:, 0])), 1]
    lo, hi = p[p[:, 0] < -0.02], p[p[:, 0] > 0.02]
    return [np.average(x[:, 1], weights=x[:, 3]) / mid for x in (lo, hi) if len(x)]


ratios = np.array([q for m in measured() for p in m["points"] for q in outer_over_middle(p)])
print(f"\\nMean rate at |contrast| above 0.02 over the rate in the middle bin: {ratios.min():.2f} to {ratios.max():.2f}, "
      f"median {np.median(ratios):.2f}; above 1 in {(ratios > 1).sum()} of {len(ratios)} polarity sides")
ms = measured()
fig, axes = plt.subplots(2, 10, figsize=(16, 4))
for a in axes.ravel()[len(ms):]:
    a.axis("off")
top = 0
for a, m in zip(axes.ravel(), ms):
    for p, col in zip(m["points"][:2], ("k", "0.6")):
        a.errorbar(p[:, 0], p[:, 1], p[:, 2], fmt="o", ms=2, color=col, lw=0.6)
    a.set_title(m["name"], fontsize=6); a.tick_params(labelsize=6)
plt.suptitle("Rate (spikes/s) against feature contrast, first two eigenvectors, mean and SEM"); plt.tight_layout(); plt.show()
print("Bins per function:", sorted({len(p) for m in ms for p in m["points"]}), "; plotted rates",
      round(min(p[:, 1].min() for m in ms for p in m["points"][:2]), 2), "to", round(max(p[:, 1].max() for m in ms for p in m["points"][:2]), 2), "spikes/s")
''', "claim:fig3b-polarity-invariant-response")
md("RESULT:fig3b-polarity-invariant-response")
md('''
### fig3b-exponent

> The mean exponent of the power functions fitted to the feature contrast-response functions is 1.65 +/- 0.35.
''')
code('''
def exponent(ms, ch):
    bins, over = ch
    g = [m["fits"][bins][:, :, 1] for m in ms]
    x = np.concatenate([q.ravel() for q in g]) if over == "fits" else np.array([q.mean() for q in g])
    allg = np.concatenate([q.ravel() for q in g])
    return dict(n=len(x), mean=x.mean(), sd=x.std(ddof=1), sem=x.std(ddof=1) / np.sqrt(len(x)), median=np.median(x), min=x.min(), max=x.max(),
                at_bound=int(((allg <= 0.051) | (allg >= 9.99)).sum()), in_tol=bool(abs(x.mean() - 1.65) <= 0.35))


choices = [(b, o) for b in BINS for o in ("fits", "cells")]
print("Choices are the bins (O5) and what is averaged: all fits, or each cell's mean. at_bound: fits that ended at the limits 0.05 or 10")
t = by_reading(exponent, choices)
print(t[t.reading == label(MAIN, "repeats")].drop(columns="reading").round(2).to_string(index=False))
print("\\nOther readings, equal width bins:")
print(t[t.choice.str.contains("width")].round(2).to_string(index=False))
print("\\nEqual-number bins:")
print(t[t.choice.str.contains("number")].round(2).to_string(index=False))
for ch in choices[:4]:
    print("\\nFive seeds,", ch); print(by_seed(exponent, ch).round(2).to_string(index=False))
''', "claim:fig3b-exponent")
md("RESULT:fig3b-exponent")
md('''
### fig5b-subregions-widen-at-low-cutoff

> As the normalization cutoff decreases, the ON and OFF subregions and the envelope of the eigenvectors widen systematically, while their orientation stays constant.

The first two significant eigenvectors (one for cells with one) are recomputed at the cutoffs 60%, 40% and 20%, keeping the number
found at 35%. Reproduced when the medians over cells of the subregion width (half the Gabor period) and of the envelope (the SD of
the Gaussian) both increase from 60% to 40% to 20%.
''')
code('''
CUTS = (0.60, 0.40, 0.20)


def widths(ms, how):
    h = np.array([[m["cutoffs"][c]["half"][how] for c in CUTS] for m in ms])
    s = np.array([[m["cutoffs"][c]["sigma"][how] for c in CUTS] for m in ms])
    out = dict(cells=len(ms))
    for tag, x in (("sub", h), ("env", s)):
        out.update({f"{tag}{int(100 * c)}": v for c, v in zip(CUTS, np.median(x, 0))})
        out[f"{tag}_wider"] = int((x[:, 2] > x[:, 0]).sum())
    out["reproduced"] = bool((np.diff(np.median(h, 0)) > 0).all() and (np.diff(np.median(s, 0)) > 0).all())
    return out


print("Medians over cells in pixels at each cutoff; _wider counts cells wider at 20% than at 60%")
print(by_reading(widths, pvc2.O7).round(2).to_string(index=False))
for how in pvc2.O7:
    print("\\nFive seeds,", how); print(by_seed(widths, how).round(2).to_string(index=False))
m = M[example, "continuous", 2]
fig, axes = plt.subplots(2, 3, figsize=(6, 4))
for j, c in enumerate(CUTS):
    for i in (0, 1):
        v = m["cutoffs"][c]["v"][i]
        axes[i, j].imshow(v.reshape(12, 12), cmap="RdBu_r", vmin=-np.abs(v).max(), vmax=np.abs(v).max()); axes[i, j].axis("off")
    axes[0, j].set_title(f"{100 * c:.0f}%")
plt.suptitle(f"{example}: the two eigenvectors by cutoff"); plt.show()
''', "claim:fig5b-subregions-widen-at-low-cutoff")
md("RESULT:fig5b-subregions-widen-at-low-cutoff")
md('''
### fig5c-orientation-tuning-stable

> The orientation tuning derived from the eigenvectors varies only slightly with the normalization cutoff.

Reproduced when the median over cells of the absolute change in preferred orientation from the 60% to the 20% cutoff is at most
3.6 degrees.
''')
code('''
def change(ms, o6, a=0.60, b=0.20):
    return np.abs(pvc2.wrap([m["cutoffs"][a]["pref"][o6] - m["cutoffs"][b]["pref"][o6] for m in ms]))


def stable(ms, o6):
    d, e = change(ms, o6), change(ms, o6, 0.60, 0.40)
    return dict(cells=len(d), median=np.median(d), upper_quartile=np.quantile(d, 0.75), max=d.max(), above_10deg=int((d > 10).sum()),
                median_60_to_40=np.median(e), median_two_vectors=np.median(d[[m["k"] >= 2 for m in ms]]), reproduced=bool(np.median(d) <= 3.6))


t = by_reading(stable, pvc2.O6)
print("Change in degrees from 60% to 20%, by grating phase and contrast (O6)")
print(t.round(2).to_string(index=False))
for o in pvc2.O6:
    print("\\nFive seeds,", o); print(by_seed(stable, o).round(2).to_string(index=False))
print("\\nPer cell, main reading:", {m["name"]: float(x) for m, x in zip(measured(), change(measured(), pvc2.O6[0]).round(1))})
''', "claim:fig5c-orientation-tuning-stable")
md("RESULT:fig5c-orientation-tuning-stable")
md('''
### fig5d-spatial-frequency-bias

> At low cutoff values the derived spatial frequency tuning is biased toward low frequencies.

Reproduced when the median peak frequency over cells is lower at 20% than at 60% and most cells change in that direction. The
measured tuning of Figure 5D is not in the dataset, so it is not shown.
''')
code('''
def peaks(ms, o6):
    x = np.array([[m["cutoffs"][c]["peak"][o6] for c in CUTS] for m in ms])
    p = np.median(x, 0)
    return dict(cells=len(x), peak60=p[0], peak40=p[1], peak20=p[2], lower_at_20=int((x[:, 2] < x[:, 0]).sum()), higher_at_20=int((x[:, 2] > x[:, 0]).sum()),
                median_ratio=np.median(x[:, 2] / x[:, 0]), reproduced=bool(p[2] < p[0] and (x[:, 2] < x[:, 0]).mean() > 0.5))


print("Peak of the derived spatial frequency tuning in cycles per pixel")
print(by_reading(peaks, pvc2.O6).round(3).to_string(index=False))
print("\\nFive seeds, main O6 reading:"); print(by_seed(peaks, pvc2.O6[0]).round(3).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for c, col in zip(CUTS, ("k", "0.45", "0.75")):
    q = M[example, "continuous", 2]["cutoffs"][c]
    ax[0].plot(pvc2.THETA, q["ori"], color=col, label=f"{100 * c:.0f}%"); ax[1].semilogx(pvc2.FREQ, q["sf"], color=col)
ax[0].set(xlabel="orientation (degrees)", ylabel="derived response (spikes/s)", title=example); ax[0].legend()
ax[1].set(xlabel="spatial frequency (cycles per pixel)", title="by cutoff"); plt.tight_layout(); plt.show()
''', "claim:fig5d-spatial-frequency-bias")
md("RESULT:fig5d-spatial-frequency-bias")
md('''
### fig6a-prediction-below-upper-bound

> For most cells the responses to natural images predicted from the significant eigenvectors correlate with the measured responses less than the estimated upper bound allows.

Eigenvectors and contrast-response functions come from 23,000 images, and the correlation is taken on the other 1000 (O8: the last
1000, the first 1000, or the mean over all 24 blocks). In cells shown two ensembles, the block is held out of each. Reproduced when
more than half of the cells lie below the bound.
''')
code('''
BLOCKS = {"last 1000": [23], "first 1000": [0], "mean of 24": list(range(24))}


def bound(ms, ch):
    which, where = ch
    r = np.array([m["validation"][BLOCKS[which], 0].mean() for m in ms])
    if where == "all images":
        u = np.array([m["upper"] for m in ms])
    else:
        u = np.array([np.nan if np.isnan(m["validation"][BLOCKS[which], 3]).all() else np.nanmean(m["validation"][BLOCKS[which], 3]) for m in ms])
    return dict(cells=len(ms), r_median=np.median(r), bound_median=np.nanmedian(u), no_bound=int(np.isnan(u).sum()), below=int((r < u).sum()),
                fraction=(r < u).mean(), median_ratio=np.nanmedian(r / u))


choices = [(b, w) for b in BLOCKS for w in ("all images", "the 1000")]
t = by_reading(bound, choices)
print("A cell whose bound is undefined (repeat correlation not positive) is counted as not below it")
print(t[t.reading == label(MAIN, "repeats")].drop(columns="reading").round(3).to_string(index=False))
print("\\nSmallest fraction below the bound over all", len(t), "combinations of readings:", t.fraction.min().round(3))
print("\\nFive seeds, last 1000, bound from all images:"); print(by_seed(bound, choices[0]).round(3).to_string(index=False))
ms = measured()
per = pd.DataFrame([dict(cell=m["name"], k=m["k"], eigen_last=m["validation"][23, 0], eigen_first=m["validation"][0, 0], eigen_24=m["validation"][:, 0].mean(),
                         linear_last=m["validation"][23, 1], linear_24=m["validation"][:, 1].mean(), linear_crf_24=m["validation"][:, 2].mean(),
                         bound_all=m["upper"], bound_last=m["validation"][23, 3]) for m in ms])
print(per.round(3).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(8, 3.6))
ax[0].plot(per.bound_all, per.eigen_last, "ko", mfc="none"); ax[0].plot([0, 1], [0, 1], "k--", lw=0.8); ax[0].set(xlabel="upper bound (all images)", ylabel="r, eigenvectors (last 1000)", xlim=(0, 1), ylim=(0, 1))
ax[1].plot(per.linear_last, per.eigen_last, "ko", mfc="none"); ax[1].plot([-0.1, 0.5], [-0.1, 0.5], "k--", lw=0.8); ax[1].set(xlabel="r, linear RF (last 1000)", xlim=(-0.1, 0.5), ylim=(-0.1, 0.5))
plt.tight_layout(); plt.show()
print("Points outside the axes:", int(((per.eigen_last < 0) | (per.eigen_last > 1)).sum()), "left,", int(((per.linear_last < -0.1) | (per.eigen_last < -0.1)).sum()), "right")
''', "claim:fig6a-prediction-below-upper-bound")
md("RESULT:fig6a-prediction-below-upper-bound")
md('''
### fig6b-eigenvectors-beat-linear-rf

> The prediction of responses to natural images from the significant eigenvectors is better than that from the linear receptive field for most complex cells (p < 0.0001, Wilcoxon signed rank test).

Reproduced when the eigenvector prediction is higher in more than half of the cells and the Wilcoxon signed rank test over cells
gives p < 0.05, under the readings of O8 (the validation images) and O9 (the linear RF's dot product, or that value passed through its
own contrast-response function).
''')
code('''
def better(ms, ch):
    which, linear = ch
    e = np.array([m["validation"][BLOCKS[which], 0].mean() for m in ms])
    l = np.array([m["validation"][BLOCKS[which], 1 if linear == "dot product" else 2].mean() for m in ms])
    return dict(cells=len(ms), eigen=np.median(e), linear_rf=np.median(l), higher=int((e > l).sum()), fraction=(e > l).mean(),
                p=stats.wilcoxon(e, l).pvalue)


choices = [(b, l) for b in BLOCKS for l in ("dot product", "through its function")]
t = by_reading(better, choices)
t["reproduced"] = (t.fraction > 0.5) & (t.p < 0.05)
show = t[t.reading == label(MAIN, "repeats")].drop(columns="reading")
print(show.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\\nOver all", len(t), "combinations: smallest fraction", t.fraction.min().round(3), "; largest p", f"{t.p.max():.3g}")
print(t[~t.reproduced].to_string(index=False, float_format=lambda x: f"{x:.3g}") if (~t.reproduced).any() else "Every combination meets the criterion")
print("\\nFive seeds, last 1000, dot product:"); print(by_seed(better, choices[0]).to_string(index=False, float_format=lambda x: f"{x:.3g}"))
''', "claim:fig6b-eigenvectors-beat-linear-rf")
md("RESULT:fig6b-eigenvectors-beat-linear-rf")
md('''
### fig8e-no-suppressive-eigenvectors

> No complex cell has a significant suppressive eigenvector, that is, no eigenvalue is significantly smaller than control.

The criteria of M3 at the low end of the spectrum, at a cutoff of 100%, with 35% as a variant. The interval of the second criterion
is taken over the 40 smallest eigenvalues, the ones the right-hand panels of Figure 8 show, or over all. Reproduced when no
cell has one, not reproduced when any does.
''')
code('''
def suppressive(c, key, ranks, step):
    ev = pvc2.Whitening(prep[c]["cs"], key[1], key[0]).values(prep[c]["c"])
    return pvc2.n_significant(ev, prep[c]["low_control"][step][key], ranks, low=True)


S = {(c, key, r, s): suppressive(c, key, r, s) for c in base.index for key in pvc2.LOW for r in (40, None) for s in STEPS}
groups = {"with significant eigenvectors": list(with_vectors()), "correlated repeats": keep["repeats"], "all": keep["all cells"]}
rows = []
for key in pvc2.LOW:
    for r in (40, None):
        for g, names in groups.items():
            rows.append(dict(cutoff=f"{100 * key[1]:.0f}% ({key[0]})", interval=r or "all", group=g, cells=len(names),
                             both_criteria=[sum(S[c, key, r, s][0] > 0 for c in names) for s in STEPS],
                             below_first_bound=[sum(S[c, key, r, s][1] > 0 for c in names) for s in STEPS]))
print("Cells with a suppressive eigenvector by both criteria, and with eigenvalues below the first bound alone, under the claim's seed and four more:")
print(pd.DataFrame(rows).to_string(index=False))
full = ("continuous", 1.0)
print("\\nCells with any, 100% cutoff (number by both criteria under the five seeds):")
for c in base.index:
    a40, al = [S[c, full, 40, s][0] for s in STEPS], [S[c, full, None, s][0] for s in STEPS]
    if any(a40) or any(al):
        print(f"  {c}: rate {base.rate[c]:.1f} spikes/s, 40 smallest {a40}, all ranks {al}, below the first bound {[S[c, full, 40, s][1] for s in STEPS]}")
''', "claim:fig8e-no-suppressive-eigenvectors")
md("RESULT:fig8e-no-suppressive-eigenvectors")
md('''
## Simulated cells

The model cells respond to one natural ensemble of the dataset (`Equalpower_C1`). The paper prints no parameters. The subunits are
Gabors with orientation, frequency (0.2 cycles per pixel) and size (SD 2.2 pixels) read from the images of Figure 8A; spikes are
Poisson; sigma is in units of the mean suppressive drive.
''')
md('''
### fig8bc-simulated-suppression-needs-spikes

> In a simulated complex cell with two excitatory and two suppressive subunits, the analysis recovers the suppressive subunits at 15 spikes/s but not at 2 spikes/s.

Reproduced when two suppressive eigenvectors are significant at 15 spikes/s and none at 2.
''')
code('''
images = movies["Equalpower_C1"]
QUAD = (0, np.pi / 2)
excite = [pvc2.model_gabor(135, 0.2, ph, 2.2) for ph in QUAD]
suppress = [pvc2.model_gabor(45, 0.2, ph, 2.2) for ph in QUAD]
FULL = ("continuous", 1.0)


def model_runs(claim, sup, rates, sigmas=(0.03, 0.1, 0.3, 1.0), powers=(2.0, 1.65)):
    """All readings at the claim's seed, and four more seeds at three repeats."""
    grid = [(p, s, n, rate, step) for step in pvc2.SEED_STEPS for p in powers for s in sigmas for n in ((2, 3, 4) if step == 0 else (3,)) for rate in rates]
    jobs = [(pvc2.simulate, None, (images, pvc2.seed(claim, step), rate, n, excite, sup, s, p, (FULL,))) for p, s, n, rate, step in grid]
    rows = []
    for (p, s, n, rate, step), out in zip(grid, pvc2.run_parallel(jobs)):
        o = out[FULL]
        rows.append(dict(power=p, sigma=s, repeats=n, rate=rate, step=step, high=o["high"][40][0], low40=o["low"][40][0], low_all=o["low"][None][0],
                         low_first=o["low"][40][1], match=min(pvc2.projection(k, o["bottom"][:2]) for k in suppress), out=o))
    return pd.DataFrame(rows)


t0 = time.time()
sim = model_runs("fig8bc-simulated-suppression-needs-spikes", suppress, (15, 2))
print(f"{len(sim)} simulations in {time.time() - t0:.0f} s")
first = sim[sim.step == 0]
wide = first.pivot_table(index=["power", "sigma", "repeats"], columns="rate", values=["high", "low40", "low_all", "low_first", "match"]).round(2)
print("high: excitatory eigenvectors by both criteria; low40, low_all: suppressive ones by both criteria (interval from the 40 smallest, or all);")
print("low_first: below the first bound; match: smaller projection of the two suppressive subunits on the two lowest eigenvectors")
print(wide.to_string())
for col in ("low40", "low_all"):
    a = first.pivot_table(index=["power", "sigma", "repeats"], columns="rate", values=col)
    ok = (a[15] == 2) & (a[2] == 0)
    print(f"\\n{col}: exactly two at 15 spikes/s and none at 2 in {ok.sum()} of {len(ok)} settings; by sigma", ok.groupby("sigma").sum().to_dict(), "of 6")
    b = sim[sim.repeats == 3].pivot_table(index=["step", "power", "sigma"], columns="rate", values=col)
    print("  three repeats, settings that meet it by seed:", ((b[15] == 2) & (b[2] == 0)).groupby("step").sum().to_dict(), "of 8")
fig, axes = plt.subplots(2, 2, figsize=(10, 5))
for i, rate in enumerate((15, 2)):
    o = first[(first.power == 2) & (first.sigma == 0.1) & (first.repeats == 3) & (first.rate == rate)].iloc[0].out
    for j, sl in enumerate((slice(0, 40), slice(103, 143))):
        x = np.arange(1, 144)[sl]
        axes[i, j].plot(x, o["ev"][sl], "ko", ms=3); axes[i, j].plot(x, (o["mean"] + 10 * o["sd"])[sl], "k--", x, (o["mean"] - 10 * o["sd"])[sl], "k--", lw=0.8)
        axes[i, j].set_title(f"{rate} spikes/s, sigma 0.1, three repeats", fontsize=8)
plt.tight_layout(); plt.show()
''', "claim:fig8bc-simulated-suppression-needs-spikes")
md("RESULT:fig8bc-simulated-suppression-needs-spikes")
md('''
### fig8d-many-suppressive-subunits-missed

> With 30 suppressive subunits in the model cell, the analysis fails to isolate the suppressive eigenvectors even at 15 spikes/s.

The 30 subunits are Gabors at five orientations, two phases and three positions, with the total suppressive drive kept
equal to that of the two-subunit model. Reproduced when no suppressive eigenvector is significant.
''')
code('''
many = [pvc2.model_gabor(th, 0.2, ph, 2.2, *xy) for th in (0, 36, 72, 108, 144) for ph in QUAD for xy in ((-2, -1.2), (2, -1.2), (0, 2.3))]
print("suppressive subunits:", len(many), "; dimensions they span:", np.linalg.matrix_rank(np.array(many), tol=1e-6))
sim30 = model_runs("fig8d-many-suppressive-subunits-missed", many, (15,))
first30 = sim30[sim30.step == 0]
print(first30.pivot_table(index=["power", "sigma", "repeats"], values=["high", "low40", "low_all", "low_first"]).to_string())
for col in ("low40", "low_all"):
    print(f"{col}: no suppressive eigenvector in {(first30[col] == 0).sum()} of {len(first30)} settings; three repeats by seed:",
          sim30[sim30.repeats == 3].groupby("step")[col].apply(lambda x: int((x == 0).sum())).to_dict(), "of 8")
both = first.query("rate == 15").set_index(["power", "sigma", "repeats"])
same = both.index[(both.low40 == 2)]
x = first30.set_index(["power", "sigma", "repeats"]).loc[same]
print(f"Among the {len(same)} settings where the two-subunit model gives two at 15 spikes/s, the 30-subunit model gives none in {(x.low40 == 0).sum()}")
''', "claim:fig8d-many-suppressive-subunits-missed")
md("RESULT:fig8d-many-suppressive-subunits-missed")
md('''
### figs1-normalization-needed

> Normalizing the natural images by their power spectrum is crucial for the analysis to identify the subunits of a simulated complex cell.

Energy model with two excitatory Gabor subunits 90 degrees apart. Reproduced when the two significant eigenvectors span the model
subunits with normalization (each subunit's projection at least 0.9) and do not without it. The rates and repeats are those of
Figure 8 and of the recordings.
''')
code('''
CONDS = (("continuous", 1.0), ("continuous", 0.35), ("one", 0.35), ("none", 1.0))
NAMES = {CONDS[0]: "100%", CONDS[1]: "35% continuous", CONDS[2]: "35% one", CONDS[3]: "no normalization"}
claim = "figs1-normalization-needed"
grid = [(rate, n, step) for step in pvc2.SEED_STEPS for rate in (15, 2) for n in ((2, 3, 4) if step == 0 else (3,))]
outs = pvc2.run_parallel([(pvc2.simulate, None, (images, pvc2.seed(claim, step), rate, n, excite, None, 1.0, 2.0, CONDS)) for rate, n, step in grid])
rows = []
for (rate, n, step), out in zip(grid, outs):
    for cond in CONDS:
        o = out[cond]
        for ranks in (40, None):
            k = o["high"][ranks][0]
            pr = [pvc2.projection(e, o["top"][:min(k, 12)]) for e in excite]
            rows.append(dict(rate=rate, repeats=n, step=step, analysis=NAMES[cond], interval=str(ranks or "all"), significant=k, first_only=o["high"][ranks][1],
                             projection=min(pr), top_two=min(pvc2.projection(e, o["top"][:2]) for e in excite), found=(k == 2) and min(pr) >= 0.9))
s1 = pd.DataFrame(rows)
print("projection: smaller of the two subunits' projections on the significant eigenvectors; top_two: on the two leading eigenvectors, significant or not")
print(s1[s1.step == 0].drop(columns="step").round(3).to_string(index=False))
print("\\nThree repeats: seeds of five in which exactly two are significant and both projections are at least 0.9")
print(s1[s1.repeats == 3].pivot_table(index=["rate", "interval"], columns="analysis", values="found", aggfunc="sum").to_string())
''', "claim:figs1-normalization-needed")
md("RESULT:figs1-normalization-needed")
md('''
### figs2-second-criterion-reduces-false-positives

> With natural images, the first significance criterion alone gives many false positives in simulated cells, and adding the second makes the identification more reliable.

The model cell of the previous section, 20 simulations at each rate with three repeats, at the 35% cutoff. False
positives are significant eigenvectors beyond the two of the model. Reproduced when the first criterion alone gives more of
them than both together, with the two true subunits still found.
''')
code('''
claim = "figs2-second-criterion-reduces-false-positives"
two_conds = CONDS[1:3]
grid = [(rate, step, i) for step in pvc2.SEED_STEPS for rate in (15, 2) for i in (range(20) if step == 0 else range(5))]
outs = pvc2.run_parallel([(pvc2.simulate, None, (images, [pvc2.seed(claim, step), rate, i], rate, 3, excite, None, 1.0, 2.0, two_conds)) for rate, step, i in grid])
rows = []
for (rate, step, i), out in zip(grid, outs):
    for cond in two_conds:
        for ranks in (40, None):
            k, k1 = out[cond]["high"][ranks]
            rows.append(dict(rate=rate, step=step, o2=cond[0], interval=str(ranks or "all"), fp_first=max(k1 - 2, 0), fp_both=max(k - 2, 0), two_or_more=k >= 2, exactly_two=k == 2,
                             projection=min(pvc2.projection(e, out[cond]["top"][:min(k, 12)]) for e in excite)))
s2 = pd.DataFrame(rows)
agg = dict(simulations=("k" if "k" in s2 else "fp_first", "size"), fp_first=("fp_first", "mean"), fp_both=("fp_both", "mean"), two_or_more=("two_or_more", "mean"),
           exactly_two=("exactly_two", "mean"), projection_median=("projection", "median"), projection_min=("projection", "min"))
print("Mean false positives per simulation by the first criterion alone and by both, and how often the true subunits are found:")
print(s2[s2.step == 0].groupby(["rate", "o2", "interval"]).agg(**agg).round(3).to_string())
print("\\nFour more seeds, five simulations each:")
print(s2[s2.step > 0].groupby(["step", "rate", "o2", "interval"])[["fp_first", "fp_both", "two_or_more", "projection"]].mean().round(3).to_string())
''', "claim:figs2-second-criterion-reduces-false-positives")
md("RESULT:figs2-second-criterion-reduces-false-positives")
md('''
### methods-spatiotemporal-same-profile

> In a subset of cells with a high signal-to-noise ratio, the full spatiotemporal analysis does not significantly change the spatial profile of the significant eigenvectors.

The upper half of the cells by correlation between repeats. The images one, two and three frames before the spike are analysed
together, each whitened as in the spatial analysis; as many leading eigenvectors are kept as were significant in the spatial
analysis, and their profiles at the 41.8 ms frame are compared with the spatial eigenvectors. Reproduced when the median
absolute correlation is at least 0.9.
''')
code('''
def spatiotemporal(ms, which):
    r = np.array([base.repeat_r[m["name"]] for m in ms])
    r = np.where(np.isnan(r), -1, r)
    top = [m for m, q in zip(ms, r) if which == "all" or q >= np.median(r)]
    x = np.concatenate([m["st"][0] for m in top])
    span = np.concatenate([m["st"][1] for m in top])
    lead2 = np.concatenate([m["st"][0][:2] for m in top])
    cell = np.array([m["st"][0].mean() for m in top])
    return dict(cells=len(top), vectors=len(x), median=np.median(x), min=x.min(), at_least_09=int((x >= 0.9).sum()), first_two_median=np.median(lead2),
                cell_median=np.median(cell), span_median=np.median(span), share_41ms=np.median(np.concatenate([m["st"][2] for m in top])), reproduced=bool(np.median(x) >= 0.9))


print("median: |r| of each spatial eigenvector with its best match at the 41.8 ms frame; span: its projection on all of them;")
print("share_41ms: fraction of the spatiotemporal eigenvectors' power in that frame")
print(by_reading(spatiotemporal, ("upper half", "all")).round(3).to_string(index=False))
print("\\nFive seeds, upper half:"); print(by_seed(spatiotemporal, "upper half").round(3).to_string(index=False))
print("\\nPer cell, main reading:")
print(pd.DataFrame([dict(cell=m["name"], repeat_r=base.repeat_r[m["name"]], match=m["st"][0].round(2).tolist(), span=m["st"][1].round(2).tolist()) for m in measured()]).sort_values("repeat_r", ascending=False).round(3).to_string(index=False))
print(f"\\nNotebook run time so far: {(time.time() - started) / 60:.1f} minutes")
''', "claim:methods-spatiotemporal-same-profile")
md("RESULT:methods-spatiotemporal-same-profile")
PYEOF
cd $TMPDIR/w; uv pip install -q -p v/bin/python nbformat; v/bin/python build.py test.ipynb cells.py test.py
# dev harness: cached prep
python3 - <<'E'
s=open('test.py').read()
s=s.replace('import matplotlib.pyplot as plt','import matplotlib; matplotlib.use("Agg")\nimport matplotlib.pyplot as plt',1)
s=s.replace('prep = dict(zip(base.index, pvc2.run_parallel([(pvc2.prepare, c, ()) for c in base.index], cells)))','import pickle; prep=pickle.load(open("prep.pkl","rb")); prep={c:prep[c] for c in base.index}')
open('test.py','w').write(s)
E
(PYTHONPATH=~/work/encore-registry/encore-registry/entries/touryan-2005 v/bin/python test.py > out.txt 2>&1; tail -5 out.txt; wc out.txt; date -u)
```

```
File "/tmp/claude-1001/w/test.py", line 39
    print('##### cell 2 ['sanity']',flush=True)
          ^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
  4  17 183 out.txt
Tue Dec 22 05:52:43 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i '$d' build.py; cat > runner.py <<'E'
import sys,time,traceback,pickle,nbformat,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt; plt.show=lambda *a,**k: plt.close('all')
nb=nbformat.read('test.ipynb',4); G={'__name__':'__main__'}
only=sys.argv[1].split(',') if len(sys.argv)>1 else None
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    tag=' '.join(c.metadata.get('tags',[])); s=c.source
    if only and (tag.startswith('claim') or tag.startswith('finding')) and not any(o in tag for o in only): continue
    s=s.replace('prep = dict(zip(base.index, pvc2.run_parallel([(pvc2.prepare, c, ()) for c in base.index], cells)))','import pickle; prep=pickle.load(open("prep.pkl","rb")); prep={c:prep[c] for c in base.index}')
    t=time.time(); print(f'##### cell {i} {tag}',flush=True)
    try: exec(compile(s,f'cell{i}','exec'),G)
    except Exception: traceback.print_exc(file=sys.stdout)
    print(f'##### took {time.time()-t:.1f}s',flush=True)
E
v/bin/python build.py test.ipynb cells.py && PYTHONPATH=~/work/encore-registry/encore-registry/entries/touryan-2005 v/bin/python runner.py > out.txt 2>&1; grep -nE 'took|Error' out.txt; wc out.txt; date -u
```

```
9:##### took 4.0s
44:##### took 0.0s
99:##### took 0.0s
109:_pickle.PicklingError: Can't pickle <function leading at 0x7f05e38f19e0>: attribute lookup leading on __main__ failed
141:_pickle.PicklingError: Can't pickle <function leading at 0x7f05e38f19e0>: attribute lookup leading on __main__ failed
142:##### took 0.0s
147:##### took 0.0s
172:##### took 3.0s
178:##### took 0.0s
182:##### took 0.0s
195:##### took 0.0s
205:##### took 0.1s
208:##### took 38.5s
278:##### took 0.4s
297:##### took 0.0s
301:##### took 560.0s
318:##### took 0.3s
334:##### took 0.5s
385:##### took 0.1s
473:##### took 0.0s
[... 16 more lines not kept]
```

**Agent**

Everything runs except the delay check, which failed because a helper function can't be pickled. The slow part is the Gabor and power fits, and I'll speed those up. First I'm reading the results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,100p out.txt | cut -c1-230; sed -n 142,345p out.txt | cut -c1-260
```

```
##### cell 0 
checksums.md5 of pvc-2 (unversioned):
524b193f7a98da48a470112ffd8cef5b  crcns-pvc2-matlab-files.zip
8c116b74d5f7bb2ecb140405168bb06d  crcns-pvc2-readme.pdf
676d4a9135d749e4657e1f4dda007347  crcns-pvc2.zip
7d7e67fca9a13b68028cc976847eafc1  filelist.txt

219 runs and 6 natural image stimuli loaded in 3 s
##### took 4.0s
##### cell 2 sanity
Runs by stimulus kind:
kind
Equalpower         161
WhitenedNatural     29
Randomphase         29

Cells (folders): 48 ; recording dates 2003-06-05 to 2005-02-24
Cells by stimulus kinds shown:
kind
Equalpower                                  25
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 345,640p out.txt | cut -c1-230
```

```
O2 one        | interval 40  | all cells    cut     13      0.962   0.874      0.057   0.167              13        True
  O2 continuous | interval all | repeats    sum      6      0.994   0.963      0.046   0.077               6        True
  O2 continuous | interval all | repeats    cut      6      0.976   0.914      0.034   0.079               6        True
O2 continuous | interval all | all cells    sum      6      0.994   0.963      0.046   0.077               6        True
O2 continuous | interval all | all cells    cut      6      0.976   0.914      0.034   0.079               6        True
  O2 one        | interval all | repeats    sum      2      0.976   0.954      0.088   0.117               2        True
  O2 one        | interval all | repeats    cut      2      0.946   0.923      0.075   0.086               2        True
O2 one        | interval all | all cells    sum      2      0.976   0.954      0.088   0.117               2        True
O2 one        | interval all | all cells    cut      2      0.946   0.923      0.075   0.086               2        True

Five seeds, profile sum:
 seed_step  cells  r2_median  r2_min  df_median  df_max  df_below_20pct  reproduced
         0     12      0.992   0.963      0.044   0.104              12        True
      1000     12      0.992   0.963      0.044   0.104              12        True
      2000     11      0.992   0.963      0.048   0.104              11        True
      3000     11      0.992   0.963      0.048   0.104              11        True
      4000     13      0.991   0.963      0.048   0.178              13        True

Five seeds, profile cut:
 seed_step  cells  r2_median  r2_min  df_median  df_max  df_below_20pct  reproduced
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 640,1068p out.txt | cut -c1-230
```

```
<persisted-output>
Output too large (39.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bdcae7e0-f684-4645-9d57-c36a96eb9489/tool-results/bjivpmyvx.txt

Preview (first 2KB):
  O2 one        | interval 40  | repeats     ('mean', 'rms')     20    3.19           11.83 32.37            7             1.38                2.11        True
  O2 one        | interval 40  | repeats ('mean', 'matched')     20    3.28           12.14 32.36            7             1.48                2.76        True
  O2 one        | interval 40  | repeats     ('best', 'rms')     20    3.31           12.72 32.30            8             1.69                2.59        True
  O2 one        | interval 40  | repeats ('best', 'matched')     20    3.20           12.99 32.30            7             1.98                2.67        True
O2 one        | interval 40  | all cells     ('mean', 'rms')     22    2.77           11.42 32.37            7             1.38                2.37        True
O2 one        | interval 40  | all cells ('mean', 'matched')     22    3.01           11.82 32.36            7             1.48                2.46        True
O2 one        | interval 40  | all cells     ('best', 'rms')     22    2.84           12.03 32.30            8             1.69                2.63        True
O2 one        | interval 40  | all cells ('best', 'matched')     22    2.76           12.35 32.30            7             1.98                2.53        True
  O2 continuous | interval all | repeats     ('mean', 'rms')      7    1.32            3.55 27.09            1             1.03                1.22        True
  O2 continuous | interval all | repeats ('mean', 'matched')      7    1.66            2.79 27.08            1             0.98                1.41        True
  O2 continuous | interval all | repeats     ('best', 'rms')      7    1.54            6.11 27.23            1             1.03                1.35        True
  O2 c
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 664,840p out.txt | grep -v 'all cells' | cut -c1-200
```

```
Five seeds, ('mean', 'rms')
 seed_step  cells  median  upper_quartile   max  above_10deg  median_60_to_40  median_two_vectors  reproduced
         0     19    3.23           11.80 31.72            7             1.08                1.89        True
      1000     20    2.62           11.21 31.72            7             1.06                1.78        True
      2000     19    2.00           11.80 31.72            6             1.08                1.55        True
      3000     20    2.62           11.21 31.72            7             1.06                1.78        True
      4000     20    2.62           11.21 31.72            7             1.06                1.78        True

Five seeds, ('mean', 'matched')
 seed_step  cells  median  upper_quartile   max  above_10deg  median_60_to_40  median_two_vectors  reproduced
         0     19    2.96           10.32 31.72            7             0.75                2.55        True
      1000     20    2.79           10.32 31.72            7             0.72                2.49        True
      2000     19    2.62           10.32 31.72            6             0.75                2.07        True
      3000     20    2.79           10.32 31.72            7             0.72                2.49        True
      4000     20    2.79           10.32 31.72            7             0.72                2.49        True

Five seeds, ('best', 'rms')
 seed_step  cells  median  upper_quartile   max  above_10deg  median_60_to_40  median_two_vectors  reproduced
         0     19    3.31           12.11 31.67            6             1.03                2.90        True
      1000     20    3.18           11.60 31.67            6             1.09                2.73        True
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 840,1068p out.txt | cut -c1-200
```

```
low_first: below the first bound; match: smaller projection of the two suppressive subunits on the two lowest eigenvectors
                     high      low40      low_all      low_first       match      
rate                   2    15    2    15      2    15        2     15    2     15
power sigma repeats                                                               
1.65  0.03  2         8.0  0.0   0.0  0.0     2.0  2.0      65.0  89.0  0.85  0.95
            3         6.0  0.0   0.0  0.0     2.0  2.0      72.0  86.0  0.90  0.96
            4         9.0  0.0   0.0  0.0     2.0  2.0      80.0  88.0  0.90  0.96
      0.10  2         5.0  0.0   2.0  0.0     2.0  2.0       8.0  78.0  0.77  0.94
            3         9.0  0.0   0.0  0.0     2.0  2.0      60.0  75.0  0.83  0.94
            4         6.0  0.0   0.0  0.0     2.0  2.0      58.0  80.0  0.87  0.94
      0.30  2         4.0  0.0   2.0  0.0     2.0  2.0       2.0  62.0  0.67  0.89
            3         5.0  0.0   2.0  0.0     2.0  2.0       4.0  68.0  0.77  0.90
            4         0.0  0.0   2.0  0.0     2.0  2.0      11.0  65.0  0.79  0.92
      1.00  2         0.0  0.0   0.0  0.0     0.0  2.0       0.0  38.0  0.45  0.73
            3         0.0  0.0   0.0  0.0     0.0  3.0       0.0  43.0  0.46  0.78
            4         0.0  0.0   2.0  0.0     2.0  3.0       2.0  44.0  0.60  0.82
2.00  0.03  2        10.0  0.0   0.0  0.0     2.0  2.0      74.0  86.0  0.86  0.96
            3         7.0  0.0   0.0  0.0     2.0  2.0      74.0  86.0  0.90  0.96
            4        18.0  0.0   0.0  0.0     2.0  2.0      83.0  87.0  0.91  0.96
      0.10  2         5.0  0.0   0.0  0.0     2.0  2.0      41.0  77.0  0.83  0.94
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd ~/work/encore-registry/encore-registry/entries/touryan-2005; python3 - <<'E'
s=open('pvc2.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
rep('''    m = n > 0
    x = s[m] * np.sqrt(n[m], dtype=np.float32)[:, None]
    c = ssyrk(1.0, x.T, lower=1).astype(float)          # the lower triangle of x'x
    return (c + np.tril(c, -1).T) / n.sum()''','''    root = np.sqrt(n, dtype=np.float32)
    c = np.zeros((s.shape[1], s.shape[1]))
    for i in range(0, len(s), 2000):                    # in pieces that stay in the processor's cache
        x = s[i:i + 2000] * root[i:i + 2000, None]
        c += ssyrk(1.0, x.T, lower=1)                   # the lower triangle of x'x
    return (c + np.tril(c, -1).T) / n.sum()''')
rep('''    def solve(g):
        a = np.stack([ax**g, np.ones_like(ax)], 1)
        c, *_ = np.linalg.lstsq(a * w[:, None], r * w, rcond=None)
        return ((w * (a @ c - r))**2).sum(), c

    grid = np.geomspace(0.05, 10, 60)
    for _ in range(3):
        err = [solve(g)[0] for g in grid]
        i = int(np.argmin(err))
        best = grid[i]
        grid = np.linspace(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)], 25)
    c = solve(best)[1]
    return c[0], best, c[1]''','''    w2 = w**2 / (w**2).sum()

    def solve(g):                        # weighted regression of r on |x|^g, for every g at once
        a = ax[None]**np.asarray(g)[:, None]
        am, rm = a @ w2, r @ w2
        da, dr = a - am[:, None], r - rm
        b = (da * dr) @ w2 / (da**2 @ w2)
        return ((dr - b[:, None] * da)**2) @ w2, b, rm - b * am

    grid = np.geomspace(0.05, 10, 60)
    for _ in range(4):
        err, b, r0 = solve(grid)
        i = int(np.argmin(err))
        out = b[i], grid[i], r0[i]
        grid = np.linspace(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)], 25)
    return out''')
# window fallback
rep('''    use = inside[:-1] & inside[1:]
    if ranks:
        use[ranks - 1:] = False
    if use.sum() < 3:                    # too few points for an interval: nothing can pass
        return 0, n1''','''    use = inside[:-1] & inside[1:]
    if ranks and use[:ranks - 1].sum() >= 3:
        use[ranks - 1:] = False
    if use.sum() < 3:                    # no interval at all: nothing can pass
        return 0, n1''')
rep('''    `low` applies the same rule''','''    When fewer than three differences are left within the window, because nearly all of its eigenvalues passed the
    first criterion, it holds no interval and all ranks are used.
    `low` applies the same rule''')
# pair fit
a=s.index('def fit_gabor_pair'); b=s.index('def phase_difference')
s=s[:a]+'''def fit_gabor_pair(p1, p2, fits):
    """Both profiles with one center and one width, each with its own amplitude, frequency and phase. Starts from the
    separate fits, moved to three possible centers."""
    y1, y2 = p1 / np.abs(p1).max(), p2 / np.abs(p2).max()
    lo = np.array([-7, 0.7, 0, 0.02, -60, 0, 0.02, -60]); hi = np.array([7, 8, 10, 0.5, 60, 10, 0.5, 60])

    def res(q):
        return np.r_[gabor(U, q[2], q[0], q[1], q[3], q[4]) - y1, gabor(U, q[5], q[0], q[1], q[6], q[7]) - y2]
    best = None
    (a1, u1, s1, f1, h1), (a2, u2, s2, f2, h2) = [f[:5] for f in fits]
    for c in (u1, u2, (u1 + u2) / 2):
        q0 = [c, (s1 + s2) / 2, a1, f1, h1 + 2 * np.pi * f1 * (c - u1), a2, f2, h2 + 2 * np.pi * f2 * (c - u2)]
        r = least_squares(res, np.clip(q0, lo + 1e-6, hi - 1e-6), bounds=(lo, hi))
        if best is None or r.cost < best.cost:
            best = r
    q = best.x
    return dict(f=(q[3], q[6]), phase=(q[4], q[7]), u0=q[0], s=q[1])


'''+s[b:]
rep('def gabor_summary(a, theta, how):','def gabor_summary(a, theta, how, pair=True):')
rep('''    if len(ps) == 2:
        pair = fit_gabor_pair(*ps)
        out["shared"] = phase_difference(*pair["phase"])''','''    if pair and len(ps) == 2:
        out["shared"] = phase_difference(*fit_gabor_pair(*ps, fits)["phase"])''')
rep('g = {h: gabor_summary(a, t[O6[0]].pref, h) for h in O7}\n        out[cut]','g = {h: gabor_summary(a, t[O6[0]].pref, h, pair=False) for h in O7}\n        out[cut]')
rep('''def leading_eigenvalues(cell, cutoff=0.35):
    """Mean of the two largest eigenvalues at this cell's delay (continuous reading), for the delay check."""
    s, n, w = cell.data()
    return Whitening(second_moment(s, w), cutoff, "continuous").eig(second_moment(s, n))[0][:2].mean()''','''def leading_eigenvalues(cell, runs, delays, cutoff=0.35):
    """Mean of the two largest eigenvalues at each delay (continuous reading), for the check of the clock."""
    s, _, w = cell.data()
    wh = Whitening(second_moment(s, w), cutoff, "continuous")
    return [wh.values(second_moment(s, Cell(cell.name, runs, cell.movies, d).data()[1]))[:2].mean() for d in delays]''')
rep('''    hi = d[use].mean() + sd * d[use].std(ddof=1)
''','''    hi = d[use].mean() + sd * d[use].std(ddof=1)
''')
open('pvc2.py','w').write(s)
c=open('/tmp/claude-1001/w/cells.py').read()
def r2(a,b):
    global c
    assert a in c,a
    c=c.replace(a,b)
r2('''def leading(cell, delay):
    return pvc2.leading_eigenvalues(pvc2.Cell(cell.name, natural_runs(cell.name, pvc2.NATURAL), movies, delay))


jobs = [(leading, c, (d,)) for c in base.index for d in delays]
lead = pd.DataFrame(np.reshape(pvc2.run_parallel(jobs, cells), (len(base), len(delays))), index=base.index, columns=delays)''','''jobs = [(pvc2.leading_eigenvalues, c, (natural_runs(c, pvc2.NATURAL), delays)) for c in base.index]
lead = pd.DataFrame(pvc2.run_parallel(jobs, cells), index=base.index, columns=delays)''')
r2('sigmas=(0.03, 0.1, 0.3, 1.0)','sigmas=(0.1, 0.3, 1.0, 3.0)')
r2('''- **O4**, whether''','''  When nearly all of the 40 passed the first criterion, they hold no interval, and all ranks are used.
- **O4**, whether''')
open('/tmp/claude-1001/w/cells.py','w').write(c)
E
cd $TMPDIR/w; v/bin/python build.py test.ipynb cells.py && v/bin/python cmp.py ~/work/encore-registry/encore-registry/entries/touryan-2005 && PYTHONPATH=~/work/encore-registry/encore-registry/entries/touryan-2005 v/bin/python runner.py fig2e,fig3a,fig3b,fig5c,fig8,methods > out2.txt 2>&1; grep -nE 'took [0-9.]{4,}|Error|combin' out2.txt; date -u
```

```
Tue Dec 22 06:11:08 UTC 2026
030925.A.d04 15.35586667060852
4.561883962250768e-08 6.3185637106943915e-06 7.332849535357511e-06
040624.A.e05 14.060861110687256
3.65396504581339e-08 5.6252310121074345e-06 5.634497567630348e-06
148:##### took 11.2s
161:##### took 42.0s
252:54 combinations of cell, O2 reading and number of eigenvectors in 547 s
254:##### took 546.7s
649:##### took 126.2s
681:##### took 65.8s
Tue Dec 22 06:25:01 UTC 2026
Shell cwd was reset to
```

**Agent**

measure_all is still slow, so the bottleneck isn't where I assumed. I'm profiling one cell and one simulation instead of guessing, and reading the new outputs alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import os,sys,time,pickle,cProfile,pstats
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
sys.path.insert(0,sys.argv[1]); import pvc2 as p
R=pickle.load(open('prep.pkl','rb')); z=p.open_zip(); runs=p.load_runs(z); c='030715.A.a01'
mv={e:p.to_contrast(p.load_movie(z,e)[0]) for e in p.NATURAL}
cell=p.Cell(c,[r for r in runs if r['cell']==c and r['movie'] in mv],mv); p._JOBS['prep']=R
for f in (lambda:p.measure(cell,'continuous',2), lambda:p.simulate(mv['Equalpower_C1'],1,15,3,[p.model_gabor(135,.2,0),p.model_gabor(135,.2,1.57)])):
    pr=cProfile.Profile(); pr.enable(); f(); pr.disable(); pstats.Stats(pr).sort_stats('cumtime').print_stats(16)
E
v/bin/python prof.py ~/work/encore-registry/encore-registry/entries/touryan-2005 | grep -vE '^$' | cut -c1-130
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/cell 16/,/cell 24/p' out2.txt | cut -c1-200 | head -75; grep -n 'cell 5 ' out2.txt; sed -n '/cell 5 /,/cell 13/p' out2.txt | tail -20 | cut -c1-250
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/fig8e/,$p' out2.txt | cut -c1-200
```

```
837150 function calls (835510 primitive calls) in 1.566 seconds
   Ordered by: cumulative time
   List reduced from 362 to 16 due to restriction <16>
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    1.566    1.566 /tmp/claude-1001/w/prof.py:8(<lambda>)
        1    0.002    0.002    1.566    1.566 entries/touryan-2005/pvc2.py:705(m
      166    0.001    0.000    0.742    0.004 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/_lib/_util.py:650(inner)
      166    0.005    0.000    0.741    0.004 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_lsq/least_squares.
      166    0.001    0.000    0.667    0.004 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_lsq/trf.py:113(trf
      166    0.053    0.000    0.666    0.004 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_lsq/trf.py:206(trf
        1    0.002    0.002    0.655    0.655 entries/touryan-2005/pvc2.py:689(_
        8    0.000    0.000    0.643    0.080 entries/touryan-2005/pvc2.py:596(g
       16    0.001    0.000    0.617    0.039 entries/touryan-2005/pvc2.py:426(f
        1    0.192    0.192    0.605    0.605 entries/touryan-2005/pvc2.py:610(v
       84    0.003    0.000    0.350    0.004 entries/touryan-2005/pvc2.py:292(_
     1640    0.023    0.000    0.346    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_numdiff.py:288(app
     1640    0.002    0.000    0.341    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_differentiable_fun
     1640    0.003    0.000    0.328    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_differentiable_fun
     1474    0.007    0.000    0.322    0.000 /tmp/claude-1001/w/v/lib/python3.12/site-packages/scipy/optimize/_differentiable_fun
       84    0.159    0.002    0.306    0.004 entries/touryan-2005/pvc2.py:271(c
[... 21 more lines not kept]
```

```
##### cell 16 
prepared 40 cells and 8 variant cells in 39 s
##### took 42.0s
##### cell 18 claim:fig2e-two-significant-eigenvectors
35% cutoff, the claim's seed (paper: 25 cells, 4 with one, 18 with two, 3 with more):
                                 reading  cells  none  with_any  one  two  more  frac_one  frac_two  frac_more
  O2 continuous | interval 40  | repeats     36    17        19    3   12     4     0.158     0.632      0.211
O2 continuous | interval 40  | all cells     40    21        19    3   12     4     0.158     0.632      0.211
  O2 one        | interval 40  | repeats     36    16        20    5   12     3     0.250     0.600      0.150
O2 one        | interval 40  | all cells     40    18        22    6   13     3     0.273     0.591      0.136
  O2 continuous | interval all | repeats     36    29         7    1    6     0     0.143     0.857      0.000
O2 continuous | interval all | all cells     40    33         7    1    6     0     0.143     0.857      0.000
  O2 one        | interval all | repeats     36    26        10    2    2     6     0.200     0.200      0.600
O2 one        | interval all | all cells     40    29        11    3    2     6     0.273     0.182      0.545

Main reading under five seeds:
 seed_step  cells  none  with_any  one  two  more  frac_one  frac_two  frac_more
         0     36    17        19    3   12     4     0.158     0.632      0.211
      1000     36    16        20    3   12     5     0.150     0.600      0.250
      2000     36    17        19    3   11     5     0.158     0.579      0.263
[... 77 more lines not kept]
```

```
##### cell 59 claim:fig8e-no-suppressive-eigenvectors
Cells with a suppressive eigenvector by both criteria, and with eigenvalues below the first bound alone, under the claim's seed and four more:
           cutoff interval                         group  cells   both_criteria   below_first_bound
100% (continuous)       40 with significant eigenvectors     19 [1, 1, 4, 3, 2]     [5, 7, 6, 8, 7]
100% (continuous)       40            correlated repeats     36 [1, 1, 4, 3, 2]  [8, 10, 9, 12, 10]
100% (continuous)       40                           all     40 [1, 1, 4, 3, 2] [9, 11, 10, 13, 11]
100% (continuous)      all with significant eigenvectors     19 [1, 1, 3, 2, 2]     [5, 7, 6, 8, 7]
100% (continuous)      all            correlated repeats     36 [1, 1, 3, 2, 2]  [8, 10, 9, 12, 10]
100% (continuous)      all                           all     40 [1, 1, 3, 2, 2] [9, 11, 10, 13, 11]
 35% (continuous)       40 with significant eigenvectors     19 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
 35% (continuous)       40            correlated repeats     36 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
 35% (continuous)       40                           all     40 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
 35% (continuous)      all with significant eigenvectors     19 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
 35% (continuous)      all            correlated repeats     36 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
 35% (continuous)      all                           all     40 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
        35% (one)       40 with significant eigenvectors     19 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
        35% (one)       40            correlated repeats     36 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
        35% (one)       40                           all     40 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
        35% (one)      all with significant eigenvectors     19 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
        35% (one)      all            correlated repeats     36 [0, 0, 0, 0, 0]     [0, 0, 0, 0, 0]
[... 133 more lines not kept]
```

**Agent**

Found it: BLAS ran multithreaded inside each worker process. One cell takes 1.6 s when run alone. I'll pin the workers to one thread and rerun.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/touryan-2005; python3 - <<'E'
s=open('pvc2.py').read()
s=s.replace('''def run_parallel(jobs, cells=None, workers=4):
    """Run (function, cell name or None, extra arguments) jobs in forked processes that share the loaded images."""
''','''def _one_thread():
    from threadpoolctl import threadpool_limits
    threadpool_limits(1)


def run_parallel(jobs, cells=None, workers=4):
    """Run (function, cell name or None, extra arguments) jobs in forked processes that share the loaded images, each
    with one linear-algebra thread."""
''').replace('ProcessPoolExecutor(workers, mp_context=mp.get_context("fork"))','ProcessPoolExecutor(workers, mp_context=mp.get_context("fork"), initializer=_one_thread)')
open('pvc2.py','w').write(s)
c=open('/tmp/claude-1001/w/cells.py').read()
c=c.replace('''print("Log fields:", fields)''','''print("Log fields:", ", ".join(fields))
print("\\\\nCells deposited with natural images:", len(cells) + len(early), "; in the paper: 25 complex cells")
print("  shown only stimuli whose contrast varies between images:", len(early))
print("  recorded after the paper was revised:", int((~info.in_time).sum()))
print("  left:", int(info.in_time.sum()), "; nothing marks which 25 the paper used")''')
c=c.replace('''Delay 1, the paper's 41.8 ms, gives the largest value in most cells, and the values at -1 (an image shown after the spike)
and 3 are flat, so spikes and images share a clock in the cells that respond. A cell without a rise at any delay does not
show its clock; none of those ends up with a significant eigenvector in the main analysis unless the table says so.''','''The values peak at delay 1, the paper's 41.8 ms, or at delay 0 (the image on screen at the spike) in most cells, and are low at
-1 (an image shown after the spike) and 3, so spikes and images share a clock in the cells that respond. The clock is not shown
for the cells listed last, where delay 1 is no higher than the reference delays; none of them has a significant eigenvector
in the main analysis below. The paper uses one delay for every cell, and so does this notebook, although some cells peak
at delay 0.''')
c=c.replace('''No run is deposited twice.''','''No run is deposited twice. Two pairs of folders at neighboring sites (040909.A.c06 and c07, 030704.A.g01 and g02) respond more
alike than other pairs; nothing in the files says whether they hold the same neuron, and each folder is counted as a cell.''')
open('/tmp/claude-1001/w/cells.py','w').write(c)
E
cd $TMPDIR/w; uv pip install -q -p v/bin/python threadpoolctl; v/bin/python build.py test.ipynb cells.py; time PYTHONPATH=~/work/encore-registry/encore-registry/entries/touryan-2005 v/bin/python runner.py > out3.txt 2>&1; grep -nE 'took [0-9.]{4,}|Error|combin| simulations in' out3.txt; diff <(grep -vE 'took|simulations in| in [0-9]+ s' out2.txt | sed -n '/cell 63/,/cell 75/p') <(grep -vE 'took|simulations in| in [0-9]+ s' out3.txt| sed -n '/cell 63/,/cell 66/p') | head -20; date -u
```

```
real	1m50.886s
user	6m14.471s
sys	0m24.514s
310:54 combinations of cell, O2 reading and number of eigenvectors in 29 s
312:##### took 29.2s
325:Smallest fraction of cells that meet both, over all 64 combinations of readings: 1.0
764:Smallest fraction below the bound over all 48 combinations of readings: 0.818
804:Over all 48 combinations: smallest fraction 0.714 ; largest p 0.0781
849:112 simulations in 25 s
885:##### took 25.1s
917:##### took 13.0s
1026:##### took 19.1s
38,68d37
< suppressive subunits: 30 ; dimensions they span: 30
<                      high  low40  low_all  low_first
< power sigma repeats                                 
< 1.65  0.1   2        11.0    1.0      1.0       30.0
<             3         7.0    0.0      0.0       41.0
<             4         8.0    0.0      0.0       44.0
<       0.3   2        18.0    0.0      0.0       16.0
[... 14 more lines not kept]
```

**Agent**

The full notebook now runs in under two minutes. Next I collect the numbers I still need for the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -vE 'took|simulations in| in [0-9]+ s|run time' out2.txt > a; for t in fig2e-two fig2e-one fig3a-gabor fig3a-quad fig3b-pol fig3b-exp fig5c fig8e fig8bc fig8d methods; do diff -q <(sed -n "/claim:$t/,/##### cell/p" a) <(grep -vE 'took|simulations in| in [0-9]+ s|run time' out3.txt| sed -n "/claim:$t/,/##### cell/p") >/dev/null && echo same $t || echo DIFF $t; done; sed -n '/claim:figs2/,/Four more/p' out3.txt; sed -n '/claim:figs1/,/Three rep/p' out3.txt | grep -E ' 40 |projection' ; sed -n '/claim:fig2d/,/took/p' out3.txt | tail -5; grep -A12 'finding-no-cell' out3.txt | cut -c1-900; sed -n '/claim:fig5c/,/Five/p' out3.txt | grep -c False; sed -n '/claim:fig3a-quad/,/Five/p' out3.txt|grep -c 'False *False'
sed -n '/claim:fig8d/,/took/p' out3.txt | tail -5
(cd ~/work/encore-registry/encore-registry; sed -n 691,704p tools/entry.py; ls questions/README.md && head -30 questions/README.md; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/fouke-2025-01.yaml'));print(d.keys());print(yaml.safe_dump(d['findings'][:3],width=150))")
```

```
same fig2e-two
same fig2e-one
same fig3a-gabor
same fig3a-quad
same fig3b-pol
DIFF fig3b-exp
DIFF fig5c
same fig8e
same fig8bc
DIFF fig8d
same methods
##### cell 72 claim:figs2-second-criterion-reduces-false-positives
Mean false positives per simulation by the first criterion alone and by both, and how often the true subunits are found:
                          simulations  fp_first  fp_both  two_or_more  exactly_two  projection_median  projection_min
rate o2         interval                                                                                             
2    continuous 40                 20     28.45     5.95          1.0          0.0              0.973           0.957
                all                20     28.45     5.25          1.0          0.0              0.973           0.962
     one        40                 20     21.95     4.80          1.0          0.0              0.951           0.937
                all                20     21.95     5.15          1.0          0.0              0.952           0.938
15   continuous 40                 20     32.45     6.45          1.0          0.0              0.983           0.976
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for t in fig3b-exp fig5c fig8d; do diff <(sed -n "/claim:$t/,/##### cell/p" a) <(grep -vE 'took|simulations in| in [0-9]+ s|run time' out3.txt| sed -n "/claim:$t/,/##### cell/p"); done | head -30; sed -n '/claim:fig3b-exp/,/took/p' out3.txt | head -32;  sed -n '/claim:fig5c/,/Five/p' out3.txt | head -8;  sed -n '/claim:fig5b/,/Five/p' out3.txt | head -5; sed -n '/claim:fig3b-pol/,/took/p' out3.txt | tail -5; sed -n '/claim:fig6b/,/Five/p' out3.txt | head -9; sed -n '/claim:fig3a-quad/,/Five/p' out3.txt | grep 'interval 40  | repeats'
```

```
80c80
< ##### cell 47 claim:fig5c-orientation-tuning-stable
---
> ##### cell 44 claim:fig5b-subregions-widen-at-low-cutoff
70c70
< ##### cell 59 claim:fig8e-no-suppressive-eigenvectors
---
> ##### cell 50 claim:fig5d-spatial-frequency-bias
32c32
< ##### cell 75 claim:methods-spatiotemporal-same-profile
---
> ##### cell 69 claim:figs1-normalization-needed
##### cell 41 claim:fig3b-exponent
Choices are the bins (O5) and what is averaged: all fits, or each cell's mean. at_bound: fits that ended at the limits 0.05 or 10
               choice  n  mean   sd  sem  median  min  max  at_bound  in_tol
    ('width', 'fits') 82  1.86 1.07 0.12    1.54 0.47 5.52         0    True
   ('width', 'cells') 19  1.88 0.60 0.14    1.72 1.18 3.32         0    True
   ('number', 'fits') 82  1.71 0.59 0.07    1.56 0.73 4.47         0    True
  ('number', 'cells') 19  1.71 0.33 0.07    1.57 1.27 2.33         0    True
 ('weighted', 'fits') 82  1.69 0.53 0.06    1.61 0.79 4.22         0    True
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
c=open('cells.py').read()
def r(a,b):
    global c
    assert a in c,a
    c=c.replace(a,b)
r('found=(k == 2) and min(pr) >= 0.9))','found=k >= 2 and min(pvc2.projection(e, o["top"][:2]) for e in excite) >= 0.9))')
r('print("projection: smaller of the two subunits\' projections on the significant eigenvectors; top_two: on the two leading eigenvectors, significant or not")','print("projection: smaller of the two subunits\' projections on all significant eigenvectors; top_two: on the two leading ones, significant or not;")\nprint("found: at least two are significant and the two leading ones span both subunits (projection at least 0.9)")')
r('seeds of five in which exactly two are significant and both projections are at least 0.9','seeds of five in which the subunits are found')
R={}
R['fig2e-two-significant-eigenvectors']='''**Result: partially reproduced, on an assumption about the second criterion.** Of 36 cells, 19 have a significant eigenvector, and 12 of
those (0.63) have two: the most common number and more than half, but below the 0.72 +/- 0.072 of the claim. With the interval taken
over the 40 largest eigenvalues, both readings of O2 and of O4 give the same outcome (0.59 to 0.63). Over all ranks only 7 to 11 cells have any;
two then holds for 0.86 of them with the continuous scale and for 0.18 to 0.20 with the other. Over five seeds the fraction is 0.55 to 0.65, and the
0.65 is just inside the tolerance, so the outcome depends on the seed. The 17 cells without a significant eigenvector are left out, as in the
paper's Figure 2E. The files do not mark simple cells, so all cells are taken as complex; without the one cell whose linear RF is
beyond control the fraction is 0.61.'''
R['fig2e-one-or-more-than-two']='''**Result: partially reproduced, on the same assumption.** Three of 19 cells (0.16) have one significant eigenvector, as in the claim, and four (0.21)
have more than two, above the 0.12 +/- 0.04 expected. With the other reading of O2 it is the reverse: 0.25 with one and 0.15 with more. No
reading has both values in tolerance, and with the interval over all ranks and that reading of O2 neither is. The five seeds agree.'''
R['fig2c-oriented-on-off-subregions']='''**Result: reproduced.** In all 19 cells the derived bandwidth is below 90 degrees (median about 30, largest 52) and the profiles of the first two
significant eigenvectors have a positive and a negative lobe. The same holds for every cell under every reading.'''
R['fig2d-linear-rf-no-structure']='''**Result: reproduced.** In 18 of 19 cells the linear RF stays within the mean + 10 SD of random spike trains, and at least 0.95 of the cells do under
every reading and seed. The exception is 030709.A.b02 (13.9 SD). The limit is lenient: three cells are beyond 5 SD and seven beyond 3 SD, so
some linear RFs hold a weak signal.'''
R['fig3a-gabor-profiles']='''**Result: reproduced.** In the 12 cells with two significant eigenvectors, Gabor functions explain a median of 0.99 of the variance of the summed profiles
and 0.97 of the cuts, and the two frequencies differ by at most 10% of their mean. Every reading and seed meets the criterion; the largest
difference in any of them is 18%.'''
R['fig3a-quadrature-phase']='''**Result: reproduced, on an assumption about the signs.** The mean phase difference is 85.9 degrees with the signs as computed (84.8 to 86.1 over the
readings of the profile and of the phase), within 89.5 +/- 5.8. The sign of an eigenvector is arbitrary: over all sign choices the mean runs from 83.8
to 96.2, and 99% of random sign choices fall in the tolerance (85% for the cuts). The spread over cells is larger than the paper's: SD 9.9
for the summed profiles and 13.1 for the cuts, against 5.8. Because a flipped sign turns d into 180 - d, a mean near 90 is a weak test; the
per-cell values, all but one within 10 degrees of 90 for the summed profiles, say more.'''
R['fig3b-polarity-invariant-response']='''**Result: reproduced.** All 82 fits of the 19 cells increase with contrast at both polarities, with either kind of bin and with weighted fits, and under
all five seeds. Without the fit, the mean rate beyond a contrast of 0.02 is above the rate in the middle bin on 81 of 82 sides. Only the
reading with the unit scale beyond the cutoff and the interval over all ranks has one cell with a decreasing fit.'''
R['fig3b-exponent']='''**Result: reproduced.** The mean exponent is 1.86 over fits and 1.88 over cells with equal-width bins, and 1.71 for both with equal-number bins, all within 1.65 +/- 0.35.
The spread over cells is 0.60 and 0.33 (SD). The equal-width mean is pulled up by a few steep fits (up to 5.5; the median is 1.54). It leaves the
tolerance only for some averages when the interval of the second criterion covers all ranks (up to 2.13), so the outcome rests on that assumption.'''
R['fig5b-subregions-widen-at-low-cutoff']='''**Result: reproduced.** From a cutoff of 60% to 40% to 20% the median subregion width grows from 1.87 to 2.19 to 2.85 pixels and the envelope from 1.82 to
2.21 to 2.79 pixels (summed profiles). All 19 cells have wider subregions at 20% than at 60%, and 18 a larger envelope. Every reading and seed
agrees.'''
R['fig5c-orientation-tuning-stable']='''**Result: reproduced.** The median change in preferred orientation from the 60% to the 20% cutoff is 3.0 to 3.4 degrees over the readings of the
grating, under the 3.6 degree limit, and every other reading and seed is under it too. The margin is small and the change is not slight in every cell: seven of 19
change by more than 10 degrees with the first reading, the largest by 32.'''
R['fig5d-spatial-frequency-bias']='''**Result: reproduced.** The median peak frequency falls from 0.31 cycles per pixel at 60% to 0.26 at 40% and 0.18 at 20%, and it is lower at 20% than at 60%
in all 19 cells. Every reading and seed agrees. The comparison with measured tuning cannot be made.'''
R['fig6a-prediction-below-upper-bound']='''**Result: reproduced.** In all 19 cells the prediction for the last 1000 images correlates with the response less (median 0.10) than the upper bound from all images allows
(median 0.29). At least 17 of 19 lie below it with the other validation images and with the bound from the 1000 images, and at least 0.82 of the cells
under every reading. For cells with an odd number of repeats the bound is for two repeats, which makes it lower than it should be and the test harder to pass.'''
R['fig6b-eigenvectors-beat-linear-rf']='''**Result: reproduced.** On the last 1000 images the eigenvector prediction is better than the linear RF in 17 of 19 cells (Wilcoxon p = 7.3e-05), and in 16 to 19 of 19 with
the other readings of O8 and O9 (p from 3.8e-06 to 2.1e-04). The paper's p < 0.0001 is met by five of the six. With the interval over all ranks only seven cells are left, and
one choice of validation images then gives p = 0.078, so the outcome rests on that assumption.'''
R['fig8e-no-suppressive-eigenvectors']='''**Result: not reproduced.** One cell, 030702.A.a03, has a suppressive eigenvalue that passes both criteria at the 100% cutoff, with either interval and under all five
seeds. It fires at 87 spikes/s, far more than the paper's 23 spikes/s example, and nothing says it was in the paper's sample. In the other 39 cells none passes with the claim's seed, but
one to three more do with other seeds. In nine cells some eigenvalues are below the first bound alone. At the 35% cutoff no eigenvalue of any cell is below it. So the absence
holds for nearly all cells but not, as the paper says, for all.'''
R['fig8bc-simulated-suppression-needs-spikes']='''**Result: blocked, methods underspecified.** The outcome depends on values the paper does not give. The suppressive subunits are significant at 15 spikes/s in all 24
settings, as two or more eigenvectors. At 2 spikes/s they are missed in 8 settings, all with sigma at 1 or 3 times the mean suppressive drive, and
found in the 16 others, including all with stronger suppression (sigma 0.1 or 0.3). Exactly two at 15 and none at 2, the paper's result, comes out in 7 of 24.
The direction agrees with the paper, but nothing in it favors one sigma over another.'''
R['fig8d-many-suppressive-subunits-missed']='''**Result: blocked, methods underspecified.** It depends on the previous claim, and its own result varies in the same way: with 30 suppressive subunits none is significant in 14 of 24 settings, and
one to four are in the other ten. Among the 18 settings in which the two-subunit model gives two at 15 spikes/s, the 30-subunit model gives none in 12.
Spreading the suppression makes it harder to find, as the paper says, but whether it is missed depends on sigma and on the shapes of the 30 subunits, which are
not given.'''
R['figs1-normalization-needed']='''**Result: partially reproduced, on an assumption about the cutoff.** Without normalization no eigenvector is significant, and the two leading ones do not contain the model's
subunits (projection at most 0.03). With it the subunits are recovered: at the 35% cutoff the two leading eigenvectors span them (0.94 to 0.97). At 100%, which the
paper's text suggests for Figure S1 because it cites the figure before it introduces the cutoff, they fall short of 0.9 (0.87 to 0.89 at 15 spikes/s, 0.78 to 0.82 at 2). In every normalized
analysis more than two eigenvectors are significant (4 to 11), the false positives of the next claim.'''
R['figs2-second-criterion-reduces-false-positives']='''**Result: reproduced.** The first criterion alone gives 22 to 32 false positives per simulation, and both together 5 to 7. The two true subunits are kept in every one: at least two
eigenvectors are significant, and the subunits' projection on them is at least 0.94. Both rates, both readings of O2 and both intervals agree, as do the four
other seeds. Even both criteria leave some false positives here; no simulation gave exactly two.'''
R['methods-spatiotemporal-same-profile']='''**Result: reproduced, on assumptions, and only just.** In the ten cells with the highest repeat correlation, the spatial eigenvectors have a median absolute correlation of 0.91 with
their best match in the spatiotemporal analysis (0.94 for the first two of each cell). It is 0.87 with the other reading of O2 and 0.86 under the four other seeds, below the
0.9 limit, so the outcome depends on both. The span of the spatiotemporal eigenvectors contains most of each spatial one (median 0.95): often the same subspace is found with its
axes turned.'''
for k,v in R.items(): r('md("RESULT:'+k+'")',"md('''\n"+v+"\n''')")
hdr="""
md('''
# Reproducing Touryan, Felsen and Dan (2005) from CRCNS pvc-2

**Paper.** Touryan J, Felsen G, Dan Y (2005). Spatial structure of complex cell receptive fields measured with natural images. *Neuron*
45, 781-791. [doi:10.1016/j.neuron.2005.01.029](https://doi.org/10.1016/j.neuron.2005.01.029). The claims file was written from the version of record, without the two supplementary
figures.

**Dataset.** [CRCNS pvc-2](https://crcns.org/data-sets/vc/pvc-2), [doi:10.6080/K0KW5CXR](https://doi.org/10.6080/K0KW5CXR), read from the public bucket `crcnsarchive`. CRCNS does not version its data sets, so the version is recorded
as `unversioned`: the one published copy. The next cell prints the archive's MD5 sums, so that a later change can be detected; the
analysis reads `crcns-pvc2.zip` (676d4a9135d749e4657e1f4dda007347).

**What it holds.** Spike times of 48 cells for natural images and, for some, for images with random phase or a flat spectrum, with the stimuli. It has no
grating responses of these cells and no random stimuli matched to the natural images in contrast, so the claims on measured tuning
(Figure 4B) and on Figure 7 are blocked.

| Claim | Status |
|---|---|
| fig2e-two-significant-eigenvectors | tested |
| fig2e-one-or-more-than-two | tested |
| fig2c-oriented-on-off-subregions | tested |
| fig2d-linear-rf-no-structure | tested |
| fig3a-gabor-profiles | tested |
| fig3a-quadrature-phase | tested |
| fig3b-polarity-invariant-response | tested |
| fig3b-exponent | tested |
| fig4b-preferred-orientation, fig4b-tuning-bandwidth, fig4-tuning-curve-dot-product | blocked, data missing |
| fig5b-subregions-widen-at-low-cutoff | tested |
| fig5c-orientation-tuning-stable | tested |
| fig5d-spatial-frequency-bias | tested |
| fig6a-prediction-below-upper-bound | tested |
| fig6b-eigenvectors-beat-linear-rf | tested |
| fig7-firing-rate-not-different, fig7-burst-fraction-not-different, fig7-signal-to-noise-higher-natural, fig7-success-rate, fig7c-preferred-orientation-agrees, fig7c-spatial-frequency-depends-on-cutoff, fig7-linear-rf-no-structure | blocked, data missing |
| fig8e-no-suppressive-eigenvectors | tested |
| fig8bc-simulated-suppression-needs-spikes, fig8d-many-suppressive-subunits-missed | simulated here; blocked, methods underspecified |
| figs1-normalization-needed, figs2-second-criterion-reduces-false-positives | tested on simulated cells |
| methods-spatiotemporal-same-profile | tested |

M1 to M5 and O1 to O10 below are the method items and open details listed at the top of the claims file.
''')
"""
summ="""
md('''
## Summary

| Claim | Outcome |
|---|---|
| Most cells have two significant eigenvectors | Partially reproduced (assumption; depends on the seed) |
| A few have one, a few more than two | Partially reproduced (assumption) |
| Eigenvectors have oriented ON and OFF subregions | Reproduced |
| The linear RF shows no structure | Reproduced |
| Profiles are Gabor functions of similar frequency | Reproduced |
| Phase difference of about 90 degrees | Reproduced (assumption) |
| Rate increases with contrast at both polarities | Reproduced (assumption) |
| Mean exponent 1.65 | Reproduced (assumption) |
| Derived against measured orientation tuning, Figure 4 (three claims) | Blocked: data missing |
| Subregions and envelope widen at a low cutoff | Reproduced |
| Orientation tuning changes little with the cutoff | Reproduced |
| Spatial frequency tuning is biased low at a low cutoff | Reproduced |
| Predictions stay below the upper bound | Reproduced |
| Eigenvectors predict better than the linear RF | Reproduced (assumption) |
| Natural against contrast-matched random stimuli, Figure 7 (seven claims) | Blocked: data missing |
| No suppressive eigenvector in any cell | Not reproduced |
| Simulated suppression, Figure 8B to 8D (two claims) | Blocked: methods underspecified |
| Normalization is needed (simulation) | Partially reproduced (assumption) |
| The second criterion reduces false positives (simulation) | Reproduced |
| Spatiotemporal analysis gives the same profiles | Reproduced (assumption; depends on the seed) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**The main assumption.** The interval of the second significance criterion is taken over the 40 largest eigenvalues, the ones Figure 2A shows. With all
143 ranks few cells have a significant eigenvector. The choice was made after seeing that, so it is not blind to the result. The structure
of the eigenvectors, their contrast responses, the effect of the cutoff and the predictions are much the same under every reading; the counts of Figure 2E are not.

**Differences from the paper.** The deposit does not say which 25 cells the paper used. The sample here is every cell with the single-contrast natural
stimuli, recorded before the paper was revised, firing at 1 spike/s or more, with correlated repeats: 36 cells, 19 of them with a significant eigenvector. Simple cells could not be
excluded. Five cells have five repeats of an ensemble where the paper states two to four.

**The dataset.** It lacks the grating tuning of the 2D cells, the contrast-matched random stimuli and their responses, and the stimulus of four repeated runs
(`Equalpower_Rep1`). It does not identify animals, cell classes or the paper's sample. Some log files name another file than the one they
belong to.
''')
"""
open('cells.py','w').write(hdr+c+summ)
E
grep -c RESULT cells.py; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2\&prefix=pvc-2/ >/dev/null; cd ~/work/encore-registry/encore-registry; grep -rn "pvc-2" targets/crcns.json docs papers queue --include=* 2>/dev/null | head; grep -n "K0" targets/crcns.json | head; date -u
```

Result: the fetched text is not kept.

**Agent**

I typed the dataset DOI from memory, so I'm checking it against the registry's list before it goes in the record.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 2705,2745p targets/crcns.json; cat papers/match/crcns-pvc-2.yaml | head -30; ls entries | grep crcns | head; grep -l "archive: crcns" attempts/*.yaml | wc -l; sed -n 1,70p schemas/entry.schema.json; grep -n '"required"' -A14 schemas/attempt.schema.json | head -40
```

```
"title": "Neural correlates, computation and behavioural impact of decision confidence",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "pvc-2",
   "name": "Extracellular recording from cells in cat primary visual cortex",
   "url": "http://crcns.org/data-sets/vc/pvc-2",
   "doi": "10.6080/K0RN35SV",
   "published_version": null,
   "asset_count": 3,
   "size_gb": 0.08,
   "data_standards": [
    "compressed archives"
   ],
   "species": [
[... 156 more lines not kept]
```

**Agent**

The DOI I'd recalled was wrong. The registry lists 10.6080/K0RN35SV, so I'm using that. Next I write the entry files and the attempt record, then lock and run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/K0KW5CXR/K0RN35SV/g; s#https://crcns.org/data-sets/vc/pvc-2#http://crcns.org/data-sets/vc/pvc-2#' $TMPDIR/w/cells.py
E=entries/touryan-2005
cat > $E/entry.yaml <<'Y'
schema_version: 1
name: touryan-2005
type: reproduction
title: Complex cell receptive fields from natural images in cat V1 (Touryan et al. 2005)
description: Tests the findings of Touryan, Felsen and Dan (2005) on CRCNS data set pvc-2, which holds
  the spike times of 48 cat V1 cells shown natural images, with the images. It runs the paper's modified
  spike-triggered correlation analysis, counts the significant eigenvectors of each cell, and tests
  their structure, contrast responses, dependence on the normalization cutoff and predictions, with
  simulated cells for the paper's model claims. The measured grating tuning (Figure 4) and the
  contrast-matched random stimuli (Figure 7) are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_touryan_2005.ipynb
  title: Reproducing Touryan, Felsen and Dan (2005) from CRCNS pvc-2
  runtime_minutes: 3
helpers:
- pvc2.py
related:
- id: crcns:pvc-2/unversioned
  relation: uses_data
- id: doi:10.1016/j.neuron.2005.01.029
  relation: reproduces
Y
printf '%s\n' aiohttp fsspec matplotlib numpy pandas requests scipy threadpoolctl > $E/requirements.in
cat > $E/README.md <<'Y'
# Touryan, Felsen & Dan (2005) from CRCNS pvc-2

Tests the findings of [Touryan, Felsen and Dan (2005)](https://doi.org/10.1016/j.neuron.2005.01.029) on
[CRCNS:pvc-2](https://doi.org/10.6080/K0RN35SV), which holds spike times of 48 cat V1 cells shown natural images, with
the images. The main sample is 36 cells, and 19 of them have a significant eigenvector.

| Claim | Outcome |
|---|---|
| Most cells have two significant eigenvectors (18 of 25) | Partially reproduced (12 of 19) |
| A few have one (4 of 25), a few more than two (3 of 25) | Partially reproduced (3 and 4 of 19) |
| The eigenvectors have oriented ON and OFF subregions | Reproduced |
| The linear RF shows no structure | Reproduced |
| Profiles are Gabor functions of similar frequency | Reproduced |
| Phase difference of about 90 degrees | Reproduced |
| Rate increases with contrast at both polarities | Reproduced |
| Mean exponent 1.65 | Reproduced |
| Subregions and envelope widen at a low cutoff | Reproduced |
| Orientation tuning changes little with the cutoff | Reproduced |
| Spatial frequency tuning is biased low at a low cutoff | Reproduced |
| Predictions stay below the upper bound | Reproduced |
| Eigenvectors predict better than the linear RF | Reproduced |
| No suppressive eigenvector in any cell | Not reproduced (1 of 40 cells has one) |
| Spatiotemporal analysis gives the same profiles | Reproduced, only just |
| Simulation: normalization is needed | Partially reproduced |
| Simulation: the second criterion reduces false positives | Reproduced |
| Simulation: suppressive subunits and firing rate (two claims) | Blocked: methods underspecified |
| Derived against measured grating tuning, Figure 4 (three claims) | Blocked: data missing |
| Natural against contrast-matched random stimuli, Figure 7 (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The counts of significant eigenvectors rest on an assumption: the interval of the paper's second criterion is taken
over the 40 largest eigenvalues, those its Figure 2A shows. It was chosen after a first run over all ranks gave
few cells with any. Every claim is shown under both readings.

Checks made: the images' number, size, contrast and mean against the paper; the length of every run against the image
duration in its log; spike order; that the spikes follow the images at the paper's delay; that no run is deposited twice.

- `reproduce_touryan_2005.ipynb`: the analysis. It takes about three minutes on four processors.
- `pvc2.py`: loading the logs, spikes and stimuli, the spike-triggered analysis with its significance criteria,
  derived tuning, Gabor fits, predictions and model cells. Other notebooks on this data set can import it.

The attempt record is [`attempts/touryan-2005-01.yaml`](../../attempts/touryan-2005-01.yaml).
Y
cd $TMPDIR/w && v/bin/python build.py ~/work/encore-registry/encore-registry/$E/reproduce_touryan_2005.ipynb cells.py
cat > att.py <<'PY'
import yaml
NB='reproduce_touryan_2005.ipynb'
SEL="All deposited cells are taken as complex, as the files do not give the cell class. The sample is the 36 cells with single-contrast natural stimuli, recorded before the paper's revision date, at 1 spike/s or more and with correlated repeats, not the paper's 25, which are not marked."
RANK="Assumption. The interval of the second criterion is taken over the 40 largest eigenvalues. The paper takes it from the eigenvalues that did not pass the first criterion, '(points between the dashed lines in Figure 2A)' (page 790), and Figure 2A shows 'The 40 largest eigenvalues' (legend). It does not say that the other ranks are left out. The choice was made after a first run over all 143 ranks gave few cells with a significant eigenvector. Both readings are shown."
O2="The components beyond the cutoff keep the scale at the cutoff (O2 reading b) in the main result, as Figure 5A shows the power falling smoothly from the edge of the normalized range. The unit scale is shown."
Q1="Question for the authors. Over which eigenvalue ranks were the mean and SD of the neighbor differences taken, and how were the components beyond the cutoff scaled?"
D="Rests on the cells selected in fig2e-two-significant-eigenvectors and its reading of the second criterion; every reading gives the same outcome."
o=[]
def a(claim,outcome,notes,dev=(),measured=None,assumed=False,seed=False,blocked=None,nb=True):
    d=dict(claim=claim,outcome=outcome)
    if blocked: d['blocked_by']=blocked
    if nb: d['notebook']=NB; d['output']='claim:'+claim
    if measured: d['measured']=measured
    if assumed: d['assumed']=True
    if seed: d['seed_sensitive']=True
    d['notes']=notes
    if dev: d['deviations']=list(dev)
    o.append(d)
a('fig2e-two-significant-eigenvectors','partially_reproduced',
 "Of 36 cells, 19 have a significant eigenvector and 12 of them (0.632) have two, the most common number and more than half, below the tolerance (0.648 to 0.792). With the interval over 40 ranks the fraction is 0.59 to 0.63 under every reading of O2 and O4. Over all ranks it is 6 of 7 cells (0.857) with the continuous scale and 2 of 10 or 2 of 11 with the unit scale, which would be not reproduced. Under the five seeds it is 0.632, 0.600, 0.579, 0.550 and 0.650; the last is within tolerance. At a 60% cutoff it is 0.533. Without the one cell whose linear RF is beyond control it is 0.611. "+Q1,
 [RANK,O2,SEL,"O4 names a correlation with p < 0.05 and not how pairs of repeats are combined. The mean over pairs is tested against its SD for independent repeats.","Five cells have five repeats of an ensemble; the paper states two to four."],[0.632],True,True)
a('fig2e-one-or-more-than-two','partially_reproduced',
 "Three of 19 cells (0.158) have one, within tolerance, and four (0.211) more than two, above it. With the unit scale beyond the cutoff it is 5 of 20 (0.25) and 3 of 20 (0.15). No reading has both in tolerance; over all ranks with the unit scale neither is. The five seeds give 0.150 to 0.158 and 0.200 to 0.300. "+Q1,[RANK,O2,SEL],[0.158,0.211],True)
a('fig2c-oriented-on-off-subregions','reproduced',"In all 19 cells the derived bandwidth is below 90 degrees (median 28 to 30, largest 52) and the profiles have a positive and a negative lobe. It holds for every cell under all 64 combinations of readings.",[D,SEL,"A lobe counts from 20% of the profile's largest value, a choice made here."])
a('fig2d-linear-rf-no-structure','reproduced',"The linear RF is within the mean + 10 SD of random spike trains in 18 of 19 cells, and in at least 95% under every reading and in 18 of 19 under every seed. The exception is 030709.A.b02 (13.9 SD). Three cells are beyond 5 SD and seven beyond 3 SD.",[D,SEL])
a('fig3a-gabor-profiles','reproduced',"In the 12 cells with two significant eigenvectors the median variance explained is 0.992 (summed profiles) and 0.966 (cuts), and the two frequencies differ by at most 10.4% of their mean. All readings and seeds meet the criterion; the largest difference in any is 17.8%.",[D,SEL])
a('fig3a-quadrature-phase','reproduced',"Mean 85.9 degrees with the signs as computed (summed profile, shared center); 86.1, 84.8 and 84.9 with the other readings of the profile and phase origin. Over all sign choices the mean runs from 83.8 to 96.2 (79.6 to 100.4 for the cuts), and 99% of random sign choices are within tolerance (85% for the cuts). The SD over cells is 9.9 (13.1 for the cuts), larger than the paper's 5.8. As a flipped sign turns d into 180 - d, a mean near 90 is a weak test. Under the seeds the mean is 85.7 to 86.1 for the summed profiles; for the cuts one seed gives 82.8, outside. Question for the authors. Which sign convention was used for the eigenvectors, and what was the phase measured from?",
 ["Assumption. The signs are those the eigenvector routine returns, as the claims file asks; the paper gives no convention, and some sign choices put the mean outside the tolerance.",RANK,SEL],[85.9],True)
a('fig3b-polarity-invariant-response','reproduced',"All 82 fits of 19 cells have b > 0 and g > 0, with equal-width, equal-number and weighted bins, and under all five seeds. The mean rate beyond a contrast of 0.02 exceeds that of the middle bin on 81 of 82 sides (0.99 to 1.68 times). With the interval over all ranks and the unit scale, one of 10 or 11 cells has a decreasing fit with equal-number bins (partially reproduced). "+Q1,[RANK,O2,SEL],None,True)
a('fig3b-exponent','reproduced',"Mean 1.86 over 82 fits (SD 1.07, median 1.54) and 1.88 over 19 cells (SD 0.60) with equal-width bins; 1.71 for both with equal-number bins (SD over cells 0.33). The seeds give 1.83 to 1.88. With the interval over all ranks some averages leave the tolerance (2.00 to 2.13). "+Q1,[RANK,O2,SEL,"The exponent is limited to 0.05 to 10 for the fit; no fit of the main reading ends at a limit."],[1.86],True)
MT="The data set holds no grating responses for the 48 cells shown natural images. Its tuning files belong to the 61 cells of the 1D white noise part, and no cell is in both. The logs keep the settings of the last tuning test (direction list, spatial frequencies) but no responses. The bucket holds no other file."
for c in ('fig4b-preferred-orientation','fig4b-tuning-bandwidth','fig4-tuning-curve-dot-product'): a(c,'blocked',MT,blocked='data_missing',nb=False)
a('fig5b-subregions-widen-at-low-cutoff','reproduced',"Median subregion width 1.87, 2.19 and 2.85 pixels and envelope SD 1.82, 2.21 and 2.79 pixels at 60%, 40% and 20% (summed profiles). At 20% all 19 cells have wider subregions than at 60% and 18 a larger envelope. All readings and seeds agree.",[D,SEL,"The number of eigenvectors is that found at 35%, at most two, at each cutoff."])
a('fig5c-orientation-tuning-stable','reproduced',"Median change from 60% to 20% of 3.23 degrees (2.96, 3.31 and 3.42 with the other grating readings), under the limit of 3.6. Every other reading and seed is under it. Seven of 19 cells change by more than 10 degrees, the largest by 32.",[D,SEL,"The number of eigenvectors is that found at 35%, at most two, at each cutoff."])
a('fig5d-spatial-frequency-bias','reproduced',"Median peak 0.313, 0.256 and 0.183 cycles per pixel at 60%, 40% and 20%; lower at 20% than at 60% in all 19 cells. All readings and seeds agree.",[D,SEL,"The measured tuning of Figure 5D is not in the data set and is not shown."])
a('fig6a-prediction-below-upper-bound','reproduced',"All 19 cells lie below the bound (median r 0.095 on the last 1000 images, median bound 0.287 from all images). With the first 1000 images or the bound from the 1000, 17 to 19 of 19 do. The smallest fraction under any reading is 0.82.",[D,SEL,"In cells shown two ensembles the block of 1000 images is held out of each.","The number of eigenvectors is that found on all images; the eigenvectors and response functions are recomputed without the held-out images."])
a('fig6b-eigenvectors-beat-linear-rf','reproduced',"Higher in 17 of 19 cells on the last 1000 images (p = 7.3e-05); 16 to 19 of 19 with the other readings of O8 and O9 (p from 3.8e-06 to 2.1e-04). The paper's p < 0.0001 is met in five of these six. With the interval over all ranks and the continuous scale (7 cells), the first 1000 images give 5 of 7 and p = 0.078. "+Q1,[RANK,O2,SEL],None,True)
RS="The data set holds no random stimuli matched to the natural images in contrast, which the paper made for each cell. Its other stimuli are of another kind (random phase with the natural power spectrum, natural phase with a flat spectrum), and its one white noise stimulus (EqualVarGWN) has no runs. The bucket holds no other file."
for c,x in (('fig7-firing-rate-not-different',''),('fig7-burst-fraction-not-different',''),('fig7-signal-to-noise-higher-natural',''),('fig7-success-rate',''),('fig7c-preferred-orientation-agrees',''),('fig7c-spatial-frequency-depends-on-cutoff',''),('fig7-linear-rf-no-structure'," The natural image half is tested for the whole sample in fig2d-linear-rf-no-structure; the 14 cells are not marked.")): a(c,'blocked',RS+x,blocked='data_missing',nb=False)
a('fig8e-no-suppressive-eigenvectors','not_reproduced',"At the 100% cutoff one cell of 40 (030702.A.a03) has a suppressive eigenvalue by both criteria, with the interval from the 40 smallest or from all ranks and under all five seeds. It fires at 87 spikes/s, and nothing says it was in the paper's sample; without it no cell has one at the claim's seed. The four other seeds give 1, 4, 3 and 2 cells (1, 3, 2 and 2 with all ranks). Nine cells have eigenvalues below the first bound alone. At the 35% cutoff no cell has any.",["The 40 smallest eigenvalues are those the right-hand panels of Figure 8 show. When nearly all of them are below the first bound they hold no interval, and all ranks are used.",SEL,"All 40 cells are tested, with and without excitatory eigenvectors; the subgroups give the same count."])
SQ="Question for the authors. What were the subunits' parameters, F, sigma, the spike generator and the amount of data in the model of Figure 8?"
SP=["The subunits' orientation, frequency (0.2 cycles per pixel) and size (SD 2.2 pixels) are read from the images of Figure 8A.","Sigma is varied over 0.1, 0.3, 1 and 3 times the mean suppressive drive; the paper gives no value."]
a('fig8bc-simulated-suppression-needs-spikes','blocked',"Simulated under 24 settings (two powers, four values of sigma, two to four repeats), and the outcome depends on them. At 15 spikes/s two or more suppressive eigenvectors are significant in all 24. At 2 spikes/s there are none in 8, all with sigma 1 or 3, and two in the other 16. Exactly two at 15 and none at 2, the claim, comes out in 7 of 24, and under the five seeds at three repeats in 2, 1, 0, 0 and 0 of 8. The paper gives no basis to choose sigma. "+SQ,SP,blocked='methods_underspecified')
a('fig8d-many-suppressive-subunits-missed','blocked',"Depends on fig8bc-simulated-suppression-needs-spikes. Simulated as well. No suppressive eigenvector is significant in 14 of 24 settings, and one to four are in the other ten; under the five seeds at three repeats 5, 6, 4, 4 and 4 of 8 settings have none. Of the 18 settings where the two-subunit model gives two at 15 spikes/s, 12 give none with 30 subunits. "+SQ+" What were the 30 suppressive subunits?",SP+["The 30 subunits are Gabors at five orientations, two phases and three positions."],blocked='methods_underspecified')
a('methods-spatiotemporal-same-profile','reproduced',"Median absolute correlation 0.913 over 24 eigenvectors of the ten cells with the highest repeat correlation. The four other seeds give 0.858, 0.858, 0.858 and 0.861, and the unit scale beyond the cutoff gives 0.866, all below 0.9. For the first two eigenvectors of each cell it is 0.939. The span of the spatiotemporal eigenvectors holds a median of 0.946 of each spatial one. Question for the authors. Which cells and how many frames were used, and how were the profiles compared?",
 ["Assumption. The subset, the three frames, the measure and the limit are the claims file's, as the paper gives none.","Each spatial eigenvector is compared with its best match among the same number of leading spatiotemporal eigenvectors, a choice made here.",RANK,O2,SEL],None,True,True)
a('figs1-normalization-needed','partially_reproduced',"Without normalization no eigenvector is significant, and the subunits' projection on the two leading ones is at most 0.03. At a 100% cutoff the two leading eigenvectors hold 0.87 to 0.89 of the weaker subunit at 15 spikes/s and 0.78 to 0.82 at 2, below the 0.9 limit. At 35% they hold 0.94 to 0.97, which would be reproduced. With normalization 4 to 11 eigenvectors are significant. Question for the authors. What cutoff and model cell does Figure S1 use?",
 ["Assumption. The 100% cutoff decides, as the text cites Figure S1 before it introduces the cutoff ('Practically, however, the above method needs to be further modified', page 789). The 35% cutoff is shown.","The two significant eigenvectors are read as the two leading ones, as more than two are significant.","The rates and repeats are those of Figure 8 and of the recordings; the paper gives none for Figure S1."]+SP[:1],None,True)
a('figs2-second-criterion-reduces-false-positives','reproduced',"Over 20 simulations at each rate the first criterion alone gives 22.0 to 32.5 false positives and both together 4.8 to 6.8. At least two eigenvectors are significant in every simulation, and the subunits' projection on them is at least 0.937. Both rates, both readings of O2, both intervals and the four other seeds agree. No simulation gave exactly two.",["The paper gives no number of simulations; 20 at each rate are used, with three repeats of one ensemble."]+SP[:1])
F=[
 dict(kind='data_missing',severity='major',notebook=NB,output='finding-no-grating-tuning',statement="The 48 cells shown 2D stimuli have no grating responses. All 133 tuning files belong to the 61 cells of the 1D part, and no cell is in both. The paper's comparison of derived and measured tuning (Figures 4 and 5) cannot be repeated, nor simple cells told from complex ones."),
 dict(kind='data_missing',severity='major',notebook=NB,output='finding-no-contrast-matched-random',statement="The random stimuli matched to the natural images in contrast (the paper's Random Stimulus Ensemble, 14 cells) and the responses to them are not in the data set, so Figure 7 cannot be tested. The one white noise stimulus file, EqualVarGWN_Movie_25hz.mat, was shown in no deposited run."),
 dict(kind='metadata_insufficient',severity='major',notebook=NB,output='finding-no-cell-class',statement="Nothing in the files gives the animal, whether a cell is simple or complex, or which cells the paper used. There are 48 cells with natural images against 25 in the paper; five were shown stimuli whose contrast varies between images, unlike the paper's, and three were recorded after the paper was revised, which leaves 40."),
 dict(kind='data_missing',severity='minor',notebook=NB,output='finding-rep1-stimulus-missing',statement="Four runs of cells 040304.A.f01 and 040304.A.f05 name the stimulus Equalpower_Rep1.mv, which is not among the stimulus files or in the documentation, so these runs cannot be analysed."),
 dict(kind='metadata_error',severity='minor',notebook=NB,output='finding-names-disagree',statement="In 11 runs the file name, the folder or the LogFile field of the log disagree. Three runs in folder 031022.A.a02 are named 031021.A.a02, and several logs name another run or stimulus set (for example sequence_C1 for a run on Equalpower_C3). The MovieList field is taken as the stimulus. Two of these logs (030704.A.g01, runs b and c) separate names from values with spaces, not null characters."),
 dict(kind='methods_unavailable',statement="Over which eigenvalue ranks were the mean and SD of the neighbor differences in the second significance criterion taken, the 40 that Figure 2A shows or all? With 40 ranks 19 of 36 cells have a significant eigenvector; with all, 7 do. And how were the eigenvectors beyond the normalization cutoff scaled? The number of significant eigenvectors depends on both."),
 dict(kind='methods_unavailable',statement="What sign convention was used for the eigenvectors, and from what point was the phase of the Gabor fits measured? The mean phase difference of 89.5 degrees depends on the signs, as a flip turns d into 180 - d."),
 dict(kind='methods_unavailable',statement="What were the parameters of the model cells of Figure 8 (subunits, F, sigma, spike generator, amount of data, the 30 suppressive subunits) and of Figures S1 and S2 (cutoff, model, number of simulations)? Whether suppressive subunits are missed at 2 spikes/s depends on sigma."),
 dict(kind='methods_unavailable',statement="Which cells, how many frames and what comparison were used for the full spatiotemporal analysis? The paper reports its result without data."),
]
rec=dict(schema_version=3,id='touryan-2005-01',datasets=[dict(archive='crcns',id='pvc-2',version='unversioned',doi='10.6080/K0RN35SV',relation='primary')],
 paper='doi:10.1016/j.neuron.2005.01.029',date='2026-12-22',entry='touryan-2005',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/50978592823')),
 outcomes=o,findings=F)
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
t=yaml.dump(rec,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-22'","date: 2026-12-22")
open('attempts/touryan-2005-01.yaml','w').write(t)
import collections; print(len(o),collections.Counter(x['outcome'] for x in o))
def walk(x):
    if isinstance(x,str):
        assert ': ' not in x and '\u2014' not in x and 'rather' not in x.lower(),x
    elif isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
walk(rec)
PY
uv pip install -q -p v/bin/python pyyaml; v/bin/python att.py; cd ~/work/encore-registry/encore-registry; grep -niE '—|\brather\b' $E/* attempts/touryan-2005-01.yaml | grep -v lock; python tools/entry.py lock $E 2>&1 | tail -3; (time python tools/entry.py all $E) 2>&1 | tail -25; date -u
```

```
29 Counter({'reproduced': 13, 'blocked': 12, 'partially_reproduced': 3, 'not_reproduced': 1})
grep: entries/touryan-2005/__pycache__: Is a directory
wrote touryan-2005/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-touryan-2005 in executed/touryan-2005/.venv/share/jupyter/kernels/registry-touryan-2005
0 error(s)
pass  reproduce_touryan_2005.ipynb  (277 s)

real	4m51.300s
user	15m49.447s
sys	0m45.897s
Tue Dec 22 06:34:40 UTC 2026
```

**Agent**

The checks and the run pass. Now I compare the executed outputs with the dev run the conclusions were written from, and check the specific numbers I quoted.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/ext.py <<'E'
import nbformat,sys,base64
nb=nbformat.read(sys.argv[1],4); n=0
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print('##### cell',' '.join(c.metadata.get('tags',[])))
    for o in c.outputs:
        if o.output_type=='stream' and o.name=='stdout': print(o.text,end='')
        elif o.output_type=='stream': print('STDERR',o.text[:500])
        elif 'data' in o and 'image/png' in o.data:
            open(f'{sys.argv[2]}/fig{n}.png','wb').write(base64.b64decode(o.data['image/png'])); n+=1
E
mkdir -p $TMPDIR/w/figs; $TMPDIR/w/v/bin/python $TMPDIR/w/ext.py executed/touryan-2005/reproduce_touryan_2005.ipynb $TMPDIR/w/figs > $TMPDIR/w/ex.txt; cd $TMPDIR/w; grep -c STDERR ex.txt
diff <(grep -vE '#####|in [0-9]+ s|run time' ex.txt) <(grep -vE '#####|in [0-9]+ s|run time' out3.txt) | head -60
sed -n '/claim:figs1/,/##### cell claim:figs2/p' ex.txt | tail -8
sed -n '/claim:fig5c/,/##### cell claim:fig5d/p' ex.txt | grep -c False
sed -n '/claim:fig6b/,/Five/p' ex.txt | tail -8; sed -n '/claim:fig6a/,/Five/p' ex.txt | head -9; ls figs
```

```
0
359c359
< 040304.A.f05    0.980    0.987   0.214   0.222    0.919    0.950   0.220   0.222
---
> 040304.A.f05    0.980    0.987   0.213   0.222    0.919    0.950   0.220   0.222
506c506
<   O2 one        | interval all | repeats  ('width', 'fits') 86  2.12 1.82 0.20    1.66 0.26 10.00         2   False
---
>   O2 one        | interval all | repeats  ('width', 'fits') 86  2.12 1.81 0.20    1.66 0.26 10.00         2   False
508c508
< O2 one        | interval all | all cells  ('width', 'fits') 88  2.13 1.81 0.19    1.66 0.26 10.00         2   False
---
> O2 one        | interval all | all cells  ('width', 'fits') 88  2.13 1.80 0.19    1.66 0.26 10.00         2   False
520c520
< O2 one        | interval 40  | all cells ('number', 'cells') 22  1.80 0.37 0.08    1.67 1.28 2.52         0    True
---
> O2 one        | interval 40  | all cells ('number', 'cells') 22  1.80 0.37 0.08    1.67 1.28 2.48         0    True
527,528c527,528
< O2 one        | interval all | all cells  ('number', 'fits') 88  1.65 0.81 0.09    1.49 0.05 5.40         2    True
< O2 one        | interval all | all cells ('number', 'cells') 11  1.76 0.36 0.11    1.67 1.38 2.52         2    True
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python tools/entry.py handover entries/touryan-2005 | tail -5; ls executed/touryan-2005/handover; git status --short | head; git check-ignore executed entries/touryan-2005/__pycache__; date -u; cd $TMPDIR/w/figs; ../v/bin/python -c "
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p,glob
f=sorted(glob.glob('fig?.png')+glob.glob('fig1?.png'),key=lambda s:int(s[3:-4])); print(len(f))
F,a=p.subplots(-(-len(f)//2),2,figsize=(18,4*(-(-len(f)//2))))
for x in a.ravel(): x.axis('off')
for x,g in zip(a.ravel(),f): x.imshow(p.imread(g)); x.set_title(g)
p.tight_layout(); p.savefig('all.png',dpi=60)"
```

```
wrote executed/touryan-2005/handover
pvc2.py
reproduce_touryan_2005.ipynb
touryan-2005.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
executed
entries/touryan-2005/__pycache__
Tue Dec 22 06:35:16 UTC 2026
9
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/figs/all.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; for t in "fig2e-two-significant-eigenvectors:rm" ; do :; done; sed -n '/claim:fig3b-exp/,/took/p' $TMPDIR/w/ex.txt | grep "interval all" | grep False | cut -c1-90; sed -n '/claim:fig3a-gabor/,/Per cell/p' $TMPDIR/w/ex.txt | awk '/seed|True/' | grep -c False; sed -n '/claim:fig2d/,/Five/p' $TMPDIR/w/ex.txt | head -12; sed -n '/finding-names/,/#####/p' $TMPDIR/w/ex.txt | grep -c '^folder'; sed -n '/claim:fig5d/,/Five/p' $TMPDIR/w/ex.txt | grep -c False; sed -n '/claim:fig5b/,/took/p' $TMPDIR/w/ex.txt | grep -c False; sed -n '/claim:fig2c/,/Largest/p' $TMPDIR/w/ex.txt | tail -5
```

```
O2 continuous | interval all | repeats  ('width', 'fits') 26  2.00 1.24 0.24    1.64 0.7
  O2 continuous | interval all | repeats ('width', 'cells')  7  2.05 0.75 0.28    1.80 1.2
O2 continuous | interval all | all cells  ('width', 'fits') 26  2.00 1.24 0.24    1.64 0.7
O2 continuous | interval all | all cells ('width', 'cells')  7  2.05 0.75 0.28    1.80 1.2
  O2 one        | interval all | repeats  ('width', 'fits') 86  2.12 1.82 0.20    1.66 0.2
O2 one        | interval all | all cells  ('width', 'fits') 88  2.13 1.81 0.19    1.66 0.2
  O2 continuous | interval all | repeats          ('first 1000', 'dot product')      7  0.
  O2 continuous | interval all | repeats ('first 1000', 'through its function')      7  0.
O2 continuous | interval all | all cells          ('first 1000', 'dot product')      7  0.
O2 continuous | interval all | all cells ('first 1000', 'through its function')      7  0.
  O2 one        | interval all | repeats upper half      5       32   0.702 0.286         
  O2 one        | interval all | repeats        all     10       43   0.721 0.286         
O2 one        | interval all | all cells upper half      6       35   0.661 0.286         
O2 one        | interval all | all cells        all     11       44   0.732 0.286         
0
##### cell claim:fig2d-linear-rf-no-structure
z: largest absolute pixel of the linear RF, in SDs above the mean of the random spike trains (10 is the limit)
                                 reading  cells  within  fraction  z_median  z_max
  O2 continuous | interval 40  | repeats     19      18      0.95      2.41  13.94
O2 continuous | interval 40  | all cells     19      18      0.95      2.41  13.94
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; E=entries/touryan-2005; sed -i 's/runtime_minutes: 3/runtime_minutes: 5/' $E/entry.yaml; sed -i 's/about three minutes on four/about five minutes on four/' $E/README.md; python tools/entry.py all $E 2>&1 | tail -3; python tools/entry.py handover $E | tail -1; $TMPDIR/w/v/bin/python $TMPDIR/w/ext.py executed/touryan-2005/reproduce_touryan_2005.ipynb $TMPDIR/w/figs > $TMPDIR/w/ex2.txt; diff $TMPDIR/w/ex.txt $TMPDIR/w/ex2.txt | grep -vE 'in [0-9]+ s|run time' | head; sed -n '/claim:fig5b/,/claim:fig5c/p' $TMPDIR/w/ex2.txt | grep -c False; tail -1 $TMPDIR/w/ex2.txt; rm -rf $E/__pycache__; ls $E; git status --short entries attempts claims questions; date -u
```

```
Installed kernelspec registry-touryan-2005 in executed/touryan-2005/.venv/share/jupyter/kernels/registry-touryan-2005
0 error(s)
pass  reproduce_touryan_2005.ipynb  (266 s)
wrote executed/touryan-2005/handover
208c208
---
297c297
---
823c823
---
1049c1049
---
0
Notebook run time so far: 4.3 minutes
README.md
entry.yaml
pvc2.py
reproduce_touryan_2005.ipynb
requirements.in
requirements.lock.txt
[... 3 more lines not kept]
```

**Agent**

The Touryan et al. (2005) attempt on CRCNS:pvc-2 is finished and handed over for verification; nothing is committed. Of 29 claims, 13 are reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. The entry passes `entry.py all` with 0 errors, and a second run gave the same numbers.

## 1. Outcomes

A = rests on an assumption, S = depends on the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2e-two-significant-eigenvectors | partial, A, S | 12 of 19 cells (0.63; paper 0.72) |
| fig2e-one-or-more-than-two | partial, A | 0.16 and 0.21 (paper 0.16 and 0.12) |
| fig2c-oriented-on-off-subregions | reproduced | 19 of 19 cells |
| fig2d-linear-rf-no-structure | reproduced | 18 of 19 within control |
| fig3a-gabor-profiles | reproduced | median variance explained 0.99; frequencies within 10% |
| fig3a-quadrature-phase | reproduced, A | 85.9 degrees, SD 9.9 (paper 89.5, SD 5.8) |
| fig3b-polarity-invariant-response | reproduced, A | 82 of 82 fits increase |
| fig3b-exponent | reproduced, A | 1.86 (paper 1.65 ± 0.35) |
| fig5b-subregions-widen-at-low-cutoff | reproduced | all 19 cells have wider subregions |
| fig5c-orientation-tuning-stable | reproduced | median 3.2 degrees (limit 3.6); 7 cells change by more than 10 |
| fig5d-spatial-frequency-bias | reproduced | all 19 cells shift lower |
| fig6a-prediction-below-upper-bound | reproduced | 19 of 19 cells |
| fig6b-eigenvectors-beat-linear-rf | reproduced, A | 17 of 19 cells, p = 7e-05 |
| fig8e-no-suppressive-eigenvectors | **not reproduced** | 1 of 40 cells has one; it fires at 87 spikes/s |
| methods-spatiotemporal-same-profile | reproduced, A, S | 0.913 (limit 0.9); 0.86 under the other four seeds |
| figs1-normalization-needed | partial, A | 0.78 to 0.89 at 100% cutoff, at most 0.03 without normalization |
| figs2-second-criterion-reduces-false-positives | reproduced | 22 to 32 false positives fall to 5 to 7 |
| fig8bc, fig8d (simulated suppression) | blocked, methods underspecified | result depends on sigma, which the paper does not give |
| fig4b (two claims), fig4-tuning-curve-dot-product | blocked, data missing | no grating responses |
| fig7 (seven claims) | blocked, data missing | no contrast-matched random stimuli |

## 2. The dataset, assumptions and questions

**Dataset findings**
- **Grating tuning is missing (major).** None of the 48 cells shown natural images has any; all 133 tuning files belong to the 1D cells.
- **The contrast-matched random stimuli and their responses are missing (major).**
- **Cells are not identified (major).** Nothing gives the animal, simple or complex class, or which 25 cells the paper used.
- **One stimulus file is missing (minor).** `Equalpower_Rep1`, used in four runs, is not in the deposit.
- **Names disagree in 11 runs (minor).** The folder, file and log names do not match.

**Main assumption.** I took the interval of the second significance criterion over the 40 largest eigenvalues, the ones Figure 2A shows.
- I chose this after a first run over all ranks left few cells with any significant eigenvector (7 of 36, against 19), so it was not blind to the result.
- Both readings are shown for each claim that depends on it.

**Other assumptions**
- All deposited cells are treated as complex.
- Eigenvector signs are kept as computed.
- The 100% cutoff decides the Figure S1 claim.

**Questions for the paper's authors** (recorded as findings)
- Which eigenvalue ranks set the interval, and how were components beyond the cutoff scaled?
- What was the sign convention, and where was phase measured from?
- What were the model parameters for Figures 8, S1 and S2?
- How was the spatiotemporal comparison done?

I asked no reader questions.

## 3. Protocol points

1. **An open detail the claims file missed.** The rank interval above was not listed there. I followed step 1.6 and disclosed that the choice was not blind.
2. **Undefined interval.** When nearly all 40 eigenvalues pass the first criterion, no interval can be computed. I fall back to all ranks; without this, the Figure 8E claim would have wrongly looked reproduced.
3. **Seeds for dependent claims.** The protocol does not say how to vary seeds when a claim draws nothing itself but uses another claim's selection. I varied the selection's seed.
4. **Simulated claims that depend on a free parameter.** The protocol does not say how many settings must agree. I blocked them, since nothing favors one sigma.
5. **Phase claim.** With arbitrary signs, a mean near 90 degrees is almost guaranteed. I applied the criterion as written and said the test is weak.
6. **Combining repeats.** The claims file does not say how to combine pairs of repeats into one p-value. I tested the mean correlation over pairs.
7. **`docs/archives/crcns.md` is out of date.** It says `targets/crcns.json` holds one dataset, but it holds many.
8. **Header table and blinding.** The required table of tested and blocked claims shows the verifier which claims are blocked. I left it in.

## 4. Runtime and failures

- The notebook takes about 4.5 minutes, and the session finished well inside the time limit.
- **Errors fixed during development:**
  - Rounding kept a zero-variance component in about half the cells.
  - Two log files use a different separator.
  - Worker processes ran too many threads.
- No failures remain.

## End of run

59 turns, 70 minutes, $6.63 at API prices, result: success.
