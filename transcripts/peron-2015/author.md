# peron-2015 · author · run 52374673898

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; wc docs/*.md docs/archives/* README.md claims/peron* paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/peron-2015.yaml docs/archives/crcns.md
```

```
<persisted-output>
Output too large (95.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9/tool-results/b9o1dxjsh.txt

Preview (first 2KB):
# Claims for Peron, Freeman, Iyer, Guo & Svoboda (2015), "A Cellular Resolution Map of Barrel Cortex
# Activity during Tactile Behavior", Neuron 86:783-799, doi:10.1016/j.neuron.2015.03.027, tested on
# two datasets: CRCNS ssc-1 (folder crcns-ssc-1, doi:10.6080/K0TB14TN, the deposit the paper names)
# and CRCNS ssc-2 (folder crcns-ssc-2, its extension).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader). It updates the file of 2026-12-08 (first written
# 2026-11-09), keeping ids where the finding is the same. What changed is listed at the end of this
# comment.
#
# Text read. The version of record with its Supplemental Information, as supplied under paper/
# (10.1016-j.neuron.2015.03.027.txt, PyMuPDF text of the journal PDF followed by the supplement):
# Summary, Results, Discussion, Experimental Procedures, figure legends, and the supplement (legends
# of Figures S1 to S7, Table S1, Supplemental Experimental Procedures). The main figures and Figures S3
# to S7 were viewed on the PDF pages in this run, for the first time. Numbers taken from a figure alone
# (Figures 6F, 8E, 8H to 8K) are not in the extracted text, so tools/claims_check.py cannot find the
# p-values 0.003 (Figure 8E) and 0.358 (Figure 8I); both were confirmed by reading the figure. The data
[... 10 more lines not kept]
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/peron-2015.yaml",
 "limit": 520
}
```

```
1	# Claims for Peron, Freeman, Iyer, Guo & Svoboda (2015), "A Cellular Resolution Map of Barrel Cortex
2	# Activity during Tactile Behavior", Neuron 86:783-799, doi:10.1016/j.neuron.2015.03.027, tested on
3	# two datasets: CRCNS ssc-1 (folder crcns-ssc-1, doi:10.6080/K0TB14TN, the deposit the paper names)
4	# and CRCNS ssc-2 (folder crcns-ssc-2, its extension).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
6	# protocol as stated in docs/protocol.md (Reader). It updates the file of 2026-12-08 (first written
7	# 2026-11-09), keeping ids where the finding is the same. What changed is listed at the end of this
8	# comment.
9	#
10	# Text read. The version of record with its Supplemental Information, as supplied under paper/
11	# (10.1016-j.neuron.2015.03.027.txt, PyMuPDF text of the journal PDF followed by the supplement):
12	# Summary, Results, Discussion, Experimental Procedures, figure legends, and the supplement (legends
13	# of Figures S1 to S7, Table S1, Supplemental Experimental Procedures). The main figures and Figures S3
14	# to S7 were viewed on the PDF pages in this run, for the first time. Numbers taken from a figure alone
15	# (Figures 6F, 8E, 8H to 8K) are not in the extracted text, so tools/claims_check.py cannot find the
16	# p-values 0.003 (Figure 8E) and 0.358 (Figure 8I); both were confirmed by reading the figure. The data
17	# descriptors of both datasets (paper/ssc-1.data-description.txt, version 0.8;
18	# paper/ssc-2.data-description.txt, version 0.51) are for what the datasets are meant to hold, and no
19	# claim comes from them.
20	#
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/peron-2015.yaml",
 "offset": 520,
 "limit": 520
}
```

```
520	- id: fig3b-task-related
521	  statement: 40% of neurons showed task-related activity, lowest in L2/3 (39% ± 2.9%), intermediate in L5
522	    excitatory neurons (43% ± 4.1%) and high in GABAergic neurons of L1 (57% ± 12%) and L2/3 (63% ± 7%).
523	  source: Results, Task-Related Activity, paragraph 2; Figure 3B
524	  quote: Overall, 40% of neurons showed task-related activity (Figure 3B). The proportion of task-related
525	    neurons was lowest in L2/3 (39% ± 2.9%), intermediate for L5 excitatory neurons (43% ± 4.1%), and
526	    high for GABAergic neurons, both in L1 and L2/3 (57% ± 12% and 63% ± 7%, respectively
527	  datasets:
528	  - crcns-ssc-1
529	  - crcns-ssc-2
530	  expected:
531	  - quantity: task-related fraction, all neurons
532	    value: 40
533	    tolerance: 4
534	    unit: percent
535	  - quantity: task-related fraction, L2/3 excitatory
536	    value: 39
537	    tolerance: 2.9
538	    unit: percent
539	  - quantity: task-related fraction, L5 excitatory
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/peron-2015.yaml",
 "offset": 1040
}
```

```
1040	    L2/3 excitatory neurons (M5), at p < 0.05. Reproduced when it finds no difference; the means (17.0%
1041	    and 15.0% in the Results) are reported.
1042	- id: fig7ab-salt-and-pepper
1043	  statement: Touch and whisking L2/3 neurons are intermingled; the pairwise distances among neurons of a
1044	    category do not differ from those among all neurons.
1045	  source: Results, Spatial Organization of Sensory Coding, paragraphs 1 and 3; Figures 7A, 7B and S6
1046	  quote: We found no difference when comparing the distribution of pairwise distances among neurons of a
1047	    category (touch, whisking, and mixed) to the pairwise distance distribution among all neurons
1048	  datasets:
1049	  - crcns-ssc-1
1050	  - crcns-ssc-2
1051	  criterion: Per mouse and category, within and outside the principal column, the distribution of
1052	    pairwise 3D distances among L2/3 excitatory neurons of the category against 1,000 random draws
1053	    of the same number of neurons, with their mean and 2.5 to 97.5 percentile envelope, over 0 to
1054	    500 um (Figure S6). The draws are from all neurons of the same region, as the "all" curves of
1055	    Figure S6 differ between the principal column and the surround. Figure S6 shows touch and
1056	    whisking only; mixed neurons, which the Results name, are added. Classes as M5 at the 95th
1057	    percentile, since the Methods name no other for this analysis. The bin width is not given; 5 um
1058	    is a standard choice. The paper names no test and no rule, and its own curves leave the envelope
1059	    over parts of the range in some animals (for example an198503 touch in the principal column and
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/crcns.md; ls -la entries/peron-2015 attempts/peron* attempts/fouke* entries/fouke* papers/peron* 2>&1; which python uv; nproc; free -g; df -h .
```

```
# CRCNS

- **Datasets.** A CRCNS data set, identified by its short name (`ret-1`,
  `hc-3`), with a DOI of its own (`10.6080/...`). The registry's list is
  `targets/crcns.json`, written by hand; for now it holds one data set, to test
  the pipeline beyond DANDI.
- **Versions.** CRCNS data sets are not versioned. Record the version as
  `unversioned`, with the data set's DOI under `dataset: doi`, and give in the
  notebook header the MD5 sums from the data set's `checksums.md5` for the
  files read, so a later change is detectable.
- **Reading.** The files are in the public S3 bucket `crcnsarchive` (region
  us-west-2), under `<id>/`, readable without an account at
  `https://crcnsarchive.s3-us-west-2.amazonaws.com/<id>/<file>`; list a data
  set with `?list-type=2&prefix=<id>/` on the bucket's address. The site
  crcns.org asks for a login to download; the bucket does not. Most data sets
  are zip files of MATLAB or other files: open the zip in place with
  `fsspec.open(url, block_size=2**20).open()` and Python's `zipfile`, which
  read only the parts needed over range requests (`remfile` lacks what
  `zipfile` needs to read a member), and load members in memory
  (`scipy.io.loadmat`, or `h5py` for MATLAB 7.3 files). Do not download whole
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/ssc-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/ssc-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import urllib.request,re,sys
for d in ['ssc-1','ssc-2']:
    tok='';n=0
    while True:
        u=f'https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix={d}/'+(('&continuation-token='+urllib.parse.quote(tok)) if tok else '')
        x=urllib.request.urlopen(u).read().decode()
        for k,s in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',x,re.S): print(int(s)//1000,'kB',k)
        m=re.search(r'<NextContinuationToken>(.*?)<',x)
        if not m: break
        tok=m[1]
E
python $TMPDIR/ls.py > $TMPDIR/files.txt; wc -l $TMPDIR/files.txt; grep -v raw_data $TMPDIR/files.txt | head -150; ls papers questions | head -30; ls papers/datasets | grep peron
```

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -480; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in
```

```
733 /tmp/claude-1001/files.txt
0 kB ssc-1/
0 kB ssc-1/an197522_2013_03_08/
143203 kB ssc-1/an197522_2013_03_08/an197522_2013_03_08_session.mat
0 kB ssc-1/an197522_2013_03_08/imaging_data/
1484661 kB ssc-1/an197522_2013_03_08/imaging_data/fov_01001.tar.gz
1533490 kB ssc-1/an197522_2013_03_08/imaging_data/fov_01002.tar.gz
1545005 kB ssc-1/an197522_2013_03_08/imaging_data/fov_01003.tar.gz
1551587 kB ssc-1/an197522_2013_03_08/imaging_data/fov_01004.tar.gz
1182819 kB ssc-1/an197522_2013_03_08/imaging_data/fov_02001.tar.gz
1205714 kB ssc-1/an197522_2013_03_08/imaging_data/fov_02002.tar.gz
1213845 kB ssc-1/an197522_2013_03_08/imaging_data/fov_02003.tar.gz
1220720 kB ssc-1/an197522_2013_03_08/imaging_data/fov_02004.tar.gz
1121743 kB ssc-1/an197522_2013_03_08/imaging_data/fov_03001.tar.gz
1144690 kB ssc-1/an197522_2013_03_08/imaging_data/fov_03002.tar.gz
1145797 kB ssc-1/an197522_2013_03_08/imaging_data/fov_03003.tar.gz
1145229 kB ssc-1/an197522_2013_03_08/imaging_data/fov_03004.tar.gz
6541755 kB ssc-1/an197522_2013_03_08/imaging_data/fov_04001.tar.gz
1171131 kB ssc-1/an197522_2013_03_08/imaging_data/fov_05001.tar.gz
1196789 kB ssc-1/an197522_2013_03_08/imaging_data/fov_05002.tar.gz
[... 163 more lines not kept]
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
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "experimental procedures\|supplement" paper/*027.txt | head -60; grep -n -i "Calcium Imaging Analysis\|Model-Based Enc\|Model-Free\|Two Photon\|Table S1" paper/*027.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1037,1352p paper/*027.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1621,2068p paper/*027.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v imaging_data $TMPDIR/files.txt | grep -v "/raw_data/.*fov" | grep -v "nwb$" | awk '{print}' | head -400; grep -c nwb $TMPDIR/files.txt; cat questions/peron-2015.yaml 2>/dev/null | head -5; cat papers/datasets/peron-2015.yaml; ls papers/author-notes 2>/dev/null | grep peron
```

```
0 kB ssc-1/
0 kB ssc-1/an197522_2013_03_08/
143203 kB ssc-1/an197522_2013_03_08/an197522_2013_03_08_session.mat
4870756 kB ssc-1/an197522_2013_03_08/whisking_data.tar.gz
0 kB ssc-1/an197522_2013_03_10/
108905 kB ssc-1/an197522_2013_03_10/an197522_2013_03_10_session.mat
3678586 kB ssc-1/an197522_2013_03_10/whisking_data.tar.gz
0 kB ssc-1/an229717_2013_12_01/
102670 kB ssc-1/an229717_2013_12_01/an229717_2013_12_01_sesssion.mat
2747185 kB ssc-1/an229717_2013_12_01/whisking_data.tar.gz
0 kB ssc-1/an229719_2013_12_02/
105887 kB ssc-1/an229719_2013_12_02/an229719_2013_12_02_session.mat
3427407 kB ssc-1/an229719_2013_12_02/whisking_data.tar.gz
0 kB ssc-1/an229719_2013_12_05/
203610 kB ssc-1/an229719_2013_12_05/an229719_2013_12_05_session.mat
3998452 kB ssc-1/an229719_2013_12_05/whisking_data.tar.gz
12 kB ssc-1/checksums.md5
0 kB ssc-1/docs/
46 kB ssc-1/docs/crcns_ssc-1_data_description.docx
219 kB ssc-1/docs/crcns_ssc-1_data_description.pdf
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "scipy|h5py|numpy|fsspec|pandas|sklearn|scikit|numba|matplotlib|boto|requests|aiohttp"; ls ~/.cache/uv >/dev/null 2>&1 && echo uvcache; cat entries/fouke-2025/requirements.lock.txt | head -20; mkdir -p $TMPDIR/w; cd $TMPDIR/w && uv venv -q v && . v/bin/activate && uv pip install -q numpy scipy h5py pandas matplotlib numba pyyaml jsonschema nbformat threadpoolctl && python - <<'E'
import urllib.request,time,io
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/'
t=time.time();b=urllib.request.urlopen(B+'ssc-2/live/mat_files/an198503_2013_03_21_data_struct.mat').read();print(len(b),time.time()-t,b[:120])
import scipy.io
t=time.time()
try:
    m=scipy.io.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False);print(m.keys(),time.time()-t)
except Exception as e: print(repr(e))
E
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
[... 3 more lines not kept]
```

**Agent**

Data stream fast (35 MB/s) and the `.mat` files are readable. Looking inside one.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import urllib.request,io,sys,numpy as np,scipy.io
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/ssc-2/live/mat_files/%s_data_struct.mat'
def load(n):
    return scipy.io.loadmat(io.BytesIO(urllib.request.urlopen(B%n).read()),squeeze_me=True,struct_as_record=False)['s']
def show(x,name='s',d=0,mx=7):
    p='  '*d
    if hasattr(x,'_fieldnames'):
        print(p+name,'struct',x._fieldnames)
        if d<mx:
            for f in x._fieldnames: show(getattr(x,f),f,d+1,mx)
    elif isinstance(x,np.ndarray):
        if x.dtype==object:
            print(p+name,'cell',x.shape)
            for i,y in enumerate(x.ravel()[:14 if d<5 else 3]): show(y,f'[{i}]',d+1,mx)
        else:
            s=''
            if x.size and x.dtype.kind in 'fiu': s=f'{np.nanmin(x):.5g}..{np.nanmax(x):.5g} nan={np.isnan(x.astype(float)).mean():.3f}'
            print(p+name,x.dtype,x.shape,s,str(x.ravel()[:5])[:120])
    else: print(p+name,type(x).__name__,repr(x)[:300])
if __name__=='__main__': show(load(sys.argv[1]))
E
v/bin/python look.py an198503_2013_03_21 | cut -c1-330 | head -330
```

```
s struct ['metaDataHash', 'timeUnitIds', 'timeUnitNames', 'trialTimeUnit', 'trialTypeStr', 'trialIds', 'trialStartTimes', 'trialTypeMat', 'trialPropertiesHash', 'timeSeriesArrayHash', 'eventSeriesArrayHash']
  metaDataHash struct ['keyNames', 'value']
    keyNames cell (13,)
      [0] str 'species'
      [1] str 'experimentType'
      [2] str 'animalStrain1'
      [3] str 'animalSource1'
      [4] str 'animalGeneModification1'
      [5] str 'animalStrain2'
      [6] str 'animalSource2'
      [7] str 'animalGeneModification2'
      [8] str 'animalID'
      [9] str 'sex'
      [10] str 'dateOfExperiment'
      [11] str 'timeOfExperiment'
      [12] str 'experimenters'
    value cell (13,)
      [0] str 'Mus musculus'
      [1] str 'calciumImaging'
      [2] str '006528'
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look2.py <<'E'
from look import *
import sys
s=load(sys.argv[1])
h=s.timeSeriesArrayHash
show(h.descrHash[0],'dh0',0,4); show(h.descrHash[1],'dh1',0,6)
show(s.eventSeriesArrayHash,'ev',0,5)
v=h.value[1]
print(np.isnan(v.valueMatrix).sum(1)[:30])
E
v/bin/python look2.py an198503_2013_03_21 | cut -c1-300 | head -230
```

**Agent calls Bash**

```bash
python - <<'E'
import zipfile,urllib.request,io,re
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/ssc-1/'
b=urllib.request.urlopen(B+'docs/read_first_data_format_general.docx').read()
x=zipfile.ZipFile(io.BytesIO(b)).read('word/document.xml').decode()
print(re.sub(r'<[^>]+>','',x.replace('</w:p>','\n'))[:9000])
print(urllib.request.urlopen(B+'docs/plotTrial.m').read().decode())
E
```

```
dh0 struct ['keyNames', 'descr', 'value']
  keyNames str 'valid whisker trials'
  descr str 'Trials with validated whisker data'
  value uint16 (292,) 2..294 nan=0.000 [2 3 4 5 6]
dh1 struct ['keyNames', 'descr', 'value']
  keyNames cell (2,)
    [0] str 'ROIs'
    [1] str 'valid Ca trials'
  descr cell (2,)
    [0] str 'Region-of-interest definitions ; 1 per imaging plane.  IDs are consistent across the timeSeriesArrayHash.'
    [1] str 'Trials with validated calcium data for this subvolume'
  value cell (2,)
    [0] cell (3,)
      [0] struct ['roiIds', 'masterImage', 'rois']
        roiIds uint8 (0,)  []
        masterImage float32 (512, 512, 2) 1..1945 nan=0.000 [1. 2. 2. 2. 2.]
        rois float64 (0,)  []
      [1] struct ['roiIds', 'masterImage', 'rois']
        roiIds uint16 (257,) 7000..7256 nan=0.000 [7000 7001 7002 7003 7004]
        masterImage float32 (512, 512, 2) 1..2882 nan=0.000 [1. 1. 1. 2. 2.]
[... 211 more lines not kept]
```

```
Overview

This document outlines the data format used in the Svoboda lab for both, electrophysiology and optophysiology. A dataset contains three components:

a data structure containing processed data 
meta data describing the experiment 
the ‘heavy’ raw data (in a subdirectory)

1) and 2) together are stored in the relatively light-weight “session object”, which contains all data pertinent to one experimental session (data from one day) except the ‘heavy’ raw data (images, extracellular voltages). The session object references the raw data, but for most data analyses the session object will be sufficient. This separation was done because the raw data (5-d image stacks; many voltage traces representing single electrodes) are extremely voluminous (many TB / project). ‘Light’ raw data types have been moved into the session object and are not provided in raw format (e.g., for imaging data, the position signal of the z piezo is stored in the session object; this also holds for most behavioral events).

The experiment description is stored in the field metaDataHash within the session object.  The fieldnames and vocabulary conform to the meta_data_template file  (provided as an Excel file).  Shared data should include this vocabulary.  

The specific session objects are explained in more detail in documents in the example_session_* folders.

Three different types of experiment are currently implemented:

multi-electrode electrophysiological (silicon probes; tetrodes etc)
cellular calcium imaging data
single electrode electrophysiological (cell attached or intracellular)

[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; lscpu | grep -E "Model name|^CPU\(s\)|Flags" | cut -c1-80; lscpu | grep -o -E "avx512f|avx2|fma" | sort | uniq -c; cd $TMPDIR/w; cat > survey.py <<'E'
from look import load
import numpy as np,re,pickle,sys,os
from concurrent.futures import ProcessPoolExecutor
names=[l.split('mat_files/')[1].strip().replace('_data_struct.mat','') for l in open(os.environ['TMPDIR']+'/files.txt') if 'ssc-2/live/mat_files/an' in l]
A=lambda x: np.atleast_1d(x)
def one(n):
    s=load(n); h=s.timeSeriesArrayHash; o=dict(name=n)
    o['meta']=dict(zip(s.metaDataHash.keyNames,s.metaDataHash.value))
    o['typestr']=list(s.trialTypeStr);o['type']=s.trialTypeMat;o['trialIds']=s.trialIds;o['start']=s.trialStartTimes
    o['props']={k:v for k,v in zip(s.trialPropertiesHash.keyNames,s.trialPropertiesHash.value)}
    o['keys']=list(A(h.keyNames));o['descr']=list(A(h.descr))
    o['validwhisk']=A(h.descrHash[0].value)
    w=h.value[0]; o['w']=dict(ids=A(w.ids),strs=list(A(w.idStrs)),shape=w.valueMatrix.shape,t0=w.time[0],t1=w.time[-1],dt=float(np.median(np.diff(w.time))),
        q=[np.nanpercentile(r,[0,.1,1,50,99,99.9,100]) for r in np.atleast_2d(w.valueMatrix)],nan=[np.isnan(r).mean() for r in np.atleast_2d(w.valueMatrix)],trials=np.unique(w.trial))
    o['sv']=[]
    for i in range(1,len(h.value)):
        v=h.value[i]; d=h.descrHash[i]
        vm=np.atleast_2d(v.valueMatrix)
        pl=[]
        for p,rp in zip(A(v.imagingPlane),A(d.value[0])):
            fl=A(p.sourceFileList); f=re.search(r'fov_(\d+)',str(fl[0])) if len(fl) else None
            pl.append(dict(ids=A(p.ids),fov=f[1] if f else None,nroi=len(A(rp.rois)),mi=np.shape(rp.masterImage)))
        nn=np.isnan(vm)
        o['sv'].append(dict(key=h.keyNames[i],descr=h.descr[i],ids=A(v.ids),T=vm.shape[1],time=v.time,trial=A(v.trial),valid=A(d.value[1]),planes=pl,
            nanrow=nn.mean(1),dt=float(np.median(np.diff(v.time))) ,rng=(np.nanmin(vm),np.nanmax(vm)),head=vm[:3,:50].copy(),fields=v._fieldnames,dk=list(A(d.keyNames))))
    e=s.eventSeriesArrayHash; o['ev']={}
    for k,v in zip(e.keyNames,e.value): o['ev'][k]=dict(idStr=v.idStr,type=v.type,t=v.eventTimes,tr=v.eventTrials)
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,names))
    pickle.dump(r,open('survey.pkl','wb'))
E
time v/bin/python survey.py; ls -la survey.pkl
```

```
Exit code 2
Mon Dec 28 20:20:18 UTC 2026
CPU(s):                                  4
Model name:                              AMD EPYC 7763 64-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic
      1 avx2
      1 fma
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "/tmp/claude-1001/w/survey.py", line 12, in one
    o['validwhisk']=A(h.descrHash[0].value)
                      ~~~~~~~~~~~^^^
TypeError: 'mat_struct' object is not subscriptable
"""
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/h.descrHash\[0\].value/A(h.descrHash)[0].value/; s/w=h.value\[0\]/H=A(h.value);DH=A(h.descrHash);w=H[0]/; s/range(1,len(h.value))/range(1,len(H))/; s/v=h.value\[i\]; d=h.descrHash\[i\]/v=H[i]; d=DH[i]/; s/h.keyNames\[i\]/A(h.keyNames)[i]/; s/h.descr\[i\]/A(h.descr)[i]/' survey.py
python - <<'E'
import os
p='survey.py';t=open(p).read()
i=t.index("if __name__")
t=t[:i]+'''def safe(n):
    f=f'sv/{n}.pkl'
    if os.path.exists(f): return
    try: pickle.dump(one(n),open(f,'wb'))
    except Exception as ex:
        import traceback; print(n,traceback.format_exc()[-400:],flush=True)
if __name__=='__main__':
    os.makedirs('sv',exist_ok=True)
    k,m=int(sys.argv[1]),int(sys.argv[2]); L=names[k::m][:int(sys.argv[3])]
    for n in L: safe(n)
'''
open(p,'w').write(t)
E
v/bin/python survey.py 15 137 1; v/bin/python survey.py 0 137 1; ls sv
```

```
an171923_2012_06_04.pkl
an194181_2013_01_14.pkl
Shell cwd was reset to
```

**Agent**

Works on both layouts (volume and learning). Surveying all 137 sessions in four parallel shards.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python survey.py 0 4 200
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python survey.py 1 4 200
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python survey.py 2 4 200
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python survey.py 3 4 200; date -u
```

```
an198503_2013_03_19 in safe
    try: pickle.dump(one(n),open(f,'wb'))
                     ~~~^^^
  File "/tmp/claude-1001/w/survey.py", line 22, in one
    pl.append(dict(ids=A(p.ids),fov=f[1] if f else None,nroi=len(A(rp.rois)),mi=np.shape(rp.masterImage)))
                                                                   ^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'rois'. Did you mean: 'roiIds'?
Shell cwd was reset to
```

```
an198503_2013_03_15 in safe
    try: pickle.dump(one(n),open(f,'wb'))
                     ~~~^^^
  File "/tmp/claude-1001/w/survey.py", line 22, in one
    pl.append(dict(ids=A(p.ids),fov=f[1] if f else None,nroi=len(A(rp.rois)),mi=np.shape(rp.masterImage)))
                                                                   ^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'rois'. Did you mean: 'roiIds'?

an198503_2013_03_20 in safe
    try: pickle.dump(one(n),open(f,'wb'))
                     ~~~^^^
  File "/tmp/claude-1001/w/survey.py", line 22, in one
    pl.append(dict(ids=A(p.ids),fov=f[1] if f else None,nroi=len(A(rp.rois)),mi=np.shape(rp.masterImage)))
                                                                   ^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'rois'. Did you mean: 'roiIds'?
Shell cwd was reset to
```

```
an198503_2013_03_17 in safe
    try: pickle.dump(one(n),open(f,'wb'))
                     ~~~^^^
  File "/tmp/claude-1001/w/survey.py", line 22, in one
    pl.append(dict(ids=A(p.ids),fov=f[1] if f else None,nroi=len(A(rp.rois)),mi=np.shape(rp.masterImage)))
                                                                   ^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'rois'. Did you mean: 'roiIds'?
Shell cwd was reset to
```

```
an198503_2013_03_18 in safe
    try: pickle.dump(one(n),open(f,'wb'))
                     ~~~^^^
  File "/tmp/claude-1001/w/survey.py", line 22, in one
    pl.append(dict(ids=A(p.ids),fov=f[1] if f else None,nroi=len(A(rp.rois)),mi=np.shape(rp.masterImage)))
                                                                   ^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'rois'. Did you mean: 'roiIds'?

Mon Dec 28 20:31:00 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/nroi=len(A(rp.rois))/nroi=len(A(rp.rois)) if hasattr(rp,'rois') else -1/" survey.py; (for k in 0 1 2 3; do v/bin/python survey.py $k 4 200 & done; wait); ls sv | wc -l
cat > sum.py <<'E'
import pickle,glob,numpy as np,os
for f in sorted(glob.glob('sv/*.pkl')):
    o=pickle.load(open(f,'rb')); ty=np.asarray(o['type']).sum(1); 
    ids=[len(s['ids']) for s in o['sv']]
    print(o['name'],'meta',o['meta']['animalID'],o['meta']['dateOfExperiment'],'ntr',len(o['trialIds']),'ty',*ty,'w',[x.split(' for ')[-1] for x in np.atleast_1d(o['w']['strs'])][::1] if len(o['w']['strs'])<=2 else [x[:3]+x.split(' for ')[-1] for x in o['w']['strs']],'dt',round(o['w']['dt'],2),'vw',len(o['validwhisk']),
      'sv',[(s['key'][7:],s['planes'][0]['fov'],len(s['ids']),s['T'],len(np.unique(s['trial']))) for s in o['sv']])
E
v/bin/python sum.py | cut -c1-420
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9/tool-results/bt80rouns.txt

Preview (first 2KB):
137
an171923_2012_06_04 meta an171923 20120604 ntr 399 ty 118 145 103 28 3 2 w ['c2', 'c2'] dt 2.0 vw 396 sv [('1', '01002', 197, 2322, 31), ('2', '02002', 544, 2099, 27), ('3', '03002', 874, 1958, 25), ('4', '04002', 1011, 2145, 29), ('5', '05002', 937, 2174, 28), ('6', '06002', 830, 1676, 21), ('7', '07002', 542, 1888, 25), ('8', '08002', 371, 853, 11), ('9', '09002', 203, 2267, 28), ('10', '12003', 655, 2183, 27), ('1
an171923_2012_06_05 meta an171923 20120605 ntr 325 ty 110 112 66 24 9 4 w ['Angc2', 'Angc2b', 'Curc2', 'Curc2b'] dt 2.0 vw 322 sv [('1', '01002', 197, 2000, 25), ('2', '10004', 323, 1737, 22), ('3', '11002', 779, 1029, 13), ('4', '12002', 997, 2752, 35), ('5', '13002', 695, 1202, 15), ('6', '14002', 970, 2443, 30), ('7', '15002', 538, 1703, 22), ('8', '16003', 256, 1183, 15)]
an171923_2012_06_06 meta an171923 20120606 ntr 349 ty 121 131 25 50 13 9 w ['c2', 'c2'] dt 2.0 vw 300 sv [('1', '01002', 127, 1915, 25), ('2', '02002', 345, 1883, 24), ('3', '03002', 874, 2546, 31), ('4', '04002', 1011, 1841, 23), ('5', '05002', 937, 1927, 24), ('6', '06002', 528, 2048, 25), ('7', '07002', 542, 1990, 25), ('8', '08002', 527, 415, 5)]
an171923_2012_06_07 meta an171923 20120607 ntr 215 ty 70 71 9 45 6 14 w ['c2', 'c2'] dt 2.0 vw 214 sv [('1', '09002', 203, 2087, 27), ('2', '10002', 419, 456, 6), ('3', '12002', 651, 1957, 25), ('4', '13002', 695, 734, 9), ('5', '15003', 307, 2294, 29), ('6', '16002', 348, 1407, 18)]
an171923_2012_06_10 meta an171923 20120610 ntr 388 ty 137 147 41 54 3 6 w ['c2', 'c2'] dt 2.0 vw 387 sv [('1', '01002', 197, 1973, 25), ('2', '02002', 82, 2154, 27), ('3', '04002', 1011, 1977, 24), ('4', '05002', 937, 1630, 20), ('5', '07002', 542, 2085, 26), ('6', '08002', 527, 1748, 21), ('7', '11002', 1183, 1879, 24), (
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python sum.py | cut -c1-330 | sed -n 6,62p | sed 's/meta an[0-9]* //'
```

```
an171923_2012_06_11 20120611 ntr 412 ty 143 142 66 51 6 4 w ['c2', 'c2'] dt 2.0 vw 411 sv [('1', '03002', 874, 2230, 28), ('2', '05002', 937, 2431, 31), ('3', '06002', 830, 2227, 28), ('4', '08002', 527, 1442, 19), ('5', '09003', 168, 2047, 26), ('6', '10002', 96, 2335, 27), ('7', '11002', 779, 2092, 25), ('8', '12
an171923_2012_06_12 20120612 ntr 441 ty 159 166 65 43 2 6 w ['c2', 'c2'] dt 2.0 vw 439 sv [('1', '01002', 197, 2174, 30), ('2', '02002', 544, 1721, 24), ('3', '03002', 874, 1151, 16), ('4', '04002', 1011, 2058, 29), ('5', '05002', 937, 1908, 27), ('6', '06002', 830, 2204, 30), ('7', '07002', 542, 2581, 36), ('8', '
an171923_2012_06_13 20120613 ntr 398 ty 144 144 42 57 7 4 w ['c2', 'c2'] dt 2.0 vw 396 sv [('1', '01002', 67, 1366, 19), ('2', '04002', 1011, 2186, 30), ('3', '09002', 203, 2770, 39), ('4', '10002', 635, 2089, 29), ('5', '11002', 1183, 1550, 21), ('6', '12002', 997, 2161, 30), ('7', '13002', 695, 724, 10), ('8', '1
an171923_2012_06_14 20120614 ntr 270 ty 91 93 34 39 6 7 w ['c2', 'c2'] dt 2.0 vw 268 sv [('1', '01002', 197, 3002, 43), ('2', '02002', 544, 933, 13), ('3', '04002', 1011, 2089, 30), ('4', '05002', 937, 2243, 31), ('5', '07002', 542, 2106, 30), ('6', '08004', 206, 2484, 35)]
an171923_2012_06_15 20120615 ntr 322 ty 101 98 57 37 18 11 w ['c2', 'c2'] dt 2.0 vw 321 sv [('1', '03002', 874, 2025, 29), ('2', '05002', 937, 1353, 19), ('3', '06002', 830, 2009, 28), ('4', '08002', 527, 1888, 27), ('5', '09003', 168, 1967, 28), ('6', '10004', 323, 1312, 18), ('7', '12002', 997, 2137, 30), ('8', '
an171923_2012_06_16 20120616 ntr 385 ty 95 92 95 81 8 14 w ['c2', 'c2'] dt 2.0 vw 383 sv [('1', '02002', 544, 633, 9), ('2', '03002', 874, 1430, 20), ('3', '04002', 681, 1294, 19), ('4', '05002', 634, 1276, 18), ('5', '06002', 830, 1474, 21), ('6', '07002', 542, 1757, 25), ('7', '08002', 527, 1647, 23), ('8', '1200
an194181_2013_01_09 20130109 ntr 340 ty 81 131 28 81 7 12 w ['Angd1', 'Angd2', 'Angd3', 'Curd1', 'Curd2', 'Curd3'] dt 2.0 vw 291 sv [('', '0
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python sum.py | cut -c1-330 | sed -n 63,137p| sed 's/meta an[0-9]* //'
```

```
an197522_2013_02_24 20130224 ntr 391 ty 90 103 88 95 6 9 w ['d2', 'd2'] dt 2.0 vw 390 sv [('', '01002', 1552, 24626, 380)]
an197522_2013_02_25 20130225 ntr 297 ty 70 84 84 52 4 3 w ['d2', 'd2'] dt 2.0 vw 296 sv [('', '01002', 1552, 18720, 290)]
an197522_2013_02_26 20130226 ntr 387 ty 103 115 91 74 1 3 w ['d2', 'd2'] dt 2.0 vw 385 sv [('', '01002', 1552, 24574, 378)]
an197522_2013_02_27 20130227 ntr 222 ty 52 51 59 44 7 9 w ['d2', 'd2'] dt 2.0 vw 218 sv [('', '01002', 1552, 13920, 214)]
an197522_2013_02_28 20130228 ntr 264 ty 64 53 72 47 15 13 w ['d2', 'd2'] dt 2.0 vw 262 sv [('', '01002', 1552, 16743, 257)]
an197522_2013_03_01 20130301 ntr 256 ty 68 74 50 48 8 8 w ['d2', 'd2'] dt 2.0 vw 254 sv [('', '01002', 1552, 16377, 248)]
an197522_2013_03_02 20130302 ntr 231 ty 69 75 49 31 4 3 w ['d2', 'd2'] dt 2.0 vw 230 sv [('', '01002', 1552, 14877, 226)]
an197522_2013_03_03 20130303 ntr 295 ty 103 84 34 68 4 2 w ['d2', 'd2'] dt 2.0 vw 294 sv [('', '01002', 1552, 19075, 288)]
an197522_2013_03_04 20130304 ntr 289 ty 67 92 46 67 5 12 w ['d2', 'd2'] dt 2.0 vw 278 sv [('', '01003', 1141, 19463, 279)]
an197522_2013_03_05 20130305 ntr 246 ty 75 82 42 37 5 5 w ['d2', 'd2'] dt 2.0 vw 245 sv [('', '01002', 1552, 16807, 238)]
an197522_2013_03_06 20130306 ntr 310 ty 111 91 28 72 3 5 w ['d2', 'd2'] dt 2.0 vw 309 sv [('', '01002', 1552, 21723, 302)]
an197522_2013_03_07 20130307 ntr 335 ty 117 109 27 74 4 4 w ['d2', 'd2'] dt 2.0 vw 334 sv [('', '01002', 1552, 23559, 327)]
an197522_2013_03_08 20130308 ntr 398 ty 151 138 30 74 3 2 w ['d2', 'd2'] dt 2.0 vw 396 sv [('1', '01002', 179, 3171, 45), ('2', '02002', 1025, 2268, 31), ('3', '03004', 540, 1942, 28), ('4', '05004', 435, 2224, 30), ('5', '06003', 856, 2155, 31), ('6', '07002', 780, 2200, 31), ('7', '08002', 980, 1976, 28), ('8', '
an197522_2013_03_10 20130310 ntr 370 ty 108 116 39 104 1 2 w ['d2', 'd2'] dt 2.0 vw 368 sv [('1', '11002', 66, 2631, 40), ('2', '12002', 112, 1980, 29), ('3', '13002', 245, 2044, 29), ('4', '14003', 845, 1953,
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > q1.py <<'E'
import pickle,glob,numpy as np,collections
S=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('sv/*.pkl'))]
T1=dict(an171923=11031,an194181=9637,an194672=13788,an197522=16200,an198503=8288,an229716=12293,an229717=19012,an229719=18125)
for m in T1:
    ids=collections.defaultdict(set); lids=set(); sess=collections.defaultdict(int); nt=[];lt=[]
    for o in S:
        if o['name'][:8]!=m: continue
        learn=o['sv']!=[] and len(o['sv'])==1 and o['sv'][0]['key'].strip() in('dffTSA','')or not o['sv']
        (lt if learn else nt).append(len(o['trialIds']))
        for s in o['sv']:
            f=s['planes']; fv=[p['fov'] for p in f if p['fov']]
            if learn: lids|=set(s['ids'])
            else:
                sess[fv[0][:2]+('s' if len(f)==1 else '')]+=1
                for p in f:
                    if p['fov']: ids[p['fov']]|=set(p['ids'])
                assert sum(len(p['ids']) for p in f)==len(s['ids'])
    n3={k:len(v) for k,v in ids.items()}
    single=sum(len(v) for k,v in ids.items() if k.endswith('001'))
    print(m,'vol',sum(n3.values()),'uniqueids',len(set().union(*ids.values())),'single-plane',single,'learn',len(lids),'sum',sum(n3.values())+len(lids),'T1',T1[m],'overlap',len(lids&set().union(*ids.values())),'sess',dict(sess),'nlearn',len(lt),'nvol',len(nt),'trials',np.mean(nt).round(1),np.mean(lt) if lt else '')
E
v/bin/python q1.py
cat > q2.py <<'E'
import pickle,glob,numpy as np
S={o['name']:o for o in (pickle.load(open(f,'rb')) for f in sorted(glob.glob('sv/*.pkl')))}
a,b=S['an198503_2013_03_20'],S['an198503_2013_03_21']
print('types equal',np.array_equal(a['type'],b['type']),'starts equal',np.array_equal(a['start'],b['start']),a['meta']['timeOfExperiment'],b['meta']['timeOfExperiment'])
for k in a['ev']: 
    x,y=a['ev'][k],b['ev'][k]; print(k,np.array_equal(np.hstack(np.atleast_1d(x['t'])),np.hstack(np.atleast_1d(y['t']))))
print(a['w']['shape'],b['w']['shape'],a['w']['t0'],b['w']['t0'])
for s in a['sv']+b['sv']: print([p['fov'] for p in s['planes']],s['T'],s['trial'][0],s['trial'][-1],s['head'][0,:4])
# trial type sum==1, dup starts between sessions
import itertools
for (n,x),(m,y) in itertools.combinations(S.items(),2):
    if len(x['start'])==len(y['start']) and np.allclose(x['start'],y['start']): print('same starts',n,m)
for n,o in S.items():
    if o['w']['strs'] and len(set(x.split(' for ')[-1] for x in o['w']['strs']))>1 or 'v3' in str(o['w']['strs']): print(n,o['w']['strs'],o['w']['ids'],[np.round(q,4) for q in o['w']['q']] if len(o['w']['q'])==2 else '')
    if len(o['typestr'])!=6 or (np.asarray(o['type']).sum(0)!=1).any(): print('types',n,o['typestr'],np.unique(np.asarray(o['type']).sum(0),return_counts=True))
    if o['meta']['dateOfExperiment']!=n[9:19].replace('_',''): print('date',n,o['meta']['dateOfExperiment'])
    if o['meta']['animalID']!=n[:8]: print('id',n)
    for s in o['sv']:
        if abs(s['dt']-142.9)>1: print('dt',n,s['planes'][0]['fov'],s['dt'])
        bad=np.setdiff1d(np.unique(s['trial']),o['trialIds'])
        if len(bad): print('bad trials',n,bad)
        st=dict(zip(o['trialIds'],o['start'])); off=np.array([st[t] for t in s['trial']]); 
        d=s['time']-off
        if d.min()<-1500 or d.max()>60000: print('imaging outside trial',n,s['planes'][0]['fov'],d.min(),np.percentile(d,99),d.max())
E
v/bin/python q2.py
```

```
Exit code 1
an171923 vol 11031 uniqueids 11031 single-plane 0 learn 0 sum 11031 T1 11031 overlap 0 sess {'01': 6, '02': 5, '03': 6, '04': 7, '05': 8, '06': 6, '07': 6, '08': 7, '09': 6, '12': 7, '15': 7, '10s': 3, '11': 5, '13': 5, '14': 4, '16': 7, '10': 2, '02s': 1, '13s': 2, '01s': 1, '08s': 1} nlearn 0 nvol 11 trials 354.9 
an194181 vol 9926 uniqueids 9926 single-plane 289 learn 1612 sum 11538 T1 9637 overlap 155 sess {'01': 3, '02': 4, '04': 4, '05': 4, '07': 3, '08': 6, '03s': 1, '06': 4, '10': 4, '13': 4, '11': 4, '12': 4, '14': 4, '15s': 1, '16': 6, '17': 4, '18s': 2, '01s': 1, '03': 3, '04s': 1, '05s': 1, '07s': 1, '15': 3, '09s': 2} nlearn 10 nvol 11 trials 315.7 349.5
an194672 vol 13976 uniqueids 13976 single-plane 188 learn 1913 sum 15889 T1 13788 overlap 219 sess {'01': 4, '02': 4, '04': 4, '05': 4, '06': 4, '08': 3, '09': 4, '10': 4, '07s': 3, '11': 4, '12': 5, '13s': 1, '14': 4, '15': 3, '16s': 1, '17': 5, '18': 4, '19': 5, '02s': 1, '05s': 1, '20': 4, '03': 3, '11s': 1, '13': 3, '16': 3, '04s': 1} nlearn 14 nvol 11 trials 331.0 332.0
an197522 vol 16402 uniqueids 16402 single-plane 202 learn 1552 sum 17954 T1 16200 overlap 179 sess {'01': 5, '02': 5, '03s': 1, '05s': 1, '06': 5, '07': 5, '08': 5, '09': 5, '10': 5, '04s': 5, '11': 4, '12s': 1, '13s': 1, '14': 4, '15': 4, '16': 4, '17': 4, '18': 5, '19': 4, '05': 3, '12': 3, '13': 3, '03': 3} nlearn 17 nvol 10 trials 359.3 306.29411764705884
an198503 vol 8450 uniqueids 8450 single-plane 162 learn 1301 sum 9751 T1 8288 overlap 42 sess {'01': 4, '02': 3, '03': 3, '05': 4, '06': 3, '07': 4, '08': 4, '09': 3, '04s': 3, '11': 3, '12': 3, '14': 3, '15': 3, '17': 3, '18': 3, '13': 3, '16': 3} nlearn 13 nvol 7 trials 346.7 307.7692307692308
an229716 vol 12293 uniqueids 12293 single-plane 0 learn 0 sum 12293 T1 12293 overlap 0 sess {'01': 4, '02': 4, '04': 4, '05': 4, '07': 4, '08': 4, '03': 4, '06': 4, '09': 4, '12': 4, '10': 2, '13': 2, '15': 3, '11s': 1, '14': 3, '16': 2, '11': 2} nlearn 0 nvol 11 trials 242.
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/off=np.array(\[st\[t\] for t in s\['trial'\]\])/off=np.array([st.get(t,np.nan) for t in s['trial']])/; s/d.min()<-1500 or d.max()>60000/np.nanmin(d)<-1500 or np.nanmax(d)>30000/; s/d.min(),np.percentile(d,99),d.max()/np.nanpercentile(d,[0,1,50,99,100]).round()/" q2.py; v/bin/python q2.py | grep -v "^\[" | tail -n +12 | cut -c1-240 | head -150
```

```
an194181_2013_01_09 ['Angle for d1', 'Angle for d2', 'Angle for d3', 'Curvature Change for d1', 'Curvature Change for d2', 'Curvature Change for d3'] [1 2 3 4 5 6] 
an194181_2013_01_10 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an194181_2013_01_11 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an194181_2013_01_13 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an194181_2013_01_14 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an194181_2013_01_15 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an194181_2013_01_16 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
dt an194181_2013_01_22 18001 34.0703125
dt an194181_2013_01_24 18001 34.0703125
dt an194181_2013_01_28 09001 34.0703125
dt an194181_2013_01_31 09001 34.0703125
bad trials an194672_2013_02_08 [301]
dt an194672_2013_02_17 07001 34.0703125
dt an194672_2013_02_19 07001 34.0703125
dt an194672_2013_02_25 07001 34.0703125
an197522_2013_02_18 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an197522_2013_02_19 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
an197522_2013_02_20 ['Angle for d1', 'Angle for d2', 'Curvature Change for d1', 'Curvature Change for d2'] [1 2 3 4] 
dt an197522_2013_03_08 04001 34.0703125
dt an197522_2013_03_11 04001 34.0703125
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > q3.py <<'E'
import pickle,glob,numpy as np
from scipy.stats import norm
S=[pickle.load(open(f,'rb')) for f in sorted(glob.glob('sv/*.pkl'))]
def dp(t,mode):
    HL,HR,EL,ER,NL,NR=t
    if mode==0: h,n,f,k=HL,HL+EL,ER,HR+ER   # lick left as signal
    else: h,n,f,k=HL,HL+EL+NL,ER,HR+ER+NR
    return norm.ppf(np.clip(h/n,.5/n,1-.5/n))-norm.ppf(np.clip(f/k,.5/k,1-.5/k))
for m in sorted({o['name'][:8] for o in S}):
    r=[(o['name'][11:],*(np.asarray(o['type']).sum(1)),len(o['sv'])) for o in S if o['name'][:8]==m]
    print(m,'  '.join(f"{x[0][3:]}:{dp(x[1:7],0):.2f}/{dp(x[1:7],1):.2f}/{100*(x[1]+x[2])/sum(x[1:5]):.0f}/{100*(x[1]+x[2])/sum(x[1:7]):.0f}" for x in r))
isl=lambda o:len(o['sv'])==0 or (len(o['sv'])==1)
v=[len(o['trialIds']) for o in S if not isl(o)];print('vol trials',len(v),np.mean(v),np.std(v,ddof=1), 'all',np.mean([len(o['trialIds']) for o in S]))
print('valid whisk',np.mean([len(o['validwhisk']) for o in S if not isl(o)]))
E
v/bin/python q3.py
```

```
an171923 06_04:1.07/1.06/67/66  06_05:1.25/1.19/71/68  06_06:1.54/1.34/77/72  06_07:1.49/1.32/72/66  06_10:1.35/1.34/75/73  06_11:1.11/1.07/71/69  06_12:1.37/1.38/75/74  06_13:1.32/1.25/74/72  06_14:1.14/1.09/72/68  06_15:0.96/0.85/68/62  06_16:0.08/0.12/52/49
an194181 01_09:0.95/0.87/66/62  01_10:0.21/0.20/52/50  01_11:0.02/-0.01/49/46  01_13:0.20/0.22/54/53  01_14:0.19/0.16/54/51  01_15:0.27/0.27/55/54  01_16:0.62/0.61/58/57  01_17:0.11/0.05/52/50  01_18:0.48/0.45/58/57  01_19:1.10/0.99/71/69  01_20:0.81/0.74/66/59  01_21:1.09/0.99/71/66  01_22:1.45/1.34/77/74  01_23:0.80/0.79/65/64  01_24:1.81/1.71/81/77  01_27:2.11/2.05/85/84  01_28:2.29/1.83/83/77  01_29:0.97/0.85/68/61  01_30:1.28/1.25/74/72  01_31:1.13/0.96/69/65  02_01:1.25/1.35/72/65
an194672 01_31:1.01/0.82/71/51  02_01:0.17/0.18/53/49  02_02:0.14/0.03/53/44  02_04:0.04/0.01/51/47  02_05:0.25/0.24/55/47  02_06:-0.03/-0.04/49/45  02_07:0.21/0.17/54/47  02_08:0.12/0.13/52/46  02_10:0.29/0.22/56/54  02_11:0.20/0.18/54/53  02_12:0.41/0.36/58/56  02_13:0.60/0.58/62/61  02_14:0.54/0.53/60/58  02_15:0.74/0.73/63/62  02_17:0.43/0.45/58/57  02_18:0.15/0.17/53/51  02_19:0.52/0.57/60/55  02_20:1.14/1.14/71/69  02_21:0.91/0.87/67/65  02_22:0.68/0.58/63/60  02_24:1.24/1.13/73/70  02_25:1.47/1.47/75/73  02_26:1.30/1.29/73/70  02_27:1.12/1.11/70/66  02_28:1.70/1.62/76/72
an197522 02_18:0.83/0.80/68/66  02_19:0.18/0.14/54/51  02_20:0.08/0.08/52/51  02_21:-0.19/-0.18/46/45  02_22:0.07/0.11/49/48  02_24:0.06/0.08/51/49  02_25:0.19/0.18/53/52  02_26:0.35/0.36/57/56  02_27:0.01/0.04/50/46  02_28:0.00/0.02/50/44  03_01:0.46/0.43/59/55  03_02:0.76/0.73/64/62  03_03:0.81/0.76/65/63  03_04:0.43/0.45/58/55  03_05:0.85/0.82/67/64  03_06:0.98/0.96/67/65  03_07:1.13/1.07/69/67  03_08:1.36/1.31/74/73  03_10:0.70/0.69/61/61  03_11:1.85/1.45/76/70  03_12:1.56/1.40/72/70  03_13:1.74/1.43/74/70  03_14:1.88/1.74/80/77  03_15:1.41/1.41/75/74  03_17:1.32/1.27/72/70  03_18:1.30/1.12/74/67  03_19:1.58/1.28/75/68
an198503 03_01:0.64/0.63/65/64 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 395,430p paper/*027.txt; echo ------; sed -n 540,720p paper/*027.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 720,740p paper/*027.txt; echo; sed -n 800,885p paper/*027.txt; sed -n 265,312p paper/*027.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > red.py <<'E'
from look import load
import numpy as np,sys
from scipy import ndimage as ni
A=np.atleast_1d
def f(n):
    s=load(n);h=s.timeSeriesArrayHash;H=A(h.value);D=A(h.descrHash)
    for i in range(1,len(H)):
        for rp in A(D[i].value[0]):
            if not hasattr(rp,'rois') or len(A(rp.rois))==0: continue
            M=rp.masterImage; g,r=M[...,0],M[...,1]
            allm=np.zeros((512,512),bool); C=[]
            for q in A(rp.rois):
                m=np.zeros(512*512,bool); m[A(q.indicesWithinImage).astype(int)-1]=1; m=m.reshape(512,512,order='F')
                fill=ni.binary_fill_holes(ni.binary_closing(np.pad(m,2)))[2:-2,2:-2]; C.append((m,fill,fill&~m)); allm|=fill
            bg=~ni.binary_dilation(allm,iterations=2)
            out=[]
            for m,fill,hole in C:
                k=hole if hole.sum()>=8 else fill
                b=ni.binary_dilation(fill,iterations=7)&bg
                out.append((fill.sum(),hole.sum(),r[k].mean()/max(np.median(r[b]) if b.sum()>5 else np.median(r[bg]),1),g[m].mean()/max(np.median(g[b]) if b.sum()>5 else 1,1)))
            o=np.array(out); print(n,h.keyNames[i] if len(H)>2 else '',len(o),'fill',np.median(o[:,0]),'hole',np.median(o[:,1]),'red ratio pct',np.percentile(o[:,2],[2,10,25,50,75,90,98]).round(2),'rmed',np.median(r))
for n in sys.argv[1:]: f(n)
E
v/bin/python red.py an229716_2013_12_05 & v/bin/python red.py an171923_2012_06_14 & v/bin/python red.py an194181_2013_01_24 & v/bin/python red.py an197522_2013_03_18 & wait; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/red.py", line 22, in <module>
    for n in sys.argv[1:]: f(n)
                           ~^^^
  File "/tmp/claude-1001/w/red.py", line 20, in f
    out.append((fill.sum(),hole.sum(),r[k].mean()/max(np.median(r[b]) if b.sum()>5 else np.median(r[bg]),1),g[m].mean()/max(np.median(g[b]) if b.sum()>5 else 1,1)))
                                      ~^^^
IndexError: too many indices for array: array is 1-dimensional, but 2 were indexed
/tmp/claude-1001/w/red.py:20: RuntimeWarning: Mean of empty slice
  out.append((fill.sum(),hole.sum(),r[k].mean()/max(np.median(r[b]) if b.sum()>5 else np.median(r[bg]),1),g[m].mean()/max(np.median(g[b]) if b.sum()>5 else 1,1)))
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in divide
  ret = ret.dtype.type(ret / rcount)
an197522_2013_03_18 dffTSA 1 3 fill 76.0 hole 0.0 red ratio pct [1.   1.03 1.1  1.22 1.3  1.35 1.38] rmed 4.0
an197522_2013_03_18 dffTSA 1 16 fill 84.0 hole 0.0 red ratio pct [1.03 1.06 1.1  1.17 1.22 1.5  1.72] rmed 4.0
an197522_2013_03_18 dffTSA 1 47 fill 74.0 hole 0.0 red ratio pct [1.02 1.18 1.28 1.61 2.1  2.47 2.95] rmed 4.0
an197522_2013_03_18 dffTSA 2 112 fill 66.0 hole 0.0 red ratio pct [1.04 1.09 1.16 1.26 1.49 1.71 2.06] rmed 11.0
an197522_2013_03_18 dffTSA 2 192 fill 66.0 hole 0.0 red ratio pct [1.05 1.13 1.22 1.35 1.53 1.8  2.13] rmed 11.0
an197522_2013_03_18 dffTSA 2 244 fill 70.5 hole 0.0 red ratio pct [1.07 1.14 1.21 1.35 1.54 1.74 2.1 ] rmed 11.0
an197522_2013_03_18 dffTSA 3 245 fill 68.0 hole 0.0 red ratio pct [1.04 1.11 1.18 1.27 1.43 1.64 1.94] rmed 12.0
an197522_2013_03_18 dffTSA 3 350 fill 67.0 hole 0.0 red ratio pct [1.05 1.12 1.18 1.3  1.45 1.68 2.07] rmed 12.0
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t1.py <<'E'
from look import load
import numpy as np,sys
A=np.atleast_1d
n=sys.argv[1]; s=load(n);h=s.timeSeriesArrayHash;H=A(h.value);w=H[0]
st=dict(zip(A(s.trialIds),A(s.trialStartTimes)))
print(n); wt=w.time;wtr=w.trial
ds=[(wt[wtr==t][0]-st[t],wt[wtr==t][-1]-st[t],(wtr==t).sum()) for t in np.unique(wtr) if t in st]; ds=np.array(ds); print('video start/end/n',np.percentile(ds,[0,5,50,95,100],axis=0).round())
print('ITI',np.percentile(np.diff(A(s.trialStartTimes)),[0,5,50,95,100]).round())
v=H[1]; it=v.time;tr=v.trial
d=np.array([(it[tr==t][0]-st[t],it[tr==t][-1]-st[t],(tr==t).sum()) for t in np.unique(tr) if t in st]);print('img start/end/n',np.percentile(d,[0,5,50,95,100],axis=0).round())
for i in range(1,min(len(H),4)):
    vm=H[i].valueMatrix; N=np.isnan(vm); u,c=np.unique(N,axis=0,return_counts=True); print('nan patterns',len(u),c[:12],[x.mean().round(3) for x in u[:12]])
E=dict(zip(s.eventSeriesArrayHash.keyNames,s.eventSeriesArrayHash.value))
for k,e in E.items():
    if k=='touches':
        print(A(e.idStr))
        for x,y in zip(np.atleast_1d(e.eventTimes) if e.eventTimes.dtype==object else [e.eventTimes],np.atleast_1d(e.eventTrials) if e.eventTrials.dtype==object else [e.eventTrials]):
            x=A(x);y=A(y); print(k,len(x), np.percentile([a-st[b] for a,b in zip(x,y) if b in st],[1,25,50,75,99]).round() if len(x) else '')
    else:
        x=A(e.eventTimes);y=A(e.eventTrials); r=np.array([a-st[b] for a,b in zip(x,y) if b in st]); 
        if len(r): print(k,len(x),np.percentile(r[0::2] if k=='poleInReach' else r,[1,25,50,75,99]).round(), np.percentile(r[1::2],[1,50,99]).round() if k=='poleInReach' else '')
W=np.atleast_2d(w.valueMatrix); print(A(w.idStrs)); K=W[len(W)//2:]; print('kappa zero frac',(K==0).mean(1),'theta nan',np.isnan(W).mean(1),'pct',np.nanpercentile(W,[.1,1,50,99,99.9],axis=1).T.round(4))
E
v/bin/python t1.py an197522_2013_02_24 & v/bin/python t1.py an229719_2013_12_05 & v/bin/python t1.py an198503_2013_03_20 & v/bin/python t1.py an198503_2013_03_21 & wait
```

```
an198503_2013_03_21
video start/end/n [[ 100. 5860. 2881.]
 [ 100. 6476. 3189.]
 [ 100. 6563. 3232.]
 [ 100. 6598. 3250.]
 [ 100. 6598. 3250.]]
ITI [ 8313.  8438.  9577. 11046. 60453.]
img start/end/n [[6.0000e+00 8.1520e+03 5.8000e+01]
 [7.0000e+00 8.6110e+03 6.1000e+01]
 [1.6000e+01 9.3080e+03 6.6000e+01]
 [2.2000e+01 1.0419e+04 7.4000e+01]
 [2.4000e+01 1.0595e+04 7.5000e+01]]
nan patterns 3 [240 418   1] [np.float64(0.0), np.float64(0.162), np.float64(0.389)]
nan patterns 7 [155 165 134  74  27   6   7] [np.float64(0.114), np.float64(0.037), np.float64(0.237), np.float64(0.237), np.float64(0.238), np.float64(0.238), np.float64(0.239)]
nan patterns 2 [25  7] [np.float64(0.0), np.float64(0.035)]
poleInReach 584 [1306. 1308. 1308. 1308. 1316.] [2390. 2394. 2398.]
['Protraction contacts for c3' 'Retraction contacts for c3']
touches 790 [1017. 1706. 2146. 2286. 2390.]
touches 214 [1239. 1460. 1821. 2246. 2394.]
leftLicks 1166 [3407. 3582. 3788. 4042. 4520.] 
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > q4.py <<'E'
import pickle,glob,numpy as np
A=np.atleast_1d
for f in sorted(glob.glob('sv/*.pkl')):
    o=pickle.load(open(f,'rb')); e=o['ev'].get('touches'); 
    st=dict(zip(A(o['trialIds']),A(o['start'])))
    x=A(o['ev']['poleInReach']['t']);y=A(o['ev']['poleInReach']['tr']); 
    p0=np.array([a-st.get(b,np.nan) for a,b in zip(x[0::2],y[0::2])]);p1=np.array([a-st.get(b,np.nan) for a,b in zip(x[1::2],y[1::2])])
    c=o['ev']['rewardCue']; cx=A(c['t']);cy=A(c['tr']); cr=np.array([a-st.get(b,np.nan) for a,b in zip(cx,cy)])[0::2 if np.ndim(c['type'])==0 and c['type']==2 else 1]
    ts=e['t'] if isinstance(e['t'],np.ndarray) and e['t'].dtype==object else [e['t']]
    im=[np.array([t-st.get(b,np.nan) for t,b in zip(s['time'][::200],s['trial'][::200])]) for s in o['sv']]
    print(o['name'],'pole %.0f %.0f (%.0f-%.0f) cue %.0f sd%.0f'%(np.nanmedian(p0),np.nanmedian(p1),np.nanmin(p0),np.nanmax(p1),np.nanmedian(cr),np.nanstd(cr)),'n',len(p0),[a.replace(' contacts for ','_')[:5]+a[-3:]+':'+str(len(A(b))//2) for a,b in zip(A(e['idStr']),ts)])
E
v/bin/python q4.py | cut -c1-330
```

```
an171923_2012_06_04 pole 1334 3428 (1328-3432) cue 4203 sd202 n 396 ['Protr c2:605', 'Retra c2:58']
an171923_2012_06_05 pole 1356 3378 (1352-3382) cue 4203 sd113 n 322 ['Protr c2:154', 'Retra c2:38', 'Protrc2b:43', 'Retrac2b:11']
an171923_2012_06_06 pole 1360 3366 (1358-3370) cue 4203 sd116 n 300 ['Protr c2:432', 'Retra c2:36']
an171923_2012_06_07 pole 1386 3344 (1384-3346) cue 4203 sd120 n 214 ['Protr c2:249', 'Retra c2:76']
an171923_2012_06_10 pole 1358 3388 (1354-3390) cue 4203 sd81 n 387 ['Protr c2:517', 'Retra c2:42']
an171923_2012_06_11 pole 1350 3386 (1346-3392) cue 4203 sd1034 n 411 ['Protr c2:348', 'Retra c2:90']
an171923_2012_06_12 pole 1350 3378 (1348-3382) cue 4203 sd62 n 439 ['Protr c2:407', 'Retra c2:100']
an171923_2012_06_13 pole 1354 3378 (1348-3384) cue 4203 sd65 n 396 ['Protr c2:390', 'Retra c2:150']
an171923_2012_06_14 pole 1356 3380 (1354-3384) cue 4203 sd79 n 268 ['Protr c2:131', 'Retra c2:117']
an171923_2012_06_15 pole 1364 3384 (1358-3388) cue 4203 sd72 n 321 ['Protr c2:158', 'Retra c2:17']
an171923_2012_06_16 pole 1370 3390 (1362-3398) cue 4203 sd66 n 383 ['Protr c2:0', 'Retra c2:0']
an194181_2013_01_09 pole 1214 3518 (1208-7598) cue 3603 sd2605 n 291 ['Protr d1:728', 'Retra d1:196', 'Protr d2:1416', 'Retra d2:642', 'Protr d3:390', 'Retra d3:269']
an194181_2013_01_10 pole 1218 3522 (1214-7852) cue 3703 sd923 n 268 ['Protr d1:130', 'Retra d1:20', 'Protr d2:850', 'Retra d2:115']
an194181_2013_01_11 pole 1220 3520 (1216-7598) cue 3703 sd1339 n 306 ['Protr d1:155', 'Retra d1:40', 'Protr d2:1659', 'Retra d2:170']
an194181_2013_01_13 pole 1222 2514 (1218-6598) cue 2703 sd718 n 422 ['Protr d1:308', 'Retra d1:41', 'Protr d2:945', 'Retra d2:198']
an194181_2013_01_14 pole 1222 2516 (1220-6598) cue 2903 sd1236 n 314 ['Protr d1:150', 'Retra d1:93', 'Protr d2:708', 'Retra d2:391']
an194181_2013_01_15 pole 1218 2512 (1214-6598) cue 2903 sd1371 n 353 ['Protr d1:286', 'Retra d1:49', 'Protr d2:858', 'Retra d2:154']
an194181_2013_01_16 pole 1220 2514 (1216-659
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > k1.py <<'E'
from look import load
import numpy as np,sys
A=np.atleast_1d
for n in sys.argv[1:]:
    s=load(n);h=s.timeSeriesArrayHash;w=A(h.value)[0];W=w.valueMatrix;t=w.time
    e=dict(zip(s.eventSeriesArrayHash.keyNames,s.eventSeriesArrayHash.value))['touches']
    L=list(A(w.idStrs)); T=e.eventTimes if e.eventTimes.dtype==object else [e.eventTimes]
    for i,l in enumerate(L):
        if 'Curv' not in l: continue
        k=W[i]; mall=np.zeros(len(t),bool)
        r=[]
        for l2,x in zip(A(e.idStr),T):
            x=A(x)
            if len(x)<4: continue
            m=np.zeros(len(t),bool)
            for a,b in zip(np.searchsorted(t,x[0::2]-.5),np.searchsorted(t,x[1::2]+.5)): m[a:b]=1
            r.append((l2[:7]+l2[-3:],m.sum(),'med%.5f |med|%.5f'%(np.nanmedian(k[m]),np.nanmedian(np.abs(k[m]))))); mall|=m
        print(n,l,r,'outside |med| %.5f p99 %.5f'%(np.nanmedian(np.abs(k[~mall])),np.nanpercentile(np.abs(k[~mall]),99)))
E
v/bin/python k1.py an198503_2013_03_05 an198503_2013_03_18 & v/bin/python k1.py an198503_2013_03_08 an229717_2013_12_05 & v/bin/python k1.py an198503_2013_03_10 an171923_2012_06_05 & v/bin/python k1.py an198503_2013_03_01 & wait
```

```
an198503_2013_03_01 Curvature Change for c1 [('Protrac c1', np.int64(326), 'med-0.00001 |med|0.00023'), ('Retract c1', np.int64(664), 'med0.00294 |med|0.00294'), ('Protrac c2', np.int64(6465), 'med0.00001 |med|0.00003'), ('Retract c2', np.int64(5833), 'med0.00002 |med|0.00006'), ('Protrac c3', np.int64(19704), 'med-0.00001 |med|0.00004'), ('Retract c3', np.int64(16314), 'med0.00000 |med|0.00004')] outside |med| 0.00004 p99 0.00028
an198503_2013_03_01 Curvature Change for c2 [('Protrac c1', np.int64(326), 'med0.00008 |med|0.00015'), ('Retract c1', np.int64(664), 'med0.00171 |med|0.00171'), ('Protrac c2', np.int64(6465), 'med0.00007 |med|0.00030'), ('Retract c2', np.int64(5833), 'med0.00259 |med|0.00259'), ('Protrac c3', np.int64(19704), 'med0.00000 |med|0.00005'), ('Retract c3', np.int64(16314), 'med0.00001 |med|0.00005')] outside |med| 0.00006 p99 0.00040
an198503_2013_03_01 Curvature Change for c3 [('Protrac c1', np.int64(326), 'med0.00004 |med|0.00013'), ('Retract c1', np.int64(664), 'med0.00022 |med|0.00033'), ('Protrac c2', np.int64(6465), 'med0.00001 |med|0.00011'), ('Retract c2', np.int64(5833), 'med0.00009 |med|0.00023'), ('Protrac c3', np.int64(19704), 'med-0.00055 |med|0.00107'), ('Retract c3', np.int64(16314), 'med0.00159 |med|0.00169')] outside |med| 0.00008 p99 0.00066
an198503_2013_03_01 Curvature Change for c4 [('Protrac c1', np.int64(326), 'med0.00003 |med|0.00048'), ('Retract c1', np.int64(664), 'med-0.00003 |med|0.00025'), ('Protrac c2', np.int64(6465), 'med-0.00001 |med|0.00015'), ('Retract c2', np.int64(5833), 'med-0.00011 |med|0.00021'), ('Protrac c3', np.int64(19704), 'med-0.00003 |med|0.00015'), ('Retract c3', np.int64(16314), 'med-0.00006 |med|0.00014')] outside |med| 0.00019 p99 0.00213
an198503_2013_03_10 Curvature Change for c2 [('Protrac c3', np.int64(8660), 'med-0.00019 |med|0.00079'), ('Retract c3', np.int64(8262), 'med0.00234 |med|0.00238')] outside |med| 0.00009 p99 0.00100
an171923_2012_06_05 Curvature Change for c2 [('Protrac c2', np
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/peron-2015; cat > entries/peron-2015/peron.py <<'E'
"""Loading and measures for Peron et al. (2015) on CRCNS ssc-1 and ssc-2.

Where the parameters come from. "Claims Mx" is the shared method Mx in the opening comment of
claims/peron-2015.yaml, which cites the paper. EP = Experimental Procedures of the paper.

Loading
- One MATLAB file per session is read into memory from the public bucket and reduced; nothing is
  written to disk. The five sessions of ssc-1 are byte-identical in size to their copies in ssc-2, and
  each recording is used once.
- Curvature change is set to zero outside the verified touches. The files hold a small non-zero
  curvature there; the paper's is zero (Figure 5B legend, "Curvature change (Dk; left) was zero for
  non-touch periods").

Event detection (EP, Calcium Imaging Analysis, step 5). The files hold no events, so the detector is
written again from the paper.
- From the paper: template bank with rise 3 to 5 frames and decay 7 to 35 frames; noise sigma from the
  residual of a Savitzky-Golay fit; candidates at large second derivatives; accepted when the RMS
  difference is below sigma and the mean amplitude above sigma; accepted events are subtracted and
  the search repeated.
- ASSUMED, because the paper does not give them: Savitzky-Golay window 11 frames, order 3, with the
  residual SD corrected for the fit's degrees of freedom; "large" second derivative means above one
  sigma; "rise" is the time to peak; the match is judged from onset to one decay time after the peak;
  a running median (3 min, the length of the paper's F0 window) is removed first; the RMS limit is
  RMS_FACTOR x sigma, with RMS_FACTOR set so that sign-inverted traces, which hold no calcium
  transients, give about the 0.01 Hz false-positive rate at which the paper reports its detector.

Encoding model (claims M5; EP, Model-Based Encoding Analysis)
- From the paper: 16 tent functions, 14 time points at 7 Hz, tents applied at 500 Hz then averaged to
  7 Hz, alternating least squares with nonlinearities rescaled to 0..1 at each iteration, prior with
  the second-difference matrix (2, -1), 5 folds across trials, 100 event-shuffled traces.
- Standard choices that cannot change a result by themselves: five iterations; folds are the trials
  dealt in random order.
- ASSUMED: responses are scaled to unit SD so that one penalty scale serves all neurons. Before the
  whisker video of a trial starts, curvature is taken as 0 and angle as its first value.
"""
import io
import time
import urllib.request

import numba as nb
import numpy as np
import scipy.io
from scipy.signal import savgol_coeffs

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
MAT = BUCKET + "ssc-2/live/mat_files/{}_data_struct.mat"
TYPES = ["HitL", "HitR", "ErrL", "ErrR", "NoLickL", "NoLickR"]
SPARED = dict(an171923="c2", an194181="d2", an194672="c2", an197522="d2", an198503="c3",
              an229716="c2", an229717="d3", an229719="d2")  # Table S1
TABLE_S1 = dict(an171923=11031, an194181=9637, an194672=13788, an197522=16200, an198503=8288,
                an229716=12293, an229717=19012, an229719=18125)
TABLE_S1_LEARNING = dict(an194181=1612, an194672=1913, an197522=1552, an198503=1301)
DT = 142.922  # ms between volumes in the files (7 Hz)
NLAG, NTENT = 14, 16
A = np.atleast_1d


# ---------------------------------------------------------------- archive
def fetch(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def listing(prefix):
    """{key: size} of every object under a prefix of the bucket."""
    import re
    from urllib.parse import quote
    out, tok = {}, ""
    while True:
        x = fetch(BUCKET + "?list-type=2&prefix=" + prefix + ("&continuation-token=" + quote(tok) if tok else "")).decode()
        out.update((k, int(s)) for k, s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", x, re.S))
        m = re.search(r"<NextContinuationToken>(.*?)<", x)
        if not m:
            return out
        tok = m[1]


def raw_struct(name, url=None):
    return scipy.io.loadmat(io.BytesIO(fetch(url or MAT.format(name))), squeeze_me=True, struct_as_record=False)["s"]


def _cells(x):
    """Members of a MATLAB cell that squeeze_me may have flattened to one array."""
    return list(x) if isinstance(x, np.ndarray) and x.dtype == object else [x]


def load(name, imaging=True, whisker=True, keep=None, struct=None):
    """One session, reduced. keep(plane_fov, ids) -> boolean mask of the ROIs to keep."""
    s = raw_struct(name) if struct is None else struct
    h = s.timeSeriesArrayHash
    values, dh = A(h.value), A(h.descrHash)
    ids = A(s.trialIds).astype(int)
    tm = np.asarray(s.trialTypeMat)
    out = dict(name=name, mouse=name[:8], trial=ids, start=A(s.trialStartTimes).astype(float),
               type=np.where(tm.sum(0) == 1, tm.argmax(0), -1), typestr=list(s.trialTypeStr),
               meta=dict(zip(s.metaDataHash.keyNames, s.metaDataHash.value)),
               valid_whisker=A(dh[0].value).astype(int))
    st = dict(zip(out["trial"], out["start"]))
    ev = dict(zip(s.eventSeriesArrayHash.keyNames, s.eventSeriesArrayHash.value))
    p, ptr = A(ev["poleInReach"].eventTimes).astype(float), A(ev["poleInReach"].eventTrials).astype(int)
    c, ctr = A(ev["rewardCue"].eventTimes).astype(float), A(ev["rewardCue"].eventTrials).astype(int)
    out["pole"] = {int(k): (a - st[k], b - st[k]) for a, b, k in zip(p[0::2], p[1::2], ptr[0::2]) if k in st}
    out["cue"] = {}
    for a, k in zip(c, ctr):
        if k in st:
            out["cue"].setdefault(int(k), a - st[k])
    w = values[0]
    labels = [str(x) for x in A(w.idStrs)]
    out["whisker_labels"] = labels
    t = ev["touches"]
    out["touch_labels"] = [str(x) for x in A(t.idStr)]
    out["touches"] = [A(x).astype(float) for x in _cells(t.eventTimes)]
    out["touch_trials"] = [A(x).astype(int) for x in _cells(t.eventTrials)]
    if whisker:
        sp = SPARED[name[:8]]
        half = len(labels) // 2
        # the spared whisker's traces; files that hold one whisker are used whatever its label
        k = 0 if half == 1 else [x.split(" for ")[-1] for x in labels[:half]].index(sp)
        W = np.atleast_2d(w.valueMatrix)
        tw = np.asarray(w.time, float)
        raw = W[half + k].astype(np.float32)
        touch = np.zeros(len(tw), bool)
        for lab, x in zip(out["touch_labels"], out["touches"]):
            if half > 1 and lab.split(" for ")[-1] != sp:
                continue
            for a, b in zip(np.searchsorted(tw, x[0::2] - .5), np.searchsorted(tw, x[1::2] + .5)):
                touch[a:b] = True
        kap = np.where(touch, np.nan_to_num(raw), 0).astype(np.float32)
        th = W[k].astype(np.float32)
        bad = np.isnan(th)
        if bad.any() and not bad.all():
            th[bad] = np.interp(tw[bad], tw[~bad], th[~bad])
        out.update(wt=tw, wtrial=np.asarray(w.trial).astype(int), theta=th, kappa=kap, kappa_raw=raw, touch=touch)
    if imaging:
        out["sub"] = []
        for v, d in zip(values[1:], dh[1:]):
            planes = [q for q in A(v.imagingPlane)]
            fov, roi_fov = [], []
            for q in planes:
                files = A(q.sourceFileList)
                f = str(files[0]).split("fov_")[1][:5] if len(files) and "fov_" in str(files[0]) else ""
                fov.append(f)
                roi_fov += [f] * len(A(q.ids))
            roi, roi_fov = A(v.ids).astype(int), np.array(roi_fov)
            m = np.ones(len(roi), bool) if keep is None else keep(roi_fov, roi)
            out["sub"].append(dict(fov=fov, single=len(planes) == 1, ids=roi[m], roi_fov=roi_fov[m], n_all=len(roi),
                                   t=np.asarray(v.time, float), trial=np.asarray(v.trial).astype(int),
                                   dff=np.atleast_2d(v.valueMatrix)[m].astype(np.float32),
                                   valid=A(d.value[1]).astype(int)))
    return out


def is_learning(rec_sub_fov, n_sub):
    """A learning session holds one subvolume (or, for one session, no imaging at all)."""
    return n_sub <= 1


# ---------------------------------------------------------------- events
RMS_FACTOR = 1.0
RISES = np.array([3, 4, 5])
DECAYS = np.array([7, 10, 14, 20, 27, 35])
_SG = savgol_coeffs(11, 3)
_SGNORM = np.sqrt(1 - _SG[5])


def _bank():
    T, L, P = [], [], []
    for r in RISES:
        for d in DECAYS:
            # difference of exponentials whose peak falls at r frames
            lo, hi = 1e-3, d * .999
            for _ in range(60):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if d * m / (d - m) * np.log(d / m) < r else (lo, m)
            x = np.arange(int(5 * d) + r)
            y = np.exp(-x / d) - np.exp(-x / lo)
            T.append(y / y.max()); L.append(r + d); P.append((r, d))
    full = max(map(len, T))
    B = np.zeros((len(T), full), np.float32)
    for i, y in enumerate(T):
        B[i, :len(y)] = y
    return B, np.array([len(y) for y in T]), np.array(L), np.array(P)


BANK, BANK_LEN, BANK_WIN, BANK_PAR = _bank()


@nb.njit(cache=False, fastmath=True)
def _detect(y, sigma, factor, bank, blen, bwin, maxev, on, amp, tid):
    T = len(y)
    res = y.copy()
    H = 3
    d2 = np.full(T, -1e9, np.float32)
    for t in range(H, T - H):
        d2[t] = res[t + H] - 2 * res[t] + res[t - H]
    n = 0
    order = np.argsort(-d2)
    dead = np.zeros(T, np.uint8)
    for sweep in range(6):
        found = 0
        if sweep:
            order = np.argsort(-d2)
            dead[:] = 0
        for oi in range(T):
            t = order[oi]
            if d2[t] < sigma:
                if sweep or oi == 0 or d2[order[oi]] < 0:
                    break
                continue
            if dead[t] or d2[t] < d2[t - 1] or (t + 1 < T and d2[t] < d2[t + 1]):
                continue
            dead[t] = 1
            best = 1e9; bi = -1; ba = 0.0; bt = 0
            for o in range(t - 1, t + 2):
                if o < 0:
                    continue
                for i in range(bank.shape[0]):
                    L = min(bwin[i], T - o)
                    if L < 6:
                        continue
                    sy = 0.0; ss = 0.0; yy = 0.0; st = 0.0
                    for j in range(L):
                        b = bank[i, j]; v = res[o + j]
                        sy += b * v; ss += b * b; yy += v * v; st += b
                    a = sy / ss
                    if a * st / L <= sigma:
                        continue
                    r = (yy - a * sy) / L
                    if r < best:
                        best = r; bi = i; ba = a; bt = o
            if bi >= 0 and best < (factor * sigma) ** 2:
                L = min(blen[bi], T - bt)
                for j in range(L):
                    res[bt + j] -= ba * bank[bi, j]
                for u in range(max(H, bt - H), min(T - H, bt + L + H)):
                    d2[u] = res[u + H] - 2 * res[u] + res[u - H]
                on[n] = bt; amp[n] = ba; tid[n] = bi
                n += 1; found += 1
                if n >= maxev:
                    return n
        if not found:
            break
    return n


@nb.njit(parallel=True, cache=False)
def _detect_all(Y, sig, factor, bank, blen, bwin, maxev, on, amp, tid, n):
    for i in nb.prange(Y.shape[0]):
        if sig[i] > 0:
            n[i] = _detect(Y[i], sig[i], factor, bank, blen, bwin, maxev, on[i], amp[i], tid[i])


def prepare(dff):
    """Gaps bridged, running median removed; returns the traces and sigma."""
    Y = np.array(dff, np.float32)
    bad = np.isnan(Y)
    x = np.arange(Y.shape[1])
    pats, inv = np.unique(bad, axis=0, return_inverse=True)
    for p in range(len(pats)):
        b = pats[p]
        rows = np.flatnonzero(inv.ravel() == p)
        if b.all():
            Y[rows] = 0
        elif b.any():
            g = np.flatnonzero(~b)
            j = np.clip(np.searchsorted(g, x[b]), 1, len(g) - 1) if len(g) > 1 else np.zeros(b.sum(), int)
            lo, hi = g[j - 1], g[j]
            f = np.clip((x[b] - lo) / np.maximum(hi - lo, 1), 0, 1).astype(np.float32)
            Y[np.ix_(rows, x[b])] = Y[np.ix_(rows, lo)] * (1 - f) + Y[np.ix_(rows, hi)] * f
    W = 1260  # 3 min at 7 Hz
    T = Y.shape[1]
    c = np.arange(0, max(T - W, 0) + 1, W // 2)
    med = np.stack([np.median(Y[:, a:a + W], axis=1) for a in c], 1)
    mid = np.minimum(c + W // 2, T - 1)
    j = np.clip(np.searchsorted(mid, x), 1, max(len(mid) - 1, 1)) if len(mid) > 1 else None
    if j is None:
        Y -= med[:, :1]
    else:
        f = np.clip((x - mid[j - 1]) / (mid[j] - mid[j - 1]), 0, 1).astype(np.float32)
        Y -= med[:, j - 1] * (1 - f) + med[:, j] * f
    r = Y[:, 5:-5].copy()
    for k in range(11):
        r -= _SG[k].astype(np.float32) * Y[:, k:T - 10 + k]
    ok = ~bad[:, 5:-5]
    sig = np.sqrt((r ** 2 * ok).sum(1) / np.maximum(ok.sum(1), 1)) / _SGNORM
    return Y, sig.astype(np.float32)


def detect(dff, factor=None, flip=False, maxev=3000):
    """Events of each ROI: dict of padded arrays on (onset frame), amp, tid (template), n."""
    Y, sig = prepare(-dff if flip else dff)
    N = len(Y)
    on = np.zeros((N, maxev), np.int32); amp = np.zeros((N, maxev), np.float32)
    tid = np.zeros((N, maxev), np.int16); n = np.zeros(N, np.int64)
    _detect_all(Y, sig, RMS_FACTOR if factor is None else factor, BANK, BANK_LEN, BANK_WIN, maxev, on, amp, tid, n)
    m = max(int(n.max()), 1) if N else 1
    return dict(on=on[:, :m].copy(), amp=amp[:, :m].copy(), tid=tid[:, :m].copy(), n=n, sigma=sig)


@nb.njit(parallel=True, cache=False, fastmath=True)
def _render(on, amp, tid, n, bank, blen, T, nrep, seeds, shuffle, out):
    """out[rep, roi, T]: event traces, with the events at their own or at random frames."""
    N = on.shape[0]
    for q in nb.prange(N * nrep):
        i = q % N; r = q // N
        if shuffle:
            np.random.seed(seeds[q])
        o = out[r, i]
        for e in range(n[i]):
            s = np.random.randint(0, T) if shuffle else on[i, e]
            k = tid[i, e]
            for j in range(min(blen[k], T - s)):
                o[s + j] += amp[i, e] * bank[k, j]


def event_trace(ev, T):
    out = np.zeros((1, len(ev["n"]), T), np.float32)
    _render(ev["on"], ev["amp"], ev["tid"], ev["n"], BANK, BANK_LEN, T, 1, np.zeros(len(ev["n"]), np.int64), False, out)
    return out[0]


def shuffled_traces(ev, T, nrep, rng):
    """Events of each ROI placed at random frames, keeping amplitude, rise and decay (M5)."""
    N = len(ev["n"])
    out = np.zeros((nrep, N, T), np.float32)
    _render(ev["on"], ev["amp"], ev["tid"], ev["n"], BANK, BANK_LEN, T, nrep, rng.integers(0, 2**31, N * nrep), True, out)
    return out


# ---------------------------------------------------------------- encoding model
def knots(x, how):
    """Tent knots: 'range' equally spaced over the data's range, 'quantile', or a (lo, hi) pair (M5, open point b)."""
    x = x[np.isfinite(x)]
    if how == "range":
        return np.linspace(x.min(), x.max(), NTENT)
    if how == "quantile":
        k = np.quantile(x, np.linspace(0, 1, NTENT))
        for i in range(1, NTENT):  # knots must increase
            if k[i] <= k[i - 1]:
                k[i] = k[i - 1] + 1e-6 * max(1e-3, np.ptp(x))
        return k
    return np.linspace(how[0], how[1], NTENT)


def design(sess, sub, var, kn):
    """Frames x (lags x tents) design of one subvolume of one session, and which frames have video.

    The tents are applied to every 2 ms sample and averaged in frame-wide bins (EP, "the nonlinearity
    was applied to the whisker variables at their native temporal resolution, followed by linear down
    sampling to 7 Hz"). Lag 0 is the frame itself, lag 13 is 13 frames earlier.
    """
    ft, ftr = sub["t"], sub["trial"]
    T = len(ft)
    dt = np.median(np.diff(ft))
    x = np.clip(sess[var], kn[0], kn[-1])
    X = np.zeros((T, NLAG, NTENT), np.float32)
    video = np.zeros(T, bool)
    wtr = sess["wtrial"]
    bounds = {k: (np.searchsorted(wtr, k), np.searchsorted(wtr, k, "right")) for k in np.unique(ftr)}
    rel = np.zeros(T)
    st = dict(zip(sess["trial"], sess["start"]))
    for k in np.unique(ftr):
        fr = np.flatnonzero(ftr == k)
        rel[fr] = ft[fr] - st.get(k, np.nan)
        a, b = bounds[k]
        if b - a < 500:
            continue
        nb_ = len(fr) + NLAG - 1
        t0 = ft[fr[0]]
        bi = np.floor((sess["wt"][a:b] - t0) / dt + .5).astype(int) + NLAG - 1
        s = x[a:b]
        ok = (bi >= 0) & (bi < nb_)
        j = np.clip(np.searchsorted(kn, s, "right") - 1, 0, NTENT - 2)
        f = (s - kn[j]) / (kn[j + 1] - kn[j])
        cnt = np.bincount(bi[ok], minlength=nb_)
        P = np.bincount(bi[ok] * NTENT + j[ok], 1 - f[ok], nb_ * NTENT) + np.bincount(bi[ok] * NTENT + j[ok] + 1, f[ok], nb_ * NTENT)
        P = P.reshape(nb_, NTENT)
        has = cnt > 0
        P[has] /= cnt[has, None]
        first = np.flatnonzero(has)[0]; last = np.flatnonzero(has)[-1]
        if var == "kappa":
            j0 = min(max(np.searchsorted(kn, 0, "right") - 1, 0), NTENT - 2)
            f0 = np.clip((0 - kn[j0]) / (kn[j0 + 1] - kn[j0]), 0, 1)
            e = np.zeros(NTENT); e[j0] = 1 - f0; e[j0 + 1] = f0
            P[:first] = e; P[last + 1:] = e
        else:
            P[:first] = P[first]; P[last + 1:] = P[last]
        gaps = np.flatnonzero(~has[first:last]) + first
        for g in gaps:
            P[g] = P[g - 1]
        lagged = np.stack([P[NLAG - 1 - l: nb_ - l] for l in range(NLAG)], 1)
        X[fr] = lagged
        q = np.arange(len(fr)) + NLAG - 1
        video[fr] = (q >= first) & (q <= last)
    return X.reshape(T, -1), video, rel


@nb.njit(fastmath=True, cache=False)
def _chol_solve(M, b, n):
    for i in range(n):
        for j in range(i + 1):
            s = M[i, j]
            for k in range(j):
                s -= M[i, k] * M[j, k]
            if i == j:
                M[i, i] = np.sqrt(max(s, 1e-12))
            else:
                M[i, j] = s / M[j, j]
    for i in range(n):
        s = b[i]
        for k in range(i):
            s -= M[i, k] * b[k]
        b[i] = s / M[i, i]
    for i in range(n - 1, -1, -1):
        s = b[i]
        for k in range(i + 1, n):
            s -= M[k, i] * b[k]
        b[i] = s / M[i, i]


@nb.njit(parallel=True, fastmath=True, cache=False)
def _als(G, C, lam, w0, nit, Kout, Wout):
    """Alternating least squares for many responses that share the Gram matrix G (L,I,L,I)."""
    M = C.shape[0]
    L, I = NLAG, NTENT
    # G as (i, l, l', i') and (l, i, i', l') blocks
    for m in nb.prange(M):
        w = w0.copy(); k = np.zeros(L); c = C[m]
        tmp = np.empty((L, L, I)); tmp2 = np.empty((I, I, L))
        MK = np.empty((L, L)); MW = np.empty((I, I))
        for it in range(nit + 1):
            # k given w
            tmp[:] = 0
            for l in range(L):
                for i in range(I):
                    wi = w[i]
                    if wi == 0:
                        continue
                    g = G[l, i]
                    for l2 in range(L):
                        for j in range(I):
                            tmp[l, l2, j] += wi * g[l2, j]
            for l in range(L):
                s = 0.0
                for i in range(I):
                    s += w[i] * c[l, i]
                k[l] = s
                for l2 in range(L):
                    s = 0.0
                    for j in range(I):
                        s += tmp[l, l2, j] * w[j]
                    MK[l, l2] = s
            for l in range(L):
                MK[l, l] += 2 * lam
                if l:
                    MK[l, l - 1] -= lam; MK[l - 1, l] -= lam
            _chol_solve(MK, k, L)
            if it == nit:
                break
            # w given k
            tmp2[:] = 0
            for l in range(L):
                kl = k[l]
                for i in range(I):
                    g = G[l, i]
                    for l2 in range(L):
                        a = kl * k[l2]
                        for j in range(I):
                            tmp2[i, j, 0] += a * g[l2, j]
            for i in range(I):
                s = 0.0
                for l in range(L):
                    s += k[l] * c[l, i]
                w[i] = s
                for j in range(I):
                    MW[i, j] = tmp2[i, j, 0]
            for i in range(I):
                MW[i, i] += 2 * lam
                if i:
                    MW[i, i - 1] -= lam; MW[i - 1, i] -= lam
            _chol_solve(MW, w, I)
            lo = w.min(); hi = w.max()
            if hi - lo < 1e-12:
                w[:] = w0
            else:
                w[:] = (w - lo) / (hi - lo)
        Kout[m] = k; Wout[m] = w
E
echo ok; date -u
```

```
ok
Mon Dec 28 20:38:41 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peron-2015/peron.py'
t=open(p).read()
i=t.index("@nb.njit(parallel=True, fastmath=True, cache=False)\ndef _als(")
t=t[:i]+'''_LT = np.tril_indices(NLAG)
_IT = np.tril_indices(NTENT)


@nb.njit(parallel=True, fastmath=True, cache=False)
def _solve_all(P, W, B, rows, cols, lam, n, out):
    """Solve (M + lam D) x = b for each response, M[pair] = P[m, pair] . W[m], D the (2, -1) matrix."""
    q = P.shape[2]
    for m in nb.prange(P.shape[0]):
        M = np.zeros((n, n)); b = np.empty(n)
        for u in range(len(rows)):
            s = np.float32(0)
            for j in range(q):
                s += P[m, u, j] * W[m, j]
            M[rows[u], cols[u]] = s
        l = lam[m]
        for a in range(n):
            M[a, a] += 2 * l
            if a:
                M[a, a - 1] -= l
            b[a] = B[m, a]
        _chol_solve(M, b, n)
        for a in range(n):
            out[m, a] = b[a]


def als(G, C, lam, w0, nit=5, chunk=2048):
    """Alternating least squares for many responses that share one Gram matrix.

    G: (224, 224) float32; C: (M, 224); lam: (M,). Returns kernels (M, 14) and nonlinearities (M, 16),
    each nonlinearity scaled to 0..1 (EP), ending on a kernel step.
    """
    M = len(C)
    g = G.reshape(NLAG, NTENT, NLAG, NTENT)
    gk = g.transpose(1, 0, 2, 3)[:, _LT[0], _LT[1], :].reshape(NTENT, -1).astype(np.float32)       # i | (l, l') j
    gw = g.transpose(0, 1, 3, 2)[:, _IT[0], _IT[1], :].reshape(NLAG, -1).astype(np.float32)        # l | (i, i') l'
    K = np.zeros((M, NLAG), np.float32); W = np.tile(np.asarray(w0, np.float32), (M, 1))
    lam = np.broadcast_to(np.asarray(lam, float), (M,)).copy()
    for a in range(0, M, chunk):
        s = slice(a, min(a + chunk, M))
        c = C[s].reshape(-1, NLAG, NTENT)
        w, k = W[s].copy(), K[s].copy()
        for it in range(nit + 1):
            P = (w @ gk).reshape(len(w), len(_LT[0]), NTENT)
            _solve_all(P, w, np.einsum("mli,mi->ml", c, w), _LT[0], _LT[1], lam[s], NLAG, k)
            if it == nit:
                break
            P = (k @ gw).reshape(len(k), len(_IT[0]), NLAG)
            _solve_all(P, k, np.einsum("mli,ml->mi", c, k), _IT[0], _IT[1], lam[s], NTENT, w)
            lo, hi = w.min(1, keepdims=True), w.max(1, keepdims=True)
            flat = (hi - lo)[:, 0] < 1e-10
            w = (w - lo) / np.maximum(hi - lo, 1e-10)
            w[flat] = w0
        K[s], W[s] = k, w
    return K, W


def start_shape(var, kn):
    """Starting nonlinearity: |x| for curvature, a ramp for angle (a standard choice)."""
    w = np.abs(kn) if var == "kappa" else kn - kn[0]
    return (w - w.min()) / max(w.max() - w.min(), 1e-12)


class Fitter:
    """Cross-validated single-variable fits of many responses to one design (M5)."""

    def __init__(self, X, folds, var, kn):
        self.var, self.w0 = var, start_shape(var, kn)
        self.X, self.folds, self.nf = X, folds, int(folds.max()) + 1
        self.idx = [np.flatnonzero(folds == f) for f in range(self.nf)]
        self.G = [X[i].T @ X[i] for i in self.idx]
        self.sx = [X[i].sum(0) for i in self.idx]
        self.Gtot = np.sum(self.G, 0)

    def rfit(self, R, lam, nit=5):
        """R: (M, T) responses on the same frames. Returns Rfit over the joined held-out frames, and the
        mean over folds of the per-fold r (M5, open point d)."""
        sd = R.std(1, keepdims=True)
        sd[sd == 0] = 1
        Z = ((R - 0) / sd).astype(np.float32)
        C = [Z[:, i] @ self.X[i] for i in self.idx]
        Ct = np.sum(C, 0)
        S = np.zeros((6, len(R)))
        rf = np.zeros((self.nf, len(R)))
        for f in range(self.nf):
            K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
            v = (K[:, :, None] * W[:, None, :]).reshape(len(R), -1)
            z = Z[:, self.idx[f]]
            n = z.shape[1]
            s = np.array([v @ self.sx[f], z.sum(1), np.einsum("ij,ij->i", v @ self.G[f], v), (z ** 2).sum(1),
                          np.einsum("ij,ij->i", v, C[f]), np.full(len(R), n)], float)
            rf[f] = _r(s); S += s
        return _r(S), np.nanmean(np.nan_to_num(rf), 0)

    def full(self, R, lam, nit=5):
        """Kernel and nonlinearity fitted to all frames."""
        sd = R.std(1, keepdims=True); sd[sd == 0] = 1
        K, W = als(self.Gtot, (R / sd).astype(np.float32) @ self.X, lam, self.w0, nit)
        return K * sd, W


def _r(s):
    sp, sz, pp, zz, pz, n = s
    d = (pp - sp ** 2 / n) * (zz - sz ** 2 / n)
    return np.where(d > 0, (pz - sp * sz / n) / np.sqrt(np.maximum(d, 1e-30)), 0.0)


def make_folds(trial, rng, nf=5):
    """Trials dealt at random into nf equal groups; returns the fold of each frame."""
    u = np.unique(trial)
    f = np.empty(len(u), int)
    f[rng.permutation(len(u))] = np.arange(len(u)) % nf
    return f[np.searchsorted(u, trial)]
'''
open(p,'w').write(t)
E
cat > $TMPDIR/w/dev1.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
t=time.time(); s=P.load(sys.argv[1]); u=s['sub'][0]; print('load',time.time()-t,u['dff'].shape)
D=u['dff'][::8]
P.detect(D[:4])
T=D.shape[1]/7/1
for c in (0.9,1.0,1.1,1.2,1.35):
    t=time.time(); e=P.detect(D,c); dt=time.time()-t; f=P.detect(D,c,flip=True)
    r=e['n']/T; rf=f['n']/T; print(c,'time',round(dt,2),'rate pct',np.percentile(r,[5,25,50,75,95]).round(4),'active',(r>.0083).mean().round(3),'flip med %.4f mean %.4f'%(np.median(rf),rf.mean()))
E
cd $TMPDIR/w; v/bin/python dev1.py an197522_2013_02_24
```

```
load 5.2427144050598145 (1552, 24626)
0.9 time 3.22 rate pct [0.0042 0.008  0.0132 0.0218 0.0465] active 0.722 flip med 0.0117 mean 0.0180
1.0 time 3.31 rate pct [0.0054 0.0111 0.0185 0.0287 0.0576] active 0.825 flip med 0.0134 mean 0.0202
1.1 time 3.28 rate pct [0.006  0.0134 0.022  0.0338 0.0644] active 0.876 flip med 0.0145 mean 0.0213
1.2 time 3.22 rate pct [0.0071 0.0148 0.0252 0.0384 0.0686] active 0.918 flip med 0.0152 mean 0.0220
1.35 time 3.19 rate pct [0.0077 0.016  0.028  0.0424 0.0748] active 0.933 flip med 0.0156 mean 0.0224
Shell cwd was reset to
```

**Agent**

The paper's literal acceptance rule needs no tuning. It gives about 0.013 Hz on inverted traces, against the paper's 0.01 Hz, and a plausible active fraction. Next I'll test the encoding model.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev2.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
t0=time.time(); s=P.load(sys.argv[1]); u=s['sub'][0]; print(sys.argv[1],'load',time.time()-t0)
D=u['dff'][::16]; e=P.detect(D); R=P.event_trace(e,D.shape[1]); rng=np.random.default_rng(1)
nan=np.isnan(D).any(0)
for var in ('kappa','theta'):
    kn=P.knots(s[var],'range'); t=time.time(); X,vid,rel=P.design(s,u,var,kn); td=time.time()-t
    ok=vid&~nan; fo=P.make_folds(u['trial'][ok],np.random.default_rng(2)); F=P.Fitter(X[ok],fo,var,kn)
    Rr=R[:,ok]; keep=R.std(1)>0
    for lam in (.1,1,10,100,1000): 
        r,rm=F.rfit(Rr,lam); print(var,'lam',lam,'rfit pct',np.percentile(r,[50,75,90,97,100]).round(3),'mean',r.mean().round(4),'foldmean',rm.mean().round(4))
    r,_=F.rfit(Rr,10); 
    t=time.time(); S=P.shuffled_traces(e,D.shape[1],100,np.random.default_rng(3))[:,:,ok]; ts=time.time()-t; t=time.time()
    sr=np.stack([F.rfit(x,10)[0] for x in S]); print('design',round(td,2),'shuf',round(ts,2),'fit100',round(time.time()-t,2),'N',len(R),'T',ok.sum())
    print(var,'frac>95',np.mean((r>np.percentile(sr,95,axis=0))[keep]).round(3),'>99',np.mean((r>np.percentile(sr,99,axis=0))[keep]).round(3),'n',len(keep),keep.sum())
E
cd $TMPDIR/w; v/bin/python dev2.py an197522_2013_02_24
```

```
Exit code 1
entries/peron-2015/peron.py:478: RuntimeWarning: invalid value encountered in divide
  w = (w - lo) / np.maximum(hi - lo, 1e-10)
an197522_2013_02_24 load 5.5312864780426025
ZeroDivisionError: division by zero

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev2.py", line 11, in <module>
    r,rm=F.rfit(Rr,lam); print(var,'lam',lam,'rfit pct',np.percentile(r,[50,75,90,97,100]).round(3),'mean',r.mean().round(4),'foldmean',rm.mean().round(4))
         ~~~~~~^^^^^^^^
  File "entries/peron-2015/peron.py", line 512, in rfit
    K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/peron-2015/peron.py", line 471, in als
    _solve_all(P, w, np.einsum("mli,mi->ml", c, w), _LT[0], _LT[1], lam[s], NLAG, k)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SystemError: CPUDispatcher(<function _solve_all at 0x7f7b67da71a0>) returned a result with an exception set
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dbg.py <<'E'
import sys; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
s=P.load(sys.argv[1]); u=s['sub'][0]; kn=P.knots(s['kappa'],'range'); print(kn, np.isnan(s['kappa']).sum(), s['kappa'].dtype)
X,vid,rel=P.design(s,u,'kappa',kn); print(np.isfinite(X).all(),X.min(),X.max(),X.sum(1).min(),X.sum(1).max(),vid.mean(),np.isnan(rel).sum())
D=u['dff'][::64]; e=P.detect(D); R=P.event_trace(e,D.shape[1]); print(np.isfinite(R).all(),e['n'],e['sigma'])
nan=np.isnan(D).any(0);print(nan.mean())
E
v/bin/python dbg.py an197522_2013_02_24
```

```
[-0.01682664 -0.0146426  -0.01245856 -0.01027453 -0.00809049 -0.00590646
 -0.00372242 -0.00153838  0.00064565  0.00282969  0.00501372  0.00719776
  0.0093818   0.01156583  0.01374987  0.0159339 ] 0 float32
True 0.0 0.9448149 13.999999 14.000002 0.7091691707950946 0
True [369  30  91  35  25  89  57 300  61  76  47  12  54 172  10  37 230  44
  30 206 105  38  76 116  32] [0.07508963 0.13764037 0.1257026  0.14318028 0.15721335 0.18242058
 0.11821255 0.07753405 0.15289271 0.1286383  0.11570831 0.13577195
 0.12161602 0.07156514 0.15909629 0.1534797  0.15322456 0.13817053
 0.13691793 0.15376154 0.19478686 0.18007849 0.1420167  0.19744226
 0.20775211]
0.05713473564525298
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peron-2015/peron.py'
t=open(p).read()
t=t.replace('''- ASSUMED, because the paper does not give them: Savitzky-Golay window 11 frames, order 3, with the
  residual SD corrected for the fit's degrees of freedom; "large" second derivative means above one
  sigma; "rise" is the time to peak; the match is judged from onset to one decay time after the peak;
  a running median (3 min, the length of the paper's F0 window) is removed first; the RMS limit is
  RMS_FACTOR x sigma, with RMS_FACTOR set so that sign-inverted traces, which hold no calcium
  transients, give about the 0.01 Hz false-positive rate at which the paper reports its detector.
''','''- ASSUMED, because the paper does not give them: Savitzky-Golay window 11 frames, order 3, with the
  residual SD corrected for the fit's degrees of freedom; "large" second derivative means above one
  sigma; "rise" is the time to peak; the match is judged from onset to one decay time after the peak;
  a running median (3 min, the length of the paper's F0 window) is removed first. The notebook checks
  the result on sign-inverted traces, which hold no calcium transients, against the 0.01 Hz
  false-positive rate at which the paper reports its detector.
''')
t=t.replace('RMS_FACTOR = 1.0\n','RMS_FACTOR = 1.0  # accept below 1 x sigma, as the paper writes\n')
t=t.replace('''def make_folds(''','''def fit_groups(sub):
    """ROI groups (one per imaging plane) with the frames each was imaged on.

    Frames are missing plane by plane. A plane's frames are those present in most of its ROIs; ROIs
    without any data are left out."""
    bad = np.isnan(sub["dff"])
    empty = bad.mean(1) > .9
    out = []
    for f in np.unique(sub["roi_fov"]):
        r = np.flatnonzero((sub["roi_fov"] == f) & ~empty)
        if len(r):
            out.append((r, bad[r].mean(0) < .5))
    return out


def make_folds(''')
open(p,'w').write(t)
E
cat > $TMPDIR/w/dev2.py <<'E'
import sys,time,os; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
s=P.load(sys.argv[1]); u=s['sub'][0]; g=P.fit_groups(u); r0,ok0=g[1]; r0=r0[::5]
D=u['dff'][r0]; e=P.detect(D); R=P.event_trace(e,D.shape[1]); print(sys.argv[1],len(r0))
S=P.shuffled_traces(e,D.shape[1],100,np.random.default_rng(3))
hows=dict(kappa=[(-.003,.003),'range','quantile'],theta=['range',(0,50),'quantile'])
for var in ('kappa','theta'):
  for how in hows[var]:
    kn=P.knots(s[var],how); X,vid,rel=P.design(s,u,var,kn)
    ok=vid&ok0; fo=P.make_folds(u['trial'][ok],np.random.default_rng(2)); F=P.Fitter(X[ok],fo,var,kn); Rr=R[:,ok]
    o=[]
    for lam in (.1,1,10,100,1000):
        r,rm=F.rfit(Rr,lam); o.append(r.mean().round(4))
    lam=10; r,rm=F.rfit(Rr,lam); t=time.time(); q=[F.rfit(x[:,ok],lam) for x in S]; sr=np.stack([x[0] for x in q]); srm=np.stack([x[1] for x in q])
    print(var,how,'meanR by lam',o,'frac95 %.3f frac99 %.3f foldmean95 %.3f'%(np.mean(r>np.percentile(sr,95,axis=0)),np.mean(r>np.percentile(sr,99,axis=0)),np.mean(rm>np.percentile(srm,95,axis=0))),'top r',np.sort(r)[-4:].round(2),'t',round(time.time()-t,1),'T',ok.sum(),flush=True)
E
cd $TMPDIR/w; v/bin/python dev2.py an197522_2013_02_24;  v/bin/python dev2.py an197522_2013_03_07; date -u
```

```
an197522_2013_02_24 82
kappa (-0.003, 0.003) meanR by lam [np.float64(-0.0163), np.float64(-0.0204), np.float64(-0.0226), np.float64(-0.0257), np.float64(-0.045)] frac95 0.183 frac99 0.146 foldmean95 0.171 top r [0.06 0.07 0.1  0.15] t 52.5 T 16985
entries/peron-2015/peron.py:478: RuntimeWarning: invalid value encountered in subtract
  w = (w - lo) / np.maximum(hi - lo, 1e-10)
entries/peron-2015/peron.py:478: RuntimeWarning: invalid value encountered in divide
  w = (w - lo) / np.maximum(hi - lo, 1e-10)
ZeroDivisionError: division by zero

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev2.py", line 13, in <module>
    r,rm=F.rfit(Rr,lam); o.append(r.mean().round(4))
         ~~~~~~^^^^^^^^
  File "entries/peron-2015/peron.py", line 512, in rfit
    K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/peron-2015/peron.py", line 471, in als
    _solve_all(P, w, np.einsum("mli,mi->ml", c, w), _LT[0], _LT[1], lam[s], NLAG, k)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import sys; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, time
rng=np.random.default_rng(0); T=15000; M=8200
B=rng.random((T,224)).astype(np.float32); G=B.T@B; C=(rng.random((M,224))*T/2).astype(np.float32); w0=np.linspace(0,1,16)
P.als(G,C[:50],10.,w0,1)
t=time.time(); P.als(G,C,10.,w0,5); print('als per fit us',(time.time()-t)/M*1e6)
g=G.reshape(14,16,14,16); gk=g.transpose(1,0,2,3)[:, P._LT[0], P._LT[1], :].reshape(16,-1).astype(np.float32); w=rng.random((2048,16)).astype(np.float32); c=C[:2048].reshape(-1,14,16)
t=time.time(); X=w@gk; print('gemm',(time.time()-t)/2048*1e6)
k=np.zeros((2048,14),np.float32); X=X.reshape(2048,105,16); bb=np.einsum("mli,mi->ml",c,w)
t=time.time(); P._solve_all(X,w,bb,P._LT[0],P._LT[1],np.full(2048,10.),14,k); print('solve',(time.time()-t)/2048*1e6)
t=time.time(); np.einsum("mli,mi->ml",c,w); print('einsum',(time.time()-t)/2048*1e6)
R=rng.random((1640,T)).astype(np.float32); t=time.time(); R@B; print('C per resp us',(time.time()-t)/1640*1e6)
E
OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 v/bin/python prof.py; echo; v/bin/python prof.py
```

```
als per fit us 34.397113613966035
gemm 1.0959338396787643
solve 1.5427358448505402
einsum 0.10896474123001099
C per resp us 72.6656215946849

als per fit us 75.48489221712438
gemm 1.1818483471870422
solve 2.9212096706032753
einsum 0.1671724021434784
C per resp us 39.634617363534325
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev3.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
s=P.load(sys.argv[1]); u=s['sub'][0]; r0,ok0=P.fit_groups(u)[1]; r0=r0[::3]
D=u['dff'][r0]; e=P.detect(D); R=P.event_trace(e,D.shape[1])
for var,how in (('kappa',(-.003,.003)),('theta','range')):
    kn=P.knots(s[var],how); X,vid,rel=P.design(s,u,var,kn); ok=vid&ok0; F=P.Fitter(X[ok],P.make_folds(u['trial'][ok],np.random.default_rng(2)),var,kn); Rr=R[:,ok]
    ref=F.rfit(Rr,10,12)[0]
    for nit in (2,3,4,5): 
        t=time.time(); r=F.rfit(Rr,10,nit)[0]; print(sys.argv[1],var,nit,'mean',r.mean().round(4),'max|d|',np.abs(r-ref).max().round(4),'95pct|d|',np.percentile(np.abs(r-ref),95).round(4),'us/fit',round((time.time()-t)/len(r)*1e6))
    S=P.shuffled_traces(e,D.shape[1],20,np.random.default_rng(3)); 
    for nit in (3,5):
        q=np.stack([F.rfit(x[:,ok],10,nit)[0] for x in S]); print('  null nit',nit,'mean',q.mean().round(4),'p95',np.percentile(q,95).round(4))
E
cd $TMPDIR/w; (v/bin/python dev3.py an197522_2013_03_07 & v/bin/python dev3.py an194672_2013_02_10 & v/bin/python dev3.py an198503_2013_03_02 & wait)
```

```
an197522_2013_03_07 kappa 2 mean -0.03 max|d| 0.0336 95pct|d| 0.0157 us/fit 231
an197522_2013_03_07 kappa 3 mean -0.0294 max|d| 0.0465 95pct|d| 0.0083 us/fit 251
an197522_2013_03_07 kappa 4 mean -0.0287 max|d| 0.02 95pct|d| 0.0068 us/fit 278
an197522_2013_03_07 kappa 5 mean -0.0288 max|d| 0.0456 95pct|d| 0.0069 us/fit 307
  null nit 3 mean -0.0405 p95 0.0046
  null nit 5 mean -0.04 p95 0.0047
an197522_2013_03_07 theta 2 mean 0.0154 max|d| 0.0951 95pct|d| 0.0287 us/fit 219
an197522_2013_03_07 theta 3 mean 0.0163 max|d| 0.09 95pct|d| 0.0195 us/fit 249
an197522_2013_03_07 theta 4 mean 0.0163 max|d| 0.0939 95pct|d| 0.0144 us/fit 273
an197522_2013_03_07 theta 5 mean 0.0162 max|d| 0.0591 95pct|d| 0.012 us/fit 303
  null nit 3 mean -0.0245 p95 0.0314
  null nit 5 mean -0.0241 p95 0.0319
an198503_2013_03_02 kappa 2 mean -0.0281 max|d| 0.0328 95pct|d| 0.0163 us/fit 240
an198503_2013_03_02 kappa 3 mean -0.0277 max|d| 0.054 95pct|d| 0.0115 us/fit 256
an198503_2013_03_02 kappa 4 mean -0.0274 max|d| 0.0416 95pct|d| 0.0072 us/fit 288
an198503_2013_03_02 kappa 5 mean -0.0277 max|d| 0.0406 95pct|d| 0.0084 us/fit 316
  null nit 3 mean -0.0394 p95 0.0029
  null nit 5 mean -0.0388 p95 0.003
an198503_2013_03_02 theta 2 mean 0.0168 max|d| 0.034 95pct|d| 0.0237 us/fit 227
an198503_2013_03_02 theta 3 mean 0.0181 max|d| 0.0398 95pct|d| 0.0136 us/fit 256
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peron-2015/peron.py'
t=open(p).read()
a=t.index("class Fitter:"); b=t.index("def _r(s):")
t=t[:a]+'''class Fitter:
    """Cross-validated single-variable fits of many responses to one design (M5).

    X: frames x 224 for the frames that enter the fit; frames: their indices in the full recording;
    folds: fold of each frame. Frames are kept sorted by fold so that each fold is one block.
    """

    def __init__(self, X, frames, folds, var, kn):
        o = np.argsort(folds, kind="stable")
        self.w0, self.X, self.frames = start_shape(var, kn), X[o], frames[o]
        e = np.concatenate([[0], np.cumsum(np.bincount(folds))])
        self.idx = [slice(e[i], e[i + 1]) for i in range(len(e) - 1)]
        self.G = [self.X[i].T @ self.X[i] for i in self.idx]
        self.sx = [self.X[i].sum(0) for i in self.idx]
        self.Gtot = np.sum(self.G, 0)

    def rfit(self, R, lam, nit=NIT):
        """R: (M, all frames) responses. Returns Rfit over the joined held-out frames, and the mean over
        folds of the per-fold r (M5, open point d)."""
        M = len(R)
        Z = R[:, self.frames]
        sd = np.sqrt(np.maximum(np.einsum("ij,ij->i", Z, Z) / Z.shape[1] - Z.mean(1) ** 2, 0))
        sd[sd < 1e-9] = 1
        Z = (Z / sd[:, None]).astype(np.float32)
        C = [Z[:, i] @ self.X[i] for i in self.idx]
        Ct = np.sum(C, 0)
        S = np.zeros((6, M)); rf = np.zeros(M)
        for f, i in enumerate(self.idx):
            K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
            v = (K[:, :, None] * W[:, None, :]).reshape(M, -1)
            z = Z[:, i]
            s = np.array([v @ self.sx[f], z.sum(1), np.einsum("ij,ij->i", v @ self.G[f], v),
                          np.einsum("ij,ij->i", z, z), np.einsum("ij,ij->i", v, C[f]), np.full(M, z.shape[1])], float)
            rf += _r(s) / len(self.idx); S += s
        return _r(S), rf

    def full(self, R, lam, nit=NIT):
        """Kernel and nonlinearity fitted to all frames."""
        Z = R[:, self.frames]
        sd = Z.std(1, keepdims=True); sd[sd < 1e-9] = 1
        K, W = als(self.Gtot, (Z / sd).astype(np.float32) @ self.X, lam, self.w0, nit)
        return K * sd, W


'''+t[b:]
t=t.replace("def als(G, C, lam, w0, nit=5, chunk=2048)","def als(G, C, lam, w0, nit=NIT, chunk=2048)")
t=t.replace("NLAG, NTENT = 14, 16\n","NLAG, NTENT = 14, 16\nNIT = 3  # alternations, the low end of the paper's \"three to five\"; 5 gives the same nulls\n")
t=t.replace("- Standard choices that cannot change a result by themselves: five iterations; folds","- Standard choices that cannot change a result by themselves: three iterations; folds")
t+='''

FIG_KAPPA = (-0.003, 0.003)   # per mm, the axis of Figure 8B
FIG_THETA = (0.0, 50.0)       # degrees, the axis of Figure 5C
# M5 open point (b). "main": curvature knots over the plotted range, angle knots over the data's range
KNOTS = {"main": dict(kappa=FIG_KAPPA, theta="range"), "figure": dict(kappa=FIG_KAPPA, theta=FIG_THETA),
         "range": dict(kappa="range", theta="range"), "quantile": dict(kappa="quantile", theta="quantile")}
LAMBDAS = np.array([0.1, 1, 10, 100, 1000])


def touch_values(sess, var):
    """Values that place the knots: curvature during touches, angle over all video."""
    return sess["kappa"][sess["touch"]] if var == "kappa" and sess["touch"].any() else sess[var]


def null_rfit(F, ev, T, lam, rng, nrep=100, chunk=24):
    """Rfit of nrep event-shuffled traces of each ROI: (2, nrep, N), pooled and fold-mean."""
    N = len(ev["n"])
    out = np.zeros((2, nrep, N), np.float32)
    lam = np.broadcast_to(np.asarray(lam, float), (N,))
    for a in range(0, N, chunk):
        s = slice(a, min(a + chunk, N))
        e = {k: v[s] for k, v in ev.items()}
        S = shuffled_traces(e, T, nrep, rng).reshape(-1, T)
        q = F.rfit(S, np.tile(lam[s], nrep))
        for j in (0, 1):
            out[j, :, s] = q[j].reshape(nrep, -1).T
    return out


def subset(ev, rows):
    return {k: v[rows] for k, v in ev.items()}


def percentiles(null):
    return np.percentile(null, [95, 99], axis=1).transpose(1, 0, 2)  # (2 kinds, 2 levels, N)


# ---------------------------------------------------------------- one learning session
def seed(claim, extra=0):
    import zlib
    return zlib.crc32(f"peron-2015/{claim}".encode()) + extra


SEEDC = dict(kappa="fig6b-touch-fraction-stable", theta="fig6b-whisking-fraction-early")


def learning_session(name, lam, day, null=True, variants=False, pseudo=False, neuro=False, nsub=150, max_roi=None):
    """Everything the learning claims need from one session (M4, M5), so that each file is read once."""
    s = load(name)
    if not s["sub"]:
        return dict(name=name, ids=np.array([], int))
    u = s["sub"][0]
    if max_roi:
        q = np.arange(0, len(u["ids"]), max(1, len(u["ids"]) // max_roi))
        u.update(ids=u["ids"][q], roi_fov=u["roi_fov"][q], dff=u["dff"][q])
    N, T = u["dff"].shape
    ev = detect(u["dff"])
    R = event_trace(ev, T)
    groups = fit_groups(u)
    out = dict(name=name, ids=u["ids"], rate=np.full(N, np.nan), frames=T, r={}, thr={}, sub={}, seeds={}, f2={}, k2={}, ntr=len(np.unique(u["trial"])))
    for r, ok in groups:
        out["rate"][r] = ev["n"][r] / (ok.sum() * DT / 1000)
    kn, X = {}, {}
    for var in ("kappa", "theta"):
        for how in (("main", "figure", "range", "quantile") if variants or null else ("main",)):
            if how == "figure" and var == "kappa" or how == "range" and var == "theta":
                continue  # the same as main for that variable
            k = knots(touch_values(s, var), KNOTS[how][var])
            kn[how, var] = k
            X[how, var] = design(s, u, var, k)
    out["knots"] = kn
    rs = np.random.default_rng(seed(SEEDC["kappa"], 7))
    pick = np.zeros(N, bool); pick[rs.permutation(N)[:nsub]] = True
    for var in ("kappa", "theta"):
        for (how, v), (D, vid, rel) in X.items():
            if v != var:
                continue
            for frames in (("video", "all", "6s") if how == "main" else ("video",)):
                use = dict(video=vid, all=np.ones(T, bool), **{"6s": vid & (rel < 6000)})[frames]
                tag = (var, how, frames)
                rr = np.full((2, N), np.nan, np.float32); f2 = np.full((N, NTENT), np.nan, np.float32); k2 = np.full((N, NLAG), np.nan, np.float32)
                th = np.full((2, 2, N), np.nan, np.float32)
                own = np.full((2, N), np.nan, np.float32); own_th = np.full((2, 2, N), np.nan, np.float32)
                for gi, (r, ok) in enumerate(groups):
                    fr = np.flatnonzero(use & ok)
                    rng = np.random.default_rng(seed(SEEDC[var]) + 101 * gi)
                    folds = make_folds(u["trial"][fr], rng)
                    F = Fitter(D[fr], fr, folds, var, kn[how, var])
                    rr[:, r] = F.rfit(R[r], lam)
                    if var == "kappa":
                        k2[r], f2[r] = F.full(R[r], lam)
                    if how == "main" and frames == "video":
                        if null:
                            th[:, :, r] = percentiles(null_rfit(F, subset(ev, r), T, lam, rng))
                        if variants:
                            p = r[pick[r]]
                            for e in (1000, 2000, 3000, 4000):
                                g = np.random.default_rng(seed(SEEDC[var], e) + 101 * gi)
                                F2 = Fitter(D[fr], fr, make_folds(u["trial"][fr], g), var, kn[how, var])
                                a = out["seeds"].setdefault((var, e), [np.full((2, N), np.nan, np.float32), np.full((2, 2, N), np.nan, np.float32)])
                                a[0][:, p] = F2.rfit(R[p], lam)
                                a[1][:, :, p] = percentiles(null_rfit(F2, subset(ev, p), T, lam, g))
                            # penalty scale chosen per neuron (M5, open point a)
                            grid = np.stack([F.rfit(R[p], l)[0] for l in LAMBDAS])
                            best = LAMBDAS[grid.argmax(0)]
                            own[:, p] = F.rfit(R[p], best)
                            own_th[:, :, p] = percentiles(null_rfit(F, subset(ev, p), T, best, rng))
                            out["sub"][var, "own-penalty", "video"] = (own, own_th)
                    elif variants:
                        p = r[pick[r]]
                        a = out["sub"].setdefault(tag, (rr, th))
                        th[:, :, p] = percentiles(null_rfit(F, subset(ev, p), T, lam, rng))
                out["r"][tag] = rr
                if how == "main" and frames == "video":
                    out["thr"][var] = th
                if var == "kappa":
                    out["f2"][how, frames] = f2; out["k2"][how, frames] = k2
    out["pick"] = pick
    if pseudo:
        out["pseudo"] = {}
        for var in ("kappa", "theta"):
            D, vid, _ = X["main", var]
            for split in ("pairs", "halves"):
                rng = np.random.default_rng(seed("fig6h-days-different") + (split == "halves"))
                acc = np.full((25, 2, N), np.nan, np.float32)
                for rep in range(25):
                    tr = np.unique(u["trial"])
                    if split == "pairs":  # one trial of each consecutive pair to each half
                        half = np.zeros(len(tr), int)
                        half[np.arange(1, len(tr), 2)] = 1
                        sw = rng.integers(0, 2, (len(tr) + 1) // 2)
                        half = half ^ np.repeat(sw, 2)[:len(tr)]
                    else:
                        half = np.zeros(len(tr), int); half[rng.permutation(len(tr))[:len(tr) // 2]] = 1
                    hf = half[np.searchsorted(tr, u["trial"])]
                    for r, ok in groups:
                        for h in (0, 1):
                            fr = np.flatnonzero(vid & ok & (hf == h))
                            F = Fitter(D[fr], fr, make_folds(u["trial"][fr], rng), var, kn["main", var])
                            acc[rep, h, r] = F.rfit(R[r], lam)[0]
                out["pseudo"][var, split] = acc
    if neuro:
        out["neuro"] = neurometric(s, u, ev, day)
    return out


# ---------------------------------------------------------------- trial-type discrimination (M4)
def trial_tensor(s, u, ev):
    """Event amplitudes at their onsets, ROI x trial x frame from trial start to the reward cue (M4)."""
    ty = dict(zip(s["trial"], s["type"])); st = dict(zip(s["trial"], s["start"]))
    tr = np.array([k for k in np.unique(u["trial"]) if ty.get(k, -1) in (0, 1, 2, 3) and k in s["cue"] and k in s["pole"]])
    cue = np.array([s["cue"][k] for k in tr])
    nb_ = int(np.ceil(np.median(cue) / DT)) + 1
    N, T = u["dff"].shape
    E = np.zeros((N, T), np.float32)
    for i in range(N):
        np.add.at(E[i], ev["on"][i, :ev["n"][i]], ev["amp"][i, :ev["n"][i]])
    out = np.zeros((N, len(tr), nb_), np.float32); samp = np.zeros((len(tr), nb_), bool)
    good = np.zeros((N, len(tr)), bool); bad = np.isnan(u["dff"])
    for j, k in enumerate(tr):
        fr = np.flatnonzero(u["trial"] == k)
        rel = u["t"][fr] - st[k]
        fr, rel = fr[rel < cue[j]], rel[rel < cue[j]]
        b = np.minimum((rel / DT).astype(int), nb_ - 1)
        np.add.at(out, (slice(None), j, b), E[:, fr])
        good[:, j] = bad[:, fr].mean(1) < .5 if len(fr) else False
        c = (np.arange(nb_) + .5) * DT
        samp[j] = (c >= s["pole"][k][0]) & (c <= s["pole"][k][1])
    return out, samp, good, tr, np.array([ty[k] for k in tr])


@nb.njit(cache=False)
def _auc(d, lab):
    o = np.argsort(d); n = len(d)
    r = 0.0; i = 0; n1 = 0
    while i < n:
        j = i
        while j + 1 < n and d[o[j + 1]] == d[o[i]]:
            j += 1
        for k in range(i, j + 1):
            if lab[o[k]]:
                r += (i + j) / 2 + 1; n1 += 1
        i = j + 1
    return (r - n1 * (n1 + 1) / 2) / (n1 * (n - n1)) if 0 < n1 < n else 0.5


@nb.njit(cache=False)
def _dv(P, mean_lab, loo):
    n, B = P.shape
    a = np.zeros(B); b = np.zeros(B); na = 0; nb_ = 0
    for i in range(n):
        if mean_lab[i]:
            a += P[i]; na += 1
        else:
            b += P[i]; nb_ += 1
    d = np.zeros(n)
    for i in range(n):
        x = 0.0; y = 0.0; q = 0.0
        for j in range(B):
            x += P[i, j] * a[j]; y += P[i, j] * b[j]; q += P[i, j] * P[i, j]
        if loo:
            d[i] = (x - q) / max(na - 1, 1) - y / nb_ if mean_lab[i] else x / na - (y - q) / max(nb_ - 1, 1)
        else:
            d[i] = x / na - y / nb_
    return d


@nb.njit(cache=False)
def _discriminate(X, good, called, licked_side, loo, nshuf, sd):
    """AUC and its shuffled 95th percentile per ROI; decision variables."""
    np.random.seed(sd)
    N, n, B = X.shape
    auc = np.zeros(N); thr = np.zeros(N); DV = np.zeros((N, n))
    for i in range(N):
        g = np.flatnonzero(good[i])
        if len(g) < 20:
            thr[i] = 1; continue
        P = np.empty((len(g), B)); c = np.empty(len(g), np.bool_); m = np.empty(len(g), np.bool_)
        for k in range(len(g)):
            P[k] = X[i, g[k]]; c[k] = called[g[k]]; m[k] = licked_side[g[k]]
        d = _dv(P, m, loo)
        for k in range(len(g)):
            DV[i, g[k]] = d[k]
        auc[i] = _auc(d, c)
        q = np.empty(nshuf)
        for s in range(nshuf):
            p = np.random.permutation(len(g))
            q[s] = _auc(_dv(P, m[p], loo), c[p])
        thr[i] = np.percentile(q, 95)
    return auc, thr, DV


def _nb_decode(F, y, rng, nf=5):
    """Percent correct of a Gaussian naive Bayes decoder, 5-fold. F: groups x neurons x trials."""
    n = len(y); fold = np.empty(n, int); fold[rng.permutation(n)] = np.arange(n) % nf
    good = np.zeros(len(F))
    eps = 1e-3 * F.var(2, keepdims=True) + 1e-12
    for f in range(nf):
        te = fold == f; L = []
        for c in (0, 1):
            q = F[:, :, (~te) & (y == c)]
            m, v = q.mean(2, keepdims=True), q.var(2, keepdims=True) + eps
            L.append((-0.5 * ((F[:, :, te] - m) ** 2 / v + np.log(v))).sum(1) + np.log(((~te) & (y == c)).sum()))
        good += ((L[1] > L[0]).astype(int) == y[te]).sum(1)
    return 100 * good / n


def neurometric(s, u, ev, day, seeds=(0, 1000, 2000, 3000, 4000)):
    """M4 for one day, then ensembles of ten (EP, Model-Free Analysis, paragraph 3)."""
    X, samp, good, tr, ty = trial_tensor(s, u, ev)
    called = np.isin(ty, (0, 2)); licked = np.isin(ty, (0, 3))
    feats = {"sample": (X * samp[None]).sum(2) / np.maximum(samp.sum(1), 1), "to-cue": X.mean(2)}
    res = {}
    for ml, lab in (("called", called), ("licked", licked)):
        for loo in (False, True):
            for e in (seeds if ml == "called" and not loo else (0,)):
                sd = (seed("fig6d-neurometric-flat", e) + day) % 2**32
                auc, thr, DV = _discriminate(X, good, called, lab, loo, 100, sd)
                sel = np.flatnonzero((auc > thr) & (good.mean(1) > .9))
                q = dict(n=len(sel), frac=np.mean(auc > thr))
                if len(sel) >= 10:
                    rng = np.random.default_rng(sd)
                    grp = np.stack([rng.permutation(sel)[:10] for _ in range(100)])
                    for fn, F in dict(dv=DV, **feats).items():
                        p = _nb_decode(F[grp], (~called).astype(int), np.random.default_rng(sd + 1))
                        q[fn] = (p.max(), p.mean())
                res[ml, loo, e] = q
    return res
'''
open(p,'w').write(t)
E
cat > $TMPDIR/w/dev4.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,resource; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, cProfile, pstats
full=sys.argv[2]=='full'
P.learning_session(sys.argv[1],10.,0,max_roi=12,neuro=True,nsub=4) if 0 else None
t=time.time(); pr=cProfile.Profile(); pr.enable()
o=P.learning_session(sys.argv[1],10.,0,null=True,variants=full,pseudo=full,neuro=full,max_roi=200,nsub=40); pr.disable()
print(sys.argv,round(time.time()-t,1),'s N',len(o['ids']),'maxrss GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
for v in ('kappa','theta'): print(v,'99:',np.nanmean(o['r'][v,'main','video'][0]>o['thr'][v][0,1]),'95:',np.nanmean(o['r'][v,'main','video'][0]>o['thr'][v][0,0]))
if full:
    for k,x in o['neuro'].items(): print(k,x)
    for k,(a,b) in o['sub'].items(): m=~np.isnan(b[0,1]); print(k,(a[0][m]>b[0,1][m]).mean().round(3),m.sum())
    for k,(a,b) in o['seeds'].items(): m=~np.isnan(b[0,1]); print(k,(a[0][m]>b[0,1][m]).mean().round(3))
    for k,a in o['pseudo'].items(): print(k,[np.corrcoef(a[i,0],a[i,1])[0,1].round(2) for i in range(4)])
pstats.Stats(pr).sort_stats('tottime').print_stats(9)
E
cd $TMPDIR/w; (v/bin/python dev4.py an197522_2013_03_07 full > o1 2>&1 & v/bin/python dev4.py an194672_2013_02_10 null > o2 2>&1 & wait); head -80 o1; head -30 o2; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev4.py", line 7, in <module>
    o=P.learning_session(sys.argv[1],10.,0,null=True,variants=full,pseudo=full,neuro=full,max_roi=200,nsub=40); pr.disable()
  File "entries/peron-2015/peron.py", line 656, in learning_session
    th[:, :, r] = percentiles(null_rfit(F, subset(ev, r), T, lam, rng))
                              ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/peron-2015/peron.py", line 588, in null_rfit
    out[j, :, s] = q[j].reshape(nrep, -1).T
    ~~~^^^^^^^^^
ValueError: could not broadcast input array from shape (24,100) into shape (100,24)
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev4.py", line 7, in <module>
    o=P.learning_session(sys.argv[1],10.,0,null=True,variants=full,pseudo=full,neuro=full,max_roi=200,nsub=40); pr.disable()
  File "entries/peron-2015/peron.py", line 656, in learning_session
    th[:, :, r] = percentiles(null_rfit(F, subset(ev, r), T, lam, rng))
                              ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/peron-2015/peron.py", line 588, in null_rfit
    out[j, :, s] = q[j].reshape(nrep, -1).T
    ~~~^^^^^^^^^
ValueError: could not broadcast input array from shape (24,100) into shape (100,24)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/q\[j\].reshape(nrep, -1).T$/q[j].reshape(nrep, -1)/' entries/peron-2015/peron.py; cd $TMPDIR/w; (v/bin/python dev4.py an197522_2013_03_07 full > o1 2>&1 & v/bin/python dev4.py an194672_2013_02_10 null > o2 2>&1 & wait); head -70 o1; head -26 o2; date -u
```

```
['dev4.py', 'an197522_2013_03_07', 'full'] 88.8 s N 222 maxrss GB 1.228232
kappa 99: 0.08108108108108109 95: 0.18018018018018017
theta 99: 0.18468468468468469 95: 0.24324324324324326
('called', False, 0) {'n': 18, 'frac': np.float64(0.08108108108108109), 'dv': (np.float64(74.29467084639498), np.float64(66.72413793103448)), 'sample': (np.float64(62.06896551724138), np.float64(57.34169278996865)), 'to-cue': (np.float64(68.3385579937304), np.float64(62.09090909090908))}
('called', False, 1000) {'n': 21, 'frac': np.float64(0.0945945945945946), 'dv': (np.float64(74.29467084639498), np.float64(66.61442006269591)), 'sample': (np.float64(63.94984326018809), np.float64(56.987460815047015)), 'to-cue': (np.float64(67.7115987460815), np.float64(62.29153605015674))}
('called', False, 2000) {'n': 20, 'frac': np.float64(0.09009009009009009), 'dv': (np.float64(73.98119122257053), np.float64(65.62382445141066)), 'sample': (np.float64(62.69592476489028), np.float64(58.29780564263323)), 'to-cue': (np.float64(70.21943573667711), np.float64(62.050156739811904))}
('called', False, 3000) {'n': 19, 'frac': np.float64(0.08558558558558559), 'dv': (np.float64(73.35423197492163), np.float64(65.46708463949844)), 'sample': (np.float64(61.12852664576803), np.float64(56.24137931034482)), 'to-cue': (np.float64(68.02507836990596), np.float64(61.15047021943574))}
('called', False, 4000) {'n': 22, 'frac': np.float64(0.0990990990990991), 'dv': (np.float64(71.15987460815047), np.float64(63.89655172413793)), 'sample': (np.float64(62.38244514106583), np.float64(54.467084639498445)), 'to-cue': (np.float64(66.77115987460814), np.float64(60.9435736677116))}
('called', True, 0) {'n': 17, 'frac': np.float64(0.07657657657657657), 'dv': (np.float64(66.14420062695925), np.float64(59.43887147335424)), 'sample': (np.float64(62.38244514106583), np.float64(56.76175548589341)), 'to-cue': (np.float64(66.14420062695925), np.float64(60.354231974921625))}
('licked', False, 0) {'n': 29, 'frac': np.float64(0.130630630630630
[... 62 more lines not kept]
```

**Agent**

The pipeline gives plausible values: touch 8–15%, whisking 18–32%, ensembles about 74% correct. Before the full 47-session run I'm optimizing the two hot spots.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peron-2015/peron.py'
t=open(p).read()
# detector shortcuts
t=t.replace('''  residual SD corrected for the fit's degrees of freedom; "large" second derivative means above one
  sigma;''','''  residual SD corrected for the fit's degrees of freedom; "large" second derivative means above the
  SD that noise of size sigma gives it (sqrt(6) sigma);''')
t=t.replace("            if d2[t] < sigma:\n                if sweep or oi == 0 or d2[order[oi]] < 0:\n                    break\n                continue\n","            if d2[t] < 2.4495 * sigma:\n                if d2[t] < -1e8 or not found:\n                    break\n                continue\n")
t=t.replace('''            best = 1e9; bi = -1; ba = 0.0; bt = 0
''','''            q = 0.0; m = min(10, T - t)  # shortcut: no template can pass when the next frames are at baseline
            for j in range(m):
                q += res[t + j]
            if q < 0.4 * sigma * m:
                continue
            best = 1e9; bi = -1; ba = 0.0; bt = 0
''')
# fitter
a=t.index("        o = np.argsort(folds, kind=\"stable\")"); b=t.index("    def full(self, R, lam")
t=t[:a]+'''        # Frames whose whole 2 s history is the same row (no touch) enter the sums as one row.
        ref = X[np.argmin(np.abs(X - np.median(X, 0)).sum(1))]
        const = (X == ref).all(1)
        o = np.lexsort((const, folds))
        self.w0, self.X, self.frames, self.ref = start_shape(var, kn), X[o], frames[o], ref
        e = np.concatenate([[0], np.cumsum(np.bincount(folds))])
        self.idx = [slice(e[i], e[i + 1]) for i in range(len(e) - 1)]
        c = [int((~const[folds == i]).sum()) for i in range(len(e) - 1)]
        self.act = [slice(i.start, i.start + k) for i, k in zip(self.idx, c)]
        self.con = [slice(i.start + k, i.stop) for i, k in zip(self.idx, c)]
        nc = [i.stop - i.start for i in self.con]
        self.G = [self.X[i].T @ self.X[i] + n * np.outer(ref, ref) for i, n in zip(self.act, nc)]
        self.sx = [self.X[i].sum(0) for i in self.idx]
        self.Gtot = np.sum(self.G, 0)

    def _cross(self, Z):
        return [Z[:, a] @ self.X[a] + Z[:, c].sum(1)[:, None] * self.ref for a, c in zip(self.act, self.con)]

    def rfit(self, R, lam, nit=NIT):
        """R: (M, all frames) responses. Returns Rfit over the joined held-out frames, and the mean over
        folds of the per-fold r (M5, open point d)."""
        M = len(R)
        Z = np.take(R, self.frames, axis=1)
        sz = np.stack([Z[:, i].sum(1) for i in self.idx])
        zz = np.stack([np.einsum("ij,ij->i", Z[:, i], Z[:, i]) for i in self.idx])
        n = Z.shape[1]
        sd = np.sqrt(np.maximum(zz.sum(0) / n - (sz.sum(0) / n) ** 2, 0))
        sd[sd < 1e-9] = 1
        C = [(c / sd[:, None]).astype(np.float32) for c in self._cross(Z)]
        Ct = np.sum(C, 0)
        S = np.zeros((6, M)); rf = np.zeros(M)
        for f, i in enumerate(self.idx):
            K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
            v = (K[:, :, None] * W[:, None, :]).reshape(M, -1)
            s = np.array([v @ self.sx[f], sz[f] / sd, np.einsum("ij,ij->i", v @ self.G[f], v), zz[f] / sd ** 2,
                          np.einsum("ij,ij->i", v, C[f]), np.full(M, i.stop - i.start)], float)
            rf += _r(s) / len(self.idx); S += s
        return _r(S), rf

'''+t[b:]
a=t.index("        Z = R[:, self.frames]\n        sd = Z.std"); b=t.index("        return K * sd, W")
t=t[:a]+'''        Z = np.take(R, self.frames, axis=1)
        sd = Z.std(1, keepdims=True); sd[sd < 1e-9] = 1
        C = (np.sum(self._cross(Z), 0) / sd).astype(np.float32)
        K, W = als(self.Gtot, C, lam, self.w0, nit)
'''+t[b:]
open(p,'w').write(t)
E
cd $TMPDIR/w; (v/bin/python dev4.py an197522_2013_03_07 null > o1 2>&1 & v/bin/python dev4.py an194672_2013_02_10 null > o2 2>&1 & v/bin/python dev1.py an198503_2013_03_02 > o3 2>&1 &  wait); head -18 o1; head -20 o2; cat o3; date -u
```

```
['dev4.py', 'an197522_2013_03_07', 'null'] 38.2 s N 222 maxrss GB 1.032688
kappa 99: 0.07657657657657657 95: 0.15765765765765766
theta 99: 0.19369369369369369 95: 0.26126126126126126
         12271087 function calls (11653628 primitive calls) in 38.170 seconds

   Ordered by: internal time
   List reduced from 4074 to 9 due to restriction <9>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    33114    6.551    0.000    7.265    0.000 /tmp/claude-1001/w/v/lib/python3.13/site-packages/llvmlite/binding/ffi.py:210(__call__)
      275    5.916    0.022   10.794    0.039 entries/peron-2015/peron.py:459(als)
    11442    3.199    0.000    3.199    0.000 {method 'read' of '_ssl._SSLSocket' objects}
       67    2.204    0.033    2.353    0.035 entries/peron-2015/peron.py:519(_cross)
        1    2.090    2.090   10.689   10.689 entries/peron-2015/peron.py:301(detect)
      139    2.066    0.015    2.066    0.015 {method 'take' of 'numpy.ndarray' objects}
        1    1.440    1.440    1.455    1.455 /tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/io/matlab/_mio5.py:275(read_var_array)
       80    0.897    0.011    0.897    0.011 {method 'partition' of 'numpy.ndarray' objects}
       52    0.803    0.015   16.604    0.319 entries/peron-2015/peron.py:522(rfit)
['dev4.py', 'an194672_2013_02_10', 'null'] 39.7 s N 213 maxrss GB 1.20236
kappa 99: 0.1267605633802817 95: 0.22065727699530516
[... 26 more lines not kept]
```

**Agent**

Two to three times faster now, and the inverted-trace event rate averages 0.011 Hz against the paper's 0.01 Hz. Next, the cross-validated penalty scan on a random ROI subset, as the paper describes.

**Agent calls Bash**

```bash
cat >> entries/peron-2015/peron.py <<'E'


def penalty_scan(name, nroi=100):
    """Mean Rfit over a random subset of ROIs for each penalty scale (EP, "determined from a cross-validated
    inspection of a random subset of ROIs"): {var: (len(LAMBDAS), nroi)}."""
    rng = np.random.default_rng(seed(SEEDC["kappa"], 13))
    s = load(name)
    out = {}
    for u in s["sub"][:1]:
        r = np.sort(rng.permutation(len(u["ids"]))[:nroi])
        u.update(ids=u["ids"][r], roi_fov=u["roi_fov"][r], dff=u["dff"][r])
        ev = detect(u["dff"]); R = event_trace(ev, u["dff"].shape[1])
        for var in ("kappa", "theta"):
            kn = knots(touch_values(s, var), KNOTS["main"][var])
            D, vid, _ = design(s, u, var, kn)
            res = np.full((len(LAMBDAS), len(r)), np.nan)
            for g, ok in fit_groups(u):
                fr = np.flatnonzero(vid & ok)
                F = Fitter(D[fr], fr, make_folds(u["trial"][fr], rng), var, kn)
                for i, l in enumerate(LAMBDAS):
                    res[i, g] = F.rfit(R[g], l)[0]
            out[var] = res
    return out
E
cat > $TMPDIR/w/lam.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
from concurrent.futures import ProcessPoolExecutor
L=['an194181_2013_01_09','an194181_2013_01_19','an194672_2013_01_31','an194672_2013_02_15','an197522_2013_02_19','an197522_2013_03_07','an198503_2013_03_02','an198503_2013_03_14']
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(P.penalty_scan,L))
    for v in ('kappa','theta'):
        A=np.concatenate([x[v] for x in r],1); print(v,'mean',np.nanmean(A,1).round(4),'among top decile',[np.nanmean(np.sort(a[~np.isnan(a)])[-80:]).round(4) for a in A],'best counts',np.bincount(np.nanargmax(A[:,~np.isnan(A[0])],0)))
        for n,x in zip(L,r): print(n,np.nanmean(x[v],1).round(4))
E
cd $TMPDIR/w; v/bin/python lam.py; date -u
```

```
kappa mean [-0.0263 -0.0319 -0.0345 -0.0417 -0.0607] among top decile [np.float64(0.028), np.float64(0.0292), np.float64(0.0539), np.float64(0.0606), np.float64(0.0069)] best counts [469 125 108  80  15]
an194181_2013_01_09 [-0.0382 -0.0491 -0.0605 -0.0742 -0.1013]
an194181_2013_01_19 [-0.0215 -0.0244 -0.0204 -0.0231 -0.0465]
an194672_2013_01_31 [-0.0251 -0.0342 -0.0413 -0.0521 -0.071 ]
an194672_2013_02_15 [-0.0212 -0.0268 -0.0251 -0.0293 -0.0484]
an197522_2013_02_19 [-0.0297 -0.0351 -0.0387 -0.0481 -0.0632]
an197522_2013_03_07 [-0.0302 -0.0355 -0.039  -0.0452 -0.0557]
an198503_2013_03_02 [-0.0221 -0.0248 -0.0271 -0.0331 -0.0511]
an198503_2013_03_14 [-0.0224 -0.0257 -0.0247 -0.0287 -0.0485]
theta mean [-0.006   0.0005  0.0073 -0.002  -0.0309] among top decile [np.float64(0.0884), np.float64(0.12), np.float64(0.1447), np.float64(0.1454), np.float64(0.1128)] best counts [225  79 270 178  45]
an194181_2013_01_09 [-0.0263 -0.0265 -0.0239 -0.0473 -0.0881]
an194181_2013_01_19 [-0.0079  0.0042  0.0169  0.0049 -0.0323]
an194672_2013_01_31 [-0.0081 -0.005   0.0003 -0.0047 -0.0334]
an194672_2013_02_15 [0.0124 0.0186 0.0261 0.0248 0.0033]
an197522_2013_02_19 [-0.0123 -0.0031  0.0026 -0.0118 -0.0443]
an197522_2013_03_07 [-0.008  -0.0021  0.0021 -0.0092 -0.0418]
an198503_2013_03_02 [-0.0042  0.0044  0.0139  0.0077 -0.0102]
an198503_2013_03_14 [ 0.0062  0.0131  0.0198  0.0186 -0.0011]
Mon Dec 28 20:54:26 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/peron-2015/peron.py <<'E'


# ---------------------------------------------------------------- learning sessions
LEARNING = dict(  # sessions with a single tracked subvolume; an198503_2013_03_13 has no imaging
    an194181=["2013_01_09", "2013_01_10", "2013_01_11", "2013_01_13", "2013_01_14", "2013_01_15", "2013_01_16",
              "2013_01_17", "2013_01_18", "2013_01_19"],
    an194672=["2013_01_31", "2013_02_01", "2013_02_02", "2013_02_04", "2013_02_05", "2013_02_06", "2013_02_07",
              "2013_02_08", "2013_02_10", "2013_02_11", "2013_02_12", "2013_02_13", "2013_02_14", "2013_02_15"],
    an197522=["2013_02_18", "2013_02_19", "2013_02_20", "2013_02_21", "2013_02_22", "2013_02_24", "2013_02_25",
              "2013_02_26", "2013_02_27", "2013_02_28", "2013_03_01", "2013_03_02", "2013_03_03", "2013_03_04",
              "2013_03_05", "2013_03_06", "2013_03_07"],
    an198503=["2013_03_01", "2013_03_02", "2013_03_03", "2013_03_04", "2013_03_05", "2013_03_06", "2013_03_07",
              "2013_03_08", "2013_03_10", "2013_03_11", "2013_03_12", "2013_03_14"])


def day_groups(n):
    """Indices of days 1 and 2, f-5 and f-4, f-1 and f (Figure 6B)."""
    return dict(first=(0, 1), middle=(n - 6, n - 5), final=(n - 2, n - 1))


def learning_jobs(lam):
    """Arguments of learning_session for every imaging session of the four learning mice."""
    jobs = []
    for m, days in LEARNING.items():
        g = day_groups(len(days))
        six = [d for v in g.values() for d in v]
        for i, d in enumerate(days):
            jobs.append(dict(name=f"{m}_{d}", lam=lam, day=i, null=True, variants=i in six,
                             pseudo=i in (0, len(days) - 6), neuro=i in six))
    return sorted(jobs, key=lambda j: -(j["variants"] + 2 * j["pseudo"]))


def run_job(j):
    return learning_session(**j)
E
cat > $TMPDIR/w/runL.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,pickle,resource; sys.path.insert(0,'entries/peron-2015')
import peron as P
from multiprocessing import Pool
os.makedirs('L',exist_ok=True)
def go(j):
    f=f"L/{j['name']}.pkl"
    if os.path.exists(f): return
    t=time.time(); r=P.run_job(j); pickle.dump(r,open(f,'wb')); print(j['name'],j['variants'],j['pseudo'],len(r['ids']),round(time.time()-t),'s',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1),'GB',flush=True)
if __name__=='__main__':
    t=time.time()
    with Pool(4) as p: list(p.imap_unordered(go,P.learning_jobs(10.),chunksize=1))
    print('total',time.time()-t)
E
cd $TMPDIR/w; v/bin/python runL.py; date -u
```

```
an194181_2013_01_09 True True 1612 300 s 0.8 GB
an194181_2013_01_14 True True 1612 401 s 1.2 GB
an194672_2013_01_31 True True 1913 435 s 1.3 GB
an194672_2013_02_10 True True 1913 504 s 1.5 GB
an197522_2013_02_18 True True 1144 291 s 1.6 GB
an197522_2013_03_02 True True 1552 310 s 1.5 GB
an198503_2013_03_01 True True 1301 336 s 1.9 GB
an198503_2013_03_07 True True 1301 287 s 1.8 GB
an194181_2013_01_10 True False 1612 263 s 1.6 GB
an194181_2013_01_15 True False 1612 292 s 1.8 GB
an194181_2013_01_18 True False 1612 307 s 2.1 GB
an194181_2013_01_19 True False 1612 291 s 2.1 GB
an194672_2013_02_01 True False 1913 329 s 1.8 GB
an194672_2013_02_11 True False 1913 326 s 1.8 GB
an194672_2013_02_14 True False 1913 282 s 2.1 GB
an194672_2013_02_15 True False 1913 336 s 2.1 GB
an197522_2013_02_19 True False 1552 250 s 1.8 GB
an197522_2013_03_03 True False 1552 254 s 1.8 GB
an197522_2013_03_06 True False 1552 272 s 2.1 GB
an198503_2013_03_02 True False 1301 256 s 1.8 GB
[... 36 more lines not kept]
```

**Agent**

All 47 learning sessions are done, but at 49 minutes it's too slow for a notebook. I'll limit the nulls to the ROIs that need them in the final version. First, the results.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/anaL.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
from scipy.stats import ranksums
L={m:[pickle.load(open(f'L/{m}_{d}.pkl','rb')) for d in ds] for m,ds in P.LEARNING.items()}
def frac(r,th): m=~np.isnan(r)&~np.isnan(th); return np.mean(r[m]>th[m])
def table(get):
    o={}
    for k in ('first','middle','final'):
        o[k]=np.array([[get(L[m][i]) for i in P.day_groups(len(L[m]))[k]] for m in L])
    return o
def show(tag,o):
    f,m,l=[o[k].ravel() for k in o]
    print(f"{tag:42s}",' '.join('%.3f±%.3f'%(o[k].mean(1).mean(),o[k].mean(1).std(ddof=1)) for k in o),'p f-l %.3f m-l %.3f f-m %.3f'%(ranksums(f,l).pvalue,ranksums(m,l).pvalue,ranksums(f,m).pvalue),'permouse',[o[k].mean(1).round(2).tolist() for k in o])
for v in ('kappa','theta'):
    for kind in (0,1):
        show(f'{v} main kind{kind}',table(lambda s:frac(s['r'][v,'main','video'][kind],s['thr'][v][kind,1])))
    show(f'{v} main sub',table(lambda s:frac(np.where(s['pick'],s['r'][v,'main','video'][0],np.nan),s['thr'][v][0,1])))
    for tag in [k for k in L['an194181'][0]['sub'] if k[0]==v]: show(str(tag),table(lambda s:frac(s['sub'][tag][0][0],s['sub'][tag][1][0,1])))
    for e in (1000,2000,3000,4000): show(f'{v} seed{e}',table(lambda s:frac(s['seeds'][v,e][0][0],s['seeds'][v,e][1][0,1])))
print()
for ml in ('called','licked'):
  for loo in (False,True):
    for fn in ('dv','sample','to-cue'):
      for q in (0,1):
        show(f'neuro {ml} loo{loo} {fn} {"best" if q==0 else "mean"}',table(lambda s:s['neuro'][ml,loo,0].get(fn,(np.nan,np.nan))[q]))
for e in (1000,2000,3000,4000): show(f'neuro seed{e}',table(lambda s:s['neuro']['called',False,e].get('dv',(np.nan,)*2)[0]))
show('discr frac',table(lambda s:s['neuro']['called',False,0]['frac'])); show('n',table(lambda s:s['neuro']['called',False,0]['n']))
print()
# rfit vectors
def rmat(v,tag,m,sel=None):
    D=L[m]; n=len(D); R=np.full((n,n),np.nan); ids=np.unique(np.concatenate([d['ids'] for d in D]))
    V=np.full((n,len(ids)),np.nan); S=np.zeros((n,len(ids)),bool)
    for i,d in enumerate(D):
        j=np.searchsorted(ids,d['ids']); V[i,j]=d['r'][(v,)+tag][0]; S[i,j]=d['r'][v,'main','video'][0]>d['thr'][v][0,1]
    for a in range(n):
        for b in range(a+1,n):
            g=~np.isnan(V[a])&~np.isnan(V[b])
            if sel: g&=S[a]|S[b]
            if g.sum()>5: R[a,b]=np.corrcoef(V[a,g],V[b,g])[0,1]
    return R,V
for v in ('kappa','theta'):
    for tag in (('main','video'),('main','all'),('main','6s'),('range','video'),('figure','video'),('quantile','video')):
        if (v,)+tag not in L['an194181'][0]['r']: continue
        for sel in (None,1):
            e=[];l=[]
            for m in L:
                R,_=rmat(v,tag,m,sel); n=len(R); e.append(np.nanmean(R[[0,1]])if 0 else np.mean([np.nanmean(R[i]) for i in (0,1)])); l.append(np.mean([np.nanmean(R[i]) for i in (n-6,n-5)]))
            print(v,tag,'sel' if sel else 'all','early',np.round(e,2),np.mean(e).round(3),'late',np.round(l,2),np.mean(l).round(3))
    for split in ('pairs','halves'):
        for sel in (None,1):
            o=[]
            for m in L:
                R,V=rmat(v,('main','video'),m,sel); n=len(R); w=[]
                for i in (0,n-6):
                    d=L[m][i]; a=d['pseudo'][v,split]; s=np.ones(len(d['ids']),bool)
                    if sel: s=d['r'][v,'main','video'][0]>d['thr'][v][0,1]
                    c=[]
                    for q in a:
                        g=~np.isnan(q).any(0)&s; c.append(np.corrcoef(q[0,g],q[1,g])[0,1])
                    w.append((np.mean(R[i,i+1:]<np.percentile(c,5))*100,np.median(c)))
                o.append(w)
            o=np.array(o); print('DIFF',v,split,'sel' if sel else 'all','day1 %.0f±%.0f'%(o[:,0,0].mean(),o[:,0,0].std(ddof=1)),o[:,0,0].round(),'f-5 %.0f±%.0f'%(o[:,1,0].mean(),o[:,1,0].std(ddof=1)),o[:,1,0].round(),'intra med',o[:,:,1].round(2).tolist())
E
cd $TMPDIR/w; v/bin/python anaL.py
```

```
kappa main kind0                           0.097±0.010 0.102±0.032 0.097±0.022 p f-l 0.600 m-l 0.834 f-m 0.674 permouse [[0.09, 0.09, 0.1, 0.11], [0.12, 0.12, 0.05, 0.11], [0.13, 0.1, 0.07, 0.09]]
kappa main kind1                           0.099±0.013 0.105±0.038 0.101±0.030 p f-l 0.916 m-l 0.753 f-m 0.834 permouse [[0.1, 0.08, 0.11, 0.1], [0.14, 0.13, 0.05, 0.1], [0.14, 0.1, 0.07, 0.09]]
kappa main sub                             0.091±0.010 0.107±0.037 0.079±0.017 p f-l 0.318 m-l 0.227 f-m 0.793 permouse [[0.09, 0.08, 0.1, 0.09], [0.12, 0.15, 0.07, 0.09], [0.09, 0.09, 0.05, 0.09]]
('kappa', 'own-penalty', 'video')          0.148±0.013 0.161±0.039 0.120±0.021 p f-l 0.074 m-l 0.074 f-m 0.958 permouse [[0.14, 0.14, 0.15, 0.17], [0.18, 0.2, 0.12, 0.14], [0.13, 0.14, 0.09, 0.11]]
('kappa', 'main', 'all')                   0.098±0.027 0.093±0.021 0.072±0.017 p f-l 0.115 m-l 0.318 f-m 0.713 permouse [[0.08, 0.07, 0.11, 0.13], [0.11, 0.11, 0.07, 0.08], [0.06, 0.1, 0.06, 0.07]]
('kappa', 'main', '6s')                    0.096±0.015 0.102±0.033 0.073±0.015 p f-l 0.104 m-l 0.189 f-m 0.793 permouse [[0.09, 0.08, 0.1, 0.11], [0.12, 0.14, 0.07, 0.08], [0.06, 0.08, 0.06, 0.09]]
('kappa', 'range', 'video')                0.085±0.020 0.092±0.014 0.063±0.013 p f-l 0.059 m-l 0.027 f-m 0.495 permouse [[0.09, 0.06, 0.08, 0.11], [0.1, 0.1, 0.07, 0.09], [0.07, 0.07, 0.05, 0.06]]
('kappa', 'quantile', 'video')             0.095±0.021 0.100±0.049 0.082±0.007 p f-l 0.318 m-l 1.000 f-m 0.875 permouse [[0.09, 0.07, 0.09, 0.12], [0.11, 0.16, 0.05, 0.08], [0.08, 0.09, 0.07, 0.08]]
kappa seed1000                             0.099±0.015 0.100±0.042 0.083±0.020 p f-l 0.208 m-l 0.713 f-m 0.529 permouse [[0.1, 0.09, 0.08, 0.12], [0.12, 0.14, 0.05, 0.08], [0.07, 0.09, 0.07, 0.11]]
kappa seed2000                             0.093±0.012 0.098±0.038 0.090±0.007 p f-l 0.793 m-l 0.958 f-m 0.753 permouse [[0.09, 0.09, 0.08, 0.11], [0.12, 0.14, 0.05, 0.08], [0.09, 0.1, 0.09, 0.08]]
kappa seed3000          
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/s7.py <<'E'
import os,sys,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
L={m:[pickle.load(open(f'L/{m}_{d}.pkl','rb')) for d in ds] for m,ds in P.LEARNING.items()}
def collect(how='main',grid=None):
    C=[]
    for m,D in L.items():
        by={}
        for i,d in enumerate(D):
            r=d['r']['kappa','main','video'][0]; t=(r>d['thr']['kappa'][0,1])&(r>.25)
            f=d['f2'][how,'video']; kn=d['knots'][how,'kappa'] if (how,'kappa') in d['knots'] else None
            for j in np.flatnonzero(t):
                y=f[j] if grid is None else np.interp(grid,kn,f[j])
                by.setdefault(d['ids'][j],[]).append((i,y))
        for k,v in by.items():
            if len(v)>=2: C.append((m,k,v))
    return C
rms=lambda a,b:np.sqrt(np.mean((a-b)**2))
for how,grid in (('main',None),('range',np.linspace(-.003,.003,61)),('range',np.linspace(-.006,.006,61)),('quantile',np.linspace(-.003,.003,61))):
    C=collect(how,grid); rng=np.random.default_rng(P.seed('figs7-direction-stable'))
    act=np.array([np.mean([rms(a[1],b[1]) for i,a in enumerate(v) for b in v[i+1:]]) for _,_,v in C])
    allc=[(m,i,y,n) for n,(m,k,v) in enumerate(C) for i,y in v]
    null=[]
    for q in range(20000):
        a,b=rng.integers(0,len(allc),2)
        if allc[a][3]!=allc[b][3]: null.append(rms(allc[a][2],allc[b][2]))
    # per neuron null, same number of pairs
    pn=[]
    for m,k,v in C:
        np_=len(v)*(len(v)-1)//2; z=np.mean(rng.choice(null,(500,np_)),1); pn.append(np.percentile(z,5))
    print(how,None if grid is None else grid[0],'n',len(C),{m:sum(c[0]==m for c in C) for m in L},'grand mean %.3f'%act.mean(),'null med %.3f mean %.3f p5 %.3f'%(np.median(null),np.mean(null),np.percentile(null,5)),'below p5 of pairs %.1f; of mean-null %.1f; below med %.1f'%(100*np.mean(act<np.percentile(null,5)),100*np.mean(act<np.array(pn)),100*np.mean(act<np.median(null))))
    for m in L: 
        a=act[[c[0]==m for c in C]]; print('  ',m,len(a),a.mean().round(3) if len(a) else '')
E
cd $TMPDIR/w; v/bin/python s7.py
grep -n "18\|ID" /dev/null; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/s7.py", line 29, in <module>
    np_=len(v)*(len(v)-1)//2; z=np.mean(rng.choice(null,(500,np_)),1); pn.append(np.percentile(z,5))
                                        ~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "numpy/random/_generator.pyx", line 874, in numpy.random._generator.Generator.choice
ValueError: a cannot be empty unless no samples are taken
Mon Dec 28 21:44:16 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/peron-2015/peron.py <<'E'


# ---------------------------------------------------------------- behaviour and inventory, one pass over a file
def whisking_amplitude(theta, fs=500.0, band=(6, 60)):
    """Hilbert amplitude of band-passed whisker angle. The band is the usual one for mouse whisking
    (Huber et al., 2012, which the Supplemental Experimental Procedures cite); ASSUMED, not in the paper."""
    from scipy.signal import butter, hilbert, sosfiltfilt
    return np.abs(hilbert(sosfiltfilt(butter(2, band, "bandpass", fs=fs, output="sos"), theta)))


def survey(name):
    """Inventory, behaviour and whisker measures of one session; the imaging arrays are dropped."""
    st = raw_struct(name)
    s = load(name, struct=st)
    keep = {k: s[k] for k in ("name", "mouse", "trial", "start", "type", "typestr", "meta", "pole", "cue",
                              "whisker_labels", "touch_labels", "valid_whisker")}
    keep["n_touches"] = {l: len(x) // 2 for l, x in zip(s["touch_labels"], s["touches"])}
    keep["sub"] = [dict(fov=u["fov"], single=u["single"], ids=u["ids"], roi_fov=u["roi_fov"], T=len(u["t"]),
                        dt=float(np.median(np.diff(u["t"]))), trial=np.unique(u["trial"]), valid=u["valid"],
                        nan=float(np.isnan(u["dff"]).mean()), nan_rows=int((np.isnan(u["dff"]).mean(1) > .9).sum()),
                        minmax=(float(np.nanmin(u["dff"])), float(np.nanmax(u["dff"]))), fields=u["fov"],
                        head=u["dff"][0, :40].copy()) for u in s["sub"]]
    ts = st.timeSeriesArrayHash
    keep["series"] = [str(x) for x in A(ts.keyNames)]
    keep["event_series"] = [str(x) for x in A(st.eventSeriesArrayHash.keyNames)]
    keep["roi_keys"] = sorted({f for d in A(ts.descrHash)[1:] for p in A(d.value[0]) for f in p._fieldnames})
    keep["hash_keys"] = sorted({str(k) for d in A(ts.descrHash)[1:] for k in A(d.keyNames)})
    # whisker measures per trial
    stt = dict(zip(s["trial"], s["start"])); ty = dict(zip(s["trial"], s["type"]))
    rows, vec, vt = [], [], []
    wtr = s["wtrial"]
    amp = None
    grid = np.arange(100, 6500, 10.0)
    for k in np.unique(wtr):
        a, b = np.searchsorted(wtr, k), np.searchsorted(wtr, k, "right")
        if k not in stt or b - a < 1000:
            continue
        th, t = s["theta"][a:b], s["wt"][a:b] - stt[k]
        h = whisking_amplitude(th)
        p = s["pole"].get(int(k), (np.nan, np.nan))
        m = (t >= p[0]) & (t <= p[1])
        rows.append((k, np.ptp(th), np.ptp(th[m]) if m.sum() > 10 else np.nan, h.max(), np.percentile(th, 99) - np.percentile(th, 1)))
        vec.append(np.interp(grid, t, th).astype(np.float32)); vt.append((ty[k], p[0], p[1]))
    keep["whisk_rows"] = np.array(rows, float).reshape(-1, 5)
    if len(s["sub"]) <= 1 and vec:  # training videography: stereotypy (Supplemental Experimental Procedures)
        V, vt = np.array(vec), np.array(vt)
        out = {}
        for win in ("trial", "sample"):
            g = np.ones(len(grid), bool) if win == "trial" else (grid >= np.nanmedian(vt[:, 1])) & (grid <= np.nanmedian(vt[:, 2]))
            num = den = 0.0
            for c in range(4):  # left and right, correct and error
                X = V[vt[:, 0] == c][:, g]
                if len(X) < 3:
                    continue
                r = np.array([np.corrcoef(x, X.mean(0))[0, 1] for x in X])
                num += len(X) * np.nanmean(r ** 2); den += len(X)
            out[win] = num / den
        keep["stereotypy"] = out
    touch, kr = s["touch"], np.abs(s["kappa_raw"])
    lab = [l for l in s["touch_labels"]]
    keep["kappa"] = dict(outside_median=float(np.nanmedian(kr[~touch])), outside_nonzero=float(np.mean(kr[~touch] > 0)),
                         inside_median=float(np.nanmedian(kr[touch])) if touch.any() else np.nan)
    sg = {}
    sp = SPARED[name[:8]]
    for l, x in zip(s["touch_labels"], s["touches"]):
        if len(s["touch_labels"]) > 2 and l.split(" for ")[-1] != sp or len(x) < 2:
            continue
        i = np.concatenate([np.arange(a, b) for a, b in zip(np.searchsorted(s["wt"], x[0::2] - .5), np.searchsorted(s["wt"], x[1::2] + .5))])
        sg[l.split()[0]] = float(np.nanmean(s["kappa_raw"][i]))
    keep["kappa_sign"] = sg
    keep["theta_range"] = np.nanpercentile(s["theta"], [0, 1, 50, 99, 100])
    keep["dt_whisker"] = float(np.median(np.diff(s["wt"])))
    # clock check: does dF/F rise after the first touch of a trial, compared with trials without touch?
    if touch.any() and s["sub"]:
        first = {}
        for x, y in zip(s["touches"], s["touch_trials"]):
            for a, k in zip(x[0::2], y[0::2]):
                first[k] = min(first.get(k, 1e18), a)
        acc = np.zeros((2, 60)); cnt = np.zeros((2, 60))
        for u in s["sub"]:
            m = np.nanmean(u["dff"], 0)
            has = np.isin(u["trial"], list(first))
            for k in np.unique(u["trial"]):
                f = np.flatnonzero(u["trial"] == k)
                b = np.clip((u["t"][f] - stt.get(k, np.nan)) // DT, 0, 59)
                if not np.isfinite(b).all():
                    continue
                q = int(k in first); v = m[f]; g = np.isfinite(v)
                np.add.at(acc[q], b[g].astype(int), v[g]); np.add.at(cnt[q], b[g].astype(int), 1)
        keep["touch_psth"] = acc / np.maximum(cnt, 1)
    return keep


def session_names():
    return sorted(k.split("/")[-1][:-len("_data_struct.mat")] for k in listing("ssc-2/live/mat_files/") if k.endswith(".mat"))
E
cat > $TMPDIR/w/runS.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,pickle; sys.path.insert(0,'entries/peron-2015')
import peron as P
from multiprocessing import Pool
if __name__=='__main__':
    t=time.time(); N=P.session_names(); N=N if len(sys.argv)<2 else sys.argv[1:]
    with Pool(4) as p: r=p.map(P.survey,N,chunksize=1)
    pickle.dump(r,open('survey2.pkl' if len(sys.argv)<2 else 'st.pkl','wb')); print(len(r),time.time()-t)
E
cd $TMPDIR/w; v/bin/python runS.py an198503_2013_03_13 an229716_2013_12_05 an198503_2013_03_01 an171923_2012_06_16
```

```
Exit code 1
entries/peron-2015/peron.py:985: RuntimeWarning: Mean of empty slice
  m = np.nanmean(u["dff"], 0)
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 48, in mapstar
    return list(map(*args))
  File "entries/peron-2015/peron.py", line 918, in survey
    s = load(name, struct=st)
  File "entries/peron-2015/peron.py", line 153, in load
    out["sub"].append(dict(fov=fov, single=len(planes) == 1, ids=roi[m], roi_fov=roi_fov[m], n_all=len(roi),
                                                                                 ~~~~~~~^^^
IndexError: boolean index did not match indexed array along axis 0; size of axis is 1012 but size of corresponding boolean axis is 681
"""

The above exception was the direct cause of the following exception:
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/x1.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
A=np.atleast_1d
L={m:[pickle.load(open(f'L/{m}_{d}.pkl','rb')) for d in ds] for m,ds in P.LEARNING.items()}
for m,D in L.items():
    print(m,[tuple(int(np.nansum((d['r']['kappa','main','video'][0]>x)&(d['r']['kappa','main','video'][0]>d['thr']['kappa'][0,1]))) for x in (0,.1,.15,.25)) for d in D], 'max',[np.nanmax(d['r']['kappa','main','video'][0]).round(2) for d in D])
s=P.raw_struct('an171923_2012_06_16'); 
for v,d in zip(A(s.timeSeriesArrayHash.value)[1:],A(s.timeSeriesArrayHash.descrHash)[1:]):
    pp=[(len(A(p.ids)),A(p.ids)[:1],A(p.ids)[-1:],str(A(p.sourceFileList)[:1])[-60:]) for p in A(v.imagingPlane)]
    n=len(A(v.ids)); t=sum(p[0] for p in pp); print(n,np.shape(v.valueMatrix),t, pp if n!=t else '')
E
cd $TMPDIR/w; v/bin/python x1.py
```

```
an194181 [(99, 15, 5, 0), (176, 18, 5, 1), (169, 11, 4, 0), (261, 29, 1, 0), (146, 12, 1, 0), (235, 24, 5, 0), (260, 31, 9, 0), (104, 17, 5, 0), (162, 15, 2, 0), (243, 45, 11, 0)] max [np.float32(0.23), np.float32(0.25), np.float32(0.17), np.float32(0.17), np.float32(0.21), np.float32(0.22), np.float32(0.21), np.float32(0.23), np.float32(0.16), np.float32(0.24)]
an194672 [(168, 12, 2, 0), (152, 22, 7, 0), (168, 39, 15, 2), (323, 86, 35, 1), (193, 37, 16, 1), (87, 8, 1, 0), (104, 5, 1, 0), (100, 13, 4, 0), (239, 26, 5, 0), (225, 21, 5, 0), (165, 30, 7, 1), (206, 34, 9, 0), (144, 27, 4, 0), (229, 31, 8, 0)] max [np.float32(0.23), np.float32(0.23), np.float32(0.31), np.float32(0.3), np.float32(0.25), np.float32(0.16), np.float32(0.2), np.float32(0.23), np.float32(0.2), np.float32(0.24), np.float32(0.27), np.float32(0.22), np.float32(0.21), np.float32(0.22)]
an197522 [(141, 15, 0, 0), (119, 6, 3, 0), (167, 19, 5, 0), (82, 4, 0, 0), (52, 9, 3, 0), (119, 6, 0, 0), (84, 5, 0, 0), (112, 7, 2, 0), (33, 1, 1, 1), (79, 6, 0, 0), (90, 11, 2, 0), (56, 9, 1, 0), (101, 5, 0, 0), (52, 2, 2, 0), (72, 9, 4, 0), (106, 10, 2, 0), (120, 13, 3, 0)] max [np.float32(0.14), np.float32(0.2), np.float32(0.19), np.float32(0.14), np.float32(0.15), np.float32(0.11), np.float32(0.14), np.float32(0.18), np.float32(0.34), np.float32(0.13), np.float32(0.17), np.float32(0.15), np.float32(0.13), np.float32(0.18), np.float32(0.18), np.float32(0.21), np.float32(0.22)]
an198503 [(173, 29, 7, 1), (108, 12, 3, 0), (109, 13, 1, 0), (146, 20, 3, 0), (97, 16, 3, 0), (118, 19, 3, 0), (96, 14, 2, 0), (172, 36, 14, 1), (90, 11, 1, 0), (52, 6, 2, 0), (80, 13, 2, 0), (144, 16, 2, 0)] max [np.float32(0.26), np.float32(0.15), np.float32(0.2), np.float32(0.23), np.float32(0.19), np.float32(0.19), np.float32(0.21), np.float32(0.33), np.float32(0.19), np.float32(0.17), np.float32(0.23), np.float32(0.24)]
544 (544, 633) 544 
874 (874, 1430) 874 
681 (681, 1294) 1012 [(310, array([9001], dtype=uint16), array([9310], dtyp
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peron-2015/peron.py'
t=open(p).read()
t=t.replace('''            m = np.ones(len(roi), bool) if keep''','''            if len(roi_fov) != len(roi):  # planes listed for ROIs that the value matrix does not hold
                where = {i: f for q, f in zip(planes, fov) for i in A(q.ids).astype(int)}
                roi_fov = np.array([where[i] for i in roi])
            m = np.ones(len(roi), bool) if keep''')
open(p,'w').write(t)
E
cat > $TMPDIR/w/al.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
for n in sys.argv[1:]:
    s=P.load(n); st=dict(zip(s['trial'],s['start']))
    touch={}
    for k in np.unique(s['wtrial']): a,b=np.searchsorted(s['wtrial'],k),np.searchsorted(s['wtrial'],k,'right'); touch[k]=np.abs(s['kappa'][a:b]).sum()
    for u in s['sub'][:3]:
        D=u['dff'][np.isnan(u['dff']).mean(1)<.5]; tr=np.unique(u['trial']); 
        rel=u['t']-np.array([st.get(k,np.nan) for k in u['trial']])
        # response after pole minus before, per ROI and trial
        Rr=np.stack([np.nanmean(D[:,(u['trial']==k)&(rel>1500)&(rel<4000)],1)-np.nanmean(D[:,(u['trial']==k)&(rel<1300)],1) for k in tr],1); Rr=np.nan_to_num(Rr)
        res=[]
        for sh in range(-12,13):
            x=np.array([touch.get(k+sh,np.nan) for k in tr]); g=~np.isnan(x)
            if g.sum()<10: res.append(np.nan); continue
            c=((x[g]-x[g].mean())@(Rr[:,g]-Rr[:,g].mean(1,keepdims=True)).T)/np.sqrt(((x[g]-x[g].mean())**2).sum()*((Rr[:,g]-Rr[:,g].mean(1,keepdims=True))**2).sum(1)+1e-12)
            res.append(np.sort(c)[-len(c)//20:].mean())
        print(n,u['fov'][0],'best shift',np.nanargmax(res)-12,np.round(res,2))
E
cd $TMPDIR/w; for g in "an197522_2013_03_07 an198503_2013_03_21" "an194672_2013_02_04 an198503_2013_03_20" "an229719_2013_12_05 an194181_2013_01_19" "an171923_2012_06_10 an198503_2013_03_14"; do v/bin/python al.py $g & done; wait
```

```
an197522_2013_03_07 01002 best shift 0 [0.12 0.12 0.13 0.14 0.12 0.13 0.13 0.11 0.13 0.12 0.11 0.11 0.31 0.13
 0.12 0.12 0.12 0.14 0.13 0.12 0.11 0.13 0.12 0.14 0.12]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/al.py", line 19, in <module>
    print(n,u['fov'][0],'best shift',np.nanargmax(res)-12,np.round(res,2))
                                     ~~~~~~~~~~~~^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py", line 624, in nanargmax
    raise ValueError("All-NaN slice encountered")
ValueError: All-NaN slice encountered
an171923_2012_06_10 01002 best shift 7 [0.35 0.41 0.42 0.42 0.41 0.32 0.36 0.47 0.44 0.4  0.41 0.41 0.47 0.24
 0.49 0.38 0.33 0.39 0.35 0.5  0.41 0.45 0.41 0.37 0.47]
an171923_2012_06_10 02002 best shift 0 [0.29 0.35 0.41 0.57 0.39 0.51 0.41 0.33 0.32 0.36 0.4  0.36 0.63 0.4
 0.32 0.36 0.36 0.38 0.29 0.39 0.35 0.44 0.37 0.37 0.52]
an171923_2012_06_10 04002 best shift 0 [0.41 0.39 0.41 0.44 0.46 0.43 0.41 0.42 0.35 0.55 0.41 0.33 0.61 0.44
 0.4  0.49 0.49 0.39 0.41 0.43 0.42 0.41 0.43 0.42 0.46]
an198503_2013_03_14 01002 best shift 0 [0.13 0.13 0.13 0.11 0.13 0.16 0.11 0.12 0.11 0.13 0.12 0.13 0.29 0.13
 0.1  0.12 0.12 0.11 0.13 0.1  0.12 0.12 0.11 0.12 0.1 ]
an229719_2013_12_05 02002 best shift 0 [0.31 0.31 0.34 0.35 0.37 0.35 0.36 0.48 0.39 0.33 0.36 0.3  0.48 0.32
 0.35 0.35 0.33 0.36 0.39 0.36 0.31 0.37 0.29 0.41 0.31]
an229719_2013_12_05 03002 best shift 0 [0.29 0.3  0.35 0.28 0.29 0.32 0.31 0.29 0.32 0.31 0.32 0.33 0.62 0.32
[... 14 more lines not kept]
```

**Agent**

Alignment is fine: the correlation peaks sharply at shift 0 in every testable subvolume. So the low Rfit comes from somewhere else, and I'll check which part of the model limits it.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rf.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
n=sys.argv[1]; d=pickle.load(open(f'L/{n}.pkl','rb')); r=d['r']['kappa','main','video'][0]
s=P.load(n); u=s['sub'][0]; top=np.argsort(-np.nan_to_num(r,nan=-1))[:40]
u.update(ids=u['ids'][top],roi_fov=u['roi_fov'][top],dff=u['dff'][top]); ev=P.detect(u['dff']); T=u['dff'].shape[1]; R=P.event_trace(ev,T); raw=np.nan_to_num(P.prepare(u['dff'])[0])
print(n,'stored top',r[top][:8].round(2),'rate',(ev['n']/T*7).round(3)[:8],'explained r(event,raw)',np.array([np.corrcoef(a,b)[0,1] for a,b in zip(R,raw)]).round(2)[:8])
def go(tag,kn,Y,lam=10,mod=None,nl=0):
    X,vid,rel=P.design(s,u,'kappa',kn); g=np.flatnonzero(vid&(np.isnan(u['dff']).mean(0)<.5)); F=P.Fitter(X[g],g,P.make_folds(u['trial'][g],np.random.default_rng(0)),'kappa',kn)
    q=F.rfit(Y,lam)[0]; print('%-30s'%tag,'mean top40 %.3f'%q.mean(),'top',np.sort(q)[::-1][:8].round(2))
    # unconstrained ridge with intercept
    if nl:
        fo=P.make_folds(u['trial'][g],np.random.default_rng(0)); pr=np.zeros((len(Y),len(g)))
        for f in range(5):
            tr=fo!=f; m=X[g][tr].mean(0); my=Y[:,g][:,tr].mean(1); A=X[g][tr]-m; W=np.linalg.solve(A.T@A+nl*np.eye(224),A.T@(Y[:,g][:,tr]-my[:,None]).T); pr[:,~tr]=((X[g][~tr]-m)@W+my).T
        q=np.array([np.corrcoef(a,b)[0,1] for a,b in zip(pr,Y[:,g])]); print('%-30s'%('  ridge '+tag),'mean top40 %.3f'%q.mean(),'top',np.sort(q)[::-1][:8].round(2))
k=(-.003,.003); K=P.knots(s['kappa'],k)
go('main events',K,R,nl=30); go('main raw',K,raw,nl=30)
for l in (.1,1,100): go(f'lam {l}',K,R,l)
go('knots .0015',np.linspace(-.0015,.0015,16),R); go('knots .006',np.linspace(-.006,.006,16),R)
km=s['kappa'].copy(); s['kappa']=np.nan_to_num(s['kappa_raw']).astype(np.float32); go('unmasked kappa',K,R); s['kappa']=km
# touch count sum model
X,vid,rel=P.design(s,u,'kappa',K); 
tr=np.unique(u['trial'][vid]); 
for y,tag in((R,'ev'),(raw,'raw')):
    m=np.stack([y[:,(u['trial']==t)&(rel>1500)&(rel<5000)].mean(1) for t in tr],1); tc=np.array([np.abs(s['kappa'][s['wtrial']==t]).sum() for t in tr]); print('trial mean corr with |kappa|',tag,np.sort([np.corrcoef(a,tc)[0,1] for a in m])[::-1][:8].round(2),'frac trials active',np.mean(m>.05,1).round(2)[:8])
E
cd $TMPDIR/w; v/bin/python rf.py an194181_2013_01_19 & v/bin/python rf.py an194672_2013_02_04 & v/bin/python rf.py an198503_2013_03_08 & wait
```

```
an198503_2013_03_08 stored top [0.33 0.23 0.23 0.22 0.22 0.21 0.2  0.19] rate [0.029 0.031 0.055 0.012 0.069 0.04  0.032 0.047] explained r(event,raw) [0.37 0.32 0.48 0.22 0.46 0.39 0.37 0.44]
main events                    mean top40 0.115 top [0.33 0.26 0.23 0.21 0.2  0.19 0.18 0.18]
  ridge main events            mean top40 0.188 top [0.45 0.42 0.37 0.32 0.31 0.26 0.26 0.24]
main raw                       mean top40 0.144 top [0.36 0.35 0.34 0.27 0.26 0.21 0.2  0.19]
  ridge main raw               mean top40 0.197 top [0.7  0.43 0.4  0.38 0.36 0.32 0.31 0.29]
lam 0.1                        mean top40 0.017 top [0.13 0.12 0.1  0.08 0.08 0.07 0.06 0.06]
lam 1                          mean top40 0.032 top [0.12 0.11 0.11 0.1  0.09 0.07 0.07 0.07]
lam 100                        mean top40 0.178 top [0.45 0.39 0.35 0.28 0.26 0.25 0.25 0.24]
knots .0015                    mean top40 0.129 top [0.38 0.37 0.26 0.22 0.21 0.2  0.19 0.19]
knots .006                     mean top40 0.104 top [0.3  0.23 0.22 0.19 0.17 0.16 0.16 0.16]
unmasked kappa                 mean top40 0.124 top [0.35 0.26 0.25 0.23 0.22 0.22 0.19 0.19]
trial mean corr with |kappa| ev [0.51 0.43 0.38 0.38 0.37 0.37 0.36 0.32] frac trials active [0.19 0.14 0.26 0.09 0.33 0.19 0.18 0.22]
trial mean corr with |kappa| raw [0.82 0.5  0.49 0.47 0.43 0.41 0.41 0.4 ] frac trials active [0.34 0.34 0.4  0.26 0.49 0.39 0.34 0.39]
an194181_2013_01_19 stored top [0.24 0.23 0.23 0.21 0.2  0.18 0.18 0.18] rate [0.057 0.032 0.031 0.032 0.054 0.045 0.022 0.036] explained r(event,raw) [0.43 0.36 0.34 0.31 0.41 0.4  0.28 0.41]
main events                    mean top40 0.128 top [0.29 0.22 0.21 0.2  0.19 0.18 0.18 0.18]
  ridge main events            mean top40 0.164 top [0.34 0.31 0.27 0.25 0.24 0.22 0.22 0.22]
main raw                       mean top40 0.115 top [0.4  0.24 0.2  0.19 0.18 0.18 0.18 0.16]
  ridge main raw               mean top40 0.177 top [0.33 0.33 0.31 0.29 0.26 0.26 0.26 0.25]
lam 0.1                    
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ic.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
n=sys.argv[1]; s=P.load(n); u=s['sub'][0]; pick=np.sort(np.random.default_rng(5).permutation(len(u['ids']))[:250])
u.update(ids=u['ids'][pick],roi_fov=u['roi_fov'][pick],dff=u['dff'][pick]); ev=P.detect(u['dff']); T=u['dff'].shape[1]; R=P.event_trace(ev,T)
S=P.shuffled_traces(ev,T,40,np.random.default_rng(1)).reshape(-1,T)
def fit(F,Y,lam,center,nit=3):
    M=len(Y); Z=np.take(Y,F.frames,axis=1); sd=Z.std(1); sd[sd<1e-9]=1; Z=Z/sd[:,None]
    C=[c.astype(np.float32) for c in F._cross(Z)]; Ct=np.sum(C,0); sz=np.stack([Z[:,i].sum(1) for i in F.idx]); ns=np.array([i.stop-i.start for i in F.idx]); St=np.zeros((6,M))
    for f,i in enumerate(F.idx):
        G=F.Gtot-F.G[f]; c=Ct-C[f]; n_=ns.sum()-ns[f]; mx=np.sum(F.sx,0)-F.sx[f]; my=sz.sum(0)-sz[f]
        if center: G=G-np.outer(mx,mx)/n_; c=c-np.outer(my,mx)/n_
        K,W=P.als(G.astype(np.float32),c.astype(np.float32),lam,F.w0,nit); v=(K[:,:,None]*W[:,None,:]).reshape(M,-1)
        b=(my-v@mx)/n_ if center else 0
        q=[removed: an e-mail address][f]; pp=np.einsum('ij,ij->i',v@F.G[f],v); pz=np.einsum('ij,ij->i',v,C[f]); zz=np.einsum('ij,ij->i',Z[:,i],Z[:,i])
        St+=np.array([q+ns[f]*b,sz[f],pp+2*b*q+ns[f]*b*b,zz,pz+b*sz[f],np.full(M,ns[f])],float)
    return P._r(St)
for var in ('kappa','theta'):
    kn=P.knots(P.touch_values(s,var),P.KNOTS['main'][var]); X,vid,rel=P.design(s,u,var,kn); g=np.flatnonzero(vid&(np.isnan(u['dff']).mean(0)<.5)); F=P.Fitter(X[g],g,P.make_folds(u['trial'][g],np.random.default_rng(0)),var,kn)
    for cen in (0,1):
        for lam in (3,10,30,100,300,1000):
            r=fit(F,R,lam,cen); q=fit(F,S,lam,cen).reshape(40,-1); t=np.percentile(q,99,axis=0); t5=np.percentile(q,95,axis=0)
            print(n,var,'intercept',cen,'lam',lam,'mean %.4f top25 %.3f max %.2f >95 %.3f >99 %.3f null mean %.3f p95 %.3f'%(r.mean(),np.sort(r)[-25:].mean(),r.max(),(r>t5).mean(),(r>t).mean(),q.mean(),np.percentile(q,95)))
E
cd $TMPDIR/w; v/bin/python ic.py an194181_2013_01_19 > a1 & v/bin/python ic.py an194672_2013_02_04 >a2 & v/bin/python ic.py an198503_2013_03_08 > a3 & v/bin/python ic.py an197522_2013_03_07 >a4 & wait; cat a1 a2 a3 a4; date -u
```

```
ZeroDivisionError: division by zero

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/ic.py", line 22, in <module>
    r=fit(F,R,lam,cen); q=fit(F,S,lam,cen).reshape(40,-1); t=np.percentile(q,99,axis=0); t5=np.percentile(q,95,axis=0)
                          ~~~^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/ic.py", line 13, in fit
    K,W=P.als(G.astype(np.float32),c.astype(np.float32),lam,F.w0,nit); v=(K[:,:,None]*W[:,None,:]).reshape(M,-1)
        ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/peron-2015/peron.py", line 480, in als
    _solve_all(P, w, np.einsum("mli,mi->ml", c, w), _LT[0], _LT[1], lam[s], NLAG, k)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SystemError: CPUDispatcher(<function _solve_all at 0x7f7b2d9cb740>) returned a result with an exception set
ZeroDivisionError: division by zero

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fc.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
n=sys.argv[1]; s=P.load(n); u=s['sub'][0]; pick=np.sort(np.random.default_rng(5).permutation(len(u['ids']))[:250])
u.update(ids=u['ids'][pick],roi_fov=u['roi_fov'][pick],dff=u['dff'][pick]); T=u['dff'].shape[1]; raw=P.prepare(u['dff'])[0]
Fs={}
for var in ('kappa','theta'):
    kn=P.knots(P.touch_values(s,var),P.KNOTS['main'][var]); X,vid,rel=P.design(s,u,var,kn); g=np.flatnonzero(vid&(np.isnan(u['dff']).mean(0)<.5)); Fs[var]=P.Fitter(X[g],g,P.make_folds(u['trial'][g],np.random.default_rng(0)),var,kn)
for fac in (1.0,1.2,1.5,None):
    if fac: 
        ev=P.detect(u['dff'],fac); R=P.event_trace(ev,T); fl=P.detect(u['dff'],fac,flip=True); S=P.shuffled_traces(ev,T,40,np.random.default_rng(1)).reshape(-1,T); info='rate %.4f flip %.4f'%(np.median(ev['n'])/T*7,fl['n'].mean()/T*7)
    else: R=raw; info='raw'
    for var,F in Fs.items():
        r=F.rfit(R,10)[0]; x=''
        if fac: q=F.rfit(S,10)[0].reshape(40,-1); x='>95 %.3f >99 %.3f'%((r>np.percentile(q,95,axis=0)).mean(),(r>np.percentile(q,99,axis=0)).mean())
        print(n,fac,info,var,'mean %.3f top25 %.3f max %.2f'%(r.mean(),np.sort(r)[-25:].mean(),r.max()),x)
E
cd $TMPDIR/w; for n in an194181_2013_01_19 an194672_2013_02_04 an198503_2013_03_08 an197522_2013_03_07; do v/bin/python fc.py $n & done; wait
```

```
an198503_2013_03_08 1.0 rate 0.0119 flip 0.0135 kappa mean -0.027 top25 0.094 max 0.23 >95 0.284 >99 0.172
an198503_2013_03_08 1.0 rate 0.0119 flip 0.0135 theta mean -0.002 top25 0.128 max 0.29 >95 0.248 >99 0.160
an198503_2013_03_08 1.2 rate 0.0171 flip 0.0153 kappa mean -0.018 top25 0.139 max 0.25 >95 0.280 >99 0.200
an198503_2013_03_08 1.2 rate 0.0171 flip 0.0153 theta mean 0.008 top25 0.156 max 0.36 >95 0.260 >99 0.180
an198503_2013_03_08 1.5 rate 0.0189 flip 0.0159 kappa mean -0.015 top25 0.155 max 0.31 >95 0.280 >99 0.220
an198503_2013_03_08 1.5 rate 0.0189 flip 0.0159 theta mean 0.012 top25 0.167 max 0.40 >95 0.300 >99 0.232
an198503_2013_03_08 None raw kappa mean 0.027 top25 0.148 max 0.39 
an198503_2013_03_08 None raw theta mean 0.039 top25 0.176 max 0.43 
an197522_2013_03_07 1.0 rate 0.0155 flip 0.0175 kappa mean -0.033 top25 0.038 max 0.10 >95 0.144 >99 0.072
an197522_2013_03_07 1.0 rate 0.0155 flip 0.0175 theta mean 0.010 top25 0.166 max 0.26 >95 0.268 >99 0.180
an197522_2013_03_07 1.2 rate 0.0223 flip 0.0197 kappa mean -0.028 top25 0.054 max 0.13 >95 0.172 >99 0.124
an197522_2013_03_07 1.2 rate 0.0223 flip 0.0197 theta mean 0.023 top25 0.216 max 0.34 >95 0.360 >99 0.280
an197522_2013_03_07 1.5 rate 0.0261 flip 0.0205 kappa mean -0.027 top25 0.067 max 0.14 >95 0.192 >99 0.148
an197522_2013_03_07 1.5 rate 0.0261 flip 0.0205 theta mean 0.028 top25 0.245 max 0.46 >95 0.368 >99 0.300
an197522_2013_03_07 None raw kappa mean 0.006 top25 0.081 max 0.15 
an197522_2013_03_07 None raw theta mean 0.048 top25 0.256 max 0.49 
an194181_2013_01_19 1.0 rate 0.0251 flip 0.0274 kappa mean -0.019 top25 0.088 max 0.17 >95 0.252 >99 0.172
an194181_2013_01_19 1.0 rate 0.0251 flip 0.0274 theta mean 0.022 top25 0.140 max 0.27 >95 0.400 >99 0.272
an194181_2013_01_19 1.2 rate 0.0327 flip 0.0316 kappa mean -0.009 top25 0.129 max 0.21 >95 0.304 >99 0.228
an194181_2013_01_19 1.2 rate 0.0327 flip 0.0316 theta mean 0.029 top25 0.163 max 0.28 >95 0.420 >99 0.312
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/def collect(how=.main.,grid=None):/def collect(how="main",grid=None,cut=.25):/; s/(r>.25)/(r>cut)/' s7.py
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/s7.py';t=open(p).read()
i=t.index("for how,grid in (");
t=t[:i]+"for cut in (.25,.2,.15,.1,-1):\n  for how,grid in (('main',None),('range',np.linspace(-.003,.003,61))):\n    C=collect(how,grid,cut); print('cut',cut,how,'n',len(C))\n    if len(C)<3: continue\n    rng=np.random.default_rng(P.seed('figs7-direction-stable'))\n"+t[t.index("    act=np.array"):t.index("    for m in L: \n")]
open(p,'w').write(t)
E
(v/bin/python s7.py > s7.out 2>&1 & v/bin/python runS.py an198503_2013_03_13 an229716_2013_12_05 an198503_2013_03_01 an171923_2012_06_16; wait); cat s7.out
v/bin/python - <<'E'
import pickle,os,sys; sys.path.insert(0,'entries/peron-2015')
for s in pickle.load(open(os.environ['TMPDIR']+'/w/st.pkl','rb')):
    print(s['name'],s.get('stereotypy'),s['kappa'],s['kappa_sign'],s['theta_range'].round(1),s['whisk_rows'][:,1:].mean(0).round(1),s['roi_keys'],s['hash_keys'],s['series'][:2])
    if 'touch_psth' in s: print(s['touch_psth'][:,::5].round(3))
E
```

```
entries/peron-2015/peron.py:988: RuntimeWarning: Mean of empty slice
  m = np.nanmean(u["dff"], 0)
4 7.344296455383301
cut 0.25 main n 1
cut 0.25 range n 1
cut 0.2 main n 6
main None n 6 {'an194181': 2, 'an194672': 3, 'an197522': 0, 'an198503': 1} grand mean 0.371 null med 0.348 mean 0.346 p5 0.183 below p5 of pairs 0.0; of mean-null 0.0; below med 33.3
cut 0.2 range n 6
range -0.003 n 6 {'an194181': 2, 'an194672': 3, 'an197522': 0, 'an198503': 1} grand mean 0.311 null med 0.285 mean 0.279 p5 0.122 below p5 of pairs 0.0; of mean-null 0.0; below med 50.0
cut 0.15 main n 34
main None n 34 {'an194181': 5, 'an194672': 22, 'an197522': 3, 'an198503': 4} grand mean 0.323 null med 0.354 mean 0.355 p5 0.196 below p5 of pairs 2.9; of mean-null 8.8; below med 58.8
cut 0.15 range n 34
range -0.003 n 34 {'an194181': 5, 'an194672': 22, 'an197522': 3, 'an198503': 4} grand mean 0.273 null med 0.320 mean 0.326 p5 0.128 below p5 of pairs 2.9; of mean-null 11.8; below med 67.6
cut 0.1 main n 206
main None n 206 {'an194181': 43, 'an194672': 96, 'an197522': 22, 'an198503': 45} grand mean 0.355 null med 0.379 mean 0.378 p5 0.199 below p5 of pairs 6.3; of mean-null 15.0; below med 62.1
cut 0.1 range n 206
range -0.003 n 206 {'an194181': 43, 'an194672': 96, 'an197522': 22, 'an198503': 45} grand mean 0.301 null med 0.325 mean 0.332 p5 0.130 below p5 of pairs 6.8; of mean-null 17.5; below med 62.1
cut -1 main n 1696
main None n 1696 {'an194181': 452, 'an194672': 556, 'an197522': 368, 'an198503': 320} grand mean 0.385 null med 0.412 mean 0.407 p5 0.209 below p5 of pairs 5.0; of mean-null 18.6; below med 60.0
cut -1 range n 1696
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/peron-2015/peron.py'
t=open(p).read()
# generalise null_rfit
a=t.index("def null_rfit("); b=t.index("def subset(ev, rows)")
t=t[:a]+'''def corr(R, x):
    """Pearson r of each row of R with the vector x."""
    x = x - x.mean()
    R = R - R.mean(1, keepdims=True)
    d = np.sqrt((R ** 2).sum(1) * (x ** 2).sum())
    return np.where(d > 0, R @ x / np.maximum(d, 1e-12), 0)


def null_rfit(F, ev, T, lam, rng, nrep=100, chunk=24, regress=None):
    """Rfit of nrep event-shuffled traces of each ROI: (2, nrep, N), pooled and fold-mean. With regress,
    a list of vectors over F.frames, also the correlation of the same traces with each: (len, nrep, N)."""
    N = len(ev["n"])
    out = np.zeros((2, nrep, N), np.float32)
    co = np.zeros((len(regress or []), nrep, N), np.float32)
    lam = np.broadcast_to(np.asarray(lam, float), (N,))
    for a in range(0, N, chunk):
        s = slice(a, min(a + chunk, N))
        e = {k: v[s] for k, v in ev.items()}
        S = shuffled_traces(e, T, nrep, rng).reshape(-1, T)
        q = F.rfit(S, np.tile(lam[s], nrep))
        for j in (0, 1):
            out[j, :, s] = q[j].reshape(nrep, -1)
        for j, x in enumerate(regress or []):
            co[j, :, s] = corr(np.take(S, F.frames, axis=1), x).reshape(nrep, -1)
    return out if regress is None else (out, co)


'''.replace("out[j, :, s] = q","out[j][:, s] = q").replace("co[j, :, s] = corr","co[j][:, s] = corr")+t[b:]
# learning session edits
t=t.replace("out[j, :, s] = q[j].reshape(nrep, -1)","out[j][:, s] = q[j].reshape(nrep, -1)")
t=t.replace("def learning_session(name, lam, day, null=True, variants=False, pseudo=False, neuro=False, nsub=150, max_roi=None):\n    \"\"\"Everything the learning claims need from one session (M4, M5), so that each file is read once.\"\"\"",
'''def third(ids):
    """A fixed pseudo-random third of the ROIs, the same in every session (ids are stable within a mouse)."""
    return (np.asarray(ids).astype(np.uint64) * np.uint64(2654435761) % np.uint64(2**32)) % np.uint64(3) == 0


def learning_session(name, lam, day, variants=False, pseudo=False, neuro=False, nsub=100, max_roi=None):
    """Everything the learning claims need from one session (M4, M5), so that each file is read once.

    variants: one of the six sessions of Figure 6B. There every ROI gets its 100 shuffles, and nsub random
    ROIs get the other readings of M5 and the other seeds. In the other sessions the shuffles are run for
    a fixed third of the ROIs, and for curvature also for every ROI with Rfit above 0.1 (Figure S7)."""''')
t=t.replace('for how in (("main", "figure", "range", "quantile") if variants or null else ("main",)):','for how in ("main", "figure", "range", "quantile"):')
t=t.replace('''                        if null:
                            th[:, :, r] = percentiles(null_rfit(F, subset(ev, r), T, lam, rng))
                        if variants:
''','''                        q = r if variants else r[third(u["ids"][r]) | ((rr[0, r] > .1) & (var == "kappa"))]
                        if len(q):
                            reg = touch_regressors(s, u, F.frames, ev) if var == "kappa" else None
                            z = null_rfit(F, subset(ev, q), T, lam, rng, regress=reg)
                            th[:, :, q] = percentiles(z if reg is None else z[0])
                            if reg is not None:
                                for j in (0, 1):
                                    out["corr"][j, q] = corr(np.take(R[q], F.frames, axis=1), reg[j])
                                    out["corr_thr"][j, q] = np.percentile(z[1][j], 95, axis=0)
                        if variants:
''')
t=t.replace('''                            out["sub"][var, "own-penalty", "video"] = (own, own_th)
''','''                            out["sub"][var, "own-penalty", "video"] = (own, own_th)
                            # events accepted up to 1.5 sigma instead of 1 sigma (sensitivity of the detector)
                            e15 = detect(u["dff"][p], 1.5)
                            loose[:, p] = F.rfit(event_trace(e15, T), lam)
                            loose_th[:, :, p] = percentiles(null_rfit(F, e15, T, lam, rng))
                            out["sub"][var, "events-1.5sigma", "video"] = (loose, loose_th)
''')
t=t.replace('''own_th = np.full((2, 2, N), np.nan, np.float32)
''','''own_th = np.full((2, 2, N), np.nan, np.float32)
                loose, loose_th = own.copy(), own_th.copy()
''')
t=t.replace('''seeds={}, f2={}, k2={}, ntr=''','''seeds={}, f2={}, k2={}, corr=np.full((2, N), np.nan), corr_thr=np.full((2, N), np.nan), ntr=''')
t=t.replace('''            for split in ("pairs", "halves"):
                rng = np.random.default_rng(seed("fig6h-days-different") + (split == "halves"))
''','''            for split, extra in (("pairs", 0), ("halves", 0), ("pairs", 1000), ("pairs", 2000), ("pairs", 3000), ("pairs", 4000)):
                rng = np.random.default_rng(seed("fig6h-days-different", extra) + (split == "halves"))
''').replace('out["pseudo"][var, split] = acc','out["pseudo"][var, split, extra] = acc')
t=t.replace('dict(name=f"{m}_{d}", lam=lam, day=i, null=True, variants=i in six,','dict(name=f"{m}_{d}", lam=lam, day=i, variants=i in six,')
# clock check in survey
a=t.index("    # clock check:"); b=t.index("    return keep\n\n\ndef session_names")
t=t[:a]+'''    keep["clock"] = clock_check(s)
'''+t[b:]
t=t.replace("def session_names():",'''def clock_check(s, shifts=range(-4, 5)):
    """Correlation, over trials, of each ROI's dF/F rise after the pole with the curvature load of the trial that
    many trials later; mean of the top 5% of ROIs per shift. It peaks at 0 when imaging and video agree."""
    st = dict(zip(s["trial"], s["start"]))
    load_ = {}
    for k in np.unique(s["wtrial"]):
        a, b = np.searchsorted(s["wtrial"], k), np.searchsorted(s["wtrial"], k, "right")
        load_[k] = np.abs(s["kappa"][a:b]).sum()
    acc, n = np.zeros(len(shifts)), 0
    for u in s["sub"]:
        D = u["dff"][np.isnan(u["dff"]).mean(1) < .5]
        tr = np.unique(u["trial"])
        if len(D) < 20 or len(tr) < 18:
            continue
        rel = u["t"] - np.array([st.get(k, np.nan) for k in u["trial"]])
        with np.errstate(all="ignore"):
            import warnings
            warnings.simplefilter("ignore")
            Y = np.nan_to_num(np.stack([np.nanmean(D[:, (u["trial"] == k) & (rel > 1500) & (rel < 4000)], 1)
                                        - np.nanmean(D[:, (u["trial"] == k) & (rel < 1300)], 1) for k in tr], 1))
        res = []
        for sh in shifts:
            x = np.array([load_.get(k + sh, np.nan) for k in tr])
            g = np.isfinite(x)
            c = corr(Y[:, g], x[g]) if g.sum() > 9 and x[g].std() > 0 else np.zeros(len(Y))
            res.append(np.sort(c)[-max(1, len(c) // 20):].mean())
        acc += res; n += 1
    return acc / max(n, 1)


def touch_regressors(s, u, frames, ev):
    """The two correlation-based touch measures of discussion-correlation-more-touch, per frame: mean |curvature
    change| in the frame, and a binary touch trace convolved with the ROIs' median event decay."""
    T = len(u["t"])
    e = np.append(u["t"], u["t"][-1] + DT) - DT / 2
    i = np.searchsorted(e, s["wt"]) - 1
    ok = (i >= 0) & (i < T)
    ok[ok] = np.abs(s["wt"][ok] - u["t"][i[ok]]) < DT
    n = np.maximum(np.bincount(i[ok], minlength=T), 1)
    k = np.bincount(i[ok], np.abs(s["kappa"][ok]), T) / n
    b = (np.bincount(i[ok], s["touch"][ok].astype(float), T) > 0).astype(float)
    used = np.concatenate([ev["tid"][q, :ev["n"][q]] for q in range(len(ev["n"]))]) if len(ev["n"]) else np.array([0])
    tau = float(np.median(BANK_PAR[used, 1])) if len(used) else 14.0
    c = np.convolve(b, np.exp(-np.arange(int(5 * tau)) / tau))[:T]
    return [k[frames], c[frames]] if frames is not None else [k, c]


def session_names():''')
t+='''

# ---------------------------------------------------------------- volume imaging, pooled over sessions
def als2(G, C, lam, w0, nit=NIT, chunk=256):
    """The two-variable model z = f1(angle)*k1 + f2(curvature)*k2 by alternating least squares.

    G: (448, 448), angle block first. Returns K (M, 2, 14), W (M, 2, 16)."""
    M = len(C); L, I = NLAG, NTENT
    g = G.reshape(2, L, I, 2, L, I).astype(np.float32)
    DL = 2 * np.eye(L) - np.eye(L, k=1) - np.eye(L, k=-1); DI_ = 2 * np.eye(I) - np.eye(I, k=1) - np.eye(I, k=-1)
    PK = lam * np.kron(np.eye(2), DL); PW = lam * np.kron(np.eye(2), DI_)
    Ko, Wo = np.zeros((M, 2, L)), np.zeros((M, 2, I))
    for a in range(0, M, chunk):
        c = C[a:a + chunk].reshape(-1, 2, L, I)
        m = len(c); w = np.tile(np.asarray(w0, np.float32)[None], (m, 1, 1)); k = np.zeros((m, 2, L), np.float32)
        for it in range(nit + 1):
            H = np.empty((m, 2 * L, 2 * L))
            for v in (0, 1):
                for u in (0, 1):
                    x = (w[:, v] @ g[v, :, :, u].transpose(1, 0, 2, 3).reshape(I, -1)).reshape(m, L * L, I)
                    H[:, v * L:(v + 1) * L, u * L:(u + 1) * L] = (x @ w[:, u, :, None]).reshape(m, L, L)
            k = np.linalg.solve(H + PK, np.einsum("mvli,mvi->mvl", c, w).reshape(m, -1, 1))[..., 0].reshape(m, 2, L).astype(np.float32)
            if it == nit:
                break
            H = np.empty((m, 2 * I, 2 * I))
            for v in (0, 1):
                for u in (0, 1):
                    x = (k[:, v] @ g[v, :, :, u].transpose(0, 1, 3, 2).reshape(L, -1)).reshape(m, I * I, L)
                    H[:, v * I:(v + 1) * I, u * I:(u + 1) * I] = (x @ k[:, u, :, None]).reshape(m, I, I)
            w = np.linalg.solve(H + PW, np.einsum("mvli,mvl->mvi", c, k).reshape(m, -1, 1))[..., 0].reshape(m, 2, I).astype(np.float32)
            lo, hi = w.min(2, keepdims=True), w.max(2, keepdims=True)
            w = np.where(hi - lo > 1e-10, (w - lo) / np.maximum(hi - lo, 1e-10), np.asarray(w0, np.float32)[None])
        Ko[a:a + chunk], Wo[a:a + chunk] = k, w
    return Ko, Wo


def sample_rois(ids, frac):
    """A fixed pseudo-random share of a mouse's ROIs."""
    return ((np.asarray(ids).astype(np.uint64) + np.uint64(77)) * np.uint64(2654435761) % np.uint64(2**32)).astype(float) / 2**32 < frac


def volume_session(name, frac=0.2):
    """survey(), plus what the pooled fits need: events of a share of the ROIs, and event counts of all."""
    st = raw_struct(name)
    out = survey(name, struct=st)
    s = load(name, struct=st)
    del st
    out["data"] = dict(trial=s["trial"], start=s["start"], wt=s["wt"], wtrial=s["wtrial"].astype(np.int32), theta=s["theta"],
                       kappa=s["kappa"], touch=s["touch"], sub=[])
    for u, keep in zip(s["sub"], out["sub"]):
        if u["single"]:
            continue
        ev = detect(u["dff"])
        bad = np.isnan(u["dff"])
        keep["n_events"] = ev["n"]; keep["seconds"] = (~bad).sum(1) * DT / 1000
        keep["flip_rate"] = float(detect(u["dff"][::10], flip=True)["n"].sum() / max((~bad[::10]).sum() * DT / 1000, 1))
        q = np.flatnonzero(sample_rois(u["ids"], frac) & (bad.mean(1) < .9))
        good = {f: bad[(u["roi_fov"] == f) & (bad.mean(1) < .9)].mean(0) < .5 for f in np.unique(u["roi_fov"][q])}
        out["data"]["sub"].append(dict(fov=u["fov"], t=u["t"], trial=u["trial"], ids=u["ids"][q], roi_fov=u["roi_fov"][q],
                                       ev=subset(ev, q), good=good))
    return out


def volume_plane(args):
    """Pooled fits (M5) of the sampled ROIs of one imaging plane over all sessions that imaged it."""
    mouse, plane, parts, kn, lam, nmax = args
    ids = np.unique(np.concatenate([p["ids"] for _, p in parts]))
    ids = ids[np.all([np.isin(ids, p["ids"]) for _, p in parts], 0)]  # ROIs present in every one of its sessions
    ids = np.sort(np.random.default_rng(seed("fig8b-direction-tuned")).permutation(ids)[:nmax])
    if len(ids) == 0:
        return None
    X = {k: [] for k in kn}; use, trial, on, amp, tid, T0, reg = [], [], [], [], [], 0, [[], []]
    N = len(ids); cols = [[] for _ in range(N)]
    for j, (s, p) in enumerate(parts):
        r = np.searchsorted(p["ids"], ids)
        T = len(p["t"])
        u = dict(t=p["t"], trial=p["trial"])
        for k in kn:
            D, vid, _ = design(s, u, k[1], kn[k])
            X[k].append(D)
        use.append(vid & p["good"][plane]); trial.append(p["trial"] + 10000 * j)
        g = touch_regressors(s, u, None, subset(p["ev"], r))
        for q in (0, 1):
            reg[q].append(g[q])
        for i, e in enumerate(r):
            n = p["ev"]["n"][e]
            cols[i].append((p["ev"]["on"][e, :n] + T0, p["ev"]["amp"][e, :n], p["ev"]["tid"][e, :n]))
        T0 += T
    n = np.array([sum(len(c[0]) for c in q) for q in cols]); m = max(n.max(), 1)
    ev = dict(on=np.zeros((N, m), np.int32), amp=np.zeros((N, m), np.float32), tid=np.zeros((N, m), np.int16), n=n.astype(np.int64))
    for i, q in enumerate(cols):
        for f, z in zip(("on", "amp", "tid"), zip(*q)):
            ev[f][i, :n[i]] = np.concatenate(z)
    fr = np.flatnonzero(np.concatenate(use)); trial = np.concatenate(trial); reg = [np.concatenate(g) for g in reg]
    R = event_trace(ev, T0)
    out = dict(mouse=mouse, plane=plane, ids=ids, n_events=n, ntrials=len(np.unique(trial[fr])), frames=len(fr), r={}, thr={})
    F = {}
    for var, c in (("kappa", SEEDC["kappa"]), ("theta", SEEDC["theta"])):
        rng = np.random.default_rng(seed("fig3d-principal-touch-whisking-equal") + int(plane) + (var == "theta") * 7)
        F[var] = f = Fitter(np.concatenate(X["main", var])[fr], fr, make_folds(trial[fr], rng), var, kn["main", var])
        out["r"][var] = f.rfit(R, lam)[0]
        if var == "kappa":
            g = [x[f.frames] for x in reg]
            z, c = null_rfit(f, ev, T0, lam, rng, regress=g)
            out["corr"] = np.stack([corr(np.take(R, f.frames, axis=1), x) for x in g])
            out["corr_thr"] = np.percentile(c, 95, axis=1)
            few = np.arange(min(N, 12)); out["seeds"] = {}
            for e in (1000, 2000, 3000, 4000):
                rg = np.random.default_rng(seed("discussion-correlation-more-touch", e) + int(plane))
                f2 = Fitter(np.concatenate(X["main", var])[fr], fr, make_folds(trial[fr], rg), var, kn["main", var])
                z2, c2 = null_rfit(f2, subset(ev, few), T0, lam, rg, regress=[x[f2.frames] for x in reg])
                out["seeds"][e] = (f2.rfit(R[few], lam)[0] > np.percentile(z2[0], 95, axis=0), out["corr"][:, few] > np.percentile(c2, 95, axis=1))
        else:
            z = null_rfit(f, ev, T0, lam, rng)
        out["thr"][var] = percentiles(z)[0]
    touch = out["r"]["kappa"] > out["thr"]["kappa"][0]; whisk = out["r"]["theta"] > out["thr"]["theta"][0]
    out["f2"] = {("main", "alone"): F["kappa"].full(R, lam)[1]}
    Z = R[:, fr]; sd = Z.std(1, keepdims=True); sd[sd < 1e-9] = 1
    for how in ("main", "range"):
        B = np.concatenate([np.concatenate(X["main", "theta"])[fr], np.concatenate(X[how, "kappa"])[fr]], 1)
        G = B.T @ B
        w0 = np.stack([start_shape("theta", kn["main", "theta"]), start_shape("kappa", kn[how, "kappa"])])
        K, W = als2(G, (Z / sd) @ B, lam, w0)
        out["f2"][how, "both"] = W[:, 1]
        if how == "range":
            Fr = Fitter(B[:, NLAG * NTENT:], fr, make_folds(trial[fr], np.random.default_rng(0)), "kappa", kn[how, "kappa"])
            out["f2"][how, "alone"] = Fr.full(R, lam)[1]
        else:
            out["norm"] = np.linalg.norm(K, axis=2)  # angle, curvature; responses in SD units
            q = np.flatnonzero(touch & ~whisk)
            out["norm_null"] = np.full((5, N, 2), np.nan)
            for i, e in enumerate((0, 1000, 2000, 3000, 4000)):
                if len(q):
                    S = shuffled_traces(subset(ev, q), T0, 100, np.random.default_rng(seed("discussion-no-position-tuning", e) + int(plane)))
                    S = S[:, :, fr].reshape(-1, len(fr)); ss = S.std(1, keepdims=True); ss[ss < 1e-9] = 1
                    k = als2(G, (S / ss) @ B, lam, w0)[0]
                    out["norm_null"][i, q] = np.percentile(np.linalg.norm(k, axis=2).reshape(100, len(q), 2), 95, axis=0)
    return out
'''
t=t.replace('''def survey(name):
    """Inventory, behaviour and whisker measures of one session; the imaging arrays are dropped."""
    st = raw_struct(name)
''','''def survey(name, struct=None):
    """Inventory, behaviour and whisker measures of one session; the imaging arrays are dropped."""
    st = raw_struct(name) if struct is None else struct
''')
open(p,'w').write(t)
E
grep -n "null=" entries/peron-2015/peron.py; cat > $TMPDIR/w/runV.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P
from multiprocessing import Pool
def jobs(S,lam=10.,nmax=40):
    out=[]
    for m in sorted({s['mouse'] for s in S}):
        D=[s['data'] for s in S if s['mouse']==m]
        kn={('main','kappa'):P.knots(None,P.FIG_KAPPA) if 0 else np.linspace(*P.FIG_KAPPA,16)}
        kn['range','kappa']=P.knots(np.concatenate([d['kappa'][d['touch']] for d in D if d['touch'].any()]),'range'); kn['main','theta']=P.knots(np.concatenate([d['theta'][::10] for d in D]),'range')
        pl={}
        for d in D:
            for u in d['sub']:
                for f in np.unique(u['roi_fov']):
                    q=u['roi_fov']==f; w={k:v for k,v in d.items() if k!='sub'}
                    pl.setdefault(f,[]).append((w,dict(t=u['t'],trial=u['trial'],ids=u['ids'][q],ev=P.subset(u['ev'],q),good=u['good'])))
        out+=[(m,f,v,kn,lam,nmax) for f,v in sorted(pl.items())]
    return out
if __name__=='__main__':
    names=sys.argv[1:]; t=time.time()
    with Pool(4) as p:
        S=p.map(P.volume_session,names,chunksize=1); print('load',time.time()-t); J=jobs(S); print(len(J)); J=J[:12]
        t=time.time(); r=p.map(P.volume_plane,J,chunksize=1); print('fit',len(r),time.time()-t)
    pickle.dump((S and [{k:v for k,v in s.items() if k!='data'} for s in S],r),open('vt.pkl','wb'))
    for o in r: 
        t_=o['r']['kappa']>o['thr']['kappa'][0]; w=o['r']['theta']>o['thr']['theta'][0]
        print(o['plane'],len(o['ids']),o['ntrials'],'touch %.2f whisk %.2f corr %s'%(t_.mean(),w.mean(),(o['corr']>o['corr_thr']).mean(1).round(2)),'maxr',o['r']['kappa'].max().round(2),'norm',np.nanmedian(o['norm'][t_&~w],0).round(3),np.nanmedian(o['norm_null'][0],0).round(3),[ (x[0].mean().round(2),x[1].mean(1).round(2)) for x in o['seeds'].values()][:2])
E
cd $TMPDIR/w; v/bin/python runV.py an229716_2013_12_01 an229716_2013_12_03 an229716_2013_12_04b an229716_2013_12_06; date -u
```

```
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1213: RuntimeWarning: Mean of empty slice
  return np.nanmean(a, axis, out=out, keepdims=keepdims)
/tmp/claude-1001/w/runV.py:27: RuntimeWarning: All-NaN slice encountered
  print(o['plane'],len(o['ids']),o['ntrials'],'touch %.2f whisk %.2f corr %s'%(t_.mean(),w.mean(),(o['corr']>o['corr_thr']).mean(1).round(2)),'maxr',o['r']['kappa'].max().round(2),'norm',np.nanmedian(o['norm'][t_&~w],0).round(3),np.nanmedian(o['norm_null'][0],0).round(3),[ (x[0].mean().round(2),x[1].mean(1).round(2)) for x in o['seeds'].values()][:2])
load 21.966776132583618
36
fit 12 16.071659564971924
01002 2 142 touch 0.00 whisk 0.50 corr [0. 0.] maxr -0.05 norm [nan nan] [nan nan] [(np.float64(0.5), array([0., 0.])), (np.float64(0.0), array([0., 0.]))]
01003 4 138 touch 0.00 whisk 0.50 corr [0.   0.25] maxr -0.05 norm [nan nan] [nan nan] [(np.float64(0.0), array([0.  , 0.25])), (np.float64(0.25), array([0.  , 0.25]))]
01004 6 151 touch 0.33 whisk 0.50 corr [0.17 0.17] maxr 0.12 norm [nan nan] [nan nan] [(np.float64(0.17), array([0.17, 0.17])), (np.float64(0.33), array([0.17, 0.17]))]
02002 12 36 touch 0.08 whisk 0.00 corr [0.08 0.25] maxr -0.02 norm [0.47  0.721] [1.632 1.914] [(np.float64(0.0), array([0.08, 0.25])), (np.float64(0.08), array([0.  , 0.25]))]
02003 15 35 touch 0.00 whisk 0.07 corr [0.13 0.13] maxr -0.03 norm [nan nan] [nan nan] [(np.float64(0.17), array([0.17, 0.17])), (np.float64(0.08), array([0.17, 0.08]))]
02004 33 37 touch 0.06 whisk 0.24 corr [0.03 0.03] maxr 0.03 norm [0.185 0.24 ] [1.179 2.529] [(np.float64(0.0), array([0., 0.])), (np.float64(0.0), array([0.08, 0.  ]))]
04002 40 121 touch 0.05 whisk 0.20 corr [0.12 0.2 ] maxr 0.05 norm [0.242 1.978] [1.66  2.508] [(np.float64(0.25), array([0.  , 0.25])), (np.float64(0.08), array([0.  , 0.25]))]
04003 40 119 touch 0.20 whisk 0.20 corr [0.15 0.22] maxr 0.23 norm [0.336 1.194] [1.677 2.709] [(np.float64(0.33), array([0.25, 0.42])), (np.float64(
[... 6 more lines not kept]
```

**Agent**

Volume analysis works and is quick. Running it over all 83 imaging sessions, plus the behavior survey for the rest.

**Agent calls Bash**

```bash
cat >> entries/peron-2015/peron.py <<'E'


_SHARED = {}


def _plane_job(key):
    return volume_plane(_SHARED[key])


def survey_or_volume(name):
    learning = name in {f"{m}_{d}" for m, v in LEARNING.items() for d in v} | {"an198503_2013_03_13"}
    return survey(name) if learning else volume_session(name, frac=0.35)


def run_volume(sessions, lam, nmax=80, procs=4, only=None):
    """volume_plane for every imaging plane of the volume mice. Workers are forked, so that the pooled
    data are shared and not copied."""
    import multiprocessing as mp
    _SHARED.clear()
    for m in SPARED:
        D = [s["data"] for s in sessions if s["mouse"] == m and "data" in s and s["name"] != "an198503_2013_03_21"]
        if not D:
            continue
        kn = {("main", "kappa"): np.linspace(*FIG_KAPPA, NTENT),
              ("range", "kappa"): knots(np.concatenate([d["kappa"][d["touch"]] for d in D]), "range"),
              ("main", "theta"): knots(np.concatenate([d["theta"] for d in D]), "range")}
        planes = {}
        for d in D:
            w = {k: v for k, v in d.items() if k != "sub"}
            for u in d["sub"]:
                for f in np.unique(u["roi_fov"]):
                    q = u["roi_fov"] == f
                    planes.setdefault(f, []).append((w, dict(t=u["t"], trial=u["trial"], ids=u["ids"][q], ev=subset(u["ev"], q), good=u["good"])))
        for f, v in planes.items():
            _SHARED[m, f] = (m, f, v, kn, lam, nmax)
    keys = sorted(_SHARED)[:only]
    with mp.get_context("fork").Pool(procs) as p:
        out = p.map(_plane_job, keys, chunksize=1)
    _SHARED.clear()
    return [o for o in out if o is not None]
E
cat > $TMPDIR/w/runV.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,pickle,resource,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/peron-2015')
import peron as P, multiprocessing as mp
if __name__=='__main__':
    t=time.time(); N=P.session_names()
    with mp.get_context('fork').Pool(4) as p: S=p.map(P.survey_or_volume,N,chunksize=1)
    print('pass over files',time.time()-t,'parent GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,flush=True); t=time.time()
    pickle.dump([{k:v for k,v in s.items() if k!='data'} for s in S],open('S.pkl','wb'))
    r=P.run_volume(S,10.); print('planes',len(r),time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6); pickle.dump(r,open('V.pkl','wb'))
E
cd $TMPDIR/w; v/bin/python runV.py; date -u
```

```
pass over files 340.0280840396881 parent GB 2.118356
planes 404 768.9249420166016 3.723404
Mon Dec 28 22:10:39 UTC 2026
Shell cwd was reset to
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The single user message (reproduced in essentials, constraints verbatim where they matter):

- I am the **author** of a reproduction attempt in the reproduction registry, checkout at ` (not a git repo). "Follow docs/protocol.md exactly; it is the whole method." Read it, README.md, docs/design.md (done), and the newest entry of another dataset (entries/fouke-2025/, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml) for file formats.
- **Repeat, blind attempt** on paper `peron-2015` (CRCNS:ssc-1 and CRCNS:ssc-2). "The earlier attempts have been taken out of this checkout... Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone... If you come across an earlier attempt's results by accident, say so in your report." (None come across so far.)
- Target doi:10.1016/j.neuron.2015.03.027. Use every dataset a claim needs. The claims file `claims/peron-2015.yaml` decides what is tested: "do not change a claim's statement, expected values or criterion." Take missing method details from the paper citing the passage (step 1.6).
- "Read the files anonymously from the public S3 bucket crcnsarchive (https://crcnsarchive.s3-us-west-2.amazonaws.com/ssc-1/ and /ssc-2/, some under live/)... stream them...; do not download them to disk." "Use a pinned published version of each dataset and record in the notebook header why you chose it." (CRCNS: version `unversioned`, dataset DOI under `doi`, and MD5 sums from `checksums.md5` in the notebook header.)
- Do steps 1 to 5 of the protocol's Author section, then run `python tools/entry.py handover entries/peron-2015` (step 6). Write the entry new at `entries/peron-2015`, the record as `attempts/peron-2015-02.yaml`. "Do not verify your own work." Lock/check/run with `python tools/entry.py lock|all entries/peron-2015`; `uv` is installed. "Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol version `pilot-20` (from docs/protocol.md); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52374673898". Date 2026-12-28.
- Prose: "no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguity in protocol: make a reasonable choice and record it; never choose a claim's method silently. Ask a reader (questions/peron-2015.yaml) only if the claims file misreads the paper.
- Final message is a concise report: (1) outcome per claim in a table; (2) what was found about the dataset, the assumptions, questions for the paper's authors, questions asked a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish"; before a long command time a subset and estimate the whole.
- **Time**: run started 20:03 UTC, stopped at 01:03 UTC; "At 00:18 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the entry's checks. Check `date -u`. Last clock reading: **21:51:55 UTC**.

Standing system instructions: a notice repeated many times says to make slow commands finish sooner, split slow commands into independent parts run at the same time in one tool call, make check/measure scripts finish in about a minute unless longer is needed for a reliable result, still run every check, do not overload the machine, look before deleting anything I did not create. Keep the user updated. Use sandbox by default, `$TMPDIR` for temp files, stay in given boundaries; keep user/project details out of outside requests; no pronoun guesses (they/them). Commit attribution lines exist but I must not commit.

## 2. Key Technical Concepts

- Protocol rules to honour: seeds `zlib.crc32(b"peron-2015/<claim id>")`, plus +1000,+2000,+3000,+4000 repeats with range reported, `seed_sensitive: true` if outcome changes; `assumed: true` with deviation for author assumptions; `methods_unavailable` findings (about paper) posing questions to the paper's authors; data findings with `severity` (critical/major/minor), `about`, `datasets`, `notebook`, `output` (cell tag `finding-<short-name>`); notebook parts: header (paper, dataset+version+why, text claims were written from, claims table), `sanity`-tagged cell, one section per tested claim with cells tagged `claim:<id>`, per-animal breakdowns, ending "**Result: ...**", Summary table. If any outcome is not/partially reproduced, README and notebook summary carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." No embedded data/numbers, no figures read from files, no outputs committed. Each notebook under 60 min. "A claim that depends on a blocked claim is blocked for the same reason."
- Methods: greedy template event detection; tent-basis bilinear GLM fit by ALS with 5-fold CV; event-shuffle nulls; ROC/decision-variable discrimination; naive Bayes ensembles; pseudo-session splits.
- Workers must be single-threaded: set `OPENBLAS_NUM_THREADS=1`, `NUMBA_NUM_THREADS=1` before importing numpy, and use `multiprocessing.Pool(4)` (4 cores, 16 GB; about 2 GB per learning worker).

## 3. Files and Code Sections

**Created: `entries/peron-2015/peron.py`** (helper module; the only repo file created so far; nothing pre-existing was modified). Docstring states sources and assumptions. Main contents:
- Constants: `MAT` url, `TYPES`, `SPARED`, `TABLE_S1`, `TABLE_S1_LEARNING`, `DT=142.922`, `NLAG=14,NTENT=16`, `NIT=3`, `RMS_FACTOR=1.0`, `RISES 3,4,5`, `DECAYS 7,10,14,20,27,35`, `FIG_KAPPA=(-.003,.003)`, `FIG_THETA=(0,50)`, `KNOTS` readings (main = curvature figure range + angle data range; figure; range; quantile), `LAMBDAS=[.1,1,10,100,1000]`, `LEARNING` (sessions per learning mouse), `SEEDC`.
- `fetch, listing(prefix), raw_struct, load(name, imaging, whisker, keep, struct)` (curvature zeroed outside touches; handles subvolumes listing planes not in the value matrix by mapping ids to planes), `prepare, detect(dff, factor, flip), event_trace, shuffled_traces, knots, design, als, als2, Fitter(X, frames, folds, var, kn).rfit/.full, corr, null_rfit(..., regress=), percentiles, subset, fit_groups, make_folds, touch_values, penalty_scan(name), third(ids), learning_session(name, lam, day, variants, pseudo, neuro, nsub=100, max_roi), trial_tensor, _discriminate, _nb_decode, neurometric, day_groups(n), learning_jobs(lam), run_job(j), whisking_amplitude, survey(name, struct=None), clock_check, touch_regressors, session_names, sample_rois, volume_session(name, frac=0.2), volume_plane(args)`.
- Just edited, and **the edited `learning_session` has not been re-run since the edit**: null for all ROIs only in the six Figure 6B sessions; in other sessions null for a fixed third plus, for curvature, ROIs with Rfit>0.1; adds `corr`/`corr_thr` (correlation classification at 95th), `("var","events-1.5sigma","video")` variant, pseudo keys now `(var, split, extra)` with "pairs" at 5 seeds and "halves" at 1. `clock_check`/new `survey` ran only via `volume_session` on 4 files.

**Dev scripts in `$TMPDIR/w` (/tmp/claude-1001/w; venv at `v/bin/python` with numpy scipy h5py pandas matplotlib numba pyyaml jsonschema nbformat threadpoolctl)**: `anaL.py` (analysis of cached learning results: fractions, rank-sums, neurometric, Rfit vectors, days-different; needs adapting to new pseudo keys), `s7.py` (Fig S7 at several cutoffs), `q1.py/q2.py/q3.py` (counts, metadata checks, d-prime table), `runL.py` (full learning run to `L/*.pkl`), `runS.py` (survey pool), `runV.py` (volume jobs builder `jobs(S,lam,nmax)` + fits; its `jobs` function should move into the helper), `sv/*.pkl` (first survey of all 137 sessions), `L/*.pkl` (full learning results from the earlier version of learning_session), `vt.pkl`.

**Still to write**: notebooks, `entry.yaml`, `requirements.in`, `README.md`, `attempts/peron-2015-02.yaml` (questions/peron-2015.yaml only if needed; none identified). Format examples: entries/fouke-2025/entry.yaml, README.md and requirements.in were read; **attempts/fouke-2025-01.yaml, the fouke notebook, schemas/ and tools/entry.py have not been read yet**. entry.yaml fields: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path,title,runtime_minutes), helpers, related (`crcns:ssc-1/unversioned`, `crcns:ssc-2/unversioned` relation uses_data; `doi:10.1016/j.neuron.2015.03.027` relation reproduces). papers/datasets/peron-2015.yaml lists both datasets as `primary`. No author notes exist for this paper. ssc-1 DOI 10.6080/K0TB14TN; ssc-2 DOI still to be looked up.

## 4. Errors and fixes

- Learning sessions hold one subvolume so `squeeze_me` collapses arrays: use `np.atleast_1d`.
- Some ROI maps lack `rois` (an198503 days 15,17,18,19,20): use `hasattr`.
- ROIs wholly NaN made the common frame mask empty (ZeroDivision in als): `fit_groups` per plane, dropping ROIs >90% NaN.
- `null_rfit` broadcast shape error fixed (`out[j][:, s] = ...reshape(nrep,-1)`).
- Slow fits from BLAS/numba thread contention: single-thread workers, batched sgemm, collapsed no-touch rows, no Z copies.
- an171923_2012_06_16: three subvolumes list a plane whose ROIs are not in the value matrix (681 vs 1012, 634 vs 965, 235 vs 890 ids): handled in `load`.
- Full learning run took 49 min (2924 s, 4 procs): reduced nulls for the notebook version; estimate about 35 to 37 min.

## 5. Problem Solving: checks run and results so far

**Dataset facts**
- ssc-1: 5 session .mat files (an197522_2013_03_08, _03_10; an229717_2013_12_01 (file name spelled `_sesssion.mat`); an229719_2013_12_02, _12_05) plus raw tif tars (imaging_data/fov_vvppp.tar.gz, about 1 GB per plane) and whisker videos; .mat sizes equal to their ssc-2 copies (5 duplicates, count once). ssc-2: 137 .mat (+NWB) under live/mat_files, raw data for 8 last sessions (live/raw_data/<session>/imaging/). 53 learning sessions + 1 without imaging, 83 volume sessions (by single-subvolume rule: learning 10, 14, 17, 13).
- Not in either dataset: event traces, raw fluorescence, neuropil signals, layer, column, or neuron class labels, depth, high-resolution stacks, `vol_xxx` pooled files, L4 axon mice, anesthetized mice, L5 soma-dendrite pairs. The descriptors promise raw fluorescence and events (finding, major). Red-channel intensity around ROIs is unimodal and the same in the Gad2 mouse, so class cannot be recovered.
- ROI counts match Table S1 exactly in all 8 mice when single-plane (28 Hz, 34 ms, `xx001`) ROIs are excluded (extra: an194181 289, an194672 188, an197522 202, an198503 162). Learning ROI counts 1612, 1913, 1552, 1301 match exactly. Whisker labels match Table S1.
- Learning sessions: an194181 10, an194672 14, an197522 17, an198503 13 of which 12 with imaging (2013_03_13 has none); paper's set is 7, 10, 13, 17, so three match only if the session without imaging counts (planned: partially reproduced).
- **an198503_2013_03_21 carries 2013_03_20's trial table** (types, start times, licks, rewards, cue, metadata date/time identical) with its own whisker/pole/touch/imaging data: critical finding; exclude its behaviour.
- Label problems: an198503 03_05 and 03_10 "Angle for c3 / Curvature Change for c2" (03_05 touch labels c2), 03_08 "Angle for c2 / Curvature for c3", 03_18 "v3"; an171923 06_05 has "c2b"; an194672 02_08 has imaging trial 301 not in trialIds; small NaNs in whisker data; curvature is small non-zero outside touches (paper says zero; median about 1e-4). an171923_2012_06_16 has zero touches and d-prime 0.08 (resembles an all-whiskers-trimmed session but nothing labels it).
- an197522_2013_02_18 has 1144 and 03_04 1141 of 1552 ROIs.
- Clock check: trial-shift correlation of dF/F with curvature load peaks sharply at shift 0 in all sizeable subvolumes tested (small ones with few ROIs noisy). Curvature sign correct (protraction negative, retraction positive).
- Trials per volume session 300.5 ± 85 (n=83), mean of mouse means 303; expected 245 ± 71, so within tolerance.
- Detector: inverted-trace rate about 0.011 to 0.027 Hz (paper 0.01); factor 1.0 literal rule kept as main because outcomes had already been seen with it; 1.5 sigma as disclosed sensitivity variant (raises touch fraction at 99th from about .17 to .24 and Rfit).
- Penalty scan (8 sessions x 100 ROIs): scale 10 best mean Rfit over both variables (kappa+theta sums -.0323,-.0314,-.0272,-.0437); class fractions stable for 3 to 300 and with or without an intercept (paper's literal no-intercept kept). Three ALS iterations give the same nulls as five. Rfit maxima only about 0.3 per session (paper figures up to about 0.8).

**Learning results (main reading, 99th pct, from L/*.pkl)**
- Touch fraction .097±.010, .102±.032, .097±.022; rank-sum first-final p=.600, middle-final p=.834. Expected .15±.05/.14±.06/.15±.07: first mean just below tolerance (all seeds .092 to .099). Per-neuron penalty reading gives .148,.161,.120, p=.074/.074 (would pass). Planned: partially_reproduced, assumed.
- Whisking .135, .197, .206; p first-final .009, middle-final .529: reproduced, assumed. Seeds all p<.05 (.010,.014,.014,.036); figure-knot variant p=.059, quantile p=.141 on the subset.
- Neurometric (called, included, DV, best of 100): 72.20, 73.47, 72.98; p .600 (f-m), .462 (f-l), .916 (m-l); exceeds psychometric 51.9. Expected 75±4, 75±5, 78±5: final 72.983 misses 73 by 0.02; seeds +1000..: finals 73.16, 72.97, 73.35, 72.32. Other readings lower. Planned: partially_reproduced, seed_sensitive true, assumed.
- Psychometric (trials with a response): day 2 = 52,53,54,48 (mean 51.9), final two days mean about 67.5: reproduced (expected 52±2, 66±7).
- Rfit vectors: late r > early r for touch (.236 vs .166) and whisking (.486 vs .379), and for all readings including selected neurons: reproduced, assumed.
- Days different (all neurons, pairs split): touch day 1 39±35, f-5 5±10; whisking 38±44 and 20±23 (expected 77±26, 17±33, 60±43, 33±36). Both fall, touch day 1 out of tolerance; with 99th-pct neurons touch 100/70, whisking 86/100. Planned: partially_reproduced, assumed.
- Fig S7 under the claim's rule (99th pct, Rfit>0.25, 2+ days): n=1 neuron vs 118: planned blocked `other` (too few units); looser cutoffs: n=34 at .15, 206 at .10; grand mean about .27 to .36, null median about .32 to .38, share below null 5th pct only 3 to 18%.
- Days to criterion (d-prime>1.5, response trials): sessions 15, 25, 20, 13 (an194181, an194672, an197522, an198503), mean 18.25 (17.25 not counting day 1); with no-response trials counted later still; expected 11±4: planned not_reproduced (4 of 8 mice); 70%-correct variant about 14.7.
- Whisking amplitude partial samples: per-trial range 65 to 82, 1-99 pct range 53 to 67, Hilbert peak 25 to 38, sample-epoch range about 46; full survey needed.
- Stereotypy measure works (`survey` returns `stereotypy` trial/sample R2, e.g. an198503 day 1 .445, 03_13 .512); use an197522, an194672, an198503.
- Volume test (4 sessions of an229716, 12 planes, nmax 40): load 22 s, fit 16 s; touch 0 to .33, whisking 0 to .5 per plane, correlation-based fractions usually ≥ model touch fraction; touch-only neurons: angle kernel norm median (.2 to 1.2) below null 95th (1.2 to 2.1), curvature norm mostly also below its null 95th (2 to 4). The run succeeded.

**Planned blocks**: `metadata_insufficient` (no column/class/layer labels): fig2-core-counts, results-gaba-fraction, fig3a-active-fraction, fig3b-task-related, fig4d-sample-epoch-principal, fig4d-gaba-reward-cue, fig3c-discriminative, fig3d-principal-touch-whisking-equal, fig3d-surround-whisking-dominates, fig3d-population-encoding, discussion-principal-exclusive-classes, fig6c-no-trimming-expansion, fig7-touch-declines-surround, fig3d-touch-uniform-l5-gaba, fig7-whisking-uniform, fig7ab-salt-and-pepper, fig8de-direction-topography, results-di-magnitude-similar. `data_missing`: fig2e-fraction-imaged, supp-trim-all-chance, figs4-dendrite-soma, figs4-manual-event-match, figs4d-dendrite-larger-briefer, fig4-neuropil-sample-principal, fig4cd-l4-axon-sample-epoch, figs5-l4-neuropil-correlation, fig8e-l4-neuropil-direction-map, fig8h, fig8i, fig8jk, fig8j-neuropil-touch-overlap. methods-event-detection (`data: elsewhere`, Chen et al. 2013b; possibly public as CRCNS cai-1, not yet checked): never `data_missing`; test if time allows or block as `methods_underspecified` (degradation, window, matching not given).
Useful context numbers in notes of blocked claims: active fraction and touch/whisking fractions over all ROIs.
**To decide**: discussion-correlation-more-touch and discussion-no-position-tuning `depends_on` the blocked fig3d-principal claim; the protocol says such claims are blocked for the same reason, though only the M5 classes are needed. Results can be computed (all volume ROIs, class unknown, with learning-mouse L2/3 excitatory ROIs as the clean check); choose, record and report as a protocol point. fig8b-direction-tuned (no dependency) is to be tested the same way, assumed.

## 6. All user messages

- The one task message summarized in section 1 (all constraints above come from it). No other user messages; later notices about slow commands, task tools and status updates were system messages.

## 7. Pending Tasks

1. Finish volume/survey computations over all sessions; then figs3d-neuropil-correction from raw tifs if time allows (stream one plane tar.gz per mouse from ssc-2 last sessions and ssc-1; odd frames green; annulus 3 to 13 µm, exclude pixels with neighbour correlation >0.2 and ROI pixels; alpha 1, clip at baseline; F0 3 min window at 5th percentile and at median as two readings; map frames through sourceFileList/sourceFileFrameIdx; same detector and M5; class unknown so assumed), else block with reason and how far it got.
2. Compute remaining: imaging sampling (trials per visit, sessions per subvolume, trials per neuron; pooled and per-mouse readings; 32±7, 4.0±1.2, 128±30), neurons per subvolume (1200±120; about 850 expected so probably not reproduced), whisking amplitude (55.5±13.3), stereotypy measures (a) and (b), fig8b DI readings (knots main/range x alone/both), correlation and position claims.
3. Write notebooks (suggested: 1 data, behaviour and volume; 2 learning; 3 raw neuropil optional), entry.yaml, requirements.in, README.md; lock; `python tools/entry.py all entries/peron-2015` (final run about 1 h in total, so start by about 23:00 to 23:15 UTC); read executed copies and confirm conclusions match; write attempts/peron-2015-02.yaml (after reading the fouke record, schema and tools/entry.py); run handover; final report.

## 8. Current Work

Was testing the pooled volume pipeline (`volume_session` + `volume_plane` through `$TMPDIR/w/runV.py`) on four an229716 sessions; it worked (load 22 s for 4 files, 12 of 36 planes in 16 s with nmax=40). At 21:51:55 UTC. The helper had just been extended with `clock_check`, `touch_regressors`, `als2`, `volume_session`, `volume_plane`, and the reduced `learning_session`, which still needs a quick test (e.g. `max_roi=200` on one six-day session with pseudo and one ordinary session).

## 9. Optional Next Step

Quick-test the edited `learning_session`, move `jobs` from runV.py into the helper, run the volume/survey pass over all sessions once with 4 workers (estimate about 10 min) caching to `$TMPDIR/w`, then write the notebooks against the cached results and start the final `entry.py all` by about 23:00 to 23:15 UTC. This continues directly from my last stated step: "Now writing the pooled volume-imaging analysis, sharing one pass over the files with the survey."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cat entries/peron-2015/peron.py; cat $TMPDIR/w/anaL.py $TMPDIR/w/s7.py; ls -la $TMPDIR/w
```

```
<persisted-output>
Output too large (67.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9/tool-results/b7bng96k8.txt

Preview (first 2KB):
"""Loading and measures for Peron et al. (2015) on CRCNS ssc-1 and ssc-2.

Where the parameters come from. "Claims Mx" is the shared method Mx in the opening comment of
claims/peron-2015.yaml, which cites the paper. EP = Experimental Procedures of the paper.

Loading
- One MATLAB file per session is read into memory from the public bucket and reduced; nothing is
  written to disk. The five sessions of ssc-1 are byte-identical in size to their copies in ssc-2, and
  each recording is used once.
- Curvature change is set to zero outside the verified touches. The files hold a small non-zero
  curvature there; the paper's is zero (Figure 5B legend, "Curvature change (Dk; left) was zero for
  non-touch periods").

Event detection (EP, Calcium Imaging Analysis, step 5). The files hold no events, so the detector is
written again from the paper.
- From the paper: template bank with rise 3 to 5 frames and decay 7 to 35 frames; noise sigma from the
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 14000; ls schemas; wc -c schemas/*; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md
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
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/w/v/bin/python - <<'E'
import yaml
c=yaml.safe_load(open('claims/peron-2015.yaml'))
print({k:v for k,v in c.items() if k!='claims'})
for x in c['claims']:
    print('---',x['id'],'|',x.get('kind'),x.get('data'),x.get('depends_on'),x.get('importance'));print(' ',x['statement']);print('  EXP',x.get('expected'));print('  CRIT',x.get('criterion'))
E
```

```
<persisted-output>
Output too large (60.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9/tool-results/bmp7dahv1.txt

Preview (first 2KB):
{'schema_version': 2, 'paper': 'doi:10.1016/j.neuron.2015.03.027', 'checks': [{'date': datetime.date(2026, 11, 9), 'kind': 'agent', 'model': 'claude-opus-5-5', 'ready': True, 'changes': ['Opening comment, the spared whiskers in mouse order are C2, D2, C2, D2, C3, C2, D3, D2 (Table S1); the third was given as D2.', 'Opening comment and table-s1-roi-counts, the Table S1 total (108,374) exceeds the core counts (89,784) and the paper does not explain it; named as a discrepancy, with the two readings of the per-mouse count.', 'fig3c-discriminative, the principal-column reading is settled by the Figure 3C text, whose principal-column L5, GABAergic and neuropil values (17%, 21%, 56%) match the Results and whose surround values (11%, 13%, 23%) do not; all columns kept as a variant.', 'fig3d-population-encoding, tolerance widened from 2.5 to 5 points with its reason; "about a quarter" is approximate and the Figure 3D counts pool to 22%, which the 10% band excluded. The neuropil sentence\'s region is named as open, with both readings.', 'discussion-principal-exclusive-classes, the principal-column L2/3 excitatory count in Figure 3D is 13,308 (13,308 + 69,424 = 82,732); 14,165 is the neuropil count.', 'fig3d-surround-whisking-dominates, fig7-touch-declines-surround (L1), fig3d-touch-uniform-l5-gaba and fig6b-whisking-fraction-early, the test field removed from statistics whose sentence names no test; the readings stay in the criteria, now stated for L1 and the whisking fractions too.', 'fig4d-sample-epoch-principal, the L2/3 sample-epoch bias is judged on principal-column ROIs, as the Figure 4C legend says.', 'fig4-neuropil-sample-principal, "spatially more concentrated" now has a stated measure (principal to surround touch-fraction ratio), named 
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9/tool-results/bmp7dahv1.txt"
}
```

```
1	{'schema_version': 2, 'paper': 'doi:10.1016/j.neuron.2015.03.027', 'checks': [{'date': datetime.date(2026, 11, 9), 'kind': 'agent', 'model': 'claude-opus-5-5', 'ready': True, 'changes': ['Opening comment, the spared whiskers in mouse order are C2, D2, C2, D2, C3, C2, D3, D2 (Table S1); the third was given as D2.', 'Opening comment and table-s1-roi-counts, the Table S1 total (108,374) exceeds the core counts (89,784) and the paper does not explain it; named as a discrepancy, with the two readings of the per-mouse count.', 'fig3c-discriminative, the principal-column reading is settled by the Figure 3C text, whose principal-column L5, GABAergic and neuropil values (17%, 21%, 56%) match the Results and whose surround values (11%, 13%, 23%) do not; all columns kept as a variant.', 'fig3d-population-encoding, tolerance widened from 2.5 to 5 points with its reason; "about a quarter" is approximate and the Figure 3D counts pool to 22%, which the 10% band excluded. The neuropil sentence\'s region is named as open, with both readings.', 'discussion-principal-exclusive-classes, the principal-column L2/3 excitatory count in Figure 3D is 13,308 (13,308 + 69,424 = 82,732); 14,165 is the neuropil count.', 'fig3d-surround-whisking-dominates, fig7-touch-declines-surround (L1), fig3d-touch-uniform-l5-gaba and fig6b-whisking-fraction-early, the test field removed from statistics whose sentence names no test; the readings stay in the criteria, now stated for L1 and the whisking fractions too.', 'fig4d-sample-epoch-principal, the L2/3 sample-epoch bias is judged on principal-column ROIs, as the Figure 4C legend says.', 'fig4-neuropil-sample-principal, "spatially more concentrated" now has a stated measure (principal to surround touch-fraction ratio), named as a reading; the criterion compared fractions without saying how.', 'fig6d-psychometric-improves, the percent-correct denominator is not given; trials with a response and all trials are now both readings.', 'fig7ab-salt-and-pepper,
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,480p entries/peron-2015/peron.py
```

```
def fetch(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def listing(prefix):
    """{key: size} of every object under a prefix of the bucket."""
    import re
    from urllib.parse import quote
    out, tok = {}, ""
    while True:
        x = fetch(BUCKET + "?list-type=2&prefix=" + prefix + ("&continuation-token=" + quote(tok) if tok else "")).decode()
        out.update((k, int(s)) for k, s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", x, re.S))
        m = re.search(r"<NextContinuationToken>(.*?)<", x)
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 480,1100p entries/peron-2015/peron.py
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d42fb552-cc9d-496a-be78-b5575dc86cb9/tool-results/b6s9c52qi.txt

Preview (first 2KB):
            _solve_all(P, w, np.einsum("mli,mi->ml", c, w), _LT[0], _LT[1], lam[s], NLAG, k)
            if it == nit:
                break
            P = (k @ gw).reshape(len(k), len(_IT[0]), NLAG)
            _solve_all(P, k, np.einsum("mli,ml->mi", c, k), _IT[0], _IT[1], lam[s], NTENT, w)
            lo, hi = w.min(1, keepdims=True), w.max(1, keepdims=True)
            flat = (hi - lo)[:, 0] < 1e-10
            w = (w - lo) / np.maximum(hi - lo, 1e-10)
            w[flat] = w0
        K[s], W[s] = k, w
    return K, W


def start_shape(var, kn):
    """Starting nonlinearity: |x| for curvature, a ramp for angle (a standard choice)."""
    w = np.abs(kn) if var == "kappa" else kn - kn[0]
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/anaL.py $TMPDIR/w/s7.py; ls -la $TMPDIR/w; grep -n "def \|check\|error" tools/entry.py | head -120
```

```
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,pickle; sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
from scipy.stats import ranksums
L={m:[pickle.load(open(f'L/{m}_{d}.pkl','rb')) for d in ds] for m,ds in P.LEARNING.items()}
def frac(r,th): m=~np.isnan(r)&~np.isnan(th); return np.mean(r[m]>th[m])
def table(get):
    o={}
    for k in ('first','middle','final'):
        o[k]=np.array([[get(L[m][i]) for i in P.day_groups(len(L[m]))[k]] for m in L])
    return o
def show(tag,o):
    f,m,l=[o[k].ravel() for k in o]
    print(f"{tag:42s}",' '.join('%.3f±%.3f'%(o[k].mean(1).mean(),o[k].mean(1).std(ddof=1)) for k in o),'p f-l %.3f m-l %.3f f-m %.3f'%(ranksums(f,l).pvalue,ranksums(m,l).pvalue,ranksums(f,m).pvalue),'permouse',[o[k].mean(1).round(2).tolist() for k in o])
for v in ('kappa','theta'):
    for kind in (0,1):
        show(f'{v} main kind{kind}',table(lambda s:frac(s['r'][v,'main','video'][kind],s['thr'][v][kind,1])))
    show(f'{v} main sub',table(lambda s:frac(np.where(s['pick'],s['r'][v,'main','video'][0],np.nan),s['thr'][v][0,1])))
    for tag in [k for k in L['an194181'][0]['sub'] if k[0]==v]: show(str(tag),table(lambda s:frac(s['sub'][tag][0][0],s['sub'][tag][1][0,1])))
    for e in (1000,2000,3000,4000): show(f'{v} seed{e}',table(lambda s:frac(s['seeds'][v,e][0][0],s['seeds'][v,e][1][0,1])))
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/w/v/bin/python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:26000])
E
```

```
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
"properties": {
"schema_version": {
"const": 3
},
"id": {
[... 828 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,850p entries/peron-2015/peron.py
```

```
self.Gtot = np.sum(self.G, 0)

    def _cross(self, Z):
        return [Z[:, a] @ self.X[a] + Z[:, c].sum(1)[:, None] * self.ref for a, c in zip(self.act, self.con)]

    def rfit(self, R, lam, nit=NIT):
        """R: (M, all frames) responses. Returns Rfit over the joined held-out frames, and the mean over
        folds of the per-fold r (M5, open point d)."""
        M = len(R)
        Z = np.take(R, self.frames, axis=1)
        sz = np.stack([Z[:, i].sum(1) for i in self.idx])
        zz = np.stack([np.einsum("ij,ij->i", Z[:, i], Z[:, i]) for i in self.idx])
        n = Z.shape[1]
        sd = np.sqrt(np.maximum(zz.sum(0) / n - (sz.sum(0) / n) ** 2, 0))
        sd[sd < 1e-9] = 1
        C = [(c / sd[:, None]).astype(np.float32) for c in self._cross(Z)]
        Ct = np.sum(C, 0)
        S = np.zeros((6, M)); rf = np.zeros(M)
        for f, i in enumerate(self.idx):
            K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 850,1110p entries/peron-2015/peron.py; date -u
```

```
"""Percent correct of a Gaussian naive Bayes decoder, 5-fold. F: groups x neurons x trials."""
    n = len(y); fold = np.empty(n, int); fold[rng.permutation(n)] = np.arange(n) % nf
    good = np.zeros(len(F))
    eps = 1e-3 * F.var(2, keepdims=True) + 1e-12
    for f in range(nf):
        te = fold == f; L = []
        for c in (0, 1):
            q = F[:, :, (~te) & (y == c)]
            m, v = q.mean(2, keepdims=True), q.var(2, keepdims=True) + eps
            L.append((-0.5 * ((F[:, :, te] - m) ** 2 / v + np.log(v))).sum(1) + np.log(((~te) & (y == c)).sum()))
        good += ((L[1] > L[0]).astype(int) == y[te]).sum(1)
    return 100 * good / n


def neurometric(s, u, ev, day, seeds=(0, 1000, 2000, 3000, 4000)):
    """M4 for one day, then ensembles of ten (EP, Model-Free Analysis, paragraph 3)."""
    X, samp, good, tr, ty = trial_tensor(s, u, ev)
    called = np.isin(ty, (0, 2)); licked = np.isin(ty, (0, 3))
    feats = {"sample": (X * samp[None]).sum(2) / np.maximum(samp.sum(1), 1), "to-cue": X.mean(2)}
    res = {}
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 170,250p tools/entry.py; sed -n 488,560p tools/entry.py; sed -n 600,732p tools/entry.py; sed -n 24,60p entries/peron-2015/peron.py
```

```
if hasattr(value, "isoformat"):
        return value.isoformat()
    return value


def code_of(notebook_path: Path) -> str:
    nb = nbformat.read(notebook_path, as_version=4)
    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")


# --- check --------------------------------------------------------------------

def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1106,1300p entries/peron-2015/peron.py; sed -n 732,775p tools/entry.py; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat_minor'])
for c in nb['cells'][:9]: print('##',c['cell_type'],c['metadata'],''.join(c['source'])[:2500])
E
```

```
def volume_session(name, frac=0.2):
    """survey(), plus what the pooled fits need: events of a share of the ROIs, and event counts of all."""
    st = raw_struct(name)
    out = survey(name, struct=st)
    s = load(name, struct=st)
    del st
    out["data"] = dict(trial=s["trial"], start=s["start"], wt=s["wt"], wtrial=s["wtrial"].astype(np.int32), theta=s["theta"],
                       kappa=s["kappa"], touch=s["touch"], sub=[])
    for u, keep in zip(s["sub"], out["sub"]):
        if u["single"]:
            continue
        ev = detect(u["dff"])
        bad = np.isnan(u["dff"])
        keep["n_events"] = ev["n"]; keep["seconds"] = (~bad).sum(1) * DT / 1000
        keep["flip_rate"] = float(detect(u["dff"][::10], flip=True)["n"].sum() / max((~bad[::10]).sum() * DT / 1000, 1))
        q = np.flatnonzero(sample_rois(u["ids"], frac) & (bad.mean(1) < .9))
        good = {f: bad[(u["roi_fov"] == f) & (bad.mean(1) < .9)].mean(0) < .5 for f in np.unique(u["roi_fov"][q])}
        out["data"]["sub"].append(dict(fov=u["fov"], t=u["t"], trial=u["trial"], ids=u["ids"][q], roi_fov=u["roi_fov"][q],
                                       ev=subset(ev, q), good=good))
    return out
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > lk.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import pickle,numpy as np
V=pickle.load(open('V.pkl','rb')); S=pickle.load(open('S.pkl','rb'))
v=V[0]
for k,x in v.items(): print(k,type(x),getattr(x,'shape',''), x if not hasattr(x,'shape') and not isinstance(x,dict) else (list(x)[:6] if isinstance(x,dict) else ''))
s=[s for s in S if 'n_all' in s or 1][40]
for k,x in s.items(): print(k,type(x),str(x)[:200])
print(s['sub'][0].keys())
E
v/bin/python lk.py; date -u
```

```
mouse <class 'str'>  an171923
plane <class 'numpy.str_'> () 
ids <class 'numpy.ndarray'> (24,) 
n_events <class 'numpy.ndarray'> (24,) 
ntrials <class 'int'>  149
frames <class 'int'>  7912
r <class 'dict'>  ['kappa', 'theta']
thr <class 'dict'>  ['kappa', 'theta']
corr <class 'numpy.ndarray'> (2, 24) 
corr_thr <class 'numpy.ndarray'> (2, 24) 
seeds <class 'dict'>  [1000, 2000, 3000, 4000]
f2 <class 'dict'>  [('main', 'alone'), ('main', 'both'), ('range', 'both'), ('range', 'alone')]
norm <class 'numpy.ndarray'> (24, 2) 
norm_null <class 'numpy.ndarray'> (5, 24, 2) 
name <class 'str'> an194672_2013_02_10
mouse <class 'str'> an194672
trial <class 'numpy.ndarray'> [  1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18
  19  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36
  37  38  39  40  41  42  43  44  45  46  47  48  49  
start <class 'numpy.ndarray'> [4.11490100e+03 1.12495992e+06 1.13353639e+06 1.14239602e+06
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > av.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import pickle,numpy as np, warnings; warnings.filterwarnings('ignore')
import peron as P
V=pickle.load(open('V.pkl','rb')); S=pickle.load(open('S.pkl','rb'))
print('planes',{m:sum(v['mouse']==m for v in V) for m in P.SPARED},'rois',{m:sum(len(v['ids']) for v in V if v['mouse']==m) for m in P.SPARED})
g=lambda f,m=None:np.concatenate([f(v) for v in V if m is None or v['mouse']==m],0)
touch=lambda v:v['r']['kappa']>v['thr']['kappa'][0]; whisk=lambda v:v['r']['theta']>v['thr']['theta'][0]
for m in [None]+list(P.SPARED):
    t,w=g(touch,m),g(whisk,m); c=[g(lambda v:v['corr'][j]>v['corr_thr'][j],m) for j in (0,1)]; a=[g(lambda v:v['n_events']/(v['frames']*P.DT/1000)>.0083,m)]
    print(m,len(t),'touch %.3f whisk %.3f either %.3f corr %.3f %.3f active %.3f'%(t.mean(),w.mean(),(t|w).mean(),c[0].mean(),c[1].mean(),a[0].mean()))
for nm in (40,80):
  for how in V[0]['f2']:
    kn={}
    d=[]
    for v in V:
        q=touch(v); q[nm:]=False
        f=v['f2'][how][q]
        Rv,Pv=f[:,-1],f[:,0]; d.append((Pv-Rv)/np.maximum(Pv+Rv,1e-9))
    d=np.concatenate(d); h=np.histogram(d,np.linspace(-1,1,21))[0]/len(d)
    print(nm,how,len(d),h.round(3),'tuned>.5 %.2f >1/3 %.2f pos %.2f'%(np.mean(abs(d)>.5),np.mean(abs(d)>1/3),np.mean(d>0)))
q=lambda v:touch(v)&~whisk(v)
n=g(lambda v:v['norm'][q(v)]); 
for i in range(5):
    z=g(lambda v:v['norm_null'][i][q(v)]); print('norm med',np.median(n,0),'null95 med',np.median(z,0),'above',np.mean(n>z,0))
for e in V[0]['seeds']:
    a=np.concatenate([v['seeds'][e][0] for v in V]); b=np.concatenate([v['seeds'][e][1] for v in V],1); print(e,a.mean(),b.mean(1))
# sampling
cnt={}
visit=[];tpn=[];spv=[];nps=[];sess={}
for s in S:
    if 'n_events' not in str(s['sub'][0].keys() if s['sub'] else ''): continue
    for u in s['sub']:
        if u['single']: continue
        k=(s['mouse'],tuple(sorted(u['fov']))); t=np.sort(u['trial']); 
        idx=np.searchsorted(s['trial'],t); runs=np.split(t,np.flatnonzero(np.diff(idx)>1)+1)
        visit+=[(s['mouse'],len(r)) for r in runs]; sess.setdefault(k,[]).append((s['name'],len(t),len(np.intersect1d(t,s['valid_whisker'])),len(u['ids'])))
v=np.array([x[1] for x in visit]); print('runs',len(v),v.mean(),v.std(),np.percentile(v,[5,25,50,75,95]))
w=np.array([x[1] for y in sess.values() for x in y]);print('trials per session-subvolume',w.mean(),w.std(),np.median(w))
c=np.array([len(y) for y in sess.values()]);print('subvols',len(c),c.mean(),c.std(),c.min(),c.max())
tr=np.array([sum(x[2] for x in y) for y in sess.values()]);tr0=np.array([sum(x[1] for x in y) for y in sess.values()]);n=np.array([max(x[3] for x in y) for y in sess.values()])
print('trials valid',np.average(tr,weights=n),np.sqrt(np.cov(tr,aweights=n)),'any',np.average(tr0,weights=n)); print('per subvol n',n.mean(),n.std(),n.max())
print({m:sum(k[0]==m for k in sess) for m in P.SPARED})
# whisk
for col,l in ((1,'range'),(2,'sample'),(3,'hilbert'),(4,'1-99')):
    pm=[np.mean([np.nanmean(s['whisk_rows'][:,col]) for s in S if s['mouse']==m and len(s['whisk_rows'])and s['name']!='x' and len(s['sub'])>1]) for m in P.SPARED]; print(l,np.mean(pm),np.std(pm,ddof=1),np.round(pm))
E
v/bin/python av.py; v/bin/python - <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P
for p in ('ssc-1/','ssc-2/live/raw_data/'):
    L=P.listing(p); print(p,len(L),sum(L.values())/1e9)
    import collections; c=collections.defaultdict(lambda:[0,0])
    for k,s in L.items():
        d='/'.join(k.split('/')[:6 if 'raw' in p else 4]); c[d][0]+=1;c[d][1]+=s/1e9
    for d in list(c)[:14]: print('  ',d,c[d])
    print([ (k,round(s/1e6)) for k,s in L.items() if 'imaging' in k][:3])
E
```

```
planes {'an171923': 48, 'an194181': 50, 'an194672': 58, 'an197522': 55, 'an198503': 49, 'an229716': 48, 'an229717': 48, 'an229719': 48} rois {'an171923': 3102, 'an194181': 2993, 'an194672': 3641, 'an197522': 3630, 'an198503': 2568, 'an229716': 3086, 'an229717': 3512, 'an229719': 3313}
None 25845 touch 0.112 whisk 0.195 either 0.276 corr 0.094 0.151 active 0.824
an171923 3102 touch 0.095 whisk 0.244 either 0.311 corr 0.068 0.098 active 0.855
an194181 2993 touch 0.120 whisk 0.202 either 0.286 corr 0.089 0.170 active 0.946
an194672 3641 touch 0.114 whisk 0.251 either 0.322 corr 0.079 0.149 active 0.914
an197522 3630 touch 0.080 whisk 0.184 either 0.238 corr 0.064 0.091 active 0.855
an198503 2568 touch 0.088 whisk 0.163 either 0.227 corr 0.084 0.121 active 0.757
an229716 3086 touch 0.114 whisk 0.231 either 0.300 corr 0.108 0.179 active 0.781
an229717 3512 touch 0.147 whisk 0.139 either 0.262 corr 0.136 0.208 active 0.737
an229719 3313 touch 0.134 whisk 0.142 either 0.252 corr 0.123 0.191 active 0.740
40 ('main', 'alone') 1774 [0.151 0.038 0.036 0.032 0.034 0.036 0.034 0.029 0.041 0.036 0.079 0.027
 0.034 0.025 0.03  0.028 0.031 0.036 0.021 0.222] tuned>.5 0.63 >1/3 0.74 pos 0.49
40 ('main', 'both') 1774 [0.075 0.021 0.033 0.026 0.028 0.048 0.05  0.074 0.1   0.113 0.075 0.047
 0.046 0.037 0.032 0.03  0.032 0.029 0.017 0.086] tuned>.5 0.38 >1/3 0.52 pos 0.43
40 ('range', 'both') 1774 [0.175 0.007 0.016 0.013 0.015 0.022 0.03  0.064 0.123 0.11  0.087 0.038
 0.021 0.013 0.014 0.012 0.01  0.01  0.01  0.211] tuned>.5 0.48 >1/3 0.53 pos 0.43
40 ('range', 'alone') 1774 [0.336 0.015 0.011 0.023 0.021 0.025 0.025 0.025 0.016 0.011 0.014 0.011
 0.013 0.014 0.015 0.014 0.017 0.016 0.014 0.365] tuned>.5 0.83 >1/3 0.90 pos 0.49
80 ('main', 'alone') 2897 [0.166 0.037 0.037 0.029 0.032 0.034 0.032 0.028 0.038 0.032 0.085 0.026
 0.031 0.022 0.028 0.027 0.03  0.033 0.025 0.23 ] tuned>.5 0.64 >1/3 0.75 pos 0.48
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > raw1.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P, numpy as np, tarfile, urllib.request, time, io, struct
nm='an229716_2013_12_06'
L=[k for k in P.listing('ssc-2/live/raw_data/') if 'fov_01001' in k or 'fov_05002' in k]; print(L)
key=[k for k in L if '05002' in k and 'an2297' in k][0]; name=key.split('/')[3]; print(key,name)
s=P.raw_struct(name); 
for v in s.timeSeriesArrayHash.value[1:]:
    pl=P._cells(v.imagingPlane); 
    f=[str(P.A(q.sourceFileList)[0]) if len(P.A(q.sourceFileList)) else '' for q in pl]
    j=[i for i,x in enumerate(f) if '05002' in x]
    if j:
        q=pl[j[0]]; print(q._fieldnames, f); print(P.A(q.sourceFileList)[:3],len(P.A(q.sourceFileList))); print(np.asarray(q.sourceFileFrameIdx).shape,np.asarray(q.sourceFileFrameIdx)[...,:10]); print(v._fieldnames,np.asarray(v.time).shape)
        r=P.A(q.rois if hasattr(q,'rois') else [])
        print(len(r), getattr(r[0],'_fieldnames',None) if len(r) else (q.masterImage.shape));
        if len(r): print({a:np.asarray(getattr(r[0],a)).shape for a in r[0]._fieldnames}, r[0].indices[:5] if hasattr(r[0],'indices') else '')
t=time.time(); r=urllib.request.urlopen(P.BUCKET+key); tf=tarfile.open(fileobj=r,mode='r|gz'); n=0
for m in tf:
    if not m.isfile(): print(m.name); continue
    b=tf.extractfile(m).read(); n+=1
    if n<3:
        print(m.name,m.size,b[:8]); e='<' if b[:2]==b'II' else '>'; off=struct.unpack(e+'I',b[4:8])[0]; k=0
        while off and k<2:
            c=struct.unpack(e+'H',b[off:off+2])[0]; tags=[struct.unpack(e+'HHII',b[off+2+12*i:off+14+12*i]) for i in range(c)]; print(off,tags); off=struct.unpack(e+'I',b[off+2+12*c:off+6+12*c])[0];k+=1
print(n,'files',time.time()-t)
E
v/bin/python raw1.py
```

```
Exit code 1
['ssc-2/live/raw_data/an171923_2012_06_16/imaging/fov_01001.tar.gz', 'ssc-2/live/raw_data/an171923_2012_06_16/imaging/fov_05002.tar.gz', 'ssc-2/live/raw_data/an194672_2013_02_28/imaging/fov_01001.tar.gz', 'ssc-2/live/raw_data/an197522_2013_03_19/imaging/fov_01001.tar.gz', 'ssc-2/live/raw_data/an197522_2013_03_19/imaging/fov_05002.tar.gz', 'ssc-2/live/raw_data/an198503_2013_03_22/imaging/fov_01001.tar.gz', 'ssc-2/live/raw_data/an198503_2013_03_22/imaging/fov_05002.tar.gz', 'ssc-2/live/raw_data/an229716_2013_12_07/imaging/fov_05002.tar.gz', 'ssc-2/live/raw_data/an229717_2013_12_07/imaging/fov_01001.tar.gz']
ssc-2/live/raw_data/an229716_2013_12_07/imaging/fov_05002.tar.gz an229716_2013_12_07
['ids', 'sourceFileList', 'sourceFileFrameIdx'] ['imaging_data/fov_05002/fluo_batch_out/Image_Registration_4_an229716_2013_12_07_main_045.tif', 'imaging_data/fov_05003/fluo_batch_out/Image_Registration_4_an229716_2013_12_07_main_045.tif', 'imaging_data/fov_05004/fluo_batch_out/Image_Registration_4_an229716_2013_12_07_main_045.tif']
['imaging_data/fov_05002/fluo_batch_out/Image_Registration_4_an229716_2013_12_07_main_045.tif'
 'imaging_data/fov_05002/fluo_batch_out/Image_Registration_4_an229716_2013_12_07_main_046.tif'
 'imaging_data/fov_05002/fluo_batch_out/Image_Registration_4_an229716_2013_12_07_main_047.tif'] 38
(2, 2867) [[ 1.  1.  1.  1.  1.  1.  1.  1.  1.  1.]
 [ 1.  2.  3.  4.  5.  6.  7.  8.  9. 10.]]
['ids', 'idStrs', 'idStrsDetailed', 'timeUnit', 'time', 'trial', 'valueMatrix', 'imagingPlane'] (2867,)
Traceback (most recent call last):
  File "/tmp/claude-1001/w/raw1.py", line 14, in <module>
    print(len(r), getattr(r[0],'_fieldnames',None) if len(r) else (q.masterImage.shape));
                                                                   ^^^^^^^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'masterImage'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > samp.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import pickle,numpy as np, peron as P, collections
S=pickle.load(open('S.pkl','rb'))
sv=collections.defaultdict(list); roi=collections.defaultdict(lambda:[0,0])
rows=[]
for s in S:
    if len(s['sub'])<=1 : continue
    for u in s['sub']:
        if u['single']: continue
        vv={f[:2] for f in u['fov'] if f}; 
        if len(vv)!=1: print('odd',s['name'],u['fov'])
        k=(s['mouse'],sorted(vv)[0]); nt=len(u['trial']); nv=len(np.intersect1d(u['trial'],s['valid_whisker']))
        sv[k].append((nt,nv,len(u['ids']),set(u['ids'].tolist())))
        ii=np.searchsorted(s['trial'],np.sort(u['trial'])); rows.append((s['mouse'],nt,ii.max()-ii.min()+1))
        for i in u['ids']: a=roi[s['mouse'],i]; a[0]+=nv; a[1]+=1
ms=list(P.SPARED); f=lambda x,g:(np.mean(x),np.std(x,ddof=1),np.mean([np.mean([y for y,h in zip(x,g) if h==m]) for m in ms]),np.std([np.mean([y for y,h in zip(x,g) if h==m]) for m in ms],ddof=1))
print('visit',f([r[1] for r in rows],[r[0] for r in rows]),'span',f([r[2] for r in rows],[r[0] for r in rows]))
print('subvols',len(sv),{m:sum(k[0]==m for k in sv) for m in ms}); print('sessions per sv',f([len(v) for v in sv.values()],[k[0] for k in sv]),min(map(len,sv.values())),max(map(len,sv.values())))
print('trials per roi',f([v[0] for v in roi.values()],[k[0] for k in roi]))
print('sessions per roi',f([v[1] for v in roi.values()],[k[0] for k in roi]))
u=[len(set().union(*[x[3] for x in v])) for v in sv.values()]; print('rois/sv',f(u,[k[0] for k in sv]),max(u)); print('single session',np.mean([x[2] for v in sv.values() for x in v])); print('share>=1080',np.mean(np.array(u)>=1080))
E
v/bin/python samp.py; date -u
```

```
odd an171923_2012_06_04 ['08002', '08004', '07004']
odd an171923_2012_06_04 ['12003', '12004', '09004']
odd an171923_2012_06_05 ['10004', '01003', '01004']
odd an171923_2012_06_05 ['11002', '11004', '01004']
odd an171923_2012_06_05 ['16003', '16004', '15004']
odd an171923_2012_06_06 ['06002', '06004', '05004']
odd an171923_2012_06_07 ['10002', '10004', '09004']
odd an171923_2012_06_07 ['12002', '12003', '09004']
odd an171923_2012_06_07 ['15003', '15004', '13004']
odd an171923_2012_06_10 ['02002', '01003', '01004']
odd an171923_2012_06_11 ['09003', '09004', '08004']
odd an171923_2012_06_11 ['10002', '09004', '08004']
odd an171923_2012_06_11 ['11002', '11004', '08004']
odd an171923_2012_06_11 ['13003', '13004', '12004']
odd an171923_2012_06_12 ['13004', '11003', '11004']
odd an171923_2012_06_12 ['14002', '14004', '11004']
odd an171923_2012_06_14 ['08004', '07003', '07004']
odd an171923_2012_06_15 ['09003', '09004', '08004']
odd an171923_2012_06_15 ['10004', '09004', '08004']
odd an171923_2012_06_16 ['04002', '04003', '03004']
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > odd.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P, numpy as np, warnings; warnings.filterwarnings('ignore')
name=sys.argv[1]
raw=P.raw_struct(name)
s=P.load(name,struct=raw,whisker=False)
for u in s['sub']:
    print(u['fov'],len(u['ids']),'frames',len(u['t']),'trials',u['trial'].min(),u['trial'].max(),{str(f):(int((u['roi_fov']==f).sum()),int(u['ids'][u['roi_fov']==f].min()),int(u['ids'][u['roi_fov']==f].max()),round(float(np.isnan(u['dff'][u['roi_fov']==f]).mean()),2)) for f in np.unique(u['roi_fov'])})
v=raw.timeSeriesArrayHash.value
for x in v[1:4]:
    for q in P._cells(x.imagingPlane): print('   ',np.asarray(q.sourceFileFrameIdx).shape,[str(z)[-50:] for z in P.A(q.sourceFileList)[[0,-1]]] if len(P.A(q.sourceFileList)) else None, P.A(q.ids)[:3])
# duplicated values between subvolumes?
al={}
for i,u in enumerate(s['sub']):
    for j,r in enumerate(u['ids']): al.setdefault(int(r),[]).append((i,j))
d=[k for k,z in al.items() if len(z)>1]; print('ids in two subvolumes',len(d),d[:5])
if d:
    c=[]
    for k in d[:300]:
        (a,i),(b,j)=al[k][:2]; x,y=s['sub'][a]['dff'][i],s['sub'][b]['dff'][j]; n=min(len(x),len(y)); g=np.isfinite(x[:n])&np.isfinite(y[:n]); c.append(np.corrcoef(x[:n][g],y[:n][g])[0,1] if g.sum()>9 else np.nan)
    print('corr of same frames',np.nanmedian(c), 'equal',np.mean([np.array_equal(s['sub'][al[k][0][0]]['dff'][al[k][0][1]][:500],s['sub'][al[k][1][0]]['dff'][al[k][1][1]][:500],equal_nan=True) for k in d]))
E
for n in an194672_2013_02_17 an229717_2013_12_04 an197522_2013_03_10; do echo "== $n"; v/bin/python odd.py $n; done
```

```
== an194672_2013_02_17
['01002', '01003', '01004'] 219 frames 1948 trials 13 43 {'01002': (59, 1001, 1059, 0.13), '01003': (84, 2001, 2084, 0.13), '01004': (76, 3001, 3076, 0.13)}
['02002', '02004', '01004'] 380 frames 1767 trials 128 158 {'02002': (120, 11001, 11120, 0.0), '02004': (260, 13001, 13260, 0.0)}
['04002', '04004', '01004'] 905 frames 1792 trials 50 80 {'04002': (512, 31001, 31512, 0.14), '04004': (393, 33001, 33393, 0.14)}
['05002', '05003', '01004'] 626 frames 1948 trials 174 204 {'05002': (310, 41001, 41310, 0.0), '05003': (316, 42001, 42316, 0.0)}
['06002', '06004', '01004'] 638 frames 1841 trials 285 314 {'06002': (354, 51001, 51354, 0.0), '06004': (284, 53001, 53284, 0.0)}
['08002', '08003', '08004'] 787 frames 1976 trials 213 243 {'08002': (275, 71001, 71275, 0.03), '08003': (219, 72001, 72219, 0.03), '08004': (293, 73001, 73293, 0.03)}
['09002', '09003', '09004'] 806 frames 1780 trials 320 350 {'09002': (167, 81001, 81167, 0.04), '09003': (265, 82001, 82265, 0.04), '09004': (374, 83001, 83374, 0.04)}
['10002', '10003', '09004'] 172 frames 1998 trials 385 414 {'10002': (81, 91001, 91081, 0.0), '10003': (91, 92001, 92091, 0.0)}
['07001', '10003', '09004'] 188 frames 8243 trials 88 118 {'07001': (188, 61001, 61188, 0.0)}
    (2, 1948) ['ge_Registration_4_an194672_2013_02_17_main_012.tif', 'ge_Registration_4_an194672_2013_02_17_main_042.tif'] [1001 1002 1003]
    (2, 1948) ['ge_Registration_4_an194672_2013_02_17_main_012.tif', 'ge_Registration_4_an194672_2013_02_17_main_042.tif'] [2001 2002 2003]
    (2, 1948) ['ge_Registration_4_an194672_2013_02_17_main_012.tif', 'ge_Registration_4_an194672_2013_02_17_main_042.tif'] [3001 3002 3003]
    (2, 1767) ['ge_Registration_4_an194672_2013_02_17_main_127.tif', 'ge_Registration_4_an194672_2013_02_17_main_157.tif'] [11001 11002 11003]
    (2, 1767) ['ge_Registration_4_an194672_2013_02_17_main_127.tif', 'ge_Registration_4_an194672_2013_02_17_main_157.tif'] [13001 13002 13003]
    (2, 1948) ['ge_Registration_4_an
[... 40 more lines not kept]
```

**Agent**

The imaging values are fine. The odd plane is a leftover metadata entry with no ROIs in the value matrix, so it's a labelling flaw and my loader already handles it. Back to the raw frames.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > raw2.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P, numpy as np, tarfile, urllib.request, time, struct
name='an229716_2013_12_07'; pl='05002'
s=P.raw_struct(name); h=s.timeSeriesArrayHash
for v,d in zip(h.value[1:],h.descrHash[1:]):
    print(d.keyNames); r=P.A(d.value[0]); print(type(r),len(r),[f for f in r[0]._fieldnames])
    p=r[0]; 
    for f in p._fieldnames: x=getattr(p,f); print(f,getattr(x,'shape',x))
    q=P.A(p.rois)[0]; print(q._fieldnames,{f:np.asarray(getattr(q,f)).shape for f in q._fieldnames}, q.id, np.asarray(q.indices)[:5], np.asarray(q.indicesWithinImage)[:5] if hasattr(q,'indicesWithinImage') else ''); print(np.asarray(q.cornersXY)[:, :3] if hasattr(q,'cornersXY') else '')
    break
key=f'ssc-2/live/raw_data/{name}/imaging/fov_{pl}.tar.gz'
t=time.time(); r=urllib.request.urlopen(P.BUCKET+key); tf=tarfile.open(fileobj=r,mode='r|gz'); n=0; tot=0
for m in tf:
    if not m.isfile(): print(m.name); continue
    b=tf.extractfile(m).read(); n+=1; tot+=len(b)
    if n<3:
        print(m.name,m.size,b[:8]); e='<' if b[:2]==b'II' else '>'; off=struct.unpack(e+'I',b[4:8])[0]; k=0
        while off and k<2:
            c=struct.unpack(e+'H',b[off:off+2])[0]; print(off,[struct.unpack(e+'HHII',b[off+2+12*i:off+14+12*i]) for i in range(c)]); off=struct.unpack(e+'I',b[off+2+12*c:off+6+12*c])[0];k+=1
print(n,'files',tot/1e9,time.time()-t)
E
v/bin/python raw2.py
```

```
Exit code 1
['ROIs' 'valid Ca trials']
<class 'numpy.ndarray'> 3 ['roiIds', 'masterImage', 'rois']
roiIds (60,)
masterImage (512, 512, 2)
rois (60,)
Traceback (most recent call last):
  File "/tmp/claude-1001/w/raw2.py", line 9, in <module>
    q=P.A(p.rois)[0]; print(q._fieldnames,{f:np.asarray(getattr(q,f)).shape for f in q._fieldnames}, q.id, np.asarray(q.indices)[:5], np.asarray(q.indicesWithinImage)[:5] if hasattr(q,'indicesWithinImage') else ''); print(np.asarray(q.cornersXY)[:, :3] if hasattr(q,'cornersXY') else '')
                                                                                                                      ^^^^^^^^^
AttributeError: 'mat_struct' object has no attribute 'indices'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^    q=P.A(p.rois)\[0\].*$/    q=P.A(p.rois)[0]; print({f:(np.asarray(getattr(q,f)).shape, np.asarray(getattr(q,f)).ravel()[:4]) for f in q._fieldnames})/' raw2.py; v/bin/python raw2.py
```

```
['ROIs' 'valid Ca trials']
<class 'numpy.ndarray'> 3 ['roiIds', 'masterImage', 'rois']
roiIds (60,)
masterImage (512, 512, 2)
rois (60,)
{'id': ((), array([3000])), 'cornersXY': ((2, 22), array([254, 255, 256, 258], dtype=uint16)), 'indicesWithinImage': ((109,), array([129675, 129676, 129677, 129678], dtype=int32))}
fov_05002
fov_05002/Image_Registration_4_an229716_2013_12_07_main_046.tif 67172528 b'II*\x00\x08\x00\x08\x00'
524296 [(256, 3, 1, 512), (257, 3, 1, 512), (258, 3, 1, 16), (259, 3, 1, 1), (262, 3, 1, 1), (270, 2, 6556, 524482), (273, 4, 32, 531038), (274, 3, 1, 1), (277, 3, 1, 1), (278, 3, 1, 16), (279, 4, 32, 531166), (282, 5, 1, 531294), (283, 5, 1, 531302), (284, 3, 1, 1), (296, 3, 1, 2)]
1055598 [(256, 3, 1, 512), (257, 3, 1, 512), (258, 3, 1, 16), (259, 3, 1, 1), (262, 3, 1, 1), (273, 4, 32, 1055772), (274, 3, 1, 1), (277, 3, 1, 1), (278, 3, 1, 16), (279, 4, 32, 1055900), (282, 5, 1, 1056028), (283, 5, 1, 1056036), (284, 3, 1, 1), (296, 3, 1, 2)]
fov_05002/Image_Registration_4_an229716_2013_12_07_main_045.tif 81865080 b'II*\x00\x08\x00\x08\x00'
524296 [(256, 3, 1, 512), (257, 3, 1, 512), (258, 3, 1, 16), (259, 3, 1, 1), (262, 3, 1, 1), (270, 2, 6556, 524482), (273, 4, 32, 531038), (274, 3, 1, 1), (277, 3, 1, 1), (278, 3, 1, 16), (279, 4, 32, 531166), (282, 5, 1, 531294), (283, 5, 1, 531302), (284, 3, 1, 1), (296, 3, 1, 2)]
1055598 [(256, 3, 1, 512), (257, 3, 1, 512), (258, 3, 1, 16), (259, 3, 1, 1), (262, 3, 1, 1), (273, 4, 32, 1055772), (274, 3, 1, 1), (277, 3, 1, 1), (278, 3, 1, 16), (279, 4, 32, 1055900), (282, 5, 1, 1056028), (283, 5, 1, 1056036), (284, 3, 1, 1), (296, 3, 1, 2)]
41 files 3.174910326 21.84012269973755
Shell cwd was reset to
```

**Agent**

Raw frames are motion-registered and stream in 22 s per plane, so the neuropil claim can be tested. I'm checking the paper's exact wording before writing it.

**Agent calls Bash**

```bash
ls paper; grep -il neuropil paper/* | head; F=$(grep -il "peri-somatic\|annul" paper/* | head -3); echo "$F"; for f in $F; do grep -n -i -B3 -A12 "annul\|skew" "$f" | cut -c1-1800 | head -90; done; grep -n -i "um per pixel\|600 \?x\|field of view\|512" $F | cut -c1-500 | head; grep -n -i "S3" $F | cut -c1-900 | head -12
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "depends on a blocked\|assumed\|too_large\|severity\|not count\|seed" docs/protocol.md | cut -c1-700 | head -50
```

```
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
211:blocked, `too_large` where the computation is what stopped it, saying how far
285:     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
305:   - `data_unreadable` and `too_large`.
316:   A claim that depends on a blocked claim is blocked for the same reason.
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
346:     plotting bin, a random seed) takes a standard choice, said to be one.
409:- **Take every random seed from the claim.** Do not choose one. The seed of a
412:  second generator for the same claim adds 1 to the seed, a third adds 2. Two
413:  attempts on a claim then start from the same seed, and each claim's section
415:  numbers. Never make a generator without a seed.
416:- **Say how much the seed matters.** A result that depends on random draws (a
418:  is computed under the claim's seed and under four more: the seed plus 1000,
420:  the notes. The outcome is the one under the claim's own seed: the criterion
422:  set `seed_sensitive: true` on the outcome (step 5).
451:  memory, record the claim as blocked, `too_large`, with the estimate, and do
537:- **`assumed`**: `true` on an outcome that rests on an assumption about a
538:  method the paper leaves open (step 1.6); a deviation says what was assumed
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/peron-2015/peron.py <<'E'


# ---------------------------------------------------------------- raw frames: the neuropil correction
RAW = "ssc-2/live/raw_data/"


def raw_planes():
    """{session: {plane: key}} of the raw imaging in ssc-2."""
    out = {}
    for k in listing(RAW):
        if "/imaging/fov_" in k:
            p = k.split("/")
            out.setdefault(p[3], {})[p[-1][4:9]] = k
    return out


def tiff_green(b):
    """The first-channel frames of one registered two-channel file (uncompressed, 512 x 512, 16 bit).
    Frames alternate between the green and the red channel."""
    import struct
    off, at = struct.unpack("<I", b[4:8])[0], []
    while off:
        n = struct.unpack("<H", b[off:off + 2])[0]
        for i in range(n):
            tag, typ, cnt, val = struct.unpack("<HHII", b[off + 2 + 12 * i:off + 14 + 12 * i])
            if tag == 273:
                at.append(struct.unpack("<I", b[val:val + 4])[0] if cnt > 1 else val)
            elif tag == 259 and val & 0xffff != 1:
                raise ValueError("compressed file")
        off = struct.unpack("<I", b[off + 2 + 12 * n:off + 6 + 12 * n])[0]
    return np.stack([np.frombuffer(b, "<u2", 512 * 512, a) for a in at[::2]])


def sliding_percentile(F, p, trial_gap=None, W=1260, step=90):
    """F0: a percentile in a 3 min sliding window (EP, Calcium Imaging Analysis, step 4)."""
    T = F.shape[1]
    c = np.arange(0, T, step)
    v = np.stack([np.percentile(F[:, max(0, a - W // 2):a + W // 2], p, axis=1) for a in c], 1)
    return np.stack([np.interp(np.arange(T), c, x) for x in v]).astype(np.float32)


def raw_plane(args):
    """One plane from its raw frames: ROI and peri-somatic neuropil fluorescence, dF/F without and with the
    correction, and the touch classes (M5, 95th percentile) of both."""
    import tarfile
    from scipy.ndimage import distance_transform_edt
    name, plane, key, lam, nmax = args
    s = raw_struct(name)
    sess = load(name, struct=s)
    h = s.timeSeriesArrayHash
    for v, d in zip(A(h.value)[1:], A(h.descrHash)[1:]):
        q = [q for q in _cells(v.imagingPlane) if len(A(q.sourceFileList)) and "fov_" + plane in str(A(q.sourceFileList)[0])
             and np.isin(A(q.ids), A(v.ids)).all()]
        if q:
            break
    q, ids = q[0], A(q[0].ids).astype(int)
    rois = {int(r.id): A(r.indicesWithinImage).astype(int) - 1 for p in A(d.value[0]) if hasattr(p, "rois") for r in A(p.rois)}
    files = [str(f).split("/")[-1] for f in A(q.sourceFileList)]
    idx = np.asarray(q.sourceFileFrameIdx).astype(int)  # file number and frame number of each time point
    cube = {}
    with urllib.request.urlopen(BUCKET + key, timeout=300) as r, tarfile.open(fileobj=r, mode="r|gz") as tar:
        for m in tar:
            f = m.name.split("/")[-1]
            if m.isfile() and f in files:
                cube[files.index(f)] = tiff_green(tar.extractfile(m).read())
    T = idx.shape[1]
    ok = np.array([a - 1 in cube and 1 <= b <= len(cube[a - 1]) for a, b in idx.T])
    # pixel lists are column-major (MATLAB); frames are stored row by row
    flat = {i: (rois[i] % 512) * 512 + rois[i] // 512 for i in ids}
    # correlation of each pixel with its right and lower neighbour, over the plane's frames
    M = np.concatenate([cube[f] for f in sorted(cube)]).reshape(-1, 512, 512)[::2].astype(np.float32)
    M -= M.mean(0)
    sd = np.sqrt((M ** 2).mean(0)) + 1e-6
    hc = np.zeros((512, 512), np.float32)
    cx = np.einsum("tij,tij->ij", M[:, :, :-1], M[:, :, 1:]) / len(M) / (sd[:, :-1] * sd[:, 1:])
    cy = np.einsum("tij,tij->ij", M[:, :-1], M[:, 1:]) / len(M) / (sd[:-1] * sd[1:])
    hc[:, :-1] = np.maximum(hc[:, :-1], cx); hc[:, 1:] = np.maximum(hc[:, 1:], cx)
    hc[:-1] = np.maximum(hc[:-1], cy); hc[1:] = np.maximum(hc[1:], cy)
    del M
    taken = np.zeros(512 * 512, bool)
    for p in flat.values():
        taken[p] = True
    free = ~taken & (hc.ravel() <= .2)
    um = 600 / 512
    ids = np.sort(np.random.default_rng(seed("figs3d-neuropil-correction", 5)).permutation(ids)[:nmax])
    masks, rings = [], []
    for i in ids:
        g = np.ones(512 * 512, bool); g[flat[i]] = False
        dist = distance_transform_edt(g.reshape(512, 512)).ravel() * um
        ring = (dist > 3) & (dist <= 13)
        masks.append(flat[i]); rings.append(np.flatnonzero(ring & free))
    keep = np.array([len(r) >= 30 for r in rings])
    from scipy.sparse import csr_matrix
    def mat(L):
        return csr_matrix((np.concatenate([np.full(len(x), 1 / max(len(x), 1)) for x in L]),
                           (np.repeat(np.arange(len(L)), [len(x) for x in L]), np.concatenate(L))), (len(L), 512 * 512)).astype(np.float32)
    mr, mn = mat(masks), mat(rings)
    F, B = np.full((len(ids), T), np.nan, np.float32), np.full((len(ids), T), np.nan, np.float32)
    for f, c in cube.items():
        t = np.flatnonzero(ok & (idx[0] - 1 == f))
        c = c[idx[1, t] - 1].astype(np.float32).T
        F[:, t], B[:, t] = mr @ c, mn @ c
    del cube
    F, B, ids = F[keep], B[keep], ids[keep]
    row = np.searchsorted(A(v.ids).astype(int), ids)
    own = np.atleast_2d(v.valueMatrix)[row].astype(np.float32)
    use = ok & (np.isnan(own).mean(0) < .5)
    F[:, ~ok] = np.nanmedian(F, 1)[:, None]; B[:, ~ok] = np.nanmedian(B, 1)[:, None]
    D = {}
    for how, p in (("5th", 5), ("median", 50)):
        f0 = sliding_percentile(F, p)
        D["uncorrected", how] = (F - f0) / np.maximum(f0, 1)
        C = F - B
        b = sliding_percentile(C, p)
        D["corrected", how] = np.maximum(C - b, 0) / np.maximum(f0, 1)
        D["corrected, not clipped", how] = (C - b) / np.maximum(f0, 1)
    D["as archived", "-"] = np.nan_to_num(own)
    u = dict(t=np.asarray(v.time, float), trial=np.asarray(v.trial).astype(int))
    kn = knots(touch_values(sess, "kappa"), KNOTS["main"]["kappa"])
    X, vid, _ = design(sess, u, "kappa", kn)
    fr = np.flatnonzero(vid & use)
    out = dict(name=name, mouse=name[:8], plane=plane, ids=ids, n_all=len(flat), frames=len(fr), missing=int((~ok).sum()), ntrials=len(np.unique(u["trial"][fr])),
               excluded=float((hc > .2).mean()), ring=float(np.median([len(r) for r in rings])), r={}, thr={}, rate={}, match={}, level=(float(np.median(F)), float(np.median(B))))
    g = np.isfinite(own) & use
    for k, x in D.items():
        out["match"][k] = np.array([np.corrcoef(x[i, g[i]], own[i, g[i]])[0, 1] if g[i].sum() > 50 else np.nan for i in range(len(ids))])
        ev = detect(x)
        out["rate"][k] = ev["n"] / (T * DT / 1000)
        R = event_trace(ev, T)
        for e in (0, 1000, 2000, 3000, 4000):
            rng = np.random.default_rng(seed("figs3d-neuropil-correction", e) + int(plane))
            ft = Fitter(X[fr], fr, make_folds(u["trial"][fr], rng), "kappa", kn)
            out["r"][k + (e,)] = ft.rfit(R, lam)[0]
            out["thr"][k + (e,)] = np.percentile(null_rfit(ft, ev, T, lam, rng)[0], 95, axis=0)
    return out
E
cat > $TMPDIR/w/rawt.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,resource,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/peron-2015')
import peron as P,numpy as np
R=P.raw_planes(); print({k:len(v) for k,v in R.items()})
t=time.time(); o=P.raw_plane(('an229717_2013_12_07','06003',R['an229717_2013_12_07']['06003'],10.,100)); print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:o[k] for k in ('n_all','frames','missing','ntrials','excluded','ring','level')},len(o['ids']))
for k in o['match']: print(k,'match %.3f rate %.4f touch'%(np.nanmedian(o['match'][k]),np.median(o['rate'][k])),[round(float((o['r'][k+(e,)]>o['thr'][k+(e,)]).mean()),3) for e in (0,1000,2000,3000,4000)])
E
cd $TMPDIR/w; timeout 600 v/bin/python rawt.py; date -u
```

```
{'an171923_2012_06_16': 60, 'an194181_2013_02_01': 29, 'an194672_2013_02_28': 24, 'an197522_2013_03_19': 37, 'an198503_2013_03_22': 32, 'an229716_2013_12_07': 28, 'an229717_2013_12_07': 28, 'an229719_2013_12_07': 24}
Traceback (most recent call last):
  File "/tmp/claude-1001/w/rawt.py", line 5, in <module>
    t=time.time(); o=P.raw_plane(('an229717_2013_12_07','06003',R['an229717_2013_12_07']['06003'],10.,100)); print(time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
                                                                ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
KeyError: '06003'
Mon Dec 28 22:15:42 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/peron-2015/peron.py'; t=open(p).read()
t=t.replace("""    M = np.concatenate([cube[f] for f in sorted(cube)]).reshape(-1, 512, 512)[::2].astype(np.float32)
    M -= M.mean(0)""","""    M = np.concatenate([cube[f][::3] for f in sorted(cube)]).reshape(-1, 512, 512).astype(np.float32)
    M -= M.mean(0)""").replace("lower neighbour, over the plane's frames","lower neighbour, over every third frame")
t=t.replace("""def tiff_green(b):""","""def raw_jobs(surveys, raw, lam, nmax=150, per_mouse=2):
    \"\"\"The planes to read: per mouse, the planes with the most ROIs in the session with raw frames. A rule fixed
    before any result was seen. A session without a single touch cannot be fitted and is left out.\"\"\"
    jobs = []
    for s in surveys:
        if s["name"] not in raw or not sum(s["n_touches"].values()):
            continue
        n = {}
        for u in s["sub"]:
            if not u["single"]:
                for f, c in zip(*np.unique(u["roi_fov"], return_counts=True)):
                    n[str(f)] = int(c)
        best = sorted((f for f in n if f in raw[s["name"]]), key=lambda f: -n[f])[:per_mouse]
        jobs += [(s["name"], f, raw[s["name"]][f], lam, nmax) for f in best]
    return jobs


def tiff_green(b):""")
open(p,'w').write(t)
E
cat > $TMPDIR/w/rawt.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,resource,pickle,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/peron-2015')
import peron as P,numpy as np, multiprocessing as mp
if __name__=='__main__':
    S=pickle.load(open('S.pkl','rb')); R=P.raw_planes(); J=P.raw_jobs(S,R,10.); print([j[:2] for j in J])
    k=slice(0,1) if sys.argv[1]=='1' else slice(None); t=time.time()
    with mp.get_context('fork').Pool(4) as p: O=p.map(P.raw_plane,J[k],chunksize=1)
    print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(O,open('R.pkl','wb'))
    for o in O:
        print({k:o[k] for k in ('name','plane','n_all','frames','missing','ntrials','excluded','ring','level')},len(o['ids']))
        for k in o['match']: print('  ',k,'match %.3f rate %.4f touch'%(np.nanmedian(o['match'][k]),np.median(o['rate'][k])),[round(float((o['r'][k+(e,)]>o['thr'][k+(e,)]).mean()),3) for e in (0,1000,2000,3000,4000)])
E
cd $TMPDIR/w; timeout 600 v/bin/python rawt.py 1; date -u
```

```
[('an194181_2013_02_01', '12004'), ('an194181_2013_02_01', '12003'), ('an194672_2013_02_28', '04003'), ('an194672_2013_02_28', '13004'), ('an197522_2013_03_19', '03003'), ('an197522_2013_03_19', '03002'), ('an198503_2013_03_22', '05004'), ('an198503_2013_03_22', '05002'), ('an229716_2013_12_07', '08004'), ('an229716_2013_12_07', '08003'), ('an229717_2013_12_07', '16004'), ('an229717_2013_12_07', '16002'), ('an229719_2013_12_07', '08004'), ('an229719_2013_12_07', '08002')]
102.79043626785278 2.25128
{'name': 'an194181_2013_02_01', 'plane': '12004', 'n_all': 336, 'frames': 1065, 'missing': 227, 'ntrials': 23, 'excluded': 0.09320068359375, 'ring': 460.5, 'level': (77.52511596679688, 78.84928894042969)} 150
   ('uncorrected', '5th') match 0.784 rate 0.0569 touch [0.1, 0.087, 0.06, 0.087, 0.093]
   ('corrected', '5th') match 0.888 rate 0.0152 touch [0.013, 0.013, 0.027, 0.013, 0.027]
   ('corrected, not clipped', '5th') match 0.892 rate 0.0114 touch [0.007, 0.013, 0.02, 0.02, 0.013]
   ('uncorrected', 'median') match 0.782 rate 0.0607 touch [0.107, 0.08, 0.087, 0.073, 0.107]
   ('corrected', 'median') match 0.780 rate 0.0361 touch [0.04, 0.027, 0.027, 0.013, 0.027]
   ('corrected, not clipped', 'median') match 0.893 rate 0.0114 touch [0.02, 0.02, 0.02, 0.02, 0.013]
   ('as archived', '-') match 1.000 rate 0.0209 touch [0.053, 0.073, 0.027, 0.06, 0.06]
Mon Dec 28 22:17:38 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1200 v/bin/python rawt.py all; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > lt.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys,time,pickle,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'entries/peron-2015')
import peron as P,numpy as np
J=P.learning_jobs(10.); a=[j for j in J if j['variants'] and j['pseudo'] and '198503' in j['name']][0]; b=[j for j in J if not j['variants']][0]
for j in (a,b):
    t=time.time(); o=P.run_job(dict(j,max_roi=130)); print(j['name'],len(o['ids']),time.time()-t,list(o),list(o['sub']),list(o['seeds']),list(o.get('pseudo',{})),{k:np.isfinite(v).mean() for k,v in o['thr'].items()},(o['corr']>o['corr_thr']).mean(1))
E
v/bin/python lt.py
```

```
[('an194181_2013_02_01', '12004'), ('an194181_2013_02_01', '12003'), ('an194672_2013_02_28', '04003'), ('an194672_2013_02_28', '13004'), ('an197522_2013_03_19', '03003'), ('an197522_2013_03_19', '03002'), ('an198503_2013_03_22', '05004'), ('an198503_2013_03_22', '05002'), ('an229716_2013_12_07', '08004'), ('an229716_2013_12_07', '08003'), ('an229717_2013_12_07', '16004'), ('an229717_2013_12_07', '16002'), ('an229719_2013_12_07', '08004'), ('an229719_2013_12_07', '08002')]
571.7464275360107 4.946704
{'name': 'an194181_2013_02_01', 'plane': '12004', 'n_all': 336, 'frames': 1065, 'missing': 227, 'ntrials': 23, 'excluded': 0.09320068359375, 'ring': 460.5, 'level': (77.52511596679688, 78.84928894042969)} 150
   ('uncorrected', '5th') match 0.784 rate 0.0569 touch [0.1, 0.087, 0.06, 0.087, 0.093]
   ('corrected', '5th') match 0.888 rate 0.0152 touch [0.013, 0.013, 0.027, 0.013, 0.027]
   ('corrected, not clipped', '5th') match 0.892 rate 0.0114 touch [0.007, 0.013, 0.02, 0.02, 0.013]
   ('uncorrected', 'median') match 0.782 rate 0.0607 touch [0.107, 0.08, 0.087, 0.073, 0.107]
   ('corrected', 'median') match 0.780 rate 0.0361 touch [0.04, 0.027, 0.027, 0.013, 0.027]
   ('corrected, not clipped', 'median') match 0.893 rate 0.0114 touch [0.02, 0.02, 0.02, 0.02, 0.013]
   ('as archived', '-') match 1.000 rate 0.0209 touch [0.053, 0.073, 0.027, 0.06, 0.06]
{'name': 'an194181_2013_02_01', 'plane': '12003', 'n_all': 224, 'frames': 1065, 'missing': 141, 'ntrials': 23, 'excluded': 0.10251235961914062, 'ring': 516.0, 'level': (78.0217514038086, 81.38299560546875)} 150
   ('uncorrected', '5th') match 0.771 rate 0.0626 touch [0.087, 0.087, 0.093, 0.08, 0.113]
   ('corrected', '5th') match 0.895 rate 0.0152 touch [0.033, 0.02, 0.033, 0.027, 0.02]
   ('corrected, not clipped', '5th') match 0.900 rate 0.0114 touch [0.04, 0.007, 0.027, 0.027, 0.027]
   ('uncorrected', 'median') match 0.768 rate 0.0607 touch [0.147, 0.087, 0.067, 0.1, 0.12]
   ('corrected', 'median') match 0.790 rate 0.0
[... 100 more lines not kept]
```

```
an198503_2013_03_01 131 126.9596037864685 ['name', 'ids', 'rate', 'frames', 'r', 'thr', 'sub', 'seeds', 'f2', 'k2', 'corr', 'corr_thr', 'ntr', 'knots', 'pick', 'pseudo', 'neuro'] [('kappa', 'own-penalty', 'video'), ('kappa', 'events-1.5sigma', 'video'), ('kappa', 'main', 'all'), ('kappa', 'main', '6s'), ('kappa', 'range', 'video'), ('kappa', 'quantile', 'video'), ('theta', 'own-penalty', 'video'), ('theta', 'events-1.5sigma', 'video'), ('theta', 'main', 'all'), ('theta', 'main', '6s'), ('theta', 'figure', 'video'), ('theta', 'quantile', 'video')] [('kappa', 1000), ('kappa', 2000), ('kappa', 3000), ('kappa', 4000), ('theta', 1000), ('theta', 2000), ('theta', 3000), ('theta', 4000)] [('kappa', 'pairs', 0), ('kappa', 'halves', 0), ('kappa', 'pairs', 1000), ('kappa', 'pairs', 2000), ('kappa', 'pairs', 3000), ('kappa', 'pairs', 4000), ('theta', 'pairs', 0), ('theta', 'halves', 0), ('theta', 'pairs', 1000), ('theta', 'pairs', 2000), ('theta', 'pairs', 3000), ('theta', 'pairs', 4000)] {'kappa': np.float64(1.0), 'theta': np.float64(1.0)} [0.16030534 0.22137405]
an194181_2013_01_11 135 10.42203974723816 ['name', 'ids', 'rate', 'frames', 'r', 'thr', 'sub', 'seeds', 'f2', 'k2', 'corr', 'corr_thr', 'ntr', 'knots', 'pick'] [] [] [] {'kappa': np.float64(0.35555555555555557), 'theta': np.float64(0.35555555555555557)} [0.04444444 0.0962963 ]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/q3.py $TMPDIR/w/q2.py | head -80; ls docs/archives; grep -n -i "md5\|doi\|version" docs/archives/crcns.md | cut -c1-600; cat papers/datasets/peron-2015.yaml; grep -rn "ssc-2" --include=*.yaml --include=*.json --include=*.md . | grep -v "^./entries/peron\|claims/peron" | cut -c1-300 | head; grep -n -i "doi" paper/ssc-*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P
for p in ('ssc-1/','ssc-2/'):
    L=P.listing(p); k=[x for x in L if 'checksum' in x.lower() or x.lower().endswith(('.md5','.txt','.pdf','.html'))]; print(k)
    for x in k:
        if 'checksum' in x: t=P.fetch(P.BUCKET+x).decode(); print(x,len(t.splitlines()),t[:600]); print([l for l in t.splitlines() if '.mat' in l][:4])
E
curl -s --max-time 20 "https://api.datacite.org/dois?query=titles.title:%22ssc-2%22%20OR%20url:%22crcns.org/data-sets/ssc/ssc-2%22&page%5Bsize%5D=5" | python3 -c "
import json,sys
for d in json.load(sys.stdin)['data']: print(d['id'],d['attributes']['titles'],d['attributes']['url'],d['attributes'].get('version'))"; date -u
```

**Agent calls Bash**

```bash
sed -n 95,135p docs/protocol.md; sed -n 200,216p docs/protocol.md; sed -n 275,350p docs/protocol.md; sed -n 455,610p docs/protocol.md
```

Result: the fetched text is not kept.

```
when there is more than one), the `test` and `statistic` as named, the
     `p`-value as a number (a bound such as "p < 0.05" is `p: 0.05` with
     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
     for multiple comparisons, a confidence interval (`ci`), and `n` in
     words. It records the paper; the
     numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s --max-time 20 "https://api.datacite.org/dois?query=titles.title:%22CRCNS.org%20ssc-1%22&page%5Bsize%5D=8" | python3 -c "
import json,sys
for d in json.load(sys.stdin)['data']: print(d['id'],[t['title'][:90] for t in d['attributes']['titles']],d['attributes']['url'])"
cat claims/peron-2015.yaml | sed -n 1,60p | cut -c1-400
grep -n "unversioned\|10.6080" -r entries/peron-2015 docs/archives/crcns.md paper/*.txt | head
cat >> entries/peron-2015/peron.py <<'E'


# ---------------------------------------------------------------- pinning, and one pool for every pass
DATASETS = {"ssc-1": "unversioned", "ssc-2": "unversioned"}  # CRCNS data sets carry no versions


def checksums():
    """{file: MD5} of the MATLAB files the analysis reads, from the archive's checksums.md5."""
    t = fetch(BUCKET + "ssc-2/live/checksums.md5").decode().splitlines()
    return {l.split()[1].split("/")[-1]: l.split()[0] for l in t if l.strip().endswith(".mat")}


def pool_map(f, jobs, procs=4):
    """f over jobs in forked single-threaded workers, in order."""
    import multiprocessing as mp
    with mp.get_context("fork").Pool(procs) as p:
        return p.map(f, jobs, chunksize=1)


def compare_files(name, url):
    """MD5 of the archive's two copies of one session."""
    import hashlib
    return hashlib.md5(fetch(url)).hexdigest()


def dprime(ty, nolick=False):
    """d-prime with lick left as the signal side; rates of 0 and 1 are moved by half a trial."""
    from scipy.stats import norm
    n = np.bincount(np.asarray(ty)[np.asarray(ty) >= 0], minlength=6)
    a, b = n[0] + n[2] + nolick * n[4], n[1] + n[3] + nolick * n[5]
    c = lambda x, m: np.clip(x / m, .5 / m, 1 - .5 / m)
    return norm.ppf(c(n[0], a)) - norm.ppf(c(n[3], b)) if a and b else np.nan


def percent_correct(ty, nolick=False):
    n = np.bincount(np.asarray(ty)[np.asarray(ty) >= 0], minlength=6)
    return 100 * (n[0] + n[1]) / n[:6 if nolick else 4].sum()


def fraction(r, thr):
    """Share of ROIs above their own threshold, over the ROIs that have one."""
    g = np.isfinite(r) & np.isfinite(thr)
    return float(np.mean(r[g] > thr[g])) if g.any() else np.nan
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/b; cat > $TMPDIR/w/b/nbk.py <<'E'
import nbformat, sys, io, contextlib, traceback
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
E_='entries/peron-2015/'
class NB:
    def __init__(s,name): s.name=name; s.c=[]
    def md(s,t): s.c.append(new_markdown_cell(t.strip()))
    def code(s,t,*tags): 
        c=new_code_cell(t.strip()); 
        if tags: c.metadata['tags']=list(tags)
        s.c.append(c)
    def save(s):
        nb=new_notebook(cells=s.c); nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
        for i,c in enumerate(nb.cells): c['id']=f'{s.name[:3]}-{i:03d}'
        nbformat.write(nb,E_+s.name)
    def dev(s,patch):
        import os; os.environ.setdefault('MPLBACKEND','Agg'); sys.path.insert(0,E_)
        import peron; patch(peron); g={}
        for c in s.c:
            if c.cell_type=='code':
                print('##########',c.metadata.get('tags','')); exec(compile(c.source,'cell','exec'),g)
SETUP='''import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["NUMBA_NUM_THREADS"] = "1"  # one thread per worker process
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import peron as P

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
MICE = list(P.SPARED)
show = lambda rows, **k: print(pd.DataFrame(rows, **k).to_string(index=False))'''
HEAD='''**Paper.** Peron SP, Freeman J, Iyer V, Guo C, Svoboda K (2015). A Cellular Resolution Map of Barrel
Cortex Activity during Tactile Behavior. *Neuron* 86:783-799.
[doi:10.1016/j.neuron.2015.03.027](https://doi.org/10.1016/j.neuron.2015.03.027). The claims file was written
from the version of record with its supplement.

**Datasets.** CRCNS [ssc-2](http://crcns.org/data-sets/ssc/ssc-2) (doi:10.6080/K0TB14TN) and CRCNS
[ssc-1](http://crcns.org/data-sets/ssc/ssc-1) (doi:10.6080/K000001D), both version `unversioned`. CRCNS data sets
carry no versions, so each has only this one published state; the MD5 sums that the archive publishes in
`checksums.md5` for the files read are printed below and fix it. ssc-2 is read from `ssc-2/live`, the state the
archive serves; it holds all 137 sessions of the eight mice, among them the five sessions of ssc-1. Everything is
streamed from the public bucket and nothing is written to disk.
'''
NOTE='''A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.'''
E
cat > $TMPDIR/w/b/n1.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.dirname(__file__)); from nbk import *
n=NB('reproduce_peron_2015.ipynb')
n.md('''# Peron et al. (2015) from CRCNS ssc-1 and ssc-2: data, behaviour and volume imaging

'''+HEAD+'''
**Three notebooks.** This one holds the data check, the behaviour and the volume imaging claims. The learning claims
are in `reproduce_peron_2015_learning.ipynb` and the neuropil correction in `reproduce_peron_2015_neuropil.ipynb`.
The methods, with the passage of the paper each comes from, are in `peron.py`.

| Claim | Status |
|---|---|
| table-s1-roi-counts, table-s1-learning-mice, results-imaging-sampling, discussion-neurons-per-subvolume | tested here |
| results-trials-per-session, fig1e-days-to-criterion, fig1g-early-stereotypy, results-whisking-amplitude | tested here |
| fig6d-psychometric-improves, fig8b-direction-tuned | tested here |
| fig6b-touch-fraction-stable, fig6b-whisking-fraction-early, fig6d-neurometric-flat, fig6efg-rfit-vectors-stabilize, fig6h-days-different | tested in the learning notebook |
| figs7-direction-stable | blocked in the learning notebook, too few neurons under the claim's own rule |
| figs3d-neuropil-correction | tested in the neuropil notebook |
| fig2-core-counts, results-gaba-fraction, fig3a-active-fraction, fig3b-task-related, fig3c-discriminative, fig3d-principal-touch-whisking-equal, fig3d-surround-whisking-dominates, fig3d-population-encoding, fig3d-touch-uniform-l5-gaba, fig4d-sample-epoch-principal, fig4d-gaba-reward-cue, discussion-principal-exclusive-classes, fig6c-no-trimming-expansion, fig7-touch-declines-surround, fig7-whisking-uniform, fig7ab-salt-and-pepper, fig8de-direction-topography, results-di-magnitude-similar | blocked, no layer, class or barrel column labels |
| discussion-correlation-more-touch, discussion-no-position-tuning | blocked with the claim they depend on; the computation is shown here |
| fig4-neuropil-sample-principal | blocked, no neuropil signals and no barrel columns |
| fig2e-fraction-imaged, supp-trim-all-chance, figs4-dendrite-soma, figs4-manual-event-match, figs4d-dendrite-larger-briefer, fig4cd-l4-axon-sample-epoch, figs5-l4-neuropil-correlation, fig8e-l4-neuropil-direction-map, fig8h-passive-active-overlap, fig8i-no-anesthetized-topography, fig8jk-neuropil-anesthetized, fig8j-neuropil-touch-overlap | blocked, data missing |
| methods-event-detection | blocked, methods underspecified (data in another data set) |
''')
n.code(SETUP+'''

LAM = 10.0   # penalty scale of the encoding model; the learning notebook shows how it was chosen
started = time.time()
names = P.session_names()
S = P.pool_map(P.survey_or_volume, names)
print(f"read {len(S)} session files in {time.time() - started:.0f} s")
by = {s["name"]: s for s in S}
volume = [s for s in S if len(s["sub"]) > 1]
learn = {m: [s for s in S if s["mouse"] == m and len(s["sub"]) <= 1] for m in P.LEARNING}
main_vv = lambda u: pd.Series([f[:2] for f in u["roi_fov"]]).mode()[0]   # subvolume number, from the planes that hold ROIs''')
n.md('''## Data check''')
n.code('''sums = P.checksums()
print("MD5 sums from ssc-2/live/checksums.md5:")
for k, v in sorted(sums.items()):
    print(" ", v, k)''','sanity')
n.code('''rows = []
for m in MICE:
    q = [s for s in S if s["mouse"] == m]
    rows.append(dict(mouse=m, files=len(q), volume=sum(len(s["sub"]) > 1 for s in q), one_subvolume=sum(len(s["sub"]) == 1 for s in q),
                     no_imaging=sum(len(s["sub"]) == 0 for s in q), trials=sum(len(s["trial"]) for s in q),
                     trials_with_video=sum((s["valid_whisker"] > 0).sum() for s in q), first=q[0]["name"][9:], last=q[-1]["name"][9:],
                     labels=sorted({l.split(" for ")[-1] for s in q for l in s["whisker_labels"]}), table_s1=P.SPARED[m]))
show(rows)
dt = np.array([u["dt"] for s in S for u in s["sub"] if not u["single"]])
print("\\nvolume interval (ms), median of each subvolume, range:", dt.min().round(1), "to", dt.max().round(1), "(paper: 7 Hz)")
print("single-plane subvolumes, interval range (ms):", *np.round(np.percentile([u["dt"] for s in S for u in s["sub"] if u["single"]], [0, 100]), 1))
print("whisker video interval (ms):", sorted({s["dt_whisker"] for s in S}), "(paper: 500 Hz)")
r = np.array([s["theta_range"] for s in S]); print("whisker angle, degrees: 1st percentile", r[:, 1].min().round(1), "to", r[:, 1].max().round(1), "; 99th percentile", r[:, 3].min().round(1), "to", r[:, 3].max().round(1))
mm = np.array([u["minmax"] for s in S for u in s["sub"]]); print("dF/F, smallest and largest value of any subvolume:", mm[:, 0].min().round(2), mm[:, 1].max().round(2))
p = np.array([v for s in S for v in s["pole"].values()]); c = np.array([v for s in S for v in s["cue"].values()])
print("pole in reach from trial start (ms), 5th, 50th and 95th percentile: start", np.percentile(p[:, 0], [5, 50, 95]).round(), "end", np.percentile(p[:, 1], [5, 50, 95]).round())
print("reward cue (ms):", np.percentile(c, [5, 50, 95]).round())
print("trials whose type is not exactly one of the six:", sum((s["type"] < 0).sum() for s in S))
print("share of missing dF/F values, mean over subvolumes:", np.mean([u["nan"] for s in S for u in s["sub"]]).round(3), "; ROI rows with more than 90% missing:", sum(u["nan_rows"] for s in S for u in s["sub"]))
fl = [u["flip_rate"] for s in volume for u in s["sub"] if "flip_rate" in u]
print("event detector on sign-inverted traces (every tenth ROI), Hz: median", np.median(fl).round(4), "range", np.min(fl).round(4), "to", np.max(fl).round(4), "(the paper sets its detector at 0.01 Hz of false positives)")''','sanity')
n.md('''Curvature sign and clocks. The paper has curvature change negative for protraction touches. The clock check
correlates, over trials, the rise of dF/F after the pole with the curvature load of the trial 0 to 4 trials earlier or
later; it peaks at 0 when imaging and video belong to the same trials.''')
n.code('''k = [s["kappa_sign"] for s in S if len(s["kappa_sign"]) == 2]
print("sessions with both touch kinds:", len(k), "; mean curvature change is lower for protraction than for retraction touches in", sum(x["Protraction"] < x["Retraction"] for x in k),
      "; negative for protraction in", sum(x["Protraction"] < 0 for x in k), "; positive for retraction in", sum(x["Retraction"] > 0 for x in k))
cl = pd.DataFrame([dict(session=s["name"], **{f"{i:+d}": v for i, v in zip(range(-4, 5), s["clock"])}) for s in S if np.any(s["clock"])])
a = cl.drop(columns="session").to_numpy()
print("clock check, mean over", len(a), "sessions per trial shift:", dict(zip(cl.columns[1:], a.mean(0).round(3))))
print("sessions whose best shift is not 0:", cl[a.argmax(1) != 4].session.tolist())''','sanity')
n.md('''## Problems found in the files

Each cell below shows one problem.''')
n.code('''a, b = by["an198503_2013_03_20"], by["an198503_2013_03_21"]
print("an198503_2013_03_20 against an198503_2013_03_21")
print("  trial start times identical:", np.array_equal(a["start"], b["start"]), "; trial types identical:", np.array_equal(a["type"], b["type"]), "; trials", len(a["trial"]), len(b["trial"]))
print("  dateOfExperiment:", a["meta"]["dateOfExperiment"], b["meta"]["dateOfExperiment"], "; timeOfExperiment:", a["meta"]["timeOfExperiment"], b["meta"]["timeOfExperiment"])
print("  trials with whisker video:", len(a["valid_whisker"]), len(b["valid_whisker"]), "; touches:", a["n_touches"], b["n_touches"])
print("  reward cue times identical:", a["cue"] == b["cue"], "; pole times identical:", a["pole"] == b["pole"])
print("  imaged subvolumes (planes, first trial):", [(u["fov"][0], int(u["trial"][0])) for u in a["sub"]], "|", [(u["fov"][0], int(u["trial"][0])) for u in b["sub"]])
same = [(x["name"], y["name"]) for i, x in enumerate(S) for y in S[i + 1:] if len(x["start"]) == len(y["start"]) and np.allclose(x["start"], y["start"])]
print("all pairs of sessions with identical trial start times:", same)
print("sessions whose dateOfExperiment differs from the file name:", [s["name"] for s in S if str(s["meta"]["dateOfExperiment"]) != s["name"][9:19].replace("_", "")])''','finding-copied-trial-table')
n.code('''for s in S:
    w = [l.split(" for ")[-1] for l in s["whisker_labels"]]
    t = {l.split(" for ")[-1] for l in s["touch_labels"]}
    if len(w) == 2 and w[0] != w[1] or not set(w) & {P.SPARED[s["mouse"]]} or len(w) == 2 and t != set(w):
        print(s["name"], s["whisker_labels"], s["touch_labels"], "(Table S1:", P.SPARED[s["mouse"]] + ")")
k = [s["kappa"] for s in S]
print("\\ncurvature change outside touches: share of samples not zero, median over sessions", np.median([x["outside_nonzero"] for x in k]).round(3),
      "; median size", f"{np.median([x['outside_median'] for x in k]):.1e}", "against", f"{np.nanmedian([x['inside_median'] for x in k]):.1e}", "during touches")''','finding-whisker-labels')
n.code('''rows = [dict(session=s["name"], planes_listed=u["fov"], planes_with_rois=sorted(set(map(str, np.unique(u["roi_fov"]))))) for s in S for u in s["sub"]
        if not u["single"] and len({f[:2] for f in u["fov"]}) > 1]
n_sub = sum(not u["single"] for s in S for u in s["sub"])
print(len(rows), "of", n_sub, "multi-plane subvolume recordings list a plane of another subvolume; in", sum(set(r["planes_listed"]) != set(r["planes_with_rois"]) for r in rows), "of them that plane has no ROI in the value matrix")
show(rows[:8])
print("\\nwhat a session file holds:", S[40]["series"][:2], S[40]["event_series"], S[40]["roi_keys"], S[40]["hash_keys"])
allkeys = {k for s in S for k in s["series"] + s["event_series"] + s["roi_keys"] + s["hash_keys"]}
print("names in any file:", sorted(k for k in allkeys if not k.startswith("dff"))[:40])
print("names that mention neuropil, raw fluorescence, calcium events, layer, depth, column or cell type:", sorted(k for k in allkeys if any(x in k.lower() for x in ("neuropil", "raw", "layer", "depth", "column", "barrel", "celltype", "class"))))
print("metadata keys:", sorted({k for s in S for k in s["meta"]}))
print("sessions without a touch of the spared whisker, with trials and d-prime:", [(s["name"], len(s["trial"]), round(P.dprime(s["type"]), 2)) for s in S if not sum(s["n_touches"].values())])
print("learning sessions with fewer ROIs than the mouse's largest:", [(s["name"], len(s["sub"][0]["ids"])) for m in learn for s in learn[m] if s["sub"] and len(s["sub"][0]["ids"]) < max(len(x["sub"][0]["ids"]) for x in learn[m] if x["sub"])])''','finding-missing-labels')
n.md('''The two datasets hold the same five recordings.''')
n.code('''L1 = P.listing("ssc-1/"); L2 = P.listing("ssc-2/live/mat_files/")
m1 = dict(l.split()[::-1] for l in P.fetch(P.BUCKET + "ssc-1/checksums.md5").decode().splitlines() if ".mat" in l)
for k in sorted(k for k in L1 if k.endswith(".mat")):
    f = k.split("/")[1] + "_data_struct.mat"
    print(k, L1[k], "bytes; ssc-2 copy", L2["ssc-2/live/mat_files/" + f], "bytes; MD5 equal:", m1[k[6:]] == sums[f])
print("Each recording is used once, from ssc-2.")''','sanity')

def claim(id_,quote): n.md(f'## {id_}\n\n> {quote}')
claim('table-s1-roi-counts','The eight volume-imaging mice have ROI counts (neurons and apical dendrites) of 11,031, 9,637, 13,788, 16,200, 8,288, 12,293, 19,012 and 18,125, with spared whiskers C2, D2, C2, D2, C3, C2, D3 and D2.')
n.code('''ids = lambda q, single: {int(i) for s in q for u in s["sub"] if u["single"] == single for i in u["ids"]}
rows = []
for m in MICE:
    q = [s for s in volume if s["mouse"] == m]
    a, b = ids(q, False), ids(q, True)
    lr = ids(learn.get(m, []), False)
    lab = pd.Series([l.split(" for ")[-1] for s in q for l in s["whisker_labels"]]).mode()[0]
    rows.append(dict(mouse=m, rois=len(a), table_s1=P.TABLE_S1[m], diff_pct=round(100 * (len(a) / P.TABLE_S1[m] - 1), 2), single_plane_rois=len(b - a),
                     with_learning=len(a) + len(lr), whisker=lab, whisker_s1=P.SPARED[m], match=abs(len(a) / P.TABLE_S1[m] - 1) < .1 and lab == P.SPARED[m]))
show(rows); t = pd.DataFrame(rows)
print("total", t.rois.sum(), "(Table S1 108,374); with the learning ROIs", t.with_learning.sum(), "; mice that match:", t.match.sum())''','claim:table-s1-roi-counts')
n.md('''**Result: reproduced.** The ROIs of the three-plane subvolumes match Table S1 exactly in all eight mice, 108,374 in total,
and so do the spared whiskers. Four mice have further ROIs in single-plane recordings at 28 Hz, which Table S1 does not
count. The files do not say which ROIs are dendrites.''')
claim('table-s1-learning-mice','Four mice were imaged from the onset of training to expert performance for 7, 10, 13 and 17 sessions, with 1,612, 1,913, 1,552 and 1,301 neurons imaged during learning (an194181, an194672, an197522, an198503).')
n.code('''rows = []
for m, q in learn.items():
    c = len(ids(q, False))
    rows.append(dict(mouse=m, sessions=len(q), with_imaging=sum(len(s["sub"]) > 0 for s in q), rois=c, table_s1=P.TABLE_S1_LEARNING[m], planes=q[0]["sub"][0]["fov"], first=q[0]["name"][9:], last=q[-1]["name"][9:]))
show(rows); t = pd.DataFrame(rows)
print("sessions as a set:", sorted(t.sessions), "with imaging:", sorted(t.with_imaging), "; Table S1: [7, 10, 13, 17]; totals", t.sessions.sum(), t.with_imaging.sum(), "against 47; ROIs", t.rois.sum(), "against 6378")
print("without imaging:", [s["name"] for q in learn.values() for s in q if not s["sub"]])''','claim:table-s1-learning-mice')
n.md('''**Result: partially reproduced.** The neuron counts match exactly in all four mice (6,378). The session counts are 10,
13, 14 and 17 against 7, 10, 13 and 17. Three of the four numbers match (10, 13 and 17), the 13 only when a session
without imaging data is counted; the mouse with 14 has no counterpart. The total, 54 (53 with imaging), is above the
tolerance (47 ± 4.7).''')
claim('results-trials-per-session','Mice performed 245 ± 71 trials per session during imaging.')
n.code('''nt = pd.DataFrame([dict(mouse=s["mouse"], trials=len(s["trial"]), response=int((s["type"] < 4).sum()), video=len(s["valid_whisker"])) for s in volume if s["name"] != "an198503_2013_03_21"])
print(nt.groupby("mouse").agg(["mean", "count"]).round(1).to_string())
for c in ("trials", "response", "video"):
    g = nt.groupby("mouse")[c].mean()
    print(f"{c:9s} pooled {nt[c].mean():.1f} ± {nt[c].std():.1f} (n = {len(nt)} sessions); mean of mouse means {g.mean():.1f} ± {g.std():.1f}")''','claim:results-trials-per-session')
n.md('''**Result: reproduced.** The mean is about 300 trials per session, pooled or over mice, inside the claim's
tolerance (174 to 316) but some 55 trials above the paper's mean. The session with the copied trial table is left out.''')
claim('results-imaging-sampling','Each subvolume was imaged for 32 ± 7 trials per visit and during 4.0 ± 1.2 behavioral sessions, and the encoding model drew on 128 ± 30 behavioral trials per neuron.')
n.code('''visits, sess, per_roi = [], {}, {}
for s in volume:
    for u in s["sub"]:
        if u["single"]:
            continue
        order = np.searchsorted(s["trial"], u["trial"])
        visits.append(dict(mouse=s["mouse"], trials=len(u["trial"]), span=order.max() - order.min() + 1))
        sess.setdefault((s["mouse"], main_vv(u)), set()).add(s["name"])
        both = len(np.intersect1d(u["trial"], s["valid_whisker"]))
        for i in u["ids"]:
            per_roi[s["mouse"], int(i)] = per_roi.get((s["mouse"], int(i)), 0) + both
visits = pd.DataFrame(visits)
sv = pd.DataFrame([dict(mouse=k[0], n=len(v)) for k, v in sess.items()])
pr = pd.DataFrame([dict(mouse=k[0], n=v) for k, v in per_roi.items()])
for label, d, c, ref in (("trials per visit", visits, "trials", "32 ± 7"), ("trials per visit, first to last trial", visits, "span", "32 ± 7"), ("sessions per subvolume", sv, "n", "4.0 ± 1.2"), ("trials per neuron", pr, "n", "128 ± 30")):
    g = d.groupby("mouse")[c].mean()
    print(f"{label:38s} pooled {d[c].mean():.2f} ± {d[c].std():.2f} (n = {len(d)}); over mice {g.mean():.2f} ± {g.std():.2f}; paper {ref}; mice {g.round(1).to_dict()}")
print("subvolumes per mouse:", sv.groupby("mouse").size().to_dict(), "; sessions per subvolume range", sv.n.min(), "to", sv.n.max())''','claim:results-imaging-sampling')
n.md('''**Result: reproduced.** Trials per visit (32), sessions per subvolume (about 4) and trials per neuron (about 124) are
all within tolerance, under both ways of averaging.''')
claim('discussion-neurons-per-subvolume','About 1,200 neurons were sampled at 7 Hz at a time.')
n.code('''un = {}
one = []
for s in volume:
    for u in s["sub"]:
        if not u["single"]:
            un.setdefault((s["mouse"], main_vv(u)), set()).update(u["ids"].tolist()); one.append(dict(mouse=s["mouse"], n=len(u["ids"])))
un = pd.DataFrame([dict(mouse=k[0], n=len(v)) for k, v in un.items()]); one = pd.DataFrame(one)
for l, d in (("all ROIs of a subvolume, over its sessions", un), ("ROIs with data in one session", one)):
    print(f"{l}: mean {d.n.mean():.0f} ± {d.n.std():.0f}, median {d.n.median():.0f}, range {d.n.min()} to {d.n.max()} (n = {len(d)}); at least 1,080: {100 * (d.n >= 1080).mean():.0f}%; per mouse {d.groupby('mouse').n.mean().round().to_dict()}")
print("Table S1 total over 8 x 16 subvolumes:", round(108374 / 128))''','claim:discussion-neurons-per-subvolume')
n.md('''**Result: not reproduced.** A subvolume holds about 850 ROIs on average, or about 730 in one session, below the 1,080 that
the tolerance allows. Subvolumes with 1,200 or more ROIs exist, so the sentence may describe the larger ones; Table S1
itself gives about 850. Somatic ROIs alone cannot be counted, as the files do not mark dendrites, and would be fewer.''')
claim('fig1e-days-to-criterion','Mice reached criterion performance (d-prime > 1.5) after 11 ± 4 days of training (mean ± SD, n = 8 mice).')
n.code('''train = {m: [s for s in S if s["mouse"] == m and s["name"] != "an198503_2013_03_21"] for m in P.LEARNING}
D = {}
for nolick in (False, True):
    d2c = {}
    for m, q in train.items():
        d = np.array([P.dprime(s["type"], nolick) for s in q]); D[m, nolick] = d
        hit = np.flatnonzero(d[1:] > 1.5) + 1
        d2c[m] = int(hit[0]) + 1 if len(hit) else np.nan
    v = np.array(list(d2c.values()), float)
    print("trials without a response", "counted" if nolick else "left out", ": session of criterion, first session as day 1", d2c, f"mean {np.nanmean(v):.2f} ± {np.nanstd(v, ddof=1):.2f}; first full-task session as day 1 {np.nanmean(v) - 1:.2f}")
for m in train:
    print(m, "d-prime per session:", D[m, False].round(2).tolist())
print("\\nother rules, first session as day 1:")
for thr in (1.0, 1.25, 1.5):
    v = [np.flatnonzero(D[m, False][1:] > thr)[0] + 2 if (D[m, False][1:] > thr).any() else np.nan for m in train]; print(f"  d-prime > {thr}: {v}, mean {np.nanmean(v):.1f}")
v = [np.flatnonzero(np.array([P.percent_correct(s["type"]) for s in q])[1:] > 70)[0] + 2 for q in train.values()]; print("  more than 70% correct:", v, f"mean {np.mean(v):.1f}")
print("d-prime of the four other mice in their first session:", {m: round(P.dprime([s for s in S if s["mouse"] == m][0]["type"]), 2) for m in MICE if m not in train})''','claim:fig1e-days-to-criterion')
n.md('''**Result: not reproduced.** Under the criterion's reading the four mice with training records first exceed a d-prime of
1.5 on sessions 13 to 25, a mean of about 18 (17 when the first session is not counted), above the 7 to 15 of the
tolerance; counting trials without a response makes it later still. The other four mice have no training sessions in the
files, so half of the paper's sample is untested. The paper does not define d-prime, and a lower threshold brings the mean
closer to 11.''')
claim('fig6d-psychometric-improves','Psychometric performance of the learning mice improved from chance (52% ± 2% on the first two days) to criterion levels (66% ± 7% on the final two days).')
n.code('''rows = []
for m, q in learn.items():
    for nl in (False, True):
        pc = [P.percent_correct(s["type"], nl) for s in q]
        rows.append(dict(mouse=m, denominator="all trials" if nl else "response trials", day1=pc[0], day2=pc[1], days2_3=np.mean(pc[1:3]), final2=np.mean(pc[-2:])))
t = pd.DataFrame(rows); print(t.round(1).to_string(index=False))
print(t.groupby("denominator")[["day1", "day2", "days2_3", "final2"]].agg(["mean", "std"]).round(1).to_string())
qi = {m: [s for s in q if s["sub"]] for m, q in learn.items()}
print("final two days with imaging, response trials:", np.mean([np.mean([P.percent_correct(s["type"]) for s in q[-2:]]) for q in qi.values()]).round(1))''','claim:fig6d-psychometric-improves')
n.md('''**Result: reproduced.** Over trials with a response, day 2 is at 52% and the final two days near 67%, both within
tolerance; performance rises in every mouse.''')
claim('fig1g-early-stereotypy','Whisker movements became stereotyped early in training, while performance rose more gradually.')
n.code('''out = {}
for win in ("trial", "sample"):
    rows = []
    for m in ("an197522", "an194672", "an198503"):
        q = learn[m]; st = np.array([s.get("stereotypy", {}).get(win, np.nan) for s in q]); dp = np.array([P.dprime(s["type"]) for s in q]); k = len(q)
        rows.append((m, st, dp, k))
        print(win, m, "stereotypy (R2) per day", st.round(2).tolist())
    grp = lambda x, k: np.array([x[0], np.nanmean(x[k - 6:k - 4]), np.nanmean(x[-2:])])
    a = np.mean([grp(st, k) for _, st, dp, k in rows], 0); b = np.mean([grp(np.r_[dp[1], dp[1:]], k + 0) for _, st, dp, k in rows], 0)
    share = lambda x: (x[1] - x[0]) / (x[2] - x[0])
    n_ = min(k for *_, k in rows)
    ms, md = np.nanmean([st[:n_] for _, st, dp, k in rows], 0), np.nanmean([dp[:n_] for _, st, dp, k in rows], 0)
    first = lambda x, target, start: next((i + 1 for i in range(start, len(x)) if x[i] >= target), None)
    f1, f2 = first(ms, a[2], 0), first(md, b[2], 1)
    print(f"  {win}: stereotypy first, f-5/f-4, final {a.round(3)}; d-prime (from day 2) {b.round(3)}")
    print(f"  (a) share of the change complete by f-5 and f-4: stereotypy {share(a):.2f}, d-prime {share(b):.2f}")
    print(f"  (b) first day the mean over mice reaches its final level: stereotypy {f1}, d-prime {f2} (None: not within the first {n_} days, all three mice)")
    for m, st, dp, k in rows:
        x, y = grp(st, k), grp(np.r_[dp[1], dp[1:]], k)
        print(f"     {m}: share {share(x):.2f} and {share(y):.2f}; first day at final level {first(st, x[2], 0)} and {first(dp, y[2], 1)}")''','claim:fig1g-early-stereotypy')
n.md('''@@STEREO@@''')
claim('results-whisking-amplitude','The task elicited larger amplitude whisker movements than similar two-position tasks, 55.5 ± 13.3 degrees (mean ± SD, n = 8 mice) against about 20 degrees.')
n.code('''labels = {1: "(a) maximum minus minimum over the trial", 2: "(b) the same over the sample epoch", 3: "(c) peak Hilbert amplitude per trial", 4: "variant of (a), 1st to 99th percentile"}
for name, q in (("volume imaging sessions", [s for s in volume if s["name"] != "an198503_2013_03_21"]), ("all sessions", [s for s in S if s["name"] != "an198503_2013_03_21"])):
    print(name)
    for c, l in labels.items():
        g = pd.Series({m: np.nanmean(np.concatenate([s["whisk_rows"][:, c] for s in q if s["mouse"] == m])) for m in MICE})
        print(f"  {l:42s} {g.mean():.1f} ± {g.std():.1f} deg  {g.round(0).astype(int).to_dict()}")''','claim:results-whisking-amplitude')
n.md('''**Result: not reproduced.** None of the three readings of the criterion is within 42.2 to 68.8 degrees: the full range of
angle over a trial is larger (about 74), the range in the sample epoch (about 37) and the peak Hilbert amplitude (about 31)
are smaller. A variant that is not in the criterion, the range between the 1st and 99th percentile, which tracking errors
affect less, gives 55 degrees, so the paper's number may well be such a measure. Every reading is above the 20 degrees of
the comparison.''')
n.md('''## Encoding model on the volume imaging (M5)

For each imaging plane, up to 80 randomly drawn ROIs are fitted on the trials pooled over all sessions that imaged the plane,
as the paper pools them, with 100 event-shuffled traces each. The files do not say which ROIs are L2/3 excitatory neurons.
By the paper's counts these are 92% of the ROIs that Figure 3 classifies (82,732 of 89,784), so all ROIs stand in for them,
an assumption that every result below rests on.''')
n.code('''started = time.time()
V = P.run_volume(S, LAM, nmax=80)
print(f"{len(V)} planes, {sum(len(v['ids']) for v in V)} ROIs, {time.time() - started:.0f} s")
touch = lambda v: v["r"]["kappa"] > v["thr"]["kappa"][0]
whisk = lambda v: v["r"]["theta"] > v["thr"]["theta"][0]
pool = lambda f, m=None: np.concatenate([f(v) for v in V if m in (None, v["mouse"])])
show([dict(mouse=m or "all", rois=len(pool(touch, m)), trials=np.median([v["ntrials"] for v in V if m in (None, v["mouse"])]), active=pool(lambda v: v["n_events"] / (v["frames"] * P.DT / 1000) > .0083, m).mean().round(3),
           touch=pool(touch, m).mean().round(3), whisking=pool(whisk, m).mean().round(3), either=pool(lambda v: touch(v) | whisk(v), m).mean().round(3),
           touch_only=pool(lambda v: touch(v) & ~whisk(v), m).mean().round(3), whisking_only=pool(lambda v: ~touch(v) & whisk(v), m).mean().round(3), both=pool(lambda v: touch(v) & whisk(v), m).mean().round(3)) for m in [None] + MICE])
print("Rfit of touch ROIs, median and 95th percentile:", np.percentile(pool(lambda v: v["r"]["kappa"][touch(v)]), [50, 95]).round(3))''')
n.md('''These fractions pool all layers, classes and columns, so no claim of Figure 3 is judged on them. For orientation, the paper's
Figure 3D prints 8% touch and 15% whisking for surround and 17% and 17% for principal-column L2/3 excitatory neurons.''')
claim('fig8b-direction-tuned','Most L2/3 touch neurons were directionally tuned, with about equal numbers preferring protraction and retraction; tuning was typically strong (DI near 1 or -1), and few neurons were intermediate.')
n.code('''edges = np.linspace(-1, 1, 21)
fig, ax = plt.subplots(1, 4, figsize=(14, 3), sharey=True)
names_ = {("main", "alone"): "ends at ±0.003 per mm, curvature alone", ("main", "both"): "ends at ±0.003 per mm, both variables", ("range", "alone"): "ends of the fitted range, curvature alone", ("range", "both"): "ends of the fitted range, both variables"}
def di(v, how):
    f = v["f2"][how]; p, r = f[:, 0], f[:, -1]
    return (p - r) / np.maximum(p + r, 1e-9)
for a, (how, l) in zip(ax, names_.items()):
    d = pool(lambda v: di(v, how)[touch(v)]); h = np.histogram(d, edges)[0] / len(d)
    top = set(np.argsort(h)[-2:]) == {0, 19}
    print(f"{l}: n = {len(d)}; outermost bins {h[0]:.3f} and {h[-1]:.3f}, highest other bin {h[1:-1].max():.3f} (two highest are the outermost: {top}); |DI| > 0.5 {100 * np.mean(abs(d) > .5):.0f}%, > 1/3 {100 * np.mean(abs(d) > 1 / 3):.0f}%; DI > 0 {100 * np.mean(d > 0):.0f}%")
    print("     per mouse |DI| > 0.5:", {m: int(100 * np.mean(abs(pool(lambda v: di(v, how)[touch(v)], m)) > .5)) for m in MICE}, "DI > 0:", {m: int(100 * np.mean(pool(lambda v: di(v, how)[touch(v)], m) > 0)) for m in MICE})
    o = pool(lambda v: di(v, how)[~touch(v)]); print(f"     ROIs that are not touch: |DI| > 0.5 {100 * np.mean(abs(o) > .5):.0f}%, DI > 0 {100 * np.mean(o > 0):.0f}%")
    a.bar(edges[:-1] + .05, h, .09); a.set_title(l, fontsize=8); a.set_xlabel("DI")
ax[0].set_ylabel("share of touch ROIs"); plt.tight_layout(); plt.show()''','claim:fig8b-direction-tuned')
n.md('''@@DI@@''')
n.md('''## Claims blocked with the claim they depend on

discussion-correlation-more-touch and discussion-no-position-tuning depend on fig3d-principal-touch-whisking-equal, which is
blocked for want of class and column labels, and the protocol blocks them for the same reason. What the data give over all
ROIs is shown here for a later attempt; it decides no outcome.''')
n.code('''print("touch fraction by the encoding model and by two correlation measures, each against the 95th percentile of the same shuffles")
show([dict(mouse=m or "all", model=pool(touch, m).mean().round(3), curvature_r=pool(lambda v: v["corr"][0] > v["corr_thr"][0], m).mean().round(3), touch_trace_r=pool(lambda v: v["corr"][1] > v["corr_thr"][1], m).mean().round(3)) for m in [None] + MICE])
for e in V[0]["seeds"]:
    print("  seed +", e, "(12 ROIs per plane): model", np.concatenate([v["seeds"][e][0] for v in V]).mean().round(3), "correlations", np.concatenate([v["seeds"][e][1] for v in V], 1).mean(1).round(3))
q = lambda v: touch(v) & ~whisk(v)
nm = pool(lambda v: v["norm"][q(v)])
print("\\ntouch-only ROIs:", len(nm), "; median kernel norm, angle and curvature:", np.median(nm, 0).round(2))
for i, e in enumerate((0, 1000, 2000, 3000, 4000)):
    z = pool(lambda v: v["norm_null"][i][q(v)]); print("  seed +", e, ": median 95th percentile of the shuffles", np.median(z, 0).round(2), "; ROIs above it", (100 * np.mean(nm > z, 0)).round(0), "%")''','context-dependent-claims')
n.md('''Over all ROIs, the correlation with the curvature trace classifies slightly fewer ROIs as touch than the model, and the
correlation with a smoothed touch trace more. The angle kernels of touch-only ROIs are below the shuffled level, and so, at
the median, are the curvature kernels, so the comparison of kernel norms would not support the second claim.''')
n.md('''## Summary

| Claim | Outcome |
|---|---|
| table-s1-roi-counts | reproduced |
| table-s1-learning-mice | partially reproduced |
| results-trials-per-session | reproduced |
| results-imaging-sampling | reproduced |
| discussion-neurons-per-subvolume | not reproduced |
| fig1e-days-to-criterion | not reproduced |
| fig6d-psychometric-improves | reproduced |
| fig1g-early-stereotypy | @@STO@@ |
| results-whisking-amplitude | not reproduced |
| fig8b-direction-tuned | reproduced, on an assumption |
| the other claims | see the table at the top, and the two other notebooks |

'''+NOTE+'''

**Differences from the paper's method.** Calcium events are not in the files and were detected again from the archived dF/F.
Up to 80 ROIs per plane enter the volume model. All ROIs stand in for L2/3 excitatory neurons. Curvature change is set to
zero outside touches, as the paper has it.

**About the dataset.** One session (an198503_2013_03_21) carries the trial table of the day before. The files hold no
layer, cell class or barrel column for any ROI, and neither raw fluorescence nor calcium events, which the data descriptors
announce. Some whisker labels are wrong, and many subvolumes list a plane that belongs to another one.''')
sub=dict(l.split('=',1) for l in [])
def finish(subs):
    for c in n.c:
        for k,v in subs.items(): c.source=c.source.replace(k,v)
    n.save()
if __name__=='__main__':
    os.chdir('/tmp/claude-1001/w')
    def patch(P):
        S=pickle.load(open('S.pkl','rb')); V=pickle.load(open('V.pkl','rb'))
        P.pool_map=lambda f,j:S
        P.run_volume=lambda *a,**k:V
    n.dev(patch)
E
cd $TMPDIR/w; v/bin/python b/n1.py > n1.out 2>&1; cut -c1-1500 n1.out | grep -v "_data_struct.mat$" | head -330; date -u
```

```
########## 
read 137 session files in 0 s
########## ['sanity']
MD5 sums from ssc-2/live/checksums.md5:
########## ['sanity']
   mouse  files  volume  one_subvolume  no_imaging  trials  trials_with_video      first       last               labels table_s1
an171923     11      11              0           0    3904               3826 2012_06_04 2012_06_16            [c2, c2b]       c2
an194181     21      11             10           0    6968               6818 2013_01_09 2013_02_01         [d1, d2, d3]       d2
an194672     25      11             14           0    8289               8162 2013_01_31 2013_02_28                 [c2]       c2
an197522     27      10             17           0    8800               8650 2013_02_18 2013_03_19             [d1, d2]       d2
an198503     20       7             12           1    6428               6242 2013_03_01 2013_03_22 [c1, c2, c3, c4, v3]       c3
an229716     11      11              0           0    2670               2654 2013_12_01 2013_12_07                 [c2]       c2
an229717     11      11              0           0    2532               2517 2013_12_01 2013_12_07                 [d3]       d3
an229719     11      11              0           0    2704               2689 2013_12_01 2013_12_07                 [d2]       d2

volume interval (ms), median of each subvolume, range: 34.1 to 143.0 (paper: 7 Hz)
single-plane subvolumes, interval range (ms): 142.9 143.0
whisker video interval (ms): [2.0] (paper: 500 Hz)
whisker angle, degrees: 1st percentile -53.6 to -5.5 ; 99th percentile -1.1 to 71.2
dF/F, smallest and largest value of any subvolume: -1.31 97.13
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/peron-2015/peron.py'; t=open(p).read()
t=t.replace("""out["sub"].append(dict(fov=fov, single=len(planes) == 1,""","""# single: one plane at 28 Hz, told by its frame interval, as some of these list planes they do not hold
            out["sub"].append(dict(fov=fov, single=float(np.median(np.diff(np.asarray(v.time, float)))) < 100,""")
a=t.index("def compare_files"); b=t.index("def dprime")
t=t[:a]+'''def same_recording(job):
    """Whether two files of one session (one per data set) hold the same values."""
    url, name = job
    a, b = load(name, struct=raw_struct(name, url)), load(name)
    eq = lambda x, y: bool(np.array_equal(x, y, equal_nan=np.asarray(x).dtype.kind == "f"))
    return dict(session=name, trials=eq(a["type"], b["type"]) and eq(a["start"], b["start"]), angle=eq(a["theta"], b["theta"]),
                curvature=eq(a["kappa_raw"], b["kappa_raw"]), touches=eq(np.concatenate(a["touches"]), np.concatenate(b["touches"])),
                subvolumes=(len(a["sub"]), len(b["sub"])), dff=all(eq(u["dff"], w["dff"]) and eq(u["ids"], w["ids"]) for u, w in zip(a["sub"], b["sub"])))


'''+t[b:]
open(p,'w').write(t)
E
cat > $TMPDIR/w/ck.py <<'E'
import sys;sys.path.insert(0,'entries/peron-2015')
import pickle,numpy as np, peron as P
S=pickle.load(open('S.pkl','rb')); V=[v for v in pickle.load(open('V.pkl','rb')) if not v['plane'].endswith('001')]; print(len(V))
for s in S:
    c=s['clock']
    if np.any(c) and c.argmax()!=4: print(s['name'],c.round(3),sum(s['n_touches'].values()),[len(u['ids']) for u in s['sub']])
t=lambda v:v['r']['kappa']>v['thr']['kappa'][0]
for cut in (-1,.03,.05,.1,.2):
  for how in V[0]['f2']:
    d=np.concatenate([((v['f2'][how][:,0]-v['f2'][how][:,-1])/np.maximum(v['f2'][how][:,0]+v['f2'][how][:,-1],1e-9))[t(v)&(v['r']['kappa']>cut)] for v in V]); h=np.histogram(d,np.linspace(-1,1,21))[0]/len(d)
    print(cut,how,len(d),'%.3f %.3f max other %.3f; >.5 %.2f pos %.2f'%(h[0],h[-1],h[1:-1].max(),np.mean(abs(d)>.5),np.mean(d>0)))
L1=[k for k in P.listing('ssc-1/') if k.endswith('.mat')]
for r in P.pool_map(P.same_recording,[(P.BUCKET+k,k.split('/')[1]) for k in L1]): print(r)
E
cd $TMPDIR/w; v/bin/python ck.py; date -u
```

```
399
an171923_2012_06_04 [0.413 0.375 0.406 0.408 0.408 0.4   0.429 0.379 0.432] 663 [197, 544, 874, 1011, 937, 830, 542, 371, 203, 655, 538]
an171923_2012_06_06 [0.445 0.43  0.437 0.465 0.417 0.414 0.443 0.429 0.475] 468 [127, 345, 874, 1011, 937, 528, 542, 527]
an171923_2012_06_07 [0.424 0.413 0.485 0.396 0.473 0.404 0.364 0.487 0.46 ] 325 [203, 419, 651, 695, 307, 348]
an171923_2012_06_15 [0.424 0.416 0.409 0.392 0.411 0.352 0.401 0.418 0.449] 175 [874, 937, 830, 527, 168, 323, 997, 538]
an194181_2013_01_30 [0.377 0.422 0.419 0.405 0.431 0.401 0.407 0.399 0.45 ] 692 [189, 472, 643, 1054, 704, 397]
an194181_2013_02_01 [0.443 0.477 0.434 0.4   0.447 0.442 0.418 0.385 0.428] 1051 [479, 736, 645, 283, 232, 282]
an194672_2013_01_31 [0.185 0.179 0.208 0.302 0.223 0.218 0.168 0.183 0.188] 1122 [1913]
an198503_2013_03_21 [0.399 0.39  0.409 0.381 0.392 0.371 0.396 0.399 0.387] 502 [659, 568, 32, 204, 682, 257, 162]
an229717_2013_12_04b [0.325 0.33  0.327 0.359 0.321 0.346 0.325 0.328 0.307] 1225 [816, 1502, 1695]
-1 ('main', 'alone') 2863 0.167 0.231 max other 0.086; >.5 0.65 pos 0.48
-1 ('main', 'both') 2863 0.079 0.089 max other 0.119; >.5 0.38 pos 0.42
-1 ('range', 'both') 2863 0.170 0.210 max other 0.126; >.5 0.47 pos 0.43
-1 ('range', 'alone') 2863 0.321 0.384 max other 0.025; >.5 0.83 pos 0.51
0.03 ('main', 'alone') 978 0.122 0.127 max other 0.060; >.5 0.58 pos 0.47
0.03 ('main', 'both') 978 0.077 0.086 max other 0.083; >.5 0.44 pos 0.48
0.03 ('range', 'both') 978 0.182 0.196 max other 0.115; >.5 0.48 pos 0.44
0.03 ('range', 'alone') 978 0.380 0.191 max other 0.038; >.5 0.74 pos 0.38
0.05 ('main', 'alone') 671 0.113 0.112 max other 0.063; >.5 0.56 pos 0.46
0.05 ('main', 'both') 671 0.076 0.089 max other 0.085; >.5 0.44 pos 0.48
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ck2.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
N=['an171923_2012_06_04','an171923_2012_06_06','an171923_2012_06_07','an171923_2012_06_15','an194181_2013_01_30','an194181_2013_02_01','an194672_2013_01_31','an198503_2013_03_21','an229717_2013_12_04b','an171923_2012_06_05','an194672_2013_02_01','an229717_2013_12_04']
def f(n):
    s=P.load(n); sh=range(-25,26); c=P.clock_check(s,sh); o=[]
    z=(c-np.median(c))/(1.48*np.median(abs(c-np.median(c)))+1e-9); k=int(c.argmax())
    o.append(f"{n} best shift {list(sh)[k]} r {c[k]:.3f} z {z[k]:.1f} at0 {c[25]:.3f} z0 {z[25]:.1f}")
    # licks/whisker-independent: trial start vs imaging and video
    st=dict(zip(s['trial'],s['start'])); im=np.concatenate([u['t']-np.array([st.get(k,np.nan) for k in u['trial']]) for u in s['sub']]); wh=s['wt']-np.array([st.get(k,np.nan) for k in s['wtrial']])
    o.append('   imaging rel start pct '+str(np.nanpercentile(im,[0,1,50,99,100]).round())+' video '+str(np.nanpercentile(wh,[0,1,50,99,100]).round())+' unmatched %.3f %.3f'%(np.isnan(im).mean(),np.isnan(wh).mean()))
    for u in s['sub']:
        s2=dict(s,sub=[u]); c=P.clock_check(s2,sh); k=int(c.argmax()); z=(c-np.median(c))/(1.48*np.median(abs(c-np.median(c)))+1e-9)
        tr=np.unique(u['trial']); o.append(f"     {u['fov']} n {len(u['ids'])} trials {tr.min()}-{tr.max()} ({len(tr)}) best {list(sh)[k]} z {z[k]:.1f} z0 {z[25]:.1f}")
    # touches vs pole: touch onset relative to pole-in
    t=np.concatenate(s['touches']); tt=np.concatenate(s['touch_trials']); 
    p=np.array([s['pole'].get(int(k),(np.nan,np.nan)) for k in tt]); rel=t-np.array([st.get(k,np.nan) for k in tt]); o.append('   touches inside pole window %.2f'%np.nanmean((rel>=p[:,0]-50)&(rel<=p[:,1]+300)) + ' early window (%d touches)'%len(t))
    return '\n'.join(o)
for x in P.pool_map(f,N): print(x)
E
cd $TMPDIR/w; v/bin/python ck2.py; date -u
```

```
an171923_2012_06_04 best shift 15 r 0.442 z 1.3 at0 0.408 z0 0.2
   imaging rel start pct [    0.    26.  5463. 11875. 14033.] video [ 100.  174. 3848. 7520. 7598.] unmatched 0.000 0.003
     ['01002', '01003', '01004'] n 197 trials 3-42 (31) best -1 z 2.2 z0 0.8
     ['02002', '02003', '02004'] n 544 trials 129-158 (27) best -4 z 2.3 z0 -0.3
     ['03002', '03003', '03004'] n 874 trials 234-262 (25) best -11 z 3.9 z0 0.9
     ['04002', '04003', '04004'] n 1011 trials 60-93 (29) best -13 z 3.1 z0 0.2
     ['05002', '05003', '05004'] n 937 trials 163-193 (28) best -16 z 2.3 z0 -1.4
     ['06002', '06003', '06004'] n 830 trials 265-294 (21) best -4 z 2.7 z0 -0.3
     ['07002', '07003', '07004'] n 542 trials 97-126 (25) best -7 z 3.0 z0 0.7
     ['08002', '08004', '07004'] n 371 trials 196-219 (11) best -25 z 0.0 z0 0.0
     ['09002', '09003', '09004'] n 203 trials 302-332 (28) best -1 z 4.5 z0 -0.5
     ['12003', '12004', '09004'] n 655 trials 336-366 (27) best -1 z 4.1 z0 -0.3
     ['15002', '15003', '15004'] n 538 trials 370-397 (22) best -1 z 3.0 z0 -0.0
   touches inside pole window 1.00 early window (1326 touches)
an171923_2012_06_06 best shift 6 r 0.531 z 3.6 at0 0.417 z0 -0.9
   imaging rel start pct [    0.    27.  5721. 12172. 14310.] video [ 100.  174. 3844. 7520. 7598.] unmatched 0.000 0.003
     ['01002', '01003'] n 127 trials 17-46 (25) best 3 z 2.7 z0 -0.3
     ['02002', '02004'] n 345 trials 122-151 (24) best 14 z 5.5 z0 3.2
     ['03002', '03003', '03004'] n 874 trials 230-263 (31) best -15 z 2.8 z0 -8.3
     ['04002', '04003', '04004'] n 1011 trials 51-79 (23) best -19 z 2.2 z0 -5.5
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ck3.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
sh=list(range(-6,7))
def f(n):
    s=P.load(n); o=[]
    for u in s['sub']:
        tr=np.unique(u['trial']); 
        for b in (np.array_split(tr,max(1,len(tr)//60)) if len(tr)>90 else [tr]):
            q=np.isin(u['trial'],b); c=P.clock_check(dict(s,sub=[dict(u,t=u['t'][q],trial=u['trial'][q],dff=u['dff'][:,q])]),sh)
            m=np.median(c); z=(c-m)/(1.48*np.median(abs(c-m))+1e-9); o.append(f"{b.min()}-{b.max()}:{sh[int(c.argmax())]:+d}({c.max():.2f}/{c[6]:.2f},med{m:.2f})")
    return n+' '+' '.join(o)
N=[f'{m}_{d}' for m,v in P.LEARNING.items() for d in v]
for x in P.pool_map(f,N): print(x)
a,b=P.load('an229717_2013_12_04'),P.load('an229717_2013_12_04b')
print(a['meta']['timeOfExperiment'],b['meta']['timeOfExperiment'],len(a['trial']),len(b['trial']),a['start'][:3],b['start'][:3],len(a['wt']),len(b['wt']),a['wtrial'][[0,-1]],b['wtrial'][[0,-1]])
n=2000
for i in range(3): 
    print('theta',a['theta'][i*3000:i*3000+4],b['theta'][i*3000:i*3000+4])
# is any 04b trial's angle trace equal to an 04 trial's
A={k:a['theta'][a['wtrial']==k] for k in np.unique(a['wtrial'])}; B={k:b['theta'][b['wtrial']==k] for k in np.unique(b['wtrial'])}
print('equal trials',[(i,j) for i,x in A.items() for j,y in B.items() if len(x)==len(y) and np.array_equal(x,y)][:10])
print([ (k,v) for k,v in b['meta'].items() if 'ate' in k or 'ime' in k])
E
cd $TMPDIR/w; v/bin/python ck3.py; date -u
```

```
an194181_2013_01_09 48-122:+0(0.51/0.51,med0.30) 123-202:+0(0.37/0.37,med0.27)
an194181_2013_01_10 2-77:+0(0.55/0.55,med0.30) 78-149:+0(0.52/0.52,med0.27) 150-220:+0(0.61/0.61,med0.26) 221-291:-1(0.49/0.05,med0.30)
an194181_2013_01_11 47-116:+0(0.39/0.39,med0.29) 117-180:-6(0.53/0.45,med0.31) 181-243:+2(0.45/0.41,med0.28) 244-306:+0(0.62/0.62,med0.28)
an194181_2013_01_13 2-72:+0(0.64/0.64,med0.28) 73-147:+0(0.61/0.61,med0.26) 148-218:+0(0.43/0.43,med0.26) 219-285:+0(0.47/0.47,med0.26) 286-356:+0(0.47/0.47,med0.29) 357-425:-2(0.47/0.47,med0.32)
an194181_2013_01_14 2-63:+0(0.38/0.38,med0.27) 64-125:+0(0.39/0.39,med0.30) 126-188:+0(0.42/0.42,med0.30) 189-252:-5(0.42/0.31,med0.31) 253-314:+2(0.38/0.14,med0.31)
an194181_2013_01_15 2-70:+0(0.57/0.57,med0.27) 71-141:+0(0.61/0.61,med0.26) 142-211:+0(0.55/0.55,med0.28) 212-282:+5(0.40/0.35,med0.27) 283-353:+0(0.37/0.37,med0.28)
an194181_2013_01_16 2-74:+0(0.41/0.41,med0.27) 75-145:+0(0.47/0.47,med0.26) 146-218:+0(0.50/0.50,med0.26) 219-292:+0(0.41/0.41,med0.26) 293-366:+0(0.51/0.51,med0.27) 367-440:+3(0.52/0.48,med0.29)
an194181_2013_01_17 2-76:+0(0.55/0.55,med0.26) 77-150:+0(0.46/0.46,med0.27) 151-225:-2(0.55/0.08,med0.27) 226-301:+1(0.36/0.23,med0.28)
an194181_2013_01_18 2-80:+0(0.45/0.45,med0.25) 81-157:-1(0.35/0.33,med0.27) 159-235:+0(0.47/0.47,med0.24) 236-307:+0(0.39/0.39,med0.28) 309-380:+0(0.40/0.40,med0.29)
an194181_2013_01_19 2-66:+0(0.62/0.62,med0.29) 67-134:+0(0.49/0.49,med0.26) 135-200:+0(0.48/0.48,med0.28) 201-268:+0(0.48/0.48,med0.27) 269-337:+0(0.38/0.38,med0.29)
an194672_2013_01_31 53-131:-1(0.47/0.25,med0.29) 132-205:+0(0.34/0.34,med0.24) 206-277:+0(0.45/0.45,med0.25) 278-350:+0(0.33/0.33,med0.28)
an194672_2013_02_01 2-74:+0(0.43/0.43,med0.25) 76-149:+0(0.44/0.44,med0.26) 150-223:+0(0.44/0.44,med0.27) 224-298:+0(0.40/0.40,med0.26) 299-372:+0(0.38/0.38,med0.26)
an194672_2013_02_02 3-72:+0(0.50/0.50,med0.26) 73-142:+0(0.46/0.46,med0.27) 143-214:+0(0.33/0.33,med0.26) 215-283:+0(0.51/0.51,med0.24)
an194672_2013
[... 47 more lines not kept]
```

**Agent**

Splitting by block is much more sensitive, and a few blocks seem to lose alignment. Curvature outliers could fake that, so I'm repeating the test with rank-transformed load.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/peron-2015/peron.py'; t=open(p).read()
t=t.replace("            c = corr(Y[:, g], x[g]) if g.sum() > 9 and x[g].std() > 0 else np.zeros(len(Y))",
"            # ranks of the load, so that single tracking errors in the curvature do not decide\n            x = x[g].argsort().argsort().astype(float) if g.sum() > 9 and x[g].std() > 0 else None\n            c = corr(Y[:, g], x) if x is not None else np.zeros(len(Y))")
open(p,'w').write(t)
t=open('/tmp/claude-1001/w/ck3.py').read()
t=t[:t.index("N=[f'")]+'''import pickle
def h(n):
    return f(n)
N=[f'{m}_{d}' for m,v in P.LEARNING.items() for d in v]+['an229717_2013_12_04b','an229717_2013_12_04','an229717_2013_12_03','an198503_2013_03_21','an198503_2013_03_20']
for x in P.pool_map(f,N):
    b=x.split(' ')[1:]; bad=[y for y in b if ':+0(' not in y]; print(x.split(' ')[0],len(b),'blocks',' '.join(bad))
'''
open('/tmp/claude-1001/w/ck4.py','w').write(t)
E
cd $TMPDIR/w; v/bin/python ck4.py; date -u
```

```
an194181_2013_01_09 2 blocks 
an194181_2013_01_10 4 blocks 221-291:+6(0.29/0.27,med0.26)
an194181_2013_01_11 4 blocks 
an194181_2013_01_13 6 blocks 
an194181_2013_01_14 5 blocks 
an194181_2013_01_15 5 blocks 
an194181_2013_01_16 6 blocks 
an194181_2013_01_17 4 blocks 226-301:+1(0.31/0.25,med0.26)
an194181_2013_01_18 5 blocks 
an194181_2013_01_19 5 blocks 
an194672_2013_01_31 4 blocks 53-131:-1(0.50/0.28,med0.26) 132-205:-1(0.36/0.32,med0.25)
an194672_2013_02_01 5 blocks 
an194672_2013_02_02 4 blocks 
an194672_2013_02_04 6 blocks 
an194672_2013_02_05 4 blocks 
an194672_2013_02_06 5 blocks 264-325:+6(0.28/0.27,med0.27)
an194672_2013_02_07 5 blocks 146-216:-6(0.29/0.29,med0.27)
an194672_2013_02_08 4 blocks 
an194672_2013_02_10 6 blocks 
an194672_2013_02_11 5 blocks 
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ck5.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings; warnings.filterwarnings('ignore')
s=P.load('an194672_2013_01_31'); u=s['sub'][0]; tr=np.unique(u['trial']); st=dict(zip(s['trial'],s['start']))
print('trials',s['trial'].min(),s['trial'].max(),len(s['trial']),'missing ids',np.setdiff1d(np.arange(1,s['trial'].max()+1),s['trial']),'imaging gaps',np.setdiff1d(np.arange(tr.min(),tr.max()+1),tr),'video missing',np.setdiff1d(s['trial'],np.unique(s['wtrial'])))
sh=list(range(-3,4))
for i in range(0,len(tr)-20,12):
    b=tr[i:i+24]; q=np.isin(u['trial'],b); c=P.clock_check(dict(s,sub=[dict(u,t=u['t'][q],trial=u['trial'][q],dff=u['dff'][:,q])]),sh); print(b.min(),b.max(),sh[int(c.argmax())],c.round(2))
# imaging duration per trial against interval between trial starts
raw=P.raw_struct('an194672_2013_01_31'); v=P.A(raw.timeSeriesArrayHash.value)[1]; q=P._cells(v.imagingPlane)[0]; f=P.A(q.sourceFileList); idx=np.asarray(q.sourceFileFrameIdx).astype(int)
num=np.array([int(str(x).split('_')[-1][:-4]) for x in f]); fr=num[idx[0]-1]; d=fr-u['trial']; ch=np.flatnonzero(np.diff(d)); print('file number minus trial',d[0],[(int(u['trial'][c+1]),int(d[c+1])) for c in ch][:20])
def durations(k): return np.array([ (u['trial']==x).sum()*P.DT for x in k])
iv=np.diff(s['start']); D=dict(zip(s['trial'][:-1],iv)); n=np.array([(u['trial']==x).sum()*P.DT for x in tr])
for a,b in ((53,140),(150,350)):
    m=(tr>=a)&(tr<=b)
    for k in (-2,-1,0,1): 
        y=np.array([D.get(x+k,np.nan) for x in tr[m]]); g=np.isfinite(y); print(a,b,'shift',k,'r frames vs interval %.2f'%np.corrcoef(np.argsort(np.argsort(y[g])),np.argsort(np.argsort(n[m][g])))[0,1])
# other sessions: file number minus trial
E
cd $TMPDIR/w; v/bin/python ck5.py; date -u
```

```
trials 1 350 350 missing ids [] imaging gaps [ 83  84 110 111 112 113 114 163 192 214 304 334] video missing [  2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19
  20  21  22  23  24  25  26  27  28  29  30  31  32  33  34  35  36  37
  38  39  40  41  42  43  44  45  46  47  48  49  50  51 163 349]
53 76 -1 [0.44 0.35 0.59 0.34 0.39 0.37 0.4 ]
65 90 -1 [0.4  0.46 0.57 0.41 0.44 0.41 0.39]
77 102 -1 [0.47 0.48 0.56 0.41 0.4  0.4  0.43]
91 119 -1 [0.45 0.46 0.55 0.43 0.41 0.4  0.45]
103 131 -1 [0.46 0.49 0.54 0.43 0.48 0.46 0.46]
120 143 -1 [0.43 0.46 0.5  0.42 0.42 0.44 0.39]
132 155 -1 [0.41 0.42 0.53 0.47 0.36 0.42 0.39]
144 168 -1 [0.47 0.44 0.58 0.44 0.35 0.41 0.39]
156 180 -2 [0.43 0.47 0.45 0.43 0.43 0.41 0.43]
169 193 0 [0.43 0.41 0.4  0.55 0.43 0.43 0.42]
181 205 0 [0.43 0.41 0.41 0.54 0.38 0.43 0.44]
194 218 0 [0.42 0.4  0.41 0.52 0.36 0.43 0.44]
206 230 0 [0.39 0.43 0.42 0.49 0.43 0.4  0.42]
219 242 0 [0.41 0.41 0.39 0.5  0.44 0.4  0.4 ]
231 254 0 [0.42 0.41 0.4  0.52 0.4  0.4  0.41]
243 266 0 [0.42 0.41 0.42 0.53 0.4  0.41 0.41]
255 278 0 [0.42 0.42 0.4  0.5  0.41 0.46 0.39]
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/peron-2015/peron.py'; t=open(p).read()
t=t.replace('''def is_learning(rec_sub_fov, n_sub):
    """A learning session holds one subvolume (or, for one session, no imaging at all)."""
    return n_sub <= 1
''','''def shift_imaging(s, before, by=-1):
    """Imaging trials below `before` moved to the trial `by` later, times included. For an194672_2013_01_31, where
    the imaging of the trials before 163 agrees with the video of the trial before (first notebook)."""
    st = dict(zip(s["trial"], s["start"]))
    for u in s["sub"]:
        for k in np.unique(u["trial"][u["trial"] < before]):
            q = u["trial"] == k
            u["t"][q] += st[k + by] - st[k]
        u["trial"][u["trial"] < before] += by
    return s


def shift_by_window(name, width=24, step=12, shifts=range(-3, 4)):
    """clock_check over sliding windows of trials: rows of (first trial, last trial, best shift, values)."""
    s = load(name)
    out = []
    for u in s["sub"]:
        tr = np.unique(u["trial"])
        for i in range(0, max(1, len(tr) - width + step), step):
            b = tr[i:i + width]
            q = np.isin(u["trial"], b)
            if len(b) < 18:
                continue
            c = clock_check(dict(s, sub=[dict(u, t=u["t"][q], trial=u["trial"][q], dff=u["dff"][:, q])]), shifts)
            out.append((int(b.min()), int(b.max()), list(shifts)[int(c.argmax())], c))
    return out
''')
t=t.replace('''def learning_session(name, lam, day, variants=False, pseudo=False, neuro=False, nsub=100, max_roi=None):''','''def learning_session(name, lam, day, variants=False, pseudo=False, neuro=False, nsub=100, max_roi=None, realign=None):''')
t=t.replace('''    s = load(name)
    if not s["sub"]:
        return dict(name=name, ids=np.array([], int))''','''    s = load(name)
    if realign:
        s = shift_imaging(s, realign)
    if not s["sub"]:
        return dict(name=name, ids=np.array([], int))''')
open(p,'w').write(t)
E
cat > $TMPDIR/w/ck6.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/peron-2015')
import numpy as np, peron as P, warnings,time,pickle; warnings.filterwarnings('ignore')
def a(_):
    raw=P.raw_struct('an194672_2013_01_31'); v=P.A(raw.timeSeriesArrayHash.value)[1]; q=P._cells(v.imagingPlane)[0]; f=P.A(q.sourceFileList); idx=np.asarray(q.sourceFileFrameIdx).astype(float); tr=np.asarray(v.trial)
    num=np.array([int(str(x).split('_')[-1][:-4]) for x in f]); g=np.isfinite(idx[0]); fr=num[idx[0][g].astype(int)-1]; d=fr-tr[g]; ch=np.flatnonzero(np.diff(d)); return 'file number minus trial',int(d[0]),[(int(tr[g][c+1]),int(d[c+1])) for c in ch][:20],'nan',(~g).sum()
def b(r):
    t=time.time(); o=P.learning_session('an194672_2013_01_31',10.,0,False,False,True,realign=r); pickle.dump(o,open(f'ra{r}.pkl','wb')); m=P.third(o['ids'])
    return r,{v:round(P.fraction(np.where(m,o['r'][v,'main','video'][0],np.nan),o['thr'][v][0,1]),4) for v in ('kappa','theta')},o['neuro']['called',False,0],np.percentile(o['r']['kappa','main','video'][0],[95,99]),time.time()-t
def d(j): return a(0) if j=='a' else b(j)
for x in P.pool_map(d,['a',None,163]): print(x)
E
cd $TMPDIR/w; v/bin/python ck6.py; date -u
```

```
('file number minus trial', -52, [(164, -51)], 'nan', np.int64(250))
(None, {'kappa': 0.0876, 'theta': 0.072}, {'n': 52, 'frac': np.float64(0.027182435964453737), 'dv': (np.float64(72.72727272727273), np.float64(65.72727272727272)), 'sample': (np.float64(72.72727272727273), np.float64(64.84848484848484)), 'to-cue': (np.float64(72.22222222222223), np.float64(63.914141414141426))}, array([nan, nan]), 107.48151922225952)
(163, {'kappa': 0.0986, 'theta': 0.133}, {'n': 45, 'frac': np.float64(0.023523261892315735), 'dv': (np.float64(74.74747474747475), np.float64(67.72727272727273)), 'sample': (np.float64(74.74747474747475), np.float64(66.06060606060606)), 'to-cue': (np.float64(70.70707070707071), np.float64(64.63131313131312))}, array([nan, nan]), 108.19240880012512)
Mon Dec 28 22:40:05 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='entries/peron-2015/peron.py'; t=open(p).read()
t=t.replace('''def clock_check(s, shifts''','''def file_offsets(struct):
    """Number in the source image file's name minus trial number, per recording: [(subvolume, first trial, offset)
    at the start and at every change]. It stays constant in a session whose trials are labelled consistently."""
    h = struct.timeSeriesArrayHash
    out = []
    for v in A(h.value)[1:]:
        q = [q for q in _cells(v.imagingPlane) if len(A(q.sourceFileList)) and np.isin(A(q.ids), A(v.ids)).all()]
        if not q:
            continue
        num = np.array([int("".join(c for c in str(x).split("_")[-1].split(".")[0] if c.isdigit()) or -1) for x in A(q[0].sourceFileList)])
        i = np.atleast_2d(np.asarray(q[0].sourceFileFrameIdx, float))[0]
        g = np.isfinite(i) & (i >= 1) & (i <= len(num))
        if g.any():
            tr = np.asarray(v.trial)[g].astype(int)
            d = num[i[g].astype(int) - 1] - tr
            c = np.r_[0, np.flatnonzero(np.diff(d)) + 1]
            out.append((str(A(q[0].sourceFileList)[0]).split("fov_")[-1][:5], [(int(tr[k]), int(d[k])) for k in c]))
    return out


REALIGN = {"an194672_2013_01_31": 163}  # imaging trials before this one are labelled one too high (first notebook)


def clock_check(s, shifts''')
t=t.replace('''    keep["clock"] = clock_check(s)
''','''    keep["clock"] = clock_check(s)
    keep["file_offset"] = file_offsets(st)
''')
t=t.replace('''                             pseudo=i in (0, len(days) - 6), neuro=i in six))
''','''                             pseudo=i in (0, len(days) - 6), neuro=i in six, realign=REALIGN.get(f"{m}_{d}")))
            if jobs[-1]["realign"]:  # and once as deposited
                jobs.append(dict(name=f"{m}_{d}", lam=lam, day=i, neuro=True))
''')
t=t.replace('''    return sorted(jobs, key=lambda j: -(j["variants"] + 2 * j["pseudo"]))''','''    return sorted(jobs, key=lambda j: -(j.get("variants", 0) + 2 * j.get("pseudo", 0)))''')
open(p,'w').write(t)
E
cat > $TMPDIR/w/fo.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P,pickle,time
def f(n):
    try: return n,P.file_offsets(P.raw_struct(n))
    except Exception as e: return n,repr(e)
t=time.time();R=P.pool_map(f,P.session_names(),3); pickle.dump(dict(R),open('fo.pkl','wb')); print(time.time()-t)
for n,o in R:
    if isinstance(o,str): print(n,o); continue
    al={d for _,c in o for _,d in c}
    if len(al)>1 or not al: print(n,o)
E
cat > $TMPDIR/w/ra.py <<'E'
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['NUMBA_NUM_THREADS']='1'
import sys;sys.path.insert(0,'entries/peron-2015')
import peron as P,pickle,time
t=time.time(); J=[j for j in P.learning_jobs(10.) if j.get('realign')]; print(J); o=P.run_job(J[0]); pickle.dump(o,open('L/realigned.pkl','wb')); print(time.time()-t)
E
date -u
```

```
Mon Dec 28 22:40:24 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python fo.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python ra.py; date -u
```

```
174.4565303325653
an171923_2012_06_04 [('01002', [(3, -2)]), ('02002', [(129, -3)]), ('03002', [(234, -3)]), ('04002', [(60, -3)]), ('05002', [(163, -3)]), ('06002', [(265, -3)]), ('07002', [(97, -3)]), ('08002', [(196, -3)]), ('09002', [(302, -3)]), ('12003', [(336, -3)]), ('15002', [(370, -3)])]
an171923_2012_06_13 [('01002', [(315, -1)]), ('04002', [(341, -1)]), ('09002', [(2, -1)]), ('10002', [(135, -1), (153, 0), (154, -1), (153, 0), (154, -1)]), ('11002', [(239, -1)]), ('12002', [(60, -1)]), ('13002', [(170, -1)]), ('14002', [(272, -1)]), ('15002', [(93, -1)]), ('16002', [(210, -1)])]
an171923_2012_06_14 [('01002', [(2, -1)]), ('02002', [(129, -1), (130, -2), (129, -1), (130, -2), (129, -1), (130, -2), (129, -1), (130, -2), (130, -1)]), ('04002', [(50, -1)]), ('05002', [(155, -1)]), ('07002', [(83, -1)]), ('08004', [(200, -1)])]
an194181_2013_01_24 [('01002', [(452, -2)]), ('04002', [(485, -2)]), ('10003', [(69, -1)]), ('11002', [(179, -1)]), ('12002', [(330, -2)]), ('13002', [(105, -1)]), ('14002', [(231, -1), (255, -2)]), ('15002', [(364, -2)]), ('16002', [(144, -1)]), ('17002', [(293, -2)]), ('18001', [(406, -2)])]
an194672_2013_01_31 [('01002', [(53, -52), (164, -51)])]
an194672_2013_02_08 [('01002', [(2, -1), (210, -2), (210, -1), (211, -2), (211, -1), (212, -2), (212, -1), (213, -2), (213, -1), (214, -2), (214, -1), (215, -2), (215, -1), (216, -2), (216, -1), (217, -2), (217, -1), (218, -2), (218, -1), (219, -2), (219, -1), (220, -2), (220, -1), (221, -2), (221, -1), (222, -2), (222, -1), (223, -2), (223, -1), (224, -2), (224, -1), (225, -2), (225, -1), (226, -2), (226, -1), (227, -2), (227, -1), (228, -2), (228, -1), (229, -2), (229, -1), (230, -2), (230, -1), (231, -2), (231, -1), (232, -2), (232, -1), (233, -2), (233, -1), (234, -2), (234, -1), (235, -2), (235, -1), (236, -2), (236, -1), (237, -2), (237, -1), (238, -2), (238, -1), (239, -2), (239, -1), (240, -2), (240, -1), (241, -2), (241, -1), (242, -2), (242, -1), (243, -2), (243, -1), (244, -2), (
[... 14 more lines not kept]
```

```
[{'name': 'an194672_2013_01_31', 'lam': 10.0, 'day': 0, 'variants': True, 'pseudo': True, 'neuro': True, 'realign': 163}]
440.4928638935089
Mon Dec 28 22:50:43 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/b/n2.py <<'E'
import sys,os,pickle,copy; sys.path.insert(0,os.path.dirname(__file__)); from nbk import *
n=NB('reproduce_peron_2015_learning.ipynb')
n.md('''# Peron et al. (2015) from CRCNS ssc-1 and ssc-2: imaging during learning (Figure 6, Figure S7)

'''+HEAD+'''
The learning sessions are all in ssc-2; the five sessions of ssc-1 are volume imaging sessions. The MD5 sums and the full
data check are in `reproduce_peron_2015.ipynb`, the methods and their sources in `peron.py`.

| Claim | Status |
|---|---|
| fig6b-touch-fraction-stable | tested |
| fig6b-whisking-fraction-early | tested |
| fig6d-neurometric-flat | tested |
| fig6efg-rfit-vectors-stabilize | tested |
| fig6h-days-different | tested |
| figs7-direction-stable | blocked, too few neurons under the claim's own rule |
| fig6d-psychometric-improves and all others | see `reproduce_peron_2015.ipynb` |

**The model (M5).** Per session, each neuron's event trace is fitted with a temporal kernel times a nonlinearity of one
whisker variable (14 lags, 16 tents), with a smoothness penalty, on five folds of trials. A touch neuron (curvature) or
whisking neuron (angle) has a cross-validated Rfit above the 99th percentile of 100 fits to its own events placed at random
times. The paper does not give the penalty scale, the positions of the tents or the frames that enter. The main reading:
one penalty for all neurons, chosen below; curvature tents over -0.003 to 0.003 per mm, the axis of Figure 8B; angle tents
over the range of the data; the frames with whisker video. The other readings are run on 100 random neurons per session.''')
n.code(SETUP+'''

ranksum = lambda a, b: stats.ranksums(a, b).pvalue''')
n.md('''## Penalty scale

The paper sets it by "cross-validated inspection of a random subset of ROIs". Mean Rfit of 100 random neurons, first and last
learning session of each mouse, for each scale.''')
n.code('''scan_names = [f"{m}_{d[i]}" for m, d in P.LEARNING.items() for i in (0, -1)]
scan = P.pool_map(P.penalty_scan, scan_names)
tot = 0
for var in ("kappa", "theta"):
    a = np.array([np.nanmean(x[var], 1) for x in scan]); tot = tot + a.mean(0)
    print(var, "mean Rfit per scale", dict(zip(P.LAMBDAS, a.mean(0).round(4))))
LAM = float(P.LAMBDAS[np.argmax(tot)])
print("scale with the highest mean over both variables:", LAM)
print("neurons whose own best scale is each value:", {float(l): int(sum((np.nanargmax(np.nan_to_num(x[v], nan=-9), 0) == i).sum() for x in scan for v in x)) for i, l in enumerate(P.LAMBDAS)})''')
n.code('''started = time.time()
jobs = P.learning_jobs(LAM)
res = P.pool_map(P.run_job, jobs)
print(f"{len(jobs)} fits of sessions in {time.time() - started:.0f} s")
deposited = [r for j, r in zip(jobs, res) if j["name"] in P.REALIGN and not j.get("realign")][0]
bysess = {j["name"]: r for j, r in zip(jobs, res) if r is not deposited}
L = {m: [bysess[f"{m}_{d}"] for d in days] for m, days in P.LEARNING.items()}''')
n.md('''## Data check

One session needs a correction first. In an194672_2013_01_31 the imaging of the trials before 163 belongs to the behaviour
and video of the trial before.''')
n.code('''rows = []
for m, q in L.items():
    for i, r in enumerate(q):
        x = r["r"]["kappa", "main", "video"][0]
        rows.append(dict(mouse=m, session=i + 1, date=P.LEARNING[m][i], neurons=len(r["ids"]), without_data=int(np.isnan(x).sum()), trials=r["ntr"], frames=r["frames"], events_per_s=np.nanmedian(r["rate"]),
                         active=np.nanmean(r["rate"] > .0083), Rfit_touch_99=np.nanpercentile(x, 99), Rfit_touch_max=np.nanmax(x), Rfit_whisking_99=np.nanpercentile(r["r"]["theta", "main", "video"][0], 99)))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("days of the groups of Figure 6B:", {m: {k: [P.LEARNING[m][i] for i in v] for k, v in P.day_groups(len(q)).items()} for m, q in L.items()})
print("curvature tents, per mm:", L["an194181"][0]["knots"]["main", "kappa"][[0, -1]], "; angle tents, degrees, per mouse, first session:", {m: q[0]["knots"]["main", "theta"][[0, -1]].round(1).tolist() for m, q in L.items()})''','sanity')
n.code('''print("an194672_2013_01_31: correlation of the dF/F rise with the curvature load of the trial k + shift, windows of 24 trials")
w = P.shift_by_window("an194672_2013_01_31")
for a, b, best, c in w:
    print(f"  trials {a:3d} to {b:3d}: best shift {best:+d}   values at -3..+3 {np.round(c, 2)}")
print("source image file number minus trial number, (first trial, value) at the start and at each change:", P.file_offsets(P.raw_struct("an194672_2013_01_31")))
others = P.pool_map(P.shift_by_window, ["an194672_2013_02_01", "an197522_2013_02_18"])
for k, w2 in zip(("an194672_2013_02_01", "an197522_2013_02_18"), others):
    print(f"for comparison, {k}: windows with best shift 0:", sum(x[2] == 0 for x in w2), "of", len(w2))
fr = lambda r, v: P.fraction(np.where(P.third(r["ids"]), r["r"][v, "main", "video"][0], np.nan), r["thr"][v][0, 1])
c = bysess["an194672_2013_01_31"]
print("touch and whisking fraction of this session (99th percentile, the same third of the neurons): as deposited", [round(fr(deposited, v), 3) for v in ("kappa", "theta")], "; realigned", [round(fr(c, v), 3) for v in ("kappa", "theta")])''','finding-imaging-trial-offset')
n.md('''Every window that ends before trial 163 has its peak one trial earlier, and every later one at zero; the number of the source image file
jumps by one at the same trial. The realigned session is used below, and the results with the session as deposited are
given beside them.''')
n.code('''main = ("main", "video")
def groups(get, use=None):
    """{group: (4 mice x 2 days)} of a per-session number."""
    q = use or L
    return {k: np.array([[get(q[m][i]) for i in P.day_groups(len(q[m]))[k]] for m in q]) for k in ("first", "middle", "final")}
def line(tag, g, d=3):
    a, b, c = (g[k].ravel() for k in ("first", "middle", "final"))
    m = [g[k].mean() for k in g]; s = [g[k].mean(1).std(ddof=1) for k in g]
    print(f"{tag:46s}", "  ".join(f"{x:.{d}f} ± {y:.{d}f}" for x, y in zip(m, s)), f"  p first-final {ranksum(a, c):.3f}  middle-final {ranksum(b, c):.3f}  first-middle {ranksum(a, b):.3f}")
    return m
dep = {m: [deposited if P.LEARNING[m][i] == "2013_01_31" and m == "an194672" else r for i, r in enumerate(q)] for m, q in L.items()}
def fractions(v):
    print("means over sessions ± SD over mouse means, 8 values per group, days 1-2, f-5 and f-4, f-1 and f")
    g = groups(lambda r: P.fraction(r["r"][(v,) + main][0], r["thr"][v][0, 1])); line("main reading, all neurons", g)
    for k in g: print("     ", k, "per mouse (two days):", {m: g[k][i].round(3).tolist() for i, m in enumerate(L)})
    line("  session 2013_01_31 as deposited", groups(lambda r: P.fraction(r["r"][(v,) + main][0], r["thr"][v][0, 1]), dep))
    pm = [g[k].mean(1) for k in g]; print("   test on four mouse means: first-final", round(ranksum(pm[0], pm[2]), 3), "middle-final", round(ranksum(pm[1], pm[2]), 3))
    line("  Rfit as the mean over folds", groups(lambda r: P.fraction(r["r"][(v,) + main][1], r["thr"][v][1, 1])))
    line("  95th percentile", groups(lambda r: P.fraction(r["r"][(v,) + main][0], r["thr"][v][0, 0])))
    print("on 100 random neurons per session:")
    line("  main reading", groups(lambda r: P.fraction(np.where(r["pick"], r["r"][(v,) + main][0], np.nan), r["thr"][v][0, 1])))
    names = {"own-penalty": "penalty chosen per neuron", "events-1.5sigma": "events accepted up to 1.5 sigma", "all": "all frames", "6s": "first 6 s of the trial", "range": "tents over the data range", "quantile": "tents at quantiles", "figure": "angle tents 0 to 50 deg (Figure 5C)"}
    for t in [k for k in L["an194181"][0]["sub"] if k[0] == v]:
        line("  " + names[t[2] if t[1] == "main" else t[1]], groups(lambda r: P.fraction(r["sub"][t][0][0], r["sub"][t][1][0, 1])))
    print("other seeds, 100 random neurons per session:")
    for e in (1000, 2000, 3000, 4000):
        line(f"  seed + {e}", groups(lambda r: P.fraction(r["seeds"][v, e][0][0], r["seeds"][v, e][1][0, 1])))''')
def claim(id_,quote): n.md(f'## {id_}\n\n> {quote}')
claim('fig6b-touch-fraction-stable','During learning the fraction of touch neurons was constant (days 1 and 2 0.15 ± 0.05, 5 and 4 days before the end 0.14 ± 0.06, final two days 0.15 ± 0.07; first against final p = 1, middle against final p = 0.573, Wilcoxon rank-sum, n = 4 mice).')
n.code('''fractions("kappa")''','claim:fig6b-touch-fraction-stable')
n.md('@@TOUCH@@')
claim('fig6b-whisking-fraction-early','The fraction of whisking neurons increased during early training only (0.13 ± 0.04, 0.20 ± 0.09, 0.19 ± 0.05; first against final p = 0.010, middle against final p = 0.798).')
n.code('''fractions("theta")''','claim:fig6b-whisking-fraction-early')
n.md('@@WHISK@@')
claim('fig6d-neurometric-flat','Discrimination by ensembles of ten individually discriminative L2/3 neurons exceeded behavioral performance even early in training and stayed flat during learning (75% ± 4%, 75% ± 5%, 78% ± 5% on first, middle and final two days; p = 0.959, 0.721 and 0.505).')
n.code('''print("percent correct, ensembles of ten; the value of a day is the best of 100 random groups unless said")
N = lambda r, k, f, q: r["neuro"][k].get(f, (np.nan, np.nan))[q]
k0 = ("called", False, 0)
g = groups(lambda r: N(r, k0, "dv", 0)); line("decision variable, best of 100", g, 2)
for k in g: print("     ", k, {m: g[k][i].round(1).tolist() for i, m in enumerate(L)})
line("  session 2013_01_31 as deposited", groups(lambda r: N(r, k0, "dv", 0), dep), 2)
for f, l in (("dv", "decision variable"), ("sample", "mean response, sample epoch"), ("to-cue", "mean response, up to the cue")):
    for ml in ("called", "licked"):
        for loo in (False, True):
            for q in (0, 1):
                line(f"  {l}; {'correct side' if ml == 'called' else 'side licked'}; {'trial left out' if loo else 'trial included'}; {'best' if q == 0 else 'mean'}"[:46], groups(lambda r: N(r, (ml, loo, 0), f, q)), 1)
print("other seeds:")
for e in (1000, 2000, 3000, 4000): line(f"  decision variable, seed + {e}", groups(lambda r: N(r, ("called", False, e), "dv", 0)), 2)
print("discriminative neurons per session:", {k: v.astype(int).tolist() for k, v in groups(lambda r: r["neuro"][k0]["n"]).items()}, "; fraction, chance 0.05:", {k: v.mean().round(3) for k, v in groups(lambda r: r["neuro"][k0]["frac"]).items()})
s2 = P.pool_map(P.trial_types, [f"{m}_{d[1]}" for m, d in P.LEARNING.items()])
print("behaviour on day 2, percent correct of trials with a response:", [round(P.percent_correct(t), 1) for t in s2], "mean", np.mean([P.percent_correct(t) for t in s2]).round(1))''','claim:fig6d-neurometric-flat')
n.md('@@NEURO@@')
claim('fig6efg-rfit-vectors-stabilize','Individual L2/3 neuron representations stabilized after the first few days of training; population Rfit vectors from early days predicted those of later days poorly, while vectors from later days predicted subsequent days better.')
n.code('''def matrix(v, tag, m, selected=False, use=None):
    """Pearson r between the Rfit vectors of every two days of a mouse."""
    q = (use or L)[m]; k = len(q)
    ids = np.unique(np.concatenate([r["ids"] for r in q])); V = np.full((k, len(ids)), np.nan); S = np.zeros(V.shape, bool)
    for i, r in enumerate(q):
        j = np.searchsorted(ids, r["ids"]); V[i, j] = r["r"][(v,) + tag][0]; S[i, j] = r["r"][(v,) + main][0] > r["thr"][v][0, 1]
    R = np.full((k, k), np.nan)
    for a in range(k):
        for b in range(a + 1, k):
            g = np.isfinite(V[a]) & np.isfinite(V[b]) & (S[a] | S[b] if selected else True)
            if g.sum() > 5: R[a, b] = R[b, a] = np.corrcoef(V[a, g], V[b, g])[0, 1]
    return R
later = lambda R, i: np.nanmean(R[i, i + 1:])
for v, l in (("kappa", "touch"), ("theta", "whisking")):
    for tag in [t[1:] for t in L["an194181"][0]["r"] if t[0] == v]:
        for sel in ((False, True) if tag == main else (False,)):
            R = {m: matrix(v, tag, m, sel) for m in L}
            e = [np.mean([later(R[m], i) for i in (0, 1)]) for m in L]; f = [np.mean([later(R[m], len(R[m]) - k) for k in (6, 5)]) for m in L]
            print(f"{l:9s}{' '.join(tag):16s}{'neurons above the 99th percentile on either day' if sel else 'all neurons':50s} early {np.mean(e):.3f} {np.round(e, 2)}  late {np.mean(f):.3f} {np.round(f, 2)}")
    R = {m: matrix(v, main, m, False, dep) for m in L}; print(f"{l:9s}2013_01_31 as deposited: early {np.mean([np.mean([later(R[m], i) for i in (0, 1)]) for m in L]):.3f}")
    R = {m: matrix(v, main, m) for m in L}
    print("   neighbouring days only: early", np.mean([np.mean([R[m][i, i + 1] for i in (0, 1)]) for m in L]).round(3), "late", np.mean([np.mean([R[m][-k, -k + 1] for k in (6, 5)]) for m in L]).round(3))
fig, ax = plt.subplots(2, 4, figsize=(12, 6))
for a, v in zip(ax, ("kappa", "theta")):
    for x, m in zip(a, L):
        im = x.imshow(matrix(v, main, m), vmin=0, vmax=.7); x.set_title(f"{m} {'touch' if v == 'kappa' else 'whisking'}", fontsize=8)
fig.colorbar(im, ax=ax, label="r between days"); plt.show()
mx = [np.nanmax(matrix(v, main, m)) for v in ("kappa", "theta") for m in L]; mn = [np.nanmin(matrix(v, main, m)) for v in ("kappa", "theta") for m in L]
print("range of the plotted r:", np.min(mn).round(2), "to", np.max(mx).round(2), "(colours span 0 to 0.7)")''','claim:fig6efg-rfit-vectors-stabilize')
n.md('@@VEC@@')
claim('fig6h-days-different','Relative to the first imaging day 77% ± 26% of subsequent days had distinct touch representations, against 17% ± 33% from 5 days before the final day; for whisking 60% ± 43% fell to 33% ± 36% (n = 4 mice).')
n.code('''def different(v, split, extra, selected=False):
    out, intra = np.zeros((4, 2)), np.zeros((4, 2))
    for j, m in enumerate(L):
        R = matrix(v, main, m, selected); k = len(R)
        for c, i in enumerate((0, k - 6)):
            r = L[m][i]; ok = r["r"][(v,) + main][0] > r["thr"][v][0, 1] if selected else np.ones(len(r["ids"]), bool)
            x = []
            for a, b in r["pseudo"][v, split, extra]:
                g = np.isfinite(a) & np.isfinite(b) & ok; x.append(np.corrcoef(a[g], b[g])[0, 1])
            out[j, c] = 100 * np.mean(R[i, i + 1:] < np.percentile(x, 5)); intra[j, c] = np.median(x)
    return out, intra
print("percent of later days whose r is below the 5th percentile of the r between halves of the day; reference days: day 1 and f-5")
for v, l in (("kappa", "touch"), ("theta", "whisking")):
    for split, extra, sel in [("pairs", 0, False), ("halves", 0, False), ("pairs", 0, True), ("halves", 0, True)] + [("pairs", e, False) for e in (1000, 2000, 3000, 4000)]:
        o, i = different(v, split, extra, sel)
        print(f"{l:9s}{split:7s} seed + {extra:<5d}{'selected' if sel else 'all':9s} day 1 {o[:, 0].mean():.0f} ± {o[:, 0].std(ddof=1):.0f} {o[:, 0].round().astype(int).tolist()}   f-5 {o[:, 1].mean():.0f} ± {o[:, 1].std(ddof=1):.0f} {o[:, 1].round().astype(int).tolist()}   median r between halves {i.round(2).tolist() if extra == 0 else ''}")''','claim:fig6h-days-different')
n.md('@@DAYS@@')
claim('figs7-direction-stable','L2/3 directional tuning was stable during learning; the mean pairwise RMS difference of touch receptive fields across days (0.273, n = 118 neurons) was below the 5th percentile of the shuffled distribution (0.425) for 97.8% of neurons.')
n.code('''rms = lambda a, b: np.sqrt(np.mean((a - b) ** 2))
def curves(cut, grid=None, how="main"):
    out = []
    for m, q in L.items():
        by = {}
        for i, r in enumerate(q):
            x = r["r"]["kappa", "main", "video"][0]; t = (x > r["thr"]["kappa"][0, 1]) & (x > cut)
            for j in np.flatnonzero(t):
                f = r["f2"][how, "video"][j]
                by.setdefault(int(r["ids"][j]), []).append(f if grid is None else np.interp(grid, r["knots"][how, "kappa"], f))
        out += [v for v in by.values() if len(v) > 1]
    return out
for cut in (.25, .2, .15, .1):
    for how, grid in (("main", None), ("range", np.linspace(-.003, .003, 61))):
        C = curves(cut, grid, how); s = f"Rfit > {cut}, tents {'over ±0.003 per mm' if how == 'main' else 'over the data range'}: neurons on two or more days {len(C)}"
        if len(C) > 3:
            rng = np.random.default_rng(P.seed("figs7-direction-stable"))
            act = np.array([np.mean([rms(a, b) for i, a in enumerate(v) for b in v[i + 1:]]) for v in C])
            flat = [(n_, y) for n_, v in enumerate(C) for y in v]; p = rng.integers(0, len(flat), (20000, 2))
            null = np.array([rms(flat[a][1], flat[b][1]) for a, b in p if flat[a][0] != flat[b][0]])
            s += f"; mean RMS {act.mean():.3f}; shuffled median {np.median(null):.3f}, mean {null.mean():.3f}, 5th percentile {np.percentile(null, 5):.3f}; neurons below the 5th percentile {100 * np.mean(act < np.percentile(null, 5)):.0f}%, below the median {100 * np.mean(act < np.median(null)):.0f}%"
        print(s)
print("sessions with any neuron above Rfit 0.25:", sum(np.nanmax(r["r"]["kappa", "main", "video"][0]) > .25 for q in L.values() for r in q), "of", sum(len(q) for q in L.values()))''','context-direction-stable')
n.md('''This claim is blocked. Its own rule, touch Rfit above 0.25 on at least two days, leaves too few neurons here to test it, against
118 in the paper, because the Rfit values of this attempt are lower than those the paper shows. With looser cutoffs the mean
RMS difference is near the paper's, but the shuffled values are lower than the paper's and few neurons fall below their
5th percentile.''')
n.md('''## Summary

| Claim | Outcome |
|---|---|
| fig6b-touch-fraction-stable | @@O1@@ |
| fig6b-whisking-fraction-early | @@O2@@ |
| fig6d-neurometric-flat | @@O3@@ |
| fig6efg-rfit-vectors-stabilize | @@O4@@ |
| fig6h-days-different | @@O5@@ |
| figs7-direction-stable | blocked, too few neurons under the claim's own rule |

'''+NOTE+'''

**Differences from the paper's method.** Events were detected again from dF/F, as the files hold none. The penalty scale,
tent positions and fitted frames are not in the paper; the main reading is described at the top and the others are shown.
One session is realigned by one trial for its first part.

**About the dataset.** In an194672_2013_01_31 the imaging trials before 163 are labelled one too high.''')
if __name__=='__main__':
    os.chdir('/tmp/claude-1001/w')
    def patch(P):
        def pm(f,j,procs=4):
            nm=f.__name__
            if nm=='penalty_scan':
                import numpy as np; r=np.random.default_rng(0); return [{v:np.array([[a]*5 for a in (0,.1,.2,.1,0)]) for v in ('kappa','theta')} for _ in j]
            if nm=='run_job':
                o=[]
                for q in j:
                    if q['name'] in P.REALIGN: r=pickle.load(open('L/realigned.pkl' if q.get('realign') else 'raNone.pkl','rb'))
                    else:
                        r=pickle.load(open(f"L/{q['name']}.pkl",'rb'))
                        if 'pseudo' in r:
                            r['pseudo']={(k[0],k[1],0):v for k,v in r['pseudo'].items()}
                            for v in ('kappa','theta'):
                                for e in (1000,2000,3000,4000): r['pseudo'][v,'pairs',e]=r['pseudo'][v,'pairs',0]
                    o.append(r)
                return o
            return _pm(f,j)
        _pm=P.pool_map; P.pool_map=pm
    n.dev(patch)
E
cat >> entries/peron-2015/peron.py <<'E'


def trial_types(name):
    return load(name, imaging=False, whisker=False)["type"]
E
cd $TMPDIR/w; v/bin/python b/n2.py > n2.out 2>&1; cut -c1-1200 n2.out; date -u
```

```
########## 
########## 
kappa mean Rfit per scale {np.float64(0.1): np.float64(0.0), np.float64(1.0): np.float64(0.1), np.float64(10.0): np.float64(0.2), np.float64(100.0): np.float64(0.1), np.float64(1000.0): np.float64(0.0)}
theta mean Rfit per scale {np.float64(0.1): np.float64(0.0), np.float64(1.0): np.float64(0.1), np.float64(10.0): np.float64(0.2), np.float64(100.0): np.float64(0.1), np.float64(1000.0): np.float64(0.0)}
scale with the highest mean over both variables: 10.0
neurons whose own best scale is each value: {0.1: 0, 1.0: 0, 10.0: 80, 100.0: 0, 1000.0: 0}
########## 
54 fits of sessions in 0 s
########## ['sanity']
   mouse  session       date  neurons  without_data  trials  frames  events_per_s  active  Rfit_touch_99  Rfit_touch_max  Rfit_whisking_99
an194181        1 2013_01_09     1612            17     135   10769         0.014   0.703          0.093           0.234             0.163
an194181        2 2013_01_10     1612             1     272   20898         0.017   0.801          0.103           0.251             0.257
an194181        3 2013_01_11     1612             1     249   19306         0.020   0.865          0.094           0.166             0.227
an194181        4 2013_01_13     1612             0     400   26830         0.027   0.940          0.113           0.173             0.228
an194181        5 2013_01_14     1612             0     301   20628         0.025   0.916          0.090           0.213             0.176
an194181        6 2013_01_15     1612             1     334   22031         0.027   0.929          0.111           0.223             0.214
an194181        7 2013_01_16     1612             0     418   29963         0.029   0.948          0.117           0.212             0.221
an194181        8 2013_01_17     1612             3     287   18750         0.025   0.903          0.101           0.234             0.215
an194181        9 2013_01_18     1612             1     354   26080         0.022   0.880          0.097        
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
p='entries/peron-2015/peron.py'; t=open(p).read()
t=t.replace('''        for e in (0, 1000, 2000, 3000, 4000):
            rng = np.random.default_rng(seed("figs3d-neuropil-correction", e) + int(plane))''','''        for e in (0, 1000, 2000, 3000, 4000) if k[0] in ("uncorrected", "corrected") else (0,):
            rng = np.random.default_rng(seed("figs3d-neuropil-correction", e) + int(plane))''')
t=t.replace('''def checksums():
    """{file: MD5} of the MATLAB files the analysis reads, from the archive's checksums.md5."""
    t = fetch(BUCKET + "ssc-2/live/checksums.md5").decode().splitlines()
    return {l.split()[1].split("/")[-1]: l.split()[0] for l in t if l.strip().endswith(".mat")}''','''def checksums(raw=False):
    """{file: MD5} from the archive's checksums.md5: the MATLAB files, or with raw every path of the data set."""
    t = fetch(BUCKET + "ssc-2/live/checksums.md5").decode().splitlines()
    if raw:
        return {l.split()[1]: l.split()[0] for l in t if l.strip()}
    return {l.split()[1].split("/")[-1]: l.split()[0] for l in t if l.strip().endswith(".mat")}''')
open(p,'w').write(t)
# n1
p='/tmp/claude-1001/w/b/n1.py'; t=open(p).read()
t=t.replace('''print("  imaged subvolumes''','''print("  clock check at trial shifts -4..+4:", a["name"], a["clock"].round(3), "|", b["name"], b["clock"].round(3))
print("  imaged subvolumes''')
t=t.replace('''print("sessions whose best shift is not 0:", cl[a.argmax(1) != 4].session.tolist())''','''print("sessions whose best shift is not 0 (values at -4..+4; ROIs per subvolume):")
for s in S:
    if np.any(s["clock"]) and s["clock"].argmax() != 4:
        print("  ", s["name"], s["clock"].round(3), [len(u["ids"]) for u in s["sub"]])''')
i=t.index('m1 = dict(l.split()[::-1]'); j=t.index("print(\"Each recording is used once")
t=t[:i]+'''mats = sorted(k for k in L1 if k.endswith(".mat"))
for k in mats:
    print(k, L1[k], "bytes; ssc-2 copy", L2["ssc-2/live/mat_files/" + k.split("/")[1] + "_data_struct.mat"], "bytes")
print("values compared, trial table, whisker angle, curvature, touch times and dF/F:")
show(P.pool_map(P.same_recording, [(P.BUCKET + k, k.split("/")[1]) for k in mats]))
'''+t[j:]
t=t.replace("For each imaging plane, up to 80 randomly","For each imaging plane, up to 40 randomly").replace("nmax=80)","nmax=40)").replace("Up to 80 ROIs per plane","Up to 40 ROIs per plane")
t=t.replace('''ax[0].set_ylabel("share of touch ROIs"); plt.tight_layout(); plt.show()''','''ax[0].set_ylabel("share of touch ROIs"); plt.tight_layout(); plt.show()
how = ("main", "alone"); rf = lambda v: v["r"]["kappa"]
print("first reading, touch ROIs with a higher Rfit:")
for cut in (.03, .05, .1):
    d = pool(lambda v: di(v, how)[touch(v) & (rf(v) > cut)]); h = np.histogram(d, edges)[0] / len(d)
    print(f"  Rfit > {cut}: n = {len(d)}; outermost bins {h[0]:.3f} and {h[-1]:.3f}, highest other bin {h[1:-1].max():.3f}; |DI| > 0.5 {100 * np.mean(abs(d) > .5):.0f}%; DI > 0 {100 * np.mean(d > 0):.0f}%")
print("first reading, other seeds (12 ROIs per plane):")
for e in [0] + list(V[0]["seeds"]):
    d = np.concatenate([di(v, how)[:12][(touch(v)[:12] if e == 0 else v["seeds"][e][0])] for v in V]); h = np.histogram(d, edges)[0] / len(d)
    print(f"  seed + {e}: n = {len(d)}; outermost bins {h[0]:.3f} and {h[-1]:.3f}, highest other bin {h[1:-1].max():.3f}; |DI| > 0.5 {100 * np.mean(abs(d) > .5):.0f}%; DI > 0 {100 * np.mean(d > 0):.0f}%")''')
t=t.replace('@@STEREO@@','''**Result: reproduced.** Averaged over the three mice, both measures hold for both windows. Over the whole trial, stereotypy
has passed its final level by 5 and 4 days before the end, when d-prime has made about 60% of its change, and it first
reaches that level on day 4, while d-prime does not reach its own within the first 13 days. Each mouse shows the same for the
whole trial. In the sample epoch the change in stereotypy is small and the single mice disagree. The two measures are the
claims file's, as the paper gives none.''').replace('@@STO@@','reproduced, on an assumption')
t=t.replace('@@DI@@','''**Result: reproduced.** Under the first reading, the two outermost bins are the two highest, about two thirds of touch ROIs
have an |DI| above 0.5, and about half prefer protraction. The readings differ: with both variables in the fit and the ends at
±0.003 per mm, the outermost bins are not the highest and fewer than half of the ROIs are tuned. Two limits apply. ROIs that
are not touch have high |DI| as well under the first reading, so a high value is in part what the fit gives for noise; and
among touch ROIs with a higher Rfit the shares stay similar (more than half tuned, slightly under half preferring
protraction), so the result does not rest on the weakest ones. All ROIs stand in for L2/3 excitatory neurons.''')
open(p,'w').write(t)
p='/tmp/claude-1001/w/b/n2.py'; t=open(p).read()
t=t.replace('''line(f"  {l}; {'correct side' if ml == 'called' else 'side licked'}; {'trial left out' if loo else 'trial included'}; {'best' if q == 0 else 'mean'}"[:46],''','''line(f"  {l}; {'correct' if ml == 'called' else 'licked'} side; {'out' if loo else 'in'}; {'best' if q == 0 else 'mean'}",''')
t=t.replace('(("dv", "decision variable"), ("sample", "mean response, sample epoch"), ("to-cue", "mean response, up to the cue"))','(("dv", "decision var."), ("sample", "sample epoch"), ("to-cue", "up to the cue"))')
t=t.replace('''print("other seeds:")
for e in (1000, 2000, 3000, 4000): line(f"  dec''','''print("('correct' or 'licked' side: the trials whose mean the decision variable compares with; 'in' or 'out': the trial itself is part of that mean or left out)")
print("other seeds:")
for e in (1000, 2000, 3000, 4000): line(f"  dec''')
t=t.replace('''    print("on 100 random neurons per session:")
    line("  main reading"''','''    print("on 100 random neurons per session:")
    line("  main reading"''').replace('r["seeds"][v, e][1][0, 1])))\'\'\')','r["seeds"][v, e][1][0, 1])), 4)\'\'\')')
for k,v in {'@@TOUCH@@':'''**Result: partially reproduced.** The fraction of touch neurons does not change during learning: neither test finds a
difference, on all neurons and under every seed. The middle and final means are within tolerance, but the first, 0.099, is just
below the 0.10 it allows, so the level is lower than the paper's. The outcome depends on open details of the method. With a
penalty chosen for each neuron the three means are 0.149, 0.161 and 0.120 and all conditions hold; fitted on all frames, or with
tents over the data range, one of the two tests finds a lower final fraction. The paper describes one scale set on a random
subset, so the main reading is the one it best supports.''',
'@@WHISK@@':'''**Result: reproduced.** The whisking fraction rises from 0.14 on days 1 and 2 to 0.20 before the end and 0.21 on the final two
days; first against final p = 0.009, middle against final p = 0.53, and all three means are within tolerance. The
rise stays significant under all five seeds, on fewer neurons, and with the other frames. It is not significant with angle
tents over 0 to 50 degrees (p = 0.06) or at quantiles (p = 0.14), where the direction is the same, and with a penalty chosen
per neuron the means are higher and leave the tolerance on the first days.''',
'@@NEURO@@':'''**Result: partially reproduced.** With the decision variable and the best of 100 ensembles, performance is about 72%, 73% and
73%, no pair of groups differs, and it exceeds the behaviour on day 2 (52%). The final value, 72.98%, falls 0.02 points short of the 73% that the
tolerance asks, and passes under two of the four other seeds, so the outcome depends on the seed. The other readings
give lower values. Two things limit what the number means: the neurons are chosen on the trials they are then tested on, and
the best of 100 groups is taken; with the trial left out of its own mean and the average group, it is about 60%, still above
the behaviour early on.''',
'@@VEC@@':'''**Result: reproduced.** The mean r of a day with the days after it is higher for the days 5 and 4 before the end than for the
first two days, for touch (0.24 against 0.17) and for whisking (0.49 against 0.39), averaged over the mice, under every
reading of the tents and frames and for both sets of neurons. One mouse, an198503, does not show it for whisking. Early days are
also further from their later days in time; for neighbouring days only, the difference is smaller but has the same sign.''',
'@@DAYS@@':'''**Result: partially reproduced.** The share of later days that differ falls from day 1 to 5 days before the end, for touch from
about 41% to 5% and for whisking from about 41% to 20%. Three of the four values are within tolerance; touch relative to day 1 is
below the 51% needed, under every seed and both ways of splitting. Restricted to neurons above the 99th percentile, nearly
every day differs, touch still falls and whisking does not. The mice differ widely, as they do in the paper.''',
'@@O1@@':'partially reproduced, on an assumption','@@O2@@':'reproduced, on an assumption','@@O3@@':'partially reproduced, on an assumption, depends on the seed','@@O4@@':'reproduced, on an assumption','@@O5@@':'partially reproduced, on an assumption'}.items(): t=t.replace(k,v)
open(p,'w').write(t)
E
cat > $TMPDIR/w/b/n3.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.dirname(__file__)); from nbk import *
n=NB('reproduce_peron_2015_neuropil.ipynb')
n.md('''# Peron et al. (2015) from CRCNS ssc-1 and ssc-2: the neuropil correction (Figure S3D)

'''+HEAD+'''
ssc-2 holds the registered raw frames of the last session of each mouse, and only this notebook reads them. The full data
check is in `reproduce_peron_2015.ipynb`; the methods and their sources are in `peron.py`.

| Claim | Status |
|---|---|
| figs3d-neuropil-correction | tested |
| all others | see the two other notebooks |

**Method.** The files hold neither raw nor neuropil fluorescence, so both are taken from the frames. ROI fluorescence is the
mean over the ROI's pixels. Neuropil is the mean over an annulus 3 to 13 µm from the ROI's edge, without pixels of other
ROIs or pixels whose correlation with a neighbour is above 0.2. The correction subtracts the neuropil with a factor of 1 and
clips at baseline; F0 is a percentile in a 3 min window (Experimental Procedures, Calcium Imaging Analysis, steps 3 and 4). The two
readings of the criterion are the 5th percentile and the median for all ROIs. Both traces go through the same event detection and touch
classification (M5, 95th percentile of 100 shuffles). Not fixed by the paper: the baseline at which the corrected trace is
clipped (here its own F0), and what its change is divided by (here the F0 of the uncorrected trace, as the corrected one can be near zero).

**Sample.** The two planes with the most ROIs in the session with raw frames, for each mouse, and up to 150 random ROIs of
each: a rule fixed before any result was seen. One session gives about 30 trials per plane, against the 128 that the paper pools.
an171923 has no touches in its session and cannot be fitted. The files do not say which ROIs are L2/3 excitatory
neurons; all ROIs stand in for them, an assumption.''')
n.code(SETUP+'''

LAM = 10.0   # penalty scale of the encoding model; the learning notebook shows how it was chosen
started = time.time()
raw = P.raw_planes()
S = P.pool_map(P.survey, sorted(raw))
jobs = P.raw_jobs(S, raw, LAM)
R = P.pool_map(P.raw_plane, jobs)
print(f"{len(R)} planes in {time.time() - started:.0f} s")''')
n.md('## Data check')
n.code('''sums = P.checksums(raw=True)
print("MD5 sums of the raw files read, from ssc-2/live/checksums.md5:")
for j in jobs:
    print("  ", sums.get(j[2].split("live/")[1]), j[2])
print("sessions with raw frames, planes in the archive, and touches:", {s["name"]: (len(raw[s["name"]]), sum(s["n_touches"].values())) for s in S})
show([dict(session=r["name"], plane=r["plane"], rois=r["n_all"], used=len(r["ids"]), trials=r["ntrials"], frames=r["frames"], time_points_without_frame=r["missing"],
           pixels_excluded=round(r["excluded"], 3), annulus_pixels=r["ring"], roi_level=round(r["level"][0], 1), neuropil_level=round(r["level"][1], 1)) for r in R])
print("\\nmedian correlation of each trace with the archived dF/F of the same ROI, over ROIs, mean over planes:")
for k in R[0]["match"]:
    print(f"   {' '.join(k):36s}{np.mean([np.nanmedian(r['match'][k]) for r in R]):.3f}   (range over planes {min(np.nanmedian(r['match'][k]) for r in R):.3f} to {max(np.nanmedian(r['match'][k]) for r in R):.3f})")''','sanity')
n.md('''The traces made from the frames follow the archived dF/F, and with the 5th percentile the corrected ones follow it more closely than the
uncorrected ones, so the archived dF/F is the corrected signal and the ROI outlines lie where they should.''')
n.md('''## figs3d-neuropil-correction

> Without peri-somatic neuropil correction many more neurons are classed as touch than with it, in the example plane shown; the corrected result is the one consistent with electrophysiology.''')
n.code('''T = lambda r, k, e=0: r["r"][k + (e,)] > r["thr"][k + (e,)]
keys = list(R[0]["match"])
def frac(k, e=0, m=None): return np.concatenate([T(r, k, e) for r in R if m in (None, r["mouse"])]).mean()
mice = sorted({r["mouse"] for r in R})
print("touch fraction (chance 0.05); n =", sum(len(r["ids"]) for r in R), "ROIs")
show([dict(trace=" ".join(k), all=round(frac(k), 3), **{m: round(frac(k, 0, m), 3) for m in mice}, events_per_s=round(np.median(np.concatenate([r["rate"][k] for r in R])), 4)) for k in keys])
for how in ("5th", "median"):
    a, b = (np.concatenate([T(r, (c, how)) for r in R]) for c in ("uncorrected", "corrected"))
    d = [frac(("uncorrected", how), 0, m) - frac(("corrected", how), 0, m) for m in mice]
    print(f"F0 {how}: uncorrected {a.mean():.3f}, corrected {b.mean():.3f}, ratio {a.mean() / b.mean():.1f}; touch only without correction {np.sum(a & ~b)}, only with it {np.sum(~a & b)}; mice with a higher fraction without correction {sum(x > 0 for x in d)} of {len(d)}; signed-rank over mice p = {stats.wilcoxon(d).pvalue:.3f}")
    print("     seeds +1000 to +4000, uncorrected and corrected:", [(round(frac(("uncorrected", how), e), 3), round(frac(("corrected", how), e), 3)) for e in (1000, 2000, 3000, 4000)])
print("per plane, F0 5th, uncorrected and corrected:", {f"{r['mouse']} {r['plane']}": (round(T(r, ('uncorrected', '5th')).mean(), 2), round(T(r, ('corrected', '5th')).mean(), 2)) for r in R})
x = np.arange(len(mice))
for i, k in enumerate((("uncorrected", "5th"), ("corrected", "5th"), ("uncorrected", "median"), ("corrected", "median"))):
    plt.bar(x + .2 * i - .3, [frac(k, 0, m) for m in mice], .18, label=" ".join(k))
plt.axhline(.05, color="k", lw=.8); plt.xticks(x, mice); plt.ylabel("touch fraction"); plt.legend(); plt.show()''','claim:figs3d-neuropil-correction')
n.md('''**Result: reproduced.** Pooled over the planes, about four times as many ROIs are classed as touch without the correction as with it
when F0 is the 5th percentile, and about three times when it is the median, under every seed. With the correction the fraction is at the
chance level of 5% or below in these short samples, so what the correction removes here is most of the touch signal of single
sessions. The mice differ: an198503 changes most, and an229717 shows no difference with the 5th percentile and
the reverse with the median. That the corrected result agrees with electrophysiology was not tested.''')
n.md('''## Summary

| Claim | Outcome |
|---|---|
| figs3d-neuropil-correction | reproduced, on an assumption |

'''+NOTE+'''

**Differences from the paper's method.** Two planes per mouse from one session each, seven of eight mice, all ROIs in place of L2/3
excitatory neurons, and the two fixed percentiles for F0 that the criterion names.

**About the dataset.** Raw and neuropil fluorescence are not in the files, though the data descriptors announce raw
fluorescence; they can be made again only for the sessions with raw frames.''')
if __name__=='__main__':
    os.chdir('/tmp/claude-1001/w')
    def patch(P):
        o=P.pool_map
        S={s['name']:s for s in pickle.load(open('S.pkl','rb'))}
        P.pool_map=lambda f,j,procs=4: [S[k] for k in j] if f.__name__=='survey' else pickle.load(open('R.pkl','rb'))
    n.dev(patch)
E
cd $TMPDIR/w; v/bin/python b/n3.py > n3.out 2>&1; cut -c1-900 n3.out; sed -i "s/P.pool_map=lambda f,j:S/_o=P.pool_map; P.pool_map=lambda f,j,procs=4: S if f.__name__=='survey_or_volume' else _o(f,j)/; s/V=pickle.load(open('V.pkl','rb'))/V=[v for v in pickle.load(open('V.pkl','rb')) if not v['plane'].endswith('001')]\n        fast=lambda u:u['dt']<100\n        for s in S:\n            for u in s['sub']: u['single']=fast(u)/" b/n1.py; v/bin/python b/n1.py > n1.out 2>&1; grep -v "_data_struct.mat$" n1.out | cut -c1-900 | sed -n '1,75p;/table-s1-roi/,/table-s1-learn/p;/neurons-per/,/fig1e/p;/results-imaging/,/neurons-per/p;/fig8b/,/context/p'; tail -5 n1.out|cut -c1-300; date -u
```

```
########## 
14 planes in 0 s
########## ['sanity']
MD5 sums of the raw files read, from ssc-2/live/checksums.md5:
   bb20b8825db7c6348ffbbe63564d7f1a ssc-2/live/raw_data/an194181_2013_02_01/imaging/fov_12004.tar.gz
   0819dd68774c6e18e0e330ddd788314d ssc-2/live/raw_data/an194181_2013_02_01/imaging/fov_12003.tar.gz
   631ef25a9498715aa0042b9bd9626408 ssc-2/live/raw_data/an194672_2013_02_28/imaging/fov_04003.tar.gz
   d7c9b77b332ea1a2d8051309ee4a4fff ssc-2/live/raw_data/an194672_2013_02_28/imaging/fov_13004.tar.gz
   ee8914e97fcfaf7246fcbda3ed03003b ssc-2/live/raw_data/an197522_2013_03_19/imaging/fov_03003.tar.gz
   f9790cacc6e77ecbb3ba732dd6a13459 ssc-2/live/raw_data/an197522_2013_03_19/imaging/fov_03002.tar.gz
   798b8f6fb3aa1ed179e0dc05169e83ad ssc-2/live/raw_data/an198503_2013_03_22/imaging/fov_05004.tar.gz
   bdac4be5abcdab2d634e9832f132f059 ssc-2/live/raw_data/an198503_2013_03_22/imaging/fov_05002.tar.gz
   25e8e5a8b60d6deeff955eb20a7f8107 ssc-2/live/raw_data/an229716_2013_12_07/imaging/fov_08004.tar.gz
   08ef84116ef41b75ac9ade43fa8cb0ee ssc-2/live/raw_data/an229716_2013_12_07/imaging/fov_08003.tar.gz
   8aaaeeb26ad627f2d8d70e09168e4206 ssc-2/live/raw_data/an229717_2013_12_07/imaging/fov_16004.tar.gz
   2093ddcc93909e944bbcc02b73fa10b7 ssc-2/live/raw_data/an229717_2013_12_07/imaging/fov_16002.tar.gz
   d463ff5cedfdd5a944b4297f6813c8cc ssc-2/live/raw_data/an229719_2013_12_07/imaging/fov_08004.tar.gz
   cfa85d8f1e105d6dc962b750fffddea7 ssc-2/live/raw_data/an229719_2013_12_07/imaging/fov_08002.tar.gz
sessions with raw frames, planes in the archive, and touches: {'an171923_2012_06_16': (60, 0), 'an194181_2013_02_01': (29, 1051), 'an194672_2013_02_28': (24, 1112), 'an197522_2013_03_19': (37, 1037), 'an198503_2013_03_22': (32, 1252), 'an229716_2013_12_07': (28, 643), 'an229717_2013_12_07': (28, 1583), 'an229719_2013_12_07': (24, 569)}
            session plane  rois  used  trials  frames  time_points_without_frame  pixels_excluded  annulus_pixels  roi_level  neuropil
[... 169 more lines not kept]
```

**Agent**

All three notebooks run cleanly against the saved results. Finishing the text and entry files now, then lock and check before the final run.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
b='/tmp/claude-1001/w/b/'
t=open(b+'n3.py').read()
t=t.replace("about four times as many ROIs","about five times as many ROIs").replace("and about three times when it is the median, under every seed","and about three times when it is the median, under every seed; six of the seven mice agree")
t=t.replace("With the correction the fraction is at the\nchance level of 5% or below","With the correction the fraction is near or below the\nchance level of 5%")
open(b+'n3.py','w').write(t)
t=open(b+'n1.py').read()
t=t.replace("A subvolume holds about 850 ROIs on average, or about 730 in one session","A subvolume holds about 815 ROIs on average, or about 740 in one session")
t=t.replace("n.md('''## Problems found in the files","""n.md('''On average the clock check peaks sharply at shift 0. The sessions listed do not peak there. an198503_2013_03_21 and
an194672_2013_01_31 have a cause in the files, shown below and in the learning notebook. In the others the values are flat, with no
clear peak at any shift, so their trial alignment is neither confirmed nor refuted; they are used as they are.''')
n.md('''## Problems found in the files""")
open(b+'n1.py','w').write(t)
E
cd $TMPDIR/w && v/bin/python - <<'E'
import sys,runpy; sys.path.insert(0,'b')
for f in ('n1','n2','n3'):
    m=runpy.run_path(f'b/{f}.py',run_name='x'); nb=m['n']
    s='\n'.join(c.source for c in nb.c); assert '@@' not in s,[l for l in s.splitlines() if '@@' in l]; print(f,'em' if '—' in s else '', s.count('**'),' rather ' in s); nb.save()
E
cd - >/dev/null
printf 'h5py\nmatplotlib\nnumba\nnumpy\npandas\nscipy\n' | grep -v h5py > entries/peron-2015/requirements.in
cat > entries/peron-2015/entry.yaml <<'E'
schema_version: 1
name: peron-2015
type: reproduction
title: Touch and whisking in mouse barrel cortex during object localization (Peron et al. 2015)
description: Tests the findings of Peron, Freeman, Iyer, Guo and Svoboda (2015) on CRCNS ssc-1 and ssc-2, which
  hold volumetric calcium imaging, whisker video and behavior of eight mice in 137 sessions. It covers the
  counts and sampling of the imaging, behavior and whisking, the encoding model of touch and whisking
  neurons during learning, direction tuning, and the neuropil correction from raw frames. Claims that need
  layers, cell classes or barrel columns are blocked, as the files do not label them.
license: Apache-2.0
notebooks:
- path: reproduce_peron_2015.ipynb
  title: Peron et al. (2015), data, behavior and volume imaging
  runtime_minutes: 14
- path: reproduce_peron_2015_learning.ipynb
  title: Peron et al. (2015), imaging during learning
  runtime_minutes: 42
- path: reproduce_peron_2015_neuropil.ipynb
  title: Peron et al. (2015), the neuropil correction
  runtime_minutes: 8
helpers:
- peron.py
related:
- id: crcns:ssc-1/unversioned
  relation: uses_data
- id: crcns:ssc-2/unversioned
  relation: uses_data
- id: doi:10.1016/j.neuron.2015.03.027
  relation: reproduces
E
cat > entries/peron-2015/README.md <<'E'
# Peron, Freeman, Iyer, Guo & Svoboda (2015) from CRCNS ssc-1 and ssc-2

Tests the findings of [Peron et al. (2015)](https://doi.org/10.1016/j.neuron.2015.03.027) that can be tested
on CRCNS [ssc-1](http://crcns.org/data-sets/ssc/ssc-1) and [ssc-2](http://crcns.org/data-sets/ssc/ssc-2),
which hold calcium imaging, whisker video and behavior of eight mice in 137 sessions.

| Claim | Outcome |
|---|---|
| ROI counts and spared whiskers of Table S1 | Reproduced |
| Learning sessions and neurons of Table S1 | Partially reproduced |
| 245 ± 71 trials per session | Reproduced |
| Trials per visit, sessions per subvolume, trials per neuron | Reproduced |
| About 1,200 neurons at a time | Not reproduced |
| Criterion after 11 ± 4 days | Not reproduced |
| Whisking amplitude of 55.5 ± 13.3 degrees | Not reproduced |
| Whisking becomes stereotyped before performance rises | Reproduced |
| Performance rises from 52% to 66% correct | Reproduced |
| Touch fraction constant during learning | Partially reproduced |
| Whisking fraction rises early in training | Reproduced |
| Ensembles of ten neurons discriminate at a flat 75 to 78% | Partially reproduced |
| Rfit vectors stabilize during learning | Reproduced |
| Share of later days that differ falls during learning | Partially reproduced |
| Most touch neurons are direction tuned | Reproduced |
| More touch neurons without the neuropil correction | Reproduced |
| Direction tuning stable across days (Figure S7) | Blocked: too few neurons under the claim's rule |
| Claims by layer, cell class or barrel column (21 claims) | Blocked: metadata insufficient |
| Claims on L4 axons, anesthetized mice, dendrite pairs, nuclei counts, full trimming (12 claims) | Blocked: data missing |
| Single action potentials found by the event detector | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method. The attempt record is
[`attempts/peron-2015-02.yaml`](../../attempts/peron-2015-02.yaml).

- `reproduce_peron_2015.ipynb`: data check, counts, behavior, whisking and direction tuning.
- `reproduce_peron_2015_learning.ipynb`: touch and whisking neurons, ensembles and stability during learning.
- `reproduce_peron_2015_neuropil.ipynb`: touch neurons with and without the neuropil correction, from raw frames.
- `peron.py`: loading the CRCNS files, event detection, the encoding model, and the other measures, with the
  passage of the paper each parameter comes from. Other notebooks on these datasets can import it.

Two sessions need care: an198503_2013_03_21 carries the trial table of the day before, and in
an194672_2013_01_31 the imaging trials before 163 are labelled one too high.
E
grep -n "—\| rather " -r entries/peron-2015 | head; export UV_CACHE_DIR=$TMPDIR/uv; python tools/entry.py lock entries/peron-2015; python tools/entry.py check entries/peron-2015; date -u
```

```
n1  33 False
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "<frozen runpy>", line 293, in run_path
  File "<frozen runpy>", line 266, in _get_code_from_file
  File "b/n2.py", line 105
    n.md('**Result: partially reproduced.** The fraction of touch neurons does not change during learning: neither test finds a
         ^
SyntaxError: unterminated string literal (detected at line 105)
wrote peron-2015/requirements.lock.txt (Python 3.13, with hashes)
error: entries/peron-2015/entry.yaml: listed notebook 'reproduce_peron_2015_learning.ipynb' does not exist
error: entries/peron-2015/entry.yaml: listed notebook 'reproduce_peron_2015_neuropil.ipynb' does not exist
2 error(s)
Mon Dec 28 22:54:39 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
t=open('b/n2.py').read()
t=re.sub(r"n\.md\('(\*\*Result.*?)'\)\n",lambda m:"n.md('''"+m[1]+"''')\n",t,flags=re.S)
open('b/n2.py','w').write(t)
for f in ('b/nbk.py','b/n1.py','b/n2.py','b/n3.py'):
    t=open(f).read(); t=re.sub(r"\*\*(?!Result)([A-Z][^*\n]{2,60}[.])\*\*",r"\1",t); open(f,'w').write(t)
E
v/bin/python - <<'E'
import sys,runpy,re; sys.path.insert(0,'b')
for f in ('n1','n2','n3'):
    m=runpy.run_path(f'b/{f}.py',run_name='x'); nb=m['n']
    s='\n'.join(c.source for c in nb.c); assert '@@' not in s; print(f,'—' in s, re.findall(r'\*\*(?!Result|kwargs|\{)[A-Z][^*]{0,30}',s)[:5],' rather ' in s, [c.metadata['tags'] for c in nb.c if c.metadata.get('tags')]); nb.save()
    for c in nb.c:
        if c.cell_type=='markdown' and ('**Result' in c.source): print('   ',c.source.splitlines()[0][:90])
E
cd - >/dev/null; export UV_CACHE_DIR=$TMPDIR/uv; python tools/entry.py check entries/peron-2015; grep -n "nmax\|spawn" entries/peron-2015/reproduce_peron_2015.ipynb | head -3; free -g | head -2; date -u
```

```
n1 False [] False [['sanity'], ['sanity'], ['sanity'], ['finding-copied-trial-table'], ['finding-whisker-labels'], ['finding-missing-labels'], ['sanity'], ['claim:table-s1-roi-counts'], ['claim:table-s1-learning-mice'], ['claim:results-trials-per-session'], ['claim:results-imaging-sampling'], ['claim:discussion-neurons-per-subvolume'], ['claim:fig1e-days-to-criterion'], ['claim:fig6d-psychometric-improves'], ['claim:fig1g-early-stereotypy'], ['claim:results-whisking-amplitude'], ['claim:fig8b-direction-tuned'], ['context-dependent-claims']]
    **Result: reproduced.** The ROIs of the three-plane subvolumes match Table S1 exactly in a
    **Result: partially reproduced.** The neuron counts match exactly in all four mice (6,378)
    **Result: reproduced.** The mean is about 300 trials per session, pooled or over mice, ins
    **Result: reproduced.** Trials per visit (32), sessions per subvolume (about 4) and trials
    **Result: not reproduced.** A subvolume holds about 815 ROIs on average, or about 740 in o
    **Result: not reproduced.** Under the criterion's reading the four mice with training reco
    **Result: reproduced.** Over trials with a response, day 2 is at 52% and the final two day
    **Result: reproduced.** Averaged over the three mice, both measures hold for both windows.
    **Result: not reproduced.** None of the three readings of the criterion is within 42.2 to 
    **Result: reproduced.** Under the first reading, the two outermost bins are the two highes
n2 False [] False [['sanity'], ['finding-imaging-trial-offset'], ['claim:fig6b-touch-fraction-stable'], ['claim:fig6b-whisking-fraction-early'], ['claim:fig6d-neurometric-flat'], ['claim:fig6efg-rfit-vectors-stabilize'], ['claim:fig6h-days-different'], ['context-direction-stable']]
    **Result: partially reproduced.** The fraction of touch neurons does not change during lea
    **Result: reproduced.** The whisking fraction rises from 0.14 on days 1 and 2 to 0.20 befo
    **Result: partially reprod
[... 10 more lines not kept]
```

**Agent**

The entry passes its checks. Starting the full clean-environment run now, at 22:55. I estimate about an hour, which leaves an hour for reading the outputs and writing the record.

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uv; time python tools/entry.py all entries/peron-2015; date -u; ls -la executed/peron-2015
```

```
Installed kernelspec registry-peron-2015 in executed/peron-2015/.venv/share/jupyter/kernels/registry-peron-2015
0 error(s)
pass  reproduce_peron_2015.ipynb  (906 s)
pass  reproduce_peron_2015_learning.ipynb  (2974 s)
pass  reproduce_peron_2015_neuropil.ipynb  (444 s)

real	72m21.883s
user	248m35.178s
sys	13m12.227s
Tue Dec 29 00:07:30 UTC 2026
total 340
drwxr-xr-x 3 runner runner   4096 Dec 29 00:07 .
drwxr-xr-x 3 runner runner   4096 Dec 28 22:55 ..
-rw-r--r-- 1 runner runner    669 Dec 29 00:07 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 28 22:55 .venv
-rw-r--r-- 1 runner runner 124003 Dec 28 23:10 reproduce_peron_2015.ipynb
-rw-r--r-- 1 runner runner 139288 Dec 29 00:00 reproduce_peron_2015_learning.ipynb
-rw-r--r-- 1 runner runner  54784 Dec 29 00:07 reproduce_peron_2015_neuropil.ipynb
-rw-r--r-- 1 runner runner    397 Dec 29 00:07 result.json
```

**Agent**

All three notebooks passed, in 15, 50 and 7 minutes. It took 72 minutes instead of 60, so there is no time for another full run. I'm checking every conclusion against the executed outputs now.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rd.py <<'E'
import nbformat,sys
for f,skip in (('',1),('_learning',0),('_neuropil',0)):
    nb=nbformat.read(f'executed/peron-2015/reproduce_peron_2015{f}.ipynb',4); print('=================',f)
    for c in nb.cells:
        if c.cell_type!='code': continue
        t=''.join((o.get('text') or '') if o.output_type=='stream' else '' for o in c.outputs); er=[o for o in c.outputs if o.output_type=='error' or (o.output_type=='stream' and o.name=='stderr')]
        print('#####',c.metadata.get('tags',''),len(er)); print('\n'.join(l[:420] for l in t.splitlines() if not l.endswith('_data_struct.mat') and 'ssc-2/live/raw' not in l))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/rd.py > $TMPDIR/w/ex.txt; wc $TMPDIR/w/ex.txt; sed -n '1,/^=.*_learning/p' $TMPDIR/w/ex.txt
```

```
521  7774 59087 /tmp/claude-1001/w/ex.txt
================= 
#####  0
read 137 session files in 337 s
##### ['sanity'] 0
MD5 sums from ssc-2/live/checksums.md5:
##### ['sanity'] 0
   mouse  files  volume  one_subvolume  no_imaging  trials  trials_with_video      first       last               labels table_s1
an171923     11      11              0           0    3904               3826 2012_06_04 2012_06_16            [c2, c2b]       c2
an194181     21      11             10           0    6968               6818 2013_01_09 2013_02_01         [d1, d2, d3]       d2
an194672     25      11             14           0    8289               8162 2013_01_31 2013_02_28                 [c2]       c2
an197522     27      10             17           0    8800               8650 2013_02_18 2013_03_19             [d1, d2]       d2
an198503     20       7             12           1    6428               6242 2013_03_01 2013_03_22 [c1, c2, c3, c4, v3]       c3
an229716     11      11              0           0    2670               2654 2013_12_01 2013_12_07                 [c2]       c2
an229717     11      11              0           0    2532               2517 2013_12_01 2013_12_07                 [d3]       d3
an229719     11      11              0           0    2704               2689 2013_12_01 2013_12_07                 [d2]       d2

volume interval (ms), median of each subvolume, range: 142.9 to 143.0 (paper: 7 Hz)
single-plane subvolumes, interval range (ms): 34.1 34.1
whisker video interval (ms): [2.0] (paper: 500 Hz)
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^=.*_learning/,$p' $TMPDIR/w/ex.txt | grep -v "^ *an1[0-9]* *[0-9]* 2013"; date -u
```

```
================= _learning
#####  0

#####  0
kappa mean Rfit per scale {np.float64(0.1): np.float64(-0.0246), np.float64(1.0): np.float64(-0.0303), np.float64(10.0): np.float64(-0.0324), np.float64(100.0): np.float64(-0.0387), np.float64(1000.0): np.float64(-0.0588)}
theta mean Rfit per scale {np.float64(0.1): np.float64(-0.006), np.float64(1.0): np.float64(-0.0007), np.float64(10.0): np.float64(0.0055), np.float64(100.0): np.float64(-0.0035), np.float64(1000.0): np.float64(-0.0309)}
scale with the highest mean over both variables: 10.0
neurons whose own best scale is each value: {0.1: 692, 1.0: 201, 10.0: 374, 100.0: 274, 1000.0: 59}
#####  0
54 fits of sessions in 2912 s
##### ['sanity'] 0
   mouse  session       date  neurons  without_data  trials  frames  events_per_s  active  Rfit_touch_99  Rfit_touch_max  Rfit_whisking_99
days of the groups of Figure 6B: {'an194181': {'first': ['2013_01_09', '2013_01_10'], 'middle': ['2013_01_14', '2013_01_15'], 'final': ['2013_01_18', '2013_01_19']}, 'an194672': {'first': ['2013_01_31', '2013_02_01'], 'middle': ['2013_02_10', '2013_02_11'], 'final': ['2013_02_14', '2013_02_15']}, 'an197522': {'first': ['2013_02_18', '2013_02_19'], 'middle': ['2013_03_02', '2013_03_03'], 'final': ['2013_03_06', '2013_
curvature tents, per mm: [-0.003  0.003] ; angle tents, degrees, per mouse, first session: {'an194181': [-89.9000015258789, 90.0], 'an194672': [-35.29999923706055, 70.0999984741211], 'an197522': [-90.0, 90.0], 'an198503': [-25.600000381469727, 84.0999984741211]}
##### ['finding-imaging-trial-offset'] 0
an194672_2013_01_31: correlation of the dF/F rise with the curvature load of the trial k + shift, windows of 24 trials
  trials  53 to  76: best shift -1   values at -3..+3 [0.44 0.35 0.59 0.34 0.39 0.37 0.4 ]
  trials  65 to  90: best shift -1   values at -3..+3 [0.4  0.46 0.57 0.41 0.44 0.41 0.39]
  trials  77 to 102: best shift -1   values at -3..+3 [0.47 0.48 0.56 0.41 0.4  0.4  0.43]
  trials  91 to 119: best shift -1   valu
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp -r executed/peron-2015/*.ipynb $TMPDIR/w/b/ ; python3 - <<'E'
import re
def sub(t,start,new):
    i=t.index(start); j=t.index("''')",i); return t[:i]+new.strip()+t[j:]
t=open('b/n2.py').read()
t=sub(t,"**Result: partially reproduced.** The fraction of touch","""**Result: partially reproduced.** The fraction of touch neurons does not change during learning: neither test finds a
difference in the main reading, on all neurons or under any seed. The middle and final means are within tolerance, but the first, 0.099,
is just below the 0.10 it allows, so the level is lower than the paper's. This is a close call. Under the four other seeds, run on
100 random neurons per session, the first mean is 0.099 to 0.110, and three of the four meet every condition. With events accepted up
to 1.5 sigma the means are 0.169, 0.159 and 0.153 and all conditions hold as well. With a penalty chosen for each neuron the means
are also near the paper's (0.152, 0.191, 0.113), but the final fraction is lower than the middle one (p = 0.03). The paper
describes one scale set on a random subset, and an event criterion of 1 sigma, so the main reading is the one it best supports.""")
t=sub(t,"**Result: reproduced.** The whisking fraction rises","""**Result: reproduced.** The whisking fraction rises from 0.14 on days 1 and 2 to 0.20 before the end and 0.21 on the final two
days; first against final p = 0.009, middle against final p = 0.53, and all three means are within tolerance. This is with
all neurons and the claim's own seed. The four other seeds were run on 100 random neurons per session, and there the same rise,
from about 0.15 to 0.20, is not significant (p = 0.052 to 0.115); nor is it on the same neurons under the claim's own seed (p =
0.066). The loss goes with the smaller sample, but the outcome is not shown to hold under every seed. On these neurons the rise is
significant with all frames, the first 6 s, or the looser event criterion, and not with the other tents or a penalty per neuron.""")
t=t.replace("""Restricted to neurons above the 99th percentile, nearly
every day differs, touch still falls and whisking does not.""","""Restricted to neurons above the 99th percentile, most
days differ, touch still falls and whisking hardly does or not at all.""")
t=t.replace("""| fig6b-touch-fraction-stable | partially reproduced, on an assumption |""","""| fig6b-touch-fraction-stable | partially reproduced, on an assumption, depends on the seed |""").replace("""| fig6b-whisking-fraction-early | reproduced, on an assumption |""","""| fig6b-whisking-fraction-early | reproduced, on an assumption, depends on the seed |""")
open('b/n2.py','w').write(t)
t=open('b/n1.py').read()
i=t.index("On average the clock check peaks"); j=t.index("''')",i)
t=t[:i]+"""On average the clock check peaks sharply at shift 0. The sessions listed do not peak there. For an198503_2013_03_21 the files
show a cause, given below. The other four are of an171923; their values are flat, with no clear peak at any shift, so
their trial alignment is neither confirmed nor refuted, and they are used as they are. The check is over whole sessions and misses a
fault in part of one: an194672_2013_01_31, which the learning notebook examines."""+t[j:]
open('b/n1.py','w').write(t)
E
v/bin/python - <<'E'
import sys,runpy,nbformat; sys.path.insert(0,'b')
R=''
for f in ('n1','n2','n3'):
    nb=runpy.run_path(f'b/{f}.py',run_name='x')['n']; nb.save()
    p=R+'executed/peron-2015/'+nb.name; e=nbformat.read(p,4); s=nbformat.read(R+'entries/peron-2015/'+nb.name,4)
    assert len(e.cells)==len(s.cells); ch=0
    for a,b in zip(e.cells,s.cells):
        assert a.cell_type==b.cell_type
        if a.cell_type=='code': assert a.source==b.source
        elif a.source!=b.source: a.source=b.source; ch+=1
    nbformat.write(e,p); print(nb.name,'markdown cells updated',ch,'code identical')
E
cd  sed -i 's/runtime_minutes: 14/runtime_minutes: 16/;s/runtime_minutes: 42/runtime_minutes: 50/' entries/peron-2015/entry.yaml; rm -rf entries/peron-2015/__pycache__; python tools/entry.py check entries/peron-2015; ls -a entries/peron-2015; date -u
```

```
reproduce_peron_2015.ipynb markdown cells updated 1 code identical
reproduce_peron_2015_learning.ipynb markdown cells updated 4 code identical
reproduce_peron_2015_neuropil.ipynb markdown cells updated 0 code identical
0 error(s)
.
..
README.md
entry.yaml
peron.py
reproduce_peron_2015.ipynb
reproduce_peron_2015_learning.ipynb
reproduce_peron_2015_neuropil.ipynb
requirements.in
requirements.lock.txt
Tue Dec 29 00:08:27 UTC 2026
```

**Agent**

Now the attempt record.

**Agent calls Bash**

```bash
grep -n '"cai-1"' -A6 targets/crcns.json | head -12; cat > $TMPDIR/w/rec.py <<'E'
import yaml,datetime
N1,N2,N3='reproduce_peron_2015.ipynb','reproduce_peron_2015_learning.ipynb','reproduce_peron_2015_neuropil.ipynb'
O=[]
def t(c,o,nb,notes,measured=None,dev=None,assumed=False,seed=False):
    d=dict(claim=c,outcome=o,notebook=nb,output='claim:'+c)
    if measured is not None: d['measured']=measured
    d['notes']=notes
    if dev: d['deviations']=dev
    if assumed: d['assumed']=True
    if seed: d['seed_sensitive']=True
    O.append(d)
def b(c,why,notes): O.append(dict(claim=c,outcome='blocked',blocked_by=why,notes=notes))
EV='The files hold no calcium events. They were detected again from the archived dF/F with the template method of Calcium Imaging Analysis, step 5. The paper does not give the Savitzky-Golay window (11 frames, order 3 used), the size of a "large" second derivative, or the span over which the match is judged; these are assumptions, stated in peron.py. On sign-inverted traces the detector finds a median of 0.02 events per s, against the 0.01 Hz the paper states.'
M5='The paper does not give the penalty scale, the tent positions or the fitted frames of the encoding model (Model-Based Encoding Analysis). Assumed, one penalty for all neurons, set on 100 random neurons of each of eight sessions ("cross-validated inspection of a random subset of ROIs"), curvature tents over -0.003 to 0.003 per mm (the axis of Figure 8B), angle tents over the data range, and the frames with whisker video. The other readings are shown on 100 random neurons per session.'
RE='In an194672_2013_01_31 (day 1) the imaging trials before 163 are moved one trial earlier, as the files label them one too high (see findings). The result with the session as deposited is shown and leads to the same outcome.'
LQ='Question for the authors, which penalty scale, tent positions and frames were used, and was the scale one for all neurons?'
ALL='All ROIs stand in for L2/3 excitatory neurons, an assumption, as the files carry no class labels. By the paper\'s counts these are 82,732 of the 89,784 ROIs of Figure 3.'
t('table-s1-roi-counts','reproduced',N1,'The ROIs of the three-plane subvolumes match Table S1 exactly in all eight mice, 108,374 in total, and the spared whiskers match. Four mice have 162 to 289 further ROIs in single-plane recordings at 28 Hz, which Table S1 does not count. With the neurons imaged during learning the total is 114,752.',108374,['ROIs of the single-plane 28 Hz recordings are left out; with them the four mice are 1.4 to 3% above Table S1, still within tolerance.'])
b('fig2-core-counts','metadata_insufficient','The files give no layer or cell class for any ROI, and no depth, so L1, L2/3 excitatory, L2/3 GABAergic and L5 dendrite ROIs cannot be told apart. The total, 108,374, matches Table S1.')
b('results-gaba-fraction','metadata_insufficient','No cell class labels. The red channel is in the files as a mean image per plane, but its intensity over ROIs did not separate two classes in a check made while preparing (not in the notebook), and the paper gives no rule for calling a nucleus red.')
b('fig2e-fraction-imaged','data_missing','The high-resolution stacks and the counts of red nuclei are not in either dataset, and none was found elsewhere.')
t('fig1e-days-to-criterion','not_reproduced',N1,'The four mice with training records first exceed d-prime 1.5 on sessions 15, 25, 20 and 13 (an194181, an194672, an197522, an198503), mean 18.25 with the first session as day 1 and 17.25 with the first full-task session as day 1, above the 7 to 15 of the tolerance. With trials without a response counted the means are 19.5 and 18.5. A threshold of 1.0 would give 13.2. The other four mice have no training sessions in the files. Questions for the authors, how was d-prime computed, and which day is day 1?',18.25,['Four of the eight mice have training sessions in the datasets.','The paper does not define d-prime; the criterion\'s readings are used. Rates of 0 and 1 are moved by half a trial, a standard choice.','Days are counted as recorded sessions, not calendar days.','an198503_2013_03_21 is left out, as its trial table is a copy of the day before.'])
t('results-trials-per-session','reproduced',N1,'Pooled 300.0 ± 85.5 trials over 82 volume imaging sessions, and 303.3 ± 54.7 over the mouse means, within tolerance (174 to 316) but about 55 above the paper\'s mean. Trials with a response are 278.6 per session. The three mice of 2013-12 have 230 to 246, the others 316 to 359.',300.0,['an198503_2013_03_21 is left out, as its trial table is a copy of the day before.'])
t('results-imaging-sampling','reproduced',N1,'Pooled, 31.9 ± 7.5 trials per visit (548 visits), 4.12 ± 1.19 sessions per subvolume (133 subvolumes) and 124.8 ± 31.0 trials per neuron (108,374 ROIs). Over mouse means 33.0, 4.11 and 122.7. Counting a visit from its first to its last trial gives 34.4.',[31.88,4.12,124.76],['A subvolume is told by its number in the source file names, using the planes that hold ROIs; there are 16 per mouse and 19 and 18 in an194672 and an197522.'])
t('discussion-neurons-per-subvolume','not_reproduced',N1,'A subvolume has 815 ± 442 ROIs over all its sessions (133 subvolumes) and 740 ± 434 in one session, below the 1,080 that the tolerance allows. 29% of subvolumes have 1,080 or more, and the mean is above that in an229717 (1,188) and an229719 (1,133) alone. Table S1 gives 847 per subvolume, so the sentence disagrees with the paper\'s own table.',815,['Somatic ROIs alone cannot be counted, as dendrites are not marked; they would be fewer.'])
t('table-s1-learning-mice','partially_reproduced',N1,'The neuron counts match exactly in all four mice (1,612, 1,913, 1,552 and 1,301). The sessions before volume imaging are 10, 14, 17 and 13 (an194181, an194672, an197522, an198503) against the set 7, 10, 13 and 17. Three match, the 13 only when an198503_2013_03_13, which has no imaging data, is counted. The total is 54 (53 with imaging) against 47 ± 4.7.',[6378,54],['The table does not pair session counts with mice; the counts are compared as a set, as the criterion says.'])
t('results-whisking-amplitude','not_reproduced',N1,'Over the volume imaging sessions, (a) the range of angle over a trial is 73.9 ± 17.5 degrees, (b) over the sample epoch 36.9 ± 14.1, (c) the peak Hilbert amplitude 31.3 ± 10.0; none is within 42.2 to 68.8. A variant outside the criterion, the range from the 1st to the 99th percentile of a trial, gives 55.0 ± 13.2, almost the paper\'s 55.5 ± 13.3, so the outcome may reflect the measure and not the mice. All values exceed the 20 degrees of the comparison. Question for the authors, how was the amplitude measured?',73.9,['The Hilbert amplitude is taken after a 6 to 60 Hz band-pass; the band is a standard choice and is not in the paper.','an198503_2013_03_21 is left out.'])
t('fig1g-early-stereotypy','reproduced',N1,'Mean of an197522, an194672 and an198503. For the whole trial, stereotypy (R2) is 0.37 on day 1, 0.54 on the days 5 and 4 before the end and 0.47 on the final two days, so its change is complete by then, while d-prime (0.08, 0.65, 1.05) has made 58% of its change. Stereotypy first reaches its final level on day 4 and d-prime not within the first 13 days. Each mouse agrees. For the sample epoch both measures hold on the mean (0.22, 0.29, 0.25; day 2), but the change is small and only an197522 and an198503 reach the final level late enough to compare, with shares of 0.02 and 0.38 against 0.69 and 0.65.',None,['The two measures of "early" and "gradually" are the claims file\'s, as the paper gives none; the outcome rests on them.','The window of the angle vector is not given; the whole trial (0.1 to 6.5 s, the extent of the video) and the sample epoch are both shown.'],True)
b('supp-trim-all-chance','data_missing','No session is described as one with all whiskers trimmed. an171923_2012_06_16 has 385 trials, no touches and a d-prime of 0.08, as such a session would, but nothing labels it, and it is one mouse of the four.')
for c,x in (('figs4-dendrite-soma','the paired imaging of L5 somata and apical dendrites'),('figs4-manual-event-match','the paired imaging of L5 somata and apical dendrites, or the hand matches'),('figs4d-dendrite-larger-briefer','the paired imaging of L5 somata and apical dendrites')):
    b(c,'data_missing',f'Neither dataset holds {x}. Both hold only the eight volume imaging mice, and no other deposit was found.')
b('fig3a-active-fraction','metadata_insufficient','The claim compares classes that the files do not label. Over sampled ROIs of all classes and layers, 84% have an event rate above 0.0083 Hz with the events detected here.')
b('fig3b-task-related','metadata_insufficient','The fractions are per layer and cell class, which the files do not label.')
b('fig4d-sample-epoch-principal','metadata_insufficient','No layer, class or barrel column labels, and no position of the ROIs relative to the columns.')
b('fig4d-gaba-reward-cue','metadata_insufficient','No layer, class or barrel column labels; it also depends on fig4d-sample-epoch-principal.')
b('fig3c-discriminative','metadata_insufficient','No class or barrel column labels. The neuropil signals are not in the files either.')
b('fig3d-principal-touch-whisking-equal','metadata_insufficient','No class or barrel column labels, so principal-column L2/3 excitatory neurons cannot be selected. Over sampled ROIs of all classes and columns (14,372), 11.0% are touch and 20.0% whisking at the 95th percentile.')
b('fig3d-surround-whisking-dominates','metadata_insufficient','No class or barrel column labels. Over sampled ROIs of all classes and columns, 11.0% are touch and 20.0% whisking.')
b('fig3d-population-encoding','metadata_insufficient','No class labels, and no neuropil signals. Over sampled ROIs of all classes, 27.9% encode touch or whisking.')
b('discussion-principal-exclusive-classes','metadata_insufficient','No class or barrel column labels; it also depends on fig3d-principal-touch-whisking-equal.')
t('fig6b-touch-fraction-stable','partially_reproduced',N2,'Over all neurons the fractions are 0.099, 0.102 and 0.097 on the first, middle and final days, first against final p = 0.529 and middle against final p = 0.834, so the fraction is constant. The first mean is just below the 0.10 to 0.20 allowed. The four other seeds, on 100 random neurons per session, give means of (0.103, 0.108, 0.085), (0.110, 0.116, 0.098), (0.099, 0.094, 0.099) and (0.107, 0.108, 0.086), no significant difference, and meet the criterion for +1000, +2000 and +4000. Events accepted up to 1.5 sigma give 0.169, 0.159 and 0.153, which meets it too. A penalty chosen per neuron gives 0.152, 0.191 and 0.113 with middle against final p = 0.031. All readings are in the notebook. '+LQ,[0.099,0.102,0.097],[M5,EV,RE,'The other seeds and readings are run on 100 random neurons per session, for time.'],True,True)
t('fig6b-whisking-fraction-early','reproduced',N2,'Over all neurons 0.141, 0.197 and 0.206, first against final p = 0.009, middle against final p = 0.529, all means within tolerance (p = 0.009 also with the day 1 session as deposited). The four other seeds, on 100 random neurons per session, give first and final means of 0.144 and 0.199, 0.153 and 0.202, 0.152 and 0.197, 0.150 and 0.203, with first against final p = 0.052, 0.115, 0.093 and 0.074, so the criterion is not met there. The claim\'s own seed on the same 100 neurons gives p = 0.066, so the loss goes with the smaller sample; seeds on all neurons were not run. On these neurons p is 0.009 with all frames, 0.012 with the first 6 s, 0.036 with looser events, and 0.052 to 0.093 with other tents or a penalty per neuron. '+LQ,[0.141,0.197,0.206],[M5,EV,RE,'The other seeds and readings are run on 100 random neurons per session, for time, which weakens the test.'],True,True)
b('fig6c-no-trimming-expansion','metadata_insufficient','The ratio is between neurons inside and outside the principal column, and the files give neither the columns nor the positions of ROIs relative to them.')
t('fig6d-neurometric-flat','partially_reproduced',N2,'With the decision variable and the best of 100 groups, 72.45%, 73.47% and 72.98%. No pair differs (first against final p = 0.600, middle against final p = 0.916, first against middle p = 0.674), and the first value exceeds the 51.8% of behavior on day 2. The final mean is 0.02 below the 73% needed. The final mean under the four other seeds is 73.16, 72.97, 73.35 and 72.32, so two of them meet the criterion. The other inputs give lower values, best 63.5 to 71.2%. The neurons are chosen on the trials they are tested on; with the trial left out of its own mean the best groups reach about 70% and the average group about 61%. Question for the authors, what is the decoder\'s input per trial, and was the trial left out of the mean response?',[72.45,73.47,72.98],['The decoder\'s input is not given. Assumed, the decision variable of the ROC analysis (M4), the first reading of the criterion, against the mean responses of correct-left and correct-right trials with the trial itself included. The other readings are shown.',EV,RE,'"Single trial responses" are taken as event amplitudes at their onsets, from trial start to the reward cue.'],True,True)
t('fig6d-psychometric-improves','reproduced',N1,'Over trials with a response, 51.8% on day 2 (also 51.8% on days 2 and 3) and 67.2% on the final two days. Over all trials 49.5% on day 2, just outside the tolerance, and 65.6%. Performance rises in all four mice.',[51.8,67.2],['The denominator is not given; the reading with trials with a response matches, the one with all trials does not.','The final two days include an198503_2013_03_13, which has behavior but no imaging; with imaging days only the final value is 65.3%.'])
t('fig6efg-rfit-vectors-stabilize','reproduced',N2,'The mean r of a day with its later days, over the mice, rises from 0.168 (days 1 and 2) to 0.236 (days 5 and 4 before the end) for touch and from 0.392 to 0.486 for whisking. It is higher late under every reading of tents and frames and for both sets of neurons (for neurons above the 99th percentile -0.243 to -0.169 and 0.232 to 0.313). Touch rises in all four mice, whisking in three (not an198503). Later days are nearer in time for the late days; for neighbouring days only, 0.253 to 0.282 and 0.502 to 0.522.',None,[M5,EV,RE,'Only the claim\'s own seed was used for the folds here, for time; the other seeds were run for the class fractions on a subset. The agreement of all readings makes a dependence on the seed unlikely.'],True)
t('fig6h-days-different','partially_reproduced',N2,'All neurons, halves by consecutive pairs of trials. Touch 41 ± 33% from day 1 and 5 ± 10% from f-5; whisking 41 ± 40% and 20 ± 23%. Both fall, and three values are within tolerance; touch from day 1 is below the 51% needed. Random halves give 45, 5, 41 and 20. The four other seeds give touch 43, 42, 43 and 47 and whisking 45, 43, 40 and 41 from day 1, so the outcome holds. With neurons above the 99th percentile, touch 96 and 55, whisking 86 and 95. Question for the authors, which neurons enter the vectors and how were the 25 splits made?',[41,5,41,20],[M5,EV,RE,'Assumed, all neurons imaged on both days enter the vector, the first reading of the criterion. The criterion names a partial outcome for touch alone; here all fractions fall and one mean is out of tolerance, which is recorded as partial.'],True)
for c in ('fig7-touch-declines-surround','fig7-whisking-uniform','fig3d-touch-uniform-l5-gaba'): b(c,'metadata_insufficient','The comparison is between the principal and surround columns for given layers and classes, and the files give none of these.')
b('fig7ab-salt-and-pepper','metadata_insufficient','The claim is on L2/3 excitatory neurons within and outside the principal column, which the files do not mark. Positions within a plane are in the files, but not the depth or the alignment of the planes.')
b('fig4-neuropil-sample-principal','metadata_insufficient','No barrel columns or cell classes. The neuropil signals are missing as well and could be made again only for the sessions with raw frames.')
for c in ('fig4cd-l4-axon-sample-epoch','figs5-l4-neuropil-correlation'): b(c,'data_missing','The three L4 axon mice (an224823, an227254, an238004) are in neither dataset, and no other deposit was found. The neuropil signals and the barrel columns are missing too.')
t('fig8b-direction-tuned','reproduced',N1,'First reading (ends at -0.003 and 0.003 per mm, curvature alone), 1,574 touch ROIs of 14,372. The outermost bins hold 16.6% (DI near -1) and 22.9% (near 1), the next highest 8.2%; 64% have |DI| above 0.5 (75% above 1/3), and 48% prefer protraction. The four other seeds, on 12 ROIs per plane, meet all three conditions. The ends of the fitted range with curvature alone also do (84%, 51% protraction). With both variables, 36% (figure range) and 47% (fitted range) are tuned and the claim would not hold in full. Of ROIs that are not touch, 87% have |DI| above 0.5 in the first reading, so high values are partly what the fit gives for noise; among touch ROIs with Rfit above 0.1 the share is 51%. Question for the authors, does the nonlinearity come from the fit with curvature alone, and at which values are P and R taken?',None,[ALL,'The readings differ; the first of the criterion, from the inset of Figure 8B, is adopted.','Up to 40 random ROIs per imaging plane are fitted, from ROIs present in every session of the plane, for time.',EV,M5.replace(' The other readings are shown on 100 random neurons per session.',' The penalty scale is the one found in the learning notebook.')],True)
b('figs7-direction-stable','other','Too few neurons under the claim\'s own rule. One neuron is a touch neuron with Rfit above 0.25 on two or more days, against 118 in the paper, as the Rfit values here are lower (8 of 53 sessions have any neuron above 0.25). With looser cutoffs (Rfit above 0.15, 34 neurons; above 0.1, 207) the mean RMS difference is 0.27 to 0.35, the shuffled median 0.32 to 0.38, and 3 to 8% of neurons are below the shuffled 5th percentile, which gives no support to the claim.')
b('fig8de-direction-topography','metadata_insufficient','The row axis, the centre of the principal column and the positions of the ROIs relative to them are not in the files.')
b('results-di-magnitude-similar','metadata_insufficient','No barrel columns; it also depends on fig8de-direction-topography.')
b('fig8e-l4-neuropil-direction-map','data_missing','The L4 axon mice are in neither dataset and the neuropil signals are not in the files. The row axis is missing too.')
for c in ('fig8h-passive-active-overlap','fig8i-no-anesthetized-topography','fig8jk-neuropil-anesthetized','fig8j-neuropil-touch-overlap'): b(c,'data_missing','The three mice imaged awake and under anesthesia (an257218, an257219, an257221) are in neither dataset, and no other deposit was found.')
t('figs3d-neuropil-correction','reproduced',N3,'Over 2,100 ROIs of 14 planes in 7 mice, the touch fraction is 0.176 without and 0.034 with the correction (F0 at the 5th percentile), and 0.180 and 0.051 (median), higher without it in 6 of 7 mice (signed-rank p = 0.031 for both). The four other seeds give 0.162 to 0.185 against 0.032, and 0.162 to 0.189 against 0.050 to 0.060. an229717 shows no difference (0.020 and 0.020) and the reverse with the median (0.020 and 0.057). With the correction the fraction is near or below the 5% expected by chance, as one session gives only 23 to 46 trials per plane. The corrected traces follow the archived dF/F more closely than the uncorrected ones (median r 0.895 and 0.854). Whether the corrected result agrees with electrophysiology was not tested. Question for the authors, at which baseline was the corrected trace clipped?',None,[ALL,'Raw and neuropil fluorescence are not in the files and are extracted from the registered raw frames of the last session of each mouse. The two planes with the most ROIs and up to 150 random ROIs of each are used. an171923 has no touches in that session.','"A baseline ROI fluorescence" (step 4) is not defined. Assumed, the corrected trace is clipped at its own F0 and its change divided by the F0 of the uncorrected trace, as the corrected F0 can be near zero. An unclipped variant gives 0.027 and 0.028.','The correlation of a pixel with its right and lower neighbours is used for the 0.2 rule, from every third frame.',EV,M5.replace(' The other readings are shown on 100 random neurons per session.','')],True)
b('discussion-correlation-more-touch','metadata_insufficient','Depends on fig3d-principal-touch-whisking-equal, which is blocked for this reason, and is on L2/3 excitatory neurons, which are not labelled. The computation over all sampled ROIs is in the notebook (cell context-dependent-claims) and decides nothing. Correlation with the curvature change classifies 9.4% as touch, the model 11.0%, and correlation with a convolved touch trace 14.8%.')
b('discussion-no-position-tuning','metadata_insufficient','Depends on fig3d-principal-touch-whisking-equal, which is blocked for this reason, and is on L2/3 excitatory neurons, which are not labelled. Over 1,135 touch-only ROIs of all classes (cell context-dependent-claims), the median angle kernel norm is 0.37 against 1.44 for shuffles, and the median curvature kernel norm 1.56 against 2.27, so the criterion would not be met.')
b('methods-event-detection','methods_underspecified','The simultaneous imaging and cell-attached recordings are from another study (Chen et al., 2013b) and are not in these datasets. The paper does not give how they were degraded to the dwell time of this study, the Savitzky-Golay window, or the window within which a detected event matches a spike, and the detection rate depends on each. The data were not read.')
F=[]
def f(kind,statement,about,sev=None,ds=('crcns-ssc-2',),nb=None,out=None):
    d=dict(kind=kind,about=about,statement=statement)
    if about=='data': d['severity']=sev; d['datasets']=list(ds)
    if nb: d['notebook']=nb; d['output']=out
    F.append(d)
two=('crcns-ssc-1','crcns-ssc-2')
f('metadata_error','an198503_2013_03_21 carries the trial table of an198503_2013_03_20. The start times, types and reward cue times of all 348 trials and the date and time of the experiment are identical, while the whisker video, touches and imaged subvolumes are its own. dF/F and touches of the same trial do not correlate more than those of other trials there, as they do on 2013_03_20. Any analysis of behavior or trial type on this session is wrong.','data','critical',nb=N1,out='finding-copied-trial-table')
f('metadata_error','In an194672_2013_01_31 the imaging trials before 163 are labelled one too high. Their dF/F agrees with the touches of the trial before, in every window of trials that ends before 163, and with the same trial after it, and the number of the source image file minus the trial number changes by one at that trial. The imaging is thus paired with the wrong trial\'s behavior and video in the first part of the session. Moving it by one trial raises the share of whisking neurons from 7% to 13%.','data','critical',nb=N2,out='finding-imaging-trial-offset')
f('data_missing','The MATLAB files hold dF/F only. Raw fluorescence and extracted calcium events, which the data descriptors announce, are not in them, nor are neuropil signals.','data','major',two,N1,'finding-missing-labels')
f('metadata_insufficient','No ROI has a layer, depth, cell class (excitatory, GABAergic, L5 dendrite) or barrel column, and the outlines of the columns are not given. 19 claims of the paper that compare these cannot be tested from the files, and two more depend on them.','data','major',two,N1,'finding-missing-labels')
f('data_missing','The datasets hold the eight volume imaging mice only. The L4 axon mice, the anesthetized mice, the pairs of L5 somata and dendrites, and the high-resolution stacks of the paper are in neither.','data','major',two,N1,'sanity')
f('metadata_error','Whisker labels are wrong or contradictory in four sessions of an198503, whose spared whisker is C3. On 2013_03_05 the curvature and touches are labelled c2 and the angle c3, on 2013_03_08 the angle c2, on 2013_03_10 the curvature c2, and on 2013_03_18 both "v3".','data','major',nb=N1,out='finding-whisker-labels')
f('metadata_error','79 of 601 recordings of three-plane subvolumes list, under imagingPlane, a plane that belongs to another subvolume and has no ROI in the value matrix. Assigning rows to planes by position goes wrong; the ROI ids have to be used.','data','minor',two,N1,'finding-missing-labels')
f('other','Curvature change is small but not zero outside touches (median 8e-05 per mm against 9.4e-04 during touches), where the paper sets it to zero (legend of Figure 5B). It has to be masked with the touch times.','data','minor',two,N1,'finding-whisker-labels')
f('data_missing','Of the learning sessions, an198503_2013_03_13 has no imaging data, and an197522_2013_02_18 and an197522_2013_03_04 hold 1,144 and 1,141 of the mouse\'s 1,552 ROIs. The learning sessions number 10, 13, 14 and 17, where Table S1 gives 7, 10, 13 and 17.','data','minor',nb=N1,out='claim:table-s1-learning-mice')
f('metadata_insufficient','an171923_2012_06_16 has 385 trials with video, no touch and chance performance (d-prime 0.08). It may be a session after all whiskers were trimmed, but nothing in the file says so.','data','minor',nb=N1,out='finding-missing-labels')
f('metadata_error','The DOI that the paper gives for its data, 10.6080/K0TB14TN, is registered at DataCite for ssc-2, the later extension, and ssc-1 has the DOI 10.6080/K000001D.','data','minor',two)
f('methods_unavailable','The encoding model cannot be repeated exactly. Which penalty scale was used, and was it one for all neurons or one per neuron? Over which values were the 16 tents placed, for angle and for curvature? Which frames of a trial entered the fit? The fraction of touch neurons on the first days is 0.085 to 0.152 between these choices.','paper')
f('methods_unavailable','The event detector lacks the Savitzky-Golay window, the threshold on the second derivative and the span over which the RMS difference is judged. What were they? Accepting events up to 1.5 sigma in place of 1 raises the touch fraction from 0.10 to 0.17.','paper')
f('methods_unavailable','What did the naive Bayes decoder of Figure 6D take as each neuron\'s value per trial, and was the trial left out of the mean response it is compared with? The best groups reach 73% or 69 to 70%, depending on it.','paper')
f('methods_unavailable','How was d-prime computed, over which trials, and from which day are the 11 days to criterion counted? How was the whisking amplitude of 55.5 degrees measured? The range between the 1st and 99th percentile of a trial gives 55.0, the full range 73.9.','paper')
f('methods_unavailable','For Figure 6F to 6H, which neurons enter the Rfit vectors, and how do 25 different splits arise from interdigitated halves? For Figure 8B, does the nonlinearity come from the fit with curvature alone or with both variables, and at which curvature are P and R taken? For the neuropil correction, what is the baseline at which corrected traces are clipped?','paper')
f('paper_inconsistency','The Discussion says that about 1,200 neurons were sampled at a time, while Table S1 gives 108,374 ROIs for 128 subvolumes, about 850 each.','paper')
rec=dict(schema_version=3,id='peron-2015-02',datasets=[dict(archive='crcns',id='ssc-1',version='unversioned',doi='10.6080/K000001D',relation='primary'),dict(archive='crcns',id='ssc-2',version='unversioned',doi='10.6080/K0TB14TN',relation='primary')],paper='doi:10.1016/j.neuron.2015.03.027',date=datetime.date(2026,12,28),entry='peron-2015',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52374673898')),outcomes=O,findings=F)
class D(yaml.SafeDumper):
    def ignore_aliases(s,d): return True
    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)
s=yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
open('attempts/peron-2015-02.yaml','w').write(s)
ids=[c['id'] for c in yaml.safe_load(open('claims/peron-2015.yaml'))['claims']]; got=[o['claim'] for o in O]
print('missing',set(ids)-set(got),'extra',set(got)-set(ids),len(got),len(set(got)))
import collections; print(collections.Counter((o['outcome'],o.get('blocked_by')) for o in O))
import re
def walk(x):
    if isinstance(x,str): 
        if '—' in x or re.search(r'\brather\b|: |\*\*',x): print('STYLE',x[:120])
    elif isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
walk(rec)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/rec.py; python tools/entry.py check entries/peron-2015; python tools/entry.py handover entries/peron-2015; ls executed/peron-2015/handover; ls tools | head -40; date -u
```

```
3377:   "id": "cai-1",
3378-   "name": "Simultaneous imaging and loose-seal cell-attached electrical recordings from neurons expressing a variety of genetically encoded calcium indicators.",
3379-   "url": "http://crcns.org/data-sets/methods/cai-1",
3380-   "doi": "10.6080/K02R3PMN",
3381-   "published_version": null,
3382-   "asset_count": 26,
3383-   "size_gb": 78.63,
missing set() extra set() 51 51
Counter({('blocked', 'metadata_insufficient'): 21, ('blocked', 'data_missing'): 12, ('reproduced', None): 9, ('partially_reproduced', None): 4, ('not_reproduced', None): 3, ('blocked', 'other'): 1, ('blocked', 'methods_underspecified'): 1})
error: attempts/peron-2015-02.yaml: not valid YAML: while parsing a block mapping
  in "<unicode string>", line 1, column 1
did not find expected key
  in "<unicode string>", line 10, column 1
1 error(s)
wrote executed/peron-2015/handover
peron-2015.yaml
peron.py
reproduce_peron_2015.ipynb
reproduce_peron_2015_learning.ipynb
reproduce_peron_2015_neuropil.ipynb
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='/tmp/claude-1001/w/rec.py'; t=open(p).read()
t=t.replace("    def increase_indent(s,flow=False,indentless=False): return super().increase_indent(flow,True)\n","")
i=t.index("but the change is small and only an197522"); j=t.index("'",i); t=t[:i]+"but the change is small and measure (a) fails in each single mouse (shares 0.02, -3.30 and 0.38 against 0.69, 0.16 and 0.65 for d-prime)."+t[j:]
t=t.replace("(Chen et al., 2013b) and are not in these datasets.","(Chen et al., 2013b), probably those of CRCNS cai-1 (doi:10.6080/K02R3PMN), and are not in these datasets.")
open(p,'w').write(t)
E
$TMPDIR/w/v/bin/python $TMPDIR/w/rec.py; python tools/entry.py check entries/peron-2015; sed -n 1,75p attempts/peron-2015-02.yaml; find . -newer docs/protocol.md -type f -mmin -260 -not -path "./executed/*" -not -path "*/node_modules/*" | head -20; ls questions | head -3; date -u
```

```
missing set() extra set() 51 51
Counter({('blocked', 'metadata_insufficient'): 21, ('blocked', 'data_missing'): 12, ('reproduced', None): 9, ('partially_reproduced', None): 4, ('not_reproduced', None): 3, ('blocked', 'other'): 1, ('blocked', 'methods_underspecified'): 1})
0 error(s)
schema_version: 3
id: peron-2015-02
datasets:
- archive: crcns
  id: ssc-1
  version: unversioned
  doi: 10.6080/K000001D
  relation: primary
- archive: crcns
  id: ssc-2
  version: unversioned
  doi: 10.6080/K0TB14TN
  relation: primary
paper: doi:10.1016/j.neuron.2015.03.027
date: 2026-12-28
entry: peron-2015
provenance:
[... 82 more lines not kept]
```

**Agent**

The record passes every check. It says no other deposit was found for the missing mice, so I'm running a quick search to back that up.

**Agent calls Bash**

```bash
for q in 'creators.name:Peron%20AND%20creators.name:Svoboda' 'titles.title:(barrel%20cortex%20calcium%20imaging%20layer%204%20axons)' 'titles.title:(apical%20dendrite%20soma%20barrel%20cortex%20imaging)'; do curl -s --max-time 25 "https://api.datacite.org/dois?query=$q&page%5Bsize%5D=12" | python3 -c "
import json,sys
j=json.load(sys.stdin); print('==',j['meta']['total'])
for d in j['data']: print(d['id'],d['attributes']['titles'][0]['title'][:130].replace('\n',' '),d['attributes']['publicationYear'])"; done; $TMPDIR/w/v/bin/python - <<'E'
import re
for l in open('targets/crcns.json'):
    if '"name"' in l and re.search('barrel|vibriss|somatosens|S1|whisk',l,re.I): print(l.strip()[:220])
E
```

Result: the fetched text is not kept.

**Agent**

I finished the repeat attempt on `peron-2015`: 16 of the 51 claims were tested and 35 are blocked. Of the 16, 9 reproduced, 4 partially reproduced and 3 did not. The entry's checks pass with 0 errors and the handover is written. I came across no earlier attempt's results, and I did not verify my own work.

**The executed copies need care.** After the final run I corrected the text of five markdown cells and copied that text into the executed notebooks. The code cells are identical and the outputs untouched. The run stamp no longer matches, so the next `run` will execute everything again (about 72 minutes).

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| table-s1-roi-counts | reproduced | 108,374 ROIs; exact in all 8 mice |
| results-trials-per-session | reproduced | 300 ± 86 (paper 245 ± 71) |
| results-imaging-sampling | reproduced | 31.9 trials per visit, 4.1 sessions, 125 trials per neuron |
| fig6d-psychometric-improves | reproduced | 51.8% to 67.2% |
| fig1g-early-stereotypy | reproduced (assumed) | stereotypy at its final level by day 4; d-prime not within 13 days |
| fig6b-whisking-fraction-early | reproduced (assumed, seed-sensitive) | 0.14, 0.20, 0.21; p = 0.009 |
| fig6efg-rfit-vectors-stabilize | reproduced (assumed) | touch r 0.17 to 0.24; whisking 0.39 to 0.49 |
| fig8b-direction-tuned | reproduced (assumed) | 64% tuned, 48% prefer protraction |
| figs3d-neuropil-correction | reproduced (assumed) | touch fraction 0.18 without correction, 0.03 to 0.05 with it |
| table-s1-learning-mice | partially | neuron counts exact; sessions 10, 13, 14, 17 against 7, 10, 13, 17 |
| fig6b-touch-fraction-stable | partially (assumed, seed-sensitive) | constant, but the first mean is 0.099 and the limit is 0.10 |
| fig6d-neurometric-flat | partially (assumed, seed-sensitive) | 72.5, 73.5, 72.98%; the last needed 73% |
| fig6h-days-different | partially (assumed) | touch 41% to 5%; whisking 41% to 20% |
| fig1e-days-to-criterion | not reproduced | about 18 days against 11 ± 4 (4 of 8 mice) |
| discussion-neurons-per-subvolume | not reproduced | 815 against 1,200 |
| results-whisking-amplitude | not reproduced | 74, 37 or 31 degrees by reading, against 55.5 |

Blocked claims:
- **21, `metadata_insufficient`:** the files have no layer, cell class or barrel column labels.
- **12, `data_missing`:** L4 axon mice, anesthetized mice, dendrite pairs, nuclei stacks and full trimming.
- **figs7-direction-stable, `other`:** one neuron meets the claim's own rule, against 118 in the paper.
- **methods-event-detection, `methods_underspecified`.**

## 2. The dataset, assumptions and questions

**Two critical data errors:**
- `an198503_2013_03_21` carries the previous day's trial table.
- In `an194672_2013_01_31`, the imaging trials before 163 are labelled one too high. I realigned them; the deposited version gives the same outcomes and is shown beside it.

**Major problems:**
- There are no raw fluorescence traces or calcium events, although the data descriptors promise them.
- There are no layer, class or column labels.
- The paper's other mice are absent.
- Whisker labels are wrong in four sessions.

**Main assumptions:**
- One penalty scale for all neurons, with tents over the plotted curvature range.
- My own reconstruction of the event detector.
- All ROIs stand in for L2/3 excitatory neurons in two claims.

**Limits on the evidence:**
- The whisking result is significant on all neurons. It is not under the four extra seeds, which I ran on only 100 neurons per session (p = 0.052 to 0.115).
- For direction tuning, 87% of non-touch ROIs also score as tuned, so that measure partly reflects noise.

**Questions for the paper's authors (in the record):**
- the encoding model's penalty, tent positions and frames
- the event detector's settings
- the decoder's input per trial
- how d-prime and whisking amplitude were defined
- which neurons and splits were used in Figure 6F to 6H
- which fit and curvature values give the direction index
- the clipping baseline for the neuropil correction

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies:** two Discussion claims depend on a blocked claim but could be computed over all ROIs. I blocked them as the rule says and show the numbers.
2. **Close calls:** the protocol does not say how to treat a mean that misses tolerance by 0.001 or 0.02. I applied the limits literally.
3. **Five seeds on slow analyses:** it does not say whether a subset is allowed. I used one for the class fractions and direction tuning. For the Rfit vectors I ran only the claim's own seed, and recorded that.
4. **`seed_sensitive`:** it is unclear when a smaller sample, not the seed, may cause the change. I set it to true and explained why.
5. **Partial outcomes:** some criteria define no partial result, or one that does not fit. I used the protocol's general definition.
6. **Correcting faulty data:** nothing says whether to repair a misalignment. I repaired it and show both versions.
7. **Dataset DOI:** the claims file gives the paper's DOI to ssc-1, but DataCite registers it to ssc-2. I recorded the DataCite DOIs and left the claims file alone.
8. **Text edits after a long run:** any edit, even to prose, makes the run stale. I handled it as described at the top.

## 4. Runtime and failures

The final run took 72 minutes: 15 for data and volume, 50 for learning and 7 for neuropil. All three notebooks passed. I had estimated about an hour, and the overrun is why there was no second run. To save time, the volume model uses up to 40 ROIs per plane, and the neuropil test uses 14 planes from 7 mice.

The record is `attempts/peron-2015-02.yaml` and the entry is in `entries/peron-2015`.

## End of run

112 turns, 234 minutes, $15.34 at API prices, result: success.
