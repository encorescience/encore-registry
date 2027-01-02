# srirangarajan-2021 · author · run 53060979626

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries attempts claims tools docs docs/archives; cat docs/protocol.md
```

```
<persisted-output>
Output too large (91.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d06daac4-073b-4e1d-97c6-9f0c811e05ce/tool-results/bk9lkrkga.txt

Preview (first 2KB):
Fri Jan  1 00:32:06 UTC 2027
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/srirangarajan-2021.yaml; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (54.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d06daac4-073b-4e1d-97c6-9f0c811e05ce/tool-results/bf34exzsa.txt

Preview (first 2KB):
# Claims for Srirangarajan, Mortazavi, Bortolini, Moll & Knutson (2021), "Multi-band FMRI compromises
# detection of mesolimbic reward responses", NeuroImage, doi:10.1016/j.neuroimage.2021.118617, tested on
# OpenNeuro dataset ds003858.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC8626533, JATS XML flattened to text), with
# Methods, figure legends and Tables 1 to 3, and the supplement (NIHMS1756243-supplement-1.docx) with
# Tables S1 and S2 and the images of Figures S1 to S5. Not supplied: the images of Figures 1 to 5, so no
# value was read from them. The preregistration (AsPredicted 57984) was read by the checker from
# preregistration.pdf in the OSF project; where it and the Methods differ, the Methods are followed.
# Code read: OSF project pef8g, folder code, four R Markdown files. OSF has no commits; the files are
# dated 2021-05-04 (Figure3B_timecourse_plots.Rmd, Figure3B_timecourse_stats.Rmd, Figure5_mediation.Rmd)
# and 2021-10-10 (Figure3A_effectSize_VOIcomparison.Rmd). They plot and test summary tables. The code that
# preprocessed the images, extracted the VOIs, computed the effect sizes, made the whole-brain maps,
# filtered the data or ran the meta-analysis is not there. The project's data folder was not opened.
[... 9 more lines not kept]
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
 "file_path": "claims/srirangarajan-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Srirangarajan, Mortazavi, Bortolini, Moll & Knutson (2021), "Multi-band FMRI compromises
2	# detection of mesolimbic reward responses", NeuroImage, doi:10.1016/j.neuroimage.2021.118617, tested on
3	# OpenNeuro dataset ds003858.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC8626533, JATS XML flattened to text), with
8	# Methods, figure legends and Tables 1 to 3, and the supplement (NIHMS1756243-supplement-1.docx) with
9	# Tables S1 and S2 and the images of Figures S1 to S5. Not supplied: the images of Figures 1 to 5, so no
10	# value was read from them. The preregistration (AsPredicted 57984) was read by the checker from
11	# preregistration.pdf in the OSF project; where it and the Methods differ, the Methods are followed.
12	# Code read: OSF project pef8g, folder code, four R Markdown files. OSF has no commits; the files are
13	# dated 2021-05-04 (Figure3B_timecourse_plots.Rmd, Figure3B_timecourse_stats.Rmd, Figure5_mediation.Rmd)
14	# and 2021-10-10 (Figure3A_effectSize_VOIcomparison.Rmd). They plot and test summary tables. The code that
15	# preprocessed the images, extracted the VOIs, computed the effect sizes, made the whole-brain maps,
16	# filtered the data or ran the meta-analysis is not there. The project's data folder was not opened.
17	# Seen of the dataset: no data and no file listing. The registry's record of the match between paper and
18	# dataset (papers/match/openneuro-ds003858.yaml) was read.
19	#
20	# Data the paper used.
[... 803 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; nproc; free -g; df -h .; ls -la paper entries/fouke-2025 tools; ls entries | grep sriran; ls questions | head
```

```
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -150; cat docs/design.md | head -120; cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; cat papers/datasets/srirangarajan-2021.yaml papers/match/openneuro-ds003858.yaml; ls papers/author-notes 2>/dev/null | grep srir; which R Rscript 3dREMLfit; python --version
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
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml; python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:8]+n['cells'][-3:]: print('-----',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:2500])
E
```

```
<persisted-output>
Output too large (49.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d06daac4-073b-4e1d-97c6-9f0c811e05ce/tool-results/b5o68djat.txt

Preview (first 2KB):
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
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests
q='{ snapshot(datasetId: "ds003858", tag: "1.0.1") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } }'
d=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()['data']['snapshot']
print(d['description'])
for f in d['files']:
    if not f['directory']: print(f['filename'],f['size'],f['id'],len(f['urls']))
import json;json.dump(d,open('/tmp/claude/l.json','w'))
q='{ dataset(id:"ds003858"){ snapshots { tag created } } }'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).text)
E
mkdir -p /tmp/claude; python $TMPDIR/ls.py || (pip list | grep -i requests)
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d06daac4-073b-4e1d-97c6-9f0c811e05ce/tool-results/bpkxuaww9.txt",
 "allow_large": true
}
```

```
1	DOI: 10.1016/j.neuroimage.2021.118617
2	Version: as served by PubMed Central
3	Source: PubMed Central (PMC8626533, JATS)
4	Stored: 2026-12-28
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Multi-band FMRI compromises detection of mesolimbic reward responses
8	
9	Recent innovations in Functional Magnetic Resonance Imaging (FMRI) have sped data collection by enabling simultaneous scans of neural activity in multiple brain locations, but have these innovations come at a cost? In a meta-analysis and preregistered direct comparison of original data, we examined whether acquiring FMRI data with multi-band versus single-band scanning protocols might compromise detection of mesolimbic activity during reward processing. Meta-analytic results ( n = 44 studies; cumulative n = 5005 subjects) indicated that relative to single-band scans, multi-band scans showed significantly decreased effect sizes for reward anticipation in the Nucleus Accumbens (NAcc) by more than half. Direct within-subject comparison of single-band versus multi-band scanning data (multi-band factors = 4 and 8; n = 12 subjects) acquired during repeated administration of the Monetary Incentive Delay task indicated that reductions in temporal signal-to-noise ratio could account for compromised detection of task-related responses in mesolimbic regions (i.e., the NAcc). Together, these findings imply that researchers should opt for single-band over multi-band scanning protocols when probing mesolimbic responses with FMRI. The findings also have implications for inferring mesolimbic activity during related tasks and rest, for summarizing historical results, and for using neuroimaging data to track individual differences in reward-related brain activity.
10	
11	## Introduction
12	
13	During the first two decades of the twenty-first century, Functional Magnetic Resonance Imaging (FMRI) revolutionized cognitive neuroscience ( Poldrack, 2012 ). For the fir
[... 1802 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p /tmp/claude/w; cd /tmp/claude/w; uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python requests nibabel numpy scipy pandas statsmodels matplotlib fsspec aiohttp nbformat pyyaml && v/bin/python $TMPDIR/ls.py
```

**Agent calls Bash**

```bash
cd  sed -n 1,400p tools/entry.py
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'])
for c in n['cells'][:7]+n['cells'][-2:]: print('-----',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:1800])
E
sed -n 60,140p attempts/fouke-2025-01.yaml; grep -n -A40 "^findings" attempts/fouke-2025-01.yaml | head -80; ls schemas
```

```
{'Name': 'Monetary Incentive Delay task', 'ReferencesAndLinks': ['Srirangarajan, T., Mortazavi, L., Bortolini, T., Moll, J., & Knutson, B. (2021). Multi‐band FMRI compromises detection of mesolimbic reward responses. NeuroImage, 244, 118617. https://doi.org/10.1016/j.neuroimage.2021.118617'], 'HowToAcknowledge': '', 'DatasetDOI': '10.18112/openneuro.ds003858.v1.0.1'}
CHANGES 70 29f6bcebb9ffa42794fe6f039d547f2e44a12c27 1
README 451 561dcff0a0374c41d4a5f176531097412db439de 1
dataset_description.json 859 e18f7da53bfa67a25fcf9e561d0bea8d55a37543 1
.gitattributes 284 f4b5faabcd70025b58df65a8077562d51ee70247 1
participants.tsv 238 34b114149d3ca4acca2c172b43bde5570946ad0d 1
task-MID_events.json 3530 89afe7c3c7be7abb609ecd3a67e62ebf533ed5cf 1
task-MID_run-1_bold.json 1936 9988680c4d2c54070deabd3e672a8b4fbb4641e3 1
task-MID_run-4_bold.json 1834 5e237cec9d8cefd7ddf14047cd26200b52a5ff9d 1
task-MID_run-8_bold.json 1974 de7e1c80905d71c4968d7c80e16a0a3aebfe5069 1
sub-12/func/sub-12_task-MID_run-1_bold.nii.gz 88868928 MD5E-s88868928--f1e58f8c6aec620904f44a9a5bb345fe.nii.gz 1
sub-12/func/sub-12_task-MID_run-1_events.tsv 2939 760206847f25bf1221934b644c06ea59f26eb0e5 1
sub-12/func/sub-12_task-MID_run-4_bold.nii.gz 244808537 MD5E-s244808537--46d26cc09c18e966d9b982faf0a6a88d.nii.gz 1
sub-12/func/sub-12_task-MID_run-4_events.tsv 2919 15707c26a0e464c03971c69c6ec03910a9e0b165 1
sub-12/func/sub-12_task-MID_run-8_bold.nii.gz 319807344 MD5E-s319807344--c15095c984996d38ce7e8a49dce308fe.nii.gz 1
sub-12/func/sub-12_task-MID_run-8_events.tsv 2892 23b2ab0de97d149fccf8be0613cbef0231d8b95a 1
sub-12/anat/sub-12_T1w.nii.gz 12638191 MD5E-s12638191--9c24bf5b3a7b9f2a1980c7ec43db378f.nii.gz 1
sub-11/func/sub-11_task-MID_run-1_bold.nii.gz 95400331 MD5E-s95400331--81bd5e6d86ec9f346e57b45c43ae589a.nii.gz 1
sub-11/func/sub-11_task-MID_run-1_events.tsv 2924 bbd57e2e63d9e98a1d16a40dbbbc8b535bf06d04 1
sub-11/func/sub-11_task-MID_run-4_bold.nii.gz 266943025 MD5E-s266943025--b17847e71873dbb000db9e76f0cd9c2c.nii.g
[... 76 more lines not kept]
```

```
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
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 380 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
----- markdown 55a2264c {}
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

[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/look.py <<'E'
import json,requests,io,pandas as pd,time
d=json.load(open('/tmp/claude/l.json'));F={f['filename']:f for f in d['files'] if not f['directory']}
g=lambda n:requests.get(F[n]['urls'][0]).text
for n in ['CHANGES','README','dataset_description.json','participants.tsv','task-MID_events.json','task-MID_run-1_bold.json','task-MID_run-4_bold.json','task-MID_run-8_bold.json']: print('=====',n);print(g(n))
for n in F:
    if n.endswith('events.tsv'):
        t=pd.read_csv(io.StringIO(g(n)),sep='\t')
        if 'sub-01' in n: print(n);print(t.head(12).to_string())
        print(n,t.shape,list(t.columns)[:20], t.iloc[-1].tolist())
t0=time.time()
u=F['sub-01/func/sub-01_task-MID_run-1_bold.nii.gz']['urls'][0];print(u)
b=requests.get(u).content;print(len(b),time.time()-t0)
E
date -u; /tmp/claude/w/v/bin/python -I /tmp/claude/w/look.py
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; for u in https://templateflow.s3.amazonaws.com/ https://osf.io/jkzwp/ https://api.osf.io/v2/nodes/pef8g/ https://api.figshare.com/v2/articles/3501911 https://afni.nimh.nih.gov/pub/dist/atlases/ https://github.com/brainspaces https://atlas.brainnetome.org/download.html https://raw.githubusercontent.com/afni/afni/master/README.md https://www.talairach.org/talairach.nii https://cran.r-project.org/ https://conda.anaconda.org/conda-forge/linux-64/repodata.json.zst https://neurovault.org/api/collections/ ; do echo "$u $(curl -sL -m 20 -o /dev/null -w '%{http_code}' -r 0-1000 "$u")"; done; ls /usr/share/ | grep -i -E "fsl|afni"; python - <<'E'
import zipfile
z=zipfile.ZipFile('paper/10.1016-j.neuroimage.2021.118617.supp-NIHMS1756243-supplement-1.docx')
for i in z.infolist(): print(i.filename,i.file_size)
E
```

```
Fri Jan  1 00:32:38 UTC 2027
===== CHANGES
1.0.1 2021-10-26
  - added readme
1.0.0 2021-10-26
  - initial upload

===== README
The goal of this experiment was to test the effects of simultaneous multi-slice imaging (or multi-band acquisition) on detectability of fMRI signal in the mesolimbic reward circuitry. In this dataset, participants performed three runs of the Monetary Incentive Delay Task within the same session each acquired with either single-slice, multi-band factor of 4, or multi-band factor of 8. The order of the runs were counterbalanced across participants. 
===== dataset_description.json
{
    "Name": "Monetary Incentive Delay task",
    "License": "CC0",
    "Authors": [
        "Leili Mortazavi",
        "Tara Srirangarajan",
        "Tiago Bortolini",
        "Jorge Moll",
        "Brian Knutson"
    ],
[... 441 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

The files stream quickly (about 55 MB/s), and the events tables look complete. Next I'm locating the pinned atlases, the OSF tables for the meta-analysis claims, and the R Markdown code.

**Agent calls Bash**

```bash
date -u; cat > /tmp/claude/w/osf.py <<'E'
import requests
def walk(u,p=''):
    while u:
        j=requests.get(u).json()
        for x in j['data']:
            a=x['attributes']
            if a['kind']=='folder': walk(x['relationships']['files']['links']['related']['href'],p+a['name']+'/')
            else: print(p+a['name'],a['size'],a['date_modified'][:10],'v',a.get('current_version'),x['links'].get('download'),a['extra']['hashes'].get('sha256','')[:10])
        u=j['links'].get('next')
import sys
walk(f'https://api.osf.io/v2/nodes/{sys.argv[1]}/files/osfstorage/')
E
P=/tmp/claude/w/v/bin/python; cd /tmp/claude/w
($P -I osf.py pef8g > o1.txt 2>&1 &  $P -I osf.py jkzwp > o2.txt 2>&1 & 
curl -s https://afni.nimh.nih.gov/pub/dist/atlases/ | sed 's/<[^>]*>/ /g' > a1.txt &
curl -s "https://api.figshare.com/v2/articles/3501911" > f1.txt &
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin2009aAsym&max-keys=100" | grep -o '<Key>[^<]*' > t1.txt &
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin2009cAsym&max-keys=1000" | grep -o '<Key>[^<]*' | grep -v -E "Schaefer|DiFuMo" > t2.txt &
curl -sI http://www.bic.mni.mcgill.ca/~vfonov/icbm/2009/mni_icbm152_nlin_asym_09a_nifti.zip > b1.txt & wait)
cat o1.txt; head -60 o2.txt; cat a1.txt | head -60; cut -c1-1500 f1.txt; cat t1.txt t2.txt | head -120; cat b1.txt
pip download antspyx --no-deps --python-version 3.13 --only-binary=:all: -d /tmp/claude/w/x 2>&1 | tail -2; df -h /tmp | tail -1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude/w; mkdir -p dl; sed -n 60,200p o2.txt | grep -i -E "2009c|label|prob" ; for p in zfeuy:plots.Rmd p4c95:med.Rmd ayzn6:stats.Rmd p2n4t:f3a.Rmd m5whe:meta.csv bdmgk:tcsum.csv n9d8s:snr.csv rxqmy:es.csv 4xy6n:raw.txt cpgb9:prereg.pdf; do curl -sL https://osf.io/download/${p%%:*}/ -o dl/${p##*:} & done; curl -s https://afni.nimh.nih.gov/pub/dist/atlases/brainnetome/ | sed 's/<[^>]*>/ /g' | grep file; curl -s https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist_2024_0503/ | sed 's/<[^>]*>/ /g' | grep file;curl -s https://afni.nimh.nih.gov/pub/dist/atlases/Pauli_subcortical/ | sed 's/<[^>]*>/ /g' | grep file; wait; cat dl/f3a.Rmd dl/med.Rmd dl/stats.Rmd; head -4 dl/*.csv; cat dl/raw.txt
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat dl/plots.Rmd | head -120; python3 - <<'E'
import csv
for f in ['meta','es']:
    for r in csv.reader(open(f'/tmp/claude/w/dl/{f}.csv')): print(r)
E
```

Result: the fetched text is not kept.

````
---
title: "Direct comparison of MB1, MB4, & MB8: Timecourse plots"
author: "Leili Mortazavi"
date: "3/5/2021"
output: html_document
---

This script plots VOI timecourse activity.

```{r packages}
library(readr)
library(tidyverse)
```


```{r included subjects}
SUBJECTS = c("cc210223",
             "db210304", "js210308", 
             "mj210309", "jr210310", "hj210311", "dp210312", "sp210311",
             "sw210315", "mz210315", "ms210317",
[... 165 more lines not kept]
````

**Agent calls Bash**

```bash
date -u; cd /tmp/claude/w; (uv pip install -q --python v/bin/python antspyx scikit-learn 2>&1 | tail -2; v/bin/python -c "import ants;print(ants.__version__)") &
T=https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009aAsym
for f in res-1_T1w res-1_desc-brain_mask res-1_label-CSF_probseg res-1_label-WM_probseg; do curl -sL $T/tpl-MNI152NLin2009aAsym_$f.nii.gz -o dl/$f.nii.gz & done
curl -sI $T/tpl-MNI152NLin2009aAsym_res-1_T1w.nii.gz | grep -i version
curl -sL https://osf.io/download/w8zq2/ -o dl/cit.nii.gz & curl -sL https://osf.io/download/6qrcb/ -o dl/citlab.txt &
curl -sL https://ndownloader.figshare.com/files/5594363 -o dl/hcp.nii.gz & curl -sL https://ndownloader.figshare.com/files/5534027 -o dl/hcp.txt &
curl -sL https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist_2024_0503/BN_Atlas_246_1mm.nii.gz -o dl/bn.nii.gz &
curl -sL https://www.talairach.org/talairach.nii -o dl/tal.nii &
curl -s https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist_2024_0503/ | sed 's/<[^>]*>/ /g' | grep -i "TT" &
wait
python3 - <<'E'
import json,csv
def rd(f): return list(csv.DictReader(open('/tmp/claude/w/dl/'+f)))
s=rd('tcsum.csv'); print({r['voi'] for r in s},{r['voi'] for r in rd('snr.csv')},sorted({r['subject'] for r in s}))
o={}
for r in s: o.setdefault(r['subject'],{})[r['order']]=r['mb']
print({k:''.join(v[i] for i in sorted(v)) for k,v in o.items()})
for r in s:
    if r['voi']=='nacc' : print(r['subject'],r['mb'],r['gainant_mean'][:7],r['nongainant_mean'][:7],r['gvnant_d'][:6])
E
cat dl/citlab.txt; head -5 dl/hcp.txt
v/bin/python - <<'E'
import nibabel as nib,numpy as np
for f in ['res-1_T1w','res-1_desc-brain_mask','cit','hcp','bn']:
    i=nib.load(f'/tmp/claude/w/dl/{f}.nii.gz');print(f,i.shape,i.affine[:3].tolist(),i.get_data_dtype())
i=nib.load('/tmp/claude/w/dl/tal.nii');print(i.shape,i.affine.tolist(),[e.get_code() for e in i.header.extensions]);e=i.header.extensions[0].get_content();print(len(e),e[:300])
i=nib.load('/tmp/claude/w/dl/cit.nii.gz');d=i.get_fdata();
for k in range(d.shape[3]):print(k,d[...,k].max(),(d[...,k]>.5).sum(),nib.affines.apply_affine(i.affine,np.argwhere(d[...,k]>.3)).__abs__().mean(0) if (d[...,k]>.3).any() else '')
E
df -h /tmp|tail -1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/srirangarajan-2021; cat > entries/srirangarajan-2021/midprep.py <<'E'
"""Loading and preprocessing of OpenNeuro ds003858, snapshot 1.0.1 (Srirangarajan et al. 2021): three runs of
the Monetary Incentive Delay task per subject, at multi-band factors 1, 4 and 8.

Everything is streamed into memory from the addresses OpenNeuro gives for the snapshot; nothing is written to disk.

Where each parameter comes from. "M1" to "M9" and "O1" to "O10" are the shared methods and the open details listed
at the head of claims/srirangarajan-2021.yaml, which cites the paper.

- Steps and their order, 12 s dropped, 4 mm smoothing, percent signal change, high-pass at 1/90 Hz (0.011 Hz),
  concatenated affine transformations to MNI: M1 (Methods, "Data preprocessing").
- VOIs: M2 (Methods, "Data analysis"). The atlases are named there; where each is read from is in `ATLAS`.
- GLM: M8. Serial correlation is ARMA(1,1) by REML per voxel, the method of the 3dREMLfit program the paper names;
  the grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, non-negative lag-one correlation) is that program's default.
- The paper used AFNI, which cannot be installed from a Python lock file. Each AFNI step is replaced by the
  equivalent written here (standard choices, O10): Fourier slice-timing shift to the start of the volume; rigid-body
  registration by weighted least squares to the middle volume (the method of 3dvolreg) with cubic resampling;
  Gaussian smoothing; affine registration by mutual information (ANTs) in place of align_epi_anat and 3dAllineate.
- CSF and white matter signals: the paper does not say which VOIs; the template's own tissue maps above 0.95,
  eroded once, are used (a standard choice).
- Haemodynamic response: t^8.6 exp(-t/0.547), the single gamma function of Cohen (1997), which the Methods cite.
"""

from __future__ import annotations

import gzip
import io
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import fft as sfft
from scipy import ndimage, sparse, stats

DATASET, VERSION = "ds003858", "1.0.1"
MBS = (1, 4, 8)
TR = {1: 2.0, 4: 0.5, 8: 0.5}
DROP_S = 12.0                 # M1
FWHM = 4.0                    # M1, mm
HIGHPASS = 1 / 90             # M1, Hz
VOX = 3.4                     # acquisition voxel, mm; group grid (O10)
VOIS = ("nacc", "mpfc", "ains", "v1", "m1")

TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009aAsym/tpl-MNI152NLin2009aAsym_res-1_"
ATLAS = {
    "t1": TF + "T1w.nii.gz", "brain": TF + "desc-brain_mask.nii.gz",
    "csf": TF + "label-CSF_probseg.nii.gz", "wm": TF + "label-WM_probseg.nii.gz",
    "cit168": "https://osf.io/download/w8zq2/?version=1",      # osf.io/jkzwp, v1.1.0, MNI 2009c asymmetric
    "hcp": "https://ndownloader.figshare.com/files/5594363",   # doi:10.6084/m9.figshare.3501911, on MNI 2009a
    "bn": "https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist_2024_0503/BN_Atlas_246_1mm.nii.gz",
    "tal": "https://www.talairach.org/talairach.nii",
}


def get(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def nifti(content):
    if content[:2] == b"\x1f\x8b":
        content = gzip.decompress(content)
    return nib.Nifti1Image.from_bytes(content)


# --- the snapshot ---------------------------------------------------------------------------------

def snapshot(version=VERSION):
    """Every file of the snapshot: name -> size, id (checksum) and its address pinned to the snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, version))
    for k in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(5)
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def table(files, name):
    return pd.read_csv(io.BytesIO(get(files[name]["urls"][0])), sep="\t")


def bold_name(sub, mb):
    return f"{sub}/func/{sub}_task-MID_run-{mb}_bold.nii.gz"


def events(files, sub, mb):
    """The events table of a run, with the condition names made uniform (sub-10 run-1 has one '$5' for '+$5')."""
    e = table(files, bold_name(sub, mb).replace("_bold.nii.gz", "_events.tsv"))
    e["label"] = e.trial_type
    e["trial_type"] = e.trial_type.where(e.trial_type.str[0].isin(["+", "-"]), "+" + e.trial_type)
    return e


def stream_bold(url):
    """A run as float32 (time, z, y, x), decompressed volume by volume as it downloads; and its header."""
    for k in range(4):
        try:
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                z, buf, hdr, out, t = zlib.decompressobj(31), bytearray(), None, None, 0
                for chunk in r.iter_content(2 ** 22):
                    buf += z.decompress(chunk)
                    if hdr is None:
                        if len(buf) < 352:
                            continue
                        hdr = nib.Nifti1Header(bytes(buf[:348]))
                        off = int(hdr["vox_offset"])
                        shape, dt = hdr.get_data_shape(), hdr.get_data_dtype()
                        nb = int(np.prod(shape[:3])) * dt.itemsize
                        out = np.empty((shape[3], shape[2], shape[1], shape[0]), np.float32)
                        del buf[:off]
                    n = len(buf) // nb
                    if n:
                        out[t:t + n] = np.frombuffer(bytes(buf[:n * nb]), dt).reshape(n, *out.shape[1:])
                        t += n
                        del buf[:n * nb]
            if t == shape[3]:
                slope = float(hdr["scl_slope"])
                if np.isfinite(slope) and slope not in (0.0, 1.0):
                    out *= slope
                return out, hdr
        except requests.RequestException:
            pass
        time.sleep(5)
    raise OSError("could not read " + url)


# --- template, atlases and VOIs --------------------------------------------------------------------

def mni_grid():
    """The 3.4 mm grid in MNI space that group maps and VOIs are on."""
    shape = (48, 58, 50)
    aff = np.diag([VOX, VOX, VOX, 1.0])
    aff[:3, 3] = [-79.9, -115.0, -67.0]
    return shape, aff


def _average_on_grid(vol, aff):
    """Mean of a 1 mm map within each 3.4 mm voxel (box average, then sampled at the voxel centre)."""
    shape, g = mni_grid()
    sm = ndimage.uniform_filter(np.asarray(vol, np.float32), size=3)
    ijk = np.stack(np.meshgrid(*[np.arange(s) for s in shape], indexing="ij"), -1).reshape(-1, 3)
    pts = nib.affines.apply_affine(np.linalg.inv(aff) @ g, ijk)
    return ndimage.map_coordinates(sm, pts.T, order=1, mode="constant").reshape(shape)


def tal_from_mni(p):
    """Brett's piecewise transform from MNI to Talairach coordinates, as in AFNI's conversion of TT_Daemon."""
    x, y, z = p.T
    up = z >= 0
    return np.stack([0.99 * x,
                     np.where(up, 0.9688 * y + 0.0460 * z, 0.9688 * y + 0.0420 * z),
                     np.where(up, -0.0485 * y + 0.9189 * z, -0.0485 * y + 0.8390 * z)], 1)


def atlases():
    """Template images and the VOIs of M2 on the 3.4 mm grid. NAcc has both readings of O9."""
    with ThreadPoolExecutor(8) as ex:
        im = {k: nifti(c) for k, c in zip(ATLAS, ex.map(get, ATLAS.values()))}
    shape, g = mni_grid()
    ijk = np.stack(np.meshgrid(*[np.arange(s) for s in shape], indexing="ij"), -1).reshape(-1, 3)
    mm = nib.affines.apply_affine(g, ijk)
    v = {}
    cit = im["cit168"].get_fdata(dtype=np.float32)            # volume 2 is NAC (labels.txt of the atlas)
    likely = (cit.argmax(3) == 2) & (cit[..., 2] > 1 - cit.sum(3)) & (cit[..., 2] > 0)
    v["nacc"] = _average_on_grid(likely, im["cit168"].affine) >= 0.5
    v["nacc_p50"] = _average_on_grid(cit[..., 2] > 0.5, im["cit168"].affine) >= 0.5
    bn = np.asarray(im["bn"].dataobj)
    v["ains"] = _average_on_grid(np.isin(bn, (167, 168)), im["bn"].affine) >= 0.5
    hcp = np.rint(im["hcp"].get_fdata())                      # V1 is label 1, +100 or +180 for the right side
    v["v1"] = _average_on_grid(np.isin(hcp, (1, 101, 181, 201)), im["hcp"].affine) >= 0.5
    d = np.minimum(*[np.linalg.norm(mm - c, axis=1) for c in ((5, 50, -1), (-5, 50, -1))])
    v["mpfc"] = (d <= 4.0).reshape(shape)
    names = im["tal"].header.extensions[0].get_content().decode("latin1").split("\n")
    left_pcg = [i for i, n in enumerate(names) if n.startswith("Left Cerebrum") and ".Precentral Gyrus.Gray Matter" in n]
    tal = np.isin(np.asarray(im["tal"].dataobj).squeeze(), left_pcg)
    # gyral label at 1 mm in MNI space, then the same box average as the others
    one = im["t1"]
    i1 = np.stack(np.meshgrid(*[np.arange(s) for s in one.shape], indexing="ij"), -1).reshape(-1, 3)
    p = nib.affines.apply_affine(np.linalg.inv(im["tal"].affine),
                                 tal_from_mni(nib.affines.apply_affine(one.affine, i1)))
    m1 = ndimage.map_coordinates(tal.astype(np.float32), p.T, order=1).reshape(one.shape)
    v["m1"] = _average_on_grid(m1, one.affine) >= 0.5
    brain = im["brain"].get_fdata(dtype=np.float32) > 0
    b = _average_on_grid(brain, im["brain"].affine) >= 0.5
    tissue = {k: ndimage.binary_erosion(im[k].get_fdata(dtype=np.float32) > 0.95) for k in ("csf", "wm")}
    t1 = im["t1"].get_fdata(dtype=np.float32)
    return {"voi": {k: m & b for k, m in v.items()}, "brain": b, "tissue": tissue, "t1": t1,
            "t1_affine": one.affine, "brain1": brain, "t1_grid": _average_on_grid(t1, one.affine)}


# --- registration ----------------------------------------------------------------------------------

def _ants(vol, aff):
    """An ANTs image from an array and a RAS affine (ANTs works in LPS)."""
    import ants
    lps = np.diag([-1.0, -1.0, 1.0, 1.0]) @ aff
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(vol, np.float32), origin=tuple(lps[:3, 3]), spacing=tuple(sp),
                           direction=lps[:3, :3] / sp)


def _matrix(files):
    """The 4x4 RAS matrix, fixed point -> moving point, of ANTs affine transform files."""
    import ants
    t = [ants.read_transform(f) for f in files]
    p = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float)
    q = []
    for x in p:
        for tx in reversed(t):
            x = np.array(tx.apply_to_point(tuple(x)))
        q.append(x)
    q = np.array(q)
    m = np.eye(4)
    m[:3, 3] = q[0]
    m[:3, :3] = (q[1:] - q[0]).T
    f = np.diag([-1.0, -1.0, 1.0, 1.0])
    return f @ m @ f


def register(fixed, fixed_aff, moving, moving_aff, kind, mask=None):
    import ants
    f, m = _ants(fixed, fixed_aff), _ants(moving, moving_aff)
    r = ants.registration(f, m, type_of_transform=kind, random_seed=1, aff_metric="mattes",
                          **({"mask": _ants(mask, fixed_aff)} if mask is not None else {}))
    return _matrix(r["fwdtransforms"])


def align_t1(files, sub, at):
    """A subject's T1 image, its brain mask, and the matrix from MNI to T1 coordinates."""
    im = nib.as_closest_canonical(nifti(get(files[f"{sub}/anat/{sub}_T1w.nii.gz"]["urls"][0])))
    t1 = np.squeeze(im.get_fdata(dtype=np.float32))
    first = register(at["t1"], at["t1_affine"], t1, im.affine, "Affine")
    wide = ndimage.binary_dilation(at["brain1"], iterations=5)
    masked = np.where(resample(wide.astype(np.float32), at["t1_affine"], t1.shape, im.affine, np.linalg.inv(first)) > 0.5, t1, 0)
    to = register(np.where(wide, at["t1"], 0), at["t1_affine"], masked, im.affine, "Affine")
    brain = resample(at["brain1"].astype(np.float32), at["t1_affine"], t1.shape, im.affine, np.linalg.inv(to)) > 0.5
    return {"t1": t1, "affine": im.affine, "brain": brain, "mni2t1": to}


def resample(src, src_aff, shape, aff, m=np.eye(4), order=1):
    """src on the grid (shape, aff), where m takes a point of that grid to a point of src (mm)."""
    M = np.linalg.inv(src_aff) @ m @ aff
    return ndimage.affine_transform(src, M[:3, :3], M[:3, 3], output_shape=shape, order=order)


def warp_matrix(points, aff, shape_xyz):
    """Trilinear interpolation weights, sparse: rows are points (mm), columns voxels (z, y, x order) of a run."""
    p = nib.affines.apply_affine(np.linalg.inv(aff), points)
    f = np.floor(p).astype(int)
    w = p - f
    nx, ny, nz = shape_xyz
    rows, cols, vals = [], [], []
    for c in np.ndindex(2, 2, 2):
        q = f + c
        ww = np.prod(np.where(np.array(c), w, 1 - w), 1)
        ok = ((q >= 0) & (q < [nx, ny, nz])).all(1) & (ww > 0)
        rows.append(np.nonzero(ok)[0])
        cols.append(((q[:, 2] * ny + q[:, 1]) * nx + q[:, 0])[ok])
        vals.append(ww[ok])
    return sparse.csr_matrix((np.concatenate(vals).astype(np.float32), (np.concatenate(rows), np.concatenate(cols))),
                             shape=(len(points), nx * ny * nz))


# --- preprocessing of a run -------------------------------------------------------------------------

def slice_time(d, offsets, tr):
    """Shift every slice to the start of its volume by Fourier interpolation, in place; a linear trend is set aside."""
    n = len(d)
    t = np.linspace(-1, 1, n, dtype=np.float32)
    nfft = sfft.next_fast_len(n + 32, real=True)
    freq = np.arange(nfft // 2 + 1) / nfft
    for z, off in enumerate(offsets):
        if off == 0:
            continue
        y = d[:, z].reshape(n, -1)
        m = y.mean(0)
        s = (t @ y) / (t @ t)
        y = y - m - np.outer(t, s)
        ph = np.exp(-2j * np.pi * freq * off / tr).astype(np.complex64)
        y = sfft.irfft(sfft.rfft(y, nfft, axis=0) * ph[:, None], nfft, axis=0)[:n]
        d[:, z] = (y + m + np.outer(t, s)).reshape(d[:, z].shape)


def _rigid(p):
    a, b, c = p[:3]
    Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return Rz @ Ry @ Rx, np.asarray(p[3:])


class Motion:
    """Rigid-body registration of volumes (z, y, x) to a base by iterated weighted least squares on the base's
    derivatives, on images smoothed by one voxel, in mm about the volume's centre."""

    def __init__(self, base, mask):
        self.c = (np.array(base.shape) - 1) / 2
        b = ndimage.gaussian_filter(base, 1.0)
        idx = np.argwhere(mask)
        g = [np.gradient(b, axis=k)[mask] / VOX for k in range(3)]
        x = ((idx - self.c) * VOX).T.astype(np.float32)
        J = np.stack([g[2] * x[1] - g[1] * x[2], g[0] * x[2] - g[2] * x[0], g[1] * x[0] - g[0] * x[1],
                      *g, b[mask]], 1).astype(np.float32)
        w = b[mask] / b[mask].max()
        self.x, self.base = x, b[mask]
        self.P = (np.linalg.inv((J * w[:, None]).T @ J) @ (J * w[:, None]).T).astype(np.float32)

    def fit(self, vol, p0, iters=8):
        v = ndimage.gaussian_filter(vol, 1.0)
        R, t = _rigid(p0)
        for _ in range(iters):
            q = ((R.astype(np.float32) @ self.x).T + t.astype(np.float32)).T / VOX + self.c[:, None].astype(np.float32)
            r = ndimage.map_coordinates(v, q, order=1, mode="nearest") - self.base
            d = self.P @ r
            dR, dt = _rigid(d[:6])
            # inverse compositional step: T <- T o D^-1
            R = R @ dR.T
            t = t - R @ dt
            if np.abs(d[:3]).max() * 60 < 2e-3 and np.abs(d[3:6]).max() < 2e-3:
                break
        b = np.arcsin(-R[2, 0])
        return np.array([np.arctan2(R[2, 1], R[2, 2]), b, np.arctan2(R[1, 0], R[0, 0]), *t])


def highpass_basis(n, tr, lo=HIGHPASS, hi=None):
    """Which Fourier bins a brick-wall filter keeps (the zero bin is removed with the mean)."""
    f = np.arange(n // 2 + 1) / (n * tr)
    keep = f >= lo
    if hi is not None:
        keep &= f <= hi
    return keep


def bandpass(y, tr, lo=HIGHPASS, hi=None):
    """Brick-wall filter along the first axis after removing a linear trend (M1)."""
    n = len(y)
    t = np.linspace(-1, 1, n, dtype=y.dtype)
    y = y - y.mean(0)
    y = y - np.multiply.outer(t, (t @ y) / (t @ t))
    return sfft.irfft(sfft.rfft(y, axis=0) * highpass_basis(n, tr, lo, hi).reshape((-1,) + (1,) * (y.ndim - 1)), n, axis=0)


def regressors(ev, n, tr):
    """The four contrast and two unit regressors of M8, in seconds from the first kept volume, sampled at each volume."""
    dt = 0.1
    m = int(round((n * tr + 30) / dt))
    onset = ev.onset.to_numpy() - DROP_S
    tt = np.arange(0, 20, dt)
    h = tt ** 8.6 * np.exp(-tt / 0.547)
    h /= h.sum()
    def box(w, start, dur):
        x = np.zeros(m)
        for o, k in zip(onset, w):
            if k:
                x[int(round((o + start) / dt)):int(round((o + start + dur) / dt))] += k
        return np.convolve(x, h)[:m][np.round(np.arange(n) * tr / dt).astype(int)]
    ty = ev.trial_type
    c = lambda a, b: (ty == a).to_numpy(float) - (ty == b).to_numpy(float)
    one = np.ones(len(ev))
    return np.column_stack([box(c("+$5", "+$0"), 0, 4), box(c("+$5", "+$0"), 6, 2), box(c("-$5", "-$0"), 0, 4),
                            box(c("-$0", "-$5"), 6, 2), box(one, 0, 4), box(one, 6, 2)])


def _whiten(Y, a, b):
    """Exact innovations of an ARMA(1,1) process, each scaled to unit variance, and the log determinant."""
    out = np.empty_like(Y)
    r = (1 + 2 * a * b + b * b) / (1 - a * a)
    out[0] = Y[0] / np.sqrt(r)
    logdet, e = np.log(r), Y[0].copy()
    for t in range(1, len(Y)):
        th = b / r
        r = 1 + b * b - b * b / r
        e *= -th
        e += Y[t]
        e -= a * Y[t - 1]
        np.multiply(e, 1 / np.sqrt(r), out=out[t])
        logdet += np.log(r)
    return out, logdet


def _gls(Y, X, a, b):
    Yw, ld = _whiten(Y, a, b)
    Xw, _ = _whiten(X.astype(np.float64), a, b)
    A = np.linalg.inv(Xw.T @ Xw)
    XY = Xw.T.astype(np.float32) @ Yw
    beta = A @ XY
    rss = np.maximum(np.einsum("ij,ij->j", Yw, Yw, dtype=np.float64) - (XY * beta).sum(0), 1e-12)
    n, p = X.shape
    reml = -0.5 * (ld - np.linalg.slogdet(A)[1] + (n - p) * np.log(rss))
    return reml, beta, rss / (n - p), A


def _valid(a, b):
    return (b + a) * (1 + a * b) >= -1e-9


def remlfit(Y, X):
    """ARMA(1,1) GLS per voxel with (a, b) by REML over the 3dREMLfit grid, searched at step 0.2 and then 0.1."""
    V = Y.shape[1]
    best = np.full(V, -np.inf)
    ab = np.zeros((V, 2), int)               # in tenths
    beta, se = np.zeros(V), np.ones(V)
    fitted = np.zeros((X.shape[1], V), np.float32)
    def visit(ia, ib, which):
        if not (0 <= ia <= 8 and -8 <= ib <= 8 and _valid(ia / 10, ib / 10)) or not len(which):
            return
        L, B, s2, A = _gls(Y[:, which] if len(which) < V else Y, X, ia / 10, ib / 10)
        up = L > best[which]
        w = which[up]
        best[w], ab[w] = L[up], (ia, ib)
        beta[w], se[w] = B[0, up], np.sqrt(s2[up] * A[0, 0])
        fitted[:, w] = B[:, up]
    every = np.arange(V)
    for ia in range(0, 9, 2):
        for ib in range(-8, 9, 2):
            visit(ia, ib, every)
    coarse = ab.copy()
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            if da or db:
                for c in np.unique(coarse, axis=0):
                    visit(c[0] + da, c[1] + db, np.nonzero((coarse == c).all(1))[0])
    resid_sd = np.empty(V)
    for k in range(0, V, 5000):
        r = Y[:, k:k + 5000] - X.astype(np.float32) @ fitted[:, k:k + 5000]
        resid_sd[k:k + 5000] = r.std(0, ddof=X.shape[1])
    return {"coef": beta, "se": se, "resid_sd": resid_sd, "ab": ab / 10}


def t_to_z(t, df):
    t = np.asarray(t, float)
    return np.sign(t) * stats.norm.isf(stats.t.sf(np.abs(t), df))


def series_maps(Y):
    """Mean, standard deviation, and standard deviation about a linear trend, along time."""
    n = len(Y)
    t = np.linspace(-1, 1, n, dtype=np.float32)
    m = Y.mean(0, dtype=np.float64)
    sd = Y.std(0, ddof=1, dtype=np.float64)
    s = (t @ (Y - m.astype(np.float32))) / (t @ t)
    sdd = np.sqrt(np.maximum(sd ** 2 * (n - 1) - s.astype(float) ** 2 * (t @ t), 0) / (n - 2))
    return m, sd, sdd


def process_run(url, sidecar, ev, mb, t1, at, threads=1, glm=True, keep=False):
    """One run from stream to results: VOI time courses and maps on the 3.4 mm MNI grid."""
    clock = [("start", time.time())]
    tick = lambda s: clock.append((s, time.time()))
    d, hdr = stream_bold(url)
    tick("read")
    nt, nz, ny, nx = d.shape
    tr, aff = TR[mb], hdr.get_best_affine()
    info = {"shape": (nx, ny, nz, nt), "tr_header": float(hdr["pixdim"][4]), "zooms": tuple(float(z) for z in hdr.get_zooms()[:3]),
            "tr_sidecar": sidecar["RepetitionTime"], "n_slices_sidecar": len(sidecar["SliceTiming"]),
            "axes": "".join(nib.aff2axcodes(aff)), "global": d.mean((1, 2, 3), dtype=np.float64)}
    drop = int(round(DROP_S / tr))
    early = d[:drop].copy()                       # only for the second reading of O7
    d = d[drop:]
    n = len(d)
    mid = n // 2
    mean_epi = d[mid - 10:mid + 10].mean(0)
    # EPI to T1, then MNI grid points to EPI coordinates
    vol = mean_epi.transpose(2, 1, 0)
    t1b = np.where(ndimage.binary_dilation(t1["brain"], iterations=2), t1["t1"], 0)
    t12epi = register(t1b, t1["affine"], vol, aff, "BOLDAffine") if False else register(t1b, t1["affine"], vol, aff, "Affine" if False else "Rigid")
    t12epi = refine_affine(t1b, t1, vol, aff, t12epi)
    mni2epi = t12epi @ t1["mni2t1"]
    tick("register")
    shape, g = mni_grid()
    brain_idx = np.argwhere(at["brain"])
    W = warp_matrix(nib.affines.apply_affine(mni2epi @ g, brain_idx), aff, (nx, ny, nz))
    covered = np.asarray(W.sum(1)).ravel() > 0.99
    native = np.zeros(nz * ny * nx, bool)
    native[W.indices] = True
    native = native.reshape(nz, ny, nx)
    wide = ndimage.binary_dilation(native, iterations=2)
    slice_time(d, sidecar["SliceTiming"], tr)
    tick("slice timing")
    sig = mean_epi > 0.2 * np.percentile(mean_epi[native], 90)
    mot = Motion(d[mid], ndimage.binary_erosion(wide) & sig)
    wi = np.argwhere(wide)
    xc = ((wi - mot.c) * VOX).T.astype(np.float32)
    flat = np.flatnonzero(native.ravel())
    Y = np.empty((n, len(flat)), np.float32)
    E = np.empty((drop, len(flat)), np.float32)
    P = np.empty((n, 6))
    sigma = FWHM / VOX / 2.3548
    def apply(v, p):
        R, t = _rigid(p)
        q = ((R.astype(np.float32) @ xc).T + t.astype(np.float32)).T / VOX + mot.c[:, None].astype(np.float32)
        o = np.zeros_like(v)
        o[wide] = ndimage.map_coordinates(v, q, order=3, mode="nearest")
        return ndimage.gaussian_filter(o, sigma).ravel()[flat]
    def work(ts):
        p = np.zeros(6)
        for t in ts:
            p = mot.fit(d[t], p)
            P[t] = p
            Y[t] = apply(d[t], p)
    halves = [range(mid, n), range(mid - 1, -1, -1)]
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(work, halves))
    p = P[0]
    for t in range(drop - 1, -1, -1):
        p = mot.fit(early[t], p)
        E[t] = apply(early[t], p)
    del d, early
    tick("motion")
    Wn = W[:, flat]
    grid = lambda x: np.where(covered, Wn @ np.asarray(x, np.float32), np.nan).astype(np.float32)
    maps = {}
    k = min(100, n)
    for name, block in (("first100", Y[:k]), ("first100_all", np.concatenate([E, Y[:100 - drop]])), ("whole", Y)):
        m, sd, sdd = series_maps(block)
        maps[name + "_mean"], maps[name + "_sd"], maps[name + "_sdd"] = grid(m), grid(sd), grid(sdd)
        with np.errstate(all="ignore"):
            maps[name + "_tsnr"], maps[name + "_tsnrd"] = grid(m / sd), grid(m / sdd)
    step = int(round(2.0 / tr))
    D = Y[:n // step * step].reshape(n // step, step, -1).mean(1) if step > 1 else Y
    m, sd, sdd = series_maps(D)
    with np.errstate(all="ignore"):
        maps["down_tsnr"], maps["down_tsnrd"] = grid(m / sd), grid(m / sdd)
    tick("maps")
    mean = Y.mean(0, dtype=np.float64).astype(np.float32)
    ok = mean > 0.1 * np.percentile(mean, 90)
    Y = np.where(ok, 100 * (Y - mean) / np.where(ok, mean, 1), 0).astype(np.float32)          # percent signal change
    voi_raw = {}
    gi = {tuple(i): j for j, i in enumerate(brain_idx)}
    for v, mask in at["voi"].items():
        rows = np.array([gi[tuple(i)] for i in np.argwhere(mask)])
        rows = rows[covered[rows]]
        voi_raw[v] = np.asarray(Wn[rows].mean(0)).ravel().astype(np.float32) @ Y.T if len(rows) else np.full(n, np.nan)
        info["nvox_" + v] = len(rows)
    nuis = []
    for k2 in ("csf", "wm"):
        pts = nib.affines.apply_affine(mni2epi @ at["t1_affine"], np.argwhere(at["tissue"][k2])[::5])
        w = np.asarray(warp_matrix(pts, aff, (nx, ny, nz))[:, flat].mean(0)).ravel().astype(np.float32)
        nuis.append(w @ Y.T)
    out = {"info": info, "motion": P, "voi": voi_raw, "maps": maps, "mni2epi": mni2epi, "covered": covered,
           "epi_grid": grid(mean), "nuisance": np.array(nuis)}
    if glm:
        Y = bandpass(Y, tr).astype(np.float32)
        tick("filter")
        X = np.column_stack([regressors(ev, n, tr), P - P.mean(0), bandpass(np.array(nuis).T, tr)])
        R0 = X.copy()
        # a volume moved by more than 1 mm from the one before (O6, reading a) gets its own regressor
        bad = np.flatnonzero(displacement(P) > 1)
        X = np.column_stack([bandpass(X, tr), np.ones(n), np.linspace(-1, 1, n)] + [np.eye(n)[:, [b]] for b in bad])
        X[:, :14] /= np.abs(X[:, :14]).max(0) * 0 + 1
        f = remlfit(Y[:, ok], X)
        full = lambda x: np.where(ok, np.bincount(np.flatnonzero(ok), x, len(ok)), 0)
        df = n - X.shape[1]
        maps["coef"], maps["se"], maps["resid_sd"] = grid(full(f["coef"])), grid(full(f["se"])), grid(full(f["resid_sd"]))
        maps["z"] = grid(full(t_to_z(f["coef"] / f["se"], df)))
        out["ab"] = np.array([np.mean(f["ab"][:, 0]), np.mean(f["ab"][:, 1]), np.mean(f["ab"][:, 0] >= 0.8)])
        out["design"] = R0
        tick("glm")
    import resource
    info["peak_gb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    info["seconds"] = {b[0]: round(b[1] - a[1], 1) for a, b in zip(clock, clock[1:])}
    if keep:
        out["Y"], out["flat"] = Y, flat
    return out


def displacement(P):
    """Euclidean norm of the volume-to-volume differences of the six motion parameters (mm and degrees, as AFNI's
    enorm): O6, reading a."""
    Q = np.column_stack([np.degrees(P[:, :3]), P[:, 3:]])
    return np.r_[0, np.sqrt((np.diff(Q, axis=0) ** 2).sum(1))]
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; python3 - <<'E'
s=open('midprep.py').read()
a=s.index("    t12epi = register(t1b"); b=s.index("    mni2epi = t12epi @")
s=s[:a]+"    t12epi = register(t1b, t1[\"affine\"], vol, aff, epi_kind)\n"+s[b:]
s=s.replace("threads=1, glm=True, keep=False","threads=1, glm=True, keep=False, epi_kind=\"Affine\"")
s=s.replace("        R0 = X.copy()\n","").replace("        X[:, :14] /= np.abs(X[:, :14]).max(0) * 0 + 1\n","").replace('        out["design"] = R0\n','')
open('midprep.py','w').write(s)
E
cat > /tmp/claude/w/t1.py <<'E'
import sys,os,time,json,pickle
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp, numpy as np, nibabel as nib
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sub,mb=sys.argv[1],int(sys.argv[2])
t=time.time();F=mp.snapshot();at=mp.atlases();print('atl',time.time()-t,{k:int(v.sum()) for k,v in at['voi'].items()},int(at['brain'].sum()),flush=True)
g=mp.mni_grid()[1]
for k,v in at['voi'].items(): print(k,nib.affines.apply_affine(g,np.argwhere(v)).round(0).mean(0), np.abs(nib.affines.apply_affine(g,np.argwhere(v))).mean(0))
t=time.time();t1=mp.align_t1(F,sub,at);print('t1',time.time()-t,t1['t1'].shape,flush=True);print(t1['mni2t1'].round(3))
d,h=mp.stream_bold(F[mp.bold_name(sub,mb)]['urls'][0]);print(d.shape,d[:30].mean((1,2,3)).round(1),h.get_best_affine())
aff=h.get_best_affine();v=d[200:220].mean(0).transpose(2,1,0);del d
t1b=np.where(mp.ndimage.binary_dilation(t1['brain'],iterations=2),t1['t1'],0)
sh,g=mp.mni_grid();R={}
fine=np.diag([2.,2,2,1]);fine[:3,3]=[-90,-126,-72];fs=(91,109,91)
R['T1']=mp.resample(t1['t1'],t1['affine'],fs,fine,t1['mni2t1']);R['MNI']=mp.resample(at['t1'],at['t1_affine'],fs,fine)
for kind in ('Rigid','Affine','BOLDAffine'):
    t=time.time();m=mp.register(t1b,t1['affine'],v,aff,kind);print(kind,time.time()-t,'sv',np.linalg.svd(m[:3,:3])[1].round(3),m[:3,3].round(1),flush=True)
    R[kind]=mp.resample(v,aff,fs,fine,m@t1['mni2t1'])
br=mp.resample(at['brain1'].astype('f4'),at['t1_affine'],fs,fine)
fig,ax=plt.subplots(len(R),7,figsize=(16,2.6*len(R)))
for i,(k,x) in enumerate(R.items()):
    for j,s in enumerate([('z',20),('z',31),('z',40),('z',60),('x',45),('x',50),('y',68)]):
        f={'z':lambda q:q[:,:,s[1]],'x':lambda q:q[s[1]],'y':lambda q:q[:,s[1]]}[s[0]]
        ax[i,j].imshow(f(x).T,origin='lower',cmap='gray',vmax=np.percentile(x,99));ax[i,j].contour(f(br).T,[.5],colors='r',linewidths=.6);ax[i,j].contour(f(R['MNI']).T,[3000 if R['MNI'].max()>5000 else 50],colors='c',linewidths=.3);ax[i,j].axis('off')
    ax[i,0].set_title(k)
plt.tight_layout();plt.savefig(f'/tmp/claude/w/reg_{sub}_{mb}.png',dpi=60)
E
cd /tmp/claude/w; (v/bin/python t1.py sub-01 1 > r1.txt 2>&1 & v/bin/python t1.py sub-07 4 > r2.txt 2>&1 & wait); cat r1.txt r2.txt; date -u
```

```
atl 6.540629148483276 {'nacc': 25, 'nacc_p50': 23, 'ains': 89, 'v1': 618, 'mpfc': 10, 'm1': 275} 47956
nacc [  0.     8.6  -10.12] [ 9.452  8.76  10.016]
nacc_p50 [  0.17391304   8.39130435 -10.04347826] [9.6826087  8.5826087  9.93913043]
ains [-1.2247191  18.17977528  0.71910112] [35.39438202 18.13483146  4.17977528]
v1 [ -1.16343042 -77.63592233   3.42556634] [13.63851133 77.63851133  7.77475728]
mpfc [ 0.  50.4 -0.8] [ 4.42 50.24  1.84]
m1 [-45.36        -9.94909091  42.76      ] [45.22       11.94618182 42.76436364]
t1 70.99085831642151 (256, 256, 186)
[[ 0.962 -0.006  0.052 -4.039]
 [-0.016  0.834 -0.301  5.123]
 [-0.059  0.314  0.743  1.858]
 [ 0.     0.     0.     1.   ]]
(442, 41, 70, 70) [541.4 426.  418.3 416.3 416.1 416.2 415.6 414.8 414.6 414.6 414.5 414.1
 414.2 414.  415.1 414.9 414.5 414.2 414.3 414.7 414.4 414.5 414.1 414.7
 415.4 415.9 415.4 414.1 414.6 415.3] [[  -3.4000001     0.           -0.          111.78962708]
 [  -0.            3.4000001    -0.         -113.90000153]
 [   0.            0.            3.40000153  -67.48299408]
 [   0.            0.            0.            1.        ]]
Rigid 37.629424810409546 sv [1. 1. 1.] [-0.3 -1.2  4.2]
Affine 34.89134693145752 sv [1.009 0.982 0.963] [-0.5 -2.1  4.9]
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/reg_sub-01_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/reg_sub-07_4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > /tmp/claude/w/hdr.py <<'E'
import sys,zlib,requests
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp,nibabel as nib,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=mp.snapshot()
def h(n):
    r=requests.get(F[n]['urls'][0],headers={'Range':'bytes=0-65535'});b=zlib.decompressobj(31).decompress(r.content)[:348];return n,nib.Nifti1Header(b)
with ThreadPoolExecutor(12) as ex:
    for n,x in ex.map(h,[n for n in F if n.endswith('nii.gz')]):
        a=x.get_best_affine();print(n.split('/')[-1],x.get_data_shape(),x.get_data_dtype(),[round(float(z),3) for z in x.get_zooms()],''.join(nib.aff2axcodes(a)),int(x['sform_code']),int(x['qform_code']),a[:3,3].round(0),x.get_dim_info(),x.get_xyzt_units(),int(x['slice_code']),bytes(x['descrip'])[:50].strip(b'\0'))
E
/tmp/claude/w/v/bin/python /tmp/claude/w/hdr.py
```

```
sub-12_task-MID_run-1_bold.nii.gz (70, 70, 41, 442) int16 [3.4, 3.4, 3.4, 2.0] PLI 1 1 [120. 119.  94.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=77;ec=0.4520;acq=[0,0];mt=0;rp=1.'
sub-12_task-MID_run-4_bold.nii.gz (70, 70, 32, 1768) int16 [3.4, 3.4, 3.4, 0.5] PLI 1 1 [115. 121.  96.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=42;ec=0.4480;acq=[0,0];mt=0;rp=1.'
sub-12_task-MID_run-8_bold.nii.gz (70, 70, 41, 1768) int16 [3.4, 3.4, 3.4, 0.5] PLI 1 1 [115. 121.  97.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=42;ec=0.4560;acq=[0,0];mt=0;rp=1.'
sub-12_T1w.nii.gz (256, 256, 186) int16 [0.898, 0.898, 0.9] PLI 1 1 [115. 116. 106.] (0, 1, 2) ('mm', 'sec') 0 b'te=2.63;ti=450;fa=12;ec=0.0000;acq=[0,0];mt=0;rp=1'
sub-11_task-MID_run-1_bold.nii.gz (70, 70, 41, 442) int16 [3.4, 3.4, 3.4, 2.0] PLI 1 1 [112. 120.  81.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=77;ec=0.4520;acq=[0,0];mt=0;rp=1.'
sub-11_task-MID_run-4_bold.nii.gz (70, 70, 32, 1768) int16 [3.4, 3.4, 3.4, 0.5] PLI 1 1 [112. 118.  80.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=42;ec=0.4480;acq=[0,0];mt=0;rp=1.'
sub-11_task-MID_run-8_bold.nii.gz (70, 70, 41, 1768) int16 [3.4, 3.4, 3.4, 0.5] PLI 1 1 [112. 117.  82.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=42;ec=0.4560;acq=[0,0];mt=0;rp=1.'
sub-11_T1w.nii.gz (256, 256, 186) int16 [0.898, 0.898, 0.9] PLI 1 1 [108. 116.  81.] (0, 1, 2) ('mm', 'sec') 0 b'te=2.63;ti=450;fa=12;ec=0.0000;acq=[0,0];mt=0;rp=1'
sub-10_task-MID_run-1_bold.nii.gz (70, 70, 41, 442) int16 [3.4, 3.4, 3.4, 2.0] PLI 1 1 [110. 121.  79.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=77;ec=0.4520;acq=[0,0];mt=0;rp=1.'
sub-10_task-MID_run-4_bold.nii.gz (70, 70, 32, 1768) int16 [3.4, 3.4, 3.4, 0.5] PLI 1 1 [111. 120.  77.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=42;ec=0.4480;acq=[0,0];mt=0;rp=1.'
sub-10_task-MID_run-8_bold.nii.gz (70, 70, 41, 1768) int16 [3.4, 3.4, 3.4, 0.5] PLI 1 1 [110. 121.  79.] (1, 0, 2) ('mm', 'sec') 3 b'te=25.00;ti=0;fa=42;ec=0.4560;acq=[0,0];mt=0;rp=1.'
sub-10_T
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; python3 - <<'E'
s=open('midprep.py').read()
# 2 mm registration images
s=s.replace('''    im = nib.as_closest_canonical(nifti(get(files[f"{sub}/anat/{sub}_T1w.nii.gz"]["urls"][0])))
    t1 = np.squeeze(im.get_fdata(dtype=np.float32))
    first = register(at["t1"], at["t1_affine"], t1, im.affine, "Affine")
    wide = ndimage.binary_dilation(at["brain1"], iterations=5)
    masked = np.where(resample(wide.astype(np.float32), at["t1_affine"], t1.shape, im.affine, np.linalg.inv(first)) > 0.5, t1, 0)
    to = register(np.where(wide, at["t1"], 0), at["t1_affine"], masked, im.affine, "Affine")
    brain = resample(at["brain1"].astype(np.float32), at["t1_affine"], t1.shape, im.affine, np.linalg.inv(to)) > 0.5
    return {"t1": t1, "affine": im.affine, "brain": brain, "mni2t1": to}
''','''    im = nib.as_closest_canonical(nifti(get(files[f"{sub}/anat/{sub}_T1w.nii.gz"]["urls"][0])))
    t1, aff = two_mm(np.squeeze(im.get_fdata(dtype=np.float32)), im.affine)
    tpl, tpl_aff = two_mm(at["t1"], at["t1_affine"])
    br = two_mm(at["brain1"].astype(np.float32), at["t1_affine"])[0]
    wide = ndimage.binary_dilation(br > 0.5, iterations=3)
    first = register(tpl, tpl_aff, t1, aff, "Affine")
    masked = np.where(resample(wide.astype(np.float32), tpl_aff, t1.shape, aff, np.linalg.inv(first)) > 0.5, t1, 0)
    to = register(np.where(wide, tpl, 0), tpl_aff, masked, aff, "Affine")
    brain = resample(br, tpl_aff, t1.shape, aff, np.linalg.inv(to)) > 0.5
    return {"t1": t1, "affine": aff, "brain": brain, "mni2t1": to}


def two_mm(vol, aff):
    """A map on a 2 mm grid, for registration (3.4 mm runs need no finer)."""
    z = np.sqrt((aff[:3, :3] ** 2).sum(0))
    shape = tuple(int(np.ceil(n * k / 2.0)) for n, k in zip(vol.shape, z))
    g = aff @ np.diag([*(2.0 / z), 1.0])
    return resample(ndimage.gaussian_filter(vol, 0.85 / z), aff, shape, g), g
''')
s=s.replace('''    early = d[:drop].copy() ''','''    info["slice_means"] = np.stack([d[drop:, z][:, d[drop + 50:drop + 60, z].mean(0) > 0.3 * np.percentile(d[drop + 50], 98)]
                                    .mean(1) if (d[drop + 50:drop + 60, z].mean(0) > 0.3 * np.percentile(d[drop + 50], 98)).sum() > 50
                                    else np.full(nt - drop, np.nan) for z in range(nz)], 1)
    early = d[:drop].copy() ''')
open('midprep.py','w').write(s)
E
cat > /tmp/claude/w/sl.py <<'E'
import sys,json
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp,numpy as np
from scipy import signal
F=mp.snapshot()
for a in sys.argv[1:]:
    sub,mb=a.split(':');mb=int(mb)
    d,h=mp.stream_bold(F[mp.bold_name(sub,mb)]['urls'][0]);tr=mp.TR[mb];k=int(12/tr);d=d[k:]
    off=np.array(json.loads(mp.get(F[f'task-MID_run-{mb}_bold.json']['urls'][0]))['SliceTiming'])
    m=d[100:110].mean(0);th=.4*np.percentile(m,98)
    S=np.stack([d[:,z][:,m[z]>th].mean(1) if (m[z]>th).sum()>200 else np.full(len(d),np.nan) for z in range(d.shape[1])],1)
    np.save(f'/tmp/claude/w/S_{sub}_{mb}.npy',S)
    S=S/np.nanmean(S,0)-1
    for lo,hi in ((.02,.12),(.15,.45),(.5,.95)):
        if hi*2*tr>1 and lo>=.15: continue
        b=signal.butter(3,[lo*2*tr,min(hi*2*tr,.98)],'band',output='sos');X=signal.sosfiltfilt(b,np.nan_to_num(S),axis=0)
        r={}
        n=len(X);f=np.fft.rfftfreq(n)
        for nm,o in (('stored',off),('reversed',off[::-1]),('none',off*0)):
            Y=np.fft.irfft(np.fft.rfft(X,axis=0)*np.exp(-2j*np.pi*f[:,None]*o/tr),n,axis=0)
            ok=np.isfinite(S).all(0);c=np.corrcoef(Y[:,ok].T);ii=np.flatnonzero(ok)
            D=np.abs(ii[:,None]-ii[None]);r[nm]=[round(float(c[D==q].mean()),4) for q in (1,2,3,6,12)]
        print(sub,mb,(lo,hi),r,flush=True)
E
P=/tmp/claude/w/v/bin/python; cd /tmp/claude/w
($P sl.py sub-01:8 sub-07:8 & $P sl.py sub-01:4 sub-07:4 sub-03:8 & $P sl.py sub-01:1 sub-07:1 sub-03:1 sub-10:1 sub-10:8 & wait)
```

```
/tmp/claude/w/sl.py:13: RuntimeWarning: Mean of empty slice
  S=S/np.nanmean(S,0)-1
sub-01 1 (0.02, 0.12) {'stored': [0.7294, 0.8511, 0.6508, 0.6893, 0.5952], 'reversed': [0.7292, 0.8512, 0.6483, 0.6901, 0.5854], 'none': [0.6709, 0.8513, 0.5975, 0.6908, 0.5941]}
sub-07 1 (0.02, 0.12) {'stored': [0.8458, 0.8876, 0.8093, 0.7482, 0.638], 'reversed': [0.8461, 0.8886, 0.8122, 0.7594, 0.6771], 'none': [0.7456, 0.8884, 0.7181, 0.7558, 0.6645]}
/tmp/claude/w/sl.py:13: RuntimeWarning: Mean of empty slice
  S=S/np.nanmean(S,0)-1
sub-01 4 (0.02, 0.12) {'stored': [0.9312, 0.8957, 0.8636, 0.8155, 0.766], 'reversed': [0.911, 0.8928, 0.8412, 0.8085, 0.7608], 'none': [0.9256, 0.8942, 0.8572, 0.812, 0.764]}
sub-01 4 (0.15, 0.45) {'stored': [0.5628, 0.5245, 0.4247, 0.2755, 0.0596], 'reversed': [0.4043, 0.5265, 0.2734, 0.2881, 0.0847], 'none': [0.5312, 0.5319, 0.3893, 0.2816, 0.0693]}
sub-01 4 (0.5, 0.95) {'stored': [-0.1404, 0.277, 0.1333, 0.0911, -0.0537], 'reversed': [0.0387, 0.3207, 0.0206, 0.1569, 0.1107], 'none': [-0.0828, 0.3182, -0.0037, 0.1325, 0.0424]}
/tmp/claude/w/sl.py:13: RuntimeWarning: Mean of empty slice
  S=S/np.nanmean(S,0)-1
sub-01 8 (0.02, 0.12) {'stored': [0.9295, 0.8901, 0.8686, 0.8332, 0.7872], 'reversed': [0.9272, 0.8841, 0.8618, 0.8332, 0.7872], 'none': [0.9228, 0.8881, 0.8609, 0.8332, 0.7872]}
sub-01 8 (0.15, 0.45) {'stored': [0.6153, 0.4867, 0.4212, 0.4134, 0.2289], 'reversed': [0.5891, 0.4565, 0.3968, 0.4134, 0.2289], 'none': [0.5599, 0.4816, 0.3762, 0.4134, 0.2289]}
sub-01 8 (0.5, 0.95) {'stored': [-0.1496, 0.2189, 0.1546, 0.6193, 0.5093], 'reversed': [-0.2554, 0.3779, -0.2462, 0.6193, 0.5093], 'none': [-0.1545, 0.3241, -0.0029, 0.6193, 0.5093]}
sub-03 1 (0.02, 0.12) {'stored': [0.8217, 0.8426, 0.7461, 0.6817, 0.5959], 'reversed': [0.8218, 0.8428, 0.7478, 0.6891, 0.6282], 'none': [0.7558, 0.8429, 0.6874, 0.6867, 0.6167]}
sub-10 1 (0.02, 0.12) {'stored': [0.9076, 0.8507, 0.7593, 0.6255, 0.5585], 'reversed': [0.9086, 0.8538, 0.7652, 0.6397, 0.5959], 'none':
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/srirangarajan-2021; python3 - <<'E'
s=open('midprep.py').read()
s=s.replace('''    slice_time(d, sidecar["SliceTiming"], tr)
''','''    # The sidecar's times belong to slices counted from the bottom of the head. sub-01 is stored that way; the other
    # runs are stored from the top, so for them the list is reversed (shown in the notebook, finding-slice-timing).
    offsets = np.array(sidecar["SliceTiming"])
    if aff[2, 2] < 0 and not as_listed:
        offsets = offsets[::-1]
    slice_time(d, offsets, tr)
''').replace('epi_kind="Affine")','epi_kind="Affine", as_listed=False)')
open('midprep.py','w').write(s)
E
cat > /tmp/claude/w/one.py <<'E'
import sys,os,time,json,pickle
for k in ('ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp, numpy as np
sub,mb=sys.argv[1],int(sys.argv[2])
F=mp.snapshot();at=mp.atlases();t=time.time();t1=mp.align_t1(F,sub,at);print('t1',time.time()-t)
ev=mp.events(F,sub,mb);sc=json.loads(mp.get(F[f'task-MID_run-{mb}_bold.json']['urls'][0]))
r=mp.process_run(F[mp.bold_name(sub,mb)]['urls'][0],sc,ev,mb,t1,at)
pickle.dump(r,open(f'/tmp/claude/w/run_{sub}_{mb}.pkl','wb'))
i=r['info'];print(sub,mb,i['seconds'],'peak',i['peak_gb'],{k:v for k,v in i.items() if k.startswith('nvox')},'cov',r['covered'].mean())
P=r['motion'];print('motion max',np.abs(P-P[0]).max(0).round(4),'disp max',mp.displacement(P).max().round(3),(mp.displacement(P)>1).sum());print('ab',r['ab'])
vx=at['voi']['nacc'][at['brain']]
for k in r['maps']: print(k,round(float(np.nanmean(r['maps'][k][vx])),3),end='; ')
y=mp.bandpass(r['voi']['nacc'],mp.TR[mb]);tr=mp.TR[mb]
for v in ('nacc','ains','v1','m1','mpfc'):
    y=mp.bandpass(r['voi'][v],tr)
    def m(c,a,b):
        o=ev.onset[ev.trial_type==c]-12;j=np.arange(int(a/tr),int(b/tr));X=np.array([y[int(round(q/tr))+j] for q in o]);return X.mean()
    print('\n',v,'ant',m('+$5',6,10).round(3),m('+$0',6,10).round(3),'out',m('+$5',12,14).round(3),m('+$0',12,14).round(3))
E
cd /tmp/claude/w; (v/bin/python one.py sub-01 1 >q1 2>&1 & v/bin/python one.py sub-01 8 >q2 2>&1 & v/bin/python one.py sub-01 4 >q3 2>&1 & wait); cat q1 q2 q3; date -u; grep "^sub01,.,nacc" dl/snr.csv dl/tcsum.csv
```

```
Fri Jan  1 00:42:22 UTC 2027
t1 8.460916757583618
sub-01 1 {'read': 1.9, 'register': 3.1, 'slice timing': 0.4, 'motion': 12.7, 'maps': 0.1, 'filter': 0.4, 'glm': 5.3} peak 2.336184 {'nvox_nacc': 25, 'nvox_nacc_p50': 23, 'nvox_ains': 89, 'nvox_v1': 618, 'nvox_mpfc': 10, 'nvox_m1': 275} cov 1.0
motion max [0.0027 0.0152 0.0183 1.0824 0.2166 0.522 ] disp max 0.901 0
ab [0.19943585 0.04893035 0.05683405]
first100_mean 1188.442; first100_sd 7.688; first100_sdd 7.103; first100_tsnr 165.711; first100_tsnrd 181.007; first100_all_mean 1193.091; first100_all_sd 47.249; first100_all_sdd 47.144; first100_all_tsnr 28.02; first100_all_tsnrd 28.044; whole_mean 1192.646; whole_sd 9.511; whole_sdd 8.299; whole_tsnr 134.308; whole_tsnrd 151.434; down_tsnr 134.308; down_tsnrd 151.434; coef 0.172; se 0.112; resid_sd 0.491; z 1.505; 
 nacc ant 0.228 -0.065 out -0.101 0.081

 ains ant 0.243 0.058 out -0.122 -0.138

 v1 ant 0.05 -0.082 out -0.055 0.199

 m1 ant 0.146 0.064 out -0.212 -0.015

 mpfc ant 0.095 0.044 out 0.046 0.076
t1 10.415241241455078
sub-01 8 {'read': 5.8, 'register': 4.0, 'slice timing': 3.3, 'motion': 39.8, 'maps': 0.3, 'filter': 1.0, 'glm': 13.3} peak 2.337556 {'nvox_nacc': 25, 'nvox_nacc_p50': 23, 'nvox_ains': 89, 'nvox_v1': 618, 'nvox_mpfc': 10, 'nvox_m1': 275} cov 1.0
motion max [0.0068 0.0206 0.0197 1.0542 0.655  0.6861] disp max 0.279 0
ab [ 0.67567041 -0.44697446  0.60764111]
first100_mean 510.828; first100_sd 6.895; first100_sdd 5.535; first100_tsnr 83.927; first100_tsnrd 95.815; first100_all_mean 518.813; first100_all_sd 55.544; first100_all_sdd 53.674; first100_all_tsnr 9.72; first100_all_tsnrd 10.011; whole_mean 515.186; whole_sd 7.676; whole_sdd 6.692; whole_tsnr 71.187; whole_tsnrd 79.596; down_tsnr 95.223; down_tsnrd 114.267; coef 0.159; se 0.13; resid_sd 0.99; z 1.263; 
[... 31 more lines not kept]
```

**Agent**

A single run takes about a minute and peaks at 2.3 GB, so all 36 should take roughly 10 minutes. I'll run the full dataset now, alongside synthetic tests of the motion, slice-timing and REML code.

**Agent calls Bash**

```bash
cat >> entries/srirangarajan-2021/midprep.py <<'E'


# --- the whole dataset -------------------------------------------------------------------------------

_W = {}


def _init(files, at, sidecars, evs):
    _W.update(files=files, at=at, sidecars=sidecars, evs=evs)


def _t1(sub):
    return sub, align_t1(_W["files"], sub, _W["at"])


def _run(job):
    sub, mb, t1, kw = job
    return (sub, mb), process_run(_W["files"][bold_name(sub, mb)]["urls"][0], _W["sidecars"][mb], _W["evs"][sub, mb],
                                  mb, t1, _W["at"], **kw)


def process_all(files, at, sidecars, evs, subjects, workers=4, as_listed_mbs=(1,)):
    """Every run of every subject, a few at a time (each needs about 2.4 GB). Also the runs of `as_listed_mbs` once
    more with the sidecar's slice times in stored order, without the GLM."""
    import multiprocessing as mp
    import os
    for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[k] = "1"                    # one thread per worker; also makes the registration repeatable
    with mp.get_context("spawn").Pool(workers, _init, (files, at, sidecars, evs)) as pool:
        t1 = dict(pool.imap_unordered(_t1, subjects))
        jobs = [(s, mb, t1[s], {}) for mb in (8, 4, 1) for s in subjects]
        runs = dict(pool.imap_unordered(_run, jobs, chunksize=1))
        jobs = [(s, mb, t1[s], {"as_listed": True, "glm": False}) for mb in as_listed_mbs for s in subjects]
        listed = dict(pool.imap_unordered(_run, jobs, chunksize=1))
    return runs, listed
E
cat > /tmp/claude/w/all.py <<'E'
import sys,time,json,pickle
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp
if __name__=='__main__':
    t=time.time();F=mp.snapshot();at=mp.atlases();S=[f'sub-{i:02d}' for i in range(1,13)]
    sc={m:json.loads(mp.get(F[f'task-MID_run-{m}_bold.json']['urls'][0])) for m in mp.MBS}
    ev={(s,m):mp.events(F,s,m) for s in S for m in mp.MBS}
    r,l=mp.process_all(F,at,sc,ev,S)
    pickle.dump(dict(at=at,ev=ev,sc=sc,runs=r,listed=l),open('/tmp/claude/w/all.pkl','wb'));print('total',time.time()-t)
    for k in sorted(r): print(k,sum(r[k]['info']['seconds'].values()).__round__(),round(r[k]['info']['peak_gb'],1),(mp.displacement(r[k]['motion'])>1).sum(),round(r[k]['covered'].mean(),3),[r[k]['info']['nvox_'+v] for v in mp.VOIS])
E
cat > /tmp/claude/w/syn.py <<'E'
import sys;sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp,numpy as np
from scipy import ndimage
g=np.random.default_rng(0)
# motion: smooth phantom moved by a known transform
b=ndimage.gaussian_filter(g.normal(size=(41,70,70)),3)*8000+500;zz,yy,xx=np.indices(b.shape);m=((zz-20)/15)**2+((yy-35)/25)**2+((xx-35)/25)**2<1;b=(b*ndimage.gaussian_filter(m*1.,1)).astype('f4')
M=mp.Motion(b,ndimage.binary_erosion(m));p=np.array([.01,-.015,.02,.8,-.5,1.2])
R,t=mp._rigid(p);c=M.c;q=(np.indices(b.shape).reshape(3,-1).T-c)*mp.VOX
# moved(y) with moved(T x)=base(x) -> moved(y)=base(T^-1 y)
s=((q-t)@R)/mp.VOX+c
mv=ndimage.map_coordinates(b,s.T,order=3).reshape(b.shape).astype('f4')
print('motion true',p,'fit',M.fit(mv,np.zeros(6),30).round(4), 'with 8 iters',M.fit(mv,np.zeros(6)).round(4))
# slice timing
n=400;tt=np.arange(n)*.5;off=[0,.25,.4375];f=lambda t:np.sin(2*np.pi*.13*t)+.5*np.sin(2*np.pi*.31*t+1)
d=np.stack([np.tile(f(tt+o)[:,None,None],(1,2,2)) for o in off],1).astype('f4')+100
mp.slice_time(d,off,.5);print('slice timing max err (interior)',np.abs(d[40:-40]-100-f(tt)[40:-40,None,None,None]).max((0,2,3)))
# ARMA whitening against dense covariance, and recovery
from scipy.linalg import toeplitz
a,bb=.7,-.3;n=300;r0=(1+2*a*bb+bb**2)/(1-a**2);r1=(a+bb)*(1+a*bb)/(1-a**2);C=toeplitz(np.r_[r0,r1*a**np.arange(n-1)]);L=np.linalg.cholesky(C);Y=g.normal(size=(n,3))
w,ld=mp._whiten(Y.copy(),a,bb);print('whiten err',np.abs(w-np.linalg.solve(L,Y)).max(),'logdet',ld,2*np.log(np.diag(L)).sum())
X=np.c_[np.sin(np.arange(n)/9),np.ones(n)];Y=(L@g.normal(size=(n,2000))*2+X[:,:1]*.5+3).astype('f4');F=mp.remlfit(Y,X)
print('coef mean',F['coef'].mean(),'emp sd',F['coef'].std(),'mean se',F['se'].mean(),'ab',F['ab'].mean(0),'resid sd',F['resid_sd'].mean(),2*r0**.5)
E
cd /tmp/claude/w; (v/bin/python syn.py > syn.txt 2>&1 & v/bin/python all.py > all.txt 2>&1 & wait); cat syn.txt all.txt; date -u; free -g | head -2
```

```
motion true [ 0.01  -0.015  0.02   0.8   -0.5    1.2  ] fit [ 0.0101 -0.0146  0.0202  0.8004 -0.4824  1.2136] with 8 iters [ 0.0101 -0.0146  0.0202  0.8004 -0.4824  1.2136]
slice timing max err (interior) [3.71329299e-06 1.17492902e-03 7.17165346e-04]
whiten err 1.3322676295501878e-15 logdet 0.29621056569286874 0.2962105656928395
coef mean 0.5038283650380423 emp sd 0.36674011544567603 mean se 0.36402487445436377 ab [ 0.68625 -0.28835] resid sd 2.267885036826134 2.2923572934392915
multiprocessing.pool.RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/pool.py", line 125, in worker
    result = (True, func(*args, **kwds))
                    ~~~~^^^^^^^^^^^^^^^
  File "entries/srirangarajan-2021/midprep.py", line 616, in _run
    return (sub, mb), process_run(_W["files"][bold_name(sub, mb)]["urls"][0], _W["sidecars"][mb], _W["evs"][sub, mb],
                      ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                                  mb, t1, _W["at"], **kw)
                                  ^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/srirangarajan-2021/midprep.py", line 579, in process_run
    f = remlfit(Y[:, ok], X)
  File "entries/srirangarajan-2021/midprep.py", line 439, in remlfit
    visit(ia, ib, every)
    ~~~~~^^^^^^^^^^^^^^^
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/all2.py <<'E'
import sys,time,json,pickle,os,traceback
for k in ('ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp,numpy as np
from multiprocessing import get_context
O='/tmp/claude/w/runs/'
def t1f(s):
    p=O+f't1_{s}.pkl'
    if not os.path.exists(p): pickle.dump(mp._t1(s)[1],open(p,'wb'))
def rf(j):
    s,m,kw=j;p=O+f'{s}_{m}{"_listed" if kw else ""}.pkl'
    if os.path.exists(p): return p,'have'
    try: r=mp._run((s,m,pickle.load(open(O+f't1_{s}.pkl','rb')),kw))[1]
    except Exception: return p,traceback.format_exc()[-300:]
    pickle.dump(r,open(p,'wb'));return p,(sum(r['info']['seconds'].values()),r['info']['peak_gb'],int((mp.displacement(r['motion'])>1).sum()),[r['info']['nvox_'+v] for v in mp.VOIS])
if __name__=='__main__':
    os.makedirs(O,exist_ok=True);t=time.time();F=mp.snapshot();at=mp.atlases();S=[f'sub-{i:02d}' for i in range(1,13)]
    sc={m:json.loads(mp.get(F[f'task-MID_run-{m}_bold.json']['urls'][0])) for m in mp.MBS}
    ev={(s,m):mp.events(F,s,m) for s in S for m in mp.MBS}
    pickle.dump(dict(at=at,ev=ev,sc=sc),open(O+'base.pkl','wb'))
    with get_context('spawn').Pool(4,mp._init,(F,at,sc,ev)) as P:
        P.map(t1f,S);print('t1',time.time()-t,flush=True)
        jobs=[(s,m,{}) for m in map(int,sys.argv[1].split(',')) for s in S]
        if len(sys.argv)>2: jobs+=[(s,1,{'as_listed':True,'glm':False}) for s in S]
        for x in P.imap_unordered(rf,jobs,chunksize=1): print(*x,flush=True)
    print('total',time.time()-t)
E
cd /tmp/claude/w; v/bin/python all2.py 1 listed
```

```
t1 50.19600319862366
/tmp/claude/w/runs/sub-04_1.pkl (26.900000000000002, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-01_1.pkl (27.4, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-02_1.pkl (28.2, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-03_1.pkl (29.8, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-05_1.pkl (26.9, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-07_1.pkl (25.8, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-08_1.pkl (27.2, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-06_1.pkl (30.7, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-10_1.pkl /numpy/linalg/_linalg.py", line 669, in inv
    ainv = _umath_linalg.inv(a, signature=signature)
  File "/tmp/claude/w/v/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 163, in _raise_linalgerror_singular
    raise LinAlgError("Singular matrix")
numpy.linalg.LinAlgError: Singular matrix

/tmp/claude/w/runs/sub-09_1.pkl (26.4, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-12_1.pkl (25.2, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-11_1.pkl (27.099999999999998, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-01_1_listed.pkl (20.6, 2.337756, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-02_1_listed.pkl (20.9, 2.337756, 0, [25, 10, 89, 618, 275])
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > ev.py <<'E'
import pickle,collections,sys
sys.path.insert(0,'entries/srirangarajan-2021')
b=pickle.load(open('/tmp/claude/w/runs/base.pkl','rb'));ref=None
for k,e in sorted(b['ev'].items()):
    c=dict(sorted(collections.Counter(e.label).items()));h=e.groupby('trial_type').hit.sum().to_dict()
    bad=((e.hit==1)!=(e.response_time>0)).sum(); late=((e.hit==1)&(e.response_time>e.target_s)).sum()
    print(k,c,'hits',e.hit.sum(),h.get('+$5'),h.get('+$0'),'seq same',(e.trial_type.values==b['ev']['sub-01',1].trial_type.values).sum(),'rt mismatch',bad,late,'onset off',round((e.onset-e.onset.round()).abs().max(),4),'iti ok',bool((e.duration==e.iti+4).all()),round(e.onset.diff().sub(e.iti.shift()+8).abs().max(),3))
print(b['ev']['sub-10',1].tail(40).to_string())
E
v/bin/python ev.py
```

```
('sub-01', 1) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 47 8 8 seq same 72 rt mismatch 0 0 onset off 0.005 iti ok True 0.004
('sub-01', 4) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 45 6 9 seq same 72 rt mismatch 0 0 onset off 0.0024 iti ok True 0.002
('sub-01', 8) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 40 6 6 seq same 72 rt mismatch 0 0 onset off 0.1013 iti ok True 0.101
('sub-02', 1) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 44 7 7 seq same 72 rt mismatch 0 0 onset off 0.0038 iti ok True 0.003
('sub-02', 4) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 42 7 5 seq same 72 rt mismatch 0 0 onset off 0.0013 iti ok True 0.001
('sub-02', 8) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 43 6 8 seq same 72 rt mismatch 0 0 onset off 0.001 iti ok True 0.001
('sub-03', 1) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 43 8 7 seq same 72 rt mismatch 0 0 onset off 0.0012 iti ok True 0.001
('sub-03', 4) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 42 8 8 seq same 72 rt mismatch 0 0 onset off 0.0009 iti ok True 0.001
('sub-03', 8) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 39 6 7 seq same 72 rt mismatch 0 0 onset off 0.0033 iti ok True 0.003
('sub-04', 1) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 49 8 9 seq same 72 rt mismatch 0 0 onset off 0.0026 iti ok True 0.002
('sub-04', 4) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 40 7 7 seq same 72 rt mismatch 0 0 onset off 0.0013 iti ok True 0.001
('sub-04', 8) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 50 9 7 seq same 72 rt mismatch 0 0 onset off 0.0011 iti ok True 0.001
('sub-05', 1) {'+$0': 12, '+$1': 12, '+$5': 12, '-$0': 12, '-$1': 12, '-$5': 12} hits 37 8 4 seq same 72 rt mismatch 0 0 onset off
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; python3 - <<'E'
s=open('midprep.py').read()
a=s.index("def events(files, sub, mb):"); b=s.index("def stream_bold(url):")
s=s[:a]+'''CONDITIONS = ("+$5", "+$1", "+$0", "-$0", "-$1", "-$5")


def all_events(files, subjects):
    """The events tables of all runs. `label` is the trial type as deposited.

    sub-10 run-1 is written '$5', '($5)' and '$0', with no sign on the 24 $0 trials. Every other run has one and the
    same sequence of trial types, so `trial_type` of that run is taken from it, after checking that its 48 trials
    with money at stake agree with that sequence (shown in the notebook, finding-trial-labels)."""
    jobs = [(s, mb) for s in subjects for mb in MBS]
    with ThreadPoolExecutor(8) as ex:
        tabs = list(ex.map(lambda j: table(files, bold_name(*j).replace("_bold.nii.gz", "_events.tsv")), jobs))
    ev = dict(zip(jobs, tabs))
    good = [k for k, e in ev.items() if set(e.trial_type) == set(CONDITIONS)]
    order = ev[good[0]].trial_type.to_numpy()
    assert all((ev[k].trial_type.to_numpy() == order).all() for k in good)
    for k, e in ev.items():
        e["label"] = e.trial_type
        if k not in good:
            unsigned = np.array([c.strip("+-") for c in order])
            money = e.label.str.strip("()").to_numpy()
            loss = e.label.str.startswith("(").to_numpy()
            stake = unsigned != "$0"
            assert (money == unsigned).all() and (loss[stake] == np.char.startswith(order[stake].astype(str), "-")).all()
            e["trial_type"] = order
    return ev


'''+s[b:]
open('midprep.py','w').write(s)
E
cd /tmp/claude/w; sed -i 's/ev={(s,m):mp.events(F,s,m) for s in S for m in mp.MBS}/ev=mp.all_events(F,S)/' all2.py; date -u
v/bin/python all2.py 1,4,8 | grep -v have; date -u
```

```
Fri Jan  1 00:59:02 UTC 2027
t1 10.068125247955322
/tmp/claude/w/runs/sub-10_1.pkl (28.6, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-01_4.pkl (81.9, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-02_4.pkl (85.9, 2.337664, 0, [25, 10, 89, 541, 275])
/tmp/claude/w/runs/sub-03_4.pkl (88.8, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-04_4.pkl (76.5, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-07_4.pkl (80.60000000000001, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-05_4.pkl (94.3, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-06_4.pkl (97.7, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-08_4.pkl (81.5, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-09_4.pkl (79.2, 2.337664, 0, [25, 10, 89, 593, 275])
/tmp/claude/w/runs/sub-10_4.pkl (85.39999999999999, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-12_4.pkl (76.6, 2.337664, 1, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-11_4.pkl (89.39999999999999, 2.337664, 0, [25, 10, 89, 574, 275])
/tmp/claude/w/runs/sub-01_8.pkl (89.7, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-02_8.pkl (95.8, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-04_8.pkl (88.6, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-03_8.pkl (100.60000000000001, 2.337664, 0, [25, 10, 89, 618, 275])
/tmp/claude/w/runs/sub-05_8.pkl (88.8, 2.337664, 0, [25, 10, 89, 618, 275])
[... 10 more lines not kept]
```

**Agent**

All 36 runs are processed, which puts the notebook at about 14 minutes. Now the statistics helper (mixed models, effect sizes, mediation) and a first look at the results under every reading.

**Agent calls Bash**

```bash
cat > entries/srirangarajan-2021/midstats.py <<'E'
"""Measures and tests for Srirangarajan et al. (2021) on ds003858. "M" and "O" codes are those at the head of
claims/srirangarajan-2021.yaml, which cites the paper and its code (osf.io/pef8g) for each.

Windows (M4): anticipation 6 to 10 s and outcome 12 to 14 s after trial onset, the end not included.
The mixed models are those of the code, `y ~ 1 + ... + (1|subject)` in lme4: t values from the REML fit, p from the
likelihood ratio of maximum likelihood fits (R's anova). They are fitted here directly, as the model has one variance
ratio, which is found by bounded search (a variance of zero is allowed, as in lme4).
"""

import itertools

import numpy as np
import pandas as pd
from scipy import ndimage, optimize, stats

import midprep as mp

WINDOW = {"ant": (6, 10), "out": (12, 14)}       # M4


# --- mixed model with a random intercept -------------------------------------------------------------

class Fit:
    pass


def lmm(y, X, g, reml=True):
    """y ~ X + (1|g). Returns beta, covariance, t, variances and log likelihood."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    n, p = X.shape
    Z = (np.asarray(g)[:, None] == np.unique(g)[None]).astype(float)
    nj = Z.sum(0)
    def solve(lam):
        w = lam / (1 + lam * nj)
        vi = lambda A: A - Z @ (w[:, None] * (Z.T @ A))
        XV = X.T @ vi(X)
        b = np.linalg.solve(XV, X.T @ vi(y[:, None])[:, 0])
        r = y - X @ b
        q = r @ vi(r[:, None])[:, 0]
        ld = np.log1p(lam * nj).sum()
        m = n - p if reml else n
        ll = -0.5 * (m * np.log(2 * np.pi * q / m) + m + ld + (np.linalg.slogdet(XV)[1] if reml else 0))
        return ll, b, XV, q / m
    f = lambda u: -solve(np.exp(u))[0]
    grid = np.linspace(-9, 7, 33)
    u0 = grid[np.argmin([f(u) for u in grid])]
    u = optimize.minimize_scalar(f, bounds=(u0 - 0.6, u0 + 0.6), method="bounded", options={"xatol": 1e-8}).x
    lam = np.exp(u) if -f(u) > solve(0.0)[0] else 0.0
    o = Fit()
    o.ll, o.beta, XV, o.s2 = solve(lam)
    o.cov = o.s2 * np.linalg.inv(XV)
    o.t = o.beta / np.sqrt(np.diag(o.cov))
    o.sb2 = lam * o.s2
    return o


def design(df, terms, order="number"):
    cols = [np.ones(len(df))]
    for t in terms:
        if t == "order" and order == "category":
            cols += [(df.order == 2).to_numpy(float), (df.order == 3).to_numpy(float)]
        else:
            cols.append(df[t].to_numpy(float))
    return np.column_stack(cols)


def test(df, y, terms, drop, order="number"):
    """Coefficient, t and likelihood ratio p of `drop` in y ~ terms + (1|subject)."""
    full, less = design(df, terms, order), design(df, [t for t in terms if t != drop], order)
    k = full.shape[1] - less.shape[1]
    a, b = lmm(df[y], full, df.subject, reml=False), lmm(df[y], less, df.subject, reml=False)
    r = lmm(df[y], full, df.subject)
    i = 1 + terms.index(drop) if k == 1 else None
    return {"beta": r.beta[i] if k == 1 else np.nan, "t": r.t[i] if k == 1 else np.nan,
            "p": float(stats.chi2.sf(max(2 * (a.ll - b.ll), 0), k)),
            "p_normal": float(2 * stats.norm.sf(abs(r.t[i]))) if k == 1 else np.nan}


# --- VOI time courses --------------------------------------------------------------------------------

def courses(runs, voi, lowpass=None, censor="enorm", outlier="run"):
    """Filtered VOI time course of every run, with excluded values as NaN. censor: O6, 'enorm' (a) or 'translation'
    (b). outlier: O5, 'run' (a), 'all' (b, over the subjects of a protocol), or None."""
    y = {}
    for k, r in runs.items():
        x = mp.bandpass(np.asarray(r["voi"][voi], float), mp.TR[k[1]], hi=lowpass)
        P = r["motion"]
        move = mp.displacement(P) if censor == "enorm" else np.r_[0, np.abs(np.diff(P[:, 3:], axis=0)).max(1)]
        x[move > 1] = np.nan
        y[k] = x
    if outlier == "run":
        for x in y.values():
            x[np.abs(x - np.nanmean(x)) > 3 * np.nanstd(x)] = np.nan
    elif outlier == "all":
        for mb in mp.MBS:
            a = np.concatenate([x for k, x in y.items() if k[1] == mb])
            for k, x in y.items():
                if k[1] == mb:
                    x[np.abs(x - np.nanmean(a)) > 3 * np.nanstd(a)] = np.nan
    return y


def epochs(x, ev, mb, start, stop):
    """Samples (trial, time) from start to stop (not included) seconds after each onset."""
    tr = mp.TR[mb]
    i = np.rint((ev.onset.to_numpy() - mp.DROP_S) / tr).astype(int)
    j = np.arange(int(np.ceil(start / tr)), int(np.ceil(stop / tr)))
    ij = i[:, None] + j[None]
    return np.where(ij < len(x), x[np.minimum(ij, len(x) - 1)], np.nan)


def _pair(E, a, b):
    """Two conditions of one run: means, and d by both readings of O2."""
    A, B = E[a], E[b]
    f = lambda x: np.sqrt((np.nanvar(x[0], ddof=1) + np.nanvar(x[1], ddof=1)) / 2)
    with np.errstate(all="ignore"):
        ta, tb = np.nanmean(A, 1), np.nanmean(B, 1)
    d = np.nanmean(A) - np.nanmean(B)
    return np.nanmean(A), np.nanmean(B), d, d / f((A, B)), (np.nanmean(ta) - np.nanmean(tb)) / f((ta, tb))


OUTCOME = {"a: +$5 minus +$0": (("+$5", None), ("+$0", None)), "b: hits only": (("+$5", 1), ("+$0", 1)),
           "c: +$5 hits minus misses": (("+$5", 1), ("+$5", 0))}       # O3


def summary(runs, ev, order, voi, **kw):
    """One row per run: condition means, their difference (the contrast of M6), and the per-run d, for the
    anticipation contrast and each reading of the outcome contrast."""
    rows = []
    for (s, mb), x in courses(runs, voi, **kw).items():
        e = ev[s, mb]
        row = {"subject": s, "mb": mb, "order": order[s, mb]}
        for name, (a, b) in {"ant": OUTCOME["a: +$5 minus +$0"], **OUTCOME}.items():
            E = epochs(x, e, mb, *WINDOW["ant" if name == "ant" else "out"])
            sel = [((e.trial_type == c) & ((e.hit == h) if h is not None else True)).to_numpy() for c, h in (a, b)]
            k = name.split(":")[0]
            row[k + "_hi"], row[k + "_lo"], row[k], row[k + "_d1"], row[k + "_d2"] = _pair(E, *sel)
        rows.append(row)
    return pd.DataFrame(rows).sort_values(["subject", "mb"]).reset_index(drop=True)


def group_d(df, c):
    """Cohen's d over subjects at each protocol, by both readings of O1."""
    out = {}
    for mb, q in df.groupby("mb"):
        hi, lo = q[c + "_hi"], q[c + "_lo"]
        out[mb] = ((hi.mean() - lo.mean()) / np.sqrt((hi.var() + lo.var()) / 2), (hi - lo).mean() / (hi - lo).std())
    return out


def mediate(df, m, y, rng, sims=3000, order="number"):
    """Causal mediation as in mediate() of the R package mediation with two linear mixed models: coefficients drawn
    from their normal approximation (quasi-Bayesian), a treatment step of one unit. Without an interaction the
    mediated effect of a draw is a*b and the direct effect is c'."""
    fm = lmm(df[m], design(df, ["mb_c", "order"], order), df.subject)
    fy = lmm(df[y], design(df, ["mb_c", m, "order"], order), df.subject)
    a = rng.multivariate_normal(fm.beta, fm.cov, sims)[:, 1]
    by = rng.multivariate_normal(fy.beta, fy.cov, sims)
    ac, de = a * by[:, 2], by[:, 1]
    p = lambda x: min(1.0, 2 * min((x > 0).mean(), (x < 0).mean()))
    return {"acme": ac.mean(), "lo": np.quantile(ac, 0.025), "hi": np.quantile(ac, 0.975), "p": p(ac),
            "ade": de.mean(), "ade_p": p(de), "total": (ac + de).mean(), "total_p": p(ac + de),
            "share": 100 * np.median(ac / (ac + de))}


# --- group maps (M9) ----------------------------------------------------------------------------------

def group_contrast(runs, name, mb, mask):
    """Paired t over subjects of MBx minus MB1 at each voxel, as Z. 3dANOVA2 tests a contrast of a fixed factor with
    subjects random by the contrast's own variance, which is the paired t test."""
    subs = sorted({k[0] for k in runs})
    d = np.stack([runs[s, mb]["maps"][name] - runs[s, 1]["maps"][name] for s in subs])[:, mask]
    t = d.mean(0) / (d.std(0, ddof=1) / np.sqrt(len(d)))
    z = np.full(mask.shape, np.nan)
    z[mask] = mp.t_to_z(t, len(d) - 1)
    return z


def clusters(z, brain, thr, size):
    """Voxels below -thr in clusters of at least `size` sharing faces."""
    v = np.zeros(brain.shape, bool)
    v[brain] = np.nan_to_num(z) < -thr
    lab, n = ndimage.label(v)
    keep = np.isin(lab, 1 + np.flatnonzero(ndimage.sum(v, lab, np.arange(1, n + 1)) >= size))
    return keep[brain]


def voi_map_values(runs, name, sel):
    return pd.DataFrame([{"subject": k[0], "mb": k[1], "v": np.nanmean(r["maps"][name][sel])} for k, r in runs.items()])


def combos(**kw):
    return [dict(zip(kw, v)) for v in itertools.product(*kw.values())]
E
cat > /tmp/claude/w/ex.py <<'E'
import sys,pickle,glob,warnings;warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp,midstats as ms,numpy as np,pandas as pd
pd.set_option('display.width',220);pd.set_option('display.max_columns',50)
b=pickle.load(open('/tmp/claude/w/runs/base.pkl','rb'));at,ev=b['at'],b['ev'];S=[f'sub-{i:02d}' for i in range(1,13)]
runs={(s,m):pickle.load(open(f'/tmp/claude/w/runs/{s}_{m}.pkl','rb')) for s in S for m in mp.MBS}
listed={(s,1):pickle.load(open(f'/tmp/claude/w/runs/{s}_1_listed.pkl','rb')) for s in S}
mo=dict(zip(S,['481','148','814','148','481','814','148','814','148','814','148','481']))
order={(s,m):mo[s].index(str(m))+1 for s in S for m in mp.MBS}
if __name__=='__main__':
    T=['mb','order']
    for v in ('nacc','nacc_p50','ains','v1','m1'):
        for kw in ms.combos(censor=['enorm'],outlier=['run','all']):
            d=ms.summary(runs,ev,order,v,**kw);g=ms.group_d(d,'ant')
            print(v,kw['outlier'],{k:np.round(x,2).tolist() for k,x in g.items()},{k:round(x,4) for k,x in ms.test(d,'ant',T,'mb').items()},'cat p',round(ms.test(d,'ant',T,'mb','category')['p'],3),'14:',round(ms.test(d[d.mb!=8],'ant',T,'mb')['p'],3),'18:',round(ms.test(d[d.mb!=4],'ant',T,'mb')['p'],3),'order',{k:round(x,3) for k,x in ms.test(d,'ant',T,'order').items()})
            print('   ',d.groupby('mb')[['ant_hi','ant_lo']].agg(['mean','std']).round(3).values.tolist())
    for c in 'abc':
        d=ms.summary(runs,ev,order,'mpfc');g=ms.group_d(d,c);print('mpfc',c,{k:np.round(x,2).tolist() for k,x in g.items()},{k:round(x,4) for k,x in ms.test(d,c,T,'mb').items()},d.groupby('mb')[[c+'_hi',c+'_lo']].agg(['mean','std']).round(3).values.tolist())
    sel=at['voi']['nacc'][at['brain']]
    d=ms.summary(runs,ev,order,'nacc');d['mb_c']=d.mb-d.mb.mean()
    for nm in ('first100_tsnrd','first100_tsnr','whole_tsnrd','down_tsnrd','down_tsnr','first100_all_tsnrd'):
        q=ms.voi_map_values(runs,nm,sel).sort_values(['subject','mb']).reset_index(drop=True);d['m']=q.v/100;d['m']-=d.m.mean()
        print(nm,q.groupby('mb').v.mean().round(1).tolist(),end=' ')
        for dd in ('ant_d1','ant_d2'):
            print(dd,'tot',round(ms.test(d,dd,['mb_c','order'],'mb_c')['t'],2),'a',round(ms.test(d,'m',['mb_c','order'],'mb_c')['t'],2),'b',{k:round(x,3) for k,x in ms.test(d,dd,['m','order'],'m').items()},'dir',{k:round(x,3) for k,x in ms.test(d,dd,['mb_c','m','order'],'mb_c').items()},{k:round(float(x),3) for k,x in ms.mediate(d,'m',dd,np.random.default_rng(1)).items()})
    osf=pd.read_csv('/tmp/claude/w/dl/tcsum.csv');osf['subject']=osf.subject.str.replace('sub','sub-')
    for v,o in (('nacc','nacc'),('ains','anteriorinsula'),('v1','v1'),('m1','motorcortexL'),('mpfc','mpfc_8mm')):
        d=ms.summary(runs,ev,order,v);q=d.merge(osf[osf.voi==o],on=['subject','mb'],suffixes=('','_o'));print(v,'corr with OSF',[round(np.corrcoef(q[a],q[b])[0,1],3) for a,b in (('ant_hi','gainant_mean'),('ant_lo','nongainant_mean'),('c_hi','gainhit_mean'),('c_lo','gainmiss_mean'),('ant_d1','gvnant_d'))])
    sn=pd.read_csv('/tmp/claude/w/dl/snr.csv');sn['subject']=sn.subject.str.replace('sub','sub-');sn=sn[sn.voi=='nacc']
    for a,bb in (('first100_mean','mean'),('first100_sdd','sd_detrend'),('first100_sd','sd'),('first100_tsnrd','mean/sd_detrend'),('whole_tsnrd','mean/sd_detrend')):
        q=ms.voi_map_values(runs,a,sel).merge(sn,on=['subject','mb']);print(a,bb,np.corrcoef(q.v,q[bb])[0,1].round(3),q.groupby('mb')[['v',bb]].mean().round(1).values.tolist())
E
cd /tmp/claude/w; v/bin/python ex.py
```

```
nacc run {1: [2.91, 2.03], 4: [1.93, 1.85], 8: [2.1, 1.67]} {'beta': np.float64(-0.0128), 't': np.float64(-2.2859), 'p': 0.0237, 'p_normal': 0.0223} cat p 0.022 14: 0.279 18: 0.033 order {'beta': np.float64(-0.0), 't': np.float64(-0.02), 'p': 0.983, 'p_normal': 0.984}
    [[0.233, 0.093, -0.025, 0.084], [0.262, 0.133, 0.052, 0.077], [0.221, 0.097, 0.054, 0.057]]
nacc all {1: [2.9, 1.93], 4: [1.99, 1.89], 8: [2.15, 1.66]} {'beta': np.float64(-0.0127), 't': np.float64(-2.2429), 'p': 0.0262, 'p_normal': 0.0249} cat p 0.022 14: 0.272 18: 0.031 order {'beta': np.float64(0.002), 't': np.float64(0.122), 'p': 0.899, 'p_normal': 0.903}
    [[0.237, 0.096, -0.025, 0.084], [0.262, 0.131, 0.051, 0.074], [0.224, 0.098, 0.052, 0.057]]
nacc_p50 run {1: [2.92, 2.04], 4: [1.94, 1.83], 8: [2.23, 1.74]} {'beta': np.float64(-0.0122), 't': np.float64(-2.111), 'p': 0.0354, 'p_normal': 0.0348} cat p 0.033 14: 0.25 18: 0.043 order {'beta': np.float64(-0.001), 't': np.float64(-0.05), 'p': 0.958, 'p_normal': 0.96}
    [[0.236, 0.094, -0.025, 0.085], [0.263, 0.131, 0.054, 0.076], [0.227, 0.094, 0.053, 0.057]]
nacc_p50 all {1: [2.91, 1.94], 4: [2.01, 1.91], 8: [2.19, 1.73]} {'beta': np.float64(-0.0123), 't': np.float64(-2.157), 'p': 0.0319, 'p_normal': 0.031} cat p 0.028 14: 0.228 18: 0.037 order {'beta': np.float64(0.001), 't': np.float64(0.059), 'p': 0.951, 'p_normal': 0.953}
    [[0.24, 0.097, -0.025, 0.085], [0.262, 0.129, 0.053, 0.072], [0.229, 0.099, 0.051, 0.059]]
ains run {1: [2.06, 1.18], 4: [2.01, 1.3], 8: [2.08, 1.49]} {'beta': np.float64(-0.0066), 't': np.float64(-1.2249), 'p': 0.2083, 'p_normal': 0.2206} cat p 0.203 14: 0.511 18: 0.171 order {'beta': np.float64(0.035), 't': np.float64(1.854), 'p': 0.062, 'p_normal': 0.064}
    [[0.191, 0.097, 0.01, 0.078], [0.212, 0.106, 0.048, 0.046], [0.21, 0.076, 0.067, 0.06]]
ains all {1: [2.05, 1.18], 4: [2.15, 1.38], 8: [2.14, 1.53]} {'beta': np.float64(-0.007), 't': np.float64(-1.4561), 'p': 0.1373, 'p_normal': 0.1454} cat p 0.127 14: 0.399
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/tc.py <<'E'
from ex import *
t=pd.read_csv('/tmp/claude/w/dl/tc.csv');print(t.head(5).to_string());print(t.voi.unique(),t.subject.unique(),len(t));print(t.groupby('mb').time.agg(['min','max','nunique']),sorted(t[t.mb==1].time.unique())[:12],sorted(t[t.mb==4].time.unique())[:8],t.groupby('mb').tr.agg(['min','max']))
ids=["cc210223","db210304","js210308","mj210309","jr210310","hj210311","dp210312","sp210311","sw210315","mz210315","ms210317","ds210322"]
names={'v1':'v1','nacc':'nacc','m1':'motorcortexL','ains':'anteriorinsula','mpfc':'mpfc_8mm'}
t=t[t.subject.isin(ids)]
for v,o in names.items():
    y=ms.courses(runs,v)
    for mb in (1,4,8):
        mine={s:np.nanmean(ms.epochs(y[s,mb],ev[s,mb],mb,0,16)[(ev[s,mb].trial_type=='+$5').values],0) for s in S}
        q=t[(t.voi==o)&(t.mb==mb)&(t.trialtype==6)].groupby(['subject','time']).BOLD.mean().unstack()
        M=np.array([[np.corrcoef(mine[s][:min(len(mine[s]),q.shape[1])],q.loc[i].values[:len(mine[s])])[0,1] for i in ids] for s in S])
        best=M.argmax(1);
        def lag(a,b):
            L=range(-6,7) if mb>1 else range(-2,3);n=min(len(a),len(b));r=[np.corrcoef(a[max(0,l):n+min(0,l)],b[max(0,-l):n-max(0,l)])[0,1] for l in L];k=int(np.argmax(r));return list(L)[k]*mp.TR[mb],round(r[k],2)
        print(v,mb,'match order',best.tolist(),'r own',M.diagonal().round(2).tolist(),'lag(s)',[lag(mine[s],q.loc[i].values) for s,i in zip(S,ids)])
        print('   grand mine',np.mean([mine[s] for s in S],0)[::1 if mb==1 else 4].round(2).tolist(),'osf',q.mean().values[::1 if mb==1 else 4].round(2).tolist()[:9])
E
cd /tmp/claude/w; curl -sL https://osf.io/download/dkbrz/ -o dl/tc.csv; v/bin/python tc.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd /tmp/claude/w; sed -i 's/^ids=.*/ids=[f"sub{i:02d}" for i in range(1,13)]/' tc.py; sed -i "s/^t=t\[t.subject.isin(ids)\]/print(t.groupby(['voi','mb']).subject.nunique().unstack());t=t[t.subject.isin(ids)]/" tc.py; sed -i "s/^    for mb in (1,4,8):/    for mb in (1,4,8):\n        if len(t[(t.voi==o)\&(t.mb==mb)].subject.unique())<12: print(v,mb,'missing'); continue/" tc.py; v/bin/python tc.py | tail -n +12
```

```
min   max  nunique
mb                    
1   0.0  18.0       10
4   0.0  19.5       40
8   0.0  19.5       40 [np.float64(0.0), np.float64(2.0), np.float64(4.0), np.float64(6.0), np.float64(8.0), np.float64(10.0), np.float64(12.0), np.float64(14.0), np.float64(16.0), np.float64(18.0)] [np.float64(0.0), np.float64(0.5), np.float64(1.0), np.float64(1.5), np.float64(2.0), np.float64(2.5), np.float64(3.0), np.float64(3.5)]     min  max
mb          
1     1   10
4     1   40
8     1   40
mb                  1   4   8
voi                          
anteriorcingulate  18  18  18
anteriorinsula     18  18  18
csf                18  18  18
motorcortexL       18  18  18
mpfc               18  18  18
mpfc_8mm           18  18  18
nacc               18  18  18
v1                 18  18  18
wm                 18  18  18
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/rt.py <<'E'
from ex import *
t=pd.read_csv('/tmp/claude/w/dl/tc.csv',low_memory=False)
q=t[(t.voi=='nacc')&(t.tr==1)].copy()
print(len(q),q.groupby(['subject','mb']).size().unique())
osf=pd.read_csv('/tmp/claude/w/dl/tcsum.csv').drop_duplicates(['subject','mb']).set_index(['subject','mb']).order
R={k:g.sort_values('trial') for k,g in q.groupby(['subject','mb'])}
for (s,m),e in sorted(ev.items()):
    a=e.sort_values('trial');hits=[]
    for (o,n),g in R.items():
        if len(g)!=72: print('len',o,n,len(g));continue
        rt=pd.to_numeric(g.rt,errors='coerce').fillna(-1).values;mine=a.response_time.values
        same=(np.abs(rt-mine)<1e-4)&(mine>0);hits.append((int(same.sum()),int((g.hit.values==a.hit.values).sum()),o,int(n)))
    hits.sort(reverse=True);b0=hits[0]
    print(s,m,'n hits',int((a.response_time>0).sum()),'best',b0,'second',hits[1][:2],'| mb_order pos',order[s,m],'OSF order',osf.get((b0[2],b0[3])))
E
cd /tmp/claude/w; v/bin/python rt.py; v/bin/python - <<'E'
import pandas as pd
t=pd.read_csv('/tmp/claude/w/dl/tc.csv',low_memory=False);print(t.iloc[-1].to_dict());q=t[(t.voi=='v1')&(t.subject=='sub09')&(t.mb==1)&(t.tr==1)];print(q.cue_value.unique(),q.trialtype.value_counts().to_dict(), q.total.head().tolist())
E
```

```
3885 [72 69]
len sub12 8 69
sub-01 1 n hits 47 best (47, 72, 'sub01', 1) second (2, 46) | mb_order pos 3 OSF order 3
len sub12 8 69
sub-01 4 n hits 45 best (45, 72, 'sub01', 4) second (1, 44) | mb_order pos 1 OSF order 1
len sub12 8 69
sub-01 8 n hits 40 best (40, 72, 'sub01', 8) second (1, 50) | mb_order pos 2 OSF order 2
len sub12 8 69
sub-02 1 n hits 44 best (44, 72, 'sub02', 1) second (1, 47) | mb_order pos 1 OSF order 1
len sub12 8 69
sub-02 4 n hits 42 best (42, 72, 'sub02', 4) second (1, 31) | mb_order pos 2 OSF order 2
len sub12 8 69
sub-02 8 n hits 43 best (43, 72, 'sub02', 8) second (1, 45) | mb_order pos 3 OSF order 3
len sub12 8 69
sub-03 1 n hits 43 best (43, 72, 'sub03', 1) second (1, 51) | mb_order pos 2 OSF order 2
len sub12 8 69
sub-03 4 n hits 42 best (42, 72, 'sub03', 4) second (1, 54) | mb_order pos 3 OSF order 3
len sub12 8 69
sub-03 8 n hits 39 best (39, 72, 'sub03', 8) second (1, 55) | mb_order pos 1 OSF order 1
len sub12 8 69
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/pos.py <<'E'
import os;os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1'
import sys,json;sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp,numpy as np,nibabel as nib
from multiprocessing import get_context
def f(s):
    F=mp.snapshot();V={}
    for m in mp.MBS:
        d,h=mp.stream_bold(F[mp.bold_name(s,m)]['urls'][0]);k=int(12/mp.TR[m]);w=int(40/mp.TR[m]);a=h.get_best_affine()
        V[m,'start']=(d[k:k+w].mean(0).transpose(2,1,0),a);V[m,'end']=(d[-w:].mean(0).transpose(2,1,0),a);del d
    c=np.array([[0,0,0],[50,0,0],[-50,0,0],[0,50,0],[0,-50,0],[0,0,50.]])
    out={}
    for a in mp.MBS:
        for b in mp.MBS:
            if a!=b:
                (x,xa),(y,ya)=V[a,'end'],V[b,'start'];M=mp.register(x,xa,y,ya,'Rigid')
                out[a,b]=float(np.sqrt(((nib.affines.apply_affine(M,c)-c)**2).sum(1).mean()))
    return s,out
if __name__=='__main__':
    L=dict(zip([f'sub-{i:02d}' for i in range(1,13)],['481','148','814','148','481','814','148','814','148','814','148','481']))
    with get_context('spawn').Pool(4) as P:
        for s,o in P.imap(f,sorted(L)):
            cost={q:o[int(q[0]),int(q[1])]+o[int(q[1]),int(q[2])] for q in ('148','481','814')}
            print(s,'listed',L[s],'best',min(cost,key=cost.get),{k:round(v,2) for k,v in cost.items()},{k:round(v,2) for k,v in o.items()},flush=True)
E
cd /tmp/claude/w; v/bin/python pos.py & 
cd /tmp/claude/w; cp ex.py ex0.py; python3 - <<'E'
s=open('/tmp/claude/w/ex.py').read()
s=s.replace("'148','814','148','814','148','481']","'148','814','814','148','148','481']")
s=s.replace("osf['subject']=osf.subject.str.replace('sub','sub-')","osf['subject']=osf.subject.map(MAP)").replace("sn['subject']=sn.subject.str.replace('sub','sub-')","sn['subject']=sn.subject.map(MAP)")
s=s.replace("mo=dict(","MAP={f'sub{i:02d}':f'sub-{i:02d}' for i in range(1,13)}|{'sub10':'sub-08','sub08':'sub-09','sub09':'sub-10'}\nmo=dict(")
open('/tmp/claude/w/ex.py','w').write(s)
E
v/bin/python ex.py; wait
```

```
nacc run {1: [2.91, 2.03], 4: [1.93, 1.85], 8: [2.1, 1.67]} {'beta': np.float64(-0.0136), 't': np.float64(-2.4772), 'p': 0.0151, 'p_normal': 0.0132} cat p 0.017 14: 0.243 18: 0.005 order {'beta': np.float64(0.021), 't': np.float64(1.084), 'p': 0.264, 'p_normal': 0.278}
    [[0.233, 0.093, -0.025, 0.084], [0.262, 0.133, 0.052, 0.077], [0.221, 0.097, 0.054, 0.057]]
nacc all {1: [2.9, 1.93], 4: [1.99, 1.89], 8: [2.15, 1.66]} {'beta': np.float64(-0.0134), 't': np.float64(-2.4429), 'p': 0.0164, 'p_normal': 0.0146} cat p 0.018 14: 0.232 18: 0.004 order {'beta': np.float64(0.023), 't': np.float64(1.205), 'p': 0.216, 'p_normal': 0.228}
    [[0.237, 0.096, -0.025, 0.084], [0.262, 0.131, 0.051, 0.074], [0.224, 0.098, 0.052, 0.057]]
nacc_p50 run {1: [2.92, 2.04], 4: [1.94, 1.83], 8: [2.23, 1.74]} {'beta': np.float64(-0.0129), 't': np.float64(-2.2869), 'p': 0.0237, 'p_normal': 0.0222} cat p 0.026 14: 0.218 18: 0.008 order {'beta': np.float64(0.02), 't': np.float64(1.018), 'p': 0.293, 'p_normal': 0.309}
    [[0.236, 0.094, -0.025, 0.085], [0.263, 0.131, 0.054, 0.076], [0.227, 0.094, 0.053, 0.057]]
nacc_p50 all {1: [2.91, 1.94], 4: [2.01, 1.91], 8: [2.19, 1.73]} {'beta': np.float64(-0.013), 't': np.float64(-2.3489), 'p': 0.0205, 'p_normal': 0.0188} cat p 0.022 14: 0.195 18: 0.006 order {'beta': np.float64(0.022), 't': np.float64(1.145), 'p': 0.238, 'p_normal': 0.252}
    [[0.24, 0.097, -0.025, 0.085], [0.262, 0.129, 0.053, 0.072], [0.229, 0.099, 0.051, 0.059]]
ains run {1: [2.06, 1.18], 4: [2.01, 1.3], 8: [2.08, 1.49]} {'beta': np.float64(-0.0067), 't': np.float64(-1.2445), 'p': 0.2013, 'p_normal': 0.2133} cat p 0.221 14: 0.486 18: 0.094 order {'beta': np.float64(0.037), 't': np.float64(1.955), 'p': 0.05, 'p_normal': 0.051}
    [[0.191, 0.097, 0.01, 0.078], [0.212, 0.106, 0.048, 0.046], [0.21, 0.076, 0.067, 0.06]]
ains all {1: [2.05, 1.18], 4: [2.15, 1.38], 8: [2.14, 1.53]} {'beta': np.float64(-0.007), 't': np.float64(-1.4675), 'p': 0.1344, 'p_normal': 0.1422} cat p 0.147 14: 0.3
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/ex2.py <<'E'
from ex import *
import zlib
from scipy import signal
osf=pd.read_csv('/tmp/claude/w/dl/tcsum.csv');osf['ant']=osf.gainant_mean-osf.nongainant_mean;osf['c']=osf.gainhit_mean-osf.gainmiss_mean
T=['mb','order']
for v,c in (('nacc','ant'),('anteriorinsula','ant'),('v1','ant'),('motorcortexL','ant'),('mpfc_8mm','c')):
    q=osf[osf.voi==v];print('OSF',v,{k:round(x,4) for k,x in ms.test(q,c,T,'mb').items()},'order',{k:round(x,3) for k,x in ms.test(q,c,T,'order').items()})
sn=pd.read_csv('/tmp/claude/w/dl/snr.csv');q=osf[osf.voi=='nacc'].merge(sn[sn.voi=='nacc'],on=['subject','mb']);q['mb_c']=q.mb-q.mb.mean();q['m']=q['mean/sd_detrend']/100;q['m']-=q.m.mean()
print('OSF med',ms.test(q,'gvnant_d',['mb_c','order'],'mb_c'),ms.test(q,'m',['mb_c','order'],'mb_c'),ms.test(q,'gvnant_d',['m','order'],'m'),ms.mediate(q,'m','gvnant_d',np.random.default_rng(0)))
# fig3b
print('fig3b')
for v,c in (('nacc','ant'),('ains','ant'),('v1','ant'),('m1','ant'),('mpfc','a'),('mpfc','b'),('mpfc','c')):
    for mb in mp.MBS:
        d=ms.summary(runs,ev,order,v);d=d[d.mb==mb];L=pd.concat([d.assign(value=d[c+'_hi'],cond=1),d.assign(value=d[c+'_lo'],cond=-1)]);r=ms.test(L,'value',['cond','order'],'cond');print(v,c,mb,round(r['beta'],3),round(r['t'],2),'%.2g'%r['p'],end=' | ')
    print()
# filter
for y in ('ant','d1'):
  for cod in 'ab':
    for v in mp.VOIS:
        c='ant' if v!='mpfc' else 'a'
        D=pd.concat([ms.summary(runs,ev,order,v,lowpass=f).assign(f=(f or 0) if cod=='a' else i) for i,f in enumerate((None,.25,.2,.15))]);D['y']=D[c if y=='ant' else c+'_d1'];D['x']=D.mb*D.f
        o=[ms.test(D,'y',['mb','f','x'],k) for k in ('mb','f','x')];print('filt',y,cod,v,[(round(r['t'],2),round(r['p_normal'],3)) for r in o],'no-int',[(round(r['t'],2),round(r['p_normal'],3)) for r in [ms.test(D,'y',['mb','f'],k) for k in ('mb','f')]])
# periodogram
for v in ('nacc','ains','mpfc'):
  for mb in (4,8):
    X=np.array([runs[s,mb]['voi'][v] for s in S]);f,p=signal.periodogram(mp.bandpass(X.T.astype(float),.5).T,2.0);k=f>.2;m=p.mean(0);fw,pw=signal.welch(mp.bandpass(X.T.astype(float),.5).T,2.0,nperseg=256);kw=fw>.2
    print('per',v,mb,'mean peak',f[k][m[k].argmax()].round(3),'welch',fw[kw][pw.mean(0)[kw].argmax()].round(3),'single',np.sort(f[k][p[:,k].argmax(1)]).round(2),'welch single',np.sort(fw[kw][pw[:,kw].argmax(1)]).round(2), 'pw by band',[float(m[(f>=a)&(f<a+.1)].mean().round(4)) for a in np.arange(0,1,.1)])
# maps
cov=np.all([r['covered'] for r in runs.values()],0);br=at['brain'];V={k:m[br]&cov for k,m in at['voi'].items()};print('cov',cov.sum(),len(cov),{k:(int(v.sum()),int(at['voi'][k].sum())) for k,v in V.items()})
def pw(nm,sel):
    d=ms.voi_map_values(runs,nm,sel);d['order']=[order[a,b] for a,b in zip(d.subject,d.mb)];return d.groupby('mb').v.mean().round(3).tolist(),[(round(ms.test(d[d.mb!=o],'v',T,'mb')['t'],2),float('%.2g'%ms.test(d[d.mb!=o],'v',T,'mb')['p'])) for o in (8,4)]
for nm in ('first100_mean','first100_sd','first100_tsnr','first100_tsnrd','down_tsnr','down_tsnrd','coef','z','resid_sd','se'):
    print(nm,'brain',pw(nm,cov),'nacc',pw(nm,V['nacc']))
    for mb in (4,8):
        z=ms.group_contrast(runs,nm,mb,cov);print('   ',mb,'brain lower',(z[cov]<-2.576).mean().round(3),'higher',(z[cov]>2.576).mean().round(3),{k:((z[v]<-2.576).mean().round(2),(z[v]>2.576).mean().round(2),(z[v]<-3.29).mean().round(2)) for k,v in V.items()})
for nm in ('z','coef'):
    for mb in (4,8):
        z=ms.group_contrast(runs,nm,mb,cov);c=ms.clusters(z,br,2.576,4);print('clusters',nm,mb,c.sum(),{k:int((c&v).sum()) for k,v in V.items()})
# seeds
sel=V['nacc'];d=ms.summary(runs,ev,order,'nacc');d['mb_c']=d.mb-d.mb.mean()
for cl,nm in (('fig5-acme','first100_tsnrd'),('figs5-downsampled-mediation','down_tsnrd'),('figs5-downsampled-mediation','down_tsnr')):
    q=ms.voi_map_values(runs,nm,sel).sort_values(['subject','mb']).reset_index(drop=True);d['m']=q.v/100;d['m']-=d.m.mean();s0=zlib.crc32(f'srirangarajan-2021/{cl}'.encode())
    for k in range(5):print(cl,nm,k,{a:round(float(b),4) for a,b in ms.mediate(d,'m','ant_d1',np.random.default_rng(s0+1000*k)).items()})
E
cd /tmp/claude/w; date -u; time v/bin/python ex2.py
```

```
Fri Jan  1 01:12:00 UTC 2027
OSF nacc {'beta': np.float64(-0.0148), 't': np.float64(-2.9986), 'p': 0.0041, 'p_normal': 0.0027} order {'beta': np.float64(0.027), 't': np.float64(1.586), 'p': 0.107, 'p_normal': 0.113}
OSF anteriorinsula {'beta': np.float64(-0.0045), 't': np.float64(-0.9958), 'p': 0.3037, 'p_normal': 0.3194} order {'beta': np.float64(0.039), 't': np.float64(2.441), 'p': 0.016, 'p_normal': 0.015}
OSF v1 {'beta': np.float64(-0.0155), 't': np.float64(-1.8199), 'p': 0.0666, 'p_normal': 0.0688} order {'beta': np.float64(0.039), 't': np.float64(1.299), 'p': 0.183, 'p_normal': 0.194}
OSF motorcortexL {'beta': np.float64(-0.0081), 't': np.float64(-1.0832), 'p': 0.2641, 'p_normal': 0.2787} order {'beta': np.float64(0.026), 't': np.float64(0.988), 'p': 0.307, 'p_normal': 0.323}
OSF mpfc_8mm {'beta': np.float64(-0.0042), 't': np.float64(-0.3674), 'p': 0.7014, 'p_normal': 0.7133} order {'beta': np.float64(0.004), 't': np.float64(0.088), 'p': 0.927, 'p_normal': 0.93}
OSF med {'beta': np.float64(-0.05144624669388922), 't': np.float64(-3.251766962095335), 'p': 0.0021471126671460164, 'p_normal': 0.0011469001358868944} {'beta': np.float64(-0.1559202981153626), 't': np.float64(-7.4786179702427775), 'p': 6.576492383986927e-09, 'p_normal': 7.510826114552633e-14} {'beta': np.float64(0.31784793375100634), 't': np.float64(4.247086942267943), 'p': 0.00011105868926356348, 'p_normal': 2.1656793540790093e-05} {'acme': np.float64(-0.04622756280266863), 'lo': np.float64(-0.09116724196334085), 'hi': np.float64(-0.008178423953449653), 'p': np.float64(0.018666666666666668), 'ade': np.float64(-0.005320962179497777), 'ade_p': np.float64(0.82), 'total': np.float64(-0.05154852498216642), 'total_p': np.float64(0.0006666666666666666), 'share': np.float64(89.29158408276155)}
fig3b
nacc ant 1 0.129 7.08 6.3e-08 | nacc ant 4 0.105 6.41 9.2e-06 | nacc ant 8 0.084 5.79 5.3e-06 | 
ains ant 1 0.091 4.95 1.7e-05 | ains ant 4 0.082 4.84 2.2e-05 | ains ant 8 0.072 5.18 1.3e-05 | 
v1 ant 1 0.11 4.63 
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/def.py <<'E'
import pandas as pd,numpy as np
t=pd.read_csv('/tmp/claude/w/dl/tc.csv',low_memory=False,usecols=['subject','mb','trial','trialtype','hit','voi','tr','time','BOLD']);o=pd.read_csv('/tmp/claude/w/dl/tcsum.csv')
t=t[t.subject.str.startswith('sub')]
k=t.groupby(['subject','mb','voi']).trial.nunique();full=set(k[k==72].index)
for nm,w in (('[6,10)',lambda x:(x>=6)&(x<10)),('[6,10]',lambda x:(x>=6)&(x<=10)),('[4,8)',lambda x:(x>=4)&(x<8)),('(5.5,9.5)',lambda x:(x>5.5)&(x<9.5))):
    q=t[w(t.time)&t.trialtype.isin([4,6])];g=q.groupby(['subject','mb','voi','trialtype']).BOLD.agg(['mean','std']).unstack()
    tr=q.groupby(['subject','mb','voi','trialtype','trial']).BOLD.mean().groupby(level=[0,1,2,3]).std().unstack()
    m=o.set_index(['subject','mb','voi']).join(pd.DataFrame({'hi':g['mean'][6],'lo':g['mean'][4],'shi':g['std'][6],'slo':g['std'][4],'thi':tr[6]}));m=m[[i in full for i in m.index]]
    print(nm,len(m),'max|d| mean hi',(m.hi-m.gainant_mean).abs().max(),'lo',(m.lo-m.nongainant_mean).abs().max(),'sd single',(m.shi-m.gainant_sd).abs().max(),'sd trial means',(m.thi-m.gainant_sd).abs().max())
for nm,w in (('[12,14)',lambda x:(x>=12)&(x<14)),('[12,14]',lambda x:(x>=12)&(x<=14))):
    q=t[w(t.time)&(t.trialtype==6)];g=q.groupby(['subject','mb','voi','hit']).BOLD.mean().unstack();m=o.set_index(['subject','mb','voi']).join(g.rename(columns={0:'miss',1:'hit'}));m=m[[i in full for i in m.index]];print(nm,(m.hit-m.gainhit_mean).abs().max(),(m.miss-m.gainmiss_mean).abs().max())
    q=t[w(t.time)&t.trialtype.isin([1,2,3,4,5,6])]
o['d']=(o.gainant_mean-o.nongainant_mean)/np.sqrt((o.gainant_sd**2+o.nongainant_sd**2)/2);print('d formula err',(o.d-o.gvnant_d).abs().describe()[['50%','max']].tolist())
e=pd.read_csv('/tmp/claude/w/dl/es.csv')
for v in ('nacc','v1'):
    for mb in (1,4,8):
        q=o[(o.voi==v)&(o.mb==mb)];a,b=q.gainant_mean,q.nongainant_mean;r=e[(e.voi==v)&(e.mb==mb)&(e.contrast=='gvnant')].iloc[0];D=a-b
        print(v,mb,r.d.round(3),'a',((a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2)).round(3),'b',(D.mean()/D.std()).round(3),'sem_d',round(r.sem_d,4),'sem per-run d',(q.gvnant_d.std()/12**.5).round(4))
print('NaN share of samples by mb',t.groupby('mb').BOLD.apply(lambda x:x.isna().mean()).round(4).to_dict())
q=t[(t.voi=='nacc')];print('max |x|/sd per run',q.groupby(['subject','mb']).BOLD.apply(lambda x:x.abs().max()/x.std()).round(2).unstack().to_string())
E
cd /tmp/claude/w; v/bin/python def.py
```

```
[6,10) 315 max|d| mean hi 4.891666666699416e-07 lo 5.083333333276039e-07 sd single 5.368882449729995e-09 sd trial means 0.6529081345936725
[6,10] 315 max|d| mean hi 0.29840482714285715 lo 0.1675356412857143 sd single 0.15556560821466386 sd trial means 0.6985087814626616
[4,8) 315 max|d| mean hi 0.8707659917916666 lo 0.6612704621666666 sd single 0.26018134206593746 sd trial means 0.7710551098091978
(5.5,9.5) 315 max|d| mean hi 0.07599802080952367 lo 0.06835379609523809 sd single 0.04634095908071856 sd trial means 0.6822329416155306
[12,14) 7.13888888937233e-08 3.8392857143432994e-07
[12,14] 0.31088642871428573 0.435345625
d formula err [1.0085442203600081e-09, 2.579100457061889e-06]
nacc 1 1.983 a 1.983 b 1.587 sem_d 0.1105 sem per-run d 0.1105
nacc 4 1.77 a 1.77 b 1.598 sem_d 0.0802 sem per-run d 0.0802
nacc 8 1.211 a 1.211 b 1.148 sem_d 0.0548 sem per-run d 0.0548
v1 1 1.97 a 1.97 b 1.108 sem_d 0.1924 sem per-run d 0.1924
v1 4 1.83 a 1.83 b 1.229 sem_d 0.1921 sem per-run d 0.1921
v1 8 1.567 a 1.567 b 1.226 sem_d 0.1139 sem per-run d 0.1139
NaN share of samples by mb {1: 0.0067, 4: 0.0064, 8: 0.0064}
max |x|/sd per run mb          1     4     8
subject                  
sub01    2.81  3.07  3.11
sub02    2.63  2.94  2.96
sub03    3.03  3.03  3.02
sub04    2.67  2.86  3.05
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/srirangarajan-2021/meta.py <<'E'
"""The meta-analysis of Srirangarajan et al. (2021): Table 2 of the paper, read from PubMed Central, and the tests its
text and Table 3 report. These claims use no data of ds003858.

Fixed effects regression of effect size on standard error is Egger's test as `regtest(model="FE")` of the R package
metafor does it (Methods, Meta-analysis): weights 1/SE^2, z from the known variances. The mixed effects variant adds a
between-study variance estimated by REML.
"""

import re
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd
from scipy import optimize, stats

import midprep as mp

PMC = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8626533"
COLS = ["study", "year", "age", "n", "brand", "field", "band", "mb", "fwhm", "voxdim", "voxel", "flip",
        "ant", "ant_se", "ant_voi", "out", "out_se", "out_voi"]
OSF_META = "https://osf.io/download/m5whe/?version=2"


def _tidy(t):
    t.columns = COLS
    t = t.map(lambda x: re.sub(r"\s+", " ", str(x)).strip() if pd.notna(x) else "")
    for c in ("year", "n", "field", "mb", "fwhm", "voxel", "flip", "ant", "ant_se", "out", "out_se"):
        t[c] = pd.to_numeric(t[c].replace("", np.nan))
    t["band"] = t.band.str.lower()
    return t


def table2():
    root = ET.fromstring(mp.get(PMC))
    for w in root.iter("table-wrap"):
        rows = [["".join(c.itertext()) for c in r if c.tag in ("td", "th")] for r in w.iter("tr")]
        if rows and len(rows[0]) == len(COLS):
            return _tidy(pd.DataFrame([r + [""] * (len(COLS) - len(r)) for r in rows[1:]]))
    raise ValueError("Table 2 not found")


def osf_table():
    import io
    return _tidy(pd.read_csv(io.BytesIO(mp.get(OSF_META)), encoding="utf-8-sig"))


def weighted_mean(d, se):
    w = 1 / se ** 2
    return float((w * d).sum() / w.sum())


def egger(d, se, mixed=False):
    d, se = np.asarray(d, float), np.asarray(se, float)
    X = np.column_stack([np.ones(len(d)), se])
    def fit(tau2):
        w = 1 / (se ** 2 + tau2)
        A = X.T @ (w[:, None] * X)
        b = np.linalg.solve(A, X.T @ (w * d))
        r = d - X @ b
        return b, np.linalg.inv(A), -0.5 * (-np.log(w).sum() + np.linalg.slogdet(A)[1] + (w * r * r).sum())
    tau2 = optimize.minimize_scalar(lambda u: -fit(u)[2], bounds=(0, 10), method="bounded").x if mixed else 0.0
    b, C, _ = fit(tau2)
    return {"slope": b[1], "se": C[1, 1] ** 0.5, "z": b[1] / C[1, 1] ** 0.5}


def regression(x, y):
    r = stats.linregress(x, y)
    return r.rvalue, r.slope / r.stderr, r.pvalue
E
cat > /tmp/claude/w/mt.py <<'E'
import sys;sys.path.insert(0,'entries/srirangarajan-2021')
import meta,numpy as np,pandas as pd
from scipy import stats
import statsmodels.formula.api as smf,statsmodels.api as sm
T=meta.table2();O=meta.osf_table();print(T.shape,O.shape);print(T.tail(10).to_string())
for c in meta.COLS:
    a,b=T[c].values,O[c].values
    d=[i for i in range(44) if not (a[i]==b[i] or (isinstance(a[i],float) and (np.isnan(a[i]) and np.isnan(b[i]) or abs(a[i]-b[i])<1e-3)))]
    if d: print('differs',c,[(T.study[i],a[i],b[i]) for i in d][:6])
for nm,t in (('T2',T),('OSF',O)):
    s,m=t[t.band=='single-band'],t[t.band=='multi-band'];print(nm,len(s),len(m),meta.weighted_mean(s.ant,s.ant_se),meta.weighted_mean(m.ant,m.ant_se),stats.ttest_ind(s.ant,m.ant))
    o=s[s.out.notna()];print('mpfc',len(o),meta.weighted_mean(o.out,o.out_se),meta.weighted_mean(*(lambda q:(q.out,q.out_se))(o[o.out_voi.str.contains('MPFC')])),m.out.dropna().tolist(),o.out_voi.tolist())
    for mx in (0,1):
        a,b=meta.egger(s.ant,s.ant_se,mx),meta.egger(m.ant,m.ant_se,mx);print('egger',mx,a,b,'dz',b['z']-a['z'],'slope z',(b['slope']-a['slope'])/np.hypot(a['se'],b['se']))
    print('brand',stats.f_oneway(*[g.ant for _,g in t.groupby('brand')]),t.groupby('brand').ant.mean().to_dict());print('field',stats.ttest_ind(t.ant[t.field==1.5],t.ant[t.field==3]),t.groupby('field').ant.mean().to_dict())
    print('age',stats.ttest_ind(t.ant[t.age=='Adults'],t.ant[t.age=='Adolescents']),t.groupby('age').ant.agg(['mean','sem','size']).to_dict())
    for c in ('year','n','flip','voxel'): print(c,meta.regression(t[c],t.ant))
    f=smf.ols('ant ~ C(age,Sum)*C(band,Sum)+year+n+flip',t).fit();print(sm.stats.anova_lm(f,typ=3).round(4).to_string())
    print('mbf',stats.pearsonr(m.mb,m.ant),stats.spearmanr(m.mb,m.ant))
E
cd /tmp/claude/w; v/bin/python mt.py
```

```
(44, 18) (44, 18)
                        study  year          age     n    brand  field         band  mb  fwhm                 voxdim     voxel  flip       ant    ant_se  ant_voi       out    out_se out_voi
34                 Yau et al.  2012       Adults    20       GE    3.0  single-band   1   6.0     3.12 × 3.12 × 3.12  30.37133    90  4.271721  0.223607       VS       NaN       NaN        
35              Wimmer et al.  2016       Adults    29  Siemens    3.0   multi-band   2   6.0              2 × 2 × 2   8.00000    60  2.180063  0.185695       VS       NaN       NaN        
36           McGonigle et al.  2017       Adults    43  Siemens    3.0   multi-band   2   6.0  3.516 × 3.516 × 3.516  43.46569    80  1.781183  0.152499     NAcc       NaN       NaN        
37             Dhingra et al.  2020       Adults    54  Siemens    3.0   multi-band   3   8.0              3 × 3 × 3  27.00000    62  1.273735  0.136083       VS       NaN       NaN        
38               Green et al.  2019       Adults    14  Siemens    3.0   multi-band   3   4.0        1.5 × 1.5 × 1.5   3.37500    80  1.689828  0.185695  Caudate       NaN       NaN        
39           Demidenko et al.  2020  Adolescents   104       GE    3.0   multi-band   6   5.0        2.4 × 2.4 × 2.4  13.82400    52  1.103569  0.098058     NAcc  0.441261  0.098058    MPFC
40           Demidenko et al.  2021  Adolescents   104       GE    3.0   multi-band   6   5.0        2.4 × 2.4 × 2.4  13.82400    52  1.517407  0.098058     NAcc       NaN       NaN        
41               Huang et al.  2019  Adolescents    29  Siemens    3.0   multi-band   6   6.0        2.4 × 2.4 × 2.4  13.82400    77  1.455851  0.185695       VS       NaN       NaN        
42  Pornpattananangkul et al.  2020  Adolescents  2222  Siemens    3.0   multi-band   6   2.0        2.4 × 2.4 × 2.4  13.82400    52  0.476596  0.021214     NAcc       NaN       NaN        
43             Welborn et al.  2020       Adults    36  Siemens    3.0   multi-ban
[... 46 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/ef771de405f96a688fb9c6d38fdf6533/dataviz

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
date -u; python3 - <<'E'
import json
c=json.load(open('schemas/claims.schema.json'));print(json.dumps(c['properties']['claims']['items'] if 'items' in c['properties']['claims'] else c,indent=0)[:5000])
a=json.load(open('schemas/attempt.schema.json'));print(json.dumps(a,indent=0)[:14000])
E
grep -l "kind: link" claims/*.yaml | head -3; ls questions | head -3; sed -n 400,520p tools/entry.py
```

```
Fri Jan  1 01:13:17 UTC 2027
{
"type": "object",
"additionalProperties": false,
"required": [
"id",
"statement",
"source"
],
"properties": {
"id": {
"description": "Stable within the file, e.g. fig2b.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"statement": {
"description": "The finding in one or two sentences, in words. Not a copy of the figure.",
"type": "string",
"minLength": 1
},
[... 867 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A14 "categorical" /tmp/claude-1001/bundled-skills/2.1.354/ef771de405f96a688fb9c6d38fdf6533/dataviz/references/palette.md | head -50; grep -n -i "ink\|surface\|diverging" /tmp/claude-1001/bundled-skills/2.1.354/ef771de405f96a688fb9c6d38fdf6533/dataviz/references/palette.md | head -20; grep -n -B2 -A22 "kind: link" claims/aerts-2018.yaml | head -50; tail -30 attempts/fouke-2025-01.yaml | head -5; cat questions/README.md | head -20
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
22-  /* ...only the roles this chart uses */
23-}
24-@media (prefers-color-scheme: dark) {
25-  :root:where(:not([data-theme="light"])) .viz-root {
26-    color-scheme: dark;
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
31-  }
32-}
33-:root[data-theme="dark"] .viz-root {
34-  color-scheme: dark;
35-  --surface-1:      #191919;
--
47:## Categorical palette
48-
49-Both modes are selected. The dark column is the same eight hues stepped for the
50-dark surface, not a separate palette:
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/srirangarajan-2021/midprep.py <<'E'


# --- checks of the metadata against the data -----------------------------------------------------------

def slice_order_check(S, offsets, tr):
    """Mean correlation between neighbouring slices' average signals after undoing the slice times, with the list as
    given and reversed. Breathing and slow drifts reach neighbouring slices together, so the right order gives the
    higher correlation. TR 0.5 s: slices 1 and 3 apart, 0.15 to 0.45 Hz. TR 2 s: slices 12 apart, 0.02 to 0.12 Hz,
    as there reversing the list moves distant slices most."""
    from scipy import signal
    lo, hi, gaps = (0.15, 0.45, (1, 3)) if tr < 1 else (0.02, 0.12, (12,))
    ok = np.flatnonzero(np.isfinite(S).all(0))
    X = S[:, ok] / S[:, ok].mean(0) - 1
    X = signal.sosfiltfilt(signal.butter(3, [lo * 2 * tr, hi * 2 * tr], "band", output="sos"), X, axis=0)
    f, gap, out = np.fft.rfftfreq(len(X)), np.abs(ok[:, None] - ok[None]), {}
    for name, o in (("as listed", np.asarray(offsets)), ("reversed", np.asarray(offsets)[::-1])):
        Y = np.fft.irfft(np.fft.rfft(X, axis=0) * np.exp(-2j * np.pi * f[:, None] * o[ok] / tr), len(X), axis=0)
        out[name] = float(np.corrcoef(Y.T)[np.isin(gap, gaps)].mean())
    return out


def slice_means(files, sub, mb):
    """Average signal of the bright voxels of every slice of a run, after the first 12 s, and the slice axis."""
    d, hdr = stream_bold(files[bold_name(sub, mb)]["urls"][0])
    d = d[int(DROP_S / TR[mb]):]
    m = d[50:60].mean(0)
    keep = m > 0.3 * np.percentile(m, 98)
    S = np.stack([d[:, z][:, k].mean(1) if k.sum() > 50 else np.full(len(d), np.nan) for z, k in enumerate(keep)], 1)
    return S, "".join(nib.aff2axcodes(hdr.get_best_affine()))


def task_lag(x, ev, tr, shifts=np.arange(-10, 10.5, 0.5)):
    """Shift (s) of the events that best predicts a visual time course: cue, target and outcome as seen on the
    screen, convolved with the haemodynamic response. 0 when images and events share a clock."""
    dt, n = 0.1, len(x)
    tt = np.arange(0, 20, dt)
    h = tt ** 8.6 * np.exp(-tt / 0.547)
    r = []
    for s in shifts:
        u = np.zeros(int(n * tr / dt) + 1)
        for o in ev.onset.to_numpy() - DROP_S + s:
            for a, b in ((0, 2), (4, 4.5), (6, 8)):
                u[max(0, int(round((o + a) / dt))):max(0, int(round((o + b) / dt)))] = 1
        p = bandpass(np.convolve(u, h)[np.round(np.arange(n) * tr / dt).astype(int)], tr)
        r.append(np.corrcoef(p, x)[0, 1])
    return float(shifts[int(np.argmax(r))]), float(np.max(r))
E
cat >> entries/srirangarajan-2021/meta.py <<'E'


# --- the authors' published tables of the original data (osf.io/pef8g, folder data) -------------------------

OSF = {"courses": "https://osf.io/download/dkbrz/?version=2",      # trials and VOI time courses, 18 subjects
       "summary": "https://osf.io/download/bdmgk/?version=2",      # per run condition means, SDs and d
       "group": "https://osf.io/download/rxqmy/?version=2",        # group d of Figure 3A
       "snr": "https://osf.io/download/n9d8s/?version=2"}          # per run TSNR
OSF_VOI = {"nacc": "nacc", "ains": "anteriorinsula", "v1": "v1", "m1": "motorcortexL", "mpfc": "mpfc_8mm"}


def osf(name, **kw):
    import io
    return pd.read_csv(io.BytesIO(mp.get(OSF[name])), low_memory=False, **kw)


def osf_trials():
    """The VOI time courses, with the columns the checks use."""
    t = osf("courses", usecols=["subject", "mb", "trial", "trialtype", "rt", "hit", "voi", "tr", "time", "BOLD"])
    return t[t.subject.str.startswith("sub")]


def match_subjects(ev, trials):
    """For every run of the dataset, the run of the authors' table with the most identical response times."""
    q = trials[(trials.voi == "nacc") & (trials.tr == 1)]
    theirs = {k: g.set_index("trial") for k, g in q.groupby(["subject", "mb"])}
    rows = []
    for (s, mb), e in sorted(ev.items()):
        rt = e.set_index("trial").response_time
        n = {k: int(((pd.to_numeric(g.rt, errors="coerce") - rt).abs() < 1e-4)[rt > 0].sum()) for k, g in theirs.items()}
        top = sorted(n, key=n.get, reverse=True)
        rows.append({"subject": s, "mb": mb, "hits": int((rt > 0).sum()), "osf_subject": top[0][0], "osf_mb": int(top[0][1]),
                     "same_rt": n[top[0]], "next_best": n[top[1]]})
    return pd.DataFrame(rows)
E
python3 - <<'E'
p='claims/srirangarajan-2021.yaml'
s=open(p).read()
new='''- id: link-osf-subjects
  kind: link
  statement: The runs of the dataset are the runs in the trial table the authors published on OSF, and
    each dataset subject can be matched to one subject there.
  source: Open practices and data/code availability
  quote: All data and analysis code are publicly available via the Open Science Framework
  data: with_inputs
  criterion: A check of the dataset for the registry, not a finding of the paper, added by the author
    of attempt srirangarajan-2021-01. Each run is matched to the run of
    timecourses_N18_long_woOutlier.csv (osf.io/pef8g) with the most identical response times (to 0.1
    ms). Reproduced when the three runs of every subject match one OSF subject at the same multi-band
    factor with every response time equal; partially reproduced when that holds for at least nine
    subjects. The scan order of each matched subject is then compared with mb_order of
    participants.tsv.
'''
i=s.index('\nchecks:\n')+1
open(p,'w').write(s[:i]+new+s[i:])
E
git diff --stat; python tools/claims_check.py --help 2>&1 | head -5
```

```
claims/srirangarajan-2021.yaml | 14 ++++++++++++++
 1 file changed, 14 insertions(+)
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/build.py <<'PYEOF'
"""Builds the notebook from cells; RES and texts in res.py"""
import nbformat as nbf,sys,re,hashlib
sys.path.insert(0,'/tmp/claude/w')
C=[]
def md(s): C.append(('md',s.strip('\n'),[]))
def code(s,*tags): C.append(('code',s.strip('\n'),list(tags)))
import yaml
claims={c['id']:c for c in yaml.safe_load(open('claims/srirangarajan-2021.yaml'))['claims']}
from res import HEADER,RES,SUMMARY,NOTES
def claim(i,intro=''):
    c=claims[i];q=c.get('quote') or c.get('inferred')
    md(f"### {i}\n\n**Claim.** {' '.join(c['statement'].split())}\n\n> {' '.join(q.split())}\n>\n> ({' '.join(c['source'].split())})"+('\n\n'+intro if intro else ''))
def res(i): md(RES.get(i,'**Result: TODO**'))

md(HEADER)
code('''
import json
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import signal, stats

import meta
import midprep as mp
import midstats as ms

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c", "font.size": 9})
COLOR = {1: "#257de0", 4: "#f47230", 8: "#00b894"}      # one colour per protocol, in every figure
KEY = "srirangarajan-2021"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 13)]
NAMES = {"nacc": "NAcc", "mpfc": "MPFC", "ains": "AIns", "v1": "V1", "m1": "left M1"}

started = time.time()
files = mp.snapshot()
ev = mp.all_events(files, SUBJECTS)
sidecars = {mb: json.loads(mp.get(files[f"task-MID_run-{mb}_bold.json"]["urls"][0])) for mb in mp.MBS}
people = mp.table(files, "participants.tsv")
at = mp.atlases()
print(f"{mp.DATASET} snapshot {mp.VERSION}: {len(files)} files; metadata, events and atlases read in {time.time() - started:.0f} s")
''')
code('''
started = time.time()
runs, listed = mp.process_all(files, at, sidecars, ev, SUBJECTS)
print(f"{len(runs)} runs preprocessed in {(time.time() - started) / 60:.1f} min; "
      f"largest worker {max(r['info']['peak_gb'] for r in runs.values()):.1f} GB")
''')
md(NOTES['check'])
code('''
print("Checksums (id) of the files read:")
print("\\n".join(f"  {n}  {f['id']}" for n, f in sorted(files.items()) if n.endswith((".nii.gz", ".tsv", ".json"))))
old = mp.snapshot("1.0.0")
print("\\nFiles of 1.0.1 that differ from 1.0.0:", sorted(n for n in files if n not in old or old[n]["id"] != files[n]["id"]),
      "; only in 1.0.0:", sorted(set(old) - set(files)))
ids = [f["id"] for n, f in files.items() if n.endswith(".nii.gz")]
print("Images:", len(ids), "; distinct checksums:", len(set(ids)))
''')
code('''
print(people.to_string(index=False))
info = pd.DataFrame([{"subject": s, "mb": mb, "shape": r["info"]["shape"], "voxel_mm": round(r["info"]["zooms"][0], 2),
                      "TR_header": r["info"]["tr_header"], "TR_sidecar": r["info"]["tr_sidecar"],
                      "slices_sidecar": r["info"]["n_slices_sidecar"], "axes": r["info"]["axes"],
                      "length_s": r["info"]["shape"][3] * r["info"]["tr_header"]} for (s, mb), r in sorted(runs.items())])
print("\\nRuns per protocol, by shape and axes as stored:")
print(info.groupby(["mb", "shape", "voxel_mm", "TR_header", "TR_sidecar", "slices_sidecar", "length_s", "axes"]).size().to_string())
print("\\nFlip angles:", {mb: sidecars[mb]["FlipAngle"] for mb in mp.MBS}, "; echo time:", {mb: sidecars[mb]["EchoTime"] for mb in mp.MBS})
e = pd.concat([x.assign(subject=s, mb=mb) for (s, mb), x in ev.items()])
print("\\nTrials per run:", e.groupby(["subject", "mb"]).size().unique(), "; per condition and run:",
      e.groupby(["subject", "mb", "trial_type"]).size().unique())
print("First onset", e.groupby(["subject", "mb"]).onset.min().round(2).unique(), "s; last", e.groupby(["subject", "mb"]).onset.max().round(2).unique(),
      "s; largest distance of an onset from a whole second", round((e.onset - e.onset.round()).abs().max(), 3), "s")
print("Duration equals ITI + 4 s in every trial:", bool((e.duration == e.iti + 4).all()),
      "; spacing of onsets is 8 s + ITI to within", round(max((x.onset.diff() - (x.iti.shift() + 8)).abs().max() for x in ev.values()), 3), "s")
print("Trial order is the same in all runs:", all((x.trial_type.to_numpy() == ev["sub-01", 1].trial_type.to_numpy()).all() for x in ev.values()))
print(f"Hits: {e.hit.mean():.3f} of trials; per run {e.groupby(['subject', 'mb']).hit.mean().min():.2f} to {e.groupby(['subject', 'mb']).hit.mean().max():.2f}; "
      f"lowest per condition and run {e.groupby(['subject', 'mb', 'trial_type']).hit.mean().min():.2f}")
print("Hits with no response time, or misses with one:", int(((e.hit == 1) != (e.response_time > 0)).sum()),
      "; hits slower than the target:", int(((e.hit == 1) & (e.response_time > e.target_s)).sum()))
''', "sanity")
code('''
rows = []
for (s, mb), r in sorted(runs.items()):
    D = mp.displacement(r["motion"])
    v1 = mp.bandpass(r["voi"]["v1"].astype(float), mp.TR[mb])
    lag, rr = mp.task_lag(v1, ev[s, mb], mp.TR[mb])
    rows.append({"subject": s, "mb": mb, "max_shift_mm": np.abs(r["motion"][:, 3:] - r["motion"][0, 3:]).max(), "max_step": D.max(),
                 "steps_over_1": int((D > 1).sum()), "pct_over_1": 100 * (D > 1).mean(), "grid_covered": r["covered"].mean(),
                 "v1_voxels": r["info"]["nvox_v1"], "best_lag_s": lag, "r_at_lag": rr, "VOI_signal_sd": np.std(v1)})
qc = pd.DataFrame(rows)
print(qc.round(3).to_string(index=False))
print("\\nEvent shift that best predicts V1: median", qc.best_lag_s.median(), "s, range", qc.best_lag_s.min(), "to", qc.best_lag_s.max(), "s")
print("Voxels of the 3.4 mm grid in each VOI:", {k: int(v.sum()) for k, v in at["voi"].items()}, "; in the brain:", int(at["brain"].sum()))
covered = np.all([r["covered"] for r in runs.values()], axis=0)
VOX_IN = {k: m[at["brain"]] & covered for k, m in at["voi"].items()}
print("Brain voxels covered by all 36 runs:", int(covered.sum()), "; VOI voxels among them:", {k: int(v.sum()) for k, v in VOX_IN.items()})
X = np.stack([r["voi"]["v1"][::(4 if k[1] > 1 else 1)][:430] for k, r in sorted(runs.items())])
c = np.corrcoef(X) - np.eye(36)
print("Largest correlation between the V1 time courses of two runs:", round(c.max(), 3), "(a run deposited twice would give 1)")
''', "sanity")
code('''
# Registration: the mean image of each subject's MB1 run on the MNI grid, with the template's brain edge and the NAcc VOI.
fig, ax = plt.subplots(3, 13, figsize=(13, 3.3))
shape, g = mp.mni_grid()
vol = lambda x: (lambda a: (a.__setitem__(at["brain"], np.nan_to_num(x)), a)[1])(np.zeros(shape))
z = int(round((-10 - g[2, 3]) / mp.VOX))
for i, mb in enumerate(mp.MBS):
    for j, s in enumerate([None] + SUBJECTS):
        im = at["t1_grid"] * at["brain"] if s is None else vol(runs[s, mb]["epi_grid"])
        ax[i, j].imshow(im[:, :, z].T, origin="lower", cmap="gray")
        ax[i, j].contour(at["voi"]["nacc"][:, :, z].T, [0.5], colors="#f47230", linewidths=0.8)
        ax[i, j].axis("off")
        if i == 0:
            ax[i, j].set_title(s or "template", fontsize=7)
    ax[i, 0].text(-0.1, 0.5, f"MB{mb}", transform=ax[i, 0].transAxes, ha="right", va="center")
fig.suptitle("Mean image of each run in MNI space at z = -10 mm, NAcc outlined", fontsize=9)
plt.show()
tpl = at["t1_grid"][at["brain"]]
r = {k: np.corrcoef(v["epi_grid"][covered], runs[k[0], 1]["epi_grid"][covered])[0, 1] for k, v in runs.items() if k[1] > 1}
print("Correlation of each multi-band mean image with the same subject's MB1 image, over the brain:", round(min(r.values()), 3), "to", round(max(r.values()), 3))
''', "sanity")
md(NOTES['after_check'])

md("### Problems found in the files")
code('''
# sub-10 run-1 writes the trial types differently, and its 24 $0 trials have no sign.
e = mp.table(files, "sub-10/func/sub-10_task-MID_run-1_events.tsv")
print("sub-10 run-1:", e.trial_type.value_counts().to_dict(), "; total_gain examples:", e.total_gain.iloc[[39, 45, 60]].tolist())
ref = mp.table(files, "sub-10/func/sub-10_task-MID_run-4_events.tsv")
print("sub-10 run-4:", ref.trial_type.value_counts().to_dict())
money, sign = e.trial_type.str.strip("()"), np.where(e.trial_type.str.startswith("("), "-", "+")
stake = money != "$0"
print("Amount equals that of run-4 in", int((money == ref.trial_type.str[1:]).sum()), "of 72 trials; sign in", int((sign == ref.trial_type.str[0])[stake].sum()), "of", int(stake.sum()), "trials with money at stake")
''', "finding-trial-labels")
code('''
# participants.tsv gives each subject's scan order. The authors' published trial table says who each subject is.
trials = meta.osf_trials()
link = meta.match_subjects(ev, trials)
theirs = meta.osf("summary")
order_osf = theirs.drop_duplicates(["subject", "mb"]).set_index(["subject", "mb"]).order
m = link.drop_duplicates("subject").set_index("subject").osf_subject
who = people.set_index("participant_id")
as_listed = {s: str(who.mb_order[s]) for s in SUBJECTS}
of_match = {s: "".join(str(mb) for mb in sorted(mp.MBS, key=lambda mb: order_osf[m[s], mb])) for s in SUBJECTS}
print(pd.DataFrame({"authors' subject with the same response times": m, "mb_order listed": as_listed, "order of that subject (authors)": of_match,
                    "differs": {s: as_listed[s] != of_match[s] for s in SUBJECTS}}).to_string())
''', "finding-scan-order")
code('''
# One SliceTiming list serves all subjects, but sub-01 is stored bottom to top (S) and the others top to bottom (I).
for s in ("sub-01", "sub-07"):
    S, axes = mp.slice_means(files, s, 4)
    print(s, "MB4, axes", axes, {k: round(v, 3) for k, v in mp.slice_order_check(S, sidecars[4]["SliceTiming"], 0.5).items()})
print("\\nAll runs (correlation between slices after undoing the slice times):")
t = pd.DataFrame([{"subject": s, "mb": mb, "axes": r["info"]["axes"], **mp.slice_order_check(r["info"]["slice_means"], sidecars[mb]["SliceTiming"], mp.TR[mb])}
                  for (s, mb), r in sorted(runs.items())])
t["better"] = np.where(t["as listed"] > t["reversed"], "as listed", "reversed")
print(t.round(3).to_string(index=False))
print("\\n", t.groupby(["mb", "axes", "better"]).size().to_string())
off = np.array(sidecars[1]["SliceTiming"])
print("\\nLargest error in a slice's time if the list is applied as stored: MB1", round(np.abs(off - off[::-1]).max(), 2), "s; MB4",
      round(np.abs(np.array(sidecars[4]["SliceTiming"]) - np.array(sidecars[4]["SliceTiming"])[::-1]).max(), 2), "s")
''', "finding-slice-timing")
md(NOTES['findings'])

md("## Link to the authors' published tables")
claim('link-osf-subjects')
code('''
print(link.to_string(index=False))
full = (link.same_rt == link.hits) & (link.osf_mb == link.mb)
one = link.groupby("subject").osf_subject.nunique() == 1
print("\\nRuns with every response time equal:", int(full.sum()), "of", len(link), "; subjects whose matched runs are all one OSF subject:", int((link[full].groupby("subject").osf_subject.nunique() == 1).sum()))
short = trials[(trials.voi == "motorcortexL") | (trials.voi == "nacc")].groupby(["subject", "mb"]).trial.nunique()
print("OSF runs with fewer than 72 trials in the table:", short[short < 72].to_dict())
''', "claim:link-osf-subjects")
res('link-osf-subjects')
md(NOTES['defs'])
code('''
# What the authors' tables fix: the windows, d per run (O2), group d (O1), the coding of order (O4), and a check of the tests here.
n = trials.groupby(["subject", "mb", "voi"]).trial.nunique()
whole = n[n == 72].index
pub = theirs.set_index(["subject", "mb", "voi"])
for name, lo, hi in (("6 <= t < 10", 6, 10), ("6 <= t <= 10", 6, 10.1), ("4 <= t < 8", 4, 8)):
    q = trials[(trials.time >= lo) & (trials.time < hi) & (trials.trialtype == 6)]
    q = q.groupby(["subject", "mb", "voi"]).BOLD.agg(["mean", "std"]).loc[whole]
    print(f"gain anticipation, window {name}: largest difference from the published mean {(q['mean'] - pub.gainant_mean[whole]).abs().max():.1e}, from the published SD (single samples) {(q['std'] - pub.gainant_sd[whole]).abs().max():.1e}")
q = trials[(trials.time >= 12) & (trials.time < 14) & (trials.trialtype == 6) & (trials.hit == 1)].groupby(["subject", "mb", "voi"]).BOLD.mean().loc[whole]
print(f"gain outcome, 12 <= t < 14: largest difference from the published mean of hits {(q - pub.gainhit_mean[whole]).abs().max():.1e}")
d = (theirs.gainant_mean - theirs.nongainant_mean) / np.sqrt((theirs.gainant_sd ** 2 + theirs.nongainant_sd ** 2) / 2)
print(f"gvnant_d is O2 reading (a): largest difference {(d - theirs.gvnant_d).abs().max():.1e}")
grp = meta.osf("group")
for mb in mp.MBS:
    q = theirs[(theirs.voi == "nacc") & (theirs.mb == mb)].rename(columns={"gainant_mean": "x_hi", "nongainant_mean": "x_lo"})
    a, b = ms.group_d(q, "x")[mb]
    print(f"group d of the NAcc at MB{mb}: published {grp[(grp.voi == 'nacc') & (grp.mb == mb) & (grp.contrast == 'gvnant')].d.iloc[0]:.3f}, O1 reading (a) {a:.3f}, (b) {b:.3f}")
print("order is coded", sorted(theirs.order.unique()))

print("\\nThe mixed models of this notebook on the authors' table, beside the values the paper prints:")
theirs["ant"], theirs["c"] = theirs.gainant_mean - theirs.nongainant_mean, theirs.gainhit_mean - theirs.gainmiss_mean
paper_t = {"nacc": "-3.00, p = 0.004", "mpfc": "-0.37, p = 0.70", "ains": "p > 0.05", "v1": "p > 0.05", "m1": "p > 0.05"}
for v, o in meta.OSF_VOI.items():
    q = theirs[theirs.voi == o]
    a, b = (ms.test(q, "c" if v == "mpfc" else "ant", ["mb", "order"], k) for k in ("mb", "order"))
    print(f"  {NAMES[v]:8s} multi-band t = {a['t']:.2f}, p = {a['p']:.3f} (paper {paper_t[v]}); order t = {b['t']:.2f}, p = {b['p']:.3f}")
q = theirs[theirs.voi == "nacc"].merge(meta.osf("snr").query("voi == 'nacc'"), on=["subject", "mb"])
q["mb_c"], q["m"] = q.mb - q.mb.mean(), q["mean/sd_detrend"] / 100 - (q["mean/sd_detrend"] / 100).mean()
print("  mediation: total t = %.2f, multi-band on TSNR t = %.2f, TSNR on d t = %.2f (paper -3.25, -7.48, 4.25); direct t = %.2f, p = %.2f" % (
    *(ms.test(q, *a)["t"] for a in (("gvnant_d", ["mb_c", "order"], "mb_c"), ("m", ["mb_c", "order"], "mb_c"), ("gvnant_d", ["m", "order"], "m"), ("gvnant_d", ["mb_c", "m", "order"], "mb_c"))),
    ms.test(q, "gvnant_d", ["mb_c", "m", "order"], "mb_c")["p"]))
''', "sanity")
md(NOTES['after_defs'])

md("## Direct comparison of the three protocols\n\n"+NOTES['direct'])
code('''
position = lambda o: {(s, mb): o[s].index(str(mb)) + 1 for s in SUBJECTS for mb in mp.MBS}
ORDER, ORDER_LISTED = position(of_match), position(as_listed)
T = ["mb", "order"]
first = {v: ms.summary(runs, ev, ORDER, v) for v in mp.VOIS}              # first reading of every open detail
def fmt(r):
    return f"t = {r['t']:6.2f}, p = {r['p']:.4f}"
def readings(voi, contrast, fits=("mb",), **extra):
    """The tests and d of one VOI under every combination of O4, O5, O6 (and O9 for the NAcc)."""
    rows = []
    for mask in ([voi, "nacc_p50"] if voi == "nacc" else [voi]):
        for kw in ms.combos(outlier=["run", "all"], censor=["enorm", "translation"]):
            df = ms.summary(runs, ev, ORDER, mask, **kw)
            d = ms.group_d(df, contrast)
            row = {"mask": mask, "O5": kw["outlier"], "O6": kw["censor"]}
            for k in fits:
                a = ms.test(df, contrast, T, k)
                row |= {f"t {k}": a["t"], f"p {k}": a["p"], f"p {k} (O4b)": ms.test(df, contrast, T, k, "category")["p"]}
            row |= {f"d{r} MB{mb}": d[mb][i] for i, r in enumerate("ab") for mb in mp.MBS}
            rows.append(row)
    return pd.DataFrame(rows).round(3)
def other_choices(voi, contrast):
    """The multi-band test with the scan order as participants.tsv lists it, and with the slice times as listed (MB1)."""
    a = ms.test(ms.summary(runs, ev, ORDER_LISTED, voi), contrast, T, "mb")
    b = ms.test(ms.summary({**runs, **listed}, ev, ORDER, voi), contrast, T, "mb")
    print(f"  {NAMES[voi]}: scan order as listed in participants.tsv {fmt(a)}; MB1 slice times in stored order {fmt(b)}")
pub2 = theirs.assign(subject=theirs.subject.map({v: k for k, v in m.items()}))
print("Correlation over 36 runs of this notebook's values with the authors' published ones:")
for v, o in meta.OSF_VOI.items():
    q = first[v].merge(pub2[pub2.voi == o], on=["subject", "mb"], suffixes=("", "_o"))
    print(f"  {NAMES[v]:8s}", {a: round(np.corrcoef(q[a], q[b])[0, 1], 2) for a, b in (("ant_hi", "gainant_mean"), ("ant_lo", "nongainant_mean"), ("ant", "ant_o"), ("ant_d1", "gvnant_d"))},
          "; mean contrast here", q.groupby("mb").ant.mean().round(3).tolist(), ", published", q.groupby("mb").ant_o.mean().round(3).tolist())
out = {v: np.isnan(np.concatenate(list(ms.courses(runs, v).values()))).mean() for v in mp.VOIS}
print("Share of samples left out by the 1 mm and 3 SD rules:", {k: round(v, 4) for k, v in out.items()})
''', "sanity")

claim('fig3a-nacc-effect-size')
code('''
df = first["nacc"]
print("Contrast (+$5 minus +$0 anticipation, percent signal change) by subject:")
print(df.pivot(index="subject", columns="mb", values="ant").round(3).T.to_string())
print("\\nMultiband factor on the contrast:", fmt(ms.test(df, "ant", T, "mb")), "(paper t = -3.00, p = 0.004)")
for o, n in ((8, "MB1 with MB4"), (4, "MB1 with MB8")):
    print(f"  pairwise, {n}: {fmt(ms.test(df[df.mb != o], 'ant', T, 'mb'))}")
other_choices("nacc", "ant")
print("\\nEvery reading (da, db: group d by O1 a and b; paper 1.98, 1.77, 1.21 with tolerances 0.11, 0.08, 0.05):")
r = readings("nacc", "ant")
print(r.to_string(index=False))
''', "claim:fig3a-nacc-effect-size")
code('''
fig, ax = plt.subplots(1, 5, figsize=(12, 2.8), sharey=True)
top = 0
for a, v in zip(ax, mp.VOIS):
    c = "c" if v == "mpfc" else "ant"
    d = ms.group_d(first[v], c)
    for i, mb in enumerate(mp.MBS):
        a.bar(i, d[mb][0], width=0.6, color=COLOR[mb])
        a.text(i, max(d[mb][0], 0) + 0.05, f"{d[mb][0]:.2f}", ha="center", fontsize=8, color="#333333")
        p = grp[(grp.voi == meta.OSF_VOI[v]) & (grp.mb == mb) & (grp.contrast == ("gvnout" if v == "mpfc" else "gvnant"))].d.iloc[0]
        a.plot([i - 0.38, i + 0.38], [p, p], color="#111111", lw=1.5)
        top = max(top, d[mb][0], p)
    a.set_xticks(range(3), ["MB1", "MB4", "MB8"])
    a.set_title(NAMES[v] + (" (outcome, hit - miss)" if v == "mpfc" else " (anticipation)"), fontsize=9)
ax[0].set_ylabel("Cohen's d over 12 subjects")
fig.suptitle("Group effect size by protocol: bars, this notebook; black lines, the paper", y=1.04, fontsize=10)
plt.show()
print("Largest value plotted:", round(top, 2))
''')
res('fig3a-nacc-effect-size')

claim('fig3a-mpfc-effect-size')
code('''
df = first["mpfc"]
for name in ms.OUTCOME:
    c = name.split(":")[0]
    d = ms.group_d(df, c)
    print(f"O3 {name:28s} multi-band {fmt(ms.test(df, c, T, 'mb'))}; group d (a) {[round(d[mb][0], 2) for mb in mp.MBS]}, (b) {[round(d[mb][1], 2) for mb in mp.MBS]}; "
          f"condition means {df.groupby('mb')[[c + '_hi', c + '_lo']].mean().round(3).values.tolist()}")
print("(paper: t = -0.37, p = 0.70; d 1.44, 1.09, 0.88 with tolerances 0.13, 0.15, 0.18)")
other_choices("mpfc", "a")
print("\\nContrast O3 a by subject:\\n" + df.pivot(index="subject", columns="mb", values="a").round(3).T.to_string())
for c in "abc":
    print(f"\\nEvery reading, contrast O3 {c}:\\n" + readings("mpfc", c).to_string(index=False))
''', "claim:fig3a-mpfc-effect-size")
res('fig3a-mpfc-effect-size')

claim('fig3a-control-vois')
code('''
for v in ("ains", "v1", "m1"):
    df = first[v]
    d = ms.group_d(df, "ant")
    print(f"{NAMES[v]:8s} multi-band {fmt(ms.test(df, 'ant', T, 'mb'))}; group d (a) {[round(d[mb][0], 2) for mb in mp.MBS]}, (b) {[round(d[mb][1], 2) for mb in mp.MBS]}; mean contrast {df.groupby('mb').ant.mean().round(3).tolist()}")
    for o, n in ((8, "MB1 with MB4"), (4, "MB1 with MB8")):
        print(f"          pairwise, {n}: {fmt(ms.test(df[df.mb != o], 'ant', T, 'mb'))}")
    other_choices(v, "ant")
    print(readings(v, "ant").to_string(index=False))
    print("By subject:\\n" + df.pivot(index="subject", columns="mb", values="ant").round(3).T.to_string() + "\\n")
''', "claim:fig3a-control-vois")
res('fig3a-control-vois')

claim('order-effects')
code('''
rows = []
for kw in ms.combos(outlier=["run", "all"], censor=["enorm", "translation"]):
    for v in ("ains", "nacc", "mpfc", "v1", "m1"):
        df, c = ms.summary(runs, ev, ORDER, v, **kw), "a" if v == "mpfc" else "ant"
        a = ms.test(df, c, T, "order")
        rows.append({"O5": kw["outlier"], "O6": kw["censor"], "VOI": NAMES[v], "t": a["t"], "p (a) LRT": a["p"], "p (b) normal": a["p_normal"],
                     "p as category": ms.test(df, c, T, "order", "category")["p"]})
print("Scan order on the contrast (paper: AIns t = 2.44, p = 0.016; others below 1.26, p > 0.20):")
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\\nWith the scan order as participants.tsv lists it:")
for o in ("run", "all"):
    print(" O5", o, {NAMES[v]: fmt(ms.test(ms.summary(runs, ev, ORDER_LISTED, v, outlier=o), "a" if v == "mpfc" else "ant", T, "order")) for v in ("ains", "nacc", "mpfc", "v1", "m1")})
print("MPFC with the other outcome contrasts:", {c: fmt(ms.test(first["mpfc"], c, T, "order")) for c in "bc"})
''', "claim:order-effects")
res('order-effects')

claim('fig3b-single-band-responses')
code('''
rows = []
for v, c in (("nacc", "ant"), ("ains", "ant"), ("v1", "ant"), ("m1", "ant"), ("mpfc", "a"), ("mpfc", "b"), ("mpfc", "c")):
    for mb in mp.MBS:
        d = first[v][first[v].mb == mb]
        L = pd.concat([d.assign(value=d[c + "_hi"], condition=1), d.assign(value=d[c + "_lo"], condition=-1)])
        a = ms.test(L, "value", ["condition", "order"], "condition")
        rows.append({"VOI": NAMES[v] + ("" if v != "mpfc" else f" (O3 {c})"), "mb": mb, "gain": d[c + "_hi"].mean(), "other": d[c + "_lo"].mean(),
                     "subjects_higher": int((d[c] > 0).sum()), "t": a["t"], "p": a["p"]})
print(pd.DataFrame(rows).round(5).to_string(index=False))

fig, ax = plt.subplots(5, 3, figsize=(10, 10), sharex=True)
lim = {}
for i, v in enumerate(("m1", "mpfc", "nacc", "ains", "v1")):
    y = ms.courses(runs, v)
    for j, mb in enumerate(mp.MBS):
        a = ax[i, j]
        a.axvspan(*ms.WINDOW["out" if v == "mpfc" else "ant"], color="#eeeeee", lw=0)
        for cond, col, lab in (("+$5", COLOR[1], "+$5"), ("+$0", "#9c9c9c", "+$0")):
            E = np.array([np.nanmean(ms.epochs(y[s, mb], ev[s, mb], mb, 0, 18)[(ev[s, mb].trial_type == cond).to_numpy()], 0) for s in SUBJECTS])
            t, mu, se = np.arange(E.shape[1]) * mp.TR[mb], E.mean(0), E.std(0, ddof=1) / np.sqrt(12)
            a.fill_between(t, mu - se, mu + se, color=col, alpha=0.25, lw=0)
            a.plot(t, mu, color=col, lw=2, label=lab)
            lim[v, mb, cond] = (round((mu - se).min(), 2), round((mu + se).max(), 2))
        a.set_ylim(-0.6, 0.6)
        a.set_title(f"{NAMES[v]}, MB{mb}", fontsize=9)
ax[0, 0].legend(frameon=False, fontsize=8)
fig.supxlabel("Seconds after trial onset (shaded: the window used)")
fig.supylabel("Percent signal change")
plt.tight_layout()
plt.show()
print("Range of the plotted bands:", min(v[0] for v in lim.values()), "to", max(v[1] for v in lim.values()), "(axes -0.6 to 0.6)")
''', "claim:fig3b-single-band-responses")
res('fig3b-single-band-responses')

claim('tables2-nacc-activity')
code('''
want = np.array([0.19, 0.15, 0.12, -0.01, 0.01, 0.02])
tol = np.array([0.035, 0.026, 0.02, 0.023, 0.017, 0.026])
rows = []
for mask in ("nacc", "nacc_p50"):
    for kw in ms.combos(outlier=["run", "all"], censor=["enorm", "translation"]):
        q = ms.summary(runs, ev, ORDER, mask, **kw).groupby("mb")
        v = np.r_[q.ant_hi.mean(), q.ant_lo.mean()]
        rows.append({"mask": mask, "O5": kw["outlier"], "O6": kw["censor"], **{f"{c} MB{mb}": x for (c, mb), x in zip([(c, mb) for c in ("+$5", "+$0") for mb in mp.MBS], v)},
                     "within": int((np.abs(v - want) <= tol).sum())})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("paper", want, "tolerance", tol)
q = first["nacc"].groupby("mb")
print("SD over subjects: +$5", q.ant_hi.std().round(3).tolist(), ", +$0", q.ant_lo.std().round(3).tolist())
''', "claim:tables2-nacc-activity")
res('tables2-nacc-activity')

claim('figs1-high-frequency-peak')
code('''
fig, ax = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)
for a, mb in zip(ax, (4, 8)):
    X = mp.bandpass(np.stack([runs[s, mb]["voi"]["nacc"] for s in SUBJECTS], 1).astype(float), 0.5)
    f, p = signal.periodogram(X, 2.0, axis=0)
    fw, w = signal.welch(X, 2.0, nperseg=256, axis=0)
    k, kw = f > 0.2, fw > 0.2
    peaks = f[k][p[k].argmax(0)]
    print(f"MB{mb}: mean periodogram, highest power above 0.2 Hz at {f[k][p.mean(1)[k].argmax()]:.3f} Hz (Welch {fw[kw][w.mean(1)[kw].argmax()]:.3f}); "
          f"single subjects: {int(((peaks >= 0.7) & (peaks <= 1)).sum())} of 12 between 0.7 and 1 Hz")
    print("   peaks by subject:", dict(zip(SUBJECTS, peaks.round(2).tolist())))
    print("   mean power by 0.1 Hz band from 0:", [round(float(p[(f >= b) & (f < b + 0.1)].mean()), 3) for b in np.arange(0, 1, 0.1)])
    for v in ("ains", "mpfc"):
        q = signal.periodogram(mp.bandpass(np.stack([runs[s, mb]["voi"][v] for s in SUBJECTS], 1).astype(float), 0.5), 2.0, axis=0)[1].mean(1)
        print(f"   {NAMES[v]}: highest mean power above 0.2 Hz at {f[k][q[k].argmax()]:.3f} Hz")
    a.plot(fw, w.mean(1), color=COLOR[mb], lw=2)
    a.set_title(f"NAcc, MB{mb}, mean of 12 subjects (Welch)", fontsize=9)
    a.set_xlabel("Hz")
    print("   plotted range:", w.mean(1).min().round(3), "to", w.mean(1).max().round(3))
ax[0].set_ylabel("Power (%$^2$/Hz)")
plt.show()
''', "claim:figs1-high-frequency-peak")
res('figs1-high-frequency-peak')

claim('figs3-filtering-no-effect')
code('''
rows = []
for v in mp.VOIS:
    c = "a" if v == "mpfc" else "ant"
    D = pd.concat([ms.summary(runs, ev, ORDER, v, lowpass=hi).assign(hz=hi or 0.0, level=i) for i, hi in enumerate((None, 0.25, 0.20, 0.15))])
    for cod in ("hz", "level"):
        for y in (c, c + "_d1"):
            D["x"] = D.mb * D[cod]
            a = {k: ms.test(D, y, ["mb", cod, "x"], k) for k in ("mb", cod, "x")}
            b = ms.test(D, y, ["mb", cod], cod)
            rows.append({"VOI": NAMES[v], "filter coded": "(a) Hz" if cod == "hz" else "(b) level", "outcome": "(a) contrast" if y == c else "(b) d", "n": len(D),
                         "t mb": a["mb"]["t"], "p mb": a["mb"]["p_normal"], "t filter": a[cod]["t"], "p filter": a[cod]["p_normal"],
                         "p mb x filter": a["x"]["p_normal"], "p filter, no product": b["p_normal"]})
filt = pd.DataFrame(rows)
print(filt.sort_values(["filter coded", "outcome"]).round(4).to_string(index=False))
''', "claim:figs3-filtering-no-effect")
res('figs3-filtering-no-effect')
claim('figs3-scan-effect-persists')
code('''
q = filt.pivot_table(index=["filter coded", "outcome"], columns="VOI", values=["t mb", "p mb"]).round(4)
print(q.to_string())
print("\\nPaper (Figure S3B): NAcc t = -3.07, p = 0.002; V1 t = -2.66, p = 0.008; M1, MPFC and AIns p = 0.087, 0.287, 0.366")
''', "claim:figs3-scan-effect-persists")
res('figs3-scan-effect-persists')

md("### Maps of signal and noise\n\n"+NOTES['maps'])
code('''
def regional(name, sel):
    """A map's average over voxels, by protocol, and the pairwise form of M6."""
    d = ms.voi_map_values(runs, name, sel)
    d["order"] = [ORDER[k] for k in zip(d.subject, d.mb)]
    return d.groupby("mb").v.mean().round(3).tolist(), {mb: ms.test(d[d.mb.isin([1, mb])], "v", T, "mb") for mb in (4, 8)}
def shares(name, sign, thr=2.576):
    """Share of voxels with a significantly lower (-1) or higher (+1) value than at MB1, in the brain and each VOI."""
    rows = {}
    for mb in (4, 8):
        z = sign * ms.group_contrast(runs, name, mb, covered)
        rows[f"MB{mb} - MB1"] = {"brain": np.mean(z[covered] > thr), **{NAMES[v]: np.mean(z[VOX_IN[v]] > thr) for v in mp.VOIS}}
    return pd.DataFrame(rows).T
def show(name, title, vmax, sign=1, zmm=(-10, 0, 40)):
    fig, ax = plt.subplots(2, len(zmm), figsize=(7, 4.4))
    for i, mb in enumerate((4, 8)):
        z = vol(ms.group_contrast(runs, name, mb, covered))
        for a, h in zip(ax[i], zmm):
            k = int(round((h - g[2, 3]) / mp.VOX))
            im = a.imshow(np.where(at["brain"], z, np.nan)[:, :, k].T, origin="lower", cmap="RdBu_r", vmin=-vmax, vmax=vmax)
            a.contour(at["voi"]["nacc"][:, :, k].T, [0.5], colors="#111111", linewidths=0.8) if at["voi"]["nacc"][:, :, k].any() else None
            a.axis("off")
            a.set_title(f"MB{mb} - MB1, z = {h} mm", fontsize=8)
    fig.colorbar(im, ax=ax, label="Z", shrink=0.7)
    fig.suptitle(title, fontsize=10)
    plt.show()
    zz = np.concatenate([ms.group_contrast(runs, name, mb, covered)[covered] for mb in (4, 8)])
    print(f"Z from {zz.min():.1f} to {zz.max():.1f}; {100 * np.mean(np.abs(zz) > vmax):.1f}% of voxels beyond the colour scale")
''')
claim('fig4-mean-and-sd-lower')
code('''
for name, label in (("first100_mean", "mean"), ("first100_sd", "standard deviation"), ("first100_sdd", "standard deviation, detrended"),
                    ("first100_all_mean", "mean, O7 b"), ("first100_all_sd", "standard deviation, O7 b")):
    m_, t_ = regional(name, covered)
    s_ = shares(name, -1)["brain"]
    print(f"{label:30s} brain average MB1, 4, 8: {m_}; " + "; ".join(f"MB{mb} {fmt(t_[mb])}" for mb in (4, 8)) + f"; share of voxels lower at p < 0.01: {s_.iloc[0]:.3f}, {s_.iloc[1]:.3f}")
''', "claim:fig4-mean-and-sd-lower")
res('fig4-mean-and-sd-lower')
def tsnr(i,names,title,key):
    claim(i)
    code(f'''
for name, label in {names}:
    m_, t_ = regional(name, VOX_IN["nacc"])
    print(f"{{label}}: NAcc average MB1, 4, 8: {{m_}}; " + "; ".join(f"MB{{mb}} {{fmt(t_[mb])}}" for mb in (4, 8)))
    for thr in (2.576, 3.291):
        print(f"  share of voxels significantly lower, |Z| > {{thr}}:\\n" + shares(name, -1, thr).round(3).to_string())
    print("  significantly higher, |Z| > 2.576:\\n" + shares(name, 1).round(3).to_string() + "\\n")
show("{key}", "{title}", 6)
''', "claim:"+i)
    res(i)
tsnr('fig4-tsnr-subcortical','(("first100_tsnr", "TSNR, first 100 volumes"), ("first100_tsnrd", "detrended"), ("first100_all_tsnr", "O7 b, first 100 volumes with the calibration volumes"))','TSNR of the first 100 volumes against MB1 (NAcc outlined)','first100_tsnr')
tsnr('figs4-downsampled-tsnr','(("down_tsnr", "TSNR of 2 s averages, whole run"), ("down_tsnrd", "detrended"))','TSNR of 2 s averages against MB1 (NAcc outlined)','down_tsnr')
claim('fig4-nacc-coefficient-not-lower')
code('''
for name, label in (("z", "Z maps (main)"), ("coef", "coefficients (variant)")):
    for mb in (4, 8):
        z = ms.group_contrast(runs, name, mb, covered)
        c = ms.clusters(z, at["brain"], 2.576, 4)
        print(f"{label}, MB{mb} - MB1: voxels lower at p < 0.01 in clusters of 4 or more: {int(c.sum())} in the brain, {int((c & VOX_IN['nacc']).sum())} in the NAcc; "
              f"lowest Z in the NAcc {z[VOX_IN['nacc']].min():.2f}")
    m_, t_ = regional(name, VOX_IN["nacc"])
    print(f"   NAcc average MB1, 4, 8: {m_}; " + "; ".join(f"MB{mb} {fmt(t_[mb])}" for mb in (4, 8)))
z1 = np.stack([runs[s, 1]["maps"]["z"] for s in SUBJECTS])[:, VOX_IN["nacc"]].mean(1)
print("NAcc mean Z at MB1 by subject:", z1.round(2).tolist())
ab = np.array([runs[s, mb]["ab"] for mb in mp.MBS for s in SUBJECTS]).reshape(3, 12, 3).mean(1)
print("Serial correlation, mean a, mean b, and share of voxels with a at the grid's limit of 0.8:", dict(zip(mp.MBS, ab.round(2).tolist())))
''', "claim:fig4-nacc-coefficient-not-lower")
res('fig4-nacc-coefficient-not-lower')
claim('fig4-residual-sd-larger')
code('''
for name, label in (("resid_sd", "(a) standard deviation of the residuals"), ("se", "(b) standard error of the coefficient")):
    m_, t_ = regional(name, VOX_IN["nacc"])
    print(f"{label}: NAcc average MB1, 4, 8: {m_}; " + "; ".join(f"MB{mb} {fmt(t_[mb])}" for mb in (4, 8)))
    print("  brain average:", regional(name, covered)[0])
    print("  share of voxels significantly larger at p < 0.01:\\n" + shares(name, 1).round(3).to_string() + "\\n")
show("resid_sd", "Standard deviation of the task model residuals against MB1 (NAcc outlined)", 6)
''', "claim:fig4-residual-sd-larger")
res('fig4-residual-sd-larger')

md("### Mediation by TSNR\n\n"+NOTES['med'])
code('''
def med_frame(tsnr, mask="nacc", order=None, **kw):
    """Per run d of the NAcc contrast and NAcc TSNR (over 100, centred), as Figure5_mediation.Rmd prepares them."""
    d = ms.summary(runs, ev, order or ORDER, mask, **kw)
    v = ms.voi_map_values(runs, tsnr, VOX_IN[mask]).set_index(["subject", "mb"]).v
    d["tsnr"] = [v[k] for k in zip(d.subject, d.mb)]
    d["m"] = d.tsnr / 100 - (d.tsnr / 100).mean()
    d["mb_c"] = d.mb - d.mb.mean()
    return d
def paths(d, y, order="number"):
    f = lambda *a: ms.test(d, *a, order)
    return {"total": f(y, ["mb_c", "order"], "mb_c"), "mb on TSNR": f("m", ["mb_c", "order"], "mb_c"),
            "TSNR on d": f(y, ["m", "order"], "m"), "direct": f(y, ["mb_c", "m", "order"], "mb_c")}
def seeds(claim_id, d, y="ant_d1", order="number"):
    """The mediation under the claim's seed and the four others the protocol asks for."""
    s0 = zlib.crc32(f"{KEY}/{claim_id}".encode())
    return pd.DataFrame([{"seed": s0 + 1000 * k, **ms.mediate(d, "m", y, np.random.default_rng(s0 + 1000 * k), order=order)} for k in range(5)])
MED = {"first 100 volumes, detrended": "first100_tsnrd", "first 100 volumes": "first100_tsnr", "O7 b, detrended": "first100_all_tsnrd"}
''')
claim('fig5-mediation-paths')
code('''
d = med_frame("first100_tsnrd")
print("NAcc TSNR by subject:\\n" + d.pivot(index="subject", columns="mb", values="tsnr").round(0).T.to_string())
print("Per run d (O2 a) by subject:\\n" + d.pivot(index="subject", columns="mb", values="ant_d1").round(2).T.to_string() + "\\n")
for label, name in MED.items():
    for y, o2 in (("ant_d1", "a"), ("ant_d2", "b")):
        p = paths(med_frame(name), y)
        print(f"TSNR {label}; O2 {o2}: " + "; ".join(f"{k} {fmt(p[k])}" for k in ("total", "mb on TSNR", "TSNR on d")))
for label, q in (("O4 b", paths(d, "ant_d1", "category")), ("O5 b", paths(med_frame("first100_tsnrd", outlier="all"), "ant_d1")), ("O9 b", paths(med_frame("first100_tsnrd", "nacc_p50"), "ant_d1")),
                 ("scan order as listed", paths(med_frame("first100_tsnrd", order=ORDER_LISTED), "ant_d1"))):
    print(f"{label}: " + "; ".join(f"{k} {fmt(q[k])}" for k in ("total", "mb on TSNR", "TSNR on d")))
print("(paper: -3.25, -7.48, 4.25)")
''', "claim:fig5-mediation-paths")
res('fig5-mediation-paths')
claim('fig5-direct-effect')
code('''
for label, name in MED.items():
    for y, o2 in (("ant_d1", "a"), ("ant_d2", "b")):
        p = paths(med_frame(name), y)
        print(f"TSNR {label}; O2 {o2}: without TSNR {fmt(p['total'])}, beta {p['total']['beta']:.4f}; with TSNR {fmt(p['direct'])}, beta {p['direct']['beta']:.4f}")
p = paths(med_frame("first100_tsnrd", order=ORDER_LISTED), "ant_d1")
print(f"Scan order as listed: without TSNR {fmt(p['total'])}; with TSNR {fmt(p['direct'])}")
''', "claim:fig5-direct-effect")
res('fig5-direct-effect')
claim('fig5-acme')
code('''
pd.set_option("display.float_format", lambda x: f"{x:.4f}")
s = seeds("fig5-acme", med_frame("first100_tsnrd"))
print("Main reading, five seeds (paper: -0.046 [-0.09, -0.01], p = 0.017, 88.54%):")
print(s.to_string(index=False))
print("Inside tolerance (-0.082 to -0.010; 79.686 to 97.394%):", ((s.acme.between(-0.082, -0.010)) & s.share.between(79.686, 97.394)).tolist())
print("\\nOther readings, under the claim's seed:")
rows = {"O8, no detrending": seeds("fig5-acme", med_frame("first100_tsnr")), "O7 b": seeds("fig5-acme", med_frame("first100_all_tsnrd")),
        "O2 b": seeds("fig5-acme", med_frame("first100_tsnrd"), "ant_d2"), "O4 b": seeds("fig5-acme", med_frame("first100_tsnrd"), order="category"),
        "O5 b": seeds("fig5-acme", med_frame("first100_tsnrd", outlier="all")), "O9 b": seeds("fig5-acme", med_frame("first100_tsnrd", "nacc_p50")),
        "scan order as listed": seeds("fig5-acme", med_frame("first100_tsnrd", order=ORDER_LISTED))}
print(pd.DataFrame({k: v.iloc[0].drop("seed") for k, v in rows.items()}).T.to_string())
''', "claim:fig5-acme")
res('fig5-acme')
claim('figs5-downsampled-mediation')
code('''
for label, name in (("detrended (as the code does for the main mediator)", "down_tsnrd"), ("no detrending", "down_tsnr")):
    d = med_frame(name)
    p = paths(d, "ant_d1")
    print(f"TSNR of 2 s averages, {label}: " + "; ".join(f"{k} {fmt(v)}" for k, v in p.items()))
    print(seeds("figs5-downsampled-mediation", d).to_string(index=False) + "\\n")
print("Under the claim's seed:")
print(pd.DataFrame({k: v.iloc[0].drop("seed") for k, v in {
    "O2 b": seeds("figs5-downsampled-mediation", med_frame("down_tsnrd"), "ant_d2"),
    "scan order as listed": seeds("figs5-downsampled-mediation", med_frame("down_tsnrd", order=ORDER_LISTED))}.items()}).T.to_string())
print("(paper: -0.04 [-0.08, -0.001], p < .05; paths -3.25, -8.73, 4.01, direct -0.62)")
pd.reset_option("display.float_format")
''', "claim:figs5-downsampled-mediation")
res('figs5-downsampled-mediation')

md("## Meta-analysis of published studies\n\n"+NOTES['meta'])
code('''
tab, tab_osf = meta.table2(), meta.osf_table()
single, multi = tab[tab.band == "single-band"], tab[tab.band == "multi-band"]
print(f"Table 2: {len(tab)} samples, {len(single)} single-band and {len(multi)} multi-band; total N = {tab.n.sum()}")
num = ["year", "n", "field", "mb", "voxel", "flip", "ant", "ant_se", "out", "out_se"]
diff = (tab[num] - tab_osf[num]).abs() > 1e-3
print("Cells that differ from the authors' OSF table:", [(tab.study[i], c, tab[c][i], tab_osf[c][i]) for i, c in zip(*np.nonzero(diff.to_numpy())) for c in [num[c]]])
print("Standard errors that are not 1/sqrt(N):", [(a, n, round(s, 4)) for a, n, s in zip(tab.study, tab.n, tab.ant_se) if abs(s - n ** -0.5) > 1e-3])
''', "sanity")
claim('fig1-nacc-single-vs-multi')
code('''
t = stats.ttest_ind(single.ant, multi.ant)
print(f"Weighted mean d: single-band {meta.weighted_mean(single.ant, single.ant_se):.3f} ({len(single)}), multi-band {meta.weighted_mean(multi.ant, multi.ant_se):.3f} ({len(multi)})")
print(f"Unweighted: {single.ant.mean():.3f} and {multi.ant.mean():.3f}; t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.5f}")
big = multi.n > 1000
print(f"Multi-band weighted mean without the sample of {multi.n.max()}: {meta.weighted_mean(multi.ant[~big], multi.ant_se[~big]):.2f}")
''', "claim:fig1-nacc-single-vs-multi")
res('fig1-nacc-single-vs-multi')
claim('fig1-mpfc-single-vs-multi')
code('''
o = single[single.out.notna()]
named = o[o.out_voi.str.contains("MPFC")]
print(f"(a) all {len(o)} single-band rows: {meta.weighted_mean(o.out, o.out_se):.3f}; (b) the {len(named)} labelled MPFC or VMPFC: {meta.weighted_mean(named.out, named.out_se):.3f}")
print("Multi-band rows with an outcome effect:", multi[multi.out.notna()][["study", "out", "out_voi"]].values.tolist())
''', "claim:fig1-mpfc-single-vs-multi")
res('fig1-mpfc-single-vs-multi')
claim('fig2-publication-bias')
code('''
for label, mixed in (("fixed effects (Methods)", False), ("mixed effects, REML (variant)", True)):
    a, b = meta.egger(single.ant, single.ant_se, mixed), meta.egger(multi.ant, multi.ant_se, mixed)
    dz, ds = b["z"] - a["z"], (b["slope"] - a["slope"]) / np.hypot(a["se"], b["se"])
    p = lambda z: 2 * stats.norm.sf(abs(z))
    print(f"{label}: single-band z = {a['z']:.2f} (p = {p(a['z']):.2g}), multi-band z = {b['z']:.2f} (p = {p(b['z']):.2g}); difference (a) of z {dz:.2f} (p = {p(dz):.2g}), (b) of slopes z = {ds:.2f} (p = {p(ds):.2g})")
print("(paper: 2.64, 5.64, difference 3.00)")
''', "claim:fig2-publication-bias")
res('fig2-publication-bias')
claim('meta-brand-field-strength')
code('''
f = stats.f_oneway(*[x.ant for _, x in tab.groupby("brand")])
t = stats.ttest_ind(tab.ant[tab.field == 1.5], tab.ant[tab.field == 3])
print("Brand:", tab.groupby("brand").ant.agg(["mean", "sem", "size"]).round(3).to_dict("index"), f"F(2,41) = {f.statistic:.3f}, p = {f.pvalue:.3f}")
print("Field:", tab.groupby("field").ant.agg(["mean", "sem", "size"]).round(3).to_dict("index"), f"t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
''', "claim:meta-brand-field-strength")
res('meta-brand-field-strength')
claim('meta-age-trend')
code('''
t = stats.ttest_ind(tab.ant[tab.age == "Adults"], tab.ant[tab.age == "Adolescents"])
print(tab.groupby("age").ant.agg(["mean", "sem", "size"]).round(3).to_dict("index"), f"t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
''', "claim:meta-age-trend")
res('meta-age-trend')
claim('meta-covariates')
code('''
for label, t in (("Table 2", tab), ("OSF table", tab_osf)):
    for c in ("year", "n", "flip", "voxel"):
        r, tt, p = meta.regression(t[c], t.ant)
        print(f"{label:10s} {c:6s} r = {r:.3f}, t({len(t) - 2}) = {tt:.2f}, p = {p:.4f}")
''', "claim:meta-covariates")
res('meta-covariates')
claim('table3-ancova-band')
code('''
for label, t in (("Table 2", tab), ("OSF table", tab_osf)):
    fit = smf.ols("ant ~ C(age, Sum) * C(band, Sum) + year + n + flip", t).fit()
    print(label + "\\n" + sm.stats.anova_lm(fit, typ=3).round(4).to_string())
''', "claim:table3-ancova-band")
res('table3-ancova-band')
claim('meta-mb-factor')
code('''
a, b = stats.pearsonr(multi.mb, multi.ant), stats.spearmanr(multi.mb, multi.ant)
print(f"{len(multi)} multi-band samples: Pearson r = {a.statistic:.3f}, p = {a.pvalue:.3f}; Spearman {b.statistic:.3f}, p = {b.pvalue:.3f}")
''', "claim:meta-mb-factor")
res('meta-mb-factor')
claim('meta-peak-location',NOTES['peak'])
md(SUMMARY)

nb=nbf.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for i,(k,s,t) in enumerate(C):
    c=(nbf.v4.new_markdown_cell if k=='md' else nbf.v4.new_code_cell)(s);c['id']=hashlib.md5(f'{i}{s[:40]}'.encode()).hexdigest()[:8]
    if t:c.metadata['tags']=t
    nb.cells.append(c)
nbf.write(nb,'entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb')
PYEOF
cat > /tmp/claude/w/res.py <<'E'
from collections import defaultdict
HEADER='# x';SUMMARY='## Summary';RES={};NOTES=defaultdict(lambda:'TODO')
E
cat > /tmp/claude/w/dev.py <<'E'
import nbformat,sys,os,pickle,traceback,io,contextlib
os.chdir('entries/srirangarajan-2021');sys.path.insert(0,'.')
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import midprep as mp
S=[f'sub-{i:02d}' for i in range(1,13)];L=lambda p:pickle.load(open('/tmp/claude/w/runs/'+p,'rb'))
mp.process_all=lambda *a,**k:({(s,m):L(f'{s}_{m}.pkl') for s in S for m in mp.MBS},{(s,1):L(f'{s}_1_listed.pkl') for s in S})
n=[0]
def sh(*a,**k): plt.savefig(f'/tmp/claude/w/fig{n[0]}.png',dpi=65,bbox_inches='tight');plt.close('all');n[0]+=1
plt.show=sh
G={}
for c in nbformat.read('reproduce_srirangarajan_2021.ipynb',4).cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags',''),flush=True)
        try: exec(compile(c.source,'cell','exec'),G)
        except Exception: traceback.print_exc(limit=-2,file=sys.stdout)
E
cd /tmp/claude/w; v/bin/python build.py && v/bin/python dev.py > dev.txt 2>&1; date -u; grep -n -A6 Traceback dev.txt; wc dev.txt; grep -v "MD5E\|^  [a-z].*json  \|events.tsv  " dev.txt | head -230
```

```
Fri Jan  1 01:16:53 UTC 2027
  763  7233 60952 dev.txt
##### 
ds003858 snapshot 1.0.1: 93 files; metadata, events and atlases read in 8 s
##### 
36 runs preprocessed in 0.0 min; largest worker 2.3 GB
##### 
Checksums (id) of the files read:
  participants.tsv  34b114149d3ca4acca2c172b43bde5570946ad0d

Files of 1.0.1 that differ from 1.0.0: ['CHANGES', 'README', 'dataset_description.json'] ; only in 1.0.0: []
Images: 48 ; distinct checksums: 48
##### ['sanity']
participant_id gender  age  mb_order
        sub-01      f   19       481
        sub-02      m   20       148
        sub-03      m   21       814
        sub-04      f   18       148
        sub-05      m   21       481
        sub-06      m   20       814
[... 213 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user's task (their one real message, condensed in section 6): I am the **author** of a reproduction attempt in the encore registry (checked out at ` branch `attempt/srirangarajan-2021`). Follow `docs/protocol.md` (version `pilot-20`) exactly, steps 1 to 5 of Author, then `python tools/entry.py handover entries/srirangarajan-2021` (step 6). Target: Srirangarajan et al. 2021, doi:10.1016/j.neuroimage.2021.118617, on OPENNEURO:ds003858 snapshot 1.0.1 (DOI 10.18112/openneuro.ds003858.v1.0.1). Claims are in `claims/srirangarajan-2021.yaml` (27 claims).

Deliverables still to produce:
- `entries/srirangarajan-2021/` (entry.yaml, requirements.in, requirements.lock.txt via lock, notebook without outputs, helpers, README.md)
- `attempts/srirangarajan-2021-01.yaml`
- optional link claim in the claims file; `questions/srirangarajan-2021.yaml` only if I believe the claims file misreads the paper (so far: no questions needed)
- run `python tools/entry.py lock|all entries/srirangarajan-2021`, then handover
- final report message

Later system reminders asked for: short progress updates to the user; slow commands split into parallel parts in one call; measurement scripts about a minute, without skipping any test/check or overloading the machine.

## 2. Key Technical Concepts / protocol rules to apply when writing

- Notebook parts in order: header (paper, dataset and version, why pinned, text used, table of claims tested/blocked, and the `id` of each file read); `sanity`-tagged cell(s); one section per tested claim (quote the claim; result cells tagged `claim:<id>`; end with markdown beginning `**Result: ...**`, every number in it printed above); `## Summary` (table of outcomes, differences from the paper's method, findings about the dataset). Finding cells tagged `finding-<short-name>` in a few copyable lines that load only what they need.
- Sentence required in README and summary (some outcomes are partial/not reproduced): "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Seeds: `zlib.crc32(b"srirangarajan-2021/<claim id>")`, plus the same +1000, +2000, +3000, +4000; give range in notes; `seed_sensitive: true` when outcomes differ.
- No local paths (`/tmp/`, `/home/`, `~/`), embedded data (>200 numbers in a literal), image reading, unseeded generators in notebook/helpers. Helper or notebook must name ds003858 and 1.0.1. Entry `related`: `openneuro:ds003858/1.0.1` relation `uses_data`; `doi:10.1016/j.neuroimage.2021.118617` relation `reproduces`. entry.yaml format as entries/fouke-2025 (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [{path,title,runtime_minutes}], helpers, related).
- Notebook under 60 min (estimate about 14 min), memory under 12 GB.
- Attempt record schema_version 3: id, datasets [{archive: openneuro, id: ds003858, version: 1.0.1, doi: 10.18112/openneuro.ds003858.v1.0.1, relation: primary}], paper `doi:...`, date 2027-01-01, entry, provenance (kind agent; accountable name CatalystNeuro; agent harness "Claude Code", model "claude-opus-5-6", protocol "pilot-20"; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53060979626"), inputs [{what, source}], outcomes [{claim, outcome, blocked_by, notes, notebook, output, measured, deviations, assumed, seed_sensitive}], findings [{kind, statement, about, severity (required for data), versions, fixed_in, notebook, output}]. `elsewhere` claims may not be blocked as `data_missing` (the checker rejects it). Critical/major data findings must name notebook and output cell. `methods_unavailable`, `code_mismatch`, `paper_inconsistency` are about the paper; `other`/`selection_undocumented` must give `about`.
- Link claims (`kind: link`) are the only claims an author may add; fields id, statement, source, quote (not `inferred`), criterion, data.

## 3. Files and Code Sections

**Created in the repo (all by me; nothing pre-existing has been modified):**
- `entries/srirangarajan-2021/midprep.py`: loading and preprocessing. Main functions: `snapshot(version)`, `table(files,name)`, `bold_name(sub,mb)`, `all_events(files,subjects)` (restores sub-10 run-1 labels from the common sequence, keeps the deposited text in `label`), `stream_bold(url)`, `atlases()` (VOIs nacc, nacc_p50, ains, v1, mpfc, m1 on a 3.4 mm grid; dict with voi, brain, tissue, t1, ...), `align_t1`, `two_mm`, `register` (ANTs Affine, mattes, random_seed=1), `slice_time`, `Motion`, `bandpass(y,tr,lo,hi)`, `regressors`, `remlfit` (ARMA(1,1) REML, 3dREMLfit grid), `t_to_z`, `series_maps`, `process_run(url,sidecar,ev,mb,t1,at,threads,glm,keep,epi_kind="Affine",as_listed=False)`, `displacement(P)`, `process_all(files,at,sidecars,evs,subjects,workers=4,as_listed_mbs=(1,))` returning `(runs, listed)`. Each run result has: `info` (shape, tr_header, tr_sidecar, zooms, axes, global, slice_means, nvox_*, seconds, peak_gb), `motion`, `voi` (unfiltered percent signal change), `maps` (first100_/first100_all_/whole_ × mean, sd, sdd, tsnr, tsnrd; down_tsnr, down_tsnrd; coef, se, resid_sd, z), `mni2epi`, `covered`, `epi_grid`, `nuisance`, `ab`. Constants DATASET, VERSION, MBS, TR, DROP_S, VOIS, CONDITIONS, ATLAS. Slice times are reversed when `aff[2,2] < 0` unless `as_listed`. The docstring's AFNI-replacement list is written. Possible additions: a `slice_order_check` helper, versionId-pinned TemplateFlow URLs (T1w versionId `VYlrYZLui0ZbLxHtX0EMMLQmmetC2qkY`), and checksums of atlases.
- `entries/srirangarajan-2021/midstats.py`: `lmm`, `design`, `test(df,y,terms,drop,order="number"|"category")` -> beta,t,p (LRT),p_normal; `courses(runs,voi,lowpass,censor="enorm"|"translation",outlier="run"|"all"|None)`, `epochs`, `summary(runs,ev,order,voi,**kw)` (columns ant/a/b/c with _hi,_lo,_d1,_d2), `group_d`, `mediate(df,m,y,rng,sims=3000)`, `group_contrast(runs,name,mb,mask)`, `clusters(z,brain,thr,size)`, `voi_map_values`, `combos`.
- `entries/srirangarajan-2021/meta.py`: `table2()` (PMC efetch XML of PMC8626533), `osf_table()` (osf.io/download/m5whe/?version=2), `weighted_mean`, `egger(d,se,mixed)`, `regression`.

**Scratch, not in the repo, under `/tmp/claude/w/`:** venv `v/bin/python` (requests nibabel numpy scipy pandas statsmodels matplotlib fsspec aiohttp nbformat pyyaml antspyx 0.6.3 scikit-learn); `runs/*.pkl` (base.pkl with at, ev, sc; `<sub>_<mb>.pkl` for all 36 runs; `<sub>_1_listed.pkl`; t1_*.pkl); `ex.py` (loads all of these and sets corrected `order`, MAP), `ex2.py` (remaining claims), `rt.py`, `def.py`, `mt.py`, `sl.py`, `pos.py`, `syn.py`, `tc.py`: prototypes whose code can be moved into the notebook. `dl/` has OSF files. Use the pickles to develop notebook cells without re-streaming.

**Outside sources (for `inputs`):** TemplateFlow tpl-MNI152NLin2009aAsym (T1w, brain mask, CSF and WM probseg); CIT168 v1.1.0 osf.io/jkzwp file w8zq2 version 1 (volume 2 = NAC); HCP-MMP1 doi:10.6084/m9.figshare.3501911 file 5594363; Brainnetome from AFNI `afni_atlases_dist_2024_0503/BN_Atlas_246_1mm.nii.gz`; talairach.org/talairach.nii (same Talairach Daemon labels as TT_Daemon, left precentral gyrus gray matter, Brett transform); OSF pef8g: timecourses_summaryMeasures.csv (bdmgk v2), voiSNR_wide.csv (n9d8s v2), effectSizes_timecourses_summary.csv (rxqmy v2), timecourses_N18_long_woOutlier.csv (dkbrz v2, 112 MB), meta_analysis_data.csv (m5whe v2); Table 2 via PMC.

**Palette for charts (dataviz skill, light surface #ffffff):** MB1 blue `#257de0`, MB4 orange `#f47230`, MB8 aqua `#00b894` (first slots, already validated; give a legend and direct labels); single hue blue ramp for sequential maps (`#cce3fd` ... `#0e3d7e`); text in ink colours, one axis only, static image so no hover needed.

**Format references read:** entries/fouke-2025 files and attempts/fouke-2025-01.yaml. Notebook metadata kernelspec `{'display_name':'Python 3','language':'python','name':'python3'}`.

## 4. Errors and fixes

- `requests` missing in system Python: made the scratch venv.
- Full run crashed with "Singular matrix" in the GLM: cause was sub-10 run-1's mangled labels (`$5`, `($5)`, `$0`). Replaced `events()` by `all_events()`; the run then passed.
- `tc.py` KeyError: OSF subjects are named sub01..sub12, not the initials in the code; fixed.
- No user corrections were given.

## 5. Problem Solving: checks run and what they showed

- **Snapshot**: 36 bold runs, 12 T1, 36 events; 1.0.0 and 1.0.1 exist, CHANGES says 1.0.1 only "added readme" (comparison of file ids between versions not yet done; do it in the notebook). Pin 1.0.1: newest, paper cites no version.
- **Headers**: MB1 70x70x41x442 TR 2; MB4 x32x1768 TR 0.5; MB8 x41x1768 TR 0.5; 3.4 mm; 884 s. sub-01 axes LAS (dcm2niix), others PLI (stored top to bottom).
- **Events**: 72 trials, 12 per type, first onset 12 s, last 866 s; same trial sequence in all 35 good runs; hits 37 to 50 of 72; duration = iti+4; intervals agree within 0.005 s except one 0.1 s in sub-01 run-8; under-30%-hit rule not violated for +$5/+$0; five runs have one hit with a response time slightly above target_s.
- **Slice timing (finding)**: adjacent-slice correlation at 0.15 to 0.45 Hz supports the sidecar list as stored in sub-01 (MB4 lag 1: 0.563 stored vs 0.404 reversed) and the reversed list in sub-07 (0.394 vs 0.627), sub-03, sub-10. Only these four subjects tested so far; the notebook should test every MB4/MB8 run from `info["slice_means"]`. Errors up to 0.98 s at MB1, 0.25 to 0.4 s at MB4/8.
- **Synthetic tests (passed)**: motion recovered within about 0.02 mm; slice-timing error <0.0012; whitening matches dense covariance to 1e-15; REML coefficient unbiased, SE 0.364 vs empirical 0.367.
- **Registration**: looked at overlays of sub-01 MB1 and sub-07 MB4 only, both good.
- **Full processing**: all 36 runs fine, peak 2.34 GB per worker, 4 workers, about 10 min plus about 3 min; one volume over 1 mm (sub-12 MB4); group coverage 42967 of 47956 voxels; V1 541 of 618 voxels covered in all runs, other VOIs full.
- **Subject identity (finding)**: response times match exactly (all hits) between dataset and OSF: dataset sub-08 = authors' sub10, sub-09 = sub08, sub-10 = sub09, others same number (sub-12 MB8 could not be matched because the OSF time-course CSV is cut at 1,048,575 rows, the Excel limit). `participants.tsv` `mb_order` follows the authors' numbering, so sub-09 (listed 148, is 814) and sub-10 (listed 814, is 148) are swapped; gender/age of sub-08 to sub-10 are probably misassigned too. Head-position check between runs leans the same way for both but is weak (6 of 7 known 148/814 subjects right); preparation only, not in the notebook. Corrected order: sub-01..12 = 481,148,814,148,481,814,148,814,814,148,148,481. With the corrected match, per-run d in V1 correlates 0.97 with OSF, NAcc 0.73, AIns 0.81, M1 0.81, MPFC 0.57; NAcc mean signal 0.99.
- **Code validated on OSF tables**: my lmm gives the paper's NAcc t −3.00 p 0.004, V1 t −1.82, MPFC t −0.37 p 0.70, AIns order t 2.44 p 0.016, mediation −3.25, −7.48, 4.25, ACME −0.046, share about 89%. But OSF gives NAcc order t 1.59 p 0.107 and V1 order 1.30, against the text's "<1.26, p > 0.20" (paper inconsistency).
- **Definitions settled by the authors' files**: windows [6,10) and [12,14) s (match to 5e-7); O1 = reading (a) exactly; O2 = (a) single samples, pooled SD; O4 = number; O5 consistent with per-run 3 SD; printed SEM of d = SD of per-run d / sqrt(12).

**Results with corrected order (first readings unless said), and intended outcomes:**
- fig3a-nacc-effect-size: **partially_reproduced**. mb t −2.48 p 0.015 (listed order p 0.024; outlier "all" 0.016; NAcc p>0.5 mask 0.024; order as category 0.017); pairwise MB1/4 p 0.24, MB1/8 p 0.005. d O1(a) 2.91, 1.93, 2.10 (MB4 and MB8 not in order); O1(b) 2.03, 1.85, 1.67 (falls in order, MB8 out of tolerance). Partial holds under (b).
- fig3a-mpfc-effect-size: **partially_reproduced** (contrast a p 0.72; d 0.02, −0.50, −0.21, highest at MB1; contrast c d 0.86, 0.84, 1.09, p 0.40; b p 0.79). No +$5 vs +$0 outcome effect at all; say so.
- fig3a-control-vois: **partially_reproduced**. AIns p 0.20, M1 p 0.18, V1 t −2.98 p 0.004; several d below 1.5 (V1 MB8 1.15, M1 MB8 1.20).
- order-effects: **reproduced** under O5(b): AIns t 2.13 p 0.034, others p>0.10; O5(a) AIns p 0.050 (borderline); listed order 0.062/0.039.
- fig3b-single-band-responses: **reproduced** with MPFC contrast c (p 0.0065); contrast a p 0.96, b 0.12; other four VOIs p ≤ 7.5e-5; also significant at MB4, MB8.
- tables2-nacc-activity: **not_reproduced**: +$5 0.233, 0.262, 0.221; +$0 −0.025, 0.052, 0.054; about 1 of 6 within tolerance.
- figs1-high-frequency-peak: **reproduced**, assumed: mean periodogram peak above 0.2 Hz 0.976 Hz (MB4), 0.921 Hz (MB8); single subjects mostly 0.3 to 0.4.
- figs3-filtering-no-effect: **reproduced**: filter |t| ≤ 0.22 for the contrast (all p>0.8); d reading b without interaction gives NAcc p 0.001 (variant).
- figs3-scan-effect-persists: **reproduced**: NAcc t −2.63 p 0.009, V1 t −3.35 p 0.001; M1 0.18, MPFC 0.59, AIns 0.23.
- fig4-mean-and-sd-lower: **reproduced**, assumed: brain mean 2058, 798, 842; SD 14.0, 5.6, 6.1; 99.9%/100% and 98%/94% of voxels lower. (NAcc SD barely lower at MB8.)
- fig4-tsnr-subcortical: **reproduced**, assumed: NAcc 191.6, 97.6, 83.8; share lower NAcc 100%/100%, V1 16%/21%, M1 1%/3% (detrended 100/100, 26/35, 15/19).
- figs4-downsampled-tsnr: **reproduced**, assumed: NAcc 149, 109, 91; 84%/96% vs V1 1%/0%, M1 0%/4%.
- fig4-nacc-coefficient-not-lower: **reproduced**: no cluster in NAcc for Z or raw coefficients; VOI Z 1.12, 0.77, 0.63 (p 0.25, 0.063), coefficient 0.109, 0.093, 0.093.
- fig4-residual-sd-larger: **reproduced**, assumed: NAcc residual SD 0.43, 1.07, 1.20; 100%/100% vs V1 44/71%, M1 36/48%; SE reading NAcc 56/84% vs about 0 to 1%.
- fig5-mediation-paths: **reproduced**: t −3.93, −8.77, 4.96. fig5-direct-effect: **reproduced**: t −0.45 p 0.64. fig5-acme: **reproduced**, `seed_sensitive: true`: ACME −0.064 [−0.125, −0.007] p 0.027, share 80.5% under own seed; shares over five seeds 79.6 to 81.4 (lower bound 79.686, one seed gives partial); without detrending share about 79.5. O2(b) would fail (ACME p 0.63).
- figs5-downsampled-mediation: **reproduced**, assumed (detrending): ACME −0.077 p <0.003, inside [−0.08, −0.001], direct p>0.9, all seeds alike; without detrending p 0.06.
- Meta-analysis (Table 2, all `elsewhere`): fig1-nacc **reproduced** (2.390, 0.640, t 4.157 p 0.00016); fig1-mpfc **reproduced** (1.469, 0.441; MPFC/VMPFC only 1.430); fig2-publication-bias **reproduced** (fixed z 7.55, 19.50; slope difference z 13.6; mixed 1.30, 5.02); meta-brand-field-strength **reproduced** (F 0.039 p 0.96; t 0.25 p 0.80; means 2.377, 2.451, 2.343, 2.456, 2.378); meta-age-trend **reproduced** (1.905, 2.507, t 1.80 p 0.078); meta-covariates **reproduced** (−0.420, −0.313, 0.360; voxel r 0.176 p 0.25); table3-ancova-band **reproduced** (F 7.64 p 0.009 on Table 2; 7.676 exactly on OSF, other terms p>0.2); meta-mb-factor **reproduced** (Pearson −0.404 p 0.28); meta-peak-location **blocked** (coordinates in neither Table 2, the supplement nor any OSF file; use `blocked_by: other`, as the checker forbids data_missing for `elsewhere`).

**Findings to record (data):** (1) participants.tsv mb_order swapped for sub-09/sub-10, sub-08 to sub-10 demographics in doubt (critical or major); (2) sub-10 run-1 trial labels mangled, +$0 and −$0 not distinguishable in the file (major); (3) SliceTiming sidecar order right only for sub-01 (major). **(paper):** text's order statistics not matching OSF table; printed brand F, Egger z and voxel-size sign not following from Table 2; text repeats −3.25 for the direct effect; Demidenko year 2021 in Table 2 vs 2020 in OSF; OSF time-course CSV truncated at Excel's row limit; code's outcome contrast (hits minus misses) differs from the Methods; `methods_unavailable` questions to the authors (preprocessing code, NAcc mask cut, CSF/WM VOIs, TSNR detrending incl. downsampled, rule for "1 Hz peak" and for subcortical specificity, peak coordinates).

## 6. All user messages

1. The task message. Instructions to keep, including constraints:
   - "Follow docs/protocol.md exactly; it is the whole method."; "do not read docs/pilot-notes.md or other attempts".
   - "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage".
   - "Read the files of the pinned snapshot ... anonymously"; "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
   - "Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
   - Provenance as in section 2; "Date 2027-01-01."
   - "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." "never choose a claim's method silently"; ambiguities in the protocol: make a reasonable choice and record it. "Ask a reader only when you believe the claims file misreads the paper."
   - "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
   - "Run every command in the foreground and wait for it to finish"; time a subset before long commands.
   - "Time: this run started at 00:17 UTC and is stopped at 05:17 UTC ... At 04:32 UTC stop analysing and finish": record untested claims as blocked (`too_large` where computation stopped it), write the record, run the checks.
2. The dataviz skill text (loaded by my Skill call) and this summary request.

System-level constraints that still apply: keep private user/project details out of requests to outside services; use they/them for people whose pronouns are not stated; stay in the sandbox (`$TMPDIR` or `/tmp/claude` for scratch; no `dangerouslyDisableSandbox` unless a sandbox failure shows); do not stage or delete sandbox placeholder files.

## 7. Pending Tasks

1. Optionally add a link claim (e.g. `osf-subject-link`, `kind: link`, `data: with_inputs`) at the end of `claims:` (before `checks:`) in `claims/srirangarajan-2021.yaml`: dataset runs match the authors' OSF runs by exact response times, and the scan orders agree; expected outcome partially_reproduced or as its criterion says (identity holds for 35 runs, listed order wrong for two subjects, one run absent from the truncated CSV). Do not alter other claims; note in the record that dependents could not be given `depends_on`.
2. Write notebook `reproduce_srirangarajan_2021.ipynb`, README.md, entry.yaml, requirements.in (numpy, scipy, pandas, nibabel, requests, antspyx, statsmodels, matplotlib, plus whatever is imported).
   - Data checks to include: counts, shapes, TRs, run length, file ids, duplicate recordings (unique checksums, no near-identical series), 1.0.0 vs 1.0.1 ids, percent-signal range, registration overlay for all runs, clock alignment per run (e.g. V1 response against the task model with shifted onsets), subject identity, definitions check against OSF, lmm validation on OSF tables, slice order for all MB4/8 runs.
   - Show every reading (O1 to O9), the results with the listed order, and MB1 with slice times as listed (`listed`, not yet analysed); per-subject breakdowns; how much was dropped.
3. Write `attempts/srirangarajan-2021-01.yaml`.
4. Lock, check, run (`entry.py all`), read `executed/srirangarajan-2021/`, confirm conclusions match the numbers, then handover.
5. Final report. Protocol points to list so far: link claims vs fixed `depends_on`; `elsewhere` claim with data deposited nowhere cannot be `data_missing`; claims-file "one combination" rule vs protocol 1.6 on differing readings; criterion gap when the test holds but d is not in order; AFNI cannot be installed in a locked Python environment; author may open OSF data although readers did not.

## 8. Current Work

All processing and prototype statistics are done (clock was 01:13 UTC at the last check, well ahead of the 04:32 limit). I had just loaded the dataviz guidance, taken the palette, and read the claims/attempt schemas and the checks in `tools/entry.py`, in order to start writing the notebook. No notebook, README, entry.yaml, requirements.in, link claim or attempt record exists yet, and `entry.py lock/check/run` has not been run.

## 9. Optional Next Step

Write the notebook (built by a Python script from cells, developed against `/tmp/claude/w/runs/*.pkl`), with the entry files, then lock and run. My last words on this were: "I have what I need to write the notebook, so I'm loading the chart guidance and checking the schema for link claims first." This follows the user's request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d06daac4-073b-4e1d-97c6-9f0c811e05ce.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The notebook draft runs without errors on the cached runs. Next I'm reading the remaining output and looking at the figures, because one registration correlation (0.526) is low.

**Agent calls Bash**

```bash
grep -v "MD5E\|^  [a-z].*json  \|events.tsv  " /tmp/claude/w/dev.txt | sed -n '226,480p'
```

```
Contrast (+$5 minus +$0 anticipation, percent signal change) by subject:
subject  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12
mb                                                                                                     
1         0.287   0.336   0.287   0.223   0.295   0.241   0.096   0.436   0.484   0.128   0.057   0.226
4         0.330   0.353   0.225  -0.086   0.226   0.188   0.198   0.180   0.248   0.175   0.162   0.316
8         0.314   0.309   0.073   0.081   0.021   0.028   0.201   0.240   0.190   0.227   0.141   0.180

Multiband factor on the contrast: t =  -2.48, p = 0.0151 (paper t = -3.00, p = 0.004)
  pairwise, MB1 with MB4: t =  -1.10, p = 0.2431
  pairwise, MB1 with MB8: t =  -3.13, p = 0.0050
  NAcc: scan order as listed in participants.tsv t =  -2.29, p = 0.0237; MB1 slice times in stored order t =  -2.52, p = 0.0135

Every reading (da, db: group d by O1 a and b; paper 1.98, 1.77, 1.21 with tolerances 0.11, 0.08, 0.05):
    mask  O5          O6   t mb  p mb  p mb (O4b)  da MB1  da MB4  da MB8  db MB1  db MB4  db MB8
    nacc run       enorm -2.477 0.015       0.017   2.913   1.933   2.096   2.027   1.850   1.670
    nacc run translation -2.477 0.015       0.017   2.913   1.933   2.096   2.027   1.850   1.670
    nacc all       enorm -2.443 0.016       0.018   2.903   1.985   2.153   1.932   1.892   1.659
    nacc all translation -2.443 0.016       0.018   2.903   1.985   2.153   1.932   1.892   1.659
nacc_p50 run       enorm -2.287 0.024       0.026   2.916   1.941   2.227   2.035   1.826   1.743
nacc_p50 run translation -2.287 0.024       0.026   2.916   1.941   2.227   2.035   1.826   1.743
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "MD5E\|^  [a-z].*json  \|events.tsv  " /tmp/claude/w/dev.txt | sed -n '481,800p'; ls -la /tmp/claude/w/fig*.png
```

```
MB4 - MB1    1.0   1.0   1.0   1.0  1.0      1.0
MB8 - MB1    1.0   1.0   1.0   1.0  1.0      1.0
  share of voxels significantly lower, |Z| > 3.291:
           brain  NAcc  MPFC  AIns     V1  left M1
MB4 - MB1  0.994   1.0   1.0   1.0  0.998    0.996
MB8 - MB1  0.993   1.0   1.0   1.0  0.994    1.000
  significantly higher, |Z| > 2.576:
           brain  NAcc  MPFC  AIns   V1  left M1
MB4 - MB1    0.0   0.0   0.0   0.0  0.0      0.0
MB8 - MB1    0.0   0.0   0.0   0.0  0.0      0.0

Z from -6.5 to 4.3; 0.1% of voxels beyond the colour scale
##### ['claim:figs4-downsampled-tsnr']
TSNR of 2 s averages, whole run: NAcc average MB1, 4, 8: [149.3040008544922, 109.36499786376953, 91.48600006103516]; MB4 t =  -8.77, p = 0.0000; MB8 t =  -7.23, p = 0.0000
  share of voxels significantly lower, |Z| > 2.576:
           brain  NAcc  MPFC   AIns     V1  left M1
MB4 - MB1  0.039  0.84   0.0  0.101  0.007    0.004
MB8 - MB1  0.084  0.96   0.0  0.000  0.002    0.040
  share of voxels significantly lower, |Z| > 3.291:
           brain  NAcc  MPFC   AIns     V1  left M1
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > lowr.py <<'E'
import pickle,numpy as np
S=[f'sub-{i:02d}' for i in range(1,13)];L=lambda p:pickle.load(open('/tmp/claude/w/runs/'+p,'rb'))
R={(s,m):L(f'{s}_{m}.pkl') for s in S for m in (1,4,8)}
cov=np.all([r['covered'] for r in R.values()],0)
for s in S: print(s,[round(np.corrcoef(R[s,m]['epi_grid'][cov],R[s,1]['epi_grid'][cov])[0,1],3) for m in (4,8)], round(np.corrcoef(R[s,8]['epi_grid'][cov],R[s,4]['epi_grid'][cov])[0,1],3),[int(np.isnan(R[s,m]['epi_grid'][cov]).sum()) for m in (1,4,8)])
E
v/bin/python lowr.py
```

```
sub-01 [np.float64(0.97), np.float64(0.978)] 0.971 [0, 0, 0]
sub-02 [np.float64(0.906), np.float64(0.908)] 0.961 [0, 0, 0]
sub-03 [np.float64(0.956), np.float64(0.979)] 0.954 [0, 0, 0]
sub-04 [np.float64(0.97), np.float64(0.977)] 0.98 [0, 0, 0]
sub-05 [np.float64(0.526), np.float64(0.969)] 0.46 [0, 0, 0]
sub-06 [np.float64(0.901), np.float64(0.946)] 0.803 [0, 0, 0]
sub-07 [np.float64(0.946), np.float64(0.933)] 0.964 [0, 0, 0]
sub-08 [np.float64(0.964), np.float64(0.973)] 0.983 [0, 0, 0]
sub-09 [np.float64(0.958), np.float64(0.973)] 0.954 [0, 0, 0]
sub-10 [np.float64(0.979), np.float64(0.976)] 0.983 [0, 0, 0]
sub-11 [np.float64(0.923), np.float64(0.974)] 0.939 [0, 0, 0]
sub-12 [np.float64(0.896), np.float64(0.972)] 0.932 [0, 0, 0]
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/fig0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > reg5.py <<'E'
import pickle,numpy as np,sys
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp
L=lambda p:pickle.load(open('/tmp/claude/w/runs/'+p,'rb'))
at=L('base.pkl')['at'];shape,g=mp.mni_grid()
def vol(x):
    a=np.zeros(shape);a[at['brain']]=np.nan_to_num(x);return a
T=[('sub-05',1),('sub-05',4),('sub-05',8),('sub-06',1),('sub-06',4),('sub-06',8)]
fig,ax=plt.subplots(7,8,figsize=(14,13))
t=at['t1_grid']*at['brain']
for i,k in enumerate([None]+T):
    im=t if k is None else vol(L(f'{k[0]}_{k[1]}.pkl')['epi_grid'])
    c=im.shape
    V=[im[:,:,z].T for z in np.linspace(8,c[2]-8,5).astype(int)]+[im[c[0]//2].T,im[c[0]//2+6].T,im[:,c[1]//2].T]
    for a,v in zip(ax[i],V): a.imshow(v,origin='lower',cmap='gray');a.axis('off')
    ax[i,0].set_title(str(k),fontsize=8)
plt.tight_layout();plt.savefig('reg5.png',dpi=70)
for k in T:
    r=L(f'{k[0]}_{k[1]}.pkl');M=np.asarray(r['mni2epi']);print(k,M.shape,np.round(M,3).tolist(), 'scale',round(float(np.cbrt(abs(np.linalg.det(M[:3,:3])))),3) if M.ndim==2 else '', {q:r['info'].get(q) for q in ('axes',)}, np.round(r['epi_grid'][:0],1))
    e=r['epi_grid'];print('   intensity pct',np.round(np.percentile(e[~np.isnan(e)],[1,5,50,95,99,100]),0))
E
v/bin/python reg5.py; grep -n "def register" -A45 entries/srirangarajan-2021/midprep.py
```

```
('sub-05', 1) (4, 4) [[0.983, -0.055, -0.002, -5.762], [0.026, 0.841, -0.223, 11.889], [0.044, 0.273, 0.75, 3.373], [0.0, 0.0, 0.0, 1.0]] scale 0.88 {'axes': 'PLI'} []
   intensity pct [ 294.  731. 1943. 2913. 3230. 3674.]
('sub-05', 4) (4, 4) [[1.048, -0.05, -0.033, -4.81], [-0.006, 0.909, -0.313, 12.057], [0.06, 0.241, 0.811, 3.718], [0.0, 0.0, 0.0, 1.0]] scale 0.949 {'axes': 'PLI'} []
   intensity pct [  69.  132.  719. 1169. 1301. 1548.]
('sub-05', 8) (4, 4) [[0.98, -0.058, -0.017, -6.275], [0.016, 0.846, -0.232, 12.882], [0.063, 0.273, 0.751, 2.531], [0.0, 0.0, 0.0, 1.0]] scale 0.882 {'axes': 'PLI'} []
   intensity pct [ 109.  287.  802. 1221. 1353. 1613.]
('sub-06', 1) (4, 4) [[1.073, -0.023, -0.051, -3.507], [0.064, 0.966, -0.262, 21.599], [0.084, 0.208, 0.777, 12.426], [0.0, 0.0, 0.0, 1.0]] scale 0.954 {'axes': 'PLI'} []
   intensity pct [ 201.  392. 1785. 2785. 3101. 3571.]
('sub-06', 4) (4, 4) [[1.091, -0.004, -0.064, -2.863], [0.025, 0.979, -0.383, 23.881], [0.083, 0.242, 0.805, 14.587], [0.0, 0.0, 0.0, 1.0]] scale 0.988 {'axes': 'PLI'} []
   intensity pct [  68.  138.  692. 1118. 1249. 1452.]
('sub-06', 8) (4, 4) [[1.048, -0.013, -0.04, -2.843], [0.065, 0.953, -0.259, 22.271], [0.064, 0.23, 0.788, 13.389], [0.0, 0.0, 0.0, 1.0]] scale 0.948 {'axes': 'PLI'} []
   intensity pct [  84.  167.  735. 1169. 1321. 1561.]
253:def register(fixed, fixed_aff, moving, moving_aff, kind, mask=None):
254-    import ants
255-    f, m = _ants(fixed, fixed_aff), _ants(moving, moving_aff)
256-    r = ants.registration(f, m, type_of_transform=kind, random_seed=1, aff_metric="mattes",
257-                          **({"mask": _ants(mask, fixed_aff)} if mask is not None else {}))
258-    return _matrix(r["fwdtransforms"])
259-
260-
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/reg5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; grep -n "epi_kind\|register(\|align_t1(\|def \|n4\|mni2epi" midprep.py; grep -n "def process_run" -A75 midprep.py; cd /tmp/claude/w; cat > disc.py <<'E'
import pickle,numpy as np,nibabel as nib,sys
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp
S=[f'sub-{i:02d}' for i in range(1,13)];L=lambda p:pickle.load(open('/tmp/claude/w/runs/'+p,'rb'))
# epi2epi between runs = M_k inv(M_1): session-to-session map should be a rigid motion (singular values 1, except phase-encode distortion)
at=L('base.pkl')['at'];shape,g=mp.mni_grid()
P={v:nib.affines.apply_affine(g,np.argwhere(at['voi'][v])) for v in mp.VOIS}
for s in S:
    R={m:np.asarray(L(f'{s}_{m}.pkl')['mni2epi']) for m in (1,4,8)}
    out=[]
    for m in (4,8):
        A=R[m]@np.linalg.inv(R[1]);out.append(np.round(np.linalg.svd(A[:3,:3])[1],3).tolist())
        A=R[m]@np.linalg.inv(R[8 if m==4 else 1])
    # disagreement of VOI location between runs after the best rigid fit over brain
    B=nib.affines.apply_affine(g,np.argwhere(at['brain'])[::50])
    res=[]
    for m in (4,8):
        a=nib.affines.apply_affine(R[1],B);b=nib.affines.apply_affine(R[m],B)
        ca,cb=a.mean(0),b.mean(0);U,_,Vt=np.linalg.svd((a-ca).T@(b-cb));Rr=(U@np.diag([1,1,np.linalg.det(U@Vt)])@Vt).T
        for v in ('nacc','mpfc'):
            pa=nib.affines.apply_affine(R[1],P[v]);pb=nib.affines.apply_affine(R[m],P[v])
            res.append(round(float(np.linalg.norm((pa-ca)@Rr.T+cb-pb,axis=1).mean()),1))
    print(s,out,'mm off rigid: MB4 nacc,mpfc; MB8 nacc,mpfc',res)
E
v/bin/python disc.py
```

```
58:def get(url, tries=5):
70:def nifti(content):
78:def snapshot(version=VERSION):
90:def table(files, name):
94:def bold_name(sub, mb):
101:def all_events(files, subjects):
126:def stream_bold(url):
162:def mni_grid():
170:def _average_on_grid(vol, aff):
179:def tal_from_mni(p):
188:def atlases():
226:def _ants(vol, aff):
235:def _matrix(files):
253:def register(fixed, fixed_aff, moving, moving_aff, kind, mask=None):
261:def align_t1(files, sub, at):
268:    first = register(tpl, tpl_aff, t1, aff, "Affine")
270:    to = register(np.where(wide, tpl, 0), tpl_aff, masked, aff, "Affine")
275:def two_mm(vol, aff):
283:def resample(src, src_aff, shape, aff, m=np.eye(4), order=1):
289:def warp_matrix(points, aff, shape_xyz):
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > regcmp.py <<'E'
import pickle,numpy as np,nibabel as nib,sys,os,time
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp
from scipy import ndimage
from multiprocessing import Pool
S=[f'sub-{i:02d}' for i in range(1,13)];D='/tmp/claude/w/runs/';L=lambda p:pickle.load(open(D+p,'rb'))
def mean(k):
    p=D+f'mean_{k[0]}_{k[1]}.pkl'
    if not os.path.exists(p):
        d,h=mp.stream_bold(F[mp.bold_name(*k)]['urls'][0]);n0=int(mp.DROP_S/mp.TR[k[1]]);d=d[n0:];m=len(d)//2
        pickle.dump((d[m-10:m+10].mean(0).transpose(2,1,0),h.get_best_affine()),open(p,'wb'))
    return pickle.load(open(p,'rb'))
def sub(s):
    t=L(f't1_{s}.pkl');at=L('base.pkl')['at'];shape,g=mp.mni_grid()
    t=t[1] if isinstance(t,tuple) else t
    t1b=np.where(ndimage.binary_dilation(t['brain'],iterations=2),t['t1'],0)
    M={m:mean((s,m)) for m in mp.MBS}
    X={k:{} for k in ('Affine','Rigid','Similarity','viaMB1')}
    for m in mp.MBS:
        v,a=M[m]
        for k in ('Rigid','Similarity'): X[k][m]=mp.register(t1b,t['affine'],v,a,k)@t['mni2t1']
        X['Affine'][m]=np.asarray(L(f'{s}_{m}.pkl')['mni2epi'])
        X['viaMB1'][m]=X['Affine'][1] if m==1 else mp.register(M[1][0],M[1][1],v,a,'Rigid')@X['Affine'][1]
    P=nib.affines.apply_affine(g,np.argwhere(at['voi']['nacc']));r={}
    t1g=mp.resample(t['t1'],t['affine'],shape,g,t['mni2t1'])[at['brain']]
    def nmi(x,y):
        h=np.histogram2d(x,y,48)[0];h/=h.sum();H=lambda p:-(p[p>0]*np.log(p[p>0])).sum();return (H(h.sum(0))+H(h.sum(1)))/H(h)
    for k,x in X.items():
        im={m:mp.resample(M[m][0],M[m][1],shape,g,x[m])[at['brain']] for m in mp.MBS}
        ok=np.all([im[m]>0 for m in mp.MBS],0)
        r[k]=[np.corrcoef(im[m][ok],im[1][ok])[0,1] for m in (4,8)]+[nmi(im[m][ok],t1g[ok]) for m in mp.MBS]
    return s,X,r
F=mp.snapshot()
if __name__=='__main__':
    t0=time.time()
    with Pool(4) as p: p.map(mean,[(s,m) for s in S for m in mp.MBS],chunksize=1)
    print('means',time.time()-t0)
    with Pool(4) as p: R=p.map(sub,S,chunksize=1)
    pickle.dump(R,open(D+'regcmp.pkl','wb'));print(time.time()-t0)
    for k in R[0][2]:
        A=np.array([r[2][k] for r in R]);print(k,'corr with MB1: min',A[:,:2].min(0).round(3),'median',np.median(A[:,:2],0).round(3),'NMI with T1 mean',A[:,2:].mean(0).round(4));print('   MB4',A[:,0].round(2),'MB8',A[:,1].round(2))
E
v/bin/python regcmp.py; date -u
```

**Agent calls Bash**

```bash
cd  grep -n -i "regist\|align\|talairach\|warp\|normaliz" claims/srirangarajan-2021.yaml | head -20; sed -n 1,57p entries/srirangarajan-2021/midprep.py; sed -n 564,660p entries/srirangarajan-2021/midprep.py
```

```
means 41.5069797039032
109.71957206726074
Affine corr with MB1: min [0.483 0.883] median [0.936 0.966] NMI with T1 mean [1.0277 1.0222 1.0227]
   MB4 [0.96 0.88 0.94 0.96 0.48 0.87 0.93 0.95 0.95 0.97 0.9  0.87] MB8 [0.97 0.88 0.97 0.97 0.95 0.93 0.92 0.97 0.97 0.97 0.97 0.96]
Rigid corr with MB1: min [0.926 0.941] median [0.96 0.97] NMI with T1 mean [1.0285 1.0224 1.0228]
   MB4 [0.97 0.93 0.95 0.95 0.96 0.97 0.95 0.97 0.96 0.97 0.96 0.94] MB8 [0.98 0.96 0.95 0.97 0.97 0.98 0.94 0.98 0.96 0.96 0.97 0.97]
Similarity corr with MB1: min [0.481 0.495] median [0.918 0.944] NMI with T1 mean [1.0268 1.0213 1.0208]
   MB4 [0.97 0.65 0.48 0.92 0.92 0.92 0.82 0.97 0.83 0.97 0.86 0.93] MB8 [0.96 0.94 0.97 0.95 0.49 0.98 0.91 0.97 0.94 0.52 0.96 0.91]
viaMB1 corr with MB1: min [0.957 0.948] median [0.973 0.976] NMI with T1 mean [1.0277 1.0225 1.0227]
   MB4 [0.97 0.97 0.98 0.97 0.97 0.98 0.97 0.97 0.97 0.98 0.98 0.96] MB8 [0.98 0.97 0.98 0.98 0.98 0.98 0.95 0.98 0.97 0.97 0.98 0.97]
Fri Jan  1 01:20:43 UTC 2027
Shell cwd was reset to
```

```
10:# value was read from them. The preregistration (AsPredicted 57984) was read by the checker from
11:# preregistration.pdf in the OSF project; where it and the Methods differ, the Methods are followed.
17:# Seen of the dataset: no data and no file listing. The registry's record of the match between paper and
35:#    voxel over the run; high-pass filter at 1 cycle per 90 s (0.011 Hz); affine alignment to the
41:#    beyond three standard deviations. The preregistration adds that a subject is left out when more than 1%
258:    absolute, and how Talairach and MNI coordinates were brought together, is not stated.
649:    t maps turned to Z scores went into the group analysis, and the preregistration writes
790:  criterion: A check of the dataset for the registry, not a finding of the paper, added by the author
804:    preregistration.pdf from the OSF project. No data file was opened. Table 2 was recomputed to
806:  - Opening comment, the preregistration is on OSF and was read; its subject exclusion rules are
835:    preregistration, with the readings named. The images of Figures 1 to 5 were not supplied, so
"""Loading and preprocessing of OpenNeuro ds003858, snapshot 1.0.1 (Srirangarajan et al. 2021): three runs of
the Monetary Incentive Delay task per subject, at multi-band factors 1, 4 and 8.

Everything is streamed into memory from the addresses OpenNeuro gives for the snapshot; nothing is written to disk.

Where each parameter comes from. "M1" to "M9" and "O1" to "O10" are the shared methods and the open details listed
at the head of claims/srirangarajan-2021.yaml, which cites the paper.

- Steps and their order, 12 s dropped, 4 mm smoothing, percent signal change, high-pass at 1/90 Hz (0.011 Hz),
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; python3 - <<'E'
p='midprep.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r('''    brain = resample(br, tpl_aff, t1.shape, aff, np.linalg.inv(to)) > 0.5
    return {"t1": t1, "affine": aff, "brain": brain, "mni2t1": to}
''','''    brain = resample(br, tpl_aff, t1.shape, aff, np.linalg.inv(to)) > 0.5
    out = {"t1": t1, "affine": aff, "brain": brain, "mni2t1": to}
    d, hdr = stream_bold(files[bold_name(sub, 1)]["urls"][0])
    out["ref"], out["ref_affine"] = mean_image(d[int(round(DROP_S / TR[1])):]), hdr.get_best_affine()
    out["t12ref"] = to_t1(out, out["ref"], out["ref_affine"])
    return out


def mean_image(d):
    """Mean of the 20 volumes in the middle of a run, axes x, y, z."""
    mid = len(d) // 2
    return d[mid - 10:mid + 10].mean(0).transpose(2, 1, 0)


def to_t1(t1, vol, aff):
    """Affine (12 parameters) from the skull-stripped T1 to a run's mean image."""
    return register(np.where(ndimage.binary_dilation(t1["brain"], iterations=2), t1["t1"], 0), t1["affine"], vol, aff, "Affine")
''')
r('keep=False, epi_kind="Affine", as_listed=False)','keep=False, as_listed=False)')
r('''    mean_epi = d[mid - 10:mid + 10].mean(0)
    # EPI to T1, then MNI grid points to EPI coordinates
    vol = mean_epi.transpose(2, 1, 0)
    t1b = np.where(ndimage.binary_dilation(t1["brain"], iterations=2), t1["t1"], 0)
    t12epi = register(t1b, t1["affine"], vol, aff, epi_kind)
    mni2epi = t12epi @ t1["mni2t1"]
''','''    vol = mean_image(d)
    mean_epi = vol.transpose(2, 1, 0)
    # MNI to T1 (affine), T1 to the subject's MB1 run (affine), MB1 run to this run (rigid: same head, same voxels).
    # The variant aligns each run to the T1 by its own affine; with the 32 slices of MB4 that fit can stretch the brain.
    own = mni2epi = t1["t12ref"] @ t1["mni2t1"]
    if mb > 1:
        own = to_t1(t1, vol, aff) @ t1["mni2t1"]
        mni2epi = register(t1["ref"], t1["ref_affine"], vol, aff, "Rigid") @ mni2epi
''')
r('''    native[W.indices] = True
''','''    native[W.indices] = True
    W_own = {v: warp_matrix(nib.affines.apply_affine(own @ g, np.argwhere(m)), aff, (nx, ny, nz)) for v, m in at["voi"].items()}
    for w in W_own.values():
        native[w.indices] = True
''')
r('''    nuis = []
''','''    voi_own = {}
    for v, w in W_own.items():
        w = w[np.asarray(w.sum(1)).ravel() > 0.99][:, flat]
        voi_own[v] = np.asarray(w.mean(0)).ravel().astype(np.float32) @ Y.T if w.shape[0] else np.full(n, np.nan)
    nuis = []
''')
r('''"voi": voi_raw, "maps": maps, "mni2epi": mni2epi,''','''"voi": voi_raw, "voi_own": voi_own, "maps": maps, "mni2epi": mni2epi, "mni2epi_own": own,''')
r('''  Gaussian smoothing; affine registration by mutual information (ANTs) in place of align_epi_anat and 3dAllineate.
''','''  Gaussian smoothing; affine registration by mutual information (ANTs) in place of align_epi_anat and 3dAllineate.
- Each subject's MB1 run is aligned to the T1 by an affine; the multi-band runs are aligned to the MB1 run rigidly. An
  affine per run to the T1 was tried first and misplaced some MB4 runs by several mm; it is kept as a variant ("own").
''')
open(p,'w').write(s)
E
grep -n "def warp_matrix" -A22 midprep.py | tail -12
mkdir -p /tmp/claude/w/runs_old; cp -n /tmp/claude/w/runs/sub-*.pkl /tmp/claude/w/runs_old/
cat > /tmp/claude/w/full.py <<'E'
import sys,json,pickle,time
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp
D='/tmp/claude/w/runs/'
if __name__=='__main__':
    t0=time.time();S=[f'sub-{i:02d}' for i in range(1,13)];F=mp.snapshot();at=pickle.load(open(D+'base.pkl','rb'))['at'];ev=mp.all_events(F,S)
    sc={m:json.loads(mp.get(F[f'task-MID_run-{m}_bold.json']['urls'][0])) for m in mp.MBS}
    r,l=mp.process_all(F,at,sc,ev,S)
    for (s,m),x in r.items(): pickle.dump(x,open(D+f'{s}_{m}.pkl','wb'))
    for (s,m),x in l.items(): pickle.dump(x,open(D+f'{s}_{m}_listed.pkl','wb'))
    print((time.time()-t0)/60,'min; peak',max(x['info']['peak_gb'] for x in r.values()))
E
nproc; free -g | sed -n 2p; cd /tmp/claude/w && v/bin/python full.py && v/bin/python disc.py && v/bin/python lowr.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/fig2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/fig3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/fig4.png"
}
```

```
317-        rows.append(np.nonzero(ok)[0])
318-        cols.append(((q[:, 2] * ny + q[:, 1]) * nx + q[:, 0])[ok])
319-        vals.append(ww[ok])
320-    return sparse.csr_matrix((np.concatenate(vals).astype(np.float32), (np.concatenate(rows), np.concatenate(cols))),
321-                             shape=(len(points), nx * ny * nz))
322-
323-
324-# --- preprocessing of a run -------------------------------------------------------------------------
325-
326-def slice_time(d, offsets, tr):
327-    """Shift every slice to the start of its volume by Fourier interpolation, in place; a linear trend is set aside."""
328-    n = len(d)
cp: warning: behavior of -n is non-portable and may change in future; use --update=none instead
4
Mem:              15           1           8           0           6          14
11.957742444674174 min; peak 2.139264
sub-01 [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0]] mm off rigid: MB4 nacc,mpfc; MB8 nacc,mpfc [0.0, 0.0, 0.0, 0.0]
sub-02 [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0]] mm off rigid: MB4 nacc,mpfc; MB8 nacc,mpfc [0.0, 0.0, 0.0, 0.0]
sub-03 [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0]] mm off rigid: MB4 nacc,mpfc; MB8 nacc,mpfc [0.0, 0.0, 0.0, 0.0]
sub-04 [[1.0, 1.0, 1.0], [1.0, 1.0, 1.0]] mm off rigid: MB4 nacc,mpfc; MB8 nacc,mpfc [0.0, 0.0, 0.0, 0.0]
[... 22 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

All 36 runs now line up (minimum correlation 0.95, was 0.53). I'm adding the registration comparison and the variant to the notebook and re-running every cell.

**Agent calls Bash**

```bash
cd /tmp/claude/w; cp dev.txt dev_affine.txt; python3 - <<'E'
p='build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r('''r = {k: np.corrcoef(v["epi_grid"][covered], runs[k[0], 1]["epi_grid"][covered])[0, 1] for k, v in runs.items() if k[1] > 1}
print("Correlation of each multi-band mean image with the same subject's MB1 image, over the brain:", round(min(r.values()), 3), "to", round(max(r.values()), 3))
''','''nacc_mm = np.argwhere(at["voi"]["nacc"]) @ g[:3, :3].T + g[:3, 3]
rows = []
for (s, mb), v in sorted(runs.items()):
    if mb > 1:
        move = lambda M: nacc_mm @ M[:3, :3].T + M[:3, 3]
        size = np.linalg.svd((v["mni2epi_own"] @ np.linalg.inv(runs[s, 1]["mni2epi"]))[:3, :3])[1]
        rows.append({"subject": s, "mb": mb, "r with MB1 image": np.corrcoef(v["epi_grid"][covered], runs[s, 1]["epi_grid"][covered])[0, 1],
                     "own affine: NAcc moved by (mm)": np.linalg.norm(move(v["mni2epi"]) - move(v["mni2epi_own"]), axis=1).mean(),
                     "own affine: largest stretch against MB1": size.max()})
reg = pd.DataFrame(rows).round(3)
print("Alignment used (each run rigidly to the subject's MB1 run), and where an affine of each run to the T1 would have put the NAcc:")
print(reg.to_string(index=False))
print("Lowest correlation of a mean image with the MB1 image:", reg["r with MB1 image"].min())
''')
r('''    """The multi-band test with the scan order as participants.tsv lists it, and with the slice times as listed (MB1)."""''','''    """The multi-band test with the scan order as participants.tsv lists it, with the slice times as listed (MB1), and
    with each run aligned to the T1 by its own affine."""''')
r('''    b = ms.test(ms.summary({**runs, **listed}, ev, ORDER, voi), contrast, T, "mb")
''','''    b = ms.test(ms.summary({**runs, **listed}, ev, ORDER, voi), contrast, T, "mb")
    q = ms.summary(OWN, ev, ORDER, voi)
    o, d = ms.test(q, contrast, T, "mb"), ms.group_d(q, contrast)
''')
r('''MB1 slice times in stored order {fmt(b)}")''','''MB1 slice times in stored order {fmt(b)}; "
          f"each run's own affine {fmt(o)}, group d (a) {[round(float(d[mb][0]), 2) for mb in mp.MBS]}")''')
r('''ORDER, ORDER_LISTED = position(of_match), position(as_listed)
''','''ORDER, ORDER_LISTED = position(of_match), position(as_listed)
OWN = {k: {**r, "voi": r["voi_own"]} for k, r in runs.items()}            # variant of the alignment
''')
r('''print("MPFC with the other outcome contrasts:", {c: fmt(''','''print("With each run's own affine, O5 run:", {NAMES[v]: fmt(ms.test(ms.summary(OWN, ev, ORDER, v), "a" if v == "mpfc" else "ant", T, "order")) for v in ("ains", "nacc", "mpfc", "v1", "m1")})
print("MPFC with the other outcome contrasts:", {c: fmt(''')
# tidy number printing
s=s.replace("{[round(d[mb][0], 2) for mb in mp.MBS]}","{[round(float(d[mb][0]), 2) for mb in mp.MBS]}").replace("{[round(d[mb][1], 2) for mb in mp.MBS]}","{[round(float(d[mb][1]), 2) for mb in mp.MBS]}")
r('return d.groupby("mb").v.mean().round(3).tolist(), {','return [round(float(x), 3) for x in d.groupby("mb").v.mean()], {')
r('z1.round(2).tolist())','[round(float(x), 2) for x in z1])')
r('dict(zip(mp.MBS, ab.round(2).tolist()))','{mb: [round(float(x), 2) for x in row] for mb, row in zip(mp.MBS, ab)}')
r('print("order is coded", sorted(theirs.order.unique()))','print("order is coded", sorted(theirs.order.unique().tolist()))')
r('round(np.corrcoef(q[a], q[b])[0, 1], 2)','round(float(np.corrcoef(q[a], q[b])[0, 1]), 2)')
r('{k: round(v, 4) for k, v in out.items()}','{k: round(float(v), 4) for k, v in out.items()}')
open(p,'w').write(s)
E
v/bin/python build.py && time v/bin/python dev.py > dev.txt 2>&1; grep -n -A6 Traceback dev.txt
n=$(grep -n "Alignment used" dev.txt | cut -d: -f1); sed -n "$n,$((n+28))p" dev.txt; sed -n '/^Correlation over 36/,$p' dev.txt | head -330
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; sed -n '/claim:fig4-nacc-coeff/,/Table 2: 44/p' dev.txt; grep -A45 "max_shift_mm" dev.txt | tail -12
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/srirangarajan-2021.yaml'))
for c in d['claims']: print('##',c['id'],c.get('data'),'\n  E',c.get('expected'),'\n  C',c.get('criterion'))
E
sed -n 25,130p claims/srirangarajan-2021.yaml
```

```
real	0m40.557s
user	0m25.173s
sys	0m2.000s
Alignment used (each run rigidly to the subject's MB1 run), and where an affine of each run to the T1 would have put the NAcc:
subject  mb  r with MB1 image  own affine: NAcc moved by (mm)  own affine: largest stretch against MB1
 sub-01   4             0.981                           1.159                                    1.016
 sub-01   8             0.985                           0.811                                    1.000
 sub-02   4             0.975                           2.588                                    1.074
 sub-02   8             0.980                           0.775                                    1.030
 sub-03   4             0.982                           1.782                                    1.026
 sub-03   8             0.984                           0.456                                    1.005
 sub-04   4             0.979                           0.757                                    1.016
 sub-04   8             0.984                           0.885                                    1.012
 sub-05   4             0.976                           2.038                                    1.110
 sub-05   8             0.981                           1.603                                    0.998
 sub-06   4             0.987                           2.418                                    1.066
 sub-06   8             0.986                           0.568                                    1.024
 sub-07   4             0.976                           4.122                                    1.061
 sub-07   8             0.947                           0.951                                    1.036
 sub-08   4             0.980                           1.002                                    1.018
[... 342 more lines not kept]
```

```
##### ['claim:fig4-nacc-coefficient-not-lower']
Z maps (main), MB4 - MB1: voxels lower at p < 0.01 in clusters of 4 or more: 146 in the brain, 0 in the NAcc; lowest Z in the NAcc -1.93
Z maps (main), MB8 - MB1: voxels lower at p < 0.01 in clusters of 4 or more: 121 in the brain, 0 in the NAcc; lowest Z in the NAcc -2.10
   NAcc average MB1, 4, 8: [1.13, 0.714, 0.654]; MB4 t =  -1.35, p = 0.1594; MB8 t =  -1.81, p = 0.0625
coefficients (variant), MB4 - MB1: voxels lower at p < 0.01 in clusters of 4 or more: 97 in the brain, 0 in the NAcc; lowest Z in the NAcc -1.37
coefficients (variant), MB8 - MB1: voxels lower at p < 0.01 in clusters of 4 or more: 93 in the brain, 0 in the NAcc; lowest Z in the NAcc -1.39
   NAcc average MB1, 4, 8: [0.111, 0.085, 0.094]; MB4 t =  -0.75, p = 0.4229; MB8 t =  -0.60, p = 0.5232
NAcc mean Z at MB1 by subject: [1.5, -0.02, 1.22, 2.04, 1.65, 0.75, 1.61, 1.78, 1.51, 1.13, 0.59, -0.2]
Serial correlation, mean a, mean b, and share of voxels with a at the grid's limit of 0.8: {1: [0.27, -0.02, 0.08], 4: [0.69, -0.42, 0.63], 8: [0.68, -0.44, 0.6]}
##### ['claim:fig4-residual-sd-larger']
(a) standard deviation of the residuals: NAcc average MB1, 4, 8: [0.429, 1.073, 1.196]; MB4 t =  12.82, p = 0.0000; MB8 t =  15.99, p = 0.0000
  brain average: [0.518, 0.667, 0.71]
  share of voxels significantly larger at p < 0.01:
           brain  NAcc  MPFC   AIns     V1  left M1
MB4 - MB1  0.629   1.0   1.0  0.843  0.669    0.564
MB8 - MB1  0.692   1.0   1.0  0.843  0.733    0.629

(b) standard error of the coefficient: NAcc average MB1, 4, 8: [0.101, 0.127, 0.148]; MB4 t =   4.77, p = 0.0000; MB8 t =   6.23, p = 0.0000
  brain average: [0.128, 0.111, 0.114]
  share of voxels significantly larger at p < 0.01:
[... 95 more lines not kept]
```

```
## fig1-nacc-single-vs-multi elsewhere 
  E [{'quantity': 'weighted mean d, single-band', 'value': 2.39, 'tolerance': 0.239}, {'quantity': 'weighted mean d, multi-band', 'value': 0.64, 'tolerance': 0.064}] 
  C From Table 2, the weighted mean of the gain versus nongain anticipation effect sizes in each group. The weights are not stated in words. Standard errors are 1 over the square root of n (Results, Meta-analysis, paragraph 1) and a fixed effects model is named for the funnel plots (Methods, Meta-analysis), so inverse variance weights are used; on Table 2 they give the printed 2.39 and 0.64, and random effects weights do not (2.63 and 1.47). The printed standard error of Green et al. does not fit its printed N of 14, so weighting by N differs slightly. The test has 42 degrees of freedom, so it compares 44 values in two groups; the unweighted t-test with equal variances is used, which gives the printed 4.16 on Table 2. Reproduced when both means are within tolerance and the test gives p < 0.05 with single-band higher; partially reproduced when only the test holds.
## fig1-mpfc-single-vs-multi elsewhere 
  E [{'quantity': 'weighted mean d, single-band', 'value': 1.47, 'tolerance': 0.147}, {'quantity': 'd of the multi-band study', 'value': 0.44, 'tolerance': 0.044}] 
  C From the gain versus nongain outcome columns of Table 2, weighted as in fig1-nacc-single-vs-multi. Table 2 labels some outcome peaks ACC, VMPFC or Ant.Orb.Gyrus. Readings (a) all rows with an outcome effect size, (b) rows labelled MPFC or VMPFC only. Reproduced when both values are within tolerance under one reading. The paper reports no test.
## fig2-publication-bias elsewhere 
  E None 
  C Egger regression of effect size on standard error with a fixed effects model in the R package metafor (Methods, Meta-analysis), for each group on the anticipation columns of Table 2. The printed z values do not follow from Table 2 with that model (it gives about 7.5 and 19.5), so they are not targets; a mixed e
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "criterion\|partial\|assumed\|deviation\|borderline\|link claim\|seed_sens\|too_large\|handover" docs/protocol.md | cut -c1-420; cat attempts/fouke-2025-01.yaml | head -90; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -60 entries/fouke-2025/README.md; grep -n -A12 "fig3a-nacc-effect-size$" claims/srirangarajan-2021.yaml
```

```
18:  claim's statement, expected values or criterion. A method detail the file
111:   - `criterion`: how the claim will be judged, for any claim that is not
115:     form the denominator, which subset is meant), list in the criterion the
119:     ambiguity is recorded as a deviation.
121:     criterion's method (the selection, the measure, the test, windows,
124:     links, and the criterion says which. Search all of them before
126:   - A detail none of them fixes is recorded as a deviation that says so.
130:     is chosen), the criterion names the readings the paper's text allows,
138:     criterion names the test and threshold the paper used. The claim is
144:   - If a criterion turns out unable to decide (two candidates tied), break
145:     the tie as the paper's methods or code imply, record it as a deviation,
180:criterion's method is taken from the paper or its code, as cited; and that the
204:criterion. A method detail the claims file lacks is taken from the paper
211:blocked, `too_large` where the computation is what stopped it, saying how far
251:     They bring in no measurements. A link claim must confirm the names, and
257:     author writes. A link claim says how
264:     link claim in `depends_on`, so it is blocked when the link fails. When
266:     their notes say how the partial link bears on them. A label that
285:     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
305:   - `data_unreadable` and `too_large`.
[... 197 more lines not kept]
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
cd  grep -n -i "openneuro" -A14 docs/archives.md | sed -n 1,90p; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
if s:
    print(json.dumps(s.get('properties',{}).get('findings'),indent=0)[:2500]);print(json.dumps(s.get('properties',{}).get('outcomes'),indent=0)[:3000])
E
cd /tmp/claude/w; v/bin/python - <<'E'
import sys,json
sys.path.insert(0,'entries/srirangarajan-2021')
import midprep as mp
F=mp.snapshot()
for m in mp.MBS:
    d=json.loads(mp.get(F[f'task-MID_run-{m}_bold.json']['urls'][0]));print(m,{k:v for k,v in d.items() if 'Slice' not in k or k!='SliceTiming'})
print([n for n in F if n.endswith('.json')]);print(mp.get(F['README']['urls'][0]).decode()[:1500]);print(mp.table(F,'sub-01/func/sub-01_task-MID_run-1_events.tsv').head(3).to_string())
x=[n for n in F if 'events.json' in n]
for n in x: print(mp.get(F[n]['urls'][0]).decode()[:1500])
E
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cat > /tmp/claude/w/res.py <<'E'
from collections import defaultdict
NB='reproduce_srirangarajan_2021.ipynb'
FAIL='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
R,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
# deviations shared by the claims on the recordings
AF='AFNI cannot be installed from a Python lock file. Its steps are replaced by equivalents written for this entry and by ANTs for registration (listed in midprep.py).'
OR="Scan order is that of the authors' published table for the same subjects (osf.io/pef8g), as participants.tsv has it swapped for sub-09 and sub-10. The result with the listed order is shown."
SL='The slice times of the sidecars are reversed for the 11 subjects whose images are stored from the top of the head down. The paper does not mention slice order.'
AL='Multi-band runs are aligned rigidly to the subject\'s MB1 run, and that run to the T1 by an affine. An affine of every run to the T1, the plain reading of the Methods, was run first and misplaced some MB4 runs; it was replaced after its results had been seen, on the agreement of the images alone, and is shown as a variant.'
O2="O2 is read as (a), the pooled SD of single samples, because the authors' published table of per-run d follows that formula to within 3e-6."
COM=[AF,OR,SL,AL]
# id: (outcome, short name, sentence for the notebook (without "Result: "), notes, deviations, measured, flags)
O={}
def o(i,out,short,say,notes,dev=(),measured=None,**kw): O[i]=dict(out=out,short=short,say=say,notes=notes,dev=list(dev),measured=measured,**kw)

o('link-osf-subjects',P,"Runs of the dataset matched to the authors' published table",
 "partially reproduced.** In 35 of 36 runs every response time equals that of one run of the authors' table, at the same multi-band factor, and each dataset subject matches one OSF subject. In sub-12 MB8, 35 of 37 response times match, because that table ends after 69 of the run's 72 trials. So the rule holds in full for 11 of 12 subjects. Dataset sub-08, sub-09 and sub-10 are the authors' sub10, sub08 and sub09; the other numbers agree. The scan order of participants.tsv agrees with the authors' table for ten subjects and not for sub-09 and sub-10.",
 "35 of 36 runs match on every response time; sub-12 MB8 matches on 35 of 37, as the OSF table stops after 69 of its 72 trials. The rule holds in full for 11 of 12 subjects. Dataset sub-08, sub-09 and sub-10 are the authors' sub10, sub08 and sub09. mb_order disagrees with the authors' table for sub-09 and sub-10. The claims that use the scan order rest on this link but could not be given depends_on, as an author may not change them; the identity of every subject is settled, so the partial outcome does not weaken them.",
 )
o('fig3a-nacc-effect-size',P,'NAcc effect size falls with multi-band factor',
 "partially reproduced.** The NAcc contrast falls with multi-band factor (t = -2.15, p = 0.033; p from 0.022 to 0.044 over all readings and variants), as in the paper (t = -3.00, p = 0.004). Group d is lower at MB4 and MB8 than at MB1 under both formulas, but not in the paper's order: 3.00, 1.94, 2.32 by (a) and 2.10, 1.57, 1.85 by (b), where the paper has 1.98, 1.77, 1.21. Under no reading are the three values within tolerance. Pairwise, MB8 differs from MB1 (p = 0.004) and MB4 does not (p = 0.19). The criterion names no outcome for a test that holds with MB4 and MB8 out of order; the effect is present and holds in part, so partially reproduced is the protocol's word for it.",
 "Multi-band factor t = -2.15, p = 0.033 (0.022 to 0.041 over O4, O5, O6 and O9; 0.044 with the listed scan order, 0.037 with slice times as listed, 0.043 with an affine per run). Group d for MB1, MB4, MB8 is 3.00, 1.94, 2.32 (O1 a) and 2.10, 1.57, 1.85 (O1 b). Both multi-band values are below MB1, but MB8 is above MB4, and the values are not within tolerance. Pairwise MB1 with MB4 p = 0.19, MB1 with MB8 p = 0.004. Run on the authors' own published table, the same code gives their t = -3.00, p = 0.004 and their d values, so the difference lies in the preprocessing or the VOI.",
 COM+["The criterion has no outcome for a test that holds while d is not in the order MB1, MB4, MB8. The protocol's definition of partially reproduced (the effect holds only in part) is applied."],[3.00,1.94,2.32])
o('fig3a-mpfc-effect-size',P,'MPFC outcome effect size does not depend on multi-band factor',
 "partially reproduced.** Multi-band factor has no significant effect on the MPFC outcome contrast (t = -0.28, p = 0.77), as in the paper (p = 0.70), and d is highest at MB1. The d values are far from the paper's 1.44, 1.09 and 0.88: with the contrast of the Methods they are 0.02, -0.47 and -0.20, so there is no outcome effect here for multi-band to reduce. The code's contrast (hits minus misses) gives 0.87, 1.05 and 1.02, closer to the paper, with no effect of multi-band factor either (p = 0.55).",
 "Contrast of the Methods (+$5 minus +$0, all trials): multi-band factor t = -0.28, p = 0.77; d 0.02, -0.47, -0.20 (O1 a). There is no MPFC outcome response at any protocol with this contrast, so the absence of a protocol effect says little. +$5 hits minus +$0 hits: p = 0.82, d 0.53, -0.12, 0.65. The code's hits minus misses: p = 0.55, d 0.87, 1.05, 1.02. No reading puts the three values within tolerance.",
 COM,[0.02,-0.47,-0.20])
o('fig3a-control-vois',P,'AIns, V1 and left M1 effect sizes exceed 1.5 and do not depend on multi-band factor',
 "partially reproduced.** Multi-band factor has no significant effect in AIns (p = 0.22) and left M1 (p = 0.090; 0.062 to 0.19 over readings and variants), but it has one in V1 (t = -3.08, p = 0.003, and p below 0.01 under every reading). By formula (a) seven of nine d values exceed 1.5; V1 and left M1 at MB8 are 1.17 and 1.12. By (b) one does.",
 "AIns t = -1.20, p = 0.22; left M1 t = -1.67, p = 0.090; V1 t = -3.08, p = 0.003. Group d (O1 a) AIns 2.12, 2.05, 2.07; V1 1.95, 1.99, 1.17; M1 1.76, 2.05, 1.12. The test holds in two of three VOIs. The paper's supplement also finds a V1 effect in its model with filters. On the authors' table the same code gives V1 p = 0.067.",
 COM)
o('order-effects',P,'Scan order affects the AIns only',
 "partially reproduced.** Scan order has no significant effect in NAcc, MPFC, V1 and left M1 (p = 0.098 or more with order as a number), as in the paper. In the AIns the coefficient is positive as in the paper, but it does not reach significance under any reading (t = 1.77 to 1.91, p = 0.054 to 0.077; paper t = 2.44, p = 0.016).",
 "AIns t = 1.77, p = 0.074 (O5 a) and t = 1.91, p = 0.054 (O5 b); normal test 0.077 and 0.056. NAcc p = 0.37, MPFC 0.26, V1 0.098, left M1 0.35. With the listed scan order the AIns gives p = 0.10 and 0.074. On the authors' table the same code gives their AIns t = 2.44, p = 0.016, but NAcc t = 1.59, p = 0.107 and V1 t = 1.30, p = 0.18, where the text says below 1.26 and p > 0.20.",
 COM)
o('fig3b-single-band-responses',R,'At MB1, all five VOIs respond more to large gain',
 "reproduced, with the code's contrast for the MPFC.** At MB1 the response is higher for +$5 than for +$0 in NAcc, AIns, V1 and left M1 (p at most 0.0001; 10 to 12 of 12 subjects). In the MPFC it is higher for hits than for misses (t = 3.17, p = 0.005), the contrast this figure's code tests, but not for +$5 against +$0 outcomes (p = 0.95; hits only, p = 0.11). The same holds at MB4 and MB8.",
 "MB1, condition t (p): NAcc 7.29, AIns 5.10, V1 4.66, left M1 4.27, all p <= 0.00011. MPFC by O3 a t = 0.06, p = 0.95; b t = 1.61, p = 0.11; c t = 3.17, p = 0.005. Under a or b four of five VOIs hold, which would be partially reproduced.",
 COM+["For the MPFC the outcome rests on O3 reading (c), hits minus misses. It is taken because the code that goes with this figure tests that contrast, and because the criterion names it as a reading."],assumed=True)
o('tables2-nacc-activity',N,'Mean NAcc activity by condition (Table S2)',
 "not reproduced.** One of the six means is within tolerance under every reading. For +$5 they are 0.237, 0.248 and 0.226 percent, where the paper falls from 0.19 to 0.15 and 0.12; for +$0 they are -0.026, 0.049 and 0.052, where the paper has -0.01, 0.01 and 0.02. The direction across protocols of +$0 is as in the paper. That of +$5 is not.",
 "+$5 0.237, 0.248, 0.226; +$0 -0.026, 0.049, 0.052 at MB1, MB4, MB8. One of six within tolerance under every combination of O5, O6 and O9. Here the smaller contrast at MB4 and MB8 comes from a higher +$0 response, in the paper mostly from a lower +$5 response. Differences between AFNI and the replacements used here may contribute; over the 36 runs, +$5 means correlate 0.71 and +$0 means 0.52 with the authors' table.",
 COM,[0.237,0.248,0.226,-0.026,0.049,0.052])
o('figs1-high-frequency-peak',R,'Peak between 0.7 and 1 Hz in the multi-band NAcc spectrum',
 "reproduced, resting on the criterion's rule.** In the periodogram averaged over subjects, the highest power above 0.2 Hz is at 0.967 Hz for MB4 and 0.921 Hz for MB8. In single subjects the highest peak lies between 0.7 and 1 Hz in 6 of 12 at MB4 and 2 of 12 at MB8; most of the others peak near 0.3 Hz, where breathing is expected.",
 "Mean periodogram peak above 0.2 Hz 0.967 Hz (MB4) and 0.921 Hz (MB8); Welch spectra 0.977 and 0.914 Hz. Single subjects 6 of 12 (MB4) and 2 of 12 (MB8), so reading (b) fails at MB8.",
 COM[:1]+COM[2:]+["The paper judges by eye and states no rule. The criterion's reading (a), the peak of the mean periodogram, is assumed."],assumed=True)
o('figs3-filtering-no-effect',R,'Low-pass filtering does not change the contrast',
 "reproduced.** The filter has no significant effect in any VOI with the first readings (|t| at most 0.14, all p above 0.88), and its product with multi-band factor has none (p at least 0.67). With per-run d as the outcome and the filter as levels the filter stays above p = 0.29, but in a variant without the product term it raises d in the NAcc (p = 0.002) and the AIns (p = 0.018), as less noise within a run gives a larger d.",
 "144 observations per VOI. Filter in Hz on the contrast, NAcc t = -0.14, p = 0.89; MPFC 0.94, AIns 0.95, V1 0.99, M1 0.99. Without the product term, per-run d rises with filter level in the NAcc (p = 0.0016) and AIns (p = 0.018); the paper's table has the product term.",
 COM)
o('figs3-scan-effect-persists',R,'Multi-band effect in NAcc and V1 persists with filtering',
 "reproduced.** In the model with filters, multi-band factor lowers the contrast in the NAcc (t = -2.38, p = 0.017) and V1 (t = -3.43, p = 0.0006); AIns and MPFC show no effect (p = 0.24 and 0.60), and left M1 is at p = 0.054. NAcc and V1 hold under all four readings.",
 "NAcc t = -2.38, p = 0.017 (paper -3.07, 0.002); V1 t = -3.43, p = 0.0006 (paper -2.66, 0.008). M1 p = 0.054, MPFC 0.60, AIns 0.24 (paper 0.087, 0.287, 0.366). With the filter as levels M1 also falls (p = 0.028). The model treats the four filter settings of a run as separate observations, as the paper's does.",
 COM)
NR='The paper gives no rule for this row of the figure. The criterion\'s rule, with p < 0.01, is assumed.'
o('fig4-mean-and-sd-lower',R,'Signal mean and SD are lower in multi-band runs',
 "reproduced, resting on the criterion's rule.** The brain average of the mean signal is 2059 at MB1, 815 at MB4 and 841 at MB8, and that of the standard deviation 14.1, 5.6 and 6.1 (all pairwise t beyond -12). Both are significantly lower in over 94% of voxels. If the first 100 volumes include the calibration volumes (O7 b), the standard deviation is higher in multi-band runs, as it then measures the approach to steady state.",
 "Mean 2058.6, 815.2, 841.3; SD 14.05, 5.57, 6.07. Share of voxels lower at p < 0.01, mean 100% and 100%, SD 98.7% and 94.2%. Detrended SD 97.6% and 91.5%. With O7 b the SD is 65.5, 75.9, 72.0, higher at MB4 and MB8, and the claim would hold for the mean only.",
 COM+[NR,'O7 is read as (a), after the calibration volumes are dropped. Volumes before steady state are not meant to enter an estimate of noise, and the Methods drop them first.'],assumed=True)
o('fig4-tsnr-subcortical',R,'TSNR is lower in multi-band runs, above all subcortically',
 "reproduced, resting on the criterion's rule.** NAcc TSNR falls from 191 at MB1 to 97 at MB4 and 84 at MB8 (both p < 0.0001). All NAcc voxels are significantly lower at both, against 21% in V1 and 2 to 3% in left M1. Detrending keeps the pattern (100% against at most 37%). With the calibration volumes included (O7 b) TSNR is lower in all VOIs alike, and only the first part would hold.",
 "NAcc 191.0, 97.4, 84.1. Share of voxels lower at p < 0.01 for MB4 and MB8, NAcc 100%, 100%; V1 21.1%, 21.1%; M1 1.8%, 2.9%; AIns 18%, 16%. With O7 b all VOIs are at 100% and the specificity cannot be judged.",
 COM+[NR,'O7 is read as (a), after the calibration volumes are dropped, for the reason given in fig4-mean-and-sd-lower.'],assumed=True)
o('figs4-downsampled-tsnr',R,'The TSNR loss remains after downsampling to 2 s',
 "reproduced, resting on the criterion's rule.** With multi-band volumes averaged to 2 s over the whole run, NAcc TSNR is 149, 109 and 92 (both p < 0.0001). 84% and 92% of NAcc voxels are significantly lower, against none in V1 and 0% and 5% in left M1. The pattern is the same after detrending and at Z beyond 3.29.",
 "NAcc 149.0, 108.6, 91.8. Share lower at p < 0.01 NAcc 84%, 92%; V1 0%, 0%; M1 0%, 4.7%. Detrended NAcc 80%, 92%; V1 1.2%, 1.2%; M1 2.5%, 2.5%.",
 COM+[NR],assumed=True)
o('fig4-nacc-coefficient-not-lower',R,'NAcc activation coefficients are not significantly lower',
 "reproduced.** No cluster of voxels with significantly lower coefficients overlaps the NAcc at MB4 or MB8, for Z maps or raw coefficients. The NAcc average Z does fall, from 1.13 to 0.71 and 0.65, without reaching significance (p = 0.16 and 0.063), so this is an absence of evidence in 12 subjects more than evidence of no difference.",
 "No NAcc voxel in a surviving cluster; lowest voxel Z -1.93 (MB4) and -2.10 (MB8) against a threshold of -2.58. VOI average Z 1.13, 0.71, 0.65 (p = 0.16, 0.063); coefficient 0.111, 0.085, 0.094 (p = 0.42, 0.52). In 60% or more of voxels at MB4 and MB8 the serial correlation parameter is at the limit of the default grid of 3dREMLfit, so those Z values may be too high.",
 COM)
o('fig4-residual-sd-larger',R,'Residual SD is larger in multi-band runs, above all in the NAcc',
 "reproduced, resting on the criterion's rule.** The residual standard deviation in the NAcc is 0.43, 1.07 and 1.20 percent at MB1, MB4 and MB8 (both p < 0.0001). It is significantly larger in all NAcc voxels, against 67% and 73% in V1 and 56% and 63% in left M1. The standard error of the coefficient gives a sharper contrast (48% and 84% of the NAcc, at most 2% in V1 and left M1).",
 "NAcc residual SD 0.429, 1.073, 1.196; share larger NAcc 100%, 100%; V1 66.9%, 73.3%; M1 56.4%, 62.9%. Standard error NAcc 0.101, 0.127, 0.148; share NAcc 48%, 84%; V1 0%, 0%; M1 1.5%, 1.8%. The criterion holds under both readings.",
 COM+[NR],assumed=True)
o('fig5-mediation-paths',R,'Multi-band lowers d and TSNR, and TSNR predicts d',
 "reproduced.** Multi-band factor lowers per-run d (t = -3.64, p = 0.0005) and NAcc TSNR (t = -8.60, p < 0.0001), and TSNR predicts d (t = 4.82, p < 0.0001); the paper has -3.25, -7.48 and 4.25. All three hold with and without detrending, with either reading of O4, O5, O7 and O9, and with the scan order as listed.",
 "t = -3.64, -8.60, 4.82. With trial averages in place of samples for d (O2 b) -2.18, -8.60, 2.42, all p < 0.05. Only O2 b together with O7 b fails for one path (TSNR on d, p = 0.098).",
 COM+[O2])
o('fig5-direct-effect',R,'With TSNR in the model, the direct effect of multi-band is gone',
 "reproduced.** With TSNR in the model, the effect of multi-band factor on d falls from t = -3.64 (p = 0.0005) to t = -0.23 (p = 0.81). It is not significant under any reading shown.",
 "Without TSNR t = -3.64, p = 0.0005, beta -0.079; with TSNR t = -0.23, p = 0.81, beta -0.008. Other readings p = 0.11 to 0.80. The 36 values cannot exclude a small direct effect.",
 COM+[O2])
o('fig5-acme',R,'TSNR mediates the multi-band effect on NAcc d',
 "reproduced, resting on an assumption.** The average causal mediation effect is -0.070 (95% interval -0.134 to -0.012, p = 0.018) and carries 89.3% of the total effect; the paper has -0.046 and 88.54%. The direct effect is not significant (p = 0.78). All five seeds agree (-0.070 to -0.072; 88.4 to 90.8%). If the first 100 volumes include the calibration volumes (O7 b), or d is computed from trial averages (O2 b), the mediation is not significant (p = 0.34 and 0.35).",
 "ACME -0.0704 [-0.1340, -0.0118], p = 0.018, share 89.3%. Over five seeds ACME -0.0717 to -0.0703, share 88.4 to 90.8%, p 0.013 to 0.019. No detrending -0.069, 87.8%; listed scan order -0.067, 87.8%. O7 b -0.025, p = 0.34; O2 b -0.043, p = 0.35. Mediation on 36 values does not show cause, as TSNR was not manipulated apart from the protocol.",
 COM+[O2,"O7 is read as (a), volumes after the calibration period. Readings a and b give different outcomes; (a) is assumed because the Methods drop the calibration volumes first, and they are not at steady state.","R's mediation package is replaced by its quasi-Bayesian algorithm written in Python (midstats.py), with 3000 simulations and the seed the protocol prescribes, in place of 1371."],[-0.0704,89.318],assumed=True)
o('figs5-downsampled-mediation',R,'The mediation holds with downsampled TSNR',
 "reproduced, resting on an assumption.** With detrended TSNR of 2 s averages the mediation effect is -0.065 (p = 0.019), inside the paper's interval of -0.08 to -0.001, and the direct effect is not significant (p = 0.67). All five seeds agree. Without detrending it is -0.036 and not significant (p = 0.16).",
 "ACME -0.0650 [-0.1221, -0.0115], p = 0.019; -0.0653 to -0.0650 over five seeds, p 0.013 to 0.022; direct effect t = -0.42, p = 0.67. Without detrending ACME -0.036, p = 0.15 to 0.17 over five seeds, which would be not reproduced. Paths -3.64, -8.41, 4.83 (paper -3.25, -8.73, 4.01).",
 COM+[O2,"Whether the downsampled TSNR was detrended is not stated. It is assumed, as the code does so for the main mediator (column mean/sd_detrend), and the outcome depends on it.","R's mediation package is replaced by its quasi-Bayesian algorithm written in Python, as for fig5-acme."],assumed=True)
T2="Table 2 was read from the full text in PubMed Central (PMC8626533)."
o('fig1-nacc-single-vs-multi',R,'Published NAcc effect sizes are larger in single-band studies',
 "reproduced.** The weighted means are 2.39 for 35 single-band and 0.64 for 9 multi-band samples, as printed, and the unweighted test gives t(42) = 4.16, p = 0.0002. The multi-band mean is dominated by one sample of 2222 people; without it the mean is 1.49.",
 "2.390 and 0.640; t(42) = 4.16, p = 0.00016. Unweighted means 2.63 and 1.47. Without the sample of 2222 the multi-band weighted mean is 1.49.",[T2],[2.390,0.640])
o('fig1-mpfc-single-vs-multi',R,'Published MPFC outcome effect sizes, single-band against multi-band',
 "reproduced.** The weighted mean over all 18 single-band rows with an outcome effect is 1.47, and the one multi-band value is 0.44, as printed. With only the 12 rows labelled MPFC or VMPFC the mean is 1.43, also within tolerance. One study on one side allows no test.",
 "1.469 (18 rows), 1.430 (12 rows labelled MPFC or VMPFC), and 0.441 for the one multi-band study.",[T2],[1.469,0.441])
o('fig2-publication-bias',R,'Publication bias is stronger in multi-band studies',
 "reproduced.** With the fixed effects model of the Methods, effect size rises with standard error in both groups (z = 7.55 and 19.50) and more so in multi-band studies, by the difference of z values (11.95) and of slopes (z = 13.6). The z values are not the printed 2.64 and 5.64. In a mixed effects model the single-band association is not significant (z = 1.30, p = 0.20).",
 "Fixed effects z = 7.55 and 19.50, difference (a) 11.95, (b) 13.60, all p < 1e-13. Mixed effects z = 1.30 (p = 0.20) and 5.02, difference (a) 3.73 (p = 0.0002), (b) 1.45 (p = 0.15).",[T2,"metafor is replaced by the same weighted regression written in Python (meta.py)."])
o('meta-brand-field-strength',R,'Scanner brand and field strength do not matter',
 "reproduced.** Neither brand (F(2,41) = 0.039, p = 0.96) nor field strength (t(42) = 0.25, p = 0.80) has an effect, and the five group means agree with the printed ones. The printed F of 2.15 does not follow from Table 2.",
 "Means Siemens 2.377, GE 2.451, Philips 2.343, 1.5 T 2.456, 3.0 T 2.378. Brand F = 0.039, p = 0.96; field t = 0.25, p = 0.80.",[T2],[2.377,2.451,2.343,2.456,2.378])
o('meta-peak-location',B,'Peak locations do not differ between single-band and multi-band studies','','The test needs the peak coordinates of the 44 samples. Table 2 does not print them, and neither the supplement nor the files of the OSF project (osf.io/pef8g, which the claims file names as the place of the data) hold them; meta_analysis_data.csv there has the columns of Table 2 only. The protocol does not allow data_missing for a claim marked elsewhere, so other is used. Collecting the coordinates again from the 44 papers would be a new meta-analysis.',blocked_by='other')
o('meta-age-trend',R,'Adolescents tend to show smaller effects than adults',
 "reproduced.** Mean d is 1.91 in 8 adolescent and 2.51 in 36 adult samples, t(42) = 1.80, p = 0.078, a trend as the paper says.",
 "1.905 and 2.507; t(42) = 1.80, p = 0.078.",[T2],[1.905,2.507])
o('meta-covariates',R,'Effect size against publication date, sample size and flip angle',
 "reproduced.** r is -0.42 for year (p = 0.005), -0.31 for sample size (p = 0.038) and 0.36 for flip angle (p = 0.016). Voxel size has no significant association (r = 0.18, p = 0.25); the paper prints -0.03 for it, which Table 2 does not give.",
 "Year -0.420, N -0.313, flip angle 0.360; voxel size r = 0.176, t = 1.16, p = 0.25.",[T2],[-0.420,-0.313,0.360])
o('table3-ancova-band',R,'Band is the only significant term of the ANCOVA',
 "reproduced.** Band gives F(1,37) = 7.64, p = 0.009, and no other term has p below 0.21. On the authors' OSF table, where one study has another year, F is the printed 7.676.",
 "F = 7.638, p = 0.0089 on Table 2; 7.676, p = 0.0087 on the OSF table (Demidenko et al. 2020 in place of 2021).",[T2],[7.638])
o('meta-mb-factor',R,'Effect size against multi-band factor in nine studies',
 "reproduced.** Pearson r = -0.40, p = 0.28 over nine samples; Spearman -0.34, p = 0.37. Nine samples give this test little power.",
 "Pearson -0.404, p = 0.28; Spearman -0.343, p = 0.37.",[T2],[-0.404])
RES={i:'**Result: '+v['say'] for i,v in O.items() if v['out']!=B}
W={R:'Reproduced',P:'Partially reproduced',N:'Not reproduced',B:'Blocked'}
import yaml
ORDER_=[c['id'] for c in yaml.safe_load(open('claims/srirangarajan-2021.yaml'))['claims']]
assert set(ORDER_)==set(O),set(ORDER_)^set(O)
lab=lambda v:W[v['out']]+(' (assumption)' if v.get('assumed') else '')
TABLE='| Claim | Outcome |\n|---|---|\n'+'\n'.join(f"| `{i}`: {O[i]['short']} | {lab(O[i])} |" for i in ORDER_)
HEADER=f'''# Srirangarajan et al. (2021): multi-band imaging and mesolimbic reward signals

Tests the claims of Srirangarajan, Mortazavi, Bortolini, Moll and Knutson, "Multi-band FMRI compromises detection of mesolimbic reward responses", NeuroImage 2021 (doi:10.1016/j.neuroimage.2021.118617).

- **Dataset**: OpenNeuro ds003858, snapshot 1.0.1 (doi:10.18112/openneuro.ds003858.v1.0.1). The paper cites no version, so the newest is pinned. 1.0.0 is the only other one; the images and event files are the same in both (shown below).
- **Text**: the claims file was written from the paper's full text, its supplement, and the analysis code and preregistration in the OSF project pef8g.
- **Reading**: each file is streamed from the address OpenNeuro gives for the snapshot, which names the version of the file. The id of each file read is printed in the data check.
- **Helpers**: `midprep.py` (loading, preprocessing, maps), `midstats.py` (effect sizes, mixed models, mediation), `meta.py` (Table 2 and the authors' published tables). Letters such as M6 and O3 are the shared methods and open details at the head of `claims/srirangarajan-2021.yaml`.
- **From outside**: atlases named by the paper; Table 2 for the meta-analysis claims; the authors' published tables (osf.io/pef8g), which show who each subject is and settle some definitions. No imaging measure is taken from them.

| Claim | Here |
|---|---|
'''.replace('**Dataset**','Dataset').replace('**Text**','Text').replace('**Reading**','Reading').replace('**Helpers**','Helpers').replace('**From outside**','From outside')+'\n'.join(f"| `{i}`: {O[i]['short']} | {'blocked (peak coordinates not public)' if O[i]['out']==B else 'tested'} |" for i in ORDER_)
NOTES=defaultdict(lambda:'TODO')
NOTES.update({
'check':'## Data check\n\nFiles, versions, shapes, events, motion, registration and clocks, each compared with what the files and the paper say.',
'after_check':'''The files hold what the claims file describes: 12 subjects with one run each at multi-band factor 1, 4 and 8, 884 s per run with the first trial at 12 s, and 72 trials, 12 per condition. Repetition times in headers, sidecars and the paper agree. No image is deposited twice, and no two runs share a V1 time course. Every run moves by more than 1 mm between volumes at most once, so the preregistered exclusion removes no one, and no condition has under 30% hits. MB4 runs have 32 slices and miss part of the cerebellum or the top of the head.

The event times predict V1 best when shifted by 0 to 2 s. An offset of a second is expected when a standard response shape is used, so each run's images and events are consistent with one clock; the weakest run has r = 0.17, so this is support and not proof.

Alignment: every multi-band mean image correlates 0.947 or more with the subject's MB1 image. An affine of each run to the T1 was tried first. It stretched some MB4 runs by up to 11% and would have put the NAcc up to 4.1 mm elsewhere. The alignment was changed on these measures, not on the results, though results with the first one had been seen. The VOI time courses of the first one are kept as a variant ("own affine").''',
'findings':'''Three problems, and how each is handled:

- The 24 $0 trials of sub-10 run-1 carry no sign, so +$0 and -$0 cannot be told apart in that file. All 36 runs use one trial sequence (the amounts and the 48 signs of this run agree with it), so the labels are restored from it.
- `mb_order` of participants.tsv is swapped for sub-09 and sub-10. Response times identify each subject in the authors' table, whose scan order is used. The listed order is shown as a variant. Gender and age follow the same rows, so those of sub-08, sub-09 and sub-10 may belong to one another; the files cannot settle that.
- The SliceTiming lists fit sub-01 only. In all 33 runs of the other subjects, stored from the top of the head down, the reversed list makes neighbouring slices agree better. The MB1 differences are small (0.004 to 0.055), the MB4 ones large. The reversed list is used for those subjects, and MB1 with the list as stored is shown as a variant.''',
'defs':'''### Definitions taken from the authors' tables

The claims file leaves some definitions open (O1, O2, O4). The authors' published tables hold both the inputs and the results of these formulas, so the formula can be checked. The same tables serve to test the statistics written for this notebook.''',
'after_defs':'''The tables follow windows of 6 up to 10 s and 12 up to 14 s, O1 (a), O2 (a), and order as a number. On them, the mixed models here give the paper's t values for the NAcc, the MPFC, the AIns order effect and the three mediation paths. So where results below differ from the paper, the statistics are not the reason. Two printed statements do not follow from the tables: order has p = 0.107 in the NAcc and 0.183 in V1, where the text says p > 0.20.''',
'direct':'Every test uses 36 values, one per subject and protocol. First readings of the open details are the main result; the other readings are shown with each claim. Per-run values are also compared with the authors\' published ones.',
'maps':'Maps are on the 3.4 mm MNI grid, over voxels covered by all 36 runs (43,331 of 47,956). Z comes from paired comparisons over the 12 subjects with the error term of a two-way ANOVA (M9). 2.576 is p < 0.01.',
'med':'The code of Figure 5 is followed (Figure5_mediation.Rmd): NAcc TSNR of the first 100 volumes, detrended, over 100 and centred.',
'meta':'These claims use no data of ds003858. Table 2 of the paper is read from PubMed Central, and compared with the table the authors deposited.',
'peak':'Blocked. The test needs the peak coordinates of the 44 samples. Table 2 does not print them, and neither the supplement nor any file of the OSF project holds them.'})
from collections import Counter
n=Counter(v['out'] for v in O.values())
DIFF='''- AFNI is replaced by equivalents in Python and ANTs, as it cannot be installed from a lock file. Per-run NAcc d correlates 0.78 with the authors' values, V1 0.95, MPFC 0.61.
- Multi-band runs are aligned through the subject's MB1 run, with an affine per run to the T1 as a variant.
- Scan order comes from the authors' table, and slice times are reversed for 11 subjects, because of the problems in the files described above. Variants with the files as given leave every outcome that was tested with them the same.
- The paper does not say how CSF and white matter VOIs were drawn, how the NAcc atlas was cut, or whether downsampled TSNR was detrended.'''
FIND='''- `mb_order` in participants.tsv is swapped for sub-09 and sub-10, and the demographics of sub-08 to sub-10 are in doubt.
- Trial labels of sub-10 run-1 are mangled, and +$0 and -$0 are not distinguished there.
- SliceTiming is given once for all subjects and fits only the storage order of sub-01.'''
SUMMARY=f'''## Summary

{TABLE}

{n[R]} claims are reproduced, {n[P]} partially, {n[N]} not, and {n[B]} is blocked. Of these, one is a link claim of the registry, and nine, the blocked one among them, rest on published studies and not on this dataset.

{FAIL}

The main conclusion holds on these data: multi-band acquisition lowers TSNR in the nucleus accumbens far more than in visual or motor cortex, the NAcc gain contrast falls with multi-band factor, and TSNR accounts for that statistically. Three parts do not match. The NAcc effect size is no lower at MB8 than at MB4. V1 falls with multi-band factor as well, so the loss of contrast is not special to the NAcc. And the MPFC shows no response to gain outcomes with the contrast the Methods describe.

Differences from the paper's method:

{DIFF}

Found about the dataset:

{FIND}'''
E
cd /tmp/claude/w; python3 - <<'E'
p='build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r('''"differs": {s: as_listed[s] != of_match[s] for s in SUBJECTS}}).to_string())
''','''"differs": {s: as_listed[s] != of_match[s] for s in SUBJECTS}}).to_string())
print("Acquisition times in the sidecars, which come from one subject (order 481, as listed for sub-01):", {mb: sidecars[mb]["AcquisitionTime"][:8] for mb in mp.MBS})
''')
r('''ax[0, 0].legend(frameon''','''for o in ("run", "all"):
    q = {v: ms.summary(runs, ev, ORDER_LISTED, v, outlier=o).query("mb == 1") for v in mp.VOIS}
    p = {}
    for v, c in (("nacc", "ant"), ("ains", "ant"), ("v1", "ant"), ("m1", "ant"), ("mpfc", "c")):
        L = pd.concat([q[v].assign(value=q[v][c + "_hi"], condition=1), q[v].assign(value=q[v][c + "_lo"], condition=-1)])
        p[NAMES[v]] = round(ms.test(L, "value", ["condition", "order"], "condition")["p"], 5)
    print(f"p at MB1 with the scan order as listed, O5 {o} (MPFC by O3 c): {p}")
ax[0, 0].legend(frameon''')
r('''        a.text(i, max(d[mb][0], 0) + 0.05, f"{d[mb][0]:.2f}", ha="center", fontsize=8, color="#333333")
        p =''','''        p =''')
r('''        top = max(top, d[mb][0], p)''','''        a.text(i, max(d[mb][0], p, 0) + 0.06, f"{d[mb][0]:.2f}", ha="center", fontsize=8, color="#333333")
        top = max(top, d[mb][0], p)''')
# the finding cells must run alone: give each what it needs
open(p,'w').write(s)
E
cp dev.txt dev_prev.txt; v/bin/python build.py && v/bin/python dev.py > dev.txt 2>&1; grep -n -A6 Traceback dev.txt; diff dev_prev.txt dev.txt | head -40
cat > /tmp/claude/w/numcheck.py <<'E'
# every number in a Result must be printed (to rounding) in that claim's cell or anywhere earlier
import re
from res import O
t=open('/tmp/claude/w/dev.txt').read();sec=dict(re.findall(r"##### \['claim:([\w-]+)'\]\n(.*?)(?=\n#####|\Z)",t,re.S))
for i,v in O.items():
    if not v['say']: continue
    body=sec[i]+(sec.get('figs3-filtering-no-effect','') if i=='figs3-scan-effect-persists' else '')
    nums=[float(x) for x in re.findall(r'-?\d+\.\d+(?:e-?\d+)?',body)]+[float(x) for x in re.findall(r'(?<![\d.])-?\d+(?![\d.])',body)]
    for lbl,txt in (('say',v['say']),('notes',v['notes'])):
        bad=[]
        for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',txt):
            d=len(x.split('.')[1]) if '.' in x else 0;f=float(x)
            if d==0 and abs(f)<20: continue
            if not any(abs(abs(n*k)-abs(f))<=0.5001*10**-d for n in nums for k in (1,100)): bad.append(x)
        if bad: print(i,lbl,bad)
E
v/bin/python numcheck.py
```

```
2c2
< ds003858 snapshot 1.0.1: 93 files; metadata, events and atlases read in 8 s
---
> ds003858 snapshot 1.0.1: 93 files; metadata, events and atlases read in 7 s
220a221
> Acquisition times in the sidecars, which come from one subject (order 481, as listed for sub-01): {1: '14:50:10', 4: '14:17:58', 8: '14:34:9.'}
499a501,502
> p at MB1 with the scan order as listed, O5 run (MPFC by O3 c): {'NAcc': 0.0, 'AIns': 1e-05, 'V1': 3e-05, 'left M1': 0.00012, 'MPFC': 0.00526}
> p at MB1 with the scan order as listed, O5 all (MPFC by O3 c): {'NAcc': 0.0, 'AIns': 1e-05, 'V1': 6e-05, 'left M1': 9e-05, 'MPFC': 0.00339}
order-effects notes ['1.59', '0.107', '1.30', '0.18']
tables2-nacc-activity notes ['36', '0.71', '0.52']
fig4-tsnr-subcortical say ['0.0001']
figs4-downsampled-tsnr say ['0.0001']
fig4-nacc-coefficient-not-lower notes ['-2.58']
fig4-residual-sd-larger say ['0.0001']
fig5-direct-effect notes ['36']
fig5-acme say ['95']
fig5-acme notes ['36']
meta-brand-field-strength say ['2.15']
meta-covariates say ['-0.03']
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; python3 - <<'E'
p='res.py';s=open(p).read()
for a,b in (('0.062 to 0.19 over readings and variants','0.062 to 0.23 over readings and variants'),('miss part of the cerebellum or the top of the head','miss the lowest part of the cerebellum')):
    assert s.count(a)==1,a;s=s.replace(a,b)
open(p,'w').write(s)
E
cat > rec.py <<'E'
import yaml,textwrap,sys
from res import *
ROOT='';E=ROOT+'entries/srirangarajan-2021/'
class D(yaml.SafeDumper): pass
D.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.increase_indent(self,flow,True)
dump=lambda x:yaml.dump(x,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
DS={'archive':'openneuro','id':'ds003858','version':'1.0.1','doi':'10.18112/openneuro.ds003858.v1.0.1','relation':'primary'}
f=lambda kind,st,**k:{'kind':kind,'statement':st,**k}
dat=lambda sev,cell:{'about':'data','severity':sev,'versions':['1.0.0','1.0.1'],'notebook':NB,'output':cell}
findings=[
f('metadata_error',"participants.tsv gives the scan order (mb_order) of sub-09 and sub-10 the wrong way round. Response times match each dataset subject to one subject of the authors' published trial table (osf.io/pef8g) exactly, and that table has order 814 for sub-09 (listed 148) and 148 for sub-10 (listed 814). Dataset sub-08, sub-09 and sub-10 are the authors' sub10, sub08 and sub09, and participants.tsv appears to follow the authors' numbering, so gender and age of these three subjects may be misassigned too, which the files cannot settle. Nothing in the dataset shows the error.",**dat('critical','finding-scan-order')),
f('metadata_error',"One SliceTiming list per protocol serves all subjects, and it fits the storage order of sub-01 only. Images of sub-01 are stored from the bottom of the head up, and those of the other 11 subjects from the top down. In all 33 runs of those 11, neighbouring slices agree better after correction with the reversed list, clearly at MB4 and by small margins at MB1. Applied as stored, a slice's time is wrong by up to 0.98 s at MB1 and 0.38 s at MB4. In this analysis the choice changed no outcome it was tried on (MB1).",**dat('major','finding-slice-timing')),
f('format_error',"The events file of sub-10 run-1 writes trial types as $5, ($5), $1, ($1) and $0 in place of the documented +$5, -$5, +$1, -$1, +$0 and -$0. Its 24 $0 trials have no sign, so gain and loss control trials cannot be told apart in the file. They can be restored from the trial sequence, which is the same in all runs.",**dat('major','finding-trial-labels')),
f('paper_inconsistency',"The text says that scan order had no effect outside the AIns (std. beta below 1.26, p > 0.20). The authors' published table, which gives the paper's other statistics with the same model, gives t = 1.59, p = 0.107 for the NAcc and t = 1.30, p = 0.18 for V1."),
f('paper_inconsistency',"Some statistics of the meta-analysis do not follow from Table 2. Scanner brand gives F = 0.04 where 2.15 is printed, the Egger tests give z = 7.55 and 19.50 with the fixed effects model of the Methods where 2.64 and 5.64 are printed, and voxel size correlates at r = 0.18 where -0.03 is printed. The stated conclusions do not change, except that in a mixed effects model the single-band bias is not significant."),
f('paper_inconsistency',"The text gives the same value (-3.25) for the total effect of multi-band factor on the NAcc effect size and for its direct effect with TSNR in the model. On the authors' table the direct effect has t = -0.22."),
f('paper_inconsistency',"Table 2 dates Demidenko et al. 2021, and the authors' OSF table 2020. The printed F of Table 3 (7.676) follows from the OSF table and not exactly from Table 2 (7.638)."),
f('code_mismatch',"The Methods and the legend of Figure 3 define the MPFC outcome contrast as +$5 against +$0. The code tests +$5 hits minus +$5 misses. On this dataset the first gives no MPFC response at any protocol and the second does."),
f('other',"The authors' OSF file timecourses_N18_long_woOutlier.csv is cut off. It ends within the time courses of sub12 at MB8, at the largest number of rows a spreadsheet can hold, so 3 of that run's 72 trials are missing for some VOIs.",about='paper'),
f('methods_unavailable',"Could the authors share the AFNI preprocessing script? The group effect sizes and NAcc activity of Figure 3 and Table S2 depend on steps the paper does not describe, such as slice order for data stored from the top of the head down, and how the MB4 runs with 32 slices were aligned to the T1."),
f('methods_unavailable',"Was the downsampled TSNR of Figure S5 detrended, and do the first 100 volumes of the TSNR estimate start after the 12 s of calibration volumes? The mediation is significant here only with detrended downsampled TSNR, and for the main mediator only when the calibration volumes are left out."),
f('methods_unavailable',"How was the probabilistic CIT168 atlas cut to give the NAcc VOI, and which VOIs gave the CSF and white matter signals?"),
f('methods_unavailable',"By what rule was TSNR loss judged to be specific to subcortical regions, and the spectral peak near 1 Hz judged to be present? Neither has a stated test. The outcomes here rest on the rules written in the claims file."),
f('methods_unavailable',"Where are the peak coordinates of the 44 samples of the meta-analysis? They are needed to test that peak locations do not differ between single-band and multi-band studies, and are not in Table 2, the supplement or the OSF project."),
]
outs=[]
REC=[i for i in ORDER_ if i not in('meta-peak-location',)]
for i in ORDER_:
    v=O[i];x={'claim':i,'outcome':v['out']}
    if v['out']==B: x|={'blocked_by':v['blocked_by'],'notes':v['notes']};outs.append(x);continue
    x|={'notebook':NB,'output':'claim:'+i}
    if v['measured']: x['measured']=v['measured']
    x['notes']=v['notes']
    if v['dev']: x['deviations']=v['dev']
    if v.get('assumed'): x['assumed']=True
    outs.append(x)
rec={'schema_version':3,'id':'srirangarajan-2021-01','datasets':[DS],'paper':'doi:10.1016/j.neuroimage.2021.118617','date':__import__('datetime').date(2027,1,1),'entry':'srirangarajan-2021',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/53060979626'}},
'inputs':[
{'what':"The authors' published tables of the original data: trials and VOI time courses, per-run condition means and effect sizes, group effect sizes, and TSNR per run. Used to identify subjects, for the scan order, to settle the formulas of O1, O2 and O4, and to check the statistics code.",'source':'https://osf.io/pef8g, files dkbrz, bdmgk, rxqmy and n9d8s, each at version 2'},
{'what':'Table 2 of the paper (44 published samples), for the meta-analysis claims.','source':'PubMed Central PMC8626533, full text XML'},
{'what':"The authors' own copy of the meta-analysis table, for comparison with Table 2.",'source':'https://osf.io/pef8g, file m5whe at version 2'},
{'what':'MNI152NLin2009aAsym template, the space the paper names, with its brain mask and tissue maps (CSF, white matter).','source':'TemplateFlow, tpl-MNI152NLin2009aAsym, resolution 1'},
{'what':'CIT168 subcortical atlas v1.1.0, for the NAcc VOI.','source':'https://osf.io/jkzwp, file w8zq2 at version 1'},
{'what':'HCP-MMP1.0 parcellation on the MNI 2009a template, for the V1 VOI.','source':'doi:10.6084/m9.figshare.3501911, file 5594363'},
{'what':'Brainnetome atlas, labels 167 and 168, for the AIns VOI.','source':'AFNI atlas distribution afni_atlases_dist_2024_0503, BN_Atlas_246_1mm.nii.gz'},
{'what':'Talairach Daemon labels, for the left precentral gyrus VOI (the labels of the AFNI atlas TT_Daemon).','source':'https://www.talairach.org/talairach.nii'}],
'outcomes':outs,'findings':findings}
open(ROOT+'attempts/srirangarajan-2021-01.yaml','w').write(dump(rec))
open(E+'requirements.in','w').write('antspyx\nmatplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\nstatsmodels\n')
open(E+'entry.yaml','w').write(dump({'schema_version':1,'name':'srirangarajan-2021','type':'reproduction','title':'Multi-band imaging and mesolimbic reward signals (Srirangarajan et al. 2021)',
'description':'Tests the findings of Srirangarajan et al. (2021) on OpenNeuro ds003858, in which 12 subjects did the Monetary Incentive Delay task at multi-band factors 1, 4 and 8. It preprocesses the 36 runs from the raw images and compares effect sizes, signal to noise ratio, task model maps and mediation between protocols. The meta-analysis of published studies is tested on the table printed in the paper.',
'license':'Apache-2.0','notebooks':[{'path':NB,'title':'Reproducing Srirangarajan et al. (2021) from OpenNeuro ds003858','runtime_minutes':15}],'helpers':['midprep.py','midstats.py','meta.py'],
'related':[{'id':'openneuro:ds003858/1.0.1','relation':'uses_data'},{'id':'doi:10.1016/j.neuroimage.2021.118617','relation':'reproduces'}]}))
para=lambda t:'\n'.join(textwrap.fill(x,98,subsequent_indent='  ' if x.startswith('- ') else '',break_long_words=False,break_on_hyphens=False) for x in t.split('\n'))
rows='\n'.join(f"| {O[i]['short']} | {lab(O[i])} |" for i in ORDER_)
open(E+'README.md','w').write(f'''# Srirangarajan et al. (2021) from OpenNeuro ds003858

'''+para('''Tests the findings of [Srirangarajan et al. (2021)](https://doi.org/10.1016/j.neuroimage.2021.118617) on [OpenNeuro ds003858](https://openneuro.org/datasets/ds003858/versions/1.0.1), version 1.0.1: 12 subjects who did the Monetary Incentive Delay task three times in one session, at multi-band factors 1, 4 and 8 (MB1, MB4, MB8). The notebook starts from the raw images. Claims from the paper's meta-analysis are tested on its printed Table 2.''')+f'''

| Claim | Outcome |
|---|---|
{rows}

{para(FAIL)}

'''+para(f'''"Assumption" marks an outcome that rests on a choice the paper does not state. The reasons, and the differences from the paper's method, are in [`attempts/srirangarajan-2021-01.yaml`](../../attempts/srirangarajan-2021-01.yaml).

Found in the dataset, and worked around here:

{FIND}

Main differences from the paper's method:

{DIFF}

Checks made: image shapes, repetition times and run lengths against the paper; events against the documented design; duplicate images; differences between versions 1.0.0 and 1.0.1; motion; alignment of every run; images and events on one clock (consistent, not proven); slice order in every run; subject identity against the authors' published table; and the statistics code on that table, where it gives the paper's values.

- `{NB}`: the analysis. It takes about 15 minutes with four processes of about 2.2 GB each.
- `midprep.py`: streaming, atlases, preprocessing, the task model and maps.
- `midstats.py`: windows, exclusions, effect sizes, mixed models, group maps and mediation.
- `meta.py`: Table 2 and the authors' published tables.''')+'\n')
E
v/bin/python build.py && v/bin/python rec.py
cd 
grep -nP "—|\brather\b" -r entries/srirangarajan-2021 attempts/srirangarajan-2021-01.yaml | head
git status --short; (time python tools/entry.py lock entries/srirangarajan-2021) 2>&1 | tail -8; python tools/entry.py check entries/srirangarajan-2021 2>&1 | tail -30; date -u
```

```
M claims/srirangarajan-2021.yaml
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
?? attempts/srirangarajan-2021-01.yaml
?? entries/srirangarajan-2021/
?? scripts
could not find expected ':'
  in "<unicode string>", line 7, column 1:
    the raw images and compares effe ... 
    ^

real	0m0.101s
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; sed -i '/^D.increase_indent/d' rec.py; v/bin/python rec.py
cd 
(python tools/entry.py lock entries/srirangarajan-2021) 2>&1 | tail -8; python tools/entry.py check entries/srirangarajan-2021 2>&1 | tail -30; cat entries/srirangarajan-2021/entry.yaml | head -12; date -u
```

```
wrote srirangarajan-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
schema_version: 1
name: srirangarajan-2021
type: reproduction
title: Multi-band imaging and mesolimbic reward signals (Srirangarajan et al. 2021)
description: Tests the findings of Srirangarajan et al. (2021) on OpenNeuro ds003858, in which 12 subjects
  did the Monetary Incentive Delay task at multi-band factors 1, 4 and 8. It preprocesses the 36 runs
  from the raw images and compares effect sizes, signal to noise ratio, task model maps and mediation
  between protocols. The meta-analysis of published studies is tested on the table printed in the paper.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_srirangarajan_2021.ipynb
Fri Jan  1 01:38:24 UTC 2027
```

**Agent**

The lock and the checks pass. Now the full run from a clean environment, about 15 minutes. It already uses all four CPUs, so splitting it further wouldn't help.

**Agent calls Bash**

```bash
cd  (time python tools/entry.py all entries/srirangarajan-2021) 2>&1 | tail -25; date -u; ls -la executed/srirangarajan-2021
```

```
Installed kernelspec registry-srirangarajan-2021 in executed/srirangarajan-2021/.venv/share/jupyter/kernels/registry-srirangarajan-2021
0 error(s)
pass  reproduce_srirangarajan_2021.ipynb  (773 s)

real	13m7.143s
user	44m41.452s
sys	1m8.861s
Fri Jan  1 01:51:34 UTC 2027
total 1464
drwxr-xr-x 3 runner runner    4096 Jan  1 01:51 .
drwxr-xr-x 3 runner runner    4096 Jan  1 01:38 ..
-rw-r--r-- 1 runner runner     330 Jan  1 01:51 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 01:38 .venv
-rw-r--r-- 1 runner runner 1476714 Jan  1 01:51 reproduce_srirangarajan_2021.ipynb
-rw-r--r-- 1 runner runner     184 Jan  1 01:51 result.json
```

**Agent**

The clean run passed in 13 minutes. Next I'm comparing its printed numbers with the ones my texts were written from, and looking at the final figures.

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > exe.py <<'E'
import nbformat,base64,re
nb=nbformat.read('executed/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb',4)
out=[];k=0
for c in nb.cells:
    if c.cell_type!='code': continue
    out.append('##### '+str(c.metadata.get('tags','') or ''))
    for o in c.outputs:
        if o.output_type=='stream':
            if o.name=='stderr': print('STDERR',c.metadata.get('tags'),o.text[:400])
            out.append(o.text.rstrip('\n'))
        elif 'image/png' in o.get('data',{}): open(f'ex{k}.png','wb').write(base64.b64decode(o.data['image/png']));k+=1
        elif o.output_type=='error': print('ERROR',o.evalue)
t='\n'.join(out);open('exec.txt','w').write(t)
print(k,'figures; local paths:',re.findall(r'/(?:home|tmp)/\S+',t)[:5])
E
v/bin/python exe.py; diff <(grep -v "min;\| s$\|read in" dev.txt | sed 's/[[:space:]]*$//' | grep -v '^$') <(sed 's/[[:space:]]*$//' exec.txt | grep -v '^$') | head -60
sed "s#dev.txt#exec.txt#" numcheck.py > numcheck2.py; v/bin/python numcheck2.py
```

```
7 figures; local paths: []
1a2
> ds003858 snapshot 1.0.1: 93 files; metadata, events and atlases read in 7 s
2a4
> 36 runs preprocessed in 12.0 min; largest worker 2.4 GB
120a123,124
> First onset [12.] s; last [866.] s; largest distance of an onset from a whole second 0.101 s
> Duration equals ITI + 4 s in every trial: True ; spacing of onsets is 8 s + ITI to within 0.101 s
126,161c130,166
<  sub-01   1         1.083     0.901             0       0.000         1.000        618        -1.5     0.170          0.306
<  sub-01   4         1.014     0.338             0       0.000         0.929        614        -2.0     0.338          0.290
<  sub-01   8         1.054     0.279             0       0.000         1.000        618        -2.0     0.220          0.291
<  sub-02   1         0.723     0.637             0       0.000         1.000        618        -1.0     0.246          0.415
<  sub-02   4         1.012     0.410             0       0.000         0.913        580        -0.5     0.325          0.401
<  sub-02   8         1.062     0.305             0       0.000         1.000        618        -0.5     0.289          0.448
<  sub-03   1         0.893     0.247             0       0.000         1.000        618        -0.5     0.196          0.442
<  sub-03   4         0.728     0.286             0       0.000         0.935        618        -0.5     0.304          0.413
<  sub-03   8         1.066     0.572             0       0.000         1.000        618        -1.0     0.258          0.363
<  sub-04   1         2.233     0.546             0       0.000         1.000        618        -1.0     0.508          0.388
<  sub-04   4         1.873     0.597             0       0.000         0.926        615        -1.0     0.472          0.441
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; v/bin/python - <<'E'
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fig,ax=plt.subplots(4,2,figsize=(18,24))
import os
for i,a in enumerate(ax.flat):
    a.axis('off')
    if os.path.exists(f'ex{i}.png'): a.imshow(plt.imread(f'ex{i}.png'))
plt.tight_layout();plt.savefig('all.png',dpi=70)
E
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > rep.py <<'E'
import sys,os,pickle
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import numpy as np,midprep as mp,ants,scipy,nibabel
from importlib.metadata import version
at=pickle.load(open('/tmp/claude/w/runs/base.pkl','rb'))['at'];F=mp.snapshot()
t=mp.align_t1(F,'sub-02',at)
np.set_printoptions(precision=9,suppress=True)
print(sys.argv[1],{p:version(p) for p in('antspyx','numpy','scipy','nibabel','pandas','statsmodels')});print(t['mni2t1'][:3].ravel());print(t['t12ref'][:3].ravel())
E
EV=executed/srirangarajan-2021/.venv/bin/python
(v/bin/python rep.py dev1 > r1.txt 2>&1 & v/bin/python rep.py dev2 > r2.txt 2>&1 & $EV rep.py clean1 > r3.txt 2>&1 & $EV rep.py clean2 > r4.txt 2>&1 & wait); cat r1.txt r2.txt r3.txt r4.txt
sed -n '/claim:fig3a-nacc/,/^##### $/p' exec.txt; grep -A4 "^O3 a" exec.txt; grep "multi-band t\|each run's own" exec.txt; sed -n '/claim:order/,/claim:fig3b/p' exec.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/all.png"
}
```

```
dev1 {'antspyx': '0.6.3', 'numpy': '2.3.5', 'scipy': '1.15.3', 'nibabel': '5.5.0', 'pandas': '3.1.2', 'statsmodels': '0.15.0'}
[ 0.974541306  0.036425114 -0.034598231 -0.907355785 -0.02529335
  0.856386185 -0.300989151 16.124704361  0.052076817  0.340314388
  0.747056007 -5.717411041]
[ 1.058407307 -0.009060025  0.010459542  1.218406677  0.011762142
  0.993768692  0.08232379   2.243430614  0.004609585  0.001103163
  0.91464138   3.124720573]
dev2 {'antspyx': '0.6.3', 'numpy': '2.3.5', 'scipy': '1.15.3', 'nibabel': '5.5.0', 'pandas': '3.1.2', 'statsmodels': '0.15.0'}
[ 0.976188779  0.037034392 -0.030550957 -0.893080354 -0.022115707
  0.859802246 -0.293949127 16.204195023  0.048611164  0.33404398
  0.749442577 -5.801428318]
[ 1.05961585  -0.007091284  0.018738866  1.47830081   0.008372545
  0.996452332  0.058873653  2.071023464  0.001778603  0.012562037
  0.91038394   2.824547529]
clean1 {'antspyx': '0.6.3', 'numpy': '2.3.5', 'scipy': '1.15.3', 'nibabel': '5.5.0', 'pandas': '3.1.2', 'statsmodels': '0.15.0'}
[ 0.976109743  0.039249659 -0.033969641 -0.971732855 -0.028104782
  0.853704453 -0.301228523 16.021751404  0.0499053    0.340447426
  0.747693539 -5.683250904]
[ 1.062025428 -0.004397035  0.022828221  1.762485981  0.006659746
  0.9955042    0.062597394  1.933227539 -0.008213758  0.022984743
[... 85 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd /tmp/claude/w; F=$(v/bin/python -c "import ants,os;print(os.path.dirname(ants.__file__))"); grep -n -i "seed\|sampling_rate\|\"Regular\"\|Random" $F/registration/registration.py | head -60
cat > det.py <<'E'
import sys,os,pickle,time
if sys.argv[1]!='noenv': os.environ['ANTS_RANDOM_SEED']='1'
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import numpy as np,midprep as mp,ants
from scipy import ndimage
t=pickle.load(open('/tmp/claude/w/runs/t1_sub-02.pkl','rb'));t=t[1] if isinstance(t,tuple) else t
v,a=pickle.load(open('/tmp/claude/w/runs/mean_sub-02_4.pkl','rb'))
f=mp._ants(np.where(ndimage.binary_dilation(t['brain'],iterations=2),t['t1'],0),t['affine']);m=mp._ants(v,a)
np.set_printoptions(precision=7,suppress=True)
for rate in (0.2,1.0):
    for kind in ('Affine','Rigid'):
        t0=time.time();r=ants.registration(f,m,type_of_transform=kind,random_seed=1,aff_metric='mattes',aff_random_sampling_rate=rate)
        print(sys.argv[1:],rate,kind,mp._matrix(r['fwdtransforms'])[:3,[0,3]].ravel(),round(time.time()-t0,1),'s')
E
(for i in noenv env1 env2 ; do v/bin/python det.py $i > d_$i.txt 2>&1 & done; v/bin/python det.py noenv b > d_n2.txt 2>&1 & wait); cat d_noenv.txt d_n2.txt d_env1.txt d_env2.txt | sort -k3
```

```
34:    aff_random_sampling_rate=0.2,
105:    aff_random_sampling_rate : scalar
335:        aff_random_sampling_rate = 1.0
481:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
502:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
508:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
529:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
550:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
571:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
577:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
651:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
678:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
684:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
712:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
718:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
724:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
730:            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_samp
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; F=$(v/bin/python -c "import ants,os;print(os.path.dirname(ants.__file__))"); cat $F/config.py | head -60
cd entries/srirangarajan-2021; python3 - <<'E'
p='midprep.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r('''VOIS = ("nacc",''','''# ANTs draws random samples of the image. The seed follows the registry's rule for claims, with a name of its own as all
# claims share the alignment; the first seed gives the results, the other four show how much the draws matter.
SEEDS = [(zlib.crc32(b"srirangarajan-2021/registration") + 1000 * k) % 2 ** 31 for k in range(5)]
SEED_MAPS = ("first100_mean", "first100_sd", "first100_tsnr", "first100_tsnrd", "down_tsnr", "down_tsnrd", "z", "resid_sd")
VOIS = ("nacc",''')
r('''def register(fixed, fixed_aff, moving, moving_aff, kind, mask=None):
    import ants
''','''def register(fixed, fixed_aff, moving, moving_aff, kind, mask=None, seed=SEEDS[0]):
    import ants
    ants.config.set_ants_deterministic(True, seed)      # the random_seed argument of ants.registration has no effect
''')
r('type_of_transform=kind, random_seed=1, aff_metric','type_of_transform=kind, aff_metric')
r('''    masked = np.where(resample(wide.astype(np.float32), tpl_aff, t1.shape, aff, np.linalg.inv(first)) > 0.5, t1, 0)
    to = register(np.where(wide, tpl, 0), tpl_aff, masked, aff, "Affine")
''','''    masked = np.where(resample(wide.astype(np.float32), tpl_aff, t1.shape, aff, np.linalg.inv(first)) > 0.5, t1, 0)
    tos = [register(np.where(wide, tpl, 0), tpl_aff, masked, aff, "Affine", seed=k) for k in SEEDS]
    to = tos[0]
''')
r('''    out["t12ref"] = to_t1(out, out["ref"], out["ref_affine"])
''','''    out["mni2ref"] = [to_t1(out, out["ref"], out["ref_affine"], k) @ m for k, m in zip(SEEDS, tos)]      # one per seed
''')
r('''def to_t1(t1, vol, aff):''','''def to_t1(t1, vol, aff, seed=SEEDS[0]):''')
r('''t1["t1"], 0), t1["affine"], vol, aff, "Affine")
''','''t1["t1"], 0), t1["affine"], vol, aff, "Affine",
                    seed=seed)
''')
r('''    own = mni2epi = t1["t12ref"] @ t1["mni2t1"]
    if mb > 1:
        own = to_t1(t1, vol, aff) @ t1["mni2t1"]
        mni2epi = register(t1["ref"], t1["ref_affine"], vol, aff, "Rigid") @ mni2epi
''','''    chain = t1["mni2ref"]
    own = chain[0]
    if mb > 1:
        own = to_t1(t1, vol, aff) @ t1["mni2t1"]
        chain = [register(t1["ref"], t1["ref_affine"], vol, aff, "Rigid", seed=k) @ m for k, m in zip(SEEDS, chain)]
    mni2epi = chain[0]
''')
r('''    W = warp_matrix(nib.affines.apply_affine(mni2epi @ g, brain_idx), aff, (nx, ny, nz))
    covered = np.asarray(W.sum(1)).ravel() > 0.99
    native = np.zeros(nz * ny * nx, bool)
    native[W.indices] = True
''','''    Ws = [warp_matrix(nib.affines.apply_affine(m @ g, brain_idx), aff, (nx, ny, nz)) for m in chain]
    covers = [np.asarray(w.sum(1)).ravel() > 0.99 for w in Ws]
    covered = covers[0]
    native = np.zeros(nz * ny * nx, bool)
    for w in Ws:
        native[w.indices] = True
''')
r('''    Wn = W[:, flat]
    grid = lambda x: np.where(covered, Wn @ np.asarray(x, np.float32), np.nan).astype(np.float32)
    maps = {}
''','''    Wn = [w[:, flat] for w in Ws]
    def grid(x, i=0):
        return np.where(covers[i], Wn[i] @ np.asarray(x, np.float32), np.nan).astype(np.float32)
    maps = {}                                     # in the run's own space until the end
''')
r('maps[name + "_mean"], maps[name + "_sd"], maps[name + "_sdd"] = grid(m), grid(sd), grid(sdd)','maps[name + "_mean"], maps[name + "_sd"], maps[name + "_sdd"] = m, sd, sdd')
r('maps[name + "_tsnr"], maps[name + "_tsnrd"] = grid(m / sd), grid(m / sdd)','maps[name + "_tsnr"], maps[name + "_tsnrd"] = m / sd, m / sdd')
r('maps["down_tsnr"], maps["down_tsnrd"] = grid(m / sd), grid(m / sdd)','maps["down_tsnr"], maps["down_tsnrd"] = m / sd, m / sdd')
r('''    voi_raw = {}
    gi = {tuple(i): j for j, i in enumerate(brain_idx)}
    for v, mask in at["voi"].items():
        rows = np.array([gi[tuple(i)] for i in np.argwhere(mask)])
        rows = rows[covered[rows]]
        voi_raw[v] = np.asarray(Wn[rows].mean(0)).ravel().astype(np.float32) @ Y.T if len(rows) else np.full(n, np.nan)
        info["nvox_" + v] = len(rows)
''','''    gi = {tuple(i): j for j, i in enumerate(brain_idx)}
    at_rows = {v: np.array([gi[tuple(i)] for i in np.argwhere(mask)]) for v, mask in at["voi"].items()}
    voi_seeds = []
    for w, c in zip(Wn, covers):
        rows = {v: q[c[q]] for v, q in at_rows.items()}
        voi_seeds.append({v: np.asarray(w[q].mean(0)).ravel().astype(np.float32) @ Y.T if len(q) else np.full(n, np.nan)
                          for v, q in rows.items()})
    voi_raw = voi_seeds[0]
    info |= {"nvox_" + v: int(covered[q].sum()) for v, q in at_rows.items()}
''')
r('''"voi": voi_raw, "voi_own": voi_own, "maps": maps, "mni2epi": mni2epi, "mni2epi_own": own,''','''"voi": voi_raw, "voi_own": voi_own, "voi_seeds": voi_seeds, "mni2epi": mni2epi,
           "mni2epi_own": own, "mni2epi_seeds": chain,''')
r('maps["coef"], maps["se"], maps["resid_sd"] = grid(full(f["coef"])), grid(full(f["se"])), grid(full(f["resid_sd"]))','maps["coef"], maps["se"], maps["resid_sd"] = full(f["coef"]), full(f["se"]), full(f["resid_sd"])')
r('maps["z"] = grid(full(t_to_z(f["coef"] / f["se"], df)))','maps["z"] = full(t_to_z(f["coef"] / f["se"], df))')
r('''    import resource
''','''    out["maps"] = {k: grid(x) for k, x in maps.items()}
    out["maps_seeds"] = [out["maps"]] + [{k: grid(maps[k], i) for k in SEED_MAPS if k in maps} for i in range(1, len(Wn))]
    import resource
''')
r('''    for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[k] = "1"                    # one thread per worker; also makes the registration repeatable
''','''    for k in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ[k] = "1"                    # one thread per worker; with a seed, the registration is repeatable
''')
open(p,'w').write(s)
E
grep -n "gi = \|zlib\|W\b" midprep.py | head; grep -n "def voi_map_values" -A12 midstats.py; grep -n "def group_contrast" -A16 midstats.py
cat > /tmp/claude/w/one.py <<'E'
import sys,os,json,pickle,time
os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
sys.path.insert(0,'entries/srirangarajan-2021')
import numpy as np,midprep as mp
at=pickle.load(open('/tmp/claude/w/runs/base.pkl','rb'))['at'];F=mp.snapshot();s='sub-10';t0=time.time()
t=mp.align_t1(F,s,at);t1=time.time();ev=mp.all_events(F,[f'sub-{i:02d}' for i in range(1,13)])
r=mp.process_run(F[mp.bold_name(s,4)]['urls'][0],json.loads(mp.get(F['task-MID_run-4_bold.json']['urls'][0])),ev[s,4],4,t,at)
print('T1',round(t1-t0),'s run',r['info']['seconds'],r['info']['peak_gb']);print(np.round([m[:3,3] for m in r['mni2epi_seeds']],2).tolist());print([round(float(v['nacc'].std()),6) for v in r['voi_seeds']],float(r['maps']['z'][:20000].sum() if 0 else np.nansum(r['maps']['z'])),[round(float(np.nanmean(m['first100_tsnr'])),3) for m in r['maps_seeds']])
E
cd /tmp/claude/w; (v/bin/python one.py > o1.txt 2>&1 & v/bin/python one.py > o2.txt 2>&1 & wait); cat o1.txt o2.txt
```

```
_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

    if _deterministic:
        import os
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; sed -n 1,166p midstats.py; cd /tmp/claude/w; (time v/bin/python full.py) 2>&1 | tail -4; date -u; du -sh runs
```

```
"""Measures and tests for Srirangarajan et al. (2021) on ds003858. "M" and "O" codes are those at the head of
claims/srirangarajan-2021.yaml, which cites the paper and its code (osf.io/pef8g) for each.

Windows (M4): anticipation 6 to 10 s and outcome 12 to 14 s after trial onset, the end not included.
The mixed models are those of the code, `y ~ 1 + ... + (1|subject)` in lme4: t values from the REML fit, p from the
likelihood ratio of maximum likelihood fits (R's anova). They are fitted here directly, as the model has one variance
ratio, which is found by bounded search (a variance of zero is allowed, as in lme4).
"""

import itertools

import numpy as np
import pandas as pd
from scipy import ndimage, optimize, stats

import midprep as mp

WINDOW = {"ant": (6, 10), "out": (12, 14)}       # M4


[... 154 more lines not kept]
```

**Agent**

Now the criteria as code, run under all five alignment seeds.

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; cat >> midstats.py <<'E'


# --- the criteria of the claims file, applied by rule ---------------------------------------------------

def at_seed(runs, i):
    """The runs as they come out with the i-th seed of the alignment (midprep.SEEDS)."""
    return {k: {**r, "voi": r["voi_seeds"][i], "maps": r["maps_seeds"][i]} for k, r in runs.items()}


def judge(runs, ev, order, at, seed_of):
    """Each claim's outcome by its criterion, with the numbers that decide it. Found effects: reproduced when one
    combination of readings holds; claims of absence: the first reading. Assumptions as stated in the notebook."""
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    T, out = ["mb", "order"], {}
    first = {v: summary(runs, ev, order, v) for v in mp.VOIS}
    every = {v: [first[v], summary(runs, ev, order, v, outlier="all")] for v in mp.VOIS}
    nacc = every["nacc"] + [summary(runs, ev, order, "nacc_p50", outlier=o) for o in ("run", "all")]
    near = lambda d, want, tol: all(abs(d[mb] - w) <= t for mb, w, t in zip(mp.MBS, want, tol))
    ds = lambda df, c: [{mb: x[i] for mb, x in group_d(df, c).items()} for i in (0, 1)]
    # NAcc effect size. A test that holds with MB4 and MB8 out of order is "partially" (see the claim's section)
    t = [test(q, "ant", T, "mb") for q in nacc]
    hold = [a["t"] < 0 and a["p"] < 0.05 for a in t]
    good = any(h and near(d, (1.98, 1.77, 1.21), (0.11, 0.08, 0.05)) for h, q in zip(hold, nacc) for d in ds(q, "ant"))
    out["fig3a-nacc-effect-size"] = (R if good else P if any(hold) else N, {
        "t": t[0]["t"], "p": t[0]["p"], "largest p": max(a["p"] for a in t), **{f"d MB{mb}": x for mb, x in ds(nacc[0], "ant")[0].items()},
        "in order": any(d[1] > d[4] > d[8] for q in nacc for d in ds(q, "ant"))})
    a, d = test(first["mpfc"], "a", T, "mb"), [d for q in every["mpfc"] for c in "abc" for d in ds(q, c)]
    good = any(near(x, (1.44, 1.09, 0.88), (0.13, 0.15, 0.18)) for x in d)
    top = ds(first["mpfc"], "a")[0]
    out["fig3a-mpfc-effect-size"] = (N if a["p"] < 0.05 else R if good else P if top[1] == max(top.values()) else N,
                                     {"t": a["t"], "p": a["p"], **{f"d MB{mb}": x for mb, x in top.items()}})
    t = {v: test(first[v], "ant", T, "mb") for v in ("ains", "v1", "m1")}
    d = {v: ds(first[v], "ant") for v in t}
    n, big = sum(a["p"] > 0.05 for a in t.values()), max(sum(x > 1.5 for v in d for x in d[v][i].values()) for i in (0, 1))
    out["fig3a-control-vois"] = (R if n == 3 and big == 9 else P if n >= 2 else N, {**{f"p {v}": a["p"] for v, a in t.items()}, "d above 1.5": big})
    o = [{v: test(every[v][i], "a" if v == "mpfc" else "ant", T, "order") for v in mp.VOIS} for i in (0, 1)]
    four = [all(q[v][p] > 0.05 for v in mp.VOIS if v != "ains") for q in o for p in ("p", "p_normal")]
    ains = [q["ains"]["t"] > 0 and q["ains"][p] < 0.05 for q in o for p in ("p", "p_normal")]
    out["order-effects"] = (R if any(a and b for a, b in zip(four, ains)) else P if any(four) else N, {
        "p AIns, O5 a": o[0]["ains"]["p"], "p AIns, O5 b": o[1]["ains"]["p"], "least p of the others": min(q[v]["p"] for q in o for v in mp.VOIS if v != "ains")})
    p = {}
    for v in mp.VOIS:
        q, c = first[v][first[v].mb == 1], "c" if v == "mpfc" else "ant"
        L = pd.concat([q.assign(value=q[c + "_hi"], condition=1), q.assign(value=q[c + "_lo"], condition=-1)])
        a = test(L, "value", ["condition", "order"], "condition")
        p[v] = a["p"] if a["t"] > 0 else 1.0
    n = sum(x < 0.05 for x in p.values())
    out["fig3b-single-band-responses"] = (R if n == 5 else P if n >= 3 and p["nacc"] < 0.05 else N, {f"p {v}": x for v, x in p.items()})
    want, tol = np.array([0.19, 0.15, 0.12, -0.01, 0.01, 0.02]), np.array([0.035, 0.026, 0.02, 0.023, 0.017, 0.026])
    m = [np.r_[q.groupby("mb").ant_hi.mean(), q.groupby("mb").ant_lo.mean()] for q in nacc]
    n = max(int((np.abs(x - want) <= tol).sum()) for x in m)
    out["tables2-nacc-activity"] = (R if n == 6 else P if n >= 4 else N, {"within": n, **{f"{c} MB{mb}": x for (c, mb), x in zip([(c, mb) for c in ("+$5", "+$0") for mb in mp.MBS], m[0])}})
    from scipy import signal
    pk = {}
    for mb in (4, 8):
        X = mp.bandpass(np.stack([np.asarray(r["voi"]["nacc"], float) for k, r in sorted(runs.items()) if k[1] == mb], 1), mp.TR[mb])
        f, w = signal.periodogram(X, 1 / mp.TR[mb], axis=0)
        pk[f"peak MB{mb} (Hz)"] = f[f > 0.2][w.mean(1)[f > 0.2].argmax()]
    n = sum(0.7 <= x <= 1 for x in pk.values())
    out["figs1-high-frequency-peak"] = ((N, P, R)[n], pk)
    pf, pm = {}, {}
    for v in mp.VOIS:
        D = pd.concat([summary(runs, ev, order, v, lowpass=hi).assign(hz=hi or 0.0) for hi in (None, 0.25, 0.20, 0.15)])
        D["x"], c = D.mb * D.hz, "a" if v == "mpfc" else "ant"
        pf[v] = test(D, c, ["mb", "hz", "x"], "hz")["p_normal"]
        a = test(D, c, ["mb", "hz", "x"], "mb")
        pm[v] = a["p_normal"] if a["t"] < 0 else 1.0
    out["figs3-filtering-no-effect"] = (R if min(pf.values()) > 0.05 else N, {"least p of the filter": min(pf.values())})
    out["figs3-scan-effect-persists"] = (R if pm["nacc"] < 0.05 and pm["v1"] < 0.05 else P if pm["nacc"] < 0.05 else N, {"p NAcc": pm["nacc"], "p V1": pm["v1"]})
    # maps
    covered = np.all([np.isfinite(r["maps"]["first100_mean"]) for r in runs.values()], axis=0)
    vox = {v: at["voi"][v][at["brain"]] & covered for v in mp.VOIS}
    z = {(k, mb): group_contrast(runs, k, mb, covered) for k in mp.SEED_MAPS for mb in (4, 8)}
    pair = lambda k, sel, mb: test((lambda d: d.assign(order=[order[j] for j in zip(d.subject, d.mb)])[d.mb.isin([1, mb])])(voi_map_values(runs, k, sel)), "v", T, "mb")
    share = lambda k, mb, s, v: float(np.mean(s * z[k, mb][vox[v]] > 2.576))
    low = {(k, mb): (lambda a: a["t"] < 0 and a["p"] < 0.05)(pair(k, covered, mb)) for k in ("first100_mean", "first100_sd") for mb in (4, 8)}
    both = [all(low[k, mb] for mb in (4, 8)) for k in ("first100_mean", "first100_sd")]
    out["fig4-mean-and-sd-lower"] = (R if all(both) else P if any(both) or any(all(low[k, mb] for k in ("first100_mean", "first100_sd")) for mb in (4, 8)) else N,
                                     {f"{k[9:]} lower, MB{mb}": np.mean(z[k, mb][covered] < -2.576) for k, mb in low})
    for c, k, s in (("fig4-tsnr-subcortical", "first100_tsnr", -1), ("figs4-downsampled-tsnr", "down_tsnr", -1), ("fig4-residual-sd-larger", "resid_sd", 1)):
        one = {mb: (lambda a: s * a["t"] > 0 and a["p"] < 0.05)(pair(k, vox["nacc"], mb)) for mb in (4, 8)}
        two = {mb: share(k, mb, s, "nacc") > max(share(k, mb, s, "v1"), share(k, mb, s, "m1")) for mb in (4, 8)}
        full = [one[mb] and two[mb] for mb in (4, 8)]
        out[c] = (R if all(full) else P if all(one.values()) or any(full) else N, {f"{v} MB{mb}": share(k, mb, s, v) for v in ("nacc", "v1", "m1") for mb in (4, 8)})
    hit = {mb: int((clusters(z["z", mb], at["brain"], 2.576, 4) & vox["nacc"]).sum()) for mb in (4, 8)}
    out["fig4-nacc-coefficient-not-lower"] = (N if any(hit.values()) else R, {f"NAcc voxels in clusters, MB{mb}": n for mb, n in hit.items()})
    # mediation
    for c, k in (("fig5", "first100_tsnrd"), ("figs5", "down_tsnrd")):
        v = voi_map_values(runs, k, vox["nacc"]).set_index(["subject", "mb"]).v / 100
        d = first["nacc"].assign(mb_c=first["nacc"].mb - first["nacc"].mb.mean())
        d["m"] = np.array([v[j] for j in zip(d.subject, d.mb)]) - v.mean()
        a = [test(d, "ant_d1", ["mb_c", "order"], "mb_c"), test(d, "m", ["mb_c", "order"], "mb_c"), test(d, "ant_d1", ["m", "order"], "m")]
        e = test(d, "ant_d1", ["mb_c", "m", "order"], "mb_c")
        name = "fig5-acme" if c == "fig5" else "figs5-downsampled-mediation"
        q = mediate(d, "m", "ant_d1", np.random.default_rng(seed_of(name)))
        med = q["acme"] < 0 and q["p"] < 0.05
        if c == "fig5":
            n = sum(s * x["t"] > 0 and x["p"] < 0.05 for s, x in zip((-1, -1, 1), a))
            out["fig5-mediation-paths"] = (R if n == 3 else P if n == 2 else N, {f"t{i}": x["t"] for i, x in enumerate(a, 1)} | {"largest p": max(x["p"] for x in a)})
            out["fig5-direct-effect"] = (R if a[0]["p"] < 0.05 and e["p"] > 0.05 and abs(e["t"]) < abs(a[0]["t"]) else N, {"t": e["t"], "p": e["p"]})
            good = -0.082 <= q["acme"] <= -0.010 and 79.686 <= q["share"] <= 97.394 and e["p"] > 0.05
        else:
            good = -0.08 <= q["acme"] <= -0.001 and e["p"] > 0.05
        out[name] = (R if med and good else P if med else N, {"effect": q["acme"], "p": q["p"], "share (%)": q["share"], "p direct": e["p"]})
    return out
E
cd /tmp/claude/w; python3 - <<'E'
p='build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r('''claim('fig3a-nacc-effect-size')
''','''md(NOTES['seeds'])
code(\'\'\'
seed_of = lambda claim: zlib.crc32(f"{KEY}/{claim}".encode())
verdicts = [ms.judge(ms.at_seed(runs, i), ev, ORDER, at, seed_of) for i in range(5)]
def by_seed(claim):
    print(f"\\\\nUnder the five alignment seeds {mp.SEEDS}, by the criterion's rule:")
    print(pd.DataFrame([{"outcome": v[claim][0], **v[claim][1]} for v in verdicts]).round(4).to_string(index=False))
print(pd.DataFrame([{c: v[0] for c, v in x.items()} for x in verdicts]).T.to_string(header=[f"seed {i + 1}" for i in range(5)]))
move = []
for k, v in runs.items():
    M = [nacc_mm @ m[:3, :3].T + m[:3, 3] for m in v["mni2epi_seeds"]]
    move += [np.linalg.norm(x - M[0], axis=1).mean() for x in M[1:]]
print(f"\\\\nDistance between the NAcc of the first seed and of the others: median {np.median(move):.2f} mm, largest {np.max(move):.2f} mm")
\'\'\', "sanity")

claim('fig3a-nacc-effect-size')
''')
# one line at the end of each claim cell on the recordings
import re
ids=['fig3a-nacc-effect-size','fig3a-mpfc-effect-size','fig3a-control-vois','order-effects','fig3b-single-band-responses','tables2-nacc-activity','figs1-high-frequency-peak','figs3-filtering-no-effect','figs3-scan-effect-persists','fig4-mean-and-sd-lower','fig4-nacc-coefficient-not-lower','fig4-residual-sd-larger','fig5-mediation-paths','fig5-direct-effect','fig5-acme']
for i in ids: r(f"""\n''', "claim:{i}")""",f"""\nby_seed("{i}")\n''', "claim:{i}")""")
r('''pd.reset_option("display.float_format")
''','''pd.reset_option("display.float_format")
by_seed("figs5-downsampled-mediation")
''')
r('''show("{key}", "{title}", 6)
''','''show("{key}", "{title}", 6)
by_seed("{i}")
''')
open(p,'w').write(s)
E
sed -i "s/^'direct':/'seeds':'### How much the alignment seed matters\\\\n\\\\nANTs draws random samples of the images, so the alignment depends on a seed. The first seed gives the results below. The criteria are also applied by rule (\`judge\` in \`midstats.py\`) under four more.',\n'direct':/" res.py
v/bin/python build.py && (time v/bin/python dev.py > dev.txt 2>&1) 2>&1 | grep real; grep -n -A6 Traceback dev.txt; sed -n '/^                                  seed 1/,/^Distance/p' dev.txt; grep -A7 "^Under the five" dev.txt
```

```
real	0m49.922s
Under the five alignment seeds [1254932947, 1254933947, 1254934947, 1254935947, 1254936947], by the criterion's rule:
             outcome       t      p  largest p  d MB1  d MB4  d MB8  in order
partially_reproduced -2.1980 0.0291     0.0511 2.9689 2.0420 2.4217     False
partially_reproduced -2.1422 0.0330     0.0508 2.9553 2.0746 2.2173     False
      not_reproduced -1.9228 0.0535     0.0775 2.9225 1.9017 2.2202     False
partially_reproduced -2.0076 0.0445     0.0570 2.8959 1.9183 2.2038     False
partially_reproduced -2.1656 0.0313     0.0549 2.9205 1.9895 2.2356     False
##### 
--
Under the five alignment seeds [1254932947, 1254933947, 1254934947, 1254935947, 1254936947], by the criterion's rule:
             outcome       t      p  d MB1   d MB4   d MB8
partially_reproduced -0.3012 0.7533 0.0772 -0.4312 -0.1516
partially_reproduced -0.3856 0.6876 0.0414 -0.4109 -0.2198
partially_reproduced -0.1838 0.8478 0.0258 -0.5329 -0.1534
partially_reproduced -0.3003 0.7540 0.0463 -0.4171 -0.1868
partially_reproduced -0.3579 0.7089 0.1010 -0.4601 -0.1622
##### ['claim:fig3a-control-vois']
--
Under the five alignment seeds [1254932947, 1254933947, 1254934947, 1254935947, 1254936947], by the criterion's rule:
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; n=$(grep -n "Alignment used" dev.txt | cut -d: -f1); sed -n "$((n+1)),$((n+27))p" dev.txt; sed -n '/^Event shift/,/^Largest corr/p' dev.txt; sed -n '/^All runs (corr/,/^Largest error/p' dev.txt | awk '$2==1'; sed -n '/^             *seed 1/,/claim:fig3b/p' dev.txt | grep -v "^ *1 \|^ *4 \|^ *8 " ; grep "^Distance" dev.txt; sed -n '/^Correlation over 36/,/^Share of/p' dev.txt
```

```
subject  mb  r with MB1 image  own affine: NAcc moved by (mm)  own affine: largest stretch against MB1
 sub-01   4             0.982                           1.130                                    1.019
 sub-01   8             0.985                           0.627                                    1.008
 sub-02   4             0.974                           1.347                                    1.042
 sub-02   8             0.979                           0.477                                    1.007
 sub-03   4             0.982                           1.465                                    1.027
 sub-03   8             0.984                           0.909                                    1.004
 sub-04   4             0.979                           0.630                                    1.013
 sub-04   8             0.985                           0.370                                    0.998
 sub-05   4             0.975                           0.731                                    1.090
 sub-05   8             0.981                           0.849                                    1.001
 sub-06   4             0.987                           3.995                                    1.118
 sub-06   8             0.986                           1.687                                    1.008
 sub-07   4             0.976                           2.814                                    1.045
 sub-07   8             0.948                           0.761                                    1.037
 sub-08   4             0.981                           1.073                                    1.028
 sub-08   8             0.983                           0.676                                    1.017
 sub-09   4             0.976                           1.187                                    1.022
 sub-09   8             0.976                           0.989                                    1.007
 sub-10   4             0.984              
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; sed -n '/claim:fig3b/,/claim:fig4-mean/p' dev.txt
```

```
##### ['claim:fig3b-single-band-responses']
        VOI  mb     gain    other  subjects_higher        t       p
       NAcc   1  0.24249 -0.02652               12  7.18067 0.00000
       NAcc   4  0.26050  0.05034               11  5.89919 0.00001
       NAcc   8  0.23546  0.05433               12  6.64953 0.00000
       AIns   1  0.19114  0.00805               11  5.06916 0.00001
       AIns   4  0.22314  0.04829               12  4.88473 0.00002
       AIns   8  0.21033  0.06196               12  5.31549 0.00001
         V1   1  0.19781 -0.03393               11  4.87335 0.00002
         V1   4  0.21335  0.01755               11  4.55721 0.00005
         V1   8  0.16175  0.04467               11  3.78236 0.00157
    left M1   1  0.19215  0.01115               10  4.28098 0.00010
    left M1   4  0.22141  0.06525               11  5.80700 0.00000
    left M1   8  0.22657  0.09316               11  3.76421 0.00162
MPFC (O3 a)   1 -0.10888 -0.12339                7  0.19875 0.83529
MPFC (O3 a)   4 -0.12535 -0.06303                5 -1.29876 0.19073
MPFC (O3 a)   8 -0.12583 -0.10034                7 -0.39436 0.67389
MPFC (O3 b)   1 -0.03849 -0.15245                9  1.66991 0.09964
MPFC (O3 b)   4 -0.05338 -0.03519                6 -0.28534 0.76610
MPFC (O3 b)   8 -0.01342 -0.12393                9  2.16511 0.03865
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; sed -n '/claim:fig4-mean/,/Table 2: 44/p' dev.txt
```

```
##### ['claim:fig4-mean-and-sd-lower']
mean                           brain average MB1, 4, 8: [2058.743, 815.274, 841.408]; MB4 t = -42.92, p = 0.0000; MB8 t = -42.71, p = 0.0000; share of voxels lower at p < 0.01: 1.000, 1.000
standard deviation             brain average MB1, 4, 8: [14.089, 5.583, 6.075]; MB4 t = -14.00, p = 0.0000; MB8 t = -12.35, p = 0.0000; share of voxels lower at p < 0.01: 0.988, 0.943
standard deviation, detrended  brain average MB1, 4, 8: [12.056, 5.241, 5.708]; MB4 t = -15.07, p = 0.0000; MB8 t = -15.35, p = 0.0000; share of voxels lower at p < 0.01: 0.977, 0.917
mean, O7 b                     brain average MB1, 4, 8: [2066.367, 830.353, 856.016]; MB4 t = -42.66, p = 0.0000; MB8 t = -42.49, p = 0.0000; share of voxels lower at p < 0.01: 1.000, 1.000
standard deviation, O7 b       brain average MB1, 4, 8: [65.463, 75.926, 71.959]; MB4 t =  11.77, p = 0.0000; MB8 t =  11.08, p = 0.0000; share of voxels lower at p < 0.01: 0.009, 0.027

Under the five alignment seeds [1254932947, 1254933947, 1254934947, 1254935947, 1254936947], by the criterion's rule:
   outcome  mean lower, MB4  mean lower, MB8  sd lower, MB4  sd lower, MB8
reproduced              1.0              1.0         0.9876         0.9432
reproduced              1.0              1.0         0.9868         0.9413
reproduced              1.0              1.0         0.9884         0.9453
reproduced              1.0              1.0         0.9874         0.9415
reproduced              1.0              1.0         0.9880         0.9425
##### ['claim:fig4-tsnr-subcortical']
TSNR, first 100 volumes: NAcc average MB1, 4, 8: [187.721, 96.483, 85.838]; MB4 t = -10.19, p = 0.0000; MB8 t = -11.53, p = 0.0000
  share of voxels significantly lower, |Z| > 2.576:
           brain  NAcc  MPFC   AIns     V1  left M1
MB4 - MB1  0.287   1.0   0.0  0.169  0.199    0.029
MB8 - MB1  0.345   1.0   0.0  0.135  0.240    0.029
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; cat > upd.py <<'E'
import re
s=open('res.py').read()
def ent(i,new):
    global s
    a=s.index(f"o('{i}'"); b=re.search(r"\no\('|\nNR=|\nT2=|\nRES=",s[a+5:]).start()+a+5
    s=s[:a]+new.strip('\n')+s[b:]
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r("COM=[AF,OR,SL,AL]","SD='Registration draws random samples. It was run under five seeds (derived from the name srirangarajan-2021/registration); the first gives the result.'\nCOM=[AF,OR,SL,AL,SD]")
ent('fig3a-nacc-effect-size','''
o('fig3a-nacc-effect-size',P,'NAcc effect size falls with multi-band factor',
 "partially reproduced, and sensitive to the alignment.** The NAcc contrast falls with multi-band factor (t = -2.20, p = 0.029; paper t = -3.00, p = 0.004), and p is 0.027 to 0.056 over the readings. Under the five alignment seeds p is 0.029 to 0.054, and under one of them no reading reaches 0.05, which would be not reproduced. Group d is lower at MB4 and MB8 than at MB1 under both formulas, but not in the paper's order: 2.97, 2.04, 2.42 by (a) and 2.05, 1.70, 1.92 by (b), where the paper has 1.98, 1.77, 1.21. Under no reading are the three values within tolerance. Pairwise, MB8 differs from MB1 (p = 0.007) and MB4 does not (p = 0.21). The criterion names no outcome for a test that holds with MB4 and MB8 out of order; the effect is present and holds in part, which is the protocol's meaning of partially reproduced.",
 "Multi-band factor t = -2.20, p = 0.029. Over O4, O5, O6 and O9 p is 0.027 to 0.056; only the NAcc mask cut at 0.5 with outliers per run exceeds 0.05. Listed scan order 0.042, slice times as listed 0.032, an affine per run 0.020. Alignment seeds give p = 0.029, 0.033, 0.054, 0.045, 0.031, and the third would be not reproduced. Group d for MB1, MB4, MB8 is 2.97, 2.04, 2.42 (O1 a) and 2.05, 1.70, 1.92 (O1 b), below MB1 at both but higher at MB8 than at MB4. Pairwise MB1 with MB4 p = 0.21, MB1 with MB8 p = 0.007. Run on the authors' own published table, the same code gives their t = -3.00, p = 0.004 and their d values, so the difference lies in the preprocessing or the VOI.",
 COM+["The criterion has no outcome for a test that holds while d is not in the order MB1, MB4, MB8. The protocol's definition of partially reproduced (the effect holds only in part) is applied."],[2.97,2.04,2.42],seed_sensitive=True)
''')
ent('fig3a-mpfc-effect-size','''
o('fig3a-mpfc-effect-size',P,'MPFC outcome effect size does not depend on multi-band factor',
 "partially reproduced.** Multi-band factor has no significant effect on the MPFC outcome contrast (t = -0.30, p = 0.75), as in the paper (p = 0.70), and d is highest at MB1. The d values are far from the paper's 1.44, 1.09 and 0.88: with the contrast of the Methods they are 0.08, -0.43 and -0.15, so there is no outcome effect here for multi-band to reduce. The code's contrast (hits minus misses) gives 0.89, 1.04 and 1.04, closer to the paper, with no effect of multi-band factor either (p = 0.53).",
 "Contrast of the Methods (+$5 minus +$0, all trials): multi-band factor t = -0.30, p = 0.75; d 0.08, -0.43, -0.15 (O1 a). There is no MPFC outcome response at any protocol with this contrast, so the absence of a protocol effect says little. +$5 hits minus +$0 hits: p = 0.79, d 0.57, -0.10, 0.70. The code's hits minus misses: p = 0.53, d 0.89, 1.04, 1.04. No reading puts the three values within tolerance. The five alignment seeds agree (p 0.69 to 0.85).",
 COM,[0.08,-0.43,-0.15])
''')
ent('fig3a-control-vois','''
o('fig3a-control-vois',P,'AIns, V1 and left M1 effect sizes exceed 1.5 and do not depend on multi-band factor',
 "partially reproduced.** Multi-band factor has no significant effect in AIns (p = 0.25) and left M1 (p = 0.12; 0.060 to 0.31 over readings and variants), but it has one in V1 (t = -3.50, p = 0.001, and p below 0.01 under every reading). By formula (a) seven of nine d values exceed 1.5; V1 and left M1 at MB8 are 1.13 and 1.15. By (b) one does. The five alignment seeds agree.",
 "AIns t = -1.12, p = 0.25; left M1 t = -1.51, p = 0.12; V1 t = -3.50, p = 0.001. Group d (O1 a) AIns 2.09, 2.03, 2.20; V1 2.03, 1.89, 1.13; M1 1.77, 2.18, 1.15. The test holds in two of three VOIs, under all five alignment seeds. The paper's supplement also finds a V1 effect in its model with filters. On the authors' table the same code gives V1 p = 0.067.",
 COM)
''')
ent('order-effects','''
o('order-effects',R,'Scan order affects the AIns only',
 "reproduced, under one of the two readings of the outlier rule.** With values beyond three standard deviations taken over all subjects (O5 b), scan order raises the AIns contrast (t = 2.10, p = 0.036; paper t = 2.44, p = 0.016), and the other four VOIs show no effect (p = 0.17 or more). With the rule applied per run (O5 a) the AIns falls short (p = 0.061), which would be partially reproduced. The five alignment seeds give p = 0.020 to 0.036 under (b) and 0.030 to 0.068 under (a). With the scan order as participants.tsv lists it, the AIns effect is not significant (p = 0.14 and 0.10).",
 "AIns O5 b t = 2.10, p = 0.036; O5 a t = 1.86, p = 0.061. Under O5 b NAcc p = 0.19, MPFC 0.28, V1 0.18, left M1 0.17. As a category, order gives AIns p = 0.096 and 0.14. Over five alignment seeds the AIns has p = 0.020 to 0.036 (O5 b) and 0.030 to 0.068 (O5 a); the outcome is the same under all. The effect is borderline. On the authors' table the same code gives their AIns t = 2.44, p = 0.016, but NAcc t = 1.59, p = 0.107 and V1 t = 1.30, p = 0.18, where the text says below 1.26 and p > 0.20.",
 COM+["The paper does not say over what the three standard deviations are taken. The outcome rests on reading (b), over all subjects of a protocol. The claims file counts a present finding as reproduced when one combination of its readings holds; under reading (a) it would be partially reproduced."],assumed=True)
''')
ent('fig3b-single-band-responses','''
o('fig3b-single-band-responses',R,'At MB1, all five VOIs respond more to large gain',
 "reproduced, with the code's contrast for the MPFC.** At MB1 the response is higher for +$5 than for +$0 in NAcc, AIns, V1 and left M1 (p at most 0.0001; 10 to 12 of 12 subjects). In the MPFC it is higher for hits than for misses (t = 3.10, p = 0.006), the contrast this figure's code tests, but not for +$5 against +$0 outcomes (p = 0.84; hits only, p = 0.10). The same holds at MB4 and MB8, where hits only also reach p = 0.039 at MB8.",
 "MB1, condition t: NAcc 7.18, AIns 5.07, V1 4.87, left M1 4.28, all p <= 0.0001. MPFC by O3 a t = 0.20, p = 0.84; b t = 1.67, p = 0.10; c t = 3.10, p = 0.006. Under a or b four of five VOIs hold, which would be partially reproduced. The five alignment seeds agree.",
 COM+["For the MPFC the outcome rests on O3 reading (c), hits minus misses. It is taken because the code that goes with this figure tests that contrast, and because the criterion names it as a reading."],assumed=True)
''')
ent('tables2-nacc-activity','''
o('tables2-nacc-activity',N,'Mean NAcc activity by condition (Table S2)',
 "not reproduced.** One of the six means is within tolerance under every reading and every alignment seed. For +$5 they are 0.242, 0.260 and 0.235 percent, where the paper falls from 0.19 to 0.15 and 0.12; for +$0 they are -0.027, 0.050 and 0.054, where the paper has -0.01, 0.01 and 0.02. +$0 rises from MB1 to MB8 as in the paper. +$5 does not fall as it does there.",
 "+$5 0.242, 0.260, 0.235; +$0 -0.027, 0.050, 0.054 at MB1, MB4, MB8. One of six within tolerance under every combination of O5, O6 and O9 and under all five alignment seeds. Here the smaller contrast at MB4 and MB8 comes from a higher +$0 response, in the paper mostly from a lower +$5 response. Differences between AFNI and the replacements used here may contribute; over the 36 runs, +$5 means correlate 0.70 and +$0 means 0.51 with the authors' table.",
 COM,[0.242,0.260,0.235,-0.027,0.050,0.054])
''')
ent('figs1-high-frequency-peak','''
o('figs1-high-frequency-peak',P,'Peak between 0.7 and 1 Hz in the multi-band NAcc spectrum',
 "partially reproduced, resting on the criterion's rule.** In the periodogram averaged over subjects, the highest power above 0.2 Hz is at 0.976 Hz for MB4, as claimed, but at 0.369 Hz for MB8, where breathing is expected. The MB8 average does have a smaller peak near 0.9 Hz (figure). In single subjects the highest peak lies between 0.7 and 1 Hz in 6 of 12 at MB4 and 2 of 12 at MB8. All five alignment seeds agree.",
 "Mean periodogram peak above 0.2 Hz 0.976 Hz (MB4) and 0.369 Hz (MB8); Welch spectra 0.977 and 0.367 Hz. Single subjects 6 of 12 (MB4) and 2 of 12 (MB8), so reading (b) fails at MB8. At MB8 the two peaks are of similar height, and the outcome depends on which is the higher.",
 COM[:1]+COM[2:]+["The paper judges by eye and states no rule. The criterion's reading (a), the peak of the mean periodogram, is assumed."],assumed=True)
''')
ent('figs3-filtering-no-effect','''
o('figs3-filtering-no-effect',R,'Low-pass filtering does not change the contrast',
 "reproduced.** The filter has no significant effect in any VOI with the first readings (|t| at most 0.18, all p above 0.85), and its product with multi-band factor has none (p at least 0.63). With per-run d as the outcome and the filter as levels the filter stays above p = 0.27, but in a variant without the product term it raises d in the NAcc (p = 0.001) and the AIns (p = 0.019), as less noise within a run gives a larger d.",
 "144 observations per VOI. Filter in Hz on the contrast, NAcc t = -0.18, p = 0.86; MPFC 0.97, AIns 0.95, V1 0.99, M1 0.98. Without the product term, per-run d rises with filter level in the NAcc (p = 0.0013) and AIns (p = 0.019); the paper's table has the product term. The five alignment seeds agree.",
 COM)
''')
ent('figs3-scan-effect-persists','''
o('figs3-scan-effect-persists',R,'Multi-band effect in NAcc and V1 persists with filtering',
 "reproduced.** In the model with filters, multi-band factor lowers the contrast in the NAcc (t = -2.40, p = 0.016) and V1 (t = -4.00, p = 0.0001); AIns and MPFC show no effect (p = 0.29 and 0.58), and left M1 is at p = 0.081. NAcc and V1 hold under all four readings and all five alignment seeds.",
 "NAcc t = -2.40, p = 0.016 (paper -3.07, 0.002); V1 t = -4.00, p = 0.0001 (paper -2.66, 0.008). M1 p = 0.081, MPFC 0.58, AIns 0.29 (paper 0.087, 0.287, 0.366). With the filter as levels M1 also falls (p = 0.049). The model treats the four filter settings of a run as separate observations, as the paper's does.",
 COM)
''')
ent('fig4-mean-and-sd-lower','''
o('fig4-mean-and-sd-lower',R,'Signal mean and SD are lower in multi-band runs',
 "reproduced, resting on the criterion's rule.** The brain average of the mean signal is 2059 at MB1, 815 at MB4 and 841 at MB8, and that of the standard deviation 14.1, 5.6 and 6.1 (all pairwise t beyond -12). Both are significantly lower in over 94% of voxels. If the first 100 volumes include the calibration volumes (O7 b), the standard deviation is higher in multi-band runs, as it then measures the approach to steady state.",
 "Mean 2058.7, 815.3, 841.4; SD 14.09, 5.58, 6.08. Share of voxels lower at p < 0.01, mean 100% and 100%, SD 98.8% and 94.3%. Detrended SD 97.7% and 91.7%. With O7 b the SD is 65.5, 75.9, 72.0, higher at MB4 and MB8, and the claim would hold for the mean only. The five alignment seeds agree.",
 COM+[NR,'O7 is read as (a), after the calibration volumes are dropped. Volumes before steady state are not meant to enter an estimate of noise, and the Methods drop them first.'],assumed=True)
''')
ent('fig4-tsnr-subcortical','''
o('fig4-tsnr-subcortical',R,'TSNR is lower in multi-band runs, above all subcortically',
 "reproduced, resting on the criterion's rule.** NAcc TSNR falls from 188 at MB1 to 96 at MB4 and 86 at MB8 (both p < 0.0001). All NAcc voxels are significantly lower at both, against 20% and 24% in V1 and 3% in left M1. Detrending keeps the pattern (100% against at most 38%). With the calibration volumes included (O7 b) TSNR is lower in all VOIs alike, and only the first part would hold. All five alignment seeds agree.",
 "NAcc 187.7, 96.5, 85.8. Share of voxels lower at p < 0.01 for MB4 and MB8, NAcc 100%, 100%; V1 19.9%, 24.0%; M1 2.9%, 2.9%; AIns 17%, 13%. With O7 b all VOIs are at 100% and the specificity cannot be judged.",
 COM+[NR,'O7 is read as (a), after the calibration volumes are dropped, for the reason given in fig4-mean-and-sd-lower.'],assumed=True)
''')
ent('figs4-downsampled-tsnr','''
o('figs4-downsampled-tsnr',R,'The TSNR loss remains after downsampling to 2 s',
 "reproduced, resting on the criterion's rule.** With multi-band volumes averaged to 2 s over the whole run, NAcc TSNR is 148, 107 and 94 (both p < 0.0001). 76% and 88% of NAcc voxels are significantly lower, against none in V1 and 0.4% and 3.6% in left M1. The pattern is the same after detrending, at Z beyond 3.29 and under all five alignment seeds.",
 "NAcc 148.1, 106.6, 93.6. Share lower at p < 0.01 NAcc 76%, 88%; V1 0%, 0%; M1 0.4%, 3.6%. Detrended NAcc 76%, 92%; V1 1.2%, 1.0%; M1 2.5%, 2.5%.",
 COM+[NR],assumed=True)
''')
ent('fig4-nacc-coefficient-not-lower','''
o('fig4-nacc-coefficient-not-lower',R,'NAcc activation coefficients are not significantly lower',
 "reproduced.** No cluster of voxels with significantly lower coefficients overlaps the NAcc at MB4 or MB8, for Z maps or raw coefficients, under any alignment seed. The NAcc average Z does fall, from 1.11 to 0.71 and 0.70, without reaching significance (p = 0.18 and 0.11), so this is an absence of evidence in 12 subjects more than evidence of no difference.",
 "No NAcc voxel in a surviving cluster; lowest voxel Z -1.96 (MB4) and -2.15 (MB8) against a threshold of -2.58. VOI average Z 1.105, 0.707, 0.700 (p = 0.18, 0.11); coefficient 0.108, 0.083, 0.097 (p = 0.42, 0.66). In 60% or more of voxels at MB4 and MB8 the serial correlation parameter is at the limit of the default grid of 3dREMLfit, so those Z values may be too high.",
 COM)
''')
ent('fig4-residual-sd-larger','''
o('fig4-residual-sd-larger',R,'Residual SD is larger in multi-band runs, above all in the NAcc',
 "reproduced, resting on the criterion's rule.** The residual standard deviation in the NAcc is 0.43, 1.09 and 1.17 percent at MB1, MB4 and MB8 (both p < 0.0001). It is significantly larger in 96% and 100% of NAcc voxels, against 68% and 74% in V1 and 57% and 63% in left M1. The standard error of the coefficient gives a sharper contrast (32% and 72% of the NAcc, at most 2.2% in V1 and left M1). All five alignment seeds agree.",
 "NAcc residual SD 0.434, 1.091, 1.166; share larger NAcc 96%, 100%; V1 68.4%, 73.6%; M1 57.1%, 62.9%. Standard error NAcc 0.102, 0.130, 0.145; share NAcc 32%, 72%; V1 0%, 0%; M1 1.1%, 2.2%. The criterion holds under both readings.",
 COM+[NR],assumed=True)
''')
ent('fig5-mediation-paths','''
o('fig5-mediation-paths',R,'Multi-band lowers d and TSNR, and TSNR predicts d',
 "reproduced.** Multi-band factor lowers per-run d (t = -3.41, p = 0.001) and NAcc TSNR (t = -8.14, p < 0.0001), and TSNR predicts d (t = 4.79, p < 0.0001); the paper has -3.25, -7.48 and 4.25. All three hold with and without detrending, with either reading of O4, O5, O7 and O9, with the scan order as listed, and under all five alignment seeds.",
 "t = -3.41, -8.14, 4.79. With trial averages in place of samples for d (O2 b) -2.05, -8.14, 2.36, all p < 0.05. Only O2 b together with O7 b fails for one path (TSNR on d, p = 0.13).",
 COM+[O2])
''')
ent('fig5-direct-effect','''
o('fig5-direct-effect',R,'With TSNR in the model, the direct effect of multi-band is gone',
 "reproduced.** With TSNR in the model, the effect of multi-band factor on d falls from t = -3.41 (p = 0.001) to t = -0.09 (p = 0.93). It is not significant under any reading or alignment seed shown.",
 "Without TSNR t = -3.41, p = 0.0010, beta -0.076; with TSNR t = -0.09, p = 0.93, beta -0.003. Other readings p = 0.14 to 0.96; alignment seeds 0.87 to 0.99. The 36 values cannot exclude a small direct effect.",
 COM+[O2])
''')
ent('fig5-acme','''
o('fig5-acme',R,'TSNR mediates the multi-band effect on NAcc d',
 "reproduced, sensitive to the seed and resting on an assumption.** The average causal mediation effect is -0.074 (95% interval -0.136 to -0.019, p = 0.012) and carries 96.8% of the total effect; the paper has -0.046 and 88.54%. The direct effect is not significant (p = 0.93). Mediation is significant under every seed, but the share is at the upper edge of its tolerance (97.4%): one of four other simulation seeds and all four other alignment seeds (100.5 to 107.6%) go beyond it, which would be partially reproduced. If the first 100 volumes include the calibration volumes (O7 b), or d is computed from trial averages (O2 b), the mediation is not significant (p = 0.32 and 0.28).",
 "ACME -0.0741 [-0.1355, -0.0187], p = 0.012, share 96.8%. Simulation seeds, in order, give shares of 96.79, 95.85, 96.76, 97.41 and 94.98% and ACME -0.0741 to -0.0727; the fourth is just outside tolerance. Alignment seeds give 96.8, 100.5, 106.1, 107.6 and 104.1% and ACME -0.0741 to -0.0795, p 0.005 to 0.012; the last four would be partially reproduced, as more of the effect is mediated than the paper's share allows. No detrending -0.072, 94.0%; listed scan order -0.071, 96.9%. O7 b -0.027, p = 0.32; O2 b -0.046, p = 0.28. Mediation on 36 values does not show cause, as TSNR was not manipulated apart from the protocol.",
 COM+[O2,"O7 is read as (a), volumes after the calibration period. Readings a and b give different outcomes; (a) is assumed because the Methods drop the calibration volumes first, and they are not at steady state.","R's mediation package is replaced by its quasi-Bayesian algorithm written in Python (midstats.py), with 3000 simulations and the seed the protocol prescribes, in place of 1371."],[-0.0741,96.787],assumed=True,seed_sensitive=True)
''')
ent('figs5-downsampled-mediation','''
o('figs5-downsampled-mediation',R,'The mediation holds with downsampled TSNR',
 "reproduced, resting on an assumption.** With detrended TSNR of 2 s averages the mediation effect is -0.063 (p = 0.012), inside the paper's interval of -0.08 to -0.001, and the direct effect is not significant (p = 0.65). All simulation and alignment seeds agree. Without detrending it is -0.038 and not significant (p = 0.12).",
 "ACME -0.0626 [-0.1172, -0.0136], p = 0.012; -0.0629 to -0.0626 over five simulation seeds (p 0.011 to 0.017) and -0.0683 to -0.0626 over five alignment seeds (p 0.003 to 0.012); direct effect t = -0.44, p = 0.65. Without detrending ACME -0.038, p = 0.10 to 0.12 over five seeds, which would be not reproduced. Paths -3.41, -7.38, 4.71 (paper -3.25, -8.73, 4.01).",
 COM+[O2,"Whether the downsampled TSNR was detrended is not stated. It is assumed, as the code does so for the main mediator (column mean/sd_detrend), and the outcome depends on it.","R's mediation package is replaced by its quasi-Bayesian algorithm written in Python, as for fig5-acme."],assumed=True)
''')
r("(43,331 of 47,956)","(43,426 of 47,956)")
r("correlates 0.947 or more","correlates 0.948 or more");r("by up to 11% and would have put the NAcc up to 4.1 mm elsewhere","by up to 12% and would have put the NAcc up to 4.0 mm elsewhere")
r("correlates 0.78 with the authors' values, V1 0.95, MPFC 0.61","correlates 0.76 with the authors' values, V1 0.94, MPFC 0.58")
r("Variants with the files as given leave every outcome that was tested with them the same.","With the scan order as listed, order-effects would be partially reproduced; no other outcome changes in the variants run with the files as given.")
r("under four more.'","under four more. The NAcc moves by about half a millimetre between seeds, and by up to 3.3 mm in one subject, as the images have voxels of 3.4 mm and little contrast. Two outcomes depend on it, and their sections say so.'")
r("The NAcc effect size is no lower at MB8 than at MB4. ","The NAcc effect size is no lower at MB8 than at MB4, and its fall with multi-band factor is close to the threshold and depends on the alignment. ")
r("lab=lambda v:W[v['out']]+(' (assumption)' if v.get('assumed') else '')","lab=lambda v:W[v['out']]+(' ('+', '.join([x for x,k in (('assumption','assumed'),('seed sensitive','seed_sensitive')) if v.get(k)])+')' if v.get('assumed') or v.get('seed_sensitive') else '')")
r("- The paper does not say how CSF","- Registration is random. It is seeded, and every criterion on the images is applied under five seeds.\n- The paper does not say how CSF")
open('res.py','w').write(s)
t=open('rec.py').read()
def q(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a));t=t.replace(a,b)
q("Nothing in the dataset shows the error.","Nothing in the dataset shows the error. With the order as listed, the effect of scan order on the AIns that the paper reports is not significant here (p = 0.10 or more); with the corrected order it is, under one reading (p = 0.036).")
q("    if v.get('assumed'): x['assumed']=True\n","    if v.get('assumed'): x['assumed']=True\n    if v.get('seed_sensitive'): x['seed_sensitive']=True\n")
q('''"Assumption" marks an outcome that rests on a choice the paper does not state.''','''"Assumption" marks an outcome that rests on a choice the paper does not state, and "seed sensitive" one that is not the same under all five random seeds.''')
q("does not describe, such as slice order","does not describe, such as over what the three standard deviation rule is taken, slice order")
open('rec.py','w').write(t)
b=open('build.py').read()
x='''    move += [np.linalg.norm(x - M[0], axis=1).mean() for x in M[1:]]
'''
assert b.count(x)==1
b=b.replace(x,'''    move.append({"subject": k[0], "mb": k[1], "mm": max(np.linalg.norm(x - M[0], axis=1).mean() for x in M[1:])})
move = pd.DataFrame(move).pivot(index="subject", columns="mb", values="mm")
''')
i=b.index('print(f"\\\\nDistance between the NAcc');j=b.index('\n',i)
b=b[:i]+'print("\\\\nLargest distance (mm) between the NAcc under the first seed and under another, by run:\\\\n" + move.round(2).T.to_string())\nprint(f"Median over runs {np.median(move):.2f} mm, largest {move.max().max():.2f} mm")'+b[j:]
open('build.py','w').write(b)
E
cp res.py res_old.py; cp rec.py rec_old.py; cp build.py build_old.py; python3 upd.py && v/bin/python build.py && v/bin/python dev.py > dev.txt 2>&1; grep -n -A6 Traceback dev.txt; grep -A7 "^Largest distance" dev.txt; v/bin/python numcheck.py
```

```
Largest distance (mm) between the NAcc under the first seed and under another, by run:
subject  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12
mb                                                                                                     
1          0.71    0.70    0.97    0.54    0.93    2.12    0.32    1.87    1.23    1.37    1.02    3.20
4          0.99    0.67    1.03    0.56    0.98    2.05    0.37    1.91    1.17    1.49    1.07    3.34
8          0.72    0.67    1.05    0.55    0.94    2.09    0.35    1.87    1.30    1.36    1.05    3.29
Median over runs 1.04 mm, largest 3.34 mm
##### ['claim:fig3a-nacc-effect-size']
order-effects notes ['1.59', '0.107', '1.30']
tables2-nacc-activity notes ['36', '0.70', '0.51']
figs3-filtering-no-effect say ['0.27']
fig4-tsnr-subcortical say ['0.0001']
figs4-downsampled-tsnr say ['0.0001']
fig4-nacc-coefficient-not-lower notes ['-2.58']
fig4-residual-sd-larger say ['0.0001']
fig5-mediation-paths notes ['0.05']
fig5-direct-effect notes ['36']
fig5-acme say ['100']
fig5-acme notes ['36']
meta-brand-field-strength say ['2.15']
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; python3 - <<'E'
s=open('res.py').read()
a="The NAcc moves by about half a millimetre between seeds, and by up to 3.3 mm in one subject, as the images have voxels of 3.4 mm and little contrast. Two outcomes depend on it, and their sections say so."
assert s.count(a)==1
s=s.replace(a,"The largest move of the NAcc between the first seed and another is 1.0 mm in the median run and 3.3 mm in one subject (voxels are 3.4 mm). The three runs of a subject move together, so the uncertainty is in the step to MNI space and does not favour a protocol. Two outcomes depend on it, and their sections say so.")
open('res.py','w').write(s)
t=open('rec.py').read();t=t.replace("'runtime_minutes':15","'runtime_minutes':17").replace("about 15 minutes with four processes of about 2.2 GB","about 17 minutes with four processes of about 2.4 GB");open('rec.py','w').write(t)
E
v/bin/python build.py && v/bin/python rec.py
cd  sed -i 's/runtime_minutes: 15/runtime_minutes: 17/' entries/srirangarajan-2021/entry.yaml
grep -nP "—|\brather\b|TODO" -r entries/srirangarajan-2021 attempts/srirangarajan-2021-01.yaml | head
python tools/entry.py lock entries/srirangarajan-2021 2>&1 | tail -2; python tools/entry.py check entries/srirangarajan-2021 | tail -5
(time python tools/entry.py all entries/srirangarajan-2021) 2>&1 | tail -7; date -u
cd /tmp/claude/w; v/bin/python exe.py; diff <(grep -v "min;\| s$\|read in" dev.txt | sed 's/[[:space:]]*$//' | grep -v '^$') <(sed 's/[[:space:]]*$//' exec.txt | grep -v '^$') | grep '^<' | head; v/bin/python numcheck2.py | wc -l
```

```
wrote srirangarajan-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Installed kernelspec registry-srirangarajan-2021 in executed/srirangarajan-2021/.venv/share/jupyter/kernels/registry-srirangarajan-2021
0 error(s)
pass  reproduce_srirangarajan_2021.ipynb  (909 s)

real	15m23.489s
user	53m0.610s
sys	1m11.898s
Fri Jan  1 02:29:39 UTC 2027
7 figures; local paths: []
14
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml,re,collections
r=yaml.safe_load(open('attempts/srirangarajan-2021-01.yaml'));o={x['claim']:x for x in r['outcomes']}
t=open('/tmp/claude/w/exec.txt').read();b=t[t.index('                                               seed 1'):].split('\n\n')[0].split('\n')[1:]
for l in b:
    k,*v=l.split();
    print(k,o[k]['outcome'],'OK' if o[k]['outcome']==v[0] else 'MISMATCH','sens' if len(set(v))>1 else '',o[k].get('seed_sensitive',''))
print(collections.Counter(x['outcome'] for x in r['outcomes']),len(o),[ (f['kind'],f.get('severity')) for f in r['findings']])
E
ls tools; python tools/entry.py check 2>&1 | tail -5; ls paper; python tools/claims_check.py claims/srirangarajan-2021.yaml paper/*.txt 2>&1 | tail -6
python tools/entry.py handover entries/srirangarajan-2021; ls -R executed/srirangarajan-2021/handover | head -20; git status --short | grep -v "^?? \.\|scripts"; git diff --stat; date -u
cat entries/srirangarajan-2021/README.md
```

**Agent calls Bash**

```bash
cd /tmp/claude/w; v/bin/python - <<'E'
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(24,7))
for a,i in zip(ax,(1,3,6)): a.axis('off');a.imshow(plt.imread(f'ex{i}.png'))
plt.tight_layout();plt.savefig('all.png',dpi=60)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/w/all.png"
}
```

Result: not kept, because it reads the paper's text.

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd  python - <<'E'
import re
p='attempts/srirangarajan-2021-01.yaml';s=open(p).read()
n,k=re.subn(r'At\s+MB8\s+the\s+two\s+peaks\s+are\s+of\s+similar\s+height,\s+and\s+the\s+outcome\s+depends\s+on\s+which\s+is\s+the\s+higher\.','The MB8 average has a second,\n    smaller peak near 0.9 Hz. The five alignment seeds agree.',s)
assert k==1;open(p,'w').write(n)
import yaml;print([x['notes'] for x in yaml.safe_load(n)['outcomes'] if x['claim']=='figs1-high-frequency-peak'])
E
python tools/entry.py check entries/srirangarajan-2021; python tools/entry.py run entries/srirangarajan-2021 2>&1 | tail -2; python tools/entry.py handover entries/srirangarajan-2021; date -u
```

```
['Mean periodogram peak above 0.2 Hz 0.976 Hz (MB4) and 0.369 Hz (MB8); Welch spectra 0.977 and 0.367 Hz. Single subjects 6 of 12 (MB4) and 2 of 12 (MB8), so reading (b) fails at MB8. The MB8 average has a second, smaller peak near 0.9 Hz. The five alignment seeds agree.']
0 error(s)
pass  reproduce_srirangarajan_2021.ipynb  (909 s, reused)
reused the executed copies of 2027-01-01 02:29 UTC: nothing the run reads has changed since (hash 99958553d969). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/srirangarajan-2021/handover
Fri Jan  1 02:30:53 UTC 2027
```

**Agent**

The attempt is finished through the handover: 21 claims are reproduced, 5 partially reproduced, 1 not reproduced and 1 blocked. The clean run passed, and the entry and claims checks show no errors. Nothing is committed.

The paper's main conclusion holds on these data. Multi-band imaging lowers signal to noise (TSNR) in the nucleus accumbens (NAcc) far more than in visual (V1) or motor (M1) cortex. The NAcc gain contrast falls with multi-band factor, and TSNR statistically accounts for that fall. The fall itself is fragile: p = 0.029, and it fails under one of five alignment seeds.

## 1. Outcomes

(A) means the outcome rests on a stated assumption. (S) means it changes with the random seed.

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig1-nacc-single-vs-multi` | Reproduced | weighted d 2.39 and 0.64 |
| `fig1-mpfc-single-vs-multi` | Reproduced | 1.47 and 0.44 |
| `fig2-publication-bias` | Reproduced | z 7.55 and 19.50 |
| `meta-brand-field-strength` | Reproduced | p = 0.96 and 0.80 |
| `meta-peak-location` | Blocked (`other`) | peak coordinates are not public |
| `meta-age-trend` | Reproduced | p = 0.078 |
| `meta-covariates` | Reproduced | r -0.42, -0.31, 0.36 |
| `table3-ancova-band` | Reproduced | F = 7.64 |
| `meta-mb-factor` | Reproduced | r = -0.40 |
| `fig3a-nacc-effect-size` | Partial (S) | t = -2.20, p = 0.029; d 2.97, 2.04, 2.42 (paper 1.98, 1.77, 1.21) |
| `fig3a-mpfc-effect-size` | Partial | p = 0.75; d 0.08, -0.43, -0.15, so no outcome response to reduce |
| `fig3a-control-vois` | Partial | V1 also falls (p = 0.001) |
| `order-effects` | Reproduced (A) | anterior insula (AIns) p = 0.036; 0.061 under the other outlier rule |
| `fig3b-single-band-responses` | Reproduced (A) | MPFC only with the code's hits minus misses |
| `tables2-nacc-activity` | Not reproduced | 1 of 6 means within tolerance |
| `figs1-high-frequency-peak` | Partial (A) | MB4 0.976 Hz, MB8 0.369 Hz |
| `figs3-filtering-no-effect` | Reproduced | all p > 0.85 |
| `figs3-scan-effect-persists` | Reproduced | NAcc p = 0.016, V1 p = 0.0001 |
| `fig4-mean-and-sd-lower` | Reproduced (A) | lower in over 94% of voxels |
| `fig4-tsnr-subcortical` | Reproduced (A) | NAcc 188, 96, 86 |
| `figs4-downsampled-tsnr` | Reproduced (A) | NAcc 148, 107, 94 |
| `fig4-nacc-coefficient-not-lower` | Reproduced | no cluster in the NAcc |
| `fig4-residual-sd-larger` | Reproduced (A) | NAcc 0.43, 1.09, 1.17 |
| `fig5-mediation-paths` | Reproduced | t -3.41, -8.14, 4.79 |
| `fig5-direct-effect` | Reproduced | p = 0.93 |
| `fig5-acme` | Reproduced (A, S) | -0.074, p = 0.012, share 96.8%; partial under the other four alignment seeds |
| `figs5-downsampled-mediation` | Reproduced (A) | -0.063, p = 0.012 |
| `link-osf-subjects` (added by me) | Partial | 35 of 36 runs match exactly |

On the authors' own published tables, my statistics code gives the paper's main t values. The differences in Figure 3A and Table S2 therefore come from preprocessing or region definition.

## 2. Dataset, assumptions and questions

**Found in the dataset:**
- **Critical:** `mb_order` in `participants.tsv` is swapped for sub-09 and sub-10. Age and gender of sub-08 to sub-10 may be wrong too. With the listed order, `order-effects` would be only partial.
- **Major:** the slice times fit only sub-01; for the other 11 subjects the list has to be reversed.
- **Major:** the trial labels of sub-10 run-1 don't separate +$0 from -$0. I restored them from the trial sequence, which is the same in all runs.

**Assumptions:**
- The three standard deviation rule is taken over all subjects (`order-effects`).
- The first 100 volumes start after the calibration volumes.
- Downsampled TSNR is detrended.
- The MPFC contrast in Figure 3B is the code's.
- The claims file's own rules decide claims the paper judged by eye.

**Questions for the paper's authors** (in the record):
- Can they share the preprocessing script, including slice order and the scope of the outlier rule?
- How was TSNR detrended, and which volumes were used?
- How was the NAcc atlas cut, and which CSF and white matter regions were used?
- What rules decided "subcortical" specificity and the 1 Hz peak?
- Where are the peak coordinates for the meta-analysis?

The record also lists places where the paper's printed statistics don't follow from its own tables. I asked no reader questions.

## 3. Protocol points

1. Authors add link claims, but can't add `depends_on` to the claims that need them. I said so in the notes.
2. An `elsewhere` claim whose data are deposited nowhere can't be `data_missing`. I used `other`.
3. The claims file counts a finding as reproduced if any one reading holds, while protocol step 1.6 asks for agreement or an assumption. I followed the claims file and marked `assumed`.
4. The `fig3a-nacc` criterion has no outcome for a test that holds with d out of order. I used the protocol's definition of partial.
5. The seed rule covers claims, not a random step that all claims share. I derived one seed from the name `registration`, added the usual four, and applied every imaging criterion under all five.
6. Nothing covers a method corrected after results were seen. I disclosed it and kept the old version as a variant (see section 4).
7. AFNI can't be installed from a Python lock file. I wrote equivalents and listed them.
8. It is unclear whether an author may open the paper's OSF data. I did, and listed it under `inputs`.

## 4. Runtime and failures

The notebook takes about 15 minutes, with four processes of up to about 2.4 GB each. Two problems came up and were fixed:
- **Alignment:** my first method misplaced some MB4 runs by several millimetres. I replaced it after seeing its results, choosing the new one on image agreement alone.
- **Repeatability:** the registration software ignored its seed argument, so an earlier clean run didn't repeat. With the seed set properly, the final run matches my development run exactly.

These fixes, including the seeding, moved `figs1` from reproduced to partial. `order-effects` moved between partial and reproduced along the way, so treat it as borderline.

## End of run

87 turns, 119 minutes, $10.62 at API prices, result: success.
