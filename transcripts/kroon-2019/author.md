# kroon-2019 · author · run 49851014830

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (73.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc6f799c-d8c0-4acd-973e-02953f7747cd/tool-results/b6n9kop63.txt

Preview (first 2KB):
Wed Dec 16 16:54:30 UTC 2026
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

**Agent calls Bash**

```bash
cat README.md | head -150; echo ----; cat docs/archives/ebrains.md; ls docs docs/archives; ls paper claims/kroon-2019.yaml entries/fouke-2025; cat papers/datasets/kroon-2019.yaml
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
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -120; cat claims/kroon-2019.yaml
```

```
<persisted-output>
Output too large (38.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc6f799c-d8c0-4acd-973e-02953f7747cd/tool-results/btw6l9h1s.txt

Preview (first 2KB):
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
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/kroon-2019.yaml"
}
```

```
1	# Claims for Kroon, Dawitz, Kramvis et al. (2019), Frontiers in Cellular Neuroscience 13, 315,
2	# doi:10.3389/fncel.2019.00315, tested on EBRAINS dataset H38T-5C2 (doi:10.25493/H38T-5C2).
3	#
4	# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-12-16, following docs/protocol.md, version pilot-20, Reader section.
6	#
7	# Text read. The version of record as open access JATS from Europe PMC (PMC6637283), flattened to
8	# paper/10.3389-fncel.2019.00315.txt: main text, Table 1, figure legends and Methods. The paper
9	# mentions no supplementary material. No PDF was available. The flattened text drops the figure
10	# labels; the legends were assigned to figures by their content and the Results citations: the
11	# sIPSC legend in pyramidal neurons is Figure 1, the Martinotti cell legend Figure 2, the layer 1
12	# legend Figure 3, the fast-spiking legend Figure 4 and the EPSC legend Figure 5. Panel letters
13	# for evoked EPSCs differ between the text and the Figure 5 legend: the Results cite Figure 5G
14	# for the evoked protocol and 5H to 5J for the depression, the Methods cite Figure 5H for the
15	# recordings made during DHPG and Figure 1B for the stimulation pipette, while the legend puts
16	# the protocol in 5H, the wash-in in 5I and the binned depression in 5J. Sources below follow the
17	# legend.
18	#
19	# Code. The paper links no code. Electrophysiology was analysed with custom Matlab scripts and
20	# statistics run in Prism 7; normality was tested with Shapiro-Wilk tests and the test for each
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705?limit=500" > list.json; python -c "
import json;d=json.load(open('list.json'));print({k:v for k,v in d.items() if k!='objects'});o=d['objects'];print(len(o))
for x in o: print(x['name'],x['bytes'])
"; grep -n -i -A30 'h38t' targets/ebrains.json | head -80
```

Result: the fetched text is not kept.

**Agent**

Small dataset: 29 ABF files (L1 and L2/3 interneurons) plus an overview spreadsheet, one version (v1). Reading the overview and descriptor next.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import pyabf, openpyxl, fsspec, pypdf" 2>&1; which uv; python --version; uv venv -q v && . v/bin/activate && uv pip install -q pyabf openpyxl fsspec aiohttp requests pypdf pandas scipy numpy && python - <<'EOF'
import fsspec, io, pandas as pd, pypdf
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705/"
with fsspec.open(B+"HumanData_overview.xlsx","rb") as f: b=f.read()
for name,df in pd.read_excel(io.BytesIO(b),sheet_name=None,header=None).items():
    print(name); print(df.to_string())
with fsspec.open(B+"EBRAINS-DataDescriptor_d36336ac-1613-410c-99f6-ac9691545705.pdf","rb") as f: b=f.read()
r=pypdf.PdfReader(io.BytesIO(b))
for p in r.pages: print(p.extract_text())
EOF
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pyabf, openpyxl, fsspec, pypdf
ModuleNotFoundError: No module named 'pyabf'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Python 3.13.18
Sheet1
                            0                    1               2                       3                            4           5                         6        7       8    9
0                   File name      Date of slicing  Cortical layer  Intracellular solution                Drugs in bath  Ihold (pA)                      Note  patient  gender  age
1                         NaN                  NaN             NaN                     NaN                          NaN         NaN                       NaN      NaN     NaN  NaN
2   2015_06_24_s3_c1_0001.abf  2015-06-24 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)           0                       NaN    H0088  Female   53
3    2015_07_08_s2c1_0002.abf  2015-07-08 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)           0                       NaN    H0089  Female   22
4    2015_07_15_s2c1_0002.abf  2015-07-15 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)         -50                       NaN    H0090    Male   57
5    2015_11_04_s1c1_0001.abf  2015-11-04 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)         -35                       NaN    H0093  Female   18
6    2015_11_04_s2c1_0001.abf  2015-11-04 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)         -25                       NaN    H0093  Female   18
7    2015_11_04_s3c1_0001.abf  2015-11-04 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)         -25                       NaN    H0093  Female   18
8    2015_12_02_s1c1_0001.abf  2015-12-02 00:00:00               1                high Cl-  CNQX (10 uM), D-APV (50 uM)         -70                   
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'EOF'
import fsspec, io, json, pyabf, numpy as np, tempfile
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705/"
names=[o['name'] for o in json.load(open('list.json'))['objects'] if o['name'].endswith('.abf')]
for n in names:
    with fsspec.open(B+n,"rb") as f: b=f.read()
    # pyabf needs a path; check
    try:
        a=pyabf.ABF(io.BytesIO(b))
    except Exception as e:
        print(n,"ERR",e); break
    print(n, a.abfVersionString, a.protocol, "rate",a.dataRate,"sweeps",a.sweepCount,"len_s",round(a.sweepLengthSec,2),"ch",a.channelCount,a.adcNames,a.adcUnits,a.dacUnits,"tags",a.tagComments,a.tagTimesSec[:5], a.abfDateTime)
EOF
```

```
L1/2015_06_24_s3_c1_0001.abf ERR '_io.BytesIO' object has no attribute 'lower'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python -c "import pyabf;print(pyabf.__version__, pyabf.__file__)"; grep -n "open(\|abfFilePath\|def __init__" v/lib/python3.13/site-packages/pyabf/abf.py | head -40
```

```
2.3.8 /tmp/claude-1001/v/lib/python3.13/site-packages/pyabf/__init__.py
51:    def __init__(self,
52:                 abfFilePath: Union[str, pathlib.Path],
61:        1. abfFilePath -- path to the ABF file.
79:        if (isinstance(abfFilePath, pathlib.Path)):
80:            abfFilePath = str(abfFilePath)
82:        if abfFilePath.lower().endswith(".atf"):
85:        if (os.path.isdir(abfFilePath)):
91:        self.abfFilePath = os.path.abspath(abfFilePath)
92:        self.abfFolderPath = os.path.dirname(self.abfFilePath)
99:        if not os.path.exists(self.abfFilePath):
100:            raise ValueError("ABF file does not exist: %s" % self.abfFilePath)
101:        self.abfID = os.path.splitext(os.path.basename(self.abfFilePath))[0]
103:        with open(self.abfFilePath, 'rb') as fb:
189:        return self.__str__() + f" path={self.abfFilePath}"
529:            with open(tmpFilePath, 'w') as f:
568:        cmd = 'explorer.exe "%s"' % (self.abfFilePath)
603:            with open(self.abfFilePath, 'rb') as fb:
765:            with open(self.abfFilePath, 'rb') as f:
Shell cwd was reset to
```

**Agent**

pyabf needs a path; I'll hand it an in-memory file (`os.memfd_create`), so nothing touches disk.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'EOF'
import fsspec, os, json, pyabf, numpy as np
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705/"
names=[o['name'] for o in json.load(open('list.json'))['objects'] if o['name'].endswith('.abf')]
def load(n):
    with fsspec.open(B+n,"rb") as f: b=f.read()
    fd=os.memfd_create("abf"); os.write(fd,b)
    a=pyabf.ABF(f"/proc/self/fd/{fd}"); os.close(fd); return a
for n in names:
    a=load(n)
    print(n, a.abfVersionString, a.protocol, "rate",a.dataRate,"sweeps",a.sweepCount,"len_s",round(a.sweepLengthSec,2),"ch",a.adcNames,a.adcUnits,a.dacUnits,"tags",a.tagComments,[round(t,1) for t in a.tagTimesSec], a.abfDateTime, "mode", a._adcSection.nTelegraphMode if hasattr(a._adcSection,'nTelegraphMode') else '')
EOF
```

```
L1/2015_06_24_s3_c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-06-25 02:21:54.046000 mode [1]
L1/2015_07_08_s2c1_0002.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-07-08 22:03:38.828000 mode [1]
L1/2015_07_15_s2c1_0002.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-07-15 20:37:42.812000 mode [1]
L1/2015_11_04_s1c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-11-04 16:01:59.062000 mode [1]
L1/2015_11_04_s2c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-11-04 17:47:26.390000 mode [1]
L1/2015_11_04_s3c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-11-04 20:21:43.250000 mode [1]
L1/2015_12_02_s1c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-12-02 19:52:38.625000 mode [1]
L1/2015_12_02_s2c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-12-02 20:52:10.125000 mode [1]
L1/2015_12_02_s3c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-12-02 22:39:21.437000 mode [1]
L1/2015_12_02_s4c1_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-12-02 23:46:29.921000 mode [1]
L1/2015_12_23_s1c2_0001.abf 2.0.0.0 steps-interneurons rate 20000 sweeps 20 len_s 4.0 ch ['IN 1'] ['mV'] ['mV'] tags [] [] 2015-12-23 18:10:42.656000 mode [1]
L1/2017_01_25_s5c1_0000.abf 2.6.0.0 -140d10x30 rate 50000 sweeps 20 len_s 2.0 ch ['IN 1', 'IN 2'] ['mV', 'pA'] ['mV', 'pA'] tags [] [] 2017-01-26 00:12:40.800000 mode [1, 1]
L1/2017_01_25_s6c1_0000.abf 2.6.0.0 -140d10x30 rate 50000 sweeps 21 len_s 2.
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*; grep -n -i "allen\|GRM\|CPM\|Hodge\|layer" paper/10.3389-fncel.2019.00315.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sIL --max-time 30 "https://celltypes.brain-map.org/api/v2/well_known_file_download/694416044" | head -30; curl -s --max-time 30 "https://api.brain-map.org/api/v2/data/query.json?criteria=model::WellKnownFile,rma::criteria,[id\$eq694416044]" | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

Reachable: a 309 MB zip of the 2018-06-14 MTG release, which is the data Hodge et al. 2018 describes. Inspecting its contents in memory.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; /usr/bin/time -v python - <<'EOF' 2>&1 | grep -v "^\s*\(Page\|Vol\|Invol\|Swap\|File\|Socket\|Signal\|Average\|Exit\|Minor\|Major\|Percent\|System time\|User time\)"
import fsspec, zipfile, io, time, hashlib, pandas as pd
t=time.time()
with fsspec.open("https://celltypes.brain-map.org/api/v2/well_known_file_download/694416044","rb") as f: b=f.read()
print(len(b), time.time()-t, hashlib.sha256(b).hexdigest())
z=zipfile.ZipFile(io.BytesIO(b))
for i in z.infolist(): print(i.filename,i.file_size,i.compress_size)
s=pd.read_csv(z.open([n for n in z.namelist() if 'samples' in n][0]))
print(s.columns.tolist()); print(s.head(3).T)
print(s.brain_subregion.value_counts()); 
c=s.cluster.value_counts(); print(c.to_string())
g=pd.read_csv(z.open([n for n in z.namelist() if 'genes' in n][0])); print(g.columns.tolist()); print(g[g.gene.isin(['GRM1','GRM5'])])
EOF
```

```
308844265 4.510661602020264 cf5207902880df44e1271b38f577b0a28061971712f0e780fe08f113115b6eab
human_MTG_2018-06-14_exon-matrix.csv 1698093459 153388754
human_MTG_2018-06-14_genes-rows.csv 3365086 614659
human_MTG_2018-06-14_intron-matrix.csv 1695038730 153443937
human_MTG_2018-06-14_readme.txt 3635 1377
human_MTG_2018-06-14_samples-columns.csv 6533716 1394596
['sample_name', 'sample_id', 'sample_type', 'organism', 'donor', 'sex', 'age_days', 'brain_hemisphere', 'brain_region', 'brain_subregion', 'facs_date', 'facs_container', 'facs_sort_criteria', 'rna_amplification_set', 'library_prep_set', 'library_prep_avg_size_bp', 'seq_name', 'seq_tube', 'seq_batch', 'total_reads', 'percent_exon_reads', 'percent_intron_reads', 'percent_intergenic_reads', 'percent_rrna_reads', 'percent_mt_exon_reads', 'percent_reads_unique', 'percent_synth_reads', 'percent_ecoli_reads', 'percent_aligned_reads_total', 'complexity_cg', 'genes_detected_cpm_criterion', 'genes_detected_fpkm_criterion', 'class', 'cluster']
                                                 0  ...                    2
sample_name                    F1S4_160106_001_B01  ...  F1S4_160106_001_E01
sample_id                                556012415  ...            556012412
sample_type                                 Nuclei  ...               Nuclei
organism                              Homo sapiens  ...         Homo sapiens
donor                                    H200.1030  ...            H200.1030
sex                                              M  ...                    M
age_days                                     19710  ...                19710
brain_hemisphere                                 L  ...                    L
brain_region                                   MTG  ...                  MTG
brain_subregion                                 L5  ...                   L5
facs_date                                 1/6/2016  ...             1/6/2016
facs_container                     F1S4_160106_001  ...      F1S4_160106_0
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'EOF'
import fsspec, zipfile, io, time, numpy as np
with fsspec.open("https://celltypes.brain-map.org/api/v2/well_known_file_download/694416044","rb") as f: b=f.read()
z=zipfile.ZipFile(io.BytesIO(b))
print(z.read('human_MTG_2018-06-14_readme.txt').decode())
t=time.time()
with z.open('human_MTG_2018-06-14_exon-matrix.csv') as fh:
    hdr=fh.readline(); print(hdr[:200])
    tot=None
    for i,line in enumerate(fh):
        k=line.index(b',')
        v=np.array(line[k+1:].split(b','),dtype=np.float64) if False else np.fromstring(line[k+1:],sep=',')
        tot=v if tot is None else tot+v
        if i==2000: break
print(time.time()-t, len(tot), line[:k])
EOF
```

```
﻿=================================
Human MTG
=================================

RNA sequencing data of single nuclei isolated from human middle temporal gyrus cortical area (MTG).
The data set includes 15928 single nuclei collected from six cortical layers of MTG.
The sequencing results were aligned to exons and introns in the GRCh38.p2 reference genome using the STAR algorithm, and aggregated counts at the gene level were calculated.
For more details, please see the Documentation tab in the Cell Types web application.

Gene expression data matrices
	human_MTG_2018-06-14_exon-matrix.csv
		Contains the (row, column) matrix of read counts obtained for each (gene, nucleus) based on alignment to exons.
		The first row contains the unique identifiers of the samples (nuclei)
		The first column contains the unique identifiers of the genes
	human_MTG_2018-06-14_intron-matrix.csv
		Contains the (row, column) matrix of read counts obtained for each (gene, nucleus) based on alignment to introns.
		The first row contains the unique identifiers of the samples (nuclei)
		The first column contains the unique identifiers of the genes
		

[... 85 more lines not kept]
```

**Agent**

Parsing one count matrix takes about 80 s (2000 rows in 3.2 s), so the Allen claims fit. Now checking the ABF command waveforms and units.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'EOF'
import fsspec, os, json, pyabf, numpy as np
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705/"
names=[o['name'] for o in json.load(open('list.json'))['objects'] if o['name'].endswith('.abf')]
def load(n):
    with fsspec.open(B+n,"rb") as f: b=f.read()
    fd=os.memfd_create("abf"); os.write(fd,b)
    a=pyabf.ABF(f"/proc/self/fd/{fd}"); os.close(fd); return a
for n in names:
    a=load(n)
    lv=[];cmd=[]
    for s in range(a.sweepCount):
        a.setSweep(s,0); lv.append(a.sweepY); c=a.sweepC; cmd.append((c.min(),c.max()))
    lv=np.array(lv)
    ep=a.sweepEpochs
    line=f"{n} cmdunit={a.sweepUnitsC} cmd[0]={cmd[0]} cmd[-1]={cmd[-1]} Vm range=({lv.min():.1f},{lv.max():.1f}) median_first10ms={np.median(lv[:,:int(a.dataRate*0.01)]):.1f} epochs={[(p1/a.dataRate,l) for p1,l in zip(ep.p1s,ep.levels)][:5]}"
    if a.channelCount>1:
        I=[];
        for s in range(a.sweepCount):
            a.setSweep(s,1); I.append((a.sweepY.min(),a.sweepY.max()))
        line+=f" IN2[0]={np.round(I[0],1)} IN2[-1]={np.round(I[-1],1)}"
    print(line)
EOF
```

```
L1/2015_06_24_s3_c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-70.0,44.9) median_first10ms=-63.1 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_07_08_s2c1_0002.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-86.3,18.9) median_first10ms=-63.8 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_07_15_s2c1_0002.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-88.6,37.8) median_first10ms=-59.2 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_11_04_s1c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-120.4,43.3) median_first10ms=-75.1 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_11_04_s2c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-95.4,33.5) median_first10ms=-75.5 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_11_04_s3c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-101.2,37.7) median_first10ms=-79.4 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_12_02_s1c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-97.6,28.1) median_first10ms=-71.2 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_12_02_s2c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-94.3,30.8) median_first10ms=-76.0 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_12_02_s3c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-116.0,24.8) median_first10ms=-65.4 epochs=[(0.0, 0.0), (0.0625, 0.0)]
L1/2015_12_02_s4c1_0001.abf cmdunit=mV cmd[0]=(np.float64(0.0), np.float64(0.0)) cmd[-1]=(np.float64(0.0), np.float64(0.0)) Vm range=(-99.7,25.8) median_first10
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'EOF'
import fsspec, os, pyabf, numpy as np
B="https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705/"
for n in ["L2-3/2016_03_23_s3c2_0000.abf","L2-3/2016_09_14_s1c1_0000.abf","L2-3/2016_10_05_s3c1_0000.abf","L1/2015_06_24_s3_c1_0001.abf"]:
    with fsspec.open(B+n,"rb") as f: b=f.read()
    fd=os.memfd_create("abf"); os.write(fd,b); a=pyabf.ABF(f"/proc/self/fd/{fd}"); os.close(fd)
    e=a._epochPerDacSection
    print(n, "nDAC",e.nDACNum, "type",e.nEpochType, "init",e.fEpochInitLevel, "inc",e.fEpochLevelInc, "dur",e.lEpochInitDuration)
    d=a._dacSection; print("  dac units", d.sDACChannelUnit if hasattr(d,'sDACChannelUnit') else None, "wfEnable", getattr(d,'nWaveformEnable',None), "wfSource", getattr(d,'nWaveformSource',None))
    print("  adc names/units", a.adcNames, a.adcUnits, a.holdingCommand if hasattr(a,'holdingCommand') else '')
EOF
```

```
L2-3/2016_03_23_s3c2_0000.abf nDAC [1, 1, 1] type [1, 1, 1] init [0.0, -300.0, 0.0] inc [0.0, 50.0, 0.0] dur [6000, 16000, 0]
  dac units None wfEnable [0, 1, 0, 0] wfSource [1, 1, 1, 1]
  adc names/units ['IN 1'] ['mV'] [0.0, 0.0, 0.0, 0.0]
L2-3/2016_09_14_s1c1_0000.abf nDAC [1, 1, 1] type [1, 1, 1] init [0.0, -150.0, 0.0] inc [0.0, 50.0, 0.0] dur [2000, 8000, 0]
  dac units None wfEnable [0, 1, 0, 0, 0, 0, 0, 0] wfSource [1, 1, 1, 1, 1, 1, 1, 1]
  adc names/units ['IN 1'] ['mV'] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
L2-3/2016_10_05_s3c1_0000.abf nDAC [1, 1, 1] type [1, 1, 1] init [0.0, -350.0, 0.0] inc [0.0, 50.0, 0.0] dur [10000, 40000, 0]
  dac units None wfEnable [0, 1, 0, 0, 0, 0, 0, 0] wfSource [1, 1, 1, 1, 1, 1, 1, 1]
  adc names/units ['IN 1', 'IN 2'] ['mV', 'pA'] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
L1/2015_06_24_s3_c1_0001.abf nDAC [1, 1, 1] type [1, 1, 1] init [0.0, -20.0, 0.0] inc [0.0, 5.0, 0.0] dur [6000, 16000, 0]
  dac units None wfEnable [0, 1, 0, 0] wfSource [1, 1, 1, 1]
  adc names/units ['IN 1'] ['mV'] [0.0, 0.0, 0.0, 0.0]
Shell cwd was reset to
```

**Agent**

The step amplitudes are in the DAC 1 epoch table (for example -300 pA plus 50 pA per sweep), so the protocol can be read. Looking at the paper's Table 1 and methods to compare patients and solutions.

**Agent calls Bash**

```bash
sed -n 1,10p paper/10.3389-fncel.2019.00315.txt | cut -c1-300; grep -n -i "table\|H0\|patient\|data availab\|request" paper/10.3389-fncel.2019.00315.txt | cut -c1-400 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 27,700p paper/10.3389-fncel.2019.00315.txt | cut -c1-200 | head -120; sed -n 775,810p paper/10.3389-fncel.2019.00315.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'EOF'
L=[l.strip() for l in open('paper/10.3389-fncel.2019.00315.txt')]
i=L.index('Medication used')
vals=[x for x in L[i+1:] if x][:400]
end=next(k for k,v in enumerate(vals) if v.startswith('MTS, mesial') or v.startswith('#') or len(v)>120)
print(end, vals[end][:200])
rows=[vals[k:k+8] for k in range(0,end,8)]
for r in rows: print(r)
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 1500 omr.py; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:12]: print('----',c['cell_type'],c.get('metadata')); print(''.join(c['source'])[:1500])
"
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
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -150; ls attempts | grep kroon; ls questions | head; python tools/entry.py --help 2>&1 | head -20
```

```
cat: attempts/fouke-2025-01.yaml: No such file or directory
ls: cannot access 'attempts': No such file or directory
ls: cannot access 'questions': No such file or directory
python: can't open file 'entries/fouke-2025/tools/entry.py': [Errno 2] No such file or directory
```

**Agent calls Bash**

```bash
cd  sed -n 1,400p attempts/fouke-2025-01.yaml; ls attempts | grep kroon; ls questions | head -3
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
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas tools; date -u
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=1)[:14000])"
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
[... 525 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=1)[14000:22000])"; python -c "
import json;s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s['properties'],indent=0)[:3000])"
```

```
hat the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.",
      "enum": [
       "data",
       "paper"
      ]
     },
     "severity": {
      "description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check that passed is not a finding). Required from protocol pilot-18.",
      "enum": [
       "critical",
       "major",
       "minor",
       "none"
      ]
     },
     "datasets": {
      "description": "For a finding about the data, in an attempt that used several datasets: the folders of the datasets it is about (000147, crcns-hc-18). Unset: the attempt's one dataset, or all of them.",
      "type": "array",
      "minItems": 1,
      "items": {
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def check\|error(\|errors.append\|warn" tools/entry.py | head -80; wc -l tools/entry.py
```

```
83:    def error(self, where, message: str) -> None:
84:        self.errors.append(f"{where}: {message}")
151:        report.error(path.relative_to(ROOT), problem)
160:        report.error(path.relative_to(ROOT), message)
182:def check(entry_dir: Path) -> Report:
189:        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
200:            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")
204:        report.error(rel, "no requirements.in")
206:        report.error(rel, "no requirements.lock.txt; run `tools/entry.py lock`")
210:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
217:                report.error(rel / "requirements.lock.txt", f"{name} is required but not locked; re-run lock")
228:            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
231:                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
269:                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 220,250p tools/entry.py; sed -n 425,500p tools/entry.py; grep -n "LOCAL_PATH\|local path\|_RE =\|re.compile" tools/entry.py | head
```

```
used = [r["id"].split(":", 1)[1].partition("/")
            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
    archives = {r["id"].split(":", 1)[1].partition("/")[0]: r["id"].split(":", 1)[0]
                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
    dandisets = [d for d, _, _ in used]
    versions = {d: v for d, _, v in used}
    if entry.get("type") in ("orientation", "reproduction"):
        if not dandisets:
            report.error(rel / "entry.yaml", "an orientation or reproduction entry must relate to a dataset")
        for d, v in versions.items():
            if not v:
                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())

    for name in [n for n in listed if n in present]:
        path = entry_dir / name
        nb = nbformat.read(path, as_version=4)
        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
[... 97 more lines not kept]
```

**Agent**

Format and checks understood. Checking whether the paper's authors deposited other datasets that the registry knows about.

**Agent calls Bash**

```bash
python - <<'EOF'
import json
d=json.load(open('targets/ebrains.json'))
L=d if isinstance(d,list) else d.get('targets',d)
print(type(d), len(L))
for t in L:
    s=json.dumps(t).lower()
    if any(k in s for k in ['kroon','mglur','martinotti','dhpg','fncel.2019.00315','meredith']):
        print(t['id'], t['name'], t.get('papers') or t.get('paper'))
EOF
grep -rl -i "fncel.2019.00315\|kroon" targets papers 2>/dev/null | head
```

```
<class 'dict'> 51
axts-en0 Lateral Inhibition by Martinotti Interneurons is Facilitated by cholinergic Inputs in Human Neocortex [{'doi': '10.1038/s41467-018-06628-w', 'title': 'Lateral inhibition by Martinotti interneurons is facilitated by cholinergic inputs in human and mouse neocortex', 'relation': 'IsDocumentedBy', 'resource_type': 'JournalArticle', 'preprint': False}]
h38t-5c2 Physiological data recording of interneurons from human temporal neocortex [{'doi': '10.3389/fncel.2019.00315', 'title': 'Group I mGluR-Mediated Activation of Martinotti Cells Inhibits Local Cortical Circuitry in Human Cortex', 'relation': 'IsDocumentedBy', 'resource_type': 'JournalArticle', 'preprint': False}]
targets/ebrains.json
papers/manifest.yaml
papers/match/ebrains-h38t-5c2.yaml
papers/datasets/kroon-2019.yaml
papers/keys.yaml
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-h38t-5c2.yaml | head -60
```

```
# Whether each paper EBRAINS:h38t-5c2 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: h38t-5c2
date: '2026-12-16'
papers:
- doi: 10.3389/fncel.2019.00315
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset, deposited by the paper's authors, holds current-step recordings of 15 layer 1 and 15 layer 2/3 interneurons from human temporal cortex, which match the cell characterization behind the paper's interneuron types (15 recorded L1 interneurons; Martinotti and fast-spiking cells in L2/3). The paper's main findings rest on DHPG wash-in recordings, pyramidal neuron recordings, immunohistochemistry and Allen Institute RNA-seq, none of which the archive metadata describes, so only the cell-type characterization can be tested and it is uncertain that the deposited cells are exactly the paper's.
  evidence:
  - source: archive metadata
    quote: Electrophysiological cell properties are determined by current injections into the cell. These data can be used to classify the interneurons into subtypes.
[... 9 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/kroon-2019/kroon2019.py",
 "content": "\"\"\"Loading and measures for EBRAINS dataset H38T-5C2 and the Allen human MTG RNA-seq data.\n\nKroon, Dawitz, Kramvis et al. (2019), Frontiers in Cellular Neuroscience 13, 315,\ndoi:10.3389/fncel.2019.00315.\n\nThe dataset, \"Physiological data recording of interneurons from human temporal neocortex\"\n(doi:10.25493/H38T-5C2, version v1, Knowledge Graph id d36336ac-1613-410c-99f6-ac9691545705),\nholds one Axon Binary File (ABF) per cell, in folders L1 and L2-3, an overview spreadsheet and a\ndata descriptor. Files are read anonymously through the EBRAINS data proxy and held in memory;\npyabf needs a path, so each file is handed to it as an anonymous in-memory file (memfd). Nothing\nis written to disk.\n\nThe GRM1 and GRM5 claims use the Allen Institute human middle temporal gyrus (MTG) single-nucleus\nRNA-seq release of 2018-06-14 (Hodge et al., 2018), streamed from the Allen Institute's\ndownload service and checked against its sha256.\n\nWhere the parameters come from:\n\n- Step amplitudes are read from the epoch table of the analog output that carries the step\n  waveform (the file's own protocol). In files with a second input channel (\"stimulus signal\n  included\" in the overview) the recorded current is compared with it.\n- Spike detection (upward crossings of 0 mV), the half-width of the first spike, the maximum\n  firing rate over steps and rebound spikes within 300 ms of the end of a hyperpolarizing step\n  are standard choices for a description of the cells. No claim's outcome rests on them; they\n  only describe what the dataset holds.\n- CPM is counts per million of exon plus intron reads, as the Allen release's readme defines\n  its CPM criterion (\"intron and exon counts included\"). The paper plots CPM (Methods,\n  Quantification of GRM1 and GRM5 Expression) without defining it.\n- Nuclei are pooled into SST, PVALB, PAX6/LAMP5 and excitatory types by the marker in the\n  cluster name, as the Methods say (\"pooled to represent higher-order hierarchical clusters\n  (SST, PVALB, PAX6/LAMP5, and excitatory types)\"). Nuclei without a cluster (\"no class\") are\n  left out, since the Methods pool \"transcriptomic types\". Layers are the dissection layer\n  (`brain_subregion`), the Methods' \"dissected per layer\".\n\"\"\"\n\nimport hashlib\nimport io\nimport os\nimport zipfile\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nimport pyabf\nimport requests\n\nDATASET = \"EBRAINS:H38T-5C2\"\nDATASET_DOI = \"10.25493/H38T-5C2\"\nDATASET_VERSION = \"v1\"\nKG_ID = \"d36336ac-1613-410c-99f6-ac9691545705\"\nBASE = f\"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}\"\n\nALLEN_URL = \"https://celltypes.brain-map.org/api/v2/well_known_file_download/694416044\"\nALLEN_FILE = \"human_MTG_gene_expression_matrices_2018-06-14.zip\"\nALLEN_SHA256 = \"cf5207902880df44e1271b38f577b0a28061971712f0e780fe08f113115b6eab\"\nALLEN_PREFIX = \"human_MTG_2018-06-14_\"\n\n\ndef list_files():\n    \"\"\"Every object the data proxy lists for the dataset version, with its size in bytes.\"\"\"\n    r = requests.get(BASE, params={\"limit\": 500}, timeout=60)\n    r.raise_for_status()\n    return pd.DataFrame([{\"name\": o[\"name\"], \"bytes\": o[\"bytes\"]} for o in r.json()[\"objects\"]])\n\n\ndef read_bytes(name):\n    with fsspec.open(f\"{BASE}/{name}\", \"rb\") as f:\n        return f.read()\n\n\ndef overview():\n    \"\"\"The overview spreadsheet, one row per file; its second row is empty and is dropped.\"\"\"\n    df = pd.read_excel(io.BytesIO(read_bytes(\"HumanData_overview.xlsx\")))\n    return df.dropna(how=\"all\").reset_index(drop=True)\n\n\ndef descriptor_text():\n    import pypdf\n    reader = pypdf.PdfReader(io.BytesIO(read_bytes(f\"EBRAINS-DataDescriptor_{KG_ID}.pdf\")))\n    return \"\\n\".join(p.extract_text() for p in reader.pages)\n\n\ndef open_abf(name):\n    \"\"\"Read one ABF file into memory and open it with pyabf through an in-memory file.\"\"\"\n    data = read_bytes(name)\n    fd = os.memfd_create(\"abf\")\n    try:\n        os.write(fd, data)\n        abf = pyabf.ABF(f\"/proc/self/fd/{fd}\")\n    finally:\n        os.close(fd)\n    abf.n_bytes = len(data)\n    abf.sha256 = hashlib.sha256(data).hexdigest()\n    return abf\n\n\ndef step_protocol(abf):\n    \"\"\"Step epoch of the analog output that carries the waveform: (dac, start_s, duration_s,\n    first amplitude, increment). ABF files start each sweep with a holding period of 1/64 of\n    the sweep before the first epoch.\"\"\"\n    ep = abf._epochPerDacSection\n    dacs = sorted(set(ep.nDACNum))\n    for dac in dacs:\n        rows = [i for i, d in enumerate(ep.nDACNum) if d == dac]\n        t = abf.sweepPointCount // 64\n        for i in rows:\n            if ep.fEpochInitLevel[i] != 0 or ep.fEpochLevelInc[i] != 0:\n                return {\"dac\": dac, \"start_s\": t / abf.dataRate,\n                        \"duration_s\": ep.lEpochInitDuration[i] / abf.dataRate,\n                        \"first_pA\": ep.fEpochInitLevel[i], \"increment_pA\": ep.fEpochLevelInc[i]}\n            t += ep.lEpochInitDuration[i]\n    return None\n\n\ndef sweeps(abf, channel=0):\n    out = []\n    for s in range(abf.sweepCount):\n        abf.setSweep(s, channel=channel)\n        out.append(abf.sweepY.copy())\n    return np.array(out)\n\n\ndef spike_times(v, rate, threshold=0.0):\n    \"\"\"Indices of upward crossings of `threshold` mV (standard choice).\"\"\"\n    above = v > threshold\n    return np.flatnonzero(above[1:] & ~above[:-1]) + 1\n\n\ndef half_width_ms(v, rate, peak_index):\n    \"\"\"Width of a spike at half its height above its threshold (dV/dt above 20 V/s, standard).\"\"\"\n    dv = np.diff(v) * rate / 1000.0\n    lo = max(peak_index - int(0.003 * rate), 1)\n    seg = np.flatnonzero(dv[lo:peak_index] > 20)\n    if len(seg) == 0:\n        return np.nan\n    thr_i = lo + seg[0]\n    peak_i = thr_i + int(np.argmax(v[thr_i:thr_i + int(0.002 * rate)]))\n    half = (v[thr_i] + v[peak_i]) / 2\n    up = thr_i + np.flatnonzero(v[thr_i:peak_i + 1] >= half)[0]\n    down_seg = np.flatnonzero(v[peak_i:peak_i + int(0.005 * rate)] < half)\n    if len(down_seg) == 0:\n        return np.nan\n    return (peak_i + down_seg[0] - up) / rate * 1000\n\n\ndef cell_features(abf):\n    \"\"\"Descriptive features of one step recording (standard choices; see the module docstring).\"\"\"\n    v = sweeps(abf, 0)\n    rate = abf.dataRate\n    p = step_protocol(abf)\n    i0 = int(round(p[\"start_s\"] * rate))\n    i1 = i0 + int(round(p[\"duration_s\"] * rate))\n    amps = p[\"first_pA\"] + p[\"increment_pA\"] * np.arange(abf.sweepCount)\n    counts = np.array([len(spike_times(v[s, i0:i1], rate)) for s in range(len(v))])\n    base = np.median(v[:, :i0])\n    firing = np.flatnonzero(counts > 0)\n    hw = np.nan\n    if len(firing):\n        s = firing[0]\n        k = i0 + spike_times(v[s, i0:i1], rate)[0]\n        hw = half_width_ms(v[s], rate, k)\n    neg = np.flatnonzero(amps < 0)\n    rebound = [len(spike_times(v[s, i1:i1 + int(0.3 * rate)], rate)) for s in neg]\n    return {\"sweeps\": abf.sweepCount, \"step_s\": p[\"duration_s\"], \"amp_min_pA\": amps.min(),\n            \"amp_max_pA\": amps.max(), \"baseline_mV\": base,\n            \"rheobase_pA\": amps[firing[0]] if len(firing) else np.nan,\n            \"max_rate_Hz\": counts.max() / p[\"duration_s\"], \"half_width_ms\": hw,\n            \"rebound_sweeps\": int(np.sum(np.array(rebound) > 0)), \"neg_sweeps\": len(neg)}\n\n\ndef allen_zip():\n    \"\"\"The Allen MTG release in memory, checked against its sha256.\"\"\"\n    with fsspec.open(ALLEN_URL, \"rb\") as f:\n        data = f.read()\n    digest = hashlib.sha256(data).hexdigest()\n    if digest != ALLEN_SHA256:\n        raise ValueError(f\"{ALLEN_FILE} has sha256 {digest}, not the pinned {ALLEN_SHA256}\")\n    return zipfile.ZipFile(io.BytesIO(data))\n\n\ndef allen_expression(z, genes=(\"GRM1\", \"GRM5\")):\n    \"\"\"Per nucleus: the sample table, the library size (exon plus intron reads over all genes),\n    the number of genes with any read (to check against `genes_detected_cpm_criterion`), and the\n    exon plus intron counts and CPM of `genes`. The two matrices are streamed row by row.\"\"\"\n    samples = pd.read_csv(z.open(ALLEN_PREFIX + \"samples-columns.csv\"))\n    rows = pd.read_csv(z.open(ALLEN_PREFIX + \"genes-rows.csv\"))\n    want = {int(rows.index[rows.gene == g][0]): g for g in genes}\n    n = len(samples)\n    lib = np.zeros(n)\n    detected = np.zeros(n, dtype=int)\n    counts = {}\n    ids_ok = True\n    with z.open(ALLEN_PREFIX + \"exon-matrix.csv\") as fe, z.open(ALLEN_PREFIX + \"intron-matrix.csv\") as fi:\n        he, hi = fe.readline(), fi.readline()\n        names = [x.strip(b'\"\\r\\n').decode() for x in he.split(b\",\")[1:]]\n        if names != samples.sample_name.tolist() or he != hi:\n            raise ValueError(\"matrix columns do not match the sample table\")\n        for r, (le, li) in enumerate(zip(fe, fi)):\n            ke, ki = le.index(b\",\"), li.index(b\",\")\n            if le[:ke] != li[:ki]:\n                raise ValueError(f\"row {r}: exon and intron matrices are not aligned\")\n            x = np.fromstring(le[ke + 1:], sep=\",\") + np.fromstring(li[ki + 1:], sep=\",\")\n            lib += x\n            detected += x > 0\n            if r in want:\n                ids_ok &= int(le[:ke].strip(b'\"')) == int(rows.entrez_id[r])\n                counts[want[r]] = x\n        if r + 1 != len(rows):\n            raise ValueError(f\"{r + 1} matrix rows, {len(rows)} genes\")\n    out = samples.copy()\n    out[\"library_size\"] = lib\n    out[\"genes_detected_check\"] = detected\n    for g in genes:\n        out[g + \"_count\"] = counts[g]\n        out[g + \"_cpm\"] = counts[g] / lib * 1e6\n    out.attrs[\"entrez_ids_match\"] = bool(ids_ok)\n    parts = out.cluster.str.split()\n    out[\"marker\"] = np.where(out[\"class\"].isin([\"GABAergic\"]), parts.str[2], None)\n    out[\"layer\"] = out.brain_subregion\n    return out\n\n\ndef group_summary(df, genes=(\"GRM1\", \"GRM5\")):\n    row = {\"n\": len(df)}\n    for g in genes:\n        row[g + \"_median_cpm\"] = float(np.median(df[g + \"_cpm\"])) if len(df) else np.nan\n        row[g + \"_frac_gt0\"] = float(np.mean(df[g + \"_cpm\"] > 0)) if len(df) else np.nan\n    return row\n"
}
```

```
File created successfully at: entries/kroon-2019/kroon2019.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cd entries/kroon-2019; time python - <<'EOF'
import kroon2019 as k, pandas as pd, numpy as np
pd.set_option("display.width",250)
files=k.list_files(); abfs=files[files.name.str.endswith('.abf')].name.tolist()
rows=[]
for n in abfs:
    a=k.open_abf(n); f=k.cell_features(a); p=k.step_protocol(a)
    f.update(file=n, dac=p['dac'], start=p['start_s'])
    if a.channelCount>1:
        I=k.sweeps(a,1); r=a.dataRate; i0=int(round(p['start_s']*r)); i1=i0+int(round(p['duration_s']*r))
        amps=p['first_pA']+p['increment_pA']*np.arange(a.sweepCount)
        meas=np.median(I[:,i0+50:i1-50],axis=1)-np.median(I[:,:i0-50],axis=1)
        on=[np.argmax(np.abs(np.diff(I[s]))>abs(amps[s])/2) for s in range(len(I)) if abs(amps[s])>20]
        f.update(cmd_err=float(np.max(np.abs(meas-amps))), onset_ms=float(np.median(on)/r*1000-p['start_s']*1000))
    rows.append(f)
print(pd.DataFrame(rows).round(2).to_string())
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/fsspec/implementations/http.py", line 447, in _info
    await _file_info(
    ...<5 lines>...
    )
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/fsspec/implementations/http.py", line 865, in _file_info
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/aiohttp/client_reqrep.py", line 842, in raise_for_status
    raise ClientResponseError(
    ...<5 lines>...
    )
aiohttp.client_exceptions.ClientResponseError: 500, message='Internal Server Error', url='https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705/L1/2015_06_24_s3_c1_0001.abf'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "entries/kroon-2019/kroon2019.py", line 85, in open_abf
[... 29 more lines not kept]
```

**Agent**

The data proxy returned a transient 500 (the same file read fine earlier). Adding a retry with backoff to `read_bytes`.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/kroon-2019/kroon2019.py",
 "old_string": "def read_bytes(name):\n    with fsspec.open(f\"{BASE}/{name}\", \"rb\") as f:\n        return f.read()",
 "new_string": "def read_bytes(name, tries=5):\n    \"\"\"One file of the dataset, into memory. The data proxy sometimes answers 500; such a\n    failure is retried, and raised after `tries` attempts.\"\"\"\n    for attempt in range(tries):\n        try:\n            with fsspec.open(f\"{BASE}/{name}\", \"rb\") as f:\n                return f.read()\n        except (FileNotFoundError, OSError):\n            if attempt == tries - 1:\n                raise\n            time.sleep(2 * (attempt + 1))"
}
```

```
The file entries/kroon-2019/kroon2019.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/kroon-2019/kroon2019.py",
 "old_string": "import os\nimport zipfile",
 "new_string": "import os\nimport time\nimport zipfile"
}
```

```
The file entries/kroon-2019/kroon2019.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cd entries/kroon-2019; time python - <<'EOF'
import kroon2019 as k, pandas as pd, numpy as np
pd.set_option("display.width",250)
files=k.list_files(); abfs=files[files.name.str.endswith('.abf')].name.tolist()
rows=[]
for n in abfs:
    a=k.open_abf(n); f=k.cell_features(a); p=k.step_protocol(a)
    f.update(file=n, dac=p['dac'], start=p['start_s'])
    if a.channelCount>1:
        I=k.sweeps(a,1); r=a.dataRate; i0=int(round(p['start_s']*r)); i1=i0+int(round(p['duration_s']*r))
        amps=p['first_pA']+p['increment_pA']*np.arange(a.sweepCount)
        meas=np.median(I[:,i0+50:i1-50],axis=1)-np.median(I[:,:i0-50],axis=1)
        on=[np.argmax(np.abs(np.diff(I[s]))>abs(amps[s])/2) for s in range(len(I)) if abs(amps[s])>20]
        f.update(cmd_err=float(np.max(np.abs(meas-amps))), onset_ms=float(np.median(on)/r*1000-p['start_s']*1000))
    rows.append(f)
print(pd.DataFrame(rows).round(2).to_string())
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "entries/kroon-2019/kroon2019.py", line 63, in list_files
    r.raise_for_status()
    ~~~~~~~~~~~~~~~~~~^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/requests/models.py", line 1167, in raise_for_status
    raise HTTPError(http_error_msg, response=self)
requests.exceptions.HTTPError: 500 Server Error: Internal Server Error for url: https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705?limit=500

real	0m1.002s
user	0m0.779s
sys	0m0.098s
```

**Agent calls Bash**

```bash
for i in 1 2 3; do curl -s -o /dev/null -w "%{http_code}\n" "https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705?limit=500"; sleep 5; done; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/d36336ac-1613-410c-99f6-ac9691545705?limit=500" | head -c 300
```

Result: the fetched text is not kept.

**Agent**

The proxy is flaky (two 500s, then 200). I'll retry the listing as well.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/kroon-2019/kroon2019.py",
 "old_string": "    r = requests.get(BASE, params={\"limit\": 500}, timeout=60)\n    r.raise_for_status()\n    return",
 "new_string": "    for attempt in range(8):\n        r = requests.get(BASE, params={\"limit\": 500}, timeout=60)\n        if r.ok or attempt == 7:\n            break\n        time.sleep(3 * (attempt + 1))\n    r.raise_for_status()\n    return"
}
```

```
The file entries/kroon-2019/kroon2019.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/kroon-2019; sed -i 's/def read_bytes(name, tries=5):/def read_bytes(name, tries=8):/; s/            time.sleep(2 \* (attempt + 1))/            time.sleep(3 * (attempt + 1))/' kroon2019.py; cd $TMPDIR; . v/bin/activate; cd -; time python - <<'EOF'
import kroon2019 as k, pandas as pd, numpy as np
pd.set_option("display.width",250)
files=k.list_files(); abfs=files[files.name.str.endswith('.abf')].name.tolist()
rows=[]
for n in abfs:
    a=k.open_abf(n); f=k.cell_features(a); p=k.step_protocol(a)
    f.update(file=n, dac=p['dac'], start=p['start_s'])
    if a.channelCount>1:
        I=k.sweeps(a,1); r=a.dataRate; i0=int(round(p['start_s']*r)); i1=i0+int(round(p['duration_s']*r))
        amps=p['first_pA']+p['increment_pA']*np.arange(a.sweepCount)
        meas=np.median(I[:,i0+50:i1-50],axis=1)-np.median(I[:,:i0-50],axis=1)
        on=[np.argmax(np.abs(np.diff(I[s]))>abs(amps[s])/2) for s in range(len(I)) if abs(amps[s])>20]
        f.update(cmd_err=float(np.max(np.abs(meas-amps))), onset_ms=float(np.median(on)/r*1000-p['start_s']*1000))
    rows.append(f)
print(pd.DataFrame(rows).round(2).to_string())
EOF
```

```
entries/kroon-2019
    sweeps  step_s  amp_min_pA  amp_max_pA  baseline_mV  rheobase_pA  max_rate_Hz  half_width_ms  rebound_sweeps  neg_sweeps                           file  dac  start  cmd_err  onset_ms
0       20     0.8       -20.0        75.0   -63.240002         35.0        25.00           0.60               0           4   L1/2015_06_24_s3_c1_0001.abf    1   0.36      NaN       NaN
1       20     0.8       -50.0       140.0   -63.680000         50.0        21.25           0.50               0           5    L1/2015_07_08_s2c1_0002.abf    1   0.36      NaN       NaN
2       20     0.8       -50.0       140.0   -59.439999         10.0        35.00           0.55               0           5    L1/2015_07_15_s2c1_0002.abf    1   0.36      NaN       NaN
3       20     0.8       -50.0       140.0   -74.970001         20.0        48.75           0.75               0           5    L1/2015_11_04_s1c1_0001.abf    1   0.36      NaN       NaN
4       20     0.8       -50.0       140.0   -75.540001         30.0        18.75           0.70               1           5    L1/2015_11_04_s2c1_0001.abf    1   0.36      NaN       NaN
5       20     0.8       -50.0       140.0   -79.250000         10.0        78.75           0.65               0           5    L1/2015_11_04_s3c1_0001.abf    1   0.36      NaN       NaN
6       20     0.8       -50.0       140.0   -71.220001          0.0        60.00           0.50               0           5    L1/2015_12_02_s1c1_0001.abf    1   0.36      NaN       NaN
7       20     0.8       -50.0       140.0   -75.910004         40.0         7.50           0.60               0           5    L1/2015_12_02_s2c1_0001.abf    1   0.36      NaN       NaN
8       20     0.8       -50.0       140.0   -64.790001         10.0        45.00           0.85               1           5    L1/2015_12_02_s3c1_0001.abf    1   0.36      NaN       NaN
9       20     0.8       -50.0       140.0   -74.400002         10.0        33.75           0.55               
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cd entries/kroon-2019; /usr/bin/time -f "%e s %M KB" python - <<'EOF'
import kroon2019 as k, pandas as pd, numpy as np, pickle, os
z=k.allen_zip(); df=k.allen_expression(z)
print(df.attrs, (df.genes_detected_check==df.genes_detected_cpm_criterion).mean(), (df.genes_detected_check-df.genes_detected_cpm_criterion).describe())
df.drop(columns=[c for c in df.columns if c.startswith('percent') or c.startswith('facs') or c.startswith('seq') or c.startswith('library_prep') or c.startswith('rna')]).to_pickle(os.environ['TMPDIR']+'/allen.pkl')
EOF
```

```
{'entrez_ids_match': True} 1.0 count    15928.0
mean         0.0
std          0.0
min          0.0
25%          0.0
50%          0.0
75%          0.0
max          0.0
dtype: float64
161.35 s 702864 KB
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cd entries/kroon-2019; python - <<'EOF'
import kroon2019 as k, pandas as pd, numpy as np, os
pd.set_option("display.width",250)
df=pd.read_pickle(os.environ['TMPDIR']+'/allen.pkl')
print(df['class'].value_counts())
cl=df[df['class']!='no class']
print(cl.groupby(['marker']).size())
def S(sel,name): r=k.group_summary(cl[sel]); r['group']=name; return r
L=cl.layer
rows=[]
for lay,ls in [('L2-3',['L2','L3']),('L1-3',['L1','L2','L3']),('all',['L1','L2','L3','L4','L5','L6']),('L1',['L1'])]:
    m=L.isin(ls)
    rows.append(S(m&(cl.marker=='SST'),'SST '+lay))
    rows.append(S(m&(cl.marker=='PVALB'),'PVALB '+lay))
    rows.append(S(m&cl.marker.isin(['LAMP5','PAX6']),'PAX6/LAMP5 '+lay))
    rows.append(S(m&(cl['class']=='GABAergic'),'all inh '+lay))
    rows.append(S(m&(cl['class']=='Glutamatergic'),'exc '+lay))
print(pd.DataFrame(rows).set_index('group').round(3).to_string())
print(cl[cl.layer=='L1'].groupby('cluster').size())
EOF
```

```
class
Glutamatergic    10525
GABAergic         4164
Non-neuronal       914
no class           325
Name: count, dtype: int64
marker
GAD1      134
LAMP5     633
PAX6      135
PVALB     702
SST      1558
VIP      1002
dtype: int64
                     n  GRM1_median_cpm  GRM1_frac_gt0  GRM5_median_cpm  GRM5_frac_gt0
group                                                                                 
SST L2-3           501            1.917          0.762          836.629          0.998
PVALB L2-3         289            0.449          0.526         1298.127          1.000
PAX6/LAMP5 L2-3    301            0.480          0.591         1392.443          1.000
all inh L2-3      1773            0.595          0.663          664.853          0.943
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cd entries/kroon-2019; python - <<'EOF'
import kroon2019 as k, pandas as pd, numpy as np
from scipy import stats, signal
files=k.list_files(); abfs=files[files.name.str.endswith('.abf')].name.tolist()
rows=[]
for n in abfs:
    a=k.open_abf(n); v=k.sweeps(a,0); r=a.dataRate; p=k.step_protocol(a)
    i0=int(p['start_s']*r); i1=i0+int(p['duration_s']*r)
    segs=[]
    amps=p['first_pA']+p['increment_pA']*np.arange(a.sweepCount)
    for s in range(len(v)):
        seg=v[s,int(0.005*r):i0-int(0.005*r)]
        if seg.max()>-30: continue
        # detrend with 20 ms median filter
        w=int(0.02*r)|1
        hp=seg-signal.medfilt(seg,w)
        segs.append(hp)
    hp=np.concatenate(segs)
    # event counts: peaks > 0.4 mV above / below
    up=len(signal.find_peaks(hp,height=0.4,distance=int(0.005*r))[0]); dn=len(signal.find_peaks(-hp,height=0.4,distance=int(0.005*r))[0])
    rows.append(dict(file=n,sec=len(hp)/r,skew=stats.skew(hp),up=up,down=dn, sd=hp.std()))
print(pd.DataFrame(rows).round(3).to_string())
EOF
```

```
file    sec   skew  up  down     sd
0    L1/2015_06_24_s3_c1_0001.abf  7.050 -0.918  24    24  0.169
1     L1/2015_07_08_s2c1_0002.abf  7.050 -0.678   6    10  0.109
2     L1/2015_07_15_s2c1_0002.abf  7.050 -0.526  50    57  0.154
3     L1/2015_11_04_s1c1_0001.abf  5.992  0.682  29    31  0.141
4     L1/2015_11_04_s2c1_0001.abf  6.345 -0.951  16    11  0.107
5     L1/2015_11_04_s3c1_0001.abf  7.050 -3.206  15    24  0.126
6     L1/2015_12_02_s1c1_0001.abf  7.050  1.418   5     1  0.087
7     L1/2015_12_02_s2c1_0001.abf  7.050  1.078   4     6  0.082
8     L1/2015_12_02_s3c1_0001.abf  6.698 -0.323  11    20  0.126
9     L1/2015_12_02_s4c1_0001.abf  7.050 -3.974  11     8  0.118
10    L1/2015_12_23_s1c2_0001.abf  7.050  0.276  13     7  0.103
11    L1/2017_01_25_s5c1_0000.abf  4.425 -0.162   0     3  0.089
12    L1/2017_01_25_s6c1_0000.abf  4.646 -0.081   0     4  0.134
13    L1/2017_01_25_s6c2_0000.abf  4.425 -0.039   1     1  0.079
14    L1/2017_01_25_s7c1_0000.abf  4.867 -0.083   0     2  0.099
15  L2-3/2016_03_23_s3c2_0000.abf  6.425 -0.260   0     0  0.054
16  L2-3/2016_04_13_s3c2_0004.abf  6.104 -0.292   4     1  0.045
17  L2-3/2016_07_06_s2c1_0000.abf  5.782 -0.085   0     1  0.059
18  L2-3/2016_08_31_s2c1_0001.abf  6.425 -0.165   0     0  0.043
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Wed Dec 16 17:07:07 UTC 2026
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen; cat > $TMPDIR/gen/make_nb.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip())
    if tags: c.metadata["tags"] = tags
    cells.append(c)

md(r"""
# Kroon et al. (2019) on EBRAINS dataset H38T-5C2

**Paper.** Kroon T, Dawitz J, Kramvis I, Anink J, Obermayer J, Verhoog MB, Wilbers R, Goriounova NA,
Idema S, Baayen JC, Aronica E, Mansvelder HD, Meredith RM (2019). Group I mGluR-mediated activation
of Martinotti cells inhibits local cortical circuitry in human cortex. *Frontiers in Cellular
Neuroscience* 13, 315. [doi:10.3389/fncel.2019.00315](https://doi.org/10.3389/fncel.2019.00315).
The claims file (`claims/kroon-2019.yaml`) was written from the version of record, as open access
JATS from Europe PMC (PMC6637283): main text, Table 1, figure legends and Methods. The paper has no
supplement and links no code.

**Dataset.** "Physiological data recording of interneurons from human temporal neocortex",
EBRAINS, [doi:10.25493/H38T-5C2](https://doi.org/10.25493/H38T-5C2), version v1 (Knowledge Graph id
d36336ac-1613-410c-99f6-ac9691545705), read anonymously through the EBRAINS data proxy. The paper
cites no dataset version (its Data Availability statement says the raw data are available from the
authors on request). v1 is the only published version, so it is pinned.

**What the dataset holds.** One current-clamp step recording per cell, for 15 layer 1 and 14 layer
2/3 interneurons, an overview spreadsheet and a data descriptor. The paper's findings rest on
recordings during a 5-min DHPG application (voltage-clamp sIPSCs, sEPSCs and evoked EPSCs, and
current-clamp recordings of Martinotti, fast-spiking, layer 1 and pyramidal cells), on
immunohistochemistry, and on the Allen Institute's human single-nucleus RNA-seq data. None of the
DHPG recordings, pyramidal neuron recordings or immunohistochemistry is in the dataset.

**Outside data.** The four GRM1 and GRM5 expression claims are `data: elsewhere`: they use the Allen
Institute human middle temporal gyrus (MTG) single-nucleus RNA-seq release of 2018-06-14 (Hodge et
al., 2018, the source the Methods cite), streamed from the Allen Institute and checked against its
sha256.

| Claim | Tested here |
|---|---|
| fig2h-grm-in-sst, fig3g-grm-in-l1, fig4d-grm-in-pv, fig5c-grm-in-pyr | Tested on the Allen MTG release (outside data) |
| fig1d, fig1e, fig1f, fig1g (pyramidal sIPSCs under DHPG) | Blocked, data missing |
| results-pyr-tau-unchanged | Blocked, data missing |
| fig2b, fig2c, fig2f (Martinotti cells under DHPG, the connected pair) | Blocked, data missing |
| fig2g-mglur1a-in-sst (immunohistochemistry) | Blocked, data missing |
| fig3c, fig3d, fig3e, fig3f (layer 1 interneurons under DHPG) | Blocked, data missing |
| fig4c, fig4f, fig4g, results-fs-no-correlation (fast-spiking cells under DHPG) | Blocked, data missing |
| fig5b, results-sepsc-subset-increase, fig5f, fig5g, fig5j (pyramidal firing, sEPSCs, eEPSCs) | Blocked, data missing |
| discussion-mc-mediate-inhibition | Blocked, data missing (depends on blocked claims) |
""")

code(r"""
import re
import time

import numpy as np
import pandas as pd

import kroon2019 as k

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

started = time.time()
listing = k.list_files()
overview = k.overview()
abf_names = listing[listing.name.str.endswith(".abf")].name.tolist()
cells = []
for name in abf_names:
    abf = k.open_abf(name)
    p = k.step_protocol(abf)
    row = {"file": name, "folder": name.split("/")[0], "protocol": abf.protocol, "abf_version": abf.abfVersionString,
           "rate_Hz": abf.dataRate, "sweeps": abf.sweepCount, "sweep_s": abf.sweepLengthSec,
           "recorded_s": abf.sweepCount * abf.sweepLengthSec, "channels": "/".join(abf.adcNames),
           "units": "/".join(abf.adcUnits), "abf_datetime": abf.abfDateTime, "sha256": abf.sha256,
           "step_start_s": p["start_s"], **k.cell_features(abf)}
    v = k.sweeps(abf, 0)
    row["vm_min"], row["vm_max"] = v.min(), v.max()
    row["first_sweep"] = v[0]
    if abf.channelCount > 1:
        cur = k.sweeps(abf, 1)
        r = abf.dataRate
        i0 = int(round(p["start_s"] * r))
        i1 = i0 + int(round(p["duration_s"] * r))
        amps = p["first_pA"] + p["increment_pA"] * np.arange(abf.sweepCount)
        measured = np.median(cur[:, i0 + 50:i1 - 50], axis=1) - np.median(cur[:, :i0 - 50], axis=1)
        onset = [np.argmax(np.abs(np.diff(cur[s])) > abs(amps[s]) / 2) - i0 for s in range(len(cur)) if abs(amps[s]) > 20]
        row["cmd_max_abs_error_pA"] = float(np.max(np.abs(measured - amps)))
        row["cmd_onset_offset_samples"] = float(np.median(onset))
        row["recorded_baseline_pA"] = float(np.median(cur[:, :i0 - 50]))
    cells.append(row)
cells = pd.DataFrame(cells)
print(f"Dataset {k.DATASET} version {k.DATASET_VERSION}: {len(listing)} objects, {len(abf_names)} ABF files, "
      f"read in {time.time() - started:.0f} s")
""")

md("## Data check\n\nEach check of the metadata against the values is stated under its output.")

code(r"""
print("Objects listed by the data proxy:")
print(listing.to_string(index=False))
print("\nABF files per folder:", cells.folder.value_counts().to_dict())
ov = overview.rename(columns=lambda c: c.strip())
print("\nOverview spreadsheet:", len(ov), "rows; columns:", list(ov.columns))
print(ov.to_string(index=False))
print("\nRows per cortical layer:", ov["Cortical layer"].astype(str).value_counts().to_dict())
print("Patients:", ov.patient.nunique(), "; by sex:", ov.drop_duplicates("patient").gender.value_counts().to_dict(),
      "; ages", ov.age.min(), "to", ov.age.max())
print("Intracellular solution values:", ov["Intracellular solution"].value_counts().to_dict())
print("Drugs in bath values:", ov["Drugs in bath"].value_counts().to_dict())
""", ["sanity"])

md(r"""
The data descriptor says the tissue came from 16 patients, 10 women and 6 men, and the overview
lists 16 patients, 10 female and 6 male. The overview's 29 rows give layer 1 for 15 cells and layer
2/3 for 14, as the folders hold. The paper reports 15 recorded layer 1 interneurons (Figure 3 legend,
"Morphology was recovered post hoc for 11 out of 15 recorded cells") and 7 Martinotti and 7
fast-spiking cells in layer 2/3 (Figures 2 and 4), which is consistent with these counts but does not
show that they are the same cells.
""")

code(r"""
show = cells[["file", "protocol", "abf_version", "rate_Hz", "sweeps", "sweep_s", "recorded_s", "channels", "units",
              "step_s", "amp_min_pA", "amp_max_pA", "baseline_mV", "vm_min", "vm_max"]]
print(show.round(2).to_string(index=False))
print("\nSampling rates (Hz):", cells.rate_Hz.value_counts().to_dict())
print("Recorded time per file: %.1f to %.1f s" % (cells.recorded_s.min(), cells.recorded_s.max()))
print("Recorded channel units:", cells.units.value_counts().to_dict())
print("Membrane potential over all files: %.1f to %.1f mV; baseline before the step %.1f to %.1f mV"
      % (cells.vm_min.min(), cells.vm_max.max(), cells.baseline_mV.min(), cells.baseline_mV.max()))
""", ["sanity"])

md(r"""
Every file is a current-clamp step protocol: the first input is a membrane potential in mV (values
-123 to +55 mV, resting near -60 to -80 mV, as expected for mV), and the step currents come from the
epoch table of the second analog output. Sampling rates are 10, 20 or 50 kHz. Each file holds 12 to
30 sweeps of 2 or 4 s.
""")

code(r"""
# The clock and scale of the step command: in the files that also record the command current
# (input 2, pA), compare it with the epoch table.
two = cells[cells.channels.str.contains("IN 2")]
print(two[["file", "cmd_max_abs_error_pA", "cmd_onset_offset_samples", "recorded_baseline_pA"]].round(2).to_string(index=False))
""", ["sanity"])

md(r"""
In the 7 files that record the command current, the recorded step matches the epoch table's amplitude
to within 0.3 to 5.2 pA at every sweep, and it starts at the epoch's first sample (median offset 0
samples). The step times and amplitudes read from the protocol are therefore those applied. For the
other 22 files the protocol is the only record of the steps, which is consistent with the voltage
responses (the step onsets are visible in every sweep) but not shown independently.
""")

code(r"""
# Recordings deposited twice: identical files, or identical first sweeps among files of the same shape.
print("Distinct file contents (sha256):", cells.sha256.nunique(), "of", len(cells))
pairs = []
for i in range(len(cells)):
    for j in range(i + 1, len(cells)):
        a, b = cells.first_sweep[i], cells.first_sweep[j]
        if len(a) == len(b):
            pairs.append((cells.file[i], cells.file[j], np.corrcoef(a, b)[0, 1], np.max(np.abs(a - b))))
pairs = pd.DataFrame(pairs, columns=["a", "b", "r", "max_abs_diff_mV"]).sort_values("r", ascending=False)
print("Pairs of first sweeps with the same length:", len(pairs))
print(pairs.head(5).round(3).to_string(index=False))

# Dates: the file name, the overview's date of slicing and the ABF's own start time.
ov_dates = dict(zip(ov["File name"].str.strip(), pd.to_datetime(ov["Date of slicing"]).dt.date))
dates = pd.DataFrame({"file": cells.file,
                      "name_date": pd.to_datetime(cells.file.str.extract(r"(\d{4}_\d{2}_\d{2})")[0], format="%Y_%m_%d").dt.date,
                      "abf_start": cells.abf_datetime})
dates["overview_date"] = dates.file.str.split("/").str[1].map(ov_dates)
dates["abf_minus_name_h"] = [(pd.Timestamp(a) - pd.Timestamp(n)).total_seconds() / 3600 for a, n in zip(dates.abf_start, dates.name_date)]
print("\nFile-name date equals overview date (where the overview names the file):",
      bool((dates.dropna().name_date == dates.dropna().overview_date).all()))
print("ABF start time, hours after midnight of the file-name date: %.1f to %.1f" % (dates.abf_minus_name_h.min(), dates.abf_minus_name_h.max()))
""", ["sanity"])

md(r"""
All 29 files differ, and no two first sweeps of the same length are close (the highest correlation is
printed above), so no recording is deposited twice. The file names carry the date of slicing given in
the overview. The ABF start times fall on that day or in the early hours of the next one (up to the
hours printed), consistent with recordings late on the day of slicing.
""")

code(r"""
# A description of the cells, with standard choices (spikes as crossings of 0 mV; half-width of the first
# spike at rheobase; rebound spikes in the 300 ms after a hyperpolarizing step). No claim rests on it.
feat = cells[["file", "folder", "rheobase_pA", "max_rate_Hz", "half_width_ms", "rebound_sweeps", "neg_sweeps"]].copy()
print(feat.round(2).to_string(index=False))
l23 = feat[feat.folder == "L2-3"]
narrow = (l23.half_width_ms < 0.45) & (l23.max_rate_Hz > 100)
print("\nL2/3 cells with narrow spikes (< 0.45 ms) and a maximum rate above 100 Hz:", int(narrow.sum()), "of", len(l23))
print("Other L2/3 cells:", int((~narrow).sum()), "; of these with a rebound spike after a hyperpolarizing step:",
      int((l23[~narrow].rebound_sweeps > 0).sum()))
for hw in (0.4, 0.5):
    print(f"  with a half-width cut of {hw} ms and 100 Hz:", int(((l23.half_width_ms < hw) & (l23.max_rate_Hz > 100)).sum()))
print("L1 cells: half-width %.2f to %.2f ms, maximum rate %.1f to %.1f Hz"
      % (feat[feat.folder == "L1"].half_width_ms.min(), feat[feat.folder == "L1"].half_width_ms.max(),
         feat[feat.folder == "L1"].max_rate_Hz.min(), feat[feat.folder == "L1"].max_rate_Hz.max()))
""", ["sanity"])

md(r"""
The layer 2/3 folder holds both narrow-spiking, fast-firing cells and broader-spiking cells, most of
the latter with rebound spikes after hyperpolarizing steps; the split printed above is close to the
paper's 7 fast-spiking and 7 Martinotti cells but depends on the cut. The paper identifies Martinotti
cells also by morphology in DIC and post hoc reconstruction, which the dataset does not hold. This
describes the cells; it does not test a claim.
""")

md(r"""
### The dataset holds none of the paper's DHPG experiments

Every claim about DHPG needs recordings of several minutes before, during and after the 5-min DHPG
application (Methods), and the sIPSC, sEPSC and eEPSC claims need voltage-clamp recordings. The cell
below prints what the files hold.
""")

code(r"""
print("Longest file: %.0f s of recording; protocols:" % cells.recorded_s.max(), sorted(cells.protocol.unique()))
print("Files with a current (voltage-clamp) primary channel:", int((cells.units.str.split("/").str[0] != "mV").sum()))
print("Files whose name or protocol mentions DHPG:", int(cells.file.str.contains("DHPG", case=False).sum()
      + cells.protocol.str.contains("DHPG", case=False).sum()))
print("Overview columns:", list(ov.columns))
""", ["finding-no-dhpg"])

md(r"""
The longest file holds 60 s of step responses, every primary channel is a membrane potential, and
neither the files nor the overview mention DHPG. The DHPG time courses, the pyramidal neuron
recordings, the connected pair and the immunohistochemistry of the paper are not in the dataset.
""")

code(r"""
listed = set(listing.name.str.split("/").str[-1])
named = set(ov["File name"].str.strip())
print("Named in the overview but not in the dataset:", sorted(named - listed))
print("In the dataset but not named in the overview:", sorted(n for n in listed - named if n.endswith(".abf")))
row = ov[ov["File name"].str.strip() == "2016_10_05_s6c1_0000.abf"][["File name", "Ihold (pA)", "Note"]]
print(row.to_string(index=False))
hold = cells[cells.channels.str.contains("IN 2")][["file", "recorded_baseline_pA"]].copy()
hold["overview_Ihold_pA"] = hold.file.str.split("/").str[1].map(dict(zip(ov["File name"].str.strip(), ov["Ihold (pA)"])))
print(hold.round(1).to_string(index=False))
""", ["finding-overview-filename"])

md(r"""
One overview row names `2016_10_05_s6c1_0000.abf`, which is not in the dataset; the deposited file of
that cell is `2016_10_05_s6c1_0003.abf`. Where the command current is recorded, the baseline command
current matches the overview's holding current (within about 3 pA) except for this cell, where the
overview gives -60 pA and the deposited file holds about -3 pA. The row likely describes another
recording of the cell than the one deposited.
""")

code(r"""
# Patients in the overview against Table 1 of the paper ("Patient data for all subjects used in this
# study"), as age and sex, in the order of Table 1 (patients 1 to 40).
TABLE1 = ("31F 25M 44F 47F 38M 43M 29F 43M 31F 25M 56F 35M 49M 63F 48F 40F 33F 52M 61M 51F "
          "21F 57M 39M 17F 22M 47M 41M 31F 60M 24M 25F 24F 38F 47F 40M 50F 51M 32M 38F 44M")
table1 = pd.DataFrame([{"table1_patient": i + 1, "age": int(s[:-1]), "sex": s[-1]} for i, s in enumerate(TABLE1.split())])
pts = ov.drop_duplicates("patient")[["patient", "gender", "age"]].copy()
pts["sex"] = pts.gender.str[0]
def matches(r, tol):
    m = table1[(table1.sex == r.sex) & ((table1.age - r.age).abs() <= tol)]
    return ",".join(map(str, m.table1_patient)) or "-"
pts["exact"] = [matches(r, 0) for r in pts.itertuples()]
pts["within_1_year"] = [matches(r, 1) for r in pts.itertuples()]
print(pts.to_string(index=False))
print("\nPatients with an exact age and sex match in Table 1:", int((pts.exact != "-").sum()), "of", len(pts))
print("Within one year:", int((pts.within_1_year != "-").sum()), "of", len(pts))
""", ["finding-donors-table1"])

md(r"""
Of the 16 patients of the overview, 9 have a patient of the same sex and age in Table 1, 14 one
within a year, and two (a 53-year-old and a 19-year-old woman) none. The 22-year-old man (H0094)
matches only Table 1's patient 25, whose tissue is occipital, while the dataset says all tissue came
from the middle temporal gyrus. Either the ages are counted differently, or some cells come from
patients outside the paper.
""")

code(r"""
desc = k.descriptor_text()
authors = desc[desc.index("AUTHORS"):desc.index("AFFILIATIONS")]
contrib = desc[desc.index("Author contributions"):desc.index("REFERENCES")]
print(" ".join(authors.split()))
print()
print(" ".join(contrib.split()))
print("\nSolutions named in the descriptor's Methods:",
      re.findall(r"intracellular solution containing \(in mM\) ([^,]+, [^,]+)", " ".join(desc.split())))
""", ["finding-descriptor"])

md(r"""
The descriptor's author contributions name people by initials (T.S.H., A.K., H.C.B., G.T-S., J.J.C.)
who are not among its authors, and give the study's conceptualization to J.O., T.S.H. and H.D.M.;
the paper's contributions name T.K., R.M., J.D., I.K. and H.M. as designing the study. The section
appears to come from another dataset's descriptor. The descriptor's Methods, like the overview, name
one high-chloride intracellular solution (70 K-gluconate, 70 KCl) for all cells, in CNQX and D-APV.
The paper used that solution for sIPSC recordings of pyramidal neurons and layer 1 interneurons, and
a 148 mM K-gluconate solution for its current-clamp recordings (Methods, Electrophysiology), which
include its Martinotti and fast-spiking cells. The step recordings cannot tell the two solutions apart.
""")

md(r"""
### The Allen Institute human MTG release

The Methods: "GRM1 and GRM5 expression levels were quantified using publicly available Allen
Institute for Brain Science (AIBS) database on human single-cell transcriptomics ... human temporal
cortical tissue, postmortem or surgically resected, sectioned and dissected per layer (Hodge et al.,
2018)". The release Hodge et al. (2018) describe is the human MTG release of 2018-06-14. Its exon and
intron count matrices are streamed row by row; only the library sizes and the two genes are kept.
""")

code(r"""
t0 = time.time()
z = k.allen_zip()
print("Allen release:", k.ALLEN_FILE, "sha256", k.ALLEN_SHA256, "(checked)")
print("Members:", [(i.filename, i.file_size) for i in z.infolist()])
allen = k.allen_expression(z)
del z
print(f"Streamed in {time.time() - t0:.0f} s")
print("Nuclei:", len(allen), "; by class:", allen["class"].value_counts().to_dict())
print("Nuclei by dissected layer:", allen.layer.value_counts().sort_index().to_dict())
print("Matrix row ids of GRM1 and GRM5 equal their Entrez ids in the gene table:", allen.attrs["entrez_ids_match"])
same = (allen.genes_detected_check == allen.genes_detected_cpm_criterion)
print("Genes with exon plus intron reads equal the release's genes_detected_cpm_criterion in", int(same.sum()), "of", len(allen), "nuclei")
print("Library size (exon plus intron reads): %.0f to %.0f, median %.0f" % (allen.library_size.min(), allen.library_size.max(), allen.library_size.median()))
for g in ("GRM1", "GRM5"):
    print(f"{g} CPM: 0 to {allen[g + '_cpm'].max():.0f}")
clustered = allen[allen["class"] != "no class"].copy()
print("\nInhibitory nuclei by marker in the cluster name:", clustered[clustered["class"] == "GABAergic"].marker.value_counts().to_dict())
""", ["sanity"])

md(r"""
For every nucleus, the number of genes with exon plus intron reads computed here equals the release's
own `genes_detected_cpm_criterion`, so the matrices were read whole and in order, and the CPM used
below (exon plus intron counts per million) is the release's. The 15,928 nuclei and six layers match
the release's readme. The 325 nuclei of "no class" are left out.
""")

code(r"""
LAYERS = {"L2-3": ["L2", "L3"], "L1-3": ["L1", "L2", "L3"], "all": ["L1", "L2", "L3", "L4", "L5", "L6"], "L1": ["L1"]}
def group(kind, layers):
    m = clustered.layer.isin(LAYERS[layers])
    if kind == "SST":
        m &= clustered.marker == "SST"
    elif kind == "PVALB":
        m &= clustered.marker == "PVALB"
    elif kind == "PAX6/LAMP5":
        m &= clustered.marker.isin(["PAX6", "LAMP5"])
    elif kind == "inhibitory":
        m &= clustered["class"] == "GABAergic"
    elif kind == "excitatory":
        m &= clustered["class"] == "Glutamatergic"
    return clustered[m]
def summary(kind, layers):
    return {"group": f"{kind} {layers}", **k.group_summary(group(kind, layers))}
table = pd.DataFrame([summary(kd, ly) for ly in LAYERS for kd in ("SST", "PVALB", "PAX6/LAMP5", "inhibitory", "excitatory")]).set_index("group")
print(table.round(3).to_string())
""", ["sanity"])

md(r"""
## fig2h-grm-in-sst

> Human SST+ interneurons strongly express both GRM1 and GRM5 in the Allen Institute single-nucleus
> RNA-seq data.

Criterion: nuclei of the SST cluster from layers 2 and 3, or layers 1 to 3. Reproduced when the
median CPM of each gene in SST nuclei is (a) above zero and (b) above that of PVALB nuclei and of
layer 1 (PAX6/LAMP5) nuclei; partially reproduced when both meet (a) only. The PVALB comparison is
made in the same layers as the SST nuclei; the layer 1 group is the PAX6/LAMP5 nuclei dissected from
layer 1 (with all layer 1 inhibitory nuclei as a variant).
""")

code(r"""
rows = []
for ly in ("L2-3", "L1-3"):
    sst, pv = table.loc[f"SST {ly}"], table.loc[f"PVALB {ly}"]
    for l1_name in ("PAX6/LAMP5 L1", "inhibitory L1"):
        l1 = table.loc[l1_name]
        for g in ("GRM1", "GRM5"):
            c = g + "_median_cpm"
            rows.append({"SST layers": ly, "L1 group": l1_name, "gene": g, "n_SST": int(sst.n), "SST median": sst[c],
                         "PVALB median": pv[c], "L1 median": l1[c], "(a) above 0": sst[c] > 0,
                         "(b) above PVALB and L1": (sst[c] > pv[c]) and (sst[c] > l1[c])})
res = pd.DataFrame(rows)
print(res.round(3).to_string(index=False))
for (ly, l1n), d in res.groupby(["SST layers", "L1 group"], sort=False):
    a, b = d["(a) above 0"].all(), d["(b) above PVALB and L1"].all()
    print(f"SST {ly}, L1 group {l1n}: (a) both genes {a}; (b) both genes {b} ->",
          "reproduced" if a and b else "partially reproduced" if a else "not reproduced")
print("\nFraction of SST nuclei with CPM above zero:", {ly: table.loc[f'SST {ly}', ['GRM1_frac_gt0', 'GRM5_frac_gt0']].round(3).to_dict() for ly in ("L2-3", "L1-3")})
print("Variant, SST nuclei of all layers: GRM1 median %.1f, GRM5 median %.1f CPM" % tuple(table.loc["SST all", ["GRM1_median_cpm", "GRM5_median_cpm"]]))
print("Median GRM1 CPM of excitatory L2-3 nuclei, for scale: %.1f" % table.loc["excitatory L2-3", "GRM1_median_cpm"])
""", ["claim:fig2h-grm-in-sst"])

md(r"""
**Result: partially reproduced.** In SST nuclei of layers 2 and 3 (501 nuclei) the median CPM is 1.9 for GRM1
and 837 for GRM5, both above zero (a). GRM1 is higher in SST than in PVALB (0.45) and layer 1 PAX6/LAMP5
nuclei (0.97), but GRM5 is lower in SST than in PVALB (1298) and layer 1 PAX6/LAMP5 nuclei (990), so (b)
fails for GRM5. Layers 1 to 3 and the all-inhibitory layer 1 group give the same outcome. A GRM1 median of
1.9 CPM is far below that of excitatory layer 2/3 nuclei (325 CPM); SST nuclei of all layers have a
GRM1 median of 125 CPM, from deeper SST types.
""")

md(r"""
## fig3g-grm-in-l1

> Human L1 interneurons express GRM5 but rarely GRM1 in the Allen Institute data.

Criterion: interneuron nuclei dissected from layer 1, read as all layer 1 inhibitory nuclei or the
PAX6/LAMP5 clusters of layer 1. Reproduced when the fraction of nuclei with GRM5 CPM above zero exceeds
one half and that for GRM1 is below one half, under one reading.
""")

code(r"""
rows = []
for name in ("inhibitory L1", "PAX6/LAMP5 L1"):
    t = table.loc[name]
    rows.append({"reading": name, "n": int(t.n), "GRM5 frac > 0": t.GRM5_frac_gt0, "GRM1 frac > 0": t.GRM1_frac_gt0,
                 "GRM5 median": t.GRM5_median_cpm, "GRM1 median": t.GRM1_median_cpm,
                 "meets": (t.GRM5_frac_gt0 > 0.5) and (t.GRM1_frac_gt0 < 0.5)})
print(pd.DataFrame(rows).round(3).to_string(index=False))
# Variant, not the criterion: the fraction above other detection thresholds.
for name in ("inhibitory L1", "PAX6/LAMP5 L1"):
    d = group(*name.split(" "))
    print(name, {f"GRM1 CPM > {c}": round(float(np.mean(d.GRM1_cpm > c)), 3) for c in (1, 10, 100)},
          {f"GRM5 CPM > {c}": round(float(np.mean(d.GRM5_cpm > c)), 3) for c in (1, 10, 100)})
""", ["claim:fig3g-grm-in-l1"])

md(r"""
**Result: not reproduced.** GRM5 is detected in 94.8% of layer 1 inhibitory nuclei (727) and in all 148
layer 1 PAX6/LAMP5 nuclei, but GRM1 is also detected in 72.4% and 73.0% of them, not below one half. GRM1
levels are low (median 1.2 and 1.0 CPM against 724 and 990 for GRM5); with a detection threshold of 10
CPM, a variant the criterion does not use, the GRM1 fractions printed above fall below one half.
""")

md(r"""
## fig4d-grm-in-pv

> Human PV+ fast-spiking interneurons express GRM5 more than GRM1 in the Allen Institute data.

Criterion: nuclei of the PVALB cluster from layers 2 and 3, or from all layers. Reproduced when, under
one reading, the median CPM and the fraction of nuclei with CPM above zero are both higher for GRM5 than
for GRM1.
""")

code(r"""
rows = []
for ly in ("L2-3", "all"):
    t = table.loc[f"PVALB {ly}"]
    rows.append({"layers": ly, "n": int(t.n), "GRM1 median": t.GRM1_median_cpm, "GRM5 median": t.GRM5_median_cpm,
                 "GRM1 frac > 0": t.GRM1_frac_gt0, "GRM5 frac > 0": t.GRM5_frac_gt0,
                 "meets": (t.GRM5_median_cpm > t.GRM1_median_cpm) and (t.GRM5_frac_gt0 > t.GRM1_frac_gt0)})
print(pd.DataFrame(rows).round(3).to_string(index=False))
""", ["claim:fig4d-grm-in-pv"])

md(r"""
**Result: reproduced.** In PVALB nuclei of layers 2 and 3 (289) the GRM5 median is 1298 CPM against 0.45
for GRM1, and GRM5 is detected in 100% of nuclei against 52.6% for GRM1. All layers (702 nuclei) give the
same.
""")

md(r"""
## fig5c-grm-in-pyr

> Most human L2/3 pyramidal neurons express GRM1 and GRM5, and virtually all express GRM5, in the Allen
> Institute data.

Criterion: excitatory nuclei dissected from layers 2 and 3 (Figure 5C legend). Reproduced when the
fraction of nuclei with GRM1 CPM above zero is above one half and that of GRM5 is at least 0.9; partially
reproduced when only one gene meets its threshold.
""")

code(r"""
t = table.loc["excitatory L2-3"]
print("Excitatory L2-3 nuclei:", int(t.n))
print("GRM1: fraction > 0 %.3f (threshold above 0.5), median %.1f CPM" % (t.GRM1_frac_gt0, t.GRM1_median_cpm))
print("GRM5: fraction > 0 %.3f (threshold at least 0.9), median %.1f CPM" % (t.GRM5_frac_gt0, t.GRM5_median_cpm))
print("Meets:", bool(t.GRM1_frac_gt0 > 0.5), bool(t.GRM5_frac_gt0 >= 0.9))
d = group("excitatory", "L2-3")
print("By dissected layer:", {ly: (len(x), round(float(np.mean(x.GRM1_cpm > 0)), 3), round(float(np.mean(x.GRM5_cpm > 0)), 3)) for ly, x in d.groupby("layer")})
print("By donor:", {dn: (len(x), round(float(np.mean(x.GRM1_cpm > 0)), 3), round(float(np.mean(x.GRM5_cpm > 0)), 3)) for dn, x in d.groupby("donor")})
""", ["claim:fig5c-grm-in-pyr"])

md(r"""
**Result: reproduced.** Of 3423 excitatory nuclei from layers 2 and 3, 99.0% have GRM1 CPM above zero
(threshold one half) and 100% have GRM5 CPM above zero (threshold 0.9); the medians are 325 and 1124 CPM.
Each layer and each donor gives fractions above both thresholds (printed above).
""")

code(r"""
print(f"Notebook run time: {time.time() - started:.0f} s")
""")

md(r"""
## Summary

| Claim | Outcome |
|---|---|
| fig2h-grm-in-sst | Partially reproduced (Allen data) |
| fig3g-grm-in-l1 | Not reproduced (Allen data) |
| fig4d-grm-in-pv | Reproduced (Allen data) |
| fig5c-grm-in-pyr | Reproduced (Allen data) |
| The other 23 claims | Blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

**How the analysis differs from the paper's.** The four tested claims use the Allen MTG release of
2018-06-14, the release Hodge et al. (2018) describe; the paper gives no release. CPM is exon plus
intron counts per million, the release's own measure. Nuclei are grouped by the marker in the cluster
name and by dissected layer, under the layer readings each criterion names. The paper plots
distributions (violin plots) and states no thresholds; the thresholds are the claims file's.

**What was found about the dataset.** The dataset holds one current-clamp step recording for each of
15 layer 1 and 14 layer 2/3 interneurons, with an overview spreadsheet and a descriptor. It holds none
of the DHPG recordings, pyramidal neuron recordings or immunohistochemistry on which 23 of the paper's
27 claims rest; the paper says the raw data are available on request. One overview row names a file
that is not in the dataset, and its holding current does not match the deposited file. The overview's
patients match the paper's Table 1 only in part (9 of 16 exactly by age and sex). The descriptor's
author contributions appear to come from another dataset, and the descriptor and overview give a
high-chloride intracellular solution for every cell, which the paper used only for its sIPSC
recordings. The step recordings themselves are complete and consistent: no file is deposited twice,
units and the step command check out, and the counts of cells fit the paper's cell groups.
""")

nb["cells"] = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/kroon-2019/reproduce_kroon_2019.ipynb")
PYEOF
cd $TMPDIR; . v/bin/activate; uv pip install -q nbformat nbclient ipykernel; python gen/make_nb.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent**

Notebook drafted. Running it once in my development environment to catch errors before locking.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python -m ipykernel install --user --name kv >/dev/null 2>&1; cd entries/kroon-2019; /usr/bin/time -f "%e s %M KB" python - <<'EOF'
import nbformat, nbclient, os
nb=nbformat.read('reproduce_kroon_2019.ipynb',4)
c=nbclient.NotebookClient(nb,timeout=1800,kernel_name='kv',resources={'metadata':{'path':'.'}})
try:
    c.execute()
finally:
    nbformat.write(nb, os.environ['TMPDIR']+'/dev_exec.ipynb')
EOF
python - <<'EOF'
import nbformat, os
nb=nbformat.read(os.environ['TMPDIR']+'/dev_exec.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code':
        print('=== ', c.metadata.get('tags'))
        for o in c.outputs:
            t=o.get('text') or ''.join(o.get('traceback',[]))[-3000:] or str(o.get('data',{}).get('text/plain',''))
            print(t[:6000])
EOF
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
218.90 s 1032112 KB
===  None
Dataset EBRAINS:H38T-5C2 version v1: 34 objects, 29 ABF files, read in 53 s

===  ['sanity']
Objects listed by the data proxy:
                                                           name   bytes
EBRAINS-DataDescriptor_d36336ac-1613-410c-99f6-ac9691545705.pdf  726311
                                        HumanData_overview.xlsx   13071
                                                             L1       0
                                   L1/2015_06_24_s3_c1_0001.abf 3206144
                                    L1/2015_07_08_s2c1_0002.abf 3206144
                                    L1/2015_07_15_s2c1_0002.abf 3206144
                                    L1/2015_11_04_s1c1_0001.abf 3206144
                                    L1/2015_11_04_s2c1_0001.abf 3206144
                                    L1/2015_11_04_s3c1_0001.abf 3206144
                                    L1/2015_12_02_s1c1_0001.abf 3206144
                                    L1/2015_12_02_s2c1_0001.abf 3206144
                                    L1/2015_12_02_s3c1_0001.abf 3206144
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cd entries/kroon-2019; python - <<'EOF'
import kroon2019 as k, numpy as np
from scipy import signal
names=["L2-3/2016_03_23_s3c2_0000.abf","L2-3/2016_04_13_s3c2_0004.abf","L2-3/2016_08_31_s2c1_0001.abf","L2-3/2016_09_28_s2c1_0003.abf","L2-3/2016_10_05_s6c1_0003.abf"]
V={};P={}
for n in names:
    a=k.open_abf(n); V[n]=k.sweeps(a,0); P[n]=k.step_protocol(a); print(n, V[n].shape, P[n], a.abfDateTime, a.dataRate)
def hp(x): return x-signal.medfilt(x,21)
a,b=V[names[0]],V[names[1]]
for i in range(3):
    for j in range(3):
        x,y=a[i],b[j]
        print(i,j,"raw r %.4f maxdiff %.2f  noise r %.3f"%(np.corrcoef(x,y)[0,1],np.abs(x-y).max(),np.corrcoef(hp(x[:6000]),hp(y[:6000]))[0,1]))
print("steady-state during step, sweep 0..4:", [round(float(np.median(a[s,10000:20000])),1) for s in range(5)], [round(float(np.median(b[s,10000:20000])),1) for s in range(5)])
print("baseline", [round(float(np.median(a[s,:6000])),2) for s in range(5)], [round(float(np.median(b[s,:6000])),2) for s in range(5)])
EOF
```

```
L2-3/2016_03_23_s3c2_0000.abf (20, 40000) {'dac': 1, 'start_s': 0.33125, 'duration_s': 0.8, 'first_pA': -300.0, 'increment_pA': 50.0} 2016-03-23 22:52:01.203000 20000
L2-3/2016_04_13_s3c2_0004.abf (20, 40000) {'dac': 1, 'start_s': 0.33125, 'duration_s': 0.8, 'first_pA': -400.0, 'increment_pA': 50.0} 2016-04-13 22:52:21.109000 20000
L2-3/2016_08_31_s2c1_0001.abf (20, 40000) {'dac': 1, 'start_s': 0.33125, 'duration_s': 0.8, 'first_pA': -300.0, 'increment_pA': 50.0} 2016-08-31 17:22:54.437000 20000
L2-3/2016_09_28_s2c1_0003.abf (30, 100000) {'dac': 1, 'start_s': 0.23124, 'duration_s': 0.8, 'first_pA': -300.0, 'increment_pA': 50.0} 2016-09-28 20:38:11.495000 50000
L2-3/2016_10_05_s6c1_0003.abf (20, 100000) {'dac': 1, 'start_s': 0.23124, 'duration_s': 0.8, 'first_pA': -200.0, 'increment_pA': 40.0} 2016-10-06 01:06:06.583000 50000
0 0 raw r 0.9999 maxdiff 3.13  noise r -0.016
0 1 raw r 0.9999 maxdiff 4.94  noise r 0.005
0 2 raw r 0.9999 maxdiff 8.44  noise r -0.017
1 0 raw r 0.9999 maxdiff 3.31  noise r 0.018
1 1 raw r 0.9999 maxdiff 3.57  noise r -0.014
1 2 raw r 0.9999 maxdiff 4.15  noise r 0.031
2 0 raw r 0.9997 maxdiff 7.62  noise r -0.013
2 1 raw r 0.9998 maxdiff 4.47  noise r 0.011
2 2 raw r 0.9999 maxdiff 3.92  noise r 0.014
steady-state during step, sweep 0..4: [-96.4, -93.4, -89.9, -85.8, -80.9] [-94.4, -92.2, -89.7, -86.9, -83.7]
baseline [-68.88, -68.49, -68.33, -68.27, -68.27] [-66.31, -65.97, -65.73, -65.59, -65.55]
```

**Agent calls Bash**

```bash
cd $TMPDIR/gen; python - <<'EOF'
s=open('make_nb.py').read()
old_store='    row["first_sweep"] = v[0]\n'
new_store='    i_step = int(round(p["start_s"] * abf.dataRate))\n    row["first_sweep"] = v[0]\n    row["baseline_noise"] = np.concatenate([x[:i_step] - signal.medfilt(x[:i_step], 21) for x in v])\n'
assert old_store in s; s=s.replace(old_store,new_store)
s=s.replace("import numpy as np\nimport pandas as pd\n\nimport kroon2019","import numpy as np\nimport pandas as pd\nfrom scipy import signal\n\nimport kroon2019")
old=s[s.index("# Recordings deposited twice"):s.index("# Dates: the file name")]
new='''# Recordings deposited twice: identical files, or the same recording noise. Step responses of different
# cells look alike (a raw correlation near 1 is the step's shape), so the check compares the high-pass
# filtered voltage before the step (21-sample median filter removed), sweep by sweep.
print("Distinct file contents (sha256):", cells.sha256.nunique(), "of", len(cells))
pairs = []
for i in range(len(cells)):
    for j in range(i + 1, len(cells)):
        a, b = cells.first_sweep[i], cells.first_sweep[j]
        na, nb = cells.baseline_noise[i], cells.baseline_noise[j]
        n = min(len(na), len(nb))
        pairs.append((cells.file[i], cells.file[j], np.corrcoef(a, b)[0, 1] if len(a) == len(b) else np.nan,
                      np.corrcoef(na[:n], nb[:n])[0, 1]))
pairs = pd.DataFrame(pairs, columns=["a", "b", "r_first_sweep", "r_noise"])
print("Pairs compared:", len(pairs), "; highest correlation of baseline noise: %.3f" % pairs.r_noise.abs().max())
print("Pairs with the highest raw first-sweep correlation, and their noise correlation:")
print(pairs.sort_values("r_first_sweep", ascending=False).head(5).round(3).to_string(index=False))

'''
s=s.replace(old,new)
s=s.replace("""All 29 files differ, and no two first sweeps of the same length are close (the highest correlation is
printed above), so no recording is deposited twice.""","""All 29 files differ. The raw first sweeps of some cells correlate almost perfectly, as step responses of
similar cells do, but their recording noise before the step is uncorrelated in every pair (the highest
absolute correlation is printed above), so no recording is deposited twice.""")
s=s.replace("The longest file holds 60 s of step responses","The longest file holds 80 s of step responses")
open('make_nb.py','w').write(s)
EOF
grep -n "baseline_noise\|80 s of" make_nb.py | head; cd $TMPDIR; . v/bin/activate; python gen/make_nb.py && echo ok
```

```
83:    row["baseline_noise"] = np.concatenate([x[:i_step] - signal.medfilt(x[:i_step], 21) for x in v])
168:        na, nb = cells.baseline_noise[i], cells.baseline_noise[j]
239:The longest file holds 80 s of step responses, every primary channel is a membrane potential, and
ok
Shell cwd was reset to
```

**Agent**

Now the entry files: `entry.yaml`, `requirements.in` and `README.md`.

**Agent calls Bash**

```bash
cd entries/kroon-2019; cat > entry.yaml <<'EOF'
schema_version: 1
name: kroon-2019
type: reproduction
title: Group I mGluR activation of Martinotti cells in human cortex (Kroon et al. 2019)
description: Tests the findings of Kroon, Dawitz, Kramvis et al. (2019) on EBRAINS dataset H38T-5C2,
  which holds one current-clamp step recording for each of 15 layer 1 and 14 layer 2/3 interneurons
  from human temporal cortex. The dataset holds none of the paper's DHPG recordings, pyramidal neuron
  recordings or immunohistochemistry, so those claims are blocked. The four GRM1 and GRM5 expression
  claims are tested on the Allen Institute human MTG single-nucleus RNA-seq release the paper cites.
license: Apache-2.0
notebooks:
- path: reproduce_kroon_2019.ipynb
  title: Kroon et al. (2019) on EBRAINS dataset H38T-5C2
  runtime_minutes: 4
helpers:
- kroon2019.py
related:
- id: ebrains:H38T-5C2/v1
  relation: uses_data
- id: doi:10.3389/fncel.2019.00315
  relation: reproduces
EOF
cat > requirements.in <<'EOF'
aiohttp
fsspec
numpy
openpyxl
pandas
pyabf
pypdf
requests
scipy
EOF
cat > README.md <<'EOF'
# Kroon, Dawitz, Kramvis et al. (2019) on EBRAINS dataset H38T-5C2

Tests the findings of [Kroon et al. (2019)](https://doi.org/10.3389/fncel.2019.00315) on
[EBRAINS H38T-5C2](https://doi.org/10.25493/H38T-5C2), version v1, which holds one current-clamp
step recording for each of 15 layer 1 and 14 layer 2/3 interneurons from human temporal cortex.
The paper's DHPG recordings, pyramidal neuron recordings and immunohistochemistry are not in it.
The GRM1 and GRM5 expression claims use the Allen Institute human MTG single-nucleus RNA-seq release
of 2018-06-14 (Hodge et al., 2018), which the paper cites.

| Claim | Outcome |
|---|---|
| SST interneurons strongly express GRM1 and GRM5 (Allen data) | Partially reproduced |
| L1 interneurons express GRM5 but rarely GRM1 (Allen data) | Not reproduced |
| PV interneurons express GRM5 more than GRM1 (Allen data) | Reproduced |
| Most L2/3 pyramidal neurons express GRM1 and GRM5 (Allen data) | Reproduced |
| The 23 claims on DHPG recordings, pyramidal neurons and immunohistochemistry | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/kroon-2019-01.yaml`](../../attempts/kroon-2019-01.yaml).

Checks made on the dataset (in the notebook's data check): the file list against the overview
spreadsheet; patients and sexes against the data descriptor; units and ranges of the membrane
potential; sampling rates, sweeps and step amplitudes from each file's protocol, and the step
command against the recorded command current where it is recorded; holding currents against the
overview; dates in file names, the overview and the files; recordings deposited twice (none);
the overview's patients against the paper's Table 1; and a description of the cells' firing.
For the Allen release: its sha256, the count of nuclei and layers, and the genes detected per
nucleus against the release's own count.

- `reproduce_kroon_2019.ipynb`: the analysis. It takes about four minutes, most of it streaming the
  Allen count matrices.
- `kroon2019.py`: reading the ABF files from the EBRAINS data proxy into memory, step protocols and
  cell features, and streaming the Allen matrices for GRM1, GRM5 and library sizes.
EOF
cd ../..; python tools/entry.py lock entries/kroon-2019 2>&1 | tail -5
```

```
wrote kroon-2019/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Lock written. Checking how `entry.py` matches the record's dataset id against `entry.yaml`, since EBRAINS ids differ in case.

**Agent calls Bash**

```bash
sed -n 270,286p tools/entry.py; grep -rn "ebrains" attempts/*.yaml | head -5; grep -rn "ebrains:" entries/*/entry.yaml | head
```

```
mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
            if isinstance(load(Report(), p), dict) and load(Report(), p).get("entry") == entry["name"]]
    for path in sorted((ROOT / "attempts").glob("*.yaml")):
        attempt = load(report, path)
        if not isinstance(attempt, dict) or attempt.get("entry") != entry["name"]:
            continue
        validate(report, path, "attempt")
        where = path.relative_to(ROOT)
        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
            pinned = versions.get(str(used.get("id")))
            version = used.get("version")
            if pinned and path == mine[-1] and version != pinned:
                report.error(where, f"dataset {used.get('id')} version {version!r} differs from {pinned!r} in entry.yaml")
        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
        rec = attempt.get("reconciliation")
        if isinstance(rec, dict):
attempts/arsenault-2019-01.yaml:4:- archive: ebrains
attempts/domhof-2021-01.yaml:4:- archive: ebrains
attempts/domhof-2021-01.yaml:9:- archive: ebrains
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,12p attempts/arsenault-2019-01.yaml; date -u
```

```
schema_version: 3
id: arsenault-2019-01
datasets:
- archive: ebrains
  id: 12X0-NBY
  version: v1
  doi: 10.25493/12X0-NBY
  relation: primary
paper: doi:10.1038/s41467-019-11527-9
date: '2026-12-15'
entry: arsenault-2019
provenance:
Wed Dec 16 17:13:58 UTC 2026
```

**Agent**

Writing the attempt record.

**Agent calls Bash**

```bash
cat > attempts/kroon-2019-01.yaml <<'EOF'
schema_version: 3
id: kroon-2019-01
datasets:
- archive: ebrains
  id: H38T-5C2
  version: v1
  doi: 10.25493/H38T-5C2
  relation: primary
paper: doi:10.3389/fncel.2019.00315
date: '2026-12-16'
entry: kroon-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/49851014830
inputs:
- what: Allen Institute for Brain Science, human middle temporal gyrus single-nucleus RNA-seq,
    release of 2018-06-14 (Hodge et al., 2018), file human_MTG_gene_expression_matrices_2018-06-14.zip
    (exon and intron count matrices, sample and gene tables), read for the GRM1 and GRM5 claims. The
    release has no DOI; it is pinned by its fixed download id and the file's sha256
    (cf5207902880df44e1271b38f577b0a28061971712f0e780fe08f113115b6eab), which the notebook checks.
  source: https://celltypes.brain-map.org/api/v2/well_known_file_download/694416044
outcomes:
- claim: fig1d-pyr-sipsc-frequency
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds one current-clamp step recording per interneuron (15 in layer 1, 14 in
    layer 2/3), at most 80 s each. It holds no voltage-clamp sIPSC recordings of pyramidal neurons
    and no recording made before, during and after DHPG. The paper's Data Availability statement
    says the raw data are available from the authors on request; no other public deposit of them
    was found (the registry's list of anonymously readable EBRAINS datasets has one other dataset
    of this group, AXTS-EN0, which belongs to Obermayer et al. 2018).
- claim: fig1e-pyr-sipsc-amplitude-unchanged
  outcome: blocked
  blocked_by: data_missing
  notes: No sIPSC recordings of pyramidal neurons under DHPG in the dataset (see
    fig1d-pyr-sipsc-frequency).
- claim: fig1f-pyr-sipsc-rise-slower
  outcome: blocked
  blocked_by: data_missing
  notes: No sIPSC recordings of pyramidal neurons under DHPG in the dataset (see
    fig1d-pyr-sipsc-frequency).
- claim: fig1g-pyr-sipsc-decay-slower
  outcome: blocked
  blocked_by: data_missing
  notes: No sIPSC recordings of pyramidal neurons under DHPG in the dataset (see
    fig1d-pyr-sipsc-frequency).
- claim: results-pyr-tau-unchanged
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds no pyramidal neuron recordings, and no cell is recorded at the start and
    the end of an experiment; each cell has one step protocol.
- claim: fig2b-mc-depolarized
  outcome: blocked
  blocked_by: data_missing
  notes: The layer 2/3 folder holds step recordings of 14 interneurons, 6 of them with broader
    spikes and slower firing and 4 of those with rebound spikes, consistent with Martinotti cells
    being among them, but no recording during DHPG.
- claim: fig2c-mc-fire
  outcome: blocked
  blocked_by: data_missing
  notes: No recording of Martinotti cells during DHPG in the dataset (see fig2b-mc-depolarized).
- claim: fig2f-mc-unitary-ipsp
  outcome: blocked
  blocked_by: data_missing
  notes: Every file holds one cell; the connected Martinotti cell and pyramidal neuron pair is not
    in the dataset.
- claim: fig2g-mglur1a-in-sst
  outcome: blocked
  blocked_by: data_missing
  notes: The immunohistochemistry (images or counts) is not in the dataset, and the paper gives no
    other public source for it.
- claim: fig2h-grm-in-sst
  outcome: partially_reproduced
  notebook: reproduce_kroon_2019.ipynb
  output: claim:fig2h-grm-in-sst
  notes: In SST nuclei of layers 2 and 3 (501) the median CPM is 1.9 for GRM1 and 837 for GRM5, both
    above zero, so (a) holds. GRM1 is higher in SST than in PVALB (0.45) and layer 1 PAX6/LAMP5 nuclei
    (0.97), but GRM5 is lower in SST than in PVALB (1298) and layer 1 PAX6/LAMP5 nuclei (990), so (b)
    fails for GRM5. Layers 1 to 3 (860 SST nuclei; GRM1 1.4, GRM5 922) and the all-inhibitory layer 1
    group (GRM1 1.2, GRM5 724) give the same outcome. GRM1 is detected in 76% of layer 2/3 SST nuclei,
    but its median of 1.9 CPM is far below the 325 CPM of layer 2/3 excitatory nuclei; SST nuclei of
    all layers have a GRM1 median of 125 CPM, from deeper SST types.
  deviations:
  - The paper does not give the Allen release. The human MTG release of 2018-06-14 is the one Hodge
    et al. (2018) describe, the source the Methods cite ("human temporal cortical tissue, postmortem
    or surgically resected, sectioned and dissected per layer (Hodge et al., 2018)").
  - CPM is exon plus intron counts per million, the release's own measure (its readme defines its
    CPM criterion with "intron and exon counts included"); the paper says only CPM (Methods,
    Quantification of GRM1 and GRM5 Expression). The genes detected per nucleus computed this way
    equal the release's count in every nucleus.
  - SST, PVALB and PAX6/LAMP5 nuclei are taken by the marker in the cluster name (the Methods pool
    "SST, PVALB, PAX6/LAMP5, and excitatory types"); nuclei without a cluster are left out. The
    criterion does not give the layers of the PVALB comparison; the same layers as the SST nuclei
    are used, and PVALB nuclei of all layers (GRM5 median 1221) give the same result.
- claim: fig3c-l1-sipsc-frequency
  outcome: blocked
  blocked_by: data_missing
  notes: The layer 1 folder holds a current-clamp step recording for each of 15 interneurons, the
    paper's count of recorded layer 1 cells, but no sIPSC recording before, during or after DHPG.
- claim: fig3d-l1-sipsc-amplitude-unchanged
  outcome: blocked
  blocked_by: data_missing
  notes: No sIPSC recordings of layer 1 interneurons under DHPG in the dataset (see
    fig3c-l1-sipsc-frequency).
- claim: fig3e-l1-holding-current
  outcome: blocked
  blocked_by: data_missing
  notes: No voltage-clamp recording under DHPG in the dataset; the overview's holding currents are
    the bias currents of the step recordings.
- claim: fig3f-l1-no-firing
  outcome: blocked
  blocked_by: data_missing
  notes: The layer 1 step recordings are made without DHPG; the 3 current-clamp recordings during
    DHPG are not in the dataset.
- claim: fig3g-grm-in-l1
  outcome: not_reproduced
  notebook: reproduce_kroon_2019.ipynb
  output: claim:fig3g-grm-in-l1
  notes: GRM5 is detected (CPM above zero) in 94.8% of layer 1 inhibitory nuclei (727) and in all 148
    layer 1 PAX6/LAMP5 nuclei, but GRM1 is detected in 72.4% and 73.0% of them, not below one half,
    under both readings. GRM1 levels are low (medians 1.2 and 1.0 CPM against 724 and 990 for GRM5);
    with a detection threshold of 1 CPM the GRM1 fractions are 0.532 and 0.486, and with 10 CPM 0.414
    and 0.304. These thresholds are variants the criterion does not use; under the criterion's CPM
    above zero the claim's "rarely" does not hold.
  deviations:
  - The Allen release, the CPM and the grouping are as for fig2h-grm-in-sst.
- claim: fig4c-fs-depolarized-no-firing
  outcome: blocked
  blocked_by: data_missing
  notes: The layer 2/3 folder holds step recordings of 8 narrow-spiking, fast-firing cells (by a
    0.45 ms half-width and 100 Hz cut; 7 with 0.4 ms), consistent with fast-spiking interneurons,
    but no recording during DHPG.
- claim: fig4d-grm-in-pv
  outcome: reproduced
  notebook: reproduce_kroon_2019.ipynb
  output: claim:fig4d-grm-in-pv
  notes: In PVALB nuclei of layers 2 and 3 (289) the median CPM is 1298 for GRM5 and 0.45 for GRM1,
    and GRM5 is detected in 100% of nuclei against 52.6% for GRM1. PVALB nuclei of all layers (702)
    give 1221 against 0.44 and 100% against 53.6%.
  deviations:
  - The Allen release, the CPM and the grouping are as for fig2h-grm-in-sst.
- claim: fig4f-fs-ipsp-frequency
  outcome: blocked
  blocked_by: data_missing
  notes: No recording of fast-spiking interneurons during DHPG in the dataset (see
    fig4c-fs-depolarized-no-firing).
- claim: fig4g-fs-ipsp-amplitude
  outcome: blocked
  blocked_by: data_missing
  notes: No recording of fast-spiking interneurons during DHPG in the dataset (see
    fig4c-fs-depolarized-no-firing).
- claim: results-fs-no-correlation
  outcome: blocked
  blocked_by: data_missing
  notes: Depends on fig4c-fs-depolarized-no-firing and fig4f-fs-ipsp-frequency, both blocked for
    missing data.
- claim: fig5b-pyr-firing
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds no pyramidal neuron recordings.
- claim: fig5c-grm-in-pyr
  outcome: reproduced
  notebook: reproduce_kroon_2019.ipynb
  output: claim:fig5c-grm-in-pyr
  notes: Of 3423 excitatory nuclei dissected from layers 2 and 3, 99.0% have GRM1 CPM above zero
    (threshold one half) and 100% have GRM5 CPM above zero (threshold 0.9); the medians are 325 and
    1124 CPM. Layer 2 and layer 3 separately, and each of the four donors, give fractions above both
    thresholds.
  deviations:
  - The Allen release and the CPM are as for fig2h-grm-in-sst; excitatory nuclei are those of the
    Glutamatergic class.
- claim: results-sepsc-subset-increase
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds no sEPSC recordings.
- claim: fig5f-sepsc-frequency-unchanged
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds no sEPSC recordings.
- claim: fig5g-sepsc-unchanged-anova
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds no sEPSC recordings.
- claim: fig5j-eepsc-depression
  outcome: blocked
  blocked_by: data_missing
  notes: The dataset holds no evoked EPSC recordings.
- claim: discussion-mc-mediate-inhibition
  outcome: blocked
  blocked_by: data_missing
  notes: Depends on eight claims, all blocked for missing data.
findings:
- kind: data_missing
  severity: major
  statement: The dataset holds one current-clamp step recording (24 to 80 s) for each of 15 layer 1 and
    14 layer 2/3 interneurons, used to identify cell types. It holds none of the paper's DHPG
    experiments (voltage-clamp sIPSCs, sEPSCs and evoked EPSCs, current-clamp recordings during DHPG),
    no pyramidal neuron recordings, not the connected Martinotti cell and pyramidal neuron pair, and
    not the immunohistochemistry. 23 of the paper's 27 claims cannot be tested; the paper says the
    raw data are available from the authors on request.
  notebook: reproduce_kroon_2019.ipynb
  output: finding-no-dhpg
- kind: metadata_error
  severity: minor
  statement: The overview spreadsheet names 2016_10_05_s6c1_0000.abf, which is not in the dataset; the
    deposited file of that cell is 2016_10_05_s6c1_0003.abf. The row's holding current, -60 pA, does
    not match the deposited file, whose recorded command current is about -3 pA before the step, so
    the row likely describes another recording of the cell.
  notebook: reproduce_kroon_2019.ipynb
  output: finding-overview-filename
- kind: other
  about: data
  severity: minor
  statement: The 16 patients of the overview match the paper's Table 1 only in part. 9 have a patient
    of the same sex and age in Table 1 and 14 one within a year; two (a 53-year-old and a
    19-year-old woman) have none. Patient H0094 (a 22-year-old man) matches only Table 1's patient 25,
    whose tissue is occipital, while the descriptor says all tissue came from the middle temporal
    gyrus. Either the ages are counted differently or some cells come from patients outside the
    paper.
  notebook: reproduce_kroon_2019.ipynb
  output: finding-donors-table1
- kind: metadata_error
  severity: minor
  statement: The data descriptor's author contributions name people (T.S.H., A.K., H.C.B., G.T-S.,
    J.J.C.) who are not among its authors and give the conceptualization to J.O., T.S.H. and H.D.M.;
    the section appears to be copied from another dataset's descriptor.
  notebook: reproduce_kroon_2019.ipynb
  output: finding-descriptor
- kind: other
  about: data
  severity: minor
  statement: The overview and the descriptor give one high-chloride intracellular solution (70
    K-gluconate, 70 KCl) and CNQX and D-APV for every cell, layer 2/3 interneurons included. The paper
    used that solution only for its sIPSC recordings of pyramidal neurons and layer 1 interneurons,
    and a 148 mM K-gluconate solution for its current-clamp recordings, which include its Martinotti
    and fast-spiking cells. The step recordings cannot tell the two apart, so either the metadata are
    wrong or these cells were recorded under conditions the paper does not report.
  notebook: reproduce_kroon_2019.ipynb
  output: finding-descriptor
- kind: methods_unavailable
  statement: The paper does not give the Allen Institute release it used, how CPM was computed, or
    which layers form each group beyond "selected cortical layers of interest", and its statements on
    expression ("strong", "rarely", "most", "virtually all") have no stated measure. Which release,
    normalization and layers did the authors use, and what measure supports "only rarely express
    GRM1" for layer 1 interneurons, given that GRM1 reads are found in about 72% of layer 1
    interneuron nuclei of the 2018 MTG release?
EOF
python tools/entry.py check entries/kroon-2019 2>&1 | tail -20
```

```
0 error(s)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/kroon-2019 2>&1 | tail -20
```

```
Wed Dec 16 17:14:52 UTC 2026
Installed kernelspec registry-kroon-2019 in executed/kroon-2019/.venv/share/jupyter/kernels/registry-kroon-2019
0 error(s)
pass  reproduce_kroon_2019.ipynb  (225 s)

real	3m57.901s
user	2m58.038s
sys	0m4.302s
```

**Agent**

Passed in 225 s. Reading the executed copy to confirm the conclusions still match the numbers.

**Agent calls Bash**

```bash
ls executed/kroon-2019/; python - <<'EOF'
import nbformat, glob
p=[x for x in glob.glob('executed/kroon-2019/*.ipynb')][0]
nb=nbformat.read(p,4)
for c in nb.cells:
    if c.cell_type=='code' and set(c.metadata.get('tags',[]))&{'sanity','finding-no-dhpg'} and ('Distinct file' in c.source or 'Longest' in c.source or 'L2/3 cells' in c.source):
        for o in c.outputs: print((o.get('text') or '')[-1500:])
    if c.cell_type=='code' and c.metadata.get('tags',[])[:1] and c.metadata['tags'][0].startswith('claim'):
        for o in c.outputs: print((o.get('text') or '')[:400])
EOF
```

```
reproduce_kroon_2019.ipynb
result.json
Distinct file contents (sha256): 29 of 29

Pairs compared: 406 ; highest correlation of baseline noise: 0.030
Pairs with the highest raw first-sweep correlation, and their noise correlation:
                            a                             b  r_first_sweep  r_noise
L2-3/2016_03_23_s3c2_0000.abf L2-3/2016_04_13_s3c2_0004.abf          1.000   -0.005
L2-3/2016_03_23_s3c2_0000.abf L2-3/2016_08_31_s2c1_0001.abf          1.000    0.009
L2-3/2016_04_13_s3c2_0004.abf L2-3/2016_08_31_s2c1_0001.abf          1.000    0.000
L2-3/2016_09_28_s2c1_0003.abf L2-3/2016_10_05_s6c1_0003.abf          0.999   -0.006
  L1/2017_01_25_s5c1_0000.abf L2-3/2016_10_05_s6c1_0003.abf          0.998    0.010

File-name date equals overview date (where the overview names the file): True
ABF start time, hours after midnight of the file-name date: 16.0 to 27.3

  4
L2-3/2016_08_31_s2c1_0001.abf   L2-3        200.0       153.75           0.30               0           6
L2-3/2016_09_14_s1c1_0000.abf   L2-3        100.0       132.50           0.30               0           3
L2-3/2016_09_14_s1c2_0000.abf   L2-3         25.0        55.00           0.90               0           8
[... 38 more lines not kept]
```

**Agent**

Executed outputs match the conclusions and the record. Running the handover.

**Agent calls Bash**

```bash
python tools/entry.py handover entries/kroon-2019 2>&1 | tail -5; ls executed/kroon-2019/handover; git status --short; date -u
```

```
wrote executed/kroon-2019/handover
kroon-2019.yaml
kroon2019.py
reproduce_kroon_2019.ipynb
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
?? attempts/kroon-2019-01.yaml
?? entries/kroon-2019/
?? scripts
Wed Dec 16 17:19:26 UTC 2026
```

**Agent**

The handover is built. Some untracked dotfiles that I did not create have appeared in the repo root (`.bashrc`, `.mcp.json`, `scripts`, …). Checking what they are before reporting.

**Agent calls Bash**

```bash
ls -la .bashrc .mcp.json .idea scripts .vscode .gitconfig 2>&1 | head; git check-ignore -v .bashrc scripts 2>&1 | head
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 16:47 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 16:47 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 16:47 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 16:47 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 16:47 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 16 16:47 scripts
```

**Agent**

I tested 4 of the 27 claims, on the Allen Institute RNA-seq data the paper cites. The other 23 are blocked as `data_missing`. The entry passes `python tools/entry.py all` (notebook ran in 225 s, peak memory about 1 GB) and the handover is built in `executed/kroon-2019/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig4d-grm-in-pv | Reproduced. In layer 2/3 PVALB nuclei, GRM5 median is 1298 CPM against 0.45 for GRM1, and it is detected in 100% of nuclei against 52.6% |
| fig5c-grm-in-pyr | Reproduced. Of 3423 layer 2/3 excitatory nuclei, 99.0% have GRM1 and 100% have GRM5 |
| fig2h-grm-in-sst | Partially reproduced. Both genes are present in SST nuclei, but GRM5 in SST (837 CPM) is below PVALB (1298) and layer 1 PAX6/LAMP5 (990). Same under every reading |
| fig3g-grm-in-l1 | Not reproduced. GRM1 is detected in 72 to 73% of layer 1 interneuron nuclei, where the claim needs fewer than half. With a 10 CPM detection threshold (not the criterion's) it would hold |
| The other 23 claims (DHPG experiments, pyramidal cells, the connected pair, immunohistochemistry, and the two claims that depend on them) | Blocked, `data_missing` |

**2. The dataset**
- **What it holds:** EBRAINS H38T-5C2, pinned at v1, the only published version; the paper cites none. It holds one current-clamp step recording (24 to 80 s) for each of 15 layer 1 and 14 layer 2/3 interneurons, plus an overview spreadsheet and a data descriptor. There are no DHPG recordings, no voltage clamp, no pyramidal cells and no immunohistochemistry. The paper says the raw data are available from the authors on request.
- **Checks that passed:** no recording is deposited twice; units and ranges are consistent; the step command matches the recorded current where both are present; dates agree; patient count and sexes match the descriptor. Cell counts fit the paper's 15 layer 1 cells and 7 Martinotti plus 7 fast-spiking cells, though under standard cuts 8 cells, not 7, are fast-spiking-like.
- **Findings recorded:**
  - **Major:** none of the paper's DHPG experiments are in the dataset.
  - **Minor:** one overview row names a file that is not in the dataset (`_0000` where the deposited file is `_0003`), and its holding current (-60 pA) does not match the deposited file (about -3 pA).
  - **Minor:** the 16 patients match the paper's Table 1 by age and sex in 9 cases, 14 within a year, and 2 not at all. One matches only Table 1's occipital patient.
  - **Minor:** the descriptor's author contributions appear copied from another dataset.
  - **Minor:** the overview and descriptor give a high-chloride internal solution for every cell, which the paper used only for sIPSC recordings. The paper's current-clamp recordings, which include its Martinotti and fast-spiking cells, used K-gluconate.
- **Assumptions:** none; every reading gave the same outcome. I took the Allen release from the paper's citation: the human MTG release of 2018-06-14 (Hodge et al. 2018). CPM is exon plus intron reads, the release's own measure; recomputing it reproduces the release's genes-detected count in all 15,928 nuclei.
- **Question for the paper's authors** (a `methods_unavailable` finding): which Allen release, CPM normalisation and layers they used, and what measure supports "only rarely express GRM1".
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. Outside inputs must be pinned by "a DOI, or a repository at a commit". The Allen release has neither. I pinned it by its fixed download id plus the file's sha256, which the notebook checks.
2. pyabf only opens a file path, which conflicts with "do not download to disk". I passed each in-memory file to it through `os.memfd_create`. The archives doc could name this pattern.
3. The protocol says nothing about retrying archive errors. The EBRAINS data proxy returned intermittent HTTP 500s on both the listing and file reads, so I added bounded retries that raise after the last attempt.
4. Step 1.6 asks for a `methods_unavailable` finding only when an assumption is adopted or a claim is blocked. I added one anyway for open details that did not change any outcome. It is unclear whether that is wanted.
5. The protocol does not say whether claims blocked as `data_missing` need a notebook section. I gave them none and explained them in the header table and the record.

**4. Runtime and failures**
The run took about 30 minutes (16:50 to 17:20 UTC). Nothing failed in the final run. The only problems were the transient proxy 500s, handled by the retries. One draft duplicate check correlated raw first sweeps, which looked identical across cells because the step shape dominates; I replaced it with a correlation of the baseline noise (highest 0.03). Some untracked dotfiles and folders in the repo root (`.bashrc`, `.mcp.json`, `scripts`, …) are sandbox `/dev/null` mounts created before the run; I left them alone, and the workflow should not commit them.

Files are in `entries/kroon-2019`:
- `reproduce_kroon_2019.ipynb`
- `kroon2019.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/kroon-2019-01.yaml`.

## End of run

54 turns, 25 minutes, $4.29 at API prices, result: success.
