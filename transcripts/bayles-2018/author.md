# bayles-2018 · author · run 51973757406

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/archives paper entries claims attempts tools; wc -w docs/*.md docs/archives/sparc.md README.md paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/bayles-2018.yaml docs/archives/sparc.md
```

```
<persisted-output>
Output too large (49.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e197160f-4d2a-4bfc-87b8-872ab104b040/tool-results/b7tdexdhq.txt

Preview (first 2KB):
# Claims for Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
# doi:10.1038/s41598-018-27306-3, on SPARC dataset 208 (doi:10.26275/etae-2vnq).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by Europe PMC (PMC5997635, open access JATS,
# flattened), main text, Methods, Tables 1 to 3 and figure legends, and the Supplementary
# Information (MOESM1, docx, legends of Figures S1 to S9; the images of S1 and S2 were viewed).
# The text says a correction of 6/26/2019 "has been fixed in the paper".
# Not supplied and not read:
#   The Supplementary Dataset, a workbook cited by sheet (1, fold difference and p-values of all
#   genes; 2, the 100 most expressed genes; 4, comparison with younger mice; 5, subtype genes). It
#   holds results and no method is said to be there. The numbers used below are in the main text.
#   The images of Figures 1 to 4. There is no PDF, and the publisher and Europe PMC did not serve
#   the images. The significance level per gene (stars) in Figures 3 and 4 and the bar heights are
[... 12 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/protocol.md docs/archives/sparc.md claims/bayles-2018.yaml README.md docs/design.md; ls -la paper; head -c 29000 docs/protocol.md
```

**Agent calls Bash**

```bash
tail -c +29001 docs/protocol.md | head -c 29000
```

```
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

```
819   8295  50016 docs/protocol.md
    65    566   4261 docs/archives/sparc.md
   585   7503  46823 claims/bayles-2018.yaml
   158   1429  10245 README.md
   286   2163  14077 docs/design.md
  1913  19956 125422 total
total 2412
drwxr-xr-x  2 runner runner    4096 Dec 26 16:21 .
drwxr-xr-x 20 runner runner    4096 Dec 26 16:21 ..
-rw-r--r--  1 runner runner 2416833 Dec 26 16:21 10.1038-s41598-018-27306-3.supp-41598_2018_27306_MOESM1_ESM.docx
-rw-r--r--  1 runner runner   37256 Dec 26 16:21 10.1038-s41598-018-27306-3.txt
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 docs/protocol.md | head -c 29000
```

**Agent calls Bash**

```bash
head -c 29000 claims/bayles-2018.yaml
```

```
# Claims for Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
# doi:10.1038/s41598-018-27306-3, on SPARC dataset 208 (doi:10.26275/etae-2vnq).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by Europe PMC (PMC5997635, open access JATS,
# flattened), main text, Methods, Tables 1 to 3 and figure legends, and the Supplementary
# Information (MOESM1, docx, legends of Figures S1 to S9; the images of S1 and S2 were viewed).
# The text says a correction of 6/26/2019 "has been fixed in the paper".
# Not supplied and not read:
#   The Supplementary Dataset, a workbook cited by sheet (1, fold difference and p-values of all
#   genes; 2, the 100 most expressed genes; 4, comparison with younger mice; 5, subtype genes). It
#   holds results and no method is said to be there. The numbers used below are in the main text.
#   The images of Figures 1 to 4. There is no PDF, and the publisher and Europe PMC did not serve
#   the images. The significance level per gene (stars) in Figures 3 and 4 and the bar heights are
#   therefore not recorded; the claims rest on the Results sentences and legends.
#   The reference list, which is empty in the text, so refs 3, 16, 21 and 23 are known by number.
# Of the dataset, only its title and description were seen ("RNA sequencing analyses and
# neurochemical measurements from mouse stellate ganglia with focus on sex differences").
[... 370 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
tail -c +29001 claims/bayles-2018.yaml; cat docs/archives/sparc.md
```

```
Reproduced when none of the four genes has p < 0.05; not reproduced
    when any does. The size of each difference is given either way, and delta Ct (O5) is a variant.
- id: fig4-scg-lower-expression
  statement: Ntng1, Ret and Tcfl5 were expressed much less in the SCG than in the stellate, Tcfl5 by about
    2000-fold.
  source: Figure 4; Results, paragraph 5
  quote: the genes encoding Netrin G1, Ret and Cha had much lower expression in the SCG relative to the
    stellate, (by approximately 2000-fold for Cha)
  criterion: Mean ratio to Gapdh in left stellate divided by that in left SCG (Figures 3 and 4). The size
    for Tcfl5 has two readings, (a) 2000 (Results, paragraph 5) and (b) 1000 (Discussion, paragraph
    6), each within 10%. The sexes to use are not given, so the ratio is taken (i) over both sexes
    pooled, (ii) in males and (iii) in females. "Much lower" has no size for Ntng1 and Ret; it is
    judged on the direction, with Student's t-test at p < 0.05 (O4; the Discussion, paragraph 5, calls
    the difference between the ganglia significant for "some genes"), and the ratio is reported.
    Reproduced when all three genes are lower in the SCG at p < 0.05 and the Tcfl5 ratio matches one
    reading; partially reproduced when only the direction holds for all three.
- id: slc18a1-ntrk3-similar-in-ganglia
  statement: Slc18a1 and Ntrk3 were expressed at similar levels in the stellate and the SCG.
  source: Discussion, paragraph 5; Figures 3 and 4; also Results, paragraph 5 ("similar ... for most genes")
  quote: The expression of Slc18a1 (VMAT1) and Ntrk3 (TrkC) was similar in the stellate and SCG
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -c 10300; sed -n 1,140p docs/design.md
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
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,286p docs/design.md; ls -la entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat papers/datasets/bayles-2018.yaml; ls questions | head; ls papers papers/author-notes | head -30; sed -n '/^def /p' tools/entry.py
```

```
Every attempt records who produced it: for an agent, the agent harness, model,
protocol version and the person or organisation that ran it; for a person,
their name and ORCID. The accountable party is always a person or
organisation, never the agent alone.

## Feedback to data owners

A `blocked` or `not_reproduced` outcome is a finding about the data or the
paper. The registry rolls these up per dandiset and can open an issue or send
a report. Whether and how owners are contacted is an open decision; the pilot
contacts no one.

## Maintenance

Entries are re-run on a schedule. When an agent-deposited entry breaks, the
failure dispatches an agent to repair it, and the repair goes through the same
gates and verification. A person is only pulled in when the repair fails.

## Dashboard

[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 14000 attempts/fouke-2025-01.yaml; ls schemas; head -5 attempts/fouke-2025-01.yaml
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
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
B=https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/208; mkdir -p $TMPDIR/w; curl -s "$B/manifest.json?versionId=mijmgTUlDtq8m_vhF.az3sqbLOk7UOfD" > $TMPDIR/w/m.json; python3 -I - <<'E'
import json,os
m=json.load(open(os.environ['TMPDIR']+'/w/m.json'))
print({k:v for k,v in m.items() if k!='files'})
for f in m['files']: print(f['path'],f['size'],f.get('s3VersionId'))
E
```

**Agent calls Bash**

```bash
head -c 28000 paper/*.txt
```

```
{'pennsieveDatasetId': 208, 'version': 4, 'name': 'Transcriptomic and neurochemical analysis of the stellate ganglia in mice highlights sex differences', 'description': 'RNA sequencing analyses and neurochemical measurements from mouse stellate ganglia with focus on sex differences, derived from DOI: 10.1038/s41598-018-27306-3.', 'creator': {'first_name': 'Beth ', 'last_name': 'Habecker', 'orcid': '0000-0002-4658-8730'}, 'contributors': [{'first_name': 'Richard', 'last_name': 'Bayles'}, {'first_name': 'Antoinette', 'last_name': 'Olivas', 'orcid': '0000-0001-5703-2298'}, {'first_name': 'Quin', 'last_name': 'Denfeld', 'orcid': '0000-0001-7568-9568'}, {'first_name': 'William', 'last_name': 'Woodward'}, {'first_name': 'Suzanne', 'last_name': 'Fei'}, {'first_name': 'Lina', 'last_name': 'Gao'}, {'first_name': 'Beth ', 'last_name': 'Habecker', 'orcid': '0000-0002-4658-8730'}], 'sourceOrganization': 'SPARC', 'keywords': ['Sympathetic', 'Transcriptome', 'Neurotransmitters', 'Stellate', 'Sex Differences', 'SPARC'], 'datePublished': '2026-04-28', 'license': 'Creative Commons Attribution', '@id': 'https://doi.org/10.26275/etae-2vnq', 'publisher': 'The University of Pennsylvania', '@context': 'http://schema.org/', '@type': 'Dataset', 'schemaVersion': 'http://schema.org/version/3.7/', 'collections': [], 'relatedPublications': [{'doi': '10.1038/s41598-018-27306-3', 'relationshipType': 'IsDescribedBy'}], 'pennsieveSchemaVersion': '5.0'}
files/.dss 12 kpgzZ4oAIaVdhN_ClHvAJx.z.51ysN6e
files/docs/Bayles_etal_mouse_stellate_transcriptome-supplement.SciRep_2018.pdf 1572914 pkdzgrlcHEBcx6sTPrYpwsjwRBRqtm14
files/derivative/DiffExp_Gender.pdf 253124 rVFR5DtzPb7_iCs28gwcYshoghh2dRFn
files/derivative/Figure_1.tif 2461828 HwVcdUF3spWnUr.6EP3Yoq_rDAuriuM.
files/derivative/Figure_2.tiff 5422148 IiMVRTkRti20W2hkpbuxQYVt.IV8XozR
files/derivative/Figure_3.tif 3022688 e3FlJ2b71mDmBJbK5QH0yQvLDJAIBW8Z
files/derivative/Figure_4.tif 3023064 IjhF7.lciwn9ShUZQUYZJJ7F4Yk8J.t6
files/derivative/Mouse-tran
[... 32 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 paper/*.txt; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q ex 2>&1 | tail -2; . ex/bin/activate; uv pip install -q fsspec aiohttp requests openpyxl pandas numpy scipy matplotlib python-docx pypdf statsmodels tifffile imagecodecs pillow nbformat pyyaml 2>&1 | tail -3
mkdir -p s; cat > s/rd.py <<'E'
import json,os,io,fsspec
B='https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/208/'
M={f['path']:f for f in json.load(open(os.environ['TMPDIR']+'/w/m.json'))['files']}
def rd(p):
    with fsspec.open(B+p.replace(' ','%20')+'?versionId='+M[p]['s3VersionId'],block_size=2**20) as f: return f.read()
E
cat > s/a.py <<'E'
from rd import *; import openpyxl
for p in ['readme.md','changelog.md','metadata/files.csv','metadata/relationships.csv','metadata/models/animal_subject/versions/1/records.jsonl','metadata/models/sample/versions/1/records.jsonl']: print('##',p); print(rd(p).decode()[:3500])
for p in M:
    if p.endswith('.xlsx'):
        wb=openpyxl.load_workbook(io.BytesIO(rd(p)))
        for ws in wb: 
            print('##',p,ws.title,ws.dimensions,ws.sheet_state)
            for r in list(ws.iter_rows(values_only=True))[:(6 if 'transcriptome' in p else 60)]:
                if any(v is not None for v in r): print([v for v in r][:40])
E
python s/a.py > w/a.txt 2>&1; wc w/a.txt; head -c 28000 w/a.txt
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/w/a.txt | head -c 29000
```

```
349  7531 68823 w/a.txt
## readme.md
**Study Purpose:** The stellate ganglia are the predominant source of sympathetic innervation to the heart. Remodeling of the nerves projecting to the heart has been observed in several cardiovascular diseases, however, studies of adult stellate ganglia are limited. A profile of the baseline transcriptomic and neurochemical characteristics of the stellate ganglia in adult C57Bl6J mice, a common model for the study of cardiovascular diseases, may aid future investigations.

**Data Collection:** RNA-sequencing was used to identify expression differences between stellate ganglia in male and female mice. Six biological replicates for female and male stellate ganglia samples were contrasted by high-throughput sequencing using the Illumina HiSeq 2500. The analysis contains differential expression analysis and gene ontology analysis of these differences, including physiologically important genes for growth factors, receptors, and ion channels. Neurochemical analysis was also performed on stellate ganglia and heart tissue samples.

**Primary Conclusion:** While the neurochemical profiles of male and female stellate ganglia were not different, minor differences in neurotransmitter content were identified in heart tissue. RNA-sequencing analysis revealed significant sex differences in expression of genes encoding growth factor receptors (TrkC, Ret), ion channels (Kv1.2, KCa3.1), vesicular monoamine transporter 1 (VMAT1), and neuronal guidance molecules (Netrin G1).


---

**Curator's Notes**

**Experimental Design:** This dataset contains derivative analyses of data originally published in Bayles et al. (2018), DOI: 10.1038/s41598-018-27306-3. Raw RNA-sequencing data (fastq files) are publicly available at NCBI BioProject PRJNA423086 with individual sample accession numbers SRR6487140-SRR6487153. Briefly, left stellate ganglia were collected from male (n=6) and female (n=6) C57BL/6J mice aged 16-19 weeks. RNA was extracted using the RNAque
[... 156 more lines not kept]
```

```
80901006795, 14.28, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
## files/derivative/Neurochem_data_individual_mice.xlsx mouse L-R ventricle A2:I31 visible
['Mouse Ventricles (right and left) ', None, None, None, None, None, None, None, None]
[None, None, None, 'ACh', 'Sample', 'DHPG', 'NE', 'ACh', None]
['File Name', 'Sample #', 'Tissue (mg)', 'pmol/mL', 'DHPG/NE', '(pmol /mg)', '(pmol / mg)', '(pmol / mg)', None]
['Male Mouse 1', 'Right Ventricle', 20.639000000000074, 83.39, 0.13732620704188528, 0.4465940508524899, 3.252067179837539, 1.2121226803624163, None]
['Male Mouse 2', 'Right Ventricle', 21.63999999999988, 127.663, 0.12568085582883554, 0.5808338675839797, 4.6214983479665035, 1.7698197781885494, None]
['Male Mouse 3', 'Right Ventricle', 10.950999999999933, 66.806, 0.13154514763849484, 0.6202008269708507, 4.7147373970437325, 1.830134234316512, None]
['Male Mouse 4', 'Right Ventricle', 21.722999999999935, 114.54, 0.0998619259142157, 0.3757723761866194, 3.762919378396716, 1.5818257146802976, None]
['Male Mouse 5', 'Right Ventricle', 20.43800000000018, 91.283, 0.0915510859075467, 0.3167462051597589, 3.459775512434954, 1.3399011644974927, None]
['Male Mouse 6', 'Right Ventricle', 17.822999999999922, 86.527, 0.10170276184848942, 0.3827031675605716, 3.762957471407703, 1.4564383100488196, None]
['Female Mouse 1', 'Right Ventricle', None, 90.066, '#DIV/0!', '#DIV/0!', '#DIV/0!', '#DIV/0!', None]
['Female Mouse 2', 'Right Ventricle', 23.638000000000048, 109.33, 0.09079597805977474, 0.32449093648443533, 3.5738470295546523, 1.3875539385734805, None]
['Female Mouse 3', 'Right Ventricle', 21.379000000000037, 133.053, 0.09978686903940792, 0.4090382931254662, 4.099119423858548, 1.8670611347584045, None]
['Female Mouse 4', 'Right Ventricle', 20.499999999999964, 121.445, 0.16913235262195078, 0.35984642609517453, 2.127602558095511, 1.7772439024390274, None]
['Female Mouse 5', 'Right Ventricle', 10.105999999999948, 52.96, 0.130
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/b.py <<'E'
from rd import *; import openpyxl,docx,pypdf,pandas as pd
print(rd('readme.md').decode()[3400:])
s=pd.read_excel(io.BytesIO(rd('files/samples.xlsx'))); print(s.iloc[:,[0,1,2,4,6,8,11,12,13]].to_string(max_colwidth=26).split('\n')[0]); print(s.iloc[60:,[0,1,2,4,5,6,8,9,11,12,13]].to_string(max_colwidth=30))
u=pd.read_excel(io.BytesIO(rd('files/subjects.xlsx'))); print(u.dropna(axis=1,how='all').to_string(max_colwidth=26))
wb=openpyxl.load_workbook(io.BytesIO(rd('files/derivative/Mouse_transcriptome_data.xlsx')))
for r in wb.worksheets[0].iter_rows(values_only=True): print(r)
wb=openpyxl.load_workbook(io.BytesIO(rd('files/derivative/Neurochem_data_individual_mice.xlsx')))
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            col=c.font.color
            if c.value is not None and col is not None and (col.type=='rgb' and col.rgb!='FF000000' or col.type=='theme' and col.theme!=1): print(ws.title,c.coordinate,c.value,col.type,col.rgb if col.type=='rgb' else col.theme)
            if c.comment: print('comment',c.coordinate,c.comment.text)
for p in ['Table_1_atria_ventricles','Table_2_stellate','Table_3']:
    d=docx.Document(io.BytesIO(rd(f'files/derivative/{p}.docx')))
    print('##',p); [print(x.text) for x in d.paragraphs if x.text]
    for t in d.tables:
        for r in t.rows: print([c.text for c in r.cells])
pd_=pypdf.PdfReader(io.BytesIO(rd('files/derivative/DiffExp_Gender.pdf')))
print('PDF',len(pd_.pages))
for pg in pd_.pages: print('--page'); print(pg.extract_text())
E
python s/b.py > w/b.txt 2>&1; wc w/b.txt; head -c 29500 w/b.txt
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/w/b.txt | head -c 29500
```

```
379  3006 26241 w/b.txt
 processed figures (.tiff) showing expression levels, multidimensional scaling plots, and qPCR validation; tables (Word format) with cardiac and stellate ganglion neurochemistry data and differentially expressed genes; excel files containing raw count and normalized CPM expression data, statistical comparisons between sexes, top 100 expressed genes, gene class analyses, neuronal subpopulation data, and individual mouse neurochemistry values; and a DiffExp Gender pdf document with quality control metrics, sequence alignment details, and differential expression analysis.  This analyzed dataset is derived from data originally published at https://doi.org/10.1038/s41598-018-27306-3.
             sample id        subject id           was derived from sample experimental group sample anatomical location           member of laboratory internal id          NBCI: Sample name     BioSample
             sample id        subject id               was derived from sample experimental group sample type sample anatomical location           member of  metadata only laboratory internal id              NBCI: Sample name     BioSample
60              sam-64  sub-NH-6487143-1               sub-NH-6487143-1                 neurochem      tissue            Right Ventricle   pop-sam-ventricle            1.0         Female Mouse 4                            NaN           NaN
61              sam-65  sub-NH-6487144-1               sub-NH-6487144-1                 neurochem      tissue            Right Ventricle   pop-sam-ventricle            1.0         Female Mouse 5                            NaN           NaN
62              sam-66  sub-NH-6487145-1               sub-NH-6487145-1                 neurochem      tissue            Right Ventricle   pop-sam-ventricle            1.0         Female Mouse 6                            NaN           NaN
63              sam-67  sub-NH-6487146-1               sub-NH-6487146-1                 neurochem      tissue            Ri
[... 373 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/c.py <<'E'
from rd import *; import openpyxl,pandas as pd,numpy as np
from scipy import stats
b=rd('files/derivative/Mouse_transcriptome_data.xlsx'); open('w/t.pkl','wb')
x=pd.read_excel(io.BytesIO(b),sheet_name=None,header=None)
import pickle; pickle.dump(x,open('w/t.pkl','wb'))
d=x['Sheet 1 Expression Data']; d.columns=d.iloc[0]; d=d.iloc[1:]
print(d.shape); print(d.isna().sum().to_string()); print(d.iloc[19630:19670,[0,1,2,3,4,5,11,19,25]].to_string())
print(d.GeneId.duplicated().sum(), d.Chromosome.value_counts(dropna=False).to_string())
e=pd.read_csv(io.BytesIO(rd('files/derivative/Mouse-transcriptome-data_Expression-data.csv'))); print(e.shape); print(e.head(3).to_string()); 
g=pd.read_csv(io.BytesIO(rd('files/derivative/Mouse-transcriptome-data_Ernsberger-gene-classes.csv'))); print(g.shape); print(g.head(3).to_string())
for n,s in x.items(): print(n,s.shape)
print(x['Sheet 4 Data comparison'].iloc[:60].to_string())
print(x['Sheet 5 Furlan neuronal subpops'].iloc[:,:5].to_string())
E
python s/c.py > w/c.txt 2>&1; head -c 28000 w/c.txt
```

**Agent calls Bash**

```bash
curl -s -m 30 https://api.pennsieve.io/discover/datasets/208/versions | python3 -I -c "
import json,sys
for v in json.load(sys.stdin): print({k:v.get(k) for k in ('version','doi','versionPublishedAt','size','fileCount','createdAt')})" ; for v in 1 2 3 4; do for p in files/derivative files files/primary files/docs; do echo "== v$v $p"; curl -s -m 30 "https://api.pennsieve.io/discover/datasets/208/versions/$v/files/browse?path=$p&limit=100" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for f in d.get('files',[]): print(f.get('name'),f.get('size'),f.get('s3VersionId'),(f.get('sha256') or '')[:12])
if 'files' not in d: print(str(d)[:200])"; done; done
curl -s -m 30 "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRP130366&result=read_run&fields=run_accession,sample_accession,sample_title,sample_alias,library_name,read_count,base_count,library_layout,fastq_bytes,experiment_title&format=tsv"
```

```
(19638, 31)
0
GeneId                 0
Chromosome             0
log2FC.MvsF            0
pvalue.MvsF            0
FDRp.MvsF              0
sFST1.normalizedCPM    0
sFST2.normalizedCPM    0
sFST3.normalizedCPM    0
sFST4.normalizedCPM    0
sFST5.normalizedCPM    0
sFST6.normalizedCPM    0
sMST1.normalizedCPM    0
sMST2.normalizedCPM    0
sMST3.normalizedCPM    0
sMST4.normalizedCPM    0
sMST5.normalizedCPM    0
sMST6.normalizedCPM    0
AVG F CPM              0
[... 147 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -i "sra\|geo\b\|ENA\b\|sequence read" docs/archives.md docs/archives/*.md | head -20; ls docs/archives; sed -n '/^def _local_data/,/^def python_of/p' tools/entry.py; python3 - <<'E'
import json
for n in ['attempt','entry','claims']:
    s=json.load(open(f'schemas/{n}.schema.json')); print(n, json.dumps(s)[:9000]); print()
E
```

```
crcns.md
dandi.md
dryad.md
ebrains.md
figshare.md
openneuro.md
osf.md
physionet.md
sparc.md
zenodo.md
def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')


# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
# from one run to the next (docs/protocol.md, Author, step 3).
UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; time (curl -s -m 200 https://ftp.ensembl.org/pub/release-86/gtf/mus_musculus/Mus_musculus.GRCm38.86.gtf.gz | zcat | awk -F'\t' '$3=="gene"' | tee w/genes.txt | wc -l); head -2 w/genes.txt
cat > s/d.py <<'E'
import pickle,os,numpy as np,pandas as pd
from scipy import stats
x=pickle.load(open('w/t.pkl','rb'))
d=x['Sheet 1 Expression Data'];d.columns=d.iloc[0];d=d.iloc[1:].reset_index(drop=True)
S=[f'sFST{i}' for i in range(1,7)]+[f'sMST{i}' for i in range(1,7)]
R=d[[s+'.rawCount' for s in S]].to_numpy(float); N=d[[s+'.normalizedCPM' for s in S]].to_numpy(float)
fc,p,q=[d[c].to_numpy(float) for c in ['log2FC.MvsF','pvalue.MvsF','FDRp.MvsF']]
eff=np.array([np.median(R[R[:,j]>1000,j]/N[R[:,j]>1000,j])*1e6 for j in range(12)])
print('libs',R.sum(0)/1e6); print('eff',eff/1e6); print('nf',eff/R.sum(0), np.exp(np.log(eff/R.sum(0)).mean()))
print('residual',np.nanmax(np.abs(R/eff*1e6-N)/np.maximum(N,1e-9)))
print('0.2cpm',R.sum(0)*0.2/1e6); C=R/R.sum(0)*1e6; k=(C<=.2).sum(1); print('n low>=7',(k>=7).sum(),np.bincount(k))
print('frac', (R%1!=0).sum())
for t in (.05,.2): print(t,((q<t)&(fc>0)).sum(),((q<t)&(fc<0)).sum())
o=np.argsort(p); r=p[o]*len(p)/np.arange(1,len(p)+1); r=np.minimum.accumulate(r[::-1])[::-1]; print('BH maxdiff',np.max(np.abs(r-q[o])/q[o]))
d.to_pickle('w/d.pkl')
E
python s/d.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/lm.py <<'E'
import numpy as np
from scipy import special, stats, optimize
from statsmodels.nonparametric.smoothers_lowess import lowess
def tmm(counts, lib=None, ref=None, lt=.3, st=.05, ac=-1e10):
    C=np.asarray(counts,float); C=C[C.sum(1)>0]; n=C.shape[1]
    lib=C.sum(0) if lib is None else np.asarray(lib,float)
    if ref is None:
        f75=np.array([np.quantile(C[:,j],.75) for j in range(n)])/lib
        if np.median(f75)<1e-20: ref=np.argmax(np.sqrt(C).sum(0))
        else: ref=int(np.argmin(np.abs(f75-f75.mean())))
    out=np.ones(n)
    for j in range(n):
        o,r=C[:,j],C[:,ref]; no,nr=lib[j],lib[ref]
        with np.errstate(divide='ignore',invalid='ignore'):
            M=np.log2((o/no)/(r/nr)); A=(np.log2(o/no)+np.log2(r/nr))/2; v=(no-o)/no/o+(nr-r)/nr/r
        k=np.isfinite(M)&np.isfinite(A)&(A>ac); M,A,v=M[k],A[k],v[k]
        if np.max(np.abs(M))<1e-6: continue
        N=len(M); lo=np.floor(N*lt)+1; hi=N+1-lo; ls=np.floor(N*st)+1; hs=N+1-ls
        rm,ra=stats.rankdata(M),stats.rankdata(A); g=(rm>=lo)&(rm<=hi)&(ra>=ls)&(ra<=hs)
        out[j]=2**(np.sum(M[g]/v[g])/np.sum(1/v[g]))
    return out/np.exp(np.log(out).mean()), ref
def trigamma_inv(x):
    y=.5+1/x
    for _ in range(50):
        t=special.polygamma(1,y); d=t*(1-t/x)/special.polygamma(2,y); y+=d
        if -d/y<1e-8: break
    return y
def voom_limma(counts, eff, male, span=.5):
    y=np.log2((counts+.5)/(eff+1)*1e6); X=np.column_stack([~male,male]).astype(float); n,k=X.shape
    B=y@X@np.linalg.inv(X.T@X); fit=B@X.T; s=np.sqrt(((y-fit)**2).sum(1)/(n-k))
    sx=y.mean(1)+np.mean(np.log2(eff+1))-np.log2(1e6); sy=np.sqrt(s)
    nz=counts.sum(1)>0
    l=lowess(sy[nz],sx[nz],frac=span,it=3,delta=.01*(sx.max()-sx.min()))
    ux,ix=np.unique(l[:,0],return_index=True); f=lambda z: np.interp(z,ux,l[ix,1])
    cnt=2**fit*(eff+1)/1e6; w=f(np.log2(cnt))**-4
    g=[~male,male]; m=[];iw=[]; rss=0
    for q in g:
        W=w[:,q]; mu=(W*y[:,q]).sum(1)/W.sum(1); m.append(mu); iw.append(1/W.sum(1)); rss=rss+(W*(y[:,q]-mu[:,None])**2).sum(1)
    df=n-k; s2=rss/df; lfc=m[1]-m[0]; su=np.sqrt(iw[0]+iw[1])
    s2c=np.maximum(s2,1e-5*np.median(s2)); z=np.log(s2c); e=z-special.digamma(df/2)+np.log(df/2); em=e.mean(); ev=((e-em)**2).sum()/(len(e)-1)-special.polygamma(1,df/2)
    d0=2*trigamma_inv(ev); s0=np.exp(em+special.digamma(d0/2)-np.log(d0/2))
    sp=(df*s2+d0*s0)/(df+d0); dt=min(df+d0,df*len(s2)); t=lfc/np.sqrt(sp)/su; p=2*stats.t.sf(abs(t),dt)
    return dict(logfc=lfc,p=p,fdr=stats.false_discovery_control(p),t=t,d0=d0,s02=s0,y=y)
E
cat > s/e.py <<'E'
import sys; sys.path.insert(0,'s'); from lm import *; import pandas as pd
d=pd.read_pickle('w/d.pkl'); S=[f'sFST{i}' for i in range(1,7)]+[f'sMST{i}' for i in range(1,7)]
R=d[[s+'.rawCount' for s in S]].to_numpy(float); N=d[[s+'.normalizedCPM' for s in S]].to_numpy(float)
fc,p,q=[d[c].to_numpy(float) for c in ['log2FC.MvsF','pvalue.MvsF','FDRp.MvsF']]
eff=(R*N).sum(0)/(N*N).sum(0)*1e6; male=np.arange(12)>=6; L=R.sum(0)
nf,ref=tmm(R); print(ref,'tmm12',nf); imp=eff/L; print('implied',imp); print('diff',nf-imp, abs(nf-imp).max()); print(((nf*L)/eff))
for nm,e in [('eff deposited',eff),('tmm12',nf*L),('no norm',L)]:
    r=voom_limma(R,e,male); print(nm,'d0',r['d0'],r['s02'],'fc maxdiff',abs(r['logfc']-fc).max(),'logp maxdiff',abs(np.log10(r['p'])-np.log10(p)).max(), np.median(abs(np.log10(r['p'])-np.log10(p))))
    for t in (.05,.2): print(t,((r['fdr']<t)&(r['logfc']>0)).sum(),((r['fdr']<t)&(r['logfc']<0)).sum())
    g=d.GeneId.str.split('|').str[1]; i=np.argsort(r['p'])[:24]
    print(pd.DataFrame(dict(g=g,c=d.Chromosome,fc=r['logfc'],dfc=fc,p=r['p'],dp=p,fdr=r['fdr'],dq=q)).iloc[i].to_string())
E
time python s/e.py
```

```
7 tmm12 [0.91476345 0.98407587 1.00455485 1.07324823 0.97597965 0.98409562
 0.97201501 0.99495771 1.01887381 1.06914587 0.98491531 1.03389603]
implied [0.92595104 0.98332065 1.01514488 1.09093854 0.96687032 0.97414173
 0.96077012 0.99836029 1.01236636 1.07386778 0.98828386 1.02488996]
diff [-0.01118758  0.00075522 -0.01059003 -0.01769031  0.00910934  0.00995389
  0.01124489 -0.00340258  0.00650745 -0.00472191 -0.00336855  0.00900608] 0.017690313549499237
[0.98791774 1.00076804 0.98956796 0.98378432 1.00942147 1.01021811
 1.01170404 0.99659183 1.00642796 0.99560289 0.99659151 1.00878736]
eff deposited d0 4.559781825278235 0.8883348767768443 fc maxdiff 4.715177533753945e-06 logp maxdiff 9.657885255087706e-06 1.162443198430077e-06
0.05 9 12
0.2 34 70
                g   c         fc        dfc             p            dp           fdr            dq
0             Uty   Y  10.563721  10.563720  8.976459e-17  8.976450e-17  1.762797e-12  1.762795e-12
1         Gm27520   X  -7.412266  -7.412266  1.844905e-16  1.844904e-16  1.811512e-12  1.811511e-12
2         Gm29650   Y   7.326420   7.326420  3.692501e-16  3.692504e-16  2.417111e-12  2.417113e-12
3           Kdm5d   Y  10.485411  10.485410  2.423511e-15  2.423493e-15  1.189823e-11  1.189814e-11
4         Eif2s3y   Y  11.159019  11.159020  7.137173e-15  7.137199e-15  2.803196e-11  2.803206e-11
5           Ddx3y   Y  12.057195  12.057200  1.842678e-14  1.842677e-14  5.556334e-11  5.556326e-11
6            Xist   X  -9.492681  -9.492681  1.980565e-14  1.980562e-14  5.556334e-11  5.556326e-11
7            Tsix   X  -8.296293  -8.296294  3.877016e-11  3.877013e-11  9.517104e-08  9.517097e-08
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/f.py <<'E'
import sys; sys.path.insert(0,'s'); from lm import *; import pandas as pd, itertools, openpyxl, io
from rd import rd
d=pd.read_pickle('w/d.pkl'); S=[f'sFST{i}' for i in range(1,7)]+[f'sMST{i}' for i in range(1,7)]
R=d[[s+'.rawCount' for s in S]].to_numpy(float); N=d[[s+'.normalizedCPM' for s in S]].to_numpy(float)
eff=(R*N).sum(0)/(N*N).sum(0)*1e6; g=d.GeneId.str.split('|').str[1].to_numpy(); male=np.arange(12)>=6
L=R.sum(0)
print('ref sens', [round(abs(tmm(R,ref=r)[0]-eff/L).max(),4) for r in range(12)])
print('Sry' in set(g), [x for x in g if x.lower().startswith('sry')])
# ranks
pr=2*eff/eff.mean(); lc=np.log2((R+pr)/(eff+2*pr)*1e6)
for nm,V in [('meanCPM',N),('logCPM',lc)]:
    rk={}
    for sx,m in [('F',~male),('M',male)]:
        v=V[:,m].mean(1); rk[sx]=pd.Series(v).rank(ascending=False).to_numpy()
    print(nm,'overlap',((rk['F']<=100)&(rk['M']<=100)).sum())
    for q in 'Th Ddc Gch1 Dbh Slc18a2 Slc6a2 Maoa Npy Ngfr Ntrk1 Actb Tubb3 Gapdh'.split():
        i=np.where(g==q)[0]; print(q,len(i),[(int(rk['F'][k]),int(rk['M'][k]),round(d['log2FC.MvsF'][k],3),round(d['FDRp.MvsF'][k],3)) for k in i])
def mds(y,top):
    n=y.shape[1]; D=np.zeros((n,n))
    for i,j in itertools.combinations(range(n),2):
        s=np.sort((y[:,i]-y[:,j])**2)[::-1][:top]; D[i,j]=D[j,i]=np.sqrt(s.mean())
    A=-.5*D**2; J=np.eye(n)-1/n; w,v=np.linalg.eigh(J@A@J); o=np.argsort(w)[::-1]; return v[:,o[:3]]*np.sqrt(w[o[:3]]), w[o]
from scipy.optimize import linprog
for nm,y in [('edgeR logCPM',lc),('voom',np.log2((R+.5)/(eff+1)*1e6))]:
  for top in (500,len(y)):
    P,w=mds(y,top); s=np.where(male,1,-1)
    A=-(s[:,None]*np.column_stack([P[:,:2],np.ones(12)])); ok=linprog([0,0,0],A_ub=A,b_ub=-np.ones(12),bounds=[(None,None)]*3).status==0
    print(nm,top,'separable',ok); print(np.round(P[:,:2].T,2)); print('var', (w[:3]/w[w>0].sum()).round(2))
cp=R/ (eff/eff.mean())
for q in 'Ret Enc1 Ptger3 Ltk Slc18a1 Npy2r'.split():
    i=np.where(g==q)[0][0]; t=stats.ttest_ind(N[i,male],N[i,~male]); print(q,N[i,male].mean().round(2),N[i,~male].mean().round(2),t.pvalue, 'limma',d['pvalue.MvsF'][i],d['FDRp.MvsF'][i], 'log t',stats.ttest_ind(lc[i,male],lc[i,~male]).pvalue)
for q in 'Slc18a1 Ntrk3 Kcna2 Ntng1 Tcfl5 Ret Kcnn4 Th Kcna1'.split():
    for i in np.where(g==q)[0]: print(q,d['log2FC.MvsF'][i],d['pvalue.MvsF'][i],d['FDRp.MvsF'][i])
wb=openpyxl.load_workbook(io.BytesIO(rd('files/derivative/Neurochem_data_individual_mice.xlsx')),data_only=True)
rows=[]
cols={'Mouse atria':{'mg':3,'DHPG/NE':4,'DHPG':5,'NE':6,'ACh':7},'Mouse Stellate':{'DHPG':5,'NE':6,'DOPAC':7,'DA':8,'ACh':9},'mouse L-R ventricle':{'mg':3,'ratio':5,'DHPG':6,'NE':7,'ACh':8}}
for ws in wb:
    for r in range(5,ws.max_row+1):
        a,b=ws.cell(r,1).value,ws.cell(r,2).value
        if not a or 'Mouse ' not in str(a): continue
        for k,c in cols[ws.title].items():
            cell=ws.cell(r,c); red=cell.font.color is not None and cell.font.color.type=='rgb' and cell.font.color.rgb in('FFC00000','FF9C0006','FFFF0000')
            rows.append((ws.title,a.split()[0],int(a.split()[-1]),b.split()[0],b.split()[1],k,cell.value,red))
n=pd.DataFrame(rows,columns='sheet sex mouse side tissue what v red'.split()); n['v']=pd.to_numeric(n.v,errors='coerce'); n.to_pickle('w/n.pkl')
q=n[n.what.isin(['NE','DHPG','ACh','DOPAC','DA'])]
for (ti,si,w),h in q.groupby(['tissue','side','what'],sort=False):
    for lab,hh in [('all',h),('noRed',h[~h.red])]:
        if lab=='noRed' and not h.red.any(): continue
        a=hh[hh.sex=='Male'].v.dropna();b=hh[hh.sex=='Female'].v.dropna()
        if len(a)<2: continue
        print(ti,si,w,lab,'M %.2f±%.2f n%d  F %.2f±%.2f n%d p=%.4f'%(a.mean(),a.std(),len(a),b.mean(),b.std(),len(b),stats.ttest_ind(a,b).pvalue))
E
python s/f.py
```

```
ref sens [np.float64(0.0142), np.float64(0.0216), np.float64(0.0134), np.float64(0.014), np.float64(0.0146), np.float64(0.012), np.float64(0.0113), np.float64(0.0177), np.float64(0.0213), np.float64(0.0203), np.float64(0.0003), np.float64(0.0086)]
False []
meanCPM overlap 94
Th 1 [(24, 22, 0.066, 0.856)]
Ddc 1 [(47, 33, 0.186, 0.385)]
Gch1 1 [(332, 260, 0.202, 0.625)]
Dbh 1 [(12, 9, -0.037, 0.874)]
Slc18a2 1 [(59, 53, 0.12, 0.531)]
Slc6a2 1 [(6, 5, 0.056, 0.856)]
Maoa 1 [(36, 37, -0.026, 0.954)]
Npy 1 [(155, 134, 0.138, 0.792)]
Ngfr 1 [(61, 51, 0.232, 0.318)]
Ntrk1 1 [(94, 90, 0.054, 0.803)]
Actb 1 [(20, 18, 0.091, 0.591)]
Tubb3 1 [(21, 19, 0.107, 0.645)]
Gapdh 1 [(183, 179, 0.053, 0.843)]
logCPM overlap 94
Th 1 [(23, 22, 0.066, 0.856)]
Ddc 1 [(44, 33, 0.186, 0.385)]
Gch1 1 [(329, 264, 0.202, 0.625)]
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/g.py <<'E'
import pandas as pd,numpy as np,itertools
from scipy import stats
n=pd.read_pickle('w/n.pkl')
w=n.pivot_table(index=['tissue','side','sex','mouse'],columns='what',values='v',aggfunc='first').reset_index()
w['id']=w.sex.str[0]+w.mouse.astype(str)+' '+w.side+' '+w.tissue
w['mg']=w.mg
for c in ['NE','DHPG','ACh']: w[c+'_amt']=w[c]*w.mg.where(w.tissue!='Stellate',1)
w['r1']=np.where(w.tissue=='Stellate',w.DOPAC/w.DA,w.DHPG/w.NE)
for t,h in [('st',w[w.tissue=='Stellate']),('heart',w[w.tissue!='Stellate'])]:
    prs=[]
    for a,b in itertools.combinations(h.index,2):
        x,y=w.loc[a],w.loc[b]; e=abs(x.r1/y.r1-1); prs.append((e,x.id,y.id,x.NE_amt/y.NE_amt,(x.DOPAC/y.DOPAC if t=='st' else x.DHPG_amt/y.DHPG_amt),(x.DA/y.DA if t=='st' else np.nan),x.ACh_amt/y.ACh_amt, x.mg,y.mg))
    prs.sort(key=lambda z:z[0]); print(t); [print(p) for p in prs[:9]]
q=n[n.what.isin(['NE','DHPG','ACh'])&(n.tissue!='Stellate')]
def g(ti,si,sx,wh,ex): 
    h=w[(w.tissue==ti)&(w.side==si)&(w.sex==sx)].set_index('mouse')[wh].copy()
    if ti=='Atria' and si=='Right' and ex!='A':
        if wh=='DHPG' and sx=='Male':h[3]=np.nan
        if wh=='DHPG' and sx=='Female':h[[3,4]]=np.nan
        if ex=='C' and sx=='Male': h[3]=np.nan
    return h
T=lambda a,b: stats.ttest_ind(a.dropna(),b.dropna()).pvalue
def P(a,b):
    k=a.notna()&b.notna(); return stats.ttest_rel(a[k],b[k]).pvalue
for ex in 'ABC':
    print('==',ex)
    for wh in ['NE','DHPG','ACh']:
        a,b=g('Atria','Right','Male',wh,ex),g('Atria','Right','Female',wh,ex); print('RA',wh,a.mean().round(2),a.std().round(2),b.mean().round(2),b.std().round(2),T(a,b))
    r,l=g('Atria','Right','Female','DHPG',ex),g('Atria','Left','Female','DHPG',ex); print('RvL F',r.mean(),l.mean(),T(r,l),P(r,l))
    for sx in ['Male','Female']:
        R={(t,s):g(t,s,sx,'DHPG',ex)/g(t,s,sx,'NE',ex) for t in ['Atria','Ventricle'] for s in ['Right','Left']}
        cat=lambda t: pd.concat([R[t,'Right'],R[t,'Left']],keys=['R','L'])
        av=lambda t: pd.concat([R[t,'Right'],R[t,'Left']],axis=1).mean(axis=1)
        print(sx,'pooled',cat('Atria').mean().round(3),cat('Ventricle').mean().round(3),T(cat('Atria'),cat('Ventricle')),P(cat('Atria'),cat('Ventricle')),'mean',T(av('Atria'),av('Ventricle')),P(av('Atria'),av('Ventricle')),'R',T(R['Atria','Right'],R['Ventricle','Right']),P(R['Atria','Right'],R['Ventricle','Right']),'L',T(R['Atria','Left'],R['Ventricle','Left']),P(R['Atria','Left'],R['Ventricle','Left']))
    for wh in ['NE','DHPG','ACh']:
        o=[]
        for sx in ['Male','Female']:
            r,l=g('Atria','Right',sx,wh,ex),g('Atria','Left',sx,wh,ex); mr,ml=g('Atria','Right',sx,'mg','A'),g('Atria','Left',sx,'mg','A')
            o.append((pd.concat([r,l]),pd.concat([r,l],axis=1).mean(axis=1),(r*mr+l*ml)/(mr+ml)))
        print('comb',wh,[(round(o[0][k].mean(),2),round(o[1][k].mean(),2),round(T(o[0][k],o[1][k]),4)) for k in range(3)])
print('stellate')
st=w[w.tissue=='Stellate']
for sx in ['Male','Female']:
    for wh in ['NE','ACh','DA','DOPAC']:
        r,l=[st[(st.sex==sx)&(st.side==s)].set_index('mouse')[wh] for s in ['Right','Left']]; print(sx,wh,'R-L unp',round(T(r,l),3),'paired',round(P(r,l),3), 'noM4',round(T(r,l.drop(4)),3) if (sx,wh)==('Male','NE') else '')
a=st[(st.sex=='Male')&(st.side=='Left')&(st.mouse!=4)].NE;print(a.mean(),a.std(),T(a,st[(st.sex=='Female')&(st.side=='Left')].NE))
E
python s/g.py
```

```
st
(np.float64(1.1102230246251565e-16), 'F5 Left Stellate', 'F5 Right Stellate', np.float64(0.9940625755419535), np.float64(0.9940625755419533), np.float64(0.9940625755419537), np.float64(1.0898123324396782), np.float64(nan), np.float64(nan))
(np.float64(2.220446049250313e-16), 'F3 Left Stellate', 'F3 Right Stellate', np.float64(0.9973348872007425), np.float64(0.9973348872007425), np.float64(0.9973348872007423), np.float64(1.0464285714285713), np.float64(nan), np.float64(nan))
(np.float64(0.0008672353703926827), 'F5 Left Stellate', 'M3 Right Stellate', np.float64(1.2160146228316941), np.float64(1.0808217234337096), np.float64(1.0798852087846877), np.float64(1.2044444444444442), np.float64(nan), np.float64(nan))
(np.float64(0.0008672353703929048), 'F5 Right Stellate', 'M3 Right Stellate', np.float64(1.2232777420161245), np.float64(1.08727735056765), np.float64(1.0863352422214914), np.float64(1.105185185185185), np.float64(nan), np.float64(nan))
(np.float64(0.005068927820009672), 'F1 Left Stellate', 'F4 Left Stellate', np.float64(1.1333536511453743), np.float64(1.2867679453816716), np.float64(1.2933237099151387), np.float64(0.9965156794425087), np.float64(nan), np.float64(nan))
(np.float64(0.012413560822292391), 'M1 Left Stellate', 'F4 Right Stellate', np.float64(1.109421156487901), np.float64(1.382911168417842), np.float64(1.3659548053609907), np.float64(1.121311475409836), np.float64(nan), np.float64(nan))
(np.float64(0.012477677777645635), 'M4 Left Stellate', 'M2 Right Stellate', np.float64(0.41485239423522224), np.float64(0.5247298053817684), np.float64(0.5313599435412237), np.float64(0.4702233250620348), np.float64(nan), np.float64(nan))
(np.float64(0.015679268787907708), 'F2 Left Stellate', 'F6 Right Stellate', np.float64(1.2420918946473452), np.float64(1.3600670615668615), np.float64(1.3390714011421534), np.float64(1.1812500000000001), np.float64(nan), np.float64(nan))
(np.float64(0.019213586589671205), 'M1 Left Stellate', 'M1 Right Stellate', np.float64(1.0001
[... 51 more lines not kept]
```

**Agent**

Results are settled. Four pairs of samples share one catecholamine measurement, and that goes in as a critical finding. Next I'm checking the entry conventions before writing the notebook.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat_minor'],len(n['cells']))
for c in n['cells'][:7]+n['cells'][-3:]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
head -40 entries/fouke-2025/omr.py; sed -n '/^def check/,/^def _local_data/p' tools/entry.py; sed -n '/^def strip_conclusions/,/^def main/p' tools/entry.py; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -40; ls entries/*/ | grep -c . ; cat .gitignore | head -40
```

```
<persisted-output>
Output too large (42KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e197160f-4d2a-4bfc-87b8-872ab104b040/tool-results/bkeg0p9uo.txt

Preview (first 2KB):
Sat Dec 26 16:25:59 UTC 2026
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5 59
--- markdown {} 55a2264c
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
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/h.py <<'E'
from rd import *; import pypdf,re
for p in ['files/derivative/Mouse_RNA_Supplementary_Information.pdf','files/docs/Bayles_etal_mouse_stellate_transcriptome-supplement.SciRep_2018.pdf']:
    t='\n'.join(x.extract_text() for x in pypdf.PdfReader(io.BytesIO(rd(p))).pages); print(p,len(t)); 
    for k in ['ntolog','qPCR','Ct','weigh','unpaired','outlier','Panther']: print(k,[t[max(0,m.start()-80):m.start()+100].replace('\n',' ') for m in re.finditer(k,t)][:4])
import tifffile
from PIL import Image
for f in ['Figure_3.tif','Figure_4.tif']:
    im=Image.open(io.BytesIO(rd('files/derivative/'+f))).convert('RGB'); im.thumbnail((1400,1400)); im.save('w/'+f[:8]+'.png'); print(im.size)
E
python s/h.py
```

```
files/derivative/Mouse_RNA_Supplementary_Information.pdf 2537
ntolog []
qPCR ['e neuronal population subtypes as defined  by Furlan et al. (2016).   B) and C) qPCR confirmation of differential Ret expression in stellate and superior cervical ganglia  respecti']
Ct []
weigh []
unpaired []
outlier []
Panther []
files/docs/Bayles_etal_mouse_stellate_transcriptome-supplement.SciRep_2018.pdf 46184
ntolog ['99).  25. Mi, H. et al. PANTHER version 11: expanded annotation data from Gene Ontology and Reactome pathways, and data analysis tool  enhancements. Nucleic acids research 45, D183']
qPCR ['d Prism v6.  Binary comparisons between males and females for individual genes (qPCR) were performed using Student’s  t-tests. Data availability. The datasets generated during and/', 'een sequenced. Despite small fold differences detected by RNAseq, expression by qPCR was highly  consistent with RNAseq data. While Th expression relative to Gapdh served as an eff', 'ignificantly different between the  sexes. Bold; Genes of interest confirmed by qPCR. Figure 3. qPCR quantification of selected genes of interest in the stellate ganglion: Relative', 'ferent between the  sexes. Bold; Genes of interest confirmed by qPCR. Figure 3. qPCR quantification of selected genes of interest in the stellate ganglion: Relative gene expression']
Ct []
weigh ['transformed to log-counts per mil- lion with associated observational precision weights using voom19 method. Gene-wise linear models comparing  the sexes were employed for differen', 'hydroxybenzylamine (1.0 µM) internal standard. Ganglia were homogenized without weighing.   Atria were weighed and added directly to the homogenization buffer. Ventricles were pulv', ' µM) internal standard. Ganglia were homogenized without weighing.   Atria were weighed and added directly to the homogenization buffer. Ventricles were pulverized using a mortar  ', 'fer. Ventricles were pulverized using a mortar  and pestle on dry ice, prior to weighing and homogenizat
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e197160f-4d2a-4bfc-87b8-872ab104b040/tool-results/bkeg0p9uo.txt; tail -c +2000 $F | head -c 28500
```

```
ard-faster-than-static | with inputs | tested |
| fig1d-dc-no-modulation | with inputs | tested |
| fig1d-dc-faster-oblique | with inputs | tested |
| fig1g-follow-direction | with inputs | tested |
| fig1h-zf-higher-angular-acceleration | with inputs | tested |
| figs1e-dc-respond-less-monocular | with inputs | tested |
| fig1c-continuous-vs-bouts | dandiset | tested |
| fig1cef-representative-values | dandiset | blocked: the representative fish and trials cannot be identified |
| fig2d, fig2g, fig2h, fig2k, fig2l (imaging) | dandiset | blocked: data missing |
| fig3e, fig3cd (head-fixed tail tracking) | dandiset | blocked: data missing 
--- code {} c21bb632
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e197160f-4d2a-4bfc-87b8-872ab104b040/tool-results/bkeg0p9uo.txt; tail -c +30500 $F | head -c 12500
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/Figure_3.png"
}
```

```
ooks, as for an outcome. From
            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
            shown, tag = f.get("notebook"), f.get("output")
            if bool(shown) != bool(tag):
                report.error(where, f"finding {n}: give the notebook that shows it and its cell together "
                                    f"(`notebook` and `output`)")
            if (version and int(version[1]) >= 19 and about == "data" and f.get("severity") in ("critical", "major")
                    and not shown):
                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
                if shown not in listed:
                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif shown in present and tag:
                    cells = nbformat.read(entry_dir / shown, as_version=4).cells
                    if not any(tag in c.metadata.get("tags", []) for c in cells):
                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
[... 190 more lines not kept]
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
mkdir -p executed/tmp && cp $TMPDIR/w/Figure_3.png $TMPDIR/w/Figure_4.png executed/tmp/ && ls -la executed/tmp
```

```
total 280
drwxr-xr-x 2 runner runner   4096 Dec 26 16:26 .
drwxr-xr-x 3 runner runner   4096 Dec 26 16:26 ..
-rw-r--r-- 1 runner runner 139388 Dec 26 16:26 Figure_3.png
-rw-r--r-- 1 runner runner 133104 Dec 26 16:26 Figure_4.png
```

**Agent calls Read**

```json
{
 "file_path": "executed/tmp/Figure_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "executed/tmp/Figure_4.png"
}
```

Result: no output.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/1fc72a7127a63b65081239fdba9ed3b8/dataviz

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
rm -r executed/tmp; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/bayles-2018.yaml'))
for x in c['claims']: print(x['id'],x.get('data','dataset'),len(x['expected']) if isinstance(x.get('expected'),list) else '')
print(len(c['claims']))
E
sed -n '/^EMBEDDED\|^READS_A\|^LOCAL_PATH\|^LONG_LIT\|^MAX_LIT/p' tools/entry.py; ls attempts | grep bayles
```

```
body-weight-sex dataset 2
rnaseq-depth-and-mapping dataset 3
gene-filter-counts dataset 2
figs1-scg-normalization dataset 
fig1-sympathetic-genes-high dataset 
noradrenergic-genes-no-sex-difference dataset 
top100-genes-same-in-sexes dataset 
expression-matches-younger-mice with_inputs 
sry-not-detected dataset 
fig2-mds-separates-sexes dataset 
de-counts-fdr05 dataset 2
de-counts-fdr20 dataset 2
table3-gene-list dataset 19
table3-sex-chromosomes-and-autosomes dataset 2
top8-largest-fold dataset 
no-pathway-enrichment with_inputs 
fig3-qpcr-higher-in-females dataset 
fig3-qpcr-higher-in-males dataset 
fig3-th-no-sex-difference dataset 
discussion-tcfl5-twofold-male dataset 
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -24
mkdir -p entries/bayles-2018; cat > entries/bayles-2018/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
pypdf
python-docx
requests
scipy
statsmodels
E
cat > entries/bayles-2018/entry.yaml <<'E'
schema_version: 1
name: bayles-2018
type: reproduction
title: Transcriptome and neurochemistry of the mouse stellate ganglia by sex (Bayles et al. 2018)
description: Tests the findings of Bayles et al. (2018) on SPARC dataset 208, which holds the gene
  counts, normalized expression and differential expression table of 12 left stellate ganglia and the
  neurotransmitter values of 12 other mice. It repeats the TMM, voom and limma analysis from the raw
  counts, the ranking and scaling of the expression profiles, and the comparisons of the cardiac and
  ganglionic neurochemistry. The qPCR values and body weights are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_bayles_2018.ipynb
  title: Reproducing Bayles et al. (2018) from SPARC dataset 208
  runtime_minutes: 1
helpers:
- stellate.py
related:
- id: sparc:208/4
  relation: uses_data
- id: doi:10.1038/s41598-018-27306-3
  relation: reproduces
E
cat > entries/bayles-2018/stellate.py <<'E'
"""Loading and measures for SPARC dataset 208, version 4 (doi:10.26275/etae-2vnq).

Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
doi:10.1038/s41598-018-27306-3.

Files are read from the public S3 bucket at the object versions listed in the manifest of version 4,
and checked against the manifest's SHA-256. Nothing is written to disk.

Where the methods come from:

- `low_count`: Methods, Bioinformatics, paragraph 1 (no more than 0.2 CPM in at least 7 of 12 samples).
- `tmm`: Methods, Bioinformatics, paragraph 2, names TMM. This is edgeR's calcNormFactors with its
  defaults (reference sample by upper quartile, 30% trim of M, 5% trim of A, factors with product 1).
- `voom_limma`: Methods, Bioinformatics, paragraph 2, names voom and limma with empirical Bayes
  moderation. This is limma's voom (lowess span 0.5, 3 iterations), lmFit with one coefficient per
  sex, contrasts.fit and eBayes, all with their defaults. It is a port, checked in the notebook against
  the p-value the authors deposited for every gene.
- False discovery rate: Benjamini and Hochberg. The dataset's report, DiffExp_Gender.pdf, section 2.3,
  names it.
- `log_cpm`: edgeR's cpm(log=TRUE, prior.count=2), the log-CPM limma's plotMDS computes from counts.
  A standard choice; the notebook also shows voom's log-CPM.
- `mds`: limma's plotMDS. The number of genes is a reading named in the claims file.
- `OUTLIER_COLORS`: the red font colours of the neurochemistry workbook, whose sheet 'Mouse atria' says
  "RED text = outlier".
"""

from __future__ import annotations

import base64
import hashlib
import io
import itertools

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import special, stats
from statsmodels.nonparametric.smoothers_lowess import lowess

DATASET_ID, DATASET_VERSION = "208", "4"
BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com"
MANIFEST_VERSION = "mijmgTUlDtq8m_vhF.az3sqbLOk7UOfD"
TRANSCRIPTOME = "files/derivative/Mouse_transcriptome_data.xlsx"
NEUROCHEMISTRY = "files/derivative/Neurochem_data_individual_mice.xlsx"
REPORT = "files/derivative/DiffExp_Gender.pdf"
SAMPLES = [f"sFST{i}" for i in range(1, 7)] + [f"sMST{i}" for i in range(1, 7)]
MALE = np.array([s.startswith("sMST") for s in SAMPLES])
OUTLIER_COLORS = {"FFC00000", "FF9C0006", "FFFF0000"}
_files: dict = {}
_manifest: dict = {}


def manifest() -> dict:
    """Path to manifest entry, for every file of version 4."""
    if not _manifest:
        url = f"{BUCKET}/{DATASET_ID}/manifest.json?versionId={MANIFEST_VERSION}"
        import json
        with fsspec.open(url, block_size=2**20) as f:
            _manifest.update({e["path"]: e for e in json.loads(f.read())["files"]})
    return _manifest


def read(path: str) -> io.BytesIO:
    """One file of the pinned version, in memory, checked against its SHA-256."""
    if path not in _files:
        entry = manifest()[path]
        with fsspec.open(f"{BUCKET}/{DATASET_ID}/{path}?versionId={entry['s3VersionId']}", block_size=2**20) as f:
            data = f.read()
        if base64.b64encode(hashlib.sha256(data).digest()).decode() != entry["sha256"]:
            raise ValueError(f"checksum of {path} differs from the manifest")
        _files[path] = data
    return io.BytesIO(_files[path])


def sha256_hex(path: str) -> str:
    return hashlib.sha256(read(path).getvalue()).hexdigest()


# --- expression ---------------------------------------------------------------

def load_expression() -> pd.DataFrame:
    """Sheet 1: one row per retained gene, with `gene` (symbol) and `ensembl` added."""
    d = pd.read_excel(read(TRANSCRIPTOME), sheet_name="Sheet 1 Expression Data")
    d[["ensembl", "gene"]] = d.GeneId.str.split("|", n=1, expand=True)
    d["Chromosome"] = d.Chromosome.astype(str)
    return d


def raw_counts(d: pd.DataFrame) -> np.ndarray:
    return d[[f"{s}.rawCount" for s in SAMPLES]].to_numpy(float)


def deposited_cpm(d: pd.DataFrame) -> np.ndarray:
    return d[[f"{s}.normalizedCPM" for s in SAMPLES]].to_numpy(float)


def effective_library_sizes(counts: np.ndarray, cpm: np.ndarray) -> np.ndarray:
    """Library size times TMM factor of each sample, from normalized CPM = count / size * 1e6."""
    return (counts * cpm).sum(0) / (cpm * cpm).sum(0) * 1e6


def low_count(counts: np.ndarray, cpm: float = 0.2, samples: int = 7) -> np.ndarray:
    """Genes the paper's filter removes, with CPM from raw library sizes."""
    return (counts / counts.sum(0) * 1e6 <= cpm).sum(1) >= samples


def tmm(counts: np.ndarray, ref: int | None = None) -> np.ndarray:
    """edgeR's TMM normalization factors."""
    counts = counts[counts.sum(1) > 0]
    lib, n = counts.sum(0), counts.shape[1]
    if ref is None:
        upper = np.quantile(counts, 0.75, axis=0) / lib
        ref = int(np.argmin(np.abs(upper - upper.mean())))
    factors = np.ones(n)
    r, nr = counts[:, ref], lib[ref]
    for j in range(n):
        if j == ref:
            continue
        o, no = counts[:, j], lib[j]
        with np.errstate(divide="ignore", invalid="ignore"):
            m = np.log2((o / no) / (r / nr))
            a = (np.log2(o / no) + np.log2(r / nr)) / 2
            v = (no - o) / no / o + (nr - r) / nr / r
        ok = np.isfinite(m) & np.isfinite(a)
        m, a, v = m[ok], a[ok], v[ok]
        k = len(m)
        lo_m, lo_a = np.floor(k * 0.3) + 1, np.floor(k * 0.05) + 1
        rm, ra = stats.rankdata(m), stats.rankdata(a)
        keep = (rm >= lo_m) & (rm <= k + 1 - lo_m) & (ra >= lo_a) & (ra <= k + 1 - lo_a)
        factors[j] = 2 ** (np.sum(m[keep] / v[keep]) / np.sum(1 / v[keep]))
    return factors / np.exp(np.log(factors).mean())


def _trigamma_inverse(x: float) -> float:
    y = 0.5 + 1 / x
    for _ in range(50):
        t = special.polygamma(1, y)
        step = t * (1 - t / x) / special.polygamma(2, y)
        y += step
        if -step / y < 1e-8:
            break
    return float(y)


def voom_limma(counts: np.ndarray, eff: np.ndarray, male: np.ndarray = MALE) -> pd.DataFrame:
    """limma-voom, males against females: log2FC (positive is higher in males), p and FDR per gene."""
    y = np.log2((counts + 0.5) / (eff + 1) * 1e6)
    groups = [~male, male]
    n = len(male)
    fit = np.empty_like(y)
    for g in groups:
        fit[:, g] = y[:, g].mean(1, keepdims=True)
    sd = np.sqrt(((y - fit) ** 2).sum(1) / (n - 2))
    x = y.mean(1) + np.mean(np.log2(eff + 1)) - np.log2(1e6)
    trend = lowess(np.sqrt(sd), x, frac=0.5, it=3, delta=0.01 * np.ptp(x))
    tx, first = np.unique(trend[:, 0], return_index=True)
    w = np.interp(np.log2(2**fit * (eff + 1) / 1e6), tx, trend[first, 1]) ** -4

    means, inverse, rss = [], [], 0
    for g in groups:
        wg = w[:, g]
        mean = (wg * y[:, g]).sum(1) / wg.sum(1)
        rss = rss + (wg * (y[:, g] - mean[:, None]) ** 2).sum(1)
        means.append(mean)
        inverse.append(1 / wg.sum(1))
    df = n - 2
    s2 = rss / df
    z = np.log(np.maximum(s2, 1e-5 * np.median(s2)))
    e = z - special.digamma(df / 2) + np.log(df / 2)
    spread = e.var(ddof=1) - special.polygamma(1, df / 2)
    d0 = 2 * _trigamma_inverse(spread)
    s0 = np.exp(e.mean() + special.digamma(d0 / 2) - np.log(d0 / 2))
    posterior = (df * s2 + d0 * s0) / (df + d0)
    log2fc = means[1] - means[0]
    t = log2fc / np.sqrt(posterior * (inverse[0] + inverse[1]))
    p = 2 * stats.t.sf(np.abs(t), min(df + d0, df * len(s2)))
    return pd.DataFrame({"log2FC": log2fc, "p": p, "fdr": stats.false_discovery_control(p)})


def log_cpm(counts: np.ndarray, eff: np.ndarray, prior: float = 2) -> np.ndarray:
    scaled = prior * eff / eff.mean()
    return np.log2((counts + scaled) / (eff + 2 * scaled) * 1e6)


def mds(y: np.ndarray, top: int) -> np.ndarray:
    """plotMDS: distances are the root mean square of the `top` largest log2 differences of each pair."""
    n = y.shape[1]
    d = np.zeros((n, n))
    for i, j in itertools.combinations(range(n), 2):
        d[i, j] = d[j, i] = np.sqrt(np.sort((y[:, i] - y[:, j]) ** 2)[-top:].mean())
    c = np.eye(n) - 1 / n
    values, vectors = np.linalg.eigh(-0.5 * c @ d**2 @ c)
    order = np.argsort(values)[::-1][:2]
    return vectors[:, order] * np.sqrt(values[order])


# --- neurochemistry -----------------------------------------------------------

# Column of each quantity, by sheet, as its two header rows give them (checked in the notebook).
_COLUMNS = {
    "Mouse atria": {"mg": 3, "DHPG": 5, "NE": 6, "ACh": 7},
    "Mouse Stellate": {"DHPG": 5, "NE": 6, "DOPAC": 7, "DA": 8, "ACh": 9},
    "mouse L-R ventricle": {"mg": 3, "DHPG": 6, "NE": 7, "ACh": 8},
}


def load_neurochemistry() -> pd.DataFrame:
    """One row per value: tissue, side, sex, mouse, what, value, entry (as written), red (marked outlier)."""
    book = openpyxl.load_workbook(read(NEUROCHEMISTRY), data_only=True)
    rows = []
    for sheet, columns in _COLUMNS.items():
        ws = book[sheet]
        for r in range(1, ws.max_row + 1):
            animal, sample = ws.cell(r, 1).value, ws.cell(r, 2).value
            if not (isinstance(animal, str) and " Mouse " in animal):
                continue
            sex, _, number = animal.split()
            side, tissue = sample.split()
            for what, c in columns.items():
                cell = ws.cell(r, c)
                color = cell.font.color
                rows.append({
                    "tissue": tissue, "side": side, "sex": sex, "mouse": int(number), "what": what,
                    "entry": cell.value, "cell": f"{sheet}!{cell.coordinate}",
                    "red": color is not None and color.type == "rgb" and color.rgb in OUTLIER_COLORS})
    d = pd.DataFrame(rows)
    d["value"] = pd.to_numeric(d.entry, errors="coerce")
    return d


READINGS = {
    "all": "all values present (note O6 of the claims file)",
    "marked": "without the values the workbook marks as outliers (used for the outcome)",
    "table1": "also without NE and ACh of male mouse 3 in the right atrium, as the means of Table 1 imply",
}


def values(d: pd.DataFrame, tissue: str, side: str, sex: str, what: str, reading: str = "marked") -> pd.Series:
    """One group's values, indexed by mouse; values left out under `reading` are missing."""
    g = d[(d.tissue == tissue) & (d.side == side) & (d.sex == sex) & (d.what == what)].set_index("mouse")
    v = g.value.copy()
    if reading != "all":
        v[g.red] = np.nan
    if reading == "table1" and (tissue, side, sex) == ("Atria", "Right", "Male") and what in ("NE", "ACh"):
        v[3] = np.nan
    return v


def t_unpaired(a: pd.Series, b: pd.Series) -> float:
    """Student's t-test, two-sided, equal variances."""
    return float(stats.ttest_ind(a.dropna(), b.dropna()).pvalue)


def t_paired(a: pd.Series, b: pd.Series) -> float:
    both = pd.concat([a, b], axis=1, keys=["a", "b"]).dropna()
    return float(stats.ttest_rel(both.a, both.b).pvalue)


def shared_measurements(d: pd.DataFrame, tolerance: float = 1e-9) -> pd.DataFrame:
    """Pairs of samples whose two catecholamine ratios agree to `tolerance`, so that one is a multiple of the other.

    Heart: DHPG/NE, compared as amounts (pmol/mg times mg). Stellate: DOPAC/DA and NE/DA, in pmol/ganglion.
    """
    w = d.pivot(index=["tissue", "side", "sex", "mouse"], columns="what", values="value").reset_index()
    out = []
    for heart in (False, True):
        g = w[(w.tissue != "Stellate") == heart]
        names = ["DHPG", "NE"] if heart else ["NE", "DOPAC", "DA"]
        for (_, a), (_, b) in itertools.combinations(g.iterrows(), 2):
            scale = [a[k] * (a.mg if heart else 1) / (b[k] * (b.mg if heart else 1)) for k in names]
            if np.ptp(scale) < tolerance:
                ach = a.ACh * (a.mg if heart else 1) / (b.ACh * (b.mg if heart else 1))
                name = lambda s: f"{s.sex} mouse {s.mouse}, {s.side} {s.tissue}"
                out.append({"sample 1": name(a), "sample 2": name(b), "compared": ", ".join(names),
                            "ratio 1/2": float(np.mean(scale)), "spread of ratios": float(np.ptp(scale)), "ACh ratio 1/2": ach})
    return pd.DataFrame(out)
E
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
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
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 4 more lines not kept]
```

**Agent**

The helper module is written. Next I'm writing the notebook, which has a data check, one cell per finding and one section per claim.

**Agent calls Bash**

```bash
sed -i 's/^import itertools$/import itertools\nimport json/; /^        import json$/d' entries/bayles-2018/stellate.py
cat > $TMPDIR/s/build.py <<'EOF'
import nbformat as nbf, yaml, sys, os
C=[]; claims={c['id']:c for c in yaml.safe_load(open('claims/bayles-2018.yaml'))['claims']}
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n'))
    if tags: c.metadata['tags']=list(tags)
    C.append(c)
def sec(i,extra=''):
    c=claims[i]; md(f"### {i}\n\n> {c['statement']}\n>\n> *{c['source']}*\n\n{extra}".rstrip())
def res(o,t): md(f"**Result: {o}.** {t}")
exec(open(os.environ['TMPDIR']+'/s/cells.py').read())
nb=nbf.v4.new_notebook(cells=C); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,'entries/bayles-2018/reproduce_bayles_2018.ipynb')
EOF
cat > $TMPDIR/s/cells.py <<'EOF'
BLOCK={'body-weight-sex':'data missing','rnaseq-depth-and-mapping':'too large (alignment of the raw reads)','expression-matches-younger-mice':'methods underspecified','no-pathway-enrichment':'methods underspecified','heart-no-dopamine-dopac':'data missing'}
for i in claims:
    if 'qpcr' in i or i.startswith('fig3') or i.startswith('fig4') or i in('discussion-tcfl5-twofold-male','slc18a1-ntrk3-similar-in-ganglia'): BLOCK[i]='data missing'
rows='\n'.join(f"| {i} | {'blocked: '+BLOCK[i] if i in BLOCK else 'tested'} |" for i in claims)
md(f"""
# Reproducing Bayles et al. (2018) from SPARC dataset 208

**Paper.** Bayles RG, Olivas A, Denfeld Q, Woodward WR, Fei SS, Gao L, Habecker BA (2018). Transcriptomic and
neurochemical analysis of the stellate ganglia in mice highlights sex differences. *Scientific Reports*.
[doi:10.1038/s41598-018-27306-3](https://doi.org/10.1038/s41598-018-27306-3). The claims file was written from the
version of record as served by Europe PMC (PMC5997635) and the Supplementary Information.

**Dataset.** [SPARC:208](https://sparc.science/datasets/208), version 4,
[doi:10.26275/etae-2vnq](https://doi.org/10.26275/etae-2vnq). The paper cites no version of it (its data statement names
SRA SRP130366 and the supplement), so the most recent published version is used. The data files are the same in all four
versions, as the checksums below show; versions differ in the metadata sheets.

**What the dataset holds.** Processed files only. For 12 left stellate ganglia (6 male, 6 female), the raw counts and
normalized CPM of the genes that passed the filter, with the authors' differential expression table. For 12 other mice,
the norepinephrine (NE), DHPG, acetylcholine (ACh), dopamine (DA) and DOPAC values of each sample. The authors' report of
the expression analysis (`DiffExp_Gender.pdf`). It does not hold per-animal qPCR values, body weights, or the
counts of the pooled SCG library.

**Outside inputs.** The Ensembl release 86 annotation, which the Methods name, for the number of genes. The run table of
SRA SRP130366, which the paper names, for the number of reads and the names of the libraries.

**Two choices that outcomes rest on.** (1) The neurochemistry workbook marks four cells in red and says "RED text =
outlier": three DHPG values of the right atrium and one ratio. The tests below leave the three values out. The claims file's
note O6, written without seeing the data, says to use all values present; every result is also shown that way, and where the
two differ the outcome is marked as assumed. (2) The paper does not name the test for the neurochemistry. The claims file
assumes Student's t-test, and the legend in the dataset's `Table_1_atria_ventricles.docx` says "unpaired t test".

No random numbers are drawn in this notebook.

| Claim | Status |
|---|---|
{rows}
""")
code('''
import io
import itertools
import re

import docx
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pandas as pd
import pypdf
import requests
from scipy import stats
from scipy.optimize import linprog

import stellate as st

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_colwidth", 60)
BLUE, ORANGE, INK, MUTED = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED,
                     "text.color": INK, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})

genes = st.load_expression()
raw, cpm = st.raw_counts(genes), st.deposited_cpm(genes)
eff = st.effective_library_sizes(raw, cpm)
neuro = st.load_neurochemistry()
used = [st.TRANSCRIPTOME, st.NEUROCHEMISTRY, st.REPORT, "files/derivative/Table_1_atria_ventricles.docx",
        "files/derivative/Table_3.docx", "files/derivative/manifest.xlsx", "files/subjects.xlsx", "files/samples.xlsx", "readme.md"]
print(f"SPARC dataset {st.DATASET_ID} version {st.DATASET_VERSION}; SHA-256 of each file read (checked against the manifest):")
for path in used:
    print(" ", st.sha256_hex(path), path)
''')
md("## Data check\n\nEach check of the description against the values is stated under its output.")
code('''
print("Files of the dataset:")
for path, e in sorted(st.manifest().items()):
    if path.startswith("files/"):
        print(f"  {e['size']:>9} {path}")
subjects = pd.read_excel(st.read("files/subjects.xlsx"))
print("\\nSubjects by group and sex:")
print(pd.crosstab(subjects["subject experimental group"], subjects.sex).to_string())
print("Ages in the subject table:", subjects.age.unique().tolist())

print("\\nExpression sheet:", len(genes), "genes;", genes.ensembl.nunique(), "distinct Ensembl ids; missing values:", int(genes.isna().sum().sum()))
print("Raw counts are whole numbers:", bool((raw % 1 == 0).all()), "; range", raw.min(), "to", raw.max())
print("Normalized CPM range", cpm.min(), "to", round(cpm.max(), 1))
print("Largest relative difference between normalized CPM and count / (library size x factor):",
      f"{np.nanmax(np.abs(raw / eff * 1e6 - cpm) / np.where(cpm > 0, cpm, np.nan)):.1e}")
sizes = pd.DataFrame({"library_millions": raw.sum(0) / 1e6, "factor": eff / raw.sum(0),
                      "Xist": raw[genes.gene == "Xist"][0], "Ddx3y": raw[genes.gene == "Ddx3y"][0]}, index=st.SAMPLES)
print(sizes.round(3).to_string())
print("Product of the 12 factors:", round(float(np.prod(sizes.factor)), 4))
print("Largest correlation between two samples' log2 CPM:",
      round(float(np.sort(np.corrcoef(np.log2(cpm + 1).T)[np.triu_indices(12, 1)])[-1]), 4))
''','sanity')
md("""
The table has six samples of each sex, whole-number counts and no missing values. Xist and Ddx3y confirm the sex of every
sample. The normalized CPM equal the counts divided by one effective library size per sample, so the authors' normalization
factors can be read back from the file. The report says these factors were computed with the pooled SCG library included.
The factors, taken on the library sizes of the retained genes, have a product near 1 over the 12 samples, as TMM factors have
over all samples used. No two samples hold the same profile. The subject table gives 19 weeks for every mouse, where the paper
says 16 to 19 weeks.
""")
code('''
book = openpyxl.load_workbook(st.read(st.NEUROCHEMISTRY), data_only=True)
for ws in book:
    print(ws.title, "header rows:")
    for r in (3, 4):
        print("  ", [c.value for c in ws[r]][:9])
print("\\nNumber of values, and range, by tissue, side and sex (units: pmol/mg in the heart, pmol/ganglion in the stellate):")
table = neuro[neuro.what != "mg"].groupby(["tissue", "what", "side", "sex"]).value.agg(["count", "min", "median", "max"])
print(table.round(3).to_string())
print("\\nEntries that are not numbers:")
print(neuro[neuro.value.isna()].assign(entry=lambda d: d.entry.astype(str)).groupby(["tissue", "side", "what", "entry"]).size().to_string())
print("\\nTissue weights (mg):")
print(neuro[neuro.what == "mg"].groupby(["tissue", "side"]).value.agg(["count", "min", "max"]).round(2).to_string())
print("\\nCells marked in red:")
print(neuro[neuro.red][["cell", "tissue", "side", "sex", "mouse", "what", "value"]].to_string(index=False))
print("Note in the sheet:", [c.value for row in book["Mouse atria"].iter_rows() for c in row if isinstance(c.value, str) and "outlier" in c.value])
''','sanity')
md("""
There are six mice of each sex, with every chamber and both ganglia. The right ventricle of female mouse 1 has no tissue weight,
so its values are division errors, and male mouse 4 has no right stellate ACh. The marked DHPG values (28 to 114 pmol/mg)
are far from the others (2.2 to 8.1 in the same chamber).
""")
code('''
versions = {}
for v in range(1, 5):
    reply = requests.get(f"https://api.pennsieve.io/discover/datasets/{st.DATASET_ID}/versions/{v}/files/browse",
                         params={"path": "files/derivative", "limit": 100}, timeout=60)
    reply.raise_for_status()
    versions[v] = {f["sha256"] for f in reply.json()["files"] if f.get("sha256")}
for path in [st.TRANSCRIPTOME, st.NEUROCHEMISTRY, st.REPORT, "files/derivative/Table_1_atria_ventricles.docx", "files/derivative/Table_3.docx"]:
    print(path.split("/")[-1], "has the same checksum in versions", [v for v in versions if st.manifest()[path]["sha256"] in versions[v]])
''','sanity')
md("The files the analysis uses are the same in all four versions, so what is found in them holds for each.")

md("### Problems found in the data")
code('''
# Samples whose catecholamine values are exact multiples of another sample's.
pairs = st.shared_measurements(neuro)
for _, p in pairs.iterrows():
    print(f"{p['sample 1']}  and  {p['sample 2']}\\n    {p.compared}: ratio {p['ratio 1/2']:.6f} for each (spread {p['spread of ratios']:.0e}); ACh ratio {p['ACh ratio 1/2']:.3f}")
print("\\nThe values (heart as amounts, pmol/mg times mg; stellate in pmol/ganglion):")
wide = neuro.pivot(index=["tissue", "side", "sex", "mouse"], columns="what", values="value")
heart = wide.index.get_level_values("tissue") != "Stellate"
for c in ["NE", "DHPG", "ACh"]:
    wide.loc[heart, c] = wide.loc[heart, c] * wide.loc[heart, "mg"]
show = [("Stellate", s, "Female", m) for m in (3, 5) for s in ("Left", "Right")] + [
    ("Ventricle", "Left", "Male", 4), ("Ventricle", "Right", "Female", 4), ("Ventricle", "Left", "Male", 5), ("Ventricle", "Left", "Female", 5)]
print(wide.loc[show].to_string(float_format=lambda v: f"{v:.9g}"))
loose = st.shared_measurements(neuro, tolerance=1e-3)
print("\\nPairs with the ratios within 1e-9:", len(pairs), "; within 1e-3:", len(loose))
''','finding-shared-hplc')
md("""
In four pairs of samples the catecholamine values are one measurement entered twice. In two pairs of ventricles, from different mice,
the NE and DHPG amounts are equal to more than nine digits, while the tissue weights and ACh differ. In female mice 3 and 5, the left and right
stellate values of NE, DOPAC and DA differ by one common factor (0.997 and 0.994). Two separate measurements cannot agree in this way. The files do not say
which sample of each pair the measurement belongs to. The affected tests below are repeated without the pairs.
""")
code('''
# Table_3.docx against the expression sheet, gene by gene.
rows = [[c.text for c in r.cells] for r in docx.Document(st.read("files/derivative/Table_3.docx")).tables[0].rows]
table3 = pd.DataFrame(rows[1:], columns=["gene", "chromosome", "table3_fold", "table3_p", "table3_fdr"])
table3["table3_fold"] = table3.table3_fold.str.replace("\\u2212", "-").astype(float)
merged = table3.merge(genes[["gene", "log2FC.MvsF", "pvalue.MvsF", "FDRp.MvsF"]], on="gene", how="left")
merged["agrees"] = (merged.table3_fold - merged["log2FC.MvsF"]).abs() < 0.0051
print(merged.to_string(index=False))
print("\\nGenes whose fold difference disagrees:", merged[~merged.agrees].gene.tolist())
''','finding-table3-exchanged')
md("""
Table 3 gives six genes the fold difference of a neighbouring row: Xist and Ddx3y, Ntrk3 and Mitf, and 5530601H04Rik and Tcfl5 are
exchanged in pairs. Each pair is tied on the adjusted p-value the table is sorted by. The sheet gives Tcfl5 as higher in males
(+0.64), and Table 3 as higher in females (-0.45). The p-values are with the right genes. The table in the paper has the same values.
""")
code('''
# Which values must be left out to give the means and SDs of Table 1 and Table 2 of the paper.
def line(label, v):
    print(f"  {label:<48} {v.mean():6.2f} +/- {v.std():5.2f}  n {v.notna().sum()}")
print("Right atrium, ACh, males (Table 1: 5.7 +/- 1.7)")
ach = st.values(neuro, "Atria", "Right", "Male", "ACh", "all")
line("all six", ach); line("without mouse 3 (not marked in the workbook)", ach.drop(3))
print("Right atrium, DHPG (Table 1: males 3.1 +/- 0.9, females 6.1 +/- 1.8)")
for sex in ("Male", "Female"):
    line(f"{sex}, all six", st.values(neuro, "Atria", "Right", sex, "DHPG", "all"))
    line(f"{sex}, without the marked values", st.values(neuro, "Atria", "Right", sex, "DHPG"))
print("Left stellate, NE, males (Table 2: 61.1 +/- 3.7, n = 6)")
ne = st.values(neuro, "Stellate", "Left", "Male", "NE", "all")
line("all six", ne); line("without mouse 4 (not marked in the workbook)", ne.drop(4))
''','finding-unmarked-exclusions')
md("""
Table 1 leaves out the marked DHPG values, and also the ACh of male mouse 3 in the right atrium, which is not marked. Table 2 leaves out the
left stellate NE of male mouse 4 (25.7 pmol), which is not marked, while it states n = 6.
""")
code('''
# Which SRA run is which column of the expression sheet: the dataset's sample ids against the SRA library names.
samples = pd.read_excel(st.read("files/samples.xlsx"))
rna = samples[samples["sample id"].str.match(r"sam-SAMN\\d+-\\d$", na=False)][["sample id", "subject id"]].copy()
rna["run"] = rna["subject id"].str.replace("sub-", "")
reply = requests.get("https://www.ebi.ac.uk/ena/portal/api/filereport", timeout=60, params={
    "accession": "SRP130366", "result": "read_run", "fields": "run_accession,library_name,read_count,base_count,fastq_bytes", "format": "json"})
reply.raise_for_status()
runs = pd.DataFrame(reply.json()).astype({"read_count": float, "fastq_bytes": float})
runs["column"] = runs.library_name.str.extract(r"WT (Female|Male) stellate ganglia (\\d)").apply(
    lambda r: f"s{'F' if r[0] == 'Female' else 'M'}ST{r[1]}" if isinstance(r[0], str) else "SCG pool", axis=1)
link = rna.merge(runs, left_on="run", right_on="run_accession", how="outer")
link["library_millions"] = link.column.map(sizes.library_millions)
link["reads_millions"] = link.read_count / 1e6
link["suffix is column number"] = link["sample id"].str[-1] == link.column.str[-1]
print(link[["run_accession", "sample id", "library_name", "column", "suffix is column number", "reads_millions", "library_millions"]].round(2).to_string(index=False))
ok = link.dropna(subset=["library_millions"])
suffix = ok["sample id"].str[-1].astype(int)
by_suffix = [sizes.library_millions[f"{c[:4]}{n}"] for c, n in zip(ok.column, suffix)]
print("\\nCorrelation of reads per run with counts per column, matched by SRA library name:", round(np.corrcoef(ok.reads_millions, ok.library_millions)[0, 1], 3))
print("Correlation when matched by the number at the end of the dataset's sample id:  ", round(np.corrcoef(ok.reads_millions, by_suffix)[0, 1], 3))
''','finding-sample-link')
md("""
No sheet of the dataset says which subject (named by SRA run) is which column of the expression table. The SRA library names carry a number that
fits the columns: reads per run and counts per column correlate at 0.96. The number at the end of the dataset's own
sample ids is a different one for 6 of 12 samples. The sexes agree, so the comparisons of the sexes are not affected.
""")
code('''
# What the dataset describes, and what its files hold.
readme = st.read("readme.md").getvalue().decode()
print("Mentions of gene ontology in the readme:")
for m in re.finditer(r"[^.]*gene ontology[^.]*\\.", readme):
    print("  -", m.group().strip()[:230])
names = pd.read_excel(st.read("files/derivative/manifest.xlsx"))
print("Files whose name or description mentions ontology:", names[names.astype(str).apply(lambda r: r.str.contains("ontology", case=False).any(), axis=1)].filename.tolist())
print("Pages of DiffExp_Gender.pdf that mention ontology:", [i + 1 for i, p in enumerate(pypdf.PdfReader(st.read(st.REPORT)).pages) if "ontology" in p.extract_text().lower()])
print("\\nColumn headings of every sheet in the dataset's two data workbooks:")
for path in (st.TRANSCRIPTOME, st.NEUROCHEMISTRY):
    wb = openpyxl.load_workbook(st.read(path), read_only=True)
    for ws in wb:
        heads = [str(c) for row in ws.iter_rows(min_row=1, max_row=6, values_only=True) for c in row if isinstance(c, str)]
        heads = [h for h in dict.fromkeys(heads) if "|" not in h and not re.match(r"s[FM]ST[2-6]|=", h)]
        print(" ", ws.title, ":", [h[:40] for h in heads][:22])
''','finding-not-in-dataset')
md("""
No file holds per-animal qPCR values (cycle thresholds or ratios to Gapdh), body weights, or dopamine and DOPAC of the heart. The qPCR results
are only in the bar charts `Figure_3.tif` and `Figure_4.tif`. The gene ontology analysis named in the readme is in no file.
""")

md("## Expression")
code('''
report = [re.sub(r"\\s+", " ", p.extract_text()) for p in pypdf.PdfReader(st.read(st.REPORT)).pages]
for page, start, end in [(1, "Suzi Fei processed", "pooled sample."), (1, "we therefore use data", "samples."), (6, "FDRp:", "separately.")]:
    t = report[page]
    i = t.index(start)
    print(f"p. {page + 1}: ...{t[i:t.index(end, i) + len(end)]}")
de = st.voom_limma(raw, eff)
de.insert(0, "gene", genes.gene)
de["chromosome"] = genes.Chromosome
stored_p = genes["pvalue.MvsF"].to_numpy(float)
print("\\nThis analysis against the deposited table, over", len(de), "genes:")
print("  largest difference in log2FC:", f"{np.abs(de.log2FC - genes['log2FC.MvsF']).max():.1e}")
print("  largest difference in log10 p:", f"{np.abs(np.log10(de.p) - np.log10(stored_p)).max():.1e}")
print("  largest difference in FDR:", f"{np.abs(de.fdr - genes['FDRp.MvsF']).max():.1e}")
''')
md("""
The report settles two details the paper leaves open. The authors tested the 12 samples with data normalized with the pooled
sample (reading (a) of note O1), and they adjusted with Benjamini and Hochberg (O2). The analysis below runs TMM factors as deposited, voom,
limma and that adjustment on the raw counts. It gives the deposited log2FC, p-value and FDR of every gene to about five digits.
Reading (b) of O1, with the pool kept in the model, cannot be run, because the pool's counts are not in the dataset.
""")
sec('gene-filter-counts',"The counts of the genes that were removed are not in the dataset. STAR counts reads for every gene of the annotation it is given, so the number of genes with raw counts is compared with the number of genes in Ensembl release 86, which the Methods name.")
code('''
import gzip
import hashlib
gtf_url = "https://ftp.ensembl.org/pub/release-86/gtf/mus_musculus/Mus_musculus.GRCm38.86.gtf.gz"
gtf = requests.get(gtf_url, timeout=300)
gtf.raise_for_status()
print("Ensembl 86 annotation, SHA-256", hashlib.sha256(gtf.content).hexdigest())
annotated = {}
with gzip.open(io.BytesIO(gtf.content), "rt") as f:
    for text in f:
        if text.split("\\t", 3)[2:3] == ["gene"]:
            annotated[re.search(r'gene_id "([^"]+)"', text).group(1)] = re.search(r'gene_name "([^"]+)"', text).group(1)
print("Genes in the annotation:", len(annotated), "(paper 48795)")
print("Genes in the deposited table:", len(genes), "(paper 19638); all in the annotation:", genes.ensembl.isin(set(annotated)).all())
removed = st.low_count(raw)
print("Deposited genes that the filter would remove:", int(removed.sum()), "; genes kept:", int((~removed).sum()))
low = (raw / raw.sum(0) * 1e6 <= 0.2).sum(1)
print("Deposited genes by number of samples at or below 0.2 CPM:", np.bincount(low, minlength=13).tolist())
print("Count at 0.2 CPM in the smallest library:", round(0.2 * raw.sum(0).min() / 1e6, 2), "(paper: 8 to 9)")
for limit in (0.1, 0.3, 0.5):
    print(f"  with a limit of {limit} CPM, {int((~st.low_count(raw, limit)).sum())} of the deposited genes are kept")
''','claim:gene-filter-counts')
res('reproduced',"The annotation has 48795 genes and the deposited table 19638, both exactly the paper's numbers. Every deposited gene passes the filter: the number of samples at or below 0.2 CPM runs from 0 to 6 and never reaches 7. A count of 8.02 corresponds to 0.2 CPM in the smallest library, within the paper's 8 to 9. That the 29157 other genes fail the filter could not be checked, as their counts are not deposited, so the outcome rests on the assumption that the deposited table is the output of the filter.")
sec('figs1-scg-normalization',"The factors with the pool are the ones in the deposited CPM. The factors without it are computed here from the counts of the 12 samples.")
code('''
without_pool = st.tmm(raw)
with_pool = eff / raw.sum(0)
factors = pd.DataFrame({"with pool": with_pool, "without pool": without_pool, "difference": without_pool - with_pool}, index=st.SAMPLES)
print(factors.round(4).to_string())
print("Largest absolute difference:", round(factors.difference.abs().max(), 4), "; bound 0.022; correlation", round(factors["with pool"].corr(factors["without pool"]), 3))
print("Range of the factors:", factors.iloc[:, :2].min().min().round(3), "to", factors.iloc[:, :2].max().max().round(3))
alternatives = [np.abs(st.tmm(raw, ref=r) - with_pool).max() for r in range(12)]
print("Largest difference for each other choice of TMM reference sample:", np.round(alternatives, 4).tolist())
alone = st.voom_limma(raw, raw.sum(0) * without_pool)
print("Genes at FDR < 0.05 (higher in females, higher in males): with pool", [int(((de.fdr < .05) & (de.log2FC < 0)).sum()), int(((de.fdr < .05) & (de.log2FC > 0)).sum())],
      "; without pool", [int(((alone.fdr < .05) & (alone.log2FC < 0)).sum()), int(((alone.fdr < .05) & (alone.log2FC > 0)).sum())])
''','claim:figs1-scg-normalization')
res('reproduced',"The largest difference between a sample's factors with and without the pool is 0.0177, under the bound of 0.022. The bound is an assumption, read from Figure S1. With any other sample as the TMM reference the largest difference is at most 0.0216. Leaving the pool out changes the number of genes at FDR < 0.05 from 12 and 9 to 12 and 8.")
sec('fig1-sympathetic-genes-high')
code('''
def ranks(v):
    return {s: pd.Series(v[:, m].mean(1), index=genes.gene).rank(ascending=False) for s, m in (("F", ~st.MALE), ("M", st.MALE))}
logs = st.log_cpm(raw, eff)
by_log, by_mean = ranks(logs), ranks(cpm)
markers = ["Th", "Ddc", "Gch1", "Dbh", "Slc18a2", "Slc6a2", "Maoa", "Npy", "Ngfr", "Ntrk1"]
reference = ["Actb", "Tubb3", "Gapdh"]
rows = []
for g in markers + reference:
    k = genes.gene == g
    rows.append({"gene": g, "rows": int(k.sum()), "log10 CPM F": np.log10(cpm[k][:, ~st.MALE]).mean(), "log10 CPM M": np.log10(cpm[k][:, st.MALE]).mean(),
                 "rank F": int(by_log["F"][g]), "rank M": int(by_log["M"][g]), "rank F, mean CPM": int(by_mean["F"][g]), "rank M, mean CPM": int(by_mean["M"][g]),
                 "top % F": 100 * by_log["F"][g] / len(genes), "top % M": 100 * by_log["M"][g] / len(genes)})
fig1 = pd.DataFrame(rows)
print(fig1.round(2).to_string(index=False))
ten = fig1.iloc[:10]
print("Of the ten genes, within the 100 most expressed in both sexes:", int(((ten["rank F"] <= 100) & (ten["rank M"] <= 100)).sum()))
for cut in (50, 200, 400):
    print(f"  within the {cut} most expressed: {int(((ten['rank F'] <= cut) & (ten['rank M'] <= cut)).sum())}")
''','claim:fig1-sympathetic-genes-high')
res('partially reproduced',"Eight of the ten genes are among the 100 most expressed in both sexes. Npy (rank 155 in females and 135 in males) and Gch1 (329 and 264) are not. All ten are within the top 1.7% of the retained genes, and Npy ranks above Gapdh (183 and 178). The cut of 100 genes is the claims file's assumption. With a cut of 200 nine genes are within it, and with 400 all ten.")
sec('noradrenergic-genes-no-sex-difference')
code('''
nor = de[de.gene.isin(markers)].set_index("gene").loc[markers, ["log2FC", "p", "fdr"]]
nor["set"] = ["noradrenergic"] * 7 + ["variant"] * 3
print(nor.round(4).to_string())
seven = nor[nor.set == "noradrenergic"]
print("Noradrenergic genes with FDR < 0.05:", int((seven.fdr < .05).sum()), "; with FDR < 0.2:", int((seven.fdr < .2).sum()), "; smallest FDR", round(seven.fdr.min(), 3), "; largest |log2FC|", round(seven.log2FC.abs().max(), 3))
''','claim:noradrenergic-genes-no-sex-difference')
res('reproduced',"None of the seven genes differs between the sexes at FDR < 0.05 or 0.2. The smallest FDR is 0.385 (Ddc), and the largest difference is 0.20 log2 (Gch1). Npy, Ngfr and Ntrk1 do not differ either (FDR 0.318 or more).")
sec('top100-genes-same-in-sexes')
code('''
for name, r in (("(a) mean normalized CPM", by_mean), ("(b) mean log CPM", by_log)):
    f, m = set(r["F"].index[r["F"] <= 100]), set(r["M"].index[r["M"] <= 100])
    print(f"{name}: {len(f & m)} of 100 in both; only in females {sorted(f - m)}; only in males {sorted(m - f)}")
sheet2 = pd.read_excel(st.read(st.TRANSCRIPTOME), sheet_name="Sheet 2 Top 100 F v M", header=None)
f, m = [set(sheet2[c].dropna().astype(str)[lambda s: s.str.startswith("ENSMUSG")]) for c in (0, 5)]
print(f"Sheet 2 of the workbook: {len(f)} and {len(m)} genes listed, {len(f & m)} in both")
''','claim:top100-genes-same-in-sexes')
res('reproduced',"94 of the 100 most expressed genes are the same in both sexes under both readings, above the 90 the criterion asks for. That bound is an assumption, since the paper gives no number for \"almost identical\".")
sec('sry-not-detected')
code('''
print("Sry in the Ensembl 86 annotation the reads were counted on:", "Sry" in annotated.values())
print("Sry in the deposited table of retained genes:", bool((genes.gene == "Sry").any()))
sry = [k for k, v in annotated.items() if v == "Sry"]
print("Ensembl id", sry, "in the table:", bool(genes.ensembl.isin(sry).any()))
print("Y chromosome genes in the table, with the mean count in males and females:")
y = genes.Chromosome == "Y"
print(pd.DataFrame({"gene": genes.gene[y], "males": raw[y][:, st.MALE].mean(1).round(1), "females": raw[y][:, ~st.MALE].mean(1).round(1)}).to_string(index=False))
''','claim:sry-not-detected')
res('reproduced',"Sry is in the annotation and not among the 19638 retained genes, so the low-count filter removed it (reading (b)). Its counts are not in the dataset, so reading (a), no reads in any sample, could not be tested and the counts per sample cannot be given. Six other Y chromosome genes are in the table.")
sec('fig2-mds-separates-sexes')
code('''
def separable(xy, male):
    s = np.where(male, 1, -1)
    a = -s[:, None] * np.column_stack([xy, np.ones(len(xy))])
    return linprog(np.zeros(xy.shape[1] + 1), A_ub=a, b_ub=-np.ones(len(xy)), bounds=[(None, None)] * (xy.shape[1] + 1)).status == 0
fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
voom_log = np.log2((raw + 0.5) / (eff + 1) * 1e6)
for ax, (label, top) in zip(axes, (("(a) 500 genes per pair", 500), (f"(b) all {len(genes)} genes", len(genes)))):
    xy = st.mds(logs, top)
    if xy[st.MALE, 0].mean() < 0:
        xy[:, 0] *= -1
    splits = [separable(xy, np.isin(np.arange(12), c)) for c in itertools.combinations(range(12), 6) if 0 in c]
    print(f"{label}: line separates the sexes: {separable(xy, st.MALE)}; dimension 1 alone: {separable(xy[:, :1], st.MALE)}; dimension 2 alone: {separable(xy[:, 1:], st.MALE)}")
    print(f"   of the {len(splits)} ways to split 12 points six and six, {sum(splits)} can be separated by a line ({100 * np.mean(splits):.1f}%)")
    print("   dimension 1:", dict(zip(st.SAMPLES, xy[:, 0].round(2).tolist())))
    print("   dimension 2:", dict(zip(st.SAMPLES, xy[:, 1].round(2).tolist())))
    print("   with voom's log-CPM:", separable(st.mds(voom_log, top), st.MALE))
    for sel, color, name, marker in ((st.MALE, BLUE, "male", "o"), (~st.MALE, ORANGE, "female", "s")):
        ax.scatter(*xy[sel].T, s=55, color=color, marker=marker, label=name, edgecolor="white", linewidth=1.5)
    for s, (x, z) in zip(st.SAMPLES, xy):
        ax.annotate(s[1:], (x, z), xytext=(6, 4), textcoords="offset points", fontsize=8, color=MUTED)
    ax.margins(0.12)
    ax.set(title=label, xlabel="dimension 1 (log2 fold difference)", ylabel="dimension 2 (log2 fold difference)")
axes[0].legend(frameon=False)
plt.tight_layout(); plt.show()
''','claim:fig2-mds-separates-sexes')
res('reproduced',"@MDS@")
sec('de-counts-fdr05')
code('''
def counts(r, limit):
    return int(((r.fdr < limit) & (r.log2FC < 0)).sum()), int(((r.fdr < limit) & (r.log2FC > 0)).sum())
print("FDR < 0.05, higher in females and higher in males:", counts(de, .05), "(paper 12 and 9)")
print("In the deposited table:", (int(((genes["FDRp.MvsF"] < .05) & (genes["log2FC.MvsF"] < 0)).sum()), int(((genes["FDRp.MvsF"] < .05) & (genes["log2FC.MvsF"] > 0)).sum())))
print("Variant, TMM factors computed without the pool:", counts(alone, .05))
print("Variant, no TMM factors:", counts(st.voom_limma(raw, raw.sum(0)), .05))
near = de[(de.fdr > .03) & (de.fdr < .07)].sort_values("p")
print("Genes with FDR between 0.03 and 0.07:"); print(near.round(4).to_string(index=False))
''','claim:de-counts-fdr05')
res('reproduced',"From the raw counts, 12 genes are higher in females and 9 in males at FDR < 0.05, exactly as in the paper. With TMM factors computed without the pool the numbers are 12 and 8, and with no TMM factors 7 and 7.")
sec('de-counts-fdr20')
code('''
print("FDR < 0.2, higher in females and higher in males:", counts(de, .2), "(paper 70 and 34)")
print("Variant, TMM factors computed without the pool:", counts(alone, .2))
print("Variant, no TMM factors:", counts(st.voom_limma(raw, raw.sum(0)), .2))
''','claim:de-counts-fdr20')
res('reproduced',"70 genes are higher in females and 34 in males at FDR < 0.2, exactly as in the paper. With TMM factors computed without the pool the numbers are 76 and 36.")
sec('table3-gene-list')
code('''
import yaml
expected = {"Uty": 10.56, "Gm27520": -7.41, "Gm29650": 7.33, "Kdm5d": 10.49, "Eif2s3y": 11.16, "Tsix": -8.3, "Kdm6a": -0.79, "Eif2s3x": -0.57,
            "1810041L15Rik": -0.38, "Kdm5c": -0.46, "Ntrk3": -0.36, "Mitf": -0.8, "Eps8l1": -1.07, "5530601H04Rik": 0.64, "Tcfl5": -0.45,
            "Slco3a1": 0.34, "Efhd1": -0.77, "Ntng1": 0.34, "Acat2": 0.3}
found = de.set_index("gene")
listed = list(expected) + ["Xist", "Ddx3y"]
print("Genes at FDR < 0.05 here:", int((de.fdr < .05).sum()), "; of the 21 listed genes, significant here:", int((found.loc[listed].fdr < .05).sum()))
t3 = pd.DataFrame({"paper": expected}).join(found[["log2FC", "p", "fdr"]])
t3["within 10%"] = (t3.log2FC - t3.paper).abs() <= 0.1 * t3.paper.abs()
print(t3.to_string(float_format=lambda v: f"{v:.4g}"))
print("Values within tolerance:", int(t3["within 10%"].sum()), "of", len(t3), "; outside:", t3.index[~t3["within 10%"]].tolist())
near = lambda a, b: abs(a - b) <= 0.1 * abs(b)
x, d = found.log2FC["Xist"], found.log2FC["Ddx3y"]
print(f"\\nXist {x:.2f}, Ddx3y {d:.2f}")
for name, (px, pd_) in {"(a) as printed": (12.06, -9.49), "(b) rows exchanged": (-9.49, 12.06), "(c) only signs wrong": (-12.06, 9.49)}.items():
    print(f"  {name}: {near(x, px) and near(d, pd_)}")
for a, b in (("Ntrk3", "Mitf"), ("5530601H04Rik", "Tcfl5")):
    print(f"{a} and {b}, exchanged: {near(found.log2FC[a], expected[b]) and near(found.log2FC[b], expected[a])}")
''','claim:table3-gene-list')
res('partially reproduced',"The 21 genes at FDR < 0.05 are the 21 of Table 3. Of the 19 fold differences, 15 are within tolerance. The four others are two pairs whose values are exchanged in the table: Ntrk3 is -0.80 and Mitf -0.36 (printed -0.36 and -0.80), 5530601H04Rik is -0.45 and Tcfl5 +0.64 (printed 0.64 and -0.45). Xist and Ddx3y are exchanged in the same way (reading (b): Xist -9.49, Ddx3y 12.06). Once the rows are exchanged back, every value agrees.")
sec('table3-sex-chromosomes-and-autosomes')
code('''
top = de[de.fdr < .05].sort_values(["fdr", "p"])
print(top[["gene", "chromosome", "log2FC", "fdr"]].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
sexed = top.chromosome.isin(["X", "Y"])
print("On X or Y:", int(sexed.sum()), "(paper 12); on autosomes:", int((~sexed).sum()), "(paper 9); ten smallest p-values all on X or Y:", bool(sexed.iloc[:10].all()))
print("Share of retained genes on X or Y:", round(float(de.chromosome.isin(["X", "Y"]).mean()), 3))
''','claim:table3-sex-chromosomes-and-autosomes')
res('reproduced',"The ten genes with the smallest p-values are all on X or Y. Of the 21 genes, 12 are on X or Y and 9 on autosomes, as in the paper, while 3.1% of the retained genes are on X or Y.")
sec('top8-largest-fold')
code('''
first = set(de.nsmallest(8, "p").gene)
for name, d in (("(a) genes at FDR < 0.05", de[de.fdr < .05]), ("(b) all retained genes", de)):
    big = d.assign(size=d.log2FC.abs()).nlargest(9, "size")
    print(f"{name}: same eight genes: {set(big.gene[:8]) == first}; eighth and ninth largest |log2FC|: {big['size'].iloc[7]:.2f} ({big.gene.iloc[7]}), {big['size'].iloc[8]:.2f} ({big.gene.iloc[8]})")
print("Eight smallest p-values:", de.nsmallest(8, "p").gene.tolist())
''','claim:top8-largest-fold')
res('reproduced',"@TOP8@")
sec('figs2-subtype-genes')
code('''
stated = {"Ret": 1, "Enc1": 1, "Ptger3": 1, "Ltk": 1, "Slc18a1": -1, "Npy2r": -1}
rows = []
for g, sign in stated.items():
    v = pd.Series(cpm[genes.gene == g][0])
    m, f = v[st.MALE], v[~st.MALE]
    rows.append({"gene": g, "males": m.mean(), "females": f.mean(), "direction as stated": np.sign(m.mean() - f.mean()) == sign, "t-test p": st.t_unpaired(m, f),
                 "limma p": found.p[g], "limma FDR": found.fdr[g], "t-test on log-CPM p": st.t_unpaired(pd.Series(logs[genes.gene == g][0][st.MALE]), pd.Series(logs[genes.gene == g][0][~st.MALE]))})
s2 = pd.DataFrame(rows)
print(s2.to_string(index=False, float_format=lambda v: f"{v:.4g}"))
print("Direction as stated and p < 0.05:", int((s2["direction as stated"] & (s2["t-test p"] < .05)).sum()), "of 6")
print("Enc1 per sample, females then males:", cpm[genes.gene == "Enc1"][0].round(1).tolist())
''','claim:figs2-subtype-genes')
res('partially reproduced',"All six genes differ in the stated direction, and five do so at p < 0.05 (Ret 0.0091, Ptger3 0.0012, Ltk 0.00012, Slc18a1 0.0018, Npy2r 0.0012). Enc1 is higher in males (25.2 against 13.1 CPM) with p = 0.064 by the t-test on normalized counts. On log-CPM its p is 0.024, and in limma 0.0084 before adjustment. No gene of the six has a limma FDR below 0.05.")

md("## Neurochemistry\n\nEach test is shown with all values, without the values the workbook marks as outliers (the reading used), and also without the NE and ACh of male mouse 3 in the right atrium, which the means of Table 1 imply were left out.")
sec('table1-right-atrium-dhpg-ach')
code('''
def compare(tissue, side, what, reading):
    m, f = (st.values(neuro, tissue, side, s, what, reading) for s in ("Male", "Female"))
    return {"tissue": tissue, "side": side, "what": what, "males": m.mean(), "SD m": m.std(), "n m": m.count(), "females": f.mean(), "SD f": f.std(), "n f": f.count(),
            "F - M": f.mean() - m.mean(), "p": st.t_unpaired(m, f)}
paper1 = {("DHPG", "males"): (3.1, .9), ("ACh", "males"): (5.7, 1.7), ("DHPG", "females"): (6.1, 1.8), ("ACh", "females"): (9.3, 2.9)}
for reading, text in st.READINGS.items():
    t = pd.DataFrame([compare("Atria", "Right", w, reading) for w in ("DHPG", "ACh")])
    print(f"\\n{text}:"); print(t.round(3).to_string(index=False))
    t = t.set_index("what")
    print("  means within the SD of Table 1:", {f"{w} {s}": bool(abs(t.loc[w, s] - v) <= tol) for (w, s), (v, tol) in paper1.items()})
    print("  means at the table's precision:", {f"{w} {s}": f"{t.loc[w, s]:.1f} (table {v})" for (w, s), (v, tol) in paper1.items()})
fig, axes = plt.subplots(1, 2, figsize=(8.5, 4))
for ax, w, top in zip(axes, ("DHPG", "ACh"), (10, 14)):
    for k, (sex, color, mark) in enumerate((("Male", BLUE, "o"), ("Female", ORANGE, "s"))):
        v = st.values(neuro, "Atria", "Right", sex, w)
        ax.scatter(k + np.linspace(-.12, .12, len(v)), v, s=55, color=color, marker=mark, edgecolor="white", linewidth=1.5)
        ax.hlines(v.mean(), k - .22, k + .22, color=INK, linewidth=2)
    ax.set(xticks=[0, 1], xticklabels=["male", "female"], ylim=(0, top), xlim=(-.5, 1.5), title=f"Right atrium, {w}", ylabel="pmol/mg")
plt.tight_layout(); plt.show()
print("Three marked DHPG values (28 to 114 pmol/mg) are left out of the plot; no plotted value is outside the axes. Lines are means.")
''','claim:table1-right-atrium-dhpg-ach')
res('partially reproduced',"Without the values marked as outliers, the four means are within the SDs of Table 1, and DHPG is higher in females (6.11 against 3.08 pmol/mg, p = 0.015). ACh is higher in females by 2.67 pmol/mg, but not at p < 0.05 (p = 0.13). If the ACh of male mouse 3 is also left out, which the workbook does not mark, the male mean and SD are those of Table 1 (5.7 and 1.7) and ACh differs too (p = 0.040). The claim would then be reproduced. With all values neither differs (DHPG p = 0.87). The outcome rests on the assumption that the values to leave out are the ones the authors marked.")
sec('dhpg-right-over-left-atrium-females')
code('''
for reading in ("all", "marked"):
    r, l = (st.values(neuro, "Atria", s, "Female", "DHPG", reading) for s in ("Right", "Left"))
    print(f"{st.READINGS[reading]}:\\n   right {r.mean():.2f} (n {r.count()}), left {l.mean():.2f} (n {l.count()}); (a) unpaired p = {st.t_unpaired(r, l):.4f}; (b) paired p = {st.t_paired(r, l):.4f} over {(r.notna() & l.notna()).sum()} mice")
print("Per mouse, right:", r.round(2).to_dict(), "; left:", l.round(2).to_dict())
''','claim:dhpg-right-over-left-atrium-females')
res('reproduced',"Without the two marked values, DHPG in females is 6.11 pmol/mg in the right atrium and 3.18 in the left, unpaired p = 0.0095. Paired over the four mice with both values p = 0.090. With all values the means are 18.09 and 3.18 and neither test is significant (p = 0.11 and 0.14), so the outcome rests on leaving out the marked values.")
sec('table1-other-cardiac-no-sex-difference')
code('''
others = [("Atria", "Right", "NE")] + [("Atria", "Left", w) for w in ("NE", "DHPG", "ACh")] + [("Ventricle", s, w) for s in ("Right", "Left") for w in ("NE", "DHPG", "ACh")]
paper = {("Atria", "Right", "NE"): (4.8, 2.3, 6.9, 2.1), ("Atria", "Left", "NE"): (3.8, 1.3, 5.9, 3.2), ("Atria", "Left", "DHPG"): (3.0, 1.6, 3.2, .9), ("Atria", "Left", "ACh"): (4.8, 1.8, 6.1, 2.8),
         ("Ventricle", "Right", "NE"): (3.9, .6, 3.9, 1.2), ("Ventricle", "Right", "DHPG"): (.5, .1, .4, .1), ("Ventricle", "Right", "ACh"): (1.5, .2, 1.8, .3),
         ("Ventricle", "Left", "NE"): (3.2, .3, 2.9, .2), ("Ventricle", "Left", "DHPG"): (.6, .1, .5, .1), ("Ventricle", "Left", "ACh"): (.8, .2, .9, .1)}
t = pd.DataFrame([compare(*k, "marked") for k in others])
t["paper m"], t["paper f"] = [paper[k][0] for k in others], [paper[k][2] for k in others]
t["within SD"] = [abs(r.males - paper[k][0]) <= paper[k][1] and abs(r.females - paper[k][2]) <= paper[k][3] for k, r in zip(others, t.itertuples())]
print(t.round(3).to_string(index=False))
print("Comparisons with p < 0.05:", int((t.p < .05).sum()), "of", len(t), "; smallest p", round(t.p.min(), 3), "; rows with both means within the SD of Table 1:", int(t["within SD"].sum()))
print("Right atrium NE without male mouse 3: p =", round(compare("Atria", "Right", "NE", "table1")["p"], 3))
shared = {("Right", "Female"): [4], ("Left", "Male"): [4, 5], ("Left", "Female"): [5]}
print("\\nVentricles without the samples that share a catecholamine measurement:")
for side in ("Right", "Left"):
    for w in ("NE", "DHPG"):
        m, f = (st.values(neuro, "Ventricle", side, s, w).drop(shared.get((side, s), [])) for s in ("Male", "Female"))
        print(f"   {side} {w}: males {m.mean():.2f} (n {m.count()}), females {f.mean():.2f} (n {f.count()}), p = {st.t_unpaired(m, f):.3f}")
''','claim:table1-other-cardiac-no-sex-difference')
res('reproduced',"@OTHER@")
sec('dhpg-ne-ratio-atria-ventricles')
code('''
def ratio(tissue, side, sex, reading, drop=None):
    v = st.values(neuro, tissue, side, sex, "DHPG", reading) / st.values(neuro, tissue, side, sex, "NE", reading)
    return v.drop((drop or {}).get((side, sex), [])) if tissue == "Ventricle" else v
def tests(sex, reading, drop=None):
    a, v = ({s: ratio(t, s, sex, reading, drop) for s in ("Right", "Left")} for t in ("Atria", "Ventricle"))
    pool = lambda d: pd.concat(d)
    mean = lambda d: pd.concat(d, axis=1).mean(axis=1)
    out = {"atria": pool(a).mean(), "ventricles": pool(v).mean()}
    for name, x, y in (("(a) pooled", pool(a), pool(v)), ("(b) mouse mean", mean(a), mean(v)), ("(c) right", a["Right"], v["Right"]), ("(c) left", a["Left"], v["Left"])):
        out[f"{name}, unpaired"], out[f"{name}, paired"] = st.t_unpaired(x, y), st.t_paired(x, y)
    return out
print("DHPG/NE, means, and p of atria against ventricles")
print(pd.DataFrame({(r, s): tests(s, r) for r in ("marked", "all") for s in ("Male", "Female")}).to_string(float_format=lambda v: f"{v:.4g}"))
print("\\nWithout the ventricles that share a measurement (values marked as outliers left out):")
print(pd.DataFrame({s: tests(s, "marked", shared) for s in ("Male", "Female")}).to_string(float_format=lambda v: f"{v:.4g}"))
''','claim:dhpg-ne-ratio-atria-ventricles')
res('reproduced',"Without the marked values, the DHPG to NE ratio is 0.84 in the atria and 0.14 in the ventricles of males, and 0.81 and 0.15 in females. Under reading (a) p is 3.7e-05 and 1.1e-05 unpaired, and 0.00057 and 0.0014 paired. Readings (b) and (c) agree, except that the paired right side of females has p = 0.072. With all values the ratio is still higher, but in males the pooled test is not significant (p = 0.16), so the outcome rests on leaving out the marked values. Leaving out the ventricles that share a measurement does not change it.")
sec('combined-atria-higher-in-females',"Readings (b) and (c) need both atria of an animal, so an animal with one value left out is not used in them. A variant uses its remaining atrium.")
code('''
def combined(what, sex, reading, how, both=True):
    v = pd.concat({s: st.values(neuro, "Atria", s, sex, what, reading) for s in ("Right", "Left")}, axis=1)
    w = pd.concat({s: st.values(neuro, "Atria", s, sex, "mg", "all") for s in ("Right", "Left")}, axis=1)
    if how == "a":
        return v.stack()
    if both:
        v = v.dropna()
    return v.mean(axis=1) if how == "b" else (v * w).sum(axis=1).loc[v.index] / w.where(v.notna()).loc[v.index].sum(axis=1)
names = {"a": "(a) sides pooled", "b": "(b) mean of the two", "c": "(c) content / weight"}
for reading in ("marked", "all", "table1"):
    print(f"\\n{st.READINGS[reading]}:")
    for how, both in (("a", True), ("b", True), ("c", True), ("b", False), ("c", False)):
        out = []
        for w in ("NE", "DHPG", "ACh"):
            m, f = (combined(w, s, reading, how, both) for s in ("Male", "Female"))
            out.append(f"{w} M {m.mean():5.2f} F {f.mean():5.2f} p {st.t_unpaired(m, f):.4f} (n {m.count()}, {f.count()})")
        print(f"  {names[how]}{'' if both else ', one atrium allowed':<22}", " | ".join(out))
''','claim:combined-atria-higher-in-females')
res('@COMBO@',"@COMB@")
sec('table2-stellate-no-differences')
code('''
what4 = ("NE", "ACh", "DA", "DOPAC")
paper2 = {("Left", "Male"): ((61.1, 3.7), (19.7, 4.3), (6.7, 1.5), (6.4, 3.2)), ("Left", "Female"): ((59.0, 9.9), (18.0, 3.4), (6.7, 1.9), (7.1, 1.9)),
          ("Right", "Male"): ((54.7, 7.5), (20.6, 2.9), (7.2, 1.4), (7.2, 3.9)), ("Right", "Female"): ((61.6, 9.2), (18.4, 2.7), (7.2, 1.5), (7.8, 1.5))}
S = lambda side, sex, w: st.values(neuro, "Stellate", side, sex, w)
rows = [{"side": side, "sex": sex, "what": w, "mean": S(side, sex, w).mean(), "SD": S(side, sex, w).std(), "n": S(side, sex, w).count(), "paper": v, "within SD": abs(S(side, sex, w).mean() - v) <= tol}
        for (side, sex), cells in paper2.items() for w, (v, tol) in zip(what4, cells)]
print(pd.DataFrame(rows).round(2).to_string(index=False))
def sixteen(drop_shared=False):
    get = lambda side, sex, w: S(side, sex, w).drop([3, 5]) if drop_shared and sex == "Female" and side == "Left" and w != "ACh" else S(side, sex, w)
    out = [{"comparison": f"{side}, males against females", "what": w, "difference": get(side, "Male", w).mean() - get(side, "Female", w).mean(), "p": st.t_unpaired(get(side, "Male", w), get(side, "Female", w))} for side in ("Left", "Right") for w in what4]
    out += [{"comparison": f"{sex}s, left against right", "what": w, "difference": get("Left", sex, w).mean() - get("Right", sex, w).mean(), "p": st.t_unpaired(get("Left", sex, w), get("Right", sex, w)),
             "paired p": st.t_paired(get("Left", sex, w), get("Right", sex, w))} for sex in ("Male", "Female") for w in what4]
    return pd.DataFrame(out)
t2 = sixteen()
print(t2.round(3).to_string(index=False))
print("Comparisons with p < 0.05:", int((t2.p < .05).sum()), "of", len(t2), "; smallest p", round(t2.p.min(), 3), "; smallest paired p", round(t2["paired p"].min(), 3))
v = sixteen(True)
print("Without the left stellates of female mice 3 and 5 (NE, DA, DOPAC), which share a measurement with the right: smallest p", round(v.p.min(), 3), "; smallest paired p", round(v["paired p"].min(), 3))
ne = S("Left", "Male", "NE").drop(4)
print(f"Left NE of males without mouse 4, as in Table 2: {ne.mean():.1f}; against females p = {st.t_unpaired(ne, S('Left', 'Female', 'NE')):.3f}, against right p = {st.t_unpaired(ne, S('Right', 'Male', 'NE')):.3f}")
''','claim:table2-stellate-no-differences')
res('reproduced',"@T2@")
sec('stellate-dopamine-dopac-detected')
code('''
dd = neuro[(neuro.tissue == "Stellate") & neuro.what.isin(["DA", "DOPAC"])]
print(dd.groupby(["what", "sex", "side"]).value.agg(["count", "min", "median", "max"]).round(2).to_string())
print("Samples:", dd.groupby("what").size().to_dict(), "; at or below 0.05 pmol:", int((~(dd.value > .05)).sum()))
print("If the limit is per 100 uL aliquot of the 300 uL homogenate (Methods, HPLC analysis), it is 0.15 pmol per ganglion; at or below it:", int((~(dd.value > .15)).sum()))
''','claim:stellate-dopamine-dopac-detected')
res('reproduced',"Dopamine and DOPAC were measured in all 24 stellate samples, from 3.48 pmol per ganglion up, far above the limit of about 0.05 pmol, or 0.15 if the limit is per aliquot. Two of the left values repeat the right ganglion's measurement (see the shared measurements above).")
sec('stellate-no-dhpg')
code('''
dh = neuro[(neuro.tissue == "Stellate") & (neuro.what == "DHPG")]
print("DHPG entries of the stellate samples:", dh.entry.value_counts(dropna=False).to_dict(), "over", len(dh), "samples")
''','claim:stellate-no-dhpg')
res('reproduced',"DHPG is entered as ND, not detected, in all 24 stellate samples.")

md("""## Blocked claims

What could be shown for the claims that could not be tested. None of it decides an outcome.""")
md("""
**rnaseq-depth-and-mapping.** The numbers come from the STAR alignment. Its logs are not in the dataset, and the reads are in SRA. The number
of reads per run is in the SRA run table.
""")
code('''
stellates = runs[runs.column != "SCG pool"]
print(f"Reads per run in SRA: mean over the 12 stellate runs {stellates.read_count.mean() / 1e6:.1f} M, over all {len(runs)} runs {runs.read_count.mean() / 1e6:.1f} M (paper: 60 M; tolerance 6)")
print(f"Reads assigned to retained genes: {sizes.library_millions.mean():.1f} M per sample")
print(f"To align: {runs.read_count.sum() / 1e6:.0f} M reads, {runs.fastq_bytes.sum() / 1e9:.1f} GB of compressed fastq")
''','partial:rnaseq-depth-and-mapping')
md("""
SRA has 69.9 M reads per stellate run, more than the paper's 60 M with its tolerance of 6. The shares of 82% and 11% need the alignment of 913 M reads (56.7 GB compressed). STAR needs about 30 GB of memory for the mouse
genome, and the runner has 16.

**expression-matches-younger-mice.** The paper gives no measure of the match. Sheet 4 of the workbook has the values of the earlier study beside those of this one.
""")
code('''
s4 = pd.read_excel(st.read(st.TRANSCRIPTOME), sheet_name="Sheet 4 Data comparison", header=None)
pairs4 = s4.iloc[5:, [4, 5, 6]].dropna()
pairs4.columns = ["gene", "adult mean CPM", "younger mean count"]
pairs4 = pairs4.astype({"adult mean CPM": float, "younger mean count": float})
print(pairs4.round(1).to_string(index=False))
print("Spearman correlation over", len(pairs4), "genes:", round(stats.spearmanr(pairs4.iloc[:, 1], pairs4.iloc[:, 2]).statistic, 2), "(not judged)")
''','partial:expression-matches-younger-mice')
md("""
**qPCR (ten claims).** No per-animal values are in the dataset. The sex differences of the same genes by RNAseq are below, with the direction the text gives for qPCR.
""")
code('''
direction = {"Slc18a1": "F", "Ntrk3": "F", "Kcna2": "F", "Ntng1": "M", "Tcfl5": "M", "Ret": "M", "Kcnn4": "M"}
q = found.loc[list(direction), ["log2FC", "p", "fdr"]].assign(rnaseq=lambda d: np.where(d.log2FC > 0, "M", "F"), qpcr_text=pd.Series(direction))
q["FDR < 0.2"] = q.fdr < .2
print(q.to_string(float_format=lambda v: f"{v:.4g}"))
print("Same direction:", int((q.rnaseq == q.qpcr_text).sum()), "of", len(q))
''','partial:qpcr-agrees-with-rnaseq')
md("""
The RNAseq direction is the one the text gives for qPCR in all seven genes, Tcfl5 included, whose sign in Table 3 is wrong. Kcna2 (FDR 0.2100) and Ret (0.2095) are just
above the FDR of 0.2 by which the paper says the genes were chosen.

**body-weight-sex** and **heart-no-dopamine-dopac.** The dataset has no body weights, and its heart sheets have no dopamine or DOPAC column, detected or not.

**no-pathway-enrichment.** The paper names two tools and gives no gene list, background, annotation set or threshold, and shows no result.
""")
O=dict(l.split('|') for l in open(os.environ['TMPDIR']+'/s/out.txt').read().split())
md("""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

| Claim | Outcome |
|---|---|
"""+'\n'.join(f"| {i} | {'blocked: '+BLOCK[i] if i in BLOCK else O[i]} |" for i in claims)+"""

**How the analysis differs from the paper's.** The expression analysis is a Python port of TMM, voom and limma run on the deposited counts of the
retained genes, with the authors' normalization factors read from the deposited CPM. The alignment and the low-count filter
were not repeated. The neurochemistry tests leave out the values the workbook marks as outliers, and assume an unpaired Student's t-test, which the dataset's Table 1 names.

**What was found about the dataset.**

- The expression table is complete enough to repeat the differential expression analysis exactly, from raw counts to FDR.
- Four pairs of neurochemistry samples share one catecholamine measurement.
- Table 3, in the paper and in `Table_3.docx`, exchanges the fold differences of three pairs of genes, which gives Tcfl5 the wrong sign.
- Tables 1 and 2 leave out two values that the workbook does not mark, and one of these decides whether right atrial ACh differs between the sexes.
- The per-animal qPCR values, body weights, heart dopamine and DOPAC, the counts of removed genes and of the SCG pool, and the gene ontology results are not in it.
- Nothing links the subjects (SRA runs) to the columns of the expression table.
""")
EOF
cat > $TMPDIR/s/out.txt <<'E'
E
python3 - <<'E'
import yaml,os
P='partially reproduced'.replace(' ','_')
part={'fig1-sympathetic-genes-high','table3-gene-list','figs2-subtype-genes','table1-right-atrium-dhpg-ach'}
with open(os.environ['TMPDIR']+'/s/out.txt','w') as f:
    for c in yaml.safe_load(open('claims/bayles-2018.yaml'))['claims']: f.write(f"{c['id']}|{P if c['id'] in part else 'reproduced'}\n")
E
sed -i "s/^import yaml\$//" $TMPDIR/s/cells.py
. $TMPDIR/ex/bin/activate; uv pip install -q jupyter-client nbclient ipykernel jsonschema; python $TMPDIR/s/build.py && python tools/entry.py lock entries/bayles-2018 2>&1 | tail -3; time python tools/entry.py all entries/bayles-2018 2>&1 | tail -30
```

```
wrote bayles-2018/requirements.lock.txt (Python 3.13, with hashes)
[31mKeyError[39m                                  Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[1][39m[32m, line 25[39m
[32m     21[39m BLUE, ORANGE, INK, MUTED = [33m"#257de0"[39m, [33m"#f47230"[39m, [33m"#191919"[39m, [33m"#666666"[39m
[32m     22[39m plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED,
[32m     23[39m                      [33m"text.color"[39m: INK, [33m"axes.labelcolor"[39m: INK, [33m"xtick.color"[39m: MUTED, [33m"ytick.color"[39m: MUTED})
[32m     24[39m 
[32m---> [39m[32m25[39m genes = st.load_expression()
[32m     26[39m raw, cpm = st.raw_counts(genes), st.deposited_cpm(genes)
[32m     27[39m eff = st.effective_library_sizes(raw, cpm)
[32m     28[39m neuro = st.load_neurochemistry()

[36mFile [39m[32m~/work/encore-registry/encore-registry/entries/bayles-2018/stellate.py:84[39m, in [36mload_expression[39m[34m()[39m
[32m     82[39m [38;5;28;01mdef[39;00m[38;5;250m [39m[34mload_expression[39m() -> pd.DataFrame:
[32m     83[39m [38;5;250m    [39m[33;03m"""Sheet 1: one row per retained gene, with `gene` (symbol) and `ensembl` added."""[39;00m
[32m---> [39m[32m84[39m     d = pd.read_excel([30;43mread[39;49m[30;43m([39;49m[30;43mTRANSCRIPTOME[39;49m[30;43m)[39;49m, sheet_name=[33m"[39m[33mSheet 1 Expression Data[39m[33m"[39m)
[32m     85[39m     d[[[33m"[39m[33mensembl[39m[33m"[39m, [33m"[39m[33mgene[39m[33m"[39m]] = d.GeneId.str.split([33m"[39m[33m|[39m[33m"[39m, n=[32m1[39m, expand=[38;5;28;01mTrue[39;00m)
[32m     86[39m     d[[33m"[39m[33mChromosome[39m[33m"[39m] = d.Chromosome.astype([38;5;28mstr[39m)

[36mFile [39m[32m~/work/encore-registry/encore-registry/entries/bayles-2018/stellate.py:70[39m, in [36mread[39m[34m(path)[39m
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import json,os
for f in json.load(open(os.environ['TMPDIR']+'/w/m.json'))['files']:
    if 'derivative/T' in f['path'] or 'Mouse_tr' in f['path'] or f['path'].endswith('.dss'): print(f)
E
```

```
{'name': '.dss', 'path': 'files/.dss', 'size': 12, 'fileType': 'GenericData', 'sourcePackageId': 'N:package:30d7c2f1-ab0c-4a55-8117-01222c088ea5', 's3VersionId': 'kpgzZ4oAIaVdhN_ClHvAJx.z.51ysN6e', 'sha256': 'aQbNhmQ2NfzboOEjpaWw0AeAzlIItnvDB8WYdLNVw0A='}
{'name': 'Mouse_transcriptome_data.xlsx', 'path': 'files/derivative/Mouse_transcriptome_data.xlsx', 'size': 6476729, 'fileType': 'MSExcel', 'sourcePackageId': 'N:package:9fb9c570-5a33-44fe-9afa-76e98a3e1b3d', 's3VersionId': 'zGP2.3CRNm0.2LBzrEq.1yoCKohVyjkk'}
{'name': 'Table_1_atria_ventricles.docx', 'path': 'files/derivative/Table_1_atria_ventricles.docx', 'size': 13527, 'fileType': 'MSWord', 'sourcePackageId': 'N:package:da3f2af3-f42e-4000-87b7-66ae1fd2e8e0', 's3VersionId': 'UUgkjIIU5INM_P0dPFxn0OcGHvK6FpoW', 'sha256': '93Dg4aSCvRwANUrVUDQiq7SCQti9wC/JbttmsztxXos='}
{'name': 'Table_2_stellate.docx', 'path': 'files/derivative/Table_2_stellate.docx', 'size': 13189, 'fileType': 'MSWord', 'sourcePackageId': 'N:package:011456b6-2f02-434b-97c5-563a32feabf4', 's3VersionId': 'fEr.lx_.KRorI2CUvjyRRVSD7bSFX4FQ', 'sha256': 'G5ajxt3+arr+2QIOXw3op5nKf8fh8kXJD8VZcGuulwU='}
{'name': 'Table_3.docx', 'path': 'files/derivative/Table_3.docx', 'size': 13344, 'fileType': 'MSWord', 'sourcePackageId': 'N:package:3996f961-410d-417e-a265-efe6bab8428b', 's3VersionId': '9w9b0KubiaNgH2D3xgaGpMXeWoj4t_mv'}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/bayles-2018/stellate.py'; s=open(p).read()
s=s.replace('''        if base64.b64encode(hashlib.sha256(data).digest()).decode() != entry["sha256"]:
''','''        if len(data) != entry["size"] or entry.get("sha256", sha256_base64(data)) != sha256_base64(data):
''')
s=s.replace('''def read(path: str)''','''def sha256_base64(data: bytes) -> str:
    return base64.b64encode(hashlib.sha256(data).digest()).decode()


def read(path: str)''')
s=s.replace('in memory, checked against its SHA-256."""','in memory, checked against the size and, where the manifest gives one, the SHA-256."""')
s=s.replace("and checked against the manifest's SHA-256. Nothing","and checked against the manifest's size and SHA-256 (some entries give no SHA-256). Nothing")
s=s.replace('raise ValueError(f"checksum of','raise ValueError(f"size or checksum of')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/s/cells.py'; s=open(p).read()
s=s.replace('SHA-256 of each file read (checked against the manifest):")','SHA-256 of each file read:")')
s=s.replace('print(" ", st.sha256_hex(path), path)','print(" ", st.sha256_hex(path), path, "" if "sha256" in st.manifest()[path] else "(the manifest gives no SHA-256)")')
s=s.replace('[v for v in versions if st.manifest()[path]["sha256"] in versions[v]]','[v for v in versions if st.sha256_base64(st.read(path).getvalue()) in versions[v]]')
open(p,'w').write(s)
E
. $TMPDIR/ex/bin/activate; python $TMPDIR/s/build.py; cat > $TMPDIR/s/dump.py <<'E'
import nbformat,sys
for c in nbformat.read(sys.argv[1],4).cells:
    if c.cell_type=='markdown': print('\nMD>',c.source[:90].replace('\n',' ')); continue
    print('\nCODE',c.metadata.get('tags'))
    for o in c.outputs:
        print(o.get('text') or (o.get('ename','')+' '+o.get('evalue','') if o.output_type=='error' else '[%s]'%o.output_type),end='')
E
time python tools/entry.py all entries/bayles-2018 2>&1 | tail -12 | cut -c1-300; python $TMPDIR/s/dump.py executed/bayles-2018/reproduce_bayles_2018.ipynb > $TMPDIR/w/nb.txt; wc -c $TMPDIR/w/nb.txt; head -c 29000 $TMPDIR/w/nb.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/w/nb.txt
```

```
Installed kernelspec registry-bayles-2018 in executed/bayles-2018/.venv/share/jupyter/kernels/registry-bayles-2018
0 error(s)
pass  reproduce_bayles_2018.ipynb  (18 s)

real	0m27.934s
user	0m23.677s
sys	0m2.082s
48239 /tmp/claude-1001/w/nb.txt

MD> # Reproducing Bayles et al. (2018) from SPARC dataset 208  **Paper.** Bayles RG, Olivas A,

CODE None
SPARC dataset 208 version 4; SHA-256 of each file read:
  d79149e1588a7189beb6b544b23cc54530eb1ceebac7718fd68c9c1be5501421 files/derivative/Mouse_transcriptome_data.xlsx (the manifest gives no SHA-256)
  96ed5259db7040bd38155cf3f6d02872c770c3146a49b323fb9bdbfda39bea2f files/derivative/Neurochem_data_individual_mice.xlsx (the manifest gives no SHA-256)
  6fda50827b5e15ae34e9d290df28c34048a0461f31b5bed3a628893b45468b7d files/derivative/DiffExp_Gender.pdf (the manifest gives no SHA-256)
  f770e0e1a482bd1c00354ad5503422abb48242d8bdc02fc96edb66b33b715e8b files/derivative/Table_1_atria_ventricles.docx 
  3e065c3f095b06a0c956795bcad364bc0323bd4885d6bbd649184587451351ad files/derivative/Table_3.docx (the manifest gives no SHA-256)
  67d2012f8a73a8692a8cf98bdc91663ed8cc1c6b2bf2e6e9124df79a3b1482f0 files/derivative/manifest.xlsx 
  70fed9081542b81b4433d92e46154898608fd67c371e1de6a402c9921400cd4f files/subjects.xlsx 
[... 448 more lines not kept]
```

```
-0.8 -0.3577 7.162e-06   0.01005       False
Eps8l1         -1.07  -1.075 8.831e-06   0.01156        True
5530601H04Rik   0.64 -0.4546 1.055e-05   0.01218       False
Tcfl5          -0.45  0.6367 1.035e-05   0.01218       False
Slco3a1         0.34  0.3354 2.307e-05   0.02517        True
Efhd1          -0.77 -0.7692 3.378e-05   0.03492        True
Ntng1           0.34  0.3399 4.505e-05   0.04423        True
Acat2            0.3  0.2989  4.88e-05   0.04564        True
Values within tolerance: 15 of 19 ; outside: ['Ntrk3', 'Mitf', '5530601H04Rik', 'Tcfl5']

Xist -9.49, Ddx3y 12.06
  (a) as printed: False
  (b) rows exchanged: True
  (c) only signs wrong: False
Ntrk3 and Mitf, exchanged: True
5530601H04Rik and Tcfl5, exchanged: True

MD> **Result: partially reproduced.** The 21 genes at FDR < 0.05 are the 21 of Table 3. Of the

MD> ### table3-sex-chromosomes-and-autosomes  > The most differentially expressed genes were o
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/s/cells.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r('for r in (3, 4):','for r in (5, 6):')
r('correlate at 0.96.','correlate at 0.98, against 0.46 when matched by the number in the dataset\'s own sample ids.')
r("The number at the end of the dataset's own\nsample ids is a different one for 6 of 12 samples.","That number is a different one for 6 of 12 samples.")
r('SRA has 69.9 M reads','SRA has 69.8 M reads'); r('913 M reads (56.7 GB','928 M reads (57.2 GB'); r('qPCR (ten claims)','qPCR (nine claims)')
r('With any other sample as the TMM reference the largest difference is at most 0.0216.','With any other sample as the TMM reference the largest difference is at most 0.0216. With sMST5 as the reference it is 0.0003, so the difference comes from the choice of reference sample, which edgeR makes from all the samples it is given.')
r('cannot agree in this way. The files','cannot agree in this way, and other pairs agree at best to about 1 in 1000. The files')
r('@MDS@','A straight line separates the six males from the six females under both readings of the distances, and with either form of log-CPM. Neither dimension does so alone. Of the 462 ways to split the 12 points into two sixes, a line can make 6 under reading (a) and 9 under reading (b), so a separation by sex is unlikely by chance (1.3% and 1.9%). sFST5 and sFST6 lie on the male side of dimension 1.')
r('@TOP8@','The eight genes with the smallest p-values are the eight with the largest absolute log2FC under both readings. The smallest of them is 7.33. The next largest is 1.07 among the genes at FDR < 0.05 (Eps8l1) and 2.44 among all retained genes (Smt3h2-ps).')
r('@OTHER@','None of the ten comparisons has p < 0.05. The smallest p is 0.083, for NE in the left ventricle (2.93 pmol/mg in females and 3.20 in males). All 20 means are within the SDs of Table 1. No value marked as an outlier enters these comparisons. NE of the right atrium stays without a difference when male mouse 3 is left out (p = 0.143), and so do the ventricles when the samples that share a measurement are left out (p = 0.289 or more). With four to six animals per group, differences of the size seen in the atria (2.16 pmol/mg of NE on the left) are not excluded.')
r('@COMBO@','reproduced')
r('@COMB@','Without the marked values, NE, DHPG and ACh are all higher in females at p < 0.05 under reading (b), the mean of the two atria (p = 0.029, 0.0065 and 0.010), and under reading (c), content over weight (0.048, 0.0066 and 0.040). Under reading (a), sides pooled, only NE is (0.039, 0.081 and 0.096). DHPG in (b) and (c) rests on five males and four females with both atria. When an animal with one value left out is represented by its other atrium, DHPG does not differ (p = 0.25 and 0.30). With all values DHPG does not differ either (p = 0.76 or more), which would make the claim partially reproduced. The outcome rests on leaving out the marked values and on using only animals with both atria.')
r('@T2@','None of the 16 comparisons has p < 0.05 (smallest 0.185), and none does when left and right are paired by animal (smallest 0.072, NE in females). Of the 16 means, 15 are within the SDs of Table 2. The other is left NE in males, 55.2 against 61.1 pmol, which becomes 61.1 without male mouse 4; the comparisons it enters stay without a difference (p = 0.678 and 0.118). Without the left ganglia of female mice 3 and 5, whose values repeat the right ones, the smallest p is 0.151.')
open(p,'w').write(s)
E
. $TMPDIR/ex/bin/activate; python $TMPDIR/s/build.py; grep -c '@[A-Z0-9]*@' entries/bayles-2018/*.ipynb
time python tools/entry.py all entries/bayles-2018 2>&1 | tail -3 | cut -c1-300; python - <<'E'
import nbformat,base64
n=0
for c in nbformat.read('executed/bayles-2018/reproduce_bayles_2018.ipynb',4).cells:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): n+=1; open(f'executed/bayles-2018/f{n}.png','wb').write(base64.b64decode(o.data['image/png']))
    if c.cell_type=='code' and 'header rows' in c.source: print(c.outputs[0].text[:900])
E
```

```
0
Installed kernelspec registry-bayles-2018 in executed/bayles-2018/.venv/share/jupyter/kernels/registry-bayles-2018
0 error(s)
pass  reproduce_bayles_2018.ipynb  (18 s)

real	0m27.287s
user	0m23.504s
sys	0m2.094s
Mouse atria header rows:
   [None, None, None, 'Sample', 'DHPG', 'NE', 'ACh', None]
   ['File Name', 'Sample #', 'Tissue (mg)', 'DHPG/NE', '(pmol /mg)', '(pmol / mg)', '(pmol / mg)', None]
Mouse Stellate header rows:
   [None, None, 'Ach', 'Sample', 'DHPG', 'NE', 'DOPAC', 'DA', 'ACh']
   ['File Name', 'Sample #', 'pmol/mL', 'DOPAC/DA', '(pmol /ganglia)', '(pmol /ganglia)', '(pmol /ganglia)', '(pmol /ganglia)', '(pmol /ganglia)']
mouse L-R ventricle header rows:
   [None, None, None, 'ACh', 'Sample', 'DHPG', 'NE', 'ACh', None]
   ['File Name', 'Sample #', 'Tissue (mg)', 'pmol/mL', 'DHPG/NE', '(pmol /mg)', '(pmol / mg)', '(pmol / mg)', None]

Number of values, and range, by tissue, side and sex (units: pmol/mg in the heart, pmol/ganglion in the stellate):
                              count     min  median      max
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "executed/bayles-2018/f1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "executed/bayles-2018/f2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
rm executed/bayles-2018/f[12].png; cat > $TMPDIR/s/rec.py <<'EOF'
import yaml,textwrap
NB='reproduce_bayles_2018.ipynb'
OUT=("The three DHPG values that the workbook marks in red (\"RED text = outlier\") are left out, as an assumption. The claims file's note O6, written "
 "without seeing the data, says to use all values present; the result with all values is shown and given in the notes. The marked values are preferred because the authors marked them and "
 "the means, SDs and n of 4 to 6 in Table 1 can only be had without them.")
TT="The paper names no test for the neurochemistry. Student's t-test, two-sided and unpaired, is used as the claims file assumes (O4). The legend in the dataset's Table_1_atria_ventricles.docx says \"unpaired t test\"."
LIM="limma, voom and TMM are run in a Python port in the helper module. It gives the deposited log2FC, p and FDR of all 19638 genes to about five digits."
POOL="TMM factors are the authors', read from the deposited normalized CPM. The dataset's report (DiffExp_Gender.pdf, p. 2) says they were computed with the SCG pool and that the 12 samples were tested, which is reading (a) of O1. Reading (b) cannot be run without the pool's counts."
BH="Benjamini-Hochberg adjustment (O2), as named in the dataset's report (p. 7)."
qp="The dataset has no per-animal qPCR values (cycle thresholds or ratios to Gapdh). The results are only bars in Figure_3.tif and Figure_4.tif, which show no single animals. The supplement and the SRA record have none either. "
o=[]
def T(c,out,notes,dev=None,measured=None,assumed=False):
    d=dict(claim=c,outcome=out,notebook=NB,output='claim:'+c)
    if assumed: d['assumed']=True
    if measured is not None: d['measured']=measured
    d['notes']=notes
    if dev: d['deviations']=dev
    o.append(d)
def B(c,why,notes,out=None,dev=None):
    d=dict(claim=c,outcome='blocked',blocked_by=why,notes=notes)
    if out: d['notebook']=NB; d['output']=out
    if dev: d['deviations']=dev
    o.append(d)
B('body-weight-sex','data_missing',"No file of the dataset has body weights. The subject sheet gives age, sex and strain only, and the authors' report says weights were collected but does not list them.")
B('rnaseq-depth-and-mapping','too_large',"The mapping rates come from the STAR alignment, whose logs are not in the dataset. The raw reads are public (SRA SRP130366), so the numbers could be had only by aligning 928 million reads (57.2 GB of compressed fastq). STAR needs about 30 GB of memory for the mouse genome, and the runner has 16. One of the three numbers can be compared. SRA lists 69.8 million reads per stellate run on average (71.4 with the SCG pool), more than the paper's 60 million and its tolerance of 6. The alignment may have started from fewer reads, after trimming.",'partial:rnaseq-depth-and-mapping')
T('gene-filter-counts','reproduced',"The deposited table has 19638 genes, and Ensembl release 86, on which the reads were counted, has 48795; both are exactly the paper's numbers. All deposited genes pass the filter (at most 6 samples at or below 0.2 CPM), and 0.2 CPM is a count of 8.02 in the smallest library, where the paper says 8 to 9.",
 ["The raw counts of the 29157 removed genes are not deposited, so the filter was not run on them. It is assumed that the deposited table is the filter's output.","The number of genes with raw counts is taken from the annotation the Methods name (Bioinformatics, paragraph 1), as STAR reports a count for every annotated gene.","Library sizes are the sums over the retained genes."],[48795,19638],True)
T('figs1-scg-normalization','reproduced',"The largest difference between a sample's TMM factors with and without the pool is 0.0177, under the bound of 0.022 (0.0003 to 0.0216 for other reference samples). Taking sMST5 as the reference sample gives the authors' factors to 0.0003, so the difference comes from the reference sample that TMM chooses. Without the pool, 12 and 8 genes are found at FDR < 0.05, against 12 and 9.",
 ["The pool's counts are not in the dataset. The factors with the pool are read from the deposited normalized CPM, which the dataset's report says were computed with it.","The bound of 0.022 is the assumption of the criterion, read from Figure S1; the paper gives none."],None,True)
T('fig1-sympathetic-genes-high','partially_reproduced',"Eight of the ten genes are among the 100 most expressed in both sexes. Npy ranks 155 in females and 135 in males, and Gch1 329 and 264, of 19638. All ten are in the top 1.7%, and Npy is above Gapdh (183 and 178). Nine are within the first 200 genes and ten within the first 400. What \"among the most highly expressed\" means is open and is asked of the authors.",
 ["The cut at 100 genes is the assumption of the criterion."],None,True)
T('noradrenergic-genes-no-sex-difference','reproduced',"None of the seven genes has FDR < 0.05 or < 0.2. The smallest FDR is 0.385 (Ddc, log2FC 0.186), and the largest difference 0.202 (Gch1). Th has log2FC 0.066 and FDR 0.856. Npy, Ngfr and Ntrk1 do not differ either (FDR 0.318 or more).",[LIM,POOL,BH])
T('top100-genes-same-in-sexes','reproduced',"94 of 100 genes are in both lists, under mean CPM and under mean log CPM. The authors' own lists (Sheet 2) have 101 and 102 genes, 96 of them in both.",["The bound of 90 genes for \"almost identical\" is the assumption of the criterion."],None,True)
B('expression-matches-younger-mice','methods_underspecified',"The paper gives no measure or test of the match, and Sheet 4 of the dataset's workbook, which holds the comparison, only sets the two sets of means side by side. Over its 18 marker genes the Spearman correlation is 0.96, shown without judgement. The question of what measure was meant is put to the authors.",'partial:expression-matches-younger-mice')
T('sry-not-detected','reproduced',"Sry (ENSMUSG00000069036) is in the Ensembl 86 annotation and not among the 19638 retained genes, so the low-count filter removed it, which is reading (b). Reading (a), no reads in any sample, cannot be tested, and the counts per sample cannot be given, because the counts of removed genes are not deposited.",["The removal is inferred from the absence of Sry from the complete table of retained genes."])
T('fig2-mds-separates-sexes','reproduced',"A straight line separates the six males from the six females with 500 genes per pair and with all 19638 genes, and with either form of log-CPM. Neither dimension does so alone. Of the 462 splits of 12 points into two sixes, a line can make 6 and 9 in the two plots.",
 ["plotMDS is run in a Python port. Log-CPM is edgeR's with a prior count of 2, a standard choice; voom's log-CPM gives the same result.","The number of genes is not given; both readings of the criterion agree."])
T('de-counts-fdr05','reproduced',"12 genes are higher in females and 9 in males, from the raw counts. With TMM factors computed without the pool there are 12 and 8, and with none 7 and 7.",[LIM,POOL,BH],[12,9])
T('de-counts-fdr20','reproduced',"70 genes are higher in females and 34 in males, from the raw counts. With TMM factors computed without the pool there are 76 and 36.",[LIM,POOL,BH],[70,34])
T('table3-gene-list','partially_reproduced',"The 21 genes at FDR < 0.05 are those of Table 3, and 15 of the 19 values are within tolerance. The other four are exchanged in pairs in the paper's table. Ntrk3 is -0.80 and Mitf -0.36 (printed -0.36 and -0.80); 5530601H04Rik is -0.45 and Tcfl5 0.64 (printed 0.64 and -0.45). Xist and Ddx3y are exchanged too, which is reading (b) (Xist -9.49, Ddx3y 12.06). Each pair is tied on the adjusted p-value that sorts the table. The expression sheet of the dataset has the values found here, so the difference is in the printed table. The FDR of Uty, Kdm6a, Ntrk3, Tcfl5, Ntng1 and Acat2 are those the paper reports.",
 [LIM,POOL,BH,"\"Fold difference\" is read as log2FC (O3)."],[10.564,-7.412,7.326,10.485,11.159,-8.296,-0.794,-0.571,-0.377,-0.457,-0.802,-0.358,-1.075,-0.455,0.637,0.335,-0.769,0.340,0.299])
T('table3-sex-chromosomes-and-autosomes','reproduced',"12 of the 21 genes are on X or Y and 9 on autosomes, and the ten smallest p-values are all on X or Y. Of all retained genes 3.1% are on X or Y.",[LIM,POOL,BH,"Chromosomes are those of the dataset's expression sheet."],[12,9])
T('top8-largest-fold','reproduced',"The eight genes with the smallest p-values are the eight with the largest absolute log2FC, among the genes at FDR < 0.05 and among all retained genes. The eighth is 7.33, and the ninth 1.07 and 2.44.",[LIM,POOL])
B('no-pathway-enrichment','methods_underspecified',"The paper names Panther v13 and Ingenuity Pathway Analysis and gives no gene list, background, annotation set or threshold, and shows no result. The readme of the dataset names a gene ontology analysis, but no file holds it. No enrichment was run here.")
B('fig3-qpcr-higher-in-females','data_missing',qp+"By RNAseq the three genes are higher in females (log2FC -0.77, -0.80 and -0.33).")
B('fig3-qpcr-higher-in-males','data_missing',qp+"By RNAseq the four genes are higher in males (log2FC 0.34, 0.64, 0.38 and 0.38).")
B('fig3-th-no-sex-difference','data_missing',qp+"By RNAseq Th does not differ (FDR 0.856).")
B('discussion-tcfl5-twofold-male','data_missing',qp+"By RNAseq Tcfl5 is higher in males by 0.64 log2, a ratio of 1.55. The negative sign in Table 3 is an error of the table (see table3-gene-list).")
B('qpcr-agrees-with-rnaseq','data_missing',qp+"The RNAseq direction of all seven genes, Tcfl5 included, is the one the text gives for qPCR. The FDR of Kcna2 (0.2100) and Ret (0.2095) is just above the 0.2 by which the paper says genes were chosen; the other five are below it.",'partial:qpcr-agrees-with-rnaseq')
for c in ['fig4-scg-sex-differences','fig4-scg-no-difference-others','fig4-scg-lower-expression','slc18a1-ntrk3-similar-in-ganglia']: B(c,'data_missing',qp+"The SCG was measured by qPCR only; the counts of the pooled SCG library are not in the dataset either.")
AC="The question which values were left out of Table 1, and why, is put to the authors."
T('table1-right-atrium-dhpg-ach','partially_reproduced',"DHPG is higher in females (6.11 against 3.08 pmol/mg, n 4 and 5, p = 0.015). ACh is higher by 2.68 pmol/mg without reaching p < 0.05 (9.25 against 6.58, p = 0.132). All four means are within the SDs of Table 1. With all values neither differs (DHPG 18.09 against 21.58, p = 0.867), which would be not reproduced. When the ACh of male mouse 3 is left out as well, which the workbook does not mark, the male mean and SD become those of Table 1 (5.67 and 1.70) and ACh differs (p = 0.040), which would be reproduced. "+AC,[OUT,TT],[3.08,6.58,6.11,9.25],True)
T('dhpg-right-over-left-atrium-females','reproduced',"DHPG in females is 6.11 pmol/mg in the right atrium (n 4) and 3.18 in the left (n 6), unpaired p = 0.0095. Paired over four mice p = 0.090. With all values the right mean is 18.09 and p is 0.108 unpaired and 0.137 paired, which would be not reproduced. "+AC,[OUT,TT],None,True)
T('table1-other-cardiac-no-sex-difference','reproduced',"None of the ten comparisons has p < 0.05 (smallest 0.083, NE in the left ventricle, 3.20 in males and 2.93 in females). All 20 means are within the SDs of Table 1. None of the marked values enters. The result holds without the ventricles that share a catecholamine measurement (p = 0.289 or more), and without male mouse 3 for right atrial NE (p = 0.143).",[TT,"The right ventricle of female mouse 1 has no tissue weight and is not used."],
 [4.94,6.84,3.73,3.01,4.80,5.89,3.18,6.10,3.93,0.45,1.53,3.91,0.42,1.77,3.20,0.55,0.79,2.93,0.51,0.87])
T('dhpg-ne-ratio-atria-ventricles','reproduced',"The ratio is 0.84 in the atria and 0.14 in the ventricles of males, and 0.81 and 0.15 in females. Pooled over sides p is 3.7e-05 and 1.1e-05 unpaired, 0.00057 and 0.0014 paired. The other readings agree, except the right side of females paired (p = 0.072). With all values the males are not significant when pooled (2.36 against 0.14, p = 0.159) and the females are (p = 0.030), which would be partially reproduced. The result holds without the ventricles that share a measurement (pooled p 0.00013 and 5.1e-05). "+AC,[OUT,TT,"How the two sides are treated is open; three readings are run, unpaired and paired."],None,True)
T('combined-atria-higher-in-females','reproduced',"NE, DHPG and ACh are higher in females under reading (b), the mean of the two atria (p = 0.029, 0.0065, 0.010), and (c), content over weight (0.048, 0.0066, 0.040). With sides pooled, reading (a), only NE is (0.039, 0.081, 0.096). With all values DHPG does not differ (p = 0.76 or more), which would be partially reproduced. DHPG in (b) and (c) rests on five males and four females; if a mouse with one value left out is represented by its other atrium, its p is 0.25 and 0.30. How the atria were combined, and which values were left out, is put to the authors.",[OUT,TT,"Readings (b) and (c) use only animals with values for both atria, as an assumption."],None,True)
B('heart-no-dopamine-dopac','data_missing',"The heart sheets of the neurochemistry workbook have no dopamine or DOPAC column, neither values nor entries marked as not detected. Their absence is not a test, as the criterion says.")
T('table2-stellate-no-differences','reproduced',"None of the 16 comparisons has p < 0.05 (smallest 0.185, right NE of males against females), and none does paired by animal (smallest 0.072, NE of females). 15 of the 16 means are within the SDs of Table 2. The other is left NE of males, 55.2 against 61.1 pmol per ganglion; it becomes 61.1 without male mouse 4, and the comparisons it enters stay without a difference (p = 0.678 and 0.118). Without the left ganglia of female mice 3 and 5, which repeat the right ones' measurement, the smallest p is 0.151.",[TT,"All values present are used (O6); none is marked in this sheet.","Right ACh of males has five values, where the paper says n = 6."],
 [55.17,19.70,6.67,6.36,59.04,17.94,6.75,7.10,54.68,20.58,7.24,7.21,61.58,18.42,7.15,7.75])
T('stellate-dopamine-dopac-detected','reproduced',"Dopamine and DOPAC have values in all 24 stellate samples, the lowest 3.98 and 3.48 pmol per ganglion, against a detection limit of about 0.05 pmol (0.15 if the limit is per 100 uL aliquot of the 300 uL homogenate). The left values of female mice 3 and 5 repeat the right ones' measurement.")
T('stellate-no-dhpg','reproduced',"DHPG is entered as \"ND\" in all 24 stellate samples.",["\"ND\" is read as not detected; the workbook does not define it."])
T('figs2-subtype-genes','partially_reproduced',"All six genes differ in the stated direction, and five at p < 0.05 (Ret 0.0091, Ptger3 0.0012, Ltk 0.00012, Slc18a1 0.0018, Npy2r 0.0012). Enc1 has 25.2 CPM in males and 13.1 in females, p = 0.064; it is 50.7 and 33.0 in sMST5 and sMST6 and 15.1 to 19.8 in the other males. On log-CPM its p is 0.024, and in limma 0.0084 unadjusted. No gene of the six has a limma FDR below 0.05.",["Normalized counts are the deposited normalized CPM; the two readings of the criterion give the same test."])

V=['1','2','3','4']
def F(kind,st,**k):
    return dict(kind=kind,**{a:b for a,b in k.items() if a=='about'},statement=st,**{a:b for a,b in k.items() if a!='about'})
def D(kind,st,sev,out=None,about=None):
    d=dict(kind=kind)
    if about: d['about']=about
    d.update(severity=sev,statement=st,versions=V)
    if out: d.update(notebook=NB,output=out)
    return d
f=[D('metadata_error',"In Neurochem_data_individual_mice.xlsx, four pairs of samples share one catecholamine measurement. The NE and DHPG amounts (pmol/mg times mg) of the left ventricle of male mouse 4 equal those of the right ventricle of female mouse 4, and those of the left ventricle of male mouse 5 equal those of the left ventricle of female mouse 5, to more than nine digits, while tissue weights and ACh differ. The left stellate NE, DOPAC and DA of female mice 3 and 5 are the right stellate's times one factor (0.9973 and 0.9941). The files do not say which sample of each pair was measured. The outcomes here do not change without them.",'critical','finding-shared-hplc'),
 D('metadata_error',"Table_3.docx gives six genes the fold difference of a neighbouring row. Xist and Ddx3y, Ntrk3 and Mitf, and 5530601H04Rik and Tcfl5 are exchanged in pairs, against Sheet 1 of Mouse_transcriptome_data.xlsx, whose values are repeated here from the raw counts. Xist, Ddx3y, 5530601H04Rik and Tcfl5 get the wrong sign. Sheet 1 is right and should be used.",'major','finding-table3-exchanged'),
 D('selection_undocumented',"Tables 1 and 2 leave out two values that the neurochemistry workbook does not mark as outliers, the right atrial ACh of male mouse 3 (11.13 pmol/mg) and the left stellate NE of male mouse 4 (25.7 pmol). Without them the means and SDs are those of the tables. The first decides whether right atrial ACh differs between the sexes (p = 0.132 with it, 0.040 without). The marked outliers are shown only by font colour, which is lost when the sheet is read as a table.",'major','finding-unmarked-exclusions','data'),
 D('data_missing',"The per-animal qPCR values behind Figures 3 and 4 are not in the dataset, which has only the figures as images. Nine claims cannot be tested.",'major','finding-not-in-dataset'),
 D('data_missing',"The dataset has no body weights, no dopamine or DOPAC entries for the heart, and no counts for the 29157 genes removed by the filter or for the pooled SCG library. The right ventricle of female mouse 1 has no tissue weight, so its values are division errors.",'minor','finding-not-in-dataset'),
 D('data_missing',"The readme names a gene ontology analysis among the contents, and no file holds one.",'minor','finding-not-in-dataset'),
 D('identifier_missing',"Nothing links the subjects of the RNAseq group, named by SRA run, to the columns of the expression sheet (sFST1 to sMST6). The number at the end of the sample ids differs from the column's number for 6 of 12 samples. The library names in SRA carry the column's number, and the reads per run fit them (correlation 0.98, against 0.46 by the sample ids). The sexes agree.",'minor','finding-sample-link'),
 D('metadata_error',"The subject sheet gives the age of every mouse as 19 weeks, where the readme and the paper say 16 to 19 weeks.",'minor'),
 dict(kind='paper_inconsistency',statement="Table 3 of the paper exchanges the fold differences of three pairs of rows (Xist and Ddx3y, Ntrk3 and Mitf, 5530601H04Rik and Tcfl5), each tied on the adjusted p-value. With the pairs set right, Tcfl5 is higher in males by RNAseq (0.64), as it is by qPCR, and Ntrk3 differs by -0.80, not -0.36."),
 dict(kind='paper_inconsistency',statement="The Results say the genes chosen for qPCR had FDR < 0.2. Kcna2 has 0.2100 and Ret 0.2095 in the authors' own table."),
 dict(kind='paper_inconsistency',statement="Table 2 states n = 6, and the NE of the left stellate in males (61.1 with SD 3.7) is the mean of five animals. The right ACh of males also has five values."),
 dict(kind='paper_inconsistency',statement="The Methods give an average of 60 million raw reads per sample. SRA SRP130366 lists 69.8 million on average over the 12 stellate runs, none below 61 million."),
 dict(kind='methods_unavailable',statement="The paper does not say which values were left out of the neurochemistry tables or by what rule. Which values were left out of Tables 1 and 2, and why? Was the ACh of male mouse 3 left out of the test in the right atrium? The outcomes of table1-right-atrium-dhpg-ach, dhpg-right-over-left-atrium-females, dhpg-ne-ratio-atria-ventricles and combined-atria-higher-in-females depend on it."),
 dict(kind='methods_unavailable',statement="The paper does not say how the left and right atria were combined, or how the sides were treated in the DHPG to NE ratio. Were sides pooled as separate observations, averaged per animal, or summed over tissue weight, and what was done with an animal that had one value left out?"),
 dict(kind='methods_unavailable',statement="Several descriptive statements have no stated measure. What cut is meant by \"among the most highly expressed genes\" (Npy and Gch1 are outside the first 100), what overlap by \"almost identical\", what bound by the pooled sample not \"significantly\" affecting the normalization, and what measure by the match with the younger mice?"),
 dict(kind='methods_unavailable',statement="The pathway analysis is reported without its gene list, background, annotation sets, thresholds or results. Which were used, and what was found?")]
rec=dict(schema_version=3,id='bayles-2018-01',datasets=[dict(archive='sparc',id='208',version='4',doi='10.26275/etae-2vnq',relation='primary')],paper='doi:10.1038/s41598-018-27306-3',date='@D@',entry='bayles-2018',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51973757406')),
 inputs=[dict(what="The number and names of the genes in the annotation the reads were counted on, for gene-filter-counts and sry-not-detected.",source="Ensembl release 86, Mus_musculus.GRCm38.86.gtf.gz, https://ftp.ensembl.org/pub/release-86/gtf/mus_musculus/ (SHA-256 53c1cbc4d1029304f83e0bef88a4cdd5aadd92462a9e3daa5ca128b270a9bb69)"),
  dict(what="The run table of the paper's raw reads (reads per run and library names), for the check of the sample identifiers and the notes of rnaseq-depth-and-mapping. No outcome rests on it.",source="SRA SRP130366, runs SRR6487141 to SRR6487153, read through the ENA portal API")],
 outcomes=o,findings=f)
s=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=100).replace("'@D@'",'2026-12-26')
open('attempts/bayles-2018-01.yaml','w').write(s)
cl=yaml.safe_load(open('claims/bayles-2018.yaml'))['claims']; O={x['claim']:x for x in o}
assert [c['id'] for c in cl]==[c for c in O] or print(set(c['id'] for c in cl)^set(O))
short={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced'}
rows='\n'.join(f"| {c['id']} | {short.get(O[c['id']]['outcome']) or 'Blocked: '+O[c['id']]['blocked_by'].replace('_',' ')}{', on an assumption' if O[c['id']].get('assumed') else ''} |" for c in cl)
open('entries/bayles-2018/README.md','w').write(f"""# Bayles et al. (2018) from SPARC dataset 208

Tests the findings of [Bayles et al. (2018)](https://doi.org/10.1038/s41598-018-27306-3) on
[SPARC:208](https://sparc.science/datasets/208), version 4 ([doi:10.26275/etae-2vnq](https://doi.org/10.26275/etae-2vnq)).
The dataset holds the gene counts and differential expression table of 12 left stellate ganglia, and the neurotransmitter
values of 12 other mice.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

The differential expression analysis repeats the authors' table exactly, from raw counts to FDR. Table 3 of the paper exchanges
the fold differences of three pairs of genes. In the neurochemistry workbook, four pairs of samples share one catecholamine
measurement, and four outcomes rest on leaving out the values the authors marked as outliers.

Checks that passed: the sex of each expression sample by Xist and Ddx3y, whole-number counts, the normalized CPM against the
counts, unique gene ids, no repeated expression profile, and the same data files in all four versions of the dataset.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bayles-2018-01.yaml`](../../attempts/bayles-2018-01.yaml).

- `reproduce_bayles_2018.ipynb`: the analysis. It takes under a minute.
- `stellate.py`: loading the files, and Python versions of TMM, voom with limma, and plotMDS. Other notebooks on this dataset can import it.
""")
from collections import Counter; print(Counter(x['outcome'] for x in o),Counter(x.get('blocked_by') for x in o),len(f), sum(bool(x.get('assumed')) for x in o))
EOF
. $TMPDIR/ex/bin/activate; python $TMPDIR/s/rec.py; python tools/entry.py check entries/bayles-2018; grep -n "—\|rather\|, not " attempts/bayles-2018-01.yaml entries/bayles-2018/{README.md,stellate.py} | head; grep -c "—\|rather" entries/bayles-2018/*.ipynb; git status --short; date -u
```

```
Counter({'reproduced': 17, 'blocked': 14, 'partially_reproduced': 4}) Counter({None: 21, 'data_missing': 11, 'methods_underspecified': 2, 'too_large': 1}) 16 8
0 error(s)
attempts/bayles-2018-01.yaml:567:    Tcfl5 is higher in males by RNAseq (0.64), as it is by qPCR, and Ntrk3 differs by -0.80, not -0.36.
entries/bayles-2018/README.md:46:A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
0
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
?? attempts/bayles-2018-01.yaml
?? entries/bayles-2018/
?? scripts
Sat Dec 26 16:33:23 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR; . ex/bin/activate; cat > s/v.py <<'E'
import requests,io,pandas as pd,re
A='https://api.pennsieve.io/discover/datasets/208/versions'
B='https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/208/'
for v in (1,2,3):
    m=requests.get(f'{A}/{v}/files/browse',params={'path':'files','limit':100}).json()
    print(v,[ (k, m['files'][0].get(k)) for k in m['files'][0]][:14] if v==1 else '')
    for f in m['files']:
        if f['name'] in('subjects.xlsx','samples.xlsx'):
            vid=f.get('s3VersionId') or (re.search('versionId=(.+)',f.get('uri','')) or [None,None])[1]
            if not vid: print('no version id',f['name'],f.get('uri')); continue
            d=pd.read_excel(io.BytesIO(requests.get(B+'files/'+f['name'],params={'versionId':vid}).content)).dropna(axis=1,how='all')
            print(v,f['name'],d.shape); print(d.iloc[[0,1,-2,-1],:14].to_string(max_colwidth=22)); print({c:d[c].unique()[:6].tolist() for c in d if 'age' in str(c).lower()})
E
python s/v.py 2>&1 | cut -c1-420 | head -70
```

```
1 [('name', 'derivative'), ('path', 'files/derivative'), ('size', 26884139), ('type', 'Directory')]
no version id samples.xlsx s3://sparc-prod-aod-discover-publish50-use1/208/files/samples.xlsx
no version id subjects.xlsx s3://sparc-prod-aod-discover-publish50-use1/208/files/subjects.xlsx
2 
no version id samples.xlsx s3://sparc-prod-aod-discover-publish50-use1/208/files/samples.xlsx
no version id subjects.xlsx s3://sparc-prod-aod-discover-publish50-use1/208/files/subjects.xlsx
3 
no version id samples.xlsx s3://sparc-prod-aod-discover-publish50-use1/208/files/samples.xlsx
no version id subjects.xlsx s3://sparc-prod-aod-discover-publish50-use1/208/files/subjects.xlsx
Shell cwd was reset to
```

**Agent**

The API gives no object version for the older sheets, so those three findings will list version 4 only. Next is the final full run and the handover.

**Agent calls Bash**

```bash
. $TMPDIR/ex/bin/activate; python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/s/rec.py'; s=open(p).read()
s=s.replace("rec=dict(schema_version","for i in (5,6,7): f[i]['versions']=['4']\nrec=dict(schema_version",1)
s=s.replace("differs by -0.80, not -0.36.","differs by -0.80, where the table prints -0.36.")
open(p,'w').write(s)
E
python $TMPDIR/s/rec.py; python tools/entry.py all entries/bayles-2018 2>&1 | tail -2 | cut -c1-300; python tools/entry.py handover entries/bayles-2018; ls executed/bayles-2018/handover; grep -c "Result:" executed/bayles-2018/handover/*.ipynb; git diff --stat; grep -A8 "gene ontology analysis among" attempts/bayles-2018-01.yaml; date -u
```

```
Counter({'reproduced': 17, 'blocked': 14, 'partially_reproduced': 4}) Counter({None: 21, 'data_missing': 11, 'methods_underspecified': 2, 'too_large': 1}) 16 8
0 error(s)
pass  reproduce_bayles_2018.ipynb  (18 s)
wrote executed/bayles-2018/handover
bayles-2018.yaml
reproduce_bayles_2018.ipynb
stellate.py
0
  statement: The readme names a gene ontology analysis among the contents, and no file holds one.
  versions:
  - '4'
  notebook: reproduce_bayles_2018.ipynb
  output: finding-not-in-dataset
- kind: identifier_missing
  severity: minor
  statement: Nothing links the subjects of the RNAseq group, named by SRA run, to the columns of the expression
    sheet (sFST1 to sMST6). The number at the end of the sample ids differs from the column's number for
Sat Dec 26 16:34:33 UTC 2026
```

**Agent**

The attempt on bayles-2018 is finished and ready for verification. Of its 35 claims, 17 are reproduced, 4 partially reproduced and 14 blocked. The entry passes its checks, and I have not verified my own work or committed anything.

## 1. Outcomes

A star marks an outcome that rests on a stated assumption.

| Claim | Outcome |
|---|---|
| gene-filter-counts | reproduced* (48795 and 19638) |
| figs1-scg-normalization | reproduced* |
| fig1-sympathetic-genes-high | partially reproduced* (8 of 10 genes in the top 100) |
| noradrenergic-genes-no-sex-difference | reproduced |
| top100-genes-same-in-sexes | reproduced* (94 of 100) |
| sry-not-detected | reproduced |
| fig2-mds-separates-sexes | reproduced |
| de-counts-fdr05 | reproduced (12 and 9, exact) |
| de-counts-fdr20 | reproduced (70 and 34, exact) |
| table3-gene-list | partially reproduced (all 21 genes, 15 of 19 values) |
| table3-sex-chromosomes-and-autosomes | reproduced |
| top8-largest-fold | reproduced |
| figs2-subtype-genes | partially reproduced (5 of 6; Enc1 p = 0.064) |
| table1-right-atrium-dhpg-ach | partially reproduced* (DHPG p = 0.015, ACh p = 0.13) |
| dhpg-right-over-left-atrium-females | reproduced* |
| table1-other-cardiac-no-sex-difference | reproduced |
| dhpg-ne-ratio-atria-ventricles | reproduced* |
| combined-atria-higher-in-females | reproduced* |
| table2-stellate-no-differences | reproduced |
| stellate-dopamine-dopac-detected | reproduced |
| stellate-no-dhpg | reproduced |
| body-weight-sex, heart-no-dopamine-dopac | blocked: data missing |
| Nine qPCR claims (three fig3, three fig4, discussion-tcfl5-twofold-male, qpcr-agrees-with-rnaseq, slc18a1-ntrk3-similar-in-ganglia) | blocked: data missing |
| expression-matches-younger-mice, no-pathway-enrichment | blocked: methods underspecified |
| rnaseq-depth-and-mapping | blocked: too large |

## 2. Findings, assumptions and questions

**The dataset**
- **Expression analysis:** it repeats from the raw counts of the retained genes. My Python version of TMM, voom and limma gives the deposited p-value of every gene to about five digits.
- **Critical:** four pairs of neurochemistry samples share one catecholamine measurement. Two pairs are ventricles of different mice, and two are the left and right ganglia of one mouse. Leaving them out changes no outcome.
- **Major:** Table 3 exchanges the fold differences of three pairs of genes, both in the paper and in `Table_3.docx`. Corrected, Tcfl5 is higher in males by RNAseq, which agrees with the qPCR text.
- **Major:** Tables 1 and 2 leave out two values that the workbook does not mark as outliers. One of them decides whether right atrial ACh differs between the sexes (p = 0.13 with it, 0.040 without).
- **Major:** the per-animal qPCR values are missing.
- **Minor:**
  - Body weights, heart dopamine and DOPAC, the counts of removed genes and of the SCG pool, and the gene ontology results are missing.
  - No table links the subjects to the columns of the expression sheet.
  - Every mouse is listed as 19 weeks old, where the paper says 16 to 19.

**The paper**
- Kcna2 and Ret have an FDR just above the 0.2 the paper gives for choosing genes.
- Table 2 says n = 6 where one mean comes from five animals.
- SRA lists 69.8 M reads per sample, against the paper's 60 M.

**Main assumption.** I left out the three DHPG values the workbook marks "RED text = outlier". The claims file's note O6 says to use all values present. Four outcomes rest on this choice, and the results with all values are shown beside them.

**Questions for the paper's authors**
- Which neurochemistry values were left out, and why?
- How were the left and right atria combined?
- What do "most highly expressed", "almost identical" and "significantly" mean in numbers, and how was the match with younger mice measured?
- What were the inputs, thresholds and results of the pathway analysis?

**Questions for a reader:** none.

## 3. Protocol points

1. The protocol does not say whether an "open detail" in the claims file's header (O6) binds the author when the data hold the authors' own exclusion marks. I treated it as open, recorded the assumption and ran every reading.
2. `gene-filter-counts` could only be tested in part, and blocking it would have blocked every claim that depends on it. I tested what was possible and marked the outcome as assumed.
3. Some claims are marked `data: dataset` although they need the raw reads in SRA, and an author cannot change that field. I blocked the mapping claim as `too_large`, because the reads are public.
4. SRA and Ensembl are not archives the registry reads, and there is no rule for pinning them. I pinned the Ensembl release with a checksum and listed the SRA run accessions.
5. `docs/archives/sparc.md` says the manifest gives every file's SHA-256, but several entries have none. I computed the checksums and compared the main data files with Pennsieve's API, where they match across all four versions.
6. That API gives no object version for older files, so three findings about metadata sheets list version 4 only.
7. The severity table does not cover a wrong summary table beside correct source data. I rated the Table 3 finding `major`.
8. The handover removes the result cells but keeps the text under the findings and blocked claims, so the verifier sees some of my reading in round 1.

## 4. Runtime and failures

The notebook runs in 18 seconds, and the work took about 20 minutes. The first run failed on the missing checksums (point 5), which I fixed. The STAR alignment was not tried: it means 928 M reads and about 30 GB of memory by my estimate, on a 16 GB runner.

`git status` also lists untracked files such as `.bashrc`, `.mcp.json`, `.vscode` and `scripts`. I did not create them, and most look like sandbox placeholders. The workflow should commit only `entries/bayles-2018/` and `attempts/bayles-2018-01.yaml`.

## End of run

47 turns, 14 minutes, $4.75 at API prices, result: success.
