# mccallum-2017 · author · run 51968947281

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper claims entries attempts docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/mccallum-2017.yaml docs/archives/sparc.md
```

```
<persisted-output>
Output too large (80.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/203219be-445d-4bc8-a706-4de7bde87e97/tool-results/bmckdkf61.txt

Preview (first 2KB):
Sat Dec 26 15:52:53 UTC 2026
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

```
<persisted-output>
Output too large (46KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/203219be-445d-4bc8-a706-4de7bde87e97/tool-results/bifqnljro.txt

Preview (first 2KB):
# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
# below stands for them.
#
# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
# described in the Methods and not published there. It names the public package UltraMegaSort2000
[... 11 more lines not kept]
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
 "file_path": "claims/mccallum-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for McCallum, Sui, Qiu, Marmerstein, Zheng, Eggers, Hu, Dai & Durand (2017), Scientific
2	# Reports, on SPARC dataset 48 (same title, version 1, doi:10.26275/t4ng-2zm6).
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
5	#
6	# Text read: the version of record as open-access JATS from Europe PMC (PMC5601469), with main
7	# text, Methods, legends and Tables 1 and 2, and the text of the Supplementary Information PDF
8	# (Supplementary Figures 1 to 7), both in paper/10.1038-s41598-017-10639-w.txt. No PDF or image
9	# was supplied, and attempts to fetch the figures from the publisher, PMC and Europe PMC were
10	# refused, so NO FIGURE WAS SEEN. What only an image holds is therefore missing here: the table
11	# inside Figure 3d (firing rate of each group before, at the end of and after hypoxia, with
12	# standard deviations), and the plotted values of Figures 2a, 4, 5 and 8. No expected value
13	# below stands for them.
14	#
15	# Code: the paper links no code of its own. Its MATLAB clustering algorithm (fuzzy c-means) is
16	# described in the Methods and not published there. It names the public package UltraMegaSort2000
17	# (UMS2000; Hill et al., reference 41) and the functions of it that gave Tables 1 and 2. The
18	# copy at github.com/danamics/UMS2K, commit 07e99b11e12a874d044e1367e548baeeb63e507b, was read
19	# for what those functions compute and for the package defaults. The paper does not say which
20	# version or parameters it used. The package's default correlation bin (2 ms) and maximum lag
[... 593 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/sparc.md; ls . paper claims entries attempts docs docs/archives
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/203219be-445d-4bc8-a706-4de7bde87e97/tool-results/bp42d1ypv.txt

Preview (first 2KB):
# SPARC

- **Datasets.** A dataset on the SPARC Portal (`sparc.science`), the data
  portal of the NIH SPARC program on the peripheral nervous system and the
  organs it controls. SPARC publishes through Pennsieve Discover, and a
  dataset is named by its Pennsieve Discover id:
  `https://sparc.science/datasets/206` is `SPARC:206`, in folders
  `sparc-206`. Many SPARC datasets are computational models, scaffolds or
  tools, not experiments. So the registry's list, `targets/sparc.json`, is
  built from chosen ids by `tools/build_sparc_targets.py`. For now it holds
  three experimental datasets whose paper is in PubMed Central, to test the
  pipeline on SPARC. The builder reads each dataset's metadata, versions and
  file list from Pennsieve Discover's public API
  (`https://api.pennsieve.io/discover/datasets/<id>`). The papers are the
  dataset's related publications marked `IsDescribedBy` (and
  `IsReferencedBy`, `IsSupplementTo` or `IsDocumentedBy`). SPARC's own DOIs
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 12000 docs/archives/sparc.md | tail -c 10000; ls . paper claims entries attempts docs docs/archives questions papers/datasets papers/author-notes | head -150; cat papers/datasets/mccallum-2017.yaml; ls papers/author-notes/ 2>&1 | grep mcc
```

```
# SPARC

- **Datasets.** A dataset on the SPARC Portal (`sparc.science`), the data
  portal of the NIH SPARC program on the peripheral nervous system and the
  organs it controls. SPARC publishes through Pennsieve Discover, and a
  dataset is named by its Pennsieve Discover id:
  `https://sparc.science/datasets/206` is `SPARC:206`, in folders
  `sparc-206`. Many SPARC datasets are computational models, scaffolds or
  tools, not experiments. So the registry's list, `targets/sparc.json`, is
  built from chosen ids by `tools/build_sparc_targets.py`. For now it holds
  three experimental datasets whose paper is in PubMed Central, to test the
  pipeline on SPARC. The builder reads each dataset's metadata, versions and
  file list from Pennsieve Discover's public API
  (`https://api.pennsieve.io/discover/datasets/<id>`). The papers are the
  dataset's related publications marked `IsDescribedBy` (and
  `IsReferencedBy`, `IsSupplementTo` or `IsDocumentedBy`). SPARC's own DOIs
  (`10.26275/`) and protocols (`10.17504/`, protocols.io) are left out.
  Otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** Each version has a number and its own DOI
  (`10.26275/xxxx-xxxx`). The DOI of a version does not change, and an older
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; cat paper/10.1038-s41598-017-10639-w.txt | cut -c1-6000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -c 15000; ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md | head -c 12000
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
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/design.md; head -c 25000 docs/design.md
```

```
286  2163 14077 docs/design.md
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 attempts/fouke-2025-01.yaml; wc attempts/fouke-2025-01.yaml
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
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/Immunohistology for a chronically implanted VN/,$p' paper/10.1038-s41598-017-10639-w.txt | tail -n +8 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; curl -s 'https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/48/manifest.json?versionId=k.ftBMEsIwYcB685s3xm_pGGv9XryuGJ' -o manifest.json; python3 -c "
import json;m=json.load(open('manifest.json'))
print({k:v for k,v in m.items() if k!='files'})
for f in m['files']: print(f)
" | cut -c1-3500; curl -s https://api.pennsieve.io/discover/datasets/48/versions | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > get.py <<'E'
import json,urllib.request,io,sys
m={f['path']:f for f in json.load(open('manifest.json'))['files']}
def rd(p): return urllib.request.urlopen('https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/48/'+urllib.request.quote(p)+'?versionId='+m[p]['s3VersionId']).read()
for p in m:
    if p.endswith(('.rhd','.jpg','manifest.json','schema.json','file.csv','.xlsx','read_Intan_RHD2000_file.m')): continue
    print('=====',p); print(rd(p).decode('utf8','replace'))
E
python3 get.py; python3 -c "import openpyxl,scipy,numpy" ; which uv octave
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > x.py <<'E'
import json,urllib.request,io,openpyxl
exec(open('get.py').read().split('for p in m')[0])
for p in m:
    if p.endswith('.xlsx'):
        wb=openpyxl.load_workbook(io.BytesIO(rd(p)))
        for ws in wb:
            print('=====',p,ws.title,ws.dimensions)
            for r in ws.iter_rows(values_only=True):
                r=[str(c)[:160] for c in r if c is not None]
                if r: print(r)
E
uv run -q --with openpyxl python x.py | head -c 28000; nproc; free -g
```

```
Exit code 1
===== metadata/records/BIDS_Submission.csv
id,Milestone_Achieved,SPARC_Award_Number,milestone_completion_date
a0b46f52-7e39-e3f5-4654-0f3b9be2c15d,Identify baroreceptor and chemoreceptor activity from glossopharyngeal nerve,1U18EB021759-01,5-June-17

===== files/CHANGES
Optional text file that contains information about the history of the dataset
===== files/README
Optional text file that contains additional information of documentation about dataset
===== files/code/Readme
Optional folder meant to contain any supporting code
===== files/source/Readme
Optional folder that contains data prior to conversion - i.e. data prior to that contained in either the samples or subjects folders.
===== metadata/records/award.csv
id,award_id,title,description,principal_investigator
20d86ca1-23b7-4fe0-a9ce-edcbdef92602,U18EB021759,,,

===== files/code/butt_band.m
function fx = butt_band(x,FLOW,FHIGH, FS)

[... 97 more lines not kept]
```

```
===== files/dataset_description.xlsx Sheet1 A1:L997
['Metadata element', 'Description', 'Example', 'Value', 'Value 2', 'Value 3', 'Additional Values']
['Name', 'Descriptive title for the data set. Equivalent to the title of a scientific paper. The metadata associated with the published version of this dataset does not c', 'My SPARC dataset', 'Chronic interfacing with the autonomic nervous system using carbon nanotube (CNT) yarn electrodes']
['Description', 'NOTE This field is not currently used when publishing a SPARC dataset. Brief description of the study and the data set. Equivalent to the abstract of a scientif', 'A really cool dataset that I collected to answer some question.', 'The ability to reliably and safely communicate chronically with small diameter (100–300\u2009µm) autonomic nerves could have a significant impact in fundamental biom']
['Keywords', 'A set of 3-5 keywords other than the above that will aid in search', 'spinal cord, electrophysiology, RNA-seq, mouse', 'glossopharyngeal nerve', 'neural recordings', 'chronic', 'hypoxia']
['Contributors', 'Name of any contributors to the dataset.  These individuals need not have been authors on any publications describing the data, but should be acknowledged for t', 'Last, First Middle', 'McCallum, Grant A', 'Sui, Xiaohong', 'Qiu, Chen', 'Marmerstein, Joseph', 'Zheng, Yang', 'Eggers, Thomas E.', 'Hu, Chuangang', 'Dai, Liming', 'Durand, Dominique M']
['Contributor ORCID ID', '=HYPERLINK("https://orcid.org/","ORCID ID. If you don\'t have an ORCID, we suggest you sign up for one.")', 'https://orcid.org/0000-0002-5497-0243', '0000-0001-5009-914X', '0000-0002-4093-9616', '0000-0002-1903-9090', '0000-0002-8355-6324']
['Contributor Affiliation', 'Institutional affiliation for contributors', 'https://ror.org/0168r3w48', 'Case Western Reserve University', 'Shanghai Jiao Tong University', 'Case Western Reserve University', 'Case Western Reserve University', 'Case Western Reserve University', 'Case Western Reserve Univ
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
exec(open('get.py').read().split('for p in m')[0])
print(rd('files/code/run_Intan_postProcess.m').decode())
open('readintan.m','wb').write(rd('files/code/read_Intan_RHD2000_file.m'))
E
date -u
```

```
%----------------------------------------------------------------------
% run_Intan_postProcess.m
%----------------------------------------------------------------------
clc
close all
clear


% read_Intan (.rhd) file for processing

[filename] = read_Intan_RHD2000_file()
Fs = frequency_parameters.amplifier_sample_rate;    % Sampling frequency

%-----------------------------------------------------------------
% USER INPUTS
%-----------------------------------------------------------------
rec_type = 16;     % 16 = differential & 32= single-ended
include_BP = 4;    % 1 = realtime BP; 2= MAP; 3= both; 4= none
include_dataOut = 0;  % 1= dump outFiles for spike sorting; 0= no outFiles
trig_type = 1;     % 0= no_trigger, 1= automatic, 2= manual
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p ums; cd ums; curl -s https://api.github.com/repos/danamics/UMS2K/git/trees/07e99b11e12a874d044e1367e548baeeb63e507b?recursive=1 | grep path | head -150; for f in ss_default_params ss_undetected ss_censored ss_gaussian_overlap ss_rpv_contamination ss_detect ss_align plot_xcorr pxcorr rpv_contamination ss_energy; do echo; done
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.protocols.io/view/glossopharyngeal-nerve-chronic-recording-in-anesth-wssfeee",
 "prompt": "Give all protocol steps verbatim, including any detail on data processing, spike threshold, sorting, hypoxia timing, channels."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b; for f in ss_default_params ss_detect ss_align quality_measures/ss_undetected quality_measures/undetected quality_measures/ss_censored quality_measures/censored; do echo "%%%%% $f"; curl -s $B/$f.m | grep -v '^\s*$'; done | head -c 29000
```

```
%%%%% ss_default_params
function spikes = ss_default_params(Fs, varargin )
% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/12/2010
%
% ss_default_params - initializes a spikes object with the default
%                     parameters
%               
% Usage:
%       spikes = ss_default_params(Fs, varargin )
%
% Description:  
%   This function creates an empty spikes object containing a params struc.
% There are 2 major categories.  All fields in SPIKES.PARAMS are related
% to the algorithmic process of spike detection and sorting.  In 
% SPIKES.PARAMS.DISPLAY there are parameters that largely only affect the
% way in which data is plotted.
%
%  The only required input is Fs, the data sampling rate in Hertz.  Any
%  other parameters can be changed by putting in a parameter/value pair 
%  such as.  spikes = ss_default_params(36000, 'thresh', 4.0);
[... 578 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b; for f in quality_measures/ss_gaussian_overlap quality_measures/gaussian_overlap quality_measures/ss_rpv_contamination quality_measures/rpv_contamination helpers/pxcorr graphics/plots/plot_xcorr graphics/plots/plot_detection_criterion helpers/get_zvalues; do echo "%%%%% $f"; curl -s $B/$f.m | grep -v '^\s*$'; done | head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '60,420p' readintan.m; curl -s https://www.protocols.io/api/v3/protocols/glossopharyngeal-nerve-chronic-recording-in-anesth-wssfeee | head -c 1500
```

```
%%%%% quality_measures/ss_gaussian_overlap
function confusion = ss_gaussian_overlap( spikes, use1, use2 )
% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/12/2010
%
% ss_gaussian_overlap - wrapper for gaussian_overlap.m
%
% Usage:
%     C = ss_gaussian_overlap( spikes, use1, use2 )
%
% Description:  
%   Estimates the overlap between 2 spike clusters by fitting with two
% multivariate Gaussians.  See gaussian_overlap.m for more information.  This 
% function simply allows gaussian_overlap to be called simply on a SPIKES
% structure.
%
% Input: 
%   spikes - spikes structure
%   use1    - a cluster ID or an array describing which spikes to 
%            use as the first cluster
%   use2    - a cluster ID or an array describing which spikes to
[... 569 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/mccallum-2017; cat > entries/mccallum-2017/cnt_rhd.py <<'E'
"""Read the Intan recordings of SPARC dataset 48 (McCallum et al. 2017), version 1.

The files are streamed from the public S3 bucket of the archive, each at the object version that the
manifest of the pinned dataset version names, and reduced as they are read: the mean of each set of
eight amplifier channels, the trigger input and the timestamps are kept. The layout of the .rhd files
follows read_Intan_RHD2000_file.m, which is in the dataset (files/code).
"""
import base64
import json
import struct

import fsspec
import numpy as np

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/48/"
MANIFEST = BUCKET + "manifest.json?versionId=k.ftBMEsIwYcB685s3xm_pGGv9XryuGJ"


def manifest():
    """Every file of version 1, keyed by path."""
    with fsspec.open(MANIFEST) as f:
        return {e["path"]: e for e in json.load(f)["files"]}


def url(entry):
    return BUCKET + entry["path"] + "?versionId=" + entry["s3VersionId"]


def sha256_hex(entry):
    return base64.b64decode(entry["sha256"]).hex()


def read_bytes(entry):
    """A small file, whole."""
    with fsspec.open(url(entry)) as f:
        return f.read()


def _header(f):
    def rd(fmt):
        v = struct.unpack("<" + fmt, f.read(struct.calcsize("<" + fmt)))
        return v[0] if len(v) == 1 else v

    def qstring():
        n = rd("I")
        return "" if n == 0xFFFFFFFF else f.read(n).decode("utf-16-le")

    assert rd("I") == 0xC6912702, "not an Intan RHD2000 file"
    h = {"version": rd("hh"), "sample_rate": rd("f")}
    (h["dsp_enabled"], h["dsp_cutoff_hz"], h["lower_hz"], h["upper_hz"], *_) = rd("hffffff")
    h["notch_mode"] = rd("h")
    rd("ff")
    h["notes"] = [qstring() for _ in range(3)]
    h["n_temp"] = rd("h") if h["version"] >= (1, 1) else 0
    h["board_mode"] = rd("h") if h["version"] >= (1, 3) else 0
    kinds = {0: "amplifier", 1: "aux", 2: "supply", 3: "adc", 4: "din", 5: "dout"}
    h["channels"] = {k: [] for k in kinds.values()}
    for _ in range(rd("h")):
        qstring(), qstring()
        enabled, n, _n_amp = rd("hhh")
        if not (enabled and n):
            continue
        for _ in range(n):
            ch = {"native": qstring(), "custom": qstring()}
            ch["native_order"], _co, kind, on, ch["chip_channel"], ch["stream"] = rd("hhhhhh")
            rd("hhhh")
            ch["impedance_ohm"], ch["impedance_phase"] = rd("ff")
            if on:
                h["channels"][kinds[kind]].append(ch)
    h["data_start"] = f.tell()
    return h


def read_rhd(entry, seconds=None):
    """One recording: header, mean of amplifiers 0 to 7 (B) and 8 to 15 (A) in microvolts, the
    analog input in volts, and the timestamps in samples. `seconds` reads only the start."""
    with fsspec.open(url(entry), block_size=2**20) as f:
        h = _header(f)
        c = {k: len(v) for k, v in h["channels"].items()}
        dt = [("t", "<i4", 60), ("amp", "<u2", (c["amplifier"], 60))]
        if c["aux"]:
            dt.append(("aux", "<u2", (c["aux"], 15)))
        if c["supply"]:
            dt.append(("supply", "<u2", (c["supply"],)))
        if h["n_temp"]:
            dt.append(("temp", "<i2", (h["n_temp"],)))
        if c["adc"]:
            dt.append(("adc", "<u2", (c["adc"], 60)))
        if c["din"]:
            dt.append(("din", "<u2", 60))
        if c["dout"]:
            dt.append(("dout", "<u2", 60))
        dt = np.dtype(dt)
        n_blocks, h["bytes_over"] = divmod(entry["size"] - h["data_start"], dt.itemsize)
        if seconds is not None:
            n_blocks = min(n_blocks, int(seconds * h["sample_rate"] / 60))
        order = [ch["native_order"] for ch in h["channels"]["amplifier"]]
        ib = [i for i, o in enumerate(order) if o < 8]
        ia = [i for i, o in enumerate(order) if o >= 8]
        out = {k: [] for k in ("t", "B", "A", "adc")}
        ss = np.zeros((c["amplifier"], c["amplifier"]))  # channel products, for the correlation
        s = np.zeros(c["amplifier"])
        done, step = 0, 20000  # 60 s at a time
        while done < n_blocks:
            k = min(step, n_blocks - done)
            b = np.frombuffer(f.read(k * dt.itemsize), dt)
            amp = 0.195 * (b["amp"].transpose(1, 0, 2).reshape(c["amplifier"], -1).astype("f4") - 32768)
            ss += amp.astype("f8") @ amp.T.astype("f8")
            s += amp.sum(1, dtype="f8")
            out["B"].append(amp[ib].mean(0))
            out["A"].append(amp[ia].mean(0) if ia else np.zeros(k * 60, "f4"))
            raw = b["adc"][:, 0].reshape(-1).astype("f4")
            out["adc"].append(152.59e-6 * (raw - 32768) if h["board_mode"] == 1 else 50.354e-6 * raw)
            out["t"].append(b["t"].reshape(-1).copy())
            done += k
    rec = {k: np.concatenate(v) for k, v in out.items()}
    n = rec["t"].size
    cov = ss / n - np.outer(s / n, s / n)
    sd = np.sqrt(np.diag(cov))
    rec["channel_sd"], rec["channel_corr"] = sd, cov / np.outer(sd, sd)
    rec["header"], rec["fs"] = h, h["sample_rate"]
    rec["duration"] = n / h["sample_rate"]
    return rec
E
cat > $TMPDIR/w/load.py <<'E'
import sys,time,pickle,resource,os
sys.path.insert(0,'entries/mccallum-2017')
import cnt_rhd as c, numpy as np
m=c.manifest()
for p in sorted(m):
    if p.startswith('files/primary') and p.endswith('.rhd'):
        t=time.time(); r=c.read_rhd(m[p])
        h=r['header']; pickle.dump(r,open(os.environ['TMPDIR']+'/w/'+p.split('/')[-1]+'.pkl','wb'))
        trig=r['adc']>3; d=np.flatnonzero(np.diff(trig.astype(int)))
        print(p.split('/')[-1],round(time.time()-t,1),'s',h['version'],r['fs'],'dur',round(r['duration'],2),'over',h['bytes_over'],'notes',h['notes'],h['dsp_enabled'],h['dsp_cutoff_hz'],h['lower_hz'],h['upper_hz'],h['notch_mode'],h['board_mode'],{k:len(v) for k,v in h['channels'].items()})
        print('  adc',r['adc'].min(),r['adc'].max(),'edges s',np.round((d+1)/r['fs'],2),'gaps',(np.diff(r['t'])!=1).sum(),'t0',r['t'][0],'sd ch',np.round(r['channel_sd'],1))
        print('  imp',[round(x['impedance_ohm']) for x in h['channels']['amplifier']],'sdB',r['B'].std(),'sdA',r['A'].std(), 'corrBA',np.corrcoef(r['A'],r['B'])[0,1], 'within B',r['channel_corr'][:8,:8].mean().round(3))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
uv run -q --with fsspec,aiohttp,requests,numpy,scipy python $TMPDIR/w/load.py; date -u
```

```
GN060716_GSK3-16_hypoxia_1_160614_134530.rhd 3.2 s (1, 4) 20000.0 dur 118.66 over 0 notes ['', '', ''] 1 101.05924224853516 97.81436920166016 8850.048828125 0 0 {'amplifier': 16, 'aux': 3, 'supply': 1, 'adc': 1, 'din': 0, 'dout': 0}
  adc 0.0 3.2931013 edges s [36.93 77.7 ] gaps 0 t0 0 sd ch [3.3 3.4 3.7 4.  3.3 3.6 3.4 3.4 2.9 3.1 3.  3.3 3.1 3.  3.1 3.4]
  imp [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] sdB 2.7444327 sdA 2.318924 corrBA -0.005129352799707839 within B 0.614
GN060716_GSK3-16_hypoxia_2_160614_134938.rhd 2.2 s (1, 4) 20000.0 dur 102.35 over 0 notes ['', '', ''] 1 101.05924224853516 97.81436920166016 8850.048828125 0 0 {'amplifier': 16, 'aux': 3, 'supply': 1, 'adc': 1, 'din': 0, 'dout': 0}
  adc 0.021752927 3.2918928 edges s [22.52 54.1 ] gaps 0 t0 0 sd ch [3.3 3.4 3.7 4.  3.3 3.6 3.4 3.3 2.8 3.  2.9 3.2 3.  3.  3.  3.3]
  imp [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] sdB 2.734487 sdA 2.204112 corrBA -0.004668583952518533 within B 0.612
GN060716_GSK3-16_hypoxia_3_160614_135409.rhd 2.9 s (1, 4) 20000.0 dur 145.48 over 0 notes ['', '', ''] 1 101.05924224853516 97.81436920166016 8850.048828125 0 0 {'amplifier': 16, 'aux': 3, 'supply': 1, 'adc': 1, 'din': 0, 'dout': 0}
  adc 0.006445312 3.2914898 edges s [24.7  55.15 55.15 55.15] gaps 0 t0 0 sd ch [3.4 3.4 3.7 4.  3.3 3.6 3.4 3.4 2.7 2.9 2.9 3.1 3.  2.9 3.  3.2]
  imp [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] sdB 2.774982 sdA 2.1148977 corrBA -0.005140586111226348 within B 0.618
GN060716_GSK3-16_Hypoxia-1_160617_125700.rhd 9.5 s (1, 4) 20000.0 dur 472.86 over 0 notes ['', '', ''] 1 101.05924224853516 97.81436920166016 8850.048828125 0 0 {'amplifier': 16, 'aux': 3, 'supply': 1, 'adc': 1, 'din': 0, 'dout': 0}
  adc 0.0 3.2902813 edges s [ 20.88  20.88  20.88  27.94  28.23  28.38  28.82  46.92  46.92  46.92
 261.16 282.07] gaps 0 t0 0 sd ch [3.4 3.4 3.6 3.7 3.3 3.6 3.3 3.4 7.7 7.6 7.9 7.5 7.4 7.4 7.7 7.8]
  imp [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] sdB 2.7348447 sdA 7.3438888 cor
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/ums; B=https://raw.githubusercontent.com/danamics/UMS2K/07e99b11e12a874d044e1367e548baeeb63e507b; (curl -s $B/quality_measures/censored.m | tail -12; curl -s $B/helpers/pcasvd.m | tail -25; curl -s $B/helpers/mode_guesser.m | grep -v '^%' ; curl -s $B/helpers/unwrap_time.m | tail -25)
```

```
%
% Input: 
%       tau_c -  censored period (ms)
%           M -  number of events detected outside of cluster of interest
%           T -  total duration of experiment (s)
%
% Output:
%       c    - estimated false negative fraction from censoring
%

    c = (tau_c/1000) * M / T;

function [proj,u,s,v] = pcasvd(data)
% UltraMegaSort2000 by Hill DN, Mehta SB, & Kleinfeld D  - 07/09/2010
%
% pcasvd - Principal Components Analysis via (mean-subtracted) SVD.
%
% Usage:
%   [proj,u,s,v] = pcasvd(data)
%
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:9]: print('-----',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
grep -n "def \|add_argument\|errors.append\|problems.append" tools/entry.py | cut -c1-200 | head -150; ls schemas; ls questions | head -5
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown {} 55a2264c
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
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/mccallum-2017/cnt_sort.py <<'E'
"""Spike sorting, firing rates and cluster quality of McCallum et al. (2017), as the claims file of
the entry sets them out (its SORTING and RATES, from the Methods, "Post signal processing").

Where each choice comes from:
- average of eight amplifiers, 300 to 1000 Hz, local maxima above a threshold, 30 samples each side,
  PCA to 5 components, fuzzy c-means into two clusters: Methods, as cited in the claims file.
- the pair that holds the nerve signal (amplifiers 0 to 7, "B"), the filter (Butterworth of order 7,
  high-pass then low-pass, each run forward and backward) and the trigger level (3 V):
  run_Intan_postProcess.m and butt_band.m, the authors' code in the dataset (files/code).
- threshold: 3.9 SD (T1) or the one that matches Table 2 (T2), readings of the claims file. For a
  day's recordings together the SD is the mean of the recordings' SDs, as ss_detect does for trials.
- fcm options (exponent 2, 100 iterations, improvement 1e-5): the MATLAB defaults; the paper gives none.
- Group 1 is the cluster of smaller amplitude (claims file). Amplitude is the mean height of the
  aligned maximum.
- cluster quality: ported from UltraMegaSort2000, github.com/danamics/UMS2K, commit 07e99b1, with its
  defaults (refractory period 2.5 ms, shadow 0.75 ms).
"""
import zlib

import numpy as np
from scipy import signal, stats

PAPER = "mccallum-2017"
HALF = 30             # samples each side of a maximum
REFRACTORY = 2.5e-3   # s, UMS2000 default
SHADOW = 0.75e-3      # s, UMS2000 default
TRIGGER_V = 3.0       # run_Intan_postProcess.m
BOUNCE_S = 1.0        # drops of the trigger shorter than this do not end an event (see the notebook)


def seed_of(claim, offset=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + offset


def bandpass(x, fs, low=300.0, high=1000.0):
    """butt_band.m of the dataset."""
    bh, ah = signal.butter(7, low / (fs / 2), "high")
    bl, al = signal.butter(7, high / (fs / 2), "low")
    return signal.filtfilt(bl, al, signal.filtfilt(bh, ah, np.asarray(x, float)))


def trigger_runs(adc, fs, bounce=BOUNCE_S):
    """Start and end (s) of each stretch with the trigger high, joined over drops below `bounce`."""
    d = np.diff(np.r_[0, (adc > TRIGGER_V).astype(int), 0])
    runs = [[a / fs, b / fs] for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))]
    out = []
    for r in runs:
        if out and r[0] - out[-1][1] < bounce:
            out[-1][1] = r[1]
        else:
            out.append(r)
    return np.array(out)


def detect(x, thr):
    """Samples of the local maxima above thr with a whole window around them."""
    i = np.flatnonzero((x[1:-1] > x[:-2]) & (x[1:-1] >= x[2:]) & (x[1:-1] > thr)) + 1
    return i[(i >= HALF) & (i < x.size - HALF)]


def waveforms(x, i):
    return x[i[:, None] + np.arange(-HALF, HALF + 1)]


def pca(w):
    """Centred PCA as MATLAB pca: scores, components (rows), fraction of variance."""
    c = w - w.mean(0)
    _, s, vt = np.linalg.svd(c, full_matrices=False)
    vt = vt * np.sign(vt[np.arange(len(vt)), np.abs(vt).argmax(1)])[:, None]
    return c @ vt.T, vt, s**2 / (s**2).sum()


def fcm(x, seed, c=2, m=2.0, max_iter=100, tol=1e-5):
    """MATLAB fcm with its default options; returns memberships (c by n) and the iterations used."""
    u = np.random.default_rng(seed).random((c, len(x)))
    u /= u.sum(0)
    last = None
    for it in range(1, max_iter + 1):
        um = u**m
        centre = um @ x / um.sum(1)[:, None]
        d = np.sqrt(((x[None] - centre[:, None]) ** 2).sum(2))
        obj = (d**2 * um).sum()
        t = np.maximum(d, 1e-12) ** (-2 / (m - 1))
        u = t / t.sum(0)
        if last is not None and abs(obj - last) < tol:
            break
        last = obj
    return u, it


def sort_unit(traces, fs, thr, seed):
    """Detect, align, reduce and cluster the filtered traces of one unit of clustering (one recording,
    or the recordings of a day). Labels are 1 (smaller amplitude) and 2."""
    idx = [detect(x, thr) for x in traces]
    w = np.concatenate([waveforms(x, i) for x, i in zip(traces, idx)])
    score, comp, var = pca(w)
    u, it = fcm(score[:, :5], seed)
    k = u.argmax(0)
    height = w[:, HALF]
    if height[k == 0].mean() > height[k == 1].mean():
        k = 1 - k
    return {"idx": idx, "rec": np.repeat(np.arange(len(idx)), [len(i) for i in idx]),
            "t": np.concatenate(idx) / fs, "w": w, "score": score[:, :5], "comp": comp[:5],
            "var": var, "label": k + 1, "iterations": it, "thr": thr, "height": height,
            "ptp": np.ptp(w, axis=1), "dur": np.array([x.size / fs for x in traces]), "fs": fs}


# --- firing rates -------------------------------------------------------------------------------

def rate_curve(times, duration, grid, window=2.0, trailing=False):
    """Rate from a sliding window at `grid`. Centred unless trailing; at the ends of the recording
    the count is divided by the part of the window that was recorded."""
    lo = grid - window if trailing else grid - window / 2
    hi = grid if trailing else grid + window / 2
    n = np.searchsorted(times, hi) - np.searchsorted(times, lo)
    return n / (np.minimum(hi, duration) - np.maximum(lo, 0))


def mean_rate(times, duration, a, b, measure="R1", trailing=False):
    """Rate over [a, b]: R1, the mean of the 2 s sliding-window rate, linearly interpolated; R2, the
    count over the length. NaN when the interval is not wholly recorded."""
    if a < 0 or b > duration:
        return np.nan
    if measure == "R2":
        return np.count_nonzero((times >= a) & (times < b)) / (b - a)
    knots = np.arange(np.floor(a) - 2, np.ceil(b) + 2.01, 0.1)
    knots = knots[(knots >= 0) & (knots <= duration)]
    r = rate_curve(times, duration, knots, trailing=trailing)
    return np.interp(np.linspace(a, b, 501), knots, r).mean()


def event_rates(times, duration, start, stop, measure="R1", recovery="W1", trailing=False):
    """Rates before, at the end of, and after the event."""
    rec = (stop + 85, stop + 90) if recovery == "W1" else (stop + 90, stop + 95)
    return [mean_rate(times, duration, a, b, measure, trailing)
            for a, b in ((start - 5, start), (stop - 5, stop), rec)]


# --- cluster quality, from UMS2000 --------------------------------------------------------------

def unwrapped(s, spacing=0.5):
    off = np.r_[0, np.cumsum(s["dur"][:-1])] + spacing * np.arange(len(s["dur"]))
    return s["t"] + off[s["rec"]]


def rpv_contamination(s, g):
    """ss_rpv_contamination: expected fraction of false positives and the number of violations."""
    t = np.sort(unwrapped(s)[s["label"] == g])
    n = np.count_nonzero(np.diff(t) <= REFRACTORY)
    if len(t) == 0:
        return np.nan, 0
    p = (n / (2 * (REFRACTORY - SHADOW) * len(t))) / (len(t) / s["dur"].sum())
    return min(p, 1.0), n


def undetected(s, g, bins=75):
    """ss_undetected: fraction of a Gaussian, fitted to the detection metric, below threshold."""
    crit = np.sort(s["w"][s["label"] == g].max(1) / s["thr"])
    if len(crit) < 20:
        return np.nan
    edges = np.linspace(1, crit[-1], bins + 1)
    x = edges + (edges[1] - edges[0]) / 2
    n = np.r_[np.histogram(crit, edges)[0], 0]
    n[-1] += 0  # histc counts values equal to the last edge apart:
    n[-1] = np.count_nonzero(crit == edges[-1])
    n[-2] -= n[-1]
    shift = int(np.floor(len(crit) * 0.05 + 0.5))
    m = crit[min(int(np.floor(np.argmin(crit[shift:] - crit[:len(crit) - shift]) + 1 + shift / 2 + 0.5)),
                 len(crit)) - 1]
    init = np.sqrt(np.mean((m - crit[crit <= m]) ** 2))
    if init == 0:
        return np.nan
    sd = np.linspace(init / 2, init * 2, 20)
    mu = np.linspace(m - init, max(m + init, 1), 20)
    b = stats.norm.pdf(x[:, None, None], mu[None, :, None], sd[None, None, :])
    err = np.abs(b * n.sum() / b.sum(0) - n[:, None, None]).sum(0)
    j, k = np.unravel_index(np.argmin(err.T), err.T.shape)[::-1]  # first minimum in MATLAB's order
    return stats.norm.cdf(1, mu[j], sd[k])


def censored(s, g):
    """ss_censored."""
    return SHADOW * np.count_nonzero(s["label"] != g) / s["dur"].sum()


def _logpdf(x, mu, cov):
    c = np.linalg.cholesky(cov)
    z = np.linalg.solve(c, (x - mu).T)
    return -0.5 * (z**2).sum(0) - np.log(np.diag(c)).sum() - 0.5 * x.shape[1] * np.log(2 * np.pi)


def gaussian_overlap(s, max_iter=100, tol=1e-6):
    """ss_gaussian_overlap: false positives and false negatives of each group from the posteriors of
    a two-Gaussian mixture started at the clusters. Equal starting weights, the MATLAB default, as the
    package misspells the field that would set them. Returns {group: (fp, fn)}, dimensions, iterations."""
    w = s["w"] - s["w"].mean(0)
    _, sv, vt = np.linalg.svd(w, full_matrices=False)
    cum = np.cumsum(sv)
    nd = np.count_nonzero(cum < cum[-1] * 0.98) - 1
    x = w @ vt[:nd].T
    lab = s["label"]
    par = [(x[lab == g].mean(0), np.cov(x[lab == g].T)) for g in (1, 2)]
    pi, last = np.array([0.5, 0.5]), -np.inf
    try:
        for it in range(1, max_iter + 1):
            lp = np.array([np.log(p) + _logpdf(x, *q) for p, q in zip(pi, par)])
            tot = np.logaddexp(*lp)
            post, ll = np.exp(lp - tot), tot.sum()
            if 0 <= ll - last < tol * abs(ll):
                break
            last, pi, par = ll, post.mean(1), []
            for r in post:
                mu = r @ x / r.sum()
                par.append((mu, (r[:, None] * (x - mu)).T @ (x - mu) / r.sum()))
    except np.linalg.LinAlgError:
        return {1: (np.nan, np.nan), 2: (np.nan, np.nan)}, nd, -1
    if post[0, lab == 1].mean() + post[1, lab == 2].mean() < 1:
        post = post[::-1]
    n1, n2 = np.count_nonzero(lab == 1), np.count_nonzero(lab == 2)
    a, b = post[1, lab == 1].sum(), post[0, lab == 2].sum()
    return {1: (a / n1, b / n1), 2: (b / n2, a / n2)}, nd, it


def l_ratio(s, g):
    """L-Ratio (Schmitzer-Torbert et al. 2005) in the five components."""
    a = s["score"][s["label"] == g]
    b = s["score"][s["label"] != g] - a.mean(0)
    d2 = (b @ np.linalg.inv(np.cov(a.T)) * b).sum(1)
    return stats.chi2.sf(d2, 5).sum() / len(a)


def quality(s):
    """All fractions of Tables 1 and 2 for both groups."""
    ov, nd, it = gaussian_overlap(s)
    out = {}
    for g in (1, 2):
        p, n = rpv_contamination(s, g)
        out[g] = {"n": int((s["label"] == g).sum()), "rpv": p, "rpv_n": n, "fp_overlap": ov[g][0],
                  "undetected": undetected(s, g), "fn_overlap": ov[g][1], "censored": censored(s, g),
                  "l_ratio": l_ratio(s, g), "gmm_dims": nd, "gmm_iter": it}
    return out


def xcorr(ta, tb, bin_s=0.002, maxlag=0.1):
    """pxcorr of UMS2000: lags (ta minus tb, s) and the rate (Hz), with times rounded to bins."""
    a, b = np.sort(np.round(ta / bin_s)), np.sort(np.round(tb / bin_s))
    k = int(np.ceil(maxlag / bin_s))
    c = np.zeros(2 * k + 1)
    lo, hi = np.searchsorted(a, b - k, "left"), np.searchsorted(a, b + k, "right")
    for v, i, j in zip(b, lo, hi):
        np.add.at(c, (a[i:j] - v + k).astype(int), 1)
    return np.arange(-k, k + 1) * bin_s, c / bin_s / len(a)
E
cat > $TMPDIR/w/ex.py <<'E'
import sys,os,pickle,glob,time
sys.path.insert(0,'entries/mccallum-2017')
import numpy as np, cnt_sort as S
from scipy import stats
T=os.environ['TMPDIR']+'/w/'
days={7:sorted(glob.glob(T+'*160614*')),10:sorted(glob.glob(T+'*160617*')),16:sorted(glob.glob(T+'*160623*'))}
D={}
for d,fs in days.items():
    D[d]=[]
    for f in fs:
        r=pickle.load(open(f,'rb')); x=S.bandpass(r['B'],r['fs']); xa=S.bandpass(r['A'],r['fs'])
        D[d].append(dict(x=x,xa=xa,ev=S.trigger_runs(r['adc'],r['fs']),dur=r['duration'],raw=r['B']))
        print(d,x.std(),xa.std(),1.4826*np.median(abs(x)),D[d][-1]['ev'].round(2).tolist())
pickle.dump(D,open(T+'D.pkl','wb'))
for k in (2.5,3,3.5,3.9,4.5,5,6):
  allr=[]
  for d in D:
    sd=np.mean([r['x'].std() for r in D[d]]); s=S.sort_unit([r['x'] for r in D[d]],20000.,k*sd,1)
    q=S.quality(s)
    print(k,d,'var5 %.4f'%s['var'][:5].sum(),'close',int((np.diff(S.unwrapped(s))<.75e-3).sum()),'ht',[round(s['height'][s['label']==g].mean(),1) for g in(1,2)],s['iterations'])
    for g in (1,2): print('   ',g,{a:(float('%.3g'%b)) for a,b in q[g].items()})
    for j,r in enumerate(D[d]):
      for ev in r['ev']:
        row=[]
        for g in (1,2):
          t=s['t'][(s['rec']==j)&(s['label']==g)]; row+=S.event_rates(t,r['dur'],*ev)
        allr.append(row)
  R=np.array(allr); print(R.round(1))
  for g in (0,3):
    for a,b in ((0,1),(1,2),(0,2)):
      z=R[:,[g+a,g+b]]; z=z[~np.isnan(z).any(1)]; print('G',g//3+1,a,b,len(z),z.mean(0).round(2),stats.ttest_rel(z[:,1],z[:,0]).pvalue.round(5))
E
time OMP_NUM_THREADS=2 uv run -q --with fsspec,aiohttp,numpy,scipy python $TMPDIR/w/ex.py
```

```
7 1.6303144074702938 1.2849133846970613 0.7461251309163889 [[36.93, 77.7]]
7 1.6047627541899259 1.2113759354588183 0.7437878733280404 [[22.52, 54.1]]
7 1.6472935277286789 1.1553178512309354 0.7587630020824023 [[24.7, 55.15]]
10 1.6386519867001208 4.770249627629951 0.8121992585307674 [[20.88, 46.92], [261.16, 282.07]]
10 1.6398248025375661 5.253110309000161 0.8056984127203751 [[22.52, 43.71], [232.17, 251.84]]
16 1.3258691638567246 4.859780619193562 0.8689254233251162 [[37.48, 72.57], [294.22, 327.96]]
16 1.252578680409442 4.6526336770874765 0.8526237173024386 [[31.96, 60.76], [198.45, 230.27]]
2.5 7 var5 0.9893 close 3 ht [np.float64(6.7), np.float64(13.9)] 52
    1 {'n': 2550.0, 'rpv': 1.0, 'rpv_n': 114.0, 'fp_overlap': 0.504, 'undetected': 0.0915, 'fn_overlap': 0.0597, 'censored': 0.008, 'l_ratio': 0.184, 'gmm_dims': 6.0, 'gmm_iter': 7.0}
    2 {'n': 3910.0, 'rpv': 0.233, 'rpv_n': 34.0, 'fp_overlap': 0.0389, 'undetected': 6.75e-06, 'fn_overlap': 0.329, 'censored': 0.00522, 'l_ratio': 0.0883, 'gmm_dims': 6.0, 'gmm_iter': 7.0}
2.5 10 var5 0.9913 close 31 ht [np.float64(5.2), np.float64(11.7)] 25
    1 {'n': 4110.0, 'rpv': 0.362, 'rpv_n': 24.0, 'fp_overlap': 0.0125, 'undetected': 0.0027, 'fn_overlap': 0.183, 'censored': 0.0113, 'l_ratio': 0.0062, 'gmm_dims': 6.0, 'gmm_iter': 11.0}
    2 {'n': 13500.0, 'rpv': 1.0, 'rpv_n': 951.0, 'fp_overlap': 0.0559, 'undetected': 0.0857, 'fn_overlap': 0.00382, 'censored': 0.00346, 'l_ratio': 0.000462, 'gmm_dims': 6.0, 'gmm_iter': 11.0}
2.5 16 var5 0.9850 close 6 ht [np.float64(3.9), np.float64(9.9)] 74
    1 {'n': 4750.0, 'rpv': 1.0, 'rpv_n': 253.0, 'fp_overlap': 0.0545, 'undetected': 0.0788, 'fn_overlap': 0.0999, 'censored': 0.009, 'l_ratio': 0.0251, 'gmm_dims': 6.0, 'gmm_iter': 6.0}
    2 {'n': 10900.0, 'rpv': 0.932, 'rpv_n': 428.0, 'fp_overlap': 0.0434, 'undetected': 0.00112, 'fn_overlap': 0.0236, 'censored': 0.0039, 'l_ratio': 0.00694, 'gmm_dims': 6.0, 'gmm_iter': 6.0}
[[10.9  5.8  nan  5.9 16.5  nan]
 [10.1  3.2  nan  6.4 12.3 
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/look.py <<'E'
import sys,os,pickle,warnings
sys.path.insert(0,'entries/mccallum-2017')
import numpy as np, cnt_sort as S
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from sklearn.mixture import GaussianMixture
T=os.environ['TMPDIR']+'/w/'; D=pickle.load(open(T+'D.pkl','rb'))
fig,ax=plt.subplots(3,5,figsize=(20,11))
for i,d in enumerate(D):
    X=[r['x'] for r in D[d]]; sd=np.mean([x.std() for x in X]); s=S.sort_unit(X,20000.,3.9*sd,1)
    P=s['score'];L=s['label'];c=np.where(L==1,'r','k')
    ax[i,0].scatter(P[:,0],P[:,1],s=1,c=c);ax[i,1].hist2d(P[:,0],P[:,1],100,cmin=1);ax[i,1].set_title(f'day {d}')
    ax[i,2].hist(s['height'],150,range=(0,40))
    for g in (1,2):
        m=s['w'][L==g].mean(0);e=s['w'][L==g].std(0);ax[i,3].plot(m,'rk'[g-1]);ax[i,3].fill_between(range(61),m-e,m+e,alpha=.2,color='rk'[g-1])
    r=D[d][-1];ev=r['ev'][-1];n=int(ev[1]*20000);k=slice(n-10000,n);ax[i,4].plot(np.arange(10000)/2e4,r['x'][k])
    for g in (1,2):
        t=s['idx'][len(X)-1];q=L[s['rec']==len(X)-1]==g;t=t[q];t=t[(t>=n-10000)&(t<n)];ax[i,4].plot((t-n+10000)/2e4,r['x'][t],'rk'[g-1]+'o')
    # sklearn check
    w=s['w']-s['w'].mean(0);_,sv,vt=np.linalg.svd(w,full_matrices=False);nd=S.gaussian_overlap(s)[1];x=w@vt[:nd].T
    pr=[np.linalg.inv(np.cov(x[L==g].T)) for g in (1,2)]
    gm=GaussianMixture(2,reg_covar=0,tol=1e-9,max_iter=1000,weights_init=[.5,.5],means_init=[x[L==g].mean(0) for g in (1,2)],precisions_init=pr).fit(x)
    p=gm.predict_proba(x);print(d,'sklearn fp1',p[L==1,1].mean(),'fp2',p[L==2,0].mean(),'w',gm.weights_,'mine',S.gaussian_overlap(s,max_iter=1000,tol=1e-12))
    print('  heights within pc; sd comps',[np.sqrt(np.diag(cv))[:3].round(1) for cv in gm.covariances_],gm.means_[:,:3].round(1))
plt.tight_layout();plt.savefig(T+'look.png',dpi=60)
E
time uv run -q --with fsspec,numpy,scipy,scikit-learn,matplotlib python $TMPDIR/w/look.py; echo $TMPDIR
```

```
7 sklearn fp1 0.8977049423181077 fp2 0.0390513766465112 w [0.07386588 0.92613412] mine ({1: (np.float64(0.8977087991866727), np.float64(0.03189194890331642)), 2: (np.float64(0.03905025295386841), np.float64(1.0992039336770545))}, np.int64(6), 32)
  heights within pc; sd comps [array([12.5, 13. , 15.1]), array([13.3,  4.8,  3.6])] [[ 7.9  3.3 -4.8]
 [-0.6 -0.3  0.4]]
10 sklearn fp1 0.8641767343354072 fp2 0.047158068257669314 w [0.09208108 0.90791892] mine ({1: (np.float64(0.8641773098038548), np.float64(0.045919703334734996)), 2: (np.float64(0.04715751784787156), np.float64(0.8874721296375313))}, np.int64(6), 20)
  heights within pc; sd comps [array([26.1, 24.4, 14.9]), array([12.5,  7. ,  5. ])] [[18.7 12.6  1. ]
 [-1.9 -1.3 -0.1]]
16 sklearn fp1 0.9151204147558492 fp2 0.02069195254714285 w [0.05589433 0.94410567] mine ({1: (np.float64(0.915122274240153), np.float64(0.017038372947804897)), 2: (np.float64(0.02069143338047096), np.float64(1.1113262768945715))}, np.int64(6), 30)
  heights within pc; sd comps [array([11.5, 15.6, 11.2]), array([8.6, 3.7, 4. ])] [[-10.7  -7.   -3.6]
 [  0.6   0.4   0.2]]

real	0m8.202s
user	0m11.077s
sys	0m0.781s
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/look.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 175,505p tools/entry.py; sed -n 685,732p tools/entry.py
```

```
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

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s)[:9000])
E
cat questions/README.md | head -60
cat > $TMPDIR/w/y.py <<'E'
exec(open('get.py').read().split('for p in m')[0])
import openpyxl,io
ws=openpyxl.load_workbook(io.BytesIO(rd('files/subjects.xlsx'))).active
for a,b in zip(ws[1],ws[2]): print(a.value,'|',b.value)
E
(cd $TMPDIR/w && uv run -q --with openpyxl python y.py)
```

```
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"prop
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t2.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/mccallum-2017')
import numpy as np, cnt_sort as S
T=os.environ['TMPDIR']+'/w/'; D=pickle.load(open(T+'D.pkl','rb'))
tgt={7:.1208,10:.1713,16:.1472}
for d in D:
    X=[r['x'] for r in D[d]]; sd=np.mean([x.std() for x in X]); o=[]
    for k in np.arange(2.5,12.01,.1):
        s=S.sort_unit(X,20000.,k*sd,1); o.append((round(k,1),round(S.undetected(s,1),4),len(s['t'])))
    o.sort(key=lambda r:abs(r[1]-tgt[d])); print(d,o[:6]); print('  ',sorted(o)[::5])
E
time uv run -q --with fsspec,numpy,scipy python $TMPDIR/w/t2.py
```

```
7 [(np.float64(5.2), np.float64(0.125), 4585), (np.float64(5.1), np.float64(0.1156), 4666), (np.float64(5.3), np.float64(0.1289), 4531), (np.float64(10.9), np.float64(0.108), 407), (np.float64(5.7), np.float64(0.1039), 4209), (np.float64(7.8), np.float64(0.101), 2371)]
   [(np.float64(2.5), np.float64(0.0915), 6456), (np.float64(3.0), np.float64(0.0084), 5597), (np.float64(3.5), np.float64(0.0213), 5326), (np.float64(4.0), np.float64(0.0423), 5174), (np.float64(4.5), np.float64(0.0896), 5009), (np.float64(5.0), np.float64(0.0854), 4725), (np.float64(5.5), np.float64(0.1762), 4383), (np.float64(6.0), np.float64(0.0875), 3953), (np.float64(6.5), np.float64(0.2676), 3523), (np.float64(7.0), np.float64(0.2735), 3067), (np.float64(7.5), np.float64(0.215), 2633), (np.float64(8.0), np.float64(0.0802), 2214), (np.float64(8.5), np.float64(0.0852), 1801), (np.float64(9.0), np.float64(0.0849), 1428), (np.float64(9.5), np.float64(0.0858), 1088), (np.float64(10.0), np.float64(0.0803), 775), (np.float64(10.5), np.float64(0.2011), 532), (np.float64(11.0), np.float64(0.0908), 384), (np.float64(11.5), np.float64(0.0046), 235), (np.float64(12.0), np.float64(0.0855), 145)]
10 [(np.float64(6.9), np.float64(0.171), 7574), (np.float64(6.8), np.float64(0.1721), 7772), (np.float64(7.7), np.float64(0.1736), 6023), (np.float64(7.0), np.float64(0.1654), 7389), (np.float64(6.5), np.float64(0.163), 8260), (np.float64(6.7), np.float64(0.1626), 7944)]
   [(np.float64(2.5), np.float64(0.0027), 17561), (np.float64(3.0), np.float64(0.0084), 14022), (np.float64(3.5), np.float64(0.0468), 12312), (np.float64(4.0), np.float64(0.0755), 11445), (np.float64(4.5), np.float64(0.0505), 10882), (np.float64(5.0), np.float64(0.0715), 10272), (np.float64(5.5), np.float64(0.0769), 9675), (np.float64(6.0), np.float64(0.0988), 9025), (np.float64(6.5), np.float64(0.163), 8260), (np.float64(7.0), np.float64(0.1654), 7389), (np.float64(7.5), np.float64(0.2307), 6431), (np.float64(8.0), np.float64(0.0871), 5414), (np.fl
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
for q in "carbon%20nanotube%20yarn" "Durand%20vagus%20nerve%20recording" "McCallum" "CNT%20yarn%20electrode"; do echo "== $q"; curl -s "https://api.pennsieve.io/discover/search/datasets?query=$q&limit=20" | python3 -c "
import json,sys
for d in json.load(sys.stdin)['datasets']: print(d['id'],d['version'],d['name'][:120],d['doi'],[c['lastName'] for c in d['contributors']][:8],[p['doi'] for p in d.get('externalPublications') or []])"; done
for q in "carbon+nanotube+yarn+vagus" ; do curl -s "https://zenodo.org/api/records?q=$q&size=5" | python3 -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print('zenodo',h['doi'],h['title'][:100])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf, sys, os
sys.path.insert(0, os.environ['TMPDIR']+'/w')
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags): C.append(nbf.v4.new_code_cell(s.strip('\n'),metadata={'tags':list(tags)} if tags else {}))
from texts import T
md(T['header'])
code('''
import time
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import product

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import cnt_rhd
import cnt_sort as cs

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

started = time.time()
FILES = cnt_rhd.manifest()  # SPARC dataset 48, version 1
PATHS = sorted(p for p in FILES if p.startswith("files/primary/") and p.endswith(".rhd"))
with ThreadPoolExecutor(3) as pool:
    RECS = list(pool.map(lambda p: cnt_rhd.read_rhd(FILES[p]), PATHS))
for path, r in zip(PATHS, RECS):
    r["name"] = path.split("/")[-1]
    r["day"] = int(path.split("Day_")[1][:2])
    r["x"] = cs.bandpass(r["B"], r["fs"])          # the nerve pair
    r["xa"] = cs.bandpass(r["A"], r["fs"])         # the other pair
    r["events"] = cs.trigger_runs(r["adc"], r["fs"])
RECS.sort(key=lambda r: (r["day"], r["name"].split("_")[-1]))
DAYS = {d: [r for r in RECS if r["day"] == d] for d in (7, 10, 16)}
FS = RECS[0]["fs"]
print(f"read {len(RECS)} recordings, {sum(FILES[p]['size'] for p in PATHS) / 1e9:.2f} GB, in {time.time() - started:.0f} s")
print("\\nSHA-256 of each file read (from the manifest of version 1):")
for p in PATHS:
    print(cnt_rhd.sha256_hex(FILES[p]), p)
''')
md(T['check_intro'])
code('''
print("Recordings:")
print(pd.DataFrame([{
    "day": r["day"], "file": r["name"][15:], "fs": r["fs"], "minutes": round(r["duration"] / 60, 2),
    "amplifiers": len(r["header"]["channels"]["amplifier"]), "low_hz": round(r["header"]["lower_hz"], 1),
    "dsp_hz": round(r["header"]["dsp_cutoff_hz"], 1), "high_hz": round(r["header"]["upper_hz"]),
    "timestamp_gaps": int((np.diff(r["t"]) != 1).sum()), "bytes_left": r["header"]["bytes_over"],
    "adc_min_V": round(float(r["adc"].min()), 2), "adc_max_V": round(float(r["adc"].max()), 2),
    "B_raw_sd_uV": round(float(r["B"].std()), 2), "B_filt_sd_uV": round(r["x"].std(), 2),
    "B_filt_min": round(r["x"].min(), 1), "B_filt_max": round(r["x"].max(), 1)} for r in RECS]).to_string(index=False))

EVENTS = pd.DataFrame([{"rec": i, "day": r["day"], "start": a, "stop": b, "length_s": b - a,
                        "recovery_s": min([s for s, _ in r["events"] if s > b] + [r["duration"]]) - b,
                        "to_file_end_s": r["duration"] - b}
                       for i, r in enumerate(RECS) for a, b in r["events"]])
print("\\nHypoxia events (trigger above 3 V, drops shorter than 1 s joined):")
print(EVENTS.round(2).to_string())
print("\\nEvents per day:", EVENTS.groupby("day").size().to_dict(), "; total", len(EVENTS), "(paper: 11)")
print("Events with at least 90 s recorded after the trigger falls:", int((EVENTS.to_file_end_s >= 90).sum()),
      "; with 95 s:", int((EVENTS.to_file_end_s >= 95).sum()))
print("Events lacking 90 s of recovery (recording number in order of time):",
      [int(i) + 1 for i in EVENTS[EVENTS.to_file_end_s < 90].rec], "(paper: experiments 1 and 2)")
''', 'sanity')
md(T['check_1'])
code('''
print("Which pair holds the nerve signal. Mean correlation among the eight amplifiers of a pair, and the filtered SD;")
print("spikes are local maxima above 3.9 SD of that pair's own filtered trace. Change = rate at the end minus before, all spikes.")
rows = []
for r in RECS:
    c, off = r["channel_corr"], ~np.eye(8, dtype=bool)
    row = {"day": r["day"], "corr_B": c[:8, :8][off].mean(), "corr_A": c[8:, 8:][off].mean(),
           "corr_B_with_A": c[:8, 8:].mean(), "sd_B": r["x"].std(), "sd_A": r["xa"].std()}
    for k, x in (("B", r["x"]), ("A", r["xa"])):
        row["kurtosis_" + k] = stats.kurtosis(x)
        row["spikes_per_s_" + k] = len(cs.detect(x, 3.9 * x.std())) / r["duration"]
    rows.append(row)
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("\\nComment of run_Intan_postProcess.m (dataset, files/code):")
text = cnt_rhd.read_bytes(FILES["files/code/run_Intan_postProcess.m"]).decode()
print("\\n".join(line.strip() for line in text.splitlines() if line.strip().startswith(("chsB = [1,", "chsA = [9,"))))
''', 'sanity')
code('''
# The ports of the UMS2000 measures on made-up spikes with known answers.
rng = np.random.default_rng(cs.seed_of("fig3c-two-groups", 1))
shape = np.sin(np.linspace(-np.pi, np.pi, 61)) * np.hanning(61)
bump = np.hanning(61)
def made_up(gap, n=3000, cut=0.0):
    w = np.r_[bump * 12 + rng.normal(0, 1.5, (n, 1)) * bump, bump * 12 + gap * shape + rng.normal(0, 1.5, (n, 1)) * bump]
    w = w + rng.normal(0, 1, (2 * n, 6)) @ np.array([np.sin(np.linspace(0, k * np.pi, 61)) for k in range(1, 7)])
    t = np.sort(rng.random(2 * n) * 600)
    lab = np.repeat([1, 2], n)
    return {"w": w, "label": lab, "t": rng.permutation(t), "rec": np.zeros(2 * n, int), "dur": np.array([600.0]), "thr": 6.0}
far, same = made_up(30), made_up(0)
print("overlap (false positives, false negatives), two separate clusters:", cs.gaussian_overlap(far)[0])
print("overlap, one cluster labelled at random:", cs.gaussian_overlap(same)[0])
g = rng.normal(1.3, 0.3, 200000); g = g[g > 1][:5000]
cutoff = {"w": g[:, None], "label": np.ones(len(g), int), "thr": 1.0}
print("undetected, Gaussian cut at threshold: estimate %.3f, true %.3f" % (cs.undetected(cutoff, 1), stats.norm.cdf(1, 1.3, 0.3)))
print("refractory contamination of a Poisson train (expected near 1): %.2f, violations %d" % cs.rpv_contamination(far, 1))
''', 'sanity')
md(T['check_2'])
md(T['methods'])
code('''
TABLE2 = {7: dict(undetected=0.1208, censored=(0.0058, 0.0066)), 10: dict(undetected=0.1713, censored=(0.0041, 0.0039)),
          16: dict(undetected=0.1472, censored=(0.0033, 0.0035))}   # Table 2 of the paper, Group 1; both groups
SD = {d: np.mean([r["x"].std() for r in rs]) for d, rs in DAYS.items()}
GRID = np.round(np.arange(2.5, 8.01, 0.1), 1)
seed = cs.seed_of("fig3c-two-groups")

def scan(d):
    out = []
    for k in GRID:
        s = cs.sort_unit([r["x"] for r in DAYS[d]], FS, k * SD[d], seed)
        out.append({"day": d, "k": k, "undetected": cs.undetected(s, 1), "spikes": len(s["t"])})
    return out

SCAN = pd.DataFrame(sum((scan(d) for d in DAYS), []))
K2, K3 = {}, {}
for d, rs in DAYS.items():
    q = SCAN[SCAN.day == d]
    K2[d] = float(q.k.iloc[(q.undetected - TABLE2[d]["undetected"]).abs().argmin()])
    dur = sum(r["duration"] for r in rs)
    implied = sum(TABLE2[d]["censored"]) * dur / cs.SHADOW
    K3[d] = float(q.k.iloc[(q.spikes - implied).abs().argmin()])
    print(f"day {d}: SD {SD[d]:.2f} uV; T1 3.9 SD = {3.9 * SD[d]:.1f} uV; T2 {K2[d]} SD = {K2[d] * SD[d]:.1f} uV; "
          f"spikes implied by the censored fractions of Table 2 {implied:.0f}, T3 {K3[d]} SD = {K3[d] * SD[d]:.1f} uV")
print("\\nUndetected fraction of Group 1 and spikes per day, by threshold (SD):")
print(SCAN[SCAN.k.isin(np.round(np.arange(2.5, 8.1, 0.5), 1))].pivot(index="k", columns="day", values=["undetected", "spikes"]).round(4).to_string())

def factor(T, d):
    return {"T1": 3.9, "T2": K2[d], "T3": K3[d]}[T] if isinstance(T, str) else float(T)

@lru_cache(maxsize=None)
def sorting(T, S, seed):
    """Sorted spikes per day: a list of units, each with the recordings it covers."""
    out = {}
    for d, rs in DAYS.items():
        idx = [i for i, r in enumerate(RECS) if r["day"] == d]
        if S == "S1":
            out[d] = [(idx, cs.sort_unit([r["x"] for r in rs], FS, factor(T, d) * SD[d], seed))]
        else:  # each recording alone; T1 from its own SD, T2 and T3 the day's threshold
            out[d] = [([i], cs.sort_unit([RECS[i]["x"]], FS, 3.9 * RECS[i]["x"].std() if T == "T1" else factor(T, d) * SD[d], seed))
                      for i in idx]
    return out

def trains(T, S, seed):
    """{(recording, group): spike times}"""
    return {(i, g): s["t"][(s["rec"] == j) & (s["label"] == g)]
            for units in sorting(T, S, seed).values() for idx, s in units for j, i in enumerate(idx) for g in (1, 2)}

def rates(T, S, R, W, seed, trailing=False):
    """Rates per event: columns g1_before, g1_end, g1_after, g2_before, ..."""
    tr, rows = trains(T, S, seed), []
    for e in EVENTS.itertuples():
        row = {"day": e.day}
        for g in (1, 2):
            v = cs.event_rates(tr[e.rec, g], RECS[e.rec]["duration"], e.start, e.stop, R, W, trailing)
            row.update({f"g{g}_{k}": x for k, x in zip(("before", "end", "after"), v)})
        rows.append(row)
    return pd.DataFrame(rows)

def paired(t, a, b):
    """Two-tailed paired t-test of b against a."""
    q = t[[a, b]].dropna()
    diff = q[b] - q[a]
    p = stats.ttest_rel(q[b], q[a]).pvalue
    half = stats.t.ppf(0.975, len(q) - 1) * diff.std(ddof=1) / np.sqrt(len(q))
    return {"n": len(q), a: q[a].mean(), b: q[b].mean(), "diff": diff.mean(), "lo95": diff.mean() - half, "hi95": diff.mean() + half, "p": p}

SEEDS = (0, 1000, 2000, 3000, 4000)
''')
md(T['fig3c_intro'])
code('''
CLAIM = "fig3c-two-groups"
LIMIT_FP, LIMIT_FN = 0.0377, 0.0430   # the claim's criterion
def overlap_table(T, S, seed):
    rows = []
    for d, units in sorting(T, S, seed).items():
        for idx, s in units:
            q = cs.quality(s)
            for g in (1, 2):
                rows.append({"T": T, "S": S, "day": d, "recs": [i + 1 for i in idx], "group": g, "spikes": q[g]["n"],
                             "height_uV": s["height"][s["label"] == g].mean(), "ptp_uV": s["ptp"][s["label"] == g].mean(),
                             "fp_overlap": q[g]["fp_overlap"], "fn_overlap": q[g]["fn_overlap"], "l_ratio": q[g]["l_ratio"],
                             "dims": q[g]["gmm_dims"], "em_iter": q[g]["gmm_iter"], "fcm_iter": s["iterations"]})
    return pd.DataFrame(rows)

def days_within(t):
    ok = (t.fp_overlap <= LIMIT_FP) & (t.fn_overlap <= LIMIT_FN)
    return [int(d) for d in (7, 10, 16) if ok[t.day == d].all()]

for T, S in product(("T1", "T2", "T3"), ("S1", "S2")):
    t = overlap_table(T, S, cs.seed_of(CLAIM))
    print(f"\\n{T} {S}: days with both groups within both limits: {days_within(t)}" + ("" if T != "T3" else "  (T3 is a variant, not a reading of the claims file)"))
    print(t.drop(columns=["T", "S"]).round(4).to_string(index=False))
print("\\nLeading reading (T1, S1) under five seeds, days within the limits:",
      [days_within(overlap_table("T1", "S1", cs.seed_of(CLAIM, k))) for k in SEEDS])
''', 'claim:fig3c-two-groups')
code('''
# Is there a gap between the groups? The amplitude distribution, and what fcm gives on one Gaussian cloud.
fig, ax = plt.subplots(3, 4, figsize=(15, 9))
rng = np.random.default_rng(cs.seed_of(CLAIM, 1))
for i, (d, [(idx, s)]) in enumerate(sorting("T1", "S1", cs.seed_of(CLAIM)).items()):
    P, L = s["score"], s["label"]
    for g, c in ((1, "tab:red"), (2, "k")):
        ax[i, 0].scatter(*P[L == g][:, :2].T, s=1, c=c, label=f"Group {g}")
        ax[i, 1].hist(s["height"][L == g], np.arange(0, 41, 0.5), color=c, alpha=0.6)
        m, e = s["w"][L == g].mean(0), s["w"][L == g].std(0)
        ax[i, 2].plot(np.arange(-30, 31) / FS * 1e3, m, c=c); ax[i, 2].fill_between(np.arange(-30, 31) / FS * 1e3, m - e, m + e, color=c, alpha=0.2)
    r = RECS[idx[-1]]; stop = r["events"][-1][1]; n = slice(int((stop - 1) * FS), int(stop * FS))
    ax[i, 3].plot(np.arange(n.start, n.stop) / FS, r["x"][n], lw=0.5)
    for g, c in ((1, "tab:red"), (2, "k")):
        k = s["idx"][-1][L[s["rec"] == len(idx) - 1] == g]; k = k[(k >= n.start) & (k < n.stop)]
        ax[i, 3].plot(k / FS, r["x"][k], "o", c=c, ms=3)
    ax[i, 0].set(title=f"Day {d}", xlabel="PC 1 (uV)", ylabel="PC 2 (uV)"); ax[i, 1].set(xlabel="spike height (uV)", ylabel="spikes")
    ax[i, 2].set(xlabel="ms", ylabel="uV"); ax[i, 3].set(xlabel="s (last second of the last event)", ylabel="uV")
    h = s["height"]
    cut = (h[L == 1].mean() + h[L == 2].mean()) / 2
    near = [np.mean(np.abs(h - c) < 0.5) for c in (h[L == 1].mean(), cut, h[L == 2].mean())]
    fake = rng.multivariate_normal(np.zeros(5), np.cov(P.T), len(P))
    u, _ = cs.fcm(fake, cs.seed_of(CLAIM)); k = u.argmax(0)
    f = {"w": fake @ s["comp"], "label": k + 1}
    ov = cs.gaussian_overlap(f, max_iter=100)
    c, l = s["score"], s["label"]
    def dprime(x, l):
        w = np.linalg.solve(np.cov(x[l == 1].T) + np.cov(x[l == 2].T), x[l == 2].mean(0) - x[l == 1].mean(0))
        y = x @ w; return abs(y[l == 1].mean() - y[l == 2].mean()) / np.sqrt((y[l == 1].var() + y[l == 2].var()) / 2)
    print(f"day {d}: height range {h.min():.1f} to {h.max():.1f} uV, {np.mean(h > 40):.4f} beyond the axis; PC1 {P[:, 0].min():.0f} to {P[:, 0].max():.0f}, PC2 {P[:, 1].min():.0f} to {P[:, 1].max():.0f}; "
          f"share of spikes within 0.5 uV of the Group 1 mean, the midpoint and the Group 2 mean: {near[0]:.3f}, {near[1]:.3f}, {near[2]:.3f}")
    print(f"        separation of the two groups (d'), data {dprime(c, l):.2f}, one Gaussian cloud of the same covariance split by fcm {dprime(fake, k + 1):.2f}")
ax[0, 0].legend(markerscale=6); plt.tight_layout(); plt.show()
''', 'claim:fig3c-two-groups')
md(T['fig3c'])
code('''
def verdict(q, sign):
    """The criterion of the firing-rate claims: direction, and p below 0.05."""
    if q["diff"] * sign <= 0:
        return "not_reproduced"
    return "reproduced" if q["p"] < 0.05 else "partially_reproduced"

def readings(claim, a, b, judge):
    rows = []
    for T, S, R, W in product(("T1", "T2", "T3"), ("S1", "S2"), ("R1", "R2"), ("W1", "W2")):
        if W == "W2" and "after" not in a + b:
            continue
        for trailing in ((False, True) if R == "R1" else (False,)):
            q = paired(rates(T, S, R, W, cs.seed_of(claim), trailing), a, b)
            rows.append({"T": T, "S": S, "R": R + (" trailing" if trailing else ""), "W": W if "after" in a + b else "-", **q, "outcome": judge(q)})
    t = pd.DataFrame(rows)
    named = t[(t["T"] != "T3") & ~t.R.str.contains("trailing")]
    print(t.assign(p=t.p.map("{:.2g}".format)).round(2).to_string(index=False))
    print("\\nReadings of the claims file (T1 and T2, centred window):", named.outcome.value_counts().to_dict())
    print("Variants (T3, or a window that ends at the time point):", t.drop(named.index).outcome.value_counts().to_dict())
    lead = {k: paired(rates("T1", "S1", "R1", "W1", cs.seed_of(claim, k)), a, b) for k in SEEDS}
    print("Leading reading (T1, S1, R1, W1): diff %.2f [%.2f, %.2f] spikes/s, p = %.2g, n = %d, %s" % (
        *[lead[0][k] for k in ("diff", "lo95", "hi95", "p", "n")], judge(lead[0])))
    print("  under five seeds: p", [float("%.3g" % q["p"]) for q in lead.values()], sorted({judge(q) for q in lead.values()}))
    per = rates("T1", "S1", "R1", "W1", cs.seed_of(claim)); per["change"] = per[b] - per[a]
    print("  change per event:", per.change.round(1).tolist())
    print("  mean change by day:", per.groupby("day").change.mean().round(2).to_dict())
    sweep = [(k, paired(rates(k, "S1", "R1", "W1", cs.seed_of(claim)), a, b)) for k in (3.0, 3.5, 3.9, 4.5, 5.0, 6.0, 7.0)]
    print("  by threshold (SD: diff, p):", "; ".join(f"{k}: {q['diff']:.2f}, {q['p']:.2g}" for k, q in sweep))
''')
code('''
# Rates per event under the leading readings, and Figure 3d drawn again.
t = rates("T1", "S1", "R1", "W1", cs.seed_of("fig3d-group1-falls"))
print(t.round(2).to_string())
print("\\nmean:", t.drop(columns="day").mean().round(2).to_dict()); print("SD:  ", t.drop(columns="day").std().round(2).to_dict())
tr = trains("T1", "S1", cs.seed_of("fig3d-group1-falls"))
grid = np.arange(-20, 140.1, 0.5); fig, ax = plt.subplots(figsize=(9, 4)); top = 0
for g, c in ((1, "tab:red"), (2, "k")):
    curves = []
    for e in EVENTS.itertuples():
        at = e.start + grid; ok = (at >= 0) & (at <= RECS[e.rec]["duration"])
        y = np.full(len(grid), np.nan); y[ok] = cs.rate_curve(tr[e.rec, g], RECS[e.rec]["duration"], at[ok]); curves.append(y)
        ax.plot(grid, y, c=c, lw=0.3); top = max(top, np.nanmax(y))
    ax.plot(grid, np.nanmean(curves, 0), c=c, lw=2.5, label=f"Group {g}, mean of {len(curves)} events")
ax.axvspan(0, EVENTS.length_s.median(), color="tab:green", alpha=0.15, label="median hypoxia event")
ax.set(xlabel="s from the onset of hypoxia", ylabel="spikes/s", ylim=(0, 32)); ax.legend(); plt.show()
print(f"largest rate drawn {top:.1f} spikes/s; axis 0 to 32")
# Do the rates follow the trigger? The same contrast with the event times moved.
print("\\n(Group 2 end minus before) minus (Group 1 end minus before), spikes/s, with the events moved by s:")
for shift in (-15, -10, -5, 0, 5, 10, 15, 40, 60, 80):
    v = []
    for e in EVENTS.itertuples():
        D = RECS[e.rec]["duration"]
        x = [cs.event_rates(tr[e.rec, g], D, e.start + shift, e.stop + shift, "R2") for g in (1, 2)]
        v.append((x[1][1] - x[1][0]) - (x[0][1] - x[0][0]))
    v = np.array(v)[~np.isnan(v)]; print(f"  {shift:+4d}: {v.mean():6.2f}  (n = {len(v)})")
''', 'sanity')
md(T['rates_intro'])
for cid,a,b,j in (("fig3d-group1-falls","g1_before","g1_end","lambda q: verdict(q, -1)"),
 ("fig3d-group1-recovers","g1_end","g1_after","lambda q: verdict(q, +1)"),
 ("fig3d-group1-returns-to-baseline","g1_before","g1_after",'lambda q: "reproduced" if q["p"] >= 0.05 else "not_reproduced"'),
 ("fig3d-group2-rises","g2_before","g2_end","lambda q: verdict(q, +1)"),
 ("fig3d-group2-recovers","g2_end","g2_after","lambda q: verdict(q, -1)"),
 ("fig3d-group2-above-baseline","g2_before","g2_after","lambda q: verdict(q, +1)")):
    md(T[cid+':q']); 
    extra = '''
q = rates("T1", "S1", "R1", "W1", cs.seed_of("fig3d-group2-above-baseline"))
rise, left = paired(q, "g2_before", "g2_end")["diff"], paired(q, "g2_before", "g2_after")["diff"]
print(f"  remaining difference {left:.2f} against a rise of {rise:.2f} spikes/s during hypoxia ({left / rise:.0%})")''' if cid.endswith('above-baseline') else ''
    code(f'readings("{cid}", "{a}", "{b}", {j})'+extra,'claim:'+cid); md(T[cid])
md(T['fig3-hypoxia-repeatable-days:q'])
code('''
CLAIM = "fig3-hypoxia-repeatable-days"
def by_day(T, S, R, seed):
    t = rates(T, S, R, "W1", seed)
    c = pd.DataFrame({"day": t.day, "g1": t.g1_end - t.g1_before, "g2": t.g2_end - t.g2_before})
    m = c.groupby("day").mean()
    return c, m, int(((m.g1 < 0) & (m.g2 > 0)).sum())
rows = []
for T, S, R in product(("T1", "T2", "T3"), ("S1", "S2"), ("R1", "R2")):
    c, m, n = by_day(T, S, R, cs.seed_of(CLAIM))
    rows.append({"T": T, "S": S, "R": R, **{f"g{g}_day{d}": m.loc[d, f"g{g}"] for d in m.index for g in (1, 2)}, "days_both": n,
                 "events_g1_fall": int((c.g1 < 0).sum()), "events_g2_rise": int((c.g2 > 0).sum()), "events_both": int(((c.g1 < 0) & (c.g2 > 0)).sum())})
print("Mean change, end minus before (spikes/s), and number of the 11 events in the stated direction:")
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("Leading reading under five seeds, days with both:", [by_day("T1", "S1", "R1", cs.seed_of(CLAIM, k))[2] for k in SEEDS])
# What changes: the number of spikes, or their size?
rows = []
s1 = sorting("T1", "S1", cs.seed_of(CLAIM))
for e in EVENTS.itertuples():
    idx, s = s1[e.day][0]; at = s["rec"] == idx.index(e.rec)
    pick = {k: at & (s["t"] >= a) & (s["t"] < a + 5) for k, a in (("before", e.start - 5), ("end", e.stop - 5))}
    rows.append({"day": e.day, **{f"rate_{k}": v.sum() / 5 for k, v in pick.items()}, **{f"height_{k}": np.median(s["height"][v]) for k, v in pick.items()}})
q = pd.DataFrame(rows)
print("\\nAll spikes together (T1), 5 s before and at the end: rate (spikes/s) and median height (uV)")
print(q.round(1).to_string(index=False)); print(q.groupby("day").mean().round(2).to_string())
for a, b in (("rate_before", "rate_end"), ("height_before", "height_end")):
    r = paired(q, a, b); print(f"{a} {r[a]:.2f}, {b} {r[b]:.2f}, diff {r['diff']:.2f} [{r['lo95']:.2f}, {r['hi95']:.2f}], p = {r['p']:.2g}")
''','claim:fig3-hypoxia-repeatable-days')
md(T['fig3-hypoxia-repeatable-days'])
md(T['table1:q'])
code('''
CLAIM = "table1-refractory-below-017"
def fractions(T, claim, keys, offset=0):
    return pd.DataFrame([{"T": T, "day": d, "group": g, **{k: q[g][k] for k in keys}} for d, [(idx, s)] in sorting(T, "S1", cs.seed_of(claim, offset)).items()
                         for q in [cs.quality(s)] for g in (1, 2)])
def judge_t1(t):
    n = int((t.rpv < 0.17).sum()); return n, "reproduced" if n == 6 else "partially_reproduced" if n >= 4 else "not_reproduced"
print("Paper, Table 1: Group 1 0.1143, 0, 0; Group 2 0, 0.1646, 0 on days 7, 10, 16")
for T in ("T1", "T2", "T3", 3.0, 5.0, 6.0, 7.0, 8.0):
    t = fractions(T, CLAIM, ("n", "rpv", "rpv_n"))
    print(f"\\nthreshold {T}: {judge_t1(t)[0]} of 6 below 0.17, {judge_t1(t)[1]}"); print(t.drop(columns="T").round(4).to_string(index=False))
print("\\nUnder five seeds, values below 0.17: T1", [judge_t1(fractions("T1", CLAIM, ("rpv",), k))[0] for k in SEEDS], "T2", [judge_t1(fractions("T2", CLAIM, ("rpv",), k))[0] for k in SEEDS])
''','claim:table1-refractory-below-017')
md(T['table1'])
md(T['table2a:q'])
code('''
CLAIM = "table2-group1-more-undetected"
def judge_u(t):
    p = t.pivot(index="day", columns="group", values="undetected"); return int((p[1] > p[2]).sum())
print("Paper, Table 2: Group 1 0.1208, 0.1713, 0.1472; Group 2 0, 7.15e-15, 0.0021 on days 7, 10, 16")
for T in ("T1", 3.0, 5.0, "T2", "T3"):
    t = fractions(T, CLAIM, ("n", "undetected"))
    print(f"threshold {T}: Group 1 above Group 2 on {judge_u(t)} of 3 days;", "; ".join(f"day {d}: " + ", ".join(f"{v:.3g}" for v in q.undetected) for d, q in t.groupby("day")))
print("T1 under five seeds, days:", [judge_u(fractions("T1", CLAIM, ("undetected",), k)) for k in SEEDS])
''','claim:table2-group1-more-undetected')
md(T['table2a'])
md(T['table2b:q'])
code('''
CLAIM = "table2-few-censored-overlapping"
def judge_c(t):
    return int((t.censored <= 0.0073).sum()), int((t.fn_overlap <= 0.0430).sum())
print("Paper, Table 2: censored 0.0033 to 0.0066, overlap 4.01e-06 to 0.0391; limits 0.0073 and 0.0430")
for T in ("T1", "T2", "T3"):
    t = fractions(T, CLAIM, ("n", "censored", "fn_overlap"))
    a, b = judge_c(t); print(f"\\nthreshold {T}: censored within its limit {a} of 6, overlap {b} of 6, together {a + b} of 12"); print(t.drop(columns="T").round(4).to_string(index=False))
print("\\nUnder five seeds: T1", [judge_c(fractions("T1", CLAIM, ("censored", "fn_overlap"), k)) for k in SEEDS], "T2", [judge_c(fractions("T2", CLAIM, ("censored", "fn_overlap"), k)) for k in SEEDS])
''','claim:table2-few-censored-overlapping')
md(T['table2b'])
md(T['fig4a:q'])
code('''
CLAIM = "fig4a-pc-stable"
def centroids(T, reading, offset=0):
    u = {d: v[0][1] for d, v in sorting(T, "S1", cs.seed_of(CLAIM, offset)).items()}
    if reading == "a":   # components per day, signs aligned to day 7
        ref, P = u[7]["comp"], {}
        for d, s in u.items():
            P[d] = s["score"][:, :2] * np.sign((s["comp"][:2] * ref[:2]).sum(1))
    else:                # components from the spikes of all days
        w = np.concatenate([s["w"] for s in u.values()]); score = cs.pca(w)[0][:, :2]
        P = dict(zip(u, np.split(score, np.cumsum([len(s["w"]) for s in u.values()])[:-1])))
    return u, P, {(d, g): P[d][u[d]["label"] == g].mean(0) for d in u for g in (1, 2)}
def judge_pc(c):
    rows = []
    for (d, g), v in c.items():
        same = [np.linalg.norm(v - c[o, g]) for o in (7, 10, 16) if o != d]; other = [np.linalg.norm(v - c[o, 3 - g]) for o in (7, 10, 16) if o != d]
        rows.append({"day": d, "group": g, "pc1": v[0], "pc2": v[1], "to_same_max": max(same), "to_other_min": min(other), "holds": all(a < b for a, b in zip(same, other))})
    return pd.DataFrame(rows)
fig, ax = plt.subplots(2, 3, figsize=(13, 7), sharex=True, sharey=True)
for T, rd in product(("T1", "T2", "T3"), "ab"):
    u, P, c = centroids(T, rd); t = judge_pc(c)
    print(f"\\n{T}, reading ({rd}): holds for {int(t.holds.sum())} of 6"); print(t.round(2).to_string(index=False))
    if T == "T1":
        for i, d in enumerate(u):
            for g, col in ((1, "tab:red"), (2, "k")):
                ax["ab".index(rd), i].scatter(*P[d][u[d]["label"] == g].T, s=1, c=col)
            ax["ab".index(rd), i].set(title=f"day {d}, reading ({rd})", xlim=(-60, 60), ylim=(-60, 60))
            print(f"   day {d}: spikes outside the axes {int((np.abs(P[d]) > 60).any(1).sum())} of {len(P[d])}")
plt.tight_layout(); plt.show()
print("Under five seeds (T1; a, b):", [tuple(int(judge_pc(centroids("T1", rd, k)[2]).holds.sum()) for rd in "ab") for k in SEEDS])
''','claim:fig4a-pc-stable')
md(T['fig4a'])
md(T['fig4b:q'])
code('''
CLAIM = "fig4b-crosscorrelation-trend"
def cross(T, d, offset=0):
    s = sorting(T, "S1", cs.seed_of(CLAIM, offset))[d][0][1]; t = cs.unwrapped(s)
    lag, c = cs.xcorr(t[s["label"] == 1], t[s["label"] == 2]); keep = np.abs(lag) > 1e-9
    f = stats.linregress(lag[keep], c[keep]); return lag, np.where(keep, c, 0), f
fig, ax = plt.subplots(1, 3, figsize=(13, 3.5))
for T in ("T1", "T2", "T3"):
    for i, d in enumerate((7, 10, 16)):
        lag, c, f = cross(T, d)
        print(f"{T} day {d}: slope {f.slope:7.2f} Hz per s of lag (Group 1 time minus Group 2 time), 95% interval +/- {1.984 * f.stderr:.2f}, p = {f.pvalue:.2g}; mean {c[lag < 0].mean():.2f} Hz below zero lag, {c[lag > 0].mean():.2f} above")
        if T == "T1":
            ax[i].bar(lag * 1e3, c, 2, color="k"); ax[i].set(title=f"day {d}", xlabel="lag (ms)", ylabel="Hz"); print(f"      plotted range {c.min():.1f} to {c.max():.1f} Hz")
plt.tight_layout(); plt.show()
print("Day 10 under five seeds: T1", [(round(f.slope, 2), float("%.2g" % f.pvalue)) for f in (cross("T1", 10, k)[2] for k in SEEDS)], "T2", [(round(f.slope, 2), float("%.2g" % f.pvalue)) for f in (cross("T2", 10, k)[2] for k in SEEDS)])
print("Day 10 by threshold (SD: slope, p):", "; ".join(f"{k}: {f.slope:.2f}, {f.pvalue:.2g}" for k, f in ((k, cross(k, 10)[2]) for k in (3.0, 3.5, 4.5, 5.0, 6.0, 7.0))))
''','claim:fig4b-crosscorrelation-trend')
md(T['fig4b'])
md(T['fig4cd:q'])
code('''
CLAIM = "fig4cd-refractory-day10"
fig, ax = plt.subplots(1, 2, figsize=(10, 3.3))
for T in ("T1", "T2", "T3", 3.0, 5.0):
    s = sorting(T, "S1", cs.seed_of(CLAIM))[10][0][1]; v = {g: cs.rpv_contamination(s, g) for g in (1, 2)}
    print(f"{T}: intervals of 2.5 ms or less, Group 1 {v[1][1]}, Group 2 {v[2][1]}; estimated fraction, Group 1 {v[1][0]:.4f}, Group 2 {v[2][0]:.4f}; "
          f"Group 2 above Group 1 under (a) {v[2][1] > v[1][1]}, (b) {v[2][0] > v[1][0]}")
    if T == "T1":
        t = cs.unwrapped(s)
        for g in (1, 2):
            lag, c = cs.xcorr(t[s["label"] == g], t[s["label"] == g]); c[np.abs(lag) < 1e-9] = 0
            ax[g - 1].bar(lag * 1e3, c, 2, color="k"); ax[g - 1].set(title=f"Group {g}, day 10", xlabel="lag (ms)", ylabel="Hz"); print(f"    autocorrelation, Group {g}: {c.min():.2f} to {c.max():.2f} Hz; at 2 ms {c[np.isclose(np.abs(lag), 0.002)].mean():.2f}")
plt.tight_layout(); plt.show()
print("T1 under five seeds (Group 1, Group 2):", [tuple(cs.rpv_contamination(sorting("T1", "S1", cs.seed_of(CLAIM, k))[10][0][1], g)[1] for g in (1, 2)) for k in SEEDS])
''','claim:fig4cd-refractory-day10')
md(T['fig4cd'])
md(T['five:q'])
code('''
print("Variance in the first five components (no random step is involved):")
for T, S in product(("T1", "T2", "T3", 2.5, 3.0), ("S1", "S2")):
    v = [round(float(s["var"][:5].sum()), 4) for units in sorting(T, S, cs.seed_of("methods-five-components")).values() for _, s in units]
    print(f"{T} {S}: {v}; above 0.99: {sum(x > 0.99 for x in v)} of {len(v)}")
print("Components needed for 99% (T1, S1):", {d: int(np.searchsorted(np.cumsum(v[0][1]["var"]), 0.99) + 1) for d, v in sorting("T1", "S1", cs.seed_of("methods-five-components")).items()})
''','claim:methods-five-components')
md(T['five'])
md(T['snr:q'])
code('''
CLAIM = "snr-above-10db"
rows = []
S1 = sorting("T1", "S1", cs.seed_of(CLAIM))
for d, [(idx, s)] in S1.items():
    for j, i in enumerate(idx):
        r, me = RECS[i], s["rec"] == j
        k, lab = s["idx"][j], s["label"][me]
        edge = np.r_[0, k, len(r["x"]) - 1]; g = np.argmax(np.diff(edge)); a, b = edge[g] + 31, edge[g + 1] - 31  # clear of the spikes' windows
        for trace, x in (("filtered", r["x"]), ("unfiltered", r["B"])):
            ptp, noise = np.ptp(cs.waveforms(x, k), axis=1), x[a:b].std(ddof=1)
            cut = np.quantile(ptp, [0, 1 / 3, 2 / 3, 1])
            for n, name in enumerate(("Low", "Medium", "High")):
                p = np.sort(ptp[(ptp >= cut[n]) & (ptp <= cut[n + 1])]); three = p[np.argsort(np.abs(p - np.median(p)))[:3]]
                rows.append({"trace": trace, "groups": "c", "group": name, "day": d, "rec": i + 1, "quiet_s": (b - a) / FS, "noise_uV": noise, "ptp_uV": three.mean(), "snr": three.mean() / noise})
            for h in (1, 2):
                rows.append({"trace": trace, "groups": "d", "group": f"Group {h}", "day": d, "rec": i + 1, "quiet_s": (b - a) / FS, "noise_uV": noise, "ptp_uV": ptp[lab == h].mean(), "snr": ptp[lab == h].mean() / noise})
q = pd.DataFrame(rows); q["dB20"], q["dB10"] = 20 * np.log10(q.snr), 10 * np.log10(q.snr)
print("Quiet stretch and noise per recording:"); print(q[q.group == "Low"].pivot_table(index=["day", "rec"], columns="trace", values=["quiet_s", "noise_uV"]).round(3).to_string())
print("\\nSNR (ratio) per recording:"); print(q.pivot_table(index=["trace", "day", "rec"], columns=["groups", "group"], values="snr", sort=False).round(1).to_string())
print("\\nGlossopharyngeal nerve, groups and recordings above 10 dB:")
for (tr_, gr), v in q.groupby(["trace", "groups"]):
    for db in ("dB20", "dB10"):
        print(f"  {tr_}, groups ({gr}), {db[2:]} log10: {int((v[db] > 10).sum())} of {len(v)}, lowest {v[db].min():.1f} dB")
print("\\nMean ratio by group, filtered trace, readings (c):", q[(q.trace == "filtered") & (q.groups == "c")].groupby("group").snr.mean().round(1).to_dict())
print("Files of a vagus recording in the dataset:", sum("vag" in p.lower() for p in FILES))
''','claim:snr-above-10db')
md(T['snr'])
md(T['find:q'])
code('''
print("Subjects:", sorted({p.split("/")[2] for p in PATHS}), "; days:", sorted(DAYS), "; nerve named in the source manifest: glossopharyngeal, in all files")
kinds = pd.Series([p.rsplit(".", 1)[-1] if "." in p.split("/")[-1] else "none" for p in FILES]).value_counts().to_dict()
print("Files by type:", kinds)
for word in ("vag", "sciatic", "impedance", "histolog", "clarity", "stimul", "spo2", "oxygen", "spike", "sort"):
    print(f"  files with '{word}' in the path: {sum(word in p.lower() for p in FILES)}")
print("Impedances stored in the recordings (ohm):", sorted({c["impedance_ohm"] for r in RECS for c in r["header"]["channels"]["amplifier"]}))
''','finding-missing-data')
code('''
pairs = [(p, p.replace("/primary/", "/source/")) for p in PATHS]
print("primary and source file with the same SHA-256:", sum(FILES[a]["sha256"] == FILES[b]["sha256"] for a, b in pairs), "of", len(pairs))
print("distinct recordings:", len({FILES[p]["sha256"] for p in FILES if p.endswith(".rhd")}), "in", sum(p.endswith(".rhd") for p in FILES), "files")
print("files/primary/manifest.xlsx present:", "files/primary/manifest.xlsx" in FILES)
''','finding-duplicate-copies')
code('''
import io
import openpyxl
sheet = openpyxl.load_workbook(io.BytesIO(cnt_rhd.read_bytes(FILES["files/source/manifest.xlsx"]))).active
for name, stamp, *_ in sheet.iter_rows(min_row=2, values_only=True):
    if name and name.endswith(".rhd"):
        hms = name[-10:-4]; hms = f"{hms[:2]}:{hms[2:4]}:{hms[4:]}"
        print(name, "| manifest:", stamp, "| agree" if hms in str(stamp) else "| differs from the file name, " + hms)
''','finding-manifest-time')
code('''
for r in RECS:
    d = np.diff((r["adc"] > 3).astype(int)); up, down = np.flatnonzero(d == 1) + 1, np.flatnonzero(d == -1) + 1
    gaps = [(round(a / FS, 3), round((b - a) / FS * 1e3, 2)) for a, b in zip(down, up[1:])]
    print(r["day"], r["name"][15:], "| stretches above 3 V:", len(up), "| events:", len(r["events"]), "| drops shorter than 1 s (at s, ms):", [g for g in gaps if g[1] < 1000])
''','finding-trigger-drops')
md(T['find'])
md(T['summary'])
nb=nbf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,'entries/mccallum-2017/reproduce_mccallum_2017.ipynb')
E
cat > $TMPDIR/w/texts.py <<'E'
from collections import defaultdict
T=defaultdict(lambda:'TODO')
E
cat > entries/mccallum-2017/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
scipy
E
cat > $TMPDIR/w/show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
for c in nb.cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags'))
        for o in c.outputs:
            if o.output_type=='stream': print(o.text)
            elif o.output_type=='error': print('\n'.join(o.traceback)[-2500:])
            elif 'image/png' in o.data: print('[fig]')
E
python3 -c "import nbformat" && time (python3 $TMPDIR/w/build.py && cd entries/mccallum-2017 && uv run -q --with-requirements requirements.in --with jupyter,nbclient,ipykernel jupyter nbconvert --to notebook --execute --allow-errors --output-dir $TMPDIR/w/out reproduce_mccallum_2017.ipynb 2>&1 | tail -3); python3 $TMPDIR/w/show.py $TMPDIR/w/out/reproduce_mccallum_2017.ipynb > $TMPDIR/w/out.txt; wc $TMPDIR/w/out.txt; head -c 27000 $TMPDIR/w/out.txt; date -u
```

```
[NbConvertApp] Converting notebook reproduce_mccallum_2017.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 907623 bytes to /tmp/claude-1001/w/out/reproduce_mccallum_2017.ipynb

real	1m59.447s
user	5m30.019s
sys	0m7.936s
  866  7804 56581 /tmp/claude-1001/w/out.txt
##### None
read 7 recordings, 1.72 GB, in 25 s

SHA-256 of each file read (from the manifest of version 1):
bef162976b69da4acfaa1231e96ec0616ddfeed3f10d503a9259cc7b99e56823 files/primary/GN060716/Day_07_postOp/GN060716_GSK3-16_hypoxia_1_160614_134530.rhd
169cc3ef1716a50a9c44db6f0bf53b4b6835801f078da1a23aab637a045b2107 files/primary/GN060716/Day_07_postOp/GN060716_GSK3-16_hypoxia_2_160614_134938.rhd
1cdbb295b1a7c546cf5d8b3031f09261d5dbcc04fdce14337b96f79d18d0c0aa files/primary/GN060716/Day_07_postOp/GN060716_GSK3-16_hypoxia_3_160614_135409.rhd
203107f60e70394e411853c9cacd47afba552d4f8d7b67ad19ce01f62492267e files/primary/GN060716/Day_10_postOp/GN060716_GSK3-16_Hypoxia-1_160617_125700.rhd
eb8d2ca76096412c44afa53fea865207b2b175d8c68faf9c44279a706618481e files/primary/GN060716/Day_10_postOp/GN060716_GSK3-16_Hypoxia-2_160617_130559.rhd
76af737853c95c5f57a110f20f99c71fa6cf9d1885030f7f06ba460333130ff2 files/primary/GN060716/Day_16_postOp/GN060716_GSK3-16_Hypoxia-1_160623_132050.rhd
2627d244b30089db2dda0de46a78d7317c91cfc617a4b6178a5c5b1c82a4e6aa files/primary/GN060716/Day_16_postOp/GN060716_GSK3-16_Hypoxia-2_160623_133031.rhd

[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27000 $TMPDIR/w/out.txt | head -c 29500
```

```
by day: {7: -2.39, 10: -0.91, 16: -0.59}

  by threshold (SD: diff, p): 3.0: -1.32, 0.053; 3.5: -1.47, 0.0029; 3.9: -0.93, 0.03; 4.5: -0.57, 0.1; 5.0: -0.25, 0.51; 6.0: 0.58, 0.36; 7.0: 1.31, 0.012

##### ['claim:fig3d-group2-rises']
 T  S           R W  n  g2_before  g2_end  diff  lo95  hi95       p    outcome
T1 S1          R1 - 11       3.38    9.03  5.65  3.16  8.15  0.0005 reproduced
T1 S1 R1 trailing - 11       3.36    8.75  5.39  2.82  7.95 0.00087 reproduced
T1 S1          R2 - 11       3.35    9.11  5.76  3.26  8.27 0.00045 reproduced
T1 S2          R1 - 11       3.36    9.06  5.70  3.20  8.20 0.00048 reproduced
T1 S2 R1 trailing - 11       3.35    8.78  5.43  2.89  7.98 0.00078 reproduced
T1 S2          R2 - 11       3.33    9.15  5.82  3.29  8.35 0.00045 reproduced
T2 S1          R1 - 11       1.69    6.48  4.78  2.43  7.14  0.0011 reproduced
T2 S1 R1 trailing - 11       1.66    6.05  4.39  2.03  6.75   0.002 reproduced
T2 S1          R2 - 11       1.65    6.53  4.87  2.54  7.20  0.0009 reproduced
T2 S2          R1 - 11       1.68    6.55  4.87  2.59  7.16 0.00078 reproduced
T2 S2 R1 trailing - 11       1.64    6.08  4.44  2.21  6.67  0.0013 reproduced
T2 S2          R2 - 11       1.64    6.58  4.95  2.69  7.20 0.00063 reproduced
T3 S1          R1 - 11       2.74    7.97  5.23  2.87  7.59 0.00059 reproduced
T3 S1 R1 trailing - 11       2.75    7.64  4.89  2.44  7.35  0.0012 reproduced
[... 500 more lines not kept]
```

**Agent**

The pipeline works in about 2 minutes, and no outcome depends on the seed. I'm writing the text, the record and the README, and fixing small printing issues.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/texts.py <<'E'
import yaml
claims={c['id']:c for c in yaml.safe_load(open('claims/mccallum-2017.yaml'))['claims']}
def q(cid,title,extra=''):
    c=claims[cid]
    return f"## {title}\n\nClaim `{cid}`. {c['statement']}\n\n> {c['quote']}\n\n{c['source']}.\n\n{extra}".strip()
T={}
tested="fig3c-two-groups fig3d-group1-falls fig3d-group1-recovers fig3d-group1-returns-to-baseline fig3d-group2-rises fig3d-group2-recovers fig3d-group2-above-baseline fig3-hypoxia-repeatable-days table1-refractory-below-017 table2-group1-more-undetected table2-few-censored-overlapping fig4a-pc-stable fig4b-crosscorrelation-trend fig4cd-refractory-day10 methods-five-components".split()
why={"fig2c-snr-levels":"SNR over 10 weeks in three rats","fig2c-snr-stable":"SNR over 10 weeks in three rats","fig2b-impedance-stable":"weekly impedances of 10 yarns in five rats","fig2a-flexural-rigidity":"flexural rigidity measurements","suppfig1a-conductive-flexible":"impedance spectra of yarns and wires","suppfig5-no-triboelectric-noise":"bench recordings of moved leads","fig1f-vagus-16-weeks":"vagus recording at 16 weeks","fig5-vagus-gastric-bursts":"vagus recordings during gastric distension","fig6-7-no-inflammation":"histology images","fig6-7-thin-encapsulation":"histology images","disc-thinner-than-other-implants":"histology images","fig8-threshold-slope":"sciatic charge thresholds","fig8-threshold-rise-week4":"sciatic charge thresholds","disc-stimulation-16-months":"16 month stimulation and impedance"}
assert set(tested)|set(why)|{"snr-above-10db"}==set(claims)
T['header']='''# Reproducing McCallum et al. (2017) from SPARC dataset 48

**Paper.** McCallum GA, Sui X, Qiu C, Marmerstein J, Zheng Y, Eggers TE, Hu C, Dai L, Durand DM (2017).
Chronic interfacing with the autonomic nervous system using carbon nanotube (CNT) yarn electrodes.
*Scientific Reports*. [doi:10.1038/s41598-017-10639-w](https://doi.org/10.1038/s41598-017-10639-w). The claims file
was written from the open-access version of record (Europe PMC, PMC5601469) and the text of its Supplementary
Information. No figure was seen.

**Dataset.** [SPARC:48](https://sparc.science/datasets/48), version 1,
[doi:10.26275/t4ng-2zm6](https://doi.org/10.26275/t4ng-2zm6). The paper cites no archive. Version 1 is the only
published version, so there is no later one to compare with. Files are read from the archive's public bucket at the
object versions that the manifest of version 1 lists. The SHA-256 of each file read is printed below.

**What the dataset holds.** Seven Intan recordings of the glossopharyngeal nerve of one rat (GN060716), 7, 10 and 16
days after implant, with the trigger that marks each hypoxia event, and the authors' MATLAB script that averages and
filters them. There are no spike times, no sorting code, no blood oxygen values, and nothing from the vagus or
sciatic nerves, the impedance series, the bench tests or the histology.

**Outside inputs.** The definitions of the quality measures of UltraMegaSort2000 (UMS2000), which the paper names,
are ported from github.com/danamics/UMS2K, commit 07e99b1. No outside data are used.

**Random numbers.** The start of fuzzy c-means is random. Its seed comes from each claim, and each claim is also
run under four more seeds.

| Claim | Status |
|---|---|
'''+''.join(f"| {c} | tested |\n" for c in tested)+"| snr-above-10db | tested on the glossopharyngeal nerve only, no vagus data |\n"+''.join(f"| {c} | blocked, data missing ({w}) |\n" for c,w in why.items())
T['check_intro']='## Data check\n\nEach check of the description against the values is stated under its output.'
T['check_1']='''The recordings match their description and the paper. The sampling rate is 20 kHz, the bandwidth is 98 Hz to 8.85 kHz
(paper, 100 Hz to 9 kHz), there are 16 amplifiers, and no timestamp is missing. Joining trigger drops shorter than
1 s gives 3, 4 and 4 events on days 7, 10 and 16, 11 in all, which is the paper's count and agrees with the source
manifest (one event per file on day 7, two on the other days). Without joining, four of the recordings would show extra
events (see the last section). The 1 s limit is a choice of this notebook. The longest drop is 0.59 s and the shortest gap between
events is over 100 s, so any limit between them gives the same events. Only the first two recordings lack 90 s after the trigger falls, as the paper says of its
experiments 1 and 2. The third ends 90.3 s after it, so reading W2 (the 5 s that start 90 s after the event) has 8 events
and W1 has 9.'''
T['check_2']='''The Methods say that one differential channel is on amplifiers 0 to 7 and the other on 8 to 15, and not which one was
analysed. The authors' script in the dataset settles it: channel B (0 to 7) is the nerve, and channel A (8 to 15) lies just
outside the nerve as a control. The values agree. The filtered B trace is spiky (kurtosis 23 to 41, 11 to 15 spikes per second above 3.9 SD), and
the A trace has almost no spikes above its own noise. One A trace has a kurtosis of 21261, which
is a brief artefact. A is not used further.

The ported quality measures behave as they should on made-up spikes: no overlap for separate clusters, one half for a cluster labelled at
random, 0.175 for a true undetected fraction of 0.159, and 0.76 for a Poisson train with no dead time (the formula subtracts a dead time, so 0.71 is expected).'''
T['methods']='''## Sorting and rates

The method is the claims file's SORTING and RATES, which cite the Methods ("Post signal processing"). It is in `cnt_sort.py`.
Details taken from the authors' script in the dataset: the nerve channel, the Butterworth filter (order 7, high-pass then
low-pass, each run in both directions), and the 3 V trigger level.

The spike threshold is "user-specified" and not given. The readings are those of the claims file: T1, 3.9 SD of the filtered trace,
and T2, per day, the threshold whose undetected fraction for Group 1 is closest to Table 2. T2 is searched from 2.5 to 8 SD, a range
chosen here because above it most spikes are lost. One more variant, T3, is not in the claims file and decides nothing. UMS2000 computes the censored
fraction of a group as the number of other spikes times 0.75 ms over the duration, so the censored fractions printed in Table 2
give the number of spikes the authors had on each day. T3 is the threshold that gives that number.

Other choices: a day's SD is the mean of its recordings' SDs, as UMS2000 does for trials. The 2 s window of R1 is centred on the time
point, and a window that ends at the time point is shown as a variant, as the paper does not say.'''
T['fig3c_intro']=q('fig3c-two-groups','Two distinct groups of spikes','''The criterion asks that the overlap of the two clusters (ss_gaussian_overlap) is within 0.0377 for false positives and 0.0430 for
false negatives, for both groups, on each day. For S2 a day counts when all its recordings are within the limits.''')
T['fig3c']='''**Result: not reproduced.** On no day are both groups within the limits, under either threshold and either unit of clustering, and under all five seeds.
In the leading reading one group on each day has a false positive fraction of 0.86 to 0.91, against at most 0.0343 in the paper. The reason is visible in the
spikes: at 3.9 SD their amplitudes form one continuous distribution, with as many spikes at the midpoint between the groups as at the group means, and
fuzzy c-means cuts it into a smaller and a larger half. The two halves are separated about as well as the halves of a single Gaussian cloud of the same
covariance (d' of 2.87, 2.71 and 2.56 against 2.63, 2.64 and 2.64). The mixture model then puts most spikes of both groups in one component. This holds for the
fcm clusters (C1). The authors also separated spikes by hand in UMS2000 (C2), which cannot be repeated.'''
T['rates_intro']='''## Firing rates during hypoxia

The table above has the rate of each group in each event. The figure redraws Figure 3d with all 11 events. The contrast between the groups is
largest with the trigger at its recorded time or 5 to 15 s later, and has the opposite sign 40 s later, so the trigger and the nerve signal are consistent with one clock (they
are also sampled together in one file).

Each claim below is tested under every reading, with a two-tailed paired t-test over events (Figure 3 legend and Methods).'''
R={
'fig3d-group1-falls':('Group 1 falls during hypoxia','''**Result: reproduced, on an assumption about the threshold.** In the leading reading the Group 1 rate falls from 9.93 to 3.93 spikes/s (difference -6.00, 95% interval -7.89 to
-4.12, p = 3.3e-05, 11 events; paper p = 0.00036), in all 11 events. It also falls significantly under both units of clustering and both rate measures with T1. With the
higher threshold T2 it still falls, by 1.60 to 1.78 spikes/s, but not significantly (p = 0.061 to 0.10). The fall is significant at every threshold tried from 3 to 6 SD, and at 7 SD the change is a
rise of 1.25 (p = 0.16).'''),
'fig3d-group1-recovers':('Group 1 rises again in recovery','''**Result: reproduced, on an assumption about the threshold and the recovery window.** The Group 1 rate rises from 4.00 to 8.40 spikes/s (difference 4.40, 2.98 to 5.82, p = 9.7e-05, 9 events; paper
p = 0.0023). It rises significantly in 12 of the 16 readings of the claims file. In the other 4, T2 with the later recovery window W2 (8 events), it rises by 1.47 to
1.65 with p = 0.074 to 0.11.'''),
'fig3d-group1-returns-to-baseline':('Group 1 returns to its rate before hypoxia','''**Result: not reproduced, on an assumption about the threshold.** The criterion judges this on the leading readings. There the Group 1 rate after recovery is lower than before hypoxia, 8.40 against
9.32 spikes/s (difference -0.93, -1.74 to -0.11, p = 0.030, 9 events; paper p = 0.34). The result is fragile. The rate has regained 4.40 of the spikes/s it lost, 13 of the 16
readings find no significant difference, among them all 8 with T2, and at 4.5 and 5 SD p is 0.10 and 0.51.'''),
'fig3d-group2-rises':('Group 2 rises during hypoxia','''**Result: reproduced.** The Group 2 rate rises from 3.38 to 9.03 spikes/s (difference 5.65, 3.16 to 8.15, p = 0.0005, 11 events; paper p = 0.00019), in all 11
events. All 8 readings give a significant rise (p at most 0.0011), and so do both variants. The rise is smallest on day 10 (2.04 spikes/s, against 9.00 and 6.76).'''),
'fig3d-group2-recovers':('Group 2 falls again in recovery','''**Result: reproduced.** The Group 2 rate falls from 8.54 to 4.55 spikes/s (difference -3.99, -5.63 to -2.36, p = 0.00049, 9 events; paper p = 0.0018), in all 9 events.
All 16 readings give a significant fall.'''),
'fig3d-group2-above-baseline':('Group 2 stays slightly above its rate before hypoxia','''**Result: partially reproduced, on an assumption about the threshold and the recovery window.** The Group 2 rate after recovery is 4.55 spikes/s against 3.84 before (difference 0.71, -0.05 to 1.47,
p = 0.063, 9 events; paper p = 0.012), 13% of the rise during hypoxia. The direction agrees and the test does not reach 0.05. The readings differ: 2 of 16 are significant, 10 have the
right direction only, and 4 (T2 with W2) have the opposite direction.'''),
}
for k,(t,r) in R.items(): T[k+':q']=q(k,t); T[k]=r
k='fig3-hypoxia-repeatable-days'; T[k+':q']=q(k,'The response on each day','The last part of the output takes all spikes together, to show what changes in the signal without the split into groups. It is not part of the criterion.')
T[k]='''**Result: reproduced.** The mean Group 1 rate falls and the mean Group 2 rate rises on days 7, 10 and 16 under every reading. In the leading reading both groups change in the stated
direction in 11 of 11 events, and in 7 or 8 of 11 under T2. Hypoxia is therefore visible in the recordings on each day. Without the split, the number of spikes does not change (13.31 and 13.15 per second, p = 0.88) and
their median height rises from 10.05 to 13.10 uV (p = 8.6e-05). With the continuous amplitudes shown above, the opposite changes of the two groups can come from spikes growing
during hypoxia and crossing the boundary between the groups. The data do not say whether that is one set of fibres changing or two sets with overlapping amplitudes.'''
k='table1-refractory-below-017'; T['table1:q']=q(k,'Refractory period violations','Thresholds other than T1 and T2 are variants.')
T['table1']='''**Result: not reproduced, on assumptions about the threshold and the clusters.** With T1, 2 of the 6 fractions are below 0.17. Group 1 has 0.45, 0.71 and 0.70 (paper 0.1143, 0 and 0), and Group 2 has 0.172, 0.101 and
0.054. With T2 it is 5 of 6, which would be partially reproduced; the exception is Group 1 on day 7 (0.26). The fraction falls as the threshold rises, and at 7 SD all six are below 0.17, so the paper's values fit a
higher threshold than the UMS2000 default, or clusters made by hand. The counts of violations behind these fractions are small (0 to 199).'''
k='table2-group1-more-undetected'; T['table2a:q']=q(k,'Undetected spikes','Judged under T1 only. T2 is shown and not judged, as it is set from these values.')
T['table2a']='''**Result: reproduced, on assumptions about the threshold and the clusters.** With T1 the undetected fraction of Group 1 is larger than that of Group 2 on all three days (0.031, 0.044 and 0.00065 against less than 1e-7). The values of
Group 1 are below the paper's 0.12 to 0.17. At 5 SD it also holds on all three days, and at 3 SD on two. It follows in part from the definition of Group 1 as the group of smaller amplitude.'''
k='table2-few-censored-overlapping'; T['table2b:q']=q(k,'Censored and overlapping spikes')
T['table2b']='''**Result: partially reproduced, on an assumption about the clusters.** With T1 and with T2, 8 of the 12 fractions are within their limits. All six censored fractions are (0.0025 to 0.0059, limit 0.0073), and 2 of the six overlap
fractions. The overlap fractions that fail reach above 1, because the measure divides the spikes a mixture component takes from the other group by the size of the group, and the mixture does not follow the two clusters. This is the
overlap found in the first claim.'''
k='fig4a-pc-stable'; T['fig4a:q']=q(k,'The groups in the first two components','Reading (a) has components for each day, with signs aligned to day 7. Reading (b) has components from the spikes of all days.')
T['fig4a']='''**Result: reproduced, on assumptions about the components and the clusters.** With components for each day (a), every group on every day is nearer to itself on the other days than to the other group, 6 of 6 under T1 and T2. With common
components (b) this holds for 3 of 6, which would be partially reproduced. Reading (a) is adopted: the paper calculated the quality metrics for each day and shows each day in a figure of its own. Under (a) the result
is a weak test, as each day's scores are centred on that day and fcm splits them along the first component. In common components Group 2 of day 16 lies at Group 1 of the earlier days, because the spikes are smaller on
day 16. The groups touch and are not separate clouds, as the first claim shows.'''
k='fig4b-crosscorrelation-trend'; T['fig4b:q']=q(k,'Cross-correlation of the two groups')
T['fig4b']='''**Result: reproduced, on assumptions about the threshold, the clusters and the test.** With T1 the cross-correlation on day 10 has a positive slope (19.1 Hz per s of lag, 95% interval +/- 13.7, p = 0.0066), and so do days 7 and 16, more
steeply. With T2 the slope on day 10 is 2.3 (p = 0.71) and would not be reproduced. By threshold it is significant at 3.5 and 4.5 SD and not at 3, 5, 6 or 7. The trend is small: 20.0 Hz on average below zero lag and 21.0 Hz above.
The regression is the claims file's, as the paper gives no test.'''
k='fig4cd-refractory-day10'; T['fig4cd:q']=q(k,'Refractory violations on day 10')
T['fig4cd']='''**Result: not reproduced, on an assumption about the clusters.** On day 10 Group 1 has more violations than Group 2, not fewer: 96 against 13 with T1 and 10 against 1 with T2. The estimated fractions go the same way (0.71 against 0.10, and
0.12 against 0.03). Of the variants, only 3 SD gives Group 2 the larger count (460 against 14), and there the fraction is still larger for Group 1.'''
k='methods-five-components'; T['five:q']=q(k,'Variance in five components')
T['five']='''**Result: not reproduced.** The first five components hold 95.4% to 98.2% of the variance under T1 and T2, never more than 99%, for days together or recordings alone. Six components are needed for 99% on each day with T1. At 2.5 SD, 1 of 3 days and 3 of 7 recordings pass 99%.
The difference from the paper's figure is one component.'''
k='snr-above-10db'; T['snr:q']=q(k,'Signal-to-noise ratio','Only the glossopharyngeal nerve can be tested. The noise is the SD in the longest stretch without a detected spike, clear of the 1.5 ms around the spikes at its ends.')
T['snr']='''**Result: partially reproduced.** In the glossopharyngeal nerve every amplitude group in every recording is above 10 dB under every reading. The lowest value is 25.2 dB with 20 log10 and 12.6 dB with 10 log10 on the filtered trace, and 10.1 dB with
10 log10 on the unfiltered trace. The dataset has no vagus recording, so that nerve is not tested, and the days covered are 7 to 16. As a ratio, the mean of the High, Medium and Low groups is 37.8, 29.7 and 22.7. The paper's 62.2, 25.11 and
11.20 (Figure 2c) are from three rats over 10 weeks and are not tested here.'''
T['find:q']='''## Problems found in the dataset

Each cell shows one problem. The cell tagged `finding-nerve-pair` is in the data check.'''
T['find']='''The files hold the hypoxia experiment and nothing else of the paper. The recordings are complete for it: all 11 events are there. The impedances stored in
the files are 0, as none was measured with the recording system. Each recording is deposited twice, byte for byte, under `primary` and `source`, and `primary` has no manifest. One
start time in the source manifest is two hours late, and the readme says that the primary folder has MATLAB files, which it does not. The trigger drops out within an
event, or flickers at its edges, in four recordings, so the authors' rule (above 3 V) alone gives more than 11 events.'''
o=dict(zip(tested,"not_reproduced reproduced* reproduced* not_reproduced* reproduced reproduced partially_reproduced* reproduced not_reproduced* reproduced* partially_reproduced* reproduced* reproduced* not_reproduced* not_reproduced".split()))
o['fig3c-two-groups']+='*'; o['snr-above-10db']='partially_reproduced'
OUT={k:(v.rstrip('*'),v.endswith('*')) for k,v in o.items()}
line={'fig3c-two-groups':'0 of 3 days within the overlap limits','fig3d-group1-falls':'-6.00 spikes/s, p = 3.3e-05','fig3d-group1-recovers':'+4.40 spikes/s, p = 9.7e-05','fig3d-group1-returns-to-baseline':'-0.93 spikes/s, p = 0.030','fig3d-group2-rises':'+5.65 spikes/s, p = 0.0005','fig3d-group2-recovers':'-3.99 spikes/s, p = 0.00049','fig3d-group2-above-baseline':'+0.71 spikes/s, p = 0.063','fig3-hypoxia-repeatable-days':'3 of 3 days, 11 of 11 events','table1-refractory-below-017':'2 of 6 fractions below 0.17','table2-group1-more-undetected':'3 of 3 days','table2-few-censored-overlapping':'8 of 12 fractions within limits','fig4a-pc-stable':'6 of 6 (3 of 6 in common components)','fig4b-crosscorrelation-trend':'slope 19.1 Hz per s, p = 0.0066','fig4cd-refractory-day10':'96 violations in Group 1, 13 in Group 2','methods-five-components':'96.5% to 98.2% with T1','snr-above-10db':'one nerve only, all above 10 dB'}
nice={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced'}
TABLE='| Claim | Outcome | Leading reading |\n|---|---|---|\n'+''.join(f"| {k} | {nice[v]}{' (assumption)' if a else ''} | {line[k]} |\n" for k,(v,a) in OUT.items())+"| 14 claims on other experiments | Blocked, data missing | |\n"
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T['summary']='## Summary\n\n'+TABLE+f'''
"Assumption" marks an outcome that rests on a choice the paper leaves open. {SENT}

The response to hypoxia is in the data on all three days. With the UMS2000 default threshold, spikes of smaller amplitude become fewer and spikes of larger amplitude more frequent, and both go back within 90 s. What the
attempt does not find is that the two groups are distinct clusters. The amplitudes are continuous, and the quality measures of the paper's Tables 1 and 2 are not recovered with the fcm clusters.

**Differences from the paper's method.** The spike threshold is not given, and two readings are run. The quality measures are computed on the fcm clusters, while the paper's may rest on clusters separated by hand in UMS2000. The MATLAB functions are
replaced by Python ports, with MATLAB's default options for fcm. The start of the 5 s recovery interval and the position of the 2 s window are open and are run as readings or variants.

**The dataset.** It holds the raw recordings of all 11 hypoxia events, with the filtering script. It lacks the spike times, the thresholds, the sorting code and the blood oxygen values, and all of the paper's other experiments. The remaining problems are small:
duplicated copies, a wrong time in the manifest, a trigger that drops out within events, and a nerve channel named only in a comment of the script.
'''
E
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('"file": r["name"][15:]','"file": r["name"][17:]'); r('r["day"], r["name"][15:]','r["day"], r["name"][17:]')
r("""print("\\\\n".join(line.strip() for line in text.splitlines() if line.strip().startswith(("chsB = [1,", "chsA = [9,"))))
''', 'sanity')""","""print("\\\\n".join(line.strip() for line in text.splitlines() if line.strip().startswith(("chsB = [1,", "chsA = [9,"))))
''', 'sanity', 'finding-nerve-pair')""")
r(' Change = rate at the end minus before, all spikes.','')
r('cs.gaussian_overlap(far)[0])','show(far))'); r('cs.gaussian_overlap(same)[0])','show(same))')
r('far, same = made_up(30), made_up(0)','far, same = made_up(30), made_up(0)\nshow = lambda s: {g: tuple(float("%.3g" % v) for v in fr) for g, fr in cs.gaussian_overlap(s)[0].items()}')
r('(expected near 1): %.2f','(expected 0.71, as it has no dead time): %.2f')
r('(round(f.slope, 2), float','(round(float(f.slope), 2), float')
r('[tuple(cs.rpv_contamination(sorting("T1", "S1", cs.seed_of(CLAIM, k))[10][0][1], g)[1] for','[tuple(int(cs.rpv_contamination(sorting("T1", "S1", cs.seed_of(CLAIM, k))[10][0][1], g)[1]) for')
r('(round(a / FS, 3), round((b - a) / FS * 1e3, 2))','(round(float(a / FS), 3), round(float((b - a) / FS * 1e3), 2))')
r('''"| differs from the file name, " + hms)
''','''"| differs from the file name, " + hms)
readme = cnt_rhd.read_bytes(FILES["readme.md"]).decode()
print("readme.md:", next(line.strip() for line in readme.splitlines() if "primary folder" in line))
print("types of file under files/primary:", sorted({p.rsplit(".", 1)[-1] for p in FILES if p.startswith("files/primary/")}))
''')
open(p,'w').write(s)
h='entries/mccallum-2017/cnt_sort.py'; t=open(h).read()
t=t.replace('''    n[-1] += 0  # histc counts values equal to the last edge apart:
    n[-1] = np.count_nonzero(crit == edges[-1])''','''    n[-1] = np.count_nonzero(crit == edges[-1])  # histc counts values equal to the last edge apart''')
t=t.replace('    return min(p, 1.0), n\n','    return min(p, 1.0), int(n)\n')
open(h,'w').write(t)
E
cat > entries/mccallum-2017/entry.yaml <<'E'
schema_version: 1
name: mccallum-2017
type: reproduction
title: Glossopharyngeal nerve activity during hypoxia, recorded with carbon nanotube yarns (McCallum et al. 2017)
description: Tests the findings of McCallum et al. (2017) on the rat glossopharyngeal nerve on SPARC
  dataset 48, which holds the raw recordings of 11 hypoxia events on three days. It detects and
  clusters the spikes as the paper describes, compares the firing rate of the two groups before, at
  the end of and after hypoxia, and computes the cluster quality measures of UltraMegaSort2000. The
  vagus, sciatic, impedance, bench and histology data of the paper are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_mccallum_2017.ipynb
  title: Reproducing McCallum et al. (2017) from SPARC dataset 48
  runtime_minutes: 3
helpers:
- cnt_rhd.py
- cnt_sort.py
related:
- id: sparc:48/1
  relation: uses_data
- id: doi:10.1038/s41598-017-10639-w
  relation: reproduces
E
python3 $TMPDIR/w/build.py && python3 - <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/w')
from texts import *
open('entries/mccallum-2017/README.md','w').write(f'''# McCallum et al. (2017) from SPARC dataset 48

Tests the findings of [McCallum et al. (2017)](https://doi.org/10.1038/s41598-017-10639-w) that can be tested on
[SPARC:48](https://sparc.science/datasets/48), version 1 ([doi:10.26275/t4ng-2zm6](https://doi.org/10.26275/t4ng-2zm6)). It
holds seven raw recordings of the glossopharyngeal nerve of one rat, with 11 hypoxia events on days 7, 10 and 16 after
implant. The paper's other experiments (vagus and sciatic nerves, impedance, bench tests, histology) are not in it.

{TABLE}
"Assumption" marks an outcome that rests on a choice the paper leaves open, most often the spike threshold, which the paper
calls "user-specified" and does not give. {SENT}

Checks made on the data: the number of events per day (11 in all, as in the paper), the recovery time after each event (only
recordings 1 and 2 are too short, as the paper says of its experiments 1 and 2), the sampling rate, bandwidth and timestamps, which
channel holds the nerve, whether the response follows the trigger, and the ported quality measures on made-up spikes.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mccallum-2017-01.yaml`](../../attempts/mccallum-2017-01.yaml).

- `reproduce_mccallum_2017.ipynb`: the analysis. It takes about three minutes.
- `cnt_rhd.py`: reads the Intan files from the archive, as a stream.
- `cnt_sort.py`: filtering, spike detection, fuzzy c-means, firing rates, and the UltraMegaSort2000 quality measures.
''')
E
python tools/entry.py lock entries/mccallum-2017 2>&1 | tail -3; date -u
```

```
wrote mccallum-2017/requirements.lock.txt (Python 3.13, with hashes)
Sat Dec 26 16:04:23 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import sys,os,yaml
sys.path.insert(0,os.environ['TMPDIR']+'/w')
from texts import OUT,why,claims
NB='reproduce_mccallum_2017.ipynb'
THR='Assumption on the spike threshold. The Methods call it "user-specified" and give no value. The claims file\'s leading reading T1 is adopted, 3.9 standard deviations of the filtered trace, the default of UMS2000, the sorting package the paper names. T2 (matched to the undetected fractions of Table 2) is shown beside it.'
C1='Assumption on the clusters. The measures are computed on the fuzzy c-means clusters (C1). The Methods also say "Spikes were separated using the splitmerge_tool GUI" of UMS2000, a sorting by hand that cannot be repeated from the paper.'
CODE='Taken from the authors\' script in the dataset (files/code/run_Intan_postProcess.m, butt_band.m), as the paper does not say. The nerve channel is the mean of amplifiers 0 to 7, the filter is a Butterworth of order 7, high-pass then low-pass, each run forward and backward, and the trigger is high above 3 V.'
WIN='The 2 s sliding window (Methods) is centred on the time point; the paper does not say. A window that ends at the time point is shown as a variant.'
REC='Assumption on the recovery interval. The paper has "end of the 90 second recovery time" (Results) and "after a 90-second recovery period" (Methods). W1, the 5 s that end 90 s after the event, is adopted, as the claims file\'s leading reading; it keeps the third event, whose recording ends 90.3 s after the trigger falls.'
QT='Question for the paper\'s authors. Which spike threshold was used on each day, and do Tables 1 and 2 and Figure 4 rest on the fcm clusters or on clusters separated by hand in UMS2000?'
N={
'fig3c-two-groups':('No day has both groups within the overlap limits (0.0377 for false positives, 0.0430 for false negatives) under T1 or T2 and S1 or S2, or under any of five seeds. In the leading reading one group on each day has a false positive fraction of 0.897, 0.864 and 0.915 (paper, at most 0.0343). The spike amplitudes form one continuous distribution that fcm cuts in two; the halves are separated as well as those of one Gaussian cloud of the same covariance (d\' 2.87, 2.71 and 2.56 against 2.63, 2.64 and 2.64). L-Ratios are 0.09 to 0.24. The mixture fit was checked against scikit-learn while preparing (not run in the notebook). '+QT,[C1,CODE,'T2 is searched between 2.5 and 8 SD, a range chosen here, as above it most spikes are lost. The fcm options are the MATLAB defaults, as the paper gives none.']),
'fig3d-group1-falls':('Leading reading, 9.93 to 3.93 spikes/s, difference -6.00 (95% interval -7.89 to -4.12), p = 3.3e-05, 11 events, all falling (paper p = 0.00036). All four T1 readings are significant. With T2 the rate falls by 1.60 to 1.78 with p = 0.061 to 0.10, which would be partially reproduced. By threshold it is significant from 3 to 6 SD and not at 7 SD. Same under five seeds. Question for the paper\'s authors. Which spike threshold was used on each day?',[THR,CODE,WIN]),
'fig3d-group1-recovers':('Leading reading, 4.00 to 8.40 spikes/s, difference 4.40 (2.98 to 5.82), p = 9.7e-05, 9 events (paper p = 0.0023). 12 of 16 readings are significant; T2 with W2 (4 readings, 8 events) gives a rise of 1.47 to 1.65 with p = 0.074 to 0.11, which would be partially reproduced. Same under five seeds. Question for the paper\'s authors. Which threshold, and is the recovery rate taken over the 5 s before or after the 90 s mark?',[THR,REC,CODE,WIN]),
'fig3d-group1-returns-to-baseline':('Leading reading, 9.32 before and 8.40 after recovery, difference -0.93 (-1.74 to -0.11), p = 0.030, 9 events (paper p = 0.34), so the paper\'s test finds a difference. The result is fragile. 13 of 16 readings, all 8 with T2 among them, find none, and at 4.5 and 5 SD p is 0.10 and 0.51. The criterion judges absence on the leading readings. Same under five seeds. Question for the paper\'s authors. Which threshold, and where is the 5 s recovery interval?',[THR,REC,CODE,WIN]),
'fig3d-group2-rises':('Leading reading, 3.38 to 9.03 spikes/s, difference 5.65 (3.16 to 8.15), p = 0.0005, 11 events, all rising (paper p = 0.00019). All 8 readings are significant (p at most 0.0011). Mean rise 9.00, 2.04 and 6.76 on days 7, 10 and 16. Same under five seeds.',['Run under the claims file\'s readings T1 and T2 of the threshold, which the paper does not give; all agree.',CODE,WIN]),
'fig3d-group2-recovers':('Leading reading, 8.54 to 4.55 spikes/s, difference -3.99 (-5.63 to -2.36), p = 0.00049, 9 events, all falling (paper p = 0.0018). All 16 readings are significant. Same under five seeds.',['Run under the claims file\'s readings of the threshold and the recovery interval, which the paper leaves open; all agree.',CODE,WIN]),
'fig3d-group2-above-baseline':('Leading reading, 3.84 before and 4.55 after recovery, difference 0.71 (-0.05 to 1.47), p = 0.063, 9 events (paper p = 0.012), 13% of the rise during hypoxia. Of 16 readings 2 are significant (T1 with S2 and W1), 10 have the right direction only, and 4 (T2 with W2) the opposite one. Same under five seeds. Question for the paper\'s authors. Which threshold, and where is the 5 s recovery interval?',[THR,REC,CODE,WIN]),
'fig3-hypoxia-repeatable-days':('Group 1 falls and Group 2 rises on average on all three days under every reading (leading reading, Group 1 -9.04, -4.57 and -5.15, Group 2 9.00, 2.04 and 6.76 spikes/s). Both change in the stated direction in 11 of 11 events with T1 and in 7 or 8 with T2. With all spikes together the rate does not change (13.31 and 13.15 per second, p = 0.88) and the median height rises from 10.05 to 13.10 uV (p = 8.6e-05), so the opposite changes can come from spikes growing across the boundary between the groups. Same under five seeds.',['Run under the claims file\'s readings T1 and T2 of the threshold; all agree.',CODE,WIN]),
'table1-refractory-below-017':('With T1 2 of 6 fractions are below 0.17. Group 1 has 0.447, 0.710 and 0.702 (paper 0.1143, 0 and 0) and Group 2 0.172, 0.101 and 0.054 (paper 0, 0.1646 and 0). With T2 5 of 6 are, which would be partially reproduced. The fraction falls with the threshold, and at 7 SD all six are below 0.17. Same under five seeds. '+QT,[THR,C1,CODE]),
'table2-group1-more-undetected':('With T1 the undetected fraction is 0.0314, 0.0444 and 0.000647 for Group 1 and below 1e-7 for Group 2 on days 7, 10 and 16 (paper 0.1208, 0.1713 and 0.1472 for Group 1). It holds on 3 of 3 days at 5 SD and on 2 of 3 at 3 SD. It follows in part from Group 1 being defined as the smaller group. Same under five seeds. '+QT,[THR,C1,CODE]),
'table2-few-censored-overlapping':('8 of 12 fractions are within their limits with T1 and with T2. All six censored fractions are (0.0040 to 0.0059 with T1, 0.0025 to 0.0054 with T2), and 2 of 6 overlap fractions. The failing overlap fractions are 0.046 to 1.11 with T1. Same under five seeds. '+QT,[C1,CODE]),
'fig4a-pc-stable':('With components for each day (a) the criterion holds for 6 of 6 group and day pairs under T1 and T2. With components common to all days (b) it holds for 3 of 6 under both, which would be partially reproduced. Under (a) the test is weak, as each day\'s scores are centred on that day. In common components Group 2 of day 16 lies at Group 1 of days 7 and 10. The statement also says that the groups are separate, which fig3c-two-groups does not find. Same under five seeds. Question for the paper\'s authors. Were the components of Figure 4a and Supplementary Figures 6a and 7a computed for each day or for all days together?',['Assumption on the components. Reading (a), components for each day, is adopted, as the paper calculated the quality metrics "for each day" (Methods) and shows each day in a figure of its own.',C1,CODE]),
'fig4b-crosscorrelation-trend':('With T1 the slope on day 10 is 19.1 Hz per s of lag (95% interval +/- 13.7), p = 0.0066, with 20.0 Hz on average below zero lag and 21.0 above. With T2 it is 2.3, p = 0.71, which would be not reproduced. By threshold it is significant at 3.5 and 4.5 SD and not at 3, 5, 6 or 7. Days 7 and 16 have steeper positive slopes under both (45.6 to 87.8). Same under five seeds. '+QT,[THR,C1,'Assumption of the claims file. The paper gives no test for the trend; a linear regression of the binned rate on lag is used.',CODE]),
'fig4cd-refractory-day10':('On day 10 Group 1 has more violations than Group 2, 96 against 13 with T1 and 10 against 1 with T2, and the larger estimated fraction (0.710 against 0.101, and 0.120 against 0.029; paper 0 and 0.1646). Among the variants only 3 SD gives Group 2 the larger count. Same under five seeds. '+QT,[C1,CODE]),
'methods-five-components':('The first five components hold 0.979, 0.980 and 0.965 of the variance on days 7, 10 and 16 with T1 and 0.975, 0.961 and 0.955 with T2; for single recordings 0.965 to 0.982 and 0.954 to 0.979. Six are needed for 99% on each day with T1. No random step is involved.',['Run under the claims file\'s readings T1 and T2 of the threshold; all agree.',CODE]),
'snr-above-10db':('In the glossopharyngeal nerve every group in all seven recordings is above 10 dB under every reading. The lowest is 25.2 dB (20 log10) and 12.6 dB (10 log10) on the filtered trace and 10.1 dB (10 log10) on the unfiltered one. The dataset has no vagus recording, so the criterion gives partially reproduced. The recordings cover days 7 to 16.',['One nerve of two, one rat, days 7 to 16.','The noise is taken in the longest stretch without a detected spike (1.1 to 1.9 s), less 31 samples at each end, and with spikes detected at T1.',CODE])}
N['fig3c-two-groups'][1].insert(0,'Run under the claims file\'s readings T1 and T2 of the threshold; all agree.')
out=[]
for cid in claims:
    if cid in why:
        note=f'The dataset has no {why[cid]}. Its file list (version 1, the only one) holds only the glossopharyngeal recordings of one rat. The paper says its data are available on request. A search of the SPARC archive on 2026-12-26 found three other datasets from this laboratory (316, 400 and 522), each naming another paper.'
        if cid=='disc-thinner-than-other-implants': note='Depends on fig6-7-thin-encapsulation, which is blocked. '+note
        if cid=='fig6-7-no-inflammation': note+=' The paper also gives no rule for judging the images.'
        if cid.startswith('fig2c'): note+=' For the glossopharyngeal recordings alone the mean ratio is 37.8, 29.7 and 22.7 for the High, Medium and Low groups (see snr-above-10db).'
        out.append(dict(claim=cid,outcome='blocked',blocked_by='data_missing',notes=note)); continue
    v,a=OUT[cid]; d=dict(claim=cid,outcome=v,notebook=NB,output='claim:'+cid)
    if a: d['assumed']=True
    d['notes'],d['deviations']=N[cid]; out.append(d)
F=[
dict(kind='data_missing',severity='major',notebook=NB,output='finding-missing-data',statement='The dataset holds only the hypoxia recordings of the glossopharyngeal nerve of one rat. The vagus recordings, the 10 week impedance and SNR series, the sciatic stimulation thresholds, the bench tests and the histology of the paper are not in it, so 14 of 30 claims cannot be tested. The spike times, the thresholds, the clustering code and the blood oxygen values of the hypoxia experiment are also missing. The readme calls the dataset complete.'),
dict(kind='metadata_insufficient',severity='minor',notebook=NB,output='finding-nerve-pair',statement='Each file has two sets of eight amplifier channels, and no metadata sheet says which one is the nerve. A comment in run_Intan_postProcess.m does; channels 1 to 8 are the nerve and 9 to 16 an electrode just outside it, as a control. The paper does not mention the control. The signals agree with the comment.'),
dict(kind='other',about='data',severity='minor',notebook=NB,output='finding-trigger-drops',statement='The hypoxia trigger drops below 3 V within an event or flickers at its edges in four of seven recordings, for up to 0.59 s. The rule of the authors\' script (above 3 V) alone gives more than the 11 events; joining drops shorter than 1 s gives 11.'),
dict(kind='metadata_error',severity='minor',notebook=NB,output='finding-manifest-time',statement='The source manifest gives 15:05:59 as the start of GN060716_GSK3-16_Hypoxia-2_160617_130559.rhd, whose name gives 13:05:59. The readme says that the primary folder includes MATLAB files; it holds only Intan .rhd files.'),
dict(kind='other',about='data',severity='minor',notebook=NB,output='finding-duplicate-copies',statement='Every recording is deposited twice, under files/primary and files/source, with the same name and checksum. There are 7 recordings in 14 files. files/primary has no manifest.'),
dict(kind='methods_unavailable',statement='The spike threshold is "user-specified" and not given, and the paper does not say whether Figure 4 and Tables 1 and 2 rest on the fuzzy c-means clusters or on clusters separated by hand in UltraMegaSort2000. Several outcomes change with the threshold. Question for the authors. Which threshold was used on each day, and which clusters are in the tables? The censored fractions of Table 2 imply about 6060, 9500 and 8270 spikes on days 7, 10 and 16, which here correspond to 2.7, 5.6 and 6.6 standard deviations.'),
dict(kind='methods_unavailable',statement='The place of the 5 s recovery interval (before or after the 90 s mark) and of the 2 s window (centred or trailing) is not given. The comparisons of recovery with the rate before hypoxia change with it. Question for the authors. Which interval and window were used?'),
dict(kind='methods_unavailable',statement='The paper does not say whether the principal components of Figure 4a and Supplementary Figures 6a and 7a were computed for each day or for all days together. The groups keep their places in the first case and not in the second. Question for the authors. Which was it?')]
rec=dict(schema_version=3,id='mccallum-2017-01',datasets=[dict(archive='sparc',id='48',version='1',doi='10.26275/t4ng-2zm6',relation='primary')],paper='doi:10.1038/s41598-017-10639-w',date=__import__('datetime').date(2026,12,26),entry='mccallum-2017',
provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51968947281')),
inputs=[dict(what='Definitions and default parameters of the UltraMegaSort2000 quality measures (ss_undetected, ss_censored, ss_gaussian_overlap, ss_rpv_contamination, pxcorr), ported to Python. No data.',source='https://github.com/danamics/UMS2K at commit 07e99b11e12a874d044e1367e548baeeb63e507b')],outcomes=out,findings=F)
yaml.safe_dump(rec,open('attempts/mccallum-2017-01.yaml','w'),sort_keys=False,width=100,allow_unicode=True)
E
python3 $TMPDIR/w/rec.py; (time python tools/entry.py all entries/mccallum-2017) 2>&1 | tail -20; python3 $TMPDIR/w/show.py executed/mccallum-2017/reproduce_mccallum_2017.ipynb > $TMPDIR/w/out2.txt; diff $TMPDIR/w/out.txt $TMPDIR/w/out2.txt | head -150; grep -nE "—|–|\brather\b" entries/mccallum-2017/* attempts/mccallum-2017-01.yaml | cut -c1-200
```

```
Installed kernelspec registry-mccallum-2017 in executed/mccallum-2017/.venv/share/jupyter/kernels/registry-mccallum-2017
0 error(s)
pass  reproduce_mccallum_2017.ipynb  (116 s)

real	2m4.844s
user	5m36.554s
sys	0m8.990s
2c2
< read 7 recordings, 1.72 GB, in 25 s
---
> read 7 recordings, 1.72 GB, in 23 s
16,23c16,23
<  day                          file      fs  minutes  amplifiers  low_hz  dsp_hz  high_hz  timestamp_gaps  bytes_left  adc_min_V  adc_max_V  B_raw_sd_uV  B_filt_sd_uV  B_filt_min  B_filt_max
<    7 6_hypoxia_1_160614_134530.rhd 20000.0     1.98          16    97.8   101.1     8850               0           0       0.00       3.29         2.74          1.63       -24.0        29.0
<    7 6_hypoxia_2_160614_134938.rhd 20000.0     1.71          16    97.8   101.1     8850               0           0       0.02       3.29         2.73          1.60       -20.0        25.3
<    7 6_hypoxia_3_160614_135409.rhd 20000.0     2.42          16    97.8   101.1     8850               0           0       0.01       3.29         2.77          1.65       -25.1        27.9
<   10 6_Hypoxia-1_160617_125700.rhd 20000.0     7.88          16    97.8   101.1     8850               0           0       0.00       3.29         2.73          1.64       -30.7        29.8
<   10 6_Hypoxia-2_160617_130559.rhd 20000.0     6.97          16    97.8   101.1     8850               0           0       0.00       3.29         2.74          1.64       -49.7        66.9
<   16 6_Hypoxia-1_160623_132050.rhd 20000.0     8.52          16    97.8   101.1     8850               0           0       0.00       3.29         2.55          1.33       -16.5        18.8
<   16 6_Hypoxia-2_160623_133031.rhd 20000.0     6.68          16    97.8   101.1     8850               0           0       0.00       3.29         2.50          1.25       -22.0        17.8
[... 56 more lines not kept]
```

**Agent**

Checks pass and every number in the record comes from the executed notebook. Comparing prose with outputs turned up three loose sentences to fix. I'm also looking at the figures before the final run.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,base64,os
nb=nbformat.read('executed/mccallum-2017/reproduce_mccallum_2017.ipynb',4);i=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}):
            open(f"{os.environ['TMPDIR']}/w/f{i}.png",'wb').write(base64.b64decode(o.data['image/png']));i+=1
print(i)
E
cd $TMPDIR/w && uv run -q --with pillow python -c "
from PIL import Image
ims=[Image.open(f'f{i}.png').convert('RGB') for i in range(5)]
W=1000;ims=[m.resize((W,int(m.height*W/m.width))) for m in ims]
o=Image.new('RGB',(W,sum(m.height for m in ims)));y=0
for m in ims:o.paste(m,(0,y));y+=m.height
o.save('all.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
5
Shell cwd was reset to
```

Result: no output.

## Prompt

[Image: original 1000x2201, displayed at 909x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Bash**

```bash
python3 - <<'E'
import os
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
W=os.environ['TMPDIR']+'/w/'
ed(W+'build.py',[
('''print(f"      plotted range {c.min():.1f} to {c.max():.1f} Hz")''','''print(f"      plotted range {c.min():.1f} to {c.max():.1f} Hz; mean within 10 ms of zero lag {c[(np.abs(lag) > 1e-9) & (np.abs(lag) < 0.0101)].mean():.1f}, at 20 to 50 ms {c[(np.abs(lag) > 0.0199) & (np.abs(lag) < 0.0501)].mean():.1f}")'''),
('''    print(f"        separation of the two groups''','''    print(f"        spikes with PC2 below -20 uV: {int((P[:, 1] < -20).sum())}, of which in Group 1 {int(((P[:, 1] < -20) & (L == 1)).sum())}")
    print(f"        separation of the two groups'''),
])
ed(W+'texts.py',[
('with as many spikes at the midpoint between the groups as at the group means, and','with about as many spikes at the midpoint between the groups as at the group means, or more, and'),
("The mixture model then puts most spikes of both groups in one component.","The mixture model then puts most spikes of both groups in one component. A small separate cloud is visible on day 10, at low values of the\nsecond component. fcm puts it in Group 1, so it is not the split between the groups."),
('The result is fragile. The rate has regained 4.40 of the spikes/s it lost, 13 of the 16','The result is fragile. The difference is small beside the fall during hypoxia, 13 of the 16'),
('The counts of violations behind these fractions are small (0 to 199).','With T1 the fractions rest on 5 to 96 violations.'),
('and both go back within 90 s.','and both largely go back within 90 s.'),
('The regression is the claims file\'s, as the paper gives no test.',"The regression is the claims file's, as the paper gives no test. On each day the\ncross-correlation is lower within 10 ms of zero lag than at 20 to 50 ms, so the spikes of the two groups avoid each other, as those of one unit would."),
])
E
python3 $TMPDIR/w/build.py && python3 $TMPDIR/w/rec.py
python tools/entry.py all entries/mccallum-2017 2>&1 | tail -3 && python tools/entry.py handover entries/mccallum-2017
python3 $TMPDIR/w/show.py executed/mccallum-2017/reproduce_mccallum_2017.ipynb > $TMPDIR/w/out3.txt; diff $TMPDIR/w/out2.txt $TMPDIR/w/out3.txt; grep -c Traceback $TMPDIR/w/out3.txt
rm -rf entries/mccallum-2017/__pycache__; git status --short | head -20; ls executed/mccallum-2017/handover; date -u
```

```
Installed kernelspec registry-mccallum-2017 in executed/mccallum-2017/.venv/share/jupyter/kernels/registry-mccallum-2017
0 error(s)
pass  reproduce_mccallum_2017.ipynb  (116 s)
wrote executed/mccallum-2017/handover
178a179
>         spikes with PC2 below -20 uV: 15, of which in Group 1 13
181a183
>         spikes with PC2 below -20 uV: 457, of which in Group 1 387
184a187
>         spikes with PC2 below -20 uV: 136, of which in Group 1 99
725c728
<       plotted range 0.0 to 19.4 Hz
---
>       plotted range 0.0 to 19.4 Hz; mean within 10 ms of zero lag 4.7, at 20 to 50 ms 12.1
727c730
<       plotted range 0.0 to 28.1 Hz
---
>       plotted range 0.0 to 28.1 Hz; mean within 10 ms of zero lag 14.2, at 20 to 50 ms 23.0
729c732
<       plotted range 0.0 to 26.0 Hz
[... 21 more lines not kept]
```

**Agent**

One sentence overstates its number: fcm puts 387 of those 457 spikes in Group 1, not all of them. I'm correcting it and refreshing the executed copy.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/texts.py';s=open(p).read();a='fcm puts it in Group 1, so';assert a in s
open(p,'w').write(s.replace(a,'fcm puts most of it in Group 1 (387 of 457 spikes below -20 uV), so'))
E
python3 $TMPDIR/w/build.py && python tools/entry.py all entries/mccallum-2017 2>&1 | tail -2 && python tools/entry.py handover entries/mccallum-2017
python3 $TMPDIR/w/show.py executed/mccallum-2017/reproduce_mccallum_2017.ipynb | diff $TMPDIR/w/out3.txt - ; rm -rf entries/mccallum-2017/__pycache__; ls entries/mccallum-2017; date -u
```

```
0 error(s)
pass  reproduce_mccallum_2017.ipynb  (115 s)
wrote executed/mccallum-2017/handover
README.md
cnt_rhd.py
cnt_sort.py
entry.yaml
reproduce_mccallum_2017.ipynb
requirements.in
requirements.lock.txt
Sat Dec 26 16:12:52 UTC 2026
```

**Agent**

The attempt on McCallum et al. (2017) is finished. Of 30 claims, 7 are reproduced, 3 partially reproduced, 6 not reproduced and 14 blocked. The entry passes its checks and runs from a clean environment, and the handover package is built. I have not verified my own work, and nothing is committed.

**Main result.** The response to hypoxia is clear on all three days. The two spike groups are not distinct clusters, though: spike amplitudes form one continuous distribution, which fuzzy c-means (fcm) cuts in half. During hypoxia the total spike rate stays the same (13.31 and 13.15 per second), while the median spike height rises from 10.05 to 13.10 µV.

## 1. Outcomes

"Assumed" marks an outcome that rests on a choice the paper leaves open.

| Claim | Outcome | Leading reading |
|---|---|---|
| fig3c-two-groups | Not reproduced (assumed) | 0 of 3 days within the overlap limits |
| fig3d-group1-falls | Reproduced (assumed) | −6.00 spikes/s, p = 3.3e-05 |
| fig3d-group1-recovers | Reproduced (assumed) | +4.40, p = 9.7e-05 |
| fig3d-group1-returns-to-baseline | Not reproduced (assumed) | −0.93, p = 0.030; fragile, as 13 of 16 readings find no difference |
| fig3d-group2-rises | Reproduced | +5.65, p = 0.0005 |
| fig3d-group2-recovers | Reproduced | −3.99, p = 0.00049 |
| fig3d-group2-above-baseline | Partially reproduced (assumed) | +0.71, p = 0.063 |
| fig3-hypoxia-repeatable-days | Reproduced | 3 of 3 days, 11 of 11 events |
| table1-refractory-below-017 | Not reproduced (assumed) | 2 of 6 values below 0.17 |
| table2-group1-more-undetected | Reproduced (assumed) | 3 of 3 days |
| table2-few-censored-overlapping | Partially reproduced (assumed) | 8 of 12 within limits |
| fig4a-pc-stable | Reproduced (assumed) | 6 of 6 with components per day, 3 of 6 with common ones |
| fig4b-crosscorrelation-trend | Reproduced (assumed) | slope 19.1 Hz per s, p = 0.0066 |
| fig4cd-refractory-day10 | Not reproduced (assumed) | 96 violations in Group 1, 13 in Group 2 |
| methods-five-components | Not reproduced | 96.5 to 98.2% of variance, not above 99% |
| snr-above-10db | Partially reproduced | every group above 10 dB; no vagus data |
| 14 others (vagus, SNR and impedance series, bench, histology, sciatic) | Blocked, `data_missing` | |

## 2. The dataset, assumptions and questions

**Dataset (version 1, the only one).** It holds seven recordings from one rat. All 11 hypoxia events are there, and only recordings 1 and 2 lack 90 s of recovery, as the paper says. Problems found:
- **Major:** the paper's other experiments are missing. So are the spike times, thresholds, clustering code and blood oxygen values.
- **Minor:**
  - The nerve channel is named only in a code comment.
  - The trigger drops out or flickers in four recordings.
  - One start time in the manifest is two hours late, and the readme misdescribes the primary folder.
  - Every recording is deposited twice.

**Assumptions:**
- The spike threshold is 3.9 SD, the default of UltraMegaSort2000 (UMS2000), the sorting package the paper names.
- The quality measures rest on the fcm clusters, not on clusters separated by hand.
- The recovery rate is taken over the 5 s that end 90 s after the event.
- Principal components are computed for each day.

**Questions for the paper's authors:**
- Which threshold was used on each day, and which clusters are behind Tables 1 and 2 and Figure 4?
- Where exactly are the 5 s recovery interval and the 2 s window?
- Were the components computed per day or over all days?

I asked a reader nothing.

## 3. Points where the protocol or claims file was unclear

1. **Dependent claims.** The protocol does not say what happens to a claim whose `depends_on` claim is not reproduced (only when it is blocked). I tested them all.
2. **T2 threshold search.** The claims file gives no search range, and the match is not unique. I searched 2.5 to 8 SD, because most spikes are lost above that.
3. **Extra reading.** Table 2's censored fractions imply how many spikes the authors had. I show the matching threshold as a variant (T3) that decides nothing.
4. **Code in the dataset.** The claims file says the paper links no code, but the dataset holds the authors' filtering script. The protocol does not rank such code. I used it only for details the paper leaves open: the nerve channel, the filter and the trigger level.
5. **Leading readings.** The claims file judges "returns to baseline" on the leading readings alone, even though most other readings disagree. I followed it and called the result fragile.
6. **When to mark `assumed`.** This is unclear when all tested readings agree but an untestable one (hand sorting) remains. I marked those outcomes as assumed.
7. **Duplicate copies.** The severity table lists "one recording deposited as two" as critical. These copies share a name and checksum across `primary` and `source`, so I rated them minor.

## 4. Runtime and failures

The notebook takes about 2 minutes, and the work finished at 16:12 UTC. No outcome changed across the five seeds. The protocols.io page for the dataset showed only its abstract, so I could not check its steps for method details.

The record is `attempts/mccallum-2017-01.yaml`, and the entry is in `entries/mccallum-2017/`.

## End of run

40 turns, 20 minutes, $4.36 at API prices, result: success.
