# beest-2019 · author · run 50872155161

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives
```

```
<persisted-output>
Output too large (76.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0a8a702b-9cef-4137-af44-a52357fbc87f/tool-results/br6ntnb2k.txt

Preview (first 2KB):
Mon Dec 21 18:59:05 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0a8a702b-9cef-4137-af44-a52357fbc87f/tool-results/br6ntnb2k.txt"
}
```

```
1	Mon Dec 21 18:59:05 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1059 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/beest-2019.yaml; ls paper; cat docs/archives/ebrains.md; ls entries/fouke-2025; cat papers/datasets/beest-2019.yaml
```

```
<persisted-output>
Output too large (56.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0a8a702b-9cef-4137-af44-a52357fbc87f/tool-results/bpsotc7yh.txt

Preview (first 2KB):
# Claims for van Beest, Mukherjee, Kirchberger et al. on EBRAINS dataset VKV1-X9C.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-21, protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: paper/10.2139-ssrn.3441090.txt. The registry names the SSRN preprint
# (doi:10.2139/ssrn.3441090, "A Fovea-Like Representation of Space in Mouse Visual Cortex"),
# but the text supplied is its version of record, "Mouse visual cortex contains a region of
# enhanced spatial resolution", Nature Communications 12, 4029 (2021),
# doi:10.1038/s41467-021-24311-5: main text, Methods, Supplementary Information
# (Supplementary Figs. 1 to 8), the peer review file and the reporting summary. All claims are
# read from the version of record. The PDF could not be rendered in this run, so figure
# values are taken from the text layer of the PDF where it prints them.
#
# Code read: https://github.com/fattsmellf/Focea-pRF-Fits at commit
# af76819185656949417ef93cb73537abbe8f41c3 (README.md and pRF_examplecode.m). It fits the
# wide-field pRF model to one example session: every other pixel of the 800 x 800 image (a
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0a8a702b-9cef-4137-af44-a52357fbc87f/tool-results/bpsotc7yh.txt"
}
```

```
1	# Claims for van Beest, Mukherjee, Kirchberger et al. on EBRAINS dataset VKV1-X9C.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
3	# 2026-12-21, protocol as stated in docs/protocol.md (version pilot-20).
4	#
5	# Text read: paper/10.2139-ssrn.3441090.txt. The registry names the SSRN preprint
6	# (doi:10.2139/ssrn.3441090, "A Fovea-Like Representation of Space in Mouse Visual Cortex"),
7	# but the text supplied is its version of record, "Mouse visual cortex contains a region of
8	# enhanced spatial resolution", Nature Communications 12, 4029 (2021),
9	# doi:10.1038/s41467-021-24311-5: main text, Methods, Supplementary Information
10	# (Supplementary Figs. 1 to 8), the peer review file and the reporting summary. All claims are
11	# read from the version of record. The PDF could not be rendered in this run, so figure
12	# values are taken from the text layer of the PDF where it prints them.
13	#
14	# Code read: https://github.com/fattsmellf/Focea-pRF-Fits at commit
15	# af76819185656949417ef93cb73537abbe8f41c3 (README.md and pRF_examplecode.m). It fits the
16	# wide-field pRF model to one example session: every other pixel of the 800 x 800 image (a
17	# 400 x 400 map), a regression without constant for each Gaussian (lscov), Gaussians whose
18	# gain beta is negative set to infinite error, the Gaussian of least squared error kept,
19	# FWHM = 2 sqrt(2 ln 2) sigma, and fit quality as Pearson's r between the prediction and the
20	# 31 evoked responses. The Code Availability statement says the rest of the analysis code is
[... 906 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553?limit=500" -o list.json; python -c "
import json;d=json.load(open('list.json'));print(d.keys());
o=d['objects'];print(len(o))
for x in o: print(x.get('bytes'),x['name'])
"; grep -n -i -A30 'vkv1' targets/ebrains.json | head -80
```

Result: the fetched text is not kept.

**Agent**

The dataset has one version (v1), 20 files: code, wide-field stats, example WF data, cell data, neuropil data, higher-areas, ephys. No behaviour or eye-tracking data. Reading the deposited code next.

**Agent calls Bash**

```bash
cd $TMPDIR; B="https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553"; for f in FoceaPaper_Figure1_Createfigure.m FoceaPaper_Figure2_Createfigure.m FoceaPaper_Figure3_Createfigure.m; do echo "=== $f"; curl -sL "$B/Code/$f"; done
```

```
=== FoceaPaper_Figure1_Createfigure.m
function FoceaPaper_Figure1_Createfigure

load('FoceaPaper_WideFieldStats')

%Loads the structure M with the following fields:
% Session: session ID where available
% MouseName
% Date
% smfact: smoothing factor applied to data
%   Hemi (1x2) contains data from each hemisphere
%       A: pRF size binned by azimuth
%       As: Standard deviation of estimate
%       JA: Cortical Magnification (jacobian) binned by azimuth
%       JAs: Standard deviation
%       awx: azimuth centers of each bin
%       aN: number of pRFs contributing to each bin
%       E: pRF size binned by elevation
%       Es: standard deviation
%       JE: Cortical Magnification binned by elevation
[... 571 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B="https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553"; for f in FoceaPaper_Figure4_Createfigure.m FoceaPaper_Figure5_Createfigure.m FoceaPaper_Figure6_Createfigure.m resslidefit.m overlay_maponctx.m errorscatter.m; do echo "=== $f"; curl -sL "$B/Code/$f"; done
```

```
=== FoceaPaper_Figure4_Createfigure.m
clear all
load Focea_cellData

%COnatins structure 'Mouse' with the following fields:
%name: name of Mouse
%Date: date of session
%sbx: the mean image from teh session (stitched together)
%Map: a structure with three fields
    %Azi: Azimuth map
    %Ele: Elevation map
    %Prf: RF size map
%Azi: azimuth values for each cell
%Ele: Elevation values for each cell
%x: x-coordinate pf cell
%y: y-coordinate of cell
%RFsz: RF sz of each cell
%nx = co-ordinate of cell along azimuth encoding drection
%ny = co-ordinate of cell along elevation encoding direction

[... 743 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import fsspec,scipy,h5py,numpy;print(scipy.__version__,h5py.__version__)"; B="https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553"; curl -sL "$B/Code/pRF_examplecode.m" | head -150; curl -sL "$B/EBRAINS-DataDescriptor_Population%20and%20single%20cell%20receptive%20field%20maps%20from%20mouse%20visual%20cortex.pdf" | python -c "
import sys,io
try:
  import pypdf
  r=pypdf.PdfReader(io.BytesIO(sys.stdin.buffer.read()))
  print('\n'.join(p.extract_text() for p in r.pages))
except Exception as e: print('ERR',e)
"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,scipy,h5py,numpy;print(scipy.__version__,h5py.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fsspec'
%This example code will load one session from a bilaterally imaged
%clear-skull mouse. The evoked response (DeltaF/F) has been calculated for
%the 800x800 pixel image.

%This mouse was tested with 31 bar stimuli, the predicted responses to the
%31 stimuli from the set of Gaussians used in the paper is loaded from the
%file PredResp_WF31.

%The pRF model is then fit to the data using linear regression, this takes
%some time (~30 mins) due to the large number of Gaussians we take a number of steps to improve processing speed;
%i)     We only fit every other pixek
%ii)    The regression model is fit for all pixels simultaneously using lscov
%iii)   The data is split into 12 slices and processed in parallel on a multi-core machine.
%iv)    Only the minimum value of SS is stored and updated

[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q fsspec aiohttp requests scipy h5py numpy pandas statsmodels pypdf matplotlib 2>&1 | tail -2; python -c "import fsspec,scipy;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > insp.py <<'EOF'
import fsspec, io, scipy.io as sio, numpy as np, h5py, sys, time
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553/"
def load(name):
    t=time.time()
    with fsspec.open(B+name,"rb") as f: b=f.read()
    print(name, len(b), "bytes", round(time.time()-t,1),"s", b[:120])
    return b
def desc(x, pre="", depth=0):
    if depth>4: return
    if isinstance(x, np.ndarray) and x.dtype.names:
        print(pre, "struct", x.shape, x.dtype.names)
        for n in x.dtype.names:
            el = x.flat[0][n] if x.size else None
            desc(el, pre+"."+n+"[0]", depth+1)
    elif isinstance(x, np.ndarray):
        if x.dtype==object:
            print(pre, "cell", x.shape)
            if x.size: desc(x.flat[0], pre+"{0}", depth+1)
        else:
            s = f"{np.nanmin(x):.4g}..{np.nanmax(x):.4g}" if x.size and x.dtype.kind in 'fiub' else (str(x)[:60])
            print(pre, x.dtype, x.shape, s)
    else: print(pre, type(x), str(x)[:80])
for name in sys.argv[1:]:
    b=load(name)
    try:
        d=sio.loadmat(io.BytesIO(b))
        for k,v in d.items():
            if k.startswith("__"): continue
            desc(v,k)
    except NotImplementedError:
        f=h5py.File(io.BytesIO(b),"r"); f.visit(lambda n: print(n, getattr(f[n],'shape',''), getattr(f[n],'dtype','')))
EOF
python insp.py FoceaPaper_WideFieldStats.mat Focea_HigherAreas.mat RF_analysis_everything.mat
```

```
FoceaPaper_WideFieldStats.mat 51885 bytes 3.0 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Thu Mar 11 17:38:47 2021                                        \x00\x00\x00\x00'
M struct (1, 11) ('Session', 'MouseName', 'Date', 'smfact', 'Hemi')
M.Session[0] <U1 (0,) []
M.MouseName[0] <U7 (1,) ['Vincent']
M.Date[0] <U1 (0,) []
M.smfact[0] uint8 (1, 1) 3..3
M.Hemi[0] struct (1, 2) ('A', 'As', 'JA', 'JAs', 'awx', 'aN', 'E', 'Es', 'JE', 'JEs', 'ewx', 'eN', 'J', 'Js', 'jwx', 'jN')
M.Hemi[0].A[0] float64 (1, 17) 56.33..107
M.Hemi[0].As[0] float64 (1, 17) 0..6.333
M.Hemi[0].JA[0] float64 (1, 17) 0.0006611..0.002148
M.Hemi[0].JAs[0] float64 (1, 17) 0..0.00074
M.Hemi[0].awx[0] uint8 (1, 17) 5..85
M.Hemi[0].aN[0] uint16 (1, 17) 0..1020
M.Hemi[0].E[0] float64 (1, 17) 67.51..94.55
M.Hemi[0].Es[0] float64 (1, 17) 4.939..14.57
M.Hemi[0].JE[0] float64 (1, 17) 0.0006203..0.001678
M.Hemi[0].JEs[0] float64 (1, 17) 0.0005295..0.000777
M.Hemi[0].ewx[0] int16 (1, 17) -25..55
M.Hemi[0].eN[0] uint16 (1, 17) 0..1020
M.Hemi[0].J[0] float64 (1, 19) 0.0007126..0.002297
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python insp.py Focea_PredictedResponses.mat Focea_cellData.mat 2>&1 | head -80; date -u
```

```
Focea_PredictedResponses.mat 26153594 bytes 4.7 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Wed Feb 17 11:03:29 2021                                        \x00\x00\x00\x00'
TC float64 (31, 112744) 0..0.8397
gdets float64 (112744, 3) -73.94..74.59
Focea_cellData.mat 56212430 bytes 5.5 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Feb 12 14:10:10 2021                                        \x00\x00\x00\x00'
Mouse struct (1, 3) ('name', 'date', 'caimandir', 'blocks', 'sbx', 'Map', 'Azi', 'Ele', 'x', 'y', 'RFsz', 'nx', 'ny')
Mouse.name[0] <U4 (1,) ['Flin']
Mouse.date[0] <U8 (1,) ['20180919']
Mouse.caimandir[0] <U42 (1,) ['E:\\Sreedeep\\Figure Ground\\PRFProject\\Flin\\']
Mouse.blocks[0] uint8 (1, 8) 1..8
Mouse.sbx[0] float64 (1920, 3056) 0..64
Mouse.Map[0] struct (1, 1) ('Azi', 'Ele', 'Prf')
Mouse.Map[0].Azi[0] float64 (1920, 3056) -65.78..27.69
Mouse.Map[0].Ele[0] float64 (1920, 3056) -29.85..25.81
Mouse.Map[0].Prf[0] float64 (1920, 3056) 10.19..38.54
Mouse.Azi[0] float64 (1, 357) -65.78..27.69
Mouse.Ele[0] float64 (1, 357) -29.85..25.81
Mouse.x[0] float64 (357, 1) -130.9..1720
Mouse.y[0] float64 (357, 1) -1122..11.44
Mouse.RFsz[0] float64 (1, 357) 4.329..16.37
Mouse.nx[0] float64 (357, 1) -0.9793..0.6734
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python insp.py Focea_ExampleWFData.mat Focea_neuropilData.mat 2>&1 | head -60; python -c "import resource;print(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)"
```

```
Focea_ExampleWFData.mat 156833608 bytes 9.8 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Wed Feb 17 10:59:09 2021                                        \x00\x00\x00\x00'
evoked float64 (800, 800, 32) -2.36..3.806
Focea_neuropilData.mat 161676177 bytes 11.0 s b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Fri Feb 12 15:12:09 2021                                        \x00\x00\x00\x00'
Mouse struct (1, 3) ('name', 'date', 'caimandir', 'blocks', 'Azi', 'Ele', 'Prf', 'MeanImage')
Mouse.name[0] <U4 (1,) ['Flin']
Mouse.date[0] <U8 (1,) ['20180919']
Mouse.caimandir[0] <U28 (1,) ['E:\\Sreedeep\\PRFProject\\Flin\\']
Mouse.blocks[0] uint8 (1, 8) 1..8
Mouse.Azi[0] float64 (1920, 3056) -68.5..29.52
Mouse.Ele[0] float64 (1920, 3056) -29.8..18.64
Mouse.Prf[0] float64 (1920, 3056) 14.32..46.34
Mouse.MeanImage[0] float64 (1920, 3056) 0..0.5
V1 struct (1, 3) ('x', 'y')
V1.x[0] float64 (1, 36) 616.9..2216
V1.y[0] float64 (1, 36) 245.1..1424
0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q mat-io 2>&1|tail -2; python - <<'EOF'
import fsspec, io
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553/"
b=fsspec.open(B+"Focea_HigherAreas.mat","rb").open().read()
import matio
d=matio.load_from_mat(io.BytesIO(b))
print(d.keys())
h=d['hva']; print(type(h)); print(h.head() if hasattr(h,'head') else h)
print(h.describe() if hasattr(h,'describe') else '')
print(d['areanames'])
print(h.Area.value_counts() if hasattr(h,'Area') else '')
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/matio/matio.py", line 27, in load_from_mat
    subsystem_offset, ver, byte_order = read_mat_header(file_path)
                                        ~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/matio/utils/matheaders.py", line 85, in read_mat_header
    with open(file_path, "rb") as f:
         ~~~~^^^^^^^^^^^^^^^^^
TypeError: expected str, bytes or os.PathLike object, not BytesIO
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && sed -n 1,80p dev/lib/python3.13/site-packages/matio/matio.py; grep -rn "open(" dev/lib/python3.13/site-packages/matio/ | head; uv pip show mat-io | head -3
```

```
"""Base class for MAT-file reading and writing"""

from scipy.sparse import coo_matrix, issparse

from matio.utils.matclass import MatWriteError
from matio.utils.matheaders import (
    MAT_FILE_VERSIONS,
    MAT_FILE_VERSIONS_STR,
    read_mat_header,
)
from matio.utils.matutils import sanitize_input_lists
from matio.v4 import loadmat4, whosmat4
from matio.v5 import loadmat5, savemat5, whosmat5
from matio.v7 import loadmat7, savemat7, whosmat7


def load_from_mat(
    file_path,
    mdict=None,
    variable_names=None,
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import fsspec, io, builtins
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553/"
b=fsspec.open(B+"Focea_HigherAreas.mat","rb").open().read()
import matio.utils.matheaders as mh, matio.v5.matreader5 as mr
class Mem(bytes): pass
def op(p, mode="rb", *a, **k):
    return io.BytesIO(p) if isinstance(p, Mem) else builtins.open(p, mode, *a, **k)
mh.open = op; mr.open = op
import matio
d=matio.load_from_mat(Mem(b))
h=d['hva']; print(type(h)); print(h.head())
print(h.describe())
print(d['areanames'])
print(h.Area.value_counts().sort_index())
EOF
```

```
<class 'pandas.DataFrame'>
        rEcc       RFsz  Area
0  49.033474  65.039381   1.0
1  35.790590  80.587853   1.0
2  25.014858  27.708521   1.0
3  43.323621  13.643906   1.0
4  45.003463  69.579986   1.0
              rEcc         RFsz         Area
count  4539.000000  4539.000000  4539.000000
mean     32.001686    39.913408     2.635823
std      11.848933    18.925149     1.698716
min       0.202513     9.419280     1.000000
25%      22.635715    27.412692     1.000000
50%      34.005256    34.573199     2.000000
75%      42.301342    46.311403     4.000000
max      49.992019   131.222313     6.000000
[[array(['V1'], dtype='<U2') array(['LM'], dtype='<U2')
  array(['AL'], dtype='<U2') array(['RL'], dtype='<U2')
  array(['AM'], dtype='<U2') array(['PM'], dtype='<U2')]]
Area
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n -i -E "data availability|code availability|ebrains|10.25493" *.txt | head; grep -n -i -E "field.sign|threshold|bootstrap|scrambl|r2 >|0\.33|BVI" 10.2139-ssrn.3441090.txt | head -60
```

```
182119 10.2139-ssrn.3441090.txt
1849:Data availability
1851:Platform at the following location: https://doi.org/10.25493/VKV1-X9C. Source Data are
1853:Code availability
3077:All manuscripts must include a data availability statement. This statement should provide the following information, where applicable:
3080:- A description of any restrictions on data availability
3116:10.25493/VKV1-X9C. Example code for generating pRF maps from wide-field data is available at the same location and from https://github.com/fattsmellf/FoceapRF-Fits. Source data are provided with this paper.
109:region of the visual scene. The surface was well-fit (r2 > 0.9 for left
341:bodies (see Methods). There was no obvious relationship between
360:relationship between RF scatter and eccentricity (Bootstrap test,
366:very similar in both regions (bootstrap test, all three mice p >
389:of cell bodies. As wide-field signals also contain contributions
421:thresholded at a correlation coefficient of 0.75. d Maps of pRF size (the full-width at half-maximum of the best-fitting Gaussian). A region of smaller pRF
594:curve as the threshold spatial frequency. Spatial frequency
595:thresholds ranged from 0.4 to 0.65 cycs/deg, a range similar
598:frequency threshold across spatial location in all four mice
603:(mean threshold = 0.56 cycs/deg) than at the inferior-central
604:position (mean threshold = 0.47 cycs/deg). Foceal acuity was also
919:Cells for which we could reliably measure the RF (r2 > 0.33, BVI < 1, see Methods) are shown in color according to their preferred azimuth (left), elevation
926:slopes were significantly positive in all three mice (bootstrap test, one-tailed) indicating increased scatter of the residuals with distance from the focea in
[... 46 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.2139-ssrn.3441090.txt",
 "offset": 1395,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; sed -n 85,135p 10.2139-ssrn.3441090.txt; sed -n 415,450p 10.2139-ssrn.3441090.txt; sed -n 1845,1860p 10.2139-ssrn.3441090.txt
```

```
function (Supplementary Fig. 1). The pRF model provided an
excellent fit to the average calcium signals obtained in response to
checkerboard mapping stimuli (Fig. 1b) and the resulting maps of
pRF azimuth and elevation closely resembled those of previous
studies using traditional phase-encoded retinotopy (Fig. 1c). The
maps of pRF size (Fig. 1d) revealed pRFs with sizes of approximately 40° to over 100° of visual angle (the full-width at halfmaximum of the Gaussian function, FWHM). These estimates are
considerably larger than single-cell RFs measured using electrophysiology that typically lie in the range of 10°–20°13. Surprisingly,
there was a clearly organized gradient of pRF sizes. A distinct
region with smaller pRF sizes was surrounded by regions preferring larger sizes (Fig. 1d). The region with small pRF sizes was
centered on the lateral border of the primary visual cortex (V1),
but extended into neighboring areas including LM, AL, and RL
(unilaterally imaged mice, see Methods, Fig. 1e, and Supplementary Fig. 2) in a region of cortex representing space in the binocular zone in front of the mouse. We investigated the relationship
between the pRF location and size by binning the azimuth and
elevation values of all V1 pixels and averaging pRF sizes per bin.
pRFs were smallest at azimuths of 0° (i.e., directly in front of the
mouse) and at an elevation of 20° above the horizontal plane
(Fig. 1f). When visualized as a 3D surface (Fig. 1g), a region with
small pRFs at approximately [0°, 20°] (Azimuth, Elevation) was
evident, with pRF sizes increasing at larger distances from that
point. We refer to the [0°, 20°] point hereafter as the focea to
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md | head -60; head -150 attempts/fouke-2025-01.yaml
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
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 150,400p attempts/fouke-2025-01.yaml | grep -v "^    notes" | head -150; python -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));
for c in nb['cells'][:6]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:1200]);print('----')
"; ls schemas
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
    stimuli (medians 143 to 191 against 55.4 to 66.4 deg/s2, Kruskal-Wallis p below 0.05/9 for
    each), the reverse of the claim. Per-fish medians, and the files at 128 to 171 Hz alone
    (ZF 84.9, DC 178.6 deg/s2, p = 6.3e-05), give the same. The quantity Fig1-S1.ipynb computes
    gives ZF higher with p below 0.05/9 for 7 of 9 stimuli; it divides the heading change per
    frame by the file's mean frame interval, which in DC files is a median 8.73 times the frame
    interval (ZF 1.37), as DC files hold only trial frames. Part of the DC values may be tracking
    noise. In the 3 s stationary phase the DC median is 205 deg/s2, higher than the 171 during
    motion (per fish median ratio 1.24, p = 0.016), but ZF are also higher at rest (66.9 and 60.8,
    ratio 1.07, p = 0.00012), so this does not separate the species. In frames where the fish is
    still (below 1 mm/s) DC are higher than ZF (per-fish medians 72.4 and 34.9 deg/s2, Mann-Whitney
    p = 0.00014), and DC are higher in every speed band (at 5 mm/s or more, 207 and 85.8). The
    outputs cannot say whether the higher values in moving DC are noise or turning during
    continuous swimming. With the heading from the unwrapped `f0_theta` DC are higher still (218
    to 278 against ZF 61.8 to 77.3 deg/s2, 0 of 9). The reversal should not be read as evidence
    against the paper.
  deviations:
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/beest-2019 && cat > entries/beest-2019/focea.py <<'EOF'
"""Loading and shared measures for van Beest, Mukherjee, Kirchberger et al. (2021) on EBRAINS
dataset VKV1-X9C (v1, Knowledge Graph id 1e311509-1dba-437b-b9bf-396ab6ccb553).

Every file is streamed into memory from the EBRAINS data proxy with fsspec; nothing is written to
disk. Where a parameter comes from is said beside it: the claims file (claims/beest-2019.yaml),
the paper (doi:10.1038/s41467-021-24311-5, cited by section), the authors' code deposited with
the data (Code/FoceaPaper_Figure<n>_Createfigure.m, Code/pRF_examplecode.m, Code/resslidefit.m),
an assumption, or a standard choice that cannot change a result.
"""
import builtins
import io

import fsspec
import numpy as np
import scipy.io as sio

KG_ID = "1e311509-1dba-437b-b9bf-396ab6ccb553"
DOI = "10.25493/VKV1-X9C"
VERSION = "v1"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

FWHM = 2 * np.sqrt(2 * np.log(2))  # sigma to FWHM, Methods equation 3 and every script of the code
FOCEA = (0.0, 20.0)  # [azimuth, elevation] of the focea, Methods equation 7


def list_files():
    """The dataset's file list from the data proxy (name, bytes)."""
    import json
    with fsspec.open(f"{BASE}?limit=500", "rb") as f:
        objs = json.load(f)["objects"]
    return [(o["name"], o["bytes"]) for o in objs]


def read_bytes(name):
    """Stream one file of the dataset into memory."""
    with fsspec.open(f"{BASE}/{name}", "rb") as f:
        return f.read()


def loadmat(name, **kw):
    """Load a MATLAB v5 file of the dataset from memory with scipy."""
    return sio.loadmat(io.BytesIO(read_bytes(name)), squeeze_me=True, struct_as_record=False, **kw)


class _Mem(bytes):
    pass


def load_table_mat(name):
    """Load a MAT file holding a MATLAB table (an MCOS object scipy cannot read) with mat-io.

    mat-io opens a path; its two readers are given an `open` that serves the in-memory bytes, so
    the file is still not written to disk.
    """
    import matio
    import matio.utils.matheaders as mh
    import matio.v5.matreader5 as mr

    def _open(p, mode="rb", *a, **k):
        return io.BytesIO(p) if isinstance(p, _Mem) else builtins.open(p, mode, *a, **k)

    mh.open = _open
    mr.open = _open
    return matio.load_from_mat(_Mem(read_bytes(name)))


def r_ecc(azi, ele, centre=FOCEA):
    """r-eccentricity (deg), Methods equation 7, in the form the deposited code computes it:
    atand(sqrt(tand(da)^2 + tand(de)^2 / cosd(da)^2)), da = azi - centre azimuth,
    de = ele - centre elevation."""
    da = np.radians(np.asarray(azi, float) - centre[0])
    de = np.radians(np.asarray(ele, float) - centre[1])
    return np.degrees(np.arctan(np.sqrt(np.tan(da) ** 2 + np.tan(de) ** 2 / np.cos(da) ** 2)))


def ols(y, X):
    """Ordinary least squares with a constant, as MATLAB regstats: returns the statsmodels fit."""
    import statsmodels.api as sm
    return sm.OLS(np.asarray(y, float), sm.add_constant(np.asarray(X, float))).fit()


# ---------------------------------------------------------------- electrophysiology (Fig. 2)

def ephys_sites(rthresh=0.33, bthresh=1.0, layer=None):
    """Recording sites of RF_analysis_everything.mat kept as in FoceaPaper_Figure2_Createfigure.m:
    r2 > rthresh (0.33, Methods, Electrophysiology; the code's layer analysis uses 0.3) and BVI < 1
    (Methods), then sites with eccentricity from [0, 0] above 50 deg removed (code). RF size is
    the fitted sigma times FWHM (code). layer: None for all channels; 'superficial', 'L4', 'deep'
    use the code's compartments around the CSD reversal channel r: 1..r-1, r..r+4, r+5..32.
    Returns a dict of arrays: azi, ele, size, recc, pen, mouse, layer."""
    d = loadmat("RF_analysis_everything.mat")
    params, rsq, brat, tank = d["params"], d["RSQ"], d["BRAT"], d["RFTank"]
    out = {k: [] for k in ["azi", "ele", "size", "pen", "mouse", "layer"]}
    for t in range(params.shape[2]):
        r = int(np.ceil(tank[t].Reversal))
        chans = np.arange(1, 33)
        comp = np.where(chans < r, 0, np.where(chans <= r + 4, 1, 2))
        keep = (rsq[:, t] > rthresh) & (brat[:, t] < bthresh)
        if layer is not None:
            keep &= comp == {"superficial": 0, "L4": 1, "deep": 2}[layer]
        n = int(keep.sum())
        out["azi"].append(params[keep, 0, t])
        out["ele"].append(params[keep, 1, t])
        out["size"].append(params[keep, 2, t] * FWHM)
        out["pen"].append(np.full(n, t))
        out["mouse"].append(np.full(n, int(tank[t].MouseID)))
        out["layer"].append(comp[keep])
    out = {k: np.concatenate(v) for k, v in out.items()}
    ecc0 = r_ecc(out["azi"], out["ele"], centre=(0.0, 0.0))
    keep = ecc0 <= 50
    out = {k: v[keep] for k, v in out.items()}
    out["recc"] = r_ecc(out["azi"], out["ele"])
    out["n_removed_ecc50"] = int((~keep).sum())
    return out
EOF
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np
d=focea.loadmat("RF_analysis_everything.mat")
tank=d["RFTank"]
mids=[int(t.MouseID) for t in tank]; print("pens",len(tank),"mice",len(set(mids)), sorted(set(mids))[:5], max(mids))
print("names", len(set(t.Name for t in tank)))
print("RSQ nan", np.isnan(d["RSQ"]).sum(), "params nan", np.isnan(d["params"]).sum())
print("reversal", sorted(set(float(t.Reversal) for t in tank)))
print("flip", [int(np.atleast_1d(t.flip)[0]) if np.size(t.flip) else None for t in tank][:20])
s=focea.ephys_sites()
print(len(s["size"]), s["n_removed_ecc50"], len(set(s["pen"])), len(set(s["mouse"])))
f=focea.ols(s["size"], s["recc"]); print(f.params, f.pvalues, f.rsquared)
for L in ["superficial","L4","deep"]:
  for th in [0.33,0.3]:
    s2=focea.ephys_sites(rthresh=th, layer=L); f=focea.ols(s2["size"], s2["recc"]); print(L,th,len(s2["size"]), f.params[1].round(4), f.pvalues[1])
EOF
```

```
pens 91 mice 28 [1, 2, 3, 4, 5] 28
names 31
RSQ nan 0 params nan 0
reversal [11.0, 11.5, 12.0, 13.5, 14.0, 15.5, 16.0, 16.5, 17.0, 17.5, 18.0, 18.5, 19.0, 19.5, 20.0, 21.0, 21.5, 22.0, 23.5, 24.0, 26.0]
flip [1, 0, 0, 0, None, None, None, 0, 0, 0, 2, 2, 2, 1, 0, 0, 0, 0, 0, 0]
1794 79 89 28
[24.91000685  0.03799258] [0.00000000e+00 6.66332324e-05] 0.008838257095432955
superficial 0.33 1011 0.0174 0.21040155258963059
superficial 0.3 1014 0.0304 0.03254696062628782
L4 0.33 334 0.0933 3.350218857337267e-06
L4 0.3 337 0.0942 3.050626215236497e-06
deep 0.33 449 0.0569 0.0004715950556158935
deep 0.3 452 0.057 0.0004408132749173334
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np, collections
d=focea.loadmat("RF_analysis_everything.mat")
m=collections.defaultdict(set)
for t in d["RFTank"]: m[int(t.MouseID)].add(t.Name)
print({k:v for k,v in m.items() if len(v)>1})
n=collections.defaultdict(set)
for t in d["RFTank"]: n[t.Name].add(int(t.MouseID))
print({k:v for k,v in n.items() if len(v)>1})
w=focea.loadmat("FoceaPaper_WideFieldStats.mat")
M=w["M"]; print(len(M), [x.MouseName for x in M])
for x in M[:3]:
  for h in x.Hemi:
    print(x.MouseName, "awx",h.awx, "aN",h.aN, "A",np.round(h.A,1))
    print("  ewx",h.ewx,"eN",h.eN,"E",np.round(h.E,1))
    print("  JA",np.round(h.JA*1e3,2)," JE",np.round(h.JE*1e3,2))
hs=w["hemistat"]; print(len(hs)); print(np.round([h.tstat.beta[1] for h in hs],3)); print(np.round([h.rsquare for h in hs],3)); print([int(h.tstat.dfe) for h in hs])
f=focea.ols(w["examplepRF"], w["exampleEcc"]); print(f.params, f.rsquared, hs[0].tstat.beta, hs[0].rsquare)
EOF
```

```
{10: {'Limos', 'Triton'}, 12: {'Nike', 'Ypsilon'}, 13: {'Zeus', 'Xanthus'}, 15: {'Zeus', 'Beta'}, 28: {'Neon', 'Lead'}}
{'Zeus': {13, 15}, 'Lead': {26, 28}}
11 ['Vincent', 'Marsellus', 'Jules', 'Zed', 'Grumpy', 'Happy', 'CaptainKoons', 'WinstonWolf', 'Kiara', 'Lumiere', 'MickeyMouse']
Vincent awx [85 80 75 70 65 60 55 50 45 40 35 30 25 20 15 10  5] aN [   0    2   13   87  238  297  257  295  378  489  598  712  824 1020
  901  325   18] A [  nan 107.  105.6 101.   98.5  96.5  93.7  90.2  85.2  79.2  75.   71.1
  67.5  63.5  60.3  57.   56.3]
  ewx [-25 -20 -15 -10  -5   0   5  10  15  20  25  30  35  40  45  50  55] eN [   0    2   13   87  238  297  257  295  378  489  598  712  824 1020
  901  325   18] E [91.4 88.4 86.8 85.  82.1 77.7 74.6 71.1 68.3 67.5 68.  69.6 70.8 73.4
 80.3 88.4 94.5]
  JA [ nan 0.77 1.09 1.13 0.88 0.73 0.7  0.77 0.7  0.66 0.72 0.91 1.08 1.34
 1.71 2.15  nan]  JE [1.64 1.14 0.97 0.76 0.64 0.62 0.69 0.86 1.08 1.09 1.06 1.18 1.28 1.36
 1.41 1.68 1.47]
Vincent awx [-75 -70 -65 -60 -55 -50 -45 -40 -35 -30 -25 -20 -15 -10  -5   0   5] aN [155 191 216 264 283 285 354 463 604 732 757 759 430  37   0   0   0] A [103.6 101.1  97.8  94.3  91.3  86.8  83.7  80.2  76.2  72.   67.1  62.1
  60.2  60.9   nan   nan   nan]
  ewx [-25 -20 -15 -10  -5   0   5  10  15  20  25  30  35  40  45  50  55] eN [155 191 216 264 283 285 354 463 604 732 757 759 430  37   0   0   0] E [99.7 95.7 93.8 91.1 85.1 80.9 78.  70.8 68.  70.4 73.1 75.9 78.3 79.5
 84.8 90.1 91.6]
  JA [0.47 0.6  0.54 0.46 0.42 0.42 0.48 0.5  0.56 0.7  0.87 1.21 1.54 2.02
  nan  nan  nan]  JE [1.51 0.9  0.76 0.62 0.54 0.55 0.61 0.81 0.88 0.74 0.66 0.63 0.57 0.59
 0.62 0.7  0.84]
Marsellus awx [85 80 75 70 65 60 55 50 45 40 35 30 25 20 15 10  5] aN [  9  41  71 113 171 184 175 188 195 210 260 359 451 654 673 257   2] A [114.1 116.1 114.6 109.6 105.9 103.2  99.4  93.9  89.4  84.2  78.4  73.1
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np
w=focea.loadmat("FoceaPaper_WideFieldStats.mat")
hs=w["hemistat"]; b=np.array([h.tstat.beta[1] for h in hs]); r2=np.array([h.rsquare for h in hs]); n=np.array([h.tstat.dfe+2 for h in hs])
print("mean slope",b.mean(), "odd/even r2", r2[0::2].mean(), r2[1::2].mean())
for i,x in enumerate(w["M"]):
  for q,h in enumerate(x.Hemi):
    print(i,q,x.MouseName, int(np.nansum(h.aN)), int(np.nansum(h.jN)), n[2*i+q])
print("aN==eN all:", all(np.array_equal(h.aN,h.eN) for x in w["M"] for h in x.Hemi))
EOF
```

```
mean slope 0.7812459079421021 odd/even r2 0.7817152667284492 0.8382419073824579
0 0 Vincent 6454 6454 3227
0 1 Vincent 5530 6318 3159
1 0 Marsellus 4013 4014 2007
1 1 Marsellus 3735 4398 2199
2 0 Jules 6066 6066 3033
2 1 Jules 5220 6062 3031
3 0 Zed 4326 4326 2163
3 1 Zed 4125 4846 2423
4 0 Grumpy 8670 8670 4335
4 1 Grumpy 6801 7854 3927
5 0 Happy 10522 10522 5261
5 1 Happy 9073 9224 4612
6 0 CaptainKoons 5534 5534 2767
6 1 CaptainKoons 5548 5548 2774
7 0 WinstonWolf 6109 6110 3055
7 1 WinstonWolf 5806 5806 2903
8 0 Kiara 8878 8878 4439
8 1 Kiara 7284 7284 3642
9 0 Lumiere 5884 5882 2942
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np, time
from scipy.optimize import minimize, curve_fit
t=time.time()
d=focea.loadmat("Focea_cellData.mat"); print("load",time.time()-t)
f=lambda v,a,b: np.sign(v)*np.exp(np.log(np.abs(v)/a)/b)
def fit(v,x,robust):
    p,_=curve_fit(f,v,x,p0=[30,1],maxfev=20000)
    if robust:
        r=minimize(lambda q: np.abs(x-f(v,*q)).sum(), p, method="Nelder-Mead",options=dict(xatol=1e-8,fatol=1e-10,maxiter=20000)); p=r.x
    return p
for m in d["Mouse"]:
    az,el,nx,ny,sz=m.Azi,m.Ele,np.ravel(m.nx),np.ravel(m.ny),m.RFsz*focea.FWHM
    print(m.name, len(az), "sz",sz.min().round(1),sz.max().round(1), "nx",nx.min().round(2),nx.max().round(2),"ny",ny.min().round(2),ny.max().round(2), "x", m.x.min(), m.x.max())
    pa=fit(az,nx,True); ipa=np.arange(-60,21,5); cm=np.diff(f(ipa,*pa))/5
    pe=fit(el-20,ny,True); ipe=np.arange(-50,11,5); ce=np.diff(f(ipe,*pe))/5
    pe2=fit(el-20,ny,False); ce2=np.diff(f(ipe,*pe2))/5
    print(" azi",pa.round(3), np.round(cm,4)); print(" ele",pe.round(3),np.round(ce,4)); print(" eleLS",pe2.round(3),np.round(ce2,4))
    rec=focea.r_ecc(az,el)
    for X,nm in [(az,"az"),(el,"el"),(rec,"recc")]:
        o=focea.ols(sz,X); print("  ",nm, o.params[1].round(3), o.pvalues[1].round(4))
EOF
```

```
<stdin>:5: RuntimeWarning: divide by zero encountered in log
<stdin>:5: RuntimeWarning: divide by zero encountered in log
<stdin>:5: RuntimeWarning: divide by zero encountered in log
load 6.962696552276611
Flin 357 sz 10.2 38.5 nx -0.98 0.67 ny -2.5 0.14 x -130.878787878788 1720.121212121212
 azi [80.696  1.405] [0.0097 0.01   0.0103 0.0106 0.011  0.0115 0.012  0.0128 0.0137 0.0151
 0.0176 0.0276 0.0276 0.0176 0.0151 0.0137]
 ele [24.407  1.036] [0.0387 0.0388 0.039  0.0392 0.0394 0.0397 0.04   0.0405 0.0412 0.0433
 0.0433 0.0412]
 eleLS [23.018  1.141] [0.0348 0.0353 0.0358 0.0365 0.0372 0.0382 0.0394 0.0411 0.0439 0.0525
 0.0525 0.0439]
   az -0.011 0.407
   el -0.013 0.5239
   recc 0.035 0.0429
Shane 826 sz 11.0 39.4 nx -1.39 0.77 ny -2.21 0.71 x -658.6363636363637 1756.3636363636363
 azi [55.592  1.242] [0.0144 0.0146 0.0149 0.0153 0.0156 0.0161 0.0166 0.0173 0.0182 0.0194
 0.0215 0.0288 0.0288 0.0215 0.0194 0.0182]
 ele [24.633  0.839] [0.0548 0.0537 0.0524 0.051  0.0494 0.0475 0.0453 0.0424 0.0384 0.0299
 0.0299 0.0384]
 eleLS [23.612  0.899] [0.0509 0.0503 0.0496 0.0488 0.0479 0.0468 0.0455 0.0438 0.0413 0.0356
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 21 19:04:15 UTC 2026
```

**Agent calls Bash**

```bash
sed -n 1262,1300p paper/10.2139-ssrn.3441090.txt; sed -n 1644,1660p paper/10.2139-ssrn.3441090.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> entries/beest-2019/focea.py <<'EOF'


# ---------------------------------------------------------------- two-photon V1 (Figs. 4 and 5)

PX_PER_MM = 764.0  # two-photon pixels per mm, FoceaPaper_Figure4/5_Createfigure.m ("764 pixels per mm")
WINDOWS_UM = (50, 100, 200, 400)  # analysis window radii, Methods, Two-photon pRF analysis


def cells():
    """The V1 cells of Focea_cellData.mat, one dict per mouse (M1 to M3 in file order). RF size
    is the stored sigma (RFsz) times FWHM, as FoceaPaper_Figure4_Createfigure.m does; x, y are
    the ROI positions in image pixels; nx, ny the positions (mm) along the azimuth- and
    elevation-encoding directions, as stored (the rotation and the foceal origin are the
    authors' and are not recomputed here)."""
    d = loadmat("Focea_cellData.mat")
    out = []
    for m in d["Mouse"]:
        out.append(dict(name=str(m.name), date=str(m.date), azi=np.ravel(m.Azi).astype(float),
                        ele=np.ravel(m.Ele).astype(float), x=np.ravel(m.x).astype(float),
                        y=np.ravel(m.y).astype(float), size=np.ravel(m.RFsz) * FWHM,
                        nx=np.ravel(m.nx).astype(float), ny=np.ravel(m.ny).astype(float)))
    return out


def expfun(v, a, b):
    """Methods equation 13 in the form of the deposited code (FoceaPaper_Figure4_Createfigure.m):
    x = exp(log(|v| / a) / b) * sign(v)."""
    v = np.asarray(v, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.sign(v) * np.exp(np.log(np.abs(v) / a) / b)


def fit_expfun(v, x, robust=True):
    """Fit equation 13. robust=True: least absolute residuals (Methods, "robust nonlinear
    least-absolute residual regression"; the code's 'robust','LAR'), by Nelder-Mead from the
    least-squares solution. robust=False: least squares (the code's choice for elevation and
    eccentricity). Start point [30, 1] as in the code. Returns (a, b), residuals x - fit
    (MATLAB's J.residuals has the same sign convention: data minus fit)."""
    from scipy.optimize import curve_fit, minimize
    v = np.asarray(v, float)
    x = np.asarray(x, float)
    p, _ = curve_fit(expfun, v, x, p0=[30.0, 1.0], maxfev=20000)
    if robust:
        r = minimize(lambda q: np.nansum(np.abs(x - expfun(v, *q))), p, method="Nelder-Mead",
                     options=dict(xatol=1e-9, fatol=1e-12, maxiter=40000, maxfev=40000))
        p = r.x
    return p, x - expfun(v, *p)


def iqr(a, axis=-1):
    """Interquartile range with MATLAB's prctile convention (midpoint, numpy 'hazen')."""
    q = np.percentile(a, [25, 75], axis=axis, method="hazen")
    return q[1] - q[0]


def resslide_bins(x, n):
    """The bins of Code/resslidefit.m: cells sorted by x, consecutive groups of n (the last
    group may be shorter). Returns the sort order and the list of index slices."""
    order = np.argsort(x, kind="stable")
    edges = list(range(0, len(x), n))
    return order, [slice(s, min(s + n, len(x))) for s in edges]


def iqr_slope_bins(x, res, rl, n=None):
    """Reading (a) of fig4e: ten non-overlapping bins of 10% of the cells each (Methods;
    resslidefit.m with n = round(0.1 * N)), IQR of residuals per bin, bin centre = mean x,
    linear regression of IQR on |centre| over bins with rl[0] < centre < rl[1] (resslidefit.m).
    Returns slope, intercept, centres, iqrs."""
    x = np.asarray(x, float)
    res = np.asarray(res, float)
    n = n or int(np.round(0.1 * len(x)))
    order, bins = resslide_bins(x, n)
    xs, rs = x[order], res[order]
    xc = np.array([xs[b].mean() for b in bins])
    yr = np.array([iqr(rs[b]) for b in bins])
    k = (xc > rl[0]) & (xc < rl[1])
    A = np.c_[np.abs(xc[k]), np.ones(k.sum())]
    beta = np.linalg.lstsq(A, yr[k], rcond=None)[0]
    return beta[0], beta[1], xc, yr


def iqr_slope_sliding(x, res, lo=0.0, hi=50.0, width=10.0, step=1.0):
    """Reading (b) of fig4e: 10 deg sliding windows from 0 to 50 deg (Results; Fig. 4d legend),
    step 1 deg (the claims file's choice; not given by the paper). IQR per window, regressed on
    the window centre. Windows with fewer than 4 cells are skipped (a standard choice)."""
    x = np.asarray(x, float)
    res = np.asarray(res, float)
    cs, ys = [], []
    for s in np.arange(lo, hi - width + 1e-9, step):
        k = (x >= s) & (x < s + width)
        if k.sum() >= 4:
            cs.append(s + width / 2)
            ys.append(iqr(res[k]))
    cs, ys = np.array(cs), np.array(ys)
    beta = np.polyfit(cs, ys, 1)
    return beta[0], beta[1], cs, ys


def hull_prf(azi, ele, diam, n_angles=72, grid=np.arange(-100, 101)):
    """pRF of a set of RFs (Methods, Two-photon pRF analysis; FoceaPaper_Figure4/5): circles of
    diameter `diam` at each RF centre (n_angles points; 72 for cells, rad = 0:5:355, and 36 for
    raw-image pixels, rad = 0:10:350, as in the code), the convex hull of all circle points, its
    area counted on the code's 1 deg grid from -100 to 100 deg (inpolygon, boundary included),
    pRF diameter = 2 sqrt(area / pi), and the centroid of the grid points inside the hull
    (regionprops Centroid, rounded to the grid, as the code). Returns (diameter, centroid azimuth,
    centroid elevation)."""
    from matplotlib.path import Path
    from scipy.spatial import ConvexHull, QhullError
    ang = np.radians(np.arange(n_angles) * (360.0 / n_angles))
    r = np.asarray(diam, float)[:, None] / 2
    px = (np.cos(ang)[None, :] * r + np.asarray(azi, float)[:, None]).ravel()
    py = (np.sin(ang)[None, :] * r + np.asarray(ele, float)[:, None]).ravel()
    ok = np.isfinite(px) & np.isfinite(py)
    pts = np.c_[px[ok], py[ok]]
    if len(pts) < 3:
        return np.nan, np.nan, np.nan
    try:
        h = ConvexHull(pts)
    except QhullError:
        return np.nan, np.nan, np.nan
    poly = pts[h.vertices]
    lo = max(grid[0], int(np.floor(poly[:, 0].min()))), max(grid[0], int(np.floor(poly[:, 1].min())))
    hi = min(grid[-1], int(np.ceil(poly[:, 0].max()))), min(grid[-1], int(np.ceil(poly[:, 1].max())))
    if hi[0] < lo[0] or hi[1] < lo[1]:
        return 0.0, np.nan, np.nan
    gx, gy = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1))
    g = np.c_[gx.ravel(), gy.ravel()]
    inside = Path(poly).contains_points(g, radius=1e-9) | Path(poly).contains_points(g, radius=-1e-9)
    n = inside.sum()
    if n == 0:
        return 0.0, np.nan, np.nan
    ca = np.round(g[inside, 0].mean())
    ce = np.round(g[inside, 1].mean())
    return 2 * np.sqrt(n / np.pi), ca, ce


def cell_windows(m, radius_um):
    """Windows of radius `radius_um` centred on each cell ROI (Methods; FoceaPaper_Figure4).
    For each window: number of cells, pRF from the convex hull, hull centroid, mean RF centre,
    the centre cell's RF centre, and the mean Euclidean distance of the cells' RF centres from
    their mean (the scatter measure of Supplementary Fig. 6a, applied to cells)."""
    rad_px = radius_um * 1e-3 * PX_PER_MM
    rows = []
    for c in range(len(m["azi"])):
        z = np.hypot(m["x"] - m["x"][c], m["y"] - m["y"][c])
        f = np.flatnonzero(z < rad_px)
        d, ca, ce = hull_prf(m["azi"][f], m["ele"][f], m["size"][f])
        ma, me = m["azi"][f].mean(), m["ele"][f].mean()
        rows.append(dict(cell=c, n=len(f), prf=d, hull_azi=ca, hull_ele=ce, mean_azi=ma,
                         mean_ele=me, cell_azi=m["azi"][c], cell_ele=m["ele"][c],
                         scatter=np.mean(np.hypot(m["azi"][f] - ma, m["ele"][f] - me))))
    return rows


def neuropil():
    """Raw-image (cells plus neuropil) maps of Focea_neuropilData.mat, one dict per mouse, with
    the V1 border. Prf is used as a diameter (FWHM), as FoceaPaper_Figure5_Createfigure.m does
    (circle radius Prf / 2)."""
    d = loadmat("Focea_neuropilData.mat")
    out = []
    for m, v in zip(d["Mouse"], d["V1"]):
        out.append(dict(name=str(m.name), date=str(m.date), azi=m.Azi, ele=m.Ele, prf=m.Prf,
                        v1x=np.ravel(v.x), v1y=np.ravel(v.y)))
    return out


def neuropil_windows(m, radius_um, ds=10, step=50, max_nan=0.25):
    """Windows on the raw-image maps as in FoceaPaper_Figure5_Createfigure.m: centres on a grid
    every 50 pixels (MATLAB 1:50:3056 by 1:50:1920), maps downsampled by 10 (1:10:end), a window
    kept when its centre pixel has data and less than 25% of its downsampled pixels are NaN
    (Methods: "at least 75% of pixels hold data"). Per window: NaN fraction, mean RF centre,
    mean Euclidean distance of pixel RF centres from it (Supplementary Fig. 6a), and the hull pRF
    with 36 points per circle (code). Returns a list of dicts."""
    A, E, S = m["azi"], m["ele"], m["prf"]
    ny_, nx_ = A.shape
    Kad, Ked, Ksd = A[::ds, ::ds], E[::ds, ::ds], S[::ds, ::ds]
    fy, fx = np.meshgrid(np.arange(0, ny_, ds), np.arange(0, nx_, ds), indexing="ij")
    rad_px = radius_um * 1e-3 * PX_PER_MM
    rows = []
    for cy in range(0, ny_, step):
        for cx in range(0, nx_, step):
            if np.isnan(A[cy, cx]):
                continue
            k = np.hypot(fx - cx, fy - cy) < rad_px
            a, e, s = Kad[k], Ked[k], Ksd[k]
            nanfact = np.mean(np.isnan(a) | np.isnan(e))
            if nanfact >= max_nan:
                continue
            ma, me = np.nanmean(a), np.nanmean(e)
            d, ca, ce = hull_prf(a, e, s, n_angles=36)
            rows.append(dict(cx=cx, cy=cy, nanfact=nanfact, n=int(k.sum()), mean_azi=ma, mean_ele=me,
                             scatter=np.nanmean(np.hypot(a - ma, e - me)), prf=d, hull_azi=ca,
                             hull_ele=ce))
    return rows


# ---------------------------------------------------------------- wide-field pRF fit (Fig. 1b)

def fit_prf_example(n_px=400, gauss_chunk=4000, pix_chunk=40000, nconds=31):
    """The pRF fit of Code/pRF_examplecode.m on the deposited example session
    (Focea_ExampleWFData.mat, `evoked`, 800 x 800 x 32) with the deposited predicted responses
    (Focea_PredictedResponses.mat: TC, 31 x 112,744 Gaussians, gdets = azimuth, elevation, sigma).
    Pixels: round(linspace(1, 800, 400)) in x and y (code). Conditions 1 to 31 (code: the 31 bar
    stimuli; the 32nd plane of `evoked` is not used by the code). For each pixel and Gaussian the
    gain is the regression without constant (lscov), Gaussians with negative gain excluded (code),
    and the Gaussian of least squared error kept. With b = tc'y / tc'tc >= 0 the squared error is
    y'y - (tc'y)^2 / tc'tc, so the best Gaussian maximises (tc'y)^2 / tc'tc over tc'y >= 0.
    Fit quality is Pearson's r between the prediction (b * tc) and the 31 responses (code), which
    for b > 0 is the correlation of tc with y. Returns dict of 400 x 400 maps: azi, ele, fwhm, r,
    beta, and the response matrix used."""
    ev = loadmat("Focea_ExampleWFData.mat")["evoked"]
    pr = loadmat("Focea_PredictedResponses.mat")
    TC, gd = pr["TC"].astype(np.float64), pr["gdets"]
    sel = np.round(np.linspace(1, ev.shape[0], n_px)).astype(int) - 1
    Y = ev[np.ix_(sel, sel, np.arange(nconds))]  # rows = y index, cols = x index
    del ev
    Y = Y.reshape(-1, nconds).T.astype(np.float64)  # conds x pixels, row-major over (y, x)
    P = Y.shape[1]
    tn = (TC ** 2).sum(0)
    best = np.full(P, -np.inf)
    ind = np.zeros(P, dtype=np.int64)
    num = np.zeros(P)
    for p0 in range(0, P, pix_chunk):
        Yc = Y[:, p0:p0 + pix_chunk]
        for g0 in range(0, TC.shape[1], gauss_chunk):
            C = TC[:, g0:g0 + gauss_chunk].T @ Yc  # gauss x pixels
            score = np.where(C >= 0, C * C / tn[g0:g0 + gauss_chunk, None], -np.inf)
            j = np.argmax(score, axis=0)
            s = score[j, np.arange(score.shape[1])]
            better = s > best[p0:p0 + pix_chunk]
            idx = np.arange(p0, p0 + Yc.shape[1])[better]
            best[idx] = s[better]
            ind[idx] = g0 + j[better]
            num[idx] = C[j[better], np.flatnonzero(better)]
    beta = np.where(np.isfinite(best), num / tn[ind], np.nan)
    tc = TC[:, ind]
    tcc = tc - tc.mean(0)
    yc = Y - Y.mean(0)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (tcc * yc).sum(0) / np.sqrt((tcc ** 2).sum(0) * (yc ** 2).sum(0))
    r[~np.isfinite(best) | (beta <= 0)] = np.nan
    shp = (n_px, n_px)
    return dict(azi=gd[ind, 0].reshape(shp), ele=gd[ind, 1].reshape(shp),
                fwhm=(gd[ind, 2] * FWHM).reshape(shp), r=r.reshape(shp), beta=beta.reshape(shp),
                Y=Y, pred=(tc * beta).T.reshape(shp + (nconds,)), n_gauss=TC.shape[1])
EOF
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np, time, resource
t=time.time()
cs=focea.cells()
m=cs[0]
t=time.time(); rows=focea.cell_windows(m,400); print("cells", len(m["azi"]), "400um", time.time()-t, "s")
import pandas as pd; df=pd.DataFrame(rows); print(df.describe().T[["mean","min","max"]])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
EOF
```

```
cells 357 400um 0.8118553161621094 s
                mean        min         max
cell      178.000000   0.000000  356.000000
n          72.014006   4.000000  122.000000
prf        57.018966  39.846326   72.629412
hull_azi   -3.949580 -51.000000   18.000000
hull_ele   -3.563025 -22.000000   16.000000
mean_azi   -3.405943 -49.937963   17.631731
mean_ele   -3.278181 -20.506620   16.472002
cell_azi   -3.821172 -65.784146   27.686716
cell_ele   -2.982840 -29.847505   25.814046
scatter    10.896401   7.436773   20.673964
0.742712 GB
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np, time, resource
t=time.time(); nps=focea.neuropil(); print("load",time.time()-t)
m=nps[0]
for r in [50,400]:
    t=time.time(); rows=focea.neuropil_windows(m,r); print(r,"um windows",len(rows), time.time()-t,"s")
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
for m in nps: print(m["name"], np.mean(np.isfinite(m["azi"])), np.nanmin(m["prf"]), np.nanmax(m["prf"]))
EOF
```

```
load 28.474483728408813
50 um windows 378 0.506079912185669 s
400 um windows 200 1.93453049659729 s
0.808748 GB
Flin 0.17355100621727748 14.317216144247414 46.34151812722027
Shane 0.3635837628163176 19.3026874588813 44.778378172079876
Brian 0.28835044448080277 16.371734241577574 50.88050948991015
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cd entries/beest-2019 && python - <<'EOF'
import focea, numpy as np, time, resource
t=time.time()
ev=focea.loadmat("Focea_ExampleWFData.mat")["evoked"]; print("load ev",time.time()-t, ev.dtype)
print("plane 32 stats", np.nanmin(ev[:,:,31]), np.nanmax(ev[:,:,31]), np.isnan(ev).sum(), "corr 32 with mean of 31:", np.corrcoef(ev[:,:,31].ravel(), ev[:,:,:31].mean(2).ravel())[0,1])
pr=focea.loadmat("Focea_PredictedResponses.mat"); TC=pr["TC"]; gd=pr["gdets"]
print("gdets az",gd[:,0].min(),gd[:,0].max(),"el",gd[:,1].min(),gd[:,1].max(),"sd fwhm",(gd[:,2]*focea.FWHM).min(),(gd[:,2]*focea.FWHM).max(), "unique az", len(np.unique(gd[:,0])), np.unique(np.diff(np.unique(gd[:,0])))[:5])
sel=np.round(np.linspace(1,800,400)).astype(int)-1
Y=ev[np.ix_(sel,sel,np.arange(31))].reshape(-1,31).T[:, :20000].astype(float)
tn=(TC**2).sum(0)
t=time.time()
for g0 in range(0,TC.shape[1],4000):
    C=TC[:,g0:g0+4000].T@Y; s=np.where(C>=0,C*C/tn[g0:g0+4000,None],-np.inf); j=np.argmax(s,0)
print("20000 px:",time.time()-t,"s -> est full", (time.time()-t)*8)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
EOF
```

```
load ev 13.192278146743774 float64
plane 32 stats -0.9034193533268289 2.0438052873368853 4160 corr 32 with mean of 31: nan
gdets az -73.94286958973522 74.58515293036267 el -67.92146327135288 64.54947573305876 sd fwhm 20.0 119.0 unique az 75 [2.00713544 2.00713544 2.00713544 2.00713544 2.00713544]
20000 px: 24.954774618148804 s -> est full 199.63821601867676
2.890964 GB
```

**Agent calls Bash**

```bash
cd  grep -n "def \|nbconvert\|nbclient\|papermill\|timeout" tools/entry.py | head -60; cat entries/fouke-2025/requirements.in; grep -n "python" entries/fouke-2025/entry.yaml
```

```
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 182,330p tools/entry.py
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

[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen && cat > $TMPDIR/gen/part1.py <<'PYEOF'
CELLS = []
def md(s, tags=None): CELLS.append(("markdown", s.strip("\n"), tags or []))
def code(s, tags=None): CELLS.append(("code", s.strip("\n"), tags or []))

md(r'''
# Reproducing van Beest, Mukherjee, Kirchberger et al. (2021) from EBRAINS dataset VKV1-X9C

**Paper.** van Beest EH, Mukherjee S, Kirchberger L, Schnabel UH, van der Togt C, Teeuwen RRM,
Barsegyan A, Meyer AF, Poort J, Roelfsema PR, Self MW. Mouse visual cortex contains a region of
enhanced spatial resolution. *Nature Communications* 12, 4029 (2021),
[doi:10.1038/s41467-021-24311-5](https://doi.org/10.1038/s41467-021-24311-5). The registry names
its SSRN preprint, "A Fovea-Like Representation of Space in Mouse Visual Cortex"
(doi:10.2139/ssrn.3441090). The claims file (`claims/beest-2019.yaml`) was written from the version
of record: main text, Methods, Supplementary Information, peer review file and reporting summary.

**Dataset.** EBRAINS [10.25493/VKV1-X9C](https://doi.org/10.25493/VKV1-X9C), "Population and single
cell receptive field maps from mouse visual cortex", version `v1` (Knowledge Graph id
1e311509-1dba-437b-b9bf-396ab6ccb553), read anonymously through the EBRAINS data proxy and streamed
into memory. **Version pinned:** the paper cites the DOI without a version; `v1` is the only
version EBRAINS publishes (the registry's target list gives one version, released 2021-04-16), so it
is both the newest and the one the paper's DOI resolves to.

**What the dataset holds.** Derived data and the authors' figure code (`Code/`): binned wide-field
pRF summaries and per-hemisphere regression results for the 11 bilaterally imaged mice, the pixel
values of one example hemisphere, the evoked wide-field responses of one example session with the
predicted responses of a reduced set of Gaussians, the multi-unit RF fits of 91 laminar
penetrations, the RFs and positions of V1 cells and the raw-image RF maps of three two-photon mice,
and a table of RFs in V1 and five higher areas. It holds no per-pixel wide-field maps for the other
mice, no visual-area maps, no rotated-mouse sessions, and none of the behavioural or eye-tracking
data of Figures 7 and 8.

| Claim | Tested here |
|---|---|
| fig1b-prf-model-fit | tested (the one deposited session) |
| fig1d-prf-size-range | tested (the one deposited session) |
| fig1d-small-prf-region | blocked: data_missing |
| fig1fg-smallest-at-focea | tested (deposited bins) |
| fig1hi-prf-size-linear-in-r-eccentricity | tested (deposited per-hemisphere regressions) |
| fig1-minimum-fit-location | blocked: data_missing |
| figs3a-higher-areas-larger-same-centre | blocked: data_missing |
| fig1jk-cmf-vertical-meridian | tested (deposited bins) |
| figs3b-binocularity-poor-predictor | blocked: data_missing |
| figs4-not-due-to-morphing | blocked: data_missing |
| fig2c-ephys-weak-slope | tested |
| fig2c-rf-size-below-30 | tested |
| fig2d-layers-similar-slopes | tested |
| figs5a-2p-cell-rf-size-flat | tested |
| fig4c-cmf-azimuth-elevation | tested |
| fig4e-scatter-increases-with-eccentricity | tested |
| binocular-scatter-no-difference | tested |
| fig4h-scatter-analysis-slope | tested |
| fig4i-cell-number-not-related | tested |
| fig5c-raw-image-slope-approaches-widefield | tested |
| fig5d-raw-intercept-matches-widefield | tested |
| figs6-neuropil-scatter-steeper | tested |
| fig6c-higher-area-rf-size | tested |
| fig7-acuity-higher-at-focea, fig7c-focea-above-lateral | blocked: data_missing |
| fig8b, fig8d (two claims), figs8-torsion-gain, fig8e-foe-near-focea | blocked: data_missing |
''')

code(r'''
import time
import zlib
import resource
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats, ndimage

import focea

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
started = time.time()
PAPER = "beest-2019"
def seed(claim):
    """The claim's seed (docs/protocol.md): zlib.crc32(b"<paper>/<claim id>")."""
    return zlib.crc32(f"{PAPER}/{claim}".encode())
print("dataset", focea.DOI, "version", focea.VERSION, "kg id", focea.KG_ID)
''')

md(r'''
## Data check

Every file of the dataset, then what each file holds and the counts the paper reports. No file
holds time series or trial tables: every file is a derived map, fit or summary, so the clock of a
data stream against its trials cannot be checked here for any session; the checks below compare
counts, ranges and units with the paper.
''')

code(r'''
files = focea.list_files()
print(f"{len(files)} objects in dataset {focea.DOI} ({focea.VERSION}):")
for name, size in files:
    print(f"  {size:>11,d}  {name}")
''', ["sanity"])

code(r'''
wf = focea.loadmat("FoceaPaper_WideFieldStats.mat")
print("FoceaPaper_WideFieldStats.mat variables:", sorted(k for k in wf if not k.startswith("__")))
M, hemistat = wf["M"], wf["hemistat"]
print("mice in M:", len(M), [m.MouseName for m in M])
print("hemispheres in hemistat:", len(hemistat))
print("fields of M.Hemi:", M[0].Hemi[0]._fieldnames)
rows = []
for i, m in enumerate(M):
    for q, h in enumerate(m.Hemi):
        hs = hemistat[2 * i + q]
        rows.append(dict(mouse=m.MouseName, hemi=q + 1, smfact=int(m.smfact),
                         azi_bins=f"{int(np.min(h.awx))}..{int(np.max(h.awx))}", ele_bins=f"{int(np.min(h.ewx))}..{int(np.max(h.ewx))}",
                         sum_aN=int(np.nansum(h.aN)), hemistat_n=int(hs.tstat.dfe) + 2,
                         size_min=round(float(np.nanmin(np.r_[h.A, h.E])), 1), size_max=round(float(np.nanmax(np.r_[h.A, h.E])), 1),
                         cmf_min=float(np.nanmin(np.r_[h.JA, h.JE])), cmf_max=float(np.nanmax(np.r_[h.JA, h.JE]))))
wfinfo = pd.DataFrame(rows)
print(wfinfo.to_string(index=False))
print("\nhemistat order: entry 2*(mouse-1) + hemi. Sum of azimuth-bin counts / hemistat pixel count:",
      np.round((wfinfo.sum_aN / wfinfo.hemistat_n).describe()[["min", "50%", "max"]].values, 2))
print("Bin centres step 5 deg in every hemisphere:",
      all(np.all(np.abs(np.diff(np.asarray(h.awx, float))) == 5) for m in M for h in m.Hemi))
print("Hemisphere 1 azimuth bins all >= 0:", all(np.min(m.Hemi[0].awx) >= 0 for m in M),
      "; hemisphere 2 bins mostly <= 0:", all(np.median(m.Hemi[1].awx) <= 0 for m in M))
print("exampleEcc / examplepRF:", wf["exampleEcc"].shape, "r-ecc", np.round([wf["exampleEcc"].min(), wf["exampleEcc"].max()], 1),
      "pRF FWHM", np.round([wf["examplepRF"].min(), wf["examplepRF"].max()], 1))
''', ["sanity"])

md(r'''
The 11 mice and 22 hemispheres match the bilaterally imaged mice of the paper (Fig. 1f, 1i, 1k).
Each pixel is counted about twice over the azimuth bins (sum of counts / pixels near 2), which fits
bins 10 deg wide placed every 5 deg (as the code's other binned plots, Fig. 2 and Fig. 1g, use);
the bins are taken as such. The order of `hemistat` (mouse by mouse, two hemispheres each) is
consistent with the pixel counts: the bins of hemisphere `q` of mouse `m` hold about twice
`hemistat(2(m-1)+q)`'s pixel count. Hemisphere 1 has positive azimuths, hemisphere 2 negative; the
file does not say which is left. pRF sizes are FWHM in degrees (40 to 120) and CMF is in mm2/deg2
(of order 1e-3), as the code's comments state.
''')

code(r'''
# Elevation-bin counts: the file's eN is identical to aN in every hemisphere.
w = focea.loadmat("FoceaPaper_WideFieldStats.mat")
same = [np.array_equal(h.aN, h.eN) for m in w["M"] for h in m.Hemi]
print("hemispheres with eN identical to aN:", sum(same), "of", len(same))
h = w["M"][0].Hemi[0]
print("Vincent hemisphere 1, elevation bins:", list(h.ewx))
print("  eN:", list(h.eN))
print("  E :", list(np.round(h.E, 1)))
print("Bins with a mean pRF size E but eN = 0:",
      sum(int(np.sum((np.asarray(h.eN) == 0) & np.isfinite(h.E))) for m in w["M"] for h in m.Hemi))
''', ["finding-elevation-counts-copied"])

code(r'''
# Variables the deposited figure code loads from FoceaPaper_WideFieldStats.mat but the file lacks.
w = focea.loadmat("FoceaPaper_WideFieldStats.mat")
needed = ["M", "hemistat", "exampleEcc", "examplepRF", "MegaA", "MegaE", "MegaP"]  # FoceaPaper_Figure1_Createfigure.m
print({v: (v in w) for v in needed})
names = [n for n, _ in focea.list_files()]
print("per-pixel wide-field maps (azimuth, elevation, size, r) of any mouse other than the example session:",
      [n for n in names if "WF" in n or "WideField" in n])
''', ["finding-widefield-pixels-missing"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/part2.py <<'PYEOF'
code(r'''
eph = focea.loadmat("RF_analysis_everything.mat")
tank = eph["RFTank"]
print("RF_analysis_everything.mat:", {k: getattr(v, "shape", None) for k, v in eph.items() if not k.startswith("__")})
ids = np.array([int(t.MouseID) for t in tank]); names = np.array([str(t.Name) for t in tank])
print("penetrations:", len(tank), "; MouseID values:", len(set(ids)), "; animal names:", len(set(names)))
print("params azimuth", np.round([eph["params"][:, 0].min(), eph["params"][:, 0].max()], 1),
      "elevation", np.round([eph["params"][:, 1].min(), eph["params"][:, 1].max()], 1),
      "sigma", np.round([eph["params"][:, 2].min(), eph["params"][:, 2].max()], 2), "(deg)")
print("RSQ range", np.round([eph["RSQ"].min(), eph["RSQ"].max()], 3), "; BRAT range", np.round([eph["BRAT"].min(), eph["BRAT"].max()], 2))
print("CSD reversal channels:", sorted(set(float(t.Reversal) for t in tank)))
print("check grid azimuth", np.round([eph["xcdout"].min(), eph["xcdout"].max()]), "elevation", np.round([eph["ycdout"].min(), eph["ycdout"].max()]),
      "(Methods: -64 to 16 and -22 to 66 deg)")
# Duplicate deposits: identical fit parameters in two penetrations
P = eph["params"].reshape(-1, eph["params"].shape[2])
dup = [(i, j) for i in range(P.shape[1]) for j in range(i + 1, P.shape[1]) if np.allclose(P[:, i], P[:, j])]
print("penetration pairs with identical fits:", dup)
s_all = focea.ephys_sites()
print(f"sites kept (r2 > 0.33, BVI < 1, eccentricity <= 50): {len(s_all['size'])} in {len(set(s_all['pen']))} penetrations of "
      f"{len(set(s_all['mouse']))} MouseIDs; {s_all['n_removed_ecc50']} removed for eccentricity > 50 (paper: 1794 sites, 89 penetrations, 28 mice)")
''', ["sanity"])

code(r'''
# MouseID and animal name disagree in the electrophysiology table
tank = focea.loadmat("RF_analysis_everything.mat")["RFTank"]
pairs = pd.DataFrame({"MouseID": [int(t.MouseID) for t in tank], "Name": [str(t.Name) for t in tank]}).drop_duplicates()
print("IDs with more than one name:"); print(pairs[pairs.MouseID.duplicated(keep=False)].sort_values("MouseID").to_string(index=False))
print("Names with more than one ID:"); print(pairs[pairs.Name.duplicated(keep=False)].sort_values("Name").to_string(index=False))
''', ["finding-ephys-mouse-ids"])

code(r'''
cells = focea.cells()
for i, m in enumerate(cells):
    print(f"M{i+1} {m['name']} {m['date']}: {len(m['azi'])} cells; azimuth {m['azi'].min():.1f}..{m['azi'].max():.1f}, "
          f"elevation {m['ele'].min():.1f}..{m['ele'].max():.1f}, RF FWHM {m['size'].min():.1f}..{m['size'].max():.1f} deg; "
          f"ROI x {m['x'].min():.0f}..{m['x'].max():.0f}, y {m['y'].min():.0f}..{m['y'].max():.0f} px; "
          f"nx {m['nx'].min():.2f}..{m['nx'].max():.2f}, ny {m['ny'].min():.2f}..{m['ny'].max():.2f} mm")
    d = np.hypot(m["x"] - m["x"][:, None], m["y"] - m["y"][:, None])[np.triu_indices(len(m["x"]), 1)]
    print(f"    cell pairs closer than 1 px: {(d < 1).sum()}; nx,ny span / (x,y span / 764 px per mm): "
          f"{np.ptp(np.hypot(m['nx'], m['ny'])):.2f} mm vs {np.ptp(np.hypot(m['x'], m['y'])) / focea.PX_PER_MM:.2f} mm")
print("Stimulus grid (Methods): -78 to 18 deg azimuth, -21 to 51 deg elevation.")
''', ["sanity"])

code(r'''
npl = focea.neuropil()
for i, m in enumerate(npl):
    ok = np.isfinite(m["azi"])
    print(f"M{i+1} {m['name']} {m['date']}: map {m['azi'].shape}, {ok.mean():.1%} pixels with data; azimuth {np.nanmin(m['azi']):.1f}..{np.nanmax(m['azi']):.1f}, "
          f"elevation {np.nanmin(m['ele']):.1f}..{np.nanmax(m['ele']):.1f}, size {np.nanmin(m['prf']):.1f}..{np.nanmax(m['prf']):.1f} deg; "
          f"same mouse and date as the cell file: {m['name'] == cells[i]['name'] and m['date'] == cells[i]['date']}")
''', ["sanity"])

code(r'''
hv = focea.load_table_mat("Focea_HigherAreas.mat")
hva, areanames = hv["hva"], [str(np.ravel(a)[0]) for a in np.ravel(hv["areanames"])]
print("Focea_HigherAreas.mat: table columns", list(hva.columns), "; area names", areanames)
print(hva.groupby("Area").agg(n=("RFsz", "size"), rEcc_min=("rEcc", "min"), rEcc_max=("rEcc", "max"),
                              RFsz_min=("RFsz", "min"), RFsz_max=("RFsz", "max")).rename(index=lambda a: areanames[int(a) - 1]).round(1).to_string())
print("Paper: LM n = 959, RL n = 505 (Fig. 6). The table has no mouse column.")
''', ["sanity"])

code(r'''
# The behavioural and eye-tracking data of Figs. 7 and 8 (Data availability: "All data are available ... at
# https://doi.org/10.25493/VKV1-X9C")
names = [n for n, _ in focea.list_files()]
words = ["behav", "lick", "go", "eye", "pupil", "imu", "head", "track", "acuity", "torsion", "flow"]
print("files whose name suggests behaviour or eye/head tracking:",
      [n for n in names if any(w in n.lower().replace("focea", "").replace("code/", "") for w in words)])
print("all data files:", [n for n in names if n.endswith(".mat")])
''', ["finding-behaviour-missing"])
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/part3.py <<'PYEOF'
md(r'''
## fig1b-prf-model-fit

> The Gaussian pRF model fits the wide-field responses to the 31 bar stimuli well; for an example
> pixel the correlation between model and data is 0.99.

The deposited example session (`Focea_ExampleWFData.mat`, one bilaterally imaged mouse) is fitted
with `Code/pRF_examplecode.m`'s procedure and the deposited predicted responses. The deposited
Gaussian set is the code's reduced one (112,744 Gaussians; the code says the paper used more than
300,000 and the Methods 376,431). The fit is exact (every Gaussian is tried), done in matrix form.
V1 is not delineated in the dataset. As a stand-in, the largest region of uniform field sign in
each hemisphere (Methods, Field-sign analysis, equation 8, smoothing 7 x 7 and 13 x 13, t = 0.3,
pixels with r < 0.75 removed) is taken as V1; the morphological steps of Garrett et al. are not
repeated, so this is an approximation, and the result is also given over all pixels.
''')

code(r'''
t0 = time.time()
fit = focea.fit_prf_example()
print(f"fitted {fit['r'].size} pixels against {fit['n_gauss']} Gaussians in {time.time() - t0:.0f} s; "
      f"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
r = fit["r"]
print(f"pixels with a fit (some non-negative gain): {np.isfinite(r).sum()}; with r >= 0.75: {(r >= 0.75).sum()}")
print("Pearson r over all fitted pixels: median %.3f, max %.4f" % (np.nanmedian(r), np.nanmax(r)))

def field_sign(azi, ele, rmap, thr=0.75, t=0.3):
    """Methods, Field-sign analysis: maps smoothed with a 7 x 7 window, gradient directions with a
    Sobel operator, sign = sin(angle(grad ele) - angle(grad azi)), pixels with r < 0.75 set to NaN,
    smoothed 13 x 13, thresholded at t = 0.3. NaNs are filled with 0 for the smoothing (a standard choice)."""
    a = ndimage.uniform_filter(np.nan_to_num(azi), 7); e = ndimage.uniform_filter(np.nan_to_num(ele), 7)
    ang = lambda z: np.arctan2(ndimage.sobel(z, 0), ndimage.sobel(z, 1))
    fs = np.sin(ang(e) - ang(a))
    fs[~(rmap >= thr)] = 0
    fs = ndimage.uniform_filter(fs, 13)
    out = np.zeros_like(fs); out[fs > t] = 1; out[fs < -t] = -1
    out[~(rmap >= thr)] = 0
    return out

fs = field_sign(fit["azi"], fit["ele"], r)
good = r >= 0.75
# Hemispheres: pixels with pRF azimuth >= 0 or < 0 (each hemisphere maps the opposite hemifield)
v1 = np.zeros_like(good)
rows = []
for hemi, side in [("positive azimuth", fit["azi"] >= 0), ("negative azimuth", fit["azi"] < 0)]:
    best = None
    for sgn in (1, -1):
        lab, n = ndimage.label((fs == sgn) & side & good)
        if n == 0:
            continue
        sizes = ndimage.sum(np.ones_like(lab), lab, index=np.arange(1, n + 1))
        k = int(np.argmax(sizes)) + 1
        if best is None or sizes[k - 1] > best[0]:
            best = (sizes[k - 1], sgn, lab == k)
    v1 |= best[2]
    rr = r[best[2]]
    rows.append(dict(hemisphere=hemi, field_sign=best[1], v1_pixels=int(best[0]), max_r=rr.max(), median_r=np.median(rr),
                     median_r_above_075=np.median(rr[rr >= 0.75])))
print(pd.DataFrame(rows).round(4).to_string(index=False))
j = np.nanargmax(np.where(v1, r, np.nan))
yv, pv = fit["Y"][:, j], fit["pred"].reshape(-1, 31)[j]
print(f"\nhighest-r V1 pixel: r = {r.ravel()[j]:.4f} (Pearson, H0 r = 0: p = {stats.pearsonr(pv, yv)[1]:.2g}); its pRF azimuth "
      f"{fit['azi'].ravel()[j]:.1f}, elevation {fit['ele'].ravel()[j]:.1f}, FWHM {fit['fwhm'].ravel()[j]:.1f} deg")
print(f"median r of V1 pixels above 0.75: {np.median(r[v1 & good]):.3f}; of all pixels above 0.75: {np.median(r[good]):.3f}")
fig, ax = plt.subplots(1, 5, figsize=(17, 3.2))
for a_, (k, lim) in zip(ax[:4], [("r", (0, 1)), ("azi", (-60, 60)), ("ele", (-40, 60)), ("fwhm", (20, 120))]):
    im = a_.imshow(np.where(good | (k == "r"), fit[k], np.nan), vmin=lim[0], vmax=lim[1], cmap="jet"); a_.set_title(k); plt.colorbar(im, ax=a_)
ax[1].contour(v1, [0.5], colors="k", linewidths=0.8)
ax[3].contour(v1, [0.5], colors="k", linewidths=0.8)
ax[4].bar(range(1, 32), yv, color="k"); ax[4].plot(range(1, 32), pv, "r.", ms=8); ax[4].set_title("best V1 pixel")
plt.tight_layout(); plt.show()
print("plotted maps: r 0..1 and sizes", np.round([np.nanmin(fit['fwhm'][good]), np.nanmax(fit['fwhm'][good])], 1),
      "inside axes 20..120; azimuth outside -60..60:", int((np.abs(fit['azi'][good]) > 60).sum()), "pixels")
''', ["claim:fig1b-prf-model-fit"])

md(r'''
## fig1d-prf-size-range

> Wide-field pRF sizes range from about 40 deg to over 100 deg FWHM, much larger than single-cell RFs.

Only one session's pixels can be fitted, and one more hemisphere's thresholded pixels are deposited
(`examplepRF`, the Fig. 1h example). The criterion's two readings (1st to 99th and 5th to 95th
percentile of thresholded pixels) are applied to the fitted session (both hemispheres) and to the
deposited example hemisphere; the binned per-hemisphere means of all 22 hemispheres are shown as
a reference (bin means are narrower than pixel ranges).
''')

code(r'''
sizes = {"example session, r >= 0.75 (fitted here)": fit["fwhm"][good],
         "example session, V1 stand-in, r >= 0.75": fit["fwhm"][v1 & good],
         "deposited example hemisphere (examplepRF)": np.ravel(wf["examplepRF"])}
rows = []
for k, v in sizes.items():
    p = np.percentile(v, [1, 5, 95, 99])
    rows.append(dict(pixels=k, n=len(v), min=v.min(), p1=p[0], p5=p[1], p95=p[2], p99=p[3], max=v.max()))
print(pd.DataFrame(rows).round(1).to_string(index=False))
binned = np.concatenate([np.r_[h.A[np.asarray(h.aN) > 10]] for m in M for h in m.Hemi])
print(f"\nbinned azimuth means (aN > 10) over 22 hemispheres: {np.nanmin(binned):.1f} to {np.nanmax(binned):.1f} deg")
print("Criterion: low end within 36..44 and high end above 90 under one reading.")
for k, v in sizes.items():
    for lab, (lo, hi) in [("1-99", (1, 99)), ("5-95", (5, 95))]:
        a, b = np.percentile(v, [lo, hi])
        print(f"  {k}, {lab}: {a:.1f} to {b:.1f} -> low in range {36 <= a <= 44}, high > 90 {b > 90}")
''', ["claim:fig1d-prf-size-range"])
PYEOF
cd $TMPDIR/gen && cat > run_parts.py <<'EOF'
import sys
exec(open("part1.py").read())
for p in sys.argv[1:]: exec(open(p).read())
src = "\n\n".join(s for t, s, tags in CELLS if t == "code")
open("test_script.py","w").write(src.replace("plt.show()", "plt.close('all')"))
EOF
. ../dev/bin/activate && python run_parts.py part2.py part3.py && cd entries/beest-2019 && MPLBACKEND=Agg python $TMPDIR/gen/test_script.py 2>&1 | tail -80
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/gen/test_script.py", line 13, in <module>
    import focea
ModuleNotFoundError: No module named 'focea'
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/gen/test_script.py 2>&1 | tail -90
```

```
dataset 10.25493/VKV1-X9C version v1 kg id 1e311509-1dba-437b-b9bf-396ab6ccb553
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
    ...<5 lines>...
    )
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/fsspec/implementations/http.py", line 865, in _file_info
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
    ...<5 lines>...
    )
aiohttp.client_exceptions.ClientResponseError: 500, message='Internal Server Error', url='https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553?limit=500'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/fsspec/core.py", line 105, in __enter__
    f = self.fs.open(self.path, mode=mode)
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
p="focea.py"; s=open(p).read()
s=s.replace('''    import json
    with fsspec.open(f"{BASE}?limit=500", "rb") as f:
        objs = json.load(f)["objects"]
    return [(o["name"], o["bytes"]) for o in objs]''','''    import requests
    objs = requests.get(BASE, params={"limit": 500}, timeout=120).json()["objects"]
    return [(o["name"], o["bytes"]) for o in objs]''')
s=s.replace('''    with fsspec.open(f"{BASE}/{name}", "rb") as f:
        return f.read()''','''    from urllib.parse import quote
    for attempt in range(4):
        try:
            with fsspec.open(f"{BASE}/{quote(name)}", "rb") as f:
                return f.read()
        except Exception:
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))''')
s=s.replace("import builtins\nimport io\n","import builtins\nimport io\nimport time\n")
s=s.replace('''KG_ID = "1e311509''','''DATASET = "vkv1-x9c"  # the registry's identifier (EBRAINS:VKV1-X9C)
KG_ID = "1e311509''')
open(p,"w").write(s)
EOF
MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/gen/test_script.py 2>&1 | tail -90
```

```
dataset 10.25493/VKV1-X9C version v1 kg id 1e311509-1dba-437b-b9bf-396ab6ccb553
Traceback (most recent call last):
  File "/tmp/claude-1001/gen/test_script.py", line 26, in <module>
    files = focea.list_files()
  File "entries/beest-2019/focea.py", line 31, in list_files
    objs = requests.get(BASE, params={"limit": 500}, timeout=120).json()["objects"]
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
KeyError: 'objects'
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python -c "
import requests; r=requests.get('https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553',params={'limit':500}); print(r.status_code, r.text[:300])
r=requests.get('https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553?limit=500'); print(r.status_code, r.text[:100])"
```

```
500 {"status_code":500,"detail":"Error accessing KG"}
500 {"status_code":500,"detail":"Error accessing KG"}
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
p="focea.py"; s=open(p).read()
s=s.replace('''    objs = requests.get(BASE, params={"limit": 500}, timeout=120).json()["objects"]''','''    for attempt in range(6):  # the proxy sometimes answers 500 ("Error accessing KG") for a while
        r = requests.get(BASE, params={"limit": 500}, timeout=120)
        if r.ok:
            break
        time.sleep(20 * (attempt + 1))
    r.raise_for_status()
    objs = r.json()["objects"]''')
open(p,"w").write(s)
EOF
sleep 30; python -c "
import requests; r=requests.get('https://data-proxy.ebrains.eu/api/v1/public/datasets/1e311509-1dba-437b-b9bf-396ab6ccb553',params={'limit':500}); print(r.status_code, r.text[:100])
import sys; sys.path.insert(0,'.'); import focea; print(len(focea.read_bytes('Code/resslidefit.m')))"
```

```
200 {"objects":[{"hash":"d41d8cd98f00b204e9800998ecf8427e","last_modified":"2025-02-28T14:10:21","bytes"
754
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/gen/test_script.py 2>&1 | tail -100; date -u
```

```
Jules     2       3   -75..5  -25..55    5220        3031      52.7     117.5 0.000304 0.001937
         Zed     1       3    5..85  -25..55    4326        2163      65.2      94.1 0.000447 0.001969
         Zed     2       3   -75..5  -25..55    4125        2423      70.0     112.4 0.000230 0.001389
      Grumpy     1       3    5..85  -25..55    8670        4335      58.5     111.3 0.000506 0.002139
      Grumpy     2       3   -75..5  -25..55    6801        3927      67.5     119.0 0.000741 0.002591
       Happy     1       3    5..85  -25..55   10522        5261      48.1     116.0 0.001256 0.002402
       Happy     2       3   -75..5  -25..55    9073        4612      53.8     107.0 0.000897 0.002098
CaptainKoons     1       3    5..85  -25..55    5534        2767      48.1      95.0 0.001060 0.002473
CaptainKoons     2       3   -75..5  -25..55    5548        2774      50.8     100.7 0.000460 0.002187
 WinstonWolf     1       3    5..85  -25..55    6109        3055      52.4     113.0 0.000615 0.002179
 WinstonWolf     2       3   -75..5  -25..55    5806        2903      58.6      89.0 0.000585 0.001726
       Kiara     1       3    5..85  -25..55    8878        4439      42.1     115.0 0.000614 0.002316
       Kiara     2       3   -75..5  -25..55    7284        3642      53.4      97.1 0.000949 0.002545
     Lumiere     1       3    5..85  -25..55    5884        2942      49.3      80.0 0.001742 0.002605
     Lumiere     2       3   -75..5  -25..55    5864        2932      49.0      92.6 0.000883 0.002421
 MickeyMouse     1       3    5..85  -25..55    6594        3297      34.7     105.9 0.000455 0.002461
 MickeyMouse     2       3   -75..5  -25..55    7070        3535      37.6      65.0 0.001714 0.002711

hemistat order: entry 2*(mouse-1) + hemi. Sum of azimuth-bin counts / hemistat pixel count: [1.7 2.  2. ]
Bin centres step 5 deg in every hemisphere: True
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/part4.py <<'PYEOF'
md(r'''
## fig1d-small-prf-region (blocked)

> The pRF size maps show an organized gradient, with a distinct region of small pRFs centred on
> the lateral border of V1 and extending into LM, AL and RL ... seen in both hemispheres of all
> imaged mice.

Blocked, `data_missing`. The criterion needs, per hemisphere of every imaged mouse, the thresholded
pRF size map and the field-sign area borders of V1, LM, AL and RL. The dataset holds per-pixel data
for one session only (fitted above), no area maps for any mouse, and none of the 17 unilaterally
imaged mice. The maps of the one session are shown in the fig1b-prf-model-fit section.

## fig1fg-smallest-at-focea

> When V1 pRF sizes are binned by azimuth and elevation, pRFs are smallest at azimuth 0 deg
> (straight ahead) and elevation 20 deg, and grow with distance from that point (the focea).

The deposited per-hemisphere bins (`M.Hemi.A`, `E`, 22 hemispheres) are averaged across
hemispheres as in `FoceaPaper_Figure1_Createfigure.m` (bins with more than 10 pixels, bins with
more than 3 contributing hemispheres). The file does not say the bins are V1 pixels; the code
labels them Fig. 1f, whose legend says V1. Only the deposited binning (10 deg windows every 5 deg)
can be run; the 5 deg reading of the criterion needs the pixels, which are not deposited. The
elevation counts `eN` are copies of the azimuth counts (data check), so the code's `eN > 10` rule
is shown and, as a variant, every bin with a value.
''')

code(r'''
def across_mice(key, wkey, nkey, use_counts=True):
    rows = []
    for i, m in enumerate(M):
        for q, h in enumerate(m.Hemi):
            x, v, n = np.asarray(getattr(h, wkey), float), np.asarray(getattr(h, key), float), np.asarray(getattr(h, nkey), float)
            keep = (n > 10) if use_counts else np.isfinite(v)
            for xx, vv in zip(x[keep], v[keep]):
                rows.append(dict(mouse=m.MouseName, hemi=q + 1, bin=xx, value=vv))
    d = pd.DataFrame(rows)
    g = d.groupby("bin").value.agg(["mean", lambda s: s.notna().sum(), "min", "max"]).rename(columns={"<lambda_0>": "n_hemi"})
    return d, g

_, ga = across_mice("A", "awx", "aN")
ga = ga[ga.n_hemi > 3]
_, ge = across_mice("E", "ewx", "eN")
ge = ge[ge.n_hemi > 3]
_, ge2 = across_mice("E", "ewx", "eN", use_counts=False)
ge2 = ge2[ge2.n_hemi > 3]
print("pRF size (FWHM, deg) by azimuth bin, mean over hemispheres:"); print(ga.round(1).T.to_string())
print("\nby elevation bin (code: eN > 10):"); print(ge.round(1).T.to_string())
print("\nby elevation bin (variant: every bin with a value):"); print(ge2.round(1).T.to_string())
amin, emin, emin2 = ga["mean"].idxmin(), ge["mean"].idxmin(), ge2["mean"].idxmin()
print(f"\nazimuth bin of smallest mean size: {amin:+.0f} deg ({ga['mean'].min():.1f}); within 10 of 0: {abs(amin) <= 10}")
print(f"elevation bin of smallest mean size: {emin:+.0f} deg ({ge['mean'].min():.1f}) code rule; {emin2:+.0f} deg variant; within 10 of 20: {abs(emin - 20) <= 10}, {abs(emin2 - 20) <= 10}")
pos, neg = ga[ga.index > 0], ga[ga.index < 0]
print(f"smallest on each side: positive azimuths at {pos['mean'].idxmin():+.0f} ({pos['mean'].min():.1f}), negative at {neg['mean'].idxmin():+.0f} ({neg['mean'].min():.1f})")
# per hemisphere
per = []
for m in M:
    for q, h in enumerate(m.Hemi):
        ka, ke = np.asarray(h.aN) > 10, np.isfinite(h.E)
        per.append(dict(mouse=m.MouseName, hemi=q + 1, azi_min=float(np.asarray(h.awx)[ka][np.nanargmin(np.asarray(h.A)[ka])]),
                        ele_min=float(np.asarray(h.ewx)[ke][np.nanargmin(np.asarray(h.E)[ke])])))
per = pd.DataFrame(per)
print("\nper hemisphere, bin of smallest size:"); print(per.to_string(index=False))
print(f"hemispheres with azimuth minimum within 10 of 0: {(per.azi_min.abs() <= 10).sum()} of 22; elevation minimum within 10 of 20: {((per.ele_min - 20).abs() <= 10).sum()} of 22")
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
ax[0].plot(ga.index, ga["mean"], "k-o"); ax[0].set_xlabel("azimuth bin (deg)"); ax[0].set_ylabel("pRF FWHM (deg)")
ax[1].plot(ge2.index, ge2["mean"], "k-o"); ax[1].set_xlabel("elevation bin (deg)")
plt.tight_layout(); plt.show()
''', ["claim:fig1fg-smallest-at-focea"])

md(r'''
## fig1hi-prf-size-linear-in-r-eccentricity

> pRF size in V1 is linearly related to r-eccentricity ...; the linear model fits well (r2 above
> 0.9 in left and right V1) with an average slope of 0.78 deg of pRF size per deg across 22
> hemispheres.

The per-pixel data exist for one hemisphere only (`exampleEcc`, `examplepRF`). For the 22
hemispheres the file holds the authors' per-hemisphere regression of pRF size on r-eccentricity
(`hemistat`, MATLAB `regstats`, ordinary least squares). The example hemisphere is refitted here to
show that `hemistat(1)` is that regression; the slopes of the other 21 are read from the file, not
recomputed. The Methods' weighted fit (squared errors weighted by 1 / r-eccentricity, minimised
with fminsearch) can only be run on the example hemisphere; it is solved here exactly as weighted
least squares, which has the same minimum. The r2 reading (a), on the across-mouse binned
surface, needs the pooled pixels (`MegaA`, `MegaE`, `MegaP`), which are not deposited; reading
(b), per pixel per hemisphere, is `hemistat.rsquare`.
''')

code(r'''
ex_ecc, ex_prf = np.ravel(wf["exampleEcc"]), np.ravel(wf["examplepRF"])
o = focea.ols(ex_prf, ex_ecc)
print(f"example hemisphere refitted (OLS): slope {o.params[1]:.4f}, intercept {o.params[0]:.2f}, r2 {o.rsquared:.4f}, p {o.pvalues[1]:.2g}, n {len(ex_ecc)}")
print(f"hemistat(1):                       slope {hemistat[0].tstat.beta[1]:.4f}, intercept {hemistat[0].tstat.beta[0]:.2f}, r2 {hemistat[0].rsquare:.4f}")
wls = sm.WLS(ex_prf, sm.add_constant(ex_ecc), weights=1 / ex_ecc).fit()
print(f"example hemisphere, Methods weighted fit (weights 1/r-ecc): G = {wls.params[1]:.4f}, c = {wls.params[0]:.2f}")
hs = pd.DataFrame([dict(mouse=M[i // 2].MouseName, hemi=i % 2 + 1, slope=h.tstat.beta[1], intercept=h.tstat.beta[0], r2=h.rsquare,
                        n=int(h.tstat.dfe) + 2) for i, h in enumerate(hemistat)])
print(hs.round(3).to_string(index=False))
print(f"\nmean slope over 22 hemispheres (OLS, deposited): {hs.slope.mean():.3f} (SD {hs.slope.std():.3f}, range {hs.slope.min():.3f} to {hs.slope.max():.3f}); expected 0.78 +- 0.078")
print("mean r2 per pixel, hemisphere 1 (positive azimuths): %.3f; hemisphere 2 (negative azimuths): %.3f; all 22: %.3f" %
      (hs[hs.hemi == 1].r2.mean(), hs[hs.hemi == 2].r2.mean(), hs.r2.mean()))
print("hemispheres with per-pixel r2 > 0.9:", int((hs.r2 > 0.9).sum()), "of 22; > 0.81:", int((hs.r2 > 0.81).sum()))
''', ["claim:fig1hi-prf-size-linear-in-r-eccentricity"])

md(r'''
## fig1-minimum-fit-location (blocked)

Blocked, `data_missing`. All three readings need the pooled V1 pixels of each side (readings a
and b) or the across-mouse azimuth by elevation surface (reading c). The figure code builds them
from `MegaA`, `MegaE` and `MegaP`, which `FoceaPaper_WideFieldStats.mat` does not hold; the file
holds only one-dimensional bins.

## figs3a-higher-areas-larger-same-centre (blocked)

Blocked, `data_missing`. No wide-field pixel data or area maps of LM, RL or PM are deposited for
the bilaterally imaged mice.

## fig1jk-cmf-vertical-meridian

> Cortical magnification is highest near the vertical meridian (azimuth 0 deg) and raised in
> binocular regions (azimuth below 30 deg), but there is no increase in cortical magnification at
> 20 deg elevation, where pRFs are smallest.

The file holds CMF from the Jacobian of the maps (`JA`, `JE`, mm2/deg2; the code calls it "Cortical
Magnification (jacobian)"), binned as the pRF sizes. That is reading (a) of the criterion; reading
(b) needs pixel maps and is not run. Bins as in the code (more than 10 pixels; across-mouse mean
over bins with more than 3 hemispheres).
''')

code(r'''
_, gja = across_mice("JA", "awx", "aN"); gja = gja[gja.n_hemi > 3]
_, gje = across_mice("JE", "ewx", "eN"); gje = gje[gje.n_hemi > 3]
_, gje2 = across_mice("JE", "ewx", "eN", use_counts=False); gje2 = gje2[gje2.n_hemi > 3]
print("CMF (1e-3 mm2/deg2) by azimuth bin:"); print((gja[["mean", "min", "max"]] * 1e3).round(2).T.to_string())
print("CMF by elevation bin (code rule eN > 10):"); print((gje[["mean"]] * 1e3).round(2).T.to_string())
print("CMF by elevation bin (every bin with a value):"); print((gje2[["mean"]] * 1e3).round(2).T.to_string())
rows = []
for m in M:
    for q, h in enumerate(m.Hemi):
        k = (np.asarray(h.aN) > 10) & np.isfinite(h.JA)
        x, v = np.abs(np.asarray(h.awx, float)[k]), np.asarray(h.JA)[k]
        rows.append(dict(mouse=m.MouseName, hemi=q + 1, bino=v[x < 30].mean(), mono=v[x > 30].mean(), azi_of_max=float(np.asarray(h.awx)[k][np.argmax(v)])))
cm = pd.DataFrame(rows)
cm["bino_gt_mono"] = cm.bino > cm.mono
print((cm.assign(bino=cm.bino * 1e3, mono=cm.mono * 1e3)).round(3).to_string(index=False))
n_gt = int(cm.bino_gt_mono.sum())
print(f"\nhemispheres with mean CMF at |azimuth| < 30 above that at > 30: {n_gt} of 22 (median ratio {np.median(cm.bino / cm.mono):.2f})")
amax = gja["mean"].idxmax(); emax = gje["mean"].idxmax(); emax2 = gje2["mean"].idxmax()
print(f"azimuth bin of greatest across-mouse CMF: {amax:+.0f} deg (within 15 of 0: {abs(amax) <= 15})")
print(f"elevation bin of greatest across-mouse CMF: {emax:+.0f} deg code rule, {emax2:+.0f} deg variant (not within 10 of 20: {abs(emax - 20) > 10}, {abs(emax2 - 20) > 10})")
print(f"CMF at elevation bin 20 vs the bins at 0 and 40 (variant): {gje2.loc[20, 'mean']*1e3:.2f} vs {gje2.loc[0, 'mean']*1e3:.2f}, {gje2.loc[40, 'mean']*1e3:.2f}")
''', ["claim:fig1jk-cmf-vertical-meridian"])

md(r'''
## figs3b-binocularity-poor-predictor (blocked)

Blocked, `data_missing`. The binocular and full models need each pixel's azimuth, which is not
deposited for any of the 22 hemispheres (the example hemisphere has r-eccentricity and pRF size
only). The focea model alone can be read from `hemistat` (above): its mean per-pixel r2 over the
22 hemispheres is printed in the fig1hi section.

## figs4-not-due-to-morphing (blocked)

Blocked, `data_missing`. The sessions with the mouse rotated 16.6 deg relative to the screen are
not in the dataset, and the standard sessions exist only as bins and regression summaries.
''')
PYEOF
cat > $TMPDIR/gen/part5.py <<'PYEOF'
md(r'''
## fig2c-ephys-weak-slope

> Multi-unit RF size in V1 rises only weakly with r-eccentricity, much more shallowly than
> wide-field pRF size, though significantly (beta 0.038, r2 0.009, p < 0.001; 1794 sites in 89
> penetrations in 28 mice).

Sites kept by r2 > 0.33 and BVI < 1 (Methods, Electrophysiology) and, as `FoceaPaper_Figure2_Createfigure.m`
does, sites whose RF eccentricity from [0, 0] exceeds 50 deg are removed (a step the Methods do not
state; it is what gives the paper's 1794). RF size = fitted sigma x FWHM (code). Ordinary least
squares over sites.
''')

code(r'''
s = focea.ephys_sites()
o = focea.ols(s["size"], s["recc"])
print(f"sites {len(s['size'])}, penetrations {len(set(s['pen']))}, MouseIDs {len(set(s['mouse']))}")
print(f"slope {o.params[1]:.4f} (SE {o.bse[1]:.4f}), intercept {o.params[0]:.2f}, r2 {o.rsquared:.4f}, p {o.pvalues[1]:.2g}")
print(f"RF FWHM range {s['size'].min():.1f} to {s['size'].max():.1f} deg; r-ecc range {s['recc'].min():.1f} to {s['recc'].max():.1f}")
pm = []
for mid in sorted(set(s["mouse"])):
    k = s["mouse"] == mid
    if k.sum() > 2:
        oo = focea.ols(s["size"][k], s["recc"][k]); pm.append(dict(mouse=mid, n=int(k.sum()), slope=oo.params[1], p=oo.pvalues[1]))
pm = pd.DataFrame(pm)
print("\nper MouseID:"); print(pm.round(4).to_string(index=False))
print(f"per-mouse slopes: median {pm.slope.median():.3f}, positive in {(pm.slope > 0).sum()} of {len(pm)}")
# without the code's eccentricity cut
d = focea.loadmat("RF_analysis_everything.mat")
k = (d["RSQ"] > 0.33) & (d["BRAT"] < 1)
az, el, sz = d["params"][:, 0][k], d["params"][:, 1][k], d["params"][:, 2][k] * focea.FWHM
o2 = focea.ols(sz, focea.r_ecc(az, el))
print(f"\nvariant without the eccentricity <= 50 cut: n {k.sum()}, slope {o2.params[1]:.4f}, r2 {o2.rsquared:.4f}, p {o2.pvalues[1]:.2g}")
''', ["claim:fig2c-ephys-weak-slope"])

md(r'''
## fig2c-rf-size-below-30

> Despite the slight increase with eccentricity, the average multi-unit RF size at the larger
> eccentricities stays below 30 deg.

Sites as above, 5 deg bins of r-eccentricity (criterion).
''')

code(r'''
edges = np.arange(0, 75, 5)
b = pd.DataFrame({"bin": pd.cut(s["recc"], edges, right=False), "size": s["size"]}).groupby("bin", observed=True)["size"].agg(["count", "mean", "std"])
b["lo"] = [iv.left for iv in b.index]
print(b.round(2).to_string())
big = b[(b.lo >= 30) & (b["count"] >= 10)]
print(f"\n(a) bins at or above 30 deg with >= 10 sites: {len(big)}; largest mean {big['mean'].max():.2f}; all below 30: {(big['mean'] < 30).all()}")
top3 = big.tail(3)
print(f"(b) largest three such bins {list(top3.lo)}: means {list(top3['mean'].round(2))}; all below 30: {(top3['mean'] < 30).all()}")
print(f"largest bin mean of any bin: {b['mean'].max():.2f} (n = {int(b.loc[b['mean'].idxmax(), 'count'])})")
''', ["claim:fig2c-rf-size-below-30"])

md(r'''
## fig2d-layers-similar-slopes

> The slope of RF size on r-eccentricity is significant within each laminar compartment
> (superficial, layer 4, deep) and does not differ significantly among them.

Compartments as in `FoceaPaper_Figure2_Createfigure.m`, around the CSD reversal channel r:
channels 1 to r-1 (superficial), r to r+4 (layer 4), r+5 to 32 (deep). The criterion takes the
sites of fig2c (r2 > 0.33). The code's Fig. 2d uses r2 > 0.3, shown as a variant. The ANCOVA tests
the layer by r-eccentricity interaction (separate-slopes model against parallel lines, as MATLAB
`aoctool`).
''')

code(r'''
def layer_analysis(rthresh):
    rows, parts = [], []
    for L in ["superficial", "L4", "deep"]:
        sl = focea.ephys_sites(rthresh=rthresh, layer=L)
        oo = focea.ols(sl["size"], sl["recc"])
        rows.append(dict(layer=L, n=len(sl["size"]), slope=oo.params[1], p=oo.pvalues[1]))
        parts.append(pd.DataFrame({"size": sl["size"], "recc": sl["recc"], "layer": L}))
    d = pd.concat(parts)
    full = smf.ols("size ~ recc * C(layer)", d).fit(); red = smf.ols("size ~ recc + C(layer)", d).fit()
    F, p, df = full.compare_f_test(red)
    return pd.DataFrame(rows), F, p, int(full.df_resid), len(d)
for th, lab in [(0.33, "criterion, r2 > 0.33"), (0.3, "code variant, r2 > 0.3")]:
    tab, F, p, dfe, n = layer_analysis(th)
    print(f"{lab}: {n} sites"); print(tab.round(4).to_string(index=False))
    print(f"  ANCOVA interaction: F(2, {dfe}) = {F:.2f}, p = {p:.3f}; every layer slope positive with p < 0.05: {bool(((tab.slope > 0) & (tab.p < 0.05)).all())}\n")
print("Paper (Fig. 2d): n 1003, 337, 452; slopes 0.032, 0.094, 0.057; ANCOVA F(2,1786) = 3, p = 0.05")
''', ["claim:fig2d-layers-similar-slopes"])
PYEOF
cd $TMPDIR/gen && . ../dev/bin/activate && python - <<'EOF'
exec(open("part1.py").read()); exec(open("part2.py").read())
n0=len(CELLS)
exec(open("part4.py").read()); exec(open("part5.py").read())
pre = "\n\n".join(s for t,s,tags in CELLS[:n0] if t=="code" and ("sanity" in tags and "wf =" in s or "import" in s))
src = pre + "\n\n" + "\n\n".join(s for t, s, tags in CELLS[n0:] if t == "code")
open("test_script.py","w").write(src.replace("plt.show()", "plt.close('all')"))
EOF
cd entries/beest-2019 && MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/gen/test_script.py 2>&1 | grep -v "^ *[A-Za-z]* *[12] *[0-9]" | tail -120
```

```
FoceaPaper_WideFieldStats.mat variables: ['M', 'exampleEcc', 'examplepRF', 'hemistat']
mice in M: 11 ['Vincent', 'Marsellus', 'Jules', 'Zed', 'Grumpy', 'Happy', 'CaptainKoons', 'WinstonWolf', 'Kiara', 'Lumiere', 'MickeyMouse']
hemispheres in hemistat: 22
fields of M.Hemi: ['A', 'As', 'JA', 'JAs', 'awx', 'aN', 'E', 'Es', 'JE', 'JEs', 'ewx', 'eN', 'J', 'Js', 'jwx', 'jN']
       mouse  hemi  smfact azi_bins ele_bins  sum_aN  hemistat_n  size_min  size_max  cmf_min  cmf_max

hemistat order: entry 2*(mouse-1) + hemi. Sum of azimuth-bin counts / hemistat pixel count: [1.7 2.  2. ]
Bin centres step 5 deg in every hemisphere: True
Hemisphere 1 azimuth bins all >= 0: True ; hemisphere 2 bins mostly <= 0: True
exampleEcc / examplepRF: (3227,) r-ecc [ 9.4 77.6] pRF FWHM [ 51.5 108.5]
pRF size (FWHM, deg) by azimuth bin, mean over hemispheres:
bin     -75.0  -70.0  -65.0  -60.0  -55.0  -50.0  -45.0  -40.0  -35.0  -30.0  -25.0  -20.0  -15.0  -10.0   5.0    10.0   15.0   20.0   25.0   30.0   35.0   40.0   45.0   50.0   55.0   60.0   65.0   70.0   75.0
n_hemi    9.0   10.0   10.0   10.0   10.0   10.0   10.0   11.0   11.0   11.0   11.0   11.0   11.0    8.0    4.0   10.0   10.0   11.0   11.0   11.0   11.0   11.0   11.0   10.0   10.0    9.0    9.0    7.0    7.0
min      79.8   80.3   79.9   76.2   74.5   71.9   69.3   59.6   57.6   53.0   51.5   49.2   46.0   40.4   34.7   38.7   41.0   47.9   54.3   57.5   58.9   62.4   66.3   74.0   78.3   82.1   84.0   90.8   91.5

by elevation bin (code: eN > 10):
bin     -25.0  -20.0  -15.0  -10.0  -5.0    0.0    5.0    10.0   15.0   20.0   25.0   30.0   35.0   40.0   45.0   50.0
mean     93.8   94.3   87.9   82.2   77.4   75.3   72.6   68.4   65.7   64.9   66.2   68.8   73.1   79.2   83.1   87.7
n_hemi    6.0   11.0   15.0   17.0   19.0   19.0   20.0   21.0   22.0   22.0   22.0   22.0   22.0   16.0   10.0    4.0
min      76.2   75.8   72.5   70.8   61.0   58.0   56.0   50.4   48.2   44.9   43.8   44.7   39.8   57.6   47.0   78.3
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
p="focea.py"; s=open(p).read()
old='''        r = int(np.ceil(tank[t].Reversal))
        chans = np.arange(1, 33)
        comp = np.where(chans < r, 0, np.where(chans <= r + 4, 1, 2))
'''
new='''        r = float(tank[t].Reversal)
        chans = np.arange(1, 33)
        # The code's channel ranges, with MATLAB colon steps from a possibly fractional reversal r
        # and ceil(): superficial 1:(r-1), layer 4 ceil(r:(r+4)), deep ceil((r+5):32). With r = 11.5
        # this gives 1..10, 12..16 and 17..32: channel 11 belongs to no compartment.
        sup = np.arange(1, r - 1 + 1e-9)
        l4 = np.ceil(np.arange(r, r + 4 + 1e-9))
        deep = np.ceil(np.arange(r + 5, 32 + 1e-9))
        comp = np.full(32, -1)
        comp[np.isin(chans, sup)] = 0
        comp[np.isin(chans, l4)] = 1
        comp[np.isin(chans, deep)] = 2
'''
assert old in s; s=s.replace(old,new)
s=s.replace("""    layer=None: None for all channels; 'superficial', 'L4', 'deep'
    use the code's compartments around the CSD reversal channel r: 1..r-1, r..r+4, r+5..32.""","""    layer=None: None for all channels; 'superficial', 'L4', 'deep'
    use the code's compartments around the CSD reversal channel r: 1..r-1, r..r+4, r+5..32
    (see below for fractional r).""")
open(p,"w").write(s)
EOF
grep -n "layer" focea.py | head; PYTHONPATH=. python -c "
import focea
for th in [0.33,0.3]:
  print([len(focea.ephys_sites(rthresh=th, layer=L)['size']) for L in ['superficial','L4','deep']])"
```

```
98:def ephys_sites(rthresh=0.33, bthresh=1.0, layer=None):
100:    r2 > rthresh (0.33, Methods, Electrophysiology; the code's layer analysis uses 0.3) and BVI < 1
102:    the fitted sigma times FWHM (code). layer: None for all channels; 'superficial', 'L4', 'deep'
104:    Returns a dict of arrays: azi, ele, size, recc, pen, mouse, layer."""
107:    out = {k: [] for k in ["azi", "ele", "size", "pen", "mouse", "layer"]}
112:        # and ceil(): superficial 1:(r-1), layer 4 ceil(r:(r+4)), deep ceil((r+5):32). With r = 11.5
122:        if layer is not None:
123:            keep &= comp == {"superficial": 0, "L4": 1, "deep": 2}[layer]
130:        out["layer"].append(comp[keep])
[1000, 334, 449]
[1003, 337, 452]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/part6.py <<'PYEOF'
md(r'''
## figs5a-2p-cell-rf-size-flat

> In the V1 two-photon data there is no obvious relationship between the RF size of individual
> cells and their RF azimuth, elevation or r-eccentricity.

The cells of `Focea_cellData.mat` (357, 826 and 558 cells in M1 to M3). The file holds only cells
with an RF; whether they are exactly the cells passing r2 > 0.33, BVI < 1 and a positive response
cannot be checked, as the file holds no r2 or BVI. RF size = stored sigma x FWHM (code).
''')

code(r'''
rows = []
for i, m in enumerate(cells):
    rec = focea.r_ecc(m["azi"], m["ele"])
    for nm, X in [("azimuth", m["azi"]), ("elevation", m["ele"]), ("r-eccentricity", rec)]:
        oo = focea.ols(m["size"], X)
        rows.append(dict(mouse=f"M{i+1}", n=len(X), predictor=nm, slope=oo.params[1], p=oo.pvalues[1], r2=oo.rsquared))
t5 = pd.DataFrame(rows)
print(t5.round(4).to_string(index=False))
for nm, g in t5.groupby("predictor", sort=False):
    sig_pos, sig_neg = ((g.slope > 0) & (g.p < 0.05)).sum(), ((g.slope < 0) & (g.p < 0.05)).sum()
    print(f"{nm}: significant positive in {sig_pos}, significant negative in {sig_neg} of 3 mice; consistent in all three: {max(sig_pos, sig_neg) == 3}")
rr = t5[t5.predictor == "r-eccentricity"]
print(f"largest |r-eccentricity slope|: {rr.slope.abs().max():.3f} (bound 0.2)")
''', ["claim:figs5a-2p-cell-rf-size-flat"])

md(r'''
## fig4c-cmf-azimuth-elevation

> In V1 two-photon data, magnification along azimuth varies by a factor of two, from about 0.01
> mm/deg in the periphery to 0.02 to 0.03 mm/deg in the binocular zone, while along elevation it
> is roughly constant at about 0.04 mm/deg.

Cell-body positions along the azimuth- and elevation-encoding directions are the file's `nx`, `ny`
(mm), already rotated and centred by the authors; the rotation (two readings in the criterion)
cannot be redone, as the file does not hold the unrotated foceal origin, so only the deposited
rotation is used. Equation 13 in the code's form, x = sign(v) exp(log(|v| / a) / b), fitted by
least absolute residuals (Methods), elevation centred at 20 deg (code: `Ele - 20`). CMF = difference
of the fit at 5 deg steps / 5 (azimuth -60 to 20, elevation -30 to 30). The code fits elevation by
least squares; that is shown as a variant.
''')

code(r'''
ipa, ipe = np.arange(-60, 21, 5), np.arange(-50, 11, 5)
mpa, mpe = (ipa[:-1] + ipa[1:]) / 2, (ipe[:-1] + ipe[1:]) / 2 + 20
cmf_a, cmf_e, cmf_e_ls, fits = [], [], [], {}
for i, m in enumerate(cells):
    pa, ra = focea.fit_expfun(m["azi"], m["nx"], robust=True)
    pe, re_ = focea.fit_expfun(m["ele"] - 20, m["ny"], robust=True)
    pel, _ = focea.fit_expfun(m["ele"] - 20, m["ny"], robust=False)
    fits[i] = dict(azi=(pa, ra), ele=(pe, re_))
    cmf_a.append(np.diff(focea.expfun(ipa, *pa)) / 5); cmf_e.append(np.diff(focea.expfun(ipe, *pe)) / 5)
    cmf_e_ls.append(np.diff(focea.expfun(ipe, *pel)) / 5)
    print(f"M{i+1}: azimuth fit a = {pa[0]:.2f}, b = {pa[1]:.3f}; elevation fit (LAR) a = {pe[0]:.2f}, b = {pe[1]:.3f}; (LS) a = {pel[0]:.2f}, b = {pel[1]:.3f}")
cmf_a, cmf_e, cmf_e_ls = np.array(cmf_a), np.array(cmf_e), np.array(cmf_e_ls)
ta = pd.DataFrame(cmf_a.T, index=mpa, columns=["M1", "M2", "M3"]); ta["mean"] = ta.mean(1)
te = pd.DataFrame(cmf_e.T, index=mpe, columns=["M1", "M2", "M3"]); te["mean"] = te.mean(1); te["mean_LS"] = cmf_e_ls.mean(0)
print("\nazimuth CMF (mm/deg) at bin midpoints:"); print(ta.round(4).T.to_string())
print("\nelevation CMF (mm/deg) at bin midpoints (elevation):"); print(te.round(4).T.to_string())
bino = ta.loc[np.abs(ta.index) < 15, "mean"]
for lab, per in [("|azimuth| > 15", ta.loc[np.abs(ta.index) > 15, "mean"]), ("|azimuth| > 30", ta.loc[np.abs(ta.index) > 30, "mean"])]:
    print(f"\nperiphery {lab}: mean {per.mean():.4f} (target 0.009..0.011: {0.009 <= per.mean() <= 0.011})")
print(f"binocular |azimuth| < 15: mean {bino.mean():.4f}, points {bino.round(4).tolist()}; "
      f"mean in 0.018..0.033: {0.018 <= bino.mean() <= 0.033}; every point in range: {bool(((bino >= 0.018) & (bino <= 0.033)).all())}")
for lab, col in [("LAR (Methods)", "mean"), ("LS (code)", "mean_LS")]:
    v = te[col]; frac = ((v >= 0.036) & (v <= 0.044)).mean()
    print(f"elevation CMF {lab}: mean {v.mean():.4f}, range {v.min():.4f}..{v.max():.4f}, fraction of points in 0.036..0.044: {frac:.2f}")
ratio = bino.mean() / ta.loc[np.abs(ta.index) > 15, "mean"].mean()
print(f"binocular / periphery (>15) ratio: {ratio:.2f}; ratio with >30: {bino.mean() / ta.loc[np.abs(ta.index) > 30, 'mean'].mean():.2f}")
''', ["claim:fig4c-cmf-azimuth-elevation"])

md(r'''
## fig4e-scatter-increases-with-eccentricity

> Scatter of V1 single-cell RF positions around the magnification fit increases with
> r-eccentricity, significantly in each of the three mice.

Residuals (mm) of cortical distance (hypot(nx, ny), code) against the equation 13 fit on each
cell's r-eccentricity, fitted by least absolute residuals (Methods); the code fits this one by
least squares, shown as a variant. Reading (a): ten bins of 10% of the cells (Methods,
`resslidefit.m`), regression of IQR on bin centre over centres between 0 and 50 deg (code).
Reading (b): 10 deg sliding windows from 0 to 50 deg, 1 deg steps. Null: the residuals of cells
with r-eccentricity 0 to 50 (code) scrambled (permuted, Methods) 10,000 times; p = fraction of null
slopes at least as large as the observed. The code also resamples cells and refits before each
scramble with only 3 draws; with no stated number, 10,000 scrambles of the original fit are used.
''')

code(r'''
def scatter_test(x, res, rng, n_null=10000, sliding=False):
    x, res = np.asarray(x, float), np.asarray(res, float)
    n_bin = int(np.round(0.1 * len(x)))
    if sliding:
        obs = focea.iqr_slope_sliding(x, res)[0]
    else:
        obs = focea.iqr_slope_bins(x, res, (0, 50), n=n_bin)[0]
    k = (x >= 0) & (x <= 50)
    xs, rs = x[k], res[k]
    null = np.empty(n_null)
    for i in range(n_null):
        rp = rng.permutation(rs)
        null[i] = (focea.iqr_slope_sliding(xs, rp)[0] if sliding else focea.iqr_slope_bins(xs, rp, (0, 50), n=n_bin)[0])
    return obs, np.mean(null >= obs)

claim = "fig4e-scatter-increases-with-eccentricity"
rows = []
for i, m in enumerate(cells):
    rec = focea.r_ecc(m["azi"], m["ele"])
    e = np.hypot(m["nx"], m["ny"])
    for fit_lab, robust in [("LAR", True), ("LS", False)]:
        p_, res = focea.fit_expfun(rec, e, robust=robust)
        for rd, sl in [("a: 10% bins", False), ("b: sliding 10 deg", True)]:
            n_null = 10000 if (fit_lab == "LAR") else 2000
            seeds = [seed(claim)] + ([seed(claim) + k for k in (1000, 2000, 3000, 4000)] if fit_lab == "LAR" else [])
            ps = []
            for sd in seeds:
                obs, p = scatter_test(rec, res, np.random.default_rng(sd), n_null=n_null, sliding=sl)
                ps.append(p)
            rows.append(dict(mouse=f"M{i+1}", fit=fit_lab, reading=rd, slope_mm_per_deg=obs, p=ps[0], p_min=min(ps), p_max=max(ps), n_null=n_null, seeds=len(ps)))
t4e = pd.DataFrame(rows)
print(t4e.round(5).to_string(index=False))
for (f_, rd), g in t4e.groupby(["fit", "reading"]):
    print(f"{f_}, {rd}: slope positive with p < 0.01 in {int(((g.slope_mm_per_deg > 0) & (g.p < 0.01)).sum())} of 3 mice"
          f" (under all five seeds: {int(((g.slope_mm_per_deg > 0) & (g.p_max < 0.01)).sum())})")
''', ["claim:fig4e-scatter-increases-with-eccentricity"])

md(r'''
## binocular-scatter-no-difference

> RF scatter does not differ between the monocular (azimuth beyond 15 deg) and binocular (within
> 15 deg) regions of V1.

Residuals of the azimuth fit (fig4c, least absolute residuals); SD of the monocular group minus SD
of the binocular group; null from 10,000 scrambles of the residuals; p = fraction of null
differences greater than the observed one (Methods). The eccentricity-fit residuals are the
criterion's variant.
''')

code(r'''
claim = "binocular-scatter-no-difference"
rows = []
for i, m in enumerate(cells):
    rec = focea.r_ecc(m["azi"], m["ele"])
    res_a = fits[i]["azi"][1]
    res_c = focea.fit_expfun(rec, np.hypot(m["nx"], m["ny"]), robust=True)[1]
    mono = np.abs(m["azi"]) > 15
    for lab, res in [("azimuth fit", res_a), ("eccentricity fit (variant)", res_c)]:
        obs = res[mono].std(ddof=1) - res[~mono].std(ddof=1)
        ps = []
        for sd in [seed(claim) + k for k in (0, 1000, 2000, 3000, 4000)]:
            rng = np.random.default_rng(sd)
            null = np.empty(10000)
            for j in range(10000):
                rp = rng.permutation(res)
                null[j] = rp[mono].std(ddof=1) - rp[~mono].std(ddof=1)
            ps.append(np.mean(null > obs))
        rows.append(dict(mouse=f"M{i+1}", residuals=lab, n_mono=int(mono.sum()), n_bino=int((~mono).sum()),
                         sd_mono=res[mono].std(ddof=1), sd_bino=res[~mono].std(ddof=1), diff=obs, p=ps[0], p_min=min(ps), p_max=max(ps)))
tb = pd.DataFrame(rows)
print(tb.round(4).to_string(index=False))
for lab, g in tb.groupby("residuals", sort=False):
    print(f"{lab}: p > 0.05 in {(g.p > 0.05).sum()} of 3 mice (all five seeds: {(g.p_min > 0.05).sum()})")
''', ["claim:binocular-scatter-no-difference"])

md(r'''
## fig4h-scatter-analysis-slope

> pRFs built from single-cell RFs within cortical windows grow linearly with r-eccentricity, the
> slope steepening with window size, significant in all three mice at 400 um radius, reaching
> about 0.25, below the wide-field 0.78.

Windows of 50, 100, 200 and 400 um radius centred on each cell (764 pixels per mm, code); circles
of each cell's FWHM; convex hull; pRF = 2 sqrt(area / pi) on the code's 1 deg grid; regression of
pRF size on r-eccentricity with the number of cells and its square root as co-regressors
(Methods). Readings for the window's r-eccentricity: (a) hull centroid (the code's choice), (b) mean
RF centre, (c) the centre cell's RF; minimum cells per window 3 or 2 (criterion), and 1 (the code,
which sets none).
''')

code(r'''
t0 = time.time()
win = {}
for i, m in enumerate(cells):
    for r_um in focea.WINDOWS_UM:
        d = pd.DataFrame(focea.cell_windows(m, r_um)); d["mouse"] = f"M{i+1}"; d["radius"] = r_um
        win[(i, r_um)] = d
print(f"windows computed in {time.time() - t0:.0f} s")
rows = []
for (i, r_um), d in win.items():
    for rd, (ca, ce) in [("a hull centroid", ("hull_azi", "hull_ele")), ("b mean centre", ("mean_azi", "mean_ele")), ("c centre cell", ("cell_azi", "cell_ele"))]:
        ecc = focea.r_ecc(d[ca], d[ce])
        for nmin in (3, 2, 1):
            k = (d.n >= nmin) & np.isfinite(ecc) & np.isfinite(d.prf)
            oo = focea.ols(d.prf[k], np.c_[ecc[k], d.n[k], np.sqrt(d.n[k])])
            rows.append(dict(mouse=f"M{i+1}", radius=r_um, reading=rd, min_cells=nmin, windows=int(k.sum()), slope=oo.params[1], p=oo.pvalues[1]))
t4h = pd.DataFrame(rows)
print(t4h[t4h.min_cells == 3].pivot_table(index=["reading", "mouse"], columns="radius", values=["slope", "p"]).round(4).to_string())
summ = []
for (rd, nmin), g in t4h.groupby(["reading", "min_cells"]):
    g400 = g[g.radius == 400]; means = g.groupby("radius").slope.mean()
    summ.append(dict(reading=rd, min_cells=nmin, mean_slope_50=means[50], mean_slope_100=means[100], mean_slope_200=means[200], mean_slope_400=means[400],
                     sig_pos_400=int(((g400.slope > 0) & (g400.p < 0.05)).sum()), increases_50_to_400=bool(means[400] > means[50]),
                     in_tolerance=bool(0.225 <= means[400] <= 0.275)))
summ = pd.DataFrame(summ)
print(); print(summ.round(4).to_string(index=False))
print("windows dropped below the minimum (400 um):", {f"M{i+1}": {n: int((win[(i, 400)].n < n).sum()) for n in (2, 3)} for i in range(3)})
cell_alone = [focea.ols(np.array([focea.hull_prf([a], [e], [s])[0] for a, e, s in zip(m["azi"], m["ele"], m["size"])]), focea.r_ecc(m["azi"], m["ele"])).params[1] for m in cells]
print("single-cell pRF slope (no window), per mouse:", np.round(cell_alone, 4))
''', ["claim:fig4h-scatter-analysis-slope"])

md(r'''
## fig4i-cell-number-not-related

> The number of cells in an analysis window is not related to r-eccentricity.

Linear regression of the number of cells per window on r-eccentricity, per mouse. The criterion
asks for the r-eccentricity reading adopted in fig4h; the code (Fig. 4i) regresses on the centre
cell's own r-eccentricity at 400 um. All readings and window sizes are shown; the absence is judged
on the 400 um windows (the size of the Fig. 4f example) and on every size.
''')

code(r'''
rows = []
for (i, r_um), d in win.items():
    for rd, (ca, ce) in [("a hull centroid", ("hull_azi", "hull_ele")), ("b mean centre", ("mean_azi", "mean_ele")), ("c centre cell", ("cell_azi", "cell_ele"))]:
        ecc = focea.r_ecc(d[ca], d[ce]); k = np.isfinite(ecc)
        oo = focea.ols(d.n[k], ecc[k])
        rows.append(dict(mouse=f"M{i+1}", radius=r_um, reading=rd, slope_cells_per_deg=oo.params[1], p=oo.pvalues[1]))
t4i = pd.DataFrame(rows)
print(t4i.pivot_table(index=["reading", "mouse"], columns="radius", values="p").round(4).to_string())
print(t4i.pivot_table(index=["reading", "mouse"], columns="radius", values="slope_cells_per_deg").round(3).to_string())
for rd, g in t4i.groupby("reading"):
    print(f"{rd}: 400 um p > 0.05 in {(g[g.radius == 400].p > 0.05).sum()} of 3 mice; all sizes: {(g.p > 0.05).sum()} of 12")
''', ["claim:fig4i-cell-number-not-related"])
PYEOF
cd $TMPDIR/gen && . ../dev/bin/activate && python - <<'EOF'
exec(open("part1.py").read()); exec(open("part2.py").read())
n0=len(CELLS)
exec(open("part6.py").read())
pre = "\n\n".join(s for t,s,tags in CELLS[:n0] if t=="code" and ("cells = focea.cells()" in s or "import" in s))
src = pre + "\n\n" + "\n\n".join(s for t, s, tags in CELLS[n0:] if t == "code")
open("test_script.py","w").write(src.replace("plt.show()", "plt.close('all')"))
EOF
cd entries/beest-2019 && time (MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/gen/test_script.py 2>&1 | tail -150)
```

```
/tmp/claude-1001/gen/test_script.py:63: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  ta = pd.DataFrame(cmf_a.T, index=mpa, columns=["M1", "M2", "M3"]); ta["mean"] = ta.mean(1)
/tmp/claude-1001/gen/test_script.py:64: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  te = pd.DataFrame(cmf_e.T, index=mpe, columns=["M1", "M2", "M3"]); te["mean"] = te.mean(1); te["mean_LS"] = cmf_e_ls.mean(0)
dataset 10.25493/VKV1-X9C version v1 kg id 1e311509-1dba-437b-b9bf-396ab6ccb553
M1 Flin 20180919: 357 cells; azimuth -65.8..27.7, elevation -29.8..25.8, RF FWHM 10.2..38.5 deg; ROI x -131..1720, y -1122..11 px; nx -0.98..0.67, ny -2.50..0.14 mm
    cell pairs closer than 1 px: 0; nx,ny span / (x,y span / 764 px per mm): 2.50 mm vs 2.50 mm
M2 Shane 20180919: 826 cells; azimuth -70.0..29.2, elevation -29.1..44.8, RF FWHM 11.0..39.4 deg; ROI x -659..1756, y -1083..193 px; nx -1.39..0.77, ny -2.21..0.71 mm
    cell pairs closer than 1 px: 0; nx,ny span / (x,y span / 764 px per mm): 2.29 mm vs 2.29 mm
M3 Brian 20180914: 558 cells; azimuth -68.6..29.6, elevation -29.6..37.2, RF FWHM 10.5..47.2 deg; ROI x -363..1631, y -960..290 px; nx -0.95..0.71, ny -2.36..0.47 mm
    cell pairs closer than 1 px: 1; nx,ny span / (x,y span / 764 px per mm): 2.38 mm vs 2.38 mm
Stimulus grid (Methods): -78 to 18 deg azimuth, -21 to 51 deg elevation.
mouse   n      predictor   slope      p     r2
   M1 357        azimuth -0.0109 0.4070 0.0019
   M1 357      elevation -0.0126 0.5239 0.0011
   M1 357 r-eccentricity  0.0347 0.0429 0.0115
   M2 826        azimuth -0.0131 0.0678 0.0040
   M2 826      elevation  0.0206 0.0386 0.0052
   M2 826 r-eccentricity -0.0136 0.1687 0.0023
   M3 558        azimuth -0.0028 0.7596 0.0002
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen/part7.py <<'PYEOF'
md(r'''
## fig5c-raw-image-slope-approaches-widefield

> pRFs built from RFs of raw image pixels (cell bodies plus neuropil) grow with r-eccentricity
> more steeply than those from cell bodies, approaching the wide-field slope at 400 um windows.

The raw-image maps of `Focea_neuropilData.mat` are already smoothed, fitted and stitched by the
authors. Windows as in `FoceaPaper_Figure5_Createfigure.m`: maps downsampled 10 times, windows
kept when the centre has data and less than 25% of the window is empty, circles of diameter equal
to each pixel's RF size (36 points), convex hull, pRF centre at the hull centroid, windows with
r-eccentricity below 50 deg, regression of pRF size on r-eccentricity with the empty fraction as
co-regressor. Window placement readings: the code's grid every 50 pixels, and a denser grid every
25 pixels (windows at every pixel would be about 5.9 million per map and size, not run). The
cell-body slopes are those of fig4h at 400 um under the same centroid reading and under the mean
centre reading.
''')

code(r'''
t0 = time.time()
npw = {}
for step in (50, 25):
    for i, m in enumerate(npl):
        for r_um in focea.WINDOWS_UM:
            npw[(step, i, r_um)] = pd.DataFrame(focea.neuropil_windows(m, r_um, step=step))
print(f"raw-image windows computed in {time.time() - t0:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
rows = []
for (step, i, r_um), d in npw.items():
    ecc = focea.r_ecc(d.hull_azi, d.hull_ele); k = (ecc < 50) & np.isfinite(d.prf)
    oo = focea.ols(d.prf[k], np.c_[ecc[k], d.nanfact[k]])
    rows.append(dict(grid=step, mouse=f"M{i+1}", radius=r_um, windows=int(k.sum()), dropped_ecc50=int((~(ecc < 50)).sum()),
                     slope=oo.params[1], slope_se=oo.bse[1], p=oo.pvalues[1], intercept=oo.params[0], intercept_se=oo.bse[0]))
t5c = pd.DataFrame(rows)
print(t5c.round(4).to_string(index=False))
cell400 = t4h[(t4h.radius == 400) & (t4h.min_cells == 1)].set_index(["reading", "mouse"]).slope
for step in (50, 25):
    g = t5c[(t5c.grid == step) & (t5c.radius == 400)].set_index("mouse")
    for rd in ["a hull centroid", "b mean centre"]:
        above = [g.slope[mm] > cell400[(rd, mm)] for mm in ["M1", "M2", "M3"]]
        print(f"grid {step}: raw-image slope at 400 um above the cell-body slope ({rd}) in {sum(above)} of 3 mice; "
              f"mean raw slope {g.slope.mean():.3f} (band 0.39..1.17: {0.39 <= g.slope.mean() <= 1.17}); mean cell slope {cell400[rd].mean():.3f}")
print("\nmean raw-image slope by window size:"); print(t5c.groupby(["grid", "radius"]).slope.mean().unstack().round(3).to_string())
''', ["claim:fig5c-raw-image-slope-approaches-widefield"])

md(r'''
## fig5d-raw-intercept-matches-widefield

> The intercept of the raw-image regression, the expected pRF size at the focea, approaches the
> minimum wide-field pRF sizes (about 40 to 50 deg) only at 200 to 400 um window radius ...

The intercepts of the fig5c regressions, mean over the three mice.
''')

code(r'''
ti = t5c.groupby(["grid", "radius"]).intercept.agg(["mean", "min", "max"])
print(ti.round(2).to_string())
for step in (50, 25):
    mi = ti.loc[step, "mean"]
    print(f"grid {step}: 400 um mean intercept {mi[400]:.1f} (36..55: {36 <= mi[400] <= 55}); 50 um {mi[50]:.1f}, 100 um {mi[100]:.1f} "
          f"(both below 36: {mi[50] < 36 and mi[100] < 36}); 200 um {mi[200]:.1f}")
''', ["claim:fig5d-raw-intercept-matches-widefield"])

md(r'''
## figs6-neuropil-scatter-steeper

> Neuropil RF maps are less scattered than single-cell maps, but their scatter rises more steeply
> with r-eccentricity ...

400 um windows. Scatter = mean Euclidean distance of the RF centres in the window from their
mean (the code's `pSeucm` for raw images; the same measure for cells, windows centred on each
cell). Regressed on the aggregate's r-eccentricity per mouse, with the aggregate centre as the mean
RF centre or the hull centroid (criterion readings), raw-image windows with r-eccentricity below 50
(code grid of 50 pixels).
''')

code(r'''
rows = []
for i in range(3):
    dn, dc = npw[(50, i, 400)], win[(i, 400)]
    for rd, (ca, ce) in [("mean centre", ("mean_azi", "mean_ele")), ("hull centroid", ("hull_azi", "hull_ele"))]:
        en = focea.r_ecc(dn[ca], dn[ce]); kn = (en < 50) & np.isfinite(dn.scatter)
        ec = focea.r_ecc(dc[ca], dc[ce]); kc = np.isfinite(ec)
        on, oc = focea.ols(dn.scatter[kn], en[kn]), focea.ols(dc.scatter[kc], ec[kc])
        rows.append(dict(mouse=f"M{i+1}", reading=rd, neuropil_slope=on.params[1], neuropil_p=on.pvalues[1], cell_slope=oc.params[1], cell_p=oc.pvalues[1],
                         slope_ratio=on.params[1] / oc.params[1], neuropil_scatter=dn.scatter[kn].mean(), cell_scatter=dc.scatter.mean()))
t6 = pd.DataFrame(rows)
print(t6.round(4).to_string(index=False))
for rd, g in t6.groupby("reading"):
    print(f"{rd}: neuropil slope > cell slope in {(g.neuropil_slope > g.cell_slope).sum()} of 3; neuropil scatter < cell scatter in {(g.neuropil_scatter < g.cell_scatter).sum()} of 3")
''', ["claim:figs6-neuropil-scatter-steeper"])

md(r'''
## fig6c-higher-area-rf-size

> In higher visual areas LM and AL, single-cell RF size increases with r-eccentricity (LM beta
> 0.18, p < 0.001; AL beta 0.24, p < 0.01), while RF size in RL, AM and PM shows no significant
> relationship.

The table of `Focea_HigherAreas.mat` (`rEcc`, `RFsz`, `Area`), per area ordinary least squares of
RF size on r-eccentricity over cells pooled across mice, as `FoceaPaper_Figure6_Createfigure.m`
does. `RFsz` is used as stored: the code regresses it without the FWHM factor, and its range (9 to
131 deg) shows it is already a FWHM. The table has no mouse column, so the criterion's second
reading (mouse as covariate) cannot be run.
''')

code(r'''
rows = []
for a in range(1, 7):
    g = hva[hva.Area == a]
    oo = focea.ols(g.RFsz, g.rEcc)
    rows.append(dict(area=areanames[a - 1], n=len(g), slope=oo.params[1], se=oo.bse[1], p=oo.pvalues[1], r2=oo.rsquared))
t6c = pd.DataFrame(rows).set_index("area")
print(t6c.round(4).to_string())
print(f"\nLM slope {t6c.slope['LM']:.3f} (0.162..0.198: {0.162 <= t6c.slope['LM'] <= 0.198}), p {t6c.p['LM']:.2g} (< 0.001: {t6c.p['LM'] < 0.001})")
print(f"AL slope {t6c.slope['AL']:.3f} (0.216..0.264: {0.216 <= t6c.slope['AL'] <= 0.264}), p {t6c.p['AL']:.2g} (< 0.01: {t6c.p['AL'] < 0.01})")
print("RL, AM, PM p > 0.05:", {k: bool(t6c.p[k] > 0.05) for k in ["RL", "AM", "PM"]})
''', ["claim:fig6c-higher-area-rf-size"])

md(r'''
## Figures 7 and 8 (blocked)

fig7-acuity-higher-at-focea, fig7c-focea-above-lateral, fig8b-focea-in-binocular-zone,
fig8d-focea-elevation-stabilized, fig8d-focea-elevation-less-variable, figs8-torsion-gain and
fig8e-foe-near-focea are blocked, `data_missing`. The go/no-go detection task and the head and eye
tracking are in no file of the dataset (data check, `finding-behaviour-missing`), although the
paper's Data availability statement says all data are at this DOI. No other public deposit of
these data is named in the paper.
''')
PYEOF
cd $TMPDIR/gen && . ../dev/bin/activate && python - <<'EOF'
exec(open("part1.py").read()); exec(open("part2.py").read())
n0=len(CELLS)
exec(open("part6.py").read()); n1=len(CELLS)
exec(open("part7.py").read())
pre = "\n\n".join(s for t,s,tags in CELLS[:n0] if t=="code" and ("cells = focea.cells()" in s or "import" in s or "npl = " in s or "hv = " in s))
fig4h = [s for t,s,tags in CELLS[n0:n1] if "claim:fig4h-scatter-analysis-slope" in tags][0]
src = pre + "\n\n" + fig4h + "\n\n" + "\n\n".join(s for t, s, tags in CELLS[n1:] if t == "code")
open("test_script.py","w").write(src.replace("plt.show()", "plt.close('all')"))
EOF
cd entries/beest-2019 && time (MPLBACKEND=Agg PYTHONPATH=. python $TMPDIR/gen/test_script.py 2>&1 | tail -75)
```

```
b mean centre          3        -0.0205          0.0359          0.1201          0.2735            3                 True          True
  c centre cell          1         0.0179          0.0345          0.1067          0.1859            3                 True         False
  c centre cell          2         0.0211          0.0379          0.1059          0.1859            3                 True         False
  c centre cell          3        -0.0047          0.0431          0.1050          0.1859            3                 True         False
windows dropped below the minimum (400 um): {'M1': {2: 0, 3: 0}, 'M2': {2: 0, 3: 0}, 'M3': {2: 0, 3: 0}}
single-cell pRF slope (no window), per mouse: [ 0.0347 -0.0136 -0.0275]
raw-image windows computed in 101 s; peak memory 1.0 GB
 grid mouse  radius  windows  dropped_ecc50   slope  slope_se      p  intercept  intercept_se
   50    M1      50      361             17  0.1521    0.0265 0.0000    28.9832        0.7094
   50    M1     100      345             10  0.2980    0.0326 0.0000    31.1450        0.8759
   50    M1     200      291              6  0.5094    0.0429 0.0000    35.7838        1.1528
   50    M1     400      200              0  0.5109    0.0446 0.0000    55.4124        1.3034
   50    M2      50      604            195  0.0672    0.0112 0.0000    32.5343        0.3181
   50    M2     100      581            191  0.1453    0.0113 0.0000    35.6514        0.3248
   50    M2     200      515            146  0.2965    0.0117 0.0000    40.6878        0.3464
   50    M2     400      405             98  0.3783    0.0133 0.0000    52.6857        0.4235
   50    M3      50      580             45 -0.0544    0.0177 0.0022    38.9906        0.5243
   50    M3     100      569             45 -0.0148    0.0184 0.4207    43.7908        0.5306
   50    M3     200      498             29  0.1328    0.0198 0.0000    49.7562        0.5388
   50    M3     400      399             12  0.5154    0.0261 0.0000    56.1467        0.
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 21 19:26:27 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/def fit_prf_example(n_px=400, gauss_chunk=4000, pix_chunk=40000, nconds=31):/def fit_prf_example(n_px=400, gauss_chunk=4000, pix_chunk=20000, nconds=31):/' focea.py && grep -n "def fit_prf_example" focea.py && cat > $TMPDIR/gen/build.py <<'EOF'
import nbformat, sys, json, os
exec(open("part1.py").read())
for p in ["part2.py","part3.py","part4.py","part5.py","part6.py","part7.py"]:
    exec(open(p).read())
concl = {}
if os.path.exists("conclusions.py"):
    exec(open("conclusions.py").read())
nb = nbformat.v4.new_notebook()
cells = []
for t, s, tags in CELLS:
    c = nbformat.v4.new_code_cell(s) if t == "code" else nbformat.v4.new_markdown_cell(s)
    if tags: c.metadata["tags"] = tags
    cells.append(c)
    for tg in tags:
        if tg.startswith("claim:") and tg[6:] in concl:
            cells.append(nbformat.v4.new_markdown_cell(concl[tg[6:]]))
if "SUMMARY" in concl:
    cells.append(nbformat.v4.new_markdown_cell(concl["SUMMARY"]))
cells.append(nbformat.v4.new_code_cell('print(f"notebook ran in {(time.time() - started) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")'))
for c in cells:
    c.pop("id", None)
nb.cells = cells
nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}, "language_info": {"name": "python"}}
nbformat.write(nb, sys.argv[1])
print(len(cells), "cells")
EOF
cd $TMPDIR/gen && . ../dev/bin/activate && python build.py entries/beest-2019/reproduce_beest_2019.ipynb
```

```
Exit code 1
336:def fit_prf_example(n_px=400, gauss_chunk=4000, pix_chunk=20000, nconds=31):
Traceback (most recent call last):
  File "/tmp/claude-1001/gen/build.py", line 1, in <module>
    import nbformat, sys, json, os
ModuleNotFoundError: No module named 'nbformat'
```

**Agent**

Now the entry files, then a first full run in the dev environment.

**Agent calls Bash**

```bash
cd $TMPDIR/gen && . ../dev/bin/activate && uv pip install -q nbformat nbconvert ipykernel requests && python build.py entries/beest-2019/reproduce_beest_2019.ipynb && cd entries/beest-2019 && cat > requirements.in <<'EOF'
aiohttp
fsspec
mat-io
matplotlib
numpy
pandas
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: beest-2019
type: reproduction
title: A region of enhanced spatial resolution in mouse visual cortex (van Beest, Mukherjee, Kirchberger et al. 2021)
description: Tests the findings of van Beest, Mukherjee, Kirchberger et al. (2021) on EBRAINS dataset
  VKV1-X9C, which holds derived data and figure code for the wide-field pRF maps, the laminar
  electrophysiology and the two-photon RF maps of V1 and higher visual areas. It refits the pRF model
  on the one deposited wide-field session, tests the binned wide-field summaries, the multi-unit RF
  sizes by layer, the cortical magnification and RF scatter of V1 cells, the pRFs built from cells and
  from raw images, and the RF sizes of higher areas. The behaviour and eye tracking of Figures 7 and 8
  are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_beest_2019.ipynb
  title: Reproducing van Beest et al. (2021) from EBRAINS dataset VKV1-X9C
  runtime_minutes: 15
helpers:
- focea.py
related:
- id: ebrains:vkv1-x9c/v1
  relation: uses_data
- id: doi:10.2139/ssrn.3441090
  relation: reproduces
EOF
mkdir -p $TMPDIR/exec && cp reproduce_beest_2019.ipynb $TMPDIR/exec/ && cp focea.py $TMPDIR/exec/ && cd $TMPDIR/exec && date -u && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output out.ipynb reproduce_beest_2019.ipynb 2>&1 | tail -5
```

```
/tmp/claude-1001/dev/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
53 cells
Mon Dec 21 19:26:52 UTC 2026
[NbConvertApp] Converting notebook reproduce_beest_2019.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 559257 bytes to out.ipynb

real	11m57.844s
user	10m39.581s
sys	1m57.600s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/exec && . ../dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read("out.ipynb",4)
for c in nb.cells:
    if c.cell_type!="code": continue
    tags=c.metadata.get("tags",[])
    txt="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
    err=[o for o in c.outputs if o.output_type=="error"]
    if err: print("ERROR", tags, err[0].ename, err[0].evalue)
    if any(t in tags for t in ["claim:fig2d-layers-similar-slopes","claim:fig1b-prf-model-fit","claim:fig1d-prf-size-range"]) or not tags:
        print(tags, txt[-2500:])
EOF
```

```
[] dataset 10.25493/VKV1-X9C version v1 kg id 1e311509-1dba-437b-b9bf-396ab6ccb553

['claim:fig1b-prf-model-fit'] fitted 160000 pixels against 112744 Gaussians in 210 s; peak memory 3.4 GB
pixels with a fit (some non-negative gain): 158364; with r >= 0.75: 33817
Pearson r over all fitted pixels: median 0.515, max 0.9888
      hemisphere  field_sign  v1_pixels  max_r  median_r  median_r_above_075
positive azimuth           1       2105 0.9888    0.9627              0.9627
negative azimuth           1       2374 0.9848    0.9596              0.9596

highest-r V1 pixel: r = 0.9888 (Pearson, H0 r = 0: p = 1.6e-25); its pRF azimuth 16.4, elevation 18.4, FWHM 44.0 deg
median r of V1 pixels above 0.75: 0.961; of all pixels above 0.75: 0.864
plotted maps: r 0..1 and sizes [ 20. 119.] inside axes 20..120; azimuth outside -60..60: 1064 pixels

['claim:fig1d-prf-size-range']                                    pixels     n  min   p1   p5   p95   p99   max
 example session, r >= 0.75 (fitted here) 33817 20.0 44.0 50.0 119.0 119.0 119.0
  example session, V1 stand-in, r >= 0.75  4479 41.0 44.0 44.0  95.0 110.0 119.0
deposited example hemisphere (examplepRF)  3227 51.5 54.5 56.0  99.5 104.0 108.5

binned azimuth means (aN > 10) over 22 hemispheres: 34.7 to 116.1 deg
Criterion: low end within 36..44 and high end above 90 under one reading.
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls questions | head; f=$(ls questions/*.yaml | head -1); head -40 $f; grep -n "question" schemas/*.json | head
```

```
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
arsenault-2019.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gen && sed -i 's/F(2, {dfe}) = {F:.2f}, p = {p:.3f}/F(2, {dfe}) = {F:.3f}, p = {p:.4f}/' part5.py && sed -i 's/    c.pop("id", None)/    pass/' build.py && python - <<'EOF'
s=open("part5.py").read()
s=s.replace("""Compartments as in `FoceaPaper_Figure2_Createfigure.m`, around the CSD reversal channel r:
channels 1 to r-1 (superficial), r to r+4 (layer 4), r+5 to 32 (deep).""","""Compartments as in `FoceaPaper_Figure2_Createfigure.m`, around the CSD reversal channel r:
channels 1 to r-1 (superficial), r to r+4 (layer 4), r+5 to 32 (deep), with the code's MATLAB
ranges and rounding up for a reversal at a half channel (which leaves channel r - 0.5 out). The
Methods say only that layers came from the current source density.""")
open("part5.py","w").write(s)
EOF
cat > conclusions.py <<'EOF'
concl["fig1b-prf-model-fit"] = r'''**Result: reproduced, on the one deposited session.** The highest-r pixel of the V1 stand-in has
r = 0.9888 (p = 1.6e-25), above the 0.891 bound; the median r of V1 stand-in pixels above 0.75 is
0.961, and of all pixels above 0.75 it is 0.864. V1 is approximated from field sign here, and the
fit uses the deposited reduced set of 112,744 Gaussians.'''
concl["fig1d-prf-size-range"] = r'''**Result: reproduced, on the one deposited session.** Over the 33,817 pixels of the example
session with r >= 0.75 the 1st and 99th percentiles of pRF size are 44.0 and 119.0 deg, inside
36 to 44 and above 90 (reading a); the 5th percentile, 50.0, is outside 36 to 44 (reading b). In
the V1 stand-in both readings hold (44.0 to 110.0 and 44.0 to 95.0). The deposited example
hemisphere spans 54.5 to 104.0 deg (1st to 99th), its low end above 44. The upper percentiles sit
at the largest FWHM of the deposited Gaussian set (119 deg), so "over 100" is a censored value.'''
concl["fig1fg-smallest-at-focea"] = r'''**Result: reproduced, on the deposited bins.** Averaged over hemispheres, the azimuth bin of
smallest pRF size is +5 deg (46.4 deg FWHM) and the elevation bin is +20 deg (64.9), under the
code's count rule and under the variant; both lie within 10 deg of [0, 20]. Per hemisphere, 17 of
22 azimuth minima and 18 of 22 elevation minima are within 10 deg. Only the deposited binning (10
deg windows every 5 deg) could be run.'''
concl["fig1hi-prf-size-linear-in-r-eccentricity"] = r'''**Result: partially reproduced.** The mean slope over the 22 deposited per-hemisphere
regressions is 0.781 (expected 0.78 +- 0.078); the example hemisphere refitted from its pixels gives
the deposited 0.8307 by least squares and 0.8065 with the Methods' 1/r-eccentricity weights. Per
pixel, the mean r2 is 0.782 in hemisphere 1 and 0.838 in hemisphere 2, so only one side exceeds
0.81; reading (a) of r2, on the binned surface, needs pixel data that are not deposited. 21 of the
22 slopes are the authors' stored regression results, read from the file.'''
concl["fig1jk-cmf-vertical-meridian"] = r'''**Result: reproduced, on the deposited bins.** In 22 of 22 hemispheres the mean CMF at
|azimuth| < 30 exceeds that at > 30 (median ratio 1.88); the across-mouse CMF peaks at azimuth
+10 deg and at elevation +35 deg, 15 deg from 20, under both count rules.'''
concl["fig2c-ephys-weak-slope"] = r'''**Result: reproduced.** 1794 sites in 89 penetrations of 28 MouseIDs, as in the paper; slope
0.0380 deg per deg (expected 0.038 +- 0.0038), r2 0.0088 (0.009 +- 0.0009), p = 6.7e-05. Without
the code's eccentricity cut (a step the Methods do not state) the slope is 0.0057 (p = 0.5).'''
concl["fig2c-rf-size-below-30"] = r'''**Result: reproduced.** Every 5 deg bin from 30 deg r-eccentricity with at least 10 sites has a
mean RF size below 30 deg (largest 28.82 deg, 35 to 40 deg bin, n = 110), under both readings.'''
concl["fig2d-layers-similar-slopes"] = r'''**Result: not reproduced under the criterion's site selection; the paper's numbers are reproduced
exactly with the code's.** With the criterion's sites (r2 > 0.33) the superficial slope is 0.0192
(p = 0.17, not significant) and the ANCOVA finds the slopes different (F(2, 1777) = 4.67, p =
0.010). With the code's r2 > 0.3 the layer counts are the paper's 1003, 337 and 452, the slopes
0.0323 (p = 0.0245), 0.0942 and 0.0570 are all significant, and the interaction gives F(2, 1786) =
3.00, p = 0.050, the paper's values. A question is asked of a reader on which selection the claim
should use.'''
concl["figs5a-2p-cell-rf-size-flat"] = r'''**Result: reproduced.** No predictor has a significant slope of the same sign in all three mice
(azimuth: 0 of 3; elevation: positive in 2 of 3; r-eccentricity: positive in 1 of 3), and the
largest absolute r-eccentricity slope is 0.035, below 0.2.'''
concl["fig4c-cmf-azimuth-elevation"] = r'''**Result: partially reproduced.** The mean azimuth CMF within 15 deg of 0 is 0.0214 mm/deg
(in 0.018 to 0.033) and it is 1.64 times the periphery's (1.78 beyond 30 deg), but the periphery
is 0.0131 mm/deg beyond 15 deg and 0.0120 beyond 30 deg, above 0.009 to 0.011. Elevation CMF is
0.0408 on average with the Methods' robust fit (half the points within 0.036 to 0.044) and 0.0405
with the code's least-squares fit (all points within).'''
concl["fig4e-scatter-increases-with-eccentricity"] = r'''**Result: reproduced.** Under reading (b), 10 deg sliding windows, the IQR slope is positive
with p < 0.01 in all three mice (p at most 0.0001 under the claim's seed and at most 0.0008 over five
seeds). Under reading (a), ten 10% bins, it holds in 2 of 3 (M2 p = 0.0106, 0.0089 to 0.0106 over
seeds); with the code's least-squares fit both readings hold in all three mice.'''
concl["binocular-scatter-no-difference"] = r'''**Result: reproduced.** The residual SD difference (monocular minus binocular) is -0.039,
0.015 and -0.053 mm for M1 to M3 with p = 0.95, 0.24 and 1.00 (azimuth fit); none is below 0.05
under any of five seeds, nor with the eccentricity-fit residuals.'''
concl["fig4h-scatter-analysis-slope"] = r'''**Result: reproduced, under reading (b).** At 400 um the slope is positive with p < 0.05 in all
three mice under every reading, and the mean slope rises from 50 to 400 um. The mean at 400 um is
0.2735 with the mean RF centre as the window's position (reading b, within 0.225 to 0.275), 0.2169
with the hull centroid the code uses (reading a) and 0.1859 with the centre cell (reading c), both
outside the tolerance. No window has fewer than 3 cells at 400 um.'''
concl["fig4i-cell-number-not-related"] = r'''**Result: not reproduced.** At 400 um the number of cells per window falls with r-eccentricity
with p < 0.05 in M1 and M3 under every reading (M1 p below 0.0001, slope -1.27 cells per deg with
the hull centroid; M3 p = 0.021); only M2 shows no relation. The relation is significant in 8 of 12
mouse and size combinations with the hull centroid.'''
concl["fig5c-raw-image-slope-approaches-widefield"] = r'''**Result: reproduced.** At 400 um the raw-image slope exceeds the cell-body slope in all three
mice under both centre readings and both window grids; its mean is 0.468 (grid of 50 pixels) and
0.474 (25 pixels), within 0.39 to 1.17, against 0.217 to 0.274 for cell bodies.'''
concl["fig5d-raw-intercept-matches-widefield"] = r'''**Result: partially reproduced.** The mean intercept at 400 um is 54.7 deg (54.6 on the denser
grid), inside 36 to 55, and at 50 um it is 33.5, below 36; but at 100 um it is 36.9 (36.8), not
below 36 as the criterion requires. At 200 um it is 42.1.'''
concl["figs6-neuropil-scatter-steeper"] = r'''**Result: reproduced.** In all three mice and under both centre readings, the neuropil scatter
slope exceeds the cell slope (ratios 2.26 to 6.32) and the mean neuropil scatter is below the
cell scatter (for example 9.30 against 10.90 deg in M1).'''
concl["fig6c-higher-area-rf-size"] = r'''**Result: reproduced.** LM slope 0.182 (p = 9.5e-05, n = 959) and AL slope 0.244 (p = 0.001,
n = 593) are within tolerance and significant at the stated levels; RL, AM and PM have p = 0.081,
0.187 and 0.190.'''
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/gen/conclusions.py <<'EOF'
concl["SUMMARY"] = r'''## Summary

| Claim | Outcome |
|---|---|
| fig1b-prf-model-fit | reproduced (one session) |
| fig1d-prf-size-range | reproduced (one session) |
| fig1d-small-prf-region | blocked: data_missing |
| fig1fg-smallest-at-focea | reproduced (deposited bins) |
| fig1hi-prf-size-linear-in-r-eccentricity | partially reproduced |
| fig1-minimum-fit-location | blocked: data_missing |
| figs3a-higher-areas-larger-same-centre | blocked: data_missing |
| fig1jk-cmf-vertical-meridian | reproduced (deposited bins) |
| figs3b-binocularity-poor-predictor | blocked: data_missing |
| figs4-not-due-to-morphing | blocked: data_missing |
| fig2c-ephys-weak-slope | reproduced |
| fig2c-rf-size-below-30 | reproduced |
| fig2d-layers-similar-slopes | not reproduced (criterion's sites); the code's sites give the paper's numbers |
| figs5a-2p-cell-rf-size-flat | reproduced |
| fig4c-cmf-azimuth-elevation | partially reproduced |
| fig4e-scatter-increases-with-eccentricity | reproduced |
| binocular-scatter-no-difference | reproduced |
| fig4h-scatter-analysis-slope | reproduced |
| fig4i-cell-number-not-related | not reproduced |
| fig5c-raw-image-slope-approaches-widefield | reproduced |
| fig5d-raw-intercept-matches-widefield | partially reproduced |
| figs6-neuropil-scatter-steeper | reproduced |
| fig6c-higher-area-rf-size | reproduced |
| fig7 and fig8 claims (seven) | blocked: data_missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The wide-field claims rest on the authors' binned
summaries and per-hemisphere regressions, and on one session refitted with the deposited reduced
Gaussian set (112,744 Gaussians against 376,431); V1 in that session is a field-sign stand-in.
The two-photon claims start from the authors' RF fits, cortical rotation and raw-image maps, as
deposited. Method details taken from the deposited code: the electrophysiology eccentricity cut
(50 deg) and laminar channel ranges, the equation 13 form, the 10% bins and their 0 to 50 deg
range, the window grid and empty-pixel rule for raw images, the 1 deg area grid and hull centroid.
Null distributions use 10,000 scrambles where the paper gives no number (the code's own is 3).

**What was found about the dataset.** It holds derived data for Figures 1 to 6 only: no
behavioural or eye-tracking data (Figures 7 and 8) though the paper says all data are at this DOI;
per-pixel wide-field maps for one session and one more hemisphere only, while the figure code
loads pooled pixel arrays (`MegaA`, `MegaE`, `MegaP`) the file does not hold; no area maps. The
elevation-bin counts `eN` are copies of the azimuth-bin counts in all 22 hemispheres. In the
electrophysiology table five MouseIDs carry two animal names and two names carry two MouseIDs. The
higher-area table has no mouse column. The counts that could be checked match the paper (1794
sites, 89 penetrations, 28 mice; 959 LM and 505 RL cells; with the code's selection, the Fig. 2d
layer counts).'''
EOF
cd $TMPDIR/gen && . ../dev/bin/activate && python build.py entries/beest-2019/reproduce_beest_2019.ipynb 2>&1 | tail -1; date -u
```

```
72 cells
Mon Dec 21 19:39:49 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/beest-2019 && cat > README.md <<'EOF'
# van Beest, Mukherjee, Kirchberger et al. (2021) from EBRAINS dataset VKV1-X9C

Tests the findings of [van Beest et al. (2021)](https://doi.org/10.1038/s41467-021-24311-5), "Mouse
visual cortex contains a region of enhanced spatial resolution" (preprint: "A Fovea-Like
Representation of Space in Mouse Visual Cortex", doi:10.2139/ssrn.3441090), on EBRAINS dataset
[10.25493/VKV1-X9C](https://doi.org/10.25493/VKV1-X9C), version v1, the only published version.
The dataset holds derived data and figure code for Figures 1 to 6: binned wide-field summaries of
11 mice with one session's raw responses, multi-unit RF fits of 91 laminar penetrations, the RFs
of V1 cells and raw-image RF maps of three two-photon mice, and RFs in five higher areas.

| Claim | Outcome |
|---|---|
| Wide-field pRF model fits well (one session refitted) | Reproduced |
| pRF sizes about 40 to over 100 deg (one session) | Reproduced |
| Smallest pRFs at azimuth 0, elevation 20 (deposited bins) | Reproduced |
| pRF size linear in r-eccentricity, slope 0.78, r2 > 0.9 | Partially reproduced |
| CMF highest near the vertical meridian, not at 20 deg elevation | Reproduced |
| Multi-unit RF size rises weakly with r-eccentricity (slope 0.038) | Reproduced |
| Multi-unit RF size stays below 30 deg | Reproduced |
| Slopes significant in each layer and not different | Not reproduced |
| Single-cell RF size flat against position | Reproduced |
| V1 CMF from two-photon cells | Partially reproduced |
| RF scatter grows with r-eccentricity | Reproduced |
| Scatter does not differ between binocular and monocular V1 | Reproduced |
| Cell-based pRF slope about 0.25 at 400 um | Reproduced |
| Cell number per window not related to r-eccentricity | Not reproduced |
| Raw-image pRF slope approaches the wide-field one | Reproduced |
| Raw-image intercept matches wide-field minimum only at large windows | Partially reproduced |
| Neuropil scatter rises more steeply than cell scatter | Reproduced |
| RF size grows with r-eccentricity in LM and AL only | Reproduced |
| Small-pRF region, minimum fit location, higher-area and binocularity models, rotated sessions (five claims) | Blocked: data missing |
| Behavioural acuity and eye tracking, Figures 7 and 8 (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The layer claim fails only under the claims file's site selection (r2 > 0.33, the Methods'); with
the deposited code's r2 > 0.3 the paper's Fig. 2d numbers come out exactly, and a reader is asked
which the claim should use. The record, with the reasons and the differences from the paper's
method, is [`attempts/beest-2019-01.yaml`](../../attempts/beest-2019-01.yaml).

Checks made against the data: file list and contents; counts of mice, hemispheres, penetrations,
sites, cells and windows against the paper; units and ranges of every variable used; the order of
the per-hemisphere regressions against the pixel counts of the bins; the cell positions in mm
against the pixel positions at 764 pixels per mm; the raw-image and cell files naming the same
mice and dates; the example hemisphere's regression recomputed from its pixels; duplicate
penetrations (none). No file holds time series, so no clock could be checked.

- `reproduce_beest_2019.ipynb`: the analysis, about 12 minutes; the wide-field refit takes 3.5 of
  them and 3.4 GB of memory.
- `focea.py`: streaming the files, r-eccentricity, the electrophysiology site selection, the
  equation 13 fit and scatter measures, the cell and raw-image window pRFs, and the pRF fit of the
  example session. Other notebooks on this dataset can import it.
EOF
cat > ../../questions/beest-2019.yaml <<'EOF'
# Questions from attempt beest-2019-01 (author, 2026-12-21) about the claims file
# claims/beest-2019.yaml. The attempt applied the criteria as written.
dataset: ebrains:vkv1-x9c
paper: doi:10.2139/ssrn.3441090
questions:
- claim: fig2d-layers-similar-slopes
  asked: 2026-12-21
  question: The criterion takes the sites of fig2c-ephys-weak-slope (r2 > 0.33, from the Methods) for
    the laminar analysis, yet it quotes the figure's per-layer n of 1003, 337 and 452, and the
    ANCOVA's 1786 error degrees of freedom. Those counts come only from r2 > 0.3, which the authors'
    deposited code (Code/FoceaPaper_Figure2_Createfigure.m, laminar section) uses for Fig. 2d. Should
    the claim use the Fig. 2d selection (r2 > 0.3), since the paper's reported numbers for this
    finding were computed on it?
  passage: Figure 2d (n per layer 1003, 337, 452); Results, The size of the spiking receptive fields of
    cells varies weakly with eccentricity, paragraph 1, "The slope did not differ significantly
    across laminar compartments (ANCOVA, F2,1786 = 3, p = 0.05)"; Methods, Electrophysiology, "using
    0.33 as the cut-off".
  why: With r2 > 0.33 the superficial slope is 0.019 (p = 0.17) and the ANCOVA gives F(2, 1777) =
    4.67, p = 0.010, so the claim is not reproduced. With r2 > 0.3 the counts, slopes (0.032, 0.094,
    0.057) and the ANCOVA (F(2, 1786) = 3.00, p = 0.050) are the paper's, and whether the claim holds
    turns on the ANCOVA p, which sits on 0.05.
EOF
cd  && python tools/entry.py lock entries/beest-2019 2>&1 | tail -3 && date -u && time python tools/entry.py all entries/beest-2019 2>&1 | tail -20
```

```
wrote beest-2019/requirements.lock.txt (Python 3.13, with hashes)
Mon Dec 21 19:40:09 UTC 2026
Installed kernelspec registry-beest-2019 in executed/beest-2019/.venv/share/jupyter/kernels/registry-beest-2019
0 error(s)
pass  reproduce_beest_2019.ipynb  (696 s)

real	11m44.028s
user	10m50.097s
sys	1m58.340s
```

**Agent**

The entry ran cleanly in the locked environment (11.6 min). Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
ls executed/beest-2019/ && . $TMPDIR/dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read("executed/beest-2019/reproduce_beest_2019.ipynb",4)
for c in nb.cells:
    if c.cell_type!="code": continue
    tags=c.metadata.get("tags",[])
    txt="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
    if any(o.output_type=="error" for o in c.outputs): print("ERROR", tags)
    if any(t in tags for t in ["claim:fig2d-layers-similar-slopes","claim:fig4e-scatter-increases-with-eccentricity","claim:binocular-scatter-no-difference","claim:fig5d-raw-intercept-matches-widefield","claim:fig6c-higher-area-rf-size","claim:fig4c-cmf-azimuth-elevation"]) or not tags:
        print(tags, txt[-1800:])
EOF
```

```
reproduce_beest_2019.ipynb
result.json
[] dataset 10.25493/VKV1-X9C version v1 kg id 1e311509-1dba-437b-b9bf-396ab6ccb553

['claim:fig2d-layers-similar-slopes'] criterion, r2 > 0.33: 1783 sites
      layer    n  slope      p
superficial 1000 0.0192 0.1726
         L4  334 0.0933 0.0000
       deep  449 0.0569 0.0005
  ANCOVA interaction: F(2, 1777) = 4.666, p = 0.0095; every layer slope positive with p < 0.05: False

code variant, r2 > 0.3: 1792 sites
      layer    n  slope      p
superficial 1003 0.0323 0.0245
         L4  337 0.0942 0.0000
       deep  452 0.0570 0.0004
  ANCOVA interaction: F(2, 1786) = 2.997, p = 0.0502; every layer slope positive with p < 0.05: True

Paper (Fig. 2d): n 1003, 337, 452; slopes 0.032, 0.094, 0.057; ANCOVA F(2,1786) = 3, p = 0.05

[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gen && . ../dev/bin/activate && python - <<'EOF'
s=open("part6.py").read()
s=s.replace('ta["mean"] = ta.mean(1)','ta["mean"] = ta.mean(axis=1)').replace('te["mean"] = te.mean(1)','te["mean"] = te.mean(axis=1)')
open("part6.py","w").write(s)
c=open("conclusions.py").read()
old=c[c.index('concl["fig2d-layers-similar-slopes"]'):c.index('concl["figs5a-2p-cell-rf-size-flat"]')]
new='''concl["fig2d-layers-similar-slopes"] = r\'\'\'**Result: not reproduced under the criterion's site selection; the paper's numbers are reproduced
exactly with the code's.** With the criterion's sites (r2 > 0.33, 1783 sites) the superficial slope
is 0.0192 (p = 0.17, not significant) and the ANCOVA finds the slopes different (F(2, 1777) = 4.666,
p = 0.0095). With the code's r2 > 0.3 the layer counts are the paper's 1003, 337 and 452, the
slopes 0.0323 (p = 0.0245), 0.0942 and 0.0570 are all significant, and the interaction gives
F(2, 1786) = 2.997, p = 0.0502, the paper's values; under that selection both parts of the
criterion hold. A question is asked of a reader on which selection the claim should use.\'\'\'
'''
c=c.replace(old,new)
open("conclusions.py","w").write(c)
EOF
python build.py entries/beest-2019/reproduce_beest_2019.ipynb | tail -1
sed -i 's/    4.67, p = 0.010, so the claim is not reproduced. With r2 > 0.3 the counts, slopes (0.032, 0.094,\n//' questions/beest-2019.yaml
cd  && python - <<'EOF'
p="questions/beest-2019.yaml"; s=open(p).read()
i=s.index("  why:")
s=s[:i]+"""  why: With r2 > 0.33 the superficial slope is 0.019 (p = 0.17) and the ANCOVA gives F(2, 1777) =
    4.67, p = 0.0095, so the claim is not reproduced. With r2 > 0.3 the counts, slopes (0.032, 0.094,
    0.057) and the ANCOVA (F(2, 1786) = 3.00, p = 0.0502) are the paper's, and both parts of the
    criterion hold, so the outcome turns on the selection.
"""
open(p,"w").write(s)
EOF
cat questions/beest-2019.yaml | tail -6; date -u
```

```
72 cells
    across laminar compartments (ANCOVA, F2,1786 = 3, p = 0.05)"; Methods, Electrophysiology, "using
    0.33 as the cut-off".
  why: With r2 > 0.33 the superficial slope is 0.019 (p = 0.17) and the ANCOVA gives F(2, 1777) =
    4.67, p = 0.0095, so the claim is not reproduced. With r2 > 0.3 the counts, slopes (0.032, 0.094,
    0.057) and the ANCOVA (F(2, 1786) = 3.00, p = 0.0502) are the paper's, and both parts of the
    criterion hold, so the outcome turns on the selection.
Mon Dec 21 19:52:08 UTC 2026
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(s.get('required'))
p=s['properties']; print(list(p))
import pprint
for k in ['outcomes','findings','datasets','provenance','inputs']:
    v=p[k]; print(k, json.dumps(v)[:1500]); print()
" ; grep -rn "author_notes" papers/author-notes 2>/dev/null | head -2; ls papers/author-notes 2>/dev/null | grep beest
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
outcomes {"description": "One per claim attempted.", "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": false, "required": ["claim", "outcome"], "properties": {"claim": {"description": "Claim id from the target's claims file.", "type": "string"}, "outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "notes": {"description": "What differs, or what was missing, stated factually.", "type": "string"}, "notebook": {"description": "Path of the notebook within the entry.", "type": "string"}, "output": {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}, "measured": {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}, "deviations": {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}, "assumed": {"description": "True w

findings {"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, 
[... 6 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "attempts/beest-2019-01.yaml",
 "content": "schema_version: 3\nid: beest-2019-01\ndatasets:\n- archive: ebrains\n  id: vkv1-x9c\n  version: v1\n  doi: 10.25493/VKV1-X9C\n  relation: primary\npaper: doi:10.2139/ssrn.3441090\ndate: 2026-12-21\nentry: beest-2019\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50872155161\noutcomes:\n- claim: fig1b-prf-model-fit\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig1b-prf-model-fit\n  measured: 0.9888\n  notes: The one deposited wide-field session (Focea_ExampleWFData.mat) was refitted with the\n    procedure of Code/pRF_examplecode.m. Of 160,000 fitted pixels, 33,817 have r of at least 0.75.\n    The highest-r pixel of the V1 stand-in has r = 0.9888 (p = 1.6e-25, 31 stimuli), above the\n    0.891 bound, and is also the highest-r pixel overall. The median r of V1 stand-in pixels above\n    0.75 is 0.961, and of all pixels above 0.75 it is 0.864.\n  deviations:\n  - One session of one bilaterally imaged mouse, the only one whose responses are deposited.\n  - The fit uses the deposited reduced set of 112,744 Gaussians (FWHM 20 to 119 deg); the Methods\n    state 376,431 and the code's comment says more than 300,000 were used for the paper.\n  - V1 is not delineated in the dataset. It is approximated as the largest region of uniform field\n    sign per hemisphere, with the smoothing and threshold of the Methods (Field-sign analysis,\n    equations 8 and 9), without the morphological processing of Garrett et al. that the Methods\n    cite; hemispheres are split by the sign of pRF azimuth.\n  - The fit is computed in closed form (the best non-negative gain maximises (tc'y)^2 / tc'tc),\n    which selects the same Gaussian as the code's loop over lscov fits.\n- claim: fig1d-prf-size-range\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig1d-prf-size-range\n  measured:\n  - 44.0\n  - 119.0\n  notes: Over the 33,817 thresholded pixels of the example session, the 1st and 99th percentiles\n    are 44.0 and 119.0 deg (reading a, both within the criterion); the 5th and 95th are 50.0 and\n    119.0 (reading b, low end outside 36 to 44). In the V1 stand-in both readings hold (44.0 to\n    110.0, and 44.0 to 95.0). The deposited Fig. 1h example hemisphere gives 54.5 to 104.0 (1st to\n    99th) and 56.0 to 99.5, its low end above 44. The high percentiles of the session sit at the\n    largest FWHM of the deposited Gaussian set, 119 deg, so the upper end is censored. The binned\n    means of all 22 hemispheres run from 34.7 to 116.1 deg.\n  deviations:\n  - The criterion pools thresholded pixels across mice; pixels are deposited for one session (and\n    one more hemisphere), so the range is that of one mouse, the case Fig. 1d itself shows.\n  - Pixels with r of at least 0.75 over the whole image are used, as the claim's criterion does\n    not restrict to V1; the V1 stand-in is shown as a variant.\n- claim: fig1d-small-prf-region\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The criterion needs per-hemisphere pRF size maps with the field-sign borders of V1, LM, AL\n    and RL for every imaged mouse. The dataset holds pixel-level data for one session only and no\n    visual-area maps for any mouse, and none of the 17 unilaterally imaged mice. The maps of the one\n    session are shown in the fig1b section without a judgement.\n- claim: fig1fg-smallest-at-focea\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig1fg-smallest-at-focea\n  measured:\n  - 5\n  - 20\n  notes: Averaged over the 22 deposited hemispheres (bins with more than 10 pixels and more than 3\n    hemispheres, as in FoceaPaper_Figure1_Createfigure.m), the azimuth bin of smallest pRF size is\n    +5 deg (46.4 deg FWHM) and the elevation bin is +20 deg (64.9 deg), under the code's count rule\n    and with every bin that has a value. The smallest bin among negative azimuths is -10 deg (54.2).\n    Per hemisphere, 17 of 22 azimuth minima and 18 of 22 elevation minima lie within 10 deg of\n    [0, 20].\n  deviations:\n  - Uses the authors' deposited bins (10 deg windows every 5 deg, inferred from the pixel counts);\n    the criterion's 5 deg reading needs pixels, which are not deposited.\n  - The deposited elevation counts are copies of the azimuth counts, so the code's eN > 10 rule\n    selects elevation bins by azimuth counts; a variant keeps every bin with a value. Both give 20.\n  - The file does not say that the binned pixels are V1 pixels; the code labels them Fig. 1f, whose\n    legend speaks of V1.\n- claim: fig1hi-prf-size-linear-in-r-eccentricity\n  outcome: partially_reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig1hi-prf-size-linear-in-r-eccentricity\n  measured:\n  - 0.781\n  - 0.782\n  notes: The mean of the 22 deposited per-hemisphere slopes is 0.781 (SD 0.171, range 0.439 to\n    1.152), within 0.78 +- 0.078. The example hemisphere refitted from its deposited pixels gives the\n    stored 0.8307 (r2 0.9346) by least squares and 0.8065 with the Methods' 1/r-eccentricity\n    weights. Per pixel, the mean r2 is 0.782 in hemisphere 1 (positive azimuths) and 0.838 in\n    hemisphere 2, so only one side exceeds the 0.81 of reading (b); 6 of 22 hemispheres exceed\n    0.9. Reading (a), on the across-mouse binned surface, could not be run. The measured r2 is the\n    lower of the two sides. The example slope is significant (p below 0.001).\n  deviations:\n  - 21 of the 22 slopes and all r2 values are the authors' stored regression results (hemistat,\n    MATLAB regstats, unweighted), read from the file; only the example hemisphere could be\n    recomputed from pixels, and it matches its stored result exactly.\n  - The Methods' weighted Nelder-Mead fit could be run on the example hemisphere only, where it is\n    solved exactly as weighted least squares (same minimum).\n  - Reading (a) of r2 needs the pooled pixel arrays MegaA, MegaE and MegaP that the figure code\n    loads and the file lacks.\n- claim: fig1-minimum-fit-location\n  outcome: blocked\n  blocked_by: data_missing\n  notes: All three readings need the pooled V1 pixels of each side or the across-mouse azimuth by\n    elevation surface. The figure code builds them from MegaA, MegaE and MegaP, which\n    FoceaPaper_WideFieldStats.mat does not hold; the file holds one-dimensional bins only.\n- claim: figs3a-higher-areas-larger-same-centre\n  outcome: blocked\n  blocked_by: data_missing\n  notes: No wide-field pixel data or area maps of LM, RL or PM are deposited for the bilaterally\n    imaged mice.\n- claim: fig1jk-cmf-vertical-meridian\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig1jk-cmf-vertical-meridian\n  notes: Reading (a), CMF from the Jacobian, as deposited in bins. In 22 of 22 hemispheres the mean\n    CMF at absolute azimuth below 30 deg exceeds that above 30 deg (median ratio 1.88). The\n    across-mouse CMF peaks at azimuth +10 deg (within 15 of 0) and at elevation +35 deg (15 deg from\n    20) under both count rules; at 20 deg it is 1.29e-3 against 1.33e-3 mm2/deg2 at the peak.\n  deviations:\n  - Reading (b), cortical area per 5 deg by 5 deg bin, needs pixel maps and was not run.\n  - Uses the authors' deposited bins and Jacobian values, and their copied elevation counts (see\n    fig1fg-smallest-at-focea), with a variant using every bin with a value.\n- claim: figs3b-binocularity-poor-predictor\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The binocular and full models need each pixel's azimuth, which is deposited for no\n    hemisphere (the example hemisphere has r-eccentricity and size only). The focea model's mean\n    per-pixel r2 over the 22 stored regressions is 0.810, the paper's 81%, but the comparison the\n    claim rests on cannot be made.\n- claim: figs4-not-due-to-morphing\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The sessions with the mouse rotated 16.6 deg relative to the screen are not in the\n    dataset, and the standard sessions exist only as bins and regression summaries.\n- claim: fig2c-ephys-weak-slope\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig2c-ephys-weak-slope\n  measured:\n  - 0.0380\n  - 0.0088\n  notes: 1794 sites in 89 penetrations of 28 MouseIDs, the paper's counts. Slope 0.0380 (SE\n    0.0095), r2 0.0088, p = 6.7e-05. Per MouseID the slope is positive in 16 of 28 (median 0.035).\n    Without the code's eccentricity cut the slope is 0.0057 (p = 0.5, 1873 sites), so the result\n    depends on that step.\n  deviations:\n  - Sites whose RF eccentricity from [0, 0] exceeds 50 deg are removed, as\n    FoceaPaper_Figure2_Createfigure.m does; the Methods do not state this step (79 sites).\n  - RF size is the stored Gaussian sigma times 2 sqrt(2 ln 2), as the code does (Methods equation 3).\n- claim: fig2c-rf-size-below-30\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig2c-rf-size-below-30\n  notes: Bins of 5 deg from 30 deg with at least 10 sites have means 25.29, 28.82, 27.28 and 25.14\n    deg (n 165, 110, 66, 46); all are below 30 under both readings. The largest bin mean is 28.82.\n- claim: fig2d-layers-similar-slopes\n  outcome: not_reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig2d-layers-similar-slopes\n  notes: With the criterion's sites (r2 above 0.33, 1783 sites in compartments) the superficial\n    slope is 0.0192 (p = 0.17), layer 4 0.0933 and deep 0.0569 (both p below 0.001), and the ANCOVA\n    interaction is F(2, 1777) = 4.666, p = 0.0095, so neither part holds. With the r2 above 0.3 of\n    the deposited code the layer counts are the paper's 1003, 337 and 452, the slopes 0.0323 (p =\n    0.0245), 0.0942 and 0.0570, and the interaction F(2, 1786) = 2.997, p = 0.0502, all as printed in\n    the paper; under that selection both parts hold. A reader is asked whether the claim should use\n    the Fig. 2d selection (questions/beest-2019.yaml).\n  deviations:\n  - Compartments follow the code's channel ranges around the CSD reversal (1 to r-1, r to r+4,\n    r+5 to 32, rounded up for a reversal at a half channel, which leaves that channel out); the\n    Methods say only that layers came from the current source density.\n  - The ANCOVA is the test of the layer by r-eccentricity interaction (separate slopes against\n    parallel lines, as MATLAB aoctool).\n- claim: figs5a-2p-cell-rf-size-flat\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:figs5a-2p-cell-rf-size-flat\n  notes: Per mouse (357, 826 and 558 cells), slopes of RF size on azimuth are not significant in\n    any mouse; on elevation they are significantly positive in M2 (p = 0.039) and M3 (p = 0.0038)\n    but not M1; on r-eccentricity significantly positive in M1 only (0.035, p = 0.043). No predictor\n    is significant in the same direction in all three, and the largest absolute r-eccentricity\n    slope is 0.035, below 0.2.\n  deviations:\n  - The cell file holds no r2 or BVI, so the reliability selection is taken as done by the authors.\n- claim: fig4c-cmf-azimuth-elevation\n  outcome: partially_reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig4c-cmf-azimuth-elevation\n  measured:\n  - 0.0131\n  - 0.0166\n  - 0.0285\n  - 0.0408\n  notes: Mean over three mice. Azimuth CMF within 15 deg of 0 ranges 0.0166 to 0.0285 mm/deg (mean\n    0.0214, inside 0.018 to 0.033 as a mean, not at every point), and is 1.64 times the periphery\n    beyond 15 deg (1.78 beyond 30). The periphery is 0.0131 mm/deg beyond 15 deg and 0.0120 beyond\n    30 deg, above the 0.009 to 0.011 bound, so the partial rule applies. Elevation CMF averages\n    0.0408 with the Methods' robust fit (half of the points within 0.036 to 0.044, not more than\n    half) and 0.0405 with the code's least-squares fit (all points within). The measured values\n    are the periphery beyond 15 deg, the lowest and highest binocular points, and the mean\n    elevation CMF.\n  deviations:\n  - The cortical rotation and foceal origin are the authors', as deposited (nx, ny); the\n    criterion's two rotation readings cannot be run, as the unrotated origin is not in the file.\n  - Equation 13 in the deposited code's form, x = sign(v) exp(log(abs(v) / a) / b), elevation\n    centred at 20 deg (code), least absolute residuals by Nelder-Mead from the least-squares\n    start.\n  - The code fits elevation by least squares, against the Methods' robust fit; both are shown.\n- claim: fig4e-scatter-increases-with-eccentricity\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig4e-scatter-increases-with-eccentricity\n  notes: Under reading (b), 10 deg sliding windows, the IQR slope is positive in all three mice\n    (0.0079, 0.0121, 0.0119 mm/deg) with p = 0.0000, 0.0001, 0.0000 under the claim's seed and at\n    most 0.0008 over the five seeds. Under reading (a), 10% bins, slopes 0.0091, 0.0089, 0.0109 with\n    p = 0.0053, 0.0106, 0.0001, so M2 misses 0.01 (0.0089 to 0.0106 over seeds). With the code's\n    least-squares eccentricity fit both readings give p below 0.01 in all three mice (2000 draws).\n  deviations:\n  - The null scrambles (permutes) the residuals of the original fit 10,000 times, the Methods'\n    scrambling and the criterion's standard number; the deposited code instead resamples cells and\n    refits before each scramble, with 3 draws.\n  - The eccentricity fit uses least absolute residuals (Methods); the code uses least squares, shown\n    as a variant.\n  - Cortical distance is hypot(nx, ny) and bins are restricted to centres between 0 and 50 deg, as\n    in the code.\n- claim: binocular-scatter-no-difference\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:binocular-scatter-no-difference\n  notes: Residual SD (azimuth fit) monocular minus binocular is -0.039, 0.015 and -0.053 mm in M1\n    to M3 (140/217, 516/310 and 331/227 cells), with p = 0.95, 0.24 and 1.00; p ranges over five\n    seeds 0.946 to 0.953, 0.242 to 0.252 and 0.9999 to 1.0. With the eccentricity-fit residuals p is\n    0.33, 1.00 and 0.65.\n- claim: fig4h-scatter-analysis-slope\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig4h-scatter-analysis-slope\n  measured: 0.2735\n  notes: At 400 um the slope is positive with p below 0.05 in all three mice under every reading,\n    and the mean slope increases from 50 to 400 um under every reading. The mean at 400 um is 0.2735\n    with the mean RF centre as the window's position (reading b, within 0.225 to 0.275), 0.2169\n    with the hull centroid of the code (reading a) and 0.1859 with the centre cell (reading c), both\n    outside. The minimum cell count does not matter at 400 um, where every window has 4 or more\n    cells. Per mouse at 400 um under reading (b) the slopes are 0.304, 0.246 and 0.271.\n  deviations:\n  - The criterion lists three readings of the window position; the claim holds under (b) only, and\n    the deposited code uses (a).\n  - Windows centred on every cell, the 1 deg area grid from -100 to 100 deg and 72 points per circle\n    follow FoceaPaper_Figure4_Createfigure.m.\n- claim: fig4i-cell-number-not-related\n  outcome: not_reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig4i-cell-number-not-related\n  notes: At 400 um the number of cells per window falls with r-eccentricity in M1 (p below 0.0001,\n    slope -1.27 cells per deg with the hull centroid) and M3 (p = 0.021, -0.30), and not in M2 (p =\n    0.57), under readings (a) and (b); with the centre cell's r-eccentricity, as the code's Fig. 4i\n    plot uses, p is below 0.002 in all three. Over all four window sizes the relation is\n    significant in 8 of 12 mouse and size combinations with the hull centroid. Windows at the edge\n    of the imaged V1, which hold fewer cells, are at larger r-eccentricity in these maps.\n- claim: fig5c-raw-image-slope-approaches-widefield\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig5c-raw-image-slope-approaches-widefield\n  notes: At 400 um the raw-image slopes are 0.511, 0.378 and 0.515 (grid of 50 pixels), mean\n    0.468, and 0.474 on a 25-pixel grid; both means lie in 0.39 to 1.17. They exceed the cell-body\n    slopes in all three mice with the hull centroid (cell mean 0.217) and with the mean centre (cell\n    mean 0.274). Mean raw slopes rise with window size, 0.055, 0.143, 0.313 and 0.468.\n  deviations:\n  - The raw-image maps are the authors' smoothed, fitted and stitched maps as deposited.\n  - Window placement follows the code (every 50 pixels); every-pixel placement (about 5.9 million\n    windows per map and size) was not run, and a 25-pixel grid stands in as the denser reading.\n- claim: fig5d-raw-intercept-matches-widefield\n  outcome: partially_reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig5d-raw-intercept-matches-widefield\n  measured: 54.75\n  notes: Mean intercepts over three mice are 33.5, 36.9, 42.1 and 54.7 deg at 50, 100, 200 and 400\n    um (code grid; 33.6, 36.8, 42.2 and 54.6 on the 25-pixel grid). The 400 um value lies in 36 to\n    55 and the 50 um value is below 36, but the 100 um value is above 36, so the criterion's\n    requirement at 100 um fails by under 1 deg.\n- claim: figs6-neuropil-scatter-steeper\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:figs6-neuropil-scatter-steeper\n  notes: At 400 um, neuropil scatter slopes are 0.272, 0.148 and 0.137 deg per deg against cell\n    slopes 0.101, 0.065 and 0.028 (mean-centre reading; ratios 2.26 to 4.83, and 2.55 to 6.32 with\n    the hull centroid). Mean neuropil scatter is below the cell scatter in each mouse (9.30 against\n    10.90, 10.83 against 11.77, 10.50 against 12.12 deg). The response to reviewers' \"more than\n    double\" holds in all three.\n  deviations:\n  - The scatter of cells uses windows of 400 um centred on each cell and the same measure as the\n    code's raw-image scatter (mean Euclidean distance from the mean RF centre); the deposited code\n    has no Supplementary Fig. 6 script.\n- claim: fig6c-higher-area-rf-size\n  outcome: reproduced\n  notebook: reproduce_beest_2019.ipynb\n  output: claim:fig6c-higher-area-rf-size\n  measured:\n  - 0.182\n  - 0.244\n  notes: LM slope 0.182 (p = 9.5e-05, n 959) and AL 0.244 (p = 0.001, n 593); RL 0.080 (p =\n    0.081), AM 0.092 (p = 0.19), PM -0.121 (p = 0.19).\n  deviations:\n  - The table has no mouse column, so the reading with mouse as covariate could not be run; cells\n    are pooled, as in FoceaPaper_Figure6_Createfigure.m.\n- claim: fig7-acuity-higher-at-focea\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The go/no-go detection task data are in no file of the dataset, though the paper's Data\n    availability statement says all data are at this DOI. The paper names no other deposit.\n- claim: fig7c-focea-above-lateral\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig7-acuity-higher-at-focea; the behavioural data are not in the dataset.\n- claim: fig8b-focea-in-binocular-zone\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The head and eye tracking of freely moving mice is in no file of the dataset, nor named\n    elsewhere by the paper.\n- claim: fig8d-focea-elevation-stabilized\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The eye and head tracking data are not in the dataset.\n- claim: fig8d-focea-elevation-less-variable\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The eye and head tracking data are not in the dataset.\n- claim: figs8-torsion-gain\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The torsion measurements in head-fixed, tilted mice are not in the dataset.\n- claim: fig8e-foe-near-focea\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The object-tracking recordings and the chamber model are not in the dataset.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The dataset holds none of the behavioural data (go/no-go acuity task, Fig. 7) or the\n    head and eye tracking of freely moving mice (Fig. 8), though the paper's Data availability\n    statement says all data are at this DOI. Seven of the paper's findings cannot be tested.\n  notebook: reproduce_beest_2019.ipynb\n  output: finding-behaviour-missing\n- kind: data_missing\n  about: data\n  severity: major\n  statement: Wide-field data are deposited as per-hemisphere bins and stored regression results for\n    11 mice, with pixel-level data for one session and one hemisphere only. The pooled pixel\n    arrays that the deposited figure code loads (MegaA, MegaE, MegaP) are not in\n    FoceaPaper_WideFieldStats.mat, and there are no visual-area maps, no data of the 17\n    unilaterally imaged mice and no rotated-mouse sessions. Five wide-field findings cannot be\n    tested and two others only on the authors' summaries.\n  notebook: reproduce_beest_2019.ipynb\n  output: finding-widefield-pixels-missing\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: In FoceaPaper_WideFieldStats.mat the elevation-bin counts eN are identical to the\n    azimuth-bin counts aN in all 22 hemispheres; 41 elevation bins hold a mean pRF size while their\n    count is 0. The code's rule eN > 10 for Fig. 1f therefore selects elevation bins by azimuth\n    counts.\n  notebook: reproduce_beest_2019.ipynb\n  output: finding-elevation-counts-copied\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: In RF_analysis_everything.mat the MouseID and the animal name of a penetration\n    disagree. MouseIDs 10, 12, 13, 15 and 28 each carry two names, and the names Zeus and Lead each\n    carry two MouseIDs (31 names, 28 IDs). The paper's 28 mice match the IDs; the files do not say\n    which identifier is right.\n  notebook: reproduce_beest_2019.ipynb\n  output: finding-ephys-mouse-ids\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The higher-area table (Focea_HigherAreas.mat) has no mouse column, the cell file has no\n    r2 or BVI for its cells, and the wide-field bins do not say which pixels (V1 or all) they\n    hold or which hemisphere is left. Per-mouse analyses of higher areas and the reliability\n    selection cannot be checked.\n- kind: code_mismatch\n  statement: The deposited code for Fig. 2d keeps sites with r2 > 0.3, where the Methods state a\n    cut-off of 0.33; the paper's Fig. 2d counts (1003, 337, 452) and ANCOVA (F2,1786 = 3, p = 0.05)\n    come from 0.3. The code also removes sites with RF eccentricity above 50 deg from [0, 0] before\n    the Fig. 2c regression, a step the Methods do not state and on which the reported slope depends\n    (0.038 with it, 0.006 without).\n- kind: code_mismatch\n  statement: The deposited code for the Fig. 4e bootstrap tests sets nboots = 3, so its null\n    distributions have three values and cannot give the reported p < 0.01; the number of draws the\n    paper used is not stated.\n"
}
```

```
File created successfully at: attempts/beest-2019-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p="attempts/beest-2019-01.yaml"; s=open(p).read()
a="""The minimum cell count does not matter at 400 um, where every window has 4 or more
    cells."""
b="""The minimum cell count does not matter at 400 um, where no window has fewer than 3
    cells."""
assert a in s; s=s.replace(a,b)
a=""" Windows at the edge
    of the imaged V1, which hold fewer cells, are at larger r-eccentricity in these maps."""
assert a in s; s=s.replace(a,"")
open(p,"w").write(s)
import yaml; d=yaml.safe_load(open(p)); print(len(d["outcomes"]), "outcomes", len(d["findings"]), "findings")
EOF
grep -c "^- id:" claims/beest-2019.yaml; python tools/entry.py check entries/beest-2019 2>&1 | tail -15
```

```
30 outcomes 7 findings
30
0 error(s)
```

**Agent calls Bash**

```bash
grep -nE "^\s+[^:]*[^ ]: .*: " attempts/beest-2019-01.yaml questions/beest-2019.yaml | grep -v "^\S*:\s*- " | head; grep -nE "^\s{4}.*: " attempts/beest-2019-01.yaml | head; grep -n "—\|rather" attempts/beest-2019-01.yaml questions/beest-2019.yaml entries/beest-2019/README.md entries/beest-2019/focea.py $TMPDIR/gen/*.py | head
```

```
15:    name: CatalystNeuro
17:    harness: Claude Code
18:    model: claude-opus-5-5
19:    protocol: pilot-20
21:    platform: GitHub Actions
22:    url: https://github.com/encorescience/encore-registry/actions/runs/50872155161
```

**Agent**

Record written and the check passes. Re-running the entry, since the notebook text changed.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/beest-2019 2>&1 | tail -5; date -u
```

```
Mon Dec 21 19:54:08 UTC 2026
Installed kernelspec registry-beest-2019 in executed/beest-2019/.venv/share/jupyter/kernels/registry-beest-2019
0 error(s)
pass  reproduce_beest_2019.ipynb  (701 s)
Mon Dec 21 20:05:58 UTC 2026
```

**Agent**

Confirming the conclusions still match the final executed outputs, then handing over.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'EOF'
import nbformat,re
nb=nbformat.read("executed/beest-2019/reproduce_beest_2019.ipynb",4)
out={}
for c in nb.cells:
    if c.cell_type=="code":
        t="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
        if any(o.output_type=="error" for o in c.outputs): print("ERROR",c.metadata.get("tags"))
        for tg in c.metadata.get("tags",[]): out[tg]=t
# spot-check key numbers
checks={"claim:fig1b-prf-model-fit":["0.9888","0.961","0.864"],"claim:fig2d-layers-similar-slopes":["4.666","0.0095","2.997","0.0502","1783"],
"claim:fig2c-ephys-weak-slope":["0.0380","0.0088","6.7e-05"],"claim:fig1hi-prf-size-linear-in-r-eccentricity":["0.781","0.782","0.838","0.8065"],
"claim:fig4h-scatter-analysis-slope":["0.2735","0.2169","0.1859"],"claim:fig5d-raw-intercept-matches-widefield":["54.7","33.5","36.9"],
"claim:fig4i-cell-number-not-related":["8 of 12"],"claim:fig1jk-cmf-vertical-meridian":["22 of 22","+10","+35"]}
for k,v in checks.items():
    print(k, [x for x in v if x not in out[k]] or "all present")
print(nb.cells[-1].outputs[0]["text"])
EOF
python tools/entry.py handover entries/beest-2019 2>&1 | tail -5; ls executed/beest-2019/handover
```

```
Exit code 2
claim:fig1b-prf-model-fit all present
claim:fig2d-layers-similar-slopes all present
claim:fig2c-ephys-weak-slope all present
claim:fig1hi-prf-size-linear-in-r-eccentricity all present
claim:fig4h-scatter-analysis-slope all present
claim:fig5d-raw-intercept-matches-widefield all present
claim:fig4i-cell-number-not-related ['8 of 12']
claim:fig1jk-cmf-vertical-meridian all present
notebook ran in 11.6 min; peak memory 3.4 GB

Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
ls: cannot access 'executed/beest-2019/handover': No such file or directory
```

**Agent calls Bash**

```bash
sed -i 's/    plot uses, p is below 0.002 in all three. Over all four window sizes the relation is\n//' attempts/beest-2019-01.yaml; python - <<'EOF'
p="attempts/beest-2019-01.yaml"; s=open(p).read()
a="""Over all four window sizes the relation is
    significant in 8 of 12 mouse and size combinations with the hull centroid."""
assert a in s
s=s.replace(a,"""Over all four window sizes p exceeds 0.05
    in only 4 of 12 mouse and size combinations with the hull centroid.""")
open(p,"w").write(s)
EOF
python tools/entry.py handover entries/beest-2019 2>&1 | tail -5; ls executed/beest-2019/handover; python tools/entry.py check entries/beest-2019 2>&1 | tail -2; git status --short; date -u
```

```
wrote executed/beest-2019/handover
beest-2019.yaml
focea.py
reproduce_beest_2019.ipynb
0 error(s)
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
?? attempts/beest-2019-01.yaml
?? entries/beest-2019/
?? questions/beest-2019.yaml
?? scripts
Mon Dec 21 20:06:35 UTC 2026
```

**Agent**

I finished steps 1 to 5 and ran the handover (step 6). The handover files are in `executed/beest-2019/handover/`. The entry passes `tools/entry.py check` with 0 errors, and its last `all` run passed in 11.7 min. Nothing is committed.

## 1. Outcomes (30 claims)

| Claim | Outcome |
|---|---|
| fig1b-prf-model-fit | reproduced: r = 0.9888 on the one deposited session |
| fig1d-prf-size-range | reproduced: 1st to 99th percentile 44 to 119 deg, one session |
| fig1fg-smallest-at-focea | reproduced: minimum at azimuth +5, elevation +20, from the deposited bins |
| fig1hi-prf-size-linear-in-r-eccentricity | partially reproduced: mean slope 0.781, but per-pixel r2 is 0.782 and 0.838 by side, so one side is below 0.81 |
| fig1jk-cmf-vertical-meridian | reproduced |
| fig2c-ephys-weak-slope | reproduced: 1794 sites, slope 0.0380, r2 0.0088 |
| fig2c-rf-size-below-30 | reproduced |
| fig2d-layers-similar-slopes | not reproduced under the criterion's sites (r2 > 0.33); see the question below |
| figs5a-2p-cell-rf-size-flat | reproduced |
| fig4c-cmf-azimuth-elevation | partially reproduced: peripheral CMF is 0.013, outside 0.009 to 0.011 |
| fig4e-scatter-increases-with-eccentricity | reproduced under reading (b) |
| binocular-scatter-no-difference | reproduced |
| fig4h-scatter-analysis-slope | reproduced under reading (b): 0.2735; the code's hull-centroid reading gives 0.217 |
| fig4i-cell-number-not-related | not reproduced: p < 0.05 in M1 and M3 |
| fig5c-raw-image-slope-approaches-widefield | reproduced |
| fig5d-raw-intercept-matches-widefield | partially reproduced: the 100 um intercept is 36.9, not below 36 |
| figs6-neuropil-scatter-steeper | reproduced |
| fig6c-higher-area-rf-size | reproduced: LM 0.182, AL 0.244 |
| fig1d-small-prf-region, fig1-minimum-fit-location, figs3a, figs3b, figs4 | blocked: data_missing |
| fig7 (2 claims), fig8b, fig8d (2), figs8, fig8e | blocked: data_missing |

## 2. Dataset

- **Version:** v1 is the only one published (EBRAINS lists a single version), so it is both the newest and the one the paper's DOI points to.
- **Contents:** derived data plus the authors' figure code. Inputs: none; the deposited `Code/` was read in place of the GitHub copy.
- **Findings:**
  - Major: the behaviour and eye-tracking data of Figs. 7 and 8 are not in the dataset, although the paper says all data are at this DOI.
  - Major: wide-field data are bins and stored regressions only, with pixels for one session and one hemisphere. The pooled pixel arrays the figure code loads (`MegaA`, `MegaE`, `MegaP`) are missing, and there are no area maps.
  - Minor: the elevation-bin counts `eN` are copies of the azimuth counts `aN` in all 22 hemispheres.
  - Minor: in the ephys table, five MouseIDs carry two animal names and two names carry two IDs.
  - Minor: the higher-area table has no mouse column, and the cell file has no r2 or BVI.
- **Paper-side findings:**
  - The Fig. 2d code uses r2 > 0.3 where the Methods say 0.33.
  - The Fig. 2c code drops sites with eccentricity above 50 deg, a step the Methods do not state. The slope depends on it (0.038 with it, 0.006 without).
  - The Fig. 4e code's null distribution has only 3 draws.
- **Assumptions:** none recorded. Every outcome either holds under all readings or names the reading it holds under.
- **Questions for the paper's authors:** none filed.
- **Question to a reader** (`questions/beest-2019.yaml`, fig2d): should the claim use the Fig. 2d selection (r2 > 0.3)? With it, the paper's counts (1003, 337, 452), slopes and ANCOVA (F(2,1786) = 3.00, p = 0.0502) come out exactly, and both parts of the criterion hold.

## 3. Where the protocol was unclear or did not fit

1. **Results that exist only as the authors' stored outputs** (21 of 22 hemisphere regressions, the binned CMF). "Compute every result from the data" does not say whether reading these from the dataset is allowed. I used them, recomputed the one hemisphere that has pixels (it matches exactly), and recorded it as a deviation.
2. **The clock check (step 2) does not apply:** no file holds time series. I said so in the notebook and the README.
3. **V1 is not delineated in the dataset.** I approximated it from field sign without the Garrett et al. steps and stated this. The result is the same pixel over all pixels.
4. **No partial rule in several criteria** (fig2d, fig5d). Where part of a criterion held, I used `partially_reproduced` from the protocol's general definition.
5. **Readings that cannot be run here** (rotation, 5 deg bins, binned-surface r2, every-pixel windows). The protocol does not say how to record a reading that cannot be run. I listed each as a deviation; for windows at every pixel I used a denser grid as a stand-in.
6. **The data proxy answers no HEAD requests and the KG listing sometimes returns 500**, so `fsspec.open` cannot list files. The listing uses `requests` with retries; the files stream through `fsspec`.
7. **MATLAB tables (MCOS) need mat-io, which only opens paths.** I gave it an in-memory `open`, so nothing goes to disk.

## 4. Runtime and failures

- The notebook takes 11.6 min with a peak of 3.4 GB; the wide-field refit is 3.5 min of that.
- I ran the entry three times in all: once in a dev environment and twice with `entry.py all`. The session ran from 18:44 to about 20:07 UTC.
- The only failures were transient proxy 500s, handled by retries.
- Untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others) appeared in the working tree; I left them alone.

## End of run

61 turns, 68 minutes, $6.10 at API prices, result: success.
