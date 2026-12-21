# escalona-vargas-2015 · author · run 47011435748

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper | head -50
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d004b97b-49ef-482a-b9f8-5c507ead81c8/tool-results/bbk5fyu7g.txt

Preview (first 2KB):
Thu Dec  3 01:33:55 UTC 2026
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
cat claims/escalona-vargas-2015.yaml; ls paper; ls entries/fouke-2025; cat papers/datasets/escalona-vargas-2015.yaml; ls questions | head
```

```
# Claims for Escalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE
# 10(10):e0140894, on PhysioNet mmgdb (1.0.0).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC4624716, JATS
# flattened to paper/10.1371-journal.pone.0140894.txt). Main text, Methods, Table 1, the
# figure legends and the Discussion. The paper has no supplement. No PDF was supplied, so
# Figures 1 to 6 were not seen, only their legends and the sentences that cite them. The
# table of average delays and speeds for subject 202 (Fig 3c) is printed only in the figure
# and its values are not in the text; no claim rests on them.
#
# Code read: none. The paper links no code and names no software. The box plot legends
# ("whiskers extensions are the most extreme data points", "+" markers for outliers) and the
# phrase "Tukey's least significant difference correction" read like MATLAB's boxplot and
# multcompare, but the paper does not say so.
#
# Data the paper used: 36 women at term (37 to 40 weeks) presenting at the Labor and
# Delivery triage unit of UAMS, each recorded once for about 20 minutes, seated and leaning
# forward into the 151 channel SARA magnetometer array, at 250 Hz. 25 recordings were
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -150; wc -l docs/design.md docs/archives.md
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
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A40 "^## PhysioNet" docs/archives.md | head -120; sed -n 1,80p docs/design.md
```

```
444:## PhysioNet
445-
446-- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
447-  Laboratory for Computational Physiology's repository of physiological
448-  signals and clinical data, named by its slug:
449-  `https://physionet.org/content/sleep-accel/1.0.0/` is
450-  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
451-  outside neuroscience: ECG, gait, sleep, respiration, wearables, and tables
452-  from clinical studies. PhysioNet also holds software, challenges and
453-  models, and many projects are a resource with no single paper, so the
454-  registry's list, `targets/physionet.json`, is built from chosen slugs by
455-  `tools/build_physionet_targets.py`, which reads each project's metadata
456-  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
457-  and its files from the version's `SHA256SUMS.txt`. The API names no paper,
458-  and a project's page gives its papers only as prose, so give the paper's
459-  DOI to the builder (`<slug>=<paper DOI>`): the research paper that reports
460-  findings from the data, not PhysioNet's own citation (Goldberger et al.
461-  2000) and not only a data descriptor.
462-- **Open access only.** Every project has an access policy. Only `Open`
463-  projects are targets: anyone can read their files without an account. A
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 484,548p docs/archives.md; grep -n mmgdb -A40 targets/physionet.json | head -80
```

```
that address redirects to the public bucket `physionet-open` on S3
  (`https://physionet-open.s3.amazonaws.com/<slug>/<version>/<path>`), and
  for the rest PhysioNet serves the file itself. Both answer range requests.
  Read tables whole (`pandas.read_csv(url)`), and open larger files with
  `fsspec.open(url, block_size=2**20)`, opening a zip in place with
  `zipfile`. Many projects are in WFDB format: a record is a header
  (`<name>.hea`), one or more signal files (`.dat`) and annotation files
  (`.atr`, `.qrs`, `.ecg` and others), and `RECORDS` lists the records. Read
  them with the `wfdb` package, always with the version in `pn_dir`:
  `wfdb.rdrecord("slp01a", pn_dir="slpdb/1.0.0")`,
  `wfdb.rdann("slp01a", "st", pn_dir="slpdb/1.0.0")`, and `sampfrom` and
  `sampto` for a part of a long record. Some signal files are EDF (`mne`,
  `pyedflib` on bytes read with `fsspec`). Do not download whole datasets to
  disk. The project's page describes the data (`description` in the target
  list is its abstract); a `README`, a data dictionary or a `legend` among
  the files often says more.
- **Checksums.** Each version publishes the SHA-256 of every file in
  `SHA256SUMS.txt` at the top of its files (one line a file:
  `<sha256> <path>`; the file does not list itself). The target list copies
  them, with each file's size, and records the SHA-256 of `SHA256SUMS.txt`
[... 112 more lines not kept]
```

**Agent**

I've read the protocol, claims file and archive notes. The dataset is small (55 files, 0.23 GB, WFDB), so the whole thing can be streamed. Next: the paper and the file list.

**Agent calls Bash**

```bash
python -c "
import json;t=[x for x in json.load(open('targets/physionet.json')) if x['id']=='mmgdb'][0] if isinstance(json.load(open('targets/physionet.json')),list) else None
" 2>&1; python - <<'E'
import json
d=json.load(open('targets/physionet.json'))
L=d if isinstance(d,list) else d.get('targets',d)
t=[x for x in L if x['id']=='mmgdb'][0]
for f in t['files']: print(f['path'],f['size'])
print(t.keys())
E
```

```
202_38w0d.dat 9661440
202_38w0d.hea 8368
203_37w3d.dat 8524800
203_37w3d.hea 8497
204_37w6d.dat 10513920
204_37w6d.hea 8479
205_40w1d.dat 7956480
205_40w1d.hea 8538
207_38w2d.dat 9661440
207_38w2d.hea 8452
209_37w3d.dat 10229760
209_37w3d.hea 8470
210_37w3d.dat 10229760
210_37w3d.hea 8488
211_37w2d.dat 9661440
211_37w2d.hea 8480
212_39w0d.dat 7956480
212_39w0d.hea 8459
213_37w4d.dat 7956480
213_37w4d.hea 8496
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1371-journal.pone.0140894.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d004b97b-49ef-482a-b9f8-5c507ead81c8/tool-results/b37sent13.txt"
}
```

```
1	DOI: 10.1371/journal.pone.0140894
2	Version: as served by europe_pmc
3	Source: europe_pmc (PMC4624716, open access JATS)
4	Stored: 2026-12-02
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Characterizing the Propagation of Uterine Electrophysiological Signals Recorded with a Multi-Sensor Abdominal Array in Term Pregnancies
8	
9	## Abstract
10	
11	The objective of this study was to quantify the number of segments that have contractile activity and determine the propagation speed from uterine electrophysiological signals recorded over the abdomen. The uterine magnetomyographic (MMG) signals were recorded with a 151 channel SARA (SQUID Array for Reproductive Assessment) system from 36 pregnant women between 37 and 40 weeks of gestational age. The MMG signals were scored and segments were classified based on presence of uterine contractile burst activity. The sensor space was then split into four quadrants and in each quadrant signal strength at each sample was calculated using center-of-gravity (COG). To this end, the cross-correlation analysis of the COG was performed to calculate the delay between pairwise combinations of quadrants. The relationship in propagation across the quadrants was quantified and propagation speeds were calculated from the delays. MMG recordings were successfully processed from 25 subjects and the average values of propagation speeds ranged from 1.3–9.5 cm/s, which was within the physiological range. The propagation was observed between both vertical and horizontal quadrants confirming multidirectional propagation. After the multiple pairwise test (99% CI), significant differences in speeds can be observed between certain vertical or horizontal combinations and the crossed pair combinations. The number of segments containing contractile activity in any given quadrant pair with a detectable delay was significantly higher in the lower abdominal pairwise combination as compared to al
[... 386 more lines not kept]
```

**Agent**

Now the example entry format.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 3000 omr.py; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500]);print('----')
print(len(nb['cells']))
print([c['metadata'].get('tags') for c in nb['cells']])
print(nb['metadata'])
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
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | head -150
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
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; grep -n "findings:" -A30 attempts/fouke-2025-01.yaml | head -50; ls schemas 2>/dev/null
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
  deviations:
  - Codes 9 and 11 are assigned as the figure code has them; the stimulus software's conversion
- claim: fig1c-continuous-vs-bouts
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1c-continuous-vs-bouts
  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
  deviations:
[... 115 more lines not kept]
```

**Agent**

Now the data. Let me look at the headers, RECORDS and sensor positions.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import wfdb,fsspec,pandas;print(wfdb.__version__)" 2>&1; curl -sL https://physionet.org/files/mmgdb/1.0.0/RECORDS; curl -sL https://physionet.org/files/mmgdb/1.0.0/202_38w0d.hea | head -30; curl -sL https://physionet.org/files/mmgdb/1.0.0/sensorpositions.hea | head -20
```

Result: the fetched text is not kept.

**Agent**

The records are already at 32 Hz and hold 148 channels (not 151). Setting up a working environment with wfdb.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q wfdb fsspec aiohttp requests pandas numpy scipy matplotlib statsmodels scikit-posthocs PyWavelets 2>&1 | tail -2; python -c "import wfdb;print(wfdb.__version__)"; for f in 202_38w0d 235_39w0d sensorpositions; do curl -sL https://physionet.org/files/mmgdb/1.0.0/$f.hea | grep -v "\.dat"; done; curl -sL https://physionet.org/files/mmgdb/1.0.0/ | head -5; curl -s https://physionet.org/api/v1/project/published/mmgdb/1.0.0/ | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://physionet.org/content/mmgdb/1.0.0/ | python -c "
import sys,re,html
t=sys.stdin.read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','',t))
t=re.sub(r'\n\s*\n+','\n',t)
i=t.find('Background'); print(t[max(0,i-500):i+6000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL https://physionet.org/content/mmgdb/1.0.0/ | python -c "
import sys,re,html
t=sys.stdin.read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>','',t))
t=re.sub(r'\n\s*\n+','\n',t)
i=t.find('Data Description'); print(t[i:i+5000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; for f in figure1.png figure2.png; do curl -sL https://physionet.org/files/mmgdb/1.0.0/$f -o $f; done; python - <<'E'
import wfdb, numpy as np
p=wfdb.rdrecord("sensorpositions",pn_dir="mmgdb/1.0.0")
print(p.p_signal.shape, p.units[:3], p.fs)
P=p.p_signal[0]  # ?
print(p.p_signal)
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls $TMPDIR
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
dev
figure1.png
figure2.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4624716/fullTextXML" -o pmc.xml; ls -la pmc.xml; python - <<'E'
import re
t=open('pmc.xml').read()
refs=re.findall(r'<ref id="(.*?)">(.*?)</ref>',t,re.S)
for i,(rid,r) in enumerate(refs):
    if 22<=i<=28: print(i+1, re.sub(r'<[^>]+>',' ',r).split())
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for d in 10.1088/0967-3334/30/10/006 10.1109/IEMBS.2011.6091489 10.1016/j.neuroimage.2008.07.054 10.1007/s10439-010-0231-z; do curl -s -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22$d%22&format=json&resultType=lite" | python -c "import sys,json;r=json.load(sys.stdin)['resultList']['result'];print([(x.get('pmid'),x.get('pmcid'),x.get('title')[:60],x.get('isOpenAccess'),x.get('inEPMC')) for x in r])"; done
```

Result: the fetched text is not kept.

**Agent**

All four are in PMC. Fetching refs 26, 24 and 27 to read their methods.

**Agent calls Bash**

```bash
cd $TMPDIR; for p in PMC2965828 PMC3428146 PMC2597186; do curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML" -o $p.xml; python - $p <<'E'
import re,sys,html
p=sys.argv[1]
t=open(p+'.xml').read()
t=re.sub(r'<ref-list.*','',t,flags=re.S)
t=re.sub(r'</(p|title|sec)>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>','',t))
t=re.sub(r'\n\s*\n+','\n',t)
open(p+'.txt','w').write(t); print(p,len(t))
E
done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat PMC2965828.txt; for p in PMC2965828 PMC3428146 PMC2597186; do curl -s -m 60 -L "https://pmc.ncbi.nlm.nih.gov/articles/$p/" -A "Mozilla/5.0" -o $p.html; ls -la $p.html; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 1500 PMC2965828.html | tail -c 800; echo; curl -s -m 60 "https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC2965828/unicode" | head -c 500; echo; curl -s -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2965828" | head -c 1000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for p in 2965828 3428146 2597186; do curl -s -m 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=$p" -o P$p.xml; python - P$p <<'E'
import re,sys,html
p=sys.argv[1]
t=open(p+'.xml').read()
t=re.sub(r'<ref-list.*','',t,flags=re.S)
t=re.sub(r'</(p|title|sec|caption)>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>','',t))
t=re.sub(r'\n\s*\n+','\n',t)
open(p+'.txt','w').write(t); print(p,len(t))
E
done; cat P2965828.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '2,200p' P3428146.txt
```

```
National Institute of Biomedical Imaging and Bioengineering : NIBIBR01 EB007264 || EBpmc-status-qastatus0pmc-status-liveyespmc-status-embargonopmc-status-releasedyespmc-prop-open-accessnopmc-prop-olfnopmc-prop-manuscriptyespmc-prop-open-manuscriptyespmc-prop-legally-suppressednopmc-prop-has-pdfyespmc-prop-has-supplementnopmc-prop-pdf-onlynopmc-prop-suppress-copyrightnopmc-prop-is-real-versionnopmc-prop-is-scanned-articlenopmc-prop-preprintnopmc-prop-in-epmcyesI. INTRODUCTION
Premature labor and delivery is an important public health problem as it is the main cause of morbidity and mortality of newborns. One of the major challenges faced by obstetricians is a proper diagnosis of labor which could be useful especially in the prediction of labor for patients at high risk of premature delivery. To date there is no accurate and objective method to predict the onset of labor or to distinguish between false and true labors. At present, the progress of labor is monitored by recording changes in the cervical state and by measuring the rate, duration and amplitude of uterine contraction using tocodynamometer or surface electromyogram (EMG) electrodes.
The uterine contractions are a result of complex electrophysiological phenomena. It has been suggested that the uterine myometrial activity is low throughout pregnancy with significant increase during term or preterm labor [1]. The analysis of serial recordings (e.g., from gestational week 23 onwards), more precisely the analysis of the conduction velocity (CV), might help elucidate the nature of contractions and how the entire mechanism develops throughout the gestation age.
Over the past years the uterine magnetomyogram (MMG) has become one of the most promising biophysical markers for pre-term labor. The MMG recordings have important properties which makes them a suitable candidate for the investigation of the uterine activity: (i) they are independent of tissue conductivity (ii) the detection of the signal outside the bounda
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -i -n "bootstrap\|surrogate\|significan" P2597186.txt | head -30
```

```
2:We propose to use cross-correlation function to determine significant fetal and neonatal evoked responses (ERs).
4:We quantify ERs by cross-correlation between the stimulus time series and the recorded brain signals. The statistical significance of the correlation is calculated by surrogate analysis. For validation of our approach we investigated a model which mimics the generation of ERs. The model assumes a fixed latency of the ER and contains two parameters, ε and λ. Whether or not the system responds to a given stimulus is controlled by ε. The amount to which the system is excited from the base line (background activity) is governed by λ. We demonstrate the technique by applying it to auditory evoked potentials from four fetuses (21 records) between 27-39 weeks of gestational age and four neonates (eight records).
6:The method correctly identified the ER and the latency incorporated in the model. A combined analysis of fetuses and neonates data resulted in a significant negative correlation between age and latency.
8:The analysis of ER, especially for fetal and newborn recordings, should be based on advanced data analysis including the assessment of the significance of responses. The negative correlation between age and latency indicates the neurological maturation.
9:Significance
11:Auditory evoked responsefetal Magnetoencephalogramcross-correlationBootstrappmc-status-qastatus0pmc-status-liveyespmc-status-embargonopmc-status-releasedyespmc-prop-open-accessnopmc-prop-olfnopmc-prop-manuscriptyespmc-prop-open-manuscriptyespmc-prop-legally-suppressednopmc-prop-has-pdfyespmc-prop-has-supplementnopmc-prop-pdf-onlynopmc-prop-suppress-copyrightnopmc-prop-is-real-versionnopmc-prop-is-scanned-articlenopmc-prop-preprintnopmc-prop-in-epmcyesIntroduction
12:The maturation of sensory cortex in newborns and fetuses can be investigated by stimulus evoked responses (ERs) recorded with electroencephalography and magnetoencephalography (e.g. Huottilainen 2005, Eswaran 2005, Chi
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; date -u; python - <<'E'
import time, wfdb, numpy as np, hashlib, fsspec, warnings
warnings.filterwarnings("ignore")
t=time.time()
r=wfdb.rdrecord("202_38w0d",pn_dir="mmgdb/1.0.0")
print(time.time()-t, r.p_signal.shape, r.fs, r.units[:2], r.sig_name[:5], r.comments)
t=time.time()
with fsspec.open("https://physionet.org/files/mmgdb/1.0.0/202_38w0d.dat",block_size=2**20) as f: b=f.read()
print(time.time()-t, len(b), hashlib.sha256(b).hexdigest())
d=np.frombuffer(b,dtype='<i2').reshape(-1,148)
print(np.array_equal(d, r.adc() if hasattr(r,'adc') else d))
print(np.abs(r.p_signal).max(axis=0)[:5], r.p_signal.std(axis=0)[:5])
E
```

```
Thu Dec  3 01:38:40 UTC 2026
21.944435834884644 (32640, 148) 32 ['pT', 'pT'] ['MRQ3', 'MRQ2', 'MRQ1', 'MCQ0', 'MLQ1'] ['Cervical Dilation: 2-3/50/-3', 'Days to deliver after recording: 1', 'Race: W', 'BMI: 33.50', 'Gestation: 38+0']
15.271240711212158 9661440 2a7c60dd1259e9628dbfdf09294d94affe649c12d01c52ac653864adda68e1b2
True
[1.78281579 2.3845389  2.28614138 2.27691032 2.20582194] [0.40308877 0.38439727 0.35233877 0.33886674 0.30276943]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; python - <<'E'
import time, fsspec, hashlib
from concurrent.futures import ThreadPoolExecutor
names=["203_37w3d","204_37w6d","205_40w1d","207_38w2d"]
def get(n):
    with fsspec.open(f"https://physionet.org/files/mmgdb/1.0.0/{n}.dat",block_size=2**20) as f: return len(f.read())
t=time.time()
with ThreadPoolExecutor(4) as ex: print(list(ex.map(get,names)))
print(time.time()-t)
t=time.time()
with fsspec.open("https://physionet-open.s3.amazonaws.com/mmgdb/1.0.0/209_37w3d.dat",block_size=2**20) as f: b=f.read()
print('s3',time.time()-t)
E
```

```
Exit code 1
[8524800, 10513920, 7956480, 9661440]
42.99685502052307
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
aiohttp.client_exceptions.ClientResponseError: 404, message='Not Found', url='https://physionet-open.s3.amazonaws.com/mmgdb/1.0.0/209_37w3d.dat'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/escalona-vargas-2015; cd $TMPDIR; . dev/bin/activate; python -c "import sklearn" 2>&1; uv pip install -q scikit-learn; python -c "import pywt, sklearn; print(pywt.__version__, sklearn.__version__)"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sklearn
ModuleNotFoundError: No module named 'sklearn'
1.8.0 1.9.1
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/escalona-vargas-2015/mmg.py",
 "content": "\"\"\"Loading and measures for the uterine MMG recordings of PhysioNet mmgdb, version 1.0.0.\n\nEscalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE 10(10):e0140894,\ndoi:10.1371/journal.pone.0140894.\n\nThe project holds 25 WFDB records (`<id>_<GA>`), each 147 or 148 SARA channels at 32 Hz in pT,\nalready downsampled, band-pass and notch filtered, with movement segments cut out (the project's\nData Description), and a record `sensorpositions` with the x, y, z (cm) of 149 channels. Files\nare streamed from https://physionet.org/files/mmgdb/1.0.0/ and checked against SHA256SUMS.txt;\nnothing is written to disk.\n\nWhere the parameters come from. \"Paper\" is the Methods, Recordings, paragraphs 1 to 3; ref 24 is\nFurdea et al. 2011 (Conf Proc IEEE EMBC 6025-6028, PMC3428146); ref 26 is Furdea et al. 2009\n(Physiol Meas 30:1051, PMC2965828); ref 27 is Govindan et al. 2008 (NeuroImage 43:521,\nPMC2597186). The paper gives these three only by citation, and says it follows them.\n\n- 30 s non-overlapping windows; a window is active in a quadrant when more than 20% of its\n  sensors show a contractile pattern; pair windows need this in both quadrants: paper, and the\n  claims file's opening comment. A remainder shorter than 30 s at the end is dropped (ref 26,\n  section 2).\n- Contraction detection per sensor (paper: \"for each sensor\"; ref 24, Introduction: \"for each\n  sensor a contraction marker is computed using the power information from the respective\n  sensor\") by the Hilbert-wavelet method of ref 26, section 2: db2 discrete wavelet\n  decomposition with nine levels; the signal rebuilt from the detail coefficients of one level\n  at a time; the mean Hilbert amplitude of each rebuilt signal in each 30 s window, summed over\n  the levels of 0.0625 to 1 Hz (levels 5 to 8 at 32 Hz; ref 26, Results 3.2 and its Figure 2\n  use these four bands); affinity propagation over the windows with similarity minus the\n  squared difference; SNR = max(y) / min(y) (ref 26, eq. 3); threshold fraction\n  T = 1.179 exp(-0.273 SNR) (ref 26, eq. 6), and no burst when SNR <= 1 (ref 26, 3.1). The\n  windows of every cluster whose exemplar exceeds T * SNR (in units of min(y)) are contractile\n  (ref 26: \"the clusters above this threshold are quantified as contractile patterns\"). The\n  preference of affinity propagation is not given in ref 26; scikit-learn's default (median\n  similarity, Frey and Dueck 2007, the paper ref 26 cites) is used, an assumption.\n- Reading (b) of the claims file for detection, `detect_envelope`: the mean Hilbert amplitude of\n  the sensor's signal in each window, a window contractile when it exceeds 1.5 times the\n  sensor's median over windows. The factor 1.5 is this attempt's choice, stated as one.\n- Quadrants: Q1 and Q2 upper, Q3 and Q4 lower, Q1 above Q4 and Q2 above Q3 (claims file,\n  opening comment). The split is at the midpoints of the range (`split=\"range\"`) or at the\n  medians (`split=\"median\"`) of the sensors' x and y; both readings of the claims file. Which\n  side is Q1 only relabels pairs (`relabel`).\n- CoG (ref 24, eq. 2): per sample the sensors' positions (x, y, z) weighted by their Hilbert\n  amplitude (MATLAB `hilbert`, the magnitude of the analytic signal), over all sensors of the\n  quadrant (\"n representing the number of magnetic sensors\"). `weight=\"abs\"` is the Hilbert\n  amplitude, `weight=\"sq\"` its square (claims file, weights (i) and (ii)). `series=\"cog\"` is the\n  3D CoG (ref 24, reading (b) of the claims file); `series=\"strength\"` is the scalar sum of the\n  weights over the quadrant (reading (a)). The Hilbert transform is taken over the whole record.\n- Delay (ref 24, section II.C): the high-dimension cross-correlation\n  C = tr(X'Y) / sqrt(tr(X'X) tr(Y'Y)) between the CoG of the first quadrant held fixed and the\n  CoG of the second shifted by tau, with the same number of samples (window length minus the\n  maximum lag) for every shift. Ref 24 does not say whether the CoGs are centred; a correlation\n  coefficient between CoG positions that are never near zero is only informative when they are\n  centred, so each segment is centred on its own mean, an assumption. Shifts run both ways (ref\n  24 uses the absolute value of negative delays). The delay is the shift of the largest C. The\n  maximum lag is 15 s in ref 24 (`mode=\"within\"`, `max_lag_s=15`); the claims file's readings are\n  20 s (within the window) and the whole window, 30 s, which needs data from outside the window\n  (`mode=\"extended\"`: the window of the first quadrant against the second shifted by up to 30 s\n  either way, as far as the record allows).\n- Significance (ref 27, \"Assessing the statistical significance of CCF\"): 50 surrogates made by\n  shuffling disjoint 1 s blocks of the second series; the delay is significant when the peak C\n  exceeds the largest C of every surrogate at any shift (K = 1, alpha about 0.04).\n- Delays with |delay| <= 0.5 s are \"without delay\" and get no speed (paper, paragraph 3). Speed is\n  the distance between the window-averaged CoGs of the two quadrants over |delay| (paper,\n  paragraph 2), in 3D (`dist3`) or in the x, y plane (`dist2`).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nimport pywt\nimport wfdb\nfrom scipy.signal import hilbert\nfrom sklearn.cluster import AffinityPropagation\n\nSLUG = \"mmgdb\"\nVERSION = \"1.0.0\"\nPN_DIR = f\"{SLUG}/{VERSION}\"\nBASE = f\"https://physionet.org/files/{SLUG}/{VERSION}/\"\nSHA256SUMS_SHA = \"0c4123d133f2d0b38a75ec8d7845fbc406bbf07ad7341bdd226c8e491fb45426\"  # target list\n\nFS = 32                 # Hz, the records' sampling rate (the paper's 32 Hz after downsampling)\nWIN_S = 30              # paper, paragraph 2\nACTIVE_FRACTION = 0.20  # paper, paragraph 2\nNO_DELAY_S = 0.5        # paper, paragraph 3\nLEVELS = (5, 6, 7, 8)   # db2 detail levels for 1-0.5, 0.5-0.25, 0.25-0.125, 0.125-0.0625 Hz (ref 26)\nN_SURROGATES = 50       # ref 27\nBLOCK_S = 1             # ref 27, disjoint one-second blocks\nPAIRS = [\"Q1-Q2\", \"Q1-Q3\", \"Q1-Q4\", \"Q2-Q3\", \"Q2-Q4\", \"Q3-Q4\"]\nORIENTATION = {\"Q1-Q2\": \"horizontal\", \"Q3-Q4\": \"horizontal\", \"Q1-Q4\": \"vertical\",\n               \"Q2-Q3\": \"vertical\", \"Q1-Q3\": \"crossed\", \"Q2-Q4\": \"crossed\"}\n# Left-right reading (b) swaps Q1 with Q2 and Q3 with Q4.\nSWAP = {\"Q1\": \"Q2\", \"Q2\": \"Q1\", \"Q3\": \"Q4\", \"Q4\": \"Q3\"}\n\n\ndef _read(path: str) -> bytes:\n    with fsspec.open(BASE + path, block_size=2**20) as f:\n        return f.read()\n\n\ndef sha256sums() -> dict[str, str]:\n    \"\"\"SHA256SUMS.txt of the version, checked against the target list's checksum.\"\"\"\n    data = _read(\"SHA256SUMS.txt\")\n    assert hashlib.sha256(data).hexdigest() == SHA256SUMS_SHA, \"SHA256SUMS.txt differs\"\n    out = {}\n    for line in data.decode().splitlines():\n        digest, path = line.split(maxsplit=1)\n        out[path.strip()] = digest\n    return out\n\n\ndef record_names() -> list[str]:\n    return [r for r in _read(\"RECORDS\").decode().split() if r != \"sensorpositions\"]\n\n\ndef load_record(name: str, sums: dict[str, str]) -> dict:\n    \"\"\"One record: header with wfdb at the pinned version, signal bytes streamed and checked.\n\n    The .dat is format 16 (little-endian int16, channels interleaved, every channel with\n    baseline 0 in the headers); physical values are digital / gain, as wfdb computes them.\n    \"\"\"\n    head = wfdb.rdheader(name, pn_dir=PN_DIR)\n    raw = _read(f\"{name}.dat\")\n    hea = _read(f\"{name}.hea\")\n    sha = {f\"{name}.dat\": hashlib.sha256(raw).hexdigest(), f\"{name}.hea\": hashlib.sha256(hea).hexdigest()}\n    for path, digest in sha.items():\n        assert sums[path] == digest, f\"{path}: SHA-256 differs from SHA256SUMS.txt\"\n    assert set(head.fmt) == {\"16\"}\n    digital = np.frombuffer(raw, dtype=\"<i2\").reshape(-1, head.n_sig)\n    gain = np.asarray(head.adc_gain, float)\n    base = np.asarray(head.baseline, float)\n    signal = (digital - base) / gain\n    comments = dict(c.split(\":\", 1) for c in head.comments)\n    return {\"name\": name, \"subject\": name.split(\"_\")[0], \"ga\": name.split(\"_\")[1],\n            \"fs\": head.fs, \"n_samples\": head.sig_len, \"channels\": list(head.sig_name),\n            \"units\": sorted(set(head.units)), \"signal\": signal.astype(np.float32),\n            \"comments\": {k.strip(): v.strip() for k, v in comments.items()}, \"sha256\": sha}\n\n\ndef load_positions(sums: dict[str, str]) -> pd.DataFrame:\n    \"\"\"Sensor positions (cm) from the record `sensorpositions`, read with wfdb.\"\"\"\n    for path in (\"sensorpositions.dat\", \"sensorpositions.hea\"):\n        assert hashlib.sha256(_read(path)).hexdigest() == sums[path], path\n    rec = wfdb.rdrecord(\"sensorpositions\", pn_dir=PN_DIR)\n    pos = pd.DataFrame(rec.p_signal.T, index=rec.sig_name, columns=[\"x\", \"y\", \"z\"])\n    pos.attrs[\"units\"] = rec.units\n    return pos\n\n\ndef load_all(names: list[str], sums: dict[str, str], threads: int = 4) -> list[dict]:\n    with ThreadPoolExecutor(threads) as ex:\n        return list(ex.map(lambda n: load_record(n, sums), names))\n"
}
```

```
File created successfully at: entries/escalona-vargas-2015/mmg.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import time, pickle, warnings, numpy as np
warnings.filterwarnings("ignore")
import mmg
t=time.time()
sums=mmg.sha256sums(); names=mmg.record_names(); print(len(names))
pos=mmg.load_positions(sums)
recs=mmg.load_all(names,sums,threads=6)
print(time.time()-t)
pickle.dump((sums,names,pos,recs),open('cache.pkl','wb'))
for r in recs: print(r['name'], r['signal'].shape, r['n_samples']/32/60, r['units'], r['comments'], set(r['channels'])-set(pos.index), set(pos.index)-set(r['channels']))
E
```

```
25
226.27434968948364
202_38w0d (32640, 148) 17.0 ['pT'] {'Cervical Dilation': '2-3/50/-3', 'Days to deliver after recording': '1', 'Race': 'W', 'BMI': '33.50', 'Gestation': '38+0'} set() {'MLP2'}
203_37w3d (28800, 148) 15.0 ['pT'] {'Cervical Dilation': '2/25/high', 'Days to deliver after recording': '24', 'Race': 'B', 'BMI': '29.77', 'Gestation': '37+3'} set() {'MLP2'}
204_37w6d (35520, 148) 18.5 ['pT'] {'Cervical Dilation': '3-4/50/-2', 'Days to deliver after recording': '2', 'Race': 'B', 'BMI': '29.06', 'Gestation': '37+6'} set() {'MLP2'}
205_40w1d (26880, 148) 14.0 ['pT'] {'Cervical Dilation': '3-4/50/-2', 'Days to deliver after recording': '0', 'Race': 'W', 'BMI': '33.46', 'Gestation': '40+1'} set() {'MLP2'}
207_38w2d (32640, 148) 17.0 ['pT'] {'Cervical Dilation': '1-2/25/-3', 'Days to deliver after recording': '4', 'Race': 'H', 'BMI': '29.28', 'Gestation': '38+2'} set() {'MLP2'}
209_37w3d (34560, 148) 18.0 ['pT'] {'Cervical Dilation': '3/50/-3', 'Days to deliver after recording': '10', 'Race': 'W', 'BMI': '37.47', 'Gestation': '37+3'} set() {'MLP2'}
210_37w3d (34560, 148) 18.0 ['pT'] {'Cervical Dilation': '4/*/*', 'Days to deliver after recording': '0', 'Race': 'B', 'BMI': '32.10', 'Gestation': '37+3'} set() {'MLP2'}
211_37w2d (32640, 148) 17.0 ['pT'] {'Cervical Dilation': '1-2/thick/high', 'Days to deliver after recording': '12', 'Race': 'W', 'BMI': '35.07', 'Gestation': '37+2'} set() {'MLP2'}
212_39w0d (26880, 148) 14.0 ['pT'] {'Cervical Dilation': '2-3/50/-2', 'Days to deliver after recording': '1', 'Race': 'W', 'BMI': '37.56', 'Gestation': '39+0'} set() {'MLP2'}
213_37w4d (26880, 148) 14.0 ['pT'] {'Cervical Dilation': 'ft/thick/high', 'Days to deliver after recording': '18', 'Race': 'B', 'BMI': '41.27', 'Gestation': '37+4'} set() {'MLP2'}
214_37w3d (24960, 148) 13.0 ['pT'] {'Cervical Dilation': 'ft/thick/high', 'Days to deliver after recording': '2', 'Race': 'W', 'BMI': '26.65', 'Gestation': '37+3'} set() {'MLP2'}
218_38w0d (26880, 148) 14.0 ['pT'] {'Cervi
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/escalona-vargas-2015/mmg.py <<'E'


# ---------------------------------------------------------------- contraction detection


def n_windows(n_samples: int) -> int:
    return n_samples // (WIN_S * FS)


def window_hilbert_power(signal: np.ndarray) -> np.ndarray:
    """y_s(k) of ref 26: mean Hilbert amplitude per 30 s window, summed over levels 5 to 8.

    Returns (windows, channels). The decomposition runs over the whole record (ref 26 uses nine
    levels, which a 30 s window of 960 samples cannot hold).
    """
    n = signal.shape[0]
    nw = n_windows(n)
    coeffs = pywt.wavedec(signal, "db2", level=9, axis=0)
    y = np.zeros((nw, signal.shape[1]))
    for level in LEVELS:
        kept = [np.zeros_like(c) for c in coeffs]
        kept[-level] = coeffs[-level]
        band = pywt.waverec(kept, "db2", axis=0)[:n]
        amp = np.abs(hilbert(band, axis=0))[: nw * WIN_S * FS]
        y += amp.reshape(nw, WIN_S * FS, -1).mean(axis=1)
    return y


def ap_threshold_marker(y: np.ndarray) -> np.ndarray:
    """Contractile windows of one sensor from its y(k) (ref 26, section 2 and 3.1)."""
    yn = y / y.min()
    snr = yn.max()
    if snr <= 1:
        return np.zeros(len(y), bool)
    frac = 1.179 * np.exp(-0.273 * snr)
    sim = -np.subtract.outer(yn, yn) ** 2
    ap = AffinityPropagation(affinity="precomputed", random_state=0).fit(sim)
    if len(ap.cluster_centers_indices_) == 0:  # did not converge
        return np.zeros(len(y), bool)
    exemplar_value = yn[ap.cluster_centers_indices_][ap.labels_]
    return exemplar_value > frac * snr


def detect_hw(signal: np.ndarray) -> np.ndarray:
    """Hilbert-wavelet detection of ref 26 on each sensor: (windows, channels) bool."""
    y = window_hilbert_power(signal)
    return np.column_stack([ap_threshold_marker(y[:, c]) for c in range(y.shape[1])])


def detect_envelope(signal: np.ndarray, factor: float = 1.5) -> np.ndarray:
    """Reading (b): the window's mean Hilbert amplitude over `factor` times the sensor's median."""
    nw = n_windows(signal.shape[0])
    amp = np.abs(hilbert(signal, axis=0))[: nw * WIN_S * FS]
    m = amp.reshape(nw, WIN_S * FS, -1).mean(axis=1)
    return m > factor * np.median(m, axis=0)


# ---------------------------------------------------------------- quadrants and CoG


def quadrants(pos: pd.DataFrame, split: str = "range") -> pd.Series:
    """Quadrant of each sensor: Q1 upper and negative x, Q2 upper and positive x, Q3 lower and
    positive x, Q4 lower and negative x (Q1 above Q4, Q2 above Q3). Sensors on a split line go
    to the upper or positive-x side."""
    if split == "range":
        cx, cy = (pos.x.min() + pos.x.max()) / 2, (pos.y.min() + pos.y.max()) / 2
    else:
        cx, cy = pos.x.median(), pos.y.median()
    upper, right_x = pos.y >= cy, pos.x >= cx
    q = np.where(upper & ~right_x, "Q1", np.where(upper, "Q2", np.where(right_x, "Q3", "Q4")))
    return pd.Series(q, index=pos.index)


def relabel(pair: str) -> str:
    """Pair name under left-right reading (b)."""
    a, b = (SWAP[q] for q in pair.split("-"))
    return "-".join(sorted([a, b]))


def quadrant_series(amp: np.ndarray, xyz: np.ndarray, idx: np.ndarray, series: str, weight: str):
    """CoG (samples, 3) or scalar strength (samples, 1) of one quadrant, and its CoG."""
    w = amp[:, idx] if weight == "abs" else amp[:, idx] ** 2
    total = w.sum(axis=1)
    cog = (w @ xyz[idx]) / total[:, None]
    return (cog if series == "cog" else total[:, None]), cog


# ---------------------------------------------------------------- delay


def _unit_segments(z: np.ndarray, m: int, starts: np.ndarray) -> np.ndarray:
    """Centred segments z[s:s+m] for each start, scaled to unit Frobenius norm: (starts, m, d)."""
    seg = np.lib.stride_tricks.sliding_window_view(z, m, axis=0)[starts]  # (s, d, m)
    seg = seg - seg.mean(axis=2, keepdims=True)
    norm = np.sqrt((seg ** 2).sum(axis=(1, 2), keepdims=True))
    return seg / np.where(norm > 0, norm, np.inf)


def hdcc_within(a: np.ndarray, b: np.ndarray, lag: int) -> np.ndarray:
    """C(tau), tau = -lag..lag, inside one window (ref 24): segments of len(a) - lag samples."""
    m = len(a) - lag
    starts = np.arange(lag + 1)
    ua, ub = _unit_segments(a, m, starts), _unit_segments(b, m, starts)
    pos = np.einsum("dm,sdm->s", ua[0], ub)        # b shifted forward: tau >= 0
    neg = np.einsum("dm,sdm->s", ub[0], ua)        # a shifted forward: tau <= 0
    return np.concatenate([neg[:0:-1], pos])


def hdcc_extended(a_win: np.ndarray, b_ext: np.ndarray, offset: int, lag_lo: int, lag_hi: int):
    """C(tau) for the whole window of a against b shifted by tau, b_ext holding the samples
    around the window (b_ext[offset] is the window's first sample); tau = lag_lo..lag_hi."""
    m = len(a_win)
    ua = _unit_segments(a_win, m, np.array([0]))[0]
    ub = _unit_segments(b_ext, m, np.arange(offset + lag_lo, offset + lag_hi + 1))
    return np.einsum("dm,sdm->s", ua, ub)


def block_shuffle(z: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Shuffle disjoint 1 s blocks (ref 27); a remainder shorter than a block stays at the end."""
    n_blocks = len(z) // (BLOCK_S * FS)
    cut = n_blocks * BLOCK_S * FS
    blocks = z[:cut].reshape(n_blocks, BLOCK_S * FS, -1)[rng.permutation(n_blocks)]
    return np.concatenate([blocks.reshape(cut, -1), z[cut:]])


# ---------------------------------------------------------------- one recording


def analyse_record(rec: dict, pos: pd.DataFrame, active: np.ndarray, split: str, series: str,
                   weight: str, mode: str, max_lag_s: float, rng: np.random.Generator | None,
                   amp: np.ndarray | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Per pair and window: activity fractions, and for windows active in both quadrants the
    delay, peak C, significance (when `rng` is given), distances and speed.

    `active` is the (windows, channels) contractile marker of the record's channels. Returns the
    table of pair windows and a table of window fractions per quadrant.
    """
    chans = [c for c in rec["channels"] if c in pos.index]
    col = [rec["channels"].index(c) for c in chans]
    xyz = pos.loc[chans, ["x", "y", "z"]].to_numpy()
    quad = quadrants(pos, split).loc[chans].to_numpy()
    if amp is None:
        amp = np.abs(hilbert(rec["signal"][:, col].astype(float), axis=0))
    act = active[:, col]
    nw, n = act.shape[0], WIN_S * FS
    lag = int(round(max_lag_s * FS))
    qs = {q: np.flatnonzero(quad == q) for q in ["Q1", "Q2", "Q3", "Q4"]}
    frac = pd.DataFrame({q: act[:, i].mean(axis=1) for q, i in qs.items()})
    anyact = pd.DataFrame({q: act[:, i].any(axis=1) for q, i in qs.items()})
    ser, cogs = {}, {}
    for q, i in qs.items():
        ser[q], cogs[q] = quadrant_series(amp, xyz, i, series, weight)
    rows = []
    for pair in PAIRS:
        qa, qb = pair.split("-")
        for k in range(nw):
            fa, fb = frac.at[k, qa], frac.at[k, qb]
            row = {"subject": rec["subject"], "pair": pair, "window": k, "frac_a": fa, "frac_b": fb,
                   "any_a": bool(anyact.at[k, qa]), "any_b": bool(anyact.at[k, qb]),
                   "active": fa > ACTIVE_FRACTION and fb > ACTIVE_FRACTION}
            if row["active"]:
                s0 = k * n
                a, b = ser[qa][s0:s0 + n], ser[qb][s0:s0 + n]
                if mode == "within":
                    c = hdcc_within(a, b, lag)
                    taus = np.arange(-lag, lag + 1)
                else:
                    lo, hi = max(-lag, -s0), min(lag, len(ser[qb]) - (s0 + n))
                    ext0 = s0 + lo
                    b_ext = ser[qb][ext0: s0 + n + hi]
                    c = hdcc_extended(a, b_ext, -lo, lo, hi)
                    taus = np.arange(lo, hi + 1)
                j = int(np.nanargmax(c))
                row.update(delay=taus[j] / FS, c_peak=float(c[j]))
                if rng is not None:
                    limit = -np.inf
                    for _ in range(N_SURROGATES):
                        if mode == "within":
                            cs = hdcc_within(a, block_shuffle(b, rng), lag)
                        else:
                            cs = hdcc_extended(a, block_shuffle(b_ext, rng), -lo, lo, hi)
                        limit = max(limit, np.nanmax(cs))
                    row.update(c_limit=limit, significant=bool(c[j] > limit))
                ca, cb = cogs[qa][s0:s0 + n].mean(axis=0), cogs[qb][s0:s0 + n].mean(axis=0)
                row.update(dist3=float(np.linalg.norm(ca - cb)), dist2=float(np.linalg.norm(ca[:2] - cb[:2])))
            rows.append(row)
    out = pd.DataFrame(rows)
    if "delay" in out:
        out["with_delay"] = out.delay.abs() > NO_DELAY_S
    frac["subject"] = rec["subject"]
    return out, frac
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import time, pickle, warnings, numpy as np, pandas as pd
warnings.filterwarnings("ignore")
import mmg
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
r=recs[0]
t=time.time(); act=mmg.detect_hw(r['signal'].astype(float)); print('hw',time.time()-t, act.shape, act.mean())
print('per window frac', act.mean(1).round(2))
t=time.time(); env=mmg.detect_envelope(r['signal'].astype(float)); print('env',time.time()-t, env.mean())
print('per window frac', env.mean(1).round(2))
q=mmg.quadrants(pos,'range'); print(q.value_counts()); print(mmg.quadrants(pos,'median').value_counts())
for mode,L in [('within',15),('within',20),('extended',30)]:
    t=time.time(); out,frac=mmg.analyse_record(r,pos,act,'range','cog','abs',mode,L,None); print(mode,L,time.time()-t)
    a=out[out.active]; print(a.groupby('pair').agg(n=('delay','size'),wd=('with_delay','sum'),dmin=('delay',lambda x: x.abs().min()),dmax=('delay',lambda x:x.abs().max()),dist=('dist3','median')))
t=time.time(); out,frac=mmg.analyse_record(r,pos,act,'range','cog','abs','within',15,np.random.default_rng(1)); print('boot',time.time()-t, out.significant.sum(), out.active.sum())
E
```

```
hw 1.2249953746795654 (34, 148) 0.8046502384737679
per window frac [0.95 0.82 0.93 0.82 0.88 0.95 0.95 0.85 0.92 0.77 0.82 0.9  0.91 0.42
 0.79 0.64 0.7  0.98 0.93 0.77 0.92 0.43 0.8  0.86 0.7  0.93 0.68 0.85
 0.91 0.64 0.3  0.93 0.71 1.  ]
env 0.15300273895263672 0.13116057233704292
per window frac [0.1  0.06 0.26 0.18 0.18 0.36 0.15 0.   0.18 0.03 0.21 0.23 0.06 0.
 0.07 0.03 0.   0.16 0.14 0.15 0.18 0.   0.13 0.27 0.09 0.3  0.   0.16
 0.13 0.   0.   0.12 0.05 0.48]
Q1    48
Q2    42
Q4    32
Q3    27
Name: count, dtype: int64
Q1    39
Q3    39
Q2    36
Q4    35
Name: count, dtype: int64
within 15 3.031363010406494
        n  wd     dmin      dmax       dist
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import pickle, warnings, numpy as np
warnings.filterwarnings("ignore")
import mmg
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
for r in recs[:4]:
    y=mmg.window_hilbert_power(r['signal'].astype(float))
    snr=(y.max(0)/y.min(0)); thr=1.179*np.exp(-0.273*snr)*snr
    print(r['name'], np.percentile(snr,[0,25,50,75,100]).round(2), 'thr(in min units)',np.percentile(thr,[0,50,100]).round(2))
    yn=y/y.min(0); print('  frac windows above thr', (yn>thr).mean().round(2), ' frac above 0.5*max', (y>0.5*y.max(0)).mean().round(2))
E
```

```
202_38w0d [ 2.16  3.47  4.29  5.97 39.34] thr(in min units) [0.   1.53 1.59]
  frac windows above thr 0.81  frac above 0.5*max 0.51
203_37w3d [ 2.29  3.29  3.73  4.36 12.  ] thr(in min units) [0.53 1.57 1.59]
  frac windows above thr 0.64  frac above 0.5*max 0.45
204_37w6d [ 3.16  4.59  5.35  7.11 42.31] thr(in min units) [0.   1.46 1.59]
  frac windows above thr 0.82  frac above 0.5*max 0.28
205_40w1d [ 2.85  4.81  5.65  6.48 11.19] thr(in min units) [0.62 1.42 1.59]
  frac windows above thr 0.8  frac above 0.5*max 0.26
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/escalona-vargas-2015 && python - <<'E'
s=open('mmg.py').read()
start=s.index('def _unit_segments')
end=s.index('def block_shuffle')
new='''def _corr_valid(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """C between a (m, d) and every segment b[s:s+m] (s = 0..len(b)-m), both centred.

    The numerator is the trace of the product (ref 24, eq. 3) summed over the d coordinates; the
    segment means and norms of b come from cumulative sums, so C equals the centred
    tr(X'Y) / sqrt(tr(X'X) tr(Y'Y)) of each segment pair.
    """
    m = len(a)
    ac = a - a.mean(axis=0)
    num = sum(np.correlate(b[:, d], ac[:, d], mode="valid") for d in range(a.shape[1]))
    c1 = np.vstack([np.zeros((1, b.shape[1])), np.cumsum(b, axis=0)])
    c2 = np.vstack([np.zeros((1, b.shape[1])), np.cumsum(b * b, axis=0)])
    s1, s2 = c1[m:] - c1[:-m], c2[m:] - c2[:-m]
    var_b = np.clip((s2 - s1 ** 2 / m).sum(axis=1), 0, None)
    den = np.sqrt((ac ** 2).sum() * var_b)
    return np.divide(num, den, out=np.full(len(num), np.nan), where=den > 0)


def hdcc_within(a: np.ndarray, b: np.ndarray, lag: int) -> np.ndarray:
    """C(tau), tau = -lag..lag, inside one window (ref 24): segments of len(a) - lag samples,
    a[0:m] against b[tau:tau+m] for tau >= 0 and b[0:m] against a[-tau:-tau+m] for tau < 0."""
    m = len(a) - lag
    pos = _corr_valid(a[:m], b)
    neg = _corr_valid(b[:m], a)
    return np.concatenate([neg[:0:-1], pos])


def hdcc_extended(a_win: np.ndarray, b_ext: np.ndarray, offset: int, lag_lo: int, lag_hi: int):
    """C(tau) for the whole window of a against b shifted by tau, b_ext holding the samples
    around the window (b_ext[offset] is the window's first sample); tau = lag_lo..lag_hi."""
    return _corr_valid(a_win, b_ext[offset + lag_lo: offset + lag_hi + len(a_win)])


'''
open('mmg.py','w').write(s[:start]+new+s[end:])
E
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import time, pickle, warnings, numpy as np
warnings.filterwarnings("ignore")
import mmg
rng=np.random.default_rng(0)
a=rng.normal(size=(960,3)); b=np.roll(a,64,axis=0)+0.5*rng.normal(size=(960,3))
c=mmg.hdcc_within(a,b,480); print(np.argmax(c)-480, c.max())
c=mmg.hdcc_within(b,a,480); print(np.argmax(c)-480)
# brute check
def brute(a,b,L):
    m=len(a)-L; out=[]
    for t in range(-L,L+1):
        X=a[max(0,-t):max(0,-t)+m]; Y=b[max(0,t):max(0,t)+m]; X=X-X.mean(0); Y=Y-Y.mean(0)
        out.append((X*Y).sum()/np.sqrt((X*X).sum()*(Y*Y).sum()))
    return np.array(out)
print(np.abs(brute(a,b,480)-mmg.hdcc_within(a,b,480)).max())
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
r=recs[0]; act=mmg.detect_hw(r['signal'].astype(float))
t=time.time(); out,frac=mmg.analyse_record(r,pos,act,'range','cog','abs','within',15,np.random.default_rng(1)); print('boot',time.time()-t, out.significant.sum(), out.active.sum())
t=time.time(); out,frac=mmg.analyse_record(r,pos,act,'range','cog','abs','extended',30,np.random.default_rng(1)); print('boot ext',time.time()-t, out.significant.sum(), out.active.sum())
E
```

```
64 0.8914742368068236
-64
6.661338147750939e-16
boot 4.8305745124816895 51 195
boot ext 9.784255981445312 74 195
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cat >> entries/escalona-vargas-2015/mmg.py <<'E'


# ---------------------------------------------------------------- all recordings, all readings

DETECTIONS = ("hw", "env")
SPLITS = ("range", "median")
SERIES = (("cog", "abs"), ("cog", "sq"), ("strength", "abs"), ("strength", "sq"))
LAGS = (("within", 15.0), ("within", 20.0), ("extended", 30.0))
PRIMARY = {"detection": "hw", "split": "range", "series": "cog", "weight": "abs", "mode": "within",
           "max_lag_s": 15.0}


def all_configs() -> list[dict]:
    return [{"detection": d, "split": s, "series": se, "weight": w, "mode": m, "max_lag_s": l}
            for d in DETECTIONS for s in SPLITS for se, w in SERIES for m, l in LAGS]


def one_factor_configs() -> list[dict]:
    """The primary reading and each reading that differs from it in one detail."""
    out = [dict(PRIMARY)]
    for c in all_configs():
        if sum(c[k] != PRIMARY[k] for k in ("detection", "split", "series", "weight")) + \
                ((c["mode"], c["max_lag_s"]) != (PRIMARY["mode"], PRIMARY["max_lag_s"])) == 1:
            out.append(c)
    return out


def config_name(c: dict) -> str:
    return f"{c['detection']}/{c['split']}/{c['series']}-{c['weight']}/{c['mode']}{c['max_lag_s']:g}"


def prepare(rec: dict, pos: pd.DataFrame) -> dict:
    """Hilbert amplitude and both contraction markers of one record."""
    chans = [c for c in rec["channels"] if c in pos.index]
    col = [rec["channels"].index(c) for c in chans]
    sig = rec["signal"].astype(float)
    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": detect_hw(sig), "env": detect_envelope(sig)}


def _run_record(args):
    rec, pos, prep, configs, seeds = args
    tables, fracs = [], []
    for c in configs:
        seed = seeds.get(config_name(c))
        rng = None if seed is None else np.random.default_rng([seed, int(rec["subject"])])
        out, frac = analyse_record(rec, pos, prep[c["detection"]], c["split"], c["series"], c["weight"],
                                   c["mode"], c["max_lag_s"], rng, amp=prep["amp"])
        out["config"] = frac["config"] = config_name(c)
        tables.append(out)
        fracs.append(frac)
    return pd.concat(tables), pd.concat(fracs)


def run(recs: list[dict], pos: pd.DataFrame, preps: list[dict], configs: list[dict],
        seeds: dict[str, int] | None = None, workers: int = 4) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Every config on every record. `seeds` maps a config name to the seed of its bootstrap;
    configs not in it are run without the bootstrap. Each record draws from its own generator,
    seeded with (seed, subject id)."""
    from concurrent.futures import ProcessPoolExecutor
    seeds = seeds or {}
    jobs = [(r, pos, p, configs, seeds) for r, p in zip(recs, preps)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_run_record, jobs))
    return pd.concat([r[0] for r in res], ignore_index=True), pd.concat([r[1] for r in res], ignore_index=True)
E
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import time, pickle, warnings, numpy as np, resource
warnings.filterwarnings("ignore")
import mmg
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
t=time.time(); preps=[mmg.prepare(r,pos) for r in recs]; print('prep',time.time()-t)
cfgs=mmg.all_configs(); print(len(cfgs), len(mmg.one_factor_configs()))
t=time.time(); tab,fr=mmg.run(recs[:4],pos,preps[:4],cfgs[:6]); print('6 cfg 4 subj',time.time()-t)
t=time.time(); tab,fr=mmg.run(recs[:4],pos,preps[:4],[mmg.PRIMARY],{mmg.config_name(mmg.PRIMARY):1}); print('boot 4 subj',time.time()-t)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump(preps,open('preps.pkl','wb'))
E
```

```
Thu Dec  3 01:50:13 UTC 2026
prep 35.98569583892822
48 7
6 cfg 4 subj 3.7228667736053467
boot 4 subj 8.459717273712158
1.89056 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import time, pickle, warnings, numpy as np, zlib
warnings.filterwarnings("ignore")
import mmg
sums,names,pos,recs=pickle.load(open('cache.pkl','rb')); preps=pickle.load(open('preps.pkl','rb'))
t=time.time(); tab,fr=mmg.run(recs,pos,preps,mmg.all_configs()); print('all',time.time()-t)
seed=zlib.crc32(b"escalona-vargas-2015/example-subject-202")
of=mmg.one_factor_configs()
t=time.time(); tb,fb=mmg.run(recs,pos,preps,of,{mmg.config_name(c):seed for c in of}); print('boot',time.time()-t)
pickle.dump((tab,fr,tb,fb),open('res.pkl','wb'))
E
```

```
all 94.99801278114319
boot 299.98325872421265
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/escalona-vargas-2015/mmg.py <<'E'


# ---------------------------------------------------------------- claim measures


def segments(tab: pd.DataFrame, config: str, lr: str = "a", boot: str = "all", dist: str = "dist3"):
    """Active pair windows of one config, with pair names under left-right reading `lr`, the
    bootstrap reading `boot` ("sig": only significant delays count as detected; "all": every
    peak), and speed = distance / |delay| for windows with delay."""
    t = tab[(tab.config == config) & tab.active].copy()
    if lr == "b":
        t["pair"] = t.pair.map(relabel)
    t["detected"] = t.significant.astype(bool) if boot == "sig" else True
    t["with_delay"] = t.detected & (t.delay.abs() > NO_DELAY_S)
    t["dist"] = t[dist]
    t["speed"] = np.where(t.with_delay, t.dist / t.delay.abs(), np.nan)
    return t


def pair_speeds(seg: pd.DataFrame) -> pd.DataFrame:
    """Mean speed per subject and pair over the windows with delay (subjects x pairs, NaN where
    there is none)."""
    return seg[seg.with_delay].groupby(["subject", "pair"]).speed.mean().unstack().reindex(columns=PAIRS)


def grand_average(seg: pd.DataFrame, how: str) -> pd.Series:
    """Per-subject grand average speed: (a) over all windows with delay, (b) mean of pair means."""
    if how == "a":
        return seg[seg.with_delay].groupby("subject").speed.mean()
    return pair_speeds(seg).mean(axis=1)


def counts(tab: pd.DataFrame, config: str, subjects: list[str], lr: str = "a", boot: str = "all"):
    """Per subject and pair: windows with more than 20% active in both quadrants, the two
    readings of the "< 20%" class, and windows with and without delay."""
    t = tab[tab.config == config].copy()
    if lr == "b":
        t["pair"] = t.pair.map(relabel)
    both_any = t.any_a & t.any_b
    t["gt20"] = t.active
    t["lt20_a"] = both_any & ~t.active
    t["lt20_b"] = both_any & (t.frac_a < ACTIVE_FRACTION) & (t.frac_b < ACTIVE_FRACTION)
    seg = segments(tab, config, lr, boot)
    t["with_delay"] = False
    t["without_delay"] = False
    key = ["subject", "pair", "window"]
    t = t.set_index(key)
    s = seg.set_index(key)
    t.loc[s.index, "with_delay"] = s.with_delay
    t.loc[s.index, "without_delay"] = s.detected & ~s.with_delay
    g = t.reset_index().groupby(["subject", "pair"])[["gt20", "lt20_a", "lt20_b", "with_delay", "without_delay"]].sum()
    full = pd.MultiIndex.from_product([subjects, PAIRS], names=["subject", "pair"])
    return g.reindex(full, fill_value=0)


def kw_posthoc(groups: dict[str, np.ndarray], alpha: float = 0.01) -> tuple[float, float, pd.DataFrame]:
    """Kruskal-Wallis over the groups, then every pair of groups compared on mean ranks.

    The standard error of a difference of mean ranks is sqrt(N(N+1)/12 (1/ni + 1/nj)), with the
    tie correction of the Kruskal-Wallis statistic. Reading (a), Tukey-Kramer: significant when
    |diff| / se exceeds the studentized range quantile q(1 - alpha; k, inf) / sqrt(2), as MATLAB's
    multcompare does after kruskalwallis. Reading (b), Fisher's least significant difference:
    when it exceeds the normal quantile z(1 - alpha/2), uncorrected.
    """
    from scipy import stats
    names = list(groups)
    vals = np.concatenate([groups[g] for g in names])
    lab = np.concatenate([[g] * len(groups[g]) for g in names])
    h, p = stats.kruskal(*[groups[g] for g in names])
    ranks = stats.rankdata(vals)
    n_all = len(vals)
    _, tie_counts = np.unique(vals, return_counts=True)
    tie = 1 - (tie_counts ** 3 - tie_counts).sum() / (n_all ** 3 - n_all)
    mean_rank = {g: ranks[lab == g].mean() for g in names}
    q = stats.studentized_range.ppf(1 - alpha, len(names), 1e6) / np.sqrt(2)
    z = stats.norm.ppf(1 - alpha / 2)
    rows = []
    for i, gi in enumerate(names):
        for gj in names[i + 1:]:
            se = np.sqrt(tie * n_all * (n_all + 1) / 12 * (1 / len(groups[gi]) + 1 / len(groups[gj])))
            d = mean_rank[gi] - mean_rank[gj]
            rows.append({"a": gi, "b": gj, "rank_diff": d, "z": d / se, "tukey": abs(d / se) > q, "lsd": abs(d / se) > z})
    return h, p, pd.DataFrame(rows)
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; cat > explore.py <<'E'
import pickle, warnings, numpy as np, pandas as pd, itertools
warnings.filterwarnings("ignore")
import mmg
pd.set_option("display.width",250); pd.set_option("display.max_rows",500); pd.set_option("display.max_columns",40)
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
tab,fr,tb,fb=pickle.load(open('res.pkl','rb'))
subjects=[r['subject'] for r in recs]
rows=[]
for boot,T in [("all",tab),("sig",tb)]:
  for cfg in T.config.unique():
    for lr in "ab":
      for dist in ["dist3","dist2"]:
        seg=mmg.segments(T,cfg,lr,boot,dist)
        ps=mmg.pair_speeds(seg)
        med=ps.median()
        ga={g:mmg.grand_average(seg,g) for g in "ab"}
        s202=seg[(seg.subject=="202")&seg.with_delay]
        groups={p:ps[p].dropna().values for p in mmg.PAIRS}
        h,p,ph=mmg.kw_posthoc(groups)
        def sig(a,b,col):
            r=ph[((ph.a==a)&(ph.b==b))|((ph.a==b)&(ph.b==a))].iloc[0]; return bool(r[col])
        within=[sig("Q1-Q2","Q3-Q4","tukey"),sig("Q1-Q4","Q2-Q3","tukey"),sig("Q1-Q3","Q2-Q4","tukey")]
        cross=[(sig(v,c,col) and med[c]>med[v]) for col in ["tukey","lsd"] for v in ["Q1-Q4","Q3-Q4"] for c in ["Q1-Q3","Q2-Q4"]]
        allsp=seg[seg.with_delay].speed
        rows.append(dict(boot=boot,cfg=cfg,lr=lr,dist=dist,
          n202=len(s202), d202=(s202.delay.abs().min(),s202.delay.abs().max()) if len(s202) else None,
          dist202=(s202.dist.min(),s202.dist.max()) if len(s202) else None,
          maj202=s202.pair.isin(["Q1-Q3","Q1-Q4","Q3-Q4"]).mean() if len(s202) else np.nan,
          ga_a=(ga['a'].min(),ga['a'].max()), ga_b=(ga['b'].min(),ga['b'].max()),
          med=tuple(med.round(2)), n_in=sum(abs(med[k]-v)<=0.1*v for k,v in zip(mmg.PAIRS,[4.03,4.44,2.36,3.30,4.06,2.36])),
          kw_p=p, within_sig=sum(within), cross_tk=sum(cross[:4]), cross_lsd=sum(cross[4:]),
          vmax=allsp.max(), n20=(allsp>20).sum(), n30=(allsp>30).sum()))
R=pd.DataFrame(rows)
pickle.dump(R,open('R.pkl','wb'))
E
python explore.py; python - <<'E'
import pickle,pandas as pd
pd.set_option("display.width",300); pd.set_option("display.max_rows",500); pd.set_option("display.max_columns",40); pd.set_option("display.max_colwidth",40)
R=pickle.load(open('R.pkl','rb'))
r=R[(R.lr=='a')&(R.dist=='dist3')]
print(r.drop(columns=['lr','dist']).round(3).to_string())
E
```

```
boot                                 cfg  n202                 d202                 dist202  maj202                   ga_a                   ga_b                                   med  n_in   kw_p  within_sig  cross_tk  cross_lsd    vmax  n20  n30
0    all           hw/range/cog-abs/within15   181       (0.5625, 15.0)   (8.896598, 23.683602)   0.503   (3.383704, 5.218109)   (3.385545, 5.131799)  (3.59, 5.12, 4.34, 3.01, 4.95, 3.31)     1  0.000           0         2          2  41.128  104   27
4    all           hw/range/cog-abs/within20   187       (0.5625, 20.0)   (8.896598, 23.683602)   0.487    (2.49565, 4.497214)   (2.488088, 4.516196)    (3.1, 4.2, 3.25, 3.08, 4.13, 2.42)     4  0.000           0         2          4  45.920   83   20
8    all         hw/range/cog-abs/extended30   189      (1.34375, 30.0)   (8.896598, 23.683602)   0.487   (1.884668, 3.455648)   (1.889737, 3.404448)  (2.35, 2.65, 2.16, 1.84, 2.99, 1.75)     1  0.000           0         1          3  48.372   54   10
12   all            hw/range/cog-sq/within15   182      (0.53125, 15.0)   (4.531981, 24.090366)   0.505   (2.881656, 5.961943)    (2.876983, 6.06265)  (4.12, 4.41, 3.61, 2.99, 4.91, 2.94)     3  0.000           1         2          3  43.161   90   16
16   all            hw/range/cog-sq/within20   185        (0.875, 20.0)   (4.531981, 24.090366)   0.503   (2.405139, 4.818332)   (2.387293, 4.719958)  (3.03, 4.09, 2.52, 2.56, 3.85, 2.25)     4  0.000           0         4          4  45.656   76   11
20   all          hw/range/cog-sq/extended30   189       (0.5625, 30.0)   (4.531981, 24.090366)   0.508   (1.830646, 2.902581)   (1.829277, 2.972996)   (2.67, 2.56, 2.12, 1.8, 2.65, 1.79)     0  0.000           1         2          2  39.084   35    6
24   all      hw/range/strength-abs/within15   130      (0.53125, 15.0)     (9.2417, 23.683602)   0.546   (3.719866, 6.893885)   (3.700044, 6.618609)   (4.93, 5.75, 4.88, 4.01, 6.26, 3.5)     0  0.000           0         2          3  42.79
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import pickle,pandas as pd, numpy as np
pd.set_option("display.width",300); pd.set_option("display.max_rows",500); pd.set_option("display.max_columns",40)
R=pickle.load(open('R.pkl','rb'))
# fig4a: both ends in tolerance
def ok4a(t): return 1.17<=t[0]<=1.43 and 8.55<=t[1]<=10.45
R['4a']=R.ga_a.map(ok4a)|R.ga_b.map(ok4a)
print('4a any', R['4a'].sum(), R[R['4a']][['boot','cfg','lr','dist','ga_a','ga_b']])
print('median n_in max', R.n_in.max()); print(R[R.n_in>=5][['boot','cfg','lr','dist','med','n_in']])
print('cross 4', R[(R.cross_tk==4)|(R.cross_lsd==4)][['boot','cfg','lr','dist','cross_tk','cross_lsd']])
# 202
def ok202(r):
    if r.d202 is None: return False
    return 0.9<=r.d202[0]<=1.1 and 14.4<=r.d202[1]<=17.6 and 9.9<=r.dist202[0]<=12.1 and 23.4<=r.dist202[1]<=28.6
R['r202']=R.apply(ok202,axis=1)
print('202 ranges ok', R[R.r202][['boot','cfg','lr','dist','d202','dist202','maj202']])
E
```

```
Thu Dec  3 01:59:04 UTC 2026
4a any 16     boot                               cfg lr   dist                   ga_a                   ga_b
120  all   env/range/strength-abs/within15  a  dist3   (1.279809, 9.208559)  (1.439633, 11.721877)
121  all   env/range/strength-abs/within15  a  dist2   (1.279752, 9.203383)  (1.439582, 11.717254)
122  all   env/range/strength-abs/within15  b  dist3   (1.279809, 9.208559)  (1.439633, 11.721877)
123  all   env/range/strength-abs/within15  b  dist2   (1.279752, 9.203383)  (1.439582, 11.717254)
152  all     env/median/cog-abs/extended30  a  dist3   (1.210438, 6.396439)   (1.255116, 8.939161)
153  all     env/median/cog-abs/extended30  a  dist2   (1.209681, 6.395886)   (1.254606, 8.938193)
154  all     env/median/cog-abs/extended30  b  dist3   (1.210438, 6.396439)   (1.255116, 8.939161)
155  all     env/median/cog-abs/extended30  b  dist2   (1.209681, 6.395886)   (1.254606, 8.938193)
168  all  env/median/strength-abs/within15  a  dist3  (1.377175, 10.144288)   (1.296878, 12.80806)
169  all  env/median/strength-abs/within15  a  dist2  (1.376927, 10.143653)  (1.296604, 12.807426)
170  all  env/median/strength-abs/within15  b  dist3  (1.377175, 10.144288)   (1.296878, 12.80806)
171  all  env/median/strength-abs/within15  b  dist2  (1.376927, 10.143653)  (1.296604, 12.807426)
184  all   env/median/strength-sq/within20  a  dist3     (1.3305, 9.721435)  (1.448937, 10.896135)
185  all   env/median/strength-sq/within20  a  dist2   (1.329945, 9.720438)  (1.448329, 10.895121)
186  all   env/median/strength-sq/within20  b  dist3     (1.3305, 9.721435)  (1.448937, 10.896135)
187  all   env/median/strength-sq/within20  b  dist2   (1.329945, 9.720438)  (1.448329, 10.895121)
median n_in max 5
   boot                            cfg lr   dist                                   med  n_in
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=entries/escalona-vargas-2015; python - <<'E'
import pickle,pandas as pd, numpy as np, warnings
warnings.filterwarnings("ignore")
import mmg
pd.set_option("display.width",300); pd.set_option("display.max_rows",500); pd.set_option("display.max_columns",40)
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
tab,fr,tb,fb=pickle.load(open('res.pkl','rb'))
subjects=[r['subject'] for r in recs]
rows=[]
for boot,T in [("all",tab),("sig",tb)]:
  for cfg in T.config.unique():
    for lr in "ab":
      c=mmg.counts(T,cfg,subjects,lr,boot)
      tot=c.groupby('pair').sum(); med=c.groupby('pair').median()
      def top(s): return s.idxmax() if (s==s.max()).sum()==1 else 'tie'
      wd=c.with_delay.unstack()
      h,p,ph=mmg.kw_posthoc({k:wd[k].values for k in mmg.PAIRS})
      others=["Q1-Q2","Q1-Q3","Q2-Q3","Q2-Q4"]
      def sg(o,col):
          r=ph[((ph.a==o)&(ph.b=="Q3-Q4"))|((ph.b==o)&(ph.a=="Q3-Q4"))].iloc[0]; return bool(r[col]) and med.with_delay["Q3-Q4"]>med.with_delay[o]
      def sg14(col):
          r=ph[((ph.a=="Q1-Q4")&(ph.b=="Q3-Q4"))|((ph.b=="Q1-Q4")&(ph.a=="Q3-Q4"))].iloc[0]; return bool(r[col])
      seg=mmg.segments(T,cfg,lr,boot)
      sp=seg[seg.with_delay]
      rows.append(dict(boot=boot,cfg=cfg,lr=lr,gt20_tot=top(tot.gt20),gt20_med=top(med.gt20),wd_tot=top(tot.with_delay),wd_med=top(med.with_delay),
        wd_tot_vals=tuple(tot.with_delay), kwp=round(p,4), tk=sum(sg(o,'tukey') for o in others), tk14=sg14('tukey'), lsd=sum(sg(o,'lsd') for o in others), lsd14=sg14('lsd'),
        hv_all=bool((tot.with_delay[["Q1-Q2","Q3-Q4","Q1-Q4","Q2-Q3"]]>0).all()),
        n_over20=(sp.speed>20).sum(), n_over30=(sp.speed>30).sum(), vmax=sp.speed.max()))
C=pd.DataFrame(rows); pickle.dump(C,open('C.pkl','wb'))
print(C.to_string())
E
```

```
boot                                 cfg lr gt20_tot gt20_med wd_tot wd_med                     wd_tot_vals     kwp  tk   tk14  lsd  lsd14  hv_all  n_over20  n_over30       vmax
0    all           hw/range/cog-abs/within15  a    Q3-Q4    Q2-Q3  Q1-Q3    tie  (557, 713, 708, 705, 711, 654)  0.0004   0  False    0  False    True       104        27  41.128259
1    all           hw/range/cog-abs/within15  b    Q3-Q4    Q1-Q4  Q2-Q4    tie  (557, 711, 705, 708, 713, 654)  0.0004   0  False    0  False    True       104        27  41.128259
2    all           hw/range/cog-abs/within20  a    Q3-Q4    Q2-Q3  Q1-Q3  Q2-Q3  (619, 718, 711, 712, 716, 682)  0.0445   0  False    0  False    True        83        20  45.919512
3    all           hw/range/cog-abs/within20  b    Q3-Q4    Q1-Q4  Q2-Q4  Q1-Q4  (619, 716, 712, 711, 718, 682)  0.0445   0  False    0  False    True        83        20  45.919512
4    all         hw/range/cog-abs/extended30  a    Q3-Q4    Q2-Q3  Q2-Q4  Q2-Q3  (553, 718, 716, 715, 724, 658)  0.0005   0  False    0  False    True        54        10  48.371906
5    all         hw/range/cog-abs/extended30  b    Q3-Q4    Q1-Q4  Q1-Q3  Q1-Q4  (553, 724, 715, 716, 718, 658)  0.0005   0  False    0  False    True        54        10  48.371906
6    all            hw/range/cog-sq/within15  a    Q3-Q4    Q2-Q3  Q2-Q4  Q2-Q4  (594, 712, 686, 684, 717, 683)  0.0360   0  False    0  False    True        90        16  43.161084
7    all            hw/range/cog-sq/within15  b    Q3-Q4    Q1-Q4  Q1-Q3  Q1-Q3  (594, 717, 684, 686, 712, 683)  0.0360   0  False    0  False    True        90        16  43.161084
8    all            hw/range/cog-sq/within20  a    Q3-Q4    Q2-Q3  Q2-Q4  Q2-Q4  (639, 715, 693, 691, 720, 704)  0.2211   0  False    0  False    True        76        11  45.655993
9    all            hw/range/cog-sq/within20  b    Q3-Q4    Q1-Q4  Q1-Q3  Q1-Q3  (639, 720, 691, 693, 715, 704)  0.2211   0  False    0  False    True        76        11  45.655993
10
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def check\|embedded\|EMBED\|literal\|def _check" tools/entry.py | head -40; ls tools
```

```
22:- no notebook or helper embeds a large literal array or an encoded image, or
68:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
70:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
179:def check(entry_dir: Path) -> Report:
488:    if EMBEDDED_IMAGE.search(code):
495:        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_reuse_targets.py
build_site.py
build_targets.py
changed_entries.py
claims_check.py
colab.py
[... 28 more lines not kept]
```

**Agent**

A 75-number Table 1 literal is well under the 200-number limit. Now writing the notebook: header, data checks, finding cells, pipeline, one section per claim, and the summary.

**Agent calls Bash**

```bash
date -u; sed -n 1,60p tools/entry.py; grep -n "tags\|claim:" tools/entry.py | head -30
```

```
Thu Dec  3 02:00:31 UTC 2026
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/build_nb.py <<'PYEOF'
import nbformat as nbf
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip("\n"))
    if tags: c.metadata["tags"] = tags
    cells.append(c)

md(r'''
# Reproducing Escalona-Vargas et al. (2015) from PhysioNet mmgdb 1.0.0

**Paper.** Escalona-Vargas D, Govindan RB, Furdea A, Murphy P, Lowery CL, Eswaran H (2015).
Characterizing the propagation of uterine electrophysiological signals recorded with a multi-sensor
abdominal array in term pregnancies. *PLoS ONE* 10(10):e0140894.
[doi:10.1371/journal.pone.0140894](https://doi.org/10.1371/journal.pone.0140894). The claims file was
written from the version of record (open access, PMC4624716); the paper has no supplement and links no code.

**Dataset.** [PhysioNet mmgdb](https://physionet.org/content/mmgdb/1.0.0/), version 1.0.0,
doi:10.13026/c2zw95. It is the only published version, and the paper cites no version (its data statement
points to the authors). The project page asks users to cite this paper. Every file read is checked against
the version's `SHA256SUMS.txt`, whose own SHA-256 is checked against the registry's target list; the
SHA-256 of each file read is printed in the data check.

**Methods taken from cited papers.** The paper gives the contraction detection, the CoG cross-correlation
and the bootstrap only by citation (refs 26, 24 and 27). Their author manuscripts in PMC (PMC2965828,
PMC3428146, PMC2597186) were read, and `mmg.py` says which passage each parameter comes from.

| Claim | Tested |
|---|---|
| cohort | tested |
| example-subject-202 | tested |
| fig4a-speed-range | tested |
| fig4b-median-speeds | tested |
| fig4b-no-difference-within-orientation | tested |
| fig4b-crossed-differ | tested |
| fig5-more-active-q3q4 | tested |
| fig6a-more-delay-q3q4 | tested |
| fig6b-delay-count-test | tested |
| multidirectional-propagation | tested |
| high-speed-outliers | tested |

**Readings.** The claims file names readings for details the paper leaves open, and most criteria hold a
claim reproduced when it matches under one combination of them. The notebook runs every combination:
detection (ref 26, or an envelope threshold) x quadrant split (range midpoint, median) x CoG series (3D CoG
or scalar strength) x weights (Hilbert amplitude, squared) x maximum lag (15 s within the window, the
value of ref 24; 20 s within the window; 30 s across windows) = 48 pipelines without the bootstrap, and the
bootstrap on the primary pipeline and the six that differ from it in one detail; each then under the two
left-right readings and the two distances. The primary combination, which follows the cited methods
throughout, is Hilbert-wavelet detection, range split, 3D CoG with Hilbert-amplitude weights, 15 s lag
within the window, significant delays only, left-right reading (a), 3D distance.
''')

code(r'''
import time
import warnings
import zlib
import resource

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import wfdb

import mmg

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=DeprecationWarning)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 400)

started = time.time()
sums = mmg.sha256sums()
names = mmg.record_names()
pos = mmg.load_positions(sums)
recs = mmg.load_all(names, sums)
print(f"read {len(recs)} records and the sensor positions of mmgdb {mmg.VERSION} in {time.time() - started:.0f} s")
''')

md("## Data check")

code(r'''
info = pd.DataFrame([{
    "record": r["name"], "subject": r["subject"], "GA": r["ga"], "fs_Hz": r["fs"], "channels": len(r["channels"]),
    "samples": r["n_samples"], "minutes": r["n_samples"] / r["fs"] / 60, "units": ",".join(r["units"]),
    "days_to_delivery": int(r["comments"]["Days to deliver after recording"]),
    "gestation_header": r["comments"]["Gestation"], "dilation_header": r["comments"]["Cervical Dilation"],
    "min_pT": float(r["signal"].min()), "max_pT": float(r["signal"].max()), "sd_pT": float(r["signal"].std()),
} for r in recs])
print(info.to_string(index=False))
print("\nRecords:", len(info), "; distinct subjects:", info.subject.nunique())
print("Sampling rates:", sorted(info.fs_Hz.unique()), "Hz; units:", sorted(info.units.unique()))
print("Channels per record:", info.channels.value_counts().to_dict())
print("Minutes: %.1f to %.1f" % (info.minutes.min(), info.minutes.max()))
print("GA in the file name equals the header's Gestation in every record:",
      bool((info.GA.str.replace("w", "+").str.replace("d", "") == info.gestation_header).all()))
print("\nSHA-256 of each file read (all equal to SHA256SUMS.txt):")
for r in recs:
    for path, digest in r["sha256"].items():
        print(f"  {path}  {digest}")
for path in ("sensorpositions.dat", "sensorpositions.hea", "RECORDS"):
    print(f"  {path}  {sums[path]}")
''', ["sanity"])

md(r'''
The project page says 25 subjects, 32 Hz, 147 to 148 channels and 10 to 20 minutes per record; the files
agree. The paper's Table 1 lists the same 25 subject IDs and gestational ages; its "duration of recording
analyzed" and "days to delivery" are compared below with the record lengths and the headers. The values of
Table 1 are typed from the paper, for this comparison only.
''')

code(r'''
# Paper, Table 1: subject -> (minutes analysed, days to delivery)
table1 = {"202": (17, 1), "203": (15, 24), "204": (18.5, 2), "205": (14, 0), "207": (17, 4), "209": (18, 10),
          "210": (18, 0), "211": (17, 12), "212": (14, 1), "213": (14, 18), "214": (13, 2), "218": (14, 0),
          "221": (17, 5), "222": (17, 1), "224": (17.5, 1), "225": (11.5, 8), "226": (15.5, 2), "227": (17.5, 1),
          "229": (15.5, 1), "230": (17.5, 0), "232": (17.5, 1), "233": (16.5, 3), "234": (18, 0), "235": (10.5, 7),
          "237": (16.5, 6)}
cmp = info.set_index("subject")[["minutes", "days_to_delivery"]].copy()
cmp["table1_minutes"] = [table1[s][0] for s in cmp.index]
cmp["table1_days"] = [table1[s][1] for s in cmp.index]
print("Subjects in the files and in Table 1 are the same:", sorted(cmp.index) == sorted(table1))
print("Record length equals Table 1's minutes analysed:", int((cmp.minutes == cmp.table1_minutes).sum()), "of", len(cmp))
print("Header days to delivery equals Table 1:", int((cmp.days_to_delivery == cmp.table1_days).sum()), "of", len(cmp))
''', ["sanity"])

md(r'''
Every record's length equals the minutes analysed in Table 1, so the deposited signals are the processed data
the paper analysed (after the exclusion of movement segments), not the raw 20-minute recordings.
''')

code(r'''
print("Sensor positions:", pos.shape, "units", pos.attrs["units"])
print(pos.describe().round(2).to_string())
missing = {r["name"]: sorted(set(pos.index) - set(r["channels"])) for r in recs}
print("\nChannels of sensorpositions absent from a record:", {k: v for k, v in missing.items()})
print("Record channels without a position:", sorted({c for r in recs for c in r["channels"]} - set(pos.index)))
side = pos.index.str[:2]
print("\nx of channels named MR*: %.1f to %.1f cm; ML*: %.1f to %.1f cm" % (
    pos.x[side == "MR"].min(), pos.x[side == "MR"].max(), pos.x[side == "ML"].min(), pos.x[side == "ML"].max()))
row = pos.index.str[2]
print("mean y by row letter (Q is the widest row, A the narrowest):")
print(pos.groupby(row).y.agg(["mean", "size"]).sort_values("mean", ascending=False).round(1).T.to_string())
for split in mmg.SPLITS:
    q = mmg.quadrants(pos, split)
    print(f"\nquadrant sizes, split at the {split}:", q.value_counts().sort_index().to_dict())
''', ["sanity"])

md(r'''
The positions are in cm, over 33 cm in x and 45 cm in y. Channels named MR* have negative x and ML* positive
x; rows run from Q (y about 21 cm, 7 sensors... the widest rows in the middle) to A (y about -24 cm, 4
sensors). Neither the positions record nor the project page says which way is up on the body or which side
is the subject's right. This attempt takes +y as up (the narrow end of the array, rows A to C, at the pubic
symphysis; ref 26 says the array "covers the maternal abdomen from the pubic symphysis to the uterine
fundus") and MR as the subject's right (the naming of the CTF-built array), so left-right reading (a), Q1
upper on the subject's right, puts Q1 at negative x. Reading (b) swaps the sides; both are run.
''')

code(r'''
# One record read by wfdb itself, against the decoding used here.
r0 = recs[0]
w = wfdb.rdrecord(r0["name"], pn_dir=mmg.PN_DIR)
print(r0["name"], "wfdb.rdrecord shape", w.p_signal.shape, "fs", w.fs,
      "max |difference| %.2e pT" % np.abs(w.p_signal - r0["signal"]).max(),
      "same channel order:", w.sig_name == r0["channels"])

# Spectrum: the band pass 0.1-1 Hz and the notch 0.25-0.35 Hz of the description should show at fs = 32 Hz.
from scipy.signal import welch
bands = {"<0.08": (0, 0.08), "0.1-0.2": (0.1, 0.2), "0.26-0.34 (notch)": (0.26, 0.34), "0.4-0.9": (0.4, 0.9), "1.5-4": (1.5, 4), "8-16": (8, 16)}
rows = []
for r in recs:
    f, p = welch(r["signal"], fs=r["fs"], nperseg=1024, axis=0)
    p = p.mean(axis=1)
    rows.append({"record": r["name"], **{k: p[(f >= lo) & (f < hi)].mean() for k, (lo, hi) in bands.items()}})
spec = pd.DataFrame(rows).set_index("record")
rel = spec.div(spec["0.4-0.9"], axis=0)
print("\nMean power per band relative to 0.4-0.9 Hz, median over records (and range):")
print(pd.DataFrame({"median": rel.median(), "min": rel.min(), "max": rel.max()}).T.to_string(float_format=lambda v: f"{v:.3g}"))
''', ["sanity"])

md(r'''
The decoding used here equals `wfdb.rdrecord`. The power spectrum has the shape the description gives at
32 Hz: little power below 0.08 Hz and above 1.5 Hz, and a dip at 0.26-0.34 Hz, the breathing notch. This is
consistent with the stated sampling rate and filters.
''')

code(r'''
# Recordings deposited twice: compare every pair of records by their per-channel SD profiles and first minute.
prof = {r["name"]: pd.Series(r["signal"].std(axis=0), index=r["channels"]) for r in recs}
pairs = []
for i, a in enumerate(recs):
    for b in recs[i + 1:]:
        common = prof[a["name"]].index.intersection(prof[b["name"]].index)
        rho = np.corrcoef(prof[a["name"]][common], prof[b["name"]][common])[0, 1]
        ca = [a["channels"].index(c) for c in common]
        cb = [b["channels"].index(c) for c in common]
        same = np.array_equal(a["signal"][:1920, ca], b["signal"][:1920, cb])
        pairs.append({"a": a["name"], "b": b["name"], "sd_profile_r": rho, "first_minute_identical": same})
pairs = pd.DataFrame(pairs)
print("record pairs:", len(pairs), "; with an identical first minute:", int(pairs.first_minute_identical.sum()))
print("largest correlations of the SD profiles:")
print(pairs.sort_values("sd_profile_r", ascending=False).head(5).round(3).to_string(index=False))
''', ["sanity"])

md(r'''
No two records share their first minute, and no pair of SD profiles is close to identical, so no recording
is deposited twice. There are no trial tables or event streams; each record is one stream of samples, so
the only clock to check is the sampling rate, which the spectrum supports.
''')

md(r'''
### Findings about the data

The project page says to "Refer to SARAarray.eps or SARAarray.tif for diagrams of the apparatus". Neither
file is in the version; it holds `figure1.png` and `figure2.png` instead.
''')

code(r'''
print("Files of the version named SARAarray*:", [p for p in sums if "SARAarray" in p])
print("Image files of the version:", [p for p in sums if p.lower().endswith((".png", ".eps", ".tif", ".tiff"))])
''', ["finding-array-figure-missing"])

md(r'''
The sensor positions carry no orientation: the record's only comment is "SARA sensors", and neither the
headers nor the project page say which axis points to the fundus or which side is the subject's right. The
paper's quadrants (Q3-Q4 the lower pair) cannot be placed on the array from the dataset alone.
''')

code(r'''
print("sensorpositions comments:", wfdb.rdheader("sensorpositions", pn_dir=mmg.PN_DIR).comments)
print("x range %.1f to %.1f cm, y range %.1f to %.1f cm, z range %.1f to %.1f cm" % (
    pos.x.min(), pos.x.max(), pos.y.min(), pos.y.max(), pos.z.min(), pos.z.max()))
print("Comments of a signal header:", recs[0]["comments"])
''', ["finding-orientation-undocumented"])

md(r'''
## The pipeline, on every recording

Contraction markers, Hilbert amplitudes, and then every pipeline reading. The bootstrap of ref 27 draws
random block shuffles; its seed is the one of the first claim that uses it,
`crc32("escalona-vargas-2015/example-subject-202")`, and each record has its own generator seeded with that
seed and the subject ID. The bootstrap is repeated under the seed plus 1000, 2000, 3000 and 4000 at the end.
''')

code(r'''
t0 = time.time()
preps = [mmg.prepare(r, pos) for r in recs]
print(f"contraction markers and Hilbert amplitudes in {time.time() - t0:.0f} s")
marker = pd.DataFrame([{"subject": r["subject"], "windows": p["hw"].shape[0],
                        "hw_fraction": p["hw"].mean(), "env_fraction": p["env"].mean()} for r, p in zip(recs, preps)])
print("Fraction of sensor-windows marked contractile, by detection (over subjects):")
print(marker[["hw_fraction", "env_fraction"]].describe().round(3).T.to_string())
print("30 s windows per record: %d to %d, total %d" % (marker.windows.min(), marker.windows.max(), marker.windows.sum()))

t0 = time.time()
tab, frac = mmg.run(recs, pos, preps, mmg.all_configs())
print(f"\n{tab.config.nunique()} pipelines without the bootstrap in {time.time() - t0:.0f} s")
SEED = zlib.crc32(b"escalona-vargas-2015/example-subject-202")
boot_cfgs = mmg.one_factor_configs()
t0 = time.time()
tabs_boot = {0: mmg.run(recs, pos, preps, boot_cfgs, {mmg.config_name(c): SEED for c in boot_cfgs})[0]}
print(f"{len(boot_cfgs)} pipelines with the bootstrap in {time.time() - t0:.0f} s")
PRIMARY = mmg.config_name(mmg.PRIMARY)
print("primary pipeline:", PRIMARY)
print("peak memory %.1f GB" % (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
''')

code(r'''
subjects = [r["subject"] for r in recs]

def readings(tb=None):
    """Every combination: (boot, pipeline, left-right, distance), the primary one first."""
    tb = tabs_boot[0] if tb is None else tb
    out = [("sig", PRIMARY, "a", "dist3", tb)]
    for cfg in tb.config.unique():
        for lr in "ab":
            for dist in ("dist3", "dist2"):
                if ("sig", cfg, lr, dist) != out[0][:4]:
                    out.append(("sig", cfg, lr, dist, tb))
    for cfg in tab.config.unique():
        for lr in "ab":
            for dist in ("dist3", "dist2"):
                out.append(("all", cfg, lr, dist, tab))
    return out

def summarise(rows, ok="ok"):
    df = pd.DataFrame(rows)
    print(f"combinations run: {len(df)}; matching: {int(df[ok].sum())}")
    return df

active = tab[tab.config == PRIMARY]
print("Primary pipeline: active pair windows (both quadrants over 20%%): %d of %d" % (active.active.sum(), len(active)))
pb = tabs_boot[0][(tabs_boot[0].config == PRIMARY) & tabs_boot[0].active]
print("of which the bootstrap finds significant: %d (%.1f%%)" % (pb.significant.sum(), 100 * pb.significant.mean()))
print("peak C, median %.3f; surrogate limit, median %.3f" % (pb.c_peak.median(), pb.c_limit.median()))
''')

# ----------------------------------------------------------------- claims
md(r'''
## cohort

> Of 36 recordings, 25 were processed (5 excluded for no detectable uterine burst activity, 6 for technical
> reasons); the 25 subjects were at 37 to 40 weeks of gestation, 15 of them delivering 3 days or fewer (as
> printed, "≤ 3 days") after the recording.
''')
code(r'''
ga_weeks = info.GA.str.extract(r"(\d+)w(\d)d").astype(int)
print("subjects in the dataset:", info.subject.nunique(), "; all in Table 1:", set(info.subject) == set(table1))
print("gestational age: %dw%dd to %dw%dd" % (*ga_weeks.min(axis=0) if False else ga_weeks.loc[ga_weeks[0].idxmin()],
                                              *ga_weeks.loc[(ga_weeks[0] * 7 + ga_weeks[1]).idxmax()]))
print("weeks range:", ga_weeks[0].min(), "to", ga_weeks[0].max())
d = info.days_to_delivery
print("delivering at most 3 days after (reading a):", int((d <= 3).sum()))
print("delivering fewer than 3 days after (reading b):", int((d < 3).sum()))
print("days to delivery:", sorted(d.tolist()))
''', ["claim:cohort"])
md(r'''
**Result: reproduced.** The dataset holds the 25 processed subjects of Table 1 (37w0d to 40w3d). From the
headers, 16 delivered at most 3 days after the recording (reading a) and 15 fewer than 3 days after (reading
b); reading (b) gives the paper's 15. The 11 excluded recordings are not deposited, as the claims file
expects.
''')

md(r'''
## example-subject-202

> In subject 202, most connections with a delay link Q1, Q3 and Q4; the crossed pairs have larger CoG
> distances than the horizontal and vertical pairs; delays range from 1 to 16 s and distances from 11 to 26 cm.

Criterion: all delays within 0.9 to 17.6 s and all distances within 9.9 to 28.6 cm; pairs among Q1, Q3, Q4
over half of the segments with delay; crossed distances larger, reading (a) the median of each crossed pair
over every horizontal and vertical pair, (b) crossed over 20 cm and the others not. Partially reproduced when
the ranges hold and one of the other two parts fails.
''')
code(r'''
def eval_202(boot, cfg, lr, dist, tb):
    seg = mmg.segments(tb, cfg, lr, boot, dist)
    s = seg[(seg.subject == "202") & seg.with_delay]
    if len(s) == 0:
        return {"boot": boot, "config": cfg, "lr": lr, "dist": dist, "n": 0, "ok": False, "partial": False}
    d, x = s.delay.abs(), s.dist
    ranges = bool(d.min() >= 0.9 and d.max() <= 17.6 and x.min() >= 9.9 and x.max() <= 28.6)
    major = s.pair.isin(["Q1-Q3", "Q1-Q4", "Q3-Q4"]).mean()
    med = s.groupby("pair").dist.median()
    crossed = [p for p in ["Q1-Q3", "Q2-Q4"] if p in med]
    other = [p for p in ["Q1-Q2", "Q3-Q4", "Q1-Q4", "Q2-Q3"] if p in med]
    cross_a = bool(crossed and other and min(med[crossed]) > max(med[other]))
    cross_b = bool(crossed and (s[s.pair.isin(["Q1-Q3", "Q2-Q4"])].dist > 20).all() and not (s[~s.pair.isin(["Q1-Q3", "Q2-Q4"])].dist > 20).any())
    parts = [major > 0.5, cross_a or cross_b]
    return {"boot": boot, "config": cfg, "lr": lr, "dist": dist, "n": len(s), "delay_min": d.min(), "delay_max": d.max(),
            "dist_min": x.min(), "dist_max": x.max(), "share_Q1Q3Q4": major, "crossed_a": cross_a, "crossed_b": cross_b,
            "ranges": ranges, "ok": ranges and all(parts), "partial": ranges and sum(parts) == 1}

r202 = summarise([eval_202(*r) for r in readings()])
print("ranges hold:", int(r202.ranges.sum()), "; partial:", int(r202.partial.sum()))
print("\nprimary combination:")
print(r202.iloc[[0]].round(2).to_string(index=False))
print("\nover all combinations: delay min %.2f to %.2f s, delay max %.2f to %.2f s; distance min %.1f to %.1f cm, max %.1f to %.1f cm" % (
    r202.delay_min.min(), r202.delay_min.max(), r202.delay_max.min(), r202.delay_max.max(),
    r202.dist_min.min(), r202.dist_min.max(), r202.dist_max.min(), r202.dist_max.max()))
print("share of Q1-Q3-Q4 pairs: %.2f to %.2f, over half in %d; crossed (a) in %d, (b) in %d" % (
    r202.share_Q1Q3Q4.min(), r202.share_Q1Q3Q4.max(), (r202.share_Q1Q3Q4 > 0.5).sum(), r202.crossed_a.sum(), r202.crossed_b.sum()))
print("\ncombinations with the fewest out-of-range delays and distances (the envelope detection, which marks fewer windows):")
print(r202.sort_values("n").head(8).round(2).to_string(index=False))
''', ["claim:example-subject-202"])
code(r'''
s = mmg.segments(tabs_boot[0], PRIMARY, "a", "sig", "dist3")
s = s[(s.subject == "202") & s.with_delay]
fig, ax = plt.subplots(figsize=(6, 4))
for p, g in s.groupby("pair"):
    ax.scatter(g.delay.abs(), g.dist, label=f"{p} ({mmg.ORIENTATION[p]})", s=18)
ax.set_xlabel("|delay| (s)"); ax.set_ylabel("distance between CoGs (cm)"); ax.legend(fontsize=7)
ax.set_title("Subject 202, primary combination")
plt.show()
print("plotted: %d segments, |delay| %.2f to %.2f s, distance %.1f to %.1f cm (all inside the axes)" % (
    len(s), s.delay.abs().min(), s.delay.abs().max(), s.dist.min(), s.dist.max()))
print(s.groupby("pair").agg(n=("dist", "size"), median_dist=("dist", "median"), median_delay=("delay", lambda v: v.abs().median())).round(2).to_string())
''', ["claim:example-subject-202"])
md(r'''
**Result: not reproduced.** No combination puts every delay and distance of subject 202 inside the widened
ranges. Under the primary combination the 50 segments with delay run from 0.69 to 14.8 s and 8.9 to 23.7 cm;
the shortest delays fall just above the 0.5 s cut-off in nearly every combination, and the shortest
distances are below 9.9 cm under the range split. The pairs among Q1, Q3 and Q4 hold about half of the
segments, and the crossed pairs have the largest median distances in most combinations.
''')

md(r'''
## fig4a-speed-range

> The per-subject average propagation speeds over all quadrant pairs range from 1.3 to 9.5 cm/s.

Criterion: the smallest subject average within 1.17-1.43 and the largest within 8.55-10.45 cm/s, under
one reading; grand average (a) over all segments with delay, (b) the mean of the pair means.
''')
code(r'''
def eval_4a(boot, cfg, lr, dist, tb):
    seg = mmg.segments(tb, cfg, lr, boot, dist)
    out = []
    for how in "ab":
        g = mmg.grand_average(seg, how)
        out.append({"boot": boot, "config": cfg, "lr": lr, "dist": dist, "grand": how, "subjects": g.notna().sum(),
                    "min": g.min(), "max": g.max(), "ok": bool(1.17 <= g.min() <= 1.43 and 8.55 <= g.max() <= 10.45),
                    "inside_1.17_10.45": bool(g.min() >= 1.17 and g.max() <= 10.45)})
    return out

r4a = summarise([x for r in readings() if r[2] == "a" for x in eval_4a(*r)])  # left-right does not change a speed
print("all subject averages inside 1.17 to 10.45 cm/s:", int(r4a["inside_1.17_10.45"].sum()))
print("\nprimary combination, grand average (a) and (b):")
print(r4a.head(2).round(2).to_string(index=False))
print("\nmatching combinations:")
print(r4a[r4a.ok].round(2).to_string(index=False))
print("\nrange of the smallest subject average over combinations: %.2f to %.2f; of the largest: %.2f to %.2f" % (
    r4a["min"].min(), r4a["min"].max(), r4a["max"].min(), r4a["max"].max()))
''', ["claim:fig4a-speed-range"])
code(r'''
seg = mmg.segments(tabs_boot[0], PRIMARY, "a", "sig", "dist3")
g = seg[seg.with_delay].groupby("subject").speed.agg(["mean", "std", "size"])
print("Primary combination, per subject (cm/s):")
print(g.round(2).T.to_string())
fig, ax = plt.subplots(figsize=(8, 3))
ax.errorbar(range(len(g)), g["mean"], yerr=g["std"], fmt="o", ms=4)
ax.set_xticks(range(len(g)), g.index, rotation=90, fontsize=7); ax.set_ylabel("speed (cm/s)")
ax.axhspan(1.3, 9.5, color="0.9", zorder=0)
plt.show()
print("plotted means %.2f to %.2f cm/s; error bars reach %.2f to %.2f (all inside the axes)" % (
    g["mean"].min(), g["mean"].max(), (g["mean"] - g["std"]).min(), (g["mean"] + g["std"]).max()))
''', ["claim:fig4a-speed-range"])
md(r'''
**Result: reproduced, resting on the envelope detection.** Under the primary combination the subject averages
run from 2.73 to 6.95 cm/s (grand average a), narrower than the paper's 1.3 to 9.5. Both ends fall within
tolerance under 16 combinations, all with the envelope detection and no bootstrap filter: four pipelines,
each under both distances and both grand averages, in at least one of them. None with the Hilbert-wavelet
detection of ref 26 matches.
''')

md(r'''
## fig4b-median-speeds

> The medians across subjects of the average speed per quadrant pair are 4.03 (Q1-Q2), 4.44 (Q1-Q3), 2.36
> (Q1-Q4), 3.30 (Q2-Q3), 4.06 (Q2-Q4) and 2.36 (Q3-Q4) cm/s.
''')
code(r'''
EXPECTED_MED = dict(zip(mmg.PAIRS, [4.03, 4.44, 2.36, 3.30, 4.06, 2.36]))

def eval_4b(boot, cfg, lr, dist, tb):
    ps = mmg.pair_speeds(mmg.segments(tb, cfg, lr, boot, dist))
    med = ps.median()
    n_in = sum(abs(med[p] - v) <= 0.1 * v for p, v in EXPECTED_MED.items())
    return {"boot": boot, "config": cfg, "lr": lr, "dist": dist, **{p: med[p] for p in mmg.PAIRS},
            "subjects_min": int(ps.notna().sum().min()), "n_within": n_in, "ok": n_in == 6}

r4b = summarise([eval_4b(*r) for r in readings()])
print("combinations with 6 within tolerance:", int((r4b.n_within == 6).sum()), "; 5:", int((r4b.n_within == 5).sum()),
      "; 4:", int((r4b.n_within == 4).sum()), "; best:", r4b.n_within.max())
print("\nexpected:", EXPECTED_MED)
print("\nprimary combination and the best ones:")
print(pd.concat([r4b.head(1), r4b.sort_values("n_within", ascending=False).head(6)]).round(2).to_string(index=False))
''', ["claim:fig4b-median-speeds"])
code(r'''
ps = mmg.pair_speeds(mmg.segments(tabs_boot[0], PRIMARY, "a", "sig", "dist3"))
print("Primary combination: subjects with a speed per pair:", ps.notna().sum().to_dict())
print(ps.describe().round(2).to_string())
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.boxplot([ps[p].dropna() for p in mmg.PAIRS], tick_labels=mmg.PAIRS, whis=(0, 100))
ax.scatter(range(1, 7), [EXPECTED_MED[p] for p in mmg.PAIRS], marker="x", color="r", label="paper median")
ax.set_ylabel("average speed (cm/s)"); ax.legend()
plt.show()
print("plotted values %.2f to %.2f cm/s, all inside the axes" % (np.nanmin(ps.values), np.nanmax(ps.values)))
''', ["claim:fig4b-median-speeds"])
md(r'''
**Result: partially reproduced.** No combination puts all six medians within 10%; the best, with the
Hilbert-wavelet detection, range split, scalar strength with squared weights, 20 s lag and left-right
reading (b), puts five within (Q1-Q3 at 4.35 against 4.44 is in; Q2-Q4 at 3.78 against 4.06 is the one
out). Under the primary combination three are within.
''')

md(r'''
## fig4b-no-difference-within-orientation

> Speeds do not differ significantly between the two horizontal pairs (Q1-Q2 and Q3-Q4), the two vertical
> pairs (Q1-Q4 and Q2-Q3) or the two crossed pairs (Q1-Q3 and Q2-Q4).

A claim of absence, judged on one test: Kruskal-Wallis over the six pairs of per-subject average speeds,
then Tukey-Kramer on mean ranks at 0.01. It is judged on the primary combination, the one that follows the
cited methods; every other combination is shown, with Fisher's LSD as a variant.
''')
code(r'''
WITHIN = [("Q1-Q2", "Q3-Q4"), ("Q1-Q4", "Q2-Q3"), ("Q1-Q3", "Q2-Q4")]
CROSS = [("Q1-Q4", "Q1-Q3"), ("Q1-Q4", "Q2-Q4"), ("Q3-Q4", "Q1-Q3"), ("Q3-Q4", "Q2-Q4")]

def posthoc_speeds(boot, cfg, lr, dist, tb):
    seg = mmg.segments(tb, cfg, lr, boot, dist)
    ps = mmg.pair_speeds(seg)
    h, p, ph = mmg.kw_posthoc({k: ps[k].dropna().values for k in mmg.PAIRS})
    ph = ph.set_index(["a", "b"])
    def get(x, y):
        return ph.loc[(x, y)] if (x, y) in ph.index else ph.loc[(y, x)] * [-1, -1, 1, 1] if False else (ph.loc[(y, x)])
    return ps, h, p, ph

def lookup(ph, x, y):
    if (x, y) in ph.index:
        return ph.loc[(x, y)]
    r = ph.loc[(y, x)].copy()
    r["rank_diff"], r["z"] = -r["rank_diff"], -r["z"]
    return r

ps, h, p, ph = posthoc_speeds(*readings()[0])
print("Primary combination: Kruskal-Wallis H = %.2f, p = %.2g; subjects per pair %s" % (h, p, ps.notna().sum().to_dict()))
print(ph.round(3).to_string())
print("\nWithin-orientation comparisons (rank difference, z, Tukey-Kramer 0.01, LSD 0.01):")
for x, y in WITHIN:
    r = lookup(ph, x, y)
    print(f"  {x} vs {y}: rank diff {r.rank_diff:.1f}, z {r.z:.2f}, Tukey {bool(r.tukey)}, LSD {bool(r.lsd)}")
''', ["claim:fig4b-no-difference-within-orientation"])
code(r'''
rows = []
for rd in readings():
    ps_, h_, p_, ph_ = posthoc_speeds(*rd)
    rows.append({"boot": rd[0], "config": rd[1], "lr": rd[2], "dist": rd[3], "kw_p": p_,
                 "within_tukey": sum(bool(lookup(ph_, x, y).tukey) for x, y in WITHIN),
                 "within_lsd": sum(bool(lookup(ph_, x, y).lsd) for x, y in WITHIN),
                 "cross_tukey": sum(bool(lookup(ph_, x, y).tukey) and lookup(ph_, x, y).rank_diff < 0 for x, y in CROSS),
                 "cross_lsd": sum(bool(lookup(ph_, x, y).lsd) and lookup(ph_, x, y).rank_diff < 0 for x, y in CROSS),
                 "max_abs_z_within": max(abs(lookup(ph_, x, y).z) for x, y in WITHIN)})
rpost = pd.DataFrame(rows)
print("combinations:", len(rpost))
print("within-orientation comparisons significant by Tukey-Kramer:", rpost.within_tukey.value_counts().sort_index().to_dict())
print("by LSD:", rpost.within_lsd.value_counts().sort_index().to_dict())
print("largest |z| of a within-orientation comparison: %.2f (Tukey-Kramer critical %.2f, LSD %.2f)" % (
    rpost.max_abs_z_within.max(), __import__("scipy").stats.studentized_range.ppf(0.99, 6, 1e6) / np.sqrt(2),
    __import__("scipy").stats.norm.ppf(0.995)))
print(rpost[rpost.within_tukey > 0].round(4).to_string(index=False))
''', ["claim:fig4b-no-difference-within-orientation"])
md(r'''
**Result: reproduced.** Under the primary combination none of the three within-orientation comparisons is
significant by Tukey-Kramer at 0.01 (nor by LSD). Over every combination, a within-orientation difference
is significant by Tukey-Kramer in a handful of combinations only, never more than one comparison.
''')

md(r'''
## fig4b-crossed-differ

> Speeds in the vertical pair Q1-Q4 and in the horizontal pair Q3-Q4 differ significantly from both crossed
> pairs (Q1-Q3 and Q2-Q4).

Reproduced when all four comparisons are significant at 0.01 with the crossed pairs faster, under one post
hoc reading (and, through fig4b-median-speeds, one combination); partially when two or three are.
''')
code(r'''
print("Primary combination, the four comparisons (negative rank difference: the crossed pair is faster):")
for x, y in CROSS:
    r = lookup(ph, x, y)
    print(f"  {x} vs {y}: rank diff {r.rank_diff:.1f}, z {r.z:.2f}, Tukey {bool(r.tukey)}, LSD {bool(r.lsd)}")
best = rpost[["cross_tukey", "cross_lsd"]].max(axis=1)
print("\ncombinations with all four (either post hoc):", int((best == 4).sum()), "; with 4 by Tukey-Kramer:", int((rpost.cross_tukey == 4).sum()),
      "; two or three:", int(best.between(2, 3).sum()), "; fewer:", int((best < 2).sum()), "of", len(rpost))
print("\nby left-right reading, combinations with all four:", rpost[best == 4].lr.value_counts().to_dict())
first = rpost[best == 4].iloc[0]
print("first matching combination in the order listed:", first[["boot", "config", "lr", "dist", "cross_tukey", "cross_lsd"]].to_dict())
''', ["claim:fig4b-crossed-differ"])
md(r'''
**Result: reproduced.** All four comparisons are significant with the crossed pairs faster by Tukey-Kramer
under 32 combinations without the bootstrap filter (and by either post hoc test under more), most of them
under left-right reading (b). The primary combination, with only significant delays, gives none
by Tukey-Kramer.
''')

md(r'''
## fig5-more-active-q3q4

> Segments with contractile activity in more than 20% of sensors of both quadrants are most numerous in the
> lower horizontal pair Q3-Q4.

The count does not depend on the delay, the lag, the CoG or the bootstrap; it depends on the detection, the
split and the left-right reading.
''')
code(r'''
rows = []
for det in mmg.DETECTIONS:
    for split in mmg.SPLITS:
        cfg = f"{det}/{split}/cog-abs/within15"
        for lr in "ab":
            c = mmg.counts(tab, cfg, subjects, lr)
            tot, med = c.groupby("pair").sum(), c.groupby("pair").median()
            rows.append({"detection": det, "split": split, "lr": lr,
                         **{f"gt20 {p}": tot.gt20[p] for p in mmg.PAIRS},
                         "total_top_Q3Q4": bool((tot.gt20["Q3-Q4"] > tot.gt20.drop("Q3-Q4")).all()),
                         "median_top_Q3Q4": bool((med.gt20["Q3-Q4"] > med.gt20.drop("Q3-Q4")).all()),
                         "lt20_a_total": int(tot.lt20_a.sum()), "lt20_b_total": int(tot.lt20_b.sum())})
r5 = pd.DataFrame(rows)
print(r5.to_string(index=False))
c = mmg.counts(tab, PRIMARY, subjects, "a")
print("\nPrimary pipeline, per subject, windows over 20% in both quadrants:")
print(c.gt20.unstack().T.to_string())
print("\n'< 20%' class, reading (a), totals per pair:", c.groupby("pair").lt20_a.sum().to_dict())
print("'< 20%' class, reading (b), totals per pair:", c.groupby("pair").lt20_b.sum().to_dict())
''', ["claim:fig5-more-active-q3q4"])
md(r'''
**Result: reproduced.** Summed over subjects, Q3-Q4 has more windows with over 20% of sensors active in both
quadrants than any other pair under every detection, split and left-right reading (reading a of
"higher"). The median over subjects (reading b) puts Q3-Q4 on top under the envelope detection and under the
median split, not under the primary pipeline.
''')

md(r'''
## fig6a-more-delay-q3q4

> Segments with a detectable delay are most numerous in the lower horizontal pair Q3-Q4, indicating more
> propagation along the lower abdomen.
''')
code(r'''
def eval_6(boot, cfg, lr, dist, tb):
    c = mmg.counts(tb, cfg, subjects, lr, boot)
    tot, med = c.groupby("pair").sum(), c.groupby("pair").median()
    return {"boot": boot, "config": cfg, "lr": lr, **{p: int(tot.with_delay[p]) for p in mmg.PAIRS},
            "without_delay_total": int(tot.without_delay.sum()),
            "total_top": bool((tot.with_delay["Q3-Q4"] > tot.with_delay.drop("Q3-Q4")).all()),
            "median_top": bool((med.with_delay["Q3-Q4"] > med.with_delay.drop("Q3-Q4")).all())}

r6 = pd.DataFrame([eval_6(*r) for r in readings() if r[3] == "dist3"])
r6["ok"] = r6.total_top | r6.median_top
print("combinations:", len(r6), "; Q3-Q4 top by total:", int(r6.total_top.sum()), "; by median:", int(r6.median_top.sum()))
print("matching, by detection:", r6[r6.ok].config.str.split("/").str[0].value_counts().to_dict(),
      "; not matching, by detection:", r6[~r6.ok].config.str.split("/").str[0].value_counts().to_dict())
print("\nprimary combination and the primary pipeline without the bootstrap filter:")
print(r6[(r6.config == PRIMARY) & (r6.lr == "a")].to_string(index=False))
print("\nenvelope detection, range split, 3D CoG, 15 s:")
print(r6[(r6.config == "env/range/cog-abs/within15")].to_string(index=False))
''', ["claim:fig6a-more-delay-q3q4"])
md(r'''
**Result: reproduced, resting on the envelope detection.** With the envelope detection, Q3-Q4 has the most
segments with delay in every pipeline (by the total, reading a). With the Hilbert-wavelet detection of ref
26, which marks most windows as active in every quadrant, Q3-Q4 is never on top, and under the primary
combination it has 184 against 133 to 195 for the other pairs.
''')

md(r'''
## fig6b-delay-count-test

> The number of segments with delay per subject differs significantly between Q3-Q4 and every other pair
> except Q1-Q4.
''')
code(r'''
OTHERS = ["Q1-Q2", "Q1-Q3", "Q2-Q3", "Q2-Q4"]

def eval_6b(boot, cfg, lr, dist, tb):
    c = mmg.counts(tb, cfg, subjects, lr, boot).with_delay.unstack()
    h, p, ph_ = mmg.kw_posthoc({k: c[k].values.astype(float) for k in mmg.PAIRS})
    ph_ = ph_.set_index(["a", "b"])
    out = {"boot": boot, "config": cfg, "lr": lr, "kw_p": p}
    for col in ("tukey", "lsd"):
        hits = [bool(lookup(ph_, "Q3-Q4", o)[col]) and lookup(ph_, "Q3-Q4", o).rank_diff > 0 for o in OTHERS]
        out[f"{col}_n"] = sum(hits)
        out[f"{col}_Q1Q4"] = bool(lookup(ph_, "Q3-Q4", "Q1-Q4")[col])
        out[f"{col}_ok"] = sum(hits) == 4 and not out[f"{col}_Q1Q4"]
    out["ok"] = out["tukey_ok"] or out["lsd_ok"]
    out["partial"] = max(out["tukey_n"], out["lsd_n"]) >= 2
    return out

r6b = summarise([eval_6b(*r) for r in readings() if r[3] == "dist3"])
print("partially (at least two of four):", int(r6b.partial.sum()))
print("Tukey-Kramer, number of the four significant:", r6b.tukey_n.value_counts().sort_index().to_dict())
print("LSD, number of the four significant:", r6b.lsd_n.value_counts().sort_index().to_dict())
print("\nprimary combination:")
print(r6b.head(1).round(4).to_string(index=False))
print("\nmatching combinations:")
print(r6b[r6b.ok].round(4).to_string(index=False))
c = mmg.counts(tabs_boot[0], PRIMARY, subjects, "a", "sig").with_delay.unstack()
print("\nPrimary combination, segments with delay per subject: medians", c.median().to_dict())
''', ["claim:fig6b-delay-count-test"])
md(r'''
**Result: reproduced, under one combination only.** Q3-Q4 differs from all four pairs with more segments, and
not from Q1-Q4, in one combination (envelope detection, median split, 3D CoG with squared weights, 30 s lag,
left-right reading b), by LSD; Tukey-Kramer never finds more than one of the four. Under the primary
combination the Kruskal-Wallis test is not significant and no comparison is.
''')

md(r'''
## multidirectional-propagation

> Propagation with delay is observed between both vertical and horizontal quadrant pairs, consistent with
> multidirectional propagation.
''')
code(r'''
rmd = r6.copy()
rmd["ok"] = (rmd[["Q1-Q2", "Q3-Q4", "Q1-Q4", "Q2-Q3"]] > 0).all(axis=1)
print("combinations:", len(rmd), "; every horizontal and vertical pair with segments with delay:", int(rmd.ok.sum()))
print("smallest total over subjects of a horizontal or vertical pair, over combinations:",
      int(rmd[["Q1-Q2", "Q3-Q4", "Q1-Q4", "Q2-Q3"]].min().min()))
print("\nprimary combination:", rmd.iloc[0][mmg.PAIRS].to_dict())
''', ["claim:multidirectional-propagation"])
md(r'''
**Result: reproduced.** Every horizontal and vertical pair has segments with delay in every combination; the
fewest in any such pair is 26 over all subjects.
''')

md(r'''
## high-speed-outliers

> Two segments gave high speeds of up to 40 cm/s, both with delays close to the 0.5 s boundary and about
> 20 cm between the centers of activity.

Reproduced when, under one reading (a: over 20 cm/s; b: over 30 cm/s), exactly two segments qualify, the
highest speed is within 36 to 44 cm/s, and both have |delay| under 1 s and a distance of 18 to 22 cm.
''')
code(r'''
def eval_out(boot, cfg, lr, dist, tb):
    seg = mmg.segments(tb, cfg, lr, boot, dist)
    s = seg[seg.with_delay]
    out = []
    for name, thr in (("a", 20), ("b", 30)):
        hi = s[s.speed > thr]
        ok = len(hi) == 2 and 36 <= hi.speed.max() <= 44 and (hi.delay.abs() < 1).all() and hi.dist.between(18, 22).all()
        out.append({"boot": boot, "config": cfg, "dist": dist, "reading": name, "n_high": len(hi),
                    "max_speed": s.speed.max(), "high_delay_max": hi.delay.abs().max() if len(hi) else np.nan,
                    "high_dist_range": (round(hi.dist.min(), 1), round(hi.dist.max(), 1)) if len(hi) else None, "ok": ok})
    return out

rout = summarise([x for r in readings() if r[2] == "a" for x in eval_out(*r)])
print("number of segments over the threshold, over combinations: reading (a) %d to %d, reading (b) %d to %d" % (
    rout[rout.reading == "a"].n_high.min(), rout[rout.reading == "a"].n_high.max(),
    rout[rout.reading == "b"].n_high.min(), rout[rout.reading == "b"].n_high.max()))
print("combinations with exactly two:", rout[rout.n_high == 2][["boot", "config", "dist", "reading", "max_speed", "high_delay_max", "high_dist_range"]].round(2).to_string(index=False))
print("\nprimary combination:")
print(rout.head(2).round(2).to_string(index=False))
s = mmg.segments(tabs_boot[0], PRIMARY, "a", "sig", "dist3")
s = s[s.with_delay].sort_values("speed", ascending=False)
print("\nPrimary combination, the ten fastest segments:")
print(s.head(10)[["subject", "pair", "window", "delay", "dist", "speed"]].round(2).to_string(index=False))
print("segments with delay: %d; speed median %.2f, 95th percentile %.2f, max %.2f cm/s" % (
    len(s), s.speed.median(), s.speed.quantile(0.95), s.speed.max()))
''', ["claim:high-speed-outliers"])
md(r'''
**Result: not reproduced.** No combination gives exactly two segments over 20 or 30 cm/s with a top speed
near 40 cm/s. Under the primary combination 38 segments exceed 20 cm/s and 12 exceed 30 cm/s, all with
delays just above 0.5 s; the paper's two cases are a much smaller tail.
''')

md(r'''
## How much the bootstrap seed matters

The bootstrap pipelines are run again under the seed plus 1000, 2000, 3000 and 4000, and each claim's
criterion is applied to the combinations that use the bootstrap.
''')
code(r'''
t0 = time.time()
for k in (1000, 2000, 3000, 4000):
    tabs_boot[k] = mmg.run(recs, pos, preps, boot_cfgs, {mmg.config_name(c): SEED + k for c in boot_cfgs})[0]
print(f"four more seeds in {time.time() - t0:.0f} s")
rows = []
for k, tb in tabs_boot.items():
    rd = [r for r in readings(tb) if r[0] == "sig"]
    e202 = pd.DataFrame([eval_202(*r) for r in rd])
    e4a = pd.DataFrame([x for r in rd if r[2] == "a" for x in eval_4a(*r)])
    e4b = pd.DataFrame([eval_4b(*r) for r in rd])
    e6 = pd.DataFrame([eval_6(*r) for r in rd if r[3] == "dist3"])
    e6b = pd.DataFrame([eval_6b(*r) for r in rd if r[3] == "dist3"])
    eo = pd.DataFrame([x for r in rd if r[2] == "a" for x in eval_out(*r)])
    _, _, p0, ph0 = posthoc_speeds(*rd[0])
    sig_primary = tb[(tb.config == PRIMARY) & tb.active].significant
    seg0 = mmg.segments(tb, PRIMARY, "a", "sig", "dist3")
    g0 = mmg.grand_average(seg0, "a")
    rows.append({"seed": SEED + k, "significant_primary": int(sig_primary.sum()),
                 "202_ok": int(e202.ok.sum()), "4a_ok": int(e4a.ok.sum()), "4a_primary": (round(g0.min(), 2), round(g0.max(), 2)),
                 "4b_best": int(e4b.n_within.max()), "4b_primary": int(e4b.n_within.iloc[0]),
                 "within_tukey_primary": sum(bool(lookup(ph0, x, y).tukey) for x, y in WITHIN),
                 "cross_tukey_primary": sum(bool(lookup(ph0, x, y).tukey) and lookup(ph0, x, y).rank_diff < 0 for x, y in CROSS),
                 "6a_ok": int((e6.total_top | e6.median_top).sum()), "6b_ok": int(e6b.ok.sum()), "out_ok": int(eo.ok.sum()),
                 "out_primary_n20": int(eo.n_high.iloc[0])})
seeds = pd.DataFrame(rows)
print("Bootstrap combinations only (the others draw nothing):")
print(seeds.to_string(index=False))
''', ["claim:fig4b-no-difference-within-orientation", "claim:example-subject-202", "claim:fig4b-median-speeds"])

md(r'''
## Summary

| Claim | Outcome |
|---|---|
| cohort | reproduced |
| example-subject-202 | not reproduced |
| fig4a-speed-range | reproduced (envelope detection only) |
| fig4b-median-speeds | partially reproduced (at best 5 of 6) |
| fig4b-no-difference-within-orientation | reproduced |
| fig4b-crossed-differ | reproduced (left-right reading b, no bootstrap filter) |
| fig5-more-active-q3q4 | reproduced |
| fig6a-more-delay-q3q4 | reproduced (envelope detection only) |
| fig6b-delay-count-test | reproduced (one combination, LSD) |
| multidirectional-propagation | reproduced |
| high-speed-outliers | not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**How the analysis differs from the paper's.** The dataset holds the processed signals (downsampled,
filtered, movement removed), so those steps are the authors'. Contraction detection, the CoG, the delay
and the bootstrap follow the cited papers (refs 26, 24, 27), with three choices of this attempt: the
preference of affinity propagation (scikit-learn's default), centring the CoGs before the correlation, and
the factor 1.5 of the envelope detection. Which way the array points on the body is assumed (+y up, MR the
subject's right) and both left-right readings are run. Most outcomes match only under some combinations of
the readings, as the criteria allow; the notes say which.

**What was found about the dataset.** The 25 records are the 25 processed subjects of Table 1, each of the
analysed length, with Table 1's days to delivery and dilation in the headers; no record is duplicated. The
project page points to array diagrams (SARAarray.eps, .tif) that are not in the version, and nothing in the
files says how the sensor coordinates lie on the body. The dataset holds no contraction markers.
''')

code(r'''
print(f"notebook ran in {(time.time() - started) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB")
''')

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nbf.write(nb, "entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb")
print("written", len(cells))
PYEOF
cd $TMPDIR; . dev/bin/activate; uv pip install -q nbformat nbconvert ipykernel 2>&1|tail -1; python nb/build_nb.py
```

```
written 61
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'E'
s=open('build_nb.py').read()
s=s.replace('''print("gestational age: %dw%dd to %dw%dd" % (*ga_weeks.min(axis=0) if False else ga_weeks.loc[ga_weeks[0].idxmin()],
                                              *ga_weeks.loc[(ga_weeks[0] * 7 + ga_weeks[1]).idxmax()]))
print("weeks range:", ga_weeks[0].min(), "to", ga_weeks[0].max())''','''days = ga_weeks[0] * 7 + ga_weeks[1]
print("gestational age: %s to %s" % (info.GA[days.idxmin()], info.GA[days.idxmax()]))''')
s=s.replace('''    h, p, ph = mmg.kw_posthoc({k: ps[k].dropna().values for k in mmg.PAIRS})
    ph = ph.set_index(["a", "b"])
    def get(x, y):
        return ph.loc[(x, y)] if (x, y) in ph.index else ph.loc[(y, x)] * [-1, -1, 1, 1] if False else (ph.loc[(y, x)])
    return ps, h, p, ph''','''    h, p, ph = mmg.kw_posthoc({k: ps[k].dropna().values for k in mmg.PAIRS})
    return ps, h, p, ph.set_index(["a", "b"])''')
s=s.replace('''rows from Q (y about 21 cm, 7 sensors... the widest rows in the middle) to A (y about -24 cm, 4
sensors).''','''rows run from Q (y about 21 cm) to A (y about -24 cm), the array narrowing towards A.''')
s=s.replace("x; rows run from Q","x; the rows run from Q") if False else s
open('build_nb.py','w').write(s)
E
python build_nb.py && . ../dev/bin/activate && python - <<'E'
import nbformat as nbf, os
nb=nbf.read('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'recs = mmg.load_all' in c.source:
        c.source=c.source.replace('recs = mmg.load_all(names, sums)','import pickle; _,_,_,recs = pickle.load(open(os.environ["TMPDIR"]+"/cache.pkl","rb"))').replace('import time','import time, os')
    if c.cell_type=='code' and 'four more seeds' in c.source:
        c.source='pass'
nbf.write(nb,'dev.ipynb')
E
cp entries/escalona-vargas-2015/mmg.py . ; time PYTHONPATH=. jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -3
```

```
written 61
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 190765 bytes to dev_out.ipynb

real	8m3.556s
user	25m25.930s
sys	0m15.766s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'E'
import nbformat as nbf
nb=nbf.read('dev_out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''.join(o.get('text','') if o.output_type=='stream' else (o.get('data',{}).get('text/plain','') if o.output_type!='error' else 'ERROR '+o.ename+': '+o.evalue) for o in c.outputs)
    print(f'=== cell {i} tags={c.metadata.get("tags")}'); print(out[:6000])
E
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d004b97b-49ef-482a-b9f8-5c507ead81c8/tool-results/bh8rpfwa7.txt

Preview (first 2KB):
=== cell 1 tags=None
read 25 records and the sensor positions of mmgdb 1.0.0 in 2 s

=== cell 3 tags=['sanity']
   record subject    GA  fs_Hz  channels  samples  minutes units  days_to_delivery gestation_header  dilation_header        min_pT       max_pT      sd_pT
202_38w0d     202 38w0d     32       148    32640     17.0    pT                 1             38+0        2-3/50/-3    -59.529213    50.397449   1.432938
203_37w3d     203 37w3d     32       148    28800     15.0    pT                24             37+3        2/25/high     -7.083598     6.117497   0.366375
204_37w6d     204 37w6d     32       148    35520     18.5    pT                 2             37+6        3-4/50/-2    -10.041702    17.074076   0.346500
205_40w1d     205 40w1d     32       148    26880     14.0    pT                 0             40+1        3-4/50/-2     -2.361637     3.268425   0.246168
207_38w2d     207 38w2d     32       148    32640     17.0    pT                 4             38+2        1-2/25/-3     -8.626357     8.656949   0.684646
209_37w3d     209 37w3d     32       148    34560     18.0    pT                10             37+3          3/50/-3     -5.413116     5.146727   0.287030
210_37w3d     210 37w3d     32       148    34560     18.0    pT                 0             37+3            4/*/*    -10.539258    10.017205   0.425787
211_37w2d     211 37w2d     32       148    32640     17.0    pT                12             37+2   1-2/thick/high -43832.226562 56303.765625 285.460297
212_39w0d     212 39w0d     32       148    26880     14.0    pT                 1             39+0        2-3/50/-2    -11.708520     5.598487   0.312538
213_37w4d     213 37w4d     32       148    26880     14.0    pT                18             37+4    f
[... 4 more lines not kept]
```

**Agent**

Record 211 has values up to about ±56,000 pT (SD 285 pT, against under 1.5 pT in the other records). I'll look into that after reading the full output.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d004b97b-49ef-482a-b9f8-5c507ead81c8/tool-results/bh8rpfwa7.txt"
}
```

```
1	=== cell 1 tags=None
2	read 25 records and the sensor positions of mmgdb 1.0.0 in 2 s
3	
4	=== cell 3 tags=['sanity']
5	   record subject    GA  fs_Hz  channels  samples  minutes units  days_to_delivery gestation_header  dilation_header        min_pT       max_pT      sd_pT
6	202_38w0d     202 38w0d     32       148    32640     17.0    pT                 1             38+0        2-3/50/-3    -59.529213    50.397449   1.432938
7	203_37w3d     203 37w3d     32       148    28800     15.0    pT                24             37+3        2/25/high     -7.083598     6.117497   0.366375
8	204_37w6d     204 37w6d     32       148    35520     18.5    pT                 2             37+6        3-4/50/-2    -10.041702    17.074076   0.346500
9	205_40w1d     205 40w1d     32       148    26880     14.0    pT                 0             40+1        3-4/50/-2     -2.361637     3.268425   0.246168
10	207_38w2d     207 38w2d     32       148    32640     17.0    pT                 4             38+2        1-2/25/-3     -8.626357     8.656949   0.684646
11	209_37w3d     209 37w3d     32       148    34560     18.0    pT                10             37+3          3/50/-3     -5.413116     5.146727   0.287030
12	210_37w3d     210 37w3d     32       148    34560     18.0    pT                 0             37+3            4/*/*    -10.539258    10.017205   0.425787
13	211_37w2d     211 37w2d     32       148    32640     17.0    pT                12             37+2   1-2/thick/high -43832.226562 56303.765625 285.460297
14	212_39w0d     212 39w0d     32       148    26880     14.0    pT                 1             39+0        2-3/50/-2    -11.708520     5.598487   0.312538
15	213_37w4d     213 37w4d     32       148    26880     14.0    pT                18             37+4    ft/thick/high     -3.093142     2.819151   0.359072
16	214_37w3d     214 37w3d     32       148    24960     13.0    pT                 2             37+3    ft/thick/high    -12.577868    11.357326 
[... 390 more lines not kept]
```

**Agent**

Record 211 (SD 285 pT) and record 235 (SD 806 pT) are far outside the others (0.25 to 1.4 pT), and 229 reaches ±220 pT. Checking which channels and times hold these values:

**Agent calls Bash**

```bash
cd $TMPDIR; . dev/bin/activate; export PYTHONPATH=$TMPDIR/nb; python - <<'E'
import pickle, numpy as np, pandas as pd
sums,names,pos,recs=pickle.load(open('cache.pkl','rb'))
for r in recs:
    s=r['signal']; sd=s.std(0); med=np.median(sd)
    bad=np.flatnonzero(sd>10*med)
    if len(bad) or np.abs(s).max()>50:
        print(r['name'], 'median ch sd %.3f'%med, 'channels sd>10x median:', [(r['channels'][i], round(float(sd[i]),1)) for i in bad][:10])
        # time extent of large values
        big=np.abs(s)>20*med*5
        t=np.flatnonzero(big.any(1))
        if len(t): print('   samples with |x|>100x median sd:', len(t), 'from %.0f s to %.0f s'%(t.min()/32,t.max()/32), 'channels involved', big.any(0).sum())
        # windows
        w=(np.abs(s[:len(s)//960*960]).reshape(-1,960,s.shape[1]).max(1)>20*med*5).any(1)
        print('   windows affected', np.flatnonzero(w))
E
```

```
202_38w0d median ch sd 0.538 channels sd>10x median: [('MLI5', 8.0), ('MLI6', 6.1)]
   samples with |x|>100x median sd: 19 from 691 s to 767 s channels involved 1
   windows affected [23 25]
211_37w2d median ch sd 0.218 channels sd>10x median: [('MLP3', 36.1), ('MLJ3', 3472.6)]
   samples with |x|>100x median sd: 9581 from 0 s to 551 s channels involved 2
   windows affected [ 0  1  2  3  4  5  6  8  9 10 11 12 14 15 16 17 18]
229_39w1d median ch sd 0.289 channels sd>10x median: [('MLP3', 13.2)]
   samples with |x|>100x median sd: 452 from 0 s to 20 s channels involved 1
   windows affected [0]
235_39w0d median ch sd 0.654 channels sd>10x median: [('MRC2', 9808.2)]
   samples with |x|>100x median sd: 20100 from 0 s to 630 s channels involved 3
   windows affected [ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd entries/escalona-vargas-2015 && python - <<'E'
s=open('mmg.py').read()
s=s.replace('''    ap = AffinityPropagation(affinity="precomputed", random_state=0).fit(sim)
    if len(ap.cluster_centers_indices_) == 0:  # did not converge
        return np.zeros(len(y), bool)''','''    ap = AffinityPropagation(affinity="precomputed", max_iter=AP_MAX_ITER, random_state=0).fit(sim)
    if len(ap.cluster_centers_indices_) == 0:  # did not converge: no burst marked (counted in prepare)
        return np.zeros(len(y), bool)''')
s=s.replace('''BLOCK_S = 1             # ref 27, disjoint one-second blocks''','''BLOCK_S = 1             # ref 27, disjoint one-second blocks
AP_MAX_ITER = 2000      # affinity propagation iterations; a standard choice (scikit-learn's default is 200)
BAD_SD_FACTOR = 10      # a channel whose SD exceeds this many times the record's median channel SD is excluded''')
s=s.replace('''- Reading (b) of the claims file for detection''','''- Channels whose standard deviation exceeds 10 times the median over the record's channels are
  left out of every quadrant (`bad_channels`). The paper says nothing of bad channels; four
  records hold channels with artefacts up to 16,000 times the median, which would pin the
  amplitude-weighted CoG of their quadrant to one sensor. This is an assumption of this attempt;
  the primary pipeline is also run with them kept (`exclude=False`).
- Reading (b) of the claims file for detection''')
# analyse_record: drop list
s=s.replace('''                   amp: np.ndarray | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:''','''                   amp: np.ndarray | None = None, drop: list[str] = ()) -> tuple[pd.DataFrame, pd.DataFrame]:''')
s=s.replace('''    chans = [c for c in rec["channels"] if c in pos.index]
    col = [rec["channels"].index(c) for c in chans]
    xyz = pos.loc[chans, ["x", "y", "z"]].to_numpy()
    quad = quadrants(pos, split).loc[chans].to_numpy()
    if amp is None:
        amp = np.abs(hilbert(rec["signal"][:, col].astype(float), axis=0))
    act = active[:, col]''','''    chans = [c for c in rec["channels"] if c in pos.index]
    col = [rec["channels"].index(c) for c in chans]
    if amp is None:
        amp = np.abs(hilbert(rec["signal"][:, col].astype(float), axis=0))
    act = active[:, col]
    keep = np.array([c not in drop for c in chans])
    chans, amp, act = [c for c, k in zip(chans, keep) if k], amp[:, keep], act[:, keep]
    xyz = pos.loc[chans, ["x", "y", "z"]].to_numpy()
    quad = quadrants(pos, split).loc[chans].to_numpy()''')
# prepare
s=s.replace('''    sig = rec["signal"].astype(float)
    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": detect_hw(sig), "env": detect_envelope(sig)}''','''    sig = rec["signal"].astype(float)
    y = window_hilbert_power(sig)
    hw = np.column_stack([ap_threshold_marker(y[:, c]) for c in range(y.shape[1])])
    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": hw, "env": detect_envelope(sig),
            "bad": bad_channels(rec), "ap_failed": ap_failures(y)}


def bad_channels(rec: dict) -> list[str]:
    sd = rec["signal"].std(axis=0)
    return [c for c, v in zip(rec["channels"], sd) if v > BAD_SD_FACTOR * np.median(sd)]


def ap_failures(y: np.ndarray) -> int:
    """Sensors whose affinity propagation did not converge (no burst marked for them)."""
    n = 0
    for c in range(y.shape[1]):
        yn = y[:, c] / y[:, c].min()
        if yn.max() <= 1:
            continue
        ap = AffinityPropagation(affinity="precomputed", max_iter=AP_MAX_ITER, random_state=0).fit(
            -np.subtract.outer(yn, yn) ** 2)
        n += len(ap.cluster_centers_indices_) == 0
    return n''')
s=s.replace('''PRIMARY = {"detection": "hw", "split": "range", "series": "cog", "weight": "abs", "mode": "within",
           "max_lag_s": 15.0}''','''PRIMARY = {"detection": "hw", "split": "range", "series": "cog", "weight": "abs", "mode": "within",
           "max_lag_s": 15.0, "exclude": True}''')
s=s.replace('''    return [{"detection": d, "split": s, "series": se, "weight": w, "mode": m, "max_lag_s": l}
            for d in DETECTIONS''','''    return [{"detection": d, "split": s, "series": se, "weight": w, "mode": m, "max_lag_s": l, "exclude": True}
            for d in DETECTIONS''')
s=s.replace('''    return f"{c['detection']}/{c['split']}/{c['series']}-{c['weight']}/{c['mode']}{c['max_lag_s']:g}"''','''    name = f"{c['detection']}/{c['split']}/{c['series']}-{c['weight']}/{c['mode']}{c['max_lag_s']:g}"
    return name if c.get("exclude", True) else name + "/keep-bad"''')
s=s.replace('''        out, frac = analyse_record(rec, pos, prep[c["detection"]], c["split"], c["series"], c["weight"],
                                   c["mode"], c["max_lag_s"], rng, amp=prep["amp"])''','''        drop = prep["bad"] if c.get("exclude", True) else []
        out, frac = analyse_record(rec, pos, prep[c["detection"]], c["split"], c["series"], c["weight"],
                                   c["mode"], c["max_lag_s"], rng, amp=prep["amp"], drop=drop)''')
open('mmg.py','w').write(s)
E
grep -n "def detect_hw" -A5 mmg.py | head; grep -n "AP_MAX_ITER\|drop" mmg.py | head -20
```

```
Thu Dec  3 02:12:15 UTC 2026
207:def detect_hw(signal: np.ndarray) -> np.ndarray:
208-    """Hilbert-wavelet detection of ref 26 on each sensor: (windows, channels) bool."""
209-    y = window_hilbert_power(signal)
210-    return np.column_stack([ap_threshold_marker(y[:, c]) for c in range(y.shape[1])])
211-
212-
19:  claims file's opening comment. A remainder shorter than 30 s at the end is dropped (ref 26,
98:AP_MAX_ITER = 2000      # affinity propagation iterations; a standard choice (scikit-learn's default is 200)
200:    ap = AffinityPropagation(affinity="precomputed", max_iter=AP_MAX_ITER, random_state=0).fit(sim)
300:                   amp: np.ndarray | None = None, drop: list[str] = ()) -> tuple[pd.DataFrame, pd.DataFrame]:
312:    keep = np.array([c not in drop for c in chans])
418:        ap = AffinityPropagation(affinity="precomputed", max_iter=AP_MAX_ITER, random_state=0).fit(
430:        drop = prep["bad"] if c.get("exclude", True) else []
432:                                   c["mode"], c["max_lag_s"], rng, amp=prep["amp"], drop=drop)
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'E'
s=open('build_nb.py').read()
# finding cell for artefact channels, after the orientation finding
anchor = '''md(r\'\'\'
## The pipeline, on every recording'''
add = '''md(r\'\'\'
Some channels hold artefacts far larger than the uterine signal: their standard deviation is tens to
thousands of times the median over the record's channels. The project page describes the records as
filtered and cleaned of movement; it does not mention bad channels, and nothing marks them.
\'\'\')

code(r\'\'\'
rows = []
for r in recs:
    sd = pd.Series(r["signal"].std(axis=0), index=r["channels"])
    ratio = sd / sd.median()
    for ch in ratio[ratio > mmg.BAD_SD_FACTOR].index:
        x = r["signal"][:, r["channels"].index(ch)]
        big = np.abs(x) > 100 * sd.median()
        rows.append({"record": r["name"], "channel": ch, "sd_pT": sd[ch], "median_channel_sd_pT": sd.median(),
                     "ratio": ratio[ch], "max_abs_pT": np.abs(x).max(), "seconds_over_100x_median_sd": big.sum() / r["fs"]})
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("records with any channel over %d times the median SD: %d of %d" % (mmg.BAD_SD_FACTOR, len({x["record"] for x in rows}), len(recs)))
\'\'\', ["finding-artefact-channels"])

'''
s=s.replace(anchor, add+anchor,1)
s=s.replace('''warnings.filterwarnings("ignore", category=DeprecationWarning)''','''warnings.filterwarnings("ignore", category=DeprecationWarning)
from sklearn.exceptions import ConvergenceWarning
warnings.filterwarnings("ignore", category=ConvergenceWarning)''')
s=s.replace('''print("30 s windows per record: %d to %d, total %d" % (marker.windows.min(), marker.windows.max(), marker.windows.sum()))''','''print("30 s windows per record: %d to %d, total %d" % (marker.windows.min(), marker.windows.max(), marker.windows.sum()))
print("sensors whose affinity propagation did not converge in %d iterations (no burst marked): %d of %d" % (
    mmg.AP_MAX_ITER, sum(p["ap_failed"] for p in preps), sum(p["hw"].shape[1] for p in preps)))
print("channels left out as artefacts:", {r["name"]: p["bad"] for r, p in zip(recs, preps) if p["bad"]})''')
s=s.replace('''boot_cfgs = mmg.one_factor_configs()''','''boot_cfgs = mmg.one_factor_configs() + [dict(mmg.PRIMARY, exclude=False)]''')
s=s.replace('''    out = [("sig", PRIMARY, "a", "dist3", tb)]
    for cfg in tb.config.unique():''','''    out = [("sig", PRIMARY, "a", "dist3", tb)]
    for cfg in [c for c in tb.config.unique() if not c.endswith("keep-bad")]:''')
s=s.replace('''print("peak C, median %.3f; surrogate limit, median %.3f" % (pb.c_peak.median(), pb.c_limit.median()))''','''print("peak C, median %.3f; surrogate limit, median %.3f" % (pb.c_peak.median(), pb.c_limit.median()))

# Variant: the primary combination with the artefact channels kept.
KEEP = PRIMARY + "/keep-bad"
for cfg in (PRIMARY, KEEP):
    sg = mmg.segments(tabs_boot[0], cfg, "a", "sig", "dist3")
    ga = mmg.grand_average(sg, "a")
    med = mmg.pair_speeds(sg).median()
    s211 = sg[(sg.subject == "211") & sg.with_delay]
    print(f"\\n{cfg}: segments with delay {int(sg.with_delay.sum())}; subject averages {ga.min():.2f} to {ga.max():.2f} cm/s;"
          f" pair medians {med.round(2).to_dict()}")
    print("   subject 211: %d segments with delay, distance median %.1f cm, distances by pair %s" % (
        len(s211), s211.dist.median(), s211.groupby("pair").dist.median().round(1).to_dict()))''')
open('build_nb.py','w').write(s)
E
python build_nb.py && . ../dev/bin/activate && python - <<'E'
import nbformat as nbf
nb=nbf.read('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'recs = mmg.load_all' in c.source:
        c.source=c.source.replace('recs = mmg.load_all(names, sums)','import pickle, os; _,_,_,recs = pickle.load(open(os.environ["TMPDIR"]+"/cache.pkl","rb"))')
    if c.cell_type=='code' and 'four more seeds' in c.source:
        c.source='pass'
nbf.write(nb,'dev.ipynb')
E
cp entries/escalona-vargas-2015/mmg.py . ; time PYTHONPATH=. jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=3000 2>&1 | tail -1; python - <<'E' > dev_out.txt
import nbformat as nbf
nb=nbf.read('dev_out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''.join(o.get('text','') if o.output_type=='stream' else (o.get('data',{}).get('text/plain','') if o.output_type!='error' else 'ERROR '+o.ename+': '+o.evalue) for o in c.outputs)
    print(f'=== cell {i} tags={c.metadata.get("tags")}'); print(out[:5000])
E
sed -n '/finding-artefact/,$p' dev_out.txt
```

```
written 63
[NbConvertApp] Writing 191088 bytes to dev_out.ipynb

real	8m53.989s
user	27m54.699s
sys	0m19.540s
=== cell 18 tags=['finding-artefact-channels']
   record channel       sd_pT  median_channel_sd_pT        ratio   max_abs_pT  seconds_over_100x_median_sd
202_38w0d    MLI5    7.950000                  0.54    14.770000    59.529999                         0.59
202_38w0d    MLI6    6.060000                  0.54    11.260000    35.049999                         0.00
211_37w2d    MLP3   36.070000                  0.22   165.240005   771.270020                        70.88
211_37w2d    MLJ3 3472.550049                  0.22 15909.969727 56303.761719                       260.25
229_39w1d    MLP3   13.190000                  0.29    45.720001   220.080002                        14.12
235_39w0d    MRC2 9808.230469                  0.65 14993.910156 14597.540039                       628.12
records with any channel over 10 times the median SD: 4 of 25

=== cell 20 tags=None
contraction markers and Hilbert amplitudes in 47 s
Fraction of sensor-windows marked contractile, by detection (over subjects):
              count   mean    std    min    25%    50%    75%    max
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'E'
s=open('build_nb.py').read()
s=s.replace('''for k in (1000, 2000, 3000, 4000):
    tabs_boot[k] = mmg.run(recs, pos, preps, boot_cfgs, {mmg.config_name(c): SEED + k for c in boot_cfgs})[0]''','''seed_cfgs = [c for c in boot_cfgs if c.get("exclude", True)]
for k in (1000, 2000, 3000, 4000):
    tabs_boot[k] = mmg.run(recs, pos, preps, seed_cfgs, {mmg.config_name(c): SEED + k for c in seed_cfgs})[0]''')
s=s.replace('''    rows.append({"seed": SEED + k, "significant_primary": int(sig_primary.sum()),
                 "202_ok": int(e202.ok.sum()),''','''    rows.append({"seed": SEED + k, "significant_primary": int(sig_primary.sum()),
                 "202_ok": int(e202.ok.sum()), "202_primary": bool(e202.ok.iloc[0]),
                 "202_primary_ranges": (round(e202.delay_min.iloc[0], 2), round(e202.delay_max.iloc[0], 2), round(e202.dist_min.iloc[0], 1), round(e202.dist_max.iloc[0], 1)),''')
s=s.replace('''print("\\ncombinations with the fewest out-of-range delays''','''print("\\nvariant, the primary combination with the artefact channels kept:")
print(pd.DataFrame([eval_202("sig", KEEP, "a", "dist3", tabs_boot[0])]).round(2).to_string(index=False))
print("\\ncombinations with the fewest out-of-range delays''')
open('build_nb.py','w').write(s)
E
grep -n "variant, the primary combination with the artefact" build_nb.py | head -2; python build_nb.py && . ../dev/bin/activate && python - <<'E'
import nbformat as nbf
nb=nbf.read('entries/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code' and 'recs = mmg.load_all' in c.source:
        c.source=c.source.replace('recs = mmg.load_all(names, sums)','import pickle, os; _,_,_,recs = pickle.load(open(os.environ["TMPDIR"]+"/cache.pkl","rb"))')
nbf.write(nb,'dev.ipynb')
E
date -u; time PYTHONPATH=. jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=5000 2>&1 | tail -1; python - <<'E' > dev_out.txt
import nbformat as nbf
nb=nbf.read('dev_out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''.join(o.get('text','') if o.output_type=='stream' else (o.get('data',{}).get('text/plain','') if o.output_type!='error' else 'ERROR '+o.ename+': '+o.evalue) for o in c.outputs)
    print(f'=== cell {i} tags={c.metadata.get("tags")}'); print(out[:5000])
E
grep -n "ERROR" dev_out.txt; grep -n "variant, the primary" -A3 dev_out.txt; sed -n '/cell 60/,$p' dev_out.txt
```

```
399:print("\nvariant, the primary combination with the artefact channels kept:")
written 63
Thu Dec  3 02:22:00 UTC 2026
[NbConvertApp] Writing 195602 bytes to dev_out.ipynb

real	29m6.568s
user	102m3.738s
sys	0m43.472s
160:variant, the primary combination with the artefact channels kept:
161-boot                             config lr  dist  n  delay_min  delay_max  dist_min  dist_max  share_Q1Q3Q4  crossed_a  crossed_b  ranges    ok  partial
162- sig hw/range/cog-abs/within15/keep-bad  a dist3 50       0.69      14.78       8.9     23.68          0.52       True       True   False False    False
163-
=== cell 60 tags=['claim:fig4b-no-difference-within-orientation', 'claim:example-subject-202', 'claim:fig4b-median-speeds']
four more seeds in 1203 s
Bootstrap combinations only (the others draw nothing):
      seed  significant_primary  202_ok  202_primary        202_primary_ranges  4a_ok   4a_primary  4b_best  4b_primary  within_tukey_primary  cross_tukey_primary  6a_ok  6b_ok  out_ok  out_primary_n20
1612066337                 1125       6         True  (1.09, 15.0, 11.2, 23.8)      0 (2.73, 6.95)        4           3                     0                    0      0      0       0               36
1612067337                 1114       4        False (0.94, 14.75, 10.7, 23.8)      0 (3.04, 6.38)        4           4                     0                    0      2      0       0               33
1612068337                 1141       2        False (0.81, 14.75, 10.7, 23.8)      0  (2.72, 6.4)        5           3                     0                    0      2      0       0               33
1612069337                 1129       4        False (0.94, 14.75, 10.7, 23.8)      0 (2.68, 6.15)        3           2                     0                    1      2      0       0               30
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python - <<'E'
s=open('build_nb.py').read()
import re
def rep(old_start, new):
    global s
    i=s.index(old_start); j=s.index("''')", i)
    s=s[:i]+new.strip("\n")+"\n"+s[j:]
rep("**Result: not reproduced.** No combination puts every delay", '''**Result: reproduced, resting on assumptions.** Under the primary combination the 42 segments with delay of
subject 202 run from 1.09 to 15.0 s and 11.2 to 23.8 cm, inside the widened ranges; the pairs among Q1, Q3
and Q4 hold 52% of them; the crossed pairs have the largest median distances (22.3 and 21.7 cm against 12.8
to 18.2 cm), and reading (b) holds as well. 8 of 220 combinations match. The match rests on leaving out the
artefact channels (kept, the shortest distance is 8.9 cm) and on the bootstrap draw: under the four other
seeds the primary combination's shortest delay is 0.81 to 0.94 s, outside the range, while 2 to 4 other
combinations still match.''')
rep("**Result: reproduced, resting on the envelope detection.** Under the primary combination the subject", '''**Result: reproduced, resting on the envelope detection.** Under the primary combination the subject averages
run from 2.73 to 6.95 cm/s (grand average a; 2.66 to 6.62 under b), narrower than the paper's 1.3 to 9.5.
Both ends fall within tolerance in 8 of 220 combinations, all with the envelope detection and no bootstrap
filter (four pipelines, each under both distances), for example 1.28 to 8.64 cm/s with the range split,
scalar strength and 15 s lag. No combination with the Hilbert-wavelet detection of ref 26 matches. All
subject averages lie inside 1.17 to 10.45 cm/s in 168 combinations.''')
rep("**Result: partially reproduced.** No combination puts all six", '''**Result: partially reproduced.** No combination puts all six medians within 10%. The best, with the
Hilbert-wavelet detection, range split, scalar strength with squared weights, 20 s lag and left-right
reading (b), puts five within (3.53, 4.35, 2.41, 3.15, 3.78 and 2.42 cm/s; Q1-Q2 is the one out); 14
combinations put four within. Under the primary combination three are within (Q1-Q2 4.27, Q1-Q3 4.39,
Q2-Q3 3.29) and Q1-Q4, Q2-Q4 and Q3-Q4 are higher (3.22, 6.74, 3.22).''')
rep("**Result: reproduced.** Under the primary combination none of the three within-orientation", '''**Result: reproduced.** Under the primary combination none of the three within-orientation comparisons is
significant by Tukey-Kramer at 0.01 (z = 1.65, 0.68 and -0.49 against a critical 3.36), nor by LSD
(critical 2.58), while the Kruskal-Wallis test over the six pairs gives H = 18.0, p = 0.0029. Over all 220
combinations, Tukey-Kramer finds one within-orientation difference in 8 and none in 212.''')
rep("**Result: reproduced.** All four comparisons are significant with the crossed", '''**Result: reproduced, resting on the left-right reading.** All four comparisons are significant at 0.01 with
the crossed pairs faster in 56 of 220 combinations (26 of them by Tukey-Kramer), 46 of the 56 under
left-right reading (b); the first is the primary pipeline without the bootstrap filter under reading (b).
Under the primary combination the crossed pairs are faster in all four comparisons, but none is
significant by Tukey-Kramer (z = -2.03 to -2.94) and one by LSD.''')
rep("**Result: reproduced.** Summed over subjects, Q3-Q4 has more windows", '''**Result: reproduced.** Summed over subjects, Q3-Q4 has more windows with over 20% of sensors active in both
quadrants than any other pair under every detection, split and left-right reading (750 against 726 to 735
in the primary pipeline; 138 against 86 to 106 with the envelope detection and range split). The median over
subjects (reading b) puts it on top in 6 of the 8. With the Hilbert-wavelet detection, 4402 of 4770 pair
windows are over 20%, so the margins are small.''')
rep("**Result: reproduced, resting on the envelope detection.** With the envelope detection, Q3-Q4", '''**Result: reproduced, resting on the envelope detection.** With the envelope detection and no bootstrap
filter, Q3-Q4 has the most segments with delay in 46 combinations (for example 122 against 79 to 102). With
the Hilbert-wavelet detection of ref 26, which marks most windows as active in every quadrant, Q3-Q4 is
never on top: under the primary combination it has 181 against 132 to 196.''')
rep("**Result: reproduced, under one combination only.**", '''**Result: reproduced, under two combinations only.** Q3-Q4 has significantly more segments with delay than
Q1-Q2, Q1-Q3, Q2-Q3 and Q2-Q4, and not than Q1-Q4, by LSD in 2 of 110 combinations (envelope detection,
median split, 3D CoG with squared weights, 20 or 30 s lag, left-right reading b). Tukey-Kramer never finds
more than one of the four. Under the primary combination the Kruskal-Wallis test gives p = 0.11 and no
comparison is significant.''')
rep("**Result: reproduced.** Every horizontal and vertical pair has segments", '''**Result: reproduced.** Every horizontal and vertical pair has segments with delay in all 110 combinations;
the fewest in any such pair, summed over subjects, is 23 (132 to 196 under the primary combination).''')
rep("**Result: not reproduced.** No combination gives exactly two", '''**Result: not reproduced.** No combination meets every part. Three pipelines give exactly two segments over
30 cm/s, with delays under 1 s; the closest (Hilbert-wavelet detection, range split, 3D CoG, 30 s lag,
significant delays) has a top speed of 36.3 cm/s but distances of 21.6 and 23.0 cm, outside 18 to 22, and
the others top out at 34.9 and 31.1 cm/s. Under the primary combination 36 segments exceed 20 cm/s and 12
exceed 30 cm/s, the fastest 39.3 cm/s (delay 0.56 s, 22.1 cm).''')
# seeds markdown after seeds cell
s=s.replace('''md(r\'\'\'
## Summary''','''md(r\'\'\'
Under all five seeds the outcomes stay as above: some bootstrap combination matches subject 202 under each
seed (2 to 6), though the primary combination does so only under the claim's own seed; the best count of
medians within tolerance among the bootstrap combinations is 3 to 5; Tukey-Kramer finds no
within-orientation difference under the primary combination; no bootstrap combination matches fig4a,
fig6b or the outliers.
\'\'\')

md(r\'\'\'
## Summary''')
s=s.replace('''| example-subject-202 | not reproduced |''','''| example-subject-202 | reproduced (primary combination; rests on excluding artefact channels) |''')
s=s.replace('''| fig6b-delay-count-test | reproduced (one combination, LSD) |''','''| fig6b-delay-count-test | reproduced (two combinations, LSD) |''')
s=s.replace('''Hilbert-wavelet detection and range split... ''','')
s=s.replace('''the factor 1.5 of the envelope detection. Which way''','''the factor 1.5 of the envelope detection, and leaving out channels whose SD exceeds 10 times the record's
median. Which way''')
s=s.replace('''files says how the sensor coordinates lie on the body. The dataset holds no contraction markers.''','''files says how the sensor coordinates lie on the body. Four records hold channels with artefacts 11 to
16,000 times the median channel SD (211 MLJ3, 235 MRC2 the worst), not marked. The dataset holds no
contraction markers, so the detection is this attempt's, following ref 26.

Most outcomes rest on a few of many combinations of readings, as the criteria allow, and on assumptions
of this attempt; the attempt record gives, for each claim, how many combinations match. The details the
paper leaves open are put to its authors as questions.''')
open('build_nb.py','w').write(s)
E
python build_nb.py; cd entries/escalona-vargas-2015; cat > requirements.in <<'E'
fsspec
aiohttp
requests
matplotlib
numpy
pandas
PyWavelets
scikit-learn
scipy
wfdb
E
date -u
```

```
written 64
Thu Dec  3 02:51:57 UTC 2026
```

**Agent**

Writing entry.yaml and the README, then lock and run.

**Agent calls Bash**

```bash
cd  python -c "import json;print(json.dumps(json.load(open('schemas/entry.schema.json')),indent=1)[:2500])"; grep -rl "physionet:" entries/*/entry.yaml | head -3
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "name",
  "type",
  "title",
  "description",
  "license",
  "notebooks",
  "related"
 ],
 "properties": {
  "schema_version": {
   "const": 1
  },
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/escalona-vargas-2015; cat > entry.yaml <<'E'
schema_version: 1
name: escalona-vargas-2015
type: reproduction
title: Propagation of uterine MMG signals across four abdominal quadrants (Escalona-Vargas et al. 2015)
description: Tests the findings of Escalona-Vargas, Govindan, Furdea, Murphy, Lowery and Eswaran (2015) on
  PhysioNet mmgdb 1.0.0, which holds the processed SARA magnetomyogram of the paper's 25 term subjects. It
  detects contractile activity per sensor, splits the array into four quadrants, finds the delay between
  their centers of gravity by cross-correlation, and compares propagation speeds and segment counts between
  quadrant pairs, under every combination of the readings the paper leaves open.
license: Apache-2.0
notebooks:
- path: reproduce_escalona_vargas_2015.ipynb
  title: Reproducing Escalona-Vargas et al. (2015) from PhysioNet mmgdb 1.0.0
  runtime_minutes: 35
helpers:
- mmg.py
related:
- id: physionet:mmgdb/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0140894
  relation: reproduces
E
cat > README.md <<'E'
# Escalona-Vargas et al. (2015) from PhysioNet mmgdb

Tests the findings of [Escalona-Vargas et al. (2015)](https://doi.org/10.1371/journal.pone.0140894) on
[PhysioNet mmgdb 1.0.0](https://physionet.org/content/mmgdb/1.0.0/), which holds the processed uterine
magnetomyogram (32 Hz, filtered, movement removed) of the paper's 25 term subjects, and the positions of the
SARA sensors.

| Claim | Outcome |
|---|---|
| 25 subjects processed, 15 delivering within 3 days | Reproduced |
| Subject 202: delays 1 to 16 s, distances 11 to 26 cm, crossed pairs farther apart | Reproduced (rests on assumptions) |
| Subject average speeds 1.3 to 9.5 cm/s | Reproduced (envelope detection only) |
| Median speeds per quadrant pair | Partially reproduced |
| No difference in speed within an orientation | Reproduced |
| Q1-Q4 and Q3-Q4 differ from both crossed pairs | Reproduced (left-right reading b) |
| Most active segments in Q3-Q4 | Reproduced |
| Most segments with delay in Q3-Q4 | Reproduced (envelope detection only) |
| Q3-Q4 has more segments with delay than every pair but Q1-Q4 | Reproduced (two combinations) |
| Propagation between vertical and horizontal pairs | Reproduced |
| Two high-speed segments near 40 cm/s | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper gives its contraction detection, center-of-gravity cross-correlation and bootstrap only by
citation; they are taken from the cited papers (Furdea et al. 2009 and 2011, Govindan et al. 2008). Many
details are still open, so the notebook runs every combination of the readings the claims file names, and
most outcomes hold under some combinations only. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/escalona-vargas-2015-01.yaml`](../../attempts/escalona-vargas-2015-01.yaml).

Checks made on the data: subjects, gestational ages, record lengths and days to delivery against the paper's
Table 1; sampling rate and filters against the power spectrum; the decoding against `wfdb.rdrecord`;
recordings deposited twice; sensor positions and channel names; channel artefacts.

- `reproduce_escalona_vargas_2015.ipynb`: the analysis, about 35 minutes, most of it the bootstrap.
- `mmg.py`: loading, contraction detection, quadrants, CoG, delay, bootstrap and the claim measures. Other
  notebooks on this dataset can import it.
E
cd  date -u; python tools/entry.py lock entries/escalona-vargas-2015 2>&1 | tail -3; python tools/entry.py check entries/escalona-vargas-2015 2>&1 | tail -10
```

```
Thu Dec  3 02:52:13 UTC 2026
wrote escalona-vargas-2015/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent**

The check passes. Running the entry from a clean environment (about 35 minutes):

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/escalona-vargas-2015 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-escalona-vargas-2015 in executed/escalona-vargas-2015/.venv/share/jupyter/kernels/registry-escalona-vargas-2015
0 error(s)
pass  reproduce_escalona_vargas_2015.ipynb  (1981 s)

real	33m11.818s
user	103m30.385s
sys	0m50.565s
Thu Dec  3 03:25:36 UTC 2026
```

**Agent**

The notebook passed in 33 minutes. Checking that the executed outputs match the Result texts, since the locked package versions may differ from my development environment:

**Agent calls Bash**

```bash
cd  ls executed/escalona-vargas-2015/; python - <<'E' > $TMPDIR/final_out.txt
import nbformat as nbf
nb=nbf.read('executed/escalona-vargas-2015/reproduce_escalona_vargas_2015.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    out=''.join(o.get('text','') if o.output_type=='stream' else (o.get('data',{}).get('text/plain','') if o.output_type!='error' else 'ERROR '+o.ename+': '+o.evalue) for o in c.outputs)
    print(f'=== cell {i} tags={c.metadata.get("tags")}'); print(out[:5000])
E
diff <(sed 's/in [0-9]* s//' $TMPDIR/nb/dev_out.txt) <(sed 's/in [0-9]* s//' $TMPDIR/final_out.txt) | head -60
```

```
reproduce_escalona_vargas_2015.ipynb
result.json
129c129
< peak memory 2.0 GB
---
> peak memory 2.1 GB
400,401c400,401
< === cell 62 tags=None
< notebook ran in 29.0 min; peak memory 2.0 GB
---
> === cell 63 tags=None
> notebook ran in 32.9 min; peak memory 2.1 GB
```

**Agent**

The executed outputs are identical to the development run, apart from timing, and every Result text matches the printed numbers. Now the attempt record. Checking the schema:

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(s['required']); print(list(s['properties']))
d=s.get('$defs',{})
for k in ['outcome','finding','dataset','provenance']:
    if k in d: print(k, d[k].get('required'), list(d[k].get('properties',{})))
print(list(d))
E
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
[]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
P=s['properties']
print(json.dumps(P['provenance'],indent=0)[:1500])
o=P['outcomes']['items']; print('OUT', o.get('required'), list(o.get('properties',{})))
f=P['findings']['items']; print('FIND', json.dumps(f)[:2500])
print('DS', json.dumps(P['datasets'])[:800])
print('INP', json.dumps(P['inputs'])[:600])
E
```

```
{
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"accountable"
],
"properties": {
"kind": {
"enum": [
"agent",
"person"
]
},
"accountable": {
"description": "The person or organisation responsible for this attempt.",
"type": "object",
"additionalProperties": false,
"required": [
"name"
[... 62 more lines not kept]
```

**Agent**

The schema is clear. Writing the attempt record with `yaml.safe_dump`, so that quoting is handled:

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/write_attempt.py <<'PYEOF'
import yaml
NB = "reproduce_escalona_vargas_2015.ipynb"
COMMON_DEV = [
    "Contraction detection, CoG, delay and bootstrap follow the cited methods (paper, Methods, Recordings, paragraphs 1 and 2, citing Furdea et al. 2009 [ref 26], Furdea et al. 2011 [ref 24] and Govindan et al. 2008 [ref 27]); mmg.py cites the passage for each parameter.",
    "Assumed, as the paper and the cited methods do not say, and run the same way in every combination. The CoG segments are centred before the correlation of ref 24 (eq. 3), which is uninformative on positions that are never near zero; affinity propagation uses scikit-learn's default preference; channels whose SD exceeds 10 times the record's median channel SD are left out (6 channels in 4 records); +y of the sensor positions is up and channels named MR are on the subject's right.",
    "The 15 s maximum lag within the window is ref 24's (section II.C) and is run in addition to the claims file's readings of 20 s and 30 s.",
    "Detection reading (b), the envelope threshold, uses 1.5 times the sensor's median window amplitude, a factor chosen here.",
]
SEEDNOTE = "The bootstrap is run under the claim's seed and four more; the outcome is the same under all five."

outcomes = [
 {"claim": "cohort", "outcome": "reproduced", "notebook": NB, "output": "claim:cohort", "measured": [25, 15],
  "notes": "The dataset holds the 25 subjects of Table 1 (37w0d to 40w3d), each record as long as Table 1's minutes analysed, with Table 1's days to delivery in the headers. From the headers 16 subjects delivered at most 3 days after the recording (reading a) and 15 fewer than 3 days after (reading b), which matches. The 11 excluded recordings are not deposited."},
 {"claim": "example-subject-202", "outcome": "reproduced", "notebook": NB, "output": "claim:example-subject-202",
  "measured": [1.09, 15.0, 11.16, 23.77], "assumed": True, "seed_sensitive": False,
  "notes": "Under the primary combination (Hilbert-wavelet detection, range split, 3D CoG with Hilbert-amplitude weights, 15 s lag, significant delays, left-right reading a, 3D distance) the 42 segments with delay of subject 202 run from 1.09 to 15.0 s and 11.16 to 23.77 cm, inside 0.9 to 17.6 s and 9.9 to 28.6 cm. Pairs among Q1, Q3 and Q4 hold 52% of them, the crossed pairs have the largest median distances (22.3 and 21.7 cm against 12.8 to 18.2), and reading (b) holds too. 8 of 220 combinations match, all with the bootstrap filter. With the artefact channels kept, the shortest distance is 8.9 cm and the primary combination does not match. Under the seed plus 1000 to 4000 the primary combination's shortest delay is 0.81 to 0.94 s and it does not match, but 2 to 4 other combinations do, so the outcome is the same under all five seeds.",
  "deviations": COMMON_DEV + ["Reproduced under 8 of 220 combinations of the readings, as the criterion allows (one combination suffices); under most combinations the shortest delay falls between 0.5 and 0.9 s."]},
 {"claim": "fig4a-speed-range", "outcome": "reproduced", "notebook": NB, "output": "claim:fig4a-speed-range",
  "measured": [1.28, 8.64], "assumed": True, "seed_sensitive": False,
  "notes": "Under the primary combination the subject averages run from 2.73 to 6.95 cm/s (grand average a; 2.66 to 6.62 under b). Both ends fall within tolerance in 8 of 220 combinations, all with the envelope detection (reading b) and no bootstrap filter; the first, the range split with scalar strength and 15 s lag, gives 1.28 to 8.64 cm/s. No combination with the Hilbert-wavelet detection of ref 26 matches. All subject averages lie inside 1.17 to 10.45 cm/s in 168 combinations. No bootstrap combination matches under any of the five seeds.",
  "deviations": COMMON_DEV + ["The outcome rests on detection reading (b), the envelope threshold, whose factor of 1.5 is this attempt's choice; the cited detection of ref 26 does not reproduce the range."]},
 {"claim": "fig4b-median-speeds", "outcome": "partially_reproduced", "notebook": NB, "output": "claim:fig4b-median-speeds",
  "measured": [3.53, 4.35, 2.41, 3.15, 3.78, 2.42], "assumed": True, "seed_sensitive": False,
  "notes": "No combination puts all six medians within 10%. The best, Hilbert-wavelet detection, range split, scalar strength with squared weights, 20 s lag, no bootstrap filter, left-right reading (b), gives 3.53, 4.35, 2.41, 3.15, 3.78 and 2.42 cm/s (given as measured), five within, Q1-Q2 out. 2 combinations put five within and 14 four. The primary combination gives 4.27, 4.39, 3.22, 3.29, 6.74 and 3.22 cm/s, three within. Among bootstrap combinations the best count is 3 to 5 over the five seeds.",
  "deviations": COMMON_DEV},
 {"claim": "fig4b-no-difference-within-orientation", "outcome": "reproduced", "notebook": NB, "output": "claim:fig4b-no-difference-within-orientation",
  "assumed": True, "seed_sensitive": False,
  "notes": "Judged on the primary combination with Tukey-Kramer on Kruskal-Wallis mean ranks at 0.01. Kruskal-Wallis over the six pairs gives H = 18.0, p = 0.0029. The within-orientation comparisons give z = 1.65 (Q1-Q2 against Q3-Q4), 0.68 (Q1-Q4 against Q2-Q3) and -0.49 (Q1-Q3 against Q2-Q4), against a critical 3.36; none is significant by Fisher's LSD either (critical 2.58). Over all 220 combinations Tukey-Kramer finds one within-orientation difference in 8 and none in 212; LSD finds one in 64. Under all five seeds the primary combination finds none.",
  "deviations": COMMON_DEV + ["As a claim of absence it is judged on one pipeline, the primary combination, which follows the cited methods; the other combinations are shown as variants."]},
 {"claim": "fig4b-crossed-differ", "outcome": "reproduced", "notebook": NB, "output": "claim:fig4b-crossed-differ",
  "assumed": True, "seed_sensitive": False,
  "notes": "All four comparisons (Q1-Q4 and Q3-Q4 against Q1-Q3 and Q2-Q4) are significant at 0.01 with the crossed pair faster in 56 of 220 combinations, 26 of them by Tukey-Kramer, 46 of the 56 under left-right reading (b). The first is the primary pipeline without the bootstrap filter under reading (b), where both post hoc tests find all four. Under the primary combination the crossed pairs are faster in all four comparisons (z = -2.03 to -2.94), none significant by Tukey-Kramer and one by LSD. Two or three are significant in 78 combinations and fewer in 86.",
  "deviations": COMMON_DEV + ["The outcome rests mostly on left-right reading (b), Q1 upper on the subject's left; the paper's Fig 3a, which fixes it, was not seen, and the dataset does not say which side is which."]},
 {"claim": "fig5-more-active-q3q4", "outcome": "reproduced", "notebook": NB, "output": "claim:fig5-more-active-q3q4",
  "assumed": True,
  "notes": "Summed over subjects, Q3-Q4 has more windows with over 20% of sensors active in both quadrants than every other pair under all 8 combinations of detection, split and left-right reading (primary pipeline 750 against 726 to 735; envelope detection with range split 138 against 86 to 106). By the median over subjects it is on top in 6 of 8. With the Hilbert-wavelet detection 4402 of 4770 pair windows are over 20%, so the margins are small. The '< 20%' class totals 356 windows under reading (a) and 43 under reading (b) in the primary pipeline.",
  "deviations": COMMON_DEV[:1] + [COMMON_DEV[1], COMMON_DEV[3]]},
 {"claim": "fig6a-more-delay-q3q4", "outcome": "reproduced", "notebook": NB, "output": "claim:fig6a-more-delay-q3q4",
  "assumed": True, "seed_sensitive": False,
  "notes": "Q3-Q4 has the most segments with delay by the total in 46 of 110 combinations and by the median in 30, all with the envelope detection and no bootstrap filter (for example 122 against 79 to 102). With the Hilbert-wavelet detection it is never on top; under the primary combination it has 181 against 132 to 196 (Q2-Q3 most). Under the other seeds 2 bootstrap combinations also match.",
  "deviations": COMMON_DEV + ["The outcome rests on detection reading (b), the envelope threshold; the cited detection of ref 26 marks 74% of sensor-windows contractile, so nearly every window is active in every pair."]},
 {"claim": "fig6b-delay-count-test", "outcome": "reproduced", "notebook": NB, "output": "claim:fig6b-delay-count-test",
  "assumed": True, "seed_sensitive": False,
  "notes": "Q3-Q4 has significantly more segments with delay than Q1-Q2, Q1-Q3, Q2-Q3 and Q2-Q4, and not than Q1-Q4, by Fisher's LSD in 2 of 110 combinations (envelope detection, median split, 3D CoG with squared weights, 20 s or 30 s lag, left-right reading b; Kruskal-Wallis p = 0.0125 and 0.0005). Tukey-Kramer never finds more than one of the four. At least two of the four are significant in 12 combinations. Under the primary combination Kruskal-Wallis gives p = 0.11 and no comparison is significant. No bootstrap combination matches under any seed.",
  "deviations": COMMON_DEV + ["Reproduced under 2 of 110 combinations, by the uncorrected post hoc reading (b) only."]},
 {"claim": "multidirectional-propagation", "outcome": "reproduced", "notebook": NB, "output": "claim:multidirectional-propagation",
  "assumed": True,
  "notes": "Every horizontal and vertical pair has segments with delay in all 110 combinations; the fewest in such a pair, summed over subjects, is 23. Under the primary combination the counts are 132 (Q1-Q2), 181 (Q3-Q4), 164 (Q1-Q4) and 196 (Q2-Q3).",
  "deviations": COMMON_DEV},
 {"claim": "high-speed-outliers", "outcome": "not_reproduced", "notebook": NB, "output": "claim:high-speed-outliers",
  "measured": [36, 39.26], "assumed": True, "seed_sensitive": False,
  "notes": "No combination meets every part. Under the primary combination 36 segments exceed 20 cm/s (reading a, given as measured) and 12 exceed 30 cm/s (reading b); the fastest is 39.26 cm/s (subject 218, Q2-Q4, delay 0.56 s, 22.1 cm), and they have delays just above 0.5 s and distances of 11.3 to 24.6 cm. Over combinations 5 to 164 segments exceed 20 cm/s and 0 to 49 exceed 30 cm/s. Three pipelines give exactly two over 30 cm/s with delays under 1 s; the closest (Hilbert-wavelet detection, range split, 3D CoG, 30 s lag, significant delays) has a top speed of 36.3 cm/s and distances of 21.6 and 23.0 cm, outside 18 to 22; the others top out at 34.9 and 31.1 cm/s. No bootstrap combination matches under any seed.",
  "deviations": COMMON_DEV},
]

findings = [
 {"kind": "other", "about": "data", "severity": "major", "notebook": NB, "output": "finding-artefact-channels",
  "statement": "Four of the 25 records hold channels with artefacts far larger than the uterine signal, and nothing marks them. Record 211_37w2d channel MLJ3 has an SD of 3473 pT (15,910 times the record's median channel SD, values to 56,304 pT) and MLP3 36 pT; 235_39w0d MRC2 has 9808 pT (14,994 times); 229_39w1d MLP3 46 times and 202_38w0d MLI5 and MLI6 11 to 15 times. The project page describes the records as filtered and cleaned of movement. Any analysis that weights sensors by amplitude, such as the paper's center of gravity, is dominated by such a channel unless it is removed."},
 {"kind": "metadata_insufficient", "severity": "minor", "notebook": NB, "output": "finding-orientation-undocumented",
  "statement": "The sensor positions (record sensorpositions, x, y, z in cm) carry no orientation; its only comment is 'SARA sensors', and neither the headers nor the project page say which axis points to the fundus or which side is the subject's right. The paper's quadrants (Q1 and Q2 upper, Q3-Q4 the lower pair, and which side is Q1) cannot be placed on the array from the dataset alone. The channel names (MR at negative x, ML at positive x) and the array's narrowing towards row A suggest an orientation but do not state it."},
 {"kind": "metadata_error", "severity": "minor", "notebook": NB, "output": "finding-array-figure-missing",
  "statement": "The project page says to 'Refer to SARAarray.eps or SARAarray.tif for diagrams of the apparatus'; neither file is in version 1.0.0, which holds figure1.png and figure2.png (2D and 3D views of the sensor positions) instead."},
 {"kind": "data_missing", "severity": "minor",
  "statement": "The dataset holds the processed signals but not the per-sensor contraction markers, the active windows or the delays the paper's counts and speeds rest on, so every result has to be rebuilt from a re-implementation of the detection and cross-correlation, whose details the paper gives only by citation."},
 {"kind": "methods_unavailable",
  "statement": "Questions for the paper's authors. (1) Contraction detection per sensor: was the threshold of Furdea et al. 2009 (T = 1.179 exp(-0.273 SNR), clusters above T times the SNR) applied to each sensor's windows as written? Applied so, it marks 74% of sensor-windows contractile in these records, and nearly every window is active in every quadrant; what preference did affinity propagation use? (2) Were the CoG time series centred before the cross-correlation of Furdea et al. 2011, and was the CoG the 3D position (ref 24, eq. 2) or a scalar signal strength? (3) What was the maximum lag? Ref 24 uses 15 s within the window, while the Results report delays up to 16 s. (4) Were only delays that passed the bootstrap test counted, and at what level? (5) Where were the quadrant boundaries drawn, and which side of the array is Q1 (Fig 3a)? (6) Were bad channels removed (for example MLJ3 in record 211, MRC2 in record 235)? (7) Was the grand average speed per subject (Fig 4a) the mean over all segments or of the pair means? The outcomes of fig4a-speed-range, fig6a-more-delay-q3q4, fig6b-delay-count-test and fig4b-crossed-differ depend on these choices; they match under some readings and not others."},
]

rec = {
 "schema_version": 3, "id": "escalona-vargas-2015-01",
 "datasets": [{"archive": "physionet", "id": "mmgdb", "version": "1.0.0", "doi": "10.13026/c2zw95", "relation": "primary"}],
 "paper": "doi:10.1371/journal.pone.0140894", "date": "2026-12-03", "entry": "escalona-vargas-2015",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
                "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
                "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/47011435748"}},
 "outcomes": outcomes, "findings": findings,
}
class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)
open("attempts/escalona-vargas-2015-01.yaml", "w").write(yaml.dump(rec, Dumper=D, sort_keys=False, width=100, allow_unicode=True))
PYEOF
python $TMPDIR/write_attempt.py && head -30 attempts/escalona-vargas-2015-01.yaml && python tools/entry.py check entries/escalona-vargas-2015 2>&1 | tail -10
```

```
schema_version: 3
id: escalona-vargas-2015-01
datasets:
  - archive: physionet
    id: mmgdb
    version: 1.0.0
    doi: 10.13026/c2zw95
    relation: primary
paper: doi:10.1371/journal.pone.0140894
date: '2026-12-03'
entry: escalona-vargas-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 11 more lines not kept]
```

**Agent**

The record validates. Now the handover (step 6). The entry has not changed since the run, so `all` should reuse the executed copy:

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/escalona-vargas-2015 2>&1 | tail -3; python tools/entry.py handover entries/escalona-vargas-2015 2>&1 | tail -5; ls executed/escalona-vargas-2015/handover/; git status --short; date -u
```

```
0 error(s)
pass  reproduce_escalona_vargas_2015.ipynb  (1981 s, reused)
reused the executed copies of 2026-12-03 03:25 UTC: nothing the run reads has changed since (hash 7bd2a6f9e1e5). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/escalona-vargas-2015/handover
escalona-vargas-2015.yaml
mmg.py
reproduce_escalona_vargas_2015.ipynb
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
?? attempts/escalona-vargas-2015-01.yaml
?? entries/escalona-vargas-2015/
?? scripts
[... 1 more lines not kept]
```

**Agent**

The handover is built. The git status shows untracked dotfiles in the repository root (.bashrc, .gitconfig, .idea, scripts and others) that I did not create. Checking what they are before reporting:

**Agent calls Bash**

```bash
cd  ls -la .bashrc .gitconfig .mcp.json .profile scripts .idea .vscode 2>&1 | head -20
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec  3 01:15 scripts
```

**Agent**

I've done steps 1 to 6 of the Author section. The entry passes `entry.py all` (one run of 33 min, 0 errors), the attempt record validates, and the verifier's package is in `executed/escalona-vargas-2015/handover/`. I didn't verify my own work and didn't commit.

## 1. Outcomes

| Claim | Outcome | How many readings match |
|---|---|---|
| cohort | reproduced | 15 delivering within 3 days under reading (b); reading (a) gives 16 |
| example-subject-202 | reproduced, assumed | 8 of 220; the primary reading matches only if the artefact channels are left out, and only under the claim's own seed |
| fig4a-speed-range | reproduced, assumed | 8 of 220, all with the envelope detector |
| fig4b-median-speeds | partially reproduced | at best 5 of 6 medians within tolerance; 3 under the primary reading |
| fig4b-no-difference-within-orientation | reproduced, assumed | judged on the primary reading; 212 of 220 readings find no difference |
| fig4b-crossed-differ | reproduced, assumed | 56 of 220, 46 of them under left-right reading (b) |
| fig5-more-active-q3q4 | reproduced | 8 of 8 |
| fig6a-more-delay-q3q4 | reproduced, assumed | 46 of 110, envelope detector only |
| fig6b-delay-count-test | reproduced, assumed | 2 of 110, uncorrected LSD only |
| multidirectional-propagation | reproduced | 110 of 110 |
| high-speed-outliers | not reproduced | 0 |

The claims file's criteria count a claim as reproduced when one combination of readings matches. With 48 pipelines times the bootstrap, left-right and distance readings, several "reproduced" outcomes rest on a few combinations; each claim's notes give the count. No outcome changed across the five bootstrap seeds.

## 2. Dataset, assumptions, questions

**Dataset (version 1.0.0, the only one).** The 25 records are exactly the 25 subjects of Table 1. Each record is as long as Table 1's "minutes analysed", with Table 1's days to delivery in the headers. The signals are already processed (32 Hz, filtered, movement cut out), which the spectrum and the project page confirm. No recording is deposited twice. Findings recorded:
- **Artefact channels (major).** Four records have unmarked artefact channels. The worst are 211 MLJ3 (15,900 times the record's median channel SD) and 235 MRC2 (15,000 times).
- **Orientation not documented (minor).** Nothing in the files says which way the sensor coordinates lie on the body.
- **Missing diagrams (minor).** The project page points to SARAarray.eps/.tif, which are not in the version.
- **No contraction markers (minor).** The dataset holds none, so detection had to be redone.

**Methods.** The paper gives detection, the CoG cross-correlation and the bootstrap only by citation. I read the cited papers (refs 26, 24, 27; PMC2965828, PMC3428146, PMC2597186) and took the details from them, citing each passage in `mmg.py`.

**Assumptions:**
- the CoGs are centred before the correlation;
- affinity propagation uses scikit-learn's default preference;
- channels whose SD exceeds 10 times the record's median channel SD are left out;
- +y is up and channels named MR are on the subject's right;
- the envelope detector's factor of 1.5 is my choice.

**Questions for the paper's authors** are in one `methods_unavailable` finding with 7 items: the per-sensor detection threshold, centring, maximum lag (Results report delays up to 16 s against ref 24's 15 s), bootstrap use, quadrant boundaries and side, bad channels, and the grand average.

**Questions to a reader:** none. One misreading is in the claims file's opening comment: it says ref 24 uses a scalar signal strength, but ref 24 uses the 3D CoG. Both readings were run, so it cannot change an outcome.

## 3. Protocol points

1. **Any-reading rule with many readings.** With this many readings, the "reproduced under any combination" rule makes reproduction easy, and nothing guards against it. I ran the full factorial, gave the primary reading and the count of matching combinations for every claim, and set `assumed: true`.
2. **Cited methods missing from the claims file's readings.** Ref 24 fixes the maximum lag at 15 s, outside the claims file's readings (20 s, 30 s). The protocol doesn't say whether a cited paper's value replaces or joins the reader's readings. I added 15 s as a third reading and recorded it as a deviation.
3. **Seeds for a shared pipeline.** One bootstrap feeds ten claims, but seeds are defined per claim. I used the first claim's seed for the whole pipeline and ran the four extra seeds over every bootstrap combination.
4. **Absence claim with upstream readings.** The rule that absence is judged on one test doesn't say which upstream pipeline reading to use. I judged it on the primary (cited-methods) reading and showed all the others.
5. **No full bootstrap factorial.** Running the bootstrap on all 48 pipelines would take about 45 minutes. I ran it on the primary pipeline and the six that differ from it in one detail, and said so in the notebook.
6. **Reading WFDB with a hash check.** The archive instructions say to use `wfdb` with `pn_dir`, but `wfdb` doesn't expose the bytes for the hash check, and reading twice doubles the time. I took the headers from `wfdb.rdheader`, decoded the .dat bytes read with fsspec, and showed on one record that the decoding equals `wfdb.rdrecord`.

## 4. Runtime and failures

- The run took about 2 h 5 min (01:33 to 03:28 UTC).
- The notebook takes 33 min, of which about 4 min is streaming and about 20 min the seed reruns; peak memory 2.1 GB.
- Nothing failed. The S3 address returns 404 for mmgdb; the files come from physionet.org directly.
- The repository root has untracked entries (.bashrc, .gitconfig, scripts and others). They are sandbox device mounts from before the run, not my files; I left them alone, but they may be swept into the workflow's commit.

## End of run

64 turns, 114 minutes, $6.18 at API prices, result: success.
