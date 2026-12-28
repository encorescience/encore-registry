# chu-2014 · author · run 50979896306

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts tools docs docs/archives entries/fouke-2025; wc docs/*.md paper/*; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/chu-2014.yaml docs/archives/crcns.md paper/pvc-5.data-description.txt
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
 "file_path": "claims/chu-2014.yaml",
 "allow_large": true
}
```

```
1	# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
2	# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
3	# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
8	# header calls it the version of record; its pages are the publisher's "article in press" proof
9	# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
10	# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
11	# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
12	# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
13	# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
14	# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
15	# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
16	# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
17	# is meant to hold; no claim or criterion comes from it.
18	# Code: the paper links none. It names only the deposit at http://crcns.org/.
19	# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
20	# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 1365 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/crcns.md paper/pvc-5.data-description.txt; ls -la paper entries/fouke-2025 docs docs/archives; wc README.md docs/design.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-5/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; cat papers/datasets/chu-2014.yaml; ls papers/author-notes questions | grep -i chu; cat README.md docs/design.md entries/fouke-2025/{README.md,entry.yaml,requirements.in} attempts/fouke-2025-01.yaml | cut -c1-600; which uv python; python --version; nproc; free -g
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; echo; cat attempts/fouke-2025-01.yaml; ls questions schemas tools; ls questions/*.yaml | head
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162b0086-ed8b-494d-a947-e2de0c60a290/tool-results/b1uyrvp1b.txt

Preview (first 2KB):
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -420; which uv; python3 --version; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/{checksums.md5,filelist.txt}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && echo $TMPDIR && uv venv -q v && uv pip install -q -p v numpy scipy pandas matplotlib fsspec aiohttp requests numba statsmodels nbformat && cat > ls.py <<'E'
import fsspec, zipfile
z=zipfile.ZipFile(fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip",block_size=2**20).open())
for i in z.infolist(): print(i.file_size,i.compress_size,i.date_time[:3],i.filename)
E
v/bin/python ls.py > ls.txt; wc -l ls.txt; head -5 ls.txt; grep -v times_ ls.txt; grep times_ ls.txt | sed 's/ch[0-9]*.*//' | awk '{print $NF}' | sort | uniq -c
```

```
/tmp/claude-1001
135 ls.txt
0 0 (2014, 2, 21) crcns-pvc5/
34759 34763 (2014, 2, 10) crcns-pvc5/M1_CCG.mat
0 0 (2014, 2, 24) __MACOSX/
0 0 (2014, 2, 24) __MACOSX/crcns-pvc5/
197 117 (2014, 2, 10) __MACOSX/crcns-pvc5/._M1_CCG.mat
0 0 (2014, 2, 21) crcns-pvc5/
34759 34763 (2014, 2, 10) crcns-pvc5/M1_CCG.mat
0 0 (2014, 2, 24) __MACOSX/
0 0 (2014, 2, 24) __MACOSX/crcns-pvc5/
197 117 (2014, 2, 10) __MACOSX/crcns-pvc5/._M1_CCG.mat
17720 17721 (2014, 2, 10) crcns-pvc5/M1_Colorsimi.mat
197 117 (2014, 2, 10) __MACOSX/crcns-pvc5/._M1_Colorsimi.mat
4416 4345 (2014, 2, 10) crcns-pvc5/M1_distance.mat
197 117 (2014, 2, 10) __MACOSX/crcns-pvc5/._M1_distance.mat
11015 11015 (2014, 2, 10) crcns-pvc5/M1_ODsimi.mat
197 117 (2014, 2, 10) __MACOSX/crcns-pvc5/._M1_ODsimi.mat
17664 17662 (2014, 2, 10) crcns-pvc5/M1_SF_phase_Ori_simi.mat
197 117 (2014, 2, 10) __MACOSX/crcns-pvc5/._M1_SF_phase_Ori_simi.mat
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > a.py <<'E'
import fsspec, zipfile, io, numpy as np, scipy.io as sio
z=zipfile.ZipFile(fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip",block_size=2**20).open())
P='crcns-pvc5/'
for n in ['M1_CCG','M1_Colorsimi','M1_distance','M1_ODsimi','M1_SF_phase_Ori_simi','M1_STRFsimi','Stimulus/Colors/ColorPatchparams','Stimulus/OD/ODparams','Stimulus/SF_phase_Ori/SFgrating_GRAYparams','Stimulus/STRF/BWRC04212009']:
    m=sio.loadmat(io.BytesIO(z.read(P+n+'.mat')))
    print('==',n,m['__header__'])
    for k,v in m.items():
        if k[0]!='_':
            print(k,getattr(v,'shape',v),getattr(v,'dtype',''))
            if hasattr(v,'dtype') and v.dtype.kind in 'fiub' and v.size:
                f=v.astype(float); print('  min/max/mean/nan',np.nanmin(f),np.nanmax(f),np.nanmean(f),np.isnan(f).sum(),'uniq',len(np.unique(f)), f.ravel()[:12])
            else: print('  ',str(v)[:300])
for n in z.namelist():
    if n.endswith('.m') and '__MAC' not in n: print('=====',n); print(z.read(n).decode('latin1'))
E
v/bin/python a.py; grep times_ ls.txt | grep -v MACOSX
```

```
== M1_CCG b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Mon Feb 10 21:14:14 2014'
rawCCHpeakheight (1, 2278) float64
  min/max/mean/nan 0.0 0.0546244144394136 0.013974973306230083 0 uniq 2239 [0.00973252 0.01563644 0.01237251 0.01023094 0.00371398 0.01786453
 0.0144967  0.01566487 0.01684993 0.00881519 0.0286569  0.01928518]
CCG_peakH (1, 2278) float64
  min/max/mean/nan 0.0 0.00691385101514936 0.0010373979587012603 0 uniq 2232 [0.00059933 0.00142435 0.00074421 0.00054725 0.00027403 0.00125868
 0.00112032 0.00121196 0.00181932 0.00042717 0.00272245 0.00187455]
SigPairs (1, 2278) uint8
  min/max/mean/nan 0.0 1.0 0.1935908691834943 0 uniq 2 [0. 1. 0. 0. 0. 0. 0. 0. 1. 0. 1. 1.]
Tag (1, 2278) uint8
  min/max/mean/nan 0.0 1.0 0.9640035118525022 0 uniq 2 [1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
== M1_Colorsimi b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Mon Feb 10 20:19:00 2014'
color_simi (1, 2278) float64
  min/max/mean/nan -0.6331108647360648 0.862185468215572 0.07947077085289346 0 uniq 2278 [ 0.09152284  0.33803337 -0.12736431 -0.14218898  0.25051939  0.0878731
 -0.03334681  0.29438245  0.28859827 -0.1130563   0.40047506  0.1811977 ]
== M1_distance b'MATLAB 5.0 MAT-file, Platform: PCWIN, Created on: Mon Feb 10 20:17:50 2014'
V_distance (1, 2278) float64
  min/max/mean/nan 0.0 1.2000000000000002 0.4208955223880597 0 uniq 7 [0.2 0.4 0.6 0.8 1.2 0.4 0.6 0.8 1.  1.2 0.  0.2]
H_distance (1, 2278) float64
  min/max/mean/nan 0.0 1.4000000000000001 0.5121158911325725 0 uniq 8 [0.  0.  0.  0.  0.  0.2 0.2 0.2 0.2 0.2 0.4 0.4]
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > b.py <<'E'
import fsspec, zipfile, io, numpy as np, scipy.io as sio
z=zipfile.ZipFile(fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip",block_size=2**20).open())
first=1
for n in z.namelist():
    if 'times_' in n and '__MAC' not in n:
        m=sio.loadmat(io.BytesIO(z.read(n)))
        c=m['cluster_class']
        if first:
            for k,v in m.items():
                if k[0]!='_': print(k,v.shape,v.dtype)
            print(m['par']); first=0
        ids=c[:,0]; t=c[:,1]
        isi=[round(100*np.mean(np.diff(np.sort(t[ids==k]))<2.5),1) for k in np.unique(ids)]
        print(n[-20:-4],[k for k in m if k[0]!='_'],c.shape,'t',t.min().round(1),t.max().round(1),'sorted',bool((np.diff(t)>=0).all()),{int(k):int((ids==k).sum()) for k in np.unique(ids)},isi)
E
v/bin/python b.py
```

```
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
spikes (41097, 12) float64
inspk (41097, 10) float64
par (1, 1) [('w_pre', 'O'), ('w_post', 'O'), ('detection', 'O'), ('stdmin', 'O'), ('stdmax', 'O'), ('interpolation', 'O'), ('int_factor', 'O'), ('detect_fmin', 'O'), ('detect_fmax', 'O'), ('sort_fmin', 'O'), ('sort_fmax', 'O'), ('max_spk', 'O'), ('template_type', 'O'), ('template_sdnum', 'O'), ('features', 'O'), ('inputs', 'O'), ('scales', 'O'), ('mintemp', 'O'), ('maxtemp', 'O'), ('tempstep', 'O'), ('num_temp', 'O'), ('stab', 'O'), ('SWCycles', 'O'), ('KNearNeighb', 'O'), ('randomseed', 'O'), ('fname_in', 'O'), ('min_clus_abs', 'O'), ('min_clus_rel', 'O'), ('temp_plot', 'O'), ('force_auto', 'O'), ('max_spikes', 'O'), ('sr', 'O'), ('fname', 'O'), ('min_clus', 'O')]
cluster_class (41097, 2) float64
[[(array([[5]], dtype=uint8), array([[7]], dtype=uint8), array(['pos'], dtype='<U3'), array([[5]], dtype=uint8), array([[30]], dtype=uint8), array(['y'], dtype='<U1'), array([[2]], dtype=uint8), array([[300]], dtype=uint16), array([[3000]], dtype=uint16), array([[300]], dtype=uint16), array([[3000]], dtype=uint16), array([[20000]], dtype=uint16), array(['center'], dtype='<U6'), array([[3]], dtype=uint8), array(['wav'], dtype='<U3'), array([[10]], dtype=uint8), array([[4]], dtype=uint8), array([[0]], dtype=uint8), array([[0.201]]), array([[0.01]]), array([[20]], dtype=uint8), array([[0.8]]), array([[100]], dtype=uint8), array([[11]], dtype=uint8), array([[0]], dtype=uint8), array(['tmp_data'], dtype='<U8'), array([[60]], dtype=uint8), array([[0.005]]), array(['log'], dtype='<U3'), array(['y'], dtype='<U1'), array([[5000]], dtype=uint16), array([[12207]], dtype=uint16), array(['data_0
[... 47 more lines not kept]
```

**Agent**

The archive holds only monkey M1: one block of raw spikes (46 channels) and the pairwise factor files for 2278 pairs. I'm now checking how the files' pairs map onto channels and units.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > load.py <<'E'
import fsspec, zipfile, io, numpy as np, scipy.io as sio, pickle
z=zipfile.ZipFile(fsspec.open("https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip",block_size=2**20).open())
P='crcns-pvc5/'
d={}
for n in ['M1_CCG','M1_Colorsimi','M1_distance','M1_ODsimi','M1_SF_phase_Ori_simi','M1_STRFsimi']:
    m=sio.loadmat(io.BytesIO(z.read(P+n+'.mat')))
    for k,v in m.items():
        if k[0]!='_': d[k]=v.ravel().astype(float)
raw={}
for n in z.namelist():
    if 'times_' in n and '__MAC' not in n:
        m=sio.loadmat(io.BytesIO(z.read(n)),variable_names=['cluster_class','par'])
        raw[int(n.split('_ch')[1][:-4])]=(m['cluster_class'],float(m['par']['sr'][0,0][0,0]))
E
cat > c.py <<'E'
exec(open('load.py').read())
pickle.dump((d,raw),open('cache.pkl','wb'))
sig=d['SigPairs']>0; tag=d['Tag']>0
print('sig',sig.sum(),'sig&tag',(sig&tag).sum(),'tag0',(~tag).sum(), 'sig&~tag',(sig&~tag).sum())
H,V=d['H_distance'],d['V_distance']
print('same chan by dist',((H==0)&(V==0)).sum(), 'agree with ~tag',(((H==0)&(V==0))==~tag).all())
print('peakH of ~tag',d['CCG_peakH'][~tag][:10],d['rawCCHpeakheight'][~tag][:10])
print('zeros in raw',(d['rawCCHpeakheight']==0).sum(),(d['CCG_peakH']==0).sum(),(d['CCG_peakH'][sig]==0).sum())
n=68; I,J=np.triu_indices(n,1)
Hm=np.zeros((n,n));Vm=np.zeros((n,n));Hm[I,J]=Hm[J,I]=H;Vm[I,J]=Vm[J,I]=V
print('row major order consistent with triangle ineq',all(np.all(Hm<=Hm[:,[k]]+Hm[[k],:]+1e-9) for k in range(n)))
print((Hm[0]/.2).round().astype(int)); print((Vm[0]/.2).round().astype(int))
print({c:{int(k):int((x[0][:,0]==k).sum()) for k in np.unique(x[0][:,0])} for c,x in sorted(raw.items())})
print({x[1] for x in raw.values()})
E
v/bin/python c.py
```

```
sig 441 sig&tag 425 tag0 82 sig&~tag 16
same chan by dist 21 agree with ~tag False
peakH of ~tag [0.00026273 0.00188252 0.00038962 0.00152322 0.         0.
 0.         0.         0.00020183 0.        ] [0.00446685 0.02421608 0.00817895 0.01639005 0.         0.
 0.         0.         0.00215288 0.        ]
zeros in raw 39 43 4
row major order consistent with triangle ineq True
[0 0 0 0 0 0 1 1 1 1 1 2 2 2 2 2 2 2 3 3 3 3 3 3 4 4 4 4 4 4 5 5 5 5 5 5 5
 6 6 6 6 7 7 7 7 7 0 0 1 1 2 2 2 2 3 3 4 4 4 4 4 5 6 6 6 7 7 7]
[0 1 2 3 4 6 2 3 4 5 6 0 1 2 3 4 5 6 0 1 2 3 4 5 0 1 2 3 4 5 0 1 2 3 4 5 6
 0 1 2 3 0 1 2 3 4 0 3 3 5 1 2 3 5 2 5 0 1 2 3 5 2 0 1 2 0 4 5]
{66: {0: 10076, 1: 6919, 2: 3455}, 67: {0: 621, 1: 2507, 2: 2207, 3: 2361}, 68: {0: 889, 1: 7017, 2: 2068, 3: 2164}, 69: {0: 11719, 1: 11183, 2: 9140}, 70: {0: 1672, 1: 8910, 2: 5448, 3: 1979}, 72: {0: 1, 1: 340}, 76: {0: 17, 1: 14380, 2: 2379}, 77: {0: 2217, 1: 16577, 2: 6261}, 78: {0: 2, 1: 16164}, 79: {0: 2441, 1: 13441, 2: 3845}, 80: {0: 8, 1: 4219, 2: 414}, 82: {0: 76, 1: 9441, 2: 1216, 3: 478, 4: 494}, 83: {0: 2233, 1: 7289, 2: 9073, 3: 3063}, 84: {0: 3682, 1: 6900, 2: 1485}, 85: {0: 49, 1: 12346, 2: 10045}, 86: {0: 2, 1: 12895}, 87: {0: 423, 1: 40703, 2: 1819}, 88: {0: 29, 1: 1103, 2: 471}, 90: {0: 1626, 1: 6924, 2: 2965, 3: 2946, 4: 2039}, 91: {0: 4022, 1: 12711, 2: 6865}, 92: {0: 1630, 1: 15481, 2: 6344}, 93: {0: 28, 1: 32339}, 94: {0: 308, 1: 1685, 2: 2367}, 95: {0: 522, 1: 37769, 2: 13478, 3: 2980}, 98: {0: 103, 1: 9998, 2: 1067}, 99: {0: 810, 1: 19872, 2: 3938}, 100: {0: 4525, 1: 29771, 2: 6801}, 101: {0: 2209, 1: 22729, 2: 6213}, 102: {0: 32, 1: 28084}, 103: {0: 34, 1: 13165, 2: 516}, 106: {1: 2243}, 107: {0: 6261, 1: 9166, 2: 1040, 3: 795}, 108: {0: 2368, 1: 9954, 2: 3901}, 109: {0: 4764, 1: 12568, 2: 10724}, 110: {0: 7, 1: 14392}, 111: {0: 23, 1: 23861, 2: 11315}, 112: {0: 187, 1: 1551, 2: 1165}, 114: {0: 4207, 1: 16073, 2: 6219}, 115: {0: 679, 1: 15541, 2: 12832}, 116: {0: 6402, 1: 12898, 2: 2955, 3: 1678}
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > d.py <<'E'
import pickle,numpy as np
d,raw=pickle.load(open('cache.pkl','rb'))
n=68; I,J=np.triu_indices(n,1)
H,V,E=d['H_distance'],d['V_distance'],d['EU_distance']
def sq(v):
    M=np.zeros((n,n));M[I,J]=M[J,I]=v;return M
Hm=(sq(H)/.2).round().astype(int);Vm=(sq(V)/.2).round().astype(int)
print('EU ok',np.allclose(E,np.hypot(H,V)))
col=Hm[0]; row=1+Vm[0]
print('col consistent',(np.abs(col[:,None]-col)==Hm).all(),'row consistent',(np.abs(row[:,None]-row)==Vm).all())
ch=65+8*col+row; print(ch); print('missing raw',[c for c in ch if c not in raw])
print('triangle fails V',[(k) for k in range(n) if not np.all(Vm<=Vm[:,[k]]+Vm[[k],:])])
bad=np.argwhere(np.triu(np.abs(row[:,None]-row)!=Vm)); print(len(bad),bad[:20])
t0=d['Tag']==0
for k in np.where(t0)[0]: print((I[k],J[k]),ch[I[k]],ch[J[k]],'raw %.4f pk %.5f sig %d'%(d['rawCCHpeakheight'][k],d['CCG_peakH'][k],d['SigPairs'][k]),end=' | ')
print(); print('same ch pairs',[(I[k],J[k],ch[I[k]],int(d['Tag'][k])) for k in np.where(ch[I]==ch[J])[0]])
zz=d['rawCCHpeakheight']==0; print('zero raw pairs',[(ch[I[k]],ch[J[k]],int(d['Tag'][k]),int(d['SigPairs'][k])) for k in np.where(zz)[0]])
zz=(d['CCG_peakH']==0); print('peakH0 sig',[(ch[I[k]],ch[J[k]],int(d['Tag'][k]),d['rawCCHpeakheight'][k]) for k in np.where(zz&(d['SigPairs']>0))[0]])
E
v/bin/python d.py
```

```
EU ok True
col consistent True row consistent True
[ 66  67  68  69  70  72  76  77  78  79  80  82  83  84  85  86  87  88
  90  91  92  93  94  95  98  99 100 101 102 103 106 107 108 109 110 111
 112 114 115 116 117 122 123 124 125 126  66  69  77  79  83  84  85  87
  92  95  98  99 100 101 103 108 114 115 116 122 126 127]
missing raw [np.int64(127)]
triangle fails V []
0 []
(np.int64(0), np.int64(36)) 66 112 raw 0.0045 pk 0.00026 sig 0 | (np.int64(0), np.int64(46)) 66 66 raw 0.0242 pk 0.00188 sig 1 | (np.int64(0), np.int64(47)) 66 69 raw 0.0082 pk 0.00039 sig 0 | (np.int64(3), np.int64(47)) 69 69 raw 0.0164 pk 0.00152 sig 1 | (np.int64(3), np.int64(61)) 69 108 raw 0.0000 pk 0.00000 sig 0 | (np.int64(3), np.int64(63)) 69 115 raw 0.0000 pk 0.00000 sig 0 | (np.int64(5), np.int64(8)) 72 78 raw 0.0000 pk 0.00000 sig 0 | (np.int64(5), np.int64(28)) 72 102 raw 0.0000 pk 0.00000 sig 0 | (np.int64(5), np.int64(49)) 72 79 raw 0.0022 pk 0.00020 sig 0 | (np.int64(6), np.int64(29)) 76 103 raw 0.0000 pk 0.00000 sig 0 | (np.int64(7), np.int64(48)) 77 77 raw 0.0181 pk 0.00227 sig 1 | (np.int64(7), np.int64(51)) 77 84 raw 0.0000 pk 0.00000 sig 0 | (np.int64(8), np.int64(36)) 78 112 raw 0.0000 pk 0.00000 sig 0 | (np.int64(9), np.int64(47)) 79 69 raw 0.0000 pk 0.00000 sig 0 | (np.int64(9), np.int64(49)) 79 79 raw 0.0109 pk 0.00121 sig 1 | (np.int64(10), np.int64(23)) 80 95 raw 0.0000 pk 0.00000 sig 0 | (np.int64(10), np.int64(39)) 80 116 raw 0.0088 pk 0.00061 sig 0 | (np.int64(12), np.int64(21)) 83 93 raw 0.0000 pk 0.00000 sig 0 | (np.int64(12), np.int64(50)) 83 83 raw 0.0243 pk 0.00301 sig 1 | (np.int64(12), np.int64(59)) 83 101 raw 0.0000 pk 0.00000 sig 0 | (np.int64(13), np.int64(17)) 84 88 raw 0.0044 pk 0.00032 sig 0 | (np.int64(13), np.int64(51)) 84 84 raw 0.0052 pk 0.00021 sig 0 | (np.int64(14), np.int64(44)) 85 125 raw 0.0000 pk 0.00000 sig 0 | (np.int64(14), np.int64(52)) 85 85 raw 0.0158 pk 0.00198 sig 1 | (np.int64(15), np.int64(40)) 86 117 raw 0.0000 pk 0.00000 sig 0 | 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > cch.py <<'E'
import numba as nb, numpy as np
@nb.njit(nogil=True)
def cch(a,b,half=50):
    # counts of b-a in 1 ms bins centred on -half..half; a,b sorted ms
    out=np.zeros(2*half+1,np.int64); lo=0; nb_=len(b); e=half+.5
    for x in a:
        while lo<nb_ and b[lo]<x-e: lo+=1
        j=lo
        while j<nb_ and b[j]<x+e:
            out[int(np.floor(b[j]-x+e))]+=1; j+=1
    return out
E
cat > m.py <<'E'
import pickle,numpy as np,time,itertools
from cch import cch
d,raw=pickle.load(open('cache.pkl','rb'))
n=68; I,J=np.triu_indices(n,1)
def sq(v):
    M=np.zeros((n,n));M[I,J]=M[J,I]=v;return M
R=sq(d['rawCCHpeakheight']); T=sq(d['Tag'])
ch=65+8*(sq(d['H_distance'])[0]/.2).round().astype(int)+1+(sq(d['V_distance'])[0]/.2).round().astype(int)
cl={}
for c,(cc,sr) in raw.items():
    for k in np.unique(cc[:,0]): 
        t=cc[cc[:,0]==k,1]
        if len(t)>50: cl[(c,int(k))]=np.sort(t)
keys=list(cl); K=len(keys); ix={k:i for i,k in enumerate(keys)}
P=np.zeros((K,K)); t0=time.time()
for a in range(K):
    for b in range(a+1,K):
        P[a,b]=P[b,a]=cch(cl[keys[a]],cl[keys[b]]).max()/np.sqrt(len(cl[keys[a]])*len(cl[keys[b]]))
print(time.time()-t0)
print('clusters>=1:',sum(k[1]>0 for k in keys),'>=500',sum(k[1]>0 and len(cl[k])>=500 for k in keys))
cand=[[k for k in keys if k[0]==c] for c in ch]
asg=[ (c and c[0 if len(c)==1 else (1 if c[0][1]==0 else 0)]) if c else None for c in cand]
def cost(u,k,asg):
    v=[abs(P[ix[k],ix[asg[w]]]-R[u,w]) for w in range(n) if w!=u and asg[w] and R[u,w]>0 and T[u,w]>0]
    return np.median(v)
for it in range(10):
    ch_=0
    for u in range(n):
        if cand[u]:
            c=[cost(u,k,asg) for k in cand[u]]; b=cand[u][int(np.argmin(c))]
            if b!=asg[u]: asg[u]=b; ch_+=1
    if not ch_: break
print('iters',it)
for u in range(n):
    if cand[u]: print(u,asg[u],len(cl[asg[u]]),' '.join('%d:%.5f'%(k[1],cost(u,k,asg)) for k in cand[u]))
err=[P[ix[asg[i]],ix[asg[j]]]-R[i,j] for i,j in zip(I,J) if asg[i] and asg[j] and R[i,j]>0]
err=np.array(err); print('n',len(err),'exact<1e-6',(abs(err)<1e-6).sum(),np.percentile(abs(err),[50,90,99,100]))
pickle.dump(asg,open('asg.pkl','wb'))
E
v/bin/python m.py
```

```
1.2888853549957275
clusters>=1: 95 >=500 90
iters 2
0 (66, 1) 6919 0:0.00493 1:0.00219 2:0.00237
1 (67, 1) 2507 0:0.00329 1:0.00142 2:0.00299 3:0.00159
2 (68, 1) 7017 0:0.00609 1:0.00199 2:0.00421 3:0.00442
3 (69, 2) 9140 0:0.00165 1:0.00212 2:0.00132
4 (70, 1) 8910 0:0.00385 1:0.00170 2:0.00215 3:0.00329
5 (72, 1) 340 1:0.00212
6 (76, 1) 14380 1:0.00254 2:0.00809
7 (77, 1) 16577 0:0.00656 1:0.00170 2:0.00248
8 (78, 1) 16164 1:0.00350
9 (79, 1) 13441 0:0.00826 1:0.00220 2:0.00732
10 (80, 1) 4219 1:0.00174 2:0.00326
11 (82, 1) 9441 0:0.01177 1:0.00189 2:0.00801 3:0.01047 4:0.01058
12 (83, 1) 7289 0:0.00193 1:0.00177 2:0.00396 3:0.00219
13 (84, 0) 3682 0:0.00148 1:0.00253 2:0.00357
14 (85, 2) 10045 1:0.00219 2:0.00107
15 (86, 1) 12895 1:0.00303
16 (87, 1) 40703 0:0.02040 1:0.00547 2:0.01696
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > m2.py <<'E'
import pickle,numpy as np
from cch import cch
from scipy.stats import spearmanr
exec(open('m.py').read().split("print(time.time()")[0])
asg=pickle.load(open('asg.pkl','rb'))
C1=[(c,1) for c in ch[:46]]
prs=[(i,j) for i in range(46) for j in range(i+1,46) if R[i,j]>0 and T[i,j]>0]
f=np.array([R[p] for p in prs])
def test(name,fn):
    v=np.array([fn(cl[C1[i]],cl[C1[j]]) for i,j in prs]); r=v/f
    print('%-34s med absdiff %.5f ratio med %.3f IQR %.3f-%.3f pearson %.4f exact %d'%(name,np.median(abs(v-f)),np.median(r),*np.percentile(r,[25,75]),np.corrcoef(v,f)[0,1],(abs(v-f)<1e-6).sum()))
    return v
gm=lambda a,b:np.sqrt(len(a)*len(b))
test('pm50',lambda a,b:cch(a,b).max()/gm(a,b))
test('pm150',lambda a,b:cch(a,b,150).max()/gm(a,b))
test('pm10',lambda a,b:cch(a,b,10).max()/gm(a,b))
test('zero',lambda a,b:cch(a,b,0).max()/gm(a,b))
test('mean3 max',lambda a,b:np.convolve(cch(a,b),np.ones(3)/3,'valid').max()/gm(a,b))
test('mean5 max',lambda a,b:np.convolve(cch(a,b),np.ones(5)/5,'valid').max()/gm(a,b))
test('mean of ccg',lambda a,b:cch(a,b).mean()/gm(a,b))
test('900s',lambda a,b:cch(a[a<9e5],b[b<9e5]).max()/gm(a[a<9e5],b[b<9e5]))
test('floor bins',lambda a,b:cch(np.floor(a),np.floor(b)).max()/gm(a,b))
test('round uniq',lambda a,b:cch(np.unique(np.round(a)),np.unique(np.round(b))).max()/gm(a,b))
for h in (300,600): test('first %ds'%h,lambda a,b:cch(a[a<h*1e3],b[b<h*1e3]).max()/gm(a[a<h*1e3],b[b<h*1e3]))
v=test('/N1',lambda a,b:cch(a,b).max()/len(a)); v=test('/N2',lambda a,b:cch(a,b).max()/len(b))
v=test('/min',lambda a,b:cch(a,b).max()/min(len(a),len(b)))
v=np.array([cch(cl[C1[i]],cl[C1[j]]).max()/gm(cl[C1[i]],cl[C1[j]]) for i,j in prs])
for k in range(0,40): print(C1[prs[k][0]],C1[prs[k][1]],'%.5f %.5f %.2f'%(f[k],v[k],v[k]/f[k]))
E
v/bin/python m2.py
```

```
pm50                               med absdiff 0.00278 ratio med 1.187 IQR 1.114-1.305 pearson 0.9686 exact 0
pm150                              med absdiff 0.00298 ratio med 1.199 IQR 1.124-1.316 pearson 0.9690 exact 0
pm10                               med absdiff 0.00244 ratio med 1.171 IQR 1.092-1.274 pearson 0.9681 exact 0
zero                               med absdiff 0.00178 ratio med 1.082 IQR 0.976-1.183 pearson 0.9654 exact 1
mean3 max                          med absdiff 0.00130 ratio med 1.090 IQR 1.025-1.178 pearson 0.9733 exact 0
mean5 max                          med absdiff 0.00104 ratio med 1.054 IQR 0.998-1.140 pearson 0.9755 exact 0
mean of ccg                        med absdiff 0.00143 ratio med 0.910 IQR 0.832-0.974 pearson 0.9718 exact 0
900s                               med absdiff 0.00281 ratio med 1.193 IQR 1.116-1.305 pearson 0.9690 exact 0
floor bins                         med absdiff 0.00234 ratio med 1.159 IQR 1.088-1.276 pearson 0.9709 exact 0
round uniq                         med absdiff 0.00239 ratio med 1.166 IQR 1.085-1.270 pearson 0.9696 exact 0
first 300s                         med absdiff 0.00416 ratio med 1.247 IQR 1.174-1.371 pearson 0.9713 exact 0
first 600s                         med absdiff 0.00382 ratio med 1.257 IQR 1.178-1.362 pearson 0.9716 exact 0
/N1                                med absdiff 0.00699 ratio med 1.335 IQR 0.986-1.924 pearson 0.4746 exact 0
/N2                                med absdiff 0.00474 ratio med 1.022 IQR 0.754-1.444 pearson 0.6454 exact 0
/min                               med absdiff 0.01237 ratio med 1.677 IQR 1.376-2.446 pearson 0.5579 exact 0
(np.int64(66), 1) (np.int64(67), 1) 0.00973 0.01201 1.23
(np.int64(66), 1) (np.int64(68), 1) 0.01564 0.01909 1.22
(np.int64(66), 1) (np.int64(69), 1) 0.01237 0.01410 1.14
(np.int64(66), 1) (np.int64(70), 1) 0.01023 0.01146 1.12
(np.int64(66), 1) (np.int64(72), 1) 0.00371 0.00717 1.93
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > m3.py <<'E'
import pickle,numpy as np
from cch import cch
from scipy.ndimage import gaussian_filter1d as g1
exec(open('m.py').read().split("print(time.time()")[0])
S=[78,86,93,102,110,117,123,106]
prs=[(i,j) for i in range(46) for j in range(i+1,46) if ch[i] in S and ch[j] in S and R[i,j]>0]
f=np.array([R[p] for p in prs]); print(len(prs))
def test(name,fn,show=0):
    v=np.array([fn(cl[(ch[i],1)],cl[(ch[j],1)])/np.sqrt(len(cl[(ch[i],1)])*len(cl[(ch[j],1)])) for i,j in prs]); r=v/f
    print('%-20s absdiff %.5f ratio %.3f sd %.3f r %.4f'%(name,np.median(abs(v-f)),np.median(r),r.std(),np.corrcoef(v,f)[0,1])); 
    if show: print(np.round(r,3))
for h in (0,1,2,5,10,20,50,150):
    test('max half%d'%h,lambda a,b:cch(a,b,h).max(),h==50)
for w in (3,5,7,9,15): test('box%d'%w,lambda a,b:np.convolve(cch(a,b),np.ones(w)/w,'valid').max())
for s in (.7,1,1.5,2,3,5): test('gauss%.1f'%s,lambda a,b:g1(cch(a,b,60).astype(float),s)[10:-10].max(),s==2)
k=np.array([.05,.25,.4,.25,.05]); test('KohnSmith',lambda a,b:np.convolve(cch(a,b,52),k,'valid').max())
test('mean',lambda a,b:cch(a,b).mean()); test('mean150',lambda a,b:cch(a,b,150).mean(),1)
test('med',lambda a,b:np.median(cch(a,b)))
E
v/bin/python m3.py
```

```
27
max half0            absdiff 0.00518 ratio 1.244 sd 0.132 r 0.9595
max half1            absdiff 0.00549 ratio 1.263 sd 0.126 r 0.9593
max half2            absdiff 0.00587 ratio 1.266 sd 0.160 r 0.9536
max half5            absdiff 0.00665 ratio 1.283 sd 0.160 r 0.9566
max half10           absdiff 0.00665 ratio 1.283 sd 0.157 r 0.9585
max half20           absdiff 0.00665 ratio 1.283 sd 0.156 r 0.9590
max half50           absdiff 0.00665 ratio 1.283 sd 0.159 r 0.9589
[1.418 1.262 1.293 1.721 1.129 1.221 1.199 1.259 1.276 1.281 1.24  1.298
 1.349 1.508 1.047 1.149 1.147 1.292 1.485 1.333 1.301 1.684 1.47  1.469
 1.094 1.226 1.283]
max half150          absdiff 0.00665 ratio 1.283 sd 0.166 r 0.9586
box3                 absdiff 0.00413 ratio 1.208 sd 0.122 r 0.9663
box5                 absdiff 0.00402 ratio 1.179 sd 0.108 r 0.9710
box7                 absdiff 0.00382 ratio 1.188 sd 0.103 r 0.9748
box9                 absdiff 0.00377 ratio 1.165 sd 0.101 r 0.9760
box15                absdiff 0.00278 ratio 1.125 sd 0.094 r 0.9781
gauss0.7             absdiff 0.00465 ratio 1.216 sd 0.128 r 0.9655
gauss1.0             absdiff 0.00416 ratio 1.196 sd 0.118 r 0.9678
gauss1.5             absdiff 0.00392 ratio 1.175 sd 0.110 r 0.9703
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > sp.py <<'E'
import pickle,numpy as np
from scipy.signal import welch
d,raw=pickle.load(open('cache.pkl','rb'))
pop=np.zeros(922600)
rates=[]
for c,(cc,sr) in raw.items():
    t=cc[cc[:,0]>0,1]; pop+=np.bincount(t.astype(int),minlength=922600)[:922600]
f,p=welch(pop,1000,nperseg=2**16)
b=np.convolve(np.log(p),np.ones(41)/41,'same')
z=(np.log(p)-b)
o=[i for i in np.argsort(-z) if f[i]<100][:15]; print([(round(f[i],3),round(z[i],2)) for i in o])
print([(q,round(z[np.argmin(abs(f-q))],2)) for q in (.25,.5,1,4,5,10,42.5,85,60)])
print('pop rate per 30s',(pop[:900000].reshape(30,-1).sum(1)/30).round())
# fine peaks for 85/42.5
f2,p2=welch(pop,1000,nperseg=2**18); s=(f2>84)&(f2<86); print(f2[s][np.argmax(p2[s])],p2[s].max()/np.median(p2[s]))
E
v/bin/python sp.py; date -u
```

```
[(np.float64(18.555), np.float64(0.81)), (np.float64(57.327), np.float64(0.73)), (np.float64(20.386), np.float64(0.63)), (np.float64(22.537), np.float64(0.62)), (np.float64(31.219), np.float64(0.62)), (np.float64(18.539), np.float64(0.59)), (np.float64(89.874), np.float64(0.59)), (np.float64(3.021), np.float64(0.57)), (np.float64(28.656), np.float64(0.57)), (np.float64(20.874), np.float64(0.57)), (np.float64(85.358), np.float64(0.56)), (np.float64(22.522), np.float64(0.56)), (np.float64(26.428), np.float64(0.56)), (np.float64(28.671), np.float64(0.56)), (np.float64(74.066), np.float64(0.55))]
[(0.25, np.float64(-0.46)), (0.5, np.float64(-0.14)), (1, np.float64(0.09)), (4, np.float64(-0.08)), (5, np.float64(-0.17)), (10, np.float64(0.01)), (42.5, np.float64(0.26)), (85, np.float64(0.28)), (60, np.float64(0.05))]
pop rate per 30s [ 812.  795.  833. 1044. 1029.  887.  676. 1049. 1077.  994. 1036.  898.
  917. 1058. 1015.  976.  898.  810.  975. 1033.  977.  759.  899.  958.
  841.  991.  852.  914.  962.  998.]
84.02633666992188 2.8052801339666593
Tue Dec 22 05:32:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > m4.py <<'E'
import pickle,numpy as np
from cch import cch
from scipy.ndimage import gaussian_filter1d as g1
exec(open('m.py').read().split("print(time.time()")[0])
U=[i for i in range(46) if (ch[i],1) in cl]
prs=[(i,j) for i in U for j in U if i<j and R[i,j]>0 and T[i,j]>0]
f=np.array([R[p] for p in prs])
CC=[cch(cl[(ch[i],1)],cl[(ch[j],1)],160)/np.sqrt(len(cl[(ch[i],1)])*len(cl[(ch[j],1)])) for i,j in prs]
A=np.zeros((len(prs),46))
for k,(i,j) in enumerate(prs): A[k,i]=A[k,j]=1
for nm,fn in dict(max=lambda c:c[110:211].max(),g1=lambda c:g1(c,1)[110:211].max(),g2=lambda c:g1(c,2)[110:211].max(),g3=lambda c:g1(c,3)[110:211].max(),g5=lambda c:g1(c,5)[110:211].max(),g8=lambda c:g1(c,8)[110:211].max(),b5=lambda c:np.convolve(c,np.ones(5)/5,'same')[110:211].max(),b10=lambda c:np.convolve(c,np.ones(10)/10,'same')[110:211].max(),zero=lambda c:c[160],mean=lambda c:c[110:211].mean(), b3z=lambda c:c[159:162].mean(),b11z=lambda c:c[155:166].mean()).items():
    v=np.array([fn(c) for c in CC]); y=np.log(v/f)
    x,*_=np.linalg.lstsq(A,y,rcond=None); r=y-A@x
    print(nm,'mean log ratio %.3f sd %.3f; resid after unit effects MAD %.4f sd %.4f'%(np.median(y),y.std(),np.median(abs(r)),r.std()))
    if nm=='g2': print({int(ch[i]):round(float(np.exp(x[i])),2) for i in U})
E
v/bin/python m4.py
```

```
/tmp/claude-1001/w/m4.py:12: RuntimeWarning: divide by zero encountered in log
  v=np.array([fn(c) for c in CC]); y=np.log(v/f)
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:188: RuntimeWarning: invalid value encountered in subtract
  x = um.subtract(arr, arrmean, out=...)
max mean log ratio 0.171 sd 0.162; resid after unit effects MAD 0.0514 sd 0.1101
g1 mean log ratio 0.073 sd 0.121; resid after unit effects MAD 0.0482 sd 0.0937
g2 mean log ratio 0.033 sd 0.113; resid after unit effects MAD 0.0448 sd 0.0851
{66: 0.98, 67: 0.9, 68: 1.0, 69: 1.0, 70: 0.99, 72: 1.0, 76: 1.07, 77: 0.97, 78: 1.09, 79: 1.02, 80: 0.99, 82: 0.98, 83: 0.99, 84: 1.05, 85: 1.02, 86: 1.08, 87: 1.12, 88: 0.99, 90: 1.0, 91: 1.02, 92: 0.95, 93: 1.02, 94: 1.12, 95: 0.98, 98: 1.04, 99: 1.15, 100: 0.97, 101: 1.01, 102: 1.14, 103: 1.03, 106: 1.17, 107: 1.02, 108: 1.0, 109: 0.99, 110: 1.01, 111: 0.98, 112: 0.96, 114: 1.08, 115: 1.03, 116: 1.0, 117: 1.04, 122: 1.1, 123: 1.07, 124: 1.01, 125: 0.99, 126: 0.98}
g3 mean log ratio 0.014 sd 0.113; resid after unit effects MAD 0.0428 sd 0.0806
g5 mean log ratio -0.007 sd 0.116; resid after unit effects MAD 0.0396 sd 0.0771
g8 mean log ratio -0.026 sd 0.119; resid after unit effects MAD 0.0397 sd 0.0763
b5 mean log ratio 0.053 sd 0.114; resid after unit effects MAD 0.0456 sd 0.0876
b10 mean log ratio 0.020 sd 0.112; resid after unit effects MAD 0.0414 sd 0.0799
zero mean log ratio 0.078 sd nan; resid after unit effects MAD nan sd nan
mean mean log ratio -0.094 sd 0.131; resid after unit effects MAD 0.0451 sd 0.0814
b3z mean log ratio 0.010 sd nan; resid after unit effects MAD nan sd nan
b11z mean log ratio -0.006 sd 0.153; resid after unit effects MAD 0.0453 sd 0.0895
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > g.py <<'E'
import pickle,numpy as np,statsmodels.api as sm
from scipy import stats
d,raw=pickle.load(open('cache.pkl','rb'))
n=68; I,J=np.triu_indices(n,1)
X=np.c_[d['OD_simi2'],d['SF_phase_Ori_simi'],d['STRFsimi'],d['color_simi'],d['H_distance']]
Z=d['SigPairs']; Y=d['CCG_peakH']; tag=d['Tag']>0; diff=~((d['H_distance']==0)&(d['V_distance']==0))
names=['OD','SPO','STRF','Col','Hd']
print('means',X.mean(0),X.std(0)); print(np.corrcoef(X.T).round(3))
for nm,m in dict(all=np.ones(2278,bool),diffch=diff,tag=tag).items():
    s=m&(Z>0)&(Y>0)
    print('=====',nm,m.sum(),(m&(Z>0)).sum(),s.sum())
    f=sm.Logit(Z[m],sm.add_constant(X[m])).fit(disp=0); print('CP5',f.params[1:].round(2),f.pvalues[1:].round(4))
    print('CP1',[ (round(r.params[1],2),round(r.pvalues[1],4)) for r in [sm.Logit(Z[m],sm.add_constant(X[m][:,[k]])).fit(disp=0) for k in range(5)]])
    g=sm.OLS(np.log(Y[s]),sm.add_constant(X[s])).fit(); print('CS5',g.params[1:].round(3),g.pvalues[1:].round(4),g.rsquared)
    print('CS1',[ (round(r.params[1],2),round(r.pvalues[1],4)) for r in [sm.OLS(np.log(Y[s]),sm.add_constant(X[s][:,[k]])).fit() for k in range(5)]])
    for v,l in ((d['rawCCHpeakheight'],'raw'),(np.log(np.maximum(Y,1e-9)),'logCS'),(Y,'CS')): print(l,'~H',stats.pearsonr(v[s],X[s][:,4]))
    print('CP by H',[round(Z[m&(np.abs(X[:,4]-h*.2)<.01)].mean(),3) for h in range(8)],[int((m&(np.abs(X[:,4]-h*.2)<.01)).sum()) for h in range(8)])
E
v/bin/python g.py
cat > cv.py <<'E'
exec(open('g.py').read().split("print('means'")[0])
def fit_log(X,y,it=25):
    A=np.c_[np.ones(len(X)),X]; b=np.zeros(A.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-A@b)); W=p*(1-p); H=A.T@(A*W[:,None])+1e-9*np.eye(len(b)); s=np.linalg.solve(H,A.T@(y-p)); b+=s
        if abs(s).max()<1e-8: break
    return b
def ev(y,p): return 1-((y-p)**2).sum()/((y-y.mean())**2).sum()
def auc(y,s):
    r=stats.rankdata(s); n1=y.sum(); return (r[y>0].sum()-n1*(n1+1)/2)/(n1*(len(y)-n1))
def run(cols,m,N=200,seed=0,kind='cell'):
    rng=np.random.default_rng(seed); out=[]
    Xc=X[:,cols]; s=m&(Z>0)&(Y>0)
    for _ in range(N):
        if kind=='cell':
            h=np.zeros(n,bool); h[rng.permutation(n)[:n//2]]=1; tr=h[I]&h[J]; te=~h[I]&~h[J]
        else:
            tr=rng.random(2278)<.7; te=~tr
        a,b=tr&m,te&m; B=fit_log(Xc[a],Z[a]); p=1/(1+np.exp(-(B[0]+Xc[b]@B[1:])))
        a2,b2=tr&s,te&s; A=np.c_[np.ones(a2.sum()),Xc[a2]]; C=np.linalg.lstsq(A,np.log(Y[a2]),rcond=None)[0]; q=C[0]+Xc[b2]@C[1:]
        out.append([ev(Z[b],p),auc(Z[b],p),ev(Y[b2],np.exp(q)),ev(np.log(Y[b2]),q)])
    return np.array(out)*[100,1,100,100]
if __name__=='__main__':
  for nm,m in dict(all=np.ones(2278,bool),diffch=diff,tag=tag).items():
    for k in ('cell','pair'):
        print(nm,k,'5f',run([0,1,2,3,4],m,kind=k).mean(0).round(3))
    for c in range(5): print('  ',names[c],run([c],m).mean(0).round(3))
E
v/bin/python cv.py
```

```
means [0.51386804 0.28168185 0.20017231 0.07947077 0.51211589] [0.35169443 0.27294346 0.25034119 0.20513612 0.36442168]
[[ 1.     0.051  0.038  0.064 -0.036]
 [ 0.051  1.     0.126  0.058 -0.056]
 [ 0.038  0.126  1.     0.107 -0.331]
 [ 0.064  0.058  0.107  1.    -0.047]
 [-0.036 -0.056 -0.331 -0.047  1.   ]]
===== all 2278 441 437
CP5 [ 0.07  0.89  2.31  1.98 -0.23] [0.6849 0.     0.     0.     0.2058]
CP1 [(np.float64(0.21), np.float64(0.1763)), (np.float64(1.24), np.float64(0.0)), (np.float64(2.71), np.float64(0.0)), (np.float64(2.28), np.float64(0.0)), (np.float64(-0.91), np.float64(0.0))]
CS5 [-0.255  0.522  0.349  0.779  0.059] [0.0027 0.     0.0059 0.     0.5494] 0.17605705605867117
CS1 [(np.float64(-0.14), np.float64(0.12)), (np.float64(0.59), np.float64(0.0)), (np.float64(0.59), np.float64(0.0)), (np.float64(0.88), np.float64(0.0)), (np.float64(-0.14), np.float64(0.166))]
raw ~H PearsonRResult(statistic=np.float64(-0.07167481602244326), pvalue=np.float64(0.13466343491320992))
logCS ~H PearsonRResult(statistic=np.float64(-0.06638318878039812), pvalue=np.float64(0.16597173427574183))
CS ~H PearsonRResult(statistic=np.float64(-0.1466539734706549), pvalue=np.float64(0.0021150127654760626))
CP by H [np.float64(0.254), np.float64(0.234), np.float64(0.223), np.float64(0.174), np.float64(0.137), np.float64(0.159), np.float64(0.08), np.float64(0.078)] [264, 509, 470, 373, 285, 201, 112, 64]
===== diffch 2257 428 424
CP5 [ 0.03  0.9   2.3   1.98 -0.18] [0.8476 0.     0.     0.     0.3221]
CP1 [(np.float64(0.18), np.float64(0.2502)), (np.float64(1.24), np.float64(0.0)), (np.float64(2.66), np.float64(0.0)), (np.float64(2.26), np.float64(0.0)), (np.float64(-0.83), np.float64(0.0))]
CS5 [-0.26   0.513  0.35   0.792  0.09 ] [0.0026 0.     0.0073 0.     0.3727] 0.17334282787639343
CS1 [(np.float64(-0.14), np.float64(0.1329)), (np.float64(0.57), np.float64(0.0)), (np.float64(0.59), np.float64(0.0)), (np.float64(0.88), np.float64(0.0)), (np.float64(-0.1), np.float64(0.306))]
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > t.py <<'E'
import pickle,numpy as np
from cch import cch
exec(open('m.py').read().split("print(time.time()")[0])
asg=pickle.load(open('asg.pkl','rb'))
# default assignment: first 46 -> cluster 1; later -> matched
U=[(int(c),1) if (c,1) in cl else None for c in ch[:46]]+[asg[i] for i in range(46,68)]
def rule(c): # c 101+ bins, centre index m
    m=len(c)//2; return any(c[m+k]>c[m+k-1]+c[m+k+1] and c[m+k]>.05 for k in (-1,0,1)), any(c[m+k]>c[m+k-1]+c[m+k+1] for k in (-1,0,1))
S=d['Tag']==0
r1=[];
for k,(i,j) in enumerate(zip(I,J)):
    if U[i] is None or U[j] is None: r1.append((0,0,0,0));continue
    c=cch(cl[U[i]],cl[U[j]]); g=np.sqrt(len(cl[U[i]])*len(cl[U[j]])); a,b=rule(c/g); r1.append((a,b,c.sum(),c[49:52].max()/g))
    if S[k] and ch[i]!=ch[j]: print(U[i],U[j],'file raw %.4f'%d['rawCCHpeakheight'][k],'n1 %d n2 %d'%(len(cl[U[i]]),len(cl[U[j]])),'near0',c[45:56],a,b)
r1=np.array(r1); print('rule full',r1[:,0].sum(),'peak only',r1[:,1].sum(),'peak only & tag0',(r1[:,1].astype(bool)&S).sum(),'full&tag0',(r1[:,0].astype(bool)&S).sum())
print([(U[I[k]],U[J[k]],round(r1[k,3],3)) for k in np.where(r1[:,0]>0)[0]])
# all 95 clusters
E
v/bin/python t.py; v/bin/python -c "
import pickle,numpy as np
d,raw=pickle.load(open('cache.pkl','rb'))
Y=d['CCG_peakH'];s=d['SigPairs']>0
print(np.percentile(Y[s],[0,1,2,5,10,25,50,75,95,100]));print(np.percentile(Y[~s],[0,1,2,5,10,25,50,75,95,100]))
r=d['rawCCHpeakheight'];print(np.percentile(r[s],[0,1,5,50,95,100]))"
```

```
(66, 1) (112, 1) file raw 0.0045 n1 6919 n2 1551 near0 [ 9 13  6 17  6 14  5  7 15 12 15] False True
(66, 1) (69, 2) file raw 0.0082 n1 6919 n2 9140 near0 [75 70 60 60 75 62 59 60 50 55 57] False False
(69, 1) (108, 0) file raw 0.0000 n1 11183 n2 2368 near0 [37 35 25 39 38 34 33 33 41 39 39] False False
(69, 1) (115, 2) file raw 0.0000 n1 11183 n2 12832 near0 [197 169 163 177 151 182 195 158 176 176 198] False False
(72, 1) (78, 1) file raw 0.0000 n1 340 n2 16164 near0 [12  4  6  7  5  6  9  3  9  3  7] False False
(72, 1) (102, 1) file raw 0.0000 n1 340 n2 28084 near0 [12 10 14 13 17  8 14  6 13  8 11] False False
(72, 1) (79, 0) file raw 0.0022 n1 340 n2 2441 near0 [0 0 0 2 2 1 1 1 1 0 0] False False
(76, 1) (103, 1) file raw 0.0000 n1 14380 n2 13165 near0 [239 232 225 213 229 278 239 245 230 240 234] False False
(77, 1) (84, 2) file raw 0.0000 n1 16577 n2 1485 near0 [45 34 23 32 31 29 51 25 29 48 45] False False
(78, 1) (112, 1) file raw 0.0000 n1 16164 n2 1551 near0 [27 21 17 23 31 25 20 25 17 14 19] False False
(79, 1) (69, 2) file raw 0.0000 n1 13441 n2 9140 near0 [141 146 127 130 166 152 139 142 134 125 144] False False
(80, 1) (95, 1) file raw 0.0000 n1 4219 n2 37769 near0 [169 158 166 171 142 146 161 178 191 171 180] False False
(80, 1) (116, 1) file raw 0.0088 n1 4219 n2 12898 near0 [61 66 62 73 60 67 67 59 79 71 69] False False
(83, 1) (93, 1) file raw 0.0000 n1 7289 n2 32339 near0 [278 279 265 259 256 303 302 275 294 256 281] False False
(83, 1) (101, 2) file raw 0.0000 n1 7289 n2 6213 near0 [59 49 57 50 52 56 45 42 54 43 53] False False
(84, 1) (88, 1) file raw 0.0044 n1 6900 n2 1103 near0 [14  6 14 10 11 11 10 18 10 11 10] False False
(85, 1) (125, 1) file raw 0.0000 n1 12346 n2 9315 near0 [179 170 153 147 156 164 155 169 146 150 167] False False
(86, 1) (117, 1) file raw 0.0000 n1 12895 n2 24282 near0 [428 373 400 398 395 423 345 376 375 397 424] False False
(87, 1) (108, 1) file raw 0.0000 n1 40703 n2 9954 near0 [606 534 551 556 578 625 523 578 575 5
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv pip install -q -p v pymupdf && cat > od.py <<'E'
exec(open('g.py').read().split("print('means'")[0])
D=np.zeros((n,n));D[I,J]=D[J,I]=1-d['OD_simi2']
i0,i1=np.unravel_index(D.argmax(),D.shape); x=D[i0]; 
print('embedding max resid',np.abs(np.abs(x[:,None]-x)-D).max(),'span',D.max())
Vm=np.zeros((n,n));Vm[I,J]=Vm[J,I]=d['V_distance']; row=1+(Vm[0]/.2).round().astype(int)
print(sorted(np.round(x,3)))
for r in range(0,8):
    s=row==r
    print(r,(r+1)*.2,s.sum(), 'med x',np.round(np.median(x[s]) if s.any() else np.nan,3),np.round(np.sort(x[s]),2))
E
v/bin/python od.py
v/bin/python -c "
import pymupdf
p=pymupdf.open('paper/10.1016-j.visres.2014.01.008.pdf')
p[2].get_pixmap(dpi=170).save('p3.png'); p[12].get_pixmap(dpi=170).save('p13.png'); p[11].get_pixmap(dpi=150).save('p12.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/p13.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
mkdir -p entries/chu-2014 && cat > entries/chu-2014/pvc5.py <<'E'
"""Loading and measures for CRCNS pvc-5 (Chu, Chien & Hung 2014), version `unversioned`.

The data set holds one monkey, M1: pairwise tables (similarities, distance, correlogram heights and
significance) for the 2278 pairs of 68 units, and the sorted spikes of one 15 min block.

Where the parameters come from. "2.4.3" and the like are sections of the paper; "O1" to "O6" are the open
details listed in the header of claims/chu-2014.yaml.
- CCH: 1 ms bins centred on -50 to 50 ms, coincidences / sqrt(N1 N2) (2.4.3).
- Jitter: 50 ms, 2020 jitters, threshold the per-bin maximum, strength the peak of CCH minus the per-bin median
  (2.4.3). How spikes are jittered is open (O6), and every reading is a parameter.
- Cell cross-validation: half of the cells train, pairs among the others test. Pair cross-validation: 70% of
  the pairs train (2.4.10). 200 splits for explained variance, 20 for tests (O2).
- Explained variance: Eq. 6 on held-out pairs. For strength the prediction is exp of the sum (2.4.8).
- Shuffling: 2.4.11.
Assumptions and standard choices are named in the functions that make them.
"""
import io
import zipfile
import zlib

import fsspec
import numba as nb
import numpy as np
import scipy.io as sio
from scipy import stats

DATASET, VERSION = "pvc-5", "unversioned"
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip"
CHECKSUMS = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/checksums.md5"
ROOT = "crcns-pvc5/"
FACTORS = ["OD", "SF/phase/ori", "STRF", "color", "H distance"]     # x1 to x5
N_UNITS = 68


def rng_for(claim, offset=0):
    """The claim's generator (docs/protocol.md): crc32 of "<paper>/<claim>", plus an offset."""
    return np.random.default_rng(zlib.crc32(f"chu-2014/{claim}".encode()) + offset)


SEEDS = (0, 1000, 2000, 3000, 4000)


# --- loading --------------------------------------------------------------------------------------
def open_zip():
    return zipfile.ZipFile(fsspec.open(URL, block_size=2**20).open())


def load_pairs(z):
    """Every variable of the M1_*.mat files, as flat float arrays of 2278 pairs."""
    out = {}
    for name in ("M1_CCG", "M1_ODsimi", "M1_SF_phase_Ori_simi", "M1_STRFsimi", "M1_Colorsimi", "M1_distance"):
        for k, v in sio.loadmat(io.BytesIO(z.read(f"{ROOT}{name}.mat"))).items():
            if not k.startswith("_"):
                out[k] = v.ravel().astype(float)
    return out


def load_spikes(z):
    """{channel: {cluster: spike times in ms}} of rawSpikeTime, and {channel: sampling rate in the file}."""
    spikes, rate = {}, {}
    for name in z.namelist():
        if name.startswith(ROOT + "rawSpikeTime/times_"):
            m = sio.loadmat(io.BytesIO(z.read(name)), variable_names=["cluster_class", "par"])
            c, ch = m["cluster_class"], int(name.split("_ch")[1][:-4])
            spikes[ch] = {int(k): c[c[:, 0] == k, 1] for k in np.unique(c[:, 0])}
            rate[ch] = float(m["par"]["sr"][0, 0][0, 0])
    return spikes, rate


def square(v, n=N_UNITS):
    """The symmetric unit by unit matrix of a pair vector (pairs in the order (0,1), (0,2), ..., (66,67))."""
    M = np.zeros((n, n))
    i, j = np.triu_indices(n, 1)
    M[i, j] = M[j, i] = v
    return M


def geometry(d):
    """Shank (0-7) and row (0-7, from the top) of each unit, from the pairwise distances. The first unit is put on
    row 1, the only row that keeps every channel on the probe and matches the channels with spike files."""
    H, V = np.rint(square(d["H_distance"]) / .2).astype(int), np.rint(square(d["V_distance"]) / .2).astype(int)
    shank, row = H[0], 1 + V[0]
    assert (abs(shank[:, None] - shank) == H).all() and (abs(row[:, None] - row) == V).all()
    return shank, row


def match_units(d, spikes, channel):
    """The cluster of each unit. No file says which cluster a unit is. The first unit of a channel in the pair
    tables starts as cluster 1; each unit is then given the cluster of its channel whose correlogram peaks with all
    other units (5 ms running mean) lie closest to the deposited ones, two units of a channel never sharing one."""
    keys = [(c, k) for c in spikes for k in spikes[c] if k > 0]
    idx = {k: i for i, k in enumerate(keys)}
    P = np.zeros((len(keys),) * 2)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            s, t = spikes[keys[a][0]][keys[a][1]], spikes[keys[b][0]][keys[b][1]]
            P[a, b] = P[b, a] = np.convolve(cch(s, t), np.ones(5) / 5, "valid").max() / np.sqrt(len(s) * len(t))
    R, seen, unit = square(d["rawCCHpeakheight"]), {}, []
    for c in channel:
        seen[c] = seen.get(c, 0) + 1
        unit.append((c, seen[c]) if (c, seen[c]) in idx else None)

    def cost(u, key):
        v = [abs(P[idx[key], idx[unit[w]]] - R[u, w]) for w in range(len(unit))
             if w != u and unit[w] and unit[w][0] != key[0] and R[u, w] > 0]
        return np.median(v)
    for _ in range(20):
        changed = False
        for c in spikes:
            mine = [u for u in range(len(unit)) if channel[u] == c]
            options = [(c, k) for k in spikes[c] if k > 0]
            if len(mine) == 1:
                best = [min(options, key=lambda k: cost(mine[0], k))]
            else:
                best = min(([a, b] for a in options for b in options if a != b),
                           key=lambda p: sum(cost(u, k) for u, k in zip(mine, p)))
            for u, k in zip(mine, best):
                changed |= unit[u] != k
                unit[u] = k
        if not changed:
            break
    return unit


# --- correlograms ---------------------------------------------------------------------------------
@nb.njit(nogil=True)
def cch(a, b, half=50):
    """Counts of b minus a in 1 ms bins centred on -half..half ms; both trains sorted, in ms."""
    out, lo, m, e = np.zeros(2 * half + 1, np.int64), 0, len(b), half + .5
    for x in a:
        while lo < m and b[lo] < x - e:
            lo += 1
        j = lo
        while j < m and b[j] < x + e:
            out[int(np.floor(b[j] - x + e))] += 1
            j += 1
    return out


@nb.njit(nogil=True)
def _jittered(t, mode):
    """One jitter: mode 0 redraws each spike within its fixed 50 ms window, mode 1 moves it by up to 25 ms."""
    o = np.empty(len(t))
    for i in range(len(t)):
        x = np.floor(t[i] / 50.) * 50. + 50. * np.random.random() if mode == 0 else t[i] + 50. * np.random.random() - 25.
        j = i - 1
        while j >= 0 and o[j] > x:
            o[j + 1] = o[j]
            j -= 1
        o[j + 1] = x
    return o


@nb.njit(parallel=True)
def jitter_pairs(flat, start, stop, I, J, mode, both, n_jit, seed):
    """Per pair: significant (CCH above the per-bin maximum of the jitters in any bin), raw peak and strength (both
    normalised). `both` jitters the two trains, otherwise the first."""
    n = len(I)
    sig, raw, strength = np.zeros(n, np.bool_), np.zeros(n), np.zeros(n)
    for p in nb.prange(n):
        np.random.seed((seed + p) % 4294967295)
        a, b = flat[start[I[p]]:stop[I[p]]], flat[start[J[p]]:stop[J[p]]]
        c = cch(a, b)
        sims = np.empty((101, n_jit), np.int64)
        for k in range(n_jit):
            sims[:, k] = cch(_jittered(a, mode), _jittered(b, mode) if both else b)
        norm, best = np.sqrt(len(a) * len(b)), -1e18
        for q in range(101):
            sig[p] |= c[q] > sims[q].max()
            best = max(best, c[q] - np.median(sims[q]))
        raw[p], strength[p] = c.max() / norm, best / norm
    return sig, raw, strength


# --- models ---------------------------------------------------------------------------------------
def logit(X, y, iters=50):
    """Logistic regression by Newton's method: coefficients (offset first), Wald p-values, converged."""
    A = np.c_[np.ones(len(X)), X]
    b, ok = np.zeros(A.shape[1]), False
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(A @ b, -30, 30)))
        H = A.T @ (A * (p * (1 - p))[:, None])
        s = np.linalg.solve(H, A.T @ (y - p))
        b = b + s
        if abs(s).max() < 1e-8:
            ok = True
            break
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return b, 2 * stats.norm.sf(abs(b / se)), ok


def linear(X, y):
    """Least squares: coefficients (offset first) and t-test p-values."""
    A = np.c_[np.ones(len(X)), X]
    G = np.linalg.inv(A.T @ A)
    b = G @ A.T @ y
    r, df = y - A @ b, len(y) - A.shape[1]
    return b, 2 * stats.t.sf(abs(b / np.sqrt(np.diag(G) * (r @ r) / df)), df)


def loglik_cp(X, y):
    b, _, _ = logit(X, y)
    f = np.c_[np.ones(len(X)), X] @ b
    return float((y * f - np.logaddexp(0, f)).sum())                  # Eq. 4


def loglik_cs(X, y):
    b, _ = linear(X, y)
    r = y - np.c_[np.ones(len(X)), X] @ b
    return float(stats.norm.logpdf(r, scale=np.sqrt((r**2).mean())).sum())       # Eq. 5, on log strength


def ev(y, p):
    """Eq. 6, in percent."""
    return 100 * (1 - ((y - p)**2).sum() / ((y - y.mean())**2).sum())


def auc(y, s):
    r, n1 = stats.rankdata(s), y.sum()
    return (r[y > 0].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def hosmer_lemeshow(y, p, groups=10):
    """Chi square over ten groups of predicted probability, 8 degrees of freedom (the paper's printed values)."""
    parts = np.array_split(np.argsort(p, kind="stable"), groups)
    chi = sum((y[g].sum() - p[g].sum())**2 / (p[g].mean() * (1 - p[g].mean()) * len(g)) for g in parts)
    return chi, stats.chi2.sf(chi, groups - 2)


class Pairs:
    """The pairs of a model: factors X, significance Z, strength Y and the units (i, j) of each pair.
    The log of a zero strength does not exist, so the strength model uses significant pairs with Y > 0."""

    def __init__(self, X, Z, Y, i, j, n=N_UNITS):
        self.X, self.Z, self.Y, self.i, self.j, self.n = X, Z.astype(float), Y, i, j, n
        self.s = (Z > 0) & (Y > 0)

    def keep(self, m):
        return Pairs(self.X[m], self.Z[m], self.Y[m], self.i[m], self.j[m], self.n)

    def split(self, rng, kind="cell"):
        if kind == "cell":
            half = np.zeros(self.n, bool)
            half[rng.permutation(self.n)[:self.n // 2]] = True
            return half[self.i] & half[self.j], ~half[self.i] & ~half[self.j]
        train = np.zeros(len(self.Z), bool)
        train[rng.permutation(len(self.Z))[:int(round(.7 * len(self.Z)))]] = True
        return train, ~train


def cross_validate(data, cols, rng, n=200, kind="cell", splits=None):
    """Both models with the factors `cols` over n splits. Returns arrays over splits: explained variance (percent)
    of CP and CS, of CS on the log scale, the squared correlation of held-out data and prediction, AUC, the
    Hosmer-Lemeshow test, coefficients and p-values (without the offset), and the number of failed fits."""
    keys = "cp cs cs_log r2_cp r2_cs auc hl_chi hl_p b_cp b_cs p_cp p_cs".split()
    out, failed = {k: [] for k in keys}, 0
    for k in range(n):
        tr, te = splits[k] if splits is not None else data.split(rng, kind)
        X, s = data.X[:, cols], data.s
        b, p, ok = logit(X[tr], data.Z[tr])
        failed += not ok
        q = 1 / (1 + np.exp(-(b[0] + X[te] @ b[1:])))
        z = data.Z[te]
        c, pc = linear(X[tr & s], np.log(data.Y[tr & s]))
        g, y = c[0] + X[te & s] @ c[1:], data.Y[te & s]
        chi, hp = hosmer_lemeshow(z, q)
        for key, v in zip(keys, (ev(z, q), ev(y, np.exp(g)), ev(np.log(y), g), 100 * np.corrcoef(z, q)[0, 1]**2,
                                 100 * np.corrcoef(y, np.exp(g))[0, 1]**2, auc(z, q), chi, hp,
                                 b[1:], c[1:], p[1:], pc[1:])):
            out[key].append(v)
    out = {k: np.array(v) for k, v in out.items()}
    out["failed"] = failed
    return out


def z_p(v, null=0.):
    """The z-test of 2.4.10: mean over splits minus the null, over the SD across splits; two-sided p."""
    v = np.asarray(v)
    return 2 * stats.norm.sf(abs((v.mean(0) - null) / v.std(0, ddof=1)))


def p_readings(r, m, k=0):
    """O4, the p-value of factor k of a cross-validated model for measure m ("cp" or "cs"): (a) the median p of the
    training fits, (b) the z-test of the coefficient over splits, (c) the z-test of the explained variance."""
    return {"a": float(np.median(r["p_" + m][:, k])), "b": float(z_p(r["b_" + m][:, k])), "c": float(z_p(r[m]))}


def shuffled(data, position, rate, rng):
    """2.4.11: each pair takes the significance and strength of another pair, whose units each lie within one contact
    (0.2 mm) of the unit they replace along `position` (shank, or row) and fire within 5 sp/s of it."""
    near = (abs(position[:, None] - position) <= 1) & (abs(rate[:, None] - rate) <= 5)
    where = -np.ones((data.n, data.n), int)
    where[data.i, data.j] = where[data.j, data.i] = np.arange(len(data.Z))
    take = np.empty(len(data.Z), int)
    for p, (i, j) in enumerate(zip(data.i, data.j)):
        c = np.unique(where[np.ix_(near[i], near[j])])
        c = c[(c >= 0) & (c != p)]
        take[p] = rng.choice(c) if len(c) else p
    return Pairs(data.X, data.Z[take], data.Y[take], data.i, data.j, data.n), int((take == np.arange(len(take))).sum())
E
cd $TMPDIR/w && cat > ex1.py <<'E'
import sys,time,pickle,numpy as np
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
z=open_zip(); d=load_pairs(z); spikes,sr=load_spikes(z)
i,j=np.triu_indices(68,1); shank,row=geometry(d); channel=65+8*shank+row
t=time.time(); unit=match_units(d,spikes,channel); print('match',time.time()-t); print([(int(a[0]),a[1],len(spikes[a[0]][a[1]])) if a else None for a in unit])
print('second units',[(int(a[0]),a[1]) if a else None for a in unit[46:]])
X=np.c_[d['OD_simi2'],d['SF_phase_Ori_simi'],d['STRFsimi'],d['color_simi'],d['H_distance']]
have=np.array([u is not None for u in unit])
flat=np.concatenate([spikes[u[0]][u[1]] if u else np.zeros(0) for u in unit]); ln=np.array([len(spikes[u[0]][u[1]]) if u else 0 for u in unit]); stop=np.cumsum(ln); start=stop-ln
m=have[i]&have[j]; I,J=i[m],j[m]
jitter_pairs(flat,start,stop,I[:2],J[:2],0,False,10,1)
t=time.time(); jitter_pairs(flat,start,stop,I[:60],J[:60],0,False,2020,1); print('60 pairs',time.time()-t)
pickle.dump((d,spikes,unit,shank,row,X,i,j,flat,start,stop,m,I,J,ln),open('st.pkl','wb'))
E
v/bin/python ex1.py; date -u
```

```
match 0.701399564743042
[(66, 1, 6919), (67, 1, 2507), (68, 1, 7017), (69, 1, 11183), (70, 1, 8910), (72, 1, 340), (76, 1, 14380), (77, 1, 16577), (78, 1, 16164), (79, 1, 13441), (80, 1, 4219), (82, 1, 9441), (83, 1, 7289), (84, 1, 6900), (85, 1, 12346), (86, 1, 12895), (87, 1, 40703), (88, 1, 1103), (90, 1, 6924), (91, 1, 12711), (92, 1, 15481), (93, 1, 32339), (94, 1, 1685), (95, 1, 37769), (98, 1, 9998), (99, 1, 19872), (100, 1, 29771), (101, 1, 22729), (102, 1, 28084), (103, 1, 13165), (106, 1, 2243), (107, 1, 9166), (108, 1, 9954), (109, 1, 12568), (110, 1, 14392), (111, 1, 23861), (112, 1, 1551), (114, 1, 16073), (115, 1, 15541), (116, 1, 12898), (117, 1, 24282), (122, 1, 13904), (123, 1, 26589), (124, 1, 15163), (125, 1, 9315), (126, 1, 14038), (66, 2, 3455), (69, 2, 9140), (77, 2, 6261), (79, 2, 3845), (83, 2, 9073), (84, 2, 1485), (85, 2, 10045), (87, 2, 1819), (92, 2, 6344), (95, 2, 13478), (98, 2, 1067), (99, 2, 3938), (100, 2, 6801), (101, 2, 6213), (103, 2, 516), (108, 2, 3901), (114, 2, 6219), (115, 2, 12832), (116, 2, 2955), (122, 2, 8368), (126, 2, 10046), None]
second units [(66, 2), (69, 2), (77, 2), (79, 2), (83, 2), (84, 2), (85, 2), (87, 2), (92, 2), (95, 2), (98, 2), (99, 2), (100, 2), (101, 2), (103, 2), (108, 2), (114, 2), (115, 2), (116, 2), (122, 2), (126, 2), None]
60 pairs 6.956521987915039
Tue Dec 22 05:35:52 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p='entries/chu-2014/pvc5.py'
s=open(p).read()
a=s.index("@nb.njit(nogil=True)\ndef _jittered"); b=s.index("# --- models ---")
new='''@nb.njit(nogil=True, fastmath=True)
def _add(a, raster, out):
    """Adds to out[q] the number of spikes in the 1 ms bin a[i] + q - 50 of the raster (padded by 100 bins)."""
    for t in a:
        w = raster[t + 50:t + 151]
        for q in range(101):
            out[q] += w[q]


@nb.njit(nogil=True)
def _jitter(t, mode, out):
    """One jitter of binned spike times. Mode 0 redraws each spike within its fixed 50 ms window; mode 1 moves it by
    up to 25 ms either way (O6)."""
    for k in range(len(t)):
        out[k] = t[k] // 50 * 50 + int(np.random.random() * 50) if mode == 0 else t[k] + int(np.random.random() * 51) - 25


@nb.njit(parallel=True)
def jitter_pairs(flat, start, stop, I, J, mode, both, n_jit, seed):
    """Per pair: significant (CCH above the per-bin maximum of the jitters in any bin), raw peak and strength (both
    normalised). `flat` holds the spike times of all units in whole 1 ms bins (2.4.3 bins at 1 ms). `both` jitters
    the two trains, otherwise only the first."""
    n, length = len(I), flat.max() + 201
    sig, raw, strength = np.zeros(n, np.bool_), np.zeros(n), np.zeros(n)
    for p in nb.prange(n):
        np.random.seed((seed + p) % 4294967295)
        a, b = flat[start[I[p]]:stop[I[p]]], flat[start[J[p]]:stop[J[p]]]
        raster = np.zeros(length, np.int32)
        for t in b:
            raster[t + 100] += 1
        c, sims = np.zeros(101, np.int32), np.zeros((n_jit, 101), np.int32)
        _add(a, raster, c)
        ja, jb = a.copy(), b.copy()
        for k in range(n_jit):
            _jitter(a, mode, ja)
            if both:
                for t in jb:
                    raster[t + 100] = 0
                if k == 0:
                    raster[:] = 0
                _jitter(b, mode, jb)
                for t in jb:
                    raster[t + 100] += 1
            _add(ja, raster, sims[k])
        norm, best = np.sqrt(len(a) * len(b)), -1e18
        for q in range(101):
            sig[p] |= c[q] > sims[:, q].max()
            best = max(best, c[q] - np.median(sims[:, q]))
        raw[p], strength[p] = c.max() / norm, best / norm
    return sig, raw, strength


'''
s=s[:a]+new+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch.py; cd $TMPDIR/w && cat > ex2.py <<'E'
import sys,time,pickle,numpy as np
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
d,spikes,unit,shank,row,X,i,j,flat,start,stop,m,I,J,ln=pickle.load(open('st.pkl','rb'))
fb=np.floor(flat).astype(np.int64)
jitter_pairs(fb,start,stop,I[:2],J[:2],0,False,10,1)
s=np.arange(0,2211,25)
for mode,both in ((0,False),(0,True),(1,False),(1,True)):
    t=time.time(); r=jitter_pairs(fb,start,stop,I[s],J[s],mode,both,2020,1); print(mode,both,len(s),time.time()-t,r[0].sum(), (r[0]==(d['SigPairs'][m][s]>0)).mean(), np.corrcoef(r[2],d['CCG_peakH'][m][s])[0,1],np.median(r[2]),np.median(d['CCG_peakH'][m][s]))
E
v/bin/python ex2.py
```

```
0 False 89 14.675570011138916 24 0.8426966292134831 0.7400624732037715 0.0033106216649428527 0.0008009236864882779
0 True 89 20.95157217979431 21 0.8539325842696629 0.7374439538221992 0.0032675965383450315 0.0008009236864882779
1 False 89 14.498152494430542 22 0.8426966292134831 0.7246279338858899 0.0031906892914586476 0.0008009236864882779
1 True 89 20.575940132141113 22 0.8651685393258427 0.7392686827260716 0.003133450348572951 0.0008009236864882779
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch2.py <<'E'
p='entries/chu-2014/pvc5.py'
s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("raster = np.zeros(length, np.int32)","raster = np.zeros(length, np.uint16)")
r("c, sims = np.zeros(101, np.int32), np.zeros((n_jit, 101), np.int32)","c, sims = np.zeros(101, np.uint16), np.zeros((n_jit, 101), np.uint16)")
r("        a, b = flat[start[I[p]]:stop[I[p]]], flat[start[J[p]]:stop[J[p]]]\n        raster","        a, b = flat[start[I[p]]:stop[I[p]]], flat[start[J[p]]:stop[J[p]]]\n        if len(a) > len(b):\n            a, b = b, a\n        raster")
r("""`both` jitters
    the two trains, otherwise only the first.\"""","""`both` jitters
    the two trains, otherwise only the one with fewer spikes (the paper does not say which; this one is faster).\"""")
r("sig[p] |= c[q] > sims[:, q].max()\n            best = max(best, c[q] - np.median(sims[:, q]))","sig[p] |= c[q] > sims[:, q].max()\n            best = max(best, float(c[q]) - np.median(sims[:, q]))")
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch2.py; cd $TMPDIR/w && sed -i 's/s=np.arange(0,2211,25)/s=np.arange(0,2211,50)/' ex2.py && v/bin/python ex2.py
cat > sm.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
from scipy.ndimage import gaussian_filter1d as g1, uniform_filter1d as u1
d,spikes,unit,shank,row,X,i,j,flat,start,stop,m,I,J,ln=pickle.load(open('st.pkl','rb'))
rng=np.random.default_rng(0); s=np.arange(0,2211,12); P,R=d['CCG_peakH'][m][s],d['rawCCHpeakheight'][m][s]; ok=R>0
C=[];M=[]
for p in s:
    a=flat[start[I[p]]:stop[I[p]]]; b=flat[start[J[p]]:stop[J[p]]]; g=np.sqrt(len(a)*len(b))
    C.append(cch(a,b,70)/g); M.append(np.mean([cch(np.sort(np.floor(a/50)*50+50*rng.random(len(a))),b,70) for _ in range(20)],0)/g)
C,M=np.array(C),np.array(M)
def rep(nm,f):
    c,q=f(C)[:,20:121],f(M)[:,20:121]; r=c.max(1); st=(c-q).max(1)
    print('%-8s raw: ratio %.2f mad %.4f r %.3f | strength: ratio %.2f r %.3f'%(nm,np.median(r[ok]/R[ok]),np.median(abs(r-R)[ok]),np.corrcoef(r[ok],R[ok])[0,1],np.median(st[ok]/P[ok]),np.corrcoef(st[ok],P[ok])[0,1]))
rep('none',lambda x:x)
for w in (3,5,7,9,11,15,21): rep('box%d'%w,lambda x:u1(x,w,axis=1))
for w in (1,2,3,4,5,7): rep('gau%d'%w,lambda x:g1(x,w,axis=1))
E
v/bin/python sm.py
```

```
0 False 45 2.839186429977417 14 0.8222222222222222 0.8258054300159147 0.0026594956960636824 0.0008216225438104109
0 True 45 8.129826784133911 18 0.7777777777777778 0.8261661375757208 0.002792181890706023 0.0008216225438104109
1 False 45 2.9258100986480713 14 0.8222222222222222 0.8138736929596229 0.002792181890706023 0.0008216225438104109
1 True 45 7.7861809730529785 16 0.8222222222222222 0.8273485760236304 0.002792181890706023 0.0008216225438104109
none     raw: ratio 1.22 mad 0.0027 r 0.943 | strength: ratio 3.96 r 0.753
box3     raw: ratio 1.10 mad 0.0014 r 0.963 | strength: ratio 2.35 r 0.830
box5     raw: ratio 1.07 mad 0.0010 r 0.968 | strength: ratio 1.88 r 0.850
box7     raw: ratio 1.05 mad 0.0009 r 0.969 | strength: ratio 1.60 r 0.872
box9     raw: ratio 1.04 mad 0.0009 r 0.971 | strength: ratio 1.41 r 0.874
box11    raw: ratio 1.02 mad 0.0009 r 0.971 | strength: ratio 1.28 r 0.876
box15    raw: ratio 1.00 mad 0.0009 r 0.971 | strength: ratio 1.07 r 0.871
box21    raw: ratio 0.98 mad 0.0010 r 0.972 | strength: ratio 0.82 r 0.865
gau1     raw: ratio 1.09 mad 0.0012 r 0.964 | strength: ratio 2.19 r 0.830
gau2     raw: ratio 1.04 mad 0.0010 r 0.969 | strength: ratio 1.51 r 0.860
gau3     raw: ratio 1.02 mad 0.0009 r 0.970 | strength: ratio 1.22 r 0.870
gau4     raw: ratio 1.00 mad 0.0009 r 0.971 | strength: ratio 1.03 r 0.869
gau5     raw: ratio 0.98 mad 0.0010 r 0.971 | strength: ratio 0.92 r 0.865
gau7     raw: ratio 0.97 mad 0.0010 r 0.971 | strength: ratio 0.70 r 0.856
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > ex3.py <<'E'
import sys,time,pickle,numpy as np
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
d,spikes,unit,shank,row,X,i,j,*_=pickle.load(open('st.pkl','rb'))
A=Pairs(X,d['SigPairs'],d['CCG_peakH'],i,j); same=(d['H_distance']==0)&(d['V_distance']==0)
D={'a':A,'b':A.keep(~same),'c':A.keep(d['Tag']>0)}
for k,D_ in D.items():
    t=time.time(); r=cross_validate(D_,[0,1,2,3,4],np.random.default_rng(1)); 
    f=lambda v:'%.2f±%.2f med %.2f sd %.1f'%(v.mean(),v.std()/200**.5,np.median(v),v.std())
    print(k,'cell',time.time()-t,'CP',f(r['cp']),'r2',f(r['r2_cp']),'CS',f(r['cs']),'log',f(r['cs_log']),'r2',f(r['r2_cs']),'auc',f(r['auc']),'HL',np.median(r['hl_chi']),np.median(r['hl_p']),'failed',r['failed'])
    print('   betas',r['b_cp'].mean(0).round(2),r['b_cs'].mean(0).round(2))
    r=cross_validate(D_,[0,1,2,3,4],np.random.default_rng(1),kind='pair'); print(k,'pair','CP',f(r['cp']),f(r['r2_cp']),'CS',f(r['cs']),f(r['r2_cs']),'auc',f(r['auc']))
    b,p,_=logit(D_.X,D_.Z); print('  HL full',hosmer_lemeshow(D_.Z,1/(1+np.exp(-(b[0]+D_.X@b[1:])))),'LR cp',2*(loglik_cp(D_.X,D_.Z)-loglik_cp(D_.X[:,1:4],D_.Z)),'cs',2*(loglik_cs(D_.X[D_.s],np.log(D_.Y[D_.s]))-loglik_cs(D_.X[D_.s][:,1:4],np.log(D_.Y[D_.s]))))
    for c in range(5):
        r=cross_validate(D_,[c],np.random.default_rng(2)); print('  ',FACTORS[c],'CP',f(r['cp']),'r2',round(r['r2_cp'].mean(),2),'CS',f(r['cs']),'r2',round(r['r2_cs'].mean(),2),{m:{k:round(v,3) for k,v in p_readings(r,m).items()} for m in('cp','cs')}, r['b_cp'].mean().round(2),r['b_cs'].mean().round(2))
E
v/bin/python ex3.py
```

```
a cell 0.12200284004211426 CP 6.25±0.54 med 7.85 sd 7.6 r2 10.52±0.25 med 10.28 sd 3.6 CS -9.56±2.87 med 0.94 sd 40.7 log -13.80±3.21 med -0.27 sd 45.4 r2 17.77±0.58 med 17.75 sd 8.2 auc 0.70±0.00 med 0.70 sd 0.0 HL 32.705391259705365 7.199338683912912e-05 failed 0
   betas [ 0.05  0.89  2.39  2.01 -0.2 ] [-0.25  0.46  0.38  0.8   0.06]
a pair CP 12.03±0.16 med 12.14 sd 2.2 12.47±0.17 med 12.42 sd 2.4 CS 14.50±0.55 med 14.59 sd 7.8 22.14±0.42 med 21.91 sd 6.0 auc 0.71±0.00 med 0.71 sd 0.0
  HL full (np.float64(31.196562120806774), np.float64(0.00012962301065160884)) LR cp 1.8085458239663694 cs 9.60599787777494
   OD CP -3.70±0.32 med -2.01 sd 4.6 r2 0.3 CS -28.49±2.24 med -16.93 sd 31.7 r2 1.36 {'cp': {'a': 0.336, 'b': 0.463, 'c': 0.418}, 'cs': {'a': 0.339, 'b': 0.497, 'c': 0.369}} 0.26 -0.16
   SF/phase/ori CP -2.13±0.34 med -0.81 sd 4.7 r2 2.16 CS -17.64±2.05 med -6.22 sd 28.9 r2 9.38 {'cp': {'a': 0.003, 'b': 0.026, 'c': 0.654}, 'cs': {'a': 0.025, 'b': 0.079, 'c': 0.543}} 1.25 0.55
   STRF CP 4.36±0.32 med 5.05 sd 4.5 r2 8.13 CS -17.07±2.00 med -6.37 sd 28.2 r2 8.66 {'cp': {'a': 0.0, 'b': 0.0, 'c': 0.33}, 'cs': {'a': 0.017, 'b': 0.045, 'c': 0.547}} 2.72 0.58
   color CP 0.34±0.33 med 1.47 sd 4.7 r2 4.56 CS -9.88±1.90 med -1.67 sd 26.9 r2 15.69 {'cp': {'a': 0.0, 'b': 0.002, 'c': 0.942}, 'cs': {'a': 0.001, 'b': 0.003, 'c': 0.714}} 2.19 0.86
   H distance CP -2.02±0.32 med -0.54 sd 4.6 r2 1.74 CS -24.08±2.17 med -11.19 sd 30.6 r2 2.97 {'cp': {'a': 0.003, 'b': 0.004, 'c': 0.658}, 'cs': {'a': 0.518, 'b': 0.363, 'c': 0.433}} -0.94 -0.12
b cell 0.11505341529846191 CP 5.41±0.55 med 7.06 sd 7.7 r2 9.90±0.25 med 9.62 sd 3.5 CS -12.26±2.77 med 0.04 sd 39.1 log -15.41±3.25 med -1.53 sd 45.9 r2 17.28±0.57 med 17.48 sd 8.1 auc 0.69±0.00 med 0.69 sd 0.0 HL 33.435878585177434 5.163350243900596e-05 failed 0
   betas [ 0.02  0.9   2.37  2.01 -0.15] [-0.26  0.45  0.38  0.82  0.1 ]
b pair CP 11.61±0.15 med 11.64 sd 2.1 12.10±0.17 med 11.91 sd 2.4 CS 15.13±0.55 med 15.90 sd 7.7 22.42±
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > ex4.py <<'E'
import sys,time,pickle,numpy as np
from scipy import stats
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
d,spikes,unit,shank,row,X,i,j,flat,start,stop,m,I,J,ln=pickle.load(open('st.pkl','rb'))
Z=d['SigPairs']>0; Y=d['CCG_peakH']; raw=d['rawCCHpeakheight']; H=d['H_distance']; same=(H==0)&(d['V_distance']==0)
O={'a':np.ones(2278,bool),'b':~same,'c':d['Tag']>0}
print('skew OD',stats.skew(X[:,0]),np.histogram(X[:,0],np.arange(-1,1.01,.2))[0],np.histogram(X[:,0],np.linspace(-1,1,21))[0])
for k in (1,2,3): print(FACTORS[k],[list(map(int,np.histogram(X[:,k],np.linspace(-1,1,w+1))[0])) for w in (20,10,40)])
for o,mk in O.items():
    med=np.array([[np.median(X[mk&(np.rint(H/.2)==h),k]) for h in range(8)] for k in range(4)]); print(o,med.round(3),'slopes',[round(np.polyfit(np.arange(8)*.2,x,1)[0],3) for x in med])
r=ln/922.6; have=ln>0
print('rates units68',r[have].mean(),stats.sem(r[have]),'>=500 all',np.mean([len(t)/922.6 for c in spikes for k,t in spikes[c].items() if k>0 and len(t)>=500]),'pairs',np.mean((r[I]+r[J])/2),stats.sem((r[I]+r[J])/2))
from itertools import product
for o,mk in O.items():
    s=mk&Z; print(o,'raw~H',stats.pearsonr(raw[s],H[s]),'spearman',stats.spearmanr(raw[s],H[s]))
D=1-square(d['OD_simi2'])*1.; np.fill_diagonal(D,0); x=D[np.unravel_index(D.argmax(),D.shape)[0]]
for c in (.7737,.887,1.0):
    od=c-x; 
    for nm,l in (('thirds',1/3),('0.4',.4)):
        cl=np.where(od<-l,0,np.where(od>l,2,1))
        for lay,lm in (('all',np.ones(2278,bool)),('L4',np.isin(row[i],(4,5))&np.isin(row[j],(4,5)))):
            t={}
            for a,b in ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2)):
                q=lm&(np.minimum(cl[i],cl[j])==a)&(np.maximum(cl[i],cl[j])==b); s=q&Z&(Y>0)
                t['CBI'[a]+'CBI'[b]]=(int(q.sum()),int((q&Z).sum()),round((q&Z).sum()/max(q.sum(),1),3),round(np.log10(Y[s]).mean(),2) if s.any() else None, round(1e3*Y[s].mean(),2) if s.any() else None)
            print(c,nm,lay,np.bincount(cl,minlength=3),'med',round(np.median(od),2),t)
for o,mk in O.items():
  dv=np.abs(row[i]-row[j])
  for lim in (0,1):
    n_=mk&(dv<=lim); f=mk&(dv>lim); g=lambda q:(int((q&Z).sum()),round((q&Z).sum()/q.sum(),3),round(np.log10(Y[q&Z&(Y>0)]).mean(),3))
    cells=np.zeros((7,7)); np.add.at(cells,(np.minimum(row[i],row[j])[mk&Z]-1,np.maximum(row[i],row[j])[mk&Z]-1),1)
    a,b=np.triu_indices(7); near=(b-a)<=lim; print(o,lim,'near',g(n_),'far',g(f),'sig/bin',cells[a,b][near].mean(),cells[a,b][~near].mean())
  print(' same depth profile',[g(mk&(row[i]==q)&(row[j]==q)) for q in range(1,8)],np.bincount(row))
E
v/bin/python ex4.py
```

```
skew OD -0.7992466132309358 [  0   8  23  60 138 202 309 463 508 565] [  0   0   5   3  10  13  29  31  61  77  94 108 142 168 219 243 240 268
 289 278]
SF/phase/ori [[0, 0, 0, 0, 1, 5, 15, 52, 110, 195, 260, 269, 308, 286, 234, 198, 184, 119, 39, 3], [0, 0, 6, 67, 305, 529, 594, 432, 303, 42], [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 2, 9, 6, 19, 33, 41, 69, 80, 115, 134, 126, 109, 160, 153, 155, 165, 121, 121, 113, 106, 92, 94, 90, 78, 41, 28, 11, 3, 0]]
STRF [[0, 0, 0, 1, 0, 10, 31, 62, 121, 263, 376, 362, 285, 252, 201, 158, 100, 44, 10, 2], [0, 1, 10, 93, 384, 738, 537, 359, 144, 12], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 2, 8, 11, 20, 23, 39, 49, 72, 110, 153, 177, 199, 184, 178, 152, 133, 138, 114, 100, 101, 86, 72, 53, 47, 26, 18, 7, 3, 2, 0]]
color [[0, 0, 0, 1, 2, 10, 30, 118, 261, 431, 438, 387, 282, 167, 77, 46, 19, 6, 3, 0], [0, 1, 12, 148, 692, 825, 449, 123, 25, 3], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 4, 6, 8, 22, 43, 75, 118, 143, 198, 233, 215, 223, 221, 166, 161, 121, 99, 68, 36, 41, 23, 23, 8, 11, 4, 2, 2, 1, 0, 0]]
a [[0.586 0.585 0.572 0.603 0.523 0.574 0.557 0.563]
 [0.309 0.288 0.287 0.293 0.252 0.235 0.198 0.229]
 [0.378 0.304 0.22  0.174 0.127 0.081 0.05  0.058]
 [0.059 0.084 0.06  0.077 0.076 0.047 0.031 0.033]] slopes [np.float64(-0.023), np.float64(-0.072), np.float64(-0.237), np.float64(-0.029)]
b [[0.573 0.585 0.572 0.603 0.523 0.574 0.557 0.563]
 [0.307 0.288 0.287 0.293 0.252 0.235 0.198 0.229]
 [0.355 0.304 0.22  0.174 0.127 0.081 0.05  0.058]
 [0.058 0.084 0.06  0.077 0.076 0.047 0.031 0.033]] slopes [np.float64(-0.017), np.float64(-0.071), np.float64(-0.227), np.float64(-0.028)]
c [[0.573 0.586 0.572 0.59  0.527 0.572 0.573 0.563]
 [0.305 0.294 0.287 0.293 0.264 0.236 0.203 0.232]
 [0.356 0.307 0.219 0.174 0.127 0.082 0.05  0.062]
 [0.058 0.084 0.06  0.074 0.076 0.045 0.031 0.04 ]] slopes [np.float64(-0.012), np.float64(-0.068), np.float64(-0.226), np.float64(-0.026)]
rates units68 12.492291415241159 1.1702802562946604 >=500 all 10.301346436399546 pa
[... 25 more lines not kept]
```

**Agent**

Most of the exploratory numbers are settled. Before writing the notebook I'm speeding up the jitter test, because all four readings of open detail O6 (how spikes are jittered) have to be run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch3.py <<'E'
p='entries/chu-2014/pvc5.py'
s=open(p).read()
a=s.index("@nb.njit(parallel=True)\ndef jitter_pairs"); b=s.index("# --- models ---")
s=s[:a]+'''@nb.njit(parallel=True)
def _jitter_all(flat, start, stop, order, mode, both, n_jit, seed):
    """order: units from fewest to most spikes. Each unit is the reference b of all pairs with an earlier unit a."""
    n, length = len(order), flat.max() + 201
    sig, raw, strength = np.zeros((n, n), np.bool_), np.zeros((n, n)), np.zeros((n, n))
    for y in nb.prange(1, n):
        np.random.seed((seed + y) % 4294967295)
        b = flat[start[order[y]]:stop[order[y]]]
        raster = np.zeros(length, np.uint16)
        for t in b:
            raster[t + 100] += 1
        c, sims = np.zeros((y, 101), np.uint16), np.zeros((y, n_jit, 101), np.uint16)
        for x in range(y):
            _add(flat[start[order[x]]:stop[order[x]]], raster, c[x])
        jb = b.copy()
        for k in range(n_jit):
            if both:
                for t in jb:
                    raster[t + 100] = 0
                _jitter(b, mode, jb)
                for t in jb:
                    raster[t + 100] += 1
            for x in range(y):
                a = flat[start[order[x]]:stop[order[x]]]
                ja = np.empty(len(a), a.dtype)
                _jitter(a, mode, ja)
                _add(ja, raster, sims[x, k])
        for x in range(y):
            norm, best = np.sqrt((stop[order[x]] - start[order[x]]) * len(b)), -1e18
            for q in range(101):
                sig[x, y] |= c[x, q] > sims[x, :, q].max()
                best = max(best, float(c[x, q]) - np.median(sims[x, :, q]))
            raw[x, y], strength[x, y] = c[x].max() / norm, best / norm
    return sig, raw, strength


def jitter_test(trains, mode, both, seed, n_jit=2020):
    """2.4.3 for every pair of the trains (in ms, put in whole 1 ms bins): matrices of significance (CCH above the
    per-bin maximum of the jitters in any bin of -50 to 50 ms), raw peak and strength (peak of CCH minus the per-bin
    median), both over sqrt(N1 N2). `both` jitters the two trains, otherwise only the one with fewer spikes."""
    n = np.array([len(t) for t in trains])
    flat, stop, order = np.floor(np.concatenate(trains)).astype(np.int64), np.cumsum(n), np.argsort(n, kind="stable")
    with nb.parallel_chunksize(1):
        out = _jitter_all(flat, stop - n, stop, order, mode, both, n_jit, seed)
    full = []
    for m in out:
        f = np.zeros_like(m)
        f[np.ix_(order, order)] = m | m.T if m.dtype == bool else m + m.T
        full.append(f)
    return full


'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch3.py; cd $TMPDIR/w && cat > ex5.py <<'E'
import sys,time,pickle,numpy as np
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
d,spikes,unit,*_=pickle.load(open('st.pkl','rb'))
tr=[spikes[c][k] for c,k in unit[:67]]; S=square(d['SigPairs'])[:67,:67]>0; P=square(d['CCG_peakH'])[:67,:67]
jitter_test(tr[:3],0,False,1,10)
sub=list(range(0,67,3)); 
for mode in (0,1):
  for both in (False,True):
    t=time.time(); g,r,s=jitter_test([tr[k] for k in sub],mode,both,1); a,b=np.triu_indices(len(sub),1); so,po=S[np.ix_(sub,sub)],P[np.ix_(sub,sub)]
    print(mode,both,len(a),round(time.time()-t,1),'s; sig',g[a,b].sum(),'file',so[a,b].sum(),'agree',(g[a,b]==so[a,b]).mean().round(3),'r',np.corrcoef(s[a,b],po[a,b])[0,1].round(3))
E
v/bin/python ex5.py; date -u
```

```
0 False 253 23.2 s; sig 56 file 55 agree 0.767 r 0.494
0 True 253 23.6 s; sig 58 file 55 agree 0.775 r 0.507
1 False 253 21.1 s; sig 46 file 55 agree 0.775 r 0.47
1 True 253 25.1 s; sig 50 file 55 agree 0.767 r 0.503
Tue Dec 22 05:41:33 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > mb.py <<'E'
import sys,time,numpy as np, numba as nb
sys.path.insert(0,'entries/chu-2014')
from pvc5 import _add,_jitter
@nb.njit(nogil=True)
def add2(a,r,out):
    for i in range(len(a)):
        s=a[i]+50
        for q in range(101): out[q]=out[q]+r[s+q]
@nb.njit(nogil=True)
def add3(a,r,out):
    # four spikes at a time
    n=len(a)//4*4
    for i in range(0,n,4):
        s0=a[i]+50;s1=a[i+1]+50;s2=a[i+2]+50;s3=a[i+3]+50
        for q in range(101): out[q]+=r[s0+q]+r[s1+q]+r[s2+q]+r[s3+q]
    for i in range(n,len(a)):
        for q in range(101): out[q]+=r[a[i]+50+q]
@nb.njit(nogil=True)
def jit2(t,mode,out):
    for k in range(len(t)): out[k]=t[k]//50*50+np.random.randint(0,50)
@nb.njit(nogil=True)
def jit3(base,out,s):
    x=s
    for k in range(len(base)):
        x^=(x<<np.uint64(13)); x^=(x>>np.uint64(7)); x^=(x<<np.uint64(17))
        out[k]=base[k]+np.int64(((x>>np.uint64(32))*np.uint64(50))>>np.uint64(32))
    return x
rng=np.random.default_rng(0); a=np.sort(rng.integers(0,922000,10000)); r=np.zeros(922300,np.uint16); r[rng.integers(100,922000,12000)]+=1; o=np.zeros(101,np.uint16); j=a.copy()
def tm(f,*x):
    f(*x); t=time.time(); 
    for _ in range(300): f(*x)
    return (time.time()-t)/300/1e4*1e9
for n,f,x in (('_add',_add,(a,r,o)),('add2',add2,(a,r,o)),('add3',add3,(a,r,o)),('_jit0',_jitter,(a,0,j)),('_jit1',_jitter,(a,1,j)),('jit2',jit2,(a,0,j)),('jit3',jit3,(a,j,np.uint64(88172645463325252)))): print(n,round(tm(f,*x),2),'ns/spike')
E
v/bin/python mb.py; lscpu | grep -E "Model name|Thread|Core"
```

```
_add 4.04 ns/spike
add2 32.47 ns/spike
add3 31.33 ns/spike
_jit0 6.65 ns/spike
_jit1 6.36 ns/spike
jit2 4.93 ns/spike
jit3 1.46 ns/spike
Model name:                              AMD EPYC 9V45 96-Core Processor
Thread(s) per core:                      2
Core(s) per socket:                      2
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch4.py <<'E'
p='entries/chu-2014/pvc5.py'
s=open(p).read()
a=s.index("@nb.njit(nogil=True)\ndef _jitter(t"); b=s.index("@nb.njit(parallel=True)\ndef _jitter_all")
s=s[:a]+'''@nb.njit(nogil=True)
def _jitter(base, width, out, state):
    """One jitter of binned spike times: base plus a uniform draw from 0 to width - 1 (xorshift64 generator, whose
    state is returned). With base the start of the spike's fixed 50 ms window and width 50 the spike is redrawn
    within the window (mode 0); with base the time minus 25 and width 51 it moves by up to 25 ms (mode 1). O6."""
    for k in range(len(base)):
        state ^= state << np.uint64(13)
        state ^= state >> np.uint64(7)
        state ^= state << np.uint64(17)
        out[k] = base[k] + np.int64(((state >> np.uint64(32)) * np.uint64(width)) >> np.uint64(32))
    return state


'''+s[b:]
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("    n, length = len(order), flat.max() + 201\n","    n, length = len(order), flat.max() + 201\n    base, width = (flat // 50 * 50, 50) if mode == 0 else (flat - 25, 51)\n")
r("        np.random.seed((seed + y) % 4294967295)\n        b = flat[start[order[y]]:stop[order[y]]]\n","        state = np.uint64((seed + 1) * 1000003 + y * 7919) * np.uint64(11400714819323198485)\n        b, base_b = flat[start[order[y]]:stop[order[y]]], base[start[order[y]]:stop[order[y]]]\n")
r("raster = np.zeros(length, np.uint16)","raster = np.zeros(length, np.uint8)")
r("                _jitter(b, mode, jb)","                state = _jitter(base_b, width, jb, state)")
r("""                a = flat[start[order[x]]:stop[order[x]]]
                ja = np.empty(len(a), a.dtype)
                _jitter(a, mode, ja)
""","""                ja = work[:stop[order[x]] - start[order[x]]]
                state = _jitter(base[start[order[x]]:stop[order[x]]], width, ja, state)
""")
r("        jb = b.copy()\n","        jb, work = b.copy(), np.empty(len(b), np.int64)\n")
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch4.py; cd $TMPDIR/w && v/bin/python ex5.py
```

```
0 False 253 10.2 s; sig 55 file 55 agree 0.755 r 0.49
0 True 253 10.1 s; sig 56 file 55 agree 0.751 r 0.505
1 False 253 9.7 s; sig 45 file 55 agree 0.779 r 0.468
1 True 253 10.5 s; sig 52 file 55 agree 0.783 r 0.505
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf, json, sys, yaml
from nbformat.v4 import new_notebook,new_markdown_cell as M,new_code_cell
R=''
claims={c['id']:c for c in yaml.safe_load(open(R+'claims/chu-2014.yaml'))['claims']}
try: RES=json.load(open('results.json'))
except FileNotFoundError: RES={}
cells=[]
def md(s): cells.append(M(s.strip()))
def code(s,*tags):
    c=new_code_cell(s.strip()); 
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(id,src,title,note=''):
    c=claims[id]
    md(f"## {title}\n\nClaim `{id}`. {' '.join(c['statement'].split())}\n\n{note}")
    code(src,'claim:'+id)
    if id in RES: md("**Result: "+RES[id])
HEAD=open('head.md').read() if __import__('os').path.exists('head.md') else '# header'
md(HEAD)
code('''
import itertools
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import pvc5
from pvc5 import (DATASET, FACTORS, SEEDS, VERSION, Pairs, auc, cross_validate, ev, hosmer_lemeshow, linear, logit,
                  loglik_cp, loglik_cs, p_readings, rng_for, z_p)

np.set_printoptions(precision=3, suppress=True, linewidth=150)
print("data set", DATASET, "version", VERSION)
print(urllib.request.urlopen(pvc5.CHECKSUMS).read().decode())
z = pvc5.open_zip()
d = pvc5.load_pairs(z)
spikes, rate_in_file = pvc5.load_spikes(z)
''')
md('''## Data check

The pair files hold vectors of 2278 pairs with no unit list. Their order is that of the 68 units taken two at a time, which the check below shows: under that order the pairwise distances place every unit on one contact of the probe. Units are not named by cluster either. The match of units to sorted clusters is inferred by comparing correlogram peaks.''')
code('''
i, j = np.triu_indices(68, 1)
shank, row = pvc5.geometry(d)                    # raises if the distances do not fit one position per unit
depth, channel = (row + 1) * .2, 65 + 8 * shank + row          # contact map of the data description
print("files under rawSpikeTime:", len(spikes), "channels; variables of the pair files:")
for k, v in d.items():
    print(f"  {k:20s} n {len(v)}  min {v.min():8.4f}  max {v.max():7.4f}  mean {v.mean():7.4f}  SD {v.std():6.4f}  NaN {np.isnan(v).sum()}")
H, Z, Y, raw = d["H_distance"], d["SigPairs"] > 0, d["CCG_peakH"], d["rawCCHpeakheight"]
same = (H == 0) & (d["V_distance"] == 0)
print("units", len(channel), "on", len(set(channel)), "channels; units per depth (mm):", {round(float(x), 1): int((depth == x).sum()) for x in np.unique(depth)})
print("Euclidean distance is the hypotenuse of the other two:", np.allclose(d["EU_distance"], np.hypot(H, d["V_distance"])))
print("channels of units without a spike file:", sorted(int(c) for c in set(channel) - set(spikes)), "; spike files without a unit:", sorted(set(spikes) - set(channel)))
unit = pvc5.match_units(d, spikes, channel)
first = [u[1] for u in unit[:46]]; second = [u[1] if u else None for u in unit[46:]]
print("matched clusters: first unit of a channel", sorted(set(first)), ", second unit", [x for x in second])
sorted_units = {(c, k): t for c in spikes for k, t in spikes[c].items() if k > 0}
last = max(t.max() for t in sorted_units.values()) / 1000
print(f"sorted clusters {len(sorted_units)}, spike times {min(t.min() for t in sorted_units.values()):.1f} ms to {last:.1f} s, in order: {all((np.diff(t) >= 0).all() for t in sorted_units.values())}")
print("sampling rates stored in the files (paper: 24.4 kHz):", {r: list(rate_in_file.values()).count(r) for r in set(rate_in_file.values())})
isi = [100 * np.mean(np.diff(t) < 2.5) for t in sorted_units.values()]
print(f"intervals under 2.5 ms: median {np.median(isi):.1f}%, over the paper's 5% limit in {sum(x > 5 for x in isi)} of {len(isi)} clusters (max {max(isi):.1f}%)")

# Is the block spontaneous? The stimulus blocks would lock spikes to 0.25, 4, 5 or 42.5 Hz.
pop = np.bincount(np.concatenate(list(sorted_units.values())).astype(int), minlength=int(last * 1000) + 1).astype(float)
from scipy.signal import welch
f, p = welch(pop, 1000, nperseg=2**16)
for q in (.25, 4, 5, 42.5):
    k = np.argmin(abs(f - q)); near = np.r_[p[max(k - 12, 0):max(k - 2, 0)], p[k + 3:k + 13]]
    print(f"  population power at {q:5.2f} Hz over its neighbours: {p[k] / np.median(near):.2f}")

n_spikes = np.array([len(spikes[u[0]][u[1]]) if u else np.nan for u in unit])
rate = n_spikes / 900 * 900 / last                # sp/s over the length of the block
X = np.c_[d["OD_simi2"], d["SF_phase_Ori_simi"], d["STRFsimi"], d["color_simi"], H]
everything = Pairs(X, Z, Y, i, j)
SETS = {"a": everything, "b": everything.keep(~same), "c": everything.keep(d["Tag"] > 0)}
MASK = {"a": np.ones(len(Z), bool), "b": ~same, "c": d["Tag"] > 0}
for k, s in SETS.items():
    print(f"set ({k}): {len(s.Z)} pairs, {int(s.Z.sum())} significant, {int(s.s.sum())} of them with strength above 0")
''','sanity')
md('''The sets above are the readings of O1: (a) all pairs; (b) without the 21 pairs of units on one channel; (c) the pairs kept by the file's variable `Tag`, the only exclusion list deposited. `Tag` drops the 21 same-channel pairs and 61 more. That those 61 are the paper's double detections is not documented, so (c) stands in for the third reading as an assumption.

**How a criterion for two monkeys is applied.** M2 is not deposited. Each criterion is applied to its M1 part, and an outcome speaks for M1 alone. A clause that calls a result partial because it holds in one monkey only is not used for M2 being absent.

**P-values with cross-validation (O4).** Reading (a), the median p-value of the coefficient in the training fits, is adopted where the readings differ. It is an assumption. The data description names Matlab's `glmfit`, which returns that p-value for each fit. Reading (c), the z-test of the explained variance, cannot be the paper's. Table 1 gives 0.8 ± 0.1% for distance in M1, a SEM over 200 splits, so an SD near 1.4 and p near 0.6, where the paper prints p = 0.02.''')
md("## Problems in the files")
code('''
d_ = pvc5.load_pairs(pvc5.open_zip()); H_, V_ = d_["H_distance"], d_["V_distance"]
tag0 = d_["Tag"] == 0; same_ = (H_ == 0) & (V_ == 0)
print("Tag is described as marking pairs within one channel. Tag = 1:", int((~tag0).sum()), "pairs, Tag = 0:", int(tag0.sum()))
print("pairs on one channel (both distances 0):", int(same_.sum()), ", of them Tag = 0:", int((same_ & tag0).sum()))
print("Tag = 0 on different channels:", int((tag0 & ~same_).sum()), "; distances of these pairs (mm):", np.unique(d_["EU_distance"][tag0 & ~same_]).round(2))
''','finding-tag')
code('''
zero = d["rawCCHpeakheight"] == 0
print("pairs with raw and corrected height exactly 0:", int(zero.sum()), "; Tag = 0 in", int((d["Tag"][zero] == 0).sum()), "; on one channel:", int((zero & same).sum()), "; significant:", int(Z[zero].sum()))
low = []
for k in np.where(zero)[0]:
    a, b = unit[i[k]], unit[j[k]]
    if a and b:
        s, t = spikes[a[0]][a[1]], spikes[b[0]][b[1]]
        c = pvc5.cch(s, t); low.append((c.max(), c.max() / np.sqrt(len(s) * len(t))))
low = np.array(low)
print(f"the same pairs in the deposited spikes: peak bin holds {low[:, 0].min():.0f} to {low[:, 0].max():.0f} coincidences (median {np.median(low[:, 0]):.0f}); normalised peak {low[:, 1].min():.4f} to {low[:, 1].max():.4f}")
print("significant pairs with corrected height 0:", int((Z & (Y == 0)).sum()))
''','finding-zero-heights')
code('''
print("unit 68 of the pair files is on channel", channel[67], "; spike file present:", channel[67] in spikes)
print("pairs that involve it:", int(((i == 67) | (j == 67)).sum()))
ch72 = spikes[72]; print("channel 72 holds one sorted cluster with", len(ch72[1]), "spikes; the paper's minimum is 500; units on it in the pair files:", int((channel == 72).sum()))
print("clusters with at least 500 spikes:", sum(len(t) >= 500 for t in sorted_units.values()), "of", len(sorted_units), "(paper: 107 of 117 in M1)")
''','finding-missing-channel')
code('''
print(f"SF/phase/orientation similarity in the file: {d['SF_phase_Ori_simi'].mean():.3f} +- {d['SF_phase_Ori_simi'].std():.3f} (Table 3: 0.17 +- 0.2 for M1, 0.33 +- 0.2 for M2)")
print(f"STRF {d['STRFsimi'].mean():.3f} +- {d['STRFsimi'].std():.3f} (Table 3: 0.2 +- 0.25); color {d['color_simi'].mean():.3f} +- {d['color_simi'].std():.3f} (0.07 +- 0.2)")
print("significant pairs in the file:", int(Z.sum()), "(paper: 404 of 2278); without Tag = 0:", int((Z & (d["Tag"] > 0)).sum()))
''','finding-values-differ')
md('''The next cell runs the paper's jitter test (2.4.3) on the deposited spikes of 67 units, the unit of channel 127 having none. It runs the four readings of O6: spikes redrawn within fixed 50 ms windows or moved by up to 25 ms, in one train or both.''')
code('''
trains = [spikes[u[0]][u[1]] for u in unit[:67]]
ii, jj = np.triu_indices(67, 1)
at = np.array([np.where((i == a) & (j == b))[0][0] for a, b in zip(ii, jj)])       # their place in the pair files
diff = ~same[at]
JITTER = {}
seed0 = int(rng_for("fig7-significant-fraction").integers(2**31))
for name, mode, both in (("window, one train", 0, False), ("window, both", 0, True), ("+-25 ms, one train", 1, False), ("+-25 ms, both", 1, True)):
    g, r, s = pvc5.jitter_test(trains, mode, both, seed0)
    JITTER[name] = g[ii, jj], r[ii, jj], s[ii, jj]
    print(f"{name:20s} significant {g[ii, jj].sum()} of {len(ii)} ({100 * g[ii, jj].mean():.1f}%), different channels {g[ii, jj][diff].sum()} of {diff.sum()}; "
          f"same call as the file in {100 * (g[ii, jj] == Z[at]).mean():.1f}% of pairs (by chance {100 * (g[ii, jj].mean() * Z[at].mean() + (1 - g[ii, jj].mean()) * (1 - Z[at].mean())):.1f}%)")
''')
code('''
from scipy.ndimage import gaussian_filter1d, uniform_filter1d
take = np.where((raw[at] > 0) & diff)[0][::12]
rng = rng_for("fig7-significant-fraction", 1)
C, B = [], []
for k in take:
    s, t = trains[ii[k]], trains[jj[k]]; norm = np.sqrt(len(s) * len(t))
    C.append(pvc5.cch(s, t, 80) / norm)
    B.append(np.mean([pvc5.cch(np.sort(s // 50 * 50 + 50 * rng.random(len(s))), t, 80) for _ in range(20)], 0) / norm)
C, B, R0, S0 = np.array(C), np.array(B), raw[at][take], Y[at][take]
print(len(take), "pairs (every twelfth). Deposited heights against the CCH of the deposited spikes, unsmoothed (the paper's definition) and smoothed:")
for name, fn in [("1 ms bins, as in 2.4.3", lambda x: x)] + [(f"running mean {w} ms", lambda x, w=w: uniform_filter1d(x, w, axis=1)) for w in (5, 11, 15, 21)] + [(f"Gaussian SD {w} ms", lambda x, w=w: gaussian_filter1d(x, w, axis=1)) for w in (2, 4, 6)]:
    c, b = fn(C)[:, 30:131], fn(B)[:, 30:131]
    print(f"  {name:24s} raw peak: median ratio {np.median(c.max(1) / R0):.2f}, r {np.corrcoef(c.max(1), R0)[0, 1]:.3f};  corrected peak: median ratio {np.median((c - b).max(1)[S0 > 0] / S0[S0 > 0]):.2f}, r {np.corrcoef((c - b).max(1), S0)[0, 1]:.3f}")
''','finding-heights')

md("# Sample and tuning similarity")
claim('sample-units-pairs','''
counts = np.array([len(t) for t in sorted_units.values()])
print("M1 clusters deposited:", len(counts), "(paper 117); with at least 500 spikes:", int((counts >= 500).sum()), "(paper 107, tolerance 10.7)")
print("  with the unassigned cluster 0 counted as a unit:", int(sum(len(t) >= 500 for c in spikes for t in spikes[c].values())))
print("M1 units in the pair files:", len(channel), "(paper 68); of the 67 with spikes, at least 500 spikes:", int(np.nansum(n_spikes >= 500)), "; smallest count", int(np.nanmin(n_spikes)))
for k, m in MASK.items():
    print(f"M1 pairs, set ({k}):", int(m.sum()), "(paper 2278, tolerance 227.8)")
print("channels of the 68 units:", len(set(channel)), "(paper: at least 41 of 64 sites per monkey)")
''','Units and pairs','Receptive fields cannot be tested, since the spikes of the checkerboard block are not deposited. The units kept are read from the pair files, reading (b) of the criterion.')
claim('fig1f-od-similarity-skew','''
fig, ax = plt.subplots(1, 4, figsize=(14, 2.8))
for k in range(4):
    ax[k].hist(X[:, k], np.linspace(-1, 1, 21), color="0.4"); ax[k].set(title=FACTORS[k], xlabel="similarity", ylabel="pairs", xlim=(-1, 1))
plt.tight_layout(); plt.show()
for k, m in MASK.items():
    x = X[m, 0]
    print(f"set ({k}) skewness {stats.skew(x):.2f}, range {x.min():.2f} to {x.max():.2f}, below 0: {100 * (x < 0).mean():.1f}%, above 0: {100 * (x > 0).mean():.1f}%")
    print("   bins 0.2 wide from -1 (as in Figure 1F):", np.histogram(x, np.linspace(-1, 1, 11))[0], "; 0.1 wide, last five:", np.histogram(x, np.linspace(-1, 1, 21))[0][-5:])
''','OD similarity (Figure 1F)')
claim('fig2g-3g-4h-unimodal-similarities','''
def peaks(h):
    """Local maxima (plateaus once), and those that rise above the dips on both sides by more than the counting
    noise, the square root of the peak count (a standard choice; the paper judges by eye)."""
    g = [0] + [h[k] for k in range(len(h)) if k == 0 or h[k] != h[k - 1]] + [0]
    tops = [k for k in range(1, len(g) - 1) if g[k] > g[k - 1] and g[k] > g[k + 1]]
    main = max(tops, key=lambda k: g[k])
    real = [k for k in tops if k == main or g[k] - min(g[min(k, main):max(k, main) + 1]) > np.sqrt(g[k])]
    return len(tops), len(real)
for k in (1, 2, 3):
    for s, m in MASK.items():
        out = [(w, peaks(np.histogram(X[m, k], np.linspace(-1, 1, w + 1))[0])) for w in (20, 10)]
        print(f"{FACTORS[k]:13s} set ({s}): " + "; ".join(f"bins {2 / w:.1f}: {t} maxima, {r} beyond counting noise" for w, (t, r) in out) + f"; range {X[m, k].min():.2f} to {X[m, k].max():.2f}, SD {X[m, k].std():.2f}")
    print("    bins 0.1, all pairs:", np.histogram(X[:, k], np.linspace(-1, 1, 21))[0])
''','Tuning similarities (Figures 2G, 3G, 4H)')
claim('fig5-similarity-declines-with-distance','''
hd = np.rint(H / .2).astype(int)
fig, ax = plt.subplots(1, 4, figsize=(14, 2.8), sharey=True)
for k in range(4):
    ax[k].boxplot([X[hd == h, k] for h in range(8)], positions=np.arange(8) * .2, widths=.12, manage_ticks=False, flierprops=dict(markersize=2)); ax[k].set(title=FACTORS[k], xlabel="horizontal distance (mm)", ylim=(-1.05, 1.05))
plt.tight_layout(); plt.show()
for s, m in MASK.items():
    slope = {}
    for k in range(4):
        med = np.array([np.median(X[m & (hd == h), k]) for h in range(8)]); slope[k] = np.polyfit(np.arange(8) * .2, med, 1)[0]
        print(f"set ({s}) {FACTORS[k]:13s} medians {med}  slope {slope[k]:+.3f} per mm;  Pearson r over pairs {stats.pearsonr(X[m, k], H[m])[0]:+.3f}")
    print("   three tunings decline:", all(slope[k] < 0 for k in (1, 2, 3)), "; OD slope closest to 0:", all(abs(slope[0]) < abs(slope[k]) for k in (1, 2, 3)))
''','Similarity and distance (Figure 5)')
claim('table3-similarity-scores','''
for s, m in list(MASK.items()) + [("significant pairs of a", Z)]:
    print(f"set ({s}): " + "; ".join(f"{FACTORS[k]} {X[m, k].mean():.3f} +- {X[m, k].std():.2f}" for k in (1, 2, 3)))
print("paper, M1: SF/phase/ori 0.17 (tolerance 0.017), STRF 0.2 (0.05), color 0.07 (0.007)")
''','Mean similarities (Table 3)')
claim('fig10ab-factor-correlations','''
for s, m in MASK.items():
    R = np.corrcoef(X[m].T)
    print(f"set ({s})"); print(R)
    four = [R[1, 2], R[1, 3], R[2, 3], abs(R[2, 4])]
    print(f"   tunings with each other {four[:3]}, STRF with distance {R[2, 4]:.3f}; largest |R| of OD {abs(R[0, 1:]).max():.3f} (p {min(stats.pearsonr(X[m, 0], X[m, k])[1] for k in range(1, 5)):.3f}), smallest of the four {min(four):.3f}")
''','Correlations between factors (Figure 10A)')

md('''# Ocular dominance by unit

The files give OD similarity by pair, not the OD index by unit. Since similarity is 1 - |a - b|, the indices are fixed up to one sign and one offset, and the next cell recovers them. All pairs agree with one line of positions exactly.

The sign (which end is the contralateral eye) is not in the files. **Assumption:** the end that makes the majority contralateral, because the paper says contralateral cells were more numerous (3.4) and biased contralaterally in both monkeys (3.1.1). The other sign is shown. The offset is bounded, because the index runs from -1 to 1 (2.4.4) and the units span 1.77: the middle of the allowed range is used and both ends are shown.''')
code('''
D = 1 - pvc5.square(d["OD_simi2"]); np.fill_diagonal(D, 0)
pos = D[np.unravel_index(D.argmax(), D.shape)[0]]
if np.median(pos) < D.max() / 2: pos = D.max() - pos             # larger = the side with more units
print("largest misfit over 2278 pairs:", abs(abs(pos[:, None] - pos) - D).max(), "; span", D.max().round(4))
OFFSETS = {"lowest": D.max() - 1, "middle": D.max() / 2, "highest": 1.}
OD = {k: c - pos for k, c in OFFSETS.items()}                    # contralateral negative
for k, x in OD.items(): print(f"offset {k:8s} index {x.min():.2f} to {x.max():.2f}, median {np.median(x):+.2f}, units below 0: {(x < 0).sum()} of 68")
''')
claim('fig1de-od-depth','''
print("depth (mm)      ", np.unique(depth).round(1), " units", [int((depth == x).sum()) for x in np.unique(depth)])
for k, x in OD.items():
    med = np.array([np.median(x[depth == q]) for q in np.unique(depth)])
    print(f"offset {k:8s} median by depth {med}; over all units {np.median(x):+.2f}; lowest at {np.unique(depth)[med.argmin()]:.1f} mm; quartiles at 1.2 mm {np.percentile(x[row == 5], [25, 75])}")
x = -OD["middle"]; med = np.array([np.median(x[depth == q]) for q in np.unique(depth)])
print(f"opposite sign:  median by depth {med}; over all units {np.median(x):+.2f}; lowest at {np.unique(depth)[med.argmin()]:.1f} mm")
print("range of the index at each depth:", [round(float(np.ptp(pos[depth == q])), 2) for q in np.unique(depth)])
rng = rng_for("fig1de-od-depth"); q = np.unique(depth); x = OD["middle"]
boot = [q[np.argmin([np.median(rng.choice(x[depth == v], (depth == v).sum())) for v in q])] for _ in range(2000)]
print("depth of the lowest median in 2000 bootstraps over units:", {round(float(v), 1): round(float(np.mean(np.array(boot) == v)), 2) for v in q})
''','OD by depth (Figure 1D)')
code('''
def od_table(x, limit, m):
    """Pairs, significant pairs, CP and mean strength by the classes of the two units (C, B, I)."""
    c = np.where(x < -limit, 0, np.where(x > limit, 2, 1)); lo, hi = np.minimum(c[i], c[j]), np.maximum(c[i], c[j]); t = {}
    for a, b in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)):
        q = m & (lo == a) & (hi == b); s = q & Z & (Y > 0)
        t["CBI"[a] + "CBI"[b]] = (int(q.sum()), int((q & Z).sum()), (q & Z).sum() / q.sum() if q.any() else np.nan,
                                  np.log10(Y[s]).mean() if s.any() else np.nan, 1000 * Y[s].mean() if s.any() else np.nan)
    return t
def show(t):
    print("     " + "; ".join(f"{k} {v[1]}/{v[0]} CP {v[2]:.2f} log CS {v[3]:.2f} CS {v[4]:.2f}e-3" for k, v in t.items() if v[0]))
''')
claim('fig8-od-pair-types','''
for s, m in MASK.items():
    for o in OD:
        for name, limit in (("thirds", 1 / 3), ("limits 0.4", .4)):
            t = od_table(OD[o], limit, m)
            print(f"set ({s}) offset {o:8s} {name:10s} CC most: {t['CC'][1] == max(v[1] for v in t.values())}; CB above BB: {t['CB'][1] > t['BB'][1]}; CC {t['CC'][1]}, CB {t['CB'][1]}, BB {t['BB'][1]}")
            if s == "a" and name == "thirds": show(t)
print("opposite sign, middle offset, thirds:"); show(od_table(-OD["middle"], 1 / 3, MASK["a"]))
b = np.clip(((OD["middle"] + 1) / .2).astype(int), 0, 9); G = np.zeros((10, 10), int); np.add.at(G, (b[i][Z], b[j][Z]), 1); G = G + G.T - np.diag(np.diag(G))
print("significant pairs in the 10 by 10 grid of Figure 8A (contralateral first):"); print(G)
''','Significant pairs by OD pairing (Figure 8A, F, K)','CC is contra-contra, CB contra-binocular, BB binocular-binocular, I ipsilateral. Each pair is counted once.')
claim('fig8-layer4-od','''
layer4 = np.isin(row[i], (4, 5)) & np.isin(row[j], (4, 5))          # contacts at 1.0 and 1.2 mm
for s, m in MASK.items():
    for o in OD:
        for name, limit in (("thirds", 1 / 3), ("limits 0.4", .4)):
            t = od_table(OD[o], limit, m & layer4); top = []
            for q in (1, 2, 3):
                v = sorted(((x[q], k) for k, x in t.items() if x[0] and not np.isnan(x[q])), reverse=True)
                top.append({v[0][1], v[1][1]} == {"CC", "CB"} and v[1][0] > v[2][0])
            print(f"set ({s}) offset {o:8s} {name:10s} CC and CB are the top two for count, CP, CS: {top}")
            if s == "a" and name == "thirds": show(t)
print("pairs in layer 4:", int(layer4.sum()), "from", int(np.isin(row, (4, 5)).sum()), "units")
''','OD pairing in layer 4 (Figure 8B, G, L)')

md("# Spike correlation")
claim('firing-rates','''
r67 = rate[:67]; r500 = np.array([len(t) for t in sorted_units.values() if len(t) >= 500]) / last
pair = (rate[ii] + rate[jj]) / 2
print(f"block length {last:.1f} s")
print(f"(a) the 67 analysed units with spikes: {r67.mean():.2f} +- {stats.sem(r67):.2f} (SEM), median {np.median(r67):.2f}")
print(f"(b) the {len(r500)} units with at least 500 spikes: {r500.mean():.2f} +- {stats.sem(r500):.2f}, median {np.median(r500):.2f}")
print(f"(c) pairs of (a): {pair.mean():.2f} +- {stats.sem(pair):.2f}")
print("paper, M1: 9.9 +- 0.1 sp/s, tolerance 0.99")
''','Firing rates')
claim('fig7-significant-fraction','''
for s, m in MASK.items(): print(f"file's SigPairs, set ({s}): {int((m & Z).sum())} of {int(m.sum())}, {100 * Z[m].mean():.1f}%")
for name, (g, r, c) in JITTER.items():
    print(f"recomputed, {name:20s} (67 units): all {int(g.sum())} of {len(g)}, {100 * g.mean():.1f}%; different channels {int(g[diff].sum())} of {int(diff.sum())}, {100 * g[diff].mean():.1f}%; kept by Tag {int(g[MASK['c'][at]].sum())}")
print("range over five seeds, window, one train, every third unit:", [int(pvc5.jitter_test(trains[::3], 0, False, int(rng_for("fig7-significant-fraction", o).integers(2**31)))[0].sum() / 2) for o in SEEDS])
print("paper, M1: 404 of 2278, 18% (tolerance 40.4: 364 to 444)")
''','Significant pairs in M1')
claim('fig6hi-raw-peak-declines','''
def corr(a, b): r, p = stats.pearsonr(a, b); return f"r {r:+.3f} p {p:.3g}"
for s, m in MASK.items():
    q = m & Z; print(f"file, set ({s}): {corr(raw[q], H[q])}, n {q.sum()}")
    a = m & Z & (Y > 0); print(f"    without the pairs of zero corrected height: {corr(raw[a], H[a])}, n {a.sum()}")
for name, (g, r, c) in JITTER.items(): print(f"recomputed, {name:20s} {corr(r[g], H[at][g])}, n {g.sum()}; different channels {corr(r[g & diff], H[at][g & diff])}, n {(g & diff).sum()}")
print("all pairs, not only significant ones:", corr(raw, H), "; paper, M1: r = -0.1, p = 0.05, n = 404 (tolerance 0.05)")
''','Raw peak height and distance (Figure 6H)')
claim('fig6jk-cp-declines','''
x8 = np.arange(8) * .2
def by_distance(m, rng, size=64, repeats=1000):
    """Mean CP of random subsamples of 64 pairs per distance (Figure 6 legend), all pairs where fewer exist."""
    return np.array([np.mean([Z[rng.choice(q, min(size, len(q)), replace=False)].mean() for _ in range(repeats)]) for q in (np.where(m & (hd == h))[0] for h in range(8))])
for s, m in MASK.items():
    full = np.array([Z[m & (hd == h)].mean() for h in range(8)])
    print(f"set ({s}) pairs per distance {[int((m & (hd == h)).sum()) for h in range(8)]}")
    for o in SEEDS:
        v = by_distance(m, rng_for("fig6jk-cp-declines", o)); r, p = stats.pearsonr(x8, v); print(f"   (a) subsamples, seed +{o}: R {r:.3f} p {p:.2g}", v if o == 0 else "")
    r, p = stats.pearsonr(x8, full); print(f"   (b) all pairs: R {r:.3f} p {p:.2g}", full)
one = [stats.pearsonr(x8, by_distance(MASK["a"], rng_for("fig6jk-cp-declines", 1 + k), repeats=1))[0] for k in range(200)]
print(f"R of single subsamples: median {np.median(one):.2f}, 5th to 95th percentile {np.percentile(one, 5):.2f} to {np.percentile(one, 95):.2f}; paper -0.9 (tolerance 0.09)")
''','Correlation probability and distance (Figure 6J)')
claim('fig6lm-cs-weak-decline','''
for s, m in MASK.items():
    q = m & Z & (Y > 0)
    print(f"set ({s}) all significant pairs, n {q.sum()}: log CS {corr(np.log(Y[q]), H[q])}; CS {corr(Y[q], H[q])}; CS with the zero heights {corr(Y[m & Z], H[m & Z])}")
    for o in SEEDS if s == "a" else SEEDS[:1]:
        rng, out = rng_for("fig6lm-cs-weak-decline", o), []
        for _ in range(500):
            t = np.concatenate([rng.choice(v, min(64, len(v)), replace=False) for v in (np.where(m & (hd == h))[0] for h in range(8))]); t = t[q[t]]
            out.append(stats.pearsonr(np.log(Y[t]), H[t]) + stats.pearsonr(Y[t], H[t]))
        out = np.median(np.array(out), 0); print(f"     subsamples of 64 per distance, seed +{o}, medians over 500: log CS r {out[0]:+.3f} p {out[1]:.2g}; CS r {out[2]:+.3f} p {out[3]:.2g}")
for name, (g, r, c) in JITTER.items():
    g = g & (c > 0); print(f"recomputed strengths, {name:20s} log CS {corr(np.log(c[g]), H[at][g])}; CS {corr(c[g], H[at][g])}")
q = Z & (Y > 0); print(f"skewness of CS {stats.skew(Y[q]):.2f}, of log CS {stats.skew(np.log(Y[q])):.2f}; Spearman rho {stats.spearmanr(Y[q], H[q])[0]:.3f} p {stats.spearmanr(Y[q], H[q])[1]:.2g}")
''','Correlation strength and distance (Figure 6L)','**Assumption.** Whether strength is log-transformed is open and decides the outcome. The log is adopted. The paper correlates strengths on the log elsewhere ("Pearson correlation of log spike correlation strengths", Results, paragraph 1), says strength is normally distributed after the log (2.4.8), and draws Figure 6L on a log axis.')
claim('fig8-depth','''
dv = abs(row[i] - row[j]); lo, hi = np.minimum(row[i], row[j]), np.maximum(row[i], row[j])
def three(q): s = q & Z & (Y > 0); return int((q & Z).sum()), (q & Z).sum() / q.sum(), np.log10(Y[s]).mean()
for s, m in MASK.items():
    G = np.zeros((8, 8)); np.add.at(G, (lo[m & Z], hi[m & Z]), 1)
    for name, limit in (("(a) same depth", 0), ("(b) up to 0.2 mm", 1)):
        a, b = np.triu_indices(7); near = (b - a) <= limit; g = G[1:, 1:][a, b]; n1, n2 = three(m & (dv <= limit)), three(m & (dv > limit))
        print(f"set ({s}) {name:17s} similar: CP {n1[1]:.3f}, log CS {n1[2]:.3f}, {g[near].mean():.1f} significant pairs per depth bin; others: CP {n2[1]:.3f}, log CS {n2[2]:.3f}, {g[~near].mean():.1f}")
    prof = [three(m & (row[i] == q) & (row[j] == q)) for q in range(1, 8)]
    n, cs = np.array([p[0] for p in prof]), np.array([p[2] for p in prof]); four = np.isin(np.arange(1, 8), (4, 5))
    print(f"   same depth, 0.4 to 1.6 mm: significant {n}, CP {np.array([p[1] for p in prof])}, log CS {cs}")
    print(f"   at 1.0 and 1.2 mm: number {n[four]} against a mean of {n[~four].mean():.1f} at the other depths; log CS {cs[four]} against {cs[~four].mean():.2f}")
''','Spike correlation and depth (Figure 8E, J, O)')

md('''# Models

`cv` below runs the standard method for one claim: its seed, a pair set, and the factors of the model. Two hundred cell splits are used for explained variance, 20 where the paper's test has n = 20 (O2). For strength, the four significant pairs with height 0 are left out, since their log does not exist.''')
code('''
ALL = [0, 1, 2, 3, 4]
def cv(claim, s="a", cols=ALL, offset=0, n=200, kind="cell", data=None):
    return cross_validate(data if data is not None else SETS[s], cols, rng_for(claim, offset), n, kind)
def ms(v): return f"{v.mean():6.2f} +- {v.std(ddof=1) / len(v)**.5:.2f} (median {np.median(v):.2f}, SD {v.std(ddof=1):.1f})"
def in_sample(s, cols=ALL):
    D = SETS[s]; b, _, _ = logit(D.X[:, cols], D.Z); c, _ = linear(D.X[D.s][:, cols], np.log(D.Y[D.s]))
    return ev(D.Z, 1 / (1 + np.exp(-(b[0] + D.X[:, cols] @ b[1:])))), ev(D.Y[D.s], np.exp(c[0] + D.X[D.s][:, cols] @ c[1:]))
''')
ev_src='''
for s in SETS:
    r = cv("%(c)s", s); q = cv("%(c)s", s, kind="pair")
    print(f"set ({s}) cell cross-validation {ms(r['%(m)s'])}; failed fits {r['failed']}")
    print(f"      variants: pair cross-validation {ms(q['%(m)s'])}; fit to all pairs, no cross-validation {in_sample(s)[%(k)d]:.2f}; squared correlation of held-out data and prediction {r['r2_%(m)s'].mean():.2f}%(x)s")
print("other seeds, set (a):", [round(cv("%(c)s", offset=o)["%(m)s"].mean(), 2) for o in SEEDS[1:]])
g, r_, c = JITTER["window, one train"]; own = Pairs(X[at], g, c, ii, jj, 67)
print("significance and strength recomputed from the spikes (window, one train):", ms(cross_validate(own, ALL, rng_for("%(c)s"))["%(m)s"]))
print("paper, M1: %(p)s")
'''
claim('fig9ac-cp-explained-variance',ev_src%dict(c='fig9ac-cp-explained-variance',m='cp',k=0,x='',p='13.6 +- 0.5 (tolerance 1.36)'),'Explained variance of correlation probability (Figure 9A)')
claim('cs-explained-variance',ev_src%dict(c='cs-explained-variance',m='cs',k=1,x="; Eq. 6 on the log scale {r['cs_log'].mean():.2f}",p='14.2 +- 0.5 (tolerance 1.42)'),'Explained variance of correlation strength')
claim('cp-goodness-of-fit','''
for s in SETS:
    r = cv("cp-goodness-of-fit", s); D_ = SETS[s]; b, _, _ = logit(D_.X, D_.Z); full = hosmer_lemeshow(D_.Z, 1 / (1 + np.exp(-(b[0] + D_.X @ b[1:]))))
    print(f"set ({s}) held-out pairs: median chi2 {np.median(r['hl_chi']):.1f}, median p {np.median(r['hl_p']):.2g}, p > 0.05 in {100 * (r['hl_p'] > .05).mean():.0f}% of splits; fit to all pairs: chi2 {full[0]:.1f}, p {full[1]:.2g}")
print("other seeds, set (a), median p:", [float(f"{np.median(cv('cp-goodness-of-fit', offset=o)['hl_p']):.2g}") for o in SEEDS[1:]])
D_ = SETS["a"]; b, _, _ = logit(D_.X, D_.Z); p = 1 / (1 + np.exp(-(b[0] + D_.X @ b[1:])))
print("groups of the fit to all pairs, mean predicted and observed:", [(round(float(p[g].mean()), 2), round(float(D_.Z[g].mean()), 2)) for g in np.array_split(np.argsort(p), 10)])
print("paper, M1: chi2 11.38, p = 0.18")
''','Goodness of fit')
claim('fig9bd-auc-above-chance','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        out = []
        for kind in ("cell", "pair"):
            a = cv("fig9bd-auc-above-chance", s, offset=o, n=20, kind=kind)["auc"]; out.append(f"{kind} {a.mean():.3f}, SD {a.std(ddof=1):.3f}, z-test p {z_p(a, .5):.2g}")
        print(f"set ({s}) seed +{o}: " + "; ".join(out))
print("paper, M1: 0.69 (tolerance 0.069) across cells, 0.70 (0.07) across pairs, p < 1e-5")
''','AUC above chance (Figure 9B)')
code('''
def shuffled_runs(claim, s, position, offset=0, n=20):
    """n cross-validations, each on a new shuffle. The unit of channel 127 has no rate, so its pairs are left out."""
    D_ = SETS[s].keep((SETS[s].i < 67) & (SETS[s].j < 67)); rng, out, stay = rng_for(claim, offset + 1), [], 0
    for _ in range(n):
        q, kept = pvc5.shuffled(D_, position, np.where(np.isnan(rate), -99, rate), rng); stay += kept
        out.append(cross_validate(q, ALL, rng, 1))
    return {k: np.array([r[k][0] for r in out]) for k in ("auc", "cp", "cs")}, stay / n, D_
''')
claim('fig9bd-auc-above-shuffled','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        line = []
        for name, position in (("within penetration", shank), ("within row", row)):
            q, stay, D_ = shuffled_runs("fig9bd-auc-above-shuffled", s, position, o); a = cv("fig9bd-auc-above-shuffled", data=D_, offset=o, n=20)["auc"]
            line.append(f"{name} {q['auc'].mean():.3f} (t-test p {stats.ttest_ind(a, q['auc'])[1]:.2g}, paired {stats.ttest_rel(a, q['auc'])[1]:.2g}; {stay:.0f} pairs without a replacement)")
        print(f"set ({s}) seed +{o}: model {a.mean():.3f}; " + "; ".join(line))
print("paper, M1: within penetration 0.57 (tolerance 0.057), within row 0.53 (0.053)")
''','AUC above shuffled data (Figure 9B)')
claim('cs-shuffled-near-chance','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        q, stay, D_ = shuffled_runs("cs-shuffled-near-chance", s, shank, o); a = cv("cs-shuffled-near-chance", data=D_, offset=o, n=20)["cs"]
        print(f"set ({s}) seed +{o}: model {ms(a)}; shuffled {ms(q['cs'])}; t-test p {stats.ttest_ind(a, q['cs'])[1]:.2g}")
print("paper, M1: shuffled 0.46%, p < 1e-30")
''','Strength model on shuffled data')
claim('pair-cv-slightly-better','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        c, q = cv("pair-cv-slightly-better", s, offset=o), cv("pair-cv-slightly-better", s, offset=o, kind="pair")
        print(f"set ({s}) seed +{o}: AUC cells {c['auc'].mean():.4f}, pairs {q['auc'].mean():.4f}, {100 * (q['auc'].mean() / c['auc'].mean() - 1):+.1f}%; EV of CP {c['cp'].mean():.1f} and {q['cp'].mean():.1f}; EV of CS {c['cs'].mean():.1f} and {q['cs'].mean():.1f}")
''','Cross-validation across pairs and cells')

md("# Single factors")
code('''
def singles(claim, s="a", offset=0, n=200):
    """The five single-factor models on the same splits."""
    rng = rng_for(claim, offset); splits = [SETS[s].split(rng) for _ in range(n)]
    return [cross_validate(SETS[s], [k], None, n, splits=splits) for k in range(5)]
def full_p(s, cols, m):
    D_ = SETS[s]; return (logit(D_.X[:, cols], D_.Z)[1] if m == "cp" else linear(D_.X[D_.s][:, cols], np.log(D_.Y[D_.s]))[1])[1:]
def pr(r, m, k=0): return "/".join(f"{v:.2g}" for v in p_readings(r, m, k).values())
''')
claim('table1-od-non-significant','''
for s in SETS:
    r = singles("table1-od-non-significant", s)
    for m in ("cp", "cs"):
        print(f"set ({s}) {m.upper()}: OD coefficient {r[0]['b_' + m].mean():+.3f}; p of the fit to all pairs {full_p(s, [0], m)[0]:.3f}; O4 readings a/b/c {pr(r[0], m)}; EV of OD {r[0][m].mean():.2f}, of the others {[round(float(r[k][m].mean()), 2) for k in range(1, 5)]}")
print("reading a with other seeds, set (a):", [tuple(round(p_readings(singles("table1-od-non-significant", offset=o)[0], m)["a"], 3) for m in ("cp", "cs")) for o in SEEDS[1:]])
''','OD alone (Table 1)')
sv='''
for s in SETS:
    r = singles("%(c)s", s)
    print(f"set ({s})")
    for k in %(ks)s: print(f"   {FACTORS[k]:13s} {ms(r[k]['%(m)s'])}; p readings a/b/c {pr(r[k], '%(m)s')}; pair cross-validation {cv('%(c)s', s, [k], kind='pair')['%(m)s'].mean():.2f}; no cross-validation {in_sample(s, [k])[%(i)d]:.2f}")
print("other seeds, set (a), mean EV and p reading a:")
for o in SEEDS[1:]: r = singles("%(c)s", offset=o); print("   ", [(FACTORS[k], round(float(r[k]['%(m)s'].mean()), 2), round(p_readings(r[k], '%(m)s')['a'], 4)) for k in %(ks)s])
print("paper, M1: %(p)s")
'''
claim('table1-cp-single-factor-variance',sv%dict(c='table1-cp-single-factor-variance',m='cp',ks='(1, 2, 3, 4)',i=0,p='2.2, 6.5, 4.6, and 0.8 for distance'),'Single factors and correlation probability (Table 1)')
claim('table1-cs-single-factor-variance',sv%dict(c='table1-cs-single-factor-variance',m='cs',ks='(1, 2, 3)',i=1,p='4.4, 3.2, 8.0'),'Single factors and correlation strength (Table 1)')
claim('table1-best-predictors','''
def order(v): return " > ".join(FACTORS[k] for k in np.argsort(v)[::-1])
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        r = singles("table1-best-predictors", s, o); print(f"set ({s}) seed +{o}: CP {order([x['cp'].mean() for x in r])};  CS {order([x['cs'].mean() for x in r])}   CS values {np.array([x['cs'].mean() for x in r])}")
    print("   fit to all pairs, no cross-validation: CP", order([in_sample(s, [k])[0] for k in range(5)]), ";  CS", order([in_sample(s, [k])[1] for k in range(5)]))
print("paper: CP STRF, then color; CS color, then SF/phase/orientation")
''','Best single predictors')
claim('color-strongest-predictor','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        r = singles("color-strongest-predictor", s, o); c = cv("color-strongest-predictor", s, offset=o)
        print(f"set ({s}) seed +{o}: (a) coefficients CP {order(c['b_cp'].mean(0)[:4])}; CS {order(c['b_cs'].mean(0)[:4])};  (b) mean EV of CP and CS {order([(x['cp'].mean() + x['cs'].mean()) / 2 for x in r])}", np.array([(x['cp'].mean() + x['cs'].mean()) / 2 for x in r]))
''','Strongest predictor overall')
claim('cv-distance-single-factor','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        r = cv("cv-distance-single-factor", s, [4], o); print(f"set ({s}) seed +{o}: CP coefficient {r['b_cp'].mean():+.2f}, p readings a/b/c {pr(r, 'cp')}, EV {r['cp'].mean():.2f}; CS coefficient {r['b_cs'].mean():+.3f}, p {pr(r, 'cs')}, EV {r['cs'].mean():.2f}")
    print(f"   fit to all pairs: p {full_p(s, [4], 'cp')[0]:.2g} for CP, {full_p(s, [4], 'cs')[0]:.2g} for CS")
print("paper, M1: p = 0.02 for CP, 0.07 for CS")
''','Distance alone')
code('''
def beta_table(claim, s, cols, paper, tol, single=False):
    """Coefficients under the readings of O3 beside the paper's: (a) mean over training fits, (b) one fit."""
    D_ = SETS[s]
    if single:
        r = singles(claim, s); a = [np.array([x["b_" + m].mean() for x in r]) for m in ("cp", "cs")]
        b = [np.array([logit(D_.X[:, [k]], D_.Z)[0][1] for k in range(5)]), np.array([linear(D_.X[D_.s][:, [k]], np.log(D_.Y[D_.s]))[0][1] for k in range(5)])]
    else:
        r = cv(claim, s, cols); a = [r["b_cp"].mean(0), r["b_cs"].mean(0)]
        b = [logit(D_.X[:, cols], D_.Z)[0][1:], linear(D_.X[D_.s][:, cols], np.log(D_.Y[D_.s]))[0][1:]]
    for name, v in (("a, training fits", a), ("b, all pairs", b)):
        v = np.concatenate(v); ok = abs(v - paper) <= tol
        print(f"set ({s}) {name:16s} CP {v[:len(cols)]}  CS {v[len(cols):]}  within tolerance {ok.sum()} of {len(v)}; sign as printed {int((np.sign(v) == np.sign(paper))[paper != 0].sum())} of {(paper != 0).sum()}")
''')
claim('table1-single-factor-betas','''
paper, tol = np.array([.2, 1.4, 3.3, 3.7, -.7, .09, .52, .45, .84, -.16]), np.array([.05, .14, .33, .37, .07, .009, .052, .045, .084, .016])
print("order of factors:", FACTORS); print("paper, M1:", paper)
for s in SETS: beta_table("table1-single-factor-betas", s, ALL, paper, tol, single=True)
D_ = SETS["a"]; b, p = linear(D_.X[D_.s][:, [0]], np.log(D_.Y[D_.s])); print(f"OD alone for CS, set (a): {b[1]:+.3f}, p {p[1]:.2g}")
''','Coefficients of single factors (Table 1)')

md("# Combined models")
claim('table1-combined-betas','''
paper, tol = np.array([.3, .7, 2.7, 3.0, -.3, .11, .47, .28, .73, 0]), np.array([.05, .07, .27, .3, .05, .011, .047, .028, .073, .005])
print("order of factors:", FACTORS); print("paper, M1:", paper)
for s in SETS: beta_table("table1-combined-betas", s, ALL, paper, tol); print("     p-values of the fit to all pairs: CP", full_p(s, ALL, "cp"), "CS", full_p(s, ALL, "cs"))
r = singles("table1-combined-betas"); c = cv("table1-combined-betas"); print(f"distance, alone and combined, set (a): CP {r[4]['b_cp'].mean():+.2f} and {c['b_cp'].mean(0)[4]:+.2f}; CS {r[4]['b_cs'].mean():+.3f} and {c['b_cs'].mean(0)[4]:+.3f}")
''','Coefficients of the five-factor model (Table 1)')
code('''
def drop_test(claim, s, k, offset=0, n=20):
    """EV of the five-factor model minus that without factor k: unpaired t-test on separate splits (the paper's), and
    the paired test on shared splits."""
    rest = [c for c in ALL if c != k]; rng = rng_for(claim, offset); sp = [[SETS[s].split(rng) for _ in range(n)] for _ in range(2)]
    five, four, shared = (cross_validate(SETS[s], c, None, n, splits=q) for c, q in ((ALL, sp[0]), (rest, sp[1]), (rest, sp[0])))
    return {m: (five[m].mean() - four[m].mean(), stats.ttest_ind(five[m], four[m])[1], (five[m] - shared[m]).mean(), stats.ttest_rel(five[m], shared[m])[1]) for m in ("cp", "cs")}
def dt(t): return "; ".join(f"{m.upper()} change {v[0]:+.2f} p {v[1]:.2g} (shared splits {v[2]:+.2f} p {v[3]:.2g})" for m, v in t.items())
''')
claim('fig11ef-distance-adds-nothing','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        print(f"set ({s}) seed +{o} distance: {dt(drop_test('fig11ef-distance-adds-nothing', s, 4, o))}")
    print(f"set ({s})         OD:       {dt(drop_test('fig11ef-distance-adds-nothing', s, 0))}")
    print(f"      p of the distance coefficient in the five-factor fit to all pairs: CP {full_p(s, ALL, 'cp')[4]:.2g}, CS {full_p(s, ALL, 'cs')[4]:.2g}")
print("change = EV with the factor minus EV without it, in percentage points; with 200 splits, set (a):", dt(drop_test("fig11ef-distance-adds-nothing", "a", 4, n=200)))
# How large a contribution would the paper's test have found? Two groups of 20, SD of the five-factor EV across splits.
r = cv("fig11ef-distance-adds-nothing"); need = (stats.norm.ppf(.975) + stats.norm.ppf(.8)) * np.sqrt(2 / 20)
print(f"smallest change found with 80% power at p < 0.05: CP {need * r['cp'].std():.1f}, CS {need * r['cs'].std():.1f} points")
''','Distance beyond the tunings (Figure 11E)',"The paper's main claim.")
claim('fig11ef-tunings-add','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        t = {k: drop_test("fig11ef-tunings-add", s, k, o) for k in (1, 2, 3)}
        print(f"set ({s}) seed +{o}: lower EV at p < 0.05 in {sum(v[0] > 0 and v[1] < .05 for x in t.values() for v in x.values())} of 6; on shared splits {sum(v[2] > 0 and v[3] < .05 for x in t.values() for v in x.values())} of 6")
        if o == 0:
            for k, x in t.items(): print(f"     {FACTORS[k]:13s} {dt(x)}")
''','What each tuning adds (Figure 11E)')
claim('fig11ad-order-of-factors','''
SUBSETS = [list(c) for n in range(1, 6) for c in itertools.combinations(ALL, n)]
def tree(s, offset=0, n=20):
    rng = rng_for("fig11ad-order-of-factors", offset); return {tuple(c): cross_validate(SETS[s], c, rng, n) for c in SUBSETS}
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        t, big, line = tree(s, o), tree(s, o, 200), []
        for m in ("cp", "cs"):
            up = [(c, big[tuple(sorted(c + (2,)))][m].mean() - big[c][m].mean()) for c in big if 2 not in c]
            gain = {k: [(c, t[tuple(sorted(c + (4,)))][m].mean() - t[c][m].mean(), stats.ttest_ind(t[tuple(sorted(c + (4,)))][m], t[c][m])[1]) for c in t if 4 not in c and len(c) >= k] for k in (2, 3)}
            line.append(f"{m.upper()} STRF raises EV in {sum(x[1] > 0 for x in up)} of {len(up)} (smallest {min(x[1] for x in up):+.2f}); distance raises it at p < 0.05 in {sum(g > 0 and p < .05 for _, g, p in gain[3])} of {len(gain[3])} (three or more factors), {sum(g > 0 and p < .05 for _, g, p in gain[2])} of {len(gain[2])} (two or more)")
        print(f"set ({s}) seed +{o}: " + "; ".join(line))
        if s == "a" and o == 0:
            for m in ("cp", "cs"): print("    EV by number of factors, 200 splits,", m.upper(), {n: (round(min(big[c][m].mean() for c in big if len(c) == n), 1), round(max(big[c][m].mean() for c in big if len(c) == n), 1)) for n in range(1, 6)})
''','Order of factors (Figure 11A and C)')
claim('fig10cd-reduced-additivity','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        r, c, line = singles("fig10cd-reduced-additivity", s, o, 20), cv("fig10cd-reduced-additivity", s, offset=o + 1, n=20), []
        for m in ("cp", "cs"):
            total = sum(x[m] for x in r); line.append(f"{m.upper()} sum of singles {total.mean():.1f}, combined {c[m].mean():.1f}, t-test p {stats.ttest_ind(total, c[m])[1]:.2g}")
        print(f"set ({s}) seed +{o}: " + "; ".join(line))
    a, b = np.sum([in_sample(s, [k]) for k in ALL], 0), np.array(in_sample(s))
    q = [sum(cv("fig10cd-reduced-additivity", s, [k], kind="pair")[m].mean() for k in ALL) for m in ("cp", "cs")]; w = cv("fig10cd-reduced-additivity", s, kind="pair")
    print(f"   no cross-validation: CP {a[0]:.1f} and {b[0]:.1f}, reduction {100 * (1 - b[0] / a[0]):.0f}%; CS {a[1]:.1f} and {b[1]:.1f}, {100 * (1 - b[1] / a[1]):.0f}%.  Pair cross-validation: CP {q[0]:.1f} and {w['cp'].mean():.1f}, CS {q[1]:.1f} and {w['cs'].mean():.1f}")
''','Additivity (Figure 10C)')
claim('distance-equal-sampling','''
def sampled(s, m, rng, size=64):
    D_ = SETS[s]; h = np.rint(D_.X[:, 4] / .2).astype(int); return D_.keep(np.sort(np.concatenate([rng.choice(v, min(size, len(v)), replace=False) for v in (np.where(h == q)[0] for q in range(8))])))
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        rng, runs = rng_for("distance-equal-sampling", o), {"one factor": [], "five factors": []}
        for _ in range(20):                      # 20 subsamples, 10 cell splits of each; the paper gives no number
            q = sampled(s, None, rng); splits = [q.split(rng) for _ in range(10)]
            runs["five factors"].append(cross_validate(q, ALL, None, 10, splits=splits)); one = [cross_validate(q, [k], None, 10, splits=splits) for k in (0, 4)]
            runs["one factor"].append({k: np.c_[one[0][k], one[1][k]] for k in ("b_cp", "b_cs", "p_cp", "p_cs")})
        for name, r in runs.items():
            col = (0, 1) if name == "one factor" else (0, 4); line = []
            for k, f in zip(col, ("OD", "distance")):
                for m in ("cp", "cs"):
                    b, p = np.concatenate([x["b_" + m][:, k] for x in r]), np.concatenate([x["p_" + m][:, k] for x in r]); line.append(f"{f} {m.upper()} {np.median(b):+.2f} p {np.median(p):.2g}/{z_p(b):.2g}")
            print(f"set ({s}) seed +{o} {name:12s} coefficient, p readings a/b: " + "; ".join(line))
rng = rng_for("distance-equal-sampling", 1); out = []
for _ in range(200): q = sampled("a", None, rng); out.append([logit(q.X[:, [4]], q.Z)[1][1], logit(q.X, q.Z)[1][5], linear(q.X[q.s][:, [4]], np.log(q.Y[q.s]))[1][1], linear(q.X[q.s], np.log(q.Y[q.s]))[1][5]])
print("without cross-validation, distance, median p over 200 subsamples: CP alone, CP of five, CS alone, CS of five:", np.median(out, 0))
''','Equal numbers of pairs per distance')
claim('vertical-diagonal-distance','''
for s, m in MASK.items():
    for name, v in (("vertical", d["V_distance"]), ("diagonal", d["EU_distance"])):
        D_ = Pairs(np.c_[X[:, :4], v], Z, Y, i, j).keep(m)
        for model, cols in (("one factor", [4]), ("five factors", ALL)):
            r = cross_validate(D_, cols, rng_for("vertical-diagonal-distance")); k = len(cols) - 1
            print(f"set ({s}) {name} {model:12s} CP coefficient {r['b_cp'][:, k].mean():+.2f}, p readings a/b/c {pr(r, 'cp', k)}, fit to all pairs {logit(D_.X[:, cols], D_.Z)[1][-1]:.2g}; CS {r['b_cs'][:, k].mean():+.2f}, p {pr(r, 'cs', k)}, all pairs {linear(D_.X[D_.s][:, cols], np.log(D_.Y[D_.s]))[1][-1]:.2g}")
D_ = Pairs(np.c_[X[:, :4], d["V_distance"]], Z, Y, i, j); print("other seeds, set (a), vertical alone, CP, reading a:", [float(f"{p_readings(cross_validate(D_, [4], rng_for('vertical-diagonal-distance', o)), 'cp')['a']:.2g}") for o in SEEDS[1:]])
print("CP by vertical distance:", {round(float(v), 1): round(float(Z[d["V_distance"] == v].mean()), 3) for v in np.unique(d["V_distance"].round(1)) for v in [d["V_distance"][np.argmin(abs(d["V_distance"] - v))]]})
''','Vertical and diagonal distance')
claim('model-selection-three-factors','''
def select(s, m, pvals):
    first = [k for k in ALL if pvals(s, [k], m)[0] < .2]; cols, steps = list(first), []
    while cols:
        p = pvals(s, cols, m)
        if p.max() < .05: break
        steps.append((FACTORS[cols[int(p.argmax())]], round(float(p.max()), 3))); cols.pop(int(p.argmax()))
    return [FACTORS[k] for k in ALL if k not in first], steps, [FACTORS[k] for k in cols]
def median_p(s, cols, m): return np.median(cv("model-selection-three-factors", s, cols, SEED)["p_" + m], 0)
def ztest_p(s, cols, m): return z_p(cv("model-selection-three-factors", s, cols, SEED)["b_" + m])
for s in SETS:
    for m in ("cp", "cs"):
        SEED = 0
        for name, fn in (("fit to all pairs", full_p), ("O4 a, training fits", median_p), ("O4 b, z-test", ztest_p)):
            f, st, keep = select(s, m, fn); print(f"set ({s}) {m.upper()} {name:20s} screened out {f}; removed {st}; left {keep}")
for SEED in SEEDS[1:]: print("reading a, seed", SEED, [select("a", m, median_p)[2] for m in ("cp", "cs")])
''','Model selection')
claim('table2-likelihood-ratio','''
for s in SETS:
    D_ = SETS[s]
    for m, X_, y, f in (("CP", D_.X, D_.Z, loglik_cp), ("CS", D_.X[D_.s], np.log(D_.Y[D_.s]), loglik_cs)):
        five, three = f(X_, y), f(X_[:, 1:4], y); no_d, no_od = f(X_[:, :4], y), f(X_[:, 1:], y); lr = 2 * (five - three)
        print(f"set ({s}) {m}: log-likelihood {three:.1f} with three factors, {five:.1f} with five; chi2(2) {lr:.2f}, p {stats.chi2.sf(lr, 2):.3g} (half of it {stats.chi2.sf(lr, 2) / 2:.3g}); distance alone p {stats.chi2.sf(2 * (five - no_d), 1):.2g}, OD alone p {stats.chi2.sf(2 * (five - no_od), 1):.2g}")
print("paper, both monkeys: chi2(2) 2.6 and 2.11, p = 0.14 and 0.17")
''','Likelihood ratio test (Table 2)')
claim('table3-reduced-model-variance','''
for s in SETS:
    for o in SEEDS if s == "a" else (0,):
        r, f = cv("table3-reduced-model-variance", s, [1, 2, 3], o), cv("table3-reduced-model-variance", s, ALL, o)
        print(f"set ({s}) seed +{o}: three factors CP {ms(r['cp'])}, CS {ms(r['cs'])}; five factors on the same splits CP {f['cp'].mean():.2f}, CS {f['cs'].mean():.2f}")
    q = cv("table3-reduced-model-variance", s, [1, 2, 3], kind="pair"); print(f"   pair cross-validation: CP {q['cp'].mean():.2f}, CS {q['cs'].mean():.2f}")
print("paper, M1: CP 12.9 (tolerance 1.29), CS 14.2 (2.0)")
''','Reduced model (Table 3)')
claim('table3-reduced-betas','''
paper, tol = np.array([.79, 3.18, 2.96, .48, .28, .73]), np.array([.079, .318, .296, .048, .028, .073])
print("order: SF/phase/ori, STRF, color; paper, M1:", paper)
for s in SETS: beta_table("table3-reduced-betas", s, [1, 2, 3], paper, tol)
for s in SETS:
    for n in (20, 200):
        for o in SEEDS if s == "a" else (0,):
            rng = rng_for("table3-reduced-betas", o); a, b = cross_validate(SETS[s], [1, 2, 3], rng, n), cross_validate(SETS[s], ALL, rng, n)
            print(f"set ({s}) {n:3d} fits, seed +{o}: three against five factors, t-test p, CP {stats.ttest_ind(a['b_cp'], b['b_cp'][:, 1:4])[1]}, CS {stats.ttest_ind(a['b_cs'], b['b_cs'][:, 1:4])[1]}")
''','Coefficients of the reduced model (Table 3)')
md(open('tail.md').read() if __import__('os').path.exists('tail.md') else '## Blocked')
nb=new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for n,c in enumerate(nb.cells): c['id']=f'c{n:03d}'
nbf.write(nb,R+'entries/chu-2014/reproduce_chu_2014.ipynb')
tested=[c.metadata['tags'][0][6:] for c in cells if c.cell_type=='code' and c.metadata.get('tags') and c.metadata['tags'][0].startswith('claim:')]
print(len(tested),'tested; blocked:',[c for c in claims if c not in tested])
E
cat entries/fouke-2025/requirements.in entries/fouke-2025/entry.yaml; cd $TMPDIR/w && python3 build.py
```

```
dandi
h5py
matplotlib
numpy
pandas
remfile
scipy
statsmodels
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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('build.py').read()
s=s.replace("rate = n_spikes / 900 * 900 / last ","rate = n_spikes / last ")
s=s.replace("md(open('tail.md')","""md('''## What M1 shows of two blocked claims

`double-detections` counts pairs over both monkeys, and `fig7-height-vs-significance` compares the monkeys, so neither can be decided on M1. The M1 side is shown here.''')
code('''
narrow, full_rule = [], []
for a, b in zip(ii, jj):
    c = pvc5.cch(trains[a], trains[b]); h = c / np.sqrt(len(trains[a]) * len(trains[b]))
    pk = [h[50 + k] > h[49 + k] + h[51 + k] for k in (-1, 0, 1)]
    narrow.append(any(pk)); full_rule.append(any(q and h[50 + k] > .05 for q, k in zip(pk, (-1, 0, 1))))
narrow, full_rule = np.array(narrow), np.array(full_rule); other = (d["Tag"][at] == 0) & diff
print(f"rule of 2.2 on {len(ii)} pairs of M1: narrow peak {narrow.sum()}, narrow and above 0.05 {full_rule.sum()} (on different channels {(full_rule & diff).sum()}); paper, both monkeys: 101 of 3503")
print(f"pairs on different channels with Tag = 0: {other.sum()} with spikes; narrow peak {(narrow & other).sum()}, full rule {(full_rule & other).sum()}")
for s, m in MASK.items(): print(f"height against significance in M1, set ({s}): point-biserial r {np.corrcoef(Y[m], Z[m])[0, 1]:.3f}, area under the ROC curve {auc(Z[m].astype(float), Y[m]):.3f}")
''')
md(open('tail.md')""",1)
open('build.py','w').write(s)
E
python3 build.py; cd 
printf 'aiohttp\nfsspec\nmatplotlib\nnumba\nnumpy\nscipy\n' > entries/chu-2014/requirements.in
cat > entries/chu-2014/entry.yaml <<'E'
schema_version: 1
name: chu-2014
type: reproduction
title: Tuning similarity, cortical distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)
description: Tests the findings of Chu, Chien and Hung (2014) that can be tested on CRCNS data set pvc-5, which
  holds one of the paper's two monkeys, M1, with the pairwise tuning similarities, distances and correlogram
  measures of 2278 pairs of V1 units, and the sorted spikes of 15 minutes of spontaneous activity. It refits the
  paper's models of correlation probability and strength, and recomputes the jitter test from the spikes. The
  second monkey and every stimulus block are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_chu_2014.ipynb
  title: Reproducing Chu et al. (2014) from CRCNS pvc-5
  runtime_minutes: 10
helpers:
- pvc5.py
related:
- id: crcns:pvc-5/unversioned
  relation: uses_data
- id: doi:10.1016/j.visres.2014.01.008
  relation: reproduces
E
python tools/entry.py lock entries/chu-2014 2>&1 | tail -3; time python tools/entry.py run entries/chu-2014 2>&1 | tail -40; date -u
```

```
40 tested; blocked: ['double-detections', 'figs1-temporal-cutoff', 'strf-sta-stc-counts', 'color-tuned-cells', 'fig4fg-hue-luminance-preference', 'figs2-evoked-vs-spontaneous', 'fig7-height-vs-significance', 'fig8-color-pairs', 'od-third-monkey', 'strf-sta-beats-energy', 'orientation-sf-alone', 'table3-consistent-across-monkeys', 'hue-luminance-only-combined', 'od-block-glm']
wrote chu-2014/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-chu-2014 in executed/chu-2014/.venv/share/jupyter/kernels/registry-chu-2014
pass  reproduce_chu_2014.ipynb  (567 s)

real	9m31.428s
user	15m37.234s
sys	0m3.520s
Tue Dec 22 05:55:23 UTC 2026
```

**Agent**

First full run passes in 9.5 minutes. Reading the outputs before I write any conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags'))
        for o in c.outputs:
            if o.output_type=='stream': print(o.text.rstrip())
            elif o.output_type=='error': print('ERR',o.ename,o.evalue)
E
python3 $TMPDIR/w/show.py executed/chu-2014/reproduce_chu_2014.ipynb > $TMPDIR/w/out.txt; wc $TMPDIR/w/out.txt; ls -a executed/chu-2014
```

```
616 11259 65606 /tmp/claude-1001/w/out.txt
.
..
.clean-run.json
.venv
reproduce_chu_2014.ipynb
result.json
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/out.txt",
 "allow_large": true
}
```

```
1	##### None
2	data set pvc-5 version unversioned
3	febcda4aadfbb1b29532420f6d8055b6  crcns-pvc5-data-description.pdf
4	fa35a98fd8fb92165e1c5efe6b22809c  crcns-pvc5.zip
5	3761394bb30a5525f09596158df2dd9c  filelist.txt
6	##### ['sanity']
7	files under rawSpikeTime: 46 channels; variables of the pair files:
8	  rawCCHpeakheight     n 2278  min   0.0000  max  0.0546  mean  0.0140  SD 0.0082  NaN 0
9	  CCG_peakH            n 2278  min   0.0000  max  0.0069  mean  0.0010  SD 0.0008  NaN 0
10	  SigPairs             n 2278  min   0.0000  max  1.0000  mean  0.1936  SD 0.3951  NaN 0
11	  Tag                  n 2278  min   0.0000  max  1.0000  mean  0.9640  SD 0.1863  NaN 0
12	  OD_simi2             n 2278  min  -0.7737  max  1.0000  mean  0.5139  SD 0.3517  NaN 0
13	  SF_phase_Ori_simi    n 2278  min  -0.5020  max  0.9262  mean  0.2817  SD 0.2729  NaN 0
14	  STRFsimi             n 2278  min  -0.6616  max  0.9332  mean  0.2002  SD 0.2503  NaN 0
15	  color_simi           n 2278  min  -0.6331  max  0.8622  mean  0.0795  SD 0.2051  NaN 0
16	  V_distance           n 2278  min   0.0000  max  1.2000  mean  0.4209  SD 0.3046  NaN 0
17	  H_distance           n 2278  min   0.0000  max  1.4000  mean  0.5121  SD 0.3644  NaN 0
18	  EU_distance          n 2278  min   0.0000  max  1.8439  mean  0.7355  SD 0.3521  NaN 0
19	units 68 on 47 channels; units per depth (mm): {0.4: 11, 0.6: 10, 0.8: 13, 1.0: 12, 1.2: 8, 1.4: 10, 1.6: 4}
20	Euclidean distance is the hypotenuse of the other two: True
[... 597 more lines not kept]
```

**Agent**

The outputs are consistent, and I have enough to settle outcomes. First, the attempt-record format and schema.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s)[:9000])
E
head -c 5000 attempts/fouke-2025-01.yaml; grep -n "^findings" -A25 attempts/fouke-2025-01.yaml; grep -n "^provenance" -A20 attempts/fouke-2025-01.yaml; tail -12 entries/fouke-2025/README.md
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > q.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,'entries/chu-2014')
from pvc5 import *
d,spikes,unit,*_=pickle.load(open('st.pkl','rb'))
v={(c,k):100*np.mean(np.diff(t)<2.5) for c in spikes for k,t in spikes[c].items() if k>0}
print({(int(a),b):round(float(x),1) for (a,b),x in v.items() if x>5}, 'in analysed',sum(v[u]>5 for u in unit[:67]))
z=open_zip(); m=sio.loadmat(io.BytesIO(z.read(ROOT+'Stimulus/STRF/BWRC04212009.mat')),squeeze_me=True,struct_as_record=False)['z']
print(len(m.numStims),m.stimpix,m.cond); m=sio.loadmat(io.BytesIO(z.read(ROOT+'Stimulus/Colors/ColorPatchparams.mat')),squeeze_me=True,struct_as_record=False)['z']; print(m.numStims,len(m.stim))
m=sio.loadmat(io.BytesIO(z.read(ROOT+'Stimulus/OD/ODparams.mat')),squeeze_me=True,struct_as_record=False)['z']; print(m.numStims,vars(m.stim[0]))
m=sio.loadmat(io.BytesIO(z.read(ROOT+'Stimulus/SF_phase_Ori/SFgrating_GRAYparams.mat')),squeeze_me=True,struct_as_record=False)['z']; print(m.numStims)
E
v/bin/python q.py
```

```
{(114, 1): 6.1, (116, 2): 9.0, (122, 1): 8.9, (66, 2): 5.8, (76, 1): 5.2, (76, 2): 9.0, (82, 1): 10.2, (90, 1): 12.9, (93, 1): 12.6, (98, 1): 11.8} in analysed 9
20480 6.773534829933631 [array([[249, 253, 255],
        [  0,   0,   0]], dtype=uint8)
 array([[  0,   0,   0],
        [249, 253, 255]], dtype=uint8)]
64 64
8 {'_fieldnames': ['eye', 'or', 'pixPerCyc', 'tf', 'color'], 'eye': 1, 'or': 0, 'pixPerCyc': 128, 'tf': 1, 'color': array([[0, 0, 0],
       [1, 0, 0],
       [0, 1, 0],
       [0, 0, 1],
       [1, 1, 0]], dtype=uint8)}
256
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -rn "measured" tools/*.py | head -20; ls tests | head; ls questions/ | head -3; date -u
```

```
tools/build_site.py:2025:    The notes are the agent's account of what it measured and mostly open with the result, so this line lets a
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
README.md
adams-2017.yaml
aimon-2019.yaml
Tue Dec 22 05:56:39 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > rec.py <<'E'
import json,yaml,textwrap
R=''
claims=[c for c in yaml.safe_load(open(R+'claims/chu-2014.yaml'))['claims']]
NB='reproduce_chu_2014.ipynb'
RE,PA,NO='reproduced','partially_reproduced','not_reproduced'
M1='Tested on M1 only. M2 is not in the data set, and the M1 part of the criterion decides.'
O1='The pair set is open (O1). It is run on all 2278 pairs, on the 2257 without same-channel pairs, and on the 2196 the file keeps with Tag = 1. That Tag stands for the paper\'s exclusions is an assumption, as it is not documented.'
O4='How a p-value is taken with cross-validation is not defined (O4). Assumed to be the coefficient\'s p-value in the training fits, median over splits. The data description names glmfit, which returns that p-value. The z-test of the explained variance is ruled out by Table 1, where 0.8 plus or minus 0.1% over 200 splits would give p near 0.6 for a factor the paper calls significant (p = 0.02).'
ZERO='The four significant pairs with a deposited strength of 0 are left out of the strength models, as their log does not exist.'
SIGN='Assumed: the sign of the OD index, which the files do not give, is the one that makes most units contralateral (Results 3.4, "the higher number of contralateral OD cells sampled"; 3.1.1). The offset is known within 0.23, and the middle and both ends are run.'
T={}
def t(id,o,res,notes='',dev=(),m=None,assumed=False,seed=False): T[id]=dict(o=o,res=' '.join(res.split()),notes=' '.join(notes.split()),dev=list(dev),m=m,assumed=assumed,seed=seed)
t('sample-units-pairs',PA,'''The pair files hold 68 units and 2278 pairs, as the paper gives for M1. The spike files hold 95 sorted clusters, of which 90 have at least 500 spikes, where the paper has 117 and 107 (tolerance 10.7).''',
'''One unit is on channel 127, which has no spike file, and one has 340 spikes, under the paper's minimum of 500. Pairs are 2257 without same-channel pairs and 2196 with Tag = 1, all within tolerance.''',
[M1,'The receptive field selection cannot be repeated, since the spikes of the checkerboard block are not deposited. The units kept are read from the pair files, reading (b) of the criterion.'],[90,68,2278])
t('fig1f-od-similarity-skew',RE,'''OD similarity has skewness -0.80, its mode is in the top bin (567 of 2278 pairs from 0.8 to 1), and it runs from -0.77 to 1, with 10.1% of pairs below 0. The three pair sets agree.''','',[M1,O1])
t('fig2g-3g-4h-unimodal-similarities',RE,'''With the figure's bins of 0.1, SF/phase/orientation and color similarity have one peak each. STRF similarity has one peak and a single stray pair in the lower tail, far below counting noise. With bins of 0.2 all three have one peak. The SDs are 0.27, 0.25 and 0.21.''','',
[M1,O1,'A second maximum counts as a peak only when it rises above the dip before it by more than the square root of its count. This is a standard choice, as the paper judges by eye. Read strictly, the one stray STRF pair would be a second maximum.'])
t('fig5-similarity-declines-with-distance',RE,'''The slope of the median similarity over the 8 distances is -0.072 per mm for SF/phase/orientation, -0.237 for STRF and -0.029 for color, and -0.023 for OD, the closest to 0. The order holds in all three pair sets.''',
'''The color slope is close to that of OD. The Pearson correlations over pairs are -0.056, -0.331, -0.047 and, for OD, -0.036.''',[M1,O1])
t('table3-similarity-scores',PA,'''Mean STRF similarity is 0.200, as in Table 3. Mean SF/phase/orientation similarity is 0.282, against 0.17 for M1 (tolerance 0.017), and mean color similarity is 0.079, against 0.07 (tolerance 0.007).''',
'''The three pair sets agree within 0.003. Over significant pairs the means are 0.355, 0.332 and 0.158, none within tolerance.''',[M1,O1],[0.282,0.200,0.079])
t('fig10ab-factor-correlations',PA,'''The three tunings are positively correlated with each other (0.126, 0.058 and 0.107), and STRF similarity is negatively correlated with distance (-0.331). The OD part narrowly fails: the largest correlation of OD, 0.064 with color, exceeds the smallest between tunings, 0.058.''','The three pair sets agree.',[M1,O1])
t('fig1de-od-depth',RE,'''With contralateral as the side of the majority, the median OD index over all units is -0.18 (-0.29 to -0.07 over the possible offsets), and the depth with the lowest median is 1.2 mm at every offset.''',
'''The sign of the overall median follows from the assumed sign and is not an independent test; the depth is. With the opposite sign the overall median is +0.18 and the lowest median is at 0.6 mm. The depth rests on 8 units: in bootstraps over units 1.2 mm has the lowest median in 63% and 1.6 mm in 24%. The index spans 0.95 to 1.73 at each depth.''',
[M1,'The OD index of each unit is recovered from the pairwise OD similarities, which are 1 - |a - b| (2.4.4). The recovery fits all 2278 pairs exactly and leaves the sign and an offset open.',SIGN,'No unit of M1 in the pair files lies at 0.2 mm, the depth the criterion leaves out.'],assumed=True)
t('fig8-od-pair-types',PA,'''Contra-binocular pairs give more significant pairs than binocular-binocular ones (151 and 114 at the middle offset, thirds). Contra-contra pairs do not give the most (64). Both hold for every offset, both class limits and all three pair sets.''',
'''At the middle offset with thirds, CP runs from 0.13 to 0.23 and mean log10 CS from -2.90 to -2.70 over pairings. At the lowest offset the counts are 117 contra-contra, 166 contra-binocular and 75 binocular-binocular.''',
[M1,O1,SIGN,'The criterion has no rule for a partial result. The outcome is partial because one of its two parts holds.','Each pair is counted once, so contra-binocular includes both orders of the two cells.'],assumed=True)
t('fig8-layer4-od',PA,'''Among the 190 pairs within layer 4, contra-contra and contra-binocular pairs have the two highest mean strengths at the middle offset (log10 CS -2.71 and -2.70, against -2.78 or lower). They are not the top two in CP (0.29 and 0.13, against 0.18 for binocular-ipsilateral). In count they are not the top two either (6 and 10, against 8 for binocular-binocular).''',
'''Over the offsets, class limits and pair sets, one or two of the three measures hold, never none or all. Without same-channel pairs the count holds in most cases. The numbers are small: 20 units.''',[M1,O1,SIGN,'The third monkey the paper cites for this is not in the data set.'],assumed=True)
t('firing-rates',RE,'''The mean rate in the spontaneous block is 10.30 sp/s over the 90 units with at least 500 spikes, reading (b), against 9.9 (tolerance 0.99). It is 12.49 sp/s over the 67 analysed units and over their pairs, readings (a) and (c), outside the tolerance.''','',
[M1,'Reading (b) uses the 90 deposited clusters with at least 500 spikes, where the paper has 107 in M1. Readings (a) and (c) use 67 of the 68 units.','Which cluster each analysed unit is had to be inferred from correlogram peaks.'],10.30)
t('fig7-significant-fraction',RE,'''The file marks 441 of 2278 pairs as significant (19.4%), against 404 (18%, tolerance 40.4). It marks 428 without same-channel pairs and 425 with Tag = 1.''',
'''The jitter test recomputed from the deposited spikes gives more: 510, 491, 463 and 489 of 2211 pairs under the four readings of O6 (20.9 to 23.1%). It makes the same call as the file in 82 to 83% of pairs, where 67 to 68% is expected by chance. Of the recomputed counts only plus or minus 25 ms in one train on different channels (443) is within the tolerance. The outcome rests on the authors' own significance variable. Over five seeds the count for every third unit, fixed windows and one train, is 50 to 62.''',
[M1,O1,'The recomputed test covers 67 of 68 units, as channel 127 has no spike file.','The paper does not say whether one or both trains are jittered, or how (O6). All four readings are run.'],441)
t('fig6hi-raw-peak-declines',NO,'''The correlation of the deposited raw peak height with distance over significant pairs is r = -0.058 (p = 0.22, n = 441). The sign and the size fit the paper's -0.1 (tolerance 0.05), but it is not significant in any pair set (p 0.22 to 0.31).''',
'''Recomputed from the spikes with the paper's definition, r is -0.081 and -0.079 (p = 0.069 and 0.079) with fixed 50 ms windows, and -0.115 and -0.123 (p = 0.014 and 0.007) with shifts of up to 25 ms, so the M1 result does appear under those two readings. Over all 2278 pairs, r is -0.076 (p = 0.0003).''',[M1,O1,'The deposited raw heights decide. They differ from the peak of the 1 ms correlogram of the deposited spikes.'],-0.058)
t('fig6jk-cp-declines',RE,'''Mean CP falls with distance with R = -0.969 (p = 7.5e-05) over subsamples of 64 pairs per distance, and R = -0.966 over all pairs, within the tolerance of the paper's -0.9 (0.09).''',
'''Over five seeds R is -0.969 to -0.964. Without same-channel pairs, and with Tag = 1, it is -0.942. Single subsamples give a median of -0.87.''',[M1,O1,'1000 subsamples are averaged, a standard large number. Where a distance has fewer than 64 pairs (62 at 1.4 mm with Tag = 1), all are used.'],-0.969)
t('fig6lm-cs-weak-decline',NO,'''Log strength is not significantly correlated with distance in M1 (r = -0.066, p = 0.17, n = 437; subsamples of 64 pairs per distance, median p = 0.19). The outcome depends on the log: untransformed strength gives r = -0.147, p = 0.002, and a median p of 0.019 in the subsamples, close to the paper's 0.02.''',
'''Over five seeds the median p in the subsamples is 0.16 to 0.19 on the log and 0.016 to 0.019 without it. The deposited strengths have a tail of near-zero values that dominates the log (skewness -1.77, against 0.99 untransformed). Strengths recomputed from the spikes decline with distance either way (r = -0.22 to -0.30, p below 1e-6). Question for the authors: were strengths log-transformed for the p-values of Figure 6L and 6M, and were the pairs subsampled?''',
[M1,O1,'Assumed: strength is log-transformed. The paper correlates strengths on the log elsewhere ("Pearson correlation of log spike correlation strengths", Results, paragraph 1), calls them normal after the log (2.4.8), and draws Figure 6L on a log axis. Against this, 2.4.3 defines strength as the height itself, and the legend does not mention a log.',ZERO],assumed=True)
t('fig8-depth',PA,'''Pairs at the same depth have a higher CP (0.365 against 0.165), a higher mean log10 CS (-2.717 against -2.775) and more significant pairs per depth bin (16.9 against 15.4). Near layer 4 only the strength is higher (-2.80 and -2.59 at 1.0 and 1.2 mm, against a mean of -2.89). The number is lower there (11 and 13, against 18.8).''',
'''With depths up to 0.2 mm apart, all three measures are also higher (0.251 against 0.153, -2.736 against -2.786, 18.1 against 13.7). Without same-channel pairs, the number per bin at the same depth is not higher (15.0 against 15.4); up to 0.2 mm it is (17.1 against 13.7). The layer 4 part fails on number in every set. CP at one depth is highest at 1.4 mm (0.51) and is 0.17 and 0.46 at 1.0 and 1.2 mm.''',
[M1,O1,'Assumed: all 2278 pairs are the pair set, as every n the paper reports implies. The pair set decides the first part for pairs at the same depth.','Cells at 0.2 mm are absent from the pair files.'],assumed=True)
EVQ='Question for the authors: how was explained variance across cells computed, and are the splits, or the pairs they are drawn from, different from those described in 2.4.10?'
t('fig9ac-cp-explained-variance',NO,'''The five-factor model explains 6.2 +- 0.4% of the held-out variance in CP across cells (5.3 and 5.4% in the other pair sets), against 13.6% (tolerance 1.36).''',
'''Over five seeds the mean is 6.2 to 7.2%. Across pairs it is 12.0%, and with no cross-validation 12.8%, the latter within the tolerance. With significance recomputed from the spikes it is 10.2%. '''+EVQ,[M1,O1],6.20)
t('cs-explained-variance',NO,'''Across cells the model predicts strength worse than the mean of the held-out pairs does: explained variance is -6.7 +- 2.4% (-9.8 and -9.6% in the other pair sets), against 14.2% (tolerance 1.42).''',
'''Over five seeds it is -11.4 to -5.1%, with an SD of 33 points over splits and a median of 2.8%. Across pairs it is 15.7%, and 18.6% with no cross-validation. On the log scale it is -12.0%. With strengths recomputed from the spikes it is 7.8%. '''+EVQ,[M1,O1,ZERO],-6.71)
t('cp-goodness-of-fit',NO,'''The Hosmer-Lemeshow test rejects the fit in M1: median chi2 31.5 and p = 0.0001 on held-out pairs, and chi2 31.2, p = 0.0001 for the fit to all pairs. The paper has chi2 11.38, p = 0.18.''',
'''In 18% of splits p is above 0.05. The other pair sets agree, and over five seeds the median p is 2e-05 to 3e-04. The misfit is at both ends: the lowest tenth of pairs has CP 0.11 where the model gives 0.05, and the highest 0.57 where it gives 0.49.''',[M1,O1,'Ten groups, from the printed chi2 and p, as the criterion says.'])
t('fig9bd-auc-above-chance',RE,'''The AUC is 0.698 across cells (z-test p = 1e-11) and 0.712 across pairs (p = 3e-22), against 0.69 and 0.70.''','''Over five seeds it is 0.686 to 0.698 and 0.707 to 0.712, with p below 1e-7 each time. The other pair sets agree.''',[M1,O1],[0.698,0.712])
t('fig9bd-auc-above-shuffled',RE,'''The model's AUC (0.691) is higher than after shuffling within penetration (0.543, p = 5e-16) and within row (0.539, p = 5e-15). Both shuffled values are within tolerance of the paper's 0.57 and 0.53.''','''The paired test agrees. Over five seeds the shuffled AUCs are 0.543 to 0.563 and 0.531 to 0.543. The other pair sets agree.''',
[M1,O1,'The 67 pairs of the unit on channel 127 are left out, since the shuffling needs its firing rate. One pair of the rest has no permitted replacement and keeps its own values.','Each of the 20 cross-validations uses a new shuffle of the whole table, trained and tested on shuffled values. 2.4.11 does not say more.'],[0.543,0.539])
t('cs-shuffled-near-chance',NO,'''Explained variance of strength is negative both for the model (-21.1 +- 12.0%) and after shuffling (-12.2 +- 3.0%), and the two do not differ (t-test p = 0.48).''','''Over five seeds p is 0.12 to 0.48, and shuffled values are -22.6 to -12.2%, against 0.46% in the paper. The other pair sets agree. The model itself does not predict strength across cells here (claim cs-explained-variance), so there is nothing for the shuffle to remove.''',
[M1,O1,ZERO,'The 67 pairs of the unit on channel 127 are left out, since the shuffling needs its firing rate.'],-12.18)
t('pair-cv-slightly-better',RE,'''The mean AUC is 0.711 across pairs and 0.694 across cells, 2.4% higher.''','''Over five seeds the gain is 2.1 to 3.2%, and 2.8 to 3.1% in the other pair sets. Explained variance differs far more: 12.0 against 6.2% for CP, and 14.8 against -6.6% for CS.''',[M1,O1])
t('table1-od-non-significant',PA,'''OD alone is not significant at 0.05 for either measure, but p falls below the paper's 0.2: 0.176 for CP and 0.120 for CS. It has the lowest explained variance of the five factors for both.''',
'''Without same-channel pairs p is 0.250 and 0.133, and with Tag = 1 it is 0.267 and 0.150, so CS stays below 0.2. In the training fits of the cross-validation the median p is 0.35 and 0.31 (0.32 to 0.35 and 0.23 to 0.36 over four other seeds). The coefficient for CS is negative (-0.14).''',
[M1,O1,'The p-value is that of the single-factor fit to all pairs, as 3.5.4 describes the screening without cross-validation. The readings with cross-validation are shown.',ZERO])
t('table1-cp-single-factor-variance',NO,'''No single-factor value is within tolerance: SF/phase/orientation -2.4% (paper 2.2), STRF 4.2% (6.5), color 0.4% (4.6), distance -2.1% (0.8). The three tunings are significant, but SF/phase/orientation does not explain more than distance, so the rule for a partial result fails as well.''',
'''Median training p is 0.0017, 7e-09 and 1e-05 for the tunings. The order of SF/phase/orientation and distance is the same in all pair sets and over five seeds. Across pairs the values are 1.4, 7.4, 4.0 and 1.2%, and with no cross-validation 1.7, 7.7, 4.3 and 1.5%.''',[M1,O1,O4],[-2.41,4.22,0.42,-2.08])
t('table1-cs-single-factor-variance',PA,'''The three tunings are each significant for strength (median training p 0.017 for SF/phase/orientation, 0.008 for STRF, 0.0006 for color). None explains variance across cells: -14.7, -14.5 and -8.1%, against 4.4, 3.2 and 8.0%.''',
'''Under the z-test of the coefficient over splits, p is 0.044, 0.056 and 0.002, so STRF misses 0.05 and the outcome would be not reproduced. Over four other seeds the largest median training p is 0.015. Across pairs only color explains variance (5.9%).''',[M1,O1,O4,ZERO],[-14.66,-14.48,-8.14],assumed=True)
t('table1-best-predictors',PA,'''STRF ranks first and color second for CP, and color ranks first for CS, as in the paper. Second for CS is STRF (-12.7%) and not SF/phase/orientation (-14.0%).''',
'''The two are nearly tied, and one of the five seeds puts SF/phase/orientation second, which gives the paper's whole order. The fit to all pairs without cross-validation also gives the paper's order. All values for CS are negative. The other pair sets agree with the outcome.''',[M1,O1,ZERO],seed=True)
t('color-strongest-predictor',RE,'''By single-factor explained variance averaged over CP and CS, reading (b), color ranks first (-3.2%) and STRF second (-5.9%).''',
'''This holds for five seeds and all pair sets, though the averages are negative. By coefficients, reading (a), STRF ranks first for CP and SF/phase/orientation second for CS, so that reading does not give the ranking.''',[M1,O1,ZERO])
t('cv-distance-single-factor',RE,'''Distance alone predicts CP (coefficient -0.97, median training p = 0.004) and does not predict strength (p = 0.40).''',
'''The paper has p = 0.02 and 0.07. The z-test of the coefficient gives 0.004 and 0.25. The z-test of the explained variance gives 0.73 for CP, under which the claim would fail. Five seeds and all pair sets agree under the first two.''',[M1,O1,O4,ZERO],assumed=True)
t('table1-single-factor-betas',NO,'''At most 3 of the 10 M1 coefficients are within tolerance under any reading, and one has the wrong sign: OD for strength is -0.13, against 0.09.''',
'''From all pairs, CP: OD 0.18, SF/phase/orientation 1.26, STRF 2.71, color 2.28, distance -0.95 (paper 0.2, 1.4, 3.3, 3.7, -0.7). CS: -0.13, 0.61, 0.59, 0.88, -0.14 (paper 0.09, 0.52, 0.45, 0.84, -0.16). The OD coefficient for strength is not significant (p = 0.12). The other nine have the printed sign.''',
[M1,O1,ZERO],[0.183,-0.126,1.261,0.614,2.709,0.592,2.284,0.875,-0.951,-0.137])
t('table1-combined-betas',NO,'''At most 2 of the 10 M1 coefficients are within tolerance under any reading, and OD for strength is negative (-0.23, against 0.11). Distance does shrink towards 0, from -0.96 to -0.24 for CP and from -0.13 to 0.08 for CS.''',
'''From all pairs, CP: OD 0.11, SF/phase/orientation 0.92, STRF 2.42, color 1.95, distance -0.24. CS: -0.23, 0.53, 0.40, 0.77, 0.08. In the fit to all pairs the negative OD coefficient for strength is significant (p = 0.003) and distance is not (p = 0.21 and 0.55).''',
[M1,O1,ZERO],[0.105,-0.229,0.923,0.529,2.420,0.396,1.952,0.771,-0.244,0.076])
t('fig11ef-distance-adds-nothing',RE,'''Adding distance to the four other factors changes explained variance by -0.2 points for CP (p = 0.91) and -18.2 points for CS (p = 0.078). OD does not raise it either (-0.3 and -19.8 points).''',
'''Leaving distance out never lowers explained variance significantly, in any pair set or seed. With two of the other seeds the CP model without distance is significantly better (p = 0.002 and 0.03), so the criterion's p > 0.05 is not met there, though the claim that distance adds nothing is. On shared splits the changes are -0.8 and -5.5 points. The test is weak: it would find a contribution of 5.7 points for CP or 26.6 for CS with 80% power. The fit to all pairs, which does not depend on splits, agrees (p = 0.21 for CP and 0.55 for CS).''',[M1,O1,ZERO],seed=True)
t('fig11ef-tunings-add',NO,'''Leaving out a tuning lowers explained variance significantly in 1 of the 6 comparisons in M1 (STRF for CP, +5.2 points, p = 0.028).''',
'''Over the five seeds the count is 1, 0, 5, 2 and 1 of 6; at 5 of 6 the outcome would be partial. On shared splits STRF and color for CP and color for CS add variance (3 of 6). In the fit to all pairs every tuning is significant in both models (p below 0.01). The spread over splits (SD 6 points for CP and 33 for CS) leaves an unpaired test of 20 against 20 little power.''',
[M1,O1,ZERO,'The rule for a partial result, nine of twelve comparisons, is read for M1 as at least five of six.'],seed=True)
t('fig11ad-order-of-factors',PA,'''Adding distance to three or more factors never raises explained variance significantly (0 of 5 subsets for CP and for CS). Adding STRF raises it for all 15 subsets for CP, by at least 4.1 points, but only for 9 of 15 for CS.''',
'''Over the other seeds STRF raises CS in 10 or 11 of 15 subsets. With one seed distance raises CP significantly for 1 of 5 subsets, where neither part would hold. With two or more factors included, distance is significant in 0 of 11 subsets at the claim's seed. The other pair sets agree.''',[M1,O1,ZERO,'The means are over 200 splits and the t-test over 20 (O2).'],seed=True)
t('fig10cd-reduced-additivity',NO,'''The combined model does not explain less than the sum of the single-factor models but more: 9.2 against -6.9% for CP (p = 0.066) and -9.1 against -119.8% for CS (p = 0.025).''',
'''The direction is the same over five seeds and in all pair sets, because most single-factor values across cells are negative. With no cross-validation CP shows the reduction the paper describes: 12.8% combined against a sum of 15.2%, 16% less.''',[M1,O1,ZERO])
t('distance-equal-sampling',RE,'''With 64 pairs per distance, OD and distance are not significant in the cross-validated fits for either measure, alone or in the five-factor model. The smallest p is 0.058, for distance alone and CP.''',
'''The three readings of O4 agree. Over five seeds the median training p of distance alone for CP is 0.058 to 0.12. This is near the limit, and each training fit has about a quarter of the 512 pairs. Without cross-validation, distance alone is clearly significant for CP in such subsamples (median p below 0.001), and not in the five-factor model (0.39).''',[M1,O1,ZERO,'Twenty subsamples with ten cell splits each. The paper gives no number.','Subsamples are drawn from tested pairs, before keeping the significant ones, the plain reading in the criterion.'])
t('vertical-diagonal-distance',NO,'''Vertical distance predicts CP, alone (coefficient -1.15 per mm, median training p = 0.005) and in the five-factor model (-1.06, p = 0.014). Diagonal distance does so alone (p = 8e-05). Neither predicts strength (p 0.18 or higher).''',
'''CP falls from 0.365 at the same depth to 0.045 at 1.2 mm. The z-test of the coefficient agrees (0.016 and 0.026), as does the fit to all pairs (p below 1e-6). Only the z-test of the explained variance does not find it. Four other seeds and the other pair sets agree.''',[M1,O1,O4,ZERO],assumed=True)
t('model-selection-three-factors',PA,'''For CP the selection ends with SF/phase/orientation, STRF and color, as in the paper. For CS distance is dropped but OD stays, with a negative coefficient.''',
'''By the coefficients of the fit to all pairs. OD enters at the screening with all pairs (p = 0.176 and 0.120, under the limit of 0.2). In CP it is then dropped (p = 0.69), as is distance (p = 0.20). With training-fit p-values CP also ends with the three tunings, and CS with SF/phase/orientation and color, over five seeds. Distance is dropped under every reading.''',[M1,O1,ZERO,'The rule for a partial result, two of four models with distance dropped in all, is read for M1 as one of two.'])
t('table2-likelihood-ratio',PA,'''For CP the five-factor model is not significantly more likely than the three-factor model (chi2(2) = 1.81, p = 0.41). For CS it is (chi2(2) = 9.61, p = 0.008). That comes from OD (p = 0.003) and not from distance (p = 0.55).''',
'''The other pair sets agree (CP p = 0.60 and 0.59, CS p = 0.006 and 0.007). As nested fits require, the log-likelihood here is higher for the five-factor model (-1002.6 against -1003.5 for CP); in Table 2 it is lower. The p-values printed there are half of those of chi2(2).''',[M1+' The paper gives one likelihood for both monkeys.',O1,ZERO,'The criterion has no rule for a partial result. The outcome is partial because the claim holds for one of the two measures.'])
t('table3-reduced-model-variance',NO,'''The three-factor model explains 8.7% of the variance in CP and -3.3% in CS across cells, against 12.9 and 14.2%. It does no worse than the five-factor model on the same splits (7.6 and -8.1%).''',
'''Over five seeds it is 7.7 to 8.7% and -3.7 to 0.7%, above the five-factor model each time. Across pairs it is 12.2 and 16.9%, which would be close to the paper.''',[M1,O1,ZERO],[8.70,-3.32])
t('table3-reduced-betas',NO,'''Two of the 6 M1 coefficients are within tolerance, and with 20 fits the STRF coefficient for CP does not differ between the models (p = 0.27), while that for CS does (p = 0.027).''',
'''CP: 0.93, 2.47 and 1.94 (paper 0.79, 3.18, 2.96). CS: 0.51, 0.35 and 0.74 (0.48, 0.28, 0.73). At most 3 are within tolerance under any reading. With 200 fits, only STRF for CP differs at the claim's seed (p = 0.001), which would make the outcome partial, but not at the four other seeds. With 20 fits one other seed gives only STRF for CP. The test compares random splits, so which coefficients differ changes with the draw.''',
[M1,O1,ZERO,'Assumed: the t-test has 20 fits per model, as every t-test whose n the paper states (2.4.11; Figures 9 to 11). With 200 fits the outcome would be partial.'],[0.928,0.510,2.474,0.345,1.935,0.739],assumed=True,seed=True)
B={
'double-detections':'The claim counts pairs over both monkeys, and M2 is not deposited. In M1 the rule of 2.2, applied to the 2211 pairs with spikes, flags 2 pairs, both on one channel, and none on different channels. The file excludes 61 pairs on different channels through Tag, without saying why, and none of the 59 with spikes meets the rule.',
'figs1-temporal-cutoff':'The recordings with gratings at five temporal frequencies are not deposited.',
'strf-sta-stc-counts':'The spikes of the checkerboard block are not deposited, and no file gives the STAs, STCs or their significance.',
'color-tuned-cells':'The spikes of the color patch block are not deposited. The files hold only the pairwise color similarity.',
'fig4fg-hue-luminance-preference':'The spikes of the color patch block are not deposited. The files hold only the pairwise color similarity.',
'figs2-evoked-vs-spontaneous':'Only the spontaneous block is deposited, and the correlogram file holds one set of heights, for spontaneous activity.',
'fig7-height-vs-significance':'The claim compares the monkeys, and M2 is not deposited. In M1 the point-biserial correlation of height with significance is 0.639 and the area under the ROC curve 0.885.',
'fig8-color-pairs':'The block with achromatic and isoluminant drifting gratings is not deposited, nor is the color sensitivity of the cells.',
'od-third-monkey':'The third monkey is not deposited.',
'strf-sta-beats-energy':'Receptive field energy needs the STAs and STCs. The spikes of the checkerboard block are not deposited, and the files hold only the STA similarity.',
'orientation-sf-alone':'The files hold one similarity over spatial frequency, phase and orientation together. The responses that would give each alone, or the spikes of that block, are not deposited.',
'table3-consistent-across-monkeys':'The claim compares the monkeys, and M2 is not deposited. In M1 the order of the coefficients is that of Table 3 for CP (STRF, color, SF/phase/orientation) and for CS (color, SF/phase/orientation, STRF).',
'hue-luminance-only-combined':'The files hold one similarity over hue and luminance together. The responses that would give each alone, or the spikes of that block, are not deposited.',
'od-block-glm':'The spikes of the OD block are not deposited, nor any correlogram measure from it.'}
F=[
dict(kind='data_missing',severity='major',notebook=NB,output='finding-contents',statement='The data set holds one of the paper\'s monkeys, M1, and one recording block, the 15 min of spontaneous activity. M2, the third monkey, and the spikes of every stimulus block (OD, Gabors, checkerboard, color patches, temporal frequency, color sensitivity) are absent. The tuning data exist only as pairwise similarities. Fourteen of the paper\'s 54 claims cannot be tested, and the other 40 only in M1.'),
dict(kind='other',about='data',severity='major',notebook=NB,output='finding-zero-heights',statement='In M1_CCG.mat 39 pairs have a raw and a corrected correlogram height of exactly 0 and are marked as not significant. The deposited spikes of these pairs have 13 to 685 coincidences in the peak bin, so the zeros are placeholders and not measurements. All 39 have Tag = 0. Nothing documents them, and an analysis of all 2278 pairs takes them as tested pairs without correlation.'),
dict(kind='metadata_error',severity='major',notebook=NB,output='finding-tag',statement='The variable Tag of M1_CCG.mat is described as marking pairs on the same recording channel. It is 1 for 2196 pairs and 0 for 82, so 1 marks the pairs kept. The 82 are the 21 same-channel pairs and 61 pairs on different channels, 0.2 to 1.7 mm apart, whose exclusion is not explained.'),
dict(kind='other',about='data',severity='major',notebook=NB,output='finding-values-differ',statement='Two variables do not match the paper\'s values for M1. The mean SF/phase/orientation similarity is 0.28 (SD 0.27), where Table 3 gives 0.17 (SD 0.2). SigPairs marks 441 pairs as significant (425 with Tag = 1), where the paper has 404. The files may come from a different version of the analysis than the paper\'s.'),
dict(kind='metadata_insufficient',severity='major',notebook=NB,output='finding-heights',statement='The correlogram heights in M1_CCG.mat are not those that the paper\'s definition (1 ms bins) gives on the deposited spikes. The recomputed raw peak is 1.2 times the deposited one (median), and the recomputed jitter-corrected peak 4 times. The deposited values fit a correlogram smoothed over about 15 ms (ratios 0.99 and 1.12), which neither the paper nor the data description mentions. The scale and time resolution of the heights are therefore undocumented.'),
dict(kind='data_missing',severity='minor',notebook=NB,output='finding-missing-channel',statement='One of the 68 units in the pair files, the last, is on channel 127, which has no spike file, so 67 pairs cannot be recomputed. The spike files hold 95 sorted clusters, 90 with at least 500 spikes, where the paper has 117 and 107 in M1. The unit on channel 72 has 340 spikes, under the paper\'s minimum of 500.'),
dict(kind='identifier_missing',severity='minor',notebook=NB,output='sanity',statement='The pair files do not say which units a pair joins, nor which channel and sorted cluster each unit is. Both can be recovered. The distances place the 68 units on the probe when pairs are taken in the order (1,2), (1,3) and so on. Matching correlogram peaks then gives cluster 1 for the first unit of every channel and cluster 2 for the second.'),
dict(kind='metadata_error',severity='minor',notebook=NB,output='finding-stimulus',statement='The checkerboard files under Stimulus/STRF do not describe the paper\'s stimulus. They define pairs of 0.2 deg patches on a 16 by 16 grid (20480 pairs), where the paper used a 32 by 32 binary m-sequence of 0.22 deg patches. The color file holds 64 colors where the paper used 32. The data description also calls M1_distance.mat "tuning similarity for ocular dominance", though it holds the horizontal, vertical and Euclidean distances.'),
dict(kind='other',about='data',severity='minor',notebook=NB,output='finding-isi',statement='Ten of the 95 sorted clusters have more than 5% of interspike intervals under 2.5 ms (up to 12.9%), and 9 of them are among the analysed units. The paper says such clusters were rejected and sorted again until under 5%.'),
dict(kind='methods_unavailable',statement='The explained variance across cells could not be obtained as described. In M1, with the paper\'s procedure and the deposited variables, it is 6.2% for CP and -6.7% for CS, where the paper has 13.6 and 14.2%. Coefficients of the tunings are of the right order, and the AUC matches. Values across pairs (12.0 and 15.7%) are closer to the paper\'s. Question for the authors: how were the splits across cells drawn, and how was Eq. 6 averaged over them?'),
dict(kind='methods_unavailable',statement='The paper gives p-values "with cross-validation" (3.5.3) without defining them. Question for the authors: is the p-value that of the coefficient in the training fits, a test of the coefficient over splits, or a test of the explained variance? The first is assumed here. The readings give different outcomes for table1-cs-single-factor-variance, cv-distance-single-factor and vertical-diagonal-distance.'),
dict(kind='methods_unavailable',statement='The Figure 6 legend does not say whether correlation strength was log-transformed before it was correlated with distance. In M1 the log gives p = 0.17 and the untransformed strength p = 0.002. Question for the authors: which was used for the printed p = 0.02, and on all significant pairs or on the subsamples?'),
dict(kind='methods_unavailable',statement='The paper does not say how spikes were jittered (within fixed windows or around each spike, in one train or both), nor whether correlograms were smoothed. Question for the authors: how were CCG_peakH and rawCCHpeakheight computed from the spike times? Four jitter readings give 463 to 510 significant pairs among 67 units, and agree with SigPairs in 82 to 83% of pairs.'),
dict(kind='methods_unavailable',statement='The limits between contralateral, binocular and ipsilateral cells in Figure 8 are not given, and the deposited files hold OD similarity without the OD index. Question for the authors: what limits were used, and can the OD index of each unit be added to the data set?'),
dict(kind='paper_inconsistency',statement='The paper says that same-channel pairs and 101 double detections were not analysed (2.4.3, 2.2), yet its pair counts, 2278 and 1225, are all the pairs that 68 and 50 units can form. In Table 2 the five-factor model has a lower log-likelihood than the three-factor model nested in it, which maximum likelihood fits cannot give, and the printed p-values (0.14 and 0.17) are half of those of chi2(2) at 2.6 and 2.11.'),
]
lab={RE:'reproduced',PA:'partially reproduced',NO:'not reproduced'}
def flags(x): return (', rests on an assumption' if x['assumed'] else '')+(', changes with the seed' if x['seed'] else '')
assert set(T)|set(B)=={c['id'] for c in claims} and not set(T)&set(B)
json.dump({k:f"{lab[v['o']]} in M1{flags(v)}.** {v['res']}" for k,v in T.items()},open('results.json','w'))
short={}
import re
def tbl(blocked=True,out=True):
    s='| Claim | '+('Outcome (M1 only) |\n|---|---|\n' if out else 'Tested |\n|---|---|\n')
    for c in claims:
        k=c['id']
        if out: s+=f"| `{k}` | {(lab[T[k]['o']].capitalize()+flags(T[k])) if k in T else 'Blocked: data missing'} |\n"
        else: s+=f"| `{k}` | {'yes, in M1' if k in T else 'blocked, data missing'} |\n"
    return s
from collections import Counter
n=Counter(v['o'] for v in T.values()); print(n,len(B))
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
open('head.md','w').write(f'''# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)

**Paper.** Chu, Chien and Hung (2014), "Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).

**Data set.** [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNS does not version its data sets, so there is one published version to choose. The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below. The zip is opened in place over range requests.

**Claims.** `claims/chu-2014.yaml`, written from the publisher's article in press proof (4 February 2014) of the paper. The supplement (Figures S1 to S3) was not available.

**What can be tested.** The paper has two monkeys, M1 and M2, and a third for one control. The data set holds M1 only: pairwise tuning similarities, distances and correlogram measures of 2278 pairs, and the spikes of the spontaneous block. {len(T)} claims are tested in M1 and {len(B)} are blocked.

'''+tbl(out=False))
open('tail.md','w').write('## Summary\n\n'+tbl()+f'''
Of {len(claims)} claims, {n[RE]} are reproduced, {n[PA]} partially reproduced and {n[NO]} not reproduced, all in M1 only, and {len(B)} are blocked because the data are missing.

{FAIL}

**What holds.** In M1 the paper's main claim holds: distance adds nothing to the model once the tunings are in it. The decline of correlation probability with distance, the AUC of the model and its drop after shuffling also match the paper.

**What does not.** Explained variance across cells is far below the paper's, and negative for correlation strength. The claims that rest on differences in that measure fail with it. Vertical distance predicts correlation probability, which the paper says it does not.

**How the analysis differs from the paper's.** One monkey of two. Significance and strength are taken from the authors' files, with the jitter test recomputed from the spikes as a check. Unit identities, OD indices and unit positions are recovered from the pair files. Where the paper leaves a detail open, every reading is run, and an outcome that depends on the choice is marked as resting on an assumption.

**Blocked claims.**

'''+'\n'.join(f'- `{k}`: {v}' for k,v in B.items())+'\n\n**Found about the data set.**\n\n'+'\n'.join(f"- {f['statement']}" for f in F if f.get('severity'))+'\n')
open(R+'entries/chu-2014/README.md','w').write(f'''# Chu, Chien & Hung (2014) from CRCNS pvc-5

Tests the findings of [Chu et al. (2014)](https://doi.org/10.1016/j.visres.2014.01.008) that can be tested on
[CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5). The data set holds one of the paper's two monkeys, M1: pairwise
tuning similarities, distances and correlogram measures of 2278 pairs of V1 units, and the spikes of 15 minutes of
spontaneous activity. Every outcome below speaks for M1 alone.

{tbl()}
{FAIL}

Checks made on the data: the pair files fit one position on the probe for each of 68 units; the Euclidean distances
follow from the horizontal and vertical ones; spike times are sorted and span 922.6 s; the block shows no response locked
to the stimulus rates of the paper's other blocks, which is consistent with spontaneous activity; correlogram peaks match
each unit to a sorted cluster on its channel.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/chu-2014-01.yaml`](../../attempts/chu-2014-01.yaml).

- `{NB}`: the analysis. It takes about ten minutes, most of it the jitter test.
- `pvc5.py`: loading, unit positions and identities, correlograms, the jitter test, and the paper's models with their
  cross-validation. Other notebooks on this data set can import it.
''')
outs=[]
for c in claims:
    k=c['id']
    if k in T:
        v=T[k]; o=dict(claim=k,outcome=v['o'],notebook=NB,output='claim:'+k)
        if v['assumed']: o['assumed']=True
        if v['seed']: o['seed_sensitive']=True
        if v['m'] is not None:
            o['measured']=v['m']
            if any('M2' in e['quantity'] for e in c['expected']): v['dev'].append('The measured values are those of M1, in the order of the expected values, without those of M2.')
        o['notes']=(v['res']+' '+v['notes']).strip(); o['deviations']=v['dev']
    else: o=dict(claim=k,outcome='blocked',blocked_by='data_missing',notes=B[k]+' The paper names no other deposit than crcns.org.')
    outs.append(o)
rec=dict(schema_version=3,id='chu-2014-01',datasets=[dict(archive='crcns',id='pvc-5',version='unversioned',doi='10.6080/K0J1012K',relation='primary')],paper='doi:10.1016/j.visres.2014.01.008',date='2026-12-22',entry='chu-2014',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/50979896306')),outcomes=outs,findings=[{**{'kind':f['kind']},**f} for f in F])
class D(yaml.SafeDumper):
    def ignore_aliases(self,_): return True
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-22'","date: 2026-12-22")
open(R+'attempts/chu-2014-01.yaml','w').write(s)
E
python3 rec.py; cd - >/dev/null; grep -rn "pvc-5" targets/ papers/ 2>/dev/null | cut -c1-300 | head; grep -n -A12 '"pvc-5"' targets/crcns.json | head -30
```

```
Counter({'reproduced': 14, 'not_reproduced': 14, 'partially_reproduced': 12}) 14
targets/crcns.json:2756:   "id": "pvc-5",
targets/crcns.json:2758:   "url": "http://crcns.org/data-sets/vc/pvc-5",
papers/manifest.yaml:3970:  crcns-pvc-5:
papers/match/crcns-pvc-5.yaml:1:# Whether each paper CRCNS.org:pvc-5 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/crcns-pvc-5.yaml:5:  id: pvc-5
papers/datasets/chu-2014.yaml:8:  id: pvc-5
2756:   "id": "pvc-5",
2757-   "name": "Multi-electrode recordings of ongoing activity and responses to parametric stimuli in macaque V1.",
2758-   "url": "http://crcns.org/data-sets/vc/pvc-5",
2759-   "doi": "10.6080/K0J1012K",
2760-   "published_version": null,
2761-   "asset_count": 2,
2762-   "size_gb": 0.17,
2763-   "data_standards": [
2764-    "compressed archives"
2765-   ],
2766-   "species": [
2767-    "Rhesus monkey"
2768-   ],
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('**Assumption:** the end','I assume it is the end'); 
r("I assume it is the end that makes the majority contralateral, because","The end that makes the majority contralateral is assumed, because")
r("'**Assumption.** Whether","'Whether"); r("The log is adopted.","The log is adopted, as an assumption.")
r("**How a criterion for two monkeys is applied.** M2","How a criterion for two monkeys is applied: M2"); r("M2 is not deposited. Each criterion","M2 is not deposited, so each criterion")
r("**P-values with cross-validation (O4).** Reading","P-values with cross-validation (O4): reading")
r('md("## Problems in the files")','''md("## Problems in the files\\n\\nThe cells on heights use the units and spikes loaded above. The others load what they need.")
code(\'\'\'
z_ = pvc5.open_zip(); files = [n for n in z_.namelist() if not n.startswith("__MACOSX") and not n.endswith("/")]
print("files in the zip:", len(files)); print("pair files:", [n.split("/")[-1] for n in files if n.count("/") == 1])
print("files named for M2:", sum("M2" in n for n in files), "; recording blocks with spikes:", {n.split("times_")[1].split("_ch")[0] for n in files if "times_" in n}, "in", sum("times_" in n for n in files), "files")
print("stimulus files (parameters and code only):", [n.split("Stimulus/")[1] for n in files if "Stimulus/" in n])
\'\'\',\'finding-contents\')
code(\'\'\'
import io, scipy.io as sio
z_ = pvc5.open_zip(); get = lambda n: sio.loadmat(io.BytesIO(z_.read(pvc5.ROOT + "Stimulus/" + n)), squeeze_me=True, struct_as_record=False)["z"]
rc, col = get("STRF/BWRC04212009.mat"), get("Colors/ColorPatchparams.mat")
script = z_.read(pvc5.ROOT + "Stimulus/STRF/BWRCrun090421.m").decode("latin1")
print("STRF script:"); print("\\\\n".join("   " + l.strip() for l in script.splitlines() if l.startswith(("% stimuli were", "% second stimulus", "patchstim_size", "nPosition"))))
print("STRF parameters: pairs of patch positions", len(rc.numStims), "= 256 x 80; the paper: binary m-sequence, 32 by 32 grid of 0.22 deg")
print("color parameters: colors", int(col.numStims), "; the paper: 8 hues x 4 luminances = 32")
\'\'\',\'finding-stimulus\')
code(\'\'\'
bad = {u: round(float(100 * np.mean(np.diff(t) < 2.5)), 1) for u, t in sorted_units.items() if np.mean(np.diff(t) < 2.5) > .05}
print("clusters (channel, cluster) with over 5% of intervals under 2.5 ms:", bad); print(len(bad), "of", len(sorted_units), "; among the analysed units:", sum(tuple(int(q) for q in u) in bad for u in unit[:67]))
\'\'\',\'finding-isi\')''')
r('for k in ("b_cp", "b_cs", "p_cp", "p_cs")})','for k in ("b_cp", "b_cs", "p_cp", "p_cs")} | {k: np.c_[one[0][k], one[1][k]] for k in ("cp", "cs")})')
r('line.append(f"{f} {m.upper()} {np.median(b):+.2f} p {np.median(p):.2g}/{z_p(b):.2g}")','c = f"/{z_p(np.concatenate([x[m][:, k] for x in r])):.2g}" if name == "one factor" else ""; line.append(f"{f} {m.upper()} {np.median(b):+.2f} p {np.median(p):.2g}/{z_p(b):.2g}{c}")')
r('coefficient, p readings a/b: "','coefficient, p readings a/b{\'/c\' if name == \'one factor\' else \'\'}: "')
r('print(f"   tunings with each other {four[:3]},','print(f"   tunings with each other {np.array(four[:3])},')
open('build.py','w').write(s)
t=open('rec.py').read()
for w in ('Paper.','Data set.','Claims.','What can be tested.','What holds.','What does not.',"How the analysis differs from the paper's.",'Blocked claims.','Found about the data set.'):
    assert '**'+w+'**' in t,w; t=t.replace('**'+w+'**',{'What holds.':'What holds:','What does not.':'What does not:','Blocked claims.':'Blocked claims:','Found about the data set.':'Found about the data set:'}.get(w,w))
t=t.replace("What holds: In M1 the paper's main claim holds: distance adds nothing to the model once the tunings are in it.","What holds: in M1 the paper's main claim holds. Distance adds nothing to the model once the tunings are in it, by the paper's test, which has little power here, and by the fit to all pairs.")
t=t.replace("What does not: Explained","What does not: explained")
t=t.replace("'''From all pairs, CP:","'''Training fits on all 2278 pairs, CP:")
t=t.replace("The three readings of O4 agree. Over","All readings of O4 agree; the one on explained variance applies only to the single-factor models. Over")
open('rec.py','w').write(t)
E
python3 rec.py && python3 build.py && cd  && grep -nE "—|\brather\b" entries/chu-2014/*.ipynb entries/chu-2014/*.md entries/chu-2014/*.py attempts/chu-2014-01.yaml; python tools/entry.py check entries/chu-2014 | tail -15; grep -o '\*\*[^*]\{1,60\}' entries/chu-2014/reproduce_chu_2014.ipynb | grep -v "Result:" | head
cd $TMPDIR/w && grep -c "Result:" $OLDPWD/entries/chu-2014/reproduce_chu_2014.ipynb
```

```
Counter({'reproduced': 14, 'not_reproduced': 14, 'partially_reproduced': 12}) 14
40 tested; blocked: ['double-detections', 'figs1-temporal-cutoff', 'strf-sta-stc-counts', 'color-tuned-cells', 'fig4fg-hue-luminance-preference', 'figs2-evoked-vs-spontaneous', 'fig7-height-vs-significance', 'fig8-color-pairs', 'od-third-monkey', 'strf-sta-beats-energy', 'orientation-sf-alone', 'table3-consistent-across-monkeys', 'hue-luminance-only-combined', 'od-block-glm']
0 error(s)
**16)\n",
**31))\n",
** The pair files hold 68 units and 2278 pairs, as the paper g
** OD similarity has skewness -0.80, its mode is in the top bi
** With the figure's bins of 0.1, SF/phase/orientation and col
** The slope of the median similarity over the 8 distances is 
** Mean STRF similarity is 0.200, as in Table 3. Mean SF/phase
** The three tunings are positively correlated with each other
** With contralateral as the side of the majority, the median 
** Contra-binocular pairs give more significant pairs than bin
40
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cp $TMPDIR/w/out.txt $TMPDIR/w/out1.txt; python tools/entry.py all entries/chu-2014 2>&1 | tail -4; python3 $TMPDIR/w/show.py executed/chu-2014/reproduce_chu_2014.ipynb > $TMPDIR/w/out.txt; diff $TMPDIR/w/out1.txt $TMPDIR/w/out.txt; date -u
```

```
Installed kernelspec registry-chu-2014 in executed/chu-2014/.venv/share/jupyter/kernels/registry-chu-2014
0 error(s)
pass  reproduce_chu_2014.ipynb  (570 s)
32a33,49
> ##### ['finding-contents']
> files in the zip: 60
> pair files: ['M1_CCG.mat', 'M1_Colorsimi.mat', 'M1_distance.mat', 'M1_ODsimi.mat', 'M1_SF_phase_Ori_simi.mat', 'M1_STRFsimi.mat']
> files named for M2: 0 ; recording blocks with spikes: {'090425blk10'} in 46 files
> stimulus files (parameters and code only): ['Colors/ColorPatchparams.mat', 'Colors/colorpatchRun.m', 'OD/ODparams.mat', 'OD/ODrun.m', 'SF_phase_Ori/GenSFgrating.m', 'SF_phase_Ori/SFgrating_GRAYparams.mat', 'STRF/BWRC04212009.mat', 'STRF/BWRCrun090421.m']
> ##### ['finding-stimulus']
> STRF script:
>    % stimuli were 0.2 deg patches presented on the 16x16 grid around the
>    % second stimulus patch will be in a 9 x 9 window around the first patch
>    patchstim_size = 0.2; % deg
>    nPosition = 16; %16 x 16 window
>    nPosition2 = 9; % 9 x 9 window
> STRF parameters: pairs of patch positions 20480 = 256 x 80; the paper: binary m-sequence, 32 by 32 grid of 0.22 deg
> color parameters: colors 64 ; the paper: 8 hues x 4 luminances = 32
> ##### ['finding-isi']
> clusters (channel, cluster) with over 5% of intervals under 2.5 ms: {(114, 1): 6.1, (116, 2): 9.0, (122, 1): 8.9, (66, 2): 5.8, (76, 1): 5.2, (76, 2): 9.0, (82, 1): 10.2, (90, 1): 12.9, (93, 1): 12.6, (98, 1): 11.8}
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/chu-2014 | tail -5; python tools/entry.py check entries/chu-2014 | tail -2; ls -R executed/chu-2014/handover | head -20; git status --short; rm -rf entries/chu-2014/__pycache__; ls entries/chu-2014; grep -c "Result:" executed/chu-2014/handover/*.ipynb; sed -n 1,75p entries/chu-2014/README.md
python3 - <<'E'
import nbformat,base64,os
nb=nbformat.read('executed/chu-2014/reproduce_chu_2014.ipynb',4);n=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+f'/w/f{n}.png','wb').write(base64.b64decode(o['data']['image/png'])); n+=1
print(n)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f1.png"
}
```

```
wrote executed/chu-2014/handover
0 error(s)
executed/chu-2014/handover:
chu-2014.yaml
pvc5.py
reproduce_chu_2014.ipynb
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
?? attempts/chu-2014-01.yaml
?? entries/chu-2014/
?? scripts
README.md
[... 82 more lines not kept]
```

Result: no output.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (one message) asked me to act as **author** of a reproduction attempt in the reproduction registry (repo cwd ` branch `attempt/chu-2014`), following `docs/protocol.md` (pilot-20) exactly: steps 1 to 5 of the Author section, then `python tools/entry.py handover entries/<name>` (step 6). Target: Chu, Chien & Hung 2014 (doi:10.1016/j.visres.2014.01.008) on CRCNS:pvc-5, claims in `claims/chu-2014.yaml`.

Explicit constraints (keep applying):
- Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 as format example).
- Do not change a claim's statement, expected values or criterion. Method details lacking are taken from the paper, citing the passage; open ones follow step 1.6. Ask a reader only if the claims file misreads the paper.
- Stream from the public bucket `https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/`; do not download to disk.
- Do not verify own work. **Do not commit or push** (the workflow commits).
- Provenance: kind agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner GitHub Actions, url `https://github.com/encorescience/encore-registry/actions/runs/50979896306`; date 2026-12-22.
- Prose: plain, no em dashes, never the word "rather", no bold except the "**Result: ...**" openers; YAML plain scalars must not contain ": ".
- Run every command in the foreground and wait; time long commands on a subset first.
- Run started 05:20 UTC, stopped 10:20 UTC; stop analysing at 09:35 UTC. Clock was 06:09 UTC at the last check.
- **Final message = concise report** with: (1) outcome per claim in a table; (2) what was found about the dataset, the assumptions and questions for the paper's authors, questions asked of a reader if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, each with what I did; (4) runtime and anything that failed.

System-side notes: use they/them for people; keep commands sandboxed, use `$TMPDIR` (/tmp/claude-1001); don't send user/project details to outside services. Repeated system guidance: make slow commands finish sooner without skipping checks or overloading the machine.

## 2. Key Technical Concepts
Cross-correlogram (CCH) with 1 ms bins and jitter test (2020 jitters, 50 ms); logistic GLM for correlation probability (CP) and log-linear GLM for strength (CS); cell and pair cross-validation; Efron pseudo R2 (EV); AUC; Hosmer-Lemeshow; LR test; O1 to O6 open details of the claims file; seeds = crc32("chu-2014/<claim>") + 0/1000/2000/3000/4000; numba, fsspec+zipfile, scipy.

## 3. Files and Code Sections
Created by me (nothing pre-existing was modified):
- `entries/chu-2014/pvc5.py`: helper (loading, geometry, match_units, cch, jitter_test, logit/linear, Pairs, cross_validate, p_readings, shuffled, etc.).
- `entries/chu-2014/reproduce_chu_2014.ipynb`: generated, no outputs; 40 `claim:<id>` cells each followed by a "**Result: ..." cell, `sanity`, and finding cells `finding-contents, -stimulus, -isi, -tag, -zero-heights, -missing-channel, -values-differ, -heights`.
- `entries/chu-2014/entry.yaml` (runtime_minutes 10, related `crcns:pvc-5/unversioned`), `requirements.in`, `requirements.lock.txt`, `README.md`.
- `attempts/chu-2014-01.yaml`: record, 54 outcomes, 15 findings (9 about data, 6 about paper).
- Generators in `$TMPDIR/w` (scratch, outside repo): `rec.py` (single source of outcomes, notes, deviations, findings; writes results.json, head.md, tail.md, README, attempt YAML), `build.py` (builds the notebook from those), `show.py` (prints executed outputs), `out.txt` (latest outputs), `out1.txt` (first run). To change text: edit `rec.py`, run `python3 rec.py && python3 build.py` from `$TMPDIR/w`, then `python tools/entry.py all entries/chu-2014` (any edit to the entry makes the run real, about 9.5 min).
- `executed/chu-2014/`: executed copy, stamp, .venv (tool output, git-ignored).

## 4. Errors and fixes
- First jitter implementation was slow (about 23 s for 253 pairs): rewritten to 1 ms binned rasters, shared reference unit, xorshift generator (10 s for 253 pairs; full test about 6 min).
- First unit matching allowed cluster 0 and shared clusters: replaced by clusters >= 1, distinct per channel, 5 ms smoothing; result is then clean (cluster 1 for each channel's first unit, cluster 2 for each second).
- Bold text outside the Result openers removed; c reading of O4 added to `distance-equal-sampling`.
- System notices said commands were slow; no user correction was given.

## 5. Problem Solving
Dataset facts: only monkey M1; one block (090425blk10, 922.6 s, spontaneous); 46 spike files; 68 units on 47 channels, channel 127 has no spike file; 95 clusters, 90 with at least 500 spikes; SigPairs 441 (paper 404); Tag inverted/undocumented (82 zeros = 21 same-channel + 61 others); 39 pairs have placeholder zero heights; SF/phase/ori similarity mean 0.282 (Table 3: 0.17); deposited corrected heights about 4x smaller than recomputed, consistent with about 15 ms smoothing; checkerboard parameter files describe another stimulus; 10 of 95 clusters over 5% ISI < 2.5 ms (9 analysed); units not identified in pair files.

Rule adopted: each criterion is applied to its M1 part; M2's absence is a deviation, not a "partial".

**Outcomes** (A = rests on assumption, S = seed-sensitive): 14 reproduced, 12 partial, 14 not reproduced, 14 blocked (all data_missing).
- Reproduced: fig1f-od-similarity-skew, fig2g-3g-4h-unimodal-similarities, fig5-similarity-declines-with-distance, fig1de-od-depth (A), firing-rates (10.30), fig7-significant-fraction (441), fig6jk-cp-declines (R -0.969), fig9bd-auc-above-chance (0.698/0.712), fig9bd-auc-above-shuffled (0.543/0.539), pair-cv-slightly-better (+2.4%), color-strongest-predictor, cv-distance-single-factor (A), fig11ef-distance-adds-nothing (S), distance-equal-sampling.
- Partial: sample-units-pairs, table3-similarity-scores, fig10ab-factor-correlations, fig8-od-pair-types (A), fig8-layer4-od (A), fig8-depth (A), table1-od-non-significant, table1-cs-single-factor-variance (A), table1-best-predictors (S), fig11ad-order-of-factors (S), model-selection-three-factors, table2-likelihood-ratio.
- Not reproduced: fig6hi-raw-peak-declines (r -0.058, p 0.22), fig6lm-cs-weak-decline (A; log p 0.17, untransformed p 0.002), fig9ac-cp-explained-variance (6.2 vs 13.6%), cs-explained-variance (-6.7 vs 14.2%), cp-goodness-of-fit (p 0.0001), cs-shuffled-near-chance, table1-cp-single-factor-variance, table1-single-factor-betas, table1-combined-betas, fig11ef-tunings-add (S), fig10cd-reduced-additivity, vertical-diagonal-distance (A), table3-reduced-model-variance (8.7/-3.3%), table3-reduced-betas (A, S).
- Blocked: double-detections, figs1-temporal-cutoff, strf-sta-stc-counts, color-tuned-cells, fig4fg-hue-luminance-preference, figs2-evoked-vs-spontaneous, fig7-height-vs-significance, fig8-color-pairs, od-third-monkey, strf-sta-beats-energy, orientation-sf-alone, table3-consistent-across-monkeys, hue-luminance-only-combined, od-block-glm.

Questions for the paper's authors: how splits/EV across cells were computed; what "p with cross-validation" is (O4; assumed median training-fit p); whether strengths were logged for Fig 6L/M (log assumed; disclose that I had seen both p-values before choosing, and that the untransformed subsample p of 0.019 matches the paper's 0.02); jitter variant and smoothing behind CCG_peakH; OD class limits and per-unit OD index (sign assumed contralateral majority). Paper inconsistencies: pair counts vs exclusions, Table 2 likelihoods and halved p-values. Questions to a reader: none; no `questions/chu-2014.yaml` was written.

Protocol points to report: (1) no rule for a criterion on two animals when one is missing (applied to M1 part); (2) `measured` must be one per expected value in order, but M2 values cannot exist and nulls are not allowed (listed M1 values only, with a deviation); (3) claims of absence vs criteria without a partial rule (table2, fig8-od-pair-types: partial when one of two parts holds); (4) absence tests where the difference goes significantly the other way (fig11ef-distance, marked seed_sensitive); (5) thresholds stated over both monkeys ("nine of twelve", "two of four") had to be scaled; (6) unclear whether deposited derived values or values recomputed from the raw data decide (deposited used, recomputed shown); (7) no guidance for recovering hidden variables (OD index up to sign), done as a stated assumption; (8) finding cells "load only what they need" conflicts with findings needing matched units (two cells reuse loaded objects, stated in the notebook); (9) "never choose silently"/best-supported choice when two readings are equally supported gives no tie-break (Fig 6L); (10) `docs/archives/crcns.md` says "for now it holds one data set"/unversioned handling fine, DOI 10.6080/K0J1012K taken from targets/crcns.json.

## 6. All user messages
- The single task message described in section 1 (author run instructions, target, rules, provenance, prose rules, final report format, foreground rule, time limits). No later user messages apart from automated system reminders and this summary request.

## 7. Pending Tasks
- Run `python tools/entry.py handover entries/chu-2014`.
- Final report.

## 8. Current Work
Checks run and results:
- `python tools/entry.py lock entries/chu-2014`: succeeded (Python 3.13, with hashes).
- First `run`: pass, 567 s.
- `check`: 0 errors (after writing record, README, notebook).
- Grep for em dashes and "rather" in the entry and the record: no hits. Grep for bold: the first 10 lines, all that was displayed, were two Python power operators and Result openers.
- `python tools/entry.py all entries/chu-2014` on the current files: 0 errors, notebook pass in 570 s (06:09 UTC). Diff against the first run: numbers identical except formatting, the three new finding cells, and the added c readings (all p > 0.35), which support the text "All readings of O4 agree" in distance-equal-sampling.
- I compared most Result/notes numbers with the first run's outputs by eye while writing; not a mechanical check.
- `handover` not yet run. `tests/` not run.

## 9. Optional Next Step
Run the handover, per the request: "then run `python tools/entry.py handover entries/<name>` (step 6)", check with `git status` that only the entry and attempt files are new, then give the final report "(1) the outcome per claim in a table; (2) what was found about the dataset; ... (3) every point where the protocol was unclear ... (4) the runtime and anything that failed. Be concise."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/162b0086-ed8b-494d-a947-e2de0c60a290.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The handover is written and the check shows 0 errors. I'm doing one last look at the untracked names in the repo root and the formatting rules before I report.

**Agent calls Bash**

```bash
date -u; ls -ld scripts .idea .vscode .mcp.json; ls -A scripts | head; git status --short --ignored | head -30
python3 - <<'E'
import json,re
nb=json.load(open('entries/chu-2014/reproduce_chu_2014.ipynb'))
b=[];r=0
for c in nb['cells']:
    if c['cell_type']!='markdown': continue
    s=''.join(c['source'])
    r+=s.startswith('**Result:')
    b+=[x for x in re.findall(r'\*\*[^*]+\*\*',s) if not x.startswith('**Result:')]
print('result openers',r,'other bold',b)
for f in ['entries/chu-2014/README.md','attempts/chu-2014-01.yaml','entries/chu-2014/entry.yaml','entries/chu-2014/reproduce_chu_2014.ipynb','entries/chu-2014/pvc5.py']:
    t=open(f).read(); print(f,'emdash',t.count('\u2014')+t.count('\\u2014'),'word',len(re.findall(r'\brather\b',t,re.I)))
E
grep -c '\*\*' attempts/chu-2014-01.yaml entries/chu-2014/README.md
python tools/entry.py check entries/chu-2014 | tail -2
```

```
Tue Dec 22 06:10:14 UTC 2026
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 05:19 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 05:19 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 05:19 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 05:19 scripts
scripts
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
?? attempts/chu-2014-01.yaml
?? entries/chu-2014/
?? scripts
!! .env
[... 25 more lines not kept]
```

**Agent**

# Attempt on Chu, Chien & Hung 2014 (CRCNS pvc-5)

The attempt is complete through step 6. The last full `all` run passed with 0 errors, the handover is written, and a final `check` also gives 0 errors. Nothing is committed.

The deposit holds only monkey M1, so every outcome speaks for M1 alone.

## 1. Outcomes

The 54 claims split into 14 reproduced, 12 partial, 14 not reproduced and 14 blocked. (A) means the outcome rests on an assumption, (S) that it changes with the seed.

| Outcome | Claims |
|---|---|
| Reproduced (14) | `fig1de-od-depth` (A), `fig1f-od-similarity-skew`, `fig2g-3g-4h-unimodal-similarities`, `fig5-similarity-declines-with-distance`, `firing-rates`, `fig7-significant-fraction`, `fig6jk-cp-declines`, `fig9bd-auc-above-chance`, `fig9bd-auc-above-shuffled`, `pair-cv-slightly-better`, `color-strongest-predictor`, `cv-distance-single-factor` (A), `fig11ef-distance-adds-nothing` (S), `distance-equal-sampling` |
| Partial (12) | `sample-units-pairs`, `table3-similarity-scores`, `fig10ab-factor-correlations`, `fig8-od-pair-types` (A), `fig8-layer4-od` (A), `fig8-depth` (A), `table1-od-non-significant`, `table1-cs-single-factor-variance` (A), `table1-best-predictors` (S), `fig11ad-order-of-factors` (S), `model-selection-three-factors`, `table2-likelihood-ratio` |
| Not reproduced (14) | `fig6hi-raw-peak-declines`, `fig6lm-cs-weak-decline` (A), `fig9ac-cp-explained-variance`, `cs-explained-variance`, `cp-goodness-of-fit`, `cs-shuffled-near-chance`, `table1-cp-single-factor-variance`, `table1-single-factor-betas`, `table1-combined-betas`, `fig11ef-tunings-add` (S), `fig10cd-reduced-additivity`, `vertical-diagonal-distance` (A), `table3-reduced-model-variance`, `table3-reduced-betas` (A, S) |
| Blocked, data missing (14) | `double-detections`, `figs1-temporal-cutoff`, `strf-sta-stc-counts`, `color-tuned-cells`, `fig4fg-hue-luminance-preference`, `figs2-evoked-vs-spontaneous`, `fig7-height-vs-significance`, `fig8-color-pairs`, `od-third-monkey`, `strf-sta-beats-energy`, `orientation-sf-alone`, `table3-consistent-across-monkeys`, `hue-luminance-only-combined`, `od-block-glm` |

- **What holds:** correlation probability falls with distance (r = -0.97). The cross-validated model ranks pairs above chance and above shuffled data (AUC 0.698 and 0.712).
- **What does not hold:** cross-validated explained variance is 6.2% for probability (paper 13.6%) and -6.7% for strength (paper 14.2%).

## 2. Data, assumptions and questions

**Dataset**
- It has one 922.6 s block of spontaneous activity, with 46 spike files for 47 channels that carry units. Channel 127 has no spike file.
- The pair files cover 68 units and 2278 pairs but do not identify the units. I recovered them by matching correlogram peaks to sorted clusters.
- 441 pairs are marked significant (paper: 404).
- The `Tag` field is undocumented and looks inverted.
- 39 pairs have placeholder zero heights.
- Mean SF/phase/orientation similarity is 0.282 (Table 3: 0.17).
- Deposited corrected peak heights are about 4 times smaller than those I recomputed. Smoothing of about 15 ms would explain this.
- The checkerboard parameter files describe a different stimulus.
- 10 of 95 clusters have over 5% of intervals below 2.5 ms.

**Main assumptions**
- Correlation strengths were logged for Fig 6L/M. I had seen both results before choosing: p = 0.17 logged and 0.002 untransformed. The untransformed subsample gives p = 0.019, close to the paper's 0.02, so this outcome depends on the choice.
- "p with cross-validation" means the median p over training fits.
- The ocular dominance (OD) index was recovered from pair similarities only up to sign. I set the sign by assuming a contralateral majority.

**Questions for the paper's authors**
1. How were the cell cross-validation splits made, and how was explained variance computed from them?
2. What is "p with cross-validation"?
3. Were strengths logged in Fig 6L/M?
4. Which jitter variant and smoothing produced `CCG_peakH`?
5. What were the OD class limits, and can the per-unit OD indices be shared?
6. How do the pair counts fit the stated exclusions, and how were the Table 2 likelihoods and p-values computed? The p-values look halved.

I asked no reader any questions.

## 3. Protocol points

1. **Missing animal:** there is no rule for a two-monkey criterion when one monkey is absent. I applied the M1 part and recorded a deviation.
2. **`measured` values:** one is required per expected value, but M2 values cannot exist and nulls are not allowed. I listed M1 values only and recorded a deviation.
3. **Two-part criteria without a partial rule:** I used "partial" when one part held (`table2-likelihood-ratio`, `fig8-od-pair-types`).
4. **Claims that a factor adds nothing:** it is unclear how to score a significant change in the opposite direction. I scored `fig11ef-distance-adds-nothing` as reproduced and marked it seed-sensitive.
5. **Thresholds counted over both monkeys** (such as "nine of twelve"): I scaled them to M1.
6. **Deposited or recomputed values:** the protocol does not say which decides. I used the deposited ones and showed the recomputed ones.
7. **Recovering hidden variables:** there is no guidance. I did it for the OD index as a stated assumption.
8. **Finding cells "load only what they need":** this conflicts with findings that need the matched units. Two cells reuse loaded objects, and the notebook says so.
9. **Equally supported readings:** there is no tie-break. For Fig 6L/M I chose one and disclosed both.
10. **Dataset DOI:** I took it from `targets/crcns.json`.

## 4. Runtime and failures

- The notebook runs in about 9.5 minutes, mostly the jitter test. The run took about 50 minutes, from 05:20 to 06:10 UTC.
- My first jitter code was too slow and my first unit matching allowed invalid clusters. I replaced both before the final run.
- I compared the numbers in the text with the outputs by eye, not mechanically. I did not run the repository's `tests/`.
- **For the commit step:** the only files to stage are `entries/chu-2014/` and `attempts/chu-2014-01.yaml`. Inside my sandbox `git status` also lists placeholders such as `.bashrc`, `.mcp.json` and `scripts`; these should not be committed.

## End of run

47 turns, 40 minutes, $6.78 at API prices, result: success.
